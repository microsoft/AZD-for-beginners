# প্রমাণীকরণ প্যাটার্ন ও পরিচালিত পরিচয়

⏱️ **আনুমানিক সময়**: পড়তে ৪৫–৬০ মিনিট; অনুশীলনগুলো সংযুক্ত করতে অতিরিক্ত সময় রাখুন | 💰 **খরচের প্রভাব**: পরিচয়/RBAC বিনামূল্যে; স্থাপন করা কম্পিউট, স্টোরেজ ও Key Vault-এর জন্য বিল দিতে হয় | ⭐ **জটিলতা**: মধ্যবর্তী

> পর্যালোচনার সময় `azd 1.37.2` (নভেম্বর ২০২৬)। এই পাঠে রয়েছে **নমুনা ইন্টিগ্রেশন অংশ, সম্পূর্ণ ডাউনলোডযোগ্য `secure-app` টেমপ্লেট নয়**. উল্লেখিত ফাইলগুলো তৈরি করুন, উপযুক্ত অবকাঠামো সরবরাহ করুন এবং স্থাপনের আগে স্থানধারকগুলো প্রতিস্থাপন করুন। পর্যালোচনার সময় কোনো Azure রিসোর্স তৈরি করা হয়নি।

**📚 শেখার পথ:**
- ← আগের: [কনফিগারেশন ব্যবস্থাপনা](configuration.md) - পরিবেশ ভেরিয়েবল ও গোপন তথ্য পরিচালনা
- 🎯 **আপনি এখানে আছেন**: প্রমাণীকরণ ও নিরাপত্তা (পরিচালিত পরিচয়, Key Vault, নিরাপদ প্যাটার্ন)
- → পরবর্তী: [কোড হিসেবে অবকাঠামো](../chapter-04-infrastructure/README.md) - রিসোর্স তৈরি ও স্থাপন
- 🏠 [কোর্সের হোম](../../README.md)

---

## আপনি যা শিখবেন

এই পাঠ সম্পন্ন করলে আপনি পারবেন:
- Azure প্রমাণীকরণ প্যাটার্ন বুঝতে (কী, সংযোগ স্ট্রিং, পরিচালিত পরিচয়)
- বাস্তবায়ন করতে **পরিচালিত পরিচয়** পাসওয়ার্ডবিহীন প্রমাণীকরণের জন্য
- গোপন তথ্য সুরক্ষিত করতে **Azure Key Vault** ইন্টিগ্রেশন
- কনফিগার করতে **ভূমিকা-ভিত্তিক অ্যাক্সেস নিয়ন্ত্রণ (RBAC)** AZD স্থাপনার জন্য
- Container Apps ও Azure পরিষেবায় নিরাপত্তার সর্বোত্তম অনুশীলন প্রয়োগ করতে
- কী-ভিত্তিক থেকে পরিচয়-ভিত্তিক প্রমাণীকরণে স্থানান্তর করতে

## পরিচালিত পরিচয় কেন গুরুত্বপূর্ণ

### সমস্যা: প্রচলিত প্রমাণীকরণ

**পরিচালিত পরিচয়ের আগে:**
```javascript
// ❌ SECURITY RISK: Hardcoded secrets in code
const connectionString = "Server=mydb.database.windows.net;User=admin;Password=P@ssw0rd123";
const storageKey = "xK7mN9pQ2wR5tY8uI0oP3aS6dF1gH4jK...";
const cosmosKey = "C2x7B9n4M1p8Q5w3E6r0T2y5U8i1O4p7...";
```

**সমস্যাগুলো:**
- 🔴 **উন্মুক্ত গোপন তথ্য** কোড, কনফিগারেশন ফাইল ও পরিবেশ ভেরিয়েবলে
- 🔴 **শংসাপত্র ঘোরানো** কোড পরিবর্তন ও পুনরায় স্থাপনের প্রয়োজন হয়
- 🔴 **নিরীক্ষার দুঃস্বপ্ন** - কে কখন কী অ্যাক্সেস করেছে?
- 🔴 **ছড়িয়ে-ছিটিয়ে থাকা** - একাধিক সিস্টেমে গোপন তথ্য ছড়িয়ে থাকে
- 🔴 **সম্মতি-সংক্রান্ত ঝুঁকি** - নিরাপত্তা নিরীক্ষায় উত্তীর্ণ হতে ব্যর্থ হয়

### সমাধান: পরিচালিত পরিচয়

**পরিচালিত পরিচয়ের পরে:**
```javascript
// ✅ SECURE: No secrets in code
const credential = new DefaultAzureCredential();
const client = new BlobServiceClient(
  "https://mystorageaccount.blob.core.windows.net",
  credential  // Azure automatically handles authentication
);
```

**সুবিধাগুলো:**
- ✅ **কোনো গোপন তথ্য নেই** কোড বা কনফিগারেশনে
- ✅ **স্বয়ংক্রিয় ঘূর্ণন** - Azure এটি পরিচালনা করে
- ✅ **সম্পূর্ণ নিরীক্ষা-রেকর্ড** Microsoft Entra ID লগে
- ✅ **কেন্দ্রীভূত নিরাপত্তা** - Azure Portal-এ পরিচালনা করুন
- ✅ **সম্মতির জন্য প্রস্তুত** - নিরাপত্তার মানদণ্ড পূরণ করে

**উপমা**: প্রচলিত প্রমাণীকরণ হলো বিভিন্ন দরজার জন্য একাধিক বাস্তব চাবি বহন করার মতো। পরিচালিত পরিচয় হলো এমন একটি নিরাপত্তা ব্যাজের মতো, যা আপনার পরিচয়ের ভিত্তিতে স্বয়ংক্রিয়ভাবে প্রবেশাধিকার দেয়—হারানো, নকল করা বা ঘোরানোর মতো কোনো চাবি নেই।

---

## স্থাপত্যের সংক্ষিপ্ত বিবরণ

### পরিচালিত পরিচয়ের মাধ্যমে প্রমাণীকরণ প্রবাহ

```mermaid
sequenceDiagram
    participant App as Your Application<br/>(Container App)
    participant MI as Managed Identity<br/>(Microsoft Entra ID)
    participant KV as Key Vault
    participant Storage as Azure Storage
    participant DB as Azure SQL
    
    App->>MI: Request access token<br/>(automatic)
    MI->>MI: Verify identity<br/>(no password needed)
    MI-->>App: Return token for requested audience<br/>(lifetime varies)
    
    App->>KV: Get secret<br/>(using token)
    KV->>KV: Check RBAC permissions
    KV-->>App: Return secret value
    
    App->>Storage: Upload blob<br/>(using token)
    Storage->>Storage: Check RBAC permissions
    Storage-->>App: Success
    
    App->>DB: Query data<br/>(using token)
    DB->>DB: Check SQL permissions
    DB-->>App: Return results
    
    Note over App,DB: Request a separate token for each service audience;<br/>SDK credentials handle caching and renewal
```

### পরিচালিত পরিচয়ের ধরন

```mermaid
graph TB
    MI[Managed Identity]
    SystemAssigned[System-Assigned Identity]
    UserAssigned[User-Assigned Identity]
    
    MI --> SystemAssigned
    MI --> UserAssigned
    
    SystemAssigned --> SA1[Lifecycle tied to resource]
    SystemAssigned --> SA2[Automatic creation/deletion]
    SystemAssigned --> SA3[Best for single resource]
    
    UserAssigned --> UA1[Independent lifecycle]
    UserAssigned --> UA2[Manual creation/deletion]
    UserAssigned --> UA3[Shared across resources]
    
    style SystemAssigned fill:#2196F3,stroke:#1976D2,stroke-width:2px,color:#fff
    style UserAssigned fill:#4CAF50,stroke:#388E3C,stroke-width:2px,color:#fff
```

| বৈশিষ্ট্য | সিস্টেম-নির্ধারিত | ব্যবহারকারী-নির্ধারিত |
|---------|----------------|---------------|
| **জীবনচক্র** | রিসোর্সের সঙ্গে যুক্ত | স্বতন্ত্র |
| **তৈরি** | রিসোর্সের সঙ্গে স্বয়ংক্রিয়ভাবে | ম্যানুয়ালি তৈরি |
| **মুছে ফেলা** | রিসোর্সের সঙ্গে মুছে যায় | রিসোর্স মুছে ফেলার পরও থাকে |
| **শেয়ারিং** | শুধু একটি রিসোর্স | একাধিক রিসোর্স |
| **ব্যবহারের ক্ষেত্র** | সহজ পরিস্থিতি | একাধিক রিসোর্সের জটিল পরিস্থিতি |
| **টেমপ্লেটের পছন্দ** | অবকাঠামোতে সংজ্ঞায়িত | অবকাঠামোতে সংজ্ঞায়িত |

