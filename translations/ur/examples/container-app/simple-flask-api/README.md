# سادہ Flask API — Azure Container Apps

**سطح:** ابتدائی · **وقت:** سیٹ اپ سمیت 30–45 منٹ

Azure Developer CLI کے ذریعے Python Flask CRUD API تعینات کریں (azd)۔ ماخذ، Dockerfile،
Bicep اور تعیناتی کے پیرامیٹرز شامل ہیں۔ یہ ایک **سیکھنے کے لیے نمونہ**, ہے،
پروڈکشن کے لیے تیار API نہیں۔

## آپ کیا سیکھیں گے

- azd کے ذریعے کنٹینر بنائیں اور شائع کریں۔
- انگریس اور لائیونیس/اور ریڈینیس پروبز ترتیب دیں۔
- CRUD جوابات کی توثیق کریں اور ایپلیکیشن لاگز دیکھیں۔
- سمجھیں کہ ان میموری ڈیٹا پائیدار ایپلیکیشنز کے لیے موزوں کیوں نہیں ہے۔

```mermaid
flowchart LR
    Client -->|HTTPS| API[Flask API — Container App]
    API --> Memory[Process-local item dictionary]
    API -->|stdout| Logs[Container Apps / Log Analytics]
```

**اہم:** آئٹمز ایک ہی پروسیس میں محفوظ ہوتے ہیں۔ طے شدہ ترتیب میں **Gunicorn کا ایک ورکر،
0–1 ریپلیکا**, ورکرز کے درمیان ڈیٹا کے عدم مطابقت سے بچنے کے لیے جان بوجھ کر رکھی گئی ہیں/۔
ری اسٹارٹ، ریویژن کی تبدیلی، یا اسکیل ٹو زیرو پر آئٹمز ضائع ہو جاتے ہیں۔ ریپلیکا کی تعداد بڑھانے
کے لیے مشترکہ مستقل اسٹوریج درکار ہے۔ API میں تصدیق یا اجازت کا نظام نہیں ہے۔

## ضروریات

- [azd کا موجودہ مستحکم ورژن](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (جائزے کے وقت، 2026-12-10، توثیق شدہ ریلیز: 1.40.1).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) توثیق کے لیے۔
- Docker، اور اس کا ڈیمون چل رہا ہو؛ طے شدہ مقامی امیج بنانے کے لیے یہ ضروری ہے۔
- Azure سبسکرپشن، وسائل بنانے اور رول تفویض کرنے کی اجازتیں، اور Container Apps کے لیے علاقائی کوٹہ۔
- نیچے دیے گئے کمانڈز کے لیے Bash (یا اس کے مساوی PowerShell).
- اختیاری مقامی ڈیولپمنٹ کے لیے Python 3.15۔

```bash
azd version
az version
docker info
azd auth login
az login
```

CLI ٹولز کے لاگ ان سیشن الگ الگ ہیں۔ دونوں میں ایک ہی سبسکرپشن استعمال کریں۔

## فوری آغاز

