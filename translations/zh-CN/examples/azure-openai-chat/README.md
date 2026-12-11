# Azure OpenAI 聊天 — 本地 CLI 和 AZD 基础设施

**级别:** 中级 · **时长:** 包括设置在内 35–60 分钟

此示例会预配一个 **Azure OpenAI 资源和 Key Vault**, 然后运行一个
交互式 Python 聊天 CLI <strong>在你的计算机上</strong>. 它不会托管 Web 应用程序
或 Container App。默认模型为 `gpt-4.1`，版本 `2025-04-14`，
`GlobalStandard` 部署容量为 20。请在预配前检查
所选区域中的当前可用性和配额；模型生命周期日期可能会变化。

## 学习目标

- 使用 Bicep 和 azd 预配模型基础设施。
- 从 Key Vault 检索 API 密钥，而不将其放入部署输出中。
- 发送 Chat Completions 请求并维护对话历史记录。
- 解读令牌计数和成本估算的局限性。

```mermaid
flowchart LR
    Deploy[azd provision + Bicep] --> AOAI[Azure OpenAI deployment]
    Deploy --> KV[Key Vault stores endpoint + API key]
    Shell[Your authenticated Azure CLI] -->|Read secret into local environment| KV
    Chat[Local Python chat CLI] -->|HTTPS + API key| AOAI
```

此示例不包含托管标识运行时集成、多区域故障转移、自定义
速率限制器、流式传输模式或托管计算。OpenAI SDK
最多会对可重试故障重试两次；CLI 会报告其余错误。

## 先决条件

