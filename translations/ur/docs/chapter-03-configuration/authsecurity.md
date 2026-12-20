# تصدیق کے طریقے اور منظم شناخت

⏱️ **متوقع وقت**: پڑھنے کے لیے 45–60 منٹ؛ مشقیں مربوط کرنے کے لیے اضافی وقت رکھیں | 💰 **لاگت پر اثر**: شناخت/RBAC مفت ہیں؛ تعینات کردہ کمپیوٹ، اسٹوریج اور Key Vault کے اخراجات لاگو ہوتے ہیں | ⭐ **پیچیدگی**: درمیانی

> جائزہ لیا گیا `azd 1.37.2` (نومبر 2026)۔ اس سبق میں شامل ہیں **مثالی انضمامی حصے، مکمل طور پر ڈاؤن لوڈ کے قابل `secure-app` ٹیمپلیٹ نہیں**. حوالہ کردہ فائلیں بنائیں، مطابقت رکھنے والا انفراسٹرکچر فراہم کریں، اور تعیناتی سے پہلے پلیس ہولڈرز تبدیل کریں۔ جائزے کے دوران Azure کے کوئی وسائل فراہم نہیں کیے گئے۔

**📚 سیکھنے کا راستہ:**
- ← پچھلا: [کنفیگریشن کا انتظام](configuration.md) - ماحول کے متغیرات اور رازوں کا انتظام
- 🎯 **آپ یہاں ہیں**: تصدیق اور سیکیورٹی (منظم شناخت، Key Vault، محفوظ طریقے)
- → اگلا: [انفراسٹرکچر بطور کوڈ](../chapter-04-infrastructure/README.md) - وسائل فراہم اور تعینات کریں
- 🏠 [کورس کا مرکزی صفحہ](../../README.md)

---

## آپ کیا سیکھیں گے

یہ سبق مکمل کرنے کے بعد، آپ یہ کر سکیں گے:
- Azure کے تصدیقی طریقوں کو سمجھنا (کیز، کنکشن سٹرنگز، منظم شناخت)
- نافذ کرنا **منظم شناخت** بغیر پاس ورڈ کے تصدیق کے لیے
- رازوں کو محفوظ بنانا **Azure Key Vault** انضمام
- ترتیب دینا **کردار پر مبنی رسائی کنٹرول (RBAC)** AZD تعیناتیوں کے لیے
- Container Apps اور Azure سروسز میں سیکیورٹی کے بہترین طریقے اپنانا
- کلید پر مبنی تصدیق سے شناخت پر مبنی تصدیق کی طرف منتقل ہونا

## منظم شناخت کیوں اہم ہے

### مسئلہ: روایتی تصدیق

**منظم شناخت سے پہلے:**
```javascript
// ❌ SECURITY RISK: Hardcoded secrets in code
const connectionString = "Server=mydb.database.windows.net;User=admin;Password=P@ssw0rd123";
const storageKey = "xK7mN9pQ2wR5tY8uI0oP3aS6dF1gH4jK...";
const cosmosKey = "C2x7B9n4M1p8Q5w3E6r0T2y5U8i1O4p7...";
```

**مسائل:**
- 🔴 **افشا شدہ راز** کوڈ، کنفیگریشن فائلوں اور ماحول کے متغیرات میں
- 🔴 **اسناد کو تبدیل کرنا** اس کے لیے کوڈ میں تبدیلیاں اور دوبارہ تعیناتی درکار ہوتی ہے
- 🔴 **آڈٹ کی مشکلات** - کس نے، کب، کس چیز تک رسائی حاصل کی؟
- 🔴 **پھیلاؤ** - راز کئی نظاموں میں بکھرے ہوئے
- 🔴 **تعمیل کے خطرات** - سیکیورٹی آڈٹ میں ناکامی

### حل: منظم شناخت

**منظم شناخت کے بعد:**
```javascript
// ✅ SECURE: No secrets in code
const credential = new DefaultAzureCredential();
const client = new BlobServiceClient(
  "https://mystorageaccount.blob.core.windows.net",
  credential  // Azure automatically handles authentication
);
```

**فوائد:**
- ✅ **کوئی راز نہیں** کوڈ یا کنفیگریشن میں
- ✅ **خودکار تبدیلی** - Azure اس کا انتظام کرتا ہے
- ✅ **مکمل آڈٹ ریکارڈ** Microsoft Entra ID لاگز میں
- ✅ **مرکزی سیکیورٹی** - Azure Portal میں انتظام کریں
- ✅ **تعمیل کے لیے تیار** - سیکیورٹی معیارات پر پورا اترتا ہے

**مثال**: روایتی تصدیق ایسے ہے جیسے مختلف دروازوں کے لیے کئی اصلی چابیاں ساتھ لے کر چلنا۔ منظم شناخت ایسے ہے جیسے ایک سیکیورٹی بیج ہو جو آپ کی شناخت کے مطابق خود بخود رسائی دے—نہ کوئی چابی کھونے، نقل کرنے یا تبدیل کرنے کی ضرورت۔

---

## آرکیٹیکچر کا جائزہ

### منظم شناخت کے ساتھ تصدیق کا بہاؤ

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

### منظم شناخت کی اقسام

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

