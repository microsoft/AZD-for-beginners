# Dev Containers و GitHub Codespaces برای azd

**ناوبری فصل:**
- **📚 صفحهٔ اصلی دوره**: [AZD برای مبتدیان](../../README.md)
- **📖 فصل جاری**: فصل ۱ - مبانی و شروع سریع
- **⬅قبلی**: [اپلیکیشن خودتان را بیاورید](bring-your-own-app.md)
- **🚀 فصل بعدی**: [فصل ۲: توسعهٔ مبتنی بر هوش مصنوعی](../chapter-02-ai-development/README.md)

> مبنای بررسی فرمان‌ها و پیکربندی: `azd 1.37.2` (نوامبر ۲۰۲۶). ساخت کانتینرها و استقرار در Azure در این بررسی اجرا نشدند.

## مقدمه

نصب azd، زمان‌اجرای زبان مناسب، Docker و Azure CLI روی هر دستگاه کاری خسته‌کننده است—و دلیل شمارهٔ یک شکست آموزش‌هایی است که «روی دستگاه من کار می‌کند» اما برای شخص دیگری نه. یک **محیط توسعهٔ کانتینری** با توصیف کل زنجیرهٔ ابزار شما در یک فایل، این مشکل را حل می‌کند. هر کسی که پروژه را در VS Code یا GitHub Codespaces باز کند، دقیقاً همان محیط را دریافت می‌کند و azd از قبل نصب شده است. این درس نشان می‌دهد چطور یکی از آن‌ها را اضافه کنید.

## اهداف یادگیری

تا پایان این درس، شما می‌توانید:
- بفهمید محیط توسعهٔ کانتینری چیست و چرا برای azd مفید است
- یک `.devcontainer/devcontainer.json` حداقلی به پروژه اضافه کنید
- azd، Azure CLI و Docker را از طریق قابلیت‌های Dev Container اضافه کنید *قابلیت‌ها*
- پروژه را در GitHub Codespaces یا VS Code باز کنید

## نتایج یادگیری

پس از تکمیل این درس، می‌توانید:
- یک `devcontainer.json` برای پروژهٔ azd تألیف کنید
- azd و ابزارهای Azure را بدون نصب دستی اضافه کنید
- اجرا کنید `azd up` از داخل یک کانتینر یا Codespace

---

## محیط توسعهٔ کانتینری چیست؟

محیط توسعهٔ کانتینری، محیط توسعه‌ای مبتنی بر Docker است که با یک `.devcontainer/devcontainer.json` فایل در مخزن شما تعریف می‌شود. وقتی پروژه را باز می‌کنید:

- **VS Code** (با افزونهٔ Dev Containers) کانتینر را می‌سازد و به آن متصل می‌شود.
- **GitHub Codespaces** همان کانتینر را در فضای ابری می‌سازد و یک ویرایشگر مبتنی بر مرورگر در اختیارتان می‌گذارد.

در هر دو حالت، همهٔ مشارکت‌کنندگان ابزارهای یکسانی دارند—دیگر نیازی به عیب‌یابیِ «azd را نصب کرده‌ای؟» نیست.

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## مرحلهٔ ۱: ایجاد فایل devcontainer

ایجاد کنید `.devcontainer/devcontainer.json` را در ریشهٔ پروژه‌تان:

```json
{
  "name": "azd-project",
  "image": "mcr.microsoft.com/devcontainers/base:bookworm",
  "features": {
    "ghcr.io/devcontainers/features/azure-cli:1": {},
    "ghcr.io/azure/azure-dev/azd:0": { "version": "1.40.2" },
    "ghcr.io/devcontainers/features/docker-in-docker:2": {},
    "ghcr.io/devcontainers/features/node:1": {}
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-azuretools.azure-dev",
        "ms-azuretools.vscode-bicep"
      ]
    }
  },
  "forwardPorts": [3000],
  "postCreateCommand": "azd version"
}
```

کار هر بخش:

| کلید | کاربرد |
|-----|---------|
| `image` | سیستم‌عامل پایهٔ کانتینر |
| `features` | نصب‌کننده‌های ازپیش‌ساخته—در اینجا: Azure CLI، **azd**, Docker و Node.js |
| `customizations.vscode.extensions` | افزونه‌های VS Code مربوط به azd و Bicep را خودکار نصب می‌کند |
| `forwardPorts` | درگاه برنامهٔ شما را برای مرورگرتان در دسترس قرار می‌دهد |
| `postCreateCommand` | پس از ساخته‌شدن کانتینر، یک‌بار اجرا می‌شود (در اینجا، یک بررسی اولیه) |

> نسخهٔ قابلیت (`azd:0`) و نسخهٔ CLI نصب‌شده با هم تفاوت دارند. گزینهٔ `version` قابلیت را روی `"1.40.2"` تنظیم کنید تا نسخهٔ CLI را ثابت نگه دارید؛ از نسخهٔ CLI به‌عنوان برچسب قابلیت استفاده نکنید. این نسخهٔ ثابت در ۱۰ دسامبر ۲۰۲۶ به‌روزرسانی شد؛ بررسی نوامبر بالا همچنان مربوط به گذشته است.

