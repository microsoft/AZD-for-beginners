# تبدیلیوں کا ریکارڈ - AZD For Beginners

## تعارف

یہ تبدیلیوں کا ریکارڈ AZD For Beginners ریپوزٹری میں ہونے والی تمام اہم تبدیلیوں، اپ ڈیٹس اور بہتریوں کو دستاویز کرتا ہے۔ ہم معنوی ورژننگ کے اصولوں کی پیروی کرتے ہیں اور یہ ریکارڈ برقرار رکھتے ہیں تاکہ صارفین سمجھ سکیں کہ مختلف ورژنز کے درمیان کیا تبدیل ہوا ہے۔

## سیکھنے کے اہداف

اس تبدیلیوں کے ریکارڈ کا جائزہ لے کر آپ:
- نئی خصوصیات اور شامل کیے گئے مواد سے باخبر رہیں گے
- موجودہ دستاویزات میں کی گئی بہتریوں کو سمجھیں گے
- درستگی یقینی بنانے کے لیے بگ فکسز اور اصلاحات کا سراغ رکھیں گے
- وقت کے ساتھ سیکھنے کے مواد کی پیش رفت پر نظر رکھیں گے

## سیکھنے کے نتائج

تبدیلیوں کے ریکارڈ کے اندراجات کا جائزہ لینے کے بعد، آپ یہ کر سکیں گے:
- سیکھنے کے لیے دستیاب نیا مواد اور وسائل شناخت کرنا
- سمجھنا کہ کن حصوں کو اپ ڈیٹ یا بہتر کیا گیا ہے
- تازہ ترین مواد کی بنیاد پر اپنے سیکھنے کے راستے کی منصوبہ بندی کرنا
- آئندہ بہتریوں کے لیے آراء اور تجاویز دینا

## ورژن کی تاریخ

### [Unreleased] - 2026-12-10

#### نمونے کی جدیدکاری اور تصدیق
- درج شدہ azd **1.40.2**, موجودہ مقامی ایپلیکیشن انحصار، اور موجودہ بنیادی ریلیز اور Foundry بنڈل کے کم از کم ورژن کے درمیان فرق۔
- چار مقامی ایپلیکیشنز کو جدید بنایا اور ان کے دستاویزی Azure پر مبنی رویے کی تصدیق کی: Flask CRUD، گیٹ وے/پروڈکٹ کی درخواستیں اور مربوط ٹیلیمیٹری، درست managed identity کے ساتھ SQL پائیدار ذخیرہ کاری، اور گفتگو کی ہسٹری کے ساتھ پاس ورڈ کے بغیر چیٹ۔
- ریٹیل ماڈل کی/ورژن/SKU کی طے شدہ قدروں کو درست کیا اور مکمل شدہ جوابات، عین جوابات، embedding کی شکل، ری ڈائریکٹ اور نجی خرابیوں کے تحفظات کے ساتھ ایک مصنوعی Entra پر مبنی inference checker شامل کیا۔ دستاویزات کے CI میں ریٹیل کے گیارہ رجریشنز Azure اسناد کے بغیر چلتے ہیں۔
- مکمل Bookworm dev-container فیچرز امیج بنائی اور Docker فیچر، اختیاری Node پیکیج کی تنصیب، اور Azure CLI پیکیجنگ کے مسائل درست کیے۔
- دس بیرونی ریپوزٹریز کے ورژن مقرر کیے اور تمام 20 اجزا کے نتائج دستاویز کیے: چار امیجز، دو C# API کمپائلیشنز اور پانچ Java ماڈیول کے بلڈ/ٹیسٹ چیکس مکمل ہوئے؛ نو یونٹس اب بھی رکے ہوئے ہیں۔

#### دستاویزات اور سیکھنے کا راستہ
- لنک کیا [نمونے کی توثیق کا ریکارڈ](examples/VALIDATION.md) کورس اور باب کے ابتدائی صفحات سے، جبکہ تاریخی باب کے جائزوں کو نئے سرے سے چلائے گئے نمونہ چیکس سے الگ رکھا۔
- اپ ڈیٹ کیا [مطالعے کی گائیڈ](resources/study-guide.md) اور ابتدائی افراد کے فوری آغاز کے مواد کو، تاکہ محفوظ شدہ todo ٹیمپلیٹس کے بجائے برقرار رکھے گئے Flask نمونے کا استعمال ہو۔
- چلائی جا سکنے والی مقامی ایپلیکیشنز، ریٹیل کے پلیس ہولڈرز، بیرونی سورس بلڈز، ماڈل inference، اور پروڈکشن کے لیے تیاری کے کام میں فرق واضح کیا۔
- تعیناتی کے پانچ الگ منصوبے، صرف مصنوعی اِن پٹس، پاس ورڈ کے بغیر توثیق، اور صفائی کی واضح ذمہ داری دستاویز کی۔

#### حدود اور رازداری
- سروس کی گنجائش اور سروس کی جانب سے عائد کردہ تعیناتی کی پابندی کے باعث مکمل کثیر خطہ ریٹیل provision کرنا اب بھی ممکن نہیں۔ کامیاب انوینٹری/embedding inference سے پوری ریٹیل ایپلیکیشن کی توثیق نہیں ہوتی۔
- dev-container کی طے شدہ post-create کارروائی میں عوامی PyPI کے TLS مسائل پیش آئے؛ سرٹیفکیٹ کی تصدیق والے واضح mirror راستے نے کامیابی سے کام کیا۔ مراعات یافتہ Docker-in-Docker رن ٹائم اور Codespaces کا انٹرایکٹو آغاز آزمایا نہیں گیا۔
- بیرونی بلڈ چیکس میں صاف عوامی سورس استعمال کیا گیا، اور متبادل عوامی پیکیج ٹرانسپورٹس کو واضح طور پر نشان زد کیا گیا؛ کوئی بیرونی کلاؤڈ تعیناتی، نجی ڈیٹا، محفوظ کردہ API کیز یا پاس ورڈ استعمال نہیں کیے گئے۔
- عوامی ریکارڈز میں نجی اکاؤنٹ/وسائل کے شناخت کنندگان، اینڈ پوائنٹ کی قدریں، ماحول کے ڈمپس، ٹوکنز، ماڈل آؤٹ پٹ اور ویکٹرز شامل نہیں ہیں۔ محفوظ شدہ حوالہ جات اور تبدیلیوں کے ریکارڈ کے پرانے اندراجات تاریخی ہیں، موجودہ تعیناتی کی سفارشات نہیں۔
- الگ سے منظور شدہ ریٹیل صفائی مکمل ہے، اور وسائل کے گروپ کی عدم موجودگی کی واضح تصدیق کی گئی ہے۔ مخصوص چیٹ Foundry گروپ موجود اور برقرار ہے؛ اصل عارضی گروپس اور غیر استعمال شدہ متبادل گروپ موجود نہیں ہیں۔ کسی حذف کی درخواست دوبارہ جمع نہیں کی گئی، اور نہ ہی کوئی غیر متعلقہ وسیلہ حذف کیا گیا یا soft-delete purge کیا گیا۔

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry extension 1.0 اب عمومی دستیابی میں ہے

یہ `microsoft.foundry` 1.0 بنڈل **جاری اور عمومی طور پر دستیاب ہے**, جیسا کہ اعلان کیا گیا [5 نومبر 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). اب یہ کورس آنے والی ریلیز کے بجائے جاری شدہ GA ورک فلو سکھاتا ہے۔ AZD کے ساتھ آغاز کریں **1.37.0 یا اس کے بعد کے ورژن** اور `azd ext install microsoft.foundry`.

#### کورس کی اس اپ ڈیٹ میں دستیاب
- انگریزی رہنمائی GA بنڈل کو تنصیب کا طے شدہ راستہ بناتی ہے اور اس کی آزادانہ ورژننگ والی سات بنیادی extensions کی وضاحت کرتی ہے۔
- ایک [میزبانی شدہ ایجنٹ کی مرحلہ وار رہنمائی](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) upstream Python Agent Framework Responses API نمونے، موجودہ uv، Python 3.13 یا اس کے بعد کے ورژن، نئے/یا موجودہ پروجیکٹ کا انتخاب، ماڈل کا دوبارہ استعمال، اور جائزے کا احاطہ کرتی ہے `azure.yaml`.
- مقامی سے کلاؤڈ تک کا ورک فلو Agent Inspector کے ذریعے ٹیسٹنگ، Azure پر مبنی model-call اخراجات، ریموٹ کوڈ بلڈز، تعینات شدہ invocation، کلاؤڈ ٹریسنگ، تعیناتی کا پیش منظر، لاگز اور تشخیص کا احاطہ کرتا ہے۔
- علیحدہ evaluation رہنمائی میں ڈیٹاسیٹس تیار کرنا اور ان کا جائزہ لینا/روبرکس، نامزد evaluation ترتیب دینا، اثاثے رجسٹر کرنا، اور نتائج کا معائنہ کرنا شامل ہے۔ پرانی evaluation/optimization ہدایات منتقلی کی تاریخ ہیں، موجودہ ریلیز کی بنیاد نہیں۔
- Foundry CI/CD رہنمائی میں runner extension کی تنصیب، توثیق شدہ تعیناتی، evaluation اثاثوں تک/رسائی، اور معیار کی واضح شرط شامل ہے۔
- صفائی کی رہنمائی نئے بنائے گئے اور دوبارہ استعمال کیے گئے Foundry پروجیکٹس میں فرق واضح کرتی ہے۔ ورکشاپ اپنے مخصوص نمونے کے ٹیسٹس کی جگہ لیے بغیر علیحدہ GA مشق کا لنک دیتی ہے۔
- کورس کی نیویگیشن، سیکھنے کے مقاصد، سیٹ اپ کی پیشگی شرائط، چیٹ شیٹ، اکثر پوچھے گئے سوالات، اور مطالعے کی گائیڈ GA ورک فلو کی عکاسی کرتے ہیں۔ تیار کردہ تراجم میں دستی ترمیم نہیں کی جاتی۔

#### جائزے کا دائرہ
- GA کے اعلان، منسلک Microsoft Learn رہنمائی، اور upstream نمونے کی ترتیب پر مبنی۔ Azure کے حقیقی وسائل بنانا، تعیناتی، ماڈل invocation یا evaluation نہیں کی گئی۔
- بنڈل کا GA ہونا ہر اختیاری فیچر، آزاد extension یا SDK کے GA ہونے کا مطلب نہیں، اور نہ ہی یہ مثالوں کو پروڈکشن کے لیے مصدقہ قرار دیتا ہے۔

### [v3.24.0]- 2026-11-04

#### درست کیا گیا
- انگریزی کورس کی نیویگیشن، منتقل شدہ صفحات کے راستے، غائب anchors اور فرسودہ بیرونی حوالہ جات درست کیے، جن میں باب 2 کا production AI گائیڈ کا لنک بھی شامل ہے۔
- موجودہ رہنمائی کا شائع شدہ AZD 1.37.2، agents 1.0.0-beta.23، اور evaluations 1.0.0-beta.2 سے موازنہ کیا۔ الگ `azd ai eval` ورک فلو اور optimization ترتیب کی منتقلی دستاویزی شکل میں دی۔
- غیر معاون CLI flags، توثیق کی حدود، سادہ متن میں موجود ماحول کی/سیکرٹ سے متعلق رہنمائی، انفراسٹرکچر اپ ڈیٹس، ماڈل کی ترتیب، اور تباہ کن بحالی کی مثالیں درست کیں۔
- موجودہ AI Agents نمونے کے مطابق ورکشاپ کو تازہ کیا، جس میں اصل hooks، ترتیب کے اِن پٹس، evaluation ٹیسٹس، red-teaming کے ابتدائی مقامات، اور observability شامل ہیں۔
- مثالوں کے نفاذ سے متعلق دعوے درست کیے اور متعلقہ ایپلیکیشن کے/انفراسٹرکچر/کی ترتیب کے مسائل حل کیے۔ ریٹیل آرکیٹیکچر کے مواد کو واضح طور پر مکمل طور پر کام کرنے والی ایپلیکیشن سے الگ رکھا گیا ہے۔
- CodeQL زبانوں کی میٹرکس بحال کی، dev container کے لیے معاون Node.js 24 منتخب کیا، اور سیٹ اپ کے validators کو ناکام ورژن کمانڈز کی اطلاع دینے کے قابل بنایا۔

#### شامل کیا
- صرف انگریزی کے لیے آف لائن لنک/اینکر چیکر، رجریشن ٹیسٹس، اور دستاویزات کا ایسا ورک فلو جو ورکشاپ کو strict mode میں بھی بناتا ہے۔ تیار کردہ تراجم اور ترجمہ شدہ تصاویر خارج ہیں۔

#### توثیق کا دائرہ
- سورس، syntax، ترتیب، مقامی رویے اور نیٹ ورک لنکس کے چیکس سے Azure پر حقیقی تعیناتی کی صلاحیت، کوٹا، RBAC، خطے میں ماڈل کی دستیابی، بلنگ، سکیورٹی کی تعمیل یا پروڈکشن کی تیاری ثابت نہیں ہوتی۔
- ذیل کے پرانے اندراجات تاریخی ریکارڈ ہیں، موجودہ کمانڈ یا ریلیز کی ہدایات نہیں۔

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 کی تازہ کاری: ورژن کی مطابقت اپ ڈیٹ
**یہ ورژن کورس کی دوبارہ توثیق کرتا ہے، اس کے مطابق `azd` `1.27.1` (جولائی 2026 کی تازہ ترین مستحکم ریلیز) اور موجودہ پیش نظارہ AI agent extension `azure.ai.agents` `1.0.0-beta.5`، اور 1.26.0، 1.27.0، اور 1.27.1 ریلیزز کے بعد ہر "validated against" بینر کو تازہ کرتا ہے.**

#### تبدیل کیا گیا
- **✅ توثیق کی بنیاد اپ ڈیٹ کی** سے `azd 1.25.6` (جون 2026) تک `azd 1.27.1` (جولائی 2026) مرکزی README، تمام بابوں کے README، باب 1 کے dev-container سبق (میں پن شدہ ورژن کی مثالوں سمیت)، باب 4 کے custom-templates سبق، باب 5 کے multi-agent سبق، اور ورکشاپ کی دستاویزات میں
- **🤖 باب 2 کی بنیاد تازہ کی** سے `azd 1.23.12` (مارچ 2026) تک `azd 1.27.1` میں `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`، اور توثیقی نوٹس کی تاریخیں 2026-07-13 پر اپ ڈیٹ کی گئیں `microsoft-foundry-integration.md`؛ توثیقی نوٹس کی تاریخیں 2026-07-13 پر اپ ڈیٹ کی گئیں
- **🧩 AI agent extension کا ورژن بڑھایا** سے `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` موجودہ `1.0.0-beta.5` ریلیز تک، باب 2 کے README اور `agents.md`
- **🧪 ورکشاپ کی توثیقی مثال کا** (`azd version` آؤٹ پٹ) اپ ڈیٹ کیا گیا `1.27.1`

#### متعلقہ azd ریلیزز کے بارے میں نوٹس (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Azure Functions on Flex Consumption کے لیے Go سپورٹ، `azd config sub-filter` ہر tenant کے لیے subscription filters، خود کفیل extension bundles (`azd x pack --bundle`)، اور `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Azure AI Foundry پروجیکٹس کے ماڈلز بنائیں/agents براہ راست `azure.yaml` (Bicep کے بغیر/Terraform کے بغیر init)، App Service کے لیے کنٹینر تعیناتی سپورٹ (`host: appservice` + `language: docker`)، براہ راست `-s/--source` کے لیے `azd extension` کمانڈز، اور `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` کے لیے flag `azd extension install`، کیٹلاگ میں فرسودہ ماڈلز خارج/کوٹا کے سوالات میں بطور ڈیفالٹ، اور کئی بگ فکسز

#### اپ ڈیٹ کی گئی فائلیں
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

#### ابتدائی افراد کے لیے خلا پُر کرنا #2: ٹیمپلیٹ کی تصنیف، Dev Containers، Pulumi، Azure DevOps، Service Principals، اور مزید
**یہ ورژن azd-coverage تجزیے سے سامنے آنے والے باقی درمیانی درجے کے خلا پُر کرتا ہے: اپنا ٹیمپلیٹ تصنیف اور شائع کرنے کا طریقہ، قابلِ تکرار dev-container/اور Codespaces ماحول، Pulumi انفراسٹرکچر فراہم کنندہ، Azure DevOps CI/CD کی مرحلہ وار رہنمائی، service-principal توثیق، میزبان کے انتخاب سے متعلق رہنمائی (AKS/Spring Apps), `azd restore`/`azd package` کی وضاحتیں، hook کی خرابیوں سے نمٹنا، اور ٹیم کے/مشترکہ ماحول کے طریقے.**

