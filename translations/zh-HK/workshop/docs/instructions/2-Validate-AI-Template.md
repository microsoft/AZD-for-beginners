# 2. 驗證範本

> 已於 2026 年 11 月 4 日根據 AZD 1.37.2 及目前的範例檢視來源指引。螢幕截圖僅供說明；入口網站導覽、範本預設值及服務供應情況均可能變更。本次檢視並未進行即時 Azure 部署。

> [!TIP]
> **完成本模組後，你將能夠：**

    - [ ] Identify the sample's prerequisites and intended resources
    - [ ] Deploy the selected template into an intentional environment
    - [ ] Verify the application and agent behavior separately from deployment success
    - [ ] **Lab 2:** Record evidence of a working baseline, or an actionable deployment blocker

---

## 1. 檢查先決條件

[Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) 會使用範本的設定、基礎結構及程式碼管理應用程式部署。檢查已安裝的版本：

```bash
azd version
```

如有需要，請使用[目前的安裝／更新指示](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)。經檢視的範例指定 AZD `>=1.14.0`，但建議使用目前受支援的版本。選用的 AI 擴充功能有各自的版本要求；此範例的一般 `azd up` 工作流程不需要 agents 擴充功能。

佈建前，請閱讀範例的 [Azure 帳戶設定](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/azure_account_setup.md)及[部署指南](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deployment.md)。確認你的訂用帳戶、權限、模型供應情況、區域配額及預計費用。Azure 免費帳戶並不保證你可以使用每項所需服務，或免費使用這些服務。

## 2. 開啟已選取的範例

使用在模組 1 中初始化的 [Get Started with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents) 存放庫。如果尚未初始化，請選擇以下其中一個替代方法：

