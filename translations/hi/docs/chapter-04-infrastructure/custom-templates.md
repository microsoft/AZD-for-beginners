# अपना azd टेम्पलेट स्वयं बनाएँ

**अध्याय नेविगेशन:**
- **📚 कोर्स का होम पेज**: [शुरुआती लोगों के लिए AZD](../../README.md)
- **📖 वर्तमान अध्याय**: अध्याय 4 - कोड के रूप में इन्फ्रास्ट्रक्चर और परिनियोजन
- **⬅️ पिछला**: [परिनियोजन गाइड](deployment-guide.md)
- **🚀 अगला अध्याय**: [अध्याय 5: मल्टी-एजेंट समाधान](../chapter-05-multi-agent/README.md)

> समीक्षा की गई: `azd 1.37.2` (नवंबर 2026). यह एक **लेखन का चरण-दर-चरण विवरण है, जिसमें कुछ फ़ाइलें शामिल नहीं हैं**, यह एक पूर्ण टेम्पलेट नहीं है: आपको एप्लिकेशन कोड और `modules/web.bicep` उसके वातावरण, रजिस्ट्री, Container App और आउटपुट की व्यवस्था स्वयं करनी होगी। इस समीक्षा में Azure का प्रावधान नहीं किया गया।

## परिचय

अब तक आपने *इस्तेमाल किए हैं* टेम्पलेट `azd init --template <name>`. लेकिन जब आपके पास ऐसा प्रोजेक्ट लेआउट हो जिसे आपकी टीम पसंद करती हो—जैसे सही मॉनिटरिंग वाला Container App और Cosmos DB—तो आप उसे अपने पुनः उपयोग योग्य टेम्पलेट में बदलना चाहेंगे। टेम्पलेट बस एक Git रिपॉज़िटरी है जिसकी संरचना अनुमानित होती है और जिसे azd पढ़ सकता है। इस पाठ में बताया गया है कि शुरुआत से टेम्पलेट कैसे बनाएँ, उसका परीक्षण कैसे करें और (वैकल्पिक रूप से) इसे समुदाय की गैलरी में कैसे प्रकाशित करें।

## सीखने के लक्ष्य

इस पाठ के अंत तक आप:
- समझेंगे कि किसी फ़ोल्डर को "azd टेम्पलेट" क्या बनाता है
- आवश्यक फ़ाइलों और फ़ोल्डर लेआउट को जानेंगे
- जोड़ेंगे `azure.yaml` और `infra/` जिसका दूसरे लोग पुनः उपयोग कर सकें
- साझा करने से पहले अपने टेम्पलेट का स्थानीय स्तर पर परीक्षण करेंगे
- इसे प्रकाशित करेंगे और (वैकल्पिक रूप से) इसे Awesome AZD में सबमिट करेंगे

## सीखने के परिणाम

इस पाठ को पूरा करने के बाद, आप यह कर सकेंगे:
- एक नई टेम्पलेट रिपॉज़िटरी का ढाँचा तैयार करना
- इन्फ्रास्ट्रक्चर को पैरामीटराइज़ करना ताकि वह किसी भी सब्सक्रिप्शन में काम करे
- टेम्पलेट को इनके साथ मान्य करना `azd init` और `azd up`
- समुदाय की गैलरी के लिए आवश्यक मेटाडेटा जोड़ना

---

## वास्तव में टेम्पलेट क्या होता है?

azd टेम्पलेट है **एक Git रिपॉज़िटरी** जिसमें कम से कम ये चीज़ें होती हैं:

