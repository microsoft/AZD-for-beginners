# App Service پر Flask اور Azure SQL

**سطح:** درمیانی · **وقت:** ضروریات پوری ہونے کے بعد 30–60 منٹ

Azure Developer CLI کے ساتھ صرف پڑھنے والی Flask API تعینات کریں (`azd`)۔ اس نمونے میں
SQL پاس ورڈز کے بجائے Microsoft Entra ٹوکن استعمال کیے گئے ہیں۔ مینیجڈ شناخت ایک Azure
شناخت ہے جو آپ کی ایپلیکیشن کو تفویض کی جاتی ہے؛ Azure اس کی اسناد فراہم کرتا ہے۔

یہ **ایک ہی Dockerfile مقامی طور پر اور Linux App Service میں چلتی ہے**. سورس/ZIP
تعیناتی کے برخلاف، اس طریقے سے اصل Microsoft SQL ODBC سسٹم ڈرائیور بھی نصب ہوتا ہے، اور
Python پیکیجز بھی۔ کسی پاس ورڈ، API کلید یا رجسٹری کے منتظم کی اسناد کی
ضرورت نہیں۔

## آپ کیا سیکھیں گے

آپ انفراسٹرکچر فراہم کریں گے، تعیناتی کے منتظم کے طور پر ڈیٹابیس شروع کریں گے،
اور پھر API کو الگ صرف پڑھنے والی شناخت کے طور پر چلائیں گے۔

آپ غیر موجود پروڈکٹ کو (404) ڈیٹابیس کی بندش سے بھی الگ پہچان سکیں گے (تیاری کے اینڈپوائنٹ پر
503)، اور Azure سبسکرپشن کے بغیر مقامی ٹیسٹ چلائیں گے۔

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

وسائل: مختص ریسورس گروپ، B1 Linux App Service پلان، کنٹینر Web App،
Basic Azure Container Registry، صارف کی تفویض کردہ مینیجڈ شناخت، صرف Entra والا SQL
سرور، Basic 2-GB SQL ڈیٹابیس، Application Insights، اور Log Analytics۔

## ضروریات

تعیناتی کے لیے نیچے دیے گئے ٹولز نصب کریں۔ Docker میں Linux کنٹینرز چلنے چاہییں۔
میزبان پر موجود Python صرف معیاری لائبریری والے تعیناتی ہُکس چلاتا ہے؛ اسے
Flask، pyodbc یا مقامی طور پر نصب ODBC ڈرائیور کی ضرورت نہیں۔

استعمال کریں **ایک ہی Azure اکاؤنٹ، ٹیننٹ اور سبسکرپشن** کے لیے `az` اور `azd`.
طے شدہ ٹیمپلیٹ انسانی تعیناتی صارف کے لیے ہے، CI سروس پرنسپل کے لیے نہیں۔

• **Azure Developer CLI:** مستحکم `azd` **1.40.1 یا بعد کا ورژن**, جس میں App Service کنٹینر تعیناتی کی معاونت ہو۔
• **Azure CLI:** ایسی شناخت سے سائن اِن کریں جو SQL Entra منتظم بن سکتی ہو۔
• **Docker:** Linux کنٹینرز `amd64` بنائیں اور چلائیں، ARM ڈیولپمنٹ مشینوں پر بھی۔
• **Python:** ہُکس کے لیے میزبان پر Python 3.10+؛ ایپلیکیشن امیج استعمال کرتی ہے **3.15.3**, 2026-12-10 کو تصدیق شدہ تازہ ترین مستحکم ریلیز۔
• **PowerShell 7:** Windows azd ہُکس کے لیے درکار ہے۔ POSIX ہُکس استعمال کرتے ہیں `sh` اور `python3`.
• **Azure کی اجازتیں:** وسائل بنانے کے ساتھ `Microsoft.Authorization/roleAssignments/write`، مثلاً تعیناتی کے دائرۂ کار میں Contributor اور Role Based Access Control Administrator۔ فراہم کاری ایپ کو ACR کے دائرے میں AcrPull اور تعینات کنندہ کو AcrPush تفویض کرتی ہے۔
• **نیٹ ورکنگ:** اپنی مشین کا عوامی آؤٹ باؤنڈ IPv4 پتہ معلوم رکھیں۔ VPN یا کارپوریٹ پراکسی سے SQL کو نظر آنے والا پتہ بدل سکتا ہے۔

