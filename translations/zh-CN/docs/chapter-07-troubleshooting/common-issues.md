# 常见问题与解决方案

**章节导航：**
- **📚 课程主页**: [AZD 初学者指南](../../README.md)
- **📖 当前章节**: 第 7 章 - 故障排除与调试
- **⬅️ 上一章**: [第 6 章：飞行前检查](../chapter-06-pre-deployment/preflight-checks.md)
- **➡️ 下一篇**: [调试指南](debugging.md)
- **🚀 下一章**: [第 8 章：生产与企业模式](../chapter-08-production/production-ai-practices.md)

## 简介

本综合故障排除指南涵盖了使用 Azure Developer CLI 时最常遇到的问题。学习如何诊断、排查和解决身份验证、部署、基础设施预配和应用程序配置方面的常见问题。每个问题都包含详细的症状、根本原因和分步解决流程。

## 学习目标

完成本指南后，你将能够：
- 掌握 Azure Developer CLI 问题的诊断技巧
- 了解常见的身份验证和权限问题及其解决方案
- 解决部署失败、基础设施预配错误和配置问题
- 实施主动监视和调试策略
- 对复杂问题应用系统化的故障排除方法
- 配置适当的日志记录和监视，以防止未来出现问题

## 学习成果

完成本指南后，你将能够：
- 使用内置诊断工具诊断 Azure Developer CLI 问题
- 独立解决身份验证、订阅和权限相关问题
- 有效排查部署失败和基础设施预配错误
- 调试应用程序配置问题和特定于环境的问题
- 实施监视和警报，以主动识别潜在问题
- 在日志记录、调试和问题解决工作流中应用最佳实践

## 快速诊断

> 将示例名称/ID 替换为环境中的值。下面分别标注了 Bash、Bicep、JavaScript 和参数文件片段；它们并非一个可执行脚本。检查具有破坏性的操作，并在共享诊断信息前删去机密。`azd monitor --logs` 会打开浏览器；它不会流式传输终端日志。

在深入了解具体问题之前，先运行以下命令以收集诊断信息：

```bash
# Check azd version and health
azd version
azd config show

# Verify Azure authentication
az account show
az account list

# Check current environment
azd env list
azd env get-values

# Enable debug logging for the command being investigated
azd <command> --debug
```

## 身份验证问题

### 问题：“无法获取访问令牌”
**症状：**
- `azd up` 因身份验证错误而失败
- 命令返回“未授权”或“拒绝访问”

**解决方案：**
```bash
# 1. Authenticate azd separately (Azure CLI login alone may not authenticate azd)
azd auth login
azd auth login --check-status --output json

# 2. Authenticate Azure CLI when using az commands
az login
az account show

# 2. Clear cached credentials
az account clear
az login

# 3. Use device code flow (for headless systems)
az login --use-device-code

# 4. Set explicit subscription
az account set --subscription "your-subscription-id"
azd env set AZURE_SUBSCRIPTION_ID "your-subscription-id"
```

### 问题：部署期间出现“权限不足”
**症状：**
- 部署因权限错误而失败
- 无法创建某些 Azure 资源

**解决方案：**
```bash
# 1. Check your Azure role assignments
az role assignment list --assignee $(az account show --query user.name -o tsv)

# 2. Ensure you have required roles
# - Contributor (for resource creation)
# - User Access Administrator (for role assignments)

# 3. Contact your Azure administrator for proper permissions
```

### 问题：多租户身份验证问题
**解决方案：**
```bash
# 1. Login with specific tenant
az login --tenant "your-tenant-id"

# 2. Authenticate azd with that tenant too
azd auth login --tenant-id "your-tenant-id"

# 3. Clear tenant cache if switching tenants
az account clear
```

## 🏗️ 基础设施预配错误

### 问题：资源名称冲突
**症状：**
- 出现“资源名称已存在”错误
- 资源创建期间部署失败

