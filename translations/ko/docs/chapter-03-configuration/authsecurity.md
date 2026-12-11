# 인증 패턴 및 관리 ID

⏱️ **예상 소요 시간**: 읽는 데 45~60분, 실습 통합에 추가 시간 필요 | 💰 **비용 영향**: ID/RBAC는 무료이며, 배포된 컴퓨팅, 스토리지 및 Key Vault에는 요금이 부과됩니다 | ⭐ <strong>난이도</strong>: 중급

> 검토 기준 `azd 1.37.2` (2026년 11월). 이 강의에는 **예시용 통합 코드 조각이 포함되어 있으며, 완성된 다운로드 가능 `secure-app` 템플릿은 포함되어 있지 않습니다**. 참조된 파일을 만들고, 이에 맞는 인프라를 제공한 뒤, 배포 전에 자리 표시자를 교체하세요. 검토 중에는 Azure 리소스를 프로비저닝하지 않았습니다.

**📚 학습 경로:**
- ← 이전: [구성 관리](configuration.md) - 환경 변수 및 비밀 관리
- 🎯 **현재 위치**: 인증 및 보안 (관리 ID, Key Vault, 보안 패턴)
- → 다음: [Infrastructure as Code](../chapter-04-infrastructure/README.md) - 리소스 프로비저닝 및 배포
- 🏠 [강의 홈](../../README.md)

---

## 학습 내용

이 강의를 마치면 다음을 할 수 있습니다:
- Azure 인증 패턴 이해 (키, 연결 문자열, 관리 ID)
- 비밀번호 없는 인증을 위한 **관리 ID** 구현
- 다음으로 비밀을 보호 **Azure Key Vault** 통합
- 다음에 대한 **역할 기반 액세스 제어 (RBAC)** 구성
- Container Apps 및 Azure 서비스의 보안 모범 사례 적용
- 키 기반 인증에서 ID 기반 인증으로 마이그레이션

## 관리 ID가 중요한 이유

### 문제: 기존 인증 방식

**관리 ID 도입 전:**
```javascript
// ❌ SECURITY RISK: Hardcoded secrets in code
const connectionString = "Server=mydb.database.windows.net;User=admin;Password=P@ssw0rd123";
const storageKey = "xK7mN9pQ2wR5tY8uI0oP3aS6dF1gH4jK...";
const cosmosKey = "C2x7B9n4M1p8Q5w3E6r0T2y5U8i1O4p7...";
```

**문제점:**
- 🔴 **비밀 노출** 코드, 구성 파일, 환경 변수에 노출
- 🔴 **자격 증명 교체** 코드 변경 및 재배포 필요
- 🔴 **감사하기 어려움** - 누가 무엇에 언제 액세스했는가?
- 🔴 **비밀 확산** - 여러 시스템에 비밀이 흩어져 있음
- 🔴 **규정 준수 위험** - 보안 감사를 통과하지 못함

### 해결책: 관리 ID

**관리 ID 도입 후:**
```javascript
// ✅ SECURE: No secrets in code
const credential = new DefaultAzureCredential();
const client = new BlobServiceClient(
  "https://mystorageaccount.blob.core.windows.net",
  credential  // Azure automatically handles authentication
);
```

**장점:**
- ✅ **코드나 구성에 비밀이 전혀 없음** 코드 또는 구성 파일에
- ✅ **자동 교체** - Azure에서 처리
- ✅ **전체 감사 추적** Microsoft Entra ID 로그에서 확인 가능
- ✅ **중앙 집중식 보안** - Azure Portal에서 관리
- ✅ **규정 준수 지원** - 보안 표준 충족

<strong>비유</strong>: 기존 인증은 문마다 다른 실물 열쇠를 여러 개 들고 다니는 것과 같습니다. 관리 ID는 사용자 신원에 따라 자동으로 출입 권한을 부여하는 보안 배지와 같습니다. 잃어버리거나 복사하거나 교체해야 할 열쇠가 없습니다.

---

## 아키텍처 개요

### 관리 ID를 사용한 인증 흐름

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

### 관리 ID 유형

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

