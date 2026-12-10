# 6. 拆除基礎設施

> [!TIP]
> **完成本模組後，你將能夠：**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## 額外練習

在拆除專案之前，花幾分鐘進行一些開放式探索。

> [!NOTE]
> <strong>試試以下探索提示</strong>

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## 移除基礎設施

> [!WARNING]
> **如果你也完成了 GA 託管代理程式練習**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. 拆除基礎設施很簡單，只需執行：
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. 確認所選環境，並檢閱將要刪除的資源。此操作會移除 Azure 資源，並可能摧毀資料。請在此學習工作流程中保留確認提示。完成後，你會看到類似以下的輸出：
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. 在入口網站中確認刪除作業，並檢查部署範圍以外的資源。成本報告和配額更新可能會延遲。除非你明確移除，否則本機 `.azure` 設定會保留。

1. `azd down --purge` 亦會要求永久刪除支援軟刪除的資源。只有在不需要復原，並且了解保留／清除保護政策時才使用。這並不保證配額會立即釋出。

1. 請勿只為了確認清理完成而重新部署。之後有意執行 `azd up`，便可使用剩餘的本機輸入重新建立資源，並再次產生費用。模型更新通常會使用受支援的佈建變更，而非拆除。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->