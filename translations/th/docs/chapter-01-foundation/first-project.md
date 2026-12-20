# โปรเจกต์แรกของคุณ - บทแนะนำแบบลงมือทำ

**การนำทางในบท:**
- **📚 หน้าหลักของหลักสูตร**: [AZD สำหรับผู้เริ่มต้น](../../README.md)
- **📖 บทปัจจุบัน**: บทที่ 1 - พื้นฐานและเริ่มต้นอย่างรวดเร็ว
- **⬅️ ก่อนหน้า**: [การติดตั้งและตั้งค่า](installation.md)
- **➡️ ถัดไป**: [นำแอปของคุณเองมาใช้](bring-your-own-app.md)
- **🚀 บทถัดไป**: [บทที่ 2: การพัฒนาโดยให้ AI เป็นหลัก](../chapter-02-ai-development/microsoft-foundry-integration.md)

## บทนำ

ยินดีต้อนรับสู่โปรเจกต์ Azure Developer CLI แรกของคุณ! คุณจะปรับใช้แอปจัดการรายการสิ่งที่ต้องทำ ซึ่งมีส่วนหน้า React, API Node.js และ Azure Cosmos DB เทมเพลตนี้ยังคงใช้ชื่อในอดีต `todo-nodejs-mongo`; โครงสร้างพื้นฐานปัจจุบันใช้ Cosmos DB for NoSQL ดังนั้นโปรดตรวจสอบ README ที่ดาวน์โหลดมาและ `infra/` แทนการคาดเดา API ของฐานข้อมูลจากชื่อ

> ตรวจทานโดยอ้างอิงจาก `azd 1.37.2` และเทมเพลตสาธารณะในเดือนพฤศจิกายน 2026 ตัวอย่างด้านล่างใช้ Bash; การดึงข้อมูล JSON ยังต้องใช้ `jq`ด้วย การปรับใช้บน Azure มีค่าใช้จ่าย และไม่ได้ดำเนินการระหว่างการตรวจทานนี้

> **ประกาศเกี่ยวกับเทมเพลตที่เก็บถาวร (2026-12-10):** ที่อยู่ภายนอก `todo-*` ที่เก็บ
> ที่ใช้ในคำแนะนำย้อนหลังนี้ถูกเก็บถาวรแล้วในขณะนี้ ความเข้ากันได้ของ/รันไทม์
> ไม่ได้รับการตรวจสอบด้วยการทดสอบตัวอย่างปัจจุบันของหลักสูตรนี้ หากต้องการ
> ปรับใช้ครั้งแรกโดยใช้แนวทางที่ยังได้รับการดูแล โปรดทำตาม
> [คำแนะนำการใช้งาน Flask API ในเครื่อง](../../examples/container-app/simple-flask-api/README.md).
> อย่าถือว่าคำสั่งเทมเพลตเก่าด้านล่างเป็นแนวทางที่แนะนำในปัจจุบัน

## เป้าหมายการเรียนรู้

เมื่อทำบทแนะนำนี้เสร็จ คุณจะสามารถ:
- เชี่ยวชาญเวิร์กโฟลว์การเริ่มต้นโปรเจกต์ azd โดยใช้เทมเพลต
- เข้าใจโครงสร้างโปรเจกต์และไฟล์การกำหนดค่าของ Azure Developer CLI
- ปรับใช้แอปพลิเคชันบน Azure ได้ครบถ้วน พร้อมจัดเตรียมโครงสร้างพื้นฐาน
- ใช้กลยุทธ์การอัปเดตแอปพลิเคชันและการปรับใช้ซ้ำ
- จัดการหลายสภาพแวดล้อมสำหรับการพัฒนาและการทดสอบก่อนใช้งานจริง
- ใช้แนวทางการล้างทรัพยากรและจัดการค่าใช้จ่าย

## ผลลัพธ์การเรียนรู้

