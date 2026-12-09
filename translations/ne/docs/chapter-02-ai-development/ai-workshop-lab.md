# एआई कार्यशाला ल्याब: तपाईंको AI समाधानहरू AZD-डिप्लोयबल बनाउने

**अध्याय नेविगेसन:**
- **📚 कोर्स होम**: [शुरुआतीहरूका लागि AZD](../../README.md)
- **📖 वर्तमान अध्याय**: अध्याय २ - AI-प्रथम विकास
- **⬅️ अघिल्लो**: [AI मोडल डिप्लोयमेन्ट](ai-model-deployment.md)
- **➡️ अर्को**: [उत्पादन AI सर्वश्रेष्ठ अभ्यासहरू](../chapter-08-production/production-ai-practices.md)
- **🚀 अर्को अध्याय**: [अध्याय ३: कन्फिगरेसन](../chapter-03-configuration/configuration.md)

## कार्यशाला अवलोकन

यो व्यावहारिक ल्याबले विकासकर्ताहरूलाई एउटा अवस्थित AI टेम्प्लेट लिएर Azure Developer CLI (AZD) प्रयोग गरी डिप्लोय गर्ने प्रक्रियामा मार्गदर्शन गर्छ। तपाईं Microsoft Foundry सेवाहरूको प्रयोग गरेर उत्पादन AI डिप्लोयमेन्टका आवश्यक ढाँचाहरू सिक्नु हुनेछ।

> **रिलिज समीक्षा (2026-11-04):** AZD कमाण्ड मार्गदर्शन र नमूना कन्फिगरेसन नामहरू `azd` `1.37.2` रिलिज र लिंक गरिएको नमूनाको वर्तमान कन्फिगरेसन विरूद्ध जाँच गरिएको थियो। यो एक दस्तावेज समीक्षा हो, प्रत्यक्ष डिप्लोयमेन्ट प्रमाणीकरण होइन। RAG ल्याबले एजेन्ट एक्सटेन्सन आवश्यक पर्दैन; एजेन्ट मूल्याङ्कनका लागि, छुट्टै `azure.ai.evaluations` एक्सटेन्सन र [वर्तमान मूल्याङ्कन कार्यप्रवाह](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) प्रयोग गर्नुहोस्, पुरानो एजेन्ट मूल्याङ्कन कमाण्डहरू होइन।

**अवधि:** २-३ घण्टा  
**स्तर:** मध्यम  
**पूर्व आवश्यकताहरू:** आधारभूत Azure ज्ञान, AI/ML अवधारणाहरूको परिचय

## 🎓 सिक्ने लक्ष्यहरू

यस कार्यशालाको अन्त्यसम्म, तपाईं सक्षम हुनुहुनेछ:
- ✅ अवस्थित AI AZD टेम्प्लेट अन्वेषण गर्ने र आफ्नै अनुप्रयोगको रूपान्तरण योजना बनाउने
- ✅ AZD सँग Microsoft Foundry सेवाहरू कन्फिगर गर्ने
- ✅ AI सेवाहरूको लागि सुरक्षित प्रमाणपत्र व्यवस्थापन कार्यान्वयन गर्ने
- ✅ अनुगमनसहित AI सन्दर्भ अनुप्रयोग डिप्लोय गर्ने
- ✅ सामान्य AI डिप्लोयमेन्ट समस्याहरू समाधान गर्ने

## पूर्व आवश्यकताहरू

