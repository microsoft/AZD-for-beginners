# فلاسک و Azure SQL على خدمة التطبيقات

**المستوى:** متوسط · **الوقت:** 30–60 دقيقة بعد استيفاء المتطلبات الأساسية

انشر واجهة Flask API للقراءة فقط باستخدام Azure Developer CLI (`azd`). يستخدم هذا المثال
رموز Microsoft Entra بدلاً من كلمات مرور SQL. الهوية المُدارة هي هوية Azure
مُعيَّنة لتطبيقك؛ وتوفّر Azure بيانات اعتمادها.

إنّ **ملف Dockerfile نفسه يعمل محليًا وفي Linux App Service**. على عكس مصدر/ZIP
للنشر، يثبّت هذا أيضًا برنامج تشغيل النظام الفعلي Microsoft SQL ODBC، بالإضافة إلى
حزم Python. لا يلزم توفير كلمات مرور أو مفاتيح API أو بيانات اعتماد مسؤول السجل
للتشغيل.

## ما ستتعلمه

ستوفّر البنية التحتية، وتهيّئ قاعدة البيانات بصفتك مسؤولَ النشر
، ثم تشغّل واجهة API بهوية منفصلة للقراءة فقط.

ستميّز أيضًا بين منتج غير موجود (404) وانقطاع قاعدة البيانات (503 على
نقطة نهاية الجاهزية)، وتشغّل الاختبارات المحلية دون اشتراك Azure.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

الموارد: مجموعة موارد مخصصة، وخطة App Service لنظام Linux من الفئة B1، وتطبيق ويب للحاويات،
وسجل Azure Container Registry من المستوى الأساسي، وهوية مُدارة معيّنة من المستخدم، وخادم Entra-only SQL
server، وقاعدة بيانات SQL أساسية بسعة 2 غيغابايت، وApplication Insights، وLog Analytics.

## المتطلبات الأساسية

للنشر، ثبّت الأدوات أدناه. يجب أن يعمل Docker باستخدام حاويات Linux.
لا يُشغّل Python المضيف سوى خطافات النشر المعتمدة على المكتبة القياسية؛ ولا يحتاج إلى
Flask أو pyodbc أو برنامج تشغيل ODBC مثبت محليًا.

استخدم **نفس حساب Azure والمستأجر والاشتراك** لـ `az` و `azd`.
يتوقع القالب الافتراضي مستخدمًا بشريًا للنشر، وليس كيان خدمة رئيسيًا لـ CI.

• **Azure Developer CLI:** مستقر `azd` **1.40.1 أو أحدث**, مع دعم نشر الحاويات إلى App Service.
• **Azure CLI:** سجّل الدخول باستخدام هوية يمكنها أن تصبح مسؤول Entra لـ SQL.
• **Docker:** أنشئ وشغّل حاويات Linux `amd64` بما في ذلك على أجهزة التطوير ARM.
• **Python:** Python 3.10+ على المضيف للخطافات؛ وتستخدم صورة التطبيق **3.15.3**, أحدث إصدار مستقر تم التحقق منه في 2026-12-10.
• **PowerShell 7:** مطلوب لخطافات azd على Windows. تستخدم خطافات POSIX `sh` و `python3`.
• **أذونات Azure:** إنشاء الموارد بالإضافة إلى `Microsoft.Authorization/roleAssignments/write`، مثل Contributor وRole Based Access Control Administrator ضمن نطاق النشر. يعيّن التزويد دور AcrPull المحدد بنطاق ACR للتطبيق وAcrPush للجهة التي تنشره.
• **الشبكات:** اعرف عنوان IPv4 العام الصادر من جهازك. قد تغيّر شبكة VPN أو الوكيل المؤسسي العنوان الذي يراه SQL.

```powershell
azd version
az version
docker version
azd auth login
az login
```