مخزن دوره از محیط توسعهٔ منتشرشدهٔ Python 3.15/مبتنی بر Debian Bookworm
و Node.js 26 LTS استفاده می‌کند. تصاویر برنامه جداگانه آزمایش شده‌اند؛
این موضوع ساخت کامل Codespaces یا قابلیت‌های Dev Containers را تأیید نمی‌کند.

---

## مرحلهٔ ۲: تطبیق قابلیت با زبان برنامهٔ شما

قابلیت `node` را با قابلیتی که برنامهٔ شما استفاده می‌کند جایگزین کنید:

```jsonc
// Python project
"ghcr.io/devcontainers/features/python:1": {},

// .NET project
"ghcr.io/devcontainers/features/dotnet:2": {},

// Java project
"ghcr.io/devcontainers/features/java:1": {},

// Go project
"ghcr.io/devcontainers/features/go:1": {}
```

هنگام ساخت تصاویر به‌صورت محلی، `docker-in-docker` را نگه دارید. ساخت ریموت ACR که پیکربندی شده باشد (`docker.remoteBuild: true`) گزینهٔ دیگری است؛ نوع میزبان به‌تنهایی همیشه به Docker محلی نیاز ندارد.

---

## مرحلهٔ ۳: باز کردن آن

**در VS Code:**
1. افزونهٔ **Dev Containers** را نصب کنید.
2. پوشهٔ پروژه را باز کنید.
3. وقتی از شما خواسته شد، روی **بازگشایی در کانتینر** کلیک کنید (یا فرمان *Dev Containers: Reopen in Container*).

**را اجرا کنید:**
1. مخزن را به GitHub پوش کنید.
2. روی **Code → Codespaces → Create codespace on main**.
3. کلیک کنید

اگر فرمان پس از ایجاد مخزن به‌دلیل
شکست در دست‌دهی TLS نمی‌تواند بسته‌های Python را بارگیری کند، ابتدا شبکه و دستورالعمل‌های سازمان خود را بررسی کنید.
اگر به آینهٔ عمومی PyPI دانشگاه تسینگ‌هوا اعتماد دارید و اجازهٔ استفاده از آن را دارید، می‌توانید
فرمان را یک‌بار دیگر در ترمینال کانتینر اجرا کنید، بدون آنکه پیکربندی
کانتینر را تغییر دهید:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

این کار درخواست‌های بسته را به آن آینهٔ شخص ثالث می‌فرستد و تأیید
TLS را فعال نگه می‌دارد. این راهکار جایگزین اختیاری است و الزامی نیست.

---

## مرحلهٔ ۴: استقرار از داخل کانتینر

azd از پیش در کانتینر نصب شده است، بنابراین روال معمول به‌درستی کار می‌کند:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **چرا `--use-device-code`?** در یک کانتینر ریموت یا Codespace مرورگر محلی‌ای وجود ندارد که بتوانید به آن هدایت شوید؛ بنابراین ورود با کد دستگاه راه مطمئنی است. برای تکمیل ورود، کدی را در یک زبانهٔ مرورگر وارد می‌کنید.

---

## مشکلات رایج

| مشکل | راه‌حل |
|---------|-----|
| `azd up` نمی‌تواند تصویر بسازد | قابلیت `docker-in-docker` را اضافه کنید |
| ورود از مرورگر در Codespaces متوقف می‌شود | از `azd auth login --use-device-code` |
| ابزارهای هم‌تیمی‌ها متفاوت هستند | نسخهٔ CLI را از طریق قابلیت azd و گزینهٔ `version` آن ثابت کنید و نسخه‌های زمان‌اجرای زبان را هم ثابت نگه دارید |
| برنامه در مرورگر در دسترس نیست | درگاه را به `forwardPorts` |

---

## خلاصه

- محیط توسعهٔ کانتینری باعث می‌شود زنجیرهٔ ابزار azd برای همه بازتولیدپذیر باشد.
- azd، Azure CLI و Docker را از طریق قابلیت‌های Dev Container اضافه کنید *قابلیت‌ها*.
- قابلیت زبان را با برنامهٔ خود تطبیق دهید و `docker-in-docker` را برای میزبان‌های کانتینری حفظ کنید.
- هنگام اجرا در Codespaces از ورود با کد دستگاه استفاده کنید.

---

## 🔗 ناوبری

| جهت | منبع |
|-----------|----------|
| **قبلی** | [اپلیکیشن خودتان را بیاورید](bring-your-own-app.md) |
| **صفحهٔ اصلی فصل** | [فصل ۱: مبانی و شروع سریع](README.md) |
| **فصل بعدی** | [فصل ۲: توسعهٔ مبتنی بر هوش مصنوعی](../chapter-02-ai-development/README.md) |

## 📖 منابع مرتبط

- [نصب و راه‌اندازی](installation.md)
- [برگهٔ تقلب فرمان‌ها](../../resources/cheat-sheet.md)
- [مشخصات رسمی Dev Containers](https://containers.dev/)
- [قابلیت Dev Container برای azd](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->