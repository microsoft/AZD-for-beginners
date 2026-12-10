# مثالیں — انگریزی ماخذ اور Azure نمونے

یہ سیکھنے کے نمونے ہیں، پروڈکشن کے لیے تصدیق شدہ ایپلیکیشنز نہیں۔ ہر
مثال کی شرائطِ استعمال، حدود، اخراجات اور صفائی کی ہدایات پڑھیں، اس سے پہلے کہ
کمانڈز چلائیں۔ اپنی سبسکرپشن میں Azure کی دستیابی اور کوٹے ضرور جانچیں۔

- [کورس کا مرکزی صفحہ](../README.md)
- [انسٹالیشن](../docs/chapter-01-foundation/installation.md)
- [مسائل کا حل](../docs/chapter-07-troubleshooting/common-issues.md)

## مقامی طور پر حقیقت میں کیا موجود ہے

یہاں **چار ایپلیکیشن نمونے** اور **ایک انفراسٹرکچر اسکیفولڈ**:

| مثال | مقامی نفاذ | سیکھنے کا مقصد | سطح |
|---|---|---|---|
| [سادہ Flask API](../../../examples/container-app/simple-flask-api) | Flask CRUD API، Dockerfile، Bicep، `azure.yaml` | کنٹینر کی تعیناتی، پروبز، لاگز | ابتدائی |
| [دو سروسز پر مشتمل مائیکروسروسز](../../../examples/container-app/microservices) | Node.js گیٹ وے اور صرف پڑھنے کی سہولت والی Python پروڈکٹ سروس، Dockerfiles، Bicep، `azure.yaml` | اندرونی HTTPS مواصلت، آزادانہ اسکیلنگ | درمیانی |
| [ڈیٹابیس ایپ](../../../examples/database-app) | Flask پڑھنے کی API، Azure SQL، App Service، Bicep، `azure.yaml` | SQL کنیکٹیویٹی، ابتدا کاری، لاگز | درمیانی |
| [Azure OpenAI چیٹ](../../../examples/azure-openai-chat) | مقامی Python CLI، Azure OpenAI اور Key Vault Bicep، صرف انفراسٹرکچر `azure.yaml` | ماڈل کی فراہمی، چیٹ کی سرگزشت، ٹوکن کے تخمینے | درمیانی |
| [ریٹیل انفراسٹرکچر](../../../examples/retail-multiagent-arm-template) | ARM ٹیمپلیٹ، پیرامیٹرز، Bash تعیناتی اسکرپٹ؛ **صرف hello-world کنٹینرز** | مستقبل کی کثیر ایجنٹ ایپلیکیشن کے لیے انفراسٹرکچر | اعلیٰ |

یہ [ریٹیل منظرنامہ](retail-scenario.md) ایک **آرکیٹیکچر کا خاکہ**, ہے،
مکمل کثیر ایجنٹ نفاذ نہیں۔ اس میں ریٹیل ایجنٹ کا کوئی کوڈ، چیٹ فرنٹ اینڈ، روٹر
API، سرچ ڈیٹا پائپ لائن، تشخیصی CLI، خودکار فیل اوور، یا پروڈکشن کے لیے
مضبوطی شامل نہیں۔ ان سب کو الگ سے ڈیزائن، تیار اور ٹیسٹ کرنا ہوگا۔

یہ [مائیکروسروسز کا جائزہ](microservices/README.md) قابلِ اجرا
دو سروسز کے نمونے کی طرف رہنمائی کرتا ہے؛ یہ تعیناتی کی کوئی اور ڈائریکٹری نہیں ہے۔

## تجویز کردہ سیکھنے کا راستہ

1. Flask API تعینات کریں اور تصدیق کریں کہ `/health` اور CRUD آپریشنز کام کرتے ہیں۔
2. ڈیٹابیس ایپ تعینات کریں اور اس میں پہلے سے شامل پانچ مصنوعات کی تصدیق کریں۔
3. دو سروسز والی مثال تعینات کریں اور گیٹ وے سے پروڈکٹ تک درخواستوں کی تصدیق کریں۔
4. چیٹ کے وسائل فراہم کریں اور انٹرایکٹو CLI **مقامی طور پر**.
5. قابلِ عمل مثالیں مکمل کرنے کے بعد ریٹیل کے خاکے کا مطالعہ کریں۔

