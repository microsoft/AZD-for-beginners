# 驗證模式與受控識別

⏱️ <strong>預計時間</strong>: 閱讀約需 45–60 分鐘；整合練習請預留額外時間 | 💰 <strong>成本影響</strong>: 識別/RBAC 均免費；已部署的運算、儲存和 Key Vault 資源則會收費 | ⭐ <strong>難度</strong>: 中級

> 審閱基準 `azd 1.37.2` (2026 年 11 月)。本課包含 **示範用整合程式碼片段，並非可完整下載使用的 `secure-app` 範本**. 部署前，請建立所述檔案、提供相符的基礎結構，並取代佔位符。審閱期間沒有佈建任何 Azure 資源。

**📚 學習路徑:**
- ← 上一課： [組態管理](configuration.md) - 管理環境變數和密碼
- 🎯 <strong>目前位置</strong>: 驗證與安全性 (受控識別、Key Vault、安全模式)
- → 下一課： [基礎結構即程式碼](../chapter-04-infrastructure/README.md) - 佈建和部署資源
- 🏠 [課程首頁](../../README.md)

---

## 你將學到甚麼

完成本課後，你將能夠：
- 了解 Azure 驗證模式 (金鑰、連接字串、受控識別)
- 實作 <strong>受控識別</strong> 以實現無密碼驗證
- 使用 **Azure Key Vault** 整合來保護密碼
- 為 AZD 部署設定 **角色型存取控制 (RBAC)** 設定
- 在 Container Apps 和 Azure 服務中套用安全性最佳做法
- 從以金鑰為基礎的驗證遷移至以識別為基礎的驗證

## 受控識別為何重要

### 問題：傳統驗證方式

**使用受控識別之前:**
```javascript
// ❌ SECURITY RISK: Hardcoded secrets in code
const connectionString = "Server=mydb.database.windows.net;User=admin;Password=P@ssw0rd123";
const storageKey = "xK7mN9pQ2wR5tY8uI0oP3aS6dF1gH4jK...";
const cosmosKey = "C2x7B9n4M1p8Q5w3E6r0T2y5U8i1O4p7...";
```

**問題:**
- 🔴 <strong>密碼外洩</strong> 出現在程式碼、組態檔和環境變數中
- 🔴 <strong>輪替認證</strong> 需要修改程式碼並重新部署
- 🔴 <strong>稽核困難</strong> - 誰在何時存取了甚麼？
- 🔴 <strong>四散各處</strong> - 密碼散落在多個系統中
- 🔴 <strong>合規風險</strong> - 未能通過安全性稽核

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
- ✅ <strong>零密碼</strong> 程式碼或組態中不含密碼
- ✅ <strong>自動輪替</strong> - 由 Azure 處理
- ✅ <strong>完整稽核記錄</strong> 記錄於 Microsoft Entra ID 日誌
- ✅ <strong>集中式安全管理</strong> - 在 Azure 入口網站中管理
- ✅ <strong>符合合規要求</strong> - 符合安全標準

<strong>比喻</strong>: 傳統驗證就像隨身帶着多把實體鑰匙，分別用來開不同的門。受控識別則像一張安全通行證，會根據你的身分自動授予存取權；毋須擔心遺失、複製或輪替鑰匙。

---

## 架構概覽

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

### 受控識別類型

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
| <strong>生命週期</strong> | 與資源綁定 | 獨立 |
| <strong>建立方式</strong> | 隨資源自動建立 | 手動建立 |
| <strong>刪除方式</strong> | 隨資源一併刪除 | 資源刪除後仍會保留 |
| <strong>共用方式</strong> | 只供一個資源使用 | 供多個資源使用 |
| <strong>使用案例</strong> | 簡單情境 | 涉及多個資源的複雜情境 |
| <strong>範本選擇</strong> | 在基礎結構中定義 | 在基礎結構中定義 |

---

## 先決條件

### 所需工具

你應已在之前的課程中安裝以下工具：

```bash
# Verify Azure Developer CLI
azd version
# ✅ Expected: azd version 1.0.0 or higher

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher
```