ریپوزٹری کی روٹ ڈائریکٹری سے:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
API_NAME=$(azd env get-value API_NAME)
curl --fail-with-body "${API_URL}/health"
```

متوقع نتیجہ: HTTP 200 اور JSON جس میں `"status":"healthy"`,
`"service":"simple-flask-api"`، اور موجودہ UTC ٹائم اسٹیمپ ہو۔
وسائل کی فراہمی اور امیج بنانے میں عموماً کئی منٹ لگتے ہیں؛ دورانیہ مختلف ہو سکتا ہے۔

ابتدائی فراہمی میں عوامی hello-world امیج استعمال ہوتی ہے جو پورٹ 80 پر سن رہی ہوتی ہے۔
`azure.yaml` منتخب کرتا ہے `infra/app/api.bicep` اور اس کی مطابقت رکھنے والی پیرامیٹر فائل
سروس کی تعیناتی کے لیے، جو امیج، انگریس اور پروبز کو پورٹ 8000 پر منتقل کرتی ہے۔
تعیناتی کے ان پیرامیٹرز کو حذف نہ کریں۔

انٹیگریشن کے لیے، Bicep کے مرکزی اِن پٹس بدستور `environmentName`, `location`,
اور اختیاری `apiImage`. `main.parameters.json` کو ان سے منسلک کرتے ہیں `AZURE_ENV_NAME`,
`AZURE_LOCATION`، اور `SERVICE_API_IMAGE_NAME` (بوٹسٹریپ کے متبادل سمیت).
سروس کی تعیناتی مرکزی آؤٹ پٹس استعمال کرتی ہے `AZURE_CONTAINER_ENVIRONMENT_ID`,
`AZURE_CONTAINER_REGISTRY_NAME`، اور `AZURE_CONTAINER_REGISTRY_ENDPOINT`.
استعمال کریں `API_NAME`, `API_ENDPOINT`، اور `AZURE_RESOURCE_GROUP` توثیق کے لیے۔
صارف کی جانب سے دیے جانے والے نئے اسناد یا فراہمی کے پیرامیٹرز موجود نہیں ہیں۔

## CRUD کی توثیق

درج ذیل کو باری باری چلائیں، اور اس دوران وہی ریپلیکا فعال رہنے دیں:

```bash
# Create: HTTP 201; note the returned id (1 for a fresh process).
curl -i -X POST "${API_URL}/api/items" \
  -H "Content-Type: application/json" \
  -d '{"name":"Test Item","description":"My first item"}'

# Read list: HTTP 200, total 1 in a fresh process.
curl --fail-with-body "${API_URL}/api/items"

# Replace 1 if your create response returned another id.
curl --fail-with-body "${API_URL}/api/items/1"
curl -i -X PUT "${API_URL}/api/items/1" \
  -H "Content-Type: application/json" -d '{"name":"Updated Item"}'
