# Azure Developer CLI ഉപയോഗിച്ചുള്ള AI ഏജന്റുകൾ

**അധ്യായ നാവിഗേഷൻ:**
- **📚 കോഴ്‌സ് ഹോം**: [തുടക്കക്കാർക്കുള്ള AZD](../../README.md)
- **📖 നിലവിലെ അധ്യായം**: അധ്യായം 2 - AI-പ്രഥമ വികസനം
- **⬅️ മുമ്പത്തെ**: [Microsoft Foundry സംയോജനം](microsoft-foundry-integration.md)
- **➡️ അടുത്തത്**: [AI മോഡൽ വിന്യസിക്കൽ](ai-model-deployment.md)
- **🚀 വിപുലമായത്**: [മൾട്ടി-ഏജന്റ് പരിഹാരങ്ങൾ](../../examples/retail-scenario.md)

---

## ആമുഖം

AI ഏജന്റുകൾക്ക് അവരുടെ പരിതസ്ഥിതി മനസ്സിലാക്കാനും തീരുമാനങ്ങൾ എടുക്കാനും നിർദ്ദിഷ്ട ലക്ഷ്യങ്ങൾ കൈവരിക്കാൻ നടപടികൾ സ്വീകരിക്കാനും കഴിയുന്ന സ്വയംഭരണ പ്രോഗ്രാമുകളാണ്. പ്രോംപ്റ്റുകൾക്ക് മറുപടി നൽകുന്ന ലളിതമായ ചാറ്റ്ബോട്ടുകളിൽ നിന്ന് വ്യത്യസ്തമായി, ഏജന്റുകൾക്ക് ഇവ ചെയ്യാനാകും:

- **ഉപകരണങ്ങൾ ഉപയോഗിക്കുക** - API-കൾ വിളിക്കുക, ഡാറ്റാബേസുകൾ തിരയുക, കോഡ് പ്രവർത്തിപ്പിക്കുക
- **ആസൂത്രണം ചെയ്ത് യുക്തിവിചാരം നടത്തുക** - സങ്കീർണ്ണമായ ജോലികളെ ഘട്ടങ്ങളായി വിഭജിക്കുക
- **സന്ദർഭത്തിൽ നിന്ന് പഠിക്കുക** - മെമ്മറി നിലനിർത്തുകയും പെരുമാറ്റം പൊരുത്തപ്പെടുത്തുകയും ചെയ്യുക
- **സഹകരിക്കുക** - മറ്റ് ഏജന്റുകളോടൊപ്പം പ്രവർത്തിക്കുക (മൾട്ടി-ഏജന്റ് സംവിധാനങ്ങൾ)

Azure Developer CLI ഉപയോഗിച്ച് AI ഏജന്റുകളെ Azure-ലേക്ക് വിന്യസിക്കുന്ന വിധം ഈ ഗൈഡ് കാണിക്കുന്നു (azd).

സംഭാഷണ സന്ദർഭം ഉപയോഗിക്കുന്നത് മോഡൽ പരിശീലനമല്ല: സ്ഥിരമായ മെമ്മറി, പ്രവേശന നിയന്ത്രണം, നിലനിർത്തൽ എന്നിവ നടപ്പിലാക്കേണ്ടത്/ആപ്ലിക്കേഷനാണ്.

> **Foundry GA അപ്‌ഡേറ്റ് (2026-11-09):** പൊതുവായി ലഭ്യമായ `microsoft.foundry` 1.0 ബണ്ടിൽ ഇൻസ്റ്റാൾ ചെയ്യുക; അതിൽ `azd >= 1.37.0`ഉൾപ്പെടുന്നു. മൂല്യനിർണയങ്ങൾ പ്രത്യേകം ഇൻസ്റ്റാൾ ചെയ്യണം; ഐച്ഛിക പ്രിവ്യൂ സവിശേഷതകളും താഴെയുള്ള ക്ലാസിക് SDK ഭാഗവും ബണ്ടിൽ പ്രഖ്യാപനത്തിലൂടെ GA ആയി പ്രമോട്ട് ചെയ്യപ്പെടുന്നില്ല. ഈ മാർഗനിർദേശം [GA പ്രഖ്യാപനത്തെയും](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/) ഡോക്യുമെന്റേഷനെയും അടിസ്ഥാനമാക്കിയുള്ളതാണ്; തത്സമയ Azure വിന്യസിക്കലിനെ അടിസ്ഥാനമാക്കിയല്ല.

## പഠന ലക്ഷ്യങ്ങൾ

ഈ ഗൈഡ് പൂർത്തിയാക്കുമ്പോൾ, നിങ്ങൾക്ക്:
- AI ഏജന്റുകൾ എന്താണെന്നും ചാറ്റ്ബോട്ടുകളിൽ നിന്ന് അവ എങ്ങനെ വ്യത്യാസപ്പെടുന്നെന്നും മനസ്സിലാക്കാം
- AZD ഉപയോഗിച്ച് മുൻകൂട്ടി നിർമിച്ച AI ഏജന്റ് ടെംപ്ലേറ്റുകൾ വിന്യസിക്കാം
- ഇഷ്ടാനുസൃത ഏജന്റുകൾക്കായി Foundry Agents ക്രമീകരിക്കാം
- അടിസ്ഥാന ഏജന്റ് മാതൃകകൾ നടപ്പിലാക്കാം (ഉപകരണ ഉപയോഗം, RAG, മൾട്ടി-ഏജന്റ്)
- വിന്യസിച്ച ഏജന്റുകളെ നിരീക്ഷിക്കുകയും ഡീബഗ് ചെയ്യുകയും ചെയ്യാം

## പഠനഫലങ്ങൾ

പൂർത്തിയാകുമ്പോൾ, നിങ്ങൾക്ക് ഇവ ചെയ്യാനാകും:
- ഒറ്റ കമാൻഡ് ഉപയോഗിച്ച് AI ഏജന്റ് ആപ്ലിക്കേഷനുകൾ Azure-ലേക്ക് വിന്യസിക്കുക
- ഏജന്റ് ഉപകരണങ്ങളും കഴിവുകളും ക്രമീകരിക്കുക
- വീണ്ടെടുക്കൽ-വർധിത ജനറേഷൻ നടപ്പിലാക്കുക (RAG) ഏജന്റുകൾക്കൊപ്പം
- സങ്കീർണ്ണമായ പ്രവാഹങ്ങൾക്കായി മൾട്ടി-ഏജന്റ് ആർക്കിടെക്ചറുകൾ രൂപകൽപ്പന ചെയ്യുക
- സാധാരണ ഏജന്റ് വിന്യസിക്കൽ പ്രശ്നങ്ങൾ പരിഹരിക്കുക

---

