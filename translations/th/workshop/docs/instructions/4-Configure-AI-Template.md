# 4. กำหนดค่าเทมเพลต

> [!TIP]
> **เมื่อจบโมดูลนี้ คุณจะสามารถ:**

    - [ ] Explain the purpose and structure of `azure.yaml`
    - [ ] Distinguish application services, infrastructure parameters, and lifecycle hooks
    - [ ] Configure the selected environment using inputs supported by the template
    - [ ] **Lab 4:** Review a configuration change before provisioning it

---

## 1. เริ่มต้นจากเทมเพลตจริง

เปิดไฟล์ [`azure.yaml` ใน Get Started with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/azure.yaml) ในที่เก็บโค้ดที่คุณเริ่มต้นใช้งาน เทมเพลตต้นทางอาจเปลี่ยนแปลงได้โดยไม่ขึ้นกับเวิร์กช็อปนี้ ข้อความที่ตัดตอนมาต่อไปนี้ **ส่วนที่ตัดตอนมา** ตรวจสอบเมื่อวันที่ 4 พฤศจิกายน 2026 และไม่ได้ใช้แทนไฟล์ฉบับเต็ม:

```yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json
name: azd-get-started-with-ai-agents
metadata:
  template: azd-get-started-with-ai-agents@2.5.0
requiredVersions:
  azd: ">=1.14.0"
services:
  api_and_frontend:
    project: ./src
    language: py
    host: containerapp
    docker:
      image: api_and_frontend
      remoteBuild: true
```

- `name` ระบุโปรเจกต์ AZD; `metadata.template` บันทึกเวอร์ชันของเทมเพลต
- `requiredVersions.azd` ระบุเวอร์ชันขั้นต่ำของเทมเพลต ไม่ใช่คำแนะนำให้ใช้ CLI รุ่นเก่า ใช้ AZD รุ่นปัจจุบันที่ยังรองรับ
- `services` กำหนดเป้าหมายการปรับใช้แอปพลิเคชัน เทมเพลตนี้ปรับใช้ API ของ Python และฟรอนต์เอนด์เป็นบริการ Container Apps เดียว
- `project` เป็นพาธสัมพัทธ์กับ `azure.yaml`.
- `remoteBuild` กำหนดให้สร้างคอนเทนเนอร์จากระยะไกล ข้อมูลประจำตัวของคุณยังต้องมีสิทธิ์ Azure ที่จำเป็น

ไฟล์ Bicep ของเทมเพลตใน `infra/`ไม่ใช่ `services` รายการเท่านั้น แต่ยังประกาศทรัพยากร เช่น Microsoft Foundry, การปรับใช้โมเดล, ที่เก็บข้อมูล และ AI Search ซึ่งเป็นตัวเลือกเสริมด้วย

## 2. ทำความเข้าใจฮุกของวงจรชีวิต

ตรวจดูส่วน `hooks` และสคริปต์ที่อ้างอิงก่อนเรียกใช้เทมเพลต เวอร์ชันที่ตรวจสอบมีรายการต่อไปนี้:

| ฮุก | วัตถุประสงค์ | ลักษณะการทำงานที่สำคัญ |
|------|---------|--------------------|
| `preup` | ตรวจสอบอินพุตสภาพแวดล้อมของเทมเพลตก่อน `up` เวิร์กโฟลว์ | สคริปต์เชลล์เฉพาะแพลตฟอร์มสามารถหยุดเวิร์กโฟลว์เมื่อเกิดข้อผิดพลาด |
| `postdeploy` | เรียกใช้การตั้งค่าเฉพาะเทมเพลตหลังปรับใช้แอปพลิเคชัน | ตรวจสอบ `continueOnError` และผลลัพธ์ของสคริปต์ การปรับใช้สำเร็จไม่ได้ยืนยันว่าการตั้งค่าทุกงานสำเร็จ |

