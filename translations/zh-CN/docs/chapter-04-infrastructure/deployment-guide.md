# 部署指南 - 精通 AZD 部署

**章节导航:**
- **📚 课程主页**: [AZD 初学者教程](../../README.md)
- **📖 当前章节**: 第 4 章 - 基础设施即代码与部署
- **⬅️ 上一章**: [第 3 章：配置](../chapter-03-configuration/configuration.md)
- **➡️ 下一节**: [预配资源](provisioning.md)
- **🧩 本章其他内容**: [编写自己的模板](custom-templates.md)
- **🚀 下一章**: [第 5 章：多智能体 AI 解决方案](../../examples/retail-scenario.md)

## 简介

> 审查时所依据的版本： `azd 1.37.2` (2026 年 11 月)。命令使用 Bash；JSON 示例需要 `jq`。除了明确初始化的 todo 练习外，高级示例均为 <strong>集成代码片段</strong>: 请自行提供源代码、基础设施、测试和脚本。本次审查未执行任何 Azure 部署。

本综合指南涵盖使用 Azure Developer CLI 部署应用所需的所有知识，从基本的单命令部署到使用自定义钩子、多个环境和 CI/CD 集成的高级生产场景。通过实用示例和最佳实践，掌握完整的部署生命周期。

## 学习目标

完成本指南后，你将：
- 掌握所有 Azure Developer CLI 部署命令和工作流
- 了解从预配到监控的完整部署生命周期
- 实现用于部署前后自动化的自定义部署钩子
- 使用特定于环境的参数配置多个环境
- 设置蓝绿部署和金丝雀部署等高级部署策略
- 将 azd 部署与 CI/CD 流水线和 DevOps 工作流集成

## 学习成果

完成后，你将能够：
- 独立执行所有 azd 部署工作流并排查故障
- 使用钩子设计和实现自定义部署自动化
- 配置具备适当安全性和监控能力的生产就绪部署
- 管理复杂的多环境部署场景
- 优化部署性能并实现回滚策略
- 将 azd 部署融入企业 DevOps 实践

## 部署概述

Azure Developer CLI 提供多个部署命令：
- `azd up` - 完整工作流 (预配 + 部署)
- `azd provision` - 仅创建/更新 Azure 资源
- `azd deploy` - 仅部署应用代码
- `azd package` - 构建并打包应用

## 基本部署工作流

### 完整部署 (azd up)
新项目最常用的工作流：
```bash
# Deploy everything from scratch
azd up

# Deploy with specific environment
azd up --environment production

# Configure a location for the selected environment before first provisioning
azd env set AZURE_LOCATION westus2
# SKU changes must be wired into your template's parameter file/Bicep.
azd up
```

### 仅部署基础设施
当你只需要更新 Azure 资源时：
```bash
# Provision/update infrastructure
azd provision

# Provision with dry-run to preview changes
azd provision --preview

# Provisioning applies infrastructure, not an azure.yaml service selection.
# In a configured layered project, use: azd provision <layer-name>
```

### 仅部署代码
用于快速更新应用：
```bash
# Deploy all services
azd deploy

# Expected output:
# Deploying services (azd deploy)
# - web: Deploying... Done
# - api: Deploying... Done
# SUCCESS: Your deployment completed in 2 minutes 15 seconds

# Deploy specific service
azd deploy web
azd deploy api

# Docker build arguments belong in azure.yaml: services.api.docker.buildArgs
# They are not an azd deploy --build-arg flag.

# Verify deployment
azd show --output json | jq '.services'
```

### ✅ 部署验证

每次部署后，都要验证是否成功：

```bash
# Inspect configured service targets and ingress URLs (not a health check)
azd show

# Test health endpoints
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')

curl -f "$WEB_URL" || { echo "❌ Web request failed"; exit 1; }
# For the todo-nodejs-mongo template, /lists exists; /health does not.
curl -f "$API_URL/lists" || { echo "❌ API request failed"; exit 1; }

# Monitor for errors (opens in browser by default)
azd monitor --logs
```

**成功标准:**
- ✅ `azd show` 解析出预期的服务目标/URL
- ✅ 对实际应用路由的请求返回预期的状态和响应体
- ✅ 最近 5 分钟内没有错误日志
- ✅ 应用响应测试请求

