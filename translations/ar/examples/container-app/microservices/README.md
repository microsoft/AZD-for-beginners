# خدمات مصغّرة بخدمتين — Azure Container Apps

**المستوى:** متوسط · **المدة:** 45–60 دقيقة، بما في ذلك الإعداد

ينفّذ هذا المثال التعليمي **بوابة API باستخدام Node.js** و **خدمة منتجات للقراءة فقط باستخدام Python
خدمة المنتجات**. يتضمن المصدر وملفات Dockerfiles وBicep وإعدادات azd.
هذا النظام غير محصّن للاستخدام في الإنتاج.

## ما ستتعلّمه

- نشر خدمتين بشكل مستقل.
- استخدام اسم FQDN داخلي للخدمة الخلفية عبر HTTPS.
- التحقق من استجابات النجاح وعدم العثور على المورد وعدم توفّر الخدمة.
- فهم بيانات القياس عن بُعد وحدود التوسّع المستقل.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

يحتوي كتالوج المنتجات على خمسة منتجات ثابتة في الذاكرة. ولا توجد فيه **معالجات POST أو
PUT أو DELETE**, قاعدة بيانات أو Service Bus أو خدمة طلبات/أو مستخدمين/أو إشعارات،
أو شيفرة بلغة C#أو Go. هذه أفكار تطوير مستقبلية وليست ميزات مضمنة.
لا تصادق البوابة على المستخدمين؛ ولا يُعد الدخول الداخلي بديلاً
عن تفويض التطبيق.

## المتطلبات الأساسية

أكمل أولاً [واجهة Flask API أحادية الخدمة](../../../../../examples/container-app/simple-flask-api) .
ثبّت إصدار azd مستقر وحديث ((الإصدار الذي تم التحقق منه في 2026-12-10: 1.40.1))وAzure CLI،
وDocker مع تشغيل البرنامج الخفي. ستحتاج إلى اشتراك Azure وأذونات إنشاء
الموارد وتعيين الأدوار، وحصة إقليمية لـ Container Apps.

```bash
azd version
az version
docker info
azd auth login
az login
```

استخدم الاشتراك نفسه في أداتي CLI. تستخدم الأوامر أدناه Bash.

## النشر والتحقق

من جذر المستودع:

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

**النجاح:** فحص الصحة 200؛ والقائمة 200 مع **خمسة** منتجات؛ والمنتج 1 هو حاسوب محمول
بسعر 999.99 ومخزون 50؛ والمنتج غير المعروف يعيد 404.
تتضمن الاستجابات الأوصاف؛ وتختلف الطوابع الزمنية.

يستخدم التوفير الأولي صور hello-world عامة على المنفذ 80، كيلا يحاول
سحب صور غير موجودة من سجل فارغ. وتستبدل وحدات Bicep الخاصة بالخدمات
وملفات المعلمات هذه الصور بصور مبنية ومنافذ التطبيقات/وفحوصات الجاهزية أثناء
`azd deploy`. وتحافظ المعلمات الرئيسية على أسماء الصور المنشورة لعمليات التوفير اللاحقة.

للتكامل، تظل المدخلات الرئيسية `environmentName`, `location`,
`apiGatewayImage`و `productServiceImage`. وترتبط قيم الصور بـ
`SERVICE_API_GATEWAY_IMAGE_NAME` و `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
وتستهلك معلمات الخدمة `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`و `PRODUCT_SERVICE_HOST` مخرجات نقطة نهاية السجل.
هي `AZURE_CONTAINER_REGISTRY_ENDPOINT`؛ أما نقطة نهاية التحقق العامة فهي
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` عنوان URL داخلي عبر HTTPS.
لا توجد بيانات اعتماد جديدة يقدّمها المستخدم ولا معلمات توفير جديدة.

## الخدمات والشبكات

| الخدمة | نقاط النهاية المعروضة | الموارد الافتراضية |
|---|---|---|
| البوابة | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 وحدة CPU افتراضية و2 GiB، من 2 إلى 20 نسخة متماثلة |
| المنتج | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 وحدة CPU افتراضية و1 GiB، من 1 إلى 10 نسخ متماثلة |

