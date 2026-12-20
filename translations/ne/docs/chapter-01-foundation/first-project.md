# तपाईंको पहिलो परियोजना - व्यावहारिक ट्युटोरियल

**अध्याय नेभिगेसन:**
- **📚 पाठ्यक्रमको गृहपृष्ठ**: [AZD For Beginners](../../README.md)
- **📖 हालको अध्याय**: अध्याय 1 - आधार र द्रुत सुरुवात
- **⬅️ अघिल्लो**: [स्थापना र सेटअप](installation.md)
- **➡️ अर्को**: [आफ्नै एप प्रयोग गर्नुहोस्](bring-your-own-app.md)
- **🚀 अर्को अध्याय**: [अध्याय 2: AI-केन्द्रित विकास](../chapter-02-ai-development/microsoft-foundry-integration.md)

## परिचय

तपाईंको पहिलो Azure Developer CLI परियोजनामा स्वागत छ! तपाईं React फ्रन्टएन्ड, Node.js API र Azure Cosmos DB भएको एउटा todo अनुप्रयोग परिनियोजन गर्नुहुनेछ। टेम्प्लेटले ऐतिहासिक नाम `todo-nodejs-mongo`कायम राखेको छ; यसको हालको पूर्वाधारले NoSQL का लागि Cosmos DB प्रयोग गर्छ, त्यसैले डाउनलोड गरिएको README र `infra/` हेर्नुहोस्, नामको आधारमा डेटाबेस API अनुमान नगर्नुहोस्।

> समीक्षा गरिएको `azd 1.37.2` र सार्वजनिक टेम्प्लेटसँग 2026 नोभेम्बरमा। तलका उदाहरणले Bash प्रयोग गर्छन्; JSON निकाल्न पनि `jq`आवश्यक छ। Azure परिनियोजनमा शुल्क लाग्छ र यस समीक्षाका क्रममा तिनलाई चलाइएको थिएन।

> **संग्रहित टेम्प्लेटबारे सूचना (2026-12-10):** बाह्य `todo-*` रिपोजिटरीहरू
> यस ऐतिहासिक चरणबद्ध निर्देशनमा प्रयोग गरिएका अहिले संग्रहित छन्। तिनका निर्भरता/रनटाइम
> अनुकूलता यस पाठ्यक्रमका हालका नमुना परीक्षणबाट प्रमाणित गरिएको छैन। पहिलो परिनियोजनको
> लागि कायम राखिएको तरिका अपनाउन
> [स्थानीय Flask API चरणबद्ध निर्देशन](../../examples/container-app/simple-flask-api/README.md).
> तलका पुराना टेम्प्लेट आदेशलाई हाल सिफारिस गरिएको विधि नठान्नुहोस्।

## सिकाइका लक्ष्यहरू

यो ट्युटोरियल पूरा गरेपछि तपाईंले:
- टेम्प्लेट प्रयोग गरेर azd परियोजना सुरु गर्ने कार्यप्रवाहमा निपुणता हासिल गर्नुहुनेछ
- Azure Developer CLI परियोजनाको संरचना र कन्फिगरेसन फाइलहरू बुझ्नुहुनेछ
- पूर्वाधार उपलब्ध गराउनेसहित Azure मा पूर्ण अनुप्रयोग परिनियोजन गर्नुहुनेछ
- अनुप्रयोग अद्यावधिक र पुनःपरिनियोजन रणनीतिहरू लागू गर्नुहुनेछ
- विकास र स्टेजिङका लागि धेरै वातावरण व्यवस्थापन गर्नुहुनेछ
- स्रोत सफाइ र लागत व्यवस्थापनका अभ्यासहरू अपनाउनुहुनेछ

## सिकाइका नतिजाहरू

