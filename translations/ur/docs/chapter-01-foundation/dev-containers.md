# azd کے لیے ڈیولپمنٹ کنٹینرز اور GitHub Codespaces

**باب کی رہنمائی:**
- **📚 کورس کا مرکزی صفحہ**: [ابتدائی افراد کے لیے AZD](../../README.md)
- **📖 موجودہ باب**: باب 1 - بنیاد اور فوری آغاز
- **⬅️ پچھلا**: [اپنی ایپ لائیں](bring-your-own-app.md)
- **🚀 اگلا باب**: [باب 2: AI پر مبنی ترقی](../chapter-02-ai-development/README.md)

> کمانڈز اور ترتیب کا جائزہ لینے کا ہدف: `azd 1.37.2` (نومبر 2026)۔ اس جائزے کے حصے کے طور پر کنٹینر کی تعمیر اور Azure پر تعیناتی نہیں کی گئی۔

## تعارف

ہر مشین پر azd، متعلقہ زبان کا رن ٹائم، Docker اور Azure CLI انسٹال کرنا ایک جھنجھٹ ہے—اور یہی سب سے بڑی وجہ ہے کہ کوئی ٹیوٹوریل جو "میری مشین پر کام کرتا ہے"، دوسروں کے لیے ناکام ہو جاتا ہے۔ ایک **ڈیولپمنٹ کنٹینر** یہ مسئلہ آپ کے پورے ٹول چین کو ایک فائل میں بیان کرکے حل کرتا ہے۔ جو بھی VS Code یا GitHub Codespaces میں پروجیکٹ کھولے گا، اسے بالکل یکساں ماحول ملے گا، جس میں azd پہلے سے انسٹال ہوگا۔ اس سبق میں آپ سیکھیں گے کہ اسے کیسے شامل کرنا ہے۔

## سیکھنے کے اہداف

اس سبق کے اختتام تک آپ یہ کر سکیں گے:
- سمجھ سکیں گے کہ ڈیولپمنٹ کنٹینر کیا ہے اور یہ azd کے لیے کیوں مفید ہے
- ایک کم سے کم `.devcontainer/devcontainer.json` پروجیکٹ میں شامل کرنا
- Dev Container کے ذریعے azd، Azure CLI اور Docker شامل کرنا *فیچرز*
- پروجیکٹ کو GitHub Codespaces یا VS Code میں کھولنا

## سیکھنے کے نتائج

اس سبق کو مکمل کرنے کے بعد، آپ یہ کر سکیں گے:
- ایک `devcontainer.json` azd پروجیکٹ کے لیے تیار کرنا
- دستی تنصیبات کے بغیر azd اور Azure ٹولز شامل کرنا
- چلانا `azd up` کنٹینر یا Codespace کے اندر سے

---

## ڈیولپمنٹ کنٹینر کیا ہے؟

ڈیولپمنٹ کنٹینر، Docker پر مبنی ایک ایسا ترقیاتی ماحول ہے جس کی تعریف آپ کی ریپوزٹری میں موجود ایک `.devcontainer/devcontainer.json` فائل کرتی ہے۔ جب آپ پروجیکٹ کھولتے ہیں:

- **VS Code** (Dev Containers ایکسٹینشن کے ساتھ) کنٹینر بناتا ہے اور اس سے منسلک ہو جاتا ہے۔
- **GitHub Codespaces** کلاؤڈ میں وہی کنٹینر بناتا ہے اور براؤزر پر مبنی ایڈیٹر فراہم کرتا ہے۔

دونوں صورتوں میں، ہر معاون کو یکساں ٹولز ملتے ہیں—اور یہ پوچھنے کی ضرورت نہیں پڑتی کہ "کیا آپ نے azd انسٹال کیا ہے؟"

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## مرحلہ 1: devcontainer فائل بنائیں

بنائیں `.devcontainer/devcontainer.json` اپنے پروجیکٹ کی جڑ میں:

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

ہر حصے کا کام:

| کلید | مقصد |
|-----|---------|
| `image` | کنٹینر کے لیے بنیادی آپریٹنگ سسٹم |
| `features` | پہلے سے تیار انسٹالر—یہاں: Azure CLI، **azd**, Docker اور Node.js |
| `customizations.vscode.extensions` | azd اور Bicep کی VS Code ایکسٹینشنز خودکار طور پر انسٹال کرتا ہے |
| `forwardPorts` | آپ کی ایپ کا پورٹ براؤزر کے لیے دستیاب کرتا ہے |
| `postCreateCommand` | کنٹینر بننے کے بعد ایک بار چلتا ہے (یہاں، ایک بنیادی جانچ) |

> فیچر کا ورژن (`azd:0`) اور انسٹال کردہ CLI ورژن ایک دوسرے سے مختلف ہیں۔ فیچر کا `version` اختیار `"1.40.2"` CLI کو متعین کرنے کے لیے استعمال کریں؛ CLI ورژن کو فیچر ٹیگ کے طور پر استعمال نہ کریں۔ یہ ورژن 10 دسمبر 2026 کو تازہ کیا گیا تھا؛ اوپر نومبر میں کیا گیا جائزہ تاریخی ریکارڈ کے طور پر برقرار ہے۔