- 開啟[範例的 Codespace](https://github.com/codespaces/new/Azure-Samples/get-started-with-ai-agents)。
- 複製範例，並按照其本機／開發容器設定操作。
- 在<strong>空白目錄</strong>中執行：

```bash
azd init --template Azure-Samples/get-started-with-ai-agents .
```

不要在現有專案上初始化第二個範本。後續指令請在包含 `azure.yaml` 的範例根目錄中執行，而不是在課程存放庫根目錄中執行。

此範例會在 Container Apps 中託管由代理程式支援的聊天應用程式，並佈建支援所需的 Foundry 資源。請檢視目前的架構及選用服務，不要將舊螢幕截圖視為確切的資源清單。

![架構示意圖](../../../../../translated_images/zh-HK/architecture.8cec470ec15c65c7.webp)

## 3. 謹慎部署

```bash
azd auth login
azd up
```

檢視提示：

1. 選擇唯一的 AZD 環境名稱。
2. 選取預定使用的訂用帳戶，而非單純選取第一個顯示的訂用帳戶。
3. 選取支援所需模型／版本／SKU 且符合你配額的區域。
4. 閱讀佈建、部署及部署後 Hook 的輸出。

經檢視的預設值包括 `gpt-5-mini`、版本 `2025-08-07` 及 `GlobalStandard`。檢查已初始化的範本及[支援的模型／區域組合](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support)。沒有任何區域可保證在所有情況下都能使用。

部署所需時間各有不同。如果佈建失敗，請保留錯誤訊息，並在重試前修正原因。不要將刪除部署或永久清除資源當作一般疑難排解步驟。

## 4. 驗證應用程式

```bash
azd show
```

開啟 `api_and_frontend` 的端點，或在 [Azure 入口網站](https://portal.azure.com/)的部署資源群組中尋找 Container App。如果需要登入，請按照範例的存取／驗證指示操作；不要為了通過基本測試而停用驗證。

![應用程式畫面示意圖](../../../../../translated_images/zh-HK/03-test-application.471910da12c3038e.webp)

試問幾條[範例問題](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/sample_questions.md)：

- 一條一般事實問題。
- 一條答案應該包含在範例已上載文件中的問題。
- 一條無法從這些文件中找到答案的問題。

確認使用者介面載入、API 有回應、擷取功能使用預期資料、引用內容與來源內容相符，並且系統能妥善處理無法支援的問題。單憑 `azd up` 訊息成功，並不能證明以上結果。

## 5. 檢查已部署的代理程式

在 [Foundry 入口網站](https://ai.azure.com/)中開啟你的專案。在經檢視的入口網站操作流程中，選取 **Build**，然後選取 **Agents**，並找出由範例建立的代理程式。導覽標籤可能會變更。

記錄以下資料：

- 代理程式名稱及版本。
- 其設定的模型部署。
- 實際指示及已啟用的工具。
- 已連結的檔案或搜尋索引，以及設定是否已成功完成。

經檢視的範例使用 `agent_name:agent_version` 格式的代理程式識別碼進行評估測試。不要將舊螢幕截圖中的傳統代理程式／執行緒識別碼複製到較新的 API 工作流程中。

將已上載的文件與你已初始化版本中的 `src/files/` 比較。較早的螢幕截圖顯示 32 個檔案；這並非目前預設值的保證數目。請根據實際的合成來源資料，核實任何有關範例客戶／產品的答案；本練習不要上載真實客戶資料。

## 6. 與 Playground 比較

在 Foundry 中開啟已選取代理程式的 Playground，並提出相同的擷取問題。比較已設定的代理程式版本、工具、引用及答案質素與已部署應用程式的結果。

回應具有機率性；逐字相同並非評估標準。如果結果有顯著差異，請檢查應用程式和 Playground 是否使用相同的專案、代理程式／版本及知識來源。

## 7. 檢查可觀測性的先決條件

範例的[可觀測性指南](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md)是追蹤、評估及紅隊測試設定的準則。

在經檢視的基礎結構預設值中，Application Insights 已啟用，但<strong>用戶端追蹤已停用</strong>（`ENABLE_AZURE_MONITOR_TRACING=false`）。建立監視資源並不能證明應用程式有匯出追蹤資料。模組 5 會介紹如何啟用追蹤及產生測試要求。

使用 Container App 的應用程式記錄檔調查啟動／API 錯誤。在 Foundry 中，檢查代理程式可用的追蹤及監視檢視。評估項目需要相關設定、受支援的評估器／區域及實際要求；不保證每次執行都會自動出現評估項目。

除非已檢視其私隱、保留、存取及編輯要求，否則請保持提示／回應內容擷取功能停用。

## 8. 了解環境值

AZD 會將所選環境儲存在 `.azure/<environment-name>/` 下。你可以使用以下指令讀取持續輸入及部署輸出：

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

`azd env get-values` 會列出所有值，其中可能包括敏感設定。請勿將該輸出貼到公開議題或記錄檔中。

AZD 執行指令／Hook 時會使用所選環境，而處理程序環境變數亦可能影響指令及範本。但這<strong>不會</strong>將值匯出至你的父 Shell 或每個獨立啟動的 Python 程序。請按照範例的[本機開發指示](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/local_development.md)操作。

範本預設值可以在 `infra/main.parameters.json` 中套用，而不會顯示為明確的本機值。設定任意變數並不會改變基礎結構，除非範本有使用該變數。

例如，如要明確選取經檢視的模型預設值：

```bash
azd env set AZURE_AI_AGENT_MODEL_NAME gpt-5-mini
azd env set AZURE_AI_AGENT_MODEL_VERSION 2025-08-07
azd env set AZURE_AI_AGENT_DEPLOYMENT_SKU GlobalStandard
azd provision --preview
azd up
```

請先檢視相容性、容量、供應情況及計劃中的變更。更新基礎結構需要進行佈建；單靠 `azd deploy` 並不足夠。更改為受支援的模型通常不需要拆除整個應用程式。

`azd env refresh` 會擷取可存取環境的部署輸出；它不會重建所有自訂輸入、同步處理秘密，亦不能取代設定管理。

## 9. 記錄基準狀態

- [ ] 已核實正確的環境、訂用帳戶、區域及模型。
- [ ] 佈建、部署及所需的設定 Hook 均已完成，且沒有尚未解決的錯誤。
- [ ] 已檢查應用程式存取、聊天、擷取及引用。
- [ ] 已識別代理程式／版本及知識來源。
- [ ] 已記錄可觀測性的先決條件及任何尚未解決的問題。

繼續前往[解構範本](3-Deconstruct-AI-Template.md)。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->