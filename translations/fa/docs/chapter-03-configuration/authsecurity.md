# الگوهای احراز هویت و هویت مدیریت‌شده

⏱️ **زمان تقریبی**: ۴۵ تا ۶۰ دقیقه مطالعه؛ برای ادغام تمرین‌ها زمان بیشتری در نظر بگیرید | 💰 **تأثیر بر هزینه**: هویت/RBAC رایگان هستند؛ منابع محاسباتی، فضای ذخیره‌سازی و Key Vault مستقرشده هزینه دارند | ⭐ **پیچیدگی**: متوسط

> بازبینی‌شده بر اساس `azd 1.37.2` (نوامبر ۲۰۲۶). این درس شامل **قطعه‌کدهای نمونه برای ادغام است، نه یک `secure-app` قالب**. فایل‌های ارجاع‌شده را ایجاد کنید، زیرساخت متناظر را فراهم کنید و پیش از استقرار جای‌نگهدارها را جایگزین کنید. هنگام بازبینی هیچ منبعی در Azure فراهم نشد.

**📚 مسیر یادگیری:**
- ← قبلی: [مدیریت پیکربندی](configuration.md) - مدیریت متغیرهای محیطی و اسرار
- 🎯 **اینجا هستید**: احراز هویت و امنیت (هویت مدیریت‌شده، Key Vault، الگوهای امن)
- → بعدی: [زیرساخت به‌عنوان کد](../chapter-04-infrastructure/README.md) - فراهم‌سازی و استقرار منابع
- 🏠 [صفحهٔ اصلی دوره](../../README.md)

---

## آنچه خواهید آموخت

با تکمیل این درس، شما می‌توانید:
- الگوهای احراز هویت Azure را درک کنید (کلیدها، رشته‌های اتصال، هویت مدیریت‌شده)
- پیاده‌سازی کنید **هویت مدیریت‌شده** برای احراز هویت بدون گذرواژه
- اسرار را با **Azure Key Vault** یکپارچه‌سازی کنید
- پیکربندی کنید **کنترل دسترسی مبتنی بر نقش (RBAC)** برای استقرارهای AZD
- به‌کارگیری بهترین شیوه‌های امنیتی در Container Apps و سرویس‌های Azure
- مهاجرت از احراز هویت مبتنی بر کلید به احراز هویت مبتنی بر هویت

## چرا هویت مدیریت‌شده اهمیت دارد

### مشکل: احراز هویت سنتی

**پیش از هویت مدیریت‌شده:**
```javascript
// ❌ SECURITY RISK: Hardcoded secrets in code
const connectionString = "Server=mydb.database.windows.net;User=admin;Password=P@ssw0rd123";
const storageKey = "xK7mN9pQ2wR5tY8uI0oP3aS6dF1gH4jK...";
const cosmosKey = "C2x7B9n4M1p8Q5w3E6r0T2y5U8i1O4p7...";
```

**مشکلات:**
- 🔴 **افشای اسرار** در کد، فایل‌های پیکربندی و متغیرهای محیطی
- 🔴 **چرخش اعتبارنامه‌ها** نیازمند تغییر کد و استقرار مجدد است
- 🔴 **دردسرهای حسابرسی** - چه کسی، چه چیزی را و چه زمانی دسترسی داشته است؟
- 🔴 **پراکندگی** - اسرار در چندین سامانه پراکنده‌اند
- 🔴 **خطرهای انطباق** - در ممیزی‌های امنیتی مردود می‌شود

### راه‌حل: هویت مدیریت‌شده

**پس از هویت مدیریت‌شده:**
```javascript
// ✅ SECURE: No secrets in code
const credential = new DefaultAzureCredential();
const client = new BlobServiceClient(
  "https://mystorageaccount.blob.core.windows.net",
  credential  // Azure automatically handles authentication
);
```

**مزایا:**
- ✅ **بدون هیچ سری** در کد یا پیکربندی
- ✅ **چرخش خودکار** - Azure آن را مدیریت می‌کند
- ✅ **ردپای کامل حسابرسی** در گزارش‌های Microsoft Entra ID
- ✅ **امنیت متمرکز** - مدیریت از طریق Azure Portal
- ✅ **آمادهٔ انطباق** - برآورده‌کردن استانداردهای امنیتی

**تشبیه**: احراز هویت سنتی مانند حمل چند کلید فیزیکی برای درهای مختلف است. هویت مدیریت‌شده مانند داشتن یک نشان امنیتی است که بر اساس هویت شما به‌طور خودکار دسترسی می‌دهد—بدون کلیدی که گم شود، کپی شود یا نیاز به چرخش داشته باشد.

---

## نمای کلی معماری

### جریان احراز هویت با هویت مدیریت‌شده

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

### انواع هویت‌های مدیریت‌شده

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

