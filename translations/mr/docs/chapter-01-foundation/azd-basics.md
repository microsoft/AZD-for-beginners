# AZD मूलतत्त्वे - मुख्य संकल्पना आणि पाया

**प्रकरण नेव्हिगेशन:**
- **📚 अभ्यासक्रमाचे मुख्य पृष्ठ**: [नवशिक्यांसाठी AZD](../../README.md)
- **📖 सध्याचे प्रकरण**: प्रकरण 1 - पाया आणि झटपट सुरुवात
- **⬅️ मागील**: [अभ्यासक्रमाचा आढावा](../../README.md#-chapter-1-foundation--quick-start)
- **➡️ पुढील**: [इन्स्टॉलेशन आणि सेटअप](installation.md)
- **🚀 पुढील प्रकरण**: [प्रकरण 2: AI-प्रथम विकास](../chapter-02-ai-development/microsoft-foundry-integration.md)

## परिचय

> याच्या संदर्भात पुनरावलोकन केले: `azd 1.37.2` (नोव्हेंबर 2026). Bash कमांडमध्ये बदलणे आवश्यक असलेले उद्धृत प्लेसहोल्डर वापरले आहेत. टेम्पलेट वर्कफ्लोमध्ये `.` वर्तमान डिरेक्टरी सुरू करण्यासाठी वापरले जाते; डिरेक्टरीचा युक्तिवाद न दिल्यास, टेम्पलेट सुरू केल्यावर उपडिरेक्टरी तयार होते आणि तुमच्या शेलची कार्यरत डिरेक्टरी बदलत नाही. प्रगत स्निपेट्स केवळ उदाहरणार्थ आहेत; ती पूर्ण प्रकल्प नाहीत.

हा धडा तुम्हाला Azure Developer CLI ची ओळख करून देतो (azd), हे एक प्रभावी कमांड-लाइन साधन आहे जे स्थानिक विकासापासून Azure वर तैनातीपर्यंतचा तुमचा प्रवास वेगवान करते. तुम्ही मूलभूत संकल्पना आणि मुख्य वैशिष्ट्ये शिकाल, तसेच azd क्लाउड-नेटिव्ह अनुप्रयोगांची तैनाती कशी सोपी करते हे समजून घ्याल.

## अभ्यासाची उद्दिष्टे

हा धडा पूर्ण केल्यानंतर, तुम्ही:
- Azure Developer CLI काय आहे आणि त्याचा मुख्य उद्देश काय आहे हे समजून घ्याल
- टेम्पलेट्स, एन्व्हायर्नमेंट्स आणि सर्व्हिसेस या मुख्य संकल्पना शिकाल
- टेम्पलेट-आधारित विकास आणि Infrastructure as Code यांसह महत्त्वाची वैशिष्ट्ये जाणून घ्याल
- azd प्रकल्पाची रचना आणि कार्यप्रवाह समजून घ्याल
- तुमच्या विकास वातावरणासाठी azd इन्स्टॉल आणि कॉन्फिगर करण्यास तयार व्हाल

## अभ्यासाचे निष्पन्न

हा धडा पूर्ण केल्यानंतर, तुम्ही हे करू शकाल:
- आधुनिक क्लाउड विकास कार्यप्रवाहांमध्ये azd ची भूमिका स्पष्ट करणे
- azd प्रकल्पाच्या रचनेतील घटक ओळखणे
- टेम्पलेट्स, एन्व्हायर्नमेंट्स आणि सर्व्हिसेस एकत्र कशा काम करतात याचे वर्णन करणे
- azd सह Infrastructure as Code चे फायदे समजून घेणे
- वेगवेगळ्या azd कमांड्स आणि त्यांचे उपयोग ओळखणे

## Azure Developer CLI म्हणजे काय (azd)?

Azure Developer CLI (azd) हे स्थानिक विकासापासून Azure वर तैनातीपर्यंतचा प्रवास वेगवान करण्यासाठी बनवलेले कमांड-लाइन साधन आहे. Azure वर क्लाउड-नेटिव्ह अनुप्रयोग तयार करणे, तैनात करणे आणि व्यवस्थापित करणे ही प्रक्रिया हे सोपी करते.

### azd वापरून काय तैनात करू शकता?

azd विविध प्रकारच्या वर्कलोड्सना समर्थन देते—आणि ही यादी सतत वाढत आहे. सध्या, azd वापरून तुम्ही हे तैनात करू शकता:

| वर्कलोडचा प्रकार | उदाहरणे | तोच कार्यप्रवाह? |
|---------------|----------|----------------|
| **पारंपरिक अनुप्रयोग** | वेब अॅप्स, REST API, स्थिर साइट्स | ✅ `azd up` |
| **सर्व्हिसेस आणि मायक्रोसर्व्हिसेस** | Container Apps, Function Apps, बहु-सर्व्हिस बॅकएंड्स | ✅ `azd up` |
| **AI-आधारित अनुप्रयोग** | Microsoft Foundry Models सह चॅट अॅप्स, AI Search सह RAG सोल्यूशन्स | ✅ `azd up` |
| **बुद्धिमान एजंट्स** | Foundry-होस्ट केलेले एजंट्स, बहु-एजंट ऑर्केस्ट्रेशन्स | ✅ `azd up` |

मुख्य मुद्दा असा आहे की **तुम्ही काहीही तैनात करत असलात तरी azd जीवनचक्र तेच राहते**. तुम्ही प्रकल्प सुरू करता, पायाभूत सुविधा तरतूद करता, तुमचा कोड तैनात करता, अॅपचे निरीक्षण करता आणि संसाधने काढून टाकता—मग ते साधे संकेतस्थळ असो किंवा अत्याधुनिक AI एजंट.

ही सातत्यपूर्णता हेतुपुरस्सर आहे. azd AI क्षमता तुमचा अनुप्रयोग वापरू शकणाऱ्या आणखी एका प्रकारच्या सर्व्हिसप्रमाणे हाताळते; ती मूलतः वेगळी गोष्ट आहे असे नाही. azd च्या दृष्टीने, Microsoft Foundry Models द्वारे समर्थित चॅट एंडपॉइंट ही कॉन्फिगर आणि तैनात करण्यासाठीची आणखी एक सर्व्हिसच आहे.

### 🎯 AZD का वापरावे? वास्तवातील तुलना

डेटाबेससह साधे वेब अॅप तैनात करण्याची तुलना करूया:

#### ❌ AZD शिवाय: Azure वरची मॅन्युअल तैनाती (30+ मिनिटे)

**उदाहरणार्थ Bash तुलना; चालवता येण्याजोगा अॅप्लिकेशन स्टार्टर नाही.** यासाठी अनुप्रयोगाचा कोड आधीपासून उपलब्ध असणे, संसाधनांची नावे अद्वितीय असणे, Azure CLI प्रमाणीकरण आणि आवश्यक असल्यास CLI एक्स्टेंशन्स गृहीत धरले आहेत. समर्थित सुरुवातीपासून शेवटपर्यंतच्या प्रक्रियेसाठी खालील टेम्पलेट सराव वापरा.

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

**समस्या:**
- ❌ लक्षात ठेवून क्रमाने चालवाव्या लागणाऱ्या 15+ कमांड्स
- ❌ 30-45 मिनिटांचे मॅन्युअल काम
- ❌ चुका होणे सोपे (टायपो, चुकीचे पॅरामीटर्स)
- ❌ क्रेडेन्शियल्स स्पष्टपणे हाताळावी लागतात; डीबग लॉग आणि शेल ट्रेसिंगमुळे ती उघड होऊ शकतात
- ❌ काही बिघडल्यास स्वयंचलित रोलबॅक नाही
- ❌ टीम सदस्यांसाठी पुन्हा करणे अवघड
- ❌ प्रत्येक वेळी वेगळी प्रक्रिया (पुन्हा निर्माण करता येत नाही)

#### ✅ AZD सह: स्वयंचलित तैनाती (5 कमांड्स, 10-15 मिनिटे)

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

**फायदे:**
- ✅ **5 कमांड्स** 15+ मॅन्युअल टप्प्यांच्या तुलनेत
- ✅ **10-15 मिनिटे** एकूण वेळ (बहुतेक वेळ Azure साठी प्रतीक्षा)
- ✅ **मॅन्युअल चुका कमी** - सुसंगत, टेम्पलेट-आधारित कार्यप्रवाह
- ✅ **गुपितांची सुरक्षित हाताळणी** - अनेक टेम्पलेट्स Azure-व्यवस्थापित गुपित साठवण वापरतात
- ✅ **पुनरावृत्ती करता येण्याजोग्या तैनाती** - प्रत्येक वेळी तोच कार्यप्रवाह
- ✅ **पुनरावृत्ती करता येण्याजोग्या पायाभूत सुविधा व्याख्या** - कोटा, प्रदेशातील उपलब्धता आणि टेम्पलेट आवृत्त्यांवर अवलंबून
- ✅ **टीमसाठी तयार** - कोणीही त्याच कमांड्स वापरून तैनात करू शकते
- ✅ **Infrastructure as Code** - आवृत्ती नियंत्रणाखालील Bicep टेम्पलेट्स
- ✅ **टेम्पलेटमध्ये परिभाषित निरीक्षण** - टेम्पलेटमध्ये समाविष्ट असल्यास Application Insights

### वेळ आणि विश्वासार्हता

वरील वेळा अंदाज आहेत, बेंचमार्क नाहीत. azd तुम्हाला समन्वयित कराव्या लागणाऱ्या कमांड्स कमी करते, परंतु तैनातीचा कालावधी निश्चित करत नाही, चुका पूर्णपणे टाळत नाही किंवा अनुप्रयोगाचे स्वयंचलित/आणि डेटाबेसचे रोलबॅक देत नाही. कार्यरत आवृत्त्या सोर्स कंट्रोलमध्ये ठेवा आणि पुनर्प्राप्तीच्या प्रक्रिया तपासा.

## मुख्य संकल्पना

### टेम्पलेट्स
टेम्पलेट्स हा azd चा पाया आहे. त्यात हे समाविष्ट असते:
- **अनुप्रयोगाचा कोड** - तुमचा सोर्स कोड आणि अवलंबित्वे
- **पायाभूत सुविधांच्या व्याख्या** - Bicep किंवा Terraform मध्ये परिभाषित केलेली Azure संसाधने
- **कॉन्फिगरेशन फाइल्स** - सेटिंग्ज आणि एन्व्हायर्नमेंट व्हेरिएबल्स
- **तैनाती स्क्रिप्ट्स** - स्वयंचलित तैनाती कार्यप्रवाह

### एन्व्हायर्नमेंट्स
एन्व्हायर्नमेंट्स वेगवेगळी तैनाती लक्ष्ये दर्शवतात:
- **विकास** - चाचणी आणि विकासासाठी
- **स्टेजिंग** - उत्पादनपूर्व वातावरण
- **उत्पादन** - प्रत्यक्ष उत्पादन वातावरण

प्रत्येक एन्व्हायर्नमेंटमध्ये स्वतःचे हे घटक असतात:
- एन्व्हायर्नमेंटचे नाव आणि मूल्ये; संसाधनांचे पृथक्करण पायाभूत सुविधा टेम्पलेटवर अवलंबून असते
- कॉन्फिगरेशन सेटिंग्ज
- तैनातीची स्थिती

### सर्व्हिसेस
मधील सर्व्हिसेस `azure.yaml` तैनात करता येण्याजोगे अनुप्रयोग घटक दर्शवतात:
- **फ्रंटएंड** - वेब अनुप्रयोग, SPA
- **बॅकएंड** - API, मायक्रोसर्व्हिसेस

डेटाबेस आणि स्टोरेजची तरतूद सामान्यतः पायाभूत सुविधा संसाधने म्हणून केली जाते; अशा बनावट सेवा होस्ट्सप्रमाणे नाही `host: postgres`.

## मुख्य वैशिष्ट्ये

### 1. टेम्पलेट-आधारित विकास
```bash
# Browse available templates
azd template list

# Initialize from a template
azd init --template "<template-name>" .
```

### 2. Infrastructure as Code
- **Bicep** - Azure ची डोमेन-विशिष्ट भाषा
- **Terraform** - मल्टी-क्लाउड पायाभूत सुविधा साधन
- Bicep चे ARM टेम्पलेट्समध्ये रूपांतर होते; कच्चे ARM JSON हे अंगभूत स्वतंत्र वैशिष्ट्य नाही `infra.provider`.

### 3. एकात्मिक कार्यप्रवाह
```bash
# Complete deployment workflow
azd up            # Provision + Deploy this is hands off for first time setup

# 🧪 NEW: Preview infrastructure changes before deployment (SAFE)
azd provision --preview    # Simulate infrastructure deployment without making changes

azd provision     # Create Azure resources if you update the infrastructure use this
azd deploy        # Deploy application code or redeploy application code once update
azd down          # Clean up resources
```

#### 🛡️ पूर्वावलोकनासह सुरक्षित पायाभूत सुविधा नियोजन
ही `azd provision --preview` कमांड सुरक्षित तैनातीसाठी गेम-चेंजर आहे:
- **ड्राय-रन विश्लेषण** - काय तयार होईल, बदलले जाईल किंवा हटवले जाईल ते दाखवते
- **पायाभूत सुविधांवर कोणताही बदल लागू होत नाही** - प्रदात्याने सुचवलेल्या बदलांचे पुनरावलोकन करते; आधी प्रकल्पातील हुक तपासा, कारण त्यांच्यामुळे परिणाम करणाऱ्या कमांड्स चालू शकतात
- **टीममधील सहयोग** - तैनातीपूर्वी पूर्वावलोकनाचे परिणाम शेअर करा
- **खर्च नियोजनासाठी माहिती** - प्रस्तावित SKU तपासा आणि नंतर Azure Pricing Calculator वापरून त्यांची किंमत काढा; पूर्वावलोकन किंमत मोजत नाही

```bash
# Example preview workflow
azd provision --preview           # See what will change
# Review the output, discuss with team
azd provision                     # Apply changes with confidence
```

### 📊 दृश्य: AZD विकास कार्यप्रवाह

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

**कार्यप्रवाहाचे स्पष्टीकरण:**
1. **Init** - टेम्पलेट किंवा नवीन प्रकल्पापासून सुरुवात करा
2. **Auth** - Azure सह प्रमाणीकरण करा
3. **Environment** - पृथक तैनाती वातावरण तयार करा
4. **Preview** - 🆕 पायाभूत सुविधांमधील बदलांचे नेहमी आधी पूर्वावलोकन करा (सुरक्षित पद्धत)
5. **Provision** - Azure संसाधने तयार करा/अपडेट करा
6. **Deploy** - तुमचा अनुप्रयोग कोड पुश करा
7. **Monitor** - अनुप्रयोगाच्या कार्यक्षमतेचे निरीक्षण करा
8. **Iterate** - बदल करा आणि कोड पुन्हा तैनात करा
9. **Cleanup** - पूर्ण झाल्यावर संसाधने काढून टाका

### 4. एन्व्हायर्नमेंट व्यवस्थापन
```bash
# Create and manage environments
azd env new "<environment-name>"
azd env select "<environment-name>"
azd env list
```

### 5. एक्स्टेंशन्स आणि AI कमांड्स

मुख्य CLI पलीकडील क्षमता जोडण्यासाठी azd एक्स्टेंशन प्रणाली वापरते. AI वर्कलोड्ससाठी हे विशेषतः उपयुक्त आहे:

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

**एजंटचे सुरुवातीपासून शेवटपर्यंतचे जीवनचक्र.** GA `microsoft.foundry` बंडलमध्ये समाविष्ट आहेत `azure.ai.agents` आणि इतर सहा मुख्य एक्स्टेंशन्स. मूल्यांकनासाठी स्वतंत्रपणे इन्स्टॉल करा `azure.ai.evaluations` . या कार्यप्रवाहासाठी वापरा `azd >= 1.37.0` . सुरुवातीच्या दिवशी तुम्हाला या सर्वांची गरज नाही:

| टप्पा | कमांड | काय करते |
|-------|---------|--------------|
| **स्कॅफोल्ड** | `azd ai agent init --template <path-to-azure.yaml>` | सध्याचे एजंट प्रकल्प टेम्पलेट स्वीकारा |
| **स्थानिक पातळीवर चालवा** | `azd ai agent run`, त्यानंतर `azd ai agent invoke --local "Test prompt"` दुसऱ्या टर्मिनलमध्ये | Agent Inspector मध्ये स्थानिक क्रियाकलाप तपासा; मॉडेल कॉल्ससाठी तरीही Azure वापरले जाते |
| **तैनात करा** | `azd deploy` | कोड-मोडमध्ये होस्ट केलेल्या एजंट्ससाठी, दूरस्थ Foundry बिल्डसाठी सोर्स अपलोड करा |
| **चाचणी करा** | `azd ai agent invoke` | एजंटला कॉल करा आणि प्रतिसादाची वेळ पहा |
| **मोजमाप करा** | `azd ai eval init`, `generate`, `run start` | वेगळ्या एक्स्टेंशनचा वापर करून मूल्यमापन कॉन्फिगर करा, तैनात करा आणि चालवा |
| **सुधारणा करा** | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | एजंट ऑप्टिमाइझ करण्यासाठी सुसंगत मूल्यमापन पुन्हा वापरा |
| **तपासा** | `azd ai agent endpoint show` | लाइव्ह एंडपॉइंट कॉन्फिगरेशन पहा |
| **साफ करा** | `azd ai agent delete` | होस्ट केलेला एजंट आणि त्याच्या सर्व आवृत्त्या हटवा |

> यापासून सुरुवात करा: [GA होस्टेड-एजंट मार्गदर्शक](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga), ज्यामध्ये पूर्वतयारी, तरतूद आणि सुरक्षितपणे साफसफाई करणे समाविष्ट आहे. एक्स्टेंशन्सची अधिक माहिती [AZD AI CLI कमांड्स](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) संदर्भ मार्गदर्शिकेत दिली आहे.

## 📁 प्रकल्पाची रचना

सामान्य azd प्रकल्पाची रचना:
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

## 🔧 कॉन्फिगरेशन फाइल्स

### azure.yaml
मुख्य प्रकल्प कॉन्फिगरेशन फाइल:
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
डीफॉल्ट एन्व्हायर्नमेंटची प्रकल्प-स्थानिक निवड (उदाहरणार्थ; azd द्वारे व्यवस्थापित):
```json
{
  "defaultEnvironment": "dev"
}
```

## 🎪 सरावासह सामान्य कार्यप्रवाह

> **💡 अभ्यासासाठी सूचना:** तुमची AZD कौशल्ये टप्प्याटप्प्याने विकसित करण्यासाठी हे सराव क्रमाने करा.

### 🎯 सराव 1: तुमचा पहिला प्रकल्प सुरू करा

**उद्दिष्ट:** AZD प्रकल्प तयार करा आणि त्याची रचना जाणून घ्या

**टप्पे:**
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

**✅ यश:** तुमच्याकडे azure.yaml, infra/आणि src/ डिरेक्टरीज आहेत

---

### 🎯 सराव 2: Azure वर तैनात करा

**उद्दिष्ट:** सुरुवातीपासून शेवटपर्यंतची तैनाती पूर्ण करा

**टप्पे:**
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

**अपेक्षित वेळ:** 10-15 मिनिटे  
**✅ यश:** ब्राउझरमध्ये अनुप्रयोगाची URL उघडते

---

### 🎯 सराव 3: अनेक एन्व्हायर्नमेंट्स

**उद्दिष्ट:** dev आणि staging वर तैनात करा

**टप्पे:**
```bash
# Already have dev, create staging
azd env new staging
azd env set AZURE_LOCATION westus2
azd up

# Switch between them
azd env list
azd env select dev
```

**✅ यश:** Azure Portal मध्ये दोन स्वतंत्र संसाधन गट

**साफसफाई:** सराव 3 मध्ये दुसरी बिल आकारली जाणारी तैनाती तयार होते. पूर्ण झाल्यावर दोन्ही हटवा:

```bash
azd down --environment dev
azd down --environment staging
```

---

### 🛡️ विध्वंसक साफसफाई: `azd down --force --purge`

निवडलेल्या एन्व्हायर्नमेंटची Azure संसाधने हटवायची असल्यास:

```bash
azd down --force --purge
```

**यामुळे काय होते:**
- `--force`: पुष्टीकरणासाठी कोणतेही प्रॉम्प्ट दिसत नाहीत
- `--purge`: समर्थित सॉफ्ट-डिलीट केलेली संसाधनेही कायमची हटवली जातात (उदाहरणार्थ, Key Vaults), जेथे पर्ज संरक्षण परवानगी देते. हे स्थानिक `.azure/` डिरेक्टरी हटवत नाही.

**केव्हा वापरावे:** तात्पुरत्या एन्व्हायर्नमेंटचे काम पूर्ण झाल्यावर. प्रमाणीकरण, कोटा किंवा कॉन्फिगरेशनमधील त्रुटी आल्यास विध्वंसक साफसफाईला पहिला उपाय समजू नका.

---

## 🎪 मूळ कार्यप्रवाह संदर्भ

### नवीन प्रकल्प सुरू करणे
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

## समजून घेणे `azd down --force --purge`
ही `azd down --force --purge` कमांड तुमचे azd वातावरण आणि त्याच्याशी संबंधित सर्व संसाधने पूर्णपणे हटवण्याचा प्रभावी मार्ग आहे. प्रत्येक फ्लॅग काय करतो याचे स्पष्टीकरण येथे आहे:
```
--force
```
- पुष्टीकरणासाठीचे प्रॉम्प्ट वगळते.
- मॅन्युअल इनपुट शक्य नसलेल्या स्वयंचलन किंवा स्क्रिप्टिंगसाठी उपयुक्त.
- परवानग्या, पर्ज संरक्षण किंवा हटवण्यातील अपयश टाळत नाही.

```
--purge
```
अतिरिक्त पुष्टीकरणाशिवाय समर्थित सॉफ्ट-डिलीट केलेली Azure संसाधने कायमची हटवते. पर्ज संरक्षण आणि परवानग्या तरीही लागू राहतात. हे **नाही** स्थानिक एन्व्हायर्नमेंट्स किंवा `.azure/` फोल्डर हटवत


### दोन्ही का वापरावेत?
निवडलेल्या एन्व्हायर्नमेंटची Azure संसाधने हटवण्याचा आणि पुनर्प्राप्त करता येण्याजोगी संसाधने पर्ज करण्याचा तुमचा हेतू असेल तेव्हाच दोन्ही वापरा. ही विध्वंसक साफसफाई आहे; सर्वसाधारण दुरुस्ती किंवा स्थानिक स्थिती रीसेट करण्याची पद्धत नाही.

Azure पोर्टलमध्ये संसाधने हाताने हटवल्यानंतर किंवा टेम्पलेट्स, एन्व्हायर्नमेंट्स अथवा संसाधन गटांच्या नामकरण पद्धती बदलताना हे विशेषतः उपयुक्त ठरते.


### अनेक एन्व्हायर्नमेंट्स व्यवस्थापित करणे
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

## 🔐 प्रमाणीकरण आणि क्रेडेन्शियल्स

तैनातीसाठीचे प्रमाणीकरण वेगळे ओळखा (`azd auth login`) अनुप्रयोगाच्या SDK प्रमाणीकरणापासून (`DefaultAzureCredential`). या दोन्ही स्वतंत्र गोष्टी आहेत. azd डीफॉल्टनुसार Azure CLI क्रेडेन्शियल्स वापरत नाही.

### Azure CLI प्रमाणीकरण (`az login`)

चालवा `azd auth login` azd साठी. पुढील Azure CLI कमांड्स ऐच्छिक आहेत आणि त्यांचे प्रमाणीकरण `az` कमांड्स स्वतंत्रपणे करतात:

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

### प्रमाणीकरणाचा कार्यप्रवाह
1. **परस्परसंवादी लॉगिन**: प्रमाणीकरणासाठी तुमचा डीफॉल्ट ब्राउझर उघडतो
2. **डिव्हाइस कोड प्रवाह**: ब्राउझरचा प्रवेश नसलेल्या वातावरणांसाठी
3. **सेवा प्रिन्सिपल**: स्वयंचलन आणि CI/CD परिस्थितींसाठी
4. **व्यवस्थापित ओळख**: Azure-होस्ट केलेल्या अनुप्रयोगांसाठी

### DefaultAzureCredential साखळी

`DefaultAzureCredential` हा क्रेडेन्शियल प्रकार ठरावीक क्रमाने अनेक क्रेडेन्शियल स्रोत आपोआप वापरून पाहतो आणि प्रमाणीकरणाचा अनुभव सोपा करतो:

#### अनुप्रयोग SDK क्रेडेन्शियल साखळी

नेमकी साखळी Azure Identity SDK ची भाषा, आवृत्ती, स्थापित प्लगइन आणि पर्यायांवर अवलंबून असते. हे आकृतीचित्र संकल्पनात्मक आहे; azd प्रमाणीकरणाचा निश्चित क्रम नाही. अलीकडील SDK मध्ये Azure Developer CLI क्रेडेन्शियल्सचाही समावेश असू शकतो.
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

#### 1. पर्यावरणीय चल
```bash
# Set environment variables for service principal
export AZURE_CLIENT_ID="<app-id>"
export AZURE_CLIENT_SECRET="<password>"
export AZURE_TENANT_ID="<tenant-id>"
```

#### 2. वर्कलोड ओळख (Kubernetes/GitHub Actions)
यामध्ये आपोआप वापरले जाते:
- Azure Kubernetes Service (AKS) वर्कलोड ओळखीसह
- OIDC फेडरेशनसह GitHub Actions
- इतर फेडरेटेड ओळख परिस्थिती

#### 3. व्यवस्थापित ओळख
यांसारख्या Azure संसाधनांसाठी:
- व्हर्च्युअल मशीन्स
- App Service
- Azure Functions
- Container Instances

```bash
# Inspect a deployed Container App's configured identity (requires az login)
az containerapp show --name "<app-name>" --resource-group "<rg-name>" --query identity
```

#### 4. विकासक साधनांसह एकत्रीकरण
- **Visual Studio**: साइन-इन केलेले खाते आपोआप वापरते
- **VS Code**: समर्थन SDK आणि त्याच्या समर्थित ब्रोकरवर अवलंबून असते/प्लगइन सेटअप
- **Azure CLI**: वापरते `az login` क्रेडेन्शियल्स (स्थानिक विकासासाठी सर्वाधिक सामान्य)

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

### प्रमाणीकरणासाठी सर्वोत्तम पद्धती

#### स्थानिक विकासासाठी
```bash
# 1. Log in to azd
azd auth login

# 2. Select the subscription for this initialized environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# 3. Check azd sign-in details (read the status message)
azd auth login --check-status
```

#### CI साठी/CD पाइपलाइन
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

#### उत्पादन वातावरणांसाठी
- वापरा **व्यवस्थापित ओळख** Azure संसाधनांवर चालत असताना
- वापरा **सेवा प्रिन्सिपल** स्वयंचलनाच्या परिस्थितींसाठी
- कोड किंवा कॉन्फिगरेशन फाइलमध्ये क्रेडेन्शियल्स साठवणे टाळा
- वापरा **Azure Key Vault** संवेदनशील कॉन्फिगरेशनसाठी

### सामान्य प्रमाणीकरण समस्या आणि उपाय

#### समस्या: "No subscription found"
```bash
# Solution: Set default subscription
az account list --output table
az account set --subscription "<subscription-id>"
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"
```

#### समस्या: "Insufficient permissions"
```bash
# Solution: Check and assign required roles
az role assignment list --assignee $(az account show --query user.name --output tsv)

# Common required roles:
# - Contributor (for resource management)
# - User Access Administrator (for role assignments)
```

#### समस्या: "Token expired"
```bash
# Solution: Re-authenticate
az logout
az login
azd auth logout
azd auth login
```

### वेगवेगळ्या परिस्थितींमधील प्रमाणीकरण

#### स्थानिक विकास
```bash
# Personal development account
az login
azd auth login
```

#### संघ विकास
```bash
# Use specific tenant for organization
az login --tenant contoso.onmicrosoft.com
azd auth login --tenant-id "<tenant-id>"
```

#### बहु-टेनंट परिस्थिती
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

### सुरक्षा विचार

1. **क्रेडेन्शियल साठवण**: स्रोत कोडमध्ये क्रेडेन्शियल्स कधीही साठवू नका
2. **व्याप्ती मर्यादा**: सेवा प्रिन्सिपलसाठी किमान विशेषाधिकाराचे तत्त्व वापरा
3. **टोकन रोटेशन**: सेवा प्रिन्सिपलची गुपिते नियमितपणे बदला
4. **ऑडिट मागोवा**: प्रमाणीकरण आणि उपयोजन क्रियाकलापांचे निरीक्षण करा
5. **नेटवर्क सुरक्षा**: शक्य असल्यास खाजगी एंडपॉइंट वापरा

### प्रमाणीकरण समस्यांचे निवारण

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

## कमांड शोध

### शोध
```bash
azd template list              # Browse templates
azd template list --help       # Template discovery options
azd init --help               # Initialization options
```

### प्रकल्प व्यवस्थापन
```bash
azd show                     # Project overview
azd env list                # Available environments and selected default
azd config show            # Configuration settings
```

### निरीक्षण
```bash
azd monitor                  # Open Azure portal monitoring
azd monitor --logs           # View application logs
azd monitor --live           # View live metrics
azd pipeline config          # Set up CI/CD
```

## सर्वोत्तम पद्धती

### 1. अर्थपूर्ण नावे वापरा
```bash
# Good
azd env new production-east
azd init --template todo-nodejs-mongo .

# Avoid
azd env new env1
azd init --template template1 .
```

### 2. टेम्पलेटचा प्रभावी वापर करा
- विद्यमान टेम्पलेटपासून सुरुवात करा
- तुमच्या गरजांनुसार सानुकूलित करा
- तुमच्या संस्थेसाठी पुन्हा वापरता येतील अशी टेम्पलेट तयार करा

### 3. वातावरणांचे पृथक्करण
- विकासासाठी स्वतंत्र वातावरण वापरा/स्टेजिंग/उत्पादन
- स्थानिक मशीनवरून थेट उत्पादनात कधीही उपयोजन करू नका
- वापरा/उत्पादन उपयोजनांसाठी CD पाइपलाइन

### 4. कॉन्फिगरेशन व्यवस्थापन
- गुपितांसाठी व्यवस्थापित ओळख आणि Key Vault वापरा; सामान्य `azd env set` मूल्ये स्थानिक पातळीवर साध्या मजकूरात असतात
- कॉन्फिगरेशन आवृत्ती नियंत्रणात ठेवा
- वातावरणानुसार असलेल्या सेटिंग्जचे दस्तऐवजीकरण करा

## शिकण्याचा क्रम

### नवशिक्या (आठवडा 1-2)
1. azd स्थापित करा आणि प्रमाणीकरण करा
2. साधे टेम्पलेट उपयोजित करा
3. प्रकल्पाची रचना समजून घ्या
4. मूलभूत कमांड शिका (up, down, deploy)

### मध्यम स्तर (आठवडा 3-4)
1. टेम्पलेट सानुकूलित करा
2. अनेक वातावरणे व्यवस्थापित करा
3. पायाभूत सुविधांचा कोड समजून घ्या
4. CI सेटअप करा/CD पाइपलाइन

### प्रगत (आठवडा 5+)
1. सानुकूल टेम्पलेट तयार करा
2. प्रगत पायाभूत सुविधा पद्धती
3. बहु-प्रदेशीय उपयोजने
4. एंटरप्राइझ-स्तरीय कॉन्फिगरेशन

## पुढील पायऱ्या

**📖 प्रकरण 1 चे अध्ययन सुरू ठेवा:**
- [स्थापना आणि सेटअप](installation.md) - azd स्थापित करा आणि कॉन्फिगर करा
- [तुमचा पहिला प्रकल्प](first-project.md) - प्रत्यक्ष सरावाचे ट्युटोरियल पूर्ण करा
- [कॉन्फिगरेशन मार्गदर्शक](../chapter-03-configuration/configuration.md) - प्रगत कॉन्फिगरेशन पर्याय

**🎯 पुढील प्रकरणासाठी तयार आहात?**
- [प्रकरण 2: AI-केंद्रित विकास](../chapter-02-ai-development/microsoft-foundry-integration.md) - AI अनुप्रयोग तयार करण्यास सुरुवात करा

## अतिरिक्त संसाधने

- [Azure Developer CLI परिचय](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [टेम्पलेट गॅलरी](https://azure.github.io/awesome-azd/)
- [समुदाय नमुने](https://github.com/Azure-Samples)

---

## 🙋 वारंवार विचारले जाणारे प्रश्न

### सामान्य प्रश्न

**प्रश्न: AZD आणि Azure CLI यांमध्ये काय फरक आहे?**

उत्तर: Azure CLI (`az`) वैयक्तिक Azure संसाधने व्यवस्थापित करण्यासाठी आहे. AZD (`azd`) संपूर्ण अनुप्रयोग व्यवस्थापित करण्यासाठी आहे:

```bash
# Azure CLI - Low-level resource management
az webapp create --name myapp --resource-group rg
az sql server create --name myserver --resource-group rg
# ...many more commands needed

# AZD - Application-level management
azd up  # Deploys entire app with all resources
```

**याचा विचार असा करा:**
- `az` = स्वतंत्र लेगो विटांवर काम करणे
- `azd` = संपूर्ण लेगो संचांसह काम करणे

---

**प्रश्न: AZD वापरण्यासाठी मला Bicep किंवा Terraform माहित असणे आवश्यक आहे का?**

उत्तर: नाही! टेम्पलेटपासून सुरुवात करा:
```bash
# Use existing template - no IaC knowledge needed
azd init --template todo-nodejs-mongo .
azd up
```

पायाभूत सुविधा सानुकूलित करण्यासाठी तुम्ही नंतर Bicep शिकू शकता. शिकण्यासाठी टेम्पलेटमध्ये कार्यरत उदाहरणे दिलेली असतात.

---

**प्रश्न: AZD टेम्पलेट चालवण्याचा खर्च किती येतो?**

उत्तर: खर्च प्रदेश, SKU, अपटाइम, डेटाबेस मोड आणि मॉडेलच्या वापरानुसार बदलतो. विकासाचे वातावरण निष्क्रिय असतानाही महिन्याला मोठा खर्च होऊ शकतो; सर्वत्र लागू होणारी $50-150 ची मर्यादा गृहीत धरू नका:

```bash
# Preview resource changes (not prices)
azd provision --preview

# Always cleanup when not using
azd down --force --purge  # Removes all resources
```

**उपयुक्त सूचना:** उपलब्ध असल्यास मोफत स्तर वापरा:
- App Service: F1 (मोफत) स्तर
- Azure OpenAI: सर्वांसाठी हमखास मासिक मोफत टोकन भत्ता नाही; सध्याच्या मॉडेल आणि ऑफरचे दर तपासा
- Cosmos DB: पात्र तरतूद-थ्रूपुट खाती मोफत स्तर निवडू शकतात; सर्व्हरलेस टेम्पलेट्स आपोआप पात्र ठरत नाहीत

---

**प्रश्न: विद्यमान Azure संसाधनांसह AZD वापरता येईल का?**

उत्तर: हो, पण नव्याने सुरुवात करणे अधिक सोपे आहे. संपूर्ण जीवनचक्राचे व्यवस्थापन AZD करत असताना ते सर्वोत्तम काम करते. विद्यमान संसाधनांसाठी:

```bash
# Option 1: Import existing resources (advanced)
azd init
# Then modify infra/ to reference existing resources

# Option 2: Start fresh (recommended)
azd init --template "<verified-template-name>" .
azd up  # Creates new environment
```

---

**प्रश्न: माझा प्रकल्प सहकाऱ्यांसोबत कसा शेअर करू?**

उत्तर: AZD प्रकल्प Git मध्ये कमिट करा (पण .azure फोल्डर कमिट करू नका):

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

सर्वांना त्याच टेम्पलेटवरून एकसारखी पायाभूत सुविधा मिळते.

---

### समस्यानिवारणासंबंधी प्रश्न

**प्रश्न: "azd up" अर्ध्यावर अयशस्वी झाले. मी काय करू?**

उत्तर: त्रुटी तपासा, ती दुरुस्त करा आणि पुन्हा प्रयत्न करा:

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

**सर्वाधिक सामान्य समस्या:** चुकीचे Azure सबस्क्रिप्शन निवडले आहे
```bash
az account list --output table
az account set --subscription "<correct-subscription>"
azd env set AZURE_SUBSCRIPTION_ID "<correct-subscription-id>"
```

---

**प्रश्न: पुन्हा तरतूद न करता फक्त कोडमधील बदल कसे उपयोजित करू?**

उत्तर: वापरा `azd deploy` ऐवजी `azd up`:

```bash
azd up          # First time: provision + deploy (slow)

# Make code changes...

azd deploy      # Subsequent times: deploy only (fast)
```

वेगाची तुलना:
- `azd up`: 10-15 मिनिटे (पायाभूत सुविधांची तरतूद करते)
- `azd deploy`: 2-5 मिनिटे (फक्त कोड)

---

**प्रश्न: पायाभूत सुविधांची टेम्पलेट मी सानुकूलित करू शकतो का?**

उत्तर: हो! मधील Bicep फाइल्स संपादित करा `infra/`:

```bash
# After azd init
cd infra/
code main.bicep  # Edit in VS Code

# Preview changes
azd provision --preview

# Apply changes
azd provision
```

**सूचना:** लहान बदलांपासून सुरुवात करा - आधी SKU बदला:
```bicep
// infra/main.bicep
sku: {
  name: 'B1'  // Change to 'P1V2' for production
}
```

---

**प्रश्न: AZD ने तयार केलेले सर्व काही कसे हटवू?**

उत्तर: एका कमांडने सर्व संसाधने काढली जातात:

```bash
azd down --force --purge

# This deletes:
# - Azure resources/resource groups discovered for the selected environment
# - Supported soft-deleted resources, if purge protection allows
# Local .azure files remain; shared/external resources may remain too.
```

**ही कमांड नेहमी चालवा, जेव्हा:**
- टेम्पलेटची चाचणी पूर्ण झाली असेल
- वेगळ्या प्रकल्पाकडे जात असाल
- नव्याने सुरुवात करायची असेल

**खर्च तपासणी:** Azure मधील हटवण्याची पुष्टी करा आणि राखून ठेवलेली/सामायिक संसाधने तपासा. आधीच लागलेले शुल्क लागू राहते.

---

**प्रश्न: Azure Portal मध्ये चुकून संसाधने हटवली तर काय?**

उत्तर: AZD ची स्थिती विसंगत होऊ शकते. सुरुवातीपासून स्वच्छ सेटअप करण्याची पद्धत:

```bash
# 1. Delete remaining resources only if that is your intent
azd down --force --purge

# 2. Start fresh
azd up

# Alternative: Let AZD detect and fix
azd provision  # Will create missing resources
```

---

### प्रगत प्रश्न

**प्रश्न: CI/CD पाइपलाइनमध्ये AZD वापरता येईल का?**

उत्तर: हो! GitHub Actions चे उदाहरण:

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

**प्रश्न: गुपिते आणि संवेदनशील डेटा कसा हाताळू?**

उत्तर: Key Vault स्पष्टपणे वापरा. `azd env set` स्थानिक पर्यावरण फाइलमध्ये सामान्य मूल्ये लिहिते; ते आपोआप व्हॉल्ट तयार करत नाही, भूमिका नियुक्त करत नाही किंवा तुमच्या अनुप्रयोगात गुपिते समाविष्ट करत नाही.

```bash
# Interactive: create/select a Key Vault secret and save its reference
azd env set-secret DATABASE_PASSWORD
```

तुमच्याकडे योग्य व्हॉल्ट परवानग्या असणे आवश्यक आहे. तुमच्या पायाभूत सुविधांनी/अनुप्रयोगाने अद्याप गुपित वापरणाऱ्या घटकाशी ते जोडले पाहिजे आणि रनटाइम ओळखीला प्रवेश दिला पाहिजे. लॉगमध्ये उकललेली गुपित मूल्ये छापू नका.

**कधीही कमिट करू नका:**
- `.azure/` फोल्डर (यात वातावरणाचा डेटा असतो)
- `.env` फाइल्स (स्थानिक गुपिते)
- कनेक्शन स्ट्रिंग्ज

---

**प्रश्न: अनेक प्रदेशांमध्ये उपयोजन करता येईल का?**

उत्तर: हो, प्रत्येक प्रदेशासाठी वातावरण तयार करा:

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

खऱ्या बहु-प्रदेशीय अनुप्रयोगांसाठी, एकाच वेळी अनेक प्रदेशांमध्ये उपयोजन करण्यासाठी Bicep टेम्पलेट सानुकूलित करा.

---

**प्रश्न: अडचण आल्यास मदत कुठे मिळेल?**

1. **AZD दस्तऐवजीकरण:** https://learn.microsoft.com/azure/developer/azure-developer-cli/
2. **GitHub समस्या:** https://github.com/Azure/azure-dev/issues
3. **Discord:** [Azure Discord](https://discord.gg/microsoft-azure) - #azure-developer-cli चॅनेल
4. **Stack Overflow:** टॅग `azure-developer-cli`
5. **हा अभ्यासक्रम:** [समस्यानिवारण मार्गदर्शक](../chapter-07-troubleshooting/common-issues.md)

**उपयुक्त सूचना:** प्रश्न विचारण्यापूर्वी, हे चालवा:
```bash
azd show       # Shows current state
azd version    # Shows your version
```
लवकर मदत मिळवण्यासाठी तुमच्या प्रश्नासोबत ही माहिती द्या.

---

## 🎓 पुढे काय?

आता तुम्हाला AZD ची मूलतत्त्वे समजली आहेत. तुमचा मार्ग निवडा:

### 🎯 नवशिक्यांसाठी:
1. **पुढे:** [स्थापना आणि सेटअप](installation.md) - तुमच्या मशीनवर AZD स्थापित करा
2. **त्यानंतर:** [तुमचा पहिला प्रकल्प](first-project.md) - तुमचा पहिला अॅप उपयोजित करा
3. **सराव करा:** या धड्यातील तिन्ही सराव पूर्ण करा

### 🚀 AI विकासकांसाठी:
1. **थेट जा:** [प्रकरण 2: AI-केंद्रित विकास](../chapter-02-ai-development/microsoft-foundry-integration.md)
2. **उपयोजित करा:** रिकाम्या प्रकल्प डिरेक्टरीमध्ये यापासून सुरुवात करा `azd init --template get-started-with-ai-chat .`
3. **शिका:** उपयोजन करतानाच तयार करा

### 🏗️ अनुभवी विकासकांसाठी:
1. **पुन्हा पाहा:** [कॉन्फिगरेशन मार्गदर्शक](../chapter-03-configuration/configuration.md) - प्रगत सेटिंग्ज
2. **अन्वेषण करा:** [कोड म्हणून पायाभूत सुविधा](../chapter-04-infrastructure/provisioning.md) - Bicep चा सखोल अभ्यास
3. **तयार करा:** तुमच्या टेक स्टॅकसाठी सानुकूल टेम्पलेट तयार करा

---

**प्रकरण नेव्हिगेशन:**
- **📚 अभ्यासक्रमाचे मुख्य पृष्ठ**: [नवशिक्यांसाठी AZD](../../README.md)
- **📖 सध्याचे प्रकरण**: प्रकरण 1 - पाया आणि झटपट सुरुवात  
- **⬅️ मागील**: [अभ्यासक्रमाचा आढावा](../../README.md#-chapter-1-foundation--quick-start)
- **➡️ पुढील**: [स्थापना आणि सेटअप](installation.md)
- **🚀 पुढील प्रकरण**: [प्रकरण 2: AI-केंद्रित विकास](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->