### Azure 要求

- 有效的 Azure 訂用帳戶
- 具備以下權限：
  - 建立受控識別
  - 指派 RBAC 角色
  - 建立 Key Vault 資源
  - 部署 Container Apps

### 先備知識

你應已完成：
- [安裝指南](../chapter-01-foundation/installation.md) - 設定 AZD
- [AZD 基礎知識](../chapter-01-foundation/azd-basics.md) - 核心概念
- [組態管理](configuration.md) - 環境變數

---

## 第 1 課：了解驗證模式

### 模式 1：連接字串 (舊有方式 - 避免使用)

**運作方式:**
```bash
# Connection string contains credentials
STORAGE_CONNECTION_STRING="DefaultEndpointsProtocol=https;AccountName=myaccount;AccountKey=xK7mN9pQ2wR5..."
COSMOS_CONNECTION_STRING="AccountEndpoint=https://myaccount.documents.azure.com:443/;AccountKey=C2x7..."
SQL_CONNECTION_STRING="Server=myserver.database.windows.net;User=admin;Password=P@ssw0rd..."
```

**問題:**
- ❌ 密碼會顯示在環境變數中
- ❌ 會記錄在部署系統中
- ❌ 難以輪替
- ❌ 沒有存取稽核記錄

**適用時機:** 目標服務要求使用以金鑰為基礎的驗證時。若服務支援識別驗證，請優先採用；否則，請安全地儲存金鑰並定期輪替，包括在正式環境中。

---

### 模式 2：Key Vault 參照 (較佳)

**運作方式:**
**Bicep 部分程式碼片段:** 所需的保存庫欄位、Container App 識別，以及其 `configuration.secrets` 項目都未有提供。 `secretRef` 會指定一個 Container App 密碼；它本身 <strong>並不是</strong> Key Vault URI。若要使用 Key Vault，請使用 `keyVaultUrl` 和經授權的 `identity`.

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
- ✅ 密碼安全地儲存在 Key Vault
- ✅ 集中管理密碼
- ✅ 無須修改程式碼即可輪替

**限制:**
- ⚠️ 仍然使用金鑰/密碼
- ⚠️ 需要管理 Key Vault 存取權

**適用時機:** 從連接字串過渡至受控識別的中間步驟。

---

### 模式 3：受控識別 (最佳做法)

**運作方式:**
**部分 Bicep 程式碼:** 將識別區塊合併至完整的 Container App，並提供 `storageAccount` 和角色定義。角色指派亦需要確定性的 `name`.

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
- ✅ 程式碼中零密碼/組態
- ✅ 自動輪替認證
- ✅ 完整稽核記錄
- ✅ 以 RBAC 為基礎的權限
- ✅ 符合合規要求

**適用時機:** 建議用於在 Azure 上執行、並存取支援 Microsoft Entra 驗證服務的應用程式。

---

### 模式 4：服務主體 (CI/CD 與自動化)

受控識別是最佳做法 *適用於在 Azure 內執行的資源*. 但如果程式在 **Azure** 之外執行，例如建置代理程式上的 CI/CD 管道，或無法使用互動式登入的手提電腦指令碼，該怎麼辦？這時就需要 <strong>服務主體</strong> 這是一種非人員識別，擁有自己的認證，供自動化程序用來登入。

**運作方式:**

建立一個範圍限定至資源群組的服務主體 (最低權限):

```bash
az ad sp create-for-rbac \
  --name "myapp-cicd" \
  --role contributor \
  --scopes "/subscriptions/<sub-id>/resourceGroups/<rg-name>"
```

這會輸出用戶端識別碼、用戶端密碼和租用戶識別碼。azd 可以使用這些資料進行非互動式登入：

```bash
azd auth login \
  --client-id "<appId>" \
  --client-secret "<password>" \
  --tenant-id "<tenant>"
```

**優先使用聯合認證 (OIDC) 而非密碼.** 不要使用長期有效的用戶端密碼；請設定聯合認證，讓管道交換短效權杖，從而避免密碼外洩或需要輪替：

