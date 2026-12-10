# 認証パターンとマネージド ID

⏱️ <strong>推定所要時間</strong>: 読了まで45～60分。演習の統合作業には追加の時間を見込んでください | 💰 <strong>コストへの影響</strong>: ID/RBACは無料です。デプロイしたコンピューティング、ストレージ、Key Vaultには料金が発生します | ⭐ <strong>難易度</strong>: 中級

> 2026年11月時点でレビュー済み `azd 1.37.2` (2026年11月)。このレッスンに含まれるのは **統合例の断片であり、ダウンロード可能な完全な `secure-app` テンプレート**. デプロイする前に、参照されているファイルを作成し、対応するインフラストラクチャを用意して、プレースホルダーを置き換えてください。レビュー時にAzureリソースはプロビジョニングしていません。

**📚 学習パス:**
- ← 前へ： [構成管理](configuration.md) - 環境変数とシークレットの管理
- 🎯 <strong>現在のレッスン</strong>: 認証とセキュリティ (マネージド ID、Key Vault、安全なパターン)
- → 次へ： [Infrastructure as Code](../chapter-04-infrastructure/README.md) - リソースのプロビジョニングとデプロイ
- 🏠 [コースのホーム](../../README.md)

---

## 学習内容

このレッスンを終えると、次のことができるようになります。
- Azureの認証パターンを理解する (キー、接続文字列、マネージド ID)
- パスワードレス認証のための **マネージド ID** を実装する
- Azure Key Vaultとの統合でシークレットを **Azure Key Vault** 保護する
- AZDデプロイ用の **ロールベースのアクセス制御 (RBAC)** を構成する
- Container AppsとAzureサービスでセキュリティのベストプラクティスを適用する
- キー ベースの認証からIDベースの認証に移行する

## マネージド IDが重要な理由

### 課題：従来の認証

**マネージド ID導入前:**
```javascript
// ❌ SECURITY RISK: Hardcoded secrets in code
const connectionString = "Server=mydb.database.windows.net;User=admin;Password=P@ssw0rd123";
const storageKey = "xK7mN9pQ2wR5tY8uI0oP3aS6dF1gH4jK...";
const cosmosKey = "C2x7B9n4M1p8Q5w3E6r0T2y5U8i1O4p7...";
```

**問題点:**
- 🔴 <strong>シークレットが露出する</strong> コード、構成ファイル、環境変数内で
- 🔴 <strong>認証情報のローテーションには</strong> コードの変更と再デプロイが必要
- 🔴 <strong>監査が困難</strong> - 誰が、いつ、何にアクセスしたか？
- 🔴 <strong>シークレットの散在</strong> - 複数のシステムにシークレットが散らばる
- 🔴 <strong>コンプライアンス上のリスク</strong> - セキュリティ監査に不合格となる

### 解決策：マネージド ID

**マネージド ID導入後:**
```javascript
// ✅ SECURE: No secrets in code
const credential = new DefaultAzureCredential();
const client = new BlobServiceClient(
  "https://mystorageaccount.blob.core.windows.net",
  credential  // Azure automatically handles authentication
);
```

**メリット:**
- ✅ <strong>コードや構成にシークレットが不要</strong> コードや構成内に
- ✅ <strong>自動ローテーション</strong> - Azureが処理
- ✅ <strong>完全な監査証跡</strong> Microsoft Entra IDのログ内に記録
- ✅ <strong>セキュリティを一元管理</strong> - Azure Portalで管理
- ✅ <strong>コンプライアンスに対応</strong> - セキュリティ標準を満たす

<strong>たとえ</strong>: 従来の認証は、ドアごとに複数の物理キーを持ち歩くようなものです。マネージド IDは、本人に基づいて自動的にアクセスを許可するセキュリティバッジのようなものです。紛失や複製、ローテーションが必要なキーはありません。

---

## アーキテクチャの概要

### マネージド IDを使用した認証フロー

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

### マネージド IDの種類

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