| خصوصیت | سسٹم کے ذریعے تفویض کردہ | صارف کے ذریعے تفویض کردہ |
|---------|----------------|---------------|
| **لائف سائیکل** | وسیلے سے منسلک | آزاد |
| **تخلیق** | وسیلے کے ساتھ خودکار | دستی تخلیق |
| **حذف** | وسیلے کے ساتھ حذف | وسیلہ حذف ہونے کے بعد بھی برقرار |
| **اشتراک** | صرف ایک وسیلہ | متعدد وسائل |
| **استعمال کی صورت** | سادہ صورتیں | متعدد وسائل کی پیچیدہ صورتیں |
| **ٹیمپلیٹ کا انتخاب** | انفراسٹرکچر میں متعین | انفراسٹرکچر میں متعین |

---

## ضروری شرائط

### درکار ٹولز

پچھلے اسباق کے دوران یہ پہلے ہی انسٹال ہو جانے چاہییں:

```bash
# Verify Azure Developer CLI
azd version
# ✅ Expected: azd version 1.0.0 or higher

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher
```

### Azure کے تقاضے

- فعال Azure سبسکرپشن
- درکار اجازتیں:
  - منظم شناختیں بنانا
  - RBAC کردار تفویض کرنا
  - Key Vault وسائل بنانا
  - Container Apps تعینات کرنا

### علم کی ضروری شرائط

آپ نے یہ مکمل کیے ہونے چاہییں:
- [انسٹالیشن گائیڈ](../chapter-01-foundation/installation.md) - AZD سیٹ اپ
- [AZD کی بنیادی باتیں](../chapter-01-foundation/azd-basics.md) - بنیادی تصورات
- [کنفیگریشن کا انتظام](configuration.md) - ماحول کے متغیرات

---

## سبق 1: تصدیق کے طریقوں کو سمجھنا

### طریقہ 1: کنکشن سٹرنگز (پرانا طریقہ — اس سے گریز کریں)

**یہ کیسے کام کرتا ہے:**
```bash
# Connection string contains credentials
STORAGE_CONNECTION_STRING="DefaultEndpointsProtocol=https;AccountName=myaccount;AccountKey=xK7mN9pQ2wR5..."
COSMOS_CONNECTION_STRING="AccountEndpoint=https://myaccount.documents.azure.com:443/;AccountKey=C2x7..."
SQL_CONNECTION_STRING="Server=myserver.database.windows.net;User=admin;Password=P@ssw0rd..."
```

**مسائل:**
- ❌ راز ماحول کے متغیرات میں نظر آتے ہیں
- ❌ تعیناتی کے نظاموں میں لاگ ہو جاتے ہیں
- ❌ تبدیل کرنا مشکل
- ❌ رسائی کا کوئی آڈٹ ریکارڈ نہیں

**کب استعمال کریں:** جب ہدف سروس کے لیے کلید پر مبنی تصدیق ضروری ہو۔ جہاں معاونت ہو وہاں شناخت کو ترجیح دیں؛ ورنہ کلیدوں کو محفوظ طریقے سے رکھیں اور انہیں تبدیل کرتے رہیں، بشمول پروڈکشن میں۔

---

### طریقہ 2: Key Vault حوالہ جات (بہتر)

**یہ کیسے کام کرتا ہے:**
**جزوی Bicep حصے:** درکار والٹ فیلڈز، Container App کی شناخت، اور اس کی `configuration.secrets` اندراج شامل نہیں ہیں۔ `secretRef` Container App کے سیکرٹ کا نام بتاتا ہے؛ یہ **خود** Key Vault URI نہیں ہے۔ Key Vault استعمال کرنے کے لیے، اس نام والے سیکرٹ کی تعریف کریں، جس میں `keyVaultUrl` اور مجاز `identity`.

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

**فوائد:**
- ✅ راز Key Vault میں محفوظ ہوتے ہیں
- ✅ رازوں کا مرکزی انتظام
- ✅ کوڈ میں تبدیلی کے بغیر رازوں کی تبدیلی

**حدود:**
- ⚠️ اب بھی کلیدیں استعمال ہو رہی ہیں/پاس ورڈز
- ⚠️ Key Vault تک رسائی کا انتظام کرنا ہوگا

**کب استعمال کریں:** کنکشن سٹرنگز سے منظم شناخت کی طرف منتقلی کا مرحلہ۔

---

### طریقہ 3: منظم شناخت (بہترین طریقہ)

**یہ کیسے کام کرتا ہے:**
**جزوی Bicep:** شناخت کے بلاک کو مکمل Container App میں ضم کریں اور فراہم کریں `storageAccount` اور کردار کی تعریف۔ کردار کی تفویض کے لیے ایک متعین `name`.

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

**ایپلیکیشن کوڈ:**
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

**فوائد:**
- ✅ کوڈ میں کوئی راز نہیں/کنفیگریشن
- ✅ اسناد کی خودکار تبدیلی
- ✅ مکمل آڈٹ ریکارڈ
- ✅ RBAC پر مبنی اجازتیں
- ✅ تعمیل کے لیے تیار

**کب استعمال کریں:** Azure پر ہوسٹ کردہ ایسی ایپلیکیشنز کے لیے ترجیح دیں جو Microsoft Entra تصدیق کی معاونت کرنے والی سروسز تک رسائی حاصل کرتی ہیں۔

---

### طریقہ 4: سروس پرنسپلز (CI/CD اور آٹومیشن)