```powershell
azd version
az version
docker version
azd auth login
az login
```

Python انحصارات 2026-12-10 کو جانچی گئی مستحکم ریلیز پر مقفل ہیں:
Flask 3.1.3، pyodbc 5.5.0، Gunicorn 27.0.1، azure-identity 1.27.1، اور
microsoft-opentelemetry 1.6.0۔ امیج Debian 13 (Trixie)استعمال کرتی ہے، جسے
Microsoft ODBC Driver 18 کی معاونت حاصل ہے، اور یہ موجودہ `msodbcsql18` پیکیج
Microsoft کے Debian 13 ریپوزٹری سے نصب کرتی ہے۔ Docker کی تعمیر میں اس ڈرائیور کا EULA قبول کیا جاتا ہے۔
Docker کی تعمیر میں بطور طے شدہ عوامی PyPI انڈیکس استعمال ہوتا ہے؛ `PYTHON_PACKAGE_INDEX` ایک
اختیاری تعمیراتی آرگیومنٹ ہے جو کسی ادارے کے قابلِ اعتماد HTTPS پیکیج مرر کے لیے ہے۔
مرر کی اسناد کبھی بھی تعمیراتی آرگیومنٹس میں نہ رکھیں۔

## تعیناتی اور ابتدائی سیٹ اپ

درج ذیل کمانڈز ریپوزٹری کی جڑ سے PowerShell میں چلائیں۔ اپنا
عوامی IPv4 پتہ نجی طور پر فراہم کریں؛ اکاؤنٹ کی معلومات یا ٹوکن
Git، ایشوز یا لاگز میں نہ ڈالیں۔ `azd` ماحولیاتی متغیرات نظرانداز کی گئی `.azure`
ڈائریکٹری میں محفوظ کرتا ہے۔

وسائل کی فراہمی Azure وسائل میں تبدیلیاں کرتی ہے اور دستاویزی کردار کی تفویضیں بناتی ہے۔
چلانے سے پہلے ٹیمپلیٹ اور اخراجات کے اثرات کا جائزہ لیں۔

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

اشارہ ملنے پر معاونت یافتہ خطہ منتخب کریں۔ `AZURE_PRINCIPAL_ID`، جسے azd فراہم کرتا ہے،
SQL Entra منتظم بن جاتا ہے۔ SQL پاس ورڈ کی توثیق غیر فعال ہے۔
وسائل کی فراہمی کے بعد کنٹینر امیج کا حوالہ زیرِ التوا رہتا ہے؛ سائٹ ایپلیکیشن اسی وقت پیش کرنا شروع کرتی ہے
جب `azd deploy` اسے بناتا، پُش کرتا اور اس کی امیج منتخب کرتا ہے۔

یہ `postprovision` ہُک:

1. ایپلیکیشن امیج کی منفرد ٹیگ والی مقامی نقل بناتا ہے۔
2. فراہم کردہ سبسکرپشن استعمال کرتے ہوئے، آپ کے Azure CLI سیشن سے SQL کے دائرۂ کار کا ایک رسائی ٹوکن حاصل کرتا ہے۔
   فراہم کردہ سبسکرپشن۔
3. یہ ٹوکن مختصر مدت کے کنٹینر کو **معیاری اِن پٹ**, کے ذریعے دیتا ہے، نہ کہ کمانڈ آرگیومنٹس،
   ماحولیاتی فائل، امیج لیئر یا تعیناتی آؤٹ پٹس کے ذریعے۔
