# 7. ముగింపు & తదుపరి దశలు

> [!TIP]
> **ముఖ్యమైన సందేశాలు ఇవి**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. మీరు సాధించినవి

అభినందనలు! ఈ వర్క్‌షాప్‌లో మీరు విజయవంతంగా:

| మాడ్యూల్ | సాధించినది |
|:---|:---|
| **మాడ్యూల్ 1** | Azure Developer CLIని తెలుసుకుని, AI టెంప్లేట్‌ను ఎంచుకున్నారు |
| **మాడ్యూల్ 2** | పూర్తి AI ఏజెంట్ల పరిష్కారాన్ని డిప్లాయ్ చేసి, ధృవీకరించారు |
| **మాడ్యూల్ 3** | దాని ఆర్కిటెక్చర్‌ను అర్థం చేసుకోవడానికి టెంప్లేట్‌ను విశ్లేషించారు |
| **మాడ్యూల్ 4** | అన్వేషించారు `azure.yaml` కాన్ఫిగరేషన్ మరియు లైఫ్‌సైకిల్ హుక్స్ |
| **మాడ్యూల్ 5** | మీ స్వంత సందర్భానికి అనుగుణంగా టెంప్లేట్‌ను మార్చుకున్నారు |
| **మాడ్యూల్ 6** | ఇన్‌ఫ్రాస్ట్రక్చర్‌ను సురక్షితంగా తొలగించి, వనరులను నిర్వహించారు |

---

## 2. మీరు నేర్చుకున్న కీలక భావనలు

### Azure Developer CLI (azd)
- `azd init` - టెంప్లేట్‌ల నుంచి ప్రాజెక్ట్‌లను ప్రారంభించడం
- `azd up` - ఒకే కమాండ్‌తో ప్రొవిజన్ చేసి డిప్లాయ్ చేయడం
- `azd env` - ఎన్విరాన్‌మెంట్ వేరియబుళ్లను నిర్వహించడం
- `azd down` - వనరులను సురక్షితంగా శుభ్రపరచడం

### AZD టెంప్లేట్ నిర్మాణం
- `azure.yaml` - కాన్ఫిగరేషన్ మరియు డిప్లాయ్‌మెంట్ హుక్స్
- `infra/` - Bicep ఇన్‌ఫ్రాస్ట్రక్చర్-యాజ్-కోడ్
- `src/` - అప్లికేషన్ సోర్స్ కోడ్
- `scripts/` - ఆటోమేషన్ మరియు సెటప్ స్క్రిప్ట్‌లు

### Microsoft Foundry సామర్థ్యాలు
- తెలివైన సహాయకుల కోసం AI Agent Service
- జ్ఞానాన్ని తిరిగి పొందడానికి File Search మరియు Azure AI Search
- అంతర్నిర్మిత ట్రేసింగ్, మానిటరింగ్ మరియు మూల్యాంకనం
- AI భద్రతను ధృవీకరించడానికి రెడ్ టీమింగ్

---

## 3. మీ అభ్యాస ప్రయాణాన్ని కొనసాగించండి

### తదుపరి సూచించిన దశలు

| మార్గం | వనరు | సమయం |
|:---|:---|:---|
| **పూర్తి కోర్సు** | [ప్రారంభకుల కోసం AZD పాఠ్యక్రమం](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | మీ సౌలభ్యం ప్రకారం |
| **మరో టెంప్లేట్‌ను ప్రయత్నించండి** | [Microsoft Foundry టెంప్లేట్‌లు](https://ai.azure.com/templates) | 1–2 గంటలు |
| **లోతుగా తెలుసుకోండి** | [Azure Developer CLI డాక్యుమెంటేషన్](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | నిరంతరం |
| **కమ్యూనిటీ** | [Azure Discord](https://aka.ms/foundry/discord) | ఈరోజే చేరండి! |

### తదుపరి ప్రయత్నించడానికి సూచించిన టెంప్లేట్‌లు

1. **[AI చాట్‌తో ప్రారంభించండి](https://github.com/Azure-Samples/get-started-with-ai-chat)** - మీ డేటాతో ప్రాథమిక చాట్
2. **[Azure Search OpenAI డెమో](https://github.com/Azure-Samples/azure-search-openai-demo)** - అధునాతన RAG నమూనాలు
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - ఎంటర్‌ప్రైజ్ రిటైల్ సందర్భాలు

---

## 4. వర్క్‌షాప్ సవాలు

మీ నైపుణ్యాలను పరీక్షించడానికి సిద్ధంగా ఉన్నారా? ఈ సవాళ్లను ప్రయత్నించండి:

| సవాలు | వివరణ | కష్టం స్థాయి |
|:---|:---|:---|
| **1. బహుళ-ఏజెంట్ సందర్భం** | వేరే పరిశ్రమ కోసం డిప్లాయ్ చేసి, అనుకూలీకరించండి (ఉదా., ఆరోగ్య సంరక్షణ, ఆర్థిక రంగం) | ⭐⭐ |
| **2. అనుకూల జ్ఞాన ఆధారం** | మీ స్వంత డేటా ఫైళ్లను జోడించి, అనుకూల శోధన సూచికను సృష్టించండి | ⭐⭐⭐ |
| **3. ప్రొడక్షన్ డిప్లాయ్‌మెంట్** | CIని సెటప్ చేయండి/GitHub Actionsను ఉపయోగించి CD `azd pipeline config` | ⭐⭐⭐⭐ |

---

## 5. మీ అభిప్రాయాన్ని పంచుకోండి

మీ అభిప్రాయం ఈ వర్క్‌షాప్‌ను మెరుగుపరచడంలో మాకు సహాయపడుతుంది!

- **GitHub Issues**: [అభిప్రాయాన్ని పోస్ట్ చేయండి](https://github.com/microsoft/azd-for-beginners/issues) - దీనికి ట్యాగ్ చేయండి `Workshop`
- **Discord**: చేరండి [Microsoft Foundry Discord](https://aka.ms/foundry/discord) - ఇక్కడ పోస్ట్ చేయండి `#get-help`
- **సహకారాలు**: పుల్ రిక్వెస్ట్‌లను సమర్పించి వర్క్‌షాప్‌ను మెరుగుపరచడంలో సహాయపడండి!

---

## ధన్యవాదాలు! 🎉

AZD for AI Developers వర్క్‌షాప్‌ను పూర్తి చేసినందుకు ధన్యవాదాలు. Azureలో AI అప్లికేషన్‌లను నిర్మించి, డిప్లాయ్ చేయడానికి అవసరమైన నైపుణ్యాలు మరియు ఆత్మవిశ్వాసాన్ని ఈ అనుభవం మీకు అందించిందని ఆశిస్తున్నాము.

**నిర్మిస్తూ ఉండండి, నేర్చుకుంటూ ఉండండి, Azure AI డెవలపర్ కమ్యూనిటీకి స్వాగతం!**

---

| | |
|:---|:---|
| **📚 కోర్సు హోమ్** | [ప్రారంభకుల కోసం AZD](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 డాక్యుమెంటేషన్** | [Azure Developer CLI డాక్స్](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ AI టెంప్లేట్‌లు** | [Microsoft Foundry టెంప్లేట్‌లు](https://ai.azure.com/templates) |
| **💬 కమ్యూనిటీ** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->