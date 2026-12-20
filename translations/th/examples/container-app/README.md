# ตัวอย่างการปรับใช้ Container App ด้วย AZD

โฟลเดอร์นี้ประกอบด้วยตัวอย่างการเรียนรู้สองตัวกับซอร์สโค้ด, Dockerfiles,
โครงสร้างพื้นฐาน Bicep, และ `azure.yaml` ซึ่งไม่มีตัวไหนที่เหมาะสำหรับการใช้งานจริง

## เลือกตัวอย่าง

| ตัวอย่าง | สิ่งที่ถูกนำไปใช้ | เงื่อนไขเบื้องต้น |
|---|---|---|
| [Simple Flask API](../../../../examples/container-app/simple-flask-api) | API CRUD Python ตัวเดียว, รายการในหน่วยความจำ, การตรวจสอบสุขภาพ, การปรับขนาด HTTP | ความรู้พื้นฐาน CLI และ HTTP |
| [Two-service microservices](../../../../examples/container-app/microservices) | เกตเวย์ Node.js, บริการผลิตภัณฑ์ Python สำหรับอ่านอย่างเดียวภายใน, เทเลเมทรีและการปรับขนาด | ทำตัวอย่างบริการเดียวให้เสร็จก่อน |

ใช้เวลาประมาณ 30–60 นาทีรวมการตั้งค่าและการตรวจสอบ Azure ใช้เวลาจัดสรรต่างกัน

## เงื่อนไขเบื้องต้น

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) สำหรับคำสั่งตรวจสอบ
- Docker และ daemon ที่กำลังทำงาน สำหรับการสร้างภาพคอนเทนเนอร์เหล่านี้
- การสมัครสมาชิก Azure ที่มีสิทธิ์สร้างทรัพยากรและโควต้าภูมิภาคเพียงพอ
- Bash สำหรับตัวอย่าง shell หรือคำสั่ง PowerShell ที่เทียบเท่า

```bash
azd version
az version
docker info
azd auth login
az login
```

เครื่องมือทั้งสองมีเซสชันการเข้าสู่ระบบแยกจากกัน ใช้ azd รุ่นเสถียรปัจจุบัน; รุ่นปัจจุบัน
ที่ผ่านการตรวจสอบ ณ เวลาที่ทบทวน (2026-12-10) คือ 1.40.1 คำกล่าวอ้างเกี่ยวกับเวอร์ชันขั้นต่ำที่เก่ากว่าไม่ใช่
การรับประกันความเข้ากันได้

## เริ่มต้นอย่างรวดเร็ว

จากรากที่เก็บ:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

คาดหวัง: HTTP 200 พร้อมกับ `"status": "healthy"` โปรดทำตามตัวอย่าง README เพื่อสร้าง,
อ่าน, อัปเดต และลบรายการ และเพื่อตรวจสอบบันทึก

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

การจัดเตรียมครั้งแรกใช้ภาพ hello-world สาธารณะที่พอร์ต 80 บริการเฉพาะ
ไฟล์พารามิเตอร์ Bicep ช่วยให้ `azd deploy` แทนที่ด้วยภาพแอปพลิเคชันที่สร้างแล้ว
และพอร์ตแอป/โปรบที่ถูกต้อง (8000 สำหรับ Flask/สินค้า, 8080 สำหรับเกตเวย์)
เก็บไฟล์เหล่านี้พร้อมกับการตั้งค่า `azure.yaml` `module`

## การกำหนดค่า: สิ่งที่เปลี่ยนแปลงอะไร

`azure.yaml` เลือกไดเรกทอรีต้นทาง ภาษา โฮสต์ และโมดูลการปรับใช้
CPU/หน่วยความจำของคอนเทนเนอร์, ingress, โปรบ, จำนวนเรพลิกา และกฎการปรับขนาด ถูกกำหนด
ใน **Bicep** ไม่ใช่คุณสมบัติบริการ `resources`, `scale` หรือ `regions` แบบสุ่ม