| फ़ाइल / फ़ोल्डर | उद्देश्य | आवश्यक? |
|---------------|---------|-----------|
| `azure.yaml` | सेवाओं, होस्ट और इन्फ्रा प्रदाता का वर्णन करता है | ✅ हाँ |
| `infra/` | Bicep या Terraform प्रावधान परिभाषाएँ | इस स्पष्ट IaC उदाहरण के लिए आवश्यक; जनरेट किए गए इन्फ्रास्ट्रक्चर वाले प्रोजेक्ट इसे छोड़ सकते हैं |
| `src/` (या आपका कोड) | वह एप्लिकेशन कोड जिसे azd परिनियोजित करता है | स्रोत-आधारित सेवाओं के लिए आवश्यक; सभी टेम्पलेट में एप्लिकेशन कोड नहीं होता |
| `README.md` | टेम्पलेट का उपयोग कैसे करें | ✅ दृढ़ता से अनुशंसित |
| `.azdo/` या `.github/` | CI/CD पाइपलाइन परिभाषाएँ | वैकल्पिक |
| `.devcontainer/` | पुनरुत्पादित की जा सकने वाली डेवलपमेंट परिवेश | वैकल्पिक |
| `azure.yaml` `metadata` | टेम्पलेट की पहचान/टेलीमेट्री की जानकारी | अनुशंसित; Git रिपॉज़िटरी प्रकाशित करने के लिए इसकी आवश्यकता नहीं |

इसमें कोई जादू नहीं है: जब आप चलाते हैं `azd init --template you/your-repo`, azd रिपॉज़िटरी क्लोन करके पढ़ता है `azure.yaml`.

---

## चरण 1: रिपॉज़िटरी का ढाँचा तैयार करें

फ़ोल्डर संरचना हाथ से बनाएँ या किसी न्यूनतम टेम्पलेट से शुरुआत करके उसे संपादित करें:

```bash
mkdir my-azd-template && cd my-azd-template
git init

# Create the standard layout
mkdir -p src infra
```

एक सामान्य तैयार लेआउट कुछ ऐसा दिखता है:

```
my-azd-template/
├── azure.yaml              # ← template definition
├── README.md               # ← how to use it
├── infra/
│   ├── main.bicep          # entry point
│   ├── main.parameters.json
│   └── modules/
│       └── web.bicep
├── src/
│   └── app/                # your application code
└── .github/
    └── workflows/
        └── azure-dev.yml   # optional CI/CD
```

---

## चरण 2: लिखें `azure.yaml`

यह टेम्पलेट का मुख्य भाग है। यह azd को बताता है कि क्या और कैसे परिनियोजित करना है:

```yaml
# azure.yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json
name: my-azd-template
metadata:
  template: my-azd-template@1.0.0   # name@version — used by the gallery and telemetry
infra:
  provider: bicep                   # built-in alternative: terraform
  path: infra
services:
  web:
    project: ./src/app
    language: js                    # js | python | dotnet | java | go
    host: containerapp              # appservice | containerapp | function | aks | staticwebapp
```

> इस `metadata.template` फ़ील्ड का उपयोग गैलरी टेलीमेट्री में इस्तेमाल की गणना करने के लिए करती है। इस `name@version` परंपरा का उपयोग करें।

---

## चरण 3: इन्फ्रास्ट्रक्चर को पैरामीटराइज़ करें

एक *पुनः उपयोग योग्य* टेम्पलेट का सबसे महत्वपूर्ण नियम: **नाम, क्षेत्र या सब्सक्रिप्शन-विशिष्ट मान कभी भी हार्डकोड न करें.** पैरामीटर और रिसोर्स टोकन पैटर्न का उपयोग करें ताकि वही टेम्पलेट किसी के भी सब्सक्रिप्शन में काम करे।

```bicep
// infra/main.bicep
targetScope = 'subscription'

@minLength(1)
@description('Primary location for all resources')
param location string

@minLength(1)
@maxLength(64)
@description('Name of the environment (used to generate resource names)')
param environmentName string

// Generate globally-unique, stable names from the environment + subscription
var resourceToken = uniqueString(subscription().id, environmentName, location)
var tags = { 'azd-env-name': environmentName }

resource rg 'Microsoft.Resources/resourceGroups@2021-04-01' = {
  name: 'rg-${environmentName}'
  location: location
  tags: tags
}

module web 'modules/web.bicep' = {
  name: 'web'
  scope: rg
  params: {
    name: 'app-${resourceToken}'
    location: location
    tags: tags
  }
}

output SERVICE_WEB_ENDPOINT_URL string = web.outputs.uri
```