| 機能 | システム割り当て | ユーザー割り当て |
|---------|----------------|---------------|
| <strong>ライフサイクル</strong> | リソースに紐付く | 独立 |
| <strong>作成</strong> | リソースと同時に自動作成 | 手動で作成 |
| <strong>削除</strong> | リソースとともに削除 | リソース削除後も存続 |
| <strong>共有</strong> | 1つのリソースのみ | 複数のリソース |
| <strong>ユースケース</strong> | シンプルなシナリオ | 複数リソースにまたがる複雑なシナリオ |
| <strong>テンプレートでの選択</strong> | インフラストラクチャで定義 | インフラストラクチャで定義 |

---

## 前提条件

### 必要なツール

前のレッスンで、以下がインストール済みであることを確認してください。

```bash
# Verify Azure Developer CLI
azd version
# ✅ Expected: azd version 1.0.0 or higher

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher
```

### Azureの要件

- 有効なAzureサブスクリプション
- 次の操作を行う権限：
  - マネージド IDの作成
  - RBACロールの割り当て
  - Key Vaultリソースの作成
  - Container Appsのデプロイ

### 必要な知識

次のレッスンを完了していること：
- [インストールガイド](../chapter-01-foundation/installation.md) - AZDのセットアップ
- [AZDの基礎](../chapter-01-foundation/azd-basics.md) - 基本概念
- [構成管理](configuration.md) - 環境変数

---

## レッスン1：認証パターンを理解する

### パターン1：接続文字列 (レガシー方式 - 非推奨)

**仕組み:**
```bash
# Connection string contains credentials
STORAGE_CONNECTION_STRING="DefaultEndpointsProtocol=https;AccountName=myaccount;AccountKey=xK7mN9pQ2wR5..."
COSMOS_CONNECTION_STRING="AccountEndpoint=https://myaccount.documents.azure.com:443/;AccountKey=C2x7..."
SQL_CONNECTION_STRING="Server=myserver.database.windows.net;User=admin;Password=P@ssw0rd..."
```

**問題点:**
- ❌ 環境変数からシークレットが見える
- ❌ デプロイシステムのログに記録される
- ❌ ローテーションが難しい
- ❌ アクセスの監査証跡がない

**使用する場面:** 対象サービスでキー ベースの認証が必要な場合。対応している場合はIDを優先してください。それ以外の場合は、キーを安全に保管してローテーションしてください。本番環境でも同様です。

---

### パターン2：Key Vault参照 (より安全)

**仕組み:**
**Bicepの部分的な断片:** 必要なVaultフィールド、Container AppのID、およびその `configuration.secrets` は省略されています。 `secretRef` はContainer Appのシークレット名を指定します。これは <strong>それ自体が</strong> Key Vault URIなのではありません。Key Vaultを使用するには、その名前付きシークレットを次のように定義し、認可された `keyVaultUrl` を指定します。 `identity`.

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

**メリット:**
- ✅ シークレットをKey Vaultに安全に保存
- ✅ シークレットを一元管理
- ✅ コードを変更せずにローテーション可能

**制限事項:**
- ⚠️ 引き続きキーや/パスワードを使用
- ⚠️ Key Vaultへのアクセス管理が必要

**使用する場面:** 接続文字列からマネージド IDへ移行する際の中間ステップ。

---

### パターン3：マネージド ID (ベストプラクティス)

**仕組み:**
**Bicepの部分的なコード:** IDブロックを完全なContainer Appに組み込み、 `storageAccount` とロール定義を指定します。また、ロールの割り当てには決定的な `name`.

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

**アプリケーションコード:**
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

**メリット:**
- ✅ コードにシークレットが不要/構成にも不要
- ✅ 認証情報が自動でローテーション
- ✅ 完全な監査証跡
- ✅ RBACベースのアクセス許可
- ✅ コンプライアンスに対応

**使用する場面:** Microsoft Entra認証に対応したサービスにアクセスする、Azure上でホストされるアプリケーションでは優先してください。

---

### パターン4：サービス プリンシパル (CI/CDと自動化)

Azure内で実行されるリソースには、マネージド IDが最適です。 *Azure内で実行されるリソースにとって*. しかし、 **Azureの外で** 実行されるもの、たとえばビルド エージェント上のCI/CDパイプラインや、対話型ログインを使えないノートPC上のスクリプトはどうでしょうか。そこで使うのが **サービス プリンシパル** です。これは、自動プロセスがサインインに使用できる、独自の認証情報を持つ非人間のIDです。

