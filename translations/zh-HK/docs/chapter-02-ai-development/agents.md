# 使用 Azure Developer CLI 建立 AI 代理程式

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 2 章 - AI 優先開發
- **⬅️ 上一章**: [Microsoft Foundry 整合](microsoft-foundry-integration.md)
- **➡️ 下一章**: [AI 模型部署](ai-model-deployment.md)
- **🚀 進階**: [多代理程式方案](../../examples/retail-scenario.md)

---

## 簡介

AI 代理程式是自主程式，能感知環境、作出決定，並採取行動以達成特定目標。與回應提示的簡單聊天機械人不同，代理程式可以：

- <strong>使用工具</strong> - 呼叫 API、搜尋資料庫、執行程式碼
- <strong>規劃和推理</strong> - 將複雜任務分解為多個步驟
- <strong>從情境中學習</strong> - 保留記憶並調整行為
- <strong>協作</strong> - 與其他代理程式合作 (多代理程式系統)

本指南會示範如何使用 Azure Developer CLI 將 AI 代理程式部署至 Azure (azd).

使用對話情境並不等同模型訓練：持續記憶、存取控制和資料保留必須由應用程式/設定。

> **Foundry 正式推出更新 (2026-11-09):** 安裝正式推出的 `microsoft.foundry` 1.0 套件，其中包含 `azd >= 1.37.0`。評估工具須另外安裝；套件公告並未將下方的選用預覽功能和傳統 SDK 片段列為正式推出內容。本指南根據 [正式推出公告](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/) 和文件編寫，並非根據即時 Azure 部署。

## 學習目標

完成本指南後，你將能夠：
- 了解 AI 代理程式的概念，以及它們與聊天機械人的分別
- 使用 AZD 部署預先建置的 AI 代理程式範本
- 設定 Foundry Agents 以建立自訂代理程式
- 實作基本代理程式模式 (工具使用、RAG、多代理程式)
- 監視和偵錯已部署的代理程式

## 學習成果

完成後，你將能夠：
- 使用單一命令將 AI 代理程式應用程式部署至 Azure
- 設定代理程式工具和功能
- 實作檢索增強生成 (RAG) 與代理程式
- 為複雜工作流程設計多代理程式架構
- 疑難排解常見的代理程式部署問題

---

## 🤖 代理程式與聊天機械人有何不同？

| 功能 | 聊天機械人 | AI 代理程式 |
|---------|---------|----------|
| <strong>行為</strong> | 回應提示 | 自主採取行動 |
| <strong>工具</strong> | 可能會使用檢索或工具 | 通常會在以目標為導向的循環中使用工具 |
| <strong>記憶</strong> | 視乎應用程式而定 | 只有明確實作後才會有持續記憶 |
| <strong>規劃</strong> | 單次回應 | 多步驟推理 |
| <strong>協作</strong> | 單一實體 | 可以與其他代理程式合作 |

### 簡單比喻

- <strong>聊天機械人</strong> = 在資訊服務台回答問題的熱心職員
- **AI 代理程式** = 可以代你打電話、預約和完成任務的私人助理

---

## 🚀 快速入門：部署你的第一個代理程式

在一個 <strong>全新的空白工作目錄</strong>. 結尾的 `.` 會在該處初始化；若未明確指定目的地，目前版本的 AZD 可能會建立以範本命名的子目錄，而且不會切換你的 Shell 目錄。請將不同範本的/環境放在不同目錄中。

以下的時間/和成本範圍只供參考，並非經核實的報價。部署前，請確認各範例目前的先決條件、定價、模型配額和選用服務。

### 選項 1：Foundry Agents 範本 (建議)

```bash
# Initialize the AI agents template
azd init --template get-started-with-ai-agents .

# Deploy to Azure
azd up
```

**部署內容:** 範例目前的基礎結構和所選選項會決定模型、工具、代管和監視資源。佈建前請查看其 README 和 `infra/` ；不要假設每個代理程式範本都包含 Search 或網頁介面。

**時間:** ~15-20 分鐘
**成本:** ~$100-150/每月 (開發)

### 選項 2：使用 Prompty 的創意寫作代理程式

