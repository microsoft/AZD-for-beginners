# เอเจนต์ AI ด้วย Azure Developer CLI

**การนำทางบท:**
- **📚 หน้าหลักของหลักสูตร**: [AZD สำหรับผู้เริ่มต้น](../../README.md)
- **📖 บทปัจจุบัน**: บทที่ 2 - การพัฒนาโดยให้ AI เป็นหลัก
- **⬅ก่อนหน้า**: [การผสานรวม Microsoft Foundry](microsoft-foundry-integration.md)
- **➡ถัดไป**: [การปรับใช้โมเดล AI](ai-model-deployment.md)
- **🚀 ขั้นสูง**: [โซลูชันหลายเอเจนต์](../../examples/retail-scenario.md)

---

## บทนำ

เอเจนต์ AI คือโปรแกรมอัตโนมัติที่สามารถรับรู้สภาพแวดล้อม ตัดสินใจ และลงมือทำเพื่อบรรลุเป้าหมายที่กำหนดได้ ต่างจากแชตบอตทั่วไปที่ตอบสนองต่อพรอมป์ต์ เอเจนต์สามารถทำสิ่งต่อไปนี้ได้:

- **ใช้เครื่องมือ** - เรียก API ค้นหาฐานข้อมูล และเรียกใช้โค้ด
- **วางแผนและใช้เหตุผล** - แบ่งงานที่ซับซ้อนออกเป็นขั้นตอน
- **เรียนรู้จากบริบท** - เก็บรักษาความจำและปรับเปลี่ยนพฤติกรรม
- **ทำงานร่วมกัน** - ทำงานร่วมกับเอเจนต์อื่น (ระบบหลายเอเจนต์)

คู่มือนี้จะแสดงวิธีปรับใช้เอเจนต์ AI ไปยัง Azure โดยใช้ Azure Developer CLI (azd).

การใช้บริบทการสนทนาไม่ใช่การฝึกโมเดล: หน่วยความจำถาวร การควบคุมการเข้าถึง และการเก็บรักษาข้อมูลต้องได้รับการนำไปใช้/และกำหนดค่าโดยแอปพลิเคชัน

> **อัปเดต Foundry GA (2026-11-09):** ติดตั้งชุด `microsoft.foundry` 1.0 ที่พร้อมใช้งานทั่วไปด้วย `azd >= 1.37.0`. ต้องติดตั้งการประเมินแยกต่างหาก การประกาศชุดนี้ว่าเป็น GA ไม่ได้ทำให้ฟีเจอร์พรีวิวที่เป็นตัวเลือกและส่วน SDK แบบคลาสสิกด้านล่างกลายเป็น GA แนวทางนี้อ้างอิงจาก [ประกาศ GA](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/) และเอกสารประกอบ ไม่ใช่การปรับใช้ Azure จริง

## เป้าหมายการเรียนรู้

เมื่อทำคู่มือนี้เสร็จ คุณจะสามารถ:
- เข้าใจว่าเอเจนต์ AI คืออะไรและแตกต่างจากแชตบอตอย่างไร
- ปรับใช้เทมเพลตเอเจนต์ AI ที่สร้างไว้ล่วงหน้าโดยใช้ AZD
- กำหนดค่า Foundry Agents เพื่อสร้างเอเจนต์แบบกำหนดเอง
- ติดตั้งใช้งานรูปแบบเอเจนต์พื้นฐาน (การใช้เครื่องมือ, RAG, เอเจนต์หลายตัว)
- ตรวจสอบและแก้ไขข้อบกพร่องของเอเจนต์ที่ปรับใช้แล้ว

## ผลลัพธ์การเรียนรู้

เมื่อเรียนจบ คุณจะสามารถ:
- ปรับใช้แอปพลิเคชันเอเจนต์ AI ไปยัง Azure ด้วยคำสั่งเดียว
- กำหนดค่าเครื่องมือและความสามารถของเอเจนต์
- ติดตั้งใช้งานการสร้างแบบเสริมด้วยการดึงข้อมูล (RAG) ร่วมกับเอเจนต์
- ออกแบบสถาปัตยกรรมหลายเอเจนต์สำหรับเวิร์กโฟลว์ที่ซับซ้อน
- แก้ไขปัญหาทั่วไปในการปรับใช้เอเจนต์

---

