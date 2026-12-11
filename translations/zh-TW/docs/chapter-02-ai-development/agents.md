# 使用 Azure Developer CLI 建置 AI 代理程式

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 2 章 - AI 優先開發
- **⬅上一章**: [Microsoft Foundry 整合](microsoft-foundry-integration.md)
- **➡下一章**: [AI 模型部署](ai-model-deployment.md)
- **🚀 進階**: [多代理程式解決方案](../../examples/retail-scenario.md)

---

## 簡介

AI 代理程式是自主程式，能感知周遭環境、做出決策並採取行動，以達成特定目標。不同於只會回應提示的簡單聊天機器人，代理程式可以：

- <strong>使用工具</strong> - 呼叫 API、搜尋資料庫、執行程式碼
- <strong>規劃與推理</strong> - 將複雜工作拆解成多個步驟
- <strong>從情境中學習</strong> - 保留記憶並調整行為
- <strong>協同合作</strong> - 與其他代理程式合作 (多代理程式系統)

本指南將說明如何使用 Azure Developer CLI 將 AI 代理程式部署至 Azure (azd).

使用對話情境並不等於模型訓練：必須由應用程式設定持續性記憶、存取控制與資料保留/方式。

> **Foundry GA 更新 (2026-11-09):** 安裝正式推出的 `microsoft.foundry` 1.0 套件，並搭配 `azd >= 1.37.0`。評估功能需另外安裝；套件公告並未將選用的預覽功能及下方的傳統 SDK 片段列為 GA。此處指引依據 [GA 公告](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/) 與文件，而非即時 Azure 部署。

## 學習目標

完成本指南後，您將能：
- 了解 AI 代理程式是什麼，以及它們與聊天機器人的差異
- 使用 AZD 部署預先建置的 AI 代理程式範本
- 為自訂代理程式設定 Foundry Agents
- 實作基本代理程式模式 (工具使用、RAG、多代理程式)
- 監控並偵錯已部署的代理程式

## 學習成果

完成本指南後，您將能夠：
- 使用單一命令將 AI 代理程式應用程式部署至 Azure
- 設定代理程式工具與功能
- 實作檢索增強生成 (RAG) 與代理程式的結合
- 為複雜工作流程設計多代理程式架構
- 疑難排解常見的代理程式部署問題

---

## 🤖 代理程式與聊天機器人有何不同？

| 功能 | 聊天機器人 | AI 代理程式 |
|---------|---------|----------|
| <strong>行為</strong> | 回應提示 | 自主採取行動 |
| <strong>工具</strong> | 可能使用檢索或工具 | 通常會在以目標為導向的循環中使用工具 |
| <strong>記憶</strong> | 取決於應用程式 | 只有明確實作時才具備持續性記憶 |
| <strong>規劃</strong> | 單次回應 | 多步驟推理 |
| <strong>協同合作</strong> | 單一個體 | 能與其他代理程式合作 |

### 簡單比喻

- <strong>聊天機器人</strong> = 在資訊服務台回答問題的熱心人員
- **AI 代理程式** = 能替您打電話、預約並完成工作的個人助理

---

## 🚀 快速入門：部署您的第一個代理程式

在 <strong>新的空白工作目錄</strong>. 結尾的 `.` 會在該處初始化；若未明確指定目的地，目前的 AZD 可能會建立以範本命名的子目錄，且不會變更您的 Shell 目錄。請將不同範本的/環境放在不同目錄中。

時間與/成本範圍僅供參考，並非經查證的報價。部署前請確認每個範例目前的必要條件、定價、模型配額及選用服務。

### 選項 1：Foundry Agents 範本 (建議)

```bash
# Initialize the AI agents template
azd init --template get-started-with-ai-agents .

# Deploy to Azure
azd up
```

**部署內容:** 範例目前的基礎結構與所選選項會決定模型、工具、託管與監控資源。佈建前請檢閱範例的 README 和 `infra/` ；請勿假設每個代理程式範本都包含 Search 或 Web 介面。

**時間:** ~15-20 分鐘
**成本:** ~$100-150/月 (開發)

### 選項 2：使用 Prompty 的創意寫作代理程式

```bash
# Initialize the Prompty-based agent template
azd init --template https://github.com/Azure-Samples/contoso-creative-writer .

# Deploy to Azure
azd up
```

**部署內容:** FastAPI/Prompty 多代理程式寫作範例，使用 Azure OpenAI、Bing Grounding 與 Azure AI Search。先前的 `agent-openai-python-prompty` 存放庫會重新導向至此；它並不是精簡版的 Azure Functions 氣象代理程式範本。請依照目前的 README 確認託管、模型配額與 Bing Grounding 的必要條件。

**時間:** ~10-15 分鐘
**成本:** ~$50-100/月 (開發)

### 選項 3：RAG 聊天代理程式

