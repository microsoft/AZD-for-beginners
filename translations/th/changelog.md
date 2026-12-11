# บันทึกการเปลี่ยนแปลง - AZD สำหรับผู้เริ่มต้น

## บทนำ

บันทึกการเปลี่ยนแปลงนี้รวบรวมการเปลี่ยนแปลง การอัปเดต และการปรับปรุงที่สำคัญทั้งหมดของคลัง AZD สำหรับผู้เริ่มต้น เราปฏิบัติตามหลักการกำหนดเวอร์ชันเชิงความหมาย และจัดทำบันทึกนี้เพื่อช่วยให้ผู้ใช้เข้าใจสิ่งที่เปลี่ยนแปลงระหว่างเวอร์ชันต่าง ๆ

## เป้าหมายการเรียนรู้

เมื่ออ่านบันทึกการเปลี่ยนแปลงนี้ คุณจะ:
- ทราบข่าวเกี่ยวกับฟีเจอร์ใหม่และเนื้อหาที่เพิ่มเข้ามา
- เข้าใจการปรับปรุงที่ทำกับเอกสารที่มีอยู่
- ติดตามการแก้ไขข้อบกพร่องและการแก้ไขต่าง ๆ เพื่อให้มั่นใจว่าข้อมูลถูกต้อง
- ติดตามพัฒนาการของสื่อการเรียนรู้เมื่อเวลาผ่านไป

## ผลลัพธ์การเรียนรู้

หลังจากอ่านรายการในบันทึกการเปลี่ยนแปลงแล้ว คุณจะสามารถ:
- ระบุเนื้อหาและแหล่งข้อมูลใหม่ที่มีให้เรียนรู้
- เข้าใจว่ามีการอัปเดตหรือปรับปรุงส่วนใดบ้าง
- วางแผนเส้นทางการเรียนรู้โดยอิงจากสื่อการเรียนรู้ล่าสุด
- ให้ข้อเสนอแนะและคำแนะนำสำหรับการปรับปรุงในอนาคต

## ประวัติเวอร์ชัน

### [v3.25.0] - 2026-11-09

#### ส่วนขยาย Microsoft Foundry 1.0 พร้อมใช้งานทั่วไปแล้ว

ชุด `microsoft.foundry` 1.0 **พร้อมใช้งานและเปิดให้ใช้งานทั่วไปแล้ว** ตามที่ประกาศเมื่อ [5 พฤศจิกายน 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/) ขณะนี้หลักสูตรสอนเวิร์กโฟลว์ GA ที่เผยแพร่แล้ว ไม่ใช่รุ่นที่จะเผยแพร่ในอนาคต เริ่มต้นใช้งานด้วย AZD **1.37.0 ขึ้นไป** และ `azd ext install microsoft.foundry`.

#### สิ่งที่มีในการอัปเดตหลักสูตรนี้
- คำแนะนำภาษาอังกฤษใช้ชุด GA เป็นแนวทางการติดตั้งเริ่มต้น และอธิบายส่วนขยายหลักทั้งเจ็ดรายการซึ่งกำหนดเวอร์ชันแยกกันอย่างอิสระ
- [คำแนะนำการใช้งานเอเจนต์ที่โฮสต์](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) ครอบคลุมตัวอย่าง Responses API ของ Python Agent Framework จากต้นทาง, uv เวอร์ชันปัจจุบัน, Python 3.13 ขึ้นไป, การเลือกโปรเจกต์ใหม่/ที่มีอยู่, การใช้โมเดลซ้ำ และการตรวจสอบ `azure.yaml`
- เวิร์กโฟลว์จากเครื่องไปยังคลาวด์ครอบคลุมการทดสอบด้วย Agent Inspector, ค่าใช้จ่ายในการเรียกใช้โมเดลที่ Azure รองรับ, การบิลด์โค้ดจากระยะไกล, การเรียกใช้ที่นำไปใช้งานแล้ว, การติดตามบนคลาวด์, การแสดงตัวอย่างการนำไปใช้งาน, บันทึก และการวินิจฉัย
- คำแนะนำการประเมินผลแยกต่างหากครอบคลุมการสร้างและตรวจสอบชุดข้อมูล/เกณฑ์การให้คะแนน การกำหนดค่าการประเมินผลที่มีชื่อ การลงทะเบียนแอสเซ็ต และการตรวจสอบผลลัพธ์ คำแนะนำการประเมินผล/การปรับให้เหมาะสมเวอร์ชันเก่ายังคงเป็นประวัติการย้ายข้อมูล ไม่ใช่เกณฑ์อ้างอิงของรุ่นปัจจุบัน
- คำแนะนำ Foundry CI/CD ประกอบด้วยการติดตั้งส่วนขยายบน runner การนำไปใช้งานที่ผ่านการยืนยันตัวตน แอสเซ็ต/การเข้าถึงสำหรับการประเมินผล และเกตควบคุมคุณภาพที่ระบุไว้อย่างชัดเจน
- คำแนะนำการล้างข้อมูลแยกความแตกต่างระหว่างโปรเจกต์ Foundry ที่สร้างใหม่กับโปรเจกต์ที่นำกลับมาใช้ เวิร์กช็อปลิงก์ไปยังแบบฝึกหัด GA แยกต่างหาก โดยไม่แทนที่การทดสอบเฉพาะตัวอย่าง
- การนำทางหลักสูตร วัตถุประสงค์การเรียนรู้ ข้อกำหนดเบื้องต้นในการตั้งค่า แผ่นสรุป คำถามที่พบบ่อย และคู่มือการเรียน สอดคล้องกับเวิร์กโฟลว์ GA ไม่มีการแก้ไขคำแปลที่สร้างขึ้นโดยอัตโนมัติด้วยตนเอง

#### ขอบเขตการตรวจสอบ
- อ้างอิงจากประกาศ GA คำแนะนำ Microsoft Learn ที่ลิงก์ไว้ และการกำหนดค่าตัวอย่างจากต้นทาง ไม่มีการจัดเตรียมทรัพยากร Azure แบบสด การนำไปใช้งาน การเรียกใช้โมเดล หรือการประเมินผล
- การที่ชุดนี้เป็น GA ไม่ได้หมายความว่าทุกฟีเจอร์เสริม ส่วนขยายอิสระ หรือ SDK จะเป็น GA ด้วย และไม่ได้รับรองว่าตัวอย่างพร้อมใช้งานในระบบจริง

### [v3.24.0]- 2026-11-04

#### แก้ไขแล้ว
- ซ่อมแซมการนำทางหลักสูตรภาษาอังกฤษ เส้นทางของหน้าที่ถูกย้าย ลิงก์จุดยึดที่ขาดหาย และการอ้างอิงภายนอกที่ล้าสมัย รวมถึงลิงก์ไปยังคู่มือ AI สำหรับระบบจริงในบทที่ 2
- ตรวจสอบคำแนะนำปัจจุบันเทียบกับ AZD 1.37.2, agents 1.0.0-beta.23 และ evaluations 1.0.0-beta.2 ที่เผยแพร่แล้ว พร้อมบันทึกเวิร์กโฟลว์ `azd ai eval` แยกต่างหากและการย้ายการกำหนดค่าการปรับให้เหมาะสม
- แก้ไขแฟล็ก CLI ที่ไม่รองรับ ขอบเขตการตรวจสอบสิทธิ์ คำแนะนำเกี่ยวกับสภาพแวดล้อม/ข้อมูลลับแบบข้อความธรรมดา การอัปเดตโครงสร้างพื้นฐาน การกำหนดค่าโมเดล และตัวอย่างการกู้คืนที่ทำลายข้อมูล
- ปรับปรุงเวิร์กช็อปให้สอดคล้องกับตัวอย่าง AI Agents ปัจจุบัน รวมถึง hooks จริง อินพุตการกำหนดค่า การทดสอบการประเมินผล จุดเริ่มต้นการทดสอบเชิงรุก และการสังเกตการณ์
- แก้ไขคำกล่าวอ้างเกี่ยวกับการนำตัวอย่างไปใช้งาน และซ่อมแซมปัญหาที่เกี่ยวข้องกับแอปพลิเคชัน/โครงสร้างพื้นฐาน/การกำหนดค่า เนื้อหาสถาปัตยกรรมค้าปลีกระบุไว้อย่างชัดเจนว่าแตกต่างจากแอปพลิเคชันที่ทำงานได้สมบูรณ์
- กู้คืนเมทริกซ์ภาษาของ CodeQL เลือกใช้ Node.js 24 ที่รองรับสำหรับ dev container และปรับให้ตัวตรวจสอบการตั้งค่ารายงานคำสั่งเวอร์ชันที่ล้มเหลว

#### เพิ่มแล้ว
- ตัวตรวจสอบลิงก์/จุดยึดแบบออฟไลน์สำหรับภาษาอังกฤษเท่านั้น การทดสอบการถดถอย และเวิร์กโฟลว์เอกสารที่บิลด์เวิร์กช็อปในโหมดเข้มงวดด้วย ไม่รวมคำแปลที่สร้างขึ้นและรูปภาพที่แปลแล้ว

#### ขอบเขตการตรวจสอบความถูกต้อง
- การตรวจสอบซอร์ส ไวยากรณ์ การกำหนดค่า ลักษณะการทำงานในเครื่อง และลิงก์เครือข่าย ไม่ได้ยืนยันว่า Azure แบบสดจะนำไปใช้งานได้ มีโควตา RBAC โมเดลพร้อมใช้งานในภูมิภาค การเรียกเก็บเงิน การปฏิบัติตามข้อกำหนดด้านความปลอดภัย หรือความพร้อมสำหรับระบบจริง
- รายการเก่าด้านล่างเป็นบันทึกทางประวัติศาสตร์ ไม่ใช่คำสั่งหรือคำแนะนำการเผยแพร่รุ่นปัจจุบัน

### [v3.23.0] - 2026-07-13

#### ปรับปรุง AZD 1.27.1: อัปเดตเวอร์ชันให้เป็นปัจจุบัน
**เวอร์ชันนี้ตรวจสอบหลักสูตรอีกครั้งเทียบกับ `azd` `1.27.1` (กรกฎาคม 2026 ซึ่งเป็นรุ่นเสถียรล่าสุด) และส่วนขยาย AI agent รุ่นพรีวิวปัจจุบัน `azure.ai.agents` `1.0.0-beta.5` โดยอัปเดตแบนเนอร์ "ตรวจสอบเทียบกับ" ทั้งหมดให้เป็นปัจจุบัน หลังการเผยแพร่รุ่น 1.26.0, 1.27.0 และ 1.27.1**

#### เปลี่ยนแปลงแล้ว
- **✅ อัปเดตเกณฑ์พื้นฐานการตรวจสอบความถูกต้อง** จาก `azd 1.25.6` (มิถุนายน 2026) เป็น `azd 1.27.1` (กรกฎาคม 2026) ใน README หลัก, README ของทุกบท, บทเรียน dev-container ในบทที่ 1 (รวมตัวอย่างที่ตรึงเวอร์ชันไว้), บทเรียน custom-templates ในบทที่ 4, บทเรียน multi-agent ในบทที่ 5 และเอกสารเวิร์กช็อป
- **🤖 ปรับปรุงเกณฑ์พื้นฐานของบทที่ 2** จาก `azd 1.23.12` (มีนาคม 2026) เป็น `azd 1.27.1` ใน `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md` และ `microsoft-foundry-integration.md` พร้อมอัปเดตวันที่ในหมายเหตุการตรวจสอบเป็น 2026-07-13
- **🧩 อัปเดตส่วนขยาย AI agent** จาก `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` เป็นรุ่น `1.0.0-beta.5` ปัจจุบันใน README ของบทที่ 2 และ `agents.md`
- **🧪 ตัวอย่างการตรวจสอบเวิร์กช็อป** (เอาต์พุต `azd version`) อัปเดตเป็น `1.27.1`

#### หมายเหตุเกี่ยวกับรุ่น azd ที่เกี่ยวข้อง (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** รองรับ Go สำหรับ Azure Functions บน Flex Consumption, ตัวกรองการสมัครใช้งานต่อผู้เช่า `azd config sub-filter`, ชุดส่วนขยายแบบรวมในตัว (`azd x pack --bundle`) และ `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** กำหนดโมเดลโปรเจกต์/เอเจนต์ Azure AI Foundry ได้โดยตรงใน `azure.yaml` (เริ่มต้นโดยไม่ใช้ Bicep/Terraform), รองรับการนำคอนเทนเนอร์ไปใช้งานสำหรับ App Service (`host: appservice` + `language: docker`), `-s/--source` โดยตรงสำหรับคำสั่ง `azd extension` และ `azd tool uninstall`
- **1.27.1 (2026-07-09):** แฟล็ก `--no-dependencies` สำหรับ `azd extension install`, ไม่นำโมเดลที่เลิกใช้แล้วมาแสดงในแค็ตตาล็อก/พรอมต์โควตาเป็นค่าเริ่มต้น และแก้ไขข้อบกพร่องหลายรายการ

#### ไฟล์ที่อัปเดต
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md`
- `docs/chapter-01-foundation/dev-containers.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/custom-templates.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

### [v3.22.0] - 2026-06-16

#### เติมเต็มช่องว่างสำหรับผู้เริ่มต้น #2: การเขียนเทมเพลต, Dev Containers, Pulumi, Azure DevOps, Service Principals และอื่น ๆ
**เวอร์ชันนี้ปิดช่องว่างระดับกลางที่เหลืออยู่ซึ่งพบจากการวิเคราะห์ azd-coverage ได้แก่ วิธีเขียนและเผยแพร่เทมเพลตของคุณเอง สภาพแวดล้อม dev-container/Codespaces ที่สร้างซ้ำได้ ผู้ให้บริการโครงสร้างพื้นฐาน Pulumi คำแนะนำ CI/CD สำหรับ Azure DevOps การตรวจสอบสิทธิ์ด้วย service principal คำแนะนำในการเลือกโฮสต์ (AKS/Spring Apps) คำอธิบาย `azd restore`/`azd package` การจัดการข้อผิดพลาดของ hook และแนวปฏิบัติสำหรับทีม/สภาพแวดล้อมที่ใช้ร่วมกัน**

#### เพิ่มแล้ว
- **🧱 บทเรียนใหม่ในบทที่ 4** `docs/chapter-04-infrastructure/custom-templates.md` — การเขียนเทมเพลต azd ของคุณเอง: โครงสร้างที่จำเป็น (`azure.yaml`, `infra/`, `src/`), ฟิลด์ `metadata.template`, การกำหนดพารามิเตอร์โครงสร้างพื้นฐานด้วยโทเค็นทรัพยากร `uniqueString()` และแท็ก `azd-env-name`, การทดสอบในเครื่องด้วย `azd init --template <local-path>`, การเผยแพร่ไปยัง GitHub และการส่งไปยังแกลเลอรี Awesome AZD
- **📦 บทเรียนใหม่ในบทที่ 1** `docs/chapter-01-foundation/dev-containers.md` — สภาพแวดล้อม azd ที่สร้างซ้ำได้ด้วย Dev Containers และ GitHub Codespaces: `.devcontainer/devcontainer.json` แบบมินิมัลที่ใช้ฟีเจอร์ทางการ `ghcr.io/azure/azure-dev/azd`, ฟีเจอร์เฉพาะภาษา, `docker-in-docker` สำหรับโฮสต์คอนเทนเนอร์ และ `azd auth login --use-device-code` สำหรับการลงชื่อเข้าใช้จากระยะไกล
- **🧩 ส่วน Pulumi กับ azd** ใน `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, โครงสร้างโฟลเดอร์ Pulumi, การแมปสแต็กกับสภาพแวดล้อม azd, เอาต์พุต/การติดแท็กที่จำเป็น และเวิร์กโฟลว์ `azd up` / `azd down` แบบเดียวกัน
- **🎯 คำแนะนำการเลือกโฮสต์** ใน `docs/chapter-04-infrastructure/provisioning.md` — การเปรียบเทียบ `appservice`, `staticwebapp`, `function`, `containerapp`, `aks` และ `springapp` ที่เข้าใจง่ายสำหรับผู้เริ่มต้น พร้อมคำแนะนำว่าเมื่อใดควรเลือก AKS หรือ Azure Spring Apps
- **🛠️ คำแนะนำ CI/CD สำหรับ Azure DevOps** ใน `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, การเชื่อมต่อบริการด้วยการรวมข้อมูลระบุตัวตนของเวิร์กโหลด (OIDC), `azure-dev.yml` ที่สร้างขึ้น และการตั้งค่ากลุ่มตัวแปร
- **🔑 Service Principal (รูปแบบที่ 4)** เพิ่มใน `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, `azd auth login` แบบไม่โต้ตอบโดยใช้ client secret เทียบกับข้อมูลประจำตัวแบบ federated/OIDC กรณีที่ควรใช้ และการจัดเก็บข้อมูลประจำตัวอย่างปลอดภัย
- **🪝 หัวข้อย่อยการจัดการข้อผิดพลาดของ hook** ใน `docs/chapter-04-infrastructure/deployment-guide.md` — รหัสออกและ `set -e`, `continueOnError`, การทดสอบ hook แยกเดี่ยวด้วย `azd hooks run`, เชลล์เฉพาะระบบปฏิบัติการ และ `--debug`
- **👥 ส่วนทีม / สภาพแวดล้อมที่ใช้ร่วมกัน** ใน `docs/chapter-03-configuration/configuration.md` — สิ่งที่อยู่ใน `.azure/`, สิ่งที่ควรใส่ใน gitignore, สภาพแวดล้อมสำหรับนักพัฒนาแต่ละคน, `azd env list`/`select` และการกำหนดค่าสภาพแวดล้อมใน CI/CD
- **🧰 คำอธิบาย `azd restore` และ `azd package` ที่ขยายเพิ่มเติม** ใน `resources/cheat-sheet.md` — การกู้คืนการพึ่งพาและการบิลด์อาร์ติแฟกต์ที่พร้อมนำไปใช้งานโดยไม่ต้องนำไปใช้งานจริง

#### เปลี่ยนแปลงแล้ว
- **🧭 อัปเดตตารางบทเรียนในบทที่ 4** เพื่อเพิ่มบทเรียนใหม่ "การเขียนเทมเพลตของคุณเอง" (บทเรียนที่ 3)
- **🧭 อัปเดตตารางบทเรียนในบทที่ 1** เพื่อเพิ่มบทเรียนใหม่ "Dev Containers และ Codespaces" (บทเรียนที่ 5); เชื่อมโยงส่วนท้ายหน้าสำหรับการนำทางระหว่าง `bring-your-own-app.md` และ `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### เติมเต็มช่องว่างสำหรับผู้เริ่มต้น: บทเรียน Multi-Agent แบบลงมือทำ, "นำแอปของคุณมาเอง", Terraform และคำแนะนำ CI/CD
**เวอร์ชันนี้ปิดช่องว่างสำคัญที่สุดของคู่มือสำหรับผู้เริ่มต้นฉบับสมบูรณ์ ด้วยการเพิ่มบทเรียนแบบลงมือทำใหม่สองบท (คำแนะนำ multi-agent ที่นำไปใช้งานได้ และการเพิ่ม azd ลงในแอปที่มีอยู่) บทนำ hooks ที่เข้าใจง่ายสำหรับผู้เริ่มต้น ส่วน Terraform กับ azd คำแนะนำไปป์ไลน์ GitHub Actions ทีละขั้นตอน คำอธิบายส่วนขยายพรีวิวใหม่ และรายการตรวจสอบการยืนยันการนำไปใช้งานที่ระบุไว้อย่างชัดเจน**

