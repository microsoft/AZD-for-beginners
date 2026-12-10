# App Service پر Flask اور Azure SQL

**سطح:** درمیانی · **وقت:** ضروری تیاری سمیت 30–60 منٹ

یہ نمونہ Python Flask کی ایک read API کو **Linux App Service** اور ایک Basic
Azure SQL ڈیٹابیس پر تعینات کرتا ہے۔ اس میں سورس، Bicep اور azd کی ترتیب شامل ہے۔ یہ ایک
سیکھنے کی ایپلی کیشن ہے، پروڈکشن کے لیے تیار ڈیٹابیس آرکیٹیکچر نہیں۔

## آپ کیا سیکھیں گے

- Bicep کے ذریعے App Service، SQL اور مانیٹرنگ کے وسائل فراہم کریں۔
- اسناد کو محفوظ کیے بغیر انکرپٹ شدہ SQL کنکشن ترتیب دیں۔
- Gunicorn ورکرز شروع کرنے سے پہلے اسکیما شروع کریں۔
- ابتدائی ڈیٹا، نہ ملنے کے جوابات اور ڈیٹابیس کی صحت کی تصدیق کریں۔

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service — Flask]
    Web -->|ODBC + encrypted SQL connection| SQL[Azure SQL — products table]
    Web -. application log traces .-> AI[Application Insights]
