# Kimlik Doğrulama Örüntüleri ve Yönetilen Kimlik

⏱️ **Tahmini Süre**: 45-60 dakika okuma; alıştırmaları uygulamak için ek süre ayırın | 💰 **Maliyet Etkisi**: Kimlik/RBAC ücretsizdir; dağıtılan işlem kaynakları, depolama ve Key Vault ücretlendirilir | ⭐ **Karmaşıklık**: Orta

> Şu tarihe göre gözden geçirilmiştir: `azd 1.37.2` (Kasım 2026). Bu ders şunları içerir: **tamamı indirilebilir bir şablon olmayan açıklayıcı entegrasyon parçacıkları `secure-app` şablon**. Dağıtımdan önce başvurulan dosyaları oluşturun, uygun altyapıyı sağlayın ve yer tutucuları değiştirin. İnceleme sırasında hiçbir Azure kaynağı oluşturulmadı.

**📚 Öğrenme Yolu:**
- ← Önceki: [Yapılandırma Yönetimi](configuration.md) - Ortam değişkenlerini ve gizli dizileri yönetme
- 🎯 **Buradasınız**: Kimlik Doğrulama ve Güvenlik (Yönetilen Kimlik, Key Vault, güvenli örüntüler)
- → Sonraki: [Altyapı Olarak Kod](../chapter-04-infrastructure/README.md) - Kaynakları sağlama ve dağıtma
- 🏠 [Kurs Ana Sayfası](../../README.md)

---

## Neler Öğreneceksiniz

Bu dersi tamamladığınızda şunları yapabileceksiniz:
- Azure kimlik doğrulama örüntülerini anlama (anahtarlar, bağlantı dizeleri, yönetilen kimlik)
- Şunları uygulama: **Yönetilen Kimlik** parolasız kimlik doğrulama için
- Gizli dizileri şu yöntemle güvenli hâle getirme: **Azure Key Vault** entegrasyonu
- Şunları yapılandırma: **rol tabanlı erişim denetimi (RBAC)** AZD dağıtımları için
- Container Apps ve Azure hizmetlerinde güvenlik en iyi uygulamalarını hayata geçirme
- Anahtar tabanlı kimlik doğrulamadan kimlik tabanlı kimlik doğrulamaya geçiş yapma

## Yönetilen Kimlik Neden Önemlidir?

### Sorun: Geleneksel Kimlik Doğrulama

**Yönetilen Kimlik Öncesi:**
```javascript
// ❌ SECURITY RISK: Hardcoded secrets in code
const connectionString = "Server=mydb.database.windows.net;User=admin;Password=P@ssw0rd123";
const storageKey = "xK7mN9pQ2wR5tY8uI0oP3aS6dF1gH4jK...";
const cosmosKey = "C2x7B9n4M1p8Q5w3E6r0T2y5U8i1O4p7...";
```

**Sorunlar:**
- 🔴 **Açığa çıkan gizli diziler** kodda, yapılandırma dosyalarında ve ortam değişkenlerinde
- 🔴 **Kimlik bilgilerini döndürme** kod değişiklikleri ve yeniden dağıtım gerektirir
- 🔴 **Denetim kâbusu** - kim, neye, ne zaman erişti?
- 🔴 **Dağınıklık** - gizli diziler farklı sistemlere dağılmış durumda
- 🔴 **Uyumluluk riskleri** - güvenlik denetimlerinden geçemez

### Çözüm: Yönetilen Kimlik

**Yönetilen Kimlik Sonrası:**
```javascript
// ✅ SECURE: No secrets in code
const credential = new DefaultAzureCredential();
const client = new BlobServiceClient(
  "https://mystorageaccount.blob.core.windows.net",
  credential  // Azure automatically handles authentication
);
```

**Avantajlar:**
- ✅ **Sıfır gizli dizi** kodda veya yapılandırmada
- ✅ **Otomatik döndürme** - bunu Azure yönetir
- ✅ **Eksiksiz denetim izi** Microsoft Entra ID günlüklerinde
- ✅ **Merkezi güvenlik** - Azure Portal'dan yönetin
- ✅ **Uyumluluğa hazır** - güvenlik standartlarını karşılar

**Benzetme**: Geleneksel kimlik doğrulama, farklı kapılar için birden fazla fiziksel anahtar taşımak gibidir. Yönetilen Kimlik ise kim olduğunuza göre otomatik olarak erişim sağlayan bir güvenlik kartına sahip olmak gibidir; kaybedilecek, kopyalanacak veya döndürülecek anahtar yoktur.

---

## Mimariye Genel Bakış

### Yönetilen Kimlikle Kimlik Doğrulama Akışı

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

### Yönetilen Kimlik Türleri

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

