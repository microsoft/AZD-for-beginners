# 無密碼 Azure OpenAI 聊天

這個中階範例會建立一個 **專用的 Microsoft Foundry 帳戶、專案，
以及模型部署**, 接著在你的電腦上執行 Python 聊天 CLI。它使用
Microsoft Entra 登入與 OpenAI **v1 Responses API**. 不需要 API 金鑰、密碼、
Key Vault 秘密或託管式聊天應用程式。

預設值為 `gpt-6.1-sol`，版本 `2026-09-29`, `GlobalStandard`，容量為 10。
Azure 模型目錄回報此版本 `GenerallyAvailable` 位於 East US 2
，截至 2026 年 12 月 10 日。可用性和配額取決於你的訂用帳戶。部署前請查看
目前的目錄和 [模型生命週期指南](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
；請勿選擇已淘汰或退役的版本。

## 你將學到什麼

- 使用 azd 和/Bicep 佈建隔離的 Foundry 專案與模型。
- 授予已登入的身分 `Cognitive Services OpenAI User` 存取權。
- 使用自動權杖更新，而不在應用程式中儲存憑證。
- 在本機保留對話記錄，並解讀用量而不臆測費用。

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## 先決條件

使用目前穩定版 [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(已檢查的版本： **1.40.2**)、Azure CLI 和 Python **3.11+**. 執行
部署的帳戶必須獲准建立 Foundry 資源、模型部署和
角色指派。推論使用已登入的身分，而非僅使用資源管理
權限。

```bash
azd auth login
az login
azd version
az version
```

為每個工具選取預定使用的訂用帳戶。請勿將權杖或帳戶
詳細資料複製到原始碼、螢幕擷取畫面、問題回報或 PR 說明中。

## 佈建並執行

在存放庫根目錄中，初始化範例的環境：

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

接受前請檢查資源和角色指派的變更。此範例沒有
應用程式服務 `azure.yaml`; `azd provision` 會建立基礎結構。
專案名稱為 `chat-learning` ，且位於新建立的帳戶中。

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

預期結果：顯示模型名稱和權杖限制，接著顯示 `You:`。請詢問一個
簡短的問候。成功的回應會包含文字和非零的權杖數量。
SDK 使用 `DefaultAzureCredential` 並自動更新權杖。
帳戶已停用本機金鑰驗證。

指令： `stats`, `clear`，以及 `quit`/`exit`. `clear` 會移除對話記錄
但會保留工作階段的用量總計。要求會設定 `store=False`；應用程式
只會在記憶體中保留對話記錄。這不代表服務端完全不會
記錄或保留資料：請查看服務的資料處理政策。

## 組態與費用

| 執行階段變數 | 意義 |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | 必要的 HTTPS 資源端點，不含 API 路徑 |
| `AZURE_OPENAI_MODEL` | 部署名稱；預設值為 `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | 包含推理內容的輸出預算；預設值為 4096，範圍為 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | 選填的每 1,000 個輸入權杖美元費率 |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | 選填的每 1,000 個輸出權杖美元費率 |

設定 <strong>兩項</strong> 價格，或兩者皆不設定。若未設定，CLI 會回報 `not configured`,
而非容易誤導人的零美元估算。費率不會根據部署
名稱推算。設定的估算不會納入快取輸入折扣、SKU/區域
差異、重試或稅金；請確認 [目前價格](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

若要選擇其他目前的模型，請變更 `openAIModelName`, `openAIModelVersion`,
和 `openAICapacity` 中的 `infra/main.bicep`，並檢查目錄中的生命週期、/SKU/配額，然後
重新佈建。執行階段的模型變數只會選取現有部署。
此範例刻意省略 temperature，因為並非所有
推理模型都支援。此範例使用 `max_output_tokens` 而非舊版 `max_tokens`.

## 驗證與疑難排解

```bash
python -m unittest discover -s tests -p "test_*.py"
```

這些是模擬的迴歸測試，並不能證明雲端推論正常。請在佈建後執行 CLI，
以驗證即時推論。若要測試上下文，請要求它記住
`cedar`，接著詢問你提供了哪個字詞。模型措辭會因模型而異。

- **403:** 檢查已登入的租用戶和 `Cognitive Services OpenAI User` 角色；
  新角色指派可能需要幾分鐘才會生效。
- **404:** 檢查端點、部署名稱、模型狀態和所選環境。
- **429:** 請稍候並確認區域配額。失敗的回合不會加入本機記錄。
- **回應不完整:** 請提高輸出權杖預算或檢查內容篩選器。
- **對話過長:** 請使用 `clear`；此範例不會裁剪上下文。

此學習範例會啟用公用端點。建置託管服務前，請加入應用程式驗證、網路
控制、評估、監控和持續性。
此專案不會部署代理程式、自動容錯移轉或正式環境強化措施。

## 清除資源

在此範例目錄中，確認前請檢查確切的資源：

```bash
azd down
```

**移轉:** 較舊的修訂版本建立了以 API 金鑰驗證的 OpenAI 帳戶和 Key
Vault。此修訂版本會建立不同的無密碼帳戶/專案拓撲。
使用 <strong>新的環境</strong>, ，然後另外檢查並移除任何舊環境；
增量重新部署不會自動刪除舊的保存庫/秘密。

[v1 API 與驗證](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [範例索引](../README.md) · [課程首頁](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->