```bash
azd auth login \
  --client-id "<appId>" \
  --federated-credential-provider "github" \
  --tenant-id "<tenant>"
```

> `azd pipeline config` 會自動為你完成設定。請參閱 CI/中的 CD 操作指南 [第 8 章](../chapter-08-production/production-ai-practices.md).

**優點:**
- ✅ 可在 Azure 以外使用 (建置代理程式、本地部署環境、其他雲端)
- ✅ 可透過一個角色，將範圍限定至單一資源群組
- ✅ 聯合 (OIDC) 變體無須儲存密碼

**取捨:**
- ⚠️ 以密碼為基礎的變體需要妥善儲存和輪替
- ⚠️ 一旦密碼外洩，攻擊者便可執行該 SP 有權執行的操作，因此請將範圍收緊

**適用時機:** CI/CD 管道和無法使用受控識別的自動化程序。請務必優先選用 **聯合/OIDC** 變體，而非用戶端密碼；若工作負載在 Azure 內執行，則應優先使用受控識別。

**安全地儲存認證:**
- 絕不要提交密碼，請使用管道的密碼儲存區 (GitHub Actions 密碼、Azure DevOps 變數群組 / Key Vault).
- 將 SP 的範圍限定至所需的最小角色和資源群組。
- 設定到期日並輪替，或使用 OIDC 完全移除密碼。

---

## 第 2 課：使用 AZD 實作受控識別

### 逐步實作

以下程式碼片段示範如何在 Container App 專案中整合受控識別。這些內容 <strong>並非可複製後直接執行的入門範本</strong>: 此處未有完整提供 Storage 模組、受控環境/登錄基礎結構、Dockerfile 和參數檔。請從可正常運作的 Container Apps 範本開始，合併這些模式，並保留其登錄組態和服務標籤。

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

### 6. 部署及測試

只有在 <strong>完成</strong> 缺少的基礎結構、Dockerfile 和相符的 `main.parameters.json` 之後，才可在自己的專案中執行這些命令。使用 `azd auth login`登入 azd；稍後進行 Azure CLI 檢查時，請另外使用 `az login` 登入。這些端點僅供示範用途，公開使用前必須設定適當的存取控制。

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

**測試 Blob 上載:**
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

## 常用 Azure RBAC 角色

### 受控識別的內建角色識別碼

| 服務 | 角色名稱 | 角色識別碼 | 權限 |
|---------|-----------|---------|-------------|
| **Storage** | Storage Blob Data Reader | `2a2b9908-6ea1-4ae2-8e65-a410df84e7d1` | 讀取 Blob 和容器 |
| **Storage** | Storage Blob Data Contributor | `ba92f5b4-2d11-453d-a403-e96b0029c9fe` | 讀取、寫入和刪除 Blob |
| **Storage** | Storage Queue Data Contributor | `974c5e8b-45b9-4653-ba55-5f855dd0fb88` | 讀取、寫入和刪除佇列/訊息 |
| **Key Vault** | Key Vault Secrets User | `4633458b-17de-408a-b874-0445c86b69e6` | 讀取密碼 |
| **Key Vault** | Key Vault Secrets Officer | `b86a8fe4-44ce-4948-aee5-eccb2c155cd7` | 讀取、寫入和刪除密碼 |
| **Cosmos DB** | Cosmos DB Built-in Data Reader | `00000000-0000-0000-0000-000000000001` | 讀取 Cosmos DB 資料 |
| **Cosmos DB** | Cosmos DB Built-in Data Contributor | `00000000-0000-0000-0000-000000000002` | 讀取和寫入 Cosmos DB 資料 |
| **SQL Database** | SQL DB Contributor | `9b7fa17d-e63e-47b0-bb0a-15c516ac86ec` | 管理資料庫資源；不會授予 SQL 資料存取權 |
| **Service Bus** | Azure Service Bus Data Owner | `090c5cfd-751d-490a-894a-3ce6f1109419` | 傳送、接收和管理訊息 |