#### شامل کیا گیا
- **🧱 باب 4 کا نیا سبق** `docs/chapter-04-infrastructure/custom-templates.md` — اپنا azd ٹیمپلیٹ تصنیف کرنا: مطلوبہ ساخت (`azure.yaml`, `infra/`, `src/`)، `metadata.template` فیلڈ، کے ذریعے انفراسٹرکچر کے پیرامیٹرز `uniqueString()` resource ٹوکن اور `azd-env-name` ٹیگ، مقامی طور پر ٹیسٹنگ `azd init --template <local-path>`، GitHub پر اشاعت، اور Awesome AZD گیلری میں جمع کرانا
- **📦 باب 1 کا نیا سبق** `docs/chapter-01-foundation/dev-containers.md` — Dev Containers اور GitHub Codespaces کے ساتھ قابلِ تکرار azd ماحول: ایک کم سے کم `.devcontainer/devcontainer.json` سرکاری `ghcr.io/azure/azure-dev/azd` فیچر، زبان کے لحاظ سے مخصوص فیچرز، `docker-in-docker` کنٹینر میزبانوں کے لیے، اور `azd auth login --use-device-code` ریموٹ سائن اِن کے لیے
- **🧩 azd کے ساتھ Pulumi** میں سیکشن `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`، Pulumi فولڈر کی ترتیب، azd ماحول سے منسلک stacks، مطلوبہ outputs/ٹیگنگ، اور یکساں `azd up` / `azd down` ورک فلو
- **🎯 میزبان کے انتخاب سے متعلق رہنمائی** میں `docs/chapter-04-infrastructure/provisioning.md` — ان کا ابتدائی افراد کے لیے آسان موازنہ `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`، اور `springapp`اس رہنمائی کے ساتھ کہ AKS یا Azure Spring Apps کب منتخب کریں
- **🛠️ Azure DevOps CI/CD کی مرحلہ وار رہنمائی** میں `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`، workload identity federation کے ساتھ service connection (OIDC)، تیار کردہ `azure-dev.yml`، اور variable-group کی ترتیب
- **🔑 Service Principals (پیٹرن 4)** میں شامل کیا گیا `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`، غیر انٹرایکٹو `azd auth login` client secret کے ساتھ، بمقابلہ federated/OIDC اسناد، ان کے استعمال کا موقع، اور اسناد کو محفوظ رکھنے کا طریقہ
- **🪝 Hook کی خرابیوں سے نمٹنا** ذیلی سیکشن `docs/chapter-04-infrastructure/deployment-guide.md` میں — exit codes اور `set -e`, `continueOnError`، hooks کی علیحدہ طور پر ٹیسٹنگ `azd hooks run`، آپریٹنگ سسٹم کے لحاظ سے مخصوص shells، اور `--debug`
- **👥 ٹیم کے / مشترکہ ماحول** سیکشن `docs/chapter-03-configuration/configuration.md` میں — کیا چیز `.azure/`میں رہتی ہے، کن چیزوں کو gitignore کرنا ہے، ہر ڈویلپر کے ماحول، `azd env list`/`select`، اور CI/CD میں ماحول کی قدریں فراہم کرنا
- **🧰 `azd restore` اور توسیع کی گئی `azd package`** میں وضاحتیں `resources/cheat-sheet.md` — انحصار بحال کرنا اور تعیناتی کے بغیر قابلِ تعیناتی artifact بنانا

#### تبدیلیاں
- **🧭 باب 4 کے اسباق کا جدول** نئے "اپنا ٹیمپلیٹ خود بنائیں" سبق کو شامل کرنے کے لیے اپ ڈیٹ کیا گیا (سبق 3)
- **🧭 باب 1 کے اسباق کا جدول** نئے "Dev Containers & Codespaces" سبق کو شامل کرنے کے لیے اپ ڈیٹ کیا گیا (سبق 5)؛ نیویگیشن فُٹرز کو آپس میں جوڑا گیا `bring-your-own-app.md` اور `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### ابتدائی افراد کے لیے خلا پُر کرنے والا سبق: عملی ملٹی ایجنٹ سبق، "اپنی ایپ لائیں،" Terraform، اور CI/CD کی مرحلہ وار رہنمائی
**یہ ورژن دو نئے عملی اسباق شامل کرکے ابتدائی افراد کے لیے مکمل رہنما میں موجود سب سے بڑے خلا پُر کرتا ہے (قابلِ تعیناتی ملٹی ایجنٹ مرحلہ وار رہنمائی اور موجودہ ایپ میں azd شامل کرنا)، ابتدائی افراد کے لیے hooks کا تعارف، azd کے ساتھ Terraform کا سیکشن، GitHub Actions پائپ لائن کی مرحلہ وار رہنمائی، نئی پیش منظر توسیعات کی وضاحت، اور تعیناتی کی تصدیق کی واضح چیک لسٹ.**

#### شامل کیا گیا
- **🤝 باب 5 کا نیا سبق** `docs/chapter-05-multi-agent/multi-agent-basics.md` — دو ایجنٹس کی مکمل عملی، قابلِ تعیناتی رہنمائی (آرکیسٹریٹر + ماہرین) ایک حقیقی ٹیمپلیٹ استعمال کرتے ہوئے (`contoso-creative-writer`)، جس میں بتایا گیا ہے کہ ملٹی ایجنٹ کب استعمال کرنا ہے، `azd up` ورک فلو، تعینات کردہ وسائل کو سمجھنا، ایجنٹس کے درمیان ٹریسنگ، تخصیص، اور صفائی
- **📦 باب 1 کا نیا سبق** `docs/chapter-01-foundation/bring-your-own-app.md` — موجودہ پروجیکٹ میں azd شامل کرنے کا طریقہ، بذریعہ `azd init` ("موجودہ ڈائریکٹری میں موجود کوڈ استعمال کریں")کو سمجھنا `azure.yaml` اور `infra/`, `azd infra generate`، ہوسٹ کی شناخت، اور اس کے ذریعے تعیناتی `azd up`
- **🌐 azd کے ساتھ Terraform** سیکشن شامل کیا گیا `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` کنفیگریشن، `.tf` فولڈر کی ترتیب، مطلوبہ `AZURE_*` آؤٹ پٹس اور `azd-env-name` ٹیگنگ، نیز یکساں `azd up` / `azd down` ورک فلو (اس خلا کو پُر کرتا ہے کہ Terraform کی معاونت کا دعویٰ کیا گیا تھا، لیکن صرف Bicep دکھایا گیا تھا)
- **⚙️ GitHub Actions کی مرحلہ وار رہنمائی** میں `docs/chapter-08-production/production-ai-practices.md` — GitHub ریپو سے خودکار تعیناتیوں تک: `azd pipeline config`، OIDC فیڈریٹڈ اسناد (محفوظ کردہ راز کے بغیر)، تیار کردہ `azure-dev.yml`، اور راز بمقابلہ متغیرات کی رہنمائی
- **🪝 ابتدائی افراد کے لیے "hooks سے نئے ہیں؟" کا تعارف** میں `docs/chapter-04-infrastructure/deployment-guide.md` — hook کیا ہے، hook مراحل کا جدول، ایک سادہ پہلا hook، اور hooks کو دستی طور پر چلانا بذریعہ `azd hooks run`
- **✅ "اپنی تعیناتی کی تصدیق کریں" چیک لسٹ** مرحلہ 5 میں شامل کی گئی `docs/chapter-01-foundation/first-project.md` — اسموک ٹیسٹ، ہیلتھ اینڈپوائنٹ کی جانچ، اور کامیابی کے واضح معیار
- **🧩 نئی پیش منظر توسیعات کی وضاحت** `azure.ai.skills` اور `azure.ai.connections` (یہ کیا ہیں اور انہیں کب استعمال کرنا چاہیے) میں `docs/chapter-08-production/production-ai-practices.md`

#### تبدیلیاں
- **🧭 باب 5 کے اسباق کا جدول** درست کیا گیا: `multi-agent-basics.md` اب سبق 1 ہے (واحد مکمل طور پر عملی سبق)، واضح طور پر بتایا گیا ہے کہ سبق 2 باب 6 میں ہے، اور Retail منظرنامہ ایک آرکیٹیکچر بلیوپرنٹ ہے، ایک کمانڈ والا ٹیمپلیٹ نہیں
- **🧭 باب 1 کے اسباق کا جدول** اب اس میں نیا "اپنی ایپ لائیں" سبق شامل ہے (سبق 4)
- **🔗 نیویگیشن فُٹرز** اپ ڈیٹ کیے گئے: `first-project.md` اب آگے اس سے منسلک ہے `bring-your-own-app.md`

#### درست کیا گیا
- **🧱 "دعویٰ کیا گیا مگر موجود نہیں" والا Terraform خلا پُر کیا گیا** — کورس میں پہلے Terraform کی معاونت کا حوالہ تھا، مگر اسے دکھایا نہیں گیا تھا
- **🔀 باب 5 کے گمراہ کن باہمی روابط درست کیے گئے** جن سے یہ تاثر ملتا تھا کہ مکمل ملٹی ایجنٹ نفاذ موجود ہے، حالانکہ صرف آرکیٹیکچر بلیوپرنٹ تھا

#### اپ ڈیٹ کی گئی فائلیں
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(نیا)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(نیا)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### AZD 1.25.6 کی تازہ کاری، ایجنٹ لائف سائیکل کے مکمل کمانڈز اور Aspire کی نئی برانڈنگ
**یہ ورژن کورس کی دوبارہ توثیق کرتا ہے `azd` `1.25.6` (جون 2026) اور `azure.ai.agents` `0.1.40-preview` ایکسٹینشن کے مطابق، AI کی رہنمائی کو "ایجنٹ کا خاکہ بنائیں" سے بڑھا کر ایجنٹ کے مکمل لائف سائیکل تک پھیلاتا ہے (ٹیسٹ → جائزہ → بہتری → معائنہ → حذف)، نئی `azure.ai.skills` اور `azure.ai.connections` پیش منظر توسیعات کو نمایاں کرتا ہے، اور ".NET Aspire" سے "Aspire" تک پروڈکٹ کی نئی برانڈنگ کا ذکر کرتا ہے.**

#### شامل کیا گیا
- **🔁 ایجنٹ کے مکمل لائف سائیکل کی رہنمائی** دستاویزات میں ابتدائی افراد اور AI انجینئرز کے لیے:
  - `docs/chapter-01-foundation/azd-basics.md` — لائف سائیکل کا جدول (خاکہ بنائیں → ٹیسٹ کریں → پیمائش کریں → بہتر بنائیں → معائنہ کریں → صفائی کریں) ایکسٹینشنز اور AI کمانڈز کے سیکشن میں شامل کیا گیا
  - `docs/chapter-08-production/production-ai-practices.md` — نیا "ایجنٹ لائف سائیکل کا انتظام" سیکشن، جس میں شامل ہیں `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`، اور `delete --force`
  - `resources/cheat-sheet.md` — AI ایجنٹ کمانڈز کو ان کے ساتھ وسعت دی گئی `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`، اور `delete --force`
- **🧩 نئی پیش منظر توسیعات** دستاویزی شکل میں شامل: `azure.ai.skills` (دوبارہ قابلِ استعمال ایجنٹ اسکلز) اور `azure.ai.connections` (Foundry کنکشنز) ایکسٹینشنز کے جدول اور چیٹ شیٹ میں شامل کیے گئے
- **⏱️ رسپانس ٹائمنگ کی رہنمائی** — `azd ai agent invoke` مثالوں میں اب بتایا گیا ہے کہ یہ کل تاخیر اور پہلے بائٹ تک کا وقت دکھاتا ہے
- **📌 ورژن بینر** روٹ README میں، جو سیکھنے والوں کو رہنمائی دیتا ہے `azd version` اور `azd upgrade`

#### تبدیلیاں
- **✅ توثیق کی بنیاد اپ ڈیٹ کی گئی** سے `azd 1.23.12` (مارچ 2026) تک `azd 1.25.6` (جون 2026) تمام بابوں کے README اور ورکشاپ دستاویزات میں
- **🤖 باب 2 کا ایکسٹینشن نوٹ** اس سے اپ ڈیٹ کیا گیا `azure.ai.agents` `0.1.18-preview` تک `0.1.40-preview`
- **🧪 ورکشاپ کی توثیق کی مثال کا** (`azd version` آؤٹ پٹ) اپ ڈیٹ کرکے یہ کیا گیا `1.25.6`
- **🧭 README کا "azd میں آج کیا نیا ہے"** ایجنٹ کے مکمل لائف سائیکل، نئی AI توسیعات، اور حالیہ استعمالی بہتریوں کو نمایاں کرنے کے لیے تازہ کیا گیا (`azd init` آئیڈیمپوٹینسی، `azd auth login` پرانے ٹوکنز صاف کرنا، `azd tool` پہلی بار چلانے کا پرامپٹ)
- **📖 باب 2 کا agents.md (آپشن 4)** اب سیکھنے والوں کو تعیناتی کے بعد کے لائف سائیکل کمانڈز کی طرف رہنمائی کرتا ہے، بجائے اس کے کہ رہنمائی یہیں ختم ہو `azd up`

#### درست کیا گیا
- **🏷️ پروڈکٹ کا نام** — Aspire کی نئی برانڈنگ کا نوٹ شامل کیا گیا (".NET Aspire" اب صرف "Aspire" کہلاتا ہے)؛ azd کی Aspire معاونت میں کوئی تبدیلی نہیں
- **🔎 براہِ راست ریلیز کی توثیق** Azure Developer CLI کی ریلیز فیڈ سے تصدیق کی گئی: مستحکم CLI `1.25.6` (2026-06-12) اور `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### اپ ڈیٹ کی گئی فائلیں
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

#### ابتدائی افراد کی آن بورڈنگ کی وضاحت، سیٹ اپ کی توثیق اور AZD کمانڈز کی آخری صفائی
**یہ ورژن AZD 1.23 کی توثیقی جانچ کے بعد ابتدائی افراد پر مرکوز دستاویزی جائزہ پیش کرتا ہے: یہ AZD کو پہلے رکھنے والی توثیق کی رہنمائی واضح کرتا ہے، مقامی سیٹ اپ کی توثیق کے اسکرپٹس شامل کرتا ہے، اہم کمانڈز کی براہِ راست AZD CLI کے مقابل تصدیق کرتا ہے، اور تبدیلیوں کے ریکارڈ سے باہر انگریزی ماخذ کے آخری متروک کمانڈ حوالوں کو ہٹاتا ہے.**

#### شامل کیا گیا
- **🧪 ابتدائی افراد کے سیٹ اپ کی توثیق کے اسکرپٹس** کے ساتھ `validate-setup.ps1` اور `validate-setup.sh` تاکہ سیکھنے والے باب 1 شروع کرنے سے پہلے مطلوبہ ٹولز کی تصدیق کر سکیں
- **✅ سیٹ اپ کی توثیق کے ابتدائی مراحل** روٹ README اور باب 1 کے README میں، تاکہ گم شدہ پیشگی ضروریات کا پتا چل جائے، اس سے پہلے کہ `azd up`

#### تبدیلیاں
- **🔐 ابتدائی افراد کے لیے توثیق کی رہنمائی** اب مستقل طور پر اسے `azd auth login` AZD ورک فلو کے لیے بنیادی طریقہ قرار دیتی ہے، جبکہ `az login` کو اختیاری بتایا گیا ہے، سوائے اس صورت میں جب Azure CLI کمانڈز براہِ راست استعمال ہوں
- **📚 باب 1 کا آن بورڈنگ سلسلہ** اب سیکھنے والوں کو انسٹالیشن، توثیق، اور پہلی تعیناتی کے مراحل سے پہلے اپنے مقامی سیٹ اپ کی توثیق کرنے کی ہدایت دیتا ہے
- **🛠️ توثیق کار کے پیغامات** اب AZD تک محدود ابتدائی راستے کے لیے لازمی تقاضوں اور Azure CLI کی اختیاری تنبیہات میں واضح فرق کرتے ہیں
- **📖 کنفیگریشن، خرابیوں کا ازالہ، اور مثالوں کی دستاویزات** اب مطلوبہ AZD توثیق اور اختیاری Azure CLI سائن اِن میں فرق واضح کرتی ہیں، جہاں پہلے دونوں کو سیاق و سباق کے بغیر پیش کیا گیا تھا