| 기능 | 시스템 할당 | 사용자 할당 |
|---------|----------------|---------------|
| **수명 주기** | 리소스에 연결 | 독립적 |
| <strong>생성</strong> | 리소스와 함께 자동 생성 | 수동 생성 |
| <strong>삭제</strong> | 리소스와 함께 삭제 | 리소스 삭제 후에도 유지 |
| <strong>공유</strong> | 하나의 리소스만 | 여러 리소스 |
| **사용 사례** | 단순한 시나리오 | 여러 리소스가 포함된 복잡한 시나리오 |
| **템플릿 선택** | 인프라에서 정의 | 인프라에서 정의 |

---

## 필수 조건

### 필수 도구

이전 강의에서 이미 다음 도구를 설치했어야 합니다:

```bash
# Verify Azure Developer CLI
azd version
# ✅ Expected: azd version 1.0.0 or higher

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher
```

### Azure 요구 사항

- 활성 Azure 구독
- 다음 작업을 수행할 권한:
  - 관리 ID 생성
  - RBAC 역할 할당
  - Key Vault 리소스 생성
  - Container Apps 배포

### 필수 지식

다음 내용을 완료했어야 합니다:
- [설치 가이드](../chapter-01-foundation/installation.md) - AZD 설정
- [AZD 기초](../chapter-01-foundation/azd-basics.md) - 핵심 개념
- [구성 관리](configuration.md) - 환경 변수

---

## 강의 1: 인증 패턴 이해

### 패턴 1: 연결 문자열 (레거시 방식 - 사용하지 마세요)

**작동 방식:**
```bash
# Connection string contains credentials
STORAGE_CONNECTION_STRING="DefaultEndpointsProtocol=https;AccountName=myaccount;AccountKey=xK7mN9pQ2wR5..."
COSMOS_CONNECTION_STRING="AccountEndpoint=https://myaccount.documents.azure.com:443/;AccountKey=C2x7..."
SQL_CONNECTION_STRING="Server=myserver.database.windows.net;User=admin;Password=P@ssw0rd..."
```

**문제점:**
- ❌ 환경 변수에서 비밀이 노출됨
- ❌ 배포 시스템의 로그에 기록됨
- ❌ 교체하기 어려움
- ❌ 액세스 감사 추적이 없음

**사용 시기:** 대상 서비스에서 키 기반 인증이 필요한 경우입니다. 지원되는 경우에는 ID 인증을 우선 사용하세요. 그렇지 않으면 키를 안전하게 저장하고, 프로덕션 환경을 포함해 정기적으로 교체하세요.

---

### 패턴 2: Key Vault 참조 (더 나은 방식)

**작동 방식:**
**부분 Bicep 코드 조각:** 필수 vault 필드, Container App ID 및 해당 `configuration.secrets` 항목은 생략되어 있습니다. `secretRef` Container App secret의 이름이며, 이는 **그 자체로는** Key Vault URI가 아닙니다. Key Vault를 사용하려면 해당 이름의 secret을 다음을 사용해 정의하세요: `keyVaultUrl` 그리고 권한이 부여된 `identity`.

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

**장점:**
- ✅ 비밀을 Key Vault에 안전하게 저장
- ✅ 비밀을 중앙에서 관리
- ✅ 코드 변경 없이 교체

**제한 사항:**
- ⚠️ 여전히 키나/비밀번호를 사용
- ⚠️ Key Vault 액세스를 관리해야 함

**사용 시기:** 연결 문자열에서 관리 ID로 전환하는 단계입니다.

---

### 패턴 3: 관리 ID (모범 사례)

**작동 방식:**
**부분 Bicep 코드:** ID 블록을 완전한 Container App에 병합하고 다음을 제공하세요: `storageAccount` 및 역할 정의. 역할 할당에는 결정적인 `name`.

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

**애플리케이션 코드:**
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

**장점:**
- ✅ 코드에 비밀이 전혀 없음/구성
- ✅ 자격 증명 자동 교체
- ✅ 전체 감사 추적
- ✅ RBAC 기반 권한
- ✅ 규정 준수 지원

**사용 시기:** Microsoft Entra 인증을 지원하는 서비스에 액세스하는 Azure 호스팅 애플리케이션에는 이 방식을 우선 사용하세요.

---

### 패턴 4: 서비스 주체 (CI/CD 및 자동화)

관리 ID는 가장 이상적인 방식입니다 *Azure 내부에서 실행되는 리소스에 적합합니다*. 하지만 다음과 같이 **Azure 외부** 에서 실행되는 것, 예를 들어 빌드 에이전트의 CI/CD 파이프라인이나 대화형 로그인을 사용할 수 없는 노트북의 스크립트는 어떨까요? 이런 경우에는 **서비스 주체** 를 사용합니다. 자동화 프로세스가 로그인할 수 있도록 자체 자격 증명을 가진 비인간 ID입니다.

