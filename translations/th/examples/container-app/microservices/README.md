# ไมโครเซอร์วิสสองบริการ — Azure Container Apps

**ระดับ:** ปานกลาง · **เวลา:** 45–60 นาทีรวมการตั้งค่า

ตัวอย่างการเรียนรู้นี้ทำการใช้งาน **Node.js API Gateway** และ **บริการผลิตภัณฑ์ Python แบบอ่านอย่างเดียว**  
รวมทั้งโค้ดต้นทาง, ไฟล์ Docker, Bicep, และการตั้งค่า azd
ระบบนี้ไม่ใช่ระบบที่พร้อมใช้งานในสภาพแวดล้อมการผลิต

## สิ่งที่คุณจะได้เรียนรู้

- การปรับใช้สองบริการอย่างอิสระ
- ใช้ FQDN ภายในสำหรับแบ็คเอนด์ผ่าน HTTPS
- ตรวจสอบผลลัพธ์สำเร็จ, ไม่พบ, และบริการไม่พร้อมใช้งาน
- เข้าใจการรายงานข้อมูลประวัติและขอบเขตการปรับขนาดแยกกัน

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

แคตตาล็อกผลิตภัณฑ์ประกอบด้วยผลิตภัณฑ์คงที่ห้ารายการในหน่วยความจำ ไม่มี **ตัวจัดการ POST,  
PUT, หรือ DELETE**, ไม่มีฐานข้อมูล, Service Bus, บริการคำสั่งซื้อ/ผู้ใช้/การแจ้งเตือน,  
โค้ด C# หรือ Go นั่นเป็นแนวคิดพัฒนาต่อไปในอนาคต ไม่ใช่ฟีเจอร์ที่รวมอยู่ในนี้  
เกตเวย์ไม่ได้ทำการตรวจสอบผู้ใช้; การเข้าถึงภายในไม่ใช่ตัวแทนของการอนุญาตการใช้งานแอปพลิเคชัน  

## สิ่งที่ต้องมี

ทำ [API Flask แบบเดี่ยว](../../../../../examples/container-app/simple-flask-api) ให้เสร็จก่อน
ติดตั้ง azd รุ่นเสถียรปัจจุบัน (รุ่นที่ผ่านการตรวจสอบเมื่อ 2026-12-10: 1.40.1), Azure CLI,
และ Docker ที่มี daemon ทำงานอยู่ คุณต้องมีการสมัครใช้งาน Azure และสิทธิ์ในการสร้างทรัพยากร
และกำหนดบทบาท รวมถึงโควตาระดับภูมิภาคของ Container Apps

```bash
azd version
az version
docker info
azd auth login
az login
```

ใช้ subscription เดียวกันในเครื่องมือ CLI ทั้งสอง คำสั่งด้านล่างใช้ Bash  

## ปรับใช้และตรวจสอบ

จากโฟลเดอร์รากของ repository:

```bash
cd examples/container-app/microservices
azd env new microservices-demo
azd up
GATEWAY_URL=$(azd env get-value API_GATEWAY_URL)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
GATEWAY_NAME=$(azd env get-value API_GATEWAY_NAME)
PRODUCT_NAME=$(azd env get-value PRODUCT_SERVICE_NAME)

curl --fail-with-body "${GATEWAY_URL}/health"
curl --fail-with-body "${GATEWAY_URL}/api/products"
curl --fail-with-body "${GATEWAY_URL}/api/products/1"
curl -i "${GATEWAY_URL}/api/products/999"
```

**สำเร็จ:** health 200; list 200 พร้อมผลิตภัณฑ์ **ห้า** รายการ; ผลิตภัณฑ์ 1 เป็น Laptop  
ราคา 999.99 และสต็อก 50; ผลิตภัณฑ์ที่ไม่รู้จักส่งกลับ 404  
คำอธิบายรวมอยู่ในคำตอบ; เวลาประทับต่างกัน  