#### درست کیا گیا
- **📋 انگریزی ماخذ میں باقی کمانڈ حوالہ جات** موجودہ AZD صورتوں کے مطابق اپ ڈیٹ کیے گئے، بشمول `azd config show` چیٹ شیٹ میں اور `azd monitor --overview` جہاں Azure Portal کے جائزے سے متعلق رہنمائی مطلوب تھی
- **🧭 باب 1 میں ابتدائی افراد سے کیے گئے دعوے** اس لیے نرم کیے گئے کہ تمام ٹیمپلیٹس اور Azure وسائل میں یقینی طور پر غلطی سے پاک یا رول بیک رویے کا حد سے زیادہ وعدہ نہ ہو
- **🔎 براہِ راست CLI توثیق** موجودہ معاونت کی تصدیق کی گئی برائے `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`، اور `azd down --force --purge`

#### اپ ڈیٹ کی گئی فائلیں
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

#### AZD 1.23.12 کی توثیق، ورکشاپ کے ماحول میں توسیع اور AI ماڈل کی تازہ کاری
**یہ ورژن دستاویزات کی توثیقی جانچ کرتا ہے `azd` `1.23.12`، پرانی AZD کمانڈ مثالوں کو اپ ڈیٹ کرتا ہے، AI ماڈل کی رہنمائی کو موجودہ طے شدہ اختیارات کے مطابق تازہ کرتا ہے، اور ورکشاپ کی ہدایات کو GitHub Codespaces سے آگے بڑھا کر dev containers اور مقامی کلونز کی معاونت بھی شامل کرتا ہے.**

#### شامل کیا گیا
- **✅ بنیادی ابواب اور ورکشاپ کی دستاویزات میں توثیق کے نوٹس** تاکہ نئے یا پرانے CLI ورژنز استعمال کرنے والے سیکھنے والوں کے لیے آزمودہ AZD بنیاد واضح ہو
- **⏱️ تعیناتی کے ٹائم آؤٹ کی رہنمائی** طویل دورانیے والی AI ایپ تعیناتیوں کے لیے جو استعمال کرتی ہیں `azd deploy --timeout 1800`
- **🔎 ایکسٹینشن کے معائنے کے مراحل** کے ساتھ `azd extension show azure.ai.agents` AI ورک فلو کی دستاویزات میں
- **🌐 ورکشاپ کے ماحول سے متعلق وسیع تر رہنمائی** جس میں GitHub Codespaces، dev containers، اور MkDocs کے ساتھ مقامی کلونز شامل ہیں

#### تبدیلیاں
- **📚 بابوں کے تعارفی README** اب مستقل طور پر توثیق کا ذکر کرتے ہیں `azd 1.23.12` فاؤنڈیشن، کنفیگریشن، انفراسٹرکچر، ملٹی ایجنٹ، تعیناتی سے پہلے، خرابیوں کا ازالہ، اور پروڈکشن کے حصوں میں
- **🛠️ AZD کمانڈ کے حوالے** تمام دستاویزات میں موجودہ صورتوں کے مطابق اپ ڈیٹ کیے گئے:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` یا `azd env get-value(s)` سیاق و سباق کے مطابق
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` جہاں Application Insights کے جائزے سے متعلق رہنمائی مطلوب ہو
- **🧪 پیش منظر فراہم کرنے کی مثالیں** موجودہ معاونت یافتہ استعمال کے مطابق سادہ کی گئیں، مثلاً `azd provision --preview` اور `azd provision --preview -e production`
- **🧭 ورکشاپ کا سلسلہ** اپ ڈیٹ کیا گیا تاکہ سیکھنے والے Codespaces، dev container، یا مقامی کلون میں لیبز مکمل کر سکیں، بجائے اس کے کہ Codespaces کو واحد ماحول فرض کیا جائے
- **🔐 توثیق کی رہنمائی** اب ترجیح دیتی ہے `azd auth login` AZD ورک فلو کے لیے، جبکہ `az login` کو اختیاری قرار دیا گیا ہے جب Azure CLI کمانڈز براہِ راست استعمال ہوں

#### درست کیا گیا
- **🪟 Windows کی انسٹالیشن کمانڈز** موجودہ کے مطابق یکساں کی گئیں `winget` انسٹالیشن گائیڈ میں پیکیج کے حروف کی صورت
- **🐧 Linux کی انسٹالیشن سے متعلق رہنمائی** غیر معاون ڈسٹرو مخصوص ہدایات سے بچنے کے لیے درست کی گئی `azd` پیکیج مینیجر کی ہدایات، اور جہاں مناسب ہو وہاں ریلیز اثاثوں کی طرف رہنمائی
- **📦 اے آئی ماڈل کی مثالیں** پرانے ڈیفالٹس، جیسے `gpt-35-turbo` اور `text-embedding-ada-002` موجودہ مثالوں سے تازہ کی گئیں، جیسے `gpt-4.1-mini`, `gpt-4.1`، اور `text-embedding-3-large`
- **📋 تعیناتی اور تشخیص کے اقتباسات** لاگز، اسکرپٹس، اور خرابیوں کے ازالے کے مراحل میں موجودہ ماحول اور اسٹیٹس کمانڈز استعمال کرنے کے لیے درست کیے گئے
- **⚙️ GitHub Actions کی رہنمائی** سے `Azure/setup-azd@v1.0.0` میں اپ ڈیٹ کی گئی `Azure/setup-azd@v2`
- **🤖 MCP/Copilot رضامندی کی رہنمائی** سے `azd mcp consent` میں اپ ڈیٹ کی گئی `azd copilot consent list`

#### بہتر بنایا گیا
- **🧠 اے آئی باب کی رہنمائی** اب پیش نظارہ سے متاثر ہونے والے رویے کی بہتر وضاحت کرتی ہے، `azd ai` کرایہ دار کے لحاظ سے لاگ اِن، ایکسٹینشن کا موجودہ استعمال، اور ماڈل کی تعیناتی سے متعلق تازہ سفارشات
- **🧪 ورکشاپ کی ہدایات** اب عملی لیبز کے لیے زیادہ حقیقت پسندانہ ورژن کی مثالیں اور ماحول سیٹ اپ کی زیادہ واضح زبان استعمال کرتی ہیں
- **📈 پروڈکشن اور خرابیوں کے ازالے کی دستاویزات** اب موجودہ نگرانی، فال بیک ماڈل، اور لاگت کے درجوں کی مثالوں سے بہتر طور پر ہم آہنگ ہیں

#### اپ ڈیٹ کی گئی فائلیں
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

#### AZD AI CLI کمانڈز، مواد کی توثیق اور ٹیمپلیٹ کی توسیع
**اس ورژن میں شامل ہیں `azd ai`, `azd extension`، اور `azd mcp` تمام اے آئی سے متعلق ابواب میں کمانڈز کی کوریج، agents.md میں ٹوٹے ہوئے لنکس اور فرسودہ کوڈ کی اصلاح، چیٹ شیٹ کی تازہ کاری، اور توثیق شدہ وضاحتوں اور نئے Azure AI AZD ٹیمپلیٹس کے ساتھ Example Templates سیکشن کی مکمل نظرثانی.**