**작동 방식:**

리소스 그룹 범위로 서비스 주체를 생성 (최소 권한):

```bash
az ad sp create-for-rbac \
  --name "myapp-cicd" \
  --role contributor \
  --scopes "/subscriptions/<sub-id>/resourceGroups/<rg-name>"
```

이 명령은 클라이언트 ID, 클라이언트 암호 및 테넌트 ID를 출력합니다. azd는 이 정보를 사용해 대화형 로그인 없이 인증할 수 있습니다:

```bash
azd auth login \
  --client-id "<appId>" \
  --client-secret "<password>" \
  --tenant-id "<tenant>"
```

**페더레이션 자격 증명을 우선 사용하세요 (OIDC) 를 암호 대신 사용.** 수명이 긴 클라이언트 암호를 사용하는 대신 페더레이션 자격 증명을 구성하면 파이프라인에서 수명이 짧은 토큰을 교환할 수 있습니다. 따라서 유출되거나 교체해야 할 암호가 없습니다:

```bash
azd auth login \
  --client-id "<appId>" \
  --federated-credential-provider "github" \
  --tenant-id "<tenant>"
```

> `azd pipeline config` 에서 자동으로 설정해 줍니다. CI/CD 안내는 [8장](../chapter-08-production/production-ai-practices.md).

**장점:**
- ✅ Azure 외부에서도 작동 (빌드 에이전트, 온프레미스, 다른 클라우드)
- ✅ 하나의 역할로 단일 리소스 그룹에 범위를 제한할 수 있음
- ✅ 페더레이션 (OIDC) 방식은 저장된 암호를 사용하지 않음

**장단점:**
- ⚠️ 암호 기반 방식은 세심한 저장 및 교체 관리가 필요함
- ⚠️ 암호가 유출되면 SP가 할 수 있는 모든 작업이 가능해집니다. 범위를 좁게 유지하세요.

**사용 시기:** CI/CD 파이프라인 및 관리 ID를 사용할 수 없는 자동화에 사용합니다. 항상 **페더레이션/OIDC** 방식을 클라이언트 암호보다 우선하고, 워크로드가 Azure 내부에서 실행되는 경우에는 관리 ID를 우선 사용하세요.

**자격 증명을 안전하게 저장하기:**
- 비밀을 커밋하지 마세요. 파이프라인의 비밀 저장소를 사용하세요. (GitHub Actions 비밀, Azure DevOps 변수 그룹 / Key Vault).
- SP가 필요한 최소한의 역할과 리소스 그룹에만 범위를 제한하세요.
- 만료일을 설정하고 교체하거나 OIDC를 사용해 비밀을 완전히 없애세요.

---

## 강의 2: AZD로 관리 ID 구현

### 단계별 구현

다음 코드 조각은 관리 ID를 Container App 프로젝트에 통합하는 방법을 보여 줍니다. 이 코드는 **복사해 바로 실행할 수 있는 시작 템플릿이 아닙니다**: Storage 모듈, 완전한 관리 환경/레지스트리 인프라, Dockerfile 및 매개 변수 파일이 모두 제공되지는 않습니다. 작동하는 Container Apps 템플릿에서 시작해 해당 레지스트리 구성과 서비스 태그를 유지하면서 이 패턴을 병합하세요.

### 프로젝트 구조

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

### 1. AZD 구성 (azure.yaml)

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

### 2. 인프라: 관리 ID 사용 설정

**파일: `infra/main.bicep`**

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

### 3. 시스템 할당 ID를 사용하는 Container App

**파일: `infra/app/container-app.bicep`**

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

### 4. RBAC 역할 할당 모듈

**파일: `infra/core/role-assignment.bicep`**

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

### 5. 관리 ID를 사용하는 애플리케이션 코드

**파일: `src/app.js`**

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

**파일: `src/package.json`**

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

### 6. 배포 및 테스트

다음 명령은 **누락된 인프라, Dockerfile 및 이에 맞는 파일을** 완성한 `main.parameters.json` 후에만 실행하세요. 자신의 프로젝트에서 azd로 인증하고 `azd auth login`을 사용하세요. 이후 Azure CLI 확인을 위해서는 별도로 `az login` 로 로그인하세요. 표시된 엔드포인트는 데모용이며 공개적으로 사용하기 전에 적절한 액세스 제어를 적용해야 합니다.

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

