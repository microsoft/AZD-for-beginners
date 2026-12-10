# 驗證模式與受控識別

⏱️ <strong>預估時間</strong>: 閱讀需 45–60 分鐘；整合練習需額外預留時間 | 💰 <strong>成本影響</strong>: 識別/RBAC 免費；已部署的運算、儲存體和 Key Vault 則會計費 | ⭐ <strong>複雜度</strong>: 中級

> 已依據以下版本檢閱： `azd 1.37.2` (2026 年 11 月)。本課程包含 **說明用的整合片段，而非完整可下載的 `secure-app` 範本**. 部署前，請建立所參照的檔案、提供相符的基礎結構，並取代預留位置。檢閱期間未佈建任何 Azure 資源。

**📚 學習路徑:**
- ← 上一篇： [組態管理](configuration.md) - 管理環境變數與祕密
- 🎯 <strong>您目前的位置</strong>: 驗證與安全性 (受控識別、Key Vault、安全模式)
- → 下一篇： [基礎結構即程式碼](../chapter-04-infrastructure/README.md) - 佈建及部署資源
- 🏠 [課程首頁](../../README.md)

---

## 您將學到什麼

完成本課程後，您將能夠：
- 了解 Azure 驗證模式 (金鑰、連接字串、受控識別)
- 實作 <strong>受控識別</strong> 以進行無密碼驗證
- 透過整合 **Azure Key Vault** 來保護祕密
- 設定 **角色型存取控制 (RBAC)** 以供 AZD 部署使用
- 在 Container Apps 和 Azure 服務中套用安全性最佳做法
- 從金鑰型驗證遷移至識別型驗證

## 受控識別為何重要

### 問題：傳統驗證

**使用受控識別之前:**
```javascript
// ❌ SECURITY RISK: Hardcoded secrets in code
const connectionString = "Server=mydb.database.windows.net;User=admin;Password=P@ssw0rd123";
const storageKey = "xK7mN9pQ2wR5tY8uI0oP3aS6dF1gH4jK...";
const cosmosKey = "C2x7B9n4M1p8Q5w3E6r0T2y5U8i1O4p7...";
```

**問題:**
- 🔴 <strong>祕密暴露</strong> 於程式碼、組態檔和環境變數中
- 🔴 <strong>認證輪替</strong> 需要變更程式碼並重新部署
- 🔴 <strong>稽核困難</strong> - 誰在何時存取了什麼？
- 🔴 <strong>分散蔓延</strong> - 祕密散布在多個系統中
- 🔴 <strong>合規風險</strong> - 無法通過安全性稽核

### 解決方案：受控識別

**使用受控識別之後:**
```javascript
// ✅ SECURE: No secrets in code
const credential = new DefaultAzureCredential();
const client = new BlobServiceClient(
  "https://mystorageaccount.blob.core.windows.net",
  credential  // Azure automatically handles authentication
);
```

**優點:**
- ✅ <strong>零祕密</strong> 存在於程式碼或組態中
- ✅ <strong>自動輪替</strong> - 由 Azure 處理
- ✅ <strong>完整稽核軌跡</strong> 記錄於 Microsoft Entra ID 日誌中
- ✅ <strong>集中式安全管理</strong> - 在 Azure 入口網站中管理
- ✅ <strong>有助於合規</strong> - 符合安全標準

<strong>比喻</strong>: 傳統驗證就像為不同的門攜帶多把實體鑰匙。受控識別則像一張根據您的身分自動授予存取權的識別證，沒有鑰匙需要擔心遺失、複製或輪替。

---

## 架構概觀

### 使用受控識別的驗證流程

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

### 受控識別的類型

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

| 功能 | 系統指派 | 使用者指派 |
|---------|----------------|---------------|
| <strong>生命週期</strong> | 與資源繫結 | 獨立 |
| <strong>建立</strong> | 隨資源自動建立 | 手動建立 |
| <strong>刪除</strong> | 隨資源刪除 | 資源刪除後仍保留 |
| <strong>共用</strong> | 僅限單一資源 | 多個資源 |
| <strong>使用情境</strong> | 簡單情境 | 複雜的多資源情境 |
| <strong>範本選擇</strong> | 在基礎結構中定義 | 在基礎結構中定義 |

---

## 先決條件

### 必要工具

您應已在先前課程中安裝下列工具：

