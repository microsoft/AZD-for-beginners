# 5. 自訂範本

[!TIP]
> **完成本單元後，你將能夠：**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 建立基準

使用之前各個單元中初始化的 [Get Started with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents) 存放庫。在作出任何變更前，記錄範本修訂版本、AZD 版本、已選取的環境、模型部署，以及可正常運作的範例問題。

此範例實作以代理程式為後端的聊天應用程式。單純設定環境變數或儲存額外的指示檔，<strong>不會</strong>令它變成雙代理程式零售系統。新增代理程式、工具處理常式、路由、授權及資料存取都需要應用程式程式碼。

在 Foundry 中檢查目前已部署代理程式的指示和工具。測試一個事實性問題、一個檢索問題，以及一個範例資料無法回答的問題。根據實際來源文件核實引文，不要假設流暢的回答就是正確的。

## 5.2 自訂知識檢索

此範本支援以檔案為基礎的檢索，以及可選的 Azure AI Search 整合。請按照[目前的 AI Search 指南](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md)進行索引和工具設定。

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

啟用服務只是檢索工作的一部分。上載自己的資料前：

1. 確認你有權使用這些文件，並移除敏感資料。
2. 選擇在你所在區域支援的嵌入模型，並設定相容的版本、部署類型和向量維度。
3. 使用範例中有記錄的流程建立／填入索引。
4. 設定代理程式的檢索工具以使用該索引。
5. 測試檢索、引文、授權，以及沒有相關文件時的行為。

未檢查維度，亦未按需要重建／重新索引向量前，切勿由 `text-embedding-3-small` 切換至其他嵌入模型。像 `retail-products` 這樣的名稱並不是已實作的目錄，也不是存取控制政策。

## 5.3 追蹤和監視

請按照[範例的可觀測性指南](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring)操作。確保所需的 Application Insights 資源和連線已存在；如要變更基礎結構設定，請使用 `azd up`。

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

傳送測試要求，然後檢查 Container App 的應用程式記錄和 Foundry 中代理程式的追蹤檢視。檢查延遲、工具呼叫、錯誤，以及要求與追蹤之間的關聯。部署成功並不代表遙測已連接。

除非你已明確審查同意、資料遮蔽、保留期限和存取控制，否則請保持 `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` 停用。即使一般應用程式記錄看似無害，追蹤仍可能包含敏感的工具引數或文件內容。

## 5.4 代理程式評估

此範例的評估入口現為 [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py)，而非 `evals/` 目錄。在範例根目錄中，使用符合其文件所列要求的 Python 環境：

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

執行前，請完成[評估先決條件](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md)。測試會從所選的 `.azure/<environment>/.env` 載入設定；請確認已選取預期的環境。重要輸入包括：

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`，使用目前範例所需的格式（經審查的版本使用 `agent_name:agent_version`）
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`，用作評審模型部署

檢查測試，以了解評估器選擇、門檻、所需角色和模型成本。測試完成並不代表品質關卡自動通過；請檢查分數、失敗／錯誤案例，以及連結的 Foundry 結果。

### 獨立的 AZD evaluations 擴充功能

上述 Python 測試是<strong>範例專用工作流程</strong>。可選的 `azure.ai.evaluations` 擴充功能是另一個工作流程，使用自己的 `evals/azure.eval.yaml` 設定。它需要另外安裝，並未包含在普遍提供的 `microsoft.foundry` 1.0 套件中：

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

如需完整的擴充功能設定，請參閱[評估工作流程和遷移](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md)。自 agents extension beta.22 起，請勿使用已移除的 `azd ai agent eval` 命令。安裝 evaluations 擴充功能不會轉換範例的 Python 測試，也不會自動建立評估設定。

如要進行獨立的 **GA 託管代理程式練習**，請在本工作坊範例以外的空資料夾中，按照 [Foundry 由本機到雲端逐步指南](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)操作。此流程使用 AZD 1.37.0+、`microsoft.foundry` 套件、Python 3.13+ 和最新的 uv。你將檢查 `azure.yaml`、使用 Agent Inspector 在本機測試、部署原始程式碼以進行遠端 Foundry 建置，並在設定 `azd ai eval init --name quality` 前產生／審閱資料集和評分準則。不要取代此範例的測試，也不要假設安裝套件會改變其託管模式。

## 5.5 AI 紅隊測試和持續評估

目前的範例提供 [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py)。完成其先決條件，並在執行前檢查預期目標和成本：

```bash
pytest tests/test_red_teaming.py -s
```

使用已獲授權的測試部署和合成資料。審閱產生的攻擊和結果；此掃描並不能證明應用程式安全或符合規定。

[可觀測性指南](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation)亦說明如何設定在容器啟動時執行的持續評估。它會評估真實使用者互動，而非產生的測試流量，且評估器的支援因地區而異。沒有互動就不會有評估項目。請核實已安裝的範例版本和評估器設定，不要假設每次部署都有相同的預設值。

驗證與評估是兩回事。請按照範例中有記錄的身分識別／存取設定操作。沒有文件記載可用來保護公開端點的「基本驗證備用方案」。

## 5.6 設計練習：零售自訂

> [!WARNING]
> **設計練習，並非已完成的部署**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

撰寫一份簡短計劃，涵蓋以下各項：

| 範疇 | 決策及要收集的證據 |
|------|----------------------------------|
| 代理程式職責 | 由一個代理程式開始，或說明分設 Shopper 和 Loyalty 代理程式及路由邏輯的理據 |
| 資料 | 定義合成目錄／獎賞資料集，以及更新資料的負責方 |
| 工具 | 先實作唯讀處理常式；如有任何寫入操作，請說明其授權和驗證方式 |
| 模型 | 選擇可用的模型／版本／SKU 組合並核實配額；避免佈建未使用的模型 |
| 檢索 | 定義索引、嵌入維度、引文和文件層級的存取控制 |
| 評估 | 加入預期答案、無法支援的問題、工具使用和安全案例，並明確訂立門檻 |
| 操作 | 定義遙測、延遲／錯誤預算、成本上限和清理工作的負責方 |

儲存 `custom-agents/shopper-agent-instructions.md` 不會令範例載入該檔案。找出建立／更新代理程式的應用程式程式碼，將經審閱的指示連接到該處，並在測試前核實產生的代理程式版本。指示無法授予你尚未實作的資料或工具存取權。

每次只套用一項變更，重新部署受影響的元件，並重新執行基準問題和評估。保留一個可正常運作的修訂版本以作比較。如需架構靈感，請參閱[零售藍圖](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md)；它同樣不是完整的零售應用程式。

> [!NOTE]
> **完成本實驗後，你應該已具備**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

繼續前往[拆除基礎結構](6-Teardown-Infrastructure.md)。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->