| ویژگی | اختصاص‌یافته به سیستم | اختصاص‌یافته به کاربر |
|---------|----------------|---------------|
| **چرخهٔ عمر** | وابسته به منبع | مستقل |
| **ایجاد** | خودکار همراه با منبع | ایجاد دستی |
| **حذف** | همراه با منبع حذف می‌شود | پس از حذف منبع باقی می‌ماند |
| **اشتراک‌گذاری** | فقط یک منبع | چندین منبع |
| **مورد استفاده** | سناریوهای ساده | سناریوهای پیچیدهٔ چندمنبعی |
| **انتخاب قالب** | در زیرساخت تعریف می‌شود | در زیرساخت تعریف می‌شود |

---

## پیش‌نیازها

### ابزارهای موردنیاز

این موارد باید از درس‌های قبلی نصب شده باشند:

```bash
# Verify Azure Developer CLI
azd version
# ✅ Expected: azd version 1.0.0 or higher

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher
```

### الزامات Azure

- اشتراک فعال Azure
- مجوزهای لازم برای:
  - ایجاد هویت‌های مدیریت‌شده
  - تخصیص نقش‌های RBAC
  - ایجاد منابع Key Vault
  - استقرار Container Apps

### پیش‌نیازهای دانشی

باید این موارد را تکمیل کرده باشید:
- [راهنمای نصب](../chapter-01-foundation/installation.md) - راه‌اندازی AZD
- [مبانی AZD](../chapter-01-foundation/azd-basics.md) - مفاهیم اصلی
- [مدیریت پیکربندی](configuration.md) - متغیرهای محیطی

---

## درس ۱: آشنایی با الگوهای احراز هویت

### الگوی ۱: رشته‌های اتصال (قدیمی - اجتناب کنید)

**نحوهٔ کار:**
```bash
# Connection string contains credentials
STORAGE_CONNECTION_STRING="DefaultEndpointsProtocol=https;AccountName=myaccount;AccountKey=xK7mN9pQ2wR5..."
COSMOS_CONNECTION_STRING="AccountEndpoint=https://myaccount.documents.azure.com:443/;AccountKey=C2x7..."
SQL_CONNECTION_STRING="Server=myserver.database.windows.net;User=admin;Password=P@ssw0rd..."
```

**مشکلات:**
- ❌ اسرار در متغیرهای محیطی قابل مشاهده‌اند
- ❌ در سامانه‌های استقرار ثبت می‌شوند
- ❌ چرخش دشوار است
- ❌ ردپایی از دسترسی‌ها برای حسابرسی وجود ندارد

**زمان استفاده:** وقتی سرویس مقصد به احراز هویت مبتنی بر کلید نیاز دارد. هرجا پشتیبانی می‌شود، هویت را ترجیح دهید؛ در غیر این صورت، کلیدها را به‌صورت امن ذخیره و چرخش دهید، از جمله در محیط تولید.

---

### الگوی ۲: ارجاع به Key Vault (بهتر)

**نحوهٔ کار:**
**قطعه‌کدهای ناقص Bicep:** فیلدهای لازم خزانه، هویت Container App و `configuration.secrets` ورودی آن ارائه نشده‌اند. `secretRef` یک راز در Container App را نام‌گذاری می‌کند؛ این **به‌خودی‌خود** نشانی اینترنتی Key Vault نیست. برای استفاده از Key Vault، آن راز نام‌گذاری‌شده را با `keyVaultUrl` و یک `identity`.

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

**مزایا:**
- ✅ اسرار به‌صورت امن در Key Vault ذخیره می‌شوند
- ✅ مدیریت متمرکز اسرار
- ✅ چرخش بدون تغییر کد

**محدودیت‌ها:**
- ⚠️ همچنان از کلیدها و/گذرواژه‌ها استفاده می‌شود
- ⚠️ باید دسترسی به Key Vault را مدیریت کنید

**زمان استفاده:** گامی برای گذار از رشته‌های اتصال به هویت مدیریت‌شده.

---

### الگوی ۳: هویت مدیریت‌شده (بهترین رویه)

**نحوهٔ کار:**
**Bicep ناقص:** بلوک هویت را در یک Container App کامل ادغام کنید و `storageAccount` و تعریف نقش را فراهم کنید. تخصیص نقش همچنین به یک مقدار قطعی نیاز دارد `name`.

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

**کد برنامه:**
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

**مزایا:**
- ✅ بدون اسرار در کد/یا پیکربندی
- ✅ چرخش خودکار اعتبارنامه‌ها
- ✅ ردپای کامل حسابرسی
- ✅ مجوزهای مبتنی بر RBAC
- ✅ آمادهٔ انطباق

**زمان استفاده:** برای برنامه‌های میزبانی‌شده در Azure که به سرویس‌های پشتیبانی‌کننده از احراز هویت Microsoft Entra دسترسی دارند، این گزینه را ترجیح دهید.

---

### الگوی ۴: سرویس پرینسیپل‌ها (یکپارچه‌سازی پیوسته/و تحویل پیوسته و خودکارسازی)

