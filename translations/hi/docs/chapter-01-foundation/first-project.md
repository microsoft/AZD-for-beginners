# आपका पहला प्रोजेक्ट - व्यावहारिक ट्यूटोरियल

**अध्याय नेविगेशन:**
- **📚 कोर्स होम**: [शुरुआती लोगों के लिए AZD](../../README.md)
- **📖 वर्तमान अध्याय**: अध्याय 1 - आधार और त्वरित शुरुआत
- **⬅️ पिछला**: [इंस्टॉलेशन और सेटअप](installation.md)
- **➡️ अगला**: [अपना ऐप लाएँ](bring-your-own-app.md)
- **🚀 अगला अध्याय**: [अध्याय 2: AI-प्रथम विकास](../chapter-02-ai-development/microsoft-foundry-integration.md)

## परिचय

अपने पहले Azure Developer CLI प्रोजेक्ट में आपका स्वागत है! आप React फ्रंटएंड, Node.js API और Azure Cosmos DB के साथ एक todo एप्लिकेशन डिप्लॉय करेंगे। टेम्पलेट का ऐतिहासिक नाम `todo-nodejs-mongo`बरकरार है; इसके वर्तमान इन्फ्रास्ट्रक्चर में NoSQL के लिए Cosmos DB का इस्तेमाल होता है, इसलिए डाउनलोड की गई README और `infra/` देखें; नाम के आधार पर डेटाबेस API का अनुमान न लगाएँ।

> समीक्षा की गई: `azd 1.37.2` और सार्वजनिक टेम्पलेट, नवंबर 2026 में। नीचे दिए गए उदाहरण Bash का उपयोग करते हैं; JSON डेटा निकालने के लिए `jq`भी आवश्यक है। Azure डिप्लॉयमेंट पर शुल्क लगता है और इस समीक्षा के दौरान उन्हें चलाया नहीं गया।

> **संग्रहीत टेम्पलेट संबंधी सूचना (2026-12-10):** बाहरी `todo-*` रिपॉज़िटरी
> इस ऐतिहासिक गाइड में उपयोग की गई अब संग्रहीत कर दी गई हैं। उनकी निर्भरता की/रनटाइम
> संगतता की पुष्टि इस कोर्स के मौजूदा नमूना परीक्षणों द्वारा नहीं की गई है। पहली बार डिप्लॉय करने के लिए,
> रखरखाव वाले विकल्प का अनुसरण करें:
> [स्थानीय Flask API गाइड](../../examples/container-app/simple-flask-api/README.md).
> नीचे दिए गए पुराने टेम्पलेट कमांड को मौजूदा अनुशंसित तरीका न मानें।

## सीखने के लक्ष्य

इस ट्यूटोरियल को पूरा करने के बाद, आप:
- टेम्पलेट का उपयोग करके azd प्रोजेक्ट शुरू करने की कार्यप्रणाली में दक्ष होंगे
- Azure Developer CLI प्रोजेक्ट संरचना और कॉन्फ़िगरेशन फ़ाइलों को समझेंगे
- इन्फ्रास्ट्रक्चर उपलब्ध कराने सहित, Azure पर पूरा एप्लिकेशन डिप्लॉय करेंगे
- एप्लिकेशन अपडेट करने और दोबारा डिप्लॉय करने की रणनीतियाँ लागू करेंगे
- विकास और स्टेजिंग के लिए कई एनवायरनमेंट प्रबंधित करेंगे
- रिसोर्स की सफ़ाई और लागत प्रबंधन के तरीके अपनाएँगे

## सीखने के परिणाम

पूरा करने के बाद, आप ये काम कर सकेंगे:
- टेम्पलेट से स्वतंत्र रूप से azd प्रोजेक्ट शुरू और कॉन्फ़िगर करना
- azd प्रोजेक्ट संरचनाओं में प्रभावी ढंग से नेविगेट करना और उनमें बदलाव करना
- एक ही कमांड से Azure पर फुल-स्टैक एप्लिकेशन डिप्लॉय करना
- डिप्लॉयमेंट की आम समस्याओं और प्रमाणीकरण संबंधी दिक्कतों का निवारण करना
- डिप्लॉयमेंट के विभिन्न चरणों के लिए कई Azure एनवायरनमेंट प्रबंधित करना
- एप्लिकेशन अपडेट के लिए सतत डिप्लॉयमेंट वर्कफ़्लो लागू करना

## शुरुआत करें

