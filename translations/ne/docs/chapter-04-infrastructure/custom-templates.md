# आफ्नै azd टेम्प्लेट लेख्नुहोस्

**अध्याय नेभिगेसन:**
- **📚 पाठ्यक्रमको गृहपृष्ठ**: [AZD सुरुआतीहरूका लागि](../../README.md)
- **📖 हालको अध्याय**: अध्याय ४ - कोडका रूपमा पूर्वाधार र डिप्लोयमेन्ट
- **⬅️ अघिल्लो**: [डिप्लोयमेन्ट गाइड](deployment-guide.md)
- **🚀 अर्को अध्याय**: [अध्याय ५: बहु-एजेन्ट समाधानहरू](../chapter-05-multi-agent/README.md)

> यसका आधारमा समीक्षा गरिएको `azd 1.37.2` (नोभेम्बर २०२६). यो एउटा **आंशिक फाइलहरू समेटिएको लेखनसम्बन्धी चरणबद्ध मार्गदर्शिका हो**, पूर्ण टेम्प्लेट होइन: तपाईंले एप्लिकेसन कोड र `modules/web.bicep` यसको वातावरण, रजिस्ट्री, Container App, र आउटपुटहरू उपलब्ध गराउनुपर्छ। यस समीक्षामा Azure प्रावधान गर्ने काम गरिएको थिएन।

## परिचय

अहिलेसम्म तपाईंले *प्रयोग गर्नुभएको छ* टेम्प्लेटहरू `azd init --template <name>`. तर तपाईंको टोलीलाई मन पर्ने परियोजना संरचना भएपछि—जस्तै Cosmos DB र उपयुक्त निगरानीसहितको Container App—तपाईं त्यसलाई आफ्नै पुनःप्रयोग गर्न मिल्ने टेम्प्लेट बनाउन चाहनुहुन्छ। टेम्प्लेट भनेको azd ले पढ्न सक्ने, पूर्वानुमानयोग्य संरचना भएको Git रिपोजिटरी मात्र हो। यो पाठले तपाईंलाई सुरुदेखि टेम्प्लेट बनाउने, परीक्षण गर्ने र (वैकल्पिक रूपमा) समुदाय ग्यालरीमा प्रकाशित गर्ने तरिका देखाउँछ।

## सिकाइका लक्ष्यहरू

यो पाठको अन्त्यसम्ममा तपाईंले:
- कुन कुराले फोल्डरलाई "azd टेम्प्लेट" बनाउँछ भन्ने बुझ्नुहुनेछ
- आवश्यक फाइलहरू र फोल्डर संरचना थाहा पाउनुहुनेछ
- एउटा `azure.yaml` र `infra/` अरूले पुनःप्रयोग गर्न सक्ने थप्नुहुनेछ
- साझा गर्नुअघि आफ्नो टेम्प्लेट स्थानीय रूपमा परीक्षण गर्नुहुनेछ
- त्यसलाई प्रकाशित गरी (वैकल्पिक रूपमा) Awesome AZD मा पेस गर्नुहुनेछ

## सिकाइका उपलब्धिहरू

यो पाठ पूरा गरेपछि, तपाईंले:
- नयाँ टेम्प्लेट रिपोजिटरीको आधारभूत संरचना बनाउनुहुनेछ
- कुनै पनि सब्स्क्रिप्सनमा चल्ने गरी पूर्वाधारका प्यारामिटरहरू निर्धारण गर्नुहुनेछ
- टेम्प्लेटलाई `azd init` र `azd up`
- समुदाय ग्यालरीले माग्ने मेटाडेटा थप्नुहुनेछ

---

## टेम्प्लेट भनेको वास्तवमा के हो?

azd टेम्प्लेट भनेको **एउटा Git रिपोजिटरी** हो, जसमा कम्तीमा यी कुरा हुन्छन्:

