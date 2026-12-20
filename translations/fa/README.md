# AZD برای مبتدیان: سفری ساختاریافته برای یادگیری

![AZD برای مبتدیان](../../translated_images/fa/azdbeginners.5527441dd9f74068.webp) 

[![ناظران GitHub](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![انشعاب‌های GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![ستاره‌های GitHub](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![دیسکورد Azure](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![دیسکورد Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### ترجمه‌های خودکار (همیشه به‌روز)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[عربی](../ar/README.md) | [بنگالی](../bn/README.md) | [بلغاری](../bg/README.md) | [برمه‌ای (میانمار)](../my/README.md) | [چینی (ساده‌شده)](../zh-CN/README.md) | [چینی (سنتی، هنگ‌کنگ)](../zh-HK/README.md) | [چینی (سنتی، ماکائو)](../zh-MO/README.md) | [چینی (سنتی، تایوان)](../zh-TW/README.md) | [کرواتی](../hr/README.md) | [چکی](../cs/README.md) | [دانمارکی](../da/README.md) | [هلندی](../nl/README.md) | [استونیایی](../et/README.md) | [فنلاندی](../fi/README.md) | [فرانسوی](../fr/README.md) | [آلمانی](../de/README.md) | [یونانی](../el/README.md) | [عبری](../he/README.md) | [هندی](../hi/README.md) | [مجاری](../hu/README.md) | [اندونزیایی](../id/README.md) | [ایتالیایی](../it/README.md) | [ژاپنی](../ja/README.md) | [کانارا](../kn/README.md) | [خِمِری](../km/README.md) | [کره‌ای](../ko/README.md) | [لیتوانیایی](../lt/README.md) | [مالایی](../ms/README.md) | [مالایالم](../ml/README.md) | [مراتی](../mr/README.md) | [نپالی](../ne/README.md) | [پیجین نیجریه‌ای](../pcm/README.md) | [نروژی](../no/README.md) | [فارسی (فارسی)](./README.md) | [لهستانی](../pl/README.md) | [پرتغالی (برزیل)](../pt-BR/README.md) | [پرتغالی (پرتغال)](../pt-PT/README.md) | [پنجابی (گرمُکھی)](../pa/README.md) | [رومانیایی](../ro/README.md) | [روسی](../ru/README.md) | [صربی (سیریلیک)](../sr/README.md) | [اسلواکی](../sk/README.md) | [اسلوونیایی](../sl/README.md) | [اسپانیایی](../es/README.md) | [سواحیلی](../sw/README.md) | [سوئدی](../sv/README.md) | [تاگالوگ (فیلیپینی)](../tl/README.md) | [تامیلی](../ta/README.md) | [تلوگو](../te/README.md) | [تایلندی](../th/README.md) | [ترکی](../tr/README.md) | [اوکراینی](../uk/README.md) | [اردو](../ur/README.md) | [ویتنامی](../vi/README.md)

> **ترجیح می‌دهید مخزن را به‌صورت محلی کلون کنید؟?**
>
> این مخزن شامل ترجمه‌هایی به بیش از ۵۰ زبان است که حجم دانلود را به‌طور چشمگیری افزایش می‌دهد. برای کلون‌کردن مخزن بدون ترجمه‌ها، از دریافت گزینشی استفاده کنید:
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
> به این ترتیب، هرآنچه برای گذراندن دوره نیاز دارید در اختیار خواهید داشت و دانلود بسیار سریع‌تر انجام می‌شود.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 تازه‌های azd امروز

> **مبنای اعتبارسنجی نمونه‌ها (2026-12-10):** جدیدترین نسخهٔ پایدار هسته،
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> این نسخه، جایگزینی متغیرهای محیطی را طوری تغییر می‌دهد که نقل‌قول‌ها، بک‌اسلش‌ها،
> و نویسه‌های خط جدید در Bicep/و پارامترهای Terraform حفظ شوند. خط لوله‌های موجود باید دوباره اجرا شوند
> `azd pipeline config` و تغییرات تولیدشده بررسی شوند. پشتیبانی جدید از ارائه‌دهندهٔ افزونه
> `azd infra generate` همچنان در وضعیت **پیش‌نمایش است**.
> برای دیدن [گزارش اعتبارسنجی نمونه](examples/VALIDATION.md) و آنچه واقعاً
> بررسی شده است، به آن مراجعه کنید؛ بررسی یک نسخه، اثبات موفقیت‌آمیزبودن استقرار در فضای ابری نیست.

### بررسی‌های نمونهٔ دسامبر برای یادگیری شما چه معنایی دارند؟

با [چهار نمونهٔ محلی برنامه](examples/README.md)شروع کنید که برایشان
شواهد اعتبارسنجی مبتنی بر Azure با تاریخ مشخص وجود دارد. موجودی خرده‌فروشی و فراخوانی‌های embedding
هم با موفقیت گذرانده شدند، اما استقرار کامل خرده‌فروشی چندمنطقه‌ای همچنان مسدود است؛
کانتینرهای آن نمونه‌های جایگزین هستند، نه یک برنامهٔ چندعاملیِ قابل‌اجرا.

ساخت کامل تصویر [dev-container مربوط به Bookworm](docs/chapter-01-foundation/dev-containers.md)
موفق است. اجرای پیش‌فرض پس از ایجاد، در شبکهٔ اعتبارسنجی با خطاهای TLS مربوط به PyPI عمومی روبه‌رو شد؛
اما یک آینهٔ مشخص با تأیید گواهی، راه‌اندازی را کامل کرد. از میان ده
مخزن خارجیِ تثبیت‌شده، ۱۱ مورد از ۲۰ بررسی ساخت مؤلفه/با موفقیت انجام شد و ۹ مورد
همچنان مسدود هستند. این نتایج، استقرارهای خارجی در Azure را تأیید نمی‌کنند.
برای مسیر تمرین، از [راهنمای مطالعه](resources/study-guide.md) و برای شواهد دقیق و محدودیت‌ها، از
[گزارش اعتبارسنجی](examples/VALIDATION.md) استفاده کنید.

> 📌 **به‌روزرسانی GA مربوط به Foundry (2026-11-09):** بستهٔ **`microsoft.foundry` نسخهٔ 1.0 اکنون به‌طور عمومی در دسترس است**, که در تاریخ [۵ نوامبر ۲۰۲۶](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)اعلام شد. از **`azd >= 1.37.0`** استفاده کنید و آن را با `azd ext install microsoft.foundry`نصب کنید. برای راه‌اندازی، آزمایش محلی و استقرار، [راهنمای گام‌به‌گام عامل میزبانی‌شده](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) را دنبال کنید. این به‌روزرسانی براساس راهنمای منتشرشده است، نه استقرار زنده در Azure؛ عرضهٔ عمومی بسته به این معنا نیست که همهٔ ویژگی‌های اختیاری، افزونه‌ها یا SDKها نیز به‌طور عمومی در دسترس هستند.

Azure Developer CLI از انواع مختلفی از برنامه‌ها، از جمله برنامه‌های وب، APIها و عامل‌های هوش مصنوعی، از طریق میزبان‌ها، قالب‌ها و افزونه‌های پشتیبانی‌شده پشتیبانی می‌کند.

این یعنی برای شما چه؟

- **بسته‌ای با عرضهٔ عمومی برای توسعه با Foundry.** `microsoft.foundry` هفت افزونهٔ اصلی، از جمله agents، projects و Agent Inspector را نصب می‌کند. کد عامل و تنظیمات استقرار آن در `azure.yaml`.
- **ابتدا کدتان را محلی آزمایش کنید و سپس مستقر کنید.** از `azd ai agent init --deploy-mode code`, `azd provision`، و `azd ai agent run` برای بررسی درخواست‌ها و پاسخ‌های محلی استفاده کنید. سپس از `azd deploy` برای ساخت از راه دور در Foundry استفاده کنید؛ بدون نیاز به ساخت محلی کانتینر.
- **کیفیت را جداگانه ارزیابی کنید.** برای **`azure.ai.evaluations`** نصب کنید تا `azd ai eval generate`, `init`، و `run start`را داشته باشید؛ این مورد در بسته گنجانده نشده است. مجموعه‌داده‌ها و معیارهای ارزیابیِ بازبینی‌شده را همراه کدتان نگه دارید. برای پروژه‌های قدیمی‌تر، از [راهنمای مهاجرت ارزیابی و بهینه‌سازی](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **پیکربندی را در CI/و CD.** پس از اجرای موفق `azd up`، یک خط لوله را با `azd pipeline config`پیکربندی کنید. بسته را روی اجراکننده نصب کنید و تنظیمات تولیدشدهٔ احراز هویت و محیط را نگه دارید.
- **بهبودهای ساده برای کارهای روزمره.** نسخه‌های اخیر، `azd init` را idempotent کردند (تا اجرای دوبارهٔ آن بی‌خطر باشد)، `azd auth login` توکن‌های منقضی‌شده را به‌طور خودکار پاک کردند و یک `azd tool` درخواست راه‌اندازی اولیهٔ کاربرپسند افزودند.
- **جریان کاری اصلی تغییر نکرده است.** چه برنامهٔ فهرست کارها، ریزخدمت یا راهکار هوش مصنوعی چندعاملی مستقر کنید، فرمان‌ها یکسان هستند.

> **نکته‌ای برای کاربران Aspire:** مایکروسافت اکنون محصول را به‌سادگی **Aspire** ((که پیش‌تر «.NET Aspire» نام داشت))می‌نامد. پشتیبانی azd از Aspire تغییری نکرده است—فقط نام به‌روز شده.

اگر قبلاً از azd استفاده کرده‌اید، پشتیبانی از هوش مصنوعی گسترشی طبیعی است، نه ابزاری جداگانه یا مسیری پیشرفته. اگر تازه شروع می‌کنید، یک جریان کاری یاد می‌گیرید که برای همه‌چیز کاربرد دارد.

---

## 🚀 Azure Developer CLI چیست (azd)?

**Azure Developer CLI (azd)** ابزاری خط فرمان و سازگار با توسعه‌دهندگان است که استقرار برنامه‌ها در Azure را ساده می‌کند. به‌جای ایجاد و اتصال دستی ده‌ها منبع Azure، می‌توانید کل برنامه‌ها را با یک فرمان مستقر کنید.

### جادوی `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

قالب، برنامه و پیکربندی زیرساخت را فراهم می‌کند. استقرار موفق همچنان به سرویس‌های پشتیبانی‌شده نیاز دارد؛/مدل‌ها، سهمیه و مجوزهای کافی، ورودی‌های درست و تأیید برنامهٔ مستقرشده نیز لازم‌اند. `azd up` به‌طور خودکار یک قالب را امن، منطبق با مقررات یا آمادهٔ محیط عملیاتی نمی‌کند.

---

## ❓ تفاوت Azure Developer CLI و Azure CLI چیست؟

این رایج‌ترین پرسشی است که مبتدیان می‌پرسند. پاسخ ساده این است:

| ویژگی | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **هدف** | مدیریت منابع منفرد Azure | استقرار برنامه‌های کامل |
| **رویکرد** | متمرکز بر زیرساخت | متمرکز بر برنامه |
| **نمونه** | `az webapp create --name myapp...` | `azd up` |
| **منحنی یادگیری** | باید سرویس‌های Azure را بشناسید | فقط باید برنامه‌تان را بشناسید |
| **مناسب برای** | DevOps، زیرساخت | توسعه‌دهندگان، نمونه‌سازی اولیه |

### تشبیهی ساده

- **Azure CLI** مثل داشتن همهٔ ابزارهای ساخت خانه است—چکش، اره و میخ. می‌توانید هر چیزی بسازید، اما باید ساخت‌وساز را بلد باشید.
- **Azure Developer CLI** مثل استخدام پیمانکار است—می‌گویید چه می‌خواهید و او کار ساخت را انجام می‌دهد.

### چه زمانی از هرکدام استفاده کنیم

| سناریو | از این استفاده کنید |
|----------|----------|
| «می‌خواهم برنامهٔ وبم را سریع مستقر کنم» | `azd up` |
| «باید فقط یک حساب ذخیره‌سازی ایجاد کنم» | `az storage account create` |
| «دارم یک برنامهٔ کامل هوش مصنوعی می‌سازم» | `azd init --template azure-search-openai-demo` |
| «باید یک منبع Azure مشخص را اشکال‌زدایی کنم» | `az resource show` |
| «می‌خواهم در محیط عملیاتیِ پیکربندی‌شده‌ام مستقر کنم» | پیش از استقرار، پیکربندی، دسترسی، هزینه و کنترل‌های عملیاتی را بررسی کنید `azd up --environment production` |

### آن‌ها در کنار هم کار می‌کنند!

AZD و Azure CLI احراز هویت و پیکربندی جداگانه‌ای دارند. برای AZD از `azd auth login` و زمانی که یک هوک یا فرمان عیب‌یابی صراحتاً به Azure CLI نیاز دارد، از `az login` استفاده کنید. می‌توانید از هر دو استفاده کنید:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 قالب‌ها را در Awesome AZD پیدا کنید

از صفر شروع نکنید! **Awesome AZD** مجموعه‌ای از قالب‌های آمادهٔ استقرار است که جامعهٔ کاربری گردآوری کرده است:

| منبع | توضیحات |
|----------|-------------|
| 🔗 [**گالری Awesome AZD**](https://azure.github.io/awesome-azd/) | بیش از ۲۰۰ قالب را با امکان استقرار تنها با یک کلیک مرور کنید |
| 🔗 [**ارسال قالب**](https://github.com/Azure/awesome-azd/issues) | قالب خود را با جامعه به اشتراک بگذارید |
| 🔗 [**مخزن GitHub**](https://github.com/Azure/awesome-azd) | به آن ستاره بدهید و کد منبع را بررسی کنید |

### قالب‌های محبوب هوش مصنوعی در Awesome AZD

هر قالب را در پوشه‌ای جداگانه و خالی انتخاب کنید؛ فرمان‌های زیر جایگزین یکدیگرند. نویسهٔ انتهایی `.` آن پوشه را مقداردهی اولیه می‌کند.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 شروع کار در ۳ گام

پیش از شروع، مطمئن شوید دستگاهتان برای قالبی که می‌خواهید مستقر کنید آماده است:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

اگر هرکدام از بررسی‌های لازم ناموفق بود، ابتدا مشکل را برطرف کنید و سپس راه‌اندازی سریع را ادامه دهید.

### گام ۱: نصب AZD (۲ دقیقه)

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

### گام ۲: احراز هویت برای AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

اگر مطمئن نیستید به کدام‌یک نیاز دارید، جریان کامل راه‌اندازی را در [بخش نصب و راه‌اندازی](docs/chapter-01-foundation/installation.md#authentication-setup).

### گام ۳: استقرار اولین برنامه

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

انتظار می‌رود: HTTP 200 همراه با `"status": "healthy"`پیام تکمیل استقرار
به‌تنهایی اثبات نمی‌کند که برنامه کار می‌کند. نسخه قدیمی‌تر `todo-nodejs-mongo`
از قالب بایگانی شده است؛ برای شروع سریع، از نمونه محلیِ نگه‌داری‌شده استفاده کنید.

### پاک‌سازی (فراموش نکنید!)

```bash
# Review the resources before confirming their removal
azd down
```

پاک‌سازی را از پوشه نمونه انتخاب‌شده اجرا کنید و پیش از تأیید، محیط دقیق
و گروه منابع را بررسی کنید. حذف را در Azure تأیید کنید؛ ثبت درخواست
حذف به‌معنای تکمیل حذف نیست. منابع Foundry استفاده‌شدهٔ مجدد و استقرارهای ARM خرده‌فروشی
به بررسی پاک‌سازی جداگانه نیاز دارند؛ [بررسی پاک‌سازی](examples/README.md#cleanup).
اعتبارنامه‌ها، شناسه‌های خصوصی حساب/منابع و خروجی‌های محیطی را
در commitها، issueها و pull requestها قرار ندهید.

---

## 📚 نحوه استفاده از این دوره

این دوره برای **یادگیری تدریجی** طراحی شده است؛ از جایی شروع کنید که با آن راحت هستید و به‌تدریج پیش بروید:

| تجربه شما | از اینجا شروع کنید |
|-----------------|------------|
| **تازه‌کار در Azure** | [فصل ۱: مبانی](#-chapter-1-foundation--quick-start) |
| **با Azure آشنا هستید، اما با AZD نه** | [فصل ۱: مبانی](#-chapter-1-foundation--quick-start) |
| **می‌خواهید برنامه‌های هوش مصنوعی مستقر کنید** | [فصل ۲: توسعه با اولویت هوش مصنوعی](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **به تمرین عملی نیاز دارید** | [🎓 کارگاه تعاملی](workshop/README.md) - آزمایشگاه هدایت‌شدهٔ ۳ تا ۴ ساعته |
| **به الگوهای آمادهٔ محیط تولید نیاز دارید** | [فصل ۸: محیط تولید و سازمانی](#-chapter-8-production--enterprise-patterns) |

### راه‌اندازی سریع

1. **این مخزن را Fork کنید**: [![فورک‌های GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **آن را Clone کنید**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **دریافت راهنمایی**: [انجمن Azure در Discord](https://discord.com/invite/ByRwuEEgH4)

> **ترجیح می‌دهید به‌صورت محلی Clone کنید؟?**

> این مخزن بیش از ۵۰ ترجمهٔ زبانی دارد که اندازهٔ دانلود را به‌طور چشمگیری افزایش می‌دهد. برای Clone کردن بدون ترجمه‌ها، از sparse checkout استفاده کنید:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> با این روش، هرآنچه برای تکمیل دوره نیاز دارید با دانلود بسیار سریع‌تری در اختیار خواهید داشت.


## مروری بر دوره

بر Azure Developer CLI مسلط شوید (azd) از طریق فصل‌های ساختاریافته‌ای که برای یادگیری تدریجی طراحی شده‌اند. **با تمرکز ویژه بر استقرار برنامه‌های هوش مصنوعی و یکپارچه‌سازی Microsoft Foundry.**

### چرا این دوره برای توسعه‌دهندگان امروزی ضروری است

توسعه‌دهندگانی که بارهای کاری هوش مصنوعی را مستقر می‌کنند، معمولاً به راهنمایی دربارهٔ این موارد نیاز دارند:
- معماری‌های پیچیدهٔ چندسرویسی هوش مصنوعی
- بهترین روش‌های استقرار هوش مصنوعی در محیط تولید  
- یکپارچه‌سازی و پیکربندی سرویس‌های هوش مصنوعی Azure
- بهینه‌سازی هزینه برای بارهای کاری هوش مصنوعی
- عیب‌یابی مشکلات استقرارِ ویژهٔ هوش مصنوعی

### اهداف یادگیری

با تکمیل این دورهٔ ساختاریافته، شما می‌توانید:
- **تسلط بر مبانی AZD**: مفاهیم اصلی، نصب و پیکربندی
- **استقرار برنامه‌های هوش مصنوعی**: استفاده از AZD در کنار سرویس‌های Microsoft Foundry
- **پیاده‌سازی زیرساخت به‌عنوان کد**: مدیریت منابع Azure با قالب‌های Bicep
- **عیب‌یابی استقرارها**: رفع مشکلات رایج و اشکال‌زدایی
- **بهینه‌سازی برای محیط تولید**: امنیت، مقیاس‌پذیری، نظارت و مدیریت هزینه
- **ساخت راهکارهای چندعاملی**: استقرار معماری‌های پیچیدهٔ هوش مصنوعی

## پیش از شروع: حساب‌ها، دسترسی و پیش‌فرض‌ها

پیش از آغاز فصل ۱، مطمئن شوید موارد زیر آماده هستند. مراحل نصب بعدی این راهنما فرض می‌کنند که این موارد اولیه از قبل انجام شده‌اند.

- **یک اشتراک Azure**: می‌توانید از اشتراک موجود محل کار یا حساب شخصی خود استفاده کنید، یا یک [دورهٔ آزمایشی رایگان](https://aka.ms/azurefreetrial) ایجاد کنید تا شروع به کار کنید.
- **مجوز ایجاد منابع Azure**: برای بیشتر تمرین‌ها، باید دست‌کم **Contributor** دسترسی به اشتراک یا گروه منابع هدف داشته باشید. در برخی فصل‌ها ممکن است فرض شود که می‌توانید گروه‌های منابع، هویت‌های مدیریت‌شده و تخصیص‌های RBAC ایجاد کنید.
- [**یک حساب GitHub**](https://github.com): این حساب برای فورک کردن مخزن، پیگیری تغییرات خودتان و استفاده از GitHub Codespaces در کارگاه مفید است.
- **پیش‌نیازهای اجرای قالب**: برخی قالب‌ها به ابزارهای محلی مانند Node.js، Python، Java یا Docker نیاز دارند. پیش از شروع، اعتبارسنج راه‌اندازی را اجرا کنید تا ابزارهای ازدست‌رفته را زودتر پیدا کنید.
- **آشنایی مقدماتی با ترمینال**: لازم نیست متخصص باشید، اما باید با اجرای فرمان‌هایی مانند `git clone`, `azd auth login`و `azd up`.

> **کار در اشتراک سازمانی?**
> اگر محیط Azure شما را مدیر سامانه مدیریت می‌کند، از قبل مطمئن شوید که می‌توانید منابع را در اشتراک یا گروه منابع موردنظرتان مستقر کنید. در غیر این صورت، پیش از شروع درخواست اشتراک آزمایشی یا دسترسی Contributor کنید.

> **تازه‌کار در Azure?**
> برای شروع، از اشتراک آزمایشی شخصی Azure یا اشتراک پرداخت به‌ازای‌مصرف خود در https://aka.ms/azurefreetrial استفاده کنید تا بتوانید تمرین‌ها را از ابتدا تا انتها، بدون انتظار برای تأییدهای سطح مستأجر، انجام دهید.

## 🗺️ نقشهٔ دوره: پیمایش سریع بر اساس فصل

هر فصل README مخصوص خود را دارد که شامل اهداف یادگیری، شروع سریع و تمرین‌هاست:

| فصل | موضوع | درس‌ها | مدت‌زمان | پیچیدگی |
|---------|-------|---------|----------|------------|
| **[فصل ۱: مبانی](docs/chapter-01-foundation/README.md)** | شروع به کار | [مبانی AZD](docs/chapter-01-foundation/azd-basics.md) &#124; [نصب](docs/chapter-01-foundation/installation.md) &#124; [اولین پروژه](docs/chapter-01-foundation/first-project.md) | ۳۰ تا ۴۵ دقیقه | ⭐ |
| **[فصل ۲: توسعهٔ هوش مصنوعی](docs/chapter-02-ai-development/README.md)** | برنامه‌های با اولویت هوش مصنوعی | [یکپارچه‌سازی Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [عامل‌های هوش مصنوعی](docs/chapter-02-ai-development/agents.md) &#124; [استقرار مدل](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [کارگاه](docs/chapter-02-ai-development/ai-workshop-lab.md) | ۱ تا ۲ ساعت | ⭐⭐ |
| **[فصل ۳: پیکربندی](docs/chapter-03-configuration/README.md)** | احراز هویت و امنیت | [پیکربندی](docs/chapter-03-configuration/configuration.md) &#124; [احراز هویت و امنیت](docs/chapter-03-configuration/authsecurity.md) | ۴۵ تا ۶۰ دقیقه | ⭐⭐ |
| **[فصل ۴: زیرساخت](docs/chapter-04-infrastructure/README.md)** | IaC و استقرار | [راهنمای استقرار](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [تأمین منابع](docs/chapter-04-infrastructure/provisioning.md) | ۱ تا ۱٫۵ ساعت | ⭐⭐⭐ |
| **[فصل ۵: چندعاملی](docs/chapter-05-multi-agent/README.md)** | راهکارهای عامل هوش مصنوعی | [سناریوی خرده‌فروشی](examples/retail-scenario.md) &#124; [الگوهای هماهنگ‌سازی](docs/chapter-06-pre-deployment/coordination-patterns.md) | ۲ تا ۳ ساعت | ⭐⭐⭐⭐ |
| **[فصل ۶: پیش از استقرار](docs/chapter-06-pre-deployment/README.md)** | برنامه‌ریزی و اعتبارسنجی | [بررسی‌های پیش از اجرا](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [برنامه‌ریزی ظرفیت](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [انتخاب SKU](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | ۱ ساعت | ⭐⭐ |
| **[فصل ۷: عیب‌یابی](docs/chapter-07-troubleshooting/README.md)** | اشکال‌زدایی و رفع مشکل | [مشکلات رایج](docs/chapter-07-troubleshooting/common-issues.md) &#124; [اشکال‌زدایی](docs/chapter-07-troubleshooting/debugging.md) &#124; [مشکلات هوش مصنوعی](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | ۱ تا ۱٫۵ ساعت | ⭐⭐ |
| **[فصل ۸: محیط تولید](docs/chapter-08-production/README.md)** | الگوهای سازمانی | [روش‌های محیط تولید](docs/chapter-08-production/production-ai-practices.md) | ۲ تا ۳ ساعت | ⭐⭐⭐⭐ |
| **[🎓 کارگاه](workshop/README.md)** | آزمایشگاه عملی | [مقدمه](workshop/docs/instructions/0-Introduction.md) &#124; [انتخاب](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [اعتبارسنجی](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [واکاوی](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [پیکربندی](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [سفارشی‌سازی](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [جمع‌آوری](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [جمع‌بندی](workshop/docs/instructions/7-Wrap-up.md) | ۳ تا ۴ ساعت | ⭐⭐ |

**مدت‌زمان کل دوره:** ~۱۰ تا ۱۴ ساعت | **پیشرفت مهارتی:** مبتدی ← آمادهٔ محیط تولید

---

## 📚 فصل‌های آموزشی

*مسیر یادگیری خود را بر اساس سطح تجربه و هدف‌هایتان انتخاب کنید*

### 🚀 فصل ۱: مبانی و شروع سریع
**پیش‌نیازها**: اشتراک Azure، آشنایی مقدماتی با خط فرمان  
**مدت‌زمان**: ۳۰ تا ۴۵ دقیقه  
**پیچیدگی**: ⭐

#### آنچه یاد می‌گیرید
- آشنایی با مبانی Azure Developer CLI
- نصب AZD روی پلتفرم خود
- اولین استقرار موفق شما

#### منابع یادگیری
- **🎯 از اینجا شروع کنید**: [Azure Developer CLI چیست؟](#-what-is-azure-developer-cli-azd)
- **📖 مبانی نظری**: [مبانی AZD](docs/chapter-01-foundation/azd-basics.md) - مفاهیم اصلی و اصطلاحات
- **⚙️ راه‌اندازی**: [نصب و راه‌اندازی](docs/chapter-01-foundation/installation.md) - راهنماهای ویژهٔ هر پلتفرم
- **🛠️ تمرین عملی**: [اولین پروژهٔ شما](docs/chapter-01-foundation/first-project.md) - آموزش گام‌به‌گام
- **📋 مرجع سریع**: [برگهٔ راهنمای فرمان‌ها](resources/cheat-sheet.md)

#### تمرین‌های عملی
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 دستاورد فصل**: استقرار موفق یک برنامهٔ وب ساده در Azure با استفاده از AZD

**✅ اعتبارسنجی موفقیت:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 زمان موردنیاز:** ۳۰ تا ۴۵ دقیقه  
**📈 سطح مهارت پس از پایان:** می‌تواند برنامه‌های پایه را به‌تنهایی مستقر کند

---

### 🤖 فصل ۲: توسعه با اولویت هوش مصنوعی (مناسب برای توسعه‌دهندگان هوش مصنوعی)
**پیش‌نیازها**: تکمیل فصل ۱  
**مدت‌زمان**: ۱ تا ۲ ساعت  
**پیچیدگی**: ⭐⭐

#### آنچه یاد می‌گیرید
- یکپارچه‌سازی Microsoft Foundry با AZD
- استقرار برنامه‌های مبتنی بر هوش مصنوعی
- درک پیکربندی سرویس‌های هوش مصنوعی

#### منابع یادگیری
- **🎯 از اینجا شروع کنید**: [یکپارچه‌سازی Microsoft Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 عامل‌های هوش مصنوعی**: [راهنمای عامل‌های هوش مصنوعی](docs/chapter-02-ai-development/agents.md) - استقرار عامل‌های هوشمند با AZD
- **📖 الگوها**: [استقرار مدل هوش مصنوعی](docs/chapter-02-ai-development/ai-model-deployment.md) - استقرار و مدیریت مدل‌های هوش مصنوعی
- **🛠️ کارگاه**: [آزمایشگاه کارگاه هوش مصنوعی](docs/chapter-02-ai-development/ai-workshop-lab.md) - آماده‌سازی راهکارهای هوش مصنوعی برای AZD
- **🎥 راهنمای تعاملی**: [محتوای کارگاه](workshop/README.md) - یادگیری مبتنی بر مرورگر با MkDocs * محیط DevContainer
- **📋 قالب‌ها**: [قالب‌های Microsoft Foundry](#featured-microsoft-foundry-templates)
- **📝 نمونه‌ها**: [نمونه‌های استقرار AZD](examples/README.md)

#### تمرین‌های عملی
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 دستاورد فصل**: استقرار و پیکربندی یک برنامهٔ گفت‌وگوی مبتنی بر هوش مصنوعی با قابلیت‌های RAG

**✅ اعتبارسنجی موفقیت:**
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

**📊 زمان موردنیاز:** ۱ تا ۲ ساعت  
**📈 سطح مهارت پس از پایان:** می‌تواند برنامه‌های یادگیری هوش مصنوعی را مستقر کند و نیازمندی‌های بیشتر برای آماده‌سازی محیط تولید را شناسایی کند
**💰 آگاهی از هزینه:** آشنایی با $80-150/هزینهٔ ماهانهٔ توسعه، $300-3500/هزینهٔ ماهانهٔ محیط تولید

#### 💰 ملاحظات هزینه برای استقرارهای هوش مصنوعی

**محیط توسعه (برآورد $80-150/ماه):**
- مدل‌های Microsoft Foundry (پرداخت به‌ازای‌مصرف): $0-50/ماه (بر اساس میزان استفاده از توکن)
- AI Search (ردهٔ Basic): $75/ماه
- Container Apps (ردهٔ Consumption): $0-20/ماه
- فضای ذخیره‌سازی (ردهٔ Standard): $1-5/ماه

**محیط تولید (برآورد $300-3,500+/ماه):**
- مدل‌های Microsoft Foundry (PTU برای عملکرد پایدار): $3,000+/ماه یا پرداخت به‌ازای‌مصرف با حجم بالا
- AI Search (ردهٔ Standard): $250/ماه
- Container Apps (ردهٔ Dedicated): $50-100/ماه
- Application Insights: $5-50/ماه
- فضای ذخیره‌سازی (ردهٔ Premium): $10-50/ماه

**💡 نکات بهینه‌سازی هزینه:**
- قیمت‌گذاری استنتاج مدل و اعتبارهای مختص حساب خود را بررسی کنید؛ Azure OpenAI شامل سهمیهٔ رایگان ماهانهٔ همگانیِ ۵۰٬۰۰۰ توکنی نیست
- اجرا کنید `azd down` تا پس از بررسی محیط انتخاب‌شده، منابع را در صورت عدم نیاز حذف کنید
- با پرداخت مبتنی بر مصرف شروع کنید و فقط برای محیط تولید به PTU ارتقا دهید
- استفاده کنید `azd provision --preview` تا زیرساخت برنامه‌ریزی‌شده را بررسی کنید، سپس هزینهٔ منابع حاصل را با ماشین‌حساب قیمت‌گذاری Azure برآورد کنید
- مقیاس‌گذاری خودکار را فعال کنید: فقط هزینهٔ استفادهٔ واقعی را بپردازید

**پایش هزینه:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ فصل ۳: پیکربندی و احراز هویت
**پیش‌نیازها**: تکمیل فصل ۱  
**مدت‌زمان**: ۴۵ تا ۶۰ دقیقه  
**پیچیدگی**: ⭐⭐

#### آنچه یاد خواهید گرفت
- پیکربندی و مدیریت محیط‌ها
- احراز هویت و بهترین شیوه‌های امنیتی
- نام‌گذاری و سازمان‌دهی منابع

#### منابع یادگیری
- **📖 پیکربندی**: [راهنمای پیکربندی](docs/chapter-03-configuration/configuration.md) - راه‌اندازی محیط
- **🔐 امنیت**: [الگوهای احراز هویت و هویت مدیریت‌شده](docs/chapter-03-configuration/authsecurity.md) - الگوهای احراز هویت
- **📝 نمونه‌ها**: [نمونه برنامه پایگاه داده](examples/database-app/README.md) - نمونه‌های پایگاه داده AZD

#### تمرین‌های عملی
- پیکربندی چندین محیط (توسعه، مرحله‌بندی، تولید)
- راه‌اندازی احراز هویت با هویت مدیریت‌شده
- پیاده‌سازی پیکربندی‌های مختص هر محیط

**💡 دستاورد فصل**: مدیریت چندین محیط با احراز هویت و امنیت مناسب

---

### 🏗️ فصل ۴: زیرساخت به‌عنوان کد و استقرار
**پیش‌نیازها**: تکمیل فصل‌های ۱ تا ۳  
**مدت‌زمان**: ۱ تا ۱٫۵ ساعت  
**پیچیدگی**: ⭐⭐⭐

#### آنچه یاد خواهید گرفت
- الگوهای پیشرفته استقرار
- زیرساخت به‌عنوان کد با Bicep
- راهبردهای آماده‌سازی منابع

#### منابع یادگیری
- **📖 استقرار**: [راهنمای استقرار](docs/chapter-04-infrastructure/deployment-guide.md) - گردش‌کارهای کامل
- **🏗️ آماده‌سازی**: [آماده‌سازی منابع](docs/chapter-04-infrastructure/provisioning.md) - مدیریت منابع Azure
- **📝 نمونه‌ها**: [نمونه Container App](../../examples/container-app) - استقرارهای کانتینری

#### تمرین‌های عملی
- ایجاد قالب‌های سفارشی Bicep
- استقرار برنامه‌های چندسرویسی
- پیاده‌سازی راهبردهای استقرار آبی-سبز

**💡 دستاورد فصل**: استقرار برنامه‌های پیچیده چندسرویسی با استفاده از قالب‌های زیرساخت سفارشی

---

### 🎯 فصل ۵: راهکارهای هوش مصنوعی چندعاملی (پیشرفته)
**پیش‌نیازها**: تکمیل فصل‌های ۱ و ۲  
**مدت‌زمان**: ۲ تا ۳ ساعت  
**پیچیدگی**: ⭐⭐⭐⭐

#### آنچه یاد خواهید گرفت
- الگوهای معماری چندعاملی
- هماهنگ‌سازی و هماهنگی عامل‌ها
- استقرارهای هوش مصنوعی آماده تولید

#### منابع یادگیری
- **🤖 طراحی شاخص**: [راهکار خرده‌فروشی چندعاملی](examples/retail-scenario.md) - طرح معماری، نه یک برنامه کامل
- **🛠️ قالب‌های ARM**: [بسته قالب ARM](../../examples/retail-multiagent-arm-template) - چارچوب زیرساخت؛ پیش‌نیازها و اجزای برنامه‌ایِ موجودنبوده را بررسی کنید
- **📖 معماری**: [الگوهای هماهنگی چندعاملی](docs/chapter-06-pre-deployment/coordination-patterns.md) - الگوها

#### تمرین‌های عملی
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 دستاورد فصل**: درک طراحی چندعاملی و شناسایی کارهای پیاده‌سازی، اعتبارسنجی و عملیاتِ لازم فراتر از چارچوب زیرساخت

---

### 🔍 فصل ۶: اعتبارسنجی و برنامه‌ریزی پیش از استقرار
**پیش‌نیازها**: تکمیل فصل ۴  
**مدت‌زمان**: ۱ ساعت  
**پیچیدگی**: ⭐⭐

#### آنچه یاد خواهید گرفت
- برنامه‌ریزی ظرفیت و اعتبارسنجی منابع
- راهبردهای انتخاب SKU
- بررسی‌های پیش از اجرا و خودکارسازی

#### منابع یادگیری
- **📊 برنامه‌ریزی**: [برنامه‌ریزی ظرفیت](docs/chapter-06-pre-deployment/capacity-planning.md) - اعتبارسنجی منابع
- **💰 انتخاب**: [انتخاب SKU](docs/chapter-06-pre-deployment/sku-selection.md) - انتخاب‌های مقرون‌به‌صرفه
- **✅ اعتبارسنجی**: [بررسی‌های پیش از اجرا](docs/chapter-06-pre-deployment/preflight-checks.md) - اسکریپت‌های خودکار

#### تمرین‌های عملی
- اجرای اسکریپت‌های اعتبارسنجی ظرفیت
- بهینه‌سازی انتخاب SKUها برای کاهش هزینه
- پیاده‌سازی بررسی‌های خودکار پیش از استقرار

**💡 دستاورد فصل**: اعتبارسنجی و بهینه‌سازی استقرارها پیش از اجرا

---

### 🚨 فصل ۷: عیب‌یابی و اشکال‌زدایی
**پیش‌نیازها**: تکمیل هر فصل استقرار  
**مدت‌زمان**: ۱ تا ۱٫۵ ساعت  
**پیچیدگی**: ⭐⭐

#### آنچه یاد خواهید گرفت
- روش‌های نظام‌مند اشکال‌زدایی
- مشکلات رایج و راه‌حل‌ها
- عیب‌یابی ویژه هوش مصنوعی

#### منابع یادگیری
- **🔧 مشکلات رایج**: [مشکلات رایج](docs/chapter-07-troubleshooting/common-issues.md) - پرسش‌های متداول و راه‌حل‌ها
- **🕵️ اشکال‌زدایی**: [راهنمای اشکال‌زدایی](docs/chapter-07-troubleshooting/debugging.md) - راهبردهای گام‌به‌گام
- **🤖 مشکلات هوش مصنوعی**: [عیب‌یابی ویژه هوش مصنوعی](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - مشکلات سرویس هوش مصنوعی

#### تمرین‌های عملی
- تشخیص خطاهای استقرار
- رفع مشکلات احراز هویت
- اشکال‌زدایی اتصال سرویس هوش مصنوعی

**💡 دستاورد فصل**: تشخیص و رفع مستقل مشکلات رایج استقرار

---

### 🏢 فصل ۸: الگوهای تولید و سازمانی
**پیش‌نیازها**: تکمیل فصل‌های ۱ تا ۴  
**مدت‌زمان**: ۲ تا ۳ ساعت  
**پیچیدگی**: ⭐⭐⭐⭐

#### آنچه یاد خواهید گرفت
- راهبردهای استقرار در محیط تولید
- الگوهای امنیتی سازمانی
- پایش و بهینه‌سازی هزینه

#### منابع یادگیری
- **🏭 محیط تولید**: [بهترین شیوه‌های هوش مصنوعی در محیط تولید](docs/chapter-08-production/production-ai-practices.md) - الگوهای سازمانی
- **📝 نمونه‌ها**: [نمونه ریزخدمات](../../examples/microservices) - معماری‌های پیچیده
- **📊 پایش**: [یکپارچه‌سازی Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - پایش

#### تمرین‌های عملی
- پیاده‌سازی الگوهای امنیتی سازمانی
- راه‌اندازی پایش جامع
- استقرار در محیط تولید با حاکمیت مناسب

**💡 دستاورد فصل**: استقرار برنامه‌های آماده سازمانی با قابلیت‌های کامل محیط تولید

---

## 🎓 مروری بر کارگاه: تجربه یادگیری عملی

> **⚠️ وضعیت کارگاه: در حال توسعه**  
> محتوای کارگاه در حال توسعه و اصلاح است. ماژول‌های اصلی فعال هستند، اما برخی بخش‌های پیشرفته کامل نشده‌اند. در حال کار برای تکمیل همه محتوا هستیم. [مشاهده پیشرفت ←](workshop/README.md)

### محتوای تعاملی کارگاه
**یادگیری عملی جامع با ابزارهای مبتنی بر مرورگر و تمرین‌های هدایت‌شده**

محتوای کارگاه ما تجربه یادگیری ساختاریافته و تعاملی‌ای فراهم می‌کند که مکمل برنامه درسی فصل‌محور بالاست. کارگاه هم برای یادگیری خودآموز و هم برای جلسات با هدایت مربی طراحی شده است.

#### 🛠️ ویژگی‌های کارگاه
- **رابط مبتنی بر مرورگر**: کارگاه کامل مبتنی بر MkDocs با قابلیت‌های جست‌وجو، کپی و تغییر پوسته
- **یکپارچه‌سازی GitHub Codespaces**: راه‌اندازی محیط توسعه با یک کلیک
- **مسیر یادگیری ساختاریافته**: تمرین‌های هدایت‌شده در ۸ ماژول (در مجموع ۳ تا ۴ ساعت)
- **روش‌شناسی مرحله‌ای**: مقدمه ← انتخاب ← اعتبارسنجی ← بررسی ساختار ← پیکربندی ← سفارشی‌سازی ← جمع‌آوری ← جمع‌بندی
- **محیط تعاملی DevContainer**: ابزارها و وابستگی‌های ازپیش‌پیکربندی‌شده

#### 📚 ساختار ماژول‌های کارگاه
کارگاه از یک روش‌شناسی **مرحله‌ای ۸ ماژولی** پیروی می‌کند که شما را از اکتشاف تا تسلط بر استقرار پیش می‌برد:

| ماژول | موضوع | کارهایی که انجام می‌دهید | مدت‌زمان |
|--------|-------|----------------|----------|
| **۰. مقدمه** | مروری بر کارگاه | درک اهداف یادگیری، پیش‌نیازها و ساختار کارگاه | ۱۵ دقیقه |
| **۱. انتخاب** | کشف قالب | قالب‌های AZD را بررسی کنید و قالب هوش مصنوعی مناسب سناریوی خود را انتخاب کنید | ۲۰ دقیقه |
| **۲. اعتبارسنجی** | استقرار و تأیید | قالب را با `azd up` مستقر کنید و از کارکرد زیرساخت اطمینان حاصل کنید | ۳۰ دقیقه |
| **۳. بررسی ساختار** | درک ساختار | از GitHub Copilot برای بررسی معماری قالب، فایل‌های Bicep و سازمان‌دهی کد استفاده کنید | ۳۰ دقیقه |
| **۴. پیکربندی** | بررسی عمیق azure.yaml | تسلط بر `azure.yaml` پیکربندی، هوک‌های چرخه عمر و متغیرهای محیط | ۳۰ دقیقه |
| **۵. سفارشی‌سازی** | آن را مطابق نیاز خود کنید | جست‌وجوی هوش مصنوعی، ردیابی و ارزیابی را فعال کنید و آن را برای سناریوی خود سفارشی کنید | ۴۵ دقیقه |
| **۶. جمع‌آوری** | پاک‌سازی | منابع را با خیال آسوده از تخصیص خارج کنید `azd down --purge` | ۱۵ دقیقه |
| **۷. جمع‌بندی** | گام‌های بعدی | مرور دستاوردها و مفاهیم کلیدی و ادامه مسیر یادگیری | ۱۵ دقیقه |

**روند کارگاه:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 شروع به کار با کارگاه
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 دستاوردهای یادگیری کارگاه
با تکمیل کارگاه، شرکت‌کنندگان می‌توانند:
- **استقرار برنامه‌های هوش مصنوعی آماده تولید**: استفاده از AZD با سرویس‌های Microsoft Foundry
- **تسلط بر معماری‌های چندعاملی**: پیاده‌سازی راهکارهای هماهنگ عامل‌های هوش مصنوعی
- **پیاده‌سازی بهترین شیوه‌های امنیتی**: پیکربندی احراز هویت و کنترل دسترسی
- **بهینه‌سازی برای مقیاس**: طراحی استقرارهای مقرون‌به‌صرفه و پربازده
- **عیب‌یابی استقرارها**: رفع مستقل مشکلات رایج

#### 📖 منابع کارگاه
- **🎥 راهنمای تعاملی**: [محتوای کارگاه](workshop/README.md) - محیط یادگیری مبتنی بر مرورگر
- **📋 دستورالعمل‌های گام‌به‌گام ماژول‌ها**:
  - [۰. مقدمه](workshop/docs/instructions/0-Introduction.md) - مرور کلی و اهداف کارگاه
  - [۱. انتخاب](workshop/docs/instructions/1-Select-AI-Template.md) - یافتن و انتخاب قالب‌های هوش مصنوعی
  - [۲. اعتبارسنجی](workshop/docs/instructions/2-Validate-AI-Template.md) - استقرار و تأیید قالب‌ها
  - [۳. بررسی ساختار](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - بررسی معماری قالب
  - [۴. پیکربندی](workshop/docs/instructions/4-Configure-AI-Template.md) - تسلط بر azure.yaml
  - [۵. سفارشی‌سازی](workshop/docs/instructions/5-Customize-AI-Template.md) - سفارشی‌سازی برای سناریوی شما
  - [۶. جمع‌آوری](workshop/docs/instructions/6-Teardown-Infrastructure.md) - پاک‌سازی منابع
  - [۷. جمع‌بندی](workshop/docs/instructions/7-Wrap-up.md) - مرور و گام‌های بعدی
- **🛠️ آزمایشگاه کارگاه هوش مصنوعی**: [آزمایشگاه کارگاه هوش مصنوعی](docs/chapter-02-ai-development/ai-workshop-lab.md) - تمرین‌های متمرکز بر هوش مصنوعی
- **💡 شروع سریع**: [راهنمای راه‌اندازی کارگاه](workshop/README.md#browser-based-guide) - پیکربندی محیط

**مناسب برای**: آموزش سازمانی، دوره‌های دانشگاهی، یادگیری خودآموز و دوره‌های فشرده توسعه‌دهندگان.

---

## 📖 بررسی عمیق: قابلیت‌های AZD

فراتر از اصول پایه، AZD قابلیت‌های قدرتمندی برای استقرار در محیط تولید فراهم می‌کند:

- **استقرار مبتنی بر قالب** - استفاده از قالب‌های ازپیش‌ساخته برای الگوهای رایج برنامه
- **زیرساخت به‌عنوان کد** - مدیریت منابع Azure با استفاده از Bicep یا Terraform  
- **گردش‌کارهای یکپارچه** - آماده‌سازی، استقرار و پایش یکپارچه برنامه‌ها
- **مناسب توسعه‌دهندگان** - بهینه‌شده برای بهره‌وری و تجربه توسعه‌دهندگان

### **AZD + Microsoft Foundry: انتخابی عالی برای استقرارهای هوش مصنوعی**

**چرا AZD برای راهکارهای هوش مصنوعی؟?** AZD به مهم‌ترین چالش‌هایی می‌پردازد که توسعه‌دهندگان هوش مصنوعی با آن روبه‌رو هستند:

- **قالب‌های آماده هوش مصنوعی** - قالب‌های ازپیش‌پیکربندی‌شده برای مدل‌های Microsoft Foundry، سرویس‌های Azure AI و بارهای کاری یادگیری ماشین
- **استقرارهای امن هوش مصنوعی** - الگوهای امنیتی داخلی برای سرویس‌های هوش مصنوعی، کلیدهای API و نقاط پایانی مدل  
- **الگوهای هوش مصنوعی برای محیط تولید** - بهترین شیوه‌ها برای استقرار برنامه‌های هوش مصنوعی مقیاس‌پذیر و مقرون‌به‌صرفه
- **گردش‌کارهای سرتاسری هوش مصنوعی** - از توسعه مدل تا استقرار در محیط تولید، همراه با پایش مناسب
- **بهینه‌سازی هزینه** - تخصیص منابع و راهبردهای مقیاس‌پذیری هوشمندانه برای بارهای کاری هوش مصنوعی
- **یکپارچه‌سازی Microsoft Foundry** - اتصال یکپارچه به کاتالوگ مدل‌ها و نقاط پایانی Microsoft Foundry

---

## 🎯 کتابخانه قالب‌ها و نمونه‌ها

### شاخص: قالب‌های Microsoft Foundry
**اگر برنامه‌های هوش مصنوعی مستقر می‌کنید، از اینجا شروع کنید!**

> **یادداشت:** این قالب‌ها الگوهای گوناگون هوش مصنوعی را نمایش می‌دهند. برخی نمونه‌های خارجی Azure هستند و برخی دیگر پیاده‌سازی‌های محلی.

| قالب | فصل | پیچیدگی | سرویس‌ها | نوع |
|----------|---------|------------|----------|------|
| [**شروع کار با گفت‌وگوی هوش مصنوعی**](https://github.com/Azure-Samples/get-started-with-ai-chat) | فصل ۲ | ⭐⭐ | AzureOpenAI + ‏Azure AI Model Inference API + ‏Azure AI Search + ‏Azure Container Apps + ‏Application Insights | خارجی |
| [**شروع کار با عامل‌های هوش مصنوعی**](https://github.com/Azure-Samples/get-started-with-ai-agents) | فصل ۲ | ⭐⭐ | Foundry Agents + ‏AzureOpenAI + ‏Azure AI Search + ‏Azure Container Apps + ‏Application Insights| خارجی |
| [**نمایش Azure Search + OpenAI**](https://github.com/Azure-Samples/azure-search-openai-demo) | فصل ۲ | ⭐⭐ | Azure OpenAI + ‏Azure AI Search + ‏Container Apps (پیش‌فرض) + Storage | خارجی |
| [**شروع سریع برنامه گفت‌وگوی OpenAI**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | فصل ۲ | ⭐ | AzureOpenAI + ‏Container Apps + ‏Application Insights | خارجی |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | فصل ۵ | ⭐⭐⭐ | AzureOpenAI + ‏Azure Functions + ‏Prompty | خارجی |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | فصل ۸ | ⭐⭐⭐⭐ | AzureOpenAI + ‏AI Search + ‏Cosmos DB + ‏Container Apps | خارجی |
| [**راهکار خرده‌فروشی چندعاملی**](examples/retail-scenario.md) | فصل ۵ | ⭐⭐⭐⭐ | معماری پیشنهادی و چارچوب زیرساخت؛ پیاده‌سازی برنامه لازم است | **طرح کلی محلی** |

### شاخص: سناریوهای کامل یادگیری
**قالب‌های یادگیری نگاشت‌شده به فصل‌ها؛ وضعیت هر پروژه بالادستی را بررسی کنید**

مخزن‌های `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`، و `contoso-chat` در تاریخ **بایگانی شده بودند**
هنگام بررسی در ۱۰ دسامبر ۲۰۲۶. پیوندهای زیر مراجع تاریخی هستند،
نه توصیه‌هایی برای استقرارِ در حال نگهداری. از
[برنامه‌های محلی](examples/README.md) یا قالب فعالی استفاده کنید که پیش‌نیازهای آن را
بررسی کرده‌اید. هیچ قالب خارجی در اینجا به‌عنوان آماده تولید تأیید نشده است.

| قالب | فصل یادگیری | پیچیدگی | نکته کلیدی |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | فصل ۲ | ⭐ | الگوهای پایه استقرار هوش مصنوعی |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | فصل ۲ | ⭐⭐ | پیاده‌سازی RAG با Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | فصل ۲ | ⭐⭐ | گفت‌وگوی مبتنی بر عامل و آزمون‌های ارزیابی اختصاصی نمونه |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | فصل ۵ | ⭐⭐⭐ | چارچوب عامل و فراخوانی تابع |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | فصل ۸ | ⭐⭐⭐ | ارکستراسیون هوش مصنوعی سازمانی |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | فصل ۵ | ⭐⭐⭐⭐ | معماری چندعاملی با عامل‌های مشتری و موجودی |

### نوع یادگیری مبتنی بر مثال

> **📌 نمونه‌های محلی در برابر نمونه‌های خارجی:**  
> **نمونه‌های محلی** (در این مخزن) برای بررسی وضعیت پیاده‌سازی و پیش‌نیازها، README نمونه را ببینید
> **نمونه‌های خارجی** (نمونه‌های Azure) از مخازن پیوندشده کلون کنید

#### نمونه‌های محلی (آماده استفاده)
- [**راهکار چندعاملی خرده‌فروشی**](examples/retail-scenario.md) طرح معماری همراه با چارچوب زیرساخت ARM
  - نقش‌های پیشنهادی برای عامل‌های مشتری و موجودی
  - کدهای نظارت، ارزیابی و برنامه باید پیاده‌سازی و راستی‌آزمایی شوند
  - صرفاً فراهم‌کردن منابع، یک برنامه خرده‌فروشی کاربردی ایجاد نمی‌کند

#### نمونه‌های محلی - برنامه‌های کانتینری (فصل‌های ۲ تا ۵)
**نمونه‌های جامع استقرار کانتینری در این مخزن:**
- [**نمونه‌های Container App**](examples/container-app/README.md) راهنمای کامل استقرارهای کانتینری
  - [رابط برنامه‌نویسی ساده Flask](../../examples/container-app/simple-flask-api) رابط REST پایه با مقیاس‌پذیری تا صفر
  - [معماری ریزخدمت‌ها](../../examples/container-app/microservices) نمونه آموزشی دوخدمتی؛ برای آماده‌سازی در محیط عملیاتی کار بیشتری لازم است
  - الگوهای استقرار سریع، عملیاتی و پیشرفته
  - راهنمای نظارت، امنیت و بهینه‌سازی هزینه

#### نمونه‌های خارجی - برنامه‌های ساده (فصل‌های ۱ تا ۲)
**مراجع تاریخی و یک نمونه فعال کانتینری (پیش از استفاده، وضعیت را بررسی کنید):**
- [برنامه وب ساده - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) الگوهای پایه استقرار
- [وب‌سایت ایستا - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) استقرار محتوای ایستا
- [Container App - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) استقرار رابط REST

#### نمونه‌های خارجی - یکپارچه‌سازی پایگاه داده (فصل‌های ۳ تا ۴)  
- [برنامه پایگاه داده - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) الگوهای اتصال به پایگاه داده
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) گردش‌کار داده بدون سرور

#### نمونه‌های خارجی - الگوهای پیشرفته (فصل‌های ۴ تا ۸)
- [ریزخدمت‌های Java](https://github.com/Azure-Samples/java-microservices-aca-lab) معماری‌های چندخدمتی
- [وظایف Container Apps](https://github.com/Azure-Samples/container-apps-jobs) پردازش پس‌زمینه  
- [خط لوله یادگیری ماشین سازمانی](https://github.com/Azure/mlops-v2) الگوهای مرجع MLOps؛ قالب AZD آماده استفاده نیست

### مجموعه قالب‌های خارجی
- [**گالری رسمی قالب‌های AZD**](https://azure.github.io/awesome-azd/) مجموعه گزینش‌شده‌ای از قالب‌های رسمی و جامعه‌محور
- [**قالب‌های Azure Developer CLI**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) مستندات قالب‌های Microsoft Learn
- [**پوشه مثال‌ها**](examples/README.md) نمونه‌های آموزشی محلی همراه با توضیحات مفصل

---

## 📚 منابع و مراجع یادگیری

### مراجع سریع
- [**برگه تقلب فرمان‌ها**](resources/cheat-sheet.md) فرمان‌های ضروری azd به تفکیک فصل
- [**واژه‌نامه**](resources/glossary.md) اصطلاحات Azure و azd  
- [**پرسش‌های متداول**](resources/faq.md) پرسش‌های رایج به تفکیک فصل آموزشی
- [**راهنمای مطالعه**](resources/study-guide.md) تمرین‌های جامع

### کارگاه‌های عملی
- [**آزمایشگاه کارگاه هوش مصنوعی**](docs/chapter-02-ai-development/ai-workshop-lab.md) راهکارهای هوش مصنوعی خود را آماده استقرار با AZD کنید (۲ تا ۳ ساعت)
- [**کارگاه تعاملی**](workshop/README.md) تمرین‌های هدایت‌شده در ۸ ماژول با MkDocs و GitHub Codespaces
  - مراحل: مقدمه → انتخاب → اعتبارسنجی → تجزیه → پیکربندی → سفارشی‌سازی → برچیدن → جمع‌بندی

### منابع یادگیری خارجی
- [مستندات Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [مرکز معماری Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [محاسبه‌گر قیمت Azure](https://azure.microsoft.com/pricing/calculator/)
- [وضعیت Azure](https://status.azure.com/)

### مهارت‌های عامل هوش مصنوعی برای ویرایشگر شما
- [**مهارت‌های Microsoft Azure در skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) ۳۷ مهارت متن‌باز عامل برای Azure AI، Foundry، استقرار، عیب‌یابی، بهینه‌سازی هزینه و موارد دیگر. آن‌ها را در GitHub Copilot، Cursor، Claude Code یا هر عامل پشتیبانی‌شده نصب کنید:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 راهنمای سریع عیب‌یابی

**مشکلات رایجی که مبتدیان با آن روبه‌رو می‌شوند و راه‌حل‌های فوری:**

<details>
<summary><strong>❌ «فرمان azd پیدا نشد»</strong></summary>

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
<summary><strong>❌ «اشتراکی پیدا نشد» یا «اشتراک تنظیم نشده است»</strong></summary>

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
<summary><strong>❌ «InsufficientQuota» یا «سهمیه تمام شده است»</strong></summary>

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
<summary><strong>❌ اجرای «azd up» در میانه راه ناموفق می‌شود</strong></summary>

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
<summary><strong>❌ «احراز هویت ناموفق بود» یا «توکن منقضی شده است»</strong></summary>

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
<summary><strong>❌ «منبع از قبل وجود دارد» یا تداخل در نام‌گذاری</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ استقرار قالب بیش از حد طول می‌کشد</strong></summary>

**زمان‌های انتظار معمول:**
- برنامه وب ساده: ۵ تا ۱۰ دقیقه
- برنامه دارای پایگاه داده: ۱۰ تا ۱۵ دقیقه
- برنامه‌های هوش مصنوعی: ۱۵ تا ۲۵ دقیقه (فراهم‌سازی OpenAI کند است)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ «اجازه رد شد» یا «ممنوع»</strong></summary>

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
<summary><strong>❌ نشانی اینترنتی برنامه مستقرشده را پیدا نمی‌کنم</strong></summary>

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

### 📚 منابع کامل عیب‌یابی

- **راهنمای مشکلات رایج:** [راه‌حل‌های مفصل](docs/chapter-07-troubleshooting/common-issues.md)
- **مشکلات ویژه هوش مصنوعی:** [عیب‌یابی هوش مصنوعی](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **راهنمای اشکال‌زدایی:** [اشکال‌زدایی گام‌به‌گام](docs/chapter-07-troubleshooting/debugging.md)
- **دریافت کمک:** [Discord آزور](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 تکمیل دوره و گواهی‌نامه

### پیگیری پیشرفت
پیشرفت یادگیری خود را در هر فصل پیگیری کنید:

- [ ] **فصل ۱**: مبانی و شروع سریع ✅
- [ ] **فصل ۲**: توسعه با محوریت هوش مصنوعی ✅  
- [ ] **فصل ۳**: پیکربندی و احراز هویت ✅
- [ ] **فصل ۴**: زیرساخت به‌عنوان کد و استقرار ✅
- [ ] **فصل ۵**: راهکارهای هوش مصنوعی چندعاملی ✅
- [ ] **فصل ۶**: اعتبارسنجی و برنامه‌ریزی پیش از استقرار ✅
- [ ] **فصل ۷**: عیب‌یابی و اشکال‌زدایی ✅
- [ ] **فصل ۸**: الگوهای عملیاتی و سازمانی ✅

### ارزیابی یادگیری
پس از پایان هر فصل، دانسته‌های خود را با این کارها بررسی کنید:
1. **تمرین عملی**: استقرار عملی فصل را کامل کنید
2. **سنجش دانسته‌ها**: بخش پرسش‌های متداول فصل خود را مرور کنید
3. **گفت‌وگوی جامعه**: تجربه‌تان را در Azure Discord به اشتراک بگذارید
4. **فصل بعدی**: به سطح پیچیدگی بعدی بروید

### مزایای تکمیل دوره
با تکمیل همه فصل‌ها، این دستاوردها را خواهید داشت:
- **تجربه عملیاتی**: برنامه‌های واقعی هوش مصنوعی را در Azure مستقر کرده‌اید
- **مهارت‌های حرفه‌ای**: توانمندی استقرار آماده برای سازمان‌ها  
- **شناخته‌شدن در جامعه**: عضوی فعال از جامعه توسعه‌دهندگان Azure
- **پیشرفت شغلی**: تخصص پرتقاضا در استقرار AZD و هوش مصنوعی

---

## 🤝 جامعه و پشتیبانی

### دریافت کمک و پشتیبانی
- **مشکلات فنی**: [گزارش اشکال‌ها و درخواست قابلیت‌ها](https://github.com/microsoft/azd-for-beginners/issues)
- **پرسش‌های یادگیری**: [جامعه Microsoft Azure در Discord](https://discord.gg/microsoft-azure) و [![Discord مربوط به Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **کمک ویژه هوش مصنوعی**: به اینجا بپیوندید: [![Discord مربوط به Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **مستندات**: [مستندات رسمی Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### دیدگاه‌های جامعه در Discord مربوط به Microsoft Foundry

**موضوعاتی که جامعه درباره آن‌ها گفت‌وگو می‌کند:**
- استقرارهای چندخدمتی، مدیریت اطلاعات ورود و آمادگی برای محیط عملیاتی
- قالب‌های ویژه هوش مصنوعی، راهنماهای عیب‌یابی و بهترین شیوه‌ها

**به جامعه ما بپیوندید تا:**
- تجربه‌های خود درباره AZD و هوش مصنوعی را به اشتراک بگذارید و کمک بگیرید
- به پیش‌نمایش زودهنگام قالب‌های جدید هوش مصنوعی دسترسی پیدا کنید
- در تدوین بهترین شیوه‌های استقرار هوش مصنوعی مشارکت کنید
- در شکل‌گیری قابلیت‌های آینده هوش مصنوعی و AZD تأثیرگذار باشید

### مشارکت در دوره
از مشارکت شما استقبال می‌کنیم! لطفاً [راهنمای مشارکت](CONTRIBUTING.md) ما را برای آگاهی از جزئیات این موارد بخوانید:
- **بهبود محتوا**: فصل‌ها و مثال‌های موجود را ارتقا دهید
- **مثال‌های جدید**: سناریوها و قالب‌های واقعی اضافه کنید  
- **ترجمه**: به حفظ پشتیبانی چندزبانه کمک کنید
- **گزارش اشکال**: دقت و وضوح را بهبود دهید
- **استانداردهای جامعه**: از دستورالعمل‌های جامعه فراگیر ما پیروی کنید

---

## 📄 اطلاعات دوره

### مجوز
این پروژه تحت مجوز MIT منتشر شده است؛ برای جزئیات، فایل [LICENSE](../../LICENSE) را ببینید.

### منابع آموزشی مرتبط Microsoft

تیم ما دوره‌های آموزشی جامع دیگری نیز تهیه می‌کند:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j برای مبتدیان](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js برای مبتدیان](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain برای مبتدیان](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / عامل‌ها
[![AZD برای مبتدیان](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![هوش مصنوعی Edge برای مبتدیان](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP برای مبتدیان](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![عامل‌های هوش مصنوعی برای مبتدیان](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### مجموعه هوش مصنوعی مولد
[![هوش مصنوعی مولد برای مبتدیان](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![هوش مصنوعی مولد (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![هوش مصنوعی مولد (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![هوش مصنوعی مولد (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### یادگیری پایه
[![یادگیری ماشین برای مبتدیان](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![علم داده برای مبتدیان](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![هوش مصنوعی برای مبتدیان](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![امنیت سایبری برای مبتدیان](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![توسعه وب برای مبتدیان](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![اینترنت اشیا برای مبتدیان](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![توسعه XR برای مبتدیان](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### مجموعه Copilot
[![Copilot برای برنامه‌نویسی دونفره با هوش مصنوعی](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot برای C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![ماجراجویی Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ پیمایش دوره

**🚀 آماده‌اید یادگیری را شروع کنید؟?**

**مبتدیان**: شروع با [فصل ۱: مبانی و شروع سریع](#-chapter-1-foundation--quick-start)  
**توسعه‌دهندگان هوش مصنوعی**: رفتن به [فصل ۲: توسعه با اولویت هوش مصنوعی](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**توسعه‌دهندگان باتجربه**: شروع از [فصل ۳: پیکربندی و احراز هویت](#️-chapter-3-configuration--authentication)

**گام‌های بعدی**: [شروع فصل ۱ - مبانی AZD](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->