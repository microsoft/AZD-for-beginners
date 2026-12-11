# 身份验证模式与托管标识

⏱️ <strong>预计时间</strong>: 阅读需 45–60 分钟；整合练习需额外预留时间 | 💰 <strong>成本影响</strong>: 标识/RBAC 免费；已部署的计算、存储和 Key Vault 会产生费用 | ⭐ <strong>复杂度</strong>: 中级

> 审核所依据的版本： `azd 1.37.2` (2026 年 11 月)。本课程包含 **用于说明的集成片段，而非完整可下载的 `secure-app` 模板**. 部署前，请创建所引用的文件、提供相应的基础设施并替换占位符。审核期间未预配任何 Azure 资源。

**📚 学习路径:**
- ← 上一课： [配置管理](configuration.md) - 管理环境变量和机密
- 🎯 <strong>当前位置</strong>: 身份验证与安全 (托管标识、Key Vault、安全模式)
- → 下一课： [基础设施即代码](../chapter-04-infrastructure/README.md) - 预配和部署资源
- 🏠 [课程首页](../../README.md)

---

## 学习内容

完成本课程后，你将能够：
- 了解 Azure 身份验证模式 (密钥、连接字符串、托管标识)
- 实现 <strong>托管标识</strong> 以进行无密码身份验证
- 通过集成 **Azure Key Vault** 来保护机密
- 配置 **基于角色的访问控制 (RBAC)** 以用于 AZD 部署
- 在 Container Apps 和 Azure 服务中应用安全最佳实践
- 从基于密钥的身份验证迁移到基于标识的身份验证

## 为什么托管标识很重要

### 问题：传统身份验证

**使用托管标识之前:**
```javascript
// ❌ SECURITY RISK: Hardcoded secrets in code
const connectionString = "Server=mydb.database.windows.net;User=admin;Password=P@ssw0rd123";
const storageKey = "xK7mN9pQ2wR5tY8uI0oP3aS6dF1gH4jK...";
const cosmosKey = "C2x7B9n4M1p8Q5w3E6r0T2y5U8i1O4p7...";
```

**问题:**
- 🔴 <strong>机密暴露</strong> 在代码、配置文件和环境变量中
- 🔴 <strong>凭据轮换</strong> 需要修改代码并重新部署
- 🔴 <strong>审计困难</strong> - 谁在何时访问了什么？
- 🔴 <strong>分散蔓延</strong> - 机密散落在多个系统中
- 🔴 <strong>合规风险</strong> - 无法通过安全审计

### 解决方案：托管标识

**使用托管标识之后:**
```javascript
// ✅ SECURE: No secrets in code
const credential = new DefaultAzureCredential();
const client = new BlobServiceClient(
  "https://mystorageaccount.blob.core.windows.net",
  credential  // Azure automatically handles authentication
);
```

**优势:**
- ✅ <strong>零机密</strong> 存在于代码或配置中
- ✅ <strong>自动轮换</strong> - 由 Azure 处理
- ✅ <strong>完整审计跟踪</strong> 记录在 Microsoft Entra ID 日志中
- ✅ <strong>集中式安全管理</strong> - 在 Azure Portal 中管理
- ✅ <strong>满足合规要求</strong> - 符合安全标准

<strong>类比</strong>: 传统身份验证就像为不同的门携带多把实体钥匙。托管标识则像一张根据你的身份自动授予访问权限的安全证卡，无需担心钥匙丢失、被复制或需要轮换。

---

## 架构概览

### 使用托管标识的身份验证流程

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

### 托管标识的类型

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

| 特性 | 系统分配 | 用户分配 |
|---------|----------------|---------------|
| <strong>生命周期</strong> | 与资源绑定 | 独立 |
| <strong>创建</strong> | 随资源自动创建 | 手动创建 |
| <strong>删除</strong> | 随资源删除 | 资源删除后仍保留 |
| <strong>共享</strong> | 仅限一个资源 | 多个资源 |
| <strong>使用场景</strong> | 简单场景 | 复杂的多资源场景 |
| <strong>模板选择</strong> | 在基础设施中定义 | 在基础设施中定义 |

---

## 先决条件

### 所需工具

你应已在之前的课程中安装了以下工具：

