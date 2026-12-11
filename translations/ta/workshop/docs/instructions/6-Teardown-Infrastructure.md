# 6. உள்கட்டமைப்பை அகற்றுதல்

> [!TIP]
> **இந்தப் பிரிவின் முடிவில் உங்களால் செய்ய முடிவது:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## கூடுதல் பயிற்சிகள்

திட்டத்தை அகற்றுவதற்கு முன், சில நிமிடங்கள் திறந்தநிலை ஆய்வில் ஈடுபடுங்கள்.

> [!NOTE]
> **இந்த ஆய்வுக் கேள்விகளை முயற்சிக்கவும்**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## உள்கட்டமைப்பை ஒதுக்கீட்டிலிருந்து நீக்குதல்

> [!WARNING]
> **GA ஹோஸ்ட் செய்யப்பட்ட முகவர் பயிற்சியையும் முடித்திருந்தால்**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. உள்கட்டமைப்பை அகற்றுவது எளிது:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. தேர்ந்தெடுக்கப்பட்ட சூழலை உறுதிசெய்து, நீக்கப்படவுள்ள வளங்களைப் பார்வையிடவும். இது Azure வளங்களை நீக்குவதுடன் தரவையும் அழிக்கக்கூடும். இந்தக் கற்றல் செயல்முறைக்காக உறுதிப்படுத்தல் கேள்வியைத் தொடர்ந்து வைத்திருக்கவும். முடிந்ததும், இதுபோன்ற வெளியீட்டைக் காண்பீர்கள்:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. போர்ட்டலில் நீக்கத்தைச் சரிபார்த்து, deployment-ன் வரம்புக்கு வெளியேயுள்ள வளங்களையும் சரிபார்க்கவும். செலவு அறிக்கையும் ஒதுக்கீட்டுப் புதுப்பிப்புகளும் தாமதமாகலாம். உள்ளூர் `.azure` உள்ளமைவு, அதை நீங்கள் வெளிப்படையாக நீக்கும் வரை அப்படியே இருக்கும்.

1. `azd down --purge` ஆதரிக்கப்படும் மென்பொருளால் நீக்கப்பட்ட வளங்களை நிரந்தரமாக நீக்கவும் கோருகிறது. மீட்டெடுப்பு தேவையில்லை என்றும் தக்கவைப்புக் கொள்கைகள் உங்களுக்குப் புரிகின்றன என்றும் உறுதியாக இருந்தால் மட்டுமே இதைப் பயன்படுத்தவும்/முழுமையாக அகற்றும் பாதுகாப்புக் கொள்கைகள். இது ஒதுக்கீடு உடனடியாக விடுவிக்கப்படும் என்பதற்கு உத்தரவாதமளிக்காது.

1. சுத்தம் செய்யப்பட்டதைச் சரிபார்க்க, மீண்டும் deploy செய்ய வேண்டாம். பின்னர் திட்டமிட்டு `azd up` செய்தால், மீதமுள்ள உள்ளூர் உள்ளீடுகளைப் பயன்படுத்தி வளங்களை மீண்டும் உருவாக்கலாம்; இதனால் மீண்டும் கட்டணங்கள் ஏற்படும். வழக்கமாக, புதுப்பிப்புகளுக்கு உள்கட்டமைப்பை அகற்றுவதற்குப் பதிலாக ஆதரிக்கப்படும் ஒதுக்கீட்டு மாற்றங்களைப் பயன்படுத்தவும்.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->