# 5. 自訂範本

[!TIP]
> **完成本模組後，您將能夠：**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 建立基準

使用先前模組中初始化的 [開始使用 AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents) 存放庫。更改任何內容之前，請記錄範本修訂版本、AZD 版本、所選環境、模型部署，以及可正常運作的範例問題。

此範例實作了一個由代理支援的聊天應用程式。僅設定環境變數或儲存額外的指示檔案，<strong>並不會</strong>令它變成雙代理零售系統。額外的代理、工具處理常式、路由、授權及資料存取都需要應用程式程式碼。

在 Foundry 中檢查目前已部署代理的指示和工具。測試一個事實性問題、一個檢索問題，以及一個範例資料無法回答的問題。請對照實際來源文件核實引用內容，而非假設流暢的回答就是正確的。

## 5.2 自訂知識檢索

此範本支援以檔案為本的檢索，以及選用的 Azure AI Search 整合。請依照[目前的 AI Search 指南](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md)設定索引和工具。

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

啟用服務只是檢索工作的其中一環。上載自己的資料之前：

1. 確認您有權使用這些文件，並移除敏感資料。
2. 選取您所在區域支援的嵌入模型，並設定相容的版本、部署類型及向量維度。
3. 按照範例記載的流程建立／填入索引。
4. 設定代理的檢索工具以使用該索引。
5. 測試檢索、引用、授權，以及在沒有相關文件時的行為。

除非已檢查維度，並在有需要時重建／重新索引向量，否則請勿由 `text-embedding-3-small` 切換至其他嵌入模型。像 `retail-products` 這樣的名稱，並不是已實作的目錄或存取控制政策。

## 5.3 追蹤和監視

請依照[範例的可觀測性指南](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring)。確保所需的 Application Insights 資源和連線已存在；如需更改基礎結構設定，請使用 `azd up`。

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

傳送測試要求，然後檢查 Container App 的應用程式記錄，以及 Foundry 中代理的追蹤檢視。檢查延遲、工具呼叫、錯誤，以及要求與追蹤之間的關聯。不要單憑部署成功便假設遙測已連線。

除非已明確檢視同意、資料遮蓋、保留期限及存取控制，否則請保持 `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` 停用。即使一般應用程式記錄看似無害，追蹤資料仍可能包含敏感的工具引數或文件內容。

## 5.4 代理評估

此範例的評估入口點現為 [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py)，而非 `evals/` 目錄。在範例根目錄中，使用符合其文件所列要求的 Python 環境：

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

執行前，請完成[評估先決條件](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md)。測試會從所選的 `.azure/<environment>/.env` 載入設定；請確認已選取預期的環境。重要輸入包括：

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`，格式須符合目前範例的要求（經檢視的版本使用 `agent_name:agent_version`）
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`，用作評審模型部署

請檢視測試，以了解評估器的選擇、閾值、所需角色及模型成本。執行完成並不代表品質閘門自動通過；請檢查評分、失敗／錯誤案例，以及連結的 Foundry 結果。

### 獨立的 AZD 評估擴充功能

上述 Python 測試是<strong>範例專用工作流程</strong>。選用的 `azure.ai.evaluations` 擴充功能是另一個工作流程，並有自己的 `evals/azure.eval.yaml` 設定。它需要另外安裝，不包括在一般提供的 `microsoft.foundry` 1.0 套件中：

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

如需完整的擴充功能設定，請參閱[評估工作流程及遷移](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md)。自 agents extension beta.22 起，請勿使用已移除的 `azd ai agent eval` 命令。安裝評估擴充功能不會轉換範例的 Python 測試，也不會自動建立評估設定。

如要進行獨立的<strong>GA 託管代理練習</strong>，請在本工作坊範例以外的空資料夾中，依照 [Foundry 從本機到雲端的逐步指南](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)操作。此流程使用 AZD 1.37.0+、`microsoft.foundry` 套件、Python 3.13+ 及最新的 uv。您將檢查 `azure.yaml`、使用 Agent Inspector 在本機測試、部署原始碼以進行遠端 Foundry 組建，並在設定 `azd ai eval init --name quality` 之前產生／檢視資料集和評分規準。請勿取代此範例的測試，亦不要假設安裝套件會改變其託管模式。

## 5.5 AI 紅隊測試和持續評估

目前的範例提供 [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py)。完成其先決條件，並在執行前檢視預定目標和成本：

```bash
pytest tests/test_red_teaming.py -s
```

請使用已獲授權的測試部署和合成資料。檢視產生的攻擊和結果；此掃描並不能證明應用程式安全或符合規範。

[可觀測性指南](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation)亦說明如何設定在容器啟動時執行的持續評估。它會評估真實使用者互動，而非產生的測試流量，且評估器支援因應區域而異。沒有互動就不會有評估項目。請核實已安裝的範例版本和評估器設定，不要假設每次部署都有相同的預設值。

驗證與評估是分開的。請依照範例記載的身分識別／存取設定操作。沒有文件記載的「基本驗證後備方案」可用來保護公開端點。

## 5.6 設計練習：零售自訂

> [!WARNING]
> **設計練習，並非已完成的部署**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

撰寫簡短計劃，涵蓋以下各項：

| 範疇 | 決策及要收集的證據 |
|------|----------------------------------|
| 代理職責 | 由一個代理開始，或說明為何需要分設消費者和忠誠度代理，以及路由邏輯 |
| 資料 | 定義合成目錄／獎賞資料集及更新的負責方 |
| 工具 | 先實作唯讀處理常式；如需寫入，請說明授權及驗證方式 |
| 模型 | 選擇可用的模型／版本／SKU 組合並核實配額；避免佈建未使用的模型 |
| 檢索 | 定義索引、嵌入維度、引用及文件層級存取控制 |
| 評估 | 加入預期答案、無法支援的問題、工具使用及安全案例，並明確訂定閾值 |
| 作業 | 定義遙測、延遲／錯誤預算、成本上限及清理工作負責方 |

儲存 `custom-agents/shopper-agent-instructions.md` 不會令範例載入它。請找出建立／更新代理的應用程式程式碼，在該處連接已檢視的指示，並在測試前核實產生的代理版本。指示無法授予您尚未實作的資料或工具存取權。

一次套用一項更改，重新部署受影響的元件，並重新執行基準問題和評估。保留一個可運作的修訂版本作比較。如需架構靈感，請參閱[零售藍圖](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md)，但它同樣不是完整的零售應用程式。

> [!NOTE]
> **完成本實驗後，您應該已具備**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

繼續前往[拆除基礎結構](6-Teardown-Infrastructure.md)。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->