تُثبَّت تبعيات Python على إصدارات مستقرة جرى التحقق منها بتاريخ 2026-12-10:
Flask 3.1.3 وpyodbc 5.5.0 وGunicorn 27.0.1 وazure-identity 1.27.1 و
microsoft-opentelemetry 1.6.0. تستخدم الصورة Debian 13 (Trixie)، المدعوم من
Microsoft ODBC Driver 18، ويثبّت الحزمة الحالية `msodbcsql18` من
مستودع Microsoft لنظام Debian 13. يقبل البناء اتفاقية EULA الخاصة ببرنامج التشغيل هذا.
يستخدم بناء Docker فهرس PyPI العام افتراضيًا؛ `PYTHON_PACKAGE_INDEX` وهو وسيط
بناء اختياري لمرآة HTTPS موثوقة تابعة لمؤسسة.
لا تضع مطلقًا بيانات اعتماد المرآة في وسيطات البناء.

## النشر والتهيئة

تستخدم الأوامر التالية PowerShell من جذر المستودع. أدخل
عنوان IPv4 العام الخاص بك بسرية؛ لا تلصق معلومات الحساب أو الرموز المميزة في
Git أو المشكلات أو السجلات. `azd` يخزّن قيم البيئة ضمن المسار المستبعَد `.azure`
للدليل.

يغيّر التزويد موارد Azure وينشئ تعيينات الأدوار الموثّقة.
راجع القالب وتداعيات التكلفة قبل تشغيله.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

اختر منطقة مدعومة عندما يُطلب منك ذلك. `AZURE_PRINCIPAL_ID`، المقدَّم من azd،
يصبح مسؤول SQL في Entra. وتُعطَّل المصادقة بكلمة مرور SQL.
يترك التوفير مرجعًا لصورة حاوية معلّقًا؛ ولا يبدأ الموقع في تقديم
التطبيق إلا بعد أن `azd deploy` يبني صورته ويدفعها ويختارها.

الـ `postprovision` خطاف:

1. ينشئ نسخة محلية من صورة التطبيق ذات علامة فريدة.
2. يحصل على رمز وصول محدود النطاق لـ SQL من جلسة Azure CLI، باستخدام
   الاشتراك الذي تم توفيره.
3. يمرر هذا الرمز إلى حاوية قصيرة الأجل عبر **الإدخال القياسي (stdin)**, وليس ضمن وسيطات الأوامر،
   أو ملف بيئة أو طبقة صورة أو مخرجات النشر.
4. ينشئ `dbo.products` ويُهيّئ خمسة صفوف، ولكن فقط عندما يكون الجدول فارغًا.
5. ينشئ مستخدم قاعدة بيانات محصورًا للهوية المُدارة للتطبيق ويمنح
   **SELECT على `dbo.products` فقط**. يتجنب الإنشاء الصريح القائم على SID الحاجة إلى
   أذونات قراءة الدليل لهوية خادم SQL. وبالنسبة إلى `TYPE = E`
   الهويات المُدارة، يشفّر SID هذا **معرّف العميل**, وليس
   معرّف الكائن/الكيان الأساسي. يقرأ الخطاف `WEB_IDENTITY_CLIENT_ID`؛ ويختار التطبيق
   الهوية نفسها من خلال `AZURE_CLIENT_ID`. تظل معرّفات الكيانات الأساسية صحيحة لتعيينات أدوار Azure، لكن يجب عدم استخدامها لـ SID SQL هذا.
   تظل معرّفات الكيانات الأساسية صحيحة لتعيينات أدوار Azure، لكن يجب عدم استخدامها لـ SID SQL هذا.
6. يعتمد المعاملة ذريًا، أو يتراجع عند الفشل، ثم يزيل الحاوية و
   الصورة ذات العلامة الفريدة. ويُسلسِل قفل تطبيق معاملاتي عمليات التمهيد.
   تظل ملكية المعاملة لدى ODBC (`autocommit=False` و
   `commit()`/`rollback()`)؛ ولا يُضاف أي SQL صريح `BEGIN TRANSACTION` فوق ذلك.
   لا يُسجَّل النجاح إلا بعد اكتمال الالتزام وإغلاق الاتصال.

