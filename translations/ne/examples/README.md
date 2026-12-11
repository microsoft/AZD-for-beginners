# उदाहरणहरू — अंग्रेजी स्रोत र Azure Samples

यी सिकाइका नमुना हुन्, उत्पादनका लागि प्रमाणित अनुप्रयोग होइनन्। आदेशहरू चलाउनुअघि प्रत्येक
उदाहरणका पूर्वआवश्यकता, सीमितता, लागत र सफाइ निर्देशनहरू पढ्नुहोस्।
आफ्नो subscription मा Azure को उपलब्धता र कोटा जाँच गर्नुपर्छ।

- [पाठ्यक्रमको गृहपृष्ठ](../README.md)
- [स्थापना](../docs/chapter-01-foundation/installation.md)
- [समस्या निवारण](../docs/chapter-07-troubleshooting/common-issues.md)

## स्थानीय रूपमा वास्तवमा के उपलब्ध छ

यहाँ छन् **चार अनुप्रयोग नमुना** र **एउटा पूर्वाधारको आधारभूत ढाँचा**:

| उदाहरण | स्थानीय कार्यान्वयन | सिकाइको केन्द्र | स्तर |
|---|---|---|---|
| [सरल Flask API](../../../examples/container-app/simple-flask-api) | Flask CRUD API, Dockerfile, Bicep, `azure.yaml` | कन्टेनर डिप्लोयमेन्ट, प्रोबहरू, लगहरू | सुरुआती |
| [दुई-सेवा माइक्रोसर्भिसहरू](../../../examples/container-app/microservices) | Node.js गेटवे र पढ्ने मात्र काम गर्ने Python उत्पादन सेवा, Dockerfiles, Bicep, `azure.yaml` | आन्तरिक HTTPS सञ्चार, स्वतन्त्र स्केलिङ | मध्यम |
| [डाटाबेस एप](../../../examples/database-app) | Flask रिड API, Azure SQL, App Service, Bicep, `azure.yaml` | SQL जडान, प्रारम्भीकरण, लगहरू | मध्यम |
| [Azure OpenAI च्याट](../../../examples/azure-openai-chat) | स्थानीय Python CLI, Azure OpenAI र Key Vault Bicep, पूर्वाधार मात्र `azure.yaml` | मोडेल प्रोभिजनिङ, च्याट इतिहास, टोकन अनुमान | मध्यम |
| [रिटेल पूर्वाधार](../../../examples/retail-multiagent-arm-template) | ARM टेम्प्लेट, प्यारामिटरहरू, Bash डिप्लोयमेन्ट स्क्रिप्ट; **hello-world कन्टेनरहरू मात्र** | भविष्यको बहु-एजेन्ट अनुप्रयोगका लागि पूर्वाधार | उन्नत |

यो [रिटेल परिदृश्य](retail-scenario.md) एउटा **आर्किटेक्चरको खाका हो**, पूर्ण
बहु-एजेन्ट कार्यान्वयन होइन। यसमा रिटेल एजेन्ट कोड, च्याट फ्रन्टएन्ड, राउटर
API, सर्च डेटा पाइपलाइन, मूल्याङ्कन CLI, स्वचालित फेलओभर वा उत्पादनका लागि
सुदृढीकरण समावेश छैन। यी छुट्टै डिजाइन, निर्माण र परीक्षण गर्नुपर्छ।

यो [माइक्रोसर्भिसहरूको सिंहावलोकनले](microservices/README.md) चलाउन मिल्ने
दुई-सेवा नमुनालाई जनाउँछ; यो अर्को डिप्लोयमेन्ट डाइरेक्टरी होइन।

## सिफारिस गरिएको सिकाइ मार्ग

1. Flask API डिप्लोय गर्नुहोस् र `/health` तथा CRUD सञ्चालनहरू प्रमाणित गर्नुहोस्।
2. डाटाबेस एप डिप्लोय गर्नुहोस् र सुरुमा राखिएका यसका पाँच उत्पादन प्रमाणित गर्नुहोस्।
3. दुई-सेवा उदाहरण डिप्लोय गर्नुहोस् र गेटवेबाट उत्पादन सेवामा जाने अनुरोधहरू प्रमाणित गर्नुहोस्।
4. च्याट स्रोतहरू प्रोभिजन गर्नुहोस् र अन्तरक्रियात्मक CLI चलाउनुहोस् **स्थानीय रूपमा**.
5. काम गर्ने उदाहरणहरू पूरा गरेपछि रिटेल खाका अध्ययन गर्नुहोस्।

