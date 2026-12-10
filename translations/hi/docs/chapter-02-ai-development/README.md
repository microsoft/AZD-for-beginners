# अध्याय 2: AI-प्रथम विकास

**📚 पाठ्यक्रम**: [AZD For Beginners](../../README.md) | **⏱️ अवधि**: कार्यशाला सहित 4-5 घंटे | **⭐ जटिलता**: मध्यम

---

## अवलोकन

यह अध्याय Azure Developer CLI और Microsoft Foundry सेवाओं का उपयोग करके AI-संचालित एप्लिकेशन परिनियोजित करने पर केंद्रित है। सरल AI चैट ऐप से लेकर टूल वाले बुद्धिमान एजेंट तक।

> **Foundry GA अपडेट (2026-11-09):** `microsoft.foundry` 1.0 बंडल [सामान्य रूप से उपलब्ध](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/) है। `azd >= 1.37.0` का उपयोग करें; मूल्यांकन के लिए अलग से इंस्टॉलेशन आवश्यक है। [होस्ट किए गए एजेंट का चरण-दर-चरण मार्गदर्शन](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) में स्थानीय Agent Inspector परीक्षण और रिमोट कोड परिनियोजन शामिल हैं। यह दस्तावेज़ की समीक्षा है, लाइव परिनियोजन का सत्यापन नहीं; वैकल्पिक प्रीव्यू सुविधाओं की स्थिति अलग बनी रहती है।

## सीखने के उद्देश्य

इस अध्याय को पूरा करने पर, आप:
- पहले से बने AZD टेम्पलेट का उपयोग करके AI एप्लिकेशन परिनियोजित कर सकेंगे
- AZD के साथ Microsoft Foundry के एकीकरण को समझ सकेंगे
- GA बंडल इंस्टॉल करके, एजेंट के सोर्स को Foundry परिनियोजित करने से पहले होस्ट किए गए एजेंट का स्थानीय स्तर पर परीक्षण कर सकेंगे
- `azure.yaml`, मूल्यांकन एसेट और नए बनाम पुनः उपयोग किए गए प्रोजेक्ट की सफ़ाई की समीक्षा कर सकेंगे
- टूल वाले AI एजेंट कॉन्फ़िगर और अनुकूलित कर सकेंगे
- RAG (पुनर्प्राप्ति-संवर्धित जनरेशन) एप्लिकेशन परिनियोजित कर सकेंगे

---

## 📚 पाठ

| # | पाठ | विवरण | समय |
|---|--------|-------------|------|
| 1 | [Microsoft Foundry Integration](microsoft-foundry-integration.md) | GA बंडल, होस्ट किए गए एजेंट का स्थानीय-से-क्लाउड वर्कफ़्लो और मूल्यांकन | 60 मिनट |
| 2 | [AI Agents Guide](agents.md) | टूल वाले बुद्धिमान एजेंट परिनियोजित करें | 45 मिनट |
| 3 | [AI Model Deployment](ai-model-deployment.md) | AI मॉडल परिनियोजित और कॉन्फ़िगर करें | 30 मिनट |
| 4 | [AI Workshop Lab](ai-workshop-lab.md) | व्यावहारिक अभ्यास: टेम्पलेट देखें और अपने रूपांतरण की योजना बनाएँ | 2-3 घंटे |

---

## 🚀 त्वरित शुरुआत

किसी नई खाली डायरेक्टरी में एक विकल्प चुनें। अंत में दिया गया `.` वर्तमान डायरेक्टरी को इनिशियलाइज़ करता है; अन्यथा AZD आपकी शेल की कार्यशील डायरेक्टरी बदले बिना एक सबडायरेक्टरी बना सकता है।

**GA होस्ट किए गए एजेंट के कोड-परिनियोजन पथ** के लिए, [चरण-दर-चरण मार्गदर्शन](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) से शुरुआत करें। इसके लिए AZD 1.37.0+, वर्तमान uv, Python 3.13+, Foundry अनुमतियाँ और मॉडल कोटा आवश्यक हैं। नीचे दिए गए पूरे एप्लिकेशन टेम्पलेट इस मार्गदर्शन के विकल्प हैं, पूर्वापेक्षाएँ नहीं।

```bash
# Option 1: RAG Chat Application
azd init --template azure-search-openai-demo .
azd up

# Option 2: AI Agents
azd init --template get-started-with-ai-agents .
azd up

# Option 3: Quick Chat App
azd init --template openai-chat-app-quickstart .
azd up
```

---

## 🤖 प्रमुख AI टेम्पलेट

| टेम्पलेट | विवरण | सेवाएँ |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | उद्धरणों के साथ RAG चैट | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | टूल वाला AI एजेंट | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | बुनियादी AI चैट | OpenAI + Container Apps |

---

## 💰 लागत की जानकारी

ये केवल उदाहरण के लिए दी गई अनुमानित सीमाएँ हैं, न कि कोटेशन या अधिकतम सीमाएँ; मॉडल ट्रैफ़िक, Search/कंप्यूट SKU, क्षेत्र और वैकल्पिक सुविधाओं की लागत इनसे अधिक हो सकती है। संसाधन प्रावधान करने से पहले चुने गए नमूने के मौजूदा मूल्य-निर्धारण संबंधी मार्गदर्शन की समीक्षा करें।

| परिवेश | अनुमानित मासिक लागत |
|-------------|----------------------|
| विकास | $80-150 |
| स्टेजिंग | $150-300 |
| उत्पादन | $300-3,500+ |

**सफ़ाई:** पुष्टि करने से पहले `azd down` की समीक्षा करें: नए बनाए गए Foundry प्रोजेक्ट के लिए यह संसाधन समूह और उसमें मौजूद सब कुछ हटा देता है। पुनः उपयोग किए गए Foundry प्रोजेक्ट के लिए, यह प्रोजेक्ट और एजेंट संसाधनों को यथावत रखता है; अनचाहे संसाधनों को अलग से हटाने के लिए [मार्गदर्शन में दी गई सफ़ाई संबंधी जानकारी](microsoft-foundry-integration.md#7-clean-up-deliberately) देखें।

---

## 🔗 नेविगेशन

| दिशा | अध्याय |
|-----------|---------|
| **पिछला** | [अध्याय 1: आधार](../chapter-01-foundation/README.md) |
| **अगला** | [अध्याय 3: कॉन्फ़िगरेशन](../chapter-03-configuration/README.md) |
| **सीधे जाएँ** | [अध्याय 8: उत्पादन पैटर्न](../chapter-08-production/README.md) |

---

## 📖 संबंधित संसाधन

- [AI समस्या निवारण](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [उत्पादन AI पद्धतियाँ](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->