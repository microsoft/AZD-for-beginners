# 4&#46; टेम्पलेट कॉन्फ़िगर करें

> [!TIP]
> **इस मॉड्यूल के अंत तक, आप यह कर सकेंगे:**

    - [ ] Explain the purpose and structure of `azure.yaml`
    - [ ] Distinguish application services, infrastructure parameters, and lifecycle hooks
    - [ ] Configure the selected environment using inputs supported by the template
    - [ ] **Lab 4:** Review a configuration change before provisioning it

---

## 1&#46; वास्तविक टेम्पलेट से शुरुआत करें

खोलें [`azure.yaml` Get Started with AI Agents में](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/azure.yaml) उस रिपॉज़िटरी में जिसे आपने आरंभ किया है। अपस्ट्रीम टेम्पलेट इस कार्यशाला से स्वतंत्र रूप से बदल सकता है। निम्नलिखित **&#42;&#42;अंश&#42;&#42;** 4 नवंबर, 2026 को जाँचा गया था; यह पूरी फ़ाइल का विकल्प नहीं है&#58;

```yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json
name: azd-get-started-with-ai-agents
metadata:
  template: azd-get-started-with-ai-agents@2.5.0
requiredVersions:
  azd: ">=1.14.0"
services:
  api_and_frontend:
    project: ./src
    language: py
    host: containerapp
    docker:
      image: api_and_frontend
      remoteBuild: true
```

- `name` AZD प्रोजेक्ट की पहचान करता है; `metadata.template` टेम्पलेट संस्करण दर्ज करता है।
- `requiredVersions.azd` टेम्पलेट की न्यूनतम आवश्यकता है, यह पुराने CLI पर बने रहने की सिफ़ारिश नहीं है। AZD की वर्तमान समर्थित रिलीज़ का उपयोग करें।
- `services` एप्लिकेशन डिप्लॉयमेंट के लक्ष्य तय करता है। यह टेम्पलेट अपने Python API और फ़्रंटएंड को एक Container Apps सेवा के रूप में डिप्लॉय करता है।
- `project` के सापेक्ष है `azure.yaml`.
- `remoteBuild` रिमोट कंटेनर बिल्ड का अनुरोध करता है। आपकी पहचान के पास अब भी आवश्यक Azure अनुमतियाँ होनी चाहिए।

टेम्पलेट की Bicep फ़ाइलें `infra/`में, न कि `services` की सूची मात्र, Microsoft Foundry, मॉडल डिप्लॉयमेंट, स्टोरेज और वैकल्पिक AI Search जैसे संसाधन घोषित करती हैं।

## 2&#46; लाइफ़सायकल हुक समझें

जाँचें `hooks` अनुभाग और उसके संदर्भित स्क्रिप्ट को टेम्पलेट चलाने से पहले। समीक्षा किए गए संस्करण में ये शामिल हैं&#58;

| हुक | उद्देश्य | महत्वपूर्ण व्यवहार |
|------|---------|--------------------|
| `preup` | से पहले टेम्पलेट के परिवेश इनपुट सत्यापित करें `up` वर्कफ़्लो | प्लेटफ़ॉर्म&#45;विशिष्ट शेल स्क्रिप्ट विफलता पर वर्कफ़्लो रोक सकती हैं |
| `postdeploy` | एप्लिकेशन डिप्लॉयमेंट के बाद टेम्पलेट&#45;विशिष्ट सेटअप चलाएँ | जाँचें `continueOnError` और स्क्रिप्ट का आउटपुट; सफल डिप्लॉयमेंट से यह साबित नहीं होता कि सेटअप के हर कार्य में सफलता मिली |

इस संस्करण में **&#42;&#42;नहीं&#42;&#42;** पुराना `postprovision` / `write_env` हुक शामिल है, जो कार्यशाला की पुरानी सामग्री में दिखाया गया है। उन स्क्रिप्ट के हुक संदर्भ कॉपी न करें जो अब मौजूद नहीं हैं।

हुक कुंजियाँ लाइफ़सायकल ईवेंट चुनती हैं; `posix` और `windows` प्लेटफ़ॉर्म कार्यान्वयन चुनते हैं। `shell`, `run`, `interactive`, और `continueOnError` निष्पादन नियंत्रित करते हैं। ये आपकी अनुमतियों के साथ चलने वाली स्क्रिप्ट हैं, इसलिए इनकी समीक्षा वैसे ही करें जैसे आप एप्लिकेशन कोड की करते हैं।

पूरे लाइफ़सायकल के लिए देखें [AZD hooks दस्तावेज़](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility) पूरे लाइफ़सायकल के लिए।

## 3&#46; परिवेश इनपुट को इन्फ़्रास्ट्रक्चर तक ट्रेस करें

इन कमांड को आरंभ किए गए नमूना रिपॉज़िटरी से चलाएँ&#58;

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

जाँचें `infra/main.parameters.json` यह देखने के लिए कि टेम्पलेट वास्तव में कौन से परिवेश चर उपयोग करता है। किसी मनमाने नाम को `azd env set` के साथ सेट करने से Azure संसाधन अपने&#45;आप नहीं बदलता।

समीक्षा किए गए डिफ़ॉल्ट में शामिल हैं&#58;

