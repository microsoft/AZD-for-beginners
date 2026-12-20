# บทที่ 3: การกำหนดค่าและการตรวจสอบสิทธิ์

**📚 หลักสูตร**: [AZD For Beginners](../../README.md) | **⏱️ ระยะเวลา**: 90–150 นาที รวมการฝึกปฏิบัติการผสานรวม | **⭐ ความซับซ้อน**: ระดับกลาง

---

## ภาพรวม

บทนี้ครอบคลุมการกำหนดค่าสภาพแวดล้อม รูปแบบการตรวจสอบสิทธิ์ และแนวทางปฏิบัติที่ดีที่สุดด้านความปลอดภัยสำหรับการนำ Azure Developer CLI ไปใช้งาน

> **ขอบเขตการตรวจสอบ:** มีการตรวจสอบคำสั่งในบทนี้กับ `azd 1.37.2` ในเดือนพฤศจิกายน
> ส่วนการตรวจสอบตัวอย่าง [ตัวอย่างที่ตรวจสอบในเดือนธันวาคม](../../examples/VALIDATION.md) ใช้
> `azd 1.40.2` และมีการตรวจสอบ Azure จริงบางรายการที่เลือกไว้ ไม่ได้ครอบคลุมทุกส่วนของบทเรียน

## วัตถุประสงค์การเรียนรู้

เมื่อเรียนจบบทนี้ คุณจะสามารถ:
- เชี่ยวชาญลำดับชั้นการกำหนดค่า AZD
- จัดการสภาพแวดล้อมหลายรายการ (dev, staging, prod)
- ใช้การตรวจสอบสิทธิ์ที่ปลอดภัยด้วยข้อมูลประจำตัวที่มีการจัดการ
- กำหนดการตั้งค่าเฉพาะสภาพแวดล้อม

---

## 📚 บทเรียน

| # | บทเรียน | คำอธิบาย | เวลา |
|---|--------|-------------|------|
| 1 | [คู่มือการกำหนดค่า](configuration.md) | การตั้งค่าและการจัดการสภาพแวดล้อม | 30 นาที |
| 2 | [การตรวจสอบสิทธิ์และความปลอดภัย](authsecurity.md) | รูปแบบการใช้ข้อมูลประจำตัวที่มีการจัดการและ RBAC | 30 นาที |

---

## 🚀 เริ่มต้นอย่างรวดเร็ว

เรียกใช้จากรากของ **แอปพลิเคชัน azd ที่เริ่มต้นใช้งานแล้ว**, ไม่ใช่จากที่เก็บโค้ดของหลักสูตร ใช้ชื่อสภาพแวดล้อมที่ยังไม่ได้ใช้งาน หากชื่อเหล่านี้มีอยู่แล้ว

```bash
# Create multiple environments
azd env new dev
azd env new staging
azd env new prod

# Switch environments
azd env select prod

# Set environment variables
azd env set AZURE_LOCATION eastus
azd env set SKU_NAME P1v3

# View configuration
azd env get-values
```

`SKU_NAME` เป็นเพียงตัวอย่างประกอบ โดยจะส่งผลต่อโครงสร้างพื้นฐานก็ต่อเมื่อเทมเพลตของคุณนำไปใช้โดยตรงเท่านั้น ค่า `azd env set` ทั่วไปจะถูกบันทึกไว้ในเครื่องเป็นข้อความธรรมดา จึงไม่ใช่ที่จัดเก็บข้อมูลลับที่ปลอดภัย

---

## 🔧 ลำดับชั้นการกำหนดค่า

แยกส่วนกำหนดค่าสามประเภทออกจากกัน ได้แก่ การตั้งค่ากำหนดลักษณะส่วนกลาง (`azd config`), โครงสร้างโปรเจกต์ (`azure.yaml`), และค่าต่อสภาพแวดล้อม (`azd env`). แฟล็กจะแทนที่เฉพาะการตั้งค่าที่รองรับเท่านั้น ไม่มีการนำตัวแปรสภาพแวดล้อมใดๆ มาใช้แทนค่าแบบครอบคลุมทั้งหมดใน `azure.yaml` หรือ Bicep

---

## 🔐 แนวทางปฏิบัติที่ดีที่สุดด้านความปลอดภัย

```bash
# Runtime managed identity must be enabled in infrastructure and granted RBAC.
# To authenticate azd itself on an Azure host with an assigned identity:
# azd auth login --managed-identity

# Check AZD authentication status
azd auth login --check-status

# Optional: verify Azure CLI context if you plan to run az commands
az account show

# Re-authenticate if needed
azd auth login

# Optional: refresh Azure CLI authentication for az commands
az login
```

---

## 🔗 การนำทาง

| ทิศทาง | บท |
|-----------|---------|
| **ก่อนหน้า** | [บทที่ 2: การพัฒนาด้วย AI](../chapter-02-ai-development/README.md) |
| **ถัดไป** | [บทที่ 4: โครงสร้างพื้นฐาน](../chapter-04-infrastructure/README.md) |

---

## 📖 แหล่งข้อมูลที่เกี่ยวข้อง

- [การตรวจสอบก่อนนำไปใช้งาน](../chapter-06-pre-deployment/README.md)
- [การแก้ไขปัญหา](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->