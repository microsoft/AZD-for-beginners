# حاويات التطوير وGitHub Codespaces لـ azd

**التنقّل بين الفصول:**
- **📚 الصفحة الرئيسية للدورة**: [AZD للمبتدئين](../../README.md)
- **📖 الفصل الحالي**: الفصل 1 - الأساسيات والبدء السريع
- **⬅السابق**: [استخدم تطبيقك الخاص](bring-your-own-app.md)
- **🚀 الفصل التالي**: [الفصل 2: التطوير بالذكاء الاصطناعي أولاً](../chapter-02-ai-development/README.md)

> هدف مراجعة الأوامر والإعدادات: `azd 1.37.2` (نوفمبر 2026). لم تُنفّذ عمليات إنشاء الحاويات أو النشر على Azure ضمن هذه المراجعة.

## مقدمة

إن تثبيت azd وبيئة تشغيل اللغة المناسبة وDocker وAzure CLI على كل جهاز أمر مرهق، وهو السبب الأول لفشل برنامج تعليمي «يعمل على جهازي» عند استخدامه من قِبل شخص آخر. أما **حاوية التطوير** فتحلّ هذه المشكلة بوصف مجموعة الأدوات الكاملة في ملف. يحصل كل من يفتح المشروع في VS Code أو GitHub Codespaces على البيئة نفسها تماماً، مع تثبيت azd مسبقاً. يوضّح هذا الدرس كيفية إضافة حاوية.

## أهداف التعلّم

بنهاية هذا الدرس، ستتمكن من:
- فهم ماهية حاوية التطوير وكيف تساعد في استخدام azd
- إضافة ملف `.devcontainer/devcontainer.json` بسيط إلى المشروع
- تضمين azd وAzure CLI وDocker عبر *ميزات حاوية التطوير*
- فتح المشروع في GitHub Codespaces أو VS Code

## نواتج التعلّم

بعد إكمال هذا الدرس، ستتمكن من:
- إنشاء ملف `devcontainer.json` لمشروع azd
- إضافة azd وأدوات Azure من دون تثبيت يدوي
- تشغيل `azd up` من داخل حاوية أو Codespace

---

## ما حاوية التطوير؟

حاوية التطوير هي بيئة تطوير قائمة على Docker، تُعرّف بواسطة ملف `.devcontainer/devcontainer.json` في مستودعك. عند فتح المشروع:

- **ينشئ VS Code** (مع إضافة Dev Containers) الحاوية ويتصل بها.
- **ينشئ GitHub Codespaces** الحاوية نفسها في السحابة ويوفّر محررًا يعمل في المتصفح.

في كلتا الحالتين، يحصل كل مساهم على الأدوات نفسها—من دون استكشاف أخطاء مثل «هل ثبّتَّ azd؟».

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## الخطوة 1: إنشاء ملف devcontainer

أنشئ `.devcontainer/devcontainer.json` في جذر مشروعك:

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

وظيفة كل جزء:

| المفتاح | الغرض |
|-----|---------|
| `image` | نظام التشغيل الأساسي للحاوية |
| `features` | أدوات التثبيت المُعدّة مسبقاً—هنا: Azure CLI و **azd**, وDocker وNode.js |
| `customizations.vscode.extensions` | تثبيت إضافتَي azd وBicep في VS Code تلقائياً |
| `forwardPorts` | إتاحة منفذ تطبيقك في المتصفح |
| `postCreateCommand` | يُشغّل مرة واحدة بعد إنشاء الحاوية (وهنا، فحص للتأكد من سلامة الإعداد) |

> إصدار الميزة (`azd:0`) وإصدار CLI المثبّت مختلفان. اضبط الخيار `version` للـميزة على `"1.40.2"` لتثبيت إصدار CLI محدد؛ لا تستخدم إصدار CLI كوسم للميزة. جرى تحديث هذا التثبيت في 10 ديسمبر 2026؛ وتظل المراجعة المذكورة أعلاه في نوفمبر مرجعاً تاريخياً.

يستخدم مستودع الدورة صورة تطوير منشورة لـ Python 3.15/مبنية على Debian Bookworm،
وNode.js 26 LTS. وقد اختُبرت صور التطبيقات بشكل منفصل؛
لكن هذا لا يشهد على إنشاء كامل لبيئة Codespaces أو لميزة Dev Containers.