#### شامل کیا گیا
- **🤖 AZD AI CLI کی کوریج** 7 فائلوں میں (جو پہلے صرف باب 8 میں تھی):
  - `docs/chapter-01-foundation/azd-basics.md` — "Extensions and AI Commands" کا نیا سیکشن، جس میں تعارف ہے `azd extension`, `azd ai agent init`، اور `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — اختیار 4: `azd ai agent init` تقابلی جدول کے ساتھ (ٹیمپلیٹ بمقابلہ مینی فیسٹ طریقۂ کار)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — "AZD Extensions for Foundry" اور "Agent-First Deployment" ذیلی حصے
  - `docs/chapter-05-multi-agent/README.md` — Quick Start اب ٹیمپلیٹ اور مینی فیسٹ پر مبنی، دونوں تعیناتی کے طریقے دکھاتا ہے
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Deploy سیکشن میں اب شامل ہے `azd ai agent init` اختیار
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — "AZD AI Extension Commands for Diagnostics" ذیلی سیکشن
  - `resources/cheat-sheet.md` — "AI & Extensions Commands" کا نیا سیکشن، جس میں شامل ہیں `azd extension`, `azd ai agent init`, `azd mcp`، اور `azd infra generate`
- **📦 نئے AZD AI مثال کے ٹیمپلیٹس** میں `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — Blazor WebAssembly، Semantic Kernel، اور وائس چیٹ سپورٹ کے ساتھ .NET RAG چیٹ
  - **azure-search-openai-demo-java** — ACA کے ساتھ Langchain4J استعمال کرنے والی Java RAG چیٹ/AKS تعیناتی کے اختیارات
  - **contoso-creative-writer** — Azure AI Agent Service، Bing Grounding، اور Prompty استعمال کرنے والی متعدد ایجنٹس پر مبنی تخلیقی تحریر کی ایپ
  - **serverless-chat-langchainjs** — Azure Functions + LangChain.js + Cosmos DB کے ذریعے سرور لیس RAG، جس میں Ollama کے ساتھ مقامی ڈیولپمنٹ کی سہولت ہے
  - **chat-with-your-data-solution-accelerator** — ایڈمن پورٹل، Teams انضمام، اور PostgreSQL کے ساتھ انٹرپرائز RAG ایکسلریٹر/Cosmos DB کے اختیارات
  - **azure-ai-travel-agents** — .NET، Python، Java، اور TypeScript میں سرورز کے ساتھ متعدد ایجنٹس کی MCP آرکیسٹریشن کی ریفرنس ایپ
  - **azd-ai-starter** — کم سے کم Azure AI انفراسٹرکچر کا Bicep اسٹارٹر ٹیمپلیٹ
  - **🔗 Awesome AZD AI Gallery کا لنک** — اس کا حوالہ [awesome-azd AI گیلری](https://azure.github.io/awesome-azd/?tags=ai) (80 سے زیادہ ٹیمپلیٹس)

#### درست کیا گیا
- **🔗 agents.md کی نیویگیشن**: پچھلے/اور اگلے لنکس اب باب 2 کے README اسباق کی ترتیب سے مطابقت رکھتے ہیں (Microsoft Foundry انضمام → ایجنٹس → اے آئی ماڈل کی تعیناتی)
- **🔗 agents.md کے ٹوٹے ہوئے لنکس**: `production-ai-practices.md` درست کیے گئے `../chapter-08-production/production-ai-practices.md` (3 مقامات)
- **📦 agents.md کا فرسودہ کوڈ**: کی جگہ `opencensus` استعمال کیا گیا `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 agents.md کی غلط API**: منتقل کی گئی `max_tokens` سے `create_agent()` میں `create_run()` کے طور پر `max_completion_tokens`
- **🔢 agents.md میں ٹوکنز کی گنتی**: تقریبی `len//4` تخمینے کی جگہ استعمال کیا گیا `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: سروسز کو "Cognitive Search + App Service" سے درست کرکے "Azure AI Search + Azure Container Apps" کیا گیا (اکتوبر 2024 میں ڈیفالٹ ہوسٹ تبدیل ہوا)
- **contoso-chat**: تفصیل کو Azure AI Foundry + Prompty کا حوالہ دینے کے لیے اپ ڈیٹ کیا گیا، جو ریپو کے اصل عنوان اور ٹیکنالوجی اسٹیک سے مطابقت رکھتا ہے

#### ہٹایا گیا
- **ai-document-processing**: غیر فعال ٹیمپلیٹ کا حوالہ ہٹایا گیا (ریپو AZD ٹیمپلیٹ کے طور پر عوامی طور پر دستیاب نہیں)

#### بہتر بنایا گیا
- **📝 agents.md کی مشقیں**: مشق 1 میں اب متوقع آؤٹ پٹ اور `azd monitor` مرحلہ دکھایا گیا ہے؛ مشق 2 میں مکمل `FunctionTool` رجسٹریشن کوڈ شامل ہے؛ مشق 3 میں مبہم رہنمائی کی جگہ واضح `prepdocs.py` کمانڈز دی گئی ہیں
- **📚 agents.md کے وسائل**: دستاویزات کے لنکس کو موجودہ Azure AI Agent Service دستاویزات اور فوری آغاز کی ہدایات سے اپ ڈیٹ کیا گیا
- **📋 agents.md کا اگلے مراحل کا جدول**: باب کی مکمل کوریج کے لیے AI Workshop Lab کا لنک شامل کیا گیا

#### اپ ڈیٹ کی گئی فائلیں
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### کورس نیویگیشن میں بہتری
**اس ورژن میں بہتر جدول کی شکل کے ساتھ README.md کے بابوں کی نیویگیشن کو بہتر بنایا گیا ہے.**

#### تبدیل کیا گیا
- **کورس کا نقشہ جدول**: براہِ راست اسباق کے لنکس، دورانیے کے تخمینوں، اور پیچیدگی کی درجہ بندیوں کے ساتھ بہتر بنایا گیا
- **فولڈر کی صفائی**: غیر ضروری پرانے فولڈرز ہٹا دیے گئے (تعیناتی/، شروع کرنے کی تیاری/، تعیناتی سے پہلے/، خرابیوں کا ازالہ/)
- **لنکس کی توثیق**: کورس کے نقشے کے جدول میں 21 سے زیادہ اندرونی لنکس کی توثیق کی گئی

### [v3.16.0] - 2026-02-05

#### پروڈکٹ کے ناموں کی تازہ کاری
**اس ورژن میں پروڈکٹ کے حوالوں کو Microsoft کی موجودہ برانڈنگ کے مطابق اپ ڈیٹ کیا گیا ہے.**

#### تبدیل کیا گیا
- **Microsoft Foundry → Microsoft Foundry**: غیر ترجمہ شدہ فائلوں میں تمام حوالہ جات اپ ڈیٹ کیے گئے
- **Azure AI Agent Service → Foundry Agents**: سروس کا نام موجودہ برانڈنگ کے مطابق اپ ڈیٹ کیا گیا

#### اپ ڈیٹ کی گئی فائلیں
- `README.md` - کورس کا مرکزی لینڈنگ صفحہ
- `changelog.md` - ورژن کی تاریخ
- `course-outline.md` - کورس کی ساخت
- `docs/chapter-02-ai-development/agents.md` - اے آئی ایجنٹس کی رہنمائی
- `examples/README.md` - مثالوں کی دستاویزات
- `workshop/README.md` - ورکشاپ کا لینڈنگ صفحہ
- `workshop/docs/index.md` - ورکشاپ اشاریہ
- `workshop/docs/instructions/*.md` - ورکشاپ کی تمام ہدایتی فائلیں

---

### [v3.15.0] - 2026-02-05

#### ریپوزٹری کی بڑی تنظیمِ نو: بابوں پر مبنی فولڈر کے نام
**اس ورژن میں آسان نیویگیشن کے لیے دستاویزات کو مخصوص بابوں کے فولڈرز میں منظم کیا گیا ہے.**

#### فولڈرز کے ناموں میں تبدیلی
پرانے فولڈرز کی جگہ باب نمبر والے فولڈرز متعارف کرائے گئے ہیں:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- نیا شامل کیا گیا: `docs/chapter-05-multi-agent/`

#### فائلوں کی منتقلی
| فائل | یہاں سے | یہاں تک |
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
| تعیناتی سے پہلے کی تمام فائلیں | pre-deployment/ | chapter-06-pre-deployment/ |
| خرابیوں کے ازالے کی تمام فائلیں | troubleshooting/ | chapter-07-troubleshooting/ |

#### شامل کیا گیا
- **📚 باب کی README فائلیں**: ہر باب کے فولڈر میں README.md بنائی گئی، جس میں شامل ہیں:
  - سیکھنے کے مقاصد اور دورانیہ
  - وضاحتوں کے ساتھ اسباق کا جدول
  - فوری آغاز کی کمانڈز
  - دیگر ابواب تک نیویگیشن

#### تبدیل کیا گیا
- **🔗 تمام اندرونی لنکس اپ ڈیٹ کیے گئے**: دستاویزات کی تمام فائلوں میں 78 سے زیادہ راستے اپ ڈیٹ کیے گئے
- **🗺️ مرکزی README.md**: کورس کے نقشے کو نئے بابوں کی ساخت کے مطابق اپ ڈیٹ کیا گیا
- **📝 مثالیں/README.md**: بابوں کے فولڈرز کے حوالے اپ ڈیٹ کیے گئے

#### ہٹایا گیا
- پرانے فولڈر کی ساخت (getting-started/، microsoft-foundry/، deployment/، pre-deployment/، troubleshooting/، ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### ریپوزٹری کی تنظیمِ نو: بابوں کی نیویگیشن
**اس ورژن میں بابوں کی نیویگیشن کے لیے README فائلیں شامل کی گئیں (v3.15.0 میں اس کی جگہ نیا ورژن آ گیا).**

---

### [v3.13.0] - 2026-02-05

#### اے آئی ایجنٹس کی نئی رہنمائی
**اس ورژن میں Azure Developer CLI کے ذریعے اے آئی ایجنٹس کی تعیناتی کے لیے جامع رہنمائی شامل کی گئی ہے.**

#### شامل کیا گیا
- **🤖 دستاویزات/microsoft-foundry/agents.md**: مکمل رہنمائی، جس میں شامل ہیں:
  - اے آئی ایجنٹس کیا ہیں اور چیٹ بوٹس سے کیسے مختلف ہیں
  - ایجنٹ کے تین فوری آغاز کے ٹیمپلیٹس (Foundry Agents، Prompty، RAG)
  - ایجنٹ آرکیٹیکچر کے نمونے (واحد ایجنٹ، RAG، متعدد ایجنٹس)
  - ٹولز کی ترتیب اور تخصیص
  - نگرانی اور میٹرکس کی ٹریکنگ
  - لاگت سے متعلق غوروفکر اور بہتری
  - خرابیوں کے ازالے کے عام منظرنامے
  - کامیابی کے معیار کے ساتھ تین عملی مشقیں

#### مواد کی ساخت
- **تعارف**: ابتدائی افراد کے لیے ایجنٹ کے تصورات
- **فوری آغاز**: ایجنٹس کو تعینات کریں، استعمال کرتے ہوئے `azd init --template get-started-with-ai-agents`
- **آرکیٹیکچر کے نمونے**: ایجنٹ کے نمونوں کے بصری خاکے
- **ترتیب**: ٹولز کی سیٹ اپ اور ماحول کے متغیرات
- **نگرانی**: Application Insights کا انضمام
- **مشقیں**: مرحلہ وار عملی سیکھنا (ہر ایک 20 سے 45 منٹ)

---

### [v3.12.0] - 2026-02-05

#### DevContainer ماحول کی تازہ کاری
**اس ورژن میں AZD سیکھنے کے تجربے کے لیے جدید ٹولز اور بہتر ڈیفالٹس کے ساتھ ڈیولپمنٹ کنٹینر کی ترتیب اپ ڈیٹ کی گئی ہے.**

#### تبدیل کیا گیا
- **🐳 بنیادی امیج**: سے اپ ڈیٹ کرکے `python:3.12-bullseye` کیا گیا `python:3.12-bookworm` (تازہ ترین مستحکم Debian)
- **📛 کنٹینر کا نام**: وضاحت کے لیے "Python 3" کا نام بدل کر "AZD for Beginners" رکھا گیا

#### شامل کیا گیا
- **🔧 Dev Container کی نئی خصوصیات**:
  - `azure-cli` Bicep سپورٹ فعال کرنے کے ساتھ
  - `node:20` (AZD ٹیمپلیٹس کے لیے LTS ورژن)
  - `github-cli` ٹیمپلیٹ کے انتظام کے لیے
  - `docker-in-docker` کنٹینر ایپ کی تعیناتیوں کے لیے

- **🔌 پورٹ فارورڈنگ**: عام ڈیولپمنٹ کے لیے پہلے سے ترتیب شدہ پورٹس:
  - 8000 (MkDocs کا پیش نظارہ)
  - 3000 (ویب ایپس)
  - 5000 (Python Flask)
  - 8080 (APIs)

- **🧩 VS Code کی نئی ایکسٹینشنز**:
  - `ms-python.vscode-pylance` - بہتر Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Azure Functions سپورٹ
  - `ms-azuretools.vscode-docker` - Docker کی معاونت
  - `ms-azuretools.vscode-bicep` - Bicep زبان کی معاونت
  - `ms-azure-devtools.azure-resource-groups` - Azure وسائل کا انتظام
  - `yzhang.markdown-all-in-one` - Markdown کی تدوین
  - `DavidAnson.vscode-markdownlint` - Markdown کی جانچ
  - `bierner.markdown-mermaid` - Mermaid ڈایاگرام کی معاونت
  - `redhat.vscode-yaml` - YAML کی معاونت (azure.yaml کے لیے)
  - `eamodio.gitlens` - Git کی بصری نمائندگی
  - `mhutchie.git-graph` - Git کی تاریخ

- **⚙️ VS Code کی ترتیبات**: Python انٹرپریٹر، محفوظ کرتے وقت فارمیٹنگ، اور اضافی خالی جگہیں ہٹانے کے لیے طے شدہ ترتیبات شامل کی گئیں

- **📦 requirements-dev.txt کو اپ ڈیٹ کیا گیا**:
  - MkDocs minify پلگ اِن شامل کیا گیا
  - کوڈ کے معیار کے لیے pre-commit شامل کیا گیا
  - Azure SDK پیکیجز شامل کیے گئے (azure-identity, azure-mgmt-resource)

#### درست کیا گیا
- **تخلیق کے بعد چلائی جانے والی کمانڈ**: اب کنٹینر شروع ہوتے وقت AZD اور Azure CLI کی تنصیب کی تصدیق کرتا ہے

---

### [v3.11.0] - 2026-02-05

#### ابتدائی صارفین کے لیے README کی بڑی اصلاح
**یہ ورژن README.md کو ابتدائی صارفین کے لیے زیادہ قابلِ رسائی بناتا ہے اور AI ڈیولپرز کے لیے ضروری وسائل شامل کرتا ہے.**

#### شامل کیا گیا
- **🆚 Azure CLI اور AZD کا موازنہ**: عملی مثالوں کے ساتھ واضح وضاحت کہ ہر ٹول کب استعمال کرنا ہے
- **🌟 Awesome AZD کے لنکس**: کمیونٹی ٹیمپلیٹ گیلری اور تعاون کے وسائل کے براہِ راست لنکس:
  - [Awesome AZD گیلری](https://azure.github.io/awesome-azd/) - 200 سے زیادہ فوری تعیناتی کے لیے تیار ٹیمپلیٹس
  - [ٹیمپلیٹ جمع کروائیں](https://github.com/Azure/awesome-azd/issues) - کمیونٹی میں تعاون
- **🎯 فوری آغاز کی رہنما ہدایات**: شروع کرنے کے لیے آسان کردہ 3 مرحلوں کا حصہ (انسٹال کریں → لاگ اِن کریں → تعینات کریں)
- **📊 تجربے کی بنیاد پر رہنمائی کی جدول**: ڈیولپر کے تجربے کے مطابق کہاں سے آغاز کرنا ہے، اس بارے میں واضح رہنمائی

#### تبدیل کیا گیا
- **README کی ساخت**: مرحلہ وار معلومات فراہم کرنے کے لیے ازسرِنو ترتیب دیا گیا—اہم معلومات پہلے
- **تعارفی حصہ**: مکمل ابتدائی صارفین کے لیے وضاحت ازسرِنو لکھی گئی: "The Magic of `azd up`"
- **دہرایا گیا مواد ہٹایا گیا**: خرابیوں کی تشخیص کا دہرایا گیا حصہ ختم کیا گیا
- **خرابیوں کی تشخیص کی کمانڈز**: درست کیا گیا `azd logs` درست `azd monitor --logs`

#### درست کیا گیا
- **🔐 توثیق کی کمانڈز**: شامل کیا گیا `azd auth login` اور `azd auth logout` cheat-sheet.md میں
- **غلط کمانڈ کے حوالے**: باقی ماندہ `azd logs` README کے خرابیوں کی تشخیص والے حصے سے ہٹا دیا گیا

#### نوٹس
- **دائرۂ کار**: تبدیلیاں مرکزی README.md اور وسائل پر لاگو کی گئیں/cheat-sheet.md
- **ہدفی قارئین**: یہ بہتریاں خاص طور پر AZD سے نئے سرے سے واقف ہونے والے ڈیولپرز کے لیے ہیں

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI کمانڈز کی درستگی کی تازہ کاری
**یہ ورژن دستاویزات میں غیر موجود AZD کمانڈز کو درست کرتا ہے، تاکہ کوڈ کی تمام مثالوں میں Azure Developer CLI کا درست نحو استعمال ہو.**

#### درست کیا گیا
- **🔧 غیر موجود AZD کمانڈز ہٹا دی گئیں**: غلط کمانڈز کی جامع جانچ اور اصلاح:
  - `azd logs` (موجود نہیں ہے) → اس سے تبدیل کیا گیا `azd monitor --logs` یا Azure CLI کے متبادل
  - `azd service` ذیلی کمانڈز (موجود نہیں ہیں) → ان سے تبدیل کیا گیا `azd show` اور Azure CLI
  - `azd infra import/export/validate` (موجود نہیں ہیں) → ہٹا دیے گئے یا درست متبادل سے تبدیل کیے گئے
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` فلیگ (موجود نہیں ہیں) → ہٹا دیے گئے
  - `azd provision --what-if/--rollback` فلیگ (موجود نہیں ہیں) → استعمال کے لیے اپ ڈیٹ کیے گئے `--preview`
  - `azd config validate` (موجود نہیں ہے) → اس سے تبدیل کیا گیا `azd config list`
  - `azd info`, `azd history`, `azd metrics` (موجود نہیں ہیں) → ہٹا دیے گئے

- **📚 کمانڈ کی اصلاحات کے ساتھ اپ ڈیٹ کی گئی فائلیں**:
  - `resources/cheat-sheet.md`: کمانڈ کے حوالے میں بڑی اصلاح
  - `docs/deployment/deployment-guide.md`: رول بیک اور تعیناتی کی حکمتِ عملیوں کو درست کیا گیا
  - `docs/troubleshooting/debugging.md`: لاگ کے تجزیے والے حصوں کو درست کیا گیا
  - `docs/troubleshooting/common-issues.md`: خرابیوں کی تشخیص کی کمانڈز اپ ڈیٹ کی گئیں
  - `docs/troubleshooting/ai-troubleshooting.md`: AZD ڈیبگنگ کے حصے کو درست کیا گیا
  - `docs/getting-started/azd-basics.md`: نگرانی کی کمانڈز درست کی گئیں
  - `docs/getting-started/first-project.md`: نگرانی اور ڈیبگنگ کی مثالیں اپ ڈیٹ کی گئیں
  - `docs/getting-started/installation.md`: مدد اور ورژن کی مثالیں درست کی گئیں
  - `docs/pre-deployment/application-insights.md`: لاگ دیکھنے کی کمانڈز درست کی گئیں
  - `docs/pre-deployment/coordination-patterns.md`: ایجنٹ ڈیبگنگ کی کمانڈز درست کی گئیں

- **📝 ورژن کے حوالے کو اپ ڈیٹ کیا گیا**: 
  - `docs/getting-started/installation.md`: ہارڈ کوڈ کیا ہوا `1.5.0` ورژن تبدیل کر کے عمومی ورژن کیا گیا `1.x.x` اور ریلیزز کا لنک شامل کیا گیا

#### تبدیل کیا گیا
- **رول بیک کی حکمتِ عملیاں**: دستاویزات کو Git پر مبنی رول بیک استعمال کرنے کے لیے اپ ڈیٹ کیا گیا (AZD میں مقامی رول بیک کی سہولت نہیں ہے)
- **لاگ دیکھنا**: حوالوں کو تبدیل کیا گیا `azd logs` حوالوں کی جگہ `azd monitor --logs`, `azd monitor --live`، اور Azure CLI کمانڈز استعمال کی گئیں
- **کارکردگی کا حصہ**: غیر موجود متوازی/اور انکریمنٹل تعیناتی کے فلیگ ہٹا دیے گئے، درست متبادل فراہم کیے گئے

#### تکنیکی تفصیلات
- **درست AZD کمانڈز**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **درست azd monitor فلیگ**: `--live`, `--logs`, `--overview`
- **ہٹائی گئی خصوصیات**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### نوٹس
- **تصدیق**: کمانڈز کی Azure Developer CLI v1.23.x کے مطابق توثیق کی گئی

---

### [v3.9.0] - 2026-02-05

#### ورکشاپ کی تکمیل اور دستاویزات کے معیار کی تازہ کاری
**یہ ورژن انٹرایکٹو ورکشاپ کے ماڈیولز مکمل کرتا ہے، دستاویزات کے تمام ٹوٹے ہوئے لنکس درست کرتا ہے، اور Microsoft AZD استعمال کرنے والے AI ڈیولپرز کے لیے مجموعی مواد کا معیار بہتر بناتا ہے.**

#### شامل کیا گیا
- **📝 CONTRIBUTING.md**: تعاون کے لیے نئی رہنما دستاویز، جس میں شامل ہیں:
  - مسائل کی اطلاع دینے اور تبدیلیاں تجویز کرنے کے واضح طریقے
  - نئے مواد کے لیے دستاویزات کے معیارات
  - کوڈ کی مثالوں اور کمیٹ پیغامات کے رہنما اصول
  - کمیونٹی سے رابطے کی معلومات

#### مکمل کیا گیا
- **🎯 ورکشاپ ماڈیول 7 (اختتامی جائزہ)**: اختتامی ماڈیول مکمل طور پر تیار، جس میں شامل ہیں:
  - ورکشاپ میں حاصل کردہ کامیابیوں کا جامع خلاصہ
  - AZD، ٹیمپلیٹس، اور Microsoft Foundry پر عبور حاصل کرنے والے کلیدی تصورات کا حصہ
  - سیکھنے کا سفر جاری رکھنے کے لیے تجاویز
  - ورکشاپ کے چیلنج کی مشقیں، مشکل کی درجہ بندی کے ساتھ
  - کمیونٹی کی آرا اور معاونت کے لنکس

- **📚 ورکشاپ ماڈیول 3 (ساخت کو سمجھنا)**: سیکھنے کے مقاصد اپ ڈیٹ کیے گئے، جن میں شامل ہیں:
  - MCP سرورز کے ساتھ GitHub Copilot فعال کرنے کی رہنمائی
  - AZD ٹیمپلیٹ کے فولڈر کی ساخت کو سمجھنا
  - انفراسٹرکچر بطور کوڈ (Bicep) تنظیم کے انداز
  - عملی لیب کی ہدایات

- **🔧 ورکشاپ ماڈیول 6 (وسائل ختم کرنا)**: مکمل کیا گیا، جس میں شامل ہیں:
  - وسائل کی صفائی اور اخراجات کے انتظام کے مقاصد
  - `azd down` محفوظ طریقے سے انفراسٹرکچر ختم کرنے کے لیے usage
  - نرم طور پر حذف کردہ کوگنیٹو سروسز بحال کرنے کی رہنمائی
  - GitHub Copilot اور Azure Portal کے لیے اضافی کھوجی سرگرمیوں کے اشارے

#### درست کیا گیا
- **🔗 ٹوٹے ہوئے لنکس کی اصلاح**: دستاویزات کے 15 سے زیادہ ٹوٹے ہوئے اندرونی لنکس درست کیے گئے:
  - `docs/ai-foundry/ai-model-deployment.md`: microsoft-foundry-integration.md کے راستے درست کیے گئے
  - `docs/troubleshooting/ai-troubleshooting.md`: ai-model-deployment.md اور production-ai-practices.md کے راستے درست کیے گئے
  - `docs/getting-started/first-project.md`: غیر موجود cicd-integration.md کو deployment-guide.md سے تبدیل کیا گیا
  - `examples/retail-scenario.md`: FAQ اور خرابیوں کی تشخیص کی رہنما دستاویز کے راستے درست کیے گئے
  - `examples/container-app/microservices/README.md`: کورس کے مرکزی صفحے اور تعیناتی کی رہنما دستاویز کے راستے درست کیے گئے
  - `resources/faq.md` اور `resources/glossary.md`: AI کے باب کے حوالے اپ ڈیٹ کیے گئے
  - `course-outline.md`: انسٹرکٹر کی رہنما دستاویز اور AI ورکشاپ لیب کے حوالے درست کیے گئے

- **📅 ورکشاپ کی حیثیت کا بینر**: "تعمیر کے مراحل میں" سے تبدیل کر کے فروری 2026 کی تاریخ کے ساتھ فعال ورکشاپ کی حیثیت پر اپ ڈیٹ کیا گیا

- **🔗 ورکشاپ میں نیویگیشن**: ورکشاپ README.md میں موجود ٹوٹے ہوئے نیویگیشن لنکس درست کیے گئے، جو غیر موجود lab-1-azd-basics فولڈر کی طرف اشارہ کرتے تھے

#### تبدیل کیا گیا
- **ورکشاپ کی پیشکش**: "تعمیر کے مراحل میں" کی تنبیہ ہٹا دی گئی؛ ورکشاپ اب مکمل اور استعمال کے لیے تیار ہے
- **نیویگیشن میں یکسانیت**: یقینی بنایا گیا کہ ورکشاپ کے تمام ماڈیولز کے درمیان مناسب نیویگیشن موجود ہو
- **سیکھنے کے راستے کے حوالے**: بابوں کے باہمی حوالوں کو درست microsoft-foundry راستے استعمال کرنے کے لیے اپ ڈیٹ کیا گیا

#### توثیق کی گئی
- ✅ تمام انگریزی Markdown فائلوں کے اندرونی لنکس درست ہیں
- ✅ ورکشاپ کے ماڈیول 0 سے 7 تک سیکھنے کے مقاصد سمیت مکمل ہیں
- ✅ ابواب اور ماڈیولز کے درمیان نیویگیشن درست طور پر کام کرتی ہے
- ✅ Microsoft AZD استعمال کرنے والے AI ڈیولپرز کے لیے مواد موزوں ہے
- ✅ پورے مواد میں ابتدائی صارفین کے لیے موزوں زبان اور ساخت برقرار رکھی گئی
- ✅ CONTRIBUTING.md کمیونٹی کے معاونین کے لیے واضح رہنمائی فراہم کرتا ہے

#### تکنیکی نفاذ
- **لنکس کی توثیق**: خودکار PowerShell اسکرپٹ نے تمام .md اندرونی لنکس کی تصدیق کی
- **مواد کا جائزہ**: ورکشاپ کی تکمیل اور ابتدائی صارفین کے لیے موزونیت کا دستی جائزہ
- **نیویگیشن نظام**: بابوں اور ماڈیولز میں یکساں نیویگیشن کے طریقے نافذ کیے گئے

#### نوٹس
- **دائرۂ کار**: تبدیلیاں صرف انگریزی دستاویزات پر لاگو کی گئیں
- **ترجمے**: اس ورژن میں ترجمے کے فولڈرز اپ ڈیٹ نہیں کیے گئے (خودکار ترجمہ بعد میں ہم آہنگ ہو جائے گا)
- **ورکشاپ کا دورانیہ**: مکمل ورکشاپ اب 3 سے 4 گھنٹے کی عملی تعلیم فراہم کرتی ہے

---

### [v3.8.0] - 2025-11-19

#### اعلیٰ درجے کی دستاویزات: نگرانی، سیکیورٹی، اور متعدد ایجنٹس کے طریقۂ کار
**یہ ورژن Application Insights کے انضمام، توثیق کے طریقوں، اور پروڈکشن تعیناتیوں کے لیے متعدد ایجنٹس کے باہمی تعاون پر جامع A گریڈ کے اسباق شامل کرتا ہے.**

#### شامل کیا گیا
- **📊 Application Insights کے انضمام کا سبق**: میں `docs/pre-deployment/application-insights.md`:
  - AZD پر مرکوز تعیناتی، خودکار فراہمی کے ساتھ
  - Application Insights اور Log Analytics کے لیے مکمل Bicep ٹیمپلیٹس
  - حسبِ ضرورت ٹیلیمیٹری والی فعال Python ایپلیکیشنز (1,200 سے زیادہ سطریں)
  - AI/LLM نگرانی کے طریقے (Microsoft Foundry Models کے ٹوکن/لاگت کی نگرانی)
  - 6 Mermaid ڈایاگرام (آرکیٹیکچر، تقسیم شدہ ٹریسنگ، ٹیلیمیٹری کا بہاؤ)
  - 3 عملی مشقیں (الرٹس، ڈیش بورڈز، AI کی نگرانی)
  - Kusto کیوری کی مثالیں اور اخراجات کو بہتر بنانے کی حکمتِ عملیاں
  - براہِ راست میٹرکس اسٹریم اور حقیقی وقت میں ڈیبگنگ
  - پروڈکشن کے لیے تیار طریقوں کے ساتھ سیکھنے کا دورانیہ 40 سے 50 منٹ

- **🔐 توثیق اور سیکیورٹی کے طریقوں کا سبق**: میں `docs/getting-started/authsecurity.md`:
  - توثیق کے 3 طریقے (کنکشن سٹرنگز، Key Vault، منظم شناخت)
  - محفوظ تعیناتیوں کے لیے مکمل Bicep انفراسٹرکچر ٹیمپلیٹس
  - Azure SDK انضمام کے ساتھ Node.js ایپلیکیشن کوڈ
  - 3 مکمل مشقیں (منظم شناخت، صارف کی تفویض کردہ شناخت، اور Key Vault کی گردش فعال کریں)
  - سیکیورٹی کے بہترین طریقے اور RBAC کی ترتیبات
  - خرابیوں کی تشخیص کی رہنما دستاویز اور لاگت کا تجزیہ
  - پروڈکشن کے لیے تیار، پاس ورڈ کے بغیر توثیق کے طریقے

- **🤖 متعدد ایجنٹس کے باہمی تعاون کے طریقوں کا سبق**: میں `docs/pre-deployment/coordination-patterns.md`:
  - باہمی تعاون کے 5 طریقے (ترتیبی، متوازی، درجہ وار، ایونٹ پر مبنی، اتفاقِ رائے)
  - آرکیسٹریٹر سروس کا مکمل نفاذ (Python/Flask، 1,500 سے زیادہ سطریں)
  - 3 مخصوص ایجنٹس کے نفاذ (تحقیق کار، مصنف، مدیر)
  - پیغامات کی قطار بندی کے لیے Service Bus کا انضمام
  - تقسیم شدہ نظاموں کے لیے Cosmos DB حالت کا انتظام
  - ایجنٹس کے باہمی تعامل کو دکھانے والے 6 Mermaid ڈایاگرام
  - 3 اعلیٰ درجے کی مشقیں (ٹائم آؤٹ ہینڈلنگ، دوبارہ کوشش کی منطق، سرکٹ بریکر)
  - لاگت کی تفصیل ($240-565/مہینہ) لاگت بہتر بنانے کی حکمتِ عملیوں کے ساتھ
  - نگرانی کے لیے Application Insights کا انضمام

#### بہتر بنایا گیا
- **تعیناتی سے پہلے کا باب**: اب اس میں نگرانی اور باہمی تعاون کے جامع طریقے شامل ہیں
- **آغاز کا باب**: پیشہ ورانہ توثیقی طریقوں کے ساتھ بہتر بنایا گیا
- **پروڈکشن کے لیے تیاری**: سیکیورٹی سے لے کر آبزرویبیلٹی تک مکمل احاطہ
- **کورس کا خاکہ**: اب ابواب 3 اور 6 کے نئے اسباق کے حوالے شامل ہیں

#### تبدیل کیا گیا
- **سیکھنے کی پیش رفت**: پورے کورس میں سیکیورٹی اور نگرانی کا بہتر انضمام
- **دستاویزات کا معیار**: یکساں A گریڈ کے معیار (95-97%) نئے اسباق میں
- **پروڈکشن کے طریقے**: انٹرپرائز تعیناتیوں کا مکمل آغاز تا اختتام احاطہ

#### بہتر بنایا گیا
- **ڈیولپر کا تجربہ**: ترقی سے پروڈکشن نگرانی تک واضح راستہ
- **سیکیورٹی کے معیارات**: توثیق اور رازوں کے انتظام کے پیشہ ورانہ طریقے
- **آبزرویبیلٹی**: AZD کے ساتھ Application Insights کا مکمل انضمام
- **AI ورک لوڈز**: Microsoft Foundry Models اور متعدد ایجنٹس والے نظاموں کے لیے مخصوص نگرانی

#### توثیق کی گئی
- ✅ تمام اسباق میں مکمل اور فعال کوڈ شامل ہے (محض ٹکڑے نہیں)
- ✅ بصری تعلیم کے لیے Mermaid ڈایاگرام (3 اسباق میں مجموعی طور پر 19)
- ✅ تصدیقی مراحل کے ساتھ عملی مشقیں (مجموعی طور پر 9)
- ✅ پروڈکشن کے لیے تیار Bicep ٹیمپلیٹس، جنہیں اس کے ذریعے تعینات کیا جا سکتا ہے `azd up`
- ✅ لاگت کا تجزیہ اور بہتری کی حکمتِ عملیاں
- ✅ خرابیوں کی تشخیص کی رہنما دستاویزات اور بہترین طریقے
- ✅ تصدیقی کمانڈز کے ساتھ علم کی جانچ کے مراحل

#### دستاویزات کی درجہ بندی کے نتائج
- **docs/pre-deployment/application-insights.md**: - نگرانی کی جامع رہنما دستاویز
- **docs/getting-started/authsecurity.md**: - پیشہ ورانہ سیکیورٹی کے طریقے
- **docs/pre-deployment/coordination-patterns.md**: - متعدد ایجنٹس کے اعلیٰ درجے کے آرکیٹیکچر
- **مجموعی نیا مواد**: - مسلسل اعلیٰ معیار کے معیارات

#### تکنیکی نفاذ
- **Application Insights**: Log Analytics + کسٹم ٹیلی میٹری + تقسیم شدہ ٹریسنگ
- **توثیق**: Managed Identity + Key Vault + RBAC پیٹرنز
- **ملٹی ایجنٹ**: Service Bus + Cosmos DB + Container Apps + آرکیسٹریشن
- **نگرانی**: لائیو میٹرکس + Kusto سوالات + الرٹس + ڈیش بورڈز
- **لاگت کا انتظام**: سیمپلنگ کی حکمتِ عملیاں، برقرار رکھنے کی پالیسیاں، بجٹ کنٹرولز

### [v3.7.0] - 2025-11-19

#### دستاویزات کے معیار میں بہتری اور Microsoft Foundry کے نئے ماڈلز کی مثال
**اس ورژن میں ذخیرے بھر میں دستاویزات کے معیار کو بہتر بنایا گیا ہے اور gpt-4.1 چیٹ انٹرفیس کے ساتھ Microsoft Foundry Models کی مکمل تعیناتی کی مثال شامل کی گئی ہے.**

#### شامل کیا گیا
- **🤖 Microsoft Foundry Models چیٹ کی مثال**: میں فعال نفاذ کے ساتھ gpt-4.1 کی مکمل تعیناتی `examples/azure-openai-chat/`:
  - Microsoft Foundry Models کا مکمل بنیادی ڈھانچہ (gpt-4.1 ماڈل کی تعیناتی)
  - گفتگو کی سرگزشت کے ساتھ Python کمانڈ لائن چیٹ انٹرفیس
  - API کلید کو محفوظ طریقے سے ذخیرہ کرنے کے لیے Key Vault انضمام
  - ٹوکن کے استعمال کی نگرانی اور لاگت کا تخمینہ
  - شرح کی حد بندی اور خرابیوں کا انتظام
  - تعیناتی کی 35-45 منٹ کی رہنمائی کے ساتھ جامع README
  - پیداوار کے لیے تیار 11 فائلیں (Bicep ٹیمپلیٹس، Python ایپ، کنفیگریشن)
- **📚 دستاویزی مشقیں**: کنفیگریشن گائیڈ میں عملی مشقیں شامل کی گئیں:
  - مشق 1: متعدد ماحول کی کنفیگریشن (15 منٹ)
  - مشق 2: خفیہ معلومات کے انتظام کی مشق (10 منٹ)
  - کامیابی کے واضح معیارات اور تصدیقی مراحل
- **✅ تعیناتی کی توثیق**: تعیناتی گائیڈ میں توثیق کا سیکشن شامل کیا گیا:
  - صحت کی جانچ کے طریقۂ کار
  - کامیابی کے معیارات کی فہرست
  - تعیناتی کے تمام کمانڈز کے متوقع نتائج
  - خرابیوں کا ازالہ کرنے کے لیے فوری حوالہ

#### بہتر بنایا گیا
- **مثالیں/README.md**: معیار کو A گریڈ تک بہتر بنایا گیا (93%):
  - تمام متعلقہ حصوں میں azure-openai-chat شامل کیا گیا
  - مقامی مثالوں کی تعداد 3 سے بڑھا کر 4 کی گئی
  - AI ایپلیکیشنز کی مثالوں کے جدول میں شامل کیا گیا
  - درمیانی سطح کے صارفین کے لیے فوری آغاز میں ضم کیا گیا
  - Microsoft Foundry Templates کے سیکشن میں شامل کیا گیا
  - موازنہ میٹرکس اور ٹیکنالوجی کی تلاش کے سیکشنز کو اپ ڈیٹ کیا گیا
- **دستاویزات کا معیار**: B+ کو بہتر کر کے (87%) → A- (92%) docs فولڈر میں:
  - اہم کمانڈ کی مثالوں میں متوقع نتائج شامل کیے گئے
  - کنفیگریشن کی تبدیلیوں کے لیے توثیقی مراحل شامل کیے گئے
  - عملی مشقوں کے ذریعے ہاتھ سے سیکھنے کے تجربے کو بہتر بنایا گیا

#### تبدیل کیا گیا
- **سیکھنے کی ترتیب**: درمیانی سطح کے سیکھنے والوں کے لیے AI مثالوں کا بہتر انضمام
- **دستاویزات کی ساخت**: واضح نتائج کے ساتھ زیادہ قابلِ عمل مشقیں
- **توثیق کا عمل**: اہم ورک فلو میں کامیابی کے واضح معیارات شامل کیے گئے

#### بہتر بنایا گیا
- **ڈیولپر کا تجربہ**: Microsoft Foundry Models کی تعیناتی اب 35-45 منٹ لیتی ہے (جبکہ پیچیدہ متبادلات کے لیے 60-90 منٹ درکار ہوتے ہیں)
- **لاگت کی شفافیت**: لاگت کے واضح تخمینے ($50-200/ماہ) Microsoft Foundry Models کی مثال کے لیے
- **سیکھنے کا راستہ**: AI ڈیولپرز کے لیے azure-openai-chat کے ذریعے داخلے کا واضح راستہ
- **دستاویزات کے معیارات**: متوقع نتائج اور توثیقی مراحل میں یکسانیت

#### توثیق شدہ
- ✅ Microsoft Foundry Models کی مثال مکمل طور پر فعال ہے، اس کے ساتھ `azd up`
- ✅ نفاذ کی تمام 11 فائلوں کا نحوی اعتبار درست ہے
- ✅ README کی ہدایات حقیقی تعیناتی کے تجربے سے مطابقت رکھتی ہیں
- ✅ 8 سے زیادہ مقامات پر دستاویزات کے لنکس اپ ڈیٹ کیے گئے
- ✅ مثالوں کا اشاریہ درست طور پر 4 مقامی مثالیں دکھاتا ہے
- ✅ جدولوں میں کوئی دہرائے گئے بیرونی لنکس نہیں
- ✅ نیویگیشن کے تمام حوالہ جات درست ہیں

#### تکنیکی نفاذ
- **Microsoft Foundry Models کا آرکیٹیکچر**: gpt-4.1 + Key Vault + Container Apps پیٹرن
- **سیکیورٹی**: Managed Identity کے لیے تیار، خفیہ معلومات Key Vault میں
- **نگرانی**: Application Insights انضمام
- **لاگت کا انتظام**: ٹوکن کی نگرانی اور استعمال کی اصلاح
- **تعیناتی**: ایک ہی `azd up` مکمل سیٹ اپ کے لیے کمانڈ

### [v3.6.0] - 2025-11-19

#### بڑی اپ ڈیٹ: Container App کی تعیناتی کی مثالیں
**اس ورژن میں Azure Developer CLI کے ذریعے کنٹینر ایپ کی تعیناتی کی جامع، پیداوار کے لیے تیار مثالیں شامل کی گئی ہیں (AZD)کے ساتھ، مکمل دستاویزات اور سیکھنے کے راستے میں انضمام سمیت.**

#### شامل کیا گیا
- **🚀 Container App کی مثالیں**: میں نئی مقامی مثالیں `examples/container-app/`:
  - [ماسٹر گائیڈ](examples/container-app/README.md): کنٹینر پر مبنی تعیناتیوں، فوری آغاز، پیداوار، اور جدید پیٹرنز کا مکمل جائزہ
  - [سادہ Flask API](../../examples/container-app/simple-flask-api): ابتدائی صارفین کے لیے آسان REST API، جس میں اسکیل ٹو زیرو، صحت کی جانچ، نگرانی، اور خرابیوں کا ازالہ شامل ہے
  - [مائیکروسروسز آرکیٹیکچر](../../examples/container-app/microservices): پیداوار کے لیے تیار، متعدد سروسز کی تعیناتی (API Gateway، Product، Order، User، Notification): غیر ہم وقتی پیغام رسانی، Service Bus، Cosmos DB، Azure SQL، تقسیم شدہ ٹریسنگ، بلیو-گرین/کینری تعیناتی
- **بہترین طریقۂ کار**: کنٹینر پر مبنی ورک لوڈز کے لیے سیکیورٹی، نگرانی، لاگت کی اصلاح، اور CI/اور CD رہنمائی
- **کوڈ کے نمونے**: مکمل `azure.yaml`، Bicep ٹیمپلیٹس، اور متعدد زبانوں میں سروس کے نفاذ (Python، Node.js، C#، Go)
- **ٹیسٹنگ اور خرابیوں کا ازالہ**: اینڈ ٹو اینڈ ٹیسٹ کے منظرنامے، نگرانی کے کمانڈز، خرابیوں کے ازالے کی رہنمائی

#### تبدیل کیا گیا
- **README.md**: نئی Container App مثالوں کو نمایاں کرنے اور انہیں "مقامی مثالیں - Container Applications" کے تحت لنک کرنے کے لیے اپ ڈیٹ کیا گیا
- **مثالیں/README.md**: Container App کی مثالوں کو نمایاں کرنے، موازنہ میٹرکس کے اندراجات شامل کرنے، اور ٹیکنالوجی کے/آرکیٹیکچر کے حوالہ جات اپ ڈیٹ کرنے کے لیے اپ ڈیٹ کیا گیا
- **کورس کا خاکہ اور مطالعاتی گائیڈ**: متعلقہ ابواب میں نئی Container App مثالوں اور تعیناتی کے پیٹرنز کے حوالے شامل کرنے کے لیے اپ ڈیٹ کیا گیا

#### توثیق شدہ
- ✅ تمام نئی مثالیں تعینات کی جا سکتی ہیں، اور `azd up` بہترین طریقۂ کار پر عمل کرتی ہیں
- ✅ دستاویزات کے باہمی لنکس اور نیویگیشن اپ ڈیٹ کیے گئے
- ✅ مثالوں میں ابتدائی سے جدید منظرنامے شامل ہیں، جن میں پیداوار کے لیے مائیکروسروسز بھی شامل ہیں

#### نوٹس
- **دائرۂ کار**: صرف انگریزی دستاویزات اور مثالیں
- **اگلے اقدامات**: آئندہ ریلیزز میں مزید جدید کنٹینر پیٹرنز اور CI/اور CD آٹومیشن کے ساتھ توسیع

### [v3.5.0] - 2025-11-19

#### پروڈکٹ کی نئی برانڈنگ: Microsoft Foundry
**اس ورژن میں تمام انگریزی دستاویزات میں "Microsoft Foundry" سے "Microsoft Foundry" تک پروڈکٹ کا نام جامع طور پر تبدیل کیا گیا ہے، جو Microsoft کی سرکاری نئی برانڈنگ کی عکاسی کرتا ہے.**

#### تبدیل کیا گیا
- **🔄 پروڈکٹ کے نام کی تازہ کاری**: "Microsoft Foundry" سے "Microsoft Foundry" تک مکمل نئی برانڈنگ
  - انگریزی دستاویزات میں تمام حوالہ جات اپ ڈیٹ کیے گئے `docs/` فولڈر
  - فولڈر کا نام تبدیل کیا گیا: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - فائل کا نام تبدیل کیا گیا: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - دستاویزات کی 7 فائلوں میں مواد کے کل 23 حوالہ جات اپ ڈیٹ کیے گئے

- **📁 فولڈر کی ساخت میں تبدیلیاں**:
  - `docs/ai-foundry/` کا نام تبدیل کر کے `docs/microsoft-foundry/`
  - نئی فولڈر ساخت کے مطابق تمام باہمی حوالہ جات اپ ڈیٹ کیے گئے
  - تمام دستاویزات میں نیویگیشن لنکس کی توثیق کی گئی

- **📄 فائلوں کے نام کی تبدیلیاں**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - نئے فائل نام کے مطابق تمام اندرونی لنکس اپ ڈیٹ کیے گئے

#### اپ ڈیٹ شدہ فائلیں
- **باب کی دستاویزات** (7 فائلیں):
  - `docs/microsoft-foundry/ai-model-deployment.md` - نیویگیشن لنکس کی 3 تازہ کاریاں
  - `docs/microsoft-foundry/ai-workshop-lab.md` - پروڈکٹ نام کے 4 حوالہ جات اپ ڈیٹ کیے گئے
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - پہلے ہی Microsoft Foundry استعمال کر رہا ہے (گزشتہ تازہ کاریوں سے)
  - `docs/microsoft-foundry/production-ai-practices.md` - 3 حوالہ جات اپ ڈیٹ کیے گئے (جائزہ، کمیونٹی کی آرا، دستاویزات)
  - `docs/getting-started/azd-basics.md` - باہمی حوالہ جات کے 4 لنکس اپ ڈیٹ کیے گئے
  - `docs/getting-started/first-project.md` - باب کی نیویگیشن کے 2 لنکس اپ ڈیٹ کیے گئے
  - `docs/getting-started/installation.md` - اگلے باب کے 2 لنکس اپ ڈیٹ کیے گئے
  - `docs/troubleshooting/ai-troubleshooting.md` - 3 حوالہ جات اپ ڈیٹ کیے گئے (نیویگیشن، Discord کمیونٹی)
  - `docs/troubleshooting/common-issues.md` - نیویگیشن کا 1 لنک اپ ڈیٹ کیا گیا
  - `docs/troubleshooting/debugging.md` - نیویگیشن کا 1 لنک اپ ڈیٹ کیا گیا

- **کورس کی ساخت کی فائلیں** (2 فائلیں):
  - `README.md` - 17 حوالہ جات اپ ڈیٹ کیے گئے (کورس کا جائزہ، باب کے عنوانات، ٹیمپلیٹس کا سیکشن، کمیونٹی کی آرا)
  - `course-outline.md` - 14 حوالہ جات اپ ڈیٹ کیے گئے (جائزہ، سیکھنے کے مقاصد، باب کے وسائل)

#### توثیق شدہ
- ✅ انگریزی دستاویزات میں "ai-foundry" فولڈر کے راستے کا کوئی پرانا حوالہ باقی نہیں
- ✅ انگریزی دستاویزات میں "Microsoft Foundry" پروڈکٹ نام کا کوئی پرانا حوالہ باقی نہیں
- ✅ نئی فولڈر ساخت کے ساتھ نیویگیشن کے تمام لنکس فعال ہیں
- ✅ فائل اور فولڈر کے نام کامیابی سے تبدیل کیے گئے
- ✅ ابواب کے درمیان باہمی حوالہ جات کی توثیق کی گئی

#### نوٹس
- **دائرۂ کار**: تبدیلیاں انگریزی دستاویزات پر لاگو کی گئیں `docs/` صرف فولڈر میں
- **ترجمے**: ترجمے کے فولڈرز (`translations/`) اس ورژن میں اپ ڈیٹ نہیں کیے گئے
- **ورکشاپ**: ورکشاپ کا مواد (`workshop/`) اس ورژن میں اپ ڈیٹ نہیں کیا گیا
- **مثالیں**: مثالی فائلوں میں اب بھی پرانے نام کا حوالہ ہو سکتا ہے (آئندہ اپ ڈیٹ میں اس پر کام کیا جائے گا)
- **بیرونی لنکس**: بیرونی URLs اور GitHub ذخیرے کے حوالے تبدیل نہیں کیے گئے

#### تعاون کرنے والوں کے لیے منتقلی کی گائیڈ
اگر آپ کی مقامی برانچز یا دستاویزات میں پرانی ساخت کا حوالہ موجود ہے:
1. فولڈر کے حوالہ جات اپ ڈیٹ کریں: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. فائل کے حوالہ جات اپ ڈیٹ کریں: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. پروڈکٹ کا نام تبدیل کریں: "Microsoft Foundry" → "Microsoft Foundry"
4. تصدیق کریں کہ دستاویزات کے تمام اندرونی لنکس اب بھی کام کرتے ہیں

---

### [v3.4.0] - 2025-10-24

#### بنیادی ڈھانچے کے پیش نظارے اور توثیق میں بہتری
**اس ورژن میں Azure Developer CLI کی نئی پیش نظارہ خصوصیت کے لیے جامع معاونت شامل کی گئی ہے اور ورکشاپ کے صارفین کا تجربہ بہتر بنایا گیا ہے.**

#### شامل کیا گیا
- **🧪 azd provision --preview خصوصیت کی دستاویزات**: بنیادی ڈھانچے کے پیش نظارے کی نئی صلاحیت کی جامع وضاحت
  - چیٹ شیٹ میں کمانڈ کا حوالہ اور استعمال کی مثالیں
  - استعمال کے طریقوں اور فوائد سمیت، فراہمی کی گائیڈ میں تفصیلی انضمام
  - زیادہ محفوظ تعیناتی کی توثیق کے لیے قبل از پرواز جانچ کا انضمام
  - حفاظت کو ترجیح دینے والے تعیناتی طریقوں کے ساتھ شروعاتی گائیڈ کی تازہ کاریاں
- **🚧 ورکشاپ کی حیثیت کا بینر**: ورکشاپ کی تیاری کی حالت ظاہر کرنے والا پیشہ ورانہ HTML بینر
  - واضح ابلاغ کے لیے تعمیراتی اشاروں کے ساتھ تدریجی ڈیزائن
  - شفافیت کے لیے آخری تازہ کاری کا وقت
  - ہر قسم کے آلے کے لیے موبائل کے مطابق ڈیزائن

#### بہتر بنایا گیا
- **بنیادی ڈھانچے کی حفاظت**: تعیناتی کی تمام دستاویزات میں پیش منظر کی فعالیت ضم کی گئی
- **تعیناتی سے پہلے توثیق**: خودکار اسکرپٹس میں اب بنیادی ڈھانچے کے پیش نظارے کی جانچ شامل ہے
- **ڈیولپر کا ورک فلو**: بہترین طریقۂ کار کے طور پر پیش نظارہ شامل کرنے کے لیے کمانڈ کی ترتیب اپ ڈیٹ کی گئی
- **ورکشاپ کا تجربہ**: صارفین کے لیے مواد کی تیاری کی حالت کے بارے میں واضح توقعات مقرر کی گئیں

#### تبدیل کیا گیا
- **تعیناتی کے بہترین طریقۂ کار**: پہلے پیش نظارہ کرنے والا ورک فلو اب تجویز کردہ طریقہ ہے
- **دستاویزات کا بہاؤ**: سیکھنے کے عمل میں بنیادی ڈھانچے کی توثیق کو پہلے شامل کیا گیا
- **ورکشاپ کی پیشکش**: ترقی کی واضح مدت کے ساتھ پیشہ ورانہ حیثیت کا ابلاغ

#### بہتر بنایا گیا
- **حفاظت کو ترجیح دینے کا طریقہ**: اب تعیناتی سے پہلے بنیادی ڈھانچے کی تبدیلیوں کی توثیق کی جا سکتی ہے
- **ٹیم کے درمیان تعاون**: جائزے اور منظوری کے لیے پیش نظارے کے نتائج شیئر کیے جا سکتے ہیں
- **لاگت سے آگاہی**: وسائل کی فراہمی سے پہلے ان کی لاگت کو بہتر طور پر سمجھنا
- **خطرے میں کمی**: پیشگی توثیق کے ذریعے تعیناتی کی ناکامیوں میں کمی

#### تکنیکی نفاذ
- **متعدد دستاویزات میں انضمام**: پیش نظارے کی خصوصیت 4 اہم فائلوں میں دستاویزی شکل میں شامل ہے
- **کمانڈ کے پیٹرنز**: تمام دستاویزات میں یکساں نحو اور مثالیں
- **بہترین طریقۂ کار کا انضمام**: توثیقی ورک فلو اور اسکرپٹس میں پیش نظارہ شامل
- **بصری اشارے**: آسانی سے تلاش کے لیے واضح NEW خصوصیت کے نشانات

#### ورکشاپ کا بنیادی ڈھانچہ
- **حیثیت کا ابلاغ**: تدریجی اسٹائل والا پیشہ ورانہ HTML بینر
- **صارف کا تجربہ**: ترقی کی واضح حالت ابہام سے بچاتی ہے
- **پیشہ ورانہ پیشکش**: توقعات واضح کرتے ہوئے ذخیرے کی ساکھ برقرار رکھتا ہے
- **مدت کی شفافیت**: جوابدہی کے لیے اکتوبر 2025 کی آخری تازہ کاری کا وقت

### [v3.3.0] - 2025-09-24

#### ورکشاپ کے بہتر مواد اور متعامل تعلیمی تجربے
**اس ورژن میں براؤزر پر مبنی متعامل رہنماؤں اور منظم سیکھنے کے راستوں کے ساتھ جامع ورکشاپ مواد شامل کیا گیا ہے.**

#### شامل کیا گیا
- **🎥 متعامل ورکشاپ گائیڈ**: MkDocs پیش نظارے کی صلاحیت کے ساتھ براؤزر پر مبنی ورکشاپ کا تجربہ
- **📝 منظم ورکشاپ ہدایات**: کھوج سے تخصیص تک، 7 مراحل پر مشتمل رہنمائی والا تعلیمی راستہ
  - 0-تعارف: ورکشاپ کا جائزہ اور سیٹ اپ
  - 1-AI-Template-منتخب-کریں: ٹیمپلیٹ کی کھوج اور انتخاب کا عمل
  - 2-AI-Template-کی-توثیق-کریں: تعیناتی اور توثیق کے طریقۂ کار
  - 3-AI-Template-کو-سمجھیں: ٹیمپلیٹ کے آرکیٹیکچر کو سمجھنا
  - 4-AI-Template-کو-کنفیگر-کریں: کنفیگریشن اور تخصیص
  - 5-AI-Template-کو-حسبِ-ضرورت-بنائیں: جدید ترامیم اور تکرار
  - 6-بنیادی-ڈھانچے-کو-ختم-کریں: صفائی اور وسائل کا انتظام
  - 7-اختتام: خلاصہ اور اگلے اقدامات
- **🛠ورکشاپ کے ٹولز**: بہتر تعلیمی تجربے کے لیے Material تھیم کے ساتھ MkDocs کنفیگریشن
- **🎯 عملی تعلیمی راستہ**: 3 مراحل کا طریقۂ کار (کھوج → تعیناتی → تخصیص)
- **📱 GitHub Codespaces انضمام**: ترقیاتی ماحول کا آسان سیٹ اپ

#### بہتر بنایا گیا
- **AI ورکشاپ لیب**: جامع، 2-3 گھنٹے کے منظم تعلیمی تجربے کے ساتھ توسیع کی گئی
- **ورکشاپ کی دستاویزات**: نیویگیشن اور بصری معاونت کے ساتھ پیشہ ورانہ پیشکش
- **سیکھنے کی پیش رفت**: ٹیمپلیٹ کے انتخاب سے پیداوار کی تعیناتی تک مرحلہ وار واضح رہنمائی
- **ڈیولپر کا تجربہ**: ترقیاتی ورک فلو کو آسان بنانے کے لیے مربوط ٹولز

#### بہتر بنایا گیا
- **رسائی پذیری**: تلاش، نقل کرنے کی سہولت، اور تھیم ٹوگل کے ساتھ براؤزر پر مبنی انٹرفیس
- **اپنی رفتار سے سیکھنا**: ورکشاپ کی لچک دار ساخت، جو سیکھنے کی مختلف رفتار کے مطابق ہے
- **عملی اطلاق**: حقیقی دنیا کے AI ٹیمپلیٹ کی تعیناتی کے منظرنامے
- **کمیونٹی انضمام**: ورکشاپ کی معاونت اور تعاون کے لیے Discord انضمام

#### ورکشاپ کی خصوصیات
- **بلٹ اِن تلاش**: کلیدی لفظ اور سبق تیزی سے تلاش کریں
- **کوڈ بلاکس کاپی کریں**: کوڈ کی تمام مثالوں کو ہوور کرنے پر کاپی کرنے کی سہولت
- **تھیم ٹوگل**: ڈارک/مختلف ترجیحات کے لیے لائٹ موڈ کی معاونت
- **بصری اثاثے**: بہتر فہم کے لیے اسکرین شاٹس اور خاکے
- **مدد کا انضمام**: کمیونٹی معاونت کے لیے Discord تک براہِ راست رسائی

### [v3.2.0] - 2025-09-17

#### نیویگیشن کی بڑی تنظیمِ نو اور بابوں پر مبنی تعلیمی نظام
**اس ورژن میں پورے ریپوزٹری میں بہتر نیویگیشن کے ساتھ بابوں پر مبنی جامع تعلیمی ڈھانچہ متعارف کرایا گیا ہے.**

#### شامل کیا گیا
- **📚 بابوں پر مبنی تعلیمی نظام**: پورے کورس کو 8 تدریجی تعلیمی ابواب میں ازسرِنو منظم کیا گیا
  - باب 1: بنیاد اور فوری آغاز (⭐ - 30-45 منٹ)
  - باب 2: AI-اولین ترقی (⭐⭐ - 1-2 گھنٹے)
  - باب 3: کنفیگریشن اور توثیق (⭐⭐ - 45-60 منٹ)
  - باب 4: کوڈ کے طور پر بنیادی ڈھانچہ اور تعیناتی (⭐⭐⭐ - 1-1.5 گھنٹے)
  - باب 5: متعدد ایجنٹس پر مشتمل AI حل (⭐⭐⭐⭐ - 2-3 گھنٹے)
  - باب 6: تعیناتی سے پہلے توثیق اور منصوبہ بندی (⭐⭐ - 1 گھنٹہ)
  - باب 7: مسائل کا ازالہ اور ڈیبگنگ (⭐⭐ - 1-1.5 گھنٹے)
  - باب 8: پروڈکشن اور انٹرپرائز کے طریقے (⭐⭐⭐⭐ - 2-3 گھنٹے)
- **📚 جامع نیویگیشن نظام**: تمام دستاویزات میں یکساں نیویگیشن ہیڈرز اور فوٹرز
- **🎯 پیش رفت کی نگرانی**: کورس مکمل کرنے کی چیک لسٹ اور سیکھنے کی تصدیق کا نظام
- **🗺️ تعلیمی راستے کی رہنمائی**: مختلف تجربے کی سطحوں اور اہداف کے لیے واضح آغاز کے مقامات
- **🔗 باہمی حوالہ جاتی نیویگیشن**: متعلقہ ابواب اور پیشگی ضروریات کے واضح روابط

#### بہتر بنایا گیا
- **README کا ڈھانچہ**: بابوں پر مبنی تنظیم کے ساتھ اسے ایک منظم تعلیمی پلیٹ فارم میں تبدیل کیا گیا
- **دستاویزات کی نیویگیشن**: اب ہر صفحے میں باب کا سیاق اور آگے بڑھنے کی رہنمائی شامل ہے
- **ٹیمپلیٹس کی تنظیم**: مثالیں اور ٹیمپلیٹس مناسب تعلیمی ابواب سے منسلک کیے گئے
- **وسائل کا انضمام**: چیٹ شیٹس، عمومی سوالات اور مطالعاتی رہنما متعلقہ ابواب سے منسلک کیے گئے
- **ورکشاپ کا انضمام**: عملی لیبز کو متعدد ابواب کے تعلیمی مقاصد سے منسلک کیا گیا

#### تبدیل کیا گیا
- **تعلیم کی پیش رفت**: خطی دستاویزات سے لچکدار، بابوں پر مبنی تعلیم کی طرف منتقلی
- **کنفیگریشن کی جگہ**: تعلیم کے بہتر بہاؤ کے لیے کنفیگریشن گائیڈ کو باب 3 میں منتقل کیا گیا
- **AI مواد کا انضمام**: تعلیمی سفر کے دوران AI سے متعلق مواد کا بہتر انضمام
- **پروڈکشن مواد**: انٹرپرائز سیکھنے والوں کے لیے جدید طریقوں کو باب 8 میں یکجا کیا گیا

#### بہتر بنایا گیا
- **صارف کا تجربہ**: نیویگیشن کے واضح بریڈ کرمبز اور باب کی پیش رفت کے اشاریے
- **رسائی پذیری**: کورس میں آسانی سے آگے بڑھنے کے لیے نیویگیشن کے یکساں طریقے
- **پیشہ ورانہ پیشکش**: جامعاتی طرز کا کورس ڈھانچہ جو تعلیمی اور کارپوریٹ تربیت کے لیے موزوں ہے
- **تعلیمی افادیت**: بہتر تنظیم کے ذریعے متعلقہ مواد تلاش کرنے کا وقت کم کیا گیا

#### تکنیکی نفاذ
- **نیویگیشن ہیڈرز**: 40 سے زائد دستاویزی فائلوں میں باب کی نیویگیشن یکساں بنائی گئی
- **فوٹر نیویگیشن**: پیش رفت کی یکساں رہنمائی اور باب مکمل ہونے کے اشاریے
- **باہمی روابط**: متعلقہ تصورات کو جوڑنے والا جامع اندرونی روابط کا نظام
- **بابوں کی نقشہ بندی**: ٹیمپلیٹس اور مثالیں واضح طور پر تعلیمی مقاصد سے منسلک

#### مطالعاتی رہنما میں بہتری
- **📚 جامع تعلیمی مقاصد**: مطالعاتی رہنما کو 8 ابواب کے نظام سے ہم آہنگ کرنے کے لیے ازسرِنو ترتیب دیا گیا
- **🎯 بابوں پر مبنی جائزہ**: ہر باب میں مخصوص تعلیمی مقاصد اور عملی مشقیں شامل ہیں
- **📋 پیش رفت کی نگرانی**: قابلِ پیمائش نتائج اور تکمیل کی چیک لسٹس کے ساتھ ہفتہ وار تعلیمی شیڈول
- **❓ جائزے کے سوالات**: پیشہ ورانہ نتائج کے ساتھ ہر باب کے لیے علم کی توثیق کے سوالات
- **🛠️ عملی مشقیں**: حقیقی تعیناتی کے منظرناموں اور مسائل کے ازالے پر مبنی عملی سرگرمیاں
- **📊 مہارت میں پیش رفت**: بنیادی تصورات سے انٹرپرائز طریقوں تک واضح ترقی، جس میں کیریئر کی ترقی پر توجہ دی گئی ہے
- **🎓 سرٹیفکیشن کا فریم ورک**: پیشہ ورانہ ترقی کے نتائج اور کمیونٹی میں شناخت کا نظام
- **⏱️ نظام الاوقات کا انتظام**: سنگِ میل کی توثیق کے ساتھ منظم 10 ہفتوں کا تعلیمی منصوبہ

### [v3.1.0] - 2025-09-17

#### متعدد ایجنٹس پر مشتمل AI حل میں بہتری
**اس ورژن میں بہتر ایجنٹ ناموں اور بہتر دستاویزات کے ذریعے متعدد ایجنٹس پر مشتمل ریٹیل حل کو بہتر بنایا گیا ہے.**

#### تبدیل کیا گیا
- **متعدد ایجنٹس کی اصطلاحات**: واضح فہم کے لیے ریٹیل ملٹی ایجنٹ حل میں ہر جگہ "Cora agent" کو "Customer agent" سے تبدیل کیا گیا
- **ایجنٹ کا آرکیٹیکچر**: تمام دستاویزات، ARM ٹیمپلیٹس اور کوڈ مثالوں کو یکساں "Customer agent" نام استعمال کرنے کے لیے اپ ڈیٹ کیا گیا
- **کنفیگریشن کی مثالیں**: اپ ڈیٹ شدہ نام گذاری کے طریقوں کے ساتھ ایجنٹ کنفیگریشن کے جدید طریقے
- **دستاویزات میں یکسانیت**: یقینی بنایا گیا کہ تمام حوالوں میں پیشہ ورانہ اور وضاحتی ایجنٹ نام استعمال ہوں

#### بہتر بنایا گیا
- **ARM ٹیمپلیٹ پیکیج**: Customer agent کے حوالوں کے ساتھ retail-multiagent-arm-template اپ ڈیٹ کیا گیا
- **آرکیٹیکچر کے خاکے**: اپ ڈیٹ شدہ ایجنٹ ناموں کے ساتھ Mermaid خاکوں کو تازہ کیا گیا
- **کوڈ کی مثالیں**: Python کلاسز اور نفاذ کی مثالوں میں اب CustomerAgent نام استعمال ہوتا ہے
- **ماحولیاتی متغیرات**: تمام تعیناتی اسکرپٹس کو استعمال کرنے کے لیے اپ ڈیٹ کیا گیا CUSTOMER_AGENT_NAME کے طریقے

#### بہتر بنایا گیا
- **ڈویلپر کا تجربہ**: دستاویزات میں ایجنٹ کے کردار اور ذمہ داریاں زیادہ واضح
- **پروڈکشن کے لیے تیاری**: انٹرپرائز نام گذاری کے طریقوں سے بہتر مطابقت
- **تعلیمی مواد**: تعلیمی مقاصد کے لیے زیادہ آسان فہم ایجنٹ نام
- **ٹیمپلیٹ کا قابلِ استعمال ہونا**: ایجنٹ کے افعال اور تعیناتی کے طریقوں کو سمجھنا آسان بنایا گیا

#### تکنیکی تفصیلات
- CustomerAgent کے حوالوں کے ساتھ Mermaid آرکیٹیکچر کے خاکے اپ ڈیٹ کیے گئے
- Python مثالوں میں CoraAgent کلاس ناموں کی جگہ CustomerAgent استعمال کیا گیا
- ARM ٹیمپلیٹ JSON کنفیگریشنز میں "customer" ایجنٹ قسم استعمال کرنے کے لیے ترمیم کی گئی
- ماحولیاتی متغیرات کو CORA سے اپ ڈیٹ کیا گیا_AGENT_* کی جگہ CUSTOMER_AGENT_* کے طریقے
- تمام تعیناتی کمانڈز اور کنٹینر کنفیگریشنز کو تازہ کیا گیا

### [v3.0.0] - 2025-09-12

#### بڑی تبدیلیاں - AI ڈویلپرز پر توجہ اور Microsoft Foundry کا انضمام
**یہ ورژن Microsoft Foundry کے انضمام کے ساتھ ریپوزٹری کو AI پر مرکوز ایک جامع تعلیمی وسیلے میں تبدیل کرتا ہے.**

#### شامل کیا گیا
- **🤖 AI-اولین تعلیمی راستہ**: AI ڈویلپرز اور انجینئرز کو ترجیح دیتے ہوئے مکمل ازسرِنو تنظیم
- **Microsoft Foundry انضمام گائیڈ**: AZD کو Microsoft Foundry سروسز سے جوڑنے کے لیے جامع دستاویزات
- **AI ماڈل کی تعیناتی کے طریقے**: ماڈل کے انتخاب، کنفیگریشن اور پروڈکشن تعیناتی کی حکمتِ عملیوں پر تفصیلی گائیڈ
- **AI ورکشاپ لیب**: AI ایپلیکیشنز کو AZD کے ذریعے تعینات کیے جانے کے قابل حل میں تبدیل کرنے کی 2-3 گھنٹے کی عملی ورکشاپ
- **پروڈکشن AI کے بہترین طریقے**: AI ورک لوڈز کو وسعت دینے، ان کی نگرانی کرنے اور محفوظ بنانے کے لیے انٹرپرائز کے لیے تیار طریقے
- **AI سے متعلق مسائل کے ازالے کی گائیڈ**: Microsoft Foundry Models، Cognitive Services اور AI تعیناتی کے مسائل کے ازالے کے لیے جامع رہنمائی
- **AI ٹیمپلیٹ گیلری**: پیچیدگی کی درجہ بندی کے ساتھ Microsoft Foundry ٹیمپلیٹس کا منتخب مجموعہ
- **ورکشاپ کا مواد**: عملی لیبز اور حوالہ جاتی مواد کے ساتھ مکمل ورکشاپ ڈھانچہ

#### بہتر بنایا گیا
- **README کا ڈھانچہ**: Microsoft Foundry Discord سے کمیونٹی کی دلچسپی کے 45% ڈیٹا کے ساتھ AI ڈویلپرز پر مرکوز
- **تعلیمی راستے**: طلبہ اور DevOps انجینئرز کے روایتی راستوں کے ساتھ AI ڈویلپرز کے لیے مخصوص تعلیمی سفر
- **ٹیمپلیٹ کی تجاویز**: منتخب AI ٹیمپلیٹس، بشمول azure-search-openai-demo، contoso-chat اور openai-chat-app-quickstart
- **کمیونٹی کا انضمام**: AI سے متعلق چینلز اور مباحثوں کے ساتھ Discord کمیونٹی کی بہتر معاونت

#### سیکیورٹی اور پروڈکشن پر توجہ
- **Managed Identity کے طریقے**: AI کے لیے مخصوص توثیق اور سیکیورٹی کنفیگریشنز
- **لاگت کی اصلاح**: AI ورک لوڈز کے لیے ٹوکن کے استعمال کی نگرانی اور بجٹ کنٹرولز
- **متعدد ریجنز میں تعیناتی**: عالمی سطح پر AI ایپلیکیشنز کی تعیناتی کی حکمتِ عملیاں
- **کارکردگی کی نگرانی**: AI سے متعلق میٹرکس اور Application Insights کا انضمام

#### دستاویزات کا معیار
- **خطی کورس ڈھانچہ**: ابتدائی سے جدید AI تعیناتی کے طریقوں تک منطقی پیش رفت
- **تصدیق شدہ URLs**: تمام بیرونی ریپوزٹری روابط کی تصدیق کی گئی اور ان تک رسائی ممکن ہے
- **مکمل حوالہ جاتی مواد**: تمام اندرونی دستاویزی روابط کی توثیق کی گئی اور وہ فعال ہیں
- **پروڈکشن کے لیے تیار**: حقیقی دنیا کی مثالوں کے ساتھ انٹرپرائز تعیناتی کے طریقے

### [v2.0.0] - 2025-09-09

#### بڑی تبدیلیاں - ریپوزٹری کی تنظیمِ نو اور پیشہ ورانہ بہتری
**یہ ورژن ریپوزٹری کے ڈھانچے اور مواد کی پیشکش میں ایک نمایاں تبدیلی کی نمائندگی کرتا ہے.**

#### شامل کیا گیا
- **منظم تعلیمی فریم ورک**: اب تمام دستاویزی صفحات میں تعارف، تعلیمی اہداف اور تعلیمی نتائج کے حصے شامل ہیں
- **نیویگیشن نظام**: پچھلے/تمام دستاویزات میں رہنمائی کے ساتھ تعلیمی پیش رفت کے لیے اگلے سبق کے روابط شامل کیے گئے
- **مطالعاتی رہنما**: تعلیمی مقاصد، عملی مشقوں اور جائزے کے مواد پر مشتمل جامع study-guide.md
- **پیشہ ورانہ پیشکش**: رسائی پذیری اور پیشہ ورانہ انداز بہتر بنانے کے لیے تمام ایموجی آئیکنز ہٹا دیے گئے
- **مواد کا بہتر ڈھانچہ**: تعلیمی مواد کی تنظیم اور روانی بہتر بنائی گئی

#### تبدیل کیا گیا
- **دستاویزات کا فارمیٹ**: تمام دستاویزات کو تعلیم پر مرکوز یکساں ڈھانچے کے مطابق معیاری بنایا گیا
- **نیویگیشن کا بہاؤ**: تمام تعلیمی مواد میں منطقی پیش رفت نافذ کی گئی
- **مواد کی پیشکش**: واضح اور پیشہ ورانہ فارمیٹنگ کی خاطر آرائشی عناصر ہٹا دیے گئے
- **روابط کا ڈھانچہ**: نئے نیویگیشن نظام کی معاونت کے لیے تمام اندرونی روابط اپ ڈیٹ کیے گئے

#### بہتر بنایا گیا
- **رسائی پذیری**: اسکرین ریڈرز کے ساتھ بہتر مطابقت کے لیے ایموجی پر انحصار ختم کیا گیا
- **پیشہ ورانہ ظاہری انداز**: صاف، تعلیمی طرز کی پیشکش جو انٹرپرائز تعلیم کے لیے موزوں ہے
- **تعلیمی تجربہ**: ہر سبق کے لیے واضح مقاصد اور نتائج پر مبنی منظم طریقۂ کار
- **مواد کی تنظیم**: متعلقہ موضوعات کے درمیان بہتر منطقی بہاؤ اور ربط

### [v1.0.0] - 2025-09-09

#### ابتدائی اجرا - جامع AZD تعلیمی ریپوزٹری

#### شامل کیا گیا
- **بنیادی دستاویزی ڈھانچہ**
  - آغاز کرنے کی مکمل گائیڈ سیریز
  - تعیناتی اور فراہمی کی جامع دستاویزات
  - مسائل کے ازالے کے تفصیلی وسائل اور ڈیبگنگ گائیڈز
  - تعیناتی سے پہلے توثیق کے ٹولز اور طریقۂ کار

- **آغاز کرنے کا ماڈیول**
  - AZD کی بنیادی باتیں: بنیادی تصورات اور اصطلاحات
  - انسٹالیشن گائیڈ: پلیٹ فارم کے لحاظ سے سیٹ اپ کی ہدایات
  - کنفیگریشن گائیڈ: ماحول کی ترتیب اور توثیق
  - پہلے پروجیکٹ کا ٹیوٹوریل: مرحلہ وار عملی تعلیم

- **تعیناتی اور فراہمی کا ماڈیول**
  - تعیناتی گائیڈ: مکمل ورک فلو کی دستاویزات
  - فراہمی کی گائیڈ: Bicep کے ساتھ کوڈ کے طور پر بنیادی ڈھانچہ
  - پروڈکشن تعیناتیوں کے بہترین طریقے
  - متعدد سروسز کے آرکیٹیکچر کے طریقے

- **تعیناتی سے پہلے توثیق کا ماڈیول**
  - صلاحیت کی منصوبہ بندی: Azure وسائل کی دستیابی کی توثیق
  - SKU کا انتخاب: سروس ٹئیرز کے لیے جامع رہنمائی
  - ابتدائی جانچ: خودکار توثیقی اسکرپٹس (PowerShell اور Bash)
  - لاگت کے تخمینے اور بجٹ کی منصوبہ بندی کے ٹولز

- **مسائل کے ازالے کا ماڈیول**
  - عام مسائل: اکثر پیش آنے والے مسائل اور ان کے حل
  - ڈیبگنگ گائیڈ: مسائل کے ازالے کے منظم طریقۂ کار
  - جدید تشخیصی تکنیکیں اور ٹولز
  - کارکردگی کی نگرانی اور اصلاح

- **وسائل اور حوالہ جات**
  - کمانڈ چیٹ شیٹ: ضروری کمانڈز کے لیے فوری حوالہ
  - لغت: اصطلاحات اور مخففات کی جامع وضاحتیں
  - عمومی سوالات: عام سوالات کے تفصیلی جوابات
  - بیرونی وسائل کے روابط اور کمیونٹی سے رابطے

- **مثالیں اور ٹیمپلیٹس**
  - سادہ ویب ایپلیکیشن کی مثال
  - جامد ویب سائٹ کی تعیناتی کا ٹیمپلیٹ
  - کنٹینر ایپلیکیشن کی کنفیگریشن
  - ڈیٹابیس کے انضمام کے طریقے
  - مائیکرو سروسز آرکیٹیکچر کی مثالیں
  - سرور لیس فنکشنز کے نفاذ

#### خصوصیات
- **متعدد پلیٹ فارمز کی معاونت**: Windows، macOS اور Linux کے لیے انسٹالیشن اور کنفیگریشن گائیڈز
- **متعدد مہارت کی سطحیں**: طلبہ سے لے کر پیشہ ور ڈویلپرز تک کے لیے تیار کردہ مواد
- **عملی توجہ**: عملی مثالیں اور حقیقی دنیا کے منظرنامے
- **جامع احاطہ**: بنیادی تصورات سے جدید انٹرپرائز طریقوں تک
- **سیکیورٹی کو اولین ترجیح**: پورے مواد میں سیکیورٹی کے بہترین طریقے شامل کیے گئے
- **لاگت کی اصلاح**: کم لاگت والی تعیناتیوں اور وسائل کے انتظام کے لیے رہنمائی

#### دستاویزات کا معیار
- **کوڈ کی تفصیلی مثالیں**: عملی اور آزمودہ کوڈ نمونے
- **مرحلہ وار ہدایات**: واضح اور قابلِ عمل رہنمائی
- **غلطیوں کا جامع انتظام**: عام مسائل کے لیے مسائل کے ازالے کی رہنمائی
- **بہترین طریقوں کا انضمام**: صنعتی معیارات اور سفارشات
- **ورژن کی مطابقت**: تازہ ترین Azure سروسز اور azd خصوصیات کے مطابق تازہ ترین

## مستقبل میں طے شدہ بہتریاں

### ورژن 3.1.0 (منصوبہ بند)
#### AI پلیٹ فارم کی توسیع
- **متعدد ماڈلز کی معاونت**: Hugging Face، Azure Machine Learning اور حسبِ ضرورت ماڈلز کے لیے انضمام کے طریقے
- **AI ایجنٹ فریم ورکس**: LangChain، Semantic Kernel اور AutoGen کی تعیناتیوں کے لیے ٹیمپلیٹس
- **RAG کے جدید طریقے**: Azure AI Search کے علاوہ ویکٹر ڈیٹابیس کے اختیارات (Pinecone، Weaviate وغیرہ)
- **AI کی مشاہدہ پذیری**: ماڈل کی کارکردگی، ٹوکن کے استعمال اور جوابات کے معیار کی بہتر نگرانی

#### ڈویلپر کا تجربہ
- **VS Code ایکسٹینشن**: AZD اور Microsoft Foundry کا مربوط ترقیاتی تجربہ
- **GitHub Copilot کا انضمام**: AI کی مدد سے AZD ٹیمپلیٹ تیار کرنا
- **انٹرایکٹو ٹیوٹوریلز**: AI منظرناموں کے لیے خودکار توثیق کے ساتھ عملی کوڈنگ مشقیں
- **ویڈیو مواد**: AI تعیناتیوں پر توجہ دینے والے بصری سیکھنے والوں کے لیے اضافی ویڈیو ٹیوٹوریلز

### ورژن 4.0.0 (منصوبہ بند)
#### انٹرپرائز AI کے طریقے
- **گورننس فریم ورک**: AI ماڈل گورننس، تعمیل اور آڈٹ ٹریلز
- **ملٹی ٹیننٹ AI**: الگ تھلگ AI سروسز کے ساتھ متعدد صارفین کو خدمات فراہم کرنے کے طریقے
- **ایج AI کی تعیناتی**: Azure IoT Edge اور کنٹینر انسٹینسز کے ساتھ انضمام
- **ہائبرڈ کلاؤڈ AI**: AI ورک لوڈز کے لیے ملٹی کلاؤڈ اور ہائبرڈ تعیناتی کے طریقے

#### جدید خصوصیات
- **AI پائپ لائن آٹومیشن**: Azure Machine Learning پائپ لائنز کے ساتھ MLOps کا انضمام
- **جدید سیکیورٹی**: زیرو ٹرسٹ کے طریقے، نجی اینڈ پوائنٹس اور جدید خطرات سے تحفظ
- **کارکردگی کی اصلاح**: زیادہ تھروپٹ والی AI ایپلیکیشنز کے لیے جدید ٹیوننگ اور اسکیلنگ کی حکمتِ عملیاں
- **عالمی تقسیم**: AI ایپلیکیشنز کے لیے مواد کی ترسیل اور ایج کیشنگ کے طریقے

### ورژن 3.0.0 (منصوبہ بند) - موجودہ ریلیز سے منسوخ شدہ
#### مجوزہ اضافے - اب v3.0.0 میں نافذ شدہ
- ✅ **AI پر مرکوز مواد**: Microsoft Foundry کا جامع انضمام (مکمل)
- ✅ **انٹرایکٹو ٹیوٹوریلز**: AI ورکشاپ کی عملی لیب (مکمل)
- ✅ **جدید سیکیورٹی ماڈیول**: AI سے متعلق مخصوص سیکیورٹی کے طریقے (مکمل)
- ✅ **کارکردگی کی بہتری**: AI ورک لوڈ کو بہتر بنانے کی حکمتِ عملیاں (مکمل)

### ورژن 2.1.0 (منصوبہ بند) - ورژن 3.0.0 میں جزوی طور پر نافذ
#### معمولی بہتریاں — کچھ موجودہ ریلیز میں مکمل
- ✅ **اضافی مثالیں**: AI پر مرکوز تعیناتی کے منظرنامے (مکمل)
- ✅ **وسیع تر سوالات و جوابات**: AI سے متعلق مخصوص سوالات اور خرابیوں کا ازالہ (مکمل)
- **ٹولز کا انضمام**: IDE اور ایڈیٹر کے انضمام سے متعلق بہتر رہنما
- ✅ **نگرانی میں توسیع**: AI سے متعلق مخصوص نگرانی اور الرٹ کے طریقے (مکمل)

#### آئندہ ریلیز کے لیے ابھی منصوبہ بند
- **موبائل کے لیے موزوں دستاویزات**: موبائل پر سیکھنے کے لیے جواب دہ ڈیزائن
- **آف لائن رسائی**: ڈاؤن لوڈ کے قابل دستاویزی پیکیجز
- **IDE کا بہتر انضمام**: AZD + AI ورک فلو کے لیے VS Code ایکسٹینشن
- **کمیونٹی ڈیش بورڈ**: کمیونٹی کے حقیقی وقت کے اعدادوشمار اور تعاون کی نگرانی

## تبدیلیوں کے نوشتہ میں تعاون

### تبدیلیوں کی اطلاع دینا
اس ریپوزٹری میں تعاون کرتے وقت، براہِ کرم یقینی بنائیں کہ تبدیلیوں کے نوشتہ میں درج اندراجات میں یہ شامل ہوں:

1. **ورژن نمبر**: سیمینٹک ورژننگ کے مطابق (major.minor.patch)
2. **تاریخ**: YYYY-MM-DD فارمیٹ میں ریلیز یا اپ ڈیٹ کی تاریخ
3. **زمرہ**: شامل کیا گیا، تبدیل کیا گیا، فرسودہ، ہٹایا گیا، درست کیا گیا، سیکیورٹی
4. **واضح وضاحت**: تبدیلی کی مختصر وضاحت
5. **اثرات کا جائزہ**: تبدیلیاں موجودہ صارفین پر کیسے اثر انداز ہوتی ہیں

### تبدیلیوں کے زمرے

#### شامل کیا گیا
- نئی خصوصیات، دستاویزات کے حصے یا صلاحیتیں
- نئی مثالیں، ٹیمپلیٹس یا سیکھنے کے وسائل
- اضافی ٹولز، اسکرپٹس یا یوٹیلٹیز

#### تبدیل کیا گیا
- موجودہ فعالیت یا دستاویزات میں ترمیم
- وضاحت یا درستگی بہتر بنانے کے لیے اپ ڈیٹس
- مواد یا تنظیمِ نو کی ساخت میں تبدیلیاں

#### فرسودہ
- ایسی خصوصیات یا طریقے جنہیں مرحلہ وار ختم کیا جا رہا ہے
- دستاویزات کے وہ حصے جنہیں ہٹانے کا منصوبہ ہے
- ایسے طریقے جن کے بہتر متبادل دستیاب ہیں

#### ہٹایا گیا
- ایسی خصوصیات، دستاویزات یا مثالیں جو اب متعلقہ نہیں رہیں
- پرانے ہو چکے معلوماتی مواد یا فرسودہ طریقے
- غیر ضروری یا یکجا کیا گیا مواد

#### درست کیا گیا
- دستاویزات یا کوڈ کی غلطیوں کی اصلاح
- رپورٹ کردہ مسائل یا دشواریوں کا حل
- درستگی یا فعالیت میں بہتری

#### سیکیورٹی
- سیکیورٹی سے متعلق بہتریاں یا اصلاحات
- سیکیورٹی کے بہترین طریقوں سے متعلق اپ ڈیٹس
- سیکیورٹی کی کمزوریوں کا حل

### سیمینٹک ورژننگ کے رہنما اصول

#### میجر ورژن (X.0.0)
- ایسی تبدیلیاں جو مطابقت توڑتی ہیں اور صارف کی کارروائی درکار ہوتی ہے
- مواد یا تنظیم کی ساخت میں نمایاں تبدیلی
- ایسی تبدیلیاں جو بنیادی طریقۂ کار یا لائحۂ عمل کو بدل دیتی ہیں

#### مائنر ورژن (X.Y.0)
- نئی خصوصیات یا مواد کا اضافہ
- ایسی بہتریاں جو پچھلے ورژنز کے ساتھ مطابقت برقرار رکھتی ہیں
- اضافی مثالیں، ٹولز یا وسائل

#### پیچ ورژن (X.Y.Z)
- بگ کی اصلاحات اور درستگیاں
- موجودہ مواد میں معمولی بہتریاں
- وضاحتیں اور چھوٹی بہتریاں

## کمیونٹی کی آرا اور تجاویز

ہم اس تعلیمی وسیلے کو بہتر بنانے کے لیے کمیونٹی کی آرا کی بھرپور حوصلہ افزائی کرتے ہیں:

### رائے کیسے دیں
- **GitHub کے ایشوز**: مسائل کی اطلاع دیں یا بہتریاں تجویز کریں (AI سے متعلق مسائل کا خیرمقدم ہے)
- **Discord پر مباحثے**: خیالات کا تبادلہ کریں اور Microsoft Foundry کمیونٹی کے ساتھ رابطے میں رہیں
- **پُل ریکوئسٹس**: مواد میں براہِ راست بہتری کے لیے تعاون کریں، خاص طور پر AI ٹیمپلیٹس اور رہنما دستاویزات میں
- **Microsoft Foundry Discord**: شرکت کریں #AZD + AI مباحثوں کے لیے Azure چینل
- **کمیونٹی فورمز**: Azure ڈویلپرز کے وسیع تر مباحثوں میں شرکت کریں

### رائے کے زمرے
- **AI مواد کی درستگی**: AI سروس کے انضمام اور تعیناتی کی معلومات میں اصلاحات
- **سیکھنے کا تجربہ**: AI ڈویلپرز کے لیے سیکھنے کے بہتر سلسلے کی تجاویز
- **AI مواد کی کمی**: اضافی AI ٹیمپلیٹس، طریقوں یا مثالوں کی درخواستیں
- **رسائی پذیری**: مختلف ضروریات کے مطابق سیکھنے کو بہتر بنانا
- **AI ٹولز کا انضمام**: AI ڈیولپمنٹ ورک فلو کے بہتر انضمام کے لیے تجاویز
- **پروڈکشن AI کے طریقے**: انٹرپرائز AI تعیناتی کے طریقوں کی درخواستیں

### جواب دینے کا عزم
- **ایشو کا جواب**: رپورٹ کردہ مسائل کے لیے 48 گھنٹوں کے اندر
- **فیچر کی درخواستیں**: ایک ہفتے کے اندر جائزہ
- **کمیونٹی کی شراکتیں**: ایک ہفتے کے اندر جائزہ
- **سیکیورٹی کے مسائل**: فوری ترجیح اور تیز رفتار جواب

## دیکھ بھال کا شیڈول

### باقاعدہ اپ ڈیٹس
- **ماہانہ جائزے**: مواد کی درستگی اور لنکس کی توثیق
- **سہ ماہی اپ ڈیٹس**: مواد میں بڑے اضافے اور بہتریاں
- **ششماہی جائزے**: جامع تنظیمِ نو اور بہتری
- **سالانہ ریلیزز**: نمایاں بہتریوں کے ساتھ میجر ورژن کی اپ ڈیٹس

### نگرانی اور کوالٹی اشورنس
- **خودکار ٹیسٹنگ**: کوڈ کی مثالوں اور لنکس کی باقاعدہ توثیق
- **کمیونٹی کی آرا کا انضمام**: صارفین کی تجاویز کو باقاعدگی سے شامل کرنا
- **ٹیکنالوجی کی اپ ڈیٹس**: تازہ ترین Azure سروسز اور azd ریلیزز سے مطابقت
- **رسائی پذیری کے آڈٹس**: شمولیتی ڈیزائن کے اصولوں کا باقاعدہ جائزہ

## ورژن سپورٹ پالیسی

### موجودہ ورژن کی معاونت
- **تازہ ترین میجر ورژن**: باقاعدہ اپ ڈیٹس کے ساتھ مکمل معاونت
- **پچھلا میجر ورژن**: 12 ماہ تک سیکیورٹی اپ ڈیٹس اور اہم اصلاحات
- **پرانے ورژنز**: صرف کمیونٹی کی معاونت، سرکاری اپ ڈیٹس نہیں

### منتقلی سے متعلق رہنمائی
جب میجر ورژن جاری کیے جاتے ہیں، تو ہم فراہم کرتے ہیں:
- **منتقلی کے رہنما**: منتقلی کے لیے مرحلہ وار ہدایات
- **مطابقت سے متعلق نوٹس**: مطابقت توڑنے والی تبدیلیوں کی تفصیلات
- **ٹول کی معاونت**: منتقلی میں مدد کے لیے اسکرپٹس یا یوٹیلٹیز
- **کمیونٹی کی معاونت**: منتقلی سے متعلق سوالات کے لیے مخصوص فورمز

---

**نیویگیشن**
- **پچھلا سبق**: [مطالعے کی رہنما دستاویز](resources/study-guide.md)
- **اگلا سبق**: واپس جائیں [مرکزی README](README.md)

**باخبر رہیں**: سیکھنے کے مواد کی نئی ریلیزز اور اہم اپ ڈیٹس کے بارے میں اطلاعات حاصل کرنے کے لیے اس ریپوزٹری کو واچ کریں۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->