# دردشة Azure OpenAI بدون كلمة مرور

ينشئ هذا المثال الوسيط **حسابًا ومشروعًا مخصصين في Microsoft Foundry،
ونشرًا مخصصًا للنموذج**, ثم يشغّل واجهة سطر أوامر للدردشة بلغة Python على جهازك. ويستخدم
تسجيل الدخول باستخدام Microsoft Entra وواجهة OpenAI **v1 Responses API**. لا يلزم مفتاح API أو كلمة مرور أو
سرّ في Key Vault أو تطبيق دردشة مستضاف.

الإعداد الافتراضي هو `gpt-6.1-sol`، الإصدار `2026-09-29`, `GlobalStandard`، السعة 10.
أفاد كتالوج نماذج Azure بأن هذا الإصدار هو `GenerallyAvailable` في East US 2
في 10 ديسمبر 2026. يعتمد التوفر والحصص على اشتراكك. راجع
الكتالوج الحالي و [إرشادات دورة حياة النموذج](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
قبل النشر؛ لا تحدد إصدارات مهملة أو متقاعدة.

## ما ستتعلّمه

- أنشئ مشروع Foundry ونموذجًا معزولين باستخدام azd/Bicep.
- امنح الهوية التي سجّلت الدخول بها `Cognitive Services OpenAI User` إمكانية الوصول.
- استخدم التحديث التلقائي للرموز دون حفظ بيانات الاعتماد في التطبيق.
- احتفظ بسجل المحادثة محليًا، وفسّر الاستخدام دون اختلاق تكاليف.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## المتطلبات المسبقة

استخدم أحدث إصدار مستقر من [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
((الإصدار الذي تم التحقق منه: **1.40.2**)، وAzure CLI وPython **3.11+**. يجب أن يُسمح للحساب الذي يجري
النشر بإنشاء موارد Foundry وعمليات نشر النماذج و
تعيينات الأدوار. يستخدم الاستدلال الهوية التي تم تسجيل الدخول بها، وليس أذونات إدارة الموارد
وحدها.

```bash
azd auth login
az login
azd version
az version
```

اختر الاشتراك المقصود لكل أداة. لا تنسخ الرموز المميزة أو بيانات الحساب
في الشيفرة المصدرية أو لقطات الشاشة أو تقارير المشكلات أو أوصاف طلبات السحب.

## توفير وتشغيل

من جذر المستودع، هيّئ بيئة العينة:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

راجع تغييرات الموارد وتعيينات الأدوار قبل القبول. لا توجد
خدمات تطبيقات في `azure.yaml`; `azd provision` ينشئ البنية التحتية.
اسم المشروع هو `chat-learning` ضمن الحساب الذي أُنشئ حديثًا.

**باش:**

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

**PowerShell:**

```powershell
$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT
$env:AZURE_OPENAI_MODEL = azd env get-value AZURE_OPENAI_MODEL
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r src\requirements.txt
python src\chat.py
```

المتوقع: ظهور اسم النموذج والحد الأقصى للرموز، متبوعًا بـ `You:`. اطلب
تحية قصيرة. تتضمن الاستجابة الناجحة نصًا وعددًا غير صفري من الرموز.
يستخدم SDK `DefaultAzureCredential` ويُحدّث الرموز تلقائيًا.
تم تعطيل المصادقة باستخدام المفتاح المحلي على الحساب.

الأوامر: `stats`, `clear`، و `quit`/`exit`. `clear` يزيل سجل المحادثة
لكن مع الاحتفاظ بإجمالي استخدام الجلسة. وتُعيّن الطلبات `store=False`؛ ويحتفظ التطبيق
بسجله في الذاكرة فقط. وهذا لا يضمن انعدام التسجيل أو الاحتفاظ بالبيانات من جانب الخدمة
: راجع سياسات خدمة التعامل مع البيانات.

## الإعدادات والتكاليف

| متغير وقت التشغيل | المعنى |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | نقطة نهاية مورد HTTPS مطلوبة، من دون مسار API |
| `AZURE_OPENAI_MODEL` | اسم النشر؛ الافتراضي `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | ميزانية المخرجات بما يشمل الاستدلال؛ الافتراضي 4096، النطاق 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | معدل اختياري بالدولار الأمريكي لكل 1,000 رمز إدخال |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | معدل اختياري بالدولار الأمريكي لكل 1,000 رمز إخراج |

اضبط **كلتا** السعرين أو لا تضبط أيًّا منهما. بدونهما، تعرض واجهة سطر الأوامر `not configured`,
تقديرًا مضللًا بتكلفة صفرية. ولا تُستنتج الأسعار مطلقًا من عملية نشر
الاسم. ولا تراعي التقديرات المُهيأة خصومات المدخلات المخزنة مؤقتًا، أو SKU/المنطقة
الاختلافات، أو إعادات المحاولة، أو الضرائب؛ تحقّق من [الأسعار الحالية](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

لاختيار نموذج حالي آخر، غيّر `openAIModelName`, `openAIModelVersion`,
و `openAICapacity` في `infra/main.bicep`، تحقّق من دورة حياة الكتالوج/SKU/الحصة، و
أعِد التوفير. لا يختار متغير نموذج وقت التشغيل سوى عملية نشر موجودة.
يتعمّد المثال إغفال درجة الحرارة، التي لا يدعمها كل
نموذج استدلال. ويستخدم `max_output_tokens` بدلاً من القديم `max_tokens`.

## التحقق واستكشاف الأخطاء وإصلاحها

```bash
python -m unittest discover -s tests -p "test_*.py"
```

هذه اختبارات انحدار محاكاة، وليست دليلًا على الاستدلال السحابي. تحقّق من الاستدلال المباشر
بتشغيل CLI بعد الإعداد. اختبر السياق بأن تطلب منه أن يتذكّر
`cedar`، ثم اسأله عن الكلمة التي زوّدته بها. تختلف الصياغة الدقيقة للنموذج.

- **403:** تحقّق من المستأجر الذي سجّلت الدخول إليه و `Cognitive Services OpenAI User` الدور؛
  قد يستغرق انتشار تعيينات الأدوار الجديدة عدة دقائق.
- **404:** تحقّق من نقطة النهاية واسم النشر وحالة النموذج والبيئة المحددة.
- **429:** انتظر وتحقّق من الحصة الإقليمية. لا تُضاف المحاولات الفاشلة إلى السجل المحلي.
- **استجابة غير مكتملة:** زِد الحد المخصّص لرموز الإخراج أو افحص عوامل تصفية المحتوى.
- **محادثة طويلة:** استخدم `clear`؛ لا يقتطع المثال السياق.

نقاط النهاية العامة مفعّلة لأغراض التعلّم. أضف مصادقة التطبيق والشبكة
والضوابط والتقييم والمراقبة والتخزين الدائم قبل إنشاء خدمة مستضافة.
هذا المشروع لا ينشر وكلاءً، ولا يوفّر تجاوزًا تلقائيًا للأعطال أو تحصينًا للبيئة الإنتاجية.

## التنظيف

من هذا المجلد النموذجي، راجع الموارد المحددة بدقة قبل التأكيد:

```bash
azd down
```

**الترحيل:** أنشأت المراجعات الأقدم حساب OpenAI قائمًا على مفتاح API وKey
Vault. ينشئ هذا الإصدار حسابًا مختلفًا بلا كلمة مرور/بنية المشروع.
استخدم **بيئة جديدة**, ثم راجع بشكل منفصل أي بيئة قديمة وأزلها؛
لا يؤدي النشر المتزايد مجددًا إلى حذف الخزنة القديمة تلقائيًا/الأسرار.

[واجهة API الإصدار v1 والمصادقة](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [فهرس الأمثلة](../README.md) · [الصفحة الرئيسية للدورة](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->