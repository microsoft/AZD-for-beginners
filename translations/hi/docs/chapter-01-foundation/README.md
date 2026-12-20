# अध्याय 1: आधारभूत जानकारी और त्वरित शुरुआत

**📚 पाठ्यक्रम**: [AZD For Beginners](../../README.md) | **⏱अवधि**: पहली तैनाती सहित 75–120 मिनट; अतिरिक्त अभ्यासों में अधिक समय लगेगा | **⭐ कठिनाई**: शुरुआती

---

## अवलोकन

इस अध्याय में Azure Developer CLI (azd) की बुनियादी बातें बताई गई हैं। आप मुख्य अवधारणाएँ सीखेंगे, टूल इंस्टॉल करेंगे और अपना पहला एप्लिकेशन Azure पर तैनात करेंगे।

> **समीक्षा का दायरा:** अध्याय के कमांडों की समीक्षा `azd 1.37.2` के आधार पर नवंबर में की गई।
> अलग [दिसंबर का नमूना सत्यापन](../../examples/VALIDATION.md) में इसका उपयोग होता है
> `azd 1.40.2` और इसमें कुछ चुनिंदा लाइव Azure जाँचें शामिल हैं, हर पाठ का अंश नहीं।

## सीखने के उद्देश्य

इस अध्याय को पूरा करने के बाद, आप यह कर सकेंगे:
- समझना कि Azure Developer CLI क्या है और यह Azure CLI से किस प्रकार अलग है
- अपने प्लेटफ़ॉर्म पर AZD इंस्टॉल और कॉन्फ़िगर करना
- इसके साथ Azure पर अपना पहला एप्लिकेशन तैनात करना `azd up`
- इसके साथ संसाधनों को साफ़ करना `azd down`

---

## 📚 पाठ

| # | पाठ | विवरण | समय |
|---|--------|-------------|------|
| 1 | [AZD की मूल बातें](azd-basics.md) | मुख्य अवधारणाएँ, शब्दावली और प्रोजेक्ट संरचना | 15 मिनट |
| 2 | [इंस्टॉलेशन और सेटअप](installation.md) | प्लेटफ़ॉर्म-विशिष्ट इंस्टॉलेशन गाइड | 10 मिनट |
| 3 | [आपका पहला प्रोजेक्ट](first-project.md) | अभ्यास: Azure पर वेब ऐप तैनात करें | 20 मिनट |
| 4 | [अपना ऐप लाएँ](bring-your-own-app.md) | अपने मौजूदा प्रोजेक्ट में azd जोड़ें | 15 मिनट |
| 5 | [डेव कंटेनर और Codespaces](dev-containers.md) | डेव कंटेनरों के साथ पुनरुत्पादित किए जा सकने वाले azd परिवेश | 15 मिनट |

---

## ✅ यहाँ से शुरू करें: अपना सेटअप सत्यापित करें

शुरू करने से पहले, पुष्टि करें कि आपकी स्थानीय मशीन अध्याय 1 के टेम्पलेट के लिए तैयार है:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

यदि स्क्रिप्ट में टूल अनुपलब्ध होने की सूचना मिले, तो पहले उन्हें ठीक करें और फिर अध्याय जारी रखें।

---

## 🚀 त्वरित शुरुआत

Docker चालू रखते हुए, रिपॉज़िटरी के रूट से ये Bash कमांड चलाएँ। उपयोग करें
रखरखाव किया गया स्थानीय Flask नमूना; पुराने todo टेम्पलेट संग्रहित हैं।

```bash
# Check installation
azd version

# Authenticate for AZD
# Optional: az login if you plan to run Azure CLI commands directly
azd auth login

# Review and deploy the local sample
cd examples/container-app/simple-flask-api
azd up

# Verify before cleanup
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"

# Review the selected environment before confirming removal
azd down
```

अपेक्षित स्वास्थ्य प्रतिक्रिया: HTTP 200 और `"status": "healthy"`के साथ।
[नमूना गाइड](../../../../examples/container-app/simple-flask-api) में दिए CRUD जाँचों का पालन करें।
Azure में संसाधन हटाए जाने की पुष्टि करें; डिफ़ॉल्ट रूप से force या purge का उपयोग न करें।

---

## ✅ सफलता के मानदंड

इस अध्याय को पूरा करने के बाद, आपको यह करने में सक्षम होना चाहिए:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 नेविगेशन

| दिशा | अध्याय |
|-----------|---------|
| **अगला** | [अध्याय 2: AI-प्रथम विकास](../chapter-02-ai-development/README.md) |
| **यहाँ जाएँ** | [अध्याय 3: कॉन्फ़िगरेशन](../chapter-03-configuration/README.md) |

---

## 📖 संबंधित संसाधन

- [कमांड चीट शीट](../../resources/cheat-sheet.md)
- [अक्सर पूछे जाने वाले प्रश्न](../../resources/faq.md)
- [शब्दावली](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->