| Özellik | Sistem Atamalı | Kullanıcı Atamalı |
|---------|----------------|---------------|
| **Yaşam döngüsü** | Kaynağa bağlı | Bağımsız |
| **Oluşturma** | Kaynakla birlikte otomatik | Elle oluşturulur |
| **Silme** | Kaynakla birlikte silinir | Kaynak silindikten sonra da kalır |
| **Paylaşım** | Yalnızca bir kaynak | Birden fazla kaynak |
| **Kullanım durumu** | Basit senaryolar | Karmaşık, çok kaynaklı senaryolar |
| **Şablon seçimi** | Altyapıda tanımlanır | Altyapıda tanımlanır |

---

## Ön Koşullar

### Gerekli Araçlar

Önceki derslerde aşağıdakileri zaten yüklemiş olmalısınız:

```bash
# Verify Azure Developer CLI
azd version
# ✅ Expected: azd version 1.0.0 or higher

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher
```

### Azure Gereksinimleri

- Etkin Azure aboneliği
- Şu işlemler için izinler:
  - Yönetilen kimlikler oluşturma
  - RBAC rolleri atama
  - Key Vault kaynakları oluşturma
  - Container Apps dağıtma

### Ön Koşul Bilgisi

Şu bölümleri tamamlamış olmalısınız:
- [Kurulum Kılavuzu](../chapter-01-foundation/installation.md) - AZD kurulumu
- [AZD Temelleri](../chapter-01-foundation/azd-basics.md) - Temel kavramlar
- [Yapılandırma Yönetimi](configuration.md) - Ortam değişkenleri

---

## Ders 1: Kimlik Doğrulama Örüntülerini Anlama

### Örüntü 1: Bağlantı Dizeleri (Eski yöntem - Kaçının)

**Nasıl çalışır:**
```bash
# Connection string contains credentials
STORAGE_CONNECTION_STRING="DefaultEndpointsProtocol=https;AccountName=myaccount;AccountKey=xK7mN9pQ2wR5..."
COSMOS_CONNECTION_STRING="AccountEndpoint=https://myaccount.documents.azure.com:443/;AccountKey=C2x7..."
SQL_CONNECTION_STRING="Server=myserver.database.windows.net;User=admin;Password=P@ssw0rd..."
```

**Sorunlar:**
- ❌ Gizli diziler ortam değişkenlerinde görünür
- ❌ Dağıtım sistemlerinde günlüğe kaydedilir
- ❌ Döndürmesi zordur
- ❌ Erişim denetim izi yoktur

**Ne zaman kullanılır?:** Hedef hizmet anahtar tabanlı kimlik doğrulama gerektirdiğinde. Destekleniyorsa kimlik doğrulamayı tercih edin; aksi takdirde anahtarları güvenli biçimde saklayın ve üretim ortamı da dahil olmak üzere düzenli olarak döndürün.

---

### Örüntü 2: Key Vault Başvuruları (Daha iyi)

**Nasıl çalışır:**
**Kısmi Bicep parçacıkları:** gerekli kasa alanları, Container App kimliği ve onun `configuration.secrets` girdisi belirtilmemiştir. `secretRef` bir Container App gizli dizisini adlandırır; bu **tek başına** bir Key Vault URI'si değildir. Key Vault kullanmak için adlandırılmış bu gizli diziyi şunlarla tanımlayın: `keyVaultUrl` ve yetkilendirilmiş bir `identity`.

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

**Avantajlar:**
- ✅ Gizli diziler Key Vault'ta güvenli biçimde saklanır
- ✅ Merkezi gizli dizi yönetimi
- ✅ Kod değişikliği olmadan döndürme

**Sınırlamalar:**
- ⚠️ Hâlâ anahtarlar/parolalar kullanılıyor
- ⚠️ Key Vault erişimini yönetmek gerekir

**Ne zaman kullanılır?:** Bağlantı dizelerinden yönetilen kimliğe geçiş adımı.

---

### Örüntü 3: Yönetilen Kimlik (En İyi Uygulama)

**Nasıl çalışır:**
**Kısmi Bicep:** kimlik bloğunu tamamlanmış bir Container App ile birleştirin ve şunları sağlayın: `storageAccount` ve rol tanımını. Rol ataması için ayrıca belirleyici bir değer gerekir: `name`.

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

**Uygulama kodu:**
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

**Avantajlar:**
- ✅ Kodda sıfır gizli dizi/yapılandırmada
- ✅ Kimlik bilgilerinin otomatik döndürülmesi
- ✅ Eksiksiz denetim izi
- ✅ RBAC tabanlı izinler
- ✅ Uyumluluğa hazır

**Ne zaman kullanılır?:** Microsoft Entra kimlik doğrulamasını destekleyen hizmetlere erişen, Azure'da barındırılan uygulamalar için tercih edin.

---