---

## পূর্বশর্ত

### প্রয়োজনীয় টুল

আগের পাঠগুলো থেকে আপনার এগুলো ইতিমধ্যে ইনস্টল করা থাকা উচিত:

```bash
# Verify Azure Developer CLI
azd version
# ✅ Expected: azd version 1.0.0 or higher

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher
```

### Azure-এর প্রয়োজনীয়তা

- সক্রিয় Azure সাবস্ক্রিপশন
- নিম্নলিখিত কাজের অনুমতি:
  - পরিচালিত পরিচয় তৈরি
  - RBAC ভূমিকা বরাদ্দ
  - Key Vault রিসোর্স তৈরি
  - Container Apps স্থাপন

### পূর্বশর্ত জ্ঞান

আপনার সম্পন্ন করা থাকা উচিত:
- [ইনস্টলেশন নির্দেশিকা](../chapter-01-foundation/installation.md) - AZD সেটআপ
- [AZD-এর প্রাথমিক বিষয়](../chapter-01-foundation/azd-basics.md) - মূল ধারণা
- [কনফিগারেশন ব্যবস্থাপনা](configuration.md) - পরিবেশ ভেরিয়েবল

---

## পাঠ ১: প্রমাণীকরণ প্যাটার্ন বোঝা

### প্যাটার্ন ১: সংযোগ স্ট্রিং (পুরোনো পদ্ধতি - এড়িয়ে চলুন)

**যেভাবে কাজ করে:**
```bash
# Connection string contains credentials
STORAGE_CONNECTION_STRING="DefaultEndpointsProtocol=https;AccountName=myaccount;AccountKey=xK7mN9pQ2wR5..."
COSMOS_CONNECTION_STRING="AccountEndpoint=https://myaccount.documents.azure.com:443/;AccountKey=C2x7..."
SQL_CONNECTION_STRING="Server=myserver.database.windows.net;User=admin;Password=P@ssw0rd..."
```

**সমস্যাগুলো:**
- ❌ পরিবেশ ভেরিয়েবলে গোপন তথ্য দেখা যায়
- ❌ স্থাপন ব্যবস্থায় লগ করা হয়
- ❌ ঘোরানো কঠিন
- ❌ অ্যাক্সেসের কোনো নিরীক্ষা-রেকর্ড নেই

**কখন ব্যবহার করবেন:** যখন লক্ষ্য পরিষেবায় কী-ভিত্তিক প্রমাণীকরণ প্রয়োজন হয়। সমর্থিত হলে পরিচয়-ভিত্তিক পদ্ধতি পছন্দ করুন; অন্যথায় কীগুলো নিরাপদে সংরক্ষণ ও ঘোরান, উৎপাদন পরিবেশেও।

---

### প্যাটার্ন ২: Key Vault রেফারেন্স (আরও ভালো)

**যেভাবে কাজ করে:**
**আংশিক Bicep অংশ:** প্রয়োজনীয় ভল্ট ফিল্ড, Container App-এর পরিচয় এবং এর `configuration.secrets` এন্ট্রি বাদ দেওয়া হয়েছে। `secretRef` একটি Container App গোপন তথ্যের নাম নির্দেশ করে; এটি **নিজেই** Key Vault URI নয়। Key Vault ব্যবহার করতে, ওই নামযুক্ত গোপন তথ্যটি সংজ্ঞায়িত করুন `keyVaultUrl` এবং অনুমোদিত একটি `identity`.

```bicep
// Store secret in Key Vault
resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: 'mykv'
  properties: {
    enableRbacAuthorization: true
  }
}

// Reference in Container App
env: [
  {
    name: 'STORAGE_KEY'
    secretRef: 'storage-key'  // References Key Vault
  }
]
```

**সুবিধাগুলো:**
- ✅ গোপন তথ্য Key Vault-এ নিরাপদে সংরক্ষিত
- ✅ কেন্দ্রীভূত গোপন তথ্য ব্যবস্থাপনা
- ✅ কোড পরিবর্তন ছাড়াই ঘোরানো যায়

**সীমাবদ্ধতা:**
- ⚠️ এখনও কী ব্যবহার করা হচ্ছে/পাসওয়ার্ড
- ⚠️ Key Vault অ্যাক্সেস পরিচালনা করতে হবে

**কখন ব্যবহার করবেন:** সংযোগ স্ট্রিং থেকে পরিচালিত পরিচয়ে যাওয়ার অন্তর্বর্তী ধাপ।

---

### প্যাটার্ন ৩: পরিচালিত পরিচয় (সেরা অনুশীলন)

**যেভাবে কাজ করে:**
**আংশিক Bicep:** পরিচয়ের ব্লকটি সম্পূর্ণ Container App-এ একীভূত করুন এবং সরবরাহ করুন `storageAccount` এবং ভূমিকার সংজ্ঞা। ভূমিকা বরাদ্দের জন্য একটি নির্ধারিত `name`.

```bicep
// Enable managed identity
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'myapp'
  identity: {
    type: 'SystemAssigned'  // Automatically creates identity
  }
}

// Grant permissions
resource roleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(storageAccount.id, containerApp.id, storageBlobDataContributorRole)
  scope: storageAccount
  properties: {
    roleDefinitionId: storageBlobDataContributorRole
    principalId: containerApp.identity.principalId
    principalType: 'ServicePrincipal'
  }
}
```

**অ্যাপ্লিকেশন কোড:**
```javascript
// No secrets needed!
const { DefaultAzureCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');

const credential = new DefaultAzureCredential();
const blobServiceClient = new BlobServiceClient(
  'https://mystorageaccount.blob.core.windows.net',
  credential
);
```

**সুবিধাগুলো:**
- ✅ কোডে কোনো গোপন তথ্য নেই/কনফিগারেশনে
- ✅ শংসাপত্র স্বয়ংক্রিয়ভাবে ঘোরে
- ✅ সম্পূর্ণ নিরীক্ষা-রেকর্ড
- ✅ RBAC-ভিত্তিক অনুমতি
- ✅ সম্মতির জন্য প্রস্তুত

**কখন ব্যবহার করবেন:** Microsoft Entra প্রমাণীকরণ সমর্থনকারী পরিষেবা অ্যাক্সেস করা Azure-এ হোস্ট করা অ্যাপ্লিকেশনের জন্য এটি পছন্দ করুন।

---

### প্যাটার্ন ৪: সার্ভিস প্রিন্সিপাল (CI/CD ও অটোমেশন)

Azure-এর ভেতরে চলা রিসোর্সের জন্য পরিচালিত পরিচয়ই সর্বোত্তম পদ্ধতি *।*. কিন্তু Azure-এর **বাইরে** চলা জিনিসের ক্ষেত্রে কী হবে—যেমন কোনো বিল্ড এজেন্টে CI/CD পাইপলাইন, অথবা আপনার ল্যাপটপে এমন একটি স্ক্রিপ্ট যা ইন্টারেক্টিভ লগইন ব্যবহার করতে পারে না? সেখানেই কাজে আসে একটি **সার্ভিস প্রিন্সিপাল** : নিজস্ব শংসাপত্রসহ একটি অ-মানব পরিচয়, যার মাধ্যমে স্বয়ংক্রিয় প্রক্রিয়া সাইন ইন করতে পারে।

**যেভাবে কাজ করে:**

একটি রিসোর্স গ্রুপের জন্য সীমাবদ্ধ সার্ভিস প্রিন্সিপাল তৈরি করুন (সর্বনিম্ন প্রয়োজনীয় অনুমতি):

```bash
az ad sp create-for-rbac \
  --name "myapp-cicd" \
  --role contributor \
  --scopes "/subscriptions/<sub-id>/resourceGroups/<rg-name>"
```

এটি একটি ক্লায়েন্ট ID, ক্লায়েন্ট সিক্রেট এবং টেন্যান্ট ID দেখায়। azd এগুলো দিয়ে ইন্টারেক্টিভভাবে সাইন ইন করতে পারে:

```bash
azd auth login \
  --client-id "<appId>" \
  --client-secret "<password>" \
  --tenant-id "<tenant>"
```