`azd env set SOME_VALUE ...` เก็บค่าท้องถิ่น มันเปลี่ยนแปลงเฉพาะในการปรับใช้
แหล่งข้อมูลเมื่อพารามิเตอร์ การแมปสภาพแวดล้อม หรือฮุกดำเนินการใช้ค่านั้นอย่างชัดเจน
ตัวอย่างเหล่านี้จะไม่ใช้ `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE` หรือการตั้งค่า canary แบบกำหนดเองจากค่าของสภาพแวดล้อม azd
แก้ไข Bicep ที่เกี่ยวข้องและรัน `azd up` เพื่อปรับปรุงและปรับใช้ใหม่

อย่าวางซอร์สแอปพลิเคชันไว้ใต้ `infra/` `project` ต้องชี้ไปยังไดเรกทอรีซอร์ส
ที่บรรจุไฟล์ Dockerfile และรายงานการพึ่งพา

## การตรวจสอบและค่าใช้จ่าย

- `azd monitor --logs` เปิดมุมมองในพอร์ทัล ไม่ใช่สตรีมบันทึกของเทอร์มินัล
  ใช้ `az containerapp logs show --follow` กับชื่อทรัพยากรจริง
- API แบบง่ายจะเขียนบันทึก stdout ที่รวบรวมผ่าน Container Apps/Log Analytics
  ทรัพยากร Application Insights ที่จัดเตรียมไว้ไม่ได้รับการติดตั้งเครื่องมือโดยอัตโนมัติ
- เกตเวย์ไมโครเซอร์วิสใช้ Node.js Application Insights SDK; ส่วน Python
  บริการใช้ distro ของ Microsoft OpenTelemetry ที่รองรับสำหรับคำขอ Flask,
  dependency ที่รองรับ และบันทึกของแอปพลิเคชันเมื่อกำหนด connection string แล้ว