هویت مدیریت‌شده بهترین گزینه است *برای منابعی که درون Azure اجرا می‌شوند*. اما دربارهٔ چیزهایی که اجرا می‌شوند **در بیرون از** Azure—مانند خط لولهٔ یکپارچه‌سازی پیوسته یا/تحویل پیوسته روی یک عامل ساخت، یا اسکریپتی روی لپ‌تاپ شما که نمی‌تواند از ورود تعاملی‌تان استفاده کند، چه؟ در این موارد از **سرویس پرینسیپل** استفاده می‌شود: هویتی غیرانسانی با اعتبارنامه‌های خودش که یک فرایند خودکار می‌تواند با آن وارد شود.

**نحوهٔ کار:**

یک سرویس پرینسیپل با دامنهٔ یک گروه منبع ایجاد کنید (حداقل سطح دسترسی):

```bash
az ad sp create-for-rbac \
  --name "myapp-cicd" \
  --role contributor \
  --scopes "/subscriptions/<sub-id>/resourceGroups/<rg-name>"
```

این دستور شناسهٔ کلاینت، رمز محرمانهٔ کلاینت و شناسهٔ مستأجر را نمایش می‌دهد. azd می‌تواند با آن‌ها بدون تعامل وارد شود:

```bash
azd auth login \
  --client-id "<appId>" \
  --client-secret "<password>" \
  --tenant-id "<tenant>"
```

**اعتبارنامه‌های فدرال را ترجیح دهید (OIDC) به‌جای اسرار.** به‌جای رمز محرمانهٔ کلاینت با عمر طولانی، یک اعتبارنامهٔ فدرال پیکربندی کنید تا خط لوله یک توکن کوتاه‌عمر مبادله کند—بدون رازی که افشا یا چرخانده شود:

```bash
azd auth login \
  --client-id "<appId>" \
  --federated-credential-provider "github" \
  --tenant-id "<tenant>"
```

> `azd pipeline config` این کار را خودکار برایتان انجام می‌دهد. به راهنماهای یکپارچه‌سازی پیوسته و/تحویل پیوسته در [فصل ۸](../chapter-08-production/production-ai-practices.md).

**مزایا:**
- ✅ بیرون از Azure هم کار می‌کند (عامل‌های ساخت، محیط داخلی سازمان و ابرهای دیگر)
- ✅ می‌توان آن را با یک نقش به یک گروه منبع محدود کرد
- ✅ گونهٔ فدرال (OIDC) از هیچ راز ذخیره‌شده‌ای استفاده نمی‌کند

**ملاحظات:**
- ⚠️ گونهٔ مبتنی بر راز نیازمند ذخیره‌سازی و چرخش دقیق است
- ⚠️ راز افشاشده هر کاری را که SP قادر به انجامش باشد ممکن می‌کند—دامنه‌ها را محدود نگه دارید

**زمان استفاده:** خطوط لولهٔ یکپارچه‌سازی پیوسته و/تحویل پیوسته و خودکارسازی‌ای که نمی‌توانند از هویت مدیریت‌شده استفاده کنند. همیشه گونهٔ **فدرال/OIDC** را به رمز محرمانهٔ کلاینت ترجیح دهید و هرگاه بارکاری درون Azure اجرا می‌شود، هویت مدیریت‌شده را ترجیح دهید.

**ذخیره‌سازی امن اعتبارنامه‌ها:**
- هرگز اسرار را ثبت نکنید—از مخزن اسرار خط لوله‌تان استفاده کنید (اسرار GitHub Actions، گروه‌های متغیر Azure DevOps / Key Vault).
- SP را به کوچک‌ترین نقش و گروه منبع موردنیازش محدود کنید.
- برای راز تاریخ انقضا تعیین کنید و آن را بچرخانید، یا با OIDC راز را به‌کلی حذف کنید.

---

## درس ۲: پیاده‌سازی هویت مدیریت‌شده با AZD

### پیاده‌سازی گام‌به‌گام

قطعه‌کدهای زیر نحوهٔ ادغام هویت مدیریت‌شده را در یک پروژهٔ Container App نشان می‌دهند. این موارد **یک قالب آماده برای کپی و اجرا نیستند**: ماژول Storage، محیط مدیریت‌شدهٔ کامل/زیرساخت رجیستری، Dockerfile و فایل پارامترها همگی در اینجا ارائه نشده‌اند. از یک قالب Container Apps که کار می‌کند شروع کنید و این الگوها را با حفظ پیکربندی رجیستری و برچسب‌های سرویس آن ادغام کنید.

### ساختار پروژه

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

### ۱. پیکربندی AZD (azure.yaml)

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

### ۲. زیرساخت: فعال‌سازی هویت مدیریت‌شده

**فایل: `infra/main.bicep`**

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

### ۳. Container App با هویت اختصاص‌یافته به سیستم

**فایل: `infra/app/container-app.bicep`**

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

### ۴. ماژول تخصیص نقش RBAC

**فایل: `infra/core/role-assignment.bicep`**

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

### ۵. کد برنامه با هویت مدیریت‌شده

**فایل: `src/app.js`**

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

**فایل: `src/package.json`**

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

### ۶. استقرار و آزمایش

