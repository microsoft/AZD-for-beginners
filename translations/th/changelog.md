# บันทึกการเปลี่ยนแปลง - AZD For Beginners

## บทนำ

บันทึกการเปลี่ยนแปลงนี้รวบรวมการเปลี่ยนแปลง การอัปเดต และการปรับปรุงที่สำคัญทั้งหมดในที่เก็บ AZD For Beginners เราปฏิบัติตามหลักการกำหนดเวอร์ชันแบบ Semantic Versioning และจัดทำบันทึกนี้เพื่อช่วยให้ผู้ใช้เข้าใจว่าเวอร์ชันต่าง ๆ มีการเปลี่ยนแปลงอะไรบ้าง

## เป้าหมายการเรียนรู้

เมื่อทบทวนบันทึกการเปลี่ยนแปลงนี้แล้ว คุณจะสามารถ:
- รับทราบฟีเจอร์ใหม่และเนื้อหาที่เพิ่มเข้ามา
- เข้าใจการปรับปรุงเอกสารที่มีอยู่
- ติดตามการแก้ไขข้อบกพร่องและการแก้ไขต่าง ๆ เพื่อให้มั่นใจว่าข้อมูลถูกต้อง
- ติดตามพัฒนาการของสื่อการเรียนรู้เมื่อเวลาผ่านไป

## ผลลัพธ์การเรียนรู้

หลังจากทบทวนรายการบันทึกการเปลี่ยนแปลงแล้ว คุณจะสามารถ:
- ระบุเนื้อหาและทรัพยากรใหม่ที่พร้อมให้เรียนรู้
- เข้าใจว่าส่วนใดได้รับการอัปเดตหรือปรับปรุง
- วางแผนเส้นทางการเรียนรู้โดยอิงจากสื่อที่เป็นปัจจุบันที่สุด
- ให้ข้อเสนอแนะและคำแนะนำสำหรับการปรับปรุงในอนาคต

## ประวัติเวอร์ชัน

### [Unreleased] - 2026-12-10

#### การปรับปรุงตัวอย่างให้ทันสมัยและการตรวจสอบยืนยัน
- บันทึกเวอร์ชัน azd **1.40.2**, การพึ่งพาของแอปพลิเคชันภายในเครื่องในปัจจุบัน และความแตกต่างระหว่างเวอร์ชันหลักปัจจุบันกับเวอร์ชันขั้นต่ำของ Foundry bundle
- ปรับปรุงแอปพลิเคชันภายในเครื่องทั้งสี่รายการให้ทันสมัย และตรวจสอบพฤติกรรมที่ระบุไว้ซึ่งทำงานร่วมกับ Azure ได้แก่ Flask CRUD, gateway/คำขอผลิตภัณฑ์และ telemetry ที่เชื่อมโยงกัน, การเก็บข้อมูลด้วย SQL โดยใช้ managed identity ที่ถูกต้อง และแชตแบบไม่ใช้รหัสผ่านพร้อมประวัติการสนทนา
- แก้ไขค่าเริ่มต้นของโมเดลร้านค้าปลีก/เวอร์ชัน/และ SKU พร้อมเพิ่มตัวตรวจสอบ inference สังเคราะห์ที่อิงกับ Entra ซึ่งมีมาตรการป้องกันสำหรับการตอบกลับที่เสร็จสมบูรณ์ คำตอบที่ตรงเป๊ะ รูปร่าง embedding การเปลี่ยนเส้นทาง และข้อผิดพลาดส่วนตัว การทดสอบ regression ของร้านค้าปลีก 11 รายการทำงานได้โดยไม่ต้องใช้ข้อมูลรับรอง Azure ใน CI ของเอกสาร
- สร้างอิมเมจฟีเจอร์ dev container ของ Bookworm ให้ครบถ้วน และแก้ไขปัญหา Docker feature การติดตั้งแพ็กเกจ Node แบบไม่บังคับ และการจัดแพ็กเกจ Azure CLI
- ตรึงที่เก็บภายนอกสิบแห่งและบันทึกผลลัพธ์ขององค์ประกอบทั้ง 20 รายการ ได้แก่ อิมเมจสี่รายการ, C# การคอมไพล์ API และการตรวจสอบการสร้าง Java module ห้ารายการ/เสร็จสมบูรณ์; ยูนิตเก้ารายการยังติดขัด

#### เอกสารประกอบและเส้นทางการเรียนรู้
- เชื่อมโยง [บันทึกการตรวจสอบตัวอย่าง](examples/VALIDATION.md) จากจุดเริ่มต้นของหลักสูตรและบท โดยแยกการทบทวนบทในอดีตออกจากการตรวจสอบตัวอย่างที่ดำเนินการใหม่
- อัปเดต [คู่มือการเรียน](resources/study-guide.md) และคู่มือเริ่มต้นฉบับย่อให้ใช้ตัวอย่าง Flask ที่มีการดูแลรักษา แทนเทมเพลต todo ที่เก็บถาวรแล้ว
- แยกแยะระหว่างแอปพลิเคชันภายในเครื่องที่เรียกใช้งานได้ ตัวแทนร้านค้าปลีก การสร้างซอร์สภายนอก การอนุมานโมเดล และงานเตรียมความพร้อมสำหรับการใช้งานจริง
- บันทึกแผนการปรับใช้ภายนอกห้าแผนแยกจากกัน โดยใช้อินพุตสังเคราะห์เท่านั้น การรับรองความถูกต้องแบบไม่ใช้รหัสผ่าน และการระบุผู้รับผิดชอบการล้างทรัพยากรอย่างชัดเจน

#### ข้อจำกัดและความเป็นส่วนตัว
- การจัดเตรียมระบบร้านค้าปลีกแบบหลายภูมิภาคอย่างเต็มรูปแบบยังติดขัดเนื่องจากความจุของบริการและข้อจำกัดการจัดเตรียมฝั่งบริการ การอนุมาน embedding ของคลังสินค้า/ที่สำเร็จไม่ได้รับรองว่าแอปพลิเคชันร้านค้าปลีกทั้งหมดทำงานได้
- กระบวนการ post-create เริ่มต้นของ dev container พบข้อผิดพลาด TLS ของ PyPI สาธารณะ ส่วนเส้นทาง mirror ที่ตรวจสอบใบรับรองอย่างชัดเจนทำงานผ่าน ยังไม่ได้ทดสอบ Docker-in-Docker runtime ที่มีสิทธิ์ระดับสูงและการเริ่มต้น Codespaces แบบโต้ตอบ
- การตรวจสอบการสร้างภายนอกใช้ซอร์สสาธารณะที่สะอาด โดยระบุอย่างชัดเจนเมื่อใช้ช่องทางการรับแพ็กเกจสาธารณะทางเลือก ไม่มีการปรับใช้คลาวด์ภายนอก ใช้ข้อมูลส่วนตัว จัดเก็บคีย์ API หรือใช้รหัสผ่าน
- บันทึกสาธารณะละเว้นบัญชีส่วนตัว/ตัวระบุทรัพยากร ค่า endpoint การดัมป์ environment โทเค็น เอาต์พุตโมเดล และเวกเตอร์ การอ้างอิงที่เก็บถาวรและรายการบันทึกการเปลี่ยนแปลงเก่ายังคงเป็นข้อมูลในอดีต ไม่ใช่คำแนะนำการปรับใช้ในปัจจุบัน
- การล้างทรัพยากรร้านค้าปลีกที่ได้รับอนุมัติแยกต่างหากเสร็จสมบูรณ์ โดยตรวจสอบอย่างชัดเจนแล้วว่าไม่มีกลุ่มทรัพยากรอยู่ กลุ่ม Foundry สำหรับแชตโดยเฉพาะยังคงอยู่และเก็บรักษาไว้ ส่วนกลุ่มชั่วคราวดั้งเดิมและกลุ่มสำรองที่ไม่ได้ใช้งานไม่มีอยู่แล้ว ไม่มีการส่งคำขอลบซ้ำ และไม่มีการลบทรัพยากรที่ไม่เกี่ยวข้องหรือดำเนินการ purge soft-delete

### [v3.25.0] - 2026-11-09

#### ส่วนขยาย Microsoft Foundry 1.0 พร้อมใช้งานทั่วไปแล้ว

ขณะนี้ `microsoft.foundry` bundle 1.0 **พร้อมใช้งานจริงและพร้อมใช้งานทั่วไป**, ตามประกาศเมื่อวันที่ [5 พฤศจิกายน 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)หลักสูตรนี้จึงสอนขั้นตอนการทำงาน GA ที่เผยแพร่แล้ว ไม่ใช่รุ่นที่กำลังจะออก เริ่มต้นใช้งานด้วย AZD **1.37.0 ขึ้นไป** และ `azd ext install microsoft.foundry`.

#### มีในอัปเดตหลักสูตรนี้
- คำแนะนำภาษาอังกฤษใช้ GA bundle เป็นเส้นทางติดตั้งเริ่มต้น และอธิบายส่วนขยายหลักทั้งเจ็ดรายการซึ่งกำหนดเวอร์ชันแยกจากกัน
- บทแนะนำ [การใช้งานเอเจนต์ที่โฮสต์](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) ครอบคลุมตัวอย่าง upstream Python Agent Framework Responses API, uv เวอร์ชันปัจจุบัน, Python 3.13 ขึ้นไป, การเลือกโปรเจกต์ใหม่/โปรเจกต์ที่มีอยู่ การนำโมเดลกลับมาใช้ และการตรวจสอบ `azure.yaml`.
- ขั้นตอนการทำงานจากภายในเครื่องสู่คลาวด์ครอบคลุมการทดสอบ Agent Inspector ค่าใช้จ่ายในการเรียกใช้โมเดลที่ทำงานบน Azure การสร้างโค้ดระยะไกล การเรียกใช้งานที่ปรับใช้แล้ว การติดตามบนคลาวด์ ตัวอย่างก่อนปรับใช้ บันทึก และการวินิจฉัย
- คำแนะนำการประเมินแยกต่างหากครอบคลุมการสร้างและทบทวนชุดข้อมูล/เกณฑ์การให้คะแนน การกำหนดค่าการประเมินที่มีชื่อ การลงทะเบียนแอสเซ็ต และการตรวจสอบผลลัพธ์ คำแนะนำการประเมินรุ่นเก่า/และการปรับให้เหมาะสมยังคงเป็นประวัติการย้ายระบบ ไม่ใช่ค่าพื้นฐานของรุ่นปัจจุบัน
- Foundry CI/คำแนะนำ CD ครอบคลุมการติดตั้งส่วนขยายบน runner การปรับใช้ที่ผ่านการรับรองความถูกต้อง แอสเซ็ตการประเมิน/การเข้าถึง และ quality gate ที่ระบุไว้อย่างชัดเจน
- คำแนะนำการล้างทรัพยากรแยกความแตกต่างระหว่างโปรเจกต์ Foundry ที่สร้างใหม่กับโปรเจกต์ที่นำกลับมาใช้ เวิร์กช็อปลิงก์ไปยังแบบฝึกหัด GA แยกต่างหากโดยไม่แทนที่การทดสอบเฉพาะตัวอย่าง
- การนำทางหลักสูตร วัตถุประสงค์การเรียนรู้ ข้อกำหนดเบื้องต้นในการตั้งค่า cheat sheet คำถามที่พบบ่อย และคู่มือการเรียนสะท้อนขั้นตอนการทำงาน GA โดยไม่มีการแก้ไขคำแปลที่สร้างขึ้นด้วยตนเอง

#### ขอบเขตการทบทวน
- อิงจากประกาศ GA คำแนะนำ Microsoft Learn ที่ลิงก์ไว้ และการกำหนดค่าตัวอย่าง upstream ไม่มีการจัดเตรียม Azure จริง การปรับใช้ การเรียกใช้โมเดล หรือการประเมิน
- การเป็น GA ของ bundle ไม่ได้หมายความว่าฟีเจอร์เสริม ส่วนขยายอิสระ หรือ SDK ทุกรายการเป็น GA และไม่ได้รับรองว่าตัวอย่างพร้อมใช้งานจริง

### [v3.24.0]- 2026-11-04

#### แก้ไขแล้ว
- ซ่อมแซมการนำทางหลักสูตรภาษาอังกฤษ เส้นทางของหน้าที่ถูกย้าย anchor ที่หายไป และการอ้างอิงภายนอกที่ล้าสมัย รวมถึงลิงก์จากบทที่ 2 ไปยังคู่มือ AI สำหรับใช้งานจริง
- ตรวจทานคำแนะนำปัจจุบันเทียบกับ AZD 1.37.2, agents 1.0.0-beta.23 และ evaluations 1.0.0-beta.2 ที่เผยแพร่แล้ว พร้อมบันทึกการย้ายระบบของขั้นตอนการทำงานแยกต่างหาก `azd ai eval` และการกำหนดค่าการปรับให้เหมาะสม
- แก้ไขแฟล็ก CLI ที่ไม่รองรับ ขอบเขตการรับรองความถูกต้อง คำแนะนำเกี่ยวกับความลับใน environment แบบข้อความธรรมดา/การอัปเดตโครงสร้างพื้นฐาน การกำหนดค่าโมเดล และตัวอย่างการกู้คืนที่อาจทำลายข้อมูล
- ปรับปรุงเวิร์กช็อปให้สอดคล้องกับตัวอย่าง AI Agents ปัจจุบัน รวมถึง hooks จริง อินพุตการกำหนดค่า การทดสอบการประเมิน จุดเริ่มต้นสำหรับ red-teaming และ observability
- แก้ไขการกล่าวอ้างเกี่ยวกับการติดตั้งใช้งานตัวอย่าง และซ่อมแซมปัญหาที่เกี่ยวข้องกับแอปพลิเคชัน/โครงสร้างพื้นฐาน/และการกำหนดค่า โดยแยกเนื้อหาสถาปัตยกรรมร้านค้าปลีกออกจากแอปพลิเคชันที่ทำงานได้ครบถ้วนอย่างชัดเจน
- กู้คืนเมทริกซ์ภาษา CodeQL เลือก Node.js 24 ที่รองรับสำหรับ dev container และทำให้ตัวตรวจสอบการตั้งค่ารายงานเมื่อคำสั่งตรวจสอบเวอร์ชันล้มเหลว

#### เพิ่ม
- ตัวตรวจสอบ anchor ลิงก์แบบออฟไลน์สำหรับภาษาอังกฤษเท่านั้น/การทดสอบ regression และเวิร์กโฟลว์เอกสารที่สร้างเวิร์กช็อปในโหมด strict ด้วย โดยไม่รวมคำแปลที่สร้างขึ้นและรูปภาพที่แปลแล้ว

#### ขอบเขตการตรวจสอบยืนยัน
- การตรวจสอบซอร์ส ไวยากรณ์ การกำหนดค่า พฤติกรรมภายในเครื่อง และลิงก์เครือข่าย ไม่ได้ยืนยันความสามารถในการปรับใช้ Azure จริง โควตา RBAC ความพร้อมใช้งานของโมเดลในภูมิภาค การเรียกเก็บเงิน การปฏิบัติตามข้อกำหนดด้านความปลอดภัย หรือความพร้อมสำหรับใช้งานจริง
- รายการเก่าด้านล่างเป็นบันทึกในอดีต ไม่ใช่คำสั่งหรือคำแนะนำเกี่ยวกับรุ่นปัจจุบัน

### [v3.23.0] - 2026-07-13

#### การปรับปรุง AZD 1.27.1: อัปเดตความเป็นปัจจุบันของเวอร์ชัน
**เวอร์ชันนี้ตรวจสอบความถูกต้องของหลักสูตรอีกครั้งเทียบกับ `azd` `1.27.1` (รุ่นเสถียรล่าสุด ณ เดือนกรกฎาคม 2026) และส่วนขยาย AI agent รุ่น preview ปัจจุบัน `azure.ai.agents` `1.0.0-beta.5`พร้อมอัปเดตแบนเนอร์ "validated against" ทั้งหมดให้เป็นปัจจุบัน หลังจากรุ่น 1.26.0, 1.27.0 และ 1.27.1.**

#### รายการที่เปลี่ยนแปลง
- **✅ อัปเดตค่าพื้นฐานการตรวจสอบยืนยัน** จาก `azd 1.25.6` (มิถุนายน 2026) เป็น `azd 1.27.1` (กรกฎาคม 2026) ทั่วทั้ง README หลัก README ของทุกบท บทเรียน dev container ในบทที่ 1 (รวมถึงตัวอย่างที่ตรึงเวอร์ชัน)บทเรียน custom templates ในบทที่ 4 บทเรียน multi-agent ในบทที่ 5 และเอกสารเวิร์กช็อป
- **🤖 ปรับปรุงค่าพื้นฐานของบทที่ 2** จาก `azd 1.23.12` (มีนาคม 2026) เป็น `azd 1.27.1` ทั่วทั้ง `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`และ `microsoft-foundry-integration.md`อัปเดตวันที่ในหมายเหตุการตรวจสอบยืนยันเป็น 2026-07-13
- **🧩 อัปเกรดส่วนขยาย AI agent** จาก `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` เป็นรุ่นปัจจุบัน `1.0.0-beta.5` ใน README บทที่ 2 และ `agents.md`
- **🧪 ตัวอย่างการตรวจสอบยืนยันเวิร์กช็อป** (`azd version` เอาต์พุต) อัปเดตเป็น `1.27.1`

#### หมายเหตุเกี่ยวกับรุ่น azd ที่เกี่ยวข้อง (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** การรองรับ Go สำหรับ Azure Functions บน Flex Consumption, `azd config sub-filter` ตัวกรองการสมัครใช้งานแยกตาม tenant และ extension bundle แบบครบชุดในตัว (`azd x pack --bundle`)และ `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** จำลองโปรเจกต์ Azure AI Foundry/และเอเจนต์โดยตรงใน `azure.yaml` (การเริ่มต้นใช้งานโดยไม่ใช้ Bicep/การเริ่มต้นใช้งานโดยไม่ใช้ Terraform)การรองรับการปรับใช้คอนเทนเนอร์สำหรับ App Service (`host: appservice` + `language: docker`)การเรียกใช้โดยตรง `-s/--source` สำหรับ `azd extension` คำสั่ง และ `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` แฟล็กสำหรับ `azd extension install`ไม่รวมโมเดลที่เลิกใช้งานจากแค็ตตาล็อก/การแจ้งโควตาเป็นค่าเริ่มต้น และการแก้ไขข้อบกพร่องหลายรายการ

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

