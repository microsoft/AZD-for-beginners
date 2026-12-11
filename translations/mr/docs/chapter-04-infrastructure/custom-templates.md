# तुमचे स्वतःचे azd टेम्पलेट तयार करणे

**प्रकरण नेव्हिगेशन:**
- **📚 अभ्यासक्रमाचे मुख्य पृष्ठ**: [नवशिक्यांसाठी AZD](../../README.md)
- **📖 सध्याचे प्रकरण**: प्रकरण ४ - कोड म्हणून पायाभूत सुविधा आणि तैनाती
- **⬅️ मागील**: [तैनाती मार्गदर्शक](deployment-guide.md)
- **🚀 पुढील प्रकरण**: [प्रकरण ५: मल्टी-एजंट सोल्यूशन्स](../chapter-05-multi-agent/README.md)

> या आवृत्तीशी पडताळले `azd 1.37.2` (नोव्हेंबर २०२६)हे एक **अपूर्ण फाइल्ससह टेम्पलेट तयार करण्याचे मार्गदर्शन आहे**, पूर्ण टेम्पलेट नाही: तुम्ही अनुप्रयोगाचा कोड आणि `modules/web.bicep` त्याच्या वातावरणासह, रजिस्ट्री, Container App आणि आउटपुट्स पुरवणे आवश्यक आहे. या पुनरावलोकनात Azure provisioning चालवलेले नाही.

## परिचय

आतापर्यंत तुम्ही *वापरली आहेत* टेम्पलेट्स `azd init --template <name>`पण तुमच्या टीमला आवडणारी प्रकल्पाची मांडणी तयार झाल्यावर—उदाहरणार्थ, Cosmos DB आणि योग्य मॉनिटरिंग असलेले Container App—तुम्हाला ते स्वतःचे पुन्हा वापरता येणारे टेम्पलेट बनवायचे असेल. टेम्पलेट म्हणजे फक्त Git रिपॉझिटरी, जिची रचना ठरावीक असते आणि जी azd वाचू शकते. हा धडा तुम्हाला सुरुवातीपासून टेम्पलेट तयार करणे, त्याची चाचणी घेणे आणि (ऐच्छिकपणे) ते समुदायाच्या गॅलरीत प्रकाशित करणे शिकवतो.

## अध्ययनाची उद्दिष्टे

हा धडा पूर्ण केल्यावर तुम्ही:
- एखादे फोल्डर "azd template" कशामुळे बनते हे समजून घ्याल
- आवश्यक फाइल्स आणि फोल्डरची मांडणी जाणून घ्याल
- एक `azure.yaml` आणि `infra/` इतर लोक पुन्हा वापरू शकतील अशी गोष्ट जोडाल
- शेअर करण्यापूर्वी तुमच्या टेम्पलेटची स्थानिक पातळीवर चाचणी कराल
- ते प्रकाशित कराल आणि (ऐच्छिकपणे) ते Awesome AZD मध्ये सादर कराल

## अध्ययनाचे निष्पन्न

हा धडा पूर्ण केल्यावर तुम्ही हे करू शकाल:
- नवीन टेम्पलेट रिपॉझिटरीची मूलभूत रचना तयार करणे
- कोणत्याही सबस्क्रिप्शनमध्ये काम करेल अशी पायाभूत सुविधा पॅरामीटराइज करणे
- याच्या साहाय्याने टेम्पलेटचे प्रमाणीकरण करणे `azd init` आणि `azd up`
- समुदायाच्या गॅलरीसाठी आवश्यक मेटाडेटा जोडणे

---

## टेम्पलेट म्हणजे नेमके काय?

azd टेम्पलेट म्हणजे **एक Git रिपॉझिटरी** ज्यात किमान पुढील गोष्टी असतात:

| फाइल / फोल्डर | उद्देश | आवश्यक? |
|---------------|---------|-----------|
| `azure.yaml` | सेवा, होस्ट आणि इन्फ्रा प्रोव्हायडरचे वर्णन करते | ✅ होय |
| `infra/` | Bicep किंवा Terraform provisioning व्याख्या | या स्पष्ट IaC उदाहरणासाठी आवश्यक; जनरेट केलेल्या पायाभूत सुविधांचे प्रकल्प हे वगळू शकतात |
| `src/` (किंवा तुमचा कोड) | azd ज्या अनुप्रयोगाच्या कोडची तैनाती करते | सोर्स-आधारित सेवांसाठी आवश्यक; सर्व टेम्पलेट्समध्ये अनुप्रयोगाचा कोड असतोच असे नाही |
| `README.md` | टेम्पलेट कसे वापरायचे | ✅ ठाम शिफारस |
| `.azdo/` किंवा `.github/` | CI/CD पाइपलाइनच्या व्याख्या | ऐच्छिक |
| `.devcontainer/` | पुन्हा तयार करता येण्याजोगे डेव्हलपमेंट वातावरण | ऐच्छिक |
| `azure.yaml` `metadata` | टेम्पलेटची ओळख/टेलीमेट्रीची माहिती | शिफारस केलेले; Git रिपॉझिटरी प्रकाशित करण्यासाठी ते आवश्यक नाही |

