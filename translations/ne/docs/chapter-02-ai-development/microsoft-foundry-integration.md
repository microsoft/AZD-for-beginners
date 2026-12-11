# Microsoft Foundry र AZD एकीकरण

**अध्याय नेभिगेसन:**
- **📚 पाठ्यक्रमको मुख्य पृष्ठ**: [शुरुआतीहरूका लागि AZD](../../README.md)
- **📖 हालको अध्याय**: अध्याय २ - AI-प्रथम विकास
- **⬅️ अघिल्लो अध्याय**: [अध्याय १: तपाईंको पहिलो परियोजना](../chapter-01-foundation/first-project.md)
- **➡️ अर्को**: [AI एजेन्टहरू](agents.md)
- **🚀 अर्को अध्याय**: [अध्याय ३: कन्फिगरेसन](../chapter-03-configuration/configuration.md)

## अवलोकन

यो मार्गदर्शिकाले Azure Developer CLI सँग Microsoft Foundry सेवाहरू कसरी एकीकृत गर्ने भन्ने देखाउँछ (AZD) मार्फत AI अनुप्रयोगहरूलाई सरल तरिकाले डिप्लोय गर्न। Microsoft Foundry ले AI अनुप्रयोगहरू निर्माण, डिप्लोय र व्यवस्थापन गर्ने व्यापक प्लेटफर्म प्रदान गर्छ भने AZD ले पूर्वाधार र डिप्लोयमेन्ट प्रक्रिया सरल बनाउँछ।

## Microsoft Foundry के हो?

Microsoft Foundry AI विकासका लागि Microsoft को एकीकृत प्लेटफर्म हो, जसमा यी समावेश छन्:

- **मोडेल क्याटलग**: अत्याधुनिक AI मोडेलहरूमा पहुँच
- **Prompt Flow**: AI कार्यप्रवाहका लागि दृश्य डिजाइनर
- **Microsoft Foundry पोर्टल**: AI अनुप्रयोगहरूका लागि एकीकृत विकास वातावरण
- **डिप्लोयमेन्ट विकल्पहरू**: होस्टिङ र स्केलिङका विभिन्न विकल्पहरू
- **सुरक्षा र संरक्षण**: जिम्मेवार AI का अन्तर्निर्मित सुविधाहरू

## AZD + Microsoft Foundry: सँगै अझ प्रभावकारी

| सुविधा | Microsoft Foundry | AZD एकीकरणको फाइदा |
|---------|-----------------|------------------------|
| **मोडेल डिप्लोयमेन्ट** | पोर्टलमार्फत म्यानुअल डिप्लोयमेन्ट | स्वचालित, दोहोर्याउन मिल्ने डिप्लोयमेन्टहरू |
| **पूर्वाधार** | परियोजना र स्रोत कन्फिगरेसन | यहाँबाट सुरु गर्नुहोस् `azure.yaml`; आवश्यक पर्दा Bicep वा Terraform मा रूपान्तरण गर्नुहोस् |
| **वातावरण व्यवस्थापन** | एकल वातावरणमा केन्द्रित | बहु-वातावरण (विकास/स्टेजिङ/उत्पादन) |
| **CI/CD एकीकरण** | डिप्लोयमेन्ट र मूल्याङ्कन सेवाहरू | GitHub Actions वा Azure DevOps मा कन्फिगरेसन पुनः प्रयोग गर्नुहोस् |
| **लागत व्यवस्थापन** | आधारभूत अनुगमन | वातावरणअनुसार लागत अनुकूलन |

## पूर्वापेक्षाहरू

- उपयुक्त अनुमतिहरूसहितको Azure सदस्यता
- GA Foundry कार्यप्रवाहका लागि Azure Developer CLI 1.37.0 वा त्यसपछिको संस्करण
- Microsoft Foundry Models सेवाहरूमा पहुँच
- Microsoft Foundry को आधारभूत परिचय

> **Foundry GA अद्यावधिक (2026-11-09):** यो `microsoft.foundry` एक्स्टेन्सन बन्डलले 1.0 संस्करण र सामान्य उपलब्धता प्राप्त गर्‍यो [नोभेम्बर ५, २०२६](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). तलको चरणबद्ध मार्गदर्शन उक्त घोषणाअनुसार र लिङ्क गरिएको Microsoft Learn द्रुत सुरुआतमा आधारित छ। यो कागजातको समीक्षा हो, प्रत्यक्ष डिप्लोयमेन्ट प्रमाणीकरण होइन। वैकल्पिक पूर्वावलोकन सुविधाहरू र छुट्टै जारी गरिएका एक्स्टेन्सनहरूको आफ्नै रिलीज स्थिति कायम रहन्छ।