4. بناتا ہے `dbo.products` اور صرف اس وقت پانچ قطاریں شامل کرتا ہے جب ٹیبل خالی ہو۔
5. ایپ کی مینیجڈ شناخت کے لیے ایک contained ڈیٹابیس صارف بناتا ہے اور اسے
   **SELECT کی اجازت `dbo.products` صرف**. واضح SID کی بنیاد پر تخلیق سے SQL سرور کی شناخت کو ڈائریکٹری پڑھنے کی اجازت دینے کی ضرورت نہیں رہتی۔
   مینیجڈ `TYPE = E`
   شناختوں کے لیے، یہ SID شناخت کے **کلائنٹ ID**, کو انکوڈ کرتا ہے،
   آبجیکٹ/پرنسپل ID کو نہیں۔ ہُک `WEB_IDENTITY_CLIENT_ID`پڑھتا ہے؛ ایپ اسی شناخت کو
   کے ذریعے منتخب کرتی ہے۔ `AZURE_CLIENT_ID`Azure کردار کی تفویضوں کے لیے پرنسپل IDs درست رہتی ہیں، لیکن انہیں اس SQL SID کے لیے استعمال نہیں کرنا چاہیے۔
   Azure کردار کی تفویضوں کے لیے، لیکن انہیں اس SQL SID کے لیے استعمال نہیں کرنا چاہیے۔
6. کامیابی پر ایٹمی طور پر کمٹ کرتا ہے، ورنہ ناکامی پر واپس کرتا ہے، پھر اپنا کنٹینر اور
   منفرد ٹیگ والی امیج ہٹا دیتا ہے۔ ٹرانزیکشنل ایپلیکیشن لاک بوٹسٹریپ کے اجرا کو ترتیب وار بناتا ہے۔
   ٹرانزیکشن کی ملکیت ODBC کے پاس رہتی ہے (`autocommit=False` اور
   `commit()`/`rollback()`)؛ اس کے علاوہ کوئی واضح SQL `BEGIN TRANSACTION` شامل نہیں کیا جاتا۔
   کامیابی کا لاگ صرف کمٹ اور کنکشن بند ہونے کے بعد لکھا جاتا ہے۔

ایپ آغاز کے وقت اسکیما شروع نہیں کرتی اور نہ ڈیٹا بھرتی ہے، اور اس کے پاس DDL/لکھنے کی
اجازتیں نہیں ہیں۔ Gunicorn صرف درخواستیں پیش کرتا ہے۔ بوٹسٹریپ SQL کی تیاری کے لیے مختصر وقفے سے دوبارہ کوشش کرتا ہے۔
اگر یہ ناکام ہو تو اپنی CLI شناخت، SQL Entra منتظم اور فائر وال پتہ چیک کریں،
پھر دوبارہ کوشش کریں:

```powershell
azd hooks run postprovision
azd deploy
```

حذف کرنے یا/ایپلیکیشن شناخت بدلنے سے موجودہ SQL صارف خاموشی سے دوبارہ منسلک نہیں ہوتا: بوٹسٹریپ ناکام ہو جاتا ہے
تاکہ منتظم پہلے اس صارف کا جائزہ لے سکے۔
اس نمونے کے پاس ورڈ پر مبنی پرانے ورژن سے منتقلی میں ایک
**نیا azd ماحول**; استعمال کرنا چاہیے؛ موجودہ سرور کی توثیق اور صارفین کو تبدیل کرنا
ایک الگ انتظامی منتقلی ہے۔

## تعینات شدہ API کی تصدیق

تعیناتی کے بعد نیچے دیے گئے اینڈپوائنٹس کال کریں۔ API میں براؤزر UI یا لکھنے
کے راستے نہیں ہیں۔ خالی ٹیبل درست ہے؛ غیر تبدیل شدہ ڈیٹابیس میں آپ کو پانچ
پروڈکٹس دکھائی دینے چاہییں۔

`/health` جانچتا ہے کہ ایپ اصل **products ٹیبل**, کو پوچھ سکتی ہے
، صرف کنکشن کھولنے کو نہیں۔ اس طرح یہ کنکشن کی ناکامیوں کے ساتھ غیر موجود اسکیما اور SELECT کی غیر موجود
اجازت کا بھی پتا لگاتا ہے۔

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