पूरा गरेपछि तपाईंले यी काम गर्न सक्नुहुनेछ:
- टेम्प्लेटबाट स्वतन्त्र रूपमा azd परियोजना सुरु र कन्फिगर गर्नु
- azd परियोजनाको संरचनामा प्रभावकारी रूपमा नेभिगेट र परिवर्तन गर्नु
- एकल आदेश प्रयोग गरेर पूर्ण-स्ट्याक अनुप्रयोग Azure मा परिनियोजन गर्नु
- सामान्य परिनियोजन समस्या र प्रमाणीकरणका समस्याहरू समाधान गर्नु
- परिनियोजनका विभिन्न चरणका लागि धेरै Azure वातावरण व्यवस्थापन गर्नु
- अनुप्रयोग अद्यावधिकका लागि निरन्तर परिनियोजन कार्यप्रवाह लागू गर्नु

## सुरु गर्नुहोस्

### पूर्वआवश्यकताहरूको जाँचसूची
- ✅ Azure Developer CLI स्थापना गरिएको ([स्थापना मार्गदर्शिका](installation.md))
- ✅ AZD प्रमाणीकरण सम्पन्न गरिएको `azd auth login`
- ✅ तपाईंको प्रणालीमा Git स्थापना गरिएको
- ✅ Node.js 22 LTS (वा डाउनलोड गरिएको टेम्प्लेटलाई आवश्यक पर्ने समर्थित संस्करण)
- ✅ Visual Studio Code (सिफारिस गरिएको)

जारी राख्नुअघि रिपोजिटरीको मूल डाइरेक्टरीबाट सेटअप प्रमाणक चलाउनुहोस्:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### आफ्नो सेटअप जाँच्नुहोस्
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### वैकल्पिक Azure CLI प्रमाणीकरण जाँच्नुहोस्

```bash
az account show
```

### Node.js संस्करण जाँच्नुहोस्
```bash
node --version
```

## चरण 1: टेम्प्लेट छान्नुहोस् र सुरु गर्नुहोस्

React फ्रन्टएन्ड र Node.js API ब्याकएन्ड भएको लोकप्रिय todo अनुप्रयोग टेम्प्लेटबाट सुरु गरौँ।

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

### अहिले के भयो?
- टेम्प्लेटको कोड तपाईंको स्थानीय डाइरेक्टरीमा डाउनलोड गरियो
- सेवा परिभाषासहितको एउटा `azure.yaml` फाइल बनाइयो
- पूर्वाधार कोड `infra/` डाइरेक्टरीमा सेटअप गरियो
- वातावरण कन्फिगरेसन बनाइयो

## चरण 2: परियोजनाको संरचना अन्वेषण गर्नुहोस्

azd ले हाम्रा लागि के बनायो, जाँचौँ:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

तपाईंले यी देख्नुहुनेछ:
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

### बुझ्नुपर्ने मुख्य फाइलहरू

**azure.yaml** - तपाईंको azd परियोजनाको मुख्य भाग:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - पूर्वाधार परिभाषा:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## चरण 3: आफ्नो परियोजना अनुकूलन गर्नुहोस् (वैकल्पिक)

परिनियोजन गर्नुअघि तपाईंले अनुप्रयोगलाई अनुकूलन गर्न सक्नुहुन्छ:

### फ्रन्टएन्ड परिमार्जन गर्नुहोस्
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

एउटा सरल परिवर्तन गर्नुहोस्:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### वातावरण चरहरू कन्फिगर गर्नुहोस्
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

यी दुई अनुकूल मानले स्थानीय भण्डारण मात्र देखाउँछन्। मूल टेम्प्लेटले `WEBSITE_TITLE` वा `API_VERSION`प्रयोग गर्दैन, त्यसैले तिनले एपमा परिवर्तन ल्याउँदैनन्। माथिको स्पष्ट स्रोत सम्पादनले देखाइएको शीर्षक परिवर्तन गर्छ।

## चरण 4: Azure मा परिनियोजन गर्नुहोस्

अब रोमाञ्चक भाग—सबै कुरा Azure मा परिनियोजन गर्नुहोस्!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### परिनियोजनका क्रममा के भइरहेको छ?

