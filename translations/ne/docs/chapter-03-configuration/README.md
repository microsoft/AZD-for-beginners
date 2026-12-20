# अध्याय ३: कन्फिगरेसन र प्रमाणीकरण

**📚 पाठ्यक्रम**: [AZD For Beginners](../../README.md) | **⏱️ अवधि**: एकीकरण अभ्याससहित ९०–१५० मिनेट | **⭐ जटिलता**: मध्यम

---

## अवलोकन

यस अध्यायमा Azure Developer CLI डिप्लोयमेन्टका लागि वातावरण कन्फिगरेसन, प्रमाणीकरणका ढाँचा र सुरक्षा सम्बन्धी उत्कृष्ट अभ्यासहरू समेटिएका छन्।

> **समीक्षाको दायरा:** अध्यायका आदेशहरू निम्नसँग जाँचिएका थिए `azd 1.37.2` नोभेम्बरमा।
> अलग [डिसेम्बरको नमुना प्रमाणीकरण](../../examples/VALIDATION.md) प्रयोग गर्छ
> `azd 1.40.2` र यसमा प्रत्येक पाठका अंशहरू नभई छानिएका प्रत्यक्ष Azure जाँचहरू समावेश छन्।

## सिकाइका उद्देश्यहरू

यो अध्याय पूरा गरेपछि तपाईंले:
- AZD कन्फिगरेसनको पदानुक्रममा दक्षता हासिल गर्नुहुनेछ
- धेरै वातावरणहरू व्यवस्थापन गर्नुहुनेछ (विकास, स्टेजिङ, उत्पादन)
- व्यवस्थित पहिचान प्रयोग गरी सुरक्षित प्रमाणीकरण लागू गर्नुहुनेछ
- वातावरणअनुसारका सेटिङहरू कन्फिगर गर्नुहुनेछ

---

## 📚 पाठहरू

| # | पाठ | विवरण | समय |
|---|--------|-------------|------|
| 1 | [कन्फिगरेसन मार्गदर्शिका](configuration.md) | वातावरण सेटअप र व्यवस्थापन | ३० मिनेट |
| 2 | [प्रमाणीकरण र सुरक्षा](authsecurity.md) | व्यवस्थित पहिचान र RBAC ढाँचाहरू | ३० मिनेट |

---

## 🚀 छिटो सुरु

यसको मूल डाइरेक्टरीबाट चलाउनुहोस् **पहिल्यै प्रारम्भ गरिएको azd अनुप्रयोग**, पाठ्यक्रम भण्डारबाट होइन। यी नामहरू पहिले नै प्रयोगमा छन् भने, प्रयोग नगरिएका वातावरणका नामहरू प्रयोग गर्नुहोस्।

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

`SKU_NAME` दृष्टान्तका लागि मात्र हो: तपाईंको टेम्प्लेटले स्पष्ट रूपमा प्रयोग गरेमा मात्र यसले पूर्वाधारमा असर गर्छ। सामान्य `azd env set` मानहरू स्थानीय रूपमा सादा पाठमा सुरक्षित हुन्छन्; ती गोप्य जानकारी सुरक्षित राख्ने भण्डारण होइनन्।

---

## 🔧 कन्फिगरेसन पदानुक्रम

कन्फिगरेसनका तीन फरक पक्षलाई छुट्टाछुट्टै राख्नुहोस्: विश्वव्यापी प्राथमिकताहरू (`azd config`), परियोजनाको संरचना (`azure.yaml`), र प्रत्येक वातावरणका मानहरू (`azd env`)। फ्ल्यागहरूले आफूले समर्थन गर्ने सेटिङहरूलाई मात्र अधिलेखन गर्छन्; मनपरी वातावरणीय चलहरूलाई `azure.yaml` वा Bicep मा लागू गर्ने कुनै सार्वभौमिक ओभरले हुँदैन।

---

## 🔐 सुरक्षा सम्बन्धी उत्कृष्ट अभ्यासहरू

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

## 🔗 नेभिगेसन

| दिशा | अध्याय |
|-----------|---------|
| **अघिल्लो** | [अध्याय २: AI विकास](../chapter-02-ai-development/README.md) |
| **अर्को** | [अध्याय ४: पूर्वाधार](../chapter-04-infrastructure/README.md) |

---

## 📖 सम्बन्धित स्रोतहरू

- [डिप्लोयमेन्टअघिका जाँचहरू](../chapter-06-pre-deployment/README.md)
- [समस्या निवारण](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->