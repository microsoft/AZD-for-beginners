# AZDతో Microsoft Foundry అనుసంధానం

**అధ్యాయ నావిగేషన్:**
- **📚 కోర్సు హోమ్**: [ప్రారంభకుల కోసం AZD](../../README.md)
- **📖 ప్రస్తుత అధ్యాయం**: అధ్యాయం 2 - AI-మొదటి అభివృద్ధి
- **⬅మునుపటి అధ్యాయం**: [అధ్యాయం 1: మీ మొదటి ప్రాజెక్ట్](../chapter-01-foundation/first-project.md)
- **➡తర్వాత**: [AI ఏజెంట్లు](agents.md)
- **🚀 తదుపరి అధ్యాయం**: [అధ్యాయం 3: కాన్ఫిగరేషన్](../chapter-03-configuration/configuration.md)

## సారాంశం

సరళమైన AI అప్లికేషన్ డిప్లాయ్‌మెంట్‌ల కోసం Microsoft Foundry సేవలను Azure Developer CLIతో ఎలా అనుసంధానించాలో ఈ గైడ్ వివరిస్తుంది (AZD) ను ఉపయోగిస్తుంది. Microsoft Foundry AI అప్లికేషన్‌లను నిర్మించడానికి, డిప్లాయ్ చేయడానికి, నిర్వహించడానికి సమగ్ర ప్లాట్‌ఫారమ్‌ను అందిస్తుంది; AZD మౌలిక సదుపాయాలు మరియు డిప్లాయ్‌మెంట్ ప్రక్రియను సులభతరం చేస్తుంది.

## Microsoft Foundry అంటే ఏమిటి?

Microsoft Foundry అనేది AI అభివృద్ధి కోసం Microsoft అందించే ఏకీకృత ప్లాట్‌ఫారమ్. ఇందులో ఇవి ఉన్నాయి:

- **మోడల్ కేటలాగ్**: అత్యాధునిక AI మోడళ్లకు ప్రాప్యత
- **Prompt Flow**: AI వర్క్‌ఫ్లోల కోసం దృశ్య రూపకల్పన సాధనం
- **Microsoft Foundry పోర్టల్**: AI అప్లికేషన్‌ల కోసం సమగ్ర అభివృద్ధి వాతావరణం
- **డిప్లాయ్‌మెంట్ ఎంపికలు**: బహుళ హోస్టింగ్ మరియు స్కేలింగ్ ఎంపికలు
- **భద్రత మరియు రక్షణ**: అంతర్నిర్మిత బాధ్యతాయుత AI ఫీచర్లు

## AZD + Microsoft Foundry: కలిస్తే మరింత మెరుగ్గా

| ఫీచర్ | Microsoft Foundry | AZD అనుసంధానం వల్ల కలిగే ప్రయోజనం |
|---------|-----------------|------------------------|
| **మోడల్ డిప్లాయ్‌మెంట్** | పోర్టల్‌లో మాన్యువల్ డిప్లాయ్‌మెంట్ | ఆటోమేటెడ్, పునరావృతం చేయగల డిప్లాయ్‌మెంట్‌లు |
| **మౌలిక సదుపాయాలు** | ప్రాజెక్ట్ మరియు వనరుల కాన్ఫిగరేషన్ | దీంతో ప్రారంభించండి `azure.yaml`; అవసరమైనప్పుడు Bicep లేదా Terraformకు మార్చుకోండి |
| **పర్యావరణ నిర్వహణ** | ఒకే పర్యావరణంపై దృష్టి | బహుళ పర్యావరణాలు (అభివృద్ధి/స్టేజింగ్/ప్రొడక్షన్) |
| **CI/CD అనుసంధానం** | డిప్లాయ్‌మెంట్ మరియు మూల్యాంకన సేవలు | GitHub Actions లేదా Azure DevOpsలో కాన్ఫిగరేషన్‌ను మళ్లీ ఉపయోగించండి |
| **ఖర్చు నిర్వహణ** | ప్రాథమిక పర్యవేక్షణ | పర్యావరణానికి అనుగుణమైన ఖర్చు ఆప్టిమైజేషన్ |

## ముందస్తు అవసరాలు

- తగిన అనుమతులు ఉన్న Azure సబ్‌స్క్రిప్షన్
- GA Foundry వర్క్‌ఫ్లో కోసం Azure Developer CLI 1.37.0 లేదా తదుపరి సంస్కరణ
- Microsoft Foundry Models సేవలకు ప్రాప్యత
- Microsoft Foundryపై ప్రాథమిక అవగాహన

> **Foundry GA నవీకరణ (2026-11-09):** ఈ `microsoft.foundry` ఎక్స్‌టెన్షన్ బండిల్ 1.0 సంస్కరణకు చేరుకుని, సాధారణ లభ్యతలోకి వచ్చింది: [నవంబర్ 5, 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). దిగువ సూచనలు ఆ ప్రకటనను, దానికి లింక్ చేసిన Microsoft Learn త్వరితప్రారంభ మార్గదర్శిని అనుసరిస్తాయి. ఇది డాక్యుమెంటేషన్ సమీక్ష మాత్రమే; ప్రత్యక్ష డిప్లాయ్‌మెంట్ ధృవీకరణ కాదు. ఐచ్ఛిక ప్రివ్యూ ఫీచర్లు, విడిగా విడుదలయ్యే ఎక్స్‌టెన్షన్‌లు వాటి స్వంత విడుదల స్థితిలోనే ఉంటాయి.

