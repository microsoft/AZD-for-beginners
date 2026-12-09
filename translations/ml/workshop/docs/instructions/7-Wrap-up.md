# 7. സമാപനം & അടുത്ത ഘട്ടങ്ങൾ

!!! tip "പ്രധാനമായ സന്ദേശങ്ങൾ ഇതാണ്"

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. നിങ്ങൾ നേടിയതെന്താണ്

അഭിനന്ദനങ്ങൾ! ഈ വർക്ക്‌ഷോപ്പിൽ, നിങ്ങൾ വിജയകരമായി:

| ഘടകം | നേടിപ്പിടിത്തം |
|:---|:---|
| **ഘടകം 1** | Azure Developer CLI കണ്ടെത്തി, AI ടെംപ്ലേറ്റ് തിരഞ്ഞെടുക്കി |
| **ഘടകം 2** | പൂര്‍ണ്ണമായ AI ഏജന്റ്സ് സൊല്യൂഷന്‍ വിന്യാസം ചെയ്ത് പ്രാമാണീകരിച്ചു |
| **ഘടകം 3** | ടെംപ്ലേറ്റ് തകർത്ത് അതിന്റെ ആർക്കിടെക്ചർ മനസ്സിലാക്കി |
| **ഘടകം 4** | `azure.yaml` കോൺഫിഗറേഷൻ, ലൈഫ്‌സൈക്കിൾ ഹൂക്ക്‌സുകൾ കണ്ടെത്തി |
| **ഘടകം 5** | സ്വന്തമായ സാഹചര്യത്തിനായി ടെംപ്ലേറ്റ് ഇഷ്ടാനുസൃതമാക്കി |
| **ഘടകം 6** | സുരക്ഷിതമായി ഇൻഫ്രാസ്ട്രക്ചർ നീക്കം ചെയ്തു, വിഭവങ്ങൾ കൈകാര്യം ചെയ്തു |

---

## 2. പ്രധാന ആശയങ്ങൾ കൈകാര്യംചെയ്തത്

### Azure Developer CLI (azd)
- `azd init` - ടെംപ്ലേറ്റുകളിൽ നിന്നുള്ള പ്രോജക്റ്റുകൾ ആരംഭിക്കുക
- `azd up` - ഒരൊറ്റ കമാൻഡിൽ പ്രൊവിഷൻ ചെയ്യുകയും വിന്യസിക്കയും ചെയ്യുക
- `azd env` - എൻവയോൺമെന്റ് വെരിേബിൾസ് മാനേജ് ചെയ്യുക
- `azd down` - വിഭവങ്ങളെ സുരക്ഷിതമായി നീക്കംചെയ്യുക

### AZD ടെംപ്ലേറ്റ് ഘടന
- `azure.yaml` - കോൺഫിഗറേഷൻ, വിന്യാസ ഹൂക്കുകൾ
- `infra/` - Bicep ഇൻഫ്രാസ്ട്രക്ചർ-ആസ്-കോട്
- `src/` - ആപ്ലിക്കേഷൻ സോഴ്സ് കോഡ്
- `scripts/` - ഓട്ടോമേഷൻ, സെറ്റപ്പ് സ്ക്രിപ്റ്റുകൾ

### Microsoft Foundry ശക്‌തികൾ
- ബുദ്ധിമുട്ടുള്ള സഹായികളായ AI ഏജന്റ് സർവീസ്
- ഫയൽ സെർച്ച്, Azure AI സെർച്ച് വഴി അറിവ് പുനഃപ്രാപനം
- ബിൽറ്റിൻ ട്രേസിംഗ്, നിരീക്ഷണം, വിലയിരുത്തൽ
- AI സുരക്ഷാ പരിശോധനയ്ക്കായുള്ള റെഡ് ടീമിംഗ്

---

## 3. നിങ്ങളുടെ പഠന യാത്ര തുടരുക

### ശുപാർശ ചെയ്ത അടുത്ത ഘട്ടങ്ങൾ

