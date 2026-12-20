# Azure Developer CLI प्रयोग गरेर AI एजेन्टहरू

**अध्याय नेभिगेसन:**
- **📚 पाठ्यक्रमको गृहपृष्ठ**: [सुरुआतीहरूका लागि AZD](../../README.md)
- **📖 हालको अध्याय**: अध्याय २ - AI-प्रथम विकास
- **⬅️ अघिल्लो**: [Microsoft Foundry एकीकरण](microsoft-foundry-integration.md)
- **➡️ अर्को**: [AI मोडेल परिनियोजन](ai-model-deployment.md)
- **🚀 उन्नत**: [बहु-एजेन्ट समाधानहरू](../../examples/retail-scenario.md)

---

## परिचय

AI एजेन्टहरू स्वायत्त प्रोग्राम हुन्, जसले आफ्नो वातावरण बुझ्न, निर्णय लिन र निश्चित लक्ष्य हासिल गर्न कार्य गर्न सक्छन्। प्रम्प्टमा प्रतिक्रिया दिने साधारण च्याटबोटभन्दा फरक, एजेन्टहरूले निम्न कार्य गर्न सक्छन्:

- **उपकरणहरू प्रयोग गर्ने** - API हरू कल गर्ने, डाटाबेस खोज्ने, कोड चलाउने
- **योजना बनाउने र तर्क गर्ने** - जटिल कार्यलाई चरणहरूमा विभाजन गर्ने
- **सन्दर्भबाट सिक्ने** - स्मृति कायम राख्ने र व्यवहार अनुकूलन गर्ने
- **सहकार्य गर्ने** - अन्य एजेन्टहरूसँग काम गर्ने (बहु-एजेन्ट प्रणालीहरू)

यो मार्गदर्शिकाले Azure Developer CLI प्रयोग गरेर AI एजेन्टहरूलाई Azure मा कसरी परिनियोजन गर्ने भनेर देखाउँछ (azd).

संवादको सन्दर्भ प्रयोग गर्नु भनेको मोडेललाई तालिम दिनु होइन: स्थायी स्मृति, पहुँच नियन्त्रण र अवधारणको व्यवस्था कार्यान्वयन गर्नुपर्छ/अनुप्रयोगद्वारा कन्फिगर गरिएको।

> **Foundry GA अद्यावधिक (2026-11-09):** सामान्य उपलब्धतामा आएको `microsoft.foundry` 1.0 बन्डल स्थापना गर्नुहोस् `azd >= 1.37.0`सँग। मूल्याङ्कनहरू छुट्टै स्थापना गरिन्छन्; वैकल्पिक पूर्वावलोकन सुविधाहरू र तलको क्लासिक SDK अंशलाई बन्डलको घोषणाले GA मा प्रवर्द्धन गर्दैन। यो मार्गदर्शन [GA घोषणा](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/) र कागजातमा आधारित छ, प्रत्यक्ष Azure परिनियोजनमा होइन।

## सिकाइका लक्ष्यहरू

यो मार्गदर्शिका पूरा गरेपछि तपाईंले:
- AI एजेन्टहरू के हुन् र तिनीहरू च्याटबोटभन्दा कसरी फरक छन् भन्ने बुझ्नुहुनेछ
- AZD प्रयोग गरेर पहिलेबाट बनेका AI एजेन्ट टेम्प्लेटहरू परिनियोजन गर्नुहुनेछ
- अनुकूल एजेन्टहरूका लागि Foundry Agents कन्फिगर गर्नुहुनेछ
- आधारभूत एजेन्ट ढाँचाहरू कार्यान्वयन गर्नुहुनेछ (उपकरण प्रयोग, RAG, बहु-एजेन्ट)
- परिनियोजित एजेन्टहरूको निगरानी र डिबग गर्नुहुनेछ

## सिकाइका उपलब्धिहरू

