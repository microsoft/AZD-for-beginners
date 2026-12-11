# Azure OpenAI 聊天 — 本機 CLI 及 AZD 基礎架構

**程度:** 中級 · **時間:** 包括設定需時 35–60 分鐘

此範例會佈建一個 **Azure OpenAI 資源及 Key Vault**, 然後在你的電腦上執行
互動式 Python 聊天 CLI **。**. 此範例不會託管網頁應用程式
，亦不會建立 Container App。預設模型為 `gpt-4.1`，版本 `2025-04-14`，
`GlobalStandard` 部署容量為 20。佈建前，請查看所選區域目前的可用性及配額
；模型生命週期日期可能會變更。

## 學習目標

- 使用 Bicep 及 azd 佈建模型基礎架構。
- 從 Key Vault 擷取 API 金鑰，不將其放入部署輸出。
- 傳送 Chat Completions 要求並維護對話記錄。
- 理解 token 數量及成本估算的限制。

```mermaid
flowchart LR
    Deploy[azd provision + Bicep] --> AOAI[Azure OpenAI deployment]
    Deploy --> KV[Key Vault stores endpoint + API key]
    Shell[Your authenticated Azure CLI] -->|Read secret into local environment| KV
    Chat[Local Python chat CLI] -->|HTTPS + API key| AOAI
```

此範例沒有受控識別執行階段整合、多區域容錯移轉、自訂
速率限制器、串流模式或託管運算。OpenAI SDK
遇上可重試的失敗時最多會重試兩次；CLI 會回報其餘錯誤。

## 先決條件

