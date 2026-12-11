# 2. 驗證範本

> 本指引已於 2026 年 11 月 4 日，依據 AZD 1.37.2 和目前的範例進行檢視。螢幕擷取畫面僅供參考；入口網站導覽、範本預設值和服務可用性可能會有所變動。本次檢視未進行即時 Azure 部署。

> [!TIP]
> **完成本模組後，您將能夠：**

    - [ ] Identify the sample's prerequisites and intended resources
    - [ ] Deploy the selected template into an intentional environment
    - [ ] Verify the application and agent behavior separately from deployment success
    - [ ] **Lab 2:** Record evidence of a working baseline, or an actionable deployment blocker

---

## 1. 檢查必要條件

[Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) 會使用範本的設定、基礎結構和程式碼來管理應用程式部署。檢查您安裝的版本：

```bash
azd version
```

如有需要，請使用[目前的安裝／更新指示](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)。經檢視的範例指定 AZD `>=1.14.0`，但建議使用目前受支援的版本。選用 AI 擴充功能有各自的版本需求；此範例的一般 `azd up` 工作流程不需要 agents 擴充功能。

在佈建之前，請閱讀範例的 [Azure 帳戶設定](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/azure_account_setup.md)和[部署指南](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deployment.md)。確認您的訂用帳戶、權限、模型可用性、區域配額和預期費用。Azure 免費帳戶不保證能存取或免費使用每項必要服務。

## 2. 開啟所選範例

使用在模組 1 中初始化的 [開始使用 AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents) 存放庫。如果您尚未初始化，請選擇下列其中一種替代方式：