- การปรับขนาดเป็นศูนย์อาจช่วยลดค่าใช้จ่ายด้าน compute แต่การนำเข้า log/พื้นที่จัดเก็บ
  ยังคงมีค่าใช้จ่ายได้ ค่าเริ่มต้นของไมโครเซอร์วิสทำให้ replica ทำงานอยู่ต่อเนื่อง
  ประเมินภูมิภาคและการใช้งานของคุณใน
  [Azure pricing calculator](https://azure.microsoft.com/pricing/calculator/).

## รูปแบบขั้นสูง — การใช้งานที่ไม่ได้รวมอยู่

สิ่งเหล่านี้เป็นทิศทางการออกแบบ ไม่ใช่โครงการในพื้นที่เพิ่มเติมหรือโค้ดตัวอย่างที่คัดลอกและรันได้เลย:

- **ข้อมูลถาวรและการพิสูจน์ตัวตน:** แทนที่ที่เก็บข้อมูลในหน่วยความจำชั่วคราวและเพิ่ม
  การพิสูจน์ตัวตน/การอนุญาต Microsoft Entra ID ก่อนการผลิต
- **Blue-green/canary:** ใช้โหมดหลายรีวิชันของ Container Apps, ป้ายชื่อรีวิชัน,
  น้ำหนักการจราจร, การตรวจสอบสุขภาพ และขั้นตอนการย้อนกลับ
  ไม่มีการกำหนดค่า `deploymentStrategy: canary` azd ในตัวอย่างเหล่านี้
  ดูที่ [การจัดการเวอร์ชัน](https://learn.microsoft.com/azure/container-apps/revisions).
- **หลายภูมิภาค:** สร้างสภาพแวดล้อมและแอปแยกต่างหากใน Bicep และออกแบบ
  การกำหนดเส้นทางทั่วโลกและความสอดคล้องของข้อมูล รายการบริการ `regions` ไม่ใช่ azd
  กลไกการปรับใช้
- **งานคิวเวิร์กเกอร์:** เพิ่มแหล่งที่มาของเวิร์กเกอร์, การพึ่งพา, ทรัพยากรคิว, ตัวจัดการ
  ตัวตนที่มีบทบาทข้อมูลเครื่องบิน และกฎการปรับขนาดที่ผ่านการตรวจสอบสิทธิ์ อย่าคัดลอก
  เส้นทาง `src/worker` ที่ว่างเปล่าและคาดหวังโครงการที่สามารถรันได้
- **Dapr:** จัดเตรียมคอมโพเนนต์ กำหนดค่าซายด์การ์ และติดตั้ง SDK ที่ตรงกัน,
  และใช้งานการจัดการข้อผิดพลาดของสถานะ/pub-sub
- **Secrets:** ใช้ managed identity และการมอบหมายบทบาทเมื่อเป็นไปได้ แค่การ
  สร้าง Key Vault ไม่ได้ให้สิทธิ์แอปพลิเคชันในการเข้าถึงหรือโหลดความลับ

## เวอร์ชันและการตรวจสอบการถดถอยในเครื่อง

อิมเมจใช้ Node.js 26 LTS และ Python 3.15 ส่วน Microsoft OpenTelemetry 1.6.0
ระบุ `Python >=3.10` โดยไม่มีขอบเขตบน; ตัวจำแนกประเภทบน PyPI ของแพ็กเกจนี้ในปัจจุบัน
ระบุเวอร์ชันถึง 3.14 ซึ่งไม่ได้เป็นการยกเว้น 3.15 อย่างชัดเจน
ตรึงการพึ่งพาไว้กับรุ่นเสถียรที่ตรวจสอบแล้วเมื่อ 2026-12-10

• **API ของ Python**: Flask 3.1.3, Werkzeug 3.1.9 และ Gunicorn 27.0.1
• **เกตเวย์**: Express 5.3.0, Axios 1.22.0 และ Application Insights 3.17.1
  `npm ci` ใช้ไฟล์ lock ที่ commit ไว้และตรวจสอบความถูกต้องแล้ว
  การกำหนดค่าแทนที่เพื่อความเข้ากันได้ยังคงใช้ exporter `1.0.0-beta.47` และ OpenTelemetry API
  `1.9.1` สำหรับ dependency graph ของ OpenTelemetry 2.x ใน SDK; exporter `beta.48` ดึง
  dependency graph 3.x ที่เข้ากันไม่ได้เข้ามา การทดสอบ regression ด้วย SDK ที่เปิดใช้งานจริงช่วยป้องกันปัญหาที่ขอบเขตนี้
• **telemetry ของ Python**: `microsoft-opentelemetry` 1.6.0 มาแทนที่แพ็กเกจที่เลิกใช้งาน
  `opencensus-ext-azure`. ดิสทริบิวชันรุ่นเสถียรมีแพ็กเกจ prerelease จาก upstream
  เครื่องมือ instrumentation ของ OpenTelemetry/exporter
  ชุด dependency ไม่ได้หมายความว่าแพ็กเกจ dependency ทางอ้อมทุกรายการเป็น GA
• **การดึงอิมเมจ**: แต่ละแอปมี managed identity ที่กำหนดโดยผู้ใช้เป็นของตนเอง ซึ่งมีขอบเขต
  กำหนดไว้ที่รีจิสทรี `AcrPull`; ปิดใช้รหัสผ่านผู้ดูแลระบบของรีจิสทรีแล้ว ส่วน principal ที่ใช้ deploy
  ต้องมีสิทธิ์สร้าง role assignment รวมถึงทรัพยากรด้วย
  `LegacyRegistryPermissions` ระบุโหมด RBAC ของ ACR อย่างชัดเจนสำหรับ `AcrPull`;
  การเปลี่ยนไปใช้ ABAC ต้องใช้บทบาท repository ที่แตกต่างกัน

ให้เรียกใช้คำสั่งทดสอบจากต้นทางของแต่ละตัวอย่างก่อน จากนั้นจากรูทของ repository
เรียกใช้การทดสอบ smoke ของ HTTP ที่ใช้ร่วมกันกับ **คอนเทนเนอร์ในเครื่องของคุณเท่านั้น**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

เผยแพร่พอร์ต 8000 ของผลิตภัณฑ์เป็นพอร์ตโฮสต์ 8001 สำหรับการตรวจสอบผลิตภัณฑ์โดยตรง
URL ที่ไม่ได้กำหนดจะข้ามตัวอย่างนั้น หยุดเฉพาะคอนเทนเนอร์ผลิตภัณฑ์ของคุณ จากนั้นทดสอบความล้มเหลว
ในการจัดการด้วย `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
และคำสั่ง unittest เดียวกัน (ปล่อยให้ `PRODUCT_URL` ว่างไว้). จากนั้นเริ่มคอนเทนเนอร์อีกครั้ง
การทดสอบครอบคลุม CRUD จริง ผลิตภัณฑ์แบบอ่านอย่างเดียว การส่งต่อผ่านเกตเวย์ และข้อผิดพลาด 503 ที่ผ่านการปกปิดข้อมูล
ไม่จำเป็นต้องดำเนินการใดๆ กับ Azure หรือใช้ข้อมูลประจำตัว

เอกสารอ้างอิงอย่างเป็นทางการ: [วงจรชีวิตของ Python](https://devguide.python.org/versions/),
[รุ่นของ Node.js](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Microsoft OpenTelemetry 1.6.0 API และการรองรับรันไทม์](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[ประวัติการเผยแพร่ต้นทาง](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
และ [คำแนะนำการเริ่มต้นใช้งานของ Microsoft](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

บิลด์ของ Docker ใช้ PyPI สาธารณะเป็นค่าเริ่มต้น/npm หากสภาพแวดล้อมของคุณใช้มิเรอร์ที่ได้รับอนุมัติ
แบบไม่ระบุตัวตน ให้ส่งค่า `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` หรือ
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`. อย่าใส่ข้อมูลรับรองใน
อาร์กิวเมนต์, lockfiles, `.env` ไฟล์ หรือซอร์สโค้ดที่คอมมิตไว้ สร้าง lock ของ npm ใหม่
ด้วย `npm install --package-lock-only --omit-lockfile-registry-resolved` เพื่อให้
ฟีดที่เจาะจงกับสภาพแวดล้อม/ไม่บันทึก URL ของบัญชีไว้ โดยแฮชความถูกต้องยังคงอยู่

เทมเพลต Bicep ใช้ API ที่มีเสถียรภาพ:
[Container Apps/environments 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
และ [resource groups 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
การคอมไพล์ในเครื่องไม่ได้ยืนยันว่าการปรับใช้จะสำเร็จ ชุดประเภท Bicep เวอร์ชันเก่าอาจ
แจ้งเตือนว่าไม่มีสคีมา Registry เวอร์ชันล่าสุด

### สแนปชอตการตรวจสอบ — 2026-12-10

อิมเมจเกตเวย์สร้างสำเร็จบน Docker engine แบบ ARM64 ในเครื่อง
(Node.js 26.15.0). อิมเมจ Python ทั้งสองรายการสร้างใหม่และทดสอบด้วย
`--platform linux/amd64`, โดยใช้ Python 3.15.3 อิมเมจทั้งหมดทำงานด้วย UID 1000 มีการใช้
มิเรอร์แพ็กเกจแบบไม่ระบุตัวตนที่ได้รับอนุมัติ เนื่องจากการจับมือ TLS กับ CDN แพ็กเกจสาธารณะล้มเหลวใน
สภาพแวดล้อมทดสอบ ไม่มีการปิดใช้การตรวจสอบใบรับรองหรือปรับลดเวอร์ชัน
`azd` ค่าเริ่มต้นของ Container Apps สำหรับการสร้างอิมเมจคือ AMD64; การทดสอบอิมเมจในเครื่องไม่ใช่
สิ่งทดแทนการตรวจสอบการนำไปใช้งานและการรับข้อมูล telemetry ใน Azure

• **การทดสอบซอร์ส**: Flask 5/5, product 6/6, gateway 8/ผ่าน 8 รายการ รวมถึง
  การหมดเวลา 5 วินาทีจริงในแต่ละเส้นทางผลิตภัณฑ์ของ gateway อิมเมจ Python ทั้งสองรายการผ่าน
  `python -m pip check`; gateway `npm ls --omit=dev` รายงานว่าไม่มีปัญหา
• **การทดสอบ HTTP แบบ smoke**: ชุดทดสอบทั้งสามชุดผ่านเมื่อทดสอบกับคอนเทนเนอร์ที่สร้างขึ้นบน
  พอร์ต loopback ที่กำหนดแบบไดนามิก การหยุดคอนเทนเนอร์ผลิตภัณฑ์เพียงตัวเดียว
  ทำให้ gateway ตอบกลับ 503 ที่ผ่านการปรับให้ปลอดภัยแล้ว และเมื่อเริ่มทำงานอีกครั้งก็กลับมาตอบ 200
  การทดสอบขณะหยุดทำงาน/การทดสอบหลังเริ่มทำงานอีกครั้งจงใจข้ามชุดทดสอบที่ไม่เกี่ยวข้องสองชุด
  การตรวจสอบแบบ full-stack เหล่านั้นใช้ Python 3.14 ในตอนแรก หลังอัปเดตเป็น 3.15.3 แล้ว
  อิมเมจ Python ทั้งสองรายการผ่านการทดสอบซอร์ส การตรวจสอบ dependency และการทดสอบจริง
  CRUD ผ่าน HTTP ด้วย Gunicorn/การตรวจสอบแบบอ่านอย่างเดียวอีกครั้งบน AMD64
• **การเริ่มต้นระบบ Telemetry**: ตัวส่งออกคอนโซลของดิสโทร Microsoft ที่ติดตั้งไว้
  ส่ง span ของคำขอ Flask จริงขณะออฟไลน์ ไม่มีการทดสอบการส่งออกและการรับข้อมูลของ Azure
  ไม่ได้ทดสอบ การทดสอบ regression ที่เปิดใช้ telemetry ในขั้นติดตามผลพบว่าไม่มี
  span ของ SERVER ก่อนแก้ไขลำดับการนำเข้า framework นอกจากนี้ Node ยังต้องใช้กราฟ dependency ที่สะอาดและ
  เข้ากันได้สำหรับ OpenTelemetry: เวอร์ชัน API ที่ปะปนกันก่อนหน้านี้
  ทำให้ provider ไม่ทำงาน แม้การทดสอบที่ใช้ HTTP เท่านั้นจะผ่านแล้ว lock ที่แก้ไขแล้ว
  สร้างได้โดยไม่มีคำเตือนเรื่อง peer resolution แบบก่อนหน้า และ SDK จริง
  ส่งออกคำขอที่บันทึกไว้ในเครื่องได้แล้ว/รวมถึง span ของ dependency ที่มี trace ID ร่วมกัน
• **โครงสร้างพื้นฐาน**: คำสั่งที่ทำงานเฉพาะในเครื่องเหล่านี้คอมไพล์เทมเพลตหลักทั้งสองรายการ
  และโมดูลบริการของเทมเพลตเหล่านั้นด้วย Bicep 0.48.1:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

คอมไพเลอร์แจ้งเตือน `BCP081` สำหรับ Registry API 2026-11-01 (ชนิดข้อมูลที่ยังไม่มีใน
บันเดิลคอมไพเลอร์ภายในเครื่องนั้น) และแนะนำ Bicep รุ่นใหม่กว่า; ไม่มีเครื่องมือส่วนกลางใดถูก
อัปเดต `git diff --check -- examples/container-app` ผ่าน ตัวตรวจสอบลิงก์แบบออฟไลน์ของที่เก็บข้อมูล
ตรวจสอบ README ทั้งสามไฟล์ที่แก้ไขแล้ว: ลิงก์ภายในเครื่อง 15 รายการ และไม่มี
ข้อผิดพลาด (เรียกใช้ในคอนเทนเนอร์ชั่วคราว เนื่องจากโฮสต์ไม่มี Markdown).
ไม่มีการดำเนินการกับทรัพยากร Azure
การปรับใช้บนคลาวด์ การเผยแพร่ image หรือการตรวจสอบ telemetry แบบเรียลไทม์
ได้ดำเนินการกับตัวอย่างเหล่านี้ การจัดเตรียม/การปรับใช้และการแพร่กระจาย Azure RBAC
ยังคงเป็นการตรวจสอบการผสานรวมแยกต่างหาก

## การล้างข้อมูล

จากไดเรกทอรีตัวอย่าง:

```bash
azd down
```

ตรวจสอบคำสั่งลบและยืนยันว่ากลุ่มทรัพยากรเฉพาะถูกลบแล้ว
อย่าใช้ตัวอย่างเหล่านี้เป็นฐานสำหรับการผลิตโดยไม่ทำการออกแบบและทดสอบเพิ่มเติม

[ดัชนีตัวอย่าง](../README.md) · [หน้าหลักของหลักสูตร](../../README.md) ·
[เอกสาร Container Apps](https://learn.microsoft.com/azure/container-apps/) ·
[รายงานปัญหา](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->