Azure کے اندر چلنے والے وسائل کے لیے *منظم شناخت بہترین معیار ہے*. لیکن ان چیزوں کا کیا جو **باہر** Azure—مثلاً بلڈ ایجنٹ پر CI/CD پائپ لائن، یا آپ کے لیپ ٹاپ پر کوئی ایسی اسکرپٹ جو آپ کا انٹرایکٹو لاگ اِن استعمال نہیں کر سکتی؟ اسی جگہ **سروس پرنسپل** کام آتا ہے: ایک غیر انسانی شناخت، جس کی اپنی اسناد ہوتی ہیں اور خودکار عمل ان کے ذریعے سائن اِن کر سکتا ہے۔

**یہ کیسے کام کرتا ہے:**

وسائل کے گروپ تک محدود سروس پرنسپل بنائیں (کم سے کم مراعات):

```bash
az ad sp create-for-rbac \
  --name "myapp-cicd" \
  --role contributor \
  --scopes "/subscriptions/<sub-id>/resourceGroups/<rg-name>"
```

اس سے کلائنٹ ID، کلائنٹ سیکرٹ اور ٹیننٹ ID پرنٹ ہوتے ہیں۔ azd ان کے ذریعے بغیر انٹرایکٹو سائن اِن کر سکتا ہے:

```bash
azd auth login \
  --client-id "<appId>" \
  --client-secret "<password>" \
  --tenant-id "<tenant>"
```

**فیڈریٹڈ اسناد کو ترجیح دیں (OIDC) رازوں کے بجائے.** طویل مدت تک کارآمد کلائنٹ سیکرٹ کے بجائے، فیڈریٹڈ اسناد ترتیب دیں تاکہ پائپ لائن مختصر مدت کا ٹوکن حاصل کرے—نہ کوئی سیکرٹ افشا ہونے کا خطرہ، نہ اسے تبدیل کرنے کی ضرورت:

```bash
azd auth login \
  --client-id "<appId>" \
  --federated-credential-provider "github" \
  --tenant-id "<tenant>"
```

> `azd pipeline config` یہ خودکار طور پر آپ کے لیے ترتیب دیتا ہے۔ CI/CD کی مرحلہ وار رہنمائی [باب 8](../chapter-08-production/production-ai-practices.md).

**فوائد:**
- ✅ Azure سے باہر کام کرتا ہے (بلڈ ایجنٹس، آن پریمیسس، دیگر کلاؤڈز)
- ✅ ایک کردار کے ساتھ صرف ایک وسائل کے گروپ تک محدود کیا جا سکتا ہے
- ✅ فیڈریٹڈ (OIDC) طریقے میں کوئی محفوظ شدہ سیکرٹ استعمال نہیں ہوتا

**سمجھوتے:**
- ⚠️ سیکرٹ پر مبنی طریقے میں محتاط محفوظ رکھنے اور تبدیلی کی ضرورت ہوتی ہے
- ⚠️ افشا شدہ سیکرٹ سے SP کی تمام کارروائیاں ممکن ہیں—دائرۂ اختیار محدود رکھیں

**کب استعمال کریں:** CI/CD پائپ لائنز اور ایسی آٹومیشن کے لیے جو منظم شناخت استعمال نہیں کر سکتی۔ ہمیشہ **فیڈریٹڈ/OIDC** طریقے کو کلائنٹ سیکرٹ پر ترجیح دیں، اور جب بھی ورک لوڈ Azure کے اندر چلتا ہو تو منظم شناخت کو ترجیح دیں۔

**اسناد کو محفوظ طریقے سے رکھنا:**
- راز کبھی بھی کمٹ نہ کریں—اپنی پائپ لائن کا سیکرٹ اسٹور استعمال کریں (GitHub Actions secrets، Azure DevOps variable groups / Key Vault).
- SP کو صرف اس کم سے کم کردار اور وسائل کے گروپ تک محدود رکھیں جس کی اسے ضرورت ہے۔
- میعاد ختم ہونے کی تاریخ مقرر کرکے اسے تبدیل کریں، یا OIDC کے ذریعے سیکرٹ کو مکمل طور پر ختم کریں۔

---

## سبق 2: AZD کے ساتھ منظم شناخت نافذ کرنا

### مرحلہ وار نفاذ

درج ذیل حصے دکھاتے ہیں کہ Container App پروجیکٹ میں منظم شناخت کیسے شامل کی جائے۔ یہ **کاپی کرکے فوراً چلانے کے لیے ابتدائی ٹیمپلیٹ نہیں ہیں**: یہاں Storage ماڈیول، مکمل منظم ماحول/رجسٹری انفراسٹرکچر، Dockerfile اور پیرامیٹر فائل سب فراہم نہیں کیے گئے۔ کسی فعال Container Apps ٹیمپلیٹ سے آغاز کریں اور ان طریقوں کو اس میں ضم کریں، جبکہ اس کی رجسٹری کنفیگریشن اور سروس ٹیگز برقرار رکھیں۔

### پروجیکٹ کی ساخت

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

### 1. AZD ترتیب دیں (azure.yaml)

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

### 2. انفراسٹرکچر: منظم شناخت فعال کریں

**فائل: `infra/main.bicep`**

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

### 3. سسٹم کے ذریعے تفویض کردہ شناخت کے ساتھ Container App

**فائل: `infra/app/container-app.bicep`**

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

### 4. RBAC کردار کی تفویض کا ماڈیول

**فائل: `infra/core/role-assignment.bicep`**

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

### 5. منظم شناخت کے ساتھ ایپلیکیشن کوڈ

**فائل: `src/app.js`**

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