این فرمان‌ها را فقط اجرا کنید **پس از** تکمیل زیرساخت، Dockerfile و موارد متناظرِ ارائه‌نشده `main.parameters.json` در پروژهٔ خودتان. با azd احراز هویت کنید `azd auth login`؛ جداگانه با `az login` برای بررسی‌های بعدی Azure CLI وارد شوید. نقاط پایانی نشان‌داده‌شده صرفاً نمونه هستند و پیش از استفادهٔ عمومی به کنترل‌های دسترسی مناسب نیاز دارند.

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

**✅ خروجی مورد انتظار:**
```json
{
  "status": "healthy",
  "authentication": "managed-identity"
}
```

**آزمایش بارگذاری بلاب:**
```bash
curl -X POST $APP_URL/upload
```

**✅ خروجی مورد انتظار:**
```json
{
  "success": true,
  "blobName": "file-1700404800000.txt",
  "message": "File uploaded using managed identity!"
}
```

**آزمایش فهرست‌کردن کانتینرها:**
```bash
curl $APP_URL/containers
```

**✅ خروجی مورد انتظار:**
```json
{
  "containers": ["uploads"],
  "count": 1,
  "message": "Containers listed using managed identity!"
}
```

---

## نقش‌های متداول RBAC در Azure

### شناسه‌های نقش داخلی برای هویت مدیریت‌شده

| سرویس | نام نقش | شناسهٔ نقش | مجوزها |
|---------|-----------|---------|-------------|
| **Storage** | خوانندهٔ دادهٔ بلاب Storage | `2a2b9908-6ea1-4ae2-8e65-a410df84e7d1` | خواندن بلاب‌ها و کانتینرها |
| **Storage** | مشارکت‌کنندهٔ دادهٔ بلاب Storage | `ba92f5b4-2d11-453d-a403-e96b0029c9fe` | خواندن، نوشتن و حذف بلاب‌ها |
| **Storage** | مشارکت‌کنندهٔ دادهٔ صف Storage | `974c5e8b-45b9-4653-ba55-5f855dd0fb88` | خواندن، نوشتن و حذف صف‌ها و/پیام‌ها |
| **Key Vault** | کاربر اسرار Key Vault | `4633458b-17de-408a-b874-0445c86b69e6` | خواندن اسرار |
| **Key Vault** | مسئول اسرار Key Vault | `b86a8fe4-44ce-4948-aee5-eccb2c155cd7` | خواندن، نوشتن و حذف اسرار |
| **Cosmos DB** | خوانندهٔ دادهٔ داخلی Cosmos DB | `00000000-0000-0000-0000-000000000001` | خواندن داده‌های Cosmos DB |
| **Cosmos DB** | مشارکت‌کنندهٔ دادهٔ داخلی Cosmos DB | `00000000-0000-0000-0000-000000000002` | خواندن و نوشتن داده‌های Cosmos DB |
| **پایگاه دادهٔ SQL** | مشارکت‌کنندهٔ SQL DB | `9b7fa17d-e63e-47b0-bb0a-15c516ac86ec` | مدیریت منابع پایگاه داده؛ دسترسی به داده‌های SQL را اعطا نمی‌کند |
| **Service Bus** | مالک دادهٔ Azure Service Bus | `090c5cfd-751d-490a-894a-3ce6f1109419` | ارسال، دریافت و مدیریت پیام‌ها |

### نحوهٔ یافتن شناسه‌های نقش

دو شناسهٔ بالایی Cosmos DB for NoSQL، **تعریف‌های نقش بومی صفحهٔ دادهٔ Cosmos**, هستند، نه شناسه‌های نقش اشتراک Azure RBAC. آن‌ها را با `az cosmosdb sql role assignment create` (یا `Microsoft.DocumentDB/databaseAccounts/sqlRoleAssignments`)تخصیص دهید، نه با `az role assignment create`. دسترسی به داده‌های SQL به کاربر پایگاه دادهٔ Entra و مجوزهای SQL نیاز دارد.

```bash
# List all built-in roles
az role definition list --query "[].{Name:roleName, ID:name}" --output table

# Search for specific role
az role definition list --query "[?contains(roleName, 'Storage Blob')].{Name:roleName, ID:name}" --output table

# Get role details
az role definition list --name "Storage Blob Data Contributor"
```

---

## تمرین‌های عملی

**پیش‌نیازهای ادغام برای هر سه تمرین:** یک قالب Container App فعال در پروژهٔ خودتان، منابع Bicep متناظر، Azure CLI،/ورود به azd و مجوز تخصیص نقش‌های لازم. این‌ها راهنمای انطباق هستند، نه قالب‌های مستقل و آمادهٔ اجرای محلی؛ نام منابع نمونه را با نام منابع مستقرشدهٔ خود جایگزین کنید.

### تمرین ۱: فعال‌سازی هویت مدیریت‌شده برای برنامهٔ موجود ⭐⭐ (متوسط)

**هدف**: افزودن هویت مدیریت‌شده به استقرار Container App موجود

