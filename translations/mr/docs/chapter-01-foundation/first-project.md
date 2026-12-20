# तुमचा पहिला प्रकल्प - प्रात्यक्षिक मार्गदर्शक

**अध्याय नेव्हिगेशन:**
- **📚 अभ्यासक्रमाचे मुख्यपृष्ठ**: [नवशिक्यांसाठी AZD](../../README.md)
- **📖 सध्याचा अध्याय**: अध्याय 1 - पाया आणि झटपट सुरुवात
- **⬅️ मागील**: [इंस्टॉलेशन आणि सेटअप](installation.md)
- **➡️ पुढील**: [तुमचे स्वतःचे अॅप आणा](bring-your-own-app.md)
- **🚀 पुढील अध्याय**: [अध्याय 2: AI-प्रथम विकास](../chapter-02-ai-development/microsoft-foundry-integration.md)

## परिचय

तुमच्या पहिल्या Azure Developer CLI प्रकल्पात स्वागत आहे! तुम्ही React फ्रंटएंड, Node.js API आणि Azure Cosmos DB असलेले टूडू अॅप्लिकेशन तैनात कराल. या टेम्पलेटचे ऐतिहासिक नाव `todo-nodejs-mongo`असेच आहे; त्याच्या सध्याच्या इन्फ्रास्ट्रक्चरमध्ये NoSQL साठी Cosmos DB वापरले आहे, त्यामुळे डाउनलोड केलेली README तपासा आणि `infra/` नावावरून डेटाबेस API चा अंदाज बांधू नका.

> पुनरावलोकन केले आहे `azd 1.37.2` आणि नोव्हेंबर 2026 मधील सार्वजनिक टेम्पलेट. खालील उदाहरणांमध्ये Bash वापरले आहे; JSON मधून डेटा काढण्यासाठी देखील `jq`आवश्यक आहे. Azure तैनातीसाठी शुल्क लागू शकते; या पुनरावलोकनादरम्यान तैनाती केल्या नव्हत्या.

> **संग्रहित टेम्पलेटबद्दल सूचना (2026-12-10):** बाह्य `todo-*` भांडार
> या ऐतिहासिक मार्गदर्शिकेत वापरलेली आता संग्रहित आहेत. त्यांच्या अवलंबित्वांची/रनटाइम
> सुसंगतता या अभ्यासक्रमाच्या सध्याच्या नमुना चाचण्यांद्वारे सत्यापित केलेली नाही. प्रथम तैनातीसाठी देखभाल सुरू असलेला मार्ग वापरण्यासाठी,
> हे अनुसरा:
> [स्थानिक Flask API मार्गदर्शक](../../examples/container-app/simple-flask-api/README.md).
> खालील जुन्या टेम्पलेट आदेशांना सध्या शिफारस केलेला मार्ग समजू नका.

## अभ्यासाची उद्दिष्टे

हे मार्गदर्शक पूर्ण केल्यानंतर, तुम्ही पुढील गोष्टी करू शकाल:
- टेम्पलेट्स वापरून azd प्रकल्प आरंभ करण्याची कार्यपद्धती आत्मसात करणे
- Azure Developer CLI प्रकल्पाची रचना आणि कॉन्फिगरेशन फाइल्स समजून घेणे
- इन्फ्रास्ट्रक्चरची तरतूद करून संपूर्ण अॅप्लिकेशन Azure वर तैनात करणे
- अॅप्लिकेशन अद्यतने आणि पुनर्तैनाती धोरणे अमलात आणणे
- विकास आणि स्टेजिंगसाठी अनेक वातावरणे व्यवस्थापित करणे
- संसाधने साफ करणे आणि खर्च व्यवस्थापनाच्या पद्धती लागू करणे

## अभ्यासाचे निष्पन्न

