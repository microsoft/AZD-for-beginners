# 無密碼 Azure OpenAI 聊天

此中級範例會建立一個 **專用的 Microsoft Foundry 帳戶、專案
及模型部署**, 然後在你的電腦上執行 Python 聊天 CLI。此範例使用
Microsoft Entra 登入及 OpenAI **v1 Responses API**. 不需要 API 金鑰、密碼、
Key Vault 秘密，或代管聊天應用程式。

預設值為 `gpt-6.1-sol`，版本 `2026-09-29`, `GlobalStandard`，容量為 10。
Azure 模型目錄於 `GenerallyAvailable` 在美國東部 2 區列出此版本
截至 2026 年 12 月 10 日。可用性及配額視乎你的訂用帳戶而定。部署前請查看
最新目錄及 [模型生命週期指引](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
；請勿選用已棄用或已退役的版本。

## 你將學到的內容

- 使用 azd/Bicep。
- 授予已登入的身分 `Cognitive Services OpenAI User` 存取權。
- 使用自動權杖重新整理，而不在應用程式中儲存認證。
- 在本機保留對話記錄，並解讀用量，而不捏造費用。

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## 先決條件

使用目前穩定版的 [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(已檢查的版本： **1.40.2**)、Azure CLI 及 Python **3.11+**. 執行
部署的人員必須獲准建立 Foundry 資源、模型部署及
角色指派。推論使用已登入的身分，而非僅憑資源管理
權限。

```bash
azd auth login
az login
azd version
az version
```

為每個工具選取目標訂用帳戶。請勿將權杖或帳戶
詳情複製到原始碼、螢幕截圖、問題報告或 PR 描述中。

## 部署及執行

在儲存庫根目錄初始化範例環境：

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

接受前請檢視資源及角色指派的變更。此範例沒有
應用程式服務會由 `azure.yaml`; `azd provision` 建立基礎設施。
專案名稱為 `chat-learning` 位於新建立的帳戶內。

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

預期結果：會顯示模型名稱及權杖上限，然後是 `You:`。請提出一個
簡短的問候。成功的回應會包含文字及非零的權杖數量。
SDK 使用 `DefaultAzureCredential` 並會自動重新整理權杖。
帳戶已停用本機金鑰驗證。

指令： `stats`, `clear`，以及 `quit`/`exit`. `clear` 會移除對話記錄
但保留工作階段用量總數。請求會設定 `store=False`；應用程式
只會在記憶體中保留其記錄。這並不保證服務端不會記錄
或保留資料：請查閱服務的資料處理政策。

## 配置及費用

| 執行階段變數 | 含義 |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | 必填的 HTTPS 資源端點，不含 API 路徑 |
| `AZURE_OPENAI_MODEL` | 部署名稱；預設值為 `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | 包含推理內容的輸出上限；預設值為 4096，範圍為 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | 可選的每 1,000 個輸入權杖美元費率 |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | 可選的每 1,000 個輸出權杖美元費率 |

設定 <strong>兩項</strong> 價格，或兩者皆不設定。若未設定，CLI 會回報 `not configured`,
而非容易誤導的零美元估算。費率絕不會根據部署
名稱推斷。已設定的估算不會計及快取輸入折扣、SKU/區域
差異、重試或稅項；請核實 [最新價格](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

如要選擇其他目前可用的模型，請變更 `openAIModelName`, `openAIModelVersion`,
及 `openAICapacity` 在 `infra/main.bicep`中檢查目錄生命週期/SKU/配額，並
重新佈建。執行階段模型變數只會選取現有部署。
此範例刻意不設定 temperature，因為並非所有
推理模型都支援。此範例使用 `max_output_tokens` 而非舊版 `max_tokens`.

## 驗證及疑難排解

```bash
python -m unittest discover -s tests -p "test_*.py"
```

這些是模擬的迴歸測試，並非雲端推論的證明。請在佈建後執行 CLI，以驗證即時推論。透過要求模型記住
來測試上下文，然後詢問你提供的字詞。
`cedar`模型措辭可能有所不同。

- **403:** 檢查已登入的租用戶及 `Cognitive Services OpenAI User` 角色；
  新的角色指派可能需要數分鐘才會生效。
- **404:** 檢查端點、部署名稱、模型狀態及所選環境。
- **429:** 等待並確認區域配額。失敗的回合不會加入本機記錄。
- **回應不完整:** 提高輸出權杖預算，或檢查內容篩選器。
- **對話過長:** 使用 `clear`；此範例不會裁剪上下文。

本範例為教學用途啟用了公用端點。建立代管服務前，請加入應用程式驗證、網絡
控制、評估、監察及持久化功能。
此專案不會部署代理程式、自動故障轉移或生產環境強化措施。

## 清理

在此範例目錄中，確認前請檢視確切資源：

```bash
azd down
```

**遷移:** 舊版修訂建立了以 API 金鑰驗證的 OpenAI 帳戶及 Key
Vault。此修訂會建立另一種無密碼帳戶/專案拓撲。
使用 <strong>新環境</strong>, 然後另行檢視並移除任何舊環境；
增量重新部署不會自動刪除舊的 Key Vault/秘密。

[v1 API 及驗證](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [範例索引](../README.md) · [課程首頁](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->