# 7. समारोप आणि पुढील पावले

> [!TIP]
> **मुख्य निष्कर्ष**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. तुम्ही काय साध्य केले

अभिनंदन! या कार्यशाळेत तुम्ही यशस्वीपणे:

| मॉड्यूल | यश |
|:---|:---|
| **मॉड्यूल 1** | Azure Developer CLI शोधले आणि AI टेम्पलेट निवडले |
| **मॉड्यूल 2** | संपूर्ण AI एजंट्स सोल्यूशन तैनात केले आणि त्याची पडताळणी केली |
| **मॉड्यूल 3** | त्याची रचना समजून घेण्यासाठी टेम्पलेटचे विश्लेषण केले |
| **मॉड्यूल 4** | `azure.yaml` कॉन्फिगरेशन आणि लाइफसायकल हुक्सचा अभ्यास केला |
| **मॉड्यूल 5** | तुमच्या स्वतःच्या परिस्थितीनुसार टेम्पलेट सानुकूलित केले |
| **मॉड्यूल 6** | इन्फ्रास्ट्रक्चर सुरक्षितपणे हटवले आणि संसाधने व्यवस्थापित केली |

---

## 2. आत्मसात केलेल्या महत्त्वाच्या संकल्पना

### Azure Developer CLI (azd)
- `azd init` - टेम्पलेटमधून प्रकल्प सुरू करा
- `azd up` - एका कमांडमध्ये प्रोव्हिजन आणि तैनात करा
- `azd env` - पर्यावरणीय व्हेरिएबल्स व्यवस्थापित करा
- `azd down` - संसाधने सुरक्षितपणे साफ करा

### AZD टेम्पलेटची रचना
- `azure.yaml` - कॉन्फिगरेशन आणि तैनातीचे हुक्स
- `infra/` - Bicep इन्फ्रास्ट्रक्चर-ॲज-कोड
- `src/` - ॲप्लिकेशनचा सोर्स कोड
- `scripts/` - ऑटोमेशन आणि सेटअप स्क्रिप्ट्स

### Microsoft Foundry ची क्षमता
- बुद्धिमान सहाय्यकांसाठी AI Agent Service
- ज्ञान मिळवण्यासाठी File Search आणि Azure AI Search
- अंगभूत ट्रेसिंग, मॉनिटरिंग आणि मूल्यमापन
- AI सुरक्षिततेच्या पडताळणीसाठी रेड टीमिंग

---

## 3. तुमचा शिकण्याचा प्रवास सुरू ठेवा

### पुढील शिफारस केलेली पावले

| मार्ग | संसाधन | वेळ |
|:---|:---|:---|
| **पूर्ण अभ्यासक्रम** | [नवशिक्यांसाठी AZD अभ्यासक्रम](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | तुमच्या गतीने |
| **दुसरे टेम्पलेट वापरून पाहा** | [Microsoft Foundry टेम्पलेट्स](https://ai.azure.com/templates) | 1-2 तास |
| **सखोल अभ्यास** | [Azure Developer CLI दस्तऐवजीकरण](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | सातत्याने |
| **समुदाय** | [Azure Discord](https://aka.ms/foundry/discord) | आजच सामील व्हा! |

### पुढे वापरून पाहण्यासाठी सुचवलेली टेम्पलेट्स

1. **[AI चॅटसह सुरुवात करा](https://github.com/Azure-Samples/get-started-with-ai-chat)** - तुमच्या डेटासह मूलभूत चॅट
2. **[Azure Search OpenAI डेमो](https://github.com/Azure-Samples/azure-search-openai-demo)** - प्रगत RAG पद्धती
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - एंटरप्राइझ रिटेल परिस्थिती

---

## 4. कार्यशाळेतील आव्हान

तुमची कौशल्ये तपासण्यासाठी तयार आहात? ही आव्हाने वापरून पाहा:

| आव्हान | वर्णन | कठीणता |
|:---|:---|:---|
| **1. मल्टी-एजंट परिस्थिती** | वेगळ्या उद्योगासाठी (उदा., आरोग्यसेवा, वित्त) तैनात करा आणि सानुकूलित करा | ⭐⭐ |
| **2. सानुकूल नॉलेज बेस** | तुमच्या स्वतःच्या डेटा फाइल्स जोडा आणि सानुकूल शोध इंडेक्स तयार करा | ⭐⭐⭐ |
| **3. उत्पादन तैनाती** | `azd pipeline config` वापरून GitHub Actions सह CI/CD सेट अप करा | ⭐⭐⭐⭐ |

---

## 5. तुमचा अभिप्राय द्या

तुमचा अभिप्राय आम्हाला ही कार्यशाळा सुधारण्यास मदत करतो!

- **GitHub Issues**: [अभिप्राय नोंदवा](https://github.com/microsoft/azd-for-beginners/issues) - `Workshop` टॅग करा
- **Discord**: [Microsoft Foundry Discord](https://aka.ms/foundry/discord) मध्ये सामील व्हा - `#get-help` मध्ये पोस्ट करा
- **योगदान**: पुल रिक्वेस्ट सबमिट करून कार्यशाळा सुधारण्यास मदत करा!

---

## धन्यवाद! 🎉

AZD for AI Developers कार्यशाळा पूर्ण केल्याबद्दल धन्यवाद. या अनुभवामुळे Azure वर AI ॲप्लिकेशन्स तयार करण्यासाठी आणि तैनात करण्यासाठी आवश्यक कौशल्ये व आत्मविश्वास तुम्हाला मिळाला असेल, अशी आम्हाला आशा आहे.

**तयार करत राहा, शिकत राहा आणि Azure AI विकासक समुदायात तुमचे स्वागत आहे!**

---

| | |
|:---|:---|
| **📚 अभ्यासक्रमाचे मुख्यपृष्ठ** | [नवशिक्यांसाठी AZD](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 दस्तऐवजीकरण** | [Azure Developer CLI दस्तऐवज](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ AI टेम्पलेट्स** | [Microsoft Foundry टेम्पलेट्स](https://ai.azure.com/templates) |
| **💬 समुदाय** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->