```bash
# Verify Azure Developer CLI
azd version
# ✅ Expected: azd version 1.0.0 or higher

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher
```

### Azure 要求

- 有效的 Azure 订阅
- 具备以下操作权限：
  - 创建托管标识
  - 分配 RBAC 角色
  - 创建 Key Vault 资源
  - 部署 Container Apps

### 知识先决条件

你应已完成：
- [安装指南](../chapter-01-foundation/installation.md) - AZD 设置
- [AZD 基础](../chapter-01-foundation/azd-basics.md) - 核心概念
- [配置管理](configuration.md) - 环境变量

---

## 第 1 课：了解身份验证模式

### 模式 1：连接字符串 (旧方式 - 应避免)

**工作原理:**
```bash
# Connection string contains credentials
STORAGE_CONNECTION_STRING="DefaultEndpointsProtocol=https;AccountName=myaccount;AccountKey=xK7mN9pQ2wR5..."
COSMOS_CONNECTION_STRING="AccountEndpoint=https://myaccount.documents.azure.com:443/;AccountKey=C2x7..."
SQL_CONNECTION_STRING="Server=myserver.database.windows.net;User=admin;Password=P@ssw0rd..."
```

**问题:**
- ❌ 机密在环境变量中可见
- ❌ 会被记录在部署系统中
- ❌ 难以轮换
- ❌ 没有访问审计跟踪

**适用场景:** 目标服务要求基于密钥的身份验证时使用。服务支持时优先使用标识；否则应安全存储并轮换密钥，生产环境也不例外。

---

### 模式 2：Key Vault 引用 (更佳)

**工作原理:**
**不完整的 Bicep 片段:** 省略了保管库必填字段、Container App 标识及其 `configuration.secrets` 条目。 `secretRef` 指定一个 Container App 机密的名称；它 <strong>本身不是</strong> Key Vault URI。若要使用 Key Vault，请使用 `keyVaultUrl` 和获得授权的以下标识来定义该命名机密： `identity`.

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

**优势:**
- ✅ 机密安全存储在 Key Vault 中
- ✅ 集中管理机密
- ✅ 无需修改代码即可轮换

**局限:**
- ⚠️ 仍在使用密钥/密码
- ⚠️ 需要管理 Key Vault 访问权限

**适用场景:** 从连接字符串迁移到托管标识的过渡步骤。

---

### 模式 3：托管标识 (最佳实践)

**工作原理:**
**不完整的 Bicep:** 将标识块合并到完整的 Container App 中，并提供 `storageAccount` 和角色定义。角色分配还需要一个确定性的 `name`.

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

**应用程序代码:**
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

**优势:**
- ✅ 代码中零机密/配置中零机密
- ✅ 自动轮换凭据
- ✅ 完整审计跟踪
- ✅ 基于 RBAC 的权限
- ✅ 满足合规要求

**适用场景:** 对于 Azure 托管的应用程序访问支持 Microsoft Entra 身份验证的服务，优先使用此模式。

---

### 模式 4：服务主体 (CI/CD 与自动化)

托管标识是黄金标准， *适用于在 Azure 内运行的资源*. 但对于运行在 **Azure 外部** 的事物，例如构建代理上的 CI/CD 管道，或者无法使用交互式登录的笔记本电脑脚本，该怎么办？这时就需要 <strong>服务主体</strong> ：一种拥有自身凭据的非人类标识，自动化进程可以该标识登录。

**工作原理:**

创建作用域限定为某个资源组的服务主体 (最小权限):

```bash
az ad sp create-for-rbac \
  --name "myapp-cicd" \
  --role contributor \
  --scopes "/subscriptions/<sub-id>/resourceGroups/<rg-name>"
```

这会输出客户端 ID、客户端机密和租户 ID。azd 可以使用它们进行非交互式登录：

```bash
azd auth login \
  --client-id "<appId>" \
  --client-secret "<password>" \
  --tenant-id "<tenant>"
```

**优先使用联合凭据 (OIDC) 而非机密.** 配置联合凭据以便管道交换短期令牌，而不是使用长期有效的客户端机密，这样就没有需要防止泄露或轮换的机密：

```bash
azd auth login \
  --client-id "<appId>" \
  --federated-credential-provider "github" \
  --tenant-id "<tenant>"
```

