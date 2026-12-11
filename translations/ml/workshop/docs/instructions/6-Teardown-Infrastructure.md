# 6. അടിസ്ഥാനസൗകര്യങ്ങൾ നീക്കംചെയ്യൽ

> [!TIP]
> **ഈ മൊഡ്യൂളിന്റെ അവസാനം നിങ്ങൾക്ക് ചെയ്യാൻ കഴിയുക:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## ബോണസ് അഭ്യാസങ്ങൾ

പ്രോജക്റ്റ് നീക്കംചെയ്യുന്നതിന് മുമ്പ്, തുറന്ന രീതിയിൽ പര്യവേക്ഷണം ചെയ്യാൻ കുറച്ച് മിനിറ്റുകൾ ചെലവഴിക്കൂ.

> [!NOTE]
> **ഈ പര്യവേക്ഷണ നിർദ്ദേശങ്ങൾ പരീക്ഷിക്കൂ**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## അടിസ്ഥാനസൗകര്യങ്ങൾ ഡീപ്രൊവിഷൻ ചെയ്യുക

> [!WARNING]
> **GA ഹോസ്റ്റഡ്-ഏജന്റ് അഭ്യാസവും പൂർത്തിയാക്കിയിട്ടുണ്ടെങ്കിൽ**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. അടിസ്ഥാനസൗകര്യങ്ങൾ നീക്കംചെയ്യുന്നത് ഇത്ര എളുപ്പമാണ്:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. തിരഞ്ഞെടുത്ത പരിസ്ഥിതി സ്ഥിരീകരിക്കുകയും ഇല്ലാതാക്കേണ്ട ഉറവിടങ്ങൾ അവലോകനം ചെയ്യുകയും ചെയ്യുക. ഇത് Azure ഉറവിടങ്ങൾ നീക്കംചെയ്യുകയും ഡാറ്റ നശിപ്പിക്കുകയും ചെയ്യാം. ഈ പഠന പ്രവാഹത്തിനായി സ്ഥിരീകരണ നിർദ്ദേശം നിലനിർത്തുക. പൂർത്തിയായാൽ, ഇനിപ്പറയുന്നതിന് സമാനമായ ഔട്ട്പുട്ട് കാണാം:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. പോർട്ടലിൽ ഇല്ലാതാക്കൽ സ്ഥിരീകരിക്കുകയും ഡിപ്ലോയ്‌മെന്റിന്റെ പരിധിക്ക് പുറത്തുള്ള ഉറവിടങ്ങൾ പരിശോധിക്കുകയും ചെയ്യുക. ചെലവ് റിപ്പോർട്ടിംഗിലും ക്വോട്ട അപ്‌ഡേറ്റുകളിലും വൈകൽ ഉണ്ടാകാം. പ്രാദേശിക `.azure` ക്രമീകരണം വ്യക്തമായി നീക്കംചെയ്യുന്നില്ലെങ്കിൽ അത് തുടരും.

1. `azd down --purge` കൂടാതെ, പിന്തുണയ്ക്കുന്ന സോഫ്റ്റ്-ഡിലീറ്റ് ചെയ്ത ഉറവിടങ്ങൾ ശാശ്വതമായി ഇല്ലാതാക്കാനും അഭ്യർത്ഥിക്കുന്നു. വീണ്ടെടുക്കൽ ആവശ്യമില്ലെന്നും നിലനിർത്തൽ//പർജ്-പ്രൊട്ടക്ഷൻ നയങ്ങൾ മനസ്സിലാക്കിയിട്ടുണ്ടെങ്കിൽ മാത്രം ഇത് ഉപയോഗിക്കുക. ക്വോട്ട ഉടൻ ഒഴിവാകുമെന്ന് ഇത് ഉറപ്പുനൽകുന്നില്ല.

1. ശുചീകരണം പരിശോധിക്കാൻ മാത്രം വീണ്ടും ഡിപ്ലോയ് ചെയ്യരുത്. പിന്നീട് ഉദ്ദേശ്യപൂർവമായ `azd up` പ്രവർത്തനത്തിന് ശേഷിക്കുന്ന പ്രാദേശിക ഇൻപുട്ടുകൾ ഉപയോഗിച്ച് ഉറവിടങ്ങൾ വീണ്ടും സൃഷ്ടിക്കാനും വീണ്ടും ചെലവുകൾ ഉണ്ടാക്കാനും കഴിയും. മോഡൽ അപ്‌ഡേറ്റുകൾ സാധാരണയായി അടിസ്ഥാനസൗകര്യങ്ങൾ നീക്കംചെയ്യുന്നതിന് പകരം പിന്തുണയ്ക്കുന്ന പ്രൊവിഷനിംഗ് മാറ്റങ്ങളാണ് ഉപയോഗിക്കുന്നത്.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->