متوقع نتیجہ: home 200؛ health 200 مع `status: healthy`؛ پانچ پروڈکٹس؛ Laptop کی قیمت
1299.99؛ غیر موجود ID پر 404۔ ڈیٹابیس کی ناکامی پر health 503 اور query 500 ملتا ہے،
اور عام نوعیت کی غلطیاں کنکشن اکاؤنٹ کی/تفصیلات ظاہر نہیں کرتیں۔

## Azure کے بغیر مقامی توثیق

یہ کمانڈز اصل رن ٹائم بناتے ہیں اور معیاری لائبریری کے یونٹ ٹیسٹ چلاتے ہیں۔
ٹیسٹ SQL کنکشنز اور اسناد کے لیے فرضی متبادل استعمال کرتے ہیں، **Flask روٹنگ یا جواب کی** سیریلائزیشن کے لیے نہیں۔
Azure لاگ اِن، SQL سروس، خفیہ معلومات یا ٹیلیمیٹری منزل کی
ضرورت نہیں۔

نیچے دیا گیا HTTP فکسچر واضح طور پر **فرضی SQL**: استعمال کرتا ہے؛ یہ Gunicorn اور
HTTP معاہدے کی تصدیق کرتا ہے، Azure SQL توثیق یا SQL نحو کی نہیں۔ ٹیسٹ فائلیں ایپلیکیشن امیج سے خارج ہیں۔
ٹیسٹ فائلیں ایپلیکیشن امیج سے خارج ہیں۔

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

مقامی HTTP کی براہِ راست جانچ کے لیے، کنٹینر کا منفرد نام اور غیر استعمال شدہ پورٹ منتخب کریں:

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

درخواستیں بھیجنے سے پہلے Gunicorn کے شروع ہونے کے لیے تھوڑا انتظار کریں۔ ناکامیوں کی جانچ کے لیے،
امیج عام طور پر چلائیں **SQL ترتیبات کے بغیر**: `/` 200 ہی رہتا ہے اور `/health`
503 واپس کرتا ہے۔ جعلی ڈیٹابیس فعال کرنے کے لیے جان بوجھ کر کوئی رن ٹائم سوئچ نہیں ہے۔

وسائل فراہم کیے بغیر انفراسٹرکچر کمپائل کریں:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## اصل SQL کے ساتھ مقامی ڈیولپمنٹ

مقامی ڈیولپمنٹ کے لیے نصب شدہ Python 3.15 اور Microsoft ODBC Driver 18 استعمال کریں۔
ایپ آپ کی Azure CLI شناخت استعمال کرتی ہے، جب `AZURE_CLIENT_ID` غیر سیٹ ہو۔ تعینات کنٹینر میں Azure
اس متغیر کو تفویض کردہ مینیجڈ شناخت پر سیٹ کرتا ہے۔