| इनपुट | डिफ़ॉल्ट / उद्देश्य |
|-------|-------------------|
| `AZURE_AI_AGENT_MODEL_NAME` | `gpt-5-mini` |
| `AZURE_AI_AGENT_MODEL_VERSION` | `2025-08-07` |
| `AZURE_AI_AGENT_DEPLOYMENT_SKU` | `GlobalStandard` |
| `AZURE_AI_AGENT_DEPLOYMENT_CAPACITY` | `80`; कोटा इकाइयाँ मॉडल और डिप्लॉयमेंट प्रकार पर निर्भर करती हैं |
| `AZURE_AI_EMBED_MODEL_NAME` | `text-embedding-3-small` |
| `AZURE_AI_EMBED_DIMENSIONS` | `1536` |
| `USE_APPLICATION_INSIGHTS` | `true` |
| `USE_AZURE_AI_SEARCH_SERVICE` | `false` |
| `ENABLE_AZURE_MONITOR_TRACING` | `false` |
| `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` | `false`; डेटा प्रबंधन की समीक्षा होने तक अक्षम रखें |

ये इस नमूने के विशिष्ट इनपुट हैं, वैश्विक AZD सेटिंग्स नहीं। जाँचें [मॉडल और क्षेत्र के समर्थन का दस्तावेज़](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support) और मॉडल, SKU, क्षमता या स्थान चुनने से पहले अपनी सदस्यता का कोटा। क्षमता की हर इकाई को 1,000 टोकन प्रति मिनट न समझें।

कोई दूसरा चैट मॉडल चुनने के लिए, उसके संगत **नाम, संस्करण, फ़ॉर्मैट, SKU और क्षमता को एक साथ अपडेट करें**, के अनुसार [नमूने की अनुकूलन मार्गदर्शिका](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md)। केवल नाम बदलने से असंगत संस्करण या डिप्लॉयमेंट प्रकार रह सकता है।

## 4&#46; लैब&#58; वैकल्पिक खोज और ट्रेसिंग सक्षम करें

> [!WARNING]
> **ये सेटिंग बिल योग्य संसाधन जोड़ सकती हैं**

    Check the planned resources and current Azure prices first. Provisioning preview is not a cost estimator. Enabling search does not create your custom document index or ingest a product catalog automatically.

```bash
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd env set USE_APPLICATION_INSIGHTS true
azd env set ENABLE_AZURE_MONITOR_TRACING true

# Inspect the infrastructure changes and any configured preview hooks
azd provision --preview

# Apply the resource changes and deploy the application
azd up
```

इन्फ़्रास्ट्रक्चर में बदलावों के लिए प्रोविज़निंग आवश्यक है; `azd deploy` केवल एप्लिकेशन सेवाएँ डिप्लॉय करता है। खोज अनुक्रमण और समर्थित पुनर्प्राप्ति विकल्पों के लिए, इस मार्गदर्शिका का पालन करें [AI Search मार्गदर्शिका](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md)। निगरानी के लिए, इस मार्गदर्शिका का पालन करें [ऑब्ज़र्वेबिलिटी मार्गदर्शिका](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md).

प्रॉम्प्ट/प्रतिक्रिया सामग्री कैप्चरिंग को वास्तविक ग्राहक डेटा पर तब तक सक्षम न करें जब तक आवश्यक सहमति, एक्सेस नियंत्रण, रिटेंशन नीति और संवेदनशील जानकारी हटाने की व्यवस्था न हो।

## 5&#46; मौजूदा संसाधन और CI/CD

Foundry प्रोजेक्ट का पुनः उपयोग करने के लिए, नमूने के [मौजूदा संसाधन संबंधी निर्देशों](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md#use-existing-resources)का पालन करें। सेटिंग `AZURE_EXISTING_AIPROJECT_RESOURCE_ID` डिप्लॉयमेंट पथ बदलती है; उस स्थिति में, टेम्पलेट आपके लिए Application Insights या AI Search नहीं बनाता। निर्भरताओं, भूमिका असाइनमेंट और मॉडल डिप्लॉयमेंट को स्पष्ट रूप से सत्यापित करें।

का `pipeline.variables` अनुभाग जनरेटेड पाइपलाइन को दिए गए मान नियंत्रित करता है; यह सीक्रेट स्टोर नहीं है और Azure संसाधन नहीं बनाता। ऐप में managed identity और CI के लिए OIDC को प्राथमिकता दें//CD। AZD परिवेश फ़ाइलें सादा&#45;पाठ होती हैं और उन्हें कमिट नहीं करना चाहिए।

AZD किसी विश्वसनीय, स्थानीय रूप से तैयार dotenv फ़ाइल को आयात करने का समर्थन करता है&#58;

```bash
azd env set --file .env
```

आयात करने से पहले उस फ़ाइल की समीक्षा करें, और साझा टर्मिनल या CI लॉग में सीक्रेट वाली परिवेश फ़ाइलें प्रिंट न करें।

## 6&#46; अपनी समझ जाँचें

- कौन&#45;सी `azure.yaml` सेवा एप्लिकेशन डिप्लॉय करती है?
- आपने जो प्रत्येक मान बदला, उसे कौन&#45;सा इन्फ़्रास्ट्रक्चर पैरामीटर उपयोग करता है?
- किन बदलावों के लिए केवल डिप्लॉयमेंट नहीं, प्रोविज़निंग की आवश्यकता है?
- क्या चुना गया क्षेत्र और सदस्यता मॉडल तथा कोटे का समर्थन करते हैं?
- क्या सभी सेटअप हुक सफल हुए, और क्या आप डिप्लॉय किए गए एप्लिकेशन के व्यवहार को सत्यापित कर सकते हैं?

आगे बढ़ें&#58; [टेम्पलेट को अनुकूलित करें](5-Customize-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->