कार्यप्रवाहले पूर्वाधार उपलब्ध गराउँछ र प्याकेज गर्छ,/कोड परिनियोजन गर्छ। ठ्याक्कै क्रमलाई `workflows.up` मा `azure.yaml`प्रयोग गरेर अनुकूलन गर्न सकिन्छ; यो टेम्प्लेटले पहिले provision अनि deploy निर्दिष्ट गर्छ। हरेक टेम्प्लेटमा एउटै चरणक्रम हुन्छ भनेर नमान्नुहोस्।

### अपेक्षित नतिजा
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## चरण 5: आफ्नो अनुप्रयोग परीक्षण गर्नुहोस्

### आफ्नो अनुप्रयोग खोल्नुहोस्
परिनियोजनको नतिजामा दिइएको URL मा क्लिक गर्नुहोस्, वा जुनसुकै बेला प्राप्त गर्नुहोस्:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Todo एप परीक्षण गर्नुहोस्
1. **todo थप्नुहोस्** - "Add Todo" मा क्लिक गरेर एउटा काम प्रविष्ट गर्नुहोस्
2. **पूरा भएको भनी चिन्ह लगाउनुहोस्** - पूरा भएका वस्तुमा चेक लगाउनुहोस्
3. **वस्तुहरू मेटाउनुहोस्** - अब आवश्यक नभएका todo हटाउनुहोस्

### आफ्नो अनुप्रयोग निगरानी गर्नुहोस्
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ आफ्नो परिनियोजन प्रमाणित गर्नुहोस्

अगाडि बढ्नुअघि सबै कुरा साँच्चै काम गर्छ भन्ने पुष्टि गर्न यो छोटो जाँचसूची पूरा गर्नुहोस्—"परिनियोजन सफल भयो" भनेको "एप चल्छ" हो भनेर नमान्नुहोस्:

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

**परिनियोजन प्रमाणित भएको मानिन्छ जब:**
- ✅ `azd show` पहुँचयोग्य अन्तबिन्दु URL देखाउँछ
- ✅ URL ब्राउजरमा त्रुटिविना खुल्छ
- ✅ Гол боломжууд ажиллаж байна (нэмэх/гүйцээх/todo устгах)
- ✅ `azd monitor --logs` санамсаргүй алдаа гарахгүйгээр хүсэлтүүд ирж байгааг харуулна

कुनै जाँच असफल भएमा यहाँ जानुहोस्: [अध्याय 7: समस्या समाधान](../chapter-07-troubleshooting/README.md).

## चरण 6: परिवर्तन गरेर पुनःपरिनियोजन गर्नुहोस्

एउटा परिवर्तन गरेर अद्यावधिक गर्न कति सजिलो छ हेरौँ:

### API परिमार्जन गर्नुहोस्
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

अनुकूल प्रतिक्रिया शीर्षक थप्नुहोस्:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### कोड परिवर्तन मात्र परिनियोजन गर्नुहोस्
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## चरण 7: धेरै वातावरण व्यवस्थापन गर्नुहोस्

उत्पादनमा लैजानुअघि परिवर्तन परीक्षण गर्न स्टेजिङ वातावरण बनाउनुहोस्:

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

### वातावरण तुलना
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## चरण 8: स्रोतहरू सफा गर्नुहोस्

प्रयोग गरेर सकिएपछि निरन्तर शुल्कबाट बच्न सफा गर्नुहोस्:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## परम्परागत एप र AI-सञ्चालित एप: उही कार्यप्रवाह

तपाईंले भर्खरै परम्परागत वेब अनुप्रयोग परिनियोजन गर्नुभयो। तर Microsoft Foundry Models ले सञ्चालन गर्ने च्याट अनुप्रयोगजस्तो AI-सञ्चालित एप परिनियोजन गर्न चाहनुभयो भने?

राम्रो कुरा के छ भने: **कार्यप्रवाह उस्तै छ.**

