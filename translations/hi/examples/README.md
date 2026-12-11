# उदाहरण — अंग्रेज़ी स्रोत और Azure नमूने

ये सीखने के लिए नमूने हैं, उत्पादन-प्रमाणित अनुप्रयोग नहीं। प्रत्येक
उदाहरण की पूर्वापेक्षाएँ, सीमाएँ, लागत और सफ़ाई संबंधी निर्देश पढ़ें, इससे पहले कि
आप कमांड चलाएँ। अपनी सदस्यता में Azure की उपलब्धता और कोटा जाँचें।

- [कोर्स का होम पेज](../README.md)
- [इंस्टॉलेशन](../docs/chapter-01-foundation/installation.md)
- [समस्या निवारण](../docs/chapter-07-troubleshooting/common-issues.md)

## स्थानीय रूप से वास्तव में क्या मौजूद है

यहाँ **चार अनुप्रयोग नमूने** और **एक इन्फ्रास्ट्रक्चर स्कैफ़ोल्ड**:

| उदाहरण | स्थानीय कार्यान्वयन | सीखने का विषय | स्तर |
|---|---|---|---|
| [सरल Flask API](../../../examples/container-app/simple-flask-api) | Flask CRUD API, Dockerfile, Bicep, `azure.yaml` | कंटेनर परिनियोजन, प्रोब, लॉग | शुरुआती |
| [दो-सेवा माइक्रोसर्विसेज़](../../../examples/container-app/microservices) | Node.js गेटवे और केवल-पढ़ने वाली Python उत्पाद सेवा, Dockerfile, Bicep, `azure.yaml` | आंतरिक HTTPS संचार, स्वतंत्र स्केलिंग | मध्यम |
| [डेटाबेस ऐप](../../../examples/database-app) | Flask रीड API, Azure SQL, App Service, Bicep, `azure.yaml` | SQL कनेक्टिविटी, इनिशियलाइज़ेशन, लॉग | मध्यम |
| [Azure OpenAI चैट](../../../examples/azure-openai-chat) | स्थानीय Python CLI, Azure OpenAI और Key Vault Bicep, केवल इन्फ्रास्ट्रक्चर `azure.yaml` | मॉडल प्रोविज़निंग, चैट इतिहास, टोकन अनुमान | मध्यम |
| [रिटेल इन्फ्रास्ट्रक्चर](../../../examples/retail-multiagent-arm-template) | ARM टेम्पलेट, पैरामीटर, Bash परिनियोजन स्क्रिप्ट; **केवल hello-world कंटेनर** | भविष्य के मल्टी-एजेंट अनुप्रयोग के लिए इन्फ्रास्ट्रक्चर | उन्नत |

यह [रिटेल परिदृश्य](retail-scenario.md) एक **आर्किटेक्चर ब्लूप्रिंट**, है,
पूर्ण मल्टी-एजेंट कार्यान्वयन नहीं। इसमें रिटेल एजेंट कोड, चैट फ़्रंटएंड, राउटर
API, खोज डेटा पाइपलाइन, मूल्यांकन CLI, स्वचालित फ़ेलओवर या उत्पादन के लिए
सख़्तीकरण शामिल नहीं है। इन्हें अलग से डिज़ाइन, निर्मित और परखा जाना चाहिए।

यह [माइक्रोसर्विसेज़ का अवलोकन](microservices/README.md) चलाए जा सकने वाले
दो-सेवा नमूने की ओर संकेत करता है; यह कोई दूसरी परिनियोजन डायरेक्टरी नहीं है।

## सीखने का सुझाया गया क्रम

1. Flask API परिनियोजित करें और सत्यापित करें कि `/health` और CRUD ऑपरेशन काम करते हैं।
2. डेटाबेस ऐप परिनियोजित करें और उसके पहले से भरे पाँच उत्पादों की पुष्टि करें।
3. दो-सेवा वाला उदाहरण परिनियोजित करें और गेटवे से उत्पाद सेवा तक के अनुरोधों की पुष्टि करें।
4. चैट संसाधन प्रोविज़न करें और इंटरैक्टिव CLI चलाएँ **स्थानीय रूप से**.
5. काम करने वाले उदाहरण पूरे करने के बाद रिटेल ब्लूप्रिंट का अध्ययन करें।

पूर्वापेक्षाओं और सत्यापन सहित, प्रत्येक अनुप्रयोग नमूने के लिए लगभग 30–60 मिनट रखें।
रिटेल कार्यान्वयन एक अलग विकास परियोजना है,
30 मिनट की कार्यशाला नहीं। इसका आर्किटेक्चर पढ़ने में लगभग 2–3 घंटे लगते हैं; कार्यान्वयन
और उत्पादन के लिए तैयार होने में मार्गदर्शिका में दिए गए उदाहरणार्थ
80–120 विकास घंटों से काफ़ी अधिक समय लग सकता है।

## त्वरित शुरुआत

पहले कंटेनर नमूने के लिए, रिपॉज़िटरी के रूट से:

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

अपेक्षित परिणाम: HTTP 200 और ऐसा JSON जिसमें `"status": "healthy"`.
स्थानीय कंटेनर बिल्ड के लिए Docker चालू होना चाहिए।

चैट के लिए, [चैट README](azure-openai-chat/README.md)का पालन करें:
`azd provision`वर्तमान शेल में Key Vault से API key लोड करें, इंस्टॉल करें
`src/requirements.txt`और चलाएँ `python src/chat.py`। कोई होस्टेड चैट सेवा नहीं है।