**仕組み:**

リソース グループをスコープとしてサービス プリンシパルを作成 (最小特権):

```bash
az ad sp create-for-rbac \
  --name "myapp-cicd" \
  --role contributor \
  --scopes "/subscriptions/<sub-id>/resourceGroups/<rg-name>"
```

このコマンドはクライアントID、クライアント シークレット、テナントIDを出力します。azdはこれらを使用して、対話なしでサインインできます。

```bash
azd auth login \
  --client-id "<appId>" \
  --client-secret "<password>" \
  --tenant-id "<tenant>"
```

**フェデレーション資格情報を優先 (OIDCを) シークレットより優先.** 長期間有効なクライアント シークレットの代わりに、フェデレーション資格情報を構成して、パイプラインが短期間有効なトークンを交換するようにします。漏えいやローテーションの心配があるシークレットは不要です。

```bash
azd auth login \
  --client-id "<appId>" \
  --federated-credential-provider "github" \
  --tenant-id "<tenant>"
```

> `azd pipeline config` がこの設定を自動で行います。CIの/CDの手順については、 [第8章](../chapter-08-production/production-ai-practices.md).

**を参照してください。メリット:**
- ✅ Azureの外でも動作 (ビルド エージェント、オンプレミス、他のクラウド)
- ✅ 1つのロールで、単一のリソース グループにスコープを限定可能
- ✅ フェデレーション (OIDC) 方式では保存されたシークレットが不要

**注意点:**
- ⚠️ シークレット ベースの方式では、慎重な保管とローテーションが必要
- ⚠️ シークレットが漏えいすると、SPが実行できる操作は何でも実行されます。スコープを厳しく限定してください

**使用する場面:** CI/CDパイプラインや、マネージド IDを使用できない自動化。常に **フェデレーション/OIDC** 方式をクライアント シークレットより優先し、ワークロードがAzure内で実行される場合は、マネージド IDを優先してください。

**認証情報を安全に保管する:**
- シークレットをコミットしないでください。パイプラインのシークレット ストアを使用してください。 (GitHub Actionsのシークレット、Azure DevOpsの変数グループ / Key Vault).
- SPのスコープは、必要最小限のロールとリソース グループに限定してください。
- 有効期限を設定してローテーションするか、OIDCを使用してシークレット自体をなくしてください。

---

## レッスン2：AZDでマネージド IDを実装する

### 実装手順

次の断片コードは、Container Appプロジェクトにマネージド IDを統合する例です。これらは **そのままコピーして実行できるスターターではありません。**: Storageモジュール、完全なマネージド環境、/レジストリのインフラストラクチャ、Dockerfile、パラメータ ファイルは、ここではすべて提供していません。動作するContainer Appsテンプレートをベースに、レジストリ構成とサービス タグを維持しながら、これらのパターンを統合してください。

### プロジェクト構成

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

### 1. AZDを構成する (azure.yaml)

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

### 2. インフラストラクチャ：マネージド IDを有効にする

**ファイル： `infra/main.bicep`**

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

### 3. システム割り当てIDを持つContainer App

**ファイル： `infra/app/container-app.bicep`**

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

### 4. RBACロール割り当てモジュール

**ファイル： `infra/core/role-assignment.bicep`**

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

### 5. マネージド IDを使うアプリケーション コード

**ファイル： `src/app.js`**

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

**ファイル： `src/package.json`**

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

### 6. デプロイしてテストする

これらのコマンドは、次の条件を満たした後にのみ **実行してください。** 不足しているインフラストラクチャ、Dockerfile、および対応する `main.parameters.json` を自分のプロジェクトで完成させてください。azdは `azd auth login`で認証してください。また、後のAzure CLIチェックのために、別途 `az login` でサインインしてください。記載のエンドポイントはデモ用です。公開する前に適切なアクセス制御を設定してください。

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

**✅ 予想される出力:**
```json
{
  "status": "healthy",
  "authentication": "managed-identity"
}
```

