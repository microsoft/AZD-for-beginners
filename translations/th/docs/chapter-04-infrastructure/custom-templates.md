# สร้างเทมเพลต azd ของคุณเอง

**การนำทางบท:**
- **📚 หน้าหลักหลักสูตร**: [AZD สำหรับผู้เริ่มต้น](../../README.md)
- **📖 บทปัจจุบัน**: บทที่ 4 - โครงสร้างพื้นฐานในรูปแบบโค้ดและการปรับใช้
- **⬅️ ก่อนหน้า**: [คู่มือการปรับใช้](deployment-guide.md)
- **🚀 บทถัดไป**: [บทที่ 5: โซลูชันแบบหลายเอเจนต์](../chapter-05-multi-agent/README.md)

> ตรวจสอบเทียบกับ `azd 1.37.2` (พฤศจิกายน 2026) นี่คือ **บทแนะนำการสร้างเทมเพลตที่มีไฟล์บางส่วน** ไม่ใช่เทมเพลตที่สมบูรณ์: คุณต้องจัดเตรียมโค้ดแอปพลิเคชันและ `modules/web.bicep` พร้อมสภาพแวดล้อม รีจิสทรี Container App และเอาต์พุตก่อนการปรับใช้ การจัดเตรียมทรัพยากร Azure ไม่ได้ดำเนินการในการตรวจสอบนี้

## บทนำ

จนถึงตอนนี้คุณได้ *ใช้* เทมเพลตด้วย `azd init --template <name>` แต่เมื่อคุณมีโครงสร้างโปรเจ็กต์ที่ทีมชื่นชอบแล้ว—เช่น Container App ที่มี Cosmos DB และการตรวจสอบที่เหมาะสม—คุณก็จะต้องการเปลี่ยนเป็นเทมเพลตที่นำกลับมาใช้ใหม่ได้ของคุณเอง เทมเพลตก็คือที่เก็บ Git ที่มีโครงสร้างที่คาดเดาได้ ซึ่ง azd รู้วิธีอ่าน บทเรียนนี้จะแสดงวิธีสร้างเทมเพลตตั้งแต่ต้น ทดสอบ และ (หากต้องการ) เผยแพร่ไปยังแกลเลอรีชุมชน

## เป้าหมายการเรียนรู้

เมื่อจบบทเรียนนี้ คุณจะสามารถ:
- เข้าใจว่าอะไรทำให้โฟลเดอร์หนึ่งเป็น "เทมเพลต azd"
- รู้จักไฟล์และโครงสร้างโฟลเดอร์ที่จำเป็น
- เพิ่ม `azure.yaml` และ `infra/` ที่ผู้อื่นนำกลับมาใช้ได้
- ทดสอบเทมเพลตในเครื่องก่อนแชร์
- เผยแพร่และ (หากต้องการ) ส่งไปยัง Awesome AZD

## ผลลัพธ์การเรียนรู้

หลังจากเรียนบทนี้จบ คุณจะสามารถ:
- วางโครงสร้างที่เก็บเทมเพลตใหม่
- กำหนดพารามิเตอร์ให้โครงสร้างพื้นฐานเพื่อให้ทำงานได้ในทุกการสมัครใช้งาน
- ตรวจสอบเทมเพลตด้วย `azd init` และ `azd up`
- เพิ่มข้อมูลเมตาที่แกลเลอรีชุมชนกำหนด

---

## เทมเพลตคืออะไรกันแน่?

เทมเพลต azd คือ **ที่เก็บ Git** ที่มีสิ่งต่อไปนี้เป็นอย่างน้อย:

