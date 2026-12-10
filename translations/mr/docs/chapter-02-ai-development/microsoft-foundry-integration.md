# AZD सह Microsoft Foundry एकत्रीकरण

**प्रकरण नेव्हिगेशन:**
- **📚 अभ्यासक्रमाचे मुख्यपृष्ठ**: [नवशिक्यांसाठी AZD](../../README.md)
- **📖 सध्याचे प्रकरण**: प्रकरण 2 - AI-प्रथम विकास
- **⬅मागील प्रकरण**: [प्रकरण 1: तुमचा पहिला प्रकल्प](../chapter-01-foundation/first-project.md)
- **➡पुढील**: [AI एजंट](agents.md)
- **🚀 पुढील प्रकरण**: [प्रकरण 3: कॉन्फिगरेशन](../chapter-03-configuration/configuration.md)

## आढावा

हे मार्गदर्शक Azure Developer CLI सह Microsoft Foundry सेवा कशा एकत्रित करायच्या ते दाखवते (AZD) जेणेकरून AI अनुप्रयोगांचे उपयोजन सुकर होईल. Microsoft Foundry AI अनुप्रयोग तयार करणे, उपयोजित करणे आणि व्यवस्थापित करणे यासाठी सर्वसमावेशक प्लॅटफॉर्म देते, तर AZD पायाभूत सुविधा आणि उपयोजन प्रक्रिया सुलभ करते.

## Microsoft Foundry म्हणजे काय?

Microsoft Foundry हा AI विकासासाठी Microsoft चा एकीकृत प्लॅटफॉर्म आहे, ज्यात पुढील गोष्टींचा समावेश आहे:

- **मॉडेल कॅटलॉग**: अत्याधुनिक AI मॉडेल्सचा वापर
- **Prompt Flow**: AI कार्यप्रवाहांसाठी व्हिज्युअल डिझायनर
- **Microsoft Foundry Portal**: AI अनुप्रयोगांसाठी एकीकृत विकास वातावरण
- **उपयोजन पर्याय**: होस्टिंग आणि स्केलिंगचे अनेक पर्याय
- **सुरक्षितता आणि सुरक्षा**: अंगभूत जबाबदार AI वैशिष्ट्ये

## AZD + Microsoft Foundry: एकत्र अधिक प्रभावी

| वैशिष्ट्य | Microsoft Foundry | AZD एकत्रीकरणाचा फायदा |
|---------|-----------------|------------------------|
| **मॉडेल उपयोजन** | पोर्टलद्वारे मॅन्युअल उपयोजन | स्वयंचलित, पुनरावृत्ती करता येणारी उपयोजने |
| **पायाभूत सुविधा** | प्रकल्प आणि संसाधन कॉन्फिगरेशन | यापासून सुरुवात करा: `azure.yaml`; गरजेनुसार Bicep किंवा Terraform बाहेर काढा |
| **वातावरण व्यवस्थापन** | एकाच वातावरणावर भर | अनेक वातावरणे (dev/staging/prod) |
| **CI/CD एकत्रीकरण** | उपयोजन आणि मूल्यमापन सेवा | GitHub Actions किंवा Azure DevOps मध्ये कॉन्फिगरेशन पुन्हा वापरा |
| **खर्च व्यवस्थापन** | मूलभूत देखरेख | वातावरणानुसार खर्चाचे अनुकूलन |

## पूर्वअटी

- योग्य परवानग्या असलेली Azure सदस्यता
- GA Foundry कार्यप्रवाहासाठी Azure Developer CLI 1.37.0 किंवा नंतरची आवृत्ती
- Microsoft Foundry Models सेवांचा प्रवेश
- Microsoft Foundry ची मूलभूत ओळख

> **Foundry GA अद्यतन (2026-11-09):** या `microsoft.foundry` एक्स्टेन्शन बंडलची आवृत्ती 1.0 झाली आणि ते सर्वसाधारण उपलब्धतेत आले: [5 नोव्हेंबर 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). खालील मार्गदर्शक त्या घोषणेवर आणि जोडलेल्या Microsoft Learn क्विकस्टार्टवर आधारित आहे. हे दस्तऐवजीकरणाचे पुनरावलोकन आहे, प्रत्यक्ष उपयोजनाची पडताळणी नाही. पर्यायी पूर्वावलोकन वैशिष्ट्ये आणि स्वतंत्रपणे प्रकाशित एक्स्टेन्शन्सची स्वतःची प्रकाशन स्थिती कायम राहते.

