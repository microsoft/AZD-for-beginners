# 無密碼 Azure OpenAI 聊天

這個中階範例會建立一個 **專用的 Microsoft Foundry 帳戶、專案，
以及模型部署**, 然後在你的電腦上執行 Python 聊天 CLI。它使用
Microsoft Entra 登入及 OpenAI **v1 Responses API**. 不需要 API 金鑰、密碼、
Key Vault 秘密或代管聊天應用程式。

預設值為 `gpt-6.1-sol`，版本 `2026-09-29`, `GlobalStandard`，容量為 10。
Azure 模型目錄顯示此版本於 `GenerallyAvailable` 美國東部 2 區提供
（截至 2026 年 12 月 10 日）。可用性和配額視乎你的訂閱而定。部署前請查看
目前的目錄及 [模型生命週期指引](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
；請勿選擇已棄用或已退役的版本。

## 你將學到的內容

- 使用 azd 和/Bicep 佈建獨立的 Foundry 專案和模型
- 授予已登入的身分 `Cognitive Services OpenAI User` 存取權。
- 使用自動權杖更新，而無須在應用程式中儲存憑證。
- 在本機保留對話記錄，並解讀用量而不虛構費用。

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## 先決條件

使用目前的穩定版 [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(已核對的版本： **1.40.2**)、Azure CLI 及 Python **3.11+**. 執行
部署的帳戶必須獲准建立 Foundry 資源、模型部署及
角色指派。推論會使用已登入的身分，而非單靠資源管理
權限。

```bash
azd auth login
az login
azd version
az version
```

為每項工具選取目標訂閱。請勿將權杖或帳戶
資料複製到原始碼、螢幕截圖、問題報告或 PR 描述中。

## 佈建及執行

在儲存庫根目錄初始化範例的環境：

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

接受前請檢視資源及角色指派的變更。這裡沒有
應用程式服務； `azure.yaml`; `azd provision` 會建立基礎架構。
專案命名為 `chat-learning` 並位於新建的帳戶中。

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

預期結果：會顯示模型名稱和權杖上限，然後顯示 `You:`。請提出
簡短的問候。成功的回應會包含文字和非零的權杖數目。
SDK 會使用 `DefaultAzureCredential` 並自動更新權杖。
帳戶已停用本機金鑰驗證。

指令： `stats`, `clear`和 `quit`/`exit`. `clear` 會移除對話記錄
但會保留工作階段的用量總計。要求會設定 `store=False`；應用程式
只會在記憶體中保留其記錄。這並不保證服務端不會記錄
或保留資料：請查閱服務的資料處理政策。

## 設定及費用

| 執行階段變數 | 含義 |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | 必須提供的 HTTPS 資源端點，不含 API 路徑 |
| `AZURE_OPENAI_MODEL` | 部署名稱；預設值 `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | 包括推理內容的輸出上限；預設值為 4096，範圍為 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | 每 1,000 個輸入權杖的選填美元費率 |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | 每 1,000 個輸出權杖的選填美元費率 |

設定 <strong>兩項</strong> 價格，或兩者皆不設定。若沒有提供，CLI 會顯示 `not configured`,
而非容易令人誤解的零美元估算。費率絕不會根據部署
名稱推算。已設定的估算不會計及快取輸入折扣、SKU/地區
差異、重試或稅項；請核實 [目前價格](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

如要選擇其他目前可用的模型，請變更 `openAIModelName`, `openAIModelVersion`,
和 `openAICapacity` 中的 `infra/main.bicep`，並檢查目錄中的生命週期、/SKU/配額，然後
重新佈建。執行階段模型變數只會選取現有部署。
此範例刻意省略 temperature，因為並非所有
推理模型都支援。它使用 `max_output_tokens` 而非舊版的 `max_tokens`.

## 驗證及疑難排解

```bash
python -m unittest discover -s tests -p "test_*.py"
```

這些是模擬的迴歸測試，並非雲端推論的證明。請在佈建後執行 CLI，
以驗證即時推論。要測試上下文，請要求模型記住
`cedar`，然後再問你提供的是哪個詞。模型措辭會因應模型而異。

- **403:** 檢查已登入的租用戶及 `Cognitive Services OpenAI User` 角色；
  新的角色指派可能需要幾分鐘才會生效。
- **404:** 檢查端點、部署名稱、模型狀態及所選環境。
- **429:** 請稍候並確認區域配額。失敗的回合不會加入本機記錄。
- **回應不完整:** 提高輸出權杖上限，或檢查內容篩選器。
- **對話過長:** 請使用 `clear`；此範例不會縮減上下文。

為方便學習，此範例啟用了公用端點。建立代管服務前，請加入應用程式驗證、網絡
控制、評估、監察及持續性儲存。
此專案不會部署代理、自動容錯移轉或生產環境強化措施。

## 清理

在此範例目錄中，確認前請先檢視確切的資源：

```bash
azd down
```

**遷移:** 較舊的修訂版本會建立以 API 金鑰驗證的 OpenAI 帳戶及 Key
Vault。此修訂版本會建立不同的無密碼帳戶/專案拓撲。
請使用 <strong>新的環境</strong>, 然後另外檢視並移除任何舊環境；
增量重新部署不會自動刪除舊 Key Vault 中的/秘密。

[v1 API 及驗證](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [範例索引](../README.md) · [課程首頁](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->