**سناریو**: یک Container App دارید که از رشته‌های اتصال استفاده می‌کند. آن را به هویت مدیریت‌شده تبدیل کنید.

**نقطهٔ شروع**: Container App با این پیکربندی:

```bicep
// ❌ Current: Using connection string
env: [
  {
    name: 'STORAGE_CONNECTION_STRING'
    secretRef: 'storage-connection'
  }
]
```

**مراحل**:

1. **فعال‌سازی هویت مدیریت‌شده در Bicep:**

```bicep
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'myapp'
  identity: {
    type: 'SystemAssigned'  // Add this
  }
  // ... rest of configuration
}
```

2. **اعطای دسترسی به Storage:**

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

3. **به‌روزرسانی کد برنامه:**

**پیش از (رشتهٔ اتصال):**
```javascript
const { BlobServiceClient } = require('@azure/storage-blob');

const blobServiceClient = BlobServiceClient.fromConnectionString(
  process.env.STORAGE_CONNECTION_STRING
);
```

**پس از (هویت مدیریت‌شده):**
```javascript
const { DefaultAzureCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');

const credential = new DefaultAzureCredential();
const blobServiceClient = new BlobServiceClient(
  `https://${process.env.STORAGE_ACCOUNT_NAME}.blob.core.windows.net`,
  credential
);
```

4. **به‌روزرسانی متغیرهای محیطی:**

```bicep
env: [
  {
    name: 'STORAGE_ACCOUNT_NAME'
    value: storageAccountName  // Just the name, no secrets!
  }
  // Remove STORAGE_CONNECTION_STRING
]
```

5. **استقرار و آزمایش:**

```bash
# Redeploy
azd up

# Test that it still works
APP_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail -X POST "$APP_URL/upload"
```

**✅ معیارهای موفقیت:**
- ✅ برنامه بدون خطا مستقر می‌شود
- ✅ عملیات Storage کار می‌کنند (بارگذاری، فهرست‌کردن، بارگیری)
- ✅ هیچ رشتهٔ اتصالی در متغیرهای محیطی وجود ندارد
- ✅ هویت در Azure Portal و در بخش «Identity» قابل مشاهده است

**راستی‌آزمایی:**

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

**زمان**: ۲۰ تا ۳۰ دقیقه

---

### تمرین ۲: دسترسی به چند سرویس با هویت اختصاص‌یافته به کاربر ⭐⭐⭐ (پیشرفته)

**هدف**: ایجاد هویت اختصاص‌یافته به کاربر که میان چند Container App مشترک باشد

**سناریو**: سه ریزخدمت دارید که همگی به همان حساب Storage و Key Vault نیاز دارند.

**مراحل**:

1. **ایجاد هویت اختصاص‌یافته به کاربر:**

**فایل: `infra/core/identity.bicep`**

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

2. **تخصیص نقش‌ها به هویت اختصاص‌یافته به کاربر:**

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

3. **یک هویت به چند Container App اختصاص دهید:**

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

4. **کد برنامه (همهٔ سرویس‌ها از الگوی یکسانی استفاده می‌کنند):**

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

زمان اجرای هر Container App را تنظیم کنید `AZURE_CLIENT_ID` به `userIdentity.outputs.clientId` و `STORAGE_ACCOUNT_NAME` را در Bicep روی نام ذخیره‌سازی خود تنظیم کنید. صرفاً اختصاص دادن هویت یا اجرای `azd env set` این مقادیر زمان اجرا را پیکربندی نمی‌کند.

5. **استقرار و تأیید:**

```bash
azd up

# Test all services can access storage
# Replace with the actual ingress URLs reported for your three services
curl --fail -X POST "$API_GATEWAY_URL/upload"
curl --fail -X POST "$PRODUCT_SERVICE_URL/upload"
curl --fail -X POST "$ORDER_SERVICE_URL/upload"
```

**✅ معیارهای موفقیت:**
- ✅ یک هویت مشترک بین ۳ سرویس
- ✅ همهٔ سرویس‌ها می‌توانند به Storage و Key Vault دسترسی داشته باشند
- ✅ اگر یکی از سرویس‌ها را حذف کنید، هویت باقی می‌ماند
- ✅ مدیریت متمرکز مجوزها

**مزایای هویت اختصاص‌یافته به کاربر:**
- مدیریت یک هویت
- مجوزهای یکسان در همهٔ سرویس‌ها
- با حذف سرویس باقی می‌ماند
- مناسب‌تر برای معماری‌های پیچیده

**زمان**: ۳۰ تا ۴۰ دقیقه

---

### تمرین ۳: پیاده‌سازی چرخش رازهای Key Vault ⭐⭐⭐ (پیشرفته)

**هدف**: کلیدهای API شخص ثالث را در Key Vault ذخیره و با استفاده از هویت مدیریت‌شده به آن‌ها دسترسی پیدا کنید

**سناریو**: برنامهٔ شما باید با یک API خارجی تماس بگیرد (OpenAI، Stripe، SendGrid) که به کلیدهای API نیاز دارد.

**مراحل**:

1. **ایجاد Key Vault با RBAC:**

**فایل: `infra/core/keyvault.bicep`**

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

2. **ذخیرهٔ رازها در Key Vault:**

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

3. **کد برنامه برای بازیابی رازها:**

**فایل: `src/config.js`**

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

4. **استفاده از رازها در برنامه:**

**فایل: `src/app.js`**

این **بخش جایگزین کد برنامه** نیازمند `npm install openai`یک کلید واقعی شخص ثالث، مدلی در دسترس و زیرساخت پروژهٔ فعال شماست. این کد مستقیماً با OpenAI تماس می‌گیرد، نه با یک استقرار Azure OpenAI. کلیدهای جایگزین زیر مجوز ارسال درخواست نمی‌دهند.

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

5. **استقرار و آزمایش:**

```bash
azd up

