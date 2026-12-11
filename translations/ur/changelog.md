# تبدیلیوں کا ریکارڈ - ابتدائی افراد کے لیے AZD

## تعارف

یہ تبدیلیوں کا ریکارڈ AZD For Beginners ریپوزٹری میں تمام قابل ذکر تبدیلیوں، اپ ڈیٹس اور بہتریوں کی دستاویز ہے۔ ہم معنوی ورژننگ کے اصولوں پر عمل کرتے ہیں اور یہ ریکارڈ برقرار رکھتے ہیں تاکہ صارفین ورژنوں کے درمیان تبدیلیاں سمجھ سکیں۔

## سیکھنے کے مقاصد

اس ریکارڈ کا جائزہ لے کر آپ:
- نئی خصوصیات اور شامل کردہ مواد سے باخبر رہیں گے
- موجودہ دستاویزات میں کی گئی بہتریوں کو سمجھیں گے
- درستگی یقینی بنانے کے لیے بگ فکسز اور اصلاحات پر نظر رکھیں گے
- وقت کے ساتھ تعلیمی مواد کے ارتقا کا جائزہ لیں گے

## سیکھنے کے نتائج

تبدیلیوں کے اندراجات کا جائزہ لینے کے بعد آپ اس قابل ہوں گے کہ:
- سیکھنے کے لیے دستیاب نئے مواد اور وسائل کی نشاندہی کریں
- سمجھیں کہ کن حصوں کو اپ ڈیٹ یا بہتر بنایا گیا ہے
- جدید ترین مواد کی بنیاد پر اپنا تعلیمی راستہ طے کریں
- مستقبل کی بہتریوں کے لیے آرا اور تجاویز دیں

## ورژن کی تاریخ

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry extension 1.0 اب عمومی طور پر دستیاب ہے

یہ `microsoft.foundry` 1.0 بنڈل **جاری اور عمومی طور پر دستیاب ہے**, جیسا کہ اعلان کیا گیا تھا [5 نومبر 2026 کو](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)۔ کورس اب آنے والی ریلیز کے بجائے جاری شدہ GA ورک فلو سکھاتا ہے۔ آغاز کے لیے AZD **1.37.0 یا اس کے بعد کا ورژن** اور `azd ext install microsoft.foundry`.

#### اس کورس اپ ڈیٹ میں دستیاب
- انگریزی رہنمائی میں GA بنڈل کو تنصیب کا طے شدہ طریقہ بنایا گیا ہے اور اس کی سات بنیادی ایکسٹینشنز کی وضاحت کی گئی ہے جن کے ورژن آزادانہ طور پر مقرر ہوتے ہیں۔
- ایک [ہوسٹڈ ایجنٹ کی مرحلہ وار رہنمائی](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) میں اصل Python Agent Framework Responses API نمونہ، موجودہ uv، Python 3.13+، نئے/موجودہ پروجیکٹ کا انتخاب، ماڈل کا دوبارہ استعمال، اور اس کا جائزہ شامل ہے `azure.yaml`.
- مقامی سے کلاؤڈ ورک فلو میں Agent Inspector کی جانچ، Azure پر مبنی ماڈل کالز کے اخراجات، ریموٹ کوڈ بلڈز، تعینات شدہ سروس کی کال، کلاؤڈ ٹریسنگ، تعیناتی کا پیش نظارہ، لاگز اور تشخیص شامل ہیں۔
- علیحدہ تشخیصی رہنمائی میں ڈیٹاسیٹس کی تیاری اور جائزہ/معیارات، نامزد تشخیص کی ترتیب، اثاثوں کی رجسٹریشن اور نتائج کا معائنہ شامل ہے۔ پرانی تشخیصی/اصلاح کی ہدایات موجودہ ریلیز کی بنیاد نہیں بلکہ منتقلی کی تاریخ کا حصہ ہیں۔
- Foundry CI/CD رہنمائی میں رنر ایکسٹینشن کی تنصیب، تصدیق شدہ تعیناتی، تشخیصی اثاثوں/تک رسائی اور ایک واضح معیار کا گیٹ شامل ہے۔
- صفائی کی رہنمائی نئے بنائے گئے اور دوبارہ استعمال شدہ Foundry پروجیکٹس میں فرق واضح کرتی ہے۔ ورکشاپ اپنے نمونے سے مخصوص ٹیسٹ بدلے بغیر علیحدہ GA مشق کا لنک دیتی ہے۔
- کورس کی نیویگیشن، تعلیمی مقاصد، سیٹ اپ کی شرائط، چیٹ شیٹ، عمومی سوالات اور مطالعے کی رہنمائی GA ورک فلو کے مطابق ہیں۔ تیار کردہ تراجم میں دستی ترمیم نہیں کی جاتی۔

#### جائزے کا دائرہ
- یہ GA اعلان، منسلک Microsoft Learn رہنمائی اور اصل نمونے کی ترتیب پر مبنی ہے۔ Azure پر براہ راست وسائل کی فراہمی، تعیناتی، ماڈل کال یا تشخیص نہیں کی گئی۔
- بنڈل کا GA ہونا ہر اختیاری خصوصیت، آزاد ایکسٹینشن یا SDK کے GA ہونے کی ضمانت نہیں، نہ ہی مثالوں کو پروڈکشن کے لیے مصدقہ بناتا ہے۔

### [v3.24.0]- 2026-11-04

#### درست کیا گیا
- انگریزی کورس کی نیویگیشن، منتقل شدہ صفحات کے راستے، گم شدہ اینکرز اور متروک بیرونی حوالہ جات درست کیے گئے، جن میں پروڈکشن AI گائیڈ کا Chapter 2 لنک بھی شامل ہے۔
- موجودہ رہنمائی کا شائع شدہ AZD 1.37.2، agents 1.0.0-beta.23 اور evaluations 1.0.0-beta.2 کے مقابلے میں جائزہ لیا گیا۔ علیحدہ `azd ai eval` ورک فلو اور اصلاح کی ترتیب کی منتقلی دستاویزی شکل میں درج کی گئی۔
- غیر معاون CLI فلیگز، توثیق کی حدود، سادہ متن میں ماحول/خفیہ معلومات کی رہنمائی، انفراسٹرکچر اپ ڈیٹس، ماڈل کی ترتیب اور نقصان دہ بحالی کی مثالیں درست کی گئیں۔
- ورکشاپ کو موجودہ AI Agents نمونے کے مطابق تازہ کیا گیا، جس میں اصل hooks، ترتیب کے ان پٹس، تشخیصی ٹیسٹ، red-teaming کے نقطہ ہائے آغاز اور مشاہدہ پذیری شامل ہیں۔
- مثالی نفاذ سے متعلق دعوے درست کیے گئے اور متعلقہ ایپلی کیشن/انفراسٹرکچر/ترتیب کے مسائل حل کیے گئے۔ ریٹیل آرکیٹیکچر کے مواد کو واضح طور پر مکمل قابل عمل ایپلی کیشن سے الگ قرار دیا گیا ہے۔
- CodeQL زبانوں کا میٹرکس بحال کیا گیا، dev container کے لیے معاون Node.js 24 منتخب کیا گیا، اور سیٹ اپ کی توثیق کرنے والے ٹولز کو ناکام ورژن کمانڈز رپورٹ کرنے کے قابل بنایا گیا۔

#### شامل کیا گیا
- صرف انگریزی کے لیے آف لائن لنک/اینکر چیکر، ریگریشن ٹیسٹ اور دستاویزات کا ایک ورک فلو جو ورکشاپ کو strict mode میں بھی build کرتا ہے۔ تیار کردہ تراجم اور ترجمہ شدہ تصاویر شامل نہیں ہیں۔

#### توثیق کا دائرہ
- ماخذ، نحو، ترتیب، مقامی رویے اور نیٹ ورک لنکس کی جانچ سے Azure پر براہ راست تعیناتی کی قابلیت، کوٹہ، RBAC، علاقائی ماڈل کی دستیابی، بلنگ، سکیورٹی کی مطابقت یا پروڈکشن کے لیے تیاری ثابت نہیں ہوتی۔
- نیچے کے پرانے اندراجات تاریخی ریکارڈ ہیں، موجودہ کمانڈز یا ریلیز کی ہدایات نہیں۔

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 کی تجدید: موجودہ ورژن کی اپ ڈیٹ
**یہ ورژن کورس کی دوبارہ توثیق کرتا ہے `azd` `1.27.1` (جولائی 2026، تازہ ترین مستحکم ریلیز) اور موجودہ پیش نظارہ AI agent extension کے مقابلے میں `azure.ai.agents` `1.0.0-beta.5`، اور 1.26.0، 1.27.0 اور 1.27.1 کی ریلیز کے بعد تمام توثیقی بینرز کو تازہ کرتا ہے.**

#### تبدیل کیا گیا
- **✅ توثیق کی بنیاد اپ ڈیٹ کی گئی** سے `azd 1.25.6` (جون 2026) تک `azd 1.27.1` (جولائی 2026) روٹ README، تمام ابواب کی README فائلوں، Chapter 1 کے dev-container سبق (بشمول مقررہ ورژن کی مثالوں)، Chapter 4 کے custom-templates سبق، Chapter 5 کے multi-agent سبق اور ورکشاپ کی دستاویزات میں
- **🤖 Chapter 2 کی بنیاد تازہ کی گئی** سے `azd 1.23.12` (مارچ 2026) تک `azd 1.27.1` ان میں `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`، اور `microsoft-foundry-integration.md`؛ توثیقی نوٹس کی تاریخیں 2026-07-13 کر دی گئیں
- **🧩 AI agent extension کا ورژن بڑھایا گیا** سے `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` موجودہ ورژن `1.0.0-beta.5` تک، Chapter 2 کے README اور `agents.md`
- **🧪 ورکشاپ کی توثیق کی مثال** (`azd version` آؤٹ پٹ) کو اپ ڈیٹ کیا گیا `1.27.1`

#### متعلقہ azd ریلیز کے بارے میں نوٹس (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Flex Consumption پر Azure Functions کے لیے Go کی معاونت، `azd config sub-filter` ہر ٹیننٹ کے لیے سبسکرپشن فلٹرز، خود کفیل ایکسٹینشن بنڈلز (`azd x pack --bundle`)، اور `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Azure AI Foundry پروجیکٹس/ایجنٹس کو براہ راست ماڈل کریں `azure.yaml` (Bicep کے بغیر/Terraform کے بغیر ابتدا)، App Service کے لیے کنٹینر تعیناتی کی معاونت (`host: appservice` + `language: docker`)، براہ راست `-s/--source` کے لیے `azd extension` کمانڈز، اور `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` فلیگ برائے `azd extension install`، متروک ماڈلز کو کیٹلاگ سے خارج کرنا/طے شدہ طور پر کوٹے کے پرامپٹس، اور کئی بگ فکسز

#### اپ ڈیٹ کردہ فائلیں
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

#### ابتدائی افراد کے لیے خلا پُر کرنا #2: ٹیمپلیٹ کی تخلیق، Dev Containers، Pulumi، Azure DevOps، Service Principals اور مزید
**یہ ورژن azd-coverage تجزیے سے سامنے آنے والے باقی درمیانی درجے کے خلا پُر کرتا ہے: اپنا ٹیمپلیٹ بنانے اور شائع کرنے کا طریقہ، قابل اعادہ dev-container/Codespaces ماحول، Pulumi انفراسٹرکچر فراہم کنندہ، Azure DevOps CI/CD کی مرحلہ وار رہنمائی، service-principal توثیق، ہوسٹ کے انتخاب کی رہنمائی (AKS/Spring Apps), `azd restore`/`azd package` کی وضاحتیں، hook کی خرابیوں کا انتظام، اور ٹیم/مشترکہ ماحول کے طریقے.**

#### شامل کیا گیا
- **🧱 Chapter 4 کا نیا سبق** `docs/chapter-04-infrastructure/custom-templates.md` — اپنا azd ٹیمپلیٹ بنانا: مطلوبہ ساخت (`azure.yaml`, `infra/`, `src/`)، `metadata.template` فیلڈ، انفراسٹرکچر کو پیرامیٹرز میں تبدیل کرنا، استعمال کرتے ہوئے `uniqueString()` ریسورس ٹوکن اور `azd-env-name` ٹیگ، مقامی جانچ بذریعہ `azd init --template <local-path>`، GitHub پر اشاعت اور Awesome AZD گیلری میں جمع کرانا
- **📦 Chapter 1 کا نیا سبق** `docs/chapter-01-foundation/dev-containers.md` — Dev Containers اور GitHub Codespaces کے ساتھ قابل اعادہ azd ماحول: ایک مختصر `.devcontainer/devcontainer.json` سرکاری استعمال کرتے ہوئے `ghcr.io/azure/azure-dev/azd` فیچر، زبان سے مخصوص فیچرز، `docker-in-docker` کنٹینر ہوسٹس کے لیے، اور `azd auth login --use-device-code` ریموٹ سائن اِن کے لیے
- **🧩 azd کے ساتھ Pulumi** میں سیکشن `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`، Pulumi فولڈر کی ساخت، azd ماحول سے منسلک stacks، مطلوبہ آؤٹ پٹس/ٹیگنگ، اور یکساں `azd up` / `azd down` ورک فلو
- **🎯 ہوسٹ کے انتخاب کی رہنمائی** میں `docs/chapter-04-infrastructure/provisioning.md` — ابتدائی افراد کے لیے آسان موازنہ `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`، اور `springapp`، نیز AKS یا Azure Spring Apps منتخب کرنے کے بارے میں رہنمائی
- **🛠️ Azure DevOps CI/CD کی مرحلہ وار رہنمائی** میں `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`، ورک لوڈ شناخت کے فیڈریشن کے ساتھ سروس کنکشن (OIDC)، تیار کردہ `azure-dev.yml`، اور متغیر گروپ کا سیٹ اپ
- **🔑 Service Principals (پیٹرن 4)** میں شامل کیا گیا `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`، غیر متعامل `azd auth login` کلائنٹ سیکرٹ بمقابلہ فیڈریٹڈ/OIDC اسناد، استعمال کا موقع اور اسناد کا محفوظ ذخیرہ
- **🪝 Hook کی خرابیوں کا انتظام** میں ذیلی سیکشن `docs/chapter-04-infrastructure/deployment-guide.md` — ایگزٹ کوڈز اور `set -e`, `continueOnError`، hooks کو الگ سے جانچنا بذریعہ `azd hooks run`، آپریٹنگ سسٹم سے مخصوص شیلز، اور `--debug`
- **👥 ٹیم / مشترکہ ماحول** میں سیکشن `docs/chapter-03-configuration/configuration.md` — اس میں کیا موجود ہے `.azure/`، gitignore میں کیا شامل کرنا ہے، ہر ڈویلپر کے لیے ماحول، `azd env list`/`select`، اور CI میں ماحول کی اقدار فراہم کرنا/CD
- **🧰 `azd restore` اور توسیع شدہ `azd package`** میں وضاحتیں `resources/cheat-sheet.md` — تعیناتی کے بغیر انحصارات بحال کرنا اور قابل تعیناتی آرٹیفیکٹ بنانا

