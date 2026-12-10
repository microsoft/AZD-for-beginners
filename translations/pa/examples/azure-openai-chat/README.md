# Azure OpenAI Chat — ਸਥਾਨਕ CLI ਅਤੇ AZD ਬੁਨਿਆਦੀ ਢਾਂਚਾ

**ਪੱਧਰ:** ਮੱਧਵਰਤੀ · **ਸਮਾਂ:** ਸੈੱਟਅੱਪ ਸਮੇਤ 35–60 ਮਿੰਟ

ਇਹ ਨਮੂਨਾ ਇੱਕ **Azure OpenAI ਸਰੋਤ ਅਤੇ Key Vault**, ਦਾ ਪ੍ਰਬੰਧ ਕਰਦਾ ਹੈ, ਫਿਰ ਚਲਾਉਂਦਾ ਹੈ
ਇੱਕ ਇੰਟਰਐਕਟਿਵ Python ਚੈਟ CLI **ਤੁਹਾਡੀ ਮਸ਼ੀਨ ਉੱਤੇ**. ਇਹ ਵੈੱਬ ਐਪਲੀਕੇਸ਼ਨ ਹੋਸਟ ਨਹੀਂ ਕਰਦਾ
ਜਾਂ Container App। ਡਿਫਾਲਟ ਮਾਡਲ ਹੈ `gpt-4.1`, ਵਰਜਨ `2025-04-14`, ਜਿਸਦੀ
`GlobalStandard` ਤੈਨਾਤੀ ਸਮਰੱਥਾ 20 ਹੈ। ਮੌਜੂਦਾ ਉਪਲਬਧਤਾ ਅਤੇ ਕੋਟਾ ਜਾਂਚੋ
ਸਰੋਤਾਂ ਦਾ ਪ੍ਰਬੰਧ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਆਪਣੇ ਚੁਣੇ ਹੋਏ ਖੇਤਰ ਵਿੱਚ; ਮਾਡਲ ਦੇ ਜੀਵਨ-ਚੱਕਰ ਦੀਆਂ ਤਾਰੀਖਾਂ ਬਦਲ ਸਕਦੀਆਂ ਹਨ।

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

- Bicep ਅਤੇ azd ਨਾਲ ਮਾਡਲ ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਦਾ ਪ੍ਰਬੰਧ ਕਰੋ।
- ਤੈਨਾਤੀ ਆਉਟਪੁੱਟਾਂ ਵਿੱਚ API ਕੁੰਜੀ ਸ਼ਾਮਲ ਕੀਤੇ ਬਿਨਾਂ Key Vault ਤੋਂ ਇਸਨੂੰ ਪ੍ਰਾਪਤ ਕਰੋ।
- Chat Completions ਬੇਨਤੀਆਂ ਭੇਜੋ ਅਤੇ ਗੱਲਬਾਤ ਦਾ ਇਤਿਹਾਸ ਬਣਾਈ ਰੱਖੋ।
- ਟੋਕਨ ਗਿਣਤੀਆਂ ਅਤੇ ਲਾਗਤ ਦੇ ਅੰਦਾਜ਼ਿਆਂ ਦੀਆਂ ਸੀਮਾਵਾਂ ਸਮਝੋ।

```mermaid
flowchart LR
    Deploy[azd provision + Bicep] --> AOAI[Azure OpenAI deployment]
    Deploy --> KV[Key Vault stores endpoint + API key]
    Shell[Your authenticated Azure CLI] -->|Read secret into local environment| KV
    Chat[Local Python chat CLI] -->|HTTPS + API key| AOAI
```

ਇਸ ਨਮੂਨੇ ਵਿੱਚ ਮੈਨੇਜਡ-ਆਈਡੈਂਟਿਟੀ ਰਨਟਾਈਮ ਇੰਟੀਗ੍ਰੇਸ਼ਨ, ਬਹੁ-ਖੇਤਰੀ ਫੇਲਓਵਰ, ਕਸਟਮ
ਰੇਟ ਲਿਮਿਟਰ, ਸਟ੍ਰੀਮਿੰਗ ਮੋਡ ਜਾਂ ਹੋਸਟ ਕੀਤੀ ਕੰਪਿਊਟ ਸਮਰੱਥਾ ਨਹੀਂ ਹੈ। OpenAI SDK
ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ਯੋਗ ਅਸਫਲਤਾਵਾਂ ਲਈ ਵੱਧ ਤੋਂ ਵੱਧ ਦੋ ਵਾਰ ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਕਰਦਾ ਹੈ; CLI ਬਾਕੀ ਰਹੀਆਂ ਗਲਤੀਆਂ ਦਿਖਾਉਂਦਾ ਹੈ।