เมื่อจบบทนี้ คุณจะสามารถ:
- เริ่มต้นและกำหนดค่าโปรเจกต์ azd จากเทมเพลตได้ด้วยตนเอง
- สำรวจและแก้ไขโครงสร้างโปรเจกต์ azd ได้อย่างมีประสิทธิภาพ
- ปรับใช้แอปพลิเคชันแบบฟูลสแตกบน Azure ด้วยคำสั่งเดียว
- แก้ไขปัญหาการปรับใช้และการยืนยันตัวตนที่พบบ่อย
- จัดการสภาพแวดล้อม Azure หลายรายการสำหรับขั้นตอนการปรับใช้ที่แตกต่างกัน
- ใช้เวิร์กโฟลว์การปรับใช้อย่างต่อเนื่องสำหรับการอัปเดตแอปพลิเคชัน

## เริ่มต้นใช้งาน

### รายการตรวจสอบข้อกำหนดเบื้องต้น
- ✅ ติดตั้ง Azure Developer CLI แล้ว ([คู่มือการติดตั้ง](installation.md))
- ✅ ยืนยันตัวตน AZD เรียบร้อยแล้วด้วย `azd auth login`
- ✅ ติดตั้ง Git ในระบบของคุณแล้ว
- ✅ Node.js 22 LTS (หรือเวอร์ชันที่เทมเพลตที่ดาวน์โหลดมารองรับ)
- ✅ Visual Studio Code (แนะนำ)

ก่อนดำเนินการต่อ ให้เรียกใช้ตัวตรวจสอบการตั้งค่าจากรากของที่เก็บ:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### ตรวจสอบการตั้งค่า
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### ตรวจสอบการยืนยันตัวตน Azure CLI ซึ่งเป็นทางเลือก

```bash
az account show
```

### ตรวจสอบเวอร์ชัน Node.js
```bash
node --version
```

## ขั้นตอนที่ 1: เลือกและเริ่มต้นเทมเพลต

มาเริ่มด้วยเทมเพลตแอปจัดการรายการสิ่งที่ต้องทำยอดนิยม ซึ่งมีส่วนหน้า React และส่วนหลัง API Node.js

```bash
# Browse available templates
azd template list

# Initialize the todo app template
mkdir my-first-azd-app
cd my-first-azd-app
azd init --template todo-nodejs-mongo .

# Follow the prompts:
# - Enter an environment name: "dev"
# - Choose a subscription (if you have multiple)
# - Choose a region: "East US 2" (or your preferred region)
```

### เกิดอะไรขึ้นบ้าง
- ดาวน์โหลดโค้ดเทมเพลตไปยังไดเรกทอรีในเครื่องของคุณแล้ว
- สร้างไฟล์ `azure.yaml` ที่มีคำจำกัดความของบริการ
- ตั้งค่าโค้ดโครงสร้างพื้นฐานไว้ในไดเรกทอรี `infra/` แล้ว
- สร้างการกำหนดค่าสภาพแวดล้อมแล้ว

## ขั้นตอนที่ 2: สำรวจโครงสร้างโปรเจกต์

มาดูสิ่งที่ azd สร้างให้กัน:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

คุณควรเห็นสิ่งต่อไปนี้:
```
my-first-azd-app/
├── .azure/
│   ├── config.json              # Selected local environment
│   └── dev/                     # Environment-specific files
├── .devcontainer/               # Development container config
├── .github/workflows/           # GitHub Actions CI/CD
├── .vscode/                     # VS Code settings
├── infra/                       # Infrastructure as code (Bicep)
│   ├── main.bicep              # Main infrastructure template
│   ├── main.parameters.json     # Parameters for deployment
│   └── app/                    # Application infrastructure modules
├── src/
│   ├── api/                    # Node.js backend API
│   │   ├── src/               # API source code
│   │   └── package.json       # Node.js dependencies
│   └── web/                   # React frontend
│       ├── src/               # React source code
│       └── package.json       # React dependencies
├── azure.yaml                  # azd project configuration
└── README.md                   # Project documentation
```

### ไฟล์สำคัญที่ควรทำความเข้าใจ