| फाइल / फोल्डर | उद्देश्य | आवश्यक? |
|---------------|---------|-----------|
| `azure.yaml` | सेवाहरू, होस्टहरू र पूर्वाधार प्रदायकको विवरण दिन्छ | ✅ हो |
| `infra/` | Bicep वा Terraform का प्रावधान परिभाषाहरू | यो स्पष्ट IaC उदाहरणका लागि आवश्यक छ; उत्पन्न पूर्वाधार प्रयोग गर्ने परियोजनाहरूमा यसलाई छोड्न सकिन्छ |
| `src/` (वा तपाईंको कोड) | azd ले डिप्लोय गर्ने एप्लिकेसन कोड | स्रोत-आधारित सेवाहरूका लागि आवश्यक; सबै टेम्प्लेटमा एप्लिकेसन कोड हुँदैन |
| `README.md` | टेम्प्लेट कसरी प्रयोग गर्ने | ✅ दृढतापूर्वक सिफारिस गरिएको |
| `.azdo/` वा `.github/` | CI/CD पाइपलाइनका परिभाषाहरू | वैकल्पिक |
| `.devcontainer/` | पुनःउत्पादन गर्न मिल्ने विकास वातावरण | वैकल्पिक |
| `azure.yaml` `metadata` | टेम्प्लेटको पहिचान/टेलिमेट्रीसम्बन्धी जानकारी | सिफारिस गरिएको; Git रिपोजिटरी प्रकाशित गर्न यो आवश्यक छैन |

यसमा कुनै जादु छैन: जब तपाईं `azd init --template you/your-repo`चलाउनुहुन्छ, azd ले रिपो क्लोन गरेर पढ्छ `azure.yaml`.

---

## चरण १: रिपोजिटरीको आधारभूत संरचना बनाउनुहोस्

फोल्डर संरचना हातैले बनाउनुहोस् वा न्यूनतम टेम्प्लेटबाट सुरु गरेर सम्पादन गर्नुहोस्:

```bash
mkdir my-azd-template && cd my-azd-template
git init

# Create the standard layout
mkdir -p src infra
```

सामान्यतया तयार भएको संरचना यस्तो देखिन्छ:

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

## चरण २: लेख्नुहोस् `azure.yaml`

यो टेम्प्लेटको मुख्य भाग हो। यसले azd लाई के र कसरी डिप्लोय गर्ने भनेर बताउँछ:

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

> यो `metadata.template` फिल्डलाई ग्यालरीको टेलिमेट्रीले प्रयोगको सङ्ख्या गन्न प्रयोग गर्छ। यो परम्परा अपनाउनुहोस्: `name@version` परम्परा।

---

## चरण ३: पूर्वाधारका प्यारामिटरहरू निर्धारण गर्नुहोस्

एउटा *पुनःप्रयोग गर्न मिल्ने* टेम्प्लेटका लागि सबैभन्दा महत्त्वपूर्ण नियम: **नाम, क्षेत्र वा सब्स्क्रिप्सन-विशेष मानहरू कहिल्यै हार्डकोड नगर्नुहोस्.** प्यारामिटर र स्रोत टोकन ढाँचा प्रयोग गर्नुहोस्, ताकि एउटै टेम्प्लेट जोसुकैको सब्स्क्रिप्सनमा चलोस्।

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

यो टेम्प्लेटमैत्री बनाउन दुईवटा कुराले मद्दत गर्छन्:

1. **`azd-env-name` ट्याग** — azd ले वातावरणअनुसार स्रोतहरू ट्र्याक गर्न र हटाउन यसलाई प्रयोग गर्छ।
2. **`uniqueString(...)` स्रोत टोकन** — टकराव कम गर्न स्थिर ह्यास प्रत्यय बनाउँछ; यसले विश्वव्यापी रूपमा अद्वितीय हुने ग्यारेन्टी गर्दैन।

