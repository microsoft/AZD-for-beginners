"""Environment configuration for the passwordless chat sample."""

import math
import os
from urllib.parse import urlsplit


class Config:
    def __init__(self):
        self.openai_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT", "").rstrip("/")
        self.openai_model = os.getenv("AZURE_OPENAI_MODEL", "gpt-6.1-sol")
        self.max_tokens = int(os.getenv("AZURE_OPENAI_MAX_TOKENS", "4096"))
        input_price = os.getenv("AZURE_OPENAI_INPUT_PRICE_PER_1K")
        output_price = os.getenv("AZURE_OPENAI_OUTPUT_PRICE_PER_1K")
        if (input_price is None) != (output_price is None):
            raise ValueError("Set both token prices or neither")
        self.input_price = float(input_price) if input_price is not None else None
        self.output_price = float(output_price) if output_price is not None else None

    def validate(self) -> tuple[bool, str | None]:
        endpoint = urlsplit(self.openai_endpoint)
        if (endpoint.scheme != "https" or not endpoint.hostname
                or endpoint.username or endpoint.password or endpoint.query
                or endpoint.fragment or endpoint.path not in ("", "/")):
            return False, "AZURE_OPENAI_ENDPOINT must be an HTTPS resource endpoint without a path or credentials"
        if not self.openai_model.strip():
            return False, "AZURE_OPENAI_MODEL must name an existing deployment"
        if not 1 <= self.max_tokens <= 32768:
            return False, "max_tokens must be between 1 and 32768"
        for price in (self.input_price, self.output_price):
            if price is not None and (not math.isfinite(price) or price < 0):
                return False, "Token prices must be finite and non-negative"
        return True, None