इस टेम्पलेट को अनुकूल बनाने वाली दो बातें हैं:

1. **`azd-env-name` टैग** — azd इसका उपयोग प्रति परिवेश संसाधनों को ट्रैक करने और साफ़ करने के लिए करता है।
2. **`uniqueString(...)` रिसोर्स टोकन** — टकराव कम करने के लिए एक स्थिर हैश प्रत्यय बनाता है; यह वैश्विक विशिष्टता की गारंटी नहीं है।

गुम हुआ `modules/web.bicep` स्वीकार करना चाहिए `name`, `location`, और `tags`, Container Apps परिवेश का प्रावधान करना चाहिए/रजिस्ट्री और ऐप का, ऐप पर यह टैग लगाना चाहिए `azd-service-name: web`, और निर्यात करना चाहिए `uri`. चुने गए बिल्ड के लिए आवश्यक रजिस्ट्री मान भी उपलब्ध कराने चाहिए/परिनियोजन प्रवाह (उदाहरण के लिए `AZURE_CONTAINER_REGISTRY_ENDPOINT` रूट मॉड्यूल से). केवल एंडपॉइंट आउटपुट देने से सेवा खोज, एप्लिकेशन सेटिंग या रजिस्ट्री प्रमाणीकरण अपने-आप कॉन्फ़िगर नहीं होते।

ऐसी मेल खाती पैरामीटर फ़ाइल दें जो azd द्वारा परिवेश से डाले गए मान पढ़ती हो:

इसे इस नाम से सहेजें `infra/main.parameters.json`:

```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": { "value": "${AZURE_ENV_NAME}" },
    "location": { "value": "${AZURE_LOCATION}" }
  }
}
```

azd अपने-आप प्रतिस्थापित करता है `${AZURE_ENV_NAME}` और `${AZURE_LOCATION}` वर्तमान परिवेश से।

---

## चरण 4: अपने टेम्पलेट का स्थानीय स्तर पर परीक्षण करें

साझा करने से पहले, साफ़ स्थिति से यह साबित करें कि टेम्पलेट काम करता है।

**स्थानीय फ़ोल्डर से परीक्षण करें** (Git push करना आवश्यक नहीं):

```bash
# From an empty directory, initialize using your local template path
mkdir /tmp/test-run && cd /tmp/test-run
azd init --template /path/to/my-azd-template .

# Provision + deploy end to end
azd auth login
azd up
```

**फिर संसाधन हटाने की जाँच करें**—एक अच्छा टेम्पलेट सब कुछ पूरी तरह साफ़ कर देता है:

```bash
azd down --force --purge
```

अगर `azd down` संसाधन छोड़ देता है, तो परिवेश की जाँच करें/रिसोर्स-ग्रुप की खोज, बाहरी/साझा संसाधन, अनुमतियाँ, लॉक और पर्ज सुरक्षा। `--purge` स्थानीय `.azure/` स्थिति को नहीं हटाता।

> **सुझाव:** सभी गुम फ़ाइलें देने के बाद, पहले चलाएँ `azd provision --preview` . प्रीव्यू से पहले हुक की जाँच करें, क्योंकि वे ऐसे कमांड चला सकते हैं जिनके दुष्प्रभाव होते हैं। प्रीव्यू न तो कीमत का अनुमान है, न ही इस बात की गारंटी कि प्रावधान सफल होगा।

---

## चरण 5: टेम्पलेट प्रकाशित करें

रिपॉज़िटरी को GitHub पर पुश करें (अगर आप चाहते हैं कि दूसरे इसका उपयोग करें, तो इसे सार्वजनिक रखें):