#### เติมเต็มช่องว่างสำหรับผู้เริ่มต้น #2: การสร้างเทมเพลต, Dev Containers, Pulumi, Azure DevOps, Service Principals และอื่น ๆ
**เวอร์ชันนี้เติมเต็มช่องว่างระดับกลางที่เหลือซึ่งพบจากการวิเคราะห์ azd-coverage ได้แก่ วิธีสร้างและเผยแพร่เทมเพลตของตนเอง สภาพแวดล้อม dev container/และ Codespaces ที่ทำซ้ำได้ ผู้ให้บริการโครงสร้างพื้นฐาน Pulumi บทแนะนำ CI/และ CD ของ Azure DevOps การรับรองความถูกต้องด้วย service principal คำแนะนำการเลือกโฮสต์ (AKS/Spring Apps), `azd restore`/`azd package` คำอธิบายเกี่ยวกับการจัดการข้อผิดพลาดของ hook และแนวทางสภาพแวดล้อม/ที่ใช้ร่วมกันในทีม.**

#### เพิ่ม
- **🧱 บทเรียนใหม่ในบทที่ 4** `docs/chapter-04-infrastructure/custom-templates.md` — การสร้างเทมเพลต azd ของตนเอง: โครงสร้างที่จำเป็น (`azure.yaml`, `infra/`, `src/`)ฟิลด์ `metadata.template` การกำหนดพารามิเตอร์ให้โครงสร้างพื้นฐานด้วย `uniqueString()` โทเค็นทรัพยากรและ `azd-env-name` แท็ก การทดสอบในเครื่องด้วย `azd init --template <local-path>`การเผยแพร่ไปยัง GitHub และการส่งผลงานไปยังแกลเลอรี Awesome AZD
- **📦 บทเรียนใหม่ในบทที่ 1** `docs/chapter-01-foundation/dev-containers.md` — สภาพแวดล้อม azd ที่ทำซ้ำได้ด้วย Dev Containers และ GitHub Codespaces: `.devcontainer/devcontainer.json` แบบขั้นต่ำโดยใช้ `ghcr.io/azure/azure-dev/azd` ฟีเจอร์อย่างเป็นทางการ ฟีเจอร์เฉพาะภาษา `docker-in-docker` สำหรับโฮสต์คอนเทนเนอร์ และ `azd auth login --use-device-code` สำหรับการลงชื่อเข้าใช้ระยะไกล
- **🧩 Pulumi กับ azd** ส่วนใน `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`โครงสร้างโฟลเดอร์ Pulumi, stacks ที่แมปกับสภาพแวดล้อม azd และเอาต์พุตที่จำเป็น/การแท็ก และ `azd up` / `azd down` เวิร์กโฟลว์ที่เหมือนกัน
- **🎯 คำแนะนำการเลือกโฮสต์** ใน `docs/chapter-04-infrastructure/provisioning.md` — การเปรียบเทียบที่เข้าใจง่ายสำหรับผู้เริ่มต้นระหว่าง `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`และ `springapp`พร้อมคำแนะนำในการเลือกระหว่าง AKS กับ Azure Spring Apps
- **🛠️ บทแนะนำ Azure DevOps CI/และ CD** ใน `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`service connection ที่ใช้ workload identity federation (OIDC)ไฟล์ `azure-dev.yml`ที่สร้างขึ้น และการตั้งค่า variable group
- **🔑 Service Principals (รูปแบบที่ 4)** เพิ่มใน `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`การทำงานแบบไม่โต้ตอบ `azd auth login` โดยใช้ client secret เทียบกับข้อมูลรับรองแบบ federated/OIDC ว่าควรใช้เมื่อใด และวิธีจัดเก็บข้อมูลรับรองอย่างปลอดภัย
- **🪝 การจัดการข้อผิดพลาดของ hook** ส่วนย่อยใน `docs/chapter-04-infrastructure/deployment-guide.md` — exit codes และ `set -e`, `continueOnError`การทดสอบ hooks แยกเดี่ยวด้วย `azd hooks run`shell เฉพาะระบบปฏิบัติการ และ `--debug`
- **👥 ทีม / สภาพแวดล้อมที่ใช้ร่วมกัน** ส่วนใน `docs/chapter-03-configuration/configuration.md` — สิ่งที่อยู่ใน `.azure/`สิ่งที่ควรระบุใน gitignore สภาพแวดล้อมแยกตามนักพัฒนา `azd env list`/`select`และการระบุค่า environment ใน CI/และ CD
- **🧰 `azd restore` และขยาย `azd package`** คำอธิบายใน `resources/cheat-sheet.md` — กู้คืนการอ้างอิงและสร้างอาร์ติแฟกต์ที่พร้อมปรับใช้โดยไม่ทำการปรับใช้

#### เปลี่ยนแปลง
- **🧭 ตารางบทเรียนบทที่ 4** อัปเดตให้มีบทเรียนใหม่ “สร้างเทมเพลตของคุณเอง” (บทเรียนที่ 3)
- **🧭 ตารางบทเรียนบทที่ 1** อัปเดตให้มีบทเรียนใหม่ “Dev Containers และ Codespaces” (บทเรียนที่ 5); เชื่อมส่วนท้ายของหน้าการนำทางระหว่าง `bring-your-own-app.md` และ `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### เติมช่องว่างสำหรับผู้เริ่มต้น: บทเรียนลงมือปฏิบัติเรื่อง Multi-Agent, “นำแอปของคุณมาเอง”, Terraform และ CI/คำแนะนำการใช้งาน CD
**เวอร์ชันนี้ปิดช่องว่างสำคัญที่สุดสำหรับคู่มือฉบับสมบูรณ์สำหรับผู้เริ่มต้น ด้วยการเพิ่มบทเรียนลงมือปฏิบัติใหม่ 2 บท (คำแนะนำการใช้งาน Multi-Agent ที่พร้อมปรับใช้ และการเพิ่ม azd ให้กับแอปที่มีอยู่), คำแนะนำเบื้องต้นเกี่ยวกับ hooks ส่วน Terraform ร่วมกับ azd คำแนะนำแบบทีละขั้นตอนสำหรับไปป์ไลน์ GitHub Actions คำอธิบายส่วนขยายพรีวิวใหม่ และรายการตรวจสอบการยืนยันการปรับใช้อย่างชัดเจน.**

#### เพิ่ม
- **🤝 บทเรียนใหม่ในบทที่ 5** `docs/chapter-05-multi-agent/multi-agent-basics.md` — บทเรียนลงมือปฏิบัติเต็มรูปแบบสำหรับการปรับใช้เอเจนต์สองตัว (ตัวประสานงาน + ผู้เชี่ยวชาญเฉพาะด้าน) โดยใช้เทมเพลตจริง (`contoso-creative-writer`), ครอบคลุมว่าควรใช้ Multi-Agent เมื่อใด `azd up` เวิร์กโฟลว์ การทำความเข้าใจทรัพยากรที่ปรับใช้แล้ว การติดตามข้ามเอเจนต์ การปรับแต่ง และการล้างข้อมูล
- **📦 บทเรียนใหม่ในบทที่ 1** `docs/chapter-01-foundation/bring-your-own-app.md` — วิธีเพิ่ม azd ให้กับโปรเจ็กต์ที่มีอยู่ด้วยตัวเลือก `azd init` (“ใช้โค้ดในไดเรกทอรีปัจจุบัน”)การทำความเข้าใจ `azure.yaml` และ `infra/`, `azd infra generate`การตรวจหาโฮสต์ และการปรับใช้ด้วย `azd up`
- **🌐 Terraform ร่วมกับ azd** เพิ่มส่วนนี้ใน `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` การกำหนดค่า `.tf` โครงสร้างโฟลเดอร์ เอาต์พุตที่จำเป็น `AZURE_*` และ `azd-env-name` การติดแท็ก และ `azd up` / `azd down` เวิร์กโฟลว์ (ช่วยปิดช่องว่างที่ก่อนหน้านี้มีการกล่าวอ้างว่ารองรับ Terraform แต่แสดงเฉพาะ Bicep)
- **⚙️ คำแนะนำการใช้งาน GitHub Actions แบบทีละขั้นตอน** ใน `docs/chapter-08-production/production-ai-practices.md` — ตั้งแต่ที่เก็บ GitHub ไปจนถึงการปรับใช้อัตโนมัติ: `azd pipeline config`, ข้อมูลประจำตัวแบบรวมศูนย์ OIDC (ไม่มีข้อมูลลับที่จัดเก็บไว้), `azure-dev.yml`ที่สร้างขึ้น และคำแนะนำเกี่ยวกับข้อมูลลับเทียบกับตัวแปร
- **🪝 คำแนะนำเบื้องต้น “เพิ่งเริ่มใช้ hooks ใช่ไหม?”** ใน `docs/chapter-04-infrastructure/deployment-guide.md` — hook คืออะไร ตารางขั้นตอนของ hook ตัวอย่าง hook เบื้องต้น และวิธีเรียกใช้ hooks ด้วยตนเองโดยใช้ `azd hooks run`
- **✅ "รายการตรวจสอบ “ยืนยันการปรับใช้ของคุณ”** เพิ่มไว้ในขั้นตอนที่ 5 ของ `docs/chapter-01-foundation/first-project.md` — การทดสอบเบื้องต้น การตรวจสอบ health endpoint และเกณฑ์ความสำเร็จที่ชัดเจน
- **🧩 คำอธิบายส่วนขยายพรีวิวใหม่** `azure.ai.skills` และ `azure.ai.connections` (ส่วนขยายเหล่านี้คืออะไร และควรเลือกใช้เมื่อใด) ใน `docs/chapter-08-production/production-ai-practices.md`

#### เปลี่ยนแปลง
- **🧭 ตารางบทเรียนบทที่ 5** แก้ไขให้ถูกต้อง: `multi-agent-basics.md` ขณะนี้เป็นบทเรียนที่ 1 (บทเรียนเดียวที่ลงมือปฏิบัติได้เต็มรูปแบบ), พร้อมระบุอย่างตรงไปตรงมาว่าบทเรียนที่ 2 อยู่ในบทที่ 6 และสถานการณ์ Retail เป็นพิมพ์เขียวสถาปัตยกรรม ไม่ใช่เทมเพลตที่ใช้คำสั่งเดียว
- **🧭 ตารางบทเรียนบทที่ 1** ขณะนี้มีบทเรียนใหม่ “นำแอปของคุณมาเอง” แล้ว (บทเรียนที่ 4)
- **🔗 ส่วนท้ายของหน้าการนำทาง** อัปเดตแล้ว: `first-project.md` ขณะนี้มีลิงก์ไปยัง `bring-your-own-app.md`

#### แก้ไขแล้ว
- **🧱 ปิดช่องว่าง Terraform ที่ “มีการกล่าวอ้างแต่ไม่มีเนื้อหา”** — ก่อนหน้านี้หลักสูตรกล่าวถึงการรองรับ Terraform โดยไม่ได้แสดงวิธีใช้
- **🔀 แก้ไขลิงก์ข้ามบทที่ 5 ที่ทำให้เข้าใจผิด** ซึ่งสื่อว่ามีการติดตั้งใช้งาน Multi-Agent อย่างเต็มรูปแบบ ทั้งที่มีเพียงพิมพ์เขียวสถาปัตยกรรม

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

#### การอัปเดต AZD 1.25.6 คำสั่งวงจรชีวิตเอเจนต์แบบครบวงจร และการเปลี่ยนชื่อ Aspire
**เวอร์ชันนี้ตรวจสอบความถูกต้องของหลักสูตรอีกครั้งโดยอ้างอิงกับ `azd` `1.25.6` (มิถุนายน 2026) และ `azure.ai.agents` `0.1.40-preview` ส่วนขยาย พร้อมขยายคำแนะนำด้าน AI จาก “สร้างโครงเอเจนต์” ไปสู่การจัดการวงจรชีวิตเอเจนต์อย่างครบถ้วน (ทดสอบ → ประเมินผล → ปรับให้เหมาะสม → ตรวจสอบ → ลบ), นำเสนอส่วนขยายใหม่ `azure.ai.skills` และ `azure.ai.connections` พรีวิว และแจ้งการเปลี่ยนชื่อผลิตภัณฑ์จาก “.NET Aspire” เป็น “Aspire”.**

#### เพิ่ม
- **🔁 เนื้อหาวงจรชีวิตเอเจนต์แบบครบถ้วน** สำหรับผู้เริ่มต้นและวิศวกร AI ทั่วทั้งเอกสาร:
  - `docs/chapter-01-foundation/azd-basics.md` — ตารางวงจรชีวิต (สร้างโครง → ทดสอบ → วัดผล → ปรับปรุง → ตรวจสอบ → ล้างข้อมูล) เพิ่มไว้ในส่วนส่วนขยายและคำสั่ง AI
  - `docs/chapter-08-production/production-ai-practices.md` — ส่วนใหม่ “การจัดการวงจรชีวิตเอเจนต์” ครอบคลุม `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, และ `delete --force`
  - `resources/cheat-sheet.md` — ขยายเนื้อหาคำสั่ง AI Agent ด้วย `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, และ `delete --force`
- **🧩 ส่วนขยายพรีวิวใหม่** มีการบันทึกไว้: `azure.ai.skills` (ทักษะเอเจนต์ที่นำกลับมาใช้ซ้ำได้) และ `azure.ai.connections` (การเชื่อมต่อ Foundry) เพิ่มไว้ในตารางส่วนขยายและชีตสรุปคำสั่ง
- **⏱️ คำแนะนำเรื่องเวลาตอบสนอง** — `azd ai agent invoke` ขณะนี้ตัวอย่างระบุว่าแสดงค่าความหน่วงรวมและเวลาจนถึงไบต์แรก
- **📌 แบนเนอร์เวอร์ชัน** ใน README หลัก ชี้แนะผู้เรียนไปยัง `azd version` และ `azd upgrade`

#### เปลี่ยนแปลง
- **✅ อัปเดตเกณฑ์พื้นฐานสำหรับการตรวจสอบความถูกต้อง** จาก `azd 1.23.12` (มีนาคม 2026) เป็น `azd 1.25.6` (มิถุนายน 2026) ใน README ของทุกบทและเอกสารเวิร์กช็อป
- **🤖 หมายเหตุส่วนขยายในบทที่ 2** อัปเดตจาก `azure.ai.agents` `0.1.18-preview` เป็น `0.1.40-preview`
- **🧪 ตัวอย่างการตรวจสอบความถูกต้องของเวิร์กช็อป** (`azd version` เอาต์พุต) อัปเดตเป็น `1.25.6`
- **🧭 README “มีอะไรใหม่ใน azd วันนี้”"** ปรับปรุงใหม่เพื่อเน้นวงจรชีวิตเอเจนต์ตั้งแต่ต้นจนจบ ส่วนขยาย AI ใหม่ และการแก้ไขเพื่อให้ใช้งานได้สะดวกยิ่งขึ้นล่าสุด (`azd init` การทำงานซ้ำโดยไม่เกิดผลซ้ำ `azd auth login` การล้างโทเค็นที่หมดอายุ `azd tool` ข้อความแจ้งเตือนในการเรียกใช้ครั้งแรก)
- **📖 ไฟล์ agents.md ในบทที่ 2 (ตัวเลือกที่ 4)** ขณะนี้ชี้แนะผู้เรียนไปยังคำสั่งจัดการวงจรชีวิตหลังการปรับใช้ แทนที่จะจบลงที่ `azd up`

#### แก้ไขแล้ว
- **🏷️ การตั้งชื่อผลิตภัณฑ์** — เพิ่มหมายเหตุเรื่องการเปลี่ยนชื่อ Aspire (“ .NET Aspire” ใช้ชื่อ “Aspire” แล้ว); การรองรับ Aspire ของ azd ยังคงไม่เปลี่ยนแปลง
- **🔎 การตรวจสอบความถูกต้องของรุ่นที่เผยแพร่จริง** ยืนยันกับฟีดรุ่นของ Azure Developer CLI แล้ว: CLI รุ่นเสถียร `1.25.6` (2026-06-12) และ `azure.ai.agents` `0.1.40-preview` (2026-06-15)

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

#### คำชี้แจงสำหรับผู้เริ่มต้น การตรวจสอบการตั้งค่า และการปรับปรุงคำสั่ง AZD ขั้นสุดท้าย
**เวอร์ชันนี้ต่อยอดจากการตรวจสอบ AZD รุ่น 1.23 โดยปรับปรุงเอกสารให้เหมาะกับผู้เริ่มต้น: ชี้แจงคำแนะนำให้ใช้ AZD เป็นหลักสำหรับการรับรองความถูกต้อง เพิ่มสคริปต์ตรวจสอบการตั้งค่าในเครื่อง ตรวจสอบคำสั่งสำคัญกับ AZD CLI ที่ใช้งานจริง และนำการอ้างอิงคำสั่งจากแหล่งภาษาอังกฤษที่ล้าสมัยซึ่งยังเหลืออยู่นอกบันทึกการเปลี่ยนแปลงออก.**

#### เพิ่ม
- **🧪 สคริปต์ตรวจสอบการตั้งค่าสำหรับผู้เริ่มต้น** พร้อม `validate-setup.ps1` และ `validate-setup.sh` เพื่อให้ผู้เรียนตรวจสอบเครื่องมือที่จำเป็นได้ก่อนเริ่มบทที่ 1
- **✅ ขั้นตอนตรวจสอบการตั้งค่าตั้งแต่เริ่มต้น** ใน README หลักและ README บทที่ 1 เพื่อให้พบข้อกำหนดเบื้องต้นที่ขาดหายก่อน `azd up`

#### เปลี่ยนแปลง
- **🔐 คำแนะนำการรับรองความถูกต้องสำหรับผู้เริ่มต้น** ขณะนี้ระบุอย่างสม่ำเสมอว่า `azd auth login` เป็นแนวทางหลักสำหรับเวิร์กโฟลว์ AZD โดยระบุว่า `az login` เป็นทางเลือก เว้นแต่จะใช้คำสั่ง Azure CLI โดยตรง
- **📚 ขั้นตอนเริ่มต้นใช้งานบทที่ 1** ขณะนี้แนะนำให้ผู้เรียนตรวจสอบการตั้งค่าในเครื่องก่อนติดตั้ง รับรองความถูกต้อง และทำขั้นตอนการปรับใช้ครั้งแรก
- **🛠️ ข้อความจากตัวตรวจสอบ** ขณะนี้แยกข้อกำหนดที่ต้องมีออกจากคำเตือน Azure CLI ซึ่งเป็นทางเลือก สำหรับเส้นทางเริ่มต้นที่ใช้ AZD เท่านั้นอย่างชัดเจน
- **📖 เอกสารการกำหนดค่า การแก้ไขปัญหา และตัวอย่าง** ขณะนี้แยกความแตกต่างระหว่างการรับรองความถูกต้อง AZD ที่จำเป็นกับการลงชื่อเข้าใช้ Azure CLI ซึ่งเป็นทางเลือก ในกรณีที่ก่อนหน้านี้นำเสนอทั้งสองอย่างโดยไม่มีบริบท

#### แก้ไขแล้ว
- **📋 การอ้างอิงคำสั่งจากแหล่งภาษาอังกฤษที่ยังเหลืออยู่** อัปเดตให้เป็นรูปแบบ AZD ปัจจุบัน รวมถึง `azd config show` ในชีตสรุปคำสั่ง และ `azd monitor --overview` ในส่วนที่ต้องการคำแนะนำภาพรวมของ Azure Portal
- **🧭 การกล่าวอ้างเกี่ยวกับผู้เริ่มต้นในบทที่ 1** ปรับถ้อยคำให้ระมัดระวังขึ้น เพื่อไม่กล่าวเกินจริงว่าเทมเพลตและทรัพยากร Azure ทั้งหมดจะไม่มีข้อผิดพลาดหรือย้อนกลับได้อย่างแน่นอน
- **🔎 การตรวจสอบ CLI ที่ใช้งานจริง** ยืนยันการรองรับปัจจุบันสำหรับ `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, และ `azd down --force --purge`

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

