# ४. टेम्पलेट कॉन्फिगर करा

> [!TIP]
> **हे मॉड्यूल पूर्ण केल्यावर तुम्ही हे करू शकाल:**

    - [ ] Explain the purpose and structure of `azure.yaml`
    - [ ] Distinguish application services, infrastructure parameters, and lifecycle hooks
    - [ ] Configure the selected environment using inputs supported by the template
    - [ ] **Lab 4:** Review a configuration change before provisioning it

---

## १. प्रत्यक्ष टेम्पलेटपासून सुरुवात करा

उघडा [`azure.yaml` AI Agents सह सुरुवात करा येथे](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/azure.yaml) तुम्ही आरंभ केलेल्या रेपॉझिटरीमध्ये. अपस्ट्रीम टेम्पलेट या कार्यशाळेपासून स्वतंत्रपणे बदलू शकते. पुढील **उतारा** ४ नोव्हेंबर २०२६ रोजी तपासला होता; तो संपूर्ण फाइलचा पर्याय नाही:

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

- `name` AZD प्रकल्प ओळखतो; `metadata.template` टेम्पलेटची आवृत्ती नोंदवतो.
- `requiredVersions.azd` ही टेम्पलेटची किमान आवृत्ती आहे; जुन्या CLI आवृत्तीवरच राहण्याची शिफारस नाही. सध्या समर्थित AZD आवृत्ती वापरा.
- `services` ॲप्लिकेशनच्या डिप्लॉयमेंट लक्ष्यांची व्याख्या करतो. हे टेम्पलेट त्याचा Python API आणि फ्रंटएंड एकाच Container Apps सेवेत डिप्लॉय करते.
- `project` च्या सापेक्ष आहे `azure.yaml`.
- `remoteBuild` दूरस्थ कंटेनर बिल्डची विनंती करतो. तुमच्या ओळखीकडे आवश्यक Azure परवानग्या तरीही असणे गरजेचे आहे.

टेम्पलेटच्या Bicep फाइल्स `infra/`मधील, फक्त `services` यादीतच नव्हे, Microsoft Foundry, मॉडेल डिप्लॉयमेंट, स्टोरेज आणि पर्यायी AI Search यांसारखी संसाधने घोषित करतात.

## २. जीवनचक्र हुक समजून घ्या

तपासा `hooks` विभाग आणि टेम्पलेट चालवण्यापूर्वी त्यात संदर्भ दिलेल्या स्क्रिप्ट्स. तपासलेल्या आवृत्तीत हे समाविष्ट आहे:

| हुक | उद्देश | महत्त्वाचे वर्तन |
|------|---------|--------------------|
| `preup` | पूर्वतयारी वर्कफ्लोपूर्वी टेम्पलेटच्या पर्यावरणीय इनपुटची पडताळणी करा `up` वर्कफ्लो | प्लॅटफॉर्मनुसार वेगळ्या शेल स्क्रिप्ट्स अयशस्वी झाल्यास वर्कफ्लो थांबवू शकतात |
| `postdeploy` | ॲप्लिकेशन डिप्लॉय केल्यानंतर टेम्पलेट-विशिष्ट सेटअप चालवा | तपासा `continueOnError` आणि स्क्रिप्टचे आउटपुट; यशस्वी डिप्लॉयमेंट म्हणजे प्रत्येक सेटअप कार्य यशस्वी झाले याचा पुरावा नाही |

या आवृत्तीत **नाही** जुना `postprovision` / `write_env` हुक नाही, जो पूर्वीच्या कार्यशाळेच्या सामग्रीत दाखवला होता. आता अस्तित्वात नसलेल्या स्क्रिप्ट्सचे हुक संदर्भ कॉपी करू नका.

हुकच्या की जीवनचक्रातील इव्हेंट निवडतात; `posix` आणि `windows` प्लॅटफॉर्मनुसार अंमलबजावणी निवडतात. `shell`, `run`, `interactive`, आणि `continueOnError` अंमलबजावणी नियंत्रित करतात. ही तुमच्या परवानग्यांसह चालणारी स्क्रिप्ट्स आहेत, त्यामुळे ॲप्लिकेशन कोडप्रमाणेच त्यांचे पुनरावलोकन करा.

पहा [AZD hooks दस्तऐवजीकरण](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility) संपूर्ण जीवनचक्रासाठी.

## ३. पर्यावरणीय इनपुटचा पायाभूत सुविधांपर्यंत मागोवा घ्या

आरंभ केलेल्या नमुना रेपॉझिटरीतून या कमांड्स चालवा:

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

तपासा `infra/main.parameters.json` टेम्पलेट प्रत्यक्षात कोणते पर्यावरणीय चल वापरते हे पाहण्यासाठी. मनमानी नाव सेट केल्याने `azd env set` Azure संसाधन आपोआप बदलत नाही.

तपासलेल्या डीफॉल्टमध्ये हे समाविष्ट आहे:

