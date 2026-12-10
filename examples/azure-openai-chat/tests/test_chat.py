import os
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

import httpx2 as httpx
from openai import RateLimitError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from chat import ChatSession
from config import Config


class ChatTests(unittest.TestCase):
    def setUp(self):
        self.environment = patch.dict(os.environ, {
            "AZURE_OPENAI_ENDPOINT": "https://example.openai.azure.com",
            "AZURE_OPENAI_MODEL": "chat-test",
        }, clear=True)
        self.environment.start()
        self.addCleanup(self.environment.stop)
        self.client = Mock()
        self.client.responses.create.return_value = SimpleNamespace(
            status="completed", output_text="Hello",
            usage=SimpleNamespace(input_tokens=10, output_tokens=5, total_tokens=15),
        )

    def test_passwordless_v1_client(self):
        with patch("chat.DefaultAzureCredential") as credential, \
                patch("chat.get_bearer_token_provider") as provider, \
                patch("chat.OpenAI") as client:
            session = ChatSession()
            client.assert_called_once_with(
                base_url="https://example.openai.azure.com/openai/v1/",
                api_key=provider.return_value, timeout=60.0, max_retries=2,
            )
            provider.assert_called_once_with(
                credential.return_value, "https://ai.azure.com/.default"
            )
            session.close()
            credential.return_value.close.assert_called_once()

    def test_successful_turns_preserve_context_without_remote_storage(self):
        session = ChatSession(self.client)
        self.assertEqual(session.chat("Hi"), ("Hello", 15, None))
        session.chat("Continue")
        request = self.client.responses.create.call_args.kwargs
        self.assertFalse(request["store"])
        self.assertEqual(len(request["input"]), 3)
        self.assertEqual(request["max_output_tokens"], 4096)
        self.assertEqual(session.total_tokens, 30)
        session.clear_history()
        self.assertEqual(session.messages, [])
        self.assertEqual(session.total_tokens, 30)

    def test_failed_turn_does_not_change_history_or_totals(self):
        session = ChatSession(self.client)
        session.chat("Hi")
        self.client.responses.create.side_effect = RateLimitError(
            "rate limited",
            response=httpx.Response(429, request=httpx.Request("POST", "https://example.com")),
            body=None,
        )
        response, tokens, cost = session.chat("Again")
        self.assertIn("Rate limit", response)
        self.assertEqual((tokens, cost), (0, None))
        self.assertEqual(len(session.messages), 2)
        self.assertEqual(session.total_tokens, 15)

    def test_incomplete_response_does_not_change_history(self):
        self.client.responses.create.return_value.status = "incomplete"
        session = ChatSession(self.client)
        with self.assertRaisesRegex(RuntimeError, "completed"):
            session.chat("Hi")
        self.assertEqual(session.messages, [])
        self.assertEqual(session.total_tokens, 0)

    def test_prices_are_explicit_and_finite(self):
        os.environ["AZURE_OPENAI_INPUT_PRICE_PER_1K"] = "2"
        with self.assertRaisesRegex(ValueError, "both"):
            Config()
        os.environ["AZURE_OPENAI_OUTPUT_PRICE_PER_1K"] = "4"
        session = ChatSession(self.client)
        self.assertEqual(session.chat("Hi"), ("Hello", 15, 0.04))
        os.environ["AZURE_OPENAI_INPUT_PRICE_PER_1K"] = "nan"
        self.assertFalse(Config().validate()[0])

    def test_endpoint_cannot_contain_credentials_or_api_path(self):
        for endpoint in ("http://example.com", "https://example.com/openai/v1",
                         "https://user@example.com", "https://example.com?token=value"):
            with self.subTest(endpoint=endpoint):
                os.environ["AZURE_OPENAI_ENDPOINT"] = endpoint
                self.assertFalse(Config().validate()[0])


if __name__ == "__main__":
    unittest.main()
