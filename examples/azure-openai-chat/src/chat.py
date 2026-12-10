#!/usr/bin/env python3
"""Passwordless Azure OpenAI v1 chat with local conversation history."""

import sys

from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import OpenAI, OpenAIError

from config import Config


class ChatSession:
    def __init__(self, client: OpenAI | None = None):
        self.config = Config()
        valid, error = self.config.validate()
        if not valid:
            raise ValueError(error)
        self.credential = None
        if client is None:
            self.credential = DefaultAzureCredential()
            token_provider = get_bearer_token_provider(
                self.credential, "https://ai.azure.com/.default"
            )
            client = OpenAI(
                base_url=f"{self.config.openai_endpoint}/openai/v1/",
                api_key=token_provider,
                timeout=60.0,
                max_retries=2,
            )
        self.client = client
        self.messages = []
        self.total_tokens = 0
        self.total_cost = 0.0 if self.config.input_price is not None else None

    def chat(self, user_message: str) -> tuple[str, int, float | None]:
        pending = {"role": "user", "content": user_message}
        try:
            response = self.client.responses.create(
                model=self.config.openai_model,
                instructions="Provide clear, concise, and accurate responses.",
                input=[*self.messages, pending],
                max_output_tokens=self.config.max_tokens,
                store=False,
            )
        except OpenAIError as error:
            status = getattr(error, "status_code", None)
            if status == 429:
                message = "Rate limit exceeded. Wait and try again."
            elif status == 404:
                message = "Deployment not found. Check AZURE_OPENAI_MODEL."
            else:
                message = "Inference failed. Check sign-in, permissions, endpoint, and deployment."
            return f"Error: {message}", 0, None
        if response.status != "completed" or not response.output_text or response.usage is None:
            raise RuntimeError("The model did not return a completed text response with usage; increase the token limit or check content filtering")
        cost = None
        if self.config.input_price is not None:
            cost = (
                response.usage.input_tokens * self.config.input_price
                + response.usage.output_tokens * self.config.output_price
            ) / 1000
            self.total_cost += cost
        self.messages.extend([
            pending, {"role": "assistant", "content": response.output_text}
        ])
        self.total_tokens += response.usage.total_tokens
        return response.output_text, response.usage.total_tokens, cost

    def clear_history(self):
        self.messages.clear()
        print("Conversation history cleared")

    def show_stats(self):
        print(f"Total tokens: {self.total_tokens:,}")
        cost = f"${self.total_cost:.4f}" if self.total_cost is not None else "not configured"
        print(f"Estimated cost: {cost}")
        print(f"Messages exchanged: {len(self.messages) // 2}")

    def close(self):
        self.client.close()
        if self.credential is not None:
            self.credential.close()


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    session = None
    try:
        session = ChatSession()
        print("Azure OpenAI Chat Application")
        print(f"Model: {session.config.openai_model}")
        print(f"Max output tokens: {session.config.max_tokens}")
        print("Commands: stats, clear, quit/exit")
        while True:
            try:
                text = input("\nYou: ").strip()
            except (EOFError, KeyboardInterrupt):
                break
            if text.lower() in ("quit", "exit"):
                break
            if text.lower() == "clear":
                session.clear_history()
            elif text.lower() == "stats":
                session.show_stats()
            elif text:
                response, tokens, cost = session.chat(text)
                print(f"Assistant: {response}")
                estimate = f"${cost:.4f}" if cost is not None else "not configured"
                print(f"[Tokens: {tokens} | Estimated cost: {estimate}]")
        session.show_stats()
    except (ValueError, RuntimeError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    finally:
        if session is not None:
            session.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