## 🏗️ 了解部署过程

### 不熟悉钩子？从这里开始

一个 <strong>钩子</strong> 是 azd 在部署过程中的特定时刻自动运行的命令，可以在预配之前或之后，也可以在部署代码之前或之后运行。钩子可帮助你自动完成部署中的日常任务，例如初始化数据库、运行迁移、构建资源或对线上应用进行冒烟测试。

| 钩子 | 运行时机 | 常见用途 |
|------|-------|------------|
| `preprovision` | 创建资源之前 | 验证先决条件、登录注册表 |
| `postprovision` | 资源创建之后 | 配置资源、设置数据库 |
| `predeploy` | 部署代码之前 | 构建前端资源、运行单元测试 |
| `postdeploy` | 代码上线之后 | 运行数据库迁移、对终结点进行冒烟测试 |

钩子定义在你的 `azure.yaml`中。下面是最简单的示例：它只在部署后输出一条消息：

```yaml
# azure.yaml
hooks:
  postdeploy:
    shell: sh
    run: echo "Deployment finished! 🎉"
```

就是这样——下次运行 `azd up`时，消息会自动输出。你也可以单独运行钩子，而无需完整部署，这非常适合测试：

```bash
azd hooks run postdeploy
```

下面的阶段展示了各阶段的实际钩子 (迁移、测试、验证) 。

### 阶段 1：预配前钩子
```yaml
# azure.yaml
hooks:
  preprovision:
    shell: sh
    run: |
      echo "Validating configuration..."
      ./scripts/validate-prereqs.sh
      
      echo "Setting up secrets..."
      ./scripts/setup-secrets.sh
```

### 阶段 2：基础设施预配
- 读取基础设施模板 (Bicep/Terraform)
- 创建或更新 Azure 资源
- 配置网络和安全性
- 设置监控和日志记录

### 阶段 3：预配后钩子
```yaml
hooks:
  postprovision:
    shell: pwsh
    run: |
      Write-Host "Infrastructure ready, setting up databases..."
      ./scripts/setup-database.ps1
      
      Write-Host "Configuring application settings..."
      ./scripts/configure-app-settings.ps1
```

### 阶段 4：应用打包
- 构建应用代码
- 创建部署项目
- 为目标平台打包 (容器、ZIP 文件等)

### 阶段 5：部署前钩子
```yaml
hooks:
  predeploy:
    shell: sh
    run: |
      echo "Running pre-deployment tests..."
      npm run test:unit
      
      echo "Database migrations..."
      npm run db:migrate
```

### 阶段 6：应用部署
- 将打包后的应用部署到 Azure 服务
- 更新配置设置
- 启动/重启服务

### 阶段 7：部署后钩子
```yaml
hooks:
  postdeploy:
    shell: sh
    run: |
      echo "Running integration tests..."
      npm run test:integration
      
      echo "Warming up applications..."
      curl --fail "$WEB_URL/health"
```

### 处理钩子错误

默认情况下， **如果钩子命令以非零代码退出，azd 会停止整个操作.** 这通常正是你想要的结果：迁移失败应当中止部署，而不是发布有问题的应用。但这也意味着必须谨慎编写钩子。

**1. 确保失败明确可见.** 当钩子的最后一条命令返回非零退出代码时，钩子就会失败。在 shell 脚本中添加 `set -e` ，让钩子在第一条失败命令处停止，而不是静默地继续执行：

```yaml
hooks:
  predeploy:
    shell: sh
    run: |
      set -e                      # stop on the first error
      npm run test:unit           # if tests fail, the deploy halts here
      npm run db:migrate
```

**2. 允许钩子失败而不停止 azd.** 对于非关键步骤 (例如可选的缓存预热或尽力而为的通知)，请设置 `continueOnError: true`。azd 会记录失败并继续执行：

```yaml
hooks:
  postdeploy:
    shell: sh
    continueOnError: true         # a failure here won't fail 'azd up'
    run: curl -f "$WEB_URL/warmup"
```

**3. 在完整运行前单独测试钩子.** 调试钩子时不必运行 `azd up` ；可以单独运行它并快速迭代：

```bash
azd hooks run predeploy          # runs the matching project/service hooks
azd hooks run postdeploy --service api
```