**✅ 예상 출력:**
```json
{
  "status": "healthy",
  "authentication": "managed-identity"
}
```

**Blob 업로드 테스트:**
```bash
curl -X POST $APP_URL/upload
```

**✅ 예상 출력:**
```json
{
  "success": true,
  "blobName": "file-1700404800000.txt",
  "message": "File uploaded using managed identity!"
}
```

**컨테이너 목록 테스트:**
```bash
curl $APP_URL/containers
```

**✅ 예상 출력:**
```json
{
  "containers": ["uploads"],
  "count": 1,
  "message": "Containers listed using managed identity!"
}
```

---

## 일반적인 Azure RBAC 역할

### 관리 ID용 기본 제공 역할 ID

| 서비스 | 역할 이름 | 역할 ID | 권한 |
|---------|-----------|---------|-------------|
| **Storage** | Storage Blob Data Reader | `2a2b9908-6ea1-4ae2-8e65-a410df84e7d1` | Blob 및 컨테이너 읽기 |
| **Storage** | Storage Blob Data Contributor | `ba92f5b4-2d11-453d-a403-e96b0029c9fe` | Blob 읽기, 쓰기, 삭제 |
| **Storage** | Storage Queue Data Contributor | `974c5e8b-45b9-4653-ba55-5f855dd0fb88` | 큐 읽기, 쓰기, 삭제/메시지 |
| **Key Vault** | Key Vault Secrets User | `4633458b-17de-408a-b874-0445c86b69e6` | 비밀 읽기 |
| **Key Vault** | Key Vault Secrets Officer | `b86a8fe4-44ce-4948-aee5-eccb2c155cd7` | 비밀 읽기, 쓰기, 삭제 |
| **Cosmos DB** | Cosmos DB Built-in Data Reader | `00000000-0000-0000-0000-000000000001` | Cosmos DB 데이터 읽기 |
| **Cosmos DB** | Cosmos DB Built-in Data Contributor | `00000000-0000-0000-0000-000000000002` | Cosmos DB 데이터 읽기 및 쓰기 |
| **SQL Database** | SQL DB Contributor | `9b7fa17d-e63e-47b0-bb0a-15c516ac86ec` | 데이터베이스 리소스 관리. SQL 데이터 액세스 권한은 부여하지 않음 |
| **Service Bus** | Azure Service Bus Data Owner | `090c5cfd-751d-490a-894a-3ce6f1109419` | 메시지 보내기, 받기, 관리 |

### 역할 ID 찾는 방법

위에 있는 Cosmos DB for NoSQL의 두 ID는 **Cosmos 기본 데이터 평면 역할 정의입니다**, Azure RBAC 구독 역할 ID가 아닙니다. 다음을 사용해 할당하세요: `az cosmosdb sql role assignment create` (또는 `Microsoft.DocumentDB/databaseAccounts/sqlRoleAssignments`)를 사용하지 말고 `az role assignment create`를 사용하세요. SQL 데이터에 액세스하려면 Entra 데이터베이스 사용자와 SQL 권한이 필요합니다.

```bash
# List all built-in roles
az role definition list --query "[].{Name:roleName, ID:name}" --output table

# Search for specific role
az role definition list --query "[?contains(roleName, 'Storage Blob')].{Name:roleName, ID:name}" --output table

# Get role details
az role definition list --name "Storage Blob Data Contributor"
```

---

## 실습

**세 가지 실습 모두에 필요한 통합 사전 조건:** 자신의 프로젝트에서 작동하는 Container App 템플릿, 이에 맞는 Bicep 리소스, Azure CLI/azd 로그인 및 필요한 역할을 할당할 권한. 이 실습은 안내에 따라 기존 프로젝트를 수정하는 방식이며, 독립 실행형 로컬 시작 템플릿은 아닙니다. 샘플 리소스 이름을 배포한 리소스의 이름으로 바꾸세요.

### 실습 1: 기존 앱에 관리 ID 사용 설정 ⭐⭐ (중급)

<strong>목표</strong>: 기존 Container App 배포에 관리 ID 추가

<strong>시나리오</strong>: 연결 문자열을 사용하는 Container App이 있습니다. 이를 관리 ID를 사용하도록 전환하세요.