### Örüntü 4: Hizmet Sorumluları (CI/CD ve Otomasyon)

Yönetilen kimlik, altın standarttır *Azure içinde çalışan kaynaklar için*. Peki ya şurada çalışanlar **Azure dışında** Azure—örneğin bir derleme aracısındaki CI/CD işlem hattı veya etkileşimli oturum açmanızı kullanamayan dizüstü bilgisayarınızdaki bir betik? Böyle durumlarda **hizmet sorumlusu** devreye girer: otomatik bir işlemin oturum açmak için kullanabileceği, kendi kimlik bilgilerine sahip insan dışı bir kimlik.

**Nasıl çalışır:**

Bir kaynak grubuyla sınırlandırılmış hizmet sorumlusu oluşturun (en az ayrıcalık):

```bash
az ad sp create-for-rbac \
  --name "myapp-cicd" \
  --role contributor \
  --scopes "/subscriptions/<sub-id>/resourceGroups/<rg-name>"
```

Bu işlem bir istemci kimliği, istemci gizli dizisi ve kiracı kimliği yazdırır. azd bunlarla etkileşimsiz olarak oturum açabilir:

```bash
azd auth login \
  --client-id "<appId>" \
  --client-secret "<password>" \
  --tenant-id "<tenant>"
```

**Birleşik kimlik bilgilerini tercih edin (OIDC) gizli diziler yerine.** Uzun ömürlü bir istemci gizli dizisi yerine, işlem hattının kısa ömürlü bir belirteç almasını sağlayan birleşik bir kimlik bilgisi yapılandırın; böylece sızdırılacak veya döndürülecek gizli dizi olmaz:

```bash
azd auth login \
  --client-id "<appId>" \
  --federated-credential-provider "github" \
  --tenant-id "<tenant>"
```

> `azd pipeline config` bunu sizin için otomatik olarak ayarlar. CI/CD kılavuzları için bkz. [Bölüm 8](../chapter-08-production/production-ai-practices.md).

**Avantajlar:**
- ✅ Azure dışında çalışır (derleme aracıları, şirket içi sistemler, diğer bulutlar)
- ✅ Tek bir rolle, tek bir kaynak grubuyla sınırlandırılabilir
- ✅ Birleşik (OIDC) seçeneği saklanan gizli dizi kullanmaz

**Ödünleşimler:**
- ⚠️ Gizli dizi tabanlı seçenek, dikkatli saklama ve döndürme gerektirir
- ⚠️ Sızdırılan bir gizli dizi, hizmet sorumlusunun yapabildiği her şeye izin verir; kapsamları dar tutun

**Ne zaman kullanılır?:** CI/CD işlem hatları ve yönetilen kimlik kullanamayan otomasyon. Her zaman **birleşik/OIDC** seçeneğini istemci gizli dizisine tercih edin; iş yükü Azure içinde çalışıyorsa yönetilen kimliği tercih edin.

**Kimlik bilgilerini güvenle saklama:**
- Gizli dizileri asla depoya göndermeyin; işlem hattınızın gizli dizi deposunu kullanın (GitHub Actions gizli dizileri, Azure DevOps değişken grupları / Key Vault).
- Hizmet sorumlusunu, ihtiyaç duyduğu en dar rol ve kaynak grubuyla sınırlandırın.
- Bir sona erme tarihi belirleyip gizli diziyi döndürün veya OIDC ile tamamen ortadan kaldırın.

---

## Ders 2: AZD ile Yönetilen Kimliği Uygulama

### Adım Adım Uygulama

Aşağıdaki parçacıklar, yönetilen kimliğin bir Container App projesine nasıl entegre edileceğini gösterir. Bunlar **kopyalayıp çalıştırabileceğiniz başlangıç dosyaları değildir;**: Storage modülü, tam yönetilen ortam/kayıt defteri altyapısı, Dockerfile ve parametre dosyası burada eksiksiz olarak sağlanmamıştır. Çalışan bir Container Apps şablonuyla başlayıp bu örüntüleri birleştirin; kayıt defteri yapılandırmasını ve hizmet etiketlerini koruyun.

### Proje Yapısı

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

### 1. AZD'yi Yapılandırma (azure.yaml)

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

### 2. Altyapı: Yönetilen Kimliği Etkinleştirme

**Dosya: `infra/main.bicep`**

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

### 3. Sistem Atamalı Kimlik Kullanan Container App

**Dosya: `infra/app/container-app.bicep`**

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

### 4. RBAC Rol Atama Modülü

**Dosya: `infra/core/role-assignment.bicep`**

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

### 5. Yönetilen Kimlik Kullanan Uygulama Kodu

**Dosya: `src/app.js`**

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

**Dosya: `src/package.json`**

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

### 6. Dağıtma ve Test Etme