| ไฟล์ / โฟลเดอร์ | วัตถุประสงค์ | จำเป็นหรือไม่? |
|---------------|---------|-----------|
| `azure.yaml` | อธิบายบริการ โฮสต์ และผู้ให้บริการโครงสร้างพื้นฐาน | ✅ ใช่ |
| `infra/` | นิยามการจัดเตรียมทรัพยากรด้วย Bicep หรือ Terraform | จำเป็นสำหรับตัวอย่าง IaC แบบระบุชัดเจนนี้; โปรเจ็กต์ที่สร้างโครงสร้างพื้นฐานให้อัตโนมัติสามารถละเว้นได้ |
| `src/` (หรือโค้ดของคุณ) | โค้ดแอปพลิเคชันที่ azd ใช้ปรับใช้ | จำเป็นสำหรับบริการที่ใช้ซอร์สโค้ด; ไม่ใช่ทุกเทมเพลตจะมีโค้ดแอปพลิเคชัน |
| `README.md` | วิธีใช้เทมเพลต | ✅ ขอแนะนำอย่างยิ่ง |
| `.azdo/` หรือ `.github/` | นิยามไปป์ไลน์ CI/CD | ไม่บังคับ |
| `.devcontainer/` | สภาพแวดล้อมการพัฒนาที่สร้างซ้ำได้ | ไม่บังคับ |
| `azure.yaml` `metadata` | ข้อมูลระบุตัวตน/การวัดและส่งข้อมูลทางไกลของเทมเพลต | แนะนำ; การเผยแพร่ที่เก็บ Git ไม่ได้กำหนดให้ต้องมี |

ไม่มีอะไรซับซ้อน: เมื่อคุณเรียกใช้ `azd init --template you/your-repo`, azd จะโคลนที่เก็บและอ่าน `azure.yaml`

---

## ขั้นตอนที่ 1: วางโครงสร้างที่เก็บ

สร้างโครงสร้างโฟลเดอร์ด้วยตนเอง หรือเริ่มจากเทมเพลตขั้นต่ำแล้วแก้ไข:

```bash
mkdir my-azd-template && cd my-azd-template
git init

# Create the standard layout
mkdir -p src infra
```

โครงสร้างทั่วไปเมื่อทำเสร็จแล้วจะมีลักษณะดังนี้:

```
my-azd-template/
├── azure.yaml              # ← template definition
├── README.md               # ← how to use it
├── infra/
│   ├── main.bicep          # entry point
│   ├── main.parameters.json
│   └── modules/
│       └── web.bicep
├── src/
│   └── app/                # your application code
└── .github/
    └── workflows/
        └── azure-dev.yml   # optional CI/CD
```

---

## ขั้นตอนที่ 2: เขียน `azure.yaml`

นี่คือหัวใจของเทมเพลต ซึ่งบอก azd ว่าจะปรับใช้อะไรและทำอย่างไร:

```yaml
# azure.yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json
name: my-azd-template
metadata:
  template: my-azd-template@1.0.0   # name@version — used by the gallery and telemetry
infra:
  provider: bicep                   # built-in alternative: terraform
  path: infra
services:
  web:
    project: ./src/app
    language: js                    # js | python | dotnet | java | go
    host: containerapp              # appservice | containerapp | function | aks | staticwebapp
```

> ฟิลด์ `metadata.template` คือสิ่งที่การวัดและส่งข้อมูลทางไกลของแกลเลอรีใช้เพื่อนับการใช้งาน ให้ใช้รูปแบบมาตรฐาน `name@version`

---

## ขั้นตอนที่ 3: กำหนดพารามิเตอร์ให้โครงสร้างพื้นฐาน

กฎที่สำคัญที่สุดสำหรับเทมเพลตที่ *นำกลับมาใช้ใหม่ได้*: **อย่าฮาร์ดโค้ดชื่อ ภูมิภาค หรือค่าที่จำเพาะกับการสมัครใช้งาน** ใช้พารามิเตอร์และรูปแบบโทเค็นทรัพยากร เพื่อให้เทมเพลตเดียวกันทำงานได้ในการสมัครใช้งานของทุกคน

```bicep
// infra/main.bicep
targetScope = 'subscription'

@minLength(1)
@description('Primary location for all resources')
param location string

@minLength(1)
@maxLength(64)
@description('Name of the environment (used to generate resource names)')
param environmentName string

// Generate globally-unique, stable names from the environment + subscription
var resourceToken = uniqueString(subscription().id, environmentName, location)
var tags = { 'azd-env-name': environmentName }

resource rg 'Microsoft.Resources/resourceGroups@2021-04-01' = {
  name: 'rg-${environmentName}'
  location: location
  tags: tags
}

module web 'modules/web.bicep' = {
  name: 'web'
  scope: rg
  params: {
    name: 'app-${resourceToken}'
    location: location
    tags: tags
  }
}

output SERVICE_WEB_ENDPOINT_URL string = web.outputs.uri
```