**ফেডারেটেড শংসাপত্র পছন্দ করুন (OIDC) সিক্রেটের বদলে.** দীর্ঘমেয়াদি ক্লায়েন্ট সিক্রেটের পরিবর্তে, একটি ফেডারেটেড শংসাপত্র কনফিগার করুন, যাতে পাইপলাইন স্বল্পমেয়াদি টোকেন বিনিময় করতে পারে—ফাঁস হওয়া বা ঘোরানোর মতো কোনো সিক্রেট নেই:

```bash
azd auth login \
  --client-id "<appId>" \
  --federated-credential-provider "github" \
  --tenant-id "<tenant>"
```

> `azd pipeline config` এটি আপনার জন্য স্বয়ংক্রিয়ভাবে সেটআপ করে। CI/CD নির্দেশিকাগুলো দেখুন [অধ্যায় ৮](../chapter-08-production/production-ai-practices.md).

**সুবিধাগুলো:**
- ✅ Azure-এর বাইরে কাজ করে (বিল্ড এজেন্ট, অন-প্রিমিসেস, অন্যান্য ক্লাউড)
- ✅ একটিমাত্র ভূমিকা দিয়ে একটি রিসোর্স গ্রুপে সীমাবদ্ধ করা যায়
- ✅ ফেডারেটেড (OIDC) বিকল্পে সংরক্ষিত সিক্রেট লাগে না

**সুবিধা-অসুবিধা:**
- ⚠️ সিক্রেট-ভিত্তিক বিকল্পের জন্য সতর্ক সংরক্ষণ ও ঘূর্ণন প্রয়োজন
- ⚠️ ফাঁস হওয়া সিক্রেট দিয়ে SP-এর সব কাজ করা যায়—সীমা কঠোর রাখুন

**কখন ব্যবহার করবেন:** CI/CD পাইপলাইন এবং এমন অটোমেশন যা পরিচালিত পরিচয় ব্যবহার করতে পারে না। সবসময় **ফেডারেটেড/OIDC** ক্লায়েন্ট সিক্রেটের বদলে বিকল্পটি পছন্দ করুন; কাজের চাপ Azure-এর ভেতরে চললে পরিচালিত পরিচয়কেই অগ্রাধিকার দিন।

**শংসাপত্র নিরাপদে সংরক্ষণ:**
- কখনও সিক্রেট কমিট করবেন না—আপনার পাইপলাইনের সিক্রেট স্টোর ব্যবহার করুন (GitHub Actions সিক্রেট, Azure DevOps ভেরিয়েবল গ্রুপ / Key Vault).
- SP-কে তার প্রয়োজনীয় ক্ষুদ্রতম ভূমিকা ও রিসোর্স গ্রুপে সীমাবদ্ধ রাখুন।
- মেয়াদ নির্ধারণ করে ঘোরান, অথবা OIDC দিয়ে সিক্রেট পুরোপুরি বাদ দিন।

---

## পাঠ ২: AZD দিয়ে পরিচালিত পরিচয় বাস্তবায়ন

### ধাপে ধাপে বাস্তবায়ন

নিচের অংশগুলো দেখায় কীভাবে Container App প্রকল্পে পরিচালিত পরিচয় একীভূত করতে হয়। এগুলো **কপি করে চালানোর মতো স্টার্টার নয়**: এখানে Storage মডিউল, সম্পূর্ণ পরিচালিত পরিবেশ/রেজিস্ট্রি অবকাঠামো, Dockerfile এবং প্যারামিটার ফাইল—সবকিছু দেওয়া নেই। একটি কার্যকর Container Apps টেমপ্লেট দিয়ে শুরু করুন এবং রেজিস্ট্রি কনফিগারেশন ও সার্ভিস ট্যাগ অক্ষুণ্ণ রেখে এই প্যাটার্নগুলো একীভূত করুন।

### প্রকল্পের কাঠামো

```
secure-app/
├── azure.yaml                 # AZD configuration
├── infra/
│   ├── main.bicep            # Main infrastructure
│   ├── core/
│   │   ├── identity.bicep    # Managed identity setup
│   │   ├── keyvault.bicep    # Key Vault configuration
│   │   └── storage.bicep     # Storage with RBAC
│   └── app/
│       └── container-app.bicep
└── src/
    ├── app.js                # Application code
    ├── package.json
    └── Dockerfile
```

### ১. AZD কনফিগার করুন (azure.yaml)

```yaml
name: secure-app
metadata:
  template: secure-app@1.0.0

services:
  api:
    project: ./src
    language: js
    host: containerapp

# Managed identity must be enabled in the infrastructure, not by this YAML.
```

### ২. অবকাঠামো: পরিচালিত পরিচয় সক্রিয় করুন

**ফাইল: `infra/main.bicep`**

```bicep
targetScope = 'subscription'

param environmentName string
param location string = 'eastus'
param containerAppsEnvironmentId string
param containerImage string

var tags = { 'azd-env-name': environmentName }

// Resource group
resource rg 'Microsoft.Resources/resourceGroups@2021-04-01' = {
  name: 'rg-${environmentName}'
  location: location
  tags: tags
}

// Storage Account
module storage './core/storage.bicep' = {
  name: 'storage'
  scope: rg
  params: {
    name: 'st${uniqueString(rg.id)}'
    location: location
    tags: tags
  }
}

// Key Vault
module keyVault './core/keyvault.bicep' = {
  name: 'keyvault'
  scope: rg
  params: {
    name: 'kv-${uniqueString(rg.id)}'
    location: location
    tags: tags
  }
}

// Container App with Managed Identity
module containerApp './app/container-app.bicep' = {
  name: 'container-app'
  scope: rg
  params: {
    name: 'ca-${environmentName}'
    location: location
    tags: tags
    storageAccountName: storage.outputs.name
    keyVaultName: keyVault.outputs.name
    containerAppsEnvironmentId: containerAppsEnvironmentId
    containerImage: containerImage
  }
}

// Grant Container App access to Storage
module storageRoleAssignment './core/role-assignment.bicep' = {
  name: 'storage-role'
  scope: rg
  params: {
    principalId: containerApp.outputs.identityPrincipalId
    roleDefinitionId: 'ba92f5b4-2d11-453d-a403-e96b0029c9fe'  // Storage Blob Data Contributor
    targetResourceType: 'storage'
    targetResourceName: storage.outputs.name
  }
}

// Grant Container App access to Key Vault
module kvRoleAssignment './core/role-assignment.bicep' = {
  name: 'kv-role'
  scope: rg
  params: {
    principalId: containerApp.outputs.identityPrincipalId
    roleDefinitionId: '4633458b-17de-408a-b874-0445c86b69e6'  // Key Vault Secrets User
    targetResourceType: 'keyvault'
    targetResourceName: keyVault.outputs.name
  }
}

// Outputs
output AZURE_STORAGE_ACCOUNT_NAME string = storage.outputs.name
output AZURE_KEY_VAULT_NAME string = keyVault.outputs.name
output APP_URL string = containerApp.outputs.url
```

### ৩. সিস্টেম-নির্ধারিত পরিচয়সহ Container App

**ফাইল: `infra/app/container-app.bicep`**

```bicep
param name string
param location string
param tags object = {}
param storageAccountName string
param keyVaultName string
param containerAppsEnvironmentId string
param containerImage string

resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: name
  location: location
  tags: union(tags, { 'azd-service-name': 'api' })
  identity: {
    type: 'SystemAssigned'  // 🔑 Enable managed identity
  }
  properties: {
    managedEnvironmentId: containerAppsEnvironmentId
    configuration: {
      ingress: {
        external: true
        targetPort: 3000
      }
    }
    template: {
      containers: [
        {
          name: 'api'
          image: containerImage // Must exist; configure registry credentials for private images
          resources: {
            cpu: json('0.5')
            memory: '1Gi'
          }
          env: [
            {
              name: 'AZURE_STORAGE_ACCOUNT_NAME'
              value: storageAccountName
            }
            {
              name: 'AZURE_KEY_VAULT_NAME'
              value: keyVaultName
            }
            // 🔑 No secrets - managed identity handles authentication!
          ]
        }
      ]
    }
  }
}

// Output the identity for RBAC assignments
output identityPrincipalId string = containerApp.identity.principalId
output id string = containerApp.id
output url string = 'https://${containerApp.properties.configuration.ingress.fqdn}'
```

### ৪. RBAC ভূমিকা বরাদ্দ মডিউল

**ফাইল: `infra/core/role-assignment.bicep`**