Bu komutları yalnızca **sonra** eksik altyapıyı, Dockerfile'ı ve eşleşen öğeleri tamamladıktan `main.parameters.json` sonra kendi projenizde çalıştırın. azd ile kimlik doğrulaması yapmak için `azd auth login`; sonraki Azure CLI denetimleri için ayrıca oturum açın `az login` . Gösterilen uç noktalar örnek amaçlıdır ve herkese açık kullanımdan önce uygun erişim denetimlerinin uygulanmasını gerektirir.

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

**✅ Beklenen çıktı:**
```json
{
  "status": "healthy",
  "authentication": "managed-identity"
}
```

**Blob yüklemeyi test etme:**
```bash
curl -X POST $APP_URL/upload
```

**✅ Beklenen çıktı:**
```json
{
  "success": true,
  "blobName": "file-1700404800000.txt",
  "message": "File uploaded using managed identity!"
}
```

**Kapsayıcı listelemeyi test etme:**
```bash
curl $APP_URL/containers
```

**✅ Beklenen çıktı:**
```json
{
  "containers": ["uploads"],
  "count": 1,
  "message": "Containers listed using managed identity!"
}
```

---

## Yaygın Azure RBAC Rolleri

### Yönetilen Kimlik için Yerleşik Rol Kimlikleri

| Hizmet | Rol Adı | Rol Kimliği | İzinler |
|---------|-----------|---------|-------------|
| **Storage** | Storage Blob Data Reader | `2a2b9908-6ea1-4ae2-8e65-a410df84e7d1` | Blob'ları ve kapsayıcıları okuma |
| **Storage** | Storage Blob Data Contributor | `ba92f5b4-2d11-453d-a403-e96b0029c9fe` | Blob'ları okuma, yazma ve silme |
| **Storage** | Storage Queue Data Contributor | `974c5e8b-45b9-4653-ba55-5f855dd0fb88` | Kuyrukları okuma, yazma ve silme/iletilerini |
| **Key Vault** | Key Vault Secrets User | `4633458b-17de-408a-b874-0445c86b69e6` | Gizli dizileri okuma |
| **Key Vault** | Key Vault Secrets Officer | `b86a8fe4-44ce-4948-aee5-eccb2c155cd7` | Gizli dizileri okuma, yazma ve silme |
| **Cosmos DB** | Cosmos DB Built-in Data Reader | `00000000-0000-0000-0000-000000000001` | Cosmos DB verilerini okuma |
| **Cosmos DB** | Cosmos DB Built-in Data Contributor | `00000000-0000-0000-0000-000000000002` | Cosmos DB verilerini okuma ve yazma |
| **SQL Database** | SQL DB Contributor | `9b7fa17d-e63e-47b0-bb0a-15c516ac86ec` | Veritabanı kaynaklarını yönetir; SQL verilerine erişim izni vermez |
| **Service Bus** | Azure Service Bus Data Owner | `090c5cfd-751d-490a-894a-3ce6f1109419` | İletileri gönderme, alma ve yönetme |

### Rol Kimliklerini Bulma

Yukarıdaki iki Cosmos DB for NoSQL kimliği **yerel Cosmos veri düzlemi rol tanımlarıdır;**, Azure RBAC abonelik rolü kimlikleri değildir. Bunları şunlarla atayın: `az cosmosdb sql role assignment create` (veya `Microsoft.DocumentDB/databaseAccounts/sqlRoleAssignments`); şununla değil: `az role assignment create`. SQL verilerine erişim için bir Entra veritabanı kullanıcısı ve SQL izinleri gerekir.

```bash
# List all built-in roles
az role definition list --query "[].{Name:roleName, ID:name}" --output table

# Search for specific role
az role definition list --query "[?contains(roleName, 'Storage Blob')].{Name:roleName, ID:name}" --output table

# Get role details
az role definition list --name "Storage Blob Data Contributor"
```

---

## Uygulamalı Alıştırmalar

**Üç alıştırmanın tümü için entegrasyon ön koşulları:** kendi projenizde çalışan bir Container App şablonu, eşleşen Bicep kaynakları, Azure CLI/azd oturum açma bilgileri ve gerekli rolleri atama yetkisi. Bunlar, bağımsız yerel başlangıç projeleri değil, yönlendirmeli uyarlamalardır; örnek kaynak adlarını dağıttığınız kaynak adlarıyla değiştirin.

### Alıştırma 1: Mevcut Uygulama için Yönetilen Kimliği Etkinleştirme ⭐⭐ (Orta)

**Amaç**: Mevcut bir Container App dağıtımına yönetilen kimlik ekleme

**Senaryo**: Bağlantı dizeleri kullanan bir Container App'iniz var. Bunu yönetilen kimlik kullanacak şekilde dönüştürün.

