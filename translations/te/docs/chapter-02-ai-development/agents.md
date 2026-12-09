# Azure Developer CLI తో AI ఏజెంట్లు

**అధ్యాయ నావిగేషన్:**
- **📚 కోర్సు హోమ్**: [ఆజెడ్ ఫర్ బిగినర్స్](../../README.md)
- **📖 ప్రస్తుత అధ్యాయం**: అధ్యాయం 2 - AI-ఫస్ట్ అభివృద్ధి
- **⬅️ మునుపటి**: [Microsoft Foundry Integration](microsoft-foundry-integration.md)
- **➡️ తదుపరి**: [AI మోడల్ డిప్లాయ్‌మెంట్](ai-model-deployment.md)
- **🚀 అభివృద్ధి**: [మల్టీ-ఏజెంట్ సొల్యూషన్స్](../../examples/retail-scenario.md)

---

## పరిచయం

AI ఏజెంట్లు స్వయంక్రియ ప్రోగ్రామ్లు కావు, అవి తమ వాతావరణాన్ని గ్రహించగలవు, నిర్ణయాలు తీసుకోవచ్చు, మరియు నిర్దిష్ట లక్ష్యాలను సాధించడానికి చర్యల్ని తీసుకుంటాయి. సాధారణ చాట్బాట్ల కంటే వేరుగా, ఏజెంట్లు చేయగలవు:

- **పరికరాలను ఉపయోగించండి** - APIలను కాల్ చేయండి, డేటాబేస్లను సర్చ్ చేయండి, కోడ్‌ను అమలు చేయండి
- **ప్లాన్ చేయండి మరియు కారణమునండి** - సంక్లిష్ట పనులను దశలుగా విభజించండి
- **ప్రసంగం నుండి నేర్చుకోండి** - మెమరీని నిర్వహించండి మరియు ప్రవర్తనను మార్చుకోండి
- **సహకరించండి** - ఇతర ఏజెంట్లతో పని చేయండి (మల్టీ-ఏజెంట్ సిస్టమ్స్)

ఈ గైడ్ మీకు Azure Developer CLI (azd) ఉపయోగించి Azureకి AI ఏజెంట్లను డిప్లాయ్ చెయ్యడం చూపిస్తుంది.

సంభాషణ ప్రసంగాన్ని ఉపయోగించడం మోడల్ శిక్షణ కాదు: పర్సిస్టెంట్ మెమరీ, యాక్సెస్ కంట్రోల్ మరియు నిల్వ అనువర్తనం ద్వారా అమలు/కాన్ఫిగర్ చేయాలి.

> **Foundry GA నవీకరణ (2026-11-09):** సాధారణంగా అందుబాటులో ఉన్న `microsoft.foundry` 1.0 బండిల్‌ను `azd >= 1.37.0` తో ఇన్‌స్టాల్ చేయండి. మూల్యాంకనలు బేరుగా ఇన్‌స్టాల్ చేయబడతాయి; ఐచ్ఛిక ప్రివ్యూ ఫీచర్స్ మరియు క్రాసిక్ SDK ఫ్రాగ్మెంట్ కింద GAకి బండిల్ ప్రకటన ద్వారా ప్రమోట్ చేయబడవు. ఈ మార్గనిర్దేశం [GA ప్రకటన](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/) మరియు డాక్యుమెంటేషన్ ఆధారంగా ఉంది, ప్రత్యక్ష Azure డిప్లాయ్‌మెంట్ కాదు.

## అభ్యాస లక్ష్యాలు

ఈ గైడ్ పూర్తి చేయడం ద్వారా మీరు:
- AI ఏజెంట్లు ఏమిటి మరియు అవి చాట్బాట్ల నుంచి ఎలా భిన్నంగా ఉంటాయో అర్థం చేసుకోండి
- AZD ఉపయోగించి ప్రీ-বిల్ట్ AI ఏజెంట్ టెంప్లేట్లను డిప్లాయ్ చేయండి
- ఫౌండ్రీ ఏజెంట్లను కస్టమ్ ఏజెంట్లకు కాన్ఫిగర్ చేయండి
- ప్రాథమిక ఏజెంట్ ప్యాటర్న్‌లు అమలు చేయండి (పరికర వినియోగం, RAG, మల్టీ-ఏజెంట్)
- డిప్లాయ్ చేసిన ఏజెంట్లను మానిటర్ చేయండి మరియు లోపాల నివారణ చేయండి

## అభ్యాస ఫలితాలు