**BLOBアップロードのテスト:**
```bash
curl -X POST $APP_URL/upload
```

**✅ 予想される出力:**
```json
{
  "success": true,
  "blobName": "file-1700404800000.txt",
  "message": "File uploaded using managed identity!"
}
```

**コンテナー一覧のテスト:**
```bash
curl $APP_URL/containers
```

**✅ 予想される出力:**
```json
{
  "containers": ["uploads"],
  "count": 1,
  "message": "Containers listed using managed identity!"
}
```

---

## Azure RBACの一般的なロール

### マネージド ID用の組み込みロールID

| サービス | ロール名 | ロールID | アクセス許可 |
|---------|-----------|---------|-------------|
| **Storage** | Storage Blob Data Reader | `2a2b9908-6ea1-4ae2-8e65-a410df84e7d1` | BLOBとコンテナーの読み取り |
| **Storage** | Storage Blob Data Contributor | `ba92f5b4-2d11-453d-a403-e96b0029c9fe` | BLOBの読み取り、書き込み、削除 |
| **Storage** | Storage Queue Data Contributor | `974c5e8b-45b9-4653-ba55-5f855dd0fb88` | キューの読み取り、書き込み、削除/メッセージ |
| **Key Vault** | Key Vault Secrets User | `4633458b-17de-408a-b874-0445c86b69e6` | シークレットの読み取り |
| **Key Vault** | Key Vault Secrets Officer | `b86a8fe4-44ce-4948-aee5-eccb2c155cd7` | シークレットの読み取り、書き込み、削除 |
| **Cosmos DB** | Cosmos DB Built-in Data Reader | `00000000-0000-0000-0000-000000000001` | Cosmos DBデータの読み取り |
| **Cosmos DB** | Cosmos DB Built-in Data Contributor | `00000000-0000-0000-0000-000000000002` | Cosmos DBデータの読み取り、書き込み |
| **SQL Database** | SQL DB Contributor | `9b7fa17d-e63e-47b0-bb0a-15c516ac86ec` | データベース リソースを管理。SQLデータへのアクセス権は付与されません |
| **Service Bus** | Azure Service Bus Data Owner | `090c5cfd-751d-490a-894a-3ce6f1109419` | メッセージの送信、受信、管理 |

### ロールIDの確認方法

上記のCosmos DB for NoSQLの2つのIDは、 **Cosmosのネイティブなデータ プレーン ロール定義であり、**, Azure RBACのサブスクリプション ロールIDではありません。割り当てには `az cosmosdb sql role assignment create` (または `Microsoft.DocumentDB/databaseAccounts/sqlRoleAssignments`)を使用し、 `az role assignment create`は使用しません。SQLデータへのアクセスには、Entraデータベース ユーザーとSQLアクセス許可が必要です。

```bash
# List all built-in roles
az role definition list --query "[].{Name:roleName, ID:name}" --output table

# Search for specific role
az role definition list --query "[?contains(roleName, 'Storage Blob')].{Name:roleName, ID:name}" --output table

# Get role details
az role definition list --name "Storage Blob Data Contributor"
```

---

## 実践演習

**3つの演習すべてに必要な統合の前提条件:** 自分のプロジェクトで動作するContainer Appテンプレート、対応するBicepリソース、Azure CLI、/azdでのサインイン、および必要なロールを割り当てる権限。これらは手順に沿って既存環境を調整する演習であり、単独で動作するローカル スターターではありません。サンプルのリソース名はデプロイ済みの名前に置き換えてください。

### 演習1：既存アプリでマネージド IDを有効にする ⭐⭐ (中級)

<strong>目標</strong>: 既存のContainer Appデプロイにマネージド IDを追加する

<strong>シナリオ</strong>: 接続文字列を使用するContainer Appがあるとします。マネージド IDを使う方式に変更してください。

<strong>開始時の状態</strong>: 次の構成を持つContainer App：

```bicep
// ❌ Current: Using connection string
env: [
  {
    name: 'STORAGE_CONNECTION_STRING'
    secretRef: 'storage-connection'
  }
]
```