> `azd pipeline config` 会自动为你完成此设置。请参阅/CD 演练，位于 [第 8 章](../chapter-08-production/production-ai-practices.md).

**优势:**
- ✅ 可在 Azure 外部使用 (构建代理、本地环境、其他云)
- ✅ 可通过单个角色将作用域限定为一个资源组
- ✅ 联合 (OIDC) 方式不使用存储的机密

**权衡:**
- ⚠️ 基于机密的方式需要谨慎存储和轮换机密
- ⚠️ 机密泄露后，攻击者可执行 SP 有权执行的操作，因此应严格限制作用域

**适用场景:** CI/CD 管道以及无法使用托管标识的自动化场景。应始终优先使用 **联合/OIDC** 方式，而非客户端机密；只要工作负载在 Azure 内运行，就应优先使用托管标识。

**安全存储凭据:**
- 切勿提交机密，应使用管道的机密存储 (GitHub Actions 机密、Azure DevOps 变量组 / Key Vault).
- 将 SP 的作用域限定为其所需的最小角色和资源组。
- 设置过期时间并轮换机密，或使用 OIDC 完全消除机密。

---

## 第 2 课：使用 AZD 实现托管标识

### 分步实现

以下片段展示了如何将托管标识集成到 Container App 项目中。它们 <strong>不是可直接复制运行的入门项目</strong>: 此处并未提供 Storage 模块、完整的托管环境/注册表基础设施、Dockerfile 和参数文件的全部内容。请从可运行的 Container Apps 模板开始，合并这些模式，同时保留其注册表配置和服务标记。

### 项目结构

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

### 1. 配置 AZD (azure.yaml)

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

### 2. 基础设施：启用托管标识

**文件： `infra/main.bicep`**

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

### 3. 使用系统分配标识的 Container App

**文件： `infra/app/container-app.bicep`**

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

### 4. RBAC 角色分配模块

**文件： `infra/core/role-assignment.bicep`**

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

### 5. 使用托管标识的应用程序代码

**文件： `src/app.js`**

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

**文件： `src/package.json`**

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

### 6. 部署和测试

仅在 <strong>完成之后</strong> 运行这些命令：在你自己的项目中补齐缺失的基础设施、Dockerfile 和匹配的 `main.parameters.json` 。使用以下命令对 azd 进行身份验证： `azd auth login`；另行使用以下命令登录： `az login` 以便稍后执行 Azure CLI 检查。所示端点仅用于演示，公开使用前需要配置适当的访问控制。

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

**✅ 预期输出:**
```json
{
  "status": "healthy",
  "authentication": "managed-identity"
}
```

**测试 Blob 上传:**
```bash
curl -X POST $APP_URL/upload
```

**✅ 预期输出:**
```json
{
  "success": true,
  "blobName": "file-1700404800000.txt",
  "message": "File uploaded using managed identity!"
}
```

**测试容器列表:**
```bash
curl $APP_URL/containers
```

**✅ 预期输出:**
```json
{
  "containers": ["uploads"],
  "count": 1,
  "message": "Containers listed using managed identity!"
}
```

---

## 常见 Azure RBAC 角色

### 托管标识的内置角色 ID

| 服务 | 角色名称 | 角色 ID | 权限 |
|---------|-----------|---------|-------------|
| **Storage** | Storage Blob Data Reader | `2a2b9908-6ea1-4ae2-8e65-a410df84e7d1` | 读取 Blob 和容器 |
| **Storage** | Storage Blob Data Contributor | `ba92f5b4-2d11-453d-a403-e96b0029c9fe` | 读取、写入、删除 Blob |
| **Storage** | Storage Queue Data Contributor | `974c5e8b-45b9-4653-ba55-5f855dd0fb88` | 读取、写入、删除队列/消息 |
| **Key Vault** | Key Vault Secrets User | `4633458b-17de-408a-b874-0445c86b69e6` | 读取机密 |
| **Key Vault** | Key Vault Secrets Officer | `b86a8fe4-44ce-4948-aee5-eccb2c155cd7` | 读取、写入、删除机密 |
| **Cosmos DB** | Cosmos DB Built-in Data Reader | `00000000-0000-0000-0000-000000000001` | 读取 Cosmos DB 数据 |
| **Cosmos DB** | Cosmos DB Built-in Data Contributor | `00000000-0000-0000-0000-000000000002` | 读取、写入 Cosmos DB 数据 |
| **SQL Database** | SQL DB Contributor | `9b7fa17d-e63e-47b0-bb0a-15c516ac86ec` | 管理数据库资源；不授予 SQL 数据访问权限 |
| **Service Bus** | Azure Service Bus Data Owner | `090c5cfd-751d-490a-894a-3ce6f1109419` | 发送、接收、管理消息 |

