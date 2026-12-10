import contextlib
import io
import subprocess
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from unittest.mock import patch
from urllib.error import HTTPError

from verify_inference import check_embeddings, check_response, inference_url, main, post_json


class InferenceContractTests(unittest.TestCase):
    def test_incomplete_or_unmetered_text_is_not_success(self):
        payload = {
            "status": "incomplete",
            "output": [{"type": "message", "content": [{"type": "output_text", "text": "READY"}]}],
            "usage": {"total_tokens": 2},
        }
        with self.assertRaises(ValueError):
            check_response(payload, "READY")
        payload["status"] = "completed"
        self.assertEqual(check_response(payload, "READY"), 2)
        payload.pop("usage")
        with self.assertRaises(ValueError):
            check_response(payload, "READY")

    def test_inventory_text_must_answer_the_synthetic_question(self):
        payload = {
            "status": "completed", "usage": {"total_tokens": 2},
            "output": [{"type": "message", "content": [{"type": "output_text", "text": "Other SKU"}]}],
        }
        for answer in ("Other SKU", "TEST-0010", "Not TEST-001"):
            payload["output"][0]["content"][0]["text"] = answer
            with self.subTest(answer=answer), self.assertRaises(ValueError):
                check_response(payload, "TEST-001")
        payload["output"][0]["content"][0]["text"] = " \nTEST-001\n "
        self.assertEqual(check_response(payload, "TEST-001"), 2)

    def test_embedding_contract_rejects_bad_dimensions_nonfinite_or_zero_vectors(self):
        for vector in ([1.0], [float("nan")] * 1536, [0.0] * 1536):
            with self.subTest(length=len(vector)), self.assertRaises(ValueError):
                check_embeddings({
                    "data": [{"index": 0, "embedding": vector}, {"index": 1, "embedding": vector}],
                    "usage": {"total_tokens": 2},
                })
        vector = [0.1] * 1536
        check_embeddings({
            "data": [{"index": 0, "embedding": vector}, {"index": 1, "embedding": vector}],
            "usage": {"total_tokens": 2},
        })
        for first, second in ((0, 0), (False, 1), (0, True), (0.0, 1.0), (0, None)):
            with self.subTest(indexes=(first, second)), self.assertRaises(ValueError):
                check_embeddings({
                    "data": [{"index": first, "embedding": vector},
                             {"index": second, "embedding": vector}],
                    "usage": {"total_tokens": 2},
                })

    def test_bearer_token_destination_rejects_credentials_and_non_azure_hosts(self):
        for endpoint in (
            "http://example.openai.azure.com",
            "https://example.openai.azure.com.attacker.invalid",
            "https://user:password@example.openai.azure.com",
            "https://example.openai.azure.com/?token=example",
            "https://example.openai.azure.com/private",
        ):
            with self.subTest(endpoint=endpoint), self.assertRaises(ValueError):
                inference_url(endpoint, "responses")

    def test_http_failure_does_not_expose_endpoint_or_service_error_details(self):
        private_url = "https://private-test.openai.azure.com/openai/v1/responses"
        with patch("verify_inference.build_opener") as opener:
            opener.return_value.open.side_effect = HTTPError(
                private_url, 403, "private service diagnostic", {}, None,
            )
            with self.assertRaisesRegex(ValueError, "^Inference HTTP 403;") as caught:
                post_json("https://private-test.openai.azure.com", "responses", "synthetic-token", {})
        self.assertNotIn("private", str(caught.exception))
        self.assertNotIn("synthetic-token", str(caught.exception))

    def test_redirect_is_not_followed_with_the_bearer_token(self):
        requests = []

        class RedirectHandler(BaseHTTPRequestHandler):
            def do_POST(self):
                requests.append(self.path)
                self.send_response(307)
                self.send_header("Location", "/credential-capture")
                self.send_header("Content-Length", "0")
                self.end_headers()

            def log_message(self, format, *args):
                pass

        server = ThreadingHTTPServer(("127.0.0.1", 0), RedirectHandler)
        worker = threading.Thread(target=server.serve_forever, daemon=True)
        worker.start()
        try:
            local_url = f"http://127.0.0.1:{server.server_port}/inference"
            with patch("verify_inference.inference_url", return_value=local_url):
                with self.assertRaisesRegex(ValueError, "redirect refused"):
                    post_json("unused", "responses", "synthetic-token", {})
            self.assertEqual(requests, ["/inference"])
        finally:
            server.shutdown()
            server.server_close()
            worker.join()

    def test_cli_timeout_does_not_log_private_command_arguments(self):
        error = subprocess.TimeoutExpired(["az", "--resource-group", "synthetic-private-group"], 120)
        output = io.StringIO()
        with patch("sys.argv", ["verify_inference.py", "--subscription", "synthetic",
                               "--resource-group", "synthetic-private-group"]):
            with patch("verify_inference.azure_json", side_effect=error):
                with contextlib.redirect_stderr(output):
                    self.assertEqual(main(), 1)
        self.assertIn("Verification failed", output.getvalue())
        self.assertNotIn("synthetic-private-group", output.getvalue())


if __name__ == "__main__":
    unittest.main()
