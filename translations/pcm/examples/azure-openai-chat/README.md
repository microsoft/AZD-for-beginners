# Azure OpenAI Chat wey no need password

Dis intermediate sample dey create one **special Microsoft Foundry account, project,
and model deployment**, den e dey run one Python chat CLI for your machine. E dey use
Microsoft Entra sign-in and OpenAI **v1 Responses API**. You no need API key, password,
Key Vault secret, or hosted chat application.

Default na `gpt-6.1-sol`, version `2026-09-29`, `GlobalStandard`, capacity 10.
Azure model catalog report dis version as `GenerallyAvailable` for East US 2
for December 10, 2026. Availability and quotas dey depend on your subscription. Check
di current catalog and [guidance about model lifecycle](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
before you deploy am; no choose versions wey dem don deprecate or retire.

## Wetín you go learn

- Set up one isolated Foundry project and model with azd/Bicep.
- Give the identity wey don sign in `Cognitive Services OpenAI User` access.
- Use automatic token refresh without saving credentials inside the application.
- Keep conversation history locally and understand usage without making up costs.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Prerequisites

Use di current stable [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(release we check: **1.40.2**), Azure CLI, plus Python **3.11+**. Di account wey dey do
deployment gats get permission to create Foundry resources, model deployments, and
role assignments. Inference dey use di identity wey don sign in, e no dey rely on only resource management
permissions.

```bash
azd auth login
az login
azd version
az version
```

Choose the subscription wey you intend to use for each tool. No copy tokens or account
details put for source, screenshots, issue reports, or PR descriptions.

## Sɛt am up and run

From di repository root, set up di sample environment:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

Check di resource and role-assignment changes before you accept am. No
application services dey inside `azure.yaml`; `azd provision` dey create di infrastructure.
Dem name di project `chat-learning` inside di account wey dem just create.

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

Wetin you suppose see: di model name and token limit go show, follow by `You:`. Ask am for one
short greeting. If e work well, di response go get text and token count wey no be zero.
Di SDK dey use `DefaultAzureCredential` and e dey refresh tokens by itself.
Dem don disable local key authentication for di account.

Command dem: `stats`, `clear`, plus `quit`/`exit`. `clear` dey remove chat history
but e dey keep session usage totals. Request dem set `store=False`; di application
dey keep im history only for memory. Dis no be guarantee say service side no get
logging or retention: check your service own data handling policies.

## How to set am up and wetin e go cost

| Variable wey dey work for runtime | Wetin e mean |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | HTTPS resource endpoint wey dem must provide, wey no get API path |
| `AZURE_OPENAI_MODEL` | Deployment name; default `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Output limit wey include reasoning; default 4096, range 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | USD rate per 1,000 input tokens wey dem fit provide optionally |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | USD rate per 1,000 output tokens wey dem fit provide optionally |

Set **both** prices or no set any. If you no set dem, the CLI go report `not configured`,
e no be estimate wey go mislead you say e cost zero dollar. Dem no dey infer rates from deployment
name. Estimates wey you configure no include discounts for cached input, SKU/region
differences, retries, or taxes; check [current pricing](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

To choose another model wey dey current, change `openAIModelName`, `openAIModelVersion`,
and `openAICapacity` inside `infra/main.bicep`, check catalog lifecycle/SKU/quota, and
reprovision. Runtime model variable only dey select deployment wey already dey.
The sample no include temperature on purpose, wey no be every
reasoning model. E dey use `max_output_tokens` instead of legacy `max_tokens`.

## Verifai an troubleshoot

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Dis na mocked regression tests, e no prove say cloud inference dey work. Verify live inference
by running CLI after provisioning. Test context by asking am to remember
`cedar`, come ask am which word you give am. The exact wording wey model use fit vary.

- **403:** check the tenant wey you sign in to and `Cognitive Services OpenAI User` role;
  new role assignments fit take some minutes before dem go show everywhere.
- **404:** check endpoint, deployment name, model status, and the environment wey dem select.
- **429:** wait and confirm regional quota. Failed turns no dey enter local history.
- **Response wey no complete:** make the output-token budget bigger or check content filters.
- **Conversation wey don long:** use `clear`; this sample no dey trim context.

Dem don enable public endpoints for learning. Add application authentication, network
controls, evaluation, monitoring, and persistence before you build hosted service.
This project no dey deploy agents, automatic failover, or production hardening.

## Ìwẹ̀nùmọ́

Luku dis sample directory, chek di exact resources well-well before you confirm:

```bash
azd down
```

**Migration:** older versions don create an OpenAI account wey dey use API key and Key
Vault. This revision dey create another, passwordless account/project topology.
Use one **new environment**, then separately check and remove any old environment;
an incremental redeployment no dey automatically delete the old vault/secrets.

[v1 API and how to authenticate](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [List of examples](../README.md) · [Course home page](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->