**시작 상태**: 다음 구성의 Container App:

```bicep
// ❌ Current: Using connection string
env: [
  {
    name: 'STORAGE_CONNECTION_STRING'
    secretRef: 'storage-connection'
  }
]
```

<strong>단계</strong>:

1. **Bicep에서 관리 ID 사용 설정:**

```bicep
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'myapp'
  identity: {
    type: 'SystemAssigned'  // Add this
  }
  // ... rest of configuration
}
```

2. **Storage 액세스 권한 부여:**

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

3. **애플리케이션 코드 업데이트:**

**변경 전 (연결 문자열):**
```javascript
const { BlobServiceClient } = require('@azure/storage-blob');

const blobServiceClient = BlobServiceClient.fromConnectionString(
  process.env.STORAGE_CONNECTION_STRING
);
```

**변경 후 (관리 ID):**
```javascript
const { DefaultAzureCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');

const credential = new DefaultAzureCredential();
const blobServiceClient = new BlobServiceClient(
  `https://${process.env.STORAGE_ACCOUNT_NAME}.blob.core.windows.net`,
  credential
);
```

4. **환경 변수 업데이트:**

```bicep
env: [
  {
    name: 'STORAGE_ACCOUNT_NAME'
    value: storageAccountName  // Just the name, no secrets!
  }
  // Remove STORAGE_CONNECTION_STRING
]
```

5. **배포 및 테스트:**

```bash
# Redeploy
azd up

# Test that it still works
APP_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail -X POST "$APP_URL/upload"
```

**✅ 성공 기준:**
- ✅ 오류 없이 애플리케이션 배포
- ✅ Storage 작업 정상 작동 (업로드, 목록 조회, 다운로드)
- ✅ 환경 변수에 연결 문자열이 없음
- ✅ Azure Portal의 "Identity" 창에서 ID 확인 가능

**확인:**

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

**소요 시간**: 20~30분

---

### 실습 2: 사용자 할당 ID를 사용한 다중 서비스 액세스 ⭐⭐⭐ (고급)

<strong>목표</strong>: 여러 Container App에서 공유하는 사용자 할당 ID 생성

<strong>시나리오</strong>: 세 개의 마이크로서비스가 동일한 Storage 계정 및 Key Vault에 액세스해야 합니다.

<strong>단계</strong>:

1. **사용자 할당 ID 생성:**

**파일: `infra/core/identity.bicep`**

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

2. **사용자 할당 ID에 역할 할당:**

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

3. **여러 Container Apps에 ID 할당:**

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

4. **애플리케이션 코드 (모든 서비스가 동일한 패턴 사용):**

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

Bicep에서 각 Container App의 런타임 `AZURE_CLIENT_ID` 을 다음 값으로 설정하고 `userIdentity.outputs.clientId` 및 `STORAGE_ACCOUNT_NAME` 을 스토리지 이름으로 설정하세요. ID를 할당하거나 `azd env set` 을 실행하는 것만으로는 이러한 런타임 값이 구성되지 않습니다.

5. **배포 및 확인:**

```bash
azd up

# Test all services can access storage
# Replace with the actual ingress URLs reported for your three services
curl --fail -X POST "$API_GATEWAY_URL/upload"
curl --fail -X POST "$PRODUCT_SERVICE_URL/upload"
curl --fail -X POST "$ORDER_SERVICE_URL/upload"
```

**✅ 성공 기준:**
- ✅ 3개 서비스가 하나의 ID 공유
- ✅ 모든 서비스가 Storage와 Key Vault에 액세스 가능
- ✅ 서비스 하나를 삭제해도 ID 유지
- ✅ 중앙 집중식 권한 관리

**사용자 할당 ID의 이점:**
- 관리할 ID가 하나뿐
- 서비스 전반에 일관된 권한
- 서비스 삭제 후에도 유지
- 복잡한 아키텍처에 더 적합

**소요 시간**: 30~40분

---

### 실습 3: Key Vault 비밀 순환 구현 ⭐⭐⭐ (고급)

<strong>목표</strong>: 타사 API 키를 Key Vault에 저장하고 관리 ID를 사용하여 액세스

<strong>시나리오</strong>: 앱에서 외부 API를 호출해야 합니다 (OpenAI, Stripe, SendGrid) 이 API에는 API 키가 필요합니다.

<strong>단계</strong>:

1. **RBAC를 사용하는 Key Vault 만들기:**

**파일: `infra/core/keyvault.bicep`**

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

2. **Key Vault에 비밀 저장:**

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

3. **비밀을 가져오는 애플리케이션 코드:**

**파일: `src/config.js`**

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

4. **애플리케이션에서 비밀 사용:**

**파일: `src/app.js`**

이 **대체 애플리케이션 코드 조각** 에는 다음이 필요합니다: `npm install openai`, 실제 타사 키, 액세스 가능한 모델, 그리고 정상 작동하는 프로젝트의 인프라. 이 코드는 Azure OpenAI 배포가 아닌 OpenAI를 직접 호출합니다. 아래의 자리 표시자 키로는 요청을 인증할 수 없습니다.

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

5. **배포 및 테스트:**

```bash
azd up