```bicep
param principalId string
param roleDefinitionId string  // Azure built-in role ID
@allowed(['storage', 'keyvault'])
param targetResourceType string
param targetResourceName string

// Typed existing resources give Bicep a valid resource scope, not a string ID.
resource storageTarget 'Microsoft.Storage/storageAccounts@2023-01-01' existing = {
  name: targetResourceName
}
resource vaultTarget 'Microsoft.KeyVault/vaults@2023-02-01' existing = {
  name: targetResourceName
}

resource storageAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = if (targetResourceType == 'storage') {
  name: guid(storageTarget.id, principalId, roleDefinitionId)
  scope: storageTarget
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', roleDefinitionId)
    principalId: principalId
    principalType: 'ServicePrincipal'
  }
}

resource vaultAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = if (targetResourceType == 'keyvault') {
  name: guid(vaultTarget.id, principalId, roleDefinitionId)
  scope: vaultTarget
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', roleDefinitionId)
    principalId: principalId
    principalType: 'ServicePrincipal'
  }
}

// This module assigns at the target resource scope, not the whole resource group.
```

### ৫. পরিচালিত পরিচয়সহ অ্যাপ্লিকেশন কোড

**ফাইল: `src/app.js`**

```javascript
const express = require('express');
const { DefaultAzureCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');
const { SecretClient } = require('@azure/keyvault-secrets');

const app = express();
const PORT = process.env.PORT || 3000;

// 🔑 Initialize credential (works automatically with managed identity)
const credential = new DefaultAzureCredential();

// Azure Storage setup
const storageAccountName = process.env.AZURE_STORAGE_ACCOUNT_NAME;
const blobServiceClient = new BlobServiceClient(
  `https://${storageAccountName}.blob.core.windows.net`,
  credential  // No keys needed!
);

// Key Vault setup
const keyVaultName = process.env.AZURE_KEY_VAULT_NAME;
const secretClient = new SecretClient(
  `https://${keyVaultName}.vault.azure.net`,
  credential  // No keys needed!
);

// Health check
app.get('/health', (req, res) => {
  res.json({ status: 'healthy', authentication: 'managed-identity' });
});

// Upload file to blob storage
app.post('/upload', async (req, res) => {
  try {
    const containerClient = blobServiceClient.getContainerClient('uploads');
    await containerClient.createIfNotExists();
    
    const blobName = `file-${Date.now()}.txt`;
    const blockBlobClient = containerClient.getBlockBlobClient(blobName);
    
    const content = 'Hello from managed identity!';
    await blockBlobClient.upload(content, Buffer.byteLength(content));
    
    res.json({
      success: true,
      blobName: blobName,
      message: 'File uploaded using managed identity!'
    });
  } catch (error) {
    console.error('Upload error:', error);
    res.status(500).json({ error: error.message });
  }
});

// Get secret from Key Vault
app.get('/secret/:name', async (req, res) => {
  try {
    const secretName = req.params.name;
    const secret = await secretClient.getSecret(secretName);
    
    res.json({
      name: secretName,
      retrieved: secret.value !== undefined, // Never return the secret value to callers
      message: 'Secret retrieved using managed identity!'
    });
  } catch (error) {
    console.error('Secret error:', error);
    res.status(500).json({ error: error.message });
  }
});

// List blob containers (demonstrates read access)
app.get('/containers', async (req, res) => {
  try {
    const containers = [];
    for await (const container of blobServiceClient.listContainers()) {
      containers.push(container.name);
    }
    
    res.json({
      containers: containers,
      count: containers.length,
      message: 'Containers listed using managed identity!'
    });
  } catch (error) {
    console.error('List error:', error);
    res.status(500).json({ error: error.message });
  }
});

app.listen(PORT, () => {
  console.log(`Secure API listening on port ${PORT}`);
  console.log('Authentication: Managed Identity (passwordless)');
});
```

**ফাইল: `src/package.json`**

```json
{
  "name": "secure-app",
  "version": "1.0.0",
  "dependencies": {
    "express": "^4.18.2",
    "@azure/identity": "^4.0.0",
    "@azure/storage-blob": "^12.17.0",
    "@azure/keyvault-secrets": "^4.7.0"
  },
  "scripts": {
    "start": "node app.js"
  }
}
```

### ৬. স্থাপন ও পরীক্ষা

এই কমান্ডগুলো শুধু চালান **সম্পন্ন করার** পরে, আপনার নিজস্ব প্রকল্পে অনুপস্থিত অবকাঠামো, Dockerfile এবং উপযুক্ত `main.parameters.json` সম্পন্ন করার পরে। azd-এ প্রমাণীকরণ করুন `azd auth login`; পরে Azure CLI পরীক্ষার জন্য আলাদাভাবে সাইন ইন করুন `az login` । দেখানো এন্ডপয়েন্টগুলো উদাহরণস্বরূপ; প্রকাশ্যে ব্যবহারের আগে যথাযথ অ্যাক্সেস নিয়ন্ত্রণ প্রয়োজন।

```bash
# Initialize AZD environment
azd init

# Deploy infrastructure and application
azd up

# Get the app URL
APP_URL=$(azd env get-value APP_URL)

# Test health check
curl $APP_URL/health
```

**✅ প্রত্যাশিত আউটপুট:**
```json
{
  "status": "healthy",
  "authentication": "managed-identity"
}
```

**ব্লব আপলোড পরীক্ষা:**
```bash
curl -X POST $APP_URL/upload
```

**✅ প্রত্যাশিত আউটপুট:**
```json
{
  "success": true,
  "blobName": "file-1700404800000.txt",
  "message": "File uploaded using managed identity!"
}
```

**কনটেইনার তালিকা পরীক্ষা:**
```bash
curl $APP_URL/containers
```

**✅ প্রত্যাশিত আউটপুট:**
```json
{
  "containers": ["uploads"],
  "count": 1,
  "message": "Containers listed using managed identity!"
}
```

---

## সাধারণ Azure RBAC ভূমিকা

### পরিচালিত পরিচয়ের জন্য বিল্ট-ইন ভূমিকা ID

| পরিষেবা | ভূমিকার নাম | ভূমিকা ID | অনুমতি |
|---------|-----------|---------|-------------|
| **স্টোরেজ** | Storage Blob Data Reader | `2a2b9908-6ea1-4ae2-8e65-a410df84e7d1` | ব্লব ও কনটেইনার পড়া |
| **স্টোরেজ** | Storage Blob Data Contributor | `ba92f5b4-2d11-453d-a403-e96b0029c9fe` | ব্লব পড়া, লেখা ও মুছে ফেলা |
| **স্টোরেজ** | Storage Queue Data Contributor | `974c5e8b-45b9-4653-ba55-5f855dd0fb88` | কিউ পড়া, লেখা ও মুছে ফেলা/বার্তা |
| **Key Vault** | Key Vault Secrets User | `4633458b-17de-408a-b874-0445c86b69e6` | গোপন তথ্য পড়া |
| **Key Vault** | Key Vault Secrets Officer | `b86a8fe4-44ce-4948-aee5-eccb2c155cd7` | গোপন তথ্য পড়া, লেখা ও মুছে ফেলা |
| **Cosmos DB** | Cosmos DB Built-in Data Reader | `00000000-0000-0000-0000-000000000001` | Cosmos DB ডেটা পড়া |
| **Cosmos DB** | Cosmos DB Built-in Data Contributor | `00000000-0000-0000-0000-000000000002` | Cosmos DB ডেটা পড়া ও লেখা |
| **SQL Database** | SQL DB Contributor | `9b7fa17d-e63e-47b0-bb0a-15c516ac86ec` | ডেটাবেস রিসোর্স পরিচালনা; SQL ডেটা অ্যাক্সেসের অনুমতি দেয় না |
| **Service Bus** | Azure Service Bus Data Owner | `090c5cfd-751d-490a-894a-3ce6f1109419` | বার্তা পাঠানো, গ্রহণ ও পরিচালনা |

### ভূমিকা ID খুঁজে বের করার পদ্ধতি

Cosmos DB for NoSQL-এর ওপরের দুটি ID হলো **নেটিভ Cosmos ডেটা-প্লেন ভূমিকা সংজ্ঞা**, Azure RBAC সাবস্ক্রিপশন ভূমিকা ID নয়। এগুলো বরাদ্দ করুন `az cosmosdb sql role assignment create` (অথবা `Microsoft.DocumentDB/databaseAccounts/sqlRoleAssignments`)দিয়ে, `az role assignment create`দিয়ে নয়। SQL ডেটা অ্যাক্সেসের জন্য Entra ডেটাবেস ব্যবহারকারী ও SQL অনুমতি দরকার।

```bash
# List all built-in roles
az role definition list --query "[].{Name:roleName, ID:name}" --output table

