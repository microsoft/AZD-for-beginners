# 配置指南

**章节导航:**
- **📚 课程主页**: [AZD 入门](../../README.md)
- **📖 当前章节**: 第 3 章 - 配置与身份验证
- **⬅上一篇**: [你的第一个项目](../chapter-01-foundation/first-project.md)
- **➡下一篇**: [部署指南](../chapter-04-infrastructure/deployment-guide.md)
- **🚀 下一章**: [第 4 章：基础设施即代码](../chapter-04-infrastructure/deployment-guide.md)

## 简介

> 已对照以下版本审阅： `azd 1.37.2` (2026 年 11 月)。Bash 命令假定项目已使用 azd 初始化。除非明确说明是完整文件，否则 YAML/Bicep 代码片段需要合并到对应的项目文件中，不能作为独立项目运行。

本综合指南涵盖 Azure Developer CLI 配置的各个方面，帮助你优化开发和部署工作流。你将了解配置层级、环境管理、身份验证方法以及高级配置模式，从而高效、安全地部署 Azure 资源。

## 学习目标

完成本课程后，你将：
- 掌握 azd 配置层级，了解设置的优先顺序
- 有效配置全局设置和项目专属设置
- 管理具有不同配置的多个环境
- 实现安全的身份验证和授权模式
- 了解适用于复杂场景的高级配置模式

## 学习成果

完成本课程后，你将能够：
- 配置 azd 以优化开发工作流
- 设置和管理多个部署环境
- 实施安全的配置管理实践
- 排查配置相关问题
- 根据组织的具体要求自定义 azd 的行为

本综合指南涵盖 Azure Developer CLI 配置的各个方面，帮助你优化开发和部署工作流。

## 了解 azd 项目中的 AI 代理

如果你刚接触 AI 代理，可以通过以下简单方式理解它们在 azd 中的作用。

### 什么是代理？

代理是一种能够接收请求、进行推理并采取行动的软件，通常会调用 AI 模型、查询数据或调用其他服务。在 azd 项目中，代理只是另一个 <strong>服务</strong> 与 Web 前端或 API 后端并列。

### 代理如何融入 azd 项目结构

azd 项目由三个层组成： <strong>基础设施</strong>, <strong>代码</strong>, 和 <strong>配置</strong>. 代理与其他服务一样接入这些层：

| 层 | 在传统应用中的作用 | 对代理的作用 |
|-------|-------------------------------------|---------------------------|
| <strong>基础设施</strong> (`infra/`) | 预配 Web 应用和数据库 | 预配 AI 模型终结点、搜索索引或代理宿主 |
| <strong>代码</strong> (`src/`) | 包含前端和 API 源代码 | 包含代理逻辑和提示词定义 |
| <strong>配置</strong> (`azure.yaml`) | 列出服务及其托管目标 | 将代理列为一项服务，并指向其代码和宿主 |

### 作用： `azure.yaml`

现在不需要记住语法。从概念上说， `azure.yaml` 是你向 azd 说明以下内容的文件： *"以下是构成我的应用的服务，以及它们的代码所在位置."*

当项目包含 AI 代理时， `azure.yaml` 只需将该代理列为一项服务。azd 随后便知道要预配合适的基础设施 (例如 Microsoft Foundry Models 终结点或用于托管代理的 Container App) 并部署代理代码，就像部署 Web 应用或 API 一样。

这意味着你无需学习本质上全新的内容。如果你了解 azd 如何管理 Web 服务，就已经了解它如何管理代理。

## 配置层级

azd 有多个不同的配置位置，而不是统一的覆盖层：
- <strong>全局用户首选项</strong>: `~/.azd/config.json`，由以下命令管理： `azd config`.
- <strong>项目定义</strong>: `azure.yaml` 指定服务、基础设施和钩子。
- <strong>本地环境选择</strong>: `.azure/config.json`.
- <strong>各环境的值</strong>: `.azure/<name>/.env`，由以下命令管理： `azd env`；其他设置位于该环境的 `config.json`.
- <strong>标志和进程变量</strong>: 仅覆盖特定命令/提供程序支持的设置。

