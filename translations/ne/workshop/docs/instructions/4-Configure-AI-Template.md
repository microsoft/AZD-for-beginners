# ४. टेम्प्लेट कन्फिगर गर्नुहोस्

> [!TIP]
> **यो मोड्युलको अन्त्यसम्ममा, तपाईंले यी काम गर्न सक्नुहुनेछ:**

    - [ ] Explain the purpose and structure of `azure.yaml`
    - [ ] Distinguish application services, infrastructure parameters, and lifecycle hooks
    - [ ] Configure the selected environment using inputs supported by the template
    - [ ] **Lab 4:** Review a configuration change before provisioning it

---

## १. वास्तविक टेम्प्लेटबाट सुरु गर्नुहोस्

खोल्नुहोस् [`azure.yaml` Get Started with AI Agents मा रहेको](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/azure.yaml) तपाईंले प्रारम्भ गर्नुभएको रिपोजिटरीमा। अपस्ट्रिम टेम्प्लेट यो कार्यशालाभन्दा स्वतन्त्र रूपमा परिवर्तन हुन सक्छ। निम्न **अंश** नोभेम्बर ४, २०२६ मा जाँच गरिएको हो; यो पूरा फाइलको विकल्प होइन:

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

- `name` ले AZD परियोजना पहिचान गर्छ; `metadata.template` ले टेम्प्लेटको संस्करण रेकर्ड गर्छ।
- `requiredVersions.azd` टेम्प्लेटको न्यूनतम संस्करण तोक्छ, पुरानो CLI मै रहन सिफारिस गर्दैन। हाल समर्थित AZD संस्करण प्रयोग गर्नुहोस्।
- `services` ले अनुप्रयोग डिप्लोयमेन्ट लक्ष्यहरू परिभाषित गर्छ। यो टेम्प्लेटले यसको Python API र फ्रन्टएन्डलाई एउटै Container Apps सेवाका रूपमा डिप्लोय गर्छ।
- `project` को सापेक्ष हो `azure.yaml`.
- `remoteBuild` ले रिमोट कन्टेनर बिल्ड अनुरोध गर्छ। तपाईंको पहिचानसँग अझै पनि आवश्यक Azure अनुमतिहरू हुनुपर्छ।

टेम्प्लेटका Bicep फाइलहरूले `infra/`मा रहेका स्रोतहरू घोषणा गर्छन्, `services` सूचीले मात्र होइन; जस्तै Microsoft Foundry, मोडेल डिप्लोयमेन्ट, भण्डारण र ऐच्छिक AI Search।

## २. जीवनचक्र हुकहरू बुझ्नुहोस्

जाँच्नुहोस् `hooks` खण्ड र यसमा उल्लेख गरिएका स्क्रिप्टहरू टेम्प्लेट चलाउनुअघि। समीक्षा गरिएको संस्करणमा यी छन्:

| हुक | उद्देश्य | महत्त्वपूर्ण व्यवहार |
|------|---------|--------------------|
| `preup` | भन्दा अघि टेम्प्लेटको वातावरणसम्बन्धी इनपुटहरू मान्य गर्नुहोस् `up` कार्यप्रवाह | प्लेटफर्मअनुसारका शेल स्क्रिप्टहरू असफल भएमा कार्यप्रवाह रोक्न सक्छन् |
| `postdeploy` | अनुप्रयोग डिप्लोयमेन्टपछि टेम्प्लेट-विशिष्ट सेटअप चलाउनुहोस् | जाँच्नुहोस् `continueOnError` र स्क्रिप्टको आउटपुट; सफल डिप्लोयमेन्टले सबै सेटअप कार्य सफल भए भन्ने प्रमाणित गर्दैन |

यो संस्करणमा **छैन** पहिलेको `postprovision` / `write_env` कार्यशाला सामग्रीमा देखाइएको हुक। अब नभएका स्क्रिप्टका हुक सन्दर्भहरू नक्कल नगर्नुहोस्।

हुकका कुञ्जीहरूले जीवनचक्रका घटनाहरू छान्छन्; `posix` र `windows` ले प्लेटफर्मका कार्यान्वयनहरू छान्छन्। `shell`, `run`, `interactive`, र `continueOnError` ले कार्यान्वयन नियन्त्रण गर्छन्। यी तपाईंका अनुमतिहरू प्रयोग गर्ने कार्यान्वयनयोग्य स्क्रिप्टहरू हुन्, त्यसैले अनुप्रयोगको कोड जस्तै यिनलाई पनि समीक्षा गर्नुहोस्।

पूरा जीवनचक्रका लागि [AZD हुकसम्बन्धी कागजात](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility) हेर्नुहोस्।

## ३. वातावरणीय इनपुटहरूलाई पूर्वाधारसम्म पछ्याउनुहोस्

प्रारम्भ गरिएको नमुना रिपोजिटरीबाट यी आदेशहरू चलाउनुहोस्:

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

जाँच्नुहोस् `infra/main.parameters.json` टेम्प्लेटले वास्तवमा कुन वातावरणीय चरहरू प्रयोग गर्छ भनेर हेर्न। कुनै मनपरी नाम सेट गर्दा `azd env set` Azure को स्रोतसाधन स्वतः परिवर्तन हुँदैन।

समीक्षा गरिएका पूर्वनिर्धारित मानहरूमा यी समावेश छन्:

| इनपुट | पूर्वनिर्धारित / उद्देश्य |
|-------|-------------------|
| `AZURE_AI_AGENT_MODEL_NAME` | `gpt-5-mini` |
| `AZURE_AI_AGENT_MODEL_VERSION` | `2025-08-07` |
| `AZURE_AI_AGENT_DEPLOYMENT_SKU` | `GlobalStandard` |
| `AZURE_AI_AGENT_DEPLOYMENT_CAPACITY` | `80`; कोटा एकाइहरू मोडेल र डिप्लोयमेन्टको प्रकारमा निर्भर गर्छन् |
| `AZURE_AI_EMBED_MODEL_NAME` | `text-embedding-3-small` |
| `AZURE_AI_EMBED_DIMENSIONS` | `1536` |
| `USE_APPLICATION_INSIGHTS` | `true` |
| `USE_AZURE_AI_SEARCH_SERVICE` | `false` |
| `ENABLE_AZURE_MONITOR_TRACING` | `false` |
| `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` | `false`; डेटा व्यवस्थापनको समीक्षा नगरेसम्म निष्क्रिय राख्नुहोस् |

यी नमुना-विशिष्ट इनपुटहरू हुन्, AZD का विश्वव्यापी सेटिङहरू होइनन्। जाँच्नुहोस् [मोडेल र क्षेत्रको समर्थनसम्बन्धी कागजात](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support) र मोडेल, SKU, क्षमता वा स्थान छनोट गर्नुअघि आफ्नो सब्स्क्रिप्सनको कोटा पनि जाँच्नुहोस्। क्षमताको प्रत्येक एकाइलाई प्रति मिनेट १,००० टोकन भनेर नबुझ्नुहोस्।

अर्को च्याट मोडेल छनोट गर्न, यसका अनुकूल **नाम, संस्करण, फर्म्याट, SKU र क्षमता सबै एकैसाथ अद्यावधिक गर्नुहोस्**, अनुसार [नमुनाको अनुकूलन मार्गदर्शिका](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md)। नाम मात्र परिवर्तन गर्दा नमिल्ने संस्करण वा डिप्लोयमेन्ट प्रकार रहन सक्छ।

## ४. प्रयोगशाला: ऐच्छिक खोज र ट्रेसिङ सक्षम गर्नुहोस्

> [!WARNING]
> **यी सेटिङहरूले बिल लाग्ने स्रोतसाधन थप्न सक्छन्**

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

पूर्वाधार परिवर्तन गर्न प्रोभिजनिङ आवश्यक हुन्छ; `azd deploy` ले अनुप्रयोग सेवाहरू मात्र डिप्लोय गर्छ। खोज अनुक्रमणिका र समर्थित पुनःप्राप्ति विकल्पहरूका लागि यो पालना गर्नुहोस् [AI Search मार्गदर्शिका](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md)। अनुगमनका लागि यो पालना गर्नुहोस् [अवलोकनीयता मार्गदर्शिका](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md).

वास्तविक ग्राहकको डेटामा आवश्यक सहमति, पहुँच नियन्त्रण, डेटा राख्ने नीति र संवेदनशील जानकारी हटाउने प्रक्रिया नभएसम्म प्रम्प्ट/प्रतिक्रिया सामग्री सङ्कलन सक्षम नगर्नुहोस्।

## ५. विद्यमान स्रोतसाधन र CI/CD

Foundry परियोजना पुनःप्रयोग गर्न नमुनाका यी निर्देशनहरू पालना गर्नुहोस् [विद्यमान स्रोतसाधनसम्बन्धी निर्देशनहरू](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md#use-existing-resources)सेट गर्दा `AZURE_EXISTING_AIPROJECT_RESOURCE_ID` डिप्लोयमेन्टको मार्ग परिवर्तन हुन्छ; यस्तो अवस्थामा टेम्प्लेटले तपाईंका लागि Application Insights वा AI Search सिर्जना गर्दैन। निर्भरताहरू, भूमिका असाइनमेन्टहरू र मोडेल डिप्लोयमेन्टहरू स्पष्ट रूपमा जाँच्नुहोस्।

खण्डले `pipeline.variables` तयार गरिएको पाइपलाइनमा पठाइने मानहरू नियन्त्रण गर्छ; यो गोप्य जानकारी राख्ने भण्डार होइन र यसले Azure स्रोतसाधन सिर्जना गर्दैन। अनुप्रयोगमा managed identity र CI/CD का लागि OIDC प्रयोग गर्नुहोस्। AZD वातावरणीय फाइलहरू सादा पाठमा हुन्छन् र तिनलाई कमिट गर्नु हुँदैन।

AZD ले विश्वासिलो, स्थानीय रूपमा तयार गरिएको dotenv फाइल आयात गर्न समर्थन गर्छ:

```bash
azd env set --file .env
```

आयात गर्नुअघि त्यो फाइल समीक्षा गर्नुहोस्, र साझा टर्मिनल वा CI लगहरूमा गोप्य जानकारी भएका वातावरणीय फाइलहरू नदेखाउनुहोस्।

## ६. आफ्नो बुझाइ जाँच्नुहोस्

- कुन `azure.yaml` सेवाले अनुप्रयोग डिप्लोय गर्छ?
- तपाईंले परिवर्तन गरेको प्रत्येक मान कुन पूर्वाधार प्यारामिटरले लिन्छ?
- कुन परिवर्तनका लागि डिप्लोयमेन्ट मात्र नभई प्रोभिजनिङ पनि आवश्यक हुन्छ?
- छनोट गरिएको क्षेत्र र सब्स्क्रिप्सनले मोडेल र कोटालाई समर्थन गरे?
- सबै सेटअप हुक सफल भए, र डिप्लोय गरिएको अनुप्रयोगको व्यवहार तपाईंले जाँच्न सक्नुहुन्छ?

अगाडि बढ्नुहोस्: [टेम्प्लेट अनुकूलन गर्नुहोस्](5-Customize-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->