## ਪੂਰਵ-ਲੋੜਾਂ

- ਇੱਕ ਮੌਜੂਦਾ ਸਥਿਰ [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (ਸਮੀਖਿਆ ਸਮੇਂ ਪ੍ਰਕਾਸ਼ਿਤ ਰਿਲੀਜ਼: 1.37.2).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.10+** (3.11 ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ) ਅਤੇ ਇੱਕ ਵਰਚੁਅਲ ਇਨਵਾਇਰਨਮੈਂਟ।
- ਇੱਕ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ, ਜਿਸ ਵਿੱਚ Cognitive Services ਅਤੇ Key Vault ਸਰੋਤ ਬਣਾਉਣ, ਮਾਡਲ ਤੈਨਾਤ ਕਰਨ
  ਅਤੇ ਵਾਲਟ ਦੇ ਸੀਕ੍ਰੇਟ ਪੜ੍ਹਨ ਦੀ ਇਜਾਜ਼ਤ ਹੋਵੇ।
- ਖੇਤਰੀ ਉਪਲਬਧਤਾ ਅਤੇ `GlobalStandard` ਲਈ ਕੋਟਾ `gpt-4.1`. ਪਹੁੰਚ ਦੀਆਂ ਲੋੜਾਂ
  ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਅਤੇ ਫੀਚਰ ਉੱਤੇ ਨਿਰਭਰ ਕਰਦੀਆਂ ਹਨ; ਮਨਜ਼ੂਰੀ ਲਈ ਕੋਈ ਗਾਰੰਟੀਸ਼ੁਦਾ ਸਮਾਂ-ਸੀਮਾ ਨਹੀਂ ਹੈ।

```bash
azd version
az version
python --version
azd auth login
az login
```

ਇਹ ਵੱਖਰੇ ਪ੍ਰਮਾਣੀਕਰਨ ਸੈਸ਼ਨ ਹਨ। ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਕਮਾਂਡਾਂ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਦੋਵੇਂ
ਟੂਲਾਂ ਵਿੱਚ ਇੱਕੋ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਚੁਣੋ।

## ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ (Bash)

ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਤੋਂ ਚਲਾਓ:

```bash
cd examples/azure-openai-chat
azd env new myopenai
azd provision
```

ਇੱਕ ਸਮਰਥਿਤ ਖੇਤਰ ਚੁਣੋ। ਸਰੋਤਾਂ ਦੇ ਪ੍ਰਬੰਧ ਨਾਲ ਇੱਕ ਸਰੋਤ ਸਮੂਹ, OpenAI ਖਾਤਾ,
ਮਾਡਲ ਤੈਨਾਤੀ, Key Vault ਅਤੇ `openai-endpoint`/`openai-api-key` ਸੀਕ੍ਰੇਟ ਬਣਦੇ ਹਨ।
ਇੱਥੇ **ਤੈਨਾਤ ਕਰਨ ਲਈ ਕੋਈ ਸੇਵਾਵਾਂ ਨਹੀਂ ਹਨ** ਵਿੱਚ `azure.yaml`.

ਗੈਰ-ਸੀਕ੍ਰੇਟ ਆਉਟਪੁੱਟ ਲੋਡ ਕਰੋ ਅਤੇ ਸੀਕ੍ਰੇਟ ਨੂੰ ਆਪਣੇ ਮੌਜੂਦਾ ਸ਼ੈੱਲ ਵਿੱਚ ਪ੍ਰਾਪਤ ਕਰੋ:

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
KV_NAME="$(azd env get-value AZURE_KEY_VAULT_NAME)"
export AZURE_OPENAI_API_KEY="$(az keyvault secret show \
  --vault-name "$KV_NAME" --name openai-api-key --query value --output tsv)"

python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

PowerShell ਵਿੱਚ, ਇਸ ਨਾਲ ਐਕਟੀਵੇਟ ਕਰੋ `.\.venv\Scripts\Activate.ps1` ਅਤੇ ਵਾਤਾਵਰਣ
ਵੇਰੀਏਬਲ ਇਸ ਨਾਲ ਸੈੱਟ ਕਰੋ `$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT`
(ਅਤੇ ਮਾਡਲ ਲਈ ਵੀ ਇਸੇ ਤਰ੍ਹਾਂ)। API ਕੁੰਜੀ ਇਸਦੀ ਵਰਤੋਂ ਕਰਕੇ ਪ੍ਰਾਪਤ ਕਰੋ
`$env:AZURE_OPENAI_API_KEY = az keyvault secret show --vault-name $KV_NAME --name openai-api-key --query value -o tsv`.
ਪਹਿਲਾਂ `$KV_NAME = azd env get-value AZURE_KEY_VAULT_NAME` ਸੈੱਟ ਕਰੋ।

API ਕੁੰਜੀ ਨੂੰ ਨਾ ਛਾਪੋ, ਨਾ ਕਮਿਟ ਕਰੋ ਅਤੇ ਨਾ ਹੀ ਸਮੱਸਿਆ ਰਿਪੋਰਟਾਂ ਵਿੱਚ ਪੇਸਟ ਕਰੋ। CLI ਪ੍ਰੋਸੈਸ
ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਪੜ੍ਹਦਾ ਹੈ; ਇਹ **ਨਹੀਂ** Key Vault ਸੀਕ੍ਰੇਟ ਪ੍ਰਾਪਤ ਕਰਦਾ ਜਾਂ `.env` ਫਾਈਲਾਂ ਲੋਡ ਕਰਦਾ।
`config.py` ਸ਼ੁਰੂਆਤ ਵੇਲੇ ਐਂਡਪੌਇੰਟ, ਟੋਕਨ ਸੀਮਾ ਅਤੇ ਤਾਪਮਾਨ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ।

ਉਮੀਦ ਕੀਤੀ ਆਉਟਪੁੱਟ (ਸਮੱਗਰੀ ਅਤੇ ਵਰਤੋਂ ਵੱਖ-ਵੱਖ ਹੋ ਸਕਦੇ ਹਨ):

```text
Azure OpenAI Chat Application
Model: gpt-4.1
...
You: Say hello in one sentence.
Assistant: Hello! How can I help you today?
[Tokens: ... | Cost: $...]
```

ਕਮਾਂਡਾਂ: `stats` ਕੁੱਲ ਦਿਖਾਉਂਦੀ ਹੈ, `clear` ਗੱਲਬਾਤ ਦਾ ਇਤਿਹਾਸ ਸਾਫ਼ ਕਰਦੀ ਹੈ, ਅਤੇ
`quit`/`exit` ਸੈਸ਼ਨ ਖਤਮ ਕਰਦੀ ਹੈ। ਇੱਥੇ ਕੋਈ `--stream`, `--show-tokens`, `tokens`,
ਜਾਂ `cost` ਕਮਾਂਡਾਂ ਨਹੀਂ ਹਨ।

## ਤੈਨਾਤੀ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ

ਉੱਪਰ ਦਿੱਤੇ ਸ਼ੈੱਲ ਵੇਰੀਏਬਲ ਲੋਡ ਕਰਨ ਤੋਂ ਬਾਅਦ:

```bash
curl --fail-with-body \
  "${AZURE_OPENAI_ENDPOINT%/}/openai/deployments/${AZURE_OPENAI_MODEL}/chat/completions?api-version=2024-10-21" \
  -H "Content-Type: application/json" \
  -H "api-key: $AZURE_OPENAI_API_KEY" \
  -d '{"messages":[{"role":"user","content":"Say hello!"}],"max_tokens":50}'

az keyvault secret list --vault-name "$KV_NAME" --query "[].name" -o table
```

ਸਫਲਤਾ: API HTTP 200 ਵਾਪਸ ਕਰਦੀ ਹੈ, ਜਿਸ ਵਿੱਚ `choices[0].message.content` ਅਤੇ `usage`;
ਵਾਲਟ ਵਿੱਚ `openai-api-key` ਅਤੇ `openai-endpoint`ਦਿਖਦੇ ਹਨ। ARM ਤੈਨਾਤੀ ਦਾ ਸਫਲ ਹੋਣਾ
ਇਕੱਲਾ ਇਨਫਰੈਂਸ ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਕਰਦਾ।

## ਫਾਈਲਾਂ ਅਤੇ ਸੰਰਚਨਾ

```text
azure.yaml                         # Infrastructure-only AZD project
infra/main.bicep                   # Subscription deployment
infra/main.parameters.json         # Environment, location, principal ID
infra/resources/openai.bicep       # Account + model
infra/resources/keyvault.bicep     # Vault + deploying user's secret access policy
infra/resources/secrets.bicep      # Writes secrets, no key output
src/chat.py                        # Interactive CLI
src/config.py                      # Environment validation
src/requirements.txt               # Python packages
```

ਪ੍ਰਬੰਧ ਕੀਤੇ ਮਾਡਲ ਦਾ/ਵਰਜਨ/ਜਾਂ ਸਮਰੱਥਾ ਬਦਲਣ ਲਈ, ਡਿਫਾਲਟਾਂ ਨੂੰ ਇਸ ਵਿੱਚ ਸੋਧੋ
`infra/main.bicep` ਅਤੇ ਚਲਾਓ `azd provision`। ਸੈੱਟ ਕਰਨ ਨਾਲ `AZURE_OPENAI_MODEL` ਤੁਹਾਡੇ
ਸ਼ੈੱਲ ਵਿੱਚ ਸਿਰਫ਼ ਇੱਕ **ਮੌਜੂਦਾ ਤੈਨਾਤੀ ਨਾਮ ਚੁਣਿਆ ਜਾਂਦਾ ਹੈ**; ਇਹ ਕੋਈ ਹੋਰ ਮਾਡਲ ਤੈਨਾਤ ਨਹੀਂ ਕਰਦਾ।

| ਰਨਟਾਈਮ ਵੇਰੀਏਬਲ | ਡਿਫਾਲਟ / ਸਰੋਤ |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | ਲਾਜ਼ਮੀ; azd ਦਾ ਗੈਰ-ਸੀਕ੍ਰੇਟ ਆਉਟਪੁੱਟ |
| `AZURE_OPENAI_API_KEY` | ਲਾਜ਼ਮੀ; Key Vault ਤੋਂ ਪ੍ਰਾਪਤ ਕਰੋ |
| `AZURE_OPENAI_MODEL` | `gpt-4.1`; Azure ਤੈਨਾਤੀ ਨਾਮ |
| `AZURE_OPENAI_MAX_TOKENS` | 800 (ਪ੍ਰਮਾਣਿਕਤਾ ਦੀ ਹੱਦ 1–4096) |
| `AZURE_OPENAI_TEMPERATURE` | 0.7 (ਹੱਦ 0–2) |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | 0.002 USD; ਕੈਸ਼ ਨਾ ਕੀਤੇ ਇਨਪੁੱਟ ਦੀ ਦਰ ਦਾ ਉਦਾਹਰਣ |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | 0.008 USD; ਆਉਟਪੁੱਟ ਦਰ ਦਾ ਉਦਾਹਰਣ |

## ਲਾਗਤਾਂ ਅਤੇ ਸੁਰੱਖਿਆ ਦੀਆਂ ਸੀਮਾਵਾਂ

ਲਾਗਤ ਦਾ ਡਿਸਪਲੇ ਇੱਕ **ਅੰਦਾਜ਼ਾ**, ਹੈ, Azure ਬਿਲਿੰਗ ਨਹੀਂ। ਇਹ API ਟੋਕਨ
ਵਰਤੋਂ ਨੂੰ ਸੰਰਚਿਤ ਦਰਾਂ ਨਾਲ ਗੁਣਾ ਕਰਦਾ ਹੈ ਅਤੇ ਕੈਸ਼ ਕੀਤੇ ਇਨਪੁੱਟ ਦੀਆਂ ਛੋਟਾਂ ਨੂੰ ਸ਼ਾਮਲ ਨਹੀਂ ਕਰਦਾ,
ਖੇਤਰੀ/SKU ਦੇ ਫ਼ਰਕ, ਟੈਕਸ, ਕੀਮਤਾਂ ਵਿੱਚ ਤਬਦੀਲੀਆਂ ਜਾਂ ਅਸਫਲ/ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ਾਂ ਨੂੰ ਵੀ ਨਹੀਂ।
ਵੱਖਰਾ ਮੁੱਲ ਸੈੱਟ ਕਰੋ **ਦੋਵੇਂ ਦਰਾਂ** ਕੋਈ ਹੋਰ ਮਾਡਲ ਜਾਂ SKU ਵਰਤਦਿਆਂ ਅਤੇ ਮੌਜੂਦਾ ਕੀਮਤਾਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ
[Azure OpenAI ਦੀਆਂ ਕੀਮਤਾਂ](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

ਉਦਾਹਰਣ ਵਜੋਂ, ਹਰ ਇੱਕ ਵਿੱਚ 500 ਕੈਸ਼ ਨਾ ਕੀਤੇ ਇਨਪੁੱਟ ਅਤੇ 200 ਆਉਟਪੁੱਟ ਟੋਕਨਾਂ ਵਾਲੀਆਂ 100 ਬੇਨਤੀਆਂ ਦੀ ਲਾਗਤ
ਡਿਫਾਲਟ ਦਰਾਂ ਉੱਤੇ `100 × (500/1000 × .002 + 200/1000 × .008) = $0.26`.
Key Vault ਕਾਰਵਾਈਆਂ ਅਤੇ/ਸਟੋਰੇਜ ਦੇ ਵੱਖਰੇ ਖਰਚੇ ਹਨ। ਕੋਈ ਨਿਸ਼ਚਿਤ $50/ਮਹੀਨਾਵਾਰ
ਖਰਚਾ ਨਹੀਂ ਹੈ; ਇਸ ਸਥਾਨਕ CLI ਅਤੇ ਟੈਂਪਲੇਟ ਵਿੱਚ ਹੋਸਟ ਕੀਤੀ ਕੰਪਿਊਟ ਸਮਰੱਥਾ ਵੀ ਨਹੀਂ ਹੈ।

ਵਾਲਟ ਤੈਨਾਤੀ ਕਰਨ ਵਾਲੇ ਪ੍ਰਿੰਸੀਪਲ ਲਈ ਐਕਸੈੱਸ ਪਾਲਿਸੀ ਵਰਤਦਾ ਹੈ; ਇਹ RBAC ਜਾਂ
ਮੈਨੇਜਡ-ਆਈਡੈਂਟਿਟੀ ਐਪਲੀਕੇਸ਼ਨ ਦੀ ਉਦਾਹਰਣ ਨਹੀਂ ਹੈ। ਸਿਖਲਾਈ ਲਈ ਪਬਲਿਕ ਐਂਡਪੌਇੰਟ ਅਤੇ API-ਕੁੰਜੀ ਪ੍ਰਮਾਣੀਕਰਨ
ਵਰਤੇ ਜਾਂਦੇ ਹਨ। ਇਜਾਜ਼ਤਾਂ ਸੀਮਤ ਕਰੋ ਅਤੇ ਢੁਕਵੇਂ ਪਛਾਣ ਤੇ/ਨੈੱਟਵਰਕ
ਨਿਯੰਤਰਣ ਸ਼ਾਮਲ ਕਰੋ, ਇਸਨੂੰ ਪ੍ਰੋਡਕਸ਼ਨ ਲਈ ਢਾਲਣ ਤੋਂ ਪਹਿਲਾਂ।

## ਵਿਹਾਰਕ ਅਭਿਆਸ

### 1. ਸੰਦਰਭ ਦੀ ਜਾਂਚ ਕਰੋ ਅਤੇ ਇਸਨੂੰ ਰੀਸੈੱਟ ਕਰੋ

**ਸ਼ੁਰੂ ਕਰੋ:** ਚੱਲ ਰਿਹਾ CLI। **ਟੀਚਾ:** ਇਤਿਹਾਸ ਦੇਖਣਾ।
ਕਹੋ “ਸ਼ਬਦ ਸੀਡਰ ਯਾਦ ਰੱਖੋ,” ਫਿਰ ਪੁੱਛੋ “ਮੈਂ ਤੁਹਾਨੂੰ ਕਿਹੜਾ ਸ਼ਬਦ ਯਾਦ ਰੱਖਣ ਲਈ ਕਿਹਾ ਸੀ?”
ਚਲਾਓ `stats`; ਦੋ ਸਫਲ ਵਾਰੀ-ਵਟਾਂਦਰਿਆਂ ਵਿੱਚ ਦੋ ਸੁਨੇਹਿਆਂ ਦਾ ਆਦਾਨ-ਪ੍ਰਦਾਨ ਗਿਣਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ।
ਚਲਾਓ `clear` ਅਤੇ `stats`; ਆਦਾਨ-ਪ੍ਰਦਾਨ ਕੀਤੇ ਸੁਨੇਹਿਆਂ ਦੀ ਗਿਣਤੀ ਸਿਫ਼ਰ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ (ਟੋਕਨ ਦੇ ਕੁੱਲ ਅੰਕ ਬਾਕੀ ਰਹਿੰਦੇ ਹਨ).
ਮਾਡਲ ਦੇ ਸਹੀ ਸ਼ਬਦ ਨਿਸ਼ਚਿਤ ਨਹੀਂ ਹੁੰਦੇ।

### 2. ਜਵਾਬ ਦੀ ਸੀਮਾ ਬਦਲੋ

**ਸ਼ੁਰੂ ਕਰੋ:** CLI ਤੋਂ ਬਾਹਰ ਨਿਕਲੋ, ਪਰ ਉਹੀ ਸ਼ੈੱਲ ਖੁੱਲ੍ਹਾ ਰੱਖੋ।
ਚਲਾਓ `export AZURE_OPENAI_MAX_TOKENS=100`, ਮੁੜ ਚਲਾਓ `python src/chat.py`, ਅਤੇ ਪੁੱਛੋ
azd ਬਾਰੇ ਇੱਕ ਛੋਟੀ ਵਿਆਖਿਆ। ਜਾਂਚੋ ਕਿ ਬੈਨਰ ਵਿੱਚ 100 ਦਿਖਦਾ ਹੈ।
ਇਸ ਨਾਲ ਮੁੜ ਪਹਿਲਾਂ ਵਾਲੀ ਸਥਿਤੀ ਲਿਆਓ `unset AZURE_OPENAI_MAX_TOKENS`। ਜਵਾਬ ਦੀ ਛੋਟੀ ਸੀਮਾ
ਪਹਿਲਾਂ ਭੇਜੇ ਗਏ ਇਤਿਹਾਸ ਦੇ ਟੋਕਨ ਘੱਟ ਨਹੀਂ ਕਰਦੀ।

### ਆਮ ਸਮੱਸਿਆਵਾਂ

- **ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਮੌਜੂਦ ਨਹੀਂ ਹਨ:** ਸਰੋਤਾਂ ਦਾ ਪ੍ਰਬੰਧ ਕਰਨ ਨਾਲ ਸ਼ੈੱਲ ਮੁੱਲ ਨਿਰਯਾਤ ਨਹੀਂ ਹੁੰਦੇ;
  ਨਿਰਯਾਤ ਕਰਨ ਦੇ ਕਦਮ ਦੁਹਰਾਓ। ਨਵੇਂ ਟਰਮੀਨਲ ਵਿੱਚ ਇਹ ਕਦਮ ਮੁੜ ਕਰਨੇ ਪੈਣਗੇ।
- **Key Vault ਪੜ੍ਹਨ ਵੇਲੇ 403:** Azure CLI ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਦੀ ਜਾਂਚ ਕਰੋ/ਲੌਗਇਨ ਅਤੇ ਪ੍ਰਿੰਸੀਪਲ ਦੀ
  ਵਾਲਟ ਐਕਸੈੱਸ ਪਾਲਿਸੀ ਵਿੱਚ ਮੌਜੂਦਗੀ ਜਾਂਚੋ। ਪਾਲਿਸੀ ਤਬਦੀਲੀਆਂ ਲਾਗੂ ਹੋਣ ਵਿੱਚ ਸਮਾਂ ਲੱਗ ਸਕਦਾ ਹੈ।
- **ਇਨਫਰੈਂਸ ਵੇਲੇ 404:** ਤੈਨਾਤੀ ਨਾਮ, ਐਂਡਪੌਇੰਟ ਅਤੇ ਤੈਨਾਤੀ ਦੀ ਸਥਿਤੀ ਜਾਂਚੋ।
- **ਇਨਫਰੈਂਸ ਵੇਲੇ 429:** ਰੇਟ ਸੀਮਾਵਾਂ ਰੀਸੈੱਟ ਹੋਣ ਤੱਕ ਉਡੀਕੋ; ਖੇਤਰੀ ਮਾਡਲ ਕੋਟਾ ਜਾਂਚੋ।
  CLI ਅਸਫਲ ਵਾਰੀਆਂ ਨੂੰ ਇਤਿਹਾਸ ਵਿੱਚੋਂ ਹਟਾ ਦਿੰਦਾ ਹੈ, ਤਾਂ ਜੋ ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਕਰਨ ਨਾਲ ਉਹ ਦੁਹਰਾਈਆਂ ਨਾ ਜਾਣ।
- **ਸੰਦਰਭ ਦੀ ਲੰਬਾਈ:** ਇਹ ਨਮੂਨਾ ਲੰਬੀਆਂ ਗੱਲਬਾਤਾਂ ਨੂੰ ਛੋਟਾ ਨਹੀਂ ਕਰਦਾ; ਵਰਤੋ `clear`.
- **ਮਾਡਲ ਉਪਲਬਧ ਨਹੀਂ/ਰਿਟਾਇਰ ਹੋ ਚੁੱਕਾ:** ਮੌਜੂਦਾ ਮਾਡਲ ਉਪਲਬਧਤਾ ਵੇਖੋ ਅਤੇ ਅਪਡੇਟ ਕਰੋ
  ਮਾਡਲ/ਵਰਜਨ/ਅਤੇ SKU ਨੂੰ ਇਕੱਠੇ; API ਵਰਜਨ ਅਤੇ ਮਾਡਲ ਵਰਜਨ ਵੱਖਰੀਆਂ ਸੈਟਿੰਗਾਂ ਹਨ।

## ਸਫ਼ਾਈ ਅਤੇ ਅਗਲੇ ਕਦਮ

```bash
azd down
unset AZURE_OPENAI_API_KEY
```

Key Vault ਦੀ ਸਾਫਟ-ਡਿਲੀਟ ਧਾਰਨ ਮਿਆਦ ਸੱਤ ਦਿਨ ਹੈ; ਪਰਜ ਕਰਨ ਲਈ ਵੱਖਰੀਆਂ ਇਜਾਜ਼ਤਾਂ ਲੋੜੀਂਦੀਆਂ ਹਨ।
ਕਮਿਟ ਕੀਤਾ ਹੋਇਆ ਟੈਸਟ ਸੂਟ ਨਹੀਂ ਹੈ; ਮੌਜੂਦ ਨਾ ਹੋਣ ਵਾਲੀ `pytest tests/` ਕਮਾਂਡ ਨਾ ਚਲਾਓ।
ਕੋਡ ਨੂੰ ਵਧਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਮੌਕ API ਟੈਸਟ ਸ਼ਾਮਲ ਕਰੋ।

[ਕੰਟੇਨਰ ਦੀਆਂ ਉਦਾਹਰਣਾਂ](../../../../examples/container-app) · [ਰਿਟੇਲ ਆਰਕੀਟੈਕਚਰ ਬਲੂਪ੍ਰਿੰਟ](../retail-scenario.md) ·
[ਕੋਰਸ ਦਾ ਮੁੱਖ ਪੰਨਾ](../../README.md) · [ਸਮੱਸਿਆ ਦੀ ਰਿਪੋਰਟ ਕਰੋ](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->