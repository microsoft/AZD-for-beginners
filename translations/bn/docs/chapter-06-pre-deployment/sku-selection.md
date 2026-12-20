# SKU নির্বাচন নির্দেশিকা - সঠিক Azure পরিষেবা স্তর নির্বাচন

**অধ্যায় নেভিগেশন:**
- **📚 কোর্সের মূল পৃষ্ঠা**: [নতুনদের জন্য AZD](../../README.md)
- **📖 বর্তমান অধ্যায়**: অধ্যায় ৬ - স্থাপনের আগের যাচাইকরণ ও পরিকল্পনা
- **⬅️ আগের**: [সক্ষমতা পরিকল্পনা](capacity-planning.md)
- **➡️ পরবর্তী**: [প্রাক্‌-উড়ান যাচাই](preflight-checks.md)
- **🚀 পরবর্তী অধ্যায়**: [অধ্যায় ৭: সমস্যা সমাধান](../chapter-07-troubleshooting/common-issues.md)

## ভূমিকা

এই বিস্তৃত নির্দেশিকাটি আপনাকে সর্বোত্তম Azure পরিষেবা SKU নির্বাচন করতে সহায়তা করে (স্টক কিপিং ইউনিট) বিভিন্ন পরিবেশ, কাজের চাপ এবং প্রয়োজনীয়তার জন্য। আপনার Azure Developer CLI স্থাপনার উপযুক্ত পরিষেবা স্তর বেছে নিতে পারফরম্যান্সের চাহিদা, খরচের বিবেচনা এবং সম্প্রসারণযোগ্যতার প্রয়োজনীয়তা বিশ্লেষণ করতে শিখুন।

## শেখার লক্ষ্য

এই নির্দেশিকা সম্পন্ন করলে আপনি:
- Azure SKU ধারণা, মূল্য নির্ধারণের মডেল এবং বৈশিষ্ট্যের পার্থক্য বুঝবেন
- ডেভেলপমেন্ট, স্টেজিং এবং প্রোডাকশনের জন্য পরিবেশভিত্তিক SKU নির্বাচন কৌশলে দক্ষ হবেন
- কাজের চাপের প্রয়োজনীয়তা বিশ্লেষণ করে উপযুক্ত পরিষেবা স্তরের সঙ্গে মিলিয়ে নেবেন
- বুদ্ধিদীপ্ত SKU নির্বাচনের মাধ্যমে খরচ অপ্টিমাইজ করার কৌশল বাস্তবায়ন করবেন
- SKU পছন্দের জন্য পারফরম্যান্স পরীক্ষা ও যাচাইকরণ কৌশল প্রয়োগ করবেন
- স্বয়ংক্রিয় SKU সুপারিশ ও পর্যবেক্ষণ কনফিগার করবেন

## শেখার ফলাফল

সম্পন্ন হলে আপনি সক্ষম হবেন:
- কাজের চাপের প্রয়োজনীয়তা ও সীমাবদ্ধতার ভিত্তিতে উপযুক্ত Azure পরিষেবা SKU নির্বাচন করতে
- সঠিক স্তর নির্বাচন করে সাশ্রয়ী বহু-পরিবেশের আর্কিটেকচার নকশা করতে
- SKU পছন্দের জন্য পারফরম্যান্স বেঞ্চমার্কিং ও যাচাইকরণ বাস্তবায়ন করতে
- SKU সুপারিশ ও খরচ অপ্টিমাইজেশনের জন্য স্বয়ংক্রিয় টুল তৈরি করতে
- পরিবর্তনশীল প্রয়োজনীয়তার জন্য SKU স্থানান্তর ও স্কেলিং কৌশল পরিকল্পনা করতে
- পরিষেবা স্তর নির্বাচনে Azure Well-Architected Framework-এর নীতিমালা প্রয়োগ করতে

## সূচিপত্র

