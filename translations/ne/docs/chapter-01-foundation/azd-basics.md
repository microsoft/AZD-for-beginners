# AZD का आधारभूत कुराहरू - मुख्य अवधारणा र आधारहरू

**अध्याय नेभिगेसन:**
- **📚 पाठ्यक्रमको गृहपृष्ठ**: [सुरुआतीहरूका लागि AZD](../../README.md)
- **📖 हालको अध्याय**: अध्याय १ - आधार र द्रुत सुरुआत
- **⬅️ अघिल्लो**: [पाठ्यक्रमको अवलोकन](../../README.md#-chapter-1-foundation--quick-start)
- **➡️ अर्को**: [स्थापना र सेटअप](installation.md)
- **🚀 अर्को अध्याय**: [अध्याय २: AI-प्रथम विकास](../chapter-02-ai-development/microsoft-foundry-integration.md)

## परिचय

> यस मितिमा समीक्षा गरिएको `azd 1.37.2` (नोभेम्बर २०२६). Bash आदेशहरूमा उद्धरणचिह्नभित्रका प्लेसहोल्डरहरू हुन्छन्, जसलाई तपाईंले बदल्नुपर्छ। टेम्प्लेट कार्यप्रवाहहरूले हालको डाइरेक्टरी सुरु गर्न `.` प्रयोग गर्छन्; डाइरेक्टरीको तर्क नदिँदा, टेम्प्लेटको प्रारम्भले उपडाइरेक्टरी सिर्जना गर्छ र तपाईंको शेलको हालको कार्यशील डाइरेक्टरी परिवर्तन गर्दैन। उन्नत कोड उदाहरणहरू केवल बुझाउनका लागि हुन्, पूर्ण परियोजना होइनन्।

यस पाठले तपाईंलाई Azure Developer CLI (azd)सँग परिचित गराउँछ, जुन स्थानीय विकासदेखि Azure मा परिनियोजनसम्मको तपाईंको यात्रा तीव्र बनाउने शक्तिशाली कमान्ड-लाइन उपकरण हो। तपाईंले आधारभूत अवधारणा र मुख्य सुविधाहरू सिक्नुहुनेछ र azd ले क्लाउड-नेटिभ अनुप्रयोगहरूको परिनियोजन कसरी सरल बनाउँछ भन्ने बुझ्नुहुनेछ।

## सिकाइका लक्ष्यहरू

यो पाठको अन्त्यसम्ममा तपाईंले:
- Azure Developer CLI के हो र यसको प्राथमिक उद्देश्य के हो भनेर बुझ्नुहुनेछ
- टेम्प्लेट, वातावरण र सेवाका मुख्य अवधारणाहरू सिक्नुहुनेछ
- टेम्प्लेटमा आधारित विकास र कोडका रूपमा पूर्वाधारलगायतका प्रमुख सुविधाहरू अन्वेषण गर्नुहुनेछ
- azd परियोजनाको संरचना र कार्यप्रवाह बुझ्नुहुनेछ
- आफ्नो विकास वातावरणका लागि azd स्थापना र कन्फिगर गर्न तयार हुनुहुनेछ

## सिकाइका उपलब्धिहरू

यो पाठ पूरा गरेपछि, तपाईं सक्षम हुनुहुनेछ:
- आधुनिक क्लाउड विकास कार्यप्रवाहमा azd को भूमिका व्याख्या गर्न
- azd परियोजना संरचनाका अवयवहरू पहिचान गर्न
- टेम्प्लेट, वातावरण र सेवाहरूले कसरी मिलेर काम गर्छन् भनेर वर्णन गर्न
- azd मार्फत कोडका रूपमा पूर्वाधारको फाइदा बुझ्न
- विभिन्न azd आदेश र तिनका प्रयोजनहरू पहिचान गर्न

## Azure Developer CLI के हो (azd)?

Azure Developer CLI (azd) स्थानीय विकासदेखि Azure मा परिनियोजनसम्मको तपाईंको यात्रा तीव्र बनाउन बनाइएको कमान्ड-लाइन उपकरण हो। यसले Azure मा क्लाउड-नेटिभ अनुप्रयोगहरू निर्माण, परिनियोजन र व्यवस्थापन गर्ने प्रक्रिया सरल बनाउँछ।

### azd मार्फत के परिनियोजन गर्न सकिन्छ?

azd ले विभिन्न प्रकारका कार्यभारलाई समर्थन गर्छ—र यो सूची निरन्तर बढिरहेको छ। अहिले तपाईं azd प्रयोग गरेर यी परिनियोजन गर्न सक्नुहुन्छ:

| कार्यभारको प्रकार | उदाहरणहरू | एउटै कार्यप्रवाह? |
|---------------|----------|----------------|
| **परम्परागत अनुप्रयोगहरू** | वेब एप, REST API, स्थिर साइटहरू | ✅ `azd up` |
| **सेवा र माइक्रोसर्भिसहरू** | Container Apps, Function Apps, बहु-सेवा ब्याकएन्डहरू | ✅ `azd up` |
| **AI-सञ्चालित अनुप्रयोगहरू** | Microsoft Foundry Models भएका च्याट एप, AI Search भएका RAG समाधानहरू | ✅ `azd up` |
| **बुद्धिमान एजेन्टहरू** | Foundry मा होस्ट गरिएका एजेन्ट, बहु-एजेन्ट संयोजनहरू | ✅ `azd up` |

मुख्य कुरा के हो भने **तपाईंले जे परिनियोजन गरे पनि azd को जीवनचक्र उस्तै रहन्छ**. तपाईंले परियोजना सुरु गर्नुहुन्छ, पूर्वाधार उपलब्ध गराउनुहुन्छ, आफ्नो कोड परिनियोजन गर्नुहुन्छ, एप अनुगमन गर्नुहुन्छ र सफा गर्नुहुन्छ—चाहे त्यो साधारण वेबसाइट होस् वा जटिल AI एजेन्ट।

यो निरन्तरता योजनाबद्ध रूपमा राखिएको हो। azd ले AI क्षमताहरूलाई तपाईंको अनुप्रयोगले प्रयोग गर्न सक्ने अर्को प्रकारको सेवाका रूपमा लिन्छ, पूर्णतः फरक कुराका रूपमा होइन। azd को दृष्टिकोणबाट, Microsoft Foundry Models द्वारा सञ्चालित च्याट एन्डपोइन्ट पनि कन्फिगर र परिनियोजन गर्नुपर्ने अर्को सेवा मात्रै हो।

### 🎯 AZD किन प्रयोग गर्ने? वास्तविक जीवनको तुलना

डेटाबेससहितको साधारण वेब एप परिनियोजन गर्ने तुलना गरौँ:

#### ❌ AZD बिना: Azure मा म्यानुअल परिनियोजन (३० मिनेटभन्दा बढी)

**चलाउन मिल्ने अनुप्रयोग सुरुआती नमुना होइन, उदाहरणका लागि देखाइएको Bash तुलना.** यसमा पहिलेबाटै अनुप्रयोग कोड, अद्वितीय स्रोत नाम, Azure CLI प्रमाणीकरण र आवश्यक CLI एक्सटेन्सनहरू भएको मानिएको छ। समर्थित सुरुदेखि अन्त्यसम्मको प्रक्रियाका लागि तलको टेम्प्लेट अभ्यास प्रयोग गर्नुहोस्।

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

**समस्याहरू:**
- ❌ क्रम मिलाएर सम्झनुपर्ने र चलाउनुपर्ने १५ भन्दा बढी आदेश
- ❌ ३०–४५ मिनेटको म्यानुअल काम
- ❌ गल्ती गर्न सजिलो (टाइपो, गलत प्यारामिटरहरू)
- ❌ प्रमाणपत्रहरू स्पष्ट रूपमा व्यवस्थापन गर्नुपर्छ; डिबग लग र शेल ट्रेसिङबाट ती खुल्न सक्छन्
- ❌ केही असफल भएमा स्वचालित रूपमा अघिल्लो अवस्थामा फर्काउने सुविधा छैन
- ❌ टोलीका सदस्यहरूका लागि दोहोर्‍याउन कठिन
- ❌ हरेक पटक फरक (पुनरुत्पादन गर्न नसकिने)

#### ✅ AZD सहित: स्वचालित परिनियोजन (५ आदेश, १०–१५ मिनेट)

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

**फाइदाहरू:**
- ✅ **५ आदेश** १५ भन्दा बढी म्यानुअल चरणको सट्टा
- ✅ **१०–१५ मिनेट** कुल समय (धेरैजसो Azure को प्रतीक्षामा)
- ✅ **कम म्यानुअल गल्तीहरू** - एकरूप, टेम्प्लेटमा आधारित कार्यप्रवाह
- ✅ **सुरक्षित गोप्य जानकारी व्यवस्थापन** - धेरै टेम्प्लेटले Azure-व्यवस्थित गोप्य भण्डारण प्रयोग गर्छन्
- ✅ **दोहोर्‍याउन मिल्ने परिनियोजनहरू** - हरेक पटक उही कार्यप्रवाह
- ✅ **दोहोर्‍याउन मिल्ने पूर्वाधार परिभाषाहरू** - कोटा, क्षेत्र उपलब्धता र टेम्प्लेट संस्करणमा निर्भर
- ✅ **टोलीका लागि तयार** - जोसुकैले उही आदेशहरू प्रयोग गरेर परिनियोजन गर्न सक्छ
- ✅ **कोडका रूपमा पूर्वाधार** - संस्करण नियन्त्रणमा राखिएका Bicep टेम्प्लेटहरू
- ✅ **टेम्प्लेटद्वारा परिभाषित अनुगमन** - टेम्प्लेटमा समावेश भएमा Application Insights

### समय र विश्वसनीयता

माथिका समयहरू अनुमान हुन्, बेन्चमार्क होइनन्। azd ले समन्वय गर्नुपर्ने आदेशहरूको संख्या घटाउँछ, तर परिनियोजनको अवधि सुनिश्चित गर्दैन, त्रुटिहरू हटाउँदैन वा अनुप्रयोग र/डेटाबेसलाई स्वचालित रूपमा अघिल्लो अवस्थामा फर्काउँदैन। काम गरिरहेका संस्करणहरू स्रोत नियन्त्रणमा राख्नुहोस् र पुनर्प्राप्ति प्रक्रिया परीक्षण गर्नुहोस्।

## मुख्य अवधारणाहरू

### टेम्प्लेटहरू
टेम्प्लेटहरू azd का आधार हुन्। तिनमा यी कुरा समावेश हुन्छन्:
- **अनुप्रयोग कोड** - तपाईंको स्रोत कोड र निर्भरताहरू
- **पूर्वाधार परिभाषाहरू** - Bicep वा Terraform मा परिभाषित Azure स्रोतहरू
- **कन्फिगरेसन फाइलहरू** - सेटिङहरू र वातावरणीय चरहरू
- **परिनियोजन स्क्रिप्टहरू** - स्वचालित परिनियोजन कार्यप्रवाहहरू

### वातावरणहरू
वातावरणहरूले विभिन्न परिनियोजन लक्ष्य जनाउँछन्:
- **विकास** - परीक्षण र विकासका लागि
- **स्टेजिङ** - उत्पादनपूर्व वातावरण
- **उत्पादन** - प्रत्यक्ष उत्पादन वातावरण

प्रत्येक वातावरणले आफ्नै यी कुरा राख्छ:
- वातावरणको नाम र मानहरू; स्रोतहरूको पृथकीकरण पूर्वाधार टेम्प्लेटमा निर्भर हुन्छ
- कन्फिगरेसन सेटिङहरू
- परिनियोजन अवस्था

### सेवाहरू
सेवाहरूले `azure.yaml` परिनियोजन गर्न सकिने अनुप्रयोगका अवयवहरू जनाउँछन्:
- **फ्रन्टएन्ड** - वेब अनुप्रयोगहरू, SPAहरू
- **ब्याकएन्ड** - APIहरू, माइक्रोसर्भिसहरू

डेटाबेस र भण्डारण सामान्यतया पूर्वाधार स्रोतका रूपमा उपलब्ध गराइन्छन्, `host: postgres`.

## मुख्य सुविधाहरू

### १. टेम्प्लेटमा आधारित विकास
```bash
# Browse available templates
azd template list

# Initialize from a template
azd init --template "<template-name>" .
```

### २. कोडका रूपमा पूर्वाधार
- **Bicep** - Azure को डोमेन-विशिष्ट भाषा
- **Terraform** - बहु-क्लाउड पूर्वाधार उपकरण
- Bicep ले ARM टेम्प्लेटमा कम्पाइल गर्छ; कच्चा ARM JSON छुट्टै अन्तर्निर्मित `infra.provider`.

### ३. एकीकृत कार्यप्रवाहहरू
```bash
# Complete deployment workflow
azd up            # Provision + Deploy this is hands off for first time setup

# 🧪 NEW: Preview infrastructure changes before deployment (SAFE)
azd provision --preview    # Simulate infrastructure deployment without making changes

azd provision     # Create Azure resources if you update the infrastructure use this
azd deploy        # Deploy application code or redeploy application code once update
azd down          # Clean up resources
```

#### 🛡️ पूर्वावलोकनमार्फत सुरक्षित पूर्वाधार योजना
यो `azd provision --preview` आदेशले सुरक्षित परिनियोजनलाई निकै सहज बनाउँछ:
- **ड्राइ-रन विश्लेषण** - के सिर्जना, परिमार्जन वा मेटिनेछ भनेर देखाउँछ
- **पूर्वाधार लागू हुँदैन** - प्रदायकका परिवर्तनहरूको समीक्षा गर्छ; पहिले परियोजनाका हुकहरू जाँच्नुहोस्, किनकि हुकहरूले असर पार्ने आदेश चलाउन सक्छन्
- **टोलीको सहकार्य** - परिनियोजनअघि पूर्वावलोकनका नतिजा साझा गर्नुहोस्
- **लागत योजनाका लागि आधार** - प्रस्तावित SKUहरू जाँच्नुहोस्, त्यसपछि Azure Pricing Calculator बाट तिनको मूल्य निकाल्नुहोस्; पूर्वावलोकनले मूल्य गणना गर्दैन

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

**कार्यप्रवाहको व्याख्या:**
1. **प्रारम्भ** - टेम्प्लेट वा नयाँ परियोजनाबाट सुरु गर्नुहोस्
2. **प्रमाणीकरण** - Azure मा प्रमाणीकरण गर्नुहोस्
3. **वातावरण** - पृथक परिनियोजन वातावरण सिर्जना गर्नुहोस्
4. **पूर्वावलोकन** - 🆕 पूर्वाधार परिवर्तनहरू सधैँ पहिले पूर्वावलोकन गर्नुहोस् (सुरक्षित अभ्यास)
5. **स्रोत उपलब्ध गराउनुहोस्** - Azure स्रोतहरू सिर्जना/वा अद्यावधिक गर्नुहोस्
6. **परिनियोजन** - आफ्नो अनुप्रयोग कोड पठाउनुहोस्
7. **अनुगमन** - अनुप्रयोगको कार्यसम्पादन अवलोकन गर्नुहोस्
8. **पुनरावृत्ति** - परिवर्तन गरेर कोड पुनः परिनियोजन गर्नुहोस्
9. **सफाइ** - काम सकिएपछि स्रोतहरू हटाउनुहोस्

### ४. वातावरण व्यवस्थापन
```bash
# Create and manage environments
azd env new "<environment-name>"
azd env select "<environment-name>"
azd env list
```

### ५. एक्सटेन्सन र AI आदेशहरू

मुख्य CLI भन्दा बढी क्षमता थप्न azd ले एक्सटेन्सन प्रणाली प्रयोग गर्छ। यो AI कार्यभारका लागि विशेष उपयोगी हुन्छ:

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

**एन्डपोइन्टसम्मको एजेन्ट जीवनचक्र.** GA `microsoft.foundry` बन्डलमा `azure.ai.agents` र अन्य छ वटा मुख्य एक्सटेन्सन समावेश छन्। मूल्याङ्कनका लागि `azure.ai.evaluations` छुट्टै स्थापना गर्नुहोस्। यस कार्यप्रवाहका लागि `azd >= 1.37.0` प्रयोग गर्नुहोस्। सुरुको दिनमै यी सबै आवश्यक पर्दैनन्:

| चरण | आदेश | यसले गर्ने काम |
|-------|---------|--------------|
| **ढाँचा तयार गर्नुहोस्** | `azd ai agent init --template <path-to-azure.yaml>` | हालको एजेन्ट परियोजना टेम्प्लेट अपनाउनुहोस् |
| **स्थानीय रूपमा चलाउनुहोस्** | `azd ai agent run`, त्यसपछि अर्को टर्मिनलमा `azd ai agent invoke --local "Test prompt"` चलाउनुहोस् | Agent Inspector मा स्थानीय गतिविधि जाँच्नुहोस्; मोडेल कलहरू अझै पनि Azure प्रयोग गर्छन् |
| **परिनियोजन गर्नुहोस्** | `azd deploy` | कोड-मोडमा होस्ट गरिएका एजेन्टका लागि, टाढाको Foundry बिल्डमा स्रोत अपलोड गर्नुहोस् |
| **परीक्षण गर्नुहोस्** | `azd ai agent invoke` | एजेन्टलाई कल गरेर प्रतिक्रियाको समय हेर्नुहोस् |
| **मापन गर्नुहोस्** | `azd ai eval init`, `generate`, `run start` | अलग एक्सटेन्सन प्रयोग गरेर मूल्याङ्कनहरू कन्फिगर, परिनियोजन र चलाउनुहोस् |
| **सुधार गर्नुहोस्** | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | एजेन्टलाई अनुकूलन गर्न मिल्दो मूल्याङ्कन पुनः प्रयोग गर्नुहोस् |
| **निरीक्षण गर्नुहोस्** | `azd ai agent endpoint show` | प्रत्यक्ष एन्डपोइन्टको कन्फिगरेसन हेर्नुहोस् |
| **सफा गर्नुहोस्** | `azd ai agent delete` | होस्ट गरिएको एजेन्ट र यसका सबै संस्करण मेटाउनुहोस् |

> सुरुमा [GA होस्ट गरिएको एजेन्टसम्बन्धी मार्गनिर्देशन](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)प्रयोग गर्नुहोस्, जसमा पूर्वआवश्यकता, स्रोत उपलब्ध गराउने प्रक्रिया र सुरक्षित सफाइ समेटिएका छन्। एक्सटेन्सनबारे थप जानकारी [AZD AI CLI आदेशहरू](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) सन्दर्भमा पाइन्छ।

## 📁 परियोजना संरचना

सामान्य azd परियोजनाको संरचना:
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

## 🔧 कन्फिगरेसन फाइलहरू

### azure.yaml
मुख्य परियोजना कन्फिगरेसन फाइल:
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
पूर्वनिर्धारित वातावरणको स्थानीय परियोजना छनोट (उदाहरणका लागि; azd द्वारा व्यवस्थापन गरिन्छ):
```json
{
  "defaultEnvironment": "dev"
}
```

## 🎪 अभ्याससहितका सामान्य कार्यप्रवाहहरू

> **💡 सिकाइ सुझाव:** आफ्नो AZD सीप क्रमशः विकास गर्न यी अभ्यासहरू यही क्रममा गर्नुहोस्।

### 🎯 अभ्यास १: आफ्नो पहिलो परियोजना सुरु गर्नुहोस्

**लक्ष्य:** AZD परियोजना सिर्जना गरेर यसको संरचना अन्वेषण गर्नुहोस्

**चरणहरू:**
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

**✅ सफलताको मापदण्ड:** तपाईंसँग azure.yaml, infra/र src/ डाइरेक्टरीहरू छन्

---

### 🎯 अभ्यास २: Azure मा परिनियोजन गर्नुहोस्

**लक्ष्य:** सुरुदेखि अन्त्यसम्मको परिनियोजन पूरा गर्नुहोस्

**चरणहरू:**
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

**अपेक्षित समय:** १०–१५ मिनेट  
**✅ सफलताको मापदण्ड:** अनुप्रयोगको URL ब्राउजरमा खुल्छ

---

### 🎯 अभ्यास ३: बहुविध वातावरणहरू

**लक्ष्य:** dev र staging मा परिनियोजन गर्नुहोस्

**चरणहरू:**
```bash
# Already have dev, create staging
azd env new staging
azd env set AZURE_LOCATION westus2
azd up

# Switch between them
azd env list
azd env select dev
```

**✅ सफलताको मापदण्ड:** Azure Portal मा दुईवटा छुट्टाछुट्टै स्रोत समूह

**सफाइ:** अभ्यास ३ ले बिल लाग्ने दोस्रो परिनियोजन सिर्जना गर्छ। काम सकिएपछि दुवै मेटाउनुहोस्:

```bash
azd down --environment dev
azd down --environment staging
```

---

### 🛡️ विनाशकारी सफाइ: `azd down --force --purge`

छानिएको वातावरणका Azure स्रोतहरू मेटाउन चाहनुहुँदा:

```bash
azd down --force --purge
```

**यसले गर्ने काम:**
- `--force`: पुष्टि माग्ने संवाद देखाउँदैन
- `--purge`: समर्थित सफ्ट-डिलिट गरिएका स्रोतहरू पनि स्थायी रूपमा मेटाउँछ (उदाहरणका लागि, Key Vault); पर्ज सुरक्षा अनुमति भएमा। यसले स्थानीय `.azure/` डाइरेक्टरी भने मेटाउँदैन।

**कहिले प्रयोग गर्ने:** खर्चयोग्य वातावरणको काम सकिएपछि। प्रमाणीकरण, कोटा वा कन्फिगरेसन त्रुटि आएमा विनाशकारी सफाइलाई पहिलो उपाय नमान्नुहोस्।

---

## 🎪 मूल कार्यप्रवाह सन्दर्भ

### नयाँ परियोजना सुरु गर्ने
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

## बुझ्नुहोस् `azd down --force --purge`
यो `azd down --force --purge` आदेश तपाईंको azd वातावरण र यससँग सम्बन्धित सबै स्रोत पूर्ण रूपमा हटाउने शक्तिशाली तरिका हो। प्रत्येक फ्ल्यागले गर्ने काम यसप्रकार छ:
```
--force
```
- पुष्टि माग्ने संवाद छोड्छ।
- म्यानुअल इनपुट सम्भव नहुने स्वचालन वा स्क्रिप्टिङका लागि उपयोगी।
- यसले अनुमति, पर्ज सुरक्षा वा मेटाउने क्रममा हुने असफलताहरूलाई छल्दैन।

```
--purge
```
थप पुष्टि नलिई समर्थित सफ्ट-डिलिट गरिएका Azure स्रोतहरू स्थायी रूपमा मेटाउँछ। पर्ज सुरक्षा र अनुमतिहरू अझै लागू हुन्छन्। यसले **मेटाउँदैन** स्थानीय वातावरणहरू वा `.azure/` फोल्डरलाई।


### दुवै किन प्रयोग गर्ने?
छानिएको वातावरणका Azure स्रोतहरू मेटाएर पुनःप्राप्त गर्न सकिने स्रोतहरू पर्ज गर्ने मनसाय हुँदा मात्र दुवै प्रयोग गर्नुहोस्। यो विनाशकारी सफाइ हो, सामान्य मर्मत वा स्थानीय अवस्थालाई रिसेट गर्ने उपाय होइन।

Azure portal मा स्रोतहरू म्यानुअल रूपमा मेटाएपछि वा टेम्प्लेट, वातावरण अथवा स्रोत समूहको नामकरण परम्परा बदल्दा यो विशेष उपयोगी हुन्छ।


### बहुविध वातावरण व्यवस्थापन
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

## 🔐 प्रमाणीकरण र प्रमाणपत्रहरू

परिनियोजन प्रमाणीकरणलाई (`azd auth login`) अनुप्रयोग SDK प्रमाणीकरणबाट छुट्याउनुहोस् (`DefaultAzureCredential`). यी अलग-अलग हुन्। azd ले पूर्वनिर्धारित रूपमा Azure CLI का प्रमाणपत्र प्रयोग गर्दैन।

### Azure CLI प्रमाणीकरण (`az login`)

चलाउनुहोस् `azd auth login` azd का लागि। निम्न Azure CLI आदेशहरू वैकल्पिक हुन् र `az` आदेशहरूलाई छुट्टै प्रमाणीकरण गर्छन्:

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
1. **अन्तरक्रियात्मक लगइन**: प्रमाणीकरणका लागि तपाईंको पूर्वनिर्धारित ब्राउजर खोल्छ
2. **डिभाइस कोड प्रवाह**: ब्राउजर पहुँच नभएका वातावरणका लागि
3. **सेवा प्रिन्सिपल**: स्वचालन र CI/CD परिदृश्यहरूका लागि
4. **व्यवस्थित पहिचान**: Azure मा होस्ट गरिएका अनुप्रयोगका लागि

### DefaultAzureCredential शृङ्खला

`DefaultAzureCredential` यो एउटा प्रमाणपत्र प्रकार हो जसले निश्चित क्रममा प्रमाणपत्रका विभिन्न स्रोतहरू स्वतः प्रयास गरेर प्रमाणीकरणलाई सरल बनाउँछ:

#### एप्लिकेसन SDK प्रमाणपत्र शृङ्खला

ठ्याक्कै प्रयोग हुने शृङ्खला Azure Identity SDK को भाषा, संस्करण, स्थापना गरिएका प्लगइन र विकल्पहरूमा निर्भर गर्छ। यो चित्र अवधारणात्मक हो, निश्चित azd प्रमाणीकरण क्रम होइन; हालका SDK मा Azure Developer CLI प्रमाणपत्र पनि समावेश हुन सक्छ।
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

#### १. वातावरणीय चलहरू
```bash
# Set environment variables for service principal
export AZURE_CLIENT_ID="<app-id>"
export AZURE_CLIENT_SECRET="<password>"
export AZURE_TENANT_ID="<tenant-id>"
```

#### २. वर्कलोड पहिचान (Kubernetes/GitHub Actions)
स्वतः निम्नमा प्रयोग हुन्छ:
- Azure Kubernetes Service (AKS) वर्कलोड पहिचानसहित
- OIDC फेडरेसनसहित GitHub Actions
- अन्य फेडरेटेड पहिचान परिदृश्यहरू

#### ३. व्यवस्थित पहिचान
यस्ता Azure स्रोतहरूका लागि:
- भर्चुअल मेसिनहरू
- App Service
- Azure Functions
- Container Instances

```bash
# Inspect a deployed Container App's configured identity (requires az login)
az containerapp show --name "<app-name>" --resource-group "<rg-name>" --query identity
```

#### ४. विकासकर्ता उपकरण एकीकरण
- **Visual Studio**: साइन इन गरिएको खाता स्वतः प्रयोग गर्छ
- **VS Code**: समर्थन SDK र त्यसले समर्थन गर्ने ब्रोकरमा निर्भर गर्छ/प्लगइन सेटअप
- **Azure CLI**: प्रयोग गर्छ `az login` प्रमाणपत्रहरू (स्थानीय विकासमा सबैभन्दा सामान्य)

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

### प्रमाणीकरणका उत्तम अभ्यासहरू

#### स्थानीय विकासका लागि
```bash
# 1. Log in to azd
azd auth login

# 2. Select the subscription for this initialized environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# 3. Check azd sign-in details (read the status message)
azd auth login --check-status
```

#### CI का लागि/CD पाइपलाइनहरू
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

#### उत्पादन वातावरणका लागि
- प्रयोग गर्नुहोस् **व्यवस्थित पहिचान** Azure स्रोतहरूमा चलाउँदा
- प्रयोग गर्नुहोस् **सेवा प्रिन्सिपल** स्वचालनका परिदृश्यहरूका लागि
- प्रमाणपत्रहरू कोड वा कन्फिगरेसन फाइलहरूमा नराख्नुहोस्
- प्रयोग गर्नुहोस् **Azure Key Vault** संवेदनशील कन्फिगरेसनका लागि

### प्रमाणीकरणका सामान्य समस्या र समाधानहरू

#### समस्या: "कुनै सदस्यता फेला परेन"
```bash
# Solution: Set default subscription
az account list --output table
az account set --subscription "<subscription-id>"
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"
```

#### समस्या: "अपर्याप्त अनुमति"
```bash
# Solution: Check and assign required roles
az role assignment list --assignee $(az account show --query user.name --output tsv)

# Common required roles:
# - Contributor (for resource management)
# - User Access Administrator (for role assignments)
```

#### समस्या: "टोकनको म्याद सकियो"
```bash
# Solution: Re-authenticate
az logout
az login
azd auth logout
azd auth login
```

### विभिन्न परिदृश्यहरूमा प्रमाणीकरण

#### स्थानीय विकास
```bash
# Personal development account
az login
azd auth login
```

#### टोली विकास
```bash
# Use specific tenant for organization
az login --tenant contoso.onmicrosoft.com
azd auth login --tenant-id "<tenant-id>"
```

#### बहु-टेन्यान्ट परिदृश्यहरू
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

### सुरक्षासम्बन्धी विचारहरू

1. **प्रमाणपत्र भण्डारण**: स्रोत कोडमा प्रमाणपत्रहरू कहिल्यै नराख्नुहोस्
2. **दायराको सीमा**: सेवा प्रिन्सिपलका लागि न्यूनतम विशेषाधिकारको सिद्धान्त अपनाउनुहोस्
3. **टोकन परिवर्तन**: सेवा प्रिन्सिपलका गोप्य मानहरू नियमित रूपमा परिवर्तन गर्नुहोस्
4. **अडिट ट्रेल**: प्रमाणीकरण र परिनियोजन गतिविधिहरू अनुगमन गर्नुहोस्
5. **नेटवर्क सुरक्षा**: सम्भव भएसम्म निजी एन्डपोइन्टहरू प्रयोग गर्नुहोस्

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

## आदेश खोज

### खोज
```bash
azd template list              # Browse templates
azd template list --help       # Template discovery options
azd init --help               # Initialization options
```

### परियोजना व्यवस्थापन
```bash
azd show                     # Project overview
azd env list                # Available environments and selected default
azd config show            # Configuration settings
```

### अनुगमन
```bash
azd monitor                  # Open Azure portal monitoring
azd monitor --logs           # View application logs
azd monitor --live           # View live metrics
azd pipeline config          # Set up CI/CD
```

## उत्तम अभ्यासहरू

### १. अर्थपूर्ण नामहरू प्रयोग गर्नुहोस्
```bash
# Good
azd env new production-east
azd init --template todo-nodejs-mongo .

# Avoid
azd env new env1
azd init --template template1 .
```

### २. टेम्प्लेटहरूको उपयोग गर्नुहोस्
- पहिल्यै भएका टेम्प्लेटबाट सुरु गर्नुहोस्
- आफ्नो आवश्यकताअनुसार अनुकूलित गर्नुहोस्
- आफ्नो संस्थाका लागि पुनःप्रयोग गर्न मिल्ने टेम्प्लेटहरू बनाउनुहोस्

### ३. वातावरण पृथकीकरण
- विकासका लागि छुट्टै वातावरण प्रयोग गर्नुहोस्/स्टेजिङ/उत्पादन
- स्थानीय मेसिनबाट सिधै उत्पादनमा कहिल्यै परिनियोजन नगर्नुहोस्
- CI/उत्पादन परिनियोजनका लागि CD पाइपलाइनहरू प्रयोग गर्नुहोस्

### ४. कन्फिगरेसन व्यवस्थापन
- गोप्य मानहरूका लागि व्यवस्थित पहिचान र Key Vault प्रयोग गर्नुहोस्; सामान्य `azd env set` मानहरू स्थानीय फाइलमा सादा पाठका रूपमा हुन्छन्
- कन्फिगरेसनलाई संस्करण नियन्त्रणमा राख्नुहोस्
- वातावरणअनुसारका सेटिङहरू दस्तावेजीकरण गर्नुहोस्

## सिकाइको क्रमिक प्रगति

### शुरुआती (हप्ता १–२)
1. azd स्थापना गरी प्रमाणीकरण गर्नुहोस्
2. सरल टेम्प्लेट परिनियोजन गर्नुहोस्
3. परियोजनाको संरचना बुझ्नुहोस्
4. आधारभूत आदेशहरू सिक्नुहोस् (up, down, deploy)

### मध्यम स्तर (हप्ता ३–४)
1. टेम्प्लेटहरू अनुकूलित गर्नुहोस्
2. धेरै वातावरण व्यवस्थापन गर्नुहोस्
3. पूर्वाधार कोड बुझ्नुहोस्
4. CI सेटअप गर्नुहोस्/CD पाइपलाइनहरू

### उन्नत (हप्ता ५+)
1. आफ्नै टेम्प्लेट बनाउनुहोस्
2. उन्नत पूर्वाधार ढाँचाहरू
3. बहु-क्षेत्रीय परिनियोजनहरू
4. इन्टरप्राइज-स्तरका कन्फिगरेसनहरू

## अर्का चरणहरू

**📖 अध्याय १ को सिकाइ जारी राख्नुहोस्:**
- [स्थापना र सेटअप](installation.md) - azd स्थापना गरी कन्फिगर गर्नुहोस्
- [तपाईंको पहिलो परियोजना](first-project.md) - प्रयोगात्मक ट्युटोरियल पूरा गर्नुहोस्
- [कन्फिगरेसन मार्गदर्शिका](../chapter-03-configuration/configuration.md) - उन्नत कन्फिगरेसन विकल्पहरू

**🎯 अर्को अध्यायका लागि तयार हुनुहुन्छ?**
- [अध्याय २: AI-प्रथम विकास](../chapter-02-ai-development/microsoft-foundry-integration.md) - AI अनुप्रयोगहरू बनाउन सुरु गर्नुहोस्

## थप स्रोतहरू

- [Azure Developer CLI को परिचय](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [टेम्प्लेट ग्यालरी](https://azure.github.io/awesome-azd/)
- [समुदायका नमुनाहरू](https://github.com/Azure-Samples)

---

## 🙋 बारम्बार सोधिने प्रश्नहरू

### सामान्य प्रश्नहरू

**प्रश्न: AZD र Azure CLI बीच के भिन्नता छ?**

उत्तर: Azure CLI (`az`) व्यक्तिगत Azure स्रोतहरू व्यवस्थापन गर्नका लागि हो। AZD (`azd`) सम्पूर्ण अनुप्रयोगहरू व्यवस्थापन गर्नका लागि हो:

```bash
# Azure CLI - Low-level resource management
az webapp create --name myapp --resource-group rg
az sql server create --name myserver --resource-group rg
# ...many more commands needed

# AZD - Application-level management
azd up  # Deploys entire app with all resources
```

**यसलाई यसरी बुझ्नुहोस्:**
- `az` = छुट्टाछुट्टै Lego इँटाहरूमा काम गर्नु
- `azd` = पूरा Lego सेटहरूसँग काम गर्नु

---

**प्रश्न: AZD प्रयोग गर्न Bicep वा Terraform जान्नुपर्छ?**

उत्तर: पर्दैन! टेम्प्लेटबाट सुरु गर्नुहोस्:
```bash
# Use existing template - no IaC knowledge needed
azd init --template todo-nodejs-mongo .
azd up
```

पूर्वाधार अनुकूलित गर्न पछि Bicep सिक्न सक्नुहुन्छ। टेम्प्लेटहरूले सिक्नका लागि काम गर्ने उदाहरणहरू दिन्छन्।

---

**प्रश्न: AZD टेम्प्लेट चलाउन कति खर्च लाग्छ?**

उत्तर: लागत क्षेत्र, SKU, अपटाइम, डेटाबेस मोड र मोडेलको प्रयोगअनुसार फरक हुन्छ। विकास वातावरण निष्क्रिय हुँदा पनि मासिक रूपमा उल्लेखनीय शुल्क लाग्न सक्छ; सबै ठाउँमा लागू हुने $५०–१५० को दायरा:

```bash
# Preview resource changes (not prices)
azd provision --preview

# Always cleanup when not using
azd down --force --purge  # Removes all resources
```

**उपयोगी सुझाव:** उपलब्ध भएमा निःशुल्क तहहरू प्रयोग गर्नुहोस्:
- App Service: F1 (निःशुल्क) तह
- Azure OpenAI: सबैका लागि प्रत्याभूत सामान्य मासिक निःशुल्क टोकन सुविधा छैन; हालको मोडेल र अफरको मूल्य जाँच गर्नुहोस्
- Cosmos DB: योग्य प्रोभिजन गरिएको थ्रुपुट खाताहरूले निःशुल्क तह रोज्न सक्छन्; सर्भरलेस टेम्प्लेटहरू स्वतः योग्य हुँदैनन्

---

**प्रश्न: विद्यमान Azure स्रोतहरूसँग AZD प्रयोग गर्न सक्छु?**

उत्तर: सक्छु, तर नयाँबाट सुरु गर्न सजिलो हुन्छ। AZD ले सम्पूर्ण जीवनचक्र व्यवस्थापन गर्दा सबैभन्दा राम्रो काम गर्छ। विद्यमान स्रोतहरूका लागि:

```bash
# Option 1: Import existing resources (advanced)
azd init
# Then modify infra/ to reference existing resources

# Option 2: Start fresh (recommended)
azd init --template "<verified-template-name>" .
azd up  # Creates new environment
```

---

**प्रश्न: टोलीका सदस्यहरूसँग परियोजना कसरी साझा गर्ने?**

उत्तर: AZD परियोजनालाई Git मा कमिट गर्नुहोस् (तर .azure फोल्डरलाई होइन):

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

सबैले उही टेम्प्लेटबाट समान पूर्वाधार पाउँछन्।

---

### समस्या निवारणसम्बन्धी प्रश्नहरू

**प्रश्न: "azd up" बीचमै असफल भयो। अब के गर्ने?**

उत्तर: त्रुटि जाँच्नुहोस्, समाधान गर्नुहोस्, त्यसपछि फेरि प्रयास गर्नुहोस्:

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

**सबैभन्दा सामान्य समस्या:** गलत Azure सदस्यता चयन गरिएको
```bash
az account list --output table
az account set --subscription "<correct-subscription>"
azd env set AZURE_SUBSCRIPTION_ID "<correct-subscription-id>"
```

---

**प्रश्न: फेरि प्रोभिजन नगरी कोडका परिवर्तनहरू मात्र कसरी परिनियोजन गर्ने?**

उत्तर: प्रयोग गर्नुहोस् `azd deploy` को सट्टा `azd up`:

```bash
azd up          # First time: provision + deploy (slow)

# Make code changes...

azd deploy      # Subsequent times: deploy only (fast)
```

गतिको तुलना:
- `azd up`: १०–१५ मिनेट (पूर्वाधार प्रोभिजन गर्छ)
- `azd deploy`: २–५ मिनेट (कोड मात्र)

---

**प्रश्न: पूर्वाधारका टेम्प्लेटहरू अनुकूलित गर्न सक्छु?**

उत्तर: सक्छु! भित्रका Bicep फाइलहरू सम्पादन गर्नुहोस् `infra/`:

```bash
# After azd init
cd infra/
code main.bicep  # Edit in VS Code

# Preview changes
azd provision --preview

# Apply changes
azd provision
```

**सुझाव:** सानोबाट सुरु गर्नुहोस् — पहिले SKU परिवर्तन गर्नुहोस्:
```bicep
// infra/main.bicep
sku: {
  name: 'B1'  // Change to 'P1V2' for production
}
```

---

**प्रश्न: AZD ले सिर्जना गरेका सबै कुरा कसरी मेटाउने?**

उत्तर: एउटा आदेशले सबै स्रोतहरू हटाउँछ:

```bash
azd down --force --purge

# This deletes:
# - Azure resources/resource groups discovered for the selected environment
# - Supported soft-deleted resources, if purge protection allows
# Local .azure files remain; shared/external resources may remain too.
```

**यो सधैँ चलाउनुहोस् जब:**
- टेम्प्लेट परीक्षण सकियो
- अर्को परियोजनामा जाँदै हुनुहुन्छ
- नयाँबाट सुरु गर्न चाहनुहुन्छ

**लागत जाँच:** Azure मा मेटाउने कार्य पुष्टि गर्नुहोस् र बाँकी रहेका/साझा स्रोतहरू जाँच्नुहोस्। पहिले नै लागेको शुल्क भने लागू रहन्छ।

---

**प्रश्न: Azure Portal मा गल्तीले स्रोतहरू मेटाएमा के हुन्छ?**

उत्तर: AZD को स्थिति र स्रोतहरूबीच तालमेल बिग्रन सक्छ। सबै सफा गरेर फेरि सुरु गर्ने तरिका:

```bash
# 1. Delete remaining resources only if that is your intent
azd down --force --purge

# 2. Start fresh
azd up

# Alternative: Let AZD detect and fix
azd provision  # Will create missing resources
```

---

### उन्नत प्रश्नहरू

**प्रश्न: CI/CD पाइपलाइनहरूमा AZD प्रयोग गर्न सक्छु?**

उत्तर: सक्छु! GitHub Actions को उदाहरण:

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

**प्रश्न: गोप्य र संवेदनशील डाटा कसरी व्यवस्थापन गर्ने?**

उत्तर: Key Vault स्पष्ट रूपमा प्रयोग गर्नुहोस्। `azd env set` ले सामान्य मानहरू स्थानीय वातावरण फाइलमा लेख्छ; यसले स्वतः भल्ट सिर्जना गर्दैन, भूमिका तोक्दैन वा तपाईंको अनुप्रयोगमा गोप्य मानहरू उपलब्ध गराउँदैन।

```bash
# Interactive: create/select a Key Vault secret and save its reference
azd env set-secret DATABASE_PASSWORD
```

तपाईंलाई उपयुक्त भल्ट अनुमति चाहिन्छ। तपाईंको पूर्वाधारले/अनुप्रयोगले अझै पनि उपभोक्तासँग गोप्य मान जोड्नुपर्छ र रनटाइम पहिचानलाई पहुँच दिनुपर्छ। समाधान गरिएका गोप्य मानहरू लगमा नदेखाउनुहोस्।

**कहिल्यै कमिट नगर्नुहोस्:**
- `.azure/` फोल्डर (मा वातावरणीय डाटा हुन्छ)
- `.env` फाइलहरू (स्थानीय गोप्य मानहरू)
- जडान स्ट्रिङहरू

---

**प्रश्न: धेरै क्षेत्रमा परिनियोजन गर्न सक्छु?**

उत्तर: सक्छु, प्रत्येक क्षेत्रका लागि वातावरण बनाउनुहोस्:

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

वास्तविक बहु-क्षेत्रीय अनुप्रयोगका लागि धेरै क्षेत्रमा एकैसाथ परिनियोजन गर्न Bicep टेम्प्लेटहरू अनुकूलित गर्नुहोस्।

---

**प्रश्न: समस्या आएमा कहाँबाट सहयोग पाउन सक्छु?**

1. **AZD दस्तावेज:** https://learn.microsoft.com/azure/developer/azure-developer-cli/
2. **GitHub Issues:** https://github.com/Azure/azure-dev/issues
3. **Discord:** [Azure Discord](https://discord.gg/microsoft-azure) - #azure-developer-cli च्यानल
4. **Stack Overflow:** ट्याग `azure-developer-cli`
5. **यो पाठ्यक्रम:** [समस्या निवारण मार्गदर्शिका](../chapter-07-troubleshooting/common-issues.md)

**उपयोगी सुझाव:** सोध्नुअघि चलाउनुहोस्:
```bash
azd show       # Shows current state
azd version    # Shows your version
```
छिटो सहयोग पाउन आफ्नो प्रश्नमा यो जानकारी समावेश गर्नुहोस्।

---

## 🎓 अब के गर्ने?

अब तपाईंले AZD का आधारभूत कुरा बुझ्नुभएको छ। आफ्नो बाटो छान्नुहोस्:

### 🎯 शुरुआतीहरूका लागि:
1. **अर्को:** [स्थापना र सेटअप](installation.md) - आफ्नो मेसिनमा AZD स्थापना गर्नुहोस्
2. **त्यसपछि:** [तपाईंको पहिलो परियोजना](first-project.md) - आफ्नो पहिलो एप परिनियोजन गर्नुहोस्
3. **अभ्यास:** यस पाठका सबै ३ अभ्यास पूरा गर्नुहोस्

### 🚀 AI विकासकर्ताहरूका लागि:
1. **सीधै जानुहोस्:** [अध्याय २: AI-प्रथम विकास](../chapter-02-ai-development/microsoft-foundry-integration.md)
2. **परिनियोजन गर्नुहोस्:** खाली परियोजना डाइरेक्टरीमा सुरु गर्नुहोस् `azd init --template get-started-with-ai-chat .`
3. **सिक्नुहोस्:** परिनियोजन गर्दै निर्माण गर्नुहोस्

### 🏗️ अनुभवी विकासकर्ताहरूका लागि:
1. **पुनरावलोकन गर्नुहोस्:** [कन्फिगरेसन मार्गदर्शिका](../chapter-03-configuration/configuration.md) - उन्नत सेटिङहरू
2. **अन्वेषण गर्नुहोस्:** [कोडका रूपमा पूर्वाधार](../chapter-04-infrastructure/provisioning.md) - Bicep को विस्तृत अध्ययन
3. **निर्माण गर्नुहोस्:** आफ्नो स्ट्याकका लागि अनुकूलित टेम्प्लेटहरू बनाउनुहोस्

---

**अध्याय नेभिगेसन:**
- **📚 पाठ्यक्रमको गृहपृष्ठ**: [शुरुआतीहरूका लागि AZD](../../README.md)
- **📖 हालको अध्याय**: अध्याय १ - आधार र छिटो सुरुआत  
- **⬅️ अघिल्लो**: [पाठ्यक्रमको अवलोकन](../../README.md#-chapter-1-foundation--quick-start)
- **➡️ अर्को**: [स्थापना र सेटअप](installation.md)
- **🚀 अर्को अध्याय**: [अध्याय २: AI-प्रथम विकास](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->