**Başlangıç Noktası**: Şu yapılandırmaya sahip Container App:

```bicep
// ❌ Current: Using connection string
env: [
  {
    name: 'STORAGE_CONNECTION_STRING'
    secretRef: 'storage-connection'
  }
]
```

**Adımlar**:

1. **Bicep'te yönetilen kimliği etkinleştirme:**

```bicep
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'myapp'
  identity: {
    type: 'SystemAssigned'  // Add this
  }
  // ... rest of configuration
}
```

2. **Storage erişimi verme:**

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

3. **Uygulama kodunu güncelleme:**

**Önce (bağlantı dizesi):**
```javascript
const { BlobServiceClient } = require('@azure/storage-blob');

const blobServiceClient = BlobServiceClient.fromConnectionString(
  process.env.STORAGE_CONNECTION_STRING
);
```

**Sonra (yönetilen kimlik):**
```javascript
const { DefaultAzureCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');

const credential = new DefaultAzureCredential();
const blobServiceClient = new BlobServiceClient(
  `https://${process.env.STORAGE_ACCOUNT_NAME}.blob.core.windows.net`,
  credential
);
```

4. **Ortam değişkenlerini güncelleme:**

```bicep
env: [
  {
    name: 'STORAGE_ACCOUNT_NAME'
    value: storageAccountName  // Just the name, no secrets!
  }
  // Remove STORAGE_CONNECTION_STRING
]
```

5. **Dağıtma ve test etme:**

```bash
# Redeploy
azd up

# Test that it still works
APP_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail -X POST "$APP_URL/upload"
```

**✅ Başarı Ölçütleri:**
- ✅ Uygulama hatasız dağıtılır
- ✅ Storage işlemleri çalışır (yükleme, listeleme, indirme)
- ✅ Ortam değişkenlerinde bağlantı dizeleri bulunmaz
- ✅ Kimlik, Azure Portal'da "Identity" sekmesinde görünür

**Doğrulama:**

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

**Süre**: 20-30 dakika

---

### Alıştırma 2: Kullanıcı Atamalı Kimlikle Birden Fazla Hizmete Erişim ⭐⭐⭐ (İleri)

**Amaç**: Birden fazla Container App'te paylaşılan kullanıcı atamalı bir kimlik oluşturma

**Senaryo**: Aynı Storage hesabına ve Key Vault'a erişmesi gereken 3 mikro hizmetiniz var.

**Adımlar**:

1. **Kullanıcı atamalı kimlik oluşturma:**

**Dosya: `infra/core/identity.bicep`**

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

2. **Kullanıcı atamalı kimliğe roller atama:**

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

3. **Birden fazla Container App'e kimlik atama:**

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

4. **Uygulama kodu (tüm hizmetler aynı düzeni kullanır):**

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

Her Container App'in çalışma zamanı ayarlarını `AZURE_CLIENT_ID` şuna `userIdentity.outputs.clientId` ve `STORAGE_ACCOUNT_NAME` Bicep'te depolama adınıza ayarlayın. Yalnızca kimliği atamak veya çalıştırmak `azd env set` bu çalışma zamanı değerlerini yapılandırmaz.

5. **Dağıtın ve doğrulayın:**

```bash
azd up

# Test all services can access storage
# Replace with the actual ingress URLs reported for your three services
curl --fail -X POST "$API_GATEWAY_URL/upload"
curl --fail -X POST "$PRODUCT_SERVICE_URL/upload"
curl --fail -X POST "$ORDER_SERVICE_URL/upload"
```

**✅ Başarı Ölçütleri:**
- ✅ 3 hizmet arasında paylaşılan tek bir kimlik
- ✅ Tüm hizmetler Storage ve Key Vault'a erişebilir
- ✅ Bir hizmeti silseniz bile kimlik korunur
- ✅ İzin yönetimi merkezileştirilmiştir

**Kullanıcı Tarafından Atanan Kimliğin Avantajları:**
- Yönetilecek tek bir kimlik
- Hizmetler arasında tutarlı izinler
- Hizmet silindiğinde de korunur
- Karmaşık mimariler için daha uygundur

**Süre**: 30-40 dakika

---

### Alıştırma 3: Key Vault Gizli Bilgilerinin Döndürülmesini Uygulama ⭐⭐⭐ (İleri Düzey)

**Amaç**: Üçüncü taraf API anahtarlarını Key Vault'ta depolayın ve bunlara yönetilen kimliği kullanarak erişin

**Senaryo**: Uygulamanızın harici bir API'yi çağırması gerekiyor (OpenAI, Stripe, SendGrid) ve bunun için API anahtarları gerekiyor.

**Adımlar**:

1. **RBAC ile Key Vault oluşturun:**

**Dosya: `infra/core/keyvault.bicep`**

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

2. **Gizli bilgileri Key Vault'ta depolayın:**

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

3. **Gizli bilgileri almak için uygulama kodu:**

**Dosya: `src/config.js`**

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

4. **Gizli bilgileri uygulamada kullanın:**

**Dosya: `src/app.js`**

Bu **değiştirilecek uygulama parçası** gerektirir `npm install openai`, gerçek bir üçüncü taraf anahtarı, erişilebilir bir model ve çalışan projenizdeki altyapı. Azure OpenAI dağıtımı yerine doğrudan OpenAI'yi çağırır. Aşağıdaki yer tutucu anahtarlar bir isteğe yetki vermez.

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

5. **Dağıtın ve test edin:**

```bash
azd up

