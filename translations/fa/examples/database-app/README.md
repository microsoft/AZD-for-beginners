# فلاسک و Azure SQL روی App Service

**سطح:** متوسط · **زمان:** ۳۰ تا ۶۰ دقیقه پس از انجام پیش‌نیازها

استقرار یک API فقط‌خواندنی Flask با Azure Developer CLI (`azd`). این نمونه از
توکن‌های Microsoft Entra به‌جای گذرواژه‌های SQL استفاده می‌کند. هویت مدیریت‌شده یک هویت Azure است که به برنامه شما
اختصاص داده می‌شود؛ Azure اعتبارنامه‌های آن را فراهم می‌کند.

همان **Dockerfile به‌طور یکسان هم به‌صورت محلی و هم در Linux App Service اجرا می‌شود**. برخلاف یک منبع/ZIP
برای استقرار، این درایور سیستمی واقعی Microsoft SQL ODBC را همراه با
بسته‌های Python نصب می‌کند. هیچ گذرواژه، کلید API یا اطلاعات کاربری مدیرِ رجیستری
لازم نیست.

## آنچه خواهید آموخت

شما زیرساخت را فراهم می‌کنید و پایگاه داده را به‌عنوان مدیر استقرار
مقداردهی اولیه می‌کنید، سپس API را با هویتی جداگانه و فقط‌خواندنی اجرا می‌کنید.

همچنین محصولِ پیدا‌نشده را از (404) قطعی پایگاه داده (خطای ۵۰۳ در
نقطه پایانی آمادگی)، و آزمایش‌های محلی را بدون اشتراک Azure اجرا کنید.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

منابع: گروه منابع اختصاصی، طرح App Service لینوکس B1، برنامهٔ وب کانتینری،
Azure Container Registry پایه، هویت مدیریت‌شدهٔ اختصاص‌یافته به کاربر، SQLِ صرفاً Entra
سرور، پایگاه دادهٔ SQL پایهٔ ۲ گیگابایتی، Application Insights و Log Analytics.

## پیش‌نیازها

برای استقرار، ابزارهای زیر را نصب کنید. Docker باید کانتینرهای Linux را اجرا کند.
پایتون میزبان فقط هوک‌های استقرارِ کتابخانهٔ استاندارد را اجرا می‌کند؛ نیازی به
Flask، pyodbc یا درایور ODBC نصب‌شده به‌صورت محلی ندارد.

از **همان حساب Azure، مستأجر و اشتراک** برای `az` و `azd`.
قالب پیش‌فرض، کاربر انسانیِ استقرار را انتظار دارد، نه یک سرویس‌پرینسیپال CI.

• **Azure Developer CLI:** پایدار `azd` **نسخهٔ 1.40.1 یا جدیدتر**, با پشتیبانی از استقرار کانتینر در App Service.
• **Azure CLI:** با هویتی وارد شوید که بتواند مدیر SQL Entra شود.
• **Docker:** ساخت و اجرای Linux `amd64` کانتینرها، از جمله روی دستگاه‌های توسعهٔ مبتنی بر ARM.
• **Python:** Python 3.10 یا جدیدتر روی میزبان برای هوک‌ها؛ تصویر برنامه از **3.15.3**, جدیدترین نسخهٔ پایدارِ تأییدشده در 2026-12-10 استفاده می‌کند.
• **PowerShell 7:** برای هوک‌های azd در Windows لازم است. هوک‌های POSIX از `sh` و `python3`.
• **مجوزهای Azure:** ایجاد منابع به‌علاوهٔ `Microsoft.Authorization/roleAssignments/write`, برای نمونه Contributor و Role Based Access Control Administrator در محدودهٔ استقرار. فرایند تأمین، AcrPull با محدودهٔ ACR را به برنامه و AcrPush را به مستقرکننده اختصاص می‌دهد.
• **شبکه:** آدرس IPv4 عمومی خروجی دستگاهتان را بدانید. VPN یا پراکسی سازمانی ممکن است آدرسی را که SQL می‌بیند تغییر دهد.

```powershell
azd version
az version
docker version
azd auth login
az login
```

