# Azure OpenAI 聊天 — 本機 CLI 與 AZD 基礎設施

**程度:** 中級 · **時間:** 35–60 分鐘，包括設定

此範例會佈建一個 **Azure OpenAI 資源及 Key Vault**, 然後執行一個
互動式 Python 聊天 CLI <strong>在你的電腦上</strong>. 它不會託管網頁應用程式
或 Container App。預設模型為 `gpt-4.1`，版本為 `2025-04-14`，
`GlobalStandard` 部署容量為 20。佈建前，請先檢查
所選區域目前的可用性及配額；模型生命週期日期可能會變更。

## 學習目標

- 使用 Bicep 和 azd 佈建模型基礎設施。
- 從 Key Vault 取得 API 金鑰，而不將其放入部署輸出。
- 傳送 Chat Completions 請求並維護對話記錄。
- 理解 token 數量及成本估算的限制。

```mermaid
flowchart LR
    Deploy[azd provision + Bicep] --> AOAI[Azure OpenAI deployment]
    Deploy --> KV[Key Vault stores endpoint + API key]
    Shell[Your authenticated Azure CLI] -->|Read secret into local environment| KV
    Chat[Local Python chat CLI] -->|HTTPS + API key| AOAI
```

此範例沒有受控身分執行階段整合、多區域容錯移轉、自訂
速率限制器、串流模式或託管運算資源。OpenAI SDK
會對可重試的失敗最多重試兩次；CLI 會回報仍然出現的錯誤。

## 先決條件