### पूर्वापेक्षाओं की जाँच-सूची
- ✅ Azure Developer CLI इंस्टॉल है ([इंस्टॉलेशन गाइड](installation.md))
- ✅ AZD प्रमाणीकरण पूरा है `azd auth login`
- ✅ आपके सिस्टम पर Git इंस्टॉल है
- ✅ Node.js 22 LTS (या डाउनलोड किए गए टेम्पलेट के लिए आवश्यक कोई समर्थित संस्करण)
- ✅ Visual Studio Code (अनुशंसित)

आगे बढ़ने से पहले, रिपॉज़िटरी के रूट से सेटअप वैलिडेटर चलाएँ:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### अपना सेटअप सत्यापित करें
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### वैकल्पिक Azure CLI प्रमाणीकरण सत्यापित करें

```bash
az account show
```

### Node.js का संस्करण जाँचें
```bash
node --version
```

## चरण 1: टेम्पलेट चुनें और शुरू करें

आइए, एक लोकप्रिय todo एप्लिकेशन टेम्पलेट से शुरुआत करें, जिसमें React फ्रंटएंड और Node.js API बैकएंड शामिल हैं।

```bash
# Browse available templates
azd template list

# Initialize the todo app template
mkdir my-first-azd-app
cd my-first-azd-app
azd init --template todo-nodejs-mongo .

# Follow the prompts:
# - Enter an environment name: "dev"
# - Choose a subscription (if you have multiple)
# - Choose a region: "East US 2" (or your preferred region)
```

### अभी क्या हुआ?
- टेम्पलेट का कोड आपकी स्थानीय डायरेक्टरी में डाउनलोड किया
- सेवा परिभाषाओं वाली `azure.yaml` फ़ाइल बनाई
- इन्फ्रास्ट्रक्चर कोड इस डायरेक्टरी में सेट अप किया: `infra/` डायरेक्टरी
- एनवायरनमेंट कॉन्फ़िगरेशन बनाया

## चरण 2: प्रोजेक्ट संरचना देखें

आइए देखें कि azd ने हमारे लिए क्या बनाया है:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

आपको ये दिखाई देना चाहिए:
```
my-first-azd-app/
├── .azure/
│   ├── config.json              # Selected local environment
│   └── dev/                     # Environment-specific files
├── .devcontainer/               # Development container config
├── .github/workflows/           # GitHub Actions CI/CD
├── .vscode/                     # VS Code settings
├── infra/                       # Infrastructure as code (Bicep)
│   ├── main.bicep              # Main infrastructure template
│   ├── main.parameters.json     # Parameters for deployment
│   └── app/                    # Application infrastructure modules
├── src/
│   ├── api/                    # Node.js backend API
│   │   ├── src/               # API source code
│   │   └── package.json       # Node.js dependencies
│   └── web/                   # React frontend
│       ├── src/               # React source code
│       └── package.json       # React dependencies
├── azure.yaml                  # azd project configuration
└── README.md                   # Project documentation
```

### समझने योग्य मुख्य फ़ाइलें

**azure.yaml** - आपके azd प्रोजेक्ट का मुख्य आधार:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - इन्फ्रास्ट्रक्चर की परिभाषा:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## चरण 3: अपने प्रोजेक्ट को अनुकूलित करें (वैकल्पिक)

डिप्लॉय करने से पहले, आप एप्लिकेशन को अनुकूलित कर सकते हैं:

### फ्रंटएंड में बदलाव करें
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

एक आसान बदलाव करें:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### एनवायरनमेंट वेरिएबल कॉन्फ़िगर करें
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

ये दो कस्टम मान केवल स्थानीय रूप से संग्रहित होते हैं। मूल टेम्पलेट इनका उपयोग नहीं करता `WEBSITE_TITLE` या `API_VERSION`का, इसलिए इनसे ऐप में कोई बदलाव नहीं होता। ऊपर किया गया स्पष्ट सोर्स एडिट दिखाए जाने वाले शीर्षक को बदलता है।

## चरण 4: Azure पर डिप्लॉय करें

अब रोमांचक हिस्सा—सब कुछ Azure पर डिप्लॉय करें!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### डिप्लॉयमेंट के दौरान क्या होता है?

वर्कफ़्लो इन्फ्रास्ट्रक्चर उपलब्ध कराता है और पैकेज करता है/कोड डिप्लॉय करता है। सटीक क्रम को यहाँ `workflows.up` में `azure.yaml`अनुकूलित किया जा सकता है; यह टेम्पलेट पहले provision और फिर deploy निर्दिष्ट करता है। हर टेम्पलेट में चरणों का एक ही सार्वभौमिक क्रम मानकर न चलें।