任意 `azd env set` 值不会自动成为基础设施参数或已部署应用的设置。请在参数文件、受支持的服务配置或钩子中显式引用它。

## 全局配置

### 设置全局默认值
```bash
# Set default subscription
azd config set defaults.subscription "12345678-1234-1234-1234-123456789abc"

# Set default location
azd config set defaults.location "eastus2"

# View all global configuration
azd config show

# Remove a configuration
azd config unset defaults.location
```

### 常见全局设置
```bash
# Discover supported settings instead of inventing configuration keys
azd config options
azd config list-alpha

# Explicit opt-in only: use Azure CLI credentials rather than azd's default login
azd config set auth.useAzCliAuth true
# Restore azd's default credential behavior
azd config unset auth.useAzCliAuth

# Use per-command flags for supported behavior
azd show --output json
azd deploy --timeout 1800   # seconds; stops waiting, not the Azure-side deployment
```

## 🏗️ 项目配置

### azure.yaml 结构
文件 `azure.yaml` 是 azd 项目的核心：

```yaml
# Minimum configuration
name: my-awesome-app
metadata:
  template: my-template@1.0.0

# Service definitions
services:
  # Frontend service
  web:
    project: ./src/web              # Source code location
    language: js                    # Programming language
    host: appservice               # Azure service type
    dist: dist                     # Build output directory
    
  # Backend API service  
  api:
    project: ./src/api
    language: python
    host: containerapp
    docker:
      context: .
      path: Dockerfile
    
# Infrastructure configuration
infra:
  provider: bicep                   # Infrastructure provider
  path: ./infra                    # Infrastructure code location

# Deployment hooks
hooks:
  preprovision:                    # Before infrastructure deployment
    shell: sh
    run: |
      echo "Preparing infrastructure..."
      ./scripts/validate-config.sh
      
  postprovision:                   # After infrastructure deployment
    shell: pwsh
    run: |
      Write-Host "Infrastructure deployed successfully"
      ./scripts/setup-database.ps1
      
  predeploy:                       # Before application deployment
    shell: sh
    run: |
      echo "Building application..."
      npm run build
      
  postdeploy:                      # After application deployment
    shell: sh
    run: |
      echo "Running post-deployment tests..."
      npm run test:integration

# Pipeline configuration
pipeline:
  provider: github                 # CI/CD provider
  variables:
    - AZURE_CLIENT_ID
    - AZURE_TENANT_ID
  secrets:
    - AZURE_CLIENT_SECRET
```

这是一个 <strong>项目定义示例</strong>, 而不是现成的入门项目。运行前，请创建所引用的源代码目录、钩子脚本、包脚本和匹配的 `infra/main.bicep`/`main.parameters.json` 。数据库应放在基础设施中； `postgres` 不是内置的服务宿主。基础设施参数应放在提供程序的参数文件中，而不是 `infra.parameters`.

### 服务配置选项

#### 宿主类型
```yaml
services:
  web-static:
    host: staticwebapp           # Azure Static Web Apps
    
  web-dynamic:
    host: appservice            # Azure App Service
    
  api-containers:
    host: containerapp          # Azure Container Apps
    
  api-functions:
    host: function              # Azure Functions
    
  api-spring:
    host: springapp             # Azure Spring Apps
```

#### 特定语言的构建钩子

以下服务片段演示了钩子；请将它们与各服务实际的 `project` 和 `host`. `buildCommand` 和 `startCommand` 不是通用的 azd 服务属性。请在应用、Dockerfile 或宿主基础设施中配置启动方式。

