# الفصل 3: الإعداد والمصادقة

**📚 الدورة**: [AZD للمبتدئين](../../README.md) | **⏱المدة**: 90–150 دقيقة، بما في ذلك التدريب على التكامل | **⭐ مستوى التعقيد**: متوسط

---

## نظرة عامة

يتناول هذا الفصل إعداد البيئة، وأنماط المصادقة، وأفضل ممارسات الأمان لعمليات النشر باستخدام Azure Developer CLI.

> **نطاق المراجعة:** تمت مراجعة أوامر الفصل بالاستناد إلى `azd 1.37.2` في نوفمبر.
> أما التحقق المنفصل [من عينة ديسمبر](../../examples/VALIDATION.md) فيستخدم
> `azd 1.40.2` ويتضمن فحوصات مباشرة مختارة لـ Azure، وليس كل أجزاء الدروس.

## أهداف التعلّم

بعد إكمال هذا الفصل، ستتمكن من:
- إتقان التسلسل الهرمي لإعدادات AZD
- إدارة بيئات متعددة (التطوير، والتجهيز، والإنتاج)
- تنفيذ مصادقة آمنة باستخدام الهويات المُدارة
- إعداد القيم الخاصة بكل بيئة

---

## 📚 الدروس

| # | الدرس | الوصف | المدة |
|---|--------|-------------|------|
| 1 | [دليل الإعداد](configuration.md) | إعداد البيئات وإدارتها | 30 دقيقة |
| 2 | [المصادقة والأمان](authsecurity.md) | أنماط الهوية المُدارة والتحكم في الوصول المستند إلى الأدوار (RBAC) | 30 دقيقة |

---

## 🚀 البدء السريع

شغّل الأمر من جذر **تطبيق azd تمت تهيئته مسبقًا**, وليس من مستودع الدورة التدريبية. استخدم أسماء بيئات غير مستخدمة إذا كانت هذه الأسماء موجودة بالفعل.

```bash
# Create multiple environments
azd env new dev
azd env new staging
azd env new prod

# Switch environments
azd env select prod

# Set environment variables
azd env set AZURE_LOCATION eastus
azd env set SKU_NAME P1v3

# View configuration
azd env get-values
```

`SKU_NAME` توضيحي: فهو يؤثر في البنية الأساسية فقط إذا كان القالب يستخدمه صراحةً. أما `azd env set` القيم العادية فتُحفظ محليًا بنص عادي؛ وليست تخزينًا آمنًا للأسرار.

---

## 🔧 التسلسل الهرمي للإعدادات

افصل بين ثلاث واجهات إعداد مختلفة: التفضيلات العامة (`azd config`)، وبنية المشروع (`azure.yaml`)، والقيم الخاصة بكل بيئة (`azd env`). لا تتجاوز العلامات إلا الإعدادات التي تدعمها فعليًا؛ ولا توجد آلية عامة لدمج متغيرات البيئة التعسفية مع `azure.yaml` أو Bicep.

---

## 🔐 أفضل ممارسات الأمان

```bash
# Runtime managed identity must be enabled in infrastructure and granted RBAC.
# To authenticate azd itself on an Azure host with an assigned identity:
# azd auth login --managed-identity

# Check AZD authentication status
azd auth login --check-status

# Optional: verify Azure CLI context if you plan to run az commands
az account show

# Re-authenticate if needed
azd auth login

# Optional: refresh Azure CLI authentication for az commands
az login
```

---

## 🔗 التنقل

| الاتجاه | الفصل |
|-----------|---------|
| **السابق** | [الفصل 2: التطوير بالذكاء الاصطناعي](../chapter-02-ai-development/README.md) |
| **التالي** | [الفصل 4: البنية الأساسية](../chapter-04-infrastructure/README.md) |

---

## 📖 موارد ذات صلة

- [فحوصات ما قبل النشر](../chapter-06-pre-deployment/README.md)
- [استكشاف الأخطاء وإصلاحها](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->