لا يهيّئ التطبيق المخطط مطلقًا ولا يزرع البيانات عند بدء التشغيل، ولا يملك أي أذونات DDL/للكتابة
الصلاحيات. يكتفي Gunicorn بخدمة الطلبات. تعيد عملية التمهيد المحاولة لفترة وجيزة للتحقق من جاهزية SQL
الجاهزية. إذا فشل ذلك، فتحقق من هوية CLI الخاصة بك، ومسؤول SQL Entra، و
عنوان جدار الحماية، ثم أعد المحاولة:

```powershell
azd hooks run postprovision
azd deploy
```

حذف/استبدال هوية التطبيق لا يؤدي بصمت إلى إعادة تعيين مستخدم
SQL موجود: يفشل التمهيد كي يتمكن المسؤول من مراجعة ذلك المستخدم أولًا.
ينبغي أن تستخدم عملية الترحيل من إصدار أقدم قائم على كلمة مرور من هذا النموذج
**بيئة azd جديدة**; تحويل مصادقة خادم موجود ومستخدميه
هو عملية ترحيل إدارية منفصلة.

## تحقّق من واجهة API المنشورة

بعد النشر، استدعِ نقاط النهاية أدناه. لا تحتوي واجهة API على واجهة مستخدم للمتصفح أو إمكانية الكتابة عبر
المسارات. يُعد الجدول الفارغ صالحًا؛ وفي قاعدة بيانات لم تُمسّ، ينبغي أن ترى خمسة
منتجات.

`/health` يتحقق من أن التطبيق يستطيع الاستعلام عن **جدول المنتجات الفعلي**, وليس مجرد
فتح اتصال. ولذلك يكشف عن غياب المخطط وغياب إذن SELECT
بالإضافة إلى إخفاقات الاتصال.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

المتوقع: الصفحة الرئيسية 200؛ فحص الصحة 200 مع `status: healthy`؛ خمسة منتجات؛ سعر الكمبيوتر المحمول
1299.99؛ معرّف غير موجود 404. يُرجع تعطل قاعدة البيانات حالة الصحة 503 والاستعلام 500،
مع رسائل خطأ عامة لا تكشف تفاصيل حساب/الاتصال.

## التحقق المحلي دون Azure

تُنشئ هذه الأوامر بيئة التشغيل الفعلية وتشغّل اختبارات وحدات المكتبة القياسية.
تحاكي هذه الاختبارات اتصالات SQL وبيانات الاعتماد، **لا** توجيه Flask أو تسلسل الاستجابة
ولا يلزم تسجيل الدخول إلى Azure، أو خدمة SQL، أو سر، أو وجهة للقياس عن بُعد؛ فهذا ليس
مطلوبًا.

إنّ عنصر الاختبار الخاص بـHTTP أدناه يستخدم صراحةً **SQL وهميًا**: وهو يتحقق من Gunicorn ومن
عقد HTTP، وليس من مصادقة Azure SQL أو صياغة SQL. تُستبعد ملفات الاختبار
من صورة التطبيق.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

لإجراء اختبار دخان مباشر لـ HTTP محليًا، اختر اسم حاوية فريدًا ومنفذًا غير مستخدم:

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

انتظر لحظة حتى يبدأ Gunicorn قبل إرسال الطلبات. للتحقق من حالات الفشل،
شغّل الصورة بشكل طبيعي **من دون إعدادات SQL**: `/` يبقى 200 و `/health`
يُرجع 503. لا يوجد عمدًا أي مفتاح تبديل أثناء التشغيل يفعّل قاعدة بيانات وهمية.

ترجمة البنية التحتية دون توفيرها:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## التطوير المحلي باستخدام SQL حقيقي

