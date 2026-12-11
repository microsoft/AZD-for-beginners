# 7. สรุปและขั้นตอนถัดไป

> [!TIP]
> **ประเด็นสำคัญที่ได้เรียนรู้คือ**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. สิ่งที่คุณทำสำเร็จ

ยินดีด้วย! ในเวิร์กช็อปนี้ คุณทำสิ่งต่อไปนี้สำเร็จแล้ว:

| โมดูล | สิ่งที่ทำสำเร็จ |
|:---|:---|
| **โมดูล 1** | ทำความรู้จัก Azure Developer CLI และเลือกเทมเพลต AI |
| **โมดูล 2** | ปรับใช้และตรวจสอบความถูกต้องของโซลูชัน AI agents ที่สมบูรณ์ |
| **โมดูล 3** | แยกส่วนเทมเพลตเพื่อทำความเข้าใจสถาปัตยกรรม |
| **โมดูล 4** | สำรวจการกำหนดค่า `azure.yaml` และฮุกวงจรการทำงาน |
| **โมดูล 5** | ปรับแต่งเทมเพลตให้เหมาะกับสถานการณ์ของคุณ |
| **โมดูล 6** | รื้อถอนโครงสร้างพื้นฐานอย่างปลอดภัยและจัดการทรัพยากร |

---

## 2. แนวคิดสำคัญที่เชี่ยวชาญ

### Azure Developer CLI (azd)
- `azd init` - เริ่มต้นโครงการจากเทมเพลต
- `azd up` - จัดเตรียมและปรับใช้ด้วยคำสั่งเดียว
- `azd env` - จัดการตัวแปรสภาพแวดล้อม
- `azd down` - ล้างทรัพยากรอย่างปลอดภัย

### โครงสร้างเทมเพลต AZD
- `azure.yaml` - การกำหนดค่าและฮุกการปรับใช้
- `infra/` - โครงสร้างพื้นฐานแบบโค้ดด้วย Bicep
- `src/` - ซอร์สโค้ดของแอปพลิเคชัน
- `scripts/` - สคริปต์การทำงานอัตโนมัติและการตั้งค่า

### ความสามารถของ Microsoft Foundry
- บริการ AI Agent สำหรับผู้ช่วยอัจฉริยะ
- File Search และ Azure AI Search สำหรับการค้นหาความรู้
- การติดตาม การตรวจสอบ และการประเมินผลในตัว
- Red teaming สำหรับการตรวจสอบความปลอดภัยของ AI

---

## 3. เรียนรู้ต่อไป

### ขั้นตอนถัดไปที่แนะนำ

| เส้นทาง | แหล่งข้อมูล | เวลา |
|:---|:---|:---|
| **เรียนหลักสูตรให้จบ** | [หลักสูตร AZD สำหรับผู้เริ่มต้น](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | เรียนตามจังหวะของคุณ |
| **ลองใช้เทมเพลตอื่น** | [เทมเพลต Microsoft Foundry](https://ai.azure.com/templates) | 1-2 ชั่วโมง |
| **ศึกษาเชิงลึก** | [เอกสารประกอบ Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | ต่อเนื่อง |
| **ชุมชน** | [Discord ของ Azure](https://aka.ms/foundry/discord) | เข้าร่วมได้วันนี้! |

### เทมเพลตแนะนำให้ลองต่อ

1. **[เริ่มต้นใช้งาน AI Chat](https://github.com/Azure-Samples/get-started-with-ai-chat)** - แชตพื้นฐานที่ใช้ข้อมูลของคุณ
2. **[ตัวอย่าง Azure Search OpenAI](https://github.com/Azure-Samples/azure-search-openai-demo)** - รูปแบบ RAG ขั้นสูง
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - สถานการณ์ธุรกิจค้าปลีกระดับองค์กร

---

## 4. โจทย์ท้าทายในเวิร์กช็อป

พร้อมทดสอบทักษะของคุณหรือยัง? ลองทำโจทย์ท้าทายเหล่านี้:

| โจทย์ท้าทาย | คำอธิบาย | ความยาก |
|:---|:---|:---|
| **1. สถานการณ์แบบหลายเอเจนต์** | ปรับใช้และปรับแต่งสำหรับอุตสาหกรรมอื่น (เช่น สาธารณสุข การเงิน) | ⭐⭐ |
| **2. ฐานความรู้แบบกำหนดเอง** | เพิ่มไฟล์ข้อมูลของคุณเองและสร้างดัชนีการค้นหาแบบกำหนดเอง | ⭐⭐⭐ |
| **3. การปรับใช้จริง** | ตั้งค่า CI/CD ด้วย GitHub Actions โดยใช้ `azd pipeline config` | ⭐⭐⭐⭐ |

---

## 5. แชร์ความคิดเห็นของคุณ

ความคิดเห็นของคุณช่วยให้เราปรับปรุงเวิร์กช็อปนี้ได้!

- **ปัญหาใน GitHub**: [ส่งความคิดเห็น](https://github.com/microsoft/azd-for-beginners/issues) - ติดแท็กด้วย `Workshop`
- **Discord**: เข้าร่วม [Discord ของ Microsoft Foundry](https://aka.ms/foundry/discord) - โพสต์ใน `#get-help`
- **การมีส่วนร่วม**: ช่วยปรับปรุงเวิร์กช็อปโดยส่ง pull request!

---

## ขอบคุณ! 🎉

ขอบคุณที่เรียนเวิร์กช็อป AZD สำหรับนักพัฒนา AI จนจบ เราหวังว่าประสบการณ์นี้จะช่วยให้คุณมีทักษะและความมั่นใจในการสร้างและปรับใช้แอปพลิเคชัน AI บน Azure

**สร้างต่อไป เรียนรู้ต่อไป และยินดีต้อนรับสู่ชุมชนนักพัฒนา Azure AI!**

---

| | |
|:---|:---|
| **📚 หน้าหลักหลักสูตร** | [AZD สำหรับผู้เริ่มต้น](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 เอกสารประกอบ** | [เอกสาร Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ เทมเพลต AI** | [เทมเพลต Microsoft Foundry](https://ai.azure.com/templates) |
| **💬 ชุมชน** | [Discord ของ Azure](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->