| इनपुट | डीफॉल्ट / उद्देश |
|-------|-------------------|
| `AZURE_AI_AGENT_MODEL_NAME` | `gpt-5-mini` |
| `AZURE_AI_AGENT_MODEL_VERSION` | `2025-08-07` |
| `AZURE_AI_AGENT_DEPLOYMENT_SKU` | `GlobalStandard` |
| `AZURE_AI_AGENT_DEPLOYMENT_CAPACITY` | `80`; कोटा युनिट्स मॉडेल आणि डिप्लॉयमेंट प्रकारावर अवलंबून असतात |
| `AZURE_AI_EMBED_MODEL_NAME` | `text-embedding-3-small` |
| `AZURE_AI_EMBED_DIMENSIONS` | `1536` |
| `USE_APPLICATION_INSIGHTS` | `true` |
| `USE_AZURE_AI_SEARCH_SERVICE` | `false` |
| `ENABLE_AZURE_MONITOR_TRACING` | `false` |
| `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` | `false`; डेटा हाताळणीचे पुनरावलोकन होईपर्यंत अक्षम ठेवा |

हे नमुन्यापुरते विशिष्ट इनपुट आहेत, जागतिक AZD सेटिंग्ज नाहीत. तपासा [मॉडेल आणि प्रदेश समर्थन दस्तऐवजीकरण](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support) आणि मॉडेल, SKU, क्षमता किंवा स्थान निवडण्यापूर्वी तुमच्या सबस्क्रिप्शनचा कोटा तपासा. प्रत्येक क्षमता युनिटचा अर्थ १,००० टोकन प्रति मिनिट असा लावू नका.

वेगळे चॅट मॉडेल निवडण्यासाठी, त्याच्याशी सुसंगत **नाव, आवृत्ती, स्वरूप, SKU आणि क्षमता एकत्र अद्ययावत करा**, अनुसरून [नमुन्याच्या सानुकूलन मार्गदर्शकाचे](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md). फक्त नाव बदलल्यास विसंगत आवृत्ती किंवा डिप्लॉयमेंट प्रकार राहू शकतो.

## ४. प्रयोगशाळा: पर्यायी शोध आणि ट्रेसिंग सुरू करा

> [!WARNING]
> **या सेटिंग्जमुळे बिल आकारले जाणारी संसाधने जोडली जाऊ शकतात**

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

पायाभूत सुविधांमधील बदलांसाठी प्रोव्हिजनिंग आवश्यक आहे; `azd deploy` फक्त ॲप्लिकेशन सेवा डिप्लॉय करते. शोध अनुक्रमणिका आणि समर्थित रिट्रीव्हल पर्यायांसाठी, हे अनुसरा [AI Search मार्गदर्शक](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md). मॉनिटरिंगसाठी, हे अनुसरा [ऑब्झर्व्हेबिलिटी मार्गदर्शक](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md).

प्रॉम्प्ट/आवश्यक संमती, प्रवेश नियंत्रणे, डेटा ठेवण्याचे धोरण आणि संवेदनशील माहिती लपवण्याची प्रक्रिया नसताना वास्तविक ग्राहक डेटासाठी प्रतिसादातील मजकूर कॅप्चर सुरू करू नका.

## ५. विद्यमान संसाधने आणि CI/CD

Foundry प्रकल्प पुन्हा वापरण्यासाठी, नमुन्याच्या [विद्यमान संसाधनांसाठीच्या सूचना](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md#use-existing-resources)अनुसरा. सेटिंग `AZURE_EXISTING_AIPROJECT_RESOURCE_ID` डिप्लॉयमेंटचा मार्ग बदलते; या परिस्थितीत टेम्पलेट तुमच्यासाठी Application Insights किंवा AI Search तयार करत नाही. अवलंबित्वे, भूमिका असाइनमेंट आणि मॉडेल डिप्लॉयमेंट्स स्पष्टपणे पडताळा.

हा `pipeline.variables` विभाग तयार केलेल्या पाइपलाइनला दिली जाणारी मूल्ये नियंत्रित करतो; तो सिक्रेट्स साठवण्याची जागा नाही आणि Azure संसाधने तयार करत नाही. ॲपमध्ये managed identity आणि CI/CD साठी OIDC वापरा. AZD पर्यावरणीय फाइल्स साध्या मजकुरात असतात आणि त्या कमिट करू नयेत.

AZD विश्वासार्ह, स्थानिक पातळीवर तयार केलेली dotenv फाइल इम्पोर्ट करण्यास समर्थन देते:

```bash
azd env set --file .env
```

इम्पोर्ट करण्यापूर्वी त्या फाइलचे पुनरावलोकन करा; आणि सिक्रेट्स असलेल्या पर्यावरणीय फाइल्स सामायिक टर्मिनलमध्ये किंवा CI लॉगमध्ये छापू नका.

## ६. तुमचे आकलन तपासा

- कोणती `azure.yaml` सेवा ॲप्लिकेशन डिप्लॉय करते?
- तुम्ही बदललेल्या प्रत्येक मूल्याचा वापर कोणता पायाभूत सुविधा पॅरामीटर करतो?
- कोणत्या बदलांसाठी केवळ डिप्लॉयमेंट नव्हे, तर प्रोव्हिजनिंग आवश्यक आहे?
- निवडलेला प्रदेश आणि सबस्क्रिप्शन मॉडेल व कोट्याला समर्थन देतात का?
- सर्व सेटअप हुक यशस्वी झाले का, आणि डिप्लॉय केलेल्या ॲप्लिकेशनचे वर्तन तुम्ही पडताळू शकता का?

पुढे जा: [टेम्पलेट सानुकूलित करा](5-Customize-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->