# Test that API keys work
curl -X POST https://myapp.azurecontainerapps.io/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello AI"}'
```

**✅ Başarı Ölçütleri:**
- ✅ Kodda veya ortam değişkenlerinde API anahtarı yok
- ✅ Uygulama anahtarları Key Vault'tan alıyor
- ✅ Üçüncü taraf API'ler doğru çalışıyor
- ✅ Kod değişikliği yapmadan anahtarlar döndürülebiliyor

**Bir gizli bilgiyi döndürme:**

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

**Süre**: 25-35 dakika

---

## Bilgi Kontrolü

### 1. Kimlik Doğrulama Modelleri ✓

Anladıklarınızı sınayın:

- [ ] **S1**: Üç temel kimlik doğrulama modeli nelerdir? 
  - **C**: Bağlantı dizeleri (eski), Key Vault başvuruları (geçiş), Yönetilen Kimlik (en iyi)

- [ ] **S2**: Yönetilen kimlik neden bağlantı dizelerinden daha iyidir?
  - **C**: Kodda gizli bilgi bulunmaz, otomatik döndürme, eksiksiz denetim kaydı, RBAC izinleri

- [ ] **S3**: Sistem tarafından atanan kimlik yerine hangi durumda kullanıcı tarafından atanan kimlik kullanırsınız?
  - **C**: Kimlik birden fazla kaynak arasında paylaşıldığında veya kimliğin yaşam döngüsü kaynağın yaşam döngüsünden bağımsız olduğunda

**Uygulamalı Doğrulama:**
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

### 2. RBAC ve İzinler ✓

Anladıklarınızı sınayın:

- [ ] **S1**: "Storage Blob Data Contributor" rolünün kimlik numarası nedir?
  - **C**: `ba92f5b4-2d11-453d-a403-e96b0029c9fe`

- [ ] **S2**: "Key Vault Secrets User" hangi izinleri sağlar?
  - **C**: Gizli bilgilere salt okunur erişim (oluşturamaz, güncelleyemez veya silemez)

- [ ] **S3**: Bir Container App'e Azure SQL erişimi nasıl verirsiniz?
  - **C**: Microsoft Entra kimlik doğrulamasını yapılandırın, kimliği bir veritabanı kullanıcısı olarak oluşturun ve gerekli SQL izinlerini verin. "SQL DB Contributor" yalnızca Azure kaynaklarını yönetir; sorguları çalıştırma yetkisi vermez.

**Uygulamalı Doğrulama:**
```bash
# Find specific role
az role definition list --name "Storage Blob Data Contributor"

