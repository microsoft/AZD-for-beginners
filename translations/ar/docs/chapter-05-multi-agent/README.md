# الفصل 5: حلول الذكاء الاصطناعي متعدد الوكلاء

**📚 الدورة**: [AZD للمبتدئين](../../README.md) | **⏱️ المدة**: 2-3 ساعات | **⭐ مستوى التعقيد**: متقدم

---

## نظرة عامة

يتناول هذا الفصل أنماط البنية المتقدمة متعددة الوكلاء، وتنسيق عمل الوكلاء، وأعمال التصميم اللازمة لعمليات النشر الإنتاجية.

> **نطاق المراجعة:** تمت مراجعة إرشادات أوامر الفصل مقارنةً بـ `azd 1.37.2`
> في نوفمبر. أما [التحقق من صحة العينة في ديسمبر](../../examples/VALIDATION.md)
> فيستخدم `azd 1.40.2`؛ ولا تثبت استدعاءات النموذج الخاص بقطاع التجزئة أن تطبيقًا متعدد الوكلاء يعمل بالفعل.

## أهداف التعلم

بإكمال هذا الفصل، ستتمكن من:
- فهم أنماط البنية متعددة الوكلاء
- نشر أنظمة وكلاء ذكاء اصطناعي منسقة
- تنفيذ الاتصال بين الوكلاء
- تحديد متطلبات التنفيذ والتشغيل قبل الانتقال إلى الإنتاج

---

## 📚 الدروس

| # | الدرس | الوصف | الوقت |
|---|--------|-------------|------|
| 1 | [أساسيات تعدد الوكلاء](multi-agent-basics.md) | تطبيق عملي: انشر تطبيقًا متعدد الوكلاء يعمل باستخدام `azd up` | 45 دقيقة |
| 2 | [أنماط التنسيق](../chapter-06-pre-deployment/coordination-patterns.md) | استراتيجيات تنسيق الوكلاء (يتواصل في الفصل 6) | 30 دقيقة |
| 3 | [نشر قالب ARM](../../examples/retail-multiagent-arm-template/README.md) | هيكل أساسي للبنية التحتية وفحوصات اصطناعية للنماذج؛ لا يتضمن تطبيقًا للوكلاء | يعتمد على الخطة |

> **ابدأ بالدرس 1.** إنه الدرس الوحيد في هذا الفصل الذي يقدم تطبيقًا عمليًا كاملًا قابلًا للنشر. أما الدرس 2 فيوجد في الفصل 6 (إذ يشترك مع التخطيط قبل النشر)، و [حل Retail متعدد الوكلاء](../../examples/retail-scenario.md) هو مخطط معماري—مرجع تصميم، وليس قالبًا يُنفذ بأمر واحد.

---

## 🚀 البدء السريع

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **أي نهج?** استخدم `azd init --template` للبدء من عينة جاهزة للعمل. استخدم `azd ai agent init` بشكل تفاعلي، أو `azd ai agent init --template <path-to-azure.yaml>` لتبني مشروع وكلاء حاليًا. راجع [مرجع AZD AI CLI](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) لمتطلبات الإصدار وترحيل التقييم.

نفّذ هذه البدائل في مجلدات فارغة منفصلة. يتطلب سير عمل GA Foundry `azd >= 1.37.0`؛ إذ لا ينشئ تدفقه التفاعلي مسار Service Bus المخصص الوارد في درس التنسيق. للاختبار المحلي ونشر التعليمات البرمجية وتنظيف المشاريع الجديدة مقابل المعاد استخدامها، اتبع [الإرشادات التفصيلية للوكلاء المستضافين](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 بنية متعددة الوكلاء

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 الحل المميز: Retail متعدد الوكلاء

يقترح [حل Retail متعدد الوكلاء](../../examples/retail-scenario.md) البنية التالية؛ وهذه الوكلاء غير منفذة في حاوياته المؤقتة
:
الحاويات:

- **وكيل العملاء**: يتولى تفاعلات المستخدم وتفضيلاته
- **وكيل المخزون**: يدير المخزون ومعالجة الطلبات
- **منسّق**: ينسق بين الوكلاء
- **الذاكرة المشتركة**: إدارة السياق بين الوكلاء

### الخدمات المستخدمة

| الخدمة | الغرض |
|---------|---------|
| نماذج Microsoft Foundry | فهم اللغة |
| Azure AI Search | كتالوج المنتجات |
| Cosmos DB | حالة الوكيل وذاكرته |
| Container Apps | استضافة الوكلاء |
| Application Insights | المراقبة |

---

## 🔗 التنقل

| الاتجاه | الفصل |
|-----------|---------|
| **السابق** | [الفصل 4: البنية التحتية](../chapter-04-infrastructure/README.md) |
| **التالي** | [الفصل 6: ما قبل النشر](../chapter-06-pre-deployment/README.md) |

---

## 📖 موارد ذات صلة

- [دليل وكلاء الذكاء الاصطناعي](../chapter-02-ai-development/agents.md)
- [ممارسات الذكاء الاصطناعي الإنتاجي](../chapter-08-production/production-ai-practices.md)
- [استكشاف مشكلات الذكاء الاصطناعي وإصلاحها](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->