فراہم کردہ SQL Entra منتظم کے طور پر سائن اِن کریں، یا کسی منتظم سے کہیں کہ
مناسب ڈیٹابیس اجازتوں کے ساتھ الگ ڈیولپر صارف بنائے۔ یقینی بنائیں کہ
ڈیولپر فائر وال کا قاعدہ آپ کے موجودہ آؤٹ باؤنڈ پتے سے مطابقت رکھتا ہو۔

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` صرف ایک حوالہ ہے، **خودکار طور پر لوڈ نہیں ہوتا**. ایپ ایک
خفیہ کردہ کنکشن سٹرنگ الگ ہوسٹ نام/ڈیٹابیس ترتیبات سے بناتی ہے اور فراہم کرتی ہے
ہر کنکشن کے لیے نیا Entra رسائی ٹوکن۔ ODBC پولنگ غیر فعال ہے، تاکہ
بند کیے گئے ٹوکن سے تصدیق شدہ کنکشن غیر متوقع طور پر دوبارہ استعمال نہ ہوں۔

## نگرانی اور مسئلے کا ازالہ

ایپلیکیشن استعمال کرتی ہے **Microsoft OpenTelemetry Distro**, جس کی اب
Microsoft Learn نئی Python انسٹرومینٹیشن اور OpenCensus منتقلیوں کے لیے سفارش کرتا ہے۔
یہ Flask سے پہلے شروع ہوتی ہے اور صرف نام زد `database_app` لاگر منتخب کرتی ہے۔
Application Insights کی ترتیبات انفراسٹرکچر کے ذریعے فراہم کی جاتی ہیں، نہ کہ کمٹ کردہ
کنکشن سٹرنگز یا پرنٹ شدہ تعیناتی آؤٹ پٹس سے۔

خودکار Flask درخواست ٹیلیمیٹری اور نام زد ایپلیکیشن لاگز اس وقت فعال ہوتے ہیں جب
`APPLICATIONINSIGHTS_CONNECTION_STRING` موجود ہو۔ یہ **نہیں** ترتیب دیتا
SQL آڈٹنگ، SQL انحصاری اسپینز، الرٹس یا نجی نیٹ ورکنگ کو۔ مقامی ٹیسٹ
ٹیلیمیٹری کو غیر فعال رکھتے ہیں۔ ایک ہی عمل میں Microsoft اور Azure Monitor
دونوں distro شروع نہ کریں، اور App Service کی خودکار انسٹرومینٹیشن کو دوہرا فعال نہ کریں۔

درخواستوں کے بعد، ڈیٹا آنے میں تاخیر کو مدِنظر رکھتے ہوئے Application Insights Logs دیکھیں:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **امیج کی تعیناتی ناکام:** azd ورژن، Docker، ACR اینڈپوائنٹ آؤٹ پٹ، اور رجسٹری کردار کی تفویض پھیلنے کی جانچ کریں۔ پھیلاؤ کے بعد `azd deploy` دوبارہ کوشش کریں؛ رجسٹری کے منتظم کے پاس ورڈ فعال نہ کریں۔
• **ODBC کی غلطیاں:** امیج میں Driver 18 نصب ہے اور `libgssapi-krb5-2`۔ مقامی ڈیولپمنٹ کے لیے بھی یہی معاونت یافتہ ڈرائیور درکار ہے؛ صرف pyodbc نصب کرنا کافی نہیں۔
• **بوٹسٹریپ ناکام:** تصدیق کریں کہ CLI شناخت اور سبسکرپشن azd سے مطابقت رکھتے ہیں، `SQL_CLIENT_IP`چیک کریں، پھر ہُک دوبارہ چلائیں۔ ہُک جان بوجھ کر اسناد سے متعلق خام/ڈرائیور کی استثنائی غلطیاں دبا دیتا ہے۔
  ناکامیوں میں صرف SQLSTATE اور عددی SQL خرابی کوڈز دکھائے جاتے ہیں، ڈرائیور کا
  پیغام نہیں۔ SQLSTATE `42000` اور SQL کوڈ `40615` SQL فائر وال کی ممانعت کی نشاندہی کرتے ہیں۔
  پراکسی کے ذریعے استعمال کی گئی HTTPS echo-IP سروس مختلف عوامی
  IP پتہ دکھا سکتی ہے، جو SQL کنکشن کے لیے استعمال ہونے والے آؤٹ باؤنڈ پتے سے/الگ ہو۔ اصل
  SQL کلائنٹ کا ایگریس پتہ نجی طور پر تصدیق کریں اور صرف اسی مخصوص IPv4 پتے کی اجازت دیں؛
  مسئلے کا ازالہ کرتے وقت فائر وال کو تمام کلائنٹ پتوں کے لیے کبھی وسیع نہ کریں۔
• **Health 503:** اسکیما، contained صارف SID، SELECT اجازت، اور SQL فائر وال چیک کریں۔ کنکشن کی خرابی سے بچنے کے لیے TLS کی تصدیق کبھی غیر فعال نہ کریں۔
  رن ٹائم لاگز میں صرف SQLSTATE اور عددی SQL کوڈز ہوتے ہیں۔ لاگ اِن کی ناکامیوں کے لیے،
  تصدیق کریں کہ SQL SID منتخب مینیجڈ شناخت کے **کلائنٹ ID**.
  کو انکوڈ کرتا ہے۔ بوٹسٹریپ جان بوجھ کر مختلف SID والے موجودہ صارف کو مسترد کرتا ہے؛
  منتظم کو اس نمونے کے صارف کا خاموشی سے نقشہ بدلنے کے بجائے جائزہ لے کر اسے
  دوبارہ بنانا چاہیے۔
• **اسکیما میں تبدیلیاں:** انتظامی بوٹسٹریپ/منتقلیاں اپ ڈیٹ کریں اور ہُک دوبارہ چلائیں۔ `azd deploy` اکیلا اسکیما تبدیل نہیں کر سکتا، اور ایسا جان بوجھ کر ہے۔

## مشقیں، اخراجات اور صفائی

غیر موجود پروڈکٹ ID آزمائیں، پھر بطور منتظم SQL Query Editor کے ذریعے کسی پروڈکٹ کی قیمت صفر
کر دیں۔ `/products/1` کو واپس کرنا چاہیے `0.0`، نہ کہ `null`.
اس کے بعد اصل قیمت بحال کریں۔ پیداواری ڈیٹا پر مشق نہ کریں۔

B1 App Service، Basic SQL اور Basic ACR کے مسلسل اخراجات ہیں؛ Log Analytics
ڈیٹا وصولی اور ذخیرہ اضافی اخراجات پیدا کر سکتے ہیں۔ ویب ایپ روکنے سے App Service
پلان کے اخراجات نہیں رکتے۔ رجوع کریں [قیمت کے کیلکولیٹر سے](https://azure.microsoft.com/pricing/calculator/).

**تدریسی سہولتیں:** SQL کی عوامی نیٹ ورکنگ فعال ہے۔ `AllowAzureServices`
دیگر صارفین کی سبسکرپشنز سے Azure کے ذریعے آنے والی ٹریفک کی بھی اجازت دیتا ہے،
مگر پھر بھی Entra اجازت کے تابع ہے۔ `DeveloperBootstrap` اجازت دیتا ہے
آپ کے فراہم کردہ ایک IP پتے کو اور اسے برقرار رکھتا ہے، تاکہ بوٹسٹریپ دوبارہ چلانے پر/مقامی ڈیولپمنٹ کام کرے۔
ضرورت نہ رہنے پر یہ قاعدہ ہٹا دیں، یا azd کے ذریعے پورا نمونہ حذف کریں۔
پیداواری استعمال کے لیے API توثیق، نجی/محدود دائرۂ کار والی نیٹ ورکنگ، باضابطہ
منتقلیاں، مشاہدہ پذیری کا جائزہ، بیک اپ/بحالی کی جانچ، اور انحصارات کی تازہ کاری بھی درکار ہیں۔

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

حذف کرنے کے اشارے کا جائزہ لیں اور صرف نمونے کے مختص وسائل ہٹائیں۔
اپنی مقامی ٹیسٹ امیج کو اس کمانڈ سے ہٹائیں `docker image rm database-app:local`.

## سرکاری حوالے

عمل درآمد کا ان ذرائع سے جائزہ **2026-12-10**.
کلاؤڈ تعیناتی، Entra توثیق/اجازتوں اور ٹیلیمیٹری کے ڈیٹا کی وصولی کے لیے اب بھی
حقیقی سبسکرپشن درکار ہے؛ مقامی فرضی ٹیسٹ ان کی تصدیق نہیں کرتے۔

• [Python کی مستحکم ریلیزیں](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: Python سیٹ اپ](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Microsoft OpenTelemetry Distro کا ماخذ](https://github.com/microsoft/opentelemetry-distro-python)
• [azd کے ساتھ App Service کنٹینرز](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [azd ہُکس](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [Linux پر ODBC Driver 18](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [ODBC Entra رسائی ٹوکنز](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [SID اور TYPE کے ساتھ CREATE USER](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Azure SQL Entra کنفیگریشن](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[کنٹینر کی مثالیں](../../../../examples/container-app) · [کورس کا مرکزی صفحہ](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->