کورس کی ریپوزٹری شائع شدہ Python 3.15/Debian Bookworm ڈیولپمنٹ
امیج اور Node.js 26 LTS استعمال کرتی ہے۔ ایپلیکیشن امیجز کو الگ سے آزمایا گیا تھا؛
اس سے Codespaces یا Dev Containers فیچرز کی مکمل تعمیر کی توثیق نہیں ہوتی۔

---

## مرحلہ 2: فیچر کو اپنی ایپ کی زبان کے مطابق بنائیں

تبدیل کریں `node` فیچر کو اپنی ایپ میں استعمال ہونے والے فیچر سے:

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

برقرار رکھیں `docker-in-docker` امیجز مقامی طور پر بناتے وقت۔ ریموٹ ACR بلڈ کی ترتیب (`docker.remoteBuild: true`) ایک متبادل ہے؛ صرف ہوسٹ کی قسم سے یہ ہمیشہ لازم نہیں ہوتا کہ مقامی Docker استعمال کیا جائے۔

---

## مرحلہ 3: اسے کھولیں

**VS Code میں:**
1. انسٹال کریں **Dev Containers** ایکسٹینشن۔
2. پروجیکٹ کا فولڈر کھولیں۔
3. کلک کریں **کنٹینر میں دوبارہ کھولیں** جب اشارہ کیا جائے (یا چلائیں *Dev Containers: کنٹینر میں دوبارہ کھولیں*).

**GitHub Codespaces میں:**
1. ریپو کو GitHub پر پش کریں۔
2. کلک کریں **Code → Codespaces → main پر codespace بنائیں**.
3. کنٹینر کی تعمیر مکمل ہونے کا انتظار کریں—ٹرمینل میں azd تیار ہوگا۔

اگر ریپوزٹری کی تخلیق کے بعد چلنے والی کمانڈ Python پیکجز ڈاؤن لوڈ نہ کر سکے
TLS ہینڈشیک کی ناکامی کی وجہ سے، تو پہلے اپنا نیٹ ورک اور ادارے کی ہدایات چیک کریں۔
اگر آپ Tsinghua کے عوامی PyPI مرر پر اعتماد کرتے ہیں اور اسے استعمال کرنے کی اجازت رکھتے ہیں، تو آپ
کنٹینر کی ترتیب بدلے بغیر، کنٹینر ٹرمینل میں کمانڈ ایک بار دوبارہ چلا سکتے ہیں:
ترتیب:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

اس سے پیکجز کی درخواستیں اس تیسرے فریق کے مرر کو بھیجی جاتی ہیں اور TLS
تصدیق فعال رہتی ہے۔ یہ رضاکارانہ طور پر اختیار کیا جانے والا متبادل حل ہے، لازمی نہیں۔

---

## مرحلہ 4: کنٹینر کے اندر سے تعینات کریں

کنٹینر میں azd پہلے سے انسٹال ہے، اس لیے معمول کا طریقۂ کار بس کام کرتا ہے:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **کیوں `--use-device-code`?** ریموٹ کنٹینر یا Codespace میں کوئی مقامی براؤزر نہیں ہوتا جس پر بھیجا جا سکے، اس لیے ڈیوائس کوڈ کے ذریعے لاگ اِن کرنا قابلِ اعتماد طریقہ ہے۔ لاگ اِن مکمل کرنے کے لیے آپ براؤزر کے ٹیب میں ایک کوڈ درج کریں گے۔

---

## عام مسائل

| مسئلہ | حل |
|---------|-----|
| `azd up` امیج نہیں بنا سکتا | شامل کریں `docker-in-docker` فیچر |
| Codespaces میں براؤزر کے ذریعے لاگ اِن اٹک جاتا ہے | استعمال کریں `azd auth login --use-device-code` |
| ٹیم کے ارکان کے ٹولز مختلف ہیں | azd فیچر کے ذریعے CLI کو متعین کریں `version` اختیار استعمال کریں اور زبان کے رن ٹائمز کے ورژن بھی متعین کریں |
| ایپ براؤزر میں قابلِ رسائی نہیں | پورٹ شامل کریں `forwardPorts` |

---

## خلاصہ

- ڈیولپمنٹ کنٹینر ہر کسی کے لیے آپ کے azd ٹول چین کو قابلِ تکرار بناتا ہے۔
- Dev Container فیچرز کے ذریعے azd، Azure CLI اور Docker شامل کریں *فیچرز*.
- زبان کا فیچر اپنی ایپ کے مطابق رکھیں اور `docker-in-docker` کنٹینر ہوسٹس کے لیے برقرار رکھیں۔
- Codespaces کے اندر چلتے وقت ڈیوائس کوڈ کے ذریعے لاگ اِن کریں۔

---

## 🔗 رہنمائی

| سمت | وسیلہ |
|-----------|----------|
| **پچھلا** | [اپنی ایپ لائیں](bring-your-own-app.md) |
| **باب کا مرکزی صفحہ** | [باب 1: بنیاد اور فوری آغاز](README.md) |
| **اگلا باب** | [باب 2: AI پر مبنی ترقی](../chapter-02-ai-development/README.md) |

## 📖 متعلقہ وسائل

- [تنصیب اور سیٹ اپ](installation.md)
- [کمانڈز کی فوری فہرست](../../resources/cheat-sheet.md)
- [Dev Containers کی باضابطہ specification](https://containers.dev/)
- [azd Dev Container فیچر](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->