การจัดเตรียมเริ่มแรกใช้ภาพ hello-world สาธารณะบนพอร์ต 80 เพื่อไม่ให้พยายาม  
ดึงภาพที่ไม่มีอยู่จากรีจิสทรีว่างเปล่า โมดูล Bicep เฉพาะบริการ  
และไฟล์พารามิเตอร์จะถูกแทนที่ด้วยภาพที่สร้างขึ้นและพอร์ต/โพรบของแอปในระหว่าง
`azd deploy` พารามิเตอร์หลักจะเก็บรักษาชื่อภาพที่เผยแพร่ไว้สำหรับการจัดเตรียมในภายหลัง

สำหรับการผสานรวม อินพุตหลักยังคงเป็น `environmentName`, `location`,
`apiGatewayImage`, และ `productServiceImage`. ค่าอิมเมจจะผูกกับ
`SERVICE_API_GATEWAY_IMAGE_NAME` และ `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
พารามิเตอร์บริการใช้ `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, และ `PRODUCT_SERVICE_HOST` เป็นเอาต์พุต ปลายทางรีจิสทรี
คือ `AZURE_CONTAINER_REGISTRY_ENDPOINT`; ส่วนปลายทางการตรวจสอบสาธารณะคือ
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` เป็น URL HTTPS ภายใน
ไม่มีข้อมูลรับรองหรือพารามิเตอร์การจัดเตรียมระบบใหม่ที่ผู้ใช้ระบุ

## บริการและเครือข่าย

| บริการ | จุดสิ้นสุดที่เปิดเผย | ทรัพยากรเริ่มต้น |
|---|---|---|
| Gateway | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 ตัวทำซ้ำ |
| Product | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, 1 GiB, 1–10 ตัวทำซ้ำ |

Product ingress มี `external: false` และ `allowInsecure: false` Bicep ฝัง
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` ลงใน gateway HTTP จะ
เปลี่ยนเส้นทาง; HTTPS ตรงกับ ingress ที่กำหนดไว้ ชื่อ DNS สั้นต้องตรงกับ
**ชื่อแอป Container App จริง** ไม่ใช่คีย์บริการเชิงตรรกะ `product-service`
อย่าพยายามเรียก URL ภายในโดยตรงจากแล็ปท็อปของคุณ

เกตเวย์กำหนด timeout ห้าวินาทีสำหรับการเรียกใช้ผลิตภัณฑ์ รหัสผลิตภัณฑ์ที่ไม่มีอยู่
จะส่งต่อเป็น 404; ความล้มเหลวในการรับส่งข้อมูล/ความล้มเหลวของแบ็กเอนด์ประเภทอื่นจะส่งกลับ 503 เกตเวย์
`/health` ตรวจสอบเฉพาะเกตเวย์ ไม่ได้ตรวจสอบความพร้อมใช้งานของแบ็กเอนด์
การตอบกลับจะไม่เปิดเผยที่อยู่แบ็กเอนด์หรือรายละเอียดข้อยกเว้น JSON ที่มีรูปแบบไม่ถูกต้อง
จะส่งกลับ 400, เนื้อหา JSON ที่มีขนาดใหญ่เกินไปจะส่งกลับ 413 และเส้นทางที่ไม่รู้จักจะส่งกลับ JSON 404

## ไฟล์และการกำหนดค่า

```text
azure.yaml
infra/main.bicep
infra/main.parameters.json
infra/abbreviations.json
infra/core/container-apps-environment.bicep
infra/core/monitor.bicep
infra/app/api-gateway.bicep
infra/app/api-gateway.parameters.json
infra/app/product-service.bicep
infra/app/product-service.parameters.json
src/api-gateway/{app.js,app.test.js,telemetry.test.js,package.json,package-lock.json,Dockerfile}
src/product-service/{main.py,requirements.txt,Dockerfile}
```

การปรับขนาด CPU/หน่วยความจำ พอร์ต และโพรบถูกตั้งค่าใน `infra/app/*.bicep` เปลี่ยนไฟล์เหล่านั้น
และเรียก `azd up` เพื่อใช้โครงสร้างพื้นฐานและปรับใช้ใหม่ ไม่มี
พารามิเตอร์ตัวแปรสภาพแวดล้อม `GATEWAY_MAX_REPLICAS` ในตัวอย่างนี้