### अपेक्षित आउटपुट
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## चरण 5: अपने एप्लिकेशन का परीक्षण करें

### अपने एप्लिकेशन तक पहुँचें
डिप्लॉयमेंट आउटपुट में दिए गए URL पर क्लिक करें, या इसे कभी भी प्राप्त करें:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Todo ऐप का परीक्षण करें
1. **एक todo आइटम जोड़ें** - "Add Todo" पर क्लिक करें और कोई कार्य दर्ज करें
2. **पूरा चिह्नित करें** - पूरे किए गए आइटम पर निशान लगाएँ
3. **आइटम हटाएँ** - अब ज़रूरी न रहने वाले todo हटाएँ

### अपने एप्लिकेशन की निगरानी करें
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ अपना डिप्लॉयमेंट सत्यापित करें

आगे बढ़ने से पहले, यह छोटी जाँच-सूची पूरी करके पुष्टि करें कि सब कुछ वास्तव में काम करता है—यह न मानें कि "डिप्लॉय सफल हुआ" का अर्थ है "ऐप काम करता है":

```bash
# 1. Confirm the endpoint exists and is reachable
azd show

# 2. Smoke-test the endpoint (expects HTTP 200)
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
curl --fail --show-error --location "$WEB_URL"

# 3. Test the API's actual list route (the template has no /health route)
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail --show-error "$API_URL/lists"
```

**डिप्लॉयमेंट तब सत्यापित माना जाएगा जब:**
- ✅ `azd show` पहुँच योग्य एंडपॉइंट URL सूचीबद्ध करे
- ✅ URL ब्राउज़र में बिना त्रुटि के खुलता हो
- ✅ मुख्य सुविधाएँ काम करती हों (जोड़ना/पूरा करना/todo हटाना)
- ✅ `azd monitor --logs` दिखाए कि अनुरोध बिना किसी अप्रत्याशित त्रुटि के पहुँच रहे हैं

यदि कोई जाँच विफल हो, तो यहाँ जाएँ: [अध्याय 7: समस्या निवारण](../chapter-07-troubleshooting/README.md).

## चरण 6: बदलाव करें और दोबारा डिप्लॉय करें

आइए बदलाव करके देखें कि अपडेट करना कितना आसान है:

### API में बदलाव करें
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

एक कस्टम रिस्पॉन्स हेडर जोड़ें:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### केवल कोड के बदलाव डिप्लॉय करें
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## चरण 7: कई एनवायरनमेंट प्रबंधित करें

प्रोडक्शन से पहले बदलावों का परीक्षण करने के लिए स्टेजिंग एनवायरनमेंट बनाएँ:

```bash
# Create a new staging environment
azd env new staging

# Deploy to staging
azd up

# Switch back to dev environment
azd env select dev

# List all environments
azd env list
```

### एनवायरनमेंट की तुलना
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## चरण 8: रिसोर्स साफ़ करें

प्रयोग पूरा होने पर, लगातार लगने वाले शुल्क से बचने के लिए रिसोर्स साफ़ करें:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## पारंपरिक ऐप बनाम AI-संचालित ऐप: एक ही वर्कफ़्लो

आपने अभी एक पारंपरिक वेब एप्लिकेशन डिप्लॉय किया। लेकिन अगर आप इसके बजाय AI-संचालित ऐप—जैसे Microsoft Foundry Models पर आधारित चैट एप्लिकेशन—डिप्लॉय करना चाहें तो?

अच्छी बात यह है: **वर्कफ़्लो एक जैसा है.**

| चरण | पारंपरिक Todo ऐप | AI चैट ऐप |
|------|-----------------|-------------|
| शुरू करें (खाली डायरेक्टरी) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| प्रमाणीकरण करें | `azd auth login` | `azd auth login` |
| डिप्लॉय करें | `azd up` | `azd up` |
| निगरानी करें | `azd monitor` | `azd monitor` |
| साफ़ करें | `azd down --force --purge` | `azd down --force --purge` |

लाइफ़साइकल कमांड एक जैसे हैं, लेकिन पूर्वापेक्षाएँ अलग-अलग होती हैं। AI टेम्पलेट के लिए मॉडल तक पहुँच, क्षेत्रीय कोटा, डेटा अंतर्ग्रहण और अतिरिक्त कॉन्फ़िगरेशन की आवश्यकता हो सकती है। डिप्लॉय करने से पहले उसकी README पढ़ें; `azd up` गुम अनुमतियाँ या कोटा उपलब्ध नहीं करा सकता।