มีสองสิ่งที่ทำให้เทมเพลตนี้เหมาะสำหรับการนำกลับมาใช้:

1. **แท็ก `azd-env-name`** — azd ใช้ติดตามและล้างทรัพยากรแยกตามสภาพแวดล้อม
2. **โทเค็นทรัพยากร `uniqueString(...)`** — สร้างส่วนต่อท้ายแฮชที่คงที่เพื่อลดการชนกัน แต่ไม่ได้รับประกันว่าจะไม่ซ้ำกันทั่วโลก

`modules/web.bicep` ที่ขาดหายไปต้องรับ `name`, `location` และ `tags`, จัดเตรียมสภาพแวดล้อม/รีจิสทรีของ Container Apps และแอป ติดแท็กแอปด้วย `azd-service-name: web` และส่งออก `uri` นอกจากนี้ยังต้องเปิดเผยค่าของรีจิสทรีที่จำเป็นต่อขั้นตอนการสร้าง/ปรับใช้ที่เลือก (เช่น `AZURE_CONTAINER_REGISTRY_ENDPOINT` จากโมดูลราก) เอาต์พุตที่มีเพียงปลายทางไม่ได้เชื่อมการค้นหาบริการ การตั้งค่าแอปพลิเคชัน หรือการรับรองความถูกต้องของรีจิสทรีเข้าด้วยกัน

จัดเตรียมไฟล์พารามิเตอร์ที่สอดคล้องกัน ซึ่งอ่านค่าที่ azd แทรกจากสภาพแวดล้อม:

บันทึกสิ่งต่อไปนี้เป็น `infra/main.parameters.json`:

```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": { "value": "${AZURE_ENV_NAME}" },
    "location": { "value": "${AZURE_LOCATION}" }
  }
}
```

azd จะแทนค่า `${AZURE_ENV_NAME}` และ `${AZURE_LOCATION}` จากสภาพแวดล้อมปัจจุบันโดยอัตโนมัติ

---

## ขั้นตอนที่ 4: ทดสอบเทมเพลตในเครื่อง

ก่อนแชร์ ให้พิสูจน์ว่าเทมเพลตทำงานได้ตั้งแต่เริ่มต้นในสถานะสะอาด

**ทดสอบจากโฟลเดอร์ในเครื่อง** (ไม่จำเป็นต้องพุช Git):

```bash
# From an empty directory, initialize using your local template path
mkdir /tmp/test-run && cd /tmp/test-run
azd init --template /path/to/my-azd-template .

# Provision + deploy end to end
azd auth login
azd up
```

**จากนั้นทดสอบการลบทรัพยากร**—เทมเพลตที่ดีจะล้างข้อมูลได้หมด:

```bash
azd down --force --purge
```

หาก `azd down` ทิ้งทรัพยากรไว้ ให้ตรวจสอบการค้นหาสภาพแวดล้อม/กลุ่มทรัพยากร ทรัพยากรภายนอก/ที่ใช้ร่วมกัน สิทธิ์ ล็อก และการป้องกันการล้างข้อมูล `--purge` จะไม่ลบสถานะ `.azure/` ในเครื่อง

> **เคล็ดลับ:** หลังจากจัดเตรียมไฟล์ที่ขาดหายไปทั้งหมดแล้ว ให้เรียกใช้ `azd provision --preview` ก่อน ตรวจสอบ hooks ก่อนดูตัวอย่าง เนื่องจากอาจเรียกใช้คำสั่งที่มีผลข้างเคียงได้ การดูตัวอย่างไม่ใช่การประเมินราคา และไม่ได้รับประกันว่าการจัดเตรียมทรัพยากรจะสำเร็จ

---

## ขั้นตอนที่ 5: เผยแพร่เทมเพลต

พุชที่เก็บไปยัง GitHub (ตั้งเป็นสาธารณะหากต้องการให้ผู้อื่นใช้):

```bash
# Return to the SOURCE template folder, not /tmp/test-run.
# Review .gitignore and staged content; never commit .azure/ or secrets.
git add azure.yaml infra src README.md .gitignore
git commit -m "Add reusable azd template"
gh repo create my-azd-template --public --source=. --push
```