```

وسائل: مخصوص ریسورس گروپ، B1 Linux App Service پلان، Python 3.11 Web
App، SQL سرور اور Basic 2-GB ڈیٹابیس، Application Insights اور Log Analytics۔
Web App استعمال کرتا ہے **سورس/ZIP تعیناتی اور Oryx کے ذریعے انحصارات کی تنصیب**;
`azd deploy` اختیاری Dockerfile کو نہ بناتا ہے نہ تعینات کرتا ہے۔

## ضروریات

- تازہ ترین مستحکم [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (جائزے کے وقت شائع شدہ ریلیز: 1.37.2).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) تصدیق کے لیے۔
- Azure سبسکرپشن، درج وسائل بنانے کی اجازتیں اور علاقائی کوٹا۔
- Python **3.11** مقامی ڈیولپمنٹ کے لیے؛ شامل کردہ `pyodbc==5.0.1` کے لیے درکار ہو سکتے ہیں
  نئے Python ورژنز پر مقامی بلڈ ٹولز۔
- Microsoft ODBC Driver 18 (یا 17) مقامی مشینوں پر SQL Server کے لیے۔ `pip install
  pyodbc` سسٹم ڈرائیور انسٹال نہیں کرتا۔ ملاحظہ کریں
  [ODBC کی تنصیب](https://learn.microsoft.com/sql/connect/odbc/download-odbc-driver-for-sql-server).
- صرف اسی صورت میں Docker جب اختیاری کنٹینر کو مقامی طور پر آزما رہے ہوں۔

```bash
azd version
az version
azd auth login
az login
```

دونوں ٹولز میں ایک ہی سبسکرپشن استعمال کریں۔ نیچے دیے گئے کمانڈ Bash استعمال کرتے ہیں۔

## تعینات کریں

ریپوزٹری کی جڑ سے:

```bash
cd examples/database-app
azd env new sql-demo
azd provision
azd deploy
WEB_URL=$(azd env get-value WEB_APP_URI)
WEB_NAME=$(azd env get-value WEB_APP_NAME)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
```

ایک معاونت یافتہ علاقہ منتخب کریں۔ `sqlAdminLogin` بطورِ طے شدہ `sqladmin`استعمال کرتا ہے؛ مطلوبہ
`sqlAdminPassword` محفوظ پیرامیٹر ہے۔ اشارہ ملنے پر مضبوط پاس ورڈ دیں۔
تعیناتی کی اسناد کو Git اور ایشو رپورٹس سے باہر رکھیں۔ موجودہ کنکشن
اسٹرنگ میں پاس ورڈ کی ایسی interpolations متوقع ہیں جن میں کنکشن اسٹرنگ کے delimiter شامل نہ ہوں، مثلاً
؛ ایسی اقدار استعمال کرنے سے پہلے escaping کو مناسب بنائیں۔ `;`؛ ایسی اقدار استعمال کرنے سے پہلے escaping کو مناسب بنائیں۔

Bicep ایک startup command ترتیب دیتا ہے جو چلاتا ہے `init_database()` **اس سے پہلے کہ** Gunicorn
ورکرز شروع ہوں۔ یہ ضروری ہے کیونکہ `app:app` چلانے سے
Python کا `if __name__ == '__main__'` بلاک نہیں چلتا۔ نئے ڈیٹابیس پر، initialization
بناتا ہے `products` اور پانچ قطاریں داخل کرتا ہے۔ یہ سیکھنے کے لیے ایک سادہ ابتدائی ڈیٹا ہے،
ایک ساتھ متعدد سرورز کے لیے migration framework نہیں؛ مثالیں بڑھانے سے پہلے مناسب migrations استعمال کریں۔

اگر کنکشن اسٹرنگ میں ڈرائیور کا نام واضح طور پر نہ دیا گیا ہو تو ایپ پہلے نصب شدہ Microsoft ODBC Driver 18، پھر 17 منتخب کرتی ہے۔
اگر دونوں میں سے کوئی موجود نہ ہو تو startup میں قابلِ عمل تنصیب کی ہدایت کے ساتھ خرابی آتی ہے۔
منتخب کردہ
App Service runtime میں ڈرائیور کی دستیابی کی تصدیق کریں، اسے فرض نہ کریں۔

## تصدیق کریں

```bash
curl --fail-with-body "${WEB_URL}/"
curl --fail-with-body "${WEB_URL}/health"
curl --fail-with-body "${WEB_URL}/products"
curl --fail-with-body "${WEB_URL}/products/1"
curl -i "${WEB_URL}/products/999"
```

متوقع نتیجہ:

- `/` endpoint کی معلومات واپس کرتا ہے۔
- `/health` 200 کے ساتھ `{"status":"healthy","database":"connected"}`.
- `/products` نئے ڈیٹابیس پر ابتدائی پانچ مصنوعات واپس کرتا ہے۔
- `/products/1` 1299.99 قیمت کے ساتھ Laptop واپس کرتا ہے۔
- غیر موجود پروڈکٹ 404 کے ساتھ واپس آتی ہے `{"error":"Product not found"}`.

API صرف پڑھنے کے لیے ہے۔ کوئی POST/PUT/DELETE route یا براؤزر UI موجود نہیں۔
ڈیٹابیس کنکشن کی ناکامی، `/health`کی جانب سے 503 واپس کرتی ہے؛ یہ کامیابی نہیں۔

## فائلیں اور ترتیب

```text
azure.yaml                         # Python App Service source deployment
infra/main.bicep
infra/main.parameters.json
infra/abbreviations.json
infra/resources/sql-server.bicep
infra/resources/sql-database.bicep
infra/resources/app-service-plan.bicep
infra/resources/web-app.bicep       # Settings + initialization/startup command
infra/resources/app-insights.bicep
src/web/app.py
src/web/requirements.txt
src/web/Dockerfile                 # Optional local container, not the azd target
.env.sample
```

`SQL_CONNECTION_STRING` Web App ماڈیول کو ایک محفوظ Bicep پیرامیٹر کے طور پر دیا جاتا ہے
اور App Service کی ترتیبات میں محفوظ ہوتا ہے، تعیناتی کے آؤٹ پٹس میں نہیں۔
`APPLICATIONINSIGHTS_CONNECTION_STRING` لاگ ایکسپورٹ ترتیب دیتا ہے۔
`SCM_DO_BUILD_DURING_DEPLOYMENT=true` سرور کی جانب سے انحصارات کی تنصیب فعال کرتا ہے۔
من مانے `azd env` ویلیوز ترتیب دینے سے خودکار طور پر ایپ کی ترتیبات تبدیل نہیں ہوتیں۔

SQL فائر وال کا `0.0.0.0` رول ان کنکشنز کی اجازت دیتا ہے جو **Azure سروسز،
بشمول دیگر صارفین کی سبسکرپشنز، سے آتے ہیں**, بشرطیکہ SQL توثیق استعمال ہو۔ یہ
صرف اس ایپ یا سبسکرپشن تک محدود نہیں۔ SQL کی عوامی نیٹ ورک رسائی فعال ہے۔
پروڈکشن سے پہلے محدود دائرے والا نیٹ ورکنگ اور غیر منتظم ایپ شناخت استعمال کریں۔

## مقامی ڈیولپمنٹ

Python 3.11 اور نصب شدہ Microsoft SQL ODBC ڈرائیور استعمال کریں:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/web/requirements.txt
export SQL_CONNECTION_STRING='Server=tcp:YOUR_SERVER.database.windows.net,1433;Database=YOUR_DATABASE;UID=YOUR_USER;PWD=YOUR_PASSWORD;Encrypt=yes;TrustServerCertificate=no;Connection Timeout=30;'
python src/web/app.py
```