```bash
# Verify Azure Developer CLI
azd version
# ✅ Expected: azd version 1.0.0 or higher

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher
```

### Azure 需求

- 有效的 Azure 訂用帳戶
- 具備下列作業的權限：
  - 建立受控識別
  - 指派 RBAC 角色
  - 建立 Key Vault 資源
  - 部署 Container Apps

### 知識先決條件

您應已完成：
- [安裝指南](../chapter-01-foundation/installation.md) - AZD 設定
- [AZD 基礎](../chapter-01-foundation/azd-basics.md) - 核心概念
- [組態管理](configuration.md) - 環境變數

---

## 課程 1：了解驗證模式

### 模式 1：連接字串 (舊式做法，應避免)

**運作方式:**
```bash
# Connection string contains credentials
STORAGE_CONNECTION_STRING="DefaultEndpointsProtocol=https;AccountName=myaccount;AccountKey=xK7mN9pQ2wR5..."
COSMOS_CONNECTION_STRING="AccountEndpoint=https://myaccount.documents.azure.com:443/;AccountKey=C2x7..."
SQL_CONNECTION_STRING="Server=myserver.database.windows.net;User=admin;Password=P@ssw0rd..."
```

**問題:**
- ❌ 祕密在環境變數中可見
- ❌ 會被記錄在部署系統中
- ❌ 難以輪替
- ❌ 沒有存取稽核軌跡

**使用時機:** 目標服務要求金鑰型驗證時。若支援識別驗證，請優先使用；否則應安全儲存並輪替金鑰，生產環境亦然。

---

### 模式 2：Key Vault 參照 (較佳)

**運作方式:**
**部分 Bicep 片段:** 已省略必要的保存庫欄位、Container App 識別及其 `configuration.secrets` 項目。 `secretRef` 指定一個 Container App 祕密的名稱；它 <strong>本身不是</strong> Key Vault URI。若要使用 Key Vault，請使用以下項目定義該具名祕密： `keyVaultUrl` 和獲得授權的 `identity`.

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

**優點:**
- ✅ 祕密安全儲存在 Key Vault 中
- ✅ 集中管理祕密
- ✅ 無須變更程式碼即可輪替

**限制:**
- ⚠️ 仍在使用金鑰/密碼
- ⚠️ 需要管理 Key Vault 存取權

**使用時機:** 作為從連接字串轉移至受控識別的過渡步驟。

---

### 模式 3：受控識別 (最佳做法)

**運作方式:**
**部分 Bicep 程式碼:** 請將識別區塊合併至完整的 Container App，並提供 `storageAccount` 和角色定義。角色指派也需要確定性的 `name`.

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

**應用程式程式碼:**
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

**優點:**
- ✅ 程式碼中零祕密/組態
- ✅ 自動輪替認證
- ✅ 完整稽核軌跡
- ✅ 以 RBAC 為基礎的權限
- ✅ 有助於合規

**使用時機:** Azure 託管的應用程式存取支援 Microsoft Entra 驗證的服務時，應優先使用。

---

### 模式 4：服務主體 (CI/CD 與自動化)

受控識別是首選標準 *適用於在 Azure 內執行的資源*. 但對於在 <strong>外部</strong> 執行的項目，例如建置代理程式上的 CI/CD 管線，或筆記型電腦上無法使用互動式登入的指令碼，該怎麼辦？這時就可以使用 <strong>服務主體</strong> ：這是一種具有專屬認證的非人員識別，自動化程序可以此身分登入。

**運作方式:**

建立範圍限於資源群組的服務主體 (最低權限原則):

```bash
az ad sp create-for-rbac \
  --name "myapp-cicd" \
  --role contributor \
  --scopes "/subscriptions/<sub-id>/resourceGroups/<rg-name>"
```

這會輸出用戶端 ID、用戶端祕密和租用戶 ID。azd 可以使用這些資訊以非互動方式登入：

```bash
azd auth login \
  --client-id "<appId>" \
  --client-secret "<password>" \
  --tenant-id "<tenant>"
```

**優先使用同盟認證 (OIDC) 而非祕密.** 設定同盟認證，讓管線交換短期權杖，而不使用長效用戶端祕密，如此便沒有祕密會外洩或需要輪替：

```bash
azd auth login \
  --client-id "<appId>" \
  --federated-credential-provider "github" \
  --tenant-id "<tenant>"
```

