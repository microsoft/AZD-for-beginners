# Azure Developer CLI सह AI एजंट्स

**प्रकरण नेव्हिगेशन:**
- **📚 अभ्यासक्रमाचे मुख्यपृष्ठ**: [नवशिक्यांसाठी AZD](../../README.md)
- **📖 सध्याचे प्रकरण**: प्रकरण 2 - AI-केंद्रित विकास
- **⬅️ मागील**: [Microsoft Foundry एकत्रीकरण](microsoft-foundry-integration.md)
- **➡️ पुढील**: [AI मॉडेल उपयोजन](ai-model-deployment.md)
- **🚀 प्रगत**: [बहु-एजंट उपाय](../../examples/retail-scenario.md)

---

## परिचय

AI एजंट हे स्वायत्त प्रोग्राम असतात. ते त्यांच्या सभोवतालचे वातावरण जाणू शकतात, निर्णय घेऊ शकतात आणि विशिष्ट उद्दिष्टे साध्य करण्यासाठी कृती करू शकतात. प्रॉम्प्टना प्रतिसाद देणाऱ्या साध्या चॅटबॉट्सपेक्षा वेगळे, एजंट पुढील गोष्टी करू शकतात:

- **साधने वापरणे** - API कॉल करणे, डेटाबेसमध्ये शोध घेणे, कोड चालवणे
- **नियोजन आणि तर्क करणे** - गुंतागुंतीची कामे टप्प्यांमध्ये विभागणे
- **संदर्भातून शिकणे** - स्मृती टिकवून ठेवणे आणि वर्तनाशी जुळवून घेणे
- **सहकार्य करणे** - इतर एजंट्ससोबत काम करणे (बहु-एजंट प्रणाली)

Azure Developer CLI वापरून Azure वर AI एजंट कसे उपयोजित करायचे हे या मार्गदर्शकात दाखवले आहे (azd).

संभाषणाचा संदर्भ वापरणे म्हणजे मॉडेलचे प्रशिक्षण नव्हे: कायमस्वरूपी स्मृती, प्रवेश नियंत्रण आणि माहिती किती काळ ठेवायची हे/अॅप्लिकेशनने कॉन्फिगर केले पाहिजे.

> **Foundry GA अद्यतन (2026-11-09):** सर्वसाधारण उपलब्धतेतील `microsoft.foundry` 1.0 बंडल इंस्टॉल करा; त्यात `azd >= 1.37.0`समाविष्ट आहे. मूल्यमापन स्वतंत्रपणे इंस्टॉल केले जातात; पर्यायी पूर्वावलोकन वैशिष्ट्ये आणि खालील क्लासिक SDK भागाला बंडलच्या घोषणेमुळे GA दर्जा मिळत नाही. हे मार्गदर्शन [GA घोषणेवर](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/) आणि दस्तऐवजीकरणावर आधारित आहे, प्रत्यक्ष Azure उपयोजनावर नाही.

## अध्ययनाची उद्दिष्टे

हे मार्गदर्शक पूर्ण केल्यावर, तुम्ही पुढील गोष्टी करू शकाल:
- AI एजंट म्हणजे काय आणि ते चॅटबॉट्सपेक्षा कसे वेगळे आहेत हे समजून घेणे
- AZD वापरून पूर्वनिर्मित AI एजंट टेम्पलेट्स उपयोजित करणे
- सानुकूल एजंट्ससाठी Foundry Agents कॉन्फिगर करणे
- मूलभूत एजंट नमुने अंमलात आणणे (साधनांचा वापर, RAG, बहु-एजंट)
- उपयोजित एजंट्सचे निरीक्षण करणे आणि डीबग करणे

## अध्ययनाचे निष्कर्ष

