# Passwordless Azure OpenAI Chat

This intermediate sample creates a **dedicated Microsoft Foundry account, project,
and model deployment**, then runs a Python chat CLI on your machine. It uses
Microsoft Entra sign-in and the OpenAI **v1 Responses API**. No API key, password,
Key Vault secret, or hosted chat application is needed.

The default is `gpt-6.1-sol`, version `2026-09-29`, `GlobalStandard`, capacity 10.
The Azure model catalog reported this version as `GenerallyAvailable` in East US 2
on December 10, 2026. Availability and quotas depend on your subscription. Check
the current catalog and [model lifecycle guidance](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
before deployment; do not select deprecated or retired versions.

## What you will learn

- Provision an isolated Foundry project and model with azd/Bicep.
- Grant the signed-in identity `Cognitive Services OpenAI User` access.
- Use automatic token refresh without saving credentials in the application.
- Keep conversation history locally and interpret usage without inventing costs.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Prerequisites

Use the current stable [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(version tested: **1.40.2**), Azure CLI, and Python **3.11+**. The account performing
deployment must be allowed to create Foundry resources, model deployments, and
role assignments. Inference uses the signed-in identity, not resource management
permissions alone.

```bash
azd auth login
az login
azd version
az version
```

Select the intended subscription for each tool. Do not copy tokens or account
details into source, screenshots, issue reports, or PR descriptions.

## Provision and run

From the repository root, initialize the sample's environment:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

Review the resource and role-assignment changes before accepting. There are no
application services in `azure.yaml`; `azd provision` creates the infrastructure.
The project is named `chat-learning` within the newly created account.

**Bash:**

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

**PowerShell:**

```powershell
$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT
$env:AZURE_OPENAI_MODEL = azd env get-value AZURE_OPENAI_MODEL
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r src\requirements.txt
python src\chat.py
```

Expected: the model name and token limit appear, followed by `You:`. Ask for a
short greeting. A successful response includes text and a nonzero token count.
The SDK uses `DefaultAzureCredential` and automatically refreshes tokens.
Local key authentication is disabled on the account.

Commands: `stats`, `clear`, and `quit`/`exit`. `clear` removes conversation history
but preserves session usage totals. Requests set `store=False`; the application
keeps its history only in memory. This is not a guarantee of zero service-side
logging or retention: review your service's data handling policies.

## Configuration and costs

| Runtime variable | Meaning |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Required HTTPS resource endpoint, without an API path |
| `AZURE_OPENAI_MODEL` | Deployment name; default `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Output budget including reasoning; default 4096, range 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | Optional USD rate per 1,000 input tokens |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | Optional USD rate per 1,000 output tokens |

Set **both** prices or neither. Without them the CLI reports `not configured`,
not a misleading zero-dollar estimate. Rates are never inferred from a deployment
name. Configured estimates do not account for cached-input discounts, SKU/region
differences, retries, or taxes; verify [current pricing](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

To select another current model, change `openAIModelName`, `openAIModelVersion`,
and `openAICapacity` in `infra/main.bicep`, check catalog lifecycle/SKU/quota, and
reprovision. A runtime model variable only selects an existing deployment.
The sample deliberately omits temperature, which is not supported by every
reasoning model. It uses `max_output_tokens` rather than legacy `max_tokens`.

## Verify and troubleshoot

```bash
python -m unittest discover -s tests -p "test_*.py"
```

These are mocked regression tests, not cloud inference proof. Verify live inference
by running the CLI after provisioning. Test context by asking it to remember
`cedar`, then asking which word you supplied. Exact model wording varies.

- **403:** check the signed-in tenant and `Cognitive Services OpenAI User` role;
  new role assignments can take several minutes to propagate.
- **404:** check endpoint, deployment name, model status, and selected environment.
- **429:** wait and verify regional quota. Failed turns do not enter local history.
- **Incomplete response:** raise the output-token budget or inspect content filters.
- **Long conversation:** use `clear`; the sample does not trim context.

Public endpoints are enabled for learning. Add application authentication, network
controls, evaluation, monitoring, and persistence before building a hosted service.
This project does not deploy agents, automatic failover, or production hardening.

## Cleanup

From this sample directory, review the exact resources before confirming:

```bash
azd down
```

**Migration:** older revisions created an API-key-based OpenAI account and Key
Vault. This revision creates a different, passwordless account/project topology.
Use a **new environment**, then separately review and remove any old environment;
an incremental redeployment does not automatically delete the old vault/secrets.

[v1 API and authentication](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [Examples index](../README.md) · [Course home](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->