> `azd pipeline config` 會自動為您設定。請參閱 CI/CD 逐步解說，位於 [第 8 章](../chapter-08-production/production-ai-practices.md).

**優點:**
- ✅ 可在 Azure 外部運作 (建置代理程式、內部部署環境、其他雲端)
- ✅ 可透過單一角色將範圍限定於一個資源群組
- ✅ 同盟 (OIDC) 方式不使用儲存的祕密

**取捨:**
- ⚠️ 祕密型方式需要謹慎儲存及輪替
- ⚠️ 祕密外洩會讓他人取得 SP 的所有權限，請嚴格限制範圍

**使用時機:** CI/CD 管線及無法使用受控識別的自動化。請一律優先選擇 **同盟/OIDC** 方式，而非用戶端祕密；工作負載在 Azure 內執行時，則應優先使用受控識別。

**安全儲存認證:**
- 絕不提交祕密，請使用管線的祕密存放區 (GitHub Actions secrets、Azure DevOps 變數群組 / Key Vault).
- 將 SP 的範圍限制為所需的最小角色及資源群組。
- 設定到期日並輪替，或使用 OIDC 完全消除祕密。

---

## 課程 2：使用 AZD 實作受控識別

### 逐步實作

以下片段示範如何將受控識別整合至 Container App 專案。這些片段 <strong>不是複製後即可執行的入門範本</strong>: 此處未完整提供 Storage 模組、完整的受控環境/登錄基礎結構、Dockerfile 和參數檔。請從可正常運作的 Container Apps 範本開始，合併這些模式，並保留其登錄組態和服務標籤。

### 專案結構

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

### 1. 設定 AZD (azure.yaml)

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

### 2. 基礎結構：啟用受控識別

**檔案： `infra/main.bicep`**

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

### 3. 使用系統指派識別的 Container App

**檔案： `infra/app/container-app.bicep`**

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

### 4. RBAC 角色指派模組

**檔案： `infra/core/role-assignment.bicep`**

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

### 5. 使用受控識別的應用程式程式碼

**檔案： `src/app.js`**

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

**檔案： `src/package.json`**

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

### 6. 部署與測試

僅在 <strong>完成後</strong> 執行這些命令：請先在自己的專案中補齊缺少的基礎結構、Dockerfile 及相符的 `main.parameters.json` 。請使用以下命令驗證 azd： `azd auth login`；另請使用以下命令登入： `az login` 以便稍後執行 Azure CLI 檢查。所示端點僅供示範，公開使用前需要適當的存取控制。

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

**✅ 預期輸出:**
```json
{
  "status": "healthy",
  "authentication": "managed-identity"
}
```

**測試 Blob 上傳:**
```bash
curl -X POST $APP_URL/upload
```

**✅ 預期輸出:**
```json
{
  "success": true,
  "blobName": "file-1700404800000.txt",
  "message": "File uploaded using managed identity!"
}
```

**測試容器清單:**
```bash
curl $APP_URL/containers
```

**✅ 預期輸出:**
```json
{
  "containers": ["uploads"],
  "count": 1,
  "message": "Containers listed using managed identity!"
}
```

---

## 常見的 Azure RBAC 角色

### 受控識別的內建角色 ID

| 服務 | 角色名稱 | 角色 ID | 權限 |
|---------|-----------|---------|-------------|
| **Storage** | Storage Blob Data Reader | `2a2b9908-6ea1-4ae2-8e65-a410df84e7d1` | 讀取 Blob 和容器 |
| **Storage** | Storage Blob Data Contributor | `ba92f5b4-2d11-453d-a403-e96b0029c9fe` | 讀取、寫入、刪除 Blob |
| **Storage** | Storage Queue Data Contributor | `974c5e8b-45b9-4653-ba55-5f855dd0fb88` | 讀取、寫入、刪除佇列/訊息 |
| **Key Vault** | Key Vault Secrets User | `4633458b-17de-408a-b874-0445c86b69e6` | 讀取祕密 |
| **Key Vault** | Key Vault Secrets Officer | `b86a8fe4-44ce-4948-aee5-eccb2c155cd7` | 讀取、寫入、刪除祕密 |
| **Cosmos DB** | Cosmos DB Built-in Data Reader | `00000000-0000-0000-0000-000000000001` | 讀取 Cosmos DB 資料 |
| **Cosmos DB** | Cosmos DB Built-in Data Contributor | `00000000-0000-0000-0000-000000000002` | 讀取、寫入 Cosmos DB 資料 |
| **SQL Database** | SQL DB Contributor | `9b7fa17d-e63e-47b0-bb0a-15c516ac86ec` | 管理資料庫資源；不授予 SQL 資料存取權 |
| **Service Bus** | Azure Service Bus Data Owner | `090c5cfd-751d-490a-894a-3ce6f1109419` | 傳送、接收、管理訊息 |