**فائل: `src/package.json`**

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

### 6. تعینات کریں اور جانچیں

یہ کمانڈز صرف اسی وقت چلائیں **بعد** جب اپنے پروجیکٹ میں غائب انفراسٹرکچر، Dockerfile اور مطابقت رکھنے والی `main.parameters.json` مکمل کر لیں۔ azd میں توثیق کے لیے سائن اِن کریں `azd auth login`؛ بعد میں Azure CLI کی جانچوں کے لیے الگ سے سائن اِن کریں `az login` دکھائے گئے اینڈپوائنٹس صرف مثالیں ہیں؛ انہیں عوامی استعمال کے لیے کھولنے سے پہلے مناسب رسائی کنٹرول درکار ہے۔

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

**✅ متوقع آؤٹ پٹ:**
```json
{
  "status": "healthy",
  "authentication": "managed-identity"
}
```

**بلاب اپ لوڈ کی جانچ:**
```bash
curl -X POST $APP_URL/upload
```

**✅ متوقع آؤٹ پٹ:**
```json
{
  "success": true,
  "blobName": "file-1700404800000.txt",
  "message": "File uploaded using managed identity!"
}
```

**کنٹینر کی فہرست کی جانچ:**
```bash
curl $APP_URL/containers
```

**✅ متوقع آؤٹ پٹ:**
```json
{
  "containers": ["uploads"],
  "count": 1,
  "message": "Containers listed using managed identity!"
}
```

---

## Azure کے عام RBAC کردار

### منظم شناخت کے لیے پہلے سے موجود کرداروں کی IDs

| سروس | کردار کا نام | کردار کی ID | اجازتیں |
|---------|-----------|---------|-------------|
| **اسٹوریج** | Storage Blob Data Reader | `2a2b9908-6ea1-4ae2-8e65-a410df84e7d1` | بلابز اور کنٹینرز پڑھیں |
| **اسٹوریج** | Storage Blob Data Contributor | `ba92f5b4-2d11-453d-a403-e96b0029c9fe` | بلابز پڑھیں، لکھیں، حذف کریں |
| **اسٹوریج** | Storage Queue Data Contributor | `974c5e8b-45b9-4653-ba55-5f855dd0fb88` | قطاریں پڑھیں، لکھیں، حذف کریں/پیغامات |
| **Key Vault** | Key Vault Secrets User | `4633458b-17de-408a-b874-0445c86b69e6` | راز پڑھیں |
| **Key Vault** | Key Vault Secrets Officer | `b86a8fe4-44ce-4948-aee5-eccb2c155cd7` | راز پڑھیں، لکھیں، حذف کریں |
| **Cosmos DB** | Cosmos DB Built-in Data Reader | `00000000-0000-0000-0000-000000000001` | Cosmos DB کا ڈیٹا پڑھیں |
| **Cosmos DB** | Cosmos DB Built-in Data Contributor | `00000000-0000-0000-0000-000000000002` | Cosmos DB کا ڈیٹا پڑھیں، لکھیں |
| **SQL Database** | SQL DB Contributor | `9b7fa17d-e63e-47b0-bb0a-15c516ac86ec` | ڈیٹابیس وسائل کا انتظام؛ SQL ڈیٹا تک رسائی نہیں دیتا |
| **Service Bus** | Azure Service Bus Data Owner | `090c5cfd-751d-490a-894a-3ce6f1109419` | پیغامات بھیجیں، وصول کریں، ان کا انتظام کریں |

### کردار کی IDs کیسے تلاش کریں

اوپر دی گئی Cosmos DB for NoSQL کی دونوں IDs **مقامی Cosmos ڈیٹا پلین کے کردار کی تعریفیں ہیں**, Azure RBAC سبسکرپشن کردار کی IDs نہیں۔ انہیں اس کے ذریعے تفویض کریں `az cosmosdb sql role assignment create` (یا `Microsoft.DocumentDB/databaseAccounts/sqlRoleAssignments`)کے ذریعے نہیں `az role assignment create`۔ SQL ڈیٹا تک رسائی کے لیے Entra ڈیٹابیس صارف اور SQL اجازتیں درکار ہیں۔

```bash
# List all built-in roles
az role definition list --query "[].{Name:roleName, ID:name}" --output table

# Search for specific role
az role definition list --query "[?contains(roleName, 'Storage Blob')].{Name:roleName, ID:name}" --output table

# Get role details
az role definition list --name "Storage Blob Data Contributor"
```

---

## عملی مشقیں

**تینوں مشقوں کے لیے انضمام کی ضروری شرائط:** اپنے پروجیکٹ میں فعال Container App ٹیمپلیٹ، مطابقت رکھنے والے Bicep وسائل، Azure CLI/azd میں سائن اِن، اور مطلوبہ کردار تفویض کرنے کا اختیار۔ یہ رہنمائی کے ساتھ کی جانے والی تبدیلیاں ہیں، الگ سے چلنے والے مقامی ابتدائی ٹیمپلیٹس نہیں؛ نمونہ وسائل کے ناموں کو اپنے تعینات کردہ ناموں سے بدلیں۔

### مشق 1: موجودہ ایپ کے لیے منظم شناخت فعال کریں ⭐⭐ (درمیانی)

**مقصد**: موجودہ Container App تعیناتی میں منظم شناخت شامل کریں

