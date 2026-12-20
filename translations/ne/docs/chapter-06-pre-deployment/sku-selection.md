# SKU छनोट मार्गदर्शिका - सही Azure सेवा टियरहरू छनोट गर्दै

**अध्याय नेभिगेसन:**
- **📚 पाठ्यक्रम गृहपृष्ठ**: [शुरुआतीहरूका लागि AZD](../../README.md)
- **📖 हालको अध्याय**: अध्याय ६ - परिनियोजनपूर्व प्रमाणीकरण र योजना
- **⬅️ अघिल्लो**: [क्षमता योजना](capacity-planning.md)
- **➡️ अर्को**: [पूर्व-जाँचहरू](preflight-checks.md)
- **🚀 अर्को अध्याय**: [अध्याय ७: समस्या निवारण](../chapter-07-troubleshooting/common-issues.md)

## परिचय

यो विस्तृत मार्गदर्शिकाले तपाईंलाई उपयुक्त Azure सेवा SKU छनोट गर्न मद्दत गर्छ (स्टक किपिङ युनिटहरू) विभिन्न वातावरण, कार्यभार र आवश्यकताका लागि। Azure Developer CLI परिनियोजनका लागि सबैभन्दा उपयुक्त सेवा टियरहरू छनोट गर्न कार्यसम्पादन आवश्यकता, लागत र स्केलेबिलिटी आवश्यकताहरू विश्लेषण गर्न सिक्नुहोस्।

## सिकाइका लक्ष्यहरू

यो मार्गदर्शिका पूरा गरेपछि तपाईंले:
- Azure SKU का अवधारणा, मूल्य निर्धारण मोडेल र सुविधाहरूका भिन्नता बुझ्नुहुनेछ
- विकास, स्टेजिङ र उत्पादनका लागि वातावरणअनुसार SKU छनोट गर्ने रणनीतिमा दक्ष हुनुहुनेछ
- कार्यभारका आवश्यकताहरू विश्लेषण गरी उपयुक्त सेवा टियरसँग मिलाउनुहुनेछ
- बुद्धिमानी SKU छनोटमार्फत लागत अनुकूलन रणनीतिहरू लागू गर्नुहुनेछ
- SKU छनोटका लागि कार्यसम्पादन परीक्षण र प्रमाणीकरण प्रविधिहरू प्रयोग गर्नुहुनेछ
- स्वचालित SKU सिफारिस र अनुगमन सेटअप गर्नुहुनेछ

## सिकाइका नतिजाहरू

पूरा गरेपछि तपाईं सक्षम हुनुहुनेछ:
- कार्यभारका आवश्यकता र सीमाका आधारमा उपयुक्त Azure सेवा SKU छनोट गर्न
- उचित टियर छनोटसहित लागत-प्रभावकारी बहु-वातावरण संरचना डिजाइन गर्न
- SKU छनोटका लागि कार्यसम्पादन बेन्चमार्किङ र प्रमाणीकरण लागू गर्न
- SKU सिफारिस र लागत अनुकूलनका लागि स्वचालित उपकरणहरू बनाउन
- परिवर्तित आवश्यकताका लागि SKU स्थानान्तरण र स्केलिङ रणनीतिहरू योजना गर्न
- सेवा टियर छनोटमा Azure Well-Architected Framework का सिद्धान्तहरू लागू गर्न

## विषयसूची