### 如何尋找角色 ID

上述兩個 Cosmos DB for NoSQL ID 是 **原生 Cosmos 資料平面角色定義**, 而非 Azure RBAC 訂用帳戶角色 ID。請使用 `az cosmosdb sql role assignment create` (或 `Microsoft.DocumentDB/databaseAccounts/sqlRoleAssignments`)指派，而非使用 `az role assignment create`。存取 SQL 資料需要 Entra 資料庫使用者和 SQL 權限。

```bash
# List all built-in roles
az role definition list --query "[].{Name:roleName, ID:name}" --output table

# Search for specific role
az role definition list --query "[?contains(roleName, 'Storage Blob')].{Name:roleName, ID:name}" --output table

# Get role details
az role definition list --name "Storage Blob Data Contributor"
```

---

## 實作練習

**三個練習共通的整合先決條件:** 您自己的專案中有可正常運作的 Container App 範本、相符的 Bicep 資源、Azure CLI/azd 登入，以及指派所需角色的權限。這些是引導式調整練習，而非獨立的本機入門範本；請將範例資源名稱替換為您已部署的名稱。

### 練習 1：為現有應用程式啟用受控識別 ⭐⭐ (中級)

<strong>目標</strong>: 將受控識別新增至現有的 Container App 部署

<strong>情境</strong>: 您有一個使用連接字串的 Container App。請將其轉換為使用受控識別。

<strong>起點</strong>: 具有以下組態的 Container App：

```bicep
// ❌ Current: Using connection string
env: [
  {
    name: 'STORAGE_CONNECTION_STRING'
    secretRef: 'storage-connection'
  }
]
```

<strong>步驟</strong>:

1. **在 Bicep 中啟用受控識別:**

```bicep
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'myapp'
  identity: {
    type: 'SystemAssigned'  // Add this
  }
  // ... rest of configuration
}
```

2. **授予 Storage 存取權:**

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

3. **更新應用程式程式碼:**

**之前 (連接字串):**
```javascript
const { BlobServiceClient } = require('@azure/storage-blob');

const blobServiceClient = BlobServiceClient.fromConnectionString(
  process.env.STORAGE_CONNECTION_STRING
);
```

**之後 (受控識別):**
```javascript
const { DefaultAzureCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');

const credential = new DefaultAzureCredential();
const blobServiceClient = new BlobServiceClient(
  `https://${process.env.STORAGE_ACCOUNT_NAME}.blob.core.windows.net`,
  credential
);
```

4. **更新環境變數:**

```bicep
env: [
  {
    name: 'STORAGE_ACCOUNT_NAME'
    value: storageAccountName  // Just the name, no secrets!
  }
  // Remove STORAGE_CONNECTION_STRING
]
```

5. **部署與測試:**

```bash
# Redeploy
azd up

# Test that it still works
APP_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail -X POST "$APP_URL/upload"
```

**✅ 成功標準:**
- ✅ 應用程式部署時沒有錯誤
- ✅ Storage 作業正常運作 (上傳、列出、下載)
- ✅ 環境變數中沒有連接字串
- ✅ 可在 Azure 入口網站的「識別」分頁中看到識別

**驗證:**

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

<strong>時間</strong>: 20–30 分鐘

---

### 練習 2：使用使用者指派識別存取多個服務 ⭐⭐⭐ (進階)

<strong>目標</strong>: 建立可由多個 Container Apps 共用的使用者指派識別

<strong>情境</strong>: 您有 3 個微服務，都需要存取相同的 Storage 帳戶和 Key Vault。

<strong>步驟</strong>:

1. **建立使用者指派識別:**

**檔案： `infra/core/identity.bicep`**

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

2. **將角色指派給使用者指派識別:**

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

3. **將身分指派給多個 Container Apps：**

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

4. **應用程式程式碼（所有服務使用相同模式）：**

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

在 Bicep 中，將每個 Container App 的執行階段 `AZURE_CLIENT_ID` 設為 `userIdentity.outputs.clientId`，並將 `STORAGE_ACCOUNT_NAME` 設為您的儲存體名稱。僅指派身分或執行 `azd env set` 並不會設定這些執行階段值。

5. **部署並驗證：**

```bash
azd up