สำหรับการเปลี่ยนแปลงเฉพาะโค้ด:

```bash
azd deploy product-service
azd deploy api-gateway
```

อิมเมจ Node ใช้ Node 26 LTS; อิมเมจ Python ใช้ Python 3.15 ซึ่งตรงตามข้อกำหนดของ
Microsoft OpenTelemetry 1.6.0 `Python >=3.10` ซึ่งทั้งสองทำงานในฐานะผู้ใช้ที่ไม่ใช่ root และผูกกับ
`0.0.0.0`. โพรบ Ingress/ใช้พอร์ต 8080 (เกตเวย์) และ 8000 (ผลิตภัณฑ์), ตามลำดับ
การดึงอิมเมจส่วนตัวใช้ managed identity แยกกัน โดยกำหนดขอบเขตไว้ที่รีจิสทรี `AcrPull`,
ไม่ใช่รหัสผ่านผู้ดูแลระบบรีจิสทรี บัญชีผู้ดูแลระบบรีจิสทรีถูกปิดใช้งาน

สำหรับการทดสอบรีเกรสชันของซอร์ส ให้ใช้ Python 3.15 และ Node.js 26.12.1 หรือเวอร์ชัน 26.x ที่ใหม่กว่าในเครื่องของคุณ:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

ผลที่คาดหวัง: การทดสอบผลิตภัณฑ์หกรายการและผลการทดสอบ Node แปดรายการผ่าน การทดสอบ Gateway
ทดสอบแบ็กเอนด์สำหรับทดสอบในเครื่อง รวมถึงกรณีหมดเวลา การตัดการเชื่อมต่อ ข้อผิดพลาด 500 จากแบ็กเอนด์
ข้อผิดพลาด 404, ID ที่ไม่ถูกต้อง, JSON ที่มีรูปแบบไม่ถูกต้อง และอินพุตที่มีขนาดใหญ่เกินไป การทดสอบเหล่านี้ไม่ต้องใช้
ข้อมูลรับรอง Azure การทดสอบการถดถอยของ telemetry ที่เปิดใช้งานยังทดสอบ SDK จริงใน
โปรเซสใหม่ โดยบันทึก spans ไว้ในเครื่องแทนการส่งไปยัง Azure
ดู [คู่มือการทดสอบเวอร์ชันและ HTTP](../README.md#versions-and-local-regression-checks)
สำหรับรุ่นเสถียรที่แน่นอน แหล่งที่มาอย่างเป็นทางการ และอาร์กิวเมนต์สำหรับบิลด์ที่ใช้ package mirror ซึ่งเป็นตัวเลือกเสริม

## การพัฒนาในเครื่องด้วย Docker

รันจากไดเรกทอรีตัวอย่างนี้ ใช้เครือข่ายที่กำหนดเองโดยผู้ใช้ **ไม่ใช่ `localhost`
จากคอนเทนเนอร์หนึ่งไปยังอีกคอนเทนเนอร์หนึ่ง**

```bash
docker network create azd-microservices-demo
docker build -t local-product ./src/product-service
docker build -t local-gateway ./src/api-gateway
docker run -d --name azd-product --network azd-microservices-demo \
  -p 127.0.0.1:8001:8000 local-product
docker run -d --name azd-gateway --network azd-microservices-demo \
  -p 127.0.0.1:8080:8080 -e PRODUCT_SERVICE_URL=http://azd-product:8000 local-gateway
curl --fail-with-body http://localhost:8080/api/products
```

ที่คาดหวัง: ผลิตภัณฑ์ห้ารายการ HTTP ใช้เฉพาะสำหรับเครือข่าย Docker ในเครื่องนี้เท่านั้น

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## การตรวจสอบ

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` เปิดมุมมองพอร์ทัล แต่ไม่ได้สตรีมบันทึกเทอร์มินัล
Node SDK ต้องเริ่มทำงาน **ก่อนโหลด Express และ Axios**. Application
Insights 3.17.1 รองรับ runtime Node.js 26.15.0 ที่ผ่านการทดสอบ (engine ของ Node 26
มีช่วงเวอร์ชันเป็น `^26.12.1`). การกำหนด overrides ของ npm จงใจคง exporter ไว้ที่
`1.0.0-beta.47`, ซึ่งตรงกับ dependency ของ Azure Monitor 1.21.0 และ OpenTelemetry API
ที่ `1.9.1`, ซึ่งอยู่ในช่วง peer ของ SDK 2.x ส่วน Exporter `beta.48` นำเข้า dependencies ของ SDK 3.x; การอนุญาตให้ API ทั้งสองรุ่นอยู่ในกราฟนี้ทำให้เกิดการลงทะเบียน
ผิดพลาดและตัวให้บริการ tracer แบบ no-op
คงข้อจำกัดด้านความเข้ากันได้นี้ไว้จนกว่า
การอัปเดต SDK จะผ่านการทดสอบ regression ของ telemetry ที่เปิดใช้งาน
การ override HTTP instrumentation กำหนดเวอร์ชันของ `@opentelemetry/instrumentation-http` เป็นเวอร์ชัน
`0.222.0` เพื่อแก้ไข [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
รุ่นนี้ปกปิดพารามิเตอร์ query ที่ทราบว่าอ่อนไหว เช่น URL ที่ลงนามซึ่งมี
ข้อมูลรับรอง โดยนำออกจาก span ของคำขอขาเข้า การทดสอบ regression ของ telemetry ตรวจสอบการปกปิดนี้
โดยยังคงพารามิเตอร์ query ที่ไม่อ่อนไหวไว้

SDK ของ Node รวบรวมคำขอจากเกตเวย์/และ dependency ต่าง ๆ Python ใช้
`microsoft-opentelemetry` distro ที่รองรับ ไม่ใช่ OpenCensus ที่เลิกใช้แล้ว ก่อนสร้าง Flask
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
จะกำหนดค่าการตรวจวัดคำขอ Flask โดยอัตโนมัติ รวมถึงการตรวจวัด dependency ที่รองรับ
และบันทึกของแอปพลิเคชัน ให้นำเข้า `Flask` **หลังจาก** การเรียกนั้น:
ตัว instrumentor จะแทนที่ `flask.Flask`, ดังนั้นการนำเข้าก่อนหน้า `from flask import Flask`
จะคงคลาสที่ไม่ได้รับการติดตั้งเครื่องมือไว้ แม้ว่าการบันทึกและ dependency ของ HTTP จะทำงานได้ก็ตาม
distro จะอ่านค่า
`APPLICATIONINSIGHTS_CONNECTION_STRING` จาก environment ซึ่งถูกแทรกเป็น
secret ของ Container Apps โดย Bicep จะไม่มีการเริ่ม telemetry exporter เมื่อไม่มีค่านั้น
ดังนั้นการทดสอบในเครื่องจึงทำงานได้โดยไม่เชื่อมต่อเครือข่าย การตรวจวัดของ Node และ Python ควร
ส่งต่อ trace context มาตรฐาน ส่วนการรับข้อมูลเข้า Azure และการเชื่อมโยงข้ามบริการ
ยังต้องตรวจสอบในการปรับใช้

สแปน HTTP SERVER ขาเข้าควรถูกบันทึกลงใน `requests`; ส่วนสแปน HTTP CLIENT ขาออก
สแปนจะถูกบันทึกลงใน `dependencies`. Python `logger.info` ข้อความจะถูกบันทึกลงใน `traces`,
ไม่ใช่ `requests`, แม้ข้อความจะระบุว่า “Request” ก็ตาม ส่วน Gateway `console.log`
ข้อความยังคงเป็นบันทึก stdout; telemetry ของคอนโซลไม่ได้เปิดใช้งาน การสุ่มตัวอย่างและ
ความล่าช้าในการนำเข้าข้อมูลทำให้จำนวนแถวในตารางเหล่านี้อาจไม่เท่ากัน
รันไทม์ที่ไม่ได้กำหนดค่า `OTEL_SERVICE_NAME` จะสร้าง role สำรอง เช่น
`unknown_service:python3.15`; เพียงเท่านี้ไม่ได้หมายความว่าการติดตามคำขอมีปัญหา
ขณะนี้ตัวแปรรันไทม์ดังกล่าวไม่ได้ถูกเพิ่มเข้ามาโดย Bicep หรือแมปมาจาก azd env

ใน Application Insights Logs สร้างคำขอและตรวจสอบ:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

สำหรับข้อความแอปพลิเคชัน Python:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

อนุญาตความล่าช้าในการนำเข้าและการสุ่มตัวอย่าง อย่าคาดหวังจำนวนคำขอที่แน่นอนหรือ
ความหน่วงที่รับประกัน ไม่มีการตั้งค่าแจ้งเตือนหรือแดชบอร์ดที่กำหนดเอง

## แบบฝึกหัดใช้งานจริง

### แบบฝึกหัด 1: แก้ไขแคตตาล็อก

**จุดเริ่มต้น:** `src/product-service/main.py`.
**เป้าหมาย:** ตรวจสอบการปรับใช้บริการอย่างอิสระ.
เปลี่ยนสต็อกของ Laptop จาก 50 เป็น 49 ในรายการ `products` ที่กำหนดไว้, รัน
`azd deploy product-service`, แล้วร้องขอ `${GATEWAY_URL}/api/products/1`.

**เกณฑ์ความสำเร็จ / วิธีแก้ไข:** HTTP 200 พร้อม `"stock":49`. กู้คืน 50 และปรับใช้ซ้ำ
**ปัญหาทั่วไป:** แก้ไขเกตเวย์แทนบริการที่เป็นเจ้าของแค็ตตาล็อก
สิ่งนี้เปลี่ยนแปลงข้อมูลต้นทาง ไม่ใช่ฐานข้อมูลสินค้าคงคลังถาวร

### แบบฝึกหัด 2: ตรวจสอบการกำหนดค่าสำเนา

**จุดเริ่มต้น:** `infra/app/product-service.bicep`.
**เป้าหมาย:** สังเกตการเปลี่ยนแปลงของโครงสร้างพื้นฐานโดยไม่ต้องเดาเรื่องการปรับขนาดอัตโนมัติ
เปลี่ยน `minReplicas: 1` เป็น `minReplicas: 2`, รัน `azd up`, จากนั้น:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**เกณฑ์ความสำเร็จ:** กำหนดค่าน้อยสุดเป็น 2 และค่าสูงสุดยังคงเป็น 10
คืนค่าน้อยสุดเป็น 1 และรัน `azd up`
**ปัญหาทั่วไป:** `azd deploy` เพียงอย่างเดียวไม่ทำการเปลี่ยนแปลงโครงสร้างพื้นฐานที่ใช้ร่วมกันซึ่งไม่ได้เกี่ยวข้อง
หลีกเลี่ยงการตั้งค่า `maxReplicas` เป็นศูนย์เพื่อจำลองความล้มเหลว
สิ่งนี้เป็นการตรวจสอบการกำหนดค่า ไม่ใช่การทดสอบโหลดหรือการรับประกันจำนวนสำเนาที่รวดเร็วในทันที

### แบบฝึกหัดที่ 3: ทดสอบการจัดการบริการที่ไม่พร้อมใช้ในเครื่องท้องถิ่น

**จุดเริ่มต้น:** คอนเทนเนอร์ Docker ทั้งสองด้านบนกำลังทำงานอยู่
**เป้าหมาย:** แยกแยะความล้มเหลวของแบ็คเอนด์จากสินค้าที่หายไป
หยุดเพียงคอนเทนเนอร์ผลิตภัณฑ์เท่านั้น:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**เกณฑ์ความสำเร็จ:** ขณะที่หยุดใช้งาน gateway จะส่งกลับ 503 พร้อมกับ
`"error":"Product service unavailable"`; หลังจากรีสตาร์ท รายการจะส่งกลับ 200
ลองใหม่หลังจากหน่วงเวลาการเริ่มต้นเล็กน้อยถ้าจำเป็น
**ปัญหาทั่วไป:** หยุด gateway จะทดสอบความล้มเหลวที่แตกต่างออกไป (ไม่มีการตอบกลับ HTTP)

## ค่าใช้จ่ายและช่องว่างในผลิตภัณฑ์

ค่าเริ่มต้นของจำนวนสำเนาขั้นต่ำจะทำให้คอมพิวต์ทำงานอยู่ Registry และการตรวจสอบยังมีค่าใช้จ่าย
ไม่มีการยืนยันค่าคงที่รวม $50/เดือน: ประมาณ CPU/หน่วยความจำตามภูมิภาค,
ชั่วโมงสำเนา, การร้องขอ, registry และการเก็บรักษาบันทึกใน
[เครื่องคำนวณราคา Azure](https://azure.microsoft.com/pricing/calculator/).
ลบทรัพยากรการเรียนรู้ทันที

งานสำหรับใช้งานจริงครอบคลุมการยืนยันตัวตน/การอนุญาต การจัดการตัวตนที่มีขอบเขต
ข้อมูลถาวร การตรวจสอบอินพุต/การตรวจสอบคำตอบกลับ การยืนยันความสามารถในการสังเกตระบบ
โหลด/การทดสอบความล้มเหลว CI/CD การแจ้งเตือน และขั้นตอนการกู้คืน การเพิ่มระบบสั่งซื้อ
บริการ คิว หรือฐานข้อมูลเป็นงานพัฒนาแยกต่างหาก ไม่ใช่สิ่งที่ทำเสร็จแล้ว
แบบฝึกหัดหรือฟีเจอร์ที่มีให้ใช้งานอยู่แล้วที่นี่

## การแก้ไขปัญหาและการล้างข้อมูล

- **ไม่พบอิมเมจระหว่างการจัดเตรียมครั้งแรก:** การบูตสแตรปควรใช้อิมเมจสาธารณะ;
  ตรวจสอบค่าเริ่มต้นของพารามิเตอร์อิมเมจหลักและการแมปของโมดูลการติดตั้งใช้งาน
- **ผลิตภัณฑ์ 503 รายการ:** ตรวจสอบบันทึกของผลิตภัณฑ์ รุ่นของอิมเมจ และ URL HTTPS ภายในที่แทรกเข้ามา
- **404 เส้นทางที่ไม่คาดคิด:** API ของผลิตภัณฑ์เป็นแบบอ่านอย่างเดียว ให้ตรวจสอบเส้นทาง ไม่ใช่ตัวจัดการ CRUD ที่ไม่มีอยู่
- **ไม่มีข้อมูลเทเลเมทรี:** ตรวจสอบสตริงการเชื่อมต่อขณะรันโดยไม่เปิดเผยค่า และ
  เผื่อเวลาสำหรับการนำเข้าข้อมูลล่าช้า ยืนยันว่าตัวแปรสภาพแวดล้อมของสตริงการเชื่อมต่อ
  มีอยู่ก่อนเริ่มต้นระบบ; การรันในเครื่องตั้งใจปิดใช้เทเลเมทรีไว้
  เริ่มต้น SDK ก่อนนำเข้าเฟรมเวิร์ก และติดตั้งไฟล์ล็อกที่คอมมิตไว้
  ด้วย `npm ci`; API ของ OpenTelemetry ต่างรุ่นกันอาจปิดใช้
  Node provider ได้โดยไม่แจ้งให้ทราบ การบันทึก trace เพียงอย่างเดียวไม่ได้ยืนยันว่ามีการเก็บข้อมูล instrumentation ของคำขอ Flask

จากไดเรกทอรีตัวอย่างนี้:

```bash
azd down
```

ตรวจสอบคำขอลบและยืนยันว่ากลุ่มทรัพยากรที่จัดสรรมาถูกลบแล้ว

[ก่อนหน้า: Flask API](../../../../../examples/container-app/simple-flask-api) · [ถัดไป: แอปฐานข้อมูล](../../../../../examples/database-app) ·
[การพัฒนา AI](../../../docs/chapter-02-ai-development/README.md) ·
[หน้าหลักของหลักสูตร](../../../README.md) · [รายงานปัญหา](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->