### आवश्यक उपकरणहरू
- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd) इन्स्टल गरिएको हुनुपर्छ
- [Azure CLI](https://docs.microsoft.com/cli/azure/install-azure-cli) इन्स्टल गरिएको हुनुपर्छ
- [Git](https://git-scm.com/) इन्स्टल गरिएको हुनुपर्छ
- कोड सम्पादक (VS Code सिफारिस गरिएको)

यी कमाण्ड ब्लकहरूले Bash सिन्ट्याक्स प्रयोग गर्छन् (लाइन जारी राख्नेहरू सहित र `grep`)। Windows मा, Git Bash/WSL प्रयोग गर्नुहोस् वा तिनीहरूलाई PowerShell मा अनुवाद गर्नुहोस्। साथै, [नमूना स्थानीय वातावरण सेटअप](https://github.com/Azure-Samples/azure-search-openai-demo#local-environment) मा सूचीबद्ध भाषा, प्याकेज-प्रबन्धक र कन्टेनर उपकरणहरू स्थापना गर्नुहोस्।

### Azure स्रोतहरू
- स्रोत प्रावधान र भूमिका-नियुक्ति अनुमति भएका Azure सदस्यता (Contributor मात्रले RBAC नियुक्तिहरू सिर्जना गर्न सक्दैन; प्रमाणित भूमिका प्रशासक वा नमूनाको दस्तावेजीकृत बराबर प्रयोग गर्नुहोस्)
- Microsoft Foundry Models सेवाहरू पहुँच (वा पहुँचको अनुरोध गर्ने क्षमता)
- स्रोत समूह सिर्जना गर्ने अनुमति

### ज्ञान पूर्व आवश्यकताहरू
- Azure सेवाहरूको आधारभूत बुझाई
- कमाण्ड-लाइन इन्टरफेसहरूमा परिचित हुनु
- आधारभूत AI/ML अवधारणाहरू (API हरू, मोडलहरू, प्रम्प्टहरू)

## ल्याब सेटअप

### चरण १: वातावरण तयारी

1. **उपकरण स्थापना पुष्टि गर्नुहोस्:**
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

यदि तपाईं धेरै टेनेन्टहरूमा काम गर्नुहुन्छ वा तपाईंको सदस्यता स्वचालित रूपमा पहिचान गरिंदैन भने, `azd auth login --tenant-id <tenant-id>` संग पुन: प्रयास गर्नुहोस्।

2. **वर्कशप रिपोजिटरी क्लोन गर्नुहोस्:**
```bash
git clone https://github.com/Azure-Samples/azure-search-openai-demo
cd azure-search-openai-demo
```

## मोड्युल १: AI अनुप्रयोगहरूको लागि AZD संरचना बुझ्न

### AI AZD टेम्पलेटको संरचना

AI तयार AZD टेम्पलेटमा प्रमुख फाइलहरूको अन्वेषण गर्नुहोस्:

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

जाँच गरिएको नमूना परिवर्तन हुन सक्छ; `.azure/` वातावरण सुरू भएपछि देखिन्छ, आवश्यक छैन कि नयाँ क्लोनमा। यो योजनासँग मेल खाने नराम्रो सङ्ग्रहिका सिर्जना गर्नुको सट्टा वास्तविक चेकआउटको जाँच गर्नुहोस्।

### **ल्याब अभ्यास १.१: कन्फिगरेसन अन्वेषण गर्नुहोस्**

1. **azure.yaml फाइल जाँच गर्नुहोस्:**
```bash
cat azure.yaml
```

**हेर्नुपर्ने कुराहरू:**
- AI कम्पोनेन्टहरूको सेवा परिभाषाहरू
- वातावरण चरनको नक्सा
- होस्ट कन्फिगरेसनहरू

2. **main.bicep पूर्वाधार समीक्षा गर्नुहोस्:**
```bash
cat infra/main.bicep
```

**पहिचान गर्नुपर्ने मुख्य AI ढाँचाहरू:**
- Microsoft Foundry Models सेवा प्रावधान
- Azure AI Search एकीकरण
- सुरक्षित की प्रबंधन
- नेटवर्क सुरक्षा कन्फिगरेसनहरू

### **चर्चा बिन्दु:** यी ढाँचाहरू AI का लागि किन महत्वपूर्ण छन्

- **सेवा निर्भरताहरू**: AI एपहरू प्रायः धेरै समन्वित सेवाहरू आवश्यक पर्छ
- **सुरक्षा**: API कुञ्जी र अन्तविन्दुहरू सुरक्षित व्यवस्थापन आवश्यक हुन्छ
- **स्तरवृद्धि**: AI कार्यभारहरूको अनन्य स्तरवृद्धि आवश्यकताहरू हुन्छन्
- **खर्च व्यवस्थापन**: AI सेवाहरू उचित रूपमा कन्फिगर नगरिए महँगो हुन सक्छ

## मोड्युल २: पहिलो AI एप्लिकेशन तैनाथ गर्नुहोस्

### चरण २.१: वातावरण आरम्भ गर्नुहोस्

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

### चरण २.२: पूर्वाधार र एप्लिकेशन तैनाथ गर्नुहोस्

1. **AZD सँग तैनाथ गर्नुहोस्:**
```bash
azd up
```

**`azd up` को समयमा के हुन्छ:**
- ✅ Microsoft Foundry Models सेवा प्रावधान गर्दछ
- ✅ Azure AI Search सेवा सिर्जना गर्दछ
- ✅ ब्याकएन्ड र बन्डल गरिएको फ्रन्टएन्डको लागि Azure Container Apps सेटअप गर्दछ (हालको नमूना पूर्वनिर्धारित)
- ✅ नेटवर्किङ र सुरक्षा कन्फिगर गर्दछ
- ✅ एप्लिकेशन कोड तैनाथ गर्दछ
- ✅ अनुगमन र लगिङ सेटअप गर्दछ

2. **तैनाथी प्रगति अनुगमन गर्नुहोस्** र सिर्जना हुदै गरेका स्रोतहरू नोट गर्नुहोस्।

### चरण २.३: तपाईँको तैनाथी प्रमाणित गर्नुहोस्

1. **तैनाथ स्रोतहरू जाँच गर्नुहोस्:**
```bash
azd show
```

2. **तैनाथ गरिएको एप्लिकेशन खोल्नुहोस्:**
```bash
azd show
```

आउटपुटमा देखाइएको `azd show` वेब अन्त बिन्दु खोल्नुहोस्।

3. **AI कार्यक्षमता परीक्षण गर्नुहोस्:**
   - वेब आवेदनमा जानुहोस्
   - नमूना प्रश्नहरू प्रयास गर्नुहोस्
   - AI प्रतिक्रियाहरू काम गरिरहेका छन् भनी पुष्टि गर्नुहोस्

### **प्रयोगशाला अभ्यास २.१: समस्या समाधान अभ्यास**

**परिदृश्य**: तपाईँको तैनाती सफल भयो तर AI प्रतिक्रिया दिँदैन।

**सामान्य समस्या जाँच गर्न:**
1. **प्रमाणीकरण**: प्रबन्धित पहिचान र भुमिका असाइनमेन्टहरू जाँच गर्नुहोस्; केवल API कुञ्जीहरू मात्र जाँच्नुहोस् यदि तपाईँले जानाजानी कुञ्जी-आधारित प्रमाणीकरण सक्षम गर्नुभएको हो भने
2. **मोडेल उपलब्धता**: तपाइँको क्षेत्रले मोडेललाई समर्थन गर्छ कि गर्दैन जाँच गर्नुहोस्
3. **नेटवर्क कनेक्टिविटी**: सेवा बीच सञ्चार सम्भव छ कि छैन सुनिश्चित गर्नुहोस्
4. **RBAC अनुमति**: आवेदनले OpenAI पहुँच गर्न सक्छ कि सक्दैन भनेर पुष्टि गर्नुहोस्

**डिबगिंग आदेशहरू:**
```bash
# Check environment variables
azd env get-values

# Open the selected environment's logging view
azd monitor --logs

# Check OpenAI deployment status
az cognitiveservices account deployment list --name YOUR_OPENAI_NAME --resource-group YOUR_RG
```

## मोड्युल ३: तपाईँका आवश्यकताहरूका लागि AI अनुप्रयोगहरू अनुकूलन गर्दै

### चरण ३.१: AI कन्फिगरेसन परिमार्जन गर्नुहोस्

१. **OpenAI मोडेल अपडेट गर्नुहोस्:**
```bash
# Change to a different model (if available in your region)
azd env set AZURE_OPENAI_CHATGPT_MODEL gpt-4.1

# Apply the model infrastructure change, then deploy the application
azd up
```

२. **थप AI सेवाहरू थप्नुहोस्:**

Document Intelligence थप्न `infra/main.bicep` सम्पादन गर्नुहोस्:

तल दिइएको एक उदाहरण हो, पूर्ण टेम्प्लेट होइन। नमूना पहिले नै कागजात-प्रक्रिया गर्ने सेवाहरूहरु प्रावधान गरेको हुन सक्छ: दोहोरो स्रोत थप्नु अघि यसको हालको पूर्वाधार निरीक्षण गर्नुहोस्। अनुकूलन थपहरू आउटपुटहरू, पहिचानहरू, र आवेदन कन्फिगरेसन समावेश गर्न आवश्यक छ।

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

### चरण ३.२: वातावरण-विशिष्ट कन्फिगरेसनहरू

**शुभ अभ्यास**: विकास र उत्पादनका लागि फरक कन्फिगरेसनहरू।

१. **उत्पादन वातावरण सिर्जना गर्नुहोस्:**
```bash
azd env new myai-production
```

२. **उत्पादन-विशिष्ट प्यारामिटरहरू सेट गर्नुहोस्:**
```bash
# Use the sample's actual Search SKU parameter
azd env set AZURE_SEARCH_SERVICE_SKU standard

# Enable private endpoints using the sample's parameter
azd env set AZURE_USE_PRIVATE_ENDPOINT true
```

यी नामहरू नमूनाको [main.parameters.json](https://github.com/Azure-Samples/azure-search-openai-demo/blob/main/infra/main.parameters.json) बाट आएका हुन्। `azd env set` एउटा मान भण्डारण गर्दछ तर कुनै मनमानी भ्यारेबललाई प्रभावकारी बनाउँदैन: टेम्प्लेटले यसलाई उपभोग गर्नुपर्छ। सार्वजनिक पहुँच अक्षम गर्नु अघि नमूनाको [नেটवर्क एक्लोपन मार्गदर्शिका](https://github.com/Azure-Samples/azure-search-openai-demo/blob/main/docs/deploy_private.md) समीक्षा गर्नुहोस्, र पूर्वाधार परिवर्तन लागू गर्न `azd up` प्रयोग गर्नुहोस्। OpenAI SKU `S0` मात्र मोडेल थ्रूपुट निर्धारण गर्दैन; मोडेल तैनाती प्रकार र क्षमता पनि महत्वपूर्ण छ।

### **प्रयोगशाला अभ्यास ३.१: लागत अनुकूलन**

**चुनौती**: लागत-प्रभावी विकासका लागि टेम्प्लेट कन्फिगर गर्नुहोस्।

**तालिका:**
१. डिस्पोजेबल कार्यशाला वातावरण छनौट गर्नुहोस्: `azd env select myai-workshop`।
२. हालको Search SKU र मोडेल क्षमता `infra/main.parameters.json` र चयन गरिएको वातावरणबाट टिप्नुहोस्।
३. तलका समर्थन गरिएका इनपुटहरू प्रयोग गर्नुहोस्, मोडेल/क्षेत्र कोटा पुष्टि गरेपछि:
   ```bash
   azd env set AZURE_SEARCH_SERVICE_SKU basic
   azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
   azd up
   ```
4. पोर्टलमा Search SKU र तैनाती क्षमताको पुष्टि गर्नुहोस् र मूल्य निर्धारण क्याल्क्युलेटरसँग फरक अनुमान गर्नुहोस्। बिलिङ्ग डेटा तुरुन्त अपडेट हुने अपेक्षा नगर्नुहोस्।

**सफलता मापदण्ड:** Search मा Basic प्रयोग हुन्छ, च्याट तैनातीमा अनुरोधित समर्थित क्षमता छ, र एपले नमूना प्रश्नको उत्तर दिन्छ। क्षमता `10` एक दर-सीमा आवंटन हो, टोकन मूल्य छुट होइन। Search स्तर परिवर्तनहरू प्रतिबन्धित वा पुनःसृजना आवश्यक हुन सक्छ; उत्पादन स्रोतहरूमा प्रयोग नगर्नुहोस्। F0 सेवा-विशेष हुन्छ र Azure OpenAI मोडेल SKU होइन।

## मोड्युल ४: सुरक्षा र उत्पादनमा सर्वोत्तम अभ्यासहरू

### चरण ४.१: सुरक्षित प्रमाणीकरण व्यवस्थापन

**हालको चुनौती**: धेरै AI अनुप्रयोगहरूले API कुञ्जीहरू हार्डकोड गर्छन् वा असुरक्षित भण्डारण प्रयोग गर्छन्।

**AZD समाधान**: प्रबन्धित पहिचान + key vault एकीकरण।

१. **तपाईँको टेम्प्लेटमा सुरक्षा कन्फिगरेसन समीक्षा गर्नुहोस्:**
```bash
# Look for Key Vault and Managed Identity configuration
grep -r "keyVault\|managedIdentity" infra/
```

2. **प्रबन्धित पहिचान काम गरिरहेको छ कि छैन प्रमाणित गर्नुहोस्:**
```bash
# For the sample's default Container Apps host
az containerapp identity show --name YOUR_CONTAINER_APP_NAME --resource-group YOUR_RG
```

### चरण 4.2: नेटवर्क सुरक्षा

1. **निजी समाप्त बिन्दुहरू सक्षम गर्नुहोस्** नमूनाको समर्थित नेटवर्क कन्फिगरेसन प्रयोग गरेर (अझै कन्फिगर्ड नभएको खण्डमा)।

तपाईंको आफ्नै टेम्प्लेटका लागि, यो उदाहरणात्मक टुक्राले OpenAI समाप्त बिन्दु कनेक्शन देखाउँछ। यसलाई VNet, निजी DNS कन्फिगरेसन, र अनुप्रयोग कनेक्टिविटी पनि चाहिन्छ; यसलाई नमूना मा अनबदली रूपमा पेस्ट नगर्नुहोस्, जुन पहिले नै निजी-समाप्त बिन्दु मोड्युलहरू समावेश गर्दछ:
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

### चरण 4.3: अनुगमन र अवलोकन क्षमता

1. **अनुप्रयोग अन्तर्दृष्टि कन्फिगर गर्नुहोस्:**
```bash
# Application Insights should be automatically configured
# Check the configuration:
az monitor app-insights component show --app YOUR_APP_INSIGHTS_NAME --resource-group YOUR_RG
```

2. **नमूनाको अनुप्रयोग अन्तर्दृष्टि एकीकरण सक्षम गर्नुहोस्:**
```bash
azd env set AZURE_USE_APPLICATION_INSIGHTS true
azd up
azd monitor --overview
```

नमूनाको इन्स्ट्रुमेन्टेसन टेलिमेट्री सम्प्रेषण गर्दछ; एक मनमाने `OPENAI_MONITOR_ENABLED` सेटिङले AI मेट्रिक्स सक्षम गर्दैन। मोडेल कलहरू, ढिलोपन, असफलता, र टोकन प्रयोगका लागि ट्रेसहरू समीक्षा गर्नुहोस्, र संवेदनशील प्रॉम्प्टहरू वा प्रतिक्रियाहरू रेकर्ड नगर्नुहोस्।

### **प्रयोगशाला अभ्यास 4.1: सुरक्षा अडिट**

**कार्य**: तपाईंको डिप्लोयमेन्टमा सुरक्षा उत्तम अभ्यासहरू समीक्षा गर्नुहोस्।

**सूची:**
- [ ] कोड वा कन्फिगरेसनमा कुनै हार्डकोड गरिएको रहस्य छैन
- [ ] सेवा-देखि-सेवा प्रमाणीकरणका लागि प्रबन्धित पहिचान प्रयोग गरिएको छ
- [ ] संवेदनशील कन्फिगरेसनका लागि की भल्ट प्रयोग गरिएको छ
- [ ] नेटवर्क पहुँच उचित रूपमा प्रतिबन्धित गरिएको छ
- [ ] अनुगमन र लगिङ सक्षम गरिएको छ

## मोड्युल ५: तपाईंको आफ्नै AI अनुप्रयोग रूपान्तरण

### चरण 5.1: मूल्याङ्कन कार्यपत्र

**तपाईंको अनुप्रयोग रूपान्तरण गर्नु अघि**, यी प्रश्नहरूको उत्तर दिनुहोस्:

1. **अनुप्रयोग वास्तुकला:**
   - तपाईंको अनुप्रयोगले कुन AI सेवाहरू प्रयोग गर्छ?
   - यसले कस्तो कम्प्युट संसाधनहरू चाहिन्छ?
   - के यसलाई डेटाबेस आवश्यक छ?
   - सेवाहरू बीच के निर्भरता छन्?

2. **सुरक्षा आवश्यकताहरू:**
   - तपाईंको अनुप्रयोगले कुन संवेदनशील डेटा ह्यान्डल गर्छ?
   - तपाईंका अनुपालन आवश्यकताहरू के के छन्?
   - के तपाईंलाई निजी नेटवर्किङ आवश्यक छ?

3. **स्केलिङ आवश्यकताहरू:**
   - तपाईंको अपेक्षित लोड कति हो?
   - के तपाईंलाई स्वचालित स्केलिङ आवश्यक छ?
   - के क्षेत्रीय आवश्यकताहरू छन्?

### चरण 5.2: तपाईंको AZD टेम्प्लेट सिर्जना गर्नुहोस्

**तलको ढाँचालाई अनुसरण गरेर तपाईंको अनुप्रयोग रूपान्तरण गर्नुहोस्:**

**केवल स्क्याफोल्ड:** यो खण्ड API/वेब अनुप्रयोग स्रोत, होस्ट पूर्वाधार, मोडेल डिप्लोयमेन्टहरू, पहिचान/RBAC वा समाप्त गरिएको `main.parameters.json` प्रदान गर्दैन। स्रोत-समूह-स्कोप गरिएको बाइसेपले मोड्युल कम्पोजिसन देखाउँछ; सामान्य AZD सदस्यता-स्कोप को इन्ट्री पोइन्टले एउटा स्रोत समूह सिर्जना गर्न र त्यो स्कोपमा कल गर्नुपर्छ। मात्र यी टुक्राहरू नक्कल गरेपछि `azd up` ले पूरै अनुप्रयोग डिप्लोय गर्न सक्ने आशा नगर्नुहोस्। चलाउन योग्य आधारसँग, मोड्युल १ को RAG टेम्प्लेट प्रयोग जारी राख्नुहोस्।

1. **मूल संरचना सिर्जना गर्नुहोस्:**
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

### **प्रयोगशाला अभ्यास 5.1: टेम्प्लेट सिर्जना चुनौती**

**चुनौती**: एक कागजात प्रशोधन AI अनुप्रयोगको लागि AZD टेम्प्लेट सिर्जना गर्नुहोस्।

**आवश्यकताहरू:**
- सामग्री विश्लेषणका लागि Microsoft Foundry मोडेलहरू
- OCR का लागि कागजात बुद्धिमत्ता
- कागजात अपलोडका लागि भण्डारण खाता
- प्रशोधन तर्कका लागि फंक्शन अनुप्रयोग
- प्रयोगकर्ता इन्टरफेसका लागि वेब अनुप्रयोग

**बोनस अंकहरू:**
- उचित त्रुटि ह्यान्डलिङ थप्नुहोस्
- लागत अनुमान समावेश गर्नुहोस्
- अनुगमन ड्यासबोर्डहरू सेट अप गर्नुहोस्

## मोड्यूल 6: सामान्य समस्याहरूको समस्या समाधान

### सामान्य तैनाती समस्याहरू

#### समस्या 1: OpenAI सेवा कोटा पार भयो
**लक्षणहरू:** कोटा त्रुटिसँग तैनाती असफल हुन्छ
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

#### समस्या 2: मोडेल क्षेत्र उपलब्ध छैन
**लक्षणहरू:** AI प्रतिक्रियाहरू असफल वा मोडेल तैनाती त्रुटिहरू
**समाधानहरू:**
```bash
# Check model availability by region
az cognitiveservices model list --location eastus

# Update to available model
azd env set AZURE_OPENAI_CHATGPT_MODEL gpt-4.1-mini
azd up
```

#### समस्या 3: अनुमति समस्याहरू
**लक्षणहरू:** AI सेवाहरू कल गर्दा 403 Forbidden त्रुटिहरू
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

### प्रदर्शन समस्याहरू

#### समस्या 4: ढिलो AI प्रतिक्रियाहरू
**जाँच गर्ने चरणहरू:**
1. कार्यसम्पादन मेट्रिक्सको लागि एप्लिकेसन इनसाइट्स जाँच गर्नुहोस्
2. Azure पोर्टलमा OpenAI सेवा मेट्रिक्स समीक्षा गर्नुहोस्
3. नेटवर्क कनेक्टिविटी र विलम्बता प्रमाणित गर्नुहोस्

**समाधानहरू:**
- सामान्य प्रश्नहरूको लागि क्यासिङ लागू गर्नुहोस्
- तपाईंको प्रयोग मामला लागि उपयुक्त OpenAI मोडेल प्रयोग गर्नुहोस्
- मोडेल RPM/TPM सीमाहरू जाँच गरेपछि मात्र एप्लिकेसन रेप्लिकाहरू स्केल गर्नुहोस्; Azure OpenAI तैनातीहरूले सामान्य डेटाबेस-शैली "रीड रेप्लिका" सेटिङ्ग प्रदर्शन गर्दैनन्

### **प्रयोगशाला अभ्यास 6.1: डिबगिङ चुनौती**

**परिदृश्य**: तपाईंको तैनाती सफल भयो, तर एप्लिकेसन 500 त्रुटिहरू फर्काउँछ।

**डिबगिङ कार्यहरू:**
1. एप्लिकेसन लगहरू जाँच गर्नुहोस्
2. सेवा कनेक्टिविटी प्रमाणित गर्नुहोस्
3. प्रमाणिकरण परीक्षण गर्नुहोस्
4. कन्फिगरेसन समीक्षा गर्नुहोस्

**प्रयोग गर्ने उपकरणहरू:**
- परिनियोजन अवलोकनको लागि `azd show`
- विस्तृत सेवा लगहरूको लागि Azure पोर्टल
- अनुप्रयोग टेलीमेट्रीको लागि Application Insights

## मोड्युल ७: अनुगमन र अनुकूलन

### चरण ७.१: व्यापक अनुगमन सेटअप गर्नुहोस्

१. **कस्टम ड्यासबोर्डहरू सिर्जना गर्नुहोस्:**

Azure पोर्टलमा जानुहोस् र ड्यासबोर्ड सिर्जना गर्नुहोस् जसमा:
- OpenAI अनुरोध गणना र ढिलाइ
- अनुप्रयोग त्रुटि दरहरू
- स्रोत उपयोगिता
- लागत ट्र्याकिङ

२. **अलर्टहरू सेट गर्नुहोस्:**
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

कम्पोनेंटले अनुरोध टेलीमेट्री प्रसारण गर्छ कि गर्दैन पुष्टि गर्नुहोस् र सूचनाहरू आवश्यक परेमा एक क्रिया समूह थप्नुहोस्। मेट्रिक्स गणना हो, असफलता प्रतिशत होइन; दर अलर्टका लागि उपयुक्त क्वेरी र भाजक चाहिन्छ।

### चरण ७.२: लागत अनुकूलन

१. **वर्तमान लागतहरू विश्लेषण गर्नुहोस्:**
```bash
# Set a recent reporting window supported by your billing account.
az consumption usage list --start-date YYYY-MM-DD --end-date YYYY-MM-DD
```

मिति प्लेसहोल्डरहरू परिवर्तन गर्नुहोस्। खपत API समर्थन बिलिङ सम्झौताअनुसार फरक हुन सक्छ; प्रयोग विवरण उपलब्ध नभएमा पोर्टलमा लागत व्यवस्थापन प्रयोग गर्नुहोस्। लागतहरू ढिलाइ हुन्छन्, यो वास्तविक-समय परीक्षण होइन।

२. **लागत नियन्त्रण कार्यान्वयन गर्नुहोस्:**
- बजेट अलर्ट सेट गर्नुहोस्
- स्वतःस्केलिङ नीतिहरू प्रयोग गर्नुहोस्
- अनुरोध क्यासिङ कार्यान्वयन गर्नुहोस्
- OpenAI टोकन प्रयोग अनुगमन गर्नुहोस्

### **प्रयोगशाला अभ्यास ७.१: प्रदर्शन अनुकूलन**

**कार्य**: तपाईंको AI अनुप्रयोगलाई प्रदर्शन र लागत दुवैका लागि अनुकूलन गर्नुहोस्।

**सुधार गर्ने मेट्रिक्सहरू:**
- औसत प्रतिक्रिया समय २०% ले घटाउनुहोस्
- मासिक लागत १५% ले घटाउनुहोस्
- ९९.९% उपलब्धता SLO र मापन विन्डो परिभाषित गर्नुहोस् (छोटो प्रयोगशाला मासिक अपटाइम देखाउन सक्दैन)

**को प्रयास गर्ने रणनीतिहरू:**
- प्रतिक्रिया क्यासिङ कार्यान्वयन गर्नुहोस्
- टोकन दक्षताका लागि प्रम्प्टहरू अनुकूलन गर्नुहोस्
- उपयुक्त कम्प्युट SKUs प्रयोग गर्नुहोस्
- सही स्वतःस्केलिङ सेट अप गर्नुहोस्

## अन्तिम चुनौती: सम्पूर्ण कार्यान्वयन

### चुनौती परिदृश्य

यो एक **वैकल्पिक वास्तुकला/डिजाइन चुनौती** हो, कुनै प्रदान गरिएको चलाउने अभ्यास वा उत्पादन प्रमाणपत्र नभएको। एक AI-सञ्चालित ग्राहक सेवा च्याटबट प्रस्ताव गर्नुहोस् र कुन आवश्यकताहरू थप कार्यान्वयन र प्रमाण आवश्यक छन् दस्तावेज गर्नुहोस्:

**कार्यात्मक आवश्यकताहरू:**
- ग्राहक अन्तरक्रियाका लागि वेब अन्तरफलक
- प्रतिक्रियाका लागि Microsoft Foundry मोडेलहरूसँग एकीकरण
- Azure AI Search प्रयोग गरी कागजात खोज क्षमता
- विद्यमान ग्राहक डेटाबेससँग एकीकरण
- बहुभाषी समर्थन

**गैर-कार्यात्मक आवश्यकताहरू:**
- १००० समक्रमण उपयोगकर्ताहरूलाई सम्हाल्ने
- ९९.९% अपटाइम SLA
- SOC 2 अनुपालन
- $५००/महिना भित्र लागत
- धेरै वातावरणहरू (डेभ, स्टेजिङ, उत्पादन) मा परिनियोजन

यिनीहरू काल्पनिक स्टेकहोल्डर सीमाहरू हुन्, एकै पटक सुनिश्चित गरिएका परिणाम होइनन्। लागत अनुमान गर्नु अघि अनुरोध दर, प्रम्प्ट/आउटपुट आकारहरू, र सत्र अवधि परिभाषित गर्नुहोस्; १००० समक्रमण प्रयोगकर्ताले कार्यभार स्थापना गर्दैन वा $५०० को बजेट सम्भव छ कि छैन प्रमाणित गर्दैन। SOC 2 एउटा संगठनात्मक अडिट परिणाम हो, AZD टेम्प्लेटद्वारा सक्षम गरिएको स्विच होइन। ट्रेडअफहरू पहिचान गर्नुहोस् र प्रमाणका साथ असम्भव सीमाहरू अस्वीकृत गर्नुहोस्।

### कार्यान्वयन चरणहरू

१. **वास्तुकला डिजाइन गर्नुहोस्**
२. **AZD टेम्प्लेट सिर्जना गर्नुहोस्**
३. **सुरक्षा उपायहरू कार्यान्वयन गर्नुहोस्**
४. **अनुगमन र अलर्टिंग सेटअप गर्नुहोस्**
५. **परिनियोजन पाइपलाइनहरू सिर्जना गर्नुहोस्**
६. **समाधान दस्तावेज गर्नुहोस्**

### मूल्याङ्कन मापदण्डहरू

- ✅ **कार्यक्षमता**: कार्यान्वित क्षमताहरू प्रदर्शन गरिएको छ र बाँकी खाली ठाउँहरू स्पष्ट छन्?
- ✅ **सुरक्षा**: सबैभन्दा राम्रो अभ्यासहरू कार्यान्वयन गरिएको छ?
- ✅ **स्केलेबिलिटी**: के यो लोड सम्हाल्न सक्छ?
- ✅ **रखरखावयोग्यता**: के कोड र पूर्वाधार राम्रोसँग व्यवस्थित छ?
- ✅ **लागत**: के यो बजेटभित्र छ?

## थप स्रोतहरू

### Microsoft कागजातहरू
- [Azure Developer CLI Documentation](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Microsoft Foundry Models Service Documentation](https://learn.microsoft.com/azure/cognitive-services/openai/)
- [Microsoft Foundry Documentation](https://learn.microsoft.com/azure/ai-studio/)

### नमूना टेम्पलेटहरू
- [Microsoft Foundry Models Chat App](https://github.com/Azure-Samples/azure-search-openai-demo)
- [OpenAI Chat App Quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart)
- [Contoso Chat](https://github.com/Azure-Samples/contoso-chat)

### समुदाय स्रोतहरू
- [Microsoft Foundry Discord](https://discord.gg/microsoft-azure)
- [Azure Developer CLI GitHub](https://github.com/Azure/azure-dev)
- [Awesome AZD Templates](https://azure.github.io/awesome-azd/)

## 🎓 पूरा गर्ने जाँचे

बधाई छ! तपाईंले AI कार्यशाला प्रयोगशाला पूरा गर्नुभयो। अब तपाईं सक्षम हुनुपर्छ:

- ✅ कसरी पहिलेको AI अनुप्रयोगलाई AZD टेम्प्लेटमा रूपान्तरण गर्ने व्याख्या गर्नुहोस्
- ✅ AI सन्दर्भ अनुप्रयोग परिनियोजन र परीक्षण गर्नुहोस्
- ✅ AI कार्यभारहरूको लागि सुरक्षा सर्वश्रेष्ठ अभ्यासहरू कार्यान्वयन गर्नुहोस्
- ✅ AI अनुप्रयोग प्रदर्शन अनुगमन र अनुकूलन गर्नुहोस्
- ✅ सामान्य परिनियोजन समस्याहरू समाधान गर्नुहोस्

**सफा गर्नुहोस्:** `azd env list` चलाउनुहोस्, यस प्रयोगशालामा सिर्जना भएका प्रत्येक अस्थायी वातावरण (`myai-workshop`, र यदि परिनियोजित छ भने `myai-production`/`myai-quota-test`) चयन गर्नुहोस्, र प्रत्येकमा `azd down` चलाउनुहोस्। मेटाउने योजना समीक्षा गर्नुहोस्; वातावरणको स्थानीय कन्फिगरेसन मात्र मेटाउँदा Azure स्रोतहरू मेटिँदैनन्। उल्टो हटाउन नसम्झिने软 मेटिएका स्रोत हटाउने कार्यबाट बच्नुहोस् `--purge`।

### अर्को कदमहरू
१. यी ढाँचाहरू आफ्नै AI परियोजनाहरूमा लागू गर्नुहोस्
२. टेम्प्लेटहरू समुदायमा फर्काउनुहोस्
३. निरन्तर समर्थनका लागि Microsoft Foundry Discord मा सामेल हुनुहोस्
४. बहुराष्ट्रिय परिनियोजन जस्ता उन्नत विषयहरू अन्वेषण गर्नुहोस्

---

**कार्यशाला प्रतिक्रिया**: यस कार्यशालालाई सुधार गर्न तपाईंको अनुभव [Microsoft Foundry Discord #Azure च्यानल](https://discord.gg/microsoft-azure) मा साझा गर्नुहोस्।

---

**अध्याय नेभिगेसन:**
- **📚 कोर्स होम**: [AZD For Beginners](../../README.md)
- **📖 वर्तमान अध्याय**: अध्याय २ - AI-प्रथम विकास
- **⬅️ पहिले**: [AI Model Deployment](ai-model-deployment.md)
- **➡️ पछि**: [Production AI Best Practices](../chapter-08-production/production-ai-practices.md)
- **🚀 अर्को अध्याय**: [अध्याय ३: कन्फिगरेसन](../chapter-03-configuration/configuration.md)

**मद्दत चाहिन्छ?** AZD र AI परिनियोजनहरूको बारेमा समर्थन र छलफलका लागि हाम्रो समुदायमा सामेल हुनुहोस्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->