### 如何查找角色 ID

上面列出的两个 Cosmos DB for NoSQL ID 是 **原生 Cosmos 数据平面角色定义**, 而非 Azure RBAC 订阅角色 ID。请使用以下命令分配它们： `az cosmosdb sql role assignment create` (或 `Microsoft.DocumentDB/databaseAccounts/sqlRoleAssignments`)，而不是 `az role assignment create`。访问 SQL 数据需要 Entra 数据库用户和 SQL 权限。

```bash
# List all built-in roles
az role definition list --query "[].{Name:roleName, ID:name}" --output table

# Search for specific role
az role definition list --query "[?contains(roleName, 'Storage Blob')].{Name:roleName, ID:name}" --output table

# Get role details
az role definition list --name "Storage Blob Data Contributor"
```

---

## 实践练习

**三个练习共同的集成先决条件:** 你自己的项目中有可运行的 Container App 模板、匹配的 Bicep 资源、Azure CLI/azd 登录，以及分配所需角色的权限。这些是有指导的改造练习，并非独立的本地入门项目；请将示例资源名称替换为你部署的资源名称。

### 练习 1：为现有应用启用托管标识 ⭐⭐ (中级)

<strong>目标</strong>: 为现有 Container App 部署添加托管标识

<strong>场景</strong>: 你有一个使用连接字符串的 Container App。将其转换为使用托管标识。

<strong>起点</strong>: 具有以下配置的 Container App：

```bicep
// ❌ Current: Using connection string
env: [
  {
    name: 'STORAGE_CONNECTION_STRING'
    secretRef: 'storage-connection'
  }
]
```

<strong>步骤</strong>:

1. **在 Bicep 中启用托管标识:**

```bicep
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'myapp'
  identity: {
    type: 'SystemAssigned'  // Add this
  }
  // ... rest of configuration
}
```

2. **授予 Storage 访问权限:**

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

3. **更新应用程序代码:**

**之前 (连接字符串):**
```javascript
const { BlobServiceClient } = require('@azure/storage-blob');

const blobServiceClient = BlobServiceClient.fromConnectionString(
  process.env.STORAGE_CONNECTION_STRING
);
```

**之后 (托管标识):**
```javascript
const { DefaultAzureCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');

const credential = new DefaultAzureCredential();
const blobServiceClient = new BlobServiceClient(
  `https://${process.env.STORAGE_ACCOUNT_NAME}.blob.core.windows.net`,
  credential
);
```

4. **更新环境变量:**

```bicep
env: [
  {
    name: 'STORAGE_ACCOUNT_NAME'
    value: storageAccountName  // Just the name, no secrets!
  }
  // Remove STORAGE_CONNECTION_STRING
]
```

5. **部署和测试:**

```bash
# Redeploy
azd up

# Test that it still works
APP_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail -X POST "$APP_URL/upload"
```

**✅ 成功标准:**
- ✅ 应用程序部署无错误
- ✅ Storage 操作正常 (上传、列出、下载)
- ✅ 环境变量中没有连接字符串
- ✅ 可在 Azure Portal 的“标识”边栏选项卡中看到该标识

**验证:**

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

<strong>时间</strong>: 20–30 分钟

---

### 练习 2：使用用户分配的标识访问多个服务 ⭐⭐⭐ (高级)

<strong>目标</strong>: 创建一个由多个 Container Apps 共享的用户分配标识

<strong>场景</strong>: 你有 3 个微服务，都需要访问同一个 Storage 帐户和 Key Vault。

<strong>步骤</strong>:

1. **创建用户分配的标识:**

**文件： `infra/core/identity.bicep`**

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

2. **向用户分配的标识分配角色:**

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

3. **为多个容器应用分配标识：**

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

4. **应用程序代码（所有服务使用相同模式）：**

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

在 Bicep 中，将每个容器应用的运行时 `AZURE_CLIENT_ID` 设置为 `userIdentity.outputs.clientId`，并将 `STORAGE_ACCOUNT_NAME` 设置为你的存储名称。仅分配标识或运行 `azd env set` 并不会配置这些运行时值。

5. **部署并验证：**

```bash
azd up

