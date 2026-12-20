# AZD برائے مبتدی: سیکھنے کا ایک منظم سفر

![AZD برائے مبتدی](../../translated_images/ur/azdbeginners.5527441dd9f74068.webp) 

[![GitHub پر دیکھنے والے](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub فورکس](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub ستارے](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### خودکار ترجمے (ہمیشہ تازہ ترین)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[عربی](../ar/README.md) | [بنگالی](../bn/README.md) | [بلغاریائی](../bg/README.md) | [برمی (میانمار)](../my/README.md) | [چینی (آسان کردہ)](../zh-CN/README.md) | [چینی (روایتی، ہانگ کانگ)](../zh-HK/README.md) | [چینی (روایتی، مکاؤ)](../zh-MO/README.md) | [چینی (روایتی، تائیوان)](../zh-TW/README.md) | [کروشیائی](../hr/README.md) | [چیک](../cs/README.md) | [ڈینش](../da/README.md) | [ڈچ](../nl/README.md) | [اسٹونین](../et/README.md) | [فنش](../fi/README.md) | [فرانسیسی](../fr/README.md) | [جرمن](../de/README.md) | [یونانی](../el/README.md) | [عبرانی](../he/README.md) | [ہندی](../hi/README.md) | [ہنگیرین](../hu/README.md) | [انڈونیشیائی](../id/README.md) | [اطالوی](../it/README.md) | [جاپانی](../ja/README.md) | [کنڑ](../kn/README.md) | [خمیر](../km/README.md) | [کوریائی](../ko/README.md) | [لتھوانیائی](../lt/README.md) | [ملائی](../ms/README.md) | [ملیالم](../ml/README.md) | [مراٹھی](../mr/README.md) | [نیپالی](../ne/README.md) | [نائجیرین پِجن](../pcm/README.md) | [نارویجین](../no/README.md) | [فارسی (فارسی)](../fa/README.md) | [پولش](../pl/README.md) | [پرتگالی (برازیل)](../pt-BR/README.md) | [پرتگالی (پرتگال)](../pt-PT/README.md) | [پنجابی (گُرمکھی)](../pa/README.md) | [رومانیائی](../ro/README.md) | [روسی](../ru/README.md) | [سربیائی (سیریلک)](../sr/README.md) | [سلوواک](../sk/README.md) | [سلووینیائی](../sl/README.md) | [ہسپانوی](../es/README.md) | [سواحلی](../sw/README.md) | [سویڈش](../sv/README.md) | [ٹیگالوگ (فلپائنی)](../tl/README.md) | [تمل](../ta/README.md) | [تیلگو](../te/README.md) | [تھائی](../th/README.md) | [ترکی](../tr/README.md) | [یوکرینی](../uk/README.md) | [اردو](./README.md) | [ویتنامی](../vi/README.md)

> **مقامی طور پر کلون کرنا بہتر ہے؟?**
>
> اس ریپوزٹری میں 50 سے زیادہ زبانوں کے ترجمے شامل ہیں، جس سے ڈاؤن لوڈ کا حجم خاصا بڑھ جاتا ہے۔ ترجموں کے بغیر کلون کرنے کے لیے sparse checkout استعمال کریں:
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
> اس طرح آپ کو کورس مکمل کرنے کے لیے درکار سب کچھ بہت تیز ڈاؤن لوڈ کے ساتھ مل جاتا ہے۔
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 آج azd میں کیا نیا ہے

> **نمونوں کی توثیق کی بنیاد (2026-12-10):** تازہ ترین مستحکم بنیادی ریلیز ہے
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> اس ریلیز میں ماحول کی تبدیلی کے طریقے کو بدل دیا گیا ہے تاکہ اقتباسی نشانات، بیک سلیشز،
> اور Bicep میں نئی سطریں/Terraform پیرامیٹرز محفوظ رہیں۔ موجودہ پائپ لائنز کو دوبارہ چلانا چاہیے
> `azd pipeline config` اور تیار کردہ تبدیلیوں کا جائزہ لینا چاہیے۔ نئی
> `azd infra generate` ایکسٹینشن فراہم کنندہ کی معاونت اب بھی **پیش نظارہ**.
> دیکھیں [نمونہ توثیق کا ریکارڈ](examples/VALIDATION.md) یہ جاننے کے لیے کہ حقیقتاً کیا
> جانچا گیا ہے؛ ریلیز کا جائزہ کامیاب کلاؤڈ تعیناتی کا ثبوت نہیں ہے۔

### دسمبر کے نمونوں کی جانچ آپ کی تعلیم کے لیے کیا معنی رکھتی ہے

آغاز کریں [ایپلیکیشن کے چار مقامی نمونوں](examples/README.md)سے، جن کے لیے
Azure سے منسلک تاریخ وار تصدیقی شواہد موجود ہیں۔ ریٹیل انوینٹری اور ایمبیڈنگ کی کالز
بھی کامیاب ہوئیں، لیکن مکمل کثیر خطوں پر مشتمل ریٹیل تعیناتی اب بھی رکی ہوئی ہے؛
اس کے کنٹینرز محض عارضی جگہ پُر کرنے والے ہیں، کام کرنے والی کثیر ایجنٹ ایپلیکیشن نہیں۔

مکمل Bookworm [dev-container امیج](docs/chapter-01-foundation/dev-containers.md)
بنتا ہے۔ توثیقی نیٹ ورک پر طے شدہ post-create کے دوران عوامی PyPI کے TLS مسائل سامنے آئے؛
ایک واضح طور پر متعین، سرٹیفکیٹ سے تصدیق شدہ مرر نے سیٹ اپ مکمل کیا۔ دس مقفل
بیرونی ریپوزٹریز میں، اجزا کی تعمیر کے 20 میں سے 11/ٹیسٹ چیکس مکمل ہوئے اور نو
اب بھی رکے ہوئے ہیں۔ یہ نتائج بیرونی Azure تعیناتیوں کی تصدیق نہیں کرتے۔
استعمال کریں [مطالعے کی رہنما دستاویز](resources/study-guide.md) مشق کے راستے کے لیے، اور
[توثیق کا ریکارڈ](examples/VALIDATION.md) درست شواہد اور حدود کے لیے۔

> 📌 **Foundry کی GA اپ ڈیٹ (2026-11-09):** یہ **`microsoft.foundry` 1.0 بنڈل اب عام طور پر دستیاب ہے**, کا اعلان [5 نومبر 2026 کو](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)کیا گیا۔ استعمال کریں **`azd >= 1.37.0`** اور اسے اس کے ذریعے انسٹال کریں `azd ext install microsoft.foundry`۔ پیروی کریں [میزبان ایجنٹ کی رہنمائی](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) سیٹ اپ، مقامی جانچ اور تعیناتی کے لیے۔ یہ اپ ڈیٹ شائع شدہ رہنمائی پر مبنی ہے، براہِ راست Azure تعیناتی پر نہیں؛ بنڈل کا GA ہونا ہر اختیاری خصوصیت، ایکسٹینشن یا SDK کو عام طور پر دستیاب نہیں بناتا۔

Azure Developer CLI معاون میزبانوں، ٹیمپلیٹس اور ایکسٹینشنز کے ذریعے ایپلیکیشن کی متعدد اقسام، بشمول ویب ایپس، APIs اور AI ایجنٹس، کو سپورٹ کرتا ہے۔

آپ کے لیے اس کا مطلب یہ ہے:

- **Foundry ڈیولپمنٹ کے لیے GA بنڈل.** `microsoft.foundry` سات بنیادی ایکسٹینشنز انسٹال کرتا ہے، جن میں ایجنٹس، پروجیکٹس اور Agent Inspector شامل ہیں۔ ایجنٹ کا کوڈ اور تعیناتی کی ترتیبات ایک ساتھ رہتی ہیں `azure.yaml`.
- **پہلے مقامی طور پر جانچیں، پھر اپنا کوڈ تعینات کریں.** استعمال کریں `azd ai agent init --deploy-mode code`, `azd provision`، اور `azd ai agent run` مقامی درخواستوں اور جوابات کا معائنہ کرنے کے لیے۔ پھر استعمال کریں `azd deploy` Foundry میں ریموٹ تعمیر کے لیے، مقامی کنٹینر بنائے بغیر۔
- **معیار کو الگ سے ناپیں.** انسٹال کریں **`azure.ai.evaluations`** کے لیے `azd ai eval generate`, `init`، اور `run start`؛ یہ بنڈل میں شامل نہیں ہے۔ نظرثانی شدہ ڈیٹاسیٹس اور روبریکس اپنے کوڈ کے ساتھ رکھیں۔ پرانے پروجیکٹس کو اس کی پیروی کرنی چاہیے [جانچ اور بہتری کی منتقلی کی رہنما دستاویز](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **CI میں کنفیگریشن دوبارہ استعمال کریں/CD.** کامیاب ہونے کے بعد `azd up`، ایک پائپ لائن کو اس کے ساتھ کنفیگر کریں `azd pipeline config`رنر پر بنڈل انسٹال کریں اور تیار کردہ توثیق اور ماحول کی ترتیبات برقرار رکھیں۔
- **روزمرہ کے کام مزید آسان.** حالیہ ریلیزز نے `azd init` آئیڈیمپو ٹنٹ (کو محفوظ طریقے سے دوبارہ چلانے کے قابل)بنایا، `azd auth login` پرانے ٹوکن خودکار طور پر صاف کیے، اور ایک دوستانہ `azd tool` پہلی بار سیٹ اپ کا اشارہ شامل کیا۔
- **بنیادی ورک فلو تبدیل نہیں ہوا.** چاہے آپ کوئی ٹو ڈو ایپ، مائیکروسروس یا کثیر ایجنٹ AI حل تعینات کر رہے ہوں، کمانڈز وہی ہیں۔

> **Aspire استعمال کرنے والوں کے لیے نوٹ:** Microsoft اب اس پروڈکٹ کو صرف **Aspire** (کے نام سے پکارتا ہے؛ پہلے اسے ".NET Aspire" کہا جاتا تھا)۔ azd کی Aspire معاونت میں کوئی تبدیلی نہیں ہوئی—صرف نام اپ ڈیٹ کیا گیا ہے۔

اگر آپ پہلے azd استعمال کر چکے ہیں، تو AI معاونت اس کا فطری اضافہ ہے—کوئی الگ ٹول یا اعلیٰ سطح کا راستہ نہیں۔ اگر آپ نئے سرے سے آغاز کر رہے ہیں، تو آپ ایک ایسا ورک فلو سیکھیں گے جو ہر کام کے لیے موزوں ہے۔

---

## 🚀 Azure Developer CLI کیا ہے (azd)?

**Azure Developer CLI (azd)** ایک ڈیولپر دوست کمانڈ لائن ٹول ہے جو Azure پر ایپلیکیشنز تعینات کرنا آسان بناتا ہے۔ درجنوں Azure وسائل کو دستی طور پر تخلیق اور منسلک کرنے کے بجائے، آپ ایک ہی کمانڈ سے پوری ایپلیکیشنز تعینات کر سکتے ہیں۔

### کا جادو `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

ٹیمپلیٹ ایپلیکیشن اور انفراسٹرکچر کی کنفیگریشن فراہم کرتا ہے۔ کامیاب تعیناتی کے لیے اب بھی معاون سروسز/ماڈلز، کافی کوٹا اور اجازتیں، درست اِن پٹس، اور تعینات کردہ ایپلیکیشن کی توثیق درکار ہیں۔ `azd up` کسی ٹیمپلیٹ کو خودکار طور پر محفوظ، ضوابط کے مطابق یا پروڈکشن کے لیے تیار نہیں بناتا۔

---

## ❓ Azure Developer CLI بمقابلہ Azure CLI: فرق کیا ہے؟

یہ وہ سوال ہے جو مبتدی سب سے زیادہ پوچھتے ہیں۔ سادہ جواب یہ ہے:

| خصوصیت | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **مقصد** | انفرادی Azure وسائل کا انتظام | مکمل ایپلیکیشنز تعینات کرنا |
| **طرزِ فکر** | انفراسٹرکچر پر مرکوز | ایپلیکیشن پر مرکوز |
| **مثال** | `az webapp create --name myapp...` | `azd up` |
| **سیکھنے کا مرحلہ** | Azure سروسز کا علم ہونا ضروری ہے | صرف اپنی ایپ کا علم کافی ہے |
| **بہترین استعمال** | DevOps، انفراسٹرکچر | ڈیولپرز، پروٹوٹائپنگ |

### سادہ مثال

- **Azure CLI** گھر بنانے کے تمام اوزار رکھنے جیسا ہے—ہتھوڑے، آریاں، کیل۔ آپ کچھ بھی بنا سکتے ہیں، لیکن آپ کو تعمیرات کا علم ہونا چاہیے۔
- **Azure Developer CLI** ٹھیکیدار کی خدمات لینے جیسا ہے—آپ اپنی خواہش بتاتے ہیں، اور وہ تعمیر کا کام سنبھال لیتے ہیں۔

### ہر ایک کو کب استعمال کریں

| صورتِ حال | یہ استعمال کریں |
|----------|----------|
| "میں اپنی ویب ایپ جلدی تعینات کرنا چاہتا ہوں" | `azd up` |
| "مجھے صرف ایک اسٹوریج اکاؤنٹ بنانا ہے" | `az storage account create` |
| "میں ایک مکمل AI ایپلیکیشن بنا رہا ہوں" | `azd init --template azure-search-openai-demo` |
| "مجھے Azure کے کسی مخصوص وسیلے کی خرابی تلاش کرنی ہے" | `az resource show` |
| "میں اپنے کنفیگر کردہ پروڈکشن ماحول میں تعینات کرنا چاہتا ہوں" | اس سے پہلے کنفیگریشن، رسائی، لاگت اور آپریشنل شرائط کا جائزہ لیں `azd up --environment production` |

### یہ مل کر کام کرتے ہیں!

AZD اور Azure CLI کی توثیق اور کنفیگریشن الگ الگ ہیں۔ AZD کے لیے استعمال کریں `azd auth login` اور `az login` جب کسی ہُک یا تشخیصی کمانڈ کو واضح طور پر Azure CLI درکار ہو۔ آپ دونوں استعمال کر سکتے ہیں:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Awesome AZD میں ٹیمپلیٹس تلاش کریں

صفر سے آغاز نہ کریں! **Awesome AZD** تیار تعیناتی کے لیے ٹیمپلیٹس کا کمیونٹی مجموعہ ہے:

| وسیلہ | تفصیل |
|----------|-------------|
| 🔗 [**Awesome AZD گیلری**](https://azure.github.io/awesome-azd/) | ایک کلک سے تعیناتی کے لیے 200 سے زیادہ ٹیمپلیٹس دیکھیں |
| 🔗 [**ٹیمپلیٹ جمع کرائیں**](https://github.com/Azure/awesome-azd/issues) | کمیونٹی میں اپنا ٹیمپلیٹ شامل کریں |
| 🔗 [**GitHub ریپوزٹری**](https://github.com/Azure/awesome-azd) | سورس کو ستارہ دیں اور دریافت کریں |

### Awesome AZD کے مقبول AI ٹیمپلیٹس

ہر ٹیمپلیٹ کو اس کی اپنی خالی ڈائریکٹری میں منتخب کریں؛ نیچے دی گئی کمانڈز متبادل ہیں۔ آخر میں آنے والا `.` اس ڈائریکٹری کو شروع سے تیار کرتا ہے۔

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 تین مراحل میں آغاز کریں

شروع کرنے سے پہلے، یقینی بنائیں کہ آپ کی مشین اس ٹیمپلیٹ کے لیے تیار ہے جسے آپ تعینات کرنا چاہتے ہیں:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

اگر کوئی ضروری جانچ ناکام ہو جائے، تو پہلے اسے درست کریں اور پھر فوری آغاز جاری رکھیں۔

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

اگر آپ کو یقین نہیں کہ آپ کو کون سا درکار ہے، تو مکمل سیٹ اپ کے مراحل پر عمل کریں [تنصیب اور سیٹ اپ](docs/chapter-01-foundation/installation.md#authentication-setup).

### مرحلہ 3: اپنی پہلی ایپ تعینات کریں

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

متوقع نتیجہ: HTTP 200 اور `"status": "healthy"`کے ساتھ۔ تعیناتی مکمل ہونے کا پیغام
اکیلا اس بات کا ثبوت نہیں کہ ایپلیکیشن کام کرتی ہے۔ پرانا `todo-nodejs-mongo`
ٹیمپلیٹ محفوظ شدہ ہے؛ اس فوری آغاز کے لیے برقرار رکھا جانے والا مقامی نمونہ استعمال کریں۔

### صفائی (بھولیں نہیں!)

```bash
# Review the resources before confirming their removal
azd down
```

منتخب کردہ نمونے کی ڈائریکٹری سے صفائی کا عمل چلائیں اور تصدیق سے پہلے درست ماحول
اور وسائل کے گروپ کا جائزہ لیں۔ Azure میں حذف ہونے کی تصدیق کریں؛ درخواست جمع کرانا
حذف ہونے کے برابر نہیں۔ دوبارہ استعمال کیے گئے Foundry وسائل اور retail ARM
تعیناتیوں کے لیے اپنی الگ [صفائی کا جائزہ](examples/README.md#cleanup).
اسناد، نجی اکاؤنٹ/وسائل کے شناخت کنندگان، اور ماحول کے ڈمپ
کمیٹس، ایشوز اور پل درخواستوں میں شامل نہ کریں۔

---

## 📚 اس کورس کو کیسے استعمال کریں

یہ کورس اس طرح بنایا گیا ہے کہ **بتدریج سیکھنے** کے لیے موزوں ہو — جہاں آپ مطمئن ہوں وہاں سے شروع کریں اور بتدریج آگے بڑھیں:

| آپ کا تجربہ | یہاں سے شروع کریں |
|-----------------|------------|
| **Azure میں بالکل نئے ہیں** | [باب 1: بنیادی معلومات](#-chapter-1-foundation--quick-start) |
| **Azure جانتے ہیں، AZD نئے ہیں** | [باب 1: بنیادی معلومات](#-chapter-1-foundation--quick-start) |
| **AI ایپس تعینات کرنا چاہتے ہیں** | [باب 2: AI پر مبنی ڈیولپمنٹ](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **عملی مشق چاہتے ہیں** | [🎓 انٹرایکٹو ورکشاپ](workshop/README.md) — 3-4 گھنٹے کی رہنمائی کے ساتھ لیب |
| **پروڈکشن کے طریقۂ کار درکار ہیں** | [باب 8: پروڈکشن اور انٹرپرائز](#-chapter-8-production--enterprise-patterns) |

### فوری سیٹ اپ

1. **اس ریپوزٹری کو فورک کریں**: [![GitHub فورکس](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **اسے کلون کریں**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **مدد حاصل کریں**: [Azure Discord کمیونٹی](https://discord.com/invite/ByRwuEEgH4)

> **مقامی طور پر کلون کرنا پسند ہے؟?**

> اس ریپوزٹری میں 50 سے زیادہ زبانوں کے ترجمے شامل ہیں، جس سے ڈاؤن لوڈ کا حجم نمایاں طور پر بڑھ جاتا ہے۔ ترجموں کے بغیر کلون کرنے کے لیے sparse checkout استعمال کریں:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> اس طرح آپ کو کورس مکمل کرنے کے لیے درکار تمام چیزیں بہت تیز ڈاؤن لوڈ کے ساتھ مل جائیں گی۔


## کورس کا جائزہ

Azure Developer CLI (azd) کو بتدریج سیکھنے کے لیے ترتیب دیے گئے ابواب کے ذریعے سیکھیں۔ **Microsoft Foundry کے انضمام کے ساتھ AI ایپلیکیشن کی تعیناتی پر خصوصی توجہ.**

### جدید ڈیولپرز کے لیے یہ کورس کیوں ضروری ہے

AI ورک لوڈز تعینات کرنے والے ڈیولپرز کو عموماً درج ذیل امور میں رہنمائی درکار ہوتی ہے:
- پیچیدہ، متعدد سروسز پر مشتمل AI آرکیٹیکچرز
- پروڈکشن میں AI تعیناتی کے بہترین طریقے  
- Azure AI سروسز کا انضمام اور کنفیگریشن
- AI ورک لوڈز کے اخراجات کو بہتر بنانا
- AI سے متعلق تعیناتی کے مسائل کی خرابیوں کا سراغ لگانا

### سیکھنے کے مقاصد

اس منظم کورس کو مکمل کرنے کے بعد، آپ یہ کر سکیں گے:
- **AZD کی بنیادی باتوں میں مہارت حاصل کرنا**: بنیادی تصورات، انسٹالیشن اور کنفیگریشن
- **AI ایپلیکیشنز تعینات کرنا**: Microsoft Foundry سروسز کے ساتھ AZD استعمال کرنا
- **کوڈ کے طور پر انفراسٹرکچر نافذ کرنا**: Bicep ٹیمپلیٹس کے ذریعے Azure وسائل کا انتظام کرنا
- **تعیناتیوں کی خرابیوں کا سراغ لگانا**: عام مسائل حل کرنا اور ڈیبگ کرنا
- **پروڈکشن کے لیے بہتر بنانا**: سیکیورٹی، اسکیلنگ، نگرانی اور لاگت کا انتظام
- **ملٹی ایجنٹ حل بنانا**: پیچیدہ AI آرکیٹیکچرز تعینات کرنا

## شروع کرنے سے پہلے: اکاؤنٹس، رسائی اور مفروضے

باب 1 شروع کرنے سے پہلے، یقینی بنائیں کہ درج ذیل چیزیں تیار ہیں۔ اس گائیڈ میں انسٹالیشن کے مراحل یہ فرض کرتے ہیں کہ یہ بنیادی امور پہلے ہی انجام دیے جا چکے ہیں۔

- **Azure سبسکرپشن**: آپ کام کی جگہ کی موجودہ سبسکرپشن یا اپنا اکاؤنٹ استعمال کر سکتے ہیں، یا شروع کرنے کے لیے [مفت آزمائشی سبسکرپشن](https://aka.ms/azurefreetrial) بنا سکتے ہیں۔
- **Azure وسائل بنانے کی اجازت**: زیادہ تر مشقوں کے لیے، آپ کے پاس ہدفی سبسکرپشن یا وسائل کے گروپ پر کم از کم **Contributor** رسائی ہونی چاہیے۔ بعض ابواب میں یہ بھی فرض کیا جا سکتا ہے کہ آپ وسائل کے گروپس، منظم شناختیں اور RBAC اسائنمنٹس بنا سکتے ہیں۔
- [**GitHub اکاؤنٹ**](https://github.com): یہ ریپوزٹری فورک کرنے، اپنی تبدیلیوں کا ریکارڈ رکھنے اور ورکشاپ کے لیے GitHub Codespaces استعمال کرنے میں مفید ہے۔
- **ٹیمپلیٹ رن ٹائم کی ضروریات**: کچھ ٹیمپلیٹس کے لیے Node.js، Python، Java یا Docker جیسے مقامی ٹولز درکار ہوتے ہیں۔ شروع کرنے سے پہلے سیٹ اپ ویلیڈیٹر چلائیں تاکہ غائب ٹولز کا بروقت پتا چل جائے۔
- **ٹرمینل کے بنیادی استعمال سے واقفیت**: ماہر ہونا ضروری نہیں، لیکن آپ کو ایسی کمانڈز چلانے میں سہولت ہونی چاہیے جیسے `git clone`, `azd auth login`، اور `azd up`.

> **انٹرپرائز سبسکرپشن میں کام کرنا?**
> اگر آپ کے Azure ماحول کا انتظام کسی ایڈمنسٹریٹر کے پاس ہے، تو پہلے سے تصدیق کریں کہ آپ اپنی منتخب کردہ سبسکرپشن یا وسائل کے گروپ میں وسائل تعینات کر سکتے ہیں۔ اگر ایسا ممکن نہ ہو تو شروع کرنے سے پہلے سینڈ باکس سبسکرپشن یا Contributor رسائی کی درخواست کریں۔

> **Azure میں نئے ہیں?**
> اپنی Azure آزمائشی یا استعمال کے مطابق ادائیگی والی سبسکرپشن یہاں سے شروع کریں: https://aka.ms/azurefreetrial تاکہ آپ ٹیننٹ سطح کی منظوریوں کا انتظار کیے بغیر شروع سے آخر تک مشقیں مکمل کر سکیں۔

## 🗺️ کورس کا نقشہ: ابواب کے لحاظ سے فوری رہنمائی

ہر باب میں سیکھنے کے مقاصد، فوری آغاز اور مشقوں کے لیے ایک مخصوص README موجود ہے:

| باب | موضوع | اسباق | دورانیہ | پیچیدگی |
|---------|-------|---------|----------|------------|
| **[باب 1: بنیادی معلومات](docs/chapter-01-foundation/README.md)** | آغاز | [AZD کی بنیادی باتیں](docs/chapter-01-foundation/azd-basics.md) &#124; [انسٹالیشن](docs/chapter-01-foundation/installation.md) &#124; [پہلا پروجیکٹ](docs/chapter-01-foundation/first-project.md) | 30-45 منٹ | ⭐ |
| **[باب 2: AI ڈیولپمنٹ](docs/chapter-02-ai-development/README.md)** | AI پر مبنی ایپس | [Foundry انضمام](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI ایجنٹس](docs/chapter-02-ai-development/agents.md) &#124; [ماڈل کی تعیناتی](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [ورکشاپ](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1-2 گھنٹے | ⭐⭐ |
| **[باب 3: کنفیگریشن](docs/chapter-03-configuration/README.md)** | توثیق اور سیکیورٹی | [کنفیگریشن](docs/chapter-03-configuration/configuration.md) &#124; [توثیق اور سیکیورٹی](docs/chapter-03-configuration/authsecurity.md) | 45-60 منٹ | ⭐⭐ |
| **[باب 4: انفراسٹرکچر](docs/chapter-04-infrastructure/README.md)** | IaC اور تعیناتی | [تعیناتی گائیڈ](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [فراہمی](docs/chapter-04-infrastructure/provisioning.md) | 1-1.5 گھنٹے | ⭐⭐⭐ |
| **[باب 5: ملٹی ایجنٹ](docs/chapter-05-multi-agent/README.md)** | AI ایجنٹ حل | [ریٹیل منظرنامہ](examples/retail-scenario.md) &#124; [ہم آہنگی کے طریقے](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2-3 گھنٹے | ⭐⭐⭐⭐ |
| **[باب 6: تعیناتی سے پہلے](docs/chapter-06-pre-deployment/README.md)** | منصوبہ بندی اور توثیق | [پری فلائٹ جانچ](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [صلاحیت کی منصوبہ بندی](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU کا انتخاب](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 گھنٹہ | ⭐⭐ |
| **[باب 7: خرابیوں کا سراغ](docs/chapter-07-troubleshooting/README.md)** | ڈیبگ اور درست کریں | [عام مسائل](docs/chapter-07-troubleshooting/common-issues.md) &#124; [ڈیبگنگ](docs/chapter-07-troubleshooting/debugging.md) &#124; [AI کے مسائل](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1-1.5 گھنٹے | ⭐⭐ |
| **[باب 8: پروڈکشن](docs/chapter-08-production/README.md)** | انٹرپرائز کے طریقۂ کار | [پروڈکشن کے طریقے](docs/chapter-08-production/production-ai-practices.md) | 2-3 گھنٹے | ⭐⭐⭐⭐ |
| **[🎓 ورکشاپ](workshop/README.md)** | عملی لیب | [تعارف](workshop/docs/instructions/0-Introduction.md) &#124; [انتخاب](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [توثیق](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [تجزیہ](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [کنفیگریشن](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [حسبِ ضرورت تبدیلی](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [خاتمہ](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [اختتامیہ](workshop/docs/instructions/7-Wrap-up.md) | 3-4 گھنٹے | ⭐⭐ |

**کورس کا کل دورانیہ:** ~10-14 گھنٹے | **مہارت میں پیش رفت:** ابتدائی → پروڈکشن کے لیے تیار

---

## 📚 سیکھنے کے ابواب

*اپنے تجربے اور مقاصد کے مطابق سیکھنے کا راستہ منتخب کریں*

### 🚀 باب 1: بنیادی معلومات اور فوری آغاز
**پیشگی تقاضے**: Azure سبسکرپشن، کمانڈ لائن کا بنیادی علم  
**دورانیہ**: 30-45 منٹ  
**پیچیدگی**: ⭐

#### آپ کیا سیکھیں گے
- Azure Developer CLI کی بنیادی باتیں سمجھنا
- اپنے پلیٹ فارم پر AZD انسٹال کرنا
- اپنی پہلی کامیاب تعیناتی

#### سیکھنے کے وسائل
- **🎯 یہاں سے شروع کریں**: [Azure Developer CLI کیا ہے؟](#-what-is-azure-developer-cli-azd)
- **📖 نظریہ**: [AZD کی بنیادی باتیں](docs/chapter-01-foundation/azd-basics.md) — بنیادی تصورات اور اصطلاحات
- **⚙️ سیٹ اپ**: [انسٹالیشن اور سیٹ اپ](docs/chapter-01-foundation/installation.md) — پلیٹ فارم کے لحاظ سے رہنما ہدایات
- **🛠️ عملی مشق**: [آپ کا پہلا پروجیکٹ](docs/chapter-01-foundation/first-project.md) — مرحلہ وار ٹیوٹوریل
- **📋 فوری حوالہ**: [کمانڈز کی مختصر فہرست](resources/cheat-sheet.md)

#### عملی مشقیں
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 باب کے اختتام پر حاصل ہونے والا نتیجہ**: AZD استعمال کرتے ہوئے Azure پر ایک سادہ ویب ایپلیکیشن کامیابی سے تعینات کریں

**✅ کامیابی کی توثیق:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 درکار وقت:** 30-45 منٹ  
**📈 بعد ازاں مہارت کی سطح:** بنیادی ایپلیکیشنز خود مختار طور پر تعینات کر سکتے ہیں

---

### 🤖 باب 2: AI پر مبنی ڈیولپمنٹ (AI ڈیولپرز کے لیے تجویز کردہ)
**پیشگی تقاضے**: باب 1 مکمل ہو  
**دورانیہ**: 1-2 گھنٹے  
**پیچیدگی**: ⭐⭐

#### آپ کیا سیکھیں گے
- AZD کے ساتھ Microsoft Foundry کا انضمام
- AI سے تقویت یافتہ ایپلیکیشنز تعینات کرنا
- AI سروسز کی کنفیگریشن سمجھنا

#### سیکھنے کے وسائل
- **🎯 یہاں سے شروع کریں**: [Microsoft Foundry کا انضمام](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI ایجنٹس**: [AI ایجنٹس کی گائیڈ](docs/chapter-02-ai-development/agents.md) — AZD کے ساتھ ذہین ایجنٹس تعینات کریں
- **📖 طریقۂ کار**: [AI ماڈل کی تعیناتی](docs/chapter-02-ai-development/ai-model-deployment.md) — AI ماڈلز تعینات اور منظم کریں
- **🛠️ ورکشاپ**: [AI ورکشاپ لیب](docs/chapter-02-ai-development/ai-workshop-lab.md) — اپنے AI حل AZD کے لیے تیار کریں
- **🎥 انٹرایکٹو گائیڈ**: [ورکشاپ کا مواد](workshop/README.md) — MkDocs کے ذریعے براؤزر میں سیکھیں * DevContainer ماحول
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

**💡 باب کے اختتام پر حاصل ہونے والا نتیجہ**: RAG صلاحیتوں والی AI سے تقویت یافتہ چیٹ ایپلیکیشن تعینات اور کنفیگر کریں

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
**📈 بعد ازاں مہارت کی سطح:** AI ایپلیکیشنز تعینات کر سکتے ہیں اور پروڈکشن کے لیے مزید تیاری کے تقاضوں کی شناخت کر سکتے ہیں
**💰 لاگت سے آگاہی:** سمجھیں $80-150/ماہانہ ڈیولپمنٹ اخراجات، $300-3500/ماہانہ پروڈکشن اخراجات

#### 💰 AI تعیناتیوں کے اخراجات کے بارے میں غور و فکر

**ڈیولپمنٹ ماحول (تخمینہ $80-150/ماہانہ):**
- Microsoft Foundry ماڈلز (جتنا استعمال اتنی ادائیگی): $0-50/ماہانہ (ٹوکن کے استعمال کے مطابق)
- AI Search (بنیادی درجے): $75/ماہانہ
- Container Apps (استعمال کے مطابق): $0-20/ماہانہ
- اسٹوریج (معیاری): $1-5/ماہانہ

**پروڈکشن ماحول (تخمینہ $300-3,500+/ماہانہ):**
- Microsoft Foundry ماڈلز (مستقل کارکردگی کے لیے PTU): $3,000+/ماہانہ یا زیادہ استعمال کے ساتھ حسبِ استعمال ادائیگی
- AI Search (معیاری درجہ): $250/ماہانہ
- Container Apps (مخصوص): $50-100/ماہانہ
- Application Insights: $5-50/ماہانہ
- اسٹوریج (پریمیم): $10-50/ماہانہ

**💡 لاگت بہتر بنانے کے مشورے:**
- ماڈل انفرنس کی قیمتوں اور اکاؤنٹ کے مخصوص کریڈٹس دیکھیں؛ Azure OpenAI میں ہر ایک کے لیے یکساں 50,000 ٹوکن کا ماہانہ مفت الاؤنس شامل نہیں
- چلائیں `azd down` جب وسائل کی ضرورت نہ رہے تو منتخب ماحول کا جائزہ لینے کے بعد انہیں حذف کرنے کے لیے
- استعمال پر مبنی بلنگ سے شروع کریں، صرف پروڈکشن کے لیے PTU پر جائیں
- استعمال کریں `azd provision --preview` منصوبہ بند انفراسٹرکچر کا معائنہ کرنے کے لیے، پھر Azure Pricing Calculator سے حاصل شدہ وسائل کی قیمت معلوم کریں
- آٹو اسکیلنگ فعال کریں: صرف حقیقی استعمال کی ادائیگی کریں

**لاگت کی نگرانی:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ باب 3: کنفیگریشن اور توثیق
**پیشگی تقاضے**: باب 1 مکمل ہو  
**دورانیہ**: 45-60 منٹ  
**پیچیدگی**: ⭐⭐

#### آپ کیا سیکھیں گے
- ماحول کی ترتیب اور انتظام
- توثیق اور سیکیورٹی کے بہترین طریقے
- وسائل کے نام رکھنے اور تنظیم کے طریقے

#### سیکھنے کے وسائل
- **📖 ترتیب**: [ترتیب کی رہنمائی](docs/chapter-03-configuration/configuration.md) - ماحول کی تیاری
- **🔐 سیکیورٹی**: [توثیق کے طریقے اور منظم شناخت](docs/chapter-03-configuration/authsecurity.md) - توثیق کے طریقے
- **📝 مثالیں**: [ڈیٹابیس ایپ کی مثال](examples/database-app/README.md) - AZD ڈیٹابیس کی مثالیں

#### عملی مشقیں
- متعدد ماحول ترتیب دیں (dev، staging، prod)
- منظم شناخت کے ذریعے توثیق ترتیب دیں
- ماحول کے مطابق مخصوص ترتیبات نافذ کریں

**💡 باب کا نتیجہ**: مناسب توثیق اور سیکیورٹی کے ساتھ متعدد ماحول کا انتظام کریں

---

### 🏗️ باب 4: بنیادی ڈھانچے کا کوڈ اور تعیناتی
**پیشگی تقاضے**: ابواب 1 تا 3 مکمل  
**دورانیہ**: 1 تا 1.5 گھنٹے  
**پیچیدگی**: ⭐⭐⭐

#### آپ کیا سیکھیں گے
- اعلیٰ درجے کے تعیناتی طریقے
- Bicep کے ساتھ بنیادی ڈھانچے کا کوڈ
- وسائل فراہم کرنے کی حکمت عملیاں

#### سیکھنے کے وسائل
- **📖 تعیناتی**: [تعیناتی کی رہنمائی](docs/chapter-04-infrastructure/deployment-guide.md) - مکمل طریقۂ کار
- **🏗️ وسائل کی فراہمی**: [وسائل فراہم کرنا](docs/chapter-04-infrastructure/provisioning.md) - Azure وسائل کا انتظام
- **📝 مثالیں**: [Container App کی مثال](../../examples/container-app) - کنٹینرائزڈ تعیناتیاں

#### عملی مشقیں
- حسبِ ضرورت Bicep ٹیمپلیٹس بنائیں
- متعدد سروسز والی ایپلی کیشنز تعینات کریں
- بلیو گرین تعیناتی کی حکمت عملیاں نافذ کریں

**💡 باب کا نتیجہ**: حسبِ ضرورت بنیادی ڈھانچے کے ٹیمپلیٹس استعمال کرکے متعدد سروسز والی پیچیدہ ایپلی کیشنز تعینات کریں

---

### 🎯 باب 5: متعدد ایجنٹس پر مشتمل AI حل (اعلیٰ درجے کا)
**پیشگی تقاضے**: ابواب 1 تا 2 مکمل  
**دورانیہ**: 2 تا 3 گھنٹے  
**پیچیدگی**: ⭐⭐⭐⭐

#### آپ کیا سیکھیں گے
- کثیر ایجنٹ ساخت کے طریقے
- ایجنٹس کی ترتیب اور باہمی ہم آہنگی
- پیداواری استعمال کے لیے تیار AI تعیناتیاں

#### سیکھنے کے وسائل
- **🤖 نمایاں ڈیزائن**: [ریٹیل کثیر ایجنٹ حل](examples/retail-scenario.md) - ساخت کا خاکہ، مکمل ایپلی کیشن نہیں
- **🛠️ ARM ٹیمپلیٹس**: [ARM ٹیمپلیٹ پیکیج](../../examples/retail-multiagent-arm-template) - بنیادی ڈھانچے کا ڈھانچہ؛ پیشگی تقاضوں اور غائب ایپلی کیشن اجزا کا جائزہ لیں
- **📖 ساخت**: [کثیر ایجنٹ ہم آہنگی کے طریقے](docs/chapter-06-pre-deployment/coordination-patterns.md) - طریقے

#### عملی مشقیں
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 باب کا نتیجہ**: کثیر ایجنٹ ڈیزائن کو سمجھیں اور بنیادی ڈھانچے کے ڈھانچے سے آگے درکار نفاذ، توثیق اور عملیاتی کام کی نشاندہی کریں

---

### 🔍 باب 6: تعیناتی سے پہلے توثیق اور منصوبہ بندی
**پیشگی تقاضے**: باب 4 مکمل  
**دورانیہ**: 1 گھنٹہ  
**پیچیدگی**: ⭐⭐

#### آپ کیا سیکھیں گے
- گنجائش کی منصوبہ بندی اور وسائل کی توثیق
- SKU کے انتخاب کی حکمت عملیاں
- ابتدائی جانچیں اور خودکاری

#### سیکھنے کے وسائل
- **📊 منصوبہ بندی**: [گنجائش کی منصوبہ بندی](docs/chapter-06-pre-deployment/capacity-planning.md) - وسائل کی توثیق
- **💰 انتخاب**: [SKU کا انتخاب](docs/chapter-06-pre-deployment/sku-selection.md) - کم لاگت والے انتخاب
- **✅ توثیق**: [ابتدائی جانچیں](docs/chapter-06-pre-deployment/preflight-checks.md) - خودکار اسکرپٹس

#### عملی مشقیں
- گنجائش کی توثیق کے اسکرپٹس چلائیں
- لاگت کے لیے SKU کے انتخاب کو بہتر بنائیں
- تعیناتی سے پہلے خودکار جانچیں نافذ کریں

**💡 باب کا نتیجہ**: عمل درآمد سے پہلے تعیناتیوں کی توثیق اور بہتری کریں

---

### 🚨 باب 7: خرابیوں کا سراغ لگانا اور ڈیبگنگ
**پیشگی تقاضے**: تعیناتی کا کوئی بھی باب مکمل  
**دورانیہ**: 1 تا 1.5 گھنٹے  
**پیچیدگی**: ⭐⭐

#### آپ کیا سیکھیں گے
- منظم ڈیبگنگ کے طریقے
- عام مسائل اور حل
- AI سے متعلق خرابیوں کا سراغ لگانا

#### سیکھنے کے وسائل
- **🔧 عام مسائل**: [عام مسائل](docs/chapter-07-troubleshooting/common-issues.md) - اکثر پوچھے گئے سوالات اور حل
- **🕵️ ڈیبگنگ**: [ڈیبگنگ کی رہنمائی](docs/chapter-07-troubleshooting/debugging.md) - مرحلہ وار حکمت عملیاں
- **🤖 AI کے مسائل**: [AI سے متعلق خرابیوں کا سراغ لگانا](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - AI سروس کے مسائل

#### عملی مشقیں
- تعیناتی کی ناکامیوں کی تشخیص کریں
- توثیق کے مسائل حل کریں
- AI سروس کے رابطے کی خرابی دور کریں

**💡 باب کا نتیجہ**: تعیناتی کے عام مسائل کی آزادانہ تشخیص اور حل کریں

---

### 🏢 باب 8: پیداواری استعمال اور ادارہ جاتی طریقے
**پیشگی تقاضے**: ابواب 1 تا 4 مکمل  
**دورانیہ**: 2 تا 3 گھنٹے  
**پیچیدگی**: ⭐⭐⭐⭐

#### آپ کیا سیکھیں گے
- پیداواری تعیناتی کی حکمت عملیاں
- ادارہ جاتی سیکیورٹی کے طریقے
- نگرانی اور لاگت کی بہتری

#### سیکھنے کے وسائل
- **🏭 پیداواری استعمال**: [پیداواری AI کے بہترین طریقے](docs/chapter-08-production/production-ai-practices.md) - ادارہ جاتی طریقے
- **📝 مثالیں**: [مائیکرو سروسز کی مثال](../../examples/microservices) - پیچیدہ ساختیں
- **📊 نگرانی**: [Application Insights کا انضمام](docs/chapter-06-pre-deployment/application-insights.md) - نگرانی

#### عملی مشقیں
- ادارہ جاتی سیکیورٹی کے طریقے نافذ کریں
- جامع نگرانی ترتیب دیں
- مناسب گورننس کے ساتھ پیداواری ماحول میں تعینات کریں

**💡 باب کا نتیجہ**: پیداواری ماحول کی مکمل صلاحیتوں کے ساتھ ادارہ جاتی سطح کی ایپلی کیشنز تعینات کریں

---

## 🎓 ورکشاپ کا جائزہ: عملی سیکھنے کا تجربہ

> **⚠️ ورکشاپ کی حالت: تیاری جاری ہے**  
> ورکشاپ کا مواد فی الحال تیار اور بہتر کیا جا رہا ہے۔ بنیادی ماڈیولز کام کرتے ہیں، تاہم کچھ اعلیٰ درجے کے حصے نامکمل ہیں۔ ہم تمام مواد مکمل کرنے کے لیے سرگرمی سے کام کر رہے ہیں۔ [پیش رفت دیکھیں →](workshop/README.md)

### تفاعلی ورکشاپ مواد
**براؤزر پر مبنی ٹولز اور رہنمائی والی مشقوں کے ذریعے جامع عملی سیکھنا**

ہمارا ورکشاپ مواد ایک منظم، تفاعلی تعلیمی تجربہ فراہم کرتا ہے جو اوپر دیے گئے باب وار نصاب کی تکمیل کرتا ہے۔ یہ ورکشاپ خود رفتار سیکھنے اور انسٹرکٹر کی رہنمائی میں ہونے والے سیشنز، دونوں کے لیے تیار کی گئی ہے۔

#### 🛠️ ورکشاپ کی خصوصیات
- **براؤزر پر مبنی انٹرفیس**: تلاش، نقل اور تھیم کی خصوصیات والی مکمل MkDocs سے تقویت یافتہ ورکشاپ
- **GitHub Codespaces کا انضمام**: ایک کلک سے ترقیاتی ماحول کی ترتیب
- **منظم تعلیمی راستہ**: 8 ماڈیولز پر مشتمل رہنمائی شدہ مشقیں (کل 3 تا 4 گھنٹے)
- **بتدریج طریقۂ کار**: تعارف → انتخاب → توثیق → ساخت کا جائزہ → ترتیب → تخصیص → صفائی → اختتام
- **تفاعلی DevContainer ماحول**: پہلے سے ترتیب دیے گئے ٹولز اور انحصار

#### 📚 ورکشاپ کے ماڈیولز کی ساخت
ورکشاپ میں **8 ماڈیولز پر مشتمل بتدریج طریقۂ کار** اپنایا گیا ہے جو آپ کو دریافت سے لے کر تعیناتی میں مہارت تک لے جاتا ہے:

| ماڈیول | موضوع | آپ کیا کریں گے | دورانیہ |
|--------|-------|----------------|----------|
| **0. تعارف** | ورکشاپ کا جائزہ | سیکھنے کے مقاصد، پیشگی تقاضے اور ورکشاپ کی ساخت سمجھیں | 15 منٹ |
| **1. انتخاب** | ٹیمپلیٹ کی دریافت | AZD ٹیمپلیٹس دریافت کریں اور اپنے منظرنامے کے لیے درست AI ٹیمپلیٹ منتخب کریں | 20 منٹ |
| **2. توثیق** | تعینات کریں اور تصدیق کریں | ٹیمپلیٹ کو تعینات کریں `azd up` اور بنیادی ڈھانچے کے درست کام کرنے کی توثیق کریں | 30 منٹ |
| **3. ساخت کا جائزہ** | ساخت سمجھیں | ٹیمپلیٹ کی ساخت، Bicep فائلوں اور کوڈ کی تنظیم کا جائزہ لینے کے لیے GitHub Copilot استعمال کریں | 30 منٹ |
| **4. ترتیب** | azure.yaml کا تفصیلی جائزہ | مہارت حاصل کریں `azure.yaml` ترتیب، لائف سائیکل ہُکس اور ماحول کے متغیرات میں | 30 منٹ |
| **5. تخصیص** | اپنی ضرورت کے مطابق بنائیں | AI Search، ٹریسنگ اور جانچ فعال کریں، اور اپنے منظرنامے کے مطابق تخصیص کریں | 45 منٹ |
| **6. صفائی** | صاف کریں | وسائل کو محفوظ طریقے سے غیر مختص کریں `azd down --purge` | 15 منٹ |
| **7. اختتام** | اگلے مراحل | حاصل کردہ کامیابیوں اور اہم تصورات کا جائزہ لیں، اور اپنا تعلیمی سفر جاری رکھیں | 15 منٹ |

**ورکشاپ کا طریقۂ کار:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 ورکشاپ شروع کرنا
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 ورکشاپ کے تعلیمی نتائج
ورکشاپ مکمل کرنے کے بعد، شرکا یہ کر سکیں گے:
- **پیداواری AI ایپلی کیشنز تعینات کریں**: Microsoft Foundry سروسز کے ساتھ AZD استعمال کریں
- **کثیر ایجنٹ ساختوں میں مہارت حاصل کریں**: ہم آہنگ AI ایجنٹ حل نافذ کریں
- **سیکیورٹی کے بہترین طریقے نافذ کریں**: توثیق اور رسائی کا کنٹرول ترتیب دیں
- **وسعت کے لیے بہتر بنائیں**: کم لاگت اور اعلیٰ کارکردگی والی تعیناتیاں ڈیزائن کریں
- **تعیناتی کے مسائل حل کریں**: عام مسائل آزادانہ طور پر حل کریں

#### 📖 ورکشاپ کے وسائل
- **🎥 تفاعلی رہنمائی**: [ورکشاپ کا مواد](workshop/README.md) - براؤزر پر مبنی تعلیمی ماحول
- **📋 ماڈیول وار ہدایات**:
  - [0. تعارف](workshop/docs/instructions/0-Introduction.md) - ورکشاپ کا جائزہ اور مقاصد
  - [1. انتخاب](workshop/docs/instructions/1-Select-AI-Template.md) - AI ٹیمپلیٹس تلاش اور منتخب کریں
  - [2. توثیق](workshop/docs/instructions/2-Validate-AI-Template.md) - ٹیمپلیٹس تعینات اور ان کی تصدیق کریں
  - [3. ساخت کا جائزہ](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - ٹیمپلیٹ کی ساخت کا جائزہ لیں
  - [4. ترتیب](workshop/docs/instructions/4-Configure-AI-Template.md) - azure.yaml میں مہارت حاصل کریں
  - [5. تخصیص](workshop/docs/instructions/5-Customize-AI-Template.md) - اپنے منظرنامے کے مطابق تخصیص کریں
  - [6. صفائی](workshop/docs/instructions/6-Teardown-Infrastructure.md) - وسائل صاف کریں
  - [7. اختتام](workshop/docs/instructions/7-Wrap-up.md) - جائزہ اور اگلے مراحل
- **🛠️ AI ورکشاپ لیب**: [AI ورکشاپ لیب](docs/chapter-02-ai-development/ai-workshop-lab.md) - AI پر مرکوز مشقیں
- **💡 فوری آغاز**: [ورکشاپ کی ترتیب کی رہنمائی](workshop/README.md#browser-based-guide) - ماحول کی ترتیب

**ان کے لیے موزوں**: کارپوریٹ تربیت، یونیورسٹی کے کورسز، خود رفتار سیکھنے اور ڈویلپر بوٹ کیمپس کے لیے۔

---

## 📖 تفصیلی جائزہ: AZD کی صلاحیتیں

بنیادی باتوں سے آگے، AZD پیداواری تعیناتیوں کے لیے طاقتور خصوصیات فراہم کرتا ہے:

- **ٹیمپلیٹ پر مبنی تعیناتیاں** - ایپلی کیشن کے عام طریقوں کے لیے پہلے سے تیار ٹیمپلیٹس استعمال کریں
- **بنیادی ڈھانچے کا کوڈ** - Bicep یا Terraform کے ذریعے Azure وسائل کا انتظام کریں  
- **مربوط طریقۂ کار** - ایپلی کیشنز کے وسائل بآسانی فراہم کریں، انہیں تعینات کریں اور ان کی نگرانی کریں
- **ڈویلپرز کے لیے موزوں** - ڈویلپرز کی پیداواری صلاحیت اور تجربے کو بہتر بنانے کے لیے تیار کیا گیا

### **AZD + Microsoft Foundry: AI تعیناتیوں کے لیے بہترین**

**AI حل کے لیے AZD کیوں?** AZD ان بڑے چیلنجز سے نمٹتا ہے جن کا AI ڈویلپرز کو سامنا ہوتا ہے:

- **AI کے لیے تیار ٹیمپلیٹس** - Microsoft Foundry Models، Azure AI Services اور ML ورک لوڈز کے لیے پہلے سے ترتیب دیے گئے ٹیمپلیٹس
- **محفوظ AI تعیناتیاں** - AI سروسز، API کیز اور ماڈل اینڈ پوائنٹس کے لیے بلٹ اِن سیکیورٹی طریقے  
- **پیداواری AI کے طریقے** - قابلِ توسیع اور کم لاگت AI ایپلی کیشنز کی تعیناتی کے بہترین طریقے
- **AI کے مکمل طریقۂ کار** - ماڈل کی تیاری سے پیداواری تعیناتی تک، مناسب نگرانی کے ساتھ
- **لاگت کی بہتری** - AI ورک لوڈز کے لیے وسائل مختص کرنے اور وسعت دینے کی دانشمندانہ حکمت عملیاں
- **Microsoft Foundry کا انضمام** - Microsoft Foundry ماڈل کیٹلاگ اور اینڈ پوائنٹس سے بآسانی رابطہ

---

## 🎯 ٹیمپلیٹس اور مثالوں کی لائبریری

### نمایاں: Microsoft Foundry ٹیمپلیٹس
**اگر آپ AI ایپلی کیشنز تعینات کر رہے ہیں تو یہاں سے شروع کریں!**

> **نوٹ:** یہ ٹیمپلیٹس AI کے مختلف طریقوں کی مثالیں پیش کرتے ہیں۔ کچھ بیرونی Azure Samples ہیں، جبکہ دیگر مقامی طور پر نافذ کیے گئے ہیں۔

| ٹیمپلیٹ | باب | پیچیدگی | سروسز | قسم |
|----------|---------|------------|----------|------|
| [**AI چیٹ کے ساتھ آغاز کریں**](https://github.com/Azure-Samples/get-started-with-ai-chat) | باب 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | بیرونی |
| [**AI ایجنٹس کے ساتھ آغاز کریں**](https://github.com/Azure-Samples/get-started-with-ai-agents) | باب 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| بیرونی |
| [**Azure Search + OpenAI ڈیمو**](https://github.com/Azure-Samples/azure-search-openai-demo) | باب 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (طے شدہ) + Storage | بیرونی |
| [**OpenAI Chat App کا فوری آغاز**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | باب 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | بیرونی |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | باب 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | بیرونی |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | باب 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | بیرونی |
| [**ریٹیل کثیر ایجنٹ حل**](examples/retail-scenario.md) | باب 5 | ⭐⭐⭐⭐ | تجویز کردہ ساخت اور بنیادی ڈھانچے کا ڈھانچہ؛ ایپلی کیشن کا نفاذ درکار ہے | **مقامی خاکہ** |

### نمایاں: سیکھنے کے مکمل منظرنامے
**سیکھنے کے ٹیمپلیٹس ابواب کے مطابق ترتیب دیے گئے ہیں؛ ہر اصل پروجیکٹ کی حالت کی تصدیق کریں**

درج ذیل `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`، اور `contoso-chat` ریپوزٹریز کو **محفوظ شدہ آرکائیو میں منتقل کیا گیا تھا**
جب 10 دسمبر 2026 کو جانچ کی گئی۔ ان کے نیچے دیے گئے لنکس تاریخی حوالہ ہیں،
نہ کہ برقرار رکھی جانے والی تعیناتی کی سفارشات۔ استعمال کریں
[مقامی ایپلی کیشنز](examples/README.md) یا ایسے فعال ٹیمپلیٹ کا جس کے پیشگی تقاضوں کا
آپ نے جائزہ لیا ہو۔ یہاں کسی بیرونی ٹیمپلیٹ کو پیداواری استعمال کے لیے مصدقہ قرار نہیں دیا گیا۔

| ٹیمپلیٹ | تعلیمی باب | پیچیدگی | سیکھنے کا اہم نکتہ |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | باب 2 | ⭐ | بنیادی AI تعیناتی کے طریقے |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | باب 2 | ⭐⭐ | Azure AI Search کے ساتھ RAG کا نفاذ |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | باب 2 | ⭐⭐ | ایجنٹ سے چلنے والی چیٹ اور نمونے کے لیے مخصوص جانچ کے ٹیسٹ |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | باب 5 | ⭐⭐⭐ | ایجنٹ فریم ورک اور فنکشن کالنگ |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | باب 8 | ⭐⭐⭐ | انٹرپرائز AI آرکیسٹریشن |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | باب 5 | ⭐⭐⭐⭐ | کسٹمر اور انوینٹری ایجنٹس کے ساتھ ملٹی ایجنٹ آرکیٹیکچر |

### مثال کے ذریعے سیکھنے کی قسم

> **📌 مقامی بمقابلہ بیرونی مثالیں:**  
> **مقامی مثالیں** (اس ریپو میں) = نفاذ کی صورتِ حال اور لازمی شرائط جاننے کے لیے مثال کا README دیکھیں
> **بیرونی مثالیں** (Azure نمونے) = منسلک ریپوزٹریز کلون کریں

#### مقامی مثالیں (استعمال کے لیے تیار)
- [**ریٹیل ملٹی ایجنٹ حل**](examples/retail-scenario.md) - ARM انفراسٹرکچر کے خاکے کے ساتھ آرکیٹیکچر بلیوپرنٹ
  - مجوزہ کسٹمر اور انوینٹری ایجنٹ کے کردار
  - نگرانی، جانچ اور ایپلیکیشن کوڈ کو نافذ اور تصدیق کرنا ضروری ہے
  - صرف وسائل فراہم کرنے سے فعال ریٹیل ایپلیکیشن نہیں بنتی

#### مقامی مثالیں - کنٹینر ایپلیکیشنز (باب 2-5)
**اس ریپوزٹری میں کنٹینر کی مکمل تعیناتی کی مثالیں:**
- [**کنٹینر ایپ کی مثالیں**](examples/container-app/README.md) - کنٹینرائزڈ تعیناتیوں کے لیے مکمل رہنما
  - [سادہ Flask API](../../examples/container-app/simple-flask-api) - اسکیل ٹو زیرو کے ساتھ بنیادی REST API
  - [مائیکروسروسز آرکیٹیکچر](../../examples/container-app/microservices) - دو سروسز پر مشتمل تدریسی نمونہ؛ پروڈکشن کے لیے مزید مضبوطی درکار ہے
  - فوری آغاز، پروڈکشن اور جدید تعیناتی کے طریقے
  - نگرانی، سیکیورٹی اور لاگت کی بہتری سے متعلق رہنمائی

#### بیرونی مثالیں - سادہ ایپلیکیشنز (باب 1-2)
**تاریخی حوالے اور کنٹینر کی ایک فعال مثال (استعمال سے پہلے صورتِ حال کی تصدیق کریں):**
- [سادہ ویب ایپ - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - تعیناتی کے بنیادی طریقے
- [جامد ویب سائٹ - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - جامد مواد کی تعیناتی
- [کنٹینر ایپ - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API کی تعیناتی

#### بیرونی مثالیں - ڈیٹابیس انضمام (باب 3-4)  
- [ڈیٹابیس ایپ - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - ڈیٹابیس کنکشن کے طریقے
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - سرورلیس ڈیٹا ورک فلو

#### بیرونی مثالیں - جدید طریقے (باب 4-8)
- [Java مائیکروسروسز](https://github.com/Azure-Samples/java-microservices-aca-lab) - متعدد سروسز والے آرکیٹیکچر
- [Container Apps جابز](https://github.com/Azure-Samples/container-apps-jobs) - پس منظر میں پروسیسنگ  
- [انٹرپرائز ML پائپ لائن](https://github.com/Azure/mlops-v2) - MLOps کے حوالہ جاتی طریقے؛ براہِ راست استعمال کے لیے AZD ٹیمپلیٹ نہیں

### بیرونی ٹیمپلیٹ مجموعے
- [**سرکاری AZD ٹیمپلیٹ گیلری**](https://azure.github.io/awesome-azd/) - سرکاری اور کمیونٹی ٹیمپلیٹس کا منتخب مجموعہ
- [**Azure Developer CLI ٹیمپلیٹس**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learn ٹیمپلیٹ دستاویزات
- [**مثالوں کی ڈائریکٹری**](examples/README.md) - تفصیلی وضاحتوں کے ساتھ مقامی تعلیمی مثالیں

---

## 📚 سیکھنے کے وسائل اور حوالہ جات

### فوری حوالہ جات
- [**کمانڈز کی مختصر فہرست**](resources/cheat-sheet.md) - باب وار ترتیب دی گئی ضروری azd کمانڈز
- [**اصطلاحات کی فہرست**](resources/glossary.md) - Azure اور azd کی اصطلاحات  
- [**عمومی سوالات**](resources/faq.md) - سیکھنے کے باب کے لحاظ سے عام سوالات
- [**مطالعے کی رہنما کتاب**](resources/study-guide.md) - جامع عملی مشقیں

### عملی ورکشاپس
- [**AI ورکشاپ لیب**](docs/chapter-02-ai-development/ai-workshop-lab.md) - اپنے AI حلوں کو AZD کے ذریعے تعینات کرنے کے قابل بنائیں (2-3 گھنٹے)
- [**انٹرایکٹو ورکشاپ**](workshop/README.md) - MkDocs اور GitHub Codespaces کے ساتھ 8 ماڈیولز کی رہنمائی پر مبنی مشقیں
  - ترتیب یہ ہے: تعارف → انتخاب → توثیق → تجزیہ → تشکیل → تخصیص → ختم کرنا → اختتام

### بیرونی تعلیمی وسائل
- [Azure Developer CLI دستاویزات](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure آرکیٹیکچر سینٹر](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure قیمت کیلکولیٹر](https://azure.microsoft.com/pricing/calculator/)
- [Azure سروس کی صورتِ حال](https://status.azure.com/)

### آپ کے ایڈیٹر کے لیے AI ایجنٹ کی مہارتیں
- [**skills.sh پر Microsoft Azure کی مہارتیں**](https://skills.sh/microsoft/github-copilot-for-azure) - Azure AI، Foundry، تعیناتی، تشخیص، لاگت کی بہتری اور مزید کے لیے ایجنٹس کی 37 کھلی مہارتیں۔ انہیں GitHub Copilot، Cursor، Claude Code یا کسی بھی معاون ایجنٹ میں انسٹال کریں:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 فوری خرابیوں کا سراغ لگانے کی رہنما کتاب

**ابتدائی صارفین کو پیش آنے والے عام مسائل اور فوری حل:**

<details>
<summary><strong>❌ "azd: کمانڈ نہیں ملی"</strong></summary>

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
<summary><strong>❌ "کوئی سبسکرپشن نہیں ملی" یا "سبسکرپشن سیٹ نہیں ہے"</strong></summary>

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
<summary><strong>❌ "InsufficientQuota" یا "کوٹہ ختم ہو گیا"</strong></summary>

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
<summary><strong>❌ "azd up" درمیان میں ناکام ہو جاتا ہے</strong></summary>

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
<summary><strong>❌ "توثیق ناکام ہوئی" یا "ٹوکن کی میعاد ختم ہو گئی"</strong></summary>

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
<summary><strong>❌ "وسیلہ پہلے سے موجود ہے" یا نام کا تصادم</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ ٹیمپلیٹ کی تعیناتی میں بہت زیادہ وقت لگ رہا ہے</strong></summary>

**انتظار کے معمول کے دورانیے:**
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
<summary><strong>❌ "اجازت نہیں" یا "رسائی ممنوع"</strong></summary>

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

### 📚 خرابیوں کا سراغ لگانے کے مکمل وسائل

- **عام مسائل کی رہنما کتاب:** [تفصیلی حل](docs/chapter-07-troubleshooting/common-issues.md)
- **AI سے متعلق مخصوص مسائل:** [AI خرابیوں کا سراغ](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **ڈیبگنگ کی رہنما کتاب:** [مرحلہ وار ڈیبگنگ](docs/chapter-07-troubleshooting/debugging.md)
- **مدد حاصل کریں:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 کورس کی تکمیل اور سرٹیفکیشن

### پیش رفت کا سراغ
ہر باب میں اپنی سیکھنے کی پیش رفت کا سراغ رکھیں:

- [ ] **باب 1**: بنیاد اور فوری آغاز ✅
- [ ] **باب 2**: AI کو ترجیح دینے والی ڈیولپمنٹ ✅  
- [ ] **باب 3**: تشکیل اور توثیق ✅
- [ ] **باب 4**: کوڈ کے ذریعے انفراسٹرکچر اور تعیناتی ✅
- [ ] **باب 5**: ملٹی ایجنٹ AI حل ✅
- [ ] **باب 6**: تعیناتی سے پہلے توثیق اور منصوبہ بندی ✅
- [ ] **باب 7**: خرابیوں کا سراغ اور ڈیبگنگ ✅
- [ ] **باب 8**: پروڈکشن اور انٹرپرائز کے طریقے ✅

### سیکھنے کی تصدیق
ہر باب مکمل کرنے کے بعد، اپنے علم کی تصدیق ان طریقوں سے کریں:
1. **عملی مشق**: باب کی عملی تعیناتی مکمل کریں
2. **علم کی جانچ**: اپنے باب کے عمومی سوالات کا جائزہ لیں
3. **کمیونٹی میں گفتگو**: Azure Discord میں اپنا تجربہ شیئر کریں
4. **اگلا باب**: اگلی پیچیدگی کی سطح پر جائیں

### کورس مکمل کرنے کے فوائد
تمام ابواب مکمل کرنے پر آپ کے پاس یہ سب ہوگا:
- **پروڈکشن کا تجربہ**: Azure پر حقیقی AI ایپلیکیشنز تعینات کی ہوں گی
- **پیشہ ورانہ مہارتیں**: انٹرپرائز کے لیے تیار تعیناتی کی صلاحیتیں  
- **کمیونٹی میں شناخت**: Azure ڈیولپر کمیونٹی کے فعال رکن
- **کیریئر میں ترقی**: AZD اور AI تعیناتی کی مطلوبہ مہارت

---

## 🤝 کمیونٹی اور معاونت

### مدد اور معاونت حاصل کریں
- **تکنیکی مسائل**: [بگز کی اطلاع دیں اور خصوصیات کی درخواست کریں](https://github.com/microsoft/azd-for-beginners/issues)
- **سیکھنے سے متعلق سوالات**: [Microsoft Azure Discord کمیونٹی](https://discord.gg/microsoft-azure) اور [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **AI سے متعلق مخصوص مدد**: شامل ہوں [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **دستاویزات**: [Azure Developer CLI کی سرکاری دستاویزات](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Microsoft Foundry Discord کی کمیونٹی سے حاصل بصیرتیں

**کمیونٹی میں زیرِ بحث موضوعات:**
- متعدد سروسز کی تعیناتی، اسناد کا انتظام اور پروڈکشن کی تیاری
- AI کے مخصوص ٹیمپلیٹس، خرابیوں کا سراغ لگانے کی رہنما کتابیں اور بہترین طریقے

**ہماری کمیونٹی میں شامل ہوں تاکہ:**
- اپنے AZD + AI تجربات شیئر کریں اور مدد حاصل کریں
- نئے AI ٹیمپلیٹس کے ابتدائی پیش منظر تک رسائی حاصل کریں
- AI تعیناتی کے بہترین طریقوں میں تعاون کریں
- AI + AZD خصوصیات کی مستقبل کی تیاری پر اثرانداز ہوں

### کورس میں تعاون
ہم تعاون کا خیرمقدم کرتے ہیں! براہِ کرم ہماری [تعاون کی رہنما کتاب](CONTRIBUTING.md) میں درج ذیل تفصیلات پڑھیں:
- **مواد میں بہتری**: موجودہ ابواب اور مثالوں کو بہتر بنائیں
- **نئی مثالیں**: حقیقی دنیا کے منظرنامے اور ٹیمپلیٹس شامل کریں  
- **ترجمہ**: کثیر لسانی معاونت برقرار رکھنے میں مدد کریں
- **بگز کی رپورٹیں**: درستگی اور وضاحت بہتر بنائیں
- **کمیونٹی کے معیار**: ہماری سب کو شامل رکھنے والی کمیونٹی کی ہدایات پر عمل کریں

---

## 📄 کورس کی معلومات

### لائسنس
یہ پروجیکٹ MIT لائسنس کے تحت لائسنس یافتہ ہے - تفصیلات کے لیے [LICENSE](../../LICENSE) فائل دیکھیں۔

### Microsoft کے متعلقہ تعلیمی وسائل

ہماری ٹیم سیکھنے کے دیگر جامع کورسز بھی تیار کرتی ہے:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![ابتدائی افراد کے لیے LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![ابتدائی افراد کے لیے LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![ابتدائی افراد کے لیے LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / ایج / MCP / ایجنٹس
[![ابتدائی افراد کے لیے AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![ابتدائی افراد کے لیے ایج AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![ابتدائی افراد کے لیے MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![ابتدائی افراد کے لیے AI ایجنٹس](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### جنریٹو AI سلسلہ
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
 
### Copilot سلسلہ
[![AI کے ساتھ جوڑی بنا کر پروگرامنگ کے لیے Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C کے لیے Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot Adventure](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ کورس کی رہنمائی

**🚀 سیکھنا شروع کرنے کے لیے تیار ہیں?**

**ابتدائی افراد**: یہاں سے شروع کریں [باب 1: بنیاد اور فوری آغاز](#-chapter-1-foundation--quick-start)  
**AI ڈیولپرز**: براہِ راست جائیں [باب 2: AI-مرکوز ڈیولپمنٹ](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**تجربہ کار ڈیولپرز**: یہاں سے آغاز کریں [باب 3: ترتیب اور توثیق](#️-chapter-3-configuration--authentication)

**اگلے مراحل**: [باب 1 شروع کریں - AZD کی بنیادی باتیں](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->