**4. 注意特定操作系统的 shell.** 使用 `shell: pwsh` 的钩子需要在运行它的机器上安装 PowerShell (包括 CI 代理)。使用 `shell: sh` 可获得最广泛的可移植性，或者同时提供 `windows` 和 `posix` 版本：

```yaml
hooks:
  postprovision:
    posix:
      shell: sh
      run: ./scripts/setup.sh
    windows:
      shell: pwsh
      run: ./scripts/setup.ps1
```

> **调试提示:** 运行任何 azd 命令时使用 `--debug` ，即可查看准确的钩子命令行及其完整输出；当钩子在本地正常但在 CI 中失败时，这非常有用。

## 🎛️ 部署配置

### 特定于服务的部署设置
```yaml
# azure.yaml
services:
  web:
    project: ./src/web
    host: staticwebapp
    language: js
    dist: dist
    
  api:
    project: ./src/api
    host: containerapp
    language: js
    docker:
      context: .
      path: Dockerfile
    env:
      NODE_ENV: production
      API_VERSION: "1.0.0"
        
  worker:
    project: ./src/worker
    host: function
    language: js
```

### 特定于环境的配置

这些仅是本地 azd 值。请将它们显式映射到基础设施/运行时配置。 `NODE_ENV` 通常为 `production` ，适用于已部署的 Node 应用，包括暂存环境部署；请使用单独的应用专用变量来区分部署阶段。

```bash
# Development environment
azd env set NODE_ENV development
azd env set DEBUG true
azd env set LOG_LEVEL debug

# Staging environment
azd env new staging
azd env set NODE_ENV production
azd env set DEBUG false
azd env set LOG_LEVEL info

# Production environment
azd env new production
azd env set NODE_ENV production
azd env set DEBUG false
azd env set LOG_LEVEL error
```

## 🔧 高级部署场景

### 多服务应用
```yaml
# Complex application with multiple services
services:
  # Frontend applications
  web-app:
    project: ./src/web
    host: staticwebapp
  
  admin-portal:
    project: ./src/admin
    host: appservice
    
  # Backend services
  user-api:
    project: ./src/services/users
    host: containerapp
    
  order-api:
    project: ./src/services/orders
    host: containerapp
    
  payment-api:
    project: ./src/services/payments
    host: function
    
  # Background processing
  notification-worker:
    project: ./src/workers/notifications
    host: containerapp
    
  report-worker:
    project: ./src/workers/reports
    host: function
```

### 蓝绿部署

**示例操作概要:** 你必须自行提供两个环境、共享流量路由层以及下面的两个脚本。azd 不会自动切换流量或验证回滚准备情况。在蓝色环境通过测试且不再需要回滚之前，请保留绿色环境。

```bash
# Create blue environment
azd env new production-blue
azd up --environment production-blue

# Test blue environment
./scripts/test-environment.sh production-blue

# Switch traffic to blue (manual DNS/load balancer update)
./scripts/switch-traffic.sh production-blue

# Clean up green environment
azd env select production-green
azd down --force
```

### 金丝雀部署
```bash
# Requires an existing Container App in multiple-revision mode and two
# ready revisions. Replace placeholders with actual revision names.
az containerapp ingress traffic set \
  --name "<app-name>" --resource-group "<rg-name>" \
  --revision-weight "<stable-revision>=90" "<canary-revision>=10"
```

流量拆分属于 Container Apps 配置 (Bicep 或 Azure CLI)，而不是 `azure.yaml` `trafficSplit` 属性。预览/预配以及后续部署必须保留你选择的修订模式和路由规则。

### 分阶段部署
```bash
#!/bin/bash
# deploy-staged.sh
set -e

echo "Deploying to development..."
azd env select dev
azd up --no-prompt

echo "Running dev tests..."
./scripts/test-environment.sh dev

echo "Deploying to staging..."
azd env select staging
azd up --no-prompt

echo "Running staging tests..."
./scripts/test-environment.sh staging

echo "Manual approval required for production..."
read -p "Deploy to production? (y/N): " confirm
if [[ $confirm == [yY] ]]; then
    echo "Deploying to production..."
    azd env select production
    azd up --no-prompt
    
    echo "Running production smoke tests..."
    ./scripts/test-environment.sh production
fi
```

## 🐳 容器部署