- 開啟範例的 [Codespace](https://github.com/codespaces/new/Azure-Samples/get-started-with-ai-agents)。
- 複製範例並遵循其本機／開發容器設定指示。
- 在<strong>空白目錄</strong>中執行：

```bash
azd init --template Azure-Samples/get-started-with-ai-agents .
```

請勿在現有專案上再初始化第二個範本。後續命令請從包含 `azure.yaml` 的範例根目錄執行，而不是從課程存放庫根目錄執行。

此範例會在 Container Apps 中託管由代理程式支援的聊天應用程式，並佈建支援性的 Foundry 資源。請檢視目前的架構和選用服務，不要將舊螢幕擷取畫面視為確切的資源清單。

![架構示意圖](../../../../../translated_images/zh-TW/architecture.8cec470ec15c65c7.webp)

## 3. 審慎部署

```bash
azd auth login
azd up
```

檢視提示：

1. 選擇唯一的 AZD 環境名稱。
2. 選取預定使用的訂用帳戶，而不要單純選擇第一個出現的訂用帳戶。
3. 選取支援所需模型／版本／SKU 且符合您配額的區域。
4. 閱讀佈建、部署和部署後掛勾的輸出。

經檢視的預設值包括 `gpt-5-mini`、版本 `2025-08-07` 和 `GlobalStandard`。請檢查您初始化的範本以及[支援的模型／區域組合](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support)。沒有任何區域能保證一定可用。

部署所需時間會有所不同。如果佈建失敗，請保留錯誤資訊，並在重試之前修正原因。請勿將刪除部署或永久清除資源當作通用的疑難排解步驟。

## 4. 驗證應用程式

```bash
azd show
```

開啟 `api_and_frontend` 的端點，或在 [Azure 入口網站](https://portal.azure.com/)中，前往部署資源群組內的 Container App。如果需要登入，請遵循範例的存取／驗證指示；請勿為了讓基本測試通過而停用驗證。

![應用程式畫面示意圖](../../../../../translated_images/zh-TW/03-test-application.471910da12c3038e.webp)

嘗試幾個[範例問題](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/sample_questions.md)：

- 一般事實問題。
- 答案應該出現在範例上傳文件中的問題。
- 無法從這些文件中回答的問題。

確認 UI 載入、API 有回應、檢索使用預期資料、引用內容與來源內容相符，而且妥善處理無法回答的問題。單獨出現成功的 `azd up` 訊息，並不能證明這些結果都已達成。

## 5. 檢查已部署的代理程式

在 [Foundry 入口網站](https://ai.azure.com/)中開啟您的專案。在經檢視的入口網站流程中，選取<strong>建置</strong>，然後選取<strong>代理程式</strong>，並找到由範例建立的代理程式。導覽標籤可能會有所變動。

記錄：

- 代理程式名稱和版本。
- 其設定的模型部署。
- 實際指示和已啟用的工具。
- 已連接哪些檔案或搜尋索引，以及設定是否成功完成。

經檢視的範例在其評估測試中使用 `agent_name:agent_version` 格式的代理程式識別碼。請勿將舊螢幕擷取畫面中的傳統代理程式／執行緒識別碼複製到較新的 API 工作流程中。

將上傳的文件與您初始化版本中的 `src/files/` 進行比較。較早的螢幕擷取畫面顯示 32 個檔案；這個數量不保證是目前的預設值。請根據實際的合成來源資料，確認任何關於範例客戶／產品的答案；本練習請勿上傳真實客戶資料。

## 6. 與遊樂場比較

在 Foundry 中開啟所選代理程式的遊樂場，並提出相同的檢索問題。比較已設定的代理程式版本、工具、引用和回答品質與已部署的應用程式。

回應具有機率性；逐字相同並非判斷標準。如果結果差異很大，請確認應用程式和遊樂場是否以相同的專案、代理程式／版本和知識來源為目標。

## 7. 檢查可觀測性的必要條件

範例的[可觀測性指南](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md)是追蹤、評估和紅隊測試設定的依據。

在經檢視的基礎結構預設值中，Application Insights 已啟用，但<strong>用戶端追蹤已停用</strong>（`ENABLE_AZURE_MONITOR_TRACING=false`）。建立監視資源並不能證明應用程式正在匯出追蹤資料。模組 5 將介紹如何啟用追蹤並產生測試要求。

使用 Container App 的應用程式記錄來調查啟動／API 錯誤。在 Foundry 中，檢查代理程式可用的追蹤和監視檢視。評估項目需要相關設定、受支援的評估器／區域，以及實際要求；不保證每次執行都會自動出現評估項目。

除非已檢視其隱私權、保留、存取和遮蔽需求，否則請保持提示／回應內容擷取功能停用。

## 8. 了解環境值

AZD 會將所選環境儲存在 `.azure/<environment-name>/` 下。您可以使用下列命令讀取持續性輸入和部署輸出：

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

`azd env get-values` 會列出所有值，其中可能包含敏感設定。請勿將該輸出貼到公開問題或記錄中。

AZD 在執行命令／掛勾時會使用所選環境，而處理序環境變數也可能影響命令和範本。但這<strong>不會</strong>將值匯出至父 Shell 或每個獨立啟動的 Python 處理序。請遵循範例的[本機開發指示](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/local_development.md)。

範本預設值可以套用在 `infra/main.parameters.json` 中，而不會顯示為明確的本機值。設定任意變數不會改變基礎結構，除非範本有使用該變數。

例如，若要明確選取經檢視的模型預設值：

```bash
azd env set AZURE_AI_AGENT_MODEL_NAME gpt-5-mini
azd env set AZURE_AI_AGENT_MODEL_VERSION 2025-08-07
azd env set AZURE_AI_AGENT_DEPLOYMENT_SKU GlobalStandard
azd provision --preview
azd up
```

請先檢查相容性、容量、可用性和計畫變更。基礎結構更新需要進行佈建；僅執行 `azd deploy` 並不足夠。變更為受支援的模型，通常不需要拆除整個應用程式。

`azd env refresh` 會擷取可存取環境的部署輸出；它不會重建所有自訂輸入、同步處理秘密，或取代設定管理。

## 9. 記錄您的基準狀態

- [ ] 已確認正確的環境、訂用帳戶、區域和模型。
- [ ] 佈建、部署和必要的設定掛勾均已完成，且沒有尚未解決的錯誤。
- [ ] 已檢查應用程式存取、聊天、檢索和引用。
- [ ] 已識別代理程式／版本和知識來源。
- [ ] 已記錄可觀測性的必要條件和任何尚未解決的阻礙。

繼續閱讀[解構範本](3-Deconstruct-AI-Template.md)。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->