يستخدم الدخول إلى خدمة المنتجات `external: false` و `allowInsecure: false`. وتحقن Bicep
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` في البوابة. سيؤدي HTTP إلى
إعادة التوجيه؛ ويتوافق HTTPS مع إعدادات الدخول. يجب أن يطابق اسم DNS القصير
**اسم تطبيق Container الفعلي**, لا مفتاح الخدمة المنطقي `product-service`.
لا تحاول الاتصال بعنوان URL الداخلي مباشرةً من حاسوبك المحمول.

تستخدم البوابة مهلة قدرها خمس ثوانٍ لطلبات المنتجات. تنتقل معرّفات المنتجات غير الموجودة
كاستجابات 404؛ أما حالات فشل النقل/وأعطال الخدمة الخلفية الأخرى فتعيد 503. ولا
`/health` يتحقق إلا من البوابة، لا من توفّر الخدمة الخلفية.
لا تكشف الاستجابات عناوين الخدمة الخلفية أو تفاصيل الاستثناءات. وتعيد JSON غير الصالحة
400، ويعيد جسم JSON كبير الحجم 413، كما تعيد المسارات غير المعروفة JSON بحالة 404.

## الملفات والإعدادات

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

تُضبط إعدادات التوسّع وCPU/والذاكرة والمنافذ وفحوصات الجاهزية في `infra/app/*.bicep`. غيّر هذه
الملفات وشغّل `azd up` لتطبيق البنية الأساسية وإعادة النشر. لا توجد
`GATEWAY_MAX_REPLICAS` معلمة لمتغيرات البيئة في هذا المثال.

للتغييرات البرمجية فقط:

```bash
azd deploy product-service
azd deploy api-gateway
```

تستخدم صورة Node إصدار Node 26 LTS؛ وتستخدم صورة Python إصدار Python 3.15، الذي يستوفي
متطلبات Microsoft OpenTelemetry 1.6.0. `Python >=3.10` وتعمل الصورتان بمستخدمين غير الجذر وتستمعان على
`0.0.0.0`. تستخدم فحوصات/الدخول المنفذ 8080 (للبوابة) و8000 (للمنتج)على التوالي.
تستخدم عمليات سحب الصور الخاصة هويات مُدارة منفصلة ذات نطاق يقتصر على السجل، `AcrPull`,
لا كلمات مرور مسؤول السجل. حساب مسؤول السجل معطّل.

لاختبارات تراجع المصدر، استخدم Python 3.15 وNode.js 26.12.1 أو إصداراً أحدث من سلسلة 26 محلياً:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

النتيجة المتوقعة: نجاح اختبارات المنتجات الستة ونتائج اختبارات Node الثمانية. تختبر
اختبارات البوابة خدمة خلفية محلية للاختبار، بما في ذلك المهلة وانقطاع الاتصال وخطأ 500 للخدمة الخلفية،
و404 ومعرّفات غير صالحة وJSON غير صالحة ومدخلات كبيرة الحجم. ولا تحتاج إلى بيانات اعتماد Azure.
كما تختبر حالات تراجع القياس عن بُعد المفعّل حزم SDK الحقيقية في عمليات جديدة،
مع التقاط الامتدادات محلياً بدلاً من إرسالها إلى Azure.
راجع [دليل الإصدارات واختبارات HTTP](../README.md#versions-and-local-regression-checks)
للاطلاع على الإصدارات المستقرة الدقيقة والمصادر الرسمية ووسيطات بناء حزم المرآة الاختيارية.

## التطوير المحلي باستخدام Docker

شغّل من مجلد هذا المثال. استخدم شبكة معرّفة من المستخدم، **لا `localhost`
للوصول من حاوية إلى الأخرى**:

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

النتيجة المتوقعة: خمسة منتجات. يُستخدم HTTP حصراً لهذه الشبكة المحلية في Docker.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## المراقبة

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` يفتح عرضاً في المدخل؛ ولا يعرض سجلات الطرفية مباشرةً.
يجب أن تبدأ Node SDK **قبل تحميل Express وAxios**. يدعم Application
Insights 3.17.1 بيئة تشغيل Node.js 26.15.0 التي تم اختبارها (ونطاق محرك Node 26 الخاص بها
هو `^26.12.1`). وتُبقي تجاوزات npm المُصدِّر عند الإصدار
`1.0.0-beta.47`، بما يتوافق مع تبعية Azure Monitor 1.21.0، وواجهة OpenTelemetry API
عند الإصدار `1.9.1`، ضمن نطاق التوافق مع SDK 2.x. أما المُصدِّر `beta.48` فيُدخل تبعيات SDK 3.x
وقد تسبب السماح بجِيلي API معاً في هذا الرسم البياني بتعذّر التسجيل
واستخدام موفّر تتبّع لا ينفّذ أي عمليات. أبقِ قيود التوافق هذه إلى أن
يجتاز تحديث SDK اختبار تراجع القياس عن بُعد المفعّل.
يثبّت تجاوز أدوات HTTP إصدار `@opentelemetry/instrumentation-http` على
`0.222.0` لإصلاح [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
يحجب هذا الإصدار معلمات الاستعلام الحساسة المعروفة، مثل بيانات اعتماد عناوين URL الموقّعة،
من امتدادات الطلبات الواردة. ويتحقق اختبار تراجع القياس عن بُعد من هذا
الحجب مع الإبقاء على معلمات الاستعلام غير الحساسة.

تجمع Node SDK طلبات البوابة/وتبعياتها. تستخدم Python توزيعة
`microsoft-opentelemetry` مدعومة، لا OpenCensus المتوقفة. وقبل إنشاء Flask،
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
تُعدّ التهيئة التلقائية لتسجيل طلبات Flask، وتسجيل التبعيات المدعومة،
وسجلات التطبيق. استورد `Flask` **بعد** هذا الاستدعاء: إذ يستبدل المُسجِّل
أداة التسجيل `flask.Flask`، لذا فإن استيراداً سابقاً `from flask import Flask`
يُبقي على صنف غير مهيأ للتسجيل حتى لو عملت تبعيات السجلات وHTTP.
تقرأ التوزيعة
`APPLICATIONINSIGHTS_CONNECTION_STRING` من البيئة، حيث تحقنها Bicep بوصفها
سراً في Container Apps. لا يبدأ أي مُصدِّر للقياس عن بُعد عند غياب هذه القيمة،
لذلك تعمل الاختبارات المحلية دون اتصال. ينبغي لأداتي القياس Node وPython
تمرير سياق التتبّع القياسي؛ لكن التحقق من الإدخال إلى Azure والارتباط بين الخدمات
ما زال يتطلب النشر.

ينبغي أن تملأ امتدادات HTTP SERVER الواردة الحقل `requests`؛ وأن تملأ امتدادات HTTP CLIENT الصادرة الحقل
. وتملأ رسائل Python `dependencies`الحقل `logger.info` لا `traces`,
، حتى إن كان نصها يقول «Request». أما رسائل البوابة `requests`فتظل سجلات stdout؛ ولا يُفعّل القياس عن بُعد لوحدة التحكم. وقد تعني آلية أخذ العينات `console.log`
وتأخر الإدخال أن أعداد الصفوف في هذه الجداول ليست متساوية بالضرورة.
ينتج عن عدم ضبط
وقت التشغيل `OTEL_SERVICE_NAME` دور احتياطي مثل
`unknown_service:python3.15`؛ وهذا وحده لا يعني تعطل تتبّع الطلبات.
لا يُحقن متغير وقت التشغيل هذا حالياً بواسطة Bicep ولا يُربط من بيئة azd.

في سجلات Application Insights، أنشئ طلبات وافحص:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

لرسائل تطبيق Python:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

اسمح بوقت لتأخر الإدخال وأخذ العينات؛ ولا تتوقع عدداً دقيقاً للطلبات أو
زمن استجابة مضموناً. لم تُعدّ أي تنبيهات مخصصة أو لوحات معلومات.

## تمارين عملية

### التمرين 1: تعديل الكتالوج

**نقطة البداية:** `src/product-service/main.py`.
**الهدف:** التحقق من نشر الخدمة بشكل مستقل.
غيّر مخزون Laptop من 50 إلى 49 في القائمة `products` الثابتة، ثم شغّل
`azd deploy product-service`، وبعدها اطلب `${GATEWAY_URL}/api/products/1`.

**معايير النجاح / الحل:** استجابة HTTP 200 مع `"stock":49`. أعد القيمة إلى 50 وأعِد النشر.
**مشكلة شائعة:** تعديل البوابة بدلاً من الخدمة المالكة للكتالوج.
يغيّر هذا بيانات المصدر، لا قاعدة بيانات مخزون دائمة.

### التمرين 2: التحقق من إعداد النسخ المتماثلة

**نقطة البداية:** `infra/app/product-service.bicep`.
**الهدف:** ملاحظة تغيير في البنية الأساسية دون تخمين إعدادات التوسّع التلقائي.
غيّر `minReplicas: 1` إلى `minReplicas: 2`وشغّل `azd up`، ثم:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**معايير النجاح:** الحد الأدنى المُعدّ هو 2 والحد الأقصى يظل 10.
أعد الحد الأدنى إلى 1 وشغّل `azd up`.
**مشكلة شائعة:** `azd deploy` لا يطبّق وحده التغييرات على البنية الأساسية المشتركة غير المرتبطة.
لا تضبط `maxReplicas` على صفر لمحاكاة الفشل.
يتحقق هذا من الإعدادات، لا من اختبار حمل أو عدد فوري مضمون للنسخ المتماثلة.

### التمرين 3: اختبار التعامل مع عدم توفّر الخدمة محلياً

**نقطة البداية:** حاويتا Docker المحليتان أعلاه قيد التشغيل.
**الهدف:** التمييز بين تعطل الخدمة الخلفية والمنتج غير الموجود.
أوقف حاوية المنتج فقط:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**معايير النجاح:** أثناء توقفها، تعيد البوابة 503 مع
`"error":"Product service unavailable"`؛ وبعد إعادة التشغيل، تعيد القائمة 200.
أعِد المحاولة بعد مهلة قصيرة لبدء التشغيل عند الحاجة.
**مشكلة شائعة:** إيقاف البوابة يختبر نوعاً آخر من الأعطال (ولا ينتج عنه استجابة HTTP).

## التكاليف والفجوات الإنتاجية

تُبقي النسخ المتماثلة الدنيا الافتراضية الحوسبة قيد التشغيل. كما تترتب تكاليف على السجل والمراقبة.
لا يوجد إجمالي شهري ثابت تم التحقق منه $50/؛ قدّر تكلفة CPU الإقليمية/والذاكرة،
وساعات تشغيل النسخ المتماثلة والطلبات والسجل والاحتفاظ بالسجلات في
[حاسبة أسعار Azure](https://azure.microsoft.com/pricing/calculator/).
. احذف موارد التعلّم سريعاً.

تشمل أعمال الإنتاج المصادقة/والتفويض والهويات المُدارة محدودة النطاق،
والبيانات الدائمة والتحقق من المدخلات/والاستجابات والتحقق من إمكانية الرصد،
واختبار/الحمل والأعطال والتكامل المستمر/والتسليم المستمر والتنبيهات وإجراءات الاستعادة. وتُعد إضافة خدمة طلبات
أو قائمة انتظار أو قاعدة بيانات مهمة تنفيذ منفصلة، وليست تمريناً مكتملاً
ولا ميزة متاحة بالفعل هنا.

## استكشاف الأخطاء وإصلاحها والتنظيف

- **لم يتم العثور على الصورة أثناء التوفير الأولي:** ينبغي أن يستخدم التمهيد الصورة العامة؛
  تحقق من القيم الافتراضية لمعلمات الصور الرئيسية وعمليات الربط بوحدات النشر.
- **استجابة 503 من المنتجات:** افحص سجلات المنتج ومراجعة الصورة وعنوان URL الداخلي عبر HTTPS الذي تم حقنه.
- **استجابة 404 لمسار غير متوقع:** واجهة المنتجات للقراءة فقط؛ تحقق من المسار، لا من معالج CRUD غير الموجود.
- **لا توجد بيانات قياس عن بُعد:** افحص سلاسل اتصال وقت التشغيل دون كشفها، و
  اسمح بوقت لتأخر الإدخال. تأكد من وجود متغير البيئة لسلسلة الاتصال
  قبل بدء التشغيل؛ فالتشغيل المحلي يعطّل القياس عن بُعد عمداً.
  أبقِ بدء تشغيل SDK قبل استيراد إطار العمل وثبّت ملف القفل
  باستخدام `npm ci`؛ فقد تؤدي أجيال OpenTelemetry API المختلطة إلى تعطيل موفّر
  Node بصمت. ولا تثبت سجلات التتبّع وحدها عمل تسجيل طلبات Flask.

من مجلد هذا المثال:

```bash
azd down
```

راجع مطالبات الحذف وتحقق من إزالة مجموعة الموارد المخصصة.

[السابق: Flask API](../../../../../examples/container-app/simple-flask-api) · [التالي: تطبيق قاعدة بيانات](../../../../../examples/database-app) ·
[تطوير الذكاء الاصطناعي](../../../docs/chapter-02-ai-development/README.md) ·
[الصفحة الرئيسية للدورة](../../../README.md) · [الإبلاغ عن مشكلة](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->