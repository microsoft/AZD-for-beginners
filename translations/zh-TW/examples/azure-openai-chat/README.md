# Azure OpenAI Chat — 本機 CLI 與 AZD 基礎架構

**難度:** 中級 · **時間:** 包含設定需 35–60 分鐘

此範例會佈建 **Azure OpenAI 資源與 Key Vault**, 然後在
互動式 Python 聊天 CLI <strong>您的電腦上</strong>. 不會託管 Web 應用程式
或 Container App。預設模型為 `gpt-4.1`，版本 `2025-04-14`，且
`GlobalStandard` 部署容量為 20。佈建前，請在
您選取的區域中確認目前的可用性與配額；模型生命週期日期可能會變動。

## 學習目標

- 使用 Bicep 和 azd 佈建模型基礎架構。
- 從 Key Vault 擷取 API 金鑰，而不將金鑰放入部署輸出。
- 傳送 Chat Completions 請求並維護對話記錄。
- 解讀 token 數量與成本估算的限制。

```mermaid
flowchart LR
    Deploy[azd provision + Bicep] --> AOAI[Azure OpenAI deployment]
    Deploy --> KV[Key Vault stores endpoint + API key]
    Shell[Your authenticated Azure CLI] -->|Read secret into local environment| KV
    Chat[Local Python chat CLI] -->|HTTPS + API key| AOAI
```

此範例不包含受控識別執行階段整合、多區域容錯移轉、自訂
速率限制器、串流模式或託管運算。OpenAI SDK
最多會針對可重試的失敗重試兩次；CLI 會回報仍未解決的錯誤。

## 必要條件