పూర్తి చేసిన తర్వాత, మీరు చేయగలుగుతారు:
- ఏజెంట్ అప్లికేషన్‌లను ఒకే కమాండ్ తో Azureకి డిప్లాయ్ చేయండి
- ఏజెంట్ పరికరాలు మరియు సామర్ధ్యాలను కాన్ఫిగర్ చేయండి
- ఏజెంట్లతో రిట్రీవల్-ఆగ్మెంటెడ్ జనరేషన్ (RAG) అమలు చేయండి
- సంక్లిష్ట వర్క్‌ఫ్లోల కోసం మల్టీ-ఏజెంట్ ఆర్కిటెక్చర్లను డిజైన్ చేయండి
- సాధారణ ఏజెంట్ డిప్లాయ్‌మెంట్ సమస్యలను పరిష్కరించండి

---

## 🤖 ఏజెంట్ చాట్బాట్ కంటే ఎలా భిన్నం?

| లక్షణం | చాట్బాట్ | AI ఏజెంట్ |
|---------|---------|----------|
| **ప్రవర్తన** | ప్రాంప్ట్‌లకు స్పందిస్తుంది | స్వయంచాలక చర్యలు తీసుకుంటుంది |
| **పరికరాలు** | రిట్రీవల్ లేదా పరికరాలు ఉపయోగించవచ్చు | సాధారణంగా లక్ష్యంగా కేంద్రీకృత లూప్‌లో పరికరాలు ఉపయోగిస్తుంది |
| **మెమరీ** | అనువర్తనంపై ఆధారపడి ఉంటుంది | స్పష్టంగా అమలు చేయబడితేనే పర్సిస్టెంట్ మెమరీ ఉంటుంది |
| **ప్రణాళిక** | ఒక్కసారి ప్రతిస్పందన | బహుళ దశల కారణం |
| **సహకారం** | ఒక్క ఎంటిటీ | ఇతర ఏజెంట్లతో కలిసి పనిచేయగలదు |

### సరళమైన సమానత

- **చాట్బాట్** = సమాచారం డెస్క్ వద్ద ప్రశ్నలకు సహాయకుడు
- **AI ఏజెంట్** = ఫోన్లు చేయగల వ్యక్తిగత సహాయకుడు, అపాయింట్‌మెంట్‌లు బుక్ చేయగలడు, మరియు పనులను పూర్తి చేయగలడు

---

## 🚀 త్వరిత ఆరంభం: మీ మొదటి ఏజెంట్‌ను డిప్లాయ్ చేయండి

ఒక **కొత్త ఖాళీ వర్కింగ్ డైరెక్టరీ**లో ఓ ఎంపికను ఎంచుకోండి. చివరిలో ఉన్న `.` ఆ డైరెక్టరీలో ఆరంభిస్తుంది; స్పష్టమైన గమ్యం లేకుండా, ప్రస్తుత AZD ఒక టెంప్లేట్ పేరుతో సబ్‌డైరెక్టరీని సృష్టించవచ్చు మరియు మీ షెల్ డైరెక్టరీని మార్చదు. వేర్వేరు టెంప్లేట్లు/పరిసరాలు వేర్వేరు డైరెక్టరీలలో ఉంచండి.

క్రింద చూపబడిన సమయం/ఖర్చు పరిధులు ఉదాహరణాత్మకంగా ఉన్నవి, ధృవీకరించిన కొటేషన్స్ కారు. ప్రతీ నమూనా ప్రస్తుత ముందస్తు షరతులు, ధరలు, మోడల్ కోటా మరియు ఐచ్ఛిక సేవలను ఎత్తిపారే ముందు తనిఖీ చెయ్యండి.

### ఎంపిక 1: ఫౌండ్రి ఏజెంట్లు టెంప్లేట్ (సిఫార్సు చేయబడింది)

```bash
# Initialize the AI agents template
azd init --template get-started-with-ai-agents .

# Deploy to Azure
azd up
```

**ఏం డిప్లాయ్ అవుతుంది:** ఉదాహరణ యొక్క ప్రస్తుత ఇన్‌ఫ్రాస్ట్రక్చర్ మరియు ఎన్నుకున్న ఎంపికలు మోడల్, సాధనాలు, హోస్టింగ్ మరియు మానిటరింగ్ వనరులను నిర్ణయిస్తాయి. ప్రావిజనింగ్ ముందు దీని README మరియు `infra/`ని సమీక్షించండి; ప్రతి ఏజెంట్ టెంప్లేట్‌లో Search లేదా వెబ్ ఇంటర్ఫేస్ ఉంటుందని అనుకోకండి.

**సమయం:** సుమారు 15-20 నిమిషాలు
**ఖర్చు:** సుమారు $100-150/నెల (డెవలప్‌మెంట్)

### ఎంపిక 2: Prompty తో సృజనాత్మక రచనా ఏజెంట్లు

```bash
# Initialize the Prompty-based agent template
azd init --template https://github.com/Azure-Samples/contoso-creative-writer .

# Deploy to Azure
azd up
```