# Test all services can access storage
# Replace with the actual ingress URLs reported for your three services
curl --fail -X POST "$API_GATEWAY_URL/upload"
curl --fail -X POST "$PRODUCT_SERVICE_URL/upload"
curl --fail -X POST "$ORDER_SERVICE_URL/upload"
```

**✅ 成功條件：**
- ✅ 3 個服務共用一個身分
- ✅ 所有服務都能存取 Storage 和 Key Vault
- ✅ 即使刪除一個服務，身分仍會保留
- ✅ 集中管理權限

**使用者指派身分的優點：**
- 只需管理一個身分
- 各服務的權限一致
- 刪除服務後仍會保留
- 更適合複雜的架構

<strong>時間</strong>：30-40 分鐘

---

### 練習 3：實作 Key Vault 秘密輪替 ⭐⭐⭐（進階）

<strong>目標</strong>：將第三方 API 金鑰儲存在 Key Vault，並使用受控識別存取這些金鑰

<strong>情境</strong>：您的應用程式需要呼叫需要 API 金鑰的外部 API（OpenAI、Stripe、SendGrid）。

<strong>步驟</strong>：

1. **建立使用 RBAC 的 Key Vault：**

**檔案：`infra/core/keyvault.bicep`**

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

2. **將秘密儲存在 Key Vault：**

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

3. **擷取秘密的應用程式程式碼：**

**檔案：`src/config.js`**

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

4. **在應用程式中使用秘密：**

**檔案：`src/app.js`**

這個<strong>替換用的應用程式程式碼片段</strong>需要 `npm install openai`、有效的第三方金鑰、可存取的模型，以及您工作專案中的基礎結構。它會直接呼叫 OpenAI，而非 Azure OpenAI 部署。下方的預留位置金鑰無法授權請求。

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

5. **部署並測試：**

```bash
azd up

# Test that API keys work
curl -X POST https://myapp.azurecontainerapps.io/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello AI"}'
```

**✅ 成功條件：**
- ✅ 程式碼或環境變數中沒有 API 金鑰
- ✅ 應用程式會從 Key Vault 擷取金鑰
- ✅ 第三方 API 正常運作
- ✅ 無需變更程式碼即可輪替金鑰

**輪替秘密：**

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

<strong>時間</strong>：25-35 分鐘

---

## 知識檢核

### 1. 驗證模式 ✓

測試您對以下內容的理解：

- [ ] **Q1**：三種主要的驗證模式是什麼？ 
  - **A**：連接字串（舊版）、Key Vault 參考（過渡）、受控識別（最佳）

- [ ] **Q2**：為什麼受控識別比連接字串更好？
  - **A**：程式碼中沒有秘密、自動輪替、完整的稽核軌跡、RBAC 權限

- [ ] **Q3**：什麼時候應該使用使用者指派身分，而不是系統指派身分？
  - **A**：需要在多個資源間共用身分，或身分生命週期獨立於資源生命週期時

**實作驗證：**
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

### 2. RBAC 與權限 ✓

測試您對以下內容的理解：

- [ ] **Q1**：「Storage Blob Data Contributor」的角色 ID 是什麼？
  - **A**：`ba92f5b4-2d11-453d-a403-e96b0029c9fe`

- [ ] **Q2**：「Key Vault Secrets User」提供哪些權限？
  - **A**：唯讀存取秘密（無法建立、更新或刪除）

- [ ] **Q3**：如何授予 Container App 存取 Azure SQL 的權限？
  - **A**：設定 Microsoft Entra 驗證，將身分建立為資料庫使用者，並授予必要的 SQL 權限。「SQL DB Contributor」只能管理 Azure 資源，不能授權查詢。

**實作驗證：**
```bash
# Find specific role
az role definition list --name "Storage Blob Data Contributor"