شرائط اور تصدیق سمیت، ہر ایپلیکیشن نمونے کے لیے تقریباً 30–60 منٹ رکھیں۔
ریٹیل کا نفاذ ایک الگ ترقیاتی منصوبہ ہے،
30 منٹ کی ورکشاپ نہیں۔ اس کے آرکیٹیکچر کو پڑھنے میں تقریباً 2–3 گھنٹے لگتے ہیں؛ نفاذ
اور پروڈکشن کے لیے تیاری میں گائیڈ میں دیے گئے مثالی
80–120 ترقیاتی گھنٹوں سے خاصا زیادہ وقت لگ سکتا ہے۔

## فوری آغاز

ریپوزٹری کی روٹ سے، پہلے کنٹینر نمونے کے لیے:

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

متوقع نتیجہ: HTTP 200 اور ایسا JSON جس میں `"status": "healthy"`.
مقامی کنٹینر بنانے کے لیے Docker کا چل رہا ہونا ضروری ہے۔

چیٹ کے لیے، [چیٹ README](azure-openai-chat/README.md)میں دی گئی ہدایات پر عمل کریں:
`azd provision`، Key Vault سے API کلید موجودہ شیل میں لوڈ کریں، انسٹال کریں
`src/requirements.txt`، اور چلائیں `python src/chat.py`۔ کوئی ہوسٹڈ چیٹ سروس موجود نہیں ہے۔

ریٹیل کے لیے، [ARM گائیڈ](retail-multiagent-arm-template/README.md).
استعمال کریں۔ اس میں `azure.yaml` موجود نہیں ہے اور اسے **نہ** کے ذریعے تعینات کیا گیا ہے یا ہٹایا گیا ہے `azd up`/`azd down`.

## اخراجات اور حدود

- تمام تعیناتیاں ایسے Azure وسائل بناتی ہیں جن کے چارجز لگتے ہیں۔ Scale-to-zero صرف
  ایپ کی کمپیوٹ صلاحیت پر لاگو ہوتا ہے؛ اس سے رجسٹری، ڈیٹابیس، اسٹوریج، سرچ یا لاگ کے اخراجات ختم نہیں ہوتے۔