### Container App 部署
```yaml
services:
  api:
    project: ./src/api
    host: containerapp
    language: js
    docker:
      context: .
      path: Dockerfile
      buildArgs:
        - BUILD_VERSION=${BUILD_VERSION}
        - NODE_ENV=production
    env:
      NODE_ENV: production
```

在 Container App 基础设施中，使用 `configuration.secrets`/`secretRef` (或 Key Vault 引用) 配置运行时机密，并使用 `template.scale` 配置缩放。不要在 `secrets` 或 `scale` 中臆造服务级属性 `azure.yaml`.

### 多阶段 Dockerfile 优化
```dockerfile
# Dockerfile
FROM node:22-alpine AS base
WORKDIR /app
COPY package*.json ./

FROM base AS development
RUN npm ci
COPY . .
CMD ["npm", "run", "dev"]

FROM base AS build
RUN npm ci
COPY . .
RUN npm run build
RUN npm prune --omit=dev

FROM node:22-alpine AS production
WORKDIR /app
COPY --from=build /app/dist ./dist
COPY --from=build /app/node_modules ./node_modules
COPY package*.json ./
EXPOSE 3000
CMD ["npm", "start"]
```

## ⚡ 性能优化

### 特定于服务的部署
```bash
# Deploy a specific service for faster iteration
azd deploy web
azd deploy api

# Deploy all services
azd deploy
```

### 构建缓存
```yaml
# azure.yaml fragment - assumes package.json has a build script
services:
  web:
    project: ./src/web
    language: js
    host: appservice
    dist: dist
```

标准 Node 工作流使用包脚本；服务 `prepackage` 钩子可以添加所需步骤。Docker 层缓存与定义服务构建命令是两回事。

### 高效代码部署
```bash
# Use azd deploy (not azd up) for code-only changes
# This skips infrastructure provisioning and is much faster
azd deploy

# Deploy specific service for fastest iteration
azd deploy api
```

## 🔍 部署监控

### 实时部署监控
```bash
# Monitor application in real-time
azd monitor --live

# View application logs
azd monitor --logs

# Check deployment status
azd show
```

### 运行状况检查
```bicep
// Partial Container App container definition:
// merge into properties.template.containers[] in your Bicep resource.
probes: [
  {
    type: 'Readiness'
    httpGet: {
      path: '/health'
      port: 3000
      scheme: 'HTTP'
    }
    initialDelaySeconds: 10
    periodSeconds: 30
    timeoutSeconds: 10
    failureThreshold: 3
  }
]
```

你的应用必须实现 `/health`；azd 不会自动提供它。不存在通用的 `azure.yaml` `healthCheck` 服务属性。

### 部署后验证
```bash
#!/bin/bash
# scripts/validate-deployment.sh
set -e

echo "Validating deployment..."

# Check application health
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')

echo "Testing web application..."
if curl -f "$WEB_URL"; then
    echo "✅ Web application is healthy"
else
    echo "❌ Web application health check failed"
    exit 1
fi

echo "Testing API..."
if curl -f "$API_URL/lists"; then
    echo "✅ API is healthy"
else
    echo "❌ API health check failed"
    exit 1
fi

echo "Running integration tests..."
npm run test:integration

echo "✅ Deployment validation completed successfully"
```

## 🔐 安全注意事项

### 机密管理
```bash
# Interactive Key Vault reference setup; requires appropriate vault permissions
azd env set-secret DATABASE_PASSWORD
azd env set-secret JWT_SECRET
azd env set-secret API_KEY
```

`azd env set ... --secret` 无效。普通环境值在本地以明文保存；不要假定读取命令会遮盖它们。上述命令保存的是 Key Vault 引用，但你的基础设施/应用仍须使用这些机密并授予运行时标识访问权限。

### 网络安全
在 Bicep 中声明和使用网络参数，并在 `infra/main.parameters.json`中映射它们。不存在通用的 `infra.parameters` 叠加配置，位于 `azure.yaml`中。文档示例中的范围 `203.0.113.0/24` 和 `198.51.100.0/24` 不是真实的办公/VPN 网络；请将其替换为经授权的网络范围。

### 身份和访问管理
在 Bicep 中启用 Container App 的 `identity` ，并在保管库范围内分配必要的 Key Vault 数据平面角色。在该资源中配置具名的 Key Vault 支持的机密和运行时引用； `identity` 和 `keyVault` 不是通用的 azd 服务属性。请参阅 [身份验证与托管标识](../chapter-03-configuration/authsecurity.md).