**解决方案：**
```bicep
// 1. Fragment inside your Bicep template
var resourceToken = toLower(uniqueString(subscription().id, environmentName, location))
// Inside a resource declaration:
name: '${applicationName}-${resourceToken}'
```

```bash
# 2. Change environment name
azd env new my-app-dev-$(whoami)-$(date +%s)

# 3. Delete ONLY a disposable environment after inspecting it and backing up data
azd down
```

### 问题：位置/区域不可用
**症状：**
- “位置‘xyz’不适用于此资源类型”
- 所选区域中没有某些 SKU

**解决方案：**
```bash
# 1. Check available locations for resource types
az provider show --namespace Microsoft.Web --query "resourceTypes[?resourceType=='sites'].locations" -o table

# 2. For a NEW environment choose a region supported by all required services
azd env set AZURE_LOCATION eastus2

# 3. Check service availability by region
# Visit: https://azure.microsoft.com/global-infrastructure/services/
```

更改位置变量不会迁移现有资源。现有资源组或资源可能不允许更改位置；如需在其他区域重新部署，请使用单独的环境。

### 问题：超出配额错误
**症状：**
- “超出资源类型配额”
- “已达到资源数量上限”

**解决方案：**
```bash
# 1. Check current quota usage
az vm list-usage --location eastus2 -o table

# 2. Request quota increase through Azure portal
# Go to: Subscriptions > Usage + quotas

```

对于开发环境，请在 `infra/main.parameters.json` 中选择受支持且规模较小的 SKU：

```json
{
  "appServiceSku": {
    "value": "B1"
  }
}
```

```bash
# 4. Clean up unused resources
az resource list --query "[?contains(name, 'unused')]" -o table
```

### 问题：Bicep 模板错误
**症状：**
- 模板验证失败
- Bicep 文件中存在语法错误

**解决方案：**
```bash
# 1. Validate Bicep syntax
az bicep build --file infra/main.bicep

# 2. Use Bicep linter
az bicep lint --file infra/main.bicep

# 3. Check parameter file syntax
cat infra/main.parameters.json | jq '.'

# 4. Preview deployment changes
azd provision --preview
```

## 🚀 部署失败

### 问题：生成失败
**症状：**
- 部署期间应用程序生成失败
- 包安装错误

**解决方案：**
```bash
# 1. Check build output with debug flag
azd deploy web --debug

# 2. View deployed service status
azd show

# 3. Test build locally
cd src/web
npm install
npm run build

# 3. Check Node.js/Python version compatibility
node --version  # Should match azure.yaml settings
python --version

# 4. Clear build cache
# Preserve the committed dependency lock for reproducibility
npm ci

# 5. Check Dockerfile if using containers
docker build -t test-image .
docker run --rm test-image
```

### 问题：容器部署失败
**症状：**
- 容器应用无法启动
- 映像拉取错误

**解决方案：**
```bash
# 1. Test Docker build locally
docker build -t my-app:latest .
docker run --rm -p 3000:3000 my-app:latest

# 2. Check container logs using Azure CLI
az containerapp logs show --name my-app --resource-group my-rg --follow

# 3. Monitor application through azd
azd monitor --logs

# 3. Verify container registry access
az acr login --name myregistry

# 4. Check container app configuration
az containerapp show --name my-app --resource-group my-rg
```

### 问题：数据库连接失败
**症状：**
- 应用程序无法连接到数据库
- 连接超时错误

**解决方案：**
```bash
# 1. Check database firewall rules
az postgres flexible-server firewall-rule list --name mydb --resource-group myrg

# 2. Test connectivity from application
# Add to your app temporarily:
curl -v telnet://mydb.postgres.database.azure.com:5432

# 3. Verify connection string format
azd env get-values | grep DATABASE

# 4. Check database server status
az postgres flexible-server show --name mydb --resource-group myrg --query state
```

## 🔧 配置问题

### 问题：环境变量不起作用
**症状：**
- 应用无法读取配置值
- 环境变量显示为空