- درست قیمتوں کا انحصار خطے، کرنسی، ٹریفک، ماڈل/SKU اور برقرار رکھنے کی مدت پر ہے۔
  تعیناتی سے پہلے [Azure قیمتوں کا کیلکولیٹر](https://azure.microsoft.com/pricing/calculator/)
  استعمال کریں اور Azure Cost Management میں بجٹ مقرر کریں۔
- Flask CRUD کا ڈیٹا میموری میں ہوتا ہے، ڈیفالٹ کے طور پر یہ صرف ایک ورکر اور زیادہ سے زیادہ ایک ریپلیکا تک
  محدود ہے۔ ری اسٹارٹ یا Scale-to-zero پر یہ غائب ہو جاتا ہے۔ یہ پائیدار اسٹوریج نہیں ہے۔
- پروڈکٹ مائیکروسروس صرف GET اینڈپوائنٹس فراہم کرتی ہے۔ کوئی آرڈر سروس، یوزر
  سروس، ڈیٹابیس، Service Bus، C#، یا Go نفاذ شامل نہیں ہے۔
- Application Insights کے وسائل ہر ایپلیکیشن کی خودکار طور پر انسٹرومینٹیشن نہیں کرتے۔
  ہر نمونے میں دیکھیں کہ حقیقتاً کون سا ٹیلیمیٹری ڈیٹا خارج ہوتا ہے۔
- نمونوں میں ایپلیکیشن کی تصدیق شامل نہیں ہے۔ پروڈکشن سے پہلے شناخت، اجازت کاری،
  مستقل اسٹوریج، نیٹ ورک کنٹرولز، ٹیسٹس اور آپریشنل طریقۂ کار شامل کریں۔

## بیرونی Azure Samples — الگ سے کلون کریں

یہ لنکس الگ ریپوزٹریز کے حوالے ہیں، **مقامی مثالیں نہیں**.
ان کی سیٹ اپ ہدایات، نفاذ، انحصارات اور اخراجات کی ذمہ داری ان کے منتظمین پر ہے۔

| نمونہ | توجہ کا مرکز |
|---|---|
| [Node.js + MongoDB ٹوڈو](https://github.com/Azure-Samples/todo-nodejs-mongo) | ڈیٹابیس کے ساتھ Node.js ایپلیکیشن |
| [C# + SQL ٹوڈو](https://github.com/Azure-Samples/todo-csharp-sql) | C# اور Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | C کے ساتھ جامد فرنٹ اینڈ# Functions اور SQL |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Python سرور لیس ایپلیکیشن |
| [Container Apps اسٹور API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | کنٹینرائزڈ اسٹور بیک اینڈ |
| [AI چیٹ کا فوری آغاز](https://github.com/Azure-Samples/get-started-with-ai-chat) | AI چیٹ ایپلیکیشن |
| [AI ایجنٹس کا فوری آغاز](https://github.com/Azure-Samples/get-started-with-ai-agents) | ایجنٹ ایپلیکیشن |
| [Search + OpenAI ڈیمو](https://github.com/Azure-Samples/azure-search-openai-demo) | سرچ اور حوالوں کے ساتھ RAG |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | گفتگو پر مبنی AI نمونہ |
| [Container Apps پر Java](https://github.com/Azure-Samples/java-on-aca) | Java مائیکروسروسز |

مزید پروجیکٹس دریافت کریں، اس میں [AZD ٹیمپلیٹ گیلری](https://azure.github.io/awesome-azd/).
یہ فرض نہ کریں کہ کوئی بیرونی پروجیکٹ `azd` کو سپورٹ کرتا ہے؛ پہلے اس کا موجودہ README دیکھ لیں۔

## ریپوزٹری کا ڈھانچہ

```text
examples/
├── azure-openai-chat/               # Local CLI + model infrastructure
├── container-app/
│   ├── simple-flask-api/            # Single Flask API
│   └── microservices/               # Gateway + read-only product service
├── database-app/                    # Flask + Azure SQL on App Service
├── microservices/README.md          # Navigation to the canonical example
├── retail-multiagent-arm-template/  # Infrastructure scaffold only
└── retail-scenario.md               # Architecture blueprint
```

اس انڈیکس میں کسی مشترکہ `configurations/`, `scripts/`، یا ٹیسٹ ڈائریکٹری کا وعدہ نہیں کیا گیا۔
حقیقی فائلوں اور اختیاری توسیعی تجاویز کی نشاندہی ہر گائیڈ میں کی گئی ہے۔

## صفائی

چار AZD نمونوں کے لیے، یہ کمانڈ **منتخب نمونے کی ڈائریکٹری سے**:

```bash
azd down
```

چلائیں۔ حذف کرنے کے پیغام کا جائزہ لیں۔ ریٹیل کے لیے صرف وہ مخصوص ریسورس گروپ حذف کریں
جو آپ نے بنایا تھا، اس کی ARM گائیڈ میں دی گئی ہدایات استعمال کرتے ہوئے۔ صفائی کے بعد Azure Cost Management
دیکھیں؛ بلنگ کا ڈیٹا بعد میں موصول ہو سکتا ہے۔

## تعاون

ہر ایپلیکیشن نمونے کے ساتھ سورس، انفراسٹرکچر، تعیناتی کی ترتیب، قابلِ عمل سیٹ اپ اور
تصدیق کے مراحل، حدود اور صفائی کی ہدایات شامل کریں۔
صرف آرکیٹیکچر پر مبنی مواد اور نامکمل کوڈ کے ٹکڑوں کو واضح طور پر نشان زد کریں۔
تعیناتی، فعلی اور آپریشنل ٹیسٹس کے بغیر پروڈکشن کے لیے موزوں ہونے کا دعویٰ نہ کریں۔

[عمومی سوالات](../resources/faq.md) · [مطالعے کی گائیڈ](../resources/study-guide.md) ·
[مسئلے کی اطلاع دیں](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->