यात काहीही जादू नाही: तुम्ही चालवता तेव्हा `azd init --template you/your-repo`, azd रिपॉझिटरी क्लोन करते आणि वाचते `azure.yaml`.

---

## पायरी १: रिपॉझिटरीची मूलभूत रचना तयार करा

फोल्डरची रचना हाताने तयार करा किंवा किमान टेम्पलेटपासून सुरुवात करून त्यात बदल करा:

```bash
mkdir my-azd-template && cd my-azd-template
git init

# Create the standard layout
mkdir -p src infra
```

सामान्यतः पूर्ण झालेली मांडणी अशी दिसते:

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

## पायरी २: लिहा `azure.yaml`

हे टेम्पलेटचे मुख्य अंग आहे. काय आणि कसे तैनात करायचे ते azd ला यातून कळते:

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

> हे `metadata.template` फील्ड गॅलरीच्या टेलीमेट्रीमध्ये वापराची मोजणी करण्यासाठी वापरले जाते. ही `name@version` पद्धत वापरा.

---

## पायरी ३: पायाभूत सुविधांचे पॅरामीटरायझेशन करा

एखाद्या *पुन्हा वापरता येणाऱ्या* टेम्पलेटसाठी सर्वात महत्त्वाचा नियम: **नावे, प्रदेश किंवा सबस्क्रिप्शन-विशिष्ट मूल्ये कधीही हार्डकोड करू नका.** पॅरामीटर्स आणि resource token पद्धत वापरा, म्हणजे तेच टेम्पलेट कोणाच्याही सबस्क्रिप्शनमध्ये काम करेल.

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

हे टेम्पलेटसाठी योग्य बनवणाऱ्या दोन गोष्टी आहेत:

1. **`azd-env-name` टॅग** — प्रत्येक वातावरणातील संसाधनांचा मागोवा घेण्यासाठी आणि त्यांची साफसफाई करण्यासाठी azd याचा वापर करते.
2. **`uniqueString(...)` resource token** — टक्कर कमी करण्यासाठी स्थिर हॅश प्रत्यय तयार करते; मात्र जागतिक स्तरावर वेगळेपणाची हमी देत नाही.

गहाळ असलेले `modules/web.bicep` स्वीकारले पाहिजे `name`, `location`, आणि `tags`, Container Apps वातावरणाची तरतूद केली पाहिजे/रजिस्ट्री आणि अॅपची तरतूद करून अॅपला याने टॅग केले पाहिजे `azd-service-name: web`, आणि निर्यात केले पाहिजे `uri`. निवडलेल्या build/आणि deploy प्रवाहासाठी आवश्यक असलेली रजिस्ट्रीची मूल्येही उपलब्ध करून दिली पाहिजेत (उदाहरणार्थ `AZURE_CONTAINER_REGISTRY_ENDPOINT` रूट मॉड्यूलमधून). फक्त endpoint आउटपुट दिल्याने service discovery, अनुप्रयोग सेटिंग्ज किंवा रजिस्ट्री प्रमाणीकरण आपोआप जोडले जात नाही.

वातावरणातून azd इंजेक्ट करत असलेली मूल्ये वाचणारी जुळणारी parameters फाइल द्या:

पुढील मजकूर `infra/main.parameters.json`:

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

म्हणून जतन करा. azd आपोआप बदलते `${AZURE_ENV_NAME}` आणि `${AZURE_LOCATION}` सध्याच्या वातावरणातील

---

## पायरी ४: तुमच्या टेम्पलेटची स्थानिक पातळीवर चाचणी करा

शेअर करण्यापूर्वी, सुरुवातीपासून स्वच्छ स्थितीत टेम्पलेट काम करते हे सिद्ध करा.

**स्थानिक फोल्डरमधून चाचणी** (Git push करण्याची गरज नाही):

```bash
# From an empty directory, initialize using your local template path
mkdir /tmp/test-run && cd /tmp/test-run
azd init --template /path/to/my-azd-template .

# Provision + deploy end to end
azd auth login
azd up
```

**यानंतर teardown ची चाचणी घ्या**—चांगले टेम्पलेट सर्वकाही पूर्णपणे साफ करते:

```bash
azd down --force --purge
```

जर `azd down` काही संसाधने मागे ठेवत असेल, तर वातावरणातील/resource-group शोध, बाह्य/सामायिक संसाधने, परवानग्या, लॉक आणि purge protection तपासा. `--purge` स्थानिक `.azure/` स्थिती हटवत नाही.