**azure.yaml** - หัวใจสำคัญของโปรเจกต์ azd ของคุณ:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - คำจำกัดความโครงสร้างพื้นฐาน:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## ขั้นตอนที่ 3: ปรับแต่งโปรเจกต์ (ไม่บังคับ)

ก่อนปรับใช้ คุณสามารถปรับแต่งแอปพลิเคชันได้:

### แก้ไขส่วนหน้า
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

เปลี่ยนแปลงง่าย ๆ:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### กำหนดค่าตัวแปรสภาพแวดล้อม
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

ค่าที่กำหนดเองทั้งสองค่านี้แสดงให้เห็นเพียงการจัดเก็บในเครื่องเท่านั้น เทมเพลตมาตรฐานไม่ได้ใช้ `WEBSITE_TITLE` หรือ `API_VERSION`ดังนั้นจึงไม่ทำให้แอปเปลี่ยนแปลง การแก้ไขซอร์สโค้ดที่ระบุไว้ข้างต้นต่างหากที่เปลี่ยนชื่อเรื่องที่แสดง

## ขั้นตอนที่ 4: ปรับใช้บน Azure

ถึงช่วงที่น่าตื่นเต้นแล้ว - ปรับใช้ทุกอย่างบน Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### ระหว่างการปรับใช้เกิดอะไรขึ้นบ้าง

เวิร์กโฟลว์จะจัดเตรียมโครงสร้างพื้นฐานและรวมแพ็กเกจ/เพื่อปรับใช้โค้ด คุณสามารถปรับแต่งลำดับการทำงานได้ผ่าน `workflows.up` ใน `azure.yaml`; เทมเพลตนี้กำหนดให้จัดเตรียมก่อนแล้วจึงปรับใช้ อย่าคิดว่าลำดับขั้นตอนจะเหมือนกันสำหรับทุกเทมเพลต

### ผลลัพธ์ที่คาดหวัง
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## ขั้นตอนที่ 5: ทดสอบแอปพลิเคชัน

### เข้าถึงแอปพลิเคชันของคุณ
คลิก URL ที่แสดงในผลลัพธ์การปรับใช้ หรือเรียกดูได้ทุกเมื่อ:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### ทดสอบแอป Todo
1. **เพิ่มรายการสิ่งที่ต้องทำ** - คลิก "Add Todo" แล้วป้อนงาน
2. **ทำเครื่องหมายว่าเสร็จแล้ว** - ทำเครื่องหมายรายการที่เสร็จแล้ว
3. **ลบรายการ** - ลบรายการที่ไม่ต้องการแล้ว

### ตรวจสอบแอปพลิเคชันของคุณ
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ ตรวจสอบการปรับใช้

ก่อนดำเนินการต่อ ให้ตรวจสอบรายการสั้น ๆ นี้เพื่อยืนยันว่าทุกอย่างใช้งานได้จริง—อย่าคิดว่า "ปรับใช้สำเร็จ" หมายถึง "แอปทำงานได้"

```bash
# 1. Confirm the endpoint exists and is reachable
azd show

# 2. Smoke-test the endpoint (expects HTTP 200)
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
curl --fail --show-error --location "$WEB_URL"

# 3. Test the API's actual list route (the template has no /health route)
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail --show-error "$API_URL/lists"
```

**การปรับใช้ได้รับการตรวจสอบแล้วเมื่อ:**
- ✅ `azd show` แสดง URL ปลายทางที่เข้าถึงได้
- ✅ URL เปิดในเบราว์เซอร์ได้โดยไม่มีข้อผิดพลาด
- ✅ ฟีเจอร์หลักทำงานได้ (เพิ่ม/ทำให้เสร็จ/ลบรายการสิ่งที่ต้องทำ)
- ✅ `azd monitor --logs` แสดงคำขอที่เข้ามาโดยไม่มีข้อผิดพลาดที่ไม่คาดคิด

หากการตรวจสอบข้อใดไม่ผ่าน ให้ไปที่ [บทที่ 7: การแก้ไขปัญหา](../chapter-07-troubleshooting/README.md).