पूर्ण केल्यानंतर, तुम्ही पुढील गोष्टी करू शकाल:
- टेम्पलेट्समधून स्वतंत्रपणे azd प्रकल्प आरंभ करणे आणि कॉन्फिगर करणे
- azd प्रकल्प संरचनांमध्ये प्रभावीपणे नेव्हिगेट करणे आणि बदल करणे
- एकाच आदेशाने फुल-स्टॅक अॅप्लिकेशन्स Azure वर तैनात करणे
- सामान्य तैनाती समस्या आणि प्रमाणीकरणातील अडचणींचे निवारण करणे
- तैनातीच्या विविध टप्प्यांसाठी अनेक Azure वातावरणे व्यवस्थापित करणे
- अॅप्लिकेशन अद्यतनांसाठी सतत तैनाती कार्यप्रवाह लागू करणे

## सुरुवात करा

### पूर्वतयारी तपासणीसूची
- ✅ Azure Developer CLI इंस्टॉल केलेले आहे ([इंस्टॉलेशन मार्गदर्शक](installation.md))
- ✅ AZD प्रमाणीकरण पूर्ण केले आहे `azd auth login`
- ✅ तुमच्या सिस्टमवर Git इंस्टॉल केलेले आहे
- ✅ Node.js 22 LTS (किंवा डाउनलोड केलेल्या टेम्पलेटसाठी आवश्यक असलेली समर्थित आवृत्ती)
- ✅ Visual Studio Code (शिफारस केलेले)

पुढे जाण्यापूर्वी, रिपॉझिटरीच्या मूळ निर्देशिकेतून सेटअप व्हॅलिडेटर चालवा:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### तुमचा सेटअप पडताळा
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### पर्यायी Azure CLI प्रमाणीकरण पडताळा

```bash
az account show
```

### Node.js आवृत्ती तपासा
```bash
node --version
```

## पायरी 1: टेम्पलेट निवडा आणि आरंभ करा

React फ्रंटएंड आणि Node.js API बॅकएंड असलेल्या लोकप्रिय टूडू अॅप्लिकेशन टेम्पलेटने सुरुवात करूया.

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

### आत्ताच काय झाले?
- टेम्पलेटचा कोड तुमच्या स्थानिक निर्देशिकेत डाउनलोड केला
- सेवा परिभाषा असलेली `azure.yaml` फाइल तयार केली
- मध्ये इन्फ्रास्ट्रक्चर कोड सेट केला `infra/` निर्देशिका
- वातावरण कॉन्फिगरेशन तयार केले

## पायरी 2: प्रकल्पाची रचना पाहा

azd ने आपल्यासाठी काय तयार केले ते पाहूया:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

तुम्हाला पुढील गोष्टी दिसतील:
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

### समजून घेण्यासाठी महत्त्वाच्या फाइल्स

**azure.yaml** - तुमच्या azd प्रकल्पाचा मुख्य भाग:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - इन्फ्रास्ट्रक्चरची व्याख्या:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## पायरी 3: तुमचा प्रकल्प सानुकूलित करा (पर्यायी)

तैनात करण्यापूर्वी, तुम्ही अॅप्लिकेशन सानुकूलित करू शकता:

### फ्रंटएंडमध्ये बदल करा
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

एक सोपा बदल करा:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### वातावरण व्हेरिएबल्स कॉन्फिगर करा
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

ही दोन सानुकूल मूल्ये फक्त स्थानिक साठवण दाखवतात. मूळ टेम्पलेट त्यांचा वापर करत नाही `WEBSITE_TITLE` किंवा `API_VERSION`करत नाही, त्यामुळे त्यांच्यामुळे अॅपमध्ये बदल होत नाही. वर दाखवलेला स्पष्ट स्रोत-कोड बदल प्रदर्शित शीर्षक बदलतो.

## पायरी 4: Azure वर तैनात करा

आता रोमांचक भाग - सर्वकाही Azure वर तैनात करा!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### तैनातीदरम्यान काय घडते?