<strong>手順</strong>:

1. **Bicepでマネージド IDを有効にする:**

```bicep
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'myapp'
  identity: {
    type: 'SystemAssigned'  // Add this
  }
  // ... rest of configuration
}
```

2. **Storageへのアクセス権を付与する:**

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

3. **アプリケーション コードを更新する:**

**変更前 (接続文字列):**
```javascript
const { BlobServiceClient } = require('@azure/storage-blob');

const blobServiceClient = BlobServiceClient.fromConnectionString(
  process.env.STORAGE_CONNECTION_STRING
);
```

**変更後 (マネージド ID):**
```javascript
const { DefaultAzureCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');

const credential = new DefaultAzureCredential();
const blobServiceClient = new BlobServiceClient(
  `https://${process.env.STORAGE_ACCOUNT_NAME}.blob.core.windows.net`,
  credential
);
```

4. **環境変数を更新する:**

```bicep
env: [
  {
    name: 'STORAGE_ACCOUNT_NAME'
    value: storageAccountName  // Just the name, no secrets!
  }
  // Remove STORAGE_CONNECTION_STRING
]
```

5. **デプロイしてテストする:**

```bash
# Redeploy
azd up

# Test that it still works
APP_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail -X POST "$APP_URL/upload"
```

**✅ 成功条件:**
- ✅ エラーなくアプリケーションをデプロイできる
- ✅ Storageの操作が動作する (アップロード、一覧表示、ダウンロード)
- ✅ 環境変数に接続文字列がない
- ✅ Azure Portalの「ID」ブレードにIDが表示される

**確認:**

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

<strong>所要時間</strong>: 20～30分

---

### 演習2：ユーザー割り当てIDで複数サービスにアクセスする ⭐⭐⭐ (上級)

<strong>目標</strong>: 複数のContainer Appで共有するユーザー割り当てIDを作成する

<strong>シナリオ</strong>: 同じStorageアカウントとKey Vaultへのアクセスが必要なマイクロサービスが3つあります。

<strong>手順</strong>:

1. **ユーザー割り当てIDを作成する:**

**ファイル： `infra/core/identity.bicep`**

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

2. **ユーザー割り当てIDにロールを割り当てる:**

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

3. **複数の Container App に ID を割り当てる:**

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

4. **アプリケーションコード (すべてのサービスで同じパターンを使用):**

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

各 Container App のランタイムを設定し、 `AZURE_CLIENT_ID` に `userIdentity.outputs.clientId` および `STORAGE_ACCOUNT_NAME` Bicep でストレージ名に設定します。ID を割り当てたり、 `azd env set` を実行したりするだけでは、これらのランタイム値は設定されません。

5. **デプロイして確認する:**

```bash
azd up

# Test all services can access storage
# Replace with the actual ingress URLs reported for your three services
curl --fail -X POST "$API_GATEWAY_URL/upload"
curl --fail -X POST "$PRODUCT_SERVICE_URL/upload"
curl --fail -X POST "$ORDER_SERVICE_URL/upload"
```

**✅ 成功基準:**
- ✅ 3 つのサービスで 1 つの ID を共有
- ✅ すべてのサービスが Storage と Key Vault にアクセスできる
- ✅ 1 つのサービスを削除しても ID が保持される
- ✅ 権限を一元管理できる

**ユーザー割り当て ID のメリット:**
- 管理する ID が 1 つで済む
- サービス間で一貫した権限を設定できる
- サービスを削除しても ID が保持される
- 複雑なアーキテクチャに適している

<strong>所要時間</strong>: 30～40 分

---

### 演習 3：Key Vault シークレットのローテーションを実装する ⭐⭐⭐ (上級)

<strong>目標</strong>: Key Vault にサードパーティ API キーを保存し、マネージド ID を使ってアクセスする

<strong>シナリオ</strong>: アプリで外部 API を呼び出す必要がある (OpenAI、Stripe、SendGrid) には API キーが必要です。

<strong>手順</strong>:

1. **RBAC を使用して Key Vault を作成する:**

**ファイル： `infra/core/keyvault.bicep`**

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

2. **シークレットを Key Vault に保存する:**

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

3. **シークレットを取得するアプリケーションコード:**

**ファイル： `src/config.js`**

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

4. **アプリケーションでシークレットを使用する:**

**ファイル： `src/app.js`**

この <strong>置き換え用アプリケーションのコード断片</strong> には `npm install openai`実際のサードパーティキー、アクセス可能なモデル、および動作中のプロジェクトのインフラストラクチャが必要です。Azure OpenAI デプロイではなく、OpenAI を直接呼び出します。以下のプレースホルダーキーではリクエストを認証できません。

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

5. **デプロイしてテストする:**

```bash
azd up