## 🚨 回滚策略

### 快速回滚
```bash
# AZD doesn't have built-in rollback. Recommended approaches:

# Option 1: Redeploy from Git (recommended)
git revert HEAD  # Revert the problematic commit
git push
azd deploy

# Option 2: Redeploy specific commit
git checkout "<previous-commit-hash>"
azd deploy
git checkout main
```

### 基础设施回滚
```bash
# Preview infrastructure changes before applying
azd provision --preview

# For infrastructure rollback, use version control:
git revert HEAD  # Revert infrastructure changes
azd provision    # Apply previous infrastructure state
```

### 数据库迁移回滚
```bash
#!/bin/bash
# scripts/rollback-database.sh

echo "Rolling back database migrations..."
npm run db:rollback

echo "Validating database state..."
npm run db:validate

echo "Database rollback completed"
```

## 📊 部署指标

### 跟踪部署性能
```bash
# View current deployment status
azd show

# Monitor application with Application Insights
azd monitor --overview

# View live metrics
azd monitor --live
```

### 自定义指标收集
```yaml
# azure.yaml - Configure custom metrics
hooks:
  postdeploy:
    shell: sh
    run: |
      # Record deployment metrics
      DEPLOY_TIME=$(date +%s)
      SERVICE_COUNT=$(azd show --output json | jq '.services | length')
      
      # Send to monitoring system
      curl -X POST "https://metrics.company.com/deployments" \
        -H "Content-Type: application/json" \
        -d "{\"timestamp\": $DEPLOY_TIME, \"service_count\": $SERVICE_COUNT}"
```

## 🎯 最佳实践

### 1. 环境一致性
```bash
# Use consistent naming
azd env new dev-$(whoami)
azd env new staging-$(git rev-parse --short HEAD)
azd env new production-v1

# Maintain environment parity
./scripts/sync-environments.sh
```

### 2. 基础设施验证
```bash
# Preview infrastructure changes before deployment
azd provision --preview

# Use ARM/Bicep linting
az bicep lint --file infra/main.bicep

# Validate Bicep syntax
az bicep build --file infra/main.bicep
```

### 3. 测试集成
```yaml
hooks:
  predeploy:
    shell: sh
    run: |
      # Unit tests
      npm run test:unit
      
      # Security scanning
      npm audit
      
      # Code quality checks
      npm run lint
      npm run type-check
      
  postdeploy:
    shell: sh
    run: |
      # Integration tests
      npm run test:integration
      
      # Performance tests
      npm run test:performance
      
      # Smoke tests
      npm run test:smoke
```

### 4. 文档和日志记录
```bash
# Document deployment procedures
echo "# Deployment Log - $(date)" >> DEPLOYMENT.md
echo "Environment: $(azd env get-value AZURE_ENV_NAME)" >> DEPLOYMENT.md
echo "Services deployed: $(azd show --output json | jq -r '.services | keys | join(", ")')" >> DEPLOYMENT.md
```

## 后续步骤

- [预配资源](provisioning.md) - 深入了解基础设施管理
- [部署前规划](../chapter-06-pre-deployment/capacity-planning.md) - 规划部署策略
- [常见问题](../chapter-07-troubleshooting/common-issues.md) - 解决部署问题
- [最佳实践](../chapter-07-troubleshooting/debugging.md) - 生产就绪的部署策略

## 🎯 动手部署练习

### 练习 1：增量部署工作流 (20 分钟)
<strong>目标</strong>: 掌握完整部署与增量部署之间的区别

**起始条件:** Bash、Node.js 22、Git、azd 登录状态，以及具有部署权限的 Azure 订阅。在新目录中运行；预计会创建计费的 App Service/Cosmos DB 资源。耗时取决于区域和模板。

```bash
# Initial deployment
mkdir deployment-practice && cd deployment-practice
azd init --template todo-nodejs-mongo .
time azd up

# Record initial deployment time
echo "Full deployment: $(date)" > deployment-log.txt

# Make a code change
echo "// Updated $(date)" >> src/api/src/index.ts

# Deploy only code (fast)
time azd deploy
echo "Code-only deployment: $(date)" >> deployment-log.txt

# Compare times
cat deployment-log.txt

# Clean up
azd down --force --purge
```

