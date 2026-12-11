# 7. الختام والخطوات التالية

> [!TIP]
> **أهم الرسائل المستفادة هي**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. ما أنجزته

تهانينا! لقد أتممت بنجاح في هذه الورشة ما يلي:

| الوحدة | الإنجاز |
|:---|:---|
| **الوحدة 1** | اكتشفت Azure Developer CLI واخترت قالبًا للذكاء الاصطناعي |
| **الوحدة 2** | نشرت حلاً متكاملاً لوكلاء الذكاء الاصطناعي وتحققت من صلاحيته |
| **الوحدة 3** | حللت القالب لفهم بنيته |
| **الوحدة 4** | استكشفت تكوين `azure.yaml` وخطافات دورة الحياة |
| **الوحدة 5** | خصصت القالب ليناسب سيناريوك الخاص |
| **الوحدة 6** | أزلت البنية الأساسية بأمان وأدرت الموارد |

---

## 2. المفاهيم الأساسية التي أتقنتها

### Azure Developer CLI (azd)
- `azd init` - تهيئة المشاريع انطلاقًا من القوالب
- `azd up` - توفير الموارد ونشرها بأمر واحد
- `azd env` - إدارة متغيرات البيئة
- `azd down` - تنظيف الموارد بأمان

### بنية قالب AZD
- `azure.yaml` - خطافات التكوين والنشر
- `infra/` - البنية الأساسية كتعليمة برمجية باستخدام Bicep
- `src/` - الشيفرة المصدرية للتطبيق
- `scripts/` - البرامج النصية للأتمتة والإعداد

### إمكانات Microsoft Foundry
- خدمة وكلاء الذكاء الاصطناعي للمساعدين الأذكياء
- البحث عن الملفات وAzure AI Search لاسترجاع المعرفة
- التتبع والمراقبة والتقييم المضمنة
- الاختبار الهجومي للتحقق من سلامة الذكاء الاصطناعي

---

## 3. واصل رحلة التعلّم

### الخطوات التالية الموصى بها

| المسار | المورد | الوقت |
|:---|:---|:---|
| **إكمال الدورة التدريبية** | [منهج AZD للمبتدئين](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | حسب وتيرتك |
| **جرّب قالبًا آخر** | [قوالب Microsoft Foundry](https://ai.azure.com/templates) | من ساعة إلى ساعتين |
| **تعمّق أكثر** | [وثائق Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | مستمر |
| **المجتمع** | [Azure Discord](https://aka.ms/foundry/discord) | انضم اليوم! |

### قوالب مقترحة لتجربتها لاحقًا

1. **[ابدأ باستخدام دردشة الذكاء الاصطناعي](https://github.com/Azure-Samples/get-started-with-ai-chat)** - دردشة أساسية مع بياناتك
2. **[عرض توضيحي لـ Azure Search OpenAI](https://github.com/Azure-Samples/azure-search-openai-demo)** - أنماط RAG متقدمة
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - سيناريوهات البيع بالتجزئة للمؤسسات

---

## 4. تحدي الورشة

هل أنت مستعد لاختبار مهاراتك؟ جرّب هذه التحديات:

| التحدي | الوصف | مستوى الصعوبة |
|:---|:---|:---|
| **1. سيناريو متعدد الوكلاء** | انشر الحل وخصصه لقطاع مختلف (مثل الرعاية الصحية أو التمويل) | ⭐⭐ |
| **2. قاعدة معارف مخصصة** | أضف ملفات البيانات الخاصة بك وأنشئ فهرس بحث مخصصًا | ⭐⭐⭐ |
| **3. النشر في بيئة الإنتاج** | أعدّ CI/CD باستخدام GitHub Actions عبر `azd pipeline config` | ⭐⭐⭐⭐ |

---

## 5. شاركنا ملاحظاتك

تساعدنا ملاحظاتك على تحسين هذه الورشة!

- **مشكلات GitHub**: [أرسل ملاحظاتك](https://github.com/microsoft/azd-for-beginners/issues) - أضف الوسم `Workshop`
- **Discord**: انضم إلى [Microsoft Foundry Discord](https://aka.ms/foundry/discord) - انشر في `#get-help`
- **المساهمات**: ساعد في تحسين الورشة بإرسال طلبات السحب!

---

## شكرًا لك! 🎉

شكرًا لإتمامك ورشة AZD لمطوري الذكاء الاصطناعي. نأمل أن تكون هذه التجربة قد زودتك بالمهارات والثقة اللازمتين لإنشاء تطبيقات الذكاء الاصطناعي ونشرها على Azure.

**واصل البناء والتعلّم، ومرحبًا بك في مجتمع مطوري الذكاء الاصطناعي على Azure!**

---

| | |
|:---|:---|
| **📚 الصفحة الرئيسية للدورة** | [AZD للمبتدئين](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 الوثائق** | [وثائق Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ قوالب الذكاء الاصطناعي** | [قوالب Microsoft Foundry](https://ai.azure.com/templates) |
| **💬 المجتمع** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->