"""Billable, synthetic-only Entra smoke tests for all four retail deployments."""

import argparse
import json
import math
import subprocess
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

from validate_models import azure_json


class VerificationError(ValueError):
    pass


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise VerificationError("Inference redirect refused; no credential was forwarded")


def inference_url(endpoint, operation):
    parsed = urlsplit(endpoint)
    if (
        parsed.scheme != "https"
        or not parsed.hostname
        or not parsed.hostname.endswith((".openai.azure.com", ".cognitiveservices.azure.com"))
        or parsed.username or parsed.password or parsed.query or parsed.fragment
        or parsed.path not in ("", "/")
        or parsed.port not in (None, 443)
    ):
        raise VerificationError("Expected an Azure OpenAI HTTPS endpoint without credentials or a path")
    return endpoint.rstrip("/") + "/openai/v1/" + operation


def post_json(endpoint, operation, token, payload):
    request = Request(
        inference_url(endpoint, operation),
        data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": "Bearer " + token, "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with build_opener(NoRedirect()).open(request, timeout=120) as response:
            return json.load(response)
    except HTTPError as error:
        raise VerificationError(f"Inference HTTP {error.code}; check permissions, quota and deployment") from None
    except (URLError, TimeoutError):
        raise VerificationError("Inference transport failed; check network access and TLS") from None


def check_response(payload, expected):
    text = " ".join(
        content.get("text", "")
        for item in payload.get("output", [])
        if item.get("type") == "message"
        for content in item.get("content", [])
        if content.get("type") == "output_text"
    )
    tokens = payload.get("usage", {}).get("total_tokens", 0)
    if (
        payload.get("status") != "completed"
        or text.strip() != expected
        or not isinstance(tokens, int) or isinstance(tokens, bool) or tokens <= 0
    ):
        raise VerificationError("Expected completed synthetic response text and positive token usage")
    return tokens


def check_embeddings(payload):
    data = payload.get("data", [])
    indexes = [item.get("index") for item in data]
    if (
        len(data) != 2
        or any(not isinstance(index, int) or isinstance(index, bool) for index in indexes)
        or sorted(indexes) != [0, 1]
    ):
        raise VerificationError("Expected exactly two uniquely indexed synthetic embeddings")
    for item in data:
        vector = item.get("embedding", [])
        if (
            len(vector) != 1536
            or any(
                not isinstance(value, (int, float))
                or isinstance(value, bool) or not math.isfinite(value)
                for value in vector
            )
            or not any(vector)
        ):
            raise VerificationError("Expected a finite, nonzero 1536-dimension embedding")
    tokens = payload.get("usage", {}).get("total_tokens", 0)
    if not isinstance(tokens, int) or isinstance(tokens, bool) or tokens <= 0:
        raise VerificationError("Expected positive embedding token usage")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--subscription", required=True)
    parser.add_argument("--resource-group", required=True)
    args = parser.parse_args()
    try:
        accounts = azure_json(
            ["cognitiveservices", "account", "list", "--resource-group", args.resource_group],
            args.subscription,
        )
        targets = {}
        for account in accounts:
            if account.get("kind") != "OpenAI":
                continue
            deployments = azure_json([
                "cognitiveservices", "account", "deployment", "list",
                "--resource-group", args.resource_group, "--name", account["name"],
            ], args.subscription)
            for deployment in deployments:
                name = deployment["name"].rsplit("/", 1)[-1]
                if name in ("chat", "inventory", "embedding", "grader"):
                    if name in targets:
                        raise VerificationError("Ambiguous deployment names; use one dedicated retail group")
                    targets[name] = account["properties"]["endpoint"]
        if set(targets) != {"chat", "inventory", "embedding", "grader"}:
            raise VerificationError("All four retail deployments are required; single-region mode skips two")
        token = azure_json([
            "account", "get-access-token", "--resource", "https://cognitiveservices.azure.com/",
        ], args.subscription)["accessToken"]
        for name in ("chat", "inventory", "grader"):
            expected = "TEST-001" if name == "inventory" else "READY"
            prompt = (
                "Synthetic catalog: SKU TEST-001 is a blue test mug with stock 3. "
                "Which SKU has stock 3? Reply with only the SKU."
                if name == "inventory" else "Reply with only the word READY."
            )
            payload = post_json(targets[name], "responses", token, {
                "model": name, "input": prompt, "max_output_tokens": 4096, "store": False,
            })
            tokens = check_response(payload, expected)
            print(f"{name}: completed synthetic response; total_tokens={tokens}")
        payload = post_json(targets["embedding"], "embeddings", token, {
            "model": "embedding",
            "input": ["Synthetic blue test mug.", "Synthetic green test notebook."],
            "encoding_format": "float",
        })
        check_embeddings(payload)
        print("embedding: two finite nonzero vectors, 1536 dimensions each; positive usage")
    except VerificationError as error:
        print(f"Verification failed: {error}", file=sys.stderr)
        return 1
    except (ValueError, RuntimeError, OSError, subprocess.TimeoutExpired, KeyError, TypeError):
        print("Verification failed: check CLI authentication, network access and response format",
              file=sys.stderr)
        return 1
    print("All four model smoke tests passed; no API keys were retrieved or model output logged")
    return 0


if __name__ == "__main__":
    sys.exit(main())