**صورتِ حال**: آپ کے پاس کنکشن سٹرنگز استعمال کرنے والی Container App ہے۔ اسے منظم شناخت پر منتقل کریں۔

**ابتدائی حالت**: اس کنفیگریشن والی Container App:

```bicep
// ❌ Current: Using connection string
env: [
  {
    name: 'STORAGE_CONNECTION_STRING'
    secretRef: 'storage-connection'
  }
]
```

**اقدامات**:

1. **Bicep میں منظم شناخت فعال کریں:**

```bicep
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'myapp'
  identity: {
    type: 'SystemAssigned'  // Add this
  }
  // ... rest of configuration
}
```

2. **Storage تک رسائی دیں:**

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

3. **ایپلیکیشن کوڈ اپ ڈیٹ کریں:**

**پہلے (کنکشن سٹرنگ):**
```javascript
const { BlobServiceClient } = require('@azure/storage-blob');

const blobServiceClient = BlobServiceClient.fromConnectionString(
  process.env.STORAGE_CONNECTION_STRING
);
```

**بعد (منظم شناخت):**
```javascript
const { DefaultAzureCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');

const credential = new DefaultAzureCredential();
const blobServiceClient = new BlobServiceClient(
  `https://${process.env.STORAGE_ACCOUNT_NAME}.blob.core.windows.net`,
  credential
);
```

4. **ماحول کے متغیرات اپ ڈیٹ کریں:**

```bicep
env: [
  {
    name: 'STORAGE_ACCOUNT_NAME'
    value: storageAccountName  // Just the name, no secrets!
  }
  // Remove STORAGE_CONNECTION_STRING
]
```

5. **تعینات کریں اور جانچیں:**

```bash
# Redeploy
azd up

# Test that it still works
APP_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail -X POST "$APP_URL/upload"
```

**✅ کامیابی کے معیار:**
- ✅ ایپلیکیشن بغیر کسی خرابی کے تعینات ہو جائے
- ✅ اسٹوریج کی کارروائیاں کام کریں (اپ لوڈ، فہرست بنانا، ڈاؤن لوڈ)
- ✅ ماحول کے متغیرات میں کوئی کنکشن سٹرنگ نہ ہو
- ✅ Azure Portal کے "Identity" حصے میں شناخت دکھائی دے

**تصدیق:**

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

**وقت**: 20–30 منٹ

---

### مشق 2: صارف کے ذریعے تفویض کردہ شناخت کے ساتھ متعدد سروسز تک رسائی ⭐⭐⭐ (اعلیٰ)

**مقصد**: متعدد Container Apps میں مشترکہ صارف کے ذریعے تفویض کردہ شناخت بنائیں

**صورتِ حال**: آپ کے پاس 3 مائیکروسروسز ہیں جنہیں ایک ہی Storage اکاؤنٹ اور Key Vault تک رسائی درکار ہے۔

**اقدامات**:

1. **صارف کے ذریعے تفویض کردہ شناخت بنائیں:**

**فائل: `infra/core/identity.bicep`**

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

2. **صارف کے ذریعے تفویض کردہ شناخت کو کردار تفویض کریں:**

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

3. **متعدد Container Apps کو ایک ہی شناخت دیں:**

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

4. **ایپلیکیشن کوڈ (تمام سروسز ایک ہی طریقہ استعمال کریں):**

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

ہر Container App کے رن ٹائم کو `AZURE_CLIENT_ID` پر `userIdentity.outputs.clientId` اور `STORAGE_ACCOUNT_NAME` اپنے اسٹوریج کے نام پر Bicep میں سیٹ کریں۔ صرف شناخت تفویض کرنا یا `azd env set` چلانا ان رن ٹائم اقدار کو کنفیگر نہیں کرتا۔

5. **تعینات کریں اور تصدیق کریں:**

```bash
azd up

# Test all services can access storage
# Replace with the actual ingress URLs reported for your three services
curl --fail -X POST "$API_GATEWAY_URL/upload"
curl --fail -X POST "$PRODUCT_SERVICE_URL/upload"
curl --fail -X POST "$ORDER_SERVICE_URL/upload"
```

**✅ کامیابی کے معیار:**
- ✅ 3 سروسز میں ایک مشترکہ شناخت
- ✅ تمام سروسز اسٹوریج اور Key Vault تک رسائی حاصل کر سکتی ہیں
- ✅ اگر آپ ایک سروس حذف کر دیں تو بھی شناخت برقرار رہتی ہے
- ✅ اجازتوں کا مرکزی انتظام

**صارف کی تفویض کردہ شناخت کے فوائد:**
- ایک شناخت کا انتظام
- تمام سروسز میں یکساں اجازتیں
- سروس حذف ہونے کے بعد بھی برقرار رہتی ہے
- پیچیدہ آرکیٹیکچرز کے لیے بہتر

**وقت**: 30–40 منٹ

---

### مشق 3: Key Vault سیکرٹ کی گردش نافذ کریں ⭐⭐⭐ (اعلیٰ درجے کا)

**مقصد**: تیسرے فریق کی API کیز کو Key Vault میں محفوظ کریں اور مینجڈ آئیڈینٹیٹی استعمال کرتے ہوئے ان تک رسائی حاصل کریں

**منظرنامہ**: آپ کی ایپ کو ایک بیرونی API استعمال کرنا ہے (OpenAI، Stripe، SendGrid) جس کے لیے API کیز درکار ہیں۔

**اقدامات**:

1. **RBAC کے ساتھ Key Vault بنائیں:**

**فائل: `infra/core/keyvault.bicep`**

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

2. **سیکرٹس Key Vault میں محفوظ کریں:**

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

3. **سیکرٹس حاصل کرنے کے لیے ایپلیکیشن کوڈ:**

**فائل: `src/config.js`**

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

4. **ایپلیکیشن میں سیکرٹس استعمال کریں:**

**فائل: `src/app.js`**

اس **متبادل ایپلیکیشن کے ٹکڑے** کے لیے درکار ہے `npm install openai`، ایک حقیقی تیسرے فریق کی کلید، قابل رسائی ماڈل، اور آپ کے فعال پروجیکٹ کا انفراسٹرکچر۔ یہ براہِ راست OpenAI کو کال کرتا ہے، Azure OpenAI ڈیپلائمنٹ کو نہیں۔ نیچے دی گئی جگہ پُر کرنے والی کلیدیں کسی درخواست کی اجازت نہیں دیتیں۔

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

5. **تعینات کریں اور ٹیسٹ کریں:**

```bash
azd up

