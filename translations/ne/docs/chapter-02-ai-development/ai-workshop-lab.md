# AI Workshop Lab: तपाईंका AI समाधानहरू AZD-डिप्लोय गर्न योग्य बनाउँदै

**अध्याय नेभिगेसन:**
- **📚 पाठ्यक्रमको गृहपृष्ठ**: [AZD For Beginners](../../README.md)
- **📖 हालको अध्याय**: अध्याय 2 - AI-प्रथम विकास
- **⬅️ अघिल्लो**: [AI मोडेल डिप्लोयमेन्ट](ai-model-deployment.md)
- **➡️ अर्को**: [उत्पादन वातावरणका AI का उत्कृष्ट अभ्यासहरू](../chapter-08-production/production-ai-practices.md)
- **🚀 अर्को अध्याय**: [अध्याय 3: कन्फिगरेसन](../chapter-03-configuration/configuration.md)

## कार्यशालाको अवलोकन

यस प्रयोगात्मक प्रयोगशालाले विकासकर्ताहरूलाई पहिलेबाट रहेको AI टेम्प्लेट लिएर Azure Developer CLI प्रयोग गरी डिप्लोय गर्ने प्रक्रियामा मार्गदर्शन गर्छ (AZD). Microsoft Foundry सेवाहरू प्रयोग गरी उत्पादन वातावरणमा AI डिप्लोय गर्ने आवश्यक ढाँचाहरू तपाईंले सिक्नुहुनेछ।

> **रिलिज समीक्षा (2026-11-04):** AZD कमान्डसम्बन्धी निर्देशन र नमुना कन्फिगरेसनका नामहरू जाँच गरिएका थिए `azd` `1.37.2` रिलिज र लिङ्क गरिएको नमुनाको हालको कन्फिगरेसनसँग। यो कागजातको समीक्षा हो, प्रत्यक्ष डिप्लोयमेन्ट प्रमाणीकरण होइन। RAG प्रयोगशालालाई agent extension आवश्यक पर्दैन; agent मूल्याङ्कनका लागि छुट्टै `azure.ai.evaluations` एक्सटेन्सन र [हालको मूल्याङ्कन कार्यप्रवाह](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks)प्रयोग गर्नुहोस्, पुराना agent मूल्याङ्कन कमान्डहरू होइन।

**अवधि:** 2-3 घण्टा  
**स्तर:** मध्यम  
**पूर्वआवश्यकताहरू:** Azure को आधारभूत ज्ञान, AI/ML अवधारणाहरूसँग परिचित

## 🎓 सिकाइका उद्देश्यहरू

यस कार्यशालाको अन्त्यसम्ममा, तपाईंले निम्न काम गर्न सक्नुहुनेछ:
- ✅ पहिलेदेखि रहेको AI AZD टेम्प्लेट अन्वेषण गर्ने र आफ्नै अनुप्रयोग रूपान्तरण गर्ने योजना बनाउने
- ✅ AZD मार्फत Microsoft Foundry सेवाहरू कन्फिगर गर्ने
- ✅ AI सेवाहरूका लागि सुरक्षित प्रमाणपत्र व्यवस्थापन लागू गर्ने
- ✅ अनुगमनसहितको AI सन्दर्भ अनुप्रयोग डिप्लोय गर्ने
- ✅ AI डिप्लोयमेन्टका सामान्य समस्याहरू समाधान गर्ने

## पूर्वआवश्यकताहरू