پلیس ہولڈرز کو محفوظ طریقے سے بدلیں۔ نقل کی گئی `.env` فائل خودکار طور پر **لوڈ نہیں ہوتی**
اس ایپلی کیشن کے ذریعے۔ اس کے بجائے اپنے موجودہ شیل میں متغیرات export کریں۔
لیپ ٹاپ سے Azure SQL استعمال کرنے کے لیے عارضی طور پر صرف اپنا عوامی IP اجازت دیں:

```bash
SQL_SERVER=$(azd env get-value SQL_SERVER_NAME)
MY_IP=YOUR_PUBLIC_IP
az sql server firewall-rule create -g "$RG_NAME" -s "$SQL_SERVER" \
  -n AllowMyLearningIP --start-ip-address "$MY_IP" --end-ip-address "$MY_IP"
```

آزمایش کے بعد رول ہٹا دیں:

```bash
az sql server firewall-rule delete -g "$RG_NAME" -s "$SQL_SERVER" -n AllowMyLearningIP
```

اس مثال کی ڈائریکٹری سے اختیاری کنٹینر آزمائیں:

```bash
docker build -t sql-flask:local src/web
docker run --rm -p 8000:8000 -e SQL_CONNECTION_STRING sql-flask:local
```

یہ image اپنے Debian 12 پیکیج ریپوزٹری سے Driver 18 انسٹال کرتی ہے جو اس کے
Bookworm بیس سے مطابقت رکھتی ہے، ڈیٹابیس کو ایک بار شروع کرتی ہے، پھر Gunicorn چلاتی ہے۔

## مانیٹرنگ اور خرابیوں کا ازالہ

فعال کریں/startup کی تشخیص کے لیے App Service کے فائل سسٹم کے ایپلیکیشن لاگز دیکھیں:

```bash
az webapp log config --name "$WEB_NAME" --resource-group "$RG_NAME" \
  --application-logging filesystem --level information
az webapp log tail --name "$WEB_NAME" --resource-group "$RG_NAME"
```

یہ کوڈ ایپلیکیشن کے **لاگ ٹریسز** ایک پرانے OpenCensus handler کے ذریعے export کرتا ہے۔
یہ Flask کی درخواستوں کی خودکار/dependency tracing، Live Metrics،
SQL auditing، diagnostic settings یا alerts ترتیب نہیں دیتا۔ ان کے لیے الگ سیٹ اپ درکار ہے۔
نئی instrumentation کے لیے Azure Monitor OpenTelemetry کو ترجیح دیں۔

API درخواستیں کرنے کے بعد Application Insights Logs میں:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products" or message contains "Health check"
| project timestamp, message, severityLevel
```

ڈیٹا آنے میں تاخیر کی گنجائش رکھیں۔ اس صرف لاگ والی instrumentation کے لیے Request-table یا Live Metrics کی سرگرمی تکمیل
کا معیار نہیں ہے۔

- **ڈرائیور موجود نہیں:** runtime میں `pyodbc.drivers()` دیکھیں اور ایک معاونت یافتہ
  Microsoft ODBC ڈرائیور انسٹال کریں۔ صرف Python پیکیج کافی نہیں۔
- **کنکشن کی ناکامی:** SQL کی ترتیبات، اسناد، فائر وال اور منتخب کردہ
  سبسکرپشن چیک کریں۔ خرابی سے بچنے کے لیے encryption بند نہ کریں۔
- **پروڈکٹس کی ٹیبل موجود نہیں:** تصدیق کریں کہ Bicep startup command تعینات ہوئی ہے؛
  صرف `gunicorn app:app` چلانے سے initialization نہیں ہوتا۔
- **پیکیج بنانے میں ناکامی:** Python 3.11 استعمال کریں یا مقامی بلڈ کی ضروریات فراہم کریں۔
- **صفر قیمت والا ڈیٹا:** صفر ایک درست اعشاری قیمت ہے؛ اسے 0.0 کے طور پر سیریلائز ہونا چاہیے،
  نہ کہ `null`.

## عملی مشقیں

### مشق 1: غیر موجود پروڈکٹ کے رویے کی تصدیق

**ابتدائی صورت:** تعینات شدہ API اور `WEB_URL` اوپر دیے گئے۔
**مقصد:** غیر موجود قطار اور خراب ڈیٹابیس میں فرق کرنا۔
ان کمانڈز کے ذریعے `/health` اور `/products/999` کی درخواست کریں۔
**کامیابی کے معیار / جواب:** health کے لیے 200، غیر موجود پروڈکٹ کے لیے 404 (500 یا 503 نہیں).
**عام مسئلہ:** یہ فرض کرنا کہ not-found جواب سے ثابت ہوتا ہے کہ SQL کنکشن خراب ہے۔

### مشق 2: ابتدائی قیمت تبدیل کریں

**ابتدائی صورت:** Azure SQL Query Editor، نمونہ ڈیٹابیس سے منسلک۔
**مقصد:** دکھانا کہ API کا ڈیٹا SQL میں محفوظ ہے، پراسیس کی میموری میں نہیں۔

```sql
UPDATE products SET price = 0 WHERE id = 1;
SELECT id, name, price FROM products WHERE id = 1;
```

درخواست کریں `${WEB_URL}/products/1`. **کامیابی کے معیار:** قیمت `0.0`ہے، `null`.
اصل قیمت بحال کریں:

```sql
UPDATE products SET price = 1299.99 WHERE id = 1;
```

**عام مسئلہ:** Python کی seed list میں ترمیم کرنے سے SQL میں پہلے سے موجود قطاریں اپ ڈیٹ نہیں ہوتیں۔
اسکیما یا/ڈیٹا کی مشقیں پروڈکشن ڈیٹابیس پر نہ کریں۔

### مشق 3: صرف پڑھنے والا count endpoint شامل کریں

**ابتدائی صورت:** `src/web/app.py`.
**مقصد:** بغیر پیرامیٹر والی aggregate query کے ذریعے API میں اضافہ کرنا۔
اس سے پہلے شامل کریں `if __name__ == '__main__':` بلاک:

```python
@app.route('/product-count')
def product_count():
    from contextlib import closing
    with closing(get_db_connection()) as conn, closing(conn.cursor()) as cursor:
        cursor.execute("SELECT COUNT(*) FROM products")
        return jsonify({'count': cursor.fetchone()[0]})
