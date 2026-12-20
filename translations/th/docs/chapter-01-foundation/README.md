# บทที่ 1: พื้นฐานและเริ่มต้นใช้งานอย่างรวดเร็ว

**📚 หลักสูตร**: [AZD สำหรับผู้เริ่มต้น](../../README.md) | **⏱️ ระยะเวลา**: 75–120 นาที รวมการปรับใช้ครั้งแรก; แบบฝึกหัดเพิ่มเติมใช้เวลานานกว่านี้ | **⭐ ความซับซ้อน**: ระดับเริ่มต้น

---

## ภาพรวม

บทนี้จะแนะนำพื้นฐานของ Azure Developer CLI (azd) คุณจะได้เรียนรู้แนวคิดหลัก ติดตั้งเครื่องมือ และปรับใช้แอปพลิเคชันแรกของคุณบน Azure

> **ขอบเขตการตรวจสอบ:** คำสั่งในบทนี้ได้รับการตรวจสอบเทียบกับ `azd 1.37.2` ในเดือนพฤศจิกายน
> ส่วนการตรวจสอบตัวอย่างแยกต่างหากใน [เดือนธันวาคม](../../examples/VALIDATION.md) ใช้
> `azd 1.40.2` และมีการตรวจสอบ Azure แบบสดเฉพาะบางรายการ ไม่ใช่ทุกส่วนของบทเรียน

## วัตถุประสงค์การเรียนรู้

เมื่อเรียนจบบทนี้ คุณจะสามารถ:
- เข้าใจว่า Azure Developer CLI คืออะไร และแตกต่างจาก Azure CLI อย่างไร
- ติดตั้งและกำหนดค่า AZD บนแพลตฟอร์มของคุณ
- ปรับใช้แอปพลิเคชันแรกของคุณบน Azure ด้วย `azd up`
- ล้างทรัพยากรด้วย `azd down`

---

## 📚 บทเรียน

| # | บทเรียน | คำอธิบาย | เวลา |
|---|--------|-------------|------|
| 1 | [พื้นฐาน AZD](azd-basics.md) | แนวคิดหลัก คำศัพท์ และโครงสร้างโปรเจกต์ | 15 นาที |
| 2 | [การติดตั้งและตั้งค่า](installation.md) | คู่มือการติดตั้งเฉพาะแต่ละแพลตฟอร์ม | 10 นาที |
| 3 | [โปรเจกต์แรกของคุณ](first-project.md) | ลงมือทำ: ปรับใช้เว็บแอปบน Azure | 20 นาที |
| 4 | [นำแอปของคุณมาเอง](bring-your-own-app.md) | เพิ่ม azd ลงในโปรเจกต์ที่มีอยู่แล้วของคุณ | 15 นาที |
| 5 | [Dev Containers และ Codespaces](dev-containers.md) | สภาพแวดล้อม azd ที่ทำซ้ำได้ด้วย dev containers | 15 นาที |

---

## ✅ เริ่มที่นี่: ตรวจสอบการตั้งค่าของคุณ

ก่อนเริ่ม ให้ตรวจสอบว่าเครื่องของคุณพร้อมสำหรับเทมเพลตบทที่ 1 แล้ว:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

หากสคริปต์แจ้งว่ามีเครื่องมือที่ขาดหายไป ให้ติดตั้งเครื่องมือเหล่านั้นก่อน แล้วจึงดำเนินการต่อในบทนี้

---

## 🚀 เริ่มต้นอย่างรวดเร็ว

เรียกใช้คำสั่ง Bash เหล่านี้จากไดเรกทอรีรากของ repository โดยเปิด Docker ไว้ ใช้ตัวอย่าง Flask ในเครื่องที่
ได้รับการดูแลต่อเนื่อง ส่วนเทมเพลต todo รุ่นเก่าถูกเก็บถาวรแล้ว

```bash
# Check installation
azd version

# Authenticate for AZD
# Optional: az login if you plan to run Azure CLI commands directly
azd auth login

# Review and deploy the local sample
cd examples/container-app/simple-flask-api
azd up

# Verify before cleanup
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"

# Review the selected environment before confirming removal
azd down
```

ผลลัพธ์สถานะที่คาดหวังคือ HTTP 200 พร้อม `"status": "healthy"`. ดู
[คู่มือตัวอย่าง](../../../../examples/container-app/simple-flask-api) สำหรับตรวจสอบ CRUD
ตรวจสอบการลบทรัพยากรใน Azure; อย่าใช้ force หรือ purge เป็นค่าเริ่มต้น

---

## ✅ เกณฑ์ความสำเร็จ

เมื่อเรียนจบบทนี้ คุณควรสามารถ:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 การนำทาง

| ทิศทาง | บท |
|-----------|---------|
| **ถัดไป** | [บทที่ 2: การพัฒนาโดยให้ AI เป็นหลัก](../chapter-02-ai-development/README.md) |
| **ข้ามไปที่** | [บทที่ 3: การกำหนดค่า](../chapter-03-configuration/README.md) |

---

## 📖 แหล่งข้อมูลที่เกี่ยวข้อง

- [สรุปคำสั่ง](../../resources/cheat-sheet.md)
- [คำถามที่พบบ่อย](../../resources/faq.md)
- [อภิธานศัพท์](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->