छुटेको `modules/web.bicep` स्वीकार गर्नुपर्छ `name`, `location`, र `tags`, Container Apps वातावरणको प्रावधान गर्नुपर्छ/रजिस्ट्री र एप तयार गरी एपमा `azd-service-name: web`ट्याग गर्नुपर्छ, र `uri`निर्यात गर्नुपर्छ। यसले रोजिएको बिल्डका लागि आवश्यक रजिस्ट्री मानहरू पनि उपलब्ध गराउनुपर्छ/डिप्लोय प्रवाह (उदाहरणका लागि `AZURE_CONTAINER_REGISTRY_ENDPOINT` रुट मोड्युलबाट). केवल एन्डपोइन्ट आउटपुटले सेवा खोज, एप्लिकेसन सेटिङ वा रजिस्ट्री प्रमाणीकरण जोड्दैन।

वातावरणबाट azd ले प्रविष्ट गर्ने मानहरू पढ्ने मिल्दो प्यारामिटर फाइल उपलब्ध गराउनुहोस्:

तलको सामग्री यस नामले सुरक्षित गर्नुहोस् `infra/main.parameters.json`:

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

azd ले `${AZURE_ENV_NAME}` र `${AZURE_LOCATION}` लाई हालको वातावरणबाट स्वतः प्रतिस्थापन गर्छ।

---

## चरण ४: आफ्नो टेम्प्लेट स्थानीय रूपमा परीक्षण गर्नुहोस्

साझा गर्नुअघि, सफा अवस्थाबाट टेम्प्लेट चल्ने प्रमाणित गर्नुहोस्।

**स्थानीय फोल्डरबाट परीक्षण गर्नुहोस्** (Git push गर्नुपर्दैन):

```bash
# From an empty directory, initialize using your local template path
mkdir /tmp/test-run && cd /tmp/test-run
azd init --template /path/to/my-azd-template .

# Provision + deploy end to end
azd auth login
azd up
```

**त्यसपछि स्रोतहरू हटाउने प्रक्रिया परीक्षण गर्नुहोस्**—राम्रो टेम्प्लेटले सबै कुरा पूर्ण रूपमा हटाउँछ:

```bash
azd down --force --purge
```

यदि `azd down` ले स्रोतहरू बाँकी राख्छ भने, वातावरणको/स्रोत समूह पत्ता लगाउने प्रक्रिया, बाह्य/साझा स्रोतहरू, अनुमतिहरू, लकहरू र पर्ज सुरक्षा जाँच गर्नुहोस्। `--purge` ले स्थानीय `.azure/` अवस्था मेटाउँदैन।

> **सुझाव:** सबै छुटेका फाइलहरू उपलब्ध गराएपछि, पहिले `azd provision --preview` चलाउनुहोस्। पूर्वावलोकन गर्नुअघि हुकहरू जाँच गर्नुहोस्, किनकि तिनले प्रभाव पार्ने आदेशहरू चलाउन सक्छन्। पूर्वावलोकन लागतको अनुमान होइन र प्रावधान सफल हुने ग्यारेन्टी पनि होइन।

---

## चरण ५: टेम्प्लेट प्रकाशित गर्नुहोस्

रिपोजिटरी GitHub मा पुश गर्नुहोस् (अरूले प्रयोग गरून् भन्ने चाहनुहुन्छ भने सार्वजनिक गर्नुहोस्):

```bash
# Return to the SOURCE template folder, not /tmp/test-run.
# Review .gitignore and staged content; never commit .azure/ or secrets.
git add azure.yaml infra src README.md .gitignore
git commit -m "Add reusable azd template"
gh repo create my-azd-template --public --source=. --push
```

अब जो कोहीले यसलाई प्रयोग गर्न सक्छ:

```bash
azd init --template your-github-username/my-azd-template .
```

---

## चरण ६ (वैकल्पिक): Awesome AZD मा पेस गर्नुहोस्