ही कार्यपद्धती इन्फ्रास्ट्रक्चरची तरतूद करते आणि पॅकेज तयार करते;/कोड तैनात करते. नेमका क्रम यामार्फत सानुकूलित करता येतो `workflows.up` मधील `azure.yaml`; हे टेम्पलेट आधी तरतूद आणि त्यानंतर तैनाती निर्दिष्ट करते. प्रत्येक टेम्पलेटमध्ये टप्प्यांचा एकच सार्वत्रिक क्रम असेल असे गृहित धरू नका.

### अपेक्षित आउटपुट
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## पायरी 5: तुमचे अॅप्लिकेशन तपासा

### तुमचे अॅप्लिकेशन उघडा
तैनातीच्या आउटपुटमध्ये दिलेल्या URL वर क्लिक करा किंवा ती कधीही मिळवा:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### टूडू अॅपची चाचणी घ्या
1. **टूडू आयटम जोडा** - "Add Todo" वर क्लिक करा आणि एखादे काम प्रविष्ट करा
2. **पूर्ण म्हणून चिन्हांकित करा** - पूर्ण झालेल्या आयटमवर खूण करा
3. **आयटम हटवा** - यापुढे आवश्यक नसलेले टूडू काढून टाका

### तुमच्या अॅप्लिकेशनचे निरीक्षण करा
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ तुमची तैनाती पडताळा

पुढे जाण्यापूर्वी, सर्वकाही खरोखर कार्य करत आहे याची खात्री करण्यासाठी ही झटपट तपासणीसूची वापरा—"तैनाती यशस्वी" म्हणजेच "अॅप कार्यरत" असे गृहित धरू नका:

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

**पुढील गोष्टी झाल्यास तैनाती पडताळलेली मानली जाते:**
- ✅ `azd show` पोहोचता येणारा एंडपॉइंट URL दाखवते
- ✅ URL ब्राउझरमध्ये त्रुटींशिवाय उघडते
- ✅ मुख्य वैशिष्ट्ये कार्य करतात (जोडणे/पूर्ण करणे/टूडू हटवणे)
- ✅ `azd monitor --logs` अनपेक्षित त्रुटींशिवाय विनंत्या येत असल्याचे दाखवते

एखादी तपासणी अयशस्वी झाल्यास, येथे जा [अध्याय 7: समस्यानिवारण](../chapter-07-troubleshooting/README.md).

## पायरी 6: बदल करा आणि पुन्हा तैनात करा

चला, एक बदल करून पाहू आणि अद्यतन करणे किती सोपे आहे ते पाहू:

### API मध्ये बदल करा
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

सानुकूल प्रतिसाद शीर्षलेख जोडा:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### फक्त कोडमधील बदल तैनात करा
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## पायरी 7: अनेक वातावरणे व्यवस्थापित करा

बदल उत्पादनात आणण्यापूर्वी तपासण्यासाठी स्टेजिंग वातावरण तयार करा:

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

### वातावरणांची तुलना
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## पायरी 8: संसाधने साफ करा

प्रयोग पूर्ण झाल्यावर, सतत आकारले जाणारे शुल्क टाळण्यासाठी संसाधने साफ करा:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## पारंपरिक अॅप विरुद्ध AI-सक्षम अॅप: कार्यपद्धती तीच

तुम्ही नुकतेच पारंपरिक वेब अॅप्लिकेशन तैनात केले. पण त्याऐवजी Microsoft Foundry Models द्वारे समर्थित चॅट अॅप्लिकेशनसारखे AI-सक्षम अॅप तैनात करायचे असल्यास?

चांगली गोष्ट म्हणजे: **कार्यपद्धती एकसारखीच आहे.**