- 目前最新穩定版 [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (截至審閱時已發佈的版本：1.37.2).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.10+** (建議使用 3.11) 及虛擬環境。
- 具備建立 Cognitive Services 及 Key Vault
  資源、部署模型和讀取保存庫秘密權限的 Azure 訂閱。
- 區域可用性及 `GlobalStandard` 配額 `gpt-4.1`。存取要求
  視乎訂閱及功能而定；審批時間並無保證。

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

請在儲存庫根目錄執行：

```bash
cd examples/azure-openai-chat
azd env new myopenai
azd provision
```

選擇支援的區域。佈建時會建立資源群組、OpenAI 帳戶、
模型部署、Key Vault 及 `openai-endpoint`/`openai-api-key` 秘密。
無 <strong>服務需要部署</strong> 。 `azure.yaml`.

載入非秘密輸出，並將秘密擷取至目前的殼層：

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

在 PowerShell 中，使用 `.\.venv\Scripts\Activate.ps1` 啟用，並以
設定環境變數 `$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT`
(，模型亦以相同方式設定)。使用
`$env:AZURE_OPENAI_API_KEY = az keyvault secret show --vault-name $KV_NAME --name openai-api-key --query value -o tsv`.
擷取 API 金鑰。 `$KV_NAME = azd env get-value AZURE_KEY_VAULT_NAME` 先設定。

不要列印、提交或將 API 金鑰貼到問題報告中。CLI 會讀取程序
環境變數；不會 <strong>自行</strong> 擷取 Key Vault 秘密或載入 `.env` 檔案。
`config.py` 會在啟動時驗證端點、token 限制及溫度。

預期輸出 (內容及用量會有所不同):

```text
Azure OpenAI Chat Application
Model: gpt-4.1
...
You: Say hello in one sentence.
Assistant: Hello! How can I help you today?
[Tokens: ... | Cost: $...]
```

命令： `stats` 顯示總計， `clear` 清除對話記錄，而
`quit`/`exit` 則 `--stream`, `--show-tokens`, `tokens`,
或 `cost` 結束工作階段。

## 驗證部署

載入上述殼層變數後：

```bash
curl --fail-with-body \
  "${AZURE_OPENAI_ENDPOINT%/}/openai/deployments/${AZURE_OPENAI_MODEL}/chat/completions?api-version=2024-10-21" \
  -H "Content-Type: application/json" \
  -H "api-key: $AZURE_OPENAI_API_KEY" \
  -d '{"messages":[{"role":"user","content":"Say hello!"}],"max_tokens":50}'

az keyvault secret list --vault-name "$KV_NAME" --query "[].name" -o table
```

成功：API 會傳回 HTTP 200，並顯示 `choices[0].message.content` 及 `usage`;
保存庫會列出 `openai-api-key` 及 `openai-endpoint`。ARM 部署成功
本身並不能驗證推論功能。

## 檔案及設定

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

如要變更已佈建的模型/版本/容量，請編輯
`infra/main.bicep` 中的預設值，並執行 `azd provision`。設定 `AZURE_OPENAI_MODEL` 只會在你的
殼層中選取一個 <strong>現有部署名稱</strong>; ，不會部署另一個模型。

| 執行階段變數 | 預設值 / 來源 |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | 必需；azd 非秘密輸出 |
| `AZURE_OPENAI_API_KEY` | 必需；從 Key Vault 擷取 |
| `AZURE_OPENAI_MODEL` | `gpt-4.1`；Azure 部署名稱 |
| `AZURE_OPENAI_MAX_TOKENS` | 800 (驗證範圍為 1–4096) |
| `AZURE_OPENAI_TEMPERATURE` | 0.7 (範圍為 0–2) |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | 0.002 美元；未快取輸入的示例費率 |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | 0.008 美元；輸出的示例費率 |

## 成本及安全限制

成本顯示是 <strong>估算值</strong>, ，並非 Azure 帳單。計算方式是將 API token
用量乘以設定的費率，且不計入快取輸入折扣、
區域/SKU 差異、稅項、價格變動或失敗後/重試的呼叫。
使用其他模型或 SKU 時，請覆寫 <strong>兩項費率</strong> ，並核實目前的
[Azure OpenAI 定價](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

舉例而言，以預設費率計算，100 個要求各使用 500 個未快取輸入 token 及 200 個輸出 token，
費用為 `100 × (500/1000 × .002 + 200/1000 × .008) = $0.26`.
Key Vault 操作及/儲存會另行收費。每個 $50/月
不會有此本機 CLI 的固定費用，範本亦不會託管運算資源。

保存庫會使用存取原則授權部署主體；這並非 RBAC 或
受控識別應用程式範例。此範例使用公用端點及 API 金鑰驗證作教學用途。
改作生產用途前，請限制權限並加入適當的識別/網絡
控制。

## 實作練習

### 1. 驗證對話上下文並重設

**開始:** 執行 CLI。 **目標:** 觀察對話記錄。
說「記住 cedar 這個詞」，然後問「我剛才叫你記住甚麼詞？」
執行 `stats`；兩輪成功對話應計為兩則往返訊息。
執行 `clear` 及 `stats`；往返訊息數應為零 (，但 token 總數會保留).
模型的確切措辭並非固定。

### 2. 更改回應限制

**開始:** 退出 CLI，但保留同一個殼層。
執行 `export AZURE_OPENAI_MAX_TOKENS=100`，重新啟動 `python src/chat.py`，然後要求
簡短解釋 azd。檢查橫幅是否顯示 100。
使用 `unset AZURE_OPENAI_MAX_TOKENS`還原。較小的回應限制不會
減少已傳送的歷史記錄 token。

### 常見問題

- **缺少環境變數:** 佈建不會匯出殼層變數；
  請重複匯出步驟。開啟新的終端機時需要再次設定。
- **讀取 Key Vault 時出現 403:** 確認 Azure CLI 訂閱/登入狀態，以及保存庫存取原則中的
  主體。原則變更可能需要時間才會生效。
- **推論時出現 404:** 檢查部署名稱、端點及部署狀態。
- **推論時出現 429:** 等待速率限制重設；確認區域模型配額。
  CLI 會從記錄中移除失敗的對話輪次，避免重試時重複加入。
- **上下文長度:** 此範例不會截短過長的對話；請使用 `clear`.
- **模型不可用/或已停用:** 請查閱目前的模型可用性，並一併更新
  模型/版本/及 SKU；API 版本與模型版本是不同的設定。

## 清理及後續步驟

```bash
azd down
unset AZURE_OPENAI_API_KEY
```

Key Vault 軟刪除保留期為七日；清除資源需要另外的權限。
儲存庫中沒有已提交的測試套件；不要執行不存在的 `pytest tests/` 命令。
擴充程式碼前，請先加入模擬 API 測試。

[Container 範例](../../../../examples/container-app) · [零售架構藍圖](../retail-scenario.md) ·
[課程首頁](../../README.md) · [回報問題](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->