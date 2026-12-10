# AZD உடன் Microsoft Foundry ஒருங்கிணைப்பு

**அத்தியாய வழிசெலுத்தல்:**
- **📚 பாடநெறி முகப்பு**: [தொடக்கநிலையினருக்கான AZD](../../README.md)
- **📖 தற்போதைய அத்தியாயம்**: அத்தியாயம் 2 - AI-முதன்மை மேம்பாடு
- **⬅முந்தைய அத்தியாயம்**: [அத்தியாயம் 1: உங்கள் முதல் திட்டம்](../chapter-01-foundation/first-project.md)
- **➡அடுத்து**: [AI முகவர்கள்](agents.md)
- **🚀 அடுத்த அத்தியாயம்**: [அத்தியாயம் 3: உள்ளமைவு](../chapter-03-configuration/configuration.md)

## மேலோட்டம்

இந்த வழிகாட்டி, நெறிப்படுத்தப்பட்ட AI பயன்பாட்டு வரிசைப்படுத்தல்களுக்காக Azure Developer CLI உடன் Microsoft Foundry சேவைகளை ஒருங்கிணைப்பது எப்படி என்பதை விளக்குகிறது (AZD) ஐப் பயன்படுத்தி. AI பயன்பாடுகளை உருவாக்கவும், வரிசைப்படுத்தவும், நிர்வகிக்கவும் Microsoft Foundry முழுமையான தளத்தை வழங்குகிறது; அதேவேளை, உள்கட்டமைப்பு மற்றும் வரிசைப்படுத்தல் செயல்முறையை AZD எளிதாக்குகிறது.

## Microsoft Foundry என்றால் என்ன?

AI மேம்பாட்டிற்கான Microsoft-இன் ஒருங்கிணைந்த தளமான Microsoft Foundry பின்வருவனவற்றை உள்ளடக்கியது:

- **மாதிரி பட்டியல்**: அதிநவீன AI மாதிரிகளுக்கான அணுகல்
- **Prompt Flow**: AI பணிப்பாய்வுகளுக்கான காட்சிவழி வடிவமைப்பி
- **Microsoft Foundry Portal**: AI பயன்பாடுகளுக்கான ஒருங்கிணைந்த மேம்பாட்டுச் சூழல்
- **வரிசைப்படுத்தல் விருப்பங்கள்**: பல ஹோஸ்டிங் மற்றும் அளவாக்க விருப்பங்கள்
- **பாதுகாப்பும் நம்பகத்தன்மையும்**: உள்ளமைக்கப்பட்ட பொறுப்புள்ள AI அம்சங்கள்

## AZD + Microsoft Foundry: இணைந்தால் சிறந்தது

| அம்சம் | Microsoft Foundry | AZD ஒருங்கிணைப்பின் பயன் |
|---------|-----------------|------------------------|
| **மாதிரி வரிசைப்படுத்தல்** | போர்டல் வழி கைமுறை வரிசைப்படுத்தல் | தானியங்கியான, மீண்டும் செய்யக்கூடிய வரிசைப்படுத்தல்கள் |
| **உள்கட்டமைப்பு** | திட்டம் மற்றும் வள உள்ளமைவு | இதிலிருந்து தொடங்கவும் `azure.yaml`; தேவைப்பட்டால் Bicep அல்லது Terraform-க்கு மாற்றவும் |
| **சூழல் மேலாண்மை** | ஒற்றைச் சூழலை மையமாகக் கொண்டது | பல சூழல்கள் (மேம்பாடு/சோதனைச் சூழல்/உற்பத்தி) |
| **CI/CD ஒருங்கிணைப்பு** | வரிசைப்படுத்தல் மற்றும் மதிப்பீட்டுச் சேவைகள் | GitHub Actions அல்லது Azure DevOps-இல் உள்ளமைவை மீண்டும் பயன்படுத்தவும் |
| **செலவு மேலாண்மை** | அடிப்படைக் கண்காணிப்பு | சூழலுக்கேற்ற செலவு மேம்படுத்தல் |

## முன்தேவைகள்

- பொருத்தமான அனுமதிகளைக் கொண்ட Azure சந்தா
- GA Foundry பணிப்பாய்வுக்கு Azure Developer CLI 1.37.0 அல்லது அதற்குப் பிந்தைய பதிப்பு
- Microsoft Foundry Models சேவைகளுக்கான அணுகல்
- Microsoft Foundry பற்றிய அடிப்படைப் பரிச்சயம்

> **Foundry GA புதுப்பிப்பு (2026-11-09):** இந்த `microsoft.foundry` நீட்டிப்புத் தொகுப்பு பதிப்பு 1.0-ஐ எட்டி, பொதுப் பயன்பாட்டுக்கு வந்தது [நவம்பர் 5, 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). கீழேயுள்ள வழிகாட்டல் அந்த அறிவிப்பையும் இணைக்கப்பட்ட Microsoft Learn விரைவு தொடக்கத்தையும் பின்பற்றுகிறது. இது ஆவண மதிப்பாய்வே தவிர, நேரடி வரிசைப்படுத்தல் சரிபார்ப்பு அல்ல. விருப்ப முன்னோட்ட அம்சங்களும் தனித்தனியாக வெளியிடப்படும் நீட்டிப்புகளும் அவற்றின் சொந்த வெளியீட்டு நிலையைத் தக்கவைத்துக் கொள்கின்றன.