**解决方案：**
```bash
# 1. Verify environment variables are set
azd env get-values
azd env get-value DATABASE_URL

# 2. Check how your Bicep/template maps values into the deployed app.
# azd env set updates local environment values; it does not directly update runtime settings.

# 3. Restart the application
azd deploy web

# 4. Check app service configuration
az webapp config appsettings list --name myapp --resource-group myrg
```

### 问题：SSL/TLS 证书问题
**症状：**
- HTTPS 无法正常工作
- 证书验证错误

**解决方案：**
```bash
# 1. Check SSL certificate status
az webapp config ssl list --resource-group myrg

# 2. Enable HTTPS only
az webapp update --name myapp --resource-group myrg --https-only true

# 3. Add custom domain (if needed)
az webapp config hostname add --webapp-name myapp --resource-group myrg --hostname mydomain.com
```

### 问题：CORS 配置问题
**症状：**
- 前端无法调用 API
- 跨源请求被阻止

**解决方案：**
```bash
# 1. Configure CORS for App Service
az webapp cors add --name myapi --resource-group myrg --allowed-origins https://myapp.azurewebsites.net

```

2. 更新现有的 Express 应用程序（已导入 `cors`）：

```javascript
app.use(cors({
  origin: process.env.FRONTEND_URL,
  credentials: true
}));
```

```bash
# 3. Check if running on correct URLs
azd show
```

## 🌍 环境管理问题

### 问题：环境切换问题
**症状：**
- 使用了错误的环境
- 配置未正确切换

**解决方案：**
```bash
# 1. List all environments
azd env list

# 2. Explicitly select environment
azd env select production

# 3. Verify current environment
azd env list

# 4. Create new environment if corrupted
azd env new production-new
azd env select production-new
```

### 问题：环境损坏
**症状：**
- 环境显示为无效状态
- 资源与配置不匹配

**解决方案：**
```bash
# 1. Refresh environment state
azd env refresh

# 2. Reset environment configuration
azd env new production-reset
# Copy over required environment variables
azd env set DATABASE_URL "your-value"

# 3. azd env refresh reads outputs of a previous deployment; it does not
# import arbitrary existing resources or reconcile template drift.
# To adopt resources, use the template's documented existing-resource parameters.
```

## 🔍 性能问题

### 问题：部署时间过长
**症状：**
- 部署耗时过长
- 部署期间超时

**解决方案：**
```bash
# 1. Deploy specific services for faster iteration
azd deploy web
azd deploy api

# 2. Use code-only deployment when infrastructure unchanged
azd deploy  # Faster than azd up

# 3. Optimize the project's actual build script and image layers.

# 4. Check resource locations (use same region)
# Do not change AZURE_LOCATION to fix the latency of an existing deployment.
```

### 问题：应用程序性能问题
**症状：**
- 响应时间过长
- 资源使用率过高

**解决方案：**
```bash
# 1. Scale up resources
# Update the SKU parameter in infra/main.parameters.json, then review and
# provision infrastructure changes. azd deploy alone does not apply SKU changes.
azd provision --preview

# 2. Enable Application Insights monitoring
azd monitor --overview

# 3. Check application logs in Azure
az webapp log tail --name myapp --resource-group myrg
# or for Container Apps:
az containerapp logs show --name myapp --resource-group myrg --follow

# 4. Implement caching
# Add Redis cache to your infrastructure
```

## 🛠️ 故障排除工具和命令

### 调试命令
```bash
# Comprehensive debugging
# Only rerun a mutating command when retrying is appropriate.
azd show --debug

# Check azd version
azd version

# View current configuration
azd config show

# Test connectivity
curl -v https://myapp.azurewebsites.net/health
```

### 日志分析
```bash
# Application logs via Azure CLI
az webapp log tail --name myapp --resource-group myrg

# Monitor application with azd
azd monitor --logs
azd monitor --live

# Azure resource logs
az monitor activity-log list --resource-group myrg --offset 1h --max-events 50

# Container logs (for Container Apps)
az containerapp logs show --name myapp --resource-group myrg --follow
```