पूर्ण केल्यावर, तुम्ही पुढील गोष्टी करू शकाल:
- एकाच आदेशाने Azure वर AI एजंट अॅप्लिकेशन्स उपयोजित करणे
- एजंटची साधने आणि क्षमता कॉन्फिगर करणे
- पुनर्प्राप्ती-वर्धित निर्मिती अंमलात आणणे (RAG) एजंट्ससह
- गुंतागुंतीच्या कार्यप्रवाहांसाठी बहु-एजंट आर्किटेक्चरची रचना करणे
- एजंट उपयोजनातील सामान्य समस्यांचे निवारण करणे

---

## 🤖 एजंट चॅटबॉटपेक्षा कसा वेगळा आहे?

| वैशिष्ट्य | चॅटबॉट | AI एजंट |
|---------|---------|----------|
| **वर्तन** | प्रॉम्प्टना प्रतिसाद देतो | स्वायत्तपणे कृती करतो |
| **साधने** | पुनर्प्राप्ती किंवा साधने वापरू शकतो | सामान्यतः उद्दिष्ट-केंद्रित चक्रात साधने वापरतो |
| **स्मृती** | अॅप्लिकेशनवर अवलंबून | स्पष्टपणे अंमलात आणल्यासच कायमस्वरूपी स्मृती |
| **नियोजन** | एकच प्रतिसाद | बहु-टप्प्यांचे तर्क |
| **सहकार्य** | एकच घटक | इतर एजंट्ससोबत काम करू शकतो |

### साधे उदाहरण

- **चॅटबॉट** = माहिती कक्षावर प्रश्नांची उत्तरे देणारी मदतशील व्यक्ती
- **AI एजंट** = तुमच्यासाठी फोन करू शकणारा, भेटी ठरवू शकणारा आणि कामे पूर्ण करू शकणारा वैयक्तिक सहाय्यक

---

## 🚀 झटपट सुरुवात: तुमचा पहिला एजंट उपयोजित करा

यामधील एक पर्याय निवडा **नवीन रिक्त कार्यरत निर्देशिकेत**. शेवटचा `.` तेथे प्रारंभ करतो; स्पष्ट गंतव्य न दिल्यास, सध्याचा AZD टेम्पलेटच्या नावाची उपनिर्देशिका तयार करू शकतो आणि तुमच्या शेलची निर्देशिका बदलत नाही. वेगवेगळे टेम्पलेट्स/आणि वातावरणे स्वतंत्र निर्देशिकांमध्ये ठेवा.

खालील वेळेचा/आणि खर्चाचा अंदाज केवळ उदाहरणार्थ आहे; तो पडताळलेला दर नाही. उपयोजनापूर्वी प्रत्येक नमुन्याच्या सध्याच्या पूर्वअटी, किंमत, मॉडेल कोटा आणि पर्यायी सेवांची तपासणी करा.

### पर्याय 1: Foundry Agents टेम्पलेट (शिफारस केलेले)

```bash
# Initialize the AI agents template
azd init --template get-started-with-ai-agents .

# Deploy to Azure
azd up
```

**काय उपयोजित केले जाते:** नमुन्याची सध्याची पायाभूत सुविधा आणि निवडलेले पर्याय मॉडेल, साधने, होस्टिंग आणि निरीक्षणाची संसाधने ठरवतात. तरतूद करण्यापूर्वी त्याचे README आणि `infra/` तपासा; प्रत्येक एजंट टेम्पलेटमध्ये Search किंवा वेब इंटरफेस असेल असे गृहीत धरू नका.

**वेळ:** ~15-20 मिनिटे
**खर्च:** ~$100-150/महिना (विकास)

### पर्याय 2: Prompty सह सर्जनशील लेखन एजंट्स

```bash
# Initialize the Prompty-based agent template
azd init --template https://github.com/Azure-Samples/contoso-creative-writer .

# Deploy to Azure
azd up
```