# Test that API keys work
curl -X POST https://myapp.azurecontainerapps.io/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello AI"}'
```

**✅ معیارهای موفقیت:**
- ✅ هیچ کلید API در کد یا متغیرهای محیطی وجود ندارد
- ✅ برنامه کلیدها را از Key Vault بازیابی می‌کند
- ✅ APIهای شخص ثالث به‌درستی کار می‌کنند
- ✅ می‌توان کلیدها را بدون تغییر کد چرخاند

**چرخاندن یک راز:**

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

**زمان**: ۲۵ تا ۳۵ دقیقه

---

## مرور دانش

### ۱. الگوهای احراز هویت ✓

درک خود را بسنجید:

- [ ] **پرسش ۱**: سه الگوی اصلی احراز هویت کدام‌اند؟ 
  - **پاسخ**: رشته‌های اتصال (قدیمی)، ارجاع‌های Key Vault (گذار)، هویت مدیریت‌شده (بهترین)

- [ ] **پرسش ۲**: چرا هویت مدیریت‌شده از رشته‌های اتصال بهتر است؟
  - **پاسخ**: بدون راز در کد، چرخش خودکار، گزارش حسابرسی کامل و مجوزهای RBAC

- [ ] **پرسش ۳**: چه زمانی به‌جای هویت اختصاص‌یافته به سیستم از هویت اختصاص‌یافته به کاربر استفاده می‌کنید؟
  - **پاسخ**: هنگام اشتراک‌گذاری هویت بین چند منبع یا زمانی که چرخهٔ عمر هویت مستقل از چرخهٔ عمر منبع است

**راستی‌آزمایی عملی:**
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

### ۲. RBAC و مجوزها ✓

درک خود را بسنجید:

- [ ] **پرسش ۱**: شناسهٔ نقش «Storage Blob Data Contributor» چیست؟
  - **پاسخ**: `ba92f5b4-2d11-453d-a403-e96b0029c9fe`

- [ ] **پرسش ۲**: نقش «Key Vault Secrets User» چه مجوزهایی می‌دهد؟
  - **پاسخ**: دسترسی فقط‌خواندنی به رازها (نمی‌تواند ایجاد، به‌روزرسانی یا حذف کند)

- [ ] **پرسش ۳**: چگونه به یک Container App اجازهٔ دسترسی به Azure SQL می‌دهید؟
  - **پاسخ**: احراز هویت Microsoft Entra را پیکربندی کنید، هویت را به‌عنوان کاربر پایگاه داده ایجاد کنید و مجوزهای لازم SQL را اعطا کنید. «SQL DB Contributor» فقط منابع Azure را مدیریت می‌کند و مجوز اجرای پرس‌وجوها را نمی‌دهد.

**راستی‌آزمایی عملی:**
```bash
# Find specific role
az role definition list --name "Storage Blob Data Contributor"