| पायरी | पारंपरिक टूडू अॅप | AI चॅट अॅप |
|------|-----------------|-------------|
| आरंभ (रिकामी निर्देशिका) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| प्रमाणीकरण | `azd auth login` | `azd auth login` |
| तैनाती | `azd up` | `azd up` |
| निरीक्षण | `azd monitor` | `azd monitor` |
| साफसफाई | `azd down --force --purge` | `azd down --force --purge` |

जीवनचक्रातील आदेश समान आहेत, पण पूर्वतयारी वेगळी असते. AI टेम्पलेटसाठी मॉडेलचा प्रवेश, प्रादेशिक कोटा, डेटा अंतर्भूत करणे आणि अतिरिक्त कॉन्फिगरेशन आवश्यक असू शकते. तैनातीपूर्वी त्याची README वाचा; `azd up` गहाळ परवानग्या किंवा कोटा उपलब्ध करून देऊ शकत नाही.

azd चे हे मुख्य तत्त्व आहे: **एक कार्यपद्धती, कोणतेही वर्कलोड.** या मार्गदर्शिकेत तुम्ही सरावलेली कौशल्ये—आरंभ करणे, तैनात करणे, निरीक्षण करणे, पुन्हा तैनात करणे आणि साफसफाई करणे—AI अॅप्लिकेशन्स आणि एजंट्सनाही तितकीच लागू होतात.

---

## तुम्ही काय शिकलात

अभिनंदन! तुम्ही यशस्वीरित्या पुढील गोष्टी केल्या आहेत:
- ✅ टेम्पलेटमधून azd प्रकल्प आरंभ केला
- ✅ प्रकल्पाची रचना आणि महत्त्वाच्या फाइल्स पाहिल्या
- ✅ फुल-स्टॅक अॅप्लिकेशन Azure वर तैनात केले
- ✅ कोडमध्ये बदल करून पुन्हा तैनात केले
- ✅ अनेक वातावरणे व्यवस्थापित केली
- ✅ संसाधने साफ केली

## 🎯 कौशल्य पडताळणीचे सराव

### सराव 1: वेगळे टेम्पलेट तैनात करा (15 मिनिटे)
**उद्दिष्ट**: azd init आणि तैनातीची कार्यपद्धती आत्मसात केल्याचे दाखवणे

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

**यशाचे निकष:**
- [ ] अॅप्लिकेशन त्रुटींशिवाय तैनात होते
- [ ] ब्राउझरमध्ये अॅप्लिकेशनचा URL उघडता येतो
- [ ] अॅप्लिकेशन योग्यरित्या कार्य करते (जोडणे/टूडू हटवणे)
- [ ] सर्व संसाधने यशस्वीरित्या साफ केली

### सराव 2: कॉन्फिगरेशन सानुकूलित करा (20 मिनिटे)
**उद्दिष्ट**: स्थानिक वातावरण मूल्ये साठवण्याचा सराव करणे आणि त्यांना रनटाइम कॉन्फिगरेशन समजण्याची चूक टाळणे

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

**यशाचे निकष:**
- [ ] सानुकूल वातावरण यशस्वीरित्या तयार केले
- [ ] वातावरण व्हेरिएबल्स सेट केली आणि मिळवता येतात
- [ ] `azd env get-value APP_TITLE` दाखवते `My Custom Todo App`
- [ ] कोडने किंवा/इन्फ्रास्ट्रक्चरने ही मूल्ये वापरल्याशिवाय त्यांच्यामुळे मूळ अॅपमध्ये बदल का होत नाही, हे स्पष्ट करता येते

### सराव 3: बहु-वातावरण कार्यपद्धती (25 मिनिटे)
**उद्दिष्ट**: वातावरण व्यवस्थापन आणि तैनाती धोरणे आत्मसात करणे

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