**काय उपयोजित केले जाते:** एक FastAPI/Azure OpenAI, Bing Grounding आणि Azure AI Search वापरणारा Prompty बहु-एजंट लेखन नमुना. पूर्वीचे `agent-openai-python-prompty` रेपॉझिटरी येथे पुनर्निर्देशित होते; हा किमान Azure Functions हवामान-एजंट टेम्पलेट नाही. होस्टिंग, मॉडेल कोटा आणि Bing Grounding पूर्वअटींसाठी त्याच्या सध्याच्या README चे अनुसरण करा.

**वेळ:** ~10-15 मिनिटे
**खर्च:** ~$50-100/महिना (विकास)

### पर्याय 3: RAG चॅट एजंट

```bash
# Initialize RAG chat template
azd init --template azure-search-openai-demo .

# Deploy to Azure
azd up
```

**काय उपयोजित केले जाते:**
- ✅ Microsoft Foundry Models
- ✅ नमुना डेटासह Azure AI Search
- ✅ दस्तऐवज प्रक्रिया पाइपलाइन
- ✅ संदर्भांसह चॅट इंटरफेस

**वेळ:** ~15-25 मिनिटे
**खर्च:** ~$80-150/महिना (विकास)

### पर्याय 4: GA Foundry बंडलसह होस्ट केलेला एजंट

मूलभूत Python Agent Framework Responses API नमुन्यासाठी [होस्ट केलेल्या एजंटचे संपूर्ण मार्गदर्शन](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) वापरा. या कोड-उपयोजन मार्गासाठी Python 3.13+, सध्याचे uv, Foundry परवानग्या आणि प्रदेशानुसार मॉडेल कोटा आवश्यक आहेत. Azure CLI क्रेडेन्शियल्स वापरताना स्थानिक SDK कॉल्ससाठी स्वतंत्रपणे प्रमाणीकरण करा.

```bash
azd auth login
azd ext install microsoft.foundry
```

रिक्त निर्देशिकेत नमुना सुरू करा:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

नवीन किंवा विद्यमान प्रकल्प निवडा, `azure.yaml`चे पुनरावलोकन करा आणि चालवा `azd provision`वापरा `azd ai agent run` Agent Inspector उघडण्यासाठी आणि त्याच निर्देशिकेतील दुसऱ्या टर्मिनलमधून `azd ai agent invoke --local "Explain how this agent is hosted."`वापरा. स्थानिक पडताळणीनंतर, उपयोजित प्रतिसादाची तुलना करण्यासाठी `azd deploy` आणि `azd ai agent invoke "Explain how this agent is hosted."` वापरा. Foundry अपलोड केलेला स्रोत दूरस्थपणे बिल्ड करते; स्थानिक कंटेनर बिल्डची गरज नाही.

**कधी वापरावे `azd ai agent init` आणि `azd init --template`:**

| पद्धत | यासाठी सर्वोत्तम | हे कसे कार्य करते |
|----------|----------|------|
| `azd init --template` | कार्यान्वित नमुना अॅपपासून सुरुवात करते | कोड + पायाभूत सुविधांसह संपूर्ण टेम्पलेट रेपो क्लोन करते |
| `azd ai agent init --template` | सध्याचा Foundry एजंट प्रकल्प स्वीकारते | एक `azure.yaml` प्रकल्प दस्तऐवज आणि त्यातील व्याख्या वापरते |

> **टीप:** पर्याय 1-3 संपूर्ण अॅप्लिकेशन टेम्पलेट्सपासून सुरू होतात; पर्याय 4 GA होस्टेड-एजंट कार्यप्रवाह शिकवतो. कोणताही प्रारंभ आदेश जुने एजंट मॅनिफेस्ट आपोआप स्थलांतरित करत नाही. विद्यमान प्रकल्पात थेट एजंट व्याख्या जोडण्यासाठी, पहा [प्रारंभ आणि स्थलांतर मार्गदर्शन](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init).