यह azd का मूल सिद्धांत है: **एक वर्कफ़्लो, किसी भी प्रकार का वर्कलोड.** इस ट्यूटोरियल में आपने जिन कौशलों का अभ्यास किया—शुरू करना, डिप्लॉय करना, निगरानी करना, दोबारा डिप्लॉय करना और साफ़ करना—वे AI एप्लिकेशन और एजेंट पर भी समान रूप से लागू होते हैं।

---

## आपने क्या सीखा

बधाई हो! आपने सफलतापूर्वक:
- ✅ टेम्पलेट से azd प्रोजेक्ट शुरू किया
- ✅ प्रोजेक्ट संरचना और मुख्य फ़ाइलें देखीं
- ✅ Azure पर फुल-स्टैक एप्लिकेशन डिप्लॉय किया
- ✅ कोड में बदलाव करके दोबारा डिप्लॉय किया
- ✅ कई एनवायरनमेंट प्रबंधित किए
- ✅ रिसोर्स साफ़ किए

## 🎯 कौशल सत्यापन अभ्यास

### अभ्यास 1: कोई दूसरा टेम्पलेट डिप्लॉय करें (15 मिनट)
**लक्ष्य**: azd init और डिप्लॉयमेंट वर्कफ़्लो में दक्षता प्रदर्शित करें

```bash
# Try Python + MongoDB stack
mkdir todo-python && cd todo-python
azd init --template todo-python-mongo .
azd up

# Verify deployment
azd show
curl --fail "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Clean up
azd down --force --purge
```

**सफलता के मानदंड:**
- [ ] एप्लिकेशन बिना त्रुटियों के डिप्लॉय हो
- [ ] ब्राउज़र में एप्लिकेशन URL तक पहुँच सकें
- [ ] एप्लिकेशन सही ढंग से काम करे (जोड़ना/todo हटाना)
- [ ] सभी रिसोर्स सफलतापूर्वक साफ़ किए गए हों

### अभ्यास 2: कॉन्फ़िगरेशन को अनुकूलित करें (20 मिनट)
**लक्ष्य**: स्थानीय एनवायरनमेंट मानों को संग्रहित करने का अभ्यास करें, लेकिन उन्हें रनटाइम कॉन्फ़िगरेशन न समझें

```bash
# Return to your original my-first-azd-app directory first

# Create custom environment
azd env new custom-config

# Set custom variables
azd env set APP_TITLE "My Custom Todo App"
azd env set API_VERSION "2.0.0"
azd env set ENABLE_DEBUG "true"

# Verify variables
azd env get-values | grep APP_TITLE

# Check one value exactly; expected: My Custom Todo App
azd env get-value APP_TITLE
```

**सफलता के मानदंड:**
- [ ] कस्टम एनवायरनमेंट सफलतापूर्वक बनाया गया हो
- [ ] एनवायरनमेंट वेरिएबल सेट किए जा सकें और पुनः प्राप्त किए जा सकें
- [ ] `azd env get-value APP_TITLE` प्रिंट करे `My Custom Todo App`
- [ ] समझा सकें कि ये मान मूल ऐप को क्यों नहीं बदलते, जब तक कि कोड/या इन्फ्रास्ट्रक्चर उनका उपयोग न करे

### अभ्यास 3: बहु-एनवायरनमेंट वर्कफ़्लो (25 मिनट)
**लक्ष्य**: एनवायरनमेंट प्रबंधन और डिप्लॉयमेंट रणनीतियों में दक्षता हासिल करें

```bash
# Create dev environment
azd env new dev-$(whoami)
azd env set ENVIRONMENT_TYPE dev
azd env set LOG_LEVEL debug
azd up

# Note dev URL
DEV_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Dev: $DEV_URL"

# Create staging environment
azd env new staging-$(whoami)
azd env set ENVIRONMENT_TYPE staging
azd env set LOG_LEVEL info
azd up

# Note staging URL
STAGING_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Staging: $STAGING_URL"

# Compare environments
azd env list

# Test both environments
curl --fail "$DEV_URL"
curl --fail "$STAGING_URL"

# Clean up both
azd env select dev-$(whoami) && azd down --force --purge
azd env select staging-$(whoami) && azd down --force --purge
```

