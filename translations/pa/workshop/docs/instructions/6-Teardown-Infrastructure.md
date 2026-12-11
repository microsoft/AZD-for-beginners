# 6. ਇੰਫ੍ਰਾਸਟਰੱਕਚਰ ਨੂੰ ਖਤਮ ਕਰਨਾ

> [!TIP]
> **ਇਸ ਮੋਡੀਊਲ ਦੇ ਅੰਤ ਤੱਕ ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## ਬੋਨਸ ਅਭਿਆਸ

ਪ੍ਰੋਜੈਕਟ ਨੂੰ ਖਤਮ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ, ਖੁੱਲ੍ਹੀ ਪੜਚੋਲ ਕਰਨ ਲਈ ਕੁਝ ਮਿੰਟ ਕੱਢੋ।

> [!NOTE]
> **ਪੜਚੋਲ ਲਈ ਇਹ ਸੁਝਾਅ ਅਜ਼ਮਾਓ**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## ਇੰਫਰਾ ਦੀ ਪ੍ਰੋਵਿਜ਼ਨਿੰਗ ਹਟਾਓ

> [!WARNING]
> **ਜੇ ਤੁਸੀਂ GA ਹੋਸਟਡ-ਏਜੰਟ ਅਭਿਆਸ ਵੀ ਪੂਰਾ ਕੀਤਾ ਹੈ**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. ਇੰਫ੍ਰਾਸਟਰੱਕਚਰ ਨੂੰ ਖਤਮ ਕਰਨਾ ਇੰਨਾ ਹੀ ਆਸਾਨ ਹੈ:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. ਚੁਣੇ ਹੋਏ ਵਾਤਾਵਰਣ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ ਅਤੇ ਮਿਟਾਏ ਜਾਣ ਵਾਲੇ ਸਰੋਤਾਂ ਦੀ ਜਾਂਚ ਕਰੋ। ਇਸ ਨਾਲ Azure ਸਰੋਤ ਹਟ ਜਾਂਦੇ ਹਨ ਅਤੇ ਡਾਟਾ ਨਸ਼ਟ ਹੋ ਸਕਦਾ ਹੈ। ਇਸ ਸਿੱਖਣ ਵਾਲੇ ਵਰਕਫਲੋ ਲਈ ਪੁਸ਼ਟੀਕਰਨ ਪ੍ਰੋਂਪਟ ਨੂੰ ਜਾਰੀ ਰੱਖੋ। ਪੂਰਾ ਹੋਣ 'ਤੇ ਤੁਹਾਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਦਾ ਆਉਟਪੁੱਟ ਦਿਖਾਈ ਦੇਵੇਗਾ:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. ਪੋਰਟਲ ਵਿੱਚ ਮਿਟਾਉਣ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ ਦੇ ਦਾਇਰੇ ਤੋਂ ਬਾਹਰਲੇ ਸਰੋਤਾਂ ਦੀ ਜਾਂਚ ਕਰੋ। ਲਾਗਤ ਦੀ ਰਿਪੋਰਟਿੰਗ ਅਤੇ ਕੋਟਾ ਅੱਪਡੇਟ ਵਿੱਚ ਦੇਰੀ ਹੋ ਸਕਦੀ ਹੈ। ਸਥਾਨਕ `.azure` ਕੌਂਫਿਗਰੇਸ਼ਨ ਉਦੋਂ ਤੱਕ ਰਹਿੰਦੀ ਹੈ, ਜਦੋਂ ਤੱਕ ਤੁਸੀਂ ਇਸਨੂੰ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਹਟਾ ਨਹੀਂ ਦਿੰਦੇ।

1. `azd down --purge` ਇਸ ਤੋਂ ਇਲਾਵਾ, ਸਮਰਥਿਤ ਸਾਫਟ-ਡਿਲੀਟ ਕੀਤੇ ਸਰੋਤਾਂ ਨੂੰ ਪੱਕੇ ਤੌਰ 'ਤੇ ਮਿਟਾਉਣ ਦੀ ਬੇਨਤੀ ਕਰਦਾ ਹੈ। ਇਸਦੀ ਵਰਤੋਂ ਸਿਰਫ਼ ਉਦੋਂ ਕਰੋ ਜਦੋਂ ਰਿਕਵਰੀ ਦੀ ਲੋੜ ਨਾ ਹੋਵੇ ਅਤੇ ਤੁਸੀਂ ਰੀਟੈਨਸ਼ਨ/ਪਰਜ-ਪ੍ਰੋਟੈਕਸ਼ਨ ਨੀਤੀਆਂ ਨੂੰ ਸਮਝਦੇ ਹੋ। ਇਹ ਕੋਟਾ ਤੁਰੰਤ ਜਾਰੀ ਹੋਣ ਦੀ ਗਾਰੰਟੀ ਨਹੀਂ ਦਿੰਦਾ।

1. ਸਿਰਫ਼ ਸਫ਼ਾਈ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨ ਲਈ ਮੁੜ ਡਿਪਲੌਇ ਨਾ ਕਰੋ। ਬਾਅਦ ਵਿੱਚ ਜਾਣਬੁੱਝ ਕੇ ਕੀਤਾ ਗਿਆ `azd up` ਬਾਕੀ ਰਹਿੰਦੇ ਸਥਾਨਕ ਇਨਪੁੱਟਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਸਰੋਤਾਂ ਨੂੰ ਮੁੜ ਬਣਾਉਂਦਾ ਹੈ ਅਤੇ ਦੁਬਾਰਾ ਖਰਚੇ ਲਗਦੇ ਹਨ। ਮਾਡਲ ਅੱਪਡੇਟ ਆਮ ਤੌਰ 'ਤੇ ਸਮਰਥਿਤ ਪ੍ਰੋਵਿਜ਼ਨਿੰਗ ਬਦਲਾਵਾਂ ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹਨ, ਨਾ ਕਿ ਇੰਫ੍ਰਾਸਟਰੱਕਚਰ ਖਤਮ ਕਰਨ ਦੀ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->