# 学习指南 - 全面学习目标

<strong>学习路径导航</strong>
- **📚 课程主页**: [AZD 入门](../README.md)
- **📖 开始学习**: [第 1 章：基础与快速入门](../README.md#-chapter-1-foundation--quick-start)
- **🎯 进度跟踪**: [课程完成情况](../README.md#-course-completion--certification)

## 简介

本综合学习指南提供结构化的学习目标、关键概念、练习和评估材料，帮助你掌握 Azure Developer CLI (azd)。使用本指南跟踪学习进度，并确保涵盖所有重要主题。

## 学习目标

完成本学习指南后，你将能够：
- 掌握 Azure Developer CLI 的所有基础和高级概念
- 培养部署和管理 Azure 应用程序的实践技能
- 增强排查和优化部署问题的信心
- 了解可用于生产环境的部署实践和安全注意事项

## 学习成果

完成本学习指南的所有章节后，你将能够：
- 使用 azd 设计、部署和管理完整的应用程序架构
- 实施全面的监视、安全和成本优化策略
- 独立排查复杂的部署问题
- 创建自定义模板并为 azd 社区做贡献

## 8 章学习结构

请将 [带日期的示例验证记录](../examples/VALIDATION.md) 与本指南配合使用。
本指南采用的 12 月基准版本为 **azd 1.40.2**; Foundry 套件的
**最低版本要求为 1.37.0** 这并不表示它是最新版本。冒烟测试是针对实际运行服务进行的小型检查
例如检查其运行状况响应。构建成功
本身并不能证明服务已部署或正常工作。

从 [本地应用程序学习路径](../examples/README.md#recommended-learning-path).
开始。使用生成的输入和 Microsoft Entra 身份验证，而不是保存的 API
密钥或真实客户数据。零售脚手架和外部项目在实现、软件包网络和部署方面
有各自的限制；请依据已记录的证据选择练习，不要假设每个示例
都可以不经修改直接运行。
请勿假定示例无需修改即可运行。

### 第 1 章：基础与快速入门 (第 1 周)
<strong>时长</strong>: 75-120 分钟（包括首次部署） | <strong>复杂度</strong>: ⭐

#### 学习目标
- 了解 Azure Developer CLI 的核心概念和术语
- 在你的开发平台上成功安装并配置 AZD
- 使用现有模板部署你的第一个应用程序
- 熟练使用 AZD 命令行界面

#### 需要掌握的关键概念
- AZD 项目结构及组成部分 (azure.yaml、infra/, src/)
- 基于模板的部署工作流
- 环境配置基础
- 资源组和订阅管理

#### 实践练习
1. <strong>验证安装</strong>: 安装 AZD 并使用以下命令验证 `azd version`
2. <strong>首次部署</strong>: 部署 [本地 Flask API](../../../examples/container-app/simple-flask-api) 并验证其运行状况和 CRUD 响应；不要从已归档的 todo 模板开始
3. <strong>环境设置</strong>: 配置你的首批环境变量
4. <strong>浏览资源</strong>: 在 Azure 门户中浏览已部署的资源
5. <strong>开发环境</strong>: 在 `azd version` 中检查 [dev container](../docs/chapter-01-foundation/dev-containers.md)；区分映像构建成功与创建后设置和交互式启动
6. <strong>验证清理</strong>: 查看 `azd down` 所选环境对应的清理内容，并确认其资源已消失；不要自动清除或删除复用的项目

#### 评估问题
- AZD 项目的核心组成部分是什么？
- 如何使用模板初始化新项目？
- 什么是 `azd up` 与 `azd deploy`?
- 之间的区别？如何使用 AZD 管理多个环境？

---

### 第 2 章：AI 优先开发 (第 2 周)
<strong>时长</strong>: 4-5 小时（包括研习活动） | <strong>复杂度</strong>: ⭐⭐

#### 学习目标
- 将 Microsoft Foundry 服务集成到 AZD 工作流中
- 使用正式发布（GA）的 `microsoft.foundry` 套件和 AZD 1.37.0+ 进行托管代理开发
- 部署和配置 AI 驱动的应用程序
- 了解 RAG (检索增强生成) 实现模式
- 管理 AI 模型部署和扩展

#### 需要掌握的关键概念
- Microsoft Foundry Models 服务集成和 API 管理
- AI Search 配置和向量索引
- 模型部署策略和容量规划
- AI 应用程序监视和性能优化
- 本地 Agent Inspector 与云端跟踪、源代码部署以及版本控制中的评估资源

#### 实践练习
1. <strong>无密码聊天</strong>: 按照 [本地聊天 CLI](../../../examples/azure-openai-chat) 的说明预配专用资源，并验证合成响应和对话历史
2. **可选 RAG 项目**: 在为生成的文档建立索引之前，先查看 [Search + OpenAI 部署计划](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) ；其后端映像构建并不能证明整个应用程序可用
3. <strong>模型配置</strong>: 设置多个用途各异的 AI 模型
4. **AI 监视**: 为 AI 工作负载实施 Application Insights
5. **GA 托管代理**: 按照 [托管代理操作指南](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)的说明进行操作；比较本地和云端响应，查看评估结果，并确认清理责任归属

#### 评估问题
- 如何在 AZD 模板中配置 Microsoft Foundry Models 服务？
- RAG 架构的关键组成部分是什么？
- 如何管理 AI 模型的容量和扩展？
- 哪些监视指标对 AI 应用程序很重要？
- 包含哪些扩展 `microsoft.foundry`，以及为什么要单独安装评估组件？
- 为什么本地代理测试仍会产生 Azure 模型费用？
- 复用现有 Foundry 项目时， `azd down` 会留下什么？
- 为什么本地聊天 CLI 可以正常运行，并不能证明托管代理或 RAG 应用程序已部署？

---

### 第 3 章：配置与身份验证 (第 3 周)
<strong>时长</strong>: 90-150 分钟（包括集成练习） | <strong>复杂度</strong>: ⭐⭐

#### 学习目标
- 掌握环境配置和管理策略
- 实施安全的身份验证模式和托管标识
- 使用恰当的命名约定组织资源
- 配置多环境部署 (dev、staging、prod)

#### 需要掌握的关键概念
- 环境层次结构和配置优先级
- 托管标识和服务主体身份验证
- 用于机密管理的 Key Vault 集成
- 特定于环境的参数管理

#### 实践练习
1. <strong>多环境设置</strong>: 配置 dev、staging 和 prod 环境
2. <strong>安全配置</strong>: 实施托管标识身份验证
3. <strong>机密管理</strong>: 将 Azure Key Vault 集成到敏感数据管理中
4. <strong>参数管理</strong>: 创建特定于环境的配置

#### 评估问题
- 如何使用 AZD 配置不同的环境？
- 与服务主体相比，使用托管标识有哪些优点？
- 如何安全地管理应用程序机密？
- AZD 中的配置层次结构是什么？

---

### 第 4 章：基础设施即代码与部署 (第 4-5 周)
<strong>时长</strong>: 阅读需 2-3 小时；另需预留部署时间 | <strong>复杂度</strong>: ⭐⭐⭐

#### 学习目标
- 创建和自定义 Bicep 基础设施模板
- 实施高级部署模式和工作流
- 了解资源预配策略
- 设计可扩展的多服务架构

- 使用 Azure Container Apps 和 AZD 部署容器化应用程序


#### 需要掌握的关键概念
- Bicep 模板结构和最佳实践
- 资源依赖关系和部署顺序
- 参数文件和模板模块化
- 自定义挂钩和部署自动化
- 容器应用部署模式 (快速入门、生产环境、微服务)

#### 实践练习
1. <strong>创建自定义模板</strong>: 构建多服务应用程序模板
2. **精通 Bicep**: 创建模块化、可重用的基础设施组件
3. <strong>部署自动化</strong>: 实施部署/前置和后置挂钩
4. <strong>架构设计</strong>: 部署复杂的微服务架构
5. <strong>容器应用部署</strong>: 部署 [Simple Flask API](../../../examples/container-app/simple-flask-api) 和 [Microservices Architecture](../../../examples/container-app/microservices) 示例，并使用 AZD

#### 评估问题
- 如何为 AZD 创建自定义 Bicep 模板？
- 组织基础设施代码的最佳实践是什么？
- 如何处理模板中的资源依赖关系？
- 哪些部署模式支持零停机更新？

---

### 第 5 章：多代理 AI 解决方案 (第 6-7 周)
<strong>时长</strong>: 2-3 小时 | <strong>复杂度</strong>: ⭐⭐⭐⭐

#### 学习目标
- 设计和实现多代理 AI 架构
- 协调代理之间的协作与通信
- 确定生产环境部署前所需的实现和监视工作
- 了解代理专业化和工作流模式
- 将容器化微服务集成到多代理解决方案中

#### 需要掌握的关键概念
- 多代理架构模式和设计原则
- 代理通信协议和数据流
- AI 代理的负载均衡和扩展策略
- 多代理系统的生产环境监视
- 容器化环境中的服务间通信

#### 实践练习
1. <strong>零售架构评审</strong>: 分析零售蓝图，并确定部署前必须实现哪些应用程序组件
2. <strong>代理设计</strong>: 将 Customer 和 Inventory 代理的行为规范作为实现工作；零售容器中不含代理代码
3. <strong>架构扩展</strong>: 起草负载均衡和故障转移测试，不要假设这些测试已经提供
4. <strong>生产环境监视</strong>: 定义监视和警报要求；预配 Application Insights 并不会自动为应用程序添加监测
5. <strong>微服务集成</strong>: 扩展 [Microservices Architecture](../../../examples/container-app/microservices) 示例以支持基于代理的工作流
6. <strong>可选模型冒烟测试</strong>: 查看零售方案中的 [合成推理检查器](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) （需单独获批后再预配）；必须完成全部四项部署，而且模型推理并非代理端到端测试

#### 评估问题
- 如何设计有效的多代理通信模式？
- 扩展 AI 代理工作负载时有哪些关键注意事项？
- 如何监视和调试多代理 AI 系统？
- 哪些生产环境模式可以确保 AI 代理的可靠性？

---

### 第 6 章：部署前验证与规划 (第 8 周)
<strong>时长</strong>: 阅读需 2-4 小时；另需为调整后的实验预留更多时间 | <strong>复杂度</strong>: ⭐⭐

#### 学习目标
- 全面进行容量规划和资源验证
- 选择最具成本效益的 Azure SKU
- 实施自动化部署前检查和验证
- 通过成本优化策略规划部署

#### 需要掌握的关键概念
- Azure 资源配额和容量限制
- SKU 选择标准和成本优化
- 自动验证脚本和测试
- 部署规划和风险评估

#### 实践练习
1. <strong>容量分析</strong>: 分析应用程序的资源需求
2. **SKU 优化**: 比较并选择经济高效的服务层
3. <strong>验证自动化</strong>: 实施部署前检查脚本
4. <strong>成本规划</strong>: 制定部署成本估算和预算

#### 评估问题
- 如何在部署前验证 Azure 容量？
- 哪些因素会影响 SKU 选择？
- 如何自动执行部署前验证？
- 哪些策略有助于优化部署成本？
- 为什么 ARM 验证和可用模型配额都通过了，服务仍可能拒绝预配？
- 当 Azure 报告的是帐户级预配限制而非容量不足时，你应该怎么做？

---

### 第 7 章：故障排除与调试 (第 9 周)
<strong>时长</strong>: 1-1.5 小时 | <strong>复杂度</strong>: ⭐⭐

#### 学习目标
- 针对 AZD 部署建立系统化调试方法
- 解决常见的部署和配置问题
- 调试 AI 特有问题和性能问题
- 实施监视和警报，以主动检测问题

#### 需要掌握的关键概念
- 诊断技术和日志记录策略
- 常见故障模式及其解决方法
- 性能监视和优化
- 事件响应和恢复流程

#### 实践练习
1. <strong>诊断技能</strong>: 使用故意损坏的部署进行练习
2. <strong>日志分析</strong>: 有效使用 Azure Monitor 和 Application Insights
3. <strong>性能调优</strong>: 优化运行缓慢的应用程序
4. <strong>恢复流程</strong>: 实施备份和灾难恢复
5. <strong>安全故障处理</strong>: 对私有诊断信息进行脱敏；遇到服务端预配限制时，请停止操作并联系 Azure 支持，而不是通过更改身份、区域或 API 来绕过限制

#### 评估问题
- 最常见的 AZD 部署故障有哪些？
- 如何调试身份验证和权限问题？
- 哪些监视策略有助于预防生产环境问题？
- 如何优化 Azure 中的应用程序性能？

---

### 第 8 章：生产环境与企业模式 (第 10-11 周)
<strong>时长</strong>: 2-3 小时 | <strong>复杂度</strong>: ⭐⭐⭐⭐

#### 学习目标
- 实施企业级部署策略
- 设计安全模式和合规框架
- 建立监视、治理和成本管理机制
- 创建可扩展的 CI/与 AZD 集成的 CD 管道
- 采用适用于生产环境容器应用部署的最佳实践 (安全、监视、成本、CI/CD)

#### 需要掌握的关键概念
- 企业安全和合规要求
- 治理框架和策略实施
- 高级监视和成本管理
- CI/CD 集成和自动化部署管道
- 适用于容器化工作负载的蓝绿和金丝雀部署策略

#### 实践练习
1. <strong>企业安全</strong>: 实施全面的安全模式
2. <strong>治理框架</strong>: 设置 Azure Policy 和资源管理
3. <strong>高级监视</strong>: 创建仪表板和自动化警报
4. **CI/CD 集成**: 构建自动化部署管道
5. **生产环境 Container Apps**: 将安全性、监控和成本优化应用于 [微服务架构](../../../examples/container-app/microservices) 示例

#### 评估问题
- 如何在 AZD 部署中实现企业级安全性？
- 哪些治理模式可以确保合规性并控制成本？
- 如何为生产系统设计可扩展的监控？
- 哪些 CI/CD 模式最适合 AZD 工作流？

#### 学习目标
- 了解 Azure Developer CLI 基础知识和核心概念
- 在开发环境中成功安装并配置 azd
- 使用现有模板完成首次部署
- 浏览 azd 项目结构并了解关键组件

#### 需要掌握的关键概念
- 模板、环境和服务
- azure.yaml 配置结构
- azd 基本命令 (init、up、down、deploy)
- 基础设施即代码原则
- Azure 身份验证和授权

#### 练习

**练习 1.1：安装和设置**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**练习 1.2：首次部署**
```text
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
```

**练习 1.3：项目结构分析**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### 自我评估问题
1. azd 架构的三个核心概念是什么？
2. azure.yaml 文件的用途是什么？
3. 环境如何帮助管理不同的部署目标？
4. azd 可以使用哪些身份验证方法？
5. 首次运行 `azd up` 时会发生什么？

---

## 进度跟踪和评估框架
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**练习 2.2：高级配置**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**练习 2.3：安全配置**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### 自我评估问题
1. azd 如何处理环境变量优先级？
2. 什么是部署挂钩？何时应使用它们？
3. 如何为不同环境配置不同的 SKU？
4. 不同身份验证方法有哪些安全影响？
5. 如何管理机密和敏感配置数据？

### 模块 3：部署和预配 (第 4 周)

#### 学习目标
- 掌握部署工作流和最佳实践
- 了解使用 Bicep 模板实现基础设施即代码
- 实现复杂的多服务架构
- 优化部署性能和可靠性

#### 需要掌握的关键概念
- Bicep 模板结构和模块
- 资源依赖关系和排序
- 部署策略 (蓝绿部署、滚动更新)
- 多区域部署
- 数据库迁移和数据管理

#### 练习

**练习 3.1：自定义基础设施**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**练习 3.2：多服务应用程序**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**练习 3.3：数据库集成**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### 自我评估问题
1. 与 ARM 模板相比，使用 Bicep 有哪些优势？
2. 如何在 azd 部署中处理数据库迁移？
3. 有哪些零停机部署策略？
4. 如何管理服务之间的依赖关系？
5. 多区域部署有哪些注意事项？

### 模块 4：部署前验证 (第 5 周)

#### 学习目标
- 实施全面的部署前检查
- 掌握容量规划和资源验证
- 了解 SKU 选择和成本优化
- 构建自动化验证管道

#### 需要掌握的关键概念
- Azure 资源配额和限制
- SKU 选择标准和成本影响
- 自动化验证脚本和工具
- 容量规划方法
- 性能测试和优化

#### 练习

**练习 4.1：容量规划**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**练习 4.2：部署前检查**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**练习 4.3：SKU 优化**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### 自我评估问题
1. 哪些因素应影响 SKU 选择？
2. 如何在部署前验证 Azure 资源是否可用？
3. 部署前检查系统的关键组成部分是什么？
4. 如何估算和控制部署成本？
5. 容量规划需要哪些关键监控？

### 模块 5：故障排除和调试 (第 6 周)

#### 学习目标
- 掌握系统化故障排除方法
- 培养调试复杂部署问题的专业能力
- 实施全面的监控和警报
- 构建事件响应和恢复流程

#### 需要掌握的关键概念
- 常见部署故障模式
- 日志分析和关联技术
- 性能监控和优化
- 安全事件检测和响应
- 灾难恢复和业务连续性

#### 练习

**练习 5.1：故障排除场景**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**练习 5.2：监控实施**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**练习 5.3：事件响应**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### 自我评估问题
1. azd 部署故障排除的系统化方法是什么？
2. 如何关联多个服务和资源的日志？
3. 哪些监控指标对于及早发现问题最为关键？
4. 如何实施有效的灾难恢复流程？
5. 事件响应计划的关键组成部分是什么？

### 模块 6：高级主题和最佳实践 (第 7-8 周)

#### 学习目标
- 实施企业级部署模式
- 掌握 CI/CD 集成和自动化
- 开发自定义模板并为社区做贡献
- 了解高级安全和合规要求

#### 需要掌握的关键概念
- CI/CD 管道集成模式
- 自定义模板的开发和分发
- 企业治理和合规
- 高级网络和安全配置
- 性能优化和成本管理

#### 练习

**练习 6.1：CI/CD 集成**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**练习 6.2：自定义模板开发**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**练习 6.3：企业级实施**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### 自我评估问题
1. 如何将 azd 集成到现有的 CI/CD 工作流中？
2. 开发自定义模板时有哪些关键注意事项？
3. 如何在 azd 部署中实施治理和合规？
4. 企业规模部署有哪些最佳实践？
5. 如何为 azd 社区有效做出贡献？

## 实践项目

### 项目 1：个人作品集网站
<strong>复杂度</strong>: 初级  
<strong>时长</strong>: 1-2 周

使用以下方式构建并部署个人作品集网站：
- 在 Azure Storage 上托管静态网站
- 自定义域配置
- 集成 CDN 以提升全球访问性能
- 自动化部署管道

<strong>交付成果</strong>:
- 部署在 Azure 上的可用网站
- 用于作品集部署的自定义 azd 模板
- 部署流程文档
- 成本分析和优化建议

### 项目 2：任务管理应用程序
<strong>复杂度</strong>: 中级  
<strong>时长</strong>: 2-3 周

创建一个全栈任务管理应用程序，其中包括：
- 部署到 App Service 的 React 前端
- 具有身份验证功能的 Node.js API 后端
- 带迁移功能的 PostgreSQL 数据库
- Application Insights 监控

<strong>交付成果</strong>:
- 具有用户身份验证功能的完整应用程序
- 数据库架构和迁移脚本
- 监控仪表板和警报规则
- 多环境部署配置

### 项目 3：微服务电子商务平台
<strong>复杂度</strong>: 高级  
<strong>时长</strong>: 4-6 周

设计并实现基于微服务的电子商务平台：
- 多个 API 服务 (目录、订单、支付、用户)
- 与 Service Bus 集成消息队列
- 使用 Redis 缓存优化性能
- 全面的日志记录和监控

<strong>参考示例</strong>: 请参阅 [微服务架构](../../../examples/container-app/microservices) 了解双服务学习示例和部署指南。队列、持久化、身份验证、支付处理和生产环境加固属于单独的项目工作。

<strong>交付成果</strong>:
- 完整的微服务架构
- 服务间通信模式
- 性能测试和优化
- 可用于生产环境的安全实现

## 评估和认证

### 知识测验

在每个模块结束后完成以下评估：

**模块 1 评估**: 基本概念和安装
- 有关核心概念的选择题
- 实际安装和配置任务
- 简单部署练习

**模块 2 评估**: 配置和环境
- 环境管理场景
- 配置故障排除练习
- 安全配置实施

**模块 3 评估**: 部署和预配
- 基础设施设计挑战
- 多服务部署场景
- 性能优化练习

**模块 4 评估**: 部署前验证
- 容量规划案例研究
- 成本优化场景
- 验证管道实施

**模块 5 评估**: 故障排除和调试
- 问题诊断练习
- 监控实施任务
- 事件响应模拟

**模块 6 评估**: 高级主题
- CI/CD 管道设计
- 自定义模板开发
- 企业架构场景

### 最终综合项目

设计并实现一个完整解决方案，以展示对所有概念的掌握：

<strong>要求</strong>:
- 多层应用程序架构
- 多个部署环境
- 全面的监控和警报
- 安全和合规实施
- 成本优化和性能调优
- 完整的文档和运行手册

<strong>评估标准</strong>:
- 技术实现质量
- 文档完整性
- 对安全和最佳实践的遵循情况
- 性能和成本优化
- 故障排除和监控效果

## 学习资源和参考资料

### 官方文档
- [Azure Developer CLI 文档](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Bicep 文档](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure 架构中心](https://learn.microsoft.com/en-us/azure/architecture/)

### 社区资源
- [AZD 模板库](https://azure.github.io/awesome-azd/)
- [Azure-Samples GitHub 组织](https://github.com/Azure-Samples)
- [Azure Developer CLI GitHub 存储库](https://github.com/Azure/azure-dev)

### 练习环境
- [Azure 免费帐户](https://azure.microsoft.com/free/)
- [Azure DevOps 免费层](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### 其他工具
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Azure Tools 扩展包](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## 学习计划建议

### 全日制学习 (8 周)
- **第 1-2 周**: 模块 1-2 (入门、配置)
- **第 3-4 周**: 模块 3-4 (部署、部署前验证)
- **第 5-6 周**: 模块 5-6 (故障排除、高级主题)
- **第 7-8 周**: 实践项目和最终评估

### 非全日制学习 (16 周)
- **第 1-4 周**: 模块 1 (入门)
- **第 5-7 周**: 模块 2 (配置和环境)
- **第 8-10 周**: 模块 3 (部署和预配)
- **第 11-12 周**: 模块 4 (部署前验证)
- **第 13-14 周**: 模块 5 (故障排除和调试)
- **第 15-16 周**: 模块 6 (高级主题和评估)

---

## 进度跟踪和评估框架

### 章节完成清单

使用以下可衡量的成果跟踪每章的学习进度：

#### 📚 第 1 章：基础知识和快速入门
- [ ] <strong>完成安装</strong>: 已在你的平台上安装并验证 AZD
- [ ] <strong>首次部署</strong>: 已成功部署 todo-nodejs-mongo 模板
- [ ] <strong>环境设置</strong>: 已配置首批环境变量
- [ ] <strong>资源导航</strong>: 已在 Azure 门户中浏览已部署的资源
- [ ] <strong>命令掌握</strong>: 能够熟练使用 AZD 基本命令

#### 🤖 第 2 章：AI 优先开发  
- [ ] **AI 模板部署**: 已成功部署 azure-search-openai-demo
- [ ] **RAG 实现**: 已配置文档索引和检索
- [ ] <strong>模型配置</strong>: 已设置多个用途不同的 AI 模型
- [ ] **AI 监控**: 已为 AI 工作负载实施 Application Insights
- [ ] <strong>性能优化</strong>: 已调整 AI 应用程序性能

#### ⚙️ 第 3 章：配置和身份验证
- [ ] <strong>多环境设置</strong>: 已配置开发、预发布和生产环境
- [ ] <strong>安全实施</strong>: 已设置托管标识身份验证
- [ ] <strong>机密管理</strong>: 已集成 Azure Key Vault 以保护敏感数据
- [ ] <strong>参数管理</strong>: 已创建特定于环境的配置
- [ ] <strong>身份验证掌握</strong>: 已实施安全的访问模式

#### 🏗️ 第 4 章：基础设施即代码和部署
- [ ] <strong>自定义模板创建</strong>: 已构建多服务应用程序模板
- [ ] **掌握 Bicep**: 已创建模块化、可重用的基础设施组件
- [ ] <strong>部署自动化</strong>: 已实施部署前/部署后挂钩
- [ ] <strong>架构设计</strong>: 已部署复杂的微服务架构
- [ ] <strong>模板优化</strong>: 已针对性能和成本优化模板

#### 🎯 第 5 章：多智能体 AI 解决方案
- [ ] <strong>零售架构审查</strong>: 已识别缺失的应用程序组件，并规划其实施和验证
- [ ] <strong>智能体自定义</strong>: 已修改 Customer 和 Inventory 智能体的行为
- [ ] <strong>架构扩展</strong>: 已实施负载均衡和自动缩放
- [ ] <strong>生产环境监控</strong>: 已设置全面的监控和警报
- [ ] <strong>性能调优</strong>: 已优化多智能体系统的性能

#### 🔍 第 6 章：部署前验证和规划
- [ ] <strong>容量分析</strong>: 分析应用程序的资源需求
- [ ] **SKU 优化**: 选择经济高效的服务层级
- [ ] <strong>验证自动化</strong>: 实施部署前检查脚本
- [ ] <strong>成本规划</strong>: 制定部署成本估算和预算
- [ ] <strong>风险评估</strong>: 识别并缓解部署风险

#### 🚨 第 7 章：故障排查与调试
- [ ] <strong>诊断技能</strong>: 成功调试故意设置故障的部署
- [ ] <strong>日志分析</strong>: 有效使用 Azure Monitor 和 Application Insights
- [ ] <strong>性能调优</strong>: 优化运行缓慢的应用程序
- [ ] <strong>恢复流程</strong>: 实施备份和灾难恢复
- [ ] <strong>监控设置</strong>: 创建主动监控和警报

#### 🏢 第 8 章：生产与企业模式
- [ ] <strong>企业安全</strong>: 实施全面的安全模式
- [ ] <strong>治理框架</strong>: 设置 Azure Policy 和资源管理
- [ ] <strong>高级监控</strong>: 创建仪表板和自动化警报
- [ ] **CI/CD 集成**: 构建自动化部署管道
- [ ] <strong>合规性实施</strong>: 满足企业合规性要求

### 学习时间表与里程碑

#### 第 1-2 周：打好基础
- <strong>里程碑</strong>: 使用 AZD 部署首个 AI 应用程序
- <strong>验证</strong>: 可通过公共 URL 访问的正常运行应用程序
- <strong>技能</strong>: 基本 AZD 工作流和 AI 服务集成

#### 第 3-4 周：精通配置
- <strong>里程碑</strong>: 使用安全身份验证进行多环境部署
- <strong>验证</strong>: 将同一应用程序部署到开发环境/预发布环境/生产环境
- <strong>技能</strong>: 环境管理和安全实施

#### 第 5-6 周：精通基础设施
- <strong>里程碑</strong>: 适用于复杂多服务应用程序的自定义模板
- <strong>验证</strong>: 由另一名团队成员部署的可复用模板
- <strong>技能</strong>: 精通 Bicep 和基础设施自动化

#### 第 7-8 周：高级 AI 实施
- <strong>里程碑</strong>: 可用于生产环境的多智能体 AI 解决方案
- <strong>验证</strong>: 能够在监控下处理真实负载的系统
- <strong>技能</strong>: 多智能体编排和性能优化

#### 第 9-10 周：做好生产就绪准备
- <strong>里程碑</strong>: 符合企业级要求且全面合规的部署
- <strong>验证</strong>: 通过安全审查和成本优化审计
- <strong>技能</strong>: 治理、监控和 CI/CD 集成

### 评估与认证

#### 知识验证方法
1. <strong>实践部署</strong>: 为每一章构建可运行的应用程序
2. <strong>代码审查</strong>: 评估模板和配置的质量
3. <strong>问题解决</strong>: 故障排查场景及解决方案
4. <strong>同伴教学</strong>: 向其他学习者讲解概念
5. <strong>社区贡献</strong>: 分享模板或改进成果

#### 职业发展成果
- <strong>作品集项目</strong>: 学习部署和架构练习；生产就绪需要单独实施和审查
- <strong>技术技能</strong>: 掌握符合行业标准的 AZD 和 AI 部署专业技能
- <strong>问题解决能力</strong>: 独立进行故障排查和优化
- <strong>社区认可</strong>: 积极参与 Azure 开发者社区
- <strong>职业发展</strong>: 可直接应用于云和 AI 相关岗位的技能

#### 成功指标
- <strong>部署成功率</strong>: >部署成功率
- <strong>故障排查耗时</strong>: <30 分钟即可解决常见问题
- <strong>性能优化</strong>: 可证明的成本和性能改进
- <strong>安全审查</strong>: 根据组织的要求记录控制措施和未解决的差距；完成课程并不代表通过合规认证
- <strong>知识传递</strong>: 指导其他开发人员的能力

### 持续学习与社区参与

#### 紧跟最新动态
- **Azure 更新**: 关注 Azure Developer CLI 发行说明
- <strong>社区活动</strong>: 参与 Azure 和 AI 开发者活动
- <strong>文档</strong>: 为社区文档和示例做出贡献
- <strong>反馈循环</strong>: 对课程内容和 Azure 服务提供反馈

#### 职业发展
- <strong>专业人脉</strong>: 结识 Azure 和 AI 专家
- <strong>演讲机会</strong>: 在会议或聚会上分享所学
- <strong>开源贡献</strong>: 为 AZD 模板和工具做出贡献
- <strong>指导</strong>: 指导其他开发人员学习 AZD

---

**章节导航:**
- **📚 课程主页**: [AZD 初学者指南](../README.md)
- **📖 开始学习**: [第 1 章：基础与快速入门](../README.md#-chapter-1-foundation--quick-start)
- **🎯 进度跟踪**: 跟踪你在这个全面的 8 章学习体系中的进展
- **🤝 社区**: [Azure Discord](https://discord.gg/microsoft-azure) ，获取支持并参与讨论

<strong>学习进度跟踪</strong>: 使用这份结构化指南，通过循序渐进的实践学习掌握 Azure Developer CLI，并获得可衡量的成果和职业发展收益。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->