| चरण | परम्परागत Todo एप | AI च्याट एप |
|------|-----------------|-------------|
| सुरु गर्नुहोस् (खाली डाइरेक्टरी) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| प्रमाणीकरण गर्नुहोस् | `azd auth login` | `azd auth login` |
| परिनियोजन गर्नुहोस् | `azd up` | `azd up` |
| निगरानी गर्नुहोस् | `azd monitor` | `azd monitor` |
| सफा गर्नुहोस् | `azd down --force --purge` | `azd down --force --purge` |

जीवनचक्रका आदेश उस्तै हुन्, तर पूर्वआवश्यकताहरू फरक हुन्छन्। AI टेम्प्लेटलाई मोडेल पहुँच, क्षेत्रीय कोटा, डेटा समावेश र थप कन्फिगरेसन आवश्यक हुन सक्छ। परिनियोजन गर्नुअघि यसको README पढ्नुहोस्; `azd up` ले हराएका अनुमति वा कोटा उपलब्ध गराउन सक्दैन।

यो azd को मूल सिद्धान्त हो: **एउटै कार्यप्रवाह, कुनै पनि कामभार.** यस ट्युटोरियलमा अभ्यास गरेका सीपहरू—सुरु गर्ने, परिनियोजन गर्ने, निगरानी गर्ने, पुनःपरिनियोजन गर्ने र सफा गर्ने—AI अनुप्रयोग तथा एजेन्टमा पनि समान रूपमा लागू हुन्छन्।

---

## तपाईंले के सिक्नुभयो

बधाई छ! तपाईंले सफलतापूर्वक:
- ✅ टेम्प्लेटबाट azd परियोजना सुरु गर्नुभयो
- ✅ परियोजनाको संरचना र मुख्य फाइलहरू अन्वेषण गर्नुभयो
- ✅ पूर्ण-स्ट्याक अनुप्रयोग Azure मा परिनियोजन गर्नुभयो
- ✅ कोड परिवर्तन गरेर पुनःपरिनियोजन गर्नुभयो
- ✅ धेरै वातावरण व्यवस्थापन गर्नुभयो
- ✅ स्रोतहरू सफा गर्नुभयो

## 🎯 सीप प्रमाणीकरण अभ्यासहरू

### अभ्यास 1: फरक टेम्प्लेट परिनियोजन गर्नुहोस् (15 मिनेट)
**लक्ष्य**: azd init र परिनियोजन कार्यप्रवाहमा आफ्नो निपुणता देखाउनुहोस्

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

**सफलताका मापदण्ड:**
- [ ] अनुप्रयोग त्रुटिविना परिनियोजन हुन्छ
- [ ] ब्राउजरमा अनुप्रयोगको URL खोल्न सकिन्छ
- [ ] अनुप्रयोगले ठीकसँग काम गर्छ (थप्ने/todo हटाउने)
- [ ] सबै स्रोत सफलतापूर्वक सफा गरिएका छन्

### अभ्यास 2: कन्फिगरेसन अनुकूलन गर्नुहोस् (20 मिनेट)
**लक्ष्य**: स्थानीय वातावरण मान भण्डारण गर्ने अभ्यास गर्नुहोस्; यसलाई रनटाइम कन्फिगरेसन नठान्नुहोस्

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

**सफलताका मापदण्ड:**
- [ ] अनुकूल वातावरण सफलतापूर्वक बनाइएको
- [ ] वातावरण चरहरू सेट र पुनःप्राप्त गर्न सकिन्छ
- [ ] `azd env get-value APP_TITLE` देखाउँछ `My Custom Todo App`
- [ ] कोडले/वा पूर्वाधारले तिनलाई प्रयोग नगरेसम्म यी मानले मूल एपमा किन परिवर्तन ल्याउँदैनन् भन्ने कुरा व्याख्या गर्न सकिन्छ

### अभ्यास 3: बहु-वातावरण कार्यप्रवाह (25 मिनेट)
**लक्ष्य**: वातावरण व्यवस्थापन र परिनियोजन रणनीतिमा निपुणता हासिल गर्नुहोस्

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

