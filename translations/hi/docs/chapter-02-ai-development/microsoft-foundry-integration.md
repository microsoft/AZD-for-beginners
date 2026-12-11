# AZD के साथ Microsoft Foundry का एकीकरण

**अध्याय नेविगेशन:**
- **📚 पाठ्यक्रम होम**: [शुरुआती लोगों के लिए AZD](../../README.md)
- **📖 वर्तमान अध्याय**: अध्याय 2 - AI-प्रथम विकास
- **⬅पिछला अध्याय**: [अध्याय 1: आपका पहला प्रोजेक्ट](../chapter-01-foundation/first-project.md)
- **➡अगला**: [AI एजेंट](agents.md)
- **🚀 अगला अध्याय**: [अध्याय 3: कॉन्फ़िगरेशन](../chapter-03-configuration/configuration.md)

## अवलोकन

यह मार्गदर्शिका दिखाती है कि Microsoft Foundry सेवाओं को Azure Developer CLI के साथ कैसे एकीकृत करें (AZD) ताकि AI अनुप्रयोगों की तैनाती सरल हो सके। Microsoft Foundry AI अनुप्रयोगों को बनाने, तैनात करने और प्रबंधित करने के लिए एक व्यापक प्लेटफ़ॉर्म प्रदान करता है, जबकि AZD इंफ़्रास्ट्रक्चर और तैनाती प्रक्रिया को सरल बनाता है।

## Microsoft Foundry क्या है?

Microsoft Foundry, AI विकास के लिए Microsoft का एकीकृत प्लेटफ़ॉर्म है, जिसमें शामिल हैं:

- **मॉडल कैटलॉग**: अत्याधुनिक AI मॉडल तक पहुँच
- **Prompt Flow**: AI वर्कफ़्लो के लिए विज़ुअल डिज़ाइनर
- **Microsoft Foundry पोर्टल**: AI अनुप्रयोगों के लिए एकीकृत विकास वातावरण
- **तैनाती विकल्प**: होस्टिंग और स्केलिंग के कई विकल्प
- **सुरक्षा और संरक्षा**: अंतर्निहित जिम्मेदार AI सुविधाएँ

## AZD + Microsoft Foundry: साथ में बेहतर

| सुविधा | Microsoft Foundry | AZD एकीकरण का लाभ |
|---------|-----------------|------------------------|
| **मॉडल तैनाती** | मैन्युअल पोर्टल तैनाती | स्वचालित, दोहराई जा सकने वाली तैनातियाँ |
| **इंफ़्रास्ट्रक्चर** | प्रोजेक्ट और संसाधन कॉन्फ़िगरेशन | यहाँ से शुरू करें: `azure.yaml`; आवश्यकता पड़ने पर Bicep या Terraform फ़ाइलें निकालें |
| **पर्यावरण प्रबंधन** | एकल पर्यावरण पर ध्यान | एकाधिक पर्यावरण (dev/staging/prod) |
| **CI/CD एकीकरण** | तैनाती और मूल्यांकन सेवाएँ | GitHub Actions या Azure DevOps में कॉन्फ़िगरेशन का पुनः उपयोग |
| **लागत प्रबंधन** | बुनियादी निगरानी | पर्यावरण-विशिष्ट लागत अनुकूलन |

## पूर्वापेक्षाएँ

- उचित अनुमतियों वाली Azure सदस्यता
- GA Foundry वर्कफ़्लो के लिए Azure Developer CLI 1.37.0 या बाद का संस्करण
- Microsoft Foundry Models सेवाओं तक पहुँच
- Microsoft Foundry की बुनियादी जानकारी

> **Foundry GA अपडेट (2026-11-09):** एक्सटेंशन बंडल `microsoft.foundry` संस्करण 1.0 तक पहुँचा और सामान्य रूप से उपलब्ध हुआ [5 नवंबर 2026 को](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)। नीचे दिया गया चरण-दर-चरण अभ्यास उस घोषणा और लिंक की गई Microsoft Learn क्विकस्टार्ट का अनुसरण करता है। यह दस्तावेज़ीकरण की समीक्षा है, लाइव तैनाती का सत्यापन नहीं। वैकल्पिक पूर्वावलोकन सुविधाओं और स्वतंत्र रूप से जारी एक्सटेंशन की अपनी रिलीज़ स्थिति बनी रहती है।