# Test all services can access storage
# Replace with the actual ingress URLs reported for your three services
curl --fail -X POST "$API_GATEWAY_URL/upload"
curl --fail -X POST "$PRODUCT_SERVICE_URL/upload"
curl --fail -X POST "$ORDER_SERVICE_URL/upload"
```

**✅ 成功标准：**
- ✅ 一个标识由 3 个服务共享
- ✅ 所有服务都可以访问 Storage 和 Key Vault
- ✅ 删除一个服务后，标识仍然存在
- ✅ 集中管理权限

**用户分配的标识的优势：**
- 只需管理一个标识
- 各服务的权限保持一致
- 服务删除后仍然存在
- 更适合复杂架构

<strong>时间</strong>：30-40 分钟

---

### 练习 3：实现 Key Vault 密钥轮换 ⭐⭐⭐（高级）

<strong>目标</strong>：将第三方 API 密钥存储在 Key Vault 中，并使用托管标识访问这些密钥

<strong>场景</strong>：你的应用需要调用需要 API 密钥的外部 API（OpenAI、Stripe、SendGrid）。

<strong>步骤</strong>：

1. **创建启用了 RBAC 的 Key Vault：**

**文件：`infra/core/keyvault.bicep`**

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

2. **在 Key Vault 中存储机密：**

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

3. **用于检索机密的应用程序代码：**

**文件：`src/config.js`**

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

4. **在应用程序中使用机密：**

**文件：`src/app.js`**

此<strong>替换用应用程序片段</strong>需要 `npm install openai`、真实的第三方密钥、可访问的模型，以及来自可正常运行项目的基础设施。它会直接调用 OpenAI，而不是 Azure OpenAI 部署。下面的占位密钥无法授权请求。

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

5. **部署并测试：**

```bash
azd up

# Test that API keys work
curl -X POST https://myapp.azurecontainerapps.io/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello AI"}'
```

**✅ 成功标准：**
- ✅ 代码或环境变量中没有 API 密钥
- ✅ 应用程序从 Key Vault 检索密钥
- ✅ 第三方 API 正常工作
- ✅ 无需更改代码即可轮换密钥

**轮换机密：**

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

<strong>时间</strong>：25-35 分钟

---

## 知识检查点

### 1. 身份验证模式 ✓

检验你对以下内容的理解：

- [ ] **Q1**：三种主要的身份验证模式是什么？
  - **A**：连接字符串（旧版）、Key Vault 引用（过渡方案）、托管标识（最佳方案）

- [ ] **Q2**：为什么托管标识比连接字符串更好？
  - **A**：代码中没有机密、自动轮换、完整的审计跟踪、RBAC 权限

- [ ] **Q3**：什么情况下应使用用户分配的标识，而不是系统分配的标识？
  - **A**：需要在多个资源间共享标识，或标识生命周期独立于资源生命周期时

**动手验证：**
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

### 2. RBAC 和权限 ✓

检验你对以下内容的理解：

- [ ] **Q1**：“Storage Blob Data Contributor”的角色 ID 是什么？
  - **A**：`ba92f5b4-2d11-453d-a403-e96b0029c9fe`

- [ ] **Q2**：“Key Vault Secrets User”提供哪些权限？
  - **A**：对机密的只读访问权限（无法创建、更新或删除）

- [ ] **Q3**：如何授予容器应用访问 Azure SQL 的权限？
  - **A**：配置 Microsoft Entra 身份验证，将该标识创建为数据库用户，并授予必要的 SQL 权限。“SQL DB Contributor”仅用于管理 Azure 资源；它不授权执行查询。

**动手验证：**
```bash
# Find specific role
az role definition list --name "Storage Blob Data Contributor"