# Search for specific role
az role definition list --query "[?contains(roleName, 'Storage Blob')].{Name:roleName, ID:name}" --output table

# Get role details
az role definition list --name "Storage Blob Data Contributor"
```

---

## ব্যবহারিক অনুশীলন

**তিনটি অনুশীলনেরই ইন্টিগ্রেশন-পূর্বশর্ত:** আপনার নিজস্ব প্রকল্পে একটি কার্যকর Container App টেমপ্লেট, উপযুক্ত Bicep রিসোর্স, Azure CLI/azd-এ সাইন-ইন এবং প্রয়োজনীয় ভূমিকা বরাদ্দ করার ক্ষমতা। এগুলো নির্দেশিত অভিযোজন, স্বয়ংসম্পূর্ণ স্থানীয় স্টার্টার নয়; নমুনা রিসোর্সের নামগুলো আপনার স্থাপিত নাম দিয়ে প্রতিস্থাপন করুন।

### অনুশীলন ১: বিদ্যমান অ্যাপের জন্য পরিচালিত পরিচয় সক্রিয় করুন ⭐⭐ (মাঝারি)

**লক্ষ্য**: বিদ্যমান Container App স্থাপনায় পরিচালিত পরিচয় যোগ করুন

**পরিস্থিতি**: আপনার একটি Container App আছে, যা সংযোগ স্ট্রিং ব্যবহার করে। এটিকে পরিচালিত পরিচয়ে রূপান্তর করুন।

**শুরুর অবস্থা**: এই কনফিগারেশনসহ Container App:

```bicep
// ❌ Current: Using connection string
env: [
  {
    name: 'STORAGE_CONNECTION_STRING'
    secretRef: 'storage-connection'
  }
]
```

**ধাপসমূহ**:

1. **Bicep-এ পরিচালিত পরিচয় সক্রিয় করুন:**

```bicep
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'myapp'
  identity: {
    type: 'SystemAssigned'  // Add this
  }
  // ... rest of configuration
}
```

2. **Storage অ্যাক্সেস দিন:**

```bicep
// Get storage account reference
resource storageAccount 'Microsoft.Storage/storageAccounts@2023-01-01' existing = {
  name: storageAccountName
}

// Assign role
resource roleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(containerApp.id, 'ba92f5b4-2d11-453d-a403-e96b0029c9fe', storageAccount.id)
  scope: storageAccount
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', 'ba92f5b4-2d11-453d-a403-e96b0029c9fe')
    principalId: containerApp.identity.principalId
    principalType: 'ServicePrincipal'
  }
}
```

3. **অ্যাপ্লিকেশন কোড আপডেট করুন:**

**আগে (সংযোগ স্ট্রিং):**
```javascript
const { BlobServiceClient } = require('@azure/storage-blob');

const blobServiceClient = BlobServiceClient.fromConnectionString(
  process.env.STORAGE_CONNECTION_STRING
);
```

**পরে (পরিচালিত পরিচয়):**
```javascript
const { DefaultAzureCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');

const credential = new DefaultAzureCredential();
const blobServiceClient = new BlobServiceClient(
  `https://${process.env.STORAGE_ACCOUNT_NAME}.blob.core.windows.net`,
  credential
);
```

4. **পরিবেশ ভেরিয়েবল আপডেট করুন:**

```bicep
env: [
  {
    name: 'STORAGE_ACCOUNT_NAME'
    value: storageAccountName  // Just the name, no secrets!
  }
  // Remove STORAGE_CONNECTION_STRING
]
```

5. **স্থাপন ও পরীক্ষা করুন:**

```bash
# Redeploy
azd up

# Test that it still works
APP_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail -X POST "$APP_URL/upload"
```

**✅ সফলতার শর্ত:**
- ✅ অ্যাপ্লিকেশন ত্রুটি ছাড়াই স্থাপিত হয়
- ✅ Storage অপারেশনগুলো কাজ করে (আপলোড, তালিকা, ডাউনলোড)
- ✅ পরিবেশ ভেরিয়েবলে কোনো সংযোগ স্ট্রিং নেই
- ✅ Azure Portal-এর "Identity" ট্যাবে পরিচয় দেখা যায়

**যাচাইকরণ:**

```bash
# Check managed identity is enabled
az containerapp show \
  --name myapp \
  --resource-group rg-myapp \
  --query "identity.type"
# ✅ Expected: "SystemAssigned"

# Check role assignment
az role assignment list \
  --assignee $(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv) \
  --scope /subscriptions/{sub-id}/resourceGroups/rg-myapp/providers/Microsoft.Storage/storageAccounts/mystorageaccount
# ✅ Expected: Shows "Storage Blob Data Contributor" role
```

**সময়**: ২০–৩০ মিনিট

---

### অনুশীলন ২: ব্যবহারকারী-নির্ধারিত পরিচয় দিয়ে একাধিক পরিষেবায় অ্যাক্সেস ⭐⭐⭐ (উন্নত)

**লক্ষ্য**: একাধিক Container App-এর মধ্যে শেয়ার করা ব্যবহারকারী-নির্ধারিত পরিচয় তৈরি করুন

**পরিস্থিতি**: আপনার ৩টি মাইক্রোসার্ভিসের একই Storage অ্যাকাউন্ট ও Key Vault অ্যাক্সেস করা প্রয়োজন।

**ধাপসমূহ**:

1. **ব্যবহারকারী-নির্ধারিত পরিচয় তৈরি করুন:**

**ফাইল: `infra/core/identity.bicep`**

```bicep
param name string
param location string
param tags object = {}

resource userAssignedIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: name
  location: location
  tags: tags
}

output id string = userAssignedIdentity.id
output principalId string = userAssignedIdentity.properties.principalId
output clientId string = userAssignedIdentity.properties.clientId
```

2. **ব্যবহারকারী-নির্ধারিত পরিচয়ে ভূমিকা বরাদ্দ করুন:**

```bicep
// In main.bicep
module userIdentity './core/identity.bicep' = {
  name: 'user-identity'
  scope: rg
  params: {
    name: 'id-${environmentName}'
    location: location
    tags: tags
  }
}

// Grant Storage access
resource storageRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(storageAccount.id, environmentName, 'storage-contributor')
  scope: storageAccount
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', 'ba92f5b4-2d11-453d-a403-e96b0029c9fe')
    principalId: userIdentity.outputs.principalId
    principalType: 'ServicePrincipal'
  }
}

// Grant Key Vault access
resource kvRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(keyVault.id, environmentName, 'kv-secrets-user')
  scope: keyVault
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '4633458b-17de-408a-b874-0445c86b69e6')
    principalId: userIdentity.outputs.principalId
    principalType: 'ServicePrincipal'
  }
}
```

3. **একাধিক Container App-এ পরিচয় বরাদ্দ করুন:**

```bicep
resource apiGateway 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'api-gateway'
  identity: {
    type: 'UserAssigned'
    userAssignedIdentities: {
      '${userIdentity.outputs.id}': {}
    }
  }
  // ... rest of config
}

resource productService 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'product-service'
  identity: {
    type: 'UserAssigned'
    userAssignedIdentities: {
      '${userIdentity.outputs.id}': {}
    }
  }
  // ... rest of config
}

