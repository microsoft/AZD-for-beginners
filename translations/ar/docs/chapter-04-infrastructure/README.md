# الفصل 4: البنية التحتية كتعليمة برمجية والنشر

**📚 الدورة**: [AZD للمبتدئين](../../README.md) | **⏱المدة**: من ساعتين إلى 3 ساعات للقراءة؛ خصص وقتًا إضافيًا لتمارين النشر | **⭐ مستوى التعقيد**: متوسط

---

## نظرة عامة

يتناول هذا الفصل أنماط البنية التحتية كتعليمة برمجية (IaC) باستخدام قوالب Bicep، وتوفير الموارد، واستراتيجيات النشر باستخدام Azure Developer CLI.

> **نطاق المراجعة:** تمت مراجعة أوامر الفصل وفقًا لـ `azd 1.37.2` في نوفمبر.
> أما [التحقق المنفصل من العينة في ديسمبر](../../examples/VALIDATION.md) فيستخدم
> `azd 1.40.2` ويتضمن فحوصات مباشرة مختارة في Azure، وليس كل أجزاء الدروس.

## أهداف التعلم

بعد إكمال هذا الفصل، ستتمكن من:
- فهم بنية قوالب Bicep وصياغتها
- توفير موارد Azure باستخدام `azd provision`
- نشر التطبيقات باستخدام `azd deploy`
- تطبيق استراتيجيات النشر الأزرق والأخضر والنشر التدريجي

---

## 📚 الدروس

| # | الدرس | الوصف | الوقت |
|---|--------|-------------|------|
| 1 | [توفير الموارد](provisioning.md) | إدارة موارد Azure باستخدام AZD | 45 دقيقة |
| 2 | [دليل النشر](deployment-guide.md) | استراتيجيات نشر التطبيقات | 45 دقيقة |
| 3 | [إنشاء قالبك الخاص](custom-templates.md) | إنشاء قوالب azd قابلة لإعادة الاستخدام ونشرها | 30 دقيقة |

---

## 🚀 بدء سريع

من جذر المستودع، استخدم عينة Flask المعتمدة مع تشغيل Docker.
عاين أولًا، ثم وفّر الموارد وانشرها في بيئة التعلم التي اخترتها فقط.

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new infrastructure-practice

# Preview what will be created
azd provision --preview

# Provision infrastructure only
azd provision

# Deploy code only
azd deploy

# Verify the application, not just provisioning
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

بدلًا من ذلك، `azd up` يجمع بين توفير الموارد والنشر؛ فلا تشغّله باعتباره
خطوة إضافية مطلوبة. بعد التحقق، راجع `azd down` وتأكد من
إزالة موارد البيئة المحددة.

---

## 📁 بنية مشروع AZD

```
my-project/
├── azure.yaml            # ← Project definition
├── infra/                # ← Infrastructure as Code
│   ├── main.bicep        # Entry point
│   ├── main.parameters.json
│   └── modules/          # Reusable components
│       ├── web.bicep
│       └── database.bicep
└── src/                  # Application code
    └── api/
```

---

## 🔧 الأوامر الأساسية

| الأمر | الوصف |
|---------|-------------|
| `azd init` | تهيئة المشروع |
| `azd provision` | إنشاء موارد Azure |
| `azd deploy` | نشر شيفرة التطبيق |
| `azd up` | توفير الموارد + النشر |
| `azd down` | راجع الموارد المُدارة للبيئة المحددة واحذفها |

---

## 🔗 التنقل

| الاتجاه | الفصل |
|-----------|---------|
| **السابق** | [الفصل 3: التكوين](../chapter-03-configuration/README.md) |
| **التالي** | [الفصل 5: الحلول متعددة الوكلاء](../chapter-05-multi-agent/README.md) |

---

## 📖 موارد ذات صلة

- [فحوصات ما قبل النشر](../chapter-06-pre-deployment/README.md)
- [أمثلة على تطبيقات الحاويات](../../examples/container-app/README.md)
- [مثال على تطبيق قاعدة بيانات](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->