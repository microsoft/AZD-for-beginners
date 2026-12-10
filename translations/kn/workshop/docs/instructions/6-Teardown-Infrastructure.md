# 6. ಮೂಲಸೌಕರ್ಯವನ್ನು ತೆಗೆದುಹಾಕುವುದು

> [!TIP]
> **ಈ ಮಾಡ್ಯೂಲ್‌ನ ಅಂತ್ಯಕ್ಕೆ ನೀವು ಇವುಗಳನ್ನು ಮಾಡಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## ಬೋನಸ್ ಅಭ್ಯಾಸಗಳು

ಯೋಜನೆಯನ್ನು ತೆಗೆದುಹಾಕುವ ಮೊದಲು, ಮುಕ್ತ ಅನ್ವೇಷಣೆಗೆ ಕೆಲವು ನಿಮಿಷಗಳನ್ನು ಮೀಸಲಿಡಿ.

> [!NOTE]
> **ಈ ಅನ್ವೇಷಣಾ ಸೂಚನೆಗಳನ್ನು ಪ್ರಯತ್ನಿಸಿ**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## ಮೂಲಸೌಕರ್ಯವನ್ನು ಡಿಪ್ರೊವಿಷನ್ ಮಾಡಿ

> [!WARNING]
> **ನೀವು GA hosted-agent ಅಭ್ಯಾಸವನ್ನೂ ಪೂರ್ಣಗೊಳಿಸಿದ್ದರೆ**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. ಮೂಲಸೌಕರ್ಯವನ್ನು ತೆಗೆದುಹಾಕುವುದು ಇಷ್ಟೇ ಸರಳ:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. ಆಯ್ಕೆಮಾಡಿದ ಪರಿಸರವನ್ನು ದೃಢೀಕರಿಸಿ ಮತ್ತು ಅಳಿಸಬೇಕಾದ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಪರಿಶೀಲಿಸಿ. ಇದರಿಂದ Azure ಸಂಪನ್ಮೂಲಗಳು ತೆಗೆದುಹಾಕಲ್ಪಡುತ್ತವೆ ಮತ್ತು ಡೇಟಾ ನಾಶವಾಗಬಹುದು. ಈ ಕಲಿಕಾ ಕಾರ್ಯಪ್ರವಾಹಕ್ಕಾಗಿ ದೃಢೀಕರಣ ಸೂಚನೆಯನ್ನು ಹಾಗೆಯೇ ಇರಿಸಿ. ಪೂರ್ಣಗೊಂಡ ನಂತರ, ಇದಕ್ಕೆ ಹೋಲುವ ಔಟ್‌ಪುಟ್ ಕಾಣಿಸುತ್ತದೆ:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. ಪೋರ್ಟಲ್‌ನಲ್ಲಿ ಅಳಿಸುವಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಿ ಮತ್ತು ನಿಯೋಜನೆಯ ವ್ಯಾಪ್ತಿಗೆ ಹೊರಗಿರುವ ಸಂಪನ್ಮೂಲಗಳಿವೆಯೇ ಎಂದು ನೋಡಿ. ವೆಚ್ಚ ವರದಿ ಮತ್ತು ಕೋಟಾ ನವೀಕರಣಗಳು ತಡವಾಗಬಹುದು. ಸ್ಥಳೀಯ `.azure` ಸಂರಚನೆಯು ಅದನ್ನು ನೀವು ಸ್ಪಷ್ಟವಾಗಿ ತೆಗೆದುಹಾಕದಿದ್ದರೆ ಹಾಗೆಯೇ ಉಳಿಯುತ್ತದೆ.

1. `azd down --purge` ಹೆಚ್ಚುವರಿಯಾಗಿ ಬೆಂಬಲಿತ soft-deleted ಸಂಪನ್ಮೂಲಗಳನ್ನು ಶಾಶ್ವತವಾಗಿ ಅಳಿಸಲು ವಿನಂತಿಸುತ್ತದೆ. ಮರುಪಡೆಯುವಿಕೆ ಅಗತ್ಯವಿಲ್ಲದಿದ್ದಾಗ ಮಾತ್ರ ಇದನ್ನು ಬಳಸಿ ಮತ್ತು ಉಳಿಕೆ/purge-protection ನೀತಿಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಂಡಿರಬೇಕು. ಇದು ಕೋಟಾ ತಕ್ಷಣವೇ ಬಿಡುಗಡೆಯಾಗುವುದನ್ನು ಖಚಿತಪಡಿಸುವುದಿಲ್ಲ.

1. ಸ್ವಚ್ಛಗೊಳಿಸುವಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸುವುದಕ್ಕಾಗಿ ಮಾತ್ರ ಮರುನಿಯೋಜಿಸಬೇಡಿ. ನಂತರದ ಉದ್ದೇಶಪೂರ್ವಕ `azd up` ಕ್ರಿಯೆಯು ಉಳಿದಿರುವ ಸ್ಥಳೀಯ ಇನ್‌ಪುಟ್‌ಗಳನ್ನು ಬಳಸಿಕೊಂಡು ಸಂಪನ್ಮೂಲಗಳನ್ನು ಮರುಸೃಷ್ಟಿಸಬಹುದು ಮತ್ತು ಮತ್ತೆ ಶುಲ್ಕಗಳನ್ನು ವಿಧಿಸುತ್ತದೆ. ಮಾದರಿ ನವೀಕರಣಗಳು ಸಾಮಾನ್ಯವಾಗಿ ತೆಗೆದುಹಾಕುವಿಕೆಯ ಬದಲು ಬೆಂಬಲಿತ ಪ್ರೊವಿಷನಿಂಗ್ ಬದಲಾವಣೆಗಳನ್ನು ಬಳಸುತ್ತವೆ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->