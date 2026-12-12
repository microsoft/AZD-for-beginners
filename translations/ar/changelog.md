# سجل التغييرات - AZD للمبتدئين

## مقدمة

يوثّق سجل التغييرات هذا جميع التغييرات والتحديثات والتحسينات المهمة في مستودع AZD للمبتدئين. نتبع مبادئ الإصدارات الدلالية ونحتفظ بهذا السجل لمساعدة المستخدمين على فهم التغييرات بين الإصدارات.

## أهداف التعلّم

من خلال مراجعة سجل التغييرات هذا، ستتمكن من:
- متابعة الميزات الجديدة وإضافات المحتوى
- فهم التحسينات التي أُدخلت على الوثائق الحالية
- تتبّع إصلاحات الأخطاء والتصحيحات لضمان الدقة
- متابعة تطوّر المواد التعليمية بمرور الوقت

## نواتج التعلّم

بعد مراجعة إدخالات سجل التغييرات، ستتمكن من:
- تحديد المحتوى والموارد الجديدة المتاحة للتعلّم
- فهم الأقسام التي جرى تحديثها أو تحسينها
- تخطيط مسارك التعليمي استنادًا إلى أحدث المواد
- تقديم الملاحظات والاقتراحات للتحسينات المستقبلية

## سجل الإصدارات

### [Unreleased] - 2026-12-10

#### تحديث العيّنات والتحقق منها
- تم تسجيل إصدار azd **1.40.2**, واعتماديات التطبيقات المحلية الحالية، والفرق بين الإصدار الأساسي الحالي والحد الأدنى للإصدار المطلوب في حزمة Foundry.
- تحديث التطبيقات المحلية الأربعة والتحقق من سلوكها الموثّق المدعوم من Azure: عمليات CRUD في Flask، وبوابة/طلبات المنتجات والقياس عن بُعد المترابط، واستمرارية البيانات في SQL باستخدام الهوية المُدارة الصحيحة، والدردشة دون كلمة مرور مع سجلّ المحادثات.
- تصحيح إعدادات نموذج التجزئة بالتجزئة/الإصدار/الافتراضية لوحدة SKU وإضافة مدقّق استدلال اصطناعي قائم على Entra، مع ضمانات الاستجابة المكتملة والإجابة الدقيقة وشكل التضمينات وإعادة التوجيه والأخطاء الخاصة. تُشغّل اختبارات الانحدار الإحدى عشرة الخاصة بالتجزئة بالتجزئة دون بيانات اعتماد Azure ضمن CI للوثائق.
- إنشاء صورة ميزات حاوية التطوير Bookworm كاملة، وتصحيح مشكلات ميزة Docker وتثبيت حزم Node الاختيارية وتجهيز Azure CLI.
- تثبيت إصدارات عشرة مستودعات خارجية وتوثيق نتائج المكونات العشرين جميعها: أربع صور، وعمليتا تجميع لـ C# API وخمسة اختبارات إنشاء لوحدات Java/اكتملت؛ بينما لا تزال تسع وحدات متوقفة.

#### الوثائق والمسار التعليمي
- ربط [سجل التحقق من العيّنات](examples/VALIDATION.md) من نقاط الدخول إلى الدورة والفصول، مع إبقاء مراجعات الفصول التاريخية منفصلة عن فحوصات العيّنات المنفّذة حديثًا.
- تحديث [دليل الدراسة](resources/study-guide.md) وأدلة البدء السريع للمبتدئين لاستخدام عيّنة Flask التي تتم صيانتها بدلًا من قوالب المهام المؤرشفة.
- التمييز بين التطبيقات المحلية القابلة للتشغيل، والعناصر النائبة الخاصة بالتجزئة بالتجزئة، وعمليات إنشاء المصادر الخارجية، واستدلال النماذج، والعمل على الجاهزية للإنتاج.
- توثيق خمس خطط منفصلة للنشر الخارجي، ومدخلات اصطناعية فقط، والمصادقة دون كلمة مرور، والجهة المسؤولة عن التنظيف بوضوح.

#### القيود والخصوصية
- لا يزال توفير التجزئة بالتجزئة متعدد المناطق بالكامل متعذرًا بسبب سعة الخدمة وقيد على التوفير من جانب الخدمة. نجاح استدلال التضمينات للمخزون/لا يثبت صلاحية تطبيق التجزئة بالتجزئة بالكامل.
- واجهت خطوة ما بعد الإنشاء الافتراضية في حاوية التطوير إخفاقات TLS في PyPI العام؛ واجتاز مسار المرآة الصريح الذي يتحقق من الشهادة. لم يُختبر وقت تشغيل Docker-in-Docker ذي الامتيازات ولا بدء تشغيل Codespaces التفاعلي.
- استخدمت فحوصات الإنشاء الخارجية مصادر عامة نظيفة، مع توضيح وسائل نقل الحزم العامة البديلة صراحةً؛ ولم تُستخدم عمليات نشر سحابية خارجية أو بيانات خاصة أو مفاتيح API مخزنة أو كلمات مرور.
- لا تتضمن السجلات العامة معرّفات الحسابات أو الموارد الخاصة/أو قيم نقاط النهاية أو تفريغات البيئة أو الرموز المميزة أو مخرجات النماذج أو المتجهات. تظل المراجع المؤرشفة وإدخالات سجل التغييرات الأقدم سجلات تاريخية، وليست توصيات نشر حالية.
- اكتمل التنظيف المعتمد بصورة منفصلة للتجزئة بالتجزئة، مع التحقق صراحةً من غياب مجموعة الموارد. ولا تزال مجموعة Foundry المخصصة للدردشة موجودة ومحفوظة؛ أما المجموعات المؤقتة الأصلية ومجموعة الرجوع الاحتياطية غير المستخدمة فغير موجودة. لم يُعَد تقديم أي طلب حذف، ولم يُجرَ حذف لموارد غير ذات صلة أو تطهير للحذف المؤجل.

### [v3.25.0] - 2026-11-09

#### أصبح ملحق Microsoft Foundry 1.0 متاحًا للجميع الآن

أصبحت الحزمة `microsoft.foundry` 1.0 **متاحة وعمومًا**, وفقًا لما أُعلن في [5 نوفمبر 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). تُعلّم الدورة الآن سير عمل إصدار GA المطلق، لا إصدارًا مرتقبًا. ابدأ باستخدام AZD **1.37.0 أو إصدار أحدث** و `azd ext install microsoft.foundry`.

#### متاح في تحديث الدورة هذا
- تعتمد الإرشادات الإنجليزية حزمة GA مسارًا افتراضيًا للتثبيت، وتشرح ملحقاتها الأساسية السبعة ذات الإصدارات المستقلة.
- يتناول [دليلًا إرشاديًا للوكيل المستضاف](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) عيّنة واجهة Responses API لإطار عمل Python Agent Framework من المصدر الأساسي، وإصدار uv الحالي، وPython 3.13 أو أحدث، واختيار مشروع جديد/أو حالي، وإعادة استخدام النموذج، ومراجعته `azure.yaml`.
- يغطي سير العمل من البيئة المحلية إلى السحابة اختبار Agent Inspector، وتكاليف استدعاءات النماذج المدعومة من Azure، وإنشاء التعليمات البرمجية عن بُعد، واستدعاء التطبيق المنشور، والتتبّع السحابي، ومعاينة النشر، والسجلات، والتشخيص.
- تغطي إرشادات التقييم المنفصلة إنشاء مجموعات البيانات ومراجعتها/والروبركات، وإعداد تقييم مُسمّى، وتسجيل الأصول، وفحص النتائج. تظل تعليمات التقييم/والتحسين الأقدم سجلًا لعملية الترحيل، وليست خط الأساس للإصدار الحالي.
- يتضمن دليل Foundry CI/وCD تثبيت الامتداد على مشغّل التنفيذ، والنشر المصادق عليه، والوصول إلى أصول التقييم،/وبوابة جودة صريحة.
- تميز إرشادات التنظيف بين مشاريع Foundry المنشأة حديثًا والمعاد استخدامها. ويربط التدريب العملي بتمرين GA منفصل دون استبدال اختباراته الخاصة بالعيّنة.
- تعكس قائمة التنقل في الدورة وأهداف التعلّم ومتطلبات الإعداد المسبقة والملخص السريع والأسئلة الشائعة ودليل الدراسة سير عمل GA. ولا تُحرر الترجمات المُنشأة يدويًا.

#### نطاق المراجعة
- استنادًا إلى إعلان GA وإرشادات Microsoft Learn المرتبطة وإعدادات العيّنة الأساسية. لم يُجرَ توفير مباشر لموارد Azure أو نشر أو استدعاء نموذج أو تقييم.
- لا يعني بلوغ الحزمة GA بلوغ كل ميزة اختيارية أو امتداد مستقل أو SDK لهذه المرحلة، ولا يشهد بأن الأمثلة جاهزة للإنتاج.

### [v3.24.0]- 2026-11-04

#### تم الإصلاح
- إصلاح التنقل في الدورة الإنجليزية ومسارات الصفحات المنقولة والارتساءات المفقودة والمراجع الخارجية القديمة، بما في ذلك رابط الفصل 2 إلى دليل الذكاء الاصطناعي للإنتاج.
- مراجعة الإرشادات الحالية مقارنةً بإصدارات AZD 1.37.2 وagents 1.0.0-beta.23 وevaluations 1.0.0-beta.2 المنشورة. توثيق الترحيل المنفصل لسير عمل `azd ai eval` وإعدادات التحسين.
- تصحيح أعلام CLI غير المدعومة وحدود المصادقة وإرشادات الأسرار في متغيرات البيئة بنص واضح/وتحديثات البنية التحتية وإعداد النموذج وأمثلة الاسترداد ذات الإجراءات المدمرة.
- تحديث التدريب العملي ليتوافق مع عيّنة AI Agents الحالية، بما يشمل الخطافات الفعلية ومدخلات الإعداد واختبارات التقييم ونقاط بدء اختبار الفريق الأحمر وقابلية الملاحظة.
- تصحيح الادعاءات المتعلقة بتنفيذ الأمثلة وإصلاح مشكلات إعداد التطبيقات/والبنية التحتية/المرتبطة بها. وتمييز مواد بنية التجزئة بالتجزئة صراحةً عن التطبيق العامل بالكامل.
- استعادة مصفوفة لغات CodeQL، واختيار Node.js 24 المدعوم لحاوية التطوير، وجعل مدقّقات الإعداد تُبلغ عن إخفاق أوامر التحقق من الإصدارات.

#### إضافة
- مدقّق ارتساءات الروابط غير المتصل بالإنترنت والمخصص للإنجليزية/واختبارات الانحدار وسير عمل للوثائق ينشئ أيضًا التدريب العملي في الوضع الصارم. تُستثنى الترجمات المُنشأة والصور المترجمة.

#### نطاق التحقق
- لا تثبت فحوصات المصدر والبنية النحوية والإعداد والسلوك المحلي وروابط الشبكة إمكانية النشر الفعلي على Azure أو توفر الحصة أو RBAC أو توافر النماذج إقليميًا أو الفوترة أو الامتثال الأمني أو الجاهزية للإنتاج.
- الإدخالات الأقدم أدناه سجلات تاريخية، وليست تعليمات حالية للأوامر أو الإصدارات.

### [v3.23.0] - 2026-07-13

#### تحديث AZD 1.27.1: تحديث صلاحية الإصدارات
**يعيد هذا الإصدار التحقق من الدورة مقارنةً بـ `azd` `1.27.1` (أحدث إصدار مستقر في يوليو 2026) وامتداد وكلاء الذكاء الاصطناعي للمعاينة الحالي `azure.ai.agents` `1.0.0-beta.5`، ويحدّث جميع لافتات «تم التحقق مقارنةً بـ» بعد إصدارات 1.26.0 و1.27.0 و1.27.1.**

#### التغييرات
- **✅ تحديث خط أساس التحقق** من `azd 1.25.6` (يونيو 2026) إلى `azd 1.27.1` (يوليو 2026) في الملف التمهيدي الجذري وجميع الملفات التمهيدية للفصول ودرس حاوية التطوير في الفصل 1 (بما في ذلك أمثلة الإصدارات المثبتة)، ودرس القوالب المخصصة في الفصل 4، ودرس الوكلاء المتعددين في الفصل 5، ووثائق التدريب العملي
- **🤖 تحديث خط أساس الفصل 2** من `azd 1.23.12` (مارس 2026) إلى `azd 1.27.1` في `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`، وتحديث تواريخ ملاحظات التحقق إلى 2026-07-13 `microsoft-foundry-integration.md`؛
- **🧩 ترقية امتداد وكلاء الذكاء الاصطناعي** من `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` إلى الإصدار الحالي `1.0.0-beta.5` في الملف التمهيدي للفصل 2 و `agents.md`
- **🧪 مثال التحقق من التدريب العملي** (`azd version` للمخرجات) وتحديثها إلى `1.27.1`

#### ملاحظات حول إصدارات azd ذات الصلة (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** دعم Go لـ Azure Functions على Flex Consumption، `azd config sub-filter` وعوامل تصفية الاشتراكات لكل مستأجر، وحزم الامتدادات المستقلة (`azd x pack --bundle`)، و `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** نمذجة مشاريع Azure AI Foundry/والوكلاء مباشرةً في `azure.yaml` (دون Bicep/ودون Terraform أثناء التهيئة)، ودعم نشر الحاويات لـ App Service (`host: appservice` + `language: docker`)، و `-s/--source` مباشرةً لـ `azd extension` والأوامر، و `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` علامة لـ `azd extension install`واستبعاد النماذج المتوقفة من الكتالوج/ومطالبات الحصة افتراضيًا، إلى جانب عدة إصلاحات للأخطاء

#### الملفات التي تم تحديثها
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md`
- `docs/chapter-01-foundation/dev-containers.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/custom-templates.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