## 🤖 ഏജന്റിനെ ചാറ്റ്ബോട്ടിൽ നിന്ന് വ്യത്യസ്തമാക്കുന്നത് എന്താണ്?

| സവിശേഷത | ചാറ്റ്ബോട്ട് | AI ഏജന്റ് |
|---------|---------|----------|
| **പെരുമാറ്റം** | പ്രോംപ്റ്റുകൾക്ക് മറുപടി നൽകുന്നു | സ്വയംഭരണ നടപടികൾ സ്വീകരിക്കുന്നു |
| **ഉപകരണങ്ങൾ** | വീണ്ടെടുക്കലോ ഉപകരണങ്ങളോ ഉപയോഗിച്ചേക്കാം | ലക്ഷ്യാധിഷ്ഠിത ചക്രത്തിൽ സാധാരണയായി ഉപകരണങ്ങൾ ഉപയോഗിക്കുന്നു |
| **മെമ്മറി** | ആപ്ലിക്കേഷനെ ആശ്രയിച്ചിരിക്കുന്നു | വ്യക്തമായി നടപ്പിലാക്കിയാൽ മാത്രം സ്ഥിരമായ മെമ്മറി |
| **ആസൂത്രണം** | ഒറ്റ മറുപടി | ബഹുഘട്ട യുക്തിവിചാരം |
| **സഹകരണം** | ഒറ്റ ഘടകം | മറ്റ് ഏജന്റുകളോടൊപ്പം പ്രവർത്തിക്കാം |

### ലളിതമായ ഉപമ

- **ചാറ്റ്ബോട്ട്** = വിവരകേന്ദ്രത്തിൽ ചോദ്യങ്ങൾക്ക് ഉത്തരം നൽകുന്ന സഹായപ്രദനായ ഒരാൾ
- **AI ഏജന്റ്** = നിങ്ങൾക്കായി ഫോൺ വിളിക്കാനും കൂടിക്കാഴ്ചകൾ ബുക്ക് ചെയ്യാനും ജോലികൾ പൂർത്തിയാക്കാനും കഴിയുന്ന വ്യക്തിഗത സഹായി

---

## 🚀 ദ്രുതാരംഭം: നിങ്ങളുടെ ആദ്യ ഏജന്റിനെ വിന്യസിക്കുക

ഇതിലെ ഒരു ഓപ്ഷൻ തിരഞ്ഞെടുക്കുക: **പുതിയതും ശൂന്യവുമായ പ്രവർത്തന ഡയറക്ടറി**. അവസാനത്തെ `.` അവിടെ ഇനിഷ്യലൈസ് ചെയ്യുന്നു; വ്യക്തമായ ലക്ഷ്യസ്ഥാനം നൽകിയില്ലെങ്കിൽ, നിലവിലെ AZD ടെംപ്ലേറ്റിന്റെ പേരിലുള്ള ഉപഡയറക്ടറി സൃഷ്ടിച്ചേക്കാം; നിങ്ങളുടെ ഷെൽ ഡയറക്ടറി മാറ്റില്ല. വ്യത്യസ്ത ടെംപ്ലേറ്റുകൾക്കായി/പരിതസ്ഥിതികൾ വ്യത്യസ്ത ഡയറക്ടറികളിൽ സൂക്ഷിക്കുക.

സമയവും/ചെലവും സംബന്ധിച്ച താഴെയുള്ള പരിധികൾ ഉദാഹരണ കണക്കുകളാണ്; സ്ഥിരീകരിച്ച ഉദ്ധരണികളല്ല. വിന്യസിക്കുന്നതിന് മുമ്പ് ഓരോ സാമ്പിളിന്റെയും നിലവിലെ മുൻവ്യവസ്ഥകൾ, വിലനിർണ്ണയം, മോഡൽ ക്വോട്ട, ഐച്ഛിക സേവനങ്ങൾ എന്നിവ പരിശോധിക്കുക.

### ഓപ്ഷൻ 1: Foundry Agents ടെംപ്ലേറ്റ് (ശുപാർശ ചെയ്യുന്നത്)

```bash
# Initialize the AI agents template
azd init --template get-started-with-ai-agents .

# Deploy to Azure
azd up
```

**വിന്യസിക്കപ്പെടുന്നത്:** സാമ്പിളിന്റെ നിലവിലെ അടിസ്ഥാനസൗകര്യവും തിരഞ്ഞെടുത്ത ഓപ്ഷനുകളും മോഡൽ, ഉപകരണങ്ങൾ, ഹോസ്റ്റിംഗ്, നിരീക്ഷണ വിഭവങ്ങൾ എന്നിവ നിർണയിക്കുന്നു. പ്രൊവിഷൻ ചെയ്യുന്നതിന് മുമ്പ് അതിന്റെ README-യും `infra/` പരിശോധിക്കുക; എല്ലാ ഏജന്റ് ടെംപ്ലേറ്റുകളിലും Search അല്ലെങ്കിൽ വെബ് ഇന്റർഫേസ് ഉണ്ടെന്ന് കരുതരുത്.

**സമയം:** ~15-20 മിനിറ്റ്
**ചെലവ്:** ~$100-150/മാസം (വികസനം)

### ഓപ്ഷൻ 2: Prompty ഉപയോഗിച്ചുള്ള ക്രിയേറ്റീവ് റൈറ്റിംഗ് ഏജന്റുകൾ

```bash
# Initialize the Prompty-based agent template
azd init --template https://github.com/Azure-Samples/contoso-creative-writer .

# Deploy to Azure
azd up
```

**വിന്യസിക്കപ്പെടുന്നത്:** FastAPI/Azure OpenAI, Bing Grounding, Azure AI Search എന്നിവ ഉപയോഗിക്കുന്ന Prompty മൾട്ടി-ഏജന്റ് എഴുത്ത് സാമ്പിൾ. മുമ്പുണ്ടായിരുന്ന `agent-openai-python-prompty` ശേഖരം ഇപ്പോഴിതിലേക്കാണ് റീഡയറക്ട് ചെയ്യുന്നത്; ഇത് കുറഞ്ഞ ഘടകങ്ങളുള്ള Azure Functions കാലാവസ്ഥാ-ഏജന്റ് ടെംപ്ലേറ്റല്ല. ഹോസ്റ്റിംഗ്, മോഡൽ ക്വോട്ട, Bing Grounding മുൻവ്യവസ്ഥകൾക്കായി നിലവിലെ README പിന്തുടരുക.

**സമയം:** ~10-15 മിനിറ്റ്
**ചെലവ്:** ~$50-100/മാസം (വികസനം)

### ഓപ്ഷൻ 3: RAG ചാറ്റ് ഏജന്റ്

```bash
# Initialize RAG chat template
azd init --template azure-search-openai-demo .

# Deploy to Azure
azd up
```