curl -i -X DELETE "${API_URL}/api/items/1"
curl -i "${API_URL}/api/items/1"
```

کامیابی: POST 201، پڑھنے کی درخواستیں/PUT 200، DELETE 204 بغیر باڈی کے، پھر غیر موجود آئٹم کے لیے 404۔
غلط فارمیٹ والا/غیر آبجیکٹ JSON، خالی/غیر اسٹرنگ نام، یا غیر اسٹرنگ تفصیل
400 واپس کرتا ہے۔ غلط درخواستیں آئٹمز تخلیق یا تبدیل نہیں کرتیں۔
اگر درخواستوں کے درمیان کوئی آئٹم غائب ہو جائے تو ری اسٹارٹ یا اسکیل ٹو زیرو کی جانچ کریں؛
یہ ان میموری کی دانستہ حد ہے، مستقل اسٹوریج نہیں۔

| اینڈپوائنٹ | طریقے |
|---|---|
| `/` | GET — سروس کی معلومات |
| `/health` | GET — لائیونیس/ریڈینیس |
| `/api/items` | GET، POST |
| `/api/items/{id}` | GET، PUT، DELETE |

## لاگز اور ترتیب

```bash
az containerapp logs show --name "$API_NAME" --resource-group "$RG_NAME" --follow
```

متوقع نتیجہ: Gunicorn کا آغاز، درخواستوں کے ایکسس لاگز، اور ایپلیکیشن کے پیغامات۔
`azd monitor --logs` پورٹل کا منظر کھولتا ہے؛ یہ ٹرمینل پر لاگز کی مسلسل ترسیل نہیں کرتا۔
Application Insights فراہم کیا گیا ہے، لیکن **اس Flask کوڈ میں اس کی انسٹرومینٹیشن نہیں کی گئی**;
stdout لاگز کے لیے Container Apps کا/Log Analytics استعمال کریں۔

ترمیم کریں `infra/app/api.bicep` CPU کے لیے/میموری، ریپلیکا کی حدود، یا اسکیل کے قواعد، پھر
چلائیں `azd up`۔ طے شدہ قدریں 0.5 vCPU، 1 GiB، کم از کم 0 / زیادہ سے زیادہ 1 ریپلیکا، اور
50 بیک وقت درخواستوں کی HTTP حد ہیں۔ اسکیل ٹو زیرو سے کولڈ اسٹارٹ میں تاخیر ہو سکتی ہے۔

رجسٹری کے ایڈمن پاس ورڈ غیر فعال ہیں۔ ایپ نجی امیجز حاصل کرنے کے لیے اپنی
اور رجسٹری تک محدود کردہ اسائنمنٹ والی مینیجڈ شناخت استعمال کرتی ہے۔ `AcrPull` شناخت کو برقرار رکھیں
اور اس مثال میں تبدیلی کرتے وقت رول اسائنمنٹ کو ایپ ماڈیول کے ساتھ رکھیں۔
ماحول کے نام 25 حروف تک محدود ہیں تاکہ تیار کردہ ایپ کا نام
Container Apps کی 32 حروف کی حد میں سما سکے۔

من مانے `azd env set MAX_REPLICAS`, `API_KEY`, `LOG_LEVEL`، یا
`SCALE_TO_ZERO_TIMEOUT` ویلیوز اس ٹیمپلیٹ یا ایپ سے منسلک **نہیں ہیں۔**.
ویلیو مقرر کرنے سے وہ خودکار طور پر رن ٹائم ماحول کا متغیر نہیں بنتی۔
امیج واضح طور پر پورٹ 8000 سے منسلک ہوتی ہے؛ پورٹ تبدیل کرنے کی صورت میں Dockerfile، Bicep انگریس، اور پروبز
سب کو ساتھ ساتھ اپ ڈیٹ کریں۔

## فائلیں

```text
azure.yaml
infra/main.bicep
infra/main.parameters.json
infra/app/container-apps.bicep       # Environment, registry, monitoring
infra/app/api.bicep                  # App, ingress, probes, scale settings
infra/app/api.parameters.json        # Image and resource values for azd deploy
src/app.py
src/Dockerfile
src/requirements.txt
```

## مقامی ڈیولپمنٹ

اس مثال کی ڈائریکٹری سے:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/requirements.txt
python -m unittest discover -s src -p 'test_app.py' -v
python src/app.py
```

کسی دوسرے ٹرمینل میں، `http://localhost:8000/health` اور CRUD اینڈپوائنٹس کی جانچ کریں۔
یا اصل امیج بنائیں اور چلائیں:

```bash
docker build -t flask-api:local ./src
docker run --rm -p 8000:8000 flask-api:local
```