**成功标准:**
- [ ] 记录两个命令的耗时 (不保证具体耗时)
- [ ] 两个命令均成功完成
- [ ] API 保持正常运行；仅修改注释不会导致可见的 UI 变化
- [ ] 运行以下命令后基础设施保持不变： `azd deploy`

<strong>学习成果</strong>: `azd deploy` 会跳过基础设施预配。请比较实测耗时，不要假定存在固定比例的加速。

### 练习 2：自定义部署钩子 (30 分钟)
<strong>目标</strong>: 实现部署前后的自动化

**起始条件:** 上面已初始化的 `deployment-practice` 项目。如果已将其清理，请在测试仅部署代码之前再次运行 `azd up` 。下面的验证使用 API 的实际构建脚本，而不是不存在的根目录 `test:unit` 脚本。模板的 API 测试需要配置数据库访问；它们不是隔离的单元测试。

```bash
# Create pre-deploy validation script
mkdir -p scripts
cat > scripts/pre-deploy-check.sh << 'EOF'
#!/bin/bash
set -e
echo "⚠️ Running pre-deployment checks..."

# Install API dependencies and check its actual lint/TypeScript build
npm --prefix src/api ci
if ! npm --prefix src/api run build; then
    echo "❌ Build validation failed! Aborting deployment."
    exit 1
fi

# Check for uncommitted changes
if [[ -n $(git status -s) ]]; then
    echo "⚠️ Warning: Uncommitted changes detected"
fi

echo "✅ Pre-deployment checks passed!"
EOF

chmod +x scripts/pre-deploy-check.sh

# Create post-deploy smoke test
cat > scripts/post-deploy-test.sh << 'EOF'
#!/bin/bash
set -e
echo "💨 Running smoke tests..."

WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')

if curl -f "$WEB_URL"; then
    echo "✅ Health check passed!"
else
    echo "❌ Health check failed!"
    exit 1
fi

echo "✅ Smoke tests completed!"
EOF

chmod +x scripts/post-deploy-test.sh

# Merge the following into the EXISTING azure.yaml using your editor.
# If hooks already exists, merge its children; never append a duplicate YAML key.
```

```yaml

hooks:
  predeploy:
    shell: sh
    run: ./scripts/pre-deploy-check.sh
    
  postdeploy:
    shell: sh
    run: ./scripts/post-deploy-test.sh
```

```bash
# Test deployment with hooks
azd deploy
```

**成功标准:**
- [ ] 部署前脚本在部署之前运行
- [ ] 如果构建验证失败，部署会中止
- [ ] 部署后冒烟测试验证运行状况
- [ ] 钩子按正确顺序执行

### 练习 3：多环境部署策略 (45 分钟)
<strong>目标</strong>: 实现分阶段部署工作流 (dev → staging → production)

**起始点:** 同一个已初始化的 todo 项目，其中包含 `jq`。请使用真实的订阅/位置值 (或在 `AZURE_SUBSCRIPTION_ID`/`AZURE_LOCATION` 每个环境中设置) <strong>之前</strong> 再调用无提示工作流。此工作流会有意失败，而不会擅自填补缺失值。请仅使用可随时弃用的培训环境，不要使用实际的生产订阅。

```bash
# Create deployment script
cat > deploy-staged.sh << 'EOF'
#!/bin/bash
set -e

echo "🚀 Staged Deployment Workflow"
echo "=============================="

# Step 1: Deploy to dev
echo "
🛠️ Step 1: Deploying to development..."
azd env select dev
azd up --no-prompt

echo "Running dev tests..."
curl -f "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Step 2: Deploy to staging
echo "
🔍 Step 2: Deploying to staging..."
azd env select staging
azd up --no-prompt

echo "Running staging tests..."
curl -f "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Step 3: Manual approval for production
echo "
✅ Dev and staging deployments successful!"
read -p "Deploy to production? (yes/no): " confirm

if [[ $confirm == "yes" ]]; then
    echo "
🎉 Step 3: Deploying to production..."
    azd env select production
    azd up --no-prompt
    
    echo "Running production smoke tests..."
    curl -f "$(azd show --output json | jq -er '.services.web.ingressUrl')"
    
    echo "
✅ Production deployment completed!"
else
    echo "❌ Production deployment cancelled"
fi
EOF

chmod +x deploy-staged.sh

# Create environments
# Reuse existing dev if you completed Exercise 1; create unused environments
azd env select dev
azd env new staging --subscription "<subscription-id>" --location eastus2
azd env new production --subscription "<subscription-id>" --location eastus2

# Run staged deployment
./deploy-staged.sh

# After verification, delete each disposable deployment (review prompts)
azd down --environment dev
azd down --environment staging
azd down --environment production
```