**கற்றல் விளைவுகள்:** GA தொகுப்பை நிறுவி, ஒரு முகவரை மதிப்பாய்வு செய்து, அதன் `azure.yaml`ஐ ஒப்பிட்டு, மதிப்பீடு, CI/CD மற்றும் வளங்களை நீக்கும் வரம்புகளை விளக்கவும். முகவரை படிப்படியாக வரிசைப்படுத்த, [ஹோஸ்ட் செய்யப்பட்ட முகவர் வழிகாட்டலுக்குச் செல்லவும்](#hosted-agent-walkthrough-ga). கீழே உள்ள வளத் துணுக்குகள் பிற ஒருங்கிணைப்பு முறைகளை உள்ளடக்குகின்றன.

## முக்கிய ஒருங்கிணைப்பு முறைகள்

**எடுத்துக்காட்டுகளின் வரம்பு:** கீழே உள்ள Bicep, முழுமையான வரிசைப்படுத்தக்கூடிய வார்ப்புரு அல்ல; விளக்கத்திற்கான வளத் துணுக்குகளைக் கொண்டுள்ளது. இதில் இடம்பெறும் வார்ப்புரு பெயர்கள், `location`குறிப்பிடப்பட்ட வளங்கள், அடையாளங்கள், வெளியீடுகள் மற்றும் பயன்பாட்டு ஹோஸ்டிங்கை வரையறுக்க வேண்டும். இயக்கக்கூடிய தொடக்கத்திற்காக இணைக்கப்பட்ட மாதிரியைப் பயன்படுத்தவும். Bash எடுத்துக்காட்டுகளுக்கு, `azd auth login`.

### க்கு தனியாக Azure CLI அங்கீகாரம் தேவை.

**முறை 1: Microsoft Foundry Models ஒருங்கிணைப்பு**: பயன்பாட்டு நோக்கம்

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

**Microsoft Foundry-இல் Azure OpenAI மாதிரிகளுடன் அரட்டை பயன்பாடுகளை வரிசைப்படுத்துதல் (உள்கட்டமைப்பு):**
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

main.bicep `Cognitive Services OpenAI User` அழைப்பாளருக்கு இணைக்கப்பட்ட நிர்வகிக்கப்பட்ட அடையாளமும்/கணக்கு வரம்பில் தேவை; விசைகளை முடக்குவது அணுகலை வழங்காது. வரிசைப்படுத்துவதற்கு முன் பகுதி/மாதிரி

### SKU கிடைப்புத்தன்மை மற்றும் ஒதுக்கீட்டைச் சரிபார்க்கவும்.

**முறை 2: AI Search + RAG ஒருங்கிணைப்பு**: பயன்பாட்டு நோக்கம் (மீட்டெடுப்பு-மேம்படுத்தப்பட்ட உருவாக்க) பயன்பாடுகளை வரிசைப்படுத்துதல்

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

RAG `Microsoft.Search/searchServices/dataConnections` இந்த ஒருங்கிணைப்புக்கு ARM வளம் இல்லை. ஆதரிக்கப்படும் Search தரவுத் தள API-கள் வழியாக Search குறியீடு, தரவு மூலம், குறியீட்டாக்கி/திறன்தொகுப்பு அல்லது வெக்டரைசரை உள்ளமைக்கவும். Search உட்பொதிப்பு மாதிரியை அழைத்தால், அதன் நிர்வகிக்கப்பட்ட அடையாளத்தை இயக்கி, தொடர்புடைய மாதிரிப் பங்கை வழங்கி, அதன் உட்பொதிப்புத் திறனை உள்ளமைக்கவும்/வெக்டரைசர். பார்க்கவும்: [ஒருங்கிணைந்த வெக்டரைசேஷன்](https://learn.microsoft.com/azure/search/vector-search-integrated-vectorization).

### முறை 3: Document Intelligence ஒருங்கிணைப்பு

**பயன்பாட்டு நோக்கம்**: ஆவணச் செயலாக்கம் மற்றும் பகுப்பாய்வுப் பணிப்பாய்வுகள்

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

## 🔧 உள்ளமைவு முறைகள்

### சூழல் மாறிகள் அமைத்தல்

ஆவணப்படுத்தப்பட்ட AZD அமைப்புகளைத் தவிர, எடுத்துக்காட்டாக `AZURE_LOCATION`, இவை **தனிப்பயன் வார்ப்புரு உள்ளீட்டுப் பெயர்கள்**. வார்ப்புரு/அவற்றை அளவுரு மற்றும் ஹோஸ்ட் சூழல் வரைபடங்கள் வழியாகப் பயன்படுத்தாவிட்டால், அவை எந்த விளைவையும் ஏற்படுத்தாது. இதற்கு `azure-search-openai-demo`, அதற்குரிய உண்மையான பெயர்களான `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` மற்றும் `AZURE_SEARCH_SERVICE_SKU` ஆகியவற்றைப் பயன்படுத்தவும். மாதிரித் திறன் என்பது கணக்கு SKU அல்ல.

**உற்பத்திச் சூழல் உள்ளமைவு:**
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

**மேம்பாட்டுச் சூழல் உள்ளமைவு:**
```bash
# Cost-optimized settings for development
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set AZURE_DOCUMENT_INTELLIGENCE_SKU "F0"  # Free tier
```

### Key Vault உடன் பாதுகாப்பான உள்ளமைவு

உள்ளூர் விசை அங்கீகாரத்தை முடக்கி Entra ID-ஐ முன்னுரிமையாகப் பயன்படுத்தவும். பின்வருவது ஒரு **மரபுவழி விசை-அங்கீகார மாற்று வழி** விசைகள் தேவைப்படும் பயன்பாடுகளுக்கு: இதற்கு விசை அங்கீகாரம் இயக்கப்பட்ட கணக்கு, அதன் ஹோஸ்டுடன் இணைக்கப்பட்ட பயன்பாட்டு அடையாளம், மேலும் செயல்படும் Key Vault அணுகல்/நெட்வொர்க்கிங் தேவை. விசை மீட்டெடுப்பை `disableLocalAuth: true` உடன் இணைத்துப் பயன்படுத்தினால், விசை அடிப்படையிலான அழைப்புகள் செயல்படும் என எதிர்பார்க்க வேண்டாம்.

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

## வரிசைப்படுத்தல் பணிப்பாய்வுகள்

### Foundry-க்கான AZD நீட்டிப்புகள்

GA பணிப்பாய்வுக்கு, முக்கிய நீட்டிப்புகளைத் தனித்தனியாக நிறுவுவதற்குப் பதிலாக `microsoft.foundry` தொகுப்பை நிறுவவும்:

```bash
# Check the core CLI, then sign in and install the GA bundle
azd version
azd auth login
azd ext install microsoft.foundry

# Verify installation and update the bundle when needed
azd ext list --installed
azd ext upgrade microsoft.foundry
```

இந்தத் தொகுப்பு agents, connections, inspector, projects, routines, skills, toolboxes ஆகியவற்றை நிறுவுகிறது. இது `microsoft.foundry` கட்டளைத் தொகுப்பைச் சேர்ப்பதில்லை. தேவையானபோது Evaluations, datasets, fine-tuning, custom models ஆகியவற்றைத் தனியாக நிறுவவும். பார்க்கவும்: [நீட்டிப்புத் தொகுப்பாக்கக் குறிப்பு](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions).

### ஹோஸ்ட் செய்யப்பட்ட முகவர் வழிகாட்டல் (GA)

ஒரு **ஹோஸ்ட் செய்யப்பட்ட முகவர்** Foundry நிர்வகிக்கும் கணினி வளங்களில் உங்கள் முகவர் குறியீட்டை இயக்குகிறது. இந்தப் பயிற்சி, மற்ற பாடங்களில் உள்ள classic Agent Service SDK துணுக்குகளை அல்ல; upstream basic Python Agent Framework Responses API மாதிரியைப் பயன்படுத்துகிறது.

#### 1. தயார் செய்து தொடங்குதல்

இந்தப் பாடநெறி checkout-க்கு வெளியே உள்ள காலியான கோப்பகத்தைப் பயன்படுத்தவும். Python 3.13 அல்லது அதற்குப் பிந்தைய பதிப்பையும் தற்போதைய [uv வெளியீட்டையும்](https://docs.astral.sh/uv/getting-started/installation/)நிறுவவும். தனித்த uv நிறுவல்களில் `uv self update`ஐப் பயன்படுத்தலாம். வளங்களை உருவாக்குவதற்கு முன், உங்கள் சந்தா மற்றும் பகுதியில் [ஹோஸ்ட் செய்யப்பட்ட முகவர் அனுமதிகள்](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions), மாதிரி கிடைப்புத்தன்மை மற்றும் ஒதுக்கீட்டைச் சரிபார்க்கவும். Azure வளங்களுக்கும் உள்ளூர் மாதிரி அழைப்புகளுக்கும் கட்டணம் விதிக்கப்படும்.

மேலே உள்ள `azd auth login` மற்றும் தொகுப்பு நிறுவலை முடிக்கவும். உள்ளூர் மாதிரிக் குறியீடு `DefaultAzureCredential`ஐப் பயன்படுத்துகிறது; Azure CLI சான்றுகளைப் பயன்படுத்தினால், `az login` ஐப் பயன்படுத்தி AZD-க்கும் பயன்படுத்தும் அதே கணக்கு மற்றும் tenant-இல் உள்நுழையவும். AZD-இல் உள்நுழைவது மட்டும் Azure CLI-யில் உள்நுழைந்ததாகாது.

Bash அல்லது PowerShell-இல் இந்த ஒற்றை வரிக் கட்டளையை இயக்கவும்:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

புதிய அல்லது ஏற்கனவே உள்ள Foundry திட்டத்தையும், தேவையான சந்தா மற்றும் பகுதியையும் தேர்ந்தெடுக்கவும். ஏற்கனவே உள்ள மாதிரி வரிசைப்படுத்தலை மீண்டும் பயன்படுத்த, தொடக்கக் கட்டளையில் `--model-deployment <existing-deployment-name>` ஐச் சேர்க்கவும் **இயக்குவதற்கு முன்**, ஐத் தேர்ந்தெடுக்கவும். மீதமுள்ள கட்டளைகளுக்கு உருவாக்கப்பட்ட `azure.yaml` உள்ள கோப்பகத்திலேயே இருங்கள்.

#### 2. வரிசைப்படுத்தல் வரையறையை மதிப்பாய்வு செய்தல்

ஐத் திறந்து `azure.yaml` இந்த அமைப்புகளைக் கண்டறியவும்: [upstream மாதிரியில்](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml):

| அமைப்பு | சரிபார்க்க வேண்டியது |
|---------|---------------|
| `host: azure.ai.project` மற்றும் `deployments` | நோக்கமுள்ள Foundry திட்டம், மாதிரிப் பெயர், பதிப்பு, வரிசைப்படுத்தல் SKU மற்றும் திறன் |
| `host: azure.ai.agent` மற்றும் `project` | ஹோஸ்ட் செய்யப்பட்ட முகவரும் அதன் மூலக் குறியீடு உள்ள கோப்பகமும் |
| `codeConfiguration` | Python இயக்கநேரமும் நுழைவுப் புள்ளியும்; மதிப்பாய்வு செய்யப்பட்ட மாதிரி `python_3_13` மற்றும் `main.py` |
| `uses` | Foundry திட்டச் சேவையின் சார்பு |
| `container.resources` | குறியீடு தொலைவில் கட்டமைக்கப்பட்டாலும், CPU மற்றும் நினைவக ஒதுக்கீடு |
| `env` | மாதிரி வரிசைப்படுத்தல் வரைபடமும் `PYTHONNOUSERSITE: "1"` பயனர் தளப் பொதி ஏற்றத்தை முடக்குவதும் |
| `infra.provider` | `microsoft.foundry`தேவையான உள்கட்டமைப்பை உருவாக்குகிறது |

மதிப்பாய்வு செய்யப்பட்ட `azure.yaml` ஐயும் முகவர் குறியீட்டையும் ஒன்றாக commit செய்யவும். தொடங்குவதற்கு கையால் எழுதப்பட்ட உள்கட்டமைப்பு தேவையில்லை; திருத்தக்கூடிய வழங்கல் கோப்புகள் தேவைப்பட்டால், [உள்கட்டமைப்பு பிரித்தெடுத்தலைப்](https://learn.microsoft.com/azure/foundry/agents/concepts/cli-infrastructure) பின்பற்றி Bicep அல்லது Terraform-க்கு மாற்றி, `azd provision`ஐத் தொடர்ந்து பயன்படுத்தவும். சான்றுகளையோ `.azure/` சூழல் நிலையையோ commit செய்ய வேண்டாம்.

#### 3. வளங்களை வழங்கி உள்ளூரில் சோதித்தல்

```bash
azd provision
azd ai agent run
```

ஏற்கெனவே உள்ள திட்டத்திலும் கூட, வள வழங்கல் விடுபட்ட மாதிரி வரிசைப்படுத்தல்களை உருவாக்கலாம் **அதுவும் மீண்டும் பயன்படுத்தப்படும் திட்டத்தில் கூட**. மாதிரி prompt-களை மதிப்பாய்வு செய்து, Global Standard அல்லது Data Zone Standard போன்ற கிடைக்கும் ஆன்லைன் வரிசைப்படுத்தல் வகையைத் தேர்ந்தெடுக்கவும்; ஒதுக்கீடும் பிராந்திய ஆதரவும் மாறுபடும்.

உள்ளூர் இயக்கம் சார்புகளைத் தயாரித்து **Agent Inspector**, ஐத் திறக்கும். அங்கு கோரிக்கைகள், பதில்கள், கருவி/மற்றும் மாதிரி செயல்பாடுகளை ஆய்வு செய்யலாம். அதை இயக்கத்தில் வைத்திருந்து, அதே திட்டக் கோப்பகத்தில் இரண்டாவது முனையத்தைத் திறக்கவும்:

```bash
azd ai agent invoke --local "Explain one benefit of keeping agent deployment settings with application code."
```

**சரிபார்ப்புப் புள்ளி:** தொடர்புடைய பதிலைப் பெறுவதையும் அதனுடன் தொடர்புடைய உள்ளூர் செயல்பாட்டைப் பார்ப்பதையும் உறுதிப்படுத்தவும். உள்ளூர் இயக்கமும் உங்கள் Azure மாதிரி வரிசைப்படுத்தலை அழைக்கிறது; இது ஆஃப்லைன் அல்லது இலவசச் சோதனை அல்ல. செயற்கை prompt-களைப் பயன்படுத்தி, inspector வெளியீட்டில் ரகசியங்கள் அல்லது முக்கியமான தரவு வெளிப்படுவதைத் தவிர்க்கவும்.

#### 4. வரிசைப்படுத்தி ஒப்பிடுதல்

முடித்ததும் Ctrl+C அழுத்தி உள்ளூர் இயக்கத்தை நிறுத்தவும். தொலைநிலை அழைப்புக்கு முன், திட்டத்தின் [Application Insights இணைப்பையும் trace-களைப் படிக்கும் அணுகலையும்](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources#connect-application-insights-for-agent-tracing).

```bash
azd deploy
azd ai agent invoke "Explain one benefit of keeping agent deployment settings with application code."
```

உள்ளமைக்கவும் அல்லது சரிபார்க்கவும். குறியீடு வரிசைப்படுத்தல் முறையில், AZD மூலக் குறியீட்டை தொலைநிலை Foundry கட்டமைப்புக்காகப் பதிவேற்றுகிறது; இந்தப் பாதைக்கு உள்ளூர் container கட்டமைப்பு தேவையில்லை. வரிசைப்படுத்தல் வெளியீட்டில் playground மற்றும் endpoint இணைப்புகள் கிடைக்கும். வரிசைப்படுத்தப்பட்ட முகவரிடமிருந்து பதிலும் அதன் cloud trace-உம் கிடைப்பதைச் சரிபார்க்கவும்; உள்ளூர் inspector நிகழ்வுகள் மட்டும் cloud tracing செயல்படுவதை நிரூபிக்காது.

அடுத்தடுத்த மாற்றங்களுக்கு, ஆதரிக்கப்படும் ஹோஸ்ட் செய்யப்பட்ட முகவர் உள்ளமைவை `azd deploy --preview`உடன் மதிப்பாய்வு செய்யவும். பதிவுகளை `azd ai agent monitor --follow`வழியாகப் பாய்ச்சவும்; அல்லது அமைப்பு மற்றும் அணுகல் சிக்கல்களை `azd ai agent doctor`வழியாகக் கண்டறியவும். வரிசைப்படுத்தல் முன்னோட்டம் முழுமையான உள்கட்டமைப்பு அல்லது பாதுகாப்பு மதிப்பாய்வு அல்ல.

#### 5. மீண்டும் செய்யக்கூடிய தரச் சரிபார்ப்பைச் சேர்த்தல்

தனியாக வெளியிடப்பட்ட evaluations நீட்டிப்பை நிறுவி, வரைவு சோதனைச் சொத்துகளை உருவாக்கவும்:

```bash
azd ext install azure.ai.evaluations
azd ai eval generate
```

முகவரின் நோக்கமுள்ள நடத்தையை விவரித்து, **Dataset மற்றும் evaluator**, ஐத் தேர்ந்தெடுத்து, பின்னர் **ஐ இயக்கவும்**. மதிப்பீட்டை உள்ளமைப்பதற்கு முன், ஆதரிக்கப்படாத கேள்விக்கான நிகழ்வு உட்பட, உருவாக்கப்பட்ட நிகழ்வுகளையும் மதிப்பீட்டு அளவுகோலையும் மதிப்பாய்வு செய்து திருத்தவும்:

```bash
azd ai eval init --name quality
```

மதிப்பாய்வு செய்யப்பட்ட dataset மற்றும் அளவுகோலைத் தேர்ந்தெடுத்து, மதிப்பீட்டு judge மாதிரி வரிசைப்படுத்தலை உறுதிப்படுத்தவும். `evals/azure.eval.yaml` ஐயும் அதன் மதிப்பீட்டுச் சேவை குறிப்பையும் `azure.yaml`இல் ஆய்வு செய்து, பின்னர் சொத்துகளைப் பதிவுசெய்து செயல்படுத்தவும்:

```bash
azd up
azd ai eval run start --eval quality
```

மதிப்பெண்களையும் தோல்வியடைந்த அல்லது பிழை ஏற்பட்ட நிகழ்வுகளையும் ஆய்வு செய்யவும்; மதிப்பீடு நிறைவடைந்தது என்பதால் தரத் தேர்ச்சி தானாகக் கிடைத்துவிடாது. உருவாக்குவதற்கும் மதிப்பிடுவதற்கும் மாதிரிக் கட்டணங்கள் விதிக்கப்படும். குழுவினர் மாற்றங்களை ஒப்பிட, ரகசியமற்ற உள்ளமைவு, datasets, அளவுகோல்கள் ஆகியவற்றை commit செய்யவும். `azd ai agent optimize` இணக்கமான மதிப்பீட்டை அடிப்படையாக மீண்டும் பயன்படுத்தலாம்; ஆனால் ஒன்றைத் தெளிவாக வரிசைப்படுத்துவதற்கு முன் தேர்வுகளை மதிப்பாய்வு செய்யவும். பார்க்கவும்: [தரக் கட்டுப்பாடுகளும் மாற்றமும்](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) பழைய திட்டங்கள் மற்றும் CI-க்காக.

#### 6. CI-இல் பணிப்பாய்வை மீண்டும் பயன்படுத்துதல்/CD

வெற்றிகரமான `azd up`க்குப் பிறகு, `azd pipeline config` ஐ இயக்கி, உருவாக்கப்பட்ட GitHub Actions அல்லது Azure DevOps பணிப்பாய்வை மதிப்பாய்வு செய்யவும். இயக்குநிலையில் `microsoft.foundry` ஐயும், மதிப்பீடுகளை இயக்கினால் `azure.ai.evaluations` ஐயும் நிறுவவும். உருவாக்கப்பட்ட checkout, உள்நுழைவு, சூழல் அமைப்புகளைத் தக்கவைத்துக் கொள்ளவும்; நிறுவுவது மட்டுமே pipeline-ஐ அங்கீகரிக்காது.

ஒவ்வொரு கட்டத்திற்கும் தனித்த AZD சூழலைப் பயன்படுத்தி, pipeline அடையாளத்திற்கு தேவையான வள மற்றும் Foundry அனுமதிகளை வழங்கவும்; சான்றுகளை pipeline ரகசியங்களில் வைத்திருக்கவும் அல்லது கூட்டமைக்கப்பட்ட அடையாளத்தைப் பயன்படுத்தவும். மதிப்பீட்டுச் சொத்துகளை commit செய்து, குறிப்பிடப்பட்ட datasets-ஐ அணுக அந்த அடையாளத்தால் முடியுமா எனச் சரிபார்க்கவும்/evaluators. பார்க்கவும்: [பாடநெறி pipeline எடுத்துக்காட்டு](../chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration) மற்றும் [Foundry CI/CD வழிகாட்டி](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli).

#### 7. திட்டமிட்டு வளங்களை நீக்குதல்

இந்த **சூழலால் உருவாக்கப்பட்ட புதிய திட்டத்துக்கு**, பட்டியலிடப்பட்ட வளங்களை மதிப்பாய்வு செய்யவும் `azd down` உறுதிப்படுத்துவதற்கு முன்: இது வளக் குழுவையும் அதிலுள்ள அனைத்தையும் நீக்கிவிடும்.

ஏற்கெனவே உள்ள **திட்டத்தைப் பயன்படுத்தும்போது**, `azd down` திட்டம், ஹோஸ்ட் செய்யப்பட்ட முகவர் மற்றும் பிற வளங்களை அப்படியே விட்டுவிடும். தேவையற்ற, உங்களுக்குச் சொந்தமான வளங்களை மட்டும் [விரைவு தொடக்கத்தின் தூய்மைப்படுத்தல் வழிகாட்டலைப்](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources)பயன்படுத்தி அகற்றவும்; ஒரு பயிற்சியைத் தூய்மைப்படுத்தப் பகிரப்பட்ட வளக் குழுவை நீக்க வேண்டாம்.

**நிறைவு சரிபார்ப்பு:** உள்ளூர் மற்றும் cloud நடத்தையை எந்த அமைப்புகள் கட்டுப்படுத்துகின்றன என்பதை விளக்கவும், உள்ளூர் மற்றும் வரிசைப்படுத்தப்பட்ட பதில்களைக் காட்டவும், மதிப்பீட்டு முடிவை மதிப்பாய்வு செய்யவும், வளங்களை நீக்கிய பிறகு எவை மீதமிருக்கும் என்பதைக் கண்டறியவும்.

### விருப்பத்தேர்வு: Microsoft Foundry Skill மூலம் தொடக்கக் கட்டமைப்பை உருவாக்குதல்

உங்கள் குறியீட்டு முகவர் ஹோஸ்டுக்காக [Microsoft Foundry Skill](https://learn.microsoft.com/azure/foundry/how-to/develop/use-microsoft-foundry-skill) ஐ நிறுவி, தனியான காலியான கோப்புறையைத் திறக்கவும். குறியீடு வரிசைப்படுத்தல் முறையில் basic Python Agent Framework Responses API மாதிரிக்கான தொடக்கக் கட்டமைப்பை உருவாக்கவும், உருவாக்கப்பட்ட `azure.yaml`ஐ விளக்கவும், சந்தா, பகுதி, திட்டம், மாதிரி வரிசைப்படுத்தல் ஆகியவற்றைப் பரிந்துரைக்கவும் என்று அதனிடம் கேளுங்கள். Azure வளங்களை உருவாக்குவதற்கு முன் ஒப்புதல் பெற வேண்டும் **என்பதை வலியுறுத்தவும்**, உள்ளூர் சோதனையைக் கோரி, வரிசைப்படுத்தலுக்கு முன் நிறுத்தவும். அதன் வெளியீட்டை மதிப்பாய்வு செய்து, தயாரானதும் மட்டுமே மேலே உள்ள வரிசைப்படுத்தல் படிகளைத் தொடரவும்.

ஏற்கனவே உள்ள திட்டங்களுக்கு, `--template`/`-t` நீக்கப்படவுள்ள `--manifest`/`-m` எழுத்துவடிவத்திற்குப் பதிலாக இதைப் பயன்படுத்தவும்; கொடியை மாற்றுவது பழைய மேனிஃபெஸ்ட்களையோ உள்ளமைக்கப்பட்ட முகவர் உள்ளமைவையோ மாற்றாது. பார்க்கவும்: [AI CLI குறிப்பு](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init).

### ஒற்றைக் கட்டளை வரிசைப்படுத்தல்

```bash
# Deploy everything with one command
azd up

# Or deploy incrementally
azd provision  # Infrastructure only
azd deploy     # Application only

# For long-running AI app deployments in azd 1.23.11+
azd deploy --timeout 1800
```

### சூழல் சார்ந்த வரிசைப்படுத்தல்கள்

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

## கண்காணிப்பும் கவனிக்கத்தக்க தன்மையும்

### Application Insights ஒருங்கிணைப்பு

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

இது Insights வளத்தை உருவாக்குகிறது; தொலைஅளவீட்டுக் கருவிகளை அமைப்பதில்லை. உங்கள் பயன்பாடு வெளிச்செல்லும் மாதிரி அழைப்புகளுக்கான span-களை வெளியிடத் தொடங்கியதும், Application Insights Logs-இல் இந்த எடுத்துக்காட்டு வினவலை இயக்கவும் (உண்மையான span பெயர்களுக்கு ஏற்ப வடிகட்டியை மாற்றவும்):

```kusto
dependencies
| where target contains "openai"
| summarize RequestCount = count(), AvgDuration = avg(duration),
    SuccessRate = countif(success == true) * 100.0 / count()
  by bin(timestamp, 5m)
```

### செலவுக் கண்காணிப்பு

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

உண்மையான பெறுநரைப் பயன்படுத்தி, பில்லிங் வரம்புக்கான அனுமதிகளைச் சரிபார்க்கவும். பட்ஜெட் எச்சரிக்கைகளை அனுப்பும்; செலவினத்திற்கான உச்சவரம்பு அல்ல.

## 🔐 பாதுகாப்புக்கான சிறந்த நடைமுறைகள்

### நிர்வகிக்கப்பட்ட அடையாள உள்ளமைவு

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

### பிணையப் பாதுகாப்பு

இந்த முனைப்புள்ளித் துண்டிற்கும் தனிப்பட்ட DNS மண்டலம்/குழு, VNet இணைப்புகள், பயன்பாட்டின் VNet இணைப்பு மற்றும் வெளிப்படையான பொதுவான அணுகல் கொள்கை தேவை. தனிப்பட்ட முனைப்புள்ளியை மட்டும் உருவாக்குவது பொதுவான அணுகலை முடக்காது.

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

## செயல்திறன் மேம்படுத்தல்

### தேக்கக உத்திகள்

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

Azure Cache for Redis Basic/Standard/Premium நிறுத்தப்படும் [பாதையில் உள்ளது](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq); புதிய வரிசைப்படுத்தல்களுக்கு Azure Managed Redis-ஐப் பயன்படுத்தி, அதன் தற்போதைய வார்ப்புரு/அங்கீகார வழிகாட்டுதலைப் பின்பற்றவும். தேக்ககப்படுத்தப்பட்ட AI பதில்களை அங்கீகாரம், மாதிரி/வழிமுறைகள் மற்றும் தரவுப் பதிப்பின் அடிப்படையில் வரம்பிடவும்; காலாவதி நேரத்தையும் அமைக்கவும். வினவல் உரையை மட்டும் கொண்டு தனிப்பட்ட பதில்களைப் பகிர வேண்டாம்.

### தானியங்கு அளவிடல் உள்ளமைவு

**பகுதியளவு வளம்:** இந்த அளவிடல்/உள்வரும் அமைப்புகளை நிர்வகிக்கப்பட்ட சூழல், கொள்கலன் படம் மற்றும் வள வரம்புகளுடன் கூடிய முழுமையான Container App-இல் ஒன்றிணைக்கவும். கூடுதல் பிரதிகள் மாதிரி ஒதுக்கீட்டை அதிகரிக்காது.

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

## பொதுவான சிக்கல்களைத் தீர்த்தல்

### சிக்கல் 1: OpenAI ஒதுக்கீடு மீறப்பட்டது

**அறிகுறிகள்:**
- ஒதுக்கீட்டுப் பிழைகளுடன் வரிசைப்படுத்தல் தோல்வியடைகிறது
- பயன்பாட்டு பதிவுகளில் 429 பிழைகள்

**தீர்வுகள்:**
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

மேலுள்ள திறன் மாறி, அதை பயன்படுத்துமாறு இணைக்கப்பட்ட தனிப்பயன் வார்ப்புருவுக்கு மட்டுமே பொருந்தும். RAG எடுத்துக்காட்டுக்கு, இதைப் பயன்படுத்தவும் `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`. ஏற்கனவே உள்ள வளங்களை இடத்திலேயே நகர்த்துவதற்கு `AZURE_LOCATION` என மாற்ற வேண்டாம்; புதிய பிராந்தியத்திற்குப் புதிய சூழலை உருவாக்கி, இடம்பெயர்வு மற்றும் வளநீக்கத்தைத் திட்டமிடவும்/சுத்தம் செய்தல்.

### சிக்கல் 2: அங்கீகாரத் தோல்விகள்

**அறிகுறிகள்:**
- 401/AI சேவைகளை அழைக்கும்போது 403 பிழைகள்
- "அணுகல் மறுக்கப்பட்டது" என்ற செய்திகள்

**தீர்வுகள்:**
```bash
# Verify role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Check managed identity configuration
az containerapp identity show --name YOUR_APP --resource-group YOUR_RG

# Validate Key Vault access
az keyvault secret show --vault-name YOUR_KV --name openai-api-key --query id -o tsv
```

### சிக்கல் 3: மாதிரி வரிசைப்படுத்தல் சிக்கல்கள்

**அறிகுறிகள்:**
- வரிசைப்படுத்தலில் மாதிரிகள் கிடைக்கவில்லை
- குறிப்பிட்ட மாதிரிப் பதிப்புகள் தோல்வியடைகின்றன

**தீர்வுகள்:**
```bash
# List available models by region
az cognitiveservices model list --location eastus

# Update model version in bicep template
# Check model capacity requirements
```

## எடுத்துக்காட்டு வார்ப்புருக்கள்

இவை ஒன்றன்பின் ஒன்றாக இயக்க வேண்டிய கட்டளைகள் அல்ல; மாற்றுத் தேர்வுகள். ஒவ்வொன்றையும் தனித்த வெற்று கோப்பகத்தில் தொடங்கவும். வெளிப்படையான `.` இலக்கு, தற்போதைய கோப்பகத்தில் தொடக்கத்தை வைத்திருக்கும்; இல்லையெனில் தற்போதைய AZD, உங்கள் shell-இன் வேலைக் கோப்பகத்தை மாற்றாமல் வார்ப்புருவின் பெயரிலான துணைக் கோப்பகத்தை உருவாக்கலாம்.

### RAG அரட்டை பயன்பாடு (Python)

**களஞ்சியம்**: [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo)

**சேவைகள்**: Azure OpenAI + Azure AI Search + Azure Container Apps + Azure Blob Storage

**விளக்கம்**: Azure AI Search மீட்டெடுப்பைப் பயன்படுத்தி, உங்கள் ஆவணங்களைப் பற்றிய கேள்விகளுக்குப் பதிலளிக்கும் RAG அரட்டை முன்மாதிரி பயன்பாடு. பயன்படுத்துவதற்கு முன், தற்போதைய எடுத்துக்காட்டில் ஆதரிக்கப்படும் மாதிரிகள், விருப்ப அம்சங்கள், செலவு வழிகாட்டுதல் மற்றும் உற்பத்திச் சூழலுக்கான வலுப்படுத்தல் ஆகியவற்றை மதிப்பாய்வு செய்யவும்; எடுத்துக்காட்டை வரிசைப்படுத்துவதால் பயன்பாடு உற்பத்திக்குத் தயாராகிவிடாது.

**விரைவு தொடக்கம்**:
```bash
azd init --template azure-search-openai-demo .
azd up
```

### RAG அரட்டை பயன்பாடு (.NET)

**களஞ்சியம்**: [azure-search-openai-demo-csharp](https://github.com/Azure-Samples/azure-search-openai-demo-csharp)

**சேவைகள்**: Azure OpenAI + Azure AI Search + Azure Container Apps + Semantic Kernel

**விளக்கம்**: .NET/C# Python RAG அரட்டை எடுத்துக்காட்டுக்கு இணையானது. ASP.NET Core Minimal API மற்றும் Blazor WebAssembly முன்பக்கத்துடன் உருவாக்கப்பட்டது. குரல் அரட்டை, GPT-4o-mini காட்சி ஆதரவு மற்றும் துணை .NET MAUI Blazor Hybrid டெஸ்க்டாப்/மொபைல் கிளையண்ட் ஆகியவை இதில் அடங்கும்.

**விரைவு தொடக்கம்**:
```bash
azd init --template azure-search-openai-demo-csharp .
azd up
```

### RAG அரட்டை பயன்பாடு (Java)

**களஞ்சியம்**: [azure-search-openai-demo-java](https://github.com/Azure-Samples/azure-search-openai-demo-java)

**சேவைகள்**: Azure OpenAI + Azure AI Search + Azure Container Apps / AKS + Langchain4J + Azure Cosmos DB

**விளக்கம்**: AI ஒருங்கிணைப்புக்கு Langchain4J-ஐப் பயன்படுத்தும் RAG அரட்டை எடுத்துக்காட்டின் Java பதிப்பு. நுண்சேவை நிகழ்வு-உந்துதல் கட்டமைப்பு, பல தேடல் உத்திகள் ஆகியவற்றை ஆதரிக்கிறது (உரை, வெக்டர், கலப்பு), Azure Document Intelligence மூலம் ஆவணப் பதிவேற்றம், மேலும் Azure Container Apps அல்லது Azure Kubernetes Service-இல் வரிசைப்படுத்தல் ஆகியவற்றையும் ஆதரிக்கிறது.

**விரைவு தொடக்கம்**:
```bash
azd init --template azure-search-openai-demo-java .
azd up
```

### Microsoft Foundry உடனான நிறுவனச் சில்லறை விற்பனை Copilot

**களஞ்சியம்**: [contoso-chat](https://github.com/Azure-Samples/contoso-chat)

**சேவைகள்**: Azure OpenAI + Microsoft Foundry + Prompty + Azure AI Search + Azure Container Apps + Azure Cosmos DB

**விளக்கம்**: Microsoft Foundry மற்றும் Prompty-ஐப் பயன்படுத்தும் முழுமையான சில்லறை விற்பனை RAG copilot. தயாரிப்புப் பட்டியல் மற்றும் வாடிக்கையாளர் ஆர்டர் தரவை அடிப்படையாகக் கொண்ட Contoso Outdoor சில்லறை விற்பனையாளர் chatbot. முழு GenAIOps பணிப்பாய்வையும் காட்டுகிறது — Prompty மூலம் முன்மாதிரி உருவாக்குதல், AI உதவியுடன் மதிப்பீட்டாளர்களைக் கொண்டு மதிப்பிடுதல், AZD வழியாக Container Apps-இல் வரிசைப்படுத்துதல்.

**விரைவு தொடக்கம்**:
```bash
azd init --template contoso-chat .
azd up
```

### படைப்பெழுத்துப் பலமுகவர் பயன்பாடு

**களஞ்சியம்**: [contoso-creative-writer](https://github.com/Azure-Samples/contoso-creative-writer)

**சேவைகள்**: Azure OpenAI + Azure AI Agent Service + Bing Grounding + Azure AI Search + Azure Container Apps

**விளக்கம்**: Prompty மூலம் AI முகவர் ஒருங்கிணைப்பைக் காட்டும் பலமுகவர் எடுத்துக்காட்டு. இதில் ஆய்வு முகவர் (Azure AI Agent Service-இல் Bing Grounding), தயாரிப்பு முகவர் (Azure AI Search), எழுத்தாளர் முகவர் மற்றும் தொகுப்பாசிரியர் முகவர் ஆகியவை இணைந்து நன்கு ஆய்வு செய்யப்பட்ட கட்டுரைகளை உருவாக்குகின்றன. CI/GitHub Actions-இல் மதிப்பீட்டுடன் கூடிய CD.

**விரைவு தொடக்கம்**:
```bash
azd init --template contoso-creative-writer .
azd up
```

### சர்வர்லெஸ் RAG அரட்டை (JavaScript/TypeScript)

**களஞ்சியம்**: [serverless-chat-langchainjs](https://github.com/Azure-Samples/serverless-chat-langchainjs)

**சேவைகள்**: Azure OpenAI + Azure Functions + Azure Static Web Apps + Azure Cosmos DB for NoSQL + LangChain.js

**விளக்கம்**: API-க்காக Azure Functions-ஐயும் ஹோஸ்டிங்கிற்காக Azure Static Web Apps-ஐயும் பயன்படுத்தும், LangChain.js அடிப்படையிலான முழுமையான சர்வர்லெஸ் RAG chatbot. Azure Cosmos DB-ஐ வெக்டர் சேமிப்பகமாகவும் அரட்டை வரலாற்றுத் தரவுத்தளமாகவும் பயன்படுத்துகிறது. செலவில்லா சோதனைக்காக Ollama மூலம் உள்ளூரில் உருவாக்குவதை ஆதரிக்கிறது.

**விரைவு தொடக்கம்**:
```bash
azd init --template serverless-chat-langchainjs .
azd up
```

### உங்கள் தரவுடன் அரட்டை தீர்வு முடுக்கி

**களஞ்சியம்**: [chat-with-your-data-solution-accelerator](https://github.com/Azure-Samples/chat-with-your-data-solution-accelerator)

**சேவைகள்**: Microsoft Foundry + Azure Container Apps (வலை/API/உள்வாங்கல்) + Cosmos DB உடனான Azure AI Search, அல்லது pgvector உடனான PostgreSQL

**விளக்கம்**: மேற்கோள்களுடன் ஆவணங்களை அடிப்படையாகக் கொண்ட அரட்டை முடுக்கி. தற்போதைய எடுத்துக்காட்டு React முன்பக்கம், FastAPI பின்பக்கம் மற்றும் Functions உள்வாங்கல் பணியாளரை Container Apps-இல் ஹோஸ்ட் செய்கிறது; ஒருங்கிணைப்புத் தேர்வுகள் Agent Framework மற்றும் LangGraph ஆகும். தரவுத்தள/மீட்டெடுப்புத் தேர்வுகள் வரிசைப்படுத்தலின்போது தேர்ந்தெடுக்கப்படுகின்றன. இது தொடக்கநிலைத் தீர்வு; உடனடியாக உற்பத்தியில் பயன்படுத்தக்கூடிய முழுமையான அமைப்பு அல்ல. பழைய App Service, Semantic Kernel அல்லது Prompt Flow பதிப்புகளே தற்போதைய இயல்புநிலை என்று கருத வேண்டாம்.

**விரைவு தொடக்கம்**:
```bash
azd init --template chat-with-your-data-solution-accelerator .
azd up
```

### AI பயண முகவர்கள் — பலமுகவர் MCP ஒருங்கிணைப்பு

**களஞ்சியம்**: [azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents)

**சேவைகள்**: Azure OpenAI + Microsoft Foundry + Azure Container Apps + MCP சேவையகங்கள் (.NET, Python, Java, TypeScript)

**விளக்கம்**: மூன்று கட்டமைப்புகளைப் பயன்படுத்தும் பலமுகவர் AI ஒருங்கிணைப்புக்கான முன்மாதிரி பயன்பாடு (LangChain.js, LlamaIndex.TS மற்றும் Microsoft Agent Framework). இதில் MCP (Model Context Protocol) சேவையகங்கள் நான்கு மொழிகளில், OpenTelemetry கண்காணிப்புடன் கூடிய சர்வர்லெஸ் Azure Container Apps ஆக வரிசைப்படுத்தப்பட்டுள்ளன.

**விரைவு தொடக்கம்**:
```bash
azd init --template azure-ai-travel-agents .
azd up
```

> **மேலும் வார்ப்புருக்களைப் பார்வையிடவும்**: தற்போது கிடைக்கும் பல்வேறு மொழிகள் மற்றும் பயன்பாட்டு நிலைகளுக்கான வார்ப்புருக்களைப் பார்க்க [Awesome AZD AI Template Gallery](https://azure.github.io/awesome-azd/?tags=ai) ஐப் பார்வையிடவும். இணைக்கப்பட்ட ஒவ்வொரு எடுத்துக்காட்டும் வெளிப்புறக் களஞ்சியம்; இந்தப் பாடநெறி வழங்கும் உள்ளூர் எடுத்துக்காட்டு அல்ல. வரிசைப்படுத்துவதற்கு முன் அதன் தற்போதைய முன்தேவைகளையும் உற்பத்தி வழிகாட்டுதலையும் சரிபார்க்கவும்.

## அடுத்த படிகள்

1. **எடுத்துக்காட்டுகளை முயற்சிக்கவும்**: உங்கள் பயன்பாட்டு நிலைக்குப் பொருந்தும் முன்கட்டமைக்கப்பட்ட வார்ப்புருவுடன் தொடங்கவும்
2. **உங்கள் தேவைகளுக்கு ஏற்ப தனிப்பயனாக்கவும்**: கட்டமைப்பு மற்றும் பயன்பாட்டுக் குறியீட்டை மாற்றவும்
3. **கண்காணிப்பைச் சேர்க்கவும்**: விரிவான கவனிக்கத்தக்க தன்மையைச் செயல்படுத்தவும்
4. **செலவுகளை மேம்படுத்தவும்**: உங்கள் பட்ஜெட்டுக்கு ஏற்ப உள்ளமைவுகளை நுணுக்கமாகச் சரிசெய்யவும்
5. **உங்கள் வரிசைப்படுத்தலைப் பாதுகாக்கவும்**: நிறுவனப் பாதுகாப்பு வடிவங்களைச் செயல்படுத்தவும்
6. **உற்பத்திச் சூழலுக்காக அளவிடவும்**: பல பிராந்திய மற்றும் உயர் கிடைப்புத்தன்மை அம்சங்களைச் சேர்க்கவும்

## 🎯 நேரடிப் பயிற்சிகள்

### பயிற்சி 1: Microsoft Foundry Models அரட்டை பயன்பாட்டை வரிசைப்படுத்துதல் (30 நிமிடங்கள்)
**நோக்கம்**: AI அரட்டை முன்மாதிரி பயன்பாட்டை வரிசைப்படுத்திச் சோதிக்கவும்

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

**வெற்றிக்கான அளவுகோல்கள்:**
- [ ] ஒதுக்கீட்டுப் பிழைகள் இன்றி வரிசைப்படுத்தல் நிறைவடைகிறது
- [ ] உலாவியில் அரட்டை இடைமுகத்தை அணுக முடியும்
- [ ] கேள்விகளைக் கேட்டு AI உருவாக்கிய பதில்களைப் பெற முடியும்
- [ ] Application Insights தொலைஅளவீட்டுத் தரவைக் காட்டுகிறது
- [ ] வளங்களை வெற்றிகரமாகச் சுத்தம் செய்தல்

**செலவு:** வரிசைப்படுத்துவதற்கு முன் எடுத்துக்காட்டின் தற்போதைய செலவு வழிகாட்டியையும் தேர்ந்தெடுத்த SKU-களையும் மதிப்பாய்வு செய்யவும். வளங்கள் நீக்கப்படும் வரை கட்டணம் தொடரும்; எல்லா உள்ளமைவுகளுக்கும் பொருந்தும் நிலையான 30 நிமிடச் செலவு மதிப்பீடு இல்லை.

### பயிற்சி 2: பல-மாதிரி வரிசைப்படுத்தலை உள்ளமைத்தல் (45 நிமிடங்கள்)
**நோக்கம்**: வெவ்வேறு உள்ளமைவுகளுடன் பல AI மாதிரிகளை வரிசைப்படுத்தவும்

**தொடக்கநிலை:** ஏற்கனவே உள்ள Azure OpenAI கணக்கு மற்றும் இந்தக் கோப்பை அழைக்கக்கூடிய AZD வளக் குழு தொகுதி. உங்கள் திருத்தியைப் பயன்படுத்தி, பின்வரும் உள்ளடக்கத்துடன் `infra/ai-models.bicep` ஐ உருவாக்கவும். அது `infra/`.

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

என்ற பாதையின் கீழ் இருப்பதால் மட்டும் தானாக வரிசைப்படுத்தப்படாது. கணக்கை நிர்வகிக்கும் வளக் குழு-வரம்புள்ள தொகுதியிலிருந்து, ஒரு தொகுதி அழைப்பைச் சேர்க்கவும் (சின்னத்தின் பெயரை உங்கள் உண்மையான கணக்கிற்கு ஏற்ப மாற்றவும்):

```bicep
module additionalModels 'ai-models.bicep' = {
  name: 'additional-models'
  params: {
    openAiAccountName: openAIAccount.name
  }
}
```

இரண்டு தொகுதிகளிலும் அதே வரிசைப்படுத்தல்களை அறிவிக்க வேண்டாம். AZD நுழைவுப் புள்ளி சந்தா-வரம்பில் இருந்தால், அதன் வளக் குழு-வரம்புள்ள துணைத் தொகுதியிலிருந்து இதை அழைத்து, தொடர்புடைய பாதையைச் சரிசெய்யவும். அந்தத் தொகுதியைக் கொண்டிருப்பதை `az bicep build --file <path-to-containing-module>`உடன் உருவாக்கவும்; பின்னர்:

```bash
azd provision
az cognitiveservices account deployment list \
  --name YOUR_OPENAI_ACCOUNT --resource-group YOUR_RG \
  --query "[].{deployment:name,model:properties.model.name,version:properties.model.version,capacity:sku.capacity}" -o table
```

**வெற்றிக்கான அளவுகோல்கள்:**
- [ ] பல மாதிரிகள் வெற்றிகரமாக வரிசைப்படுத்தப்பட்டன
- [ ] வெவ்வேறு திறன் அமைப்புகள் பயன்படுத்தப்பட்டன
- [ ] API மூலம் மாதிரிகளை அணுக முடியும்
- [ ] பயன்பாட்டிலிருந்து இரு மாதிரிகளையும் அழைக்க முடியும்

### பயிற்சி 3: செலவுக் கண்காணிப்பைச் செயல்படுத்துதல் (20 நிமிடங்கள்)
**நோக்கம்**: பட்ஜெட் எச்சரிக்கைகளையும் செலவுக் கண்காணிப்பையும் அமைக்கவும்

**தொடக்கநிலை:** மேலுள்ள பட்ஜெட் வடிவத்தையும் வளக் குழு-வரம்புள்ள கட்டமைப்புத் தொகுதியையும் பயன்படுத்தவும். உங்கள் திருத்தியைப் பயன்படுத்தி இந்த வளத்தைச் சேர்த்து, உங்கள் அளவுரு வரைபடத்திலிருந்து `budgetStartDate` ஐ வழங்கவும் (ஏற்கனவே அறிவிக்கப்பட்டிருந்தால் அளவுருவை மீண்டும் அறிவிக்க வேண்டாம்). பெறுநரை மாற்றி, பட்ஜெட்டை எழுதுவதற்கான அணுகல் உங்களிடம் உள்ளதா என்பதை உறுதிப்படுத்தவும்.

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

எதிர்பார்ப்பு: பதிலில் `amount: 200`ம், இரு வரம்புகளும் உங்கள் பெறுநரும் இடம்பெறும். உண்மையான கட்டணங்களைப் பார்க்க போர்ட்டலில் உள்ள Cost Management-ஐ ஆய்வு செய்யவும்; செலவுத் தரவு தாமதமாகக் கிடைக்கும், மேலும் குறுகிய பயிற்சியின்போது எச்சரிக்கை வர வேண்டிய அவசியமில்லை.

**வெற்றிக்கான அளவுகோல்கள்:**
- [ ] Azure-இல் பட்ஜெட் எச்சரிக்கை உருவாக்கப்பட்டது
- [ ] மின்னஞ்சல் அறிவிப்புகள் உள்ளமைக்கப்பட்டன
- [ ] Azure Portal-இல் செலவுத் தரவைப் பார்க்க முடியும்
- [ ] பட்ஜெட் வரம்புகள் சரியாக அமைக்கப்பட்டன

## 💡 அடிக்கடி கேட்கப்படும் கேள்விகள்

<details>
<summary><strong>மேம்பாட்டின்போது Microsoft Foundry Models செலவைக் குறைப்பது எப்படி?</strong></summary>

1. **விலை நிர்ணயத்தைச் சரிபார்க்கவும்**: Azure OpenAI மாதிரிகளுக்கு மாதந்தோறும் 50,000 டோக்கன்கள் இலவசம் என்ற பொதுவான ஒதுக்கீடு எதுவும் இல்லை
2. **திறனைத் தேவைக்கேற்ப அமைக்கவும்**: திறன் `10` பொதுவாக இந்த Standard உரை மாதிரிகளுக்கு 10 TPM அல்ல, 10,000 TPM-ஐக் குறிக்கிறது. இந்த விகித வரம்பைக் குறைப்பதால் ஒவ்வொரு டோக்கனுக்கான விலை குறையாது
3. **azd down-ஐப் பயன்படுத்தவும்**: மேம்பாட்டில் தீவிரமாகப் பயன்படுத்தாதபோது தற்காலிக வளங்களை நீக்கவும் (இது ஒதுக்கீட்டை நீக்குவதற்குச் சமமல்ல)
4. **பதில்களைத் தேக்ககப்படுத்தவும்**: மீண்டும் மீண்டும் வரும் வினவல்களுக்காக Redis தேக்ககத்தைச் செயல்படுத்தவும்
5. **Prompt Engineering-ஐப் பயன்படுத்தவும்**: திறமையான prompts மூலம் டோக்கன் பயன்பாட்டைக் குறைக்கவும்

```bash
# Development configuration
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
azd provision
# Caching requires application code and infrastructure; no universal AZD toggle.
```
</details>

<details>
<summary><strong>Microsoft Foundry Models-க்கும் OpenAI API-க்கும் என்ன வேறுபாடு?</strong></summary>

**Microsoft Foundry Models**:
- நிறுவனப் பாதுகாப்பும் இணக்கமும்
- தனிப்பட்ட பிணைய ஒருங்கிணைப்பு
- SLA உத்தரவாதங்கள்
- நிர்வகிக்கப்பட்ட அடையாள அங்கீகாரம்
- அதிக ஒதுக்கீடுகள் கிடைக்கும்

**OpenAI API**: தனித்த வழங்குநர்/தனித்த மாதிரி கிடைப்புத்தன்மை, விலை நிர்ணயம், அங்கீகாரம் மற்றும் நிறுவன இணைப்பு விருப்பங்களைக் கொண்ட API வழங்கல். இது பொதுவான இணையம் வழியாக மட்டுமே கிடைக்கும் அல்லது எப்போதும் மாதிரிகளை முதலில் வெளியிடும் என்று கருதாமல், தற்போதைய வழங்கல்களை ஒப்பிடவும்.

உங்கள் நிறுவனத்தின் தேவைகளின் அடிப்படையில் தேர்வுசெய்யவும்; இந்தப் பாடநெறியில் உள்ள Azure-க்குரிய நிர்வகிக்கப்பட்ட அடையாளம் மற்றும் தனிப்பட்ட இணைப்பு எடுத்துக்காட்டுகள் Azure-இல் ஹோஸ்ட் செய்யப்படும் சேவைகளுக்குப் பொருந்தும்; Foundry பட்டியலில் உள்ள ஒவ்வொரு மாதிரி/வழங்குநருக்கும் பொருந்தாது.
</details>

<details>
<summary><strong>Microsoft Foundry Models ஒதுக்கீடு மீறல் பிழைகளை எப்படிக் கையாள்வது?</strong></summary>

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
<summary><strong>Microsoft Foundry Models உடன் எனது சொந்தத் தரவைப் பயன்படுத்த முடியுமா?</strong></summary>

ஆம்! RAG-க்காக **Azure AI Search** ஐப் பயன்படுத்தவும் (மீட்டெடுப்பு மேம்படுத்தப்பட்ட உருவாக்கம்):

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

இதைக் காண்க: [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) வார்ப்புரு.
</details>

<details>
<summary><strong>AI மாதிரி முனைப்புள்ளிகளை எவ்வாறு பாதுகாப்பது?</strong></summary>

**சிறந்த நடைமுறைகள்**:
1. நிர்வகிக்கப்பட்ட அடையாளத்தைப் பயன்படுத்தவும் (API விசைகள் இல்லாமல்)
2. தனிப்பட்ட முனைப்புள்ளிகளை இயக்கவும்
3. பிணையப் பாதுகாப்புக் குழுக்களை உள்ளமைக்கவும்
4. விகித வரம்பைச் செயல்படுத்தவும்
5. ரகசியத் தகவல்களுக்கு Azure Key Vault-ஐப் பயன்படுத்தவும்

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

## சமூகம் மற்றும் ஆதரவு

- **Microsoft Foundry Discord**: [#Azure சேனல்](https://discord.gg/microsoft-azure)
- **AZD GitHub**: [சிக்கல்கள் மற்றும் கலந்துரையாடல்கள்](https://github.com/Azure/azure-dev)
- **Microsoft Learn**: [அதிகாரப்பூர்வ ஆவணங்கள்](https://learn.microsoft.com/azure/ai-studio/)
- **முகவர் திறன்கள்**: [skills.sh தளத்தில் Microsoft Foundry திறன்](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry) - உங்கள் எடிட்டரில் Azure + Foundry முகவர் திறன்களை நிறுவ, `npx skills add microsoft/github-copilot-for-azure`

---

**அத்தியாய வழிசெலுத்தல்:**
- **📚 பாடநெறியின் முகப்புப் பக்கம்**: [தொடக்கநிலையாளர்களுக்கான AZD](../../README.md)
- **📖 தற்போதைய அத்தியாயம்**: அத்தியாயம் 2 - AI-முதன்மை மேம்பாடு
- **⬅️ முந்தைய அத்தியாயம்**: [அத்தியாயம் 1: உங்கள் முதல் திட்டம்](../chapter-01-foundation/first-project.md)
- **➡️ அடுத்து**: [AI முகவர்கள்](agents.md)
- **🚀 அடுத்த அத்தியாயம்**: [அத்தியாயம் 3: உள்ளமைவு](../chapter-03-configuration/configuration.md)

**உதவி வேண்டுமா?** எங்கள் சமூகக் கலந்துரையாடல்களில் இணையுங்கள் அல்லது களஞ்சியத்தில் ஒரு சிக்கலைப் பதிவிடுங்கள். நீங்கள் வெற்றிபெற Azure AI + AZD சமூகம் உதவத் தயாராக உள்ளது!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->