**ఎంతదాకా డిప్లాయ్ అవుతుంది:** Azure OpenAI, Bing Grounding మరియు Azure AI Search ఉపయోగించి FastAPI/Prompty బహుళ ఏజెంట్ రైటింగ్ సాంపుల్. పూర్వపు `agent-openai-python-prompty` రిపాజిటరీ ఇక్కడికి రీడైరెక్ట్ అవుతుంది; ఇది ఒక కనిష్ట Azure Functions వాతావరణ ఏజెంట్ టెంప్లేట్ కాదు. హోస్టింగ్, మోడల్ కోటా మరియు Bing Grounding అవసరాలకు ఇప్పటికే ఉన్న READMEని అనుసరించండి.

**సమయం:** సుమారు 10-15 నిమిషాలు
**ఖర్చు:** సుమారు $50-100/నెల (డెవలప్మెంట్)

### ఎంపిక 3: RAG చాట్ ఏజెంట్

```bash
# Initialize RAG chat template
azd init --template azure-search-openai-demo .

# Deploy to Azure
azd up
```

**ఎంతదాకా డిప్లాయ్ అవుతుంది:**
- ✅ Microsoft Foundry మోడల్స్
- ✅ నమూనా డేటా తో Azure AI Search
- ✅ డాక్యుమెంట్ ప్రాసెసింగ్ పైప్‌లైన్
- ✅ ఉదాహరణలతో చాట్ ఇంటర్‌ఫేస్

**సమయం:** సుమారు 15-25 నిమిషాలు
**ఖర్చు:** సుమారు $80-150/నెల (అభివృద్ధి)

### ఎంపిక 4: GA Foundry బండిల్‌తో హోస్టడ్ ఏజెంట్

ప్రాథమిక Python ఏజెంట్ ఫ్రేమ్‌వర్క్ రిస్పాంసెస్ API నమూనా కోసం [సంపూర్ణ హోస్టడ్-ఏజెంట్ వాటర్‌థ్రూ](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)ని ఉపయోగించండి. ఈ కోడ్-డిప్లాయ్‌మెంట్ మార్గం కోసం Python 3.13+, ప్రస్తుత uv, Foundry అనుమతులు, మరియు ప్రాంతీయ మోడల్ కోటా అవసరం. Azure CLI క్రెడెన్షియల్స్ ఉపయోగిస్తున్నప్పుడు స్థానిక SDK కాల్స్‌ను ప్రత్యేకంగా 인증 చేసుకోవాలి.

```bash
azd auth login
azd ext install microsoft.foundry
```

ఖాళీ డైరెక్టరీలో నమూనాను ప్రారంభించండి:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

కొత్త లేదా ఇప్పటికే ఉన్న ప్రాజెక్టును ఎంచుకోండి, `azure.yaml`ని సమీక్షించండి, మరియు `azd provision` ను నడపండి. ఏజెంట్ ఇన్స్పెక్టర్ తెరవడానికి `azd ai agent run` ఉపయోగించండి మరియు ఆ డైరెక్టరీలోని మరో టెర్మినల్ నుండి `azd ai agent invoke --local "Explain how this agent is hosted."` ను నడపండి. స్థానిక ధృవీకరణ తర్వాత, డిప్లాయ్ చేసిన రిస్పాన్స్‌ను పోల్చడానికి `azd deploy` మరియు `azd ai agent invoke "Explain how this agent is hosted."` ఉపయోగించండి. Foundry అప్‌లోడ్ చేసిన మూలాన్ని దూరంగా నిర్మిస్తుంది; స్థానిక కంటెయినర్ బిల్డ్ అవసరం లేదు.

**ఏ సమయానికి `azd ai agent init` మరియు ఏ సమయానికి `azd init --template` ఉపయోగించాలి:**

| దృష్టికోణం | ఉత్తమం | ఇది ఎలా పనిచేస్తుంది |
|----------|----------|------|
| `azd init --template` | పని చేస్తున్న నమూనా యాప్ నుండి ప్రారంభించడం | కోడ్ + ఇన్ఫ్రా సహా పూర్తి టెంప్లేట్ రీపోను క్లోన్ చేస్తుంది |
| `azd ai agent init --template` | ప్రస్తుత Foundry ఏజెంట్ ప్రాజెక్టును అనుకూలపరచడం | `azure.yaml` ప్రాజెక్టు డాక్యుమెంట్ మరియు దాని నిర్వచనాలను ఉపయోగిస్తుంది |