> **टीप:** सर्व गहाळ फाइल्स दिल्यानंतर, आधी चालवा `azd provision --preview` . preview करण्यापूर्वी hooks तपासा, कारण ते बाजूचे परिणाम घडवणाऱ्या कमांड्स चालवू शकतात. Preview हा किंमतीचा अंदाज नाही किंवा provisioning यशस्वी होईल याची हमी नाही.

---

## पायरी ५: टेम्पलेट प्रकाशित करा

रिपॉझिटरी GitHub वर push करा (इतरांनी वापरावे असे वाटत असल्यास सार्वजनिक):

```bash
# Return to the SOURCE template folder, not /tmp/test-run.
# Review .gitignore and staged content; never commit .azure/ or secrets.
git add azure.yaml infra src README.md .gitignore
git commit -m "Add reusable azd template"
gh repo create my-azd-template --public --source=. --push
```

आता कोणीही ते वापरू शकते:

```bash
azd init --template your-github-username/my-azd-template .
```

---

## पायरी ६ (ऐच्छिक): Awesome AZD मध्ये सादर करा

या [Awesome AZD गॅलरीत](https://azure.github.io/awesome-azd/) समुदायाची टेम्पलेट्स सूचीबद्ध असतात. सूचीमध्ये येण्यासाठी तुमच्या रिपॉझिटरीत पुढील गोष्टी असाव्यात:

- ✅ स्पष्ट `README.md` पूर्वअटी, आर्किटेक्चर आकृती आणि खर्चाच्या नोंदींसह
- ✅ कार्यरत `azure.yaml` यासह `metadata.template`
- ✅ नवीन सबस्क्रिप्शनमध्ये स्वच्छपणे provisioning होणारी पायाभूत सुविधा
- ✅ एक `LICENSE` फाइल
- ✅ (शिफारस केलेले) एक `.devcontainer/` एका क्लिकमध्ये Codespaces सुरू करण्यासाठी

गॅलरीच्या डेटा फाइलमध्ये तुमचे टेम्पलेट जोडणारी pull request उघडून, येथील योगदान मार्गदर्शकाचे पालन करत सादर करा: [Awesome AZD रिपॉझिटरी](https://github.com/Azure/awesome-azd).

---

## सामान्य चुका

| चूक | उपाय |
|---------|-----|
| संसाधनांची हार्डकोड केलेली नावे | याचा वापर करा `uniqueString()` resource token |
| `azd down` संसाधने मागे राहतात | प्रत्येक संसाधनाला टॅग करा (किंवा resource group ला) याने `azd-env-name` |
| टेम्पलेट तुमच्यासाठी काम करते, पण इतरांसाठी अयशस्वी ठरते | सबस्क्रिप्शन ID, tenant ID आणि प्रदेशाविषयीची गृहितके काढून टाका |
| आउटपुट्स अॅपशी जोडलेले नाहीत | जुळवा `azd-service-name`/`resourceName` तैनातीसाठी आणि आउटपुट्स स्पष्टपणे अॅप सेटिंग्जशी मॅप करा |
| गॅलरीतील सादरीकरण नाकारले गेले | जोडा `README.md`, `LICENSE`, आणि `metadata.template` |

---

## सारांश

- टेम्पलेट म्हणजे फक्त Git रिपॉझिटरी, ज्यात `azure.yaml`, `infra/`, आणि तुमचा कोड असतो.
- नावे, प्रदेश आणि ID यांसह प्रत्येक गोष्ट पॅरामीटराइज करा, म्हणजे ती कुठेही चालेल.
- संसाधनांना नेहमी याने टॅग करा `azd-env-name` जेणेकरून `azd down` काम करेल.
- प्रकाशित करण्यापूर्वी स्थानिक पातळीवर चाचणीसाठी वापरा `azd init --template <local-path>` .
- Awesome AZD मध्ये सादर करण्यासाठी मेटाडेटा आणि README जोडा.

---

## 🔗 नेव्हिगेशन

| दिशा | संसाधन |
|-----------|----------|
| **मागील** | [तैनाती मार्गदर्शक](deployment-guide.md) |
| **प्रकरणाचे मुख्य पृष्ठ** | [प्रकरण ४: कोड म्हणून पायाभूत सुविधा](README.md) |
| **पुढील प्रकरण** | [प्रकरण ५: मल्टी-एजंट सोल्यूशन्स](../chapter-05-multi-agent/README.md) |

## 📖 संबंधित संसाधने

- [संसाधनांची तरतूद](provisioning.md)
- [Awesome AZD गॅलरी](https://azure.github.io/awesome-azd/)
- [अधिकृत azd टेम्पलेट दस्तऐवज](https://learn.microsoft.com/azure/developer/azure-developer-cli/make-azd-compatible)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->