#### تبدیل کیا گیا
- **🧭 Chapter 4 کے اسباق کی جدول** میں نیا سبق "اپنا ٹیمپلیٹ بنانا" شامل کرنے کے لیے اپ ڈیٹ کیا گیا (سبق 3)
- **🧭 Chapter 1 کے اسباق کی جدول** میں نیا سبق "Dev Containers اور Codespaces" شامل کرنے کے لیے اپ ڈیٹ کیا گیا (سبق 5)؛ نیویگیشن فوٹرز کو ان کے درمیان مربوط کیا گیا `bring-your-own-app.md` اور `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### ابتدائی افراد کے لیے خلا پُر کرنا: عملی Multi-Agent سبق، "اپنی ایپ لائیں"، Terraform اور CI/CD کی مرحلہ وار رہنمائی
**یہ ورژن دو نئے عملی اسباق شامل کر کے ابتدائی افراد کی مکمل رہنمائی میں سب سے بڑے خلا پُر کرتا ہے (قابل تعیناتی multi-agent مرحلہ وار رہنمائی اور موجودہ ایپ میں azd شامل کرنا)، ابتدائی افراد کے لیے آسان hooks کا تعارف، azd کے ساتھ Terraform کا سیکشن، GitHub Actions پائپ لائن کی مرحلہ وار رہنمائی، نئی پیش نظارہ ایکسٹینشنز کی وضاحت اور تعیناتی کی توثیق کی واضح چیک لسٹ.**

#### شامل کیا گیا
- **🤝 Chapter 5 کا نیا سبق** `docs/chapter-05-multi-agent/multi-agent-basics.md` — دو ایجنٹس کی مکمل عملی، قابل تعیناتی مرحلہ وار رہنمائی (آرکسٹریٹر + ماہرین) ایک حقیقی ٹیمپلیٹ استعمال کرتے ہوئے (`contoso-creative-writer`)، جس میں multi-agent کے استعمال کا موقع، `azd up` ورک فلو، تعینات شدہ وسائل کو سمجھنا، ایجنٹس کے درمیان ٹریسنگ، تخصیص اور صفائی شامل ہیں
- **📦 Chapter 1 کا نیا سبق** `docs/chapter-01-foundation/bring-your-own-app.md` — موجودہ پروجیکٹ میں azd شامل کرنے کا طریقہ بذریعہ `azd init` ("موجودہ ڈائریکٹری میں کوڈ استعمال کریں")، سمجھنا `azure.yaml` اور `infra/`, `azd infra generate`، ہوسٹ کی شناخت اور تعیناتی بذریعہ `azd up`
- **🌐 azd کے ساتھ Terraform** میں سیکشن شامل کیا گیا `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` کی ترتیب، `.tf` فولڈر کی ساخت، مطلوبہ `AZURE_*` آؤٹ پٹس اور `azd-env-name` ٹیگنگ، اور یکساں `azd up` / `azd down` ورک فلو (اس خلا کو پُر کرتا ہے جہاں Terraform کی معاونت کا دعویٰ تھا مگر صرف Bicep دکھایا گیا تھا)
- **⚙️ GitHub Actions کی مرحلہ وار رہنمائی** `docs/chapter-08-production/production-ai-practices.md` میں — GitHub ریپو سے خودکار ڈپلائیز تک: `azd pipeline config`، OIDC فیڈریٹڈ اسناد (محفوظ کیے گئے سیکریٹس کے بغیر)، تیار کردہ `azure-dev.yml`، اور سیکریٹس بمقابلہ ویری ایبلز کے بارے میں رہنمائی
- **🪝 ابتدائی افراد کے لیے "ہُکس میں نئے ہیں؟" تعارف** `docs/chapter-04-infrastructure/deployment-guide.md` میں — ہُک کیا ہے، ہُک مراحل کی ایک جدول، پہلا مختصر ہُک، اور `azd hooks run` کے ذریعے ہُکس دستی طور پر چلانا
- **✅ "اپنی ڈپلائمنٹ کی تصدیق کریں" چیک لسٹ** `docs/chapter-01-foundation/first-project.md` کے مرحلہ 5 میں شامل کی گئی — اسموک ٹیسٹ، ہیلتھ اینڈپوائنٹ کی جانچ، اور کامیابی کے واضح معیار
- **🧩 نئے پری ویو ایکسٹینشنز کی وضاحت** `azure.ai.skills` اور `azure.ai.connections` (یہ کیا ہیں اور انہیں کب استعمال کرنا چاہیے) `docs/chapter-08-production/production-ai-practices.md` میں

#### تبدیل کیا گیا
- **🧭 باب 5 کے اسباق کی جدول** درست کی گئی: `multi-agent-basics.md` اب سبق 1 ہے (واحد سبق جس میں مکمل طور پر عملی کام ہے)، اور واضح طور پر بتایا گیا ہے کہ سبق 2 باب 6 میں ہے اور ریٹیل منظرنامہ ایک آرکیٹیکچر بلیوپرنٹ ہے، ایک کمانڈ سے چلنے والا ٹیمپلیٹ نہیں
- **🧭 باب 1 کے اسباق کی جدول** میں اب نیا "اپنی ایپ لائیں" سبق (سبق 4) شامل ہے
- **🔗 نیویگیشن فوٹرز** اپ ڈیٹ کیے گئے: `first-project.md` اب آگے `bring-your-own-app.md` سے لنک کرتا ہے

#### درست کیا گیا
- **🧱 "دعویٰ کیا گیا لیکن موجود نہیں" والے Terraform خلا کو پُر کیا گیا** — کورس میں پہلے Terraform سپورٹ کا حوالہ تھا، مگر اسے دکھایا نہیں گیا تھا
- **🔀 باب 5 کے گمراہ کن باہمی لنکس درست کیے گئے** جن سے یہ تاثر ملتا تھا کہ مکمل ملٹی ایجنٹ نفاذ موجود ہے، حالاں کہ صرف آرکیٹیکچر بلیوپرنٹ تھا

#### اپ ڈیٹ کی گئی فائلیں
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(نئی)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(نئی)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### AZD 1.25.6 کی تازہ کاری، ایجنٹ کے مکمل لائف سائیکل کے کمانڈز اور Aspire کی نئی برانڈنگ
**اس ورژن میں کورس کی توثیق `azd` `1.25.6` (جون 2026) اور `azure.ai.agents` `0.1.40-preview` ایکسٹینشن کے مطابق دوبارہ کی گئی ہے، AI رہنمائی کو "ایجنٹ کا ڈھانچا تیار کریں" سے بڑھا کر ایجنٹ کے مکمل لائف سائیکل (ٹیسٹ → جانچ → بہتر بنانا → معائنہ → حذف کرنا) تک پھیلایا گیا ہے، نئے `azure.ai.skills` اور `azure.ai.connections` پری ویو ایکسٹینشنز کی نشاندہی کی گئی ہے، اور پروڈکٹ کی ".NET Aspire" → "Aspire" ری برانڈنگ کا ذکر ہے۔**

#### شامل کیا گیا
- **🔁 دستاویزات میں ابتدائی افراد اور AI انجینئرز کے لیے ایجنٹ کے مکمل لائف سائیکل کی رہنمائی:**
  - `docs/chapter-01-foundation/azd-basics.md` — ایکسٹینشنز اور AI کمانڈز کے سیکشن میں لائف سائیکل کی جدول (ڈھانچا تیار کریں → ٹیسٹ کریں → پیمائش کریں → بہتر بنائیں → معائنہ کریں → صاف کریں) شامل کی گئی
  - `docs/chapter-08-production/production-ai-practices.md` — "ایجنٹ کے لائف سائیکل کا انتظام" کا نیا سیکشن، جس میں `azd ai agent invoke`، `endpoint show`، `eval generate`، `optimize`، `code download`، اور `delete --force` شامل ہیں
  - `resources/cheat-sheet.md` — AI ایجنٹ کمانڈز میں `invoke`، `endpoint show`، `eval generate`، `optimize`، `code download`، اور `delete --force` شامل کرکے اسے وسیع کیا گیا
- **🧩 نئے پری ویو ایکسٹینشنز** کی دستاویز بندی کی گئی: `azure.ai.skills` (دوبارہ استعمال کے قابل ایجنٹ مہارتیں) اور `azure.ai.connections` (Foundry کنکشنز) ایکسٹینشنز کی جدول اور چیٹ شیٹ میں شامل کیے گئے
- **⏱️ جوابی وقت سے متعلق رہنمائی** — `azd ai agent invoke` کی مثالوں میں اب بتایا گیا ہے کہ یہ کُل تاخیر اور پہلے بائٹ تک کا وقت پرنٹ کرتا ہے
- **📌 ورژن بینر** روٹ README میں شامل کیا گیا، جو سیکھنے والوں کو `azd version` اور `azd upgrade` کی جانب رہنمائی کرتا ہے

#### تبدیل کیا گیا
- **✅ توثیق کی بنیادی سطح اپ ڈیٹ کی گئی** — تمام بابوں کے READMEs اور ورکشاپ دستاویزات میں `azd 1.23.12` (مارچ 2026) سے `azd 1.25.6` (جون 2026) تک
- **🤖 باب 2 کے ایکسٹینشن نوٹ** کو `azure.ai.agents` `0.1.18-preview` سے `0.1.40-preview` میں اپ ڈیٹ کیا گیا
- **🧪 ورکشاپ کی توثیق کی مثال** (`azd version` آؤٹ پٹ) کو `1.25.6` میں اپ ڈیٹ کیا گیا
- **🧭 README کا "آج azd میں نیا کیا ہے" سیکشن** اینڈ ٹو اینڈ ایجنٹ لائف سائیکل، نئے AI ایکسٹینشنز، اور حالیہ استعمال میں آسانی کے لیے کی گئی اصلاحات کو نمایاں کرنے کے لیے تازہ کیا گیا (`azd init` کی آئیڈیمپوٹینسی، `azd auth login` کے پرانے ٹوکنز صاف کرنا، `azd tool` کا پہلی بار چلنے والا پرامپٹ)
- **📖 باب 2 کا agents.md (آپشن 4)** اب سیکھنے والوں کو `azd up` پر رکنے کے بجائے ڈپلائمنٹ کے بعد لائف سائیکل کمانڈز کی طرف رہنمائی کرتا ہے

#### درست کیا گیا
- **🏷️ پروڈکٹ کا نام** — Aspire کی ری برانڈنگ کا نوٹ شامل کیا گیا (" .NET Aspire" اب صرف "Aspire" ہے)؛ azd کی Aspire سپورٹ میں کوئی تبدیلی نہیں
- **🔎 تازہ ترین ریلیز کی توثیق** Azure Developer CLI کے ریلیز فیڈ کے مطابق کی گئی: مستحکم CLI `1.25.6` (2026-06-12) اور `azure.ai.agents` `0.1.40-preview` (2026-06-15)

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
**یہ ورژن AZD 1.23 کی توثیقی جانچ کے بعد ابتدائی افراد پر مرکوز دستاویزاتی جائزہ پیش کرتا ہے: AZD کو ترجیح دینے والی توثیق کی رہنمائی واضح کرتا ہے، مقامی سیٹ اپ کی توثیق کے اسکرپٹس شامل کرتا ہے، اہم کمانڈز کو تازہ ترین AZD CLI کے مطابق جانچتا ہے، اور چینج لاگ کے علاوہ انگریزی ماخذ میں کمانڈ کے باقی پرانے حوالوں کو ہٹاتا ہے۔**

#### شامل کیا گیا
- **🧪 ابتدائی افراد کے لیے سیٹ اپ کی توثیق کے اسکرپٹس** `validate-setup.ps1` اور `validate-setup.sh` کے ساتھ، تاکہ سیکھنے والے باب 1 شروع کرنے سے پہلے مطلوبہ ٹولز کی تصدیق کر سکیں
- **✅ سیٹ اپ کی توثیق کے ابتدائی مراحل** روٹ README اور باب 1 کے README میں، تاکہ `azd up` سے پہلے غائب لازمی اجزا کا پتا چل سکے

#### تبدیل کیا گیا
- **🔐 ابتدائی افراد کے لیے توثیق کی رہنمائی** اب AZD ورک فلو کے بنیادی طریقے کے طور پر مستقل طور پر `azd auth login` کو پیش کرتی ہے، جبکہ `az login` کو اختیاری قرار دیا گیا ہے، سوائے اس صورت کے جب Azure CLI کمانڈز براہِ راست استعمال ہوں
- **📚 باب 1 کی آن بورڈنگ کا سلسلہ** اب سیکھنے والوں کو انسٹالیشن، توثیق اور پہلی ڈپلائمنٹ کے مراحل سے پہلے اپنے مقامی سیٹ اپ کی توثیق کرنے کی ہدایت دیتا ہے
- **🛠️ توثیق کار کے پیغامات** اب AZD تک محدود ابتدائی افراد کے طریقۂ کار کے لیے لازمی تقاضوں اور Azure CLI کی اختیاری تنبیہات میں واضح فرق کرتے ہیں
- **📖 کنفیگریشن، ٹربل شوٹنگ اور مثالوں کی دستاویزات** اب لازمی AZD توثیق اور اختیاری Azure CLI سائن اِن میں فرق واضح کرتی ہیں، جہاں پہلے دونوں کو سیاق و سباق کے بغیر پیش کیا گیا تھا

#### درست کیا گیا
- **📋 انگریزی ماخذ میں کمانڈ کے باقی حوالے** موجودہ AZD صورتوں میں اپ ڈیٹ کیے گئے، جن میں چیٹ شیٹ میں `azd config show` اور Azure Portal کے جائزے کی رہنمائی کے لیے `azd monitor --overview` شامل ہیں
- **🧭 باب 1 میں ابتدائی افراد سے متعلق دعووں** کو نرم کیا گیا، تاکہ تمام ٹیمپلیٹس اور Azure وسائل میں غلطی سے پاک ہونے یا رول بیک کے یقینی رویّے کے بارے میں حد سے زیادہ وعدے نہ ہوں
- **🔎 تازہ ترین CLI کی توثیق** سے `azd env get-values`، `azd template list`، `azd extension list --installed`، `azd copilot consent list`، `azd mcp start`، `azd provision --preview`، `azd monitor --logs`، اور `azd down --force --purge` کی موجودہ سپورٹ کی تصدیق ہوئی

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
**اس ورژن میں `azd` `1.23.12` کے مطابق دستاویزات کی توثیقی جانچ کی گئی ہے، پرانی AZD کمانڈ مثالیں اپ ڈیٹ کی گئی ہیں، AI ماڈل کی رہنمائی کو موجودہ ڈیفالٹس کے مطابق تازہ کیا گیا ہے، اور ورکشاپ کی ہدایات کو GitHub Codespaces سے آگے بڑھا کر dev containers اور مقامی کلونز کی سپورٹ تک وسیع کیا گیا ہے۔**

#### شامل کیا گیا
- **✅ بنیادی ابواب اور ورکشاپ دستاویزات میں توثیق کے نوٹس** شامل کیے گئے، تاکہ نئے یا پرانے CLI بلڈز استعمال کرنے والے سیکھنے والوں کے لیے آزمودہ AZD کی بنیادی سطح واضح ہو
- **⏱️ ڈپلائمنٹ کے ٹائم آؤٹ سے متعلق رہنمائی** طویل وقت لینے والی AI ایپ ڈپلائمنٹس کے لیے، جو `azd deploy --timeout 1800` استعمال کرتی ہیں
- **🔎 ایکسٹینشن کے معائنے کے مراحل** AI ورک فلو دستاویزات میں `azd extension show azure.ai.agents` کے ساتھ
- **🌐 ورکشاپ کے ماحول سے متعلق وسیع رہنمائی** جس میں GitHub Codespaces، dev containers، اور MkDocs کے ساتھ مقامی کلونز شامل ہیں

#### تبدیل کیا گیا
- **📚 بابوں کے تعارفی READMEs** اب بنیاد، کنفیگریشن، انفراسٹرکچر، ملٹی ایجنٹ، پری ڈپلائمنٹ، ٹربل شوٹنگ اور پروڈکشن کے سیکشنز میں `azd 1.23.12` کے مطابق توثیق کا ذکر کرتے ہیں
- **🛠️ AZD کمانڈ کے حوالے** تمام دستاویزات میں موجودہ صورتوں کے مطابق اپ ڈیٹ کیے گئے:
  - `azd config list` → `azd config show`
  - `azd env show` → سیاق و سباق کے لحاظ سے `azd env list` یا `azd env get-value(s)`
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → جہاں Application Insights کا جائزہ مقصود ہو، وہاں `azd monitor --overview`
- **🧪 پروویژن پری ویو کی مثالیں** موجودہ معاون استعمال کے مطابق سادہ بنائی گئیں، جیسے `azd provision --preview` اور `azd provision --preview -e production`
- **🧭 ورکشاپ کا طریقۂ کار** اپ ڈیٹ کیا گیا، تاکہ سیکھنے والے Codespaces، dev container یا مقامی کلون میں لیبز مکمل کر سکیں، بجائے اس کے کہ صرف Codespaces میں چلانے کا مفروضہ رکھا جائے
- **🔐 توثیق کی رہنمائی** اب AZD ورک فلو کے لیے `azd auth login` کو ترجیح دیتی ہے، جبکہ Azure CLI کمانڈز براہِ راست استعمال ہونے پر `az login` کو اختیاری قرار دیتی ہے

#### درست کیا گیا
- **🪟 Windows کی انسٹالیشن کمانڈز** کو انسٹالیشن گائیڈ میں موجودہ `winget` پیکیج کے حروف کی ترتیب کے مطابق کیا گیا
- **🐧 Linux کی انسٹالیشن سے متعلق رہنمائی** میں اصلاح کی گئی، تاکہ غیر معاون ڈسٹرو مخصوص `azd` پیکیج مینیجر کی ہدایات سے بچا جائے اور جہاں مناسب ہو وہاں ریلیز اثاثوں کی طرف رہنمائی کی جائے
- **📦 AI ماڈل کی مثالیں** `gpt-35-turbo` اور `text-embedding-ada-002` جیسے پرانے ڈیفالٹس سے تازہ کرکے `gpt-4.1-mini`، `gpt-4.1`، اور `text-embedding-3-large` جیسی موجودہ مثالوں میں تبدیل کی گئیں
- **📋 ڈپلائمنٹ اور تشخیص کے اقتباسات** میں لاگز، اسکرپٹس اور ٹربل شوٹنگ کے مراحل کے لیے موجودہ ماحول اور اسٹیٹس کمانڈز استعمال کرنے کی اصلاح کی گئی
- **⚙️ GitHub Actions کی رہنمائی** کو `Azure/setup-azd@v1.0.0` سے `Azure/setup-azd@v2` میں اپ ڈیٹ کیا گیا
- **🤖 MCP/Copilot کی رضامندی سے متعلق رہنمائی** کو `azd mcp consent` سے `azd copilot consent list` میں اپ ڈیٹ کیا گیا

#### بہتر بنایا گیا
- **🧠 AI باب کی رہنمائی** اب پری ویو سے متاثر ہونے والے `azd ai` کے رویّے، ٹیننٹ کے لحاظ سے مخصوص لاگ اِن، موجودہ ایکسٹینشن کے استعمال اور ماڈل ڈپلائمنٹ کی تازہ سفارشات کی بہتر وضاحت کرتی ہے
- **🧪 ورکشاپ کی ہدایات** میں اب عملی لیبز کے لیے زیادہ حقیقت پسندانہ ورژن مثالیں اور ماحول سیٹ اپ کی واضح زبان استعمال کی گئی ہے
- **📈 پروڈکشن اور ٹربل شوٹنگ کی دستاویزات** اب موجودہ مانیٹرنگ، متبادل ماڈل اور لاگت کے درجوں کی مثالوں سے زیادہ ہم آہنگ ہیں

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

#### AZD AI CLI کمانڈز، مواد کی توثیق اور ٹیمپلیٹس میں توسیع
**اس ورژن میں تمام AI سے متعلقہ ابواب میں `azd ai`، `azd extension`، اور `azd mcp` کمانڈز کی معاونت شامل کی گئی ہے، agents.md میں ٹوٹے ہوئے لنکس اور فرسودہ کوڈ درست کیے گئے ہیں، چیٹ شیٹ اپ ڈیٹ کی گئی ہے، اور Example Templates سیکشن کو توثیق شدہ وضاحتوں اور Azure AI AZD کے نئے ٹیمپلیٹس کے ساتھ ازسرنو ترتیب دیا گیا ہے۔**

#### شامل کیا گیا
- **🤖 AZD AI CLI کی معاونت** 7 فائلوں میں (پہلے صرف باب 8 میں):
  - `docs/chapter-01-foundation/azd-basics.md` — نیا "Extensions and AI Commands" سیکشن، جس میں `azd extension`، `azd ai agent init`، اور `azd mcp` متعارف کرائے گئے ہیں
  - `docs/chapter-02-ai-development/agents.md` — آپشن 4: تقابلی جدول کے ساتھ `azd ai agent init` (ٹیمپلیٹ بمقابلہ مینی فیسٹ طریقۂ کار)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — "AZD Extensions for Foundry" اور "Agent-First Deployment" ذیلی حصے
  - `docs/chapter-05-multi-agent/README.md` — فوری آغاز میں اب ٹیمپلیٹ اور مینی فیسٹ پر مبنی، دونوں تعیناتی کے طریقے دکھائے گئے ہیں
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — تعیناتی کے سیکشن میں اب `azd ai agent init` آپشن شامل ہے
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — "AZD Extensions for Diagnostics" ذیلی سیکشن
  - `resources/cheat-sheet.md` — نیا "AI & Extensions Commands" سیکشن، جس میں `azd extension`، `azd ai agent init`، `azd mcp`، اور `azd infra generate` شامل ہیں
- **📦 AZD AI کے نئے مثالی ٹیمپلیٹس** `microsoft-foundry-integration.md` میں:
  - **azure-search-openai-demo-csharp** — Blazor WebAssembly، Semantic Kernel، اور وائس چیٹ کی معاونت کے ساتھ .NET RAG چیٹ
  - **azure-search-openai-demo-java** — ACA/AKS تعیناتی کے اختیارات کے ساتھ Langchain4J استعمال کرنے والی Java RAG چیٹ
  - **contoso-creative-writer** — Azure AI Agent Service، Bing Grounding، اور Prompty استعمال کرنے والی متعدد ایجنٹس پر مبنی تخلیقی تحریر کی ایپ
  - **serverless-chat-langchainjs** — Azure Functions + LangChain.js + Cosmos DB استعمال کرنے والا سرور لیس RAG، جس میں Ollama کے ساتھ مقامی ڈیولپمنٹ کی معاونت ہے
  - **chat-with-your-data-solution-accelerator** — ایڈمن پورٹل، Teams انضمام، اور PostgreSQL/Cosmos DB کے اختیارات کے ساتھ انٹرپرائز RAG ایکسلریٹر
  - **azure-ai-travel-agents** — .NET، Python، Java، اور TypeScript میں سرورز کے ساتھ متعدد ایجنٹس کی MCP آرکیسٹریشن کے لیے حوالہ ایپ
  - **azd-ai-starter** — Azure AI انفراسٹرکچر کے لیے کم سے کم Bicep اسٹارٹر ٹیمپلیٹ
  - **🔗 Awesome AZD AI Gallery کا لنک** — [awesome-azd AI گیلری](https://azure.github.io/awesome-azd/?tags=ai) کا حوالہ (80 سے زیادہ ٹیمپلیٹس)

#### درست کیا گیا
- **🔗 agents.md نیویگیشن**: پچھلے/اگلے کے لنکس اب باب 2 کی README میں اسباق کی ترتیب سے مطابقت رکھتے ہیں (Microsoft Foundry انضمام → ایجنٹس → AI ماڈل کی تعیناتی)
- **🔗 agents.md کے ٹوٹے ہوئے لنکس**: `production-ai-practices.md` کو درست کرکے `../chapter-08-production/production-ai-practices.md` کیا گیا (3 مقامات)
- **📦 agents.md کا فرسودہ کوڈ**: `opencensus` کی جگہ `azure-monitor-opentelemetry` + OpenTelemetry SDK استعمال کیا گیا
- **🐛 agents.md میں غیر درست API**: `max_tokens` کو `create_agent()` سے `create_run()` میں `max_completion_tokens` کے طور پر منتقل کیا گیا
- **🔢 agents.md میں ٹوکن کی گنتی**: غیر حتمی `len//4` تخمینے کی جگہ `tiktoken.encoding_for_model()` استعمال کیا گیا
- **azure-search-openai-demo**: سروسز کو "Cognitive Search + App Service" سے درست کرکے "Azure AI Search + Azure Container Apps" کیا گیا (اکتوبر 2024 میں طے شدہ ہوسٹ تبدیل ہوا)
- **contoso-chat**: وضاحت کو اپ ڈیٹ کرکے Azure AI Foundry + Prompty کا حوالہ دیا گیا، جو ریپو کے اصل عنوان اور ٹیکنالوجی اسٹیک سے مطابقت رکھتا ہے