เวอร์ชันนี้ **ไม่มี** รุ่นเก่า `postprovision` / `write_env` ที่แสดงในเอกสารประกอบเวิร์กช็อปรุ่นก่อน อย่าคัดลอกการอ้างอิงฮุกไปยังสคริปต์ที่ไม่มีอยู่แล้ว

คีย์ฮุกใช้เลือกเหตุการณ์ในวงจรชีวิต; `posix` และ `windows` ใช้เลือกการนำไปใช้งานสำหรับแต่ละแพลตฟอร์ม `shell`, `run`, `interactive`และ `continueOnError` ใช้ควบคุมการทำงาน สคริปต์เหล่านี้เรียกใช้งานได้ด้วยสิทธิ์ของคุณ ดังนั้นโปรดตรวจสอบเช่นเดียวกับที่คุณตรวจสอบโค้ดแอปพลิเคชัน

ดู [เอกสารประกอบ AZD hooks](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility) สำหรับวงจรชีวิตฉบับสมบูรณ์

## 3. ติดตามอินพุตของสภาพแวดล้อมไปยังโครงสร้างพื้นฐาน

เรียกใช้คำสั่งเหล่านี้จากที่เก็บโค้ดตัวอย่างที่เริ่มต้นใช้งานแล้ว:

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

ตรวจสอบ `infra/main.parameters.json` เพื่อดูว่าตัวแปรสภาพแวดล้อมใดที่เทมเพลตใช้จริง การตั้งชื่อตัวแปรใด ๆ โดยใช้ `azd env set` ไม่ได้เปลี่ยนทรัพยากร Azure โดยอัตโนมัติ

ค่าเริ่มต้นที่ตรวจสอบแล้ว ได้แก่:

| อินพุต | ค่าเริ่มต้น / วัตถุประสงค์ |
|-------|-------------------|
| `AZURE_AI_AGENT_MODEL_NAME` | `gpt-5-mini` |
| `AZURE_AI_AGENT_MODEL_VERSION` | `2025-08-07` |
| `AZURE_AI_AGENT_DEPLOYMENT_SKU` | `GlobalStandard` |
| `AZURE_AI_AGENT_DEPLOYMENT_CAPACITY` | `80`; หน่วยโควตาขึ้นอยู่กับโมเดลและประเภทการปรับใช้ |
| `AZURE_AI_EMBED_MODEL_NAME` | `text-embedding-3-small` |
| `AZURE_AI_EMBED_DIMENSIONS` | `1536` |
| `USE_APPLICATION_INSIGHTS` | `true` |
| `USE_AZURE_AI_SEARCH_SERVICE` | `false` |
| `ENABLE_AZURE_MONITOR_TRACING` | `false` |
| `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` | `false`; ให้ปิดใช้งานไว้ เว้นแต่จะตรวจสอบการจัดการข้อมูลแล้ว |

อินพุตเหล่านี้ใช้เฉพาะกับตัวอย่างนี้ ไม่ใช่การตั้งค่า AZD ทั่วไป โปรดตรวจสอบ [เอกสารประกอบการรองรับโมเดลและรีเจียน](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support) รวมถึงโควตาของการสมัครใช้งานของคุณก่อนเลือกโมเดล SKU ความจุ หรือตำแหน่งที่ตั้ง อย่าตีความว่าหน่วยความจุทุกหน่วยเท่ากับ 1,000 โทเค็นต่อนาที

หากต้องการเลือกโมเดลแชตอื่น ให้อัปเดตค่า **ชื่อ เวอร์ชัน รูปแบบ SKU และความจุที่เข้ากันได้**, ตาม [คู่มือการปรับแต่งของตัวอย่าง](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md)การเปลี่ยนเฉพาะชื่ออาจทำให้เวอร์ชันหรือประเภทการปรับใช้ไม่เข้ากัน

## 4. แล็บ: เปิดใช้การค้นหาและการติดตามแบบเลือกได้