पूर्वआवश्यकता र प्रमाणीकरणसहित प्रत्येक अनुप्रयोग नमुनाका लागि लगभग ३०–६० मिनेट
छुट्याउनुहोस्। रिटेल कार्यान्वयन छुट्टै विकास परियोजना हो,
३० मिनेटको कार्यशाला होइन। यसको आर्किटेक्चर पढ्न लगभग २–३ घण्टा लाग्छ; कार्यान्वयन
र उत्पादनका लागि तयार पार्न गाइडमा उदाहरणका रूपमा दिइएको
८०–१२० विकास घण्टाभन्दा धेरै समय लाग्न सक्छ।

## द्रुत सुरुवात

पहिलो कन्टेनर नमुनाका लागि, रिपोजिटरीको मूल डाइरेक्टरीबाट:

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

अपेक्षित: HTTP 200 र यसलाई समावेश गर्ने JSON `"status": "healthy"`.
स्थानीय कन्टेनर बिल्डका लागि Docker चलिरहेको हुनुपर्छ।

च्याटका लागि, यो पालना गर्नुहोस् [च्याट README](azure-openai-chat/README.md): प्रयोग गर्नुहोस्
`azd provision`, Key Vault बाट हालको shell मा API key लोड गर्नुहोस्, स्थापना गर्नुहोस्
`src/requirements.txt`, र चलाउनुहोस् `python src/chat.py`। यहाँ होस्ट गरिएको च्याट सेवा छैन।

रिटेलका लागि, प्रयोग गर्नुहोस् [ARM गाइड](retail-multiagent-arm-template/README.md).
यसमा छैन `azure.yaml` र यसलाई **गरिँदैन** डिप्लोय वा हटाउने कार्य यसद्वारा `azd up`/`azd down`.

## लागत र सीमितताहरू

- सबै डिप्लोयमेन्टहरूले बिल लाग्ने Azure स्रोतहरू सिर्जना गर्छन्। शून्यमा स्केल हुने सुविधा
  एप कम्प्युटमा मात्र लागू हुन्छ; यसले रजिस्ट्री, डाटाबेस, स्टोरेज, सर्च वा लगको लागत हटाउँदैन।