**यशाचे निकष:**
- [ ] वेगवेगळ्या कॉन्फिगरेशनसह दोन वातावरणे तयार केली
- [ ] दोन्ही वातावरणे यशस्वीरित्या तैनात केली
- [ ] वातावरणांमध्ये स्विच करता येते `azd env select`
- [ ] वातावरण व्हेरिएबल्स प्रत्येक वातावरणात वेगवेगळ्या आहेत
- [ ] दोन्ही वातावरणे यशस्वीरित्या साफ केली

## 📊 तुमची प्रगती

**घालवलेला वेळ**: ~60-90 मिनिटे  
**अर्जित कौशल्ये**:
- ✅ टेम्पलेट-आधारित प्रकल्प आरंभ
- ✅ Azure संसाधनांची तरतूद
- ✅ अॅप्लिकेशन तैनाती कार्यपद्धती
- ✅ वातावरण व्यवस्थापन
- ✅ कॉन्फिगरेशन व्यवस्थापन
- ✅ संसाधने साफ करणे आणि खर्च व्यवस्थापन

**पुढील स्तर**: तुम्ही यासाठी तयार आहात [कॉन्फिगरेशन मार्गदर्शक](../chapter-03-configuration/configuration.md) प्रगत कॉन्फिगरेशन पद्धती शिकण्यासाठी!

## सामान्य समस्यांचे निवारण

### प्रमाणीकरण त्रुटी
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### तैनाती अयशस्वी
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### संसाधनांच्या नावांमधील संघर्ष
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### पोर्ट/नेटवर्क समस्या
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## पुढील पायऱ्या

आता तुम्ही पहिला प्रकल्प पूर्ण केला आहे, त्यामुळे हे प्रगत विषय पाहा:

### इन्फ्रास्ट्रक्चर सानुकूलित करा
- [कोड म्हणून इन्फ्रास्ट्रक्चर](../chapter-04-infrastructure/provisioning.md)
- [डेटाबेस इन्फ्रास्ट्रक्चर जोडा](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### CI सेटअप करा/CD
- [तैनाती मार्गदर्शक](../chapter-04-infrastructure/deployment-guide.md) - संपूर्ण CI/CD कार्यप्रवाह
- [Azure Developer CLI दस्तऐवज](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - पाइपलाइन कॉन्फिगरेशन

### 3. उत्पादनासाठी सर्वोत्तम पद्धती
- [तैनाती मार्गदर्शक](../chapter-04-infrastructure/deployment-guide.md) - सुरक्षा, कार्यक्षमता आणि निरीक्षण

### 4. आणखी टेम्पलेट्स पाहा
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

## अतिरिक्त संसाधने

### अभ्यास साहित्य
- [Azure Developer CLI दस्तऐवज](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### समुदाय आणि समर्थन
- [Azure Developer CLI GitHub](https://github.com/Azure/azure-dev)
- [Azure Developer समुदाय](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### टेम्पलेट्स आणि उदाहरणे
- [अधिकृत टेम्पलेट गॅलरी](https://azure.github.io/awesome-azd/)
- [समुदायाने दिलेली टेम्पलेट्स](https://github.com/Azure/awesome-azd)
- [टूडू टेम्पलेटचा स्रोत](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**तुमचा पहिला azd प्रकल्प पूर्ण केल्याबद्दल अभिनंदन!** आता तुम्ही आत्मविश्वासाने Azure वर अप्रतिम अॅप्लिकेशन्स तयार करून तैनात करण्यास तयार आहात.

---

**अध्याय नेव्हिगेशन:**
- **📚 अभ्यासक्रमाचे मुख्यपृष्ठ**: [नवशिक्यांसाठी AZD](../../README.md)
- **📖 सध्याचा अध्याय**: अध्याय 1 - पाया आणि झटपट सुरुवात
- **⬅️ मागील**: [इंस्टॉलेशन आणि सेटअप](installation.md)
- **➡️ पुढील**: [तुमचे स्वतःचे अॅप आणा](bring-your-own-app.md)
- **🚀 पुढील अध्याय**: [अध्याय 2: AI-प्रथम विकास](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->