**నేర్చుకునే ఫలితాలు:** GA బండిల్‌ను ఇన్‌స్టాల్ చేయడం, ఏజెంట్‌ను సమీక్షించడం `azure.yaml`, స్థానిక మరియు డిప్లాయ్ చేసిన ప్రతిస్పందనలను పోల్చడం, అలాగే మూల్యాంకనం, CI/CD, శుభ్రపరిచే పరిమితులను వివరించడం. ఏజెంట్‌ను దశలవారీగా డిప్లాయ్ చేయడానికి, [హోస్ట్ చేసిన ఏజెంట్ మార్గదర్శిని](#hosted-agent-walkthrough-ga)ను చూడండి. దిగువ వనరుల భాగాలు ఇతర అనుసంధాన నమూనాలను వివరిస్తాయి.

## ప్రధాన అనుసంధాన నమూనాలు

**ఉదాహరణల పరిధి:** దిగువ Bicep భాగాలు ఉదాహరణ కోసం మాత్రమే; ఇవి పూర్తిస్థాయి డిప్లాయ్ చేయగల టెంప్లేట్ కావు. వీటిని కలిపే టెంప్లేట్ పేర్లు, `location`, సూచించిన వనరులు, గుర్తింపులు, అవుట్‌పుట్‌లు, అప్లికేషన్ హోస్టింగ్‌ను నిర్వచించాలి. అమలు చేయగల ప్రారంభ నమూనా కోసం లింక్ చేసిన ఉదాహరణను ఉపయోగించండి. Bash ఉదాహరణలకు, `azd auth login`.

### నుంచి వేరుగా Azure CLI ప్రామాణీకరణ అవసరం.

**నమూనా 1: Microsoft Foundry Models అనుసంధానం**: వినియోగ సందర్భం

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

**Microsoft Foundryలోని Azure OpenAI మోడళ్లతో చాట్ అప్లికేషన్‌లను డిప్లాయ్ చేయడం (మౌలిక సదుపాయాలు):**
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

కాల్ చేసే గుర్తింపుకు అనుబంధిత మేనేజ్‌డ్ ఐడెంటిటీ, `Cognitive Services OpenAI User` ఖాతా పరిధిలో అవసరం; కీలు నిలిపివేయడం వల్ల ప్రాప్యత లభించదు. డిప్లాయ్ చేయడానికి ముందు ప్రాంతం/మోడల్/SKU లభ్యత, కోటాను తనిఖీ చేయండి.

### నమూనా 2: AI Search + RAG అనుసంధానం

**వినియోగ సందర్భం**: రిట్రీవల్-ఆగ్మెంటెడ్ జనరేషన్ (RAG) అప్లికేషన్‌లను డిప్లాయ్ చేయడం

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

ఈ అనుసంధానం కోసం `Microsoft.Search/searchServices/dataConnections` ARM వనరు లేదు. మద్దతు ఉన్న Search డేటా-ప్లేన్ APIల ద్వారా Search సూచిక, డేటా సోర్స్, ఇండెక్సర్/స్కిల్‌సెట్ లేదా వెక్టరైజర్‌ను కాన్ఫిగర్ చేయండి. Search ఎంబెడ్డింగ్ మోడల్‌ను పిలిస్తే, దాని మేనేజ్‌డ్ ఐడెంటిటీని ప్రారంభించి, సంబంధిత మోడల్ పాత్రను కేటాయించి, దాని ఎంబెడ్డింగ్ స్కిల్‌ను కాన్ఫిగర్ చేయండి/వెక్టరైజర్. చూడండి: [ఏకీకృత వెక్టరైజేషన్](https://learn.microsoft.com/azure/search/vector-search-integrated-vectorization).

### నమూనా 3: Document Intelligence అనుసంధానం

**వినియోగ సందర్భం**: డాక్యుమెంట్ ప్రాసెసింగ్ మరియు విశ్లేషణ వర్క్‌ఫ్లోలు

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

## 🔧 కాన్ఫిగరేషన్ నమూనాలు

### పర్యావరణ వేరియబుల్స్ సెటప్

డాక్యుమెంట్ చేసిన AZD సెట్టింగ్‌లు మినహా, ఉదాహరణకు `AZURE_LOCATION`, ఇవి **కస్టమ్ టెంప్లేట్ ఇన్‌పుట్ పేర్లు**. టెంప్లేట్/పారామీటర్ మరియు హోస్ట్-పర్యావరణ మ్యాపింగ్‌ల ద్వారా వాటిని వినియోగించేంతవరకు ఇవి ఎలాంటి ప్రభావం చూపవు. `azure-search-openai-demo`కోసం, `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` మరియు `AZURE_SEARCH_SERVICE_SKU` వంటి దాని అసలు పేర్లనే ఉపయోగించండి. మోడల్ సామర్థ్యం అనేది ఖాతా SKU కాదు.

**ప్రొడక్షన్ కాన్ఫిగరేషన్:**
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

**అభివృద్ధి కాన్ఫిగరేషన్:**
```bash
# Cost-optimized settings for development
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set AZURE_DOCUMENT_INTELLIGENCE_SKU "F0"  # Free tier
```

### Key Vaultతో సురక్షిత కాన్ఫిగరేషన్

స్థానిక కీ ప్రామాణీకరణను నిలిపివేసి Entra IDని ఉపయోగించడం ఉత్తమం. కింది విధానం కేవలం **పాత కీ-ప్రామాణీకరణ ప్రత్యామ్నాయం** మాత్రమే. దీనికి కీ ప్రామాణీకరణ ప్రారంభించిన ఖాతా, దాని హోస్ట్‌కు జోడించిన అప్లికేషన్ ఐడెంటిటీ, పనిచేసే Key Vault ప్రాప్యత అవసరం/నెట్‌వర్కింగ్. కీని తిరిగి పొందడాన్ని `disableLocalAuth: true` తో కలిపి ఉపయోగించి, కీ-ఆధారిత కాల్‌లు పనిచేస్తాయని ఆశించవద్దు.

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

## డిప్లాయ్‌మెంట్ వర్క్‌ఫ్లోలు

### Foundry కోసం AZD ఎక్స్‌టెన్షన్‌లు

GA వర్క్‌ఫ్లో కోసం, ప్రధాన ఎక్స్‌టెన్షన్‌లను ఒక్కొక్కటిగా కలిపే బదులు `microsoft.foundry` బండిల్‌ను ఇన్‌స్టాల్ చేయండి:

```bash
# Check the core CLI, then sign in and install the GA bundle
azd version
azd auth login
azd ext install microsoft.foundry

# Verify installation and update the bundle when needed
azd ext list --installed
azd ext upgrade microsoft.foundry
```

ఈ బండిల్ agents, connections, inspector, projects, routines, skills, toolboxesలను ఇన్‌స్టాల్ చేస్తుంది. ఇది `microsoft.foundry` కమాండ్ గ్రూప్‌ను జోడించదు. అవసరమైనప్పుడు evaluations, datasets, fine-tuning, custom modelsలను విడిగా ఇన్‌స్టాల్ చేయండి. చూడండి: [ఎక్స్‌టెన్షన్ ప్యాకేజింగ్ సూచన](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions).

### హోస్ట్ చేసిన ఏజెంట్ మార్గదర్శిని (GA)

ఒక **హోస్ట్ చేసిన ఏజెంట్** మీ ఏజెంట్ కోడ్‌ను Foundry నిర్వహించే కంప్యూట్‌లో నడుపుతుంది. ఈ అభ్యాసంలో అప్‌స్ట్రీమ్‌లోని ప్రాథమిక Python Agent Framework Responses API నమూనాను ఉపయోగిస్తాం; ఇతర పాఠాల్లోని పాత Agent Service SDK భాగాలను కాదు.

#### 1. సిద్ధం చేసి ప్రారంభించండి

ఈ కోర్సు చెక్‌అవుట్‌కు వెలుపల ఖాళీ డైరెక్టరీని ఉపయోగించండి. Python 3.13 లేదా తదుపరి సంస్కరణను, అలాగే ప్రస్తుత [uv విడుదలను](https://docs.astral.sh/uv/getting-started/installation/)ఇన్‌స్టాల్ చేయండి. స్వతంత్రంగా ఇన్‌స్టాల్ చేసిన uvలో `uv self update`ను ఉపయోగించవచ్చు. వనరులను సృష్టించే ముందు మీ సబ్‌స్క్రిప్షన్, ప్రాంతంలో [హోస్ట్ చేసిన ఏజెంట్ అనుమతులు](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions), మోడల్ లభ్యత, కోటాను తనిఖీ చేయండి. Azure వనరులు, స్థానిక మోడల్ కాల్‌లకు ఛార్జీలు వర్తిస్తాయి.

పై సూచనల ప్రకారం `azd auth login` మరియు బండిల్ ఇన్‌స్టాలేషన్‌ను పూర్తి చేయండి. స్థానిక నమూనా కోడ్ `DefaultAzureCredential`ను ఉపయోగిస్తుంది; Azure CLI ఆధారాలను ఉపయోగిస్తే, `az login` తో సైన్ ఇన్ చేయండి. AZD ఉపయోగిస్తున్న అదే ఖాతా, టెనెంట్‌ను ఎంచుకోండి. AZD సైన్-ఇన్ మాత్రమే Azure CLIలో సైన్-ఇన్ చేసినట్లుకాదు.

Bash లేదా PowerShellలో ఈ ఒక్క లైన్ కమాండ్‌ను అమలు చేయండి:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

కొత్త లేదా ఇప్పటికే ఉన్న Foundry ప్రాజెక్ట్‌ను, ఉద్దేశించిన సబ్‌స్క్రిప్షన్ మరియు ప్రాంతాన్ని ఎంచుకోండి. మోడల్ డిప్లాయ్‌మెంట్‌ను మళ్లీ ఉపయోగించడానికి, ప్రారంభ కమాండ్‌కు `--model-deployment <existing-deployment-name>` ను జోడించి, **దాన్ని అమలు చేయడానికి ముందే**, ఉన్న ప్రస్తుత ప్రాజెక్ట్‌ను ఎంచుకోండి. మిగతా కమాండ్‌ల కోసం, రూపొందించిన `azure.yaml` ఉన్న డైరెక్టరీలోనే ఉండండి.

#### 2. డిప్లాయ్‌మెంట్ నిర్వచనాన్ని సమీక్షించండి

ను తెరిచి, `azure.yaml` లోని ఈ సెట్టింగ్‌లను గుర్తించండి: [అప్‌స్ట్రీమ్ నమూనా](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml):

| సెట్టింగ్ | ఏమి తనిఖీ చేయాలి |
|---------|---------------|
| `host: azure.ai.project` మరియు `deployments` | ఉద్దేశించిన Foundry ప్రాజెక్ట్, మోడల్ పేరు, సంస్కరణ, డిప్లాయ్‌మెంట్ SKU, సామర్థ్యం |
| `host: azure.ai.agent` మరియు `project` | హోస్ట్ చేసిన ఏజెంట్, దాని సోర్స్ ఉన్న డైరెక్టరీ |
| `codeConfiguration` | Python రన్‌టైమ్, ఎంట్రీ పాయింట్; సమీక్షించిన నమూనా వీటిని ఉపయోగిస్తుంది: `python_3_13` మరియు `main.py` |
| `uses` | Foundry ప్రాజెక్ట్ సేవపై ఆధారపడటం |
| `container.resources` | కోడ్‌ను రిమోట్‌గా నిర్మించినప్పటికీ, CPU మరియు మెమరీ కేటాయింపు |
| `env` | మోడల్ డిప్లాయ్‌మెంట్ మ్యాపింగ్, `PYTHONNOUSERSITE: "1"` యూజర్-సైట్ ప్యాకేజీలను లోడ్ చేయకుండా నిలిపివేయడానికి |
| `infra.provider` | `microsoft.foundry`, అవసరమైన మౌలిక సదుపాయాలను రూపొందిస్తుంది |

సమీక్షించిన `azure.yaml` మరియు ఏజెంట్ కోడ్‌ను కలిపి కమిట్ చేయండి. ప్రారంభించడానికి చేతితో రాసిన మౌలిక సదుపాయాల ఫైళ్లు అవసరం లేదు; సవరించగల ప్రొవిజనింగ్ ఫైళ్లు కావాలంటే, [మౌలిక సదుపాయాలను బయటకు తీసే విధానం](https://learn.microsoft.com/azure/foundry/agents/concepts/cli-infrastructure) ను అనుసరించి Bicep లేదా Terraformకు మార్చుకుని, `azd provision`ను ఉపయోగించడం కొనసాగించండి. ఆధారాలను లేదా `.azure/` పర్యావరణ స్థితిని కమిట్ చేయవద్దు.

#### 3. ప్రొవిజన్ చేసి స్థానికంగా పరీక్షించండి

```bash
azd provision
azd ai agent run
```

మళ్లీ ఉపయోగిస్తున్న ప్రాజెక్ట్‌లో కూడా ప్రొవిజనింగ్ ద్వారా లేని మోడల్ డిప్లాయ్‌మెంట్‌లు సృష్టించబడవచ్చు **అయినప్పటికీ**. మోడల్ ప్రాంప్ట్‌లను సమీక్షించి, Global Standard లేదా Data Zone Standard వంటి అందుబాటులో ఉన్న ఆన్‌లైన్ డిప్లాయ్‌మెంట్ రకాన్ని ఎంచుకోండి; కోటా, ప్రాంతీయ మద్దతు మారుతూ ఉంటాయి.

స్థానిక రన్ డిపెండెన్సీలను సిద్ధం చేసి, **Agent Inspector**, ను తెరుస్తుంది. అక్కడ అభ్యర్థనలు, ప్రతిస్పందనలు, టూల్/మోడల్ కార్యకలాపాలను పరిశీలించవచ్చు. దాన్ని నడుస్తూనే ఉంచి, అదే ప్రాజెక్ట్ డైరెక్టరీలో రెండో టెర్మినల్‌ను తెరవండి:

```bash
azd ai agent invoke --local "Explain one benefit of keeping agent deployment settings with application code."
```

**తనిఖీ:** మీకు సందర్భోచితమైన ప్రతిస్పందన అందుతోందని, దానికి సంబంధించిన స్థానిక కార్యకలాపాన్ని పరిశీలించగలరని నిర్ధారించండి. స్థానిక అమలు కూడా మీ Azure మోడల్ డిప్లాయ్‌మెంట్‌ను పిలుస్తుంది; ఇది ఆఫ్‌లైన్ లేదా ఉచిత పరీక్ష కాదు. కృత్రిమ ప్రాంప్ట్‌లను ఉపయోగించి, Inspector అవుట్‌పుట్‌లో రహస్యങ്ങളనో సున్నితమైన డేటానో బహిర్గతం చేయవద్దు.

#### 4. డిప్లాయ్ చేసి పోల్చండి

పూర్తయ్యాక Ctrl+Cతో స్థానిక రన్‌ను ఆపండి. రిమోట్‌గా పిలిచే ముందు, ప్రాజెక్ట్‌లోని [Application Insights కనెక్షన్, ట్రేస్‌లను చదివే ప్రాప్యత](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources#connect-application-insights-for-agent-tracing).

```bash
azd deploy
azd ai agent invoke "Explain one benefit of keeping agent deployment settings with application code."
```

ను కాన్ఫిగర్ చేయండి లేదా ధృవీకరించండి. కోడ్ డిప్లాయ్‌మెంట్ మోడ్‌లో, AZD సోర్స్‌ను అప్‌లోడ్ చేసి రిమోట్ Foundry బిల్డ్ చేస్తుంది; ఈ మార్గానికి స్థానిక కంటైనర్ బిల్డ్ అవసరం లేదు. డిప్లాయ్‌మెంట్ అవుట్‌పుట్‌లో ప్లేగ్రౌండ్, ఎండ్‌పాయింట్ లింక్‌లు ఉంటాయి. డిప్లాయ్ చేసిన ఏజెంట్ నుంచి ప్రతిస్పందన వచ్చిందని, దాని క్లౌడ్ ట్రేస్ ఉందని ధృవీకరించండి; Inspectorలోని స్థానిక ఈవెంట్‌లు మాత్రమే క్లౌడ్ ట్రేసింగ్ పనిచేస్తోందని నిరూపించవు.

తర్వాతి మార్పుల కోసం, మద్దతు ఉన్న హోస్ట్ చేసిన ఏజెంట్ కాన్ఫిగరేషన్‌ను `azd deploy --preview`తో సమీక్షించండి. లాగ్‌లను `azd ai agent monitor --follow`తో స్ట్రీమ్ చేయండి; సెటప్ లేదా ప్రాప్యత సమస్యలను `azd ai agent doctor`తో నిర్ధారించండి. డిప్లాయ్‌మెంట్ ప్రివ్యూ అనేది పూర్తి మౌలిక సదుపాయాల లేదా భద్రతా సమీక్ష కాదు.

#### 5. పునరావృతం చేయగల నాణ్యత తనిఖీని జోడించండి

విడిగా విడుదలైన evaluations ఎక్స్‌టెన్షన్‌ను ఇన్‌స్టాల్ చేసి, పరీక్షా ఆస్తుల ముసాయిదాను రూపొందించండి:

```bash
azd ext install azure.ai.evaluations
azd ai eval generate
```

ఏజెంట్ ఉద్దేశించిన ప్రవర్తనను వివరించి, **Dataset మరియు evaluator**, ను ఎంచుకుని, **ఎంపికను**. ఆన్ చేయండి. మూల్యాంకనాన్ని కాన్ఫిగర్ చేయడానికి ముందు, మద్దతు లేని ప్రశ్నకు సంబంధించిన కేసుతో సహా రూపొందించిన కేసులను, గ్రేడింగ్ ప్రమాణాన్ని సమీక్షించి సవరించండి:

```bash
azd ai eval init --name quality
```

సమీక్షించిన డేటాసెట్, ప్రమాణాన్ని ఎంచుకుని, న్యాయనిర్ణేత మోడల్ డిప్లాయ్‌మెంట్‌ను ధృవీకరించండి. `evals/azure.eval.yaml` ను, దాని evaluation-service సూచనను `azure.yaml`లో పరిశీలించి, ఆస్తులను నమోదు చేసి అమలు చేయండి:

```bash
azd up
azd ai eval run start --eval quality
```

స్కోర్‌లను, విఫలమైన లేదా లోపం వచ్చిన కేసులను పరిశీలించండి; మూల్యాంకనం పూర్తయిందంటే అది నాణ్యతలో ఉత్తీర్ణమైందని కాదు. రూపొందించడం, స్కోర్ చేయడం రెండింటికీ మోడల్ ఛార్జీలు వర్తిస్తాయి. బృంద సభ్యులు మార్పులను పోల్చగలిగేలా, రహస్యాలు లేని కాన్ఫిగరేషన్, డేటాసెట్‌లు, ప్రమాణాలను కమిట్ చేయండి. `azd ai agent optimize` అనుకూలమైన మూల్యాంకనాన్ని బేస్‌లైన్‌గా మళ్లీ ఉపయోగించవచ్చు; అయితే అభ్యర్థులను స్పష్టంగా డిప్లాయ్ చేసే ముందు సమీక్షించండి. చూడండి: [నాణ్యత గేట్లు మరియు మార్పిడి](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) పాత ప్రాజెక్ట్‌లు, CI కోసం.

#### 6. CIలో వర్క్‌ఫ్లోను మళ్లీ ఉపయోగించండి/CD

విజయవంతమైన `azd up`తర్వాత, `azd pipeline config` ను అమలు చేసి, రూపొందించిన GitHub Actions లేదా Azure DevOps వర్క్‌ఫ్లోను సమీక్షించండి. రన్నర్‌లో `microsoft.foundry` ను, మూల్యాంకనాలు అమలు చేస్తే `azure.ai.evaluations` ను ఇన్‌స్టాల్ చేయండి. రూపొందించిన checkout, సైన్-ఇన్, పర్యావరణ సెట్టింగ్‌లను అలాగే ఉంచండి; ఇన్‌స్టాలేషన్ ఒక్కటే పైప్‌లైన్‌కు ప్రామాణీకరణ కల్పించదు.

ప్రతి దశకు వేరే AZD పర్యావరణాన్ని ఉపయోగించి, పైప్‌లైన్ ఐడెంటిటీకి అవసరమైన వనరులు, Foundry అనుమతులు ఇవ్వండి. ఆధారాలను పైప్‌లైన్ సీక్రెట్‌లలో ఉంచండి లేదా ఫెడరేటెడ్ ఐడెంటిటీని ఉపయోగించండి. మూల్యాంకన ఆస్తులను కమిట్ చేసి, సూచించిన డేటాసెట్‌లను/మూల్యాంకకులను ఐడెంటిటీ ప్రాప్యత చేయగలదని ధృవీకరించండి. చూడండి: [కోర్సు పైప్‌లైన్ ఉదాహరణ](../chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration) మరియు [Foundry CI/CD గైడ్](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli).

#### 7. జాగ్రత్తగా శుభ్రం చేయండి

ఈ **పర్యావరణం సృష్టించిన కొత్త ప్రాజెక్ట్‌ కోసం**, ద్వారా జాబితా చేసిన వనరులను సమీక్షించండి `azd down` నిర్ధారించే ముందు: ఇది రిసోర్స్ గ్రూప్‌లోని ప్రతిదానితో సహా ఆ గ్రూప్‌ను తొలగిస్తుంది.

ఇప్పటికే ఉన్న **ప్రాజెక్ట్‌ కోసం**, `azd down` ప్రాజెక్ట్‌, హోస్ట్ చేసిన ఏజెంట్, ఇతర వనరులను అలాగే ఉంచుతుంది. మీకు చెందిన, అవసరం లేని వనరులను మాత్రమే తొలగించడానికి [త్వరితప్రారంభ శుభ్రపరిచే సూచనలను](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources)అనుసరించండి; ఒక్క అభ్యాసాన్ని శుభ్రం చేయడానికి భాగస్వామ్య రిసోర్స్ గ్రూప్‌ను తొలగించవద్దు.

**పూర్తి చేసినట్లు నిర్ధారించుకోండి:** స్థానిక, క్లౌడ్ ప్రవర్తనను ఏ సెట్టింగ్‌లు నియంత్రిస్తాయో వివరించండి; స్థానిక, డిప్లాయ్ చేసిన ప్రతిస్పందనలను చూపండి; మూల్యాంకన ఫలితాన్ని సమీక్షించండి; శుభ్రపరిచిన తర్వాత ఏ వనరులు మిగిలి ఉంటాయో గుర్తించండి.

### ఐచ్ఛికం: Microsoft Foundry Skillతో ప్రాథమిక నిర్మాణం

మీ కోడింగ్ ఏజెంట్ హోస్ట్ కోసం [Microsoft Foundry Skill](https://learn.microsoft.com/azure/foundry/how-to/develop/use-microsoft-foundry-skill) ను ఇన్‌స్టాల్ చేసి, వేరే ఖాళీ ఫోల్డర్‌ను తెరవండి. కోడ్ డిప్లాయ్‌మెంట్ మోడ్‌లో ప్రాథమిక Python Agent Framework Responses API నమూనాను ప్రాథమిక నిర్మాణం చేయమని, రూపొందించిన `azure.yaml`ను వివరించమని, సబ్‌స్క్రిప్షన్, ప్రాంతం, ప్రాజెక్ట్, మోడల్ డిప్లాయ్‌మెంట్‌ను సూచించమని అడగండి. Azure వనరులు సృష్టించే ముందు ఆమోదం తప్పనిసరి చేయండి **; స్థానిక పరీక్షను అభ్యర్థించి,**, డిప్లాయ్‌మెంట్‌కు ముందు ఆపండి. దాని అవుట్‌పుట్‌ను సమీక్షించి, సిద్ధమైనప్పుడే పై డిప్లాయ్‌మెంట్ దశలను కొనసాగించండి.

ఇప్పటికే ఉన్న ప్రాజెక్ట్‌ల కోసం, `--template`/`-t` తొలగించబడుతున్న `--manifest`/`-m` స్పెల్లింగ్‌ను భర్తీ చేస్తుంది; ఫ్లాగ్‌ను మార్చడం వల్ల పాత మానిఫెస్ట్‌లు లేదా నెస్టెడ్ ఏజెంట్ కాన్ఫిగరేషన్‌లు మైగ్రేట్ కావు. చూడండి: [AI CLI రిఫరెన్స్](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init).

### ఒకే కమాండ్‌తో డిప్లాయ్‌మెంట్

```bash
# Deploy everything with one command
azd up

# Or deploy incrementally
azd provision  # Infrastructure only
azd deploy     # Application only

# For long-running AI app deployments in azd 1.23.11+
azd deploy --timeout 1800
```

### పర్యావరణ-నిర్దిష్ట డిప్లాయ్‌మెంట్‌లు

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

## మానిటరింగ్ మరియు పరిశీలనీయత

### Application Insights ఇంటిగ్రేషన్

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

ఇది Insights రిసోర్స్‌ను ఏర్పాటు చేస్తుంది; టెలిమెట్రీ ఇన్‌స్ట్రుమెంటేషన్‌ను కాదు. మీ యాప్ అవుట్‌బౌండ్ మోడల్-కాల్ స్పాన్‌లను పంపడం ప్రారంభించిన తర్వాత, Application Insights Logs‌లో ఈ ఉదాహరణ క్వెరీని అమలు చేయండి (ఫిల్టర్‌ను మీ వాస్తవ స్పాన్ పేర్లకు అనుగుణంగా మార్చండి):

```kusto
dependencies
| where target contains "openai"
| summarize RequestCount = count(), AvgDuration = avg(duration),
    SuccessRate = countif(success == true) * 100.0 / count()
  by bin(timestamp, 5m)
```

### ఖర్చు పర్యవేక్షణ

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

నిజమైన గ్రహీతను ఉపయోగించి, బిల్లింగ్ స్కోప్ అనుమతులను ధృవీకరించండి. బడ్జెట్ హెచ్చరికలను పంపుతుంది; ఖర్చుపై పరిమితి విధించదు.

## 🔐 భద్రతకు సంబంధించిన ఉత్తమ పద్ధతులు

### Managed Identity కాన్ఫిగరేషన్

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

### నెట్‌వర్క్ భద్రత

ఈ ఎండ్‌పాయింట్ ఫ్రాగ్మెంట్‌కు ప్రైవేట్ DNS జోన్ కూడా అవసరం/గ్రూప్, VNet లింక్‌లు, అప్లికేషన్ VNet కనెక్టివిటీ, అలాగే స్పష్టమైన పబ్లిక్-యాక్సెస్ విధానం. ప్రైవేట్ ఎండ్‌పాయింట్‌ను మాత్రమే సృష్టించడం వల్ల పబ్లిక్ యాక్సెస్ నిలిపివేయబడదు.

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

## పనితీరు ఆప్టిమైజేషన్

### క్యాషింగ్ వ్యూహాలు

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

Azure Cache for Redis Basic/Standard/Premium దశలవారీగా తొలగించబడుతోంది [తొలగింపు దశలో ఉంది](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq); కొత్త డిప్లాయ్‌మెంట్‌ల కోసం Azure Managed Redis‌ను ఉపయోగించి, దాని ప్రస్తుత టెంప్లేట్‌ను అనుసరించండి/ఆథెంటికేషన్ మార్గదర్శకం. క్యాష్ చేసిన AI ప్రతిస్పందనలను ఆథరైజేషన్, మోడల్/సూచనలు, డేటా వెర్షన్ ఆధారంగా వేరు చేసి, గడువు నిర్ణయించండి; కేవలం క్వెరీ టెక్స్ట్ ఆధారంగా ప్రైవేట్ ప్రతిస్పందనలను ఎప్పుడూ పంచుకోవద్దు.

### ఆటో-స్కేలింగ్ కాన్ఫిగరేషన్

**పాక్షిక రిసోర్స్:** ఈ స్కేల్/ఇన్‌గ్రెస్ సెట్టింగ్‌లను managed environment, కంటైనర్ ఇమేజ్, రిసోర్స్ పరిమితులు ఉన్న పూర్తి Container App‌లో విలీనం చేయండి. మరిన్ని రెప్లికాలు మోడల్ కోటాను పెంచవు.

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

## సాధారణ సమస్యల పరిష్కారం

### సమస్య 1: OpenAI కోటా మించిపోయింది

**లక్షణాలు:**
- కోటా లోపాలతో డిప్లాయ్‌మెంట్ విఫలమవుతుంది
- అప్లికేషన్ లాగ్‌లలో 429 లోపాలు

**పరిష్కారాలు:**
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

పై సామర్థ్య వేరియబుల్, దాన్ని ఉపయోగించేలా అనుసంధానించిన కస్టమ్ టెంప్లేట్‌కు మాత్రమే వర్తిస్తుంది. RAG నమూనా కోసం, దీన్ని ఉపయోగించండి `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`ను మార్చి ఇప్పటికే ఉన్న రిసోర్స్‌లను అక్కడికక్కడే తరలించవద్దు; కొత్త ప్రాంతం కోసం ప్రత్యేక పర్యావరణాన్ని సృష్టించి, మైగ్రేషన్ మరియు `AZURE_LOCATION` శుభ్రపరిచే/చర్యలను ప్లాన్ చేయండి.

### సమస్య 2: ఆథెంటికేషన్ వైఫల్యాలు

**లక్షణాలు:**
- 401/AI సేవలను పిలిచేటప్పుడు 403 లోపాలు
- "యాక్సెస్ నిరాకరించబడింది" సందేశాలు

**పరిష్కారాలు:**
```bash
# Verify role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Check managed identity configuration
az containerapp identity show --name YOUR_APP --resource-group YOUR_RG

# Validate Key Vault access
az keyvault secret show --vault-name YOUR_KV --name openai-api-key --query id -o tsv
```

### సమస్య 3: మోడల్ డిప్లాయ్‌మెంట్ సమస్యలు

**లక్షణాలు:**
- డిప్లాయ్‌మెంట్‌లో మోడల్‌లు అందుబాటులో లేవు
- నిర్దిష్ట మోడల్ వెర్షన్‌లు విఫలమవుతున్నాయి

**పరిష్కారాలు:**
```bash
# List available models by region
az cognitiveservices model list --location eastus

# Update model version in bicep template
# Check model capacity requirements
```

## ఉదాహరణ టెంప్లేట్‌లు

ఇవి ప్రత్యామ్నాయాలు; వరుసగా అమలు చేయాల్సిన కమాండ్‌లు కావు. ప్రతి దానిని వేరే ఖాళీ డైరెక్టరీలో ప్రారంభించండి. స్పష్టంగా పేర్కొన్న `.` గమ్యం, ప్రస్తుత డైరెక్టరీలోనే ప్రారంభించడానికి వీలు కల్పిస్తుంది; లేకపోతే, మీ షెల్ పని చేసే డైరెక్టరీని మార్చకుండా, ప్రస్తుత AZD టెంప్లేట్ పేరు గల చైల్డ్ డైరెక్టరీని సృష్టించవచ్చు.

### RAG చాట్ అప్లికేషన్ (Python)

**రిపాజిటరీ**: [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo)

**సేవలు**: Azure OpenAI + Azure AI Search + Azure Container Apps + Azure Blob Storage

**వివరణ**: Azure AI Search రిట్రీవల్‌తో, మీ డాక్యుమెంట్‌ల గురించి ప్రశ్నలు అడగడానికి రూపొందించిన RAG చాట్ రిఫరెన్స్ అప్లికేషన్. ఉపయోగించే ముందు ప్రస్తుత నమూనా మద్దతిచ్చే మోడల్‌లు, ఐచ్ఛిక ఫీచర్‌లు, ఖర్చు మార్గదర్శకం, ప్రొడక్షన్‌కు సిద్ధం చేసే అంశాలను సమీక్షించండి; నమూనాను డిప్లాయ్ చేయడం వల్ల అప్లికేషన్ ప్రొడక్షన్‌కు సిద్ధం కాదు.

**త్వరిత ప్రారంభం**:
```bash
azd init --template azure-search-openai-demo .
azd up
```

### RAG చాట్ అప్లికేషన్ (.NET)

**రిపాజిటరీ**: [azure-search-openai-demo-csharp](https://github.com/Azure-Samples/azure-search-openai-demo-csharp)

**సేవలు**: Azure OpenAI + Azure AI Search + Azure Container Apps + Semantic Kernel

**వివరణ**: .NET/C# Python RAG చాట్ నమూనాకు సమానమైనది. ASP.NET Core Minimal API మరియు Blazor WebAssembly ఫ్రంట్‌ఎండ్‌తో రూపొందించబడింది. వాయిస్ చాట్, GPT-4o-mini విజన్ మద్దతు, అలాగే సహచర .NET MAUI Blazor Hybrid డెస్క్‌టాప్/మొబైల్ క్లయింట్‌ను కలిగి ఉంది.

**త్వరిత ప్రారంభం**:
```bash
azd init --template azure-search-openai-demo-csharp .
azd up
```

### RAG చాట్ అప్లికేషన్ (Java)

**రిపాజిటరీ**: [azure-search-openai-demo-java](https://github.com/Azure-Samples/azure-search-openai-demo-java)

**సేవలు**: Azure OpenAI + Azure AI Search + Azure Container Apps / AKS + Langchain4J + Azure Cosmos DB

**వివరణ**: AI ఆర్కెస్ట్రేషన్ కోసం Langchain4J ఉపయోగించే RAG చాట్ నమూనా యొక్క Java వెర్షన్. మైక్రోసర్వీస్ ఈవెంట్-ఆధారిత ఆర్కిటెక్చర్, బహుళ సెర్చ్ వ్యూహాలకు మద్దతు ఇస్తుంది (టెక్స్ట్, వెక్టర్, హైబ్రిడ్), Azure Document Intelligence‌తో డాక్యుమెంట్ అప్‌లోడ్, అలాగే Azure Container Apps లేదా Azure Kubernetes Service‌లో డిప్లాయ్‌మెంట్‌కు మద్దతు ఇస్తుంది.

**త్వరిత ప్రారంభం**:
```bash
azd init --template azure-search-openai-demo-java .
azd up
```

### Microsoft Foundryతో ఎంటర్‌ప్రైజ్ రిటైల్ కోపైలట్

**రిపాజిటరీ**: [contoso-chat](https://github.com/Azure-Samples/contoso-chat)

**సేవలు**: Azure OpenAI + Microsoft Foundry + Prompty + Azure AI Search + Azure Container Apps + Azure Cosmos DB

**వివరణ**: Microsoft Foundry మరియు Prompty ఉపయోగించే, ప్రారంభం నుంచి చివరి వరకు రూపొందించిన రిటైల్ RAG కోపైలట్. ఉత్పత్తి కేటలాగ్, కస్టమర్ ఆర్డర్ డేటా ఆధారంగా సమాధానాలు ఇచ్చే Contoso Outdoor రిటైలర్ చాట్‌బాట్. పూర్తి GenAIOps వర్క్‌ఫ్లోను ప్రదర్శిస్తుంది — Promptyతో ప్రోటోటైప్ చేయడం, AI-సహాయక మూల్యాంకనాలతో అంచనా వేయడం, AZD ద్వారా Container Apps‌కు డిప్లాయ్ చేయడం.

**త్వరిత ప్రారంభం**:
```bash
azd init --template contoso-chat .
azd up
```

### క్రియేటివ్ రైటింగ్ మల్టీ-ఏజెంట్ అప్లికేషన్

**రిపాజిటరీ**: [contoso-creative-writer](https://github.com/Azure-Samples/contoso-creative-writer)

**సేవలు**: Azure OpenAI + Azure AI Agent Service + Bing Grounding + Azure AI Search + Azure Container Apps

**వివరణ**: Promptyతో AI ఏజెంట్ ఆర్కెస్ట్రేషన్‌ను ప్రదర్శించే మల్టీ-ఏజెంట్ నమూనా. ఇందులో పరిశోధన ఏజెంట్ (Azure AI Agent Service‌లో Bing Grounding)ఉత్పత్తి ఏజెంట్ (Azure AI Search)రచయిత ఏజెంట్, ఎడిటర్ ఏజెంట్ కలిసి సమగ్రంగా పరిశోధించిన వ్యాసాలను రూపొందిస్తారు. GitHub Actions‌లో మూల్యాంకనంతో కూడిన CI/CD కూడా ఉంది.

**త్వరిత ప్రారంభం**:
```bash
azd init --template contoso-creative-writer .
azd up
```

### సర్వర్‌లెస్ RAG చాట్ (JavaScript/TypeScript)

**రిపాజిటరీ**: [serverless-chat-langchainjs](https://github.com/Azure-Samples/serverless-chat-langchainjs)

**సేవలు**: Azure OpenAI + Azure Functions + Azure Static Web Apps + Azure Cosmos DB for NoSQL + LangChain.js

**వివరణ**: API కోసం Azure Functions, హోస్టింగ్ కోసం Azure Static Web Apps‌తో LangChain.js ఉపయోగించే పూర్తిగా సర్వర్‌లెస్ RAG చాట్‌బాట్. Azure Cosmos DBను వెక్టర్ స్టోర్‌గా, చాట్ చరిత్ర డేటాబేస్‌గా రెండింటికీ ఉపయోగిస్తుంది. ఉచితంగా పరీక్షించేందుకు Ollamaతో స్థానిక అభివృద్ధికి మద్దతు ఇస్తుంది.

**త్వరిత ప్రారంభం**:
```bash
azd init --template serverless-chat-langchainjs .
azd up
```

### మీ డేటాతో చాట్ సొల్యూషన్ యాక్సిలరేటర్

**రిపాజిటరీ**: [chat-with-your-data-solution-accelerator](https://github.com/Azure-Samples/chat-with-your-data-solution-accelerator)

**సేవలు**: Microsoft Foundry + Azure Container Apps (వెబ్/API/ఇన్‌జెషన్) + Cosmos DBతో Azure AI Search, లేదా pgvectorతో PostgreSQL

**వివరణ**: సైటేషన్‌లతో డాక్యుమెంట్ ఆధారిత చాట్ యాక్సిలరేటర్. ప్రస్తుత నమూనాలో React ఫ్రంట్‌ఎండ్, FastAPI బ్యాక్‌ఎండ్, Functions ఇన్‌జెషన్ వర్కర్‌లను Container Apps‌లో హోస్ట్ చేస్తారు; ఆర్కెస్ట్రేటర్ ఎంపికలు Agent Framework, LangGraph. డేటాబేస్/రిట్రీవల్ ఎంపికలను డిప్లాయ్‌మెంట్ సమయంలో ఎంచుకుంటారు. ఇది ప్రారంభించడానికి ఉపయోగపడే నమూనా మాత్రమే; వెంటనే ప్రొడక్షన్‌కు సిద్ధమయ్యే వ్యవస్థ కాదు. పాత App Service, Semantic Kernel లేదా Prompt Flow వెర్షన్‌లే ప్రస్తుత డిఫాల్ట్ అని భావించవద్దు.

**త్వరిత ప్రారంభం**:
```bash
azd init --template chat-with-your-data-solution-accelerator .
azd up
```

### AI ట్రావెల్ ఏజెంట్‌లు — మల్టీ-ఏజెంట్ MCP ఆర్కెస్ట్రేషన్

**రిపాజిటరీ**: [azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents)

**సేవలు**: Azure OpenAI + Microsoft Foundry + Azure Container Apps + MCP సర్వర్‌లు (.NET, Python, Java, TypeScript)

**వివరణ**: మూడు ఫ్రేమ్‌వర్క్‌లను ఉపయోగించే మల్టీ-ఏజెంట్ AI ఆర్కెస్ట్రేషన్ కోసం రిఫరెన్స్ అప్లికేషన్ (LangChain.js, LlamaIndex.TS, మరియు Microsoft Agent Framework). ఇందులో MCP (Model Context Protocol) సర్వర్‌లు నాలుగు భాషల్లో రూపొందించబడి, OpenTelemetry మానిటరింగ్‌తో సర్వర్‌లెస్ Azure Container Apps‌గా డిప్లాయ్ చేయబడతాయి.

**త్వరిత ప్రారంభం**:
```bash
azd init --template azure-ai-travel-agents .
azd up
```

> **మరిన్ని టెంప్లేట్‌లను చూడండి**: ప్రస్తుతం అందుబాటులో ఉన్న భాషలు, సందర్భాలకు చెందిన టెంప్లేట్‌ల కోసం [Awesome AZD AI Template Gallery](https://azure.github.io/awesome-azd/?tags=ai) ను సందర్శించండి. లింక్ చేసిన ప్రతి ఉదాహరణ బాహ్య రిపాజిటరీ; ఈ కోర్సులో స్థానికంగా అందించిన ఉదాహరణ కాదు. డిప్లాయ్‌మెంట్‌కు ముందు దాని ప్రస్తుత ముందస్తు అవసరాలు, ప్రొడక్షన్ మార్గదర్శకాలను పరిశీలించండి.

## తదుపరి దశలు

1. **ఉదాహరణలను ప్రయత్నించండి**: మీ వినియోగ సందర్భానికి సరిపోయే ముందే రూపొందించిన టెంప్లేట్‌తో ప్రారంభించండి
2. **మీ అవసరాలకు అనుగుణంగా మార్చండి**: ఇన్‌ఫ్రాస్ట్రక్చర్, అప్లికేషన్ కోడ్‌ను సవరించండి
3. **మానిటరింగ్‌ను జోడించండి**: సమగ్ర పరిశీలనీయతను అమలు చేయండి
4. **ఖర్చులను ఆప్టిమైజ్ చేయండి**: మీ బడ్జెట్‌కు అనుగుణంగా కాన్ఫిగరేషన్‌లను సర్దుబాటు చేయండి
5. **మీ డిప్లాయ్‌మెంట్‌ను సురక్షితం చేయండి**: ఎంటర్‌ప్రైజ్ భద్రతా విధానాలను అమలు చేయండి
6. **ప్రొడక్షన్ స్థాయికి విస్తరించండి**: బహుళ-ప్రాంత, అధిక లభ్యత ఫీచర్‌లను జోడించండి

## 🎯 ప్రాయోగిక వ్యాయామాలు

### వ్యాయామం 1: Microsoft Foundry Models చాట్ యాప్‌ను డిప్లాయ్ చేయండి (30 నిమిషాలు)
**లక్ష్యం**: AI చాట్ రిఫరెన్స్ అప్లికేషన్‌ను డిప్లాయ్ చేసి పరీక్షించండి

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

**విజయ ప్రమాణాలు:**
- [ ] కోటా లోపాలు లేకుండా డిప్లాయ్‌మెంట్ పూర్తవుతుంది
- [ ] బ్రౌజర్‌లో చాట్ ఇంటర్‌ఫేస్‌ను యాక్సెస్ చేయగలరు
- [ ] ప్రశ్నలు అడిగి AI ఆధారిత సమాధానాలు పొందగలరు
- [ ] Application Insights‌లో టెలిమెట్రీ డేటా కనిపిస్తుంది
- [ ] రిసోర్స్‌లను విజయవంతంగా తొలగించారు

**ఖర్చు:** డిప్లాయ్ చేయడానికి ముందు నమూనా యొక్క ప్రస్తుత ఖర్చు మార్గదర్శకం, ఎంచుకున్న SKUలను సమీక్షించండి. రిసోర్స్‌లు తొలగించే వరకు బిల్లింగ్ కొనసాగుతుంది; ప్రతి కాన్ఫిగరేషన్‌కూ వర్తించే స్థిరమైన 30 నిమిషాల ఖర్చు అంచనా లేదు.

### వ్యాయామం 2: బహుళ-మోడల్ డిప్లాయ్‌మెంట్‌ను కాన్ఫిగర్ చేయండి (45 నిమిషాలు)
**లక్ష్యం**: వేర్వేరు కాన్ఫిగరేషన్‌లతో అనేక AI మోడల్‌లను డిప్లాయ్ చేయండి

**ప్రారంభ స్థితి:** ఇప్పటికే ఉన్న Azure OpenAI ఖాతా, ఈ ఫైల్‌ను పిలవగల AZD resource-group మాడ్యూల్. మీ ఎడిటర్‌తో కింది కంటెంట్ ఉపయోగించి `infra/ai-models.bicep` ను సృష్టించండి. అది `infra/`.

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

కింద ఉందనే కారణంతోనే ఇది స్వయంచాలకంగా డిప్లాయ్ కాదు. ఖాతాను నిర్వహించే resource-group-స్కోప్ మాడ్యూల్ నుంచి, ఒక మాడ్యూల్ ఇన్వొకేషన్‌ను జోడించండి (సింబల్ పేరును మీ వాస్తవ ఖాతాకు అనుగుణంగా మార్చండి):

```bicep
module additionalModels 'ai-models.bicep' = {
  name: 'additional-models'
  params: {
    openAiAccountName: openAIAccount.name
  }
}
```

రెండు మాడ్యూల్‌లలోనూ ఒకే డిప్లాయ్‌మెంట్‌లను ప్రకటించవద్దు. AZD ఎంట్రీ పాయింట్ subscription-స్కోప్‌లో ఉంటే, దాని resource-group-స్కోప్ చైల్డ్ మాడ్యూల్ నుంచి దీన్ని పిలిచి, సంబంధిత పాత్‌ను సర్దుబాటు చేయండి. ఆ మాడ్యూల్‌ను `az bicep build --file <path-to-containing-module>`తో బిల్డ్ చేసి, ఆపై:

```bash
azd provision
az cognitiveservices account deployment list \
  --name YOUR_OPENAI_ACCOUNT --resource-group YOUR_RG \
  --query "[].{deployment:name,model:properties.model.name,version:properties.model.version,capacity:sku.capacity}" -o table
```

**విజయ ప్రమాణాలు:**
- [ ] అనేక మోడల్‌లు విజయవంతంగా డిప్లాయ్ అయ్యాయి
- [ ] వేర్వేరు సామర్థ్య సెట్టింగ్‌లు వర్తించాయి
- [ ] API ద్వారా మోడల్‌లను యాక్సెస్ చేయగలరు
- [ ] అప్లికేషన్ నుంచి రెండు మోడల్‌లనూ పిలవగలరు

### వ్యాయామం 3: ఖర్చు పర్యవేక్షణను అమలు చేయండి (20 నిమిషాలు)
**లక్ష్యం**: బడ్జెట్ హెచ్చరికలు, ఖర్చు ట్రాకింగ్‌ను ఏర్పాటు చేయండి

**ప్రారంభ స్థితి:** పైన ఉన్న బడ్జెట్ విధానం, resource-group-స్కోప్ ఇన్‌ఫ్రాస్ట్రక్చర్ మాడ్యూల్. మీ ఎడిటర్‌తో ఈ రిసోర్స్‌ను జోడించి, `budgetStartDate` ను మీ పరామితి మ్యాపింగ్ నుంచి పంపండి (ఇప్పటికే ప్రకటించి ఉంటే పరామితిని మళ్లీ ప్రకటించవద్దు). గ్రహీతను మార్చి, బడ్జెట్ రాయడానికి మీకు అనుమతి ఉందని నిర్ధారించండి.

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

అంచనా ఫలితం: ప్రతిస్పందనలో `amount: 200`తో పాటు రెండు పరిమితులు, మీ గ్రహీత ఉంటాయి. వాస్తవ ఛార్జీల కోసం పోర్టల్‌లో Cost Management‌ను పరిశీలించండి; ఖర్చు డేటా ఆలస్యంగా అందుతుంది, తక్కువ వ్యవధి గల వ్యాయామ సమయంలో హెచ్చరిక తప్పనిసరిగా రావాల్సిన అవసరం లేదు.

**విజయ ప్రమాణాలు:**
- [ ] Azureలో బడ్జెట్ హెచ్చరిక సృష్టించబడింది
- [ ] ఇమెయిల్ నోటిఫికేషన్‌లు కాన్ఫిగర్ చేయబడ్డాయి
- [ ] Azure Portal‌లో ఖర్చు డేటాను చూడగలరు
- [ ] బడ్జెట్ పరిమితులు తగిన విధంగా సెట్ చేయబడ్డాయి

## 💡 తరచుగా అడిగే ప్రశ్నలు

<details>
<summary><strong>అభివృద్ధి సమయంలో Microsoft Foundry Models ఖర్చులను ఎలా తగ్గించగలను?</strong></summary>

1. **ధరలను పరిశీలించండి**: Azure OpenAI మోడల్‌లకు నెలకు 50,000 టోకెన్‌లు ఉచితంగా లభిస్తాయనే సార్వత్రిక భత్యం లేదు
2. **సామర్థ్యాన్ని అవసరానికి సరిపడేలా నిర్ణయించండి**: సామర్థ్యం `10` ఈ Standard టెక్స్ట్ మోడల్‌లకు సాధారణంగా 10 TPM కాదు, 10,000 TPMను సూచిస్తుంది. ఈ రేట్ లిమిట్‌ను తగ్గించడం వల్ల ప్రతి టోకెన్ ధర తగ్గదు
3. **azd down ఉపయోగించండి**: అభివృద్ధి చేయని సమయంలో తాత్కాలిక రిసోర్స్‌లను తొలగించండి (ఇది కేటాయింపును నిలిపివేయడం కాదు)
4. **ప్రతిస్పందనలను క్యాష్ చేయండి**: పునరావృత క్వెరీల కోసం Redis క్యాష్‌ను అమలు చేయండి
5. **ప్రాంప్ట్ ఇంజినీరింగ్‌ను ఉపయోగించండి**: సమర్థవంతమైన ప్రాంప్ట్‌లతో టోకెన్ వినియోగాన్ని తగ్గించండి

```bash
# Development configuration
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
azd provision
# Caching requires application code and infrastructure; no universal AZD toggle.
```
</details>

<details>
<summary><strong>Microsoft Foundry Models, OpenAI API మధ్య తేడా ఏమిటి?</strong></summary>

**Microsoft Foundry Models**:
- ఎంటర్‌ప్రైజ్ భద్రత, సమ్మతి
- ప్రైవేట్ నెట్‌వర్క్ ఇంటిగ్రేషన్
- SLA హామీలు
- Managed Identity ఆథెంటికేషన్
- అధిక కోటాలు అందుబాటులో ఉన్నాయి

**OpenAI API**: ప్రత్యేక ప్రొవైడర్/సొంత మోడల్ లభ్యత, ధరలు, ఆథెంటికేషన్, ఎంటర్‌ప్రైజ్ కనెక్టివిటీ ఎంపికలు కలిగిన API ఆఫరింగ్. ప్రస్తుత ఆఫరింగ్‌లను పోల్చండి; ఇది పబ్లిక్ ఇంటర్నెట్‌కే పరిమితం లేదా మోడల్‌లను ఎల్లప్పుడూ ముందుగా విడుదల చేస్తుందని భావించవద్దు.

మీ సంస్థ అవసరాలకు అనుగుణంగా ఎంచుకోండి; ఈ కోర్సులోని Azure-నిర్దిష్ట managed identity, private-link ఉదాహరణలు Azureలో హోస్ట్ చేసిన సేవలకు వర్తిస్తాయి; ప్రతి మోడల్/Foundry కేటలాగ్‌లోని ప్రొవైడర్‌కు కాదు.
</details>

<details>
<summary><strong>Microsoft Foundry Models కోటా మించిపోయిన లోపాలను ఎలా పరిష్కరించాలి?</strong></summary>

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
<summary><strong>Microsoft Foundry Models‌తో నా స్వంత డేటాను ఉపయోగించవచ్చా?</strong></summary>

అవును! దీని కోసం **Azure AI Search** ను RAG (రిట్రీవల్ ఆగ్మెంటెడ్ జనరేషన్):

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

టెంప్లేట్ కోసం [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) ను చూడండి.
</details>

<details>
<summary><strong>AI మోడల్ ఎండ్‌పాయింట్‌లను ఎలా సురక్షితం చేయాలి?</strong></summary>

**ఉత్తమ పద్ధతులు**:
1. మేనేజ్‌డ్ ఐడెంటిటీని ఉపయోగించండి (API కీలు లేకుండా)
2. ప్రైవేట్ ఎండ్‌పాయింట్‌లను ప్రారంభించండి
3. నెట్‌వర్క్ సెక్యూరిటీ గ్రూప్‌లను కాన్ఫిగర్ చేయండి
4. రేట్ పరిమితిని అమలు చేయండి
5. సీక్రెట్‌ల కోసం Azure Key Vaultని ఉపయోగించండి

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

## కమ్యూనిటీ మరియు మద్దతు

- **Microsoft Foundry Discord**: [#Azure ఛానెల్](https://discord.gg/microsoft-azure)
- **AZD GitHub**: [సమస్యలు మరియు చర్చలు](https://github.com/Azure/azure-dev)
- **Microsoft Learn**: [అధికారిక డాక్యుమెంటేషన్](https://learn.microsoft.com/azure/ai-studio/)
- **ఏజెంట్ నైపుణ్యాలు**: [skills.shలో Microsoft Foundry నైపుణ్యం](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry) - మీ ఎడిటర్‌లో Azure + Foundry ఏజెంట్ నైపుణ్యాలను ఇన్‌స్టాల్ చేయండి `npx skills add microsoft/github-copilot-for-azure`

---

**అధ్యాయాల నావిగేషన్:**
- **📚 కోర్సు హోమ్**: [ప్రారంభకుల కోసం AZD](../../README.md)
- **📖 ప్రస్తుత అధ్యాయం**: అధ్యాయం 2 - AI-మొదటి అభివృద్ధి
- **⬅️ మునుపటి అధ్యాయం**: [అధ్యాయం 1: మీ మొదటి ప్రాజెక్ట్](../chapter-01-foundation/first-project.md)
- **➡️ తదుపరి**: [AI ఏజెంట్‌లు](agents.md)
- **🚀 తదుపరి అధ్యాయం**: [అధ్యాయం 3: కాన్ఫిగరేషన్](../chapter-03-configuration/configuration.md)

**సహాయం కావాలా?** మా కమ్యూనిటీ చర్చల్లో చేరండి లేదా రిపాజిటరీలో సమస్యను నమోదు చేయండి. మీరు విజయవంతం కావడానికి Azure AI + AZD కమ్యూనిటీ సహాయం అందించడానికి సిద్ధంగా ఉంది!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->