# Test that API keys work
curl -X POST https://myapp.azurecontainerapps.io/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello AI"}'
```

**✅ 成功基準:**
- ✅ コードや環境変数に API キーが含まれていない
- ✅ アプリケーションが Key Vault からキーを取得する
- ✅ サードパーティ API が正しく動作する
- ✅ コードを変更せずにキーをローテーションできる

**シークレットをローテーションする:**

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

<strong>所要時間</strong>: 25～35 分

---

## 理解度チェック

### 1. 認証パターン ✓

理解度を確認しましょう：

- [ ] **Q1**: 主な認証パターンを 3 つ挙げてください。 
  - **A**: 接続文字列 (レガシー)、Key Vault 参照 (移行段階)、マネージド ID (推奨)

- [ ] **Q2**: マネージド ID が接続文字列より優れているのはなぜですか？
  - **A**: コードにシークレットを含めず、自動ローテーションが可能で、完全な監査証跡があり、RBAC 権限を使用できるため

- [ ] **Q3**: システム割り当て ID ではなく、ユーザー割り当て ID を使うのはどのような場合ですか？
  - **A**: 複数のリソースで ID を共有する場合、または ID のライフサイクルをリソースのライフサイクルから独立させる場合

**実践での確認:**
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

### 2. RBAC と権限 ✓

理解度を確認しましょう：

- [ ] **Q1**: 「Storage Blob Data Contributor」のロール ID は何ですか？
  - **A**: `ba92f5b4-2d11-453d-a403-e96b0029c9fe`

- [ ] **Q2**: 「Key Vault Secrets User」で付与される権限は何ですか？
  - **A**: シークレットへの読み取り専用アクセス (作成、更新、削除はできない)

- [ ] **Q3**: Container App に Azure SQL へのアクセス権を付与するには、どうすればよいですか？
  - **A**: Microsoft Entra 認証を構成し、その ID をデータベースユーザーとして作成して、必要な SQL 権限を付与します。「SQL DB Contributor」は Azure リソースを管理するだけで、クエリの実行を許可するものではありません。

**実践での確認:**
```bash
# Find specific role
az role definition list --name "Storage Blob Data Contributor"