```yaml
services:
  node-app:
    project: ./src/node
    host: appservice
    language: js
    hooks:
      prepackage:
        shell: sh
        run: npm run build
    
  python-app:
    project: ./src/python
    host: appservice
    language: python
    
  dotnet-app:
    project: ./src/dotnet
    host: appservice
    language: csharp
    
  java-app:
    project: ./src/java
    host: appservice
    language: java
```

## 🌟 环境管理

### 创建环境
```bash
# Create a new environment
azd env new development

# Create with specific location
azd env new staging --location "westus2"

# Create from template
azd env new production --subscription "prod-sub-id" --location "eastus"
```

### 环境配置
核心环境值位于 `.azure/<env-name>/.env`中，包括 `AZURE_ENV_NAME`, `AZURE_SUBSCRIPTION_ID`和 `AZURE_LOCATION`。使用 `azd env config get/set` 存放其他环境 JSON 设置。以下 JSON 表示的是 <strong>概念性的应用状态</strong>, 而不是 azd 配置架构；不要将其复制到 azd 文件中：

```json
{
  "version": 1,
  "environmentName": "development",
  "subscriptionId": "12345678-1234-1234-1234-123456789abc",
  "location": "eastus2",
  "resourceGroupName": "rg-myapp-dev-eastus2",
  "services": {
    "web": {
      "resourceId": "/subscriptions/.../resourceGroups/.../providers/Microsoft.Web/sites/web-abc123",
      "endpoints": ["https://web-abc123.azurewebsites.net"]
    },
    "api": {
      "resourceId": "/subscriptions/.../resourceGroups/.../providers/Microsoft.App/containerApps/api-def456",
      "endpoints": ["https://api-def456.azurecontainerapps.io"]
    }
  }
}
```

### 环境变量

**仅用于明文演示.** 普通 `azd env set` 值会写入 `.azure/<name>/.env` ，并可能被读取命令输出。不要将示例 API 密钥用作真实凭据。对于机密，请使用 `azd env set-secret` 并显式配置运行时接入。

```bash
# Set environment-specific variables
azd env set DATABASE_URL "postgresql://user:pass@host:5432/db"
azd env set API_KEY "secret-api-key"
azd env set DEBUG "true"

# View environment variables
azd env get-values

# Expected output:
# DATABASE_URL=postgresql://user:pass@host:5432/db
# API_KEY=secret-api-key
# DEBUG=true

# Remove environment variable
azd env unset DEBUG

# Verify removal
azd env get-values | grep DEBUG
# (should return nothing)
```

### 环境模板
在项目根目录中创建一个 **不含机密、手动维护的** `.env.example` 以便统一设置。azd 不会自动加载名为以下名称的文件： `env.template`:
```bash
# Required variables
AZURE_SUBSCRIPTION_ID=
AZURE_LOCATION=

# Application settings
DATABASE_NAME=
API_BASE_URL=
STORAGE_ACCOUNT_NAME=

# Optional development settings
DEBUG=false
LOG_LEVEL=info
```

### 在团队中共享环境

当多人共同开发一个项目时，需要就以下内容达成一致： **哪些内容随代码仓库共享，哪些内容保留在本地**. azd 将每个环境保存在一个 `.azure/` 文件夹中，其中并非所有内容都应提交。

**内容： `.azure/`:**

```
.azure/
├── config.json              # which env is currently selected (local)
└── <env-name>/
    ├── config.json          # additional environment settings
    └── .env                 # subscription, location, outputs; may contain secrets!
```

**应由 gitignore 忽略的内容.** azd 默认的 `.gitignore` 已排除 `.azure/`。请保持这一设置，因为 `.env` 文件可能包含机密，而资源 ID 特定于预配资源的人员。每位团队成员都应在本地创建 <strong>自己的</strong> 环境：

```bash
# Every developer runs this once to get their own isolated environment
azd env new dev-alice
azd up
```

**切换环境.** 管理多个环境的开发人员应在运行命令前选择活动环境：