**വിന്യസിക്കപ്പെടുന്നത്:**
- ✅ Microsoft Foundry Models
- ✅ സാമ്പിൾ ഡാറ്റയോടുകൂടിയ Azure AI Search
- ✅ ഡോക്യുമെന്റ് പ്രോസസ്സിംഗ് പൈപ്പ്‌ലൈൻ
- ✅ അവലംബങ്ങളോടുകൂടിയ ചാറ്റ് ഇന്റർഫേസ്

**സമയം:** ~15-25 മിനിറ്റ്
**ചെലവ്:** ~$80-150/മാസം (വികസനം)

### ഓപ്ഷൻ 4: GA Foundry ബണ്ടിൽ ഉപയോഗിച്ചുള്ള ഹോസ്റ്റഡ് ഏജന്റ്

അടിസ്ഥാന Python Agent Framework Responses API സാമ്പിളിനായി [പൂർണ്ണ ഹോസ്റ്റഡ്-ഏജന്റ് ഘട്ടംഘട്ടമായുള്ള ഗൈഡ്](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) ഉപയോഗിക്കുക. ഈ കോഡ്-വിന്യസിക്കൽ രീതിക്ക് Python 3.13+, നിലവിലെ uv, Foundry അനുമതികൾ, പ്രദേശത്തെ മോഡൽ ക്വോട്ട എന്നിവ ആവശ്യമാണ്. Azure CLI ക്രെഡൻഷ്യലുകൾ ഉപയോഗിക്കുമ്പോൾ പ്രാദേശിക SDK വിളികൾക്ക് പ്രത്യേകം പ്രാമാണീകരിക്കുക.

```bash
azd auth login
azd ext install microsoft.foundry
```

ശൂന്യമായ ഡയറക്ടറിയിൽ സാമ്പിൾ ഇനിഷ്യലൈസ് ചെയ്യുക:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

പുതിയതോ നിലവിലുള്ളതോ ആയ പ്രോജക്റ്റ് തിരഞ്ഞെടുക്കുക, `azure.yaml`പരിശോധിച്ച് പ്രവർത്തിപ്പിക്കുക `azd provision`. Agent Inspector തുറക്കാൻ `azd ai agent run` ഉപയോഗിക്കുക; അതേ ഡയറക്ടറിയിലെ മറ്റൊരു ടെർമിനലിൽ നിന്ന് `azd ai agent invoke --local "Explain how this agent is hosted."`എന്നും പ്രവർത്തിപ്പിക്കുക. പ്രാദേശികമായി പരിശോധിച്ചശേഷം, വിന്യസിച്ച മറുപടി താരതമ്യം ചെയ്യാൻ `azd deploy` യും `azd ai agent invoke "Explain how this agent is hosted."` ഉം ഉപയോഗിക്കുക. അപ്‌ലോഡ് ചെയ്ത സോഴ്‌സ് Foundry ദൂരസ്ഥമായി ബിൽഡ് ചെയ്യുന്നു; പ്രാദേശിക കണ്ടെയ്‌നർ ബിൽഡ് ആവശ്യമില്ല.

**എപ്പോൾ ഉപയോഗിക്കണം `azd ai agent init` ഇതിന് പകരം `azd init --template`:**

| രീതി | ഏറ്റവും അനുയോജ്യം | ഇത് എങ്ങനെ പ്രവർത്തിക്കുന്നു |
|----------|----------|------|
| `azd init --template` | പ്രവർത്തിക്കുന്ന സാമ്പിൾ ആപ്പിൽ നിന്ന് ആരംഭിക്കുന്നു | കോഡും അടിസ്ഥാനസൗകര്യവും ഉൾപ്പെടുന്ന പൂർണ്ണ ടെംപ്ലേറ്റ് റിപ്പോ ക്ലോൺ ചെയ്യുന്നു |
| `azd ai agent init --template` | നിലവിലെ Foundry ഏജന്റ് പ്രോജക്റ്റ് സ്വീകരിക്കുന്നു | ഒരു `azure.yaml` പ്രോജക്റ്റ് ഡോക്യുമെന്റും അതിന്റെ നിർവചനങ്ങളും ഉപയോഗിക്കുന്നു |

> **നുറുങ്ങ്:** ഓപ്ഷനുകൾ 1-3 പൂർണ്ണ ആപ്ലിക്കേഷൻ ടെംപ്ലേറ്റുകളിൽ നിന്നാണ് ആരംഭിക്കുന്നത്; ഓപ്ഷൻ 4 GA ഹോസ്റ്റഡ്-ഏജന്റ് പ്രവാഹം പഠിപ്പിക്കുന്നു. പഴയ ഏജന്റ് മാനിഫെസ്റ്റുകൾ ഈ ഇനിഷ്യലൈസേഷൻ കമാൻഡുകളൊന്നും സ്വയമേവ മൈഗ്രേറ്റ് ചെയ്യില്ല. നിലവിലുള്ള പ്രോജക്റ്റിലേക്ക് നേരിട്ടുള്ള ഏജന്റ് നിർവചനം ചേർക്കാൻ, കാണുക: [ഇനിഷ്യലൈസേഷനും മൈഗ്രേഷനും സംബന്ധിച്ച മാർഗനിർദേശം](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init).