## ขั้นตอนที่ 6: เปลี่ยนแปลงและปรับใช้ซ้ำ

มาลองเปลี่ยนแปลงและดูว่าการอัปเดตทำได้ง่ายเพียงใด:

### แก้ไข API
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

เพิ่มส่วนหัวการตอบกลับที่กำหนดเอง:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### ปรับใช้เฉพาะการเปลี่ยนแปลงโค้ด
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## ขั้นตอนที่ 7: จัดการหลายสภาพแวดล้อม

สร้างสภาพแวดล้อม staging เพื่อทดสอบการเปลี่ยนแปลงก่อนใช้งานจริง:

```bash
# Create a new staging environment
azd env new staging

# Deploy to staging
azd up

# Switch back to dev environment
azd env select dev

# List all environments
azd env list
```

### เปรียบเทียบสภาพแวดล้อม
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## ขั้นตอนที่ 8: ล้างทรัพยากร

เมื่อทดลองเสร็จแล้ว ให้ล้างทรัพยากรเพื่อหลีกเลี่ยงค่าใช้จ่ายต่อเนื่อง:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## แอปแบบดั้งเดิมกับแอปที่ขับเคลื่อนด้วย AI: เวิร์กโฟลว์เดียวกัน

คุณเพิ่งปรับใช้เว็บแอปพลิเคชันแบบดั้งเดิม แล้วถ้าคุณต้องการปรับใช้แอปที่ขับเคลื่อนด้วย AI แทนล่ะ—เช่น แอปแชตที่ใช้ Microsoft Foundry Models อยู่เบื้องหลัง

ข่าวดีคือ **เวิร์กโฟลว์เหมือนกันทุกประการ.**

| ขั้นตอน | แอป Todo แบบดั้งเดิม | แอปแชต AI |
|------|-----------------|-------------|
| เริ่มต้น (ไดเรกทอรีว่าง) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| ยืนยันตัวตน | `azd auth login` | `azd auth login` |
| ปรับใช้ | `azd up` | `azd up` |
| ตรวจสอบ | `azd monitor` | `azd monitor` |
| ล้างข้อมูล | `azd down --force --purge` | `azd down --force --purge` |

คำสั่งตลอดวงจรการทำงานเหมือนกัน แต่ข้อกำหนดเบื้องต้นต่างกัน เทมเพลต AI อาจต้องมีสิทธิ์เข้าถึงโมเดล โควตาตามภูมิภาค การนำเข้าข้อมูล และการกำหนดค่าเพิ่มเติม โปรดอ่าน README ก่อนปรับใช้; `azd up` ไม่สามารถจัดหาสิทธิ์หรือโควตาที่ขาดหายไปได้

นี่คือหลักการสำคัญของ azd: **เวิร์กโฟลว์เดียว รองรับทุกประเภทงาน.** ทักษะที่คุณฝึกในบทแนะนำนี้—การเริ่มต้น การปรับใช้ การตรวจสอบ การปรับใช้ซ้ำ และการล้างทรัพยากร—ใช้กับแอปพลิเคชันและเอเจนต์ AI ได้เช่นกัน

---

## สิ่งที่คุณได้เรียนรู้

ยินดีด้วย! คุณทำสิ่งต่อไปนี้สำเร็จแล้ว:
- ✅ เริ่มต้นโปรเจกต์ azd จากเทมเพลต
- ✅ สำรวจโครงสร้างโปรเจกต์และไฟล์สำคัญ
- ✅ ปรับใช้แอปพลิเคชันแบบฟูลสแตกบน Azure
- ✅ เปลี่ยนแปลงโค้ดและปรับใช้ซ้ำ
- ✅ จัดการหลายสภาพแวดล้อม
- ✅ ล้างทรัพยากร

## 🎯 แบบฝึกหัดตรวจสอบทักษะ

### แบบฝึกหัดที่ 1: ปรับใช้เทมเพลตอื่น (15 นาที)
**เป้าหมาย**: แสดงความเชี่ยวชาญใน azd init และเวิร์กโฟลว์การปรับใช้