**सीखने के परिणाम:** GA बंडल इंस्टॉल करें, एजेंट के इस घटक की समीक्षा करें: `azure.yaml`, स्थानीय और तैनात प्रतिक्रियाओं की तुलना करें, और मूल्यांकन, CI/CD तथा सफ़ाई की सीमाएँ समझाएँ। एजेंट की चरण-दर-चरण तैनाती के लिए, देखें [होस्टेड एजेंट का चरण-दर-चरण अभ्यास](#hosted-agent-walkthrough-ga)। नीचे दिए गए संसाधन अंश अन्य एकीकरण पैटर्न को कवर करते हैं।

## मुख्य एकीकरण पैटर्न

**उदाहरणों का दायरा:** नीचे दिए गए Bicep में केवल उदाहरणात्मक संसाधन अंश हैं, पूर्ण तैनाती योग्य टेम्पलेट नहीं। इन्हें समाहित करने वाले टेम्पलेट में नाम, `location`, संदर्भित संसाधन, पहचान, आउटपुट और अनुप्रयोग होस्टिंग परिभाषित होने चाहिए। चलाने योग्य शुरुआती बिंदु के लिए लिंक किए गए नमूने का उपयोग करें। Bash उदाहरणों के लिए Azure CLI प्रमाणीकरण अलग से आवश्यक है; यह इससे अलग है: `azd auth login`.

### पैटर्न 1: Microsoft Foundry Models एकीकरण

**उपयोग का मामला**: Microsoft Foundry में Azure OpenAI मॉडल के साथ चैट अनुप्रयोग तैनात करें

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

**इंफ़्रास्ट्रक्चर (main.bicep):**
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

कॉलर को खाते के दायरे में एक संलग्न प्रबंधित पहचान और यह चाहिए: `Cognitive Services OpenAI User` ; कुंजियाँ अक्षम करने से पहुँच नहीं मिलती। तैनाती से पहले क्षेत्र/मॉडल/SKU की उपलब्धता और कोटा सत्यापित करें।

### पैटर्न 2: AI Search + RAG एकीकरण

**उपयोग का मामला**: रिट्रीवल-संवर्धित जनरेशन (RAG) अनुप्रयोग तैनात करें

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

इस एकीकरण के लिए कोई `Microsoft.Search/searchServices/dataConnections` ARM संसाधन नहीं है। समर्थित Search डेटा-प्लेन API के माध्यम से Search इंडेक्स, डेटा स्रोत, इंडेक्सर/स्किलसेट या वेक्टराइज़र कॉन्फ़िगर करें। यदि Search किसी एम्बेडिंग मॉडल को कॉल करता है, तो उसकी प्रबंधित पहचान सक्षम करें, संबंधित मॉडल भूमिका प्रदान करें और उसकी एम्बेडिंग स्किल/वेक्टराइज़र कॉन्फ़िगर करें। देखें [एकीकृत वेक्टराइज़ेशन](https://learn.microsoft.com/azure/search/vector-search-integrated-vectorization).

### पैटर्न 3: Document Intelligence एकीकरण

**उपयोग का मामला**: दस्तावेज़ प्रसंस्करण और विश्लेषण वर्कफ़्लो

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

## 🔧 कॉन्फ़िगरेशन पैटर्न

### पर्यावरण चर सेटअप

दस्तावेज़ीकृत AZD सेटिंग्स जैसे `AZURE_LOCATION`को छोड़कर, ये **कस्टम टेम्पलेट इनपुट नाम हैं**. इनका कोई प्रभाव नहीं होता जब तक टेम्पलेट/अनुप्रयोग इन्हें पैरामीटर और होस्ट पर्यावरण मैपिंग के माध्यम से उपयोग न करे। इसके लिए `azure-search-openai-demo`, इसके वास्तविक नामों का उपयोग करें, जैसे `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` और `AZURE_SEARCH_SERVICE_SKU` । मॉडल क्षमता, खाता SKU नहीं है।

**प्रोडक्शन कॉन्फ़िगरेशन:**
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

**डेवलपमेंट कॉन्फ़िगरेशन:**
```bash
# Cost-optimized settings for development
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set AZURE_DOCUMENT_INTELLIGENCE_SKU "F0"  # Free tier
```

### Key Vault के साथ सुरक्षित कॉन्फ़िगरेशन

स्थानीय कुंजी प्रमाणीकरण अक्षम रखते हुए Entra ID को प्राथमिकता दें। निम्नलिखित केवल एक **पुराना कुंजी-प्रमाणीकरण विकल्प है** उन अनुप्रयोगों के लिए जिन्हें कुंजियाँ चाहिए: इसके लिए कुंजी प्रमाणीकरण सक्षम वाला खाता, होस्ट से जुड़ी अनुप्रयोग पहचान और कार्यशील Key Vault पहुँच/नेटवर्किंग आवश्यक है। कुंजी प्राप्ति को इसके साथ न जोड़ें: `disableLocalAuth: true` और यह अपेक्षा न करें कि कुंजी-आधारित कॉल काम करेंगे।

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

## तैनाती वर्कफ़्लो

### Foundry के लिए AZD एक्सटेंशन

GA वर्कफ़्लो के लिए मुख्य एक्सटेंशन एक-एक करके जोड़ने के बजाय `microsoft.foundry` बंडल इंस्टॉल करें:

```bash
# Check the core CLI, then sign in and install the GA bundle
azd version
azd auth login
azd ext install microsoft.foundry

# Verify installation and update the bundle when needed
azd ext list --installed
azd ext upgrade microsoft.foundry
```

बंडल agents, connections, inspector, projects, routines, skills और toolboxes इंस्टॉल करता है। यह कोई `microsoft.foundry` कमांड समूह नहीं जोड़ता। आवश्यकता पड़ने पर मूल्यांकन, डेटासेट, फ़ाइन-ट्यूनिंग और कस्टम मॉडल अलग से इंस्टॉल किए जाते हैं। देखें [एक्सटेंशन पैकेजिंग संदर्भ](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions).

### होस्टेड एजेंट का चरण-दर-चरण अभ्यास (GA)

एक **होस्टेड एजेंट** Foundry द्वारा प्रबंधित कंप्यूट पर आपका एजेंट कोड चलाता है। यह अभ्यास अपस्ट्रीम के बुनियादी Python Agent Framework Responses API नमूने का उपयोग करता है, अन्य पाठों के क्लासिक Agent Service SDK अंशों का नहीं।

#### 1. तैयारी और आरंभ

इस पाठ्यक्रम की चेकआउट डायरेक्टरी के बाहर एक खाली डायरेक्टरी का उपयोग करें। Python 3.13 या बाद का संस्करण और नवीनतम [uv रिलीज़](https://docs.astral.sh/uv/getting-started/installation/)इंस्टॉल करें। स्टैंडअलोन uv इंस्टॉलेशन में इसका उपयोग किया जा सकता है: `uv self update`। जाँचें: [होस्टेड एजेंट अनुमतियाँ](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions)और प्रावधान करने से पहले अपनी सदस्यता और क्षेत्र में मॉडल की उपलब्धता तथा कोटा जाँचें। Azure संसाधनों और स्थानीय मॉडल कॉल पर शुल्क लगता है।

पूरा करें: `azd auth login` और ऊपर दिया गया बंडल इंस्टॉलेशन। स्थानीय नमूना कोड इसका उपयोग करता है: `DefaultAzureCredential`; यदि Azure CLI क्रेडेंशियल उपयोग कर रहे हैं, तो इससे साइन इन करें: `az login` और AZD वाला ही खाता और टेनेंट इस्तेमाल करें। केवल AZD में साइन इन करना Azure CLI में साइन इन करना नहीं है।

Bash या PowerShell में यह एक-पंक्ति कमांड चलाएँ:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

कोई नया या मौजूदा Foundry प्रोजेक्ट और इच्छित सदस्यता तथा क्षेत्र चुनें। किसी मॉडल तैनाती का पुनः उपयोग करने के लिए, यह जोड़ें: `--model-deployment <existing-deployment-name>` आरंभीकरण कमांड में **उसे चलाने से पहले**, और मौजूदा प्रोजेक्ट चुनें। बाकी कमांड के लिए उस डायरेक्टरी में बने रहें जिसमें जनरेट की गई यह फ़ाइल है: `azure.yaml` ।

#### 2. तैनाती परिभाषा की समीक्षा

खोलें: `azure.yaml` और इन सेटिंग्स को खोजें: [अपस्ट्रीम नमूना](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml):

| सेटिंग | क्या जाँचना है |
|---------|---------------|
| `host: azure.ai.project` और `deployments` | इच्छित Foundry प्रोजेक्ट और मॉडल का नाम, संस्करण, तैनाती SKU और क्षमता |
| `host: azure.ai.agent` और `project` | होस्टेड एजेंट और उसके स्रोत वाली डायरेक्टरी |
| `codeConfiguration` | Python रनटाइम और एंट्री पॉइंट; समीक्षित नमूना इनका उपयोग करता है: `python_3_13` और `main.py` |
| `uses` | Foundry प्रोजेक्ट सेवा पर निर्भरता |
| `container.resources` | CPU और मेमोरी आवंटन, भले ही कोड दूरस्थ रूप से बनाया जाता हो |
| `env` | मॉडल तैनाती मैपिंग और `PYTHONNOUSERSITE: "1"` ताकि user-site पैकेज लोडिंग अक्षम हो |
| `infra.provider` | `microsoft.foundry`, जो आवश्यक इंफ़्रास्ट्रक्चर तैयार करता है |

समीक्षित फ़ाइल `azure.yaml` और एजेंट कोड को साथ में कमिट करें। शुरुआत के लिए हाथ से लिखे इंफ़्रास्ट्रक्चर की आवश्यकता नहीं है; जब संपादन योग्य प्रावधान फ़ाइलें चाहिए हों, तो देखें [इंफ़्रास्ट्रक्चर इजेक्शन](https://learn.microsoft.com/azure/foundry/agents/concepts/cli-infrastructure) Bicep या Terraform के लिए और इसका उपयोग जारी रखें: `azd provision`। क्रेडेंशियल या `.azure/` पर्यावरण स्थिति कमिट न करें।

#### 3. प्रावधान और स्थानीय परीक्षण

```bash
azd provision
azd ai agent run
```

प्रावधान से अनुपस्थित मॉडल तैनातियाँ बनाई जा सकती हैं **पुनः उपयोग किए गए प्रोजेक्ट में भी**. मॉडल प्रॉम्प्ट की समीक्षा करें और Global Standard या Data Zone Standard जैसे उपलब्ध ऑनलाइन तैनाती प्रकार का चयन करें; कोटा और क्षेत्रीय समर्थन अलग-अलग होते हैं।

स्थानीय रन निर्भरताएँ तैयार करता है और खोलता है **Agent Inspector**, जहाँ आप अनुरोध, प्रतिक्रियाएँ और टूल/मॉडल गतिविधि की जाँच कर सकते हैं। इसे चालू रखें और उसी प्रोजेक्ट डायरेक्टरी में दूसरा टर्मिनल खोलें:

```bash
azd ai agent invoke --local "Explain one benefit of keeping agent deployment settings with application code."
```

**जाँच बिंदु:** पुष्टि करें कि आपको प्रासंगिक प्रतिक्रिया मिलती है और आप संबंधित स्थानीय गतिविधि की जाँच कर सकते हैं। स्थानीय निष्पादन भी आपकी Azure मॉडल तैनाती को कॉल करता है; यह ऑफ़लाइन या निःशुल्क परीक्षण नहीं है। सिंथेटिक प्रॉम्प्ट का उपयोग करें और इंस्पेक्टर आउटपुट में सीक्रेट या संवेदनशील डेटा उजागर न करें।

#### 4. तैनाती और तुलना

पूरा होने पर Ctrl+C से स्थानीय रन रोकें। दूरस्थ इनवोकेशन से पहले प्रोजेक्ट का यह कॉन्फ़िगर या सत्यापित करें: [Application Insights कनेक्शन और ट्रेस पढ़ने की पहुँच](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources#connect-application-insights-for-agent-tracing).

```bash
azd deploy
azd ai agent invoke "Explain one benefit of keeping agent deployment settings with application code."
```

कोड तैनाती मोड में AZD दूरस्थ Foundry बिल्ड के लिए स्रोत अपलोड करता है; इस तरीके में स्थानीय कंटेनर बिल्ड की आवश्यकता नहीं है। तैनाती आउटपुट में प्लेग्राउंड और एंडपॉइंट लिंक मिलते हैं। तैनात एजेंट की प्रतिक्रिया और उसका क्लाउड ट्रेस सत्यापित करें; केवल स्थानीय इंस्पेक्टर इवेंट से क्लाउड ट्रेसिंग के काम करने का प्रमाण नहीं मिलता।

बाद के बदलावों के लिए, समर्थित होस्टेड एजेंट कॉन्फ़िगरेशन की समीक्षा इससे करें: `azd deploy --preview`। लॉग स्ट्रीम करें: `azd ai agent monitor --follow`, या सेटअप और पहुँच की समस्याओं का निदान करें: `azd ai agent doctor`। तैनाती पूर्वावलोकन पूर्ण इंफ़्रास्ट्रक्चर या सुरक्षा समीक्षा नहीं है।

#### 5. दोहराई जा सकने वाली गुणवत्ता जाँच जोड़ें

स्वतंत्र रूप से जारी evaluations एक्सटेंशन इंस्टॉल करें, फिर प्रारूप परीक्षण एसेट जनरेट करें:

```bash
azd ext install azure.ai.evaluations
azd ai eval generate
```

एजेंट का इच्छित व्यवहार बताएँ और चुनें **Dataset and evaluator**, फिर **Turn**. मूल्यांकन कॉन्फ़िगर करने से पहले जनरेट किए गए मामलों और ग्रेडिंग रूब्रिक की समीक्षा और संपादन करें, जिसमें असमर्थित प्रश्न का मामला भी शामिल हो:

```bash
azd ai eval init --name quality
```

समीक्षित डेटासेट और रूब्रिक चुनें तथा जज मॉडल तैनाती की पुष्टि करें। जाँचें: `evals/azure.eval.yaml` और इसमें उसके मूल्यांकन सेवा संदर्भ को: `azure.yaml`, फिर एसेट पंजीकृत करें और निष्पादित करें:

```bash
azd up
azd ai eval run start --eval quality
```

स्कोर और विफल या त्रुटिपूर्ण मामलों की जाँच करें; मूल्यांकन पूरा होने का अर्थ स्वतः गुणवत्ता जाँच में सफल होना नहीं है। जनरेशन और स्कोरिंग पर भी मॉडल शुल्क लगता है। गैर-गोपनीय कॉन्फ़िगरेशन, डेटासेट और रूब्रिक कमिट करें ताकि टीम के सदस्य बदलावों की तुलना कर सकें। `azd ai agent optimize` किसी संगत मूल्यांकन को आधार के रूप में पुनः उपयोग कर सकता है, लेकिन किसी उम्मीदवार को स्पष्ट रूप से तैनात करने से पहले उसकी समीक्षा करें। देखें [गुणवत्ता गेट और माइग्रेशन](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) पुराने प्रोजेक्ट और CI के लिए।

#### 6. CI में वर्कफ़्लो का पुनः उपयोग/CD

इसके सफल होने के बाद `azd up`, चलाएँ `azd pipeline config` और जनरेट किए गए GitHub Actions या Azure DevOps वर्कफ़्लो की समीक्षा करें। इंस्टॉल करें: `microsoft.foundry` रनर पर, साथ ही `azure.ai.evaluations` यदि मूल्यांकन चला रहे हैं। जनरेट की गई चेकआउट, साइन-इन और पर्यावरण सेटिंग्स बनाए रखें; केवल इंस्टॉलेशन से पाइपलाइन प्रमाणित नहीं होती।

हर चरण के लिए अलग AZD पर्यावरण उपयोग करें, पाइपलाइन पहचान को आवश्यक संसाधन और Foundry अनुमतियाँ दें, और क्रेडेंशियल पाइपलाइन सीक्रेट में रखें या फ़ेडरेटेड पहचान उपयोग करें। मूल्यांकन एसेट कमिट करें और सत्यापित करें कि पहचान संदर्भित डेटासेट/इवैल्यूएटर तक पहुँच सकती है। देखें [पाठ्यक्रम पाइपलाइन उदाहरण](../chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration) और [Foundry CI/CD मार्गदर्शिका](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli).

#### 7. सोच-समझकर सफ़ाई

यदि **इस पर्यावरण द्वारा नया प्रोजेक्ट बनाया गया है**, तो पुष्टि करने से पहले इससे सूचीबद्ध संसाधनों की समीक्षा करें: `azd down` क्योंकि यह संसाधन समूह और उसमें मौजूद सभी चीज़ें हटा देता है।

यदि **प्रोजेक्ट का पुनः उपयोग किया गया है**, `azd down` तो यह प्रोजेक्ट, होस्टेड एजेंट और अन्य संसाधनों को यथावत छोड़ देता है। केवल अपने अनचाहे संसाधन हटाएँ; इसके लिए देखें [क्विकस्टार्ट सफ़ाई मार्गदर्शन](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources); एक अभ्यास की सफ़ाई के लिए साझा संसाधन समूह न हटाएँ।

**पूर्णता जाँच:** समझाएँ कि कौन-सी सेटिंग्स स्थानीय और क्लाउड व्यवहार नियंत्रित करती हैं, स्थानीय और तैनात प्रतिक्रियाएँ दिखाएँ, मूल्यांकन परिणाम की समीक्षा करें और बताएँ कि सफ़ाई के बाद कौन-से संसाधन बचे हैं।

### वैकल्पिक: Microsoft Foundry Skill से स्कैफ़ोल्ड तैयार करें

इंस्टॉल करें: [Microsoft Foundry Skill](https://learn.microsoft.com/azure/foundry/how-to/develop/use-microsoft-foundry-skill) अपने कोडिंग एजेंट होस्ट के लिए, फिर एक अलग खाली फ़ोल्डर खोलें। उससे कोड तैनाती मोड में बुनियादी Python Agent Framework Responses API नमूने का स्कैफ़ोल्ड बनाने, जनरेट की गई इस फ़ाइल को समझाने `azure.yaml`और सदस्यता, क्षेत्र, प्रोजेक्ट तथा मॉडल तैनाती प्रस्तावित करने को कहें। अनुमोदन अनिवार्य करें **Azure संसाधन बनाने से पहले**, , स्थानीय परीक्षण का अनुरोध करें और तैनाती से पहले रुकें। उसके आउटपुट की समीक्षा करें और तैयार होने पर ही ऊपर दिए गए तैनाती चरणों पर आगे बढ़ें।

मौजूदा प्रोजेक्ट के लिए, `--template`/`-t`, अप्रचलित `--manifest`/`-m` वर्तनी की जगह लेता है; फ़्लैग बदलने से पुराने मैनिफ़ेस्ट या नेस्टेड एजेंट कॉन्फ़िगरेशन माइग्रेट नहीं होते। [AI CLI संदर्भ](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init) देखें।

### एकल कमांड परिनियोजन

```bash
# Deploy everything with one command
azd up

# Or deploy incrementally
azd provision  # Infrastructure only
azd deploy     # Application only

# For long-running AI app deployments in azd 1.23.11+
azd deploy --timeout 1800
```

### परिवेश-विशिष्ट परिनियोजन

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

## निगरानी और अवलोकनीयता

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

इससे एक Insights संसाधन बनाया जाता है, टेलीमेट्री इंस्ट्रूमेंटेशन नहीं। जब आपका ऐप आउटबाउंड मॉडल-कॉल स्पैन उत्सर्जित करने लगे, तो Application Insights Logs में यह उदाहरणात्मक क्वेरी चलाएँ (फ़िल्टर को अपने वास्तविक स्पैन नामों के अनुसार अनुकूलित करें):

```kusto
dependencies
| where target contains "openai"
| summarize RequestCount = count(), AvgDuration = avg(duration),
    SuccessRate = countif(success == true) * 100.0 / count()
  by bin(timestamp, 5m)
```

### लागत निगरानी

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

किसी वास्तविक प्राप्तकर्ता का उपयोग करें और बिलिंग-स्कोप अनुमतियों की पुष्टि करें। बजट अलर्ट भेजता है; यह खर्च की सीमा नहीं है।

## 🔐 सुरक्षा के सर्वोत्तम तरीके

### प्रबंधित पहचान कॉन्फ़िगरेशन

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

इस एंडपॉइंट फ़्रैगमेंट के लिए एक निजी DNS ज़ोन/समूह, VNet लिंक, एप्लिकेशन की VNet कनेक्टिविटी और स्पष्ट सार्वजनिक-पहुँच नीति की भी आवश्यकता है। केवल निजी एंडपॉइंट बनाने से सार्वजनिक पहुँच अक्षम नहीं होती।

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

## प्रदर्शन अनुकूलन

### कैशिंग रणनीतियाँ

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

Azure Cache for Redis Basic/Standard/Premium [सेवानिवृत्ति की राह पर है](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq); नए परिनियोजनों के लिए Azure Managed Redis का उपयोग करें और उसके मौजूदा टेम्पलेट/प्रमाणीकरण मार्गदर्शन का पालन करें। कैश किए गए AI प्रतिसादों का दायरा प्राधिकरण, मॉडल/निर्देशों और डेटा संस्करण के अनुसार तय करें, और उनकी समय-सीमा निर्धारित करें; केवल क्वेरी टेक्स्ट का उपयोग करके निजी प्रतिसाद कभी साझा न करें।

### ऑटो-स्केलिंग कॉन्फ़िगरेशन

**आंशिक संसाधन:** इन स्केल/इनग्रे‌स सेटिंग्स को प्रबंधित परिवेश, कंटेनर इमेज और संसाधन सीमाओं वाले पूर्ण Container App में मर्ज करें। अधिक रेप्लिका से मॉडल कोटा नहीं बढ़ता।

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

## सामान्य समस्याओं का निवारण

### समस्या 1: OpenAI कोटा समाप्त

**लक्षण:**
- परिनियोजन कोटा त्रुटियों के साथ विफल होता है
- एप्लिकेशन लॉग में 429 त्रुटियाँ

**समाधान:**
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

ऊपर दिया गया क्षमता वेरिएबल केवल उस कस्टम टेम्पलेट पर लागू होता है जिसे इसका उपयोग करने के लिए जोड़ा गया हो। RAG नमूने के लिए, `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` का उपयोग करें। मौजूदा संसाधनों को वहीं स्थानांतरित करने के लिए `AZURE_LOCATION` न बदलें; नए क्षेत्र के लिए अलग परिवेश बनाएँ और माइग्रेशन/सफ़ाई की योजना बनाएँ।

### समस्या 2: प्रमाणीकरण विफलताएँ

**लक्षण:**
- AI सेवाओं को कॉल करते समय 401/403 त्रुटियाँ
- "पहुँच अस्वीकृत" संदेश

**समाधान:**
```bash
# Verify role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Check managed identity configuration
az containerapp identity show --name YOUR_APP --resource-group YOUR_RG

# Validate Key Vault access
az keyvault secret show --vault-name YOUR_KV --name openai-api-key --query id -o tsv
```

### समस्या 3: मॉडल परिनियोजन समस्याएँ

**लक्षण:**
- परिनियोजन में मॉडल उपलब्ध नहीं हैं
- विशिष्ट मॉडल संस्करण विफल हो रहे हैं

**समाधान:**
```bash
# List available models by region
az cognitiveservices model list --location eastus

# Update model version in bicep template
# Check model capacity requirements
```

## उदाहरण टेम्पलेट

ये विकल्प हैं, क्रमिक कमांड नहीं। हर टेम्पलेट को अलग, खाली डायरेक्टरी में शुरू करें। स्पष्ट `.` गंतव्य आपके मौजूदा डायरेक्टरी में आरंभीकरण करता है; अन्यथा मौजूदा AZD आपके शेल की कार्यशील डायरेक्टरी बदले बिना टेम्पलेट के नाम वाली चाइल्ड डायरेक्टरी बना सकता है।

### RAG चैट एप्लिकेशन (Python)

**रिपॉज़िटरी**: [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo)

**सेवाएँ**: Azure OpenAI + Azure AI Search + Azure Container Apps + Azure Blob Storage

**विवरण**: Azure AI Search पुनर्प्राप्ति के साथ, आपके दस्तावेज़ों के बारे में प्रश्नों के लिए एक RAG चैट संदर्भ एप्लिकेशन। उपयोग से पहले मौजूदा नमूने द्वारा समर्थित मॉडल, वैकल्पिक सुविधाएँ, लागत मार्गदर्शन और प्रोडक्शन-तैयारी की समीक्षा करें; किसी नमूने को परिनियोजित करने से एप्लिकेशन प्रोडक्शन के लिए तैयार नहीं हो जाता।

**त्वरित शुरुआत**:
```bash
azd init --template azure-search-openai-demo .
azd up
```

### RAG चैट एप्लिकेशन (.NET)

**रिपॉज़िटरी**: [azure-search-openai-demo-csharp](https://github.com/Azure-Samples/azure-search-openai-demo-csharp)

**सेवाएँ**: Azure OpenAI + Azure AI Search + Azure Container Apps + Semantic Kernel

**विवरण**: Python RAG चैट नमूने का .NET/C# समकक्ष। ASP.NET Core Minimal API और Blazor WebAssembly फ़्रंटएंड से निर्मित। इसमें वॉइस चैट, GPT-4o-mini विज़न समर्थन और एक सहयोगी .NET MAUI Blazor Hybrid डेस्कटॉप/मोबाइल क्लाइंट शामिल है।

**त्वरित शुरुआत**:
```bash
azd init --template azure-search-openai-demo-csharp .
azd up
```

### RAG चैट एप्लिकेशन (Java)

**रिपॉज़िटरी**: [azure-search-openai-demo-java](https://github.com/Azure-Samples/azure-search-openai-demo-java)

**सेवाएँ**: Azure OpenAI + Azure AI Search + Azure Container Apps / AKS + Langchain4J + Azure Cosmos DB

**विवरण**: AI ऑर्केस्ट्रेशन के लिए Langchain4J का उपयोग करने वाला RAG चैट नमूने का Java संस्करण। माइक्रोसर्विस इवेंट-ड्रिवन आर्किटेक्चर, कई खोज रणनीतियों (टेक्स्ट, वेक्टर, हाइब्रिड), Azure Document Intelligence के साथ दस्तावेज़ अपलोड और Azure Container Apps या Azure Kubernetes Service पर परिनियोजन का समर्थन करता है।

**त्वरित शुरुआत**:
```bash
azd init --template azure-search-openai-demo-java .
azd up
```

### Microsoft Foundry के साथ एंटरप्राइज़ रिटेल कोपायलट

**रिपॉज़िटरी**: [contoso-chat](https://github.com/Azure-Samples/contoso-chat)

**सेवाएँ**: Azure OpenAI + Microsoft Foundry + Prompty + Azure AI Search + Azure Container Apps + Azure Cosmos DB

**विवरण**: Microsoft Foundry और Prompty का उपयोग करने वाला एंड-टू-एंड रिटेल RAG कोपायलट। Contoso Outdoor रिटेलर का चैटबॉट, जो उत्पाद कैटलॉग और ग्राहक ऑर्डर डेटा के आधार पर जवाब देता है। यह संपूर्ण GenAIOps वर्कफ़्लो दिखाता है — Prompty के साथ प्रोटोटाइप बनाएँ, AI-सहायता प्राप्त मूल्यांकनकर्ताओं से मूल्यांकन करें और AZD के ज़रिए Container Apps पर परिनियोजित करें।

**त्वरित शुरुआत**:
```bash
azd init --template contoso-chat .
azd up
```

### रचनात्मक लेखन मल्टी-एजेंट एप्लिकेशन

**रिपॉज़िटरी**: [contoso-creative-writer](https://github.com/Azure-Samples/contoso-creative-writer)

**सेवाएँ**: Azure OpenAI + Azure AI Agent Service + Bing Grounding + Azure AI Search + Azure Container Apps

**विवरण**: Prompty के साथ AI एजेंट ऑर्केस्ट्रेशन दिखाने वाला मल्टी-एजेंट नमूना। शोध एजेंट (Azure AI Agent Service में Bing Grounding), उत्पाद एजेंट (Azure AI Search), लेखक एजेंट और संपादक एजेंट का उपयोग करके अच्छी तरह शोध किए गए लेख सहयोगपूर्वक तैयार करता है। इसमें GitHub Actions में मूल्यांकन के साथ CI/CD शामिल है।

**त्वरित शुरुआत**:
```bash
azd init --template contoso-creative-writer .
azd up
```

### सर्वरलेस RAG चैट (JavaScript/TypeScript)

**रिपॉज़िटरी**: [serverless-chat-langchainjs](https://github.com/Azure-Samples/serverless-chat-langchainjs)

**सेवाएँ**: Azure OpenAI + Azure Functions + Azure Static Web Apps + NoSQL के लिए Azure Cosmos DB + LangChain.js

**विवरण**: API के लिए Azure Functions और होस्टिंग के लिए Azure Static Web Apps का उपयोग करने वाला, LangChain.js पर आधारित पूरी तरह सर्वरलेस RAG चैटबॉट। Azure Cosmos DB का उपयोग वेक्टर स्टोर और चैट इतिहास डेटाबेस, दोनों के रूप में करता है। शून्य लागत पर परीक्षण के लिए Ollama के साथ स्थानीय विकास का समर्थन करता है।

**त्वरित शुरुआत**:
```bash
azd init --template serverless-chat-langchainjs .
azd up
```

### अपने डेटा के साथ चैट समाधान एक्सेलेरेटर

**रिपॉज़िटरी**: [chat-with-your-data-solution-accelerator](https://github.com/Azure-Samples/chat-with-your-data-solution-accelerator)

**सेवाएँ**: Microsoft Foundry + Azure Container Apps (वेब/API/इंजेशन) + Cosmos DB के साथ Azure AI Search, या pgvector के साथ PostgreSQL

**विवरण**: उद्धरणों के साथ दस्तावेज़-आधारित चैट एक्सेलेरेटर। मौजूदा नमूना React फ़्रंटएंड, FastAPI बैकएंड और Functions इंजेशन वर्कर को Container Apps पर होस्ट करता है; ऑर्केस्ट्रेटर विकल्प Agent Framework और LangGraph हैं। डेटाबेस/पुनर्प्राप्ति विकल्प परिनियोजन के समय चुने जाते हैं। यह एक शुरुआती आधार है, तैयार-से-उपयोग प्रोडक्शन सिस्टम नहीं; यह न मानें कि पुराने App Service, Semantic Kernel या Prompt Flow वैरिएंट मौजूदा डिफ़ॉल्ट का वर्णन करते हैं।

**त्वरित शुरुआत**:
```bash
azd init --template chat-with-your-data-solution-accelerator .
azd up
```

### AI ट्रैवल एजेंट — मल्टी-एजेंट MCP ऑर्केस्ट्रेशन

**रिपॉज़िटरी**: [azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents)

**सेवाएँ**: Azure OpenAI + Microsoft Foundry + Azure Container Apps + MCP सर्वर (.NET, Python, Java, TypeScript)

**विवरण**: तीन फ़्रेमवर्क (LangChain.js, LlamaIndex.TS और Microsoft Agent Framework) का उपयोग करके मल्टी-एजेंट AI ऑर्केस्ट्रेशन के लिए संदर्भ एप्लिकेशन। इसमें चार भाषाओं के MCP (Model Context Protocol) सर्वर शामिल हैं, जिन्हें OpenTelemetry निगरानी के साथ सर्वरलेस Azure Container Apps के रूप में परिनियोजित किया जाता है।

**त्वरित शुरुआत**:
```bash
azd init --template azure-ai-travel-agents .
azd up
```

> **और टेम्पलेट देखें**: भाषाओं और परिदृश्यों के लिए वर्तमान में उपलब्ध टेम्पलेट देखने हेतु [Awesome AZD AI Template Gallery](https://azure.github.io/awesome-azd/?tags=ai) पर जाएँ। लिंक किया गया हर उदाहरण एक बाहरी रिपॉज़िटरी है, इस पाठ्यक्रम के साथ दिया गया स्थानीय उदाहरण नहीं; परिनियोजन से पहले उसकी मौजूदा पूर्वापेक्षाओं और प्रोडक्शन मार्गदर्शन की जाँच करें।

## अगले चरण

1. **उदाहरण आज़माएँ**: अपने उपयोग के मामले से मेल खाने वाले पूर्व-निर्मित टेम्पलेट से शुरुआत करें
2. **अपनी ज़रूरतों के अनुसार अनुकूलित करें**: इन्फ़्रास्ट्रक्चर और एप्लिकेशन कोड में बदलाव करें
3. **निगरानी जोड़ें**: व्यापक अवलोकनीयता लागू करें
4. **लागत अनुकूलित करें**: अपने बजट के अनुसार कॉन्फ़िगरेशन को बेहतर बनाएँ
5. **अपना परिनियोजन सुरक्षित करें**: एंटरप्राइज़ सुरक्षा पैटर्न लागू करें
6. **प्रोडक्शन तक स्केल करें**: मल्टी-रीजन और उच्च उपलब्धता वाली सुविधाएँ जोड़ें

## 🎯 व्यावहारिक अभ्यास

### अभ्यास 1: Microsoft Foundry Models चैट ऐप परिनियोजित करें (30 मिनट)
**लक्ष्य**: AI चैट संदर्भ एप्लिकेशन परिनियोजित करें और उसका परीक्षण करें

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

**सफलता के मानदंड:**
- [ ] कोटा त्रुटियों के बिना परिनियोजन पूरा होता है
- [ ] ब्राउज़र में चैट इंटरफ़ेस तक पहुँच सकते हैं
- [ ] प्रश्न पूछ सकते हैं और AI-आधारित जवाब पा सकते हैं
- [ ] Application Insights टेलीमेट्री डेटा दिखाता है
- [ ] संसाधनों को सफलतापूर्वक साफ़ किया गया है

**लागत:** परिनियोजन से पहले नमूने की मौजूदा लागत मार्गदर्शिका और चुने गए SKU देखें। संसाधन हटाए जाने तक बिलिंग जारी रहती है; हर कॉन्फ़िगरेशन के लिए 30 मिनट का कोई निश्चित अनुमान लागू नहीं होता।

### अभ्यास 2: मल्टी-मॉडल परिनियोजन कॉन्फ़िगर करें (45 मिनट)
**लक्ष्य**: अलग-अलग कॉन्फ़िगरेशन वाले कई AI मॉडल परिनियोजित करें

**शुरुआती बिंदु:** एक मौजूदा Azure OpenAI खाता और एक AZD संसाधन-समूह मॉड्यूल, जो इस फ़ाइल को कॉल कर सकता है। अपने एडिटर का उपयोग करके निम्न सामग्री वाली `infra/ai-models.bicep` बनाएँ। केवल `infra/` के अंतर्गत होने भर से यह अपने-आप परिनियोजित नहीं होती।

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

खाते का स्वामित्व रखने वाले संसाधन-समूह-स्कोप वाले मॉड्यूल से, एक मॉड्यूल इनवोकेशन जोड़ें (प्रतीक नाम को अपने वास्तविक खाते के अनुसार अनुकूलित करें):

```bicep
module additionalModels 'ai-models.bicep' = {
  name: 'additional-models'
  params: {
    openAiAccountName: openAIAccount.name
  }
}
```

दोनों मॉड्यूल में एक ही परिनियोजन घोषित न करें। यदि AZD एंट्री पॉइंट सदस्यता-स्कोप वाला है, तो इसे उसके संसाधन-समूह-स्कोप वाले चाइल्ड मॉड्यूल से इनवोक करें और सापेक्ष पथ समायोजित करें। उस कंटेनिंग मॉड्यूल को `az bicep build --file <path-to-containing-module>` से बिल्ड करें, फिर:

```bash
azd provision
az cognitiveservices account deployment list \
  --name YOUR_OPENAI_ACCOUNT --resource-group YOUR_RG \
  --query "[].{deployment:name,model:properties.model.name,version:properties.model.version,capacity:sku.capacity}" -o table
```

**सफलता के मानदंड:**
- [ ] कई मॉडल सफलतापूर्वक परिनियोजित किए गए
- [ ] क्षमता की अलग-अलग सेटिंग लागू की गईं
- [ ] मॉडल API के ज़रिए उपलब्ध हैं
- [ ] एप्लिकेशन से दोनों मॉडलों को कॉल कर सकते हैं

### अभ्यास 3: लागत निगरानी लागू करें (20 मिनट)
**लक्ष्य**: बजट अलर्ट और लागत ट्रैकिंग सेट अप करें

**शुरुआती बिंदु:** ऊपर दिया गया बजट पैटर्न और संसाधन-समूह-स्कोप वाला इन्फ़्रास्ट्रक्चर मॉड्यूल। अपने एडिटर का उपयोग करके यह संसाधन जोड़ें; अपने पैरामीटर मैपिंग से `budgetStartDate` पास करें (यदि पैरामीटर पहले से घोषित है, तो उसे दोबारा घोषित न करें)। प्राप्तकर्ता बदलें और पुष्टि करें कि आपके पास बजट लिखने की अनुमति है।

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

अपेक्षित परिणाम: प्रतिसाद में `amount: 200`, दोनों थ्रेशहोल्ड और आपका प्राप्तकर्ता शामिल हों। वास्तविक शुल्कों के लिए पोर्टल में Cost Management देखें; लागत डेटा देर से उपलब्ध होता है और छोटे अभ्यास के दौरान अलर्ट का आना आवश्यक नहीं है।

**सफलता के मानदंड:**
- [ ] Azure में बजट अलर्ट बनाया गया
- [ ] ईमेल सूचनाएँ कॉन्फ़िगर की गईं
- [ ] Azure Portal में लागत डेटा देख सकते हैं
- [ ] बजट थ्रेशहोल्ड उचित रूप से सेट किए गए

## 💡 अक्सर पूछे जाने वाले प्रश्न

<details>
<summary><strong>विकास के दौरान Microsoft Foundry Models की लागत कैसे कम करूँ?</strong></summary>

1. **कीमतें जाँचें**: Azure OpenAI मॉडल के लिए प्रति माह 50,000 टोकन की कोई सार्वभौमिक निःशुल्क सीमा नहीं है
2. **क्षमता उचित आकार की रखें**: इन Standard टेक्स्ट मॉडलों के लिए क्षमता `10` का अर्थ आम तौर पर 10,000 TPM होता है, 10 TPM नहीं। इस दर सीमा को घटाने से प्रति-टोकन कीमतें कम नहीं होतीं
3. **azd down का उपयोग करें**: सक्रिय रूप से विकास न करते समय अस्थायी संसाधन हटाएँ (यह डी-एलोकेशन नहीं है)
4. **जवाब कैश करें**: बार-बार होने वाली क्वेरी के लिए Redis कैश लागू करें
5. **प्रॉम्प्ट इंजीनियरिंग का उपयोग करें**: कुशल प्रॉम्प्ट से टोकन का उपयोग घटाएँ

```bash
# Development configuration
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
azd provision
# Caching requires application code and infrastructure; no universal AZD toggle.
```
</details>

<details>
<summary><strong>Microsoft Foundry Models और OpenAI API में क्या अंतर है?</strong></summary>

**Microsoft Foundry Models**:
- एंटरप्राइज़ सुरक्षा और अनुपालन
- निजी नेटवर्क एकीकरण
- SLA गारंटियाँ
- प्रबंधित पहचान प्रमाणीकरण
- अधिक कोटा उपलब्ध

**OpenAI API**: एक अलग प्रदाता/API पेशकश, जिसके मॉडल की उपलब्धता, कीमतें, प्रमाणीकरण और एंटरप्राइज़ कनेक्टिविटी विकल्प अपने होते हैं। यह मानने के बजाय कि यह केवल सार्वजनिक इंटरनेट पर उपलब्ध है या हमेशा सबसे पहले मॉडल जारी करता है, मौजूदा पेशकशों की तुलना करें।

अपनी संस्था की ज़रूरतों के आधार पर चुनें; इस पाठ्यक्रम के Azure-विशिष्ट प्रबंधित पहचान और निजी लिंक के उदाहरण Azure पर होस्ट की गई सेवाओं पर लागू होते हैं, Foundry कैटलॉग के हर मॉडल/प्रदाता पर नहीं।
</details>

<details>
<summary><strong>Microsoft Foundry Models का कोटा समाप्त होने की त्रुटियों से कैसे निपटूँ?</strong></summary>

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
<summary><strong>क्या मैं Microsoft Foundry Models के साथ अपना डेटा इस्तेमाल कर सकता हूँ?</strong></summary>

हाँ! RAG (Retrieval Augmented Generation) के लिए **Azure AI Search** का उपयोग करें:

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

[azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) टेम्पलेट देखें।
</details>

<details>
<summary><strong>मैं AI मॉडल एंडपॉइंट्स को कैसे सुरक्षित करूँ?</strong></summary>

**सर्वोत्तम अभ्यास**:
1. Managed Identity का उपयोग करें (कोई API कुंजी नहीं)
2. Private Endpoints सक्षम करें
3. नेटवर्क सुरक्षा समूह कॉन्फ़िगर करें
4. दर सीमित करने की सुविधा लागू करें
5. सीक्रेट्स के लिए Azure Key Vault का उपयोग करें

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

## समुदाय और सहायता

- **Microsoft Foundry Discord**: [#Azure चैनल](https://discord.gg/microsoft-azure)
- **AZD GitHub**: [समस्याएँ और चर्चाएँ](https://github.com/Azure/azure-dev)
- **Microsoft Learn**: [आधिकारिक दस्तावेज़ीकरण](https://learn.microsoft.com/azure/ai-studio/)
- **एजेंट कौशल**: [skills.sh पर Microsoft Foundry कौशल](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry) - `npx skills add microsoft/github-copilot-for-azure` के साथ अपने एडिटर में Azure + Foundry एजेंट कौशल इंस्टॉल करें

---

**अध्याय नेविगेशन:**
- **📚 पाठ्यक्रम होम**: [शुरुआती लोगों के लिए AZD](../../README.md)
- **📖 वर्तमान अध्याय**: अध्याय 2 - AI-प्रथम विकास
- **⬅️ पिछला अध्याय**: [अध्याय 1: आपका पहला प्रोजेक्ट](../chapter-01-foundation/first-project.md)
- **➡️ अगला**: [AI एजेंट](agents.md)
- **🚀 अगला अध्याय**: [अध्याय 3: कॉन्फ़िगरेशन](../chapter-03-configuration/configuration.md)

**मदद चाहिए?** हमारे समुदाय की चर्चाओं में शामिल हों या रिपॉज़िटरी में कोई समस्या दर्ज करें। Azure AI + AZD समुदाय आपकी सफलता में मदद के लिए यहाँ है!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->