```bash
# Initialize the Prompty-based agent template
azd init --template https://github.com/Azure-Samples/contoso-creative-writer .

# Deploy to Azure
azd up
```

**部署內容:** FastAPI/Prompty 多代理程式寫作範例，使用 Azure OpenAI、Bing Grounding 和 Azure AI Search。舊版 `agent-openai-python-prompty` 存放庫會重新導向至此；它並不是精簡的 Azure Functions 氣象代理程式範本。請按照目前的 README，準備代管、模型配額和 Bing Grounding 的先決條件。

**時間:** ~10-15 分鐘
**成本:** ~$50-100/每月 (開發)

### 選項 3：RAG 聊天代理程式

```bash
# Initialize RAG chat template
azd init --template azure-search-openai-demo .

# Deploy to Azure
azd up
```

**部署內容:**
- ✅ Microsoft Foundry Models
- ✅ Azure AI Search（含範例資料）
- ✅ 文件處理管道
- ✅ 附有引用來源的聊天介面

**時間:** ~15-25 分鐘
**成本:** ~$80-150/每月 (開發)

### 選項 4：使用 Foundry 正式推出套件的代管代理程式

請參閱 [完整的代管代理程式逐步教學](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 以了解基本的 Python Agent Framework Responses API 範例。此程式碼部署途徑需要 Python 3.13+、目前版本的 uv、Foundry 權限和區域模型配額。使用 Azure CLI 憑證時，請另外驗證本機 SDK 呼叫。

```bash
azd auth login
azd ext install microsoft.foundry
```

在空白目錄中初始化範例：

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

選擇新專案或現有專案，檢視 `azure.yaml`，然後執行 `azd provision`。使用 `azd ai agent run` 開啟 Agent Inspector；然後在同一目錄的另一個終端機中執行 `azd ai agent invoke --local "Explain how this agent is hosted."`。在本機確認後，使用 `azd deploy` 和 `azd ai agent invoke "Explain how this agent is hosted."` 比較已部署的回應。Foundry 會在遠端建置上載的原始程式碼；不需要在本機建置容器。

**適用時機 `azd ai agent init` 與 `azd init --template`:**

| 方法 | 最適合 | 運作方式 |
|----------|----------|------|
| `azd init --template` | 從可運作的範例應用程式開始 | 複製包含程式碼和基礎結構的完整範本存放庫 |
| `azd ai agent init --template` | 採用目前的 Foundry 代理程式專案 | 使用 `azure.yaml` 專案文件及其定義 |

> **提示:** 選項 1-3 以完整應用程式範本為起點；選項 4 則教你使用正式推出的代管代理程式工作流程。兩個初始化命令都不會自動遷移舊版代理程式資訊清單。若要在現有專案中加入直接代理程式定義，請參閱 [初始化和遷移指南](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init).

另外安裝 `azure.ai.evaluations` 以產生和檢視測試資料/評分準則、設定評估，並使用 `azd ai eval`執行。最佳化可以重用相容的評估；明確部署候選項目之前，請先檢視。重用較舊範例前，請按照 [評估工作流程](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) 和 [最佳化遷移指南](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration) 操作。清理時，重用的 Foundry 專案資源會保留在原處；新建立專案的資源群組則會刪除。請參閱 `azd down`逐步教學中的清理指南 [。](microsoft-foundry-integration.md#7-clean-up-deliberately).

---

## 🏗️ 代理程式架構模式

### 模式 1：配備工具的單一代理程式

最簡單的代理程式模式——一個可以使用多種工具的代理程式。

```mermaid
graph TD
    UI[User Interface] --> Agent[AI Agent<br/>gpt-4.1]
    Agent --> Search[Search Tool]
    Agent --> Database[Database Tool]
    Agent --> API[API Tool]
```

**最適合:**
- 客戶支援機械人
- 研究助理
- 資料分析代理程式

**相關應用程式範例:** `azure-search-openai-demo` 示範的是 RAG，而非通用的任意工具代理程式循環。

### 模式 2：RAG 代理程式 (檢索增強生成)

在產生回應前先檢索相關文件的代理程式。

```mermaid
graph TD
    Query[User Query] --> RAG[RAG Agent]
    RAG --> Vector[Vector Search]
    RAG --> LLM[LLM<br/>gpt-4.1]
    Vector -- Documents --> LLM
    LLM --> Response[Response with Citations]
```

**最適合:**
- 企業知識庫
- 文件問答系統
- 合規和法律研究

**AZD 範本:** `azure-search-openai-demo`

### 模式 3：多代理程式系統

多個專業代理程式合作處理複雜任務。

```mermaid
graph TD
    Orchestrator[Orchestrator Agent] --> Research[Research Agent<br/>gpt-4.1]
    Orchestrator --> Writer[Writer Agent<br/>gpt-4.1-mini]
    Orchestrator --> Reviewer[Reviewer Agent<br/>gpt-4.1]
```

**最適合:**
- 複雜內容生成
- 多步驟工作流程
- 需要不同專業知識的任務

**深入了解:** [多代理程式協調模式](../chapter-06-pre-deployment/coordination-patterns.md)

---

## ⚙️ 設定代理程式工具

代理程式能夠使用工具時，功能會大幅增強。以下說明如何設定常見工具：

### 在 Foundry Agents 中設定工具

這個 **傳統 Agent Service SDK 片段** 適用於 `azure-ai-projects==1.0.0` 和 `azure-ai-agents==1.1.0` 搭配 `azure-identity`。它並非較新的版本化代理程式/Responses API；部分目前的 Foundry 範本會使用此 API，也不是 `azure.ai.agents` AZD 擴充功能 (（另一個套件）)。請勿混用這些 API 世代。將 `PROJECT_ENDPOINT` 設為傳統 Foundry 專案端點，並將 `MODEL_DEPLOYMENT_NAME` 設為現有且受支援的模型部署；在本機使用 `az login` 進行驗證，並授予所需的專案權限。

```python
# agent_config.py
import os
from azure.ai.projects import AIProjectClient
from azure.ai.agents.models import FunctionTool
from azure.identity import DefaultAzureCredential

def search_knowledge_base(query: str) -> str:
    """Search the demonstration knowledge base.

    :param query: Search text.
    :return: Matching demonstration information.
    """
    # Local fixture only, not a production search implementation.
    return "Demo policy: returns are accepted within 30 days."

project_client = AIProjectClient(
    endpoint=os.environ["PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
search_tool = FunctionTool(functions={search_knowledge_base})
project_client.agents.enable_auto_function_calls(search_tool)
agent = project_client.agents.create_agent(
    model=os.environ["MODEL_DEPLOYMENT_NAME"],
    name="Support Agent",
    instructions="Use search_knowledge_base for policy questions. Label results as demo data.",
    tools=search_tool.definitions,
)
```

註冊函式結構描述並不會在服務上執行 Python。在此 SDK 中， `enable_auto_function_calls` 加上 `agents.runs.create_and_process(...)` 會在用戶端程序中執行已註冊的回呼。請參閱 [已發佈的 SDK 範例](https://github.com/Azure/azure-sdk-for-python/blob/azure-ai-agents_1.1.0/sdk/ai/azure-ai-agents/samples/agents_tools/sample_agents_auto_function_call.py)。完成後，請關閉用戶端，並刪除示範用代理程式和/執行緒。

### 環境設定

以下名稱是 <strong>說明用途的自訂範本輸入值</strong>, ，並非 AZD 內建參數。請先將每個值接駁至 `infra/main.parameters.json`、基礎結構和應用程式程式碼。單獨 `azd env set` 不會變更代理程式的工具或指示。

```bash
# Set up agent-specific environment variables
azd env set AZURE_OPENAI_MODEL "gpt-4.1"
azd env set AGENT_INSTRUCTIONS "You are a helpful assistant..."
azd env set ENABLE_CODE_INTERPRETER "true"
azd env set ENABLE_FILE_SEARCH "true"

# Apply wired infrastructure and application changes
azd up
```

---

## 📊 監視代理程式

### Application Insights 整合

如果你選用的範本有佈建 Application Insights 並設定檢測：

```bash
# Open monitoring dashboard
azd monitor --overview

# Open the Application Insights logs view (not a streaming log tail)
azd monitor --logs

# View live metrics
azd monitor --live
```

### 要追蹤的主要指標

| 指標 | 說明 | 目標 |
|--------|-------------|--------|
| 回應延遲 | 產生回應所需時間 | < 5 秒 |
| Token 用量 | 每個要求的 Token 數量 | 監察成本 |
| 工具呼叫成功率 | 成功執行工具的百分比 | > 95% |
| 錯誤率 | 失敗的代理程式要求 | < 1% |
| 使用者滿意度 | 意見評分 | > 4.0/5.0 |

### 代理程式自訂記錄

```python
import os
from azure.monitor.opentelemetry import configure_azure_monitor
from opentelemetry import trace

# Configure Azure Monitor with OpenTelemetry
configure_azure_monitor(
    connection_string=os.environ["APPLICATIONINSIGHTS_CONNECTION_STRING"]
)

tracer = trace.get_tracer(__name__)

def log_agent_interaction(user_query, agent_response, tools_used, latency_ms):
    with tracer.start_as_current_span("agent_interaction") as span:
        span.set_attributes({
            "query_length": len(user_query),  # Do not log raw prompts or personal data
            "response_length": len(agent_response),
            "tools_used": tools_used,
            "latency_ms": latency_ms
        })
```

> **注意:** 安裝所需套件： `pip install azure-monitor-opentelemetry`。它會帶入 OpenTelemetry 相依項目；匯入命名空間並不代表必須安裝一個同名套件 `opentelemetry`.

---

## 💰 成本考慮

### 按模式估算的每月成本

這些只是規劃參考範圍，並非報價或支出上限。區域、模型 Token、Search/計算 SKU、工具工作階段、儲存空間和流量都可能令成本超出範圍。部署前請查閱範例的成本指引和 Azure 定價。 `azd up`.

| 模式 | 開發環境 | 正式環境 |
|---------|-----------------|------------|
| 單一代理程式 | $50-100 | $200-500 |
| RAG 代理程式 | $80-150 | $300-800 |
| 多代理程式 (2-3 個代理程式) | $150-300 | $500-1,500 |
| 企業多代理程式 | $300-500 | $1,500-5,000+ |

### 成本最佳化提示

1. **簡單任務使用 gpt-4.1-mini** (前提是你的範本會使用此輸入值)
   ```bash
   azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
   ```

2. **為安全且重複的查詢實作有範圍限制的快取.** 將租用戶和/使用者授權、模型部署、指示及檢索版本納入快取金鑰，並設定到期時間。不要透過只依據查詢的程序級快取，與他人共用私人對話回應。SDK 代理程式物件沒有通用的 `agent.run()` 方法。

3. **為每次執行設定 Token 限制**
   ```python
   # Set max_completion_tokens when running the agent, not during creation
   run = project_client.agents.runs.create_and_process(
       thread_id=thread.id,
       agent_id=agent.id,
       max_completion_tokens=1000  # Budget across the run; may finish as incomplete
   )
   ```

4. **閒置時將符合條件的 Container Apps 縮減至零**
   ```bash
   # Custom-template input: must map to template.scale.minReplicas
   azd env set MIN_REPLICAS "0"
   ```
   使用 `azd provision` 或 `azd up`套用基礎結構變更。縮減至零需要合適的觸發條件，而且不會停止 Search、儲存空間或模型/工具費用。

---

## 🔧 代理程式疑難排解

### 常見問題及解決方法

<details>
<summary><strong>❌ 代理程式沒有回應工具呼叫</strong></summary>

```bash
# Inspect the application deployment (not the agent's registered tools)
azd show

# Verify OpenAI deployment
az cognitiveservices account deployment list \
  --name $AZURE_OPENAI_NAME \
  --resource-group $RG_NAME

# Check agent logs
azd monitor --logs
```

**常見原因:**
- 工具函式簽章不符
- 缺少所需權限
- 無法存取 API 端點
</details>

<details>
<summary><strong>❌ 代理程式回應延遲高</strong></summary>

```bash
# Check Application Insights for bottlenecks
azd monitor --live

# Consider using a faster model
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd up
```

**最佳化提示:**
- 使用串流回應
- 實作回應快取
- 縮小情境視窗
</details>

<details>
<summary><strong>❌ 代理程式提供錯誤或幻覺資訊</strong></summary>

```python
# Improve with better system prompts
instructions = """
You are a helpful assistant. IMPORTANT:
- Only answer based on provided context
- If you don't know, say "I don't know"
- Always cite your sources
- Never make up information
"""

# Use these instructions in the agent definition.
# For classic file search, first upload/index documents in a vector store,
# then use FileSearchTool(vector_store_ids=[...]) and pass both its
# .definitions and .resources when creating the agent.
```
指示和檢索有助降低風險，但兩者都無法保證答案屬實。請使用已知答案，評估有根據和超出範圍的問題。
</details>

<details>
<summary><strong>❌ 超出 Token 限制錯誤</strong></summary>

```python
# Implement context window management
def truncate_context(messages, max_tokens=8000, model="gpt-4.1"):
    """Approximate content-only budget for objects with .content strings."""
    import tiktoken
    encoding = tiktoken.encoding_for_model(model)
    total_tokens = 0
    truncated = []
    
    for msg in reversed(messages):
        msg_tokens = len(encoding.encode(msg.content))
        if total_tokens + msg_tokens > max_tokens:
            break
        truncated.insert(0, msg)
        total_tokens += msg_tokens
    
    return truncated
```
此輔助程式不計算角色、/工具結構描述、系統指示、圖像 Token 和通訊協定額外負載。請預留空間給這些內容和完成內容；不要拆開工具呼叫/及其結果配對，也不要丟棄必要的系統指示。請另外安裝 `tiktoken` 。它並非通用的情境視窗驗證工具。
</details>

---

## 🎓 實作練習

### 練習 1：部署基本代理程式 (20 分鐘)

**目標:** 使用 AZD 部署你的第一個 AI 代理程式

```bash
# Step 1: Initialize template
azd init --template get-started-with-ai-agents .

# Step 2: Login to Azure
azd auth login
# If you work across tenants, add --tenant-id <tenant-id>

# Step 3: Deploy
azd up

# Step 4: Test the agent
# Expected output after deployment:
#   Deployment Complete!
#   Endpoint: https://<app-name>.<region>.azurecontainerapps.io
# Open the URL shown in the output and try asking a question

# Step 5: View monitoring
azd monitor --overview

# Step 6: Review the listed resources and confirm cleanup
azd down
```

**成功準則：**
- [ ] 代理程式會回答問題
- [ ] 可透過 `azd monitor` 存取監察儀表板
- [ ] 資源已成功清理

### 練習 2：新增自訂工具（30 分鐘）

<strong>目標：</strong>使用自訂工具擴充代理程式

<strong>起點：</strong>使用 [工具設定](#tool-configuration-in-foundry-agents) 中的傳統 SDK 用戶端，而非使用採用不同 SDK 世代的任意範本。

1. 將此確定性測試資料加入 `agent_config.py`：
   ```python
   def get_weather(location: str) -> str:
       """Return demonstration weather, not live conditions.

       :param location: City name.
       :return: A clearly labelled fixture.
       """
       print(f"TOOL_CALLED: {location}")
       return f"Demo weather in {location}: Sunny, 72°F (fixture, not live)"
   ```
2. 將搜尋工具的註冊和建立區塊替換為：
   ```python
   weather_tool = FunctionTool(functions={get_weather})
   project_client.agents.enable_auto_function_calls(weather_tool)
   agent = project_client.agents.create_agent(
       model=os.environ["MODEL_DEPLOYMENT_NAME"],
       name="Weather Agent",
       instructions="Call get_weather for weather questions; explain that it returns demo data.",
       tools=weather_tool.definitions,
   )
   thread = project_client.agents.threads.create()
   try:
       project_client.agents.messages.create(
           thread_id=thread.id, role="user", content="Use get_weather for Seattle."
       )
       run = project_client.agents.runs.create_and_process(
           thread_id=thread.id, agent_id=agent.id
       )
       if run.status != "completed":
           raise RuntimeError(f"Run status: {run.status}; error: {run.last_error}")
       for message in project_client.agents.messages.list(thread_id=thread.id):
           for text in message.text_messages:
               print(text.text.value)
   finally:
       project_client.agents.threads.delete(thread.id)
       project_client.agents.delete_agent(agent.id)
       project_client.close()
   ```
3. 在本機執行（此操作會呼叫現有的 Azure 專案，並產生模型費用）：
   ```bash
   python agent_config.py
   # Expected: TOOL_CALLED: Seattle, then a completed answer labelled demo data.
   ```

**成功準則：**
- [ ] 代理程式能識別與天氣相關的查詢
- [ ] 工具會正確呼叫
- [ ] 回應包含天氣資訊

### 練習 3：建置 RAG 代理程式（45 分鐘）

<strong>目標：</strong>建立一個能根據文件回答問題的代理程式

```bash
# Step 1: Deploy RAG template
azd init --template azure-search-openai-demo .
azd up

# Step 2: Upload your documents
# For the sample's local ingestion path, place supported files in data/.
# Run from the sample root after following its Python environment setup:
./scripts/prepdocs.sh
# Windows PowerShell equivalent: .\\scripts\\prepdocs.ps1

# Step 3: Test with domain-specific questions
# Open the web app URL from the azd up output
# Ask questions about your uploaded documents
# Responses should include citation references like [doc.pdf]
```

**成功準則：**
- [ ] 代理程式能根據已上載的文件回答問題
- [ ] 回應包含引文
- [ ] 對於範圍以外的測試問題，會在不作出無根據聲稱的情況下處理（不保證能涵蓋每個未來問題）

如果 `USE_CLOUD_INGESTION=true`，請改用範例的雲端擷取／上載工作流程；本機包裝程式會刻意略過擷取。測試後，請在 RAG 環境中執行 `azd down`，並檢視要刪除的資源。

---

## 📚 後續步驟

現在你已了解 AI 代理程式，請探索以下進階主題：

| 主題 | 說明 | 連結 |
|-------|-------------|------|
| <strong>多代理程式系統</strong> | 建置由多個協作代理程式組成的系統 | [零售多代理程式範例](../../examples/retail-scenario.md) |
| <strong>協調模式</strong> | 了解編排和通訊模式 | [協調模式](../chapter-06-pre-deployment/coordination-patterns.md) |
| <strong>正式環境部署</strong> | 適用於企業的代理程式部署 | [正式環境 AI 實踐](../chapter-08-production/production-ai-practices.md) |
| <strong>代理程式評估</strong> | 測試和評估代理程式效能 | [AI 疑難排解](../chapter-07-troubleshooting/ai-troubleshooting.md) |
| **AI 工作坊實驗室** | 動手實作：讓你的 AI 解決方案做好 AZD 部署準備 | [AI 工作坊實驗室](ai-workshop-lab.md) |

---

## 📖 其他資源

### 官方文件
- [Microsoft Foundry 代理程式服務](https://learn.microsoft.com/azure/ai-services/agents/)
- [Microsoft Foundry 代理程式服務快速入門](https://learn.microsoft.com/azure/ai-services/agents/quickstart)
- [Semantic Kernel 代理程式架構](https://learn.microsoft.com/semantic-kernel/)

### 代理程式的 AZD 範本
- [開始使用 AI 代理程式](https://github.com/Azure-Samples/get-started-with-ai-agents)
- [使用 Prompty 建立創意寫作代理程式](https://github.com/Azure-Samples/contoso-creative-writer)
- [Azure Search OpenAI 示範](https://github.com/Azure-Samples/azure-search-openai-demo)

### 社群資源
- [Awesome AZD - 代理程式範本](https://azure.github.io/awesome-azd/?tags=ai-agents)
- [Azure AI Discord](https://discord.gg/microsoft-azure)
- [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG)

### 編輯器的代理程式技能
- [**Microsoft Azure 代理程式技能**](https://skills.sh/microsoft/github-copilot-for-azure) - 在 GitHub Copilot、Cursor 或任何受支援的代理程式中，安裝可重複使用的 Azure 開發 AI 代理程式技能。內容包括 [Azure AI](https://skills.sh/microsoft/github-copilot-for-azure/azure-ai)、[Microsoft Foundry](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry)、[部署](https://skills.sh/microsoft/github-copilot-for-azure/azure-deploy)和[診斷](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics)技能：
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

<strong>導覽</strong>
- <strong>上一課</strong>：[Microsoft Foundry 整合](microsoft-foundry-integration.md)
- <strong>下一課</strong>：[AI 模型部署](ai-model-deployment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->