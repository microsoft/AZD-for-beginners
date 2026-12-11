# 5. تخصيص قالب

[!TIP]
> **بحلول نهاية هذه الوحدة، ستكون قادرًا على:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 تحديد خط أساس

استخدم مستودع [البدء باستخدام وكلاء الذكاء الاصطناعي](https://github.com/Azure-Samples/get-started-with-ai-agents) الذي جرى إعداده في الوحدات السابقة. سجّل إصدار القالب وإصدار AZD والبيئة المحددة ونشر النموذج وأسئلة العينة التي تعمل قبل تغيير أي شيء.

تنفذ العينة تطبيق دردشة مدعومًا بوكيل. وهي **لا** تتحول إلى نظام بيع بالتجزئة يضم وكيلين بمجرد تعيين متغيرات البيئة أو حفظ ملفات تعليمات إضافية. تتطلب الوكلاء الإضافية ومعالجات الأدوات والتوجيه والتفويض والوصول إلى البيانات كتابة شيفرة للتطبيق.

افحص تعليمات الوكيل المنشور حاليًا وأدواته في Foundry. اختبر سؤالًا عن حقيقة، وسؤالًا يتطلب الاسترجاع، وسؤالًا لا تستطيع بيانات العينة الإجابة عنه. تحقّق من الاستشهادات بمقارنتها بالمستندات المصدرية الفعلية بدلًا من افتراض أن الإجابة السلسة صحيحة.

## 5.2 تخصيص استرجاع المعرفة

يدعم القالب الاسترجاع المستند إلى الملفات والتكامل الاختياري مع Azure AI Search. اتبع [دليل AI Search الحالي](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) لإعداد الفهرسة والأدوات.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

لا يعد تمكين الخدمة سوى جزء واحد من عملية الاسترجاع. قبل تحميل بياناتك الخاصة:

1. تأكد من حصولك على إذن لاستخدام المستندات وأزل المعلومات الحساسة.
2. اختر نموذج تضمين مدعومًا في منطقتك وعيّن إصداره المتوافق ونوع النشر وأبعاد المتجهات.
3. أنشئ الفهرس/املأه باستخدام العملية الموثقة في العينة.
4. اضبط أداة الاسترجاع لدى الوكيل لاستخدام ذلك الفهرس.
5. اختبر الاسترجاع والاستشهادات والتفويض والسلوك عند عدم وجود مستند ذي صلة.

لا تنتقل من `text-embedding-3-small` إلى نموذج تضمين آخر دون التحقق من الأبعاد وإعادة بناء المتجهات/إعادة فهرستها حسب الحاجة. اسم مثل `retail-products` ليس كتالوجًا منفذًا أو سياسة للتحكم في الوصول.

## 5.3 التتبع والمراقبة

اتبع [دليل قابلية المراقبة الخاص بالعينة](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). تأكد من وجود مورد Application Insights المطلوب ووجود اتصال به مسبقًا؛ وإذا كنت تغيّر إعدادات البنية التحتية، فاستخدم `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

أرسل طلبًا تجريبيًا، ثم افحص سجلات تطبيق Container App وعرض تتبع الوكيل في Foundry. تحقق من زمن الاستجابة واستدعاءات الأدوات والأخطاء والارتباط بين الطلب والتتبع. لا تفترض أن بيانات القياس متصلة لمجرد نجاح النشر.

اترك `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` معطّلًا ما لم تكن قد راجعت صراحةً الموافقة وتنقيح البيانات والاحتفاظ بها وضوابط الوصول إليها. قد تحتوي عمليات التتبع على معاملات حساسة للأدوات أو محتوى مستندات، حتى عندما تبدو سجلات التطبيق العادية غير ضارة.

## 5.4 تقييم الوكيل

نقطة بدء التقييم في العينة هي الآن [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py)، وليست دليل `evals/` . من جذر العينة، استخدم بيئة Python تفي بمتطلباتها الموثقة:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

قبل التشغيل، استكمل [متطلبات التقييم المسبقة](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). تحمّل الاختبارات الإعدادات من `.azure/<environment>/.env`المحدد؛ فتأكد من تحديد البيئة المقصودة. تتضمن المدخلات المهمة:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`، باستخدام التنسيق المطلوب في العينة الحالية (يستخدم الإصدار الذي تمت مراجعته `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`، ويُستخدم لنشر نموذج التحكيم

افحص الاختبارات لفهم اختيار المُقيِّم والحدود والأدوار المطلوبة وتكاليف النماذج. لا يعني اكتمال التشغيل تلقائيًا اجتياز معيار الجودة؛ افحص الدرجات والحالات الفاشلة/الحالات التي حدثت فيها أخطاء، ونتائج Foundry المرتبطة.

### ملحق تقييمات AZD المنفصل

اختبار Python أعلاه هو **سير عمل خاص بالعينة**. أما ملحق `azure.ai.evaluations` الاختياري فهو سير عمل مختلف، وله إعدادات `evals/azure.eval.yaml` خاصة به. يُثبّت بشكل منفصل، ولا يُضمّن في حزمة `microsoft.foundry` 1.0 المتاحة عمومًا:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

لإعداد الملحق بالكامل، راجع [سير عمل التقييم والترحيل](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). منذ إصدار agents extension beta.22، لا تستخدم أوامر `azd ai agent eval` التي أُزيلت. لا يؤدي تثبيت ملحق التقييمات إلى تحويل اختبارات Python الخاصة بالعينة أو إنشاء إعدادات تقييم تلقائيًا.

لإجراء **تمرين منفصل لوكيل مستضاف متاح عمومًا**, استخدم مجلدًا فارغًا خارج عينة ورشة العمل هذه واتبع [الدليل التفصيلي للانتقال من المحلي إلى السحابة في Foundry](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). يستخدم هذا الدليل AZD 1.37.0+ وحزمة `microsoft.foundry` وPython 3.13+ والإصدار الحالي من uv. ستفحص `azure.yaml`، وتختبر محليًا باستخدام Agent Inspector، وتنشر الشيفرة المصدرية لإنشاء بعيد في Foundry، وتولّد مجموعة بيانات ومعايير تقييم/تراجعها قبل تهيئة `azd ai eval init --name quality`. لا تستبدل اختبارات هذه العينة أو تفترض أن تثبيت الحزمة يغيّر نموذج استضافتها.

## 5.5 الاختبار الهجومي للذكاء الاصطناعي والتقييم المستمر

توفر العينة الحالية [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). استكمل متطلباتها المسبقة وراجع الهدف المقصود والتكاليف قبل التشغيل:

```bash
pytest tests/test_red_teaming.py -s
```

استخدم بيئة نشر اختبار مصرحًا بها وبيانات اصطناعية. راجع الهجمات والنتائج الناتجة؛ فهذا الفحص لا يثبت أن التطبيق آمن أو ممتثل.

يصف [دليل قابلية المراقبة](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) أيضًا التقييم المستمر الذي يُضبط عند بدء تشغيل الحاوية. يقيّم هذا التقييم تفاعلات المستخدمين الحقيقية، وليس حركة الاختبار المُولّدة، ويختلف دعم أدوات التقييم حسب المنطقة. عدم وجود تفاعلات يعني عدم وجود سجلات تقييم. تحقق من إصدار العينة المثبت وإعدادات أداة التقييم بدلًا من افتراض أن لكل عمليات النشر الإعدادات الافتراضية نفسها.

المصادقة منفصلة عن التقييم. اتبع إعداد الهوية/الوصول الموثق في العينة. لا توجد «مصادقة أساسية بديلة» موثقة يمكن الاعتماد عليها لحماية نقطة وصول عامة.

## 5.6 تمرين تصميم: تخصيص البيع بالتجزئة

> [!WARNING]
> **تمرين تصميم، وليس عملية نشر مكتملة**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

اكتب خطة قصيرة تتناول:

| المجال | القرار والأدلة المطلوب جمعها |
|------|----------------------------------|
| مسؤوليات الوكلاء | ابدأ بوكيل واحد، أو برّر فصل وكيلي Shopper وLoyalty ومنطق التوجيه |
| البيانات | حدد كتالوجًا اصطناعيًا/مجموعة بيانات للمكافآت والجهة المسؤولة عن التحديثات |
| الأدوات | نفّذ معالجات للقراءة فقط أولًا؛ وحدد التفويض والتحقق اللازمين لأي عمليات كتابة |
| النماذج | اختر مجموعات النماذج المتاحة/الإصدارات/وحدات SKU وتحقق من الحصة؛ وتجنب توفير نماذج غير مستخدمة |
| الاسترجاع | حدد الفهرسة وأبعاد التضمين والاستشهادات وضوابط الوصول على مستوى المستندات |
| التقييم | أضف حالات للإجابات المتوقعة والأسئلة غير المدعومة واستخدام الأدوات والسلامة، مع حدود صريحة |
| العمليات | حدد القياس عن بُعد وزمن الاستجابة/ميزانيات الأخطاء وحدود التكلفة والجهة المسؤولة عن التنظيف |

حفظ `custom-agents/shopper-agent-instructions.md` لا يجعل العينة تحمّله. ابحث عن شيفرة التطبيق التي تنشئ الوكيل/تحدّثه، واربط تعليماتك التي تمت مراجعتها هناك، وتحقق من إصدار الوكيل الناتج قبل الاختبار. لا يمكن للتعليمات منح الوصول إلى بيانات أو أدوات لم تنفذها.

طبّق تغييرًا واحدًا في كل مرة، وأعد نشر المكونات المتأثرة، ثم أعد تشغيل أسئلة خط الأساس والتقييمات. احتفظ بإصدار يعمل للمقارنة. لاستلهام التصميم المعماري، راجع [مخطط البيع بالتجزئة](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md)، وهو أيضًا ليس تطبيقًا متكاملًا للبيع بالتجزئة.

> [!NOTE]
> **بحلول نهاية هذا المختبر، ينبغي أن تكون قد أنجزت**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

تابع إلى [إزالة البنية التحتية](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->