> **సూం చి:** ఎంపికలు 1-3 పూర్తి అనువర్తన టెంప్లేట్ల నుండి ప్రారంభమవుతాయి; ఎంపిక 4 GA హోస్ట్-ఏజెంట్ వర్క్‌ఫ్లో నేర్పిస్తుంది. ఏదైనా ప్రారంభ కమాండ్ పాత ఏజెంట్ మానిఫెస్ట్‌లను ఆటోమేటిక్‌గా మార్చదు. ఒక నేరుగా ఏజెంట్ నిర్వచనాన్ని ఇప్పటికే ఉన్న ప్రాజెక్టులో జోడించడానికి, [ప్రారంభ మరియు మార్పిడి మార్గదర్శకాలను](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init) చూడండి.

వేరు వేరు గా `azure.ai.evaluations` ని ఇన్‌స్టాల్ చేయండి టెస్ట్ డేటా/రూబ్రిక్స్ ఉత్పత్తి చేసే, మూల్యాంకనం అమర్చే, మరియు `azd ai eval` ఉపయోగించి నడిపే కోసం. ఆప్టిమైజేషన్ అనుకూల మూల్యాంకనాన్ని మళ్లీ ఉపయోగించవచ్చు; ఒకదాన్ని స్పష్టంగా అమలులో పెట్టేముందు అభ్యర్థులను సమీక్షించండి. పాత ఉదాహరణలను మళ్లీ ఉపయోగించే ముందు [మూల్యాంకన వర్క్‌ఫ్లో](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) మరియు [ఆప్టిమైజేషన్ మార్పిడి](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration) ను అనుసరించండి. శుభ్రపరిచేందుకు, మళ్లీ ఉపయోగించిన Foundry ప్రాజెక్టు వనరులు `azd down` తరువాత మిగులుతాయి; కొత్తగా సృష్టించిన ప్రాజెక్టు వనరు సమూహం తొలగించబడుతుంది. [వాక్‌త్రూ శుభ్రపరిచే సూచనలు](microsoft-foundry-integration.md#7-clean-up-deliberately) చూడండి.

---

## 🏗️ ఏజెంట్ ఆర్కిటెక్చర్ నమూనాలు

### నమూనా 1: సాధనాలతో ఒక ఏజెంట్

అత్యంత సాధారణ ఏజెంట్ నమూనా - ఒక ఏజెంట్ అనేక సాధనాలను ఉపయోగించగలదు.

```mermaid
graph TD
    UI[User Interface] --> Agent[AI Agent<br/>gpt-4.1]
    Agent --> Search[Search Tool]
    Agent --> Database[Database Tool]
    Agent --> API[API Tool]
```

**ఉత్తమంగా:**
- కస్టమర్ సపోర్ట్ బాట్స్
- పరిశోధనా సహాయకులు
- డేటా విశ్లేషణ ఏజెంట్లు

**సంబంధిత అనువర్తన నమూనా:** `azure-search-openai-demo` RAG ని ప్రదర్శిస్తుంది, సాధారణ ఏదైనా సాధన ఏజెంట్ లూప్ కాదు.

### నమూనా 2: RAG ఏజెంట్ (రిట్రీవల్-ఆగ్మెంటెడ్ జనరేషన్)

ప్రతిస్పందనలు సృష్టించే ముందు సంబంధిత పత్రాలను పొందే ఏజెంట్.

```mermaid
graph TD
    Query[User Query] --> RAG[RAG Agent]
    RAG --> Vector[Vector Search]
    RAG --> LLM[LLM<br/>gpt-4.1]
    Vector -- Documents --> LLM
    LLM --> Response[Response with Citations]
```

**ఉత్తమంగా:**
- ఎంటర్ప్రైజ్ జ్ఞానం స్థాపనలు
- పత్రాల Q&A వ్యవస్థలు
- కంప్లయన్స్ మరియు చట్ట పరిశోధన

**AZD టెంప్లేట్:** `azure-search-openai-demo`

### నమూనా 3: బహుళ ఏజెంట్ వ్యవస్థ

సంక్లిష్ట పనులపై కలిసి పనిచేస్తున్న అనేక ప్రత్యేక ఏజెంట్లు.

```mermaid
graph TD
    Orchestrator[Orchestrator Agent] --> Research[Research Agent<br/>gpt-4.1]
    Orchestrator --> Writer[Writer Agent<br/>gpt-4.1-mini]
    Orchestrator --> Reviewer[Reviewer Agent<br/>gpt-4.1]
```

**ఉత్తమంగా:**
- సంక్లిష్ట కంటెంట్ జనరేషన్
- బహుళ దశల వర్క్‌ఫ్లోలు
- వివిధ నైపుణ్యాలను అవసరమైన పనీలు

**మరింత తెలుసుకోండి:** [బహుళ ఏజెంట్ సమన్వయ నమూనాలు](../chapter-06-pre-deployment/coordination-patterns.md)

---

## ⚙️ ఏజెంట్ సాధనాల విన్యాసం

ఏజెంట్లు సాధనాలను ఉపయోగించగలగడం ద్వారా శక్తివంతంగా మారుతాయి. సాధారణ సాధనలను ఎలాగు విన్యాసం చేయాలో ఇక్కడ ఉంది:

### Foundry ఏజెంట్లలో సాధన విన్యాసం

ఈ **పారంపరిక ఏజెంట్ సేవ SDK భాగం** `azure-ai-projects==1.0.0` మరియు `azure-ai-agents==1.1.0` తో `azure-identity` ను లక్ష్యంగా పెట్టుకుంది. ఇది కొంత కొత్త Foundry టెంప్లేట్లలో ఉపయోగించే కొత్త వెర్షన్ ఏజెంట్/Responses API కాదు, కాదంటూ `azure.ai.agents` AZD పొడగింపు (మరొక ప్యాకేజ్). ఈ API తరం మిశ్రితం చేయవద్దు. `PROJECT_ENDPOINT` ను క్లాసిక్ Foundry ప్రాజెక్టు ఎండ్‌పాయింట్‌గా మరియు `MODEL_DEPLOYMENT_NAME` ను ఇప్పటికే మద్దతు పొందిన మోడల్ విన్యాసంగా సెట్ చేయండి; లోకల్‌గా `az login` తో ధృవీకరించండి మరియు అవసరమైన ప్రాజెక్టు అనుమతులు ఇవ్వండి.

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

ఒక ఫంక్షన్ స్కీమాను నమోదు చేయడం సర్వీస్ పై పైథాన్ నడపదు. ఈ SDK లో, `enable_auto_function_calls` తో పాటు `agents.runs.create_and_process(...)` నమోదు చేసిన కోల్‌బ్యాక్‌లను మీ క్లయింట్ ప్రక్రియలో నడిపిస్తాయి. [విడుదల పొందిన SDK ఉదాహరణ](https://github.com/Azure/azure-sdk-for-python/blob/azure-ai-agents_1.1.0/sdk/ai/azure-ai-agents/samples/agents_tools/sample_agents_auto_function_call.py) చూడండి. పనిఅంతమయ్యాక క్లయింట్‌ను మూసి ప్రదర్శన ఏజెంట్ల/థ్రెడ్‌లను తొలగించండి.

### పరిసరాల విన్యాసం

కింద ఇచ్చిన పేర్లు **ఉదాహరణకు తయారుచేసిన టెంప్లేట్ ఇన్‌పుట్లు**, బిల్ట్-ఇన్ AZD స్విచెస్ కాదు. ముందుగా ప్రతి విలువను `infra/main.parameters.json`, మౌలిక సదుపాయాలు, మరియు అప్లికేషన్ కోడ్ ద్వారా పంపండి. `azd env set` మాత్రమే ఏజెంట్ సాధనాలను లేదా సూచనలను మార్చదు.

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

## 📊 మానిటరింగ్ ఏజెంట్లు

### అప్లికేషన్ ఇన్సైట్స్ ఇంటిగ్రేషన్

మీరు ఎంపిక చేసిన టెంప్లేట్ అప్లికేషన్ ఇన్సైట్స్‌ను ప్రొవిజన్ చేసి ఇన్‌స్ట్రుమెంటేషన్‌ను కాంఫిగర్ చేస్తే:

```bash
# Open monitoring dashboard
azd monitor --overview

# Open the Application Insights logs view (not a streaming log tail)
azd monitor --logs

# View live metrics
azd monitor --live
```

### ట్రాక్ చేయాల్సిన ప్రధాన మెట్రిక్స్

| మెట్రిక్ | వివరణ | లక్ష్యం |
|--------|-------------|--------|
| ప్రతిస్పందన లేటెన్సీ | ప్రత్యుత్తరాన్ని సృష్టించే సమయం | < 5 సెకన్లు |
| టోకెన్ వినియోగం | ప్రతి అభ్యర్థనకు టోకెన్‌లు | ఖర్చును గమనించండి |
| టూల్ కాల్ సక్సెస్ రేటు | విజయవంతమైన టూల్ కార్యాచరణల శాతం | > 95% |
| పొరపాటు రేటు | విఫలమైన ఏజెంట్ అభ్యర్థనలు | < 1% |
| వినియోగదారుడు సంతృప్తి | ప్రతిపుష్టి స్కోర్లు | > 4.0/5.0 |

### ఏజెంట్ల కోసం కస్టమ్ లాగింగ్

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

> **గమనిక:** కావలసిన ప్యాకేజ్‌ను ఇన్‌స్టాల్ చేయండి: `pip install azure-monitor-opentelemetry`. ఇది OpenTelemetry డిపెండెన్సీలను తీసుకువస్తుంది; `opentelemetry` అనే ప్యాకేజ్‌ను ఇన్‌స్టాల్ చేయడానికి దిగుమతి నేమ్‌స్పేస్ అవసరంありません.

---

## 💰 ఖర్చు గురించి ఆలోచనలు

### నమూనా ప్రకారం అంచనా మాసిక ఖర్చులు

ఇవి ఉదాహరణలుగా ఆలోచనలు మాత్రమే, కోట్‌లు లేదా ఖర్చు పరిమితులు కావు. ప్రాంతం, మోడల్ టోకెన్లు, సెర్చ్/కంప్యూట్ SKUలు, టూల్ సెషన్లు, స్టోరేజ్ మరియు ట్రాఫిక్ వీటిని మించవచ్చు. `azd up`కు ముందు నమూనా ఖర్చు దిశనిర్దేశకాలు మరియు Azure ధరలను తనిఖీ చేయండి.

| నమూనా | డెవ్ పరిసరాలు | ప్రొడక్షన్ |
|---------|-----------------|------------|
| సింగిల్ ఏజెంట్ | $50-100 | $200-500 |
| RAG ఏజెంట్ | $80-150 | $300-800 |
| మల్టీ-ఏజెంట్ (2-3 ఏజెంట్లు) | $150-300 | $500-1,500 |
| ఎంటర్‌ప్రైజ్ మల్టీ-ఏజెంట్ | $300-500 | $1,500-5,000+ |

### ఖర్చు ఆప్టిమైజేషన్ సూచనలు

1. **సాధారణ పనులకు gpt-4.1-mini ఉపయోగించండి** (మీ టెంప్లేట్ ఈ ఇన్‌పుట్‌ను వాడితే మాత్రమే)
   ```bash
   azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
   ```

2. **భద్రతతో, పునరావృత ప్రశ్నలకు స్కోప్ కాషింగ్ అమలు చేయండి.** కాష్ కీ లో టెనెంట్/వినియోగదారు అనుమతి, మోడల్ డిప్లాయ్‌మెంట్, సూచనలు, మరియు రిట్రీవల్ వెర్షన్‌ను చేర్చండి; గడువు సెట్ చేయండి. వ్యక్తిగత సంభాషణ ప్రతిస్పందనలను ప్రాసెస్-వైడ్ క్వెరీ-కేవలం కాష్ ద్వారా పంచుకోకండి. SDK ఏజెంట్ ఆబ్జెక్ట్‌కు సాధారణ `agent.run()` మETHOD లేదు.

3. **ప్రతి మార్గంలో టోకెన్ పరిమితులను సెట్ చేయండి**
   ```python
   # Set max_completion_tokens when running the agent, not during creation
   run = project_client.agents.runs.create_and_process(
       thread_id=thread.id,
       agent_id=agent.id,
       max_completion_tokens=1000  # Budget across the run; may finish as incomplete
   )
   ```

4. **ఉపయోగంలో లేని సమయంలో అర్హత గల కంటెయినర్ యాప్స్‌ను జీరో స్థానానికి స్కేలు చేయండి**
   ```bash
   # Custom-template input: must map to template.scale.minReplicas
   azd env set MIN_REPLICAS "0"
   ```
   ఇన్ఫ్రాస్ట్రక్చర్ మార్పును `azd provision` లేదా `azd up`తో వర్తింపచేయండి. జీరోకి స్కేలు చేయడం సెర్చ్, స్టోరేజ్ లేదా మోడల్/టూల్ చార్జీలను ఆపదు, కావలసిన ట్రిగ్గర్ అవసరం.

---

## 🔧 ఏజెంట్ల సమస్య పరిష్కారం

### సాధారణ సమస్యలు మరియు పరిష్కారాలు

<details>
<summary><strong>❌ ఏజెంట్ టూల్ కాల్స్‌కు స్పందించడంలేదు</strong></summary>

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

**సాధారణ కారణాలు:**
- టూల్ ఫంక్షన్ సిగ్నేచర్ అనుచితం
- అవసరమైన అనుమతులు లేవు
- API ఎండ్‌పాయింట్ అందుబాటులో లేదు
</details>

<details>
<summary><strong>❌ ఏజెంట్ స్పందనలలో అధిక లేటెన్సీ</strong></summary>

```bash
# Check Application Insights for bottlenecks
azd monitor --live

# Consider using a faster model
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd up
```

**ఆప్టిమైజేషన్ సూచనలు:**
- స్ట్రీమింగ్ ప్రతిస్పందనలను ఉపయోగించండి
- ప్రతిస్పందన కాషింగ్ అమలు చేయండి
- సందర్భ విండో పరిమాణాన్ని తగ్గించండి
</details>

<details>
<summary><strong>❌ ఏజెంట్ తప్పు లేదా హల్యూసినేషన్ సమాచారం ఇవ్వడం</strong></summary>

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
సూచనలు మరియు రిట్రీవల్ ప్రమాదాన్ని తగ్గిస్తాయి; ఎటువంటి నిబంధనలు వాస్తవ సమాధానాలను హామీ ఇవ్వవు. స్థిరమైన మరియు పరిధిని మించి ప్రశ్నలను తెలిసిన సమాధానాలతో నిర్ధారించండి.
</details>

<details>
<summary><strong>❌ టోకెన్ పరిమితి మించిపోయిన పొరపాట్లు</strong></summary>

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
ఈ సహాయకుడు పాత్ర/సాధనం స్కీమాలు, సిస్టమ్ సూచనలు, ఇమేజ్ టోకెన్స్ మరియు ప్రోటోకాల్ ఓవర్‌హెడ్ ను తొలగిస్తుంది. వాటికీ మరియు కంప్లీషన్‌కు స్థలం వెదకండి; సాధనం-కాల్/ఫలితం జతలను విడగొట్టవద్దు లేదా అవసరమైన సిస్టమ్ సూచనలను తొలగించవద్దు. `tiktoken`ని విడిగా ఇన్స్టాల్ చేయండి. ఇది సాధారణ కాన్టెక్స్ట్-విండో ప్రమాణకర్త కాదిఅ 
</details>

---

## 🎓 హ్యాండ్స్-ఆన్ వ్యాయామాలు

### వ్యాయామం 1: ఒక ఆధార Agentని పరిధిలో ఉంచండి (20 నిమిషాలు)

**లక్ష్యం:** AZD ఉపయోగించి మీ మొదటి AI ఏజెంట్‌ని డిప్లాయ్ చేయండి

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

**విజయ సూత్రాలు:**
- [ ] ఏజెంట్ ప్రశ్నలకు స్పందిస్తుంది
- [ ] `azd monitor` ద్వారా మానిటరింగ్ డాష్‌బోర్డు యాక్సెస్ చేయవచ్చు
- [ ] వనరులు విజయవంతంగా శుభ్రపరిచినవి

### ఆస్సలయం 2: అనుకూల టూల్ చేర్చండి (30 నిమిషాలు)

**లక్ష్యం:** ఏజెంట్‌ను అనుకూల టూల్‌తో విస్తరించండి

**ప్రారంభ బిందువు:** వివిధ SDK తుది సృష్టితో కూడిన ఏదైనా సెప్టంప్లేట్ కాకుండా [టూల్ కాన్ఫిగరేషన్](#tool-configuration-in-foundry-agents) నుండి క్లాసిక్ SDK క్లయింట్‌ను ఉపయోగించండి.

1. ఈ నిర్దిష్ట ఫిక్స్చర్‌ను `agent_config.py`లో జోడించండి:
   ```python
   def get_weather(location: str) -> str:
       """Return demonstration weather, not live conditions.

       :param location: City name.
       :return: A clearly labelled fixture.
       """
       print(f"TOOL_CALLED: {location}")
       return f"Demo weather in {location}: Sunny, 72°F (fixture, not live)"
   ```
2. సెర్చ్-టూల్ రిజిస్ట్రేషన్ మరియు సృష్టి బ్లాక్‌ని ఈ క్రిందివిగా మార్చండి:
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
3. స్థానికంగా నడపండి (ఇది ఉన్న Azure ప్రాజెక్ట్‌ను పిలవడం మరియు మోడల్ ఛార్జులను పెట్టుకుంటుంది):
   ```bash
   python agent_config.py
   # Expected: TOOL_CALLED: Seattle, then a completed answer labelled demo data.
   ```

**విజయ ప్రమాణాలు:**
- [ ] ఏజెంట్ వాతావరణ సంబంధించిన ప్రశ్నలను గుర్తిస్తుంది
- [ ] టూల్ సరిగా పిలవబడింది
- [ ] సమాధానం వాతావరణ సమాచారాన్ని కలిగి ఉంది

### వ్యాయామం 3: RAG ఏజెంట్‌ను నిర్మించండి (45 నిమిషాలు)

**లక్ష్యం:** మీ డాక్యుమెంట్ల నుండి ప్రశ్నలకు సమాధానం ఇవ్వగల ఏజెంట్‌ను సృష్టించండి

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

**విజయ ప్రమాణాలు:**
- [ ] ఏజెంట్ అప్లోడ్ చేసిన డాక్యుమెంట్ల నుండి సమాధానం ఇస్తుంది
- [ ] సమాధానాలు స్ట్రోతాలతో సహా ఉంటాయి
- [ ] పరిధి వెలుపల పరీక్షా ప్రశ్నలు మద్దతు లేని హామీల లేకుండా వ్యవహరించబడతాయి (ప్రతి భవిష్యత్తు ప్రశ్నకి హామీ కాదు)

`USE_CLOUD_INGESTION=true` ఉంటే, నమూనా క్లోడ్ ఇంజెస్టన్/అప్లోడ్ వర్క్‌ఫ్లో వాడండి; స్థానిక రాపెర్ అవగాహనను జయించదు. పరీక్ష తర్వాత, RAG వాతావరణంలో `azd down` నడపండి మరియు తొలగించాల్సిన వనరులను పరిశీలించండి.

---

## 📚 తదుపరి దశలు

ఇప్పుడు మీరు AI ఏజెంట్లను అర్థం చేసుకున్నందున, ఈ అభివృద్ధి అంశాలను అన్వేషించండి:

| విషయం | వివరణ | లింక్ |
|-------|-------------|------|
| **మల్టీ-ఏజెంట్ సిస్టమ్‌లు** | బహుళ సహకరించే ఏజెంట్లతో సిస్టమ్‌లను నిర్మించండి | [రెటైల్ మల్టీ-ఏజెంట్ ఉదాహరణ](../../examples/retail-scenario.md) |
| **కోఆర్డినేషన్ నమూనాలు** | సమన్వయం మరియు కమ్యూనికేషన్ నమూనాలను నేర్చుకోండి | [కోఆర్డినేషన్ నమూనాలు](../chapter-06-pre-deployment/coordination-patterns.md) |
| **ఉత్పత్తి అమలు** | సంస్థ-సిద్ధమైన ఏజెంట్ అమలుకు | [ఉత్పత్తి AI ఆచారాలు](../chapter-08-production/production-ai-practices.md) |
| **ఏజెంట్ పరిశీలన** | ఏజెంట్ పనితీరు పరీక్ష మరియు మూల్యాంకనం | [AI సమస్య పరిష్కారం](../chapter-07-troubleshooting/ai-troubleshooting.md) |
| **AI వర్క్‌షాప్ ల్యాబ్** | చేతితో చేయడం: మీ AI పరిష్కారాన్ని AZD-కు సిద్ధం చేయండి | [AI వర్క్‌షాప్ ల్యాబ్](ai-workshop-lab.md) |

---

## 📖 అదనపు వనరులు

### అధికారిక డాక్యుమెంటేషన్
- [Microsoft Foundry Agent Service](https://learn.microsoft.com/azure/ai-services/agents/)
- [Microsoft Foundry Agent Service త్వరిత ప్రారంభం](https://learn.microsoft.com/azure/ai-services/agents/quickstart)
- [సెమాంటిక్ కర్నల్ ఏజెంట్ ఫ్రేమ్‌వర్క్](https://learn.microsoft.com/semantic-kernel/)

### ఏజెంట్ల కోసం AZD టెంప్లేట్లు
- [AI ఏజెంట్లతో ప్రారంభించండి](https://github.com/Azure-Samples/get-started-with-ai-agents)
- [Promptyతో సృజనాత్మక రచనా ఏజెంట్లు](https://github.com/Azure-Samples/contoso-creative-writer)
- [Azure Search OpenAI డెమో](https://github.com/Azure-Samples/azure-search-openai-demo)

### కమ్యూనిటీ వనరులు
- [అద్భుతమైన AZD - ఏజెంట్ టెంప్లేట్లు](https://azure.github.io/awesome-azd/?tags=ai-agents)
- [Azure AI డిస్కోర్డ్](https://discord.gg/microsoft-azure)
- [Microsoft Foundry డిస్కోర్డ్](https://discord.gg/nTYy5BXMWG)

### మీ ఎడిటర్ కోసం ఏజెంట్ నైపుణ్యాలు
- [**Microsoft Azure ఏజెంట్ నైపుణ్యాలు**](https://skills.sh/microsoft/github-copilot-for-azure) - GitHub Copilot, Cursor లేదా ఏ మద్దతు ఉన్న ఏజెంట్లో Azure అభివృద్ధికి ఉపయోగించే పునర్వినియోగించుకునే AI ఏజెంట్ నైపుణ్యాలను ఇన్‌స్టాల్ చేయండి. ఇందులో [Azure AI](https://skills.sh/microsoft/github-copilot-for-azure/azure-ai), [Microsoft Foundry](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry), [అమలు](https://skills.sh/microsoft/github-copilot-for-azure/azure-deploy), మరియు [నిర్ధారణ](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics) నైపుణ్యాలు ఉంటాయి:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**నావిగేషన్**
- **మునుపటి పాఠం**: [Microsoft Foundry సమామేళనం](microsoft-foundry-integration.md)
- **తరువాత పాఠం**: [AI మోడల్ అమలు](ai-model-deployment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->