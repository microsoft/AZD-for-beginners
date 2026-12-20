# Flask และ Azure SQL บน App Service

**ระดับ:** ระดับกลาง · **เวลา:** 30–60 นาทีหลังจากทำตามข้อกำหนดเบื้องต้น

ปรับใช้ Flask API แบบอ่านอย่างเดียวด้วย Azure Developer CLI (`azd`). ตัวอย่างนี้ใช้
โทเค็น Microsoft Entra แทนรหัสผ่าน SQL ข้อมูลประจำตัวที่มีการจัดการคือข้อมูลประจำตัว Azure
ที่กำหนดให้กับแอปพลิเคชันของคุณ โดย Azure จะจัดเตรียมข้อมูลรับรองให้

ไฟล์ **Dockerfile เดียวกันนี้ทำงานได้ทั้งในเครื่องและใน Linux App Service**. ต่างจากการปรับใช้จากซอร์สโค้ดแบบ/ZIP
การติดตั้งนี้จะติดตั้งไดรเวอร์ระบบ ODBC ของ Microsoft SQL ตัวจริง รวมถึง
แพ็กเกจ Python โดยไม่จำเป็นต้องใช้รหัสผ่าน คีย์ API หรือข้อมูลรับรองผู้ดูแลระบบของรีจิสทรี
ใดๆ

## สิ่งที่คุณจะได้เรียนรู้

คุณจะจัดเตรียมโครงสร้างพื้นฐาน เริ่มต้นฐานข้อมูลในฐานะ
ผู้ดูแลการปรับใช้ แล้วเรียกใช้ API ด้วยข้อมูลประจำตัวแบบอ่านอย่างเดียวที่แยกต่างหาก

คุณจะแยกแยะกรณีที่ไม่พบผลิตภัณฑ์ (404) จากกรณีฐานข้อมูลขัดข้อง (503 ที่
เอนด์พอยต์ตรวจสอบความพร้อม)และเรียกใช้การทดสอบในเครื่องได้โดยไม่ต้องมีการสมัครใช้งาน Azure.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

ทรัพยากร: กลุ่มทรัพยากรเฉพาะ, แผน App Service สำหรับ Linux ระดับ B1, Web App แบบคอนเทนเนอร์,
Azure Container Registry ระดับ Basic, managed identity ที่กำหนดโดยผู้ใช้, SQL ที่ใช้ Entra เท่านั้น
เซิร์ฟเวอร์, ฐานข้อมูล SQL ระดับ Basic ขนาด 2 GB, Application Insights และ Log Analytics

## สิ่งที่ต้องมีล่วงหน้า

สำหรับการติดตั้งใช้งาน ให้ติดตั้งเครื่องมือด้านล่าง Docker ต้องทำงานโดยใช้คอนเทนเนอร์ Linux
Python บนโฮสต์ใช้เฉพาะ hook สำหรับการติดตั้งใช้งานที่เป็นไลบรารีมาตรฐานเท่านั้น จึงไม่จำเป็นต้องมี
Flask, pyodbc หรือไดรเวอร์ ODBC ที่ติดตั้งไว้ในเครื่อง

ใช้ **บัญชี Azure, tenant และ subscription เดียวกัน** สำหรับ `az` และ `azd`.
เทมเพลตเริ่มต้นคาดหวังให้ผู้ใช้ที่เป็นมนุษย์ทำการปรับใช้ ไม่ใช่ service principal สำหรับ CI