### 如何尋找角色識別碼

以上兩個 Cosmos DB for NoSQL 識別碼屬於 **原生 Cosmos 資料平面角色定義**, 而非 Azure RBAC 訂用帳戶角色識別碼。請使用 `az cosmosdb sql role assignment create` (或 `Microsoft.DocumentDB/databaseAccounts/sqlRoleAssignments`)指派，而非使用 `az role assignment create`。SQL 資料存取需要 Entra 資料庫使用者和 SQL 權限。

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

**三項練習的整合先決條件:** 自己的專案中須有可正常運作的 Container App 範本、相符的 Bicep 資源、Azure CLI/azd 登入，以及指派所需角色的權限。這些是引導式調整練習，並非可獨立使用的本機入門範本；請將範例資源名稱換成已部署資源的名稱。

### 練習 1：為現有應用程式啟用受控識別 ⭐⭐ (中等)

<strong>目標</strong>: 在現有 Container App 部署中加入受控識別

<strong>情境</strong>: 你有一個使用連接字串的 Container App。請將其改為使用受控識別。

<strong>起始狀態</strong>: Container App 使用以下組態：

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

5. **部署並測試:**

```bash
# Redeploy
azd up

# Test that it still works
APP_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail -X POST "$APP_URL/upload"
```

**✅ 成功準則:**
- ✅ 應用程式部署成功，沒有錯誤
- ✅ Storage 操作正常 (上載、列出、下載)
- ✅ 環境變數中沒有連接字串
- ✅ 在 Azure 入口網站的「識別」頁面中可看到識別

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

<strong>目標</strong>: 建立可供多個 Container Apps 共用的使用者指派識別

<strong>情境</strong>: 你有 3 個微服務，都需要存取同一個 Storage 帳戶和 Key Vault。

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

3. **為多個 Container Apps 指派身分識別：**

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

4. **應用程式程式碼（所有服務都使用相同模式）：**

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

在 Bicep 中，將每個 Container App 的執行階段 `AZURE_CLIENT_ID` 設為 `userIdentity.outputs.clientId`，並將 `STORAGE_ACCOUNT_NAME` 設為你的儲存體名稱。僅指派身分識別或執行 `azd env set` 並不會設定這些執行階段值。

5. **部署並驗證：**

```bash
azd up

# Test all services can access storage
# Replace with the actual ingress URLs reported for your three services
curl --fail -X POST "$API_GATEWAY_URL/upload"
curl --fail -X POST "$PRODUCT_SERVICE_URL/upload"
curl --fail -X POST "$ORDER_SERVICE_URL/upload"
```

**✅ 成功準則：**
- ✅ 一個身分識別由 3 個服務共用
- ✅ 所有服務都可以存取 Storage 和 Key Vault
- ✅ 即使刪除一個服務，身分識別仍會保留
- ✅ 集中管理權限

**使用者指派身分識別的優點：**
- 只需管理一個身分識別
- 各服務的權限一致
- 刪除服務後仍會保留
- 更適合複雜架構

<strong>所需時間</strong>：30-40 分鐘

---

### 練習 3：實作 Key Vault 密碼輪替 ⭐⭐⭐（進階）

<strong>目標</strong>：將第三方 API 金鑰儲存在 Key Vault，並使用受控身分識別存取

<strong>情境</strong>：你的應用程式需要呼叫需要 API 金鑰的外部 API（OpenAI、Stripe、SendGrid）。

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

2. **在 Key Vault 儲存密碼：**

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

3. **用於擷取密碼的應用程式程式碼：**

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

4. **在應用程式中使用密碼：**

**檔案：`src/app.js`**

此<strong>替換用應用程式片段</strong>需要 `npm install openai`、有效的第三方金鑰、可存取的模型，以及你正在使用的專案中的基礎結構。它會直接呼叫 OpenAI，而非 Azure OpenAI 部署。以下的佔位金鑰無法授權要求。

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