यो [Awesome AZD ग्यालरी](https://azure.github.io/awesome-azd/) मा समुदायका टेम्प्लेटहरू सूचीबद्ध छन्। सूचीमा पर्न तपाईंको रिपोमा यी कुरा हुनुपर्छ:

- ✅ स्पष्ट `README.md` आवश्यकतापूर्वका कुरा, आर्किटेक्चर चित्र र लागतसम्बन्धी टिप्पणीसहित
- ✅ काम गर्ने `azure.yaml` सहित `metadata.template`
- ✅ नयाँ सब्स्क्रिप्सनमा सजिलै प्रावधान हुने पूर्वाधार
- ✅ एउटा `LICENSE` फाइल
- ✅ (सिफारिस गरिएको) एक क्लिकमा Codespaces प्रयोग गर्नका लागि `.devcontainer/` भएको

योगदानसम्बन्धी गाइड पालना गर्दै ग्यालरीको डेटा फाइलमा आफ्नो टेम्प्लेट थप्ने पुल रिक्वेस्ट खोलेर पेस गर्नुहोस्। गाइड यहाँ छ: [Awesome AZD रिपोजिटरी](https://github.com/Azure/awesome-azd).

---

## सामान्य समस्याहरू

| समस्या | समाधान |
|---------|-----|
| हार्डकोड गरिएका स्रोतका नामहरू | प्रयोग गर्नुहोस् `uniqueString()` स्रोत टोकन |
| `azd down` ले स्रोतहरू बाँकी राख्छ | हरेक स्रोतमा ट्याग गर्नुहोस् (वा स्रोत समूहमा) सहित `azd-env-name` |
| टेम्प्लेट तपाईंकहाँ चल्छ, अरूका लागि चल्दैन | सब्स्क्रिप्सन ID, टेनन्ट ID र क्षेत्रसम्बन्धी पूर्वधारणा हटाउनुहोस् |
| आउटपुटहरू एपमा जोडिएका छैनन् | मिलाउनुहोस् `azd-service-name`/`resourceName` डिप्लोयमेन्टका लागि र आउटपुटहरूलाई एप सेटिङमा स्पष्ट रूपमा म्याप गर्नुहोस् |
| ग्यालरीमा पेस गरिएको सामग्री अस्वीकृत भयो | थप्नुहोस् `README.md`, `LICENSE`, र `metadata.template` |

---

## सारांश

- टेम्प्लेट भनेको Git रिपो मात्र हो, जसमा `azure.yaml`, `infra/`र तपाईंको कोड हुन्छ।
- नाम, क्षेत्र र ID लगायत सबै कुराका प्यारामिटरहरू निर्धारण गर्नुहोस्—ताकि यो जहाँसुकै चलोस्।
- स्रोतहरूमा सधैँ ट्याग गर्नुहोस् `azd-env-name` ताकि `azd down` काम गरोस्।
- प्रकाशित गर्नुअघि स्थानीय रूपमा परीक्षण गर्नुहोस् `azd init --template <local-path>` ।
- Awesome AZD मा पेस गर्न मेटाडेटा र README थप्नुहोस्।

---

## 🔗 नेभिगेसन

| दिशा | स्रोत |
|-----------|----------|
| **अघिल्लो** | [डिप्लोयमेन्ट गाइड](deployment-guide.md) |
| **अध्यायको गृहपृष्ठ** | [अध्याय ४: कोडका रूपमा पूर्वाधार](README.md) |
| **अर्को अध्याय** | [अध्याय ५: बहु-एजेन्ट समाधानहरू](../chapter-05-multi-agent/README.md) |

## 📖 सम्बन्धित स्रोतहरू

- [स्रोतहरूको प्रावधान](provisioning.md)
- [Awesome AZD ग्यालरी](https://azure.github.io/awesome-azd/)
- [azd टेम्प्लेटका आधिकारिक दस्तावेजहरू](https://learn.microsoft.com/azure/developer/azure-developer-cli/make-azd-compatible)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->