**सिकाइका उपलब्धिहरू:** GA बन्डल स्थापना गर्नुहोस्, एजेन्टको समीक्षा गर्नुहोस् `azure.yaml`, स्थानीय र डिप्लोय गरिएको प्रतिक्रियाहरू तुलना गर्नुहोस्, र मूल्याङ्कन, CI/CD तथा सफाइका सीमाहरू व्याख्या गर्नुहोस्। एजेन्ट डिप्लोयमेन्टका चरणबद्ध निर्देशनका लागि [होस्ट गरिएको एजेन्टको चरणबद्ध मार्गदर्शन](#hosted-agent-walkthrough-ga)मा जानुहोस्। तलका स्रोतका अंशहरूले अन्य एकीकरण ढाँचाहरू समेट्छन्।

## मुख्य एकीकरण ढाँचाहरू

**उदाहरणहरूको दायरा:** तलको Bicep मा पूर्ण रूपमा डिप्लोय गर्न मिल्ने टेम्प्लेट नभई उदाहरणका लागि स्रोतका अंशहरू छन्। समावेशी टेम्प्लेटले नामहरू, `location`, सन्दर्भित स्रोतहरू, पहिचानहरू, आउटपुटहरू र अनुप्रयोग होस्टिङ परिभाषित गर्नुपर्छ। चलाउन मिल्ने सुरुआतका लागि लिङ्क गरिएको नमुना प्रयोग गर्नुहोस्। Bash उदाहरणहरूका लागि छुट्टै Azure CLI प्रमाणीकरण आवश्यक हुन्छ `azd auth login`.

### ढाँचा १: Microsoft Foundry Models एकीकरण

**प्रयोगको अवस्था**: Microsoft Foundry मा Azure OpenAI मोडेलहरू प्रयोग गरी च्याट अनुप्रयोगहरू डिप्लोय गर्नुहोस्

```yaml
# azure.yaml
name: ai-chat-app
services:
  api:
    project: ./api
    host: containerapp
    env:
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
```

**पूर्वाधार (main.bicep):**
```bicep
// Microsoft Foundry Models Account
resource openAIAccount 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: openAIAccountName
  location: location
  kind: 'OpenAI'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: openAIAccountName
    disableLocalAuth: true
  }
}

// Deploy GPT model
resource gptDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAIAccount
  name: 'gpt-4.1-mini'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 30 // 30,000 TPM for this text-model deployment type
  }
}
```

कल गर्ने पक्षसँग संलग्न गरिएको व्यवस्थापित पहिचान र `Cognitive Services OpenAI User` खाता-स्तरको पहुँच आवश्यक हुन्छ; कुञ्जीहरू निष्क्रिय गर्दा पहुँच प्राप्त हुँदैन। डिप्लोय गर्नुअघि क्षेत्र/मोडेल/SKU उपलब्धता र कोटा जाँच गर्नुहोस्।

### ढाँचा २: AI Search + RAG एकीकरण

**प्रयोगको अवस्था**: पुनःप्राप्ति-संवर्धित उत्पादन (RAG) अनुप्रयोगहरू डिप्लोय गर्नुहोस्

```bicep
// Azure AI Search
resource searchService 'Microsoft.Search/searchServices@2023-11-01' = {
  name: searchServiceName
  location: location
  sku: {
    name: 'basic'
  }
  properties: {
    replicaCount: 1
    partitionCount: 1
    hostingMode: 'default'
  }
}

```

यस एकीकरणका लागि कुनै `Microsoft.Search/searchServices/dataConnections` ARM स्रोत छैन। समर्थित Search डेटा-प्लेन API हरूमार्फत Search इन्डेक्स, डेटा स्रोत, इन्डेक्सर/स्किलसेट वा भेक्टराइजर कन्फिगर गर्नुहोस्। यदि Search ले एम्बेडिङ मोडेल बोलाउँछ भने, त्यसको व्यवस्थापित पहिचान सक्षम पार्नुहोस्, सम्बन्धित मोडेल भूमिका प्रदान गर्नुहोस् र यसको एम्बेडिङ स्किल/भेक्टराइजर कन्फिगर गर्नुहोस्। हेर्नुहोस् [एकीकृत भेक्टराइजेसन](https://learn.microsoft.com/azure/search/vector-search-integrated-vectorization).

### ढाँचा ३: Document Intelligence एकीकरण

**प्रयोगको अवस्था**: कागजात प्रशोधन र विश्लेषण कार्यप्रवाहहरू

```bicep
// Document Intelligence service
resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: documentIntelligenceName
  location: location
  kind: 'FormRecognizer'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: documentIntelligenceName
  }
}

// Storage for document processing
resource storageAccount 'Microsoft.Storage/storageAccounts@2023-01-01' = {
  name: storageAccountName
  location: location
  sku: {
    name: 'Standard_LRS'
  }
  kind: 'StorageV2'
  properties: {
    accessTier: 'Hot'
    allowBlobPublicAccess: false
  }
}
```

## 🔧 कन्फिगरेसन ढाँचाहरू

### वातावरणीय चरहरूको सेटअप

दस्तावेजीकृत AZD सेटिङहरू जस्तै `AZURE_LOCATION`बाहेक, यी **अनुकूल टेम्प्लेटका इनपुट नामहरू हुन्**. टेम्प्लेटले/तिनीहरूलाई प्यारामिटर र होस्ट-वातावरण म्यापिङमार्फत उपभोग नगरेसम्म तिनको कुनै प्रभाव हुँदैन। `azure-search-openai-demo`का लागि, यसको वास्तविक नामहरू जस्तै `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` र `AZURE_SEARCH_SERVICE_SKU` प्रयोग गर्नुहोस्। मोडेल क्षमता खाता SKU होइन।

**उत्पादन कन्फिगरेसन:**
```bash
# Core AI services
azd env set AZURE_OPENAI_ENDPOINT "https://your-openai.openai.azure.com/"
azd env set AZURE_SEARCH_ENDPOINT "https://your-search.search.windows.net"
azd env set AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT "https://your-formrec.cognitiveservices.azure.com/"

# Model configurations
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd env set AZURE_OPENAI_EMBEDDING_MODEL "text-embedding-3-large"

# Performance settings
azd env set AZURE_OPENAI_CAPACITY 30
azd env set AZURE_SEARCH_SKU "standard"
```

**विकास कन्फिगरेसन:**
```bash
# Cost-optimized settings for development
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set AZURE_DOCUMENT_INTELLIGENCE_SKU "F0"  # Free tier
```

### Key Vault मार्फत सुरक्षित कन्फिगरेसन

स्थानीय कुञ्जी प्रमाणीकरण निष्क्रिय गरेर Entra ID प्रयोग गर्नु राम्रो हुन्छ। तलको विकल्प केवल **पुरानो कुञ्जी-प्रमाणीकरण विकल्प** हो, जुन कुञ्जी प्रमाणीकरण सक्षम गरिएको खाता, यसको होस्टमा संलग्न अनुप्रयोग पहिचान र काम गर्ने Key Vault पहुँच आवश्यक पर्ने अनुप्रयोगहरूका लागि हो/नेटवर्किङ। कुञ्जी प्राप्तिलाई `disableLocalAuth: true` सँग जोडेर कुञ्जी-आधारित कलहरू चल्नेछन् भन्ने अपेक्षा नगर्नुहोस्।

```bicep
// Key Vault for secrets
resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: keyVaultName
  location: location
  properties: {
    tenantId: tenant().tenantId
    enableRbacAuthorization: false // This fragment deliberately uses access policies
    sku: {
      family: 'A'
      name: 'standard'
    }
    accessPolicies: [
      {
        tenantId: tenant().tenantId
        objectId: webAppIdentity.properties.principalId
        permissions: {
          secrets: ['get']
        }
      }
    ]
  }
}

// Store OpenAI key securely
resource openAIKeySecret 'Microsoft.KeyVault/vaults/secrets@2023-02-01' = {
  parent: keyVault
  name: 'openai-api-key'
  properties: {
    value: openAIAccount.listKeys().key1
  }
}
```

## डिप्लोयमेन्ट कार्यप्रवाहहरू

### Foundry का लागि AZD एक्स्टेन्सनहरू

GA कार्यप्रवाहका लागि, मुख्य एक्स्टेन्सनहरू एक-एक गरी जोड्नुको सट्टा `microsoft.foundry` बन्डल स्थापना गर्नुहोस्:

```bash
# Check the core CLI, then sign in and install the GA bundle
azd version
azd auth login
azd ext install microsoft.foundry

# Verify installation and update the bundle when needed
azd ext list --installed
azd ext upgrade microsoft.foundry
```

बन्डलले agents, connections, inspector, projects, routines, skills र toolboxes स्थापना गर्छ। यसले कुनै `microsoft.foundry` कमाण्ड समूह थप्दैन। आवश्यक पर्दा evaluations, datasets, fine-tuning र custom models छुट्टै स्थापना गरिन्छन्। हेर्नुहोस् [एक्स्टेन्सन प्याकेजिङ सन्दर्भ](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions).

### होस्ट गरिएको एजेन्टको चरणबद्ध मार्गदर्शन (GA)

एउटा **होस्ट गरिएको एजेन्ट** ले Foundry-व्यवस्थापित कम्प्युटमा तपाईंको एजेन्ट कोड चलाउँछ। यस अभ्यासमा माथिल्ला स्रोतको आधारभूत Python Agent Framework Responses API नमुना प्रयोग हुन्छ, अन्य पाठहरूमा भएका classic Agent Service SDK का अंशहरू होइन।

#### १. तयारी र प्रारम्भिक सेटअप

यस पाठ्यक्रमको चेकआउट डाइरेक्टरीबाहिरको खाली डाइरेक्टरी प्रयोग गर्नुहोस्। Python 3.13 वा पछिल्लो संस्करण र हालको [uv संस्करण](https://docs.astral.sh/uv/getting-started/installation/)स्थापना गर्नुहोस्। स्वतन्त्र रूपमा स्थापना गरिएको uv ले `uv self update`प्रयोग गर्न सक्छ। जाँच गर्नुहोस् [होस्ट गरिएको एजेन्टका अनुमतिहरू](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions), स्रोतहरू सिर्जना गर्नुअघि आफ्नो सदस्यता र क्षेत्रमा मोडेल उपलब्धता र कोटा जाँच गर्नुहोस्। Azure स्रोतहरू र स्थानीय मोडेल कलहरूको शुल्क लाग्छ।

माथिका `azd auth login` र बन्डल स्थापना पूरा गर्नुहोस्। स्थानीय नमुना कोडले `DefaultAzureCredential`प्रयोग गर्छ; Azure CLI प्रमाणहरू प्रयोग गर्दै हुनुहुन्छ भने `az login` मार्फत AZD प्रयोग गरिएको त्यही खाता र टेनेन्टमा साइन इन गर्नुहोस्। AZD मा साइन इन हुँदैमा Azure CLI मा साइन इन भएको हुँदैन।

Bash वा PowerShell मा यो एकल-पङ्क्तिको कमाण्ड चलाउनुहोस्:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

नयाँ वा विद्यमान Foundry परियोजना तथा लक्षित सदस्यता र क्षेत्र छान्नुहोस्। मोडेल डिप्लोयमेन्ट पुनः प्रयोग गर्न, प्रारम्भिक सेटअप कमाण्डमा `--model-deployment <existing-deployment-name>` थप्नुहोस् **र चलाउनुहोस्**, र विद्यमान परियोजना छान्नुहोस्। बाँकी कमाण्डहरूका लागि उत्पन्न भएको `azure.yaml` भएको डाइरेक्टरीमै रहनुहोस्।

#### २. डिप्लोयमेन्ट परिभाषाको समीक्षा

खोल्नुहोस् `azure.yaml` र [माथिल्लो स्रोतको नमुना](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml):

| भित्र यी सेटिङहरू खोज्नुहोस् | सेटिङ |
|---------|---------------|
| `host: azure.ai.project` र `deployments` | लक्षित Foundry परियोजना र मोडेलको नाम, संस्करण, डिप्लोयमेन्ट SKU तथा क्षमता |
| `host: azure.ai.agent` र `project` | होस्ट गरिएको एजेन्ट र यसको स्रोत भएको डाइरेक्टरी |
| `codeConfiguration` | Python रनटाइम र प्रवेश बिन्दु; समीक्षा गरिएको नमुनाले `python_3_13` र `main.py` |
| `uses` | Foundry परियोजना सेवामा निर्भरता |
| `container.resources` | CPU र मेमोरी विनियोजन, कोड टाढाबाट बिल्ड गरिए पनि |
| `env` | मोडेल डिप्लोयमेन्ट म्यापिङ र `PYTHONNOUSERSITE: "1"` प्रयोगकर्ता-साइट प्याकेज लोडिङ निष्क्रिय गर्न |
| `infra.provider` | `microsoft.foundry`, जसले आवश्यक पूर्वाधार सिर्जना गर्छ |

समीक्षा गरिएको `azure.yaml` र एजेन्ट कोड सँगै कमिट गर्नुहोस्। सुरु गर्न हातैले लेखिएको पूर्वाधार आवश्यक छैन; सम्पादन गर्न मिल्ने प्राविजनिङ फाइलहरू चाहिँदा, [पूर्वाधार बाहिर निकाल्ने प्रक्रिया](https://learn.microsoft.com/azure/foundry/agents/concepts/cli-infrastructure) अनुसार Bicep वा Terraform प्रयोग गर्नुहोस् र `azd provision`प्रयोग जारी राख्नुहोस्। प्रमाणहरू वा `.azure/` वातावरणको अवस्था कमिट नगर्नुहोस्।

#### ३. स्रोतहरू तयार पार्नुहोस् र स्थानीय रूपमा परीक्षण गर्नुहोस्

```bash
azd provision
azd ai agent run
```

स्रोत तयार पार्दा हराइरहेका मोडेल डिप्लोयमेन्टहरू सिर्जना हुन सक्छन् **पुनः प्रयोग गरिएको परियोजनामै भए पनि**. मोडेल प्रम्प्टहरूको समीक्षा गर्नुहोस् र Global Standard वा Data Zone Standard जस्ता उपलब्ध अनलाइन डिप्लोयमेन्ट प्रकार छान्नुहोस्; कोटा र क्षेत्रीय समर्थन फरक हुन सक्छ।

स्थानीय रूपमा चलाउँदा निर्भरताहरू तयार हुन्छन् र **Agent Inspector**, खुल्छ, जहाँ तपाईं अनुरोधहरू, प्रतिक्रियाहरू र टुल/वा मोडेल गतिविधि जाँच गर्न सक्नुहुन्छ। यसलाई चलिरहन दिनुहोस् र सोही परियोजना डाइरेक्टरीमा दोस्रो टर्मिनल खोल्नुहोस्:

```bash
azd ai agent invoke --local "Explain one benefit of keeping agent deployment settings with application code."
```

**जाँचबिन्दु:** सान्दर्भिक प्रतिक्रिया आएको र त्यससँग सम्बन्धित स्थानीय गतिविधि जाँच्न सकिएको सुनिश्चित गर्नुहोस्। स्थानीय रूपमा चलाउँदा पनि तपाईंको Azure मोडेल डिप्लोयमेन्टलाई कल गरिन्छ; यो अफलाइन वा निःशुल्क परीक्षण होइन। कृत्रिम प्रम्प्टहरू प्रयोग गर्नुहोस् र Inspector को आउटपुटमा गोप्य वा संवेदनशील डेटा नदेखाउनुहोस्।

#### ४. डिप्लोय गर्नुहोस् र तुलना गर्नुहोस्

काम सकिएपछि Ctrl+C थिचेर स्थानीय रूपमा चलिरहेको प्रक्रिया रोक्नुहोस्। टाढाबाट चलाउनुअघि परियोजनाको [Application Insights जडान र ट्रेस पढ्ने पहुँच](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources#connect-application-insights-for-agent-tracing).

```bash
azd deploy
azd ai agent invoke "Explain one benefit of keeping agent deployment settings with application code."
```

कोड डिप्लोयमेन्ट मोडमा AZD ले स्रोत कोड टाढाको Foundry बिल्डका लागि अपलोड गर्छ; यो मार्गका लागि स्थानीय कन्टेनर बिल्ड आवश्यक पर्दैन। डिप्लोयमेन्ट आउटपुटले प्लेग्राउन्ड र एन्डपोइन्टका लिङ्कहरू दिन्छ। डिप्लोय गरिएको एजेन्टबाट आएको प्रतिक्रिया र यसको क्लाउड ट्रेस जाँच गर्नुहोस्; स्थानीय Inspector का घटनाले मात्र क्लाउड ट्रेसिङ काम गर्छ भन्ने प्रमाणित गर्दैन।

पछिल्ला परिवर्तनहरूका लागि, समर्थित होस्ट गरिएको एजेन्ट कन्फिगरेसनको समीक्षा गर्न `azd deploy --preview`प्रयोग गर्नुहोस्। लगहरू स्ट्रिम गर्न `azd ai agent monitor --follow`वा सेटअप र पहुँचसम्बन्धी समस्या पत्ता लगाउन `azd ai agent doctor`प्रयोग गर्नुहोस्। डिप्लोयमेन्टको पूर्वावलोकन पूर्ण पूर्वाधार वा सुरक्षा समीक्षा होइन।

#### ५. दोहोर्याउन मिल्ने गुणस्तर जाँच थप्नुहोस्

छुट्टै जारी गरिएको evaluations एक्स्टेन्सन स्थापना गर्नुहोस्, त्यसपछि मस्यौदा परीक्षण सामग्री तयार पार्नुहोस्:

```bash
azd ext install azure.ai.evaluations
azd ai eval generate
```

एजेन्टको अपेक्षित व्यवहार वर्णन गर्नुहोस् र **Dataset and evaluator**, छानेर **Turn**. Үнэлгээ тохируулахын өмнө үүсгэिएका परीक्षण केस र ग्रेडिङ मापदण्डको समीक्षा तथा सम्पादन गर्नुहोस्; त्यसमा समर्थन नगरिएको प्रश्नको केस पनि समावेश गर्नुहोस्:

```bash
azd ai eval init --name quality
```

समीक्षा गरिएको डेटासेट र मापदण्ड छान्नुहोस् र जज मोडेल डिप्लोयमेन्ट पुष्टि गर्नुहोस्। जाँच गर्नुहोस् `evals/azure.eval.yaml` र यसको मूल्याङ्कन-सेवा सन्दर्भ `azure.yaml`भित्र, त्यसपछि सामग्री दर्ता गरेर कार्यान्वयन गर्नुहोस्:

```bash
azd up
azd ai eval run start --eval quality
```

स्कोर र असफल वा त्रुटि भएका केसहरू जाँच गर्नुहोस्; मूल्याङ्कन पूरा हुँदैमा गुणस्तर स्वतः उत्तीर्ण हुँदैन। सामग्री सिर्जना र स्कोरिङमा पनि मोडेल शुल्क लाग्छ। टोलीका सदस्यहरूले परिवर्तनहरू तुलना गर्न सकून् भनेर गोप्य नभएका कन्फिगरेसन, डेटासेट र मापदण्ड कमिट गर्नुहोस्। `azd ai agent optimize` ले उपयुक्त मूल्याङ्कनलाई आधाररेखाका रूपमा पुनः प्रयोग गर्न सक्छ, तर कुनैलाई स्पष्ट रूपमा डिप्लोय गर्नुअघि विकल्पहरूको समीक्षा गर्नुहोस्। हेर्नुहोस् [गुणस्तर गेटहरू र माइग्रेसन](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) पुराना परियोजना र CI का लागि।

#### ६. CI मा कार्यप्रवाह पुनः प्रयोग गर्नुहोस्/CD

सफल `azd up`पछि `azd pipeline config` चलाउनुहोस् र तयार गरिएको GitHub Actions वा Azure DevOps कार्यप्रवाहको समीक्षा गर्नुहोस्। रनरमा `microsoft.foundry` स्थापना गर्नुहोस्; मूल्याङ्कन चलाउँदै हुनुहुन्छ भने `azure.ai.evaluations` पनि स्थापना गर्नुहोस्। उत्पन्न गरिएको चेकआउट, साइन-इन र वातावरणसम्बन्धी सेटिङहरू कायम राख्नुहोस्; स्थापना मात्रै गर्दा पाइपलाइन प्रमाणीकरण हुँदैन।

हरेक चरणका लागि छुट्टै AZD वातावरण प्रयोग गर्नुहोस्, पाइपलाइन पहिचानलाई आवश्यक स्रोत र Foundry अनुमतिहरू दिनुहोस्, र प्रमाणहरू पाइपलाइनका गोप्य मानहरूमा राख्नुहोस् वा फेडरेटेड पहिचान प्रयोग गर्नुहोस्। मूल्याङ्कन सामग्री कमिट गर्नुहोस् र पहिचानले सन्दर्भित डेटासेटहरू तथा/मूल्याङ्कनकर्ताहरूमा पहुँच गर्न सक्छ भन्ने सुनिश्चित गर्नुहोस्। हेर्नुहोस् [पाठ्यक्रमको पाइपलाइन उदाहरण](../chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration) र [Foundry CI/CD मार्गदर्शिका](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli).

#### ७. सोचविचार गरेर सफाइ गर्नुहोस्

यदि यो **यस वातावरणले सिर्जना गरेको नयाँ परियोजना हो भने**, द्वारा सूचीबद्ध स्रोतहरूको समीक्षा गर्नुहोस् `azd down` पुष्टि गर्नुअघि: यसले स्रोत समूह र त्यसका सबै सामग्री मेटाउँछ।

यदि यो **पुनः प्रयोग गरिएको परियोजना हो भने**, `azd down` यसले परियोजना, होस्ट गरिएको एजेन्ट र अन्य स्रोतहरू यथावत् राख्छ। नचाहिएका र आफ्नो स्वामित्वका स्रोतहरू मात्र हटाउन [द्रुत सुरुआतको सफाइसम्बन्धी निर्देशन](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources)पालना गर्नुहोस्; एउटा अभ्यासको सफाइ गर्न साझा स्रोत समूह नमेट्नुहोस्।

**कार्य सम्पन्नताको जाँच:** स्थानीय र क्लाउड व्यवहार कुन सेटिङहरूले नियन्त्रण गर्छन् भन्ने व्याख्या गर्नुहोस्, स्थानीय र डिप्लोय गरिएका प्रतिक्रियाहरू देखाउनुहोस्, मूल्याङ्कन नतिजाको समीक्षा गर्नुहोस् र सफाइपछि कुन स्रोतहरू बाँकी रहन्छन् भन्ने पहिचान गर्नुहोस्।

### वैकल्पिक: Microsoft Foundry Skill प्रयोग गरी आधार संरचना बनाउनुहोस्

आफ्नो कोडिङ एजेन्ट होस्टका लागि [Microsoft Foundry Skill](https://learn.microsoft.com/azure/foundry/how-to/develop/use-microsoft-foundry-skill) स्थापना गर्नुहोस्, त्यसपछि अर्को खाली फोल्डर खोल्नुहोस्। यसलाई कोड डिप्लोयमेन्ट मोडमा आधारभूत Python Agent Framework Responses API नमुना तयार गर्न, उत्पन्न भएको `azure.yaml`को व्याख्या गर्न र सदस्यता, क्षेत्र, परियोजना तथा मोडेल डिप्लोयमेन्ट प्रस्ताव गर्न भन्नुहोस्। Azure स्रोतहरू सिर्जना गर्नु **अघि स्वीकृति माग्न लगाउनुहोस्**, स्थानीय परीक्षणको अनुरोध गर्नुहोस् र डिप्लोयमेन्टअघि रोकिन भन्नुहोस्। यसको आउटपुटको समीक्षा गर्नुहोस् र तयार भएपछि मात्र माथिका डिप्लोयमेन्ट चरणहरू अगाडि बढाउनुहोस्।

विद्यमान परियोजनाहरूका लागि, `--template`/`-t` ले हटाउन लागिएको `--manifest`/`-m` लेखनशैलीलाई प्रतिस्थापन गर्छ; फ्ल्याग परिवर्तन गर्दा पुराना manifests वा नेस्टेड agent कन्फिगरेसन माइग्रेट हुँदैनन्। [AI CLI सन्दर्भ](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init) हेर्नुहोस्।

### एउटै कमान्डबाट डिप्लोय गर्ने

```bash
# Deploy everything with one command
azd up

# Or deploy incrementally
azd provision  # Infrastructure only
azd deploy     # Application only

# For long-running AI app deployments in azd 1.23.11+
azd deploy --timeout 1800
```

### वातावरणअनुसारका डिप्लोयमेन्टहरू

```bash
# Development environment
azd env new development
azd env set AZURE_LOCATION eastus
azd env set ENVIRONMENT_TYPE dev
azd up

# Production environment
azd env new production
azd env set AZURE_LOCATION westus2
azd env set ENVIRONMENT_TYPE prod
azd env set AZURE_OPENAI_CAPACITY 100
azd up
```

## अनुगमन र अवलोकनयोग्यता

### Application Insights एकीकरण

```bicep
// Application Insights for AI application monitoring
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
  }
}

// Custom metrics for AI operations
```

यसले Insights स्रोत तयार गर्छ, टेलिमेट्री इन्स्ट्रुमेन्टेसन होइन। तपाईंको एपले आउटबाउन्ड मोडेल-कलब्याक spans उत्सर्जन गर्न थालेपछि, Application Insights Logs मा यो उदाहरणात्मक क्वेरी चलाउनुहोस् (फिल्टरलाई तपाईंका वास्तविक span नामअनुसार परिमार्जन गर्नुहोस्):

```kusto
dependencies
| where target contains "openai"
| summarize RequestCount = count(), AvgDuration = avg(duration),
    SuccessRate = countif(success == true) * 100.0 / count()
  by bin(timestamp, 5m)
```

### लागत अनुगमन

```bicep
// Supply the first day of the current UTC month, e.g. 2026-11-01T00:00:00Z.
param budgetStartDate string

// Budget alert for AI services
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-services-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 500
    category: 'Cost'
    notifications: {
      notification1: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'admin@company.com'
        ]
      }
    }
  }
}
```

वास्तविक प्राप्तकर्ता प्रयोग गर्नुहोस् र बिलिङ-स्कोपका अनुमतिहरू जाँच्नुहोस्। बजेटले अलर्ट पठाउँछ; यो खर्चको सीमा होइन।

## 🔐 सुरक्षाका उत्कृष्ट अभ्यासहरू

### Managed Identity कन्फिगरेसन

```bicep
// Managed identity for the web application
resource webAppIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: '${appName}-identity'
  location: location
}

// Assign OpenAI User role
resource openAIRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, webAppIdentity.id, 'Cognitive Services OpenAI User')
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: webAppIdentity.properties.principalId
    principalType: 'ServicePrincipal'
  }
}
```

### नेटवर्क सुरक्षा

यो endpoint खण्डका लागि निजी DNS zone/group, VNet लिङ्कहरू, एप्लिकेसनको VNet कनेक्टिभिटी, र स्पष्ट सार्वजनिक-पहुँच नीति पनि आवश्यक छ। निजी endpoint मात्र सिर्जना गर्दा सार्वजनिक पहुँच बन्द हुँदैन।

```bicep
// Private endpoints for AI services
resource openAIPrivateEndpoint 'Microsoft.Network/privateEndpoints@2023-04-01' = {
  name: '${openAIAccountName}-pe'
  location: location
  properties: {
    subnet: {
      id: virtualNetwork.properties.subnets[0].id
    }
    privateLinkServiceConnections: [
      {
        name: 'openai-connection'
        properties: {
          privateLinkServiceId: openAIAccount.id
          groupIds: ['account']
        }
      }
    ]
  }
}
```

## कार्यसम्पादन अनुकूलन

### क्यासिङ रणनीतिहरू

```yaml
# azure.yaml - Redis cache integration
services:
  api:
    project: ./api
    host: containerapp
    env:
      REDIS_CONNECTION_STRING: ${REDIS_CONNECTION_STRING}
      CACHE_TTL: "3600"
```

```bicep
// Existing Azure Cache for Redis example; use Azure Managed Redis for new designs.
resource redisCache 'Microsoft.Cache/redis@2023-04-01' = {
  name: redisCacheName
  location: location
  properties: {
    sku: {
      name: 'Basic'
      family: 'C'
      capacity: 1
    }
    enableNonSslPort: false
    minimumTlsVersion: '1.2'
  }
}
```

Azure Cache for Redis Basic/Standard/Premium [सेवानिवृत्त हुने प्रक्रियामा छ](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq); नयाँ डिप्लोयमेन्टका लागि Azure Managed Redis प्रयोग गर्नुहोस् र यसको हालको टेम्प्लेट/प्रमाणीकरणसम्बन्धी मार्गदर्शन पालना गर्नुहोस्। क्यास गरिएका AI प्रतिक्रियाहरूलाई प्राधिकरण, मोडेल/निर्देशनहरू, र डेटाको संस्करणअनुसार अलग राख्नुहोस् र म्याद तोक्नुहोस्; क्वेरीको पाठ मात्र प्रयोग गरेर निजी प्रतिक्रियाहरू कहिल्यै साझा नगर्नुहोस्।

### स्वतः-स्केलिङ कन्फिगरेसन

**आंशिक स्रोत:** यी स्केल/इनग्रेस सेटिङहरूलाई managed environment, container image, र resource limits भएको पूर्ण Container App मा मर्ज गर्नुहोस्। थप replicas ले मोडेलको कोटा बढाउँदैनन्।

```bicep
// Container App with auto-scaling
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: containerAppName
  location: location
  properties: {
    configuration: {
      ingress: {
        external: true
        targetPort: 8000
      }
    }
    template: {
      scale: {
        minReplicas: 1
        maxReplicas: 10
        rules: [
          {
            name: 'http-scaling'
            http: {
              metadata: {
                concurrentRequests: '30'
              }
            }
          }
        ]
      }
    }
  }
}
```

## सामान्य समस्याहरूको समाधान

### समस्या 1: OpenAI कोटा नाघ्यो

**लक्षणहरू:**
- कोटासम्बन्धी त्रुटिका कारण डिप्लोयमेन्ट असफल हुन्छ
- एप्लिकेसन लगहरूमा 429 त्रुटिहरू

**समाधानहरू:**
```bash
# Check current quota usage
az cognitiveservices usage list --location eastus

# Try a different region in a NEW disposable environment, not by moving resources
azd env new quota-region-test
azd env set AZURE_LOCATION westus2
azd up

# Alternative: select the ORIGINAL environment before reducing its capacity
# azd env select <original-environment>
azd env set AZURE_OPENAI_CAPACITY 10
azd provision
```

माथिको capacity भेरिएबल त्यसलाई प्रयोग गर्न मिलाइएको अनुकूलित टेम्प्लेटमा मात्र लागू हुन्छ। RAG नमुनाका लागि `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` प्रयोग गर्नुहोस्। विद्यमान स्रोतहरूलाई त्यहीँ सार्न `AZURE_LOCATION` परिवर्तन नगर्नुहोस्; नयाँ क्षेत्रका लागि छुट्टै वातावरण सिर्जना गर्नुहोस् र माइग्रेसन/सफाइको योजना बनाउनुहोस्।

### समस्या 2: प्रमाणीकरण असफलता

**लक्षणहरू:**
- AI सेवाहरू कल गर्दा 401/403 त्रुटिहरू
- "पहुँच अस्वीकार गरियो" सन्देशहरू

**समाधानहरू:**
```bash
# Verify role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Check managed identity configuration
az containerapp identity show --name YOUR_APP --resource-group YOUR_RG

# Validate Key Vault access
az keyvault secret show --vault-name YOUR_KV --name openai-api-key --query id -o tsv
```

### समस्या 3: मोडेल डिप्लोयमेन्टका समस्याहरू

**लक्षणहरू:**
- डिप्लोयमेन्टमा मोडेलहरू उपलब्ध नहुनु
- निश्चित मोडेल संस्करणहरू असफल हुनु

**समाधानहरू:**
```bash
# List available models by region
az cognitiveservices model list --location eastus

# Update model version in bicep template
# Check model capacity requirements
```

## उदाहरण टेम्प्लेटहरू

यी विकल्पहरू हुन्, क्रमशः चलाइने कमान्डहरू होइनन्। प्रत्येकलाई छुट्टै खाली डाइरेक्टरीमा सुरु गर्नुहोस्। स्पष्ट `.` गन्तव्यले तपाईंको हालको डाइरेक्टरीमै प्रारम्भ गर्न मद्दत गर्छ; अन्यथा हालको AZD ले तपाईंको shell को कार्यशील डाइरेक्टरी परिवर्तन नगरी टेम्प्लेटको नाम भएको चाइल्ड डाइरेक्टरी सिर्जना गर्न सक्छ।

### RAG च्याट एप्लिकेसन (Python)

**रिपोजिटरी**: [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo)

**सेवाहरू**: Azure OpenAI + Azure AI Search + Azure Container Apps + Azure Blob Storage

**विवरण**: Azure AI Search पुनःप्राप्तिसहित तपाईंका कागजातहरूबारेका प्रश्नहरूको जवाफ दिने RAG च्याट सन्दर्भ एप्लिकेसन। प्रयोग गर्नुअघि हालको नमुनाले समर्थन गर्ने मोडेलहरू, वैकल्पिक सुविधाहरू, लागतसम्बन्धी मार्गदर्शन, र उत्पादन-तयारीका सुधारहरू समीक्षा गर्नुहोस्; नमुना डिप्लोय गर्दैमा एप्लिकेसन उत्पादनका लागि तयार हुँदैन।

**द्रुत सुरुवात**:
```bash
azd init --template azure-search-openai-demo .
azd up
```

### RAG च्याट एप्लिकेसन (.NET)

**रिपोजिटरी**: [azure-search-openai-demo-csharp](https://github.com/Azure-Samples/azure-search-openai-demo-csharp)

**सेवाहरू**: Azure OpenAI + Azure AI Search + Azure Container Apps + Semantic Kernel

**विवरण**: Python RAG च्याट नमुनाको .NET/C# समकक्ष। ASP.NET Core Minimal API र Blazor WebAssembly फ्रन्टएन्डमा निर्मित। यसमा voice chat, GPT-4o-mini vision समर्थन, र सहायक .NET MAUI Blazor Hybrid डेस्कटप/मोबाइल क्लाइन्ट समावेश छन्।

**द्रुत सुरुवात**:
```bash
azd init --template azure-search-openai-demo-csharp .
azd up
```

### RAG च्याट एप्लिकेसन (Java)

**रिपोजिटरी**: [azure-search-openai-demo-java](https://github.com/Azure-Samples/azure-search-openai-demo-java)

**सेवाहरू**: Azure OpenAI + Azure AI Search + Azure Container Apps / AKS + Langchain4J + Azure Cosmos DB

**विवरण**: AI संयोजनका लागि Langchain4J प्रयोग गर्ने RAG च्याट नमुनाको Java संस्करण। यसले माइक्रोसर्भिस घटना-सञ्चालित आर्किटेक्चर, धेरै खोज रणनीतिहरू (पाठ, भेक्टर, हाइब्रिड), Azure Document Intelligence मार्फत कागजात अपलोड, र Azure Container Apps वा Azure Kubernetes Service मध्ये कुनैमा डिप्लोयमेन्ट समर्थन गर्छ।

**द्रुत सुरुवात**:
```bash
azd init --template azure-search-openai-demo-java .
azd up
```

### Microsoft Foundry सहितको उद्यमस्तरीय खुद्रा Copilot

**रिपोजिटरी**: [contoso-chat](https://github.com/Azure-Samples/contoso-chat)

**सेवाहरू**: Azure OpenAI + Microsoft Foundry + Prompty + Azure AI Search + Azure Container Apps + Azure Cosmos DB

**विवरण**: Microsoft Foundry र Prompty प्रयोग गर्ने सुरुदेखि अन्त्यसम्मको खुद्रा RAG copilot। उत्पादन सूची र ग्राहकका अर्डर डेटामा आधारित जवाफ दिने Contoso Outdoor खुद्रा विक्रेताको च्याटबोट। यसले पूर्ण GenAIOps कार्यप्रवाह देखाउँछ — Prompty मार्फत प्रोटोटाइप बनाउने, AI-सहायताप्राप्त मूल्याङ्कनकर्ताहरूसँग मूल्याङ्कन गर्ने, र AZD मार्फत Container Apps मा डिप्लोय गर्ने।

**द्रुत सुरुवात**:
```bash
azd init --template contoso-chat .
azd up
```

### सिर्जनात्मक लेखन बहु-एजेन्ट एप्लिकेसन

**रिपोजिटरी**: [contoso-creative-writer](https://github.com/Azure-Samples/contoso-creative-writer)

**सेवाहरू**: Azure OpenAI + Azure AI Agent Service + Bing Grounding + Azure AI Search + Azure Container Apps

**विवरण**: Prompty सहित AI एजेन्ट संयोजन देखाउने बहु-एजेन्ट नमुना। यसले अनुसन्धान एजेन्ट (Azure AI Agent Service मा Bing Grounding), उत्पादन एजेन्ट (Azure AI Search), लेखक एजेन्ट, र सम्पादक एजेन्ट प्रयोग गरी राम्ररी अनुसन्धान गरिएका लेखहरू सहकार्यमा तयार गर्छ। GitHub Actions मा मूल्याङ्कनसहित CI/CD समावेश छ।

**द्रुत सुरुवात**:
```bash
azd init --template contoso-creative-writer .
azd up
```

### सर्भरलेस RAG च्याट (JavaScript/TypeScript)

**रिपोजिटरी**: [serverless-chat-langchainjs](https://github.com/Azure-Samples/serverless-chat-langchainjs)

**सेवाहरू**: Azure OpenAI + Azure Functions + Azure Static Web Apps + Azure Cosmos DB for NoSQL + LangChain.js

**विवरण**: API का लागि Azure Functions र होस्टिङका लागि Azure Static Web Apps प्रयोग गर्ने LangChain.js आधारित पूर्ण सर्भरलेस RAG च्याटबोट। यसले Azure Cosmos DB लाई भेक्टर स्टोर र च्याट इतिहास डेटाबेस दुवैका रूपमा प्रयोग गर्छ। शून्य लागतमा परीक्षण गर्न Ollama सहितको स्थानीय विकासलाई समर्थन गर्छ।

**द्रुत सुरुवात**:
```bash
azd init --template serverless-chat-langchainjs .
azd up
```

### तपाईंको डेटासँग च्याट गर्ने समाधान एक्सेलेरेटर

**रिपोजिटरी**: [chat-with-your-data-solution-accelerator](https://github.com/Azure-Samples/chat-with-your-data-solution-accelerator)

**सेवाहरू**: Microsoft Foundry + Azure Container Apps (वेब/API/इन्जेसन) + Cosmos DB सहित Azure AI Search, वा pgvector सहित PostgreSQL

**विवरण**: स्रोत उद्धरणसहितको कागजात-आधारित च्याट एक्सेलेरेटर। हालको नमुनाले Container Apps मा React फ्रन्टएन्ड, FastAPI ब्याकएन्ड, र Functions इन्जेसन वर्कर होस्ट गर्छ; संयोजनका विकल्प Agent Framework र LangGraph हुन्। डिप्लोयमेन्ट गर्दा डेटाबेस/पुनःप्राप्ति विकल्पहरू छानिन्छन्। यो सुरुवात गर्ने आधार हो, तयार उत्पादन प्रणाली होइन; पुराना App Service, Semantic Kernel, वा Prompt Flow संस्करणहरूलाई हालको पूर्वनिर्धारित विकल्प ठान्नु हुँदैन।

**द्रुत सुरुवात**:
```bash
azd init --template chat-with-your-data-solution-accelerator .
azd up
```

### AI यात्रा एजेन्टहरू — बहु-एजेन्ट MCP संयोजन

**रिपोजिटरी**: [azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents)

**सेवाहरू**: Azure OpenAI + Microsoft Foundry + Azure Container Apps + MCP Servers (.NET, Python, Java, TypeScript)

**विवरण**: तीन फ्रेमवर्क (LangChain.js, LlamaIndex.TS, र Microsoft Agent Framework) प्रयोग गरी बहु-एजेन्ट AI संयोजन गर्ने सन्दर्भ एप्लिकेसन। यसमा OpenTelemetry अनुगमनसहित सर्भरलेस Azure Container Apps का रूपमा डिप्लोय गरिएका चार भाषाका MCP (Model Context Protocol) सर्भरहरू छन्।

**द्रुत सुरुवात**:
```bash
azd init --template azure-ai-travel-agents .
azd up
```

> **थप टेम्प्लेटहरू हेर्नुहोस्**: भाषा र परिदृश्यअनुसार हाल उपलब्ध टेम्प्लेटहरूका लागि [Awesome AZD AI Template Gallery](https://azure.github.io/awesome-azd/?tags=ai) हेर्नुहोस्। प्रत्येक लिङ्क गरिएको उदाहरण बाह्य रिपोजिटरी हो, यो कोर्सले उपलब्ध गराएको स्थानीय उदाहरण होइन; डिप्लोय गर्नुअघि त्यसका हालका पूर्वापेक्षा र उत्पादनसम्बन्धी मार्गदर्शन जाँच्नुहोस्।

## आगामी चरणहरू

1. **उदाहरणहरू प्रयास गर्नुहोस्**: तपाईंको प्रयोग-मामिलासँग मेल खाने पूर्वनिर्मित टेम्प्लेटबाट सुरु गर्नुहोस्
2. **आफ्ना आवश्यकताअनुसार अनुकूलित गर्नुहोस्**: पूर्वाधार र एप्लिकेसन कोड परिमार्जन गर्नुहोस्
3. **अनुगमन थप्नुहोस्**: व्यापक अवलोकनयोग्यता लागू गर्नुहोस्
4. **लागत अनुकूलन गर्नुहोस्**: आफ्नो बजेटअनुसार कन्फिगरेसन मिलाउनुहोस्
5. **आफ्नो डिप्लोयमेन्ट सुरक्षित गर्नुहोस्**: उद्यमस्तरीय सुरक्षा ढाँचाहरू लागू गर्नुहोस्
6. **उत्पादन स्तरसम्म विस्तार गर्नुहोस्**: बहु-क्षेत्रीय र उच्च-उपलब्धता सुविधाहरू थप्नुहोस्

## 🎯 अभ्यासहरू

### अभ्यास 1: Microsoft Foundry Models च्याट एप डिप्लोय गर्नुहोस् (30 मिनेट)
**लक्ष्य**: AI च्याट सन्दर्भ एप्लिकेसन डिप्लोय र परीक्षण गर्नुहोस्

```bash
# Initialize template
mkdir ai-chat-demo && cd ai-chat-demo
azd init --template azure-search-openai-demo .

# Set environment variables
azd env set AZURE_LOCATION eastus2
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 30

# Deploy
azd up

# Test the application
azd show
# Open the web endpoint shown; do not assume a service name/JSON shape.

# Monitor AI operations
azd monitor

# Review the listed resources and confirm cleanup
azd down
```

**सफलताका मापदण्ड:**
- [ ] कोटासम्बन्धी त्रुटिबिना डिप्लोयमेन्ट पूरा हुन्छ
- [ ] ब्राउजरमा च्याट इन्टरफेस पहुँच गर्न सकिन्छ
- [ ] प्रश्न सोधेर AI-आधारित जवाफहरू प्राप्त गर्न सकिन्छ
- [ ] Application Insights मा टेलिमेट्री डेटा देखिन्छ
- [ ] स्रोतहरू सफलतापूर्वक सफा गरिएको छ

**लागत:** डिप्लोय गर्नुअघि नमुनाको हालको लागत मार्गदर्शिका र छानिएका SKU समीक्षा गर्नुहोस्। स्रोतहरू नमेट्दासम्म बिलिङ जारी रहन्छ; हरेक कन्फिगरेसनमा लागू हुने निश्चित 30-मिनेटको लागत अनुमान छैन।

### अभ्यास 2: बहु-मोडेल डिप्लोयमेन्ट कन्फिगर गर्नुहोस् (45 मिनेट)
**लक्ष्य**: फरक कन्फिगरेसनसहित धेरै AI मोडेलहरू डिप्लोय गर्नुहोस्

**सुरुवाती अवस्था:** विद्यमान Azure OpenAI खाता र यो फाइललाई कल गर्न सक्ने AZD resource-group मोड्युल। आफ्नो सम्पादक प्रयोग गरेर निम्न सामग्रीसहित `infra/ai-models.bicep` सिर्जना गर्नुहोस्। `infra/` अन्तर्गत राख्दैमा यो स्वतः डिप्लोय हुँदैन।

```bicep
param openAiAccountName string

resource openAi 'Microsoft.CognitiveServices/accounts@2023-05-01' existing = {
  name: openAiAccountName
}

// gpt-4.1-mini for general chat
resource gpt4omini 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-4.1-mini'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 30
  }
}

// Text embedding for search
resource embedding 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'text-embedding-3-large'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'text-embedding-3-large'
      version: '1'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 50
  }
  dependsOn: [gpt4omini]
}
```

खाता स्वामित्वमा राख्ने resource-group-स्कोपको मोड्युलबाट, मोड्युल आह्वान थप्नुहोस् (प्रतीकको नामलाई आफ्नो वास्तविक खाताअनुसार मिलाउनुहोस्):

```bicep
module additionalModels 'ai-models.bicep' = {
  name: 'additional-models'
  params: {
    openAiAccountName: openAIAccount.name
  }
}
```

दुवै मोड्युलमा उही डिप्लोयमेन्टहरू घोषणा नगर्नुहोस्। AZD प्रवेशबिन्दु subscription-स्कोपको छ भने, यसलाई यसको resource-group-स्कोपको चाइल्ड मोड्युलबाट आह्वान गर्नुहोस् र सापेक्षिक पथ मिलाउनुहोस्। समावेशी मोड्युललाई `az bicep build --file <path-to-containing-module>` प्रयोग गरी बिल्ड गर्नुहोस्, त्यसपछि:

```bash
azd provision
az cognitiveservices account deployment list \
  --name YOUR_OPENAI_ACCOUNT --resource-group YOUR_RG \
  --query "[].{deployment:name,model:properties.model.name,version:properties.model.version,capacity:sku.capacity}" -o table
```

**सफलताका मापदण्ड:**
- [ ] धेरै मोडेलहरू सफलतापूर्वक डिप्लोय गरिएका छन्
- [ ] फरक क्षमता सेटिङहरू लागू गरिएका छन्
- [ ] API मार्फत मोडेलहरू पहुँच गर्न सकिन्छ
- [ ] एप्लिकेसनबाट दुवै मोडेल कल गर्न सकिन्छ

### अभ्यास 3: लागत अनुगमन लागू गर्नुहोस् (20 मिनेट)
**लक्ष्य**: बजेट अलर्ट र लागत ट्र्याकिङ सेटअप गर्नुहोस्

**सुरुवाती अवस्था:** माथिको बजेट ढाँचा र resource-group-स्कोपको पूर्वाधार मोड्युल। आफ्नो सम्पादक प्रयोग गरेर यो स्रोत थप्नुहोस्; आफ्नो प्यारामिटर म्यापिङबाट `budgetStartDate` दिनुहोस् (पहिले नै घोषणा गरिएको छ भने प्यारामिटर दोहोर्याएर नथप्नुहोस्)। प्राप्तकर्ता बदल्नुहोस् र तपाईंसँग बजेट लेख्ने पहुँच छ भनी पुष्टि गर्नुहोस्।

```bicep
param budgetStartDate string
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-monthly-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 200
    category: 'Cost'
    notifications: {
      notification1: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: ['your-email@example.com']
      }
      notification2: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 100
        contactEmails: ['your-email@example.com']
      }
    }
  }
}
```

```bash
# Deploy budget alert
azd provision

# Verify the budget at its resource-group scope
az rest --method get \
  --url "https://management.azure.com/subscriptions/YOUR_SUB/resourceGroups/YOUR_RG/providers/Microsoft.Consumption/budgets/ai-monthly-budget?api-version=2024-08-01"
```

अपेक्षित: प्रतिक्रियामा `amount: 200`, दुवै थ्रेसहोल्ड, र तपाईंको प्राप्तकर्ता समावेश हुन्छ। वास्तविक शुल्कका लागि पोर्टलमा Cost Management हेर्नुहोस्; लागत डेटा ढिलो गरी उपलब्ध हुन्छ र छोटो अभ्यास अवधिमा अलर्ट आउनैपर्छ भन्ने छैन।

**सफलताका मापदण्ड:**
- [ ] Azure मा बजेट अलर्ट सिर्जना गरिएको छ
- [ ] इमेल सूचनाहरू कन्फिगर गरिएका छन्
- [ ] Azure Portal मा लागत डेटा हेर्न सकिन्छ
- [ ] बजेट थ्रेसहोल्डहरू उचित रूपमा सेट गरिएका छन्

## 💡 प्रायः सोधिने प्रश्नहरू

<details>
<summary><strong>विकासका क्रममा Microsoft Foundry Models को लागत कसरी घटाउने?</strong></summary>

1. **मूल्य जाँच्नुहोस्**: Azure OpenAI मोडेलहरूका लागि सबैमा लागू हुने मासिक 50,000-टोकनको निःशुल्क सुविधा छैन
2. **क्षमता आवश्यकताअनुसार मिलाउनुहोस्**: यी Standard text मोडेलहरूका लागि क्षमता `10` ले सामान्यतया 10 TPM होइन, 10,000 TPM जनाउँछ। यो दर सीमा घटाउँदा प्रति-टोकन मूल्य घट्दैन
3. **azd down प्रयोग गर्नुहोस्**: सक्रिय रूपमा विकास नगर्दा हटाउन मिल्ने स्रोतहरू मेटाउनुहोस् (यसले स्रोतहरू डिएलोकेट गर्दैन)
4. **प्रतिक्रियाहरू क्यास गर्नुहोस्**: दोहोरिएका क्वेरीहरूका लागि Redis क्यास लागू गर्नुहोस्
5. **Prompt Engineering प्रयोग गर्नुहोस्**: प्रभावकारी प्रॉम्प्टहरूबाट टोकन प्रयोग घटाउनुहोस्

```bash
# Development configuration
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
azd provision
# Caching requires application code and infrastructure; no universal AZD toggle.
```
</details>

<details>
<summary><strong>Microsoft Foundry Models र OpenAI API बीच के फरक छ?</strong></summary>

**Microsoft Foundry Models**:
- उद्यमस्तरीय सुरक्षा र अनुपालन
- निजी नेटवर्क एकीकरण
- SLA प्रत्याभूति
- Managed Identity प्रमाणीकरण
- उच्च कोटा उपलब्ध

**OpenAI API**: आफ्नै मोडेल उपलब्धता, मूल्य, प्रमाणीकरण, र उद्यमस्तरीय कनेक्टिभिटी विकल्पहरू भएको छुट्टै प्रदायक/API सेवा। यो केवल सार्वजनिक इन्टरनेटमा सीमित हुन्छ वा सधैँ मोडेलहरू पहिले उपलब्ध गराउँछ भन्ने नठानी हालका सेवाहरू तुलना गर्नुहोस्।

आफ्नो संस्थाका आवश्यकताअनुसार छनोट गर्नुहोस्; यस कोर्सका Azure-विशिष्ट managed identity र private-link उदाहरणहरू Azure मा होस्ट गरिएका सेवाहरूमा लागू हुन्छन्, Foundry सूचीका हरेक मोडेल/प्रदायकमा होइन।
</details>

<details>
<summary><strong>Microsoft Foundry Models कोटा नाघ्यो भन्ने त्रुटिहरूलाई कसरी व्यवस्थापन गर्ने?</strong></summary>

```bash
# Check current quota
az cognitiveservices usage list --location eastus2

# Try different region
azd env new quota-region-test
azd env set AZURE_LOCATION westus2
azd up

# Alternative: select the original environment before reducing capacity
# azd env select <original-environment>
azd env set AZURE_OPENAI_CAPACITY 10
azd provision

# Request quota increase
# Go to Azure Portal > Quotas > Request increase
```
</details>

<details>
<summary><strong>के म Microsoft Foundry Models सँग आफ्नै डेटा प्रयोग गर्न सक्छु?</strong></summary>

सक्छु! RAG (पुनःप्राप्ति-संवर्धित उत्पादन) का लागि **Azure AI Search** प्रयोग गर्नुहोस्:

```yaml
# azure.yaml
services:
  ai:
    project: ./api
    host: containerapp
    env:
      AZURE_SEARCH_ENDPOINT: ${AZURE_SEARCH_ENDPOINT}
      AZURE_SEARCH_INDEX: ${AZURE_SEARCH_INDEX}
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
```

[azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) टेम्प्लेट हेर्नुहोस्।
</details>

<details>
<summary><strong>म AI मोडेलका एन्डपोइन्टहरू कसरी सुरक्षित गर्ने?</strong></summary>

**उत्तम अभ्यासहरू**:
1. Managed Identity प्रयोग गर्नुहोस् (API कुञ्जीहरू बिना)
2. निजी एन्डपोइन्टहरू सक्षम गर्नुहोस्
3. नेटवर्क सुरक्षा समूहहरू कन्फिगर गर्नुहोस्
4. अनुरोध दर सीमित गर्ने व्यवस्था लागू गर्नुहोस्
5. गोप्य जानकारीका लागि Azure Key Vault प्रयोग गर्नुहोस्

```bicep
// Managed Identity authentication
resource webAppIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: 'web-identity'
  location: location
}

resource openAIRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, webAppIdentity.id)
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: webAppIdentity.properties.principalId
  }
}
```
</details>

## समुदाय र सहायता

- **Microsoft Foundry Discord**: [#Azure च्यानल](https://discord.gg/microsoft-azure)
- **AZD GitHub**: [समस्याहरू र छलफलहरू](https://github.com/Azure/azure-dev)
- **Microsoft Learn**: [आधिकारिक दस्तावेज](https://learn.microsoft.com/azure/ai-studio/)
- **Agent Skills**: [skills.sh मा Microsoft Foundry सीप](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry) - `npx skills add microsoft/github-copilot-for-azure` प्रयोग गरेर आफ्नो सम्पादकमा Azure + Foundry एजेन्ट सीपहरू स्थापना गर्नुहोस्

---

**अध्याय नेभिगेसन:**
- **📚 पाठ्यक्रमको गृहपृष्ठ**: [AZD का लागि शुरुआतीहरू](../../README.md)
- **📖 हालको अध्याय**: अध्याय २ - AI-प्रथम विकास
- **⬅️ अघिल्लो अध्याय**: [अध्याय १: तपाईंको पहिलो परियोजना](../chapter-01-foundation/first-project.md)
- **➡️ अर्को**: [AI एजेन्टहरू](agents.md)
- **🚀 अर्को अध्याय**: [अध्याय ३: कन्फिगरेसन](../chapter-03-configuration/configuration.md)

**सहायता चाहिन्छ?** हाम्रो समुदायका छलफलहरूमा सहभागी हुनुहोस् वा रिपोजिटरीमा समस्या दर्ता गर्नुहोस्। Azure AI + AZD समुदाय तपाईंलाई सफल हुन मद्दत गर्न यहाँ छ!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->