• **Azure Developer CLI:** เวอร์ชันเสถียร `azd` **1.40.1 หรือใหม่กว่า**, พร้อมรองรับการปรับใช้คอนเทนเนอร์ด้วย App Service
• **Azure CLI:** ลงชื่อเข้าใช้ด้วยข้อมูลระบุตัวตนที่สามารถเป็นผู้ดูแลระบบ SQL Entra ได้
• **Docker:** สร้างและเรียกใช้ Linux `amd64` คอนเทนเนอร์ รวมถึงบนเครื่องพัฒนาที่ใช้ ARM
• **Python:** Python 3.10+ บนเครื่องโฮสต์สำหรับ hooks ส่วนอิมเมจแอปพลิเคชันใช้ **3.15.3**, รุ่นเสถียรล่าสุดที่ตรวจสอบแล้วเมื่อ 2026-12-10
• **PowerShell 7:** จำเป็นสำหรับ hooks ของ azd บน Windows ส่วน hooks แบบ POSIX ใช้ `sh` และ `python3`.
• **สิทธิ์ Azure:** การสร้างทรัพยากร รวมถึง `Microsoft.Authorization/roleAssignments/write`, เช่น Contributor และ Role Based Access Control Administrator ในขอบเขตการปรับใช้ การจัดเตรียมจะกำหนด AcrPull ที่มีขอบเขตเป็น ACR ให้กับแอป และ AcrPush ให้กับผู้ปรับใช้
• **เครือข่าย:** ทราบที่อยู่ IPv4 ขาออกสาธารณะของเครื่องของคุณ VPN หรือพร็อกซีขององค์กรอาจเปลี่ยนที่อยู่ที่ SQL มองเห็น

```powershell
azd version
az version
docker version
azd auth login
az login
```

ดีเพนเดนซีของ Python ถูกกำหนดให้ใช้รุ่นเสถียรที่ตรวจสอบเมื่อวันที่ 2026-12-10:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 และ
microsoft-opentelemetry 1.6.0 อิมเมจใช้ Debian 13 (Trixie), ซึ่งได้รับการสนับสนุนโดย
Microsoft ODBC Driver 18 และติดตั้ง `msodbcsql18` แพ็กเกจปัจจุบันจาก
คลังแพ็กเกจ Debian 13 ของ Microsoft การบิลด์ยอมรับ EULA ของไดรเวอร์ดังกล่าว
โดยค่าเริ่มต้น การบิลด์ Docker ใช้ดัชนี PyPI สาธารณะ; `PYTHON_PACKAGE_INDEX` เป็น
อาร์กิวเมนต์การบิลด์ที่ไม่บังคับ สำหรับมิเรอร์แพ็กเกจ HTTPS ที่องค์กรเชื่อถือ
ห้ามใส่ข้อมูลรับรองของมิเรอร์ในอาร์กิวเมนต์การบิลด์เด็ดขาด

## ปรับใช้และเริ่มต้น

คำสั่งต่อไปนี้ใช้ PowerShell จากไดเรกทอรีรากของ repository โดยให้ใช้ข้อมูลของคุณเอง
เป็นที่อยู่ IPv4 สาธารณะและเก็บไว้เป็นส่วนตัว; อย่าวางข้อมูลบัญชีหรือโทเค็นลงใน
Git, รายงานปัญหา หรือบันทึก `azd` จัดเก็บค่าตัวแปรสภาพแวดล้อมไว้ในตำแหน่งที่ถูกละเว้น `.azure`
ไดเรกทอรี

การจัดเตรียมจะเปลี่ยนแปลงทรัพยากร Azure และสร้างการกำหนดบทบาทตามที่ระบุไว้ในเอกสาร
ตรวจสอบเทมเพลตและผลกระทบด้านค่าใช้จ่ายก่อนเรียกใช้

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

เลือกภูมิภาคที่รองรับเมื่อระบบแจ้งให้เลือก `AZURE_PRINCIPAL_ID`, ซึ่ง azd เป็นผู้ระบุ,
จะกลายเป็นผู้ดูแลระบบ SQL Entra โดยปิดใช้งานการรับรองความถูกต้องด้วยรหัสผ่าน SQL
การจัดเตรียมจะทิ้งการอ้างอิงอิมเมจคอนเทนเนอร์ไว้ในสถานะรอดำเนินการ โดยเว็บไซต์จะเริ่มให้บริการ
แอปพลิเคชันก็ต่อเมื่อ `azd deploy` สร้าง พุช และเลือกอิมเมจของแอปพลิเคชัน