```bash
azd env list                 # see all local environments and which is default
azd env select staging       # make 'staging' the active environment
azd env get-values           # confirm you're pointed at the right one
```

**向团队提供非机密默认值.** 将 `.env.example` 提交到被忽略的 `.azure/` 目录之外。新团队成员将其复制为本地被忽略的文件，填写值，然后使用以下命令显式导入： `azd env set --file <local-file>`。切勿用空占位值导入并覆盖正常工作的环境。

**CI/CD 中的环境.** 流水线不会读取本地的 `.azure/` 文件夹。请改为将环境值作为流水线变量/机密提供，azd 会从进程环境中读取它们：

```bash
# In CI, azd reads these from the environment, not from .azure/
export AZURE_ENV_NAME=production
export AZURE_LOCATION=eastus2
export AZURE_SUBSCRIPTION_ID="<sub-id>"
azd provision --no-prompt
azd deploy --no-prompt
```

> **经验法则:** 基础设施代码 (`infra/`, `azure.yaml`) 在 Git 中共享；环境 <em>状态和机密</em> (`.azure/`) 则由各个开发人员和流水线分别持有。 `azd pipeline config` 会自动为你设置流水线变量。

## 🔐 身份验证配置

### Azure CLI 集成
```bash
# Explicit opt-in; NOT the default
azd config set auth.useAzCliAuth true

# Login with specific tenant
az login --tenant "<tenant-id>"

# Set default subscription
az account set --subscription "<subscription-id>"
```

### 服务主体身份验证
适用于 CI/CD 流水线：
```bash
# Set environment variables
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
export AZURE_TENANT_ID="your-tenant-id"

# Authenticate azd explicitly (prefer pipeline federation over a long-lived secret)
azd auth login --client-id "$AZURE_CLIENT_ID" \
  --client-secret "$AZURE_CLIENT_SECRET" --tenant-id "$AZURE_TENANT_ID"
```

### 托管标识
适用于 Azure 托管的环境：
```bash
# Enable managed identity authentication
azd auth login --managed-identity
# Alternative: choose an identity assigned to the host by client ID
azd auth login --managed-identity --client-id "<managed-identity-client-id>"
```

## 🏗️ 基础设施配置

### Bicep 参数
在以下文件中配置基础设施参数： `infra/main.parameters.json`:
```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": {
      "value": "${AZURE_ENV_NAME}"
    },
    "location": {
      "value": "${AZURE_LOCATION}"
    },
    "appServiceSkuName": {
      "value": "B1"
    },
    "databaseSkuName": {
      "value": "Standard_B1ms"
    }
  }
}
```

### Terraform 配置
对于 Terraform 项目，azd 会替换以下文件中的占位符： `infra/main.tfvars.json`。这些名称必须与已声明的 Terraform 输入变量匹配：
```json
{
  "environment_name": "${AZURE_ENV_NAME}",
  "location": "${AZURE_LOCATION}",
  "app_service_sku": "B1"
}
```

## 🚀 部署配置

### 构建配置
```yaml
# In azure.yaml
services:
  web:
    project: ./src/web
    host: appservice
    language: js
    dist: build
    hooks:
      prepackage:
        shell: sh
        run: |
          set -e
          NODE_ENV=production REACT_APP_API_URL="$API_URL" npm run build:prod
    
  api:
    project: ./src/api
    host: appservice
    language: python
    hooks:
      prepackage:
        shell: sh
        run: |
          set -e
          python -m pip install -r requirements.txt
          PYTHONPATH=src python -m pytest tests/
```

### Docker 配置
```yaml
services:
  api:
    project: ./src/api
    host: containerapp
    docker:
      context: .
      path: Dockerfile
      buildArgs:
        - NODE_ENV=production
        - API_VERSION=v1.0.0
```
路径相对于服务项目。Dockerfile 必须声明它使用的所有 `ARG` 值。对于多阶段构建，请将可部署阶段放在最后，或使用自定义打包工作流； `docker.target` 不是所审阅架构支持的属性。