#### การตรวจสอบ AZD 1.23.12 การขยายสภาพแวดล้อมเวิร์กช็อป และการอัปเดตโมเดล AI
**เวอร์ชันนี้ดำเนินการตรวจสอบเอกสารโดยอ้างอิงกับ `azd` `1.23.12`, อัปเดตตัวอย่างคำสั่ง AZD ที่ล้าสมัย ปรับคำแนะนำโมเดล AI ให้ตรงกับค่าเริ่มต้นปัจจุบัน และขยายคำแนะนำเวิร์กช็อปให้รองรับ dev containers และการโคลนในเครื่อง นอกเหนือจาก GitHub Codespaces.**

#### เพิ่ม
- **✅ หมายเหตุการตรวจสอบความถูกต้องในบทหลักและเอกสารเวิร์กช็อป** เพื่อระบุเกณฑ์ AZD ที่ผ่านการทดสอบอย่างชัดเจนสำหรับผู้เรียนที่ใช้ CLI รุ่นใหม่กว่าหรือเก่ากว่า
- **⏱️ คำแนะนำเรื่องการหมดเวลาของการปรับใช้** สำหรับการปรับใช้แอป AI ที่ใช้เวลานานโดยใช้ `azd deploy --timeout 1800`
- **🔎 ขั้นตอนการตรวจสอบส่วนขยาย** ด้วย `azd extension show azure.ai.agents` ในเอกสารเวิร์กโฟลว์ AI
- **🌐 คำแนะนำเกี่ยวกับสภาพแวดล้อมเวิร์กช็อปที่ครอบคลุมมากขึ้น** ครอบคลุม GitHub Codespaces, dev containers และการโคลนในเครื่องด้วย MkDocs

#### เปลี่ยนแปลง
- **📚 ไฟล์ README บทนำของบทต่าง ๆ** ขณะนี้ระบุอย่างสม่ำเสมอว่าตรวจสอบความถูกต้องโดยอ้างอิงกับ `azd 1.23.12` ในส่วนพื้นฐาน การกำหนดค่า โครงสร้างพื้นฐาน Multi-Agent ก่อนการปรับใช้ การแก้ไขปัญหา และการใช้งานจริง
- **🛠️ การอ้างอิงคำสั่ง AZD** อัปเดตเป็นรูปแบบปัจจุบันทั่วทั้งเอกสาร:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` หรือ `azd env get-value(s)` ขึ้นอยู่กับบริบท
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` ในส่วนที่ต้องการภาพรวมของ Application Insights
- **🧪 ตัวอย่างการจัดเตรียมพรีวิว** ทำให้ง่ายขึ้นให้ใช้รูปแบบปัจจุบันที่รองรับ เช่น `azd provision --preview` และ `azd provision --preview -e production`
- **🧭 ขั้นตอนเวิร์กช็อป** อัปเดตเพื่อให้ผู้เรียนทำแล็บได้ใน Codespaces, dev container หรือการโคลนในเครื่อง แทนที่จะสมมติว่าต้องใช้ Codespaces เท่านั้น
- **🔐 คำแนะนำการรับรองความถูกต้อง** ขณะนี้แนะนำให้ใช้ `azd auth login` สำหรับเวิร์กโฟลว์ AZD โดยระบุว่า `az login` เป็นทางเลือกเมื่อใช้คำสั่ง Azure CLI โดยตรง

#### แก้ไขแล้ว
- **🪟 คำสั่งติดตั้งบน Windows** ปรับให้ใช้ตัวพิมพ์เล็กใหญ่ของแพ็กเกจตามรูปแบบปัจจุบัน `winget` ในคู่มือการติดตั้ง
- **🐧 คำแนะนำการติดตั้งบน Linux** แก้ไขเพื่อหลีกเลี่ยงคำแนะนำตัวจัดการแพ็กเกจเฉพาะดิสโทรที่ไม่รองรับ `azd` และชี้ไปยังไฟล์รุ่นที่เผยแพร่แทนเมื่อเหมาะสม
- **📦 ตัวอย่างโมเดล AI** ปรับปรุงจากค่าเริ่มต้นรุ่นเก่า เช่น `gpt-35-turbo` และ `text-embedding-ada-002` เป็นตัวอย่างปัจจุบัน เช่น `gpt-4.1-mini`, `gpt-4.1`และ `text-embedding-3-large`
- **📋 ตัวอย่างการปรับใช้และการวินิจฉัย** แก้ไขให้ใช้คำสั่งสภาพแวดล้อมและสถานะปัจจุบันในบันทึก สคริปต์ และขั้นตอนการแก้ไขปัญหา
- **⚙แนวทาง GitHub Actions** อัปเดตจาก `Azure/setup-azd@v1.0.0` เป็น `Azure/setup-azd@v2`
- **🤖 MCP/แนวทางการยินยอมของ Copilot** อัปเดตจาก `azd mcp consent` เป็น `azd copilot consent list`

#### ปรับปรุง
- **🧠 แนวทางในบท AI** อธิบายพฤติกรรมที่อ่อนไหวต่อพรีวิวได้ดียิ่งขึ้น `azd ai` พฤติกรรม การเข้าสู่ระบบเฉพาะผู้เช่า การใช้งานส่วนขยายปัจจุบัน และคำแนะนำการปรับใช้โมเดลที่อัปเดตแล้ว
- **🧪 คำแนะนำในเวิร์กช็อป** ใช้ตัวอย่างเวอร์ชันที่สมจริงยิ่งขึ้น และอธิบายการตั้งค่าสภาพแวดล้อมได้ชัดเจนขึ้นสำหรับแล็บภาคปฏิบัติ
- **📈 เอกสารด้านการใช้งานจริงและการแก้ไขปัญหา** สอดคล้องกับตัวอย่างการตรวจสอบ การใช้โมเดลสำรอง และระดับค่าใช้จ่ายในปัจจุบันมากขึ้น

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

#### คำสั่ง AZD AI CLI การตรวจสอบเนื้อหา และการขยายเทมเพลต
**เวอร์ชันนี้เพิ่ม `azd ai`, `azd extension`และ `azd mcp` ความครอบคลุมของคำสั่งในทุกบทที่เกี่ยวข้องกับ AI แก้ไขลิงก์เสียและโค้ดที่เลิกใช้แล้วใน agents.md อัปเดตเอกสารสรุป และปรับปรุงส่วน Example Templates ใหม่ด้วยคำอธิบายที่ผ่านการตรวจสอบและเทมเพลต Azure AI AZD ใหม่.**