resource orderService 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'order-service'
  identity: {
    type: 'UserAssigned'
    userAssignedIdentities: {
      '${userIdentity.outputs.id}': {}
    }
  }
  // ... rest of config
}
```

4. **অ্যাপ্লিকেশন কোড (সব পরিষেবায় একই প্যাটার্ন ব্যবহার করুন):**

```javascript
const { ManagedIdentityCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');

// For user-assigned identity, specify the client ID
const credential = new ManagedIdentityCredential(
  process.env.AZURE_CLIENT_ID  // User-assigned identity client ID
);

// Alternative (choose ONE credential declaration):
// const { DefaultAzureCredential } = require('@azure/identity');
// const credential = new DefaultAzureCredential({
//   managedIdentityClientId: process.env.AZURE_CLIENT_ID
// });

const blobServiceClient = new BlobServiceClient(
  `https://${process.env.STORAGE_ACCOUNT_NAME}.blob.core.windows.net`,
  credential
);
```

প্রতিটি Container App-এর রানটাইম সেট করুন `AZURE_CLIENT_ID` তে `userIdentity.outputs.clientId` এবং `STORAGE_ACCOUNT_NAME` Bicep-এ আপনার স্টোরেজের নামে। শুধু পরিচয় বরাদ্দ করা বা চালানো `azd env set` এই রানটাইম মানগুলো কনফিগার করে না।

5. **ডেপ্লয় ও যাচাই করুন:**

```bash
azd up

# Test all services can access storage
# Replace with the actual ingress URLs reported for your three services
curl --fail -X POST "$API_GATEWAY_URL/upload"
curl --fail -X POST "$PRODUCT_SERVICE_URL/upload"
curl --fail -X POST "$ORDER_SERVICE_URL/upload"
```

**✅ সাফল্যের মানদণ্ড:**
- ✅ ৩টি পরিষেবায় একটি পরিচয় শেয়ার করা হয়েছে
- ✅ সব পরিষেবা Storage ও Key Vault অ্যাক্সেস করতে পারে
- ✅ একটি পরিষেবা মুছে ফেললেও পরিচয়টি থেকে যায়
- ✅ অনুমতি কেন্দ্রীয়ভাবে পরিচালনা করা যায়

**ব্যবহারকারী-নির্ধারিত পরিচয়ের সুবিধা:**
- একটি পরিচয় পরিচালনা করলেই হয়
- পরিষেবাগুলোর মধ্যে সামঞ্জস্যপূর্ণ অনুমতি
- পরিষেবা মুছে গেলেও পরিচয়টি থেকে যায়
- জটিল আর্কিটেকচারের জন্য আরও উপযোগী

**সময়**: ৩০–৪০ মিনিট

---

### অনুশীলন ৩: Key Vault সিক্রেট রোটেশন বাস্তবায়ন ⭐⭐⭐ (উন্নত)

**লক্ষ্য**: Key Vault-এ তৃতীয় পক্ষের API কী সংরক্ষণ করা এবং ম্যানেজড আইডেন্টিটি ব্যবহার করে সেগুলো অ্যাক্সেস করা

**পরিস্থিতি**: আপনার অ্যাপকে একটি বাহ্যিক API-তে কল করতে হবে (OpenAI, Stripe, SendGrid) যার জন্য API কী প্রয়োজন।

**ধাপসমূহ**:

1. **RBAC-সহ Key Vault তৈরি করুন:**

**ফাইল: `infra/core/keyvault.bicep`**

```bicep
param name string
param location string
param tags object = {}

resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: name
  location: location
  tags: tags
  properties: {
    enableRbacAuthorization: true  // Use RBAC instead of access policies
    sku: {
      family: 'A'
      name: 'standard'
    }
    tenantId: subscription().tenantId
    enableSoftDelete: true
    softDeleteRetentionInDays: 90
  }
}

// Allow Container App to read secrets
output id string = keyVault.id
output name string = keyVault.name
output uri string = keyVault.properties.vaultUri
```

2. **Key Vault-এ সিক্রেট সংরক্ষণ করুন:**

```bash
# Get Key Vault name
KV_NAME=$(azd env get-value AZURE_KEY_VAULT_NAME)

# Store third-party API keys
az keyvault secret set \
  --vault-name $KV_NAME \
  --name "OpenAI-ApiKey" \
  --value "sk-proj-xxxxxxxxxxxxx"

az keyvault secret set \
  --vault-name $KV_NAME \
  --name "Stripe-ApiKey" \
  --value "sk_live_xxxxxxxxxxxxx"

az keyvault secret set \
  --vault-name $KV_NAME \
  --name "SendGrid-ApiKey" \
  --value "SG.xxxxxxxxxxxxx"
```

3. **সিক্রেট সংগ্রহের জন্য অ্যাপ্লিকেশন কোড:**

**ফাইল: `src/config.js`**

```javascript
const { DefaultAzureCredential } = require('@azure/identity');
const { SecretClient } = require('@azure/keyvault-secrets');

class Config {
  constructor() {
    this.credential = new DefaultAzureCredential();
    this.secretClient = new SecretClient(
      `https://${process.env.AZURE_KEY_VAULT_NAME}.vault.azure.net`,
      this.credential
    );
    this.cache = {};
  }

  async getSecret(secretName) {
    // Check cache first
    if (this.cache[secretName]) {
      return this.cache[secretName];
    }

    try {
      const secret = await this.secretClient.getSecret(secretName);
      this.cache[secretName] = secret.value;
      console.log(`✅ Retrieved secret: ${secretName}`);
      return secret.value;
    } catch (error) {
      console.error(`❌ Failed to get secret ${secretName}:`, error.message);
      throw error;
    }
  }

  async getOpenAIKey() {
    return this.getSecret('OpenAI-ApiKey');
  }

  async getStripeKey() {
    return this.getSecret('Stripe-ApiKey');
  }

  async getSendGridKey() {
    return this.getSecret('SendGrid-ApiKey');
  }
}

module.exports = new Config();
```

4. **অ্যাপ্লিকেশনে সিক্রেট ব্যবহার করুন:**

**ফাইল: `src/app.js`**

এই **প্রতিস্থাপনযোগ্য অ্যাপ্লিকেশন অংশটির** প্রয়োজন `npm install openai`একটি আসল তৃতীয় পক্ষের কী, অ্যাক্সেসযোগ্য একটি মডেল এবং আপনার কার্যকর প্রকল্পের অবকাঠামো। এটি Azure OpenAI ডেপ্লয়মেন্টে নয়, সরাসরি OpenAI-তে কল করে। নিচের প্লেসহোল্ডার কী দিয়ে অনুরোধ অনুমোদিত হবে না।

```javascript
const express = require('express');
const config = require('./config');
const { OpenAI } = require('openai');

const app = express();

// Initialize OpenAI with key from Key Vault
let openaiClient;

async function initializeServices() {
  const openaiKey = await config.getOpenAIKey();
  openaiClient = new OpenAI({ apiKey: openaiKey });
  console.log('✅ Services initialized with secrets from Key Vault');
}