#### ہٹایا گیا
- **ai-document-processing**: غیر فعال ٹیمپلیٹ کا حوالہ ہٹا دیا گیا (ریپو عوامی طور پر AZD ٹیمپلیٹ کے طور پر دستیاب نہیں)

#### بہتر بنایا گیا
- **📝 agents.md کی مشقیں**: مشق 1 میں اب متوقع آؤٹ پٹ اور `azd monitor` مرحلہ دکھایا گیا ہے؛ مشق 2 میں مکمل `FunctionTool` رجسٹریشن کوڈ شامل ہے؛ مشق 3 میں مبہم رہنمائی کی جگہ واضح `prepdocs.py` کمانڈز دی گئی ہیں
- **📚 agents.md کے وسائل**: دستاویزی لنکس کو Azure AI Agent Service کی موجودہ دستاویزات اور فوری آغاز کے مطابق اپ ڈیٹ کیا گیا
- **📋 agents.md کے اگلے مراحل کا جدول**: باب کی مکمل معاونت کے لیے AI Workshop Lab کا لنک شامل کیا گیا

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
**اس ورژن میں بہتر جدول کی شکل کے ذریعے README.md میں ابواب کی نیویگیشن بہتر بنائی گئی ہے۔**

#### تبدیل کیا گیا
- **کورس کا نقشہ جدول**: براہِ راست سبق کے لنکس، دورانیے کے اندازوں، اور پیچیدگی کی درجہ بندیوں کے ساتھ بہتر بنایا گیا
- **فولڈر کی صفائی**: غیر ضروری پرانے فولڈرز (deployment/, getting-started/, pre-deployment/, troubleshooting/) ہٹا دیے گئے
- **لنکس کی توثیق**: کورس کے نقشے کے جدول میں تمام 21 سے زیادہ اندرونی لنکس کی تصدیق کی گئی

### [v3.16.0] - 2026-02-05

#### پروڈکٹ کے ناموں کی تازہ کاری
**اس ورژن میں پروڈکٹ کے حوالوں کو Microsoft کی موجودہ برانڈنگ کے مطابق اپ ڈیٹ کیا گیا ہے۔**

#### تبدیل کیا گیا
- **Microsoft Foundry → Microsoft Foundry**: ترجمہ نہ کی گئی تمام فائلوں میں حوالہ جات اپ ڈیٹ کیے گئے
- **Azure AI Agent Service → Foundry Agents**: موجودہ برانڈنگ کی عکاسی کے لیے سروس کا نام اپ ڈیٹ کیا گیا

#### اپ ڈیٹ کی گئی فائلیں
- `README.md` - کورس کا مرکزی لینڈنگ صفحہ
- `changelog.md` - ورژن کی تاریخ
- `course-outline.md` - کورس کی ساخت
- `docs/chapter-02-ai-development/agents.md` - AI ایجنٹس کی رہنمائی
- `examples/README.md` - مثالوں کی دستاویزات
- `workshop/README.md` - ورکشاپ کا لینڈنگ صفحہ
- `workshop/docs/index.md` - ورکشاپ کا اشاریہ
- `workshop/docs/instructions/*.md` - ورکشاپ کی ہدایات کی تمام فائلیں

---

### [v3.15.0] - 2026-02-05

#### ریپازٹری کی بڑی تنظیمِ نو: باب پر مبنی فولڈرز کے نام
**اس ورژن میں دستاویزات کو واضح نیویگیشن کے لیے مخصوص باب والے فولڈرز میں ازسرنو ترتیب دیا گیا ہے۔**

#### فولڈرز کے نام تبدیل کیے گئے
پرانے فولڈرز کی جگہ باب نمبر والے فولڈرز نے لے لی ہے:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- نیا شامل کیا گیا: `docs/chapter-05-multi-agent/`

#### فائلوں کی منتقلی
| فائل | از | تک |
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
| خرابیوں کا ازالہ کرنے والی تمام فائلیں | troubleshooting/ | chapter-07-troubleshooting/ |

#### شامل کیا گیا
- **📚 باب کی README فائلیں**: ہر باب کے فولڈر میں README.md بنائی گئی، جس میں شامل ہیں:
  - سیکھنے کے مقاصد اور دورانیہ
  - وضاحتوں کے ساتھ اسباق کا جدول
  - فوری آغاز کی کمانڈز
  - دوسرے ابواب تک نیویگیشن

#### تبدیل کیا گیا
- **🔗 تمام اندرونی لنکس اپ ڈیٹ کیے گئے**: دستاویزات کی تمام فائلوں میں 78 سے زیادہ راستے اپ ڈیٹ کیے گئے
- **🗺️ مرکزی README.md**: کورس کا نقشہ نئے بابوں کی ساخت کے مطابق اپ ڈیٹ کیا گیا
- **📝 examples/README.md**: ابواب کے فولڈرز کے باہمی حوالہ جات اپ ڈیٹ کیے گئے