**सफलता के मानदंड:**
- [ ] अलग-अलग कॉन्फ़िगरेशन वाले दो एनवायरनमेंट बनाए गए हों
- [ ] दोनों एनवायरनमेंट सफलतापूर्वक डिप्लॉय किए गए हों
- [ ] एनवायरनमेंट के बीच स्विच कर सकें `azd env select`
- [ ] एनवायरनमेंट वेरिएबल दोनों एनवायरनमेंट में अलग-अलग हों
- [ ] दोनों एनवायरनमेंट सफलतापूर्वक साफ़ किए गए हों

## 📊 आपकी प्रगति

**लगाया गया समय**: ~60-90 मिनट  
**अर्जित कौशल**:
- ✅ टेम्पलेट-आधारित प्रोजेक्ट आरंभीकरण
- ✅ Azure रिसोर्स उपलब्ध कराना
- ✅ एप्लिकेशन डिप्लॉयमेंट वर्कफ़्लो
- ✅ एनवायरनमेंट प्रबंधन
- ✅ कॉन्फ़िगरेशन प्रबंधन
- ✅ रिसोर्स की सफ़ाई और लागत प्रबंधन

**अगला स्तर**: अब आप तैयार हैं [कॉन्फ़िगरेशन गाइड](../chapter-03-configuration/configuration.md) उन्नत कॉन्फ़िगरेशन पैटर्न सीखने के लिए!

## आम समस्याओं का निवारण

### प्रमाणीकरण त्रुटियाँ
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### डिप्लॉयमेंट विफलताएँ
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### रिसोर्स नाम के टकराव
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### पोर्ट/नेटवर्क समस्याएँ
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## अगले चरण

अब जब आपने अपना पहला प्रोजेक्ट पूरा कर लिया है, तो इन उन्नत विषयों को जानें:

### इन्फ्रास्ट्रक्चर को अनुकूलित करें
- [कोड के रूप में इन्फ्रास्ट्रक्चर](../chapter-04-infrastructure/provisioning.md)
- [डेटाबेस इन्फ्रास्ट्रक्चर जोड़ें](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### CI सेट अप करें/CD
- [डिप्लॉयमेंट गाइड](../chapter-04-infrastructure/deployment-guide.md) - संपूर्ण CI/CD वर्कफ़्लो
- [Azure Developer CLI दस्तावेज़ीकरण](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - पाइपलाइन कॉन्फ़िगरेशन

### 3. प्रोडक्शन के सर्वोत्तम तरीके
- [डिप्लॉयमेंट गाइड](../chapter-04-infrastructure/deployment-guide.md) - सुरक्षा, प्रदर्शन और निगरानी

### 4. और टेम्पलेट देखें
```bash
# Browse templates by category
azd template list --filter web
azd template list --filter api
azd template list --filter database

# Try different technology stacks
# Choose ONE in a new empty directory, not all three in the same project
azd init --template todo-python-mongo .
# azd init --template todo-csharp-sql .
# azd init --template todo-java-mongo .
```

## अतिरिक्त संसाधन

### सीखने की सामग्री
- [Azure Developer CLI दस्तावेज़ीकरण](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure आर्किटेक्चर सेंटर](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### समुदाय और सहायता
- [Azure Developer CLI GitHub](https://github.com/Azure/azure-dev)
- [Azure Developer समुदाय](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### टेम्पलेट और उदाहरण
- [आधिकारिक टेम्पलेट गैलरी](https://azure.github.io/awesome-azd/)
- [समुदाय द्वारा टेम्पलेट योगदान](https://github.com/Azure/awesome-azd)
- [Todo टेम्पलेट स्रोत](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**अपना पहला azd प्रोजेक्ट पूरा करने पर बधाई!** अब आप पूरे आत्मविश्वास के साथ Azure पर शानदार एप्लिकेशन बनाने और डिप्लॉय करने के लिए तैयार हैं।

---

**अध्याय नेविगेशन:**
- **📚 कोर्स होम**: [शुरुआती लोगों के लिए AZD](../../README.md)
- **📖 वर्तमान अध्याय**: अध्याय 1 - आधार और त्वरित शुरुआत
- **⬅️ पिछला**: [इंस्टॉलेशन और सेटअप](installation.md)
- **➡️ अगला**: [अपना ऐप लाएँ](bring-your-own-app.md)
- **🚀 अगला अध्याय**: [अध्याय 2: AI-प्रथम विकास](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->