- 当前稳定版 [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (审核时发布的版本：1.37.2).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.10+** (建议使用 3.11) 以及虚拟环境。
- 具有创建 Cognitive Services 和 Key Vault 资源、部署模型以及读取保管库机密权限的
  Azure 订阅。
- 区域可用性以及 `GlobalStandard` 配额 `gpt-4.1`。访问要求
  取决于订阅和功能；没有保证的审批时间表。

```bash
azd version
az version
python --version
azd auth login
az login
```

这是彼此独立的身份验证会话。请在运行以下命令前，在这两个
工具中选择相同的订阅。

## 快速入门 (Bash)

从仓库根目录运行：

```bash
cd examples/azure-openai-chat
azd env new myopenai
azd provision
```

选择一个受支持的区域。预配操作会创建资源组、OpenAI 帐户、
模型部署、Key Vault 和 `openai-endpoint`/`openai-api-key` 机密。
没有 <strong>需要部署的服务</strong> 在 `azure.yaml`.

加载非机密输出，并将机密提取到当前 shell 中：

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
KV_NAME="$(azd env get-value AZURE_KEY_VAULT_NAME)"
export AZURE_OPENAI_API_KEY="$(az keyvault secret show \
  --vault-name "$KV_NAME" --name openai-api-key --query value --output tsv)"

python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

在 PowerShell 中，使用 `.\.venv\Scripts\Activate.ps1` 激活，并使用
设置环境变量 `$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT`
(，模型也同样如此)。使用
`$env:AZURE_OPENAI_API_KEY = az keyvault secret show --vault-name $KV_NAME --name openai-api-key --query value -o tsv`.
检索 API 密钥。先 `$KV_NAME = azd env get-value AZURE_KEY_VAULT_NAME` 设置。

不要打印、提交或将 API 密钥粘贴到问题报告中。CLI 会读取进程
环境变量；它 <strong>不会</strong> 提取 Key Vault 机密或加载 `.env` 文件。
`config.py` 会在启动时验证终结点、令牌限制和温度。

预期输出 (内容和用量各不相同):

```text
Azure OpenAI Chat Application
Model: gpt-4.1
...
You: Say hello in one sentence.
Assistant: Hello! How can I help you today?
[Tokens: ... | Cost: $...]
```

命令： `stats` 显示总数， `clear` 清除对话历史记录，而
`quit`/`exit` 结束会话。没有 `--stream`, `--show-tokens`, `tokens`,
或 `cost` 命令。

## 验证部署

加载上述 shell 变量后：

```bash
curl --fail-with-body \
  "${AZURE_OPENAI_ENDPOINT%/}/openai/deployments/${AZURE_OPENAI_MODEL}/chat/completions?api-version=2024-10-21" \
  -H "Content-Type: application/json" \
  -H "api-key: $AZURE_OPENAI_API_KEY" \
  -d '{"messages":[{"role":"user","content":"Say hello!"}],"max_tokens":50}'

az keyvault secret list --vault-name "$KV_NAME" --query "[].name" -o table
```

成功：API 返回 HTTP 200，且包含 `choices[0].message.content` 和 `usage`;
保管库中列出 `openai-api-key` 和 `openai-endpoint`。ARM 部署成功
本身并不能验证推理是否正常。

## 文件和配置

```text
azure.yaml                         # Infrastructure-only AZD project
infra/main.bicep                   # Subscription deployment
infra/main.parameters.json         # Environment, location, principal ID
infra/resources/openai.bicep       # Account + model
infra/resources/keyvault.bicep     # Vault + deploying user's secret access policy
infra/resources/secrets.bicep      # Writes secrets, no key output
src/chat.py                        # Interactive CLI
src/config.py                      # Environment validation
src/requirements.txt               # Python packages
```

若要更改预配的模型/版本/容量，请编辑
`infra/main.bicep` 中的默认值，然后运行 `azd provision`。在 `AZURE_OPENAI_MODEL` shell 中设置
只会选择一个 <strong>现有部署名称</strong>; ，不会部署另一个模型。

| 运行时变量 | 默认值 / 来源 |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | 必需；azd 非机密输出 |
| `AZURE_OPENAI_API_KEY` | 必需；从 Key Vault 检索 |
| `AZURE_OPENAI_MODEL` | `gpt-4.1`；Azure 部署名称 |
| `AZURE_OPENAI_MAX_TOKENS` | 800 (验证范围 1–4096) |
| `AZURE_OPENAI_TEMPERATURE` | 0.7 (范围 0–2) |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | 0.002 美元；仅作示例的未缓存输入费率 |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | 0.008 美元；仅作示例的输出费率 |

## 成本和安全限制

成本显示只是 <strong>估算</strong>, ，并非 Azure 账单。它将 API 令牌
用量乘以配置的费率，但不考虑缓存输入折扣、
区域/SKU 差异、税费、价格变动或失败后/重试的调用。
使用其他模型或 SKU 时，请 <strong>覆盖这两种费率</strong> ，并核实当前的
[Azure OpenAI 定价](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

举例来说，100 个请求，每个请求使用 500 个未缓存输入令牌和 200 个输出令牌，
按默认费率计算，费用为 `100 × (500/1000 × .002 + 200/1000 × .008) = $0.26`.
Key Vault 操作和/存储会产生单独费用。此模板没有固定的 $50/月
费，也不会为此本地 CLI 托管计算资源。

保管库对部署主体使用访问策略；这并非 RBAC 或
托管标识应用示例。此示例使用公共终结点和 API 密钥身份验证，
用于教学。调整为生产用途之前，请限制权限并添加适当的标识、/网络
控制措施。

## 实践练习

### 1. 验证上下文并重置

**开始:** 运行 CLI。 **目标:** 观察历史记录。
说“记住单词 cedar”，然后问“我让你记住的是什么单词？”
运行 `stats`；两个成功的轮次应计为两条已交换消息。
运行 `clear` 和 `stats`；已交换消息应为零， (令牌总数仍然保留).
模型的具体措辞并不确定。

### 2. 更改响应限制

**开始:** 退出 CLI，但保留相同的 shell。
运行 `export AZURE_OPENAI_MAX_TOKENS=100`，重启 `python src/chat.py`，并要求它
简短说明 azd。检查横幅是否显示 100。
使用 `unset AZURE_OPENAI_MAX_TOKENS`恢复。较小的响应限制不会
减少已发送的历史记录令牌。

### 常见问题

- **缺少环境变量:** 预配过程不会导出 shell 值；
  请重复导出步骤。新终端也需要重新设置这些值。
- **读取 Key Vault 时出现 403:** 请验证 Azure CLI 订阅/登录状态，以及保管库访问策略中的主体
  。策略更改可能需要一段时间才能生效。
- **推理时出现 404:** 请检查部署名称、终结点和部署状态。
- **推理时出现 429:** 等待速率限制重置；验证区域模型配额。
  CLI 会从历史记录中移除失败的轮次，因此重试不会造成重复。
- **上下文长度:** 此示例不会截短较长的对话；请使用 `clear`.
- **模型不可用/已停用:** 请查阅当前模型可用性，并同时更新
  模型/版本/SKU；API 版本和模型版本是不同的设置。

## 清理和后续步骤

```bash
azd down
unset AZURE_OPENAI_API_KEY
```

Key Vault 软删除保留期为七天；清除数据需要单独的权限。
没有已提交的测试套件；不要运行不存在的 `pytest tests/` 命令。
扩展代码前，请添加模拟 API 测试。

[容器示例](../../../../examples/container-app) · [零售架构蓝图](../retail-scenario.md) ·
[课程主页](../../README.md) · [报告问题](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->