#### เพิ่มแล้ว
- **🤝 บทเรียนใหม่ในบทที่ 5** `docs/chapter-05-multi-agent/multi-agent-basics.md` — คำแนะนำแบบลงมือทำเต็มรูปแบบที่นำไปใช้งานได้สำหรับเอเจนต์สองตัว (orchestrator + specialist) โดยใช้เทมเพลตจริง (`contoso-creative-writer`) ครอบคลุมกรณีที่ควรใช้ multi-agent เวิร์กโฟลว์ `azd up` การทำความเข้าใจทรัพยากรที่นำไปใช้งาน การติดตามข้ามเอเจนต์ การปรับแต่ง และการล้างข้อมูล
- **📦 บทเรียนใหม่ในบทที่ 1** `docs/chapter-01-foundation/bring-your-own-app.md` — วิธีเพิ่ม azd ลงในโปรเจกต์ที่มีอยู่ด้วย `azd init` ("ใช้โค้ดในไดเรกทอรีปัจจุบัน") ทำความเข้าใจ `azure.yaml` และ `infra/`, `azd infra generate`, การตรวจหาโฮสต์ และการนำไปใช้งานด้วย `azd up`
- **🌐 เพิ่มส่วน Terraform กับ azd** ใน `docs/chapter-04-infrastructure/provisioning.md` — การกำหนดค่า `infra.provider: terraform`, โครงสร้างโฟลเดอร์ `.tf`, เอาต์พุต `AZURE_*` และการติดแท็ก `azd-env-name` ที่จำเป็น ตลอดจนเวิร์กโฟลว์ `azd up` / `azd down` แบบเดียวกัน (ปิดช่องว่างที่อ้างว่ารองรับ Terraform แต่แสดงเฉพาะ Bicep)
- **⚙️ คู่มือ GitHub Actions ทีละขั้นตอน** ใน `docs/chapter-08-production/production-ai-practices.md` — ตั้งแต่ repo ของ GitHub ไปจนถึงการ deploy อัตโนมัติ: `azd pipeline config`, ข้อมูลรับรองแบบรวมศูนย์ OIDC (ไม่มีการจัดเก็บ secret), `azure-dev.yml` ที่สร้างขึ้น และคำแนะนำเกี่ยวกับ secrets เทียบกับ variables
- **🪝 บทนำสำหรับมือใหม่ “เพิ่งเริ่มใช้ hooks ใช่ไหม?”** ใน `docs/chapter-04-infrastructure/deployment-guide.md` — hook คืออะไร ตารางขั้นตอนของ hook, hook แรกแบบพื้นฐาน และการเรียกใช้ hooks ด้วยตนเองด้วย `azd hooks run`
- **✅ รายการตรวจสอบ “ตรวจสอบการ Deploy ของคุณ”** เพิ่มในขั้นตอนที่ 5 ของ `docs/chapter-01-foundation/first-project.md` — การทดสอบ smoke test, การตรวจสอบ health endpoint และเกณฑ์ความสำเร็จที่ชัดเจน
- **🧩 คำอธิบายส่วนขยายพรีวิวใหม่** `azure.ai.skills` และ `azure.ai.connections` (คืออะไรและควรเลือกใช้เมื่อใด) ใน `docs/chapter-08-production/production-ai-practices.md`

#### เปลี่ยนแปลง
- **🧭 แก้ไขตารางบทเรียนบทที่ 5**: `multi-agent-basics.md` เป็นบทเรียนที่ 1 แล้ว (บทเรียนเดียวที่ลงมือทำจริงทั้งหมด) พร้อมระบุอย่างตรงไปตรงมาว่าบทเรียนที่ 2 อยู่ในบทที่ 6 และสถานการณ์ Retail เป็นพิมพ์เขียวสถาปัตยกรรม ไม่ใช่เทมเพลตคำสั่งเดียว
- **🧭 ตารางบทเรียนบทที่ 1** มีบทเรียน “นำแอปของคุณเองมาใช้” ใหม่แล้ว (บทเรียนที่ 4)
- **🔗 อัปเดตส่วนท้ายสำหรับการนำทาง**: `first-project.md` ลิงก์ไปยัง `bring-your-own-app.md`

#### แก้ไขแล้ว
- **🧱 อุดช่องว่าง Terraform ที่ “กล่าวอ้างว่ามีแต่ไม่มี”** — ก่อนหน้านี้หลักสูตรอ้างถึงการรองรับ Terraform โดยไม่ได้แสดงให้เห็น
- **🔀 แก้ไขลิงก์อ้างอิงข้ามบทที่ 5 ซึ่งชวนให้เข้าใจผิด** ที่สื่อว่ามีการติดตั้งใช้งานแบบหลายเอเจนต์ครบถ้วน ทั้งที่มีเพียงพิมพ์เขียวสถาปัตยกรรม

#### ไฟล์ที่อัปเดต
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(ใหม่)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(ใหม่)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### อัปเดต AZD 1.25.6, คำสั่งวงจรชีวิตเอเจนต์แบบครบถ้วน และการเปลี่ยนชื่อแบรนด์ Aspire
**เวอร์ชันนี้ตรวจสอบความถูกต้องของหลักสูตรอีกครั้งโดยเทียบกับ `azd` `1.25.6` (มิถุนายน 2026) และส่วนขยาย `azure.ai.agents` `0.1.40-preview`, ขยายคำแนะนำด้าน AI จาก “สร้างโครงร่างเอเจนต์” ไปสู่การครอบคลุมวงจรชีวิตเอเจนต์อย่างครบถ้วน (ทดสอบ → ประเมินผล → ปรับให้เหมาะสม → ตรวจสอบ → ลบ), นำเสนอส่วนขยายพรีวิวใหม่ `azure.ai.skills` และ `azure.ai.connections` และแจ้งการเปลี่ยนชื่อผลิตภัณฑ์จาก “.NET Aspire” เป็น “Aspire”**

#### เพิ่ม
- **🔁 ครอบคลุมวงจรชีวิตเอเจนต์อย่างครบถ้วน** สำหรับผู้เริ่มต้นและวิศวกร AI ในเอกสาร:
  - `docs/chapter-01-foundation/azd-basics.md` — เพิ่มตารางวงจรชีวิต (สร้างโครงร่าง → ทดสอบ → วัดผล → ปรับปรุง → ตรวจสอบ → ล้างข้อมูล) ในส่วนส่วนขยายและคำสั่ง AI
  - `docs/chapter-08-production/production-ai-practices.md` — เพิ่มส่วน “การจัดการวงจรชีวิตเอเจนต์” ใหม่ ซึ่งครอบคลุม `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download` และ `delete --force`
  - `resources/cheat-sheet.md` — ขยายคำสั่ง AI Agent โดยเพิ่ม `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download` และ `delete --force`
- **🧩 เพิ่มเอกสารส่วนขยายพรีวิวใหม่**: เพิ่ม `azure.ai.skills` (ทักษะเอเจนต์ที่นำกลับมาใช้ซ้ำได้) และ `azure.ai.connections` (การเชื่อมต่อ Foundry) ในตารางส่วนขยายและชีตสรุปคำสั่ง
- **⏱️ คำแนะนำเรื่องเวลาตอบสนอง** — ตัวอย่าง `azd ai agent invoke` ระบุเพิ่มเติมแล้วว่าจะแสดงเวลาแฝงทั้งหมดและเวลาจนถึงไบต์แรก
- **📌 แบนเนอร์เวอร์ชัน** ใน README หลัก ชี้ให้ผู้เรียนไปที่ `azd version` และ `azd upgrade`

#### เปลี่ยนแปลง
- **✅ อัปเดตเกณฑ์พื้นฐานสำหรับการตรวจสอบความถูกต้อง** จาก `azd 1.23.12` (มีนาคม 2026) เป็น `azd 1.25.6` (มิถุนายน 2026) ใน README ของทุกบทและเอกสารเวิร์กช็อป
- **🤖 อัปเดตหมายเหตุส่วนขยายบทที่ 2** จาก `azure.ai.agents` `0.1.18-preview` เป็น `0.1.40-preview`
- **🧪 อัปเดตตัวอย่างการตรวจสอบความถูกต้องของเวิร์กช็อป** (ผลลัพธ์ `azd version`) เป็น `1.25.6`
- **🧭 ปรับปรุง “มีอะไรใหม่ใน azd วันนี้” ใน README** โดยเน้นวงจรชีวิตเอเจนต์ตั้งแต่ต้นจนจบ ส่วนขยาย AI ใหม่ และการแก้ไขเพื่อเพิ่มความสะดวกในการใช้งานล่าสุด (`azd init` การทำงานซ้ำได้อย่างปลอดภัย, `azd auth login` การล้างโทเค็นเก่า และ `azd tool` พรอมป์ต์การเรียกใช้ครั้งแรก)
- **📖 agents.md ของบทที่ 2 (ตัวเลือกที่ 4)** ชี้ให้ผู้เรียนไปยังคำสั่งจัดการวงจรชีวิตหลังการ deploy แทนที่จะหยุดที่ `azd up`

#### แก้ไขแล้ว
- **🏷️ ชื่อผลิตภัณฑ์** — เพิ่มหมายเหตุการเปลี่ยนชื่อแบรนด์ Aspire (“.NET Aspire” เปลี่ยนเป็น “Aspire”); การรองรับ Aspire ของ azd ยังคงเหมือนเดิม
- **🔎 การตรวจสอบความถูกต้องของรุ่นเผยแพร่ล่าสุด** ยืนยันกับฟีดรุ่นเผยแพร่ของ Azure Developer CLI: CLI รุ่นเสถียร `1.25.6` (2026-06-12) และ `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### ไฟล์ที่อัปเดต
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `resources/cheat-sheet.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

---

### [v3.19.1] - 2026-03-27

#### คำชี้แจงการแนะนำผู้เริ่มต้นใช้งาน การตรวจสอบการตั้งค่า และการเก็บกวาดคำสั่ง AZD ครั้งสุดท้าย
**เวอร์ชันนี้ต่อยอดจากการตรวจสอบ AZD 1.23 ด้วยการปรับปรุงเอกสารที่มุ่งเน้นผู้เริ่มต้น: ชี้แจงคำแนะนำการยืนยันตัวตนที่ให้ใช้ AZD เป็นหลัก เพิ่มสคริปต์ตรวจสอบการตั้งค่าในเครื่อง ตรวจสอบคำสั่งสำคัญกับ AZD CLI รุ่นปัจจุบัน และนำการอ้างอิงคำสั่งจากแหล่งภาษาอังกฤษที่ล้าสมัยรายการสุดท้ายออกนอกบันทึกการเปลี่ยนแปลง**

#### เพิ่ม
- **🧪 สคริปต์ตรวจสอบการตั้งค่าสำหรับผู้เริ่มต้น** ด้วย `validate-setup.ps1` และ `validate-setup.sh` เพื่อให้ผู้เรียนยืนยันเครื่องมือที่จำเป็นได้ก่อนเริ่มบทที่ 1
- **✅ ขั้นตอนตรวจสอบการตั้งค่าล่วงหน้า** ใน README หลักและ README บทที่ 1 เพื่อให้พบข้อกำหนดเบื้องต้นที่ขาดหายก่อน `azd up`

#### เปลี่ยนแปลง
- **🔐 คำแนะนำการยืนยันตัวตนสำหรับผู้เริ่มต้น** ระบุให้ใช้ `azd auth login` เป็นแนวทางหลักสำหรับเวิร์กโฟลว์ AZD อย่างสม่ำเสมอ พร้อมระบุว่า `az login` เป็นตัวเลือกเสริม เว้นแต่จะใช้คำสั่ง Azure CLI โดยตรง
- **📚 ลำดับการแนะนำผู้เรียนในบทที่ 1** ชี้ให้ผู้เรียนตรวจสอบการตั้งค่าในเครื่องก่อนติดตั้ง ยืนยันตัวตน และทำขั้นตอนการ deploy ครั้งแรก
- **🛠️ ข้อความของเครื่องมือตรวจสอบ** แยกข้อกำหนดที่จำเป็นออกจากคำเตือน Azure CLI ที่เป็นตัวเลือกเสริมสำหรับแนวทางผู้เริ่มต้นที่ใช้ AZD เท่านั้นอย่างชัดเจน
- **📖 เอกสารการกำหนดค่า การแก้ไขปัญหา และตัวอย่าง** แยกความแตกต่างระหว่างการยืนยันตัวตน AZD ที่จำเป็นกับการลงชื่อเข้าใช้ Azure CLI ที่เป็นตัวเลือกเสริม ในกรณีที่ก่อนหน้านี้นำเสนอทั้งสองอย่างโดยไม่มีบริบท

#### แก้ไขแล้ว
- **📋 อัปเดตการอ้างอิงคำสั่งจากแหล่งภาษาอังกฤษที่ยังเหลืออยู่** ให้เป็นรูปแบบ AZD ปัจจุบัน รวมถึง `azd config show` ในชีตสรุปคำสั่ง และ `azd monitor --overview` ในกรณีที่ต้องการคำแนะนำภาพรวม Azure Portal
- **🧭 ปรับลดระดับคำกล่าวอ้างสำหรับผู้เริ่มต้นในบทที่ 1** เพื่อไม่ให้รับปากเกินจริงว่าจะไม่มีข้อผิดพลาดหรือมีการย้อนกลับได้อย่างแน่นอนในทุกเทมเพลตและทรัพยากร Azure
- **🔎 ตรวจสอบ CLI รุ่นปัจจุบัน** ยืนยันการรองรับ `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs` และ `azd down --force --purge`

#### ไฟล์ที่อัปเดต
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `examples/container-app/README.md`
- `examples/database-app/README.md`
- `resources/cheat-sheet.md`
- `validate-setup.ps1`
- `validate-setup.sh`

---

### [v3.19.0] - 2026-03-26

#### การตรวจสอบ AZD 1.23.12, การขยายสภาพแวดล้อมเวิร์กช็อป และการอัปเดตโมเดล AI
**เวอร์ชันนี้ดำเนินการตรวจสอบเอกสารเทียบกับ `azd` `1.23.12`, อัปเดตตัวอย่างคำสั่ง AZD ที่ล้าสมัย ปรับคำแนะนำโมเดล AI ให้ตรงกับค่าเริ่มต้นปัจจุบัน และขยายคำแนะนำเวิร์กช็อปให้รองรับ dev containers และการ clone ลงในเครื่อง นอกเหนือจาก GitHub Codespaces**

#### เพิ่ม
- **✅ หมายเหตุการตรวจสอบความถูกต้องในบทหลักและเอกสารเวิร์กช็อป** เพื่อระบุเกณฑ์พื้นฐานของ AZD ที่ผ่านการทดสอบอย่างชัดเจนสำหรับผู้เรียนที่ใช้ CLI รุ่นใหม่กว่าหรือเก่ากว่า
- **⏱️ คำแนะนำเรื่องเวลาหมดของการ deploy** สำหรับการ deploy แอป AI ที่ใช้เวลานานด้วย `azd deploy --timeout 1800`
- **🔎 ขั้นตอนตรวจสอบส่วนขยาย** ด้วย `azd extension show azure.ai.agents` ในเอกสารเวิร์กโฟลว์ AI
- **🌐 คำแนะนำสภาพแวดล้อมเวิร์กช็อปที่ครอบคลุมมากขึ้น** ครอบคลุม GitHub Codespaces, dev containers และการ clone ลงในเครื่องด้วย MkDocs

#### เปลี่ยนแปลง
- **📚 README แนะนำบท** ระบุการตรวจสอบกับ `azd 1.23.12` อย่างสม่ำเสมอ ครอบคลุมส่วนพื้นฐาน การกำหนดค่า โครงสร้างพื้นฐาน หลายเอเจนต์ ก่อนการ deploy การแก้ไขปัญหา และการใช้งานจริง
- **🛠️ อัปเดตการอ้างอิงคำสั่ง AZD** ให้เป็นรูปแบบปัจจุบันทั่วทั้งเอกสาร:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` หรือ `azd env get-value(s)` ขึ้นอยู่กับบริบท
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` ในกรณีที่ต้องการภาพรวม Application Insights
- **🧪 ปรับตัวอย่างพรีวิว provision ให้เรียบง่ายขึ้น** โดยใช้รูปแบบที่รองรับในปัจจุบัน เช่น `azd provision --preview` และ `azd provision --preview -e production`
- **🧭 อัปเดตลำดับเวิร์กช็อป** เพื่อให้ผู้เรียนทำแล็บได้ใน Codespaces, dev container หรือสำเนาที่ clone ไว้ในเครื่อง แทนการสมมติว่าต้องใช้ Codespaces เท่านั้น
- **🔐 คำแนะนำการยืนยันตัวตน** แนะนำให้ใช้ `azd auth login` สำหรับเวิร์กโฟลว์ AZD โดยระบุว่า `az login` เป็นตัวเลือกเสริมเมื่อใช้คำสั่ง Azure CLI โดยตรง