- ठ्याक्कै मूल्य क्षेत्र, मुद्रा, ट्राफिक, मोडेल/SKU र डेटा राख्ने अवधिमा निर्भर हुन्छ।
  प्रयोग गर्नुहोस् [Azure मूल्य निर्धारण क्याल्कुलेटर](https://azure.microsoft.com/pricing/calculator/)
  डिप्लोयमेन्टअघि र Azure Cost Management मा बजेट कन्फिगर गर्नुहोस्।
- Flask CRUD डेटा मेमोरीमा रहन्छ र पूर्वनिर्धारित रूपमा एउटा worker र बढीमा एउटा replica मा
  सीमित हुन्छ। पुनः सुरु गर्दा वा शून्यमा स्केल गर्दा यो हराउँछ। यो स्थायी स्टोरेज होइन।
- उत्पादन माइक्रोसर्भिसले GET endpoint हरू मात्र उपलब्ध गराउँछ। यसमा अर्डर सेवा, प्रयोगकर्ता
  सेवा, डाटाबेस, Service Bus, C#वा Go कार्यान्वयन समावेश छैन।
- Application Insights स्रोतहरूले हरेक अनुप्रयोगमा स्वचालित रूपमा इन्स्ट्रुमेन्टेसन थप्दैनन्।
  वास्तवमा कुन टेलिमेट्री उत्सर्जन हुन्छ भनेर प्रत्येक उदाहरण हेर्नुहोस्।
- नमुनाहरूमा अनुप्रयोग प्रमाणीकरण कार्यान्वयन गरिएको छैन। उत्पादनमा लैजानुअघि पहिचान, प्राधिकरण,
  स्थायी स्टोरेज, नेटवर्क नियन्त्रण, परीक्षण र सञ्चालन प्रक्रियाहरू थप्नुहोस्।

## बाह्य Azure Samples — छुट्टै क्लोन गर्नुहोस्

यी लिङ्कहरू छुट्टै रिपोजिटरीका सन्दर्भ हुन्, **स्थानीय उदाहरण होइनन्**.
तिनका मर्मतकर्ताहरू सेटअप निर्देशन, कार्यान्वयन, निर्भरता र लागतका लागि जिम्मेवार छन्।

| नमुना | केन्द्र |
|---|---|
| [Node.js + MongoDB todo](https://github.com/Azure-Samples/todo-nodejs-mongo) | डाटाबेससहितको Node.js अनुप्रयोग |
| [C# + SQL todo](https://github.com/Azure-Samples/todo-csharp-sql) | C# र Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | C सहितको स्थिर फ्रन्टएन्ड# Functions र SQL |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Python सर्भरलेस अनुप्रयोग |
| [Container Apps store API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | कन्टेनरमा राखिएको स्टोर ब्याकएन्ड |
| [AI च्याट द्रुत सुरुवात](https://github.com/Azure-Samples/get-started-with-ai-chat) | AI च्याट अनुप्रयोग |
| [AI एजेन्ट द्रुत सुरुवात](https://github.com/Azure-Samples/get-started-with-ai-agents) | एजेन्ट अनुप्रयोग |
| [Search + OpenAI डेमो](https://github.com/Azure-Samples/azure-search-openai-demo) | सर्च र उद्धरणसहितको RAG |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | संवादात्मक AI नमुना |
| [Container Apps मा Java](https://github.com/Azure-Samples/java-on-aca) | Java माइक्रोसर्भिसहरू |

थप परियोजनाहरू खोज्नुहोस् [AZD टेम्प्लेट ग्यालरीमा](https://azure.github.io/awesome-azd/).
कुनै बाह्य परियोजनाले यसलाई समर्थन गर्छ भनेर नमान्नुहोस् `azd` यसको हालको README नजाँची।

## रिपोजिटरी संरचना

```text
examples/
├── azure-openai-chat/               # Local CLI + model infrastructure
├── container-app/
│   ├── simple-flask-api/            # Single Flask API
│   └── microservices/               # Gateway + read-only product service
├── database-app/                    # Flask + Azure SQL on App Service
├── microservices/README.md          # Navigation to the canonical example
├── retail-multiagent-arm-template/  # Infrastructure scaffold only
└── retail-scenario.md               # Architecture blueprint
```

यसमा साझा `configurations/`, `scripts/`, वा परीक्षण डाइरेक्टरीको प्रतिज्ञा गरिएको छैन
यस अनुक्रमणिकाद्वारा। वास्तविक फाइलहरू र वैकल्पिक विस्तारका विचारहरू प्रत्येक गाइडमा उल्लेख गरिएका छन्।

## सफाइ

चार AZD नमुनाका लागि, यो चलाउनुहोस् **चयन गरिएको नमुनाको डाइरेक्टरीबाट**:

```bash
azd down
```

मेटाउने पुष्टिकरण सन्देश जाँच्नुहोस्। रिटेलका लागि, यसको ARM गाइडका निर्देशनहरू प्रयोग गरी
तपाईंले सिर्जना गरेको समर्पित resource group मात्र मेटाउनुहोस्। सफाइपछि Azure Cost Management
जाँच गर्नुहोस्; बिलिङ डेटा पछि आउन सक्छ।

## योगदान

प्रत्येक अनुप्रयोग नमुनासँग स्रोत, पूर्वाधार, डिप्लोयमेन्ट कन्फिगरेसन, पालना गर्न सकिने सेटअप र
प्रमाणीकरणका चरणहरू, सीमितता र सफाइ निर्देशनहरू समावेश गर्नुहोस्।
आर्किटेक्चर मात्र भएका सामग्री र अपूर्ण स्निपेटहरूलाई स्पष्ट रूपमा चिन्ह लगाउनुहोस्।
डिप्लोयमेन्ट, कार्यात्मक र सञ्चालन परीक्षणबिना उत्पादनका लागि तयार भएको दाबी नगर्नुहोस्।

[बारम्बार सोधिने प्रश्नहरू](../resources/faq.md) · [अध्ययन गाइड](../resources/study-guide.md) ·
[समस्या रिपोर्ट गर्नुहोस्](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->