### [v3.22.0] - 2026-06-16

#### سدّ الثغرات للمبتدئين #2: تأليف القوالب وحاويات التطوير وPulumi وAzure DevOps وكيانات الخدمة وغيرها
**يسد هذا الإصدار الثغرات المتوسطة المتبقية التي كشف عنها تحليل azd-coverage: كيفية تأليف قالبك الخاص ونشره، وإنشاء بيئات حاويات تطوير/وCodespaces قابلة لإعادة الإنتاج، ومزوّد بنية تحتية لـ Pulumi، ودليل إرشادي لـ CI/وCD على Azure DevOps، والمصادقة باستخدام كيان خدمة، وإرشادات اختيار المضيف (وAKS/وSpring Apps), `azd restore`/`azd package` وشروحات معالجة أخطاء الخطافات، وممارسات البيئات/المشتركة للفِرق.**

#### المضاف
- **🧱 درس جديد في الفصل 4** `docs/chapter-04-infrastructure/custom-templates.md` — تأليف قالب azd الخاص بك: البنية المطلوبة (`azure.yaml`, `infra/`, `src/`)، و `metadata.template` الحقل، ومعلمة البنية التحتية باستخدام `uniqueString()` رمز المورد و `azd-env-name` الوسم، والاختبار محليًا باستخدام `azd init --template <local-path>`، والنشر على GitHub، والتقديم إلى معرض Awesome AZD
- **📦 درس جديد في الفصل 1** `docs/chapter-01-foundation/dev-containers.md` — بيئات azd قابلة لإعادة الإنتاج باستخدام حاويات التطوير وGitHub Codespaces: الحد الأدنى من `.devcontainer/devcontainer.json` باستخدام الميزة الرسمية `ghcr.io/azure/azure-dev/azd` وميزات خاصة بكل لغة، و `docker-in-docker` لمضيفي الحاويات، و `azd auth login --use-device-code` لتسجيل الدخول عن بُعد
- **🧩 Pulumi مع azd** قسم في `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`وتخطيط مجلدات Pulumi، وربط الحزم ببيئات azd، والمخرجات المطلوبة/ووضع الوسم، وسير العمل المطابق `azd up` / `azd down` لـ
- **🎯 إرشادات اختيار المضيف** في `docs/chapter-04-infrastructure/provisioning.md` — مقارنة سهلة للمبتدئين بين `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`و `springapp`، مع إرشادات حول اختيار AKS أو Azure Spring Apps
- **🛠️ دليل CI على Azure DevOps/وCD** في `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`واتصال الخدمة باستخدام اتحاد هوية أحمال العمل (OIDC)، وملف `azure-dev.yml`المُنشأ، وإعداد مجموعة المتغيرات
- **🔑 كيانات الخدمة (النمط 4)** أُضيف إلى `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`والمصادقة غير التفاعلية `azd auth login` باستخدام سر العميل مقابل بيانات اعتماد اتحادية/لـ OIDC، ومتى تُستخدم، والتخزين الآمن لبيانات الاعتماد
- **🪝 معالجة أخطاء الخطافات** قسم فرعي في `docs/chapter-04-infrastructure/deployment-guide.md` — رموز الخروج و `set -e`, `continueOnError`واختبار الخطافات بمعزل باستخدام `azd hooks run`وأصداف خاصة بنظام التشغيل، و `--debug`
- **👥 الفِرق / البيئات المشتركة** قسم في `docs/chapter-03-configuration/configuration.md` — ما الذي يوجد في `.azure/`وما الذي يجب تجاهله في gitignore، وبيئات كل مطوّر على حدة، و `azd env list`/`select`وتوفير قيم البيئة في CI/وCD
- **🧰 `azd restore` ووسّع `azd package`** الشروحات في `resources/cheat-sheet.md` — استعادة التبعيات وإنشاء عنصر قابل للنشر دون نشره

#### تغييرات
- **🧭 جدول دروس الفصل 4** تم تحديثه ليشمل الدرس الجديد «إنشاء القالب الخاص بك» (الدرس 3)
- **🧭 جدول دروس الفصل 1** تم تحديثه ليشمل الدرس الجديد «حاويات التطوير وCodespaces» (الدرس 5)؛ وربط تذييلات التنقل بين `bring-your-own-app.md` و `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### سد فجوات دليل المبتدئين: درس عملي متعدد الوكلاء، و«أحضر تطبيقك الخاص»، وTerraform، وجولة إرشادية حول CI/CD
**يسد هذا الإصدار أكبر الثغرات في دليل متكامل للمبتدئين بإضافة درسين عمليين جديدين (جولة إرشادية متعددة الوكلاء قابلة للنشر، وإضافة azd إلى تطبيق موجود)، ومقدمة سهلة للمبتدئين حول hooks، وقسم عن Terraform مع azd، وجولة إرشادية خطوة بخطوة لمسار GitHub Actions، وشرح للإضافات التجريبية الجديدة، وقائمة تحقق صريحة للتأكد من نجاح النشر.**

#### أُضيف
- **🤝 درس جديد في الفصل 5** `docs/chapter-05-multi-agent/multi-agent-basics.md` — جولة عملية بالكامل وقابلة للنشر لوكيلين (المنسق + المتخصصون) باستخدام قالب حقيقي (`contoso-creative-writer`)، وتغطي متى تستخدم تعدد الوكلاء، و `azd up` سير العمل، وفهم الموارد المنشورة، والتتبع بين الوكلاء، والتخصيص، والتنظيف
- **📦 درس جديد في الفصل 1** `docs/chapter-01-foundation/bring-your-own-app.md` — كيفية إضافة azd إلى مشروع قائم باستخدام `azd init` («استخدام التعليمات البرمجية في الدليل الحالي»)، وفهم `azure.yaml` و `infra/`, `azd infra generate`، واكتشاف المضيف، والنشر باستخدام `azd up`
- **🌐 Terraform مع azd** أُضيف قسم إلى `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` الإعدادات، `.tf` بنية المجلدات، و `AZURE_*` المخرجات و `azd-env-name` وضع العلامات، و `azd up` / `azd down` سير العمل (يسد الفجوة المتمثلة في الادعاء بدعم Terraform مع عرض Bicep فقط)
- **⚙️ جولة إرشادية خطوة بخطوة لـ GitHub Actions** في `docs/chapter-08-production/production-ai-practices.md` — من مستودع GitHub إلى عمليات نشر آلية: `azd pipeline config`، وبيانات اعتماد موحدة عبر OIDC (دون أسرار مخزنة)، و `azure-dev.yml`، وإرشادات الأسرار مقابل المتغيرات
- **🪝 مقدمة للمبتدئين «جديد على hooks؟»** في `docs/chapter-04-infrastructure/deployment-guide.md` — ما هو hook، وجدول بمراحل hooks، وأول hook بسيط، وتشغيل hooks يدويًا باستخدام `azd hooks run`
- **✅ "قائمة التحقق «تحقق من نجاح النشر»** أُضيفت إلى الخطوة 5 من `docs/chapter-01-foundation/first-project.md` — اختبار سريع، والتحقق من نقطة نهاية الصحة، ومعايير نجاح صريحة
- **🧩 شرح للإضافات التجريبية الجديدة** `azure.ai.skills` و `azure.ai.connections` (ماهيتها ومتى ينبغي استخدامها) في `docs/chapter-08-production/production-ai-practices.md`

#### تغييرات
- **🧭 جدول دروس الفصل 5** صُحح: `multi-agent-basics.md` أصبح الآن الدرس 1 (الدرس العملي الوحيد بالكامل)، مع توضيح صريح بأن الدرس 2 موجود في الفصل 6، وأن سيناريو Retail مخطط معماري وليس قالبًا يُنشأ بأمر واحد
- **🧭 جدول دروس الفصل 1** يتضمن الآن درس «أحضر تطبيقك الخاص» الجديد (الدرس 4)
- **🔗 تذييلات التنقل** تم تحديثها: `first-project.md` يشير الآن إلى الأمام إلى `bring-your-own-app.md`

#### تم الإصلاح
- **🧱 سُدّت فجوة Terraform «المذكور لكنه غير موجود»** — كانت الدورة تشير سابقًا إلى دعم Terraform دون عرضه
- **🔀 صُححت الروابط المتقاطعة المضللة في الفصل 5** التي أوحت بوجود تنفيذ كامل متعدد الوكلاء بينما لم يكن المتاح سوى مخطط معماري

#### الملفات التي تم تحديثها
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(جديد)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(جديد)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### تحديث AZD 1.25.6، وأوامر دورة حياة الوكيل الكاملة، وإعادة تسمية Aspire
**يعيد هذا الإصدار التحقق من توافق الدورة مع `azd` `1.25.6` (يونيو 2026) و `azure.ai.agents` `0.1.40-preview` الإضافة، ويوسّع إرشادات الذكاء الاصطناعي من «إنشاء هيكل لوكيل» إلى دورة حياة الوكيل الكاملة (اختبار ← تقييم ← تحسين ← فحص ← حذف)، ويبرز `azure.ai.skills` و `azure.ai.connections` الإضافات التجريبية، ويشير إلى تغيير الاسم التجاري للمنتج من «.NET Aspire» إلى «Aspire».**

#### أُضيف
- **🔁 تغطية دورة حياة الوكيل كاملة** للمبتدئين ومهندسي الذكاء الاصطناعي عبر المستندات:
  - `docs/chapter-01-foundation/azd-basics.md` — جدول دورة الحياة (إنشاء الهيكل ← الاختبار ← القياس ← التحسين ← الفحص ← التنظيف) أُضيف إلى قسم Extensions and AI Commands
  - `docs/chapter-08-production/production-ai-practices.md` — قسم جديد «إدارة دورة حياة الوكيل» يتناول `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`، و `delete --force`
  - `resources/cheat-sheet.md` — توسيع أوامر AI Agent لتشمل `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`، و `delete --force`
- **🧩 إضافات تجريبية جديدة** موثقة: `azure.ai.skills` (مهارات وكلاء قابلة لإعادة الاستخدام) و `azure.ai.connections` (اتصالات Foundry) أُضيفت إلى جدول الإضافات وورقة الغش
- **⏱️ إرشادات توقيت الاستجابة** — `azd ai agent invoke` تشير الأمثلة الآن إلى أنها تطبع زمن الاستجابة الإجمالي والوقت حتى أول بايت
- **📌 شريط الإصدار** في ملف README الجذر، لتوجيه المتعلمين إلى `azd version` و `azd upgrade`

#### تغييرات
- **✅ تم تحديث خط الأساس للتحقق** من `azd 1.23.12` (مارس 2026) إلى `azd 1.25.6` (يونيو 2026) في ملفات README لجميع الفصول ووثائق ورشة العمل
- **🤖 ملاحظة الإضافات في الفصل 2** تم تحديثها من `azure.ai.agents` `0.1.18-preview` إلى `0.1.40-preview`
- **🧪 مثال التحقق من ورشة العمل** (`azd version` المخرجات) تم تحديثها إلى `1.25.6`
- **🧭 README «ما الجديد في azd اليوم»"** تم تحديثه لإبراز دورة حياة الوكيل من البداية إلى النهاية، وإضافات الذكاء الاصطناعي الجديدة، والتحسينات الأخيرة لتسهيل الاستخدام (`azd init` قابلية التكرار، `azd auth login` ومسح الرمز المميز القديم، `azd tool` ومطالبة التشغيل الأول)
- **📖 ملف agents.md في الفصل 2 (الخيار 4)** يوجّه المتعلمين الآن إلى أوامر دورة الحياة بعد النشر بدلًا من التوقف عند `azd up`

#### تم الإصلاح
- **🏷️ تسمية المنتج** — أُضيفت ملاحظة حول تغيير اسم Aspire التجاري (أصبح «.NET Aspire» الآن «Aspire» ببساطة)؛ ولم يتغير دعم azd لـ Aspire
- **🔎 التحقق من الإصدار المباشر** تم التأكد منه مقابل موجز إصدارات Azure Developer CLI: إصدار CLI المستقر `1.25.6` (2026-06-12) و `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### الملفات التي تم تحديثها
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `resources/cheat-sheet.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

---

### [v3.19.1] - 2026-03-27

#### توضيح تهيئة المبتدئين، والتحقق من الإعداد، والتنقية النهائية لأوامر AZD
**يستكمل هذا الإصدار جولة التحقق من AZD 1.23 بمراجعة توثيقية تركّز على المبتدئين: فهو يوضح إرشادات المصادقة التي تضع AZD في المقام الأول، ويضيف نصوصًا للتحقق من الإعداد المحلي، ويتأكد من الأوامر الأساسية بمقارنتها مع AZD CLI المباشر، ويحذف آخر الإشارات إلى أوامر قديمة في المصدر الإنجليزي خارج سجل التغييرات.**

#### أُضيف
- **🧪 نصوص للتحقق من إعداد المبتدئين** باستخدام `validate-setup.ps1` و `validate-setup.sh` كي يتمكن المتعلمون من التأكد من توفر الأدوات المطلوبة قبل بدء الفصل 1
- **✅ خطوات التحقق من الإعداد مقدمًا** في ملف README الجذر وملف README للفصل 1، حتى يُكتشف غياب المتطلبات الأساسية قبل `azd up`

#### تغييرات
- **🔐 إرشادات المصادقة للمبتدئين** تعتمد الآن باستمرار على `azd auth login` بوصفه المسار الأساسي لسير عمل AZD، مع توضيح أن `az login` اختياري ما لم تُستخدم أوامر Azure CLI مباشرةً
- **📚 مسار تهيئة الفصل 1** يوجّه المتعلمين الآن إلى التحقق من إعدادهم المحلي قبل خطوات التثبيت والمصادقة والنشر الأول
- **🛠️ رسائل أداة التحقق** تفصل الآن بوضوح بين المتطلبات الإلزامية وتحذيرات Azure CLI الاختيارية للمسار المخصص للمبتدئين الذي يستخدم AZD فقط
- **📖 مستندات الإعداد واستكشاف الأخطاء وإصلاحها والأمثلة** تميّز الآن بين مصادقة AZD المطلوبة وتسجيل الدخول الاختياري إلى Azure CLI، حيث كان كلاهما يُعرض سابقًا دون سياق

#### تم الإصلاح
- **📋 الإشارات المتبقية إلى أوامر المصدر الإنجليزي** تم تحديثها لتستخدم صيغ AZD الحالية، بما فيها `azd config show` في ورقة الغش و `azd monitor --overview` عندما تكون الإرشادات المقصودة هي نظرة عامة على Azure Portal
- **🧭 الادعاءات الموجهة للمبتدئين في الفصل 1** تم تخفيفها لتجنب المبالغة في ضمان عدم وقوع أخطاء أو إمكانية التراجع في جميع القوالب وموارد Azure
- **🔎 التحقق المباشر من CLI** أكد دعمًا حاليًا لـ `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`و `azd down --force --purge`

#### الملفات التي تم تحديثها
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `examples/container-app/README.md`
- `examples/database-app/README.md`
- `resources/cheat-sheet.md`
- `validate-setup.ps1`
- `validate-setup.sh`

---

### [v3.19.0] - 2026-03-26

#### التحقق من AZD 1.23.12، وتوسيع بيئة ورشة العمل، وتحديث نماذج الذكاء الاصطناعي
**ينفّذ هذا الإصدار مراجعة للتحقق من التوثيق بمقارنته مع `azd` `1.23.12`، ويحدّث أمثلة أوامر AZD القديمة، وينقّح إرشادات نماذج الذكاء الاصطناعي لتتوافق مع الإعدادات الافتراضية الحالية، ويوسّع تعليمات ورشة العمل لتدعم حاويات التطوير والنسخ المحلية إلى جانب GitHub Codespaces.**

#### أُضيف
- **✅ ملاحظات التحقق في الفصول الأساسية ووثائق ورشة العمل** لتوضيح خط الأساس المختبَر لـ AZD للمتعلمين الذين يستخدمون إصدارات CLI أحدث أو أقدم
- **⏱️ إرشادات مهلة النشر** لنشر تطبيقات الذكاء الاصطناعي طويلة الأمد باستخدام `azd deploy --timeout 1800`
- **🔎 خطوات فحص الإضافات** باستخدام `azd extension show azure.ai.agents` في مستندات سير عمل الذكاء الاصطناعي
- **🌐 إرشادات أوسع لبيئات ورشة العمل** تغطي GitHub Codespaces وحاويات التطوير والنسخ المحلية باستخدام MkDocs

#### تغييرات
- **📚 ملفات README التمهيدية للفصول** تشير الآن باستمرار إلى التحقق باستخدام `azd 1.23.12` في أقسام الأساسيات والإعداد والبنية التحتية وتعدد الوكلاء وما قبل النشر واستكشاف الأخطاء وإصلاحها والإنتاج
- **🛠️ الإشارات إلى أوامر AZD** تم تحديثها إلى الصيغ الحالية في جميع المستندات:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` أو `azd env get-value(s)` بحسب السياق
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` عندما تكون المقصودة نظرة عامة على Application Insights
- **🧪 أمثلة توفير الموارد للمعاينة** تم تبسيطها لتستخدم الصيغ المدعومة حاليًا، مثل `azd provision --preview` و `azd provision --preview -e production`
- **🧭 مسار ورشة العمل** تم تحديثه ليتمكن المتعلمون من إنجاز المختبرات في Codespaces أو حاوية تطوير أو نسخة محلية، بدلًا من افتراض استخدام Codespaces فقط
- **🔐 إرشادات المصادقة** تفضّل الآن `azd auth login` لسير عمل AZD، مع اعتبار `az login` اختياريًا عند استخدام أوامر Azure CLI مباشرةً

#### تم الإصلاح
- **🪟 أوامر التثبيت على Windows** وُحّدت لتتبع حالة الأحرف الحالية لحزمة `winget` في دليل التثبيت
- **🐧 إرشادات التثبيت على Linux** صُححت لتجنب تعليمات مديري الحزم الخاصة بتوزيعات غير المدعومة، وللإشارة بدلًا من ذلك إلى ملفات الإصدار عند الاقتضاء `azd` مدير الحزم
- **📦 أمثلة نماذج الذكاء الاصطناعي** حُدّثت انطلاقًا من الإعدادات الافتراضية القديمة مثل `gpt-35-turbo` و `text-embedding-ada-002` إلى أمثلة حالية مثل `gpt-4.1-mini`, `gpt-4.1`، و `text-embedding-3-large`
- **📋 مقتطفات النشر والتشخيص** صُححت لاستخدام أوامر البيئة والحالة الحالية في السجلات والبرامج النصية وخطوات استكشاف الأخطاء وإصلاحها
- **⚙إرشادات GitHub Actions** حُدّثت من `Azure/setup-azd@v1.0.0` إلى `Azure/setup-azd@v2`
- **🤖 إرشادات الموافقة على/MCP/Copilot** حُدّثت من `azd mcp consent` إلى `azd copilot consent list`

#### تحسينات
- **🧠 إرشادات فصل الذكاء الاصطناعي** تشرح الآن بشكل أفضل السلوك الحساس للمعاينة `azd ai` وتسجيل الدخول الخاص بكل مستأجر، والاستخدام الحالي للامتدادات، والتوصيات المحدّثة لنشر النماذج
- **🧪 تعليمات ورش العمل** تستخدم الآن أمثلة إصدارات أكثر واقعية وصياغة أوضح لإعداد البيئة في المختبرات العملية
- **📈 مستندات الإنتاج واستكشاف الأخطاء وإصلاحها** تتوافق الآن بشكل أفضل مع أمثلة المراقبة الحالية والنموذج الاحتياطي وشرائح التكلفة

#### الملفات المحدّثة
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-03-configuration/configuration.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-06-pre-deployment/preflight-checks.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `docs/chapter-07-troubleshooting/common-issues.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `workshop/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/1-Select-AI-Template.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`
- `workshop/docs/instructions/3-Deconstruct-AI-Template.md`
- `workshop/docs/instructions/5-Customize-AI-Template.md`