## 🤖 อะไรทำให้เอเจนต์แตกต่างจากแชตบอต

| คุณสมบัติ | แชตบอต | เอเจนต์ AI |
|---------|---------|----------|
| **พฤติกรรม** | ตอบสนองต่อพรอมป์ต์ | ดำเนินการโดยอัตโนมัติ |
| **เครื่องมือ** | อาจใช้การดึงข้อมูลหรือเครื่องมือ | โดยทั่วไปจะใช้เครื่องมือในวงจรที่มุ่งสู่เป้าหมาย |
| **หน่วยความจำ** | ขึ้นอยู่กับแอปพลิเคชัน | มีหน่วยความจำถาวรก็ต่อเมื่อมีการติดตั้งใช้งานไว้อย่างชัดเจน |
| **การวางแผน** | การตอบกลับครั้งเดียว | การใช้เหตุผลหลายขั้นตอน |
| **การทำงานร่วมกัน** | หน่วยงานเดียว | ทำงานร่วมกับเอเจนต์อื่นได้ |

### เปรียบเทียบให้เห็นภาพง่ายๆ

- **แชตบอต** = ผู้ช่วยที่ตอบคำถามอยู่ที่เคาน์เตอร์ประชาสัมพันธ์
- **เอเจนต์ AI** = ผู้ช่วยส่วนตัวที่โทรศัพท์ จองนัดหมาย และทำงานต่างๆ ให้คุณได้

---

## 🚀 เริ่มต้นอย่างรวดเร็ว: ปรับใช้เอเจนต์ตัวแรกของคุณ

เลือกตัวเลือกหนึ่งใน **ไดเรกทอรีทำงานใหม่ที่ว่างเปล่า**. ส่วนต่อท้าย `.` จะเริ่มต้นการทำงานในตำแหน่งนั้น หากไม่ระบุปลายทางอย่างชัดเจน AZD เวอร์ชันปัจจุบันอาจสร้างไดเรกทอรีย่อยที่ตั้งชื่อตามเทมเพลต และจะไม่เปลี่ยนไดเรกทอรีของเชลล์ แยกเทมเพลต/และสภาพแวดล้อมไว้ในไดเรกทอรีแยกกัน

ช่วงเวลา/และค่าใช้จ่ายด้านล่างเป็นเพียงตัวอย่างประกอบ ไม่ใช่ราคาที่ผ่านการตรวจสอบ ก่อนปรับใช้ให้ตรวจสอบข้อกำหนดเบื้องต้น ราคา โควตาโมเดล และบริการเสริมในตัวอย่างแต่ละรายการที่เป็นปัจจุบัน

### ตัวเลือกที่ 1: เทมเพลต Foundry Agents (แนะนำ)

```bash
# Initialize the AI agents template
azd init --template get-started-with-ai-agents .

# Deploy to Azure
azd up
```

**สิ่งที่จะปรับใช้:** โครงสร้างพื้นฐานและตัวเลือกที่เลือกในตัวอย่างปัจจุบันจะเป็นตัวกำหนดโมเดล เครื่องมือ ทรัพยากรโฮสติ้ง และการตรวจสอบ ก่อนจัดเตรียมทรัพยากร โปรดอ่าน README และ `infra/` อย่าสันนิษฐานว่าเทมเพลตเอเจนต์ทุกตัวมี Search หรือเว็บอินเทอร์เฟซ

**เวลา:** ~15-20 นาที
**ค่าใช้จ่าย:** ~$100-150/เดือน (การพัฒนา)

### ตัวเลือกที่ 2: เอเจนต์เขียนเชิงสร้างสรรค์ด้วย Prompty

```bash
# Initialize the Prompty-based agent template
azd init --template https://github.com/Azure-Samples/contoso-creative-writer .

# Deploy to Azure
azd up
```

**สิ่งที่จะปรับใช้:** ตัวอย่างการเขียนหลายเอเจนต์ด้วย FastAPI/และ Prompty ซึ่งใช้ Azure OpenAI, Bing Grounding และ Azure AI Search ที่อยู่เดิม `agent-openai-python-prompty` จะเปลี่ยนเส้นทางมาที่นี่ นี่ไม่ใช่เทมเพลตเอเจนต์พยากรณ์อากาศแบบ Azure Functions ขั้นต่ำ โปรดทำตาม README ปัจจุบันเพื่อดูข้อกำหนดเบื้องต้นของโฮสติ้ง โควตาโมเดล และ Bing Grounding