ตัว `postprovision` ฮุก:

1. สร้างสำเนาอิมเมจแอปพลิเคชันในเครื่องที่ติดแท็กไม่ซ้ำกัน
2. รับโทเค็นการเข้าถึงที่กำหนดขอบเขต SQL จากเซสชัน Azure CLI โดยใช้
   การสมัครใช้งานที่จัดเตรียมไว้
3. ส่งโทเค็นนั้นไปยังคอนเทนเนอร์อายุสั้นผ่าน **stdin**, ไม่ใช่อาร์กิวเมนต์คำสั่ง
   ไฟล์สภาพแวดล้อม เลเยอร์อิมเมจ หรือเอาต์พุตการนำไปใช้งาน
4. สร้าง `dbo.products` และเพิ่มข้อมูลเริ่มต้นห้าแถวเฉพาะเมื่อไม่มีข้อมูลในตาราง
5. สร้างผู้ใช้ฐานข้อมูลแบบ contained สำหรับ managed identity ของแอป และมอบสิทธิ์
   **SELECT บน `dbo.products` เฉพาะ**. การสร้างโดยระบุ SID อย่างชัดเจนช่วยหลีกเลี่ยงการต้องใช้
   สิทธิ์อ่านไดเรกทอรีสำหรับข้อมูลประจำตัวของเซิร์ฟเวอร์ SQL สำหรับ `TYPE = E`
   managed identity นั้น SID นี้จะเข้ารหัส **client ID**, ไม่ใช่
   object/principal ID ของข้อมูลประจำตัว โดย hook จะอ่านค่า `WEB_IDENTITY_CLIENT_ID`; ส่วนแอปจะเลือก
   ข้อมูลประจำตัวเดียวกันผ่าน `AZURE_CLIENT_ID`. Principal ID ยังคงใช้ได้สำหรับ
   การกำหนดบทบาท Azure แต่ห้ามนำมาใช้เป็น SID ของ SQL
6. คอมมิตแบบอะตอมมิก หรือย้อนกลับเมื่อเกิดข้อผิดพลาด จากนั้นนำคอนเทนเนอร์และ
   อิมเมจที่ติดแท็กไม่ซ้ำกันออก ล็อกแอปพลิเคชันแบบทรานแซกชันจะจัดลำดับการทำงานของการเริ่มต้นระบบ
   การจัดการธุรกรรมยังคงเป็นหน้าที่ของ ODBC (`autocommit=False` และ
   `commit()`/`rollback()`); ไม่มีการเพิ่มคำสั่ง SQL `BEGIN TRANSACTION` เพิ่มเติม
   บันทึกความสำเร็จหลังจากคอมมิตและปิดการเชื่อมต่อเสร็จสมบูรณ์แล้วเท่านั้น

แอปจะไม่เริ่มต้นสคีมาหรือเพิ่มข้อมูลตั้งต้นเมื่อเริ่มทำงาน และไม่มีสิทธิ์ DDL/เขียน
สิทธิ์ Gunicorn ทำหน้าที่ให้บริการคำขอเท่านั้น Bootstrap จะลองใหม่สักครู่เพื่อรอ SQL
พร้อมใช้งาน หากล้มเหลว ให้ตรวจสอบข้อมูลประจำตัว CLI ของคุณ ผู้ดูแลระบบ SQL Entra และ
ที่อยู่ไฟร์วอลล์ จากนั้นลองอีกครั้ง:

```powershell
azd hooks run postprovision
azd deploy
```

การลบ/การแทนที่ข้อมูลประจำตัวของแอปพลิเคชันจะไม่แมปผู้ใช้ที่มีอยู่ใหม่โดยไม่แจ้งให้ทราบ
ผู้ใช้ SQL: การเริ่มต้นระบบจะล้มเหลวเพื่อให้ผู้ดูแลระบบตรวจสอบผู้ใช้รายนั้นก่อน
การย้ายจากเวอร์ชันเก่าของตัวอย่างนี้ที่ใช้รหัสผ่านควรใช้
**สภาพแวดล้อม azd ใหม่**; การแปลงการตรวจสอบสิทธิ์และผู้ใช้ของเซิร์ฟเวอร์ที่มีอยู่
เป็นการย้ายระบบด้านการดูแลระบบที่แยกต่างหาก

## ตรวจสอบ API ที่นำขึ้นใช้งานแล้ว

หลังการติดตั้งใช้งาน ให้เรียกใช้ endpoint ด้านล่าง API ไม่มี UI สำหรับเบราว์เซอร์หรือเส้นทางสำหรับเขียน
ข้อมูล ตารางที่ว่างเปล่าถือว่าใช้ได้; ในฐานข้อมูลที่ยังไม่เคยใช้งาน คุณควรเห็นผลิตภัณฑ์ห้ารายการ
ผลิตภัณฑ์

`/health` ตรวจสอบว่าแอปสามารถสืบค้น **ตาราง products จริง**, ไม่ใช่แค่
เปิดการเชื่อมต่อ ดังนั้นจึงตรวจพบกรณีที่ไม่มีสคีมาและไม่มีสิทธิ์ SELECT
รวมถึงความล้มเหลวในการเชื่อมต่อด้วย

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

คาดหวัง: home 200; health 200 พร้อม `status: healthy`; สินค้าห้ารายการ; Laptop ราคา
1299.99; ID ที่ไม่มีอยู่ส่งคืน 404 ความล้มเหลวของฐานข้อมูลส่งคืน health 503 และ query 500,
พร้อมข้อผิดพลาดทั่วไปที่ไม่เปิดเผยข้อมูลการเชื่อมต่อ/รายละเอียดบัญชี

## การตรวจสอบความถูกต้องในเครื่องโดยไม่ใช้ Azure

คำสั่งเหล่านี้สร้าง runtime จริงและเรียกใช้การทดสอบหน่วยของไลบรารีมาตรฐาน
การทดสอบจำลองการเชื่อมต่อ SQL และข้อมูลรับรอง, **ไม่ใช่** การกำหนดเส้นทางของ Flask หรือการตอบสนอง
การซีเรียลไลซ์ ไม่มีการเข้าสู่ระบบ Azure, บริการ SQL, secret หรือปลายทาง telemetry ใดที่
จำเป็น

ฟิกซ์เจอร์ HTTP ด้านล่างเป็น **SQL ที่จำลองขึ้นอย่างชัดเจน**: โดยตรวจสอบ Gunicorn และ
สัญญา HTTP ไม่ใช่การยืนยันตัวตน Azure SQL หรือไวยากรณ์ SQL ไฟล์ทดสอบไม่รวมอยู่
ในอิมเมจแอปพลิเคชัน

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

สำหรับการตรวจสอบ HTTP smoke test ในเครื่องขณะทำงานจริง ให้เลือกชื่อคอนเทนเนอร์ที่ไม่ซ้ำกันและพอร์ตที่ยังไม่ได้ใช้งาน:

```powershell
$Name = "database-app-mock-$([guid]::NewGuid().ToString('N').Substring(0,12))"
docker run -d --platform linux/amd64 --name $Name -p 127.0.0.1:18080:8000 `
  --mount "type=bind,source=$Sample\tests,target=/tests,readonly" `
  database-app:local gunicorn --bind 0.0.0.0:8000 --pythonpath /app `
  --chdir /tests mock_wsgi:application
try {
    curl.exe --fail-with-body http://127.0.0.1:18080/health
    curl.exe --fail-with-body http://127.0.0.1:18080/products
} finally {
    docker rm -f $Name
}
```

รอสักครู่ให้ Gunicorn เริ่มทำงานก่อนส่งคำขอ หากต้องการตรวจสอบความล้มเหลว ให้
รันอิมเมจตามปกติ **โดยไม่มีการตั้งค่า SQL**: `/` ยังคงเป็น 200 และ `/health`
ส่งกลับ 503 โดยตั้งใจให้ไม่มีสวิตช์ขณะรันที่เปิดใช้งานฐานข้อมูลจำลอง

คอมไพล์โครงสร้างพื้นฐานโดยไม่ต้องจัดเตรียมทรัพยากร:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## การพัฒนาในเครื่องด้วย SQL จริง

ใช้ Python 3.15 และ Microsoft ODBC Driver 18 ที่ติดตั้งไว้สำหรับการพัฒนาแบบเนทีฟ
แอปจะใช้ข้อมูลประจำตัว Azure CLI ของคุณเมื่อ `AZURE_CLIENT_ID` ไม่ได้ตั้งค่า Azure จะกำหนดค่า
ตัวแปรนั้นให้เป็นข้อมูลประจำตัวของ managed identity ที่กำหนดไว้ในคอนเทนเนอร์ที่นำไปใช้งาน

ลงชื่อเข้าใช้ในฐานะผู้ดูแลระบบ SQL Entra ที่จัดเตรียมไว้ หรือให้ผู้ดูแลระบบ
สร้างผู้ใช้สำหรับนักพัฒนาแยกต่างหากพร้อมสิทธิ์ฐานข้อมูลที่เหมาะสม ตรวจสอบให้แน่ใจว่า
กฎไฟร์วอลล์สำหรับนักพัฒนาตรงกับที่อยู่ขาออกปัจจุบันของคุณ

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` เป็นการอ้างอิง, **ไม่ได้โหลดโดยอัตโนมัติ**. แอปจะสร้าง
สตริงการเชื่อมต่อที่เข้ารหัสจากชื่อโฮสต์/และการตั้งค่าฐานข้อมูลที่แยกต่างหาก พร้อมจัดเตรียม
โทเค็นการเข้าถึง Entra ใหม่สำหรับการเชื่อมต่อแต่ละครั้ง โดยปิดใช้งานการทำพูล ODBC เพื่อให้
การเชื่อมต่อที่ยืนยันตัวตนด้วยโทเค็นซึ่งปิดไปแล้วจะไม่ถูกนำกลับมาใช้โดยไม่คาดคิด

## การตรวจสอบและแก้ไขปัญหา

แอปพลิเคชันใช้ **Microsoft OpenTelemetry Distro**, ซึ่งขณะนี้แนะนำโดย
Microsoft Learn สำหรับการทำ instrumentation ของ Python ใหม่และการย้ายจาก OpenCensus
โดยเริ่มต้นทำงานก่อน Flask และเลือกเฉพาะ `database_app` ตัวบันทึก
การตั้งค่า Application Insights จัดเตรียมผ่านโครงสร้างพื้นฐาน ไม่ได้ commit
สตริงการเชื่อมต่อหรือเอาต์พุตการปรับใช้ที่พิมพ์ออกมา

การวัดระยะไกลของคำขอ Flask โดยอัตโนมัติและบันทึกแอปพลิเคชันที่ระบุชื่อจะเปิดใช้งานเมื่อ
`APPLICATIONINSIGHTS_CONNECTION_STRING` มีอยู่ การดำเนินการนี้ **ไม่** ได้กำหนดค่า
การตรวจสอบ SQL, สแปนการพึ่งพา SQL, การแจ้งเตือน หรือเครือข่ายส่วนตัว การทดสอบในเครื่อง
จะปิดการวัดระยะไกลไว้ อย่าเริ่มต้นดิสโทร Microsoft และ Azure Monitor
ทั้งสองตัวในโปรเซสเดียวกัน หรือเปิดใช้การตรวจวัดอัตโนมัติของ App Service ซ้ำซ้อน

หลังจากส่งคำขอแล้ว ให้ตรวจสอบ Logs ของ Application Insights โดยเผื่อเวลาสำหรับการนำเข้าข้อมูล:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **การ deploy อิมเมจล้มเหลว:** ตรวจสอบเวอร์ชัน azd, Docker, เอาต์พุต endpoint ของ ACR และการเผยแพร่การกำหนดบทบาทของ registry แล้วลองใหม่ `azd deploy` หลังจากเผยแพร่แล้ว; อย่าเปิดใช้รหัสผ่านผู้ดูแลระบบของ registry
• **ข้อผิดพลาด ODBC:** อิมเมจติดตั้ง Driver 18 และ `libgssapi-krb5-2`. การพัฒนาแบบ native จำเป็นต้องใช้ไดรเวอร์ที่รองรับตัวเดียวกัน การติดตั้ง pyodbc เพียงอย่างเดียวไม่เพียงพอ
• **Bootstrap ล้มเหลว:** ยืนยันว่าอัตลักษณ์ CLI และ subscription ตรงกับ azd ตรวจสอบ `SQL_CLIENT_IP`, แล้วเรียกใช้ hook อีกครั้ง โดย hook ตั้งใจระงับข้อยกเว้นจากข้อมูลรับรองดิบ/ของไดรเวอร์
  ข้อผิดพลาดจะแสดงเฉพาะ SQLSTATE และรหัสข้อผิดพลาด SQL ที่เป็นตัวเลขเท่านั้น ไม่แสดงข้อความของไดรเวอร์
  ข้อความ SQLSTATE `42000` พร้อมรหัส SQL `40615` บ่งชี้ว่าถูกปฏิเสธโดยไฟร์วอลล์ SQL
  บริการ echo-IP ผ่าน HTTPS ที่เข้าถึงผ่านพร็อกซีอาจรายงาน IP สาธารณะที่แตกต่างจาก
  IP ขาออกที่ใช้โดยการเชื่อมต่อ/TDS ของ SQL ให้ตรวจสอบ
  ที่อยู่ขาออกจริงของไคลเอ็นต์ SQL เป็นการส่วนตัว และอนุญาตเฉพาะที่อยู่ IPv4 นั้นเท่านั้น
  อย่าขยายไฟร์วอลล์ให้ครอบคลุมที่อยู่ไคลเอ็นต์ทั้งหมดเพื่อใช้แก้ปัญหาโดยเด็ดขาด
• **สถานะ Health 503:** ตรวจสอบ schema, SID ของผู้ใช้แบบ contained, สิทธิ์ SELECT และไฟร์วอลล์ SQL อย่าปิดการตรวจสอบ TLS เพื่อหลีกเลี่ยงข้อผิดพลาดในการเชื่อมต่อโดยเด็ดขาด
  บันทึกรันไทม์มีเพียง SQLSTATE และรหัส SQL ที่เป็นตัวเลขเท่านั้น หากเข้าสู่ระบบล้มเหลว
  ให้ตรวจสอบว่า SID ของ SQL เข้ารหัส **client ID ของ managed identity ที่เลือกไว้**.
  Bootstrap ตั้งใจปฏิเสธผู้ใช้ที่มีอยู่ซึ่งมี SID แตกต่างกัน ผู้ดูแลระบบ
  ต้องตรวจสอบและสร้างผู้ใช้ตัวอย่างนั้นใหม่ แทนที่จะ
  จับคู่ใหม่โดยไม่แจ้งให้ทราบ
• **การเปลี่ยนแปลง Schema:** อัปเดต bootstrap สำหรับผู้ดูแลระบบ/migrations แล้วเรียกใช้ hook อีกครั้ง `azd deploy` เพียงอย่างเดียวไม่สามารถเปลี่ยน schema ได้ตามที่ตั้งใจไว้

## การฝึกปฏิบัติ ค่าใช้จ่าย และการล้างข้อมูล

ลองใช้ ID ของผลิตภัณฑ์ที่ไม่มีอยู่ จากนั้นตั้งราคาของผลิตภัณฑ์เป็นศูนย์ผ่าน SQL Query
Editor ในฐานะผู้ดูแลระบบ `/products/1` ควรส่งคืน `0.0`, ไม่ใช่ `null`.
คืนค่าราคาเดิมหลังจากนั้น อย่าทดลองกับข้อมูลในระบบจริง

B1 App Service, Basic SQL และ Basic ACR มีค่าใช้จ่ายต่อเนื่อง ส่วน Log Analytics
อาจมีค่าใช้จ่ายเพิ่มเติมจากการนำเข้าข้อมูลและพื้นที่จัดเก็บ การหยุดเว็บแอปไม่ได้หยุดค่าใช้จ่ายของ App Service
แพ็กเกจ โปรดดู [เครื่องคำนวณราคา](https://azure.microsoft.com/pricing/calculator/).

**ทางลัดสำหรับการสอน:** เปิดใช้เครือข่ายสาธารณะของ SQL แล้ว `AllowAzureServices`
อนุญาตการรับส่งข้อมูลที่มาจาก Azure จากการสมัครใช้งานของลูกค้ารายอื่น รวมถึง
แอปนี้ โดยยังคงอยู่ภายใต้การอนุญาตของ Entra `DeveloperBootstrap` อนุญาตให้
IP ที่ระบุไว้หนึ่งรายการ และคงอยู่ต่อไปเพื่อให้การเรียกใช้ bootstrap ซ้ำ/ทำให้การพัฒนาในเครื่องทำงานได้
ลบกฎดังกล่าวเมื่อไม่จำเป็นต้องใช้อีกต่อไป หรือเอาตัวอย่างทั้งหมดออกด้วย azd
ระบบใช้งานจริงยังต้องมีการยืนยันตัวตน API, เครือข่ายแบบส่วนตัวที่/กำหนดขอบเขต, การย้ายข้อมูลอย่างเป็นทางการ
การย้ายข้อมูล, การตรวจสอบการสังเกตการณ์ระบบ, การสำรองข้อมูล/การทดสอบการกู้คืน และการอัปเดตส่วนที่ต้องพึ่งพา

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

ตรวจสอบข้อความแจ้งการลบและลบเฉพาะทรัพยากรที่สร้างขึ้นสำหรับตัวอย่างเท่านั้น
ลบอิมเมจทดสอบในเครื่องของคุณเองโดยใช้ `docker image rm database-app:local`.

## เอกสารอ้างอิงอย่างเป็นทางการ

การนำไปใช้งานได้รับการตรวจสอบเทียบกับแหล่งข้อมูลเหล่านี้เมื่อ **2026-12-10**.
การปรับใช้บนคลาวด์ การยืนยันตัวตน Entra/สิทธิ์ และการนำเข้า telemetry ยังคง
ต้องใช้การสมัครใช้งานจริงเพื่อตรวจสอบ ม็อกในเครื่องไม่ได้พิสูจน์สิ่งเหล่านี้

• [รุ่นเสถียรของ Python](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: การตั้งค่า Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [ซอร์สของ Microsoft OpenTelemetry Distro](https://github.com/microsoft/opentelemetry-distro-python)
• [คอนเทนเนอร์ App Service ที่ใช้ azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [ฮุกของ azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [ODBC Driver 18 บน Linux](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [โทเค็นการเข้าถึง Entra สำหรับ ODBC](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER พร้อม SID และ TYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [การกำหนดค่า Entra สำหรับ Azure SQL](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[ตัวอย่างคอนเทนเนอร์](../../../../examples/container-app) · [หน้าหลักของหลักสูตร](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->