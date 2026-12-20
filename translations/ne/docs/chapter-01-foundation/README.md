# अध्याय १: आधारभूत कुरा र छिटो सुरुवात

**📚 पाठ्यक्रम**: [AZD शुरुआतीहरूका लागि](../../README.md) | **⏱️ अवधि**: पहिलो डिप्लोयमेन्टसहित ७५–१२० मिनेट; थप अभ्यासहरूमा बढी समय लाग्छ | **⭐ कठिनाइ**: शुरुआती

---

## सिंहावलोकन

यस अध्यायमा Azure Developer CLI का (azd) आधारभूत कुराहरू परिचय गराइन्छ। तपाईंले मुख्य अवधारणाहरू सिक्नुहुनेछ, उपकरणहरू स्थापना गर्नुहुनेछ र Azure मा आफ्नो पहिलो एप्लिकेसन डिप्लोय गर्नुहुनेछ।

> **समीक्षाको दायरा:** अध्यायका आदेशहरूलाई `azd 1.37.2` नोभेम्बरमा समीक्षा गरिएको थियो।
> छुट्टै [डिसेम्बरको नमुना प्रमाणीकरण](../../examples/VALIDATION.md) ले
> `azd 1.40.2` प्रत्येक पाठका सबै अंशहरू नभई छानिएका Azure जाँचहरू मात्र समेट्छ।

## सिकाइका उद्देश्यहरू

यो अध्याय पूरा गरेपछि, तपाईंले:
- Azure Developer CLI के हो र यो Azure CLI भन्दा कसरी फरक छ भन्ने बुझ्नुहुनेछ
- आफ्नो प्लेटफर्ममा AZD स्थापना र कन्फिगर गर्नुहुनेछ
- Azure मा आफ्नो पहिलो एप्लिकेसन `azd up`
- स्रोतहरू सफा गर्नुहुनेछ `azd down`

---

## 📚 पाठहरू

| # | पाठ | विवरण | समय |
|---|--------|-------------|------|
| 1 | [AZD का आधारभूत कुरा](azd-basics.md) | मुख्य अवधारणाहरू, शब्दावली र परियोजनाको संरचना | १५ मिनेट |
| 2 | [स्थापना र सेटअप](installation.md) | प्लेटफर्मअनुसारका स्थापना निर्देशिकाहरू | १० मिनेट |
| 3 | [तपाईंको पहिलो परियोजना](first-project.md) | व्यावहारिक अभ्यास: Azure मा वेब एप डिप्लोय गर्नुहोस् | २० मिनेट |
| 4 | [आफ्नो एप ल्याउनुहोस्](bring-your-own-app.md) | तपाईंसँग पहिल्यै भएको परियोजनामा azd थप्नुहोस् | १५ मिनेट |
| 5 | [Dev Containers र Codespaces](dev-containers.md) | dev containers मार्फत पुनः सिर्जना गर्न सकिने azd वातावरणहरू | १५ मिनेट |

---

## ✅ यहाँबाट सुरु गर्नुहोस्: आफ्नो सेटअप जाँच्नुहोस्

सुरु गर्नुअघि, तपाईंको स्थानीय मेसिन अध्याय १ को टेम्प्लेटका लागि तयार छ भनी सुनिश्चित गर्नुहोस्:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

यदि स्क्रिप्टले आवश्यक उपकरणहरू नभएको देखाएमा, पहिले ती समस्या समाधान गर्नुहोस् र त्यसपछि अध्याय जारी राख्नुहोस्।

---

## 🚀 छिटो सुरुवात

Docker चलिरहेको अवस्थामा रिपोजिटरीको मूल डाइरेक्टरीबाट यी Bash आदेशहरू चलाउनुहोस्। प्रयोग गर्नुहोस्
मर्मत गरिएको स्थानीय Flask नमुना; पुराना todo टेम्प्लेटहरू अभिलेखमा राखिएका छन्।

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

अपेक्षित स्वास्थ्य प्रतिक्रिया: HTTP 200 र `"status": "healthy"`सहित। CRUD जाँचका लागि
[नमुना निर्देशिका](../../../../examples/container-app/simple-flask-api) हेर्नुहोस्।
Azure मा स्रोतहरू हटाइएको पुष्टि गर्नुहोस्; पूर्वनिर्धारित रूपमा force वा purge प्रयोग नगर्नुहोस्।

---

## ✅ सफलताका मापदण्ड

यो अध्याय पूरा गरेपछि, तपाईंले यी काम गर्न सक्नुहुनेछ:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 नेभिगेसन

| दिशा | अध्याय |
|-----------|---------|
| **अर्को** | [अध्याय २: AI-प्रथम विकास](../chapter-02-ai-development/README.md) |
| **यहाँ जानुहोस्** | [अध्याय ३: कन्फिगरेसन](../chapter-03-configuration/README.md) |

---

## 📖 सम्बन्धित स्रोतहरू

- [आदेशहरूको द्रुत सन्दर्भ](../../resources/cheat-sheet.md)
- [सोधिने प्रश्नहरू](../../resources/faq.md)
- [शब्दावली](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->