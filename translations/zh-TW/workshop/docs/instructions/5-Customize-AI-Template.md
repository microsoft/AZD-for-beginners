# 5. 自訂範本

[!TIP]
> **完成本單元後，您將能夠：**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 建立基準

使用前幾個單元中初始化的 [Get Started with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents) 存放庫。在進行任何變更之前，記錄範本修訂版本、AZD 版本、所選環境、模型部署，以及可正常運作的範例問題。

此範例實作的是由代理程式支援的聊天應用程式。光是設定環境變數或儲存其他指示檔案，<strong>並不會</strong>讓它變成雙代理程式零售系統。新增代理程式、工具處理常式、路由、授權及資料存取都需要應用程式程式碼。

在 Foundry 中檢查目前已部署代理程式的指示和工具。測試一個事實性問題、一個擷取問題，以及一個範例資料無法回答的問題。請根據實際來源文件驗證引文，而不是假設流暢的回應就是正確的。

## 5.2 自訂知識擷取

此範本支援以檔案為基礎的擷取，以及選用的 Azure AI Search 整合。請依照[目前的 AI Search 指南](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md)設定索引和工具。

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

啟用服務只是擷取工作的一部分。在上傳自己的資料之前：

1. 確認您有權使用這些文件，並移除敏感資訊。
2. 選擇您所在區域支援的嵌入模型，並設定相容的版本、部署類型和向量維度。
3. 使用範例中記錄的程序建立/填入索引。
4. 設定代理程式的擷取工具以使用該索引。
5. 測試擷取、引文、授權，以及找不到相關文件時的行為。

未確認維度並視需要重建/重新建立向量索引之前，請勿從 `text-embedding-3-small` 切換至其他嵌入模型。像 `retail-products` 這樣的名稱並非已實作的目錄，也不是存取控制原則。

## 5.3 追蹤和監視

請依照[範例的可觀測性指南](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring)。確認所需的 Application Insights 資源和連線已存在；如果要變更基礎結構設定，請使用 `azd up`。

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

傳送測試要求，然後檢查 Container App 的應用程式記錄，以及 Foundry 中代理程式的追蹤檢視。檢查延遲、工具呼叫、錯誤，以及要求與追蹤之間的關聯性。不要只因為部署成功就假設遙測已連線。

除非您已明確檢視同意、遮罩、保留和存取控制，否則請將 `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` 保持停用。即使一般應用程式記錄看似無害，追蹤仍可能包含敏感的工具引數或文件內容。

## 5.4 代理程式評估

此範例的評估進入點現在是 [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py)，而不是 `evals/` 目錄。在範例根目錄中，使用符合其記錄需求的 Python 環境：

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

執行前，請完成[評估必要條件](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md)。測試會從所選的 `.azure/<environment>/.env` 載入設定；請確認已選取預期的環境。重要輸入項目包括：

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`，使用目前範例所需的格式（經檢視的版本使用 `agent_name:agent_version`）
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`，用作評審模型部署

檢查測試以了解評估器選擇、閾值、必要角色和模型成本。執行完成並不代表品質關卡自動通過；請檢查分數、失敗/錯誤案例，以及連結的 Foundry 結果。

### 分開的 AZD 評估擴充功能

上述 Python 測試是<strong>範例專用工作流程</strong>。選用的 `azure.ai.evaluations` 擴充功能是不同的工作流程，具有自己的 `evals/azure.eval.yaml` 設定。它需另外安裝，不包含在一般提供的 `microsoft.foundry` 1.0 套件中：

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

如需完整的擴充功能設定，請參閱[評估工作流程與移轉](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md)。自 agents extension beta.22 起，請勿使用已移除的 `azd ai agent eval` 命令。安裝評估擴充功能不會轉換此範例的 Python 測試，也不會自動建立評估設定。

若要進行獨立的 **GA 託管代理程式練習**，請在本工作坊範例以外的空資料夾中，依照 [Foundry 從本機到雲端逐步解說](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)操作。此流程使用 AZD 1.37.0+、`microsoft.foundry` 套件、Python 3.13+ 和最新版 uv。您將檢查 `azure.yaml`，使用 Agent Inspector 在本機測試、部署原始程式碼以在遠端 Foundry 建置，並在設定 `azd ai eval init --name quality` 之前產生/檢視資料集和評分規準。請勿取代此範例的測試，也不要假設安裝套件會變更其託管模式。

## 5.5 AI 紅隊測試和持續評估

目前的範例提供 [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py)。完成其必要條件，並在執行前檢視預定目標和成本：

```bash
pytest tests/test_red_teaming.py -s
```

使用已授權的測試部署和合成資料。檢視產生的攻擊和結果；此掃描無法證明應用程式安全或符合規範。

[可觀測性指南](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation)也說明如何設定在容器啟動時執行的持續評估。它會評估真實使用者互動，而不是產生的測試流量，且評估器支援情況因區域而異。沒有互動就不會有評估項目。請確認已安裝的範例版本和評估器設定，而不要假設每個部署都有相同的預設值。

驗證與評估是分開的。請依照範例中記錄的身分識別/存取設定操作。沒有記錄所謂可用於保護公開端點的「基本驗證備援」。

## 5.6 設計練習：自訂零售情境

> [!WARNING]
> **設計練習，並非已完成的部署**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

撰寫一份簡短計畫，說明：

| 領域 | 決策與待蒐集的證據 |
|------|----------------------------------|
| 代理程式職責 | 從單一代理程式開始，或說明分設 Shopper 和 Loyalty 代理程式及路由邏輯的理由 |
| 資料 | 定義合成目錄/獎勵資料集，以及更新資料的負責方 |
| 工具 | 先實作唯讀處理常式；針對任何寫入操作，指定授權和驗證方式 |
| 模型 | 選擇可用的模型/版本/SKU 組合並確認配額；避免佈建未使用的模型 |
| 擷取 | 定義索引、嵌入維度、引文和文件層級存取控制 |
| 評估 | 新增預期答案、無法支援的問題、工具使用和安全案例，並設定明確的閾值 |
| 作業 | 定義遙測、延遲/錯誤預算、成本限制和清除工作的負責方 |

儲存 `custom-agents/shopper-agent-instructions.md` 不會讓範例載入它。找出建立/更新代理程式的應用程式程式碼，將經審查的指示連接至該處，並在測試前確認產生的代理程式版本。指示無法授予您尚未實作的資料或工具存取權。

一次套用一項變更，重新部署受影響的元件，並重新執行基準問題和評估。保留可運作的修訂版本以供比較。如需架構靈感，請參閱[零售藍圖](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md)，但它同樣不是完整的零售應用程式。

> [!NOTE]
> **完成本實驗後，您應該已經**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

繼續前往[拆除基礎結構](6-Teardown-Infrastructure.md)。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->