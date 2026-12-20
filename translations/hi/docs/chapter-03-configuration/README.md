# अध्याय 3: कॉन्फ़िगरेशन और प्रमाणीकरण

**📚 कोर्स**: [शुरुआती लोगों के लिए AZD](../../README.md) | **⏱️ अवधि**: इंटीग्रेशन अभ्यास सहित 90-150 मिनट | **⭐ जटिलता**: मध्यम

---

## अवलोकन

इस अध्याय में Azure Developer CLI डिप्लॉयमेंट के लिए पर्यावरण कॉन्फ़िगरेशन, प्रमाणीकरण के तरीके और सुरक्षा की सर्वोत्तम प्रथाएँ शामिल हैं।

> **समीक्षा का दायरा:** अध्याय के कमांड की समीक्षा इसके आधार पर की गई `azd 1.37.2` नवंबर में।
> अलग [दिसंबर के नमूनों का सत्यापन](../../examples/VALIDATION.md) का उपयोग करता है
> `azd 1.40.2` और इसमें चुनिंदा लाइव Azure जाँचें शामिल हैं, हर पाठ का अंश नहीं।

## सीखने के उद्देश्य

इस अध्याय को पूरा करने के बाद, आप:
- AZD कॉन्फ़िगरेशन पदानुक्रम में महारत हासिल करेंगे
- कई पर्यावरणों का प्रबंधन करेंगे (डेव, स्टेजिंग, प्रोड)
- मैनेज्ड आइडेंटिटी के साथ सुरक्षित प्रमाणीकरण लागू करेंगे
- पर्यावरण-विशिष्ट सेटिंग कॉन्फ़िगर करेंगे

---

## 📚 पाठ

| # | पाठ | विवरण | समय |
|---|--------|-------------|------|
| 1 | [कॉन्फ़िगरेशन गाइड](configuration.md) | पर्यावरण सेटअप और प्रबंधन | 30 मिनट |
| 2 | [प्रमाणीकरण और सुरक्षा](authsecurity.md) | मैनेज्ड आइडेंटिटी और RBAC के तरीके | 30 मिनट |

---

## 🚀 त्वरित शुरुआत

इसे किसी **पहले से आरंभ किए गए azd एप्लिकेशन**, के मूल फ़ोल्डर से चलाएँ, कोर्स रिपॉज़िटरी से नहीं। यदि ये पर्यावरण नाम पहले से मौजूद हैं, तो अप्रयुक्त नामों का उपयोग करें।

```bash
# Create multiple environments
azd env new dev
azd env new staging
azd env new prod

# Switch environments
azd env select prod

# Set environment variables
azd env set AZURE_LOCATION eastus
azd env set SKU_NAME P1v3

# View configuration
azd env get-values
```

`SKU_NAME` सिर्फ़ उदाहरण के लिए है: यह इंफ़्रास्ट्रक्चर को तभी प्रभावित करता है, जब आपका टेम्पलेट स्पष्ट रूप से इसका उपयोग करता हो। सामान्य `azd env set` मान स्थानीय रूप से सादे टेक्स्ट में सहेजे जाते हैं; वे सुरक्षित सीक्रेट स्टोरेज नहीं हैं।

---

## 🔧 कॉन्फ़िगरेशन पदानुक्रम

कॉन्फ़िगरेशन की तीन अलग-अलग सतहों को अलग रखें: वैश्विक प्राथमिकताएँ (`azd config`), प्रोजेक्ट संरचना (`azure.yaml`), और प्रति-पर्यावरण मान (`azd env`)। फ़्लैग केवल उन्हीं सेटिंग को ओवरराइड करते हैं जिनका वे वास्तव में समर्थन करते हैं; मनमाने पर्यावरण वेरिएबल को `azure.yaml` या Bicep पर लागू करने वाला कोई सार्वभौमिक ओवरले नहीं है।

---

## 🔐 सुरक्षा की सर्वोत्तम प्रथाएँ

```bash
# Runtime managed identity must be enabled in infrastructure and granted RBAC.
# To authenticate azd itself on an Azure host with an assigned identity:
# azd auth login --managed-identity

# Check AZD authentication status
azd auth login --check-status

# Optional: verify Azure CLI context if you plan to run az commands
az account show

# Re-authenticate if needed
azd auth login

# Optional: refresh Azure CLI authentication for az commands
az login
```

---

## 🔗 नेविगेशन

| दिशा | अध्याय |
|-----------|---------|
| **पिछला** | [अध्याय 2: AI डेवलपमेंट](../chapter-02-ai-development/README.md) |
| **अगला** | [अध्याय 4: इंफ़्रास्ट्रक्चर](../chapter-04-infrastructure/README.md) |

---

## 📖 संबंधित संसाधन

- [डिप्लॉयमेंट-पूर्व जाँचें](../chapter-06-pre-deployment/README.md)
- [समस्या निवारण](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->