**เวลา:** ~10-15 นาที
**ค่าใช้จ่าย:** ~$50-100/เดือน (การพัฒนา)

### ตัวเลือกที่ 3: เอเจนต์แชต RAG

```bash
# Initialize RAG chat template
azd init --template azure-search-openai-demo .

# Deploy to Azure
azd up
```

**สิ่งที่จะปรับใช้:**
- ✅ Microsoft Foundry Models
- ✅ Azure AI Search พร้อมข้อมูลตัวอย่าง
- ✅ ไปป์ไลน์ประมวลผลเอกสาร
- ✅ อินเทอร์เฟซแชตพร้อมการอ้างอิง

**เวลา:** ~15-25 นาที
**ค่าใช้จ่าย:** ~$80-150/เดือน (การพัฒนา)

### ตัวเลือกที่ 4: เอเจนต์โฮสต์ด้วยชุด Foundry GA

ใช้ [คำแนะนำแบบครบถ้วนสำหรับเอเจนต์ที่โฮสต์](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) สำหรับตัวอย่างพื้นฐานของ Python Agent Framework Responses API วิธีปรับใช้โค้ดนี้ต้องใช้ Python 3.13 ขึ้นไป, uv เวอร์ชันปัจจุบัน, สิทธิ์ Foundry และโควตาโมเดลในภูมิภาค เมื่อตรวจสอบสิทธิ์การเรียก SDK ในเครื่องโดยใช้ข้อมูลรับรอง Azure CLI ให้ดำเนินการแยกต่างหาก

```bash
azd auth login
azd ext install microsoft.foundry
```

ในไดเรกทอรีว่าง ให้เริ่มต้นตัวอย่าง:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

เลือกโปรเจ็กต์ใหม่หรือที่มีอยู่แล้ว ตรวจสอบ `azure.yaml`แล้วเรียกใช้ `azd provision`ใช้ `azd ai agent run` เพื่อเปิด Agent Inspector และเรียกใช้จากเทอร์มินัลอีกหน้าต่างหนึ่งในไดเรกทอรีนั้น `azd ai agent invoke --local "Explain how this agent is hosted."`หลังตรวจสอบในเครื่องแล้ว ให้ใช้ `azd deploy` และ `azd ai agent invoke "Explain how this agent is hosted."` เพื่อเปรียบเทียบการตอบกลับที่ปรับใช้แล้ว Foundry จะสร้างจากซอร์สโค้ดที่อัปโหลดบนระบบระยะไกล ไม่จำเป็นต้องสร้างคอนเทนเนอร์ในเครื่อง

**ควรใช้เมื่อใด `azd ai agent init` เทียบกับ `azd init --template`:**

| แนวทาง | เหมาะสำหรับ | วิธีการทำงาน |
|----------|----------|------|
| `azd init --template` | เริ่มจากแอปตัวอย่างที่ใช้งานได้ | โคลนที่เก็บเทมเพลตฉบับเต็มซึ่งมีโค้ดและโครงสร้างพื้นฐาน |
| `azd ai agent init --template` | นำโปรเจ็กต์เอเจนต์ Foundry ปัจจุบันมาใช้ | ใช้เอกสารโปรเจ็กต์ `azure.yaml` และคำจำกัดความในเอกสารนั้น |

> **เคล็ดลับ:** ตัวเลือก 1-3 เริ่มจากเทมเพลตแอปพลิเคชันฉบับเต็ม ส่วนตัวเลือก 4 สอนเวิร์กโฟลว์เอเจนต์ที่โฮสต์แบบ GA คำสั่งเริ่มต้นทั้งสองแบบจะไม่ย้ายไฟล์ manifest ของเอเจนต์รุ่นเก่าให้อัตโนมัติ หากต้องการเพิ่มคำจำกัดความเอเจนต์โดยตรงลงในโปรเจ็กต์ที่มีอยู่ โปรดดู [คำแนะนำเกี่ยวกับการเริ่มต้นและการย้ายข้อมูล](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init).

