# AZD สำหรับผู้เริ่มต้น: เส้นทางการเรียนรู้แบบมีโครงสร้าง

![AZD สำหรับผู้เริ่มต้น](../../translated_images/th/azdbeginners.5527441dd9f74068.webp) 

[![ผู้เฝ้าดู GitHub](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![Fork บน GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![ดาวบน GitHub](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### คำแปลอัตโนมัติ (อัปเดตอยู่เสมอ)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[อาหรับ](../ar/README.md) | [เบงกาลี](../bn/README.md) | [บัลแกเรีย](../bg/README.md) | [พม่า (เมียนมาร์)](../my/README.md) | [จีน (ตัวย่อ)](../zh-CN/README.md) | [จีน (ตัวเต็ม ฮ่องกง)](../zh-HK/README.md) | [จีน (ตัวเต็ม มาเก๊า)](../zh-MO/README.md) | [จีน (ตัวเต็ม ไต้หวัน)](../zh-TW/README.md) | [โครเอเชีย](../hr/README.md) | [เช็ก](../cs/README.md) | [เดนมาร์ก](../da/README.md) | [ดัตช์](../nl/README.md) | [เอสโตเนีย](../et/README.md) | [ฟินแลนด์](../fi/README.md) | [ฝรั่งเศส](../fr/README.md) | [เยอรมัน](../de/README.md) | [กรีก](../el/README.md) | [ฮิบรู](../he/README.md) | [ฮินดี](../hi/README.md) | [ฮังการี](../hu/README.md) | [อินโดนีเซีย](../id/README.md) | [อิตาลี](../it/README.md) | [ญี่ปุ่น](../ja/README.md) | [กันนาดา](../kn/README.md) | [เขมร](../km/README.md) | [เกาหลี](../ko/README.md) | [ลิทัวเนีย](../lt/README.md) | [มาเลย์](../ms/README.md) | [มาลายาลัม](../ml/README.md) | [มราฐี](../mr/README.md) | [เนปาล](../ne/README.md) | [ไนจีเรียนพิดจิน](../pcm/README.md) | [นอร์เวย์](../no/README.md) | [เปอร์เซีย (ฟาร์ซี)](../fa/README.md) | [โปแลนด์](../pl/README.md) | [โปรตุเกส (บราซิล)](../pt-BR/README.md) | [โปรตุเกส (โปรตุเกส)](../pt-PT/README.md) | [ปัญจาบี (กุรมุขี)](../pa/README.md) | [โรมาเนีย](../ro/README.md) | [รัสเซีย](../ru/README.md) | [เซอร์เบีย (ซีริลลิก)](../sr/README.md) | [สโลวัก](../sk/README.md) | [สโลวีเนีย](../sl/README.md) | [สเปน](../es/README.md) | [สวาฮีลี](../sw/README.md) | [สวีเดน](../sv/README.md) | [ตากาล็อก (ฟิลิปปินส์)](../tl/README.md) | [ทมิฬ](../ta/README.md) | [เตลูกู](../te/README.md) | [ไทย](./README.md) | [ตุรกี](../tr/README.md) | [ยูเครน](../uk/README.md) | [อูรดู](../ur/README.md) | [เวียดนาม](../vi/README.md)

> **ต้องการโคลนไว้ในเครื่องหรือไม่?**
>
> ที่เก็บนี้มีคำแปลมากกว่า 50 ภาษา ซึ่งทำให้ขนาดดาวน์โหลดเพิ่มขึ้นอย่างมาก หากต้องการโคลนโดยไม่รวมคำแปล ให้ใช้ sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> วิธีนี้จะได้ทุกสิ่งที่จำเป็นสำหรับการเรียนจบหลักสูตร โดยดาวน์โหลดได้เร็วขึ้นมาก
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 ข่าวใหม่วันนี้เกี่ยวกับ azd

> 📌 **อัปเดต Foundry GA (2026-11-09):** **`microsoft.foundry` รุ่น 1.0 พร้อมใช้งานทั่วไปแล้ว** โดยประกาศเมื่อวันที่ [5 พฤศจิกายน 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/) ใช้ **`azd >= 1.37.0`** และติดตั้งด้วย `azd ext install microsoft.foundry` ดูขั้นตอนใน [คู่มือแนะนำการใช้งานโฮสต์เอเจนต์](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) สำหรับการตั้งค่า การทดสอบในเครื่อง และการปรับใช้ การอัปเดตนี้อ้างอิงจากแนวทางที่เผยแพร่แล้ว ไม่ใช่การปรับใช้ Azure แบบสด การที่บันเดิลพร้อมใช้งานทั่วไปไม่ได้หมายความว่าฟีเจอร์เสริม ส่วนขยาย หรือ SDK ทุกตัวจะพร้อมใช้งานทั่วไปด้วย

Azure Developer CLI รองรับแอปพลิเคชันหลายประเภท รวมถึงเว็บแอป API และเอเจนต์ AI ผ่านโฮสต์ เทมเพลต และส่วนขยายที่รองรับ

นี่คือสิ่งที่หมายถึงสำหรับคุณ:

- **บันเดิลสำหรับการพัฒนา Foundry ที่พร้อมใช้งานทั่วไป** `microsoft.foundry` ติดตั้งส่วนขยายหลักเจ็ดรายการ ซึ่งรวมถึง agents, projects และ Agent Inspector โค้ดของเอเจนต์และการตั้งค่าการปรับใช้จะอยู่รวมกันใน `azure.yaml`
- **ทดสอบในเครื่อง แล้วจึงปรับใช้โค้ดของคุณ** ใช้ `azd ai agent init --deploy-mode code`, `azd provision` และ `azd ai agent run` เพื่อตรวจสอบคำขอและการตอบกลับในเครื่อง จากนั้นใช้ `azd deploy` เพื่อสร้างจากระยะไกลใน Foundry โดยไม่ต้องสร้างคอนเทนเนอร์ในเครื่อง
- **วัดคุณภาพแยกต่างหาก** ติดตั้ง **`azure.ai.evaluations`** สำหรับ `azd ai eval generate`, `init` และ `run start` ซึ่งไม่ได้รวมอยู่ในบันเดิล เก็บชุดข้อมูลและเกณฑ์ประเมินที่ผ่านการตรวจทานไว้กับโค้ดของคุณ สำหรับโปรเจกต์เก่า ให้ทำตาม [คู่มือการย้ายข้อมูลสำหรับการประเมินและการเพิ่มประสิทธิภาพ](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks)
- **นำการกำหนดค่าไปใช้ซ้ำใน CI/CD** หลังจาก `azd up` สำเร็จแล้ว ให้กำหนดค่าไปป์ไลน์ด้วย `azd pipeline config` ติดตั้งบันเดิลบน runner และเก็บการตั้งค่าการตรวจสอบสิทธิ์และสภาพแวดล้อมที่สร้างขึ้นไว้
- **พื้นฐานที่ราบรื่นขึ้นในแต่ละวัน** รุ่นล่าสุดทำให้ `azd init` ทำงานซ้ำได้โดยไม่เกิดปัญหา (ปลอดภัยเมื่อต้องเรียกใช้อีกครั้ง) ทำให้ `azd auth login` ล้างโทเค็นที่หมดอายุโดยอัตโนมัติ และเพิ่มข้อความแจ้งการตั้งค่าแบบเข้าใจง่ายสำหรับการเรียกใช้ `azd tool` ครั้งแรก
- **เวิร์กโฟลว์หลักยังคงเหมือนเดิม** ไม่ว่าคุณจะปรับใช้แอป todo, ไมโครเซอร์วิส หรือโซลูชัน AI แบบหลายเอเจนต์ คำสั่งก็เหมือนกัน

> **หมายเหตุสำหรับผู้ใช้ Aspire:** ขณะนี้ Microsoft เรียกผลิตภัณฑ์นี้สั้น ๆ ว่า **Aspire** (เดิมคือ ".NET Aspire") การรองรับ Aspire ของ azd ยังคงเหมือนเดิม มีเพียงการเปลี่ยนชื่อเท่านั้น

หากคุณเคยใช้ azd มาก่อน การรองรับ AI ก็เป็นส่วนขยายที่เป็นธรรมชาติ ไม่ใช่เครื่องมือแยกต่างหากหรือหลักสูตรขั้นสูง หากคุณเพิ่งเริ่มต้น คุณจะได้เรียนรู้เวิร์กโฟลว์เดียวที่ใช้ได้กับทุกอย่าง

---

## 🚀 Azure Developer CLI (azd) คืออะไร?

**Azure Developer CLI (azd)** เป็นเครื่องมือบรรทัดคำสั่งที่ใช้งานง่ายสำหรับนักพัฒนา ช่วยให้การปรับใช้แอปพลิเคชันไปยัง Azure เป็นเรื่องง่าย แทนที่จะสร้างและเชื่อมต่อทรัพยากร Azure หลายสิบรายการด้วยตนเอง คุณสามารถปรับใช้แอปพลิเคชันทั้งชุดได้ด้วยคำสั่งเดียว

### ความมหัศจรรย์ของ `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

เทมเพลตจะจัดเตรียมแอปพลิเคชันและการกำหนดค่าโครงสร้างพื้นฐานให้ การปรับใช้ให้สำเร็จยังคงต้องอาศัยบริการ/โมเดลที่รองรับ โควตาและสิทธิ์ที่เพียงพอ อินพุตที่ถูกต้อง และการตรวจสอบแอปพลิเคชันที่ปรับใช้แล้ว `azd up` ไม่ได้ทำให้เทมเพลตมีความปลอดภัย เป็นไปตามข้อกำหนด หรือพร้อมใช้งานจริงโดยอัตโนมัติ

---

## ❓ Azure Developer CLI กับ Azure CLI: แตกต่างกันอย่างไร?

นี่เป็นคำถามที่ผู้เริ่มต้นถามบ่อยที่สุด คำตอบง่าย ๆ คือ:

| ฟีเจอร์ | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **วัตถุประสงค์** | จัดการทรัพยากร Azure แต่ละรายการ | ปรับใช้แอปพลิเคชันทั้งชุด |
| **แนวคิดหลัก** | เน้นโครงสร้างพื้นฐาน | เน้นแอปพลิเคชัน |
| **ตัวอย่าง** | `az webapp create --name myapp...` | `azd up` |
| **ความยากในการเรียนรู้** | ต้องรู้จักบริการ Azure | แค่รู้จักแอปของคุณ |
| **เหมาะที่สุดสำหรับ** | DevOps, โครงสร้างพื้นฐาน | นักพัฒนา, การสร้างต้นแบบ |

### อุปมาแบบง่าย ๆ

- **Azure CLI** เปรียบเสมือนการมีเครื่องมือสร้างบ้านครบชุด ทั้งค้อน เลื่อย และตะปู คุณสร้างอะไรก็ได้ แต่ต้องรู้เรื่องการก่อสร้าง
- **Azure Developer CLI** เปรียบเสมือนการจ้างผู้รับเหมา คุณบอกสิ่งที่ต้องการ แล้วพวกเขาจัดการสร้างให้

### ควรใช้แต่ละตัวเมื่อใด

| สถานการณ์ | ใช้สิ่งนี้ |
|----------|----------|
| "ฉันต้องการปรับใช้เว็บแอปอย่างรวดเร็ว" | `azd up` |
| "ฉันต้องการสร้างแค่บัญชีที่เก็บข้อมูล" | `az storage account create` |
| "ฉันกำลังสร้างแอปพลิเคชัน AI แบบครบวงจร" | `azd init --template azure-search-openai-demo` |
| "ฉันต้องการแก้ไขข้อบกพร่องของทรัพยากร Azure รายการหนึ่ง" | `az resource show` |
| "ฉันต้องการปรับใช้กับสภาพแวดล้อมใช้งานจริงที่กำหนดค่าไว้" | ตรวจสอบการกำหนดค่า การเข้าถึง ค่าใช้จ่าย และเงื่อนไขด้านการปฏิบัติงานก่อน `azd up --environment production` |

### ใช้ร่วมกันได้!

AZD และ Azure CLI มีการตรวจสอบสิทธิ์และการกำหนดค่าแยกจากกัน ใช้ `azd auth login` สำหรับ AZD และใช้ `az login` เมื่อ hook หรือคำสั่งวินิจฉัยต้องใช้ Azure CLI โดยเฉพาะ คุณสามารถใช้ทั้งสองอย่างได้:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 ค้นหาเทมเพลตใน Awesome AZD

อย่าเริ่มต้นจากศูนย์! **Awesome AZD** คือแหล่งรวมเทมเพลตพร้อมปรับใช้จากชุมชน:

| แหล่งข้อมูล | คำอธิบาย |
|----------|-------------|
| 🔗 [**แกลเลอรี Awesome AZD**](https://azure.github.io/awesome-azd/) | เรียกดูเทมเพลตกว่า 200 รายการ พร้อมปรับใช้ได้ด้วยคลิกเดียว |
| 🔗 [**ส่งเทมเพลต**](https://github.com/Azure/awesome-azd/issues) | ร่วมแบ่งปันเทมเพลตของคุณกับชุมชน |
| 🔗 [**ที่เก็บ GitHub**](https://github.com/Azure/awesome-azd) | กดดาวและสำรวจซอร์สโค้ด |

### เทมเพลต AI ยอดนิยมจาก Awesome AZD

เลือกเทมเพลตหนึ่งรายการในไดเรกทอรีว่างของตัวเอง คำสั่งด้านล่างเป็นตัวเลือกให้เลือกใช้ เครื่องหมาย `.` ที่ต่อท้ายจะเริ่มต้นไดเรกทอรีนั้น

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 เริ่มต้นใช้งานใน 3 ขั้นตอน

ก่อนเริ่มต้น ตรวจสอบให้แน่ใจว่าเครื่องของคุณพร้อมสำหรับเทมเพลตที่ต้องการปรับใช้:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

หากการตรวจสอบข้อใดที่จำเป็นไม่ผ่าน ให้แก้ไขก่อนแล้วจึงดำเนินการเริ่มต้นใช้งานอย่างรวดเร็วต่อ

### ขั้นตอนที่ 1: ติดตั้ง AZD (2 นาที)

**Windows:**
```powershell
winget install microsoft.azd
```

**macOS:**
```bash
brew tap azure/azd && brew install azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

### ขั้นตอนที่ 2: ตรวจสอบสิทธิ์สำหรับ AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

หากไม่แน่ใจว่าต้องใช้ตัวเลือกใด ให้ทำตามขั้นตอนการตั้งค่าทั้งหมดใน [การติดตั้งและการตั้งค่า](docs/chapter-01-foundation/installation.md#authentication-setup)

### ขั้นตอนที่ 3: ปรับใช้แอปแรกของคุณ

```bash
# Initialize from a template
azd init --template todo-nodejs-mongo .

# Deploy to Azure (creates everything!)
azd up
```

**🎉 เพียงเท่านี้!** แอปของคุณพร้อมใช้งานบน Azure แล้ว

### ล้างทรัพยากร (อย่าลืม!)

```bash
# Remove all resources when done experimenting
azd down --force --purge
```

---

## 📚 วิธีใช้หลักสูตรนี้

หลักสูตรนี้ออกแบบมาเพื่อ **การเรียนรู้แบบค่อยเป็นค่อยไป** — เริ่มจากจุดที่คุณรู้สึกมั่นใจ แล้วพัฒนาต่อไป:

| ประสบการณ์ของคุณ | เริ่มที่นี่ |
|-----------------|------------|
| **เพิ่งเริ่มใช้ Azure** | [บทที่ 1: พื้นฐาน](#-chapter-1-foundation--quick-start) |
| **รู้จัก Azure แต่เพิ่งเริ่มใช้ AZD** | [บทที่ 1: พื้นฐาน](#-chapter-1-foundation--quick-start) |
| **ต้องการปรับใช้แอป AI** | [บทที่ 2: การพัฒนาโดยเน้น AI](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **ต้องการฝึกปฏิบัติจริง** | [🎓 เวิร์กช็อปแบบโต้ตอบ](workshop/README.md) - ห้องปฏิบัติการแนะนำ 3-4 ชั่วโมง |
| **ต้องการรูปแบบสำหรับระบบใช้งานจริง** | [บทที่ 8: ระบบใช้งานจริงและองค์กร](#-chapter-8-production--enterprise-patterns) |

### ตั้งค่าอย่างรวดเร็ว

1. **Fork ที่เก็บนี้**: [![Fork บน GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **โคลนที่เก็บ**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **ขอความช่วยเหลือ**: [ชุมชน Azure Discord](https://discord.com/invite/ByRwuEEgH4)

> **ต้องการโคลนไว้ในเครื่องหรือไม่?**

> คลังเก็บนี้มีคำแปลมากกว่า 50 ภาษา ซึ่งเพิ่มขนาดการดาวน์โหลดอย่างมาก หากต้องการโคลนโดยไม่รวมคำแปล ให้ใช้ sparse checkout:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> วิธีนี้จะช่วยให้คุณได้ทุกอย่างที่จำเป็นสำหรับการเรียนให้จบหลักสูตร พร้อมดาวน์โหลดได้เร็วขึ้นมาก


## ภาพรวมหลักสูตร

เรียนรู้ Azure Developer CLI (azd) ให้เชี่ยวชาญผ่านบทเรียนที่มีโครงสร้างและออกแบบมาเพื่อการเรียนรู้อย่างต่อเนื่อง **เน้นเป็นพิเศษที่การปรับใช้แอปพลิเคชัน AI ด้วยการผสานรวม Microsoft Foundry**

### เหตุใดหลักสูตรนี้จึงจำเป็นสำหรับนักพัฒนายุคใหม่

นักพัฒนาที่ปรับใช้งาน AI มักต้องการคำแนะนำเกี่ยวกับ:
- สถาปัตยกรรม AI ที่ซับซ้อนและประกอบด้วยบริการหลายรายการ
- แนวทางปฏิบัติที่ดีที่สุดในการปรับใช้ AI สำหรับใช้งานจริง  
- การผสานรวมและการกำหนดค่าบริการ Azure AI
- การปรับต้นทุนให้เหมาะสมสำหรับงาน AI
- การแก้ไขปัญหาการปรับใช้ที่เกี่ยวข้องกับ AI โดยเฉพาะ

### วัตถุประสงค์การเรียนรู้

เมื่อเรียนจบหลักสูตรที่มีโครงสร้างนี้ คุณจะสามารถ:
- **เชี่ยวชาญพื้นฐาน AZD**: แนวคิดหลัก การติดตั้ง และการกำหนดค่า
- **ปรับใช้แอปพลิเคชัน AI**: ใช้ AZD ร่วมกับบริการ Microsoft Foundry
- **นำโครงสร้างพื้นฐานเป็นโค้ดมาใช้**: จัดการทรัพยากร Azure ด้วยเทมเพลต Bicep
- **แก้ไขปัญหาการปรับใช้**: แก้ไขปัญหาทั่วไปและดีบักข้อผิดพลาด
- **ปรับให้เหมาะสมสำหรับใช้งานจริง**: ความปลอดภัย การปรับขนาด การตรวจสอบ และการจัดการต้นทุน
- **สร้างโซลูชันแบบหลายเอเจนต์**: ปรับใช้สถาปัตยกรรม AI ที่ซับซ้อน

## ก่อนเริ่มต้น: บัญชี การเข้าถึง และข้อสมมติ

ก่อนเริ่มบทที่ 1 โปรดตรวจสอบว่าคุณเตรียมสิ่งต่อไปนี้ไว้แล้ว ขั้นตอนการติดตั้งในภายหลังของคู่มือนี้จะถือว่าคุณจัดการพื้นฐานเหล่านี้เรียบร้อยแล้ว

- **การสมัครใช้งาน Azure**: คุณสามารถใช้การสมัครใช้งานที่มีอยู่จากที่ทำงานหรือบัญชีส่วนตัว หรือสร้าง [รุ่นทดลองใช้ฟรี](https://aka.ms/azurefreetrial) เพื่อเริ่มต้น
- **สิทธิ์ในการสร้างทรัพยากร Azure**: สำหรับแบบฝึกหัดส่วนใหญ่ คุณควรมีสิทธิ์ระดับ **Contributor** เป็นอย่างน้อยในการสมัครใช้งานหรือกลุ่มทรัพยากรเป้าหมาย บางบทอาจกำหนดให้คุณสร้างกลุ่มทรัพยากร ข้อมูลประจำตัวที่มีการจัดการ และการกำหนด RBAC ได้ด้วย
- [**บัญชี GitHub**](https://github.com): มีประโยชน์สำหรับการแยกสำเนาคลังเก็บ การติดตามการเปลี่ยนแปลงของคุณเอง และการใช้ GitHub Codespaces สำหรับเวิร์กชอป
- **ข้อกำหนดเบื้องต้นของรันไทม์เทมเพลต**: เทมเพลตบางรายการต้องใช้เครื่องมือในเครื่อง เช่น Node.js, Python, Java หรือ Docker เรียกใช้ตัวตรวจสอบการตั้งค่าก่อนเริ่ม เพื่อให้ทราบถึงเครื่องมือที่ขาดหายไปตั้งแต่เนิ่นๆ
- **ความคุ้นเคยพื้นฐานกับเทอร์มินัล**: คุณไม่จำเป็นต้องเป็นผู้เชี่ยวชาญ แต่ควรใช้งานคำสั่งอย่าง `git clone`, `azd auth login` และ `azd up` ได้อย่างคล่องแคล่ว

> **ใช้งานการสมัครใช้งานระดับองค์กรอยู่หรือไม่?**
> หากผู้ดูแลระบบจัดการสภาพแวดล้อม Azure ของคุณ โปรดยืนยันล่วงหน้าว่าคุณสามารถปรับใช้ทรัพยากรในการสมัครใช้งานหรือกลุ่มทรัพยากรที่วางแผนจะใช้ได้ หากทำไม่ได้ ให้ขอการสมัครใช้งานแบบแซนด์บ็อกซ์หรือสิทธิ์ Contributor ก่อนเริ่ม

> **เพิ่งเริ่มใช้ Azure หรือไม่?**
> เริ่มด้วยรุ่นทดลองใช้ Azure หรือการสมัครใช้งานแบบจ่ายตามการใช้งานของคุณเองที่ https://aka.ms/azurefreetrial เพื่อให้ทำแบบฝึกหัดได้ตั้งแต่ต้นจนจบโดยไม่ต้องรอการอนุมัติระดับผู้เช่า

## 🗺️ แผนผังหลักสูตร: นำทางอย่างรวดเร็วตามบท

แต่ละบทมี README เฉพาะพร้อมวัตถุประสงค์การเรียนรู้ วิธีเริ่มต้นอย่างรวดเร็ว และแบบฝึกหัด:

| บท | หัวข้อ | บทเรียน | ระยะเวลา | ความซับซ้อน |
|---------|-------|---------|----------|------------|
| **[บท 1: พื้นฐาน](docs/chapter-01-foundation/README.md)** | เริ่มต้นใช้งาน | [พื้นฐาน AZD](docs/chapter-01-foundation/azd-basics.md) &#124; [การติดตั้ง](docs/chapter-01-foundation/installation.md) &#124; [โปรเจกต์แรก](docs/chapter-01-foundation/first-project.md) | 30-45 นาที | ⭐ |
| **[บท 2: การพัฒนา AI](docs/chapter-02-ai-development/README.md)** | แอปที่เน้น AI เป็นหลัก | [การผสานรวม Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [เอเจนต์ AI](docs/chapter-02-ai-development/agents.md) &#124; [การปรับใช้โมเดล](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [เวิร์กชอป](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1-2 ชม. | ⭐⭐ |
| **[บท 3: การกำหนดค่า](docs/chapter-03-configuration/README.md)** | การรับรองความถูกต้องและความปลอดภัย | [การกำหนดค่า](docs/chapter-03-configuration/configuration.md) &#124; [การรับรองความถูกต้องและความปลอดภัย](docs/chapter-03-configuration/authsecurity.md) | 45-60 นาที | ⭐⭐ |
| **[บท 4: โครงสร้างพื้นฐาน](docs/chapter-04-infrastructure/README.md)** | IaC และการปรับใช้ | [คู่มือการปรับใช้](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [การเตรียมใช้งาน](docs/chapter-04-infrastructure/provisioning.md) | 1-1.5 ชม. | ⭐⭐⭐ |
| **[บท 5: หลายเอเจนต์](docs/chapter-05-multi-agent/README.md)** | โซลูชันเอเจนต์ AI | [สถานการณ์ค้าปลีก](examples/retail-scenario.md) &#124; [รูปแบบการประสานงาน](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2-3 ชม. | ⭐⭐⭐⭐ |
| **[บท 6: ก่อนการปรับใช้](docs/chapter-06-pre-deployment/README.md)** | การวางแผนและการตรวจสอบ | [การตรวจสอบก่อนเริ่ม](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [การวางแผนความจุ](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [การเลือก SKU](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 ชม. | ⭐⭐ |
| **[บท 7: การแก้ไขปัญหา](docs/chapter-07-troubleshooting/README.md)** | ดีบักและแก้ไข | [ปัญหาทั่วไป](docs/chapter-07-troubleshooting/common-issues.md) &#124; [การดีบัก](docs/chapter-07-troubleshooting/debugging.md) &#124; [ปัญหา AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1-1.5 ชม. | ⭐⭐ |
| **[บท 8: ใช้งานจริง](docs/chapter-08-production/README.md)** | รูปแบบสำหรับองค์กร | [แนวปฏิบัติสำหรับใช้งานจริง](docs/chapter-08-production/production-ai-practices.md) | 2-3 ชม. | ⭐⭐⭐⭐ |
| **[🎓 เวิร์กชอป](workshop/README.md)** | ห้องปฏิบัติการลงมือทำ | [บทนำ](workshop/docs/instructions/0-Introduction.md) &#124; [การเลือก](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [การตรวจสอบ](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [การแยกส่วน](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [การกำหนดค่า](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [การปรับแต่ง](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [การรื้อถอน](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [สรุป](workshop/docs/instructions/7-Wrap-up.md) | 3-4 ชม. | ⭐⭐ |

**ระยะเวลารวมของหลักสูตร:** ~10-14 ชั่วโมง | **พัฒนาทักษะจาก:** ผู้เริ่มต้น → พร้อมใช้งานจริง

---

## 📚 บทเรียน

*เลือกเส้นทางการเรียนรู้ตามระดับประสบการณ์และเป้าหมายของคุณ*

### 🚀 บทที่ 1: พื้นฐานและเริ่มต้นอย่างรวดเร็ว
**ข้อกำหนดเบื้องต้น**: การสมัครใช้งาน Azure ความรู้พื้นฐานเกี่ยวกับบรรทัดคำสั่ง  
**ระยะเวลา**: 30-45 นาที  
**ความซับซ้อน**: ⭐

#### สิ่งที่คุณจะได้เรียนรู้
- ทำความเข้าใจพื้นฐานของ Azure Developer CLI
- ติดตั้ง AZD บนแพลตฟอร์มของคุณ
- การปรับใช้ครั้งแรกที่สำเร็จ

#### แหล่งเรียนรู้
- **🎯 เริ่มที่นี่**: [Azure Developer CLI คืออะไร?](#-what-is-azure-developer-cli-azd)
- **📖 ทฤษฎี**: [พื้นฐาน AZD](docs/chapter-01-foundation/azd-basics.md) - แนวคิดหลักและคำศัพท์
- **⚙️ การตั้งค่า**: [การติดตั้งและการตั้งค่า](docs/chapter-01-foundation/installation.md) - คู่มือตามแพลตฟอร์ม
- **🛠️ ลงมือทำ**: [โปรเจกต์แรกของคุณ](docs/chapter-01-foundation/first-project.md) - บทแนะนำทีละขั้นตอน
- **📋 ข้อมูลอ้างอิงด่วน**: [สรุปคำสั่ง](resources/cheat-sheet.md)

#### แบบฝึกหัดภาคปฏิบัติ
```bash
# Quick installation check
azd version

# Deploy your first application
azd init --template todo-nodejs-mongo .
azd up
```

**💡 ผลลัพธ์ของบท**: ปรับใช้เว็บแอปพลิเคชันอย่างง่ายไปยัง Azure โดยใช้ AZD ได้สำเร็จ

**✅ การตรวจสอบความสำเร็จ:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd init --template todo-nodejs-mongo  # Initializes project
azd up                  # Deploys to Azure
azd show                # Displays running app URL
# Application opens in browser and works
azd down --force --purge  # Cleans up resources
```

**📊 เวลาที่ใช้:** 30-45 นาที  
**📈 ระดับทักษะหลังเรียน:** สามารถปรับใช้แอปพลิเคชันพื้นฐานได้ด้วยตนเอง

---

### 🤖 บทที่ 2: การพัฒนาที่เน้น AI เป็นหลัก (แนะนำสำหรับนักพัฒนา AI)
**ข้อกำหนดเบื้องต้น**: เรียนบทที่ 1 จบแล้ว  
**ระยะเวลา**: 1-2 ชั่วโมง  
**ความซับซ้อน**: ⭐⭐

#### สิ่งที่คุณจะได้เรียนรู้
- การผสานรวม Microsoft Foundry กับ AZD
- การปรับใช้แอปพลิเคชันที่ขับเคลื่อนด้วย AI
- ทำความเข้าใจการกำหนดค่าบริการ AI

#### แหล่งเรียนรู้
- **🎯 เริ่มที่นี่**: [การผสานรวม Microsoft Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 เอเจนต์ AI**: [คู่มือเอเจนต์ AI](docs/chapter-02-ai-development/agents.md) - ปรับใช้เอเจนต์อัจฉริยะด้วย AZD
- **📖 รูปแบบ**: [การปรับใช้โมเดล AI](docs/chapter-02-ai-development/ai-model-deployment.md) - ปรับใช้และจัดการโมเดล AI
- **🛠️ เวิร์กชอป**: [ห้องปฏิบัติการเวิร์กชอป AI](docs/chapter-02-ai-development/ai-workshop-lab.md) - เตรียมโซลูชัน AI ของคุณให้พร้อมใช้งานกับ AZD
- **🎥 คู่มือแบบโต้ตอบ**: [เอกสารเวิร์กชอป](workshop/README.md) - เรียนรู้ผ่านเบราว์เซอร์ด้วย MkDocs * สภาพแวดล้อม DevContainer
- **📋 เทมเพลต**: [เทมเพลต Microsoft Foundry](#featured-microsoft-foundry-templates)
- **📝 ตัวอย่าง**: [ตัวอย่างการปรับใช้ AZD](examples/README.md)

#### แบบฝึกหัดภาคปฏิบัติ
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 ผลลัพธ์ของบท**: ปรับใช้และกำหนดค่าแอปพลิเคชันแชตที่ขับเคลื่อนด้วย AI ซึ่งมีความสามารถ RAG

**✅ การตรวจสอบความสำเร็จ:**
```bash
# After Chapter 2, you should be able to:
azd init --template azure-search-openai-demo .
azd up
# Test the AI chat interface
# Ask questions and get AI-powered responses with sources
# Verify search integration works
azd monitor  # Check Application Insights shows telemetry
azd down --force --purge
```

**📊 เวลาที่ใช้:** 1-2 ชั่วโมง  
**📈 ระดับทักษะหลังเรียน:** สามารถปรับใช้แอปพลิเคชันการเรียนรู้ AI และระบุข้อกำหนดเพิ่มเติมเพื่อเตรียมความพร้อมสำหรับการใช้งานจริงได้
**💰 ความเข้าใจเรื่องต้นทุน:** เข้าใจต้นทุนการพัฒนา $80-150/เดือน และต้นทุนสำหรับใช้งานจริง $300-3500/เดือน

#### 💰 ข้อควรพิจารณาด้านต้นทุนสำหรับการปรับใช้ AI

**สภาพแวดล้อมการพัฒนา (ประมาณ $80-150/เดือน):**
- โมเดล Microsoft Foundry (จ่ายตามการใช้งาน): $0-50/เดือน (ขึ้นอยู่กับปริมาณโทเค็นที่ใช้)
- AI Search (ระดับ Basic): $75/เดือน
- Container Apps (แบบ Consumption): $0-20/เดือน
- พื้นที่จัดเก็บข้อมูล (Standard): $1-5/เดือน

**สภาพแวดล้อมสำหรับใช้งานจริง (ประมาณ $300-3,500+/เดือน):**
- โมเดล Microsoft Foundry (PTU เพื่อประสิทธิภาพที่สม่ำเสมอ): $3,000+/เดือน หรือจ่ายตามการใช้งานเมื่อมีปริมาณสูง
- AI Search (ระดับ Standard): $250/เดือน
- Container Apps (แบบ Dedicated): $50-100/เดือน
- Application Insights: $5-50/เดือน
- พื้นที่จัดเก็บข้อมูล (Premium): $10-50/เดือน

**💡 เคล็ดลับการปรับต้นทุนให้เหมาะสม:**
- ตรวจสอบราคาการอนุมานของโมเดลและเครดิตเฉพาะบัญชี Azure OpenAI ไม่ได้รวมสิทธิ์ใช้งานฟรี 50,000 โทเค็นต่อเดือนแบบเดียวกันสำหรับทุกบัญชี
- เรียกใช้ `azd down` เพื่อลบทรัพยากรเมื่อไม่จำเป็นต้องใช้แล้ว หลังจากตรวจสอบสภาพแวดล้อมที่เลือก
- เริ่มด้วยการเรียกเก็บเงินตามการใช้งาน แล้วอัปเกรดเป็น PTU เฉพาะสำหรับใช้งานจริงเท่านั้น
- ใช้ `azd provision --preview` เพื่อตรวจสอบโครงสร้างพื้นฐานที่วางแผนไว้ จากนั้นประเมินราคาทรัพยากรที่ได้ด้วย Azure Pricing Calculator
- เปิดใช้การปรับขนาดอัตโนมัติ: จ่ายเฉพาะการใช้งานจริง

**การตรวจสอบต้นทุน:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ บทที่ 3: การกำหนดค่าและการรับรองความถูกต้อง
**ข้อกำหนดเบื้องต้น**: เรียนบทที่ 1 จบแล้ว  
**ระยะเวลา**: 45-60 นาที  
**ความซับซ้อน**: ⭐⭐

#### สิ่งที่คุณจะได้เรียนรู้
- การกำหนดค่าและการจัดการสภาพแวดล้อม
- แนวทางปฏิบัติที่ดีที่สุดด้านการรับรองความถูกต้องและความปลอดภัย
- การตั้งชื่อและการจัดระเบียบทรัพยากร

#### แหล่งเรียนรู้
- **📖 การกำหนดค่า**: [คู่มือการกำหนดค่า](docs/chapter-03-configuration/configuration.md) - การตั้งค่าสภาพแวดล้อม
- **🔐 ความปลอดภัย**: [รูปแบบการรับรองความถูกต้องและข้อมูลประจำตัวที่มีการจัดการ](docs/chapter-03-configuration/authsecurity.md) - รูปแบบการรับรองความถูกต้อง
- **📝 ตัวอย่าง**: [ตัวอย่างแอปฐานข้อมูล](examples/database-app/README.md) - ตัวอย่างฐานข้อมูล AZD

#### แบบฝึกหัดภาคปฏิบัติ
- กำหนดค่าสภาพแวดล้อมหลายรายการ (dev, staging, prod)
- ตั้งค่าการรับรองความถูกต้องด้วยข้อมูลประจำตัวที่มีการจัดการ
- นำการกำหนดค่าเฉพาะสภาพแวดล้อมมาใช้

**💡 ผลลัพธ์ของบท**: จัดการสภาพแวดล้อมหลายรายการด้วยการรับรองความถูกต้องและความปลอดภัยที่เหมาะสม

---

### 🏗️ บทที่ 4: โครงสร้างพื้นฐานเป็นโค้ดและการปรับใช้
**ข้อกำหนดเบื้องต้น**: เรียนบทที่ 1-3 จบแล้ว  
**ระยะเวลา**: 1-1.5 ชั่วโมง  
**ความซับซ้อน**: ⭐⭐⭐

#### สิ่งที่คุณจะได้เรียนรู้
- รูปแบบการปรับใช้ขั้นสูง
- โครงสร้างพื้นฐานเป็นโค้ดด้วย Bicep
- กลยุทธ์การเตรียมใช้งานทรัพยากร

#### แหล่งเรียนรู้
- **📖 การปรับใช้**: [คู่มือการปรับใช้](docs/chapter-04-infrastructure/deployment-guide.md) - เวิร์กโฟลว์ทั้งหมด
- **🏗️ การเตรียมใช้งาน**: [การเตรียมใช้งานทรัพยากร](docs/chapter-04-infrastructure/provisioning.md) - การจัดการทรัพยากร Azure
- **📝 ตัวอย่าง**: [ตัวอย่าง Container App](../../examples/container-app) - การปรับใช้แอปพลิเคชันแบบคอนเทนเนอร์

#### แบบฝึกหัดภาคปฏิบัติ
- สร้างเทมเพลต Bicep แบบกำหนดเอง
- ปรับใช้แอปพลิเคชันที่ประกอบด้วยบริการหลายรายการ
- นำกลยุทธ์การปรับใช้แบบ Blue-Green มาใช้

**💡 ผลลัพธ์ของบท**: ปรับใช้แอปพลิเคชันที่ซับซ้อนและประกอบด้วยบริการหลายรายการโดยใช้เทมเพลตโครงสร้างพื้นฐานแบบกำหนดเอง

---

### 🎯 บทที่ 5: โซลูชัน AI แบบหลายเอเจนต์ (ขั้นสูง)
**ข้อกำหนดเบื้องต้น**: เรียนบทที่ 1-2 จบแล้ว  
**ระยะเวลา**: 2-3 ชั่วโมง  
**ความซับซ้อน**: ⭐⭐⭐⭐

#### สิ่งที่คุณจะได้เรียนรู้
- รูปแบบสถาปัตยกรรมแบบหลายเอเจนต์
- การจัดการและประสานงานเอเจนต์
- การปรับใช้ AI ที่พร้อมใช้งานจริง

#### แหล่งเรียนรู้
- **🤖 ดีไซน์เด่น**: [โซลูชันหลายเอเจนต์สำหรับธุรกิจค้าปลีก](examples/retail-scenario.md) - พิมพ์เขียวสถาปัตยกรรม ไม่ใช่แอปพลิเคชันที่สมบูรณ์
- **🛠️ เทมเพลต ARM**: [แพ็กเกจเทมเพลต ARM](../../examples/retail-multiagent-arm-template) - โครงร่างโครงสร้างพื้นฐาน โปรดตรวจสอบข้อกำหนดเบื้องต้นและคอมโพเนนต์แอปพลิเคชันที่ขาดหายไป
- **📖 สถาปัตยกรรม**: [รูปแบบการประสานงานหลายเอเจนต์](docs/chapter-06-pre-deployment/coordination-patterns.md) - รูปแบบ

#### แบบฝึกหัดภาคปฏิบัติ
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 ผลลัพธ์ของบท**: ทำความเข้าใจการออกแบบหลายเอเจนต์ และระบุงานด้านการนำไปใช้ การตรวจสอบความถูกต้อง และการดำเนินงานที่จำเป็นนอกเหนือจากโครงร่างโครงสร้างพื้นฐาน

---

### 🔍 บทที่ 6: การตรวจสอบความถูกต้องและการวางแผนก่อนนำไปใช้
**ข้อกำหนดเบื้องต้น**: เรียนจบบทที่ 4  
**ระยะเวลา**: 1 ชั่วโมง  
**ความซับซ้อน**: ⭐⭐

#### สิ่งที่คุณจะได้เรียนรู้
- การวางแผนความจุและการตรวจสอบทรัพยากร
- กลยุทธ์การเลือก SKU
- การตรวจสอบก่อนเริ่มและระบบอัตโนมัติ

#### แหล่งเรียนรู้
- **📊 การวางแผน**: [การวางแผนความจุ](docs/chapter-06-pre-deployment/capacity-planning.md) - การตรวจสอบทรัพยากร
- **💰 การเลือก**: [การเลือก SKU](docs/chapter-06-pre-deployment/sku-selection.md) - ตัวเลือกที่คุ้มค่า
- **✅ การตรวจสอบความถูกต้อง**: [การตรวจสอบก่อนเริ่ม](docs/chapter-06-pre-deployment/preflight-checks.md) - สคริปต์อัตโนมัติ

#### แบบฝึกหัดภาคปฏิบัติ
- เรียกใช้สคริปต์ตรวจสอบความจุ
- ปรับตัวเลือก SKU ให้เหมาะสมเพื่อประหยัดค่าใช้จ่าย
- ใช้การตรวจสอบก่อนนำไปใช้แบบอัตโนมัติ

**💡 ผลลัพธ์ของบท**: ตรวจสอบและปรับการนำไปใช้ให้เหมาะสมก่อนดำเนินการ

---

### 🚨 บทที่ 7: การแก้ไขปัญหาและการดีบัก
**ข้อกำหนดเบื้องต้น**: เรียนจบบทเกี่ยวกับการนำไปใช้บทใดก็ได้  
**ระยะเวลา**: 1-1.5 ชั่วโมง  
**ความซับซ้อน**: ⭐⭐

#### สิ่งที่คุณจะได้เรียนรู้
- แนวทางการดีบักอย่างเป็นระบบ
- ปัญหาที่พบบ่อยและวิธีแก้ไข
- การแก้ไขปัญหาเฉพาะด้าน AI

#### แหล่งเรียนรู้
- **🔧 ปัญหาทั่วไป**: [ปัญหาทั่วไป](docs/chapter-07-troubleshooting/common-issues.md) - คำถามที่พบบ่อยและวิธีแก้ไข
- **🕵️ การดีบัก**: [คู่มือการดีบัก](docs/chapter-07-troubleshooting/debugging.md) - กลยุทธ์ทีละขั้นตอน
- **🤖 ปัญหา AI**: [การแก้ไขปัญหาเฉพาะด้าน AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - ปัญหาของบริการ AI

#### แบบฝึกหัดภาคปฏิบัติ
- วินิจฉัยความล้มเหลวในการนำไปใช้
- แก้ไขปัญหาการรับรองความถูกต้อง
- ดีบักการเชื่อมต่อบริการ AI

**💡 ผลลัพธ์ของบท**: วินิจฉัยและแก้ไขปัญหาการนำไปใช้ที่พบบ่อยได้ด้วยตนเอง

---

### 🏢 บทที่ 8: รูปแบบสำหรับระบบจริงและองค์กร
**ข้อกำหนดเบื้องต้น**: เรียนจบบทที่ 1-4  
**ระยะเวลา**: 2-3 ชั่วโมง  
**ความซับซ้อน**: ⭐⭐⭐⭐

#### สิ่งที่คุณจะได้เรียนรู้
- กลยุทธ์การนำไปใช้ในระบบจริง
- รูปแบบการรักษาความปลอดภัยระดับองค์กร
- การตรวจสอบและการปรับต้นทุนให้เหมาะสม

#### แหล่งเรียนรู้
- **🏭 ระบบจริง**: [แนวทางปฏิบัติที่ดีที่สุดสำหรับ AI ในระบบจริง](docs/chapter-08-production/production-ai-practices.md) - รูปแบบระดับองค์กร
- **📝 ตัวอย่าง**: [ตัวอย่างไมโครเซอร์วิส](../../examples/microservices) - สถาปัตยกรรมที่ซับซ้อน
- **📊 การตรวจสอบ**: [การผสานรวม Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - การตรวจสอบ

#### แบบฝึกหัดภาคปฏิบัติ
- นำรูปแบบการรักษาความปลอดภัยระดับองค์กรไปใช้
- ตั้งค่าการตรวจสอบที่ครอบคลุม
- นำไปใช้ในระบบจริงโดยมีการกำกับดูแลอย่างเหมาะสม

**💡 ผลลัพธ์ของบท**: นำแอปพลิเคชันที่พร้อมใช้งานในองค์กรไปใช้ พร้อมความสามารถสำหรับระบบจริงอย่างครบถ้วน

---

## 🎓 ภาพรวมเวิร์กช็อป: ประสบการณ์การเรียนรู้แบบลงมือทำ

> **⚠️ สถานะเวิร์กช็อป: อยู่ระหว่างการพัฒนา**  
> ขณะนี้กำลังพัฒนาและปรับปรุงเนื้อหาเวิร์กช็อป โมดูลหลักใช้งานได้แล้ว แต่บางส่วนขั้นสูงยังไม่สมบูรณ์ เรากำลังดำเนินการให้เนื้อหาทั้งหมดเสร็จสมบูรณ์ [ติดตามความคืบหน้า →](workshop/README.md)

### สื่อเวิร์กช็อปแบบโต้ตอบ
**การเรียนรู้แบบลงมือทำอย่างครอบคลุมด้วยเครื่องมือบนเบราว์เซอร์และแบบฝึกหัดที่มีคำแนะนำ**

สื่อเวิร์กช็อปของเรามอบประสบการณ์การเรียนรู้แบบโต้ตอบที่มีโครงสร้าง เพื่อเสริมหลักสูตรตามบทข้างต้น เวิร์กช็อปนี้ออกแบบมาสำหรับทั้งการเรียนรู้ด้วยตนเองตามจังหวะของผู้เรียนและการเรียนการสอนโดยมีผู้สอน

#### 🛠️ คุณสมบัติของเวิร์กช็อป
- **อินเทอร์เฟซบนเบราว์เซอร์**: เวิร์กช็อปที่ขับเคลื่อนด้วย MkDocs อย่างครบถ้วน พร้อมฟังก์ชันค้นหา คัดลอก และเลือกธีม
- **การผสานรวม GitHub Codespaces**: ตั้งค่าสภาพแวดล้อมการพัฒนาด้วยคลิกเดียว
- **เส้นทางการเรียนรู้ที่มีโครงสร้าง**: แบบฝึกหัดแนะนำ 8 โมดูล (รวม 3-4 ชั่วโมง)
- **แนวทางแบบค่อยเป็นค่อยไป**: แนะนำ → เลือก → ตรวจสอบความถูกต้อง → แยกส่วนทำความเข้าใจ → กำหนดค่า → ปรับแต่ง → รื้อถอน → สรุป
- **สภาพแวดล้อม DevContainer แบบโต้ตอบ**: เครื่องมือและสิ่งที่ต้องใช้ซึ่งกำหนดค่าไว้ล่วงหน้า

#### 📚 โครงสร้างโมดูลเวิร์กช็อป
เวิร์กช็อปนี้ใช้ **แนวทางแบบค่อยเป็นค่อยไป 8 โมดูล** ซึ่งจะพาคุณตั้งแต่การค้นหาไปจนถึงความเชี่ยวชาญในการนำไปใช้:

| โมดูล | หัวข้อ | สิ่งที่คุณจะทำ | ระยะเวลา |
|--------|-------|----------------|----------|
| **0. แนะนำ** | ภาพรวมเวิร์กช็อป | ทำความเข้าใจวัตถุประสงค์การเรียนรู้ ข้อกำหนดเบื้องต้น และโครงสร้างเวิร์กช็อป | 15 นาที |
| **1. เลือก** | การค้นหาเทมเพลต | สำรวจเทมเพลต AZD และเลือกเทมเพลต AI ที่เหมาะกับสถานการณ์ของคุณ | 20 นาที |
| **2. ตรวจสอบความถูกต้อง** | นำไปใช้และตรวจสอบ | นำเทมเพลตไปใช้ด้วย `azd up` และตรวจสอบว่าโครงสร้างพื้นฐานทำงานได้ | 30 นาที |
| **3. แยกส่วนทำความเข้าใจ** | ทำความเข้าใจโครงสร้าง | ใช้ GitHub Copilot เพื่อสำรวจสถาปัตยกรรมของเทมเพลต ไฟล์ Bicep และการจัดระเบียบโค้ด | 30 นาที |
| **4. กำหนดค่า** | เจาะลึก azure.yaml | เชี่ยวชาญการกำหนดค่า `azure.yaml` ฮุกวงจรชีวิต และตัวแปรสภาพแวดล้อม | 30 นาที |
| **5. ปรับแต่ง** | ปรับให้เป็นแบบของคุณ | เปิดใช้งาน AI Search, การติดตาม, การประเมิน และปรับแต่งให้เหมาะกับสถานการณ์ของคุณ | 45 นาที |
| **6. รื้อถอน** | ล้างข้อมูล | ยกเลิกการจัดเตรียมทรัพยากรอย่างปลอดภัยด้วย `azd down --purge` | 15 นาที |
| **7. สรุป** | ขั้นตอนถัดไป | ทบทวนสิ่งที่ทำสำเร็จ แนวคิดสำคัญ และเรียนรู้ต่อไป | 15 นาที |

**ขั้นตอนของเวิร์กช็อป:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 เริ่มต้นใช้งานเวิร์กช็อป
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 ผลลัพธ์การเรียนรู้จากเวิร์กช็อป
เมื่อเข้าร่วมเวิร์กช็อปจนจบ ผู้เข้าร่วมจะสามารถ:
- **นำแอปพลิเคชัน AI สำหรับระบบจริงไปใช้**: ใช้ AZD ร่วมกับบริการ Microsoft Foundry
- **เชี่ยวชาญสถาปัตยกรรมหลายเอเจนต์**: ใช้โซลูชันเอเจนต์ AI ที่ทำงานประสานกัน
- **นำแนวทางปฏิบัติที่ดีที่สุดด้านความปลอดภัยไปใช้**: กำหนดค่าการรับรองความถูกต้องและการควบคุมการเข้าถึง
- **ปรับให้รองรับการขยายขนาด**: ออกแบบการนำไปใช้ที่คุ้มค่าและมีประสิทธิภาพ
- **แก้ไขปัญหาการนำไปใช้**: แก้ปัญหาที่พบบ่อยได้ด้วยตนเอง

#### 📖 ทรัพยากรเวิร์กช็อป
- **🎥 คู่มือแบบโต้ตอบ**: [สื่อเวิร์กช็อป](workshop/README.md) - สภาพแวดล้อมการเรียนรู้บนเบราว์เซอร์
- **📋 คำแนะนำทีละโมดูล**:
  - [0. แนะนำ](workshop/docs/instructions/0-Introduction.md) - ภาพรวมและวัตถุประสงค์ของเวิร์กช็อป
  - [1. เลือก](workshop/docs/instructions/1-Select-AI-Template.md) - ค้นหาและเลือกเทมเพลต AI
  - [2. ตรวจสอบความถูกต้อง](workshop/docs/instructions/2-Validate-AI-Template.md) - นำเทมเพลตไปใช้และตรวจสอบ
  - [3. แยกส่วนทำความเข้าใจ](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - สำรวจสถาปัตยกรรมของเทมเพลต
  - [4. กำหนดค่า](workshop/docs/instructions/4-Configure-AI-Template.md) - เชี่ยวชาญ azure.yaml
  - [5. ปรับแต่ง](workshop/docs/instructions/5-Customize-AI-Template.md) - ปรับแต่งให้เหมาะกับสถานการณ์ของคุณ
  - [6. รื้อถอน](workshop/docs/instructions/6-Teardown-Infrastructure.md) - ล้างทรัพยากร
  - [7. สรุป](workshop/docs/instructions/7-Wrap-up.md) - ทบทวนและขั้นตอนถัดไป
- **🛠️ ห้องปฏิบัติการเวิร์กช็อป AI**: [ห้องปฏิบัติการเวิร์กช็อป AI](docs/chapter-02-ai-development/ai-workshop-lab.md) - แบบฝึกหัดที่เน้น AI
- **💡 เริ่มต้นอย่างรวดเร็ว**: [คู่มือการตั้งค่าเวิร์กช็อป](workshop/README.md#browser-based-guide) - การกำหนดค่าสภาพแวดล้อม

**เหมาะสำหรับ**: การฝึกอบรมในองค์กร หลักสูตรมหาวิทยาลัย การเรียนรู้ด้วยตนเอง และหลักสูตรเร่งรัดสำหรับนักพัฒนา

---

## 📖 เจาะลึก: ความสามารถของ AZD

นอกเหนือจากพื้นฐานแล้ว AZD ยังมีฟีเจอร์ทรงพลังสำหรับการนำไปใช้ในระบบจริง:

- **การนำไปใช้ด้วยเทมเพลต** - ใช้เทมเพลตที่สร้างไว้ล่วงหน้าสำหรับรูปแบบแอปพลิเคชันทั่วไป
- **โครงสร้างพื้นฐานในรูปแบบโค้ด** - จัดการทรัพยากร Azure ด้วย Bicep หรือ Terraform  
- **เวิร์กโฟลว์แบบผสานรวม** - จัดเตรียม นำไปใช้ และตรวจสอบแอปพลิเคชันได้อย่างราบรื่น
- **เป็นมิตรกับนักพัฒนา** - ปรับให้เหมาะกับประสิทธิภาพการทำงานและประสบการณ์ของนักพัฒนา

### **AZD + Microsoft Foundry: เหมาะอย่างยิ่งสำหรับการนำ AI ไปใช้**

**เหตุใดจึงใช้ AZD สำหรับโซลูชัน AI?** AZD ช่วยจัดการกับความท้าทายหลักที่นักพัฒนา AI ต้องเผชิญ:

- **เทมเพลตพร้อมใช้กับ AI** - เทมเพลตที่กำหนดค่าไว้ล่วงหน้าสำหรับ Microsoft Foundry Models, Azure AI Services และเวิร์กโหลด ML
- **การนำ AI ไปใช้อย่างปลอดภัย** - รูปแบบความปลอดภัยในตัวสำหรับบริการ AI คีย์ API และเอ็นด์พอยต์โมเดล  
- **รูปแบบ AI สำหรับระบบจริง** - แนวทางปฏิบัติที่ดีที่สุดสำหรับการนำแอปพลิเคชัน AI ที่ปรับขนาดได้และคุ้มค่าไปใช้
- **เวิร์กโฟลว์ AI แบบครบวงจร** - ตั้งแต่การพัฒนาโมเดลไปจนถึงการนำไปใช้ในระบบจริง พร้อมการตรวจสอบที่เหมาะสม
- **การปรับต้นทุนให้เหมาะสม** - การจัดสรรทรัพยากรและกลยุทธ์การปรับขนาดอย่างชาญฉลาดสำหรับเวิร์กโหลด AI
- **การผสานรวม Microsoft Foundry** - เชื่อมต่อกับแค็ตตาล็อกโมเดลและเอ็นด์พอยต์ของ Microsoft Foundry ได้อย่างราบรื่น

---

## 🎯 คลังเทมเพลตและตัวอย่าง

### แนะนำ: เทมเพลต Microsoft Foundry
**เริ่มที่นี่หากคุณกำลังนำแอปพลิเคชัน AI ไปใช้!**

> **หมายเหตุ:** เทมเพลตเหล่านี้แสดงรูปแบบ AI ที่หลากหลาย บางรายการเป็น Azure Samples ภายนอก ส่วนรายการอื่นเป็นการพัฒนาภายใน

| เทมเพลต | บท | ความซับซ้อน | บริการ | ประเภท |
|----------|---------|------------|----------|------|
| [**เริ่มต้นใช้งานแชต AI**](https://github.com/Azure-Samples/get-started-with-ai-chat) | บทที่ 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | ภายนอก |
| [**เริ่มต้นใช้งานเอเจนต์ AI**](https://github.com/Azure-Samples/get-started-with-ai-agents) | บทที่ 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| ภายนอก |
| [**สาธิต Azure Search + OpenAI**](https://github.com/Azure-Samples/azure-search-openai-demo) | บทที่ 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (ค่าเริ่มต้น) + Storage | ภายนอก |
| [**เริ่มต้นใช้งานแอปแชต OpenAI อย่างรวดเร็ว**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | บทที่ 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | ภายนอก |
| [**เอเจนต์ OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | บทที่ 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | ภายนอก |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | บทที่ 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | ภายนอก |
| [**โซลูชันหลายเอเจนต์สำหรับธุรกิจค้าปลีก**](examples/retail-scenario.md) | บทที่ 5 | ⭐⭐⭐⭐ | สถาปัตยกรรมที่เสนอและโครงร่างโครงสร้างพื้นฐาน แอปพลิเคชันต้องมีการพัฒนาเพิ่มเติม | **พิมพ์เขียวภายใน** |

### แนะนำ: สถานการณ์การเรียนรู้แบบครบถ้วน
**เทมเพลตแอปพลิเคชันพร้อมใช้ในระบบจริงที่เชื่อมโยงกับบทเรียน**

| เทมเพลต | บทเรียน | ความซับซ้อน | สิ่งสำคัญที่ได้เรียนรู้ |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | บทที่ 2 | ⭐ | รูปแบบพื้นฐานสำหรับการนำ AI ไปใช้ |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | บทที่ 2 | ⭐⭐ | การนำ RAG ไปใช้ด้วย Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | บทที่ 2 | ⭐⭐ | แชตที่ขับเคลื่อนด้วยเอเจนต์และการทดสอบประเมินผลเฉพาะตัวอย่าง |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | บทที่ 5 | ⭐⭐⭐ | เฟรมเวิร์กเอเจนต์และการเรียกใช้ฟังก์ชัน |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | บทที่ 8 | ⭐⭐⭐ | การประสานงาน AI ระดับองค์กร |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | บทที่ 5 | ⭐⭐⭐⭐ | สถาปัตยกรรมหลายเอเจนต์ที่มีเอเจนต์ Customer และ Inventory |

### เรียนรู้ผ่านประเภทของตัวอย่าง

> **📌 ตัวอย่างภายในและภายนอก:**  
> **ตัวอย่างภายใน** (ใน repo นี้) = ตรวจสอบ README ของตัวอย่างเพื่อดูสถานะการพัฒนาและข้อกำหนดเบื้องต้น
> **ตัวอย่างภายนอก** (Azure Samples) = โคลนจากที่เก็บที่ลิงก์ไว้

#### ตัวอย่างภายใน (พร้อมใช้งาน)
- [**โซลูชันหลายเอเจนต์สำหรับธุรกิจค้าปลีก**](examples/retail-scenario.md) - พิมพ์เขียวสถาปัตยกรรมพร้อมโครงร่างโครงสร้างพื้นฐาน ARM
  - บทบาทที่เสนอสำหรับเอเจนต์ Customer และ Inventory
  - ต้องพัฒนาและตรวจสอบการตรวจสอบ การประเมิน และโค้ดแอปพลิเคชัน
  - การจัดเตรียมทรัพยากรเพียงอย่างเดียวไม่ได้ทำให้ได้แอปพลิเคชันค้าปลีกที่ใช้งานได้

#### ตัวอย่างภายใน - แอปพลิเคชันคอนเทนเนอร์ (บทที่ 2-5)
**ตัวอย่างการนำคอนเทนเนอร์ไปใช้ที่ครอบคลุมใน repo นี้:**
- [**ตัวอย่าง Container App**](examples/container-app/README.md) - คู่มือฉบับสมบูรณ์สำหรับการนำแอปพลิเคชันแบบคอนเทนเนอร์ไปใช้
  - [Simple Flask API](../../examples/container-app/simple-flask-api) - REST API พื้นฐานที่ปรับขนาดลงเป็นศูนย์ได้
  - [สถาปัตยกรรมไมโครเซอร์วิส](../../examples/container-app/microservices) - ตัวอย่างการเรียนรู้ที่มีสองบริการ การเสริมความพร้อมสำหรับระบบจริงเป็นงานเพิ่มเติม
  - รูปแบบการนำไปใช้แบบเริ่มต้นอย่างรวดเร็ว สำหรับระบบจริง และขั้นสูง
  - คำแนะนำด้านการตรวจสอบ ความปลอดภัย และการปรับต้นทุนให้เหมาะสม

#### ตัวอย่างภายนอก - แอปพลิเคชันอย่างง่าย (บทที่ 1-2)
**โคลนที่เก็บ Azure Samples เหล่านี้เพื่อเริ่มต้นใช้งาน:**
- [เว็บแอปอย่างง่าย - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - รูปแบบการนำไปใช้พื้นฐาน
- [เว็บไซต์แบบสแตติก - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - การนำเนื้อหาแบบสแตติกไปใช้
- [Container App - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - การปรับใช้ REST API

#### ตัวอย่างภายนอก - การผสานรวมฐานข้อมูล (บทที่ 3-4)  
- [แอปฐานข้อมูล - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - รูปแบบการเชื่อมต่อฐานข้อมูล
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - เวิร์กโฟลว์ข้อมูลแบบไร้เซิร์ฟเวอร์

#### ตัวอย่างภายนอก - รูปแบบขั้นสูง (บทที่ 4-8)
- [ไมโครเซอร์วิส Java](https://github.com/Azure-Samples/java-microservices-aca-lab) - สถาปัตยกรรมแบบหลายบริการ
- [งานของ Container Apps](https://github.com/Azure-Samples/container-apps-jobs) - การประมวลผลเบื้องหลัง  
- [ไปป์ไลน์ ML ระดับองค์กร](https://github.com/Azure/mlops-v2) - รูปแบบอ้างอิง MLOps; ไม่ใช่เทมเพลต AZD ที่พร้อมใช้งานทันที

### ชุดเทมเพลตภายนอก
- [**แกลเลอรีเทมเพลต AZD อย่างเป็นทางการ**](https://azure.github.io/awesome-azd/) - คอลเลกชันที่คัดสรรจากเทมเพลตอย่างเป็นทางการและจากชุมชน
- [**เทมเพลต Azure Developer CLI**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - เอกสารเทมเพลต Microsoft Learn
- [**ไดเรกทอรีตัวอย่าง**](examples/README.md) - ตัวอย่างการเรียนรู้ในเครื่องพร้อมคำอธิบายโดยละเอียด

---

## 📚 แหล่งเรียนรู้และเอกสารอ้างอิง

### เอกสารอ้างอิงฉบับย่อ
- [**สรุปคำสั่ง**](resources/cheat-sheet.md) - คำสั่ง azd ที่จำเป็น จัดตามบท
- [**อภิธานศัพท์**](resources/glossary.md) - คำศัพท์เกี่ยวกับ Azure และ azd  
- [**คำถามที่พบบ่อย**](resources/faq.md) - คำถามทั่วไป จัดตามบทเรียน
- [**คู่มือการศึกษา**](resources/study-guide.md) - แบบฝึกหัดฝึกฝนที่ครอบคลุม

### เวิร์กช็อปลงมือปฏิบัติ
- [**แล็บเวิร์กช็อป AI**](docs/chapter-02-ai-development/ai-workshop-lab.md) - ทำให้โซลูชัน AI ของคุณพร้อมปรับใช้ด้วย AZD (2-3 ชั่วโมง)
- [**เวิร์กช็อปแบบอินเทอร์แอกทีฟ**](workshop/README.md) - แบบฝึกหัดแนะนำทีละขั้น 8 โมดูลด้วย MkDocs และ GitHub Codespaces
  - ดำเนินตามลำดับ: บทนำ → การเลือก → การตรวจสอบความถูกต้อง → การแยกองค์ประกอบ → การกำหนดค่า → การปรับแต่ง → การรื้อถอน → สรุป

### แหล่งเรียนรู้ภายนอก
- [เอกสาร Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [ศูนย์สถาปัตยกรรม Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [เครื่องคำนวณราคา Azure](https://azure.microsoft.com/pricing/calculator/)
- [สถานะ Azure](https://status.azure.com/)

### ทักษะ AI Agent สำหรับโปรแกรมแก้ไขโค้ดของคุณ
- [**ทักษะ Microsoft Azure บน skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - ทักษะเอเจนต์แบบเปิด 37 รายการสำหรับ Azure AI, Foundry, การปรับใช้, การวินิจฉัยปัญหา, การเพิ่มประสิทธิภาพค่าใช้จ่าย และอื่น ๆ ติดตั้งใน GitHub Copilot, Cursor, Claude Code หรือเอเจนต์ที่รองรับได้:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 คู่มือแก้ไขปัญหาเบื้องต้น

**ปัญหาทั่วไปที่ผู้เริ่มต้นพบและวิธีแก้ไขทันที:**

<details>
<summary><strong>❌ "azd: command not found"</strong></summary>

```bash
# Install AZD first
# Windows (PowerShell):
winget install microsoft.azd

# macOS:
brew tap azure/azd && brew install azd

# Linux:
curl -fsSL https://aka.ms/install-azd.sh | bash

# Verify installation
azd version
```
</details>

<details>
<summary><strong>❌ "No subscription found" หรือ "Subscription not set"</strong></summary>

```bash
# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id-or-name>"

# Set for AZD environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# Verify
az account show
```
</details>

<details>
<summary><strong>❌ "InsufficientQuota" หรือ "Quota exceeded"</strong></summary>

```bash
# Try different Azure region
azd env set AZURE_LOCATION "westus2"
azd up

# Or use smaller SKUs in development
# Edit infra/main.parameters.json:
{
  "sku": "B1"  // Instead of "P1V2"
}
```
</details>

<details>
<summary><strong>❌ "azd up" ล้มเหลวระหว่างดำเนินการ</strong></summary>

```bash
# Option 1: Inspect the error and retry after correcting its cause
azd show
azd up --debug

# Option 2: Just fix infrastructure
azd provision

# Option 3: Check detailed status
azd show

# Option 4: Check logs in Azure Monitor
azd monitor --logs
```
</details>

<details>
<summary><strong>❌ "Authentication failed" หรือ "Token expired"</strong></summary>

```bash
# Re-authenticate for AZD
azd auth logout
azd auth login

# Optional: refresh Azure CLI too if you are running az commands
az logout
az login

# Verify authentication
az account show
```
</details>

<details>
<summary><strong>❌ "Resource already exists" หรือชื่อซ้ำกัน</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ การปรับใช้เทมเพลตใช้เวลานานเกินไป</strong></summary>

**เวลารอปกติ:**
- เว็บแอปอย่างง่าย: 5-10 นาที
- แอปที่มีฐานข้อมูล: 10-15 นาที
- แอปพลิเคชัน AI: 15-25 นาที (การจัดเตรียม OpenAI ใช้เวลานาน)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ "Permission denied" หรือ "Forbidden"</strong></summary>

```bash
# Check your Azure role
az role assignment list --assignee $(az account show --query user.name -o tsv)

# You need at least "Contributor" role
# Ask your Azure admin to grant:
# - Contributor (for resources)
# - User Access Administrator (for role assignments)
```
</details>

<details>
<summary><strong>❌ ไม่พบ URL ของแอปพลิเคชันที่ปรับใช้แล้ว</strong></summary>

```bash
# Show all service endpoints
azd show

# Or open Azure Portal
azd monitor

# Check specific service
azd env get-values
# Look for *_URL variables
```
</details>

### 📚 แหล่งข้อมูลการแก้ไขปัญหาฉบับเต็ม

- **คู่มือปัญหาทั่วไป:** [วิธีแก้ไขโดยละเอียด](docs/chapter-07-troubleshooting/common-issues.md)
- **ปัญหาเฉพาะด้าน AI:** [การแก้ไขปัญหา AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **คู่มือการดีบัก:** [การดีบักทีละขั้นตอน](docs/chapter-07-troubleshooting/debugging.md)
- **ขอความช่วยเหลือ:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 การเรียนจบหลักสูตรและการรับรอง

### ติดตามความคืบหน้า
ติดตามความคืบหน้าในการเรียนรู้ของคุณในแต่ละบท:

- [ ] **บทที่ 1**: พื้นฐานและเริ่มต้นอย่างรวดเร็ว ✅
- [ ] **บทที่ 2**: การพัฒนาโดยให้ AI เป็นหลัก ✅  
- [ ] **บทที่ 3**: การกำหนดค่าและการรับรองความถูกต้อง ✅
- [ ] **บทที่ 4**: โครงสร้างพื้นฐานเป็นโค้ดและการปรับใช้ ✅
- [ ] **บทที่ 5**: โซลูชัน AI แบบหลายเอเจนต์ ✅
- [ ] **บทที่ 6**: การตรวจสอบความถูกต้องและการวางแผนก่อนปรับใช้ ✅
- [ ] **บทที่ 7**: การแก้ไขปัญหาและการดีบัก ✅
- [ ] **บทที่ 8**: รูปแบบการใช้งานจริงและระดับองค์กร ✅

### ตรวจสอบการเรียนรู้
หลังจากเรียนจบแต่ละบทแล้ว ให้ตรวจสอบความรู้ของคุณโดย:
1. **แบบฝึกหัดภาคปฏิบัติ**: ปรับใช้ด้วยการลงมือปฏิบัติตามบทให้เสร็จ
2. **ทดสอบความรู้**: ทบทวนส่วนคำถามที่พบบ่อยของบทนั้น
3. **พูดคุยกับชุมชน**: แบ่งปันประสบการณ์ของคุณใน Azure Discord
4. **บทถัดไป**: ไปยังระดับความซับซ้อนถัดไป

### ประโยชน์เมื่อเรียนจบหลักสูตร
เมื่อเรียนจบทุกบท คุณจะมี:
- **ประสบการณ์ใช้งานจริง**: ปรับใช้แอปพลิเคชัน AI จริงบน Azure
- **ทักษะระดับมืออาชีพ**: ความสามารถในการปรับใช้ที่พร้อมสำหรับองค์กร  
- **การยอมรับจากชุมชน**: เป็นสมาชิกที่มีส่วนร่วมในชุมชนนักพัฒนา Azure
- **ความก้าวหน้าในอาชีพ**: ความเชี่ยวชาญด้าน AZD และการปรับใช้ AI ซึ่งเป็นที่ต้องการ

---

## 🤝 ชุมชนและการสนับสนุน

### ขอความช่วยเหลือและการสนับสนุน
- **ปัญหาทางเทคนิค**: [รายงานข้อบกพร่องและขอฟีเจอร์](https://github.com/microsoft/azd-for-beginners/issues)
- **คำถามเกี่ยวกับการเรียนรู้**: [ชุมชน Microsoft Azure Discord](https://discord.gg/microsoft-azure) และ [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **ความช่วยเหลือเฉพาะด้าน AI**: เข้าร่วม [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **เอกสารประกอบ**: [เอกสาร Azure Developer CLI อย่างเป็นทางการ](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### ข้อมูลเชิงลึกจากชุมชน Microsoft Foundry Discord

**หัวข้อที่ชุมชนพูดคุยกัน:**
- การปรับใช้หลายบริการ การจัดการข้อมูลรับรอง และความพร้อมสำหรับใช้งานจริง
- เทมเพลตเฉพาะด้าน AI คู่มือแก้ไขปัญหา และแนวทางปฏิบัติที่ดีที่สุด

**เข้าร่วมชุมชนของเราเพื่อ:**
- แบ่งปันประสบการณ์การใช้ AZD + AI และรับความช่วยเหลือ
- เข้าถึงตัวอย่างเทมเพลต AI ใหม่ก่อนใคร
- ร่วมสร้างแนวทางปฏิบัติที่ดีที่สุดในการปรับใช้ AI
- มีส่วนกำหนดทิศทางการพัฒนาฟีเจอร์ AI + AZD ในอนาคต

### ร่วมให้ข้อมูลแก่หลักสูตร
เรายินดีรับการมีส่วนร่วม! โปรดอ่าน [คู่มือการมีส่วนร่วม](CONTRIBUTING.md) เพื่อดูรายละเอียดเกี่ยวกับ:
- **ปรับปรุงเนื้อหา**: ปรับปรุงบทและตัวอย่างที่มีอยู่
- **ตัวอย่างใหม่**: เพิ่มสถานการณ์และเทมเพลตจากการใช้งานจริง  
- **การแปล**: ช่วยดูแลการรองรับหลายภาษา
- **รายงานข้อบกพร่อง**: ปรับปรุงความถูกต้องและความชัดเจน
- **มาตรฐานชุมชน**: ปฏิบัติตามแนวทางชุมชนที่เปิดกว้างสำหรับทุกคน

---

## 📄 ข้อมูลหลักสูตร

### สัญญาอนุญาต
โปรเจกต์นี้เผยแพร่ภายใต้สัญญาอนุญาต MIT ดูรายละเอียดได้ในไฟล์ [LICENSE](../../LICENSE) ไฟล์

### แหล่งเรียนรู้ของ Microsoft ที่เกี่ยวข้อง

ทีมของเราจัดทำหลักสูตรการเรียนรู้อื่น ๆ ที่ครอบคลุมด้วย:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j สำหรับผู้เริ่มต้น](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js สำหรับผู้เริ่มต้น](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain สำหรับผู้เริ่มต้น](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / เอเจนต์
[![AZD สำหรับผู้เริ่มต้น](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI สำหรับผู้เริ่มต้น](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP สำหรับผู้เริ่มต้น](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI Agents สำหรับผู้เริ่มต้น](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### ชุดหลักสูตร Generative AI
[![Generative AI สำหรับผู้เริ่มต้น](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generative AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generative AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generative AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### การเรียนรู้พื้นฐาน
[![ML สำหรับผู้เริ่มต้น](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![วิทยาการข้อมูลสำหรับผู้เริ่มต้น](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI สำหรับผู้เริ่มต้น](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![ความปลอดภัยทางไซเบอร์สำหรับผู้เริ่มต้น](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![การพัฒนาเว็บสำหรับผู้เริ่มต้น](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT สำหรับผู้เริ่มต้น](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![การพัฒนา XR สำหรับผู้เริ่มต้น](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### ชุดหลักสูตร Copilot
[![Copilot สำหรับการเขียนโปรแกรมร่วมกับ AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot สำหรับ C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![การผจญภัยกับ Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ การนำทางหลักสูตร

**🚀 พร้อมเริ่มเรียนหรือยัง?**

**ผู้เริ่มต้น**: เริ่มที่ [บทที่ 1: พื้นฐานและเริ่มต้นอย่างรวดเร็ว](#-chapter-1-foundation--quick-start)  
**นักพัฒนา AI**: ข้ามไปที่ [บทที่ 2: การพัฒนาโดยให้ AI เป็นหลัก](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**นักพัฒนาที่มีประสบการณ์**: เริ่มต้นที่ [บทที่ 3: การกำหนดค่าและการรับรองความถูกต้อง](#️-chapter-3-configuration--authentication)

**ขั้นตอนถัดไป**: [เริ่มบทที่ 1 - พื้นฐาน AZD](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->