# พื้นฐาน AZD - แนวคิดหลักและพื้นฐาน

**การนำทางบท:**
- **📚 หน้าหลักหลักสูตร**: [AZD สำหรับผู้เริ่มต้น](../../README.md)
- **📖 บทปัจจุบัน**: บทที่ 1 - พื้นฐานและเริ่มต้นใช้งานอย่างรวดเร็ว
- **⬅️ ก่อนหน้า**: [ภาพรวมหลักสูตร](../../README.md#-chapter-1-foundation--quick-start)
- **➡️ ถัดไป**: [การติดตั้งและตั้งค่า](installation.md)
- **🚀 บทถัดไป**: [บทที่ 2: การพัฒนาแบบ AI-first](../chapter-02-ai-development/microsoft-foundry-integration.md)

## บทนำ

> ตรวจทานตามข้อมูลเมื่อ `azd 1.37.2` (พฤศจิกายน 2026). คำสั่ง Bash ใช้ตัวแทนที่อยู่ในเครื่องหมายอัญประกาศ ซึ่งคุณต้องแทนที่ด้วยค่าจริง เวิร์กโฟลว์เทมเพลตใช้ `.` เพื่อเริ่มต้นในไดเรกทอรีปัจจุบัน หากไม่ระบุอาร์กิวเมนต์ไดเรกทอรี การเริ่มต้นเทมเพลตจะสร้างไดเรกทอรีย่อยและไม่เปลี่ยนไดเรกทอรีทำงานของเชลล์ ตัวอย่างโค้ดขั้นสูงใช้เพื่ออธิบายแนวคิด ไม่ใช่โปรเจ็กต์ที่สมบูรณ์

บทเรียนนี้จะแนะนำให้คุณรู้จักกับ Azure Developer CLI (azd)ซึ่งเป็นเครื่องมือบรรทัดคำสั่งประสิทธิภาพสูงที่ช่วยเร่งเส้นทางจากการพัฒนาในเครื่องไปสู่การปรับใช้บน Azure คุณจะได้เรียนรู้แนวคิดพื้นฐาน คุณสมบัติหลัก และทำความเข้าใจว่า azd ช่วยให้การปรับใช้แอปพลิเคชัน cloud-native ง่ายขึ้นอย่างไร

## เป้าหมายการเรียนรู้

เมื่อจบบทเรียนนี้ คุณจะสามารถ:
- เข้าใจว่า Azure Developer CLI คืออะไรและมีจุดประสงค์หลักอย่างไร
- เรียนรู้แนวคิดหลักของเทมเพลต สภาพแวดล้อม และบริการ
- สำรวจคุณสมบัติสำคัญ รวมถึงการพัฒนาโดยใช้เทมเพลตและ Infrastructure as Code
- เข้าใจโครงสร้างโปรเจ็กต์และเวิร์กโฟลว์ของ azd
- พร้อมติดตั้งและกำหนดค่า azd สำหรับสภาพแวดล้อมการพัฒนาของคุณ

## ผลลัพธ์การเรียนรู้

หลังจากจบบทเรียนนี้ คุณจะสามารถ:
- อธิบายบทบาทของ azd ในเวิร์กโฟลว์การพัฒนา cloud สมัยใหม่
- ระบุองค์ประกอบต่าง ๆ ในโครงสร้างโปรเจ็กต์ azd
- อธิบายการทำงานร่วมกันของเทมเพลต สภาพแวดล้อม และบริการ
- เข้าใจประโยชน์ของ Infrastructure as Code เมื่อใช้กับ azd
- จำแนกคำสั่ง azd ต่าง ๆ และจุดประสงค์ของแต่ละคำสั่ง

## Azure Developer CLI คืออะไร (azd)?

Azure Developer CLI (azd) คือเครื่องมือบรรทัดคำสั่งที่ออกแบบมาเพื่อเร่งเส้นทางจากการพัฒนาในเครื่องไปสู่การปรับใช้บน Azure ช่วยให้กระบวนการสร้าง ปรับใช้ และจัดการแอปพลิเคชัน cloud-native บน Azure ง่ายขึ้น

### คุณสามารถปรับใช้อะไรด้วย azd ได้บ้าง?

azd รองรับเวิร์กโหลดหลากหลายประเภท และรายการนี้ยังคงเพิ่มขึ้นเรื่อย ๆ ปัจจุบันคุณสามารถใช้ azd เพื่อปรับใช้สิ่งต่อไปนี้:

| ประเภทเวิร์กโหลด | ตัวอย่าง | ใช้เวิร์กโฟลว์เดียวกันหรือไม่? |
|---------------|----------|----------------|
| **แอปพลิเคชันแบบดั้งเดิม** | เว็บแอป REST API ไซต์แบบสแตติก | ✅ `azd up` |
| **บริการและไมโครเซอร์วิส** | Container Apps, Function Apps, แบ็กเอนด์ที่มีหลายบริการ | ✅ `azd up` |
| **แอปพลิเคชันที่ขับเคลื่อนด้วย AI** | แอปแชตที่ใช้ Microsoft Foundry Models, โซลูชัน RAG ที่ใช้ AI Search | ✅ `azd up` |
| **เอเจนต์อัจฉริยะ** | เอเจนต์ที่โฮสต์บน Foundry, การประสานงานเอเจนต์หลายตัว | ✅ `azd up` |

ประเด็นสำคัญคือ **วงจรการทำงานของ azd ยังคงเหมือนเดิม ไม่ว่าคุณจะปรับใช้อะไรก็ตาม**. คุณเริ่มต้นโปรเจ็กต์ จัดเตรียมโครงสร้างพื้นฐาน ปรับใช้โค้ด ตรวจสอบแอป และล้างทรัพยากร ไม่ว่าจะเป็นเว็บไซต์แบบง่ายหรือเอเจนต์ AI ที่ซับซ้อน

ความต่อเนื่องนี้เป็นไปตามการออกแบบ azd มองความสามารถด้าน AI เป็นบริการอีกประเภทหนึ่งที่แอปพลิเคชันของคุณใช้ได้ ไม่ใช่สิ่งที่แตกต่างไปโดยพื้นฐาน จากมุมมองของ azd ปลายทางแชตที่ทำงานด้วย Microsoft Foundry Models ก็เป็นเพียงอีกบริการหนึ่งที่ต้องกำหนดค่าและปรับใช้

### 🎯 ทำไมต้องใช้ AZD? เปรียบเทียบจากสถานการณ์จริง

ลองเปรียบเทียบการปรับใช้เว็บแอปอย่างง่ายที่มีฐานข้อมูล:

#### ❌ หากไม่ใช้ AZD: ปรับใช้ Azure ด้วยตนเอง (มากกว่า 30 นาที)

**ตัวอย่างเปรียบเทียบด้วย Bash เพื่อประกอบคำอธิบาย ไม่ใช่ชุดเริ่มต้นแอปพลิเคชันที่เรียกใช้ได้.** ตัวอย่างนี้สมมติว่ามีโค้ดแอปพลิเคชันอยู่แล้ว ชื่อทรัพยากรไม่ซ้ำกัน ผ่านการยืนยันตัวตนด้วย Azure CLI และติดตั้งส่วนขยาย CLI ที่จำเป็นแล้ว สำหรับเส้นทางครบวงจรที่รองรับ ให้ใช้แบบฝึกหัดเทมเพลตด้านล่าง

```bash
# Step 1: Create resource group
az group create --name myapp-rg --location eastus

# Step 2: Create App Service Plan
az appservice plan create --name myapp-plan \
  --resource-group myapp-rg \
  --sku B1 --is-linux

# Step 3: Create Web App
az webapp create --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --plan myapp-plan \
  --runtime "NODE:22-lts"

# Step 4: Create Cosmos DB account (10-15 minutes)
az cosmosdb create --name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --kind MongoDB

# Step 5: Create database
az cosmosdb mongodb database create \
  --account-name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --name tododb

# Step 6: Create collection
az cosmosdb mongodb collection create \
  --account-name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --database-name tododb \
  --name todos

# Step 7: Get connection string
CONN_STR=$(az cosmosdb keys list \
  --name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --type connection-strings \
  --query "connectionStrings[0].connectionString" -o tsv)

# Step 8: Configure app settings
az webapp config appsettings set \
  --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --settings MONGODB_URI="$CONN_STR"

# Step 9: Enable logging
az webapp log config --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --application-logging filesystem \
  --detailed-error-messages true

# Step 10: Set up Application Insights
az monitor app-insights component create \
  --app myapp-insights \
  --location eastus \
  --resource-group myapp-rg

# Step 11: Link App Insights to Web App
INSTRUMENTATION_KEY=$(az monitor app-insights component show \
  --app myapp-insights \
  --resource-group myapp-rg \
  --query "instrumentationKey" -o tsv)

az webapp config appsettings set \
  --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --settings APPINSIGHTS_INSTRUMENTATIONKEY="$INSTRUMENTATION_KEY"

# Step 12: Build application locally
npm install
npm run build

# Step 13: Create deployment package
zip -r app.zip . -x "*.git*" "node_modules/*"

# Step 14: Deploy application
az webapp deployment source config-zip \
  --resource-group myapp-rg \
  --name myapp-web-unique123 \
  --src app.zip

# Step 15: Wait and pray it works 🙏
# (No automated validation, manual testing required)
```

**ปัญหา:**
- ❌ ต้องจำและเรียกใช้คำสั่งมากกว่า 15 คำสั่งตามลำดับ
- ❌ ต้องทำงานด้วยตนเอง 30-45 นาที
- ❌ เกิดข้อผิดพลาดได้ง่าย (เช่น พิมพ์ผิดหรือใช้พารามิเตอร์ไม่ถูกต้อง)
- ❌ ต้องจัดการข้อมูลรับรองอย่างชัดเจน บันทึกดีบักและการติดตามคำสั่งของเชลล์อาจเปิดเผยข้อมูลเหล่านี้ได้
- ❌ ไม่มีการย้อนกลับอัตโนมัติหากเกิดข้อผิดพลาด
- ❌ ทำซ้ำให้สมาชิกทีมได้ยาก
- ❌ ผลลัพธ์แตกต่างกันในแต่ละครั้ง (ทำซ้ำให้ได้เหมือนเดิมไม่ได้)

#### ✅ หากใช้ AZD: ปรับใช้อัตโนมัติ (5 คำสั่ง ใช้เวลา 10-15 นาที)

```bash
# Step 1: Initialize from template
azd init --template todo-nodejs-mongo .

# Step 2: Authenticate
azd auth login

# Step 3: Select the environment created during init
azd env select dev

# Step 4: Preview changes (optional but recommended)
azd provision --preview

# Step 5: Deploy everything
azd up

# ✨ Done! Everything is deployed, configured, and monitored
```

**ข้อดี:**
- ✅ **5 คำสั่ง** เทียบกับขั้นตอนที่ต้องทำเองมากกว่า 15 ขั้นตอน
- ✅ **10-15 นาที** เวลารวม (ส่วนใหญ่เป็นเวลารอ Azure)
- ✅ **ข้อผิดพลาดจากการทำงานด้วยตนเองน้อยลง** - เวิร์กโฟลว์สม่ำเสมอและขับเคลื่อนด้วยเทมเพลต
- ✅ **จัดการความลับอย่างปลอดภัย** - เทมเพลตจำนวนมากใช้ที่เก็บความลับที่ Azure จัดการ
- ✅ **ปรับใช้ซ้ำได้** - ใช้เวิร์กโฟลว์เดิมทุกครั้ง
- ✅ **กำหนดโครงสร้างพื้นฐานที่ปรับใช้ซ้ำได้** - ทั้งนี้ขึ้นอยู่กับโควตา ความพร้อมใช้งานในภูมิภาค และเวอร์ชันเทมเพลต
- ✅ **พร้อมใช้งานเป็นทีม** - ทุกคนปรับใช้ได้ด้วยคำสั่งชุดเดียวกัน
- ✅ **Infrastructure as Code** - เทมเพลต Bicep ที่ควบคุมเวอร์ชัน
- ✅ **การตรวจสอบที่กำหนดไว้ในเทมเพลต** - มี Application Insights เมื่อรวมอยู่ในเทมเพลต

### เวลาและความน่าเชื่อถือ

เวลาที่ระบุข้างต้นเป็นเพียงการประมาณ ไม่ใช่ผลการทดสอบประสิทธิภาพ azd ช่วยลดจำนวนคำสั่งที่คุณต้องประสานงาน แต่ไม่ได้รับประกันระยะเวลาการปรับใช้ ขจัดข้อผิดพลาด หรือย้อนกลับแอปพลิเคชันและ/ฐานข้อมูลโดยอัตโนมัติ เก็บเวอร์ชันที่ใช้งานได้ไว้ในระบบควบคุมซอร์ส และทดสอบขั้นตอนการกู้คืน

## แนวคิดหลัก

### เทมเพลต
เทมเพลตเป็นพื้นฐานของ azd ซึ่งประกอบด้วย:
- **โค้ดแอปพลิเคชัน** - ซอร์สโค้ดและการพึ่งพาของคุณ
- **ข้อกำหนดโครงสร้างพื้นฐาน** - ทรัพยากร Azure ที่กำหนดด้วย Bicep หรือ Terraform
- **ไฟล์การกำหนดค่า** - การตั้งค่าและตัวแปรสภาพแวดล้อม
- **สคริปต์การปรับใช้** - เวิร์กโฟลว์การปรับใช้อัตโนมัติ

### สภาพแวดล้อม
สภาพแวดล้อมหมายถึงเป้าหมายการปรับใช้ที่แตกต่างกัน:
- **การพัฒนา** - สำหรับการทดสอบและพัฒนา
- **การจัดเตรียมก่อนใช้งานจริง** - สภาพแวดล้อมก่อนขึ้นใช้งานจริง
- **ใช้งานจริง** - สภาพแวดล้อมที่เปิดให้ใช้งานจริง

แต่ละสภาพแวดล้อมมีสิ่งต่อไปนี้เป็นของตนเอง:
- ชื่อและค่าของสภาพแวดล้อม ส่วนการแยกทรัพยากรขึ้นอยู่กับเทมเพลตโครงสร้างพื้นฐาน
- การตั้งค่าการกำหนดค่า
- สถานะการปรับใช้

### บริการ
บริการใน `azure.yaml` ใช้ระบุองค์ประกอบแอปพลิเคชันที่ปรับใช้ได้:
- **ส่วนหน้า** - เว็บแอปพลิเคชัน, SPA
- **ส่วนหลัง** - API, ไมโครเซอร์วิส

โดยปกติฐานข้อมูลและพื้นที่จัดเก็บจะถูกจัดเตรียมเป็นทรัพยากรโครงสร้างพื้นฐาน ไม่ใช่สร้างชื่อโฮสต์บริการขึ้นมาเอง เช่น `host: postgres`.

## คุณสมบัติหลัก

### 1. การพัฒนาโดยใช้เทมเพลต
```bash
# Browse available templates
azd template list

# Initialize from a template
azd init --template "<template-name>" .
```

### 2. Infrastructure as Code
- **Bicep** - ภาษาเฉพาะทางสำหรับ Azure
- **Terraform** - เครื่องมือจัดการโครงสร้างพื้นฐานแบบหลายคลาวด์
- Bicep คอมไพล์เป็น ARM template; ARM JSON ดิบไม่ใช่รูปแบบที่มีมาให้ในตัวแยกต่างหาก `infra.provider`.

### 3. เวิร์กโฟลว์แบบผสานรวม
```bash
# Complete deployment workflow
azd up            # Provision + Deploy this is hands off for first time setup

# 🧪 NEW: Preview infrastructure changes before deployment (SAFE)
azd provision --preview    # Simulate infrastructure deployment without making changes

azd provision     # Create Azure resources if you update the infrastructure use this
azd deploy        # Deploy application code or redeploy application code once update
azd down          # Clean up resources
```

#### 🛡️ วางแผนโครงสร้างพื้นฐานอย่างปลอดภัยด้วยการพรีวิว
คำสั่ง `azd provision --preview` เป็นตัวเปลี่ยนเกมสำหรับการปรับใช้อย่างปลอดภัย:
- **วิเคราะห์แบบ dry run** - แสดงสิ่งที่จะสร้าง แก้ไข หรือลบ
- **ไม่มีการนำการเปลี่ยนแปลงไปใช้กับโครงสร้างพื้นฐาน** - ตรวจสอบการเปลี่ยนแปลงของ provider; ตรวจสอบ hooks ของโปรเจ็กต์ก่อน เพราะ hooks อาจเรียกใช้คำสั่งที่มีผลข้างเคียง
- **การทำงานร่วมกันในทีม** - แชร์ผลการพรีวิวก่อนปรับใช้
- **ข้อมูลประกอบการวางแผนค่าใช้จ่าย** - ตรวจสอบ SKU ที่เสนอ จากนั้นประเมินราคาด้วย Azure Pricing Calculator; การพรีวิวไม่ได้คำนวณราคา

```bash
# Example preview workflow
azd provision --preview           # See what will change
# Review the output, discuss with team
azd provision                     # Apply changes with confidence
```

### 📊 ภาพประกอบ: เวิร์กโฟลว์การพัฒนาด้วย AZD

```mermaid
graph LR
    %% Initialization Phase
    subgraph Setup & Init
        A[azd init] -->|Initialize project| B[azd auth login]
        B -->|Authenticate| C[azd env new]
        C -->|Create environment| D{First deployment?}
    end

    %% Deployment Phase
    D -->|Yes| E[azd up]
    D -->|No| F[azd provision --preview]
    
    F -->|Review changes| G[azd provision]
    
    %% Operational Phase
    E -->|Provisions & deploys| H((Resources running))
    G -->|Updates infrastructure| H
    
    H -->|Monitor logs/metrics| I[azd monitor]
    
    %% Daily Dev Loop
    J[azd deploy] -->|Redeploy code only| H
    H -->|Make code changes| J
    
    %% Cleanup
    H -->|Teardown resources| K[azd down]

    %% Styling
    style A fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    style E fill:#c8e6c9,stroke:#2e7d32,stroke-width:2px
    style F fill:#fff9c4,stroke:#fbc02d,stroke-width:2px
    style H fill:#d1c4e9,stroke:#512da8,stroke-width:2px
    style J fill:#e1f5fe,stroke:#01579b,stroke-width:1px
    style K fill:#ffcdd2,stroke:#c62828,stroke-width:2px
```

**คำอธิบายเวิร์กโฟลว์:**
1. **เริ่มต้น** - เริ่มด้วยเทมเพลตหรือโปรเจ็กต์ใหม่
2. **ยืนยันตัวตน** - ยืนยันตัวตนกับ Azure
3. **สภาพแวดล้อม** - สร้างสภาพแวดล้อมการปรับใช้ที่แยกเป็นอิสระ
4. **พรีวิว** - 🆕 พรีวิวการเปลี่ยนแปลงโครงสร้างพื้นฐานก่อนเสมอ (แนวทางปฏิบัติที่ปลอดภัย)
5. **จัดเตรียม** - สร้าง/อัปเดตทรัพยากร Azure
6. **ปรับใช้** - ส่งโค้ดแอปพลิเคชันของคุณขึ้นไป
7. **ตรวจสอบ** - สังเกตประสิทธิภาพของแอปพลิเคชัน
8. **ปรับปรุงซ้ำ** - เปลี่ยนแปลงและปรับใช้โค้ดอีกครั้ง
9. **ล้างทรัพยากร** - ลบทรัพยากรเมื่อใช้งานเสร็จ

### 4. การจัดการสภาพแวดล้อม
```bash
# Create and manage environments
azd env new "<environment-name>"
azd env select "<environment-name>"
azd env list
```

### 5. ส่วนขยายและคำสั่ง AI

azd ใช้ระบบส่วนขยายเพื่อเพิ่มความสามารถนอกเหนือจาก CLI หลัก ซึ่งมีประโยชน์อย่างยิ่งสำหรับเวิร์กโหลด AI:

```bash
# List available extensions
azd extension list

# Install the GA Foundry bundle (requires azd >= 1.37.0)
azd ext install microsoft.foundry

# Initialize an AI agent project interactively
azd ai agent init

# Test a deployed agent (shows latency and time-to-first-byte)
azd ai agent invoke

# Start the MCP server for AI-assisted development (Alpha)
azd mcp start
```

**วงจรการทำงานของเอเจนต์ตั้งแต่ต้นจนจบ.** ชุด GA `microsoft.foundry` ประกอบด้วย `azure.ai.agents` และส่วนขยายหลักอีกหกรายการ ติดตั้ง `azure.ai.evaluations` แยกต่างหากเพื่อประเมินผล ใช้ `azd >= 1.37.0` สำหรับเวิร์กโฟลว์นี้ คุณไม่จำเป็นต้องใช้ทั้งหมดตั้งแต่วันแรก:

| ขั้นตอน | คำสั่ง | หน้าที่ |
|-------|---------|--------------|
| **สร้างโครงร่าง** | `azd ai agent init --template <path-to-azure.yaml>` | นำเทมเพลตโปรเจ็กต์เอเจนต์ปัจจุบันมาใช้ |
| **เรียกใช้ในเครื่อง** | `azd ai agent run`จากนั้น `azd ai agent invoke --local "Test prompt"` ในเทอร์มินัลอีกหน้าต่างหนึ่ง | ตรวจสอบกิจกรรมในเครื่องด้วย Agent Inspector; การเรียกใช้โมเดลยังคงใช้ Azure |
| **ปรับใช้** | `azd deploy` | สำหรับเอเจนต์ที่โฮสต์และใช้โหมด code ให้ส่งซอร์สโค้ดเพื่อสร้างจากระยะไกลบน Foundry |
| **ทดสอบ** | `azd ai agent invoke` | เรียกใช้เอเจนต์และดูเวลาตอบกลับ |
| **วัดผล** | `azd ai eval init`, `generate`, `run start` | กำหนดค่า ปรับใช้ และเรียกใช้การประเมินโดยใช้ส่วนขยายแยกต่างหาก |
| **ปรับปรุง** | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | นำการประเมินที่เข้ากันได้กลับมาใช้เพื่อปรับเอเจนต์ให้เหมาะสม |
| **ตรวจสอบ** | `azd ai agent endpoint show` | ดูการกำหนดค่าปลายทางที่ใช้งานอยู่ |
| **ล้างทรัพยากร** | `azd ai agent delete` | ลบเอเจนต์ที่โฮสต์และทุกเวอร์ชันของเอเจนต์ |

> เริ่มต้นด้วย [คู่มือแนะนำเอเจนต์ที่โฮสต์ GA](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)ซึ่งครอบคลุมข้อกำหนดเบื้องต้น การจัดเตรียม และการล้างทรัพยากรอย่างปลอดภัย ส่วนขยายจะอธิบายเพิ่มเติมใน [เอกสารอ้างอิงคำสั่ง AZD AI CLI](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) ด้วย

## 📁 โครงสร้างโปรเจ็กต์

โครงสร้างโปรเจ็กต์ azd ทั่วไป:
```
my-app/
├── .azure/                  # Local environments and selected-environment config
│   ├── config.json
│   └── dev/.env
├── .devcontainer/          # Development container config
├── .github/workflows/      # GitHub Actions
├── .vscode/               # VS Code settings
├── infra/                 # Infrastructure code
│   ├── main.bicep        # Main infrastructure template
│   ├── main.parameters.json
│   └── modules/          # Reusable modules
├── src/                  # Application source code
│   ├── api/             # Backend services
│   └── web/             # Frontend application
├── azure.yaml           # azd project configuration
└── README.md
```

## 🔧 ไฟล์การกำหนดค่า

### azure.yaml
ไฟล์กำหนดค่าโปรเจ็กต์หลัก:
```yaml
name: my-awesome-app
metadata:
  template: my-template@1.0.0

services:
  web:
    project: ./src/web
    language: js
    host: appservice
  api:
    project: ./src/api
    language: js
    host: appservice

hooks:
  preprovision:
    shell: pwsh
    run: echo "Preparing to provision..."
```

### .azure/config.json
การเลือกสภาพแวดล้อมเริ่มต้นในระดับโปรเจ็กต์ (ใช้เพื่อประกอบคำอธิบาย; azd เป็นผู้จัดการ):
```json
{
  "defaultEnvironment": "dev"
}
```

## 🎪 เวิร์กโฟลว์ทั่วไปพร้อมแบบฝึกหัดลงมือทำ

> **💡 เคล็ดลับการเรียนรู้:** ทำแบบฝึกหัดเหล่านี้ตามลำดับ เพื่อค่อย ๆ พัฒนาทักษะ AZD ของคุณ

### 🎯 แบบฝึกหัดที่ 1: เริ่มต้นโปรเจ็กต์แรกของคุณ

**เป้าหมาย:** สร้างโปรเจ็กต์ AZD และสำรวจโครงสร้าง

**ขั้นตอน:**
```bash
# Use a proven template
mkdir azd-basics-practice
cd azd-basics-practice
# Choose "dev" for the environment name when prompted
azd init --template todo-nodejs-mongo .

# Explore the generated files
ls -la  # View all files including hidden ones

# Key files created:
# - azure.yaml (main config)
# - infra/ (infrastructure code)
# - src/ (application code)
```

**✅ ผลลัพธ์ที่สำเร็จ:** คุณมีไดเรกทอรี azure.yaml, infra/และ src/ แล้ว

---

### 🎯 แบบฝึกหัดที่ 2: ปรับใช้บน Azure

**เป้าหมาย:** ปรับใช้ให้ครบวงจรตั้งแต่ต้นจนจบ

**ขั้นตอน:**
```bash
# 1. Authenticate
azd auth login

# 2. Select the dev environment created in Exercise 1
azd env select dev
azd env set AZURE_LOCATION eastus

# 3. Preview changes (RECOMMENDED)
azd provision --preview

# 4. Deploy everything
azd up

# 5. Verify deployment
azd show    # View your app URL
```

**เวลาที่คาดไว้:** 10-15 นาที  
**✅ ผลลัพธ์ที่สำเร็จ:** URL ของแอปพลิเคชันเปิดได้ในเบราว์เซอร์

---

### 🎯 แบบฝึกหัดที่ 3: ใช้หลายสภาพแวดล้อม

**เป้าหมาย:** ปรับใช้ใน dev และ staging

**ขั้นตอน:**
```bash
# Already have dev, create staging
azd env new staging
azd env set AZURE_LOCATION westus2
azd up

# Switch between them
azd env list
azd env select dev
```

**✅ ผลลัพธ์ที่สำเร็จ:** มีกลุ่มทรัพยากรสองกลุ่มแยกกันใน Azure Portal

**ล้างทรัพยากร:** แบบฝึกหัดที่ 3 จะสร้างการปรับใช้อีกชุดหนึ่งซึ่งมีค่าใช้จ่าย เมื่อลองเสร็จแล้วให้ลบทั้งสองชุด:

```bash
azd down --environment dev
azd down --environment staging
```

---

### 🛡️ ล้างทรัพยากรแบบทำลายข้อมูล: `azd down --force --purge`

เมื่อคุณตั้งใจลบทรัพยากร Azure ของสภาพแวดล้อมที่เลือก:

```bash
azd down --force --purge
```

**การทำงาน:**
- `--force`: ไม่มีข้อความขอการยืนยัน
- `--purge`: ลบทรัพยากรที่รองรับการลบแบบ soft delete อย่างถาวรด้วย (เช่น Key Vault), หากการป้องกันการล้างข้อมูลอนุญาต คำสั่งนี้จะไม่ลบไดเรกทอรี `.azure/` ในเครื่อง

**ใช้เมื่อ:** เลิกใช้สภาพแวดล้อมชั่วคราวแล้ว อย่าใช้การล้างทรัพยากรแบบทำลายข้อมูลเป็นวิธีแรกในการแก้ปัญหาการยืนยันตัวตน โควตา หรือการกำหนดค่า

---

## 🎪 อ้างอิงเวิร์กโฟลว์เดิม

### เริ่มโปรเจ็กต์ใหม่
```bash
# Method 1: Use existing template
azd init --template todo-nodejs-mongo .

# Method 2: Start from scratch
azd init

# Method 3: Use current directory
azd init .
```

### วงจรการพัฒนา
```bash
# Set up development environment
azd auth login
azd env new dev
azd env select dev

# Deploy everything
azd up

# Make changes and redeploy
azd deploy

# Clean up when done
azd down --force --purge # Deletes this environment's discovered Azure resources; review before forcing deletion.
```

## ทำความเข้าใจ `azd down --force --purge`
คำสั่ง `azd down --force --purge` เป็นวิธีที่มีประสิทธิภาพในการลบสภาพแวดล้อม azd และทรัพยากรที่เกี่ยวข้องทั้งหมดของคุณโดยสมบูรณ์ ต่อไปนี้คือคำอธิบายของแต่ละแฟล็ก:
```
--force
```
- ข้ามข้อความขอการยืนยัน
- มีประโยชน์สำหรับการทำงานอัตโนมัติหรือการเขียนสคริปต์ที่ไม่สามารถป้อนข้อมูลด้วยตนเองได้
- ไม่ข้ามข้อจำกัดด้านสิทธิ์ การป้องกันการล้างข้อมูล หรือความล้มเหลวในการลบ

```
--purge
```
ลบทรัพยากร Azure ที่รองรับการลบแบบ soft delete อย่างถาวรโดยไม่ขอการยืนยันเพิ่มเติม ทั้งนี้ยังคงมีข้อกำหนดเรื่องการป้องกันการล้างข้อมูลและสิทธิ์ คำสั่งนี้ **ไม่** ลบสภาพแวดล้อมในเครื่องหรือโฟลเดอร์ `.azure/` ดังกล่าว


### ทำไมต้องใช้ทั้งสองอย่าง?
ใช้ทั้งสองอย่างเฉพาะเมื่อคุณตั้งใจจะลบทรัพยากร Azure ของสภาพแวดล้อมที่เลือกและล้างทรัพยากรที่กู้คืนได้ นี่คือการล้างทรัพยากรแบบทำลายข้อมูล ไม่ใช่วิธีแก้ปัญหาทั่วไปหรือการรีเซ็ตสถานะในเครื่อง

วิธีนี้มีประโยชน์เป็นพิเศษหลังจากลบทรัพยากรด้วยตนเองใน Azure portal หรือเมื่อต้องเปลี่ยนเทมเพลต สภาพแวดล้อม หรือรูปแบบการตั้งชื่อกลุ่มทรัพยากร


### การจัดการหลายสภาพแวดล้อม
```bash
# Create staging environment
azd env new staging
azd env select staging
azd up

# Switch back to dev
azd env select dev

# Compare environments
azd env list
```

## 🔐 การยืนยันตัวตนและข้อมูลรับรอง

แยกการยืนยันตัวตนสำหรับการปรับใช้ (`azd auth login`) ออกจากการยืนยันตัวตนของ SDK ในแอปพลิเคชัน (`DefaultAzureCredential`)ทั้งสองอย่างแยกจากกัน โดยค่าเริ่มต้น azd จะไม่ใช้ข้อมูลรับรองของ Azure CLI

### การยืนยันตัวตนด้วย Azure CLI (`az login`)

เรียกใช้ `azd auth login` สำหรับ azd คำสั่ง Azure CLI ต่อไปนี้เป็นทางเลือก และใช้ยืนยันตัวตนสำหรับ `az` คำสั่งแยกต่างหาก:

```bash
# Interactive login (opens browser)
az login

# Login with specific tenant
az login --tenant "<tenant-id>"

# Login with service principal
az login --service-principal -u "<app-id>" -p "<password>" --tenant "<tenant-id>"

# Check current login status
az account show

# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id>"
```

### ขั้นตอนการยืนยันตัวตน
1. **การเข้าสู่ระบบแบบโต้ตอบ**: เปิดเบราว์เซอร์เริ่มต้นของคุณเพื่อยืนยันตัวตน
2. **โฟลว์รหัสอุปกรณ์**: สำหรับสภาพแวดล้อมที่ไม่สามารถเข้าถึงเบราว์เซอร์ได้
3. **Service Principal**: สำหรับสถานการณ์การทำงานอัตโนมัติและ CI/CD
4. **Managed Identity**: สำหรับแอปพลิเคชันที่โฮสต์บน Azure

### ลำดับ DefaultAzureCredential

`DefaultAzureCredential` เป็นประเภทข้อมูลประจำตัวที่มอบประสบการณ์การตรวจสอบสิทธิ์ที่เรียบง่าย โดยลองใช้แหล่งข้อมูลประจำตัวหลายแหล่งโดยอัตโนมัติตามลำดับที่กำหนด:

#### ลำดับข้อมูลประจำตัวของ SDK สำหรับแอปพลิเคชัน

ลำดับที่แน่นอนขึ้นอยู่กับภาษาของ Azure Identity SDK เวอร์ชัน ปลั๊กอินที่ติดตั้ง และตัวเลือกต่างๆ แผนภาพนี้เป็นแนวคิด ไม่ใช่ลำดับการตรวจสอบสิทธิ์ azd ที่ตายตัว โดย SDK รุ่นใหม่อาจรวมข้อมูลประจำตัวของ Azure Developer CLI ด้วย
```mermaid
graph TD
    A[DefaultAzureCredential] --> B[Environment Variables]
    B --> C[Workload Identity]
    C --> D[Managed Identity]
    D --> E[Visual Studio]
    E --> F[Visual Studio Code]
    F --> G[Azure CLI]
    G --> H[Azure PowerShell]
    H --> I[Interactive Browser]
```

#### 1. ตัวแปรสภาพแวดล้อม
```bash
# Set environment variables for service principal
export AZURE_CLIENT_ID="<app-id>"
export AZURE_CLIENT_SECRET="<password>"
export AZURE_TENANT_ID="<tenant-id>"
```

#### 2. ข้อมูลประจำตัวเวิร์กโหลด (Kubernetes/GitHub Actions)
ใช้โดยอัตโนมัติใน:
- Azure Kubernetes Service (AKS) ที่ใช้ข้อมูลประจำตัวเวิร์กโหลด
- GitHub Actions ที่ใช้การรวมศูนย์ข้อมูลประจำตัว OIDC
- สถานการณ์อื่นๆ ที่ใช้ข้อมูลประจำตัวแบบรวมศูนย์

#### 3. Managed Identity
สำหรับทรัพยากร Azure เช่น:
- Virtual Machines
- App Service
- Azure Functions
- Container Instances

```bash
# Inspect a deployed Container App's configured identity (requires az login)
az containerapp show --name "<app-name>" --resource-group "<rg-name>" --query identity
```

#### 4. การผสานรวมกับเครื่องมือสำหรับนักพัฒนา
- **Visual Studio**: ใช้บัญชีที่ลงชื่อเข้าใช้โดยอัตโนมัติ
- **VS Code**: การรองรับขึ้นอยู่กับ SDK และการตั้งค่า broker/ปลั๊กอินที่รองรับ
- **Azure CLI**: ใช้ข้อมูลประจำตัว `az login` (เป็นวิธีที่ใช้กันมากที่สุดสำหรับการพัฒนาในเครื่อง)

### การตั้งค่าการตรวจสอบสิทธิ์ AZD

```bash
# Method 1: Direct azd authentication (recommended)
azd auth login

# Method 2: Direct azd authentication
azd auth login --use-device-code  # For headless environments

# Method 3: Check authentication status
azd auth login --check-status

# Method 4: Logout and re-authenticate
azd auth logout
azd auth login
```

### แนวทางปฏิบัติที่ดีที่สุดสำหรับการตรวจสอบสิทธิ์

#### สำหรับการพัฒนาในเครื่อง
```bash
# 1. Log in to azd
azd auth login

# 2. Select the subscription for this initialized environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# 3. Check azd sign-in details (read the status message)
azd auth login --check-status
```

#### สำหรับไปป์ไลน์ CI/CD
```yaml
# Partial GitHub Actions steps: assumes checkout, azd installation,
# required AZURE_* environment values, and pipeline secret configuration.
- name: Deploy with azd
  run: |
    azd auth login --client-id ${{ secrets.AZURE_CLIENT_ID }} \
                    --client-secret ${{ secrets.AZURE_CLIENT_SECRET }} \
                    --tenant-id ${{ secrets.AZURE_TENANT_ID }}
    azd up --no-prompt
```

#### สำหรับสภาพแวดล้อมใช้งานจริง
- ใช้ **Managed Identity** เมื่อเรียกใช้บนทรัพยากร Azure
- ใช้ **Service Principal** สำหรับสถานการณ์การทำงานอัตโนมัติ
- หลีกเลี่ยงการจัดเก็บข้อมูลประจำตัวในโค้ดหรือไฟล์การกำหนดค่า
- ใช้ **Azure Key Vault** สำหรับการกำหนดค่าที่ละเอียดอ่อน

### ปัญหาการตรวจสอบสิทธิ์ที่พบบ่อยและวิธีแก้ไข

#### ปัญหา: "ไม่พบการสมัครใช้งาน"
```bash
# Solution: Set default subscription
az account list --output table
az account set --subscription "<subscription-id>"
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"
```

#### ปัญหา: "สิทธิ์ไม่เพียงพอ"
```bash
# Solution: Check and assign required roles
az role assignment list --assignee $(az account show --query user.name --output tsv)

# Common required roles:
# - Contributor (for resource management)
# - User Access Administrator (for role assignments)
```

#### ปัญหา: "โทเค็นหมดอายุ"
```bash
# Solution: Re-authenticate
az logout
az login
azd auth logout
azd auth login
```

### การตรวจสอบสิทธิ์ในสถานการณ์ต่างๆ

#### การพัฒนาในเครื่อง
```bash
# Personal development account
az login
azd auth login
```

#### การพัฒนาเป็นทีม
```bash
# Use specific tenant for organization
az login --tenant contoso.onmicrosoft.com
azd auth login --tenant-id "<tenant-id>"
```

#### สถานการณ์แบบหลายผู้เช่า
```bash
# Switch between tenants
az login --tenant tenant1.onmicrosoft.com
azd auth login --tenant-id "<tenant-1-id>"
# Select an environment configured with tenant 1's subscription
azd env select tenant1-dev
# Deploy to tenant 1
azd up

az login --tenant tenant2.onmicrosoft.com  
azd auth login --tenant-id "<tenant-2-id>"
azd env select tenant2-dev
# Deploy to tenant 2
azd up
```

### ข้อควรพิจารณาด้านความปลอดภัย

1. **การจัดเก็บข้อมูลประจำตัว**: ห้ามจัดเก็บข้อมูลประจำตัวไว้ในซอร์สโค้ด
2. **การจำกัดขอบเขต**: ใช้หลักการให้สิทธิ์เท่าที่จำเป็นกับ service principal
3. **การหมุนเวียนโทเค็น**: หมุนเวียนข้อมูลลับของ service principal เป็นประจำ
4. **บันทึกการตรวจสอบ**: ตรวจสอบกิจกรรมการตรวจสอบสิทธิ์และการปรับใช้
5. **ความปลอดภัยของเครือข่าย**: ใช้ปลายทางส่วนตัวเมื่อทำได้

### การแก้ไขปัญหาการตรวจสอบสิทธิ์

```bash
# Debug authentication issues
azd auth login --check-status
az account show
az account get-access-token

# Common diagnostic commands
whoami                          # Current user context
az ad signed-in-user show      # Microsoft Entra ID user details
az group list                  # Test resource access
```

## การค้นหาคำสั่ง

### การค้นหา
```bash
azd template list              # Browse templates
azd template list --help       # Template discovery options
azd init --help               # Initialization options
```

### การจัดการโครงการ
```bash
azd show                     # Project overview
azd env list                # Available environments and selected default
azd config show            # Configuration settings
```

### การตรวจสอบ
```bash
azd monitor                  # Open Azure portal monitoring
azd monitor --logs           # View application logs
azd monitor --live           # View live metrics
azd pipeline config          # Set up CI/CD
```

## แนวทางปฏิบัติที่ดีที่สุด

### 1. ใช้ชื่อที่สื่อความหมาย
```bash
# Good
azd env new production-east
azd init --template todo-nodejs-mongo .

# Avoid
azd env new env1
azd init --template template1 .
```

### 2. ใช้ประโยชน์จากเทมเพลต
- เริ่มต้นด้วยเทมเพลตที่มีอยู่
- ปรับแต่งให้เหมาะกับความต้องการของคุณ
- สร้างเทมเพลตที่นำกลับมาใช้ใหม่ได้สำหรับองค์กรของคุณ

### 3. แยกสภาพแวดล้อม
- ใช้สภาพแวดล้อมแยกกันสำหรับ dev/staging/prod
- ห้ามปรับใช้ไปยัง production โดยตรงจากเครื่องในเครื่อง
- ใช้ไปป์ไลน์ CI/CD สำหรับการปรับใช้ production

### 4. การจัดการการกำหนดค่า
- ใช้ managed identity และ Key Vault สำหรับข้อมูลลับ; ค่า `azd env set` ทั่วไปจะเป็นข้อความธรรมดาในเครื่อง
- เก็บการกำหนดค่าไว้ในการควบคุมเวอร์ชัน
- บันทึกการตั้งค่าเฉพาะของแต่ละสภาพแวดล้อม

## ลำดับการเรียนรู้

### ระดับเริ่มต้น (สัปดาห์ที่ 1-2)
1. ติดตั้ง azd และตรวจสอบสิทธิ์
2. ปรับใช้เทมเพลตอย่างง่าย
3. ทำความเข้าใจโครงสร้างโครงการ
4. เรียนรู้คำสั่งพื้นฐาน (up, down, deploy)

### ระดับกลาง (สัปดาห์ที่ 3-4)
1. ปรับแต่งเทมเพลต
2. จัดการหลายสภาพแวดล้อม
3. ทำความเข้าใจโค้ดโครงสร้างพื้นฐาน
4. ตั้งค่าไปป์ไลน์ CI/CD

### ระดับสูง (สัปดาห์ที่ 5 เป็นต้นไป)
1. สร้างเทมเพลตแบบกำหนดเอง
2. รูปแบบโครงสร้างพื้นฐานขั้นสูง
3. การปรับใช้หลายภูมิภาค
4. การกำหนดค่าระดับองค์กร

## ขั้นตอนถัดไป

**📖 เรียนรู้บทที่ 1 ต่อ:**
- [การติดตั้งและตั้งค่า](installation.md) - ติดตั้งและกำหนดค่า azd
- [โครงการแรกของคุณ](first-project.md) - ทำบทช่วยสอนแบบลงมือปฏิบัติให้เสร็จ
- [คู่มือการกำหนดค่า](../chapter-03-configuration/configuration.md) - ตัวเลือกการกำหนดค่าขั้นสูง

**🎯 พร้อมสำหรับบทถัดไปหรือยัง?**
- [บทที่ 2: การพัฒนาที่ให้ AI เป็นหัวใจสำคัญ](../chapter-02-ai-development/microsoft-foundry-integration.md) - เริ่มสร้างแอปพลิเคชัน AI

## แหล่งข้อมูลเพิ่มเติม

- [ภาพรวม Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [แกลเลอรีเทมเพลต](https://azure.github.io/awesome-azd/)
- [ตัวอย่างจากชุมชน](https://github.com/Azure-Samples)

---

## 🙋 คำถามที่พบบ่อย

### คำถามทั่วไป

**ถาม: AZD แตกต่างจาก Azure CLI อย่างไร?**

ตอบ: Azure CLI (`az`) ใช้สำหรับจัดการทรัพยากร Azure แต่ละรายการ ส่วน AZD (`azd`) ใช้สำหรับจัดการแอปพลิเคชันทั้งชุด:

```bash
# Azure CLI - Low-level resource management
az webapp create --name myapp --resource-group rg
az sql server create --name myserver --resource-group rg
# ...many more commands needed

# AZD - Application-level management
azd up  # Deploys entire app with all resources
```

**ลองนึกภาพแบบนี้:**
- `az` = ทำงานกับตัวต่อเลโก้ทีละชิ้น
- `azd` = ทำงานกับชุดเลโก้ครบชุด

---

**ถาม: ฉันต้องรู้จัก Bicep หรือ Terraform เพื่อใช้ AZD หรือไม่?**

ตอบ: ไม่จำเป็น! เริ่มต้นด้วยเทมเพลต:
```bash
# Use existing template - no IaC knowledge needed
azd init --template todo-nodejs-mongo .
azd up
```

คุณสามารถเรียนรู้ Bicep ในภายหลังเพื่อปรับแต่งโครงสร้างพื้นฐานได้ เทมเพลตมีตัวอย่างที่ใช้งานได้จริงให้เรียนรู้

---

**ถาม: การเรียกใช้เทมเพลต AZD มีค่าใช้จ่ายเท่าไร?**

ตอบ: ค่าใช้จ่ายแตกต่างกันไปตามภูมิภาค SKU ระยะเวลาที่เปิดใช้งาน โหมดฐานข้อมูล และการใช้งานโมเดล สภาพแวดล้อมสำหรับการพัฒนาอาจมีค่าใช้จ่ายรายเดือนสูงแม้ไม่ได้ใช้งาน อย่าสันนิษฐานว่าค่าใช้จ่ายจะอยู่ในช่วง $50-150 เสมอไป:

```bash
# Preview resource changes (not prices)
azd provision --preview

# Always cleanup when not using
azd down --force --purge  # Removes all resources
```

**เคล็ดลับ:** ใช้ระดับฟรีเมื่อมีให้บริการ:
- App Service: ระดับ F1 (ฟรี)
- Azure OpenAI: ไม่มีโควตาโทเค็นฟรีรายเดือนทั่วไปที่รับประกันได้ โปรดตรวจสอบราคาโมเดลและข้อเสนอปัจจุบัน
- Cosmos DB: บัญชีที่มีคุณสมบัติตามเกณฑ์และใช้ปริมาณงานที่จัดสรรไว้สามารถเลือกใช้ระดับฟรีได้ ส่วนเทมเพลตแบบ serverless จะไม่มีคุณสมบัติตามเกณฑ์โดยอัตโนมัติ

---

**ถาม: ฉันสามารถใช้ AZD กับทรัพยากร Azure ที่มีอยู่ได้หรือไม่?**

ตอบ: ได้ แต่การเริ่มต้นใหม่จะง่ายกว่า AZD ทำงานได้ดีที่สุดเมื่อจัดการวงจรชีวิตทั้งหมด สำหรับทรัพยากรที่มีอยู่:

```bash
# Option 1: Import existing resources (advanced)
azd init
# Then modify infra/ to reference existing resources

# Option 2: Start fresh (recommended)
azd init --template "<verified-template-name>" .
azd up  # Creates new environment
```

---

**ถาม: ฉันจะแชร์โครงการกับเพื่อนร่วมทีมได้อย่างไร?**

ตอบ: คอมมิตโครงการ AZD ไปยัง Git (แต่ห้ามคอมมิตโฟลเดอร์ .azure):

```bash
# Already in .gitignore by default
.azure/        # Contains secrets and environment data
*.env          # Environment variables

# Team members then:
git clone "<your-repo>"
# Change into the cloned repository before running the remaining commands.
azd auth login
azd env new "<their-name>-dev"
azd up
```

ทุกคนจะได้รับโครงสร้างพื้นฐานแบบเดียวกันจากเทมเพลตชุดเดียวกัน

---

### คำถามเกี่ยวกับการแก้ไขปัญหา

**ถาม: "azd up" ล้มเหลวกลางคัน ฉันควรทำอย่างไร?**

ตอบ: ตรวจสอบข้อผิดพลาด แก้ไข แล้วลองอีกครั้ง:

```bash
# Capture detailed diagnostics (redact sensitive values before sharing)
azd up --debug

# Common fixes:

# 1. If quota exceeded:
azd env set AZURE_LOCATION "westus2"  # Try different region

# 2. If resource name conflict:
azd down --force --purge  # Clean slate
azd up  # Retry

# 3. If auth expired:
az login
azd auth login
azd up
```

**ปัญหาที่พบบ่อยที่สุด:** เลือกการสมัครใช้งาน Azure ไม่ถูกต้อง
```bash
az account list --output table
az account set --subscription "<correct-subscription>"
azd env set AZURE_SUBSCRIPTION_ID "<correct-subscription-id>"
```

---

**ถาม: ฉันจะปรับใช้เฉพาะการเปลี่ยนแปลงโค้ดโดยไม่จัดเตรียมทรัพยากรใหม่ได้อย่างไร?**

ตอบ: ใช้ `azd deploy` แทน `azd up`:

```bash
azd up          # First time: provision + deploy (slow)

# Make code changes...

azd deploy      # Subsequent times: deploy only (fast)
```

เปรียบเทียบความเร็ว:
- `azd up`: 10-15 นาที (จัดเตรียมโครงสร้างพื้นฐาน)
- `azd deploy`: 2-5 นาที (เฉพาะโค้ด)

---

**ถาม: ฉันสามารถปรับแต่งเทมเพลตโครงสร้างพื้นฐานได้หรือไม่?**

ตอบ: ได้! แก้ไขไฟล์ Bicep ใน `infra/`:

```bash
# After azd init
cd infra/
code main.bicep  # Edit in VS Code

# Preview changes
azd provision --preview

# Apply changes
azd provision
```

**เคล็ดลับ:** เริ่มจากสิ่งเล็กๆ ก่อน โดยเปลี่ยน SKU เป็นอย่างแรก:
```bicep
// infra/main.bicep
sku: {
  name: 'B1'  // Change to 'P1V2' for production
}
```

---

**ถาม: ฉันจะลบทุกอย่างที่ AZD สร้างขึ้นได้อย่างไร?**

ตอบ: ใช้คำสั่งเดียวเพื่อลบทรัพยากรทั้งหมด:

```bash
azd down --force --purge

# This deletes:
# - Azure resources/resource groups discovered for the selected environment
# - Supported soft-deleted resources, if purge protection allows
# Local .azure files remain; shared/external resources may remain too.
```

**เรียกใช้คำสั่งนี้ทุกครั้งเมื่อ:**
- ทดสอบเทมเพลตเสร็จแล้ว
- เปลี่ยนไปใช้โครงการอื่น
- ต้องการเริ่มต้นใหม่

**ตรวจสอบค่าใช้จ่าย:** ยืนยันการลบใน Azure และตรวจสอบทรัพยากรที่เก็บไว้หรือใช้ร่วมกัน ค่าใช้จ่ายที่เกิดขึ้นก่อนหน้านี้ยังคงมีผล

---

**ถาม: จะเกิดอะไรขึ้นหากฉันเผลอลบทรัพยากรใน Azure Portal?**

ตอบ: สถานะของ AZD อาจไม่ตรงกัน วิธีเริ่มต้นใหม่ทั้งหมด:

```bash
# 1. Delete remaining resources only if that is your intent
azd down --force --purge

# 2. Start fresh
azd up

# Alternative: Let AZD detect and fix
azd provision  # Will create missing resources
```

---

### คำถามขั้นสูง

**ถาม: ฉันสามารถใช้ AZD ในไปป์ไลน์ CI/CD ได้หรือไม่?**

ตอบ: ได้! ตัวอย่าง GitHub Actions:

```yaml
# .github/workflows/deploy.yml
name: Deploy with AZD

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Install azd
        run: curl -fsSL https://aka.ms/install-azd.sh | bash
      
      - name: Azure Login
        run: |
          azd auth login \
            --client-id ${{ secrets.AZURE_CLIENT_ID }} \
            --client-secret ${{ secrets.AZURE_CLIENT_SECRET }} \
            --tenant-id ${{ secrets.AZURE_TENANT_ID }}
      
      - name: Deploy
        env:
          AZURE_ENV_NAME: dev
          AZURE_LOCATION: ${{ vars.AZURE_LOCATION }}
          AZURE_SUBSCRIPTION_ID: ${{ vars.AZURE_SUBSCRIPTION_ID }}
        run: azd up --no-prompt
```

---

**ถาม: ฉันจะจัดการข้อมูลลับและข้อมูลที่ละเอียดอ่อนได้อย่างไร?**

ตอบ: ใช้ Key Vault โดยตรง `azd env set` จะเขียนค่าทั่วไปลงในไฟล์สภาพแวดล้อมในเครื่อง โดยจะไม่สร้าง vault กำหนดบทบาท หรือแทรกข้อมูลลับลงในแอปพลิเคชันของคุณโดยอัตโนมัติ

```bash
# Interactive: create/select a Key Vault secret and save its reference
azd env set-secret DATABASE_PASSWORD
```

คุณต้องมีสิทธิ์ที่เหมาะสมกับ vault โครงสร้างพื้นฐาน/แอปพลิเคชันของคุณยังต้องเชื่อมโยงข้อมูลลับกับส่วนที่จะนำไปใช้ และให้สิทธิ์การเข้าถึงแก่ข้อมูลประจำตัวขณะทำงาน ห้ามพิมพ์ค่าข้อมูลลับที่แก้ไขแล้วลงในบันทึก

**ห้ามคอมมิตสิ่งต่อไปนี้เด็ดขาด:**
- โฟลเดอร์ `.azure/` (มีข้อมูลสภาพแวดล้อม)
- ไฟล์ `.env` (ข้อมูลลับในเครื่อง)
- สตริงการเชื่อมต่อ

---

**ถาม: ฉันสามารถปรับใช้ไปยังหลายภูมิภาคได้หรือไม่?**

ตอบ: ได้ สร้างสภาพแวดล้อมแยกตามภูมิภาค:

```bash
# East US environment
azd env new prod-eastus
azd env set AZURE_LOCATION eastus
azd up

# West Europe environment
azd env new prod-westeurope
azd env set AZURE_LOCATION westeurope
azd up

# Each environment is independent
azd env list
```

สำหรับแอปหลายภูมิภาคอย่างแท้จริง ให้ปรับแต่งเทมเพลต Bicep เพื่อปรับใช้ไปยังหลายภูมิภาคพร้อมกัน

---

**ถาม: ฉันจะขอความช่วยเหลือได้จากที่ไหนหากติดขัด?**

1. **เอกสาร AZD:** https://learn.microsoft.com/azure/developer/azure-developer-cli/
2. **ปัญหาใน GitHub:** https://github.com/Azure/azure-dev/issues
3. **Discord:** [Azure Discord](https://discord.gg/microsoft-azure) - ช่อง #azure-developer-cli
4. **Stack Overflow:** แท็ก `azure-developer-cli`
5. **หลักสูตรนี้:** [คู่มือการแก้ไขปัญหา](../chapter-07-troubleshooting/common-issues.md)

**เคล็ดลับ:** ก่อนถาม ให้เรียกใช้:
```bash
azd show       # Shows current state
azd version    # Shows your version
```
ใส่ข้อมูลนี้ไว้ในคำถามเพื่อให้ได้รับความช่วยเหลือเร็วขึ้น

---

## 🎓 ต่อไปจะเรียนอะไร?

ตอนนี้คุณเข้าใจพื้นฐานของ AZD แล้ว เลือกเส้นทางของคุณ:

### 🎯 สำหรับผู้เริ่มต้น:
1. **ถัดไป:** [การติดตั้งและตั้งค่า](installation.md) - ติดตั้ง AZD บนเครื่องของคุณ
2. **จากนั้น:** [โครงการแรกของคุณ](first-project.md) - ปรับใช้แอปแรกของคุณ
3. **ฝึกฝน:** ทำแบบฝึกหัดทั้ง 3 ข้อในบทเรียนนี้ให้เสร็จ

### 🚀 สำหรับนักพัฒนา AI:
1. **ข้ามไปที่:** [บทที่ 2: การพัฒนาที่ให้ AI เป็นหัวใจสำคัญ](../chapter-02-ai-development/microsoft-foundry-integration.md)
2. **ปรับใช้:** ในไดเรกทอรีโครงการว่าง ให้เริ่มด้วย `azd init --template get-started-with-ai-chat .`
3. **เรียนรู้:** สร้างไปพร้อมกับการปรับใช้

### 🏗️ สำหรับนักพัฒนาที่มีประสบการณ์:
1. **ทบทวน:** [คู่มือการกำหนดค่า](../chapter-03-configuration/configuration.md) - การตั้งค่าขั้นสูง
2. **ศึกษาเพิ่มเติม:** [โครงสร้างพื้นฐานในรูปแบบโค้ด](../chapter-04-infrastructure/provisioning.md) - เจาะลึก Bicep
3. **สร้าง:** สร้างเทมเพลตแบบกำหนดเองสำหรับเทคโนโลยีที่คุณใช้

---

**การนำทางในบทเรียน:**
- **📚 หน้าหลักของหลักสูตร**: [AZD สำหรับผู้เริ่มต้น](../../README.md)
- **📖 บทปัจจุบัน**: บทที่ 1 - พื้นฐานและเริ่มต้นอย่างรวดเร็ว  
- **⬅️ ก่อนหน้า**: [ภาพรวมหลักสูตร](../../README.md#-chapter-1-foundation--quick-start)
- **➡️ ถัดไป**: [การติดตั้งและตั้งค่า](installation.md)
- **🚀 บทถัดไป**: [บทที่ 2: การพัฒนาที่ให้ AI เป็นหัวใจสำคัญ](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->