#### แก้ไขแล้ว
- **🪟 ปรับคำสั่งติดตั้งบน Windows** ให้ใช้ตัวพิมพ์เล็กใหญ่ของแพ็กเกจ `winget` ตามรูปแบบปัจจุบันในคู่มือการติดตั้ง
- **🐧 แก้ไขคำแนะนำการติดตั้งบน Linux** เพื่อหลีกเลี่ยงคำแนะนำตัวจัดการแพ็กเกจ `azd` เฉพาะดิสโทรที่ไม่รองรับ และชี้ไปยังไฟล์เผยแพร่แทนเมื่อเหมาะสม
- **📦 ปรับตัวอย่างโมเดล AI** จากค่าเริ่มต้นเก่า เช่น `gpt-35-turbo` และ `text-embedding-ada-002` ให้เป็นตัวอย่างปัจจุบัน เช่น `gpt-4.1-mini`, `gpt-4.1` และ `text-embedding-3-large`
- **📋 แก้ไขส่วนย่อยของโค้ดสำหรับการ deploy และการวินิจฉัย** ให้ใช้คำสั่งสถานะและสภาพแวดล้อมปัจจุบันในบันทึก สคริปต์ และขั้นตอนการแก้ไขปัญหา
- **⚙️ อัปเดตคำแนะนำ GitHub Actions** จาก `Azure/setup-azd@v1.0.0` เป็น `Azure/setup-azd@v2`
- **🤖 อัปเดตคำแนะนำเรื่องการยินยอมใช้ MCP/Copilot** จาก `azd mcp consent` เป็น `azd copilot consent list`

#### ปรับปรุง
- **🧠 ปรับคำแนะนำบท AI** ให้อธิบายพฤติกรรมของ `azd ai` ที่อาจเปลี่ยนแปลงตามสถานะพรีวิว การเข้าสู่ระบบเฉพาะผู้เช่า การใช้งานส่วนขยายปัจจุบัน และคำแนะนำการ deploy โมเดลที่อัปเดตแล้วได้ดียิ่งขึ้น
- **🧪 ปรับคำแนะนำเวิร์กช็อป** ให้ใช้ตัวอย่างเวอร์ชันที่สมจริงยิ่งขึ้นและถ้อยคำเกี่ยวกับการตั้งค่าสภาพแวดล้อมที่ชัดเจนขึ้นสำหรับแล็บลงมือทำ
- **📈 ปรับเอกสารการใช้งานจริงและการแก้ไขปัญหา** ให้สอดคล้องกับตัวอย่างการตรวจสอบติดตาม โมเดลสำรอง และระดับค่าใช้จ่ายในปัจจุบันมากขึ้น

#### ไฟล์ที่อัปเดต
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-03-configuration/configuration.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-06-pre-deployment/preflight-checks.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `docs/chapter-07-troubleshooting/common-issues.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `workshop/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/1-Select-AI-Template.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`
- `workshop/docs/instructions/3-Deconstruct-AI-Template.md`
- `workshop/docs/instructions/5-Customize-AI-Template.md`

---

### [v3.18.0] - 2026-03-16

#### คำสั่ง AZD AI CLI, การตรวจสอบเนื้อหา และการขยายเทมเพลต
**เวอร์ชันนี้เพิ่มการครอบคลุมคำสั่ง `azd ai`, `azd extension` และ `azd mcp` ในทุกบทที่เกี่ยวข้องกับ AI แก้ไขลิงก์เสียและโค้ดที่เลิกใช้แล้วใน agents.md อัปเดตชีตสรุป และปรับปรุงส่วนเทมเพลตตัวอย่างครั้งใหญ่ด้วยคำอธิบายที่ผ่านการตรวจสอบและเทมเพลต Azure AI AZD ใหม่**

#### เพิ่ม
- **🤖 ครอบคลุม AZD AI CLI** ใน 7 ไฟล์ (ก่อนหน้านี้มีเฉพาะในบทที่ 8):
  - `docs/chapter-01-foundation/azd-basics.md` — เพิ่มส่วน "ส่วนขยายและคำสั่ง AI" ที่แนะนำ `azd extension`, `azd ai agent init` และ `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — ตัวเลือกที่ 4: `azd ai agent init` พร้อมตารางเปรียบเทียบ (แนวทางเทมเพลตเทียบกับแนวทางแม니เฟสต์)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — ส่วนย่อย "ส่วนขยาย AZD สำหรับ Foundry" และ "การปรับใช้ที่ให้ Agent เป็นหลัก"
  - `docs/chapter-05-multi-agent/README.md` — เริ่มต้นใช้งานด่วนแสดงเส้นทางการปรับใช้ทั้งแบบเทมเพลตและแบบแม니เฟสต์
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — ส่วนการปรับใช้เพิ่มตัวเลือก `azd ai agent init`
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — ส่วนย่อย "คำสั่งส่วนขยาย AZD AI สำหรับการวินิจฉัย"
  - `resources/cheat-sheet.md` — เพิ่มส่วน "คำสั่ง AI และส่วนขยาย" พร้อม `azd extension`, `azd ai agent init`, `azd mcp` และ `azd infra generate`