```bash
# Initialize RAG chat template
azd init --template azure-search-openai-demo .

# Deploy to Azure
azd up
```

**部署內容:**
- ✅ Microsoft Foundry Models
- ✅ Azure AI Search 與範例資料
- ✅ 文件處理管線
- ✅ 含引用的聊天介面

**時間:** ~15-25 分鐘
**成本:** ~$80-150/月 (開發)

### 選項 4：使用 GA Foundry 套件的託管代理程式

請使用 [完整的託管代理程式逐步教學](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 來操作基本的 Python Agent Framework Responses API 範例。此程式碼部署路徑需要 Python 3.13+、最新版 uv、Foundry 權限及區域模型配額。使用 Azure CLI 認證時，請另外驗證本機 SDK 呼叫。

```bash
azd auth login
azd ext install microsoft.foundry
```

在空白目錄中初始化範例：

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

選擇新的或現有的專案、檢閱 `azure.yaml`，然後執行 `azd provision`。使用 `azd ai agent run` 開啟 Agent Inspector，並在該目錄的另一個終端機中執行 `azd ai agent invoke --local "Explain how this agent is hosted."`。在本機確認無誤後，使用 `azd deploy` 和 `azd ai agent invoke "Explain how this agent is hosted."` 比較部署後的回應。Foundry 會在遠端建置上傳的原始程式碼；不需要在本機建置容器。

**適用時機 `azd ai agent init` 與 `azd init --template`:**

| 方法 | 最適合 | 運作方式 |
|----------|----------|------|
| `azd init --template` | 從可運作的範例應用程式開始 | 複製包含程式碼與基礎結構的完整範本存放庫 |
| `azd ai agent init --template` | 採用目前的 Foundry 代理程式專案 | 使用 `azure.yaml` 專案文件及其定義 |

> **提示:** 選項 1-3 是從完整的應用程式範本開始；選項 4 則介紹 GA 託管代理程式工作流程。這兩種初始化命令都不會自動遷移舊版代理程式資訊清單。若要在現有專案中加入直接代理程式定義，請參閱 [初始化與遷移指南](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init).

另外安裝 `azure.ai.evaluations` 以產生並檢閱測試資料/評分規準、設定評估，並使用 `azd ai eval`執行。最佳化可重複使用相容的評估；明確部署候選項目前請先檢閱。請參閱 [評估工作流程](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) 與 [最佳化遷移指南](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration) 再重複使用較舊的範例。清理時，重複使用的 Foundry 專案資源會在 `azd down`之後保留；新建立專案的資源群組則會刪除。請參閱 [逐步教學中的清理指南](microsoft-foundry-integration.md#7-clean-up-deliberately).

---

## 🏗️ 代理程式架構模式

### 模式 1：搭配工具的單一代理程式

最簡單的代理程式模式——一個可使用多種工具的代理程式。

```mermaid
graph TD
    UI[User Interface] --> Agent[AI Agent<br/>gpt-4.1]
    Agent --> Search[Search Tool]
    Agent --> Database[Database Tool]
    Agent --> API[API Tool]
```

**最適合:**
- 客戶支援機器人
- 研究助理
- 資料分析代理程式

**相關應用程式範例:** `azure-search-openai-demo` 示範的是 RAG，而非通用的任意工具代理程式循環。

### 模式 2：RAG 代理程式 (檢索增強生成)

在產生回應前先擷取相關文件的代理程式。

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
- 法規遵循與法律研究

**AZD 範本:** `azure-search-openai-demo`

### 模式 3：多代理程式系統

多個專業代理程式共同處理複雜工作。

```mermaid
graph TD
    Orchestrator[Orchestrator Agent] --> Research[Research Agent<br/>gpt-4.1]
    Orchestrator --> Writer[Writer Agent<br/>gpt-4.1-mini]
    Orchestrator --> Reviewer[Reviewer Agent<br/>gpt-4.1]
```

**最適合:**
- 複雜內容生成
- 多步驟工作流程
- 需要不同專業知識的工作

**深入了解:** [多代理程式協調模式](../chapter-06-pre-deployment/coordination-patterns.md)

---

## ⚙️ 設定代理程式工具

代理程式搭配工具後就能發揮強大功能。以下說明如何設定常見工具：

### 在 Foundry Agents 中設定工具

此 **傳統 Agent Service SDK 片段** 適用於 `azure-ai-projects==1.0.0` 與 `azure-ai-agents==1.1.0` 搭配 `azure-identity`。它並非較新版本的代理程式/Responses API；目前有些 Foundry 範本使用該 API，也不同於 `azure.ai.agents` AZD 擴充功能 (另一個套件)。請勿混用這些 API 世代。將 `PROJECT_ENDPOINT` 設定為傳統 Foundry 專案端點，並將 `MODEL_DEPLOYMENT_NAME` 設定為現有且受支援的模型部署；在本機使用 `az login` 進行驗證，並授予必要的專案權限。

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

註冊函式結構描述不會在服務上執行 Python。在此 SDK 中， `enable_auto_function_calls` 加上 `agents.runs.create_and_process(...)` 會在用戶端程序中執行已註冊的回呼。請參閱 [已發行的 SDK 範例](https://github.com/Azure/azure-sdk-for-python/blob/azure-ai-agents_1.1.0/sdk/ai/azure-ai-agents/samples/agents_tools/sample_agents_auto_function_call.py)。完成後請關閉用戶端，並刪除示範用代理程式與/執行緒。

### 環境設定

以下名稱是 <strong>供自訂範本使用的示意輸入值</strong>, 並非 AZD 內建開關。請先透過 `infra/main.parameters.json`、基礎結構與應用程式程式碼串接各項值。 `azd env set` 本身不會變更代理程式的工具或指示。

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

## 📊 監控代理程式

### Application Insights 整合

如果您選擇的範本會佈建 Application Insights 並設定檢測：

```bash
# Open monitoring dashboard
azd monitor --overview

# Open the Application Insights logs view (not a streaming log tail)
azd monitor --logs

# View live metrics
azd monitor --live
```

### 應追蹤的關鍵指標

| 指標 | 描述 | 目標 |
|--------|-------------|--------|
| 回應延遲 | 產生回應所需時間 | < 5 秒 |
| 權杖使用量 | 每個要求的權杖數 | 監控成本 |
| 工具呼叫成功率 | 成功執行工具的百分比 | > 95% |
| 錯誤率 | 失敗的代理程式要求 | < 1% |
| 使用者滿意度 | 意見回饋分數 | > 4.0/5.0 |

### 代理程式的自訂記錄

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

> **注意:** 安裝必要套件： `pip install azure-monitor-opentelemetry`。它會帶入 OpenTelemetry 相依性；匯入命名空間並不代表必須安裝名為 `opentelemetry`.

---

## 的套件。

### 💰 成本考量

依模式估算的每月成本/的運算 SKU、工具工作階段、儲存體與流量都可能使成本超出範圍。部署前請查看範例的成本指引與 Azure 定價。 `azd up`.

| 模式 | 開發環境 | 正式環境 |
|---------|-----------------|------------|
| 單一代理程式 | $50-100 | $200-500 |
| RAG 代理程式 | $80-150 | $300-800 |
| 多代理程式 (2-3 個代理程式) | $150-300 | $500-1,500 |
| 企業級多代理程式 | $300-500 | $1,500-5,000+ |

### 成本最佳化提示

1. **簡單工作使用 gpt-4.1-mini** (僅限範本會使用此輸入值時)
   ```bash
   azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
   ```

2. **針對安全且重複的查詢實作範圍明確的快取.** 將租用戶與/使用者授權、模型部署、指示及檢索版本納入快取索引鍵；並設定到期時間。請勿透過只以查詢為索引的程序層級快取，共用私人對話回應。SDK 的代理程式物件沒有通用的 `agent.run()` 方法。

3. <strong>為每次執行設定權杖數上限</strong>
   ```python
   # Set max_completion_tokens when running the agent, not during creation
   run = project_client.agents.runs.create_and_process(
       thread_id=thread.id,
       agent_id=agent.id,
       max_completion_tokens=1000  # Budget across the run; may finish as incomplete
   )
   ```

4. **不使用時，將符合資格的 Container Apps 縮減至零**
   ```bash
   # Custom-template input: must map to template.scale.minReplicas
   azd env set MIN_REPLICAS "0"
   ```
   使用 `azd provision` 或 `azd up`套用基礎結構變更。縮減至零需要適合的觸發條件，而且不會停止 Search、儲存體或模型/工具費用。

---

## 🔧 代理程式疑難排解

### 常見問題與解決方案

<details>
<summary><strong>❌ 代理程式未回應工具呼叫</strong></summary>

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
- 工具函式簽章不相符
- 缺少必要權限
- 無法存取 API 端點
</details>

<details>
<summary><strong>❌ 代理程式回應延遲過高</strong></summary>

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
<summary><strong>❌ 代理程式回傳錯誤或幻覺資訊</strong></summary>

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
指示與檢索可降低風險，但都無法保證答案正確。請使用已知答案評估有根據及超出範圍的問題。
</details>

<details>
<summary><strong>❌ 超出權杖限制錯誤</strong></summary>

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
此輔助程式不會計入角色、/工具結構描述、系統指示、影像權杖及通訊協定額外負荷。請為這些內容與完成內容預留空間；不要拆開工具呼叫/結果配對，也不要捨棄必要的系統指示。請另外安裝 `tiktoken` 。它不是通用的情境視窗驗證工具。
</details>

---

## 🎓 實作練習

### 練習 1：部署基本代理程式 (20 分鐘)

**目標:** 使用 AZD 部署您的第一個 AI 代理程式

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

**成功標準:**
- [ ] 代理程式能回答問題
- [ ] 可透過以下項目存取監控儀表板： `azd monitor`
- [ ] 成功清除資源

### 練習 2：新增自訂工具 (30 分鐘)

**目標:** 使用自訂工具擴充代理程式

**起始範例:** 使用以下項目的傳統 SDK 用戶端 [工具設定](#tool-configuration-in-foundry-agents)，而非使用不同 SDK 世代的任意範本。

1. 將這個確定性測試資料新增至 `agent_config.py`:
   ```python
   def get_weather(location: str) -> str:
       """Return demonstration weather, not live conditions.

       :param location: City name.
       :return: A clearly labelled fixture.
       """
       print(f"TOOL_CALLED: {location}")
       return f"Demo weather in {location}: Sunny, 72°F (fixture, not live)"
   ```
2. 將搜尋工具的註冊與建立區塊替換為：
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
3. 在本機執行 (這會呼叫現有的 Azure 專案，並產生模型費用):
   ```bash
   python agent_config.py
   # Expected: TOOL_CALLED: Seattle, then a completed answer labelled demo data.
   ```

**成功標準：:**
- [ ] 代理程式能辨識與天氣相關的查詢
- [ ] 工具呼叫正確
- [ ] 回應包含天氣資訊

### 練習 3：建置 RAG 代理程式 (45 分鐘)

**目標:** 建立一個能根據文件回答問題的代理程式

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

**成功標準：:**
- [ ] 代理程式根據上傳的文件回答
- [ ] 回應包含引用資料
- [ ] 處理範圍外的測試問題時，不會提出缺乏根據的說法 (這並不保證能回答未來的所有問題)

如果 `USE_CLOUD_INGESTION=true`，請改用範例的雲端擷取/上傳工作流程；本機包裝函式會刻意略過擷取。測試完成後，請在 RAG 環境中執行 `azd down` 並檢視即將刪除的資源。

---

## 📚 接下來的步驟

現在您已了解 AI 代理程式，接著探索以下進階主題：

| 主題 | 說明 | 連結 |
|-------|-------------|------|
| <strong>多代理程式系統</strong> | 建置由多個代理程式協同合作的系統 | [零售多代理程式範例](../../examples/retail-scenario.md) |
| <strong>協調模式</strong> | 了解協調與通訊模式 | [協調模式](../chapter-06-pre-deployment/coordination-patterns.md) |
| <strong>正式環境部署</strong> | 適用於企業的代理程式部署 | [正式環境 AI 實務](../chapter-08-production/production-ai-practices.md) |
| <strong>代理程式評估</strong> | 測試並評估代理程式效能 | [AI 疑難排解](../chapter-07-troubleshooting/ai-troubleshooting.md) |
| **AI 工作坊實驗室** | 實作：讓您的 AI 解決方案符合 AZD 部署需求 | [AI 工作坊實驗室](ai-workshop-lab.md) |

---

## 📖 其他資源

### 官方文件
- [Microsoft Foundry Agent Service](https://learn.microsoft.com/azure/ai-services/agents/)
- [Microsoft Foundry Agent Service 快速入門](https://learn.microsoft.com/azure/ai-services/agents/quickstart)
- [Semantic Kernel Agent Framework](https://learn.microsoft.com/semantic-kernel/)

### 代理程式的 AZD 範本
- [開始使用 AI 代理程式](https://github.com/Azure-Samples/get-started-with-ai-agents)
- [使用 Prompty 建立創意寫作代理程式](https://github.com/Azure-Samples/contoso-creative-writer)
- [Azure Search OpenAI 示範](https://github.com/Azure-Samples/azure-search-openai-demo)

### 社群資源
- [Awesome AZD - 代理程式範本](https://azure.github.io/awesome-azd/?tags=ai-agents)
- [Azure AI Discord](https://discord.gg/microsoft-azure)
- [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG)

### 適用於編輯器的代理程式技能
- [**Microsoft Azure 代理程式技能**](https://skills.sh/microsoft/github-copilot-for-azure) - 在 GitHub Copilot、Cursor 或任何支援的代理程式中，安裝可重複使用的 Azure 開發 AI 代理程式技能。包含適用於 [Azure AI](https://skills.sh/microsoft/github-copilot-for-azure/azure-ai), [Microsoft Foundry](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry), [部署](https://skills.sh/microsoft/github-copilot-for-azure/azure-deploy)，以及 [診斷](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics):
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

<strong>導覽</strong>
- <strong>上一課</strong>: [Microsoft Foundry 整合](microsoft-foundry-integration.md)
- <strong>下一課</strong>: [AI 模型部署](ai-model-deployment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->