- [SKU বোঝা](#understanding-skus)
- [পরিবেশভিত্তিক নির্বাচন](#environment-based-selection)
- [পরিষেবাভিত্তিক নির্দেশিকা](#service-specific-guidelines)
- [খরচ অপ্টিমাইজেশনের কৌশল](#cost-optimization-strategies)
- [পারফরম্যান্স বিবেচনা](#performance-considerations)
- [দ্রুত রেফারেন্স টেবিল](#quick-reference-tables)
- [যাচাইকরণ টুল](#validation-tools)

---

## SKU বোঝা

> **উদাহরণের পরিধি:** নিচের YAML SKU ম্যাপ ও পারফরম্যান্স কনফিগারেশনগুলো নকশা-সংক্রান্ত নোট, কোনো `azure.yaml` স্কিমা বা লোড-টুল কনফিগারেশন নয়। Bicep ব্লকগুলো বিকল্প/খণ্ড: একত্রে ব্যবহার করলে প্যারামিটার ও প্যারেন্ট রিসোর্স ঘোষণা করুন, অনন্য প্রতীকী নাম ব্যবহার করুন এবং মডিউলগুলোকে কার্যকর প্রকল্পে সংযুক্ত করুন। মূল্য, সীমা ও অঞ্চলে/SKU-এর প্রাপ্যতা স্থাপনের আগে আপনার সাবস্ক্রিপশনের জন্য যাচাই করতে হবে।

### SKU কী?

SKU (স্টক কিপিং ইউনিট) Azure রিসোর্সের বিভিন্ন পরিষেবা স্তর ও পারফরম্যান্সের মাত্রা নির্দেশ করে। প্রতিটি SKU-তে ভিন্ন ভিন্ন:

- **পারফরম্যান্স বৈশিষ্ট্য** (CPU, মেমরি, থ্রুপুট)
- **বৈশিষ্ট্যের প্রাপ্যতা** (স্কেলিং বিকল্প, SLA স্তর)
- **মূল্য নির্ধারণের মডেল** (ব্যবহারভিত্তিক, সংরক্ষিত সক্ষমতা)
- **আঞ্চলিক প্রাপ্যতা** (সব অঞ্চলে সব SKU পাওয়া যায় না)

### SKU নির্বাচনের মূল বিষয়

1. **কাজের চাপের প্রয়োজনীয়তা**
   - প্রত্যাশিত ট্র্যাফিক/লোডের ধরন
   - পারফরম্যান্সের প্রয়োজনীয়তা (CPU, মেমরি, I/O)
   - স্টোরেজের চাহিদা ও অ্যাক্সেসের ধরন

2. **পরিবেশের ধরন**
   - ডেভেলপমেন্ট/প্রোডাকশনের তুলনায় পরীক্ষা
   - প্রাপ্যতার প্রয়োজনীয়তা
   - নিরাপত্তা ও কমপ্লায়েন্সের চাহিদা

3. **বাজেটের সীমাবদ্ধতা**
   - প্রাথমিক খরচ বনাম পরিচালন খরচ
   - সংরক্ষিত সক্ষমতার ছাড়
   - স্বয়ংক্রিয় স্কেলিংয়ের খরচের প্রভাব

4. **প্রবৃদ্ধির পূর্বাভাস**
   - সম্প্রসারণযোগ্যতার প্রয়োজনীয়তা
   - ভবিষ্যতের বৈশিষ্ট্যের চাহিদা
   - স্থানান্তরের জটিলতা

---

## পরিবেশভিত্তিক নির্বাচন

### ডেভেলপমেন্ট পরিবেশ

**অগ্রাধিকার**: খরচ অপ্টিমাইজেশন, মৌলিক কার্যকারিতা, সহজ প্রভিশনিং/প্রভিশন বাতিল

#### প্রস্তাবিত SKU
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

#### বৈশিষ্ট্য
- **App Service**: F1 (বিনামূল্যে) অথবা B1 (বেসিক) সহজ পরীক্ষার জন্য
- **ডেটাবেস**: ন্যূনতম রিসোর্সসহ বেসিক স্তর
- **স্টোরেজ**: শুধু স্থানীয় রিডানড্যান্সিসহ Standard
- **কম্পিউট**: শেয়ার করা রিসোর্স গ্রহণযোগ্য
- **নেটওয়ার্কিং**: মৌলিক কনফিগারেশন

### স্টেজিং/পরীক্ষার পরিবেশ

**অগ্রাধিকার**: প্রোডাকশনের অনুরূপ কনফিগারেশন, খরচের ভারসাম্য, পারফরম্যান্স পরীক্ষার সক্ষমতা

#### প্রস্তাবিত SKU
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

#### বৈশিষ্ট্য
- **পারফরম্যান্স**: প্রোডাকশন সক্ষমতার ৭০-৮০%
- **বৈশিষ্ট্য**: প্রোডাকশনের অধিকাংশ বৈশিষ্ট্য সক্রিয়
- **রিডানড্যান্সি**: কিছু ভৌগোলিক রিডানড্যান্সি
- **স্কেলিং**: পরীক্ষার জন্য সীমিত স্বয়ংক্রিয় স্কেলিং
- **পর্যবেক্ষণ**: সম্পূর্ণ পর্যবেক্ষণ স্ট্যাক

### প্রোডাকশন পরিবেশ

**অগ্রাধিকার**: পারফরম্যান্স, প্রাপ্যতা, নিরাপত্তা, কমপ্লায়েন্স, সম্প্রসারণযোগ্যতা

#### প্রস্তাবিত SKU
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

#### বৈশিষ্ট্য
- **উচ্চ প্রাপ্যতা**: ৯৯.৯%+ SLA-এর প্রয়োজনীয়তা
- **পারফরম্যান্স**: নির্দিষ্ট রিসোর্স, উচ্চ থ্রুপুট
- **নিরাপত্তা**: প্রিমিয়াম নিরাপত্তা বৈশিষ্ট্য
- **স্কেলিং**: সম্পূর্ণ স্বয়ংক্রিয় স্কেলিংয়ের সক্ষমতা
- **পর্যবেক্ষণ**: ব্যাপক অবজারভেবিলিটি

---

## পরিষেবাভিত্তিক নির্দেশিকা

### Azure App Service

#### SKU সিদ্ধান্ত ম্যাট্রিক্স

| ব্যবহারের ক্ষেত্র | প্রস্তাবিত SKU | যুক্তি |
|----------|----------------|-----------|
| ডেভেলপমেন্ট/পরীক্ষা | F1 (বিনামূল্যে) অথবা B1 (বেসিক) | সাশ্রয়ী, পরীক্ষার জন্য যথেষ্ট |
| ছোট প্রোডাকশন অ্যাপ | S1 (Standard) | কাস্টম ডোমেইন, SSL, স্বয়ংক্রিয় স্কেলিং |
| মাঝারি প্রোডাকশন অ্যাপ | P1V3 (Premium V3) | উন্নত পারফরম্যান্স, আরও বৈশিষ্ট্য |
| উচ্চ ট্র্যাফিকের অ্যাপ | P2V3 বা P3V3 | নির্দিষ্ট রিসোর্স, উচ্চ পারফরম্যান্স |
| মিশন-ক্রিটিক্যাল অ্যাপ | I1V2 (Isolated V2) | নেটওয়ার্ক আইসোলেশন, নির্দিষ্ট হার্ডওয়্যার |

#### কনফিগারেশনের উদাহরণ

**ডেভেলপমেন্ট**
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

**প্রোডাকশন**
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

#### SKU নির্বাচন কাঠামো

1. **DTU-ভিত্তিক (ডেটাবেস ট্রানজ্যাকশন ইউনিট)**
   - **Basic**: ৫ DTU - ডেভেলপমেন্ট/পরীক্ষা
   - **Standard**: S0-S12 (১০-৩০০০ DTU) - সাধারণ উদ্দেশ্য
   - **Premium**: P1-P15 (১২৫-৪০০০ DTU) - পারফরম্যান্স-ক্রিটিক্যাল

2. **vCore-ভিত্তিক** (প্রোডাকশনের জন্য প্রস্তাবিত)
   - **সাধারণ উদ্দেশ্য**: ভারসাম্যপূর্ণ কম্পিউট ও স্টোরেজ
   - **ব্যবসায়িকভাবে গুরুত্বপূর্ণ**: কম লেটেন্সি, উচ্চ IOPS
   - **Hyperscale**: অত্যন্ত সম্প্রসারণযোগ্য স্টোরেজ; বর্তমান আকারের সীমা ও আঞ্চলিক সমর্থন যাচাই করুন

#### কনফিগারেশনের উদাহরণ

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

#### পরিবেশের ধরন

1. **ব্যবহারভিত্তিক**
   - ব্যবহার অনুযায়ী মূল্য
   - ডেভেলপমেন্ট ও পরিবর্তনশীল কাজের চাপের জন্য উপযুক্ত
   - শেয়ার করা অবকাঠামো

2. **নির্দিষ্ট (কাজের চাপের প্রোফাইল)**
   - নির্দিষ্ট কম্পিউট রিসোর্স
   - পূর্বানুমেয় পারফরম্যান্স
   - প্রোডাকশন কাজের চাপের জন্য বেশি উপযোগী

#### কনফিগারেশনের উদাহরণ

**ডেভেলপমেন্ট (ব্যবহারভিত্তিক)**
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

**প্রোডাকশন (নির্দিষ্ট)**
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

জোন রিডানড্যান্সির জন্য সমর্থিত-অঞ্চলের অবকাঠামো এবং উপযুক্ত VNet/সাবনেট কনফিগারেশনও প্রয়োজন, যা এখানে বাদ দেওয়া হয়েছে। এই উদাহরণে তিনটি নির্দিষ্ট নোডের বাজেট ধরা হয়েছে; ক্রস-জোন বিতরণের জন্য অন্তত দুটি অ্যাপ রেপ্লিকা কনফিগার করুন এবং জোন ব্যর্থতার জন্য উভয় রেপ্লিকা ও নোডের আকার নির্ধারণ করুন। দেখুন [Container Apps নির্ভরযোগ্যতা নির্দেশিকা](https://learn.microsoft.com/azure/reliability/reliability-azure-container-apps)। এই প্রোফাইলে অ্যাপ স্থাপন করতে, এর `workloadProfileName: 'production-profile'`সেট করুন; শুধু প্রোফাইল তৈরি করলে অ্যাপগুলো এতে স্থানান্তরিত হয় না।

### Azure Cosmos DB

#### থ্রুপুট মডেল

1. **ম্যানুয়াল প্রভিশনড থ্রুপুট**
   - পূর্বানুমেয় পারফরম্যান্স
   - সংরক্ষিত সক্ষমতার ছাড়
   - স্থিতিশীল কাজের চাপের জন্য সেরা

2. **অটোস্কেল প্রভিশনড থ্রুপুট**
   - ব্যবহারের ভিত্তিতে স্বয়ংক্রিয় স্কেলিং
   - যতটুকু ব্যবহার করবেন ততটুকুর জন্যই মূল্য দিন (ন্যূনতম সীমাসহ)
   - পরিবর্তনশীল কাজের চাপের জন্য উপযোগী

3. **সার্ভারলেস**
   - প্রতি অনুরোধ অনুযায়ী মূল্য
   - প্রভিশনড থ্রুপুট নেই
   - ডেভেলপমেন্ট ও বিরতিযুক্ত কাজের চাপের জন্য আদর্শ

#### SKU-এর উদাহরণ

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

#### স্টোরেজ অ্যাকাউন্টের ধরন

1. **Standard_LRS** - ডেভেলপমেন্ট, অ-গুরুত্বপূর্ণ ডেটা
2. **Standard_GRS** - প্রোডাকশন, ভৌগোলিক রিডানড্যান্সি প্রয়োজন
3. **Premium_LRS** - উচ্চ-পারফরম্যান্স অ্যাপ্লিকেশন
4. **Premium_ZRS** - জোন রিডানড্যান্সিসহ উচ্চ প্রাপ্যতা

#### পারফরম্যান্স স্তর

- **Standard**: সাধারণ উদ্দেশ্যে, সাশ্রয়ী
- **Premium**: উচ্চ-পারফরম্যান্স, কম-লেটেন্সির পরিস্থিতি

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

## খরচ অপ্টিমাইজেশনের কৌশল

### ১. সংরক্ষিত সক্ষমতা

উল্লেখযোগ্য ছাড় পেতে ১-৩ বছরের জন্য রিসোর্স সংরক্ষণ করুন:

```bash
# With the reservation extension available, inspect the subscription catalog
az reservations catalog show \
  --subscription-id "$AZURE_SUBSCRIPTION_ID" \
  --reserved-resource-type SqlDatabases
```

সংরক্ষণের অফার ও যোগ্য রিসোর্সের ধরন ভিন্ন হতে পারে; প্রতিটি পরিষেবার/SKU-তে সংরক্ষণ সুবিধা আছে ধরে না নিয়ে ক্যাটালগ ও কেনার শর্ত যাচাই করুন।

### ২. সঠিক আকার নির্ধারণ

ছোট SKU দিয়ে শুরু করুন এবং প্রকৃত ব্যবহারের ভিত্তিতে আকার বাড়ান:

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

### ৩. স্বয়ংক্রিয় স্কেলিং কনফিগারেশন

খরচ অপ্টিমাইজ করতে বুদ্ধিদীপ্ত স্কেলিং প্রয়োগ করুন:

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

### ৪. সময়সূচিভিত্তিক স্কেলিং

অফ-আওয়ারে স্কেল কমান:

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

## পারফরম্যান্স বিবেচনা

### বেসলাইন পারফরম্যান্সের প্রয়োজনীয়তা

SKU নির্বাচনের আগে স্পষ্ট পারফরম্যান্সের প্রয়োজনীয়তা নির্ধারণ করুন:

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

### লোড টেস্টিং

পারফরম্যান্স যাচাই করতে বিভিন্ন SKU পরীক্ষা করুন:

```bash
# Azure Load Testing service (requires an existing load-testing resource,
# the load extension, and a valid config plus referenced test script)
az load test create \
  --load-test-resource "$LOAD_TEST_RESOURCE" \
  --resource-group "$RESOURCE_GROUP" \
  --test-id "sku-performance-test" \
  --load-test-config-file load-test-config.yaml
```

### পর্যবেক্ষণ ও অপ্টিমাইজেশন

ব্যাপক পর্যবেক্ষণ ব্যবস্থা স্থাপন করুন:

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

## দ্রুত রেফারেন্স টেবিল

### App Service SKU দ্রুত রেফারেন্স

| SKU | স্তর | vCPU | RAM | স্টোরেজ | মূল্যের পরিসর | ব্যবহারের ক্ষেত্র |
|-----|------|------|-----|---------|-------------|----------|
| F1 | বিনামূল্যে | শেয়ার করা | ১GB | ১GB | বিনামূল্যে | ডেভেলপমেন্ট |
| B1 | Basic | 1 | ১.৭৫GB | ১০GB | $ | ছোট অ্যাপ |
| S1 | Standard | 1 | ১.৭৫GB | ৫০GB | $$ | প্রোডাকশন |
| P1V3 | Premium V3 | 2 | ৮GB | ২৫০GB | $$$ | উচ্চ পারফরম্যান্স |
| I1V2 | Isolated V2 | 2 | ৮GB | ১TB | $$$$ | এন্টারপ্রাইজ |

### SQL Database SKU দ্রুত রেফারেন্স

| SKU | স্তর | DTU/vCore | স্টোরেজ | মূল্যের পরিসর | ব্যবহারের ক্ষেত্র |
|-----|------|-----------|---------|-------------|----------|
| Basic | Basic | ৫ DTU | ২GB | $ | ডেভেলপমেন্ট |
| S2 | Standard | ৫০ DTU | ২৫০GB | $$ | ছোট প্রোডাকশন |
| P2 | Premium | ২৫০ DTU | ১TB | $$$ | উচ্চ পারফরম্যান্স |
| GP_Gen5_4 | সাধারণ উদ্দেশ্য | ৪ vCore | ৪TB | $$$ | ভারসাম্যপূর্ণ |
| BC_Gen5_8 | ব্যবসায়িকভাবে গুরুত্বপূর্ণ | ৮ vCore | ৪TB | $$$$ | মিশন-ক্রিটিক্যাল |

### Container Apps SKU দ্রুত রেফারেন্স

| মডেল | মূল্য নির্ধারণ | CPU/মেমরি | ব্যবহারের ক্ষেত্র |
|-------|---------|------------|----------|
| ব্যবহারভিত্তিক | ব্যবহার অনুযায়ী মূল্য | সমর্থিত CPU/মেমরির সমন্বয় পরিবেশের/প্রোফাইলের ওপর নির্ভরশীল | পরিবর্তনশীল লোডসহ ডেভেলপমেন্ট বা প্রোডাকশন |
| নির্দিষ্ট D4 | নির্দিষ্ট নোডের বিলিং | প্রতি নোডে ৪ vCPU, ১৬GiB | দীর্ঘস্থায়ী লোড/আইসোলেশনের চাহিদা |
| নির্দিষ্ট D8 | নির্দিষ্ট নোডের বিলিং | প্রতি নোডে ৮ vCPU, ৩২GiB | আরও বেশি দীর্ঘস্থায়ী লোড |

---

## যাচাইকরণ টুল

### SKU প্রাপ্যতা যাচাইকারী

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

### খরচ অনুমান স্ক্রিপ্ট

**শুধু ছদ্মকোড:** `Get-ResourceCost` নিচেরটি প্রকল্প-নির্দিষ্ট ফাংশন, যা বর্তমান আঞ্চলিক/চুক্তিভিত্তিক মূল্য ও ব্যবহারের অনুমান দিয়ে আপনাকে বাস্তবায়ন করতে হবে। এটি PowerShell বা Azure cmdlet নয়।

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

### পারফরম্যান্স যাচাইকরণ

নিচের YAML হলো প্রয়োজনীয়তার খসড়া, **নয়** Azure Load Testing, JMeter, Locust বা k6-এর ইনপুট স্কিমা। উপরের লোড-টেস্ট কমান্ড ব্যবহারের আগে এটিকে আপনার নির্বাচিত টুলের প্রকৃত কনফিগারেশনে রূপান্তর করুন।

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

## সেরা অনুশীলনের সারাংশ

### করণীয়

1. **ছোট দিয়ে শুরু করে আকার বাড়ান** প্রকৃত ব্যবহারের ভিত্তিতে
2. **বিভিন্ন পরিবেশের জন্য ভিন্ন SKU ব্যবহার করুন**
3. **পারফরম্যান্স ও খরচ নিয়মিত পর্যবেক্ষণ করুন**
4. **প্রোডাকশন কাজের চাপে সংরক্ষিত সক্ষমতার সুবিধা নিন**
5. **প্রয়োজনমতো স্বয়ংক্রিয় স্কেলিং বাস্তবায়ন করুন**
6. **বাস্তবসম্মত কাজের চাপ দিয়ে পারফরম্যান্স পরীক্ষা করুন**
7. **প্রবৃদ্ধির পরিকল্পনা করুন, তবে অতিরিক্ত প্রভিশনিং এড়িয়ে চলুন**
8. **সম্ভব হলে ডেভেলপমেন্টের জন্য বিনামূল্যের স্তর ব্যবহার করুন**

### বর্জনীয়

1. **ডেভেলপমেন্টের জন্য প্রোডাকশন SKU ব্যবহার করবেন না**
2. **আঞ্চলিক SKU প্রাপ্যতা উপেক্ষা করবেন না**
3. **ডেটা স্থানান্তরের খরচ ভুলে যাবেন না**
4. **যুক্তিসংগত কারণ ছাড়া অতিরিক্ত প্রভিশনিং করবেন না**
5. **নির্ভরতাগুলোর প্রভাব উপেক্ষা করবেন না**
6. **স্বয়ংক্রিয় স্কেলিংয়ের সীমা অতিরিক্ত উঁচুতে নির্ধারণ করবেন না**
7. **কমপ্লায়েন্সের প্রয়োজনীয়তা ভুলে যাবেন না**
8. **শুধু দামের ভিত্তিতে সিদ্ধান্ত নেবেন না**

---

**বিশেষ পরামর্শ**: প্রকৃত ব্যবহারের ধরন অনুযায়ী আপনার SKU নির্বাচন অপ্টিমাইজ করার ব্যক্তিগত সুপারিশ পেতে Azure Cost Management এবং Advisor ব্যবহার করুন।

---

**নেভিগেশন**
- **আগের পাঠ**: [সক্ষমতা পরিকল্পনা](capacity-planning.md)
- **পরবর্তী পাঠ**: [প্রাক্‌-উড়ান যাচাই](preflight-checks.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->