### आवश्यक उपकरणहरू
- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd) स्थापित
- [Azure CLI](https://docs.microsoft.com/cli/azure/install-azure-cli) स्थापित
- [Git](https://git-scm.com/) स्थापित
- कोड सम्पादक (VS Code सिफारिस गरिन्छ)

यी कमान्ड ब्लकहरूले Bash सिन्ट्याक्स प्रयोग गर्छन् (लाइन निरन्तरतासहित `grep`). Windows मा, Git Bash प्रयोग गर्नुहोस्/WSL प्रयोग गर्नुहोस् वा तिनलाई PowerShell मा रूपान्तरण गर्नुहोस्। साथै [नमुना स्थानीय वातावरण सेटअप](https://github.com/Azure-Samples/azure-search-openai-demo#local-environment).

### Azure स्रोतहरू
- स्रोत प्रावधान र भूमिका तोक्ने अनुमति भएको Azure सदस्यता (Contributor भूमिकाले मात्र RBAC असाइनमेन्टहरू सिर्जना गर्न सक्दैन; अधिकृत भूमिका प्रशासक वा नमुनामा दस्तावेज गरिएको समकक्ष भूमिका प्रयोग गर्नुहोस्)
- Microsoft Foundry Models सेवाहरूमा पहुँच (वा पहुँचका लागि अनुरोध गर्ने क्षमता)
- स्रोत समूह सिर्जना गर्ने अनुमति

### आवश्यक ज्ञान
- Azure सेवाहरूको आधारभूत बुझाइ
- कमाण्ड-लाइन इन्टरफेससँग परिचित
- AI का आधारभूत/ML अवधारणाहरू (API, मोडेल, प्रम्प्टहरू)

## प्रयोगशाला सेटअप

### चरण 1: वातावरणको तयारी

1. **उपकरणहरू स्थापना भएको पुष्टि गर्नुहोस्:**
```bash
# Check AZD installation
azd version

# Check Azure CLI
az --version

# Login to Azure for AZD workflows
azd auth login

# Login to Azure CLI only if you plan to run az commands during diagnostics
az login
```

यदि तपाईंले धेरै टेन्यान्टहरूमा काम गर्नुहुन्छ वा तपाईंको सदस्यता स्वतः पत्ता लागेन भने, पुनः प्रयास गर्नुहोस् `azd auth login --tenant-id <tenant-id>`.

2. **कार्यशालाको रिपोजिटरी क्लोन गर्नुहोस्:**
```bash
git clone https://github.com/Azure-Samples/azure-search-openai-demo
cd azure-search-openai-demo
```

## मोड्युल 1: AI अनुप्रयोगहरूका लागि AZD संरचना बुझ्ने

### AI AZD टेम्प्लेटको संरचना

AI-तयार AZD टेम्प्लेटका मुख्य फाइलहरू अन्वेषण गर्नुहोस्:

```
azure-search-openai-demo/
├── azure.yaml              # AZD configuration
├── infra/                   # Infrastructure as Code
│   ├── main.bicep          # Main infrastructure template
│   ├── main.parameters.json # Environment parameters
│   ├── core/               # Shared infrastructure modules
│   └── app/                # Application-specific infrastructure
├── app/                    # Backend, frontend, and optional ingestion functions
├── scripts/               # Deployment scripts
└── .azure/               # AZD environment files
```

चेकआउट गरिएको नमुना परिवर्तन हुन सक्छ; `.azure/` वातावरण प्रारम्भ गरेपछि देखा पर्छ, नयाँ क्लोनमा अनिवार्य रूपमा हुँदैन। यो योजनाचित्रसँग मिलाउन नभएका डाइरेक्टरीहरू सिर्जना नगरी वास्तविक चेकआउट जाँच गर्नुहोस्।

### **प्रयोगशाला अभ्यास 1.1: कन्फिगरेसन अन्वेषण गर्नुहोस्**

1. **azure.yaml फाइल जाँच गर्नुहोस्:**
```bash
cat azure.yaml
```

**के कुरा हेर्ने:**
- AI कम्पोनेन्टका सेवा परिभाषाहरू
- वातावरण चरका म्यापिङहरू
- होस्ट कन्फिगरेसनहरू

2. **मुख्य.bicep पूर्वाधार समीक्षा गर्नुहोस्:**
```bash
cat infra/main.bicep
```

**पहिचान गर्नुपर्ने मुख्य AI ढाँचाहरू:**
- Microsoft Foundry Models सेवा प्रावधान
- Azure AI Search एकीकरण
- सुरक्षित कुञ्जी व्यवस्थापन
- नेटवर्क सुरक्षा कन्फिगरेसनहरू

### **छलफलको विषय:** यी ढाँचाहरू AI का लागि किन महत्त्वपूर्ण छन्

- **सेवा निर्भरताहरू**: AI अनुप्रयोगहरूलाई प्रायः समन्वित रूपमा काम गर्ने धेरै सेवाहरू चाहिन्छ
- **सुरक्षा**: API कुञ्जी र एन्डपोइन्टहरू सुरक्षित रूपमा व्यवस्थापन गर्नुपर्छ
- **स्केलेबिलिटी**: AI कार्यभारहरूमा विशिष्ट स्केलिङ आवश्यकताहरू हुन्छन्
- **लागत व्यवस्थापन**: ठीकसँग कन्फिगर नगरे AI सेवाहरू महँगो हुन सक्छन्

## मोड्युल 2: आफ्नो पहिलो AI अनुप्रयोग डिप्लोय गर्नुहोस्

### चरण 2.1: वातावरण प्रारम्भ गर्नुहोस्

1. **नयाँ AZD वातावरण सिर्जना गर्नुहोस्:**
```bash
azd env new myai-workshop
```

2. **आवश्यक प्यारामिटरहरू सेट गर्नुहोस्:**
```bash
# Set your preferred Azure region
azd env set AZURE_LOCATION eastus

# Optional: select a chat model supported by your region and quota
azd env set AZURE_OPENAI_CHATGPT_MODEL gpt-4.1-mini
```

### चरण 2.2: पूर्वाधार र अनुप्रयोग डिप्लोय गर्नुहोस्

1. **AZD मार्फत डिप्लोय गर्नुहोस्:**
```bash
azd up
```

**यस क्रममा के हुन्छ `azd up`:**
- ✅ Microsoft Foundry Models सेवा प्रावधान गर्छ
- ✅ Azure AI Search सेवा सिर्जना गर्छ
- ✅ ब्याकएन्ड र समावेश गरिएको फ्रन्टएन्डका लागि Azure Container Apps सेट अप गर्छ (हालको नमुनाको पूर्वनिर्धारित सेटअप)
- ✅ नेटवर्किङ र सुरक्षा कन्फिगर गर्छ
- ✅ अनुप्रयोगको कोड डिप्लोय गर्छ
- ✅ अनुगमन र लगिङ सेट अप गर्छ

2. **डिप्लोयमेन्टको प्रगति अनुगमन गर्नुहोस्** र सिर्जना भइरहेका स्रोतहरू टिपोट गर्नुहोस्।

### चरण 2.3: आफ्नो डिप्लोयमेन्ट प्रमाणित गर्नुहोस्

1. **डिप्लोय गरिएका स्रोतहरू जाँच गर्नुहोस्:**
```bash
azd show
```

2. **डिप्लोय गरिएको अनुप्रयोग खोल्नुहोस्:**
```bash
azd show
```

देखाइएको वेब एन्डपोइन्ट खोल्नुहोस् `azd show` आउटपुटमा।

3. **AI कार्यक्षमता परीक्षण गर्नुहोस्:**
   - वेब अनुप्रयोगमा जानुहोस्
   - नमुना क्वेरीहरू प्रयास गर्नुहोस्
   - AI का जवाफहरू काम गरिरहेको पुष्टि गर्नुहोस्

### **प्रयोगशाला अभ्यास 2.1: समस्या समाधान अभ्यास**

**परिदृश्य**: तपाईंको डिप्लोयमेन्ट सफल भयो तर AI ले जवाफ दिइरहेको छैन।

**जाँच गर्नुपर्ने सामान्य समस्याहरू:**
1. **प्रमाणीकरण**: Managed Identity र भूमिका असाइनमेन्टहरू प्रमाणित गर्नुहोस्; तपाईंले जानाजानी कुञ्जीमा आधारित प्रमाणीकरण सक्षम गर्नुभएको अवस्थामा मात्र API कुञ्जीहरू जाँच गर्नुहोस्
2. **मोडेल उपलब्धता**: तपाईंको क्षेत्रमा मोडेल समर्थित छ कि छैन जाँच गर्नुहोस्
3. **नेटवर्क जडान**: सेवाहरूले एकअर्कासँग सञ्चार गर्न सक्छन् भन्ने सुनिश्चित गर्नुहोस्
4. **RBAC अनुमतिहरू**: अनुप्रयोगले OpenAI पहुँच गर्न सक्छ भन्ने पुष्टि गर्नुहोस्

**डिबगिङ कमान्डहरू:**
```bash
# Check environment variables
azd env get-values

# Open the selected environment's logging view
azd monitor --logs

# Check OpenAI deployment status
az cognitiveservices account deployment list --name YOUR_OPENAI_NAME --resource-group YOUR_RG
```

## मोड्युल 3: आफ्नो आवश्यकताअनुसार AI अनुप्रयोगहरू अनुकूलित गर्ने

### चरण 3.1: AI कन्फिगरेसन परिमार्जन गर्नुहोस्

1. **OpenAI मोडेल अद्यावधिक गर्नुहोस्:**
```bash
# Change to a different model (if available in your region)
azd env set AZURE_OPENAI_CHATGPT_MODEL gpt-4.1

# Apply the model infrastructure change, then deploy the application
azd up
```

2. **थप AI सेवाहरू थप्नुहोस्:**

सम्पादन गर्नुहोस् `infra/main.bicep` Document Intelligence थप्न:

तलको अंश उदाहरणका लागि मात्र हो, पूर्ण टेम्प्लेट होइन। नमुनाले कागजात प्रशोधनका सेवाहरू पहिले नै प्रावधान गरेको हुन सक्छ: दोहोरिएका स्रोतहरू थप्नुअघि यसको हालको पूर्वाधार जाँच गर्नुहोस्। आफूले थपेका कुराहरूका लागि आउटपुट, पहिचान र अनुप्रयोग कन्फिगरेसन जोड्न आवश्यक हुन्छ।

```bicep
// Add to main.bicep
resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: 'doc-intel-${uniqueString(resourceGroup().id)}'
  location: location
  kind: 'FormRecognizer'
  sku: {
    name: 'F0'  // Free tier for workshop
  }
  properties: {
    customSubDomainName: 'doc-intel-${uniqueString(resourceGroup().id)}'
  }
}
```

### चरण 3.2: वातावरणअनुसारका कन्फिगरेसनहरू

**उत्कृष्ट अभ्यास**: विकास र उत्पादन वातावरणका लागि फरक कन्फिगरेसनहरू।

1. **उत्पादन वातावरण सिर्जना गर्नुहोस्:**
```bash
azd env new myai-production
```

2. **उत्पादनका लागि विशिष्ट प्यारामिटरहरू सेट गर्नुहोस्:**
```bash
# Use the sample's actual Search SKU parameter
azd env set AZURE_SEARCH_SERVICE_SKU standard

# Enable private endpoints using the sample's parameter
azd env set AZURE_USE_PRIVATE_ENDPOINT true
```

यी नामहरू नमुनाको [main.parameters.json](https://github.com/Azure-Samples/azure-search-openai-demo/blob/main/infra/main.parameters.json). `azd env set` मा मान राखिन्छ तर मनपरी चर प्रभावकारी हुँदैन: टेम्प्लेटले त्यसलाई प्रयोग गर्नुपर्छ। नमुनाको समीक्षा गर्नुहोस् [नेटवर्क अलगावसम्बन्धी मार्गदर्शिका](https://github.com/Azure-Samples/azure-search-openai-demo/blob/main/docs/deploy_private.md) सार्वजनिक पहुँच बन्द गर्नुअघि, र पूर्वाधार परिवर्तन लागू गर्न प्रयोग गर्नुहोस् `azd up` OpenAI SKU `S0` ले मात्र मोडेलको थ्रुपुट निर्धारण गर्दैन; मोडेल डिप्लोयमेन्टको प्रकार र क्षमता पनि महत्त्वपूर्ण हुन्छ।

### **प्रयोगशाला अभ्यास 3.1: लागत अनुकूलन**

**चुनौती**: कम लागतमा विकास गर्न मिल्ने गरी टेम्प्लेट कन्फिगर गर्नुहोस्।

**कार्यहरू:**
1. अस्थायी कार्यशाला वातावरण छान्नुहोस्: `azd env select myai-workshop`.
2. हालको Search SKU र मोडेल क्षमता टिपोट गर्नुहोस् `infra/main.parameters.json` र चयन गरिएको वातावरण।
3. मोडेल पुष्टि गरेपछि तलका समर्थित इनपुटहरू प्रयोग गर्नुहोस्/क्षेत्रको कोटा:
   ```bash
   azd env set AZURE_SEARCH_SERVICE_SKU basic
   azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
   azd up
   ```
4. पोर्टलमा Search SKU र डिप्लोयमेन्ट क्षमता प्रमाणित गर्नुहोस् र मूल्य निर्धारण क्याल्कुलेटर प्रयोग गरी भिन्नता अनुमान गर्नुहोस्। बिलिङ डेटा तुरुन्त अद्यावधिक हुने अपेक्षा नगर्नुहोस्।

**सफलताका मापदण्डहरू:** Search ले Basic प्रयोग गर्छ, च्याट डिप्लोयमेन्टमा अनुरोध गरिएको समर्थित क्षमता छ, र अनुप्रयोगले नमुना प्रश्नको जवाफ दिन्छ। क्षमता `10` टोकन मूल्यमा छुट होइन, दर-सीमा निर्धारण गर्ने बाँडफाँट हो। Search तह परिवर्तन गर्न प्रतिबन्ध हुन सक्छ वा स्रोत पुनः सिर्जना गर्नुपर्ने हुन सक्छ; उत्पादन स्रोतहरूमा प्रयोग नगर्नुहोस्। F0 सेवा-विशिष्ट हो र Azure OpenAI को मोडेल SKU होइन।

## मोड्युल 4: सुरक्षा र उत्पादन वातावरणका उत्कृष्ट अभ्यासहरू

### चरण 4.1: प्रमाणपत्रहरूको सुरक्षित व्यवस्थापन

**हालको चुनौती**: धेरै AI अनुप्रयोगहरूले API कुञ्जीहरू कोडमा राख्छन् वा असुरक्षित भण्डारण प्रयोग गर्छन्।

**AZD समाधान**: Managed Identity + Key Vault एकीकरण।

1. **आफ्नो टेम्प्लेटमा सुरक्षा कन्फिगरेसन समीक्षा गर्नुहोस्:**
```bash
# Look for Key Vault and Managed Identity configuration
grep -r "keyVault\|managedIdentity" infra/
```

2. **Managed Identity ले काम गरिरहेको पुष्टि गर्नुहोस्:**
```bash
# For the sample's default Container Apps host
az containerapp identity show --name YOUR_CONTAINER_APP_NAME --resource-group YOUR_RG
```

### चरण 4.2: नेटवर्क सुरक्षा

1. **निजी एन्डपोइन्टहरू सक्षम गर्नुहोस्** नमुनाले समर्थन गर्ने नेटवर्क कन्फिगरेसन प्रयोग गरी (पहिल्यै कन्फिगर गरिएको छैन भने).

आफ्नै टेम्प्लेटका लागि, यो उदाहरणात्मक अंशले OpenAI एन्डपोइन्ट जडान देखाउँछ। यसका लागि VNet, निजी DNS कन्फिगरेसन र अनुप्रयोग जडान पनि चाहिन्छ; निजी-एन्डपोइन्ट मोड्युलहरू पहिल्यै भएको नमुनामा यसलाई जस्ताको तस्तै नटाँस्नुहोस्:
```bicep
// Private endpoint for OpenAI
resource openAIPrivateEndpoint 'Microsoft.Network/privateEndpoints@2023-04-01' = {
  name: 'pe-openai-${uniqueString(resourceGroup().id)}'
  location: location
  properties: {
    subnet: {
      id: vnet.properties.subnets[0].id
    }
    privateLinkServiceConnections: [
      {
        name: 'openai-connection'
        properties: {
          privateLinkServiceId: openAIAccount.id
          groupIds: ['account']
        }
      }
    ]
  }
}
```

### चरण 4.3: अनुगमन र अवलोकनयोग्यता

1. **Application Insights कन्फिगर गर्नुहोस्:**
```bash
# Application Insights should be automatically configured
# Check the configuration:
az monitor app-insights component show --app YOUR_APP_INSIGHTS_NAME --resource-group YOUR_RG
```

2. **नमुनाको Application Insights एकीकरण सक्षम गर्नुहोस्:**
```bash
azd env set AZURE_USE_APPLICATION_INSIGHTS true
azd up
azd monitor --overview
```

नमुनाको इन्स्ट्रुमेन्टेसनले टेलिमेट्री पठाउँछ; मनपरी `OPENAI_MONITOR_ENABLED` सेटिङले AI मेट्रिक्स सक्षम गर्दैन। मोडेल कल, विलम्बता, विफलता र टोकन प्रयोगका लागि ट्रेसहरू समीक्षा गर्नुहोस्, र संवेदनशील प्रम्प्ट वा जवाफहरू रेकर्ड नगर्नुहोस्।

### **प्रयोगशाला अभ्यास 4.1: सुरक्षा अडिट**

**कार्य**: आफ्नो डिप्लोयमेन्टमा सुरक्षाका उत्कृष्ट अभ्यासहरू छन् कि छैनन् समीक्षा गर्नुहोस्।

**जाँचसूची:**
- [ ] कोड वा कन्फिगरेसनमा हार्डकोड गरिएका गोप्य कुराहरू छैनन्
- [ ] सेवादेखि सेवासम्मको प्रमाणीकरणका लागि Managed Identity प्रयोग गरिएको छ
- [ ] Key Vault मा संवेदनशील कन्फिगरेसन भण्डारण गरिएको छ
- [ ] नेटवर्क पहुँच उचित रूपमा सीमित गरिएको छ
- [ ] अनुगमन र लगिङ सक्षम छन्

## मोड्युल 5: आफ्नै AI अनुप्रयोग रूपान्तरण गर्ने

### चरण 5.1: मूल्याङ्कन कार्यपत्र

**आफ्नो अनुप्रयोग रूपान्तरण गर्नुअघि**, यी प्रश्नहरूको उत्तर दिनुहोस्:

1. **अनुप्रयोग संरचना:**
   - तपाईंको अनुप्रयोगले कुन AI सेवाहरू प्रयोग गर्छ?
   - यसलाई कुन कम्प्युट स्रोतहरू चाहिन्छ?
   - के यसलाई डाटाबेस चाहिन्छ?
   - सेवाहरूबीच के-कस्ता निर्भरताहरू छन्?

2. **सुरक्षा आवश्यकताहरू:**
   - तपाईंको अनुप्रयोगले कुन संवेदनशील डेटा सम्हाल्छ?
   - तपाईंसँग अनुपालनका के-कस्ता आवश्यकताहरू छन्?
   - के तपाईंलाई निजी नेटवर्किङ चाहिन्छ?

3. **स्केलिङ आवश्यकताहरू:**
   - तपाईंले कस्तो लोड अपेक्षा गर्नुभएको छ?
   - के तपाईंलाई स्वतः-स्केलिङ चाहिन्छ?
   - के क्षेत्रसम्बन्धी आवश्यकताहरू छन्?

### चरण 5.2: आफ्नो AZD टेम्प्लेट सिर्जना गर्नुहोस्

**आफ्नो अनुप्रयोग रूपान्तरण गर्न यो ढाँचा अपनाउनुहोस्:**

**केवल आधारभूत संरचना:** यस खण्डमा API/वेब अनुप्रयोगको स्रोत, होस्ट पूर्वाधार, मोडेल डिप्लोयमेन्ट, पहिचान/RBAC वा तयार `main.parameters.json`. स्रोत-समूह स्कोपको Bicep ले मोड्युलहरू संयोजन गर्ने उदाहरण दिन्छ; सामान्य AZD सदस्यता-स्कोपको प्रवेशबिन्दुले स्रोत समूह सिर्जना गरी त्यही स्कोपमा यसलाई आह्वान गर्नुपर्छ। यी अंशहरू मात्र नक्कल गरेपछि `azd up` ले पूर्ण अनुप्रयोग डिप्लोय गर्ने अपेक्षा नगर्नुहोस्। चलाउन मिल्ने आधारका लागि, मोड्युल 1 को RAG टेम्प्लेट प्रयोग गरिरहनुहोस्।

1. **आधारभूत संरचना सिर्जना गर्नुहोस्:**
```bash
mkdir my-ai-app-azd
cd my-ai-app-azd

# Initialize AZD template
azd init --template minimal .
```

2. **azure.yaml सिर्जना गर्नुहोस्:**
```yaml
# Metadata
name: my-ai-app
metadata:
  template: my-ai-app-template@0.0.1-beta

# Services definition
services:
  api:
    project: ./api
    host: containerapp
  web:
    project: ./web
    host: staticwebapp
    
# Hooks for custom deployment logic  
hooks:
  predeploy:
    shell: sh
    run: echo "Preparing AI models..."
```

3. **पूर्वाधार टेम्प्लेटहरू सिर्जना गर्नुहोस्:**

**infra/main.bicep** - मुख्य टेम्प्लेट:
```bicep
@description('Primary location for all resources')
param location string = resourceGroup().location

@description('Name of the OpenAI service')
param openAIServiceName string = 'openai-${uniqueString(resourceGroup().id)}'

// Your AI services here
module openAI 'modules/openai.bicep' = {
  name: 'openai'
  params: {
    name: openAIServiceName
    location: location
  }
}
```

**infra/modules/openai.bicep** - OpenAI मोड्युल:
```bicep
@description('Name of the OpenAI service')
param name string

@description('Location for the OpenAI service')
param location string

resource openAIAccount 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: name
  location: location
  kind: 'OpenAI'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: name
    disableLocalAuth: true
  }
}

output endpoint string = openAIAccount.properties.endpoint
output name string = openAIAccount.name
```

### **प्रयोगशाला अभ्यास 5.1: टेम्प्लेट निर्माण चुनौती**

**चुनौती**: कागजात प्रशोधन गर्ने AI अनुप्रयोगका लागि AZD टेम्प्लेट सिर्जना गर्नुहोस्।

**आवश्यकताहरू:**
- सामग्री विश्लेषणका लागि Microsoft Foundry Models
- OCR का लागि Document Intelligence
- कागजात अपलोडका लागि Storage Account
- प्रशोधन तर्कका लागि Function App
- प्रयोगकर्ता इन्टरफेसका लागि वेब अनुप्रयोग

**थप अङ्क:**
- उचित त्रुटि व्यवस्थापन थप्नुहोस्
- लागत अनुमान समावेश गर्नुहोस्
- अनुगमन ड्यासबोर्डहरू सेट अप गर्नुहोस्

## मोड्युल 6: सामान्य समस्याहरूको समाधान

### सामान्य डिप्लोयमेन्ट समस्याहरू

#### समस्या 1: OpenAI सेवाको कोटा सकियो
**लक्षणहरू:** कोटा त्रुटिका कारण डिप्लोयमेन्ट असफल हुन्छ
**समाधानहरू:**
```bash
# Check current quotas
az cognitiveservices usage list --location eastus

# Request quota increase, OR try a new disposable environment in another region.
# Azure resources cannot be relocated merely by changing AZURE_LOCATION.
azd env new myai-quota-test
azd env set AZURE_LOCATION westus2
azd up
```

#### समस्या 2: क्षेत्रमा मोडेल उपलब्ध छैन
**लक्षणहरू:** AI जवाफहरू असफल हुन्छन् वा मोडेल डिप्लोयमेन्टमा त्रुटि आउँछ
**समाधानहरू:**
```bash
# Check model availability by region
az cognitiveservices model list --location eastus

# Update to available model
azd env set AZURE_OPENAI_CHATGPT_MODEL gpt-4.1-mini
azd up
```

#### समस्या 3: अनुमति समस्या
**लक्षणहरू:** AI सेवाहरू कल गर्दा 403 Forbidden त्रुटिहरू आउँछन्
**समाधानहरू:**
```bash
# Check role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Add missing roles
az role assignment create \
  --assignee YOUR_PRINCIPAL_ID \
  --role "Cognitive Services OpenAI User" \
  --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG
```

### कार्यक्षमता समस्या

#### समस्या 4: AI जवाफ आउन ढिलो हुनु
**जाँचका चरणहरू:**
1. कार्यक्षमता मेट्रिक्सका लागि Application Insights जाँच गर्नुहोस्
2. Azure पोर्टलमा OpenAI सेवाका मेट्रिक्स समीक्षा गर्नुहोस्
3. नेटवर्क जडान र विलम्बता प्रमाणित गर्नुहोस्

**समाधानहरू:**
- बारम्बार आउने क्वेरीहरूका लागि क्यासिङ लागू गर्नुहोस्
- आफ्नो प्रयोगअनुसार उपयुक्त OpenAI मोडेल प्रयोग गर्नुहोस्
- मोडेल RPM जाँच गरेपछि मात्र अनुप्रयोगका रेप्लिकाहरू स्केल गर्नुहोस्/TPM सीमाहरू; Azure OpenAI डिप्लोयमेन्टमा सामान्य डाटाबेस-शैलीको "read replica" सेटिङ उपलब्ध हुँदैन

### **प्रयोगशाला अभ्यास 6.1: डिबगिङ चुनौती**

**परिदृश्य**: तपाईंको डिप्लोयमेन्ट सफल भयो, तर अनुप्रयोगले 500 त्रुटिहरू फर्काउँछ।

**डिबगिङका कार्यहरू:**
1. अनुप्रयोगका लगहरू जाँच गर्नुहोस्
2. सेवा जडान प्रमाणित गर्नुहोस्
3. प्रमाणीकरण परीक्षण गर्नुहोस्
4. कन्फिगरेसन समीक्षा गर्नुहोस्

**प्रयोग गर्ने उपकरणहरू:**
- `azd show` डिप्लोयमेन्टको संक्षिप्त विवरणका लागि
- विस्तृत सेवा लगहरूका लागि Azure पोर्टल
- एप्लिकेसन टेलिमेट्रीका लागि Application Insights

## मोड्युल ७: अनुगमन र अनुकूलन

### चरण ७.१: व्यापक अनुगमन सेटअप गर्नुहोस्

1. **अनुकूलित ड्यासबोर्डहरू बनाउनुहोस्:**

Azure पोर्टलमा जानुहोस् र निम्नसहितको ड्यासबोर्ड बनाउनुहोस्:
- OpenAI अनुरोधको सङ्ख्या र विलम्बता
- एप्लिकेसन त्रुटि दरहरू
- स्रोतसाधनको उपयोग
- लागतको अनुगमन

2. **अलर्टहरू सेटअप गर्नुहोस्:**
```bash
# Failed-request count on the Application Insights component (not a percentage)
az monitor metrics alert create \
  --name "AI-App-Failed-Requests" \
  --resource-group YOUR_RG \
  --scopes YOUR_APPLICATION_INSIGHTS_RESOURCE_ID \
  --condition "count requests/failed > 10" \
  --window-size 5m \
  --evaluation-frequency 1m \
  --description "More than 10 failed requests in five minutes"
```

कम्पोनेन्टले अनुरोध टेलिमेट्री उत्पन्न गर्छ भनी पुष्टि गर्नुहोस् र सूचना आवश्यक भएमा एउटा एक्सन समूह थप्नुहोस्। मेट्रिक गणना हो, असफलताको प्रतिशत होइन; दरमा आधारित अलर्टका लागि उपयुक्त क्वेरी र हर आवश्यक पर्छ।

### चरण ७.२: लागत अनुकूलन

1. **हालका लागतहरू विश्लेषण गर्नुहोस्:**
```bash
# Set a recent reporting window supported by your billing account.
az consumption usage list --start-date YYYY-MM-DD --end-date YYYY-MM-DD
```

मितिका प्लेसहोल्डरहरू बदल्नुहोस्। उपभोग API को समर्थन बिलिङ सम्झौताअनुसार फरक हुन्छ; उपयोगका विवरण उपलब्ध नभएमा पोर्टलको Cost Management प्रयोग गर्नुहोस्। लागतका विवरणहरू ढिलो गरी अद्यावधिक हुन्छन्, तिनलाई वास्तविक समयको परीक्षण मापदण्ड नमान्नुहोस्।

2. **लागत नियन्त्रण लागू गर्नुहोस्:**
- बजेट अलर्टहरू सेटअप गर्नुहोस्
- अटोस्केलिङ नीतिहरू प्रयोग गर्नुहोस्
- अनुरोध क्यासिङ लागू गर्नुहोस्
- OpenAI को टोकन उपयोग अनुगमन गर्नुहोस्

### **प्रयोगशाला अभ्यास ७.१: कार्यसम्पादन अनुकूलन**

**कार्य**: आफ्नो AI एप्लिकेसनलाई कार्यसम्पादन र लागत दुवैका लागि अनुकूलित गर्नुहोस्।

**सुधार गर्नुपर्ने मेट्रिकहरू:**
- औसत प्रतिक्रिया समय २०% ले घटाउनुहोस्
- मासिक लागत १५% ले घटाउनुहोस्
- ९९.९% उपलब्धताको SLO र मापन अवधि परिभाषित गर्नुहोस् (छोटो प्रयोगशालाले मासिक अपटाइम प्रमाणित गर्न सक्दैन)

**प्रयास गर्न सकिने रणनीतिहरू:**
- प्रतिक्रिया क्यासिङ लागू गर्नुहोस्
- टोकनको प्रभावकारी उपयोगका लागि प्रॉम्प्टहरू अनुकूलित गर्नुहोस्
- उपयुक्त कम्प्युट SKU हरू प्रयोग गर्नुहोस्
- उचित अटोस्केलिङ सेटअप गर्नुहोस्

## अन्तिम चुनौती: सुरुदेखि अन्त्यसम्मको कार्यान्वयन

### चुनौतीको परिदृश्य

यो एउटा **वैकल्पिक आर्किटेक्चर/डिजाइन चुनौती**, हो, उपलब्ध गराइएको चलाउन मिल्ने अभ्यास वा उत्पादन प्रमाणीकरण होइन। AI-सञ्चालित ग्राहक सेवा च्याटबोटको प्रस्ताव राख्नुहोस् र थप कार्यान्वयन तथा प्रमाण आवश्यक पर्ने आवश्यकताहरू दस्तावेज गर्नुहोस्:

**कार्यात्मक आवश्यकताहरू:**
- ग्राहकसँगको अन्तरक्रियाका लागि वेब इन्टरफेस
- प्रतिक्रियाका लागि Microsoft Foundry Models सँगको एकीकरण
- Azure AI Search प्रयोग गरी कागजात खोज्ने क्षमता
- विद्यमान ग्राहक डेटाबेससँगको एकीकरण
- बहुभाषिक समर्थन

**गैर-कार्यात्मक आवश्यकताहरू:**
- एकै समयमा १००० प्रयोगकर्ता धान्ने
- ९९.९% अपटाइम SLA
- SOC 2 अनुपालन
- यसअन्तर्गतको लागत $500/महिना
- धेरै वातावरणमा डिप्लोय गर्नुहोस् (dev, staging, prod)

यी काल्पनिक सरोकारवाला सीमाहरू हुन्, एकैसाथ सुनिश्चित गरिएका नतिजा होइनन्। लागत अनुमान गर्नुअघि अनुरोध दर, प्रॉम्प्ट/र आउटपुटको आकार तथा सत्रको अवधि परिभाषित गर्नुहोस्; एकै समयमा १,००० प्रयोगकर्ता हुनु मात्रले कार्यभार स्थापित गर्दैन वा $५०० को बजेट सम्भव छ भन्ने प्रमाणित गर्दैन। SOC 2 संस्थागत अडिटको नतिजा हो, AZD टेम्प्लेटबाट सक्षम गरिने विकल्प होइन। सम्झौताहरू पहिचान गर्नुहोस् र प्रमाणका आधारमा अव्यवहार्य सीमाहरू अस्वीकार गर्नुहोस्।

### कार्यान्वयनका चरणहरू

1. **आर्किटेक्चर डिजाइन गर्नुहोस्**
2. **AZD टेम्प्लेट बनाउनुहोस्**
3. **सुरक्षा उपायहरू लागू गर्नुहोस्**
4. **अनुगमन र अलर्टिङ सेटअप गर्नुहोस्**
5. **डिप्लोयमेन्ट पाइपलाइनहरू बनाउनुहोस्**
6. **समाधान दस्तावेज गर्नुहोस्**

### मूल्याङ्कनका मापदण्डहरू

- ✅ **कार्यक्षमता**: कार्यान्वयन गरिएका क्षमताहरू प्रदर्शन गरिएका छन् र बाँकी रहेका कमीहरू स्पष्ट छन्?
- ✅ **सुरक्षा**: उत्तम अभ्यासहरू लागू गरिएका छन्?
- ✅ **स्केलेबिलिटी**: के यसले कार्यभार धान्न सक्छ?
- ✅ **मर्मतयोग्यता**: कोड र पूर्वाधार राम्रोसँग व्यवस्थित छन्?
- ✅ **लागत**: के यो बजेटभित्र रहन्छ?

## थप स्रोतहरू

### Microsoft का दस्तावेजहरू
- [Azure Developer CLI का दस्तावेजहरू](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Microsoft Foundry Models सेवाका दस्तावेजहरू](https://learn.microsoft.com/azure/cognitive-services/openai/)
- [Microsoft Foundry का दस्तावेजहरू](https://learn.microsoft.com/azure/ai-studio/)

### नमुना टेम्प्लेटहरू
- [Microsoft Foundry Models च्याट एप](https://github.com/Azure-Samples/azure-search-openai-demo)
- [OpenAI च्याट एपको द्रुत सुरुवात](https://github.com/Azure-Samples/openai-chat-app-quickstart)
- [Contoso च्याट](https://github.com/Azure-Samples/contoso-chat)

### समुदायका स्रोतहरू
- [Microsoft Foundry Discord](https://discord.gg/microsoft-azure)
- [Azure Developer CLI GitHub](https://github.com/Azure/azure-dev)
- [उत्कृष्ट AZD टेम्प्लेटहरू](https://azure.github.io/awesome-azd/)

## 🎓 समापन जाँचबिन्दु

बधाई छ! तपाईंले AI Workshop Lab पूरा गर्नुभएको छ। अब तपाईंले निम्न काम गर्न सक्नुपर्छ:

- ✅ विद्यमान AI एप्लिकेसनलाई AZD टेम्प्लेटमा कसरी अनुकूलित गर्ने भनेर व्याख्या गर्ने
- ✅ AI सन्दर्भ एप्लिकेसन डिप्लोय र परीक्षण गर्ने
- ✅ AI कार्यभारका लागि उत्तम सुरक्षा अभ्यासहरू लागू गर्ने
- ✅ AI एप्लिकेसनको कार्यसम्पादन अनुगमन र अनुकूलन गर्ने
- ✅ सामान्य डिप्लोयमेन्ट समस्याहरूको निवारण गर्ने

**सफा गर्नुहोस्:** चलाउनुहोस् `azd env list`र यस प्रयोगशालामा सिर्जना गरिएका प्रत्येक अस्थायी वातावरण चयन गर्नुहोस् (`myai-workshop`र डिप्लोय गरिएको भए `myai-production`/`myai-quota-test`)र चलाउनुहोस् `azd down` प्रत्येकमा। मेटाउने योजना समीक्षा गर्नुहोस्; वातावरणको स्थानीय कन्फिगरेसन मात्र मेटाउँदा Azure स्रोतसाधनहरू मेटिँदैनन्। नबुझी `--purge` नगर्नुहोस्, किनकि सफ्ट-डिलिट गरिएका स्रोतसाधनहरू हटाउने कार्य उल्टाउन नसकिने हुन सक्छ।

### अर्का चरणहरू
1. यी ढाँचाहरू आफ्नै AI परियोजनाहरूमा लागू गर्नुहोस्
2. समुदायलाई टेम्प्लेटहरू योगदान गर्नुहोस्
3. निरन्तर सहयोगका लागि Microsoft Foundry Discord मा सहभागी हुनुहोस्
4. बहु-क्षेत्रीय डिप्लोयमेन्टजस्ता उन्नत विषयहरू अन्वेषण गर्नुहोस्

---

**कार्यशालाबारे प्रतिक्रिया**: आफ्नो अनुभव साझा गरेर यो कार्यशाला सुधार्न हामीलाई सहयोग गर्नुहोस् [Microsoft Foundry Discord #Azure च्यानल](https://discord.gg/microsoft-azure).

---

**अध्याय नेभिगेसन:**
- **📚 पाठ्यक्रमको गृहपृष्ठ**: [AZD शुरुआतीहरूका लागि](../../README.md)
- **📖 हालको अध्याय**: अध्याय २ - AI-प्रथम विकास
- **⬅️ अघिल्लो**: [AI मोडेल डिप्लोयमेन्ट](ai-model-deployment.md)
- **➡️ अर्को**: [उत्पादनमा AI का उत्तम अभ्यासहरू](../chapter-08-production/production-ai-practices.md)
- **🚀 अर्को अध्याय**: [अध्याय ३: कन्फिगरेसन](../chapter-03-configuration/configuration.md)

**मद्दत चाहियो??** AZD र AI डिप्लोयमेन्टबारे सहयोग र छलफलका लागि हाम्रो समुदायमा सहभागी हुनुहोस्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->