ഇൻസ്റ്റാൾ ചെയ്യുക `azure.ai.evaluations` ടെസ്റ്റ് ഡാറ്റ സൃഷ്ടിക്കാനും അവലോകനം ചെയ്യാനും പ്രത്യേകം/റൂബ്രിക്കുകൾ, ഒരു മൂല്യനിർണയം ക്രമീകരിച്ച് അത് പ്രവർത്തിപ്പിക്കുക `azd ai eval`. ഒപ്റ്റിമൈസേഷനിൽ അനുയോജ്യമായ ഒരു മൂല്യനിർണയം വീണ്ടും ഉപയോഗിക്കാം; ഒന്ന് വ്യക്തമായി വിന്യസിക്കുന്നതിന് മുമ്പ് നിർദ്ദേശിക്കപ്പെടുന്നവ അവലോകനം ചെയ്യുക. പിന്തുടരുക: [മൂല്യനിർണയ പ്രവാഹം](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) കൂടാതെ [ഒപ്റ്റിമൈസേഷൻ മൈഗ്രേഷൻ](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration) പഴയ ഉദാഹരണങ്ങൾ വീണ്ടും ഉപയോഗിക്കുന്നതിന് മുമ്പ്. വൃത്തിയാക്കുമ്പോൾ, വീണ്ടും ഉപയോഗിച്ച Foundry പ്രോജക്റ്റിന്റെ വിഭവങ്ങൾ `azd down`ശേഷവും നിലനിൽക്കും; പുതുതായി സൃഷ്ടിച്ച പ്രോജക്റ്റിന്റെ റിസോഴ്‌സ് ഗ്രൂപ്പ് ഇല്ലാതാക്കപ്പെടും. കാണുക: [ഘട്ടംഘട്ടമായുള്ള ഗൈഡിലെ വൃത്തിയാക്കൽ നിർദേശങ്ങൾ](microsoft-foundry-integration.md#7-clean-up-deliberately).

---

## 🏗️ ഏജന്റ് ആർക്കിടെക്ചർ മാതൃകകൾ

### മാതൃക 1: ഉപകരണങ്ങളുള്ള ഒറ്റ ഏജന്റ്

ഏറ്റവും ലളിതമായ ഏജന്റ് മാതൃക - ഒന്നിലധികം ഉപകരണങ്ങൾ ഉപയോഗിക്കാനാകുന്ന ഒരു ഏജന്റ്.

```mermaid
graph TD
    UI[User Interface] --> Agent[AI Agent<br/>gpt-4.1]
    Agent --> Search[Search Tool]
    Agent --> Database[Database Tool]
    Agent --> API[API Tool]
```

**ഏറ്റവും അനുയോജ്യം:**
- ഉപഭോക്തൃ പിന്തുണാ ബോട്ടുകൾ
- ഗവേഷണ സഹായികൾ
- ഡാറ്റാ വിശകലന ഏജന്റുകൾ

**ബന്ധപ്പെട്ട ആപ്ലിക്കേഷൻ സാമ്പിൾ:** `azure-search-openai-demo` RAG പ്രദർശിപ്പിക്കുന്നു; പൊതുവായ, ഏതെങ്കിലും ഉപകരണം ഉപയോഗിക്കാവുന്ന ഏജന്റ് ചക്രം അല്ല.

### മാതൃക 2: RAG ഏജന്റ് (വീണ്ടെടുക്കൽ-വർധിത ജനറേഷൻ)

മറുപടികൾ സൃഷ്ടിക്കുന്നതിന് മുമ്പ് പ്രസക്തമായ ഡോക്യുമെന്റുകൾ വീണ്ടെടുക്കുന്ന ഏജന്റ്.

```mermaid
graph TD
    Query[User Query] --> RAG[RAG Agent]
    RAG --> Vector[Vector Search]
    RAG --> LLM[LLM<br/>gpt-4.1]
    Vector -- Documents --> LLM
    LLM --> Response[Response with Citations]
```

**ഏറ്റവും അനുയോജ്യം:**
- എന്റർപ്രൈസ് വിജ്ഞാനശേഖരങ്ങൾ
- ഡോക്യുമെന്റ് ചോദ്യോത്തര സംവിധാനങ്ങൾ
- അനുസരണവും നിയമപരമായ ഗവേഷണവും

**AZD ടെംപ്ലേറ്റ്:** `azure-search-openai-demo`

### മാതൃക 3: മൾട്ടി-ഏജന്റ് സിസ്റ്റം

സങ്കീർണ്ണമായ ജോലികളിൽ ഒരുമിച്ച് പ്രവർത്തിക്കുന്ന ഒന്നിലധികം പ്രത്യേക ഏജന്റുകൾ.

```mermaid
graph TD
    Orchestrator[Orchestrator Agent] --> Research[Research Agent<br/>gpt-4.1]
    Orchestrator --> Writer[Writer Agent<br/>gpt-4.1-mini]
    Orchestrator --> Reviewer[Reviewer Agent<br/>gpt-4.1]
```

**ഏറ്റവും അനുയോജ്യം:**
- സങ്കീർണ്ണമായ ഉള്ളടക്ക സൃഷ്ടി
- ബഹുഘട്ട പ്രവാഹങ്ങൾ
- വ്യത്യസ്ത വിദഗ്ധത ആവശ്യമായ ജോലികൾ

**കൂടുതൽ അറിയുക:** [മൾട്ടി-ഏജന്റ് ഏകോപന മാതൃകകൾ](../chapter-06-pre-deployment/coordination-patterns.md)

---

## ⚙️ ഏജന്റ് ഉപകരണങ്ങൾ ക്രമീകരിക്കൽ

ഉപകരണങ്ങൾ ഉപയോഗിക്കാനാകുമ്പോഴാണ് ഏജന്റുകൾ കൂടുതൽ ശക്തരാകുന്നത്. സാധാരണ ഉപകരണങ്ങൾ ക്രമീകരിക്കുന്ന വിധം ഇതാ:

### Foundry Agents-ലെ ഉപകരണ ക്രമീകരണം

ഈ **ക്ലാസിക് Agent Service SDK ഭാഗം** ലക്ഷ്യമിടുന്നത് `azure-ai-projects==1.0.0` ഉം `azure-ai-agents==1.1.0` ഉം `azure-identity`ആണ്. ഇത് പുതിയ പതിപ്പിലുള്ള ഏജന്റുകൾക്കായുള്ള/Responses API-യല്ല; ചില നിലവിലെ Foundry ടെംപ്ലേറ്റുകൾ അത് ഉപയോഗിക്കുന്നു. അതുപോലെ ഇത് `azure.ai.agents` AZD എക്സ്റ്റൻഷനും (അല്ല; അത് വേറൊരു പാക്കേജാണ്). `PROJECT_ENDPOINT` ക്ലാസിക് Foundry പ്രോജക്റ്റ് എൻഡ്‌പോയിന്റായി സജ്ജീകരിക്കുകയും നിലവിലുള്ള, പിന്തുണയ്ക്കുന്ന മോഡൽ വിന്യസിക്കൽ ഉപയോഗിക്കുകയും ചെയ്യുക; `MODEL_DEPLOYMENT_NAME` പ്രാദേശികമായി ഉപയോഗിച്ച് പ്രാമാണീകരിക്കുകയും ആവശ്യമായ പ്രോജക്റ്റ് അനുമതികൾ നൽകുകയും ചെയ്യുക. `az login` ഉം സജ്ജീകരിക്കുക.

```python
# agent_config.py
import os
from azure.ai.projects import AIProjectClient
from azure.ai.agents.models import FunctionTool
from azure.identity import DefaultAzureCredential

def search_knowledge_base(query: str) -> str:
    """Search the demonstration knowledge base.

    :param query: Search text.
    :return: Matching demonstration information.
    """
    # Local fixture only, not a production search implementation.
    return "Demo policy: returns are accepted within 30 days."

project_client = AIProjectClient(
    endpoint=os.environ["PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
search_tool = FunctionTool(functions={search_knowledge_base})
project_client.agents.enable_auto_function_calls(search_tool)
agent = project_client.agents.create_agent(
    model=os.environ["MODEL_DEPLOYMENT_NAME"],
    name="Support Agent",
    instructions="Use search_knowledge_base for policy questions. Label results as demo data.",
    tools=search_tool.definitions,
)
```

ഒരു ഫംഗ്ഷൻ സ്കീമ രജിസ്റ്റർ ചെയ്യുന്നത് സേവനത്തിൽ Python പ്രവർത്തിപ്പിക്കില്ല. ഈ SDK-യിൽ, `enable_auto_function_calls` ഉം `agents.runs.create_and_process(...)` ഉം ചേർന്നാണ് രജിസ്റ്റർ ചെയ്ത callback-കൾ ക്ലയന്റ് പ്രോസസ്സിൽ പ്രവർത്തിപ്പിക്കുന്നത്. കാണുക: [റിലീസ് ചെയ്ത SDK ഉദാഹരണം](https://github.com/Azure/azure-sdk-for-python/blob/azure-ai-agents_1.1.0/sdk/ai/azure-ai-agents/samples/agents_tools/sample_agents_auto_function_call.py). പൂർത്തിയാകുമ്പോൾ ക്ലയന്റ് അടയ്ക്കുകയും ഡെമോ ഏജന്റുകളും/ത്രെഡുകളും ഇല്ലാതാക്കുകയും ചെയ്യുക.

### പരിതസ്ഥിതി ക്രമീകരണം

താഴെപ്പറയുന്ന പേരുകൾ **ഉദാഹരണത്തിനുള്ള ഇഷ്ടാനുസൃത ടെംപ്ലേറ്റ് ഇൻപുട്ടുകളാണ്**, ; AZD-യിൽ ഉൾപ്പെടുത്തിയിരിക്കുന്ന സ്വിച്ചുകളല്ല. ആദ്യം ഓരോ മൂല്യവും ഇതിലൂടെ ബന്ധിപ്പിക്കുക: `infra/main.parameters.json`, അടിസ്ഥാനസൗകര്യം, ആപ്ലിക്കേഷൻ കോഡ് എന്നിവയിലേക്ക്. `azd env set` മാത്രം ഏജന്റിന്റെ ഉപകരണങ്ങളോ നിർദ്ദേശങ്ങളോ മാറ്റില്ല.

```bash
# Set up agent-specific environment variables
azd env set AZURE_OPENAI_MODEL "gpt-4.1"
azd env set AGENT_INSTRUCTIONS "You are a helpful assistant..."
azd env set ENABLE_CODE_INTERPRETER "true"
azd env set ENABLE_FILE_SEARCH "true"

# Apply wired infrastructure and application changes
azd up
```

---

## 📊 ഏജന്റുകളെ നിരീക്ഷിക്കൽ

### Application Insights സംയോജനം

നിങ്ങൾ തിരഞ്ഞെടുത്ത ടെംപ്ലേറ്റ് Application Insights പ്രൊവിഷൻ ചെയ്യുകയും ഇൻസ്ട്രുമെന്റേഷൻ ക്രമീകരിക്കുകയും ചെയ്യുന്നുവെങ്കിൽ:

```bash
# Open monitoring dashboard
azd monitor --overview

# Open the Application Insights logs view (not a streaming log tail)
azd monitor --logs

# View live metrics
azd monitor --live
```

### നിരീക്ഷിക്കേണ്ട പ്രധാന മെട്രിക്കുകൾ

| മെട്രിക് | വിവരണം | ലക്ഷ്യം |
|--------|-------------|--------|
| മറുപടി വൈകൽ | മറുപടി സൃഷ്ടിക്കാനുള്ള സമയം | < 5 സെക്കൻഡ് |
| ടോക്കൺ ഉപയോഗം | ഓരോ അഭ്യർത്ഥനയിലുമുള്ള ടോക്കണുകൾ | ചെലവ് നിരീക്ഷിക്കുക |
| ഉപകരണ കോൾ വിജയനിരക്ക് | വിജയകരമായ ഉപകരണ നിർവഹണങ്ങളുടെ % | > 95% |
| പിശക് നിരക്ക് | പരാജയപ്പെട്ട ഏജന്റ് അഭ്യർത്ഥനകൾ | < 1% |
| ഉപയോക്തൃ സംതൃപ്തി | പ്രതികരണ സ്കോറുകൾ | > 4.0/5.0 |

### ഏജന്റുകൾക്കായുള്ള ഇഷ്ടാനുസൃത ലോഗിംഗ്

```python
import os
from azure.monitor.opentelemetry import configure_azure_monitor
from opentelemetry import trace

# Configure Azure Monitor with OpenTelemetry
configure_azure_monitor(
    connection_string=os.environ["APPLICATIONINSIGHTS_CONNECTION_STRING"]
)

tracer = trace.get_tracer(__name__)

def log_agent_interaction(user_query, agent_response, tools_used, latency_ms):
    with tracer.start_as_current_span("agent_interaction") as span:
        span.set_attributes({
            "query_length": len(user_query),  # Do not log raw prompts or personal data
            "response_length": len(agent_response),
            "tools_used": tools_used,
            "latency_ms": latency_ms
        })
```

> **കുറിപ്പ്:** ആവശ്യമായ പാക്കേജ് ഇൻസ്റ്റാൾ ചെയ്യുക: `pip install azure-monitor-opentelemetry`. ഇത് OpenTelemetry ആശ്രിതത്വങ്ങൾ കൊണ്ടുവരുന്നു; ഇറക്കുമതി നെയിംസ്‌പേസ് എന്ന പേരിലുള്ള പാക്കേജ് ഇൻസ്റ്റാൾ ചെയ്യേണ്ടതില്ല `opentelemetry`.

---

## 💰 ചെലവു സംബന്ധിച്ച പരിഗണനകൾ

### മാതൃക അനുസരിച്ചുള്ള കണക്കാക്കിയ മാസച്ചെലവുകൾ

ഇവ ഉദാഹരണ ആസൂത്രണ പരിധികളാണ്; വിലക്കുറിപ്പുകളോ ചെലവിന്റെ പരമാവധി പരിധികളോ അല്ല. പ്രദേശം, മോഡൽ ടോക്കണുകൾ, Search/കമ്പ്യൂട്ട് SKU-കൾ, ഉപകരണ സെഷനുകൾ, സംഭരണം, ട്രാഫിക് എന്നിവ ഇതിലും അധികമാകാം. വിന്യസിക്കുന്നതിന് മുമ്പ് സാമ്പിളിന്റെ ചെലവു മാർഗനിർദേശവും Azure വിലനിർണ്ണയവും പരിശോധിക്കുക. `azd up`.

| മാതൃക | വികസന പരിതസ്ഥിതി | പ്രൊഡക്ഷൻ |
|---------|-----------------|------------|
| ഒറ്റ ഏജന്റ് | $50-100 | $200-500 |
| RAG ഏജന്റ് | $80-150 | $300-800 |
| മൾട്ടി-ഏജന്റ് (2-3 ഏജന്റുകൾ) | $150-300 | $500-1,500 |
| എന്റർപ്രൈസ് മൾട്ടി-ഏജന്റ് | $300-500 | $1,500-5,000+ |

### ചെലവ് ഒപ്റ്റിമൈസ് ചെയ്യാനുള്ള നുറുങ്ങുകൾ

1. **ലളിതമായ ജോലികൾക്ക് gpt-4.1-mini ഉപയോഗിക്കുക** (നിങ്ങളുടെ ടെംപ്ലേറ്റ് ഈ ഇൻപുട്ട് ഉപയോഗിക്കുന്നുവെങ്കിൽ മാത്രം)
   ```bash
   azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
   ```

2. **സുരക്ഷിതവും ആവർത്തിച്ചുള്ളതുമായ അന്വേഷണങ്ങൾക്കായി പരിധിയുള്ള കാഷിംഗ് നടപ്പിലാക്കുക.** ടെനന്റ്/ഉപയോക്തൃ അംഗീകാരം, മോഡൽ വിന്യസിക്കൽ, നിർദ്ദേശങ്ങൾ, വീണ്ടെടുക്കൽ പതിപ്പ് എന്നിവ കാഷെ കീയിൽ ഉൾപ്പെടുത്തുക; കാലാവധി നിശ്ചയിക്കുക. പ്രോസസ്-വ്യാപകമായ, അന്വേഷണത്തെ മാത്രം അടിസ്ഥാനമാക്കിയുള്ള കാഷിലൂടെ സ്വകാര്യ സംഭാഷണ മറുപടികൾ പങ്കിടരുത്. SDK ഏജന്റ് ഒബ്ജക്റ്റിൽ പൊതുവായ `agent.run()` രീതി ഇല്ല.

3. **ഓരോ റണ്ണിനും ടോക്കൺ പരിധികൾ സജ്ജമാക്കുക**
   ```python
   # Set max_completion_tokens when running the agent, not during creation
   run = project_client.agents.runs.create_and_process(
       thread_id=thread.id,
       agent_id=agent.id,
       max_completion_tokens=1000  # Budget across the run; may finish as incomplete
   )
   ```

4. **ഉപയോഗത്തിലില്ലാത്തപ്പോൾ യോഗ്യമായ Container Apps-നെ പൂജ്യത്തിലേക്ക് സ്കെയിൽ ചെയ്യുക**
   ```bash
   # Custom-template input: must map to template.scale.minReplicas
   azd env set MIN_REPLICAS "0"
   ```
   അടിസ്ഥാനസൗകര്യത്തിലെ മാറ്റം പ്രയോഗിക്കുക `azd provision` അല്ലെങ്കിൽ `azd up`ഉപയോഗിച്ച്. പൂജ്യത്തിലേക്ക് സ്കെയിൽ ചെയ്യാൻ അനുയോജ്യമായ ട്രിഗർ വേണം; Search, സംഭരണം, മോഡൽ/ഉപകരണങ്ങളുടെ ചാർജുകൾ ഇതിലൂടെ നിർത്താനാകില്ല.

---

## 🔧 ഏജന്റുകളുടെ പ്രശ്നപരിഹാരം

### സാധാരണ പ്രശ്നങ്ങളും പരിഹാരങ്ങളും

<details>
<summary><strong>❌ ഉപകരണ കോൾ ചെയ്യുമ്പോൾ ഏജന്റ് പ്രതികരിക്കുന്നില്ല</strong></summary>

```bash
# Inspect the application deployment (not the agent's registered tools)
azd show

# Verify OpenAI deployment
az cognitiveservices account deployment list \
  --name $AZURE_OPENAI_NAME \
  --resource-group $RG_NAME

# Check agent logs
azd monitor --logs
```

**സാധാരണ കാരണങ്ങൾ:**
- ഉപകരണ ഫംഗ്ഷൻ സിഗ്നേച്ചർ പൊരുത്തക്കേട്
- ആവശ്യമായ അനുമതികൾ ഇല്ല
- API എൻഡ്‌പോയിന്റ് ലഭ്യമല്ല
</details>

<details>
<summary><strong>❌ ഏജന്റ് മറുപടികളിൽ വലിയ താമസം</strong></summary>

```bash
# Check Application Insights for bottlenecks
azd monitor --live

# Consider using a faster model
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd up
```

**ഒപ്റ്റിമൈസേഷൻ നുറുങ്ങുകൾ:**
- സ്ട്രീമിംഗ് മറുപടികൾ ഉപയോഗിക്കുക
- മറുപടി കാഷിംഗ് നടപ്പിലാക്കുക
- സന്ദർഭ വിൻഡോയുടെ വലുപ്പം കുറയ്ക്കുക
</details>

<details>
<summary><strong>❌ തെറ്റായതോ ഹാല്യൂസിനേഷനുള്ളതോ ആയ വിവരങ്ങൾ ഏജന്റ് നൽകുന്നു</strong></summary>

```python
# Improve with better system prompts
instructions = """
You are a helpful assistant. IMPORTANT:
- Only answer based on provided context
- If you don't know, say "I don't know"
- Always cite your sources
- Never make up information
"""

# Use these instructions in the agent definition.
# For classic file search, first upload/index documents in a vector store,
# then use FileSearchTool(vector_store_ids=[...]) and pass both its
# .definitions and .resources when creating the agent.
```
നിർദ്ദേശങ്ങളും വീണ്ടെടുക്കലും അപകടസാധ്യത കുറയ്ക്കുന്നു; എന്നാൽ വസ്തുതാപരമായ മറുപടികൾ ഉറപ്പുനൽകുന്നില്ല. ഗ്രൗണ്ടഡ് ചോദ്യങ്ങളും പരിധിക്ക് പുറത്തുള്ള ചോദ്യങ്ങളും അറിയാവുന്ന ഉത്തരങ്ങളുമായി താരതമ്യം ചെയ്ത് വിലയിരുത്തുക.
</details>

<details>
<summary><strong>❌ ടോക്കൺ പരിധി കവിഞ്ഞു എന്ന പിശകുകൾ</strong></summary>

```python
# Implement context window management
def truncate_context(messages, max_tokens=8000, model="gpt-4.1"):
    """Approximate content-only budget for objects with .content strings."""
    import tiktoken
    encoding = tiktoken.encoding_for_model(model)
    total_tokens = 0
    truncated = []
    
    for msg in reversed(messages):
        msg_tokens = len(encoding.encode(msg.content))
        if total_tokens + msg_tokens > max_tokens:
            break
        truncated.insert(0, msg)
        total_tokens += msg_tokens
    
    return truncated
```
ഈ ഹെൽപ്പർ role/ഉപകരണ സ്കീമകൾ, സിസ്റ്റം നിർദ്ദേശങ്ങൾ, ഇമേജ് ടോക്കണുകൾ, പ്രോട്ടോക്കോൾ ഓവർഹെഡ് എന്നിവ ഒഴിവാക്കുന്നു. അവയ്ക്കും മറുപടിക്കും ഇടം മാറ്റിവെക്കുക; ഉപകരണ-കോൾ/ഫല ജോടികൾ വിഭജിക്കുകയോ ആവശ്യമായ സിസ്റ്റം നിർദ്ദേശങ്ങൾ ഉപേക്ഷിക്കുകയോ ചെയ്യരുത്. പ്രത്യേകം ഇൻസ്റ്റാൾ ചെയ്യുക `tiktoken` . ഇത് പൊതുവായ സന്ദർഭ-വിൻഡോ പരിശോധനാ ഉപകരണമല്ല.
</details>

---

## 🎓 പ്രായോഗിക അഭ്യാസങ്ങൾ

### അഭ്യാസം 1: അടിസ്ഥാന ഏജന്റിനെ വിന്യസിക്കുക (20 മിനിറ്റ്)

**ലക്ഷ്യം:** AZD ഉപയോഗിച്ച് നിങ്ങളുടെ ആദ്യ AI ഏജന്റിനെ വിന്യസിക്കുക

```bash
# Step 1: Initialize template
azd init --template get-started-with-ai-agents .

# Step 2: Login to Azure
azd auth login
# If you work across tenants, add --tenant-id <tenant-id>

# Step 3: Deploy
azd up

# Step 4: Test the agent
# Expected output after deployment:
#   Deployment Complete!
#   Endpoint: https://<app-name>.<region>.azurecontainerapps.io
# Open the URL shown in the output and try asking a question

# Step 5: View monitoring
azd monitor --overview

# Step 6: Review the listed resources and confirm cleanup
azd down
```

**വിജയ മാനദണ്ഡങ്ങൾ:**
- [ ] ഏജന്റ് ചോദ്യങ്ങൾക്ക് മറുപടി നൽകുന്നു
- [ ] ഇതുവഴി നിരീക്ഷണ ഡാഷ്‌ബോർഡ് ആക്‌സസ് ചെയ്യാനാകും `azd monitor`
- [ ] വിഭവങ്ങൾ വിജയകരമായി വൃത്തിയാക്കി

### പരിശീലനം 2: ഇഷ്ടാനുസൃത ടൂൾ ചേർക്കുക (30 മിനിറ്റ്)

**ലക്ഷ്യം:** ഇഷ്ടാനുസൃത ടൂൾ ഉപയോഗിച്ച് ഒരു ഏജന്റിനെ വികസിപ്പിക്കുക

**ആരംഭിക്കുന്ന സ്ഥിതി:** ഇതിൽ നിന്നുള്ള ക്ലാസിക് SDK ക്ലയന്റ് ഉപയോഗിക്കുക [ടൂൾ കോൺഫിഗറേഷൻ](#tool-configuration-in-foundry-agents)വ്യത്യസ്ത SDK തലമുറയിലുള്ള ഏതെങ്കിലും ടെംപ്ലേറ്റ് ഉപയോഗിക്കരുത്.

1. ഈ നിർണിത ഫിക്‌ചർ ചേർക്കുക `agent_config.py`:
   ```python
   def get_weather(location: str) -> str:
       """Return demonstration weather, not live conditions.

       :param location: City name.
       :return: A clearly labelled fixture.
       """
       print(f"TOOL_CALLED: {location}")
       return f"Demo weather in {location}: Sunny, 72°F (fixture, not live)"
   ```
2. തിരയൽ-ടൂൾ രജിസ്ട്രേഷനും സൃഷ്ടിക്കലും നടത്തുന്ന ബ്ലോക്ക് ഇതുപയോഗിച്ച് മാറ്റിസ്ഥാപിക്കുക:
   ```python
   weather_tool = FunctionTool(functions={get_weather})
   project_client.agents.enable_auto_function_calls(weather_tool)
   agent = project_client.agents.create_agent(
       model=os.environ["MODEL_DEPLOYMENT_NAME"],
       name="Weather Agent",
       instructions="Call get_weather for weather questions; explain that it returns demo data.",
       tools=weather_tool.definitions,
   )
   thread = project_client.agents.threads.create()
   try:
       project_client.agents.messages.create(
           thread_id=thread.id, role="user", content="Use get_weather for Seattle."
       )
       run = project_client.agents.runs.create_and_process(
           thread_id=thread.id, agent_id=agent.id
       )
       if run.status != "completed":
           raise RuntimeError(f"Run status: {run.status}; error: {run.last_error}")
       for message in project_client.agents.messages.list(thread_id=thread.id):
           for text in message.text_messages:
               print(text.text.value)
   finally:
       project_client.agents.threads.delete(thread.id)
       project_client.agents.delete_agent(agent.id)
       project_client.close()
   ```
3. ലോക്കലായി പ്രവർത്തിപ്പിക്കുക (ഇത് നിലവിലുള്ള Azure പ്രോജക്റ്റിനെ വിളിക്കുകയും മോഡൽ നിരക്കുകൾ ഈടാക്കുകയും ചെയ്യും):
   ```bash
   python agent_config.py
   # Expected: TOOL_CALLED: Seattle, then a completed answer labelled demo data.
   ```

**വിജയ മാനദണ്ഡങ്ങൾ:**
- [ ] കാലാവസ്ഥയുമായി ബന്ധപ്പെട്ട ചോദ്യങ്ങൾ ഏജന്റ് തിരിച്ചറിയുന്നു
- [ ] ടൂൾ ശരിയായി വിളിക്കുന്നു
- [ ] മറുപടിയിൽ കാലാവസ്ഥാ വിവരങ്ങൾ ഉൾപ്പെടുന്നു

### പരിശീലനം 3: ഒരു RAG ഏജന്റ് നിർമ്മിക്കുക (45 മിനിറ്റ്)

**ലക്ഷ്യം:** നിങ്ങളുടെ ഡോക്യുമെന്റുകളിൽ നിന്ന് ചോദ്യങ്ങൾക്ക് മറുപടി നൽകുന്ന ഒരു ഏജന്റ് സൃഷ്ടിക്കുക

```bash
# Step 1: Deploy RAG template
azd init --template azure-search-openai-demo .
azd up

# Step 2: Upload your documents
# For the sample's local ingestion path, place supported files in data/.
# Run from the sample root after following its Python environment setup:
./scripts/prepdocs.sh
# Windows PowerShell equivalent: .\\scripts\\prepdocs.ps1

# Step 3: Test with domain-specific questions
# Open the web app URL from the azd up output
# Ask questions about your uploaded documents
# Responses should include citation references like [doc.pdf]
```

**വിജയ മാനദണ്ഡങ്ങൾ:**
- [ ] അപ്‌ലോഡ് ചെയ്ത ഡോക്യുമെന്റുകളിൽ നിന്നുള്ള വിവരങ്ങൾ ഉപയോഗിച്ച് ഏജന്റ് മറുപടി നൽകുന്നു
- [ ] മറുപടികളിൽ അവലംബങ്ങൾ ഉൾപ്പെടുന്നു
- [ ] പരിധിക്ക് പുറത്തുള്ള പരീക്ഷണ ചോദ്യങ്ങൾ അടിസ്ഥാനരഹിതമായ അവകാശവാദങ്ങളില്ലാതെ കൈകാര്യം ചെയ്യുന്നു (ഭാവിയിലെ എല്ലാ ചോദ്യങ്ങൾക്കും ഇത് ഉറപ്പുനൽകുന്നില്ല)

എങ്കിൽ `USE_CLOUD_INGESTION=true`പകരം, ഉദാഹരണത്തിലെ ക്ലൗഡ് ഇൻജഷൻ/അപ്‌ലോഡ് പ്രവാഹം ഉപയോഗിക്കുക; ലോക്കൽ റാപ്പർ മനഃപൂർവം ഇൻജഷൻ ഒഴിവാക്കുന്നു. പരീക്ഷിച്ചശേഷം, പ്രവർത്തിപ്പിച്ച് ഇല്ലാതാക്കേണ്ട വിഭവങ്ങൾ പരിശോധിക്കുക `azd down` RAG പരിതസ്ഥിതിയിൽ

---

## 📚 അടുത്ത ഘട്ടങ്ങൾ

AI ഏജന്റുകളെക്കുറിച്ച് ഇപ്പോൾ നിങ്ങൾക്ക് മനസ്സിലായതിനാൽ, ഈ നൂതന വിഷയങ്ങൾ പര്യവേക്ഷണം ചെയ്യുക:

| വിഷയം | വിവരണം | ലിങ്ക് |
|-------|-------------|------|
| **മൾട്ടി-ഏജന്റ് സിസ്റ്റങ്ങൾ** | ഒന്നിലധികം സഹകരിക്കുന്ന ഏജന്റുകളുള്ള സിസ്റ്റങ്ങൾ നിർമ്മിക്കുക | [റീട്ടെയിൽ മൾട്ടി-ഏജന്റ് ഉദാഹരണം](../../examples/retail-scenario.md) |
| **ഏകോപന മാതൃകകൾ** | ഓർക്കസ്ട്രേഷനും ആശയവിനിമയ മാതൃകകളും മനസ്സിലാക്കുക | [ഏകോപന മാതൃകകൾ](../chapter-06-pre-deployment/coordination-patterns.md) |
| **പ്രൊഡക്ഷൻ വിന്യാസം** | എന്റർപ്രൈസ്-തല ഏജന്റ് വിന്യാസം | [പ്രൊഡക്ഷൻ AI രീതികൾ](../chapter-08-production/production-ai-practices.md) |
| **ഏജന്റ് മൂല്യനിർണയം** | ഏജന്റിന്റെ പ്രകടനം പരീക്ഷിക്കുകയും വിലയിരുത്തുകയും ചെയ്യുക | [AI പ്രശ്നപരിഹാരം](../chapter-07-troubleshooting/ai-troubleshooting.md) |
| **AI വർക്ക്‌ഷോപ്പ് ലാബ്** | പ്രായോഗിക പരിശീലനം: നിങ്ങളുടെ AI പരിഹാരത്തെ AZD-യ്ക്ക് തയ്യാറാക്കുക | [AI വർക്ക്‌ഷോപ്പ് ലാബ്](ai-workshop-lab.md) |

---

## 📖 അധിക വിഭവങ്ങൾ

### ഔദ്യോഗിക ഡോക്യുമെന്റേഷൻ
- [Microsoft Foundry Agent Service](https://learn.microsoft.com/azure/ai-services/agents/)
- [Microsoft Foundry Agent Service ദ്രുതാരംഭം](https://learn.microsoft.com/azure/ai-services/agents/quickstart)
- [Semantic Kernel Agent Framework](https://learn.microsoft.com/semantic-kernel/)

### ഏജന്റുകൾക്കായുള്ള AZD ടെംപ്ലേറ്റുകൾ
- [AI ഏജന്റുകൾ ഉപയോഗിച്ച് ആരംഭിക്കുക](https://github.com/Azure-Samples/get-started-with-ai-agents)
- [Prompty ഉപയോഗിച്ചുള്ള സർഗ്ഗാത്മക എഴുത്ത് ഏജന്റുകൾ](https://github.com/Azure-Samples/contoso-creative-writer)
- [Azure Search OpenAI ഡെമോ](https://github.com/Azure-Samples/azure-search-openai-demo)

### കമ്മ്യൂണിറ്റി വിഭവങ്ങൾ
- [Awesome AZD - ഏജന്റ് ടെംപ്ലേറ്റുകൾ](https://azure.github.io/awesome-azd/?tags=ai-agents)
- [Azure AI Discord](https://discord.gg/microsoft-azure)
- [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG)

### നിങ്ങളുടെ എഡിറ്ററിനായുള്ള ഏജന്റ് സ്കില്ലുകൾ
- [**Microsoft Azure Agent Skills**](https://skills.sh/microsoft/github-copilot-for-azure) GitHub Copilot, Cursor, അല്ലെങ്കിൽ പിന്തുണയ്ക്കുന്ന മറ്റേതെങ്കിലും ഏജന്റിൽ Azure വികസനത്തിനായി വീണ്ടും ഉപയോഗിക്കാവുന്ന AI ഏജന്റ് സ്കില്ലുകൾ ഇൻസ്റ്റാൾ ചെയ്യുക. ഇതിൽ ഇവയ്ക്കുള്ള സ്കില്ലുകളും ഉൾപ്പെടുന്നു [Azure AI](https://skills.sh/microsoft/github-copilot-for-azure/azure-ai), [Microsoft Foundry](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry), [വിന്യാസം](https://skills.sh/microsoft/github-copilot-for-azure/azure-deploy)കൂടാതെ [ഡയഗ്നോസ്റ്റിക്സ്](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics):
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**നാവിഗേഷൻ**
- **മുൻപത്തെ പാഠം**: [Microsoft Foundry സംയോജനം](microsoft-foundry-integration.md)
- **അടുത്ത പാഠം**: [AI മോഡൽ വിന്യാസം](ai-model-deployment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->