# Test that API keys work
curl -X POST https://myapp.azurecontainerapps.io/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello AI"}'
```

**✅ 성공 기준:**
- ✅ 코드나 환경 변수에 API 키가 없음
- ✅ 애플리케이션이 Key Vault에서 키를 가져옴
- ✅ 타사 API가 정상적으로 작동
- ✅ 코드 변경 없이 키 순환 가능

**비밀 순환:**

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

**소요 시간**: 25~35분

---

## 지식 점검

### 1. 인증 패턴 ✓

이해도를 확인해 보세요:

- [ ] **질문 1**: 세 가지 주요 인증 패턴은 무엇인가요? 
  - <strong>답변</strong>: 연결 문자열 (레거시), Key Vault 참조 (전환 단계), 관리 ID (가장 권장)

- [ ] **질문 2**: 관리 ID가 연결 문자열보다 나은 이유는 무엇인가요?
  - <strong>답변</strong>: 코드에 비밀이 없고, 자동 순환, 전체 감사 추적, RBAC 권한을 제공하기 때문입니다.

- [ ] **질문 3**: 시스템 할당 ID 대신 사용자 할당 ID를 사용하는 경우는 언제인가요?
  - <strong>답변</strong>: 여러 리소스에서 ID를 공유하거나 ID 수명 주기가 리소스 수명 주기와 독립적이어야 할 때입니다.

**실습 확인:**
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

### 2. RBAC 및 권한 ✓

이해도를 확인해 보세요:

- [ ] **질문 1**: "Storage Blob Data Contributor"의 역할 ID는 무엇인가요?
  - <strong>답변</strong>: `ba92f5b4-2d11-453d-a403-e96b0029c9fe`

- [ ] **질문 2**: "Key Vault Secrets User"는 어떤 권한을 제공하나요?
  - <strong>답변</strong>: 비밀에 대한 읽기 전용 액세스 (생성, 업데이트 또는 삭제 불가)

- [ ] **질문 3**: Container App에 Azure SQL 액세스 권한을 부여하려면 어떻게 해야 하나요?
  - <strong>답변</strong>: Microsoft Entra 인증을 구성하고, ID를 데이터베이스 사용자로 만든 다음 필요한 SQL 권한을 부여합니다. "SQL DB Contributor"는 Azure 리소스만 관리하며 쿼리 권한은 부여하지 않습니다.

**실습 확인:**
```bash
# Find specific role
az role definition list --name "Storage Blob Data Contributor"