- 目前的穩定版 [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (審查時發布的版本：1.37.2).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.10+** (建議使用 3.11) 以及虛擬環境。
- 具有建立 Cognitive Services 和 Key Vault
  資源、部署模型及讀取保存庫秘密之權限的 Azure 訂閱。
- 區域可用性與 `GlobalStandard` 配額 `gpt-4.1`。存取需求
  取決於訂閱和功能；沒有保證的核准時程。

```bash
azd version
az version
python --version
azd auth login
az login
```

這些是不同的驗證工作階段。執行以下命令前，請在兩個
工具中選取相同的訂閱。

## 快速開始 (Bash)

請從存放庫根目錄執行：

```bash
cd examples/azure-openai-chat
azd env new myopenai
azd provision
```

選擇支援的區域。佈建作業會建立資源群組、OpenAI 帳戶、
模型部署、Key Vault，以及 `openai-endpoint`/`openai-api-key` 秘密。
沒有 <strong>需要部署的服務</strong> 在 `azure.yaml`.

載入非機密輸出，並將秘密擷取到目前的 shell：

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

在 PowerShell 中，使用 `.\.venv\Scripts\Activate.ps1` 啟用，並指派環境
變數時使用 `$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT`
(；模型也請以相同方式設定)。使用
`$env:AZURE_OPENAI_API_KEY = az keyvault secret show --vault-name $KV_NAME --name openai-api-key --query value -o tsv`.
先設定 `$KV_NAME = azd env get-value AZURE_KEY_VAULT_NAME` 。

請勿列印、提交或將 API 金鑰貼到問題回報中。CLI 會讀取處理程序
環境變數；不會 <strong>自行</strong> 擷取 Key Vault 秘密或載入 `.env` 檔案。
`config.py` 會在啟動時驗證端點、token 限制和溫度。

預期輸出 (內容與用量會有所不同):

```text
Azure OpenAI Chat Application
Model: gpt-4.1
...
You: Say hello in one sentence.
Assistant: Hello! How can I help you today?
[Tokens: ... | Cost: $...]
```

指令： `stats` 顯示總計、 `clear` 清除對話記錄，而
`quit`/`exit` 則 `--stream`, `--show-tokens`, `tokens`,
或 `cost` 結束工作階段。

## 驗證部署

載入上述 shell 變數後：

```bash
curl --fail-with-body \
  "${AZURE_OPENAI_ENDPOINT%/}/openai/deployments/${AZURE_OPENAI_MODEL}/chat/completions?api-version=2024-10-21" \
  -H "Content-Type: application/json" \
  -H "api-key: $AZURE_OPENAI_API_KEY" \
  -d '{"messages":[{"role":"user","content":"Say hello!"}],"max_tokens":50}'

az keyvault secret list --vault-name "$KV_NAME" --query "[].name" -o table
```

成功：API 傳回 HTTP 200，並包含 `choices[0].message.content` 以及 `usage`;
保存庫中會列出 `openai-api-key` 和 `openai-endpoint`。ARM 部署成功
本身並不能驗證推論功能。

## 檔案與設定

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

若要變更已佈建模型的/版本/或容量，請編輯
`infra/main.bicep` 中的預設值，然後執行 `azd provision`。設定 `AZURE_OPENAI_MODEL` 於您的
shell 中只會選取一個 <strong>現有部署名稱</strong>; 不會部署另一個模型。

| 執行階段變數 | 預設值 / 來源 |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | 必要；azd 非機密輸出 |
| `AZURE_OPENAI_API_KEY` | 必要；從 Key Vault 擷取 |
| `AZURE_OPENAI_MODEL` | `gpt-4.1`；Azure 部署名稱 |
| `AZURE_OPENAI_MAX_TOKENS` | 800 (驗證範圍 1–4096) |
| `AZURE_OPENAI_TEMPERATURE` | 0.7 (範圍 0–2) |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | 0.002 美元；未快取輸入的示意費率 |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | 0.008 美元；示意輸出費率 |

## 成本與安全性限制

成本顯示是 <strong>估算值</strong>, 而非 Azure 帳單金額。此估算會將 API token
用量乘以設定費率，且未計入快取輸入折扣、
區域/SKU 差異、稅金、價格變動或失敗後/重試的呼叫。
使用其他模型或 SKU 時，請覆寫 <strong>兩項費率</strong> ，並確認目前的
[Azure OpenAI 定價](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

舉例來說，以預設費率計算，100 個請求各使用 500 個未快取輸入 token 和 200 個輸出 token，
費用為 `100 × (500/1000 × .002 + 200/1000 × .008) = $0.26`.
Key Vault 作業與/儲存會產生個別費用。沒有固定的 $50/月
費用；此本機 CLI 與範本不包含託管運算。

此保存庫使用部署主體的存取原則；這不是 RBAC 或
受控識別應用程式範例。教學用途會使用公用端點和 API 金鑰驗證。
調整權限，並在改作正式環境用途前，加入適當的身分識別、/網路
控制措施。

## 實作練習

### 1. 驗證對話內容並重設

**啟動:** 正在執行的 CLI。 **目標:** 觀察對話記錄。
說「記住 cedar 這個字」，接著問「我請你記住哪個字？」
執行 `stats`；兩輪成功的對話應計為交換了兩則訊息。
執行 `clear` 和 `stats`；交換訊息數應為零 (token 總數仍會保留).
模型的確切措辭並非固定。

### 2. 變更回應限制

**啟動:** 並結束 CLI，但保留相同的 shell。
執行 `export AZURE_OPENAI_MAX_TOKENS=100`，重新啟動 `python src/chat.py`，並要求
簡短說明 azd。確認橫幅顯示 100。
使用 `unset AZURE_OPENAI_MAX_TOKENS`恢復原設定。較小的回應限制不會
減少已傳送的歷史訊息 token。

### 常見問題

- **缺少環境變數:** 佈建不會匯出 shell 值；
  請重複執行匯出步驟。新的終端機也需要重新設定。
- **讀取 Key Vault 時發生 403:** 請確認 Azure CLI 訂閱/登入狀態，以及主體是否列於
  保存庫存取原則中。原則變更可能需要一些時間才會生效。
- **推論時發生 404:** 請檢查部署名稱、端點和部署狀態。
- **推論時發生 429:** 請等候速率限制重設；並確認區域模型配額。
  CLI 會從對話記錄中移除失敗的對話輪次，因此重試不會重複計入。
- **內容長度:** 此範例不會截短過長的對話；請使用 `clear`.
- **模型無法使用/或已淘汰:** 請查閱目前的模型可用性，並一併更新
  模型/版本/與 SKU；API 版本和模型版本是不同的設定。

## 清除資源與後續步驟

```bash
azd down
unset AZURE_OPENAI_API_KEY
```

Key Vault 軟刪除保留期限為七天；清除需要另外的權限。
此專案沒有提交測試套件；請勿執行不存在的 `pytest tests/` 命令。
擴充程式碼前，請先新增模擬 API 測試。

[容器範例](../../../../examples/container-app) · [零售架構藍圖](../retail-scenario.md) ·
[課程首頁](../../README.md) · [回報問題](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->