استخدم Python 3.15 مثبّتًا وMicrosoft ODBC Driver 18 للتطوير الأصلي.
يستخدم التطبيق هويتك في Azure CLI عندما `AZURE_CLIENT_ID` يكون غير معيّن. يضبط Azure
ذلك المتغير على الهوية المُدارة المعيّنة في الحاوية المنشورة.

سجّل الدخول بصفتك مسؤول SQL Entra الذي تم توفيره، أو اطلب من مسؤول أن
ينشئ مستخدمًا منفصلًا للمطوّر مع أذونات قاعدة البيانات المناسبة. تأكد من أن
قاعدة جدار الحماية الخاصة بالمطوّر تطابق عنوانك الصادر الحالي.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` هو مرجع، **ولا يُحمَّل تلقائيًا**. ينشئ التطبيق سلسلة اتصال
مشفّرة من إعدادات منفصلة لاسم المضيف/وقاعدة البيانات، ويوفّر
رمز وصول جديدًا من Entra لكل اتصال. ويُعطَّل تجميع اتصالات ODBC، لذا
لا يُعاد استخدام الاتصالات المغلقة والمصادَق عليها بالرمز على نحو غير متوقع.

## المراقبة واستكشاف الأخطاء وإصلاحها

يستخدم التطبيق **توزيعة Microsoft OpenTelemetry**, الموصى بها الآن من قِبل
Microsoft Learn لإعداد القياس عن بُعد في Python للمشاريع الجديدة ولعمليات الترحيل من OpenCensus.
ويُهيّئ التطبيق قبل Flask ولا يختار إلا المُسمّى `database_app` logger.
تُوفَّر إعدادات Application Insights عبر البنية التحتية، ولا تُضمَّن
سلاسل الاتصال ولا تُطبع ضمن مخرجات النشر.

يتم تمكين القياس عن بُعد لطلبات Flask وسجلات التطبيق المُسمّاة عند
`APPLICATIONINSIGHTS_CONNECTION_STRING` وجوده. وهذا **لا** يُهيّئ
تدقيق SQL، وامتدادات تبعيات SQL، والتنبيهات، أو الشبكات الخاصة. الاختبارات المحلية
تُبقي القياس عن بُعد معطّلًا. لا تهيّئ توزيعات Microsoft وAzure Monitor
معًا في العملية نفسها، ولا تفعّل أدوات القياس التلقائي المكررة لـ App Service.

بعد إرسال الطلبات، افحص سجلات Application Insights، مع مراعاة تأخر استيعاب البيانات:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **يفشل نشر الصورة:** تحقق من إصدار azd وDocker ومخرجات نقطة نهاية ACR وانتشار تعيين دور السجل. أعد المحاولة `azd deploy` بعد الانتشار؛ لا تفعّل كلمات مرور مسؤول السجل.
• **أخطاء ODBC:** تثبّت الصورة Driver 18 و `libgssapi-krb5-2`. تتطلب بيئة التطوير الأصلية برنامج التشغيل المدعوم نفسه؛ فتثبيت pyodbc وحده غير كافٍ.
• **يفشل التمهيد:** تأكد من تطابق هوية CLI والاشتراك مع azd، وتحقق من `SQL_CLIENT_IP`، ثم أعد تشغيل الخطاف. يتعمد الخطاف حجب بيانات الاعتماد الخام/واستثناءات برنامج التشغيل.
  لا تعرض حالات الفشل سوى SQLSTATE ورموز أخطاء SQL الرقمية، ولا تعرض رسالة برنامج التشغيل.
  تشير SQLSTATE `42000` مع رمز SQL `40615` إلى رفض بواسطة جدار حماية SQL.
  قد تُظهر خدمة HTTPS لصدى عنوان IP، يُوصَل إليها عبر وكيل، عنوان IP عامًا مختلفًا عن عنوان
  IP الصادر المستخدم لاتصال SQL/TDS. تحقّق من عنوان
  خروج عميل SQL الفعلي إلى الإنترنت بشكل خاص، واسمح بعنوان IPv4 المحدد هذا فقط؛
  ولا توسّع جدار الحماية مطلقًا ليشمل جميع عناوين العملاء بغرض استكشاف الأخطاء وإصلاحها.
• **حالة الصحة 503:** تحقق من المخطط ومعرّف SID للمستخدم المحتوى ومنحة SELECT وجدار حماية SQL. لا تعطّل مطلقًا التحقق من TLS لتجاوز خطأ اتصال.
  لا تحتوي سجلات وقت التشغيل إلا على حالات SQLSTATE ورموز SQL الرقمية. عند فشل تسجيل الدخول،
  تحقّق من أن SQL SID يشفّر **معرّف العميل**.
  يرفض التمهيد عمدًا وجود مستخدم حالي ذي SID مختلف؛ وعلى
  المسؤول مراجعة مستخدم العينة هذا وإعادة إنشائه بدلًا من
  إعادة ربطه بصمت.
• **تغييرات المخطط:** حدّث عمليات ترحيل التمهيد الإداري/وأعد تشغيل الخطاف. `azd deploy` وحده لا يمكنه تغيير المخطط عمدًا.

## التمارين والتكاليف والتنظيف

جرّب معرّف منتج غير موجود، ثم اضبط سعر أحد المنتجات على صفر عبر استعلام SQL
محرّرًا بصفتك مسؤولًا. `/products/1` ينبغي أن يُرجع `0.0`، لا `null`.
أعِد السعر الأصلي بعد ذلك. لا تُجرِ التجربة على بيانات الإنتاج.

تترتب رسوم مستمرة على B1 App Service وBasic SQL وBasic ACR؛ وقد تترتب على Log Analytics
تكاليف إضافية مقابل استيعاب البيانات وتخزينها. لا يؤدي إيقاف تطبيق الويب إلى إيقاف رسوم App Service
للخطة. راجع [حاسبة الأسعار](https://azure.microsoft.com/pricing/calculator/).

**اختصارات تعليمية:** تم تمكين الشبكات العامة لـ SQL. `AllowAzureServices`
تسمح بحركة المرور الواردة من Azure من اشتراكات عملاء آخرين، بالإضافة إلى
هذا التطبيق، مع استمرار خضوعه لتفويض Entra. `DeveloperBootstrap` تتيح لك
عنوان IP واحد تم توفيره، وتظل القاعدة قائمة بحيث تؤدي إعادة تشغيل التهيئة/إلى عمل التطوير المحلي.
أزل هذه القاعدة عند عدم الحاجة إليها، أو أزل العينة بأكملها باستخدام azd.
يتطلب الإنتاج أيضًا مصادقة واجهة API، وشبكات خاصة/محددة النطاق، وعمليات ترحيل رسمية
ومراجعة لقابلية الرصد، والنسخ الاحتياطي/واختبار الاستعادة، وتحديثات التبعيات.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

راجع مطالبة الحذف واحذف الموارد المخصصة للعينة فقط.
احذف صورة الاختبار المحلية الخاصة بك باستخدام `docker image rm database-app:local`.

## المراجع الرسمية

تمت مراجعة التنفيذ بالاستناد إلى هذه المصادر بتاريخ **2026-12-10**.
النشر السحابي، ومصادقة Entra/الأذونات، واستيعاب بيانات القياس عن بُعد لا تزال تتطلب
اشتراكًا فعليًا للتحقق؛ فالمحاكاة المحلية لا تثبت ذلك.

• [إصدارات Python المستقرة](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: إعداد Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [مصدر توزيع Microsoft OpenTelemetry](https://github.com/microsoft/opentelemetry-distro-python)
• [حاويات App Service باستخدام azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [خطافات azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [ODBC Driver 18 على Linux](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [رموز وصول Entra لـ ODBC](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER باستخدام SID وTYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [تكوين Entra لـ Azure SQL](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[أمثلة الحاويات](../../../../examples/container-app) · [الصفحة الرئيسية للدورة](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->