```bash
# Try Python + MongoDB stack
mkdir todo-python && cd todo-python
azd init --template todo-python-mongo .
azd up

# Verify deployment
azd show
curl --fail "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Clean up
azd down --force --purge
```

**เกณฑ์ความสำเร็จ:**
- [ ] ปรับใช้แอปพลิเคชันได้โดยไม่มีข้อผิดพลาด
- [ ] เข้าถึง URL ของแอปพลิเคชันในเบราว์เซอร์ได้
- [ ] แอปพลิเคชันทำงานได้อย่างถูกต้อง (เพิ่ม/ลบรายการสิ่งที่ต้องทำ)
- [ ] ล้างทรัพยากรทั้งหมดเรียบร้อยแล้ว

### แบบฝึกหัดที่ 2: ปรับแต่งการกำหนดค่า (20 นาที)
**เป้าหมาย**: ฝึกจัดเก็บค่าในสภาพแวดล้อมภายในเครื่อง โดยไม่เข้าใจผิดว่าเป็นการกำหนดค่ารันไทม์

```bash
# Return to your original my-first-azd-app directory first

# Create custom environment
azd env new custom-config

# Set custom variables
azd env set APP_TITLE "My Custom Todo App"
azd env set API_VERSION "2.0.0"
azd env set ENABLE_DEBUG "true"

# Verify variables
azd env get-values | grep APP_TITLE

# Check one value exactly; expected: My Custom Todo App
azd env get-value APP_TITLE
```

**เกณฑ์ความสำเร็จ:**
- [ ] สร้างสภาพแวดล้อมที่กำหนดเองเรียบร้อยแล้ว
- [ ] ตั้งค่าและเรียกดูตัวแปรสภาพแวดล้อมได้
- [ ] `azd env get-value APP_TITLE` แสดงผล `My Custom Todo App`
- [ ] อธิบายได้ว่าเหตุใดค่าเหล่านี้จึงไม่เปลี่ยนแอปมาตรฐาน เว้นแต่โค้ด/หรือโครงสร้างพื้นฐานจะนำค่าเหล่านั้นไปใช้

### แบบฝึกหัดที่ 3: เวิร์กโฟลว์หลายสภาพแวดล้อม (25 นาที)
**เป้าหมาย**: เชี่ยวชาญการจัดการสภาพแวดล้อมและกลยุทธ์การปรับใช้

```bash
# Create dev environment
azd env new dev-$(whoami)
azd env set ENVIRONMENT_TYPE dev
azd env set LOG_LEVEL debug
azd up

# Note dev URL
DEV_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Dev: $DEV_URL"

# Create staging environment
azd env new staging-$(whoami)
azd env set ENVIRONMENT_TYPE staging
azd env set LOG_LEVEL info
azd up

# Note staging URL
STAGING_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Staging: $STAGING_URL"

# Compare environments
azd env list

# Test both environments
curl --fail "$DEV_URL"
curl --fail "$STAGING_URL"

# Clean up both
azd env select dev-$(whoami) && azd down --force --purge
azd env select staging-$(whoami) && azd down --force --purge
```

**เกณฑ์ความสำเร็จ:**
- [ ] สร้างสภาพแวดล้อมสองรายการโดยมีการกำหนดค่าต่างกัน
- [ ] ปรับใช้ทั้งสองสภาพแวดล้อมเรียบร้อยแล้ว
- [ ] สลับระหว่างสภาพแวดล้อมได้โดยใช้ `azd env select`
- [ ] ตัวแปรสภาพแวดล้อมแตกต่างกันในแต่ละสภาพแวดล้อม
- [ ] ล้างทรัพยากรของทั้งสองสภาพแวดล้อมเรียบร้อยแล้ว

## 📊 ความคืบหน้าของคุณ