**✅ 成功準則：**
- ✅ 程式碼或環境變數中沒有 API 金鑰
- ✅ 應用程式會從 Key Vault 擷取金鑰
- ✅ 第三方 API 正常運作
- ✅ 無需變更程式碼即可輪替金鑰

**輪替密碼：**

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

<strong>所需時間</strong>：25-35 分鐘

---

## 知識檢核

### 1. 驗證模式 ✓

測試你是否理解：

- [ ] **Q1**：三種主要的驗證模式是甚麼？
  - **A**：連接字串（舊有方式）、Key Vault 參考（過渡方式）、受控身分識別（最佳方式）

- [ ] **Q2**：為甚麼受控身分識別比連接字串好？
  - **A**：程式碼中沒有密碼、自動輪替、完整稽核記錄、RBAC 權限

- [ ] **Q3**：甚麼情況下會使用使用者指派身分識別，而非系統指派身分識別？
  - **A**：當多個資源需要共用身分識別，或身分識別生命週期獨立於資源生命週期時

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

### 2. RBAC 和權限 ✓

測試你是否理解：

- [ ] **Q1**：「Storage Blob Data Contributor」的角色 ID 是甚麼？
  - **A**：`ba92f5b4-2d11-453d-a403-e96b0029c9fe`

- [ ] **Q2**：「Key Vault Secrets User」提供甚麼權限？
  - **A**：唯讀存取密碼（無法建立、更新或刪除）

- [ ] **Q3**：如何授予 Container App 存取 Azure SQL 的權限？
  - **A**：設定 Microsoft Entra 驗證，將身分識別建立為資料庫使用者，並授予所需的 SQL 權限。「SQL DB Contributor」只負責管理 Azure 資源；它不會授權查詢。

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

測試你是否理解：

- [ ] **Q1**：如何為 Key Vault 啟用 RBAC，而非使用存取原則？
  - **A**：在 Bicep 中設定 `enableRbacAuthorization: true`

- [ ] **Q2**：哪個 Azure SDK 程式庫負責處理受控身分識別驗證？
  - **A**：`@azure/identity`，搭配 `DefaultAzureCredential` 類別

- [ ] **Q3**：Key Vault 密碼會在快取中保留多久？
  - **A**：視乎應用程式而定；請自行實作快取策略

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

### ✅ 應該：

1. <strong>在生產環境中一律使用受控身分識別</strong>
   ```bicep
   identity: {
     type: 'SystemAssigned'
   }
   ```

2. **使用最低權限 RBAC 角色**
   - 盡可能使用「Reader」角色
   - 除非必要，否則避免使用「Owner」或「Contributor」

3. **將第三方金鑰儲存在 Key Vault**
   ```javascript
   const apiKey = await secretClient.getSecret('ThirdPartyApiKey');
   ```

4. <strong>啟用稽核記錄</strong>（部分資源片段；請與你的保存庫和工作區宣告合併）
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

5. **為開發／預備／生產環境使用不同的身分識別**
   ```bash
   azd env new dev
   azd env new staging
   azd env new prod
   ```

6. <strong>定期輪替密碼</strong>
   - 為 Key Vault 密碼設定到期日
   - 使用 Azure Functions 自動執行輪替

### ❌ 不應該：

1. <strong>絕不將密碼硬編碼</strong>
   ```javascript
   // ❌ BAD
   const apiKey = "sk-proj-xxxxxxxxxxxxx";
   ```

2. <strong>不要在生產環境中使用連接字串</strong>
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

4. <strong>不要記錄密碼</strong>
   ```javascript
   // ❌ BAD
   console.log('API Key:', apiKey);
   
   // ✅ GOOD
   console.log('API Key retrieved successfully');
   ```

5. <strong>不要在不同環境之間共用生產環境身分識別</strong>
   ```bicep
   // ❌ BAD - same identity for dev and prod
   // ✅ GOOD - separate identities per environment
   ```

---

## 疑難排解指南

### 問題：「未獲授權」而無法存取 Azure Storage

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

2. **等待權限傳播（可能需要 5-10 分鐘）：**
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

1. **在 Key Vault 啟用 RBAC：**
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

