# 6. Comot Infrastructure

> [!TIP]
> **BY DI END OF THIS MODULE, YOU GO FIT:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## Extra Exercises

Before we comot the project, take small time do some open-ended exploration.

> [!NOTE]
> **Try These Exploration Prompts**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## Comot Infra

> [!WARNING]
> **If you also complete the GA hosted-agent exercise**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. To comot infrastructure na easy like this:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. Confirm the environment wey dem select and check the resources wey dem go delete. This one go remove Azure resources and fit destroy data. Keep the confirmation prompt for this learning process. When e don complete, you go see output wey resemble this:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. Verify say dem don delete am for the portal, and check for resources wey dey outside the deployment scope. Cost reporting and quota updates fit delay. Local `.azure` configuration go remain unless you remove am by yourself.

1. `azd down --purge` e still request permanent deletion of supported soft-deleted resources. Use am only when you no need recovery and you understand the retention/purge-protection policies. E no guarantee say quota go free immediately.

1. No redeploy just to verify cleanup. One later intentional `azd up` fit recreate resources with the local inputs wey remain, and cause charges again. Model updates normally use supported provisioning changes, no be teardown.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->