#### ہٹایا گیا
- پرانی فولڈر ساخت (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### ریپازٹری کی تنظیمِ نو: بابوں کی نیویگیشن
**اس ورژن میں بابوں کی نیویگیشن کے لیے README فائلیں شامل کی گئیں (v3.15.0 میں ان کی جگہ نیا طریقہ آ گیا)۔**

---

### [v3.13.0] - 2026-02-05

#### AI ایجنٹس کی نئی رہنمائی
**اس ورژن میں Azure Developer CLI کے ذریعے AI ایجنٹس کی تعیناتی کے لیے جامع رہنمائی شامل کی گئی ہے۔**

#### شامل کیا گیا
- **🤖 docs/microsoft-foundry/agents.md**: مکمل رہنمائی، جس میں شامل ہیں:
  - AI ایجنٹس کیا ہیں اور وہ چیٹ بوٹس سے کیسے مختلف ہیں
  - فوری آغاز کے لیے ایجنٹس کے تین ٹیمپلیٹس (Foundry Agents، Prompty، RAG)
  - ایجنٹ آرکیٹیکچر کے نمونے (سنگل ایجنٹ، RAG، متعدد ایجنٹس)
  - ٹولز کی ترتیب اور تخصیص
  - نگرانی اور میٹرکس کی ٹریکنگ
  - لاگت سے متعلق پہلو اور بہتری
  - خرابیوں کے ازالے کے عام منظرنامے
  - کامیابی کے معیار کے ساتھ عملی مشقیں (تین)

#### مواد کی ساخت
- **تعارف**: نئے سیکھنے والوں کے لیے ایجنٹ کے تصورات
- **فوری آغاز**: `azd init --template get-started-with-ai-agents` کے ساتھ ایجنٹس تعینات کریں
- **آرکیٹیکچر کے نمونے**: ایجنٹ نمونوں کے بصری خاکے
- **ترتیب**: ٹولز کی تیاری اور ماحول کے متغیرات
- **نگرانی**: Application Insights کا انضمام
- **مشقیں**: مرحلہ وار عملی سیکھنا (ہر ایک 20-45 منٹ)

---

### [v3.12.0] - 2026-02-05

#### DevContainer ماحول کی تازہ کاری
**اس ورژن میں ترقیاتی کنٹینر کی ترتیب کو جدید ٹولز اور AZD سیکھنے کے تجربے کے لیے بہتر ڈیفالٹس کے ساتھ اپ ڈیٹ کیا گیا ہے۔**

#### تبدیل کیا گیا
- **🐳 بنیادی امیج**: `python:3.12-bullseye` سے `python:3.12-bookworm` میں اپ ڈیٹ کیا گیا (Debian کا تازہ ترین مستحکم ورژن)
- **📛 کنٹینر کا نام**: وضاحت کے لیے "Python 3" سے بدل کر "AZD for Beginners" رکھا گیا

#### شامل کیا گیا
- **🔧 Dev Container کی نئی خصوصیات**:
  - `azure-cli`، جس میں Bicep کی معاونت فعال ہے
  - `node:20` (AZD ٹیمپلیٹس کے لیے LTS ورژن)
  - ٹیمپلیٹس کے انتظام کے لیے `github-cli`
  - کنٹینر ایپ کی تعیناتیوں کے لیے `docker-in-docker`

- **🔌 پورٹ فارورڈنگ**: عام ترقیاتی کاموں کے لیے پہلے سے ترتیب شدہ پورٹس:
  - 8000 (MkDocs پیش منظر)
  - 3000 (ویب ایپس)
  - 5000 (Python Flask)
  - 8080 (APIs)

- **🧩 VS Code کی نئی ایکسٹینشنز**:
  - `ms-python.vscode-pylance` - Python IntelliSense میں بہتری
  - `ms-azuretools.vscode-azurefunctions` - Azure Functions کی معاونت
  - `ms-azuretools.vscode-docker` - Docker کی معاونت
  - `ms-azuretools.vscode-bicep` - Bicep زبان کی معاونت
  - `ms-azure-devtools.azure-resource-groups` - Azure وسائل کا انتظام
  - `yzhang.markdown-all-in-one` - Markdown کی تدوین
  - `DavidAnson.vscode-markdownlint` - Markdown کی لِنٹنگ
  - `bierner.markdown-mermaid` - Mermaid خاکوں کی معاونت
  - `redhat.vscode-yaml` - YAML کی معاونت (azure.yaml کے لیے)
  - `eamodio.gitlens` - Git کا بصری جائزہ
  - `mhutchie.git-graph` - Git کی ہسٹری

- **⚙️ VS Code کی ترتیبات**: Python انٹرپریٹر، محفوظ کرتے وقت فارمیٹنگ، اور اضافی خالی جگہیں ہٹانے کے لیے ڈیفالٹ ترتیبات شامل کی گئیں

- **📦 requirements-dev.txt اپ ڈیٹ کیا گیا**:
  - MkDocs minify پلگ اِن شامل کیا گیا
  - کوڈ کے معیار کے لیے pre-commit شامل کیا گیا
  - Azure SDK پیکجز شامل کیے گئے (azure-identity, azure-mgmt-resource)

#### درست کیا گیا
- **تخلیق کے بعد کی کمانڈ**: کنٹینر شروع ہونے پر اب AZD اور Azure CLI کی تنصیب کی تصدیق کرتی ہے

---

### [v3.11.0] - 2026-02-05

#### نئے سیکھنے والوں کے لیے README کی ازسرنو تیاری
**اس ورژن میں README.md کو نئے سیکھنے والوں کے لیے زیادہ قابلِ رسائی بنایا گیا ہے اور AI ڈیولپرز کے لیے ضروری وسائل شامل کیے گئے ہیں۔**

#### شامل کیا گیا
- **🆚 Azure CLI بمقابلہ AZD کا موازنہ**: عملی مثالوں کے ساتھ ہر ٹول کے استعمال کی واضح وضاحت
- **🌟 Awesome AZD لنکس**: کمیونٹی کے ٹیمپلیٹ گیلری اور تعاون کے وسائل کے براہِ راست لنکس:
  - [Awesome AZD گیلری](https://azure.github.io/awesome-azd/) - تعیناتی کے لیے تیار 200 سے زیادہ ٹیمپلیٹس
  - [ٹیمپلیٹ جمع کروائیں](https://github.com/Azure/awesome-azd/issues) - کمیونٹی میں تعاون
- **🎯 فوری آغاز کی رہنمائی**: آغاز کے لیے آسان بنایا گیا 3 مرحلوں کا سیکشن (انسٹال کریں → لاگ اِن کریں → تعینات کریں)
- **📊 تجربے کی بنیاد پر نیویگیشن کا جدول**: ڈیولپر کے تجربے کے مطابق کہاں سے آغاز کرنا ہے، اس بارے میں واضح رہنمائی

#### تبدیل کیا گیا
- **README کی ساخت**: معلومات کو بتدریج پیش کرنے کے لیے ازسرنو ترتیب دی گئی — اہم معلومات پہلے
- **تعارف کا سیکشن**: بالکل نئے سیکھنے والوں کے لیے "The Magic of `azd up`" کی وضاحت کے لیے دوبارہ لکھا گیا
- **دہرایا گیا مواد ہٹایا گیا**: خرابیوں کے ازالے کا دہرایا گیا سیکشن ختم کیا گیا
- **مسائل حل کرنے کے کمانڈز**: درست `azd logs` حوالے کو درست `azd monitor --logs` استعمال کرنے کے لیے ٹھیک کیا گیا

#### درست کیا گیا
- **🔐 تصدیق کے کمانڈز**: cheat-sheet.md میں `azd auth login` اور `azd auth logout` شامل کیے گئے
- **غلط کمانڈ حوالے**: README کے مسائل حل کرنے والے حصے سے باقی ماندہ `azd logs` ہٹایا گیا

#### نوٹس
- **دائرۂ کار**: تبدیلیاں مرکزی README.md اور resources/cheat-sheet.md پر لاگو کی گئیں
- **ہدفی سامعین**: بہتریاں خاص طور پر AZD میں نئے ڈویلپرز کے لیے کی گئیں

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI کمانڈ کی درستی کی تازہ کاری
**یہ ورژن دستاویزات میں موجود غیر موجود AZD کمانڈز کی اصلاح کرتا ہے، اور یقینی بناتا ہے کہ کوڈ کی تمام مثالوں میں Azure Developer CLI کا درست نحوی طریقہ استعمال ہو۔**

#### درست کیا گیا
- **🔧 غیر موجود AZD کمانڈز ہٹا دی گئیں**: غلط کمانڈز کا جامع جائزہ اور اصلاح:
  - `azd logs` (موجود نہیں) → اس کی جگہ `azd monitor --logs` یا Azure CLI کے متبادل استعمال کیے گئے
  - `azd service` ذیلی کمانڈز (موجود نہیں) → ان کی جگہ `azd show` اور Azure CLI استعمال کیے گئے
  - `azd infra import/export/validate` (موجود نہیں) → ہٹا دیا گیا یا درست متبادل سے بدل دیا گیا
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` فلیگز (موجود نہیں) → ہٹا دیے گئے
  - `azd provision --what-if/--rollback` فلیگز (موجود نہیں) → `--preview` استعمال کرنے کے لیے اپ ڈیٹ کیے گئے
  - `azd config validate` (موجود نہیں) → اس کی جگہ `azd config list` استعمال کیا گیا
  - `azd info`، `azd history`، `azd metrics` (موجود نہیں) → ہٹا دیے گئے

- **📚 کمانڈ کی اصلاحات کے ساتھ اپ ڈیٹ کردہ فائلیں**:
  - `resources/cheat-sheet.md`: کمانڈ حوالہ جاتی مواد کی بڑی سطح پر ازسرِنو ترتیب
  - `docs/deployment/deployment-guide.md`: رول بیک اور تعیناتی کی حکمتِ عملیاں درست کی گئیں
  - `docs/troubleshooting/debugging.md`: لاگ کے تجزیے والے حصے درست کیے گئے
  - `docs/troubleshooting/common-issues.md`: مسائل حل کرنے کے کمانڈز اپ ڈیٹ کیے گئے
  - `docs/troubleshooting/ai-troubleshooting.md`: AZD ڈیبگنگ کا حصہ درست کیا گیا
  - `docs/getting-started/azd-basics.md`: مانیٹرنگ کے کمانڈز درست کیے گئے
  - `docs/getting-started/first-project.md`: مانیٹرنگ اور ڈیبگنگ کی مثالیں اپ ڈیٹ کی گئیں
  - `docs/getting-started/installation.md`: مدد اور ورژن کی مثالیں درست کی گئیں
  - `docs/pre-deployment/application-insights.md`: لاگ دیکھنے کے کمانڈز درست کیے گئے
  - `docs/pre-deployment/coordination-patterns.md`: ایجنٹ ڈیبگنگ کے کمانڈز درست کیے گئے

- **📝 ورژن کا حوالہ اپ ڈیٹ کیا گیا**: 
  - `docs/getting-started/installation.md`: ہارڈ کوڈ شدہ `1.5.0` ورژن کو ریلیزز کے لنک کے ساتھ عمومی `1.x.x` سے تبدیل کیا گیا

#### تبدیل کیا گیا
- **رول بیک کی حکمتِ عملیاں**: دستاویزات کو Git پر مبنی رول بیک کے لیے اپ ڈیٹ کیا گیا (AZD میں مقامی رول بیک کی سہولت نہیں ہے)
- **لاگ دیکھنا**: `azd logs` کے حوالوں کی جگہ `azd monitor --logs`، `azd monitor --live` اور Azure CLI کمانڈز استعمال کیے گئے
- **کارکردگی کا حصہ**: غیر موجود متوازی/اضافی تعیناتی فلیگز ہٹا دیے گئے، اور درست متبادل فراہم کیے گئے

#### تکنیکی تفصیلات
- **درست AZD کمانڈز**: `init`، `up`، `auth`، `deploy`، `down`، `provision`، `publish`، `completion`، `config`، `env`، `show`، `version`، `monitor`
- **درست azd monitor فلیگز**: `--live`، `--logs`، `--overview`
- **ہٹائی گئی خصوصیات**: `azd logs`، `azd service`، `azd infra import/export/validate`، `azd history`، `azd metrics`، `azd info`، `azd config validate`

#### نوٹس
- **تصدیق**: کمانڈز کو Azure Developer CLI v1.23.x کے مطابق جانچا گیا

---

### [v3.9.0] - 2026-02-05

#### ورکشاپ کی تکمیل اور دستاویزات کے معیار کی تازہ کاری
**یہ ورژن انٹرایکٹو ورکشاپ کے ماڈیولز مکمل کرتا ہے، دستاویزات کے تمام ٹوٹے ہوئے لنکس درست کرتا ہے، اور Microsoft AZD استعمال کرنے والے AI ڈویلپرز کے لیے مجموعی مواد کے معیار کو بہتر بناتا ہے۔**

#### شامل کیا گیا
- **📝 CONTRIBUTING.md**: تعاون کے لیے نئی رہنما دستاویز، جس میں شامل ہیں:
  - مسائل کی اطلاع دینے اور تبدیلیاں تجویز کرنے کی واضح ہدایات
  - نئے مواد کے لیے دستاویزات کے معیارات
  - کوڈ کی مثالوں کے رہنما اصول اور کمیٹ پیغام کے طور طریقے
  - کمیونٹی سے رابطے کی معلومات

#### مکمل کیا گیا
- **🎯 ورکشاپ ماڈیول 7 (اختتامیہ)**: مکمل اختتامی ماڈیول، جس میں شامل ہیں:
  - ورکشاپ کی کامیابیوں کا جامع خلاصہ
  - AZD، ٹیمپلیٹس اور Microsoft Foundry پر مشتمل کلیدی تصورات میں مہارت کا حصہ
  - سیکھنے کے سفر کو جاری رکھنے کے لیے سفارشات
  - مشکل کی درجہ بندی کے ساتھ ورکشاپ کے چیلنج کی مشقیں
  - کمیونٹی کے تاثرات اور معاونت کے لنکس

- **📚 ورکشاپ ماڈیول 3 (تفصیل سے جائزہ)**: سیکھنے کے مقاصد اپ ڈیٹ کیے گئے، جن میں شامل ہیں:
  - MCP سرورز کے ساتھ GitHub Copilot فعال کرنے کی رہنمائی
  - AZD ٹیمپلیٹ کے فولڈر کی ساخت کو سمجھنا
  - بنیادی ڈھانچے بطور کوڈ (Bicep) کی تنظیم کے نمونے
  - عملی لیب کی ہدایات

- **🔧 ورکشاپ ماڈیول 6 (خاتمہ)**: مکمل کیا گیا، جس میں شامل ہیں:
  - وسائل کی صفائی اور لاگت کے انتظام کے مقاصد
  - بنیادی ڈھانچے کو محفوظ طریقے سے ختم کرنے کے لیے `azd down` کا استعمال
  - سافٹ ڈیلیٹ شدہ کوگنیٹو سروسز کی بحالی کی رہنمائی
  - GitHub Copilot اور Azure Portal کے لیے اضافی تحقیقی اشارے

#### درست کیا گیا
- **🔗 ٹوٹے ہوئے لنکس کی اصلاح**: اندرونی دستاویزات کے 15 سے زائد ٹوٹے ہوئے لنکس حل کیے گئے:
  - `docs/ai-foundry/ai-model-deployment.md`: microsoft-foundry-integration.md کے راستے درست کیے گئے
  - `docs/troubleshooting/ai-troubleshooting.md`: ai-model-deployment.md اور production-ai-practices.md کے راستے درست کیے گئے
  - `docs/getting-started/first-project.md`: غیر موجود cicd-integration.md کو deployment-guide.md سے بدل دیا گیا
  - `examples/retail-scenario.md`: FAQ اور مسائل حل کرنے کی گائیڈ کے راستے درست کیے گئے
  - `examples/container-app/microservices/README.md`: کورس کے مرکزی صفحے اور تعیناتی گائیڈ کے راستے درست کیے گئے
  - `resources/faq.md` اور `resources/glossary.md`: AI ابواب کے حوالے اپ ڈیٹ کیے گئے
  - `course-outline.md`: انسٹرکٹر گائیڈ اور AI ورکشاپ لیب کے حوالے درست کیے گئے

- **📅 ورکشاپ کی حیثیت کا بینر**: "تعمیر کے مراحل میں" سے بدل کر فعال ورکشاپ کی حیثیت کیا گیا، ساتھ ہی فروری 2026 کی تاریخ شامل کی گئی

- **🔗 ورکشاپ کی نیویگیشن**: ورکشاپ README.md میں موجود ٹوٹے ہوئے نیویگیشن لنکس درست کیے گئے، جو غیر موجود lab-1-azd-basics فولڈر کی طرف اشارہ کر رہے تھے

#### تبدیل کیا گیا
- **ورکشاپ کی پیشکش**: "تعمیر کے مراحل میں" کی تنبیہ ہٹا دی گئی؛ ورکشاپ اب مکمل اور استعمال کے لیے تیار ہے
- **نیویگیشن میں یکسانیت**: یقینی بنایا گیا کہ تمام ورکشاپ ماڈیولز میں ماڈیولز کے درمیان مناسب نیویگیشن موجود ہو
- **سیکھنے کے راستے کے حوالے**: ابواب کے باہمی حوالوں کو درست microsoft-foundry راستے استعمال کرنے کے لیے اپ ڈیٹ کیا گیا

#### توثیق کی گئی
- ✅ انگریزی کی تمام Markdown فائلوں میں اندرونی لنکس درست ہیں
- ✅ ورکشاپ کے ماڈیولز 0-7 سیکھنے کے مقاصد سمیت مکمل ہیں
- ✅ ابواب اور ماڈیولز کے درمیان نیویگیشن درست طور پر کام کرتی ہے
- ✅ مواد Microsoft AZD استعمال کرنے والے AI ڈویلپرز کے لیے موزوں ہے
- ✅ پورے مواد میں ابتدائی افراد کے لیے موزوں زبان اور ساخت برقرار رکھی گئی ہے
- ✅ CONTRIBUTING.md کمیونٹی کے معاونین کے لیے واضح رہنمائی فراہم کرتا ہے

#### تکنیکی نفاذ
- **لنکس کی توثیق**: خودکار PowerShell اسکرپٹ نے تمام .md اندرونی لنکس کی تصدیق کی
- **مواد کا جائزہ**: ورکشاپ کی تکمیل اور ابتدائی افراد کے لیے موزونیت کا دستی جائزہ
- **نیویگیشن نظام**: ابواب اور ماڈیولز کے لیے یکساں نیویگیشن کے نمونے لاگو کیے گئے

#### نوٹس
- **دائرۂ کار**: تبدیلیاں صرف انگریزی دستاویزات پر لاگو کی گئیں
- **ترجمے**: اس ورژن میں ترجمے کے فولڈرز اپ ڈیٹ نہیں کیے گئے (خودکار ترجمہ بعد میں ہم آہنگ کرے گا)
- **ورکشاپ کا دورانیہ**: اب مکمل ورکشاپ 3-4 گھنٹے کی عملی تعلیم فراہم کرتی ہے

---

### [v3.8.0] - 2025-11-19

#### جدید دستاویزات: مانیٹرنگ، سیکیورٹی، اور ملٹی ایجنٹ کے نمونے
**یہ ورژن Application Insights کے انضمام، تصدیق کے نمونوں، اور پروڈکشن تعیناتیوں کے لیے ملٹی ایجنٹ ہم آہنگی پر جامع A-گریڈ اسباق شامل کرتا ہے۔**

#### شامل کیا گیا
- **📊 Application Insights کے انضمام کا سبق**: `docs/pre-deployment/application-insights.md` میں:
  - خودکار فراہمی کے ساتھ AZD پر مرکوز تعیناتی
  - Application Insights + Log Analytics کے لیے مکمل Bicep ٹیمپلیٹس
  - حسبِ ضرورت ٹیلی میٹری کے ساتھ فعال Python ایپلیکیشنز (1,200+ سطریں)
  - AI/LLM مانیٹرنگ کے نمونے (Microsoft Foundry Models کے ٹوکن/لاگت کی نگرانی)
  - 6 Mermaid خاکے (آرکیٹیکچر، تقسیم شدہ ٹریسنگ، ٹیلی میٹری کا بہاؤ)
  - 3 عملی مشقیں (الرٹس، ڈیش بورڈز، AI مانیٹرنگ)
  - Kusto کوئری کی مثالیں اور لاگت بہتر بنانے کی حکمتِ عملیاں
  - لائیو میٹرکس کی اسٹریمنگ اور حقیقی وقت کی ڈیبگنگ
  - پروڈکشن کے لیے تیار نمونوں کے ساتھ 40-50 منٹ کا دورانیۂ تعلیم

- **🔐 تصدیق اور سیکیورٹی کے نمونوں کا سبق**: `docs/getting-started/authsecurity.md` میں:
  - تصدیق کے 3 نمونے (کنکشن اسٹرنگز، Key Vault، مینیجڈ شناخت)
  - محفوظ تعیناتیوں کے لیے مکمل Bicep بنیادی ڈھانچے کے ٹیمپلیٹس
  - Azure SDK کے انضمام کے ساتھ Node.js ایپلیکیشن کوڈ
  - 3 مکمل مشقیں (مینیجڈ شناخت فعال کرنا، صارف کی تفویض کردہ شناخت، Key Vault کی گردش)
  - سیکیورٹی کے بہترین طریقے اور RBAC کنفیگریشنز
  - مسائل حل کرنے کی گائیڈ اور لاگت کا تجزیہ
  - پروڈکشن کے لیے تیار، پاس ورڈ کے بغیر تصدیق کے نمونے

- **🤖 ملٹی ایجنٹ ہم آہنگی کے نمونوں کا سبق**: `docs/pre-deployment/coordination-patterns.md` میں:
  - ہم آہنگی کے 5 نمونے (ترتیبی، متوازی، درجہ وار، واقعات پر مبنی، اتفاقِ رائے)
  - آرکسٹریٹر سروس کا مکمل نفاذ (Python/Flask، 1,500+ سطریں)
  - 3 مخصوص ایجنٹوں کے نفاذ (تحقیق کار، مصنف، مدیر)
  - پیغامات کی قطار بندی کے لیے Service Bus کا انضمام
  - تقسیم شدہ نظاموں کے لیے Cosmos DB اسٹیٹ مینجمنٹ
  - ایجنٹوں کے باہمی تعاملات دکھانے والے 6 Mermaid خاکے
  - 3 جدید مشقیں (ٹائم آؤٹ کا انتظام، دوبارہ کوشش کی منطق، سرکٹ بریکر)
  - لاگت کی تفصیل ($240-565/ماہ) اور لاگت بہتر بنانے کی حکمتِ عملیاں
  - مانیٹرنگ کے لیے Application Insights کا انضمام

#### بہتر بنایا گیا
- **تعیناتی سے پہلے کا باب**: اب جامع مانیٹرنگ اور ہم آہنگی کے نمونے شامل ہیں
- **آغاز کا باب**: پیشہ ورانہ تصدیقی نمونوں کے ساتھ بہتر بنایا گیا
- **پروڈکشن کی تیاری**: سیکیورٹی سے لے کر آبزرویبیلٹی تک مکمل احاطہ
- **کورس کا خاکہ**: ابواب 3 اور 6 میں نئے اسباق کے حوالے شامل کرنے کے لیے اپ ڈیٹ کیا گیا

#### تبدیل کیا گیا
- **سیکھنے کی پیش رفت**: پورے کورس میں سیکیورٹی اور مانیٹرنگ کا بہتر انضمام
- **دستاویزات کا معیار**: نئے اسباق میں یکساں A-گریڈ معیار (95-97%)
- **پروڈکشن کے نمونے**: انٹرپرائز تعیناتیوں کا ابتدا سے اختتام تک مکمل احاطہ

#### بہتر بنایا گیا
- **ڈویلپر کا تجربہ**: ترقی سے پروڈکشن مانیٹرنگ تک واضح راستہ
- **سیکیورٹی کے معیارات**: تصدیق اور رازوں کے انتظام کے لیے پیشہ ورانہ نمونے
- **آبزرویبیلٹی**: AZD کے ساتھ Application Insights کا مکمل انضمام
- **AI ورک لوڈز**: Microsoft Foundry Models اور ملٹی ایجنٹ نظاموں کے لیے مخصوص مانیٹرنگ

#### توثیق کی گئی
- ✅ تمام اسباق میں مکمل طور پر فعال کوڈ شامل ہے (صرف ٹکڑے نہیں)
- ✅ بصری تعلیم کے لیے Mermaid خاکے (3 اسباق میں مجموعی طور پر 19)
- ✅ تصدیقی مراحل کے ساتھ عملی مشقیں (مجموعی طور پر 9)
- ✅ پروڈکشن کے لیے تیار Bicep ٹیمپلیٹس، جنہیں `azd up` کے ذریعے تعینات کیا جا سکتا ہے
- ✅ لاگت کا تجزیہ اور لاگت بہتر بنانے کی حکمتِ عملیاں
- ✅ مسائل حل کرنے کی گائیڈز اور بہترین طریقے
- ✅ تصدیقی کمانڈز کے ساتھ علم کی جانچ کے مراحل

#### دستاویزات کی درجہ بندی کے نتائج
- **docs/pre-deployment/application-insights.md**: - جامع مانیٹرنگ گائیڈ
- **docs/getting-started/authsecurity.md**: - پیشہ ورانہ سیکیورٹی کے نمونے
- **docs/pre-deployment/coordination-patterns.md**: - جدید ملٹی ایجنٹ آرکیٹیکچرز
- **مجموعی نیا مواد**: - یکساں اعلیٰ معیار کے معیارات

#### تکنیکی نفاذ
- **Application Insights**: Log Analytics + حسبِ ضرورت ٹیلی میٹری + تقسیم شدہ ٹریسنگ
- **تصدیق**: مینیجڈ شناخت + Key Vault + RBAC کے نمونے
- **ملٹی ایجنٹ**: Service Bus + Cosmos DB + Container Apps + آرکسٹریشن
- **مانیٹرنگ**: لائیو میٹرکس + Kusto کوئریز + الرٹس + ڈیش بورڈز
- **لاگت کا انتظام**: نمونہ لینے کی حکمتِ عملیاں، برقرار رکھنے کی پالیسیاں، بجٹ کنٹرولز

### [v3.7.0] - 2025-11-19

#### دستاویزات کے معیار میں بہتریاں اور Microsoft Foundry Models کی نئی مثال
**یہ ورژن مخزن بھر میں دستاویزات کے معیار کو بہتر بناتا ہے اور gpt-4.1 چیٹ انٹرفیس کے ساتھ Microsoft Foundry Models کی تعیناتی کی مکمل مثال شامل کرتا ہے۔**

#### شامل کیا گیا
- **🤖 Microsoft Foundry Models چیٹ کی مثال**: `examples/azure-openai-chat/` میں فعال نفاذ کے ساتھ gpt-4.1 کی مکمل تعیناتی:
  - Microsoft Foundry Models کا مکمل بنیادی ڈھانچہ (gpt-4.1 ماڈل کی تعیناتی)
  - گفتگو کی تاریخ کے ساتھ Python کمانڈ لائن چیٹ انٹرفیس
  - API کلیدوں کو محفوظ طریقے سے ذخیرہ کرنے کے لیے Key Vault کا انضمام
  - ٹوکن کے استعمال کی نگرانی اور لاگت کا تخمینہ
  - شرح کی حد بندی اور خرابیوں کا انتظام
  - 35-45 منٹ کی تعیناتی گائیڈ کے ساتھ جامع README
  - پروڈکشن کے لیے تیار 11 فائلیں (Bicep ٹیمپلیٹس، Python ایپ، کنفیگریشن)
- **📚 دستاویزات کی مشقیں**: کنفیگریشن گائیڈ میں عملی مشقیں شامل کی گئیں:
  - مشق 1: متعدد ماحول کی کنفیگریشن (15 منٹ)
  - مشق 2: رازوں کے انتظام کی مشق (10 منٹ)
  - کامیابی کے واضح معیار اور تصدیقی مراحل
- **✅ تعیناتی کی تصدیق**: تعیناتی گائیڈ میں تصدیق کا حصہ شامل کیا گیا:
  - صحت کی جانچ کے طریقۂ کار
  - کامیابی کے معیار کی فہرست
  - تعیناتی کے تمام کمانڈز کے متوقع نتائج
  - مسائل حل کرنے کے لیے فوری حوالہ

#### بہتر بنایا گیا
- **examples/README.md**: A-گریڈ معیار (93%) تک بہتر بنایا گیا:
  - azure-openai-chat کو تمام متعلقہ حصوں میں شامل کیا گیا
  - مقامی مثالوں کی تعداد 3 سے بڑھا کر 4 کی گئی
  - AI ایپلیکیشن کی مثالوں کے جدول میں شامل کیا گیا
  - درمیانی سطح کے صارفین کے لیے فوری آغاز میں شامل کیا گیا
  - Microsoft Foundry ٹیمپلیٹس کے حصے میں شامل کیا گیا
  - موازنے کی میٹرکس اور ٹیکنالوجی تلاش کرنے کے حصے اپ ڈیٹ کیے گئے
- **دستاویزات کا معیار**: docs فولڈر میں B+ (87%) سے بہتر ہو کر A- (92%) ہوا:
  - اہم کمانڈ کی مثالوں میں متوقع نتائج شامل کیے گئے
  - کنفیگریشن کی تبدیلیوں کے لیے تصدیقی مراحل شامل کیے گئے
  - عملی مشقوں کے ذریعے ہاتھوں سے سیکھنے کے تجربے کو بہتر بنایا گیا

#### تبدیل کیا گیا
- **سیکھنے کی پیش رفت**: درمیانی سطح کے سیکھنے والوں کے لیے AI کی مثالوں کا بہتر انضمام
- **دستاویزات کی ساخت**: واضح نتائج والی زیادہ قابلِ عمل مشقیں
- **تصدیقی عمل**: اہم ورک فلو میں کامیابی کے واضح معیار شامل کیے گئے

#### بہتر بنایا گیا
- **ڈیولپر کا تجربہ**: Microsoft Foundry Models کی تعیناتی میں اب 35-45 منٹ لگتے ہیں (پیچیدہ متبادل طریقوں کے 60-90 منٹ کے مقابلے میں)
- **لاگت میں شفافیت**: Microsoft Foundry Models کی مثال کے لیے لاگت کا واضح تخمینہ ($50-200/month)
- **سیکھنے کا راستہ**: AI ڈیولپرز کے لیے azure-openai-chat کے ساتھ داخلے کا واضح نقطۂ آغاز
- **دستاویزات کے معیارات**: متوقع نتائج اور تصدیقی مراحل میں یکسانیت

#### توثیق شدہ
- ✅ Microsoft Foundry Models کی مثال `azd up` کے ساتھ مکمل طور پر فعال ہے
- ✅ نفاذ کی تمام 11 فائلوں کا نحوی ڈھانچہ درست ہے
- ✅ README کی ہدایات تعیناتی کے حقیقی تجربے سے مطابقت رکھتی ہیں
- ✅ دستاویزات کے روابط 8 سے زیادہ مقامات پر اپ ڈیٹ کیے گئے
- ✅ مثالوں کا اشاریہ 4 مقامی مثالوں کی درست عکاسی کرتا ہے
- ✅ جدولوں میں کوئی دہرائے گئے بیرونی روابط نہیں ہیں
- ✅ نیویگیشن کے تمام حوالے درست ہیں

#### تکنیکی نفاذ
- **Microsoft Foundry Models کا آرکیٹیکچر**: gpt-4.1 + Key Vault + Container Apps کا نمونہ
- **سیکیورٹی**: Managed Identity کے لیے تیار، راز Key Vault میں
- **نگرانی**: Application Insights کا انضمام
- **لاگت کا انتظام**: ٹوکنز کی نگرانی اور استعمال کی بہتری
- **تعیناتی**: مکمل سیٹ اپ کے لیے ایک واحد `azd up` کمانڈ

### [v3.6.0] - 2025-11-19

#### اہم اپ ڈیٹ: کنٹینر ایپ کی تعیناتی کی مثالیں
**یہ ورژن Azure Developer CLI (AZD) کا استعمال کرتے ہوئے کنٹینر ایپلیکیشنز کی جامع، پروڈکشن کے لیے تیار تعیناتی کی مثالیں پیش کرتا ہے، جن میں مکمل دستاویزات اور سیکھنے کے راستے میں انضمام شامل ہے۔**

#### شامل کیا گیا
- **🚀 کنٹینر ایپ کی مثالیں**: `examples/container-app/` میں نئی مقامی مثالیں:
  - [جامع رہنما](examples/container-app/README.md): کنٹینرائزڈ تعیناتیوں، فوری آغاز، پروڈکشن اور جدید نمونوں کا مکمل جائزہ
  - [سادہ Flask API](../../examples/container-app/simple-flask-api): اسکیل ٹو زیرو، ہیلتھ پروبز، نگرانی اور مسائل کے حل کے ساتھ ابتدائی افراد کے لیے موزوں REST API
  - [مائیکروسروسز آرکیٹیکچر](../../examples/container-app/microservices): پروڈکشن کے لیے تیار کثیر سروس تعیناتی (API Gateway، Product، Order، User، Notification)، غیر متزامن پیغام رسانی، Service Bus، Cosmos DB، Azure SQL، تقسیم شدہ ٹریسنگ، بلیو-گرین/کینری تعیناتی
- **بہترین طریقے**: کنٹینرائزڈ ورک لوڈز کے لیے سیکیورٹی، نگرانی، لاگت کی بہتری اور CI/CD کی رہنمائی
- **کوڈ کے نمونے**: مکمل `azure.yaml`، Bicep ٹیمپلیٹس اور متعدد زبانوں میں سروسز کے نفاذ (Python، Node.js، C#، Go)
- **ٹیسٹنگ اور مسائل کا حل**: اینڈ ٹو اینڈ ٹیسٹ کے منظرنامے، نگرانی کی کمانڈز، مسائل کے حل کی رہنمائی

#### تبدیل کیا گیا
- **README.md**: "مقامی مثالیں - کنٹینر ایپلیکیشنز" کے تحت کنٹینر ایپ کی نئی مثالیں نمایاں کرنے اور ان سے ربط دینے کے لیے اپ ڈیٹ کیا گیا
- **examples/README.md**: کنٹینر ایپ کی مثالوں کو نمایاں کرنے، موازنہ میٹرکس میں اندراجات شامل کرنے، اور ٹیکنالوجی/آرکیٹیکچر کے حوالوں کو اپ ڈیٹ کرنے کے لیے اپ ڈیٹ کیا گیا
- **کورس کا خاکہ اور مطالعے کی رہنما کتاب**: متعلقہ ابواب میں کنٹینر ایپ کی نئی مثالوں اور تعیناتی کے نمونوں کا حوالہ دینے کے لیے اپ ڈیٹ کیا گیا

#### توثیق شدہ
- ✅ تمام نئی مثالیں `azd up` کے ذریعے تعینات کی جا سکتی ہیں اور بہترین طریقوں کی پیروی کرتی ہیں
- ✅ دستاویزات کے باہمی روابط اور نیویگیشن اپ ڈیٹ کیے گئے
- ✅ مثالوں میں ابتدائی سے جدید سطح تک کے منظرنامے شامل ہیں، جن میں پروڈکشن مائیکروسروسز بھی شامل ہیں

#### نوٹس
- **دائرۂ کار**: صرف انگریزی دستاویزات اور مثالیں
- **اگلے مراحل**: آئندہ ریلیزز میں مزید جدید کنٹینر نمونوں اور CI/CD آٹومیشن کے ساتھ توسیع

### [v3.5.0] - 2025-11-19

#### پروڈکٹ کی نئی برانڈنگ: Microsoft Foundry
**یہ ورژن Microsoft کی سرکاری نئی برانڈنگ کی عکاسی کرتے ہوئے، انگریزی کی تمام دستاویزات میں پروڈکٹ کا نام "Microsoft Foundry" سے بدل کر "Microsoft Foundry" کرنے کی جامع تبدیلی نافذ کرتا ہے۔**

#### تبدیل کیا گیا
- **🔄 پروڈکٹ کے نام کی اپ ڈیٹ**: "Microsoft Foundry" سے "Microsoft Foundry" تک مکمل نئی برانڈنگ
  - `docs/` فولڈر میں انگریزی دستاویزات کے تمام حوالوں کو اپ ڈیٹ کیا گیا
  - فولڈر کا نام تبدیل کیا گیا: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - فائل کا نام تبدیل کیا گیا: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - کل: دستاویزات کی 7 فائلوں میں مواد کے 23 حوالے اپ ڈیٹ کیے گئے

- **📁 فولڈر کی ساخت میں تبدیلیاں**:
  - `docs/ai-foundry/` کا نام بدل کر `docs/microsoft-foundry/` رکھا گیا
  - فولڈر کی نئی ساخت کے مطابق تمام باہمی حوالوں کو اپ ڈیٹ کیا گیا
  - تمام دستاویزات میں نیویگیشن کے روابط کی توثیق کی گئی

- **📄 فائلوں کے نام کی تبدیلیاں**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - نئے فائل نام کی طرف اشارہ کرنے کے لیے تمام اندرونی روابط اپ ڈیٹ کیے گئے

#### اپ ڈیٹ شدہ فائلیں
- **باب کی دستاویزات** (7 فائلیں):
  - `docs/microsoft-foundry/ai-model-deployment.md` - نیویگیشن کے 3 روابط اپ ڈیٹ کیے گئے
  - `docs/microsoft-foundry/ai-workshop-lab.md` - پروڈکٹ کے نام کے 4 حوالے اپ ڈیٹ کیے گئے
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - پہلے ہی Microsoft Foundry استعمال کر رہا ہے (پچھلی اپ ڈیٹس کے بعد)
  - `docs/microsoft-foundry/production-ai-practices.md` - 3 حوالے اپ ڈیٹ کیے گئے (جائزہ، کمیونٹی کی رائے، دستاویزات)
  - `docs/getting-started/azd-basics.md` - باہمی حوالوں کے 4 روابط اپ ڈیٹ کیے گئے
  - `docs/getting-started/first-project.md` - باب کی نیویگیشن کے 2 روابط اپ ڈیٹ کیے گئے
  - `docs/getting-started/installation.md` - اگلے باب کے 2 روابط اپ ڈیٹ کیے گئے
  - `docs/troubleshooting/ai-troubleshooting.md` - 3 حوالے اپ ڈیٹ کیے گئے (نیویگیشن، Discord کمیونٹی)
  - `docs/troubleshooting/common-issues.md` - نیویگیشن کا 1 رابطہ اپ ڈیٹ کیا گیا
  - `docs/troubleshooting/debugging.md` - نیویگیشن کا 1 رابطہ اپ ڈیٹ کیا گیا

- **کورس کی ساخت کی فائلیں** (2 فائلیں):
  - `README.md` - 17 حوالے اپ ڈیٹ کیے گئے (کورس کا جائزہ، باب کے عنوانات، ٹیمپلیٹس کا حصہ، کمیونٹی کے مشاہدات)
  - `course-outline.md` - 14 حوالے اپ ڈیٹ کیے گئے (جائزہ، سیکھنے کے مقاصد، باب کے وسائل)

#### توثیق شدہ
- ✅ انگریزی دستاویزات میں "ai-foundry" فولڈر کے راستے کے کوئی باقی حوالے نہیں
- ✅ انگریزی دستاویزات میں "Microsoft Foundry" پروڈکٹ نام کے کوئی باقی حوالے نہیں
- ✅ فولڈر کی نئی ساخت کے ساتھ نیویگیشن کے تمام روابط فعال ہیں
- ✅ فائلوں اور فولڈرز کے نام کامیابی سے تبدیل کیے گئے
- ✅ ابواب کے درمیان باہمی حوالوں کی توثیق کی گئی

#### نوٹس
- **دائرۂ کار**: تبدیلیاں صرف `docs/` فولڈر کی انگریزی دستاویزات میں لاگو کی گئیں
- **ترجمے**: اس ورژن میں ترجمے کے فولڈرز (`translations/`) اپ ڈیٹ نہیں کیے گئے
- **ورکشاپ**: اس ورژن میں ورکشاپ کا مواد (`workshop/`) اپ ڈیٹ نہیں کیا گیا
- **مثالیں**: مثالوں کی فائلوں میں اب بھی پرانے نام استعمال ہو سکتے ہیں (آئندہ اپ ڈیٹ میں اس پر کام کیا جائے گا)
- **بیرونی روابط**: بیرونی URLs اور GitHub ریپوزٹری کے حوالے بدستور تبدیل نہیں ہوئے

#### معاونین کے لیے منتقلی کی رہنما کتاب
اگر آپ کے مقامی برانچز یا دستاویزات میں پرانی ساخت کا حوالہ ہے:
1. فولڈر کے حوالے اپ ڈیٹ کریں: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. فائل کے حوالے اپ ڈیٹ کریں: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. پروڈکٹ کا نام تبدیل کریں: "Microsoft Foundry" → "Microsoft Foundry"
4. تصدیق کریں کہ دستاویزات کے تمام اندرونی روابط اب بھی کام کرتے ہیں

---

### [v3.4.0] - 2025-10-24

#### بنیادی ڈھانچے کے پیش نظارے اور توثیق میں بہتریاں
**یہ ورژن Azure Developer CLI کی نئی پیش نظارہ خصوصیت کے لیے جامع معاونت متعارف کراتا ہے اور ورکشاپ میں صارف کے تجربے کو بہتر بناتا ہے۔**

#### شامل کیا گیا
- **🧪 azd provision --preview خصوصیت کی دستاویزات**: بنیادی ڈھانچے کے پیش نظارے کی نئی صلاحیت کی جامع وضاحت
  - چیٹ شیٹ میں کمانڈ کا حوالہ اور استعمال کی مثالیں
  - استعمال کے معاملات اور فوائد کے ساتھ پروویژننگ گائیڈ میں تفصیلی انضمام
  - زیادہ محفوظ تعیناتی کی توثیق کے لیے ابتدائی جانچ کا انضمام
  - حفاظت کو ترجیح دینے والے تعیناتی کے طریقوں کے ساتھ آغاز کرنے کی رہنما کتاب میں اپ ڈیٹس
- **🚧 ورکشاپ کی حیثیت کا بینر**: ورکشاپ کی تیاری کی حیثیت ظاہر کرنے والا پیشہ ورانہ HTML بینر
  - واضح ابلاغِ صارف کے لیے تعمیراتی نشانات کے ساتھ گریڈینٹ ڈیزائن
  - شفافیت کے لیے آخری اپ ڈیٹ کا وقت
  - تمام اقسام کے آلات کے لیے موبائل پر موزوں ڈیزائن

#### بہتر بنایا گیا
- **بنیادی ڈھانچے کی حفاظت**: پیش نظارہ کی فعالیت کو تعیناتی کی تمام دستاویزات میں شامل کیا گیا
- **تعیناتی سے پہلے کی توثیق**: خودکار اسکرپٹس میں اب بنیادی ڈھانچے کے پیش نظارے کی جانچ شامل ہے
- **ڈیولپر کا ورک فلو**: بہترین طریقے کے طور پر پیش نظارہ شامل کرنے کے لیے کمانڈز کی ترتیب اپ ڈیٹ کی گئی
- **ورکشاپ کا تجربہ**: مواد کی تیاری کی حیثیت کے بارے میں صارفین کے لیے واضح توقعات مقرر کی گئیں

#### تبدیل کیا گیا
- **تعیناتی کے بہترین طریقے**: پیش نظارے کو پہلے استعمال کرنے والا ورک فلو اب تجویز کردہ طریقہ ہے
- **دستاویزات کا بہاؤ**: بنیادی ڈھانچے کی توثیق کو سیکھنے کے عمل میں پہلے شامل کیا گیا
- **ورکشاپ کی پیشکش**: ترقی کے واضح شیڈول کے ساتھ پیشہ ورانہ حیثیت کا ابلاغ

#### بہتر بنایا گیا
- **حفاظت کو ترجیح دینے کا طریقہ**: اب بنیادی ڈھانچے کی تبدیلیوں کی تعیناتی سے پہلے توثیق کی جا سکتی ہے
- **ٹیم کا اشتراک**: پیش نظارے کے نتائج جائزے اور منظوری کے لیے شیئر کیے جا سکتے ہیں
- **لاگت سے آگاہی**: پروویژننگ سے پہلے وسائل کی لاگت کی بہتر سمجھ
- **خطرے میں کمی**: پیشگی توثیق کے ذریعے تعیناتی کی ناکامیوں میں کمی

#### تکنیکی نفاذ
- **متعدد دستاویزات میں انضمام**: پیش نظارے کی خصوصیت 4 اہم فائلوں میں درج کی گئی
- **کمانڈ کے نمونے**: پوری دستاویزات میں یکساں نحو اور مثالیں
- **بہترین طریقوں کا انضمام**: توثیقی ورک فلوز اور اسکرپٹس میں پیش نظارہ شامل
- **بصری نشانات**: آسانی سے دریافت کے لیے نئی خصوصیت کے واضح نشانات

#### ورکشاپ کا بنیادی ڈھانچہ
- **حیثیت کا ابلاغ**: گریڈینٹ اسٹائلنگ والا پیشہ ورانہ HTML بینر
- **صارف کا تجربہ**: ترقی کی واضح حیثیت الجھن سے بچاتی ہے
- **پیشہ ورانہ پیشکش**: توقعات واضح کرتے ہوئے ریپوزٹری کی ساکھ برقرار رکھتی ہے
- **شیڈول میں شفافیت**: جواب دہی کے لیے اکتوبر 2025 میں آخری اپ ڈیٹ کا وقت

### [v3.3.0] - 2025-09-24

#### ورکشاپ کے بہتر مواد اور انٹرایکٹو سیکھنے کا تجربہ
**یہ ورژن براؤزر پر مبنی انٹرایکٹو رہنماؤں اور منظم سیکھنے کے راستوں کے ساتھ ورکشاپ کا جامع مواد متعارف کراتا ہے۔**

#### شامل کیا گیا
- **🎥 انٹرایکٹو ورکشاپ گائیڈ**: MkDocs کے پیش نظارہ کی سہولت کے ساتھ براؤزر پر مبنی ورکشاپ کا تجربہ
- **📝 ورکشاپ کی منظم ہدایات**: دریافت سے تخصیص تک 7 مراحل پر مشتمل رہنمائی والا سیکھنے کا راستہ
  - 0-تعارف: ورکشاپ کا جائزہ اور سیٹ اپ
  - 1-AI-Template-منتخب-کریں: ٹیمپلیٹ کی دریافت اور انتخاب کا عمل
  - 2-AI-Template-کی-توثیق-کریں: تعیناتی اور توثیق کے طریقۂ کار
  - 3-AI-Template-کی-ساخت-سمجھیں: ٹیمپلیٹ کے آرکیٹیکچر کو سمجھنا
  - 4-AI-Template-کنفیگر-کریں: کنفیگریشن اور تخصیص
  - 5-AI-Template-کو-حسبِ-ضرورت-بنائیں: جدید ترامیم اور تکرار
  - 6-بنیادی-ڈھانچہ-ختم-کریں: صفائی اور وسائل کا انتظام
  - 7-اختتام: خلاصہ اور اگلے مراحل
- **🛠️ ورکشاپ کے ٹولز**: سیکھنے کے بہتر تجربے کے لیے Material تھیم کے ساتھ MkDocs کنفیگریشن
- **🎯 عملی سیکھنے کا راستہ**: 3 مراحل کا طریقۂ کار (دریافت → تعیناتی → تخصیص)
- **📱 GitHub Codespaces کا انضمام**: ڈیولپمنٹ کا ماحول بآسانی ترتیب دینا

#### بہتر بنایا گیا
- **AI ورکشاپ لیب**: 2-3 گھنٹے کے جامع اور منظم سیکھنے کے تجربے کے ساتھ توسیع
- **ورکشاپ کی دستاویزات**: نیویگیشن اور بصری معاونات کے ساتھ پیشہ ورانہ پیشکش
- **سیکھنے کی پیش رفت**: ٹیمپلیٹ کے انتخاب سے پروڈکشن تعیناتی تک واضح مرحلہ وار رہنمائی
- **ڈیولپر کا تجربہ**: ڈیولپمنٹ ورک فلوز کو ہموار کرنے کے لیے مربوط ٹولز

#### بہتر بنایا گیا
- **رسائی پذیری**: تلاش، نقل کرنے کی فعالیت اور تھیم ٹوگل کے ساتھ براؤزر پر مبنی انٹرفیس
- **اپنی رفتار سے سیکھنا**: سیکھنے کی مختلف رفتاروں کے مطابق لچک دار ورکشاپ کی ساخت
- **عملی اطلاق**: حقیقی دنیا میں AI ٹیمپلیٹ کی تعیناتی کے منظرنامے
- **کمیونٹی کا انضمام**: ورکشاپ میں معاونت اور اشتراک کے لیے Discord کا انضمام

#### ورکشاپ کی خصوصیات
- **بلٹ اِن تلاش**: کلیدی الفاظ اور اسباق کو تیزی سے تلاش کرنا
- **کوڈ بلاکس نقل کریں**: کوڈ کی تمام مثالوں کے لیے ہوور کرکے نقل کرنے کی سہولت
- **تھیم ٹوگل**: مختلف ترجیحات کے لیے ڈارک/لائٹ موڈ کی معاونت
- **بصری اثاثے**: بہتر سمجھ کے لیے اسکرین شاٹس اور خاکے
- **مدد کا انضمام**: کمیونٹی کی معاونت کے لیے Discord تک براہِ راست رسائی

### [v3.2.0] - 2025-09-17

#### نیویگیشن کی بڑی ازسرِنو ترتیب اور ابواب پر مبنی سیکھنے کا نظام
**یہ ورژن پوری ریپوزٹری میں بہتر نیویگیشن کے ساتھ ابواب پر مبنی سیکھنے کی جامع ساخت متعارف کراتا ہے۔**

#### شامل کیا گیا
- **📚 ابواب پر مبنی سیکھنے کا نظام**: پورے کورس کو سیکھنے کے 8 تدریجی ابواب میں ازسرِنو ترتیب دیا گیا
  - باب 1: بنیاد اور فوری آغاز (⭐ - 30-45 منٹ)
  - باب 2: AI-مرکوز ڈیولپمنٹ (⭐⭐ - 1-2 گھنٹے)
  - باب 3: کنفیگریشن اور تصدیق (⭐⭐ - 45-60 منٹ)
  - باب 4: کوڈ کے طور پر بنیادی ڈھانچہ اور تعیناتی (⭐⭐⭐ - 1-1.5 گھنٹے)
  - باب 5: کثیر ایجنٹ AI حل (⭐⭐⭐⭐ - 2-3 گھنٹے)
  - باب 6: تعیناتی سے پہلے توثیق اور منصوبہ بندی (⭐⭐ - 1 گھنٹہ)
  - باب 7: مسائل کا حل اور ڈیبگنگ (⭐⭐ - 1-1.5 گھنٹے)
  - باب 8: پروڈکشن اور انٹرپرائز کے نمونے (⭐⭐⭐⭐ - 2-3 گھنٹے)
- **📚 جامع نیویگیشن نظام**: تمام دستاویزات میں یکساں نیویگیشن ہیڈرز اور فوٹرز
- **🎯 پیش رفت کی نگرانی**: کورس مکمل کرنے کی چیک لسٹ اور سیکھنے کی توثیق کا نظام
- **🗺️ سیکھنے کے راستے کی رہنمائی**: تجربے کی مختلف سطحوں اور اہداف کے لیے واضح نقطۂ آغاز
- **🔗 باہمی حوالوں کی نیویگیشن**: متعلقہ ابواب اور پیشگی تقاضوں کے واضح روابط

#### بہتر بنایا گیا
- **README کی ساخت**: ابواب پر مبنی تنظیم کے ساتھ ایک منظم سیکھنے کے پلیٹ فارم میں تبدیل کیا گیا
- **دستاویزات کی نیویگیشن**: اب ہر صفحے میں باب کا سیاق و سباق اور پیش رفت کی رہنمائی شامل ہے
- **ٹیمپلیٹس کی تنظیم**: مثالوں اور ٹیمپلیٹس کو سیکھنے کے مناسب ابواب سے منسلک کیا گیا
- **وسائل کا انضمام**: چیٹ شیٹس، اکثر پوچھے گئے سوالات اور مطالعے کی رہنما کتابیں متعلقہ ابواب سے منسلک کی گئیں
- **ورکشاپ کا انضمام**: عملی لیبز کو متعدد ابواب کے سیکھنے کے مقاصد سے منسلک کیا گیا

#### تبدیل کیا گیا
- **سیکھنے کی پیش رفت**: خطی دستاویزات سے لچکدار، ابواب پر مبنی سیکھنے کی طرف منتقل
- **کنفیگریشن کی جگہ کا تعین**: سیکھنے کے بہتر بہاؤ کے لیے کنفیگریشن گائیڈ کو باب 3 میں منتقل کیا گیا
- **AI مواد کا انضمام**: سیکھنے کے پورے سفر میں AI سے متعلق مواد کا بہتر انضمام
- **پروڈکشن مواد**: انٹرپرائز سیکھنے والوں کے لیے جدید پیٹرنز کو باب 8 میں یکجا کیا گیا

#### بہتریاں
- **صارف کا تجربہ**: نیویگیشن کے واضح بریڈ کرمبز اور ابواب کی پیش رفت کے اشارے
- **رسائی پذیری**: کورس میں آسانی سے آگے بڑھنے کے لیے یکساں نیویگیشن پیٹرنز
- **پیشہ ورانہ پیشکش**: یونیورسٹی طرز کا کورس ڈھانچہ، جو تعلیمی اور کارپوریٹ تربیت کے لیے موزوں ہے
- **سیکھنے کی کارکردگی**: بہتر تنظیم کے ذریعے متعلقہ مواد تلاش کرنے میں لگنے والا وقت کم کیا گیا

#### تکنیکی نفاذ
- **نیویگیشن ہیڈرز**: 40 سے زائد دستاویزی فائلوں میں باب کی نیویگیشن کو معیاری بنایا گیا
- **فٹر نیویگیشن**: پیش رفت کے لیے یکساں رہنمائی اور باب مکمل ہونے کے اشارے
- **باہمی روابط**: متعلقہ تصورات کو جوڑنے والا جامع اندرونی لنکنگ سسٹم
- **بابوں کی نقشہ بندی**: ٹیمپلیٹس اور مثالیں سیکھنے کے مقاصد کے ساتھ واضح طور پر منسلک

#### اسٹڈی گائیڈ میں بہتری
- **📚 جامع سیکھنے کے مقاصد**: اسٹڈی گائیڈ کو 8 ابواب کے نظام سے ہم آہنگ کرنے کے لیے نئے سرے سے ترتیب دیا گیا
- **🎯 باب پر مبنی جائزہ**: ہر باب میں سیکھنے کے مخصوص مقاصد اور عملی مشقیں شامل ہیں
- **📋 پیش رفت کی نگرانی**: قابل پیمائش نتائج اور تکمیل کی چیک لسٹس کے ساتھ ہفتہ وار سیکھنے کا شیڈول
- **❓ جائزے کے سوالات**: پیشہ ورانہ نتائج کے ساتھ ہر باب کے لیے علم کی توثیق کے سوالات
- **🛠️ عملی مشقیں**: حقیقی ڈیپلائمنٹ منظرناموں اور خرابیوں کے ازالے کے ساتھ عملی سرگرمیاں
- **📊 مہارتوں کی پیش رفت**: بنیادی تصورات سے انٹرپرائز پیٹرنز تک واضح پیش رفت، جس میں کیریئر کی ترقی پر توجہ دی گئی ہے
- **🎓 سرٹیفیکیشن فریم ورک**: پیشہ ورانہ ترقی کے نتائج اور کمیونٹی میں شناخت کا نظام
- **⏱️ ٹائم لائن کا انتظام**: سنگِ میل کی توثیق کے ساتھ 10 ہفتوں کا منظم سیکھنے کا منصوبہ

### [v3.1.0] - 2025-09-17

#### بہتر ملٹی ایجنٹ AI حل
**یہ ورژن بہتر ایجنٹ ناموں اور بہتر دستاویزات کے ذریعے ملٹی ایجنٹ ریٹیل حل کو بہتر بناتا ہے۔**

#### تبدیلیاں
- **ملٹی ایجنٹ اصطلاحات**: واضح فہم کے لیے ریٹیل ملٹی ایجنٹ حل میں "Cora agent" کو "Customer agent" سے تبدیل کیا گیا
- **ایجنٹ آرکیٹیکچر**: تمام دستاویزات، ARM ٹیمپلیٹس اور کوڈ مثالوں کو یکساں "Customer agent" نام استعمال کرنے کے لیے اپ ڈیٹ کیا گیا
- **کنفیگریشن کی مثالیں**: تازہ کردہ نام رکھنے کے طریقوں کے ساتھ ایجنٹ کنفیگریشن پیٹرنز کو جدید بنایا گیا
- **دستاویزات میں یکسانیت**: یقینی بنایا گیا کہ تمام حوالوں میں پیشہ ورانہ اور وضاحتی ایجنٹ نام استعمال ہوں

#### بہتر بنایا گیا
- **ARM ٹیمپلیٹ پیکیج**: retail-multiagent-arm-template کو Customer agent کے حوالوں کے ساتھ اپ ڈیٹ کیا گیا
- **آرکیٹیکچر ڈایاگرامز**: ایجنٹ کے تازہ کردہ ناموں کے ساتھ Mermaid ڈایاگرامز کو نیا کیا گیا
- **کوڈ کی مثالیں**: Python کلاسز اور نفاذ کی مثالیں اب CustomerAgent نام استعمال کرتی ہیں
- **ماحولیاتی متغیرات**: تمام ڈیپلائمنٹ اسکرپٹس کو CUSTOMER_AGENT_NAME کنونشنز استعمال کرنے کے لیے اپ ڈیٹ کیا گیا

#### بہتریاں
- **ڈویلپر کا تجربہ**: دستاویزات میں ایجنٹ کے کردار اور ذمہ داریوں کی زیادہ وضاحت
- **پروڈکشن کے لیے تیاری**: انٹرپرائز کے نام رکھنے کے کنونشنز سے بہتر ہم آہنگی
- **سیکھنے کا مواد**: تعلیمی مقاصد کے لیے زیادہ آسان فہم ایجنٹ نام
- **ٹیمپلیٹ کا استعمال**: ایجنٹ کے افعال اور ڈیپلائمنٹ پیٹرنز کو سمجھنا آسان بنایا گیا

#### تکنیکی تفصیلات
- Mermaid آرکیٹیکچر ڈایاگرامز کو CustomerAgent کے حوالوں کے ساتھ اپ ڈیٹ کیا گیا
- Python مثالوں میں CoraAgent کلاس کے ناموں کو CustomerAgent سے تبدیل کیا گیا
- ARM ٹیمپلیٹ کی JSON کنفیگریشنز میں ترمیم کرکے "customer" ایجنٹ کی قسم استعمال کی گئی
- ماحولیاتی متغیرات کو CORA_AGENT_* سے CUSTOMER_AGENT_* پیٹرنز میں اپ ڈیٹ کیا گیا
- تمام ڈیپلائمنٹ کمانڈز اور کنٹینر کنفیگریشنز کو نیا کیا گیا

### [v3.0.0] - 2025-09-12

#### بڑی تبدیلیاں - AI ڈویلپرز پر توجہ اور Microsoft Foundry کا انضمام
**یہ ورژن Microsoft Foundry کے انضمام کے ساتھ ریپوزٹری کو AI پر مرکوز ایک جامع تعلیمی وسیلے میں تبدیل کرتا ہے۔**

#### شامل کیا گیا
- **🤖 AI کو اولین ترجیح دینے والا سیکھنے کا راستہ**: AI ڈویلپرز اور انجینئرز کو ترجیح دینے کے لیے مکمل ازسرِنو تشکیل
- **Microsoft Foundry کے انضمام کی گائیڈ**: AZD کو Microsoft Foundry سروسز سے منسلک کرنے کے لیے جامع دستاویزات
- **AI ماڈل ڈیپلائمنٹ پیٹرنز**: ماڈل کے انتخاب، کنفیگریشن اور پروڈکشن ڈیپلائمنٹ کی حکمتِ عملیوں پر تفصیلی گائیڈ
- **AI ورکشاپ لیب**: AI ایپلیکیشنز کو AZD کے ذریعے ڈیپلائے کیے جانے والے حل میں تبدیل کرنے کے لیے 2-3 گھنٹے کی عملی ورکشاپ
- **پروڈکشن AI کے بہترین طریقے**: AI ورک لوڈز کو وسعت دینے، ان کی نگرانی اور تحفظ کے لیے انٹرپرائز کے لیے تیار پیٹرنز
- **AI سے متعلق مسائل کے ازالے کی گائیڈ**: Microsoft Foundry Models، Cognitive Services اور AI ڈیپلائمنٹ کے مسائل کے ازالے کے لیے جامع گائیڈ
- **AI ٹیمپلیٹ گیلری**: پیچیدگی کی درجہ بندی کے ساتھ Microsoft Foundry ٹیمپلیٹس کا منتخب مجموعہ
- **ورکشاپ کا مواد**: عملی لیبز اور حوالہ جاتی مواد کے ساتھ ورکشاپ کا مکمل ڈھانچہ

#### بہتر بنایا گیا
- **README کا ڈھانچہ**: Microsoft Foundry Discord کے کمیونٹی دلچسپی کے 45% ڈیٹا کے ساتھ AI ڈویلپرز پر مرکوز
- **سیکھنے کے راستے**: طلبہ اور DevOps انجینئرز کے روایتی راستوں کے ساتھ AI ڈویلپرز کے لیے مخصوص سفر
- **ٹیمپلیٹ کی تجاویز**: منتخب AI ٹیمپلیٹس، جن میں azure-search-openai-demo، contoso-chat اور openai-chat-app-quickstart شامل ہیں
- **کمیونٹی کا انضمام**: AI سے مخصوص چینلز اور مباحثوں کے ساتھ Discord کمیونٹی کی بہتر معاونت

#### سیکیورٹی اور پروڈکشن پر توجہ
- **منظم شناخت کے پیٹرنز**: AI سے متعلق تصدیق اور سیکیورٹی کنفیگریشنز
- **لاگت کی اصلاح**: AI ورک لوڈز کے لیے ٹوکن کے استعمال کی نگرانی اور بجٹ کنٹرولز
- **ملٹی ریجن ڈیپلائمنٹ**: AI ایپلیکیشنز کی عالمی ڈیپلائمنٹ کے لیے حکمتِ عملیاں
- **کارکردگی کی نگرانی**: AI سے متعلق میٹرکس اور Application Insights کا انضمام

#### دستاویزات کا معیار
- **خطی کورس ڈھانچہ**: ابتدائی سطح سے جدید AI ڈیپلائمنٹ پیٹرنز تک منطقی پیش رفت
- **تصدیق شدہ URLs**: تمام بیرونی ریپوزٹری لنکس کی تصدیق کی گئی اور انہیں قابلِ رسائی پایا گیا
- **مکمل حوالہ جاتی مواد**: تمام اندرونی دستاویزی لنکس کی توثیق کی گئی اور وہ فعال ہیں
- **پروڈکشن کے لیے تیار**: حقیقی دنیا کی مثالوں کے ساتھ انٹرپرائز ڈیپلائمنٹ پیٹرنز

### [v2.0.0] - 2025-09-09

#### بڑی تبدیلیاں - ریپوزٹری کی ازسرِنو تشکیل اور پیشہ ورانہ بہتری
**یہ ورژن ریپوزٹری کے ڈھانچے اور مواد کی پیشکش میں ایک نمایاں تبدیلی کی عکاسی کرتا ہے۔**

#### شامل کیا گیا
- **منظم تعلیمی فریم ورک**: اب دستاویزات کے تمام صفحات میں تعارف، سیکھنے کے اہداف اور سیکھنے کے نتائج کے حصے شامل ہیں
- **نیویگیشن سسٹم**: رہنمائی کے ساتھ سیکھنے کی پیش رفت کے لیے تمام دستاویزات میں پچھلے/اگلے سبق کے لنکس شامل کیے گئے
- **اسٹڈی گائیڈ**: سیکھنے کے مقاصد، عملی مشقوں اور جائزے کے مواد کے ساتھ جامع study-guide.md
- **پیشہ ورانہ پیشکش**: رسائی پذیری اور پیشہ ورانہ ظاہری شکل بہتر بنانے کے لیے تمام ایموجی آئیکنز ہٹا دیے گئے
- **بہتر مواد کا ڈھانچہ**: سیکھنے کے مواد کی تنظیم اور بہاؤ بہتر بنایا گیا

#### تبدیلیاں
- **دستاویزات کا فارمیٹ**: سیکھنے پر مرکوز یکساں ڈھانچے کے ساتھ تمام دستاویزات کو معیاری بنایا گیا
- **نیویگیشن کا بہاؤ**: تمام تعلیمی مواد میں منطقی پیش رفت نافذ کی گئی
- **مواد کی پیشکش**: واضح اور پیشہ ورانہ فارمیٹنگ کو ترجیح دینے کے لیے آرائشی عناصر ہٹا دیے گئے
- **لنک کا ڈھانچہ**: نئے نیویگیشن سسٹم کی معاونت کے لیے تمام اندرونی لنکس اپ ڈیٹ کیے گئے

#### بہتریاں
- **رسائی پذیری**: اسکرین ریڈر کے ساتھ بہتر مطابقت کے لیے ایموجی پر انحصار ختم کیا گیا
- **پیشہ ورانہ ظاہری شکل**: صاف ستھری، تعلیمی طرز کی پیشکش، جو انٹرپرائز سیکھنے کے لیے موزوں ہے
- **سیکھنے کا تجربہ**: ہر سبق کے واضح مقاصد اور نتائج کے ساتھ منظم طریقۂ کار
- **مواد کی تنظیم**: متعلقہ موضوعات کے درمیان بہتر منطقی بہاؤ اور ربط

### [v1.0.0] - 2025-09-09

#### ابتدائی ریلیز - جامع AZD تعلیمی ریپوزٹری

#### شامل کیا گیا
- **بنیادی دستاویزات کا ڈھانچہ**
  - شروع کرنے کے لیے گائیڈز کی مکمل سیریز
  - ڈیپلائمنٹ اور پروویژننگ کی جامع دستاویزات
  - مسائل کے ازالے کے تفصیلی وسائل اور ڈیبگنگ گائیڈز
  - ڈیپلائمنٹ سے پہلے توثیق کے ٹولز اور طریقۂ کار

- **شروع کرنے کا ماڈیول**
  - AZD کی بنیادی باتیں: بنیادی تصورات اور اصطلاحات
  - انسٹالیشن گائیڈ: پلیٹ فارم کے لحاظ سے سیٹ اپ کی ہدایات
  - کنفیگریشن گائیڈ: ماحول کی ترتیب اور تصدیق
  - پہلا پروجیکٹ ٹیوٹوریل: عملی سیکھنے کے لیے مرحلہ وار رہنمائی

- **ڈیپلائمنٹ اور پروویژننگ ماڈیول**
  - ڈیپلائمنٹ گائیڈ: ورک فلو کی مکمل دستاویزات
  - پروویژننگ گائیڈ: Bicep کے ساتھ کوڈ کے طور پر انفراسٹرکچر
  - پروڈکشن ڈیپلائمنٹس کے بہترین طریقے
  - ملٹی سروس آرکیٹیکچر پیٹرنز

- **ڈیپلائمنٹ سے پہلے توثیق کا ماڈیول**
  - صلاحیت کی منصوبہ بندی: Azure وسائل کی دستیابی کی توثیق
  - SKU کا انتخاب: سروس کے درجات کے لیے جامع رہنمائی
  - ابتدائی جانچیں: خودکار توثیقی اسکرپٹس (PowerShell اور Bash)
  - لاگت کا تخمینہ اور بجٹ کی منصوبہ بندی کے ٹولز

- **مسائل کے ازالے کا ماڈیول**
  - عام مسائل: اکثر پیش آنے والے مسائل اور ان کے حل
  - ڈیبگنگ گائیڈ: مسائل کے ازالے کے منظم طریقۂ کار
  - جدید تشخیصی تکنیکیں اور ٹولز
  - کارکردگی کی نگرانی اور اصلاح

- **وسائل اور حوالہ جات**
  - کمانڈ چیٹ شیٹ: ضروری کمانڈز کا فوری حوالہ
  - اصطلاحات کی فہرست: اصطلاحات اور مخففات کی جامع تعریفیں
  - FAQ: عام سوالات کے تفصیلی جوابات
  - بیرونی وسائل کے لنکس اور کمیونٹی روابط

- **مثالیں اور ٹیمپلیٹس**
  - سادہ ویب ایپلیکیشن کی مثال
  - جامد ویب سائٹ ڈیپلائمنٹ ٹیمپلیٹ
  - کنٹینر ایپلیکیشن کنفیگریشن
  - ڈیٹابیس انضمام کے پیٹرنز
  - مائیکروسروسز آرکیٹیکچر کی مثالیں
  - سرور لیس فنکشنز کے نفاذ

#### خصوصیات
- **ملٹی پلیٹ فارم معاونت**: Windows، macOS اور Linux کے لیے انسٹالیشن اور کنفیگریشن گائیڈز
- **مختلف مہارت کی سطحیں**: طلبہ سے لے کر پیشہ ور ڈویلپرز تک کے لیے تیار کردہ مواد
- **عملی توجہ**: عملی مثالیں اور حقیقی دنیا کے منظرنامے
- **جامع احاطہ**: بنیادی تصورات سے لے کر جدید انٹرپرائز پیٹرنز تک
- **سیکیورٹی کو اولین ترجیح دینے والا طریقۂ کار**: سیکیورٹی کے بہترین طریقے تمام مواد میں شامل
- **لاگت کی اصلاح**: کم لاگت والی ڈیپلائمنٹس اور وسائل کے انتظام کے لیے رہنمائی

#### دستاویزات کا معیار
- **کوڈ کی تفصیلی مثالیں**: عملی اور آزمودہ کوڈ کے نمونے
- **مرحلہ وار ہدایات**: واضح اور قابلِ عمل رہنمائی
- **خرابیوں کا جامع انتظام**: عام مسائل کے ازالے کی رہنمائی
- **بہترین طریقوں کا انضمام**: صنعتی معیارات اور سفارشات
- **ورژن کی مطابقت**: Azure کی تازہ ترین سروسز اور azd خصوصیات کے مطابق تازہ ترین

## مستقبل کے لیے طے شدہ بہتریاں

### ورژن 3.1.0 (منصوبہ بند)
#### AI پلیٹ فارم کی توسیع
- **متعدد ماڈلز کی معاونت**: Hugging Face، Azure Machine Learning اور حسبِ ضرورت ماڈلز کے لیے انضمام کے پیٹرنز
- **AI ایجنٹ فریم ورکس**: LangChain، Semantic Kernel اور AutoGen ڈیپلائمنٹس کے لیے ٹیمپلیٹس
- **جدید RAG پیٹرنز**: Azure AI Search کے علاوہ ویکٹر ڈیٹابیس کے اختیارات (Pinecone، Weaviate وغیرہ)
- **AI کی مشاہدہ پذیری**: ماڈل کی کارکردگی، ٹوکن کے استعمال اور جوابات کے معیار کے لیے بہتر نگرانی

#### ڈویلپر کا تجربہ
- **VS Code ایکسٹینشن**: یکجا AZD + Microsoft Foundry ڈویلپمنٹ تجربہ
- **GitHub Copilot کا انضمام**: AI کی مدد سے AZD ٹیمپلیٹس کی تیاری
- **انٹرایکٹو ٹیوٹوریلز**: AI منظرناموں کے لیے خودکار توثیق کے ساتھ عملی کوڈنگ مشقیں
- **ویڈیو مواد**: AI ڈیپلائمنٹس پر توجہ دینے والے بصری طور پر سیکھنے والوں کے لیے اضافی ویڈیو ٹیوٹوریلز

### ورژن 4.0.0 (منصوبہ بند)
#### انٹرپرائز AI پیٹرنز
- **گورننس فریم ورک**: AI ماڈل گورننس، تعمیل اور آڈٹ ٹریلز
- **ملٹی ٹیننٹ AI**: الگ تھلگ AI سروسز کے ساتھ متعدد صارفین کو خدمات فراہم کرنے کے پیٹرنز
- **ایج AI ڈیپلائمنٹ**: Azure IoT Edge اور کنٹینر انسٹینسز کے ساتھ انضمام
- **ہائبرڈ کلاؤڈ AI**: AI ورک لوڈز کے لیے ملٹی کلاؤڈ اور ہائبرڈ ڈیپلائمنٹ پیٹرنز

#### جدید خصوصیات
- **AI پائپ لائن آٹومیشن**: Azure Machine Learning پائپ لائنز کے ساتھ MLOps کا انضمام
- **جدید سیکیورٹی**: زیرو ٹرسٹ پیٹرنز، نجی اینڈ پوائنٹس اور جدید تھریٹ پروٹیکشن
- **کارکردگی کی اصلاح**: زیادہ تھروپٹ والی AI ایپلیکیشنز کے لیے جدید ٹیوننگ اور اسکیلنگ کی حکمتِ عملیاں
- **عالمی تقسیم**: AI ایپلیکیشنز کے لیے مواد کی ترسیل اور ایج کیشنگ کے پیٹرنز

### ورژن 3.0.0 (منصوبہ بند) - موجودہ ریلیز نے اس کی جگہ لے لی
#### مجوزہ اضافے - اب v3.0.0 میں نافذ ہیں
- ✅ **AI پر مرکوز مواد**: Microsoft Foundry کا جامع انضمام (مکمل)
- ✅ **انٹرایکٹو ٹیوٹوریلز**: عملی AI ورکشاپ لیب (مکمل)
- ✅ **جدید سیکیورٹی ماڈیول**: AI سے متعلق سیکیورٹی پیٹرنز (مکمل)
- ✅ **کارکردگی کی اصلاح**: AI ورک لوڈ ٹیوننگ کی حکمتِ عملیاں (مکمل)

### ورژن 2.1.0 (منصوبہ بند) - جزوی طور پر v3.0.0 میں نافذ
#### معمولی بہتریاں - کچھ موجودہ ریلیز میں مکمل
- ✅ **اضافی مثالیں**: AI پر مرکوز ڈیپلائمنٹ منظرنامے (مکمل)
- ✅ **توسیع شدہ FAQ**: AI سے متعلق سوالات اور مسائل کا ازالہ (مکمل)
- **ٹول انضمام**: بہتر IDE اور ایڈیٹر انضمام کی گائیڈز
- ✅ **نگرانی میں توسیع**: AI سے متعلق نگرانی اور الرٹنگ کے پیٹرنز (مکمل)

#### مستقبل کی ریلیز کے لیے اب بھی منصوبہ بند
- **موبائل کے لیے موزوں دستاویزات**: موبائل پر سیکھنے کے لیے جوابی ڈیزائن
- **آف لائن رسائی**: ڈاؤن لوڈ کے قابل دستاویزی پیکیجز
- **بہتر IDE انضمام**: AZD + AI ورک فلوز کے لیے VS Code ایکسٹینشن
- **کمیونٹی ڈیش بورڈ**: کمیونٹی کے حقیقی وقت کے میٹرکس اور تعاون کی نگرانی

## چینج لاگ میں تعاون

### تبدیلیوں کی رپورٹ کرنا
اس ریپوزٹری میں تعاون کرتے وقت، براہِ کرم یقینی بنائیں کہ چینج لاگ کے اندراجات میں یہ شامل ہوں:

1. **ورژن نمبر**: سیمینٹک ورژننگ (major.minor.patch) کے مطابق
2. **تاریخ**: YYYY-MM-DD فارمیٹ میں ریلیز یا اپ ڈیٹ کی تاریخ
3. **زمرہ**: شامل کیا گیا، تبدیل کیا گیا، فرسودہ، ہٹایا گیا، درست کیا گیا، سیکیورٹی
4. **واضح وضاحت**: کیا تبدیل ہوا، اس کی مختصر وضاحت
5. **اثرات کا جائزہ**: تبدیلیوں سے موجودہ صارفین پر کیا اثر پڑتا ہے

### تبدیلیوں کے زمرے

#### شامل کیا گیا
- نئی خصوصیات، دستاویزات کے حصے یا صلاحیتیں
- نئی مثالیں، ٹیمپلیٹس یا سیکھنے کے وسائل
- اضافی ٹولز، اسکرپٹس یا یوٹیلیٹیز

#### تبدیل کیا گیا
- موجودہ فعالیت یا دستاویزات میں ترامیم
- وضاحت یا درستی بہتر بنانے کے لیے اپ ڈیٹس
- مواد یا تنظیمِ نو کی ازسرِنو ترتیب

#### فرسودہ
- وہ خصوصیات یا طریقۂ کار جنہیں بتدریج ختم کیا جا رہا ہے
- دستاویزات کے وہ حصے جنہیں ہٹانے کا منصوبہ ہے
- وہ طریقے جن کے بہتر متبادل موجود ہیں

#### ہٹایا گیا
- وہ خصوصیات، دستاویزات یا مثالیں جو اب متعلقہ نہیں رہیں
- پرانی معلومات یا فرسودہ طریقۂ کار
- غیر ضروری یا یکجا کیا گیا مواد

#### درست کیا گیا
- دستاویزات یا کوڈ میں موجود غلطیوں کی اصلاح
- رپورٹ کردہ مسائل یا دشواریوں کا حل
- درستی یا فعالیت میں بہتریاں

#### سیکیورٹی
- سیکیورٹی سے متعلق بہتریاں یا اصلاحات
- سیکیورٹی کے بہترین طریقوں کی اپ ڈیٹس
- سیکیورٹی کی کمزوریوں کا حل

### سیمینٹک ورژننگ کے رہنما اصول

#### بڑا ورژن (X.0.0)
- ایسی تبدیلیاں جن کے لیے صارف کو کارروائی کرنا ضروری ہو
- مواد یا تنظیمِ نو میں نمایاں تبدیلیاں
- ایسی تبدیلیاں جو بنیادی طریقۂ کار یا طریقۂ عمل کو بدل دیں

#### معمولی ورژن (X.Y.0)
- نئی خصوصیات یا مواد کا اضافہ
- ایسی بہتریاں جو پچھلے ورژنز کے ساتھ مطابقت برقرار رکھیں
- اضافی مثالیں، ٹولز یا وسائل

#### پیچ ورژن (X.Y.Z)
- بگ فکسز اور اصلاحات
- موجودہ مواد میں معمولی بہتریاں
- وضاحتیں اور چھوٹی بہتریاں

## کمیونٹی کی رائے اور تجاویز

ہم اس تعلیمی وسیلے کو بہتر بنانے کے لیے کمیونٹی کی رائے کی بھرپور حوصلہ افزائی کرتے ہیں:

### رائے کیسے دیں
- **GitHub Issues**: مسائل کی اطلاع دیں یا بہتریاں تجویز کریں (AI سے متعلق مسائل کا خیرمقدم ہے)
- **Discord Discussions**: خیالات کا تبادلہ کریں اور Microsoft Foundry کمیونٹی کے ساتھ بات چیت کریں
- **Pull Requests**: مواد میں براہِ راست بہتریاں شامل کریں، خاص طور پر AI ٹیمپلیٹس اور گائیڈز میں
- **Microsoft Foundry Discord**: AZD + AI پر گفتگو کے لیے #Azure چینل میں حصہ لیں
- **کمیونٹی فورمز**: Azure ڈویلپرز کی وسیع تر گفتگو میں حصہ لیں

### رائے کے زمرے
- **AI مواد کی درستگی**: AI سروس کے انضمام اور تعیناتی کی معلومات میں اصلاحات
- **سیکھنے کا تجربہ**: AI ڈویلپرز کے لیے سیکھنے کے بہتر طریقۂ کار کی تجاویز
- **غائب AI مواد**: اضافی AI ٹیمپلیٹس، نمونوں یا مثالوں کی درخواستیں
- **رسائی پذیری**: سیکھنے کی متنوع ضروریات کے لیے بہتریاں
- **AI ٹول انضمام**: AI ڈویلپمنٹ کے ورک فلو کے بہتر انضمام کی تجاویز
- **پروڈکشن AI پیٹرنز**: انٹرپرائز AI تعیناتی کے پیٹرنز کی درخواستیں

### جواب دینے کا عزم
- **مسئلے پر جواب**: رپورٹ کیے گئے مسائل کے لیے 48 گھنٹوں کے اندر
- **خصوصیات کی درخواستیں**: ایک ہفتے کے اندر جائزہ
- **کمیونٹی کی شراکتیں**: ایک ہفتے کے اندر جائزہ
- **سیکیورٹی کے مسائل**: فوری ترجیح اور تیز رفتار جواب

## دیکھ بھال کا شیڈول

### باقاعدہ اپ ڈیٹس
- **ماہانہ جائزے**: مواد کی درستگی اور لنکس کی توثیق
- **سہ ماہی اپ ڈیٹس**: مواد میں اہم اضافے اور بہتریاں
- **ششماہی جائزے**: جامع تنظیمِ نو اور بہتری
- **سالانہ ریلیزز**: نمایاں بہتریوں کے ساتھ بڑے ورژن کی اپ ڈیٹس

### نگرانی اور کوالٹی اشورنس
- **خودکار ٹیسٹنگ**: کوڈ کی مثالوں اور لنکس کی باقاعدہ توثیق
- **کمیونٹی کی رائے کا انضمام**: صارفین کی تجاویز کو باقاعدگی سے شامل کرنا
- **ٹیکنالوجی اپ ڈیٹس**: Azure کی تازہ ترین سروسز اور azd ریلیزز سے مطابقت
- **رسائی پذیری کے آڈٹس**: شمولیتی ڈیزائن کے اصولوں کے لیے باقاعدہ جائزہ

## ورژن سپورٹ پالیسی

### موجودہ ورژن کی سپورٹ
- **تازہ ترین بڑا ورژن**: باقاعدہ اپ ڈیٹس کے ساتھ مکمل سپورٹ
- **پچھلا بڑا ورژن**: 12 ماہ تک سیکیورٹی اپ ڈیٹس اور اہم اصلاحات
- **پرانے ورژنز**: صرف کمیونٹی سپورٹ، کوئی سرکاری اپ ڈیٹس نہیں

### منتقلی کے لیے رہنمائی
جب بڑے ورژن جاری کیے جاتے ہیں، تو ہم یہ فراہم کرتے ہیں:
- **منتقلی کے لیے گائیڈز**: مرحلہ وار منتقلی کی ہدایات
- **مطابقت سے متعلق نوٹس**: اہم تبدیلیوں کی تفصیلات
- **ٹول سپورٹ**: منتقلی میں مدد کے لیے اسکرپٹس یا یوٹیلیٹیز
- **کمیونٹی سپورٹ**: منتقلی سے متعلق سوالات کے لیے مخصوص فورمز

---

**نیویگیشن**
- **پچھلا سبق**: [مطالعے کی گائیڈ](resources/study-guide.md)
- **اگلا سبق**: [مرکزی README](README.md) پر واپس جائیں

**اپ ڈیٹس سے باخبر رہیں**: نئی ریلیزز اور تعلیمی مواد کی اہم اپ ڈیٹس کے بارے میں اطلاعات کے لیے اس ریپوزٹری کو واچ کریں۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->