- [SKU बुझ्ने](#understanding-skus)
- [वातावरणका आधारमा छनोट](#environment-based-selection)
- [सेवा-विशिष्ट दिशानिर्देशहरू](#service-specific-guidelines)
- [लागत अनुकूलन रणनीतिहरू](#cost-optimization-strategies)
- [कार्यसम्पादनसम्बन्धी विचारहरू](#performance-considerations)
- [द्रुत सन्दर्भ तालिकाहरू](#quick-reference-tables)
- [प्रमाणीकरण उपकरणहरू](#validation-tools)

---

## SKU बुझ्ने

> **उदाहरणको दायरा:** तलका YAML SKU नक्सा र कार्यसम्पादन कन्फिगरेसनहरू डिजाइन टिप्पणी मात्र हुन्, `azure.yaml` स्किमा वा लोड-उपकरण कन्फिगरेसन होइनन्। Bicep खण्डहरू विकल्प/टुक्राहरू हुन्: तिनका प्यारामिटर र अभिभावक स्रोत घोषणा गर्नुहोस्, संयोजन गर्दा विशिष्ट प्रतीकात्मक नाम प्रयोग गर्नुहोस् र मोड्युलहरूलाई कार्यरत परियोजनामा जडान गर्नुहोस्। मूल्य, सीमा र क्षेत्रीय/SKU उपलब्धता परिनियोजनअघि तपाईंको सदस्यताका लागि जाँच गर्नुपर्छ।

### SKU भनेको के हो?

SKU हरू (स्टक किपिङ युनिटहरू) Azure स्रोतहरूका लागि विभिन्न सेवा टियर र कार्यसम्पादन स्तर जनाउँछन्। प्रत्येक SKU ले फरक-फरक कुरा उपलब्ध गराउँछ:

- **कार्यसम्पादनका विशेषताहरू** (CPU, मेमोरी, थ्रुपुट)
- **सुविधाको उपलब्धता** (स्केलिङ विकल्प, SLA स्तर)
- **मूल्य निर्धारण मोडेलहरू** (उपभोगमा आधारित, आरक्षित क्षमता)
- **क्षेत्रीय उपलब्धता** (सबै SKU सबै क्षेत्रमा उपलब्ध हुँदैनन्)

### SKU छनोटका मुख्य कारकहरू

1. **कार्यभारका आवश्यकताहरू**
   - अपेक्षित ट्राफिक/लोडका ढाँचाहरू
   - कार्यसम्पादनका आवश्यकताहरू (CPU, मेमोरी, I/O)
   - भण्डारणका आवश्यकता र पहुँचका ढाँचाहरू

2. **वातावरणको प्रकार**
   - विकास/उत्पादनसँगको परीक्षण तुलना
   - उपलब्धताका आवश्यकताहरू
   - सुरक्षा र अनुपालनका आवश्यकताहरू

3. **बजेटका सीमाहरू**
   - प्रारम्भिक लागत र सञ्चालन लागत
   - आरक्षित क्षमताका छुटहरू
   - स्वतः-स्केलिङका लागतसम्बन्धी प्रभावहरू

4. **वृद्धिका पूर्वानुमानहरू**
   - स्केलेबिलिटीका आवश्यकताहरू
   - भविष्यका सुविधाका आवश्यकताहरू
   - स्थानान्तरणको जटिलता

---

## वातावरणका आधारमा छनोट

### विकास वातावरण

**प्राथमिकताहरू**: लागत अनुकूलन, आधारभूत कार्यक्षमता, सजिलो प्रावधान/प्रावधान हटाउने

#### सिफारिस गरिएका SKU हरू
```yaml
# Development environment configuration
environment: development
skus:
  app_service: "F1"          # Free tier
  sql_database: "Basic"       # Basic tier, 5 DTU
  storage: "Standard_LRS"     # Locally redundant
  cosmos_db: "Standard"      # Free tier is an account opt-in, not a SKU
  key_vault: "Standard"      # Standard pricing tier
  application_insights: "workspace-based" # Consumption billing; no Free SKU
```

#### विशेषताहरू
- **App Service**: F1 (निःशुल्क) वा B1 (आधारभूत) सरल परीक्षणका लागि
- **डेटाबेसहरू**: न्यूनतम स्रोतसहितको Basic टियर
- **भण्डारण**: स्थानीय रिडन्डन्सी मात्र भएको Standard
- **कम्प्युट**: साझा स्रोत स्वीकार्य
- **नेटवर्किङ**: आधारभूत कन्फिगरेसनहरू

### स्टेजिङ/परीक्षण वातावरण

**प्राथमिकताहरू**: उत्पादनजस्तै कन्फिगरेसन, लागत सन्तुलन, कार्यसम्पादन परीक्षण क्षमता

#### सिफारिस गरिएका SKU हरू
```yaml
# Staging environment configuration
environment: staging
skus:
  app_service: "S1"          # Standard tier
  sql_database: "S2"         # Standard tier, 50 DTU
  storage: "Standard_GRS"    # Geo-redundant
  cosmos_db: "Standard"      # 400 RU/s provisioned
  container_apps: "Consumption" # Pay-per-use
```

#### विशेषताहरू
- **कार्यसम्पादन**: उत्पादन क्षमताको ७०-८०%
- **सुविधाहरू**: उत्पादनका अधिकांश सुविधाहरू सक्षम
- **रिडन्डन्सी**: केही भौगोलिक रिडन्डन्सी
- **स्केलिङ**: परीक्षणका लागि सीमित स्वतः-स्केलिङ
- **अनुगमन**: पूर्ण अनुगमन स्ट्याक

### उत्पादन वातावरण

**प्राथमिकताहरू**: कार्यसम्पादन, उपलब्धता, सुरक्षा, अनुपालन, स्केलेबिलिटी

#### सिफारिस गरिएका SKU हरू
```yaml
# Production environment configuration
environment: production
skus:
  app_service: "P1V3"        # Premium v3 tier
  sql_database: "P2"         # Premium tier, 250 DTU
  storage: "Standard_GRS"    # Geo-redundant; Premium_GRS is not a storage SKU
  cosmos_db: "Provisioned"   # Dedicated throughput
  container_apps: "Dedicated" # Dedicated environment
  key_vault: "Premium"       # Premium with HSM
```

#### विशेषताहरू
- **उच्च उपलब्धता**: ९९.९%+ SLA आवश्यकताहरू
- **कार्यसम्पादन**: समर्पित स्रोतहरू, उच्च थ्रुपुट
- **सुरक्षा**: प्रिमियम सुरक्षा सुविधाहरू
- **स्केलिङ**: पूर्ण स्वतः-स्केलिङ क्षमता
- **अनुगमन**: व्यापक अवलोकनीयता

---

## सेवा-विशिष्ट दिशानिर्देशहरू

### Azure App Service

#### SKU निर्णय म्याट्रिक्स

| प्रयोगको अवस्था | सिफारिस गरिएको SKU | औचित्य |
|----------|----------------|-----------|
| विकास/परीक्षण | F1 (निःशुल्क) वा B1 (आधारभूत) | लागत-प्रभावकारी, परीक्षणका लागि पर्याप्त |
| साना उत्पादन एपहरू | S1 (Standard) | आफूअनुकूल डोमेन, SSL, स्वतः-स्केलिङ |
| मध्यम आकारका उत्पादन एपहरू | P1V3 (Premium V3) | राम्रो कार्यसम्पादन, थप सुविधाहरू |
| उच्च ट्राफिक भएका एपहरू | P2V3 वा P3V3 | समर्पित स्रोतहरू, उच्च कार्यसम्पादन |
| अत्यन्त महत्त्वपूर्ण एपहरू | I1V2 (Isolated V2) | नेटवर्क आइसोलेसन, समर्पित हार्डवेयर |

#### कन्फिगरेसनका उदाहरणहरू

**विकास**
```bicep
resource appServicePlan 'Microsoft.Web/serverfarms@2022-03-01' = {
  name: 'asp-${environmentName}-dev'
  location: location
  sku: {
    name: 'F1'
    tier: 'Free'
    capacity: 1
  }
  properties: {
    reserved: false
  }
}
```

**उत्पादन**
```bicep
resource appServicePlan 'Microsoft.Web/serverfarms@2022-03-01' = {
  name: 'asp-${environmentName}-prod'
  location: location
  sku: {
    name: 'P1V3'
    tier: 'PremiumV3'
    capacity: 3
  }
  properties: {
    reserved: false
  }
}
```

### Azure SQL Database

#### SKU छनोटको रूपरेखा

1. **DTU-आधारित (डेटाबेस ट्रान्ज्याक्सन युनिटहरू)**
   - **Basic**: 5 DTU - विकास/परीक्षण
   - **Standard**: S0-S12 (10-3000 DTU) - सामान्य प्रयोजन
   - **Premium**: P1-P15 (125-4000 DTU) - कार्यसम्पादन-महत्त्वपूर्ण

2. **vCore-आधारित** (उत्पादनका लागि सिफारिस गरिएको)
   - **सामान्य प्रयोजन**: सन्तुलित कम्प्युट र भण्डारण
   - **व्यावसायिक रूपमा महत्त्वपूर्ण**: कम विलम्बता, उच्च IOPS
   - **Hyperscale**: अत्यधिक स्केलेबल भण्डारण; हालका आकार सीमाहरू र क्षेत्रीय समर्थन जाँच गर्नुहोस्

#### कन्फिगरेसनका उदाहरणहरू

```bicep
// Development
resource sqlDatabase 'Microsoft.Sql/servers/databases@2022-05-01-preview' = {
  name: 'db-${environmentName}-dev'
  parent: sqlServer
  location: location
  sku: {
    name: 'Basic'
    tier: 'Basic'
    capacity: 5
  }
  properties: {
    maxSizeBytes: 2147483648 // 2GB
  }
}

// Production
resource sqlDatabase 'Microsoft.Sql/servers/databases@2022-05-01-preview' = {
  name: 'db-${environmentName}-prod'
  parent: sqlServer
  location: location
  sku: {
    name: 'GP_Gen5'
    tier: 'GeneralPurpose'
    family: 'Gen5'
    capacity: 4
  }
  properties: {
    maxSizeBytes: 536870912000 // 500GB
  }
}
```

### Azure Container Apps

#### वातावरणका प्रकारहरू

1. **उपभोगमा आधारित**
   - प्रयोगअनुसार भुक्तानी मूल्य निर्धारण
   - विकास र परिवर्तनशील कार्यभारका लागि उपयुक्त
   - साझा पूर्वाधार

2. **समर्पित (कार्यभार प्रोफाइलहरू)**
   - समर्पित कम्प्युट स्रोतहरू
   - अनुमान गर्न सकिने कार्यसम्पादन
   - उत्पादन कार्यभारका लागि अझ उपयुक्त

#### कन्फिगरेसनका उदाहरणहरू

**विकास (उपभोग)**
```bicep
resource containerAppEnvironment 'Microsoft.App/managedEnvironments@2022-10-01' = {
  name: 'cae-${environmentName}-dev'
  location: location
  properties: {
    zoneRedundant: false
  }
}

resource containerApp 'Microsoft.App/containerApps@2022-10-01' = {
  name: 'ca-${environmentName}-dev'
  location: location
  properties: {
    managedEnvironmentId: containerAppEnvironment.id
    configuration: {
      ingress: {
        external: true
        targetPort: 80 // nginx listens on 80 by default
      }
    }
    template: {
      containers: [{
        name: 'main'
        image: 'nginx:latest'
        resources: {
          cpu: json('0.25')
          memory: '0.5Gi'
        }
      }]
      scale: {
        minReplicas: 0
        maxReplicas: 1
      }
    }
  }
}
```

**उत्पादन (समर्पित)**
```bicep
resource containerAppEnvironment 'Microsoft.App/managedEnvironments@2024-03-01' = {
  name: 'cae-${environmentName}-prod'
  location: location
  properties: {
    zoneRedundant: true
    workloadProfiles: [{
      name: 'production-profile'
      workloadProfileType: 'D4'
      minimumCount: 3
      maximumCount: 10
    }]
  }
}
```

जोन रिडन्डन्सीका लागि समर्थित क्षेत्रको पूर्वाधार र उपयुक्त VNet/सबनेट कन्फिगरेसन पनि आवश्यक हुन्छ, जुन यहाँ समावेश गरिएको छैन। यो उदाहरणले तीन समर्पित नोडका लागि बजेट छुट्याउँछ; जोनहरूबीच वितरण गर्न कम्तीमा दुई एप प्रतिकृतिहरू कन्फिगर गर्नुहोस् र जोन विफलताका लागि दुवै प्रतिकृति र नोडको आकार निर्धारण गर्नुहोस्। हेर्नुहोस् [Container Apps को विश्वसनीयतासम्बन्धी मार्गदर्शन](https://learn.microsoft.com/azure/reliability/reliability-azure-container-apps)। यस प्रोफाइलमा एप राख्न यसको `workloadProfileName: 'production-profile'`सेट गर्नुहोस्; प्रोफाइल सिर्जना गर्दैमा एपहरू त्यसमा सर्दैनन्।

### Azure Cosmos DB

#### थ्रुपुट मोडेलहरू

1. **म्यानुअल रूपमा प्रावधान गरिएको थ्रुपुट**
   - अनुमान गर्न सकिने कार्यसम्पादन
   - आरक्षित क्षमताका छुटहरू
   - स्थिर कार्यभारका लागि उत्तम

2. **स्वतः-स्केल हुने प्रावधानित थ्रुपुट**
   - प्रयोगका आधारमा स्वतः स्केलिङ
   - जति प्रयोग गर्नुहुन्छ त्यति मात्र भुक्तानी (न्यूनतमसहित)
   - परिवर्तनशील कार्यभारका लागि राम्रो

3. **सर्भरलेस**
   - प्रति अनुरोध भुक्तानी
   - प्रावधानित थ्रुपुट छैन
   - विकास र कहिलेकाहीँ मात्र हुने कार्यभारका लागि आदर्श

#### SKU का उदाहरणहरू

```bicep
// Development - Serverless
resource cosmosAccount 'Microsoft.DocumentDB/databaseAccounts@2023-04-15' = {
  name: 'cosmos-${environmentName}-dev'
  location: location
  properties: {
    databaseAccountOfferType: 'Standard'
    locations: [{
      locationName: location
    }]
    capabilities: [{
      name: 'EnableServerless'
    }]
  }
}

// Production - Provisioned with Autoscale
resource cosmosAccount 'Microsoft.DocumentDB/databaseAccounts@2023-04-15' = {
  name: 'cosmos-${environmentName}-prod'
  location: location
  properties: {
    databaseAccountOfferType: 'Standard'
    locations: [
      {
        locationName: location
        failoverPriority: 0
      }
      {
        locationName: secondaryLocation
        failoverPriority: 1
      }
    ]
    enableAutomaticFailover: true
    enableMultipleWriteLocations: false
  }
}

resource cosmosDatabase 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases@2023-04-15' = {
  name: 'main'
  parent: cosmosAccount
  properties: {
    resource: {
      id: 'main'
    }
    options: {
      autoscaleSettings: {
        maxThroughput: 4000
      }
    }
  }
}
```

### Azure Storage Account

#### स्टोरेज खाताका प्रकारहरू

1. **Standard_LRS** - विकास, महत्त्वपूर्ण नभएको डेटा
2. **Standard_GRS** - उत्पादन, भौगोलिक रिडन्डन्सी आवश्यक
3. **Premium_LRS** - उच्च कार्यसम्पादन चाहिने एप्लिकेसनहरू
4. **Premium_ZRS** - जोन रिडन्डन्सीसहित उच्च उपलब्धता

#### कार्यसम्पादन टियरहरू

- **Standard**: सामान्य प्रयोजन, लागत-प्रभावकारी
- **Premium**: उच्च कार्यसम्पादन र कम विलम्बता चाहिने अवस्थाहरू

```bicep
// Development
resource storageAccount 'Microsoft.Storage/storageAccounts@2023-01-01' = {
  name: 'sa${uniqueString(resourceGroup().id)}dev'
  location: location
  sku: {
    name: 'Standard_LRS'
  }
  kind: 'StorageV2'
  properties: {
    accessTier: 'Hot'
    allowBlobPublicAccess: false
    minimumTlsVersion: 'TLS1_2'
  }
}

// Production
resource storageAccount 'Microsoft.Storage/storageAccounts@2023-01-01' = {
  name: 'sa${uniqueString(resourceGroup().id)}prod'
  location: location
  sku: {
    name: 'Standard_GRS'
  }
  kind: 'StorageV2'
  properties: {
    accessTier: 'Hot'
    allowBlobPublicAccess: false
    minimumTlsVersion: 'TLS1_2'
    networkAcls: {
      defaultAction: 'Deny'
      virtualNetworkRules: []
      ipRules: []
    }
  }
}
```

---

## लागत अनुकूलन रणनीतिहरू

### १. आरक्षित क्षमता

उल्लेखनीय छुटका लागि स्रोतहरू १-३ वर्षका लागि आरक्षित गर्नुहोस्:

```bash
# With the reservation extension available, inspect the subscription catalog
az reservations catalog show \
  --subscription-id "$AZURE_SUBSCRIPTION_ID" \
  --reserved-resource-type SqlDatabases
```

आरक्षणका प्रस्ताव र योग्य स्रोतका प्रकारहरू फरक हुन सक्छन्; प्रत्येक सेवाको SKU/ले आरक्षण समर्थन गर्छ भनेर नमानिकन सूची र खरिदका सर्तहरू जाँच गर्नुहोस्।

### २. उचित आकार निर्धारण

सानो SKU बाट सुरु गरी वास्तविक प्रयोगका आधारमा विस्तार गर्नुहोस्:

```yaml
# Progressive scaling approach
development:
  app_service: "F1"    # Free tier
testing:
  app_service: "B1"    # Basic tier  
staging:
  app_service: "S1"    # Standard tier
production:
  app_service: "P1V3"  # Premium tier
```

### ३. स्वतः-स्केलिङ कन्फिगरेसन

लागत अनुकूलनका लागि बुद्धिमानी स्केलिङ लागू गर्नुहोस्:

```bicep
resource autoScaleSettings 'Microsoft.Insights/autoscalesettings@2022-10-01' = {
  name: 'autoscale-${appServicePlan.name}'
  location: location
  properties: {
    profiles: [{
      name: 'default'
      capacity: {
        minimum: '1'
        maximum: '10'
        default: '2'
      }
      rules: [
        {
          metricTrigger: {
            statistic: 'Average'
            metricName: 'CpuPercentage'
            metricResourceUri: appServicePlan.id
            operator: 'GreaterThan'
            threshold: 70
            timeAggregation: 'Average'
            timeGrain: 'PT1M'
            timeWindow: 'PT5M'
          }
          scaleAction: {
            direction: 'Increase'
            type: 'ChangeCount'
            value: '1'
            cooldown: 'PT5M'
          }
        }
        {
          metricTrigger: {
            statistic: 'Average'
            metricName: 'CpuPercentage'
            metricResourceUri: appServicePlan.id
            operator: 'LessThan'
            threshold: 30
            timeAggregation: 'Average'
            timeGrain: 'PT1M'
            timeWindow: 'PT5M'
          }
          scaleAction: {
            direction: 'Decrease'
            type: 'ChangeCount'
            value: '1'
            cooldown: 'PT5M'
          }
        }
      ]
    }]
    enabled: true
    targetResourceUri: appServicePlan.id
  }
}
```

### ४. निर्धारित समयअनुसार स्केलिङ

कार्यालयबाहिरको समयमा स्केल घटाउनुहोस्:

```json
{
  "profiles": [
    {
      "name": "business-hours",
      "capacity": {
        "minimum": "2",
        "maximum": "10", 
        "default": "3"
      },
      "recurrence": {
        "frequency": "Week",
        "schedule": {
          "timeZone": "Pacific Standard Time",
          "days": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
          "hours": [8],
          "minutes": [0]
        }
      }
    },
    {
      "name": "off-hours",
      "capacity": {
        "minimum": "1",
        "maximum": "2",
        "default": "1"
      },
      "recurrence": {
        "frequency": "Week", 
        "schedule": {
          "timeZone": "Pacific Standard Time",
          "days": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
          "hours": [18],
          "minutes": [0]
        }
      }
    }
  ]
}
```

---

## कार्यसम्पादनसम्बन्धी विचारहरू

### आधारभूत कार्यसम्पादन आवश्यकताहरू

SKU छनोट गर्नुअघि स्पष्ट कार्यसम्पादन आवश्यकताहरू परिभाषित गर्नुहोस्:

```yaml
performance_requirements:
  response_time:
    p95: "< 500ms"
    p99: "< 1000ms"
  throughput:
    requests_per_second: 1000
    concurrent_users: 500
  availability:
    uptime: "99.9%"
    rpo: "15 minutes"
    rto: "30 minutes"
```

### लोड परीक्षण

कार्यसम्पादन प्रमाणीकरण गर्न विभिन्न SKU परीक्षण गर्नुहोस्:

```bash
# Azure Load Testing service (requires an existing load-testing resource,
# the load extension, and a valid config plus referenced test script)
az load test create \
  --load-test-resource "$LOAD_TEST_RESOURCE" \
  --resource-group "$RESOURCE_GROUP" \
  --test-id "sku-performance-test" \
  --load-test-config-file load-test-config.yaml
```

### अनुगमन र अनुकूलन

व्यापक अनुगमन सेटअप गर्नुहोस्:

```bicep
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: 'ai-${environmentName}'
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
    IngestionMode: 'LogAnalytics'
  }
}

resource logAnalyticsWorkspace 'Microsoft.OperationalInsights/workspaces@2022-10-01' = {
  name: 'law-${environmentName}'
  location: location
  properties: {
    sku: {
      name: 'PerGB2018'
    }
    retentionInDays: 30
  }
}
```

---

## द्रुत सन्दर्भ तालिकाहरू

### App Service SKU को द्रुत सन्दर्भ

| SKU | टियर | vCPU | RAM | भण्डारण | मूल्य दायरा | प्रयोगको अवस्था |
|-----|------|------|-----|---------|-------------|----------|
| F1 | निःशुल्क | साझा | 1GB | 1GB | निःशुल्क | विकास |
| B1 | Basic | 1 | 1.75GB | 10GB | $ | साना एपहरू |
| S1 | Standard | 1 | 1.75GB | 50GB | $$ | उत्पादन |
| P1V3 | Premium V3 | 2 | 8GB | 250GB | $$$ | उच्च कार्यसम्पादन |
| I1V2 | Isolated V2 | 2 | 8GB | 1TB | $$$$ | इन्टरप्राइज |

### SQL Database SKU को द्रुत सन्दर्भ

| SKU | टियर | DTU/vCore | भण्डारण | मूल्य दायरा | प्रयोगको अवस्था |
|-----|------|-----------|---------|-------------|----------|
| Basic | Basic | 5 DTU | 2GB | $ | विकास |
| S2 | Standard | 50 DTU | 250GB | $$ | सानो उत्पादन |
| P2 | Premium | 250 DTU | 1TB | $$$ | उच्च कार्यसम्पादन |
| GP_Gen5_4 | सामान्य प्रयोजन | 4 vCore | 4TB | $$$ | सन्तुलित |
| BC_Gen5_8 | व्यावसायिक रूपमा महत्त्वपूर्ण | 8 vCore | 4TB | $$$$ | अत्यन्त महत्त्वपूर्ण |

### Container Apps SKU को द्रुत सन्दर्भ

| मोडेल | मूल्य निर्धारण | CPU/मेमोरी | प्रयोगको अवस्था |
|-------|---------|------------|----------|
| उपभोग | प्रयोगअनुसार भुक्तानी | समर्थित CPU/मेमोरी संयोजनहरू वातावरणको/प्रोफाइलमा निर्भर गर्छन् | विकास वा उत्पादन, परिवर्तनशील लोड |
| Dedicated D4 | समर्पित नोडका लागि बिलिङ | प्रति नोड 4 vCPU, 16GiB | निरन्तर लोड/आइसोलेसनका आवश्यकता |
| Dedicated D8 | समर्पित नोडका लागि बिलिङ | प्रति नोड 8 vCPU, 32GiB | अझ बढी निरन्तर लोड |

---

## प्रमाणीकरण उपकरणहरू

### SKU उपलब्धता जाँचकर्ता

```bash
#!/bin/bash
# Check SKU availability in target region

check_sku_availability() {
    local region=$1
    local resource_type=$2
    local sku=$3
    
    echo "Checking $sku availability for $resource_type in $region..."
    
    case $resource_type in
        "app-service")
            az appservice list-locations --sku $sku --output table
            ;;
        "sql-database")
            az sql db list-editions --location $region --output table
            ;;
        "storage")
            # Name availability is not SKU availability.
            az storage sku list --query "[?name=='$sku'].{name:name,locations:locations,restrictions:restrictions}" --output json
            ;;
        *)
            echo "Resource type not supported"
            ;;
    esac
}

# Usage
check_sku_availability "eastus" "app-service" "P1V3"
```

### लागत अनुमान स्क्रिप्ट

**केवल छद्मकोड:** `Get-ResourceCost` तलको परियोजना-विशिष्ट कार्यक्षमता हो, जुन तपाईंले हालको क्षेत्रीय/अनुबन्ध मूल्य र प्रयोगका मान्यताहरू प्रयोग गरी कार्यान्वयन गर्नुपर्छ। यो PowerShell वा Azure cmdlet होइन।

```powershell
# PowerShell script for cost estimation
function Get-AzureCostEstimate {
    param(
        [string]$SubscriptionId,
        [string]$ResourceGroup,
        [hashtable]$Resources
    )
    
    $totalCost = 0
    
    foreach ($resource in $Resources.GetEnumerator()) {
        $resourceType = $resource.Key
        $sku = $resource.Value
        
        # Use Azure Pricing API or calculator
        $cost = Get-ResourceCost -Type $resourceType -SKU $sku
        $totalCost += $cost
        
        Write-Host "$resourceType ($sku): $cost/month"
    }
    
    Write-Host "Total estimated cost: $totalCost/month"
}

# Usage
$resources = @{
    "AppService" = "P1V3"
    "SqlDatabase" = "GP_Gen5_4"
    "StorageAccount" = "Standard_GRS"
}

Get-AzureCostEstimate -ResourceGroup "rg-myapp-prod" -Resources $resources
```

### कार्यसम्पादन प्रमाणीकरण

तलको YAML आवश्यकतासम्बन्धी मस्यौदा हो, **होइन** Azure Load Testing, JMeter, Locust वा k6 को इनपुट स्किमा। माथिको लोड-परीक्षण आदेश प्रयोग गर्नुअघि यसलाई तपाईंले रोजेको उपकरणको वास्तविक कन्फिगरेसनमा रूपान्तरण गर्नुहोस्।

```yaml
# Load test configuration for SKU validation
test_configuration:
  duration: "10m"
  users:
    spawn_rate: 10
    max_users: 100
  
  scenarios:
    - name: "sku_performance_test"
      requests:
        - url: "https://myapp.azurewebsites.net/api/health"
          method: "GET"
          expect:
            - status_code: 200
            - response_time_ms: 500
        
        - url: "https://myapp.azurewebsites.net/api/data"
          method: "POST"
          expect:
            - status_code: 201
            - response_time_ms: 1000

  thresholds:
    http_req_duration:
      - "p(95)<500"  # 95% of requests under 500ms
      - "p(99)<1000" # 99% of requests under 1s
    http_req_failed:
      - "rate<0.1"   # Less than 10% failure rate
```

---

## उत्तम अभ्यासहरूको सारांश

### गर्नुपर्ने कुराहरू

1. **सानोबाट सुरु गरी विस्तार गर्नुहोस्** वास्तविक प्रयोगका आधारमा
2. **विभिन्न वातावरणका लागि फरक SKU प्रयोग गर्नुहोस्**
3. **कार्यसम्पादन र लागतको निरन्तर अनुगमन गर्नुहोस्**
4. **उत्पादन कार्यभारका लागि आरक्षित क्षमताको लाभ लिनुहोस्**
5. **उपयुक्त ठाउँमा स्वतः-स्केलिङ लागू गर्नुहोस्**
6. **वास्तविक कार्यभारसहित कार्यसम्पादन परीक्षण गर्नुहोस्**
7. **वृद्धिको योजना बनाउनुहोस् तर आवश्यकताभन्दा बढी स्रोत नछुट्याउनुहोस्**
8. **सम्भव भएसम्म विकासका लागि निःशुल्क टियर प्रयोग गर्नुहोस्**

### गर्न नहुने कुराहरू

1. **विकासका लागि उत्पादन SKU प्रयोग नगर्नुहोस्**
2. **क्षेत्रीय SKU उपलब्धतालाई बेवास्ता नगर्नुहोस्**
3. **डेटा स्थानान्तरणको लागत नबिर्सनुहोस्**
4. **औचित्यबिना आवश्यकताभन्दा बढी स्रोत नछुट्याउनुहोस्**
5. **निर्भरताहरूको प्रभावलाई बेवास्ता नगर्नुहोस्**
6. **स्वतः-स्केलिङका सीमा धेरै उच्च नराख्नुहोस्**
7. **अनुपालनका आवश्यकताहरू नबिर्सनुहोस्**
8. **मूल्यका आधारमा मात्र निर्णय नगर्नुहोस्**

---

**विशेष सुझाव**: वास्तविक प्रयोगका ढाँचाका आधारमा आफ्नो SKU छनोट अनुकूलित गर्न व्यक्तिगत सिफारिस प्राप्त गर्न Azure Cost Management र Advisor प्रयोग गर्नुहोस्।

---

**नेभिगेसन**
- **अघिल्लो पाठ**: [क्षमता योजना](capacity-planning.md)
- **अर्को पाठ**: [पूर्व-जाँचहरू](preflight-checks.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->