> [!WARNING]
> **การตั้งค่าเหล่านี้อาจเพิ่มทรัพยากรที่มีค่าใช้จ่าย**

    Check the planned resources and current Azure prices first. Provisioning preview is not a cost estimator. Enabling search does not create your custom document index or ingest a product catalog automatically.

```bash
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd env set USE_APPLICATION_INSIGHTS true
azd env set ENABLE_AZURE_MONITOR_TRACING true

# Inspect the infrastructure changes and any configured preview hooks
azd provision --preview

# Apply the resource changes and deploy the application
azd up
```

การเปลี่ยนแปลงโครงสร้างพื้นฐานต้องมีการจัดเตรียมทรัพยากร; `azd deploy` เพียงอย่างเดียวจะปรับใช้เฉพาะบริการแอปพลิเคชัน สำหรับการทำดัชนีการค้นหาและตัวเลือกการดึงข้อมูลที่รองรับ ให้ทำตาม [คู่มือ AI Search](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md). สำหรับการตรวจสอบติดตาม ให้ทำตาม [คู่มือ observability](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md).

อย่าเปิดใช้การบันทึกพรอมป์ต์//การบันทึกเนื้อหาการตอบกลับกับข้อมูลลูกค้าจริง หากไม่มีความยินยอม การควบคุมการเข้าถึง นโยบายการเก็บรักษา และการปกปิดข้อมูลตามที่กำหนด

## 5. ทรัพยากรที่มีอยู่และ CI/CD

หากต้องการนำโปรเจกต์ Foundry กลับมาใช้ ให้ทำตาม [คำแนะนำของตัวอย่างสำหรับทรัพยากรที่มีอยู่](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md#use-existing-resources)การตั้งค่า `AZURE_EXISTING_AIPROJECT_RESOURCE_ID` จะเปลี่ยนเส้นทางการปรับใช้ ในกรณีดังกล่าว เทมเพลตจะไม่สร้าง Application Insights หรือ AI Search ให้คุณ โปรดตรวจสอบการขึ้นต่อกัน การกำหนดบทบาท และการปรับใช้โมเดลอย่างชัดเจน

ส่วน `pipeline.variables` จะควบคุมค่าที่ส่งไปยังไปป์ไลน์ที่สร้างขึ้น ไม่ใช่ที่เก็บข้อมูลลับและไม่ได้สร้างทรัพยากร Azure ควรใช้ managed identity ในแอปและ OIDC สำหรับ CI/CD ไฟล์สภาพแวดล้อม AZD เป็นข้อความธรรมดาและไม่ควรคอมมิต

AZD รองรับการนำเข้าไฟล์ dotenv ที่เชื่อถือได้และเตรียมไว้ในเครื่อง:

```bash
azd env set --file .env
```

ตรวจสอบไฟล์ดังกล่าวก่อนนำเข้า และอย่าแสดงไฟล์สภาพแวดล้อมที่มีข้อมูลลับในเทอร์มินัลที่ใช้ร่วมกันหรือบันทึก CI

## 6. ตรวจสอบความเข้าใจ

- บริการใด `azure.yaml` ใช้ปรับใช้แอปพลิเคชัน
- พารามิเตอร์โครงสร้างพื้นฐานใดใช้ค่าที่คุณเปลี่ยนแต่ละค่า
- การเปลี่ยนแปลงใดต้องจัดเตรียมทรัพยากร แทนที่จะปรับใช้เพียงอย่างเดียว
- รีเจียนและการสมัครใช้งานที่เลือกไว้รองรับโมเดลและโควตาหรือไม่
- ฮุกการตั้งค่าทำงานสำเร็จทั้งหมดหรือไม่ และคุณตรวจสอบการทำงานของแอปพลิเคชันที่ปรับใช้แล้วได้หรือไม่

ไปต่อที่ [ปรับแต่งเทมเพลต](5-Customize-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->