पूरा गरेपछि तपाईं सक्षम हुनुहुनेछ:
- एकै आदेशबाट AI एजेन्ट अनुप्रयोगहरू Azure मा परिनियोजन गर्न
- एजेन्टका उपकरण र क्षमताहरू कन्फिगर गर्न
- पुनःप्राप्ति-वर्धित उत्पादन कार्यान्वयन गर्न (RAG) एजेन्टहरूसँग
- जटिल कार्यप्रवाहका लागि बहु-एजेन्ट संरचना डिजाइन गर्न
- एजेन्ट परिनियोजनका सामान्य समस्याहरू समाधान गर्न

---

## 🤖 एजेन्टलाई च्याटबोटभन्दा के फरक बनाउँछ?

| विशेषता | च्याटबोट | AI एजेन्ट |
|---------|---------|----------|
| **व्यवहार** | प्रम्प्टमा प्रतिक्रिया दिन्छ | स्वायत्त रूपमा कार्य गर्छ |
| **उपकरणहरू** | पुनःप्राप्ति वा उपकरण प्रयोग गर्न सक्छ | सामान्यतया लक्ष्य-निर्देशित चक्रमा उपकरण प्रयोग गर्छ |
| **स्मृति** | अनुप्रयोगमा निर्भर | स्पष्ट रूपमा कार्यान्वयन गरिएको अवस्थामा मात्र स्थायी स्मृति |
| **योजना** | एकल प्रतिक्रिया | बहु-चरणीय तर्क |
| **सहकार्य** | एकल एकाइ | अन्य एजेन्टहरूसँग काम गर्न सक्छ |

### सरल उपमा

- **च्याटबोट** = सूचना डेस्कमा प्रश्नको जवाफ दिने सहयोगी व्यक्ति
- **AI एजेन्ट** = तपाईंका लागि फोन गर्न, भेटघाट बुक गर्न र कामहरू पूरा गर्न सक्ने व्यक्तिगत सहायक

---

## 🚀 छिटो सुरु गर्नुहोस्: आफ्नो पहिलो एजेन्ट परिनियोजन गर्नुहोस्

एउटा विकल्प छान्नुहोस् **नयाँ खाली कार्य निर्देशिका**. अन्त्यमा रहेको `.` ले त्यहीँ प्रारम्भ गर्छ; स्पष्ट गन्तव्य नदिँदा हालको AZD ले टेम्प्लेटको नाम भएको उपनिर्देशिका बनाउन सक्छ र तपाईंको शेलको हालको निर्देशिका परिवर्तन गर्दैन। छुट्टाछुट्टै टेम्प्लेटहरू/छुट्टाछुट्टै निर्देशिकाका वातावरणमा राख्नुहोस्।

तल दिइएका समय र/लागतका दायराहरू उदाहरणका लागि मात्र हुन्, प्रमाणित मूल्य प्रस्ताव होइनन्। परिनियोजनअघि प्रत्येक नमूनाका हालका पूर्वआवश्यकता, मूल्य, मोडेल कोटा र वैकल्पिक सेवाहरू जाँच्नुहोस्।

### विकल्प १: Foundry Agents टेम्प्लेट (सिफारिस गरिएको)

```bash
# Initialize the AI agents template
azd init --template get-started-with-ai-agents .

# Deploy to Azure
azd up
```

**के परिनियोजन हुन्छ:** नमूनाको हालको पूर्वाधार र छानिएका विकल्पले मोडेल, उपकरण, होस्टिङ र निगरानीका स्रोतहरू निर्धारण गर्छन्। स्रोतहरू उपलब्ध गराउनुअघि यसको README र `infra/` हेर्नुहोस्; प्रत्येक एजेन्ट टेम्प्लेटमा Search वा वेब इन्टरफेस हुन्छ भनेर नमान्नुहोस्।

**समय:** ~१५-२० मिनेट
**लागत:** ~$100-150/महिना (विकास)

### विकल्प २: Prompty सहित Creative Writing Agents

```bash
# Initialize the Prompty-based agent template
azd init --template https://github.com/Azure-Samples/contoso-creative-writer .

# Deploy to Azure
azd up
```

**के परिनियोजन हुन्छ:** FastAPI/Azure OpenAI, Bing Grounding र Azure AI Search प्रयोग गर्ने Prompty बहु-एजेन्ट लेखन नमूना। पुरानो `agent-openai-python-prompty` भण्डारले यहीँ रिडाइरेक्ट गर्छ; यो न्यूनतम Azure Functions मौसम-एजेन्ट टेम्प्लेट होइन। होस्टिङ, मोडेल कोटा र Bing Grounding का पूर्वआवश्यकताका लागि यसको हालको README पालना गर्नुहोस्।