रिटेल के लिए, [ARM मार्गदर्शिका](retail-multiagent-arm-template/README.md).
का उपयोग करें। इसमें `azure.yaml` नहीं है और इसे **न तो** परिनियोजित किया जाता है, न ही हटाया जाता है। `azd up`/`azd down`.

## लागत और सीमाएँ

- सभी परिनियोजनों से ऐसे Azure संसाधन बनते हैं जिनका बिल आता है। Scale-to-zero केवल ऐप
  कंप्यूट पर लागू होता है; इससे रजिस्ट्री, डेटाबेस, स्टोरेज, खोज या लॉग की लागत समाप्त नहीं होती।
- सटीक कीमतें क्षेत्र, मुद्रा, ट्रैफ़िक, मॉडल/SKU और डेटा-प्रतिधारण पर निर्भर करती हैं।
  परिनियोजन से पहले [Azure मूल्य कैलकुलेटर](https://azure.microsoft.com/pricing/calculator/)
  का उपयोग करें और Azure Cost Management में बजट सेट करें।
- Flask CRUD डेटा मेमोरी में रहता है; यह डिफ़ॉल्ट रूप से एक वर्कर और अधिकतम एक रेप्लिका तक सीमित है।
  रीस्टार्ट या scale-to-zero होने पर यह मिट जाता है। यह स्थायी स्टोरेज नहीं है।
- उत्पाद माइक्रोसर्विस केवल GET एंडपॉइंट उपलब्ध कराती है। इसमें ऑर्डर सेवा, उपयोगकर्ता
  सेवा, डेटाबेस, Service Bus, C##
- शामिल नहीं है। Application Insights संसाधन हर अनुप्रयोग को अपने-आप इंस्ट्रूमेंट नहीं करते।
  वास्तव में भेजे गए टेलीमेट्री डेटा के लिए प्रत्येक उदाहरण देखें।
- नमूनों में अनुप्रयोग प्रमाणीकरण लागू नहीं किया गया है। उत्पादन से पहले पहचान, प्राधिकरण,
  स्थायी स्टोरेज, नेटवर्क नियंत्रण, परीक्षण और संचालन प्रक्रियाएँ जोड़ें।

## बाहरी Azure Samples — अलग से क्लोन करें

ये लिंक अलग-अलग रिपॉज़िटरी के संदर्भ हैं, **स्थानीय उदाहरण नहीं**.
सेटअप निर्देशों, कार्यान्वयन, निर्भरताओं और लागतों की ज़िम्मेदारी उनके अनुरक्षकों की है।

| नमूना | मुख्य विषय |
|---|---|
| [Node.js + MongoDB todo](https://github.com/Azure-Samples/todo-nodejs-mongo) | डेटाबेस वाला Node.js अनुप्रयोग |
| [C# + SQL todo](https://github.com/Azure-Samples/todo-csharp-sql) | C# और Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | C वाला स्टैटिक फ़्रंटएंड# Functions और SQL |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Python सर्वरलेस अनुप्रयोग |
| [Container Apps स्टोर API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | कंटेनरीकृत स्टोर बैकएंड |
| [AI चैट त्वरित शुरुआत](https://github.com/Azure-Samples/get-started-with-ai-chat) | AI चैट अनुप्रयोग |
| [AI एजेंट त्वरित शुरुआत](https://github.com/Azure-Samples/get-started-with-ai-agents) | एजेंट अनुप्रयोग |
| [Search + OpenAI डेमो](https://github.com/Azure-Samples/azure-search-openai-demo) | खोज और उद्धरणों के साथ RAG |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | संवादी AI नमूना |
| [Container Apps पर Java](https://github.com/Azure-Samples/java-on-aca) | Java माइक्रोसर्विसेज़ |

में और परियोजनाएँ खोजें [AZD टेम्पलेट गैलरी](https://azure.github.io/awesome-azd/).
यह जाँचे बिना न मानें कि कोई बाहरी परियोजना `azd` को समर्थन देती है; इसका वर्तमान README देखें।

## रिपॉज़िटरी की संरचना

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

इस अनुक्रमणिका में वादा की गई कोई साझा `configurations/`, `scripts/`या परीक्षण डायरेक्टरी
नहीं है। वास्तविक फ़ाइलें और वैकल्पिक विस्तार के सुझाव हर मार्गदर्शिका में बताए गए हैं।

## सफ़ाई

चार AZD नमूनों के लिए, यह कमांड चलाएँ **चुने गए नमूने की डायरेक्टरी से**:

```bash
azd down
```

हटाने के प्रॉम्प्ट की समीक्षा करें। रिटेल के लिए, केवल उसी समर्पित संसाधन समूह को हटाएँ
जो आपने बनाया था; उसकी ARM मार्गदर्शिका में दिए गए निर्देशों का पालन करें। सफ़ाई के बाद Azure Cost Management
जाँचें; बिलिंग डेटा बाद में भी आ सकता है।

## योगदान

हर अनुप्रयोग नमूने के साथ स्रोत, इन्फ्रास्ट्रक्चर, परिनियोजन कॉन्फ़िगरेशन, लागू किए जा सकने वाले सेटअप और
सत्यापन के चरण, सीमाएँ और सफ़ाई संबंधी निर्देश शामिल करें।
केवल आर्किटेक्चर वाली सामग्री और अधूरे स्निपेट को स्पष्ट रूप से चिह्नित करें।
परिनियोजन, कार्यक्षमता और संचालन संबंधी परीक्षणों के बिना उत्पादन-तत्परता का दावा न करें।

[अक्सर पूछे जाने वाले प्रश्न](../resources/faq.md) · [अध्ययन मार्गदर्शिका](../resources/study-guide.md) ·
[समस्या की रिपोर्ट करें](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->