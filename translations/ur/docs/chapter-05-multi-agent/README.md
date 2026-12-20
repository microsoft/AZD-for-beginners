# باب 5: ملٹی ایجنٹ AI حل

**📚 کورس**: [AZD For Beginners](../../README.md) | **⏱️ دورانیہ**: 2-3 گھنٹے | **⭐ پیچیدگی**: اعلیٰ

---

## جائزہ

اس باب میں جدید ملٹی ایجنٹ آرکیٹیکچر کے نمونے، ایجنٹس کی آرکیسٹریشن، اور پروڈکشن ڈیپلائمنٹس کے لیے درکار ڈیزائن کے کام کا احاطہ کیا گیا ہے۔

> **جائزے کا دائرۂ کار:** باب کے کمانڈ سے متعلق رہنمائی کا جائزہ اس کے مطابق لیا گیا `azd 1.37.2`
> نومبر میں۔ [دسمبر کے نمونے کی توثیق](../../examples/VALIDATION.md)
> استعمال کرتی ہے `azd 1.40.2`؛ ریٹیل ماڈل کالز کسی کام کرنے والی ملٹی ایجنٹ ایپلیکیشن کی تصدیق نہیں کرتیں۔

## سیکھنے کے مقاصد

اس باب کو مکمل کرنے کے بعد، آپ:
- ملٹی ایجنٹ آرکیٹیکچر کے نمونے سمجھ سکیں گے
- مربوط AI ایجنٹ سسٹمز ڈیپلائے کر سکیں گے
- ایجنٹ سے ایجنٹ مواصلت نافذ کر سکیں گے
- پروڈکشن سے پہلے نفاذ اور آپریشنل تقاضوں کی شناخت کر سکیں گے

---

## 📚 اسباق

| # | سبق | تفصیل | وقت |
|---|--------|-------------|------|
| 1 | [ملٹی ایجنٹ کی بنیادی باتیں](multi-agent-basics.md) | عملی مشق: اس کے ساتھ کام کرنے والی ملٹی ایجنٹ ایپ ڈیپلائے کریں `azd up` | 45 منٹ |
| 2 | [رابطہ کاری کے نمونے](../chapter-06-pre-deployment/coordination-patterns.md) | ایجنٹ آرکیسٹریشن کی حکمتِ عملیاں (باب 6 میں جاری ہے) | 30 منٹ |
| 3 | [ARM ٹیمپلیٹ ڈیپلائمنٹ](../../examples/retail-multiagent-arm-template/README.md) | انفراسٹرکچر کا بنیادی خاکہ اور مصنوعی ماڈل کی جانچ؛ کوئی ایجنٹ ایپلیکیشن نہیں | منصوبے پر منحصر |

> **سبق 1 سے شروع کریں.** یہ اس باب کا واحد مکمل طور پر عملی اور قابلِ ڈیپلائمنٹ سبق ہے۔ سبق 2 باب 6 میں ہے (یہ پہلے سے ڈیپلائمنٹ کی منصوبہ بندی کے ساتھ مشترک ہے)، اور [Retail Multi-Agent Solution](../../examples/retail-scenario.md) ایک آرکیٹیکچر کا خاکہ ہے—ڈیزائن کے لیے ایک حوالہ، ایک کمانڈ سے چلنے والا ٹیمپلیٹ نہیں۔

---

## 🚀 فوری آغاز

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **کون سا طریقہ?** کام کرنے والے نمونے سے آغاز کرنے کے لیے استعمال کریں `azd init --template` تعامل کے ساتھ، یا `azd ai agent init` موجودہ ایجنٹ پروجیکٹ اپنانے کے لیے `azd ai agent init --template <path-to-azure.yaml>` استعمال کریں۔ ورژن کے تقاضوں اور تشخیصی منتقلی کے لیے دیکھیں [AZD AI CLI حوالہ](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) ۔

ان متبادل طریقوں کو الگ الگ خالی فولڈرز میں چلائیں۔ GA Foundry ورک فلو کے لیے ضروری ہے `azd >= 1.37.0`؛ اس کا تعامل پر مبنی عمل رابطہ کاری کے سبق میں حسبِ ضرورت Service Bus پائپ لائن تیار نہیں کرتا۔ مقامی جانچ، کوڈ ڈیپلائمنٹ، اور نئے بمقابلہ دوبارہ استعمال ہونے والے پروجیکٹ کی صفائی کے لیے، اس پر عمل کریں [میزبان ایجنٹ کی مرحلہ وار رہنمائی](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 ملٹی ایجنٹ آرکیٹیکچر

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 نمایاں حل: Retail Multi-Agent

یہ [Retail Multi-Agent Solution](../../examples/retail-scenario.md) مندرجہ ذیل آرکیٹیکچر تجویز کرتا ہے؛ ان ایجنٹس کو اس کے عارضی
کنٹینرز نافذ نہیں کرتے
:

- **کسٹمر ایجنٹ**: صارفین کے ساتھ تعاملات اور ترجیحات سنبھالتا ہے
- **انوینٹری ایجنٹ**: اسٹاک اور آرڈر کی کارروائی کا انتظام کرتا ہے
- **آرکیسٹریٹر**: ایجنٹس کے درمیان رابطہ کاری کرتا ہے
- **مشترکہ میموری**: ایجنٹس کے درمیان سیاق و سباق کا انتظام

### استعمال ہونے والی سروسز

| سروس | مقصد |
|---------|---------|
| Microsoft Foundry Models | زبان کی تفہیم |
| Azure AI Search | مصنوعات کا کیٹلاگ |
| Cosmos DB | ایجنٹ کی حالت اور میموری |
| Container Apps | ایجنٹ کی میزبانی |
| Application Insights | نگرانی |

---

## 🔗 نیویگیشن

| سمت | باب |
|-----------|---------|
| **پچھلا** | [باب 4: انفراسٹرکچر](../chapter-04-infrastructure/README.md) |
| **اگلا** | [باب 6: پہلے سے ڈیپلائمنٹ](../chapter-06-pre-deployment/README.md) |

---

## 📖 متعلقہ وسائل

- [AI ایجنٹس کی رہنمائی](../chapter-02-ai-development/agents.md)
- [پروڈکشن AI کے طریقے](../chapter-08-production/production-ai-practices.md)
- [AI کی خرابیوں کا ازالہ](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->