- 目前穩定版的 [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (審閱時發佈的版本：1.37.2).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.10+** (建議使用 3.11) 以及虛擬環境。
- 具有建立 Cognitive Services 和 Key Vault
  資源、部署模型及讀取保存庫密碼權限的 Azure 訂閱。
- 區域可用性及 `GlobalStandard` 適用於 `gpt-4.1`的配額。存取要求
  視乎訂閱及功能而定；無法保證審批所需時間。

```bash
azd version
az version
python --version
azd auth login
az login
```

這些是獨立的驗證工作階段。執行以下指令前，請在兩個
工具中選取相同的訂閱。

## 快速開始 (Bash)

在儲存庫根目錄執行：

```bash
cd examples/azure-openai-chat
azd env new myopenai
azd provision
```

選擇支援的區域。佈建會建立資源群組、OpenAI 帳戶、
模型部署、Key Vault，以及 `openai-endpoint`/`openai-api-key` 密碼。
在 <strong>沒有需要部署的服務</strong> 於 `azure.yaml`.

載入非機密輸出，並將密碼擷取至目前的 shell：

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

在 PowerShell 中，使用 `.\.venv\Scripts\Activate.ps1` 啟動，並使用以下方式設定環境
變數： `$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT`
(模型亦同樣設定)。使用以下方式擷取 API 金鑰：
`$env:AZURE_OPENAI_API_KEY = az keyvault secret show --vault-name $KV_NAME --name openai-api-key --query value -o tsv`.
先設定 `$KV_NAME = azd env get-value AZURE_KEY_VAULT_NAME` 。

不要列印、提交或將 API 金鑰貼到問題報告中。CLI 會讀取程序的
環境變數；它 <strong>不會</strong> 擷取 Key Vault 密碼或載入 `.env` 檔案。
`config.py` 會在啟動時驗證端點、token 上限及溫度。

預期輸出 (內容及用量會有所不同):

```text
Azure OpenAI Chat Application
Model: gpt-4.1
...
You: Say hello in one sentence.
Assistant: Hello! How can I help you today?
[Tokens: ... | Cost: $...]
```

指令： `stats` 顯示總計， `clear` 清除對話記錄，而
`quit`/`exit` 結束工作階段。沒有 `--stream`, `--show-tokens`, `tokens`,
或 `cost` 指令。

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

成功：API 回傳 HTTP 200，並包含 `choices[0].message.content` 和 `usage`;
保存庫列出 `openai-api-key` 和 `openai-endpoint`。單靠成功的 ARM 部署
並不能驗證推論功能。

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

如要更改已佈建模型/版本/容量，請編輯以下檔案中的預設值：
`infra/main.bicep` 然後執行 `azd provision`。在你的 `AZURE_OPENAI_MODEL` shell 中設定
只會選取 <strong>現有的部署名稱</strong>; 不會部署另一個模型。

| 執行階段變數 | 預設值 / 來源 |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | 必填；azd 非機密輸出 |
| `AZURE_OPENAI_API_KEY` | 必填；從 Key Vault 擷取 |
| `AZURE_OPENAI_MODEL` | `gpt-4.1`；Azure 部署名稱 |
| `AZURE_OPENAI_MAX_TOKENS` | 800 (驗證範圍 1–4096) |
| `AZURE_OPENAI_TEMPERATURE` | 0.7 (範圍 0–2) |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | 0.002 美元；示範用的非快取輸入費率 |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | 0.008 美元；示範用的輸出費率 |

## 成本及安全限制

成本顯示只是 <strong>估算</strong>, 並非 Azure 賬單。它將 API token
用量乘以設定的費率，並沒有計入快取輸入折扣、
區域/SKU 差異、稅項、價格變動或失敗/重試的呼叫。
使用其他模型或 SKU 時，請覆寫 <strong>兩項費率</strong> 並查閱最新的
[Azure OpenAI 定價](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

例如，以預設費率計算，100 次請求各使用 500 個非快取輸入 token 和 200 個輸出 token，
費用為 `100 × (500/1000 × .002 + 200/1000 × .008) = $0.26`.
Key Vault 操作/儲存空間會另行收費。此本機 CLI 並無固定的每 $50/月 50 美元
費用，而且範本中沒有託管運算資源。

保存庫對執行部署的主體使用存取原則；這不是 RBAC 或
受控身分應用程式範例。此範例使用公用端點和 API 金鑰驗證
作教學用途。將其改用於生產環境前，請限制權限並加入適當的身分/網絡
控制措施。

## 實作練習

### 1. 驗證並重設上下文

**起點:** 正在執行的 CLI。 **目標:** 觀察歷史記錄。
輸入「記住 cedar 這個詞」，然後問「我叫你記住哪個詞？」
執行 `stats`；兩次成功的對話應計為兩次訊息交換。
執行 `clear` 及 `stats`；訊息交換次數應為零 (token 總數會保留).
模型的確切措辭並非固定。

### 2. 更改回應上限

**起點:** 退出 CLI，但保留同一個 shell。
執行 `export AZURE_OPENAI_MAX_TOKENS=100`，重新啟動 `python src/chat.py`，然後要求
簡短解釋 azd。檢查橫幅是否顯示 100。
使用以下指令還原： `unset AZURE_OPENAI_MAX_TOKENS`。較小的回應上限不會
減少已傳送的歷史記錄 token。

### 常見問題

- **缺少環境變數:** 佈建不會匯出 shell 值；
  請重複匯出步驟。開啟新終端機後需要再次設定。
- **讀取 Key Vault 時出現 403:** 檢查 Azure CLI 訂閱/登入狀態及
  保存庫存取原則中的主體。原則變更可能需要一段時間才會生效。
- **推論時出現 404:** 檢查部署名稱、端點及部署狀態。
- **推論時出現 429:** 等待速率限制重設；檢查區域模型配額。
  CLI 會從歷史記錄中移除失敗的對話，以免重試時重複。
- **上下文長度:** 此範例不會截短冗長對話；請使用 `clear`.
- **模型不可用/已淘汰:** 查閱目前的模型可用性，並一併更新
  模型/版本/SKU；API 版本和模型版本是不同的設定。

## 清理及後續步驟

```bash
azd down
unset AZURE_OPENAI_API_KEY
```

Key Vault 的虛刪除保留期為七天；永久清除需要獨立權限。
儲存庫中沒有已提交的測試套件；請勿執行不存在的 `pytest tests/` 指令。
擴充程式碼前，請加入模擬 API 測試。

[容器範例](../../../../examples/container-app) · [零售架構藍圖](../retail-scenario.md) ·
[課程首頁](../../README.md) · [回報問題](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->