**समय:** ~१०-१५ मिनेट
**लागत:** ~$50-100/महिना (विकास)

### विकल्प ३: RAG च्याट एजेन्ट

```bash
# Initialize RAG chat template
azd init --template azure-search-openai-demo .

# Deploy to Azure
azd up
```

**के परिनियोजन हुन्छ:**
- ✅ Microsoft Foundry Models
- ✅ नमूना डेटासहित Azure AI Search
- ✅ कागजात प्रशोधन पाइपलाइन
- ✅ उद्धरणसहितको च्याट इन्टरफेस

**समय:** ~१५-२५ मिनेट
**लागत:** ~$80-150/महिना (विकास)

### विकल्प ४: GA Foundry बन्डलसहित होस्ट गरिएको एजेन्ट

यसको लागि [होस्ट गरिएको एजेन्टको पूर्ण चरण-दर-चरण मार्गदर्शिका](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) आधारभूत Python Agent Framework Responses API नमूनाका लागि प्रयोग गर्नुहोस्। कोड-परिनियोजनको यो तरिकाका लागि Python 3.13+, हालको uv, Foundry अनुमति र क्षेत्रीय मोडेल कोटा आवश्यक हुन्छ। Azure CLI प्रमाणपत्र प्रयोग गर्दा स्थानीय SDK कलहरूका लागि अलग्गै प्रमाणीकरण गर्नुहोस्।

```bash
azd auth login
azd ext install microsoft.foundry
```

खाली निर्देशिकामा नमूना प्रारम्भ गर्नुहोस्:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

नयाँ वा पहिलेको परियोजना छान्नुहोस्, समीक्षा गर्नुहोस् `azure.yaml`र चलाउनुहोस् `azd provision`। प्रयोग गर्नुहोस् `azd ai agent run` Agent Inspector खोल्न र अर्को टर्मिनलबाट त्यही निर्देशिकामा `azd ai agent invoke --local "Explain how this agent is hosted."`। स्थानीय रूपमा जाँच गरेपछि, प्रयोग गर्नुहोस् `azd deploy` र `azd ai agent invoke "Explain how this agent is hosted."` परिनियोजित प्रतिक्रियाको तुलना गर्न। Foundry ले अपलोड गरिएको स्रोत टाढाबाट निर्माण गर्छ; स्थानीय कन्टेनर निर्माण आवश्यक पर्दैन।

**कहिले प्रयोग गर्ने `azd ai agent init` बनाम `azd init --template`:**

| तरिका | सबैभन्दा उपयुक्त | यसले कसरी काम गर्छ |
|----------|----------|------|
| `azd init --template` | काम गरिरहेको नमूना अनुप्रयोगबाट सुरु गर्ने | कोड र पूर्वाधारसहितको पूर्ण टेम्प्लेट भण्डार क्लोन गर्छ |
| `azd ai agent init --template` | हालको Foundry एजेन्ट परियोजना अपनाउने | प्रयोग गर्छ `azure.yaml` परियोजना कागजात र त्यसका परिभाषाहरू |

> **सुझाव:** विकल्प १-३ ले पूर्ण अनुप्रयोग टेम्प्लेटबाट सुरु गर्छन्; विकल्प ४ ले GA होस्ट गरिएको एजेन्ट कार्यप्रवाह सिकाउँछ। दुवै प्रारम्भ आदेशले पुराना एजेन्ट मेनिफेस्टहरू स्वतः माइग्रेट गर्दैनन्। पहिलेको परियोजनामा एजेन्ट परिभाषा सिधै थप्नका लागि हेर्नुहोस् [प्रारम्भ र माइग्रेसनसम्बन्धी मार्गदर्शन](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init).

