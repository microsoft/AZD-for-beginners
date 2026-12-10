# 7. خلاصہ اور اگلے اقدامات

> [!TIP]
> **اہم ترین پیغامات یہ ہیں**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. آپ نے کیا حاصل کیا

مبارک ہو! اس ورکشاپ میں آپ نے کامیابی سے:

| ماڈیول | کامیابی |
|:---|:---|
| **ماڈیول 1** | Azure Developer CLI دریافت کیا اور ایک AI ٹیمپلیٹ منتخب کیا |
| **ماڈیول 2** | ایک مکمل AI ایجنٹس حل تعینات کیا اور اس کی توثیق کی |
| **ماڈیول 3** | اس کے آرکیٹیکچر کو سمجھنے کے لیے ٹیمپلیٹ کو کھول کر جانچا |
| **ماڈیول 4** | `azure.yaml` کی کنفیگریشن اور لائف سائیکل ہُکس کا جائزہ لیا |
| **ماڈیول 5** | اپنے استعمال کے معاملے کے لیے ٹیمپلیٹ کو حسبِ ضرورت بنایا |
| **ماڈیول 6** | انفراسٹرکچر کو محفوظ طریقے سے ختم کیا اور وسائل کا انتظام کیا |

---

## 2. حاصل کردہ کلیدی تصورات

### Azure Developer CLI (azd)
- `azd init` - ٹیمپلیٹس سے پروجیکٹس شروع کریں
- `azd up` - ایک ہی کمانڈ سے وسائل فراہم اور تعینات کریں
- `azd env` - ماحول کے متغیرات کا انتظام کریں
- `azd down` - وسائل کو محفوظ طریقے سے صاف کریں

### AZD ٹیمپلیٹ کا ڈھانچہ
- `azure.yaml` - کنفیگریشن اور تعیناتی کے ہُکس
- `infra/` - Bicep انفراسٹرکچر بطور کوڈ
- `src/` - ایپلیکیشن کا سورس کوڈ
- `scripts/` - خودکاری اور سیٹ اپ اسکرپٹس

### Microsoft Foundry کی صلاحیتیں
- ذہین معاونین کے لیے AI Agent Service
- معلومات کی بازیافت کے لیے File Search اور Azure AI Search
- بلٹ اِن ٹریسنگ، نگرانی، اور جانچ
- AI کی حفاظت کی توثیق کے لیے ریڈ ٹیمنگ

---

## 3. اپنے تعلیمی سفر کو جاری رکھیں

### تجویز کردہ اگلے اقدامات

| راستہ | وسیلہ | وقت |
|:---|:---|:---|
| **مکمل کورس** | [ابتدائی افراد کے لیے AZD نصاب](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | اپنی رفتار سے |
| **ایک اور ٹیمپلیٹ آزمائیں** | [Microsoft Foundry ٹیمپلیٹس](https://ai.azure.com/templates) | 1-2 گھنٹے |
| **تفصیلی مطالعہ** | [Azure Developer CLI دستاویزات](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | جاری |
| **کمیونٹی** | [Azure Discord](https://aka.ms/foundry/discord) | آج ہی شامل ہوں! |

### آگے آزمانے کے لیے تجویز کردہ ٹیمپلیٹس

1. **[AI چیٹ کے ساتھ شروعات کریں](https://github.com/Azure-Samples/get-started-with-ai-chat)** - اپنے ڈیٹا کے ساتھ بنیادی چیٹ
2. **[Azure Search OpenAI ڈیمو](https://github.com/Azure-Samples/azure-search-openai-demo)** - جدید RAG پیٹرنز
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - انٹرپرائز ریٹیل کے منظرنامے

---

## 4. ورکشاپ چیلنج

اپنی مہارتیں آزمانے کے لیے تیار ہیں؟ یہ چیلنجز آزمائیں:

| چیلنج | تفصیل | مشکل |
|:---|:---|:---|
| **1. ملٹی ایجنٹ منظرنامہ** | کسی مختلف صنعت (مثلاً صحت کی دیکھ بھال، مالیات) کے لیے تعینات کریں اور حسبِ ضرورت بنائیں | ⭐⭐ |
| **2. حسبِ ضرورت نالج بیس** | اپنی ڈیٹا فائلیں شامل کریں اور حسبِ ضرورت سرچ انڈیکس بنائیں | ⭐⭐⭐ |
| **3. پروڈکشن تعیناتی** | `azd pipeline config` استعمال کرتے ہوئے GitHub Actions کے ساتھ CI/CD ترتیب دیں | ⭐⭐⭐⭐ |

---

## 5. اپنی رائے شیئر کریں

آپ کی رائے اس ورکشاپ کو بہتر بنانے میں ہماری مدد کرتی ہے!

- **GitHub Issues**: [رائے پوسٹ کریں](https://github.com/microsoft/azd-for-beginners/issues) - `Workshop` ٹیگ کریں
- **Discord**: [Microsoft Foundry Discord](https://aka.ms/foundry/discord) میں شامل ہوں - `#get-help` میں پوسٹ کریں
- **تعاون**: پل ریکویسٹ جمع کروا کر ورکشاپ کو بہتر بنانے میں مدد کریں!

---

## شکریہ! 🎉

AZD for AI Developers ورکشاپ مکمل کرنے کا شکریہ۔ ہمیں امید ہے کہ اس تجربے نے آپ کو Azure پر AI ایپلیکیشنز بنانے اور تعینات کرنے کے لیے درکار مہارتوں اور اعتماد سے لیس کیا ہے۔

**بنانا جاری رکھیں، سیکھنا جاری رکھیں، اور Azure AI ڈویلپر کمیونٹی میں خوش آمدید!**

---

| | |
|:---|:---|
| **📚 کورس کا مرکزی صفحہ** | [ابتدائی افراد کے لیے AZD](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 دستاویزات** | [Azure Developer CLI دستاویزات](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ AI ٹیمپلیٹس** | [Microsoft Foundry ٹیمپلیٹس](https://ai.azure.com/templates) |
| **💬 کمیونٹی** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->