**成功标准:**
- [ ] Dev 环境成功部署
- [ ] Staging 环境成功部署
- [ ] 生产环境需要手动审批
- [ ] 所有环境均有正常工作的运行状况检查
- [ ] 需要时可以回滚

### 练习 4：回滚策略 (25 分钟)
<strong>目标</strong>: 使用 Git 实现并测试部署回滚

**起始点:** 一个独立的培训用 todo 模板检出副本，其中所有基线源代码均已提交，Git 工作树干净，并且已配置一个可随时弃用的环境。切勿在真实的生产项目中故意引入故障。 `APP_VERSION` 以下内容仅用于记录，除非你明确将其接入应用程序。

```bash
# Deploy v1
azd env set APP_VERSION "1.0.0"
azd up

# Save v1 commit hash
V1_COMMIT=$(git rev-parse HEAD)
echo "v1 commit: $V1_COMMIT"

# Deploy v2 with breaking change
echo "throw new Error('Intentional break');" >> src/api/src/index.ts
git add src/api/src/index.ts
git commit -m "v2 with intentional break"
azd env set APP_VERSION "2.0.0"
DEPLOY_FAILED=false
azd deploy api || DEPLOY_FAILED=true

# Detect failure and rollback
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
if [ "$DEPLOY_FAILED" = true ] || ! curl -f "$API_URL/lists"; then
    echo "❌ v2 deployment failed! Rolling back..."
    
    # Rollback using git
    git revert HEAD --no-edit
    
    # Rollback environment
    azd env set APP_VERSION "1.0.0"
    
    # Redeploy v1
    azd deploy api
    curl --fail "$API_URL/lists"
    
    echo "✅ Rolled back to v1.0.0"
fi

# Clean up the disposable deployment when finished
azd down
```

**成功标准:**
- [ ] 能够检测部署故障
- [ ] 回滚脚本自动执行
- [ ] 应用程序恢复到正常状态
- [ ] 回滚后运行状况检查通过

## 📊 部署指标跟踪

### 跟踪部署性能

```bash
# Create deployment metrics script
cat > track-deployment.sh << 'EOF'
#!/bin/bash
START_TIME=$(date +%s)

azd deploy "$@"
DEPLOY_STATUS=$?

END_TIME=$(date +%s)
DURATION=$((END_TIME - START_TIME))

echo "
📊 Deployment Metrics:"
echo "Duration: ${DURATION}s"
echo "Timestamp: $(date)"
echo "Environment: $(azd env get-value AZURE_ENV_NAME)"
echo "Services: $(azd show --output json | jq -r '.services | keys | join(", ")')"

# Log to file
echo "$(date +%Y-%m-%dT%H:%M:%S),$DURATION,$(azd env get-value AZURE_ENV_NAME)" >> deployment-metrics.csv
exit "$DEPLOY_STATUS"
EOF

chmod +x track-deployment.sh

# Use it
./track-deployment.sh
```

**分析指标:**
```bash
# View deployment history
cat deployment-metrics.csv

# Calculate average deployment time
awk -F',' '{sum+=$2; count++} END {print "Average: " sum/count "s"}' deployment-metrics.csv
```

## 其他资源

- [Azure Developer CLI 部署参考](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [Azure App Service 部署](https://learn.microsoft.com/en-us/azure/app-service/deploy-local-git)
- [Azure Container Apps 部署](https://learn.microsoft.com/en-us/azure/container-apps/deploy-artifact)
- [Azure Functions 部署](https://learn.microsoft.com/en-us/azure/azure-functions/functions-deployment-slots)

---

<strong>导航</strong>
- <strong>上一课</strong>: [你的第一个项目](../chapter-01-foundation/first-project.md)
- <strong>下一课</strong>: [资源预配](provisioning.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->