# Test that API keys work
curl -X POST https://myapp.azurecontainerapps.io/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello AI"}'
```

**✅ کامیابی کے معیار:**
- ✅ کوڈ یا ماحولیاتی متغیرات میں کوئی API کلید نہیں
- ✅ ایپلیکیشن Key Vault سے کلیدیں حاصل کرتی ہے
- ✅ تیسرے فریق کی APIs درست طور پر کام کرتی ہیں
- ✅ کوڈ میں تبدیلی کے بغیر کلیدیں گھمائی جا سکتی ہیں

**سیکرٹ گھمائیں:**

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

**وقت**: 25–35 منٹ

---

## علم کی جانچ

### 1. توثیق کے طریقے ✓

اپنی سمجھ بوجھ جانچیں:

- [ ] **سوال 1**: توثیق کے تین بنیادی طریقے کون سے ہیں؟ 
  - **جواب**: کنکشن سٹرنگز (پرانا طریقہ)، Key Vault کے حوالہ جات (عبوری طریقہ)، مینجڈ آئیڈینٹیٹی (بہترین)

- [ ] **سوال 2**: مینجڈ آئیڈینٹیٹی کنکشن سٹرنگز سے بہتر کیوں ہے؟
  - **جواب**: کوڈ میں کوئی سیکرٹ نہیں، خودکار گردش، مکمل آڈٹ ٹریل، RBAC اجازتیں

- [ ] **سوال 3**: سسٹم کی تفویض کردہ شناخت کے بجائے صارف کی تفویض کردہ شناخت کب استعمال کریں گے؟
  - **جواب**: جب متعدد وسائل میں شناخت شیئر کرنی ہو یا شناخت کا لائف سائیکل وسائل کے لائف سائیکل سے آزاد ہو

**عملی تصدیق:**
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

### 2. RBAC اور اجازتیں ✓

اپنی سمجھ بوجھ جانچیں:

- [ ] **سوال 1**: "Storage Blob Data Contributor" کا رول ID کیا ہے؟
  - **جواب**: `ba92f5b4-2d11-453d-a403-e96b0029c9fe`

- [ ] **سوال 2**: "Key Vault Secrets User" کون سی اجازتیں دیتا ہے؟
  - **جواب**: سیکرٹس تک صرف پڑھنے کی رسائی (تخلیق، تازہ کاری یا حذف نہیں کر سکتا)

- [ ] **سوال 3**: آپ Container App کو Azure SQL تک رسائی کیسے دیتے ہیں؟
  - **جواب**: Microsoft Entra کی توثیق کنفیگر کریں، شناخت کو ڈیٹابیس صارف کے طور پر بنائیں، اور ضروری SQL اجازتیں دیں۔ "SQL DB Contributor" صرف Azure وسائل کا انتظام کرتا ہے؛ یہ کوئریز کی اجازت نہیں دیتا۔

**عملی تصدیق:**
```bash
# Find specific role
az role definition list --name "Storage Blob Data Contributor"

