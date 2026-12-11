# 6. インフラストラクチャの解体

> [!TIP]
> **このモジュールを終えると、次のことができるようになります:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## ボーナス演習

プロジェクトを解体する前に、数分かけて自由に探索してみましょう。

> [!NOTE]
> <strong>次の探索プロンプトを試してみましょう</strong>

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## インフラのプロビジョニング解除

> [!WARNING]
> **GA ホステッドエージェントの演習も完了した場合**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. インフラの解体は、次のように簡単に行えます:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. 選択した環境を確認し、削除するリソースを確認します。これにより Azure リソースが削除され、データが失われる可能性があります。この学習ワークフローでは、確認プロンプトを有効のままにしてください。完了すると、次のような出力が表示されます:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. ポータルで削除を確認し、デプロイの対象範囲外にあるリソースも確認します。コストレポートやクォータの更新には時間がかかることがあります。ローカルの `.azure` 構成は、明示的に削除しない限り残ります。

1. `azd down --purge` は、サポートされている論理削除済みリソースの完全削除も要求します。復旧が不要で、保持/消去保護ポリシーを理解している場合にのみ使用してください。クォータがすぐに解放されることを保証するものではありません。

1. クリーンアップの確認だけを目的に再デプロイしないでください。後で意図的に `azd up` を実行すると、残っているローカル入力を使用してリソースが再作成され、再び料金が発生します。モデルの更新には通常、解体ではなく、サポートされているプロビジョニング変更を使用します。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->