**सफलताका मापदण्ड:**
- [ ] फरक कन्फिगरेसन भएका दुई वातावरण बनाइएका छन्
- [ ] दुवै वातावरण सफलतापूर्वक परिनियोजन गरिएका छन्
- [ ] वातावरणहरूबीच स्विच गर्न सकिन्छ `azd env select`
- [ ] वातावरणअनुसारका चरहरू फरक छन्
- [ ] दुवै वातावरण सफलतापूर्वक सफा गरिएका छन्

## 📊 तपाईंको प्रगति

**लगानी गरिएको समय**: ~60-90 मिनेट  
**हासिल गरिएका सीपहरू**:
- ✅ टेम्प्लेटमा आधारित परियोजना सुरुवात
- ✅ Azure स्रोत उपलब्ध गराउने कार्य
- ✅ अनुप्रयोग परिनियोजन कार्यप्रवाह
- ✅ वातावरण व्यवस्थापन
- ✅ कन्फिगरेसन व्यवस्थापन
- ✅ स्रोत सफाइ र लागत व्यवस्थापन

**अर्को स्तर**: अब तपाईं तयार हुनुहुन्छ: [कन्फिगरेसन मार्गदर्शिका](../chapter-03-configuration/configuration.md) उन्नत कन्फिगरेसन ढाँचाहरू सिक्न!

## सामान्य समस्याहरूको समाधान

### प्रमाणीकरण त्रुटिहरू
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### परिनियोजन असफलताहरू
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### स्रोतको नामसम्बन्धी द्वन्द्व
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### पोर्ट/सञ्जाल समस्या
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## अर्का चरणहरू

अब तपाईंले आफ्नो पहिलो परियोजना पूरा गर्नुभएको छ, यी उन्नत विषयहरू अन्वेषण गर्नुहोस्:

### 1. पूर्वाधार अनुकूलन गर्नुहोस्
- [कोडका रूपमा पूर्वाधार](../chapter-04-infrastructure/provisioning.md)
- [डेटाबेस पूर्वाधार थप्नुहोस्](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. CI सेटअप गर्नुहोस्/CD
- [परिनियोजन मार्गदर्शिका](../chapter-04-infrastructure/deployment-guide.md) - पूर्ण CI/CD कार्यप्रवाहहरू
- [Azure Developer CLI कागजात](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - पाइपलाइन कन्फिगरेसन

### 3. उत्पादनका लागि उत्तम अभ्यासहरू
- [परिनियोजन मार्गदर्शिका](../chapter-04-infrastructure/deployment-guide.md) - सुरक्षा, कार्यसम्पादन र निगरानी

### 4. थप टेम्प्लेटहरू अन्वेषण गर्नुहोस्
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

## थप स्रोतहरू

### सिकाइ सामग्री
- [Azure Developer CLI कागजात](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### समुदाय र सहायता
- [Azure Developer CLI GitHub](https://github.com/Azure/azure-dev)
- [Azure Developer समुदाय](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### टेम्प्लेट र उदाहरणहरू
- [आधिकारिक टेम्प्लेट ग्यालरी](https://azure.github.io/awesome-azd/)
- [समुदायका टेम्प्लेट योगदानहरू](https://github.com/Azure/awesome-azd)
- [Todo टेम्प्लेट स्रोत](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**आफ्नो पहिलो azd परियोजना पूरा गर्नुभएकोमा बधाई छ!** अब तपाईं ढुक्क भएर Azure मा उत्कृष्ट अनुप्रयोगहरू बनाउन र परिनियोजन गर्न तयार हुनुहुन्छ।

---

**अध्याय नेभिगेसन:**
- **📚 पाठ्यक्रमको गृहपृष्ठ**: [AZD For Beginners](../../README.md)
- **📖 हालको अध्याय**: अध्याय 1 - आधार र द्रुत सुरुवात
- **⬅️ अघिल्लो**: [स्थापना र सेटअप](installation.md)
- **➡️ अर्को**: [आफ्नै एप प्रयोग गर्नुहोस्](bring-your-own-app.md)
- **🚀 अर्को अध्याय**: [अध्याय 2: AI-केन्द्रित विकास](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->