# Check what roles are assigned to your identity
PRINCIPAL_ID=$(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv)
az role assignment list --assignee $PRINCIPAL_ID --output table
```

---

### 3. Key Vault 整合 ✓

測試您對以下內容的理解：

- [ ] **Q1**：如何為 Key Vault 啟用 RBAC，而非使用存取原則？
  - **A**：在 Bicep 中設定 `enableRbacAuthorization: true`

- [ ] **Q2**：哪個 Azure SDK 程式庫負責處理受控識別驗證？
  - **A**：`@azure/identity` 與 `DefaultAzureCredential` 類別

- [ ] **Q3**：Key Vault 秘密會在快取中保留多久？
  - **A**：視應用程式而定；請自行實作快取策略

**實作驗證：**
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

## 安全性最佳做法

### ✅ 請務必：

1. <strong>在正式環境中一律使用受控識別</strong>
   ```bicep
   identity: {
     type: 'SystemAssigned'
   }
   ```

2. **使用最低權限的 RBAC 角色**
   - 盡可能使用「Reader」角色
   - 除非必要，否則避免使用「Owner」或「Contributor」

3. **將第三方金鑰儲存在 Key Vault**
   ```javascript
   const apiKey = await secretClient.getSecret('ThirdPartyApiKey');
   ```

4. <strong>啟用稽核記錄</strong>（部分資源程式碼片段；請與您的保存庫和工作區宣告合併）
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

5. **為開發／預備／正式環境使用不同的身分**
   ```bash
   azd env new dev
   azd env new staging
   azd env new prod
   ```

6. <strong>定期輪替秘密</strong>
   - 為 Key Vault 秘密設定到期日
   - 使用 Azure Functions 自動執行輪替

### ❌ 請勿：

1. <strong>絕不要將秘密寫死在程式碼中</strong>
   ```javascript
   // ❌ BAD
   const apiKey = "sk-proj-xxxxxxxxxxxxx";
   ```

2. <strong>不要在正式環境中使用連接字串</strong>
   ```javascript
   // ❌ BAD
   BlobServiceClient.fromConnectionString(process.env.STORAGE_CONNECTION_STRING)
   ```

3. <strong>不要授予過多權限</strong>
   ```bicep
   // ❌ BAD - too much access
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '8e3af657-a8ff-443c-a75c-2fe8c4bcb635')
   
   // ✅ GOOD - least privilege
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '2a2b9908-6ea1-4ae2-8e65-a410df84e7d1')
   ```

4. <strong>不要記錄秘密</strong>
   ```javascript
   // ❌ BAD
   console.log('API Key:', apiKey);
   
   // ✅ GOOD
   console.log('API Key retrieved successfully');
   ```

5. <strong>不要在不同環境間共用正式環境身分</strong>
   ```bicep
   // ❌ BAD - same identity for dev and prod
   // ✅ GOOD - separate identities per environment
   ```

---

## 疑難排解指南

### 問題：「未經授權」而無法存取 Azure Storage

**症狀：**
```
Error: Unauthorized (403)
AuthorizationPermissionMismatch: This request is not authorized to perform this operation
```

**診斷：**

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

**解決方案：**

1. **授予正確的 RBAC 角色：**
```bash
STORAGE_ID=$(az storage account show --name mystorageaccount --resource-group rg-myapp --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Storage Blob Data Contributor" \
  --scope $STORAGE_ID
```

2. **等待變更傳播（可能需要 5-10 分鐘）：**
```bash
# Check role assignment status
az role assignment list --assignee $PRINCIPAL_ID --scope $STORAGE_ID
```

3. **確認應用程式程式碼使用正確的認證：**
```javascript
// Make sure you're using DefaultAzureCredential
const credential = new DefaultAzureCredential();
```

---

### 問題：Key Vault 存取遭拒

**症狀：**
```
Error: Forbidden (403)
The user, group or application does not have secrets get permission
```

**診斷：**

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

**解決方案：**

1. **在 Key Vault 上啟用 RBAC：**
```bash
az keyvault update \
  --name $KV_NAME \
  --enable-rbac-authorization true
```

2. **授予 Key Vault Secrets User 角色：**
```bash
KV_ID=$(az keyvault show --name $KV_NAME --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Key Vault Secrets User" \
  --scope $KV_ID
```

---

### 問題：DefaultAzureCredential 在本機失敗

**症狀：**
```
Error: DefaultAzureCredential failed to retrieve a token
CredentialUnavailableError: No credential available
```

**診斷：**

```bash
# Check if you're logged in
az account show

# Check Azure CLI authentication
az ad signed-in-user show
```

**解決方案：**

1. **登入 Azure CLI：**
```bash
az login
```

2. **設定 Azure 訂用帳戶：**
```bash
az account set --subscription "Your Subscription Name"
```

3. **在本機開發時，使用環境變數：**
```bash
export AZURE_TENANT_ID="your-tenant-id"
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
```

4. **或在本機使用不同的認證：**
```javascript
const { DefaultAzureCredential, AzureCliCredential } = require('@azure/identity');

// Use AzureCliCredential for local dev
const credential = process.env.NODE_ENV === 'production' 
  ? new DefaultAzureCredential()
  : new AzureCliCredential();
```

---

### 問題：角色指派需要很長時間才會生效

**症狀：**
- 角色已成功指派
- 仍然收到 403 錯誤
- 存取不穩定（有時可用，有時不可用）

**說明：**
Azure RBAC 變更可能需要 5-10 分鐘才能在全球傳播。

**解決方案：**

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

## 費用考量

### 受控識別費用

| 資源 | 費用 |
|----------|------|
| <strong>受控識別</strong> | 🆓 <strong>免費</strong> - 不收費 |
| **RBAC 角色指派** | 🆓 <strong>免費</strong> - 不收費 |
| **Microsoft Entra ID 權杖要求** | 🆓 <strong>免費</strong> - 已包含 |
| **Key Vault 作業** | 每 10,000 次作業 $0.03 |
| **Key Vault 秘密儲存** | 請查閱目前定價；不要假設每個秘密都會產生每月儲存費用 |

**受控識別可透過以下方式節省費用：**
- ✅ 消除服務對服務驗證所需的 Key Vault 作業
- ✅ 減少安全性事件（不會外洩認證）
- ✅ 降低營運負擔（無須手動輪替）

應用程式要求數量不等於 Key Vault 作業數量：快取與輪替模式會決定讀取秘密的費用。身分不會免除運算／儲存費用。請查閱[Key Vault 定價](https://azure.microsoft.com/pricing/details/key-vault/)及 Azure 定價計算機，確認您所在區域的費用；不要只根據要求數量推算每月節省金額。

---

## 深入了解

### 官方文件
- [Azure 受控識別](https://learn.microsoft.com/entra/identity/managed-identities-azure-resources/overview)
- [Azure RBAC](https://learn.microsoft.com/azure/role-based-access-control/overview)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/overview)
- [DefaultAzureCredential](https://learn.microsoft.com/dotnet/api/azure.identity.defaultazurecredential)

### SDK 文件
- [@azure/identity (Node.js)](https://www.npmjs.com/package/@azure/identity)
- [Azure.Identity (C#)](https://www.nuget.org/packages/Azure.Identity/)
- [azure-identity (Python)](https://pypi.org/project/azure-identity/)

### 本課程的後續步驟
- ← 上一篇：[組態管理](configuration.md)
- → 下一篇：[基礎結構即程式碼](../chapter-04-infrastructure/README.md)
- 🏠 [課程首頁](../../README.md)

### 相關範例
- [Microsoft Foundry Models 聊天範例](../../../../examples/azure-openai-chat) - 使用受控識別存取 Microsoft Foundry Models
- [微服務範例](../../../../examples/microservices) - 多服務驗證模式

---

## 摘要

**您已學會：**
- ✅ 三種驗證模式（連接字串、Key Vault、受控識別）
- ✅ 如何在 AZD 中啟用及設定受控識別
- ✅ Azure 服務的 RBAC 角色指派
- ✅ 使用 Key Vault 整合第三方秘密
- ✅ 使用者指派與系統指派身分
- ✅ 安全性最佳做法與疑難排解

**重點摘要：**
1. <strong>在正式環境中一律使用受控識別</strong> - 不使用秘密、自動輪替
2. **使用最低權限的 RBAC 角色** - 僅授予必要的權限
3. **將第三方金鑰儲存在 Key Vault** - 集中管理秘密
4. <strong>每個環境使用不同身分</strong> - 隔離開發、預備與正式環境
5. <strong>啟用稽核記錄</strong> - 追蹤誰存取了哪些內容

**後續步驟：**
1. 完成本篇上述實作練習
2. 將現有應用程式從連接字串遷移至受控識別
3. 回顧初學者部署流程：[第一個專案](../chapter-01-foundation/first-project.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->