# Check what roles are assigned to your identity
PRINCIPAL_ID=$(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv)
az role assignment list --assignee $PRINCIPAL_ID --output table
```

---

### 3. Key Vault Tümleştirmesi ✓

Anladıklarınızı sınayın:

- [ ] **S1**: Erişim ilkeleri yerine Key Vault için RBAC'yi nasıl etkinleştirirsiniz?
  - **C**: Bicep'te `enableRbacAuthorization: true` ayarlayın

- [ ] **S2**: Hangi Azure SDK kitaplığı yönetilen kimlik doğrulamasını gerçekleştirir?
  - **C**: `@azure/identity` ile `DefaultAzureCredential` sınıfı

- [ ] **S3**: Key Vault gizli bilgileri önbellekte ne kadar süre kalır?
  - **C**: Uygulamaya bağlıdır; kendi önbelleğe alma stratejinizi uygulayın

**Uygulamalı Doğrulama:**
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

## Güvenlik İçin En İyi Uygulamalar

### ✅ YAPIN:

1. **Üretimde her zaman yönetilen kimlik kullanın**
   ```bicep
   identity: {
     type: 'SystemAssigned'
   }
   ```

2. **En az ayrıcalık ilkesine uygun RBAC rolleri kullanın**
   - Mümkün olduğunda "Reader" rollerini kullanın
   - Gerekmedikçe "Owner" veya "Contributor" kullanmaktan kaçının

3. **Üçüncü taraf anahtarlarını Key Vault'ta depolayın**
   ```javascript
   const apiKey = await secretClient.getSecret('ThirdPartyApiKey');
   ```

4. **Denetim günlüğünü etkinleştirin** (kısmi kaynak parçasıdır; kasanıza ve çalışma alanı bildirimlerinize birleştirin)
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

5. **Geliştirme için farklı kimlikler kullanın/hazırlık/üretim**
   ```bash
   azd env new dev
   azd env new staging
   azd env new prod
   ```

6. **Gizli bilgileri düzenli olarak döndürün**
   - Key Vault gizli bilgileri için sona erme tarihleri belirleyin
   - Azure Functions ile döndürme işlemini otomatikleştirin

### ❌ YAPMAYIN:

1. **Gizli bilgileri asla koda sabitlemeyin**
   ```javascript
   // ❌ BAD
   const apiKey = "sk-proj-xxxxxxxxxxxxx";
   ```

2. **Üretimde bağlantı dizeleri kullanmayın**
   ```javascript
   // ❌ BAD
   BlobServiceClient.fromConnectionString(process.env.STORAGE_CONNECTION_STRING)
   ```

3. **Aşırı izin vermeyin**
   ```bicep
   // ❌ BAD - too much access
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '8e3af657-a8ff-443c-a75c-2fe8c4bcb635')
   
   // ✅ GOOD - least privilege
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '2a2b9908-6ea1-4ae2-8e65-a410df84e7d1')
   ```

4. **Gizli bilgileri günlüklere yazmayın**
   ```javascript
   // ❌ BAD
   console.log('API Key:', apiKey);
   
   // ✅ GOOD
   console.log('API Key retrieved successfully');
   ```

5. **Üretim kimliklerini ortamlar arasında paylaşmayın**
   ```bicep
   // ❌ BAD - same identity for dev and prod
   // ✅ GOOD - separate identities per environment
   ```

---

## Sorun Giderme Kılavuzu

### Sorun: Azure Storage'a erişirken "Unauthorized" hatası

**Belirtiler:**
```
Error: Unauthorized (403)
AuthorizationPermissionMismatch: This request is not authorized to perform this operation
```

**Tanılama:**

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

**Çözümler:**

1. **Doğru RBAC rolünü atayın:**
```bash
STORAGE_ID=$(az storage account show --name mystorageaccount --resource-group rg-myapp --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Storage Blob Data Contributor" \
  --scope $STORAGE_ID
```

2. **Yayılmasını bekleyin (5-10 dakika sürebilir):**
```bash
# Check role assignment status
az role assignment list --assignee $PRINCIPAL_ID --scope $STORAGE_ID
```

3. **Uygulama kodunun doğru kimlik bilgilerini kullandığını doğrulayın:**
```javascript
// Make sure you're using DefaultAzureCredential
const credential = new DefaultAzureCredential();
```

---

### Sorun: Key Vault erişimi reddedildi

**Belirtiler:**
```
Error: Forbidden (403)
The user, group or application does not have secrets get permission
```

**Tanılama:**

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

**Çözümler:**

1. **Key Vault'ta RBAC'yi etkinleştirin:**
```bash
az keyvault update \
  --name $KV_NAME \
  --enable-rbac-authorization true
```

2. **Key Vault Secrets User rolünü atayın:**
```bash
KV_ID=$(az keyvault show --name $KV_NAME --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Key Vault Secrets User" \
  --scope $KV_ID
```

---

### Sorun: DefaultAzureCredential yerel ortamda başarısız oluyor

**Belirtiler:**
```
Error: DefaultAzureCredential failed to retrieve a token
CredentialUnavailableError: No credential available
```

**Tanılama:**

```bash
# Check if you're logged in
az account show

# Check Azure CLI authentication
az ad signed-in-user show
```

**Çözümler:**

1. **Azure CLI'da oturum açın:**
```bash
az login
```

2. **Azure aboneliğini ayarlayın:**
```bash
az account set --subscription "Your Subscription Name"
```

3. **Yerel geliştirme için ortam değişkenleri kullanın:**
```bash
export AZURE_TENANT_ID="your-tenant-id"
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
```

4. **Ya da yerel ortamda farklı bir kimlik bilgisi kullanın:**
```javascript
const { DefaultAzureCredential, AzureCliCredential } = require('@azure/identity');

// Use AzureCliCredential for local dev
const credential = process.env.NODE_ENV === 'production' 
  ? new DefaultAzureCredential()
  : new AzureCliCredential();
```

---

### Sorun: Rol atamasının yayılması çok uzun sürüyor

**Belirtiler:**
- Rol başarıyla atandı
- Hâlâ 403 hataları alınıyor
- Erişim aralıklı olarak gerçekleşiyor (bazen çalışıyor, bazen çalışmıyor)

**Açıklama:**
Azure RBAC değişikliklerinin genel olarak yayılması 5-10 dakika sürebilir.

**Çözüm:**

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

## Maliyetle İlgili Hususlar

### Yönetilen Kimlik Maliyetleri

| Kaynak | Maliyet |
|----------|------|
| **Yönetilen Kimlik** | 🆓 **ÜCRETSİZ** - Ücret alınmaz |
| **RBAC Rol Atamaları** | 🆓 **ÜCRETSİZ** - Ücret alınmaz |
| **Microsoft Entra ID Belirteç İstekleri** | 🆓 **ÜCRETSİZ** - Dahildir |
| **Key Vault İşlemleri** | $10.000 işlem başına 0,03 |
| **Key Vault gizli bilgilerinin depolanması** | Güncel fiyatları kontrol edin; gizli bilgi başına aylık depolama ücreti olduğunu varsaymayın |

**Yönetilen kimlik şu yollarla tasarruf sağlar::**
- ✅ Hizmetler arası kimlik doğrulama için Key Vault işlemlerini ortadan kaldırır
- ✅ Güvenlik olaylarını azaltır (kimlik bilgileri sızmaz)
- ✅ Operasyonel yükü azaltır (elle döndürme gerekmez)

Uygulama isteklerinin sayısı Key Vault işlem sayısına eşit değildir: gizli bilgileri okuma maliyetlerini önbelleğe alma ve döndürme yöntemleri belirler. Kimlik kullanımı işlem/ve depolama ücretlerini ortadan kaldırmaz. Şu kaynağı kontrol edin: [Key Vault fiyatlandırması](https://azure.microsoft.com/pricing/details/key-vault/) Aylık tasarrufu yalnızca istek sayılarına bakarak tahmin etmek yerine bölgeniz için Azure Fiyatlandırma Hesaplayıcısı'nı kullanın.

---

## Daha Fazla Bilgi

### Resmî Belgeler
- [Azure Yönetilen Kimlik](https://learn.microsoft.com/entra/identity/managed-identities-azure-resources/overview)
- [Azure RBAC](https://learn.microsoft.com/azure/role-based-access-control/overview)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/overview)
- [DefaultAzureCredential](https://learn.microsoft.com/dotnet/api/azure.identity.defaultazurecredential)

### SDK Belgeleri
- [@azure/identity (Node.js)](https://www.npmjs.com/package/@azure/identity)
- [Azure.Identity (C#)](https://www.nuget.org/packages/Azure.Identity/)
- [azure-identity (Python)](https://pypi.org/project/azure-identity/)

### Bu Kurstaki Sonraki Adımlar
- ← Önceki: [Yapılandırma Yönetimi](configuration.md)
- → Sonraki: [Kod Olarak Altyapı](../chapter-04-infrastructure/README.md)
- 🏠 [Kurs Ana Sayfası](../../README.md)

### İlgili Örnekler
- [Microsoft Foundry Models Sohbet Örneği](../../../../examples/azure-openai-chat) - Microsoft Foundry Models için yönetilen kimlik kullanır
- [Mikro hizmetler örneği](../../../../examples/microservices) - Çok hizmetli kimlik doğrulama modelleri

---

## Özet

**Şunları öğrendiniz::**
- ✅ Üç kimlik doğrulama modeli (bağlantı dizeleri, Key Vault, yönetilen kimlik)
- ✅ AZD'de yönetilen kimliğin nasıl etkinleştirilip yapılandırılacağını
- ✅ Azure hizmetleri için RBAC rol atamalarını
- ✅ Üçüncü taraf gizli bilgileri için Key Vault tümleştirmesini
- ✅ Kullanıcı tarafından atanan ve sistem tarafından atanan kimlikler arasındaki farkı
- ✅ Güvenlik için en iyi uygulamaları ve sorun gidermeyi

**Önemli Noktalar:**
1. **Üretimde her zaman yönetilen kimlik kullanın** - Sıfır gizli bilgi, otomatik döndürme
2. **En az ayrıcalık ilkesine uygun RBAC rolleri kullanın** - Yalnızca gerekli izinleri verin
3. **Üçüncü taraf anahtarlarını Key Vault'ta depolayın** - Merkezî gizli bilgi yönetimi
4. **Her ortam için ayrı kimlikler kullanın** - Geliştirme, hazırlık ve üretim ortamlarını yalıtın
5. **Denetim günlüğünü etkinleştirin** - Kimin neye eriştiğini izleyin

**Sonraki Adımlar:**
1. Yukarıdaki uygulamalı alıştırmaları tamamlayın
2. Mevcut bir uygulamayı bağlantı dizelerinden yönetilen kimliğe geçirin
3. Başlangıç düzeyindeki dağıtım akışını yeniden gözden geçirin: [İlk Proje](../chapter-01-foundation/first-project.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->