# Check what roles are assigned to your identity
PRINCIPAL_ID=$(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv)
az role assignment list --assignee $PRINCIPAL_ID --output table
```

---

### ۳. یکپارچه‌سازی Key Vault ✓

درک خود را بسنجید:

- [ ] **پرسش ۱**: چگونه به‌جای سیاست‌های دسترسی، RBAC را برای Key Vault فعال می‌کنید؟
  - **پاسخ**: تنظیم کنید `enableRbacAuthorization: true` در Bicep

- [ ] **پرسش ۲**: کدام کتابخانهٔ Azure SDK احراز هویت با هویت مدیریت‌شده را انجام می‌دهد؟
  - **پاسخ**: `@azure/identity` با `DefaultAzureCredential` کلاس

- [ ] **پرسش ۳**: رازهای Key Vault چه مدت در حافظهٔ پنهان باقی می‌مانند؟
  - **پاسخ**: بسته به برنامه؛ راهبرد ذخیره‌سازی در حافظهٔ پنهان خود را پیاده‌سازی کنید

**راستی‌آزمایی عملی:**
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

## بهترین شیوه‌های امنیتی

### ✅ باید انجام دهید:

1. **در محیط عملیاتی همیشه از هویت مدیریت‌شده استفاده کنید**
   ```bicep
   identity: {
     type: 'SystemAssigned'
   }
   ```

2. **از نقش‌های RBAC با کمترین سطح دسترسی لازم استفاده کنید**
   - در صورت امکان از نقش‌های «Reader» استفاده کنید
   - مگر در صورت ضرورت، از «Owner» یا «Contributor» استفاده نکنید

3. **کلیدهای شخص ثالث را در Key Vault ذخیره کنید**
   ```javascript
   const apiKey = await secretClient.getSecret('ThirdPartyApiKey');
   ```

4. **ثبت گزارش حسابرسی را فعال کنید** (بخش ناقص منبع؛ آن را با تعریف‌های vault و workspace خود ادغام کنید)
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

5. **برای توسعه از هویت‌های جداگانه استفاده کنید/مرحلهٔ آزمایشی/محیط عملیاتی**
   ```bash
   azd env new dev
   azd env new staging
   azd env new prod
   ```

6. **رازها را مرتباً بچرخانید**
   - برای رازهای Key Vault تاریخ انقضا تعیین کنید
   - چرخش را با Azure Functions خودکار کنید

### ❌ نباید انجام دهید:

1. **هرگز رازها را مستقیماً در کد قرار ندهید**
   ```javascript
   // ❌ BAD
   const apiKey = "sk-proj-xxxxxxxxxxxxx";
   ```

2. **در محیط عملیاتی از رشته‌های اتصال استفاده نکنید**
   ```javascript
   // ❌ BAD
   BlobServiceClient.fromConnectionString(process.env.STORAGE_CONNECTION_STRING)
   ```

3. **مجوزهای بیش از حد اعطا نکنید**
   ```bicep
   // ❌ BAD - too much access
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '8e3af657-a8ff-443c-a75c-2fe8c4bcb635')
   
   // ✅ GOOD - least privilege
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '2a2b9908-6ea1-4ae2-8e65-a410df84e7d1')
   ```

4. **رازها را در گزارش‌ها ثبت نکنید**
   ```javascript
   // ❌ BAD
   console.log('API Key:', apiKey);
   
   // ✅ GOOD
   console.log('API Key retrieved successfully');
   ```

5. **هویت‌های محیط عملیاتی را بین محیط‌ها به اشتراک نگذارید**
   ```bicep
   // ❌ BAD - same identity for dev and prod
   // ✅ GOOD - separate identities per environment
   ```

---

## راهنمای عیب‌یابی

### مشکل: هنگام دسترسی به Azure Storage خطای «Unauthorized» دریافت می‌شود

**نشانه‌ها:**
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

**راه‌حل‌ها:**

1. **نقش RBAC صحیح را اعطا کنید:**
```bash
STORAGE_ID=$(az storage account show --name mystorageaccount --resource-group rg-myapp --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Storage Blob Data Contributor" \
  --scope $STORAGE_ID
```

2. **منتظر انتشار تغییرات بمانید (ممکن است ۵ تا ۱۰ دقیقه طول بکشد):**
```bash
# Check role assignment status
az role assignment list --assignee $PRINCIPAL_ID --scope $STORAGE_ID
```

3. **بررسی کنید که کد برنامه از اعتبارنامهٔ درست استفاده می‌کند:**
```javascript
// Make sure you're using DefaultAzureCredential
const credential = new DefaultAzureCredential();
```

---

### مشکل: دسترسی به Key Vault رد شد

**نشانه‌ها:**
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

**راه‌حل‌ها:**

1. **RBAC را در Key Vault فعال کنید:**
```bash
az keyvault update \
  --name $KV_NAME \
  --enable-rbac-authorization true
```

2. **نقش Key Vault Secrets User را اعطا کنید:**
```bash
KV_ID=$(az keyvault show --name $KV_NAME --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Key Vault Secrets User" \
  --scope $KV_ID
```

---

### مشکل: DefaultAzureCredential به‌صورت محلی کار نمی‌کند

**نشانه‌ها:**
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

**راه‌حل‌ها:**

1. **با Azure CLI وارد شوید:**
```bash
az login
```

2. **اشتراک Azure را تنظیم کنید:**
```bash
az account set --subscription "Your Subscription Name"
```

3. **برای توسعهٔ محلی از متغیرهای محیطی استفاده کنید:**
```bash
export AZURE_TENANT_ID="your-tenant-id"
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
```

4. **یا در محیط محلی از اعتبارنامهٔ دیگری استفاده کنید:**
```javascript
const { DefaultAzureCredential, AzureCliCredential } = require('@azure/identity');

// Use AzureCliCredential for local dev
const credential = process.env.NODE_ENV === 'production' 
  ? new DefaultAzureCredential()
  : new AzureCliCredential();
```

---

### مشکل: انتشار انتساب نقش بیش از حد طول می‌کشد

**نشانه‌ها:**
- نقش با موفقیت اختصاص داده شده است
- هنوز خطاهای 403 دریافت می‌شود
- دسترسی ناپایدار است (گاهی کار می‌کند و گاهی نه)

**توضیح:**
انتشار تغییرات Azure RBAC در سراسر جهان ممکن است ۵ تا ۱۰ دقیقه طول بکشد.

**راه‌حل:**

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

## ملاحظات هزینه

### هزینه‌های هویت مدیریت‌شده

| منبع | هزینه |
|----------|------|
| **هویت مدیریت‌شده** | 🆓 **رایگان** - بدون هزینه |
| **انتساب نقش‌های RBAC** | 🆓 **رایگان** - بدون هزینه |
| **درخواست‌های توکن Microsoft Entra ID** | 🆓 **رایگان** - شامل‌شده |
| **عملیات Key Vault** | $۰٫۰۳ به‌ازای هر ۱۰٬۰۰۰ عملیات |
| **ذخیره‌سازی رازهای Key Vault** | قیمت‌گذاری فعلی را بررسی کنید؛ فرض نکنید که برای هر راز، هزینهٔ ماهانهٔ ذخیره‌سازی جداگانه‌ای وجود دارد |

**هویت مدیریت‌شده با این موارد در هزینه‌ها صرفه‌جویی می‌کند::**
- ✅ حذف عملیات Key Vault برای احراز هویت سرویس‌به‌سرویس
- ✅ کاهش رخدادهای امنیتی (بدون افشای اعتبارنامه‌ها)
- ✅ کاهش سربار عملیاتی (بدون چرخش دستی)

تعداد درخواست‌های برنامه با تعداد عملیات Key Vault برابر نیست: الگوهای ذخیره‌سازی در حافظهٔ پنهان و چرخش، هزینهٔ خواندن رازها را تعیین می‌کنند. هویت، هزینه‌های محاسباتی را حذف نمی‌کند/و هزینه‌های ذخیره‌سازی را هم حذف نمی‌کند. بررسی کنید [قیمت‌گذاری Key Vault](https://azure.microsoft.com/pricing/details/key-vault/) و از Azure Pricing Calculator برای منطقهٔ خود استفاده کنید؛ میزان صرفه‌جویی ماهانه را صرفاً بر اساس تعداد درخواست‌ها حدس نزنید.

---

## بیشتر بدانید

### مستندات رسمی
- [هویت مدیریت‌شدهٔ Azure](https://learn.microsoft.com/entra/identity/managed-identities-azure-resources/overview)
- [Azure RBAC](https://learn.microsoft.com/azure/role-based-access-control/overview)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/overview)
- [DefaultAzureCredential](https://learn.microsoft.com/dotnet/api/azure.identity.defaultazurecredential)

### مستندات SDK
- [@azure/identity (Node.js)](https://www.npmjs.com/package/@azure/identity)
- [Azure.Identity (C#)](https://www.nuget.org/packages/Azure.Identity/)
- [azure-identity (Python)](https://pypi.org/project/azure-identity/)

### مراحل بعدی این دوره
- ← قبلی: [مدیریت پیکربندی](configuration.md)
- → بعدی: [زیرساخت به‌عنوان کد](../chapter-04-infrastructure/README.md)
- 🏠 [صفحهٔ اصلی دوره](../../README.md)

### نمونه‌های مرتبط
- [نمونهٔ گفت‌وگو با مدل‌های Microsoft Foundry](../../../../examples/azure-openai-chat) - استفاده از هویت مدیریت‌شده برای مدل‌های Microsoft Foundry
- [نمونهٔ ریزخدمات](../../../../examples/microservices) - الگوهای احراز هویت چندسرویسی

---

## خلاصه

**آموختید::**
- ✅ سه الگوی احراز هویت (رشته‌های اتصال، Key Vault، هویت مدیریت‌شده)
- ✅ نحوهٔ فعال‌سازی و پیکربندی هویت مدیریت‌شده در AZD
- ✅ انتساب نقش‌های RBAC برای سرویس‌های Azure
- ✅ یکپارچه‌سازی Key Vault برای رازهای شخص ثالث
- ✅ هویت‌های اختصاص‌یافته به کاربر در برابر هویت‌های اختصاص‌یافته به سیستم
- ✅ بهترین شیوه‌های امنیتی و عیب‌یابی

**نکات کلیدی:**
1. **در محیط عملیاتی همیشه از هویت مدیریت‌شده استفاده کنید** - بدون راز، با چرخش خودکار
2. **از نقش‌های RBAC با کمترین سطح دسترسی لازم استفاده کنید** - فقط مجوزهای ضروری را اعطا کنید
3. **کلیدهای شخص ثالث را در Key Vault ذخیره کنید** - مدیریت متمرکز رازها
4. **برای هر محیط هویت جداگانه داشته باشید** - جداسازی محیط توسعه، آزمایشی و عملیاتی
5. **ثبت گزارش حسابرسی را فعال کنید** - پیگیری کنید چه کسی به چه چیزی دسترسی داشته است

**مراحل بعدی:**
1. تمرین‌های عملی بالا را کامل کنید
2. یک برنامهٔ موجود را از رشته‌های اتصال به هویت مدیریت‌شده منتقل کنید
3. روند استقرار مقدماتی را دوباره مرور کنید: [پروژهٔ اول](../chapter-01-foundation/first-project.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->