app.post('/chat', async (req, res) => {
  try {
    const completion = await openaiClient.chat.completions.create({
      model: 'gpt-4.1',
      messages: [{ role: 'user', content: 'Hello!' }]
    });
    
    res.json({
      response: completion.choices[0].message.content,
      authentication: 'Key from Key Vault via Managed Identity'
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Start listening only after initialization succeeds.
initializeServices().then(() => {
  app.listen(3000, () => console.log('Key Vault demo running'));
}).catch(error => {
  console.error('Initialization failed:', error.message);
  process.exitCode = 1;
});
```

5. **ডেপ্লয় ও পরীক্ষা করুন:**

```bash
azd up

# Test that API keys work
curl -X POST https://myapp.azurecontainerapps.io/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello AI"}'
```

**✅ সাফল্যের মানদণ্ড:**
- ✅ কোডে বা পরিবেশ ভেরিয়েবলে কোনো API কী নেই
- ✅ অ্যাপ্লিকেশন Key Vault থেকে কী সংগ্রহ করে
- ✅ তৃতীয় পক্ষের API সঠিকভাবে কাজ করে
- ✅ কোড পরিবর্তন ছাড়াই কী রোটেট করা যায়

**একটি সিক্রেট রোটেট করুন:**

```bash
# Update secret in Key Vault
az keyvault secret set \
  --vault-name $KV_NAME \
  --name "OpenAI-ApiKey" \
  --value "sk-proj-NEW_KEY_HERE"

# Find the active revision name, then restart it to clear the in-process cache
az containerapp revision list --name myapp --resource-group rg-myapp --output table
az containerapp revision restart \
  --name myapp \
  --resource-group rg-myapp \
  --revision "<active-revision-name>"
```

**সময়**: ২৫–৩৫ মিনিট

---

## জ্ঞান যাচাই

### ১. প্রমাণীকরণ প্যাটার্ন ✓

আপনার ধারণা যাচাই করুন:

- [ ] **প্রশ্ন ১**: প্রমাণীকরণের তিনটি প্রধান প্যাটার্ন কী? 
  - **উত্তর**: কানেকশন স্ট্রিং (লিগ্যাসি), Key Vault রেফারেন্স (রূপান্তরকালীন), ম্যানেজড আইডেন্টিটি (সেরা)

- [ ] **প্রশ্ন ২**: কানেকশন স্ট্রিংয়ের চেয়ে ম্যানেজড আইডেন্টিটি ভালো কেন?
  - **উত্তর**: কোডে কোনো সিক্রেট নেই, স্বয়ংক্রিয় রোটেশন, পূর্ণ অডিট ট্রেইল, RBAC অনুমতি

- [ ] **প্রশ্ন ৩**: সিস্টেম-নির্ধারিত পরিচয়ের পরিবর্তে কখন ব্যবহারকারী-নির্ধারিত পরিচয় ব্যবহার করবেন?
  - **উত্তর**: একাধিক রিসোর্সে পরিচয় শেয়ার করতে হলে, অথবা পরিচয়ের জীবনচক্র রিসোর্সের জীবনচক্র থেকে স্বতন্ত্র হলে

**নিজে করে যাচাই করুন:**
```bash
# Check what type of identity your app uses
az containerapp show \
  --name myapp \
  --resource-group rg-myapp \
  --query "identity.type"

# List all role assignments for the identity
az role assignment list \
  --assignee $(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv)
```

---

### ২. RBAC ও অনুমতি ✓

আপনার ধারণা যাচাই করুন:

- [ ] **প্রশ্ন ১**: “Storage Blob Data Contributor”-এর রোল ID কী?
  - **উত্তর**: `ba92f5b4-2d11-453d-a403-e96b0029c9fe`

- [ ] **প্রশ্ন ২**: “Key Vault Secrets User” কী কী অনুমতি দেয়?
  - **উত্তর**: সিক্রেট পড়ার অনুমতি בלבד (তৈরি, আপডেট বা মুছে ফেলা যায় না)

- [ ] **প্রশ্ন ৩**: Container App-কে Azure SQL অ্যাক্সেস কীভাবে দেবেন?
  - **উত্তর**: Microsoft Entra প্রমাণীকরণ কনফিগার করুন, পরিচয়টিকে ডেটাবেস ব্যবহারকারী হিসেবে তৈরি করুন এবং প্রয়োজনীয় SQL অনুমতি দিন। “SQL DB Contributor” শুধু Azure রিসোর্স পরিচালনা করে; এটি কোয়েরি চালানোর অনুমোদন দেয় না।

**নিজে করে যাচাই করুন:**
```bash
# Find specific role
az role definition list --name "Storage Blob Data Contributor"

# Check what roles are assigned to your identity
PRINCIPAL_ID=$(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv)
az role assignment list --assignee $PRINCIPAL_ID --output table
```

---

### ৩. Key Vault ইন্টিগ্রেশন ✓

আপনার ধারণা যাচাই করুন:

- [ ] **প্রশ্ন ১**: অ্যাক্সেস পলিসির পরিবর্তে Key Vault-এর জন্য RBAC কীভাবে সক্রিয় করবেন?
  - **উত্তর**: সেট করুন `enableRbacAuthorization: true` Bicep-এ

- [ ] **প্রশ্ন ২**: কোন Azure SDK লাইব্রেরি ম্যানেজড আইডেন্টিটি প্রমাণীকরণ পরিচালনা করে?
  - **উত্তর**: `@azure/identity` সহ `DefaultAzureCredential` ক্লাস

- [ ] **প্রশ্ন ৩**: Key Vault সিক্রেট কতক্ষণ ক্যাশে থাকে?
  - **উত্তর**: অ্যাপ্লিকেশনভেদে নির্ভরশীল; নিজের ক্যাশিং কৌশল বাস্তবায়ন করুন

**নিজে করে যাচাই করুন:**
```bash
# Test Key Vault access
az keyvault secret show \
  --vault-name $KV_NAME \
  --name "OpenAI-ApiKey" \
  --query "{name:name,enabled:attributes.enabled}"

# Check RBAC is enabled
az keyvault show \
  --name $KV_NAME \
  --query "properties.enableRbacAuthorization"
# ✅ Expected: true
```

---

## নিরাপত্তার সেরা অনুশীলন

### ✅ যা করবেন:

1. **প্রোডাকশনে সর্বদা ম্যানেজড আইডেন্টিটি ব্যবহার করুন**
   ```bicep
   identity: {
     type: 'SystemAssigned'
   }
   ```

2. **সর্বনিম্ন-সুবিধার RBAC রোল ব্যবহার করুন**
   - সম্ভব হলে “Reader” রোল ব্যবহার করুন
   - প্রয়োজন না হলে “Owner” বা “Contributor” ব্যবহার এড়িয়ে চলুন

3. **তৃতীয় পক্ষের কী Key Vault-এ সংরক্ষণ করুন**
   ```javascript
   const apiKey = await secretClient.getSecret('ThirdPartyApiKey');
   ```

4. **অডিট লগিং সক্রিয় করুন** (আংশিক রিসোর্স অংশ; আপনার ভল্ট ও ওয়ার্কস্পেসের ঘোষণার সঙ্গে একত্র করুন)
   ```bicep
   resource vaultDiagnostics 'Microsoft.Insights/diagnosticSettings@2021-05-01-preview' = {
     name: 'vault-audit'
     scope: keyVault
     properties: {
       workspaceId: logAnalytics.id
       logs: [{ category: 'AuditEvent', enabled: true }]
     }
   }
   ```

5. **ডেভেলপমেন্টের জন্য আলাদা পরিচয় ব্যবহার করুন/স্টেজিং/প্রোড**
   ```bash
   azd env new dev
   azd env new staging
   azd env new prod
   ```

6. **নিয়মিত সিক্রেট রোটেট করুন**
   - Key Vault সিক্রেটের মেয়াদ শেষ হওয়ার তারিখ নির্ধারণ করুন
   - Azure Functions দিয়ে রোটেশন স্বয়ংক্রিয় করুন

### ❌ যা করবেন না:

1. **কখনোই সিক্রেট হার্ডকোড করবেন না**
   ```javascript
   // ❌ BAD
   const apiKey = "sk-proj-xxxxxxxxxxxxx";
   ```

2. **প্রোডাকশনে কানেকশন স্ট্রিং ব্যবহার করবেন না**
   ```javascript
   // ❌ BAD
   BlobServiceClient.fromConnectionString(process.env.STORAGE_CONNECTION_STRING)
   ```

3. **অতিরিক্ত অনুমতি দেবেন না**
   ```bicep
   // ❌ BAD - too much access
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '8e3af657-a8ff-443c-a75c-2fe8c4bcb635')
   
   // ✅ GOOD - least privilege
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '2a2b9908-6ea1-4ae2-8e65-a410df84e7d1')
   ```

4. **সিক্রেট লগ করবেন না**
   ```javascript
   // ❌ BAD
   console.log('API Key:', apiKey);
   
   // ✅ GOOD
   console.log('API Key retrieved successfully');
   ```

5. **পরিবেশগুলোর মধ্যে প্রোডাকশন পরিচয় শেয়ার করবেন না**
   ```bicep
   // ❌ BAD - same identity for dev and prod
   // ✅ GOOD - separate identities per environment
   ```

---

## সমস্যা সমাধানের নির্দেশিকা

### সমস্যা: Azure Storage অ্যাক্সেস করার সময় “Unauthorized”

**লক্ষণ:**
```
Error: Unauthorized (403)
AuthorizationPermissionMismatch: This request is not authorized to perform this operation
```

**নির্ণয়:**

```bash
# Check if managed identity is enabled
az containerapp show \
  --name myapp \
  --resource-group rg-myapp \
  --query "identity.type"
# ✅ Expected: "SystemAssigned" or "UserAssigned"

# Check role assignments
PRINCIPAL_ID=$(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv)
az role assignment list --assignee $PRINCIPAL_ID

# Expected: Should see "Storage Blob Data Contributor" or similar role
```

**সমাধান:**

1. **সঠিক RBAC রোল দিন:**
```bash
STORAGE_ID=$(az storage account show --name mystorageaccount --resource-group rg-myapp --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Storage Blob Data Contributor" \
  --scope $STORAGE_ID
```

2. **প্রচার হওয়ার জন্য অপেক্ষা করুন (৫–১০ মিনিট লাগতে পারে):**
```bash
# Check role assignment status
az role assignment list --assignee $PRINCIPAL_ID --scope $STORAGE_ID
```

3. **অ্যাপ্লিকেশন কোড সঠিক ক্রেডেনশিয়াল ব্যবহার করছে কি না যাচাই করুন:**
```javascript
// Make sure you're using DefaultAzureCredential
const credential = new DefaultAzureCredential();
```

---

### সমস্যা: Key Vault অ্যাক্সেস প্রত্যাখ্যাত

**লক্ষণ:**
```
Error: Forbidden (403)
The user, group or application does not have secrets get permission
```

**নির্ণয়:**

```bash
# Check Key Vault RBAC is enabled
az keyvault show \
  --name $KV_NAME \
  --query "properties.enableRbacAuthorization"
# ✅ Expected: true

# Check role assignments
az role assignment list \
  --assignee $PRINCIPAL_ID \
  --scope /subscriptions/{sub-id}/resourceGroups/rg-myapp/providers/Microsoft.KeyVault/vaults/$KV_NAME
```

**সমাধান:**

1. **Key Vault-এ RBAC সক্রিয় করুন:**
```bash
az keyvault update \
  --name $KV_NAME \
  --enable-rbac-authorization true
```

2. **Key Vault Secrets User রোল দিন:**
```bash
KV_ID=$(az keyvault show --name $KV_NAME --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Key Vault Secrets User" \
  --scope $KV_ID
```

---

### সমস্যা: DefaultAzureCredential স্থানীয়ভাবে ব্যর্থ হচ্ছে

**লক্ষণ:**
```
Error: DefaultAzureCredential failed to retrieve a token
CredentialUnavailableError: No credential available
```

**নির্ণয়:**

```bash
# Check if you're logged in
az account show

# Check Azure CLI authentication
az ad signed-in-user show
```

**সমাধান:**

1. **Azure CLI-তে সাইন ইন করুন:**
```bash
az login
```

2. **Azure সাবস্ক্রিপশন সেট করুন:**
```bash
az account set --subscription "Your Subscription Name"
```

3. **স্থানীয় ডেভেলপমেন্টের জন্য পরিবেশ ভেরিয়েবল ব্যবহার করুন:**
```bash
export AZURE_TENANT_ID="your-tenant-id"
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
```

4. **অথবা স্থানীয়ভাবে ভিন্ন ক্রেডেনশিয়াল ব্যবহার করুন:**
```javascript
const { DefaultAzureCredential, AzureCliCredential } = require('@azure/identity');

// Use AzureCliCredential for local dev
const credential = process.env.NODE_ENV === 'production' 
  ? new DefaultAzureCredential()
  : new AzureCliCredential();
```

---

### সমস্যা: রোল অ্যাসাইনমেন্ট প্রচার হতে অনেক সময় লাগছে

**লক্ষণ:**
- রোল সফলভাবে অ্যাসাইন করা হয়েছে
- এখনো 403 ত্রুটি দেখা যাচ্ছে
- অ্যাক্সেসে অনিয়মিত সমস্যা (মাঝে মাঝে কাজ করে, মাঝে মাঝে করে না)

**ব্যাখ্যা:**
Azure RBAC পরিবর্তন বিশ্বজুড়ে প্রচার হতে ৫–১০ মিনিট লাগতে পারে।

**সমাধান:**

```bash
# Wait and retry
echo "Waiting for RBAC propagation..."
sleep 300  # Wait 5 minutes

# Test access
curl --fail -X POST "$APP_URL/upload"

# If still failing, restart the app
az containerapp revision restart \
  --name myapp \
  --resource-group rg-myapp \
  --revision "<active-revision-name>"
```

---

## খরচ বিবেচনা

### ম্যানেজড আইডেন্টিটির খরচ

| রিসোর্স | খরচ |
|----------|------|
| **ম্যানেজড আইডেন্টিটি** | 🆓 **বিনামূল্যে** - কোনো চার্জ নেই |
| **RBAC রোল অ্যাসাইনমেন্ট** | 🆓 **বিনামূল্যে** - কোনো চার্জ নেই |
| **Microsoft Entra ID টোকেন অনুরোধ** | 🆓 **বিনামূল্যে** - অন্তর্ভুক্ত |
| **Key Vault অপারেশন** | $প্রতি ১০,০০০ অপারেশনে ০.০৩ |
| **Key Vault সিক্রেট স্টোরেজ** | বর্তমান মূল্য যাচাই করুন; প্রতি সিক্রেটের জন্য মাসিক স্টোরেজ ফি আছে বলে ধরে নেবেন না |

**ম্যানেজড আইডেন্টিটি খরচ বাঁচায় যেভাবে:**
- ✅ পরিষেবা-থেকে-পরিষেবা প্রমাণীকরণে Key Vault অপারেশন বাদ দিয়ে
- ✅ নিরাপত্তা-ঘটনা কমিয়ে (ক্রেডেনশিয়াল ফাঁস না হওয়া)
- ✅ পরিচালনাগত কাজের চাপ কমিয়ে (ম্যানুয়াল রোটেশন না থাকা)

অ্যাপ্লিকেশনের অনুরোধের সংখ্যা Key Vault অপারেশনের সংখ্যার সমান নয়: ক্যাশিং ও রোটেশন প্যাটার্ন সিক্রেট পড়ার খরচ নির্ধারণ করে। পরিচয় ব্যবহার করলে কম্পিউট/ও স্টোরেজের চার্জ বাদ যায় না। আপনার অঞ্চলের জন্য [Key Vault-এর মূল্য](https://azure.microsoft.com/pricing/details/key-vault/) এবং Azure Pricing Calculator দেখে হিসাব করুন; শুধু অনুরোধের সংখ্যা থেকে মাসিক সাশ্রয় অনুমান করবেন না।

---

## আরও জানুন

### অফিশিয়াল ডকুমেন্টেশন
- [Azure Managed Identity](https://learn.microsoft.com/entra/identity/managed-identities-azure-resources/overview)
- [Azure RBAC](https://learn.microsoft.com/azure/role-based-access-control/overview)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/overview)
- [DefaultAzureCredential](https://learn.microsoft.com/dotnet/api/azure.identity.defaultazurecredential)

### SDK ডকুমেন্টেশন
- [@azure/identity (Node.js)](https://www.npmjs.com/package/@azure/identity)
- [Azure.Identity (C#)](https://www.nuget.org/packages/Azure.Identity/)
- [azure-identity (Python)](https://pypi.org/project/azure-identity/)

### এই কোর্সে পরবর্তী ধাপ
- ← আগের: [কনফিগারেশন ব্যবস্থাপনা](configuration.md)
- → পরবর্তী: [কোড হিসেবে অবকাঠামো](../chapter-04-infrastructure/README.md)
- 🏠 [কোর্সের হোম](../../README.md)

### সম্পর্কিত উদাহরণ
- [Microsoft Foundry Models চ্যাটের উদাহরণ](../../../../examples/azure-openai-chat) - Microsoft Foundry Models-এর জন্য ম্যানেজড আইডেন্টিটি ব্যবহার করে
- [মাইক্রোসার্ভিস উদাহরণ](../../../../examples/microservices) - একাধিক পরিষেবার প্রমাণীকরণ প্যাটার্ন

---

## সারাংশ

**আপনি শিখেছেন:**
- ✅ প্রমাণীকরণের তিনটি প্যাটার্ন (কানেকশন স্ট্রিং, Key Vault, ম্যানেজড আইডেন্টিটি)
- ✅ AZD-তে কীভাবে ম্যানেজড আইডেন্টিটি সক্রিয় ও কনফিগার করতে হয়
- ✅ Azure পরিষেবাগুলোর জন্য RBAC রোল অ্যাসাইনমেন্ট
- ✅ তৃতীয় পক্ষের সিক্রেটের জন্য Key Vault ইন্টিগ্রেশন
- ✅ ব্যবহারকারী-নির্ধারিত বনাম সিস্টেম-নির্ধারিত পরিচয়
- ✅ নিরাপত্তার সেরা অনুশীলন ও সমস্যা সমাধান

**মূল বিষয়গুলো:**
1. **প্রোডাকশনে সর্বদা ম্যানেজড আইডেন্টিটি ব্যবহার করুন** - কোনো সিক্রেট নেই, স্বয়ংক্রিয় রোটেশন
2. **সর্বনিম্ন-সুবিধার RBAC রোল ব্যবহার করুন** - শুধু প্রয়োজনীয় অনুমতিই দিন
3. **তৃতীয় পক্ষের কী Key Vault-এ সংরক্ষণ করুন** - কেন্দ্রীয়ভাবে সিক্রেট ব্যবস্থাপনা
4. **প্রতিটি পরিবেশের জন্য আলাদা পরিচয় রাখুন** - ডেভেলপমেন্ট, স্টেজিং, প্রোডাকশন আলাদা রাখুন
5. **অডিট লগিং সক্রিয় করুন** - কে কী অ্যাক্সেস করেছে তা অনুসরণ করুন

**পরবর্তী ধাপ:**
1. উপরের ব্যবহারিক অনুশীলনগুলো সম্পন্ন করুন
2. বিদ্যমান অ্যাপকে কানেকশন স্ট্রিং থেকে ম্যানেজড আইডেন্টিটিতে স্থানান্তর করুন
3. নতুনদের জন্য ডেপ্লয়মেন্ট ধাপগুলো আবার দেখুন: [প্রথম প্রকল্প](../chapter-01-foundation/first-project.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->