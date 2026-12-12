# AZD للمبتدئين: رحلة تعلّم منظّمة

![AZD للمبتدئين](../../translated_images/ar/azdbeginners.5527441dd9f74068.webp) 

[![المتابعون على GitHub](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![التفرعات على GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![النجوم على GitHub](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Discord Azure](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### ترجمات آلية (محدّثة دائمًا)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[العربية](./README.md) | [البنغالية](../bn/README.md) | [البلغارية](../bg/README.md) | [البورمية (ميانمار)](../my/README.md) | [الصينية (المبسطة)](../zh-CN/README.md) | [الصينية (التقليدية، هونغ كونغ)](../zh-HK/README.md) | [الصينية (التقليدية، ماكاو)](../zh-MO/README.md) | [الصينية (التقليدية، تايوان)](../zh-TW/README.md) | [الكرواتية](../hr/README.md) | [التشيكية](../cs/README.md) | [الدنماركية](../da/README.md) | [الهولندية](../nl/README.md) | [الإستونية](../et/README.md) | [الفنلندية](../fi/README.md) | [الفرنسية](../fr/README.md) | [الألمانية](../de/README.md) | [اليونانية](../el/README.md) | [العبرية](../he/README.md) | [الهندية](../hi/README.md) | [المجرية](../hu/README.md) | [الإندونيسية](../id/README.md) | [الإيطالية](../it/README.md) | [اليابانية](../ja/README.md) | [الكانادا](../kn/README.md) | [الخميرية](../km/README.md) | [الكورية](../ko/README.md) | [الليتوانية](../lt/README.md) | [الملايوية](../ms/README.md) | [الماليالامية](../ml/README.md) | [الماراثية](../mr/README.md) | [النيبالية](../ne/README.md) | [الإنجليزية النيجيرية العامية](../pcm/README.md) | [النرويجية](../no/README.md) | [الفارسية (الفارسية)](../fa/README.md) | [البولندية](../pl/README.md) | [البرتغالية (البرازيل)](../pt-BR/README.md) | [البرتغالية (البرتغال)](../pt-PT/README.md) | [البنجابية (الغورموخية)](../pa/README.md) | [الرومانية](../ro/README.md) | [الروسية](../ru/README.md) | [الصربية (السيريلية)](../sr/README.md) | [السلوفاكية](../sk/README.md) | [السلوفينية](../sl/README.md) | [الإسبانية](../es/README.md) | [السواحيلية](../sw/README.md) | [السويدية](../sv/README.md) | [التاغالوغية (الفلبينية)](../tl/README.md) | [التاميلية](../ta/README.md) | [التيلوغوية](../te/README.md) | [التايلاندية](../th/README.md) | [التركية](../tr/README.md) | [الأوكرانية](../uk/README.md) | [الأردية](../ur/README.md) | [الفيتنامية](../vi/README.md)

> **تفضّل باستنساخ المستودع محليًا?**
>
> يتضمن هذا المستودع ترجمات بأكثر من 50 لغة، ما يزيد حجم التنزيل بدرجة كبيرة. لاستنساخه من دون الترجمات، استخدم السحب المتفرق:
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
> بهذا تحصل على كل ما تحتاج إليه لإكمال الدورة التدريبية، مع تنزيل أسرع بكثير.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 الجديد في azd اليوم

> **خط أساس التحقق من العينات (2026-12-10):** أحدث إصدار أساسي مستقر هو
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> يغيّر هذا الإصدار استبدال البيئة بحيث يحافظ على علامات الاقتباس والشرطات المائلة العكسية،
> والأسطر الجديدة في معلمات Bicep/وTerraform. ينبغي إعادة تشغيل مسارات العمل الحالية
> `azd pipeline config` ومراجعة التغييرات المنشأة. أما دعم موفّر الامتدادات الجديد
> `azd infra generate` فلا يزال **في المعاينة**.
> اطّلع على [سجل التحقق من العينات](examples/VALIDATION.md) لمعرفة ما جرى
> التحقق منه فعليًا؛ فمراجعة الإصدار لا تثبت نجاح النشر السحابي.

### ما تعنيه فحوصات عينات ديسمبر لمسار تعلّمك

ابدأ بـ [عينات التطبيقات المحلية الأربع](examples/README.md)، التي لديها
أدلة تحقق مؤرخة تستند إلى Azure. كما اجتازت مكالمات مخزون البيع بالتجزئة والتضمين
الاختبارات، لكن النشر الكامل لمتاجر البيع بالتجزئة متعددة المناطق لا يزال متعذرًا؛
فحاوياته عناصر نائبة وليست تطبيقًا فعليًا متعدد الوكلاء.

إنشاء صورة Bookworm الكاملة [لحاوية التطوير](docs/chapter-01-foundation/dev-containers.md)
ينجح. أخفق الإعداد الافتراضي بعد الإنشاء بسبب مشكلات TLS مع PyPI العام على شبكة التحقق؛
وأكمل مرآة صريحة تتحقق من الشهادة عملية الإعداد. ومن بين عشرة مستودعات
خارجية محددة الإصدارات، اكتملت 11 من أصل 20 عملية تحقق من بناء المكونات/ولا تزال تسع عمليات متعذرة. لا تصادق هذه النتائج على عمليات نشر Azure الخارجية.
هذه النتائج لا تصادق على عمليات نشر Azure الخارجية.
استخدم [دليل الدراسة](resources/study-guide.md) للحصول على مسار للتدرب، و
[سجل التحقق](examples/VALIDATION.md) للاطلاع على الأدلة والقيود بالتفصيل.

> 📌 **تحديث التوفر العام لـFoundry (2026-11-09):** أُعلن عن **`microsoft.foundry` إتاحة الحزمة 1.0 عمومًا**, في [5 نوفمبر 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)استخدم **`azd >= 1.37.0`** وثبّتها باستخدام `azd ext install microsoft.foundry`اتبع [الدليل الإرشادي للوكيل المستضاف](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) للإعداد والاختبار محليًا والنشر. يستند هذا التحديث إلى الإرشادات المنشورة، وليس إلى نشر مباشر على Azure؛ كما أن إتاحة الحزمة عمومًا لا تعني إتاحة كل ميزة اختيارية أو امتداد أو SDK عمومًا.

يدعم Azure Developer CLI أنواعًا عديدة من التطبيقات، بما في ذلك تطبيقات الويب وواجهات API ووكلاء الذكاء الاصطناعي، من خلال المضيفات والقوالب والامتدادات المدعومة.

إليك ما يعنيه ذلك لك:

- **حزمة متاحة عمومًا لتطوير Foundry.** `microsoft.foundry` تثبّت سبعة امتدادات أساسية، بما فيها الوكلاء والمشروعات وAgent Inspector. ويبقى رمز الوكيل وإعدادات النشر معًا في `azure.yaml`.
- **اختبر التعليمات البرمجية محليًا، ثم انشرها.** استخدم `azd ai agent init --deploy-mode code`, `azd provision`و `azd ai agent run` لفحص الطلبات والاستجابات المحلية. ثم استخدم `azd deploy` لإجراء بناء عن بُعد في Foundry، من دون بناء حاوية محليًا.
- **قِس الجودة على نحو مستقل.** ثبّت **`azure.ai.evaluations`** من أجل `azd ai eval generate`, `init`و `run start`؛ فهو غير مضمن في الحزمة. احتفظ بمجموعات البيانات المنقحة ومقاييس التقييم مع التعليمات البرمجية. وينبغي للمشروعات الأقدم اتباع [دليل ترحيل التقييم والتحسين](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **أعِد استخدام الإعدادات في التكامل المستمر/والتسليم المستمر.** بعد نجاح `azd up`، أعدّ مسار عمل باستخدام `azd pipeline config`. ثبّت الحزمة على منفّذ مسار العمل واحتفظ بإعدادات المصادقة والبيئة التي جرى إنشاؤها.
- **تحسينات يومية أكثر سلاسة.** جعلت الإصدارات الحديثة `azd init` العمليات متكررة بأمان (وآمنة لإعادة التشغيل)، وجعلت `azd auth login` الرموز المميزة القديمة تُزال تلقائيًا، وأضافت مطالبة ودية `azd tool` للإعداد عند التشغيل الأول.
- **لم يتغير سير العمل الأساسي.** سواء كنت تنشر تطبيق مهام أو خدمة مصغّرة أو حلًا للذكاء الاصطناعي متعدد الوكلاء، فالأوامر واحدة.

> **ملاحظة لمستخدمي Aspire:** تشير Microsoft الآن إلى المنتج باسم **Aspire** (وكان يُعرف سابقًا باسم ".NET Aspire"). لم يتغير دعم azd لـAspire؛ فالذي تغيّر هو الاسم فقط.

إذا سبق لك استخدام azd، فدعم الذكاء الاصطناعي امتداد طبيعي، وليس أداة منفصلة أو مسارًا متقدمًا. وإذا كنت تبدأ من الصفر، فستتعلم سير عمل واحدًا يناسب كل شيء.

---

## 🚀 ما Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** هو أداة سطر أوامر سهلة الاستخدام للمطورين، تجعل نشر التطبيقات على Azure بسيطًا. فبدلًا من إنشاء عشرات موارد Azure وربطها يدويًا، يمكنك نشر تطبيقات كاملة بأمر واحد.

### سحر `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

يوفّر القالب التطبيق وإعدادات البنية الأساسية. ومع ذلك، يتطلب النشر الناجح خدمات مدعومة/ونماذج وحصة وأذونات كافية ومدخلات صحيحة، والتحقق من التطبيق المنشور. `azd up` لا يجعل القالب آمنًا أو ممتثلًا أو جاهزًا للإنتاج تلقائيًا.

---

## ❓ Azure Developer CLI مقابل Azure CLI: ما الفرق؟

هذا أكثر سؤال يطرحه المبتدئون. إليك الإجابة البسيطة:

| الميزة | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **الغرض** | إدارة موارد Azure منفردة | نشر تطبيقات كاملة |
| **طريقة التفكير** | التركيز على البنية الأساسية | التركيز على التطبيقات |
| **مثال** | `az webapp create --name myapp...` | `azd up` |
| **منحنى التعلّم** | يجب معرفة خدمات Azure | يكفي معرفة تطبيقك |
| **الأنسب لـ** | عمليات التطوير والبنية الأساسية | المطورين وإنشاء النماذج الأولية |

### تشبيه بسيط

- **Azure CLI** يشبه امتلاك كل الأدوات اللازمة لبناء منزل: مطارق ومناشير ومسامير. يمكنك بناء أي شيء، لكن عليك معرفة أعمال البناء.
- **Azure Developer CLI** يشبه الاستعانة بمقاول؛ تصف ما تريده، وهو يتولى البناء.

### متى تستخدم كلًا منهما

| الحالة | استخدم هذا |
|----------|----------|
| «أريد نشر تطبيق الويب بسرعة» | `azd up` |
| «أحتاج إلى إنشاء حساب تخزين فقط» | `az storage account create` |
| «أبني تطبيقًا كاملًا للذكاء الاصطناعي» | `azd init --template azure-search-openai-demo` |
| «أحتاج إلى تصحيح أخطاء مورد Azure محدد» | `az resource show` |
| «أريد النشر في بيئة الإنتاج التي أعددتها» | راجع الإعدادات والوصول والتكلفة وبوابات التشغيل قبل `azd up --environment production` |

### يعملان معًا!

لدى AZD وAzure CLI إعدادات ومصادقة منفصلة. استخدم `azd auth login` مع AZD، واستخدم `az login` عندما يحتاج خطاف أو أمر تشخيصي صراحةً إلى Azure CLI. يمكنك استخدام كليهما:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 اعثر على قوالب في Awesome AZD

لا تبدأ من الصفر! **Awesome AZD** هي مجموعة مجتمعية من القوالب الجاهزة للنشر:

| المورد | الوصف |
|----------|-------------|
| 🔗 [**معرض Awesome AZD**](https://azure.github.io/awesome-azd/) | استعرض أكثر من 200 قالب وانشر بنقرة واحدة |
| 🔗 [**إرسال قالب**](https://github.com/Azure/awesome-azd/issues) | ساهم بقالبك الخاص للمجتمع |
| 🔗 [**مستودع GitHub**](https://github.com/Azure/awesome-azd) | أضف نجمة واستكشف المصدر |

### قوالب الذكاء الاصطناعي الشائعة من Awesome AZD

اختر قالبًا واحدًا وضعه في مجلده الفارغ؛ فالأوامر أدناه بدائل لبعضها. ويهيئ الأمر اللاحق بـ `.` ذلك المجلد.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 ابدأ في 3 خطوات

قبل البدء، تأكد من أن جهازك جاهز للقالب الذي تريد نشره:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

إذا لم يجتز أي فحص مطلوب، فأصلح المشكلة أولًا ثم تابع البدء السريع.

### الخطوة 1: تثبيت AZD (دقيقتان)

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

### الخطوة 2: المصادقة لاستخدام AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

إذا لم تكن متأكدًا مما تحتاج إليه، فاتبع خطوات الإعداد الكاملة في [التثبيت والإعداد](docs/chapter-01-foundation/installation.md#authentication-setup).

### الخطوة 3: انشر تطبيقك الأول

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

المتوقع: HTTP 200 مع `"status": "healthy"`. ورسالة اكتمال النشر
بحد ذاتها لا تثبت أن التطبيق يعمل. القالب الأقدم `todo-nodejs-mongo`
مؤرشف؛ استخدم العينة المحلية التي تتم صيانتها للبدء السريع.

### التنظيف (لا تنسَ!)

```bash
# Review the resources before confirming their removal
azd down
```

شغّل التنظيف من دليل العينة المحددة وراجع البيئة ومجموعة الموارد بدقة
قبل التأكيد. تحقّق من الإزالة في Azure؛ فإرسال طلب الحذف لا يعني اكتماله. تحتاج موارد Foundry المعاد استخدامها وعمليات نشر ARM الخاصة بقطاع التجزئة
إلى مراجعة تنظيف مستقلة
تحتاج إلى مراجعتها [مراجعة التنظيف](examples/README.md#cleanup).
أبقِ بيانات الاعتماد ومعرّفات الحساب الخاص/ومعرّفات الموارد وتفريغات البيئة
خارج عمليات الإيداع والمشكلات وطلبات السحب.

---

## 📚 كيفية استخدام هذه الدورة

صُممت هذه الدورة من أجل **التعلّم التدريجي** - ابدأ من المستوى الذي يناسبك وتقدّم خطوةً خطوة:

| خبرتك | ابدأ من هنا |
|-----------------|------------|
| **مبتدئ تمامًا في Azure** | [الفصل 1: الأساسيات](#-chapter-1-foundation--quick-start) |
| **لديك معرفة بـ Azure، وجديد على AZD** | [الفصل 1: الأساسيات](#-chapter-1-foundation--quick-start) |
| **أرغب في نشر تطبيقات الذكاء الاصطناعي** | [الفصل 2: التطوير القائم على الذكاء الاصطناعي](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **أرغب في تدريب عملي** | [🎓 ورشة تفاعلية](workshop/README.md) - مختبر موجّه لمدة 3-4 ساعات |
| **أحتاج إلى أنماط جاهزة للإنتاج** | [الفصل 8: الإنتاج والمؤسسات](#-chapter-8-production--enterprise-patterns) |

### إعداد سريع

1. **أنشئ تفرّعًا لهذا المستودع**: [![تفرّعات GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **استنسخه**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **احصل على المساعدة**: [مجتمع Azure على Discord](https://discord.com/invite/ByRwuEEgH4)

> **تفضّل الاستنساخ محليًا؟?**

> يتضمن هذا المستودع أكثر من 50 ترجمة لغوية، ما يزيد حجم التنزيل كثيرًا. لاستنساخه من دون الترجمات، استخدم sparse checkout:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> سيمنحك هذا كل ما تحتاج إليه لإكمال الدورة، مع تنزيل أسرع بكثير.


## نظرة عامة على الدورة

أتقن Azure Developer CLI (azd) من خلال فصول منظّمة صُممت للتعلّم التدريجي. **مع تركيز خاص على نشر تطبيقات الذكاء الاصطناعي والتكامل مع Microsoft Foundry.**

### لماذا تُعد هذه الدورة أساسية للمطورين المعاصرين

غالبًا ما يحتاج المطورون الذين ينشرون أحمال عمل الذكاء الاصطناعي إلى إرشادات بشأن:
- بنى الذكاء الاصطناعي المعقدة متعددة الخدمات
- أفضل الممارسات لنشر الذكاء الاصطناعي في بيئات الإنتاج  
- تكامل خدمات Azure AI وتكوينها
- تحسين تكاليف أحمال عمل الذكاء الاصطناعي
- استكشاف مشكلات النشر الخاصة بالذكاء الاصطناعي وإصلاحها

### أهداف التعلّم

بعد إكمال هذه الدورة المنظّمة، ستتمكن من:
- **إتقان أساسيات AZD**: المفاهيم الأساسية والتثبيت والتكوين
- **نشر تطبيقات الذكاء الاصطناعي**: استخدام AZD مع خدمات Microsoft Foundry
- **تنفيذ البنية الأساسية بوصفها تعليمات برمجية**: إدارة موارد Azure باستخدام قوالب Bicep
- **استكشاف عمليات النشر وإصلاحها**: حل المشكلات الشائعة وتصحيح الأخطاء
- **التحسين للإنتاج**: الأمان والتوسّع والمراقبة وإدارة التكاليف
- **إنشاء حلول متعددة الوكلاء**: نشر بنى الذكاء الاصطناعي المعقدة

## قبل البدء: الحسابات والوصول والافتراضات

قبل البدء بالفصل 1، تأكد من إعداد ما يلي. تفترض خطوات التثبيت الواردة لاحقًا في هذا الدليل استيفاء هذه المتطلبات الأساسية.

- **اشتراك Azure**: يمكنك استخدام اشتراك حالي تابع للعمل أو حسابك الشخصي، أو إنشاء [نسخة تجريبية مجانية](https://aka.ms/azurefreetrial) للبدء.
- **إذن إنشاء موارد Azure**: في معظم التمارين، ينبغي أن يكون لديك على الأقل مستوى الوصول **Contributor** على الاشتراك أو مجموعة الموارد المستهدفة. وقد تفترض بعض الفصول أيضًا قدرتك على إنشاء مجموعات موارد وهويات مُدارة وتعيينات RBAC.
- [**حساب GitHub**](https://github.com): يفيد ذلك في إنشاء تفرّع للمستودع، وتتبع تغييراتك، واستخدام GitHub Codespaces في الورشة.
- **متطلبات تشغيل القوالب**: تحتاج بعض القوالب إلى أدوات محلية مثل Node.js أو Python أو Java أو Docker. شغّل أداة التحقق من الإعداد قبل البدء لاكتشاف الأدوات الناقصة مبكرًا.
- **إلمام أساسي بالطرفية**: لا تحتاج إلى أن تكون خبيرًا، لكن ينبغي أن تكون مرتاحًا لتشغيل أوامر مثل `git clone`, `azd auth login`، و `azd up`.

> **العمل ضمن اشتراك مؤسسي?**
> إذا كانت بيئة Azure لديك خاضعة لإدارة مسؤول، فتأكد مسبقًا من إمكانية نشر الموارد في الاشتراك أو مجموعة الموارد التي تنوي استخدامها. وإذا تعذّر ذلك، فاطلب اشتراكًا معزولًا أو صلاحية Contributor قبل البدء.

> **جديد على Azure?**
> ابدأ باستخدام نسخة Azure التجريبية الخاصة بك أو اشتراك الدفع حسب الاستخدام على https://aka.ms/azurefreetrial لتتمكن من إكمال التمارين من البداية إلى النهاية دون انتظار موافقات على مستوى المستأجر.

## 🗺️ خريطة الدورة: تنقّل سريع حسب الفصل

لكل فصل ملف README مخصص يتضمن أهداف التعلّم والبدايات السريعة والتمارين:

| الفصل | الموضوع | الدروس | المدة | مستوى التعقيد |
|---------|-------|---------|----------|------------|
| **[الفصل 1: الأساسيات](docs/chapter-01-foundation/README.md)** | الشروع في الاستخدام | [أساسيات AZD](docs/chapter-01-foundation/azd-basics.md) &#124; [التثبيت](docs/chapter-01-foundation/installation.md) &#124; [المشروع الأول](docs/chapter-01-foundation/first-project.md) | 30-45 دقيقة | ⭐ |
| **[الفصل 2: تطوير الذكاء الاصطناعي](docs/chapter-02-ai-development/README.md)** | تطبيقات قائمة على الذكاء الاصطناعي أولًا | [تكامل Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [وكلاء الذكاء الاصطناعي](docs/chapter-02-ai-development/agents.md) &#124; [نشر النماذج](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [ورشة عمل](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1-2 ساعة | ⭐⭐ |
| **[الفصل 3: التكوين](docs/chapter-03-configuration/README.md)** | المصادقة والأمان | [التكوين](docs/chapter-03-configuration/configuration.md) &#124; [المصادقة والأمان](docs/chapter-03-configuration/authsecurity.md) | 45-60 دقيقة | ⭐⭐ |
| **[الفصل 4: البنية الأساسية](docs/chapter-04-infrastructure/README.md)** | البنية الأساسية كتعليمة برمجية والنشر | [دليل النشر](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [توفير الموارد](docs/chapter-04-infrastructure/provisioning.md) | 1-1.5 ساعة | ⭐⭐⭐ |
| **[الفصل 5: الوكلاء المتعددون](docs/chapter-05-multi-agent/README.md)** | حلول وكلاء الذكاء الاصطناعي | [سيناريو قطاع التجزئة](examples/retail-scenario.md) &#124; [أنماط التنسيق](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2-3 ساعات | ⭐⭐⭐⭐ |
| **[الفصل 6: ما قبل النشر](docs/chapter-06-pre-deployment/README.md)** | التخطيط والتحقق | [فحوصات ما قبل التشغيل](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [تخطيط السعة](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [اختيار SKU](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [Application Insights](docs/chapter-06-pre-deployment/application-insights.md) | ساعة واحدة | ⭐⭐ |
| **[الفصل 7: استكشاف الأخطاء وإصلاحها](docs/chapter-07-troubleshooting/README.md)** | تصحيح الأخطاء وإصلاحها | [المشكلات الشائعة](docs/chapter-07-troubleshooting/common-issues.md) &#124; [تصحيح الأخطاء](docs/chapter-07-troubleshooting/debugging.md) &#124; [مشكلات الذكاء الاصطناعي](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1-1.5 ساعة | ⭐⭐ |
| **[الفصل 8: الإنتاج](docs/chapter-08-production/README.md)** | أنماط المؤسسات | [ممارسات الإنتاج](docs/chapter-08-production/production-ai-practices.md) | 2-3 ساعات | ⭐⭐⭐⭐ |
| **[🎓 ورشة عمل](workshop/README.md)** | مختبر عملي | [مقدمة](workshop/docs/instructions/0-Introduction.md) &#124; [اختيار](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [تحقق](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [تفكيك](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [تكوين](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [تخصيص](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [إزالة](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [اختتام](workshop/docs/instructions/7-Wrap-up.md) | 3-4 ساعات | ⭐⭐ |

**المدة الإجمالية للدورة:** ~10-14 ساعة | **التدرج في اكتساب المهارات:** مبتدئ ← جاهز للإنتاج

---

## 📚 فصول التعلّم

*اختر مسار التعلّم بناءً على مستوى خبرتك وأهدافك*

### 🚀 الفصل 1: الأساسيات والبدء السريع
**المتطلبات الأساسية**: اشتراك Azure وإلمام أساسي بسطر الأوامر  
**المدة**: 30-45 دقيقة  
**مستوى التعقيد**: ⭐

#### ما ستتعلمه
- فهم أساسيات Azure Developer CLI
- تثبيت AZD على منصتك
- إتمام أول عملية نشر بنجاح

#### موارد التعلّم
- **🎯 ابدأ من هنا**: [ما هو Azure Developer CLI؟](#-what-is-azure-developer-cli-azd)
- **📖 النظرية**: [أساسيات AZD](docs/chapter-01-foundation/azd-basics.md) - المفاهيم والمصطلحات الأساسية
- **⚙️ الإعداد**: [التثبيت والإعداد](docs/chapter-01-foundation/installation.md) - أدلة خاصة بكل منصة
- **🛠️ تطبيق عملي**: [مشروعك الأول](docs/chapter-01-foundation/first-project.md) - شرح تفصيلي خطوة بخطوة
- **📋 مرجع سريع**: [ورقة غش للأوامر](resources/cheat-sheet.md)

#### تمارين عملية
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 نتيجة الفصل**: نشر تطبيق ويب بسيط بنجاح على Azure باستخدام AZD

**✅ التحقق من النجاح:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 الوقت المستغرق:** 30-45 دقيقة  
**📈 مستوى المهارة بعد إتمامه:** القدرة على نشر التطبيقات الأساسية بشكل مستقل

---

### 🤖 الفصل 2: التطوير القائم على الذكاء الاصطناعي أولًا (موصى به لمطوري الذكاء الاصطناعي)
**المتطلبات الأساسية**: إكمال الفصل 1  
**المدة**: 1-2 ساعة  
**مستوى التعقيد**: ⭐⭐

#### ما ستتعلمه
- تكامل Microsoft Foundry مع AZD
- نشر التطبيقات المدعومة بالذكاء الاصطناعي
- فهم تكوينات خدمات الذكاء الاصطناعي

#### موارد التعلّم
- **🎯 ابدأ من هنا**: [تكامل Microsoft Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 وكلاء الذكاء الاصطناعي**: [دليل وكلاء الذكاء الاصطناعي](docs/chapter-02-ai-development/agents.md) - نشر وكلاء أذكياء باستخدام AZD
- **📖 الأنماط**: [نشر نماذج الذكاء الاصطناعي](docs/chapter-02-ai-development/ai-model-deployment.md) - نشر نماذج الذكاء الاصطناعي وإدارتها
- **🛠️ ورشة عمل**: [مختبر ورشة عمل الذكاء الاصطناعي](docs/chapter-02-ai-development/ai-workshop-lab.md) - جهّز حلول الذكاء الاصطناعي لتكون متوافقة مع AZD
- **🎥 دليل تفاعلي**: [مواد الورشة](workshop/README.md) - تعلّم عبر المتصفح باستخدام MkDocs * بيئة DevContainer
- **📋 القوالب**: [قوالب Microsoft Foundry](#featured-microsoft-foundry-templates)
- **📝 أمثلة**: [أمثلة على النشر باستخدام AZD](examples/README.md)

#### تمارين عملية
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 نتيجة الفصل**: نشر تطبيق دردشة مدعوم بالذكاء الاصطناعي وتكوينه مع إمكانات RAG

**✅ التحقق من النجاح:**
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

**📊 الوقت المستغرق:** 1-2 ساعة  
**📈 مستوى المهارة بعد إتمامه:** القدرة على نشر تطبيقات تعلّم الذكاء الاصطناعي وتحديد المتطلبات الإضافية اللازمة للجاهزية للإنتاج
**💰 الوعي بالتكاليف:** فهم تكاليف التطوير الشهرية البالغة $80-150/شهريًا، وتكاليف الإنتاج البالغة $300-3500/شهريًا

#### 💰 اعتبارات التكلفة لنشر تطبيقات الذكاء الاصطناعي

**بيئة التطوير (التكلفة التقديرية $80-150/شهريًا):**
- نماذج Microsoft Foundry (الدفع حسب الاستخدام): $0-50/شهريًا (بحسب استخدام الرموز)
- AI Search (المستوى الأساسي): $75/شهريًا
- Container Apps (الاستهلاك): $0-20/شهريًا
- التخزين (قياسي): $1-5/شهريًا

**بيئة الإنتاج (التكلفة التقديرية $300-3,500+/شهريًا):**
- نماذج Microsoft Foundry (PTU لأداء ثابت): $3,000+/شهريًا أو الدفع حسب الاستخدام مع حجم كبير
- AI Search (المستوى القياسي): $250/شهريًا
- Container Apps (مخصص): $50-100/شهريًا
- Application Insights: $5-50/شهريًا
- التخزين (متميز): $10-50/شهريًا

**💡 نصائح لتحسين التكلفة:**
- تحقق من أسعار استدلال النماذج والرصيد الخاص بحسابك؛ إذ لا يتضمن Azure OpenAI رصيدًا مجانيًا شهريًا موحدًا قدره 50,000 رمز
- شغّل الأمر `azd down` لحذف الموارد عند عدم الحاجة إليها، بعد مراجعة البيئة المحددة
- ابدأ بالفوترة القائمة على الاستهلاك، ولا تنتقل إلى PTU إلا في الإنتاج
- استخدم `azd provision --preview` لمعاينة البنية الأساسية المخطط لها، ثم احسب أسعار الموارد الناتجة باستخدام حاسبة أسعار Azure
- فعّل التوسّع التلقائي: لا تدفع إلا مقابل الاستخدام الفعلي

**مراقبة التكاليف:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ الفصل 3: التكوين والمصادقة
**المتطلبات الأساسية**: إكمال الفصل 1  
**المدة**: 45-60 دقيقة  
**مستوى التعقيد**: ⭐⭐

#### ما ستتعلمه
- إعداد البيئات وإدارتها
- أفضل ممارسات المصادقة والأمان
- تسمية الموارد وتنظيمها

#### مصادر التعلم
- **📖 الإعداد**: [دليل الإعداد](docs/chapter-03-configuration/configuration.md) - إعداد البيئة
- **🔐 الأمان**: [أنماط المصادقة والهوية المُدارة](docs/chapter-03-configuration/authsecurity.md) - أنماط المصادقة
- **📝 أمثلة**: [مثال تطبيق قاعدة بيانات](examples/database-app/README.md) - أمثلة AZD لقواعد البيانات

#### تمارين عملية
- إعداد بيئات متعددة (التطوير، والتجهيز، والإنتاج)
- إعداد المصادقة باستخدام الهوية المُدارة
- تنفيذ إعدادات خاصة بكل بيئة

**💡 نتيجة الفصل**: إدارة بيئات متعددة باستخدام المصادقة والأمان المناسبين

---

### 🏗️ الفصل 4: البنية الأساسية كتعليمة برمجية والنشر
**المتطلبات الأساسية**: إكمال الفصول 1-3  
**المدة**: من ساعة إلى ساعة ونصف  
**مستوى التعقيد**: ⭐⭐⭐

#### ما ستتعلمه
- أنماط النشر المتقدمة
- البنية الأساسية كتعليمة برمجية باستخدام Bicep
- استراتيجيات توفير الموارد

#### مصادر التعلم
- **📖 النشر**: [دليل النشر](docs/chapter-04-infrastructure/deployment-guide.md) - سير العمل الكامل
- **🏗التوفير**: [توفير الموارد](docs/chapter-04-infrastructure/provisioning.md) - إدارة موارد Azure
- **📝 أمثلة**: [مثال تطبيق حاويات](../../examples/container-app) - عمليات النشر المُحتواة

#### تمارين عملية
- إنشاء قوالب Bicep مخصصة
- نشر تطبيقات متعددة الخدمات
- تنفيذ استراتيجيات النشر الأزرق والأخضر

**💡 نتيجة الفصل**: نشر تطبيقات معقدة متعددة الخدمات باستخدام قوالب بنية أساسية مخصصة

---

### 🎯 الفصل 5: حلول الذكاء الاصطناعي متعددة الوكلاء (متقدم)
**المتطلبات الأساسية**: إكمال الفصلين 1-2  
**المدة**: من ساعتين إلى 3 ساعات  
**مستوى التعقيد**: ⭐⭐⭐⭐

#### ما ستتعلمه
- أنماط بنية الأنظمة متعددة الوكلاء
- تنسيق الوكلاء وتعاونهم
- عمليات نشر الذكاء الاصطناعي الجاهزة للإنتاج

#### مصادر التعلم
- **🤖 التصميم المميز**: [حل البيع بالتجزئة متعدد الوكلاء](examples/retail-scenario.md) - مخطط للبنية، وليس تطبيقًا كاملًا
- **🛠قوالب ARM**: [حزمة قوالب ARM](../../examples/retail-multiagent-arm-template) - هيكل أساسي للبنية التحتية؛ راجع المتطلبات الأساسية ومكونات التطبيق الناقصة
- **📖 البنية**: [أنماط التنسيق بين الوكلاء المتعددين](docs/chapter-06-pre-deployment/coordination-patterns.md) - الأنماط

#### تمارين عملية
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 نتيجة الفصل**: فهم تصميم الأنظمة متعددة الوكلاء وتحديد أعمال التنفيذ والتحقق والتشغيل اللازمة، بما يتجاوز هيكل البنية التحتية الأساسي

---

### 🔍 الفصل 6: التحقق والتخطيط قبل النشر
**المتطلبات الأساسية**: إكمال الفصل 4  
**المدة**: ساعة واحدة  
**مستوى التعقيد**: ⭐⭐

#### ما ستتعلمه
- تخطيط السعة والتحقق من الموارد
- استراتيجيات اختيار SKU
- فحوصات ما قبل التشغيل وأتمتتها

#### مصادر التعلم
- **📊 التخطيط**: [تخطيط السعة](docs/chapter-06-pre-deployment/capacity-planning.md) - التحقق من الموارد
- **💰 الاختيار**: [اختيار SKU](docs/chapter-06-pre-deployment/sku-selection.md) - خيارات فعالة من حيث التكلفة
- **✅ التحقق**: [فحوصات ما قبل التشغيل](docs/chapter-06-pre-deployment/preflight-checks.md) - البرامج النصية المؤتمتة

#### تمارين عملية
- تشغيل البرامج النصية للتحقق من السعة
- تحسين اختيارات SKU لتقليل التكلفة
- تنفيذ فحوصات مؤتمتة قبل النشر

**💡 نتيجة الفصل**: التحقق من عمليات النشر وتحسينها قبل تنفيذها

---

### 🚨 الفصل 7: استكشاف الأخطاء وإصلاحها وتصحيحها
**المتطلبات الأساسية**: إكمال أي فصل عن النشر  
**المدة**: من ساعة إلى ساعة ونصف  
**مستوى التعقيد**: ⭐⭐

#### ما ستتعلمه
- أساليب منهجية لتصحيح الأخطاء
- المشكلات الشائعة وحلولها
- استكشاف مشكلات الذكاء الاصطناعي وإصلاحها

#### مصادر التعلم
- **🔧 المشكلات الشائعة**: [المشكلات الشائعة](docs/chapter-07-troubleshooting/common-issues.md) - الأسئلة الشائعة والحلول
- **🕵تصحيح الأخطاء**: [دليل تصحيح الأخطاء](docs/chapter-07-troubleshooting/debugging.md) - استراتيجيات خطوة بخطوة
- **🤖 مشكلات الذكاء الاصطناعي**: [استكشاف مشكلات الذكاء الاصطناعي وإصلاحها](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - مشكلات خدمات الذكاء الاصطناعي

#### تمارين عملية
- تشخيص حالات فشل النشر
- حل مشكلات المصادقة
- تصحيح أخطاء الاتصال بخدمات الذكاء الاصطناعي

**💡 نتيجة الفصل**: تشخيص مشكلات النشر الشائعة وحلها بشكل مستقل

---

### 🏢 الفصل 8: أنماط الإنتاج والمؤسسات
**المتطلبات الأساسية**: إكمال الفصول 1-4  
**المدة**: من ساعتين إلى 3 ساعات  
**مستوى التعقيد**: ⭐⭐⭐⭐

#### ما ستتعلمه
- استراتيجيات النشر في بيئات الإنتاج
- أنماط الأمان المؤسسي
- المراقبة وتحسين التكلفة

#### مصادر التعلم
- **🏭 الإنتاج**: [أفضل ممارسات الذكاء الاصطناعي في بيئات الإنتاج](docs/chapter-08-production/production-ai-practices.md) - الأنماط المؤسسية
- **📝 أمثلة**: [مثال الخدمات المصغرة](../../examples/microservices) - البنى المعقدة
- **📊 المراقبة**: [التكامل مع Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - المراقبة

#### تمارين عملية
- تنفيذ أنماط الأمان المؤسسي
- إعداد مراقبة شاملة
- النشر في بيئة الإنتاج مع الحوكمة المناسبة

**💡 نتيجة الفصل**: نشر تطبيقات جاهزة للمؤسسات بإمكانات إنتاجية متكاملة

---

## 🎓 لمحة عامة عن ورشة العمل: تجربة تعليمية عملية

> **⚠حالة ورشة العمل: قيد التطوير**  
> يجري حاليًا إعداد مواد ورشة العمل وتحسينها. الوحدات الأساسية جاهزة للعمل، لكن بعض الأقسام المتقدمة غير مكتملة. نعمل بنشاط على استكمال المحتوى كله. [تتبّع التقدم ←](workshop/README.md)

### مواد ورشة العمل التفاعلية
**تعلّم عملي شامل باستخدام أدوات مستندة إلى المتصفح وتمارين إرشادية**

توفر مواد ورشة العمل تجربة تعليمية تفاعلية ومنظمة، وتكمل المنهج القائم على الفصول أعلاه. صُممت الورشة للتعلم الذاتي وللجلسات التي يقودها مدرب.

#### ميزات ورشة العمل
- **واجهة مستندة إلى المتصفح**: ورشة عمل متكاملة مدعومة بـ MkDocs، مع ميزات البحث والنسخ وتغيير المظهر
- **التكامل مع GitHub Codespaces**: إعداد بيئة تطوير بنقرة واحدة
- **مسار تعلّم منظّم**: تمارين إرشادية من 8 وحدات (إجمالي المدة من 3 إلى 4 ساعات)
- **منهجية تدريجية**: مقدمة ← اختيار ← تحقق ← تفكيك ← إعداد ← تخصيص ← إزالة ← ختام
- **بيئة DevContainer تفاعلية**: أدوات وتبعيات مُعدّة مسبقًا

#### بنية وحدات ورشة العمل
تتبع ورشة العمل منهجية **تدريجية من 8 وحدات** تأخذك من الاستكشاف إلى إتقان النشر:

| الوحدة | الموضوع | ما ستفعله | المدة |
|--------|-------|----------------|----------|
| **0. المقدمة** | نظرة عامة على ورشة العمل | فهم أهداف التعلم والمتطلبات الأساسية وبنية ورشة العمل | 15 دقيقة |
| **1. الاختيار** | استكشاف القوالب | استكشاف قوالب AZD واختيار قالب الذكاء الاصطناعي المناسب لسيناريوك | 20 دقيقة |
| **2. التحقق** | النشر والتحقق | نشر القالب باستخدام `azd up` والتحقق من عمل البنية التحتية | 30 دقيقة |
| **3. التفكيك** | فهم البنية | استخدام GitHub Copilot لاستكشاف بنية القالب وملفات Bicep وتنظيم التعليمات البرمجية | 30 دقيقة |
| **4. الإعداد** | التعمق في azure.yaml | إتقان `azure.yaml` الإعداد وخطافات دورة الحياة ومتغيرات البيئة | 30 دقيقة |
| **5. التخصيص** | اجعله ملائمًا لك | تمكين البحث بالذكاء الاصطناعي والتتبّع والتقييم، وتخصيص الحل ليناسب سيناريوك | 45 دقيقة |
| **6. الإزالة** | التنظيف | إلغاء توفير الموارد بأمان باستخدام `azd down --purge` | 15 دقيقة |
| **7. الختام** | الخطوات التالية | مراجعة الإنجازات والمفاهيم الأساسية ومتابعة رحلة التعلم | 15 دقيقة |

**سير ورشة العمل:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 بدء استخدام ورشة العمل
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 مخرجات التعلم من ورشة العمل
عند إكمال ورشة العمل، سيتمكن المشاركون من:
- **نشر تطبيقات ذكاء اصطناعي جاهزة للإنتاج**: استخدام AZD مع خدمات Microsoft Foundry
- **إتقان البنى متعددة الوكلاء**: تنفيذ حلول لوكلاء ذكاء اصطناعي متعاونين
- **تطبيق أفضل ممارسات الأمان**: إعداد المصادقة والتحكم في الوصول
- **التحسين لتحقيق قابلية التوسع**: تصميم عمليات نشر فعالة من حيث التكلفة وعالية الأداء
- **استكشاف مشكلات النشر وإصلاحها**: حل المشكلات الشائعة بشكل مستقل

#### 📖 موارد ورشة العمل
- **🎥 الدليل التفاعلي**: [مواد ورشة العمل](workshop/README.md) - بيئة تعليمية مستندة إلى المتصفح
- **📋 إرشادات تفصيلية لكل وحدة**:
  - [0. المقدمة](workshop/docs/instructions/0-Introduction.md) - نظرة عامة على ورشة العمل وأهدافها
  - [1. الاختيار](workshop/docs/instructions/1-Select-AI-Template.md) - العثور على قوالب الذكاء الاصطناعي واختيارها
  - [2. التحقق](workshop/docs/instructions/2-Validate-AI-Template.md) - نشر القوالب والتحقق منها
  - [3. التفكيك](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - استكشاف بنية القوالب
  - [4. الإعداد](workshop/docs/instructions/4-Configure-AI-Template.md) - إتقان azure.yaml
  - [5. التخصيص](workshop/docs/instructions/5-Customize-AI-Template.md) - تخصيص الحل ليناسب سيناريوك
  - [6. الإزالة](workshop/docs/instructions/6-Teardown-Infrastructure.md) - تنظيف الموارد
  - [7. الختام](workshop/docs/instructions/7-Wrap-up.md) - المراجعة والخطوات التالية
- **🛠مختبر ورشة عمل الذكاء الاصطناعي**: [مختبر ورشة عمل الذكاء الاصطناعي](docs/chapter-02-ai-development/ai-workshop-lab.md) - تمارين تركّز على الذكاء الاصطناعي
- **💡 البدء السريع**: [دليل إعداد ورشة العمل](workshop/README.md#browser-based-guide) - إعداد البيئة

**مناسب تمامًا لـ**: التدريب المؤسسي، والمقررات الجامعية، والتعلم الذاتي، والمعسكرات التدريبية للمطورين.

---

## 📖 تعمّق: إمكانات AZD

إلى جانب الأساسيات، يوفر AZD ميزات قوية لعمليات النشر في بيئات الإنتاج:

- **عمليات نشر قائمة على القوالب** - استخدام قوالب جاهزة لأنماط التطبيقات الشائعة
- **البنية الأساسية كتعليمة برمجية** - إدارة موارد Azure باستخدام Bicep أو Terraform  
- **سير عمل متكامل** - توفير التطبيقات ونشرها ومراقبتها بسلاسة
- **ملائم للمطورين** - مصمم لتحسين إنتاجية المطورين وتجربتهم

### **AZD وMicrosoft Foundry: الخيار الأمثل لعمليات نشر الذكاء الاصطناعي**

**لماذا AZD لحلول الذكاء الاصطناعي؟?** يعالج AZD أبرز التحديات التي يواجهها مطورو الذكاء الاصطناعي:

- **قوالب جاهزة للذكاء الاصطناعي** - قوالب مُعدّة مسبقًا لنماذج Microsoft Foundry وخدمات Azure AI وأحمال عمل تعلّم الآلة
- **عمليات نشر آمنة للذكاء الاصطناعي** - أنماط أمان مضمنة لخدمات الذكاء الاصطناعي ومفاتيح API ونقاط نهاية النماذج  
- **أنماط الذكاء الاصطناعي للإنتاج** - أفضل الممارسات لنشر تطبيقات ذكاء اصطناعي قابلة للتوسع وفعالة من حيث التكلفة
- **سير عمل متكامل للذكاء الاصطناعي** - من تطوير النموذج إلى النشر في بيئة الإنتاج مع المراقبة المناسبة
- **تحسين التكلفة** - تخصيص الموارد واستراتيجيات التوسع الذكية لأحمال عمل الذكاء الاصطناعي
- **التكامل مع Microsoft Foundry** - اتصال سلس بكتالوج نماذج Microsoft Foundry ونقاط نهايته

---

## 🎯 مكتبة القوالب والأمثلة

### مميز: قوالب Microsoft Foundry
**ابدأ من هنا إذا كنت تنشر تطبيقات الذكاء الاصطناعي!**

> **ملاحظة:** توضح هذه القوالب أنماطًا متنوعة للذكاء الاصطناعي. بعضها عينات Azure خارجية، وبعضها تطبيقات محلية.

| القالب | الفصل | مستوى التعقيد | الخدمات | النوع |
|----------|---------|------------|----------|------|
| [**البدء باستخدام دردشة الذكاء الاصطناعي**](https://github.com/Azure-Samples/get-started-with-ai-chat) | الفصل 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | خارجي |
| [**البدء باستخدام وكلاء الذكاء الاصطناعي**](https://github.com/Azure-Samples/get-started-with-ai-agents) | الفصل 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| خارجي |
| [**عرض توضيحي لـ Azure Search وOpenAI**](https://github.com/Azure-Samples/azure-search-openai-demo) | الفصل 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (افتراضي) + Storage | خارجي |
| [**البدء السريع لتطبيق دردشة OpenAI**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | الفصل 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | خارجي |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | الفصل 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | خارجي |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | الفصل 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | خارجي |
| [**حل البيع بالتجزئة متعدد الوكلاء**](examples/retail-scenario.md) | الفصل 5 | ⭐⭐⭐⭐ | بنية مقترحة وهيكل أساسي للبنية التحتية؛ يتطلب تنفيذ التطبيق | **مخطط محلي** |

### مميز: سيناريوهات تعليمية متكاملة
**قوالب تعليمية مرتبطة بالفصول؛ تحقّق من حالة كل مشروع منبع**

تمت أرشفة مستودعات `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`و `contoso-chat` في **أُرشفت**
عند التحقق منها في 10 ديسمبر 2026. والروابط أدناه مراجع تاريخية،
وليست توصيات لعمليات نشر تتم صيانتها. استخدم
[التطبيقات المحلية](examples/README.md) أو قالبًا نشطًا تكون قد راجعت متطلباته الأساسية
مسبقًا. لا يوجد هنا قالب خارجي معتمد للاستخدام في بيئة الإنتاج.

| القالب | الفصل التعليمي | مستوى التعقيد | الموضوع التعليمي الأساسي |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | الفصل 2 | ⭐ | أنماط أساسية لنشر الذكاء الاصطناعي |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | الفصل 2 | ⭐⭐ | تنفيذ RAG باستخدام Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | الفصل 2 | ⭐⭐ | دردشة مدعومة بالوكلاء واختبارات تقييم خاصة بالعينة |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | الفصل 5 | ⭐⭐⭐ | إطار عمل الوكلاء واستدعاء الوظائف |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | الفصل 8 | ⭐⭐⭐ | تنسيق الذكاء الاصطناعي للمؤسسات |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | الفصل 5 | ⭐⭐⭐⭐ | بنية متعددة الوكلاء تضم وكيلي العملاء والمخزون |

### التعلّم من الأمثلة

> **📌 الأمثلة المحلية والخارجية:**  
> **أمثلة محلية** (في هذا المستودع) = راجع ملف README الخاص بالمثال للاطلاع على حالة التنفيذ والمتطلبات الأساسية
> **أمثلة خارجية** (عينات Azure) = استنسخ المستودعات المرتبطة

#### أمثلة محلية (جاهز للاستخدام)
- [**حل البيع بالتجزئة متعدد الوكلاء**](examples/retail-scenario.md) - مخطط بنية مع هيكل أساسي لبنية تحتية باستخدام ARM
  - أدوار مقترحة لوكيلي العملاء والمخزون
  - يجب تنفيذ التعليمات البرمجية الخاصة بالمراقبة والتقييم والتطبيق والتحقق منها
  - إن توفير الموارد وحده لا ينتج عنه تطبيق بيع بالتجزئة يعمل

#### أمثلة محلية - تطبيقات الحاويات (الفصول 2-5)
**أمثلة شاملة لنشر الحاويات في هذا المستودع:**
- [**أمثلة تطبيقات الحاويات**](examples/container-app/README.md) - دليل كامل لعمليات النشر المحوّلة إلى حاويات
  - [واجهة Flask API بسيطة](../../examples/container-app/simple-flask-api) - واجهة REST API أساسية مع التوسع إلى الصفر
  - [بنية الخدمات المصغّرة](../../examples/container-app/microservices) - عينة تعليمية من خدمتين؛ ويتطلب استخدامها في الإنتاج مزيدًا من التحصين
  - أنماط النشر السريع والإنتاجي والمتقدم
  - إرشادات المراقبة والأمان وتحسين التكلفة

#### أمثلة خارجية - تطبيقات بسيطة (الفصول 1-2)
**مراجع سابقة ومثال نشط للحاويات (تحقق من الحالة قبل الاستخدام):**
- [تطبيق ويب بسيط - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - أنماط النشر الأساسية
- [موقع ويب ثابت - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - نشر المحتوى الثابت
- [تطبيق حاويات - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - نشر REST API

#### أمثلة خارجية - تكامل قواعد البيانات (الفصلان 3-4)  
- [تطبيق قاعدة بيانات - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - أنماط الاتصال بقواعد البيانات
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - سير عمل بيانات بلا خوادم

#### أمثلة خارجية - أنماط متقدمة (الفصول 4-8)
- [خدمات Java المصغّرة](https://github.com/Azure-Samples/java-microservices-aca-lab) - بنيات متعددة الخدمات
- [وظائف Container Apps](https://github.com/Azure-Samples/container-apps-jobs) - معالجة المهام في الخلفية  
- [مسار عمل تعلّم آلي للمؤسسات](https://github.com/Azure/mlops-v2) - أنماط مرجعية لـ MLOps؛ وليست قالب AZD جاهزًا للاستخدام مباشرةً

### مجموعات القوالب الخارجية
- [**معرض قوالب AZD الرسمي**](https://azure.github.io/awesome-azd/) - مجموعة منتقاة من القوالب الرسمية والمجتمعية
- [**قوالب Azure Developer CLI**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - وثائق قوالب Microsoft Learn
- [**دليل الأمثلة**](examples/README.md) - أمثلة تعليمية محلية مع شروحات مفصلة

---

## 📚 موارد التعلّم والمراجع

### مراجع سريعة
- [**ورقة مرجعية للأوامر**](resources/cheat-sheet.md) - أوامر azd الأساسية مرتبة حسب الفصل
- [**مسرد المصطلحات**](resources/glossary.md) - مصطلحات Azure وazd  
- [**الأسئلة الشائعة**](resources/faq.md) - الأسئلة الشائعة مرتبة حسب فصول التعلّم
- [**دليل الدراسة**](resources/study-guide.md) - تمارين تدريبية شاملة

### ورش عمل تطبيقية
- [**مختبر ورشة عمل الذكاء الاصطناعي**](docs/chapter-02-ai-development/ai-workshop-lab.md) - اجعل حلول الذكاء الاصطناعي قابلة للنشر باستخدام AZD (ساعتان إلى 3 ساعات)
- [**ورشة عمل تفاعلية**](workshop/README.md) - تمارين إرشادية من 8 وحدات باستخدام MkDocs وGitHub Codespaces
  - يتبع: المقدمة ← الاختيار ← التحقق ← التفكيك ← التكوين ← التخصيص ← الإزالة ← الختام

### موارد تعلّم خارجية
- [وثائق Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [مركز بنية Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [حاسبة أسعار Azure](https://azure.microsoft.com/pricing/calculator/)
- [حالة Azure](https://status.azure.com/)

### مهارات وكلاء الذكاء الاصطناعي لمحررك
- [**مهارات Microsoft Azure على skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 مهارة مفتوحة للوكلاء في Azure AI وFoundry والنشر والتشخيص وتحسين التكلفة وغيرها. ثبّتها في GitHub Copilot أو Cursor أو Claude Code أو أي وكيل مدعوم:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 دليل سريع لاستكشاف الأخطاء وإصلاحها

**مشكلات شائعة يواجهها المبتدئون وحلول فورية لها:**

<details>
<summary><strong>❌ «azd: الأمر غير موجود»</strong></summary>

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
<summary><strong>❌ «لم يتم العثور على اشتراك» أو «لم يتم تعيين الاشتراك»</strong></summary>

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
<summary><strong>❌ «InsufficientQuota» أو «تم تجاوز الحصة»</strong></summary>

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
<summary><strong>❌ يفشل الأمر «azd up» في منتصف التنفيذ</strong></summary>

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
<summary><strong>❌ «فشل المصادقة» أو «انتهت صلاحية الرمز المميز»</strong></summary>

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
<summary><strong>❌ «المورد موجود بالفعل» أو تعارضات التسمية</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ يستغرق نشر القالب وقتًا طويلًا</strong></summary>

**أوقات الانتظار المعتادة:**
- تطبيق ويب بسيط: 5-10 دقائق
- تطبيق مع قاعدة بيانات: 10-15 دقيقة
- تطبيقات الذكاء الاصطناعي: 15-25 دقيقة (توفير OpenAI بطيء)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ «تم رفض الإذن» أو «ممنوع»</strong></summary>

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
<summary><strong>❌ يتعذر العثور على عنوان URL للتطبيق المنشور</strong></summary>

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

### 📚 موارد شاملة لاستكشاف الأخطاء وإصلاحها

- **دليل المشكلات الشائعة:** [حلول مفصلة](docs/chapter-07-troubleshooting/common-issues.md)
- **مشكلات خاصة بالذكاء الاصطناعي:** [استكشاف أخطاء الذكاء الاصطناعي وإصلاحها](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **دليل تصحيح الأخطاء:** [تصحيح الأخطاء خطوة بخطوة](docs/chapter-07-troubleshooting/debugging.md)
- **الحصول على المساعدة:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 إكمال الدورة والشهادة

### تتبّع التقدم
تتبّع تقدّمك في التعلّم عبر كل فصل:

- [ ] **الفصل 1**: الأساسيات والبدء السريع ✅
- [ ] **الفصل 2**: التطوير الذي يضع الذكاء الاصطناعي أولًا ✅  
- [ ] **الفصل 3**: التكوين والمصادقة ✅
- [ ] **الفصل 4**: البنية التحتية كتعليمة برمجية والنشر ✅
- [ ] **الفصل 5**: حلول الذكاء الاصطناعي متعددة الوكلاء ✅
- [ ] **الفصل 6**: التحقق والتخطيط قبل النشر ✅
- [ ] **الفصل 7**: استكشاف الأخطاء وإصلاحها وتصحيحها ✅
- [ ] **الفصل 8**: أنماط الإنتاج والمؤسسات ✅

### التحقق من التعلّم
بعد إكمال كل فصل، تحقّق من معرفتك من خلال:
1. **تمرين عملي**: إكمال عملية النشر التطبيقية للفصل
2. **اختبار المعرفة**: مراجعة قسم الأسئلة الشائعة الخاص بفصلك
3. **نقاش مجتمعي**: شارك تجربتك في Azure Discord
4. **الفصل التالي**: انتقل إلى مستوى التعقيد التالي

### فوائد إكمال الدورة
بعد إكمال جميع الفصول، ستكون قد اكتسبت:
- **خبرة إنتاجية**: نشرت تطبيقات ذكاء اصطناعي حقيقية على Azure
- **مهارات مهنية**: قدرات نشر جاهزة للمؤسسات  
- **تقدير المجتمع**: عضوًا نشطًا في مجتمع مطوري Azure
- **التقدم المهني**: خبرة مطلوبة في AZD ونشر الذكاء الاصطناعي

---

## 🤝 المجتمع والدعم

### الحصول على المساعدة والدعم
- **المشكلات التقنية**: [الإبلاغ عن الأخطاء وطلب الميزات](https://github.com/microsoft/azd-for-beginners/issues)
- **أسئلة التعلّم**: [مجتمع Microsoft Azure على Discord](https://discord.gg/microsoft-azure) و [![Microsoft Foundry على Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **المساعدة في مسائل الذكاء الاصطناعي**: انضم إلى [![Microsoft Foundry على Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **الوثائق**: [وثائق Azure Developer CLI الرسمية](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### رؤى المجتمع من Microsoft Foundry على Discord

**موضوعات يناقشها المجتمع:**
- عمليات نشر متعددة الخدمات وإدارة بيانات الاعتماد والاستعداد للإنتاج
- قوالب خاصة بالذكاء الاصطناعي وأدلة استكشاف الأخطاء وإصلاحها وأفضل الممارسات

**انضم إلى مجتمعنا من أجل:**
- مشاركة تجاربك مع AZD والذكاء الاصطناعي والحصول على المساعدة
- الوصول المبكر إلى معاينات قوالب الذكاء الاصطناعي الجديدة
- المساهمة في أفضل ممارسات نشر الذكاء الاصطناعي
- التأثير في تطوير ميزات الذكاء الاصطناعي وAZD المستقبلية

### المساهمة في الدورة
نرحب بمساهماتكم! يرجى قراءة [دليل المساهمة](CONTRIBUTING.md) للاطلاع على التفاصيل حول:
- **تحسين المحتوى**: تحسين الفصول والأمثلة الحالية
- **أمثلة جديدة**: إضافة سيناريوهات وقوالب من العالم الحقيقي  
- **الترجمة**: المساعدة في الحفاظ على دعم اللغات المتعددة
- **تقارير الأخطاء**: تحسين الدقة والوضوح
- **معايير المجتمع**: اتباع إرشادات مجتمعنا الشامل للجميع

---

## 📄 معلومات الدورة

### الترخيص
هذا المشروع مرخص بموجب ترخيص MIT - راجع ملف [LICENSE](../../LICENSE) للاطلاع على التفاصيل.

### موارد تعلّم أخرى من Microsoft

يقدّم فريقنا دورات تعلّم شاملة أخرى:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j للمبتدئين](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js للمبتدئين](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain للمبتدئين](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / الوكلاء
[![AZD للمبتدئين](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![الذكاء الاصطناعي الطرفي للمبتدئين](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP للمبتدئين](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![وكلاء الذكاء الاصطناعي للمبتدئين](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### سلسلة الذكاء الاصطناعي التوليدي
[![الذكاء الاصطناعي التوليدي للمبتدئين](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![الذكاء الاصطناعي التوليدي (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![الذكاء الاصطناعي التوليدي (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![الذكاء الاصطناعي التوليدي (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### التعلّم الأساسي
[![تعلّم الآلة للمبتدئين](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![علم البيانات للمبتدئين](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![الذكاء الاصطناعي للمبتدئين](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![الأمن السيبراني للمبتدئين](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![تطوير الويب للمبتدئين](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![إنترنت الأشياء للمبتدئين](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![تطوير XR للمبتدئين](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### سلسلة Copilot
[![Copilot للبرمجة الثنائية باستخدام الذكاء الاصطناعي](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot لـ C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![مغامرة Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## التنقل في الدورة

**🚀 مستعد لبدء التعلّم?**

**المبتدئون**: ابدأ بـ [الفصل 1: الأساسيات والبدء السريع](#-chapter-1-foundation--quick-start)  
**مطورو الذكاء الاصطناعي**: انتقل إلى [الفصل 2: التطوير المعتمد على الذكاء الاصطناعي أولاً](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**المطورون ذوو الخبرة**: ابدأ بـ [الفصل 3: التهيئة والمصادقة](#️-chapter-3-configuration--authentication)

**الخطوات التالية**: [ابدأ الفصل 1 - أساسيات AZD](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->