```

چلائیں `azd deploy web`، پھر درخواست کریں `${WEB_URL}/product-count`.
**کامیابی کے معیار:** 200 اور `{"count":5}` بغیر تبدیلی والے ابتدائی ڈیٹابیس پر۔
**عام مسئلہ:** route میں تبدیلی کرنا مگر اسے دوبارہ تعینات کرنا بھول جانا۔
پروڈکشن کے لیے خرابیوں سے نمٹنے کا طریقہ اور/ٹیسٹ شامل کریں؛ اس مختصر مشق کی توجہ query پر ہے۔

## اخراجات، پروڈکشن کی خامیاں اور صفائی

B1 App Service اور Basic ڈیٹابیس فراہم کیے رہنے کے دوران بل کیے جاتے ہیں۔
Web App کو روکنے سے **نہیں** App Service پلان کی بلنگ رکتی۔ لاگز اور اسٹوریج کے اضافی اخراجات ہو سکتے ہیں۔
موجودہ علاقائی قیمتیں معلوم کرنے کے لیے [Azure pricing calculator](https://azure.microsoft.com/pricing/calculator/)
استعمال کریں۔ F1 پر منتقل ہونے کے لیے `alwaysOn`;
کو غیر فعال کرنا بھی ضروری ہے؛ یہ ایک سطر میں بدل کر استعمال کرنے کا متبادل نہیں۔ SQL serverless خودکار طور پر مفت نہیں ہوتا۔

پروڈکشن کے کاموں میں کم سے کم مراعات والی ایپ شناخت شامل ہے (SQL ایڈمن نہیں),
توثیق/اختیار دہی، نجی نیٹ ورکنگ، محفوظ migrations، کنکشن
پولنگ/لائف سائیکل کا جائزہ، ٹیلیمیٹری، آڈٹنگ، الرٹس، ٹیسٹ اور بحالی کے طریقۂ کار شامل ہیں۔
Redis caching اور اضافی ٹیبلز ڈیولپمنٹ کے خیالات ہیں، نافذ شدہ مشقیں نہیں۔

اس مثال کی ڈائریکٹری سے:

```bash
azd down
```

حذف کرنے کی تصدیق کا جائزہ لیں اور تصدیق کریں کہ مخصوص ریسورس گروپ ہٹا دیا گیا ہے۔
ایسے گروپس حذف نہ کریں جن میں غیر متعلقہ ڈیٹا ہو۔

[کنٹینر کی مثالیں](../../../../examples/container-app) ·
[AI ڈیولپمنٹ](../../docs/chapter-02-ai-development/README.md) ·
[کورس کا مرکزی صفحہ](../../README.md) · [مسئلے کی اطلاع دیں](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->