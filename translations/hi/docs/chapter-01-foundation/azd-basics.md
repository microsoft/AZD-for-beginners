# AZD की मूल बातें - मुख्य अवधारणाएँ और आधारभूत सिद्धांत

**अध्याय नेविगेशन:**
- **📚 कोर्स होम**: [शुरुआती लोगों के लिए AZD](../../README.md)
- **📖 वर्तमान अध्याय**: अध्याय 1 - आधार और त्वरित शुरुआत
- **⬅️ पिछला**: [कोर्स का अवलोकन](../../README.md#-chapter-1-foundation--quick-start)
- **➡️ अगला**: [इंस्टॉलेशन और सेटअप](installation.md)
- **🚀 अगला अध्याय**: [अध्याय 2: AI-प्रथम विकास](../chapter-02-ai-development/microsoft-foundry-integration.md)

## परिचय

> इसकी समीक्षा की गई `azd 1.37.2` (नवंबर 2026). Bash कमांड में उद्धरणों में दिए गए प्लेसहोल्डर होते हैं, जिन्हें आपको बदलना होगा। टेम्पलेट वर्कफ़्लो में `.` का उपयोग वर्तमान डायरेक्टरी को आरंभ करने के लिए करें; डायरेक्टरी आर्ग्युमेंट के बिना, टेम्पलेट आरंभीकरण एक सबडायरेक्टरी बनाता है और आपके शेल की वर्तमान कार्यशील डायरेक्टरी नहीं बदलता। उन्नत स्निपेट केवल उदाहरण हैं, पूर्ण प्रोजेक्ट नहीं।

यह पाठ आपको Azure Developer CLI से परिचित कराता है (azd), एक शक्तिशाली कमांड-लाइन टूल जो स्थानीय विकास से Azure परिनियोजन तक आपकी यात्रा को तेज़ करता है। आप मूलभूत अवधारणाएँ और मुख्य सुविधाएँ सीखेंगे, और समझेंगे कि azd क्लाउड-नेटिव एप्लिकेशन परिनियोजन को कैसे सरल बनाता है।

## सीखने के लक्ष्य

इस पाठ के अंत तक, आप:
- समझेंगे कि Azure Developer CLI क्या है और इसका मुख्य उद्देश्य क्या है
- टेम्पलेट, परिवेश और सेवाओं की मूल अवधारणाएँ सीखेंगे
- टेम्पलेट-आधारित विकास और Infrastructure as Code सहित प्रमुख सुविधाओं का अन्वेषण करेंगे
- azd प्रोजेक्ट संरचना और वर्कफ़्लो समझेंगे
- अपने विकास परिवेश के लिए azd इंस्टॉल और कॉन्फ़िगर करने के लिए तैयार होंगे

## सीखने के परिणाम

यह पाठ पूरा करने के बाद, आप निम्न कार्य कर सकेंगे:
- आधुनिक क्लाउड विकास वर्कफ़्लो में azd की भूमिका समझाना
- azd प्रोजेक्ट संरचना के घटकों की पहचान करना
- वर्णन करना कि टेम्पलेट, परिवेश और सेवाएँ एक साथ कैसे काम करते हैं
- azd के साथ Infrastructure as Code के लाभ समझना
- अलग-अलग azd कमांड और उनके उद्देश्य पहचानना

## Azure Developer CLI क्या है (azd)?

Azure Developer CLI (azd) एक कमांड-लाइन टूल है जिसे स्थानीय विकास से Azure परिनियोजन तक आपकी यात्रा को तेज़ करने के लिए बनाया गया है। यह Azure पर क्लाउड-नेटिव एप्लिकेशन बनाने, परिनियोजित करने और प्रबंधित करने की प्रक्रिया को सरल बनाता है।

### azd से आप क्या परिनियोजित कर सकते हैं?

azd कई प्रकार के वर्कलोड का समर्थन करता है—और यह सूची लगातार बढ़ रही है। आज, आप azd का उपयोग करके ये परिनियोजित कर सकते हैं:

| वर्कलोड का प्रकार | उदाहरण | क्या वर्कफ़्लो समान है? |
|---------------|----------|----------------|
| **पारंपरिक एप्लिकेशन** | वेब ऐप, REST API, स्थिर साइटें | ✅ `azd up` |
| **सेवाएँ और माइक्रोसर्विस** | Container Apps, Function Apps, बहु-सेवा बैकएंड | ✅ `azd up` |
| **AI-संचालित एप्लिकेशन** | Microsoft Foundry Models वाले चैट ऐप, AI Search वाले RAG समाधान | ✅ `azd up` |
| **बुद्धिमान एजेंट** | Foundry पर होस्ट किए गए एजेंट, बहु-एजेंट ऑर्केस्ट्रेशन | ✅ `azd up` |

मुख्य बात यह है कि **आप चाहे कुछ भी परिनियोजित कर रहे हों, azd जीवनचक्र समान रहता है**. आप प्रोजेक्ट आरंभ करते हैं, इंफ़्रास्ट्रक्चर का प्रावधान करते हैं, अपना कोड परिनियोजित करते हैं, ऐप की निगरानी करते हैं और संसाधनों को साफ़ करते हैं—चाहे वह साधारण वेबसाइट हो या परिष्कृत AI एजेंट।

यह निरंतरता सोच-समझकर बनाई गई है। azd, AI क्षमताओं को आपकी एप्लिकेशन द्वारा उपयोग की जा सकने वाली एक अन्य प्रकार की सेवा मानता है, न कि ऐसी चीज़ जिसे मूलतः अलग समझा जाए। azd के दृष्टिकोण से, Microsoft Foundry Models द्वारा समर्थित चैट एंडपॉइंट कॉन्फ़िगर और परिनियोजित करने के लिए बस एक और सेवा है।

### 🎯 AZD का उपयोग क्यों करें? वास्तविक दुनिया की तुलना

डेटाबेस वाले एक साधारण वेब ऐप के परिनियोजन की तुलना करें:

#### ❌ AZD के बिना: Azure पर मैन्युअल परिनियोजन (30+ मिनट)

**Bash की उदाहरणात्मक तुलना; चलाने योग्य एप्लिकेशन स्टार्टर नहीं.** इसके लिए मौजूदा एप्लिकेशन कोड, विशिष्ट संसाधन नाम, Azure CLI प्रमाणीकरण और आवश्यक CLI एक्सटेंशन पहले से मौजूद होने चाहिए। समर्थित, शुरू से अंत तक के तरीके के लिए नीचे दिया गया टेम्पलेट अभ्यास करें।

```bash
# Step 1: Create resource group
az group create --name myapp-rg --location eastus

# Step 2: Create App Service Plan
az appservice plan create --name myapp-plan \
  --resource-group myapp-rg \
  --sku B1 --is-linux

# Step 3: Create Web App
az webapp create --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --plan myapp-plan \
  --runtime "NODE:22-lts"

# Step 4: Create Cosmos DB account (10-15 minutes)
az cosmosdb create --name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --kind MongoDB

# Step 5: Create database
az cosmosdb mongodb database create \
  --account-name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --name tododb

# Step 6: Create collection
az cosmosdb mongodb collection create \
  --account-name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --database-name tododb \
  --name todos

# Step 7: Get connection string
CONN_STR=$(az cosmosdb keys list \
  --name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --type connection-strings \
  --query "connectionStrings[0].connectionString" -o tsv)

# Step 8: Configure app settings
az webapp config appsettings set \
  --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --settings MONGODB_URI="$CONN_STR"

# Step 9: Enable logging
az webapp log config --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --application-logging filesystem \
  --detailed-error-messages true

# Step 10: Set up Application Insights
az monitor app-insights component create \
  --app myapp-insights \
  --location eastus \
  --resource-group myapp-rg

# Step 11: Link App Insights to Web App
INSTRUMENTATION_KEY=$(az monitor app-insights component show \
  --app myapp-insights \
  --resource-group myapp-rg \
  --query "instrumentationKey" -o tsv)

az webapp config appsettings set \
  --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --settings APPINSIGHTS_INSTRUMENTATIONKEY="$INSTRUMENTATION_KEY"

# Step 12: Build application locally
npm install
npm run build

# Step 13: Create deployment package
zip -r app.zip . -x "*.git*" "node_modules/*"

# Step 14: Deploy application
az webapp deployment source config-zip \
  --resource-group myapp-rg \
  --name myapp-web-unique123 \
  --src app.zip

# Step 15: Wait and pray it works 🙏
# (No automated validation, manual testing required)
```

**समस्याएँ:**
- ❌ याद रखने और क्रम से चलाने के लिए 15+ कमांड
- ❌ 30-45 मिनट का मैन्युअल काम
- ❌ गलतियाँ करना आसान (टाइपो, गलत पैरामीटर)
- ❌ क्रेडेंशियल को स्पष्ट रूप से संभालना आवश्यक है; डिबग लॉग और शेल ट्रेसिंग से वे उजागर हो सकते हैं
- ❌ कुछ विफल होने पर स्वचालित रोलबैक नहीं
- ❌ टीम के सदस्यों के लिए दोहराना कठिन
- ❌ हर बार अलग (दोहराने योग्य नहीं)

#### ✅ AZD के साथ: स्वचालित परिनियोजन (5 कमांड, 10-15 मिनट)

```bash
# Step 1: Initialize from template
azd init --template todo-nodejs-mongo .

# Step 2: Authenticate
azd auth login

# Step 3: Select the environment created during init
azd env select dev

# Step 4: Preview changes (optional but recommended)
azd provision --preview

# Step 5: Deploy everything
azd up

# ✨ Done! Everything is deployed, configured, and monitored
```

**लाभ:**
- ✅ **5 कमांड** बनाम 15+ मैन्युअल चरण
- ✅ **10-15 मिनट** कुल समय (ज़्यादातर समय Azure की प्रतीक्षा में)
- ✅ **मैन्युअल गलतियाँ कम** - सुसंगत, टेम्पलेट-आधारित वर्कफ़्लो
- ✅ **गुप्त मानों का सुरक्षित प्रबंधन** - कई टेम्पलेट Azure-प्रबंधित गुप्त मान संग्रहण का उपयोग करते हैं
- ✅ **दोहराने योग्य परिनियोजन** - हर बार एक जैसा वर्कफ़्लो
- ✅ **दोहराने योग्य इंफ़्रास्ट्रक्चर परिभाषाएँ** - कोटा, क्षेत्र की उपलब्धता और टेम्पलेट संस्करणों के अधीन
- ✅ **टीम के लिए तैयार** - कोई भी समान कमांड से परिनियोजन कर सकता है
- ✅ **Infrastructure as Code** - संस्करण नियंत्रण में रखे गए Bicep टेम्पलेट
- ✅ **टेम्पलेट में परिभाषित निगरानी** - टेम्पलेट में शामिल होने पर Application Insights

### समय और विश्वसनीयता

ऊपर दिए गए समय अनुमान हैं, बेंचमार्क नहीं। azd उन कमांडों की संख्या घटाता है जिनका आपको तालमेल बैठाना होता है, लेकिन परिनियोजन अवधि की गारंटी नहीं देता, त्रुटियों को समाप्त नहीं करता और एप्लिकेशन/या डेटाबेस रोलबैक स्वचालित रूप से उपलब्ध नहीं कराता। काम करने वाले संस्करणों को सोर्स कंट्रोल में रखें और पुनर्प्राप्ति प्रक्रियाओं का परीक्षण करें।

## मुख्य अवधारणाएँ

### टेम्पलेट
टेम्पलेट azd का आधार हैं। इनमें शामिल होते हैं:
- **एप्लिकेशन कोड** - आपका सोर्स कोड और निर्भरताएँ
- **इंफ़्रास्ट्रक्चर परिभाषाएँ** - Bicep या Terraform में परिभाषित Azure संसाधन
- **कॉन्फ़िगरेशन फ़ाइलें** - सेटिंग और परिवेश चर
- **परिनियोजन स्क्रिप्ट** - स्वचालित परिनियोजन वर्कफ़्लो

### परिवेश
परिवेश अलग-अलग परिनियोजन लक्ष्यों को दर्शाते हैं:
- **विकास** - परीक्षण और विकास के लिए
- **स्टेजिंग** - प्री-प्रोडक्शन परिवेश
- **प्रोडक्शन** - लाइव प्रोडक्शन परिवेश

हर परिवेश में अलग-अलग होते हैं:
- परिवेश का नाम और मान; संसाधनों का पृथक्करण इंफ़्रास्ट्रक्चर टेम्पलेट पर निर्भर करता है
- कॉन्फ़िगरेशन सेटिंग
- परिनियोजन स्थिति

### सेवाएँ
सेवाएँ, `azure.yaml` परिनियोजित किए जा सकने वाले एप्लिकेशन घटकों का वर्णन करती हैं:
- **फ़्रंटएंड** - वेब एप्लिकेशन, SPA
- **बैकएंड** - API, माइक्रोसर्विस

डेटाबेस और स्टोरेज का प्रावधान आम तौर पर इंफ़्रास्ट्रक्चर संसाधनों के रूप में किया जाता है, न कि `host: postgres`.

## मुख्य सुविधाएँ

### 1. टेम्पलेट-आधारित विकास
```bash
# Browse available templates
azd template list

# Initialize from a template
azd init --template "<template-name>" .
```

### 2. Infrastructure as Code
- **Bicep** - Azure की डोमेन-विशिष्ट भाषा
- **Terraform** - बहु-क्लाउड इंफ़्रास्ट्रक्चर टूल
- Bicep, ARM टेम्पलेट में कंपाइल होता है; कच्चा ARM JSON अलग से अंतर्निहित सुविधा नहीं है `infra.provider`.

### 3. एकीकृत वर्कफ़्लो
```bash
# Complete deployment workflow
azd up            # Provision + Deploy this is hands off for first time setup

# 🧪 NEW: Preview infrastructure changes before deployment (SAFE)
azd provision --preview    # Simulate infrastructure deployment without making changes

azd provision     # Create Azure resources if you update the infrastructure use this
azd deploy        # Deploy application code or redeploy application code once update
azd down          # Clean up resources
```

#### 🛡️ पूर्वावलोकन के साथ सुरक्षित इंफ़्रास्ट्रक्चर योजना
यह `azd provision --preview` कमांड सुरक्षित परिनियोजन के लिए गेम-चेंजर है:
- **ड्राई-रन विश्लेषण** - दिखाता है कि क्या बनाया, संशोधित या हटाया जाएगा
- **इंफ़्रास्ट्रक्चर लागू नहीं करता** - प्रोवाइडर के बदलावों की समीक्षा करता है; पहले प्रोजेक्ट हुक की जाँच करें, क्योंकि हुक ऐसे कमांड चला सकते हैं जिनके दुष्प्रभाव हों
- **टीम सहयोग** - परिनियोजन से पहले पूर्वावलोकन के परिणाम साझा करें
- **लागत योजना के लिए इनपुट** - प्रस्तावित SKU देखें, फिर Azure Pricing Calculator से उनकी कीमत जानें; पूर्वावलोकन कीमतों की गणना नहीं करता

```bash
# Example preview workflow
azd provision --preview           # See what will change
# Review the output, discuss with team
azd provision                     # Apply changes with confidence
```

### 📊 दृश्य: AZD विकास वर्कफ़्लो

```mermaid
graph LR
    %% Initialization Phase
    subgraph Setup & Init
        A[azd init] -->|Initialize project| B[azd auth login]
        B -->|Authenticate| C[azd env new]
        C -->|Create environment| D{First deployment?}
    end

    %% Deployment Phase
    D -->|Yes| E[azd up]
    D -->|No| F[azd provision --preview]
    
    F -->|Review changes| G[azd provision]
    
    %% Operational Phase
    E -->|Provisions & deploys| H((Resources running))
    G -->|Updates infrastructure| H
    
    H -->|Monitor logs/metrics| I[azd monitor]
    
    %% Daily Dev Loop
    J[azd deploy] -->|Redeploy code only| H
    H -->|Make code changes| J
    
    %% Cleanup
    H -->|Teardown resources| K[azd down]

    %% Styling
    style A fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    style E fill:#c8e6c9,stroke:#2e7d32,stroke-width:2px
    style F fill:#fff9c4,stroke:#fbc02d,stroke-width:2px
    style H fill:#d1c4e9,stroke:#512da8,stroke-width:2px
    style J fill:#e1f5fe,stroke:#01579b,stroke-width:1px
    style K fill:#ffcdd2,stroke:#c62828,stroke-width:2px
```

**वर्कफ़्लो की व्याख्या:**
1. **आरंभ करें** - टेम्पलेट या नए प्रोजेक्ट से शुरू करें
2. **प्रमाणीकरण** - Azure से प्रमाणित करें
3. **परिवेश** - पृथक परिनियोजन परिवेश बनाएँ
4. **पूर्वावलोकन** - 🆕 इंफ़्रास्ट्रक्चर बदलावों का हमेशा पहले पूर्वावलोकन करें (सुरक्षित अभ्यास)
5. **प्रावधान** - Azure संसाधन बनाएँ/अपडेट करें
6. **परिनियोजित करें** - अपना एप्लिकेशन कोड पुश करें
7. **निगरानी करें** - एप्लिकेशन के प्रदर्शन का निरीक्षण करें
8. **दोहराएँ** - बदलाव करें और कोड फिर से परिनियोजित करें
9. **साफ़ करें** - काम पूरा होने पर संसाधन हटाएँ

### 4. परिवेश प्रबंधन
```bash
# Create and manage environments
azd env new "<environment-name>"
azd env select "<environment-name>"
azd env list
```

### 5. एक्सटेंशन और AI कमांड

azd, मुख्य CLI से आगे की क्षमताएँ जोड़ने के लिए एक्सटेंशन सिस्टम का उपयोग करता है। यह AI वर्कलोड के लिए विशेष रूप से उपयोगी है:

```bash
# List available extensions
azd extension list

# Install the GA Foundry bundle (requires azd >= 1.37.0)
azd ext install microsoft.foundry

# Initialize an AI agent project interactively
azd ai agent init

# Test a deployed agent (shows latency and time-to-first-byte)
azd ai agent invoke

# Start the MCP server for AI-assisted development (Alpha)
azd mcp start
```

**एजेंट का शुरू से अंत तक जीवनचक्र.** GA `microsoft.foundry` बंडल में शामिल हैं `azure.ai.agents` और छह अन्य मुख्य एक्सटेंशन। इंस्टॉल करें `azure.ai.evaluations` मूल्यांकन के लिए अलग से। इस वर्कफ़्लो के लिए उपयोग करें। आपको पहले दिन इन सभी की आवश्यकता नहीं है: `azd >= 1.37.0` आपको पहले दिन इन सभी की आवश्यकता नहीं है:

| चरण | कमांड | यह क्या करता है |
|-------|---------|--------------|
| **ढाँचा तैयार करें** | `azd ai agent init --template <path-to-azure.yaml>` | मौजूदा एजेंट प्रोजेक्ट टेम्पलेट अपनाएँ |
| **स्थानीय रूप से चलाएँ** | `azd ai agent run`, फिर `azd ai agent invoke --local "Test prompt"` किसी अन्य टर्मिनल में | Agent Inspector में स्थानीय गतिविधि देखें; मॉडल कॉल अब भी Azure का उपयोग करते हैं |
| **परिनियोजित करें** | `azd deploy` | कोड-मोड में होस्ट किए गए एजेंटों के लिए, रिमोट Foundry बिल्ड हेतु सोर्स अपलोड करें |
| **परीक्षण करें** | `azd ai agent invoke` | एजेंट को कॉल करें और प्रतिक्रिया का समय देखें |
| **मापें** | `azd ai eval init`, `generate`, `run start` | अलग एक्सटेंशन का उपयोग करके मूल्यांकन कॉन्फ़िगर करें, परिनियोजित करें और चलाएँ |
| **सुधारें** | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | एजेंट को बेहतर बनाने के लिए संगत मूल्यांकन का पुनः उपयोग करें |
| **निरीक्षण करें** | `azd ai agent endpoint show` | लाइव एंडपॉइंट कॉन्फ़िगरेशन देखें |
| **साफ़ करें** | `azd ai agent delete` | होस्ट किया गया एजेंट और उसके सभी संस्करण हटाएँ |

> शुरुआत करें [GA होस्ट किए गए एजेंट का चरण-दर-चरण मार्गदर्शन](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga), जिसमें पूर्वापेक्षाएँ, प्रावधान और सुरक्षित सफ़ाई शामिल हैं। एक्सटेंशन के बारे में आगे [AZD AI CLI कमांड](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) संदर्भ में बताया गया है।

## 📁 प्रोजेक्ट संरचना

एक सामान्य azd प्रोजेक्ट संरचना:
```
my-app/
├── .azure/                  # Local environments and selected-environment config
│   ├── config.json
│   └── dev/.env
├── .devcontainer/          # Development container config
├── .github/workflows/      # GitHub Actions
├── .vscode/               # VS Code settings
├── infra/                 # Infrastructure code
│   ├── main.bicep        # Main infrastructure template
│   ├── main.parameters.json
│   └── modules/          # Reusable modules
├── src/                  # Application source code
│   ├── api/             # Backend services
│   └── web/             # Frontend application
├── azure.yaml           # azd project configuration
└── README.md
```

## 🔧 कॉन्फ़िगरेशन फ़ाइलें

### azure.yaml
मुख्य प्रोजेक्ट कॉन्फ़िगरेशन फ़ाइल:
```yaml
name: my-awesome-app
metadata:
  template: my-template@1.0.0

services:
  web:
    project: ./src/web
    language: js
    host: appservice
  api:
    project: ./src/api
    language: js
    host: appservice

hooks:
  preprovision:
    shell: pwsh
    run: echo "Preparing to provision..."
```

### .azure/config.json
डिफ़ॉल्ट परिवेश का प्रोजेक्ट-स्थानीय चयन (उदाहरणात्मक; azd द्वारा प्रबंधित):
```json
{
  "defaultEnvironment": "dev"
}
```

## 🎪 अभ्यास सहित सामान्य वर्कफ़्लो

> **💡 सीखने की सलाह:** अपने AZD कौशल को क्रमिक रूप से विकसित करने के लिए ये अभ्यास क्रम से करें।

### 🎯 अभ्यास 1: अपना पहला प्रोजेक्ट आरंभ करें

**लक्ष्य:** AZD प्रोजेक्ट बनाएँ और उसकी संरचना का अन्वेषण करें

**चरण:**
```bash
# Use a proven template
mkdir azd-basics-practice
cd azd-basics-practice
# Choose "dev" for the environment name when prompted
azd init --template todo-nodejs-mongo .

# Explore the generated files
ls -la  # View all files including hidden ones

# Key files created:
# - azure.yaml (main config)
# - infra/ (infrastructure code)
# - src/ (application code)
```

**✅ सफलता:** आपके पास azure.yaml, infra/, और src/ डायरेक्टरी हैं

---

### 🎯 अभ्यास 2: Azure पर परिनियोजित करें

**लक्ष्य:** शुरू से अंत तक परिनियोजन पूरा करें

**चरण:**
```bash
# 1. Authenticate
azd auth login

# 2. Select the dev environment created in Exercise 1
azd env select dev
azd env set AZURE_LOCATION eastus

# 3. Preview changes (RECOMMENDED)
azd provision --preview

# 4. Deploy everything
azd up

# 5. Verify deployment
azd show    # View your app URL
```

**अपेक्षित समय:** 10-15 मिनट  
**✅ सफलता:** एप्लिकेशन URL ब्राउज़र में खुलता है

---

### 🎯 अभ्यास 3: कई परिवेश

**लक्ष्य:** dev और staging पर परिनियोजित करें

**चरण:**
```bash
# Already have dev, create staging
azd env new staging
azd env set AZURE_LOCATION westus2
azd up

# Switch between them
azd env list
azd env select dev
```

**✅ सफलता:** Azure Portal में दो अलग-अलग संसाधन समूह

**सफ़ाई:** अभ्यास 3 से दूसरा बिल योग्य परिनियोजन बनता है। पूरा होने पर दोनों हटाएँ:

```bash
azd down --environment dev
azd down --environment staging
```

---

### 🛡️ विनाशकारी सफ़ाई: `azd down --force --purge`

जब आप चुने गए परिवेश के Azure संसाधनों को जानबूझकर हटाना चाहें:

```bash
azd down --force --purge
```

**यह क्या करता है:**
- `--force`: पुष्टि के लिए कोई संकेत नहीं
- `--purge`: समर्थित सॉफ़्ट-डिलीट किए गए संसाधनों को भी स्थायी रूप से हटाता है (उदाहरण के लिए Key Vault), जहाँ पर्ज सुरक्षा इसकी अनुमति देती है। यह स्थानीय `.azure/` डायरेक्टरी को नहीं हटाता।

**इसका उपयोग कब करें:** जब अस्थायी परिवेश का काम पूरा हो जाए। प्रमाणीकरण, कोटा या कॉन्फ़िगरेशन त्रुटि पर सबसे पहले विनाशकारी सफ़ाई न करें।

---

## 🎪 मूल वर्कफ़्लो संदर्भ

### नया प्रोजेक्ट शुरू करना
```bash
# Method 1: Use existing template
azd init --template todo-nodejs-mongo .

# Method 2: Start from scratch
azd init

# Method 3: Use current directory
azd init .
```

### विकास चक्र
```bash
# Set up development environment
azd auth login
azd env new dev
azd env select dev

# Deploy everything
azd up

# Make changes and redeploy
azd deploy

# Clean up when done
azd down --force --purge # Deletes this environment's discovered Azure resources; review before forcing deletion.
```

## समझना `azd down --force --purge`
यह `azd down --force --purge` कमांड आपके azd परिवेश और उससे जुड़े सभी संसाधनों को पूरी तरह हटाने का एक शक्तिशाली तरीका है। हर फ़्लैग क्या करता है, इसका विवरण यहाँ दिया गया है:
```
--force
```
- पुष्टि के संकेत छोड़ देता है।
- स्वचालन या स्क्रिप्टिंग के लिए उपयोगी, जहाँ मैन्युअल इनपुट देना संभव नहीं है।
- यह अनुमतियों, पर्ज सुरक्षा या हटाने की विफलताओं को दरकिनार नहीं करता।

```
--purge
```
बिना अतिरिक्त पुष्टि के समर्थित सॉफ़्ट-डिलीट किए गए Azure संसाधनों को स्थायी रूप से हटा देता है। पर्ज सुरक्षा और अनुमतियाँ फिर भी लागू होती हैं। यह **नहीं** स्थानीय परिवेशों या `.azure/` फ़ोल्डर को हटाता है।


### दोनों का उपयोग क्यों करें?
दोनों का उपयोग केवल तभी करें, जब आप चुने गए परिवेश के Azure संसाधनों को हटाना और पुनर्प्राप्त किए जा सकने वाले संसाधनों को पर्ज करना चाहते हों। यह विनाशकारी सफ़ाई है, सामान्य सुधार या स्थानीय स्थिति रीसेट करने का तरीका नहीं।

Azure पोर्टल में संसाधनों को मैन्युअल रूप से हटाने के बाद, या टेम्पलेट, परिवेश अथवा संसाधन समूह के नामकरण नियम बदलते समय यह विशेष रूप से उपयोगी है।


### कई परिवेश प्रबंधित करना
```bash
# Create staging environment
azd env new staging
azd env select staging
azd up

# Switch back to dev
azd env select dev

# Compare environments
azd env list
```

## 🔐 प्रमाणीकरण और क्रेडेंशियल

परिनियोजन प्रमाणीकरण में अंतर समझें (`azd auth login`) और एप्लिकेशन SDK प्रमाणीकरण में (`DefaultAzureCredential`). ये अलग-अलग हैं। azd डिफ़ॉल्ट रूप से Azure CLI क्रेडेंशियल का उपयोग नहीं करता।

### Azure CLI प्रमाणीकरण (`az login`)

चलाएँ `azd auth login` azd के लिए। निम्नलिखित Azure CLI कमांड वैकल्पिक हैं और अलग से `az` कमांडों को प्रमाणित करते हैं:

```bash
# Interactive login (opens browser)
az login

# Login with specific tenant
az login --tenant "<tenant-id>"

# Login with service principal
az login --service-principal -u "<app-id>" -p "<password>" --tenant "<tenant-id>"

# Check current login status
az account show

# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id>"
```

### प्रमाणीकरण प्रवाह
1. **इंटरैक्टिव लॉगिन**: प्रमाणीकरण के लिए आपका डिफ़ॉल्ट ब्राउज़र खोलता है
2. **डिवाइस कोड फ़्लो**: ब्राउज़र एक्सेस के बिना वाले परिवेशों के लिए
3. **सर्विस प्रिंसिपल**: ऑटोमेशन और CI/CD परिदृश्यों के लिए
4. **मैनेज्ड आइडेंटिटी**: Azure पर होस्ट किए गए ऐप्लिकेशन के लिए

### DefaultAzureCredential चेन

`DefaultAzureCredential` एक क्रेडेंशियल प्रकार है, जो किसी विशेष क्रम में कई क्रेडेंशियल स्रोतों को अपने-आप आज़माकर प्रमाणीकरण को सरल बनाता है:

#### ऐप्लिकेशन SDK क्रेडेंशियल चेन

सटीक चेन Azure Identity SDK की भाषा, संस्करण, इंस्टॉल किए गए प्लगइन्स और विकल्पों पर निर्भर करती है। यह आरेख अवधारणात्मक है, azd प्रमाणीकरण का कोई तय क्रम नहीं; नए SDK में Azure Developer CLI क्रेडेंशियल भी शामिल हो सकते हैं।
```mermaid
graph TD
    A[DefaultAzureCredential] --> B[Environment Variables]
    B --> C[Workload Identity]
    C --> D[Managed Identity]
    D --> E[Visual Studio]
    E --> F[Visual Studio Code]
    F --> G[Azure CLI]
    G --> H[Azure PowerShell]
    H --> I[Interactive Browser]
```

#### 1. पर्यावरण चर
```bash
# Set environment variables for service principal
export AZURE_CLIENT_ID="<app-id>"
export AZURE_CLIENT_SECRET="<password>"
export AZURE_TENANT_ID="<tenant-id>"
```

#### 2. वर्कलोड आइडेंटिटी (Kubernetes/GitHub Actions)
इनमें अपने-आप उपयोग होता है:
- Azure Kubernetes Service (AKS) वर्कलोड आइडेंटिटी के साथ
- OIDC फ़ेडरेशन के साथ GitHub Actions
- अन्य फ़ेडरेटेड आइडेंटिटी परिदृश्य

#### 3. मैनेज्ड आइडेंटिटी
Azure संसाधनों के लिए, जैसे:
- वर्चुअल मशीनें
- App Service
- Azure Functions
- Container Instances

```bash
# Inspect a deployed Container App's configured identity (requires az login)
az containerapp show --name "<app-name>" --resource-group "<rg-name>" --query identity
```

#### 4. डेवलपर टूल एकीकरण
- **Visual Studio**: साइन-इन किए गए खाते का अपने-आप उपयोग करता है
- **VS Code**: सहायता SDK और उसके समर्थित ब्रोकर पर निर्भर करती है/प्लगइन सेटअप
- **Azure CLI**: उपयोग करता है `az login` क्रेडेंशियल (स्थानीय डेवलपमेंट के लिए सबसे आम)

### AZD प्रमाणीकरण सेटअप

```bash
# Method 1: Direct azd authentication (recommended)
azd auth login

# Method 2: Direct azd authentication
azd auth login --use-device-code  # For headless environments

# Method 3: Check authentication status
azd auth login --check-status

# Method 4: Logout and re-authenticate
azd auth logout
azd auth login
```

### प्रमाणीकरण की सर्वोत्तम पद्धतियाँ

#### स्थानीय डेवलपमेंट के लिए
```bash
# 1. Log in to azd
azd auth login

# 2. Select the subscription for this initialized environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# 3. Check azd sign-in details (read the status message)
azd auth login --check-status
```

#### CI के लिए/CD पाइपलाइनें
```yaml
# Partial GitHub Actions steps: assumes checkout, azd installation,
# required AZURE_* environment values, and pipeline secret configuration.
- name: Deploy with azd
  run: |
    azd auth login --client-id ${{ secrets.AZURE_CLIENT_ID }} \
                    --client-secret ${{ secrets.AZURE_CLIENT_SECRET }} \
                    --tenant-id ${{ secrets.AZURE_TENANT_ID }}
    azd up --no-prompt
```

#### प्रोडक्शन परिवेशों के लिए
- उपयोग करें **मैनेज्ड आइडेंटिटी** Azure संसाधनों पर चलाते समय
- उपयोग करें **सर्विस प्रिंसिपल** ऑटोमेशन परिदृश्यों के लिए
- क्रेडेंशियल कोड या कॉन्फ़िगरेशन फ़ाइलों में संग्रहीत न करें
- उपयोग करें **Azure Key Vault** संवेदनशील कॉन्फ़िगरेशन के लिए

### प्रमाणीकरण की आम समस्याएँ और समाधान

#### समस्या: "कोई सब्सक्रिप्शन नहीं मिला"
```bash
# Solution: Set default subscription
az account list --output table
az account set --subscription "<subscription-id>"
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"
```

#### समस्या: "पर्याप्त अनुमतियाँ नहीं हैं"
```bash
# Solution: Check and assign required roles
az role assignment list --assignee $(az account show --query user.name --output tsv)

# Common required roles:
# - Contributor (for resource management)
# - User Access Administrator (for role assignments)
```

#### समस्या: "टोकन की समय-सीमा समाप्त हो गई"
```bash
# Solution: Re-authenticate
az logout
az login
azd auth logout
azd auth login
```

### अलग-अलग परिदृश्यों में प्रमाणीकरण

#### स्थानीय डेवलपमेंट
```bash
# Personal development account
az login
azd auth login
```

#### टीम डेवलपमेंट
```bash
# Use specific tenant for organization
az login --tenant contoso.onmicrosoft.com
azd auth login --tenant-id "<tenant-id>"
```

#### बहु-किरायेदार परिदृश्य
```bash
# Switch between tenants
az login --tenant tenant1.onmicrosoft.com
azd auth login --tenant-id "<tenant-1-id>"
# Select an environment configured with tenant 1's subscription
azd env select tenant1-dev
# Deploy to tenant 1
azd up

az login --tenant tenant2.onmicrosoft.com  
azd auth login --tenant-id "<tenant-2-id>"
azd env select tenant2-dev
# Deploy to tenant 2
azd up
```

### सुरक्षा संबंधी विचार

1. **क्रेडेंशियल संग्रहण**: क्रेडेंशियल कभी भी सोर्स कोड में संग्रहीत न करें
2. **स्कोप सीमित करना**: सर्विस प्रिंसिपल के लिए न्यूनतम विशेषाधिकार के सिद्धांत का उपयोग करें
3. **टोकन रोटेशन**: सर्विस प्रिंसिपल सीक्रेट को नियमित रूप से बदलें
4. **ऑडिट ट्रेल**: प्रमाणीकरण और डिप्लॉयमेंट गतिविधियों पर नज़र रखें
5. **नेटवर्क सुरक्षा**: जहाँ संभव हो, प्राइवेट एंडपॉइंट का उपयोग करें

### प्रमाणीकरण समस्या निवारण

```bash
# Debug authentication issues
azd auth login --check-status
az account show
az account get-access-token

# Common diagnostic commands
whoami                          # Current user context
az ad signed-in-user show      # Microsoft Entra ID user details
az group list                  # Test resource access
```

## कमांड खोज

### खोज
```bash
azd template list              # Browse templates
azd template list --help       # Template discovery options
azd init --help               # Initialization options
```

### प्रोजेक्ट प्रबंधन
```bash
azd show                     # Project overview
azd env list                # Available environments and selected default
azd config show            # Configuration settings
```

### निगरानी
```bash
azd monitor                  # Open Azure portal monitoring
azd monitor --logs           # View application logs
azd monitor --live           # View live metrics
azd pipeline config          # Set up CI/CD
```

## सर्वोत्तम पद्धतियाँ

### 1. अर्थपूर्ण नामों का उपयोग करें
```bash
# Good
azd env new production-east
azd init --template todo-nodejs-mongo .

# Avoid
azd env new env1
azd init --template template1 .
```

### 2. टेम्पलेट का लाभ उठाएँ
- मौजूदा टेम्पलेट से शुरुआत करें
- अपनी ज़रूरतों के अनुसार अनुकूलित करें
- अपने संगठन के लिए पुनः उपयोग किए जा सकने वाले टेम्पलेट बनाएँ

### 3. परिवेशों को अलग रखें
- डेवलपमेंट के लिए अलग परिवेशों का उपयोग करें/स्टेजिंग/प्रोडक्शन
- स्थानीय मशीन से सीधे प्रोडक्शन में कभी डिप्लॉय न करें
- CI/प्रोडक्शन डिप्लॉयमेंट के लिए CD पाइपलाइनें

### 4. कॉन्फ़िगरेशन प्रबंधन
- सीक्रेट के लिए मैनेज्ड आइडेंटिटी और Key Vault का उपयोग करें; सामान्य `azd env set` वैल्यू स्थानीय रूप से सादे टेक्स्ट में रखी जाती हैं
- कॉन्फ़िगरेशन को वर्शन कंट्रोल में रखें
- परिवेश-विशिष्ट सेटिंग का दस्तावेज़ बनाएँ

## सीखने की प्रगति

### शुरुआती (सप्ताह 1-2)
1. azd इंस्टॉल करें और प्रमाणित करें
2. एक सरल टेम्पलेट डिप्लॉय करें
3. प्रोजेक्ट संरचना समझें
4. बुनियादी कमांड सीखें (up, down, deploy)

### मध्यम स्तर (सप्ताह 3-4)
1. टेम्पलेट अनुकूलित करें
2. कई परिवेशों का प्रबंधन करें
3. इन्फ्रास्ट्रक्चर कोड समझें
4. CI सेट अप करें/CD पाइपलाइनें

### उन्नत (सप्ताह 5+)
1. कस्टम टेम्पलेट बनाएँ
2. उन्नत इन्फ्रास्ट्रक्चर पैटर्न
3. बहु-क्षेत्रीय डिप्लॉयमेंट
4. एंटरप्राइज़-स्तरीय कॉन्फ़िगरेशन

## अगले कदम

**📖 अध्याय 1 की सीख जारी रखें:**
- [इंस्टॉलेशन और सेटअप](installation.md) azd इंस्टॉल करें और कॉन्फ़िगर करें
- [आपका पहला प्रोजेक्ट](first-project.md) व्यावहारिक ट्यूटोरियल पूरा करें
- [कॉन्फ़िगरेशन गाइड](../chapter-03-configuration/configuration.md) उन्नत कॉन्फ़िगरेशन विकल्प

**🎯 अगले अध्याय के लिए तैयार?**
- [अध्याय 2: AI-प्रथम डेवलपमेंट](../chapter-02-ai-development/microsoft-foundry-integration.md) AI ऐप्लिकेशन बनाना शुरू करें

## अतिरिक्त संसाधन

- [Azure Developer CLI का परिचय](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [टेम्पलेट गैलरी](https://azure.github.io/awesome-azd/)
- [समुदाय के नमूने](https://github.com/Azure-Samples)

---

## 🙋 अक्सर पूछे जाने वाले प्रश्न

### सामान्य प्रश्न

**प्रश्न: AZD और Azure CLI में क्या अंतर है?**

उत्तर: Azure CLI (`az`) अलग-अलग Azure संसाधनों के प्रबंधन के लिए है। AZD (`azd`) पूरे ऐप्लिकेशन के प्रबंधन के लिए है:

```bash
# Azure CLI - Low-level resource management
az webapp create --name myapp --resource-group rg
az sql server create --name myserver --resource-group rg
# ...many more commands needed

# AZD - Application-level management
azd up  # Deploys entire app with all resources
```

**इसे इस तरह समझें:**
- `az` = अलग-अलग Lego ईंटों पर काम करना
- `azd` = पूरे Lego सेट के साथ काम करना

---

**प्रश्न: क्या AZD का उपयोग करने के लिए मुझे Bicep या Terraform जानना ज़रूरी है?**

उत्तर: नहीं! टेम्पलेट से शुरुआत करें:
```bash
# Use existing template - no IaC knowledge needed
azd init --template todo-nodejs-mongo .
azd up
```

इन्फ्रास्ट्रक्चर को अनुकूलित करने के लिए आप बाद में Bicep सीख सकते हैं। टेम्पलेट सीखने के लिए काम करने वाले उदाहरण देते हैं।

---

**प्रश्न: AZD टेम्पलेट चलाने में कितना खर्च आता है?**

उत्तर: लागत क्षेत्र, SKU, अपटाइम, डेटाबेस मोड और मॉडल के उपयोग के अनुसार बदलती है। डेवलपमेंट परिवेश निष्क्रिय रहने पर भी हर महीने काफी शुल्क लगा सकता है; किसी सार्वभौमिक $50-150 की सीमा

```bash
# Preview resource changes (not prices)
azd provision --preview

# Always cleanup when not using
azd down --force --purge  # Removes all resources
```

**काम की सलाह:** जहाँ उपलब्ध हों, मुफ़्त टियर का उपयोग करें:
- App Service: F1 (मुफ़्त) टियर
- Azure OpenAI: हर महीने मुफ़्त टोकन की कोई सामान्य गारंटीशुदा सीमा नहीं; मौजूदा मॉडल और ऑफ़र की कीमतें देखें
- Cosmos DB: पात्र प्रोविज़न्ड-थ्रूपुट खाते मुफ़्त टियर चुन सकते हैं; सर्वरलेस टेम्पलेट अपने-आप पात्र नहीं होते

---

**प्रश्न: क्या मैं मौजूदा Azure संसाधनों के साथ AZD का उपयोग कर सकता हूँ?**

उत्तर: हाँ, लेकिन नए सिरे से शुरुआत करना आसान है। AZD तब सबसे अच्छा काम करता है जब वह पूरा जीवनचक्र प्रबंधित करे। मौजूदा संसाधनों के लिए:

```bash
# Option 1: Import existing resources (advanced)
azd init
# Then modify infra/ to reference existing resources

# Option 2: Start fresh (recommended)
azd init --template "<verified-template-name>" .
azd up  # Creates new environment
```

---

**प्रश्न: मैं अपना प्रोजेक्ट टीम के साथियों के साथ कैसे साझा करूँ?**

उत्तर: AZD प्रोजेक्ट को Git में कमिट करें (लेकिन .azure फ़ोल्डर को नहीं):

```bash
# Already in .gitignore by default
.azure/        # Contains secrets and environment data
*.env          # Environment variables

# Team members then:
git clone "<your-repo>"
# Change into the cloned repository before running the remaining commands.
azd auth login
azd env new "<their-name>-dev"
azd up
```

सभी को एक ही टेम्पलेट से समान इन्फ्रास्ट्रक्चर मिलता है।

---

### समस्या निवारण संबंधी प्रश्न

**प्रश्न: "azd up" बीच में विफल हो गया। मुझे क्या करना चाहिए?**

उत्तर: त्रुटि जाँचें, उसे ठीक करें, फिर दोबारा प्रयास करें:

```bash
# Capture detailed diagnostics (redact sensitive values before sharing)
azd up --debug

# Common fixes:

# 1. If quota exceeded:
azd env set AZURE_LOCATION "westus2"  # Try different region

# 2. If resource name conflict:
azd down --force --purge  # Clean slate
azd up  # Retry

# 3. If auth expired:
az login
azd auth login
azd up
```

**सबसे आम समस्या:** गलत Azure सब्सक्रिप्शन चुना गया है
```bash
az account list --output table
az account set --subscription "<correct-subscription>"
azd env set AZURE_SUBSCRIPTION_ID "<correct-subscription-id>"
```

---

**प्रश्न: इन्फ्रास्ट्रक्चर को दोबारा प्रोविज़न किए बिना केवल कोड बदलाव कैसे डिप्लॉय करूँ?**

उत्तर: उपयोग करें `azd deploy` की जगह `azd up`:

```bash
azd up          # First time: provision + deploy (slow)

# Make code changes...

azd deploy      # Subsequent times: deploy only (fast)
```

गति की तुलना:
- `azd up`: 10-15 मिनट (इन्फ्रास्ट्रक्चर प्रोविज़न करता है)
- `azd deploy`: 2-5 मिनट (केवल कोड)

---

**प्रश्न: क्या मैं इन्फ्रास्ट्रक्चर टेम्पलेट अनुकूलित कर सकता हूँ?**

उत्तर: हाँ! Bicep फ़ाइलों को इसमें संपादित करें `infra/`:

```bash
# After azd init
cd infra/
code main.bicep  # Edit in VS Code

# Preview changes
azd provision --preview

# Apply changes
azd provision
```

**सुझाव:** छोटे बदलाव से शुरुआत करें—पहले SKU बदलें:
```bicep
// infra/main.bicep
sku: {
  name: 'B1'  // Change to 'P1V2' for production
}
```

---

**प्रश्न: AZD द्वारा बनाए गए सभी संसाधन कैसे हटाऊँ?**

उत्तर: एक कमांड सभी संसाधन हटा देता है:

```bash
azd down --force --purge

# This deletes:
# - Azure resources/resource groups discovered for the selected environment
# - Supported soft-deleted resources, if purge protection allows
# Local .azure files remain; shared/external resources may remain too.
```

**इसे हमेशा चलाएँ जब:**
- टेम्पलेट का परीक्षण पूरा हो जाए
- किसी दूसरे प्रोजेक्ट पर जाएँ
- नई शुरुआत करना चाहें

**लागत की जाँच:** Azure में हटाने की पुष्टि करें और रखे गए/साझा संसाधनों की जाँच करें। पहले लग चुके शुल्क फिर भी लागू होंगे।

---

**प्रश्न: अगर मैंने गलती से Azure Portal में संसाधन हटा दिए तो क्या होगा?**

उत्तर: AZD की स्थिति मेल से बाहर हो सकती है। साफ़ शुरुआत का तरीका:

```bash
# 1. Delete remaining resources only if that is your intent
azd down --force --purge

# 2. Start fresh
azd up

# Alternative: Let AZD detect and fix
azd provision  # Will create missing resources
```

---

### उन्नत प्रश्न

**प्रश्न: क्या मैं CI/CD पाइपलाइन में AZD का उपयोग कर सकता हूँ?**

उत्तर: हाँ! GitHub Actions का उदाहरण:

```yaml
# .github/workflows/deploy.yml
name: Deploy with AZD

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Install azd
        run: curl -fsSL https://aka.ms/install-azd.sh | bash
      
      - name: Azure Login
        run: |
          azd auth login \
            --client-id ${{ secrets.AZURE_CLIENT_ID }} \
            --client-secret ${{ secrets.AZURE_CLIENT_SECRET }} \
            --tenant-id ${{ secrets.AZURE_TENANT_ID }}
      
      - name: Deploy
        env:
          AZURE_ENV_NAME: dev
          AZURE_LOCATION: ${{ vars.AZURE_LOCATION }}
          AZURE_SUBSCRIPTION_ID: ${{ vars.AZURE_SUBSCRIPTION_ID }}
        run: azd up --no-prompt
```

---

**प्रश्न: सीक्रेट और संवेदनशील डेटा को कैसे संभालूँ?**

उत्तर: Key Vault का स्पष्ट रूप से उपयोग करें। `azd env set` सामान्य वैल्यू स्थानीय पर्यावरण फ़ाइल में लिखता है; यह अपने-आप वॉल्ट नहीं बनाता, भूमिकाएँ असाइन नहीं करता या आपके ऐप्लिकेशन में सीक्रेट इंजेक्ट नहीं करता।

```bash
# Interactive: create/select a Key Vault secret and save its reference
azd env set-secret DATABASE_PASSWORD
```

आपको उपयुक्त वॉल्ट अनुमतियाँ चाहिए। आपके इन्फ्रास्ट्रक्चर/ऐप्लिकेशन को अब भी सीक्रेट को उसके उपभोक्ता से जोड़ना होगा और रनटाइम आइडेंटिटी को एक्सेस देना होगा। लॉग में हल की गई सीक्रेट वैल्यू न दिखाएँ।

**कभी कमिट न करें:**
- `.azure/` फ़ोल्डर (में परिवेश डेटा होता है)
- `.env` फ़ाइलें (स्थानीय सीक्रेट)
- कनेक्शन स्ट्रिंग

---

**प्रश्न: क्या मैं कई क्षेत्रों में डिप्लॉय कर सकता हूँ?**

उत्तर: हाँ, हर क्षेत्र के लिए एक परिवेश बनाएँ:

```bash
# East US environment
azd env new prod-eastus
azd env set AZURE_LOCATION eastus
azd up

# West Europe environment
azd env new prod-westeurope
azd env set AZURE_LOCATION westeurope
azd up

# Each environment is independent
azd env list
```

सही मायनों में बहु-क्षेत्रीय ऐप के लिए, एक साथ कई क्षेत्रों में डिप्लॉय करने हेतु Bicep टेम्पलेट अनुकूलित करें।

---

**प्रश्न: अटक जाने पर मदद कहाँ मिलेगी?**

1. **AZD दस्तावेज़:** https://learn.microsoft.com/azure/developer/azure-developer-cli/
2. **GitHub Issues:** https://github.com/Azure/azure-dev/issues
3. **Discord:** [Azure Discord](https://discord.gg/microsoft-azure) - #azure-developer-cli चैनल
4. **Stack Overflow:** टैग `azure-developer-cli`
5. **यह कोर्स:** [समस्या निवारण गाइड](../chapter-07-troubleshooting/common-issues.md)

**काम की सलाह:** पूछने से पहले यह चलाएँ:
```bash
azd show       # Shows current state
azd version    # Shows your version
```
जल्दी मदद पाने के लिए अपने प्रश्न में यह जानकारी शामिल करें।

---

## 🎓 आगे क्या?

अब आप AZD की बुनियादी बातें समझते हैं। अपना रास्ता चुनें:

### 🎯 शुरुआती लोगों के लिए:
1. **अगला:** [इंस्टॉलेशन और सेटअप](installation.md) अपनी मशीन पर AZD इंस्टॉल करें
2. **फिर:** [आपका पहला प्रोजेक्ट](first-project.md) अपना पहला ऐप डिप्लॉय करें
3. **अभ्यास करें:** इस पाठ के सभी 3 अभ्यास पूरे करें

### 🚀 AI डेवलपरों के लिए:
1. **आगे बढ़ें:** [अध्याय 2: AI-प्रथम डेवलपमेंट](../chapter-02-ai-development/microsoft-foundry-integration.md)
2. **डिप्लॉय करें:** खाली प्रोजेक्ट डायरेक्टरी में, शुरुआत करें `azd init --template get-started-with-ai-chat .`
3. **सीखें:** डिप्लॉय करते हुए बनाएँ

### 🏗️ अनुभवी डेवलपरों के लिए:
1. **देखें:** [कॉन्फ़िगरेशन गाइड](../chapter-03-configuration/configuration.md) उन्नत सेटिंग
2. **जानें:** [Infrastructure as Code](../chapter-04-infrastructure/provisioning.md) Bicep का गहन अध्ययन
3. **बनाएँ:** अपने टेक स्टैक के लिए कस्टम टेम्पलेट बनाएँ

---

**अध्याय नेविगेशन:**
- **📚 कोर्स होम**: [शुरुआती लोगों के लिए AZD](../../README.md)
- **📖 वर्तमान अध्याय**: अध्याय 1 - बुनियाद और त्वरित शुरुआत  
- **⬅️ पिछला**: [कोर्स का अवलोकन](../../README.md#-chapter-1-foundation--quick-start)
- **➡️ अगला**: [इंस्टॉलेशन और सेटअप](installation.md)
- **🚀 अगला अध्याय**: [अध्याय 2: AI-प्रथम डेवलपमेंट](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->