**เวลาที่ใช้**: ~60-90 นาที  
**ทักษะที่ได้รับ**:
- ✅ เริ่มต้นโปรเจกต์จากเทมเพลต
- ✅ จัดเตรียมทรัพยากร Azure
- ✅ เวิร์กโฟลว์การปรับใช้แอปพลิเคชัน
- ✅ การจัดการสภาพแวดล้อม
- ✅ การจัดการการกำหนดค่า
- ✅ การล้างทรัพยากรและการจัดการค่าใช้จ่าย

**ระดับถัดไป**: คุณพร้อมแล้วสำหรับ [คู่มือการกำหนดค่า](../chapter-03-configuration/configuration.md) เพื่อเรียนรู้รูปแบบการกำหนดค่าขั้นสูง!

## การแก้ไขปัญหาทั่วไป

### ข้อผิดพลาดในการยืนยันตัวตน
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### การปรับใช้ล้มเหลว
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### ชื่อทรัพยากรซ้ำกัน
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### พอร์ต/ปัญหาเครือข่าย
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## ขั้นตอนถัดไป

เมื่อจบโปรเจกต์แรกแล้ว ลองสำรวจหัวข้อขั้นสูงเหล่านี้:

### 1. ปรับแต่งโครงสร้างพื้นฐาน
- [โครงสร้างพื้นฐานในรูปแบบโค้ด](../chapter-04-infrastructure/provisioning.md)
- [เพิ่มโครงสร้างพื้นฐานของฐานข้อมูล](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. ตั้งค่า CI/CD
- [คู่มือการปรับใช้](../chapter-04-infrastructure/deployment-guide.md) - เวิร์กโฟลว์ CI/CD อย่างครบถ้วน
- [เอกสารประกอบ Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - การกำหนดค่าไปป์ไลน์

### 3. แนวทางปฏิบัติที่ดีที่สุดสำหรับระบบจริง
- [คู่มือการปรับใช้](../chapter-04-infrastructure/deployment-guide.md) - ความปลอดภัย ประสิทธิภาพ และการตรวจสอบ

### 4. สำรวจเทมเพลตเพิ่มเติม
```bash
# Browse templates by category
azd template list --filter web
azd template list --filter api
azd template list --filter database

# Try different technology stacks
# Choose ONE in a new empty directory, not all three in the same project
azd init --template todo-python-mongo .
# azd init --template todo-csharp-sql .
# azd init --template todo-java-mongo .
```

## แหล่งข้อมูลเพิ่มเติม

### สื่อการเรียนรู้
- [เอกสารประกอบ Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [ศูนย์สถาปัตยกรรม Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [กรอบการทำงาน Well-Architected ของ Azure](https://learn.microsoft.com/en-us/azure/well-architected/)

### ชุมชนและการสนับสนุน
- [GitHub ของ Azure Developer CLI](https://github.com/Azure/azure-dev)
- [ชุมชนนักพัฒนา Azure](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### เทมเพลตและตัวอย่าง
- [แกลเลอรีเทมเพลตอย่างเป็นทางการ](https://azure.github.io/awesome-azd/)
- [ผลงานเทมเพลตจากชุมชน](https://github.com/Azure/awesome-azd)
- [ซอร์สของเทมเพลต Todo](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**ยินดีด้วยที่ทำโปรเจกต์ azd แรกเสร็จสมบูรณ์!** ตอนนี้คุณพร้อมสร้างและปรับใช้แอปพลิเคชันที่ยอดเยี่ยมบน Azure ได้อย่างมั่นใจแล้ว

---

**การนำทางในบท:**
- **📚 หน้าหลักของหลักสูตร**: [AZD สำหรับผู้เริ่มต้น](../../README.md)
- **📖 บทปัจจุบัน**: บทที่ 1 - พื้นฐานและเริ่มต้นอย่างรวดเร็ว
- **⬅️ ก่อนหน้า**: [การติดตั้งและตั้งค่า](installation.md)
- **➡️ ถัดไป**: [นำแอปของคุณเองมาใช้](bring-your-own-app.md)
- **🚀 บทถัดไป**: [บทที่ 2: การพัฒนาโดยให้ AI เป็นหลัก](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->