ตอนนี้ทุกคนสามารถใช้งานได้:

```bash
azd init --template your-github-username/my-azd-template .
```

---

## ขั้นตอนที่ 6 (ไม่บังคับ): ส่งไปยัง Awesome AZD

[แกลเลอรี Awesome AZD](https://azure.github.io/awesome-azd/) รวบรวมเทมเพลตจากชุมชน หากต้องการให้แสดงรายการ ที่เก็บของคุณควรมี:

- ✅ `README.md` ที่ชัดเจน พร้อมข้อกำหนดเบื้องต้น แผนภาพสถาปัตยกรรม และหมายเหตุเกี่ยวกับค่าใช้จ่าย
- ✅ `azure.yaml` ที่ใช้งานได้ พร้อม `metadata.template`
- ✅ โครงสร้างพื้นฐานที่จัดเตรียมได้อย่างราบรื่นในการสมัครใช้งานใหม่
- ✅ ไฟล์ `LICENSE`
- ✅ (แนะนำ) `.devcontainer/` สำหรับ Codespaces แบบคลิกเดียว

ส่งโดยเปิด pull request เพื่อเพิ่มเทมเพลตของคุณลงในไฟล์ข้อมูลของแกลเลอรี โดยทำตามคู่มือการมีส่วนร่วมที่ [ที่เก็บ Awesome AZD](https://github.com/Azure/awesome-azd)

---

## ข้อผิดพลาดที่พบบ่อย

| ข้อผิดพลาด | วิธีแก้ |
|---------|-----|
| ชื่อทรัพยากรที่ฮาร์ดโค้ด | ใช้โทเค็นทรัพยากร `uniqueString()` |
| `azd down` ทิ้งทรัพยากรไว้ | ติดแท็กทรัพยากรทุกชิ้น (หรือกลุ่มทรัพยากร) ด้วย `azd-env-name` |
| เทมเพลตทำงานได้สำหรับคุณ แต่ล้มเหลวสำหรับผู้อื่น | ลบ ID การสมัครใช้งาน ID ผู้เช่า และสมมติฐานเกี่ยวกับภูมิภาค |
| เอาต์พุตไม่ได้เชื่อมต่อกับแอป | จับคู่ `azd-service-name`/`resourceName` สำหรับการปรับใช้ และแมปเอาต์พุตกับการตั้งค่าแอปอย่างชัดเจน |
| การส่งเข้าแกลเลอรีถูกปฏิเสธ | เพิ่ม `README.md`, `LICENSE` และ `metadata.template` |

---

## สรุป

- เทมเพลตก็คือที่เก็บ Git ที่มี `azure.yaml`, `infra/` และโค้ดของคุณ
- กำหนดพารามิเตอร์ให้ทุกอย่าง—ชื่อ ภูมิภาค และ ID—เพื่อให้ทำงานได้ทุกที่
- ติดแท็กทรัพยากรด้วย `azd-env-name` เสมอ เพื่อให้ `azd down` ทำงานได้
- ทดสอบในเครื่องด้วย `azd init --template <local-path>` ก่อนเผยแพร่
- เพิ่มข้อมูลเมตาและ README เพื่อส่งไปยัง Awesome AZD

---

## 🔗 การนำทาง

| ทิศทาง | แหล่งข้อมูล |
|-----------|----------|
| **ก่อนหน้า** | [คู่มือการปรับใช้](deployment-guide.md) |
| **หน้าหลักบท** | [บทที่ 4: โครงสร้างพื้นฐานในรูปแบบโค้ด](README.md) |
| **บทถัดไป** | [บทที่ 5: โซลูชันแบบหลายเอเจนต์](../chapter-05-multi-agent/README.md) |

## 📖 แหล่งข้อมูลที่เกี่ยวข้อง

- [การจัดเตรียมทรัพยากร](provisioning.md)
- [แกลเลอรี Awesome AZD](https://azure.github.io/awesome-azd/)
- [เอกสารเทมเพลต azd อย่างเป็นทางการ](https://learn.microsoft.com/azure/developer/azure-developer-cli/make-azd-compatible)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->