# Check what roles are assigned to your identity
PRINCIPAL_ID=$(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv)
az role assignment list --assignee $PRINCIPAL_ID --output table
```

---

### 3. Key Vault 集成 ✓

检验你对以下内容的理解：

- [ ] **Q1**：如何为 Key Vault 启用 RBAC，而不是使用访问策略？
  - **A**：在 Bicep 中设置 `enableRbacAuthorization: true`

- [ ] **Q2**：哪个 Azure SDK 库负责处理托管标识身份验证？
  - **A**：`@azure/identity` 与 `DefaultAzureCredential` 类

- [ ] **Q3**：Key Vault 机密会在缓存中保留多久？
  - **A**：取决于应用程序；请自行实现缓存策略

**动手验证：**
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

## 安全最佳实践

### ✅ 应该：

1. <strong>在生产环境中始终使用托管标识</strong>
   ```bicep
   identity: {
     type: 'SystemAssigned'
   }
   ```

2. **使用最小特权 RBAC 角色**
   - 尽可能使用“Reader”角色
   - 除非必要，否则避免使用“Owner”或“Contributor”

3. **将第三方密钥存储在 Key Vault 中**
   ```javascript
   const apiKey = await secretClient.getSecret('ThirdPartyApiKey');
   ```

4. <strong>启用审核日志记录</strong>（部分资源片段；请与保管库和工作区声明合并）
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

5. **为开发/预发布/生产环境使用不同的标识**
   ```bash
   azd env new dev
   azd env new staging
   azd env new prod
   ```

6. <strong>定期轮换机密</strong>
   - 为 Key Vault 机密设置过期日期
   - 使用 Azure Functions 自动执行轮换

### ❌ 不应该：

1. <strong>绝不要将机密硬编码</strong>
   ```javascript
   // ❌ BAD
   const apiKey = "sk-proj-xxxxxxxxxxxxx";
   ```

2. <strong>不要在生产环境中使用连接字符串</strong>
   ```javascript
   // ❌ BAD
   BlobServiceClient.fromConnectionString(process.env.STORAGE_CONNECTION_STRING)
   ```

3. <strong>不要授予过多权限</strong>
   ```bicep
   // ❌ BAD - too much access
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '8e3af657-a8ff-443c-a75c-2fe8c4bcb635')
   
   // ✅ GOOD - least privilege
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '2a2b9908-6ea1-4ae2-8e65-a410df84e7d1')
   ```

4. <strong>不要记录机密</strong>
   ```javascript
   // ❌ BAD
   console.log('API Key:', apiKey);
   
   // ✅ GOOD
   console.log('API Key retrieved successfully');
   ```

5. <strong>不要在不同环境间共享生产标识</strong>
   ```bicep
   // ❌ BAD - same identity for dev and prod
   // ✅ GOOD - separate identities per environment
   ```

---

## 故障排除指南

### 问题：“Unauthorized”（未授权）——访问 Azure Storage 时出现

**症状：**
```
Error: Unauthorized (403)
AuthorizationPermissionMismatch: This request is not authorized to perform this operation
```

**诊断：**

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

**解决方案：**

1. **授予正确的 RBAC 角色：**
```bash
STORAGE_ID=$(az storage account show --name mystorageaccount --resource-group rg-myapp --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Storage Blob Data Contributor" \
  --scope $STORAGE_ID
```

2. **等待传播（可能需要 5-10 分钟）：**
```bash
# Check role assignment status
az role assignment list --assignee $PRINCIPAL_ID --scope $STORAGE_ID
```

3. **确认应用程序代码使用了正确的凭据：**
```javascript
// Make sure you're using DefaultAzureCredential
const credential = new DefaultAzureCredential();
```

---

### 问题：Key Vault 访问被拒绝

**症状：**
```
Error: Forbidden (403)
The user, group or application does not have secrets get permission
```

**诊断：**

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

**解决方案：**

1. **在 Key Vault 上启用 RBAC：**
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

### 问题：DefaultAzureCredential 在本地运行时失败

**症状：**
```
Error: DefaultAzureCredential failed to retrieve a token
CredentialUnavailableError: No credential available
```

**诊断：**

```bash
# Check if you're logged in
az account show

# Check Azure CLI authentication
az ad signed-in-user show
```

**解决方案：**

1. **登录 Azure CLI：**
```bash
az login
```

2. **设置 Azure 订阅：**
```bash
az account set --subscription "Your Subscription Name"
```

3. **进行本地开发时，使用环境变量：**
```bash
export AZURE_TENANT_ID="your-tenant-id"
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
```

4. **或者在本地使用其他凭据：**
```javascript
const { DefaultAzureCredential, AzureCliCredential } = require('@azure/identity');

// Use AzureCliCredential for local dev
const credential = process.env.NODE_ENV === 'production' 
  ? new DefaultAzureCredential()
  : new AzureCliCredential();
```

---

### 问题：角色分配的传播耗时过长

**症状：**
- 角色已成功分配
- 仍然收到 403 错误
- 访问不稳定（有时有效，有时无效）

**说明：**
Azure RBAC 更改可能需要 5-10 分钟才能在全球范围内传播。

**解决方案：**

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

## 成本注意事项

### 托管标识成本

| 资源 | 成本 |
|----------|------|
| <strong>托管标识</strong> | 🆓 <strong>免费</strong> - 不收费 |
| **RBAC 角色分配** | 🆓 <strong>免费</strong> - 不收费 |
| **Microsoft Entra ID 令牌请求** | 🆓 <strong>免费</strong> - 已包含 |
| **Key Vault 操作** | 每 10,000 次操作 $0.03 |
| **Key Vault 机密存储** | 请查看当前定价；不要假设每个机密每月都收取存储费 |

**托管标识可通过以下方式节省成本：**
- ✅ 消除服务间身份验证所需的 Key Vault 操作
- ✅ 减少安全事件（不会泄露凭据）
- ✅ 降低运维开销（无需手动轮换）

应用程序请求数不等于 Key Vault 操作数：缓存和轮换模式决定机密读取成本。标识不会免除计算/存储费用。请查看 [Key Vault 定价](https://azure.microsoft.com/pricing/details/key-vault/) 和 Azure 定价计算器，了解所在区域的价格，而不要仅根据请求数推算每月节省的费用。

---

## 了解更多

### 官方文档
- [Azure 托管标识](https://learn.microsoft.com/entra/identity/managed-identities-azure-resources/overview)
- [Azure RBAC](https://learn.microsoft.com/azure/role-based-access-control/overview)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/overview)
- [DefaultAzureCredential](https://learn.microsoft.com/dotnet/api/azure.identity.defaultazurecredential)

### SDK 文档
- [@azure/identity（Node.js）](https://www.npmjs.com/package/@azure/identity)
- [Azure.Identity（C#）](https://www.nuget.org/packages/Azure.Identity/)
- [azure-identity（Python）](https://pypi.org/project/azure-identity/)

### 本课程的后续步骤
- ← 上一节：[配置管理](configuration.md)
- → 下一节：[基础设施即代码](../chapter-04-infrastructure/README.md)
- 🏠 [课程主页](../../README.md)

### 相关示例
- [Microsoft Foundry Models 聊天示例](../../../../examples/azure-openai-chat) - 使用托管标识访问 Microsoft Foundry Models
- [微服务示例](../../../../examples/microservices) - 多服务身份验证模式

---

## 总结

**你已学会：**
- ✅ 三种身份验证模式（连接字符串、Key Vault、托管标识）
- ✅ 如何在 AZD 中启用和配置托管标识
- ✅ Azure 服务的 RBAC 角色分配
- ✅ 使用 Key Vault 集成管理第三方机密
- ✅ 用户分配的标识与系统分配的标识
- ✅ 安全最佳实践和故障排除

**要点：**
1. <strong>在生产环境中始终使用托管标识</strong> - 无机密、自动轮换
2. **使用最小特权 RBAC 角色** - 仅授予必要的权限
3. **将第三方密钥存储在 Key Vault 中** - 集中管理机密
4. <strong>为每个环境使用独立标识</strong> - 隔离开发、预发布和生产环境
5. <strong>启用审核日志记录</strong> - 跟踪谁访问了什么

**后续步骤：**
1. 完成上述实践练习
2. 将现有应用从连接字符串迁移到托管标识
3. 回顾初学者部署流程：[第一个项目](../chapter-01-foundation/first-project.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->