وابستگی‌های Python روی نسخه‌های پایداری که در ۲۰۲۶-۱۲-۱۰ بررسی شده‌اند قفل شده‌اند:
Flask 3.1.3، pyodbc 5.5.0، Gunicorn 27.0.1، azure-identity 1.27.1 و
microsoft-opentelemetry 1.6.0. تصویر از Debian 13 (Trixie)، که توسط
Microsoft ODBC Driver 18 پشتیبانی می‌شود، و نسخهٔ فعلیِ `msodbcsql18` بسته را از
مخزن Debian 13 شرکت Microsoft نصب می‌کند. ساخت تصویر، پذیرش EULA آن درایور را می‌پذیرد.
ساخت Docker به‌طور پیش‌فرض از نمایهٔ عمومی PyPI استفاده می‌کند؛ `PYTHON_PACKAGE_INDEX` یک
آرگومان ساخت اختیاری برای آینهٔ بستهٔ HTTPS مورداعتماد سازمان است.
هرگز اطلاعات ورود به آینه را در آرگومان‌های ساخت قرار ندهید.

## استقرار و راه‌اندازی اولیه

دستورهای زیر از PowerShell در ریشهٔ مخزن استفاده می‌کنند. باید خودتان
نشانی IPv4 عمومی را به‌صورت خصوصی ارائه کنید؛ اطلاعات حساب یا توکن‌ها را در
Git، مسائل یا گزارش‌ها. `azd` مقادیر محیطی را در مسیرِ نادیده‌گرفته‌شدهٔ `.azure`
پوشه.

راه‌اندازی، منابع Azure را تغییر می‌دهد و تخصیص نقش‌های مستندشده را ایجاد می‌کند.
پیش از اجرای آن، الگو و پیامدهای هزینه را بررسی کنید.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

وقتی از شما خواسته شد، یک منطقهٔ پشتیبانی‌شده را انتخاب کنید. `AZURE_PRINCIPAL_ID`، که توسط azd ارائه می‌شود،
به مدیر Entra در SQL تبدیل می‌شود. احراز هویت با گذرواژهٔ SQL غیرفعال است.
فرایند فراهم‌سازی، ارجاعی به تصویر کانتینرِ در انتظار باقی می‌گذارد؛ وب‌سایت شروع به ارائهٔ
برنامه را فقط پس از `azd deploy` تصویر آن را می‌سازد، به مخزن می‌فرستد و انتخاب می‌کند.

این `postprovision` هوک:

1. یک نسخهٔ محلی با برچسبی یکتا از تصویر برنامه می‌سازد.
2. با استفاده از
   اشتراکِ فراهم‌شده.
3. آن توکن را از طریق **stdin**, نه آرگومان‌های فرمان،
   یک فایل محیطی، لایهٔ تصویر یا خروجی‌های استقرار، به کانتینری کوتاه‌عمر می‌فرستد.
4. ایجاد می‌کند `dbo.products` و فقط زمانی که جدول خالی باشد، پنج ردیف را مقداردهی می‌کند.
5. برای هویت مدیریت‌شدهٔ برنامه، کاربر پایگاه‌داده‌ای محصور ایجاد می‌کند و مجوز
   **SELECT روی `dbo.products` فقط**. ایجاد صریح مبتنی بر SID از نیاز به
   مجوزهای خواندن دایرکتوری برای هویت سرور SQL جلوگیری می‌کند. برای `TYPE = E`
   هویت‌های مدیریت‌شده، این SID کُدکنندهٔ **client ID**, است، نه
   شناسهٔ/principal ID آن. هوک می‌خواند `WEB_IDENTITY_CLIENT_ID`؛ برنامه انتخاب می‌کند
   همان هویت را از طریق `AZURE_CLIENT_ID`. شناسه‌های اصلی برای
   تخصیص نقش‌های Azure همچنان درست هستند، اما نباید برای این SID مربوط به SQL استفاده شوند.
6. تراکنش را به‌صورت اتمی ثبت می‌کند، یا در صورت شکست بازمی‌گرداند؛ سپس کانتینر خود و
   تصویر دارای برچسب یکتای خود را حذف می‌کند. یک قفل تراکنشیِ برنامه، اجراهای راه‌اندازی اولیه را مرتب می‌کند.
   مالکیت تراکنش با ODBC باقی می‌ماند (`autocommit=False` و
   `commit()`/`rollback()`)؛ هیچ دستور صریح SQL `BEGIN TRANSACTION` به آن افزوده نمی‌شود.
   موفقیت فقط پس از تکمیل ثبت تراکنش و بستن اتصال گزارش می‌شود.