**अभ्यासाची उद्दिष्टे:** GA बंडल स्थापित करा, एजंटच्या पुढील घटकाचे पुनरावलोकन करा: `azure.yaml`, स्थानिक आणि उपयोजित प्रतिसादांची तुलना करा आणि मूल्यमापन, CI/CD आणि साफसफाईच्या मर्यादा स्पष्ट करा. एजंटच्या टप्प्याटप्प्याने उपयोजनासाठी पुढील मार्गदर्शक पाहा: [होस्टेड एजंट मार्गदर्शक](#hosted-agent-walkthrough-ga). खालील संसाधनाचे भाग इतर एकत्रीकरण पद्धती स्पष्ट करतात.

## प्रमुख एकत्रीकरण पद्धती

**उदाहरणांची व्याप्ती:** खालील Bicep मध्ये उदाहरणादाखल संसाधनाचे भाग आहेत; तो संपूर्ण उपयोजित करता येणारा टेम्पलेट नाही. त्यांचा समावेश असलेल्या टेम्पलेटमध्ये नावे, `location`, संदर्भित संसाधने, ओळखी, आउटपुट आणि अनुप्रयोग होस्टिंग परिभाषित करणे आवश्यक आहे. चालवता येण्याजोग्या सुरुवातीसाठी जोडलेला नमुना वापरा. Bash उदाहरणांसाठी पुढील प्रमाणीकरणापासून स्वतंत्र Azure CLI प्रमाणीकरण आवश्यक आहे: `azd auth login`.

### पद्धत 1: Microsoft Foundry Models एकत्रीकरण

**वापराचे उदाहरण**: Microsoft Foundry मधील Azure OpenAI मॉडेल्ससह चॅट अनुप्रयोग उपयोजित करा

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

**पायाभूत सुविधा (main.bicep):**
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

कॉलरला जोडलेली व्यवस्थापित ओळख आणि खात्याच्या व्याप्तीवर पुढील भूमिका आवश्यक आहे: `Cognitive Services OpenAI User` ; की अक्षम केल्याने प्रवेश मिळत नाही. उपयोजनापूर्वी प्रदेश/मॉडेल/SKU उपलब्धता आणि कोटा तपासा.

### पद्धत 2: AI Search + RAG एकत्रीकरण

**वापराचे उदाहरण**: पुनर्प्राप्ती-वर्धित निर्मिती (RAG) अनुप्रयोग उपयोजित करा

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

या एकत्रीकरणासाठी असे कोणतेही `Microsoft.Search/searchServices/dataConnections` ARM संसाधन नाही. समर्थित Search डेटा-प्लेन API द्वारे Search इंडेक्स, डेटा स्रोत, इंडेक्सर/स्किलसेट किंवा व्हेक्टरायझर कॉन्फिगर करा. Search एम्बेडिंग मॉडेलला कॉल करत असल्यास, त्याची व्यवस्थापित ओळख सक्षम करा, संबंधित मॉडेल भूमिका द्या आणि त्याचे एम्बेडिंग स्किल/व्हेक्टरायझर कॉन्फिगर करा. पाहा: [एकात्मिक व्हेक्टरायझेशन](https://learn.microsoft.com/azure/search/vector-search-integrated-vectorization).

### पद्धत 3: Document Intelligence एकत्रीकरण

**वापराचे उदाहरण**: दस्तऐवज प्रक्रिया आणि विश्लेषण कार्यप्रवाह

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

## 🔧 कॉन्फिगरेशन पद्धती

### पर्यावरणीय चलांची मांडणी

दस्तऐवजीकृत AZD सेटिंग्ज वगळता, जसे की `AZURE_LOCATION`, ही **सानुकूल टेम्पलेट इनपुट नावे आहेत**. टेम्पलेट/अनुप्रयोग पॅरामीटर आणि होस्ट-वातावरण मॅपिंगद्वारे त्यांचा वापर करत नसेल तर त्यांचा परिणाम होत नाही. यासाठी: `azure-search-openai-demo`, त्याची खरी नावे वापरा, जसे की `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` आणि `AZURE_SEARCH_SERVICE_SKU` . मॉडेल क्षमता म्हणजे खाते SKU नव्हे.

**प्रोडक्शन कॉन्फिगरेशन:**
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

**विकास कॉन्फिगरेशन:**
```bash
# Cost-optimized settings for development
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set AZURE_DOCUMENT_INTELLIGENCE_SKU "F0"  # Free tier
```

### Key Vault सह सुरक्षित कॉन्फिगरेशन

स्थानिक की प्रमाणीकरण अक्षम करून Entra ID ला प्राधान्य द्या. पुढील पर्याय केवळ **जुन्या पद्धतीच्या की-प्रमाणीकरणासाठी पर्याय आहे** ज्या अनुप्रयोगांना की आवश्यक आहेत त्यांच्यासाठी: यासाठी की प्रमाणीकरण सक्षम असलेले खाते, त्याच्या होस्टला जोडलेली अनुप्रयोग ओळख आणि कार्यरत Key Vault प्रवेश/नेटवर्किंग आवश्यक आहे. की पुनर्प्राप्ती पुढील पर्यायासह वापरून `disableLocalAuth: true` की-आधारित कॉल कार्य करतील अशी अपेक्षा करू नका.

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

## उपयोजन कार्यप्रवाह

### Foundry साठी AZD एक्स्टेन्शन्स

GA कार्यप्रवाहासाठी मुख्य एक्स्टेन्शन्स एकेक करून जोडण्याऐवजी `microsoft.foundry` बंडल स्थापित करा:

```bash
# Check the core CLI, then sign in and install the GA bundle
azd version
azd auth login
azd ext install microsoft.foundry

# Verify installation and update the bundle when needed
azd ext list --installed
azd ext upgrade microsoft.foundry
```

हे बंडल agents, connections, inspector, projects, routines, skills आणि toolboxes स्थापित करते. ते पुढील `microsoft.foundry` कमांड गट जोडत नाही. गरजेनुसार मूल्यमापने, डेटासेट्स, फाइन-ट्यूनिंग आणि सानुकूल मॉडेल्स स्वतंत्रपणे स्थापित केली जातात. पुढील संदर्भ पाहा: [एक्स्टेन्शन पॅकेजिंग संदर्भ](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions).

### होस्टेड एजंट मार्गदर्शक (GA)

एक **होस्टेड एजंट** तुमचा एजंट कोड Foundry-व्यवस्थापित कॉम्प्युटवर चालवतो. या सरावात इतर धड्यांतील क्लासिक Agent Service SDK भागांऐवजी मूळ साधा Python Agent Framework Responses API नमुना वापरला आहे.

#### 1. तयारी आणि आरंभीकरण

या अभ्यासक्रमाच्या चेकआउटबाहेरील रिकामी निर्देशिका वापरा. Python 3.13 किंवा नंतरची आवृत्ती आणि सध्याचे [uv प्रकाशन](https://docs.astral.sh/uv/getting-started/installation/)स्थापित करा. स्वतंत्र uv स्थापनांमध्ये पुढील कमांड वापरता येते: `uv self update`. तरतूद करण्यापूर्वी तुमच्या सदस्यतेतील आणि प्रदेशातील [होस्टेड एजंट परवानग्या](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions), मॉडेल उपलब्धता आणि कोटा तपासा. Azure संसाधने आणि स्थानिक मॉडेल कॉलसाठी शुल्क लागते.

पुढील पायरी पूर्ण करा: `azd auth login` आणि वरील बंडल स्थापना पूर्ण करा. स्थानिक नमुना कोड पुढील गोष्ट वापरतो: `DefaultAzureCredential`; Azure CLI क्रेडेन्शियल्स वापरत असल्यास, पुढील कमांडने साइन इन करा: `az login` AZD प्रमाणेच खाते आणि टेनंट वापरून. केवळ AZD मध्ये साइन इन करणे म्हणजे Azure CLI मध्ये साइन इन करणे नव्हे.

Bash किंवा PowerShell मध्ये ही एकाच ओळीतील कमांड चालवा:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

नवीन किंवा विद्यमान Foundry प्रकल्प आणि अपेक्षित सदस्यता व प्रदेश निवडा. मॉडेल उपयोजन पुन्हा वापरण्यासाठी पुढील पर्याय जोडा: `--model-deployment <existing-deployment-name>` आरंभीकरण कमांडमध्ये **ती चालवण्यापूर्वी**, आणि विद्यमान प्रकल्प निवडा. उर्वरित कमांडसाठी तयार केलेली पुढील फाइल असलेल्या निर्देशिकेतच राहा: `azure.yaml` .

#### 2. उपयोजन व्याख्येचे पुनरावलोकन

उघडा: `azure.yaml` आणि पुढील सेटिंग्ज शोधा: [मूळ नमुना](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml):

| सेटिंग | काय तपासावे |
|---------|---------------|
| `host: azure.ai.project` आणि `deployments` | अपेक्षित Foundry प्रकल्प आणि मॉडेलचे नाव, आवृत्ती, उपयोजन SKU आणि क्षमता |
| `host: azure.ai.agent` आणि `project` | होस्टेड एजंट आणि त्याचा स्रोत असलेली निर्देशिका |
| `codeConfiguration` | Python रनटाइम आणि एंट्री पॉइंट; पुनरावलोकित नमुना पुढील गोष्टी वापरतो: `python_3_13` आणि `main.py` |
| `uses` | Foundry प्रकल्प सेवेवरील अवलंबित्व |
| `container.resources` | कोड दूरस्थपणे तयार केला जात असला तरी CPU आणि मेमरी वाटप |
| `env` | मॉडेल उपयोजन मॅपिंग आणि `PYTHONNOUSERSITE: "1"` वापरकर्त्याच्या साइटवरील पॅकेज लोडिंग अक्षम करण्यासाठी |
| `infra.provider` | `microsoft.foundry`, जे आवश्यक पायाभूत सुविधा तयार करते |

पुनरावलोकित पुढील फाइल कमिट करा: `azure.yaml` आणि एजंट कोड एकत्र. सुरुवातीस हाताने लिहिलेली पायाभूत सुविधा आवश्यक नाही; संपादनयोग्य तरतूद फाइल्स आवश्यक असतील तेव्हा पुढील प्रक्रिया वापरा: [पायाभूत सुविधा बाहेर काढणे](https://learn.microsoft.com/azure/foundry/agents/concepts/cli-infrastructure) Bicep किंवा Terraform साठी आणि पुढील गोष्ट वापरत राहा: `azd provision`. क्रेडेन्शियल्स किंवा पुढील गोष्ट कमिट करू नका: `.azure/` वातावरणाची स्थिती.

#### 3. तरतूद आणि स्थानिक चाचणी

```bash
azd provision
azd ai agent run
```

तरतुदीदरम्यान गहाळ मॉडेल उपयोजने तयार होऊ शकतात **पुन्हा वापरलेल्या प्रकल्पातही**. मॉडेल प्रॉम्प्टचे पुनरावलोकन करा आणि Global Standard किंवा Data Zone Standard सारखा उपलब्ध ऑनलाइन उपयोजन प्रकार निवडा; कोटा आणि प्रादेशिक समर्थन वेगवेगळे असतात.

स्थानिक रन अवलंबित्वे तयार करतो आणि उघडतो: **Agent Inspector**, जिथे तुम्ही विनंत्या, प्रतिसाद आणि टूल/मॉडेल क्रियाकलाप तपासू शकता. तो चालू ठेवा आणि त्याच प्रकल्प निर्देशिकेत दुसरे टर्मिनल उघडा:

```bash
azd ai agent invoke --local "Explain one benefit of keeping agent deployment settings with application code."
```

**तपासणी बिंदू:** तुम्हाला संबंधित प्रतिसाद मिळतो आणि संबंधित स्थानिक क्रियाकलाप तपासता येतो याची खात्री करा. स्थानिक अंमलबजावणीदेखील तुमच्या Azure मॉडेल उपयोजनाला कॉल करते; ही ऑफलाइन किंवा मोफत चाचणी नाही. कृत्रिम प्रॉम्प्ट वापरा आणि इन्स्पेक्टर आउटपुटमध्ये गुपिते किंवा संवेदनशील डेटा उघड करणे टाळा.

#### 4. उपयोजन आणि तुलना

पूर्ण झाल्यावर Ctrl+C वापरून स्थानिक रन थांबवा. दूरस्थ आवाहनापूर्वी प्रकल्पाची पुढील गोष्ट कॉन्फिगर करा किंवा पडताळा: [Application Insights कनेक्शन आणि ट्रेस वाचण्याचा प्रवेश](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources#connect-application-insights-for-agent-tracing).

```bash
azd deploy
azd ai agent invoke "Explain one benefit of keeping agent deployment settings with application code."
```

कोड उपयोजन मोडमध्ये AZD दूरस्थ Foundry बिल्डसाठी स्रोत अपलोड करते; या पद्धतीसाठी स्थानिक कंटेनर बिल्डची गरज नाही. उपयोजन आउटपुटमध्ये प्लेग्राउंड आणि एंडपॉइंट लिंक्स मिळतात. उपयोजित एजंटचा प्रतिसाद आणि त्याचा क्लाउड ट्रेस पडताळा; केवळ स्थानिक इन्स्पेक्टर इव्हेंट्सवरून क्लाउड ट्रेसिंग कार्य करते असे सिद्ध होत नाही.

त्यानंतरच्या बदलांसाठी समर्थित होस्टेड एजंट कॉन्फिगरेशनचे पुनरावलोकन करा: `azd deploy --preview`. लॉग स्ट्रीम करा: `azd ai agent monitor --follow`, किंवा सेटअप आणि प्रवेश समस्यांचे निदान करा: `azd ai agent doctor`. उपयोजन पूर्वावलोकन हे संपूर्ण पायाभूत सुविधा किंवा सुरक्षा पुनरावलोकन नाही.

#### 5. पुनरावृत्ती करता येणारी गुणवत्ता तपासणी जोडा

स्वतंत्रपणे प्रकाशित झालेले evaluations एक्स्टेन्शन स्थापित करा आणि नंतर मसुदा चाचणी साधनसामग्री तयार करा:

```bash
azd ext install azure.ai.evaluations
azd ai eval generate
```

एजंटच्या अपेक्षित वर्तनाचे वर्णन करा आणि निवडा: **Dataset and evaluator**, नंतर **Turn**. मूल्यमापन कॉन्फिगर करण्यापूर्वी तयार केलेल्या चाचणी प्रकरणांचे आणि गुणांकन निकषांचे पुनरावलोकन व संपादन करा; त्यात असमर्थित प्रश्नाचे प्रकरणही समाविष्ट करा:

```bash
azd ai eval init --name quality
```

पुनरावलोकित डेटासेट आणि गुणांकन निकष निवडा आणि परीक्षक मॉडेल उपयोजनाची पुष्टी करा. तपासा: `evals/azure.eval.yaml` आणि यातील त्याचा मूल्यमापन-सेवा संदर्भ: `azure.yaml`, नंतर साधनसामग्री नोंदवा आणि चालवा:

```bash
azd up
azd ai eval run start --eval quality
```

गुण आणि अयशस्वी किंवा त्रुटी आलेली प्रकरणे तपासा; पूर्ण झालेले मूल्यमापन आपोआप गुणवत्ता चाचणीत उत्तीर्ण ठरत नाही. निर्मिती आणि गुणांकनासाठीही मॉडेल शुल्क लागते. संघातील सदस्यांना बदलांची तुलना करता यावी म्हणून गोपनीय नसलेले कॉन्फिगरेशन, डेटासेट्स आणि गुणांकन निकष कमिट करा. `azd ai agent optimize` सुसंगत मूल्यमापन आधार म्हणून पुन्हा वापरू शकते, पण एखादे स्पष्टपणे उपयोजित करण्यापूर्वी उमेदवारांचे पुनरावलोकन करा. पाहा: [गुणवत्ता निकष आणि स्थलांतर](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) जुन्या प्रकल्पांसाठी आणि CI साठी.

#### 6. CI मध्ये कार्यप्रवाह पुन्हा वापरा/CD

पुढील कमांड यशस्वी झाल्यावर `azd up`, चालवा: `azd pipeline config` आणि तयार केलेल्या GitHub Actions किंवा Azure DevOps कार्यप्रवाहाचे पुनरावलोकन करा. स्थापित करा: `microsoft.foundry` रनरवर, तसेच `azure.ai.evaluations` मूल्यमापने चालवत असल्यास. तयार केलेली चेकआउट, साइन-इन आणि वातावरण सेटिंग्ज कायम ठेवा; केवळ स्थापनेने पाइपलाइनचे प्रमाणीकरण होत नाही.

प्रत्येक टप्प्यासाठी स्वतंत्र AZD वातावरण वापरा, पाइपलाइन ओळखीला आवश्यक संसाधन आणि Foundry परवानग्या द्या आणि क्रेडेन्शियल्स पाइपलाइन सीक्रेट्समध्ये ठेवा किंवा फेडरेटेड ओळख वापरा. मूल्यमापन साधनसामग्री कमिट करा आणि ओळखीला संदर्भित डेटासेट्स/इव्हॅल्युएटर्सचा प्रवेश आहे याची पडताळणी करा. पाहा: [अभ्यासक्रमातील पाइपलाइन उदाहरण](../chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration) आणि [Foundry CI/CD मार्गदर्शक](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli).

#### 7. विचारपूर्वक साफसफाई करा

यासाठी: **या वातावरणाने तयार केलेला नवीन प्रकल्प**, पुढील कमांडने सूचीबद्ध केलेल्या संसाधनांचे पुनरावलोकन करा: `azd down` पुष्टी करण्यापूर्वी: ती संसाधन गट आणि त्यातील सर्व काही हटवते.

यासाठी: **पुन्हा वापरलेला प्रकल्प**, `azd down` प्रकल्प, होस्टेड एजंट आणि इतर संसाधने तशीच ठेवते. पुढील मार्गदर्शन वापरून फक्त तुमच्या मालकीची नको असलेली संसाधने काढा: [क्विकस्टार्ट साफसफाई मार्गदर्शन](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources); एका सरावाची साफसफाई करण्यासाठी सामायिक संसाधन गट हटवू नका.

**पूर्णत्व तपासणी:** कोणती सेटिंग्ज स्थानिक आणि क्लाउड वर्तन नियंत्रित करतात ते स्पष्ट करा, स्थानिक आणि उपयोजित प्रतिसाद दाखवा, मूल्यमापन निकालाचे पुनरावलोकन करा आणि साफसफाईनंतर कोणती संसाधने उरतात ते ओळखा.

### पर्यायी: Microsoft Foundry Skill सह स्कॅफोल्डिंग

स्थापित करा: [Microsoft Foundry Skill](https://learn.microsoft.com/azure/foundry/how-to/develop/use-microsoft-foundry-skill) तुमच्या कोडिंग एजंट होस्टसाठी, नंतर स्वतंत्र रिकामे फोल्डर उघडा. त्याला कोड उपयोजन मोडमध्ये मूलभूत Python Agent Framework Responses API नमुन्याचे स्कॅफोल्ड तयार करण्यास, तयार झालेली पुढील गोष्ट स्पष्ट करण्यास सांगा: `azure.yaml`, आणि सदस्यता, प्रदेश, प्रकल्प व मॉडेल उपयोजन सुचवण्यास सांगा. मंजुरी आवश्यक ठेवा **Azure संसाधने तयार करण्यापूर्वी**, स्थानिक चाचणीची विनंती करा आणि उपयोजनापूर्वी थांबा. त्याच्या आउटपुटचे पुनरावलोकन करा आणि तयार झाल्यावरच वरील उपयोजन पायऱ्या पुढे सुरू करा.

विद्यमान प्रकल्पांसाठी, `--template`/`-t` हे अवनत `--manifest`/`-m` स्पेलिंगच्या जागी वापरले जाते; फ्लॅग बदलल्याने लेगसी मॅनिफेस्ट किंवा नेस्टेड एजंट कॉन्फिगरेशन स्थलांतरित होत नाही. [AI CLI संदर्भ](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init) पहा.

### एकाच कमांडद्वारे डिप्लॉयमेंट

```bash
# Deploy everything with one command
azd up

# Or deploy incrementally
azd provision  # Infrastructure only
azd deploy     # Application only

# For long-running AI app deployments in azd 1.23.11+
azd deploy --timeout 1800
```

### पर्यावरणानुसार डिप्लॉयमेंट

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

## मॉनिटरिंग आणि निरीक्षणक्षमता

### Application Insights एकत्रीकरण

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

यामुळे Insights संसाधनाची तरतूद होते; टेलिमेट्री इंस्ट्रुमेंटेशनची नाही. तुमचे अॅप आउटबाउंड मॉडेल-कॉल स्पॅन्स पाठवू लागल्यानंतर, Application Insights Logs मध्ये ही उदाहरणार्थ क्वेरी चालवा (फिल्टर तुमच्या प्रत्यक्ष स्पॅन नावांनुसार बदला):

```kusto
dependencies
| where target contains "openai"
| summarize RequestCount = count(), AvgDuration = avg(duration),
    SuccessRate = countif(success == true) * 100.0 / count()
  by bin(timestamp, 5m)
```

### खर्चाचे मॉनिटरिंग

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

खरा प्राप्तकर्ता वापरा आणि बिलिंग-स्कोपच्या परवानग्या तपासा. बजेट सूचना पाठवते; ती खर्चाची मर्यादा नाही.

## 🔐 सुरक्षा सर्वोत्तम पद्धती

### व्यवस्थापित ओळख कॉन्फिगरेशन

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

या एंडपॉइंटच्या तुकड्यासाठी खाजगी DNS झोन/गट, VNet लिंक्स, अॅप्लिकेशन VNet कनेक्टिव्हिटी आणि स्पष्ट सार्वजनिक-प्रवेश धोरणही आवश्यक आहे. केवळ खाजगी एंडपॉइंट तयार केल्याने सार्वजनिक प्रवेश अक्षम होत नाही.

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

## कार्यप्रदर्शन ऑप्टिमायझेशन

### कॅशिंग धोरणे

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

Azure Cache for Redis Basic/Standard/Premium हे [निवृत्तीच्या मार्गावर](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq) आहे; नवीन डिप्लॉयमेंटसाठी Azure Managed Redis वापरा आणि त्याच्या सध्याच्या टेम्पलेट/प्रमाणीकरण मार्गदर्शनाचे अनुसरण करा. कॅश केलेले AI प्रतिसाद अधिकृतता, मॉडेल/सूचना आणि डेटा आवृत्तीनुसार मर्यादित करा व कालबाह्यता ठेवा; केवळ क्वेरी मजकुराच्या आधारे खाजगी प्रतिसाद कधीही सामायिक करू नका.

### ऑटो-स्केलिंग कॉन्फिगरेशन

**अपूर्ण संसाधन:** व्यवस्थापित पर्यावरण, कंटेनर इमेज आणि संसाधन मर्यादा असलेल्या संपूर्ण Container App मध्ये या स्केल/इनग्रेस सेटिंग्ज एकत्र करा. अधिक रेप्लिका असल्याने मॉडेल कोटा वाढत नाही.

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

## सामान्य समस्यांचे निवारण

### समस्या 1: OpenAI कोटा संपला

**लक्षणे:**
- कोटासंबंधी त्रुटींमुळे डिप्लॉयमेंट अयशस्वी होते
- अॅप्लिकेशन लॉगमध्ये 429 त्रुटी

**उपाय:**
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

वरील क्षमता व्हेरिएबल फक्त ते वापरण्यासाठी जोडलेल्या कस्टम टेम्पलेटलाच लागू होते. RAG नमुन्यासाठी `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` वापरा. विद्यमान संसाधने जागेवर हलवण्यासाठी `AZURE_LOCATION` बदलू नका; नवीन प्रदेशासाठी वेगळे पर्यावरण तयार करा आणि स्थलांतर/साफसफाईचे नियोजन करा.

### समस्या 2: प्रमाणीकरण अयशस्वी

**लक्षणे:**
- AI सेवांना कॉल करताना 401/403 त्रुटी
- "प्रवेश नाकारला" असे संदेश

**उपाय:**
```bash
# Verify role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Check managed identity configuration
az containerapp identity show --name YOUR_APP --resource-group YOUR_RG

# Validate Key Vault access
az keyvault secret show --vault-name YOUR_KV --name openai-api-key --query id -o tsv
```

### समस्या 3: मॉडेल डिप्लॉयमेंटच्या समस्या

**लक्षणे:**
- डिप्लॉयमेंटमध्ये मॉडेल उपलब्ध नाहीत
- विशिष्ट मॉडेल आवृत्त्या अयशस्वी होतात

**उपाय:**
```bash
# List available models by region
az cognitiveservices model list --location eastus

# Update model version in bicep template
# Check model capacity requirements
```

## उदाहरण टेम्पलेट्स

हे पर्याय आहेत, क्रमाने चालवायच्या कमांड नाहीत. प्रत्येकाची सुरुवात वेगळ्या रिकाम्या डिरेक्टरीत करा. स्पष्ट `.` डेस्टिनेशनमुळे इनिशियलायझेशन सध्याच्या डिरेक्टरीत होते; अन्यथा सध्याचा AZD तुमच्या शेलची कार्यरत डिरेक्टरी न बदलता टेम्पलेटच्या नावाची उपडिरेक्टरी तयार करू शकतो.

### RAG चॅट अॅप्लिकेशन (Python)

**रिपॉझिटरी**: [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo)

**सेवा**: Azure OpenAI + Azure AI Search + Azure Container Apps + Azure Blob Storage

**वर्णन**: Azure AI Search पुनर्प्राप्तीसह, तुमच्या दस्तऐवजांवरील प्रश्नांसाठीचे RAG चॅट संदर्भ अॅप्लिकेशन. वापरण्यापूर्वी सध्याच्या नमुन्यातील समर्थित मॉडेल्स, ऐच्छिक वैशिष्ट्ये, खर्चविषयक मार्गदर्शन आणि उत्पादनासाठीची मजबुतीकरणे तपासा; नमुना डिप्लॉय केल्याने अॅप्लिकेशन उत्पादनासाठी तयार होत नाही.

**त्वरित सुरुवात**:
```bash
azd init --template azure-search-openai-demo .
azd up
```

### RAG चॅट अॅप्लिकेशन (.NET)

**रिपॉझिटरी**: [azure-search-openai-demo-csharp](https://github.com/Azure-Samples/azure-search-openai-demo-csharp)

**सेवा**: Azure OpenAI + Azure AI Search + Azure Container Apps + Semantic Kernel

**वर्णन**: Python RAG चॅट नमुन्याची समतुल्य .NET/C# आवृत्ती. ASP.NET Core Minimal API आणि Blazor WebAssembly फ्रंटएंडसह तयार केलेली. यात व्हॉइस चॅट, GPT-4o-mini व्हिजन समर्थन आणि सहचर .NET MAUI Blazor Hybrid डेस्कटॉप/मोबाइल क्लायंटचा समावेश आहे.

**त्वरित सुरुवात**:
```bash
azd init --template azure-search-openai-demo-csharp .
azd up
```

### RAG चॅट अॅप्लिकेशन (Java)

**रिपॉझिटरी**: [azure-search-openai-demo-java](https://github.com/Azure-Samples/azure-search-openai-demo-java)

**सेवा**: Azure OpenAI + Azure AI Search + Azure Container Apps / AKS + Langchain4J + Azure Cosmos DB

**वर्णन**: AI ऑर्केस्ट्रेशनसाठी Langchain4J वापरणारा RAG चॅट नमुन्याचा Java प्रकार. मायक्रोसर्व्हिस इव्हेंट-चालित आर्किटेक्चर, विविध शोध धोरणे (मजकूर, व्हेक्टर, हायब्रिड), Azure Document Intelligence वापरून दस्तऐवज अपलोड आणि Azure Container Apps किंवा Azure Kubernetes Service यांपैकी कोणत्याहीवर डिप्लॉयमेंट यांना समर्थन देतो.

**त्वरित सुरुवात**:
```bash
azd init --template azure-search-openai-demo-java .
azd up
```

### Microsoft Foundry सह एंटरप्राइझ रिटेल कोपायलट

**रिपॉझिटरी**: [contoso-chat](https://github.com/Azure-Samples/contoso-chat)

**सेवा**: Azure OpenAI + Microsoft Foundry + Prompty + Azure AI Search + Azure Container Apps + Azure Cosmos DB

**वर्णन**: Microsoft Foundry आणि Prompty वापरणारा सुरुवातीपासून शेवटपर्यंतचा रिटेल RAG कोपायलट. Contoso Outdoor रिटेलरचा चॅटबॉट उत्पादन सूची आणि ग्राहक ऑर्डर डेटावर आधारित उत्तरे देतो. संपूर्ण GenAIOps कार्यप्रवाहाचे प्रात्यक्षिक — Prompty सह प्रोटोटाइप तयार करा, AI-सहाय्यित मूल्यांकनकर्त्यांद्वारे मूल्यांकन करा आणि AZD द्वारे Container Apps वर डिप्लॉय करा.

**त्वरित सुरुवात**:
```bash
azd init --template contoso-chat .
azd up
```

### सर्जनशील लेखनासाठी बहु-एजंट अॅप्लिकेशन

**रिपॉझिटरी**: [contoso-creative-writer](https://github.com/Azure-Samples/contoso-creative-writer)

**सेवा**: Azure OpenAI + Azure AI Agent Service + Bing Grounding + Azure AI Search + Azure Container Apps

**वर्णन**: Prompty सह AI एजंट ऑर्केस्ट्रेशनचे प्रात्यक्षिक करणारा बहु-एजंट नमुना. यात संशोधन एजंट (Azure AI Agent Service मधील Bing Grounding), उत्पादन एजंट (Azure AI Search), लेखक एजंट आणि संपादक एजंट वापरून एकत्रितपणे चांगले संशोधन केलेले लेख तयार केले जातात. GitHub Actions मध्ये मूल्यांकनासह CI/CD समाविष्ट आहे.

**त्वरित सुरुवात**:
```bash
azd init --template contoso-creative-writer .
azd up
```

### सर्व्हरलेस RAG चॅट (JavaScript/TypeScript)

**रिपॉझिटरी**: [serverless-chat-langchainjs](https://github.com/Azure-Samples/serverless-chat-langchainjs)

**सेवा**: Azure OpenAI + Azure Functions + Azure Static Web Apps + Azure Cosmos DB for NoSQL + LangChain.js

**वर्णन**: API साठी Azure Functions आणि होस्टिंगसाठी Azure Static Web Apps वापरणारा LangChain.js-आधारित पूर्णपणे सर्व्हरलेस RAG चॅटबॉट. Azure Cosmos DB चा वापर व्हेक्टर स्टोअर आणि चॅट इतिहास डेटाबेस या दोन्ही रूपांत करतो. शून्य खर्चाच्या चाचणीसाठी Ollama सह स्थानिक विकासाला समर्थन देतो.

**त्वरित सुरुवात**:
```bash
azd init --template serverless-chat-langchainjs .
azd up
```

### तुमच्या डेटासह चॅट सोल्यूशन अॅक्सिलरेटर

**रिपॉझिटरी**: [chat-with-your-data-solution-accelerator](https://github.com/Azure-Samples/chat-with-your-data-solution-accelerator)

**सेवा**: Microsoft Foundry + Azure Container Apps (वेब/API/इंजेशन) + Cosmos DB सह Azure AI Search, किंवा pgvector सह PostgreSQL

**वर्णन**: संदर्भांसह दस्तऐवजांवर आधारित चॅट अॅक्सिलरेटर. सध्याचा नमुना React फ्रंटएंड, FastAPI बॅकएंड आणि Functions इंजेशन वर्कर Container Apps वर होस्ट करतो; ऑर्केस्ट्रेटरचे पर्याय Agent Framework आणि LangGraph आहेत. डेटाबेस/पुनर्प्राप्तीचे पर्याय डिप्लॉयमेंटवेळी निवडले जातात. ही सुरुवात करण्यासाठीची पायरी आहे, पूर्णपणे तयार उत्पादन प्रणाली नाही; जुन्या App Service, Semantic Kernel किंवा Prompt Flow प्रकारांना सध्याचे डीफॉल्ट समजू नका.

**त्वरित सुरुवात**:
```bash
azd init --template chat-with-your-data-solution-accelerator .
azd up
```

### AI ट्रॅव्हल एजंट्स — बहु-एजंट MCP ऑर्केस्ट्रेशन

**रिपॉझिटरी**: [azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents)

**सेवा**: Azure OpenAI + Microsoft Foundry + Azure Container Apps + MCP Servers (.NET, Python, Java, TypeScript)

**वर्णन**: तीन फ्रेमवर्क्स (LangChain.js, LlamaIndex.TS आणि Microsoft Agent Framework) वापरून बहु-एजंट AI ऑर्केस्ट्रेशनसाठी संदर्भ अॅप्लिकेशन. यात OpenTelemetry मॉनिटरिंगसह सर्व्हरलेस Azure Container Apps म्हणून डिप्लॉय केलेले, चार भाषांतील MCP (Model Context Protocol) सर्व्हर्स आहेत.

**त्वरित सुरुवात**:
```bash
azd init --template azure-ai-travel-agents .
azd up
```

> **अधिक टेम्पलेट्स पाहा**: विविध भाषा आणि परिस्थितींसाठी सध्या उपलब्ध असलेले टेम्पलेट्स पाहण्यासाठी [Awesome AZD AI Template Gallery](https://azure.github.io/awesome-azd/?tags=ai) ला भेट द्या. लिंक केलेले प्रत्येक उदाहरण हे बाह्य रिपॉझिटरी आहे, या कोर्ससोबत दिलेले स्थानिक उदाहरण नाही; डिप्लॉय करण्यापूर्वी त्याच्या सध्याच्या पूर्वअटी आणि उत्पादनविषयक मार्गदर्शन तपासा.

## पुढील पायऱ्या

1. **उदाहरणे वापरून पाहा**: तुमच्या वापराच्या परिस्थितीशी जुळणाऱ्या पूर्वनिर्मित टेम्पलेटपासून सुरुवात करा
2. **तुमच्या गरजांनुसार सानुकूलित करा**: इन्फ्रास्ट्रक्चर आणि अॅप्लिकेशन कोडमध्ये बदल करा
3. **मॉनिटरिंग जोडा**: सर्वसमावेशक निरीक्षणक्षमता लागू करा
4. **खर्च ऑप्टिमाइझ करा**: तुमच्या बजेटनुसार कॉन्फिगरेशन अचूक करा
5. **तुमचे डिप्लॉयमेंट सुरक्षित करा**: एंटरप्राइझ सुरक्षा पद्धती लागू करा
6. **उत्पादनासाठी स्केल करा**: बहु-प्रदेशीय आणि उच्च-उपलब्धता वैशिष्ट्ये जोडा

## 🎯 प्रत्यक्ष सराव

### सराव 1: Microsoft Foundry Models चॅट अॅप डिप्लॉय करा (30 मिनिटे)
**उद्दिष्ट**: AI चॅट संदर्भ अॅप्लिकेशन डिप्लॉय करा आणि त्याची चाचणी करा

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

**यशाचे निकष:**
- [ ] कोटाच्या त्रुटींशिवाय डिप्लॉयमेंट पूर्ण होते
- [ ] ब्राउझरमध्ये चॅट इंटरफेस वापरता येतो
- [ ] प्रश्न विचारता येतात आणि AI-आधारित उत्तरे मिळतात
- [ ] Application Insights मध्ये टेलिमेट्री डेटा दिसतो
- [ ] संसाधने यशस्वीरित्या साफ केली आहेत

**खर्च:** डिप्लॉय करण्यापूर्वी नमुन्याचे सध्याचे खर्च मार्गदर्शक आणि निवडलेले SKU तपासा. संसाधने हटवेपर्यंत बिलिंग सुरू राहते; प्रत्येक कॉन्फिगरेशनला लागू होईल असा निश्चित 30-मिनिटांचा अंदाज नाही.

### सराव 2: बहु-मॉडेल डिप्लॉयमेंट कॉन्फिगर करा (45 मिनिटे)
**उद्दिष्ट**: वेगवेगळ्या कॉन्फिगरेशनसह अनेक AI मॉडेल्स डिप्लॉय करा

**सुरुवातीची स्थिती:** विद्यमान Azure OpenAI खाते आणि या फाइलला कॉल करू शकणारे AZD संसाधन-गट मॉड्यूल. तुमच्या एडिटरचा वापर करून खालील मजकुरासह `infra/ai-models.bicep` तयार करा. ते `infra/` अंतर्गत आहे एवढ्याने ते आपोआप डिप्लॉय होत नाही.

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

खाते धारण करणाऱ्या संसाधन-गट-स्कोप असलेल्या मॉड्यूलमधून, मॉड्यूल इन्व्होकेशन जोडा (सिम्बॉलचे नाव तुमच्या प्रत्यक्ष खात्यानुसार बदला):

```bicep
module additionalModels 'ai-models.bicep' = {
  name: 'additional-models'
  params: {
    openAiAccountName: openAIAccount.name
  }
}
```

दोन्ही मॉड्यूलमध्ये तीच डिप्लॉयमेंट घोषित करू नका. AZD एंट्री पॉइंट सबस्क्रिप्शन-स्कोपचा असल्यास, त्याच्या संसाधन-गट-स्कोप असलेल्या चाइल्ड मॉड्यूलमधून याला कॉल करा आणि रिलेटिव्ह पाथ समायोजित करा. त्या समावेशक मॉड्यूलची `az bicep build --file <path-to-containing-module>` वापरून बिल्ड करा, त्यानंतर:

```bash
azd provision
az cognitiveservices account deployment list \
  --name YOUR_OPENAI_ACCOUNT --resource-group YOUR_RG \
  --query "[].{deployment:name,model:properties.model.name,version:properties.model.version,capacity:sku.capacity}" -o table
```

**यशाचे निकष:**
- [ ] अनेक मॉडेल्स यशस्वीरित्या डिप्लॉय झाली
- [ ] वेगवेगळ्या क्षमता सेटिंग्ज लागू झाल्या
- [ ] API द्वारे मॉडेल्स उपलब्ध आहेत
- [ ] अॅप्लिकेशनमधून दोन्ही मॉडेल्सना कॉल करता येतो

### सराव 3: खर्चाचे मॉनिटरिंग लागू करा (20 मिनिटे)
**उद्दिष्ट**: बजेट सूचना आणि खर्चाचा मागोवा सेट करा

**सुरुवातीची स्थिती:** वरील बजेट पद्धत आणि संसाधन-गट-स्कोप असलेले इन्फ्रास्ट्रक्चर मॉड्यूल. तुमच्या एडिटरचा वापर करून हे संसाधन जोडा; तुमच्या पॅरामीटर मॅपिंगमधून `budgetStartDate` पास करा (आधीच घोषित असल्यास पॅरामीटरची पुनरावृत्ती करू नका). प्राप्तकर्ता बदला आणि तुमच्याकडे बजेट लिहिण्याचा प्रवेश असल्याची खात्री करा.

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

अपेक्षित: प्रतिसादात `amount: 200`, दोन्ही मर्यादा आणि तुमचा प्राप्तकर्ता असतो. प्रत्यक्ष शुल्कांसाठी पोर्टलमधील Cost Management तपासा; खर्चाचा डेटा उशिराने उपलब्ध होतो आणि छोट्या सरावादरम्यान सूचना येईलच असे नाही.

**यशाचे निकष:**
- [ ] Azure मध्ये बजेट सूचना तयार झाली
- [ ] ईमेल सूचना कॉन्फिगर केल्या
- [ ] Azure Portal मध्ये खर्चाचा डेटा पाहता येतो
- [ ] बजेट मर्यादा योग्यरीत्या सेट केल्या

## 💡 वारंवार विचारले जाणारे प्रश्न

<details>
<summary><strong>विकासादरम्यान Microsoft Foundry Models चा खर्च कसा कमी करू?</strong></summary>

1. **किंमत तपासा**: Azure OpenAI मॉडेल्ससाठी दरमहा 50,000 टोकनची सार्वत्रिक मोफत मर्यादा नाही
2. **क्षमता योग्य आकाराची ठेवा**: या Standard मजकूर मॉडेल्ससाठी क्षमता `10` साधारणपणे 10 TPM नव्हे, तर 10,000 TPM दर्शवते. हा दर-मर्यादा कमी केल्याने प्रति-टोकन किमती कमी होत नाहीत
3. **azd down वापरा**: सक्रियपणे विकास करत नसताना तात्पुरती संसाधने हटवा (हे डिअलोकेशन नाही)
4. **प्रतिसाद कॅश करा**: वारंवार येणाऱ्या क्वेरींसाठी Redis कॅश लागू करा
5. **प्रॉम्प्ट इंजिनिअरिंग वापरा**: कार्यक्षम प्रॉम्प्टसह टोकनचा वापर कमी करा

```bash
# Development configuration
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
azd provision
# Caching requires application code and infrastructure; no universal AZD toggle.
```
</details>

<details>
<summary><strong>Microsoft Foundry Models आणि OpenAI API यांच्यात काय फरक आहे?</strong></summary>

**Microsoft Foundry Models**:
- एंटरप्राइझ सुरक्षा आणि अनुपालन
- खाजगी नेटवर्क एकत्रीकरण
- SLA हमी
- व्यवस्थापित ओळख प्रमाणीकरण
- अधिक कोटा उपलब्ध

**OpenAI API**: स्वतंत्र प्रदाता/API सेवा असून, तिची स्वतःची मॉडेल उपलब्धता, किंमत, प्रमाणीकरण आणि एंटरप्राइझ कनेक्टिव्हिटीचे पर्याय आहेत. सध्याच्या सेवांची तुलना करा; ती केवळ सार्वजनिक इंटरनेटवरच उपलब्ध आहे किंवा तिच्याकडे नेहमीच सर्वप्रथम मॉडेल्स येतात असे गृहीत धरू नका.

तुमच्या संस्थेच्या गरजांनुसार निवडा; या कोर्समधील Azure-विशिष्ट व्यवस्थापित ओळख आणि खाजगी-लिंकची उदाहरणे Azure-होस्ट केलेल्या सेवांना लागू होतात, Foundry कॅटलॉगमधील प्रत्येक मॉडेल/प्रदात्याला नाही.
</details>

<details>
<summary><strong>Microsoft Foundry Models चा कोटा संपल्याच्या त्रुटी कशा हाताळू?</strong></summary>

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
<summary><strong>Microsoft Foundry Models सोबत माझा स्वतःचा डेटा वापरू शकतो का?</strong></summary>

होय! RAG (Retrieval Augmented Generation) साठी **Azure AI Search** वापरा:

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

[azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) टेम्पलेट पहा.
</details>

<details>
<summary><strong>मी AI मॉडेल एंडपॉइंट्स सुरक्षित कसे करू?</strong></summary>

**सर्वोत्तम पद्धती**:
1. Managed Identity वापरा (API की वापरू नका)
2. Private Endpoints सक्षम करा
3. नेटवर्क सुरक्षा गट कॉन्फिगर करा
4. विनंती दर मर्यादित करा
5. गुपितांसाठी Azure Key Vault वापरा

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

## समुदाय आणि समर्थन

- **Microsoft Foundry Discord**: [#Azure चॅनेल](https://discord.gg/microsoft-azure)
- **AZD GitHub**: [समस्या आणि चर्चा](https://github.com/Azure/azure-dev)
- **Microsoft Learn**: [अधिकृत दस्तऐवजीकरण](https://learn.microsoft.com/azure/ai-studio/)
- **Agent Skills**: [skills.sh वरील Microsoft Foundry कौशल्य](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry) - `npx skills add microsoft/github-copilot-for-azure` वापरून तुमच्या एडिटरमध्ये Azure + Foundry एजंट कौशल्ये इंस्टॉल करा

---

**प्रकरण नेव्हिगेशन:**
- **📚 अभ्यासक्रमाचे मुख्य पृष्ठ**: [नवशिक्यांसाठी AZD](../../README.md)
- **📖 सध्याचे प्रकरण**: प्रकरण 2 - AI-केंद्रित विकास
- **⬅️ मागील प्रकरण**: [प्रकरण 1: तुमचा पहिला प्रकल्प](../chapter-01-foundation/first-project.md)
- **➡️ पुढे**: [AI एजंट्स](agents.md)
- **🚀 पुढील प्रकरण**: [प्रकरण 3: कॉन्फिगरेशन](../chapter-03-configuration/configuration.md)

**मदत हवी आहे?** आमच्या समुदाय चर्चांमध्ये सहभागी व्हा किंवा रिपॉझिटरीमध्ये समस्या नोंदवा. Azure AI + AZD समुदाय तुम्हाला यशस्वी होण्यासाठी मदत करायला येथे आहे!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->