```bash
# Return to the SOURCE template folder, not /tmp/test-run.
# Review .gitignore and staged content; never commit .azure/ or secrets.
git add azure.yaml infra src README.md .gitignore
git commit -m "Add reusable azd template"
gh repo create my-azd-template --public --source=. --push
```

अब कोई भी इसका उपयोग कर सकता है:

```bash
azd init --template your-github-username/my-azd-template .
```

---

## चरण 6 (वैकल्पिक): Awesome AZD में सबमिट करें

यह [Awesome AZD गैलरी](https://azure.github.io/awesome-azd/) समुदाय के टेम्पलेट सूचीबद्ध करती है। सूची में शामिल होने के लिए आपकी रिपॉज़िटरी में ये चीज़ें होनी चाहिए:

- ✅ एक स्पष्ट `README.md` जिसमें पूर्वापेक्षाएँ, आर्किटेक्चर आरेख और लागत संबंधी टिप्पणियाँ हों
- ✅ एक काम करने वाला `azure.yaml` जिसमें `metadata.template`
- ✅ ऐसा इन्फ्रास्ट्रक्चर जो नए सब्सक्रिप्शन में बिना समस्या के प्रावधान हो
- ✅ एक `LICENSE` फ़ाइल
- ✅ (अनुशंसित) एक `.devcontainer/` एक-क्लिक Codespaces के लिए

गैलरी की डेटा फ़ाइल में अपना टेम्पलेट जोड़ने वाला पुल अनुरोध खोलकर सबमिट करें। योगदान गाइड यहाँ देखें: [Awesome AZD रिपॉज़िटरी](https://github.com/Azure/awesome-azd).

---

## आम समस्याएँ

| समस्या | समाधान |
|---------|-----|
| हार्डकोड किए गए रिसोर्स नाम | इसका उपयोग करें `uniqueString()` रिसोर्स टोकन |
| `azd down` संसाधन छोड़ देता है | हर संसाधन पर टैग लगाएँ (या रिसोर्स ग्रुप पर) के साथ `azd-env-name` |
| टेम्पलेट आपके लिए काम करता है, दूसरों के लिए नहीं | सब्सक्रिप्शन ID, टेनेंट ID और क्षेत्र संबंधी मान्यताएँ हटाएँ |
| आउटपुट ऐप से जुड़े नहीं हैं | मेल करें `azd-service-name`/`resourceName` परिनियोजन के लिए और आउटपुट को ऐप सेटिंग में स्पष्ट रूप से मैप करें |
| गैलरी सबमिशन अस्वीकार हुआ | जोड़ें `README.md`, `LICENSE`, और `metadata.template` |

---

## सारांश

- टेम्पलेट बस एक Git रिपॉज़िटरी है जिसमें `azure.yaml`, `infra/`, और आपका कोड होता है।
- नामों, क्षेत्रों और ID को पैरामीटराइज़ करें, ताकि यह कहीं भी चल सके।
- संसाधनों पर हमेशा टैग लगाएँ `azd-env-name` ताकि `azd down` काम करे।
- प्रकाशित करने से पहले स्थानीय स्तर पर परीक्षण करें `azd init --template <local-path>` के साथ।
- Awesome AZD में सबमिट करने के लिए मेटाडेटा और README जोड़ें।

---

## 🔗 नेविगेशन

| दिशा | संसाधन |
|-----------|----------|
| **पिछला** | [परिनियोजन गाइड](deployment-guide.md) |
| **अध्याय का होम पेज** | [अध्याय 4: कोड के रूप में इन्फ्रास्ट्रक्चर](README.md) |
| **अगला अध्याय** | [अध्याय 5: मल्टी-एजेंट समाधान](../chapter-05-multi-agent/README.md) |

## 📖 संबंधित संसाधन

- [संसाधनों का प्रावधान](provisioning.md)
- [Awesome AZD गैलरी](https://azure.github.io/awesome-azd/)
- [azd टेम्पलेट का आधिकारिक दस्तावेज़](https://learn.microsoft.com/azure/developer/azure-developer-cli/make-azd-compatible)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->