برنامه هنگام راه‌اندازی هرگز طرح‌واره را مقداردهی اولیه نمی‌کند یا داده‌ها را بذرگذاری نمی‌کند و هیچ مجوز DDL/نوشتن
مجوزهایی ندارد. Gunicorn فقط درخواست‌ها را ارائه می‌کند. Bootstrap برای آماده‌بودن SQL مدت کوتاهی تلاش مجدد می‌کند
برای آماده‌بودن. اگر ناموفق بود، هویت CLI، مدیر SQL Entra و
نشانی فایروال را بررسی کنید و سپس دوباره تلاش کنید:

```powershell
azd hooks run postprovision
azd deploy
```

حذف/جایگزین کردن هویت برنامه، باعث نمی‌شود که یک کاربر موجود بی‌سروصدا دوباره نگاشت شود
کاربر SQL: فرایند راه‌اندازی ناموفق می‌شود تا مدیر بتواند ابتدا آن کاربر را بررسی کند.
برای انتقال از نسخهٔ قدیمی‌ترِ مبتنی بر گذرواژهٔ این نمونه، باید از یک
**محیط جدید azd**; تبدیل احراز هویت و کاربران یک سرور موجود
یک مهاجرت مدیریتی جداگانه است.

## تأیید API مستقرشده

پس از استقرار، نقاط پایانی زیر را فراخوانی کنید. این API رابط کاربری در مرورگر یا امکان نوشتن در
مسیرها ندارد. جدول خالی معتبر است؛ در پایگاه‌داده‌ای دست‌نخورده باید پنج
محصول ببینید.

`/health` بررسی می‌کند که برنامه بتواند **جدول واقعی محصولات را پرس‌وجو کند**, و نه صرفاً
اتصالی برقرار کند. بنابراین نبودِ طرح‌واره و مجوزِ SELECT و نیز
خطاهای اتصال را تشخیص می‌دهد.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

مورد انتظار: صفحهٔ اصلی 200؛ وضعیت سلامت 200 با `status: healthy`؛ پنج محصول؛ قیمت لپ‌تاپ
1299.99؛ شناسهٔ ناموجود 404. خرابی پایگاه داده باعث می‌شود وضعیت سلامت 503 و پرس‌وجو 500 برگردانند،
با خطاهای عمومی که جزئیات اتصال/حساب را بازتاب نمی‌دهند.

## اعتبارسنجی محلی بدون Azure

این فرمان‌ها محیط اجرای واقعی را می‌سازند و آزمون‌های واحد کتابخانهٔ استاندارد را اجرا می‌کنند.
آزمون‌ها اتصال‌های SQL و اعتبارنامه‌ها را شبیه‌سازی می‌کنند، **نه** مسیریابی Flask یا پاسخ
سریال‌سازی. هیچ ورود به Azure، سرویس SQL، راز یا مقصد تله‌متری
لازم نیست.

فیکسچر HTTP زیر به‌صراحت **SQL شبیه‌سازی‌شده**: این مورد Gunicorn و
قرارداد HTTP را بررسی می‌کند، نه احراز هویت Azure SQL یا نحو SQL. فایل‌های آزمون از تصویر برنامه مستثنا می‌شوند
.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

برای اجرای یک بررسی اولیهٔ HTTP محلی و زنده، نام کانتینری یکتا و پورتی استفاده‌نشده انتخاب کنید:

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

برای بررسی خطاها، کمی صبر کنید تا Gunicorn پیش از ارسال درخواست‌ها راه‌اندازی شود.
تصویر را به‌طور معمول اجرا کنید **بدون تنظیمات SQL**: `/` همچنان 200 است و `/health`
503 برمی‌گرداند. عمداً هیچ کلید تغییری در زمان اجرا برای فعال‌کردن یک پایگاه‌دادهٔ ساختگی وجود ندارد.

کامپایل زیرساخت بدون تأمین منابع:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## توسعهٔ محلی با SQL واقعی

برای توسعهٔ بومی، از Python 3.15 و Microsoft ODBC Driver 18 نصب‌شده استفاده کنید.
برنامه وقتی از هویت Azure CLI شما استفاده می‌کند که `AZURE_CLIENT_ID` تنظیم نشده باشد. Azure مقدارِ
آن متغیر را روی هویت مدیریت‌شدهٔ تخصیص‌یافته در کانتینرِ مستقرشده تنظیم می‌کند.