स्थापना गर्नुहोस् `azure.ai.evaluations` परीक्षण डाटा छुट्टै उत्पन्न र समीक्षा गर्न/मूल्याङ्कन कन्फिगर गरी चलाउनुहोस् `azd ai eval`। अनुकूलनले मिल्दो मूल्याङ्कन पुनःप्रयोग गर्न सक्छ; उम्मेदवारहरूलाई स्पष्ट रूपमा परिनियोजन गर्नुअघि समीक्षा गर्नुहोस्। पालना गर्नुहोस् [मूल्याङ्कन कार्यप्रवाह](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) र [अनुकूलन माइग्रेसन](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration) पुराना उदाहरणहरू पुनःप्रयोग गर्नुअघि। सफा गर्दा, पुनःप्रयोग गरिएको Foundry परियोजनाका स्रोतहरू बाँकी रहन्छन् `azd down`; नयाँ बनाइएको परियोजनाको स्रोत समूह मेटाइन्छ। हेर्नुहोस् [चरण-दर-चरण मार्गदर्शिकाको सफाइसम्बन्धी निर्देशन](microsoft-foundry-integration.md#7-clean-up-deliberately).

---

## 🏗️ एजेन्ट संरचनाका ढाँचाहरू

### ढाँचा १: उपकरणसहितको एकल एजेन्ट

सबैभन्दा सरल एजेन्ट ढाँचा - धेरै उपकरण प्रयोग गर्न सक्ने एउटा एजेन्ट।

```mermaid
graph TD
    UI[User Interface] --> Agent[AI Agent<br/>gpt-4.1]
    Agent --> Search[Search Tool]
    Agent --> Database[Database Tool]
    Agent --> API[API Tool]
```

**सबैभन्दा उपयुक्त:**
- ग्राहक सहायता बोटहरू
- अनुसन्धान सहायकहरू
- डाटा विश्लेषण एजेन्टहरू

**सम्बन्धित अनुप्रयोग नमूनाले:** `azure-search-openai-demo` RAG देखाउँछ, सामान्य प्रयोजनको मनपरी-उपकरण एजेन्ट चक्र होइन।

### ढाँचा २: RAG एजेन्ट (पुनःप्राप्ति-वर्धित उत्पादन)

प्रतिक्रिया उत्पन्न गर्नुअघि सान्दर्भिक कागजात पुनःप्राप्त गर्ने एजेन्ट।

```mermaid
graph TD
    Query[User Query] --> RAG[RAG Agent]
    RAG --> Vector[Vector Search]
    RAG --> LLM[LLM<br/>gpt-4.1]
    Vector -- Documents --> LLM
    LLM --> Response[Response with Citations]
```

**सबैभन्दा उपयुक्त:**
- उद्यम ज्ञान आधारहरू
- कागजात प्रश्नोत्तर प्रणालीहरू
- अनुपालन र कानुनी अनुसन्धान

**AZD टेम्प्लेट:** `azure-search-openai-demo`

### ढाँचा ३: बहु-एजेन्ट प्रणाली

जटिल कार्यमा सँगै काम गर्ने धेरै विशेषज्ञ एजेन्टहरू।

```mermaid
graph TD
    Orchestrator[Orchestrator Agent] --> Research[Research Agent<br/>gpt-4.1]
    Orchestrator --> Writer[Writer Agent<br/>gpt-4.1-mini]
    Orchestrator --> Reviewer[Reviewer Agent<br/>gpt-4.1]
```

**सबैभन्दा उपयुक्त:**
- जटिल सामग्री सिर्जना
- बहु-चरणीय कार्यप्रवाह
- विभिन्न विशेषज्ञता चाहिने कार्यहरू

**थप जान्नुहोस्:** [बहु-एजेन्ट समन्वयका ढाँचाहरू](../chapter-06-pre-deployment/coordination-patterns.md)

---

## ⚙️ एजेन्टका उपकरणहरू कन्फिगर गर्ने

एजेन्टहरूले उपकरण प्रयोग गर्न सक्दा तिनको क्षमता बढ्छ। सामान्य उपकरणहरू कन्फिगर गर्ने तरिका यहाँ छ:

### Foundry Agents मा उपकरण कन्फिगरेसन

यो **क्लासिक Agent Service SDK अंश** लक्षित गर्छ `azure-ai-projects==1.0.0` र `azure-ai-agents==1.1.0` सहित `azure-identity`। यो नयाँ संस्करणयुक्त एजेन्ट/Responses API होइन, जुन हालका केही Foundry टेम्प्लेटहरूले प्रयोग गर्छन्; न त यो `azure.ai.agents` AZD विस्तार हो (अर्को प्याकेज हो). सेट गर्नुहोस् `PROJECT_ENDPOINT` क्लासिक Foundry परियोजनाको अन्तबिन्दुमा र `MODEL_DEPLOYMENT_NAME` पहिलेबाट समर्थित मोडेल डिप्लोयमेन्टमा; प्रमाणित गर्न प्रयोग गर्नुहोस् `az login` स्थानीय रूपमा र आवश्यक परियोजना अनुमतिहरू दिनुहोस्।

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

फङ्सन स्किमा दर्ता गर्दा सेवामा Python चल्दैन। यो SDK मा, `enable_auto_function_calls` सहित `agents.runs.create_and_process(...)` दर्ता गरिएका कलब्याकहरू तपाईंको क्लाइन्ट प्रक्रियामा चलाउँछ। हेर्नुहोस् [प्रकाशित SDK उदाहरण](https://github.com/Azure/azure-sdk-for-python/blob/azure-ai-agents_1.1.0/sdk/ai/azure-ai-agents/samples/agents_tools/sample_agents_auto_function_call.py). काम सकिएपछि क्लाइन्ट बन्द गर्नुहोस् र प्रदर्शनका लागि बनाइएका एजेन्ट/थ्रेडहरू मेटाउनुहोस्।

### वातावरण कन्फिगरेसन

तलका नामहरू **उदाहरणका लागि दिइएका अनुकूल टेम्प्लेट इनपुटहरू हुन्**, AZD का निर्मित स्विचहरू होइनन्। पहिले प्रत्येक मानलाई `infra/main.parameters.json`, पूर्वाधार र अनुप्रयोग कोडमा जडान गर्नुहोस्। `azd env set` ले मात्र एजेन्टका उपकरण वा निर्देशनहरू परिवर्तन गर्दैन।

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

## 📊 एजेन्टहरूको निगरानी

### Application Insights एकीकरण

यदि छानिएको टेम्प्लेटले Application Insights उपलब्ध गराएर इन्स्ट्रुमेन्टेसन कन्फिगर गर्छ भने:

```bash
# Open monitoring dashboard
azd monitor --overview

# Open the Application Insights logs view (not a streaming log tail)
azd monitor --logs

# View live metrics
azd monitor --live
```

### निगरानी गर्नुपर्ने मुख्य मेट्रिकहरू

| मेट्रिक | विवरण | लक्ष्य |
|--------|-------------|--------|
| प्रतिक्रिया विलम्ब | प्रतिक्रिया उत्पन्न गर्न लाग्ने समय | < ५ सेकेन्ड |
| टोकन प्रयोग | प्रति अनुरोध टोकनहरू | लागत निगरानी गर्नुहोस् |
| उपकरण कल सफलताको दर | सफल उपकरण कार्यान्वयनको % | > 95% |
| त्रुटि दर | असफल एजेन्ट अनुरोधहरू | < 1% |
| प्रयोगकर्ता सन्तुष्टि | प्रतिक्रिया स्कोरहरू | > 4.0/5.0 |

### एजेन्टहरूका लागि अनुकूल लगिङ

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

> **टिप्पणी:** आवश्यक प्याकेज स्थापना गर्नुहोस्: `pip install azure-monitor-opentelemetry`. यसले OpenTelemetry निर्भरताहरू ल्याउँछ; import namespace भनेको `opentelemetry`.

---

## 💰 लागतसम्बन्धी विचारहरू

### ढाँचाअनुसार अनुमानित मासिक लागत

यी योजना बनाउनका उदाहरणात्मक दायरा हुन्, मूल्य प्रस्ताव वा खर्चको सीमा होइनन्। क्षेत्र, मोडेल टोकन, Search/कम्प्युट SKU, उपकरण सत्र, भण्डारण र ट्राफिकले यीभन्दा बढी खर्च गराउन सक्छन्। परिनियोजनअघि नमूनाको लागत मार्गदर्शन र Azure मूल्य जाँच्नुहोस् `azd up`.

| ढाँचा | विकास वातावरण | उत्पादन |
|---------|-----------------|------------|
| एकल एजेन्ट | $50-100 | $200-500 |
| RAG एजेन्ट | $80-150 | $300-800 |
| बहु-एजेन्ट (२-३ एजेन्ट) | $150-300 | $500-1,500 |
| उद्यम बहु-एजेन्ट | $300-500 | $1,500-5,000+ |

### लागत अनुकूलनका सुझावहरू

1. **सामान्य कार्यका लागि gpt-4.1-mini प्रयोग गर्नुहोस्** (तपाईंको टेम्प्लेटले यो इनपुट प्रयोग गर्छ भने मात्र)
   ```bash
   azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
   ```

2. **सुरक्षित, दोहोरिने प्रश्नहरूको लागि सीमित क्यासिङ कार्यान्वयन गर्नुहोस्.** टेन्यान्ट समावेश गर्नुहोस्/क्यास कुञ्जीमा प्रयोगकर्ता प्रमाणीकरण, मोडेल डिप्लोयमेन्ट, निर्देशन र पुनःप्राप्ति संस्करण समावेश गर्नुहोस्; म्याद समाप्ति समय राख्नुहोस्। प्रक्रिया-व्यापी, प्रश्नमा मात्र आधारित क्यासमार्फत निजी संवादका प्रतिक्रियाहरू साझा नगर्नुहोस्। SDK एजेन्ट वस्तुमा सामान्य प्रयोजनको `agent.run()` विधि हुँदैन।

3. **प्रति रन टोकन सीमा तोक्नुहोस्**
   ```python
   # Set max_completion_tokens when running the agent, not during creation
   run = project_client.agents.runs.create_and_process(
       thread_id=thread.id,
       agent_id=agent.id,
       max_completion_tokens=1000  # Budget across the run; may finish as incomplete
   )
   ```

4. **प्रयोगमा नभएको बेला योग्य Container Apps लाई शून्यमा स्केल गर्नुहोस्**
   ```bash
   # Custom-template input: must map to template.scale.minReplicas
   azd env set MIN_REPLICAS "0"
   ```
   पूर्वाधार परिवर्तन लागू गर्न प्रयोग गर्नुहोस् `azd provision` वा `azd up`। शून्यमा स्केल गर्न उपयुक्त ट्रिगर चाहिन्छ र यसले Search, भण्डारण वा मोडेल/उपकरणका शुल्क रोक्दैन।

---

## 🔧 एजेन्टका समस्या समाधान

### सामान्य समस्या र समाधानहरू

<details>
<summary><strong>❌ एजेन्टले उपकरण कलको जवाफ दिँदैन</strong></summary>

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

**सामान्य कारणहरू:**
- उपकरण फङ्सन हस्ताक्षर नमिल्नु
- आवश्यक अनुमति नहुनु
- API अन्तबिन्दु पहुँचयोग्य नहुनु
</details>

<details>
<summary><strong>❌ एजेन्टका प्रतिक्रियामा धेरै विलम्ब</strong></summary>

```bash
# Check Application Insights for bottlenecks
azd monitor --live

# Consider using a faster model
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd up
```

**अनुकूलनका सुझावहरू:**
- स्ट्रिमिङ प्रतिक्रियाहरू प्रयोग गर्नुहोस्
- प्रतिक्रिया क्यासिङ कार्यान्वयन गर्नुहोस्
- सन्दर्भ सञ्झ्यालको आकार घटाउनुहोस्
</details>

<details>
<summary><strong>❌ एजेन्टले गलत वा भ्रमपूर्ण जानकारी दिनु</strong></summary>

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
निर्देशन र पुनःप्राप्तिले जोखिम घटाउँछन्; तर कुनैले पनि तथ्यपरक जवाफको ग्यारेन्टी गर्दैन। ज्ञात जवाफसँग तुलना गरी आधारयुक्त र दायराबाहिरका प्रश्नहरूको मूल्याङ्कन गर्नुहोस्।
</details>

<details>
<summary><strong>❌ टोकन सीमा नाघेको त्रुटि</strong></summary>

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
यो सहायकले भूमिका/उपकरण स्किमा, प्रणाली निर्देशन, छवि टोकन र प्रोटोकलको अतिरिक्त भार समेट्दैन। तिनका साथै पूरा हुने प्रतिक्रियाका लागि ठाउँ राख्नुहोस्; उपकरण-कल/नतिजाका जोडीहरू छुट्याउने वा आवश्यक प्रणाली निर्देशन हटाउने नगर्नुहोस्। स्थापना गर्नुहोस् `tiktoken` छुट्टै। यो सामान्य प्रयोजनको सन्दर्भ-सञ्झ्याल प्रमाणीकरणकर्ता होइन।
</details>

---

## 🎓 प्रयोगात्मक अभ्यासहरू

### अभ्यास १: आधारभूत एजेन्ट परिनियोजन गर्नुहोस् (२० मिनेट)

**लक्ष्य:** AZD प्रयोग गरेर आफ्नो पहिलो AI एजेन्ट परिनियोजन गर्नुहोस्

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

**सफलताका मापदण्ड:**
- [ ] एजेन्टले प्रश्नहरूको जवाफ दिन्छ
- [ ] मार्फत निगरानी ड्यासबोर्डमा पहुँच गर्न सक्छ `azd monitor`
- [ ] स्रोतहरू सफलतापूर्वक सफा गरिएका छन्

### अभ्यास २: कस्टम टुल थप्नुहोस् (३० मिनेट)

**लक्ष्य:** कस्टम टुलसहित एजेन्टलाई विस्तार गर्नुहोस्

**सुरुआती बिन्दु:** यहाँबाट क्लासिक SDK क्लाइन्ट प्रयोग गर्नुहोस् [टुल कन्फिगरेसन](#tool-configuration-in-foundry-agents), फरक SDK पुस्ताको कुनै मनपरी टेम्प्लेट होइन।

1. यो नियतात्मक फिक्स्चर यहाँ थप्नुहोस् `agent_config.py`:
   ```python
   def get_weather(location: str) -> str:
       """Return demonstration weather, not live conditions.

       :param location: City name.
       :return: A clearly labelled fixture.
       """
       print(f"TOOL_CALLED: {location}")
       return f"Demo weather in {location}: Sunny, 72°F (fixture, not live)"
   ```
२. खोज टुल दर्ता र सिर्जना गर्ने ब्लकलाई यसले प्रतिस्थापन गर्नुहोस्:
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
३. स्थानीय रूपमा चलाउनुहोस् (यसले अवस्थित Azure प्रोजेक्टलाई कल गर्छ र मोडेल प्रयोग शुल्क लाग्छ):
   ```bash
   python agent_config.py
   # Expected: TOOL_CALLED: Seattle, then a completed answer labelled demo data.
   ```

**सफलताका मापदण्ड:**
- [ ] एजेन्टले मौसमसम्बन्धी प्रश्नहरू पहिचान गर्छ
- [ ] टुल सही रूपमा आह्वान गरिन्छ
- [ ] प्रतिक्रियामा मौसमसम्बन्धी जानकारी समावेश हुन्छ

### अभ्यास ३: RAG एजेन्ट निर्माण गर्नुहोस् (४५ मिनेट)

**लक्ष्य:** तपाईंका कागजातहरूबाट प्रश्नहरूको जवाफ दिने एजेन्ट सिर्जना गर्नुहोस्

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

**सफलताका मापदण्ड:**
- [ ] एजेन्टले अपलोड गरिएका कागजातहरूबाट जवाफ दिन्छ
- [ ] प्रतिक्रियाहरूमा उद्धरणहरू समावेश हुन्छन्
- [ ] दायराबाहिरका परीक्षण प्रश्नहरूको जवाफ अप्रमाणित दाबी नगरी दिइन्छ (भविष्यका प्रत्येक प्रश्नका लागि यो सुनिश्चित हुँदैन)

यदि `USE_CLOUD_INGESTION=true`, नमुनाको क्लाउड इन्जेसन/अपलोड कार्यप्रवाह प्रयोग गर्नुहोस्; स्थानीय र्‍यापरले जानाजानी इन्जेसन छोड्छ। परीक्षणपछि, चलाउनुहोस् `azd down` RAG वातावरणमा र मेटाउनुपर्ने स्रोतहरूको समीक्षा गर्नुहोस्।

---

## 📚 अबका चरणहरू

अब तपाईंले AI एजेन्टहरू बुझ्नुभएको छ, यी उन्नत विषयहरू अन्वेषण गर्नुहोस्:

| विषय | विवरण | लिङ्क |
|-------|-------------|------|
| **बहु-एजेन्ट प्रणालीहरू** | एकअर्कासँग सहकार्य गर्ने धेरै एजेन्ट भएका प्रणालीहरू निर्माण गर्नुहोस् | [खुद्रा व्यापारको बहु-एजेन्ट उदाहरण](../../examples/retail-scenario.md) |
| **समन्वयका ढाँचाहरू** | अर्केस्ट्रेसन र सञ्चारका ढाँचाहरू सिक्नुहोस् | [समन्वयका ढाँचाहरू](../chapter-06-pre-deployment/coordination-patterns.md) |
| **उत्पादन वातावरणमा परिनियोजन** | उद्यमस्तरका लागि तयार एजेन्ट परिनियोजन | [उत्पादन वातावरणका AI अभ्यासहरू](../chapter-08-production/production-ai-practices.md) |
| **एजेन्ट मूल्याङ्कन** | एजेन्टको कार्यसम्पादन परीक्षण र मूल्याङ्कन गर्नुहोस् | [AI समस्या निवारण](../chapter-07-troubleshooting/ai-troubleshooting.md) |
| **AI कार्यशाला प्रयोगशाला** | व्यावहारिक अभ्यास: आफ्नो AI समाधानलाई AZD का लागि तयार बनाउनुहोस् | [AI कार्यशाला प्रयोगशाला](ai-workshop-lab.md) |

---

## 📖 थप स्रोतहरू

### आधिकारिक कागजातहरू
- [Microsoft Foundry Agent Service](https://learn.microsoft.com/azure/ai-services/agents/)
- [Microsoft Foundry Agent Service को द्रुत सुरुआत](https://learn.microsoft.com/azure/ai-services/agents/quickstart)
- [Semantic Kernel Agent Framework](https://learn.microsoft.com/semantic-kernel/)

### एजेन्टहरूका लागि AZD टेम्प्लेटहरू
- [AI एजेन्टहरूसँग सुरु गर्नुहोस्](https://github.com/Azure-Samples/get-started-with-ai-agents)
- [Prompty सहितका सिर्जनात्मक लेखन एजेन्टहरू](https://github.com/Azure-Samples/contoso-creative-writer)
- [Azure Search OpenAI डेमो](https://github.com/Azure-Samples/azure-search-openai-demo)

### समुदायका स्रोतहरू
- [Awesome AZD - एजेन्ट टेम्प्लेटहरू](https://azure.github.io/awesome-azd/?tags=ai-agents)
- [Azure AI Discord](https://discord.gg/microsoft-azure)
- [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG)

### तपाईंको सम्पादकका लागि एजेन्ट सीपहरू
- [**Microsoft Azure Agent Skills**](https://skills.sh/microsoft/github-copilot-for-azure) - GitHub Copilot, Cursor वा समर्थित कुनै पनि एजेन्टमा Azure विकासका लागि पुनःप्रयोग गर्न मिल्ने AI एजेन्ट सीपहरू स्थापना गर्नुहोस्। यसमा निम्नका लागि सीपहरू समावेश छन् [Azure AI](https://skills.sh/microsoft/github-copilot-for-azure/azure-ai), [Microsoft Foundry](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry), [परिनियोजन](https://skills.sh/microsoft/github-copilot-for-azure/azure-deploy), र [निदान](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics):
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**नेभिगेसन**
- **अघिल्लो पाठ**: [Microsoft Foundry एकीकरण](microsoft-foundry-integration.md)
- **अर्को पाठ**: [AI मोडेल परिनियोजन](ai-model-deployment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->