# 7. समापन र आगामी चरणहरू

> [!TIP]
> **मुख्य सन्देशहरू**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. तपाईंले के हासिल गर्नुभयो

बधाई छ! यस कार्यशालामा तपाईंले सफलतापूर्वक:

| मोड्युल | उपलब्धि |
|:---|:---|
| **मोड्युल 1** | Azure Developer CLI पत्ता लगाउनुभयो र AI टेम्प्लेट चयन गर्नुभयो |
| **मोड्युल 2** | पूर्ण AI एजेन्ट समाधान डिप्लोय र प्रमाणीकरण गर्नुभयो |
| **मोड्युल 3** | यसको आर्किटेक्चर बुझ्न टेम्प्लेटलाई विश्लेषण गर्नुभयो |
| **मोड्युल 4** | `azure.yaml` कन्फिगरेसन र जीवनचक्र हुकहरू अन्वेषण गर्नुभयो |
| **मोड्युल 5** | आफ्नै परिदृश्यका लागि टेम्प्लेट अनुकूलित गर्नुभयो |
| **मोड्युल 6** | पूर्वाधार सुरक्षित रूपमा हटाउनुभयो र स्रोतहरू व्यवस्थापन गर्नुभयो |

---

## 2. हासिल गरेका प्रमुख अवधारणाहरू

### Azure Developer CLI (azd)
- `azd init` - टेम्प्लेटबाट परियोजनाहरू सुरु गर्नुहोस्
- `azd up` - एउटै आदेशमा प्रावधान गर्नुहोस् र डिप्लोय गर्नुहोस्
- `azd env` - वातावरणीय चलहरू व्यवस्थापन गर्नुहोस्
- `azd down` - स्रोतहरू सुरक्षित रूपमा सफा गर्नुहोस्

### AZD टेम्प्लेटको संरचना
- `azure.yaml` - कन्फिगरेसन र डिप्लोयमेन्ट हुकहरू
- `infra/` - Bicep पूर्वाधार-कोडका रूपमा
- `src/` - अनुप्रयोगको स्रोत कोड
- `scripts/` - स्वचालन र सेटअप स्क्रिप्टहरू

### Microsoft Foundry का क्षमताहरू
- बौद्धिक सहायकहरूका लागि AI Agent Service
- ज्ञान प्राप्तिका लागि File Search र Azure AI Search
- निर्मित ट्रेसिङ, अनुगमन र मूल्याङ्कन
- AI सुरक्षा प्रमाणीकरणका लागि रेड टिमिङ

---

## 3. आफ्नो सिकाइ यात्रा जारी राख्नुहोस्

### सिफारिस गरिएका आगामी चरणहरू

| मार्ग | स्रोत | समय |
|:---|:---|:---|
| **पूरा पाठ्यक्रम** | [AZD for Beginners पाठ्यक्रम](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | आफ्नै गतिमा |
| **अर्को टेम्प्लेट प्रयोग गर्नुहोस्** | [Microsoft Foundry टेम्प्लेटहरू](https://ai.azure.com/templates) | 1-2 घण्टा |
| **गहन अध्ययन** | [Azure Developer CLI दस्तावेज](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | निरन्तर |
| **समुदाय** | [Azure Discord](https://aka.ms/foundry/discord) | आजै सहभागी हुनुहोस्! |

### अर्को प्रयास गर्न सिफारिस गरिएका टेम्प्लेटहरू

1. **[AI Chat सुरु गर्नुहोस्](https://github.com/Azure-Samples/get-started-with-ai-chat)** - आफ्ना डाटासँग आधारभूत च्याट
2. **[Azure Search OpenAI डेमो](https://github.com/Azure-Samples/azure-search-openai-demo)** - उन्नत RAG ढाँचाहरू
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - उद्यमस्तरीय खुद्रा परिदृश्यहरू

---

## 4. कार्यशाला चुनौती

आफ्ना सीपहरू जाँच्न तयार हुनुहुन्छ? यी चुनौतीहरू प्रयास गर्नुहोस्:

| चुनौती | विवरण | कठिनाइ |
|:---|:---|:---|
| **1. बहु-एजेन्ट परिदृश्य** | फरक उद्योगका लागि डिप्लोय र अनुकूलित गर्नुहोस् (जस्तै, स्वास्थ्य सेवा, वित्त) | ⭐⭐ |
| **2. अनुकूलित ज्ञान आधार** | आफ्नै डाटा फाइलहरू थप्नुहोस् र अनुकूलित खोज इन्डेक्स सिर्जना गर्नुहोस् | ⭐⭐⭐ |
| **3. उत्पादन डिप्लोयमेन्ट** | `azd pipeline config` प्रयोग गरी GitHub Actions सँग CI/CD सेटअप गर्नुहोस् | ⭐⭐⭐⭐ |

---

## 5. आफ्नो प्रतिक्रिया साझा गर्नुहोस्

तपाईंको प्रतिक्रियाले हामीलाई यो कार्यशाला सुधार्न मद्दत गर्छ!

- **GitHub Issues**: [प्रतिक्रिया पोस्ट गर्नुहोस्](https://github.com/microsoft/azd-for-beginners/issues) - `Workshop` ट्याग गर्नुहोस्
- **Discord**: [Microsoft Foundry Discord](https://aka.ms/foundry/discord) मा सहभागी हुनुहोस् - `#get-help` मा पोस्ट गर्नुहोस्
- **योगदानहरू**: पुल अनुरोधहरू पेस गरेर कार्यशाला सुधार्न मद्दत गर्नुहोस्!

---

## धन्यवाद! 🎉

AZD for AI Developers कार्यशाला पूरा गर्नुभएकोमा धन्यवाद। यस अनुभवले तपाईंलाई Azure मा AI अनुप्रयोगहरू निर्माण र डिप्लोय गर्न आवश्यक सीप र आत्मविश्वास प्रदान गरेको छ भन्ने हाम्रो आशा छ।

**निर्माण गर्दै जानुहोस्, सिक्दै जानुहोस्, र Azure AI विकासकर्ता समुदायमा स्वागत छ!**

---

| | |
|:---|:---|
| **📚 पाठ्यक्रमको गृहपृष्ठ** | [AZD For Beginners](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 दस्तावेज** | [Azure Developer CLI Docs](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ AI टेम्प्लेटहरू** | [Microsoft Foundry Templates](https://ai.azure.com/templates) |
| **💬 समुदाय** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->