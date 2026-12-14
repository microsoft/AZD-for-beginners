# الفصل 7: استكشاف الأخطاء وإصلاحها وتصحيحها

**📚 الدورة التدريبية**: [AZD للمبتدئين](../../README.md) | **⏱المدة**: من ساعة إلى ساعة ونصف | **⭐ مستوى الصعوبة**: متوسط

---

## نظرة عامة

يساعدك هذا الفصل على تشخيص المشكلات الشائعة وحلها عند استخدام Azure Developer CLI، بدءًا من إخفاقات النشر ووصولًا إلى المشكلات الخاصة بالذكاء الاصطناعي.

> **نطاق المراجعة:** تمت مراجعة إرشادات أوامر الفصل بالاستناد إلى `azd 1.37.2`
> في نوفمبر. أما [التحقق من عينة ديسمبر](../../examples/VALIDATION.md)
> فيستخدم `azd 1.40.2` ويسجل حالات فشل الخدمات الفعلية وحدودها.
> استبدل أسماء الموارد والمعرّفات الواردة في الأمثلة، ولا تنشر مطلقًا بيانات التشخيص الخاصة الخام.

## أهداف التعلّم

بعد إكمال هذا الفصل، ستتمكن من:
- تشخيص إخفاقات نشر AZD الشائعة
- تصحيح مشكلات المصادقة والأذونات
- حل مشكلات الاتصال بخدمات الذكاء الاصطناعي
- استخدام مدخل Azure وواجهة سطر الأوامر لاستكشاف الأخطاء وإصلاحها

---

## 📚 الدروس

| # | الدرس | الوصف | الوقت |
|---|--------|-------------|------|
| 1 | [المشكلات الشائعة](common-issues.md) | المشكلات التي تحدث كثيرًا | 30 دقيقة |
| 2 | [دليل تصحيح الأخطاء](debugging.md) | استراتيجيات تصحيح الأخطاء خطوة بخطوة | 45 دقيقة |
| 3 | [استكشاف أخطاء الذكاء الاصطناعي وإصلاحها](ai-troubleshooting.md) | المشكلات الخاصة بالذكاء الاصطناعي | 30 دقيقة |

---

## 🚨 إصلاحات سريعة

### مشكلات المصادقة
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### إخفاقات توفير الموارد
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### تعارضات الموارد
افحص المورد الموجود وأخطاء النشر أولًا. لا تحذف بيئة مشتركة أو إنتاجية لحل تعارض في التسمية. بالنسبة إلى **بيئة جديدة مؤقتة**, استخدم اسمًا فريدًا:

```bash
azd env new different-name
azd up
```

### تجاوز الحصة
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

إن تغيير `AZURE_LOCATION` لا ينقل الموارد الموجودة وقد يسبب تعارضات في الموقع عند إعادة النشر.

---

## 📋 مرجع رموز الأخطاء

| الخطأ | السبب | الحل |
|-------|-------|----------|
| `AuthenticationError` | لم يتم تسجيل الدخول | `azd auth login` |
| `ResourceNotFound` | مورد مفقود | تحقق من أسماء الموارد |
| `QuotaExceeded` | حدود الاشتراك | اطلب زيادة الحصة |
| `InvalidTemplate` | خطأ في صياغة Bicep | `az bicep build` |
| `Conflict` | المورد موجود | استخدم اسمًا جديدًا أو احذف المورد |
| `Forbidden` | أذونات غير كافية | تحقق من أدوار RBAC |

---

## إعادة التعيين والاسترداد

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

تحذف إعادة التعيين الكاملة البيانات وقد تغيّر نقاط النهاية. أنشئ نسخة احتياطية أولًا، وراجع مطالبات الحذف التفاعلية. `--force --purge` لا يكون هذا الإجراء مناسبًا إلا للبيئات المؤقتة التي يُراد حذفها نهائيًا.

---

## 🔗 التنقل

| الاتجاه | الفصل |
|-----------|---------|
| **السابق** | [الفصل 6: ما قبل النشر](../chapter-06-pre-deployment/README.md) |
| **التالي** | [الفصل 8: الإنتاج](../chapter-08-production/README.md) |

---

## 📖 موارد ذات صلة

- [عمليات التحقق قبل النشر](../chapter-06-pre-deployment/preflight-checks.md)
- [دليل التكوين](../chapter-03-configuration/configuration.md)
- [مشكلات AZD على GitHub](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->