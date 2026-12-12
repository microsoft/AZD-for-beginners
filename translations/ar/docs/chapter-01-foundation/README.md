# الفصل 1: الأساسيات والبدء السريع

**📚 الدورة**: [AZD للمبتدئين](../../README.md) | **⏱المدة**: 75–120 دقيقة، بما في ذلك النشر الأول؛ وتستغرق التمارين الإضافية وقتًا أطول | **⭐ مستوى الصعوبة**: مبتدئ

---

## نظرة عامة

يقدّم هذا الفصل أساسيات (azd) . ستتعرّف على المفاهيم الأساسية، وتثبّت الأدوات، وتنشر تطبيقك الأول على Azure.

> **نطاق المراجعة:** تمت مراجعة أوامر الفصل باستخدام `azd 1.37.2` في نوفمبر.
> أما [التحقق المنفصل من العينة في ديسمبر](../../examples/VALIDATION.md) فيستخدم
> `azd 1.40.2` ويتضمن فحوصات مباشرة مختارة على Azure، وليس كل أجزاء الدروس.

## أهداف التعلّم

بعد إكمال هذا الفصل، ستتمكن من:
- فهم ماهية Azure Developer CLI وكيف يختلف عن Azure CLI
- تثبيت AZD وإعداده على منصتك
- نشر تطبيقك الأول على Azure باستخدام `azd up`
- تنظيف الموارد باستخدام `azd down`

---

## 📚 الدروس

| # | الدرس | الوصف | الوقت |
|---|--------|-------------|------|
| 1 | [أساسيات AZD](azd-basics.md) | المفاهيم الأساسية والمصطلحات وبنية المشروع | 15 دقيقة |
| 2 | [التثبيت والإعداد](installation.md) | أدلة التثبيت الخاصة بكل منصة | 10 دقائق |
| 3 | [مشروعك الأول](first-project.md) | تطبيق عملي: نشر تطبيق ويب على Azure | 20 دقيقة |
| 4 | [استخدم تطبيقك الخاص](bring-your-own-app.md) | إضافة azd إلى مشروع موجود لديك بالفعل | 15 دقيقة |
| 5 | [حاويات التطوير وCodespaces](dev-containers.md) | بيئات azd قابلة لإعادة الإنتاج باستخدام حاويات التطوير | 15 دقيقة |

---

## ✅ ابدأ من هنا: تحقّق من إعدادك

قبل البدء، تأكد من أن جهازك المحلي جاهز لقالب الفصل الأول:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

إذا أشار البرنامج النصي إلى وجود أدوات مفقودة، فثبّتها أولًا ثم تابع الفصل.

---

## 🚀 البدء السريع

شغّل أوامر Bash هذه من جذر المستودع مع تشغيل Docker. استخدم
عينة Flask المحلية التي تتم صيانتها؛ فقوالب todo الأقدم مؤرشفة.

```bash
# Check installation
azd version

# Authenticate for AZD
# Optional: az login if you plan to run Azure CLI commands directly
azd auth login

# Review and deploy the local sample
cd examples/container-app/simple-flask-api
azd up

# Verify before cleanup
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"

# Review the selected environment before confirming removal
azd down
```

استجابة الحالة المتوقعة: HTTP 200 مع `"status": "healthy"`. اتبع
[دليل العينة](../../../../examples/container-app/simple-flask-api) لإجراء فحوصات CRUD.
تحقّق من إزالة الموارد في Azure؛ ولا تستخدم فرض الإزالة أو الحذف النهائي كإعداد افتراضي.

---

## ✅ معايير النجاح

بعد إكمال هذا الفصل، ينبغي أن تكون قادرًا على:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 التنقّل

| الاتجاه | الفصل |
|-----------|---------|
| **التالي** | [الفصل 2: التطوير بالذكاء الاصطناعي أولًا](../chapter-02-ai-development/README.md) |
| **تخطَّ إلى** | [الفصل 3: التكوين](../chapter-03-configuration/README.md) |

---

## 📖 موارد ذات صلة

- [ورقة مرجعية للأوامر](../../resources/cheat-sheet.md)
- [الأسئلة الشائعة](../../resources/faq.md)
- [مسرد المصطلحات](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->