ติดตั้ง `azure.ai.evaluations` แยกต่างหากเพื่อสร้างและตรวจสอบข้อมูลทดสอบ/เกณฑ์การประเมิน กำหนดค่าการประเมิน และเรียกใช้โดยใช้ `azd ai eval`. การปรับให้เหมาะสมสามารถนำการประเมินที่เข้ากันได้กลับมาใช้ได้ โปรดตรวจสอบตัวเลือกก่อนสั่งปรับใช้โดยชัดแจ้ง ทำตาม [เวิร์กโฟลว์การประเมิน](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) และ [การย้ายข้อมูลการปรับให้เหมาะสม](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration) ก่อนนำตัวอย่างเก่ากลับมาใช้ หากล้างข้อมูล ทรัพยากรของโปรเจ็กต์ Foundry ที่นำกลับมาใช้จะยังคงอยู่หลังจาก `azd down`; กลุ่มทรัพยากรของโปรเจ็กต์ที่สร้างใหม่จะถูกลบ ดู [คำแนะนำการล้างข้อมูลในคำแนะนำแบบละเอียด](microsoft-foundry-integration.md#7-clean-up-deliberately).

---

## 🏗️ รูปแบบสถาปัตยกรรมเอเจนต์

### รูปแบบที่ 1: เอเจนต์เดี่ยวพร้อมเครื่องมือ

รูปแบบเอเจนต์ที่เรียบง่ายที่สุด คือเอเจนต์ตัวเดียวที่ใช้เครื่องมือได้หลายอย่าง

```mermaid
graph TD
    UI[User Interface] --> Agent[AI Agent<br/>gpt-4.1]
    Agent --> Search[Search Tool]
    Agent --> Database[Database Tool]
    Agent --> API[API Tool]
```

**เหมาะสำหรับ:**
- บอตสนับสนุนลูกค้า
- ผู้ช่วยงานวิจัย
- เอเจนต์วิเคราะห์ข้อมูล

**ตัวอย่างแอปพลิเคชันที่เกี่ยวข้อง:** `azure-search-openai-demo` สาธิต RAG ไม่ใช่วงจรเอเจนต์ทั่วไปที่ใช้เครื่องมือได้ตามต้องการ

### รูปแบบที่ 2: เอเจนต์ RAG (การสร้างแบบเสริมด้วยการดึงข้อมูล)

เอเจนต์ที่ดึงเอกสารที่เกี่ยวข้องมาก่อนสร้างคำตอบ

```mermaid
graph TD
    Query[User Query] --> RAG[RAG Agent]
    RAG --> Vector[Vector Search]
    RAG --> LLM[LLM<br/>gpt-4.1]
    Vector -- Documents --> LLM
    LLM --> Response[Response with Citations]
```

**เหมาะสำหรับ:**
- ฐานความรู้ขององค์กร
- ระบบถามตอบเกี่ยวกับเอกสาร
- การวิจัยด้านการปฏิบัติตามข้อกำหนดและกฎหมาย

**เทมเพลต AZD:** `azure-search-openai-demo`

### รูปแบบที่ 3: ระบบหลายเอเจนต์

เอเจนต์เฉพาะทางหลายตัวทำงานร่วมกันเพื่อจัดการงานที่ซับซ้อน

```mermaid
graph TD
    Orchestrator[Orchestrator Agent] --> Research[Research Agent<br/>gpt-4.1]
    Orchestrator --> Writer[Writer Agent<br/>gpt-4.1-mini]
    Orchestrator --> Reviewer[Reviewer Agent<br/>gpt-4.1]
```

**เหมาะสำหรับ:**
- การสร้างเนื้อหาที่ซับซ้อน
- เวิร์กโฟลว์หลายขั้นตอน
- งานที่ต้องใช้ความเชี่ยวชาญหลากหลายด้าน

**เรียนรู้เพิ่มเติม:** [รูปแบบการประสานงานหลายเอเจนต์](../chapter-06-pre-deployment/coordination-patterns.md)

---

## ⚙️ การกำหนดค่าเครื่องมือของเอเจนต์

เอเจนต์มีความสามารถมากขึ้นเมื่อใช้เครื่องมือได้ ต่อไปนี้คือวิธีกำหนดค่าเครื่องมือทั่วไป:

### การกำหนดค่าเครื่องมือใน Foundry Agents

ส่วน **ของ SDK Agent Service รุ่นคลาสสิกนี้** มุ่งเป้าไปที่ `azure-ai-projects==1.0.0` และ `azure-ai-agents==1.1.0` โดยใช้ `azure-identity`. ไม่ใช่ Responses API ของเอเจนต์แบบระบุเวอร์ชันรุ่นใหม่กว่าที่เทมเพลต Foundry ปัจจุบันบางส่วนใช้ และไม่ใช่/ส่วนขยาย AZD `azure.ai.agents` ซึ่งเป็นคนละแพ็กเกจ (. อย่านำ API ต่างรุ่นมาปะปนกัน กำหนด)ให้เป็นปลายทางของโปรเจ็กต์ Foundry แบบคลาสสิก และกำหนด `PROJECT_ENDPOINT` ให้เป็นการปรับใช้โมเดลที่รองรับซึ่งมีอยู่แล้ว ตรวจสอบสิทธิ์ด้วย `MODEL_DEPLOYMENT_NAME` ในเครื่อง และมอบสิทธิ์ที่จำเป็นให้กับโปรเจ็กต์ `az login` การลงทะเบียนสคีมาฟังก์ชันไม่ได้ทำให้บริการเรียกใช้ Python ใน SDK นี้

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

พร้อมกับ `enable_auto_function_calls` จะเรียกใช้ callback ที่ลงทะเบียนไว้ในกระบวนการไคลเอ็นต์ของคุณ ดู `agents.runs.create_and_process(...)` ตัวอย่าง SDK ที่เผยแพร่แล้ว [. ปิดไคลเอ็นต์และลบเอเจนต์สาธิต](https://github.com/Azure/azure-sdk-for-python/blob/azure-ai-agents_1.1.0/sdk/ai/azure-ai-agents/samples/agents_tools/sample_agents_auto_function_call.py)รวมถึงเธรด/เมื่อใช้งานเสร็จ

### การกำหนดค่าสภาพแวดล้อม

ชื่อต่อไปนี้เป็น **อินพุตตัวอย่างสำหรับเทมเพลตที่กำหนดเอง**, ไม่ใช่สวิตช์ในตัวของ AZD ขั้นแรก ให้เชื่อมต่อค่าแต่ละค่าผ่าน `infra/main.parameters.json`, โครงสร้างพื้นฐาน และโค้ดแอปพลิเคชัน `azd env set` เพียงอย่างเดียวไม่เปลี่ยนเครื่องมือหรือคำสั่งของเอเจนต์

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

## 📊 การตรวจสอบเอเจนต์

### การผสานรวม Application Insights

หากเทมเพลตที่คุณเลือกจัดเตรียม Application Insights และกำหนดค่าการทำ instrumentation ไว้:

```bash
# Open monitoring dashboard
azd monitor --overview

# Open the Application Insights logs view (not a streaming log tail)
azd monitor --logs

# View live metrics
azd monitor --live
```

### เมตริกสำคัญที่ควรติดตาม

| เมตริก | คำอธิบาย | เป้าหมาย |
|--------|-------------|--------|
| เวลาแฝงของการตอบกลับ | เวลาที่ใช้สร้างคำตอบ | < 5 วินาที |
| การใช้โทเค็น | จำนวนโทเค็นต่อคำขอ | ตรวจสอบค่าใช้จ่าย |
| อัตราความสำเร็จของการเรียกใช้เครื่องมือ | เปอร์เซ็นต์ของการเรียกใช้เครื่องมือที่สำเร็จ | > 95% |
| อัตราข้อผิดพลาด | คำขอเอเจนต์ที่ล้มเหลว | < 1% |
| ความพึงพอใจของผู้ใช้ | คะแนนความคิดเห็น | > 4.0/5.0 |

### การบันทึกบันทึกแบบกำหนดเองสำหรับเอเจนต์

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

> **หมายเหตุ:** ติดตั้งแพ็กเกจที่จำเป็น: `pip install azure-monitor-opentelemetry`. แพ็กเกจนี้มีส่วนพึ่งพา OpenTelemetry อยู่ด้วย ชื่อเนมสเปซที่ใช้ import ไม่ได้หมายความว่าต้องติดตั้งแพ็กเกจที่มีชื่อ `opentelemetry`.

---

## 💰 ข้อควรพิจารณาด้านค่าใช้จ่าย

### ค่าใช้จ่ายรายเดือนโดยประมาณตามรูปแบบ

ตัวเลขเหล่านี้เป็นช่วงประมาณการเพื่อการวางแผน ไม่ใช่ใบเสนอราคาหรือวงเงินใช้จ่าย ภูมิภาค โทเค็นโมเดล/SKU การประมวลผลของ Search เซสชันเครื่องมือ พื้นที่จัดเก็บ และปริมาณการใช้งานอาจทำให้ค่าใช้จ่ายสูงกว่านี้ ตรวจสอบคำแนะนำด้านค่าใช้จ่ายของตัวอย่างและราคา Azure ก่อน `azd up`.

| รูปแบบ | สภาพแวดล้อมการพัฒนา | สภาพแวดล้อมการใช้งานจริง |
|---------|-----------------|------------|
| เอเจนต์เดี่ยว | $50-100 | $200-500 |
| เอเจนต์ RAG | $80-150 | $300-800 |
| หลายเอเจนต์ (เอเจนต์ 2-3 ตัว) | $150-300 | $500-1,500 |
| หลายเอเจนต์ระดับองค์กร | $300-500 | $1,500-5,000+ |

### เคล็ดลับในการปรับค่าใช้จ่ายให้เหมาะสม

1. **ใช้ gpt-4.1-mini กับงานง่ายๆ** (เฉพาะเมื่อเทมเพลตของคุณใช้ค่านี้)
   ```bash
   azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
   ```

2. **ใช้แคชแบบจำกัดขอบเขตสำหรับคำขอซ้ำที่ปลอดภัย.** ให้รวมผู้เช่า/การอนุญาตของผู้ใช้ การปรับใช้โมเดล คำสั่ง และเวอร์ชันการดึงข้อมูลไว้ในคีย์แคช พร้อมกำหนดวันหมดอายุ อย่าแชร์คำตอบจากการสนทนาส่วนตัวผ่านแคชระดับกระบวนการที่ใช้เฉพาะคำค้นหา ออบเจ็กต์เอเจนต์ของ SDK ไม่มีเมธอด `agent.run()` ทั่วไป

3. **กำหนดขีดจำกัดโทเค็นต่อการเรียกใช้งาน**
   ```python
   # Set max_completion_tokens when running the agent, not during creation
   run = project_client.agents.runs.create_and_process(
       thread_id=thread.id,
       agent_id=agent.id,
       max_completion_tokens=1000  # Budget across the run; may finish as incomplete
   )
   ```

4. **ปรับ Container Apps ที่รองรับให้ลดขนาดเป็นศูนย์เมื่อไม่ได้ใช้งาน**
   ```bash
   # Custom-template input: must map to template.scale.minReplicas
   azd env set MIN_REPLICAS "0"
   ```
   ใช้การเปลี่ยนแปลงโครงสร้างพื้นฐานด้วย `azd provision` หรือ `azd up`. การปรับขนาดเป็นศูนย์ต้องใช้ทริกเกอร์ที่เหมาะสม และไม่ได้หยุดค่าใช้จ่ายของ Search พื้นที่จัดเก็บ หรือ/เครื่องมือ

---

## 🔧 การแก้ไขปัญหาเอเจนต์

### ปัญหาทั่วไปและแนวทางแก้ไข

<details>
<summary><strong>❌ เอเจนต์ไม่ตอบสนองต่อการเรียกใช้เครื่องมือ</strong></summary>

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

**สาเหตุทั่วไป:**
- ลายเซ็นฟังก์ชันของเครื่องมือไม่ตรงกัน
- ไม่มีสิทธิ์ที่จำเป็น
- เข้าถึงปลายทาง API ไม่ได้
</details>

<details>
<summary><strong>❌ เอเจนต์ตอบสนองช้า</strong></summary>

```bash
# Check Application Insights for bottlenecks
azd monitor --live

# Consider using a faster model
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd up
```

**เคล็ดลับในการปรับประสิทธิภาพ:**
- ใช้การตอบกลับแบบสตรีม
- ติดตั้งใช้งานแคชการตอบกลับ
- ลดขนาดหน้าต่างบริบท
</details>

<details>
<summary><strong>❌ เอเจนต์ให้ข้อมูลไม่ถูกต้องหรือหลอนข้อมูลขึ้นมา</strong></summary>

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
คำสั่งและการดึงข้อมูลช่วยลดความเสี่ยง แต่ไม่รับประกันว่าคำตอบจะเป็นข้อเท็จจริง ประเมินคำถามที่มีข้อมูลรองรับและคำถามนอกขอบเขตโดยเทียบกับคำตอบที่ทราบอยู่แล้ว
</details>

<details>
<summary><strong>❌ ข้อผิดพลาดเมื่อเกินขีดจำกัดโทเค็น</strong></summary>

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
ตัวช่วยนี้ไม่รวมบทบาท/สคีมาของเครื่องมือ คำสั่งระบบ โทเค็นรูปภาพ และส่วนเกินของโปรโตคอล โปรดเผื่อพื้นที่สำหรับสิ่งเหล่านี้และส่วนเติมคำตอบ อย่าแยกคู่การเรียกใช้เครื่องมือกับ/ผลลัพธ์ออกจากกัน และอย่าทิ้งคำสั่งระบบที่จำเป็น ติดตั้ง `tiktoken` แยกต่างหาก นี่ไม่ใช่เครื่องมือตรวจสอบหน้าต่างบริบททั่วไป
</details>

---

## 🎓 แบบฝึกหัดลงมือทำ

### แบบฝึกหัดที่ 1: ปรับใช้เอเจนต์พื้นฐาน (20 นาที)

**เป้าหมาย:** ปรับใช้เอเจนต์ AI ตัวแรกของคุณโดยใช้ AZD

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

**เกณฑ์ความสำเร็จ:**
- [ ] เอเจนต์ตอบคำถาม
- [ ] สามารถเข้าถึงแดชบอร์ดการตรวจสอบผ่าน `azd monitor`
- [ ] ล้างทรัพยากรเรียบร้อยแล้ว

### แบบฝึกหัดที่ 2: เพิ่มเครื่องมือแบบกำหนดเอง (30 นาที)

**เป้าหมาย:** ขยายความสามารถของเอเจนต์ด้วยเครื่องมือแบบกำหนดเอง

**จุดเริ่มต้น:** ใช้ไคลเอ็นต์ SDK แบบคลาสสิกจาก [การกำหนดค่าเครื่องมือ](#tool-configuration-in-foundry-agents), ไม่ใช่เทมเพลตทั่วไปที่ใช้ SDK คนละรุ่น

1. เพิ่ม fixture ที่กำหนดผลลัพธ์แน่นอนนี้ลงใน `agent_config.py`:
   ```python
   def get_weather(location: str) -> str:
       """Return demonstration weather, not live conditions.

       :param location: City name.
       :return: A clearly labelled fixture.
       """
       print(f"TOOL_CALLED: {location}")
       return f"Demo weather in {location}: Sunny, 72°F (fixture, not live)"
   ```
2. แทนที่บล็อกการลงทะเบียนและการสร้าง search-tool ด้วย:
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
3. เรียกใช้ในเครื่อง (คำสั่งนี้เรียกใช้โปรเจ็กต์ Azure ที่มีอยู่และมีค่าใช้จ่ายจากการใช้โมเดล):
   ```bash
   python agent_config.py
   # Expected: TOOL_CALLED: Seattle, then a completed answer labelled demo data.
   ```

**เกณฑ์ความสำเร็จ:**
- [ ] เอเจนต์รู้จำคำถามที่เกี่ยวข้องกับสภาพอากาศ
- [ ] เรียกใช้เครื่องมือได้อย่างถูกต้อง
- [ ] คำตอบมีข้อมูลสภาพอากาศ

### แบบฝึกหัดที่ 3: สร้างเอเจนต์ RAG (45 นาที)

**เป้าหมาย:** สร้างเอเจนต์ที่ตอบคำถามจากเอกสารของคุณ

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

**เกณฑ์ความสำเร็จ:**
- [ ] เอเจนต์ตอบคำถามโดยอ้างอิงจากเอกสารที่อัปโหลด
- [ ] คำตอบมีการอ้างอิงแหล่งที่มา
- [ ] จัดการคำถามทดสอบที่อยู่นอกขอบเขตโดยไม่กล่าวอ้างอย่างไม่มีหลักฐานรองรับ (ไม่ได้รับประกันว่าจะครอบคลุมทุกคำถามในอนาคต)

หาก `USE_CLOUD_INGESTION=true`, ให้ใช้เวิร์กโฟลว์นำเข้าข้อมูลบนคลาวด์ของตัวอย่าง/แทน เวอร์ชัน wrapper ในเครื่องจะข้ามขั้นตอนการนำเข้าข้อมูลโดยตั้งใจ หลังจากทดสอบแล้ว ให้เรียกใช้ `azd down` ในสภาพแวดล้อม RAG แล้วตรวจสอบทรัพยากรที่จะลบ

---

## 📚 ขั้นตอนถัดไป

เมื่อเข้าใจเอเจนต์ AI แล้ว ลองสำรวจหัวข้อขั้นสูงเหล่านี้:

| หัวข้อ | คำอธิบาย | ลิงก์ |
|-------|-------------|------|
| **ระบบหลายเอเจนต์** | สร้างระบบที่มีเอเจนต์หลายตัวทำงานร่วมกัน | [ตัวอย่างระบบหลายเอเจนต์สำหรับค้าปลีก](../../examples/retail-scenario.md) |
| **รูปแบบการประสานงาน** | เรียนรู้รูปแบบการจัดการกระบวนการและการสื่อสาร | [รูปแบบการประสานงาน](../chapter-06-pre-deployment/coordination-patterns.md) |
| **การนำไปใช้งานจริง** | การนำเอเจนต์ไปใช้งานในองค์กร | [แนวทางปฏิบัติสำหรับ AI ในระบบจริง](../chapter-08-production/production-ai-practices.md) |
| **การประเมินเอเจนต์** | ทดสอบและประเมินประสิทธิภาพของเอเจนต์ | [การแก้ไขปัญหา AI](../chapter-07-troubleshooting/ai-troubleshooting.md) |
| **ห้องปฏิบัติการเวิร์กช็อป AI** | ลงมือทำ: เตรียมโซลูชัน AI ของคุณให้พร้อมสำหรับ AZD | [ห้องปฏิบัติการเวิร์กช็อป AI](ai-workshop-lab.md) |

---

## 📖 แหล่งข้อมูลเพิ่มเติม

### เอกสารประกอบอย่างเป็นทางการ
- [บริการเอเจนต์ Microsoft Foundry](https://learn.microsoft.com/azure/ai-services/agents/)
- [คู่มือเริ่มต้นใช้งานบริการเอเจนต์ Microsoft Foundry](https://learn.microsoft.com/azure/ai-services/agents/quickstart)
- [เฟรมเวิร์กเอเจนต์ Semantic Kernel](https://learn.microsoft.com/semantic-kernel/)

### เทมเพลต AZD สำหรับเอเจนต์
- [เริ่มต้นใช้งานเอเจนต์ AI](https://github.com/Azure-Samples/get-started-with-ai-agents)
- [เอเจนต์เขียนสร้างสรรค์ด้วย Prompty](https://github.com/Azure-Samples/contoso-creative-writer)
- [เดโม Azure Search OpenAI](https://github.com/Azure-Samples/azure-search-openai-demo)

### แหล่งข้อมูลจากชุมชน
- [Awesome AZD - เทมเพลตเอเจนต์](https://azure.github.io/awesome-azd/?tags=ai-agents)
- [Discord ของ Azure AI](https://discord.gg/microsoft-azure)
- [Discord ของ Microsoft Foundry](https://discord.gg/nTYy5BXMWG)

### ทักษะเอเจนต์สำหรับโปรแกรมแก้ไขของคุณ
- [**ทักษะเอเจนต์ Microsoft Azure**](https://skills.sh/microsoft/github-copilot-for-azure) - ติดตั้งทักษะเอเจนต์ AI ที่นำกลับมาใช้ซ้ำได้สำหรับการพัฒนาด้วย Azure ใน GitHub Copilot, Cursor หรือเอเจนต์ที่รองรับ Includes ทักษะสำหรับ [Azure AI](https://skills.sh/microsoft/github-copilot-for-azure/azure-ai), [Microsoft Foundry](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry), [การนำไปใช้งาน](https://skills.sh/microsoft/github-copilot-for-azure/azure-deploy), และ [การวินิจฉัย](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics):
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**การนำทาง**
- **บทเรียนก่อนหน้า**: [การผสานรวม Microsoft Foundry](microsoft-foundry-integration.md)
- **บทเรียนถัดไป**: [การนำโมเดล AI ไปใช้งาน](ai-model-deployment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->