### 资源调查
```bash
# List all resources
az resource list --resource-group myrg -o table

# Check resource status
az webapp show --name myapp --resource-group myrg --query state

# Network diagnostics
az network watcher test-connectivity --source-resource myvm --dest-address myapp.azurewebsites.net --dest-port 443
```

## 🆘 获取更多帮助

### 何时升级处理
- 尝试所有解决方案后，身份验证问题仍然存在
- Azure 服务的基础设施问题
- 计费或订阅相关问题
- 安全问题或事件

### 支持渠道
```bash
# 1. Check Azure Service Health
az rest --method get --uri "https://management.azure.com/subscriptions/{subscription-id}/providers/Microsoft.ResourceHealth/availabilityStatuses?api-version=2020-05-01"

# 2. Create Azure support ticket
# Go to: https://portal.azure.com -> Help + support

# 3. Community resources
# - Stack Overflow: azure-developer-cli tag
# - GitHub Issues: https://github.com/Azure/azure-dev/issues
# - Microsoft Q&A: https://learn.microsoft.com/en-us/answers/
```

### 需要收集的信息
联系支持人员之前，请收集以下信息：
- `azd version` 输出
- `azd config show` 输出
- `azd show` 输出（当前部署状态）
- 错误消息（完整文本）
- 重现问题的步骤
- 已删去敏感信息的环境详细信息（切勿分享原始 `azd env get-values`，其中可能包含机密）
- 问题开始的时间线

### 日志收集脚本
```bash
#!/bin/bash
# collect-debug-info.sh

echo "Collecting azd debug information..."
mkdir -p debug-logs

echo "System Information:" > debug-logs/system-info.txt
azd version >> debug-logs/system-info.txt
az --version >> debug-logs/system-info.txt

echo "Configuration:" > debug-logs/config.txt
azd config show >> debug-logs/config.txt
azd env list >> debug-logs/config.txt
# Do not collect environment values automatically: they can contain credentials.

echo "Current deployment status:" > debug-logs/status.txt
azd show >> debug-logs/status.txt

echo "Debug information collected in debug-logs/"
```

## 📊 问题预防

### 部署前检查清单
```bash
# 1. Validate authentication
az account show

# 2. Check quotas and limits
az vm list-usage --location eastus2

# 3. Validate templates
az bicep build --file infra/main.bicep

# 4. Test locally first
npm run build
npm run test

# 5. Use dry-run deployments
azd provision --preview
```

### 监视设置
```bicep
// Illustrative fragment, not a complete resource definition:
resource appInsights 'Microsoft.Insights/components@2020-02-02' = {
  // ... configuration
}
```

```bash
# Example App Service PLAN CPU alert (not a site metric)
az monitor metrics alert create \
  --name "High CPU Usage" \
  --resource-group myrg \
  --scopes /subscriptions/{id}/resourceGroups/myrg/providers/Microsoft.Web/serverfarms/myplan \
  --condition "avg CpuPercentage > 80"
```

### 定期维护
```bash
# Weekly health checks (project-specific script you must implement)
./scripts/health-check.sh

# Monthly cost review
# Review current Cost Management data in the portal; Consumption API support
# depends on your billing agreement.

# Quarterly security review
az security assessment list
```

## 相关资源

- [调试指南](debugging.md) - 高级调试技巧
- [预配资源](../chapter-04-infrastructure/provisioning.md) - 基础设施故障排除
- [容量规划](../chapter-06-pre-deployment/capacity-planning.md) - 资源规划指南
- [SKU 选择](../chapter-06-pre-deployment/sku-selection.md) - 服务层级建议

---

<strong>提示</strong>：请将本指南加入书签，并在遇到问题时随时查阅。大多数问题以前都出现过，也都有成熟的解决方案！

---

<strong>导航</strong>
- <strong>上一课</strong>: [预配资源](../chapter-04-infrastructure/provisioning.md)
- <strong>下一课</strong>: [调试指南](debugging.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->