इंस्टॉल करा `azure.ai.evaluations` चाचणी डेटा तयार करून त्याचे पुनरावलोकन करण्यासाठी स्वतंत्रपणे/मूल्यमापन कॉन्फिगर करा आणि ते वापरून चालवा `azd ai eval`. ऑप्टिमायझेशनमध्ये सुसंगत मूल्यमापन पुन्हा वापरता येते; उमेदवार स्पष्टपणे उपयोजित करण्यापूर्वी त्यांचे पुनरावलोकन करा. अनुसरण करा [मूल्यमापन कार्यप्रवाह](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) आणि [ऑप्टिमायझेशन स्थलांतर](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration) जुनी उदाहरणे पुन्हा वापरण्यापूर्वी. साफसफाईसाठी, पुन्हा वापरलेल्या Foundry प्रकल्पाची संसाधने `azd down`नंतरही कायम राहतात; नव्याने तयार केलेल्या प्रकल्पाचा संसाधन गट हटवला जातो. पहा [मार्गदर्शकातील साफसफाईविषयक सूचना](microsoft-foundry-integration.md#7-clean-up-deliberately).

---

## 🏗️ एजंट आर्किटेक्चरचे नमुने

### नमुना 1: साधनांसह एकच एजंट

सर्वात सोपा एजंट नमुना - अनेक साधने वापरू शकणारा एक एजंट.

```mermaid
graph TD
    UI[User Interface] --> Agent[AI Agent<br/>gpt-4.1]
    Agent --> Search[Search Tool]
    Agent --> Database[Database Tool]
    Agent --> API[API Tool]
```

**यासाठी सर्वोत्तम:**
- ग्राहक सहाय्य बॉट्स
- संशोधन सहाय्यक
- डेटा विश्लेषण एजंट्स

**संबंधित अॅप्लिकेशन नमुना:** `azure-search-openai-demo` RAG दाखवतो; सर्वसाधारण, मनमानी साधनांचा एजंट लूप नव्हे.

### नमुना 2: RAG एजंट (पुनर्प्राप्ती-वर्धित निर्मिती)

प्रतिसाद तयार करण्यापूर्वी संबंधित दस्तऐवज मिळवणारा एजंट.

```mermaid
graph TD
    Query[User Query] --> RAG[RAG Agent]
    RAG --> Vector[Vector Search]
    RAG --> LLM[LLM<br/>gpt-4.1]
    Vector -- Documents --> LLM
    LLM --> Response[Response with Citations]
```

**यासाठी सर्वोत्तम:**
- एंटरप्राइझ ज्ञानसंग्रह
- दस्तऐवज प्रश्नोत्तर प्रणाली
- अनुपालन आणि कायदेशीर संशोधन

**AZD टेम्पलेट:** `azure-search-openai-demo`

### नमुना 3: बहु-एजंट प्रणाली

गुंतागुंतीच्या कामांवर एकत्र काम करणारे अनेक विशेषीकृत एजंट्स.

```mermaid
graph TD
    Orchestrator[Orchestrator Agent] --> Research[Research Agent<br/>gpt-4.1]
    Orchestrator --> Writer[Writer Agent<br/>gpt-4.1-mini]
    Orchestrator --> Reviewer[Reviewer Agent<br/>gpt-4.1]
```

**यासाठी सर्वोत्तम:**
- गुंतागुंतीची सामग्री निर्मिती
- बहु-टप्प्यांचे कार्यप्रवाह
- वेगवेगळ्या कौशल्यांची गरज असलेली कामे

**अधिक जाणून घ्या:** [बहु-एजंट समन्वयाचे नमुने](../chapter-06-pre-deployment/coordination-patterns.md)

---

## ⚙️ एजंटची साधने कॉन्फिगर करणे

साधने वापरता आल्यावर एजंट अधिक सामर्थ्यवान होतात. सामान्य साधने कशी कॉन्फिगर करायची ते येथे पाहा:

### Foundry Agents मध्ये साधन कॉन्फिगरेशन

हा **क्लासिक Agent Service SDK भाग** यासाठी आहे `azure-ai-projects==1.0.0` आणि `azure-ai-agents==1.1.0` सह `azure-identity`. हा नवीन आवृत्तीबद्ध-एजंट/Responses API नाही, जो सध्याच्या काही Foundry टेम्पलेट्समध्ये वापरला जातो; तसेच हा `azure.ai.agents` AZD एक्स्टेंशनही नाही (हे वेगळे पॅकेज आहे). सेट करा `PROJECT_ENDPOINT` क्लासिक Foundry प्रकल्पाच्या एंडपॉइंटवर आणि `MODEL_DEPLOYMENT_NAME` आधीपासून अस्तित्वात असलेल्या समर्थित मॉडेल उपयोजनावर; स्थानिक पातळीवर प्रमाणीकरण करा `az login` आणि आवश्यक प्रकल्प परवानग्या द्या.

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

फंक्शन स्कीमा नोंदवल्याने सेवा Python चालवत नाही. या SDK मध्ये, `enable_auto_function_calls` आणि `agents.runs.create_and_process(...)` नोंदवलेले कॉलबॅक तुमच्या क्लायंट प्रक्रियेत चालवते. पहा [प्रकाशित SDK उदाहरण](https://github.com/Azure/azure-sdk-for-python/blob/azure-ai-agents_1.1.0/sdk/ai/azure-ai-agents/samples/agents_tools/sample_agents_auto_function_call.py). काम झाल्यावर क्लायंट बंद करा आणि प्रात्यक्षिक एजंट/आणि थ्रेड्स हटवा.

### पर्यावरण कॉन्फिगरेशन

खालील नावे **उदाहरणार्थ सानुकूल टेम्पलेट इनपुट्स आहेत**, अंतर्निर्मित AZD स्विचेस नाहीत. प्रत्येक मूल्य प्रथम जोडून वापरा `infra/main.parameters.json`पायाभूत सुविधा आणि अॅप्लिकेशन कोडमध्ये. `azd env set` एकट्याने एजंटची साधने किंवा सूचना बदलत नाही.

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

## 📊 एजंट्सचे निरीक्षण

### Application Insights एकत्रीकरण

तुमचे निवडलेले टेम्पलेट Application Insights तरतूद करत असेल आणि इन्स्ट्रुमेंटेशन कॉन्फिगर करत असेल, तर:

```bash
# Open monitoring dashboard
azd monitor --overview

# Open the Application Insights logs view (not a streaming log tail)
azd monitor --logs

# View live metrics
azd monitor --live
```

### निरीक्षण करण्यासाठी मुख्य मेट्रिक्स

| मेट्रिक | वर्णन | लक्ष्य |
|--------|-------------|--------|
| प्रतिसाद विलंब | प्रतिसाद तयार करण्यासाठी लागणारा वेळ | < 5 सेकंद |
| टोकन वापर | प्रति विनंती टोकन्स | खर्चासाठी निरीक्षण करा |
| साधन कॉल यशस्वितेचा दर | यशस्वी साधन अंमलबजावणीची % | > 95% |
| त्रुटी दर | अयशस्वी एजंट विनंत्या | < 1% |
| वापरकर्ता समाधान | अभिप्राय गुण | > 4.0/5.0 |

### एजंट्ससाठी सानुकूल लॉगिंग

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

> **टीप:** आवश्यक पॅकेज इंस्टॉल करा: `pip install azure-monitor-opentelemetry`. हे OpenTelemetry अवलंबित्वे जोडते; इम्पोर्ट नेमस्पेसमुळे `opentelemetry`.

---

## नावाचे पॅकेज इंस्टॉल करणे आवश्यक ठरत नाही.

### 💰 खर्चविषयक विचार

नमुन्यानुसार अंदाजित मासिक खर्च/हे केवळ नियोजनासाठीचे उदाहरणार्थ अंदाज आहेत; दरपत्रक किंवा खर्चमर्यादा नाहीत. प्रदेश, मॉडेल टोकन्स, Search `azd up`.

| कम्प्यूट SKU, साधन सत्रे, स्टोरेज आणि ट्रॅफिकमुळे खर्च यापेक्षा जास्त होऊ शकतो. उपयोजनापूर्वी नमुन्याचे खर्च मार्गदर्शन आणि Azure किंमत तपासा. | नमुना | विकास वातावरण |
|---------|-----------------|------------|
| उत्पादन | $50-100 | $200-500 |
| एकल एजंट | $80-150 | $300-800 |
| RAG एजंट (बहु-एजंट) | $150-300 | $500-1,500 |
| 2-3 एजंट्स | $300-500 | $1,500-5,000+ |

### एंटरप्राइझ बहु-एजंट

1. **खर्च कमी करण्याच्या टिपा** (सोप्या कामांसाठी gpt-4.1-mini वापरा)
   ```bash
   azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
   ```

2. **फक्त तुमचे टेम्पलेट हे इनपुट वापरत असल्यास.** सुरक्षित, वारंवार होणाऱ्या क्वेरींसाठी मर्यादित कॅशिंग लागू करा/कॅश कीमध्ये टेनंट `agent.run()` वापरकर्ता अधिकृतता, मॉडेल उपयोजन, सूचना आणि पुनर्प्राप्ती आवृत्ती समाविष्ट करा; कालमर्यादा सेट करा. केवळ क्वेरीवर आधारित, संपूर्ण प्रक्रियेसाठी असलेल्या कॅशमधून खाजगी संभाषण प्रतिसाद सामायिक करू नका. SDK एजंट ऑब्जेक्टमध्ये सर्वसाधारण

3. **पद्धत नाही.**
   ```python
   # Set max_completion_tokens when running the agent, not during creation
   run = project_client.agents.runs.create_and_process(
       thread_id=thread.id,
       agent_id=agent.id,
       max_completion_tokens=1000  # Budget across the run; may finish as incomplete
   )
   ```

4. **प्रत्येक रनसाठी टोकन मर्यादा सेट करा**
   ```bash
   # Custom-template input: must map to template.scale.minReplicas
   azd env set MIN_REPLICAS "0"
   ```
   वापरात नसताना पात्र Container Apps शून्यावर स्केल करा `azd provision` पायाभूत सुविधांमधील बदल लागू करण्यासाठी `azd up`किंवा/वापरा. शून्यावर स्केल करण्यासाठी योग्य ट्रिगर आवश्यक आहे; त्यामुळे Search, स्टोरेज किंवा मॉडेल

---

## साधनांचे शुल्क थांबत नाही.

### 🔧 एजंट समस्यांचे निवारण

<details>
<summary><strong>सामान्य समस्या आणि उपाय</strong></summary>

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

**❌ एजंट साधन कॉल्सना प्रतिसाद देत नाही:**
- सामान्य कारणे
- साधन फंक्शन स्वाक्षरी जुळत नाही
- आवश्यक परवानग्या उपलब्ध नाहीत
</details>

<details>
<summary><strong>API एंडपॉइंट उपलब्ध नाही</strong></summary>

```bash
# Check Application Insights for bottlenecks
azd monitor --live

# Consider using a faster model
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd up
```

**❌ एजंट प्रतिसादांमध्ये विलंब जास्त:**
- ऑप्टिमायझेशन टिपा
- स्ट्रीमिंग प्रतिसाद वापरा
- प्रतिसाद कॅशिंग लागू करा
</details>

<details>
<summary><strong>संदर्भ विंडोचा आकार कमी करा</strong></summary>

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
❌ एजंट चुकीची किंवा काल्पनिक माहिती देतो
</details>

<details>
<summary><strong>सूचना आणि पुनर्प्राप्ती जोखीम कमी करतात; मात्र त्यांपैकी कोणतीही तथ्याधारित उत्तरांची हमी देत नाही. ज्ञात उत्तरांशी जुळवून, संदर्भाधारित आणि व्याप्तीबाहेरील प्रश्नांचे मूल्यमापन करा.</strong></summary>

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
❌ टोकन मर्यादा ओलांडल्याच्या त्रुटी/या हेल्परमध्ये भूमिका/साधन स्कीमा, सिस्टम सूचना, प्रतिमा टोकन्स आणि प्रोटोकॉल ओव्हरहेड समाविष्ट नाहीत. त्यांच्यासाठी आणि प्रतिसादासाठी जागा राखून ठेवा; साधन-कॉल `tiktoken` आणि निकालाच्या जोड्या विभागू नका किंवा आवश्यक सिस्टम सूचना टाकून देऊ नका. स्वतंत्रपणे इंस्टॉल करा
</details>

---

## . ही सर्वसाधारण संदर्भ-विंडो तपासणी सुविधा नाही.

### 🎓 प्रत्यक्ष सराव (सराव 1: मूलभूत एजंट उपयोजित करा)

**20 मिनिटे:** उद्दिष्ट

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

**यशाचे निकष:**
- [ ] एजंट प्रश्नांना उत्तरे देतो
- [ ] याद्वारे मॉनिटरिंग डॅशबोर्डवर प्रवेश करू शकतो `azd monitor`
- [ ] संसाधने यशस्वीरीत्या साफ केली

### व्यायाम २: कस्टम टूल जोडा (३० मिनिटे)

**उद्दिष्ट:** कस्टम टूल वापरण्यासाठी एजंटचा विस्तार करा

**प्रारंभिक स्थिती:** येथील क्लासिक SDK क्लायंट वापरा [टूल कॉन्फिगरेशन](#tool-configuration-in-foundry-agents), वेगळ्या SDK आवृत्तीचे कोणतेही मनमानी टेम्पलेट नव्हे.

1. हा निर्धारक फिक्स्चर येथे जोडा `agent_config.py`:
   ```python
   def get_weather(location: str) -> str:
       """Return demonstration weather, not live conditions.

       :param location: City name.
       :return: A clearly labelled fixture.
       """
       print(f"TOOL_CALLED: {location}")
       return f"Demo weather in {location}: Sunny, 72°F (fixture, not live)"
   ```
२. शोध-टूलची नोंदणी आणि निर्मितीचा ब्लॉक याने बदला:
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
३. स्थानिक पातळीवर चालवा (यामुळे विद्यमान Azure प्रोजेक्ट कॉल होतो आणि मॉडेलचे शुल्क आकारले जाते):
   ```bash
   python agent_config.py
   # Expected: TOOL_CALLED: Seattle, then a completed answer labelled demo data.
   ```

**यशाचे निकष::**
- [ ] एजंट हवामानाशी संबंधित प्रश्न ओळखतो
- [ ] टूल योग्यरीत्या कॉल होते
- [ ] प्रतिसादात हवामानाची माहिती असते

### व्यायाम ३: RAG एजंट तयार करा (४५ मिनिटे)

**उद्दिष्ट:** तुमच्या दस्तऐवजांमधील प्रश्नांची उत्तरे देणारा एजंट तयार करा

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

**यशाचे निकष::**
- [ ] एजंट अपलोड केलेल्या दस्तऐवजांवरून उत्तरे देतो
- [ ] प्रतिसादांमध्ये संदर्भ दिलेले असतात
- [ ] व्याप्तीबाहेरील चाचणी प्रश्नांना आधारहीन दावे न करता हाताळले जाते (प्रत्येक भावी प्रश्नासाठी ही हमी नाही)

जर `USE_CLOUD_INGESTION=true`, नमुन्याची क्लाउड अंतर्ग्रहण/अपलोड कार्यप्रवाह वापरा; स्थानिक रॅपर जाणूनबुजून अंतर्ग्रहण टाळतो. चाचणी केल्यानंतर, चालवा `azd down` RAG वातावरणात आणि हटवल्या जाणाऱ्या संसाधनांचे पुनरावलोकन करा.

---

## 📚 पुढील पायऱ्या

आता तुम्हाला AI एजंट समजले आहेत, त्यामुळे या प्रगत विषयांचा अभ्यास करा:

| विषय | वर्णन | दुवा |
|-------|-------------|------|
| **बहु-एजंट प्रणाली** | एकत्र काम करणाऱ्या अनेक एजंटसह प्रणाली तयार करा | [रिटेल बहु-एजंट उदाहरण](../../examples/retail-scenario.md) |
| **समन्वयाचे नमुने** | ऑर्केस्ट्रेशन आणि संवादाचे नमुने जाणून घ्या | [समन्वयाचे नमुने](../chapter-06-pre-deployment/coordination-patterns.md) |
| **उत्पादन तैनाती** | एंटरप्राइझसाठी सज्ज एजंट तैनाती | [उत्पादनासाठी AI पद्धती](../chapter-08-production/production-ai-practices.md) |
| **एजंटचे मूल्यमापन** | एजंटच्या कामगिरीची चाचणी आणि मूल्यमापन करा | [AI समस्यानिवारण](../chapter-07-troubleshooting/ai-troubleshooting.md) |
| **AI कार्यशाळा प्रयोगशाळा** | प्रत्यक्ष सराव: तुमचे AI सोल्यूशन AZD-सज्ज करा | [AI कार्यशाळा प्रयोगशाळा](ai-workshop-lab.md) |

---

## 📖 अतिरिक्त संसाधने

### अधिकृत दस्तऐवजीकरण
- [Microsoft Foundry Agent Service](https://learn.microsoft.com/azure/ai-services/agents/)
- [Microsoft Foundry Agent Service ची प्रारंभिक मार्गदर्शिका](https://learn.microsoft.com/azure/ai-services/agents/quickstart)
- [Semantic Kernel Agent Framework](https://learn.microsoft.com/semantic-kernel/)

### एजंटसाठी AZD टेम्पलेट्स
- [AI एजंटसह सुरुवात करा](https://github.com/Azure-Samples/get-started-with-ai-agents)
- [Prompty सह सर्जनशील लेखन एजंट](https://github.com/Azure-Samples/contoso-creative-writer)
- [Azure Search OpenAI डेमो](https://github.com/Azure-Samples/azure-search-openai-demo)

### समुदाय संसाधने
- [Awesome AZD - एजंट टेम्पलेट्स](https://azure.github.io/awesome-azd/?tags=ai-agents)
- [Azure AI Discord](https://discord.gg/microsoft-azure)
- [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG)

### तुमच्या एडिटरसाठी एजंट कौशल्ये
- [**Microsoft Azure Agent Skills**](https://skills.sh/microsoft/github-copilot-for-azure) - GitHub Copilot, Cursor किंवा कोणत्याही समर्थित एजंटमध्ये Azure विकासासाठी पुन्हा वापरता येणारी AI एजंट कौशल्ये स्थापित करा. यामध्ये यांसाठीची कौशल्ये समाविष्ट आहेत [Azure AI](https://skills.sh/microsoft/github-copilot-for-azure/azure-ai), [Microsoft Foundry](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry), [तैनाती](https://skills.sh/microsoft/github-copilot-for-azure/azure-deploy), आणि [निदान](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics):
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**नेव्हिगेशन**
- **मागील धडा**: [Microsoft Foundry एकत्रीकरण](microsoft-foundry-integration.md)
- **पुढील धडा**: [AI मॉडेल तैनाती](ai-model-deployment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->