- **📦 เทมเพลตตัวอย่าง AZD AI ใหม่** ใน `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — แชต RAG ด้วย .NET, Blazor WebAssembly, Semantic Kernel และรองรับการแชตด้วยเสียง
  - **azure-search-openai-demo-java** — แชต RAG ด้วย Java โดยใช้ Langchain4J พร้อมตัวเลือกการปรับใช้ ACA/AKS
  - **contoso-creative-writer** — แอปเขียนงานสร้างสรรค์แบบหลาย Agent โดยใช้ Azure AI Agent Service, Bing Grounding และ Prompty
  - **serverless-chat-langchainjs** — RAG แบบ Serverless โดยใช้ Azure Functions + LangChain.js + Cosmos DB พร้อมรองรับการพัฒนาในเครื่องด้วย Ollama
  - **chat-with-your-data-solution-accelerator** — ตัวเร่งการพัฒนา RAG ระดับองค์กร พร้อมพอร์ทัลผู้ดูแลระบบ การผสานรวมกับ Teams และตัวเลือก PostgreSQL/Cosmos DB
  - **azure-ai-travel-agents** — แอปอ้างอิงสำหรับการประสานงาน MCP แบบหลาย Agent ที่มีเซิร์ฟเวอร์ใน .NET, Python, Java และ TypeScript
  - **azd-ai-starter** — เทมเพลตเริ่มต้น Bicep สำหรับโครงสร้างพื้นฐาน Azure AI แบบมินิมัล
  - **🔗 ลิงก์แกลเลอรี Awesome AZD AI** — อ้างอิงไปยัง [แกลเลอรี AI ของ awesome-azd](https://azure.github.io/awesome-azd/?tags=ai) (เทมเพลตกว่า 80 รายการ)

#### แก้ไข
- **🔗 การนำทางใน agents.md**: ลิงก์ก่อนหน้า/ถัดไปตรงกับลำดับบทเรียนใน README ของบทที่ 2 (การผสานรวม Microsoft Foundry → Agents → การปรับใช้โมเดล AI)
- **🔗 ลิงก์เสียใน agents.md**: แก้ไข `production-ai-practices.md` เป็น `../chapter-08-production/production-ai-practices.md` (3 แห่ง)
- **📦 โค้ดที่เลิกใช้แล้วใน agents.md**: แทนที่ `opencensus` ด้วย `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 API ที่ไม่ถูกต้องใน agents.md**: ย้าย `max_tokens` จาก `create_agent()` ไปยัง `create_run()` ในชื่อ `max_completion_tokens`
- **🔢 การนับโทเค็นใน agents.md**: แทนที่ค่าประมาณ `len//4` แบบคร่าว ๆ ด้วย `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: แก้ไขบริการจาก "Cognitive Search + App Service" เป็น "Azure AI Search + Azure Container Apps" (เปลี่ยนโฮสต์เริ่มต้นในเดือนตุลาคม 2024)
- **contoso-chat**: อัปเดตคำอธิบายให้อ้างอิง Azure AI Foundry + Prompty ให้ตรงกับชื่อเรื่องและชุดเทคโนโลยีที่ใช้จริงใน repo

#### ลบออก
- **ai-document-processing**: ลบการอ้างอิงเทมเพลตที่ใช้งานไม่ได้ (repo นี้ไม่สามารถเข้าถึงได้แบบสาธารณะในฐานะเทมเพลต AZD)

#### ปรับปรุง
- **📝 แบบฝึกหัดใน agents.md**: แบบฝึกหัดที่ 1 แสดงผลลัพธ์ที่คาดหวังและขั้นตอน `azd monitor` แล้ว; แบบฝึกหัดที่ 2 มีโค้ดลงทะเบียน `FunctionTool` ฉบับเต็ม; แบบฝึกหัดที่ 3 แทนที่คำแนะนำที่คลุมเครือด้วยคำสั่ง `prepdocs.py` ที่ชัดเจน
- **📚 แหล่งข้อมูลใน agents.md**: อัปเดตลิงก์เอกสารประกอบให้ชี้ไปยังเอกสารและคู่มือเริ่มต้นใช้งานด่วนของ Azure AI Agent Service ฉบับปัจจุบัน
- **📋 ตารางขั้นตอนถัดไปใน agents.md**: เพิ่มลิงก์ไปยัง AI Workshop Lab เพื่อให้ครอบคลุมทั้งบท

#### ไฟล์ที่อัปเดต
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### การปรับปรุงการนำทางในหลักสูตร
**เวอร์ชันนี้ปรับปรุงการนำทางบทเรียนใน README.md ด้วยรูปแบบตารางที่ดียิ่งขึ้น**

#### เปลี่ยนแปลง
- **ตารางแผนผังหลักสูตร**: ปรับปรุงโดยเพิ่มลิงก์ไปยังบทเรียนโดยตรง ระยะเวลาโดยประมาณ และระดับความซับซ้อน
- **การจัดระเบียบโฟลเดอร์**: ลบโฟลเดอร์เก่าที่ซ้ำซ้อน (deployment/, getting-started/, pre-deployment/, troubleshooting/)
- **การตรวจสอบลิงก์**: ตรวจสอบลิงก์ภายในทั้งหมดกว่า 21 รายการในตารางแผนผังหลักสูตรแล้ว

### [v3.16.0] - 2026-02-05

#### อัปเดตชื่อผลิตภัณฑ์
**เวอร์ชันนี้อัปเดตการอ้างอิงผลิตภัณฑ์ให้ใช้แบรนด์ Microsoft ปัจจุบัน**

#### เปลี่ยนแปลง
- **Microsoft Foundry → Microsoft Foundry**: อัปเดตการอ้างอิงทั้งหมดในไฟล์ที่ไม่ใช่ไฟล์แปลภาษา
- **Azure AI Agent Service → Foundry Agents**: อัปเดตชื่อบริการให้ตรงกับแบรนด์ปัจจุบัน

#### ไฟล์ที่อัปเดต
- `README.md` - หน้าแรกของหลักสูตร
- `changelog.md` - ประวัติเวอร์ชัน
- `course-outline.md` - โครงสร้างหลักสูตร
- `docs/chapter-02-ai-development/agents.md` - คู่มือ AI agents
- `examples/README.md` - เอกสารประกอบตัวอย่าง
- `workshop/README.md` - หน้าแรกของเวิร์กช็อป
- `workshop/docs/index.md` - ดัชนีเวิร์กช็อป
- `workshop/docs/instructions/*.md` - ไฟล์คำแนะนำเวิร์กช็อปทั้งหมด

---

### [v3.15.0] - 2026-02-05

#### การปรับโครงสร้าง repo ครั้งใหญ่: ชื่อโฟลเดอร์ตามบท
**เวอร์ชันนี้ปรับโครงสร้างเอกสารให้เป็นโฟลเดอร์เฉพาะสำหรับแต่ละบท เพื่อให้นำทางได้ชัดเจนยิ่งขึ้น**

#### เปลี่ยนชื่อโฟลเดอร์
โฟลเดอร์เดิมถูกแทนที่ด้วยโฟลเดอร์ที่มีหมายเลขบทกำกับ:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- เพิ่มใหม่: `docs/chapter-05-multi-agent/`

#### ย้ายไฟล์
| ไฟล์ | จาก | ไปยัง |
|------|------|---|
| azd-basics.md | getting-started/ | chapter-01-foundation/ |
| installation.md | getting-started/ | chapter-01-foundation/ |
| first-project.md | getting-started/ | chapter-01-foundation/ |
| configuration.md | getting-started/ | chapter-03-configuration/ |
| authsecurity.md | getting-started/ | chapter-03-configuration/ |
| microsoft-foundry-integration.md | microsoft-foundry/ | chapter-02-ai-development/ |
| agents.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-model-deployment.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-workshop-lab.md | microsoft-foundry/ | chapter-02-ai-development/ |
| production-ai-practices.md | microsoft-foundry/ | chapter-08-production/ |
| deployment-guide.md | deployment/ | chapter-04-infrastructure/ |
| provisioning.md | deployment/ | chapter-04-infrastructure/ |
| ไฟล์ก่อนการปรับใช้ทั้งหมด | pre-deployment/ | chapter-06-pre-deployment/ |
| ไฟล์การแก้ไขปัญหาทั้งหมด | troubleshooting/ | chapter-07-troubleshooting/ |

#### เพิ่ม
- **📚 ไฟล์ README ของแต่ละบท**: สร้าง README.md ในแต่ละโฟลเดอร์บท โดยมี:
  - วัตถุประสงค์การเรียนรู้และระยะเวลา
  - ตารางบทเรียนพร้อมคำอธิบาย
  - คำสั่งเริ่มต้นใช้งานด่วน
  - การนำทางไปยังบทอื่น ๆ

#### เปลี่ยนแปลง
- **🔗 อัปเดตลิงก์ภายในทั้งหมด**: อัปเดตพาธกว่า 78 รายการในไฟล์เอกสารทั้งหมด
- **🗺️ README.md หลัก**: อัปเดตแผนผังหลักสูตรให้ใช้โครงสร้างบทใหม่
- **📝 examples/README.md**: อัปเดตการอ้างอิงข้ามไปยังโฟลเดอร์บทต่าง ๆ

#### ลบออก
- โครงสร้างโฟลเดอร์เก่า (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### การปรับโครงสร้าง repo: การนำทางตามบท
**เวอร์ชันนี้เพิ่มไฟล์ README สำหรับการนำทางตามบท (ถูกแทนที่ใน v3.15.0)**

---

### [v3.13.0] - 2026-02-05

#### คู่มือ AI Agents ใหม่
**เวอร์ชันนี้เพิ่มคู่มือฉบับครอบคลุมสำหรับการปรับใช้ AI agents ด้วย Azure Developer CLI**

#### เพิ่ม
- **🤖 docs/microsoft-foundry/agents.md**: คู่มือฉบับสมบูรณ์ที่ครอบคลุมเรื่อง:
  - AI agents คืออะไร และแตกต่างจากแชตบอตอย่างไร
  - เทมเพลต Agent สำหรับเริ่มต้นใช้งานด่วน 3 แบบ (Foundry Agents, Prompty, RAG)
  - รูปแบบสถาปัตยกรรม Agent (Agent เดี่ยว, RAG, หลาย Agent)
  - การกำหนดค่าและการปรับแต่งเครื่องมือ
  - การตรวจสอบและติดตามเมตริก
  - ข้อควรพิจารณาและการปรับต้นทุนให้เหมาะสม
  - สถานการณ์การแก้ไขปัญหาที่พบบ่อย
  - แบบฝึกหัดลงมือปฏิบัติ 3 ข้อ พร้อมเกณฑ์ความสำเร็จ

#### โครงสร้างเนื้อหา
- **บทนำ**: แนวคิดเกี่ยวกับ Agent สำหรับผู้เริ่มต้น
- **เริ่มต้นใช้งานด่วน**: ปรับใช้ Agent ด้วย `azd init --template get-started-with-ai-agents`
- **รูปแบบสถาปัตยกรรม**: แผนภาพแสดงรูปแบบ Agent
- **การกำหนดค่า**: การตั้งค่าเครื่องมือและตัวแปรสภาพแวดล้อม
- **การตรวจสอบ**: การผสานรวม Application Insights
- **แบบฝึกหัด**: การเรียนรู้แบบลงมือปฏิบัติที่เพิ่มระดับขึ้นเรื่อย ๆ (ข้อละ 20-45 นาที)

---

### [v3.12.0] - 2026-02-05

#### อัปเดตสภาพแวดล้อม DevContainer
**เวอร์ชันนี้อัปเดตการกำหนดค่าคอนเทนเนอร์สำหรับการพัฒนาให้ใช้เครื่องมือสมัยใหม่และค่าเริ่มต้นที่เหมาะสมยิ่งขึ้นสำหรับประสบการณ์การเรียนรู้ AZD**

#### เปลี่ยนแปลง
- **🐳 อิมเมจพื้นฐาน**: อัปเดตจาก `python:3.12-bullseye` เป็น `python:3.12-bookworm` (Debian stable รุ่นล่าสุด)
- **📛 ชื่อคอนเทนเนอร์**: เปลี่ยนจาก "Python 3" เป็น "AZD for Beginners" เพื่อให้ชัดเจนยิ่งขึ้น

#### เพิ่ม
- **🔧 ฟีเจอร์ Dev Container ใหม่**:
  - `azure-cli` โดยเปิดใช้การรองรับ Bicep
  - `node:20` (เวอร์ชัน LTS สำหรับเทมเพลต AZD)
  - `github-cli` สำหรับจัดการเทมเพลต
  - `docker-in-docker` สำหรับการปรับใช้แอปคอนเทนเนอร์

- **🔌 การส่งต่อพอร์ต**: กำหนดค่าพอร์ตล่วงหน้าสำหรับการพัฒนาที่พบบ่อย:
  - 8000 (พรีวิว MkDocs)
  - 3000 (เว็บแอป)
  - 5000 (Python Flask)
  - 8080 (API)

- **🧩 ส่วนขยาย VS Code ใหม่**:
  - `ms-python.vscode-pylance` - IntelliSense สำหรับ Python ที่มีความสามารถมากขึ้น
  - `ms-azuretools.vscode-azurefunctions` - รองรับ Azure Functions
  - `ms-azuretools.vscode-docker` - รองรับ Docker
  - `ms-azuretools.vscode-bicep` - รองรับภาษา Bicep
  - `ms-azure-devtools.azure-resource-groups` - จัดการทรัพยากร Azure
  - `yzhang.markdown-all-in-one` - แก้ไข Markdown
  - `DavidAnson.vscode-markdownlint` - ตรวจสอบไวยากรณ์ Markdown
  - `bierner.markdown-mermaid` - รองรับแผนภาพ Mermaid
  - `redhat.vscode-yaml` - รองรับ YAML (สำหรับ azure.yaml)
  - `eamodio.gitlens` - แสดงภาพ Git
  - `mhutchie.git-graph` - ประวัติ Git

- **⚙️ การตั้งค่า VS Code**: เพิ่มการตั้งค่าเริ่มต้นสำหรับตัวแปล Python การจัดรูปแบบเมื่อบันทึก และการตัดช่องว่างส่วนเกิน

- **📦 อัปเดต requirements-dev.txt**:
  - เพิ่มปลั๊กอินย่อขนาด MkDocs
  - เพิ่ม pre-commit เพื่อคุณภาพของโค้ด
  - เพิ่มแพ็กเกจ Azure SDK (azure-identity, azure-mgmt-resource)

#### แก้ไข
- **คำสั่งหลังสร้างคอนเทนเนอร์**: ตรวจสอบการติดตั้ง AZD และ Azure CLI เมื่อเริ่มต้นคอนเทนเนอร์แล้ว

---

### [v3.11.0] - 2026-02-05

#### ปรับปรุง README ให้เหมาะกับผู้เริ่มต้น
**เวอร์ชันนี้ปรับปรุง README.md อย่างมากให้ผู้เริ่มต้นเข้าถึงได้ง่ายขึ้น และเพิ่มแหล่งข้อมูลสำคัญสำหรับนักพัฒนา AI**

#### เพิ่ม
- **🆚 เปรียบเทียบ Azure CLI กับ AZD**: อธิบายอย่างชัดเจนว่าควรใช้เครื่องมือแต่ละอย่างเมื่อใด พร้อมตัวอย่างที่นำไปใช้ได้จริง
- **🌟 ลิงก์ Awesome AZD**: ลิงก์โดยตรงไปยังแกลเลอรีเทมเพลตชุมชนและแหล่งข้อมูลสำหรับการมีส่วนร่วม:
  - [แกลเลอรี Awesome AZD](https://azure.github.io/awesome-azd/) - เทมเพลตพร้อมปรับใช้กว่า 200 รายการ
  - [ส่งเทมเพลต](https://github.com/Azure/awesome-azd/issues) - การมีส่วนร่วมของชุมชน
- **🎯 คู่มือเริ่มต้นใช้งานด่วน**: ส่วนเริ่มต้นใช้งานแบบ 3 ขั้นตอนที่เรียบง่ายขึ้น (ติดตั้ง → เข้าสู่ระบบ → ปรับใช้)
- **📊 ตารางนำทางตามประสบการณ์**: คำแนะนำที่ชัดเจนว่าจะเริ่มต้นตรงไหน โดยพิจารณาจากประสบการณ์ของนักพัฒนา

#### เปลี่ยนแปลง
- **โครงสร้าง README**: จัดระเบียบใหม่เพื่อค่อย ๆ นำเสนอข้อมูล โดยแสดงข้อมูลสำคัญก่อน
- **ส่วนแนะนำ**: เขียนใหม่เพื่ออธิบาย "ความมหัศจรรย์ของ `azd up`" สำหรับผู้เริ่มต้นอย่างแท้จริง
- **ลบเนื้อหาซ้ำ**: ลบส่วนการแก้ไขปัญหาที่ซ้ำกันออก
- **คำสั่งแก้ไขปัญหา**: แก้ไขการอ้างอิง `azd logs` ให้ใช้ `azd monitor --logs` ที่ถูกต้อง

#### แก้ไขแล้ว
- **🔐 คำสั่งการรับรองความถูกต้อง**: เพิ่ม `azd auth login` และ `azd auth logout` ลงใน cheat-sheet.md
- **การอ้างอิงคำสั่งที่ไม่ถูกต้อง**: ลบ `azd logs` ที่เหลือออกจากส่วนการแก้ไขปัญหาใน README

#### หมายเหตุ
- **ขอบเขต**: ใช้การเปลี่ยนแปลงกับ README.md หลักและ resources/cheat-sheet.md
- **กลุ่มเป้าหมาย**: การปรับปรุงนี้มุ่งเน้นไปที่นักพัฒนาที่เพิ่งเริ่มใช้ AZD โดยเฉพาะ

---

### [v3.10.0] - 2026-02-05

#### การปรับปรุงความถูกต้องของคำสั่ง Azure Developer CLI
**เวอร์ชันนี้แก้ไขคำสั่ง AZD ที่ไม่มีอยู่จริงตลอดทั้งเอกสาร เพื่อให้แน่ใจว่าตัวอย่างโค้ดทั้งหมดใช้ไวยากรณ์ Azure Developer CLI ที่ถูกต้อง**

#### แก้ไขแล้ว
- **🔧 ลบคำสั่ง AZD ที่ไม่มีอยู่จริง**: ตรวจสอบและแก้ไขคำสั่งที่ไม่ถูกต้องอย่างครอบคลุม:
  - `azd logs` (ไม่มีอยู่จริง) → แทนที่ด้วย `azd monitor --logs` หรือทางเลือกของ Azure CLI
  - คำสั่งย่อย `azd service` (ไม่มีอยู่จริง) → แทนที่ด้วย `azd show` และ Azure CLI
  - `azd infra import/export/validate` (ไม่มีอยู่จริง) → ลบออกหรือแทนที่ด้วยทางเลือกที่ถูกต้อง
  - แฟล็ก `azd deploy --rollback/--incremental/--parallel/--detect-changes` (ไม่มีอยู่จริง) → ลบออก
  - แฟล็ก `azd provision --what-if/--rollback` (ไม่มีอยู่จริง) → ปรับปรุงให้ใช้ `--preview`
  - `azd config validate` (ไม่มีอยู่จริง) → แทนที่ด้วย `azd config list`
  - `azd info`, `azd history`, `azd metrics` (ไม่มีอยู่จริง) → ลบออก

- **📚 ไฟล์ที่ปรับปรุงแก้ไขคำสั่ง**:
  - `resources/cheat-sheet.md`: ปรับปรุงข้อมูลอ้างอิงคำสั่งครั้งใหญ่
  - `docs/deployment/deployment-guide.md`: แก้ไขกลยุทธ์การย้อนกลับและการปรับใช้
  - `docs/troubleshooting/debugging.md`: แก้ไขส่วนการวิเคราะห์บันทึก
  - `docs/troubleshooting/common-issues.md`: ปรับปรุงคำสั่งแก้ไขปัญหา
  - `docs/troubleshooting/ai-troubleshooting.md`: แก้ไขส่วนการดีบัก AZD
  - `docs/getting-started/azd-basics.md`: แก้ไขคำสั่งการตรวจสอบติดตาม
  - `docs/getting-started/first-project.md`: ปรับปรุงตัวอย่างการตรวจสอบติดตามและการดีบัก
  - `docs/getting-started/installation.md`: แก้ไขตัวอย่างวิธีใช้และเวอร์ชัน
  - `docs/pre-deployment/application-insights.md`: แก้ไขคำสั่งดูบันทึก
  - `docs/pre-deployment/coordination-patterns.md`: แก้ไขคำสั่งดีบักเอเจนต์

- **📝 ปรับปรุงข้อมูลอ้างอิงเวอร์ชัน**: 
  - `docs/getting-started/installation.md`: เปลี่ยนเวอร์ชัน `1.5.0` ที่กำหนดตายตัวเป็น `1.x.x` แบบทั่วไป พร้อมลิงก์ไปยังรุ่นต่าง ๆ

#### เปลี่ยนแปลงแล้ว
- **กลยุทธ์การย้อนกลับ**: ปรับปรุงเอกสารให้ใช้การย้อนกลับโดยอิง Git (AZD ไม่มีฟังก์ชันการย้อนกลับในตัว)
- **การดูบันทึก**: แทนที่การอ้างอิง `azd logs` ด้วย `azd monitor --logs`, `azd monitor --live` และคำสั่ง Azure CLI
- **ส่วนประสิทธิภาพ**: ลบแฟล็กการปรับใช้แบบขนาน/แบบเพิ่มทีละส่วนที่ไม่มีอยู่จริง พร้อมระบุทางเลือกที่ถูกต้อง

#### รายละเอียดทางเทคนิค
- **คำสั่ง AZD ที่ถูกต้อง**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **แฟล็ก azd monitor ที่ถูกต้อง**: `--live`, `--logs`, `--overview`
- **ฟีเจอร์ที่ลบออก**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### หมายเหตุ
- **การตรวจสอบยืนยัน**: ตรวจสอบคำสั่งเทียบกับ Azure Developer CLI v1.23.x

---

### [v3.9.0] - 2026-02-05

#### การปรับปรุงความสมบูรณ์ของเวิร์กช็อปและคุณภาพเอกสาร
**เวอร์ชันนี้ทำโมดูลเวิร์กช็อปแบบโต้ตอบให้เสร็จสมบูรณ์ แก้ไขลิงก์เอกสารที่ใช้งานไม่ได้ทั้งหมด และปรับปรุงคุณภาพเนื้อหาโดยรวมสำหรับนักพัฒนา AI ที่ใช้ Microsoft AZD**

#### เพิ่มแล้ว
- **📝 CONTRIBUTING.md**: เอกสารแนวทางการร่วมพัฒนาใหม่ ซึ่งประกอบด้วย:
  - คำแนะนำที่ชัดเจนสำหรับการรายงานปัญหาและเสนอการเปลี่ยนแปลง
  - มาตรฐานเอกสารสำหรับเนื้อหาใหม่
  - แนวทางตัวอย่างโค้ดและหลักเกณฑ์การเขียนข้อความคอมมิต
  - ข้อมูลการมีส่วนร่วมกับชุมชน

#### ทำเสร็จแล้ว
- **🎯 โมดูลเวิร์กช็อป 7 (สรุปปิดท้าย)**: ทำโมดูลสรุปปิดท้ายให้เสร็จสมบูรณ์แล้ว โดยมี:
  - สรุปความสำเร็จของเวิร์กช็อปอย่างครอบคลุม
  - ส่วนแนวคิดสำคัญที่ได้เรียนรู้ ครอบคลุม AZD, เทมเพลต และ Microsoft Foundry
  - คำแนะนำสำหรับการเรียนรู้ต่อเนื่อง
  - แบบฝึกหัดท้าทายในเวิร์กช็อปพร้อมระดับความยาก
  - ลิงก์สำหรับแสดงความคิดเห็นและรับการสนับสนุนจากชุมชน

- **📚 โมดูลเวิร์กช็อป 3 (แยกส่วนประกอบ)**: ปรับปรุงวัตถุประสงค์การเรียนรู้ โดยมี:
  - คำแนะนำการเปิดใช้งาน GitHub Copilot ร่วมกับเซิร์ฟเวอร์ MCP
  - ทำความเข้าใจโครงสร้างโฟลเดอร์เทมเพลต AZD
  - รูปแบบการจัดระเบียบโครงสร้างพื้นฐานในรูปแบบโค้ด (Bicep)
  - คำแนะนำสำหรับห้องปฏิบัติการภาคปฏิบัติ

- **🔧 โมดูลเวิร์กช็อป 6 (รื้อถอน)**: ทำเสร็จสมบูรณ์แล้ว โดยมี:
  - วัตถุประสงค์การล้างทรัพยากรและการจัดการค่าใช้จ่าย
  - การใช้ `azd down` เพื่อยกเลิกการเตรียมใช้งานโครงสร้างพื้นฐานอย่างปลอดภัย
  - คำแนะนำการกู้คืนบริการด้านการรับรู้ที่ถูกลบแบบไม่ถาวร
  - หัวข้อโบนัสสำหรับสำรวจ GitHub Copilot และ Azure Portal

#### แก้ไขแล้ว
- **🔗 แก้ไขลิงก์ที่ใช้งานไม่ได้**: แก้ไขลิงก์เอกสารภายในที่เสียมากกว่า 15 รายการ:
  - `docs/ai-foundry/ai-model-deployment.md`: แก้ไขพาธไปยัง microsoft-foundry-integration.md
  - `docs/troubleshooting/ai-troubleshooting.md`: แก้ไขพาธ ai-model-deployment.md และ production-ai-practices.md
  - `docs/getting-started/first-project.md`: แทนที่ cicd-integration.md ที่ไม่มีอยู่จริงด้วย deployment-guide.md
  - `examples/retail-scenario.md`: แก้ไขพาธไปยังคู่มือคำถามที่พบบ่อยและการแก้ไขปัญหา
  - `examples/container-app/microservices/README.md`: แก้ไขพาธไปยังหน้าหลักของหลักสูตรและคู่มือการปรับใช้
  - `resources/faq.md` และ `resources/glossary.md`: ปรับปรุงการอ้างอิงบทเกี่ยวกับ AI
  - `course-outline.md`: แก้ไขการอ้างอิงคู่มือผู้สอนและห้องปฏิบัติการเวิร์กช็อป AI

- **📅 แบนเนอร์สถานะเวิร์กช็อป**: เปลี่ยนจาก "อยู่ระหว่างการก่อสร้าง" เป็นสถานะเวิร์กช็อปที่เปิดใช้งานแล้ว พร้อมวันที่เดือนกุมภาพันธ์ 2026

- **🔗 การนำทางเวิร์กช็อป**: แก้ไขลิงก์นำทางที่เสียใน README.md ของเวิร์กช็อป ซึ่งชี้ไปยังโฟลเดอร์ lab-1-azd-basics ที่ไม่มีอยู่จริง

#### เปลี่ยนแปลงแล้ว
- **การนำเสนอเวิร์กช็อป**: นำคำเตือน "อยู่ระหว่างการก่อสร้าง" ออก เวิร์กช็อปเสร็จสมบูรณ์และพร้อมใช้งานแล้ว
- **ความสอดคล้องของการนำทาง**: ตรวจสอบให้แน่ใจว่าโมดูลเวิร์กช็อปทั้งหมดมีการนำทางระหว่างโมดูลอย่างเหมาะสม
- **การอ้างอิงเส้นทางการเรียนรู้**: ปรับปรุงการอ้างอิงข้ามบทให้ใช้พาธ microsoft-foundry ที่ถูกต้อง

#### ตรวจสอบยืนยันแล้ว
- ✅ ไฟล์ markdown ภาษาอังกฤษทั้งหมดมีลิงก์ภายในที่ถูกต้อง
- ✅ โมดูลเวิร์กช็อป 0-7 เสร็จสมบูรณ์และมีวัตถุประสงค์การเรียนรู้
- ✅ การนำทางระหว่างบทและโมดูลทำงานได้อย่างถูกต้อง
- ✅ เนื้อหาเหมาะสำหรับนักพัฒนา AI ที่ใช้ Microsoft AZD
- ✅ รักษาภาษาและโครงสร้างที่เหมาะสำหรับผู้เริ่มต้นไว้ตลอดทั้งเอกสาร
- ✅ CONTRIBUTING.md ให้แนวทางที่ชัดเจนสำหรับผู้ร่วมพัฒนาจากชุมชน

#### การนำไปใช้ทางเทคนิค
- **การตรวจสอบลิงก์**: สคริปต์ PowerShell อัตโนมัติตรวจสอบลิงก์ภายใน .md ทั้งหมด
- **การตรวจสอบเนื้อหา**: ตรวจทานความสมบูรณ์ของเวิร์กช็อปและความเหมาะสมสำหรับผู้เริ่มต้นด้วยตนเอง
- **ระบบนำทาง**: ใช้รูปแบบการนำทางของบทและโมดูลที่สอดคล้องกัน

#### หมายเหตุ
- **ขอบเขต**: ใช้การเปลี่ยนแปลงกับเอกสารภาษาอังกฤษเท่านั้น
- **คำแปล**: เวอร์ชันนี้ไม่ได้อัปเดตโฟลเดอร์คำแปล (การแปลอัตโนมัติจะซิงค์ภายหลัง)
- **ระยะเวลาเวิร์กช็อป**: เวิร์กช็อปที่สมบูรณ์นี้ใช้เวลาเรียนรู้ภาคปฏิบัติ 3-4 ชั่วโมง

---

### [v3.8.0] - 2025-11-19

#### เอกสารขั้นสูง: การตรวจสอบติดตาม ความปลอดภัย และรูปแบบหลายเอเจนต์
**เวอร์ชันนี้เพิ่มบทเรียนระดับ A อย่างครอบคลุมเกี่ยวกับการผสานรวม Application Insights รูปแบบการรับรองความถูกต้อง และการประสานงานหลายเอเจนต์สำหรับการปรับใช้จริง**

#### เพิ่มแล้ว
- **📊 บทเรียนการผสานรวม Application Insights**: ใน `docs/pre-deployment/application-insights.md`:
  - การปรับใช้ที่เน้น AZD พร้อมการจัดเตรียมทรัพยากรโดยอัตโนมัติ
  - เทมเพลต Bicep ฉบับสมบูรณ์สำหรับ Application Insights + Log Analytics
  - แอปพลิเคชัน Python ที่ใช้งานได้พร้อม telemetry แบบกำหนดเอง (มากกว่า 1,200 บรรทัด)
  - รูปแบบการตรวจสอบติดตาม AI/LLM (ติดตามโทเค็น/ค่าใช้จ่ายของ Microsoft Foundry Models)
  - ไดอะแกรม Mermaid 6 รูป (สถาปัตยกรรม การติดตามแบบกระจาย และโฟลว์ telemetry)
  - แบบฝึกหัดภาคปฏิบัติ 3 รายการ (การแจ้งเตือน แดชบอร์ด และการตรวจสอบติดตาม AI)
  - ตัวอย่างคิวรี Kusto และกลยุทธ์การปรับค่าใช้จ่ายให้เหมาะสม
  - การสตรีมเมตริกแบบสดและการดีบักแบบเรียลไทม์
  - ใช้เวลาเรียนรู้ 40-50 นาที พร้อมรูปแบบที่พร้อมใช้งานจริง

- **🔐 บทเรียนรูปแบบการรับรองความถูกต้องและความปลอดภัย**: ใน `docs/getting-started/authsecurity.md`:
  - รูปแบบการรับรองความถูกต้อง 3 แบบ (สตริงการเชื่อมต่อ, Key Vault และข้อมูลประจำตัวที่มีการจัดการ)
  - เทมเพลตโครงสร้างพื้นฐาน Bicep ฉบับสมบูรณ์สำหรับการปรับใช้อย่างปลอดภัย
  - โค้ดแอปพลิเคชัน Node.js ที่ผสานรวม Azure SDK
  - แบบฝึกหัดฉบับสมบูรณ์ 3 รายการ (เปิดใช้ข้อมูลประจำตัวที่มีการจัดการ ข้อมูลประจำตัวที่กำหนดโดยผู้ใช้ และการหมุนเวียน Key Vault)
  - แนวทางปฏิบัติที่ดีที่สุดด้านความปลอดภัยและการกำหนดค่า RBAC
  - คู่มือแก้ไขปัญหาและการวิเคราะห์ค่าใช้จ่าย
  - รูปแบบการรับรองความถูกต้องแบบไม่ใช้รหัสผ่านที่พร้อมใช้งานจริง

- **🤖 บทเรียนรูปแบบการประสานงานหลายเอเจนต์**: ใน `docs/pre-deployment/coordination-patterns.md`:
  - รูปแบบการประสานงาน 5 แบบ (ตามลำดับ แบบขนาน แบบลำดับชั้น ขับเคลื่อนด้วยเหตุการณ์ และฉันทามติ)
  - การใช้งานบริการ orchestrator ฉบับสมบูรณ์ (Python/Flask มากกว่า 1,500 บรรทัด)
  - การใช้งานเอเจนต์เฉพาะทาง 3 รายการ (Research, Writer, Editor)
  - การผสานรวม Service Bus สำหรับการจัดคิวข้อความ
  - การจัดการสถานะ Cosmos DB สำหรับระบบแบบกระจาย
  - ไดอะแกรม Mermaid 6 รูปที่แสดงการโต้ตอบระหว่างเอเจนต์
  - แบบฝึกหัดขั้นสูง 3 รายการ (การจัดการหมดเวลา ตรรกะการลองใหม่ และ circuit breaker)
  - รายละเอียดค่าใช้จ่าย ($240-565/เดือน) พร้อมกลยุทธ์การปรับให้เหมาะสม
  - การผสานรวม Application Insights สำหรับการตรวจสอบติดตาม

#### ปรับปรุงเพิ่มเติม
- **บทก่อนการปรับใช้**: เพิ่มรูปแบบการตรวจสอบติดตามและการประสานงานอย่างครอบคลุม
- **บทเริ่มต้นใช้งาน**: ปรับปรุงด้วยรูปแบบการรับรองความถูกต้องระดับมืออาชีพ
- **ความพร้อมสำหรับใช้งานจริง**: ครอบคลุมตั้งแต่ความปลอดภัยไปจนถึงการสังเกตการณ์ระบบอย่างสมบูรณ์
- **โครงร่างหลักสูตร**: ปรับปรุงให้กล่าวถึงบทเรียนใหม่ในบทที่ 3 และ 6

#### เปลี่ยนแปลงแล้ว
- **ลำดับการเรียนรู้**: ผสานเนื้อหาด้านความปลอดภัยและการตรวจสอบติดตามเข้ากับหลักสูตรได้ดียิ่งขึ้น
- **คุณภาพเอกสาร**: ใช้มาตรฐานระดับ A ที่สอดคล้องกัน (95-97%) ในบทเรียนใหม่
- **รูปแบบสำหรับใช้งานจริง**: ครอบคลุมตั้งแต่ต้นจนจบสำหรับการปรับใช้ในองค์กร

#### ปรับปรุงแล้ว
- **ประสบการณ์นักพัฒนา**: เส้นทางที่ชัดเจนจากการพัฒนาไปสู่การตรวจสอบติดตามระบบจริง
- **มาตรฐานความปลอดภัย**: รูปแบบระดับมืออาชีพสำหรับการรับรองความถูกต้องและการจัดการข้อมูลลับ
- **การสังเกตการณ์ระบบ**: การผสานรวม Application Insights กับ AZD อย่างสมบูรณ์
- **เวิร์กโหลด AI**: การตรวจสอบติดตามเฉพาะทางสำหรับ Microsoft Foundry Models และระบบหลายเอเจนต์

#### ตรวจสอบยืนยันแล้ว
- ✅ บทเรียนทั้งหมดมีโค้ดที่ใช้งานได้อย่างสมบูรณ์ (ไม่ใช่เพียงบางส่วน)
- ✅ ไดอะแกรม Mermaid เพื่อช่วยในการเรียนรู้ด้วยภาพ (รวม 19 รูปจาก 3 บทเรียน)
- ✅ แบบฝึกหัดภาคปฏิบัติพร้อมขั้นตอนการตรวจสอบยืนยัน (รวม 9 รายการ)
- ✅ เทมเพลต Bicep ที่พร้อมใช้งานจริงและปรับใช้ได้ผ่าน `azd up`
- ✅ การวิเคราะห์ค่าใช้จ่ายและกลยุทธ์การปรับให้เหมาะสม
- ✅ คู่มือแก้ไขปัญหาและแนวทางปฏิบัติที่ดีที่สุด
- ✅ จุดตรวจสอบความรู้พร้อมคำสั่งตรวจสอบยืนยัน

#### ผลการประเมินคุณภาพเอกสาร
- **docs/pre-deployment/application-insights.md**: - คู่มือการตรวจสอบติดตามอย่างครอบคลุม
- **docs/getting-started/authsecurity.md**: - รูปแบบความปลอดภัยระดับมืออาชีพ
- **docs/pre-deployment/coordination-patterns.md**: - สถาปัตยกรรมหลายเอเจนต์ขั้นสูง
- **เนื้อหาใหม่โดยรวม**: - มาตรฐานคุณภาพสูงที่สอดคล้องกัน

#### การนำไปใช้ทางเทคนิค
- **Application Insights**: Log Analytics + telemetry แบบกำหนดเอง + การติดตามแบบกระจาย
- **การรับรองความถูกต้อง**: Managed Identity + Key Vault + รูปแบบ RBAC
- **หลายเอเจนต์**: Service Bus + Cosmos DB + Container Apps + การประสานงาน
- **การตรวจสอบติดตาม**: เมตริกสด + คิวรี Kusto + การแจ้งเตือน + แดชบอร์ด
- **การจัดการค่าใช้จ่าย**: กลยุทธ์การสุ่มตัวอย่าง นโยบายการเก็บรักษา และการควบคุมงบประมาณ

### [v3.7.0] - 2025-11-19

#### การปรับปรุงคุณภาพเอกสารและตัวอย่าง Microsoft Foundry Models ใหม่
**เวอร์ชันนี้ปรับปรุงคุณภาพเอกสารทั่วทั้งที่เก็บข้อมูล และเพิ่มตัวอย่างการปรับใช้ Microsoft Foundry Models ฉบับสมบูรณ์พร้อมอินเทอร์เฟซแชต gpt-4.1**

#### เพิ่มแล้ว
- **🤖 ตัวอย่างแชต Microsoft Foundry Models**: การปรับใช้ gpt-4.1 ฉบับสมบูรณ์พร้อมการใช้งานที่ทำงานได้ใน `examples/azure-openai-chat/`:
  - โครงสร้างพื้นฐาน Microsoft Foundry Models ฉบับสมบูรณ์ (การปรับใช้โมเดล gpt-4.1)
  - อินเทอร์เฟซแชตบรรทัดคำสั่ง Python พร้อมประวัติการสนทนา
  - การผสานรวม Key Vault เพื่อจัดเก็บคีย์ API อย่างปลอดภัย
  - การติดตามการใช้โทเค็นและการประมาณค่าใช้จ่าย
  - การจำกัดอัตราการเรียกใช้และการจัดการข้อผิดพลาด
  - README ฉบับครอบคลุมพร้อมคู่มือการปรับใช้ 35-45 นาที
  - ไฟล์พร้อมใช้งานจริง 11 ไฟล์ (เทมเพลต Bicep แอป Python และการกำหนดค่า)
- **📚 แบบฝึกหัดประกอบเอกสาร**: เพิ่มแบบฝึกหัดภาคปฏิบัติลงในคู่มือการกำหนดค่า:
  - แบบฝึกหัดที่ 1: การกำหนดค่าหลายสภาพแวดล้อม (15 นาที)
  - แบบฝึกหัดที่ 2: ฝึกจัดการข้อมูลลับ (10 นาที)
  - เกณฑ์ความสำเร็จและขั้นตอนการตรวจสอบยืนยันที่ชัดเจน
- **✅ การตรวจสอบยืนยันการปรับใช้**: เพิ่มส่วนการตรวจสอบยืนยันลงในคู่มือการปรับใช้:
  - ขั้นตอนการตรวจสอบสถานะการทำงาน
  - รายการตรวจสอบเกณฑ์ความสำเร็จ
  - ผลลัพธ์ที่คาดหวังสำหรับคำสั่งการปรับใช้ทั้งหมด
  - ข้อมูลอ้างอิงฉบับย่อสำหรับการแก้ไขปัญหา

#### ปรับปรุงเพิ่มเติม
- **examples/README.md**: ปรับปรุงให้มีคุณภาพระดับ A (93%):
  - เพิ่ม azure-openai-chat ในส่วนที่เกี่ยวข้องทั้งหมด
  - ปรับจำนวนตัวอย่างภายในจาก 3 เป็น 4
  - เพิ่มลงในตารางตัวอย่างแอปพลิเคชัน AI
  - ผสานเข้ากับส่วนเริ่มต้นอย่างรวดเร็วสำหรับผู้ใช้ระดับกลาง
  - เพิ่มลงในส่วนเทมเพลต Microsoft Foundry
  - ปรับปรุงเมทริกซ์เปรียบเทียบและส่วนค้นหาเทคโนโลยี
- **คุณภาพเอกสาร**: ปรับปรุงจาก B+ (87%) → A- (92%) ในโฟลเดอร์ docs:
  - เพิ่มผลลัพธ์ที่คาดหวังให้กับตัวอย่างคำสั่งสำคัญ
  - เพิ่มขั้นตอนการตรวจสอบสำหรับการเปลี่ยนแปลงการกำหนดค่า
  - เพิ่มประสิทธิภาพการเรียนรู้แบบลงมือปฏิบัติด้วยแบบฝึกหัดที่นำไปใช้ได้จริง

#### เปลี่ยนแปลง
- **ลำดับการเรียนรู้**: ผสานตัวอย่าง AI สำหรับผู้เรียนระดับกลางได้ดียิ่งขึ้น
- **โครงสร้างเอกสาร**: แบบฝึกหัดที่นำไปปฏิบัติได้มากขึ้น พร้อมผลลัพธ์ที่ชัดเจน
- **กระบวนการตรวจสอบ**: เพิ่มเกณฑ์ความสำเร็จที่ชัดเจนในเวิร์กโฟลว์สำคัญ

#### ปรับปรุง
- **ประสบการณ์นักพัฒนา**: การปรับใช้ Microsoft Foundry Models ใช้เวลา 35-45 นาที (เทียบกับ 60-90 นาทีสำหรับทางเลือกที่ซับซ้อน)
- **ความโปร่งใสด้านค่าใช้จ่าย**: ประมาณการค่าใช้จ่ายที่ชัดเจน ($50-200/เดือน) สำหรับตัวอย่าง Microsoft Foundry Models
- **เส้นทางการเรียนรู้**: นักพัฒนา AI มีจุดเริ่มต้นที่ชัดเจนด้วย azure-openai-chat
- **มาตรฐานเอกสาร**: ผลลัพธ์ที่คาดหวังและขั้นตอนการตรวจสอบมีความสม่ำเสมอ

#### ตรวจสอบแล้ว
- ✅ ตัวอย่าง Microsoft Foundry Models ทำงานได้อย่างสมบูรณ์ด้วย `azd up`
- ✅ ไฟล์การนำไปใช้งานทั้ง 11 ไฟล์มีไวยากรณ์ถูกต้อง
- ✅ คำแนะนำใน README ตรงกับประสบการณ์การปรับใช้จริง
- ✅ อัปเดตลิงก์เอกสารในตำแหน่งต่าง ๆ มากกว่า 8 แห่ง
- ✅ ดัชนีตัวอย่างแสดงตัวอย่างภายในเครื่องทั้ง 4 รายการได้ถูกต้อง
- ✅ ไม่มีลิงก์ภายนอกซ้ำในตาราง
- ✅ การอ้างอิงการนำทางทั้งหมดถูกต้อง

#### การนำไปใช้งานทางเทคนิค
- **สถาปัตยกรรม Microsoft Foundry Models**: รูปแบบ gpt-4.1 + Key Vault + Container Apps
- **ความปลอดภัย**: พร้อมใช้งาน Managed Identity และจัดเก็บข้อมูลลับใน Key Vault
- **การตรวจสอบและติดตาม**: ผสานการทำงานกับ Application Insights
- **การจัดการค่าใช้จ่าย**: ติดตามโทเค็นและปรับการใช้งานให้เหมาะสม
- **การปรับใช้**: ใช้คำสั่ง `azd up` เพียงคำสั่งเดียวเพื่อตั้งค่าทั้งหมด

### [v3.6.0] - 2025-11-19

#### การอัปเดตครั้งสำคัญ: ตัวอย่างการปรับใช้ Container App
**เวอร์ชันนี้เพิ่มตัวอย่างการปรับใช้แอปพลิเคชันคอนเทนเนอร์ที่ครอบคลุมและพร้อมใช้งานจริง โดยใช้ Azure Developer CLI (AZD) พร้อมเอกสารประกอบฉบับสมบูรณ์และการผสานเข้ากับเส้นทางการเรียนรู้**

#### เพิ่ม
- **🚀 ตัวอย่าง Container App**: เพิ่มตัวอย่างภายในเครื่องใหม่ใน `examples/container-app/`:
  - [คู่มือหลัก](examples/container-app/README.md): ภาพรวมฉบับสมบูรณ์ของการปรับใช้คอนเทนเนอร์ การเริ่มต้นอย่างรวดเร็ว การใช้งานจริง และรูปแบบขั้นสูง
  - [Flask API แบบง่าย](../../examples/container-app/simple-flask-api): REST API ที่เหมาะสำหรับผู้เริ่มต้น พร้อมการปรับขนาดลงเป็นศูนย์ การตรวจสอบสถานะ การติดตาม และการแก้ไขปัญหา
  - [สถาปัตยกรรมไมโครเซอร์วิส](../../examples/container-app/microservices): การปรับใช้หลายบริการที่พร้อมใช้งานจริง (API Gateway, Product, Order, User, Notification), การส่งข้อความแบบอะซิงโครนัส, Service Bus, Cosmos DB, Azure SQL, การติดตามแบบกระจาย, การปรับใช้แบบ blue-green/canary
- **แนวทางปฏิบัติที่ดีที่สุด**: คำแนะนำด้านความปลอดภัย การตรวจสอบและติดตาม การปรับค่าใช้จ่ายให้เหมาะสม และ CI/CD สำหรับเวิร์กโหลดแบบคอนเทนเนอร์
- **ตัวอย่างโค้ด**: `azure.yaml` ฉบับสมบูรณ์ เทมเพลต Bicep และการนำบริการไปใช้ในหลายภาษา (Python, Node.js, C#, Go)
- **การทดสอบและการแก้ไขปัญหา**: สถานการณ์การทดสอบตั้งแต่ต้นจนจบ คำสั่งตรวจสอบและติดตาม และคำแนะนำในการแก้ไขปัญหา

#### เปลี่ยนแปลง
- **README.md**: อัปเดตเพื่อแสดงและเชื่อมโยงไปยังตัวอย่าง container app ใหม่ในหัวข้อ "ตัวอย่างภายในเครื่อง - แอปพลิเคชันคอนเทนเนอร์"
- **examples/README.md**: อัปเดตเพื่อเน้นตัวอย่าง container app เพิ่มรายการในตารางเปรียบเทียบ และปรับปรุงการอ้างอิงเทคโนโลยี/สถาปัตยกรรม
- **โครงร่างหลักสูตรและคู่มือการศึกษา**: อัปเดตเพื่ออ้างอิงตัวอย่าง container app ใหม่และรูปแบบการปรับใช้ในบทที่เกี่ยวข้อง

#### ตรวจสอบแล้ว
- ✅ ตัวอย่างใหม่ทั้งหมดสามารถปรับใช้ได้ด้วย `azd up` และเป็นไปตามแนวทางปฏิบัติที่ดีที่สุด
- ✅ อัปเดตลิงก์เชื่อมโยงระหว่างเอกสารและการนำทางแล้ว
- ✅ ตัวอย่างครอบคลุมสถานการณ์ตั้งแต่ระดับเริ่มต้นไปจนถึงขั้นสูง รวมถึงไมโครเซอร์วิสที่พร้อมใช้งานจริง

#### หมายเหตุ
- **ขอบเขต**: เฉพาะเอกสารและตัวอย่างภาษาอังกฤษ
- **ขั้นตอนถัดไป**: เพิ่มรูปแบบคอนเทนเนอร์ขั้นสูงและระบบอัตโนมัติ CI/CD ในรุ่นต่อ ๆ ไป

### [v3.5.0] - 2025-11-19

#### การเปลี่ยนชื่อผลิตภัณฑ์: Microsoft Foundry
**เวอร์ชันนี้ดำเนินการเปลี่ยนชื่อผลิตภัณฑ์อย่างครอบคลุมจาก "Microsoft Foundry" เป็น "Microsoft Foundry" ในเอกสารภาษาอังกฤษทั้งหมด เพื่อให้สอดคล้องกับการเปลี่ยนชื่ออย่างเป็นทางการของ Microsoft**

#### เปลี่ยนแปลง
- **🔄 อัปเดตชื่อผลิตภัณฑ์**: เปลี่ยนชื่อทั้งหมดจาก "Microsoft Foundry" เป็น "Microsoft Foundry"
  - อัปเดตการอ้างอิงทั้งหมดในเอกสารภาษาอังกฤษในโฟลเดอร์ `docs/`
  - เปลี่ยนชื่อโฟลเดอร์: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - เปลี่ยนชื่อไฟล์: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - รวมอัปเดตการอ้างอิงเนื้อหา 23 แห่งในไฟล์เอกสาร 7 ไฟล์

- **📁 การเปลี่ยนแปลงโครงสร้างโฟลเดอร์**:
  - เปลี่ยนชื่อ `docs/ai-foundry/` เป็น `docs/microsoft-foundry/`
  - อัปเดตการอ้างอิงข้ามทั้งหมดให้สอดคล้องกับโครงสร้างโฟลเดอร์ใหม่
  - ตรวจสอบลิงก์การนำทางในเอกสารทั้งหมดแล้ว

- **📄 การเปลี่ยนชื่อไฟล์**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - อัปเดตลิงก์ภายในทั้งหมดให้อ้างอิงชื่อไฟล์ใหม่

#### ไฟล์ที่อัปเดต
- **เอกสารประกอบบทเรียน** (7 ไฟล์):
  - `docs/microsoft-foundry/ai-model-deployment.md` - อัปเดตลิงก์การนำทาง 3 รายการ
  - `docs/microsoft-foundry/ai-workshop-lab.md` - อัปเดตการอ้างอิงชื่อผลิตภัณฑ์ 4 แห่ง
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - ใช้ Microsoft Foundry อยู่แล้ว (จากการอัปเดตก่อนหน้า)
  - `docs/microsoft-foundry/production-ai-practices.md` - อัปเดตการอ้างอิง 3 แห่ง (ภาพรวม ข้อเสนอแนะจากชุมชน เอกสารประกอบ)
  - `docs/getting-started/azd-basics.md` - อัปเดตลิงก์อ้างอิงข้าม 4 รายการ
  - `docs/getting-started/first-project.md` - อัปเดตลิงก์การนำทางบทเรียน 2 รายการ
  - `docs/getting-started/installation.md` - อัปเดตลิงก์ไปยังบทถัดไป 2 รายการ
  - `docs/troubleshooting/ai-troubleshooting.md` - อัปเดตการอ้างอิง 3 แห่ง (การนำทาง ชุมชน Discord)
  - `docs/troubleshooting/common-issues.md` - อัปเดตลิงก์การนำทาง 1 รายการ
  - `docs/troubleshooting/debugging.md` - อัปเดตลิงก์การนำทาง 1 รายการ

- **ไฟล์โครงสร้างหลักสูตร** (2 ไฟล์):
  - `README.md` - อัปเดตการอ้างอิง 17 แห่ง (ภาพรวมหลักสูตร ชื่อบทเรียน ส่วนเทมเพลต ข้อมูลเชิงลึกจากชุมชน)
  - `course-outline.md` - อัปเดตการอ้างอิง 14 แห่ง (ภาพรวม วัตถุประสงค์การเรียนรู้ ทรัพยากรประจำบท)

#### ตรวจสอบแล้ว
- ✅ ไม่มีการอ้างอิงเส้นทางโฟลเดอร์ "ai-foundry" ที่ยังหลงเหลือในเอกสารภาษาอังกฤษ
- ✅ ไม่มีการอ้างอิงชื่อผลิตภัณฑ์ "Microsoft Foundry" ที่ยังหลงเหลือในเอกสารภาษาอังกฤษ
- ✅ ลิงก์การนำทางทั้งหมดใช้งานได้กับโครงสร้างโฟลเดอร์ใหม่
- ✅ เปลี่ยนชื่อไฟล์และโฟลเดอร์เรียบร้อยแล้ว
- ✅ ตรวจสอบการอ้างอิงข้ามระหว่างบทเรียนแล้ว

#### หมายเหตุ
- **ขอบเขต**: ใช้การเปลี่ยนแปลงกับเอกสารภาษาอังกฤษในโฟลเดอร์ `docs/` เท่านั้น
- **คำแปล**: ไม่มีการอัปเดตโฟลเดอร์คำแปล (`translations/`) ในเวอร์ชันนี้
- **เวิร์กช็อป**: ไม่มีการอัปเดตสื่อเวิร์กช็อป (`workshop/`) ในเวอร์ชันนี้
- **ตัวอย่าง**: ไฟล์ตัวอย่างอาจยังอ้างอิงชื่อเดิม (จะดำเนินการในการอัปเดตครั้งต่อไป)
- **ลิงก์ภายนอก**: URL ภายนอกและการอ้างอิงที่เก็บ GitHub ยังคงเดิม

#### คู่มือการย้ายสำหรับผู้ร่วมพัฒนา
หากคุณมีสาขาในเครื่องหรือเอกสารที่อ้างอิงโครงสร้างเดิม:
1. อัปเดตการอ้างอิงโฟลเดอร์: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. อัปเดตการอ้างอิงไฟล์: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. แทนที่ชื่อผลิตภัณฑ์: "Microsoft Foundry" → "Microsoft Foundry"
4. ตรวจสอบว่าลิงก์เอกสารภายในทั้งหมดยังใช้งานได้

---

### [v3.4.0] - 2025-10-24

#### การปรับปรุงตัวอย่างโครงสร้างพื้นฐานและการตรวจสอบ
**เวอร์ชันนี้เพิ่มการรองรับอย่างครอบคลุมสำหรับฟีเจอร์ตัวอย่างใหม่ของ Azure Developer CLI และปรับปรุงประสบการณ์ผู้ใช้เวิร์กช็อป**

#### เพิ่ม
- **🧪 เอกสารประกอบฟีเจอร์ azd provision --preview**: ครอบคลุมความสามารถใหม่ในการแสดงตัวอย่างโครงสร้างพื้นฐานอย่างละเอียด
  - ข้อมูลอ้างอิงคำสั่งและตัวอย่างการใช้งานในเอกสารสรุป
  - ผสานรายละเอียดเข้ากับคู่มือการจัดเตรียมทรัพยากร พร้อมกรณีใช้งานและประโยชน์
  - ผสานการตรวจสอบก่อนเริ่มงานเพื่อให้ตรวจสอบการปรับใช้ได้อย่างปลอดภัยยิ่งขึ้น
  - อัปเดตคู่มือเริ่มต้นใช้งานด้วยแนวปฏิบัติการปรับใช้ที่ให้ความสำคัญกับความปลอดภัย
- **🚧 แบนเนอร์แสดงสถานะเวิร์กช็อป**: แบนเนอร์ HTML แบบมืออาชีพที่ระบุสถานะการพัฒนาเวิร์กช็อป
  - ออกแบบด้วยการไล่ระดับสีและสัญลักษณ์การก่อสร้างเพื่อสื่อสารกับผู้ใช้อย่างชัดเจน
  - ระบุเวลาอัปเดตล่าสุดเพื่อความโปร่งใส
  - ออกแบบให้รองรับการแสดงผลบนอุปกรณ์เคลื่อนที่ทุกประเภท

#### ปรับปรุงเพิ่มเติม
- **ความปลอดภัยของโครงสร้างพื้นฐาน**: ผสานฟังก์ชันแสดงตัวอย่างไว้ในเอกสารการปรับใช้ตลอดทั้งชุด
- **การตรวจสอบก่อนปรับใช้**: ตอนนี้สคริปต์อัตโนมัติรวมการทดสอบแสดงตัวอย่างโครงสร้างพื้นฐานแล้ว
- **เวิร์กโฟลว์นักพัฒนา**: อัปเดตลำดับคำสั่งให้รวมการแสดงตัวอย่างเป็นแนวทางปฏิบัติที่ดีที่สุด
- **ประสบการณ์เวิร์กช็อป**: แจ้งความคาดหวังเกี่ยวกับสถานะการพัฒนาเนื้อหาให้ผู้ใช้ทราบอย่างชัดเจน

#### เปลี่ยนแปลง
- **แนวทางปฏิบัติที่ดีที่สุดในการปรับใช้**: แนะนำเวิร์กโฟลว์ที่แสดงตัวอย่างก่อนเป็นแนวทางหลัก
- **ลำดับเนื้อหาเอกสาร**: ย้ายการตรวจสอบโครงสร้างพื้นฐานให้เร็วขึ้นในกระบวนการเรียนรู้
- **การนำเสนอเวิร์กช็อป**: สื่อสารสถานะอย่างมืออาชีพ พร้อมกำหนดการพัฒนาที่ชัดเจน

#### ปรับปรุง
- **แนวทางที่ให้ความสำคัญกับความปลอดภัย**: ขณะนี้สามารถตรวจสอบการเปลี่ยนแปลงโครงสร้างพื้นฐานก่อนปรับใช้ได้
- **การทำงานร่วมกันเป็นทีม**: แชร์ผลการแสดงตัวอย่างเพื่อตรวจทานและอนุมัติได้
- **การตระหนักถึงค่าใช้จ่าย**: เข้าใจค่าใช้จ่ายของทรัพยากรได้ดียิ่งขึ้นก่อนจัดเตรียมทรัพยากร
- **การลดความเสี่ยง**: ลดความล้มเหลวในการปรับใช้ด้วยการตรวจสอบล่วงหน้า

#### การนำไปใช้งานทางเทคนิค
- **การผสานหลายเอกสาร**: จัดทำเอกสารฟีเจอร์แสดงตัวอย่างไว้ในไฟล์สำคัญ 4 ไฟล์
- **รูปแบบคำสั่ง**: ใช้ไวยากรณ์และตัวอย่างที่สอดคล้องกันตลอดเอกสาร
- **การผสานแนวทางปฏิบัติที่ดีที่สุด**: รวมการแสดงตัวอย่างไว้ในเวิร์กโฟลว์และสคริปต์การตรวจสอบ
- **ตัวบ่งชี้ภาพ**: ทำเครื่องหมายฟีเจอร์ใหม่อย่างชัดเจนเพื่อให้ค้นพบได้ง่าย

#### โครงสร้างพื้นฐานเวิร์กช็อป
- **การสื่อสารสถานะ**: แบนเนอร์ HTML แบบมืออาชีพพร้อมการจัดรูปแบบไล่ระดับสี
- **ประสบการณ์ผู้ใช้**: แสดงสถานะการพัฒนาอย่างชัดเจนเพื่อป้องกันความสับสน
- **การนำเสนออย่างมืออาชีพ**: รักษาความน่าเชื่อถือของที่เก็บ พร้อมแจ้งความคาดหวังให้ชัดเจน
- **ความโปร่งใสของกำหนดการ**: ระบุเวลาอัปเดตล่าสุดในเดือนตุลาคม 2025 เพื่อแสดงความรับผิดชอบ

### [v3.3.0] - 2025-09-24

#### ปรับปรุงสื่อเวิร์กช็อปและประสบการณ์การเรียนรู้แบบโต้ตอบ
**เวอร์ชันนี้เพิ่มสื่อเวิร์กช็อปที่ครอบคลุม พร้อมคู่มือแบบโต้ตอบบนเบราว์เซอร์และเส้นทางการเรียนรู้ที่มีโครงสร้าง**

#### เพิ่ม
- **🎥 คู่มือเวิร์กช็อปแบบโต้ตอบ**: ประสบการณ์เวิร์กช็อปบนเบราว์เซอร์ พร้อมความสามารถในการแสดงตัวอย่างด้วย MkDocs
- **📝 คำแนะนำเวิร์กช็อปแบบมีโครงสร้าง**: เส้นทางการเรียนรู้แบบมีผู้แนะนำ 7 ขั้นตอน ตั้งแต่การสำรวจไปจนถึงการปรับแต่ง
  - 0-Introduction: ภาพรวมและการตั้งค่าเวิร์กช็อป
  - 1-Select-AI-Template: การสำรวจและเลือกเทมเพลต
  - 2-Validate-AI-Template: ขั้นตอนการปรับใช้และตรวจสอบ
  - 3-Deconstruct-AI-Template: ทำความเข้าใจสถาปัตยกรรมของเทมเพลต
  - 4-Configure-AI-Template: การกำหนดค่าและการปรับแต่ง
  - 5-Customize-AI-Template: การแก้ไขและปรับเปลี่ยนขั้นสูง
  - 6-Teardown-Infrastructure: การล้างข้อมูลและการจัดการทรัพยากร
  - 7-Wrap-up: สรุปและขั้นตอนถัดไป
- **🛠️ เครื่องมือเวิร์กช็อป**: การกำหนดค่า MkDocs พร้อมธีม Material เพื่อยกระดับประสบการณ์การเรียนรู้
- **🎯 เส้นทางการเรียนรู้แบบลงมือปฏิบัติ**: วิธีการ 3 ขั้นตอน (การสำรวจ → การปรับใช้ → การปรับแต่ง)
- **📱 การผสาน GitHub Codespaces**: ตั้งค่าสภาพแวดล้อมการพัฒนาได้อย่างราบรื่น

#### ปรับปรุงเพิ่มเติม
- **ห้องปฏิบัติการเวิร์กช็อป AI**: ขยายให้เป็นประสบการณ์การเรียนรู้แบบมีโครงสร้างที่ครอบคลุม ใช้เวลา 2-3 ชั่วโมง
- **เอกสารเวิร์กช็อป**: นำเสนออย่างมืออาชีพ พร้อมการนำทางและสื่อภาพประกอบ
- **ลำดับการเรียนรู้**: คำแนะนำทีละขั้นตอนที่ชัดเจน ตั้งแต่การเลือกเทมเพลตไปจนถึงการปรับใช้จริง
- **ประสบการณ์นักพัฒนา**: ผสานเครื่องมือเพื่อทำให้เวิร์กโฟลว์การพัฒนาคล่องตัวยิ่งขึ้น

#### ปรับปรุง
- **การเข้าถึง**: อินเทอร์เฟซบนเบราว์เซอร์พร้อมการค้นหา ฟังก์ชันคัดลอก และสลับธีม
- **การเรียนรู้ตามจังหวะของตนเอง**: โครงสร้างเวิร์กช็อปที่ยืดหยุ่น รองรับความเร็วในการเรียนรู้ที่แตกต่างกัน
- **การประยุกต์ใช้จริง**: สถานการณ์การปรับใช้เทมเพลต AI ในโลกแห่งความเป็นจริง
- **การผสานชุมชน**: ผสาน Discord เพื่อรองรับและส่งเสริมการทำงานร่วมกันในเวิร์กช็อป

#### ฟีเจอร์เวิร์กช็อป
- **การค้นหาในตัว**: ค้นหาคำสำคัญและบทเรียนได้อย่างรวดเร็ว
- **บล็อกโค้ดที่คัดลอกได้**: เลื่อนเมาส์เพื่อคัดลอกตัวอย่างโค้ดทั้งหมด
- **สลับธีม**: รองรับโหมดมืด/สว่างตามความต้องการ
- **สื่อภาพประกอบ**: ภาพหน้าจอและแผนภาพเพื่อช่วยให้เข้าใจได้ดียิ่งขึ้น
- **การผสานความช่วยเหลือ**: เข้าถึง Discord ได้โดยตรงเพื่อรับความช่วยเหลือจากชุมชน

### [v3.2.0] - 2025-09-17

#### ปรับโครงสร้างการนำทางครั้งใหญ่และระบบการเรียนรู้ตามบท
**เวอร์ชันนี้เพิ่มโครงสร้างการเรียนรู้ตามบทอย่างครอบคลุม พร้อมปรับปรุงการนำทางทั่วทั้งที่เก็บ**

#### เพิ่ม
- **📚 ระบบการเรียนรู้ตามบท**: ปรับโครงสร้างหลักสูตรทั้งหมดเป็น 8 บทเรียนตามลำดับขั้น
  - บทที่ 1: พื้นฐานและเริ่มต้นอย่างรวดเร็ว (⭐ - 30-45 นาที)
  - บทที่ 2: การพัฒนาที่ให้ AI เป็นหลัก (⭐⭐ - 1-2 ชั่วโมง)
  - บทที่ 3: การกำหนดค่าและการรับรองความถูกต้อง (⭐⭐ - 45-60 นาที)
  - บทที่ 4: โครงสร้างพื้นฐานในรูปแบบโค้ดและการปรับใช้ (⭐⭐⭐ - 1-1.5 ชั่วโมง)
  - บทที่ 5: โซลูชัน AI แบบหลายเอเจนต์ (⭐⭐⭐⭐ - 2-3 ชั่วโมง)
  - บทที่ 6: การตรวจสอบและวางแผนก่อนการปรับใช้ (⭐⭐ - 1 ชั่วโมง)
  - บทที่ 7: การแก้ไขปัญหาและการดีบัก (⭐⭐ - 1-1.5 ชั่วโมง)
  - บทที่ 8: รูปแบบสำหรับการใช้งานจริงและองค์กร (⭐⭐⭐⭐ - 2-3 ชั่วโมง)
- **📚 ระบบการนำทางที่ครอบคลุม**: ส่วนหัวและท้ายสำหรับการนำทางที่สอดคล้องกันในเอกสารทั้งหมด
- **🎯 การติดตามความคืบหน้า**: รายการตรวจสอบการเรียนจบหลักสูตรและระบบยืนยันการเรียนรู้
- **🗺️ คำแนะนำเส้นทางการเรียนรู้**: จุดเริ่มต้นที่ชัดเจนสำหรับระดับประสบการณ์และเป้าหมายที่แตกต่างกัน
- **🔗 การนำทางด้วยการอ้างอิงข้าม**: เชื่อมโยงบทเรียนที่เกี่ยวข้องและบทเรียนที่ต้องเรียนก่อนหน้าไว้อย่างชัดเจน

#### ปรับปรุงเพิ่มเติม
- **โครงสร้าง README**: ปรับเป็นแพลตฟอร์มการเรียนรู้แบบมีโครงสร้าง โดยจัดระเบียบตามบทเรียน
- **การนำทางเอกสาร**: ขณะนี้ทุกหน้ามีบริบทของบทเรียนและคำแนะนำลำดับความก้าวหน้า
- **การจัดระเบียบเทมเพลต**: จัดตัวอย่างและเทมเพลตให้สอดคล้องกับบทเรียนที่เหมาะสม
- **การผสานทรัพยากร**: เชื่อมโยงเอกสารสรุป คำถามที่พบบ่อย และคู่มือการศึกษากับบทเรียนที่เกี่ยวข้อง
- **การผสานเวิร์กช็อป**: จัดห้องปฏิบัติการแบบลงมือทำให้สอดคล้องกับวัตถุประสงค์การเรียนรู้ของหลายบทเรียน

#### เปลี่ยนแปลง
- **ลำดับการเรียนรู้**: เปลี่ยนจากเอกสารแบบเรียงลำดับเป็นการเรียนรู้ที่ยืดหยุ่นตามบท
- **ตำแหน่งการกำหนดค่า**: ย้ายคู่มือการกำหนดค่าไปเป็นบทที่ 3 เพื่อให้ลำดับการเรียนรู้ดียิ่งขึ้น
- **การผสานเนื้อหา AI**: ผสานเนื้อหาเฉพาะด้าน AI ตลอดเส้นทางการเรียนรู้ได้ดียิ่งขึ้น
- **เนื้อหาสำหรับการใช้งานจริง**: รวบรวมรูปแบบขั้นสูงไว้ในบทที่ 8 สำหรับผู้เรียนระดับองค์กร

#### ปรับปรุงแล้ว
- **ประสบการณ์ผู้ใช้**: มีเกล็ดขนมปังนำทางที่ชัดเจนและตัวบ่งชี้ความคืบหน้าของบท
- **การช่วยการเข้าถึง**: รูปแบบการนำทางที่สอดคล้องกันเพื่อให้ไปยังเนื้อหาต่าง ๆ ของหลักสูตรได้ง่ายขึ้น
- **การนำเสนออย่างมืออาชีพ**: โครงสร้างหลักสูตรในรูปแบบมหาวิทยาลัย เหมาะสำหรับการฝึกอบรมทางวิชาการและในองค์กร
- **ประสิทธิภาพการเรียนรู้**: ลดเวลาในการค้นหาเนื้อหาที่เกี่ยวข้องด้วยการจัดระเบียบที่ดีขึ้น

#### การนำไปใช้ทางเทคนิค
- **ส่วนหัวสำหรับการนำทาง**: ปรับมาตรฐานการนำทางระหว่างบทในไฟล์เอกสารกว่า 40 ไฟล์
- **การนำทางส่วนท้าย**: แนวทางความคืบหน้าและตัวบ่งชี้การเรียนจบบทที่สอดคล้องกัน
- **การเชื่อมโยงข้ามเนื้อหา**: ระบบลิงก์ภายในที่ครอบคลุมเพื่อเชื่อมโยงแนวคิดที่เกี่ยวข้อง
- **การจับคู่บท**: เชื่อมโยงเทมเพลตและตัวอย่างกับวัตถุประสงค์การเรียนรู้อย่างชัดเจน

#### การปรับปรุงคู่มือการเรียน
- **📚 วัตถุประสงค์การเรียนรู้ที่ครอบคลุม**: ปรับโครงสร้างคู่มือการเรียนใหม่ให้สอดคล้องกับระบบ 8 บท
- **🎯 การประเมินตามบท**: แต่ละบทมีวัตถุประสงค์การเรียนรู้และแบบฝึกหัดเชิงปฏิบัติเฉพาะ
- **📋 การติดตามความคืบหน้า**: ตารางการเรียนรู้รายสัปดาห์พร้อมผลลัพธ์ที่วัดผลได้และรายการตรวจสอบการเรียนจบ
- **❓ คำถามประเมินผล**: คำถามตรวจสอบความรู้สำหรับแต่ละบท พร้อมผลลัพธ์ระดับมืออาชีพ
- **🛠️ แบบฝึกหัดเชิงปฏิบัติ**: กิจกรรมลงมือทำพร้อมสถานการณ์การติดตั้งใช้งานจริงและการแก้ไขปัญหา
- **📊 พัฒนาการของทักษะ**: เส้นทางพัฒนาจากแนวคิดพื้นฐานไปสู่รูปแบบระดับองค์กรอย่างชัดเจน โดยมุ่งเน้นการพัฒนาอาชีพ
- **🎓 กรอบการรับรอง**: ผลลัพธ์การพัฒนาวิชาชีพและระบบการยอมรับจากชุมชน
- **⏱️ การจัดการกรอบเวลา**: แผนการเรียนรู้ 10 สัปดาห์ที่มีโครงสร้าง พร้อมการตรวจสอบหมุดหมายความสำเร็จ

### [v3.1.0] - 2025-09-17

#### ยกระดับโซลูชัน AI แบบหลายเอเจนต์
**เวอร์ชันนี้ปรับปรุงโซลูชันค้าปลีกแบบหลายเอเจนต์ให้ดีขึ้นด้วยการตั้งชื่อเอเจนต์ที่ชัดเจนยิ่งขึ้นและปรับปรุงเอกสารประกอบ**

#### เปลี่ยนแปลง
- **คำศัพท์เกี่ยวกับหลายเอเจนต์**: เปลี่ยน "Cora agent" เป็น "Customer agent" ตลอดทั้งโซลูชันค้าปลีกแบบหลายเอเจนต์ เพื่อให้เข้าใจได้ชัดเจนยิ่งขึ้น
- **สถาปัตยกรรมเอเจนต์**: อัปเดตเอกสาร เทมเพลต ARM และตัวอย่างโค้ดทั้งหมดให้ใช้ชื่อ "Customer agent" อย่างสอดคล้องกัน
- **ตัวอย่างการกำหนดค่า**: ปรับรูปแบบการกำหนดค่าเอเจนต์ให้ทันสมัยด้วยหลักเกณฑ์การตั้งชื่อที่อัปเดต
- **ความสอดคล้องของเอกสาร**: ตรวจสอบให้แน่ใจว่าการอ้างอิงทั้งหมดใช้ชื่อเอเจนต์ที่เป็นมืออาชีพและสื่อความหมาย

#### ยกระดับ
- **แพ็กเกจเทมเพลต ARM**: อัปเดต retail-multiagent-arm-template ให้มีการอ้างอิง Customer agent
- **ไดอะแกรมสถาปัตยกรรม**: ปรับปรุงไดอะแกรม Mermaid ด้วยชื่อเอเจนต์ที่อัปเดต
- **ตัวอย่างโค้ด**: คลาส Python และตัวอย่างการนำไปใช้ใช้ชื่อ CustomerAgent แล้ว
- **ตัวแปรสภาพแวดล้อม**: อัปเดตสคริปต์การติดตั้งใช้งานทั้งหมดให้ใช้รูปแบบ CUSTOMER_AGENT_NAME

#### ปรับปรุงแล้ว
- **ประสบการณ์นักพัฒนา**: บทบาทและความรับผิดชอบของเอเจนต์ในเอกสารชัดเจนยิ่งขึ้น
- **ความพร้อมสำหรับการใช้งานจริง**: สอดคล้องกับหลักเกณฑ์การตั้งชื่อระดับองค์กรได้ดียิ่งขึ้น
- **สื่อการเรียนรู้**: การตั้งชื่อเอเจนต์ที่เข้าใจง่ายขึ้นเพื่อวัตถุประสงค์ทางการศึกษา
- **ความสะดวกในการใช้เทมเพลต**: ทำความเข้าใจฟังก์ชันของเอเจนต์และรูปแบบการติดตั้งใช้งานได้ง่ายขึ้น

#### รายละเอียดทางเทคนิค
- อัปเดตไดอะแกรมสถาปัตยกรรม Mermaid ให้มีการอ้างอิง CustomerAgent
- เปลี่ยนชื่อคลาส CoraAgent เป็น CustomerAgent ในตัวอย่าง Python
- แก้ไขการกำหนดค่า JSON ในเทมเพลต ARM ให้ใช้ประเภทเอเจนต์ "customer"
- อัปเดตตัวแปรสภาพแวดล้อมจาก CORA_AGENT_* เป็นรูปแบบ CUSTOMER_AGENT_*
- ปรับปรุงคำสั่งการติดตั้งใช้งานและการกำหนดค่าคอนเทนเนอร์ทั้งหมด

### [v3.0.0] - 2025-09-12

#### การเปลี่ยนแปลงหลัก - มุ่งเน้นนักพัฒนา AI และผสานรวม Microsoft Foundry
**เวอร์ชันนี้ปรับเปลี่ยนที่เก็บให้เป็นแหล่งเรียนรู้ด้าน AI อย่างครอบคลุม พร้อมการผสานรวม Microsoft Foundry**

#### เพิ่ม
- **🤖 เส้นทางการเรียนรู้ที่เน้น AI เป็นหลัก**: ปรับโครงสร้างทั้งหมดโดยให้ความสำคัญกับนักพัฒนาและวิศวกร AI
- **คู่มือการผสานรวม Microsoft Foundry**: เอกสารประกอบอย่างครอบคลุมสำหรับการเชื่อมต่อ AZD กับบริการ Microsoft Foundry
- **รูปแบบการติดตั้งใช้งานโมเดล AI**: คู่มือโดยละเอียดที่ครอบคลุมการเลือกโมเดล การกำหนดค่า และกลยุทธ์การติดตั้งใช้งานจริง
- **เวิร์กช็อปปฏิบัติการ AI**: เวิร์กช็อปลงมือทำ 2-3 ชั่วโมงสำหรับแปลงแอปพลิเคชัน AI ให้เป็นโซลูชันที่ติดตั้งใช้งานด้วย AZD ได้
- **แนวทางปฏิบัติที่ดีที่สุดสำหรับ AI ในการใช้งานจริง**: รูปแบบที่พร้อมใช้งานระดับองค์กรสำหรับการปรับขนาด การตรวจสอบ และการรักษาความปลอดภัยเวิร์กโหลด AI
- **คู่มือการแก้ไขปัญหาเฉพาะด้าน AI**: แนวทางแก้ไขปัญหาอย่างครอบคลุมสำหรับ Microsoft Foundry Models, Cognitive Services และปัญหาการติดตั้งใช้งาน AI
- **แกลเลอรีเทมเพลต AI**: คอลเลกชันเทมเพลต Microsoft Foundry ที่คัดสรรมา พร้อมระดับความซับซ้อน
- **เอกสารประกอบเวิร์กช็อป**: โครงสร้างเวิร์กช็อปครบถ้วน พร้อมห้องปฏิบัติการลงมือทำและเอกสารอ้างอิง

#### ยกระดับ
- **โครงสร้าง README**: มุ่งเน้นนักพัฒนา AI พร้อมข้อมูลความสนใจจากชุมชน 45% จาก Microsoft Foundry Discord
- **เส้นทางการเรียนรู้**: มีเส้นทางเฉพาะสำหรับนักพัฒนา AI ควบคู่กับเส้นทางดั้งเดิมสำหรับนักเรียนและวิศวกร DevOps
- **คำแนะนำเทมเพลต**: เทมเพลต AI ที่คัดสรรมา เช่น azure-search-openai-demo, contoso-chat และ openai-chat-app-quickstart
- **การผสานรวมชุมชน**: ยกระดับการสนับสนุนชุมชน Discord ด้วยช่องทางและการพูดคุยเฉพาะด้าน AI

#### มุ่งเน้นด้านความปลอดภัยและการใช้งานจริง
- **รูปแบบ Managed Identity**: การกำหนดค่าการตรวจสอบสิทธิ์และความปลอดภัยเฉพาะด้าน AI
- **การปรับต้นทุนให้เหมาะสม**: การติดตามการใช้โทเค็นและการควบคุมงบประมาณสำหรับเวิร์กโหลด AI
- **การติดตั้งใช้งานหลายภูมิภาค**: กลยุทธ์สำหรับการติดตั้งใช้งานแอปพลิเคชัน AI ทั่วโลก
- **การตรวจสอบประสิทธิภาพ**: เมตริกเฉพาะด้าน AI และการผสานรวม Application Insights

#### คุณภาพเอกสาร
- **โครงสร้างหลักสูตรแบบลำดับขั้น**: ลำดับการเรียนรู้ที่เป็นเหตุเป็นผลตั้งแต่ผู้เริ่มต้นไปจนถึงรูปแบบการติดตั้งใช้งาน AI ขั้นสูง
- **URL ที่ตรวจสอบแล้ว**: ตรวจสอบลิงก์ที่เก็บภายนอกทั้งหมดแล้วและสามารถเข้าถึงได้
- **เอกสารอ้างอิงครบถ้วน**: ตรวจสอบลิงก์เอกสารภายในทั้งหมดแล้วและใช้งานได้
- **พร้อมใช้งานจริง**: รูปแบบการติดตั้งใช้งานระดับองค์กรพร้อมตัวอย่างจากการใช้งานจริง

### [v2.0.0] - 2025-09-09

#### การเปลี่ยนแปลงหลัก - ปรับโครงสร้างที่เก็บและยกระดับความเป็นมืออาชีพ
**เวอร์ชันนี้เป็นการปรับปรุงโครงสร้างที่เก็บและการนำเสนอเนื้อหาอย่างมีนัยสำคัญ**

#### เพิ่ม
- **กรอบการเรียนรู้ที่มีโครงสร้าง**: ตอนนี้หน้าเอกสารทั้งหมดมีส่วนบทนำ เป้าหมายการเรียนรู้ และผลลัพธ์การเรียนรู้
- **ระบบนำทาง**: เพิ่มลิงก์บทเรียนก่อนหน้า/ถัดไปในเอกสารทั้งหมด เพื่อช่วยนำทางตามลำดับการเรียนรู้
- **คู่มือการเรียน**: เพิ่ม study-guide.md ที่ครอบคลุมวัตถุประสงค์การเรียนรู้ แบบฝึกหัด และสื่อประเมินผล
- **การนำเสนออย่างมืออาชีพ**: ลบไอคอนอีโมจิทั้งหมดเพื่อเพิ่มการช่วยการเข้าถึงและภาพลักษณ์ที่เป็นมืออาชีพ
- **โครงสร้างเนื้อหาที่ดียิ่งขึ้น**: ปรับปรุงการจัดระเบียบและลำดับของสื่อการเรียนรู้

#### เปลี่ยนแปลง
- **รูปแบบเอกสาร**: ปรับมาตรฐานเอกสารทั้งหมดให้มีโครงสร้างที่เน้นการเรียนรู้อย่างสอดคล้องกัน
- **ลำดับการนำทาง**: กำหนดลำดับการเรียนรู้ที่เป็นเหตุเป็นผลตลอดสื่อการเรียนรู้ทั้งหมด
- **การนำเสนอเนื้อหา**: ลบองค์ประกอบตกแต่งและใช้รูปแบบที่ชัดเจนและเป็นมืออาชีพแทน
- **โครงสร้างลิงก์**: อัปเดตลิงก์ภายในทั้งหมดเพื่อรองรับระบบนำทางใหม่

#### ปรับปรุงแล้ว
- **การช่วยการเข้าถึง**: ลบการพึ่งพาอีโมจิเพื่อให้เข้ากันได้กับโปรแกรมอ่านหน้าจอได้ดียิ่งขึ้น
- **ภาพลักษณ์ที่เป็นมืออาชีพ**: การนำเสนอที่สะอาดตาในรูปแบบเชิงวิชาการ เหมาะสำหรับการเรียนรู้ในองค์กร
- **ประสบการณ์การเรียนรู้**: แนวทางที่มีโครงสร้าง พร้อมวัตถุประสงค์และผลลัพธ์ที่ชัดเจนสำหรับแต่ละบทเรียน
- **การจัดระเบียบเนื้อหา**: ลำดับเนื้อหาที่เป็นเหตุเป็นผลและการเชื่อมโยงระหว่างหัวข้อที่เกี่ยวข้องดียิ่งขึ้น

### [v1.0.0] - 2025-09-09

#### รุ่นแรก - ที่เก็บสำหรับการเรียนรู้ AZD อย่างครอบคลุม

#### เพิ่ม
- **โครงสร้างเอกสารหลัก**
  - ชุดคู่มือเริ่มต้นใช้งานฉบับสมบูรณ์
  - เอกสารประกอบการติดตั้งใช้งานและการจัดเตรียมทรัพยากรอย่างครอบคลุม
  - แหล่งข้อมูลการแก้ไขปัญหาโดยละเอียดและคู่มือการดีบัก
  - เครื่องมือและขั้นตอนการตรวจสอบก่อนติดตั้งใช้งาน

- **โมดูลเริ่มต้นใช้งาน**
  - พื้นฐาน AZD: แนวคิดและคำศัพท์หลัก
  - คู่มือการติดตั้ง: คำแนะนำการตั้งค่าตามแพลตฟอร์ม
  - คู่มือการกำหนดค่า: การตั้งค่าสภาพแวดล้อมและการตรวจสอบสิทธิ์
  - บทแนะนำโครงการแรก: การเรียนรู้แบบลงมือทำทีละขั้นตอน

- **โมดูลการติดตั้งใช้งานและการจัดเตรียมทรัพยากร**
  - คู่มือการติดตั้งใช้งาน: เอกสารเวิร์กโฟลว์ฉบับสมบูรณ์
  - คู่มือการจัดเตรียมทรัพยากร: โครงสร้างพื้นฐานในรูปแบบโค้ดด้วย Bicep
  - แนวทางปฏิบัติที่ดีที่สุดสำหรับการติดตั้งใช้งานจริง
  - รูปแบบสถาปัตยกรรมหลายบริการ

- **โมดูลการตรวจสอบก่อนติดตั้งใช้งาน**
  - การวางแผนความจุ: ตรวจสอบความพร้อมใช้งานของทรัพยากร Azure
  - การเลือก SKU: คำแนะนำระดับบริการอย่างครอบคลุม
  - การตรวจสอบก่อนเริ่ม: สคริปต์ตรวจสอบอัตโนมัติ (PowerShell และ Bash)
  - เครื่องมือประเมินค่าใช้จ่ายและวางแผนงบประมาณ

- **โมดูลการแก้ไขปัญหา**
  - ปัญหาทั่วไป: ปัญหาที่พบบ่อยและวิธีแก้ไข
  - คู่มือการดีบัก: วิธีการแก้ไขปัญหาอย่างเป็นระบบ
  - เทคนิคและเครื่องมือวินิจฉัยขั้นสูง
  - การตรวจสอบและเพิ่มประสิทธิภาพการทำงาน

- **ทรัพยากรและเอกสารอ้างอิง**
  - เอกสารสรุปคำสั่ง: ข้อมูลอ้างอิงฉบับย่อสำหรับคำสั่งที่จำเป็น
  - อภิธานศัพท์: คำศัพท์และคำจำกัดความของตัวย่ออย่างครอบคลุม
  - คำถามที่พบบ่อย: คำตอบโดยละเอียดสำหรับคำถามทั่วไป
  - ลิงก์แหล่งข้อมูลภายนอกและช่องทางเชื่อมต่อกับชุมชน

- **ตัวอย่างและเทมเพลต**
  - ตัวอย่างแอปพลิเคชันเว็บอย่างง่าย
  - เทมเพลตการติดตั้งใช้งานเว็บไซต์แบบสแตติก
  - การกำหนดค่าแอปพลิเคชันคอนเทนเนอร์
  - รูปแบบการผสานรวมฐานข้อมูล
  - ตัวอย่างสถาปัตยกรรมไมโครเซอร์วิส
  - การนำฟังก์ชันแบบไร้เซิร์ฟเวอร์ไปใช้

#### คุณสมบัติ
- **รองรับหลายแพลตฟอร์ม**: คู่มือการติดตั้งและกำหนดค่าสำหรับ Windows, macOS และ Linux
- **รองรับทักษะหลายระดับ**: เนื้อหาที่ออกแบบมาสำหรับผู้เรียนตั้งแต่นักเรียนไปจนถึงนักพัฒนามืออาชีพ
- **เน้นการปฏิบัติ**: ตัวอย่างลงมือทำและสถานการณ์จากการใช้งานจริง
- **ครอบคลุมอย่างครบถ้วน**: ตั้งแต่แนวคิดพื้นฐานไปจนถึงรูปแบบขั้นสูงระดับองค์กร
- **แนวทางที่ให้ความสำคัญกับความปลอดภัยเป็นอันดับแรก**: ผสานแนวทางปฏิบัติที่ดีที่สุดด้านความปลอดภัยไว้ตลอดเนื้อหา
- **การปรับต้นทุนให้เหมาะสม**: คำแนะนำสำหรับการติดตั้งใช้งานที่คุ้มค่าและการจัดการทรัพยากร

#### คุณภาพเอกสาร
- **ตัวอย่างโค้ดโดยละเอียด**: ตัวอย่างโค้ดเชิงปฏิบัติที่ผ่านการทดสอบแล้ว
- **คำแนะนำทีละขั้นตอน**: แนวทางที่ชัดเจนและนำไปปฏิบัติได้
- **การจัดการข้อผิดพลาดอย่างครอบคลุม**: แนวทางแก้ไขปัญหาที่พบบ่อย
- **ผสานแนวทางปฏิบัติที่ดีที่สุด**: มาตรฐานและคำแนะนำในอุตสาหกรรม
- **ความเข้ากันได้ของเวอร์ชัน**: อัปเดตให้ทันกับบริการ Azure และฟีเจอร์ azd รุ่นล่าสุด

## การปรับปรุงในอนาคตที่วางแผนไว้

### เวอร์ชัน 3.1.0 (วางแผนไว้)
#### ขยายแพลตฟอร์ม AI
- **รองรับหลายโมเดล**: รูปแบบการผสานรวมสำหรับ Hugging Face, Azure Machine Learning และโมเดลแบบกำหนดเอง
- **เฟรมเวิร์กเอเจนต์ AI**: เทมเพลตสำหรับการติดตั้งใช้งาน LangChain, Semantic Kernel และ AutoGen
- **รูปแบบ RAG ขั้นสูง**: ตัวเลือกฐานข้อมูลเวกเตอร์นอกเหนือจาก Azure AI Search (Pinecone, Weaviate ฯลฯ)
- **การสังเกตการณ์ AI**: ยกระดับการตรวจสอบประสิทธิภาพโมเดล การใช้โทเค็น และคุณภาพการตอบกลับ

#### ประสบการณ์นักพัฒนา
- **ส่วนขยาย VS Code**: ประสบการณ์การพัฒนา AZD + Microsoft Foundry แบบผสานรวม
- **การผสานรวม GitHub Copilot**: การสร้างเทมเพลต AZD ด้วยความช่วยเหลือของ AI
- **บทเรียนแบบโต้ตอบ**: แบบฝึกหัดเขียนโค้ดลงมือทำพร้อมการตรวจสอบอัตโนมัติสำหรับสถานการณ์ AI
- **เนื้อหาวิดีโอ**: วิดีโอสอนเสริมสำหรับผู้เรียนที่เน้นการมองเห็น โดยมุ่งเน้นการติดตั้งใช้งาน AI

### เวอร์ชัน 4.0.0 (วางแผนไว้)
#### รูปแบบ AI ระดับองค์กร
- **กรอบการกำกับดูแล**: การกำกับดูแลโมเดล AI การปฏิบัติตามข้อกำหนด และบันทึกการตรวจสอบ
- **AI แบบหลายผู้เช่า**: รูปแบบการให้บริการลูกค้าหลายรายด้วยบริการ AI ที่แยกจากกัน
- **การติดตั้งใช้งาน Edge AI**: การผสานรวมกับ Azure IoT Edge และอินสแตนซ์คอนเทนเนอร์
- **AI บนคลาวด์แบบไฮบริด**: รูปแบบการติดตั้งใช้งานหลายคลาวด์และคลาวด์แบบไฮบริดสำหรับเวิร์กโหลด AI

#### คุณสมบัติขั้นสูง
- **ระบบอัตโนมัติของไปป์ไลน์ AI**: การผสานรวม MLOps กับไปป์ไลน์ Azure Machine Learning
- **ความปลอดภัยขั้นสูง**: รูปแบบ Zero Trust, ปลายทางส่วนตัว และการป้องกันภัยคุกคามขั้นสูง
- **การเพิ่มประสิทธิภาพการทำงาน**: กลยุทธ์การปรับแต่งและปรับขนาดขั้นสูงสำหรับแอปพลิเคชัน AI ที่มีปริมาณงานสูง
- **การกระจายทั่วโลก**: รูปแบบการส่งมอบเนื้อหาและการแคชที่ Edge สำหรับแอปพลิเคชัน AI

### เวอร์ชัน 3.0.0 (วางแผนไว้) - ถูกแทนที่ด้วยรุ่นปัจจุบัน
#### รายการเพิ่มเติมที่เสนอ - นำไปใช้แล้วใน v3.0.0
- ✅ **เนื้อหาที่มุ่งเน้น AI**: การผสานรวม Microsoft Foundry อย่างครอบคลุม (เสร็จสมบูรณ์)
- ✅ **บทเรียนแบบโต้ตอบ**: เวิร์กช็อปปฏิบัติการ AI (เสร็จสมบูรณ์)
- ✅ **โมดูลความปลอดภัยขั้นสูง**: รูปแบบความปลอดภัยเฉพาะด้าน AI (เสร็จสมบูรณ์)
- ✅ **การเพิ่มประสิทธิภาพการทำงาน**: กลยุทธ์การปรับแต่งเวิร์กโหลด AI (เสร็จสมบูรณ์)

### เวอร์ชัน 2.1.0 (วางแผนไว้) - นำไปใช้บางส่วนใน v3.0.0
#### การปรับปรุงเล็กน้อย - บางส่วนเสร็จสมบูรณ์ในรุ่นปัจจุบัน
- ✅ **ตัวอย่างเพิ่มเติม**: สถานการณ์การติดตั้งใช้งานที่มุ่งเน้น AI (เสร็จสมบูรณ์)
- ✅ **คำถามที่พบบ่อยเพิ่มเติม**: คำถามและการแก้ไขปัญหาเฉพาะด้าน AI (เสร็จสมบูรณ์)
- **การผสานรวมเครื่องมือ**: คู่มือการผสานรวม IDE และโปรแกรมแก้ไขโค้ดที่ดียิ่งขึ้น
- ✅ **ขยายการตรวจสอบ**: รูปแบบการตรวจสอบและการแจ้งเตือนเฉพาะด้าน AI (เสร็จสมบูรณ์)

#### ยังคงวางแผนไว้สำหรับรุ่นในอนาคต
- **เอกสารที่เหมาะกับอุปกรณ์เคลื่อนที่**: การออกแบบที่ปรับเปลี่ยนตามอุปกรณ์สำหรับการเรียนรู้บนมือถือ
- **การเข้าถึงแบบออฟไลน์**: แพ็กเกจเอกสารที่ดาวน์โหลดได้
- **ยกระดับการผสานรวม IDE**: ส่วนขยาย VS Code สำหรับเวิร์กโฟลว์ AZD + AI
- **แดชบอร์ดชุมชน**: เมตริกชุมชนแบบเรียลไทม์และการติดตามการมีส่วนร่วม

## การมีส่วนร่วมในบันทึกการเปลี่ยนแปลง

### การรายงานการเปลี่ยนแปลง
เมื่อมีส่วนร่วมในที่เก็บนี้ โปรดตรวจสอบให้แน่ใจว่ารายการในบันทึกการเปลี่ยนแปลงมีข้อมูลต่อไปนี้:

1. **หมายเลขเวอร์ชัน**: เป็นไปตามการกำหนดเวอร์ชันเชิงความหมาย (major.minor.patch)
2. **วันที่**: วันที่เผยแพร่หรืออัปเดตในรูปแบบ YYYY-MM-DD
3. **หมวดหมู่**: เพิ่ม เปลี่ยนแปลง เลิกใช้ ลบ แก้ไข ความปลอดภัย
4. **คำอธิบายที่ชัดเจน**: คำอธิบายสั้นกระชับเกี่ยวกับสิ่งที่เปลี่ยนแปลง
5. **การประเมินผลกระทบ**: การเปลี่ยนแปลงส่งผลต่อผู้ใช้เดิมอย่างไร

### หมวดหมู่การเปลี่ยนแปลง

#### เพิ่ม
- คุณสมบัติใหม่ ส่วนเอกสาร หรือความสามารถใหม่
- ตัวอย่าง เทมเพลต หรือแหล่งข้อมูลการเรียนรู้ใหม่
- เครื่องมือ สคริปต์ หรือโปรแกรมอรรถประโยชน์เพิ่มเติม

#### เปลี่ยนแปลง
- การแก้ไขฟังก์ชันการทำงานหรือเอกสารที่มีอยู่
- การอัปเดตเพื่อเพิ่มความชัดเจนหรือความถูกต้อง
- การปรับโครงสร้างเนื้อหาหรือการจัดระเบียบ

#### เลิกใช้
- คุณสมบัติหรือแนวทางที่กำลังทยอยเลิกใช้
- ส่วนเอกสารที่มีกำหนดการนำออก
- วิธีการที่มีทางเลือกอื่นที่ดีกว่า

#### ลบ
- คุณสมบัติ เอกสาร หรือตัวอย่างที่ไม่เกี่ยวข้องอีกต่อไป
- ข้อมูลที่ล้าสมัยหรือแนวทางที่เลิกใช้แล้ว
- เนื้อหาที่ซ้ำซ้อนหรือถูกรวบรวมเข้าด้วยกัน

#### แก้ไข
- การแก้ไขข้อผิดพลาดในเอกสารหรือโค้ด
- การแก้ไขปัญหาที่มีการรายงาน
- การปรับปรุงความถูกต้องหรือฟังก์ชันการทำงาน

#### ความปลอดภัย
- การปรับปรุงหรือแก้ไขที่เกี่ยวข้องกับความปลอดภัย
- การอัปเดตแนวทางปฏิบัติที่ดีที่สุดด้านความปลอดภัย
- การแก้ไขช่องโหว่ด้านความปลอดภัย

### แนวทางการกำหนดเวอร์ชันเชิงความหมาย

#### เวอร์ชันหลัก (X.0.0)
- การเปลี่ยนแปลงที่ทำให้ระบบเดิมใช้งานไม่ได้และต้องให้ผู้ใช้ดำเนินการ
- การปรับโครงสร้างเนื้อหาหรือการจัดระเบียบครั้งสำคัญ
- การเปลี่ยนแปลงที่เปลี่ยนแนวทางหรือระเบียบวิธีพื้นฐาน

#### เวอร์ชันรอง (X.Y.0)
- ฟีเจอร์ใหม่หรือการเพิ่มเนื้อหา
- การปรับปรุงที่ยังคงความเข้ากันได้กับเวอร์ชันก่อนหน้า
- ตัวอย่าง เครื่องมือ หรือแหล่งข้อมูลเพิ่มเติม

#### เวอร์ชันแพตช์ (X.Y.Z)
- การแก้ไขข้อบกพร่องและการแก้ไขต่าง ๆ
- การปรับปรุงเล็กน้อยสำหรับเนื้อหาที่มีอยู่
- คำชี้แจงและการปรับปรุงเล็กน้อย

## ความคิดเห็นและข้อเสนอแนะจากชุมชน

เราสนับสนุนให้ชุมชนแสดงความคิดเห็นอย่างจริงจังเพื่อปรับปรุงแหล่งการเรียนรู้นี้:

### วิธีแสดงความคิดเห็น
- **GitHub Issues**: รายงานปัญหาหรือเสนอการปรับปรุง (ยินดีรับรายงานปัญหาเฉพาะด้าน AI)
- **การพูดคุยใน Discord**: แชร์แนวคิดและมีส่วนร่วมกับชุมชน Microsoft Foundry
- **Pull Requests**: มีส่วนร่วมปรับปรุงเนื้อหาโดยตรง โดยเฉพาะเทมเพลตและคู่มือ AI
- **Microsoft Foundry Discord**: เข้าร่วมช่อง #Azure เพื่อพูดคุยเกี่ยวกับ AZD + AI
- **ฟอรัมชุมชน**: เข้าร่วมการพูดคุยในวงกว้างเกี่ยวกับการพัฒนา Azure

### หมวดหมู่ความคิดเห็น
- **ความถูกต้องของเนื้อหา AI**: การแก้ไขข้อมูลเกี่ยวกับการผสานรวมและการปรับใช้บริการ AI
- **ประสบการณ์การเรียนรู้**: ข้อเสนอแนะเพื่อปรับปรุงลำดับการเรียนรู้สำหรับนักพัฒนา AI
- **เนื้อหา AI ที่ขาดหายไป**: คำขอเทมเพลต รูปแบบ หรือ ตัวอย่าง AI เพิ่มเติม
- **การช่วยสำหรับการเข้าถึง**: การปรับปรุงให้รองรับความต้องการในการเรียนรู้ที่หลากหลาย
- **การผสานรวมเครื่องมือ AI**: ข้อเสนอแนะเพื่อผสานรวมเข้ากับเวิร์กโฟลว์การพัฒนา AI ได้ดียิ่งขึ้น
- **รูปแบบ AI สำหรับใช้งานจริง**: คำขอรูปแบบการปรับใช้ AI ในองค์กร

### ความมุ่งมั่นในการตอบกลับ
- **การตอบกลับปัญหา**: ภายใน 48 ชั่วโมงสำหรับปัญหาที่รายงาน
- **คำขอฟีเจอร์**: ประเมินภายในหนึ่งสัปดาห์
- **การมีส่วนร่วมของชุมชน**: ตรวจสอบภายในหนึ่งสัปดาห์
- **ปัญหาด้านความปลอดภัย**: ให้ความสำคัญทันทีและเร่งดำเนินการตอบกลับ

## กำหนดการดูแลรักษา

### การอัปเดตเป็นประจำ
- **การตรวจสอบรายเดือน**: ตรวจสอบความถูกต้องของเนื้อหาและลิงก์
- **การอัปเดตรายไตรมาส**: เพิ่มและปรับปรุงเนื้อหาครั้งสำคัญ
- **การตรวจสอบทุกครึ่งปี**: ปรับโครงสร้างและปรับปรุงอย่างครอบคลุม
- **การเผยแพร่รายปี**: อัปเดตเวอร์ชันหลักพร้อมการปรับปรุงครั้งสำคัญ

### การติดตามและการประกันคุณภาพ
- **การทดสอบอัตโนมัติ**: ตรวจสอบตัวอย่างโค้ดและลิงก์เป็นประจำ
- **การนำความคิดเห็นจากชุมชนมาปรับใช้**: นำข้อเสนอแนะจากผู้ใช้มาปรับใช้เป็นประจำ
- **การอัปเดตเทคโนโลยี**: ปรับให้สอดคล้องกับบริการ Azure และรุ่น azd ล่าสุด
- **การตรวจสอบการช่วยสำหรับการเข้าถึง**: ทบทวนหลักการออกแบบที่ครอบคลุมผู้ใช้ทุกกลุ่มเป็นประจำ

## นโยบายการสนับสนุนเวอร์ชัน

### การสนับสนุนเวอร์ชันปัจจุบัน
- **เวอร์ชันหลักล่าสุด**: รองรับอย่างเต็มรูปแบบพร้อมการอัปเดตเป็นประจำ
- **เวอร์ชันหลักก่อนหน้า**: อัปเดตความปลอดภัยและแก้ไขปัญหาร้ายแรงเป็นเวลา 12 เดือน
- **เวอร์ชันเก่า**: รองรับโดยชุมชนเท่านั้น ไม่มีการอัปเดตอย่างเป็นทางการ

### แนวทางการย้ายเวอร์ชัน
เมื่อมีการเผยแพร่เวอร์ชันหลัก เราจะจัดเตรียมสิ่งต่อไปนี้:
- **คู่มือการย้ายเวอร์ชัน**: คำแนะนำการเปลี่ยนผ่านทีละขั้นตอน
- **หมายเหตุเกี่ยวกับความเข้ากันได้**: รายละเอียดเกี่ยวกับการเปลี่ยนแปลงที่ทำให้ระบบเดิมใช้งานไม่ได้
- **การรองรับเครื่องมือ**: สคริปต์หรือยูทิลิตีเพื่อช่วยในการย้ายเวอร์ชัน
- **การสนับสนุนจากชุมชน**: ฟอรัมเฉพาะสำหรับคำถามเกี่ยวกับการย้ายเวอร์ชัน

---

**การนำทาง**
- **บทเรียนก่อนหน้า**: [คู่มือการศึกษา](resources/study-guide.md)
- **บทเรียนถัดไป**: กลับไปที่ [README หลัก](README.md)

**ติดตามข่าวสาร**: ติดตาม repository นี้เพื่อรับการแจ้งเตือนเกี่ยวกับรุ่นใหม่และการอัปเดตที่สำคัญของสื่อการเรียนรู้

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->