# Check what roles are assigned to your identity
PRINCIPAL_ID=$(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv)
az role assignment list --assignee $PRINCIPAL_ID --output table
```

---

### 3. Key Vault 통합 ✓

이해도를 확인해 보세요:

- [ ] **질문 1**: Key Vault에서 액세스 정책 대신 RBAC를 사용하려면 어떻게 해야 하나요?
  - <strong>답변</strong>: Bicep에서 `enableRbacAuthorization: true` 을 설정합니다.

- [ ] **질문 2**: 관리 ID 인증을 처리하는 Azure SDK 라이브러리는 무엇인가요?
  - <strong>답변</strong>: `@azure/identity` 의 `DefaultAzureCredential` 클래스

- [ ] **질문 3**: Key Vault 비밀은 캐시에 얼마나 오래 유지되나요?
  - <strong>답변</strong>: 애플리케이션에 따라 다르므로 자체 캐싱 전략을 구현해야 합니다.

**실습 확인:**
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

## 보안 모범 사례

### ✅ 권장 사항:

1. **프로덕션에서는 항상 관리 ID 사용**
   ```bicep
   identity: {
     type: 'SystemAssigned'
   }
   ```

2. **최소 권한 RBAC 역할 사용**
   - 가능하면 "Reader" 역할 사용
   - 필요하지 않으면 "Owner" 또는 "Contributor" 사용 지양

3. **타사 키를 Key Vault에 저장**
   ```javascript
   const apiKey = await secretClient.getSecret('ThirdPartyApiKey');
   ```

4. **감사 로깅 활성화** (부분 리소스 조각이며, 자격 증명 모음 및 작업 영역 선언과 병합)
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

5. **개발/스테이징/프로덕션에 각각 다른 ID 사용**
   ```bash
   azd env new dev
   azd env new staging
   azd env new prod
   ```

6. **비밀을 정기적으로 순환**
   - Key Vault 비밀에 만료 날짜 설정
   - Azure Functions로 순환 자동화

### ❌ 금지 사항:

1. **비밀을 하드 코딩하지 않기**
   ```javascript
   // ❌ BAD
   const apiKey = "sk-proj-xxxxxxxxxxxxx";
   ```

2. **프로덕션에서 연결 문자열을 사용하지 않기**
   ```javascript
   // ❌ BAD
   BlobServiceClient.fromConnectionString(process.env.STORAGE_CONNECTION_STRING)
   ```

3. **과도한 권한을 부여하지 않기**
   ```bicep
   // ❌ BAD - too much access
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '8e3af657-a8ff-443c-a75c-2fe8c4bcb635')
   
   // ✅ GOOD - least privilege
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '2a2b9908-6ea1-4ae2-8e65-a410df84e7d1')
   ```

4. **비밀을 로그에 기록하지 않기**
   ```javascript
   // ❌ BAD
   console.log('API Key:', apiKey);
   
   // ✅ GOOD
   console.log('API Key retrieved successfully');
   ```

5. **프로덕션 ID를 여러 환경에서 공유하지 않기**
   ```bicep
   // ❌ BAD - same identity for dev and prod
   // ✅ GOOD - separate identities per environment
   ```

---

## 문제 해결 가이드

### 문제: Azure Storage 액세스 시 "Unauthorized" 발생

**증상:**
```
Error: Unauthorized (403)
AuthorizationPermissionMismatch: This request is not authorized to perform this operation
```

**진단:**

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

**해결 방법:**

1. **올바른 RBAC 역할 부여:**
```bash
STORAGE_ID=$(az storage account show --name mystorageaccount --resource-group rg-myapp --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Storage Blob Data Contributor" \
  --scope $STORAGE_ID
```

2. **전파될 때까지 대기 (5~10분이 걸릴 수 있음):**
```bash
# Check role assignment status
az role assignment list --assignee $PRINCIPAL_ID --scope $STORAGE_ID
```

3. **애플리케이션 코드가 올바른 자격 증명을 사용하는지 확인:**
```javascript
// Make sure you're using DefaultAzureCredential
const credential = new DefaultAzureCredential();
```

---

### 문제: Key Vault 액세스 거부

**증상:**
```
Error: Forbidden (403)
The user, group or application does not have secrets get permission
```

**진단:**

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

**해결 방법:**

1. **Key Vault에서 RBAC 활성화:**
```bash
az keyvault update \
  --name $KV_NAME \
  --enable-rbac-authorization true
```

2. **Key Vault Secrets User 역할 부여:**
```bash
KV_ID=$(az keyvault show --name $KV_NAME --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Key Vault Secrets User" \
  --scope $KV_ID
```

---

### 문제: 로컬에서 DefaultAzureCredential 실패

**증상:**
```
Error: DefaultAzureCredential failed to retrieve a token
CredentialUnavailableError: No credential available
```

**진단:**

```bash
# Check if you're logged in
az account show

# Check Azure CLI authentication
az ad signed-in-user show
```

**해결 방법:**

1. **Azure CLI에 로그인:**
```bash
az login
```

2. **Azure 구독 설정:**
```bash
az account set --subscription "Your Subscription Name"
```

3. **로컬 개발 시 환경 변수 사용:**
```bash
export AZURE_TENANT_ID="your-tenant-id"
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
```

4. **또는 로컬에서 다른 자격 증명 사용:**
```javascript
const { DefaultAzureCredential, AzureCliCredential } = require('@azure/identity');

// Use AzureCliCredential for local dev
const credential = process.env.NODE_ENV === 'production' 
  ? new DefaultAzureCredential()
  : new AzureCliCredential();
```

---

### 문제: 역할 할당 전파에 시간이 너무 오래 걸림

**증상:**
- 역할이 성공적으로 할당됨
- 여전히 403 오류가 발생함
- 간헐적으로 액세스됨 (때로는 작동하고 때로는 작동하지 않음)

**설명:**
Azure RBAC 변경 사항이 전역적으로 전파되는 데 5~10분이 걸릴 수 있습니다.

**해결 방법:**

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

## 비용 고려 사항

### 관리 ID 비용

| 리소스 | 비용 |
|----------|------|
| **관리 ID** | 🆓 <strong>무료</strong> - 요금 없음 |
| **RBAC 역할 할당** | 🆓 <strong>무료</strong> - 요금 없음 |
| **Microsoft Entra ID 토큰 요청** | 🆓 <strong>무료</strong> - 포함됨 |
| **Key Vault 작업** | $작업 10,000건당 0.03 |
| **Key Vault 비밀 스토리지** | 현재 가격을 확인하세요. 비밀별 월간 스토리지 요금이 있다고 가정하지 마세요. |

**관리 ID를 통한 비용 절감 방법:**
- ✅ 서비스 간 인증에 필요한 Key Vault 작업 제거
- ✅ 보안 사고 감소 (자격 증명 유출 방지)
- ✅ 운영 부담 감소 (수동 순환 불필요)

애플리케이션 요청 수는 Key Vault 작업 수와 같지 않습니다. 비밀 읽기 비용은 캐싱 및 순환 패턴에 따라 결정됩니다. ID를 사용해도 컴퓨팅/스토리지 요금은 없어지지 않습니다. 요청 수만으로 월간 절감액을 추정하지 말고 해당 지역의 [Key Vault 가격](https://azure.microsoft.com/pricing/details/key-vault/) 과 Azure 가격 계산기를 확인하세요.

---

## 자세히 알아보기

### 공식 문서
- [Azure Managed Identity](https://learn.microsoft.com/entra/identity/managed-identities-azure-resources/overview)
- [Azure RBAC](https://learn.microsoft.com/azure/role-based-access-control/overview)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/overview)
- [DefaultAzureCredential](https://learn.microsoft.com/dotnet/api/azure.identity.defaultazurecredential)

### SDK 문서
- [@azure/identity (Node.js)](https://www.npmjs.com/package/@azure/identity)
- [Azure.Identity (C#)](https://www.nuget.org/packages/Azure.Identity/)
- [azure-identity (Python)](https://pypi.org/project/azure-identity/)

### 이 과정의 다음 단계
- ← 이전: [구성 관리](configuration.md)
- → 다음: [코드형 인프라](../chapter-04-infrastructure/README.md)
- 🏠 [과정 홈](../../README.md)

### 관련 예제
- [Microsoft Foundry Models 채팅 예제](../../../../examples/azure-openai-chat) - Microsoft Foundry Models에 관리 ID 사용
- [마이크로서비스 예제](../../../../examples/microservices) - 다중 서비스 인증 패턴

---

## 요약

**학습한 내용:**
- ✅ 세 가지 인증 패턴 (연결 문자열, Key Vault, 관리 ID)
- ✅ AZD에서 관리 ID를 활성화하고 구성하는 방법
- ✅ Azure 서비스에 대한 RBAC 역할 할당
- ✅ 타사 비밀을 위한 Key Vault 통합
- ✅ 사용자 할당 ID와 시스템 할당 ID 비교
- ✅ 보안 모범 사례 및 문제 해결

**핵심 요점:**
1. **프로덕션에서는 항상 관리 ID 사용** - 비밀 불필요, 자동 순환
2. **최소 권한 RBAC 역할 사용** - 필요한 권한만 부여
3. **타사 키를 Key Vault에 저장** - 중앙 집중식 비밀 관리
4. **환경별로 ID 분리** - 개발, 스테이징, 프로덕션 격리
5. **감사 로깅 활성화** - 누가 무엇에 액세스했는지 추적

**다음 단계:**
1. 위의 실습 완료
2. 기존 앱을 연결 문자열에서 관리 ID로 마이그레이션
3. 초보자 배포 흐름 다시 살펴보기: [첫 번째 프로젝트](../chapter-01-foundation/first-project.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->