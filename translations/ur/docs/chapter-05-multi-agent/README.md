# باب 5: ملٹی ایجنٹ AI حل

**📚 کورس**: [ابتدائی افراد کے لیے AZD](../../README.md) | **⏱️ دورانیہ**: 2-3 گھنٹے | **⭐ پیچیدگی**: اعلیٰ

---

## جائزہ

اس باب میں پیچیدہ منظرناموں کے لیے جدید ملٹی ایجنٹ آرکیٹیکچر کے نمونوں، ایجنٹ آرکیسٹریشن، اور پروڈکشن کے لیے تیار AI تعیناتیوں کا احاطہ کیا گیا ہے۔

> کمانڈ کی رہنمائی جاری کردہ `azd 1.37.2` ریفرنس کے مطابق جانچی گئی۔ کلاؤڈ تعیناتیاں انجام نہیں دی گئیں۔

## سیکھنے کے مقاصد

اس باب کو مکمل کرنے کے بعد، آپ:
- ملٹی ایجنٹ آرکیٹیکچر کے نمونوں کو سمجھیں گے
- مربوط AI ایجنٹ سسٹمز تعینات کریں گے
- ایجنٹ سے ایجنٹ مواصلت نافذ کریں گے
- پروڈکشن کے لیے تیار ملٹی ایجنٹ حل بنائیں گے

---

## 📚 اسباق

| # | سبق | تفصیل | وقت |
|---|--------|-------------|------|
| 1 | [ملٹی ایجنٹ کی بنیادی باتیں](multi-agent-basics.md) | عملی مشق: `azd up` کے ساتھ کام کرنے والی ملٹی ایجنٹ ایپ تعینات کریں | 45 منٹ |
| 2 | [ہم آہنگی کے نمونے](../chapter-06-pre-deployment/coordination-patterns.md) | ایجنٹ آرکیسٹریشن کی حکمت عملیاں (باب 6 میں جاری) | 30 منٹ |
| 3 | [ARM ٹیمپلیٹ کی تعیناتی](../../examples/retail-multiagent-arm-template/README.md) | ایک کلک سے تعیناتی کی مثال | 30 منٹ |

> **سبق 1 سے شروع کریں۔** یہ اس باب کا واحد مکمل عملی اور قابلِ تعیناتی سبق ہے۔ سبق 2 باب 6 میں ہے (یہ پری ڈیپلائمنٹ پلاننگ کے ساتھ مشترک ہے)، اور [ریٹیل ملٹی ایجنٹ حل](../../examples/retail-scenario.md) ایک آرکیٹیکچر بلیوپرنٹ ہے—یعنی ڈیزائن کا حوالہ، ایک کمانڈ والا ٹیمپلیٹ نہیں۔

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

> **کون سا طریقہ؟** کام کرنے والے نمونے سے آغاز کرنے کے لیے `azd init --template` استعمال کریں۔ تعاملی طور پر کام کرنے کے لیے `azd ai agent init`، یا کسی موجودہ ایجنٹ پروجیکٹ کو اپنانے کے لیے `azd ai agent init --template <path-to-azure.yaml>` استعمال کریں۔ ورژن کی ضروریات اور evaluation migration کے لیے [AZD AI CLI کا حوالہ](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) دیکھیں۔

ان متبادل طریقوں کو الگ الگ خالی فولڈرز میں چلائیں۔ GA Foundry ورک فلو کے لیے `azd >= 1.37.0` درکار ہے؛ اس کا تعاملی عمل ہم آہنگی کے سبق میں حسبِ ضرورت Service Bus پائپ لائن تیار نہیں کرتا۔ مقامی جانچ، کوڈ کی تعیناتی، اور نئے یا دوبارہ استعمال کیے گئے پروجیکٹ کی صفائی کے لیے [میزبان ایجنٹ کی مرحلہ وار رہنمائی](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) پر عمل کریں۔

---

## 🤖 ملٹی ایجنٹ آرکیٹیکچر

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 نمایاں حل: ریٹیل ملٹی ایجنٹ

[ریٹیل ملٹی ایجنٹ حل](../../examples/retail-scenario.md) ان چیزوں کی وضاحت کرتا ہے:

- **کسٹمر ایجنٹ**: صارفین کے ساتھ تعاملات اور ترجیحات سنبھالتا ہے
- **انوینٹری ایجنٹ**: اسٹاک اور آرڈر کی کارروائی کا انتظام کرتا ہے
- **آرکیسٹریٹر**: ایجنٹوں کے درمیان ہم آہنگی پیدا کرتا ہے
- **مشترکہ میموری**: ایجنٹوں کے درمیان سیاق و سباق کا انتظام

### استعمال کردہ سروسز

| سروس | مقصد |
|---------|---------|
| Microsoft Foundry Models | زبان کو سمجھنا |
| Azure AI Search | مصنوعات کی فہرست |
| Cosmos DB | ایجنٹ کی حالت اور میموری |
| Container Apps | ایجنٹ کی میزبانی |
| Application Insights | نگرانی |

---

## 🔗 نیویگیشن

| سمت | باب |
|-----------|---------|
| **پچھلا** | [باب 4: انفراسٹرکچر](../chapter-04-infrastructure/README.md) |
| **اگلا** | [باب 6: تعیناتی سے پہلے](../chapter-06-pre-deployment/README.md) |

---

## 📖 متعلقہ وسائل

- [AI ایجنٹس کی رہنمائی](../chapter-02-ai-development/agents.md)
- [پروڈکشن AI کے طریقہ کار](../chapter-08-production/production-ai-practices.md)
- [AI مسائل کا ازالہ](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->