4. **或者在本機使用不同的認證：**
```javascript
const { DefaultAzureCredential, AzureCliCredential } = require('@azure/identity');

// Use AzureCliCredential for local dev
const credential = process.env.NODE_ENV === 'production' 
  ? new DefaultAzureCredential()
  : new AzureCliCredential();
```

---

### 問題：角色指派需要很長時間才能傳播

**症狀：**
- 角色已成功指派
- 仍然收到 403 錯誤
- 間歇性存取（有時正常，有時失敗）

**說明：**
Azure RBAC 變更可能需要 5-10 分鐘才會在全球傳播。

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

## 成本考量

### 受控身分識別成本

| 資源 | 成本 |
|----------|------|
| <strong>受控身分識別</strong> | 🆓 <strong>免費</strong> - 不收費 |
| **RBAC 角色指派** | 🆓 <strong>免費</strong> - 不收費 |
| **Microsoft Entra ID 權杖要求** | 🆓 <strong>免費</strong> - 已包含 |
| **Key Vault 作業** | 每 10,000 次作業 $0.03 |
| **Key Vault 密碼儲存** | 請查看目前價格；不要假設每個密碼都會收取月費儲存費 |

**受控身分識別可透過以下方式節省成本：**
- ✅ 免除服務對服務驗證所需的 Key Vault 作業
- ✅ 減少安全事故（不會洩漏認證）
- ✅ 減少營運開支（無需手動輪替）

應用程式要求次數不等於 Key Vault 作業次數：密碼讀取成本取決於快取和輪替模式。身分識別不會免除計算／儲存體費用。請查看 [Key Vault 價格](https://azure.microsoft.com/pricing/details/key-vault/) 和 Azure 定價計算器，以查詢你所在區域的價格，而不要單憑要求次數推算每月節省金額。

---

## 了解更多

### 官方文件
- [Azure Managed Identity](https://learn.microsoft.com/entra/identity/managed-identities-azure-resources/overview)
- [Azure RBAC](https://learn.microsoft.com/azure/role-based-access-control/overview)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/overview)
- [DefaultAzureCredential](https://learn.microsoft.com/dotnet/api/azure.identity.defaultazurecredential)

### SDK 文件
- [@azure/identity (Node.js)](https://www.npmjs.com/package/@azure/identity)
- [Azure.Identity (C#)](https://www.nuget.org/packages/Azure.Identity/)
- [azure-identity (Python)](https://pypi.org/project/azure-identity/)

### 本課程的下一步
- ← 上一節：[組態管理](configuration.md)
- → 下一節：[基礎結構即程式碼](../chapter-04-infrastructure/README.md)
- 🏠 [課程首頁](../../README.md)

### 相關範例
- [Microsoft Foundry Models 聊天範例](../../../../examples/azure-openai-chat) - 使用受控身分識別存取 Microsoft Foundry Models
- [微服務範例](../../../../examples/microservices) - 多服務驗證模式

---

## 摘要

**你已學會：**
- ✅ 三種驗證模式（連接字串、Key Vault、受控身分識別）
- ✅ 如何在 AZD 中啟用和設定受控身分識別
- ✅ Azure 服務的 RBAC 角色指派
- ✅ 使用 Key Vault 整合第三方密碼
- ✅ 使用者指派與系統指派身分識別
- ✅ 安全性最佳做法和疑難排解

**重點：**
1. <strong>在生產環境中一律使用受控身分識別</strong> - 零密碼、自動輪替
2. **使用最低權限 RBAC 角色** - 只授予所需權限
3. **將第三方金鑰儲存在 Key Vault** - 集中管理密碼
4. <strong>為每個環境使用獨立身分識別</strong> - 隔離開發、預備和生產環境
5. <strong>啟用稽核記錄</strong> - 追蹤誰存取了甚麼

**下一步：**
1. 完成以上實作練習
2. 將現有應用程式從連接字串遷移至受控身分識別
3. 重溫初學者部署流程：[第一個專案](../chapter-01-foundation/first-project.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->