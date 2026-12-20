# 无密码 Azure OpenAI 聊天

此中级示例会创建一个 **专用的 Microsoft Foundry 账户和项目，
以及模型部署**, 然后在你的计算机上运行 Python 聊天 CLI。它使用
Microsoft Entra 登录和 OpenAI **v1 Responses API**. 无需 API 密钥、密码、
Key Vault 密钥或托管式聊天应用程序。

默认值为 `gpt-6.1-sol`，版本 `2026-09-29`, `GlobalStandard`，容量为 10。
Azure 模型目录报告此版本于 `GenerallyAvailable` 在美国东部 2 区
的可用情况。可用性和配额取决于你的订阅。请在部署前检查
当前目录和 [模型生命周期指南](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
；请勿选择已弃用或已退役的版本。

## 你将学到的内容

- 使用 azd/和 Bicep 预配隔离的 Foundry 项目和模型。
- 向已登录的身份授予 `Cognitive Services OpenAI User` 访问权限。
- 使用自动令牌刷新，而不在应用程序中保存凭据。
- 在本地保留对话历史记录，并解读用量，而不凭空估算费用。

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## 先决条件

使用当前稳定版 [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(经核实的版本： **1.40.2**)、Azure CLI 和 Python **3.11+**. 执行部署的账户
必须有权创建 Foundry 资源、模型部署和
角色分配。推理使用已登录的身份，而不仅仅依赖资源管理
权限。

```bash
azd auth login
az login
azd version
az version
```

为每个工具选择预期的订阅。不要将令牌或账户
详细信息复制到源代码、屏幕截图、问题报告或 PR 描述中。

## 预配并运行

在仓库根目录中，初始化此示例的环境：

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

请在接受之前检查资源和角色分配变更。
中没有应用程序服务； `azure.yaml`; `azd provision` 会创建基础设施。
项目命名为 `chat-learning` 新建账户中的项目。

**Bash:**

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

**PowerShell:**

```powershell
$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT
$env:AZURE_OPENAI_MODEL = azd env get-value AZURE_OPENAI_MODEL
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r src\requirements.txt
python src\chat.py
```

预期结果：显示模型名称和令牌上限，随后显示 `You:`。请询问一个
简短的问候语。成功的响应会包含文本和非零令牌数。
SDK 使用 `DefaultAzureCredential` 并自动刷新令牌。
账户已禁用本地密钥身份验证。

命令： `stats`, `clear`和 `quit`/`exit`. `clear` 会清除对话历史记录
，但会保留会话用量总计。请求会设置 `store=False`；应用程序
仅在内存中保留历史记录。这并不保证服务端完全不
记录或保留数据：请查看服务的数据处理政策。

## 配置和费用

| 运行时变量 | 含义 |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | 必需的 HTTPS 资源终结点，不含 API 路径 |
| `AZURE_OPENAI_MODEL` | 部署名称；默认值为 `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | 包含推理内容的输出预算；默认值为 4096，范围为 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | 可选的每 1,000 个输入令牌的美元费率 |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | 可选的每 1,000 个输出令牌的美元费率 |

设置 <strong>两项</strong> 价格，或都不设置。如果不设置，CLI 会报告 `not configured`,
而不是给出误导性的零美元估算。费率不会根据部署
名称推断得出。配置的估算不考虑缓存输入折扣、SKU/区域
差异、重试或税费；请核实 [当前价格](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

若要选择其他当前模型，请更改 `openAIModelName`, `openAIModelVersion`,
和 `openAICapacity` 中的 `infra/main.bicep`，检查目录中的生命周期、SKU/、/配额，然后
重新预配。运行时模型变量只能选择现有部署。
此示例有意省略 temperature，因为并非所有
推理模型都支持它。示例使用 `max_output_tokens` 而非旧版 `max_tokens`.

## 验证和故障排除

```bash
python -m unittest discover -s tests -p "test_*.py"
```

这些是模拟的回归测试，并不能证明云端推理正常。请在预配后运行 CLI，验证实时推理。通过询问模型记住
来测试上下文，然后询问它你提供的是哪个词。确切的模型措辞可能有所不同。
`cedar`，然后询问你提供的是哪个词。确切的模型措辞可能有所不同。

- **403:** 检查已登录的租户和 `Cognitive Services OpenAI User` 角色；
  新分配的角色可能需要几分钟才能生效。
- **404:** 检查终结点、部署名称、模型状态和所选环境。
- **429:** 等待并核实区域配额。失败的轮次不会进入本地历史记录。
- **响应不完整:** 提高输出令牌预算或检查内容筛选器。
- **对话过长:** 使用 `clear`；此示例不会缩减上下文。

为便于学习，此示例启用了公共终结点。构建托管服务前，请添加应用程序身份验证、网络
控制、评估、监控和持久化存储。
此项目不会部署代理、自动故障转移或生产环境加固措施。

## 清理

在此示例目录中，请在确认前检查确切的资源：

```bash
azd down
```

**迁移:** 较早的修订版本创建了基于 API 密钥的 OpenAI 账户和
Key Vault。此修订版本创建了不同的无密码账户/项目拓扑结构。
使用 <strong>新环境</strong>, 然后单独检查并删除任何旧环境；
增量重新部署不会自动删除旧 Key Vault/机密。

[v1 API 和身份验证](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [示例索引](../README.md) · [课程主页](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->