# Check what roles are assigned to your identity
PRINCIPAL_ID=$(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv)
az role assignment list --assignee $PRINCIPAL_ID --output table
```

---

### 3. Key Vault の統合 ✓

理解度を確認しましょう：

- [ ] **Q1**: アクセス ポリシーではなく、Key Vault で RBAC を有効にするにはどうしますか？
  - **A**: Bicep で `enableRbacAuthorization: true` を設定する

- [ ] **Q2**: マネージド ID 認証を処理する Azure SDK ライブラリは何ですか？
  - **A**: `@azure/identity` を使用する `DefaultAzureCredential` クラス

- [ ] **Q3**: Key Vault のシークレットはキャッシュにどのくらいの期間保持されますか？
  - **A**: アプリケーションによって異なります。独自のキャッシュ戦略を実装してください

**実践での確認:**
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

## セキュリティのベストプラクティス

### ✅ 推奨事項：

1. **本番環境では必ずマネージド ID を使用する**
   ```bicep
   identity: {
     type: 'SystemAssigned'
   }
   ```

2. **最小権限の RBAC ロールを使用する**
   - 可能な限り「Reader」ロールを使用する
   - 必要がない限り「Owner」または「Contributor」を避ける

3. **サードパーティのキーを Key Vault に保存する**
   ```javascript
   const apiKey = await secretClient.getSecret('ThirdPartyApiKey');
   ```

4. <strong>監査ログを有効にする</strong> (部分的なリソース断片です。使用中の Key Vault とワークスペースの宣言に統合してください)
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

5. **開発環境では異なる ID を使用する/ステージング環境/本番環境**
   ```bash
   azd env new dev
   azd env new staging
   azd env new prod
   ```

6. <strong>シークレットを定期的にローテーションする</strong>
   - Key Vault のシークレットに有効期限を設定する
   - Azure Functions を使ってローテーションを自動化する

### ❌ 禁止事項：

1. <strong>シークレットをハードコードしない</strong>
   ```javascript
   // ❌ BAD
   const apiKey = "sk-proj-xxxxxxxxxxxxx";
   ```

2. <strong>本番環境で接続文字列を使用しない</strong>
   ```javascript
   // ❌ BAD
   BlobServiceClient.fromConnectionString(process.env.STORAGE_CONNECTION_STRING)
   ```

3. <strong>過剰な権限を付与しない</strong>
   ```bicep
   // ❌ BAD - too much access
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '8e3af657-a8ff-443c-a75c-2fe8c4bcb635')
   
   // ✅ GOOD - least privilege
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '2a2b9908-6ea1-4ae2-8e65-a410df84e7d1')
   ```

4. <strong>シークレットをログに記録しない</strong>
   ```javascript
   // ❌ BAD
   console.log('API Key:', apiKey);
   
   // ✅ GOOD
   console.log('API Key retrieved successfully');
   ```

5. **本番環境の ID を環境間で共有しない**
   ```bicep
   // ❌ BAD - same identity for dev and prod
   // ✅ GOOD - separate identities per environment
   ```

---

## トラブルシューティングガイド

### 問題：「Unauthorized」エラーが発生して Azure Storage にアクセスできない

**症状:**
```
Error: Unauthorized (403)
AuthorizationPermissionMismatch: This request is not authorized to perform this operation
```

**診断:**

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

**解決策:**

1. **正しい RBAC ロールを付与する:**
```bash
STORAGE_ID=$(az storage account show --name mystorageaccount --resource-group rg-myapp --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Storage Blob Data Contributor" \
  --scope $STORAGE_ID
```

2. **反映を待つ (反映に 5～10 分かかることがあります):**
```bash
# Check role assignment status
az role assignment list --assignee $PRINCIPAL_ID --scope $STORAGE_ID
```

3. **アプリケーションコードで正しい資格情報が使われていることを確認する:**
```javascript
// Make sure you're using DefaultAzureCredential
const credential = new DefaultAzureCredential();
```

---

### 問題：Key Vault へのアクセスが拒否される

**症状:**
```
Error: Forbidden (403)
The user, group or application does not have secrets get permission
```

**診断:**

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

**解決策:**

1. **Key Vault で RBAC を有効にする:**
```bash
az keyvault update \
  --name $KV_NAME \
  --enable-rbac-authorization true
```

2. **Key Vault Secrets User ロールを付与する:**
```bash
KV_ID=$(az keyvault show --name $KV_NAME --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Key Vault Secrets User" \
  --scope $KV_ID
```

---

### 問題：DefaultAzureCredential がローカルで失敗する

**症状:**
```
Error: DefaultAzureCredential failed to retrieve a token
CredentialUnavailableError: No credential available
```

**診断:**

```bash
# Check if you're logged in
az account show

# Check Azure CLI authentication
az ad signed-in-user show
```

**解決策:**

1. **Azure CLI にログインする:**
```bash
az login
```

2. **Azure サブスクリプションを設定する:**
```bash
az account set --subscription "Your Subscription Name"
```

3. **ローカル開発では、環境変数を使用する:**
```bash
export AZURE_TENANT_ID="your-tenant-id"
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
```

4. **またはローカルでは別の資格情報を使用する:**
```javascript
const { DefaultAzureCredential, AzureCliCredential } = require('@azure/identity');

// Use AzureCliCredential for local dev
const credential = process.env.NODE_ENV === 'production' 
  ? new DefaultAzureCredential()
  : new AzureCliCredential();
```

---

### 問題：ロールの割り当てが反映されるまで時間がかかる

**症状:**
- ロールの割り当ては正常に完了している
- それでも 403 エラーが発生する
- アクセスが不安定 (動作することもあれば、しないこともある)

**説明:**
Azure RBAC の変更が全体に反映されるまで、5～10 分かかることがあります。

**解決策:**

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

## コストに関する考慮事項

### マネージド ID のコスト

| リソース | コスト |
|----------|------|
| **マネージド ID** | 🆓 <strong>無料</strong> - 料金なし |
| **RBAC ロールの割り当て** | 🆓 <strong>無料</strong> - 料金なし |
| **Microsoft Entra ID トークン要求** | 🆓 <strong>無料</strong> - 料金に含まれる |
| **Key Vault の操作** | $10,000 回の操作あたり 0.03 ドル |
| **Key Vault のシークレット ストレージ** | 現在の料金を確認してください。シークレットごとに月額の保存料金がかかると決めつけないでください |

**マネージド ID によるコスト削減効果：:**
- ✅ サービス間認証で Key Vault を操作する必要がなくなる
- ✅ セキュリティ インシデントが減る (認証情報の漏えいがなくなる)
- ✅ 運用負荷が軽減される (手動でのローテーションが不要になる)

アプリケーションのリクエスト数と Key Vault の操作数は一致しません。シークレットの読み取りコストは、キャッシュとローテーションのパターンによって決まります。ID を使用しても、コンピューティング料金や/ストレージ料金はなくなりません。リクエスト数だけから月額の節約額を推測せず、利用リージョンの [Key Vault の料金](https://azure.microsoft.com/pricing/details/key-vault/) と Azure 料金計算ツールを確認してください。

---

## 詳細情報

### 公式ドキュメント
- [Azure マネージド ID](https://learn.microsoft.com/entra/identity/managed-identities-azure-resources/overview)
- [Azure RBAC](https://learn.microsoft.com/azure/role-based-access-control/overview)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/overview)
- [DefaultAzureCredential](https://learn.microsoft.com/dotnet/api/azure.identity.defaultazurecredential)

### SDK ドキュメント
- [@azure/identity (Node.js)](https://www.npmjs.com/package/@azure/identity)
- [Azure.Identity (C#)](https://www.nuget.org/packages/Azure.Identity/)
- [azure-identity (Python)](https://pypi.org/project/azure-identity/)

### このコースの次のステップ
- ← 前へ： [構成管理](configuration.md)
- → 次へ： [Infrastructure as Code](../chapter-04-infrastructure/README.md)
- 🏠 [コースのホーム](../../README.md)

### 関連するサンプル
- [Microsoft Foundry Models のチャット サンプル](../../../../examples/azure-openai-chat) - Microsoft Foundry Models でマネージド ID を使用
- [マイクロサービスのサンプル](../../../../examples/microservices) - 複数サービス間の認証パターン

---

## まとめ

**学習した内容：:**
- ✅ 3 つの認証パターン (接続文字列、Key Vault、マネージド ID)
- ✅ AZD でマネージド ID を有効化して構成する方法
- ✅ Azure サービス向けの RBAC ロールの割り当て
- ✅ サードパーティのシークレット向け Key Vault 統合
- ✅ ユーザー割り当て ID とシステム割り当て ID
- ✅ セキュリティのベストプラクティスとトラブルシューティング

**重要なポイント:**
1. **本番環境では必ずマネージド ID を使用する** - シークレット不要、自動ローテーション
2. **最小権限の RBAC ロールを使用する** - 必要な権限だけを付与する
3. **サードパーティのキーを Key Vault に保存する** - シークレットを一元管理する
4. **環境ごとに ID を分ける** - 開発、ステージング、本番環境を分離する
5. <strong>監査ログを有効にする</strong> - 誰が何にアクセスしたかを追跡する

**次のステップ:**
1. 上記の実践演習を完了する
2. 既存のアプリを接続文字列からマネージド ID に移行する
3. 初心者向けのデプロイ手順をもう一度確認する： [最初のプロジェクト](../chapter-01-foundation/first-project.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->