---

### [v3.18.0] - 2026-03-16

#### أوامر AZD AI CLI، والتحقق من المحتوى، وتوسيع القوالب
**يضيف هذا الإصدار `azd ai`, `azd extension`، و `azd mcp` تغطية للأوامر عبر جميع الفصول المتعلقة بالذكاء الاصطناعي، ويصلح الروابط المعطلة والتعليمات البرمجية المتقادمة في agents.md، ويحدّث الملخص المرجعي، ويعيد صياغة قسم القوالب المثالّية مع أوصاف تم التحقق منها وقوالب Azure AI AZD جديدة.**

#### إضافات
- **🤖 تغطية AZD AI CLI** عبر 7 ملفات (وكانت موجودة سابقًا في الفصل 8 فقط):
  - `docs/chapter-01-foundation/azd-basics.md` — قسم جديد بعنوان "الامتدادات وأوامر الذكاء الاصطناعي" يقدّم `azd extension`, `azd ai agent init`، و `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — الخيار 4: `azd ai agent init` مع جدول مقارنة (نهج القالب مقابل البيان)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — القسمان الفرعيان "امتدادات AZD لـ Foundry" و"النشر المعتمد على الوكلاء أولًا"
  - `docs/chapter-05-multi-agent/README.md` — يعرض قسم البدء السريع الآن مساري النشر، المعتمد على القالب والمعتمد على البيان
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — يتضمن قسم النشر الآن `azd ai agent init` خيارًا
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — قسم فرعي بعنوان "أوامر امتداد AZD للتشخيص"
  - `resources/cheat-sheet.md` — قسم جديد بعنوان "أوامر الذكاء الاصطناعي والامتدادات" مع `azd extension`, `azd ai agent init`, `azd mcp`، و `azd infra generate`
- **📦 قوالب أمثلة AZD AI جديدة** في `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — دردشة RAG بـ .NET مع Blazor WebAssembly وSemantic Kernel ودعم الدردشة الصوتية
  - **azure-search-openai-demo-java** — دردشة RAG بـ Java باستخدام Langchain4J مع ACA/خيارات النشر على AKS
  - **contoso-creative-writer** — تطبيق للكتابة الإبداعية متعدد الوكلاء باستخدام Azure AI Agent Service وBing Grounding وPrompty
  - **serverless-chat-langchainjs** — RAG بلا خوادم باستخدام Azure Functions وLangChain.js وCosmos DB، مع دعم التطوير المحلي عبر Ollama
  - **chat-with-your-data-solution-accelerator** — مسرّع RAG للمؤسسات مع بوابة إدارة وتكامل Teams وPostgreSQL/خيارات Cosmos DB
  - **azure-ai-travel-agents** — تطبيق مرجعي لتنسيق MCP متعدد الوكلاء، بخوادم مكتوبة بـ .NET وPython وJava وTypeScript
  - **azd-ai-starter** — قالب Bicep ابتدائي بحد أدنى للبنية الأساسية لـ Azure AI
  - **🔗 رابط معرض Awesome AZD AI** — إشارة إلى [معرض awesome-azd AI](https://azure.github.io/awesome-azd/?tags=ai) (أكثر من 80 قالبًا)

#### إصلاحات
- **🔗 التنقل في agents.md**: روابط السابق/والتالي تطابق الآن ترتيب دروس README للفصل 2 (تكامل Microsoft Foundry ← الوكلاء ← نشر نماذج الذكاء الاصطناعي)
- **🔗 الروابط المعطلة في agents.md**: `production-ai-practices.md` صُححت إلى `../chapter-08-production/production-ai-practices.md` (3 مواضع)
- **📦 التعليمات البرمجية المتقادمة في agents.md**: استُبدلت `opencensus` بـ `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 واجهة API غير الصالحة في agents.md**: نُقلت `max_tokens` من `create_agent()` إلى `create_run()` باعتبارها `max_completion_tokens`
- **🔢 حساب الرموز في agents.md**: استُبدل التقدير التقريبي `len//4` بـ `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: صُححت الخدمات من «Cognitive Search + App Service» إلى «Azure AI Search + Azure Container Apps» (تغيّر المضيف الافتراضي في أكتوبر 2024)
- **contoso-chat**: حُدّث الوصف ليشير إلى Azure AI Foundry وPrompty، بما يطابق العنوان الفعلي للمستودع ومجموعة تقنياته

#### إزالة
- **ai-document-processing**: أُزيلت الإشارة إلى قالب غير فعال (المستودع غير متاح للعامة كقالب AZD)

#### تحسينات
- **📝 تمارين agents.md**: يعرض التمرين 1 الآن المخرجات المتوقعة و `azd monitor` الخطوة؛ ويتضمن التمرين 2 الشيفرة الكاملة لتسجيل `FunctionTool` ؛ ويستبدل التمرين 3 الإرشادات المبهمة بأوامر `prepdocs.py` محددة
- **📚 موارد agents.md**: حُدّثت روابط التوثيق إلى مستندات Azure AI Agent Service الحالية ودليل البدء السريع
- **📋 جدول الخطوات التالية في agents.md**: أُضيف رابط مختبر ورشة الذكاء الاصطناعي لتغطية الفصل بالكامل

#### الملفات المحدّثة
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### تحسين التنقل في الدورة
**يحسّن هذا الإصدار التنقل بين فصول README.md باستخدام تنسيق جدول محسّن.**

#### تغييرات
- **جدول خريطة الدورة**: حُسّن بإضافة روابط مباشرة إلى الدروس وتقديرات المدة وتقييمات مستوى التعقيد
- **تنظيف المجلدات**: أُزيلت المجلدات القديمة الزائدة (النشر/، والبدء/، وما قبل النشر/، واستكشاف الأخطاء وإصلاحها/)
- **التحقق من الروابط**: تم التحقق من جميع الروابط الداخلية البالغ عددها 21+ في جدول خريطة الدورة

### [v3.16.0] - 2026-02-05

#### تحديثات أسماء المنتجات
**يحدّث هذا الإصدار الإشارات إلى المنتجات لتتوافق مع العلامة التجارية الحالية لـ Microsoft.**

#### تغييرات
- **Microsoft Foundry ← Microsoft Foundry**: حُدّثت جميع الإشارات في الملفات غير المترجمة
- **Azure AI Agent Service ← Foundry Agents**: حُدّث اسم الخدمة ليعكس العلامة التجارية الحالية

#### الملفات المحدّثة
- `README.md` - الصفحة الرئيسية للدورة
- `changelog.md` - سجل الإصدارات
- `course-outline.md` - بنية الدورة
- `docs/chapter-02-ai-development/agents.md` - دليل وكلاء الذكاء الاصطناعي
- `examples/README.md` - توثيق الأمثلة
- `workshop/README.md` - الصفحة الرئيسية لورشة العمل
- `workshop/docs/index.md` - فهرس ورشة العمل
- `workshop/docs/instructions/*.md` - جميع ملفات إرشادات ورشة العمل

---

### [v3.15.0] - 2026-02-05

#### إعادة هيكلة رئيسية للمستودع: أسماء مجلدات معتمدة على الفصول
**يعيد هذا الإصدار هيكلة التوثيق ضمن مجلدات مخصصة للفصول لتسهيل التنقل.**

#### إعادة تسمية المجلدات
استُبدلت المجلدات القديمة بمجلدات مرقّمة حسب الفصول:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- أُضيف جديد: `docs/chapter-05-multi-agent/`

#### نقل الملفات
| الملف | من | إلى |
|------|------|---|
| azd-basics.md | getting-started/ | chapter-01-foundation/ |
| installation.md | getting-started/ | chapter-01-foundation/ |
| first-project.md | getting-started/ | chapter-01-foundation/ |
| configuration.md | getting-started/ | chapter-03-configuration/ |
| authsecurity.md | getting-started/ | chapter-03-configuration/ |
| microsoft-foundry-integration.md | microsoft-foundry/ | chapter-02-ai-development/ |
| agents.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-model-deployment.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-workshop-lab.md | microsoft-foundry/ | chapter-02-ai-development/ |
| production-ai-practices.md | microsoft-foundry/ | chapter-08-production/ |
| deployment-guide.md | deployment/ | chapter-04-infrastructure/ |
| provisioning.md | deployment/ | chapter-04-infrastructure/ |
| جميع ملفات ما قبل النشر | pre-deployment/ | chapter-06-pre-deployment/ |
| جميع ملفات استكشاف الأخطاء وإصلاحها | troubleshooting/ | chapter-07-troubleshooting/ |

#### إضافات
- **📚 ملفات README للفصول**: أُنشئ ملف README.md في كل مجلد فصل ويتضمن:
  - أهداف التعلم والمدة
  - جدول الدروس مع الأوصاف
  - أوامر البدء السريع
  - التنقل إلى الفصول الأخرى

#### تغييرات
- **🔗 تحديث جميع الروابط الداخلية**: حُدّثت أكثر من 78 مسارًا عبر جميع ملفات التوثيق
- **🗺ملف README.md الرئيسي**: حُدّثت خريطة الدورة لتتضمن بنية الفصول الجديدة
- **📝 الأمثلة/README.md**: حُدّثت الإحالات المتبادلة إلى مجلدات الفصول

#### إزالة
- بنية المجلدات القديمة (getting-started/، وmicrosoft-foundry/، وdeployment/، وpre-deployment/، وtroubleshooting/، وai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### إعادة هيكلة المستودع: التنقل بين الفصول
**أضاف هذا الإصدار ملفات README للتنقل بين الفصول (استُبدل بالإصدار v3.15.0).**

---

### [v3.13.0] - 2026-02-05

#### دليل جديد لوكلاء الذكاء الاصطناعي
**يضيف هذا الإصدار دليلًا شاملًا لنشر وكلاء الذكاء الاصطناعي باستخدام Azure Developer CLI.**

#### إضافات
- **🤖 docs/microsoft-foundry/agents.md**: دليل شامل يغطي:
  - ماهية وكلاء الذكاء الاصطناعي وكيف يختلفون عن روبوتات الدردشة
  - ثلاثة قوالب للوكلاء للبدء السريع (Foundry Agents وPrompty وRAG)
  - أنماط بنية الوكلاء (وكيل واحد وRAG ووكلاء متعددون)
  - إعداد الأدوات وتخصيصها
  - المراقبة وتتبع المقاييس
  - اعتبارات التكلفة والتحسين
  - سيناريوهات شائعة لاستكشاف الأخطاء وإصلاحها
  - ثلاثة تمارين عملية مع معايير النجاح

#### بنية المحتوى
- **مقدمة**: مفاهيم الوكلاء للمبتدئين
- **البدء السريع**: نشر الوكلاء باستخدام `azd init --template get-started-with-ai-agents`
- **أنماط البنية**: مخططات مرئية لأنماط الوكلاء
- **التكوين**: إعداد الأدوات ومتغيرات البيئة
- **المراقبة**: تكامل Application Insights
- **التمارين**: تعلّم عملي تدريجي (20–45 دقيقة لكل تمرين)

---

### [v3.12.0] - 2026-02-05

#### تحديث بيئة DevContainer
**يحدّث هذا الإصدار تكوين حاوية التطوير بأدوات حديثة وإعدادات افتراضية أفضل لتجربة تعلّم AZD.**

#### تغييرات
- **🐳 الصورة الأساسية**: حُدّثت من `python:3.12-bullseye` إلى `python:3.12-bookworm` (أحدث إصدار مستقر من Debian)
- **📛 اسم الحاوية**: أُعيدت تسميتها من «Python 3» إلى «AZD للمبتدئين» لتوضيحها

#### إضافات
- **🔧 ميزات حاوية التطوير الجديدة**:
  - `azure-cli` مع تفعيل دعم Bicep
  - `node:20` (إصدار LTS لقوالب AZD)
  - `github-cli` لإدارة القوالب
  - `docker-in-docker` لنشر تطبيقات الحاويات

- **🔌 إعادة توجيه المنافذ**: منافذ مُعدة مسبقًا لأغراض التطوير الشائعة:
  - 8000 (معاينة MkDocs)
  - 3000 (تطبيقات الويب)
  - 5000 (Python Flask)
  - 8080 (واجهات API)

- **🧩 امتدادات VS Code جديدة**:
  - `ms-python.vscode-pylance` - تحسين IntelliSense لـ Python
  - `ms-azuretools.vscode-azurefunctions` - دعم Azure Functions
  - `ms-azuretools.vscode-docker` دعم Docker
  - `ms-azuretools.vscode-bicep` دعم لغة Bicep
  - `ms-azure-devtools.azure-resource-groups` إدارة موارد Azure
  - `yzhang.markdown-all-in-one` تحرير Markdown
  - `DavidAnson.vscode-markdownlint` تدقيق Markdown
  - `bierner.markdown-mermaid` دعم مخططات Mermaid
  - `redhat.vscode-yaml` دعم YAML (لـ azure.yaml)
  - `eamodio.gitlens` تصور Git
  - `mhutchie.git-graph` سجل Git

- **⚙إعدادات VS Code**: إضافة إعدادات افتراضية لمفسر Python والتنسيق عند الحفظ وإزالة المسافات البيضاء

- **📦 تحديث requirements-dev.txt**:
  - إضافة إضافة تصغير MkDocs
  - إضافة pre-commit لتحسين جودة التعليمات البرمجية
  - إضافة حزم Azure SDK (azure-identity, azure-mgmt-resource)

#### إصلاحات
- **أمر ما بعد الإنشاء**: التحقق الآن من تثبيت AZD وAzure CLI عند بدء تشغيل الحاوية

---

### [v3.11.0] - 2026-02-05

#### إعادة تصميم README لتكون ملائمة للمبتدئين
**تحسّن هذه النسخة README.md بشكل ملحوظ لتكون في متناول المبتدئين، وتضيف موارد أساسية لمطوري الذكاء الاصطناعي.**

#### إضافات
- **🆚 مقارنة Azure CLI وAZD**: شرح واضح لموعد استخدام كل أداة مع أمثلة عملية
- **🌟 روابط Awesome AZD**: روابط مباشرة إلى معرض قوالب المجتمع وموارد المساهمة:
  - [معرض Awesome AZD](https://azure.github.io/awesome-azd/) - أكثر من 200 قالب جاهز للنشر
  - [إرسال قالب](https://github.com/Azure/awesome-azd/issues) - مساهمة مجتمعية
- **🎯 دليل البدء السريع**: قسم مبسط للبدء في 3 خطوات (التثبيت → تسجيل الدخول → النشر)
- **📊 جدول التنقل حسب مستوى الخبرة**: إرشادات واضحة حول نقطة البدء حسب خبرة المطور

#### تغييرات
- **بنية README**: إعادة التنظيم لتقديم المعلومات تدريجيًا، مع عرض المعلومات الأساسية أولًا
- **قسم المقدمة**: إعادة صياغته لشرح «سحر `azd up`» للمبتدئين تمامًا
- **إزالة المحتوى المكرر**: حذف قسم استكشاف الأخطاء وإصلاحها المكرر
- **أوامر استكشاف الأخطاء وإصلاحها**: إصلاح `azd logs` مرجع لاستخدام `azd monitor --logs`

#### إصلاح
- **🔐 أوامر المصادقة**: إضافة `azd auth login` و `azd auth logout` إلى cheat-sheet.md
- **مراجع الأوامر غير الصالحة**: إزالة ما تبقى من `azd logs` من قسم استكشاف الأخطاء وإصلاحها في README

#### ملاحظات
- **النطاق**: طُبقت التغييرات على README.md الرئيسي والموارد/cheat-sheet.md
- **الجمهور المستهدف**: تستهدف التحسينات تحديدًا المطورين الجدد على AZD

---

### [v3.10.0] - 2026-02-05

#### تحديث دقة أوامر Azure Developer CLI
**تصحح هذه النسخة أوامر AZD غير الموجودة في جميع أنحاء الوثائق، وتضمن استخدام أمثلة التعليمات البرمجية لصياغة صحيحة لأوامر Azure Developer CLI.**

#### إصلاحات
- **🔧 إزالة أوامر AZD غير الموجودة**: مراجعة شاملة للأوامر غير الصالحة وتصحيحها:
  - `azd logs` (غير موجود) → استُبدل بـ `azd monitor --logs` أو بدائل Azure CLI
  - `azd service` الأوامر الفرعية (غير موجودة) → استُبدلت بـ `azd show` وAzure CLI
  - `azd infra import/export/validate` (غير موجودة) → أُزيلت أو استُبدلت ببدائل صالحة
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` العلامات (غير موجودة) → أُزيلت
  - `azd provision --what-if/--rollback` العلامات (غير موجودة) → حُدثت لاستخدام `--preview`
  - `azd config validate` (غير موجود) → استُبدل بـ `azd config list`
  - `azd info`, `azd history`, `azd metrics` (غير موجودة) → أُزيلت

- **📚 الملفات التي حُدثت لتصحيح الأوامر**:
  - `resources/cheat-sheet.md`: إصلاح شامل لمرجع الأوامر
  - `docs/deployment/deployment-guide.md`: إصلاح استراتيجيات التراجع والنشر
  - `docs/troubleshooting/debugging.md`: تصحيح أقسام تحليل السجلات
  - `docs/troubleshooting/common-issues.md`: تحديث أوامر استكشاف الأخطاء وإصلاحها
  - `docs/troubleshooting/ai-troubleshooting.md`: إصلاح قسم تصحيح أخطاء AZD
  - `docs/getting-started/azd-basics.md`: تصحيح أوامر المراقبة
  - `docs/getting-started/first-project.md`: تحديث أمثلة المراقبة وتصحيح الأخطاء
  - `docs/getting-started/installation.md`: إصلاح أمثلة المساعدة والإصدار
  - `docs/pre-deployment/application-insights.md`: تصحيح أوامر عرض السجلات
  - `docs/pre-deployment/coordination-patterns.md`: إصلاح أوامر تصحيح أخطاء الوكلاء

- **📝 تحديث مرجع الإصدار**: 
  - `docs/getting-started/installation.md`: تغيير `1.5.0` الإصدار الثابت إلى إصدار عام `1.x.x` مع رابط إلى الإصدارات

#### تغييرات
- **استراتيجيات التراجع**: تحديث الوثائق لاستخدام التراجع المستند إلى Git (لا يتضمن AZD ميزة تراجع أصلية)
- **عرض السجلات**: استبدال مراجع `azd logs` بـ `azd monitor --logs`, `azd monitor --live`وأوامر Azure CLI
- **قسم الأداء**: إزالة علامات النشر المتوازي غير الموجودة/والتزايدي، وتوفير بدائل صالحة

#### تفاصيل تقنية
- **أوامر AZD الصالحة**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **علامات azd monitor الصالحة**: `--live`, `--logs`, `--overview`
- **الميزات المُزالة**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### ملاحظات
- **التحقق**: تم التحقق من صحة الأوامر باستخدام Azure Developer CLI v1.23.x

---

### [v3.9.0] - 2026-02-05

#### استكمال ورشة العمل وتحديث جودة الوثائق
**تستكمل هذه النسخة وحدات ورشة العمل التفاعلية، وتصلح جميع روابط الوثائق المعطلة، وتحسن جودة المحتوى عمومًا لمطوري الذكاء الاصطناعي الذين يستخدمون Microsoft AZD.**

#### إضافة
- **📝 CONTRIBUTING.md**: وثيقة جديدة لإرشادات المساهمة تتضمن:
  - تعليمات واضحة للإبلاغ عن المشكلات واقتراح التغييرات
  - معايير الوثائق للمحتوى الجديد
  - إرشادات أمثلة التعليمات البرمجية واصطلاحات رسائل الإيداع
  - معلومات المشاركة المجتمعية

#### إكمال
- **🎯 وحدة ورشة العمل 7 (الختام)**: إكمال وحدة الختام بالكامل، وتتضمن:
  - ملخصًا شاملًا لإنجازات ورشة العمل
  - قسمًا للمفاهيم الأساسية المكتسبة، يشمل AZD والقوالب وMicrosoft Foundry
  - توصيات لمواصلة مسار التعلم
  - تمارين تحدي ورشة العمل مع تصنيفات الصعوبة
  - روابط ملاحظات المجتمع والدعم

- **📚 وحدة ورشة العمل 3 (التفكيك)**: تحديث أهداف التعلم لتشمل:
  - إرشادات تفعيل GitHub Copilot مع خوادم MCP
  - فهم بنية مجلد قالب AZD
  - البنية التحتية كتعليمات برمجية (Bicep) أنماط التنظيم
  - تعليمات المختبر العملي

- **🔧 وحدة ورشة العمل 6 (تفكيك الموارد)**: إكمالها مع:
  - أهداف تنظيف الموارد وإدارة التكاليف
  - `azd down` الاستخدام لإلغاء توفير البنية التحتية بأمان
  - إرشادات استعادة خدمات الحوسبة المعرفية المحذوفة مبدئيًا
  - مطالبات استكشاف إضافية لـ GitHub Copilot وAzure Portal

#### إصلاحات
- **🔗 إصلاح الروابط المعطلة**: حل أكثر من 15 رابطًا داخليًا معطلًا في الوثائق:
  - `docs/ai-foundry/ai-model-deployment.md`: إصلاح المسارات إلى microsoft-foundry-integration.md
  - `docs/troubleshooting/ai-troubleshooting.md`: تصحيح مسارات ai-model-deployment.md وproduction-ai-practices.md
  - `docs/getting-started/first-project.md`: استبدال cicd-integration.md غير الموجود بـ deployment-guide.md
  - `examples/retail-scenario.md`: إصلاح مسارات الأسئلة الشائعة ودليل استكشاف الأخطاء وإصلاحها
  - `examples/container-app/microservices/README.md`: تصحيح مسارات الصفحة الرئيسية للدورة ودليل النشر
  - `resources/faq.md` و `resources/glossary.md`: تحديث مراجع فصول الذكاء الاصطناعي
  - `course-outline.md`: إصلاح مراجع دليل المدرّب ومختبر ورشة عمل الذكاء الاصطناعي

- **📅 لافتة حالة ورشة العمل**: تحديث الحالة من «قيد الإنشاء» إلى ورشة عمل نشطة، مع تاريخ فبراير 2026

- **🔗 التنقل في ورشة العمل**: إصلاح روابط التنقل المعطلة في README.md الخاص بورشة العمل، التي كانت تشير إلى مجلد lab-1-azd-basics غير الموجود

#### تغييرات
- **عرض ورشة العمل**: إزالة تحذير «قيد الإنشاء»؛ أصبحت ورشة العمل مكتملة وجاهزة للاستخدام
- **اتساق التنقل**: ضمان احتواء جميع وحدات ورشة العمل على تنقل مناسب بين الوحدات
- **مراجع مسار التعلم**: تحديث الإحالات المرجعية بين الفصول لاستخدام مسارات microsoft-foundry الصحيحة

#### تم التحقق
- ✅ جميع ملفات Markdown الإنجليزية تتضمن روابط داخلية صالحة
- ✅ اكتملت وحدات ورشة العمل من 0 إلى 7 وتتضمن أهدافًا تعليمية
- ✅ يعمل التنقل بين الفصول والوحدات على النحو الصحيح
- ✅ المحتوى مناسب لمطوري الذكاء الاصطناعي الذين يستخدمون Microsoft AZD
- ✅ الحفاظ على لغة وهيكل ملائمين للمبتدئين في جميع أنحاء المحتوى
- ✅ يقدم CONTRIBUTING.md إرشادات واضحة للمساهمين من المجتمع

#### التنفيذ التقني
- **التحقق من الروابط**: تحقق برنامج PowerShell النصي الآلي من جميع الروابط الداخلية لملفات .md
- **مراجعة المحتوى**: مراجعة يدوية لاكتمال ورشة العمل ومدى ملاءمتها للمبتدئين
- **نظام التنقل**: تطبيق أنماط متسقة للتنقل بين الفصول والوحدات

#### ملاحظات
- **النطاق**: طُبقت التغييرات على الوثائق الإنجليزية فقط
- **الترجمات**: لم تُحدّث مجلدات الترجمة في هذه النسخة (ستتم مزامنة الترجمة الآلية لاحقًا)
- **مدة ورشة العمل**: توفر ورشة العمل المكتملة الآن من 3 إلى 4 ساعات من التعلم العملي

---

### [v3.8.0] - 2025-11-19

#### وثائق متقدمة: المراقبة والأمان وأنماط الأنظمة متعددة الوكلاء
**تضيف هذه النسخة دروسًا شاملة بمستوى A حول تكامل Application Insights وأنماط المصادقة وتنسيق عمل الوكلاء المتعددين لعمليات النشر الإنتاجية.**

#### إضافات
- **📊 درس تكامل Application Insights**: في `docs/pre-deployment/application-insights.md`:
  - نشر يركز على AZD مع توفير تلقائي
  - قوالب Bicep كاملة لـ Application Insights وLog Analytics
  - تطبيقات Python عملية مع قياس عن بُعد مخصص (أكثر من 1,200 سطر)
  - الذكاء الاصطناعي/أنماط مراقبة LLM (نماذج Microsoft Foundry: الرموز/وتتبع التكلفة)
  - 6 مخططات Mermaid (البنية، والتتبع الموزع، وتدفق القياس عن بُعد)
  - 3 تمارين عملية (التنبيهات ولوحات المعلومات ومراقبة الذكاء الاصطناعي)
  - أمثلة استعلامات Kusto واستراتيجيات تحسين التكلفة
  - بث المقاييس المباشرة وتصحيح الأخطاء في الوقت الفعلي
  - مدة تعلم من 40 إلى 50 دقيقة، مع أنماط جاهزة للإنتاج

- **🔐 درس أنماط المصادقة والأمان**: في `docs/getting-started/authsecurity.md`:
  - 3 أنماط للمصادقة (سلاسل الاتصال وKey Vault والهوية المُدارة)
  - قوالب Bicep كاملة للبنية التحتية من أجل عمليات نشر آمنة
  - تعليمات برمجية لتطبيق Node.js مع تكامل Azure SDK
  - 3 تمارين كاملة (تمكين الهوية المُدارة، والهوية المعيّنة من المستخدم، وتدوير Key Vault)
  - أفضل ممارسات الأمان وإعدادات RBAC
  - دليل استكشاف الأخطاء وإصلاحها وتحليل التكاليف
  - أنماط مصادقة بلا كلمات مرور جاهزة للإنتاج

- **🤖 درس أنماط تنسيق عمل الوكلاء المتعددين**: في `docs/pre-deployment/coordination-patterns.md`:
  - 5 أنماط للتنسيق (تسلسلي، ومتوازٍ، وهرمي، وقائم على الأحداث، وإجماعي)
  - تنفيذ كامل لخدمة المنسّق (Python/Flask، أكثر من 1,500 سطر)
  - 3 تطبيقات لوكلاء متخصصين (الباحث والكاتب والمحرر)
  - تكامل Service Bus لوضع الرسائل في قائمة انتظار
  - إدارة حالة Cosmos DB للأنظمة الموزعة
  - 6 مخططات Mermaid توضح تفاعلات الوكلاء
  - 3 تمارين متقدمة (معالجة انتهاء المهلة، ومنطق إعادة المحاولة، وقاطع الدائرة)
  - تفصيل التكلفة ($240-565/الشهر) مع استراتيجيات للتحسين
  - تكامل Application Insights للمراقبة

#### تحسينات
- **فصل ما قبل النشر**: يتضمن الآن أنماطًا شاملة للمراقبة والتنسيق
- **فصل البدء**: تعزيزه بأنماط مصادقة احترافية
- **الجاهزية للإنتاج**: تغطية كاملة من الأمان إلى إمكانية الملاحظة
- **مخطط الدورة**: تحديثه للإشارة إلى الدروس الجديدة في الفصلين 3 و6

#### تغييرات
- **تدرج التعلم**: دمج أفضل للأمان والمراقبة في جميع أنحاء الدورة
- **جودة الوثائق**: معايير متسقة بمستوى A (95-97%) في الدروس الجديدة
- **أنماط الإنتاج**: تغطية كاملة من البداية إلى النهاية لعمليات النشر المؤسسية

#### تحسينات
- **تجربة المطور**: مسار واضح من التطوير إلى مراقبة الإنتاج
- **معايير الأمان**: أنماط احترافية للمصادقة وإدارة الأسرار
- **إمكانية الملاحظة**: تكامل كامل لـ Application Insights مع AZD
- **أحمال عمل الذكاء الاصطناعي**: مراقبة متخصصة لنماذج Microsoft Foundry والأنظمة متعددة الوكلاء

#### تم التحقق
- ✅ تتضمن جميع الدروس تعليمات برمجية عملية كاملة (وليست مقتطفات)
- ✅ مخططات Mermaid للتعلم المرئي (19 مخططًا إجمالًا عبر 3 دروس)
- ✅ تمارين عملية مع خطوات للتحقق (9 تمارين إجمالًا)
- ✅ قوالب Bicep جاهزة للإنتاج وقابلة للنشر عبر `azd up`
- ✅ تحليل التكاليف واستراتيجيات التحسين
- ✅ أدلة استكشاف الأخطاء وإصلاحها وأفضل الممارسات
- ✅ نقاط تحقق معرفية تتضمن أوامر للتحقق

#### نتائج تقييم الوثائق
- **docs/pre-deployment/application-insights.md**: - دليل شامل للمراقبة
- **docs/getting-started/authsecurity.md**: - أنماط أمان احترافية
- **docs/pre-deployment/coordination-patterns.md**: - بنى متقدمة متعددة الوكلاء
- **المحتوى الجديد الإجمالي**: - معايير جودة عالية ومتسقة

#### التنفيذ التقني
- **Application Insights**: تحليلات السجلات + قياس عن بُعد مخصص + تتبّع موزع
- **المصادقة**: الهوية المُدارة + Key Vault + أنماط RBAC
- **الوكلاء المتعددون**: Service Bus + Cosmos DB + Container Apps + التنسيق
- **المراقبة**: مقاييس مباشرة + استعلامات Kusto + تنبيهات + لوحات معلومات
- **إدارة التكاليف**: استراتيجيات أخذ العينات، وسياسات الاحتفاظ، وضوابط الميزانية

### [v3.7.0] - 2025-11-19

#### تحسينات جودة التوثيق ومثال جديد على نماذج Microsoft Foundry
**يعزز هذا الإصدار جودة التوثيق في المستودع، ويضيف مثالاً متكاملاً لنشر نماذج Microsoft Foundry مع واجهة دردشة gpt-4.1.**

#### تمت الإضافة
- **🤖 مثال دردشة نماذج Microsoft Foundry**: نشر كامل لـ gpt-4.1 مع تطبيق عملي في `examples/azure-openai-chat/`:
  - بنية Microsoft Foundry Models التحتية الكاملة (نشر نموذج gpt-4.1)
  - واجهة دردشة سطر أوامر بلغة Python مع سجل للمحادثة
  - تكامل Key Vault لتخزين مفاتيح API بأمان
  - تتبّع استخدام الرموز وتقدير التكلفة
  - تحديد معدل الطلبات ومعالجة الأخطاء
  - ملف README شامل يتضمن دليلاً للنشر مدته 35–45 دقيقة
  - 11 ملفاً جاهزاً للإنتاج (قوالب Bicep، وتطبيق Python، والإعدادات)
- **📚 تمارين التوثيق**: إضافة تمارين عملية إلى دليل الإعداد:
  - التمرين 1: الإعداد متعدد البيئات (15 دقيقة)
  - التمرين 2: التدريب على إدارة الأسرار (10 دقائق)
  - معايير نجاح واضحة وخطوات للتحقق
- **✅ التحقق من النشر**: إضافة قسم للتحقق إلى دليل النشر:
  - إجراءات فحص السلامة
  - قائمة تحقق لمعايير النجاح
  - المخرجات المتوقعة لجميع أوامر النشر
  - مرجع سريع لاستكشاف الأخطاء وإصلاحها

#### تحسين
- **الأمثلة/README.md**: تحديثه للوصول إلى جودة بتصنيف A (93%):
  - إضافة azure-openai-chat إلى جميع الأقسام ذات الصلة
  - تحديث عدد الأمثلة المحلية من 3 إلى 4
  - إضافته إلى جدول أمثلة تطبيقات الذكاء الاصطناعي
  - دمجه في البدء السريع للمستخدمين متوسطي الخبرة
  - إضافته إلى قسم قوالب Microsoft Foundry
  - تحديث مصفوفة المقارنة وأقسام استكشاف التقنيات
- **جودة التوثيق**: تحسين من B+ (87%) إلى A- (92%) في مجلد docs:
  - إضافة المخرجات المتوقعة إلى أمثلة الأوامر المهمة
  - تضمين خطوات التحقق من تغييرات الإعدادات
  - تعزيز التعلم العملي بتمارين تطبيقية

#### تغيّر
- **تدرّج التعلم**: تكامل أفضل لأمثلة الذكاء الاصطناعي للمتعلمين متوسطي الخبرة
- **بنية التوثيق**: تمارين أكثر قابلية للتنفيذ مع نتائج واضحة
- **عملية التحقق**: إضافة معايير نجاح صريحة إلى مسارات العمل الرئيسية

#### تحسين
- **تجربة المطور**: يستغرق نشر نماذج Microsoft Foundry الآن 35–45 دقيقة (مقارنةً بـ 60–90 دقيقة للبدائل المعقدة)
- **شفافية التكاليف**: تقديرات واضحة للتكلفة ($50-200/شهرياً) لمثال نماذج Microsoft Foundry
- **مسار التعلم**: أصبح لدى مطوري الذكاء الاصطناعي نقطة بداية واضحة مع azure-openai-chat
- **معايير التوثيق**: مخرجات متوقعة وخطوات تحقق متسقة

#### تم التحقق
- ✅ مثال Microsoft Foundry يعمل بالكامل مع `azd up`
- ✅ جميع ملفات التنفيذ الإحدى عشرة صحيحة من ناحية بناء الجملة
- ✅ تعليمات README مطابقة لتجربة النشر الفعلية
- ✅ تحديث روابط التوثيق في أكثر من 8 مواضع
- ✅ يعكس فهرس الأمثلة بدقة وجود 4 أمثلة محلية
- ✅ لا توجد روابط خارجية مكررة في الجداول
- ✅ جميع مراجع التنقل صحيحة

#### التنفيذ التقني
- **بنية Microsoft Foundry**: نمط gpt-4.1 + Key Vault + Container Apps
- **الأمان**: جاهز للهوية المُدارة، مع حفظ الأسرار في Key Vault
- **المراقبة**: تكامل Application Insights
- **إدارة التكاليف**: تتبّع الرموز وتحسين الاستخدام
- **النشر**: أمر واحد `azd up` لإكمال الإعداد

### [v3.6.0] - 2025-11-19

#### تحديث رئيسي: أمثلة نشر Container Apps
**يقدم هذا الإصدار أمثلة شاملة وجاهزة للإنتاج لنشر تطبيقات الحاويات باستخدام Azure Developer CLI (AZD)، مع توثيق متكامل ودمجها في مسار التعلم.**

#### تمت الإضافة
- **🚀 أمثلة Container Apps**: أمثلة محلية جديدة في `examples/container-app/`:
  - [الدليل الرئيسي](examples/container-app/README.md): نظرة عامة متكاملة على عمليات نشر التطبيقات في الحاويات، والبدء السريع، والأنماط الإنتاجية والمتقدمة
  - [واجهة Flask API بسيطة](../../examples/container-app/simple-flask-api): واجهة REST API ملائمة للمبتدئين مع التوسع إلى الصفر، وفحوصات السلامة، والمراقبة، واستكشاف الأخطاء وإصلاحها
  - [بنية الخدمات المصغّرة](../../examples/container-app/microservices): نشر متعدد الخدمات جاهز للإنتاج (بوابة API، والمنتجات، والطلبات، والمستخدمون، والإشعارات)، والمراسلة غير المتزامنة، وService Bus، وCosmos DB، وAzure SQL، والتتبّع الموزع، والنشر الأزرق/الأخضر/النشر الكناري
- **أفضل الممارسات**: الأمان، والمراقبة، وتحسين التكلفة، وCI/إرشادات CD لأحمال عمل الحاويات
- **نماذج التعليمات البرمجية**: كاملة `azure.yaml`، وقوالب Bicep، وتطبيقات الخدمات متعددة اللغات (Python وNode.js وC#وGo)
- **الاختبار واستكشاف الأخطاء وإصلاحها**: سيناريوهات اختبار شاملة، وأوامر للمراقبة، وإرشادات لاستكشاف الأخطاء وإصلاحها

#### تم التغيير
- **README.md**: تحديثه لإبراز أمثلة تطبيقات الحاويات الجديدة وربطها ضمن «الأمثلة المحلية - تطبيقات الحاويات»
- **الأمثلة/README.md**: تحديثه لإبراز أمثلة تطبيقات الحاويات، وإضافة بنود إلى مصفوفة المقارنة، وتحديث مراجع التقنيات/وبنية التقنية
- **مخطط الدورة ودليل الدراسة**: تحديثه للإشارة إلى أمثلة تطبيقات الحاويات الجديدة وأنماط النشر في الفصول ذات الصلة

#### تم التحقق
- ✅ يمكن نشر جميع الأمثلة الجديدة باستخدام `azd up` وتتبع أفضل الممارسات
- ✅ تحديث الروابط المتقاطعة والتنقل في التوثيق
- ✅ تغطي الأمثلة سيناريوهات من المبتدئة إلى المتقدمة، بما فيها الخدمات المصغّرة الإنتاجية

#### ملاحظات
- **النطاق**: التوثيق والأمثلة باللغة الإنجليزية فقط
- **الخطوات التالية**: التوسع بإضافة أنماط حاويات متقدمة أخرى وأتمتة CI/وCD في الإصدارات المستقبلية

### [v3.5.0] - 2025-11-19

#### إعادة تسمية المنتج: Microsoft Foundry
**يطبّق هذا الإصدار تغييراً شاملاً لاسم المنتج من «Microsoft Foundry» إلى «Microsoft Foundry» في جميع الوثائق الإنجليزية، بما يعكس تغيير العلامة التجارية الرسمي لدى Microsoft.**

#### تم التغيير
- **🔄 تحديث اسم المنتج**: إعادة تسمية كاملة من «Microsoft Foundry» إلى «Microsoft Foundry»
  - تحديث جميع الإشارات في الوثائق الإنجليزية ضمن مجلد `docs/` المجلد
  - إعادة تسمية المجلد: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - إعادة تسمية الملف: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - الإجمالي: تحديث 23 إشارة للمحتوى في 7 ملفات توثيق

- **📁 تغييرات بنية المجلدات**:
  - `docs/ai-foundry/` أُعيدت تسميته إلى `docs/microsoft-foundry/`
  - تحديث جميع المراجع المتقاطعة لتعكس بنية المجلدات الجديدة
  - التحقق من روابط التنقل في جميع الوثائق

- **📄 إعادة تسمية الملفات**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - تحديث جميع الروابط الداخلية للإشارة إلى اسم الملف الجديد

#### الملفات المحدّثة
- **توثيق الفصول** (7 ملفات):
  - `docs/microsoft-foundry/ai-model-deployment.md` - تحديث 3 روابط تنقل
  - `docs/microsoft-foundry/ai-workshop-lab.md` - تحديث 4 إشارات إلى اسم المنتج
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - كان يستخدم Microsoft Foundry بالفعل (من التحديثات السابقة)
  - `docs/microsoft-foundry/production-ai-practices.md` - تحديث 3 إشارات (نظرة عامة، وملاحظات المجتمع، والتوثيق)
  - `docs/getting-started/azd-basics.md` - تحديث 4 روابط مرجعية متقاطعة
  - `docs/getting-started/first-project.md` - تحديث رابطَي تنقل بين الفصول
  - `docs/getting-started/installation.md` - تحديث رابطَي الفصل التالي
  - `docs/troubleshooting/ai-troubleshooting.md` - تحديث 3 إشارات (التنقل، ومجتمع Discord)
  - `docs/troubleshooting/common-issues.md` - تحديث رابط تنقل واحد
  - `docs/troubleshooting/debugging.md` - تحديث رابط تنقل واحد

- **ملفات بنية الدورة** (ملفان):
  - `README.md` - تحديث 17 إشارة (نظرة عامة على الدورة، وعناوين الفصول، وقسم القوالب، ورؤى المجتمع)
  - `course-outline.md` - تحديث 14 إشارة (نظرة عامة، وأهداف التعلم، وموارد الفصل)

#### تم التحقق
- ✅ لا توجد إشارات متبقية إلى مسار مجلد «ai-foundry» في الوثائق الإنجليزية
- ✅ لا توجد إشارات متبقية إلى اسم منتج «Microsoft Foundry» في الوثائق الإنجليزية
- ✅ تعمل جميع روابط التنقل مع بنية المجلدات الجديدة
- ✅ اكتملت إعادة تسمية الملفات والمجلدات بنجاح
- ✅ تم التحقق من المراجع المتقاطعة بين الفصول

#### ملاحظات
- **النطاق**: طُبّقت التغييرات على الوثائق الإنجليزية في مجلد `docs/` فقط
- **الترجمات**: مجلدات الترجمة (`translations/`) لم تُحدّث في هذا الإصدار
- **ورشة العمل**: مواد ورشة العمل (`workshop/`) لم تُحدّث في هذا الإصدار
- **الأمثلة**: قد تظل ملفات الأمثلة تشير إلى التسميات القديمة (وسيُعالج ذلك في تحديث مستقبلي)
- **الروابط الخارجية**: تظل عناوين URL الخارجية ومراجع مستودع GitHub دون تغيير

#### دليل الترحيل للمساهمين
إذا كانت لديك فروع محلية أو وثائق تشير إلى البنية القديمة:
1. حدّث مراجع المجلدات: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. حدّث مراجع الملفات: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. استبدل اسم المنتج: «Microsoft Foundry» ← «Microsoft Foundry»
4. تحقق من استمرار عمل جميع روابط التوثيق الداخلية

---

### [v3.4.0] - 2025-10-24

#### تحسينات معاينة البنية التحتية والتحقق منها
**يقدم هذا الإصدار دعماً شاملاً لميزة المعاينة الجديدة في Azure Developer CLI، ويحسن تجربة مستخدمي ورشة العمل.**

#### تمت الإضافة
- **🧪 توثيق ميزة azd provision --preview**: تغطية شاملة لإمكانية معاينة البنية التحتية الجديدة
  - مرجع الأوامر وأمثلة الاستخدام في الملخص
  - تفاصيل التكامل في دليل التوفير، مع حالات الاستخدام والفوائد
  - تكامل فحص ما قبل الإطلاق للتحقق من النشر بأمان أكبر
  - تحديثات دليل البدء مع ممارسات نشر تضع السلامة أولاً
- **🚧 شارة حالة ورشة العمل**: شارة HTML احترافية توضح حالة تطوير ورشة العمل
  - تصميم متدرج مع مؤشرات أعمال البناء لتوضيح المعلومات للمستخدمين
  - طابع زمني لآخر تحديث لتعزيز الشفافية
  - تصميم متجاوب مع الأجهزة المحمولة لجميع أنواع الأجهزة

#### تحسين
- **سلامة البنية التحتية**: دمج وظيفة المعاينة في وثائق النشر من بدايتها إلى نهايتها
- **التحقق قبل النشر**: تتضمن البرامج النصية الآلية الآن اختبار معاينة البنية التحتية
- **سير عمل المطور**: تحديث تسلسلات الأوامر لتضمين المعاينة كأفضل ممارسة
- **تجربة ورشة العمل**: تحديد توقعات واضحة للمستخدمين بشأن حالة تطوير المحتوى

#### تم التغيير
- **أفضل ممارسات النشر**: أصبح سير العمل القائم على المعاينة أولاً هو النهج الموصى به
- **تسلسل التوثيق**: تقديم التحقق من البنية التحتية في مراحل مبكرة من عملية التعلم
- **عرض ورشة العمل**: تواصل احترافي بشأن الحالة مع جدول زمني واضح للتطوير

#### تحسين
- **نهج يضع السلامة أولاً**: أصبح من الممكن الآن التحقق من تغييرات البنية التحتية قبل النشر
- **التعاون بين أعضاء الفريق**: يمكن مشاركة نتائج المعاينة للمراجعة والموافقة
- **الوعي بالتكاليف**: فهم أفضل لتكاليف الموارد قبل توفيرها
- **الحد من المخاطر**: تقليل حالات فشل النشر عبر التحقق المسبق

#### التنفيذ التقني
- **التكامل بين مستندات متعددة**: توثيق ميزة المعاينة عبر 4 ملفات رئيسية
- **أنماط الأوامر**: صياغة وأمثلة متسقة في جميع الوثائق
- **دمج أفضل الممارسات**: تضمين المعاينة في مسارات عمل التحقق والبرامج النصية
- **المؤشرات المرئية**: علامات واضحة لميزة NEW لتسهيل العثور عليها

#### بنية ورشة العمل
- **التواصل بشأن الحالة**: شارة HTML احترافية بتصميم متدرج
- **تجربة المستخدم**: وضوح حالة التطوير يمنع الالتباس
- **عرض احترافي**: الحفاظ على مصداقية المستودع مع توضيح التوقعات
- **شفافية الجدول الزمني**: طابع زمني لآخر تحديث: أكتوبر 2025، لضمان المساءلة

### [v3.3.0] - 2025-09-24

#### مواد محسّنة لورشة العمل وتجربة تعلم تفاعلية
**يقدم هذا الإصدار مواد شاملة لورشة العمل، تتضمن أدلة تفاعلية عبر المتصفح ومسارات تعلم منظّمة.**

#### تمت الإضافة
- **🎥 دليل تفاعلي لورشة العمل**: تجربة ورشة عمل عبر المتصفح مع إمكانية معاينة MkDocs
- **📝 تعليمات منظّمة لورشة العمل**: مسار تعلم إرشادي من 7 خطوات، من الاستكشاف إلى التخصيص
  - 0-Introduction: نظرة عامة على ورشة العمل والإعداد
  - 1-Select-AI-Template: اكتشاف القوالب واختيارها
  - 2-Validate-AI-Template: إجراءات النشر والتحقق
  - 3-Deconstruct-AI-Template: فهم بنية القالب
  - 4-Configure-AI-Template: الإعداد والتخصيص
  - 5-Customize-AI-Template: تعديلات متقدمة وتكرارات
  - 6-Teardown-Infrastructure: التنظيف وإدارة الموارد
  - 7-Wrap-up: الملخص والخطوات التالية
- **🛠أدوات ورشة العمل**: إعداد MkDocs باستخدام سمة Material لتحسين تجربة التعلم
- **🎯 مسار تعلم عملي**: منهجية من 3 خطوات (الاستكشاف ← النشر ← التخصيص)
- **📱 تكامل GitHub Codespaces**: إعداد سلس لبيئة التطوير

#### تحسين
- **مختبر ورشة عمل الذكاء الاصطناعي**: توسيعه ليشمل تجربة تعلم منظّمة وشاملة مدتها من ساعتين إلى ثلاث ساعات
- **توثيق ورشة العمل**: عرض احترافي مع أدوات تنقل ووسائل مساعدة مرئية
- **تدرّج التعلم**: إرشادات واضحة خطوة بخطوة، من اختيار القالب إلى نشره في بيئة الإنتاج
- **تجربة المطور**: أدوات متكاملة لتبسيط مسارات عمل التطوير

#### تحسين
- **إمكانية الوصول**: واجهة تعمل عبر المتصفح، مع البحث والنسخ وتبديل السمة
- **تعلم ذاتي السرعة**: بنية مرنة لورشة العمل تلائم سرعات التعلم المختلفة
- **التطبيق العملي**: سيناريوهات واقعية لنشر قوالب الذكاء الاصطناعي
- **التكامل المجتمعي**: تكامل Discord لدعم ورشة العمل والتعاون

#### ميزات ورشة العمل
- **بحث مدمج**: اكتشاف سريع للكلمات المفتاحية والدروس
- **نسخ كتل التعليمات البرمجية**: إمكانية النسخ بالتمرير لجميع أمثلة التعليمات البرمجية
- **تبديل السمة**: الوضع الداكن/دعم الوضع الفاتح لتلبية التفضيلات المختلفة
- **الأصول المرئية**: لقطات شاشة ومخططات لتعزيز الفهم
- **تكامل المساعدة**: الوصول المباشر إلى Discord للحصول على دعم المجتمع

### [v3.2.0] - 2025-09-17

#### إعادة هيكلة رئيسية للتنقل ونظام تعلّم قائم على الفصول
**يقدم هذا الإصدار بنية تعلّم شاملة قائمة على الفصول، مع تحسين التنقل في المستودع بأكمله.**

#### أُضيف
- **📚 نظام التعلّم القائم على الفصول**: إعادة تنظيم الدورة التدريبية كاملةً في 8 فصول تعليمية متدرجة
  - الفصل 1: الأساسيات والبدء السريع (⭐ - من 30 إلى 45 دقيقة)
  - الفصل 2: التطوير مع إعطاء الأولوية للذكاء الاصطناعي (⭐⭐ - من ساعة إلى ساعتين)
  - الفصل 3: التكوين والمصادقة (⭐⭐ - من 45 إلى 60 دقيقة)
  - الفصل 4: البنية التحتية بصفتها تعليمات برمجية والنشر (⭐⭐⭐ - من ساعة إلى ساعة ونصف)
  - الفصل 5: حلول الذكاء الاصطناعي متعددة الوكلاء (⭐⭐⭐⭐ - من ساعتين إلى 3 ساعات)
  - الفصل 6: التحقق والتخطيط قبل النشر (⭐⭐ - ساعة واحدة)
  - الفصل 7: استكشاف الأخطاء وإصلاحها وتصحيحها (⭐⭐ - من ساعة إلى ساعة ونصف)
  - الفصل 8: أنماط الإنتاج والمؤسسات (⭐⭐⭐⭐ - من ساعتين إلى 3 ساعات)
- **📚 نظام تنقل شامل**: رؤوس وتذييلات تنقل متسقة في جميع الوثائق
- **🎯 تتبّع التقدم**: قائمة تحقق لإكمال الدورة ونظام للتحقق من التعلّم
- **🗺إرشادات مسار التعلّم**: نقاط بدء واضحة لمختلف مستويات الخبرة والأهداف
- **🔗 التنقل بالإحالات المرجعية**: روابط واضحة إلى الفصول ذات الصلة والمتطلبات الأساسية

#### مُحسّن
- **بنية README**: تحوّل إلى منصة تعلّم منظمة، قائمة على الفصول
- **التنقل في الوثائق**: تتضمن كل صفحة الآن سياق الفصل وإرشادات التقدم
- **تنظيم القوالب**: ربط الأمثلة والقوالب بفصول التعلّم المناسبة
- **دمج الموارد**: ربط أوراق الغش والأسئلة الشائعة وأدلة الدراسة بالفصول ذات الصلة
- **دمج ورش العمل**: ربط المختبرات العملية بأهداف التعلّم في فصول متعددة

#### تم تغييره
- **التدرج في التعلّم**: الانتقال من الوثائق الخطية إلى تعلّم مرن قائم على الفصول
- **موضع التكوين**: نقل دليل التكوين إلى الفصل 3 لتحسين تسلسل التعلّم
- **دمج محتوى الذكاء الاصطناعي**: تحسين دمج المحتوى الخاص بالذكاء الاصطناعي في رحلة التعلّم
- **محتوى الإنتاج**: جمع الأنماط المتقدمة في الفصل 8 لمتعلّمي المؤسسات

#### مُحسّن
- **تجربة المستخدم**: مسارات تنقل واضحة ومؤشرات للتقدم بين الفصول
- **إمكانية الوصول**: أنماط تنقل متسقة لتسهيل استعراض الدورة
- **عرض احترافي**: بنية دورة على نمط الجامعة، مناسبة للتدريب الأكاديمي والمؤسسي
- **كفاءة التعلّم**: تقليل الوقت اللازم للعثور على المحتوى المناسب بفضل تحسين التنظيم

#### التنفيذ التقني
- **رؤوس التنقل**: توحيد التنقل بين الفصول في أكثر من 40 ملفًا توثيقيًا
- **التنقل في التذييل**: إرشادات متسقة للتقدم ومؤشرات لإكمال الفصول
- **الربط المتبادل**: نظام ربط داخلي شامل يصل بين المفاهيم ذات الصلة
- **تعيين الفصول**: ربط القوالب والأمثلة بوضوح بأهداف التعلّم

#### تحسين دليل الدراسة
- **📚 أهداف تعلّم شاملة**: إعادة هيكلة دليل الدراسة ليتوافق مع نظام الفصول الثمانية
- **🎯 التقييم القائم على الفصول**: يتضمن كل فصل أهداف تعلّم محددة وتمارين عملية
- **📋 تتبّع التقدم**: جدول تعلّم أسبوعي يتضمن نتائج قابلة للقياس وقوائم تحقق للإكمال
- **❓ أسئلة التقييم**: أسئلة للتحقق من المعرفة في كل فصل، مع نتائج مهنية
- **🛠تمارين عملية**: أنشطة عملية تتضمن سيناريوهات نشر واقعية واستكشاف الأخطاء وإصلاحها
- **📊 التدرج في المهارات**: انتقال واضح من المفاهيم الأساسية إلى الأنماط المؤسسية، مع التركيز على التطور المهني
- **🎓 إطار الشهادات**: نتائج التطوير المهني ونظام للتقدير المجتمعي
- **⏱إدارة الجدول الزمني**: خطة تعلّم منظمة مدتها 10 أسابيع مع التحقق من مراحل الإنجاز

### [v3.1.0] - 2025-09-17

#### تحسين حلول الذكاء الاصطناعي متعددة الوكلاء
**يحسّن هذا الإصدار حل البيع بالتجزئة متعدد الوكلاء عبر تحسين تسمية الوكلاء وتطوير الوثائق.**

#### تم تغييره
- **مصطلحات الوكلاء المتعددين**: استبدال «وكيل Cora» بـ«وكيل العميل» في حل البيع بالتجزئة متعدد الوكلاء لتوضيح الفكرة
- **بنية الوكلاء**: تحديث جميع الوثائق وقوالب ARM وأمثلة التعليمات البرمجية لاستخدام تسمية «وكيل العميل» بصورة متسقة
- **أمثلة التكوين**: تحديث أنماط تكوين الوكلاء وفق اصطلاحات التسمية المحدّثة
- **اتساق الوثائق**: ضمان استخدام أسماء احترافية ووصفية للوكلاء في جميع الإشارات

#### مُحسّن
- **حزمة قوالب ARM**: تحديث retail-multiagent-arm-template لإضافة مراجع وكيل العميل
- **مخططات البنية**: تحديث مخططات Mermaid لتتضمن تسميات الوكلاء المحدّثة
- **أمثلة التعليمات البرمجية**: تستخدم فئات Python وأمثلة التنفيذ الآن تسمية CustomerAgent
- **متغيرات البيئة**: تحديث جميع نصوص النشر لاستخدام CUSTOMER_AGENT_NAME اصطلاحات

#### مُحسّن
- **تجربة المطوّر**: توضيح أدوار الوكلاء ومسؤولياتهم في الوثائق
- **الجاهزية للإنتاج**: مواءمة أفضل مع اصطلاحات التسمية المؤسسية
- **مواد التعلّم**: تسمية أوضح للوكلاء لأغراض تعليمية
- **سهولة استخدام القوالب**: تبسيط فهم وظائف الوكلاء وأنماط نشرهم

#### التفاصيل التقنية
- تحديث مخططات بنية Mermaid لتتضمن مراجع CustomerAgent
- استبدال أسماء الفئة CoraAgent بـCustomerAgent في أمثلة Python
- تعديل تكوينات JSON لقوالب ARM لاستخدام نوع الوكيل "customer"
- تحديث متغيرات البيئة من CORA_AGENT_* إلى CUSTOMER_AGENT_* الأنماط
- تحديث جميع أوامر النشر وتكوينات الحاويات

### [v3.0.0] - 2025-09-12

#### تغييرات رئيسية - التركيز على مطوري الذكاء الاصطناعي والتكامل مع Microsoft Foundry
**يحوّل هذا الإصدار المستودع إلى مورد تعلّم شامل يركز على الذكاء الاصطناعي، مع التكامل مع Microsoft Foundry.**

#### أُضيف
- **🤖 مسار تعلّم يعطي الأولوية للذكاء الاصطناعي**: إعادة هيكلة كاملة لإعطاء الأولوية لمطوري ومهندسي الذكاء الاصطناعي
- **دليل التكامل مع Microsoft Foundry**: وثائق شاملة لربط AZD بخدمات Microsoft Foundry
- **أنماط نشر نماذج الذكاء الاصطناعي**: دليل مفصل يغطي اختيار النماذج وتكوينها واستراتيجيات نشرها في الإنتاج
- **مختبر ورشة عمل الذكاء الاصطناعي**: ورشة عمل عملية من ساعتين إلى 3 ساعات لتحويل تطبيقات الذكاء الاصطناعي إلى حلول قابلة للنشر باستخدام AZD
- **أفضل ممارسات الذكاء الاصطناعي في الإنتاج**: أنماط جاهزة للمؤسسات لتوسيع أحمال عمل الذكاء الاصطناعي ومراقبتها وتأمينها
- **دليل استكشاف مشكلات الذكاء الاصطناعي وإصلاحها**: دليل شامل لاستكشاف مشكلات Microsoft Foundry Models وCognitive Services ونشر الذكاء الاصطناعي وإصلاحها
- **معرض قوالب الذكاء الاصطناعي**: مجموعة مختارة من قوالب Microsoft Foundry مع تصنيفات لمستوى التعقيد
- **مواد ورشة العمل**: بنية متكاملة لورشة عمل، تشمل مختبرات عملية ومواد مرجعية

#### مُحسّن
- **بنية README**: تركيز على مطوري الذكاء الاصطناعي، مع بيانات اهتمام المجتمع بنسبة 45% من Discord الخاص بـMicrosoft Foundry
- **مسارات التعلّم**: رحلة مخصصة لمطوري الذكاء الاصطناعي إلى جانب المسارات التقليدية للطلاب ومهندسي DevOps
- **توصيات القوالب**: قوالب ذكاء اصطناعي مختارة، منها azure-search-openai-demo وcontoso-chat وopenai-chat-app-quickstart
- **تكامل المجتمع**: تحسين دعم مجتمع Discord بقنوات ونقاشات خاصة بالذكاء الاصطناعي

#### التركيز على الأمان والإنتاج
- **أنماط الهوية المُدارة**: تكوينات المصادقة والأمان الخاصة بالذكاء الاصطناعي
- **تحسين التكلفة**: تتبّع استخدام الرموز المميزة وضوابط الميزانية لأحمال عمل الذكاء الاصطناعي
- **النشر متعدد المناطق**: استراتيجيات نشر تطبيقات الذكاء الاصطناعي عالميًا
- **مراقبة الأداء**: مقاييس خاصة بالذكاء الاصطناعي وتكامل Application Insights

#### جودة الوثائق
- **بنية دورة خطية**: تدرج منطقي من المبتدئ إلى أنماط نشر الذكاء الاصطناعي المتقدمة
- **عناوين URL تم التحقق منها**: تم التحقق من جميع روابط المستودعات الخارجية وإمكانية الوصول إليها
- **مرجع شامل**: تم التحقق من جميع روابط الوثائق الداخلية وعملها
- **جاهز للإنتاج**: أنماط نشر مؤسسية تتضمن أمثلة واقعية

### [v2.0.0] - 2025-09-09

#### تغييرات رئيسية - إعادة هيكلة المستودع وتحسينه باحترافية
**يمثل هذا الإصدار إعادة تطوير كبيرة لبنية المستودع وطريقة عرض محتواه.**

#### أُضيف
- **إطار تعلّم منظم**: تتضمن جميع صفحات الوثائق الآن أقسام المقدمة وأهداف التعلّم ونتائج التعلّم
- **نظام التنقل**: إضافة روابط الدرس السابق/والدرس التالي في جميع الوثائق لتوجيه التدرج في التعلّم
- **دليل الدراسة**: ملف study-guide.md شامل يتضمن أهداف التعلّم والتمارين العملية ومواد التقييم
- **عرض احترافي**: إزالة جميع رموز الإيموجي لتحسين إمكانية الوصول والمظهر الاحترافي
- **بنية المحتوى المحسّنة**: تحسين تنظيم مواد التعلّم وتسلسلها

#### تم تغييره
- **تنسيق الوثائق**: توحيد تنسيق جميع الوثائق ببنية متسقة تركّز على التعلّم
- **تدفق التنقل**: تطبيق تدرج منطقي عبر جميع مواد التعلّم
- **عرض المحتوى**: إزالة العناصر الزخرفية واعتماد تنسيق واضح واحترافي
- **بنية الروابط**: تحديث جميع الروابط الداخلية لدعم نظام التنقل الجديد

#### مُحسّن
- **إمكانية الوصول**: إزالة الاعتماد على الإيموجي لتحسين التوافق مع قارئات الشاشة
- **مظهر احترافي**: عرض أنيق بأسلوب أكاديمي، مناسب للتعلّم المؤسسي
- **تجربة التعلّم**: نهج منظم يتضمن أهدافًا ونتائج واضحة لكل درس
- **تنظيم المحتوى**: تسلسل منطقي أفضل وترابط أوضح بين الموضوعات ذات الصلة

### [v1.0.0] - 2025-09-09

#### الإصدار الأولي - مستودع شامل لتعلّم AZD

#### أُضيف
- **بنية الوثائق الأساسية**
  - سلسلة متكاملة من أدلة البدء
  - وثائق شاملة للنشر والتوفير
  - موارد مفصلة لاستكشاف الأخطاء وإصلاحها وأدلة تصحيحها
  - أدوات وإجراءات للتحقق قبل النشر

- **وحدة البدء**
  - أساسيات AZD: المفاهيم والمصطلحات الأساسية
  - دليل التثبيت: تعليمات الإعداد الخاصة بكل منصة
  - دليل التكوين: إعداد البيئة والمصادقة
  - درس تطبيقي للمشروع الأول: تعلّم عملي خطوة بخطوة

- **وحدة النشر والتوفير**
  - دليل النشر: وثائق سير العمل كاملةً
  - دليل التوفير: البنية التحتية بصفتها تعليمات برمجية باستخدام Bicep
  - أفضل الممارسات لعمليات النشر الإنتاجية
  - أنماط البنية متعددة الخدمات

- **وحدة التحقق قبل النشر**
  - تخطيط السعة: التحقق من توفر موارد Azure
  - اختيار SKU: إرشادات شاملة لمستويات الخدمة
  - فحوصات ما قبل الإطلاق: نصوص التحقق الآلية (PowerShell وBash)
  - أدوات تقدير التكلفة وتخطيط الميزانية

- **وحدة استكشاف الأخطاء وإصلاحها**
  - المشكلات الشائعة: المشكلات والحلول المتكررة
  - دليل تصحيح الأخطاء: منهجيات منهجية لاستكشاف المشكلات وإصلاحها
  - تقنيات وأدوات تشخيص متقدمة
  - مراقبة الأداء وتحسينه

- **الموارد والمراجع**
  - ورقة غش الأوامر: مرجع سريع للأوامر الأساسية
  - مسرد المصطلحات: تعريفات شاملة للمصطلحات والاختصارات
  - الأسئلة الشائعة: إجابات مفصلة عن الأسئلة الشائعة
  - روابط الموارد الخارجية وروابط المجتمع

- **الأمثلة والقوالب**
  - مثال على تطبيق ويب بسيط
  - قالب نشر موقع ثابت
  - تكوين تطبيق حاوية
  - أنماط تكامل قواعد البيانات
  - أمثلة على بنية الخدمات المصغرة
  - تنفيذات الدوال بلا خادم

#### الميزات
- **دعم منصات متعددة**: أدلة التثبيت والتكوين لنظام Windows وmacOS وLinux
- **مستويات مهارة متعددة**: محتوى مصمم للمتعلمين من الطلاب إلى المطورين المحترفين
- **تركيز عملي**: أمثلة عملية وسيناريوهات واقعية
- **تغطية شاملة**: من المفاهيم الأساسية إلى الأنماط المؤسسية المتقدمة
- **نهج يضع الأمان أولًا**: دمج أفضل ممارسات الأمان في المحتوى بأكمله
- **تحسين التكلفة**: إرشادات لعمليات نشر فعالة من حيث التكلفة وإدارة الموارد

#### جودة الوثائق
- **أمثلة مفصلة للتعليمات البرمجية**: نماذج تعليمات برمجية عملية ومختبرة
- **تعليمات خطوة بخطوة**: إرشادات واضحة وقابلة للتنفيذ
- **معالجة شاملة للأخطاء**: استكشاف المشكلات الشائعة وإصلاحها
- **دمج أفضل الممارسات**: معايير وتوصيات القطاع
- **التوافق مع الإصدارات**: مواكب لأحدث خدمات Azure وميزات azd

## تحسينات مستقبلية مخطط لها

### الإصدار 3.1.0 (مخطط له)
#### توسيع منصات الذكاء الاصطناعي
- **دعم نماذج متعددة**: أنماط تكامل Hugging Face وAzure Machine Learning والنماذج المخصصة
- **أطر عمل وكلاء الذكاء الاصطناعي**: قوالب لنشر LangChain وSemantic Kernel وAutoGen
- **أنماط RAG متقدمة**: خيارات قواعد بيانات المتجهات بخلاف Azure AI Search (Pinecone وWeaviate وما إلى ذلك)
- **قابلية مراقبة الذكاء الاصطناعي**: تحسين مراقبة أداء النماذج واستخدام الرموز المميزة وجودة الاستجابات

#### تجربة المطوّر
- **إضافة VS Code**: تجربة تطوير متكاملة لـAZD وMicrosoft Foundry
- **تكامل GitHub Copilot**: إنشاء قوالب AZD بمساعدة الذكاء الاصطناعي
- **دروس تفاعلية**: تمارين عملية للبرمجة مع التحقق الآلي من سيناريوهات الذكاء الاصطناعي
- **محتوى فيديو**: دروس فيديو تكميلية للمتعلمين بصريًا، تركّز على عمليات نشر الذكاء الاصطناعي

### الإصدار 4.0.0 (مخطط له)
#### أنماط الذكاء الاصطناعي المؤسسية
- **إطار الحوكمة**: حوكمة نماذج الذكاء الاصطناعي والامتثال ومسارات التدقيق
- **الذكاء الاصطناعي متعدد المستأجرين**: أنماط لخدمة عدة عملاء بخدمات ذكاء اصطناعي معزولة
- **نشر الذكاء الاصطناعي على الحافة**: التكامل مع Azure IoT Edge ومثيلات الحاويات
- **الذكاء الاصطناعي في السحابة الهجينة**: أنماط النشر متعدد السحابات والهجين لأحمال عمل الذكاء الاصطناعي

#### ميزات متقدمة
- **أتمتة مسارات الذكاء الاصطناعي**: تكامل MLOps مع مسارات Azure Machine Learning
- **أمان متقدم**: أنماط انعدام الثقة ونقاط النهاية الخاصة والحماية المتقدمة من التهديدات
- **تحسين الأداء**: استراتيجيات متقدمة للضبط والتوسع لتطبيقات الذكاء الاصطناعي عالية الإنتاجية
- **التوزيع العالمي**: أنماط توصيل المحتوى والتخزين المؤقت على الحافة لتطبيقات الذكاء الاصطناعي

### الإصدار 3.0.0 (مخطط له) - حلّ محله الإصدار الحالي
#### الإضافات المقترحة - نُفذت الآن في v3.0.0
- ✅ **محتوى يركز على الذكاء الاصطناعي**: تكامل شامل مع Microsoft Foundry (مكتمل)
- ✅ **دروس تفاعلية**: مختبر ورشة عمل عملية للذكاء الاصطناعي (مكتمل)
- ✅ **وحدة الأمان المتقدم**: أنماط أمان خاصة بالذكاء الاصطناعي (مكتمل)
- ✅ **تحسين الأداء**: استراتيجيات ضبط أحمال عمل الذكاء الاصطناعي (مكتمل)

### الإصدار 2.1.0 (مخطط له) - نُفّذ جزئيًا في الإصدار 3.0.0
#### تحسينات طفيفة - اكتمل بعضها في الإصدار الحالي
- ✅ **أمثلة إضافية**: سيناريوهات نشر تركز على الذكاء الاصطناعي (مكتمل)
- ✅ **الأسئلة الشائعة الموسعة**: أسئلة خاصة بالذكاء الاصطناعي واستكشاف الأخطاء وإصلاحها (مكتمل)
- **تكامل الأدوات**: أدلة محسّنة للتكامل مع بيئات التطوير المتكاملة ومحررات النصوص
- ✅ **توسيع نطاق المراقبة**: أنماط المراقبة والتنبيه الخاصة بالذكاء الاصطناعي (مكتمل)

#### ما يزال مخططًا لإصدار مستقبلي
- **وثائق ملائمة للأجهزة المحمولة**: تصميم متجاوب للتعلّم عبر الأجهزة المحمولة
- **الوصول دون اتصال بالإنترنت**: حزم وثائق قابلة للتنزيل
- **تحسين التكامل مع بيئات التطوير المتكاملة**: إضافة VS Code لسير عمل AZD والذكاء الاصطناعي
- **لوحة معلومات المجتمع**: مقاييس المجتمع وتتبع المساهمات في الوقت الفعلي

## المساهمة في سجل التغييرات

### الإبلاغ عن التغييرات
عند المساهمة في هذا المستودع، يُرجى التأكد من أن إدخالات سجل التغييرات تتضمن:

1. **رقم الإصدار**: وفقًا لنظام ترقيم الإصدارات الدلالي (major.minor.patch)
2. **التاريخ**: تاريخ الإصدار أو التحديث بالتنسيق YYYY-MM-DD
3. **الفئة**: أُضيف، تغيّر، أُهمل، أُزيل، أُصلح، أمان
4. **وصف واضح**: وصف موجز لما تغيّر
5. **تقييم الأثر**: كيفية تأثير التغييرات في المستخدمين الحاليين

### فئات التغييرات

#### أُضيف
- ميزات أو أقسام توثيق أو إمكانات جديدة
- أمثلة أو قوالب أو موارد تعليمية جديدة
- أدوات أو نصوص برمجية أو أدوات مساعدة إضافية

#### تغيّر
- تعديلات على الوظائف أو الوثائق الحالية
- تحديثات لتحسين الوضوح أو الدقة
- إعادة تنظيم المحتوى أو هيكلته

#### أُهمل
- ميزات أو أساليب يجري التخلص التدريجي منها
- أقسام توثيق مقررة للإزالة
- أساليب تتوفر لها بدائل أفضل

#### أُزيل
- ميزات أو وثائق أو أمثلة لم تعد ذات صلة
- معلومات قديمة أو أساليب مهملة
- محتوى زائد أو جرى دمجه

#### أُصلح
- تصحيحات للأخطاء في الوثائق أو التعليمات البرمجية
- معالجة المشكلات أو الأعطال المُبلّغ عنها
- تحسينات على الدقة أو الوظائف

#### الأمان
- تحسينات أو إصلاحات متعلقة بالأمان
- تحديثات لأفضل ممارسات الأمان
- معالجة الثغرات الأمنية

### إرشادات ترقيم الإصدارات الدلالي

#### إصدار رئيسي (X.0.0)
- تغييرات جذرية تتطلب إجراءً من المستخدم
- إعادة هيكلة كبيرة للمحتوى أو التنظيم
- تغييرات تعدّل النهج أو المنهجية الأساسية

#### إصدار فرعي (X.Y.0)
- ميزات جديدة أو إضافات للمحتوى
- تحسينات تحافظ على التوافق مع الإصدارات السابقة
- أمثلة أو أدوات أو موارد إضافية

#### إصدار تصحيحي (X.Y.Z)
- إصلاحات للأخطاء وتصحيحات
- تحسينات طفيفة للمحتوى الحالي
- توضيحات وتحسينات صغيرة

## ملاحظات المجتمع واقتراحاته

نشجّع بنشاط ملاحظات المجتمع لتحسين هذا المورد التعليمي:

### كيفية تقديم الملاحظات
- **مشكلات GitHub**: الإبلاغ عن المشكلات أو اقتراح التحسينات (نرحب بالإبلاغ عن المشكلات الخاصة بالذكاء الاصطناعي)
- **مناقشات Discord**: شارك الأفكار وتفاعل مع مجتمع Microsoft Foundry
- **طلبات السحب**: ساهم مباشرةً في تحسين المحتوى، ولا سيما قوالب الذكاء الاصطناعي وأدلته
- **Discord الخاص بـ Microsoft Foundry**: شارك في #قناة Azure لمناقشات AZD والذكاء الاصطناعي
- **منتديات المجتمع**: شارك في مناقشات أوسع لمطوري Azure

### فئات الملاحظات
- **دقة محتوى الذكاء الاصطناعي**: تصحيحات لمعلومات دمج خدمات الذكاء الاصطناعي ونشرها
- **تجربة التعلّم**: اقتراحات لتحسين مسار تعلم مطوري الذكاء الاصطناعي
- **محتوى الذكاء الاصطناعي الناقص**: طلبات لإضافة قوالب أو أنماط أو أمثلة للذكاء الاصطناعي
- **إمكانية الوصول**: تحسينات لتلبية احتياجات التعلّم المتنوعة
- **تكامل أدوات الذكاء الاصطناعي**: اقتراحات لتحسين تكامل سير عمل تطوير الذكاء الاصطناعي
- **أنماط الذكاء الاصطناعي في بيئات الإنتاج**: طلبات لأنماط نشر الذكاء الاصطناعي للمؤسسات

### الالتزام بالاستجابة
- **الاستجابة للمشكلات**: خلال 48 ساعة للمشكلات المُبلّغ عنها
- **طلبات الميزات**: التقييم خلال أسبوع واحد
- **مساهمات المجتمع**: المراجعة خلال أسبوع واحد
- **المشكلات الأمنية**: أولوية فورية مع استجابة مُعجّلة

## جدول الصيانة

### التحديثات الدورية
- **مراجعات شهرية**: دقة المحتوى والتحقق من الروابط
- **تحديثات ربع سنوية**: إضافات وتحسينات رئيسية للمحتوى
- **مراجعات نصف سنوية**: إعادة هيكلة شاملة وتحسينات
- **إصدارات سنوية**: تحديثات الإصدار الرئيسي مع تحسينات كبيرة

### المراقبة وضمان الجودة
- **الاختبار الآلي**: التحقق المنتظم من أمثلة التعليمات البرمجية والروابط
- **دمج ملاحظات المجتمع**: إدراج اقتراحات المستخدمين بانتظام
- **تحديثات التقنية**: التوافق مع أحدث خدمات Azure وإصدارات azd
- **تدقيقات إمكانية الوصول**: مراجعة منتظمة لمبادئ التصميم الشامل

## سياسة دعم الإصدارات

### دعم الإصدار الحالي
- **أحدث إصدار رئيسي**: دعم كامل مع تحديثات منتظمة
- **الإصدار الرئيسي السابق**: تحديثات أمنية وإصلاحات حرجة لمدة 12 شهرًا
- **الإصدارات القديمة**: دعم المجتمع فقط، دون تحديثات رسمية

### إرشادات الترحيل
عند إصدار إصدارات رئيسية، نوفر ما يلي:
- **أدلة الترحيل**: إرشادات انتقال خطوة بخطوة
- **ملاحظات التوافق**: تفاصيل التغييرات الجذرية
- **دعم الأدوات**: نصوص برمجية أو أدوات مساعدة لدعم الترحيل
- **دعم المجتمع**: منتديات مخصصة لأسئلة الترحيل

---

**التنقل**
- **الدرس السابق**: [دليل الدراسة](resources/study-guide.md)
- **الدرس التالي**: العودة إلى [README الرئيسي](README.md)

**ابقَ على اطلاع**: تابع هذا المستودع لتلقي إشعارات بشأن الإصدارات الجديدة والتحديثات المهمة للمواد التعليمية.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->