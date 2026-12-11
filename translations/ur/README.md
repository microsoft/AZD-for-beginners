# ابتدائی افراد کے لیے AZD: سیکھنے کا ایک منظم سفر

![AZD-for-beginners](../../translated_images/ur/azdbeginners.5527441dd9f74068.webp) 

[![GitHub کے نگران](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub فورکس](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub اسٹارز](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### خودکار تراجم (ہمیشہ تازہ ترین)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[عربی](../ar/README.md) | [بنگالی](../bn/README.md) | [بلغاریائی](../bg/README.md) | [برمی (میانمار)](../my/README.md) | [چینی (آسان)](../zh-CN/README.md) | [چینی (روایتی، ہانگ کانگ)](../zh-HK/README.md) | [چینی (روایتی، مکاؤ)](../zh-MO/README.md) | [چینی (روایتی، تائیوان)](../zh-TW/README.md) | [کروشین](../hr/README.md) | [چیک](../cs/README.md) | [ڈینش](../da/README.md) | [ڈچ](../nl/README.md) | [اسٹونین](../et/README.md) | [فنش](../fi/README.md) | [فرانسیسی](../fr/README.md) | [جرمن](../de/README.md) | [یونانی](../el/README.md) | [عبرانی](../he/README.md) | [ہندی](../hi/README.md) | [ہنگریائی](../hu/README.md) | [انڈونیشیائی](../id/README.md) | [اطالوی](../it/README.md) | [جاپانی](../ja/README.md) | [کنڑ](../kn/README.md) | [خمیر](../km/README.md) | [کوریائی](../ko/README.md) | [لتھوانیائی](../lt/README.md) | [ملائی](../ms/README.md) | [ملیالم](../ml/README.md) | [مراٹھی](../mr/README.md) | [نیپالی](../ne/README.md) | [نائجیرین پجن](../pcm/README.md) | [ناروے کی زبان](../no/README.md) | [فارسی (فارسی)](../fa/README.md) | [پولش](../pl/README.md) | [پرتگالی (برازیل)](../pt-BR/README.md) | [پرتگالی (پرتگال)](../pt-PT/README.md) | [پنجابی (گرمکھی)](../pa/README.md) | [رومانیائی](../ro/README.md) | [روسی](../ru/README.md) | [سربیائی (سیریلک)](../sr/README.md) | [سلوواک](../sk/README.md) | [سلووینیائی](../sl/README.md) | [ہسپانوی](../es/README.md) | [سواحلی](../sw/README.md) | [سویڈش](../sv/README.md) | [تاگالوگ (فلپائنی)](../tl/README.md) | [تمل](../ta/README.md) | [تیلگو](../te/README.md) | [تھائی](../th/README.md) | [ترکی](../tr/README.md) | [یوکرینی](../uk/README.md) | [اردو](./README.md) | [ویتنامی](../vi/README.md)

> **مقامی طور پر کلون کرنا چاہتے ہیں?**
>
> اس ریپوزٹری میں 50 سے زیادہ زبانوں کے تراجم شامل ہیں، جن کی وجہ سے ڈاؤن لوڈ کا سائز کافی بڑھ جاتا ہے۔ تراجم کے بغیر کلون کرنے کے لیے sparse checkout استعمال کریں:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> اس طرح آپ کو کورس مکمل کرنے کے لیے درکار سب کچھ بہت تیزی سے ڈاؤن لوڈ ہو جائے گا۔
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 آج azd میں نیا کیا ہے

> 📌 **Foundry GA اپ ڈیٹ (2026-11-09):** اب **`microsoft.foundry` 1.0 بنڈل عمومی طور پر دستیاب ہے**, جس کا اعلان [5 نومبر 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)کو کیا گیا۔ استعمال کریں **`azd >= 1.37.0`** اور اسے انسٹال کرنے کے لیے چلائیں `azd ext install microsoft.foundry`۔ سیٹ اپ، مقامی ٹیسٹنگ اور ڈپلائمنٹ کے لیے [ہوسٹڈ ایجنٹ کی مرحلہ وار رہنمائی](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) دیکھیں۔ یہ اپ ڈیٹ شائع شدہ رہنمائی پر مبنی ہے، کسی فعال Azure ڈپلائمنٹ پر نہیں؛ بنڈل کی عمومی دستیابی کا مطلب یہ نہیں کہ ہر اختیاری فیچر، ایکسٹینشن یا SDK بھی عمومی طور پر دستیاب ہے۔

Azure Developer CLI، معاون ہوسٹس، ٹیمپلیٹس اور ایکسٹینشنز کے ذریعے ویب ایپس، APIs اور AI ایجنٹس سمیت کئی قسم کی ایپلیکیشنز کو سپورٹ کرتا ہے۔

آپ کے لیے اس کا مطلب یہ ہے:

- **Foundry ڈیولپمنٹ کے لیے ایک GA بنڈل.** `microsoft.foundry` سات بنیادی ایکسٹینشنز انسٹال کرتا ہے، جن میں agents، projects اور Agent Inspector شامل ہیں۔ ایجنٹ کا کوڈ اور ڈپلائمنٹ کی ترتیبات ایک ساتھ رہتی ہیں: `azure.yaml`.
- **پہلے مقامی طور پر ٹیسٹ کریں، پھر اپنا کوڈ ڈپلائے کریں.** مقامی درخواستوں اور جوابات کا معائنہ کرنے کے لیے استعمال کریں `azd ai agent init --deploy-mode code`, `azd provision`اور `azd ai agent run` ۔ پھر استعمال کریں `azd deploy` تاکہ مقامی کنٹینر بلڈ کے بغیر Foundry میں ریموٹ بلڈ ہو سکے۔
- **معیار کو الگ سے جانچیں.** انسٹال کریں **`azure.ai.evaluations`** ان کے لیے: `azd ai eval generate`, `init`اور `run start`؛ یہ بنڈل میں شامل نہیں ہے۔ جائزہ شدہ ڈیٹا سیٹس اور روبریکس اپنے کوڈ کے ساتھ رکھیں۔ پرانے پروجیکٹس کے لیے اس رہنمائی پر عمل کریں: [جانچ اور اصلاح کی مائیگریشن گائیڈ](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **CI میں کنفیگریشن دوبارہ استعمال کریں/CD.** کامیاب تکمیل کے بعد: `azd up`، ایک پائپ لائن ترتیب دیں، استعمال کرتے ہوئے `azd pipeline config`۔ رنر پر بنڈل انسٹال کریں اور تیار کردہ توثیق اور ماحول کی ترتیبات محفوظ رکھیں۔
- **روزمرہ کے بنیادی کام مزید آسان.** حالیہ ریلیزز میں `azd init` کو idempotent بنایا گیا (دوبارہ چلانا محفوظ ہے)، جبکہ `azd auth login` کو پرانے ٹوکن خودکار طور پر صاف کرنے کے قابل بنایا گیا، اور شامل کیا گیا ایک آسان `azd tool` پہلی بار کے سیٹ اپ کا اشارہ۔
- **بنیادی ورک فلو تبدیل نہیں ہوا.** چاہے آپ todo ایپ، مائیکروسروس یا متعدد ایجنٹس پر مشتمل AI حل ڈپلائے کر رہے ہوں، کمانڈز ایک ہی ہیں۔

> **Aspire صارفین کے لیے نوٹ:** Microsoft اب اس پروڈکٹ کو صرف **Aspire** (پہلے ".NET Aspire")کہتا ہے۔ azd کی Aspire سپورٹ میں کوئی تبدیلی نہیں ہوئی، صرف نام بدلا ہے۔

اگر آپ پہلے azd استعمال کر چکے ہیں تو AI سپورٹ اسی کی ایک فطری توسیع ہے، نہ کہ کوئی الگ ٹول یا اعلیٰ درجے کا الگ راستہ۔ اگر آپ نئے ہیں تو آپ ایک ہی ورک فلو سیکھیں گے جو ہر کام کے لیے مفید ہے۔

---

## 🚀 Azure Developer CLI کیا ہے (azd)?

**Azure Developer CLI (azd)** ڈیولپرز کے لیے موزوں ایک کمانڈ لائن ٹول ہے جو Azure پر ایپلیکیشنز ڈپلائے کرنا آسان بناتا ہے۔ درجنوں Azure وسائل کو خود بنانے اور آپس میں جوڑنے کے بجائے، آپ ایک ہی کمانڈ سے مکمل ایپلیکیشنز ڈپلائے کر سکتے ہیں۔

### جادو `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

ٹیمپلیٹ ایپلیکیشن اور انفراسٹرکچر کی کنفیگریشن فراہم کرتا ہے۔ کامیاب ڈپلائمنٹ کے لیے اب بھی معاون سروسز/ماڈلز، کافی کوٹا اور اجازتیں، درست ان پٹس، اور ڈپلائے کی گئی ایپلیکیشن کی تصدیق درکار ہے۔ `azd up` خود بخود کسی ٹیمپلیٹ کو محفوظ، ضوابط کے مطابق یا پروڈکشن کے لیے تیار نہیں بناتا۔

---

## ❓ Azure Developer CLI اور Azure CLI میں کیا فرق ہے؟

یہ ابتدائی افراد کا سب سے عام سوال ہے۔ اس کا سادہ جواب یہ ہے:

| خصوصیت | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **مقصد** | انفرادی Azure وسائل کا انتظام | مکمل ایپلیکیشنز ڈپلائے کرنا |
| **نقطۂ نظر** | انفراسٹرکچر پر مرکوز | ایپلیکیشن پر مرکوز |
| **مثال** | `az webapp create --name myapp...` | `azd up` |
| **سیکھنے کی دشواری** | Azure سروسز کا علم ضروری ہے | صرف اپنی ایپ جاننا کافی ہے |
| **بہترین استعمال** | DevOps، انفراسٹرکچر | ڈیولپرز، پروٹوٹائپنگ |

### ایک سادہ مثال

- **Azure CLI** ایسا ہے جیسے گھر بنانے کے تمام اوزار آپ کے پاس ہوں، مثلاً ہتھوڑے، آرے اور کیلیں۔ آپ کچھ بھی بنا سکتے ہیں، مگر آپ کو تعمیر کا علم ہونا چاہیے۔
- **Azure Developer CLI** ایسا ہے جیسے آپ کسی ٹھیکیدار کی خدمات حاصل کریں: آپ اپنی ضرورت بتاتے ہیں اور وہ تعمیر کا کام سنبھالتا ہے۔

### کسے کب استعمال کریں

| صورت حال | یہ استعمال کریں |
|----------|----------|
| "میں اپنی ویب ایپ جلدی ڈپلائے کرنا چاہتا ہوں" | `azd up` |
| "مجھے صرف ایک اسٹوریج اکاؤنٹ بنانا ہے" | `az storage account create` |
| "میں ایک مکمل AI ایپلیکیشن بنا رہا ہوں" | `azd init --template azure-search-openai-demo` |
| "مجھے Azure کے ایک مخصوص وسیلے کی ڈیبگنگ کرنی ہے" | `az resource show` |
| "میں اپنے ترتیب دیے گئے پروڈکشن ماحول میں ڈپلائے کرنا چاہتا ہوں" | اس سے پہلے کنفیگریشن، رسائی، لاگت اور آپریشنل تقاضوں کا جائزہ لیں: `azd up --environment production` |

### یہ مل کر کام کرتے ہیں!

AZD اور Azure CLI کی توثیق اور کنفیگریشن الگ الگ ہیں۔ استعمال کریں `azd auth login` AZD کے لیے، اور `az login` جب کسی hook یا تشخیصی کمانڈ کو واضح طور پر Azure CLI درکار ہو۔ آپ دونوں استعمال کر سکتے ہیں:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Awesome AZD میں ٹیمپلیٹس تلاش کریں

شروع سے کام شروع نہ کریں! **Awesome AZD** ڈپلائے کرنے کے لیے تیار ٹیمپلیٹس کا کمیونٹی مجموعہ ہے:

| وسیلہ | تفصیل |
|----------|-------------|
| 🔗 [**Awesome AZD گیلری**](https://azure.github.io/awesome-azd/) | ایک کلک سے ڈپلائے ہونے والے 200 سے زیادہ ٹیمپلیٹس دیکھیں |
| 🔗 [**ٹیمپلیٹ جمع کروائیں**](https://github.com/Azure/awesome-azd/issues) | اپنا ٹیمپلیٹ کمیونٹی کو فراہم کریں |
| 🔗 [**GitHub ریپوزٹری**](https://github.com/Azure/awesome-azd) | اسٹار دیں اور سورس کو دریافت کریں |

### Awesome AZD کے مقبول AI ٹیمپلیٹس

ایک ٹیمپلیٹ اس کی اپنی خالی ڈائریکٹری میں منتخب کریں؛ نیچے دی گئی کمانڈز متبادل ہیں۔ آخر میں موجود `.` اس ڈائریکٹری کو ابتدائی حالت میں لاتا ہے۔

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 3 مراحل میں آغاز کریں

شروع کرنے سے پہلے یقینی بنائیں کہ آپ کی مشین مطلوبہ ٹیمپلیٹ ڈپلائے کرنے کے لیے تیار ہے:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

اگر کوئی مطلوبہ جانچ ناکام ہو تو پہلے اسے درست کریں، پھر فوری آغاز جاری رکھیں۔

### مرحلہ 1: AZD انسٹال کریں (2 منٹ)

**Windows:**
```powershell
winget install microsoft.azd
```

**macOS:**
```bash
brew tap azure/azd && brew install azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

### مرحلہ 2: AZD کے لیے توثیق کریں

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

اگر آپ کو یقین نہیں کہ آپ کو کون سا طریقہ چاہیے تو مکمل سیٹ اپ کے لیے اس رہنمائی پر عمل کریں: [انسٹالیشن اور سیٹ اپ](docs/chapter-01-foundation/installation.md#authentication-setup).

### مرحلہ 3: اپنی پہلی ایپ ڈپلائے کریں

```bash
# Initialize from a template
azd init --template todo-nodejs-mongo .

# Deploy to Azure (creates everything!)
azd up
```

**🎉 بس ہو گیا!** آپ کی ایپ اب Azure پر فعال ہے۔

### صفائی کریں (بھولیں نہیں!)

```bash
# Remove all resources when done experimenting
azd down --force --purge
```

---

## 📚 یہ کورس کیسے استعمال کریں

یہ کورس **بتدریج سیکھنے** کے لیے بنایا گیا ہے؛ جہاں سے آپ آسانی محسوس کریں وہاں سے شروع کریں اور آگے بڑھتے جائیں:

| آپ کا تجربہ | یہاں سے شروع کریں |
|-----------------|------------|
| **Azure میں بالکل نئے ہیں** | [باب 1: بنیاد](#-chapter-1-foundation--quick-start) |
| **Azure جانتے ہیں، AZD میں نئے ہیں** | [باب 1: بنیاد](#-chapter-1-foundation--quick-start) |
| **AI ایپس ڈپلائے کرنا چاہتے ہیں** | [باب 2: AI کو ترجیح دینے والی ڈیولپمنٹ](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **عملی مشق چاہتے ہیں** | [🎓 انٹرایکٹو ورکشاپ](workshop/README.md) - 3 سے 4 گھنٹے کی رہنمائی کے ساتھ لیب |
| **پروڈکشن پیٹرنز درکار ہیں** | [باب 8: پروڈکشن اور انٹرپرائز](#-chapter-8-production--enterprise-patterns) |

### فوری سیٹ اپ

1. **اس ریپوزٹری کو فورک کریں**: [![GitHub فورکس](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **اسے کلون کریں**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **مدد حاصل کریں**: [Azure Discord کمیونٹی](https://discord.com/invite/ByRwuEEgH4)

> **مقامی طور پر کلون کرنا چاہتے ہیں?**

> اس ریپوزٹری میں 50+ زبانوں کے تراجم شامل ہیں، جس سے ڈاؤن لوڈ کا حجم نمایاں طور پر بڑھ جاتا ہے۔ تراجم کے بغیر کلون کرنے کے لیے sparse checkout استعمال کریں:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> اس سے آپ کو کورس مکمل کرنے کے لیے درکار تمام چیزیں بہت تیز ڈاؤن لوڈ کے ساتھ مل جائیں گی۔


## کورس کا جائزہ

بتدریج سیکھنے کے لیے تیار کردہ منظم ابواب کے ذریعے Azure Developer CLI (azd) میں مہارت حاصل کریں۔ **Microsoft Foundry کے انضمام کے ساتھ AI ایپلیکیشنز کی تعیناتی پر خصوصی توجہ۔**

### جدید ڈویلپرز کے لیے یہ کورس کیوں ضروری ہے

AI ورک لوڈز کی تعیناتی کرنے والے ڈویلپرز کو عموماً درج ذیل امور میں رہنمائی درکار ہوتی ہے:
- پیچیدہ ملٹی سروس AI آرکیٹیکچرز
- پروڈکشن میں AI کی تعیناتی کے بہترین طریقے  
- Azure AI سروس کا انضمام اور کنفیگریشن
- AI ورک لوڈز کے لیے لاگت کی اصلاح
- AI سے متعلقہ تعیناتی کے مسائل کا ازالہ

### سیکھنے کے مقاصد

اس منظم کورس کو مکمل کرنے کے بعد، آپ:
- **AZD کی بنیادی باتوں میں مہارت حاصل کریں گے**: بنیادی تصورات، انسٹالیشن، اور کنفیگریشن
- **AI ایپلیکیشنز تعینات کریں گے**: Microsoft Foundry سروسز کے ساتھ AZD استعمال کریں
- **Infrastructure as Code نافذ کریں گے**: Bicep ٹیمپلیٹس کے ساتھ Azure وسائل کا انتظام کریں
- **تعیناتیوں کا ازالہ کریں گے**: عام مسائل حل کریں اور خرابیوں کی ڈیبگنگ کریں
- **پروڈکشن کے لیے اصلاح کریں گے**: سیکیورٹی، اسکیلنگ، مانیٹرنگ، اور لاگت کا انتظام
- **ملٹی ایجنٹ حل تیار کریں گے**: پیچیدہ AI آرکیٹیکچرز تعینات کریں

## شروع کرنے سے پہلے: اکاؤنٹس، رسائی، اور مفروضے

باب 1 شروع کرنے سے پہلے، یقینی بنائیں کہ درج ذیل چیزیں موجود ہیں۔ اس گائیڈ میں انسٹالیشن کے بعد کے مراحل فرض کرتے ہیں کہ یہ بنیادی انتظامات پہلے ہی مکمل ہیں۔

- **Azure سبسکرپشن**: آپ کام کی موجودہ سبسکرپشن یا اپنا اکاؤنٹ استعمال کر سکتے ہیں، یا آغاز کے لیے [مفت ٹرائل](https://aka.ms/azurefreetrial) بنا سکتے ہیں۔
- **Azure وسائل بنانے کی اجازت**: زیادہ تر مشقوں کے لیے، ہدف سبسکرپشن یا ریسورس گروپ پر کم از کم **Contributor** رسائی ہونی چاہیے۔ بعض ابواب میں یہ فرض بھی کیا جا سکتا ہے کہ آپ ریسورس گروپس، مینیجڈ شناختیں، اور RBAC اسائنمنٹس بنا سکتے ہیں۔
- [**GitHub اکاؤنٹ**](https://github.com): یہ ریپوزٹری کو فورک کرنے، اپنی تبدیلیوں کا سراغ رکھنے، اور ورکشاپ کے لیے GitHub Codespaces استعمال کرنے میں مفید ہے۔
- **ٹیمپلیٹ رن ٹائم کے تقاضے**: بعض ٹیمپلیٹس کے لیے Node.js، Python، Java، یا Docker جیسے مقامی ٹولز درکار ہوتے ہیں۔ شروع کرنے سے پہلے سیٹ اپ ویلیڈیٹر چلائیں تاکہ گمشدہ ٹولز کا بروقت پتا چل جائے۔
- **ٹرمینل سے بنیادی واقفیت**: آپ کو ماہر ہونے کی ضرورت نہیں، لیکن آپ کو `git clone`، `azd auth login`، اور `azd up` جیسی کمانڈز چلانے میں سہولت ہونی چاہیے۔

> **کیا آپ انٹرپرائز سبسکرپشن استعمال کر رہے ہیں؟**
> اگر آپ کے Azure ماحول کا انتظام کسی ایڈمنسٹریٹر کے پاس ہے، تو پہلے سے تصدیق کر لیں کہ آپ اپنی مطلوبہ سبسکرپشن یا ریسورس گروپ میں وسائل تعینات کر سکتے ہیں۔ اگر نہیں، تو شروع کرنے سے پہلے سینڈ باکس سبسکرپشن یا Contributor رسائی کی درخواست کریں۔

> **Azure میں نئے ہیں؟**
> اپنے Azure ٹرائل یا ادائیگی کے مطابق استعمال ہونے والی سبسکرپشن کے ساتھ https://aka.ms/azurefreetrial سے آغاز کریں، تاکہ آپ کرایہ دار کی سطح کی منظوریوں کا انتظار کیے بغیر مشقیں شروع سے آخر تک مکمل کر سکیں۔

## 🗺️ کورس کا نقشہ: ابواب کے لحاظ سے فوری نیویگیشن

ہر باب کے لیے ایک مخصوص README موجود ہے جس میں سیکھنے کے مقاصد، فوری آغاز، اور مشقیں شامل ہیں:

| باب | موضوع | اسباق | دورانیہ | پیچیدگی |
|---------|-------|---------|----------|------------|
| **[باب 1: بنیاد](docs/chapter-01-foundation/README.md)** | آغاز | [AZD کی بنیادی باتیں](docs/chapter-01-foundation/azd-basics.md) &#124; [انسٹالیشن](docs/chapter-01-foundation/installation.md) &#124; [پہلا پروجیکٹ](docs/chapter-01-foundation/first-project.md) | 30-45 منٹ | ⭐ |
| **[باب 2: AI ڈیولپمنٹ](docs/chapter-02-ai-development/README.md)** | AI-مرکوز ایپس | [Foundry انضمام](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI ایجنٹس](docs/chapter-02-ai-development/agents.md) &#124; [ماڈل کی تعیناتی](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [ورکشاپ](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1-2 گھنٹے | ⭐⭐ |
| **[باب 3: کنفیگریشن](docs/chapter-03-configuration/README.md)** | تصدیق اور سیکیورٹی | [کنفیگریشن](docs/chapter-03-configuration/configuration.md) &#124; [تصدیق اور سیکیورٹی](docs/chapter-03-configuration/authsecurity.md) | 45-60 منٹ | ⭐⭐ |
| **[باب 4: انفراسٹرکچر](docs/chapter-04-infrastructure/README.md)** | IaC اور تعیناتی | [تعیناتی گائیڈ](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [فراہمی](docs/chapter-04-infrastructure/provisioning.md) | 1-1.5 گھنٹے | ⭐⭐⭐ |
| **[باب 5: ملٹی ایجنٹ](docs/chapter-05-multi-agent/README.md)** | AI ایجنٹ کے حل | [ریٹیل منظرنامہ](examples/retail-scenario.md) &#124; [ہم آہنگی کے پیٹرنز](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2-3 گھنٹے | ⭐⭐⭐⭐ |
| **[باب 6: تعیناتی سے پہلے](docs/chapter-06-pre-deployment/README.md)** | منصوبہ بندی اور توثیق | [پری فلائٹ چیکس](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [صلاحیت کی منصوبہ بندی](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU کا انتخاب](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 گھنٹہ | ⭐⭐ |
| **[باب 7: مسائل کا ازالہ](docs/chapter-07-troubleshooting/README.md)** | ڈیبگ اور اصلاح | [عام مسائل](docs/chapter-07-troubleshooting/common-issues.md) &#124; [ڈیبگنگ](docs/chapter-07-troubleshooting/debugging.md) &#124; [AI کے مسائل](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1-1.5 گھنٹے | ⭐⭐ |
| **[باب 8: پروڈکشن](docs/chapter-08-production/README.md)** | انٹرپرائز پیٹرنز | [پروڈکشن کے طریقے](docs/chapter-08-production/production-ai-practices.md) | 2-3 گھنٹے | ⭐⭐⭐⭐ |
| **[🎓 ورکشاپ](workshop/README.md)** | عملی لیب | [تعارف](workshop/docs/instructions/0-Introduction.md) &#124; [انتخاب](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [توثیق](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [ساخت کا تجزیہ](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [کنفیگریشن](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [حسبِ ضرورت تبدیلی](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [صفائی](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [اختتام](workshop/docs/instructions/7-Wrap-up.md) | 3-4 گھنٹے | ⭐⭐ |

**کورس کا کل دورانیہ:** ~10-14 گھنٹے | **مہارت میں پیش رفت:** مبتدی → پروڈکشن کے لیے تیار

---

## 📚 سیکھنے کے ابواب

*اپنے تجربے کی سطح اور اہداف کے مطابق سیکھنے کا راستہ منتخب کریں*

### 🚀 باب 1: بنیاد اور فوری آغاز
**پیشگی تقاضے**: Azure سبسکرپشن، کمانڈ لائن کا بنیادی علم  
**دورانیہ**: 30-45 منٹ  
**پیچیدگی**: ⭐

#### آپ کیا سیکھیں گے
- Azure Developer CLI کی بنیادی باتیں سمجھنا
- اپنے پلیٹ فارم پر AZD انسٹال کرنا
- اپنی پہلی کامیاب تعیناتی

#### سیکھنے کے وسائل
- **🎯 یہاں سے شروع کریں**: [Azure Developer CLI کیا ہے؟](#-what-is-azure-developer-cli-azd)
- **📖 نظریہ**: [AZD کی بنیادی باتیں](docs/chapter-01-foundation/azd-basics.md) - بنیادی تصورات اور اصطلاحات
- **⚙️ سیٹ اپ**: [انسٹالیشن اور سیٹ اپ](docs/chapter-01-foundation/installation.md) - پلیٹ فارم کے لحاظ سے رہنما
- **🛠️ عملی مشق**: [آپ کا پہلا پروجیکٹ](docs/chapter-01-foundation/first-project.md) - مرحلہ وار ٹیوٹوریل
- **📋 فوری حوالہ**: [کمانڈ چیٹ شیٹ](resources/cheat-sheet.md)

#### عملی مشقیں
```bash
# Quick installation check
azd version

# Deploy your first application
azd init --template todo-nodejs-mongo .
azd up
```

**💡 باب کا نتیجہ**: AZD استعمال کرتے ہوئے Azure پر ایک سادہ ویب ایپلیکیشن کامیابی سے تعینات کریں

**✅ کامیابی کی توثیق:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd init --template todo-nodejs-mongo  # Initializes project
azd up                  # Deploys to Azure
azd show                # Displays running app URL
# Application opens in browser and works
azd down --force --purge  # Cleans up resources
```

**📊 درکار وقت:** 30-45 منٹ  
**📈 اس کے بعد مہارت کی سطح:** بنیادی ایپلیکیشنز آزادانہ طور پر تعینات کر سکتے ہیں

---

### 🤖 باب 2: AI-مرکوز ڈیولپمنٹ (AI ڈویلپرز کے لیے تجویز کردہ)
**پیشگی تقاضے**: باب 1 مکمل ہو  
**دورانیہ**: 1-2 گھنٹے  
**پیچیدگی**: ⭐⭐

#### آپ کیا سیکھیں گے
- AZD کے ساتھ Microsoft Foundry کا انضمام
- AI سے تقویت یافتہ ایپلیکیشنز تعینات کرنا
- AI سروس کی کنفیگریشنز سمجھنا

#### سیکھنے کے وسائل
- **🎯 یہاں سے شروع کریں**: [Microsoft Foundry کا انضمام](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI ایجنٹس**: [AI ایجنٹس گائیڈ](docs/chapter-02-ai-development/agents.md) - AZD کے ساتھ ذہین ایجنٹس تعینات کریں
- **📖 پیٹرنز**: [AI ماڈل کی تعیناتی](docs/chapter-02-ai-development/ai-model-deployment.md) - AI ماڈلز تعینات اور منظم کریں
- **🛠️ ورکشاپ**: [AI ورکشاپ لیب](docs/chapter-02-ai-development/ai-workshop-lab.md) - اپنے AI حل AZD کے لیے تیار کریں
- **🎥 انٹرایکٹو گائیڈ**: [ورکشاپ کا مواد](workshop/README.md) - MkDocs * DevContainer ماحول کے ساتھ براؤزر پر مبنی سیکھنے کا عمل
- **📋 ٹیمپلیٹس**: [Microsoft Foundry ٹیمپلیٹس](#featured-microsoft-foundry-templates)
- **📝 مثالیں**: [AZD تعیناتی کی مثالیں](examples/README.md)

#### عملی مشقیں
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 باب کا نتیجہ**: RAG صلاحیتوں والی AI سے تقویت یافتہ چیٹ ایپلیکیشن تعینات اور کنفیگر کریں

**✅ کامیابی کی توثیق:**
```bash
# After Chapter 2, you should be able to:
azd init --template azure-search-openai-demo .
azd up
# Test the AI chat interface
# Ask questions and get AI-powered responses with sources
# Verify search integration works
azd monitor  # Check Application Insights shows telemetry
azd down --force --purge
```

**📊 درکار وقت:** 1-2 گھنٹے  
**📈 اس کے بعد مہارت کی سطح:** AI لرننگ ایپلیکیشنز تعینات کر سکتے ہیں اور پروڈکشن کے لیے تیاری کی اضافی ضروریات کی شناخت کر سکتے ہیں
**💰 لاگت سے آگاہی:** $80-150/ماہ ڈیولپمنٹ کے اخراجات اور $300-3500/ماہ پروڈکشن کے اخراجات سمجھیں

#### 💰 AI تعیناتیوں کے لیے لاگت کے پہلو

**ڈیولپمنٹ ماحول (تخمینہ $80-150/ماہ):**
- Microsoft Foundry ماڈلز (استعمال کے مطابق ادائیگی): $0-50/ماہ (ٹوکن کے استعمال کی بنیاد پر)
- AI Search (بنیادی درجۂ): $75/ماہ
- Container Apps (استعمال کے مطابق): $0-20/ماہ
- اسٹوریج (معیاری): $1-5/ماہ

**پروڈکشن ماحول (تخمینہ $300-3,500+/ماہ):**
- Microsoft Foundry ماڈلز (مستقل کارکردگی کے لیے PTU): $3,000+/ماہ یا زیادہ حجم پر استعمال کے مطابق ادائیگی
- AI Search (معیاری درجۂ): $250/ماہ
- Container Apps (مخصوص): $50-100/ماہ
- Application Insights: $5-50/ماہ
- اسٹوریج (پریمیم): $10-50/ماہ

**💡 لاگت کو بہتر بنانے کے مشورے:**
- ماڈل اِنفرنس کی قیمتوں اور اکاؤنٹ سے مخصوص کریڈٹس دیکھیں؛ Azure OpenAI میں ہر ایک کے لیے 50,000 ٹوکن کی ماہانہ مفت حد شامل نہیں ہے
- جب وسائل کی ضرورت نہ رہے تو منتخب ماحول کا جائزہ لینے کے بعد انہیں حذف کرنے کے لیے `azd down` چلائیں
- استعمال پر مبنی بلنگ سے شروع کریں، PTU پر صرف پروڈکشن کے لیے اپ گریڈ کریں
- منصوبہ بند انفراسٹرکچر کا معائنہ کرنے کے لیے `azd provision --preview` استعمال کریں، پھر Azure Pricing Calculator سے نتیجے میں آنے والے وسائل کی قیمت معلوم کریں
- خودکار اسکیلنگ فعال کریں: صرف حقیقی استعمال کی ادائیگی کریں

**لاگت کی نگرانی:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ باب 3: کنفیگریشن اور تصدیق
**پیشگی تقاضے**: باب 1 مکمل ہو  
**دورانیہ**: 45-60 منٹ  
**پیچیدگی**: ⭐⭐

#### آپ کیا سیکھیں گے
- ماحول کی کنفیگریشن اور انتظام
- تصدیق اور سیکیورٹی کے بہترین طریقے
- وسائل کے نام رکھنا اور ان کی تنظیم

#### سیکھنے کے وسائل
- **📖 کنفیگریشن**: [کنفیگریشن گائیڈ](docs/chapter-03-configuration/configuration.md) - ماحول کا سیٹ اپ
- **🔐 سیکیورٹی**: [تصدیق کے پیٹرنز اور مینیجڈ شناخت](docs/chapter-03-configuration/authsecurity.md) - تصدیق کے پیٹرنز
- **📝 مثالیں**: [ڈیٹابیس ایپ کی مثال](examples/database-app/README.md) - AZD ڈیٹابیس کی مثالیں

#### عملی مشقیں
- متعدد ماحول (dev، staging، prod) کنفیگر کریں
- مینیجڈ شناخت کے ذریعے تصدیق سیٹ اپ کریں
- ماحول کے لحاظ سے مخصوص کنفیگریشنز نافذ کریں

**💡 باب کا نتیجہ**: مناسب تصدیق اور سیکیورٹی کے ساتھ متعدد ماحول کا انتظام کریں

---

### 🏗️ باب 4: Infrastructure as Code اور تعیناتی
**پیشگی تقاضے**: ابواب 1-3 مکمل ہوں  
**دورانیہ**: 1-1.5 گھنٹے  
**پیچیدگی**: ⭐⭐⭐

#### آپ کیا سیکھیں گے
- جدید تعیناتی کے پیٹرنز
- Bicep کے ساتھ Infrastructure as Code
- وسائل کی فراہمی کی حکمتِ عملیاں

#### سیکھنے کے وسائل
- **📖 تعیناتی**: [تعیناتی گائیڈ](docs/chapter-04-infrastructure/deployment-guide.md) - مکمل ورک فلو
- **🏗️ فراہمی**: [وسائل کی فراہمی](docs/chapter-04-infrastructure/provisioning.md) - Azure وسائل کا انتظام
- **📝 مثالیں**: [Container App کی مثال](../../examples/container-app) - کنٹینرائزڈ تعیناتیاں

#### عملی مشقیں
- حسبِ ضرورت Bicep ٹیمپلیٹس بنائیں
- ملٹی سروس ایپلیکیشنز تعینات کریں
- بلیو-گرین تعیناتی کی حکمتِ عملیاں نافذ کریں

**💡 باب کا نتیجہ**: حسبِ ضرورت انفراسٹرکچر ٹیمپلیٹس استعمال کرتے ہوئے پیچیدہ ملٹی سروس ایپلیکیشنز تعینات کریں

---

### 🎯 باب 5: ملٹی ایجنٹ AI حل (اعلیٰ درجے کا)
**پیشگی تقاضے**: ابواب 1-2 مکمل ہوں  
**دورانیہ**: 2-3 گھنٹے  
**پیچیدگی**: ⭐⭐⭐⭐

#### آپ کیا سیکھیں گے
- ملٹی ایجنٹ آرکیٹیکچر کے پیٹرنز
- ایجنٹ کی آرکیسٹریشن اور ہم آہنگی
- پروڈکشن کے لیے تیار AI تعیناتیاں

#### سیکھنے کے وسائل
- **🤖 نمایاں ڈیزائن**: [ریٹیل ملٹی ایجنٹ حل](examples/retail-scenario.md) - آرکیٹیکچر کا خاکہ، مکمل ایپلیکیشن نہیں
- **🛠️ ARM ٹیمپلیٹس**: [ARM ٹیمپلیٹ پیکیج](../../examples/retail-multiagent-arm-template) - انفراسٹرکچر کا ڈھانچہ؛ ضروری شرائط اور غائب ایپلیکیشن اجزا کا جائزہ لیں
- **📖 آرکیٹیکچر**: [ملٹی ایجنٹ کوآرڈینیشن کے طریقے](docs/chapter-06-pre-deployment/coordination-patterns.md) - طریقے

#### عملی مشقیں
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 باب کا نتیجہ**: ملٹی ایجنٹ ڈیزائن کو سمجھیں اور انفراسٹرکچر کے ڈھانچے سے آگے درکار نفاذ، توثیق اور آپریشنل کام کی شناخت کریں

---

### 🔍 باب 6: تعیناتی سے پہلے توثیق اور منصوبہ بندی
**ضروری شرائط**: باب 4 مکمل کیا ہو  
**دورانیہ**: 1 گھنٹہ  
**پیچیدگی**: ⭐⭐

#### آپ کیا سیکھیں گے
- گنجائش کی منصوبہ بندی اور وسائل کی توثیق
- SKU کے انتخاب کی حکمت عملیاں
- ابتدائی جانچیں اور خودکاری

#### سیکھنے کے وسائل
- **📊 منصوبہ بندی**: [گنجائش کی منصوبہ بندی](docs/chapter-06-pre-deployment/capacity-planning.md) - وسائل کی توثیق
- **💰 انتخاب**: [SKU کا انتخاب](docs/chapter-06-pre-deployment/sku-selection.md) - لاگت کے لحاظ سے مؤثر انتخاب
- **✅ توثیق**: [ابتدائی جانچیں](docs/chapter-06-pre-deployment/preflight-checks.md) - خودکار اسکرپٹس

#### عملی مشقیں
- گنجائش کی توثیق کے اسکرپٹس چلائیں
- لاگت کے لیے SKU کے انتخاب کو بہتر بنائیں
- تعیناتی سے پہلے کی خودکار جانچیں نافذ کریں

**💡 باب کا نتیجہ**: عمل درآمد سے پہلے تعیناتیوں کی توثیق اور بہتری کریں

---

### 🚨 باب 7: مسائل کا ازالہ اور ڈیبگنگ
**ضروری شرائط**: تعیناتی کا کوئی بھی باب مکمل کیا ہو  
**دورانیہ**: 1-1.5 گھنٹے  
**پیچیدگی**: ⭐⭐

#### آپ کیا سیکھیں گے
- ڈیبگنگ کے منظم طریقے
- عام مسائل اور ان کے حل
- AI سے متعلق مسائل کا ازالہ

#### سیکھنے کے وسائل
- **🔧 عام مسائل**: [عام مسائل](docs/chapter-07-troubleshooting/common-issues.md) - اکثر پوچھے جانے والے سوالات اور حل
- **🕵️ ڈیبگنگ**: [ڈیبگنگ گائیڈ](docs/chapter-07-troubleshooting/debugging.md) - مرحلہ وار حکمت عملیاں
- **🤖 AI کے مسائل**: [AI سے متعلق مسائل کا ازالہ](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - AI سروس کے مسائل

#### عملی مشقیں
- تعیناتی کی ناکامیوں کی تشخیص کریں
- توثیق کے مسائل حل کریں
- AI سروس کے کنیکٹیویٹی مسائل ڈیبگ کریں

**💡 باب کا نتیجہ**: تعیناتی کے عام مسائل کی آزادانہ تشخیص اور ان کا حل کریں

---

### 🏢 باب 8: پروڈکشن اور انٹرپرائز کے طریقے
**ضروری شرائط**: ابواب 1-4 مکمل کیے ہوں  
**دورانیہ**: 2-3 گھنٹے  
**پیچیدگی**: ⭐⭐⭐⭐

#### آپ کیا سیکھیں گے
- پروڈکشن تعیناتی کی حکمت عملیاں
- انٹرپرائز سکیورٹی کے طریقے
- نگرانی اور لاگت کی بہتری

#### سیکھنے کے وسائل
- **🏭 پروڈکشن**: [پروڈکشن AI کے بہترین طریقے](docs/chapter-08-production/production-ai-practices.md) - انٹرپرائز کے طریقے
- **📝 مثالیں**: [مائیکرو سروسز کی مثال](../../examples/microservices) - پیچیدہ آرکیٹیکچرز
- **📊 نگرانی**: [Application Insights کا انضمام](docs/chapter-06-pre-deployment/application-insights.md) - نگرانی

#### عملی مشقیں
- انٹرپرائز سکیورٹی کے طریقے نافذ کریں
- جامع نگرانی ترتیب دیں
- مناسب گورننس کے ساتھ پروڈکشن میں تعینات کریں

**💡 باب کا نتیجہ**: پروڈکشن کی مکمل صلاحیتوں کے ساتھ انٹرپرائز کے لیے تیار ایپلیکیشنز تعینات کریں

---

## 🎓 ورکشاپ کا جائزہ: عملی سیکھنے کا تجربہ

> **⚠️ ورکشاپ کی صورت حال: فعال تیاری جاری ہے**  
> ورکشاپ کا مواد فی الحال تیار اور بہتر بنایا جا رہا ہے۔ بنیادی ماڈیولز فعال ہیں، لیکن کچھ اعلیٰ درجے کے حصے نامکمل ہیں۔ ہم تمام مواد مکمل کرنے کے لیے سرگرمی سے کام کر رہے ہیں۔ [پیش رفت دیکھیں →](workshop/README.md)

### انٹرایکٹو ورکشاپ کا مواد
**براؤزر پر مبنی ٹولز اور رہنمائی والی مشقوں کے ساتھ جامع عملی سیکھنا**

ہمارا ورکشاپ کا مواد ایک منظم، انٹرایکٹو سیکھنے کا تجربہ فراہم کرتا ہے جو اوپر دیے گئے باب پر مبنی نصاب کی تکمیل کرتا ہے۔ یہ ورکشاپ اپنی رفتار سے سیکھنے اور انسٹرکٹر کی رہنمائی میں ہونے والے سیشنز، دونوں کے لیے تیار کی گئی ہے۔

#### 🛠️ ورکشاپ کی خصوصیات
- **براؤزر پر مبنی انٹرفیس**: تلاش، نقل کرنے اور تھیم کی خصوصیات والی مکمل MkDocs سے چلنے والی ورکشاپ
- **GitHub Codespaces انضمام**: ایک کلک سے ترقیاتی ماحول کی ترتیب
- **منظم تعلیمی راستہ**: 8 ماڈیولز پر مشتمل رہنمائی والی مشقیں (کل 3-4 گھنٹے)
- **مرحلہ وار طریقۂ کار**: تعارف → انتخاب → توثیق → ساخت کی تفہیم → تشکیل → تخصیص → ختم کرنا → اختتام
- **انٹرایکٹو DevContainer ماحول**: پہلے سے تشکیل شدہ ٹولز اور انحصار

#### 📚 ورکشاپ کے ماڈیولز کی ساخت
ورکشاپ **8 ماڈیولز پر مشتمل مرحلہ وار طریقۂ کار** پر عمل کرتی ہے، جو آپ کو دریافت سے لے کر تعیناتی میں مہارت تک لے جاتا ہے:

| ماڈیول | موضوع | آپ کیا کریں گے | دورانیہ |
|--------|-------|----------------|----------|
| **0. تعارف** | ورکشاپ کا جائزہ | سیکھنے کے مقاصد، ضروری شرائط اور ورکشاپ کی ساخت سمجھیں | 15 منٹ |
| **1. انتخاب** | ٹیمپلیٹ کی دریافت | AZD ٹیمپلیٹس دریافت کریں اور اپنے منظرنامے کے لیے موزوں AI ٹیمپلیٹ منتخب کریں | 20 منٹ |
| **2. توثیق** | تعیناتی اور تصدیق | `azd up` کے ساتھ ٹیمپلیٹ تعینات کریں اور تصدیق کریں کہ انفراسٹرکچر کام کرتا ہے | 30 منٹ |
| **3. ساخت کی تفہیم** | ساخت کو سمجھیں | ٹیمپلیٹ آرکیٹیکچر، Bicep فائلز اور کوڈ کی تنظیم دریافت کرنے کے لیے GitHub Copilot استعمال کریں | 30 منٹ |
| **4. تشکیل** | azure.yaml کی تفصیلی جانچ | `azure.yaml` کی تشکیل، لائف سائیکل ہکس اور ماحول کے متغیرات میں مہارت حاصل کریں | 30 منٹ |
| **5. تخصیص** | اسے اپنی ضرورت کے مطابق بنائیں | AI Search، ٹریسنگ اور جائزہ فعال کریں، اور اپنے منظرنامے کے لیے تخصیص کریں | 45 منٹ |
| **6. ختم کرنا** | صفائی | `azd down --purge` کے ساتھ وسائل کو محفوظ طریقے سے غیر مہیا کریں | 15 منٹ |
| **7. اختتام** | اگلے مراحل | حاصل کردہ کامیابیوں اور اہم تصورات کا جائزہ لیں، اور اپنا سیکھنے کا سفر جاری رکھیں | 15 منٹ |

**ورکشاپ کا بہاؤ:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 ورکشاپ شروع کریں
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 ورکشاپ کے سیکھنے کے نتائج
ورکشاپ مکمل کرنے کے بعد، شرکا یہ کر سکیں گے:
- **پروڈکشن AI ایپلیکیشنز تعینات کریں**: Microsoft Foundry سروسز کے ساتھ AZD استعمال کریں
- **ملٹی ایجنٹ آرکیٹیکچرز میں مہارت حاصل کریں**: مربوط AI ایجنٹ حل نافذ کریں
- **سکیورٹی کے بہترین طریقے نافذ کریں**: توثیق اور رسائی کنٹرول تشکیل دیں
- **پیمانے کے لیے بہتر بنائیں**: لاگت کے لحاظ سے مؤثر اور اعلیٰ کارکردگی والی تعیناتیاں ڈیزائن کریں
- **تعیناتی کے مسائل کا ازالہ کریں**: عام مسائل آزادانہ طور پر حل کریں

#### 📖 ورکشاپ کے وسائل
- **🎥 انٹرایکٹو گائیڈ**: [ورکشاپ کا مواد](workshop/README.md) - براؤزر پر مبنی سیکھنے کا ماحول
- **📋 ماڈیول کے لحاظ سے ہدایات**:
  - [0. تعارف](workshop/docs/instructions/0-Introduction.md) - ورکشاپ کا جائزہ اور مقاصد
  - [1. انتخاب](workshop/docs/instructions/1-Select-AI-Template.md) - AI ٹیمپلیٹس تلاش اور منتخب کریں
  - [2. توثیق](workshop/docs/instructions/2-Validate-AI-Template.md) - ٹیمپلیٹس تعینات اور ان کی تصدیق کریں
  - [3. ساخت کی تفہیم](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - ٹیمپلیٹ آرکیٹیکچر دریافت کریں
  - [4. تشکیل](workshop/docs/instructions/4-Configure-AI-Template.md) - azure.yaml میں مہارت حاصل کریں
  - [5. تخصیص](workshop/docs/instructions/5-Customize-AI-Template.md) - اپنے منظرنامے کے لیے تخصیص کریں
  - [6. ختم کرنا](workshop/docs/instructions/6-Teardown-Infrastructure.md) - وسائل صاف کریں
  - [7. اختتام](workshop/docs/instructions/7-Wrap-up.md) - جائزہ اور اگلے مراحل
- **🛠️ AI ورکشاپ لیب**: [AI ورکشاپ لیب](docs/chapter-02-ai-development/ai-workshop-lab.md) - AI پر مرکوز مشقیں
- **💡 فوری آغاز**: [ورکشاپ کی ترتیب کی گائیڈ](workshop/README.md#browser-based-guide) - ماحول کی تشکیل

**موزوں ہے**: کارپوریٹ تربیت، یونیورسٹی کے کورسز، اپنی رفتار سے سیکھنے اور ڈویلپر بوٹ کیمپس کے لیے۔

---

## 📖 تفصیلی جائزہ: AZD کی صلاحیتیں

بنیادی باتوں سے آگے، AZD پروڈکشن تعیناتیوں کے لیے طاقتور خصوصیات فراہم کرتا ہے:

- **ٹیمپلیٹ پر مبنی تعیناتیاں** - ایپلیکیشن کے عام نمونوں کے لیے پہلے سے تیار ٹیمپلیٹس استعمال کریں
- **کوڈ کے طور پر انفراسٹرکچر** - Bicep یا Terraform استعمال کرتے ہوئے Azure وسائل کا نظم کریں  
- **مربوط ورک فلو** - ایپلیکیشنز کی فراہمی، تعیناتی اور نگرانی بآسانی کریں
- **ڈویلپرز کے لیے موزوں** - ڈویلپر کی پیداواری صلاحیت اور تجربے کے لیے بہتر بنایا گیا

### **AZD + Microsoft Foundry: AI تعیناتیوں کے لیے بہترین**

**AI حل کے لیے AZD کیوں؟** AZD کو درپیش AI ڈویلپرز کے بڑے مسائل حل کرتا ہے:

- **AI کے لیے تیار ٹیمپلیٹس** - Microsoft Foundry Models، Azure AI Services اور ML ورک لوڈز کے لیے پہلے سے تشکیل شدہ ٹیمپلیٹس
- **محفوظ AI تعیناتیاں** - AI سروسز، API کیز اور ماڈل اینڈ پوائنٹس کے لیے شامل شدہ سکیورٹی طریقے  
- **پروڈکشن AI کے طریقے** - قابلِ توسیع اور لاگت کے لحاظ سے مؤثر AI ایپلیکیشن تعیناتیوں کے لیے بہترین طریقے
- **اینڈ ٹو اینڈ AI ورک فلو** - ماڈل کی تیاری سے لے کر مناسب نگرانی کے ساتھ پروڈکشن تعیناتی تک
- **لاگت کی بہتری** - AI ورک لوڈز کے لیے وسائل کی دانش مندانہ تقسیم اور توسیع کی حکمت عملیاں
- **Microsoft Foundry انضمام** - Microsoft Foundry کے ماڈل کیٹلاگ اور اینڈ پوائنٹس سے بآسانی کنکشن

---

## 🎯 ٹیمپلیٹس اور مثالوں کی لائبریری

### نمایاں: Microsoft Foundry ٹیمپلیٹس
**اگر آپ AI ایپلیکیشنز تعینات کر رہے ہیں تو یہاں سے شروع کریں!**

> **نوٹ:** یہ ٹیمپلیٹس AI کے مختلف طریقوں کی مثالیں پیش کرتے ہیں۔ کچھ بیرونی Azure Samples ہیں، جبکہ دیگر مقامی نفاذ ہیں۔

| ٹیمپلیٹ | باب | پیچیدگی | سروسز | قسم |
|----------|---------|------------|----------|------|
| [**AI چیٹ کے ساتھ آغاز کریں**](https://github.com/Azure-Samples/get-started-with-ai-chat) | باب 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | بیرونی |
| [**AI ایجنٹس کے ساتھ آغاز کریں**](https://github.com/Azure-Samples/get-started-with-ai-agents) | باب 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| بیرونی |
| [**Azure Search + OpenAI ڈیمو**](https://github.com/Azure-Samples/azure-search-openai-demo) | باب 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (طے شدہ) + Storage | بیرونی |
| [**OpenAI چیٹ ایپ کا فوری آغاز**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | باب 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | بیرونی |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | باب 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | بیرونی |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | باب 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | بیرونی |
| [**ریٹیل ملٹی ایجنٹ حل**](examples/retail-scenario.md) | باب 5 | ⭐⭐⭐⭐ | مجوزہ آرکیٹیکچر اور انفراسٹرکچر کا ڈھانچہ؛ ایپلیکیشن کا نفاذ درکار ہے | **مقامی خاکہ** |

### نمایاں: سیکھنے کے مکمل منظرنامے
**سیکھنے کے ابواب کے مطابق پروڈکشن کے لیے تیار ایپلیکیشن ٹیمپلیٹس**

| ٹیمپلیٹ | سیکھنے کا باب | پیچیدگی | اہم سبق |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | باب 2 | ⭐ | AI تعیناتی کے بنیادی طریقے |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | باب 2 | ⭐⭐ | Azure AI Search کے ساتھ RAG کا نفاذ |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | باب 2 | ⭐⭐ | ایجنٹ پر مبنی چیٹ اور نمونے کے لیے مخصوص تشخیصی ٹیسٹس |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | باب 5 | ⭐⭐⭐ | ایجنٹ فریم ورک اور فنکشن کالنگ |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | باب 8 | ⭐⭐⭐ | انٹرپرائز AI آرکیسٹریشن |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | باب 5 | ⭐⭐⭐⭐ | Customer اور Inventory ایجنٹس کے ساتھ ملٹی ایجنٹ آرکیٹیکچر |

### مثال کی قسم کے لحاظ سے سیکھیں

> **📌 مقامی بمقابلہ بیرونی مثالیں:**  
> **مقامی مثالیں** (اس ریپو میں) = نفاذ کی صورت حال اور ضروری شرائط کے لیے مثال کی README دیکھیں
> **بیرونی مثالیں** (Azure Samples) = منسلک ریپوزٹریز سے کلون کریں

#### مقامی مثالیں (استعمال کے لیے تیار)
- [**ریٹیل ملٹی ایجنٹ حل**](examples/retail-scenario.md) - ARM انفراسٹرکچر کے ڈھانچے کے ساتھ آرکیٹیکچر کا خاکہ
  - مجوزہ Customer اور Inventory ایجنٹ کے کردار
  - نگرانی، جائزے اور ایپلیکیشن کوڈ کا نفاذ اور تصدیق ضروری ہے
  - صرف وسائل فراہم کرنے سے فعال ریٹیل ایپلیکیشن نہیں بنتی

#### مقامی مثالیں - کنٹینر ایپلیکیشنز (ابواب 2-5)
**اس ریپوزٹری میں کنٹینر کی تعیناتی کی جامع مثالیں:**
- [**Container App کی مثالیں**](examples/container-app/README.md) - کنٹینرائزڈ تعیناتیوں کے لیے مکمل گائیڈ
  - [سادہ Flask API](../../examples/container-app/simple-flask-api) - زیرو تک اسکیل ہونے والی بنیادی REST API
  - [مائیکرو سروسز آرکیٹیکچر](../../examples/container-app/microservices) - دو سروسز پر مشتمل تعلیمی نمونہ؛ پروڈکشن کے لیے اضافی مضبوط کاری درکار ہے
  - فوری آغاز، پروڈکشن اور جدید تعیناتی کے طریقے
  - نگرانی، سکیورٹی اور لاگت کی بہتری کے لیے رہنمائی

#### بیرونی مثالیں - سادہ ایپلیکیشنز (ابواب 1-2)
**شروع کرنے کے لیے ان Azure Samples ریپوزٹریز کو کلون کریں:**
- [سادہ ویب ایپ - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - تعیناتی کے بنیادی طریقے
- [جامد ویب سائٹ - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - جامد مواد کی تعیناتی
- [کنٹینر ایپ - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API کی تعیناتی

#### بیرونی مثالیں - ڈیٹابیس انٹیگریشن (باب 3-4)  
- [ڈیٹابیس ایپ - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - ڈیٹابیس کنیکٹیویٹی کے طریقے
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - سرورلیس ڈیٹا ورک فلو

#### بیرونی مثالیں - جدید طریقے (ابواب 4-8)
- [Java مائیکرو سروسز](https://github.com/Azure-Samples/java-microservices-aca-lab) - متعدد سروسز پر مشتمل آرکیٹیکچرز
- [Container Apps Jobs](https://github.com/Azure-Samples/container-apps-jobs) - پس منظر میں پراسیسنگ  
- [انٹرپرائز ML پائپ لائن](https://github.com/Azure/mlops-v2) - MLOps کے حوالے کے طریقے؛ AZD ٹیمپلیٹ کے طور پر براہِ راست استعمال کے لیے نہیں

### بیرونی ٹیمپلیٹ کلیکشنز
- [**سرکاری AZD ٹیمپلیٹ گیلری**](https://azure.github.io/awesome-azd/) - سرکاری اور کمیونٹی ٹیمپلیٹس کا منتخب مجموعہ
- [**Azure Developer CLI ٹیمپلیٹس**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learn کی ٹیمپلیٹ دستاویزات
- [**مثالوں کی ڈائریکٹری**](examples/README.md) - تفصیلی وضاحتوں کے ساتھ مقامی تعلیمی مثالیں

---

## 📚 تعلیمی وسائل اور حوالہ جات

### فوری حوالہ جات
- [**کمانڈز کی مختصر فہرست**](resources/cheat-sheet.md) - ابواب کے لحاظ سے ترتیب دی گئی ضروری azd کمانڈز
- [**اصطلاحات کی فہرست**](resources/glossary.md) - Azure اور azd کی اصطلاحات  
- [**اکثر پوچھے جانے والے سوالات**](resources/faq.md) - تعلیمی باب کے لحاظ سے ترتیب دیے گئے عام سوالات
- [**مطالعے کی رہنما کتاب**](resources/study-guide.md) - جامع مشقی سرگرمیاں

### عملی ورکشاپس
- [**AI ورکشاپ لیب**](docs/chapter-02-ai-development/ai-workshop-lab.md) - اپنے AI حلوں کو AZD کے ذریعے تعیناتی کے قابل بنائیں (2-3 گھنٹے)
- [**انٹرایکٹو ورکشاپ**](workshop/README.md) - MkDocs اور GitHub Codespaces کے ساتھ 8 ماڈیولز پر مشتمل رہنمائی شدہ مشقیں
  - ترتیب: تعارف → انتخاب → توثیق → تجزیہ → ترتیب کاری → تخصیص → ختم کرنا → اختتام

### بیرونی تعلیمی وسائل
- [Azure Developer CLI دستاویزات](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Pricing Calculator](https://azure.microsoft.com/pricing/calculator/)
- [Azure Status](https://status.azure.com/)

### آپ کے ایڈیٹر کے لیے AI ایجنٹ کی مہارتیں
- [**skills.sh پر Microsoft Azure Skills**](https://skills.sh/microsoft/github-copilot-for-azure) - Azure AI، Foundry، تعیناتی، تشخیص، لاگت کی بہتری اور مزید کے لیے ایجنٹ کی 37 اوپن مہارتیں۔ انہیں GitHub Copilot، Cursor، Claude Code یا کسی بھی معاون ایجنٹ میں انسٹال کریں:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 مسائل کے حل کے لیے فوری رہنما

**ابتدائی صارفین کو پیش آنے والے عام مسائل اور فوری حل:**

<details>
<summary><strong>❌ "azd: command not found"</strong></summary>

```bash
# Install AZD first
# Windows (PowerShell):
winget install microsoft.azd

# macOS:
brew tap azure/azd && brew install azd

# Linux:
curl -fsSL https://aka.ms/install-azd.sh | bash

# Verify installation
azd version
```
</details>

<details>
<summary><strong>❌ "No subscription found" یا "Subscription not set"</strong></summary>

```bash
# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id-or-name>"

# Set for AZD environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# Verify
az account show
```
</details>

<details>
<summary><strong>❌ "InsufficientQuota" یا "Quota exceeded"</strong></summary>

```bash
# Try different Azure region
azd env set AZURE_LOCATION "westus2"
azd up

# Or use smaller SKUs in development
# Edit infra/main.parameters.json:
{
  "sku": "B1"  // Instead of "P1V2"
}
```
</details>

<details>
<summary><strong>❌ "azd up" عمل کے درمیان ناکام ہو جاتا ہے</strong></summary>

```bash
# Option 1: Inspect the error and retry after correcting its cause
azd show
azd up --debug

# Option 2: Just fix infrastructure
azd provision

# Option 3: Check detailed status
azd show

# Option 4: Check logs in Azure Monitor
azd monitor --logs
```
</details>

<details>
<summary><strong>❌ "Authentication failed" یا "Token expired"</strong></summary>

```bash
# Re-authenticate for AZD
azd auth logout
azd auth login

# Optional: refresh Azure CLI too if you are running az commands
az logout
az login

# Verify authentication
az account show
```
</details>

<details>
<summary><strong>❌ "Resource already exists" یا ناموں میں تضاد</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ ٹیمپلیٹ کی تعیناتی میں بہت زیادہ وقت لگ رہا ہے</strong></summary>

**انتظار کے معمول کے اوقات:**
- سادہ ویب ایپ: 5-10 منٹ
- ڈیٹابیس والی ایپ: 10-15 منٹ
- AI ایپلیکیشنز: 15-25 منٹ (OpenAI کی فراہمی میں وقت لگتا ہے)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ "Permission denied" یا "Forbidden"</strong></summary>

```bash
# Check your Azure role
az role assignment list --assignee $(az account show --query user.name -o tsv)

# You need at least "Contributor" role
# Ask your Azure admin to grant:
# - Contributor (for resources)
# - User Access Administrator (for role assignments)
```
</details>

<details>
<summary><strong>❌ تعینات کردہ ایپلیکیشن کا URL نہیں مل رہا</strong></summary>

```bash
# Show all service endpoints
azd show

# Or open Azure Portal
azd monitor

# Check specific service
azd env get-values
# Look for *_URL variables
```
</details>

### 📚 مسائل کے حل کے مکمل وسائل

- **عام مسائل کی رہنما کتاب:** [تفصیلی حل](docs/chapter-07-troubleshooting/common-issues.md)
- **AI سے متعلق مخصوص مسائل:** [AI کے مسائل کا حل](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **ڈیبگنگ کی رہنما کتاب:** [مرحلہ وار ڈیبگنگ](docs/chapter-07-troubleshooting/debugging.md)
- **مدد حاصل کریں:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 کورس کی تکمیل اور سرٹیفیکیشن

### پیش رفت کا جائزہ
ہر باب میں اپنی تعلیمی پیش رفت کا ریکارڈ رکھیں:

- [ ] **باب 1**: بنیادی باتیں اور فوری آغاز ✅
- [ ] **باب 2**: AI پر مبنی ترقی ✅  
- [ ] **باب 3**: ترتیب کاری اور توثیق ✅
- [ ] **باب 4**: کوڈ کے طور پر انفراسٹرکچر اور تعیناتی ✅
- [ ] **باب 5**: کثیر ایجنٹ AI حل ✅
- [ ] **باب 6**: تعیناتی سے پہلے توثیق اور منصوبہ بندی ✅
- [ ] **باب 7**: مسائل کا حل اور ڈیبگنگ ✅
- [ ] **باب 8**: پروڈکشن اور انٹرپرائز کے طریقے ✅

### تعلیم کی تصدیق
ہر باب مکمل کرنے کے بعد، ان طریقوں سے اپنے علم کی تصدیق کریں:
1. **عملی مشق**: باب کی عملی تعیناتی مکمل کریں
2. **علم کی جانچ**: اپنے باب کے اکثر پوچھے جانے والے سوالات کا جائزہ لیں
3. **کمیونٹی میں گفتگو**: Azure Discord میں اپنا تجربہ بیان کریں
4. **اگلا باب**: اگلی پیچیدگی کی سطح پر جائیں

### کورس مکمل کرنے کے فوائد
تمام ابواب مکمل کرنے کے بعد، آپ کے پاس یہ چیزیں ہوں گی:
- **پروڈکشن کا تجربہ**: Azure پر حقیقی AI ایپلیکیشنز تعینات کی ہوں گی
- **پیشہ ورانہ مہارتیں**: انٹرپرائز کے لیے تیار تعیناتی کی صلاحیتیں  
- **کمیونٹی میں پذیرائی**: Azure ڈویلپر کمیونٹی کے فعال رکن
- **کیریئر میں ترقی**: AZD اور AI تعیناتی کی طلب میں موجود مہارت

---

## 🤝 کمیونٹی اور معاونت

### مدد اور معاونت حاصل کریں
- **تکنیکی مسائل**: [بگز کی اطلاع دیں اور نئی خصوصیات کی درخواست کریں](https://github.com/microsoft/azd-for-beginners/issues)
- **تعلیم سے متعلق سوالات**: [Microsoft Azure Discord کمیونٹی](https://discord.gg/microsoft-azure) اور [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **AI سے متعلق مخصوص مدد**: شامل ہوں: [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **دستاویزات**: [Azure Developer CLI کی سرکاری دستاویزات](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Microsoft Foundry Discord کمیونٹی کی آرا

**کمیونٹی میں زیرِ بحث موضوعات:**
- متعدد سروسز کی تعیناتی، اسناد کا انتظام، اور پروڈکشن کے لیے تیاری
- AI سے متعلق مخصوص ٹیمپلیٹس، مسائل کے حل کی رہنما کتابیں، اور بہترین طریقے

**ہماری کمیونٹی میں شامل ہوں تاکہ آپ:**
- اپنے AZD + AI تجربات بانٹیں اور مدد حاصل کریں
- نئے AI ٹیمپلیٹس کے ابتدائی پیش نظارے تک رسائی حاصل کریں
- AI تعیناتی کے بہترین طریقوں میں تعاون کریں
- مستقبل کی AI + AZD خصوصیات کی تیاری پر اثر انداز ہوں

### کورس میں تعاون
ہم تعاون کا خیرمقدم کرتے ہیں! براہِ کرم ہماری [تعاون کی رہنما کتاب](CONTRIBUTING.md) تفصیلات کے لیے پڑھیں:
- **مواد میں بہتری**: موجودہ ابواب اور مثالوں کو بہتر بنائیں
- **نئی مثالیں**: حقیقی دنیا کے منظرنامے اور ٹیمپلیٹس شامل کریں  
- **ترجمہ**: کثیر لسانی معاونت برقرار رکھنے میں مدد کریں
- **بگز کی رپورٹیں**: درستگی اور وضاحت بہتر بنائیں
- **کمیونٹی کے معیارات**: جامع کمیونٹی رہنما اصولوں کی پیروی کریں

---

## 📄 کورس کی معلومات

### لائسنس
یہ منصوبہ MIT لائسنس کے تحت لائسنس یافتہ ہے - تفصیلات کے لیے [LICENSE](../../LICENSE) فائل دیکھیں۔

### Microsoft کے متعلقہ تعلیمی وسائل

ہماری ٹیم دیگر جامع تعلیمی کورسز بھی تیار کرتی ہے:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![ابتدائی افراد کے لیے LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![ابتدائی افراد کے لیے LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![ابتدائی افراد کے لیے LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / ایجنٹس
[![ابتدائی افراد کے لیے AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![ابتدائی افراد کے لیے Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![ابتدائی افراد کے لیے MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![ابتدائی افراد کے لیے AI ایجنٹس](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### جنریٹو AI سیریز
[![ابتدائی افراد کے لیے جنریٹو AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![جنریٹو AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![جنریٹو AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![جنریٹو AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### بنیادی تعلیم
[![ابتدائی افراد کے لیے ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![ابتدائی افراد کے لیے ڈیٹا سائنس](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![ابتدائی افراد کے لیے AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![ابتدائی افراد کے لیے سائبر سیکیورٹی](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![ابتدائی افراد کے لیے ویب ڈیولپمنٹ](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![ابتدائی افراد کے لیے IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![ابتدائی افراد کے لیے XR ڈیولپمنٹ](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot سیریز
[![AI کے ساتھ جوڑی بنا کر پروگرامنگ کے لیے Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C کے لیے Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot ایڈونچر](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ کورس میں رہنمائی

**🚀 سیکھنا شروع کرنے کے لیے تیار ہیں?**

**ابتدائی افراد**: یہاں سے شروع کریں: [باب 1: بنیادی باتیں اور فوری آغاز](#-chapter-1-foundation--quick-start)  
**AI ڈویلپرز**: یہاں جائیں: [باب 2: AI پر مبنی ترقی](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**تجربہ کار ڈویلپرز**: یہاں سے آغاز کریں: [باب 3: ترتیب کاری اور توثیق](#️-chapter-3-configuration--authentication)

**اگلے مراحل**: [باب 1 شروع کریں - AZD کی بنیادی باتیں](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->