#### เพิ่ม
- **🤖 เนื้อหา AZD AI CLI** ใน 7 ไฟล์ (ก่อนหน้านี้มีเฉพาะในบทที่ 8):
  - `docs/chapter-01-foundation/azd-basics.md` — เพิ่มส่วน "ส่วนขยายและคำสั่ง AI" เพื่อแนะนำ `azd extension`, `azd ai agent init`และ `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — ตัวเลือกที่ 4: `azd ai agent init` พร้อมตารางเปรียบเทียบ (แนวทางเทมเพลตกับ manifest)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — ส่วนย่อย "ส่วนขยาย AZD สำหรับ Foundry" และ "การปรับใช้แบบ Agent-First"
  - `docs/chapter-05-multi-agent/README.md` — เริ่มต้นใช้งานด่วนแสดงทั้งเส้นทางการปรับใช้แบบเทมเพลตและแบบ manifest
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — ส่วนการปรับใช้เพิ่ม `azd ai agent init` ตัวเลือก
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — ส่วนย่อย "คำสั่งส่วนขยาย AZD AI สำหรับการวินิจฉัย"
  - `resources/cheat-sheet.md` — เพิ่มส่วน "คำสั่ง AI และส่วนขยาย" พร้อม `azd extension`, `azd ai agent init`, `azd mcp`และ `azd infra generate`
- **📦 เทมเพลตตัวอย่าง AZD AI ใหม่** ใน `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — แชต RAG ด้วย .NET พร้อม Blazor WebAssembly, Semantic Kernel และรองรับการแชตด้วยเสียง
  - **azure-search-openai-demo-java** — แชต RAG ด้วย Java โดยใช้ Langchain4J และ ACA/ตัวเลือกการปรับใช้ AKS
  - **contoso-creative-writer** — แอปเขียนเชิงสร้างสรรค์แบบหลายเอเจนต์ โดยใช้ Azure AI Agent Service, Bing Grounding และ Prompty
  - **serverless-chat-langchainjs** — RAG แบบไร้เซิร์ฟเวอร์โดยใช้ Azure Functions + LangChain.js + Cosmos DB พร้อมรองรับการพัฒนาในเครื่องด้วย Ollama
  - **chat-with-your-data-solution-accelerator** — ตัวเร่งการพัฒนา RAG ระดับองค์กร พร้อมพอร์ทัลผู้ดูแลระบบ การผสานรวม Teams และ PostgreSQL/ตัวเลือก Cosmos DB
  - **azure-ai-travel-agents** — แอปอ้างอิงการประสานงาน MCP แบบหลายเอเจนต์ พร้อมเซิร์ฟเวอร์ใน .NET, Python, Java และ TypeScript
  - **azd-ai-starter** — เทมเพลตเริ่มต้น Bicep สำหรับโครงสร้างพื้นฐาน Azure AI แบบมินิมัล
  - **🔗 ลิงก์ไปยังแกลเลอรี Awesome AZD AI** — อ้างอิงไปยัง [แกลเลอรี awesome-azd AI](https://azure.github.io/awesome-azd/?tags=ai) (เทมเพลตกว่า 80 รายการ)

#### แก้ไขแล้ว
- **🔗 การนำทางใน agents.md**: ลิงก์ก่อนหน้า/และถัดไปตรงกับลำดับบทเรียนใน README ของบทที่ 2 แล้ว (การผสานรวม Microsoft Foundry → Agents → การปรับใช้โมเดล AI)
- **🔗 ลิงก์เสียใน agents.md**: `production-ai-practices.md` แก้ไขเป็น `../chapter-08-production/production-ai-practices.md` (3 จุด)
- **📦 โค้ดที่เลิกใช้แล้วใน agents.md**: แทนที่ `opencensus` ด้วย `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 API ที่ไม่ถูกต้องใน agents.md**: ย้าย `max_tokens` จาก `create_agent()` ไปยัง `create_run()` ในฐานะ `max_completion_tokens`
- **🔢 การนับโทเค็นใน agents.md**: แทนที่ค่าประมาณแบบคร่าว ๆ `len//4` ด้วย `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: แก้ไขบริการจาก "Cognitive Search + App Service" เป็น "Azure AI Search + Azure Container Apps" (เปลี่ยนโฮสต์เริ่มต้นในเดือนตุลาคม 2024)
- **contoso-chat**: อัปเดตคำอธิบายให้อ้างอิง Azure AI Foundry + Prompty ให้ตรงกับชื่อและชุดเทคโนโลยีจริงของ repo

#### นำออกแล้ว
- **ai-document-processing**: นำการอ้างอิงเทมเพลตที่ใช้งานไม่ได้ออก (repo ไม่สามารถเข้าถึงแบบสาธารณะในฐานะเทมเพลต AZD ได้)

#### ปรับปรุง
- **📝 แบบฝึกหัดใน agents.md**: แบบฝึกหัดที่ 1 แสดงผลลัพธ์ที่คาดหวังและ `azd monitor` ขั้นตอน; แบบฝึกหัดที่ 2 เพิ่มโค้ด `FunctionTool` การลงทะเบียนแบบเต็ม; แบบฝึกหัดที่ 3 แทนที่คำแนะนำที่คลุมเครือด้วยคำสั่ง `prepdocs.py` ที่ชัดเจน
- **📚 แหล่งข้อมูลใน agents.md**: อัปเดตลิงก์เอกสารเป็นเอกสารและคู่มือเริ่มต้นใช้งาน Azure AI Agent Service ฉบับปัจจุบัน
- **📋 ตารางขั้นตอนถัดไปใน agents.md**: เพิ่มลิงก์ AI Workshop Lab เพื่อให้ครอบคลุมเนื้อหาทั้งบท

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
**เวอร์ชันนี้ปรับปรุงการนำทางระหว่างบทใน README.md ด้วยรูปแบบตารางที่ดียิ่งขึ้น.**

#### เปลี่ยนแปลง
- **ตารางแผนผังหลักสูตร**: ปรับปรุงโดยเพิ่มลิงก์ไปยังบทเรียนโดยตรง การประเมินระยะเวลา และระดับความซับซ้อน
- **จัดระเบียบโฟลเดอร์**: นำโฟลเดอร์เก่าที่ซ้ำซ้อนออก (การปรับใช้/, เริ่มต้นใช้งาน/, ก่อนการปรับใช้/, การแก้ไขปัญหา/)
- **ตรวจสอบลิงก์**: ตรวจสอบลิงก์ภายในกว่า 21 รายการในตารางแผนผังหลักสูตรแล้ว

### [v3.16.0] - 2026-02-05

#### อัปเดตชื่อผลิตภัณฑ์
**เวอร์ชันนี้อัปเดตการอ้างอิงผลิตภัณฑ์ให้เป็นไปตามแบรนด์ Microsoft ปัจจุบัน.**

#### เปลี่ยนแปลง
- **Microsoft Foundry → Microsoft Foundry**: อัปเดตการอ้างอิงทั้งหมดในไฟล์ที่ไม่ใช่ไฟล์แปลภาษา
- **Azure AI Agent Service → Foundry Agents**: อัปเดตชื่อบริการให้สอดคล้องกับแบรนด์ปัจจุบัน

#### ไฟล์ที่อัปเดต
- `README.md` - หน้าหลักสูตรหลัก
- `changelog.md` - ประวัติเวอร์ชัน
- `course-outline.md` - โครงสร้างหลักสูตร
- `docs/chapter-02-ai-development/agents.md` - คู่มือ AI agents
- `examples/README.md` - เอกสารตัวอย่าง
- `workshop/README.md` - หน้าหลักเวิร์กช็อป
- `workshop/docs/index.md` - ดัชนีเวิร์กช็อป
- `workshop/docs/instructions/*.md` - ไฟล์คำแนะนำเวิร์กช็อปทั้งหมด

---

### [v3.15.0] - 2026-02-05

#### ปรับโครงสร้าง repository ครั้งใหญ่: ตั้งชื่อโฟลเดอร์ตามบท
**เวอร์ชันนี้ปรับโครงสร้างเอกสารให้เป็นโฟลเดอร์เฉพาะของแต่ละบท เพื่อให้นำทางได้ชัดเจนยิ่งขึ้น.**

#### เปลี่ยนชื่อโฟลเดอร์
แทนที่โฟลเดอร์เดิมด้วยโฟลเดอร์ที่ระบุหมายเลขบท:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- เพิ่มใหม่: `docs/chapter-05-multi-agent/`

#### การย้ายไฟล์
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

#### เพิ่มแล้ว
- **📚 ไฟล์ README ของบท**: สร้าง README.md ในแต่ละโฟลเดอร์บท โดยมี:
  - วัตถุประสงค์การเรียนรู้และระยะเวลา
  - ตารางบทเรียนพร้อมคำอธิบาย
  - คำสั่งเริ่มต้นใช้งานด่วน
  - การนำทางไปยังบทอื่น

#### เปลี่ยนแปลง
- **🔗 อัปเดตลิงก์ภายในทั้งหมด**: อัปเดตเส้นทางกว่า 78 รายการในไฟล์เอกสารทั้งหมด
- **🗺️ README.md หลัก**: อัปเดตแผนผังหลักสูตรให้ใช้โครงสร้างบทใหม่
- **📝 ตัวอย่าง/README.md**: อัปเดตการอ้างอิงข้ามไปยังโฟลเดอร์บท

#### นำออกแล้ว
- โครงสร้างโฟลเดอร์เก่า (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### ปรับโครงสร้าง repository: การนำทางตามบท
**เวอร์ชันนี้เพิ่มไฟล์ README สำหรับการนำทางตามบท (ถูกแทนที่ด้วย v3.15.0).**

---

### [v3.13.0] - 2026-02-05

#### คู่มือ AI Agents ใหม่
**เวอร์ชันนี้เพิ่มคู่มือฉบับครบถ้วนสำหรับการปรับใช้ AI agents ด้วย Azure Developer CLI.**

#### เพิ่มแล้ว
- **🤖 เอกสาร/microsoft-foundry/agents.md**: คู่มือฉบับครบถ้วนซึ่งครอบคลุม:
  - AI agents คืออะไร และแตกต่างจากแชตบอตอย่างไร
  - เทมเพลต agent เริ่มต้นใช้งานด่วนสามรายการ (Foundry Agents, Prompty, RAG)
  - รูปแบบสถาปัตยกรรม agent (agent เดี่ยว, RAG, หลาย agent)
  - การกำหนดค่าและปรับแต่งเครื่องมือ
  - การตรวจสอบและติดตามเมตริก
  - ข้อควรพิจารณาด้านค่าใช้จ่ายและการเพิ่มประสิทธิภาพ
  - สถานการณ์การแก้ไขปัญหาที่พบบ่อย
  - แบบฝึกหัดภาคปฏิบัติสามรายการพร้อมเกณฑ์ความสำเร็จ

#### โครงสร้างเนื้อหา
- **บทนำ**: แนวคิดเกี่ยวกับ agent สำหรับผู้เริ่มต้น
- **เริ่มต้นใช้งานด่วน**: ปรับใช้ agents ด้วย `azd init --template get-started-with-ai-agents`
- **รูปแบบสถาปัตยกรรม**: แผนภาพแสดงรูปแบบ agent
- **การกำหนดค่า**: การตั้งค่าเครื่องมือและตัวแปรสภาพแวดล้อม
- **การตรวจสอบ**: การผสานรวม Application Insights
- **แบบฝึกหัด**: การเรียนรู้ภาคปฏิบัติแบบค่อยเป็นค่อยไป (รายการละ 20–45 นาที)

---

### [v3.12.0] - 2026-02-05

#### อัปเดตสภาพแวดล้อม DevContainer
**เวอร์ชันนี้อัปเดตการกำหนดค่าคอนเทนเนอร์สำหรับการพัฒนา โดยใช้เครื่องมือที่ทันสมัยและค่าเริ่มต้นที่ดียิ่งขึ้นสำหรับประสบการณ์เรียนรู้ AZD.**

#### เปลี่ยนแปลง
- **🐳 อิมเมจพื้นฐาน**: อัปเดตจาก `python:3.12-bullseye` เป็น `python:3.12-bookworm` (Debian stable เวอร์ชันล่าสุด)
- **📛 ชื่อคอนเทนเนอร์**: เปลี่ยนชื่อจาก "Python 3" เป็น "AZD for Beginners" เพื่อความชัดเจน

#### เพิ่มแล้ว
- **🔧 ฟีเจอร์ Dev Container ใหม่**:
  - `azure-cli` เปิดใช้การรองรับ Bicep ด้วย
  - `node:20` (เวอร์ชัน LTS สำหรับเทมเพลต AZD)
  - `github-cli` สำหรับการจัดการเทมเพลต
  - `docker-in-docker` สำหรับการปรับใช้ container apps

- **🔌 การส่งต่อพอร์ต**: กำหนดค่าพอร์ตล่วงหน้าสำหรับการพัฒนาที่ใช้บ่อย:
  - 8000 (พรีวิว MkDocs)
  - 3000 (เว็บแอป)
  - 5000 (Python Flask)
  - 8080 (API)

- **🧩 ส่วนขยาย VS Code ใหม่**:
  - `ms-python.vscode-pylance` - IntelliSense สำหรับ Python ที่ดียิ่งขึ้น
  - `ms-azuretools.vscode-azurefunctions` - รองรับ Azure Functions
  - `ms-azuretools.vscode-docker` - รองรับ Docker
  - `ms-azuretools.vscode-bicep` - รองรับภาษา Bicep
  - `ms-azure-devtools.azure-resource-groups` - การจัดการทรัพยากร Azure
  - `yzhang.markdown-all-in-one` - การแก้ไข Markdown
  - `DavidAnson.vscode-markdownlint` - การตรวจสอบ Lint ของ Markdown
  - `bierner.markdown-mermaid` - รองรับไดอะแกรม Mermaid
  - `redhat.vscode-yaml` - รองรับ YAML (สำหรับ azure.yaml)
  - `eamodio.gitlens` - การแสดงภาพ Git
  - `mhutchie.git-graph` - ประวัติ Git

- **⚙การตั้งค่า VS Code ⚙️**: เพิ่มการตั้งค่าเริ่มต้นสำหรับตัวแปลภาษา Python การจัดรูปแบบเมื่อบันทึก และการตัดช่องว่าง

- **📦 อัปเดต requirements-dev.txt**:
  - เพิ่มปลั๊กอินย่อขนาด MkDocs
  - เพิ่ม pre-commit เพื่อคุณภาพโค้ด
  - เพิ่มแพ็กเกจ Azure SDK (azure-identity, azure-mgmt-resource)

#### แก้ไขแล้ว
- **คำสั่งหลังสร้าง**: ตรวจสอบการติดตั้ง AZD และ Azure CLI เมื่อเริ่มคอนเทนเนอร์แล้ว

---

### [v3.11.0] - 2026-02-05

#### ปรับปรุง README ให้เหมาะสำหรับผู้เริ่มต้น
**เวอร์ชันนี้ปรับปรุง README.md อย่างมากเพื่อให้ผู้เริ่มต้นเข้าถึงได้ง่ายขึ้น และเพิ่มแหล่งข้อมูลสำคัญสำหรับนักพัฒนา AI.**

#### เพิ่มแล้ว
- **🆚 การเปรียบเทียบ Azure CLI กับ AZD**: คำอธิบายที่ชัดเจนว่าควรใช้เครื่องมือแต่ละอย่างเมื่อใด พร้อมตัวอย่างที่นำไปใช้ได้จริง
- **🌟 ลิงก์ Awesome AZD**: ลิงก์โดยตรงไปยังแกลเลอรีเทมเพลตชุมชนและแหล่งข้อมูลสำหรับการร่วมสนับสนุน:
  - [แกลเลอรี Awesome AZD](https://azure.github.io/awesome-azd/) - เทมเพลตพร้อมปรับใช้มากกว่า 200 รายการ
  - [ส่งเทมเพลต](https://github.com/Azure/awesome-azd/issues) - การมีส่วนร่วมจากชุมชน
- **🎯 คู่มือเริ่มต้นฉบับย่อ**: ส่วนเริ่มต้นใช้งานแบบ 3 ขั้นตอนที่เข้าใจง่ายขึ้น (ติดตั้ง → เข้าสู่ระบบ → ปรับใช้)
- **📊 ตารางนำทางตามประสบการณ์**: คำแนะนำที่ชัดเจนว่าควรเริ่มต้นตรงไหนโดยพิจารณาจากประสบการณ์ของนักพัฒนา

#### เปลี่ยนแปลงแล้ว
- **โครงสร้าง README**: จัดเรียงใหม่ให้นำเสนอข้อมูลอย่างเป็นลำดับ โดยแสดงข้อมูลสำคัญก่อน
- **ส่วนแนะนำ**: เขียนใหม่เพื่ออธิบาย “ความมหัศจรรย์ของ `azd up`” สำหรับผู้เริ่มต้นโดยสมบูรณ์
- **นำเนื้อหาที่ซ้ำกันออก**: นำส่วนการแก้ไขปัญหาที่ซ้ำกันออก
- **คำสั่งแก้ไขปัญหา**: แก้ไขแล้ว `azd logs` การอ้างอิงให้ใช้ `azd monitor --logs`

#### แก้ไขแล้ว
- **🔐 คำสั่งการรับรองความถูกต้อง**: เพิ่ม `azd auth login` และ `azd auth logout` ลงใน cheat-sheet.md
- **การอ้างอิงคำสั่งที่ไม่ถูกต้อง**: นำ `azd logs` ที่เหลือออกจากส่วนการแก้ไขปัญหาใน README

#### หมายเหตุ
- **ขอบเขต**: การเปลี่ยนแปลงมีผลกับ README.md หลักและ/cheat-sheet.md
- **กลุ่มเป้าหมาย**: การปรับปรุงนี้มุ่งเน้นนักพัฒนาที่เพิ่งเริ่มใช้ AZD โดยเฉพาะ

---

### [v3.10.0] - 2026-02-05

#### อัปเดตความถูกต้องของคำสั่ง Azure Developer CLI
**เวอร์ชันนี้แก้ไขคำสั่ง AZD ที่ไม่มีอยู่จริงทั่วทั้งเอกสาร เพื่อให้ตัวอย่างโค้ดทั้งหมดใช้ไวยากรณ์ Azure Developer CLI ที่ถูกต้อง.**

#### แก้ไขแล้ว
- **🔧 นำคำสั่ง AZD ที่ไม่มีอยู่จริงออก**: ตรวจสอบและแก้ไขคำสั่งที่ไม่ถูกต้องอย่างครอบคลุม:
  - `azd logs` (ไม่มีอยู่จริง) → แทนที่ด้วย `azd monitor --logs` หรือคำสั่ง Azure CLI
  - `azd service` คำสั่งย่อย (ไม่มีอยู่จริง) → แทนที่ด้วย `azd show` และ Azure CLI
  - `azd infra import/export/validate` (ไม่มีอยู่จริง) → นำออกหรือแทนที่ด้วยทางเลือกที่ถูกต้อง
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` แฟล็ก (ไม่มีอยู่จริง) → นำออก
  - `azd provision --what-if/--rollback` แฟล็ก (ไม่มีอยู่จริง) → อัปเดตให้ใช้ `--preview`
  - `azd config validate` (ไม่มีอยู่จริง) → แทนที่ด้วย `azd config list`
  - `azd info`, `azd history`, `azd metrics` (ไม่มีอยู่จริง) → นำออก

- **📚 ไฟล์ที่อัปเดตเพื่อแก้ไขคำสั่ง**:
  - `resources/cheat-sheet.md`: ปรับปรุงการอ้างอิงคำสั่งครั้งใหญ่
  - `docs/deployment/deployment-guide.md`: แก้ไขกลยุทธ์การย้อนกลับและการปรับใช้
  - `docs/troubleshooting/debugging.md`: แก้ไขส่วนการวิเคราะห์บันทึก
  - `docs/troubleshooting/common-issues.md`: อัปเดตคำสั่งแก้ไขปัญหา
  - `docs/troubleshooting/ai-troubleshooting.md`: แก้ไขส่วนการดีบัก AZD
  - `docs/getting-started/azd-basics.md`: แก้ไขคำสั่งการตรวจติดตาม
  - `docs/getting-started/first-project.md`: อัปเดตตัวอย่างการตรวจติดตามและการดีบัก
  - `docs/getting-started/installation.md`: แก้ไขตัวอย่างความช่วยเหลือและเวอร์ชัน
  - `docs/pre-deployment/application-insights.md`: แก้ไขคำสั่งดูบันทึก
  - `docs/pre-deployment/coordination-patterns.md`: แก้ไขคำสั่งดีบักเอเจนต์

- **📝 อัปเดตการอ้างอิงเวอร์ชัน**: 
  - `docs/getting-started/installation.md`: เปลี่ยน `1.5.0` เวอร์ชันที่ระบุค่าคงที่เป็น `1.x.x` แบบทั่วไปพร้อมลิงก์ไปยังรุ่นต่าง ๆ

#### เปลี่ยนแปลงแล้ว
- **กลยุทธ์การย้อนกลับ**: อัปเดตเอกสารให้ใช้การย้อนกลับโดยอิง Git (AZD ไม่มีฟังก์ชันย้อนกลับในตัว)
- **การดูบันทึก**: แทนที่การอ้างอิง `azd logs` ด้วย `azd monitor --logs`, `azd monitor --live`และคำสั่ง Azure CLI
- **ส่วนประสิทธิภาพ**: นำแฟล็กการปรับใช้แบบขนานที่ไม่มีอยู่จริงออก/และแฟล็กการปรับใช้แบบเพิ่มทีละส่วน พร้อมระบุทางเลือกที่ถูกต้อง

#### รายละเอียดทางเทคนิค
- **คำสั่ง AZD ที่ถูกต้อง**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **แฟล็ก azd monitor ที่ถูกต้อง**: `--live`, `--logs`, `--overview`
- **ฟีเจอร์ที่นำออก**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### หมายเหตุ
- **การตรวจสอบยืนยัน**: ตรวจสอบคำสั่งกับ Azure Developer CLI v1.23.x แล้ว

---

### [v3.9.0] - 2026-02-05

#### อัปเดตการจบเวิร์กช็อปและคุณภาพเอกสาร
**เวอร์ชันนี้ทำโมดูลเวิร์กช็อปแบบอินเทอร์แอกทีฟให้เสร็จสมบูรณ์ แก้ไขลิงก์เอกสารที่เสียทั้งหมด และปรับปรุงคุณภาพเนื้อหาโดยรวมสำหรับนักพัฒนา AI ที่ใช้ Microsoft AZD.**

#### เพิ่มแล้ว
- **📝 CONTRIBUTING.md**: เอกสารแนวทางการร่วมพัฒนาใหม่ ซึ่งประกอบด้วย:
  - คำแนะนำที่ชัดเจนสำหรับการรายงานปัญหาและเสนอการเปลี่ยนแปลง
  - มาตรฐานเอกสารสำหรับเนื้อหาใหม่
  - แนวทางตัวอย่างโค้ดและหลักเกณฑ์การเขียนข้อความคอมมิต
  - ข้อมูลการมีส่วนร่วมกับชุมชน

#### เสร็จสมบูรณ์แล้ว
- **🎯 โมดูลเวิร์กช็อป 7 (สรุปปิดท้าย)**: โมดูลสรุปปิดท้ายที่เสร็จสมบูรณ์ พร้อมด้วย:
  - สรุปผลงานที่ได้จากเวิร์กช็อปอย่างครอบคลุม
  - ส่วนแนวคิดสำคัญที่ได้เรียนรู้ ครอบคลุม AZD เทมเพลต และ Microsoft Foundry
  - คำแนะนำสำหรับการเรียนรู้ต่อเนื่อง
  - แบบฝึกหัดท้าทายในเวิร์กช็อป พร้อมระดับความยาก
  - ลิงก์รับข้อเสนอแนะและขอรับการสนับสนุนจากชุมชน

- **📚 โมดูลเวิร์กช็อป 3 (แยกส่วนประกอบ)**: อัปเดตวัตถุประสงค์การเรียนรู้ โดยเพิ่ม:
  - คำแนะนำการเปิดใช้งาน GitHub Copilot ร่วมกับเซิร์ฟเวอร์ MCP
  - ความเข้าใจเกี่ยวกับโครงสร้างโฟลเดอร์ของเทมเพลต AZD
  - โครงสร้างพื้นฐานในรูปแบบโค้ด (Bicep) รูปแบบการจัดระเบียบ
  - คำแนะนำสำหรับแล็บภาคปฏิบัติ

- **🔧 โมดูลเวิร์กช็อป 6 (รื้อถอน)**: เสร็จสมบูรณ์แล้ว พร้อมด้วย:
  - วัตถุประสงค์ด้านการล้างทรัพยากรและการจัดการค่าใช้จ่าย
  - `azd down` การใช้งานเพื่อยกเลิกการจัดเตรียมโครงสร้างพื้นฐานอย่างปลอดภัย
  - คำแนะนำในการกู้คืนบริการ Cognitive Services ที่ถูกลบแบบ Soft-delete
  - โจทย์สำรวจเพิ่มเติมสำหรับ GitHub Copilot และ Azure Portal

#### แก้ไขแล้ว
- **🔗 แก้ไขลิงก์ที่เสีย**: แก้ไขลิงก์เอกสารภายในที่เสียมากกว่า 15 รายการ:
  - `docs/ai-foundry/ai-model-deployment.md`: แก้ไขเส้นทางไปยัง microsoft-foundry-integration.md
  - `docs/troubleshooting/ai-troubleshooting.md`: แก้ไขเส้นทาง ai-model-deployment.md และ production-ai-practices.md
  - `docs/getting-started/first-project.md`: แทนที่ cicd-integration.md ที่ไม่มีอยู่จริงด้วย deployment-guide.md
  - `examples/retail-scenario.md`: แก้ไขเส้นทางไปยัง FAQ และคู่มือแก้ไขปัญหา
  - `examples/container-app/microservices/README.md`: แก้ไขเส้นทางไปยังหน้าแรกของหลักสูตรและคู่มือการปรับใช้
  - `resources/faq.md` และ `resources/glossary.md`: อัปเดตการอ้างอิงบท AI
  - `course-outline.md`: แก้ไขการอ้างอิงคู่มือผู้สอนและแล็บเวิร์กช็อป AI

- **📅 แบนเนอร์สถานะเวิร์กช็อป**: เปลี่ยนสถานะจาก “อยู่ระหว่างการก่อสร้าง” เป็นเวิร์กช็อปที่เปิดใช้งานแล้ว พร้อมวันที่กุมภาพันธ์ 2026

- **🔗 การนำทางเวิร์กช็อป**: แก้ไขลิงก์นำทางที่เสียใน README.md ของเวิร์กช็อป ซึ่งชี้ไปยังโฟลเดอร์ lab-1-azd-basics ที่ไม่มีอยู่จริง

#### เปลี่ยนแปลงแล้ว
- **การนำเสนอเวิร์กช็อป**: นำคำเตือน “อยู่ระหว่างการก่อสร้าง” ออก ตอนนี้เวิร์กช็อปเสร็จสมบูรณ์และพร้อมใช้งานแล้ว
- **ความสอดคล้องของการนำทาง**: ตรวจสอบให้แน่ใจว่าทุกโมดูลของเวิร์กช็อปมีการนำทางระหว่างโมดูลอย่างเหมาะสม
- **การอ้างอิงเส้นทางการเรียนรู้**: อัปเดตการอ้างอิงข้ามบทให้ใช้เส้นทาง microsoft-foundry ที่ถูกต้อง

#### ตรวจสอบยืนยันแล้ว
- ✅ ไฟล์ Markdown ภาษาอังกฤษทั้งหมดมีลิงก์ภายในที่ถูกต้อง
- ✅ โมดูลเวิร์กช็อป 0-7 เสร็จสมบูรณ์และมีวัตถุประสงค์การเรียนรู้
- ✅ การนำทางระหว่างบทและโมดูลทำงานได้ถูกต้อง
- ✅ เนื้อหาเหมาะสำหรับนักพัฒนา AI ที่ใช้ Microsoft AZD
- ✅ คงภาษาและโครงสร้างที่เหมาะสำหรับผู้เริ่มต้นไว้ตลอดทั้งเอกสาร
- ✅ CONTRIBUTING.md ให้คำแนะนำที่ชัดเจนสำหรับผู้ร่วมพัฒนาจากชุมชน

#### การดำเนินงานทางเทคนิค
- **การตรวจสอบลิงก์**: สคริปต์ PowerShell อัตโนมัติตรวจสอบลิงก์ภายในไฟล์ .md ทั้งหมดแล้ว
- **การตรวจสอบเนื้อหา**: ตรวจทานความสมบูรณ์ของเวิร์กช็อปและความเหมาะสมสำหรับผู้เริ่มต้นด้วยตนเอง
- **ระบบนำทาง**: นำรูปแบบการนำทางของบทและโมดูลที่สอดคล้องกันมาใช้

#### หมายเหตุ
- **ขอบเขต**: การเปลี่ยนแปลงมีผลกับเอกสารภาษาอังกฤษเท่านั้น
- **คำแปล**: ไม่มีการอัปเดตโฟลเดอร์คำแปลในเวอร์ชันนี้ (การแปลอัตโนมัติจะซิงค์ในภายหลัง)
- **ระยะเวลาของเวิร์กช็อป**: เวิร์กช็อปฉบับสมบูรณ์นี้มอบการเรียนรู้ภาคปฏิบัติ 3-4 ชั่วโมง

---

### [v3.8.0] - 2025-11-19

#### เอกสารขั้นสูง: การตรวจติดตาม ความปลอดภัย และรูปแบบหลายเอเจนต์
**เวอร์ชันนี้เพิ่มบทเรียนระดับ A ที่ครอบคลุมเกี่ยวกับการผสานรวม Application Insights รูปแบบการรับรองความถูกต้อง และการประสานงานหลายเอเจนต์สำหรับการปรับใช้จริง.**

#### เพิ่มแล้ว
- **📊 บทเรียนการผสานรวม Application Insights**: ใน `docs/pre-deployment/application-insights.md`:
  - การปรับใช้ที่เน้น AZD พร้อมการจัดเตรียมทรัพยากรอัตโนมัติ
  - เทมเพลต Bicep ที่ครบถ้วนสำหรับ Application Insights + Log Analytics
  - แอปพลิเคชัน Python ที่ใช้งานได้จริงพร้อมเทเลเมทรีแบบกำหนดเอง (มากกว่า 1,200 บรรทัด)
  - AI/รูปแบบการตรวจติดตาม LLM (โทเค็น Microsoft Foundry Models/การติดตามค่าใช้จ่าย)
  - ไดอะแกรม Mermaid 6 รายการ (สถาปัตยกรรม การติดตามแบบกระจาย และโฟลว์เทเลเมทรี)
  - แบบฝึกหัดภาคปฏิบัติ 3 รายการ (การแจ้งเตือน แดชบอร์ด และการตรวจติดตาม AI)
  - ตัวอย่างคิวรี Kusto และกลยุทธ์การปรับค่าใช้จ่ายให้เหมาะสม
  - การสตรีมเมตริกแบบสดและการดีบักแบบเรียลไทม์
  - ใช้เวลาเรียน 40-50 นาที พร้อมรูปแบบที่พร้อมใช้งานจริง

- **🔐 บทเรียนรูปแบบการรับรองความถูกต้องและความปลอดภัย**: ใน `docs/getting-started/authsecurity.md`:
  - รูปแบบการรับรองความถูกต้อง 3 รูปแบบ (สตริงการเชื่อมต่อ, Key Vault, managed identity)
  - เทมเพลตโครงสร้างพื้นฐาน Bicep ที่ครบถ้วนสำหรับการปรับใช้อย่างปลอดภัย
  - โค้ดแอปพลิเคชัน Node.js ที่ผสานรวมกับ Azure SDK
  - แบบฝึกหัดครบถ้วน 3 รายการ (เปิดใช้ managed identity, user-assigned identity และการหมุนเวียน Key Vault)
  - แนวทางปฏิบัติที่ดีที่สุดด้านความปลอดภัยและการกำหนดค่า RBAC
  - คู่มือแก้ไขปัญหาและการวิเคราะห์ค่าใช้จ่าย
  - รูปแบบการรับรองความถูกต้องแบบไม่ใช้รหัสผ่านที่พร้อมใช้งานจริง

- **🤖 บทเรียนรูปแบบการประสานงานหลายเอเจนต์**: ใน `docs/pre-deployment/coordination-patterns.md`:
  - รูปแบบการประสานงาน 5 รูปแบบ (ตามลำดับ, แบบขนาน, แบบลำดับชั้น, ขับเคลื่อนด้วยเหตุการณ์ และฉันทามติ)
  - การติดตั้งใช้งานบริการตัวประสานงานที่ครบถ้วน (Python/Flask, มากกว่า 1,500 บรรทัด)
  - การติดตั้งใช้งานเอเจนต์เฉพาะทาง 3 รายการ (นักวิจัย, ผู้เขียน, บรรณาธิการ)
  - การผสานรวม Service Bus สำหรับการจัดคิวข้อความ
  - การจัดการสถานะด้วย Cosmos DB สำหรับระบบแบบกระจาย
  - ไดอะแกรม Mermaid 6 รายการแสดงการโต้ตอบระหว่างเอเจนต์
  - แบบฝึกหัดขั้นสูง 3 รายการ (การจัดการหมดเวลา, ตรรกะการลองใหม่, circuit breaker)
  - รายละเอียดค่าใช้จ่าย ($240-565/เดือน) พร้อมกลยุทธ์การปรับให้เหมาะสม
  - การผสานรวม Application Insights เพื่อการตรวจติดตาม

#### ปรับปรุงเพิ่มเติม
- **บทก่อนการปรับใช้**: เพิ่มรูปแบบการตรวจติดตามและการประสานงานอย่างครอบคลุมแล้ว
- **บทเริ่มต้นใช้งาน**: ปรับปรุงด้วยรูปแบบการรับรองความถูกต้องระดับมืออาชีพ
- **ความพร้อมใช้งานจริง**: ครอบคลุมครบถ้วนตั้งแต่ความปลอดภัยไปจนถึงการสังเกตการณ์ระบบ
- **เค้าโครงหลักสูตร**: อัปเดตให้อ้างอิงบทเรียนใหม่ในบทที่ 3 และ 6

#### เปลี่ยนแปลงแล้ว
- **ลำดับการเรียนรู้**: ผสานการรักษาความปลอดภัยและการตรวจติดตามตลอดทั้งหลักสูตรได้ดียิ่งขึ้น
- **คุณภาพเอกสาร**: รักษามาตรฐานระดับ A ที่สม่ำเสมอ (95-97%) ในบทเรียนใหม่
- **รูปแบบสำหรับระบบใช้งานจริง**: ครอบคลุมครบวงจรตั้งแต่ต้นจนจบสำหรับการปรับใช้ระดับองค์กร

#### ปรับปรุงแล้ว
- **ประสบการณ์นักพัฒนา**: เส้นทางที่ชัดเจนตั้งแต่การพัฒนาไปจนถึงการตรวจติดตามระบบใช้งานจริง
- **มาตรฐานความปลอดภัย**: รูปแบบระดับมืออาชีพสำหรับการจัดการการรับรองความถูกต้องและข้อมูลลับ
- **การสังเกตการณ์ระบบ**: การผสานรวม Application Insights กับ AZD อย่างครบถ้วน
- **เวิร์กโหลด AI**: การตรวจติดตามเฉพาะทางสำหรับ Microsoft Foundry Models และระบบหลายเอเจนต์

#### ตรวจสอบยืนยันแล้ว
- ✅ บทเรียนทั้งหมดมีโค้ดที่ใช้งานได้จริงครบถ้วน (ไม่ใช่เพียงตัวอย่างโค้ดบางส่วน)
- ✅ ไดอะแกรม Mermaid เพื่อช่วยให้เรียนรู้ผ่านภาพ (รวมทั้งหมด 19 รายการใน 3 บทเรียน)
- ✅ แบบฝึกหัดภาคปฏิบัติพร้อมขั้นตอนตรวจสอบยืนยัน (รวมทั้งหมด 9 รายการ)
- ✅ เทมเพลต Bicep ที่พร้อมใช้งานจริงและปรับใช้ได้ผ่าน `azd up`
- ✅ การวิเคราะห์ค่าใช้จ่ายและกลยุทธ์การปรับให้เหมาะสม
- ✅ คู่มือแก้ไขปัญหาและแนวทางปฏิบัติที่ดีที่สุด
- ✅ จุดตรวจสอบความรู้พร้อมคำสั่งตรวจสอบยืนยัน

#### ผลการประเมินเอกสาร
- **docs/pre-deployment/application-insights.md**: - คู่มือการตรวจติดตามที่ครอบคลุม
- **docs/getting-started/authsecurity.md**: - รูปแบบความปลอดภัยระดับมืออาชีพ
- **docs/pre-deployment/coordination-patterns.md**: - สถาปัตยกรรมหลายเอเจนต์ขั้นสูง
- **เนื้อหาใหม่โดยรวม**: - มาตรฐานคุณภาพสูงอย่างสม่ำเสมอ

#### การติดตั้งใช้งานทางเทคนิค
- **Application Insights**: Log Analytics + telemetry แบบกำหนดเอง + การติดตามแบบกระจาย
- **การตรวจสอบสิทธิ์**: รูปแบบ Managed Identity + Key Vault + RBAC
- **หลายเอเจนต์**: Service Bus + Cosmos DB + Container Apps + การประสานงาน
- **การตรวจสอบและติดตาม**: เมตริกแบบเรียลไทม์ + คิวรี Kusto + การแจ้งเตือน + แดชบอร์ด
- **การจัดการต้นทุน**: กลยุทธ์การสุ่มตัวอย่าง นโยบายการเก็บรักษา และการควบคุมงบประมาณ

### [v3.7.0] - 2025-11-19

#### การปรับปรุงคุณภาพเอกสารและตัวอย่างโมเดล Microsoft Foundry ใหม่
**เวอร์ชันนี้ปรับปรุงคุณภาพเอกสารทั่วทั้งที่เก็บข้อมูล และเพิ่มตัวอย่างการติดตั้งใช้งาน Microsoft Foundry Models แบบครบถ้วน พร้อมอินเทอร์เฟซแชต gpt-4.1.**

#### เพิ่ม
- **🤖 ตัวอย่างแชต Microsoft Foundry Models**: การติดตั้งใช้งาน gpt-4.1 แบบครบถ้วน พร้อมการทำงานจริงใน `examples/azure-openai-chat/`:
  - โครงสร้างพื้นฐาน Microsoft Foundry Models แบบครบถ้วน (การติดตั้งใช้งานโมเดล gpt-4.1)
  - อินเทอร์เฟซแชตบรรทัดคำสั่ง Python พร้อมประวัติการสนทนา
  - การผสานรวม Key Vault เพื่อจัดเก็บคีย์ API อย่างปลอดภัย
  - การติดตามการใช้โทเค็นและการประมาณต้นทุน
  - การจำกัดอัตราการเรียกใช้และการจัดการข้อผิดพลาด
  - README ที่ครอบคลุม พร้อมคู่มือการติดตั้งใช้งาน 35-45 นาที
  - ไฟล์พร้อมใช้งานจริง 11 ไฟล์ (เทมเพลต Bicep แอป Python และการกำหนดค่า)
- **📚 แบบฝึกหัดในเอกสาร**: เพิ่มแบบฝึกหัดลงมือทำในคู่มือการกำหนดค่า:
  - แบบฝึกหัดที่ 1: การกำหนดค่าสำหรับหลายสภาพแวดล้อม (15 นาที)
  - แบบฝึกหัดที่ 2: ฝึกจัดการข้อมูลลับ (10 นาที)
  - เกณฑ์ความสำเร็จและขั้นตอนการตรวจสอบที่ชัดเจน
- **✅ การตรวจสอบการติดตั้งใช้งาน**: เพิ่มส่วนการตรวจสอบลงในคู่มือการติดตั้งใช้งาน:
  - ขั้นตอนการตรวจสอบสถานะการทำงาน
  - รายการตรวจสอบเกณฑ์ความสำเร็จ
  - ผลลัพธ์ที่คาดหวังสำหรับคำสั่งติดตั้งใช้งานทั้งหมด
  - ข้อมูลอ้างอิงฉบับย่อสำหรับการแก้ไขปัญหา

#### ปรับปรุง
- **ตัวอย่าง/README.md**: ปรับปรุงให้มีคุณภาพระดับ A (93%):
  - เพิ่ม azure-openai-chat ในทุกส่วนที่เกี่ยวข้อง
  - ปรับจำนวนตัวอย่างในเครื่องจาก 3 เป็น 4
  - เพิ่มลงในตารางตัวอย่างแอปพลิเคชัน AI
  - ผสานรวมไว้ในเริ่มต้นใช้งานด่วนสำหรับผู้ใช้ระดับกลาง
  - เพิ่มลงในส่วนเทมเพลต Microsoft Foundry
  - ปรับปรุงเมทริกซ์เปรียบเทียบและส่วนการค้นหาเทคโนโลยี
- **คุณภาพเอกสาร**: ปรับปรุงจาก B+ (87%) → A- (92%) ทั่วทั้งโฟลเดอร์ docs:
  - เพิ่มผลลัพธ์ที่คาดหวังให้กับตัวอย่างคำสั่งสำคัญ
  - เพิ่มขั้นตอนตรวจสอบการเปลี่ยนแปลงการกำหนดค่า
  - ยกระดับการเรียนรู้แบบลงมือทำด้วยแบบฝึกหัดเชิงปฏิบัติ

#### เปลี่ยนแปลง
- **ลำดับการเรียนรู้**: ผสานตัวอย่าง AI สำหรับผู้เรียนระดับกลางได้ดียิ่งขึ้น
- **โครงสร้างเอกสาร**: แบบฝึกหัดที่นำไปปฏิบัติได้มากขึ้น พร้อมผลลัพธ์ที่ชัดเจน
- **กระบวนการตรวจสอบ**: เพิ่มเกณฑ์ความสำเร็จที่ชัดเจนในเวิร์กโฟลว์สำคัญ

#### ปรับปรุง
- **ประสบการณ์นักพัฒนา**: การติดตั้งใช้งาน Microsoft Foundry Models ใช้เวลา 35-45 นาที (เทียบกับ 60-90 นาทีสำหรับทางเลือกที่ซับซ้อน)
- **ความโปร่งใสด้านต้นทุน**: ประมาณการต้นทุนที่ชัดเจน ($50-200/เดือน) สำหรับตัวอย่าง Microsoft Foundry Models
- **เส้นทางการเรียนรู้**: นักพัฒนา AI มีจุดเริ่มต้นที่ชัดเจนด้วย azure-openai-chat
- **มาตรฐานเอกสาร**: ผลลัพธ์ที่คาดหวังและขั้นตอนการตรวจสอบที่สอดคล้องกัน

#### ตรวจสอบความถูกต้องแล้ว
- ✅ ตัวอย่าง Microsoft Foundry Models ทำงานได้ครบถ้วนด้วย `azd up`
- ✅ ไฟล์ติดตั้งใช้งานทั้ง 11 ไฟล์มีไวยากรณ์ถูกต้อง
- ✅ คำแนะนำใน README สอดคล้องกับประสบการณ์การติดตั้งใช้งานจริง
- ✅ อัปเดตลิงก์เอกสารในตำแหน่งต่าง ๆ มากกว่า 8 แห่ง
- ✅ ดัชนีตัวอย่างแสดงตัวอย่างในเครื่องทั้ง 4 รายการได้อย่างถูกต้อง
- ✅ ไม่มีลิงก์ภายนอกซ้ำในตาราง
- ✅ การอ้างอิงการนำทางทั้งหมดถูกต้อง

#### การติดตั้งใช้งานทางเทคนิค
- **สถาปัตยกรรม Microsoft Foundry Models**: รูปแบบ gpt-4.1 + Key Vault + Container Apps
- **ความปลอดภัย**: พร้อมใช้งานกับ Managed Identity และเก็บข้อมูลลับไว้ใน Key Vault
- **การตรวจสอบและติดตาม**: การผสานรวม Application Insights
- **การจัดการต้นทุน**: การติดตามโทเค็นและการเพิ่มประสิทธิภาพการใช้งาน
- **การติดตั้งใช้งาน**: คำสั่งเดียว `azd up` สำหรับการตั้งค่าที่สมบูรณ์

### [v3.6.0] - 2025-11-19

#### การอัปเดตครั้งใหญ่: ตัวอย่างการติดตั้งใช้งาน Container App
**เวอร์ชันนี้เพิ่มตัวอย่างการติดตั้งใช้งานแอปคอนเทนเนอร์ที่ครอบคลุมและพร้อมใช้งานจริง โดยใช้ Azure Developer CLI (AZD)พร้อมเอกสารฉบับสมบูรณ์และการผสานรวมเข้ากับเส้นทางการเรียนรู้.**

#### เพิ่ม
- **🚀 ตัวอย่าง Container App**: ตัวอย่างใหม่ในเครื่องใน `examples/container-app/`:
  - [คู่มือหลัก](examples/container-app/README.md): ภาพรวมฉบับสมบูรณ์ของการติดตั้งใช้งานแบบคอนเทนเนอร์ การเริ่มต้นอย่างรวดเร็ว การใช้งานจริง และรูปแบบขั้นสูง
  - [Flask API อย่างง่าย](../../examples/container-app/simple-flask-api): REST API ที่เหมาะสำหรับผู้เริ่มต้น พร้อมการปรับขนาดเป็นศูนย์ การตรวจสอบสถานะ การตรวจสอบติดตาม และการแก้ไขปัญหา
  - [สถาปัตยกรรมไมโครเซอร์วิส](../../examples/container-app/microservices): การติดตั้งใช้งานหลายบริการที่พร้อมใช้งานจริง (API Gateway, Product, Order, User, Notification), การส่งข้อความแบบอะซิงโครนัส Service Bus, Cosmos DB, Azure SQL, การติดตามแบบกระจาย และ blue-green/การติดตั้งใช้งานแบบ canary
- **แนวทางปฏิบัติที่ดีที่สุด**: ความปลอดภัย การตรวจสอบติดตาม การเพิ่มประสิทธิภาพต้นทุน และ CI/คำแนะนำ CD สำหรับเวิร์กโหลดแบบคอนเทนเนอร์
- **ตัวอย่างโค้ด**: ครบถ้วน `azure.yaml`, เทมเพลต Bicep และการติดตั้งใช้งานบริการหลายภาษา (Python, Node.js, C#, Go)
- **การทดสอบและการแก้ไขปัญหา**: สถานการณ์ทดสอบตั้งแต่ต้นจนจบ คำสั่งตรวจสอบติดตาม และคำแนะนำการแก้ไขปัญหา

#### เปลี่ยนแปลง
- **README.md**: ปรับปรุงให้แสดงและเชื่อมโยงไปยังตัวอย่าง Container App ใหม่ในหัวข้อ "ตัวอย่างในเครื่อง - แอปคอนเทนเนอร์"
- **ตัวอย่าง/README.md**: ปรับปรุงให้เน้นตัวอย่าง Container App เพิ่มรายการในเมทริกซ์เปรียบเทียบ และอัปเดตเทคโนโลยี/การอ้างอิงสถาปัตยกรรม
- **โครงร่างหลักสูตรและคู่มือการศึกษา**: ปรับปรุงให้อ้างอิงตัวอย่าง Container App ใหม่และรูปแบบการติดตั้งใช้งานในบทที่เกี่ยวข้อง

#### ตรวจสอบความถูกต้องแล้ว
- ✅ ตัวอย่างใหม่ทั้งหมดสามารถติดตั้งใช้งานด้วย `azd up` และเป็นไปตามแนวทางปฏิบัติที่ดีที่สุด
- ✅ อัปเดตลิงก์อ้างอิงข้ามเอกสารและการนำทางแล้ว
- ✅ ตัวอย่างครอบคลุมสถานการณ์ตั้งแต่ระดับเริ่มต้นจนถึงขั้นสูง รวมถึงไมโครเซอร์วิสสำหรับใช้งานจริง

#### หมายเหตุ
- **ขอบเขต**: เฉพาะเอกสารและตัวอย่างภาษาอังกฤษ
- **ขั้นตอนถัดไป**: ขยายเพิ่มเติมด้วยรูปแบบคอนเทนเนอร์ขั้นสูงและ CI/การทำงานอัตโนมัติ CD ในรุ่นถัดไป

### [v3.5.0] - 2025-11-19

#### การเปลี่ยนชื่อผลิตภัณฑ์: Microsoft Foundry
**เวอร์ชันนี้ดำเนินการเปลี่ยนชื่อผลิตภัณฑ์จาก "Microsoft Foundry" เป็น "Microsoft Foundry" อย่างครอบคลุมทั่วทั้งเอกสารภาษาอังกฤษ เพื่อให้สอดคล้องกับการเปลี่ยนชื่ออย่างเป็นทางการของ Microsoft.**

#### เปลี่ยนแปลง
- **🔄 การอัปเดตชื่อผลิตภัณฑ์**: เปลี่ยนชื่อผลิตภัณฑ์จาก "Microsoft Foundry" เป็น "Microsoft Foundry" ทั่วทั้งเอกสาร
  - อัปเดตการอ้างอิงทั้งหมดในเอกสารภาษาอังกฤษภายในโฟลเดอร์ `docs/` โฟลเดอร์
  - เปลี่ยนชื่อโฟลเดอร์: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - เปลี่ยนชื่อไฟล์: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - อัปเดตการอ้างอิงเนื้อหาทั้งหมด 23 แห่งในไฟล์เอกสาร 7 ไฟล์

- **📁 การเปลี่ยนแปลงโครงสร้างโฟลเดอร์**:
  - `docs/ai-foundry/` เปลี่ยนชื่อเป็น `docs/microsoft-foundry/`
  - อัปเดตการอ้างอิงข้ามทั้งหมดให้สอดคล้องกับโครงสร้างโฟลเดอร์ใหม่
  - ตรวจสอบลิงก์นำทางในเอกสารทั้งหมดแล้ว

- **📄 การเปลี่ยนชื่อไฟล์**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - อัปเดตลิงก์ภายในทั้งหมดให้อ้างอิงชื่อไฟล์ใหม่

#### ไฟล์ที่อัปเดต
- **เอกสารประกอบบท** (7 ไฟล์):
  - `docs/microsoft-foundry/ai-model-deployment.md` - อัปเดตลิงก์นำทาง 3 รายการ
  - `docs/microsoft-foundry/ai-workshop-lab.md` - อัปเดตการอ้างอิงชื่อผลิตภัณฑ์ 4 รายการ
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - ใช้ Microsoft Foundry อยู่แล้ว (จากการอัปเดตก่อนหน้า)
  - `docs/microsoft-foundry/production-ai-practices.md` - อัปเดตการอ้างอิง 3 รายการ (ภาพรวม ความคิดเห็นจากชุมชน เอกสารประกอบ)
  - `docs/getting-started/azd-basics.md` - อัปเดตลิงก์อ้างอิงข้าม 4 รายการ
  - `docs/getting-started/first-project.md` - อัปเดตลิงก์นำทางบท 2 รายการ
  - `docs/getting-started/installation.md` - อัปเดตลิงก์ไปยังบทถัดไป 2 รายการ
  - `docs/troubleshooting/ai-troubleshooting.md` - อัปเดตการอ้างอิง 3 รายการ (การนำทาง ชุมชน Discord)
  - `docs/troubleshooting/common-issues.md` - อัปเดตลิงก์นำทาง 1 รายการ
  - `docs/troubleshooting/debugging.md` - อัปเดตลิงก์นำทาง 1 รายการ

- **ไฟล์โครงสร้างหลักสูตร** (2 ไฟล์):
  - `README.md` - อัปเดตการอ้างอิง 17 รายการ (ภาพรวมหลักสูตร ชื่อบท ส่วนเทมเพลต ข้อมูลเชิงลึกจากชุมชน)
  - `course-outline.md` - อัปเดตการอ้างอิง 14 รายการ (ภาพรวม วัตถุประสงค์การเรียนรู้ แหล่งข้อมูลประกอบบท)

#### ตรวจสอบความถูกต้องแล้ว
- ✅ ไม่เหลือการอ้างอิงพาธโฟลเดอร์ "ai-foundry" ในเอกสารภาษาอังกฤษ
- ✅ ไม่เหลือการอ้างอิงชื่อผลิตภัณฑ์ "Microsoft Foundry" ในเอกสารภาษาอังกฤษ
- ✅ ลิงก์นำทางทั้งหมดใช้งานได้กับโครงสร้างโฟลเดอร์ใหม่
- ✅ เปลี่ยนชื่อไฟล์และโฟลเดอร์เรียบร้อยแล้ว
- ✅ ตรวจสอบการอ้างอิงข้ามระหว่างบทแล้ว

#### หมายเหตุ
- **ขอบเขต**: การเปลี่ยนแปลงมีผลกับเอกสารภาษาอังกฤษใน `docs/` โฟลเดอร์เท่านั้น
- **คำแปล**: โฟลเดอร์คำแปล (`translations/`) ยังไม่ได้อัปเดตในเวอร์ชันนี้
- **เวิร์กช็อป**: สื่อประกอบเวิร์กช็อป (`workshop/`) ยังไม่ได้อัปเดตในเวอร์ชันนี้
- **ตัวอย่าง**: ไฟล์ตัวอย่างอาจยังอ้างอิงชื่อเดิม (ซึ่งจะดำเนินการแก้ไขในการอัปเดตครั้งถัดไป)
- **ลิงก์ภายนอก**: URL ภายนอกและการอ้างอิงที่เก็บ GitHub ยังคงเดิม

#### คู่มือการย้ายสำหรับผู้ร่วมพัฒนา
หากคุณมีสาขาในเครื่องหรือเอกสารที่อ้างอิงโครงสร้างเดิม:
1. อัปเดตการอ้างอิงโฟลเดอร์: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. อัปเดตการอ้างอิงไฟล์: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. แทนที่ชื่อผลิตภัณฑ์: "Microsoft Foundry" → "Microsoft Foundry"
4. ตรวจสอบว่าลิงก์เอกสารภายในทั้งหมดยังใช้งานได้

---

### [v3.4.0] - 2025-10-24

#### การปรับปรุงตัวอย่างโครงสร้างพื้นฐานและการตรวจสอบความถูกต้อง
**เวอร์ชันนี้เพิ่มการรองรับฟีเจอร์พรีวิวใหม่ของ Azure Developer CLI อย่างครอบคลุม และปรับปรุงประสบการณ์ผู้ใช้เวิร์กช็อป.**

#### เพิ่ม
- **🧪 เอกสารประกอบฟีเจอร์ azd provision --preview**: ครอบคลุมความสามารถพรีวิวโครงสร้างพื้นฐานใหม่อย่างละเอียด
  - ข้อมูลอ้างอิงคำสั่งและตัวอย่างการใช้งานในชีตสรุป
  - การผสานรวมอย่างละเอียดในคู่มือการจัดเตรียม พร้อมกรณีการใช้งานและประโยชน์
  - ผสานการตรวจสอบก่อนเริ่มใช้งาน เพื่อให้ตรวจสอบการติดตั้งใช้งานได้อย่างปลอดภัยยิ่งขึ้น
  - อัปเดตคู่มือเริ่มต้นใช้งานด้วยแนวทางการติดตั้งใช้งานที่ให้ความสำคัญกับความปลอดภัย
- **🚧 แบนเนอร์แสดงสถานะเวิร์กช็อป**: แบนเนอร์ HTML แบบมืออาชีพที่แสดงสถานะการพัฒนาเวิร์กช็อป
  - ดีไซน์ไล่เฉดสีพร้อมสัญลักษณ์การก่อสร้าง เพื่อสื่อสารกับผู้ใช้อย่างชัดเจน
  - เวลาที่อัปเดตล่าสุดเพื่อความโปร่งใส
  - ดีไซน์ที่รองรับอุปกรณ์เคลื่อนที่ทุกประเภท

#### ปรับปรุง
- **ความปลอดภัยของโครงสร้างพื้นฐาน**: ผสานฟังก์ชันพรีวิวไว้ทั่วทั้งเอกสารการติดตั้งใช้งาน
- **การตรวจสอบก่อนติดตั้งใช้งาน**: ขณะนี้สคริปต์อัตโนมัติมีการทดสอบพรีวิวโครงสร้างพื้นฐาน
- **เวิร์กโฟลว์นักพัฒนา**: อัปเดตลำดับคำสั่งให้ใช้พรีวิวเป็นแนวทางปฏิบัติที่ดีที่สุด
- **ประสบการณ์เวิร์กช็อป**: กำหนดความคาดหวังเกี่ยวกับสถานะการพัฒนาเนื้อหาให้ผู้ใช้ทราบอย่างชัดเจน

#### เปลี่ยนแปลง
- **แนวทางปฏิบัติที่ดีที่สุดในการติดตั้งใช้งาน**: แนะนำเวิร์กโฟลว์แบบพรีวิวก่อนเป็นแนวทางที่ควรใช้
- **ลำดับการนำเสนอเอกสาร**: ย้ายการตรวจสอบโครงสร้างพื้นฐานมาไว้ช่วงต้นของกระบวนการเรียนรู้
- **การนำเสนอเวิร์กช็อป**: สื่อสารสถานะอย่างมืออาชีพ พร้อมกำหนดเวลาการพัฒนาที่ชัดเจน

#### ปรับปรุง
- **แนวทางที่ให้ความสำคัญกับความปลอดภัยเป็นอันดับแรก**: ขณะนี้สามารถตรวจสอบการเปลี่ยนแปลงโครงสร้างพื้นฐานก่อนติดตั้งใช้งานได้
- **การทำงานร่วมกันเป็นทีม**: สามารถแชร์ผลลัพธ์พรีวิวเพื่อให้ตรวจสอบและอนุมัติได้
- **การตระหนักถึงต้นทุน**: เข้าใจต้นทุนทรัพยากรได้ดียิ่งขึ้นก่อนจัดเตรียมทรัพยากร
- **การลดความเสี่ยง**: ลดความล้มเหลวในการติดตั้งใช้งานด้วยการตรวจสอบล่วงหน้า

#### การติดตั้งใช้งานทางเทคนิค
- **การผสานรวมหลายเอกสาร**: มีเอกสารประกอบฟีเจอร์พรีวิวในไฟล์สำคัญ 4 ไฟล์
- **รูปแบบคำสั่ง**: ไวยากรณ์และตัวอย่างสอดคล้องกันทั่วทั้งเอกสาร
- **การผสานแนวทางปฏิบัติที่ดีที่สุด**: รวมพรีวิวไว้ในเวิร์กโฟลว์และสคริปต์การตรวจสอบ
- **ตัวบ่งชี้ด้วยภาพ**: ทำเครื่องหมายฟีเจอร์ใหม่ให้เห็นชัดเจนเพื่อให้ค้นพบได้ง่าย

#### โครงสร้างพื้นฐานเวิร์กช็อป
- **การสื่อสารสถานะ**: แบนเนอร์ HTML แบบมืออาชีพพร้อมสไตล์ไล่เฉดสี
- **ประสบการณ์ผู้ใช้**: สถานะการพัฒนาที่ชัดเจนช่วยป้องกันความสับสน
- **การนำเสนออย่างมืออาชีพ**: รักษาความน่าเชื่อถือของที่เก็บข้อมูล พร้อมแจ้งความคาดหวังอย่างชัดเจน
- **ความโปร่งใสด้านกำหนดเวลา**: ระบุเวลาที่อัปเดตล่าสุดในเดือนตุลาคม 2025 เพื่อความรับผิดชอบ

### [v3.3.0] - 2025-09-24

#### สื่อเวิร์กช็อปที่ปรับปรุงและประสบการณ์การเรียนรู้แบบโต้ตอบ
**เวอร์ชันนี้เพิ่มสื่อเวิร์กช็อปอย่างครอบคลุม พร้อมคู่มือโต้ตอบผ่านเบราว์เซอร์และเส้นทางการเรียนรู้ที่มีโครงสร้าง.**

#### เพิ่ม
- **🎥 คู่มือเวิร์กช็อปแบบโต้ตอบ**: ประสบการณ์เวิร์กช็อปผ่านเบราว์เซอร์ พร้อมความสามารถพรีวิว MkDocs
- **📝 คำแนะนำเวิร์กช็อปที่มีโครงสร้าง**: เส้นทางการเรียนรู้แบบมีคำแนะนำ 7 ขั้นตอน ตั้งแต่การค้นหาไปจนถึงการปรับแต่ง
  - 0-แนะนำ: ภาพรวมเวิร์กช็อปและการตั้งค่า
  - 1-เลือก-AI-Template: การค้นหาและเลือกเทมเพลต
  - 2-ตรวจสอบ-AI-Template: ขั้นตอนการติดตั้งใช้งานและการตรวจสอบความถูกต้อง
  - 3-แยกส่วน-AI-Template: ทำความเข้าใจสถาปัตยกรรมเทมเพลต
  - 4-กำหนดค่า-AI-Template: การกำหนดค่าและการปรับแต่ง
  - 5-ปรับแต่ง-AI-Template: การแก้ไขขั้นสูงและการปรับปรุงซ้ำ
  - 6-รื้อถอนโครงสร้างพื้นฐาน: การล้างข้อมูลและการจัดการทรัพยากร
  - 7-สรุป: สรุปเนื้อหาและขั้นตอนถัดไป
- **🛠️ เครื่องมือสำหรับเวิร์กช็อป**: การกำหนดค่า MkDocs พร้อมธีม Material เพื่อยกระดับประสบการณ์การเรียนรู้
- **🎯 เส้นทางการเรียนรู้แบบลงมือปฏิบัติ**: วิธีการ 3 ขั้นตอน (การค้นหา → การติดตั้งใช้งาน → การปรับแต่ง)
- **📱 การผสานรวม GitHub Codespaces**: ตั้งค่าสภาพแวดล้อมการพัฒนาได้อย่างราบรื่น

#### ปรับปรุง
- **ห้องปฏิบัติการเวิร์กช็อป AI**: ขยายเป็นประสบการณ์การเรียนรู้แบบมีโครงสร้างที่ครอบคลุม 2-3 ชั่วโมง
- **เอกสารเวิร์กช็อป**: การนำเสนออย่างมืออาชีพ พร้อมการนำทางและสื่อภาพประกอบ
- **ลำดับการเรียนรู้**: คำแนะนำทีละขั้นตอนที่ชัดเจน ตั้งแต่การเลือกเทมเพลตไปจนถึงการติดตั้งใช้งานจริง
- **ประสบการณ์นักพัฒนา**: ผสานรวมเครื่องมือเพื่อให้เวิร์กโฟลว์การพัฒนามีประสิทธิภาพยิ่งขึ้น

#### ปรับปรุง
- **การเข้าถึง**: อินเทอร์เฟซบนเบราว์เซอร์ พร้อมการค้นหา ฟังก์ชันคัดลอก และการสลับธีม
- **การเรียนรู้ด้วยตนเอง**: โครงสร้างเวิร์กช็อปที่ยืดหยุ่น รองรับความเร็วในการเรียนรู้ที่แตกต่างกัน
- **การประยุกต์ใช้จริง**: สถานการณ์การติดตั้งใช้งานเทมเพลต AI ในโลกจริง
- **การผสานรวมชุมชน**: ผสานรวม Discord เพื่อรองรับและส่งเสริมความร่วมมือในเวิร์กช็อป

#### ฟีเจอร์เวิร์กช็อป
- **การค้นหาในตัว**: ค้นหาคีย์เวิร์ดและบทเรียนได้อย่างรวดเร็ว
- **คัดลอกบล็อกโค้ด**: คัดลอกตัวอย่างโค้ดทั้งหมดได้เมื่อวางเมาส์เหนือ
- **สลับธีม**: มืด/รองรับโหมดสว่างตามความต้องการที่แตกต่างกัน
- **สื่อภาพประกอบ**: ภาพหน้าจอและแผนภาพเพื่อช่วยให้เข้าใจได้ดียิ่งขึ้น
- **การผสานรวมความช่วยเหลือ**: เข้าถึง Discord ได้โดยตรงเพื่อรับการสนับสนุนจากชุมชน

### [v3.2.0] - 2025-09-17

#### ปรับโครงสร้างการนำทางครั้งใหญ่และเพิ่มระบบการเรียนรู้ตามบท
**เวอร์ชันนี้นำเสนอโครงสร้างการเรียนรู้ตามบทอย่างครอบคลุม พร้อมปรับปรุงการนำทางทั่วทั้ง repository.**

#### เพิ่ม
- **📚 ระบบการเรียนรู้ตามบท**: ปรับโครงสร้างหลักสูตรทั้งหมดเป็น 8 บทเรียนที่เรียงลำดับการเรียนรู้
  - บทที่ 1: พื้นฐานและเริ่มต้นอย่างรวดเร็ว (⭐ - 30-45 นาที)
  - บทที่ 2: การพัฒนาโดยให้ AI เป็นหลัก (⭐⭐ - 1-2 ชั่วโมง)
  - บทที่ 3: การกำหนดค่าและการรับรองความถูกต้อง (⭐⭐ - 45-60 นาที)
  - บทที่ 4: โครงสร้างพื้นฐานเป็นโค้ดและการปรับใช้ (⭐⭐⭐ - 1-1.5 ชั่วโมง)
  - บทที่ 5: โซลูชัน AI แบบหลายเอเจนต์ (⭐⭐⭐⭐ - 2-3 ชั่วโมง)
  - บทที่ 6: การตรวจสอบและวางแผนก่อนปรับใช้ (⭐⭐ - 1 ชั่วโมง)
  - บทที่ 7: การแก้ไขปัญหาและดีบัก (⭐⭐ - 1-1.5 ชั่วโมง)
  - บทที่ 8: รูปแบบการใช้งานจริงและระดับองค์กร (⭐⭐⭐⭐ - 2-3 ชั่วโมง)
- **📚 ระบบการนำทางที่ครอบคลุม**: ส่วนหัวและส่วนท้ายสำหรับการนำทางที่สอดคล้องกันในเอกสารทั้งหมด
- **🎯 การติดตามความคืบหน้า**: รายการตรวจสอบการเรียนจบหลักสูตรและระบบตรวจสอบการเรียนรู้
- **🗺แนวทางเส้นทางการเรียนรู้**: จุดเริ่มต้นที่ชัดเจนสำหรับระดับประสบการณ์และเป้าหมายที่แตกต่างกัน
- **🔗 การนำทางด้วยการอ้างอิงข้าม**: ลิงก์ไปยังบทที่เกี่ยวข้องและบทเรียนพื้นฐานอย่างชัดเจน

#### ปรับปรุง
- **โครงสร้าง README**: ปรับให้เป็นแพลตฟอร์มการเรียนรู้ที่มีโครงสร้างและจัดตามบท
- **การนำทางในเอกสาร**: ทุกหน้ามีบริบทของบทและแนวทางความคืบหน้า
- **การจัดระเบียบเทมเพลต**: จัดตัวอย่างและเทมเพลตให้สอดคล้องกับบทเรียนที่เหมาะสม
- **การผสานรวมแหล่งข้อมูล**: เชื่อมโยงเอกสารสรุป คำถามที่พบบ่อย และคู่มือการเรียนกับบทที่เกี่ยวข้อง
- **การผสานรวมเวิร์กช็อป**: จัดแล็บภาคปฏิบัติให้สอดคล้องกับวัตถุประสงค์การเรียนรู้ของหลายบท

#### เปลี่ยนแปลง
- **ลำดับการเรียนรู้**: เปลี่ยนจากเอกสารแบบเรียงลำดับเป็นการเรียนรู้ตามบทที่ยืดหยุ่น
- **ตำแหน่งของเนื้อหาการกำหนดค่า**: ย้ายคู่มือการกำหนดค่าไปไว้บทที่ 3 เพื่อให้ลำดับการเรียนรู้ดีขึ้น
- **การผสานรวมเนื้อหา AI**: ผสานเนื้อหาเฉพาะด้าน AI เข้ากับเส้นทางการเรียนรู้ได้ดียิ่งขึ้น
- **เนื้อหาสำหรับใช้งานจริง**: รวบรวมรูปแบบขั้นสูงไว้ในบทที่ 8 สำหรับผู้เรียนระดับองค์กร

#### ปรับปรุง
- **ประสบการณ์ผู้ใช้**: เส้นทางนำทางที่ชัดเจนและตัวบ่งชี้ความคืบหน้าของบท
- **การช่วยการเข้าถึง**: รูปแบบการนำทางที่สอดคล้องกันเพื่อให้เรียกดูหลักสูตรได้ง่ายขึ้น
- **การนำเสนออย่างมืออาชีพ**: โครงสร้างหลักสูตรรูปแบบมหาวิทยาลัย เหมาะสำหรับการฝึกอบรมทางวิชาการและองค์กร
- **ประสิทธิภาพการเรียนรู้**: ลดเวลาในการค้นหาเนื้อหาที่เกี่ยวข้องด้วยการจัดระเบียบที่ดีขึ้น

#### การนำไปใช้ทางเทคนิค
- **ส่วนหัวการนำทาง**: กำหนดมาตรฐานการนำทางตามบทในไฟล์เอกสารกว่า 40 ไฟล์
- **การนำทางส่วนท้าย**: แนวทางความคืบหน้าและตัวบ่งชี้การเรียนจบบทที่สอดคล้องกัน
- **การเชื่อมโยงข้าม**: ระบบลิงก์ภายในที่ครอบคลุม เชื่อมโยงแนวคิดที่เกี่ยวข้องเข้าด้วยกัน
- **การจับคู่บท**: เชื่อมโยงเทมเพลตและตัวอย่างกับวัตถุประสงค์การเรียนรู้อย่างชัดเจน

#### ปรับปรุงคู่มือการเรียน
- **📚 วัตถุประสงค์การเรียนรู้ที่ครอบคลุม**: ปรับโครงสร้างคู่มือการเรียนให้สอดคล้องกับระบบ 8 บท
- **🎯 การประเมินตามบท**: แต่ละบทมีวัตถุประสงค์การเรียนรู้และแบบฝึกหัดภาคปฏิบัติเฉพาะ
- **📋 การติดตามความคืบหน้า**: กำหนดการเรียนรายสัปดาห์พร้อมผลลัพธ์ที่วัดได้และรายการตรวจสอบการเรียนจบ
- **❓ คำถามประเมินผล**: คำถามตรวจสอบความรู้สำหรับแต่ละบท พร้อมผลลัพธ์ระดับมืออาชีพ
- **🛠แบบฝึกหัดภาคปฏิบัติ**: กิจกรรมลงมือทำจริงพร้อมสถานการณ์การปรับใช้และการแก้ไขปัญหา
- **📊 พัฒนาทักษะ**: แนวทางพัฒนาจากแนวคิดพื้นฐานสู่รูปแบบระดับองค์กรอย่างชัดเจน โดยเน้นการเติบโตในสายอาชีพ
- **🎓 กรอบการรับรองคุณวุฒิ**: ผลลัพธ์ด้านการพัฒนาวิชาชีพและระบบการยอมรับจากชุมชน
- **⏱การจัดการกรอบเวลา**: แผนการเรียนรู้ 10 สัปดาห์ที่มีโครงสร้าง พร้อมตรวจสอบความคืบหน้าตามหมุดหมาย

### [v3.1.0] - 2025-09-17

#### ปรับปรุงโซลูชัน AI แบบหลายเอเจนต์
**เวอร์ชันนี้ปรับปรุงโซลูชันค้าปลีกแบบหลายเอเจนต์ โดยตั้งชื่อเอเจนต์ให้ดีขึ้นและปรับปรุงเอกสารประกอบ.**

#### เปลี่ยนแปลง
- **คำศัพท์เกี่ยวกับหลายเอเจนต์**: แทนที่ “Cora agent” ด้วย “Customer agent” ตลอดทั้งโซลูชันค้าปลีกแบบหลายเอเจนต์เพื่อให้เข้าใจได้ชัดเจนยิ่งขึ้น
- **สถาปัตยกรรมเอเจนต์**: ปรับปรุงเอกสาร เทมเพลต ARM และตัวอย่างโค้ดทั้งหมดให้ใช้ชื่อ “Customer agent” อย่างสอดคล้องกัน
- **ตัวอย่างการกำหนดค่า**: ปรับรูปแบบการกำหนดค่าเอเจนต์ให้ทันสมัย โดยใช้หลักการตั้งชื่อที่ปรับปรุงใหม่
- **ความสอดคล้องของเอกสาร**: ตรวจสอบให้แน่ใจว่าการอ้างอิงทั้งหมดใช้ชื่อเอเจนต์ที่เป็นมืออาชีพและสื่อความหมาย

#### ปรับปรุง
- **แพ็กเกจเทมเพลต ARM**: ปรับปรุง retail-multiagent-arm-template ให้มีการอ้างอิง Customer agent
- **แผนภาพสถาปัตยกรรม**: ปรับปรุงแผนภาพ Mermaid ด้วยการตั้งชื่อเอเจนต์ใหม่
- **ตัวอย่างโค้ด**: คลาส Python และตัวอย่างการนำไปใช้ใช้ชื่อ CustomerAgent แล้ว
- **ตัวแปรสภาพแวดล้อม**: ปรับสคริปต์การปรับใช้ทั้งหมดให้ใช้ CUSTOMER_AGENT_NAME ตามรูปแบบการตั้งชื่อ

#### ปรับปรุง
- **ประสบการณ์นักพัฒนา**: บทบาทและความรับผิดชอบของเอเจนต์ในเอกสารชัดเจนยิ่งขึ้น
- **ความพร้อมสำหรับใช้งานจริง**: สอดคล้องกับหลักการตั้งชื่อระดับองค์กรมากขึ้น
- **สื่อการเรียนรู้**: ตั้งชื่อเอเจนต์ให้เข้าใจง่ายขึ้นเพื่อประโยชน์ด้านการศึกษา
- **การใช้งานเทมเพลต**: ช่วยให้เข้าใจฟังก์ชันของเอเจนต์และรูปแบบการปรับใช้ได้ง่ายขึ้น

#### รายละเอียดทางเทคนิค
- ปรับปรุงแผนภาพสถาปัตยกรรม Mermaid ให้มีการอ้างอิง CustomerAgent
- แทนชื่อคลาส CoraAgent ด้วย CustomerAgent ในตัวอย่าง Python
- แก้ไขการกำหนดค่า JSON ของเทมเพลต ARM ให้ใช้ประเภทเอเจนต์ “customer”
- ปรับปรุงตัวแปรสภาพแวดล้อมจาก CORA_AGENT_* เป็นรูปแบบ CUSTOMER_AGENT_* ตามรูปแบบ
- ปรับปรุงคำสั่งการปรับใช้และการกำหนดค่าคอนเทนเนอร์ทั้งหมด

### [v3.0.0] - 2025-09-12

#### การเปลี่ยนแปลงครั้งใหญ่ - เน้นนักพัฒนา AI และผสานรวม Microsoft Foundry
**เวอร์ชันนี้ปรับ repository ให้เป็นแหล่งเรียนรู้ด้าน AI ที่ครอบคลุม พร้อมผสานรวม Microsoft Foundry.**

#### เพิ่ม
- **🤖 เส้นทางการเรียนรู้ที่เน้น AI เป็นหลัก**: ปรับโครงสร้างใหม่ทั้งหมดโดยให้ความสำคัญกับนักพัฒนาและวิศวกร AI
- **คู่มือการผสานรวม Microsoft Foundry**: เอกสารประกอบที่ครอบคลุมสำหรับการเชื่อมต่อ AZD กับบริการ Microsoft Foundry
- **รูปแบบการปรับใช้โมเดล AI**: คู่มือโดยละเอียดครอบคลุมการเลือกโมเดล การกำหนดค่า และกลยุทธ์การปรับใช้จริง
- **แล็บเวิร์กช็อป AI**: เวิร์กช็อปลงมือปฏิบัติ 2-3 ชั่วโมงสำหรับแปลงแอปพลิเคชัน AI ให้เป็นโซลูชันที่ปรับใช้ด้วย AZD ได้
- **แนวทางปฏิบัติที่ดีที่สุดสำหรับ AI ในระบบใช้งานจริง**: รูปแบบพร้อมใช้งานระดับองค์กรสำหรับการปรับขนาด ตรวจสอบ และรักษาความปลอดภัยของเวิร์กโหลด AI
- **คู่มือแก้ไขปัญหาเฉพาะด้าน AI**: คู่มือแก้ไขปัญหาที่ครอบคลุมสำหรับ Microsoft Foundry Models, Cognitive Services และปัญหาการปรับใช้ AI
- **แกลเลอรีเทมเพลต AI**: คอลเลกชันเทมเพลต Microsoft Foundry ที่คัดสรร พร้อมระดับความซับซ้อน
- **เอกสารประกอบเวิร์กช็อป**: โครงสร้างเวิร์กช็อปฉบับสมบูรณ์พร้อมแล็บภาคปฏิบัติและเอกสารอ้างอิง

#### ปรับปรุง
- **โครงสร้าง README**: เน้นนักพัฒนา AI โดยอิงข้อมูลความสนใจจากชุมชน 45% ใน Microsoft Foundry Discord
- **เส้นทางการเรียนรู้**: เส้นทางเฉพาะสำหรับนักพัฒนา AI เพิ่มเติมจากเส้นทางเดิมสำหรับนักศึกษาและวิศวกร DevOps
- **คำแนะนำเทมเพลต**: เทมเพลต AI ที่คัดสรร ได้แก่ azure-search-openai-demo, contoso-chat และ openai-chat-app-quickstart
- **การผสานรวมชุมชน**: เพิ่มการสนับสนุนชุมชน Discord พร้อมช่องและการสนทนาเฉพาะด้าน AI

#### เน้นความปลอดภัยและการใช้งานจริง
- **รูปแบบ Managed Identity**: การกำหนดค่าการรับรองความถูกต้องและความปลอดภัยเฉพาะด้าน AI
- **การปรับต้นทุนให้เหมาะสม**: การติดตามการใช้โทเค็นและการควบคุมงบประมาณสำหรับเวิร์กโหลด AI
- **การปรับใช้หลายภูมิภาค**: กลยุทธ์การปรับใช้แอปพลิเคชัน AI ทั่วโลก
- **การตรวจสอบประสิทธิภาพ**: เมตริกเฉพาะด้าน AI และการผสานรวม Application Insights

#### คุณภาพเอกสาร
- **โครงสร้างหลักสูตรแบบเป็นลำดับ**: ลำดับการเรียนรู้ที่สมเหตุสมผล ตั้งแต่ระดับเริ่มต้นจนถึงรูปแบบการปรับใช้ AI ขั้นสูง
- **URL ที่ตรวจสอบแล้ว**: ตรวจสอบและยืนยันว่าลิงก์ repository ภายนอกทั้งหมดเข้าถึงได้
- **เอกสารอ้างอิงฉบับสมบูรณ์**: ตรวจสอบแล้วว่าลิงก์เอกสารภายในทั้งหมดใช้งานได้
- **พร้อมใช้งานจริง**: รูปแบบการปรับใช้ระดับองค์กรพร้อมตัวอย่างจากสถานการณ์จริง

### [v2.0.0] - 2025-09-09

#### การเปลี่ยนแปลงครั้งใหญ่ - ปรับโครงสร้าง Repository และยกระดับความเป็นมืออาชีพ
**เวอร์ชันนี้ปรับปรุงโครงสร้าง repository และการนำเสนอเนื้อหาอย่างมีนัยสำคัญ.**

#### เพิ่ม
- **กรอบการเรียนรู้ที่มีโครงสร้าง**: หน้าเอกสารทั้งหมดมีส่วนบทนำ เป้าหมายการเรียนรู้ และผลลัพธ์การเรียนรู้
- **ระบบการนำทาง**: เพิ่มลิงก์บทเรียนก่อนหน้า/และบทเรียนถัดไปทั่วทั้งเอกสาร เพื่อชี้แนะแนวทางการเรียนรู้อย่างเป็นลำดับ
- **คู่มือการเรียน**: study-guide.md ฉบับครอบคลุม พร้อมวัตถุประสงค์การเรียนรู้ แบบฝึกหัด และสื่อประเมินผล
- **การนำเสนออย่างมืออาชีพ**: นำไอคอนอีโมจิทั้งหมดออกเพื่อปรับปรุงการช่วยการเข้าถึงและรูปลักษณ์ที่เป็นมืออาชีพ
- **โครงสร้างเนื้อหาที่ปรับปรุงแล้ว**: ปรับปรุงการจัดระเบียบและลำดับการนำเสนอสื่อการเรียนรู้

#### เปลี่ยนแปลง
- **รูปแบบเอกสาร**: กำหนดมาตรฐานเอกสารทั้งหมดให้มีโครงสร้างที่สอดคล้องและเน้นการเรียนรู้
- **ลำดับการนำทาง**: จัดลำดับการเรียนรู้ทั้งหมดอย่างสมเหตุสมผล
- **การนำเสนอเนื้อหา**: นำองค์ประกอบตกแต่งออกและใช้รูปแบบที่ชัดเจนและเป็นมืออาชีพแทน
- **โครงสร้างลิงก์**: ปรับปรุงลิงก์ภายในทั้งหมดเพื่อรองรับระบบการนำทางใหม่

#### ปรับปรุง
- **การช่วยการเข้าถึง**: นำการพึ่งพาอีโมจิออกเพื่อให้ใช้งานร่วมกับโปรแกรมอ่านหน้าจอได้ดียิ่งขึ้น
- **รูปลักษณ์ที่เป็นมืออาชีพ**: การนำเสนอสะอาดตาในรูปแบบเชิงวิชาการ เหมาะสำหรับการเรียนรู้ระดับองค์กร
- **ประสบการณ์การเรียนรู้**: แนวทางที่มีโครงสร้าง พร้อมวัตถุประสงค์และผลลัพธ์ที่ชัดเจนสำหรับแต่ละบทเรียน
- **การจัดระเบียบเนื้อหา**: ลำดับเนื้อหาที่สมเหตุสมผลและการเชื่อมโยงหัวข้อที่เกี่ยวข้องกันได้ดียิ่งขึ้น

### [v1.0.0] - 2025-09-09

#### รุ่นแรก - Repository การเรียนรู้ AZD ฉบับครอบคลุม

#### เพิ่ม
- **โครงสร้างเอกสารหลัก**
  - ชุดคู่มือเริ่มต้นใช้งานฉบับสมบูรณ์
  - เอกสารประกอบการปรับใช้และจัดเตรียมทรัพยากรอย่างครอบคลุม
  - แหล่งข้อมูลแก้ไขปัญหาและคู่มือดีบักโดยละเอียด
  - เครื่องมือและขั้นตอนตรวจสอบก่อนการปรับใช้

- **โมดูลเริ่มต้นใช้งาน**
  - พื้นฐาน AZD: แนวคิดหลักและคำศัพท์
  - คู่มือการติดตั้ง: คำแนะนำการตั้งค่าตามแพลตฟอร์ม
  - คู่มือการกำหนดค่า: การตั้งค่าสภาพแวดล้อมและการรับรองความถูกต้อง
  - บทเรียนโปรเจกต์แรก: เรียนรู้ภาคปฏิบัติทีละขั้นตอน

- **โมดูลการปรับใช้และจัดเตรียมทรัพยากร**
  - คู่มือการปรับใช้: เอกสารประกอบเวิร์กโฟลว์ฉบับสมบูรณ์
  - คู่มือการจัดเตรียมทรัพยากร: โครงสร้างพื้นฐานเป็นโค้ดด้วย Bicep
  - แนวทางปฏิบัติที่ดีที่สุดสำหรับการปรับใช้จริง
  - รูปแบบสถาปัตยกรรมหลายบริการ

- **โมดูลการตรวจสอบก่อนการปรับใช้**
  - การวางแผนความจุ: ตรวจสอบความพร้อมใช้งานของทรัพยากร Azure
  - การเลือก SKU: คำแนะนำระดับบริการอย่างครอบคลุม
  - การตรวจสอบก่อนเริ่มงาน: สคริปต์ตรวจสอบอัตโนมัติ (PowerShell และ Bash)
  - เครื่องมือประมาณค่าใช้จ่ายและวางแผนงบประมาณ

- **โมดูลแก้ไขปัญหา**
  - ปัญหาที่พบบ่อย: ปัญหาและวิธีแก้ไขที่พบเป็นประจำ
  - คู่มือดีบัก: วิธีการแก้ไขปัญหาอย่างเป็นระบบ
  - เทคนิคและเครื่องมือวินิจฉัยขั้นสูง
  - การตรวจสอบและปรับประสิทธิภาพ

- **แหล่งข้อมูลและเอกสารอ้างอิง**
  - เอกสารสรุปคำสั่ง: ข้อมูลอ้างอิงด่วนสำหรับคำสั่งสำคัญ
  - อภิธานศัพท์: คำศัพท์และคำย่อฉบับครอบคลุม
  - คำถามที่พบบ่อย: คำตอบโดยละเอียดสำหรับคำถามทั่วไป
  - ลิงก์แหล่งข้อมูลภายนอกและช่องทางเชื่อมต่อชุมชน

- **ตัวอย่างและเทมเพลต**
  - ตัวอย่างเว็บแอปพลิเคชันอย่างง่าย
  - เทมเพลตการปรับใช้เว็บไซต์แบบสแตติก
  - การกำหนดค่าแอปพลิเคชันคอนเทนเนอร์
  - รูปแบบการผสานรวมฐานข้อมูล
  - ตัวอย่างสถาปัตยกรรมไมโครเซอร์วิส
  - การนำฟังก์ชันแบบ Serverless ไปใช้

#### คุณสมบัติ
- **รองรับหลายแพลตฟอร์ม**: คู่มือการติดตั้งและกำหนดค่าสำหรับ Windows, macOS และ Linux
- **รองรับทักษะหลายระดับ**: เนื้อหาที่ออกแบบสำหรับผู้เรียนตั้งแต่นักศึกษาจนถึงนักพัฒนามืออาชีพ
- **เน้นการลงมือปฏิบัติ**: ตัวอย่างภาคปฏิบัติและสถานการณ์จากโลกจริง
- **เนื้อหาครอบคลุม**: ตั้งแต่แนวคิดพื้นฐานไปจนถึงรูปแบบระดับองค์กรขั้นสูง
- **ให้ความสำคัญกับความปลอดภัยเป็นอันดับแรก**: ผสานแนวทางปฏิบัติที่ดีที่สุดด้านความปลอดภัยตลอดทั้งเนื้อหา
- **การปรับต้นทุนให้เหมาะสม**: แนวทางสำหรับการปรับใช้ที่คุ้มค่าและการจัดการทรัพยากร

#### คุณภาพเอกสาร
- **ตัวอย่างโค้ดโดยละเอียด**: ตัวอย่างโค้ดภาคปฏิบัติที่ผ่านการทดสอบ
- **คำแนะนำทีละขั้นตอน**: แนวทางที่ชัดเจนและนำไปปฏิบัติได้
- **การจัดการข้อผิดพลาดอย่างครอบคลุม**: การแก้ไขปัญหาทั่วไป
- **ผสานแนวทางปฏิบัติที่ดีที่สุด**: มาตรฐานและคำแนะนำในอุตสาหกรรม
- **ความเข้ากันได้ของเวอร์ชัน**: อัปเดตให้รองรับบริการ Azure และฟีเจอร์ azd รุ่นล่าสุด

## การปรับปรุงในอนาคตที่วางแผนไว้

### เวอร์ชัน 3.1.0 (วางแผนไว้)
#### ขยายแพลตฟอร์ม AI
- **รองรับหลายโมเดล**: รูปแบบการผสานรวม Hugging Face, Azure Machine Learning และโมเดลที่กำหนดเอง
- **เฟรมเวิร์กเอเจนต์ AI**: เทมเพลตสำหรับการปรับใช้ LangChain, Semantic Kernel และ AutoGen
- **รูปแบบ RAG ขั้นสูง**: ตัวเลือกฐานข้อมูลเวกเตอร์นอกเหนือจาก Azure AI Search (Pinecone, Weaviate เป็นต้น)
- **การสังเกตการณ์ AI**: ปรับปรุงการตรวจสอบประสิทธิภาพโมเดล การใช้โทเค็น และคุณภาพการตอบกลับ

#### ประสบการณ์นักพัฒนา
- **ส่วนขยาย VS Code**: ประสบการณ์การพัฒนา AZD + Microsoft Foundry แบบผสานรวม
- **การผสานรวม GitHub Copilot**: สร้างเทมเพลต AZD ด้วยความช่วยเหลือจาก AI
- **บทเรียนแบบโต้ตอบ**: แบบฝึกเขียนโค้ดภาคปฏิบัติพร้อมการตรวจสอบอัตโนมัติสำหรับสถานการณ์ AI
- **เนื้อหาวิดีโอ**: วิดีโอสอนเพิ่มเติมสำหรับผู้เรียนที่เน้นภาพ โดยมุ่งเน้นการปรับใช้ AI

### เวอร์ชัน 4.0.0 (วางแผนไว้)
#### รูปแบบ AI ระดับองค์กร
- **กรอบการกำกับดูแล**: การกำกับดูแลโมเดล AI การปฏิบัติตามข้อกำหนด และบันทึกการตรวจสอบ
- **AI แบบหลายผู้เช่า**: รูปแบบสำหรับให้บริการลูกค้าหลายรายด้วยบริการ AI ที่แยกจากกัน
- **การปรับใช้ Edge AI**: การผสานรวมกับ Azure IoT Edge และอินสแตนซ์คอนเทนเนอร์
- **AI บนคลาวด์แบบไฮบริด**: รูปแบบการปรับใช้เวิร์กโหลด AI แบบหลายคลาวด์และไฮบริด

#### ฟีเจอร์ขั้นสูง
- **ระบบอัตโนมัติสำหรับไปป์ไลน์ AI**: การผสานรวม MLOps กับไปป์ไลน์ Azure Machine Learning
- **ความปลอดภัยขั้นสูง**: รูปแบบ Zero Trust, private endpoint และการป้องกันภัยคุกคามขั้นสูง
- **การปรับประสิทธิภาพให้เหมาะสม**: กลยุทธ์การปรับแต่งและการปรับขนาดขั้นสูงสำหรับแอปพลิเคชัน AI ที่มีปริมาณงานสูง
- **การกระจายทั่วโลก**: รูปแบบการส่งมอบเนื้อหาและแคชที่ Edge สำหรับแอปพลิเคชัน AI

### เวอร์ชัน 3.0.0 (วางแผนไว้) - ถูกแทนที่ด้วยรุ่นปัจจุบัน
#### รายการเพิ่มเติมที่เสนอ - นำไปใช้แล้วใน v3.0.0
- ✅ **เนื้อหาที่เน้น AI**: การผสานรวม Microsoft Foundry อย่างครอบคลุม (เสร็จสมบูรณ์)
- ✅ **บทเรียนแบบโต้ตอบ**: แล็บเวิร์กช็อป AI ภาคปฏิบัติ (เสร็จสมบูรณ์)
- ✅ **โมดูลความปลอดภัยขั้นสูง**: รูปแบบความปลอดภัยเฉพาะด้าน AI (เสร็จสมบูรณ์)
- ✅ **การเพิ่มประสิทธิภาพการทำงาน**: กลยุทธ์การปรับแต่งเวิร์กโหลด AI (เสร็จสมบูรณ์)

### เวอร์ชัน 2.1.0 (วางแผนไว้) - ดำเนินการแล้วบางส่วนใน v3.0.0
#### การปรับปรุงเล็กน้อย - บางส่วนเสร็จสมบูรณ์ในรุ่นปัจจุบัน
- ✅ **ตัวอย่างเพิ่มเติม**: สถานการณ์การปรับใช้ที่เน้น AI (เสร็จสมบูรณ์)
- ✅ **คำถามที่พบบ่อยเพิ่มเติม**: คำถามและการแก้ไขปัญหาเฉพาะด้าน AI (เสร็จสมบูรณ์)
- **การผสานรวมเครื่องมือ**: คู่มือการผสานรวมกับ IDE และโปรแกรมแก้ไขโค้ดที่มีประสิทธิภาพยิ่งขึ้น
- ✅ **การขยายการตรวจสอบ**: รูปแบบการตรวจสอบและการแจ้งเตือนเฉพาะด้าน AI (เสร็จสมบูรณ์)

#### ยังวางแผนไว้สำหรับรุ่นในอนาคต
- **เอกสารที่เหมาะกับอุปกรณ์เคลื่อนที่**: การออกแบบที่ปรับตามหน้าจอสำหรับการเรียนรู้บนอุปกรณ์เคลื่อนที่
- **การเข้าถึงแบบออฟไลน์**: แพ็กเกจเอกสารที่ดาวน์โหลดได้
- **การผสานรวมกับ IDE ที่ดียิ่งขึ้น**: ส่วนขยาย VS Code สำหรับเวิร์กโฟลว์ AZD + AI
- **แดชบอร์ดชุมชน**: ตัวชี้วัดชุมชนแบบเรียลไทม์และการติดตามการมีส่วนร่วม

## การมีส่วนร่วมในบันทึกการเปลี่ยนแปลง

### การรายงานการเปลี่ยนแปลง
เมื่อมีส่วนร่วมในที่เก็บนี้ โปรดตรวจสอบให้แน่ใจว่ารายการในบันทึกการเปลี่ยนแปลงมีข้อมูลต่อไปนี้:

1. **หมายเลขเวอร์ชัน**: เป็นไปตามการกำหนดเวอร์ชันเชิงความหมาย (major.minor.patch)
2. **วันที่**: วันที่เผยแพร่หรือวันที่อัปเดตในรูปแบบ YYYY-MM-DD
3. **หมวดหมู่**: เพิ่ม เปลี่ยนแปลง เลิกใช้ นำออก แก้ไข ความปลอดภัย
4. **คำอธิบายที่ชัดเจน**: คำอธิบายโดยสังเขปเกี่ยวกับสิ่งที่เปลี่ยนแปลง
5. **การประเมินผลกระทบ**: การเปลี่ยนแปลงส่งผลต่อผู้ใช้เดิมอย่างไร

### หมวดหมู่การเปลี่ยนแปลง

#### เพิ่ม
- ฟีเจอร์ใหม่ ส่วนเอกสารใหม่ หรือความสามารถใหม่
- ตัวอย่าง เทมเพลต หรือแหล่งข้อมูลเพื่อการเรียนรู้ใหม่
- เครื่องมือ สคริปต์ หรือยูทิลิตีเพิ่มเติม

#### เปลี่ยนแปลง
- การปรับเปลี่ยนฟังก์ชันการทำงานหรือเอกสารที่มีอยู่
- การอัปเดตเพื่อเพิ่มความชัดเจนหรือความถูกต้อง
- การปรับโครงสร้างเนื้อหาหรือการจัดระเบียบ

#### เลิกใช้
- ฟีเจอร์หรือแนวทางที่กำลังทยอยเลิกใช้
- ส่วนเอกสารที่กำหนดให้นำออก
- วิธีการที่มีทางเลือกอื่นที่ดีกว่า

#### นำออก
- ฟีเจอร์ เอกสาร หรือตัวอย่างที่ไม่เกี่ยวข้องอีกต่อไป
- ข้อมูลที่ล้าสมัยหรือแนวทางที่เลิกใช้แล้ว
- เนื้อหาที่ซ้ำซ้อนหรือถูกรวบรวมเข้าด้วยกัน

#### แก้ไข
- การแก้ไขข้อผิดพลาดในเอกสารหรือโค้ด
- การแก้ไขปัญหาหรือข้อขัดข้องที่มีผู้รายงาน
- การปรับปรุงความถูกต้องหรือฟังก์ชันการทำงาน

#### ความปลอดภัย
- การปรับปรุงหรือแก้ไขที่เกี่ยวข้องกับความปลอดภัย
- การอัปเดตแนวทางปฏิบัติที่ดีที่สุดด้านความปลอดภัย
- การแก้ไขช่องโหว่ด้านความปลอดภัย

### แนวทางการกำหนดเวอร์ชันเชิงความหมาย

#### เวอร์ชันหลัก (X.0.0)
- การเปลี่ยนแปลงที่ทำให้การทำงานเดิมใช้ไม่ได้และผู้ใช้ต้องดำเนินการ
- การปรับโครงสร้างเนื้อหาหรือการจัดระเบียบครั้งใหญ่
- การเปลี่ยนแปลงที่ปรับเปลี่ยนแนวทางหรือวิธีการพื้นฐาน

#### เวอร์ชันรอง (X.Y.0)
- ฟีเจอร์หรือเนื้อหาใหม่ที่เพิ่มเข้ามา
- การปรับปรุงที่ยังคงความเข้ากันได้กับเวอร์ชันก่อนหน้า
- ตัวอย่าง เครื่องมือ หรือแหล่งข้อมูลเพิ่มเติม

#### เวอร์ชันแพตช์ (X.Y.Z)
- การแก้ไขบั๊กและข้อผิดพลาด
- การปรับปรุงเล็กน้อยสำหรับเนื้อหาที่มีอยู่
- คำชี้แจงและการปรับปรุงเล็กน้อย

## ข้อเสนอแนะและความคิดเห็นจากชุมชน

เราขอเชิญชวนให้ชุมชนส่งข้อเสนอแนะอย่างเต็มที่ เพื่อปรับปรุงแหล่งการเรียนรู้นี้:

### วิธีส่งข้อเสนอแนะ
- **ปัญหาใน GitHub**: รายงานปัญหาหรือเสนอแนะการปรับปรุง (ยินดีรับรายงานปัญหาเฉพาะด้าน AI)
- **การสนทนาใน Discord**: แบ่งปันแนวคิดและมีส่วนร่วมกับชุมชน Microsoft Foundry
- **Pull Request**: ร่วมส่งการปรับปรุงเนื้อหาโดยตรง โดยเฉพาะเทมเพลตและคู่มือ AI
- **Discord ของ Microsoft Foundry**: เข้าร่วม #ช่อง Azure สำหรับการพูดคุยเรื่อง AZD + AI
- **ฟอรัมชุมชน**: เข้าร่วมการพูดคุยในวงกว้างเกี่ยวกับการพัฒนา Azure

### หมวดหมู่ข้อเสนอแนะ
- **ความถูกต้องของเนื้อหา AI**: การแก้ไขข้อมูลเกี่ยวกับการผสานรวมและการปรับใช้บริการ AI
- **ประสบการณ์การเรียนรู้**: ข้อเสนอแนะเพื่อปรับปรุงลำดับการเรียนรู้สำหรับนักพัฒนา AI
- **เนื้อหา AI ที่ขาดหายไป**: คำขอเทมเพลต รูปแบบ หรือตัวอย่าง AI เพิ่มเติม
- **การช่วยสำหรับการเข้าถึง**: การปรับปรุงเพื่อรองรับความต้องการการเรียนรู้ที่หลากหลาย
- **การผสานรวมเครื่องมือ AI**: ข้อเสนอแนะเพื่อผสานรวมกับเวิร์กโฟลว์การพัฒนา AI ได้ดียิ่งขึ้น
- **รูปแบบ AI สำหรับใช้งานจริง**: คำขอรูปแบบการปรับใช้ AI ระดับองค์กร

### ความมุ่งมั่นในการตอบกลับ
- **การตอบกลับปัญหา**: ภายใน 48 ชั่วโมงสำหรับปัญหาที่มีผู้รายงาน
- **คำขอฟีเจอร์**: ประเมินภายในหนึ่งสัปดาห์
- **การมีส่วนร่วมจากชุมชน**: ตรวจสอบภายในหนึ่งสัปดาห์
- **ปัญหาด้านความปลอดภัย**: ให้ความสำคัญสูงสุดและเร่งดำเนินการตอบกลับ

## กำหนดการบำรุงรักษา

### การอัปเดตเป็นประจำ
- **การตรวจสอบรายเดือน**: ตรวจสอบความถูกต้องของเนื้อหาและลิงก์
- **การอัปเดตรายไตรมาส**: การเพิ่มและปรับปรุงเนื้อหาครั้งใหญ่
- **การตรวจสอบทุกครึ่งปี**: การปรับโครงสร้างและการปรับปรุงอย่างครอบคลุม
- **รุ่นประจำปี**: การอัปเดตเวอร์ชันหลักพร้อมการปรับปรุงครั้งสำคัญ

### การตรวจสอบและการประกันคุณภาพ
- **การทดสอบอัตโนมัติ**: ตรวจสอบตัวอย่างโค้ดและลิงก์เป็นประจำ
- **การนำข้อเสนอแนะจากชุมชนมาปรับใช้**: นำข้อเสนอแนะจากผู้ใช้มาปรับใช้อย่างสม่ำเสมอ
- **การอัปเดตเทคโนโลยี**: ให้สอดคล้องกับบริการ Azure และรุ่น azd ล่าสุด
- **การตรวจสอบการช่วยสำหรับการเข้าถึง**: ทบทวนหลักการออกแบบที่ครอบคลุมอย่างสม่ำเสมอ

## นโยบายการสนับสนุนเวอร์ชัน

### การสนับสนุนเวอร์ชันปัจจุบัน
- **เวอร์ชันหลักล่าสุด**: การสนับสนุนเต็มรูปแบบพร้อมการอัปเดตเป็นประจำ
- **เวอร์ชันหลักก่อนหน้า**: อัปเดตความปลอดภัยและแก้ไขปัญหาสำคัญเป็นเวลา 12 เดือน
- **เวอร์ชันเก่า**: สนับสนุนโดยชุมชนเท่านั้น ไม่มีการอัปเดตอย่างเป็นทางการ

### แนวทางการย้ายเวอร์ชัน
เมื่อมีการเผยแพร่เวอร์ชันหลัก เราจะจัดเตรียมสิ่งต่อไปนี้:
- **คู่มือการย้ายเวอร์ชัน**: คำแนะนำการเปลี่ยนผ่านทีละขั้นตอน
- **หมายเหตุเกี่ยวกับความเข้ากันได้**: รายละเอียดเกี่ยวกับการเปลี่ยนแปลงที่ทำให้การทำงานเดิมใช้ไม่ได้
- **การสนับสนุนเครื่องมือ**: สคริปต์หรือยูทิลิตีเพื่อช่วยในการย้ายเวอร์ชัน
- **การสนับสนุนจากชุมชน**: ฟอรัมเฉพาะสำหรับคำถามเกี่ยวกับการย้ายเวอร์ชัน

---

**การนำทาง**
- **บทเรียนก่อนหน้า**: [คู่มือการศึกษา](resources/study-guide.md)
- **บทเรียนถัดไป**: กลับไปที่ [README หลัก](README.md)

**ติดตามข่าวสาร**: ติดตามที่เก็บนี้เพื่อรับการแจ้งเตือนเกี่ยวกับรุ่นใหม่และการอัปเดตสำคัญของสื่อการเรียนรู้

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->