## 🔧 高级配置

### 自定义资源命名
```yaml
# azure.yaml fragment: override resource-group discovery where appropriate
resourceGroup: rg-${AZURE_ENV_NAME}
```

在 Bicep/Terraform 中定义实际资源名称，并确保资源组的创建与此设置保持一致。不存在通用的 `naming.storageAccount` 或 `naming.keyVault` 配置键。

### 网络配置
```json
{
  "vnetAddressPrefix": { "value": "10.0.0.0/16" },
  "subnetAddressPrefix": { "value": "10.0.1.0/24" },
  "enablePrivateEndpoints": { "value": true }
}
```

将这些 <strong>示例参数条目</strong> 合并到 `infra/main.parameters.json` 中的 `parameters`下，并在 Bicep 中声明和使用相应的参数。它们本身不会产生任何效果。

### 监视配置
在 Bicep/Terraform 中预配 Application Insights 和 Log Analytics，并在 SDK 中配置应用遥测。不存在可创建这些资源的通用顶级 `monitoring` 块，位于 `azure.yaml` 中。请参阅 [监视基础设施](../chapter-04-infrastructure/provisioning.md#-monitoring-and-observability).

## 🎯 特定环境的配置

### 开发环境
```bash
# .azure/development/.env
DEBUG=true
LOG_LEVEL=debug
ENABLE_HOT_RELOAD=true
MOCK_EXTERNAL_APIS=true
```

### 预发布环境
```bash
# .azure/staging/.env
DEBUG=false
LOG_LEVEL=info
ENABLE_MONITORING=true
USE_PRODUCTION_APIS=true
```

### 生产环境
```bash
# .azure/production/.env
DEBUG=false
LOG_LEVEL=error
ENABLE_MONITORING=true
ENABLE_SECURITY_HEADERS=true
```

## 🔍 配置验证

### 验证配置
```bash
# Inspect supported global settings and current project
azd config options
azd show

# Test environment variables
azd env get-values

# Validate infrastructure
azd provision --preview
```

### 配置脚本
在以下位置创建验证脚本： `scripts/`:

```bash
#!/bin/bash
# scripts/validate-config.sh

echo "Validating configuration..."

# Check required environment variables
if [ -z "$AZURE_SUBSCRIPTION_ID" ]; then
  echo "Error: AZURE_SUBSCRIPTION_ID not set"
  exit 1
fi

# Ask azd to load the project (not full schema or infrastructure validation)
if ! azd show --output json; then
  echo "Error: Could not load the azd project"
  exit 1
fi

echo "Configuration validation passed!"
```

## 🎓 最佳实践

### 1. 使用环境变量
```yaml
# Good: Use environment variables
database:
  connectionString: ${DATABASE_CONNECTION_STRING}

```

避免硬编码敏感值 (独立的示例配置，不是同一个 `database` 文件中的第二个键):

```yaml
# Avoid: Hardcode sensitive values
database:
  connectionString: "Server=myserver;Database=mydb;User=myuser;Password=mypassword"
```

### 2. 整理配置文件
```
.azure/
├── config.json              # Global project config
├── development/
│   ├── config.json         # Dev environment config
│   └── .env                # Dev environment variables
├── staging/
│   ├── config.json         # Staging environment config
│   └── .env                # Staging environment variables
└── production/
    ├── config.json         # Production environment config
    └── .env                # Production environment variables
```

### 3. 版本控制注意事项
```bash
# .gitignore
.azure/*/config.json         # Environment configs (contain resource IDs)
.azure/*/.env               # Environment variables (may contain secrets)
.env                        # Local environment file
```

### 4. 配置文档
在以下文件中记录配置： `CONFIG.md`:
```markdown
# Configuration Guide

## Required Environment Variables
- `DATABASE_CONNECTION_STRING`: Connection string for the database
- `API_KEY`: API key for external service
- `STORAGE_ACCOUNT_KEY`: Azure Storage account key

## Environment-Specific Settings
- Development: Uses local database, debug logging enabled
- Staging: Uses staging database, info logging
- Production: Uses production database, error logging only
```

## 🎯 动手练习

### 练习 1：多环境配置 (15 分钟)

<strong>目标</strong>: 创建并配置三个具有不同值的本地环境。从已初始化的项目开始；如果这些名称已存在，请使用未使用的名称。这些应用专属值不会更改遥测/运行时设置，除非模板使用了它们。

```bash
# Create development environment
azd env new dev
azd env set LOG_LEVEL debug
azd env set ENABLE_TELEMETRY false
azd env set APP_INSIGHTS_SAMPLING 100

# Create staging environment
azd env new staging
azd env set LOG_LEVEL info
azd env set ENABLE_TELEMETRY true
azd env set APP_INSIGHTS_SAMPLING 50

# Create production environment
azd env new production
azd env set LOG_LEVEL error
azd env set ENABLE_TELEMETRY true
azd env set APP_INSIGHTS_SAMPLING 10

# Verify each environment
azd env select dev && azd env get-values
azd env select staging && azd env get-values
azd env select production && azd env get-values
```

**成功标准:**
- [ ] 成功创建三个环境
- [ ] 每个环境都有独特的配置
- [ ] 可以在环境之间切换而不出错
- [ ] `azd env list` 显示所有三个环境

### 练习 2：Key Vault 机密引用 (10–20 分钟)

<strong>目标</strong>: 存储 Key Vault 引用，而不是明文。 **起始条件:** 已初始化的环境、Azure 登录状态，以及对 Key Vault 的访问权限，且有权创建/读取一个测试机密。保管库操作可能产生费用。

```bash
# Follow the interactive prompts; use a dummy training value, not a production key
azd env set-secret TRAINING_API_KEY

# Set non-secret config
azd env set DB_HOST "mydb.postgres.database.azure.com"
azd env set DB_NAME "production_db"

# Inspect .azure/<environment>/.env locally: TRAINING_API_KEY should
# contain an azd Key Vault reference, not the dummy secret text.
# Do not print resolved values in CI or shared terminal logs.
```

**成功标准:**
- [ ] 交互式命令显示所选的保管库和机密引用
- [ ] 本地 `.env` 包含引用而不是测试机密
- [ ] 能够说明仍需配置运行时标识/RBAC 和使用方式

**常见问题:** 403 错误需要正确的保管库数据平面角色，并需要等待权限传播； `azd env set ... --secret` 不是有效命令。不能假定普通 `get-values`/`get-value` 输出已脱敏。使用以下命令移除练习用引用： `azd env unset TRAINING_API_KEY`；这不会删除保管库中的机密，如果是你创建的，需要单独清理。

## 后续步骤

- [你的第一个项目](../chapter-01-foundation/first-project.md) - 在实践中应用配置
- [部署指南](../chapter-04-infrastructure/deployment-guide.md) - 使用配置进行部署
- [预配资源](../chapter-04-infrastructure/provisioning.md) - 适用于生产环境的配置

## 参考资料

- [azd 配置参考](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [azure.yaml 架构](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-schema)
- [环境变量](https://learn.microsoft.com/azure/developer/azure-developer-cli/manage-environment-variables)

---

**章节导航:**
- **📚 课程主页**: [AZD 初学者指南](../../README.md)
- **📖 当前章节**: 第 3 章 - 配置与身份验证
- **⬅️ 上一章**: [你的第一个项目](../chapter-01-foundation/first-project.md)
- **➡️ 下一章**: [第 4 章：基础设施即代码](../chapter-04-infrastructure/deployment-guide.md)
- <strong>下一课</strong>: [身份验证与安全](authsecurity.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->