---

## الخطوة 2: مطابقة الميزة مع لغة تطبيقك

استبدل ميزة `node` بالميزة المناسبة للغة التي يستخدمها تطبيقك:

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

أبقِ على `docker-in-docker` عند إنشاء الصور محلياً. ويمكن استخدام إنشاء عن بُعد مُعدّ عبر ACR (`docker.remoteBuild: true`) كبديل؛ فنوع المضيف وحده لا يستلزم دائماً استخدام Docker محلياً.

---

## الخطوة 3: فتح الحاوية

**في VS Code:**
1. ثبّت إضافة **Dev Containers** .
2. افتح مجلد المشروع.
3. انقر **إعادة الفتح في حاوية** عند ظهور المطالبة، (أو شغّل الأمر *Dev Containers: Reopen in Container*).

**في GitHub Codespaces:**
1. ادفع المستودع إلى GitHub.
2. انقر **Code → Codespaces → Create codespace on main**.
3. انتظر إنشاء الحاوية—سيكون azd جاهزاً في الطرفية.

إذا تعذّر على أمر ما بعد الإنشاء في المستودع تنزيل حزم Python بسبب
فشل في تفاوض TLS، فتحقّق أولاً من شبكتك وإرشادات مؤسستك.
إذا كنت تثق بمرآة Tsinghua PyPI العامة ومصرحاً لك باستخدامها، فيمكنك
إعادة محاولة الأمر مرة واحدة في طرفية الحاوية من دون تغيير إعدادات
الحاوية:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

يُرسل هذا طلبات الحزم إلى مرآة تابعة لجهة خارجية مع إبقاء
التحقق من TLS مفعّلاً. هذا حل بديل اختياري، وليس إلزامياً.

---

## الخطوة 4: النشر من داخل الحاوية

يكون azd مثبّتاً مسبقاً في الحاوية، لذا يعمل سير العمل المعتاد مباشرةً:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **لماذا `--use-device-code`?** لا يوجد متصفح محلي لإعادة التوجيه إليه داخل حاوية بعيدة أو Codespace، لذا يُعد تسجيل الدخول برمز الجهاز الخيار الموثوق. ستلصق رمزاً في علامة تبويب المتصفح لإكمال تسجيل الدخول.

---

## المشكلات الشائعة

| المشكلة | الحل |
|---------|-----|
| `azd up` تعذّر إنشاء صورة | أضف الميزة `docker-in-docker` إلى |
| يتوقف تسجيل الدخول عبر المتصفح في Codespaces | استخدم `azd auth login --use-device-code` |
| تختلف الأدوات بين أعضاء الفريق | ثبّت إصدار CLI عبر خيار ميزة azd، `version` وثبّت إصدارات بيئات تشغيل اللغات |
| يتعذّر الوصول إلى التطبيق في المتصفح | أضف المنفذ إلى `forwardPorts` |

---

## الملخّص

- تجعل حاوية التطوير سلسلة أدوات azd قابلة لإعادة الإنتاج لدى الجميع.
- أضف azd وAzure CLI وDocker عبر ميزات حاوية التطوير *الميزات*.
- طابق ميزة اللغة مع تطبيقك، وأبقِ على `docker-in-docker` لمضيفات الحاويات.
- استخدم تسجيل الدخول برمز الجهاز عند التشغيل داخل Codespaces.

---

## 🔗 التنقّل

| الاتجاه | المورد |
|-----------|----------|
| **السابق** | [استخدم تطبيقك الخاص](bring-your-own-app.md) |
| **الصفحة الرئيسية للفصل** | [الفصل 1: الأساسيات والبدء السريع](README.md) |
| **الفصل التالي** | [الفصل 2: التطوير بالذكاء الاصطناعي أولاً](../chapter-02-ai-development/README.md) |

## 📖 موارد ذات صلة

- [التثبيت والإعداد](installation.md)
- [ورقة مرجعية للأوامر](../../resources/cheat-sheet.md)
- [المواصفات الرسمية لـ Dev Containers](https://containers.dev/)
- [ميزة حاوية تطوير azd](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->