متوقع سورس ٹیسٹ کا نتیجہ: پانچ ٹیسٹ کامیاب۔ ان میں CRUD، غلط فارمیٹ والا JSON،
تبدیلی کے بغیر غلط اِن پٹ، صحت، اور غیر موجود روٹس شامل ہیں۔ امیج ایک
غیر روٹ صارف اور Gunicorn کے ایک ورکر کے طور پر چلتی ہے؛ مقامی پروسیس کی
ڈکشنری کو بدلے بغیر ورکرز کی تعداد نہ بڑھائیں۔ دیکھیں [ورژن اور HTTP ٹیسٹ گائیڈ](../README.md#versions-and-local-regression-checks)
میں متعین ریلیزز، سرکاری حوالہ جات، مرر کی ترتیب، اور حقیقی کنٹینر کے ٹیسٹ موجود ہیں۔

پہلی تعیناتی کے بعد صرف کوڈ میں تبدیلیوں کے لیے چلائیں `azd deploy api`.
Bicep میں تبدیلیوں کے لیے، چلائیں `azd up` تاکہ دوبارہ وسائل فراہم اور تعینات کیے جا سکیں۔

## عملی مشقیں

### 1. اِن پٹ کی نامنظوری کی توثیق کریں

**ابتدائی حالت:** تعینات کردہ API، `API_URL` اوپر دی گئی۔
**مقصد:** توثیق کریں کہ API غلط JSON ساختوں اور غائب ناموں کو مسترد کرتی ہے۔

```bash
curl -i -X POST "${API_URL}/api/items" \
  -H "Content-Type: application/json" -d '[]'
curl -i -X POST "${API_URL}/api/items" \
  -H "Content-Type: application/json" -d '{"name":""}'
```

**کامیابی کے معیار / حل:** دونوں 500 کے بجائے JSON خرابی کے ساتھ 400 واپس کرتے ہیں۔
**عام مسئلہ:** JSON کا content-type ہیڈر شامل نہ کرنا۔

### 2. صرف پڑھنے کے لیے ورژن اینڈپوائنٹ شامل کریں

**ابتدائی حالت:** `src/app.py`. **مقصد:** API میں توسیع کریں اور اسے دوبارہ تعینات کریں۔
اس سے پہلے یہ شامل کریں `if __name__ == '__main__':` بلاک:

```python
@app.route('/version', methods=['GET'])
def version():
    return jsonify({'version': '1.0.0'})
```

چلائیں `azd deploy api`، پھر `curl --fail-with-body "${API_URL}/version"`.
**کامیابی کے معیار:** HTTP 200 اور `{"version":"1.0.0"}`.
**عام مسئلہ:** روٹ کو بلاک کرنے والے `app.run()` کال کے بعد رکھنا، جب
کے ساتھ جانچ کر رہے ہوں `python src/app.py`.

### معلومات کا جائزہ

ایک ورکر پائیدار ڈیٹا کے لیے ناکافی کیوں ہے؟ کیونکہ ایک ہی پروسیس بھی ری اسٹارٹ پر
اپنی ڈکشنری کھو دیتا ہے۔ پروڈکشن ورژن کو مستقل مشترکہ اسٹوریج،
تصدیق، اجازت، مائیگریشنز، ٹیسٹس، اور آپریشنل نگرانی درکار ہیں۔

## لاگت اور خرابیوں کا ازالہ

اس بات کی ضمانت نہیں کہ یہ $0 لاگت والی تعیناتی ہے: بنیادی رجسٹری اور لاگ اسٹوریج کی/اِن جیسٹ
سے اخراجات ہو سکتے ہیں، چاہے ایپ کی کمپیوٹ لاگت صفر ہو۔ اپنے علاقے کے لیے
[قیمتوں کا کیلکولیٹر](https://azure.microsoft.com/pricing/calculator/) استعمال کریں۔

- **Docker کی بلڈ ناکام ہو:** تو تصدیق کریں `docker info`، نیٹ ورک تک رسائی، اور انحصارات۔
- **ایپ غیر صحت مند ہو:** تو کنسول/اور سسٹم لاگز دیکھیں، اور تصدیق کریں کہ امیج پورٹ، انگریس،
  اور پروبز ایک دوسرے سے مطابقت رکھتے ہیں۔ پلیس ہولڈر کو Flask پورٹ پر پروب نہیں کرنا چاہیے۔
- **403/اجازتیں:** سبسکرپشن اور وسائل بنانے کی اجازتوں کی تصدیق کریں۔
- **آئٹمز غائب ہو جائیں:** تو ری اسٹارٹ پر ان میموری حالت ری سیٹ ہو جاتی ہے/یا اسکیل ٹو زیرو ہو جاتا ہے؛ ڈیٹابیس شامل کریں
  تاکہ ڈیٹا پائیدار رہے۔

## صفائی اور اگلے اقدامات

```bash
azd down
```

حذف کرنے کے پیغام کا جائزہ لیں اور تصدیق کریں کہ مخصوص ریسورس گروپ حذف ہو گیا ہے۔
ایسے ریسورس گروپ پر تباہ کن صفائی نہ کریں جس میں غیر متعلقہ ڈیٹا موجود ہو۔

[اگلا: ڈیٹابیس ایپ](../../../../../examples/database-app) · [مائیکروسروسز](../../../../../examples/container-app/microservices) ·
[کنٹینر کا جائزہ](../README.md) · [کورس کا صفحہ](../../../README.md) ·
[مسئلے کی اطلاع دیں](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->