| വഴിയാണ് | സ്രോതസം | സമയമെടുത്തത് |
|:---|:---|:---|
| **സंपൂർണ കോഴ്‌സ്** | [AZD for Beginners Curriculum](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | സ്വയംനയനീയമായത് |
| **മറ്റൊരു ടെംപ്ലേറ്റ് പരീക്ഷിക്കുക** | [Microsoft Foundry Templates](https://ai.azure.com/templates) | 1-2 മണിക്കൂർ |
| **ഗൗരവമായ പഠനം** | [Azure Developer CLI Documentation](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | തുടരുന്നവ |
| **സമൂഹം** | [Azure Discord](https://aka.ms/foundry/discord) | ഇന്ന് തന്നെ ചേർക്കൂ! |

### അടുത്ത് പരീക്ഷിക്കാൻ നിർദേശിച്ച ടെംപ്ലേറ്റുകൾ

1. **[AI ചാറ്റുമായി തുടങ്ങുക](https://github.com/Azure-Samples/get-started-with-ai-chat)** - നിങ്ങളുടെ ഡാറ്റയുമായി അടിസ്ഥാന ചാറ്റ്
2. **[Azure Search OpenAI ഡെമോ](https://github.com/Azure-Samples/azure-search-openai-demo)** - പ്രഗൽഭമായ RAG പാറ്റേണുകൾ
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - എന്റർപ്രൈസ് റീട്ടെയിൽ രംഗങ്ങൾ

---

## 4. വർക്‌ഷോപ്പ് വെല്ലുവിളി

നിങ്ങളുടെ കഴിവുകൾ പരീക്ഷിക്കാൻ തയ്യാറാണോ? ഈ വെല്ലുവിളികൾ ശ്രമിക്കൂ:

| വെല്ലുവിളി | വിവരണം | പ്രയാസം |
|:---|:---|:---|
| **1. മൾട്ടി-ഏജന്റ് സീനാരിയോ** | വ്യത്യസ്ത വ്യവസായത്തിന് വിന്യസിക്കുകയും ഇഷ്ടാനുസൃതമാക്കുകയും ചെയ്യുക (ഉദാ: ആരോഗ്യസംരക്ഷണം, ധനസേചനം) | ⭐⭐ |
| **2. കസ്റ്റം നോളജ് ബേസ്** | നിങ്ങളുടെ സ്വന്തം ഡാറ്റ ഫയലുകൾ ചേർക്കുകയും കസ്റ്റം സെർച്ച് ഇൻഡക്സ് സൃഷ്‌ടിക്കുകയും ചെയ്യുക | ⭐⭐⭐ |
| **3. പ്രൊഡക്ഷൻ വിന്യാസം** | GitHub Actions ഉപയോഗിച്ച് CI/CD ക്രമീകരിക്കുക `azd pipeline config` | ⭐⭐⭐⭐ |

---

## 5. നിങ്ങളുടെ അഭിപ്രായം പങ്കുവെക്കൂ

നിങ്ങളുടെ പ്രതികരണം ഈ വർക്‌ഷോപ്പ് മെച്ചപ്പെടുത്താൻ സഹായിക്കും!

- **GitHub Issues**: [പ്രതികരണം പോസ്റ്റ് ചെയ്യുക](https://github.com/microsoft/azd-for-beginners/issues) - tag with `Workshop`
- **Discord**: Join [Microsoft Foundry Discord](https://aka.ms/foundry/discord) - post in `#get-help`
- **Contributions**: പുൾ റിക്വസ്റ്റുകൾ സമർപ്പിച്ച് വർക്ക്‌ഷോപ്പ് മെച്ചപ്പെടുത്താൻ സഹായിക്കൂ!

---

## നന്ദി! 🎉

AZD for AI Developers Workshop പൂര്‍ത്തിയാക്കി എന്ന് നന്ദി. ഈ അനുഭവം നിങ്ങൾക്ക് Azure-ൽ AI ആപ്ലിക്കേഷനുകൾ നിർമ്മിക്കുകയും വിന്യസിക്കുകയും ചെയ്യാനുള്ള കഴിവും ആത്മവിശ്വാസവും നല്‍കിയതായി ഞങ്ങൾ പ്രതീക്ഷിക്കുന്നു.

**നിര്‍മ്മാണം തുടരൂ, പഠനം തുടരൂ, Azure AI ഡെവലപ്പർ 커뮤니티യില്‍ സ്വാഗതം!**

---

| | |
|:---|:---|
| **📚 കോഴ്സ് ഹോം** | [AZD For Beginners](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 ഡോക്യുമെന്റേഷൻ** | [Azure Developer CLI Docs](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ AI ടെംപ്ലേറ്റുകൾ** | [Microsoft Foundry Templates](https://ai.azure.com/templates) |
| **💬 കമ്മ്യൂണിറ്റി** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->