# Check what roles are assigned to your identity
PRINCIPAL_ID=$(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv)
az role assignment list --assignee $PRINCIPAL_ID --output table
```

---

### 3. Key Vault انضمام ✓

اپنی سمجھ بوجھ جانچیں:

- [ ] **سوال 1**: رسائی کی پالیسیوں کے بجائے Key Vault کے لیے RBAC کیسے فعال کریں گے؟
  - **جواب**: سیٹ کریں `enableRbacAuthorization: true` Bicep میں

- [ ] **سوال 2**: کون سی Azure SDK لائبریری مینجڈ آئیڈینٹیٹی کی توثیق سنبھالتی ہے؟
  - **جواب**: `@azure/identity` کے ساتھ `DefaultAzureCredential` کلاس

- [ ] **سوال 3**: Key Vault کے سیکرٹس کتنی دیر تک کیش میں رہتے ہیں؟
  - **جواب**: ایپلیکیشن پر منحصر؛ اپنی کیشنگ حکمتِ عملی نافذ کریں

**عملی تصدیق:**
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

## سیکیورٹی کے بہترین طریقے

### ✅ کریں:

1. **پروڈکشن میں ہمیشہ مینجڈ آئیڈینٹیٹی استعمال کریں**
   ```bicep
   identity: {
     type: 'SystemAssigned'
   }
   ```

2. **کم سے کم مراعات والے RBAC رولز استعمال کریں**
   - ممکن ہو تو "Reader" رولز استعمال کریں
   - جب تک ضروری نہ ہو "Owner" یا "Contributor" سے گریز کریں

3. **تیسرے فریق کی کلیدیں Key Vault میں محفوظ کریں**
   ```javascript
   const apiKey = await secretClient.getSecret('ThirdPartyApiKey');
   ```

4. **آڈٹ لاگنگ فعال کریں** (وسیلے کے جزوی ٹکڑے کو اپنے والٹ اور ورک اسپیس کی declarations کے ساتھ ضم کریں)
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

5. **ڈویلپمنٹ کے لیے مختلف شناختیں استعمال کریں/اسٹیجنگ/پروڈکشن**
   ```bash
   azd env new dev
   azd env new staging
   azd env new prod
   ```

6. **سیکرٹس باقاعدگی سے گھمائیں**
   - Key Vault کے سیکرٹس پر میعاد ختم ہونے کی تاریخیں مقرر کریں
   - Azure Functions کے ذریعے گردش خودکار بنائیں

### ❌ نہ کریں:

1. **سیکرٹس کو کبھی بھی کوڈ میں براہِ راست شامل نہ کریں**
   ```javascript
   // ❌ BAD
   const apiKey = "sk-proj-xxxxxxxxxxxxx";
   ```

2. **پروڈکشن میں کنکشن سٹرنگز استعمال نہ کریں**
   ```javascript
   // ❌ BAD
   BlobServiceClient.fromConnectionString(process.env.STORAGE_CONNECTION_STRING)
   ```

3. **ضرورت سے زیادہ اجازتیں نہ دیں**
   ```bicep
   // ❌ BAD - too much access
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '8e3af657-a8ff-443c-a75c-2fe8c4bcb635')
   
   // ✅ GOOD - least privilege
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '2a2b9908-6ea1-4ae2-8e65-a410df84e7d1')
   ```

4. **سیکرٹس کو لاگ نہ کریں**
   ```javascript
   // ❌ BAD
   console.log('API Key:', apiKey);
   
   // ✅ GOOD
   console.log('API Key retrieved successfully');
   ```

5. **مختلف ماحول میں پروڈکشن شناختیں شیئر نہ کریں**
   ```bicep
   // ❌ BAD - same identity for dev and prod
   // ✅ GOOD - separate identities per environment
   ```

---

## مسائل کا ازالہ کرنے کی رہنمائی

### مسئلہ: Azure Storage تک رسائی کے وقت "Unauthorized"

**علامات:**
```
Error: Unauthorized (403)
AuthorizationPermissionMismatch: This request is not authorized to perform this operation
```

**تشخیص:**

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

**حل:**

1. **درست RBAC رول دیں:**
```bash
STORAGE_ID=$(az storage account show --name mystorageaccount --resource-group rg-myapp --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Storage Blob Data Contributor" \
  --scope $STORAGE_ID
```

2. **رول کی تبدیلی کے لاگو ہونے کا انتظار کریں (اس میں 5–10 منٹ لگ سکتے ہیں):**
```bash
# Check role assignment status
az role assignment list --assignee $PRINCIPAL_ID --scope $STORAGE_ID
```

3. **تصدیق کریں کہ ایپلیکیشن کوڈ درست اسناد استعمال کرتا ہے:**
```javascript
// Make sure you're using DefaultAzureCredential
const credential = new DefaultAzureCredential();
```

---

### مسئلہ: Key Vault تک رسائی مسترد

**علامات:**
```
Error: Forbidden (403)
The user, group or application does not have secrets get permission
```

**تشخیص:**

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

**حل:**

1. **Key Vault پر RBAC فعال کریں:**
```bash
az keyvault update \
  --name $KV_NAME \
  --enable-rbac-authorization true
```

2. **Key Vault Secrets User رول دیں:**
```bash
KV_ID=$(az keyvault show --name $KV_NAME --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Key Vault Secrets User" \
  --scope $KV_ID
```

---

### مسئلہ: DefaultAzureCredential مقامی طور پر ناکام ہوتا ہے

**علامات:**
```
Error: DefaultAzureCredential failed to retrieve a token
CredentialUnavailableError: No credential available
```

**تشخیص:**

```bash
# Check if you're logged in
az account show

# Check Azure CLI authentication
az ad signed-in-user show
```

**حل:**

1. **Azure CLI میں سائن اِن کریں:**
```bash
az login
```

2. **Azure سبسکرپشن سیٹ کریں:**
```bash
az account set --subscription "Your Subscription Name"
```

3. **مقامی ڈویلپمنٹ کے لیے ماحولیاتی متغیرات استعمال کریں:**
```bash
export AZURE_TENANT_ID="your-tenant-id"
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
```

4. **یا مقامی طور پر کوئی مختلف سند استعمال کریں:**
```javascript
const { DefaultAzureCredential, AzureCliCredential } = require('@azure/identity');

// Use AzureCliCredential for local dev
const credential = process.env.NODE_ENV === 'production' 
  ? new DefaultAzureCredential()
  : new AzureCliCredential();
```

---

### مسئلہ: رول کی تفویض کو لاگو ہونے میں بہت زیادہ وقت لگتا ہے

**علامات:**
- رول کامیابی سے تفویض کر دیا گیا
- اب بھی 403 کی خرابیاں آ رہی ہیں
- رسائی میں وقفے وقفے سے مسئلہ (کبھی کام کرتا ہے، کبھی نہیں)

**وضاحت:**
Azure RBAC کی تبدیلیوں کو عالمی سطح پر لاگو ہونے میں 5–10 منٹ لگ سکتے ہیں۔

**حل:**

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

## لاگت کے پہلو

### مینجڈ آئیڈینٹیٹی کے اخراجات

| وسیلہ | لاگت |
|----------|------|
| **مینجڈ آئیڈینٹیٹی** | 🆓 **مفت** - کوئی چارج نہیں |
| **RBAC رول کی تفویض** | 🆓 **مفت** - کوئی چارج نہیں |
| **Microsoft Entra ID ٹوکن کی درخواستیں** | 🆓 **مفت** - شامل ہے |
| **Key Vault آپریشنز** | $ہر 10,000 آپریشنز پر 0.03 |
| **Key Vault سیکرٹ اسٹوریج** | موجودہ قیمتیں دیکھیں؛ فی سیکرٹ ماہانہ اسٹوریج فیس فرض نہ کریں |

**مینجڈ آئیڈینٹیٹی سے پیسے بچتے ہیں کیونکہ یہ:**
- ✅ سروس سے سروس توثیق کے لیے Key Vault آپریشنز ختم کرتی ہے
- ✅ سیکیورٹی کے واقعات کم کرتی ہے (اسناد افشا نہیں ہوتیں)
- ✅ عملیاتی بوجھ کم کرتی ہے (دستی گردش نہیں کرنی پڑتی)

ایپلیکیشن کی درخواستوں کی تعداد، Key Vault آپریشنز کی تعداد کے برابر نہیں ہوتی: کیشنگ اور گردش کے طریقے سیکرٹ پڑھنے کی لاگت طے کرتے ہیں۔ شناخت کمپیوٹنگ/اور اسٹوریج کے چارجز ختم نہیں کرتی۔ اپنی ریجن کے لیے [Key Vault کی قیمتیں](https://azure.microsoft.com/pricing/details/key-vault/) اور Azure Pricing Calculator دیکھیں؛ صرف درخواستوں کی تعداد سے ماہانہ بچت کا اندازہ نہ لگائیں۔

---

## مزید جانیں

### سرکاری دستاویزات
- [Azure Managed Identity](https://learn.microsoft.com/entra/identity/managed-identities-azure-resources/overview)
- [Azure RBAC](https://learn.microsoft.com/azure/role-based-access-control/overview)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/overview)
- [DefaultAzureCredential](https://learn.microsoft.com/dotnet/api/azure.identity.defaultazurecredential)

### SDK دستاویزات
- [@azure/identity (Node.js)](https://www.npmjs.com/package/@azure/identity)
- [Azure.Identity (C#)](https://www.nuget.org/packages/Azure.Identity/)
- [azure-identity (Python)](https://pypi.org/project/azure-identity/)

### اس کورس میں اگلے اقدامات
- ← پچھلا: [کنفیگریشن کا انتظام](configuration.md)
- → اگلا: [کوڈ کے ذریعے انفراسٹرکچر](../chapter-04-infrastructure/README.md)
- 🏠 [کورس کا ہوم پیج](../../README.md)

### متعلقہ مثالیں
- [Microsoft Foundry Models چیٹ کی مثال](../../../../examples/azure-openai-chat) - Microsoft Foundry Models کے لیے مینجڈ آئیڈینٹیٹی استعمال کرتی ہے
- [مائیکروسروسز کی مثال](../../../../examples/microservices) - متعدد سروسز کے توثیق کے طریقے

---

## خلاصہ

**آپ نے سیکھا:**
- ✅ توثیق کے تین طریقے (کنکشن سٹرنگز، Key Vault، مینجڈ آئیڈینٹیٹی)
- ✅ AZD میں مینجڈ آئیڈینٹیٹی فعال اور کنفیگر کرنے کا طریقہ
- ✅ Azure سروسز کے لیے RBAC رول کی تفویض
- ✅ تیسرے فریق کے سیکرٹس کے لیے Key Vault انضمام
- ✅ صارف کی تفویض کردہ اور سسٹم کی تفویض کردہ شناختیں
- ✅ سیکیورٹی کے بہترین طریقے اور مسائل کا ازالہ

**اہم نکات:**
1. **پروڈکشن میں ہمیشہ مینجڈ آئیڈینٹیٹی استعمال کریں** - صفر سیکرٹس، خودکار گردش
2. **کم سے کم مراعات والے RBAC رولز استعمال کریں** - صرف ضروری اجازتیں دیں
3. **تیسرے فریق کی کلیدیں Key Vault میں محفوظ کریں** - سیکرٹس کا مرکزی انتظام
4. **ہر ماحول کے لیے الگ شناختیں رکھیں** - ڈویلپمنٹ، اسٹیجنگ، پروڈکشن کی علیحدگی
5. **آڈٹ لاگنگ فعال کریں** - سراغ رکھیں کہ کس نے کس چیز تک رسائی حاصل کی

**اگلے اقدامات:**
1. اوپر دی گئی عملی مشقیں مکمل کریں
2. کسی موجودہ ایپ کو کنکشن سٹرنگز سے مینجڈ آئیڈینٹیٹی پر منتقل کریں
3. ابتدائی تعیناتی کے مراحل دوبارہ دیکھیں: [پہلا پروجیکٹ](../chapter-01-foundation/first-project.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->