به‌عنوان مدیر SQL Entra که دسترسی او فراهم شده است وارد شوید، یا از یک مدیر بخواهید
یک کاربر توسعه‌دهندهٔ جداگانه با مجوزهای مناسب پایگاه داده ایجاد کند. مطمئن شوید
قانون دیوارهٔ آتش توسعه‌دهنده با نشانی خروجی فعلی شما مطابقت دارد.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` یک ارجاع است، **به‌طور خودکار بارگیری نمی‌شود**. برنامه یک
رشتهٔ اتصال رمزگذاری‌شده‌ای را از نام میزبانِ جداگانه/و تنظیمات پایگاه داده می‌سازد و ارائه می‌کند
توکن دسترسی تازه‌ای از Entra را برای هر اتصال فراهم می‌کند. قابلیت pooling در ODBC غیرفعال است تا
اتصال‌های بسته‌شده‌ای که با توکن احراز هویت شده‌اند، به‌طور غیرمنتظره دوباره استفاده نشوند.

## پایش و عیب‌یابی  

برنامه از **Microsoft OpenTelemetry Distro**, استفاده می‌کند که اکنون توسط
Microsoft Learn برای ابزارگذاری جدید پایتون و مهاجرت‌های OpenCensus توصیه می‌شود.
پیش از Flask مقداردهی اولیه می‌شود و فقط ثبت‌کننده‌ای را انتخاب می‌کند که نامش `database_app` است.
تنظیمات Application Insights از طریق زیرساخت تأمین می‌شوند، نه اینکه
رشته‌های اتصال ثبت یا خروجی‌های استقرار چاپ شوند.

وقتی درخواست‌های Flask به‌طور خودکار پایش می‌شوند و گزارش‌های برنامه با نام مشخص فعال هستند،
`APPLICATIONINSIGHTS_CONNECTION_STRING` وجود داشته باشد. این کار **هیچ** پیکربندی
ممیزی SQL، spanهای وابستگی SQL، هشدارها یا شبکه‌سازی خصوصی را انجام نمی‌دهد. آزمون‌های محلی
پایش تله‌متری را غیرفعال نگه می‌دارند. هرگز هر دو توزیع Microsoft و Azure Monitor را راه‌اندازی نکنید
در یک فرایند، یا ابزارگذاری خودکار تکراری App Service را فعال نکنید.

پس از ارسال درخواست‌ها، Logs در Application Insights را بررسی کنید و تأخیر در ورود داده‌ها را در نظر بگیرید:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **استقرار ایمیج ناموفق است:** نسخهٔ azd، Docker، خروجی نقطهٔ پایانی ACR و انتشار انتساب نقش رجیستری را بررسی کنید. تلاش مجدد `azd deploy` پس از انتشار؛ گذرواژه‌های مدیریتی رجیستری را فعال نکنید.
• **خطاهای ODBC:** ایمیج، Driver 18 را نصب می‌کند و `libgssapi-krb5-2`. برای توسعهٔ بومی نیز به همان درایور پشتیبانی‌شده نیاز است؛ نصب pyodbc به‌تنهایی کافی نیست.
• **راه‌اندازی اولیه ناموفق است:** تأیید کنید هویت CLI و اشتراک با azd مطابقت دارند؛ بررسی کنید `SQL_CLIENT_IP`، سپس هوک را دوباره اجرا کنید. هوک عمداً از نمایش خام اعتبارنامه/و استثناهای درایور جلوگیری می‌کند.
  خطاها فقط SQLSTATE و کدهای عددی خطای SQL را گزارش می‌کنند، نه پیام درایور را. SQLSTATE
  همراه با کد SQL `42000` نشان‌دهندهٔ رد اتصال توسط دیوارهٔ آتش SQL است. `40615` یک سرویس بازتاب IP از طریق HTTPS که از پراکسی استفاده می‌کند، ممکن است یک IP عمومی متفاوت از نشانی خروجی مورد استفاده برای اتصال
  SQL
  را گزارش کند. نشانی خروجی واقعی کلاینت/SQL
  را به‌صورت خصوصی بررسی کنید و فقط همان نشانی دقیق IPv4 را مجاز کنید؛ برای عیب‌یابی هرگز دیوارهٔ آتش را به همهٔ نشانی‌های کلاینت گسترش ندهید.
  سلامت 503
• **طرح‌واره، SID کاربر مستقل، مجوز SELECT و دیوارهٔ آتش SQL را بررسی کنید. برای دور زدن خطای اتصال، هرگز تأیید TLS را غیرفعال نکنید.:** گزارش‌های زمان اجرا فقط SQLSTATE و کدهای عددی SQL را دربرمی‌گیرند. در صورت بروز خطای ورود،
  بررسی کنید که SID در SQL، شناسهٔ کلاینتِ هویت مدیریت‌شدهٔ انتخاب‌شده را رمزگذاری می‌کند
  شناسهٔ کلاینت **راه‌اندازی اولیه عمداً وجود کاربری با SID متفاوت را رد می‌کند؛ یک**.
  مدیر باید آن کاربر نمونه را بررسی و دوباره ایجاد کند، نه اینکه بی‌سروصدا
  آن را دوباره نگاشت کند.
  تغییرات طرح‌واره
• **راه‌اندازی اولیهٔ مدیریتی را به‌روزرسانی کنید:** مهاجرت‌ها را و هوک را دوباره اجرا کنید./به‌تنهایی عمداً نمی‌تواند طرح‌واره را تغییر دهد. `azd deploy` تنها به‌تنهایی عمداً قادر به تغییر طرح‌واره نیست.

## تمرین‌ها، هزینه‌ها و پاک‌سازی

شناسهٔ محصول ناموجودی را امتحان کنید، سپس قیمت یک محصول را از طریق SQL Query
Editor، در نقش مدیر، به صفر تنظیم کنید. `/products/1` باید برگرداند `0.0`، نه `null`.
پس از آن، قیمت اصلی را بازیابی کنید. این کار را روی داده‌های محیط عملیاتی انجام ندهید.

B1 App Service، Basic SQL و Basic ACR هزینه‌های مستمر دارند؛ Log Analytics
دریافت داده و ذخیره‌سازی می‌توانند هزینه‌هایی اضافه کنند. متوقف‌کردن برنامه وب، App Service
plan charges را متوقف نمی‌کند. به [ماشین‌حساب قیمت‌گذاری](https://azure.microsoft.com/pricing/calculator/).

**میان‌برهای آموزشی:** شبکه‌سازی عمومی SQL فعال است. `AllowAzureServices`
به ترافیکِ مبدأگرفته از Azure از اشتراک‌های سایر مشتریان نیز اجازه می‌دهد و
این برنامه را نیز مجاز می‌داند؛ البته همچنان مشمول مجوزدهی Entra است. `DeveloperBootstrap` به شما اجازه می‌دهد
یک IP ارائه‌شده را و آن را حفظ می‌کند تا اجرای دوبارهٔ bootstrap/توسعهٔ محلی کار کند.
وقتی دیگر به آن قانون نیازی ندارید، آن را حذف کنید؛ یا کل نمونه را با azd حذف کنید.
محیط تولید همچنین به احراز هویت API، شبکه‌سازی خصوصی/محدودشده، رسمی
مهاجرت‌ها، بازبینی مشاهده‌پذیری، پشتیبان‌گیری/آزمایش بازیابی و به‌روزرسانی وابستگی‌ها نیاز دارد.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

درخواست حذف را بررسی کنید و فقط منابع اختصاصی نمونه را حذف کنید.
تصویر آزمایشی محلی خود را با `docker image rm database-app:local`.

## منابع رسمی

پیاده‌سازی بر اساس این منابع در تاریخ **2026-12-10**.
استقرار ابری، احراز هویت Entra/مجوزها و دریافت تله‌متری همچنان
برای تأیید به یک اشتراک واقعی نیاز دارند؛ شبیه‌سازی‌های محلی آن‌ها را اثبات نمی‌کنند.

• [نسخه‌های پایدار Python](https://www.python.org/downloads/)
• [راه‌اندازی Python برای Microsoft OpenTelemetry](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [کد منبع توزیع Microsoft OpenTelemetry](https://github.com/microsoft/opentelemetry-distro-python)
• [کانتینرهای App Service با azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [قلاب‌های azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [درایور ODBC 18 در Linux](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [توکن‌های دسترسی Entra برای ODBC](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER با SID و TYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [پیکربندی Entra در Azure SQL](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[نمونه‌های کانتینر](../../../../examples/container-app) · [صفحهٔ اصلی دوره](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->