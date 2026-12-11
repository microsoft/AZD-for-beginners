# 7. 总结与后续步骤

> [!TIP]
> <strong>主要收获</strong>

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. 您完成的内容

恭喜！在本次研讨会中，您已成功完成：

| 模块 | 成果 |
|:---|:---|
| **模块 1** | 了解 Azure Developer CLI 并选择了一个 AI 模板 |
| **模块 2** | 部署并验证了一个完整的 AI 智能体解决方案 |
| **模块 3** | 剖析模板以了解其架构 |
| **模块 4** | 探索了 `azure.yaml` 配置和生命周期挂钩 |
| **模块 5** | 根据您自己的场景自定义模板 |
| **模块 6** | 安全地拆除基础设施并管理资源 |

---

## 2. 掌握的关键概念

### Azure Developer CLI (azd)
- `azd init` - 从模板初始化项目
- `azd up` - 通过一条命令进行预配和部署
- `azd env` - 管理环境变量
- `azd down` - 安全地清理资源

### AZD 模板结构
- `azure.yaml` - 配置和部署挂钩
- `infra/` - Bicep 基础设施即代码
- `src/` - 应用程序源代码
- `scripts/` - 自动化和设置脚本

### Microsoft Foundry 功能
- 用于智能助理的 AI 智能体服务
- 用于知识检索的文件搜索和 Azure AI 搜索
- 内置跟踪、监视和评估功能
- 用于 AI 安全验证的红队测试

---

## 3. 继续您的学习之旅

### 推荐的后续步骤

| 路径 | 资源 | 时间 |
|:---|:---|:---|
| <strong>完成课程</strong> | [AZD 初学者课程](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | 自定进度 |
| <strong>尝试其他模板</strong> | [Microsoft Foundry 模板](https://ai.azure.com/templates) | 1-2 小时 |
| <strong>深入学习</strong> | [Azure Developer CLI 文档](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | 持续进行 |
| <strong>社区</strong> | [Azure Discord](https://aka.ms/foundry/discord) | 立即加入！ |

### 推荐接下来尝试的模板

1. **[开始使用 AI 聊天](https://github.com/Azure-Samples/get-started-with-ai-chat)** - 使用您的数据进行基础聊天
2. **[Azure Search OpenAI 演示](https://github.com/Azure-Samples/azure-search-openai-demo)** - 高级 RAG 模式
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - 企业零售场景

---

## 4. 研讨会挑战

准备好测试您的技能了吗？试试以下挑战：

| 挑战 | 描述 | 难度 |
|:---|:---|:---|
| **1. 多智能体场景** | 为其他行业（例如医疗保健、金融）部署并自定义解决方案 | ⭐⭐ |
| **2. 自定义知识库** | 添加您自己的数据文件并创建自定义搜索索引 | ⭐⭐⭐ |
| **3. 生产环境部署** | 使用 `azd pipeline config` 通过 GitHub Actions 设置 CI/CD | ⭐⭐⭐⭐ |

---

## 5. 分享您的反馈

您的反馈有助于我们改进本次研讨会！

- **GitHub Issues**：[提交反馈](https://github.com/microsoft/azd-for-beginners/issues) - 添加标签 `Workshop`
- **Discord**：加入 [Microsoft Foundry Discord](https://aka.ms/foundry/discord) - 在 `#get-help` 中发帖
- <strong>贡献</strong>：提交拉取请求，帮助改进本次研讨会！

---

## 谢谢！🎉

感谢您完成 AZD for AI Developers 研讨会。希望这次体验让您掌握了在 Azure 上构建和部署 AI 应用程序所需的技能，并增强了您的信心。

**继续构建，持续学习，欢迎加入 Azure AI 开发者社区！**

---

| | |
|:---|:---|
| **📚 课程主页** | [AZD 初学者课程](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 文档** | [Azure Developer CLI 文档](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ AI 模板** | [Microsoft Foundry 模板](https://ai.azure.com/templates) |
| **💬 社区** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->