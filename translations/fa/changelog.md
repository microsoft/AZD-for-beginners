# تغییرنگار - AZD برای مبتدیان

## مقدمه

این تغییرنگار همهٔ تغییرات، به‌روزرسانی‌ها و بهبودهای مهم مخزن AZD برای مبتدیان را ثبت می‌کند. از اصول نسخه‌بندی معنایی پیروی می‌کنیم و این گزارش را نگه می‌داریم تا کاربران بتوانند تغییرات میان نسخه‌ها را درک کنند.

## اهداف یادگیری

با مرور این تغییرنگار، شما می‌توانید:
- از قابلیت‌ها و محتوای تازه باخبر بمانید
- بهبودهای مستندات موجود را درک کنید
- رفع اشکال‌ها و اصلاحات را برای اطمینان از دقت پیگیری کنید
- روند تکامل مطالب آموزشی را در گذر زمان دنبال کنید

## دستاوردهای یادگیری

پس از مرور مدخل‌های تغییرنگار، می‌توانید:
- محتوا و منابع تازهٔ موجود برای یادگیری را شناسایی کنید
- بفهمید کدام بخش‌ها به‌روزرسانی یا بهبود یافته‌اند
- مسیر یادگیری خود را بر اساس به‌روزترین مطالب برنامه‌ریزی کنید
- برای بهبودهای آینده بازخورد و پیشنهاد ارائه دهید

## تاریخچهٔ نسخه‌ها

### [Unreleased] - 2026-12-10

#### نوسازی و تأیید نمونه‌ها
- نسخهٔ azd ثبت‌شده **1.40.2**, وابستگی‌های برنامه‌های محلی فعلی و تفاوت میان نسخهٔ اصلی فعلی و حداقل نسخهٔ بستهٔ Foundry.
- چهار برنامهٔ محلی را نوسازی کردیم و رفتار مستندشدهٔ آن‌ها با پشتیبانی Azure را تأیید کردیم: CRUD با Flask، درخواست‌های محصول در دروازه/و تله‌متری هم‌بسته، ماندگاری SQL با هویت مدیریت‌شدهٔ صحیح، و گفت‌وگوی بدون گذرواژه همراه با سابقهٔ مکالمه.
- مدل خرده‌فروشی را اصلاح کردیم/نسخه،/مقادیر پیش‌فرض SKU را اصلاح کردیم و یک بررسی‌گر استنتاج مبتنی بر Entra با کنترل‌های حفاظتی برای پاسخ کامل، پاسخ دقیق، شکل embedding، تغییرمسیر و خطاهای خصوصی افزودیم. یازده آزمون رگرسیون خرده‌فروشی بدون اعتبارنامه‌های Azure در CI مستندات اجرا می‌شوند.
- تصویر کامل قابلیت‌های dev-container مربوط به Bookworm را ساختیم و مشکلات قابلیت Docker، نصب اختیاری بسته‌های Node و بسته‌بندی Azure CLI را اصلاح کردیم.
- ده مخزن خارجی را پین کردیم و نتایج هر ۲۰ مؤلفه را مستند کردیم: چهار تصویر، دو# کامپایل API و پنج آزمون ساخت ماژول Java/تکمیل شد؛ نه واحد همچنان مسدود هستند.

#### مستندات و مسیر یادگیری
- پیوند [گزارش اعتبارسنجی نمونه](examples/VALIDATION.md) را از نقاط ورودی دوره و فصل افزودیم و بررسی‌های تاریخی فصل را از آزمون‌های تازه‌اجراشدهٔ نمونه جدا نگه داشتیم.
- به‌روزرسانی شد [راهنمای مطالعه](resources/study-guide.md) و راهنمای شروع سریع مبتدیان تا به‌جای الگوهای بایگانی‌شدهٔ todo از نمونهٔ Flask نگه‌داری‌شده استفاده کنند.
- برنامه‌های محلی قابل‌اجرا، جای‌نگهدارهای خرده‌فروشی، ساخت کد منبع خارجی، استنتاج مدل و کارهای آمادگی برای تولید را از یکدیگر متمایز کردیم.
- پنج برنامهٔ استقرار خارجی جداگانه، ورودی‌های صرفاً مصنوعی، احراز هویت بدون گذرواژه و مسئولیت صریح پاک‌سازی را مستند کردیم.

#### محدودیت‌ها و حریم خصوصی
- تأمین کامل منابع خرده‌فروشی در چند منطقه همچنان به‌دلیل ظرفیت سرویس و محدودیت تأمین منابع سمت سرویس مسدود است. استنتاج موفق/embedding موجودی، کارکرد کامل برنامهٔ خرده‌فروشی را تأیید نمی‌کند.
- فرایند پیش‌فرض پس از ایجاد dev-container با خطاهای TLS در PyPI عمومی روبه‌رو شد؛ مسیر صریح آینهٔ تأییدشده با گواهی موفق بود. زمان اجرای ممتاز Docker-in-Docker و راه‌اندازی تعاملی Codespaces آزمایش نشدند.
- بررسی‌های ساخت خارجی از کد منبع عمومی و پاک استفاده کردند و مسیرهای جایگزین انتقال بسته به‌صراحت مشخص شدند؛ از استقرارهای ابری خارجی، داده‌های خصوصی، کلیدهای API ذخیره‌شده یا گذرواژه‌ها استفاده نشد.
- سوابق عمومی شناسه‌های خصوصی حساب و منابع،/مقادیر نقاط پایانی، خروجی‌های محیط، توکن‌ها، خروجی مدل و بردارها را حذف می‌کنند. ارجاعات بایگانی‌شده و مدخل‌های قدیمی‌تر تغییرنگار تاریخی هستند، نه توصیه‌های استقرار فعلی.
- پاک‌سازی خرده‌فروشی که جداگانه تأیید شده بود تکمیل شد و نبود گروه منابع نیز صریحاً تأیید شد. گروه Foundry اختصاصی گفت‌وگو همچنان موجود و حفظ شده است؛ گروه‌های موقت اصلی و گروه جایگزین استفاده‌نشده وجود ندارند. هیچ درخواست حذف دوباره ثبت نشد و هیچ منبع نامرتبطی حذف یا پاک‌سازی نرم‌حذف نشد.

### [v3.25.0] - 2026-11-09

#### افزونهٔ Microsoft Foundry نسخهٔ 1.0 اکنون به‌طور عمومی در دسترس است

بستهٔ `microsoft.foundry` 1.0 اکنون **منتشر شده و به‌طور عمومی در دسترس است**, همان‌طور که در [۵ نوامبر ۲۰۲۶](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)اعلام شد. اکنون دوره روند منتشرشدهٔ GA را آموزش می‌دهد، نه نسخه‌ای را که قرار است در آینده منتشر شود. کار را با AZD آغاز کنید **نسخهٔ 1.37.0 یا جدیدتر** و `azd ext install microsoft.foundry`.

#### در این به‌روزرسانی دوره در دسترس است
- راهنمای انگلیسی، بستهٔ GA را مسیر نصب پیش‌فرض قرار می‌دهد و هفت افزونهٔ اصلی با نسخه‌بندی مستقل آن را توضیح می‌دهد.
- یک [راهنمای گام‌به‌گام عامل میزبانی‌شده](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) نمونهٔ بالادستی Python Agent Framework Responses API، نسخهٔ فعلی uv، Python 3.13 یا جدیدتر، انتخاب پروژهٔ/موجود یا تازه، استفادهٔ دوباره از مدل و بازبینی `azure.yaml`.
- گردش‌کار محلی تا ابری، آزمون Agent Inspector، هزینه‌های فراخوانی مدل با پشتیبانی Azure، ساخت کد از راه دور، فراخوانی مستقرشده، ردگیری ابری، پیش‌نمایش استقرار، گزارش‌ها و عیب‌یابی را پوشش می‌دهد.
- راهنمای جداگانهٔ ارزیابی، تولید و بازبینی مجموعه‌داده‌ها را پوشش می‌دهد/و معیارها، پیکربندی ارزیابی نام‌گذاری‌شده، ثبت دارایی‌ها و بررسی نتایج را توضیح می‌دهد. دستورالعمل‌های قدیمی‌تر بهینه‌سازی ارزیابی/تاریخچهٔ مهاجرت هستند، نه مبنای نسخهٔ فعلی.
- راهنمای CI/و CD مربوط به Foundry شامل نصب افزونه روی اجراکننده، استقرار احراز هویت‌شده، دسترسی به دارایی‌های ارزیابی/و یک دروازهٔ کیفیت صریح است.
- راهنمای پاک‌سازی، پروژه‌های Foundry تازه‌ساخته‌شده و استفادهٔ دوباره از پروژه‌ها را از هم متمایز می‌کند. کارگاه به تمرین جداگانهٔ GA پیوند می‌دهد، بی‌آنکه آزمون‌های ویژهٔ نمونهٔ خود را جایگزین کند.
- پیمایش دوره، اهداف یادگیری، پیش‌نیازهای راه‌اندازی، برگهٔ تقلب، پرسش‌های متداول و راهنمای مطالعه با روند GA هماهنگ شده‌اند. ترجمه‌های تولیدشده به‌صورت دستی ویرایش نمی‌شوند.

#### دامنهٔ بازبینی
- بر اساس اعلام GA، راهنمای پیوندشدهٔ Microsoft Learn و پیکربندی نمونهٔ بالادستی. هیچ تأمین زندهٔ منبع در Azure، استقرار، فراخوانی مدل یا ارزیابی انجام نشد.
- GA بودن بسته به معنای GA بودن همهٔ قابلیت‌های اختیاری، افزونه‌های مستقل یا SDKها نیست و نمونه‌ها را نیز برای استفاده در محیط تولید تأیید نمی‌کند.

### [v3.24.0]- 2026-11-04

#### اصلاح شد
- پیمایش دورهٔ انگلیسی، مسیرهای صفحه‌های جابه‌جاشده، لنگرهای مفقود و ارجاعات خارجی منسوخ را اصلاح کردیم؛ از جمله پیوند فصل ۲ به راهنمای هوش مصنوعی تولیدی.
- راهنمای فعلی را با نسخهٔ منتشرشدهٔ AZD 1.37.2، agents 1.0.0-beta.23 و evaluations 1.0.0-beta.2 بازبینی کردیم. مهاجرت جداگانهٔ پیکربندی `azd ai eval` گردش‌کار و بهینه‌سازی را مستند کردیم.
- پرچم‌های CLI پشتیبانی‌نشده، مرزهای احراز هویت، راهنمای محرمانه‌های محیطی به‌صورت متن ساده،/به‌روزرسانی‌های زیرساخت، پیکربندی مدل و نمونه‌های بازیابی مخرب را اصلاح کردیم.
- کارگاه را با نمونهٔ فعلی AI Agents تازه‌سازی کردیم؛ از جمله هوک‌های واقعی، ورودی‌های پیکربندی، آزمون‌های ارزیابی، نقاط ورود تیم قرمز و مشاهده‌پذیری.
- ادعاهای مربوط به پیاده‌سازی نمونه را اصلاح و مشکلات پیکربندی برنامه و/زیرساخت/مرتبط با آن را برطرف کردیم. مطالب معماری خرده‌فروشی صریحاً از یک برنامهٔ کامل و کاربردی متمایز شده‌اند.
- ماتریس زبان CodeQL را بازیابی کردیم، Node.js 24 پشتیبانی‌شده را برای dev container برگزیدیم و کاری کردیم اعتبارسنج‌های راه‌اندازی، فرمان‌های نسخهٔ ناموفق را گزارش کنند.

#### افزودیم
- یک بررسی‌گر لنگر پیوند آفلاین و مختص انگلیسی،/آزمون‌های رگرسیون و گردش‌کار مستندات که کارگاه را نیز در حالت سخت‌گیرانه می‌سازد. ترجمه‌های تولیدشده و تصاویر ترجمه‌شده مستثنا هستند.

#### دامنهٔ اعتبارسنجی
- بررسی کد منبع، نحو، پیکربندی، رفتار محلی و پیوندهای شبکه‌ای، قابلیت استقرار زنده در Azure، سهمیه، RBAC، دسترس‌پذیری منطقه‌ای مدل، صورتحساب، انطباق امنیتی یا آمادگی برای تولید را اثبات نمی‌کند.
- مدخل‌های قدیمی‌تر در ادامه سوابق تاریخی هستند، نه دستورالعمل‌های فعلی فرمان یا انتشار.

### [v3.23.0] - 2026-07-13

#### تازه‌سازی AZD 1.27.1: به‌روزرسانی اعتبار نسخه
**این نسخه دوره را دوباره با `azd` `1.27.1` (آخرین نسخهٔ پایدار ژوئیهٔ ۲۰۲۶) و افزونهٔ فعلی پیش‌نمایش عامل هوش مصنوعی `azure.ai.agents` `1.0.0-beta.5`اعتبارسنجی می‌کند و پس از انتشار نسخه‌های 1.26.0، 1.27.0 و 1.27.1 همهٔ نشان‌های «اعتبارسنجی‌شده بر اساس» را به‌روز می‌کند.**

#### تغییرات
- **✅ مبنای اعتبارسنجی به‌روزرسانی شد** از `azd 1.25.6` (ژوئن ۲۰۲۶) به `azd 1.27.1` (ژوئیهٔ ۲۰۲۶) در README ریشه، READMEهای همهٔ فصل‌ها، درس dev-container فصل ۱ (از جمله نمونه‌های نسخهٔ پین‌شده)، درس الگوهای سفارشی فصل ۴، درس چندعاملی فصل ۵ و مستندات کارگاه
- **🤖 مبنای فصل ۲ تازه‌سازی شد** از `azd 1.23.12` (مارس ۲۰۲۶) به `azd 1.27.1` در سراسر `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`، و `microsoft-foundry-integration.md`تاریخ یادداشت‌های اعتبارسنجی به 2026-07-13 به‌روزرسانی شد
- **🧩 نسخهٔ افزونهٔ عامل هوش مصنوعی ارتقا یافت** از `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` به نسخهٔ فعلی `1.0.0-beta.5` در README فصل ۲ و `agents.md`
- **🧪 نمونهٔ اعتبارسنجی کارگاه** (`azd version` خروجی) به‌روزرسانی‌شده به `1.27.1`

#### یادداشت‌هایی دربارهٔ نسخه‌های مرتبط azd (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** پشتیبانی Go برای Azure Functions در Flex Consumption، `azd config sub-filter` فیلترهای اشتراک در سطح هر مستأجر و بسته‌های افزونهٔ مستقل (`azd x pack --bundle`)، و `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** مدل‌سازی مستقیم پروژه‌های Azure AI Foundry/و عامل‌ها در `azure.yaml` (آغاز به کار بدون Bicep/و بدون Terraform)، پشتیبانی از استقرار کانتینر برای App Service (`host: appservice` + `language: docker`)، فرمان‌های مستقیم `-s/--source` برای `azd extension` و `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` پرچم برای `azd extension install`، حذف مدل‌های منسوخ از فهرست/پرس‌وجوهای سهمیه به‌طور پیش‌فرض و چندین رفع اشکال

#### فایل‌های به‌روزرسانی‌شده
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

#### پر کردن شکاف‌های مبتدیان #۲: نگارش الگو، Dev Containers، Pulumi، Azure DevOps، اصول سرویس و موارد دیگر
**این نسخه شکاف‌های میانی باقی‌مانده‌ای را که تحلیل پوشش azd آشکار کرد برطرف می‌کند: چگونگی نگارش و انتشار الگوی خودتان، محیط‌های dev-container/و Codespaces تکرارپذیر، فراهم‌کنندهٔ زیرساخت Pulumi، راهنمای CI/و CD در Azure DevOps، احراز هویت با اصول سرویس، راهنمای انتخاب میزبان، (AKS/و Spring Apps،), `azd restore`/`azd package` توضیحات مدیریت خطای هوک‌ها و شیوه‌های محیط/اشتراکی تیمی.**

#### افزوده‌شده
- **🧱 درس جدید فصل ۴** `docs/chapter-04-infrastructure/custom-templates.md` — نگارش الگوی azd خودتان: ساختار الزامی، (`azure.yaml`, `infra/`, `src/`)فیلد `metadata.template` پارامتری‌سازی زیرساخت با توکن `uniqueString()` منبع و برچسب `azd-env-name` ، آزمایش محلی با `azd init --template <local-path>`، انتشار در GitHub و ارسال به گالری Awesome AZD
- **📦 درس جدید فصل ۱** `docs/chapter-01-foundation/dev-containers.md` — محیط‌های azd تکرارپذیر با Dev Containers و GitHub Codespaces: یک `.devcontainer/devcontainer.json` حداقلی با استفاده از قابلیت رسمی `ghcr.io/azure/azure-dev/azd` ، قابلیت‌های ویژهٔ زبان، `docker-in-docker` برای میزبان‌های کانتینری و `azd auth login --use-device-code` برای ورود از راه دور
- **🧩 Pulumi با azd** بخش در `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`، چیدمان پوشه‌های Pulumi، نگاشت پشته‌ها به محیط‌های azd و خروجی‌های الزامی/برچسب‌گذاری و همان گردش‌کار `azd up` / `azd down` یکسان
- **🎯 راهنمای انتخاب میزبان** در `docs/chapter-04-infrastructure/provisioning.md` — مقایسه‌ای مناسب برای مبتدیان از `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`و `springapp`، همراه با راهنمای زمان انتخاب AKS یا Azure Spring Apps
- **🛠️ راهنمای CI در Azure DevOps/و CD** در `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`، اتصال سرویس با فدراسیون هویت بارکاری (OIDC)، تولیدشدهٔ `azure-dev.yml`و راه‌اندازی گروه متغیرها
- **🔑 اصول سرویس (الگوی ۴)** افزوده‌شده به `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`، `azd auth login` با رمز مشترک مشتری در برابر اعتبارنامه‌های فدرال/OIDC، موارد استفاده و نگه‌داری امن اعتبارنامه‌ها
- **🪝 مدیریت خطای هوک** زیربخش در `docs/chapter-04-infrastructure/deployment-guide.md` — کدهای خروج و `set -e`, `continueOnError`، آزمایش مستقل هوک‌ها با `azd hooks run`، پوسته‌های مختص سیستم‌عامل و `--debug`
- **👥 تیم / محیط‌های اشتراکی** بخش در `docs/chapter-03-configuration/configuration.md` — محتوای `.azure/`، مواردی که باید در gitignore قرار گیرند، محیط‌های جداگانهٔ هر توسعه‌دهنده، `azd env list`/`select`و ارائهٔ مقادیر محیطی در CI/و CD
- **🧰 `azd restore` و گسترش `azd package`** توضیحات در `resources/cheat-sheet.md` — بازیابی وابستگی‌ها و ساخت یک خروجی قابل‌استقرار، بدون استقرار

#### تغییرات
- **🧭 جدول درس‌های فصل ۴** به‌روزرسانی شد تا درس جدید «ساخت قالب دلخواه خودتان» را شامل شود (درس ۳)
- **🧭 جدول درس‌های فصل ۱** به‌روزرسانی شد تا درس جدید «کانتینرهای توسعه و Codespaces» را شامل شود (درس ۵)؛ پانوشت‌های پیمایش بین `bring-your-own-app.md` و `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### پرکردن شکاف‌های مقدماتی: درس عملی چندعاملی، «استفاده از برنامه خودتان»، Terraform و راهنمای CI/CD
**این نسخه با افزودن دو درس عملی جدید، بزرگ‌ترین شکاف‌های یک راهنمای کامل برای مبتدیان را برطرف می‌کند (راهنمای عملی چندعاملیِ قابل‌استقرار و افزودن azd به یک برنامه موجود)، مقدمه‌ای مناسب برای مبتدیان درباره هوک‌ها، بخشی درباره Terraform با azd، راهنمای گام‌به‌گام خط لوله GitHub Actions، توضیحی درباره افزونه‌های پیش‌نمایش جدید و فهرست بررسی صریح برای تأیید استقرار.**

#### افزوده‌شده
- **🤝 درس جدید فصل ۵** `docs/chapter-05-multi-agent/multi-agent-basics.md` — راهنمای کاملاً عملی و قابل‌استقرار با دو عامل (هماهنگ‌کننده + متخصصان) با استفاده از یک قالب واقعی (`contoso-creative-writer`)، شامل زمان استفاده از چندعامل، `azd up` گردش‌کار، درک منابع مستقرشده، ردیابی بین عامل‌ها، سفارشی‌سازی و پاک‌سازی
- **📦 درس جدید فصل ۱** `docs/chapter-01-foundation/bring-your-own-app.md` — چگونگی افزودن azd به یک پروژه موجود با گزینه `azd init` («استفاده از کد در پوشه فعلی»)، درک `azure.yaml` و `infra/`, `azd infra generate`، تشخیص میزبان و استقرار با `azd up`
- **🌐 Terraform با azd** بخش اضافه‌شده به `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` پیکربندی، `.tf` ساختار پوشه، `AZURE_*` خروجی‌های الزامی و `azd-env-name` برچسب‌گذاری، و همان `azd up` / `azd down` گردش‌کار (شکافِ ادعای پشتیبانی از Terraform، در حالی که فقط Bicep نمایش داده شده بود، را برطرف می‌کند)
- **⚙️ راهنمای گام‌به‌گام GitHub Actions** در `docs/chapter-08-production/production-ai-practices.md` — از مخزن GitHub تا استقرارهای خودکار: `azd pipeline config`، اعتبارنامه‌های فدرال OIDC (بدون اسرار ذخیره‌شده)، فایل تولیدشده `azure-dev.yml`و راهنمای اسرار در برابر متغیرها
- **🪝 مقدمه‌ای برای مبتدیان با عنوان «تازه با هوک‌ها آشنا شده‌اید؟»** در `docs/chapter-04-infrastructure/deployment-guide.md` — هوک چیست، جدولی از مراحل هوک، نخستین هوک ساده و اجرای دستی هوک‌ها با `azd hooks run`
- **✅ "فهرست بررسی «تأیید استقرار شما»** به مرحلهٔ ۵ از `docs/chapter-01-foundation/first-project.md` اضافه شد — آزمون دود، بررسی نقطه پایانی سلامت و معیارهای صریح موفقیت
- **🧩 توضیحی درباره افزونه‌های پیش‌نمایش جدید** `azure.ai.skills` و `azure.ai.connections` (اینکه چه هستند و چه زمانی باید از آن‌ها استفاده کرد) در `docs/chapter-08-production/production-ai-practices.md`

#### تغییرات
- **🧭 جدول درس‌های فصل ۵** اصلاح شد: `multi-agent-basics.md` اکنون درس ۱ است (تنها درس کاملاً عملی)، با توضیح صادقانه اینکه درس ۲ در فصل ۶ قرار دارد و سناریوی Retail یک طرح معماری است، نه قالبی با استقرار یک‌فرمانی
- **🧭 جدول درس‌های فصل ۱** اکنون درس جدید «استفاده از برنامه خودتان» را هم شامل می‌شود (درس ۴)
- **🔗 پانوشت‌های پیمایش** به‌روزرسانی شدند: `first-project.md` اکنون به `bring-your-own-app.md`

#### رفع‌شده
- **🧱 شکاف Terraform که پشتیبانی از آن ادعا شده بود اما نمایش داده نشده بود، برطرف شد** — دوره پیش‌تر به پشتیبانی از Terraform اشاره می‌کرد، بی‌آنکه آن را نمایش دهد
- **🔀 پیوندهای متقاطع گمراه‌کننده فصل ۵ اصلاح شدند** چون چنین القا می‌کردند که پیاده‌سازی کامل چندعاملی وجود دارد، در حالی که فقط یک طرح معماری ارائه شده بود

#### فایل‌های به‌روزشده
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(جدید)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(جدید)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### به‌روزرسانی AZD 1.25.6، فرمان‌های کامل چرخهٔ عمر عامل و تغییر نام تجاری Aspire
**این نسخه، دوره را با `azd` `1.25.6` (ژوئن ۲۰۲۶) و `azure.ai.agents` `0.1.40-preview` افزونه بازبینی می‌کند و راهنمایی هوش مصنوعی را از «ساخت اسکلت یک عامل» به چرخهٔ عمر کامل عامل گسترش می‌دهد (آزمایش → ارزیابی → بهینه‌سازی → بررسی → حذف)جدید را معرفی می‌کند `azure.ai.skills` و `azure.ai.connections` افزونه‌های پیش‌نمایش را معرفی می‌کند و به تغییر نام محصول از «.NET Aspire» به «Aspire» اشاره می‌کند.**

#### افزوده‌شده
- **🔁 پوشش کامل چرخهٔ عمر عامل** برای مبتدیان و مهندسان هوش مصنوعی در سراسر مستندات:
  - `docs/chapter-01-foundation/azd-basics.md` — جدول چرخهٔ عمر (ساخت اسکلت → آزمایش → اندازه‌گیری → بهبود → بررسی → پاک‌سازی) به بخش افزونه‌ها و فرمان‌های هوش مصنوعی اضافه شد
  - `docs/chapter-08-production/production-ai-practices.md` — بخش جدید «مدیریت چرخهٔ عمر عامل» که شامل `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`و `delete --force`
  - `resources/cheat-sheet.md` — فرمان‌های عامل هوش مصنوعی گسترش یافتند و شامل `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`و `delete --force`
- **🧩 افزونه‌های پیش‌نمایش جدید** مستند شدند: `azure.ai.skills` (مهارت‌های عاملِ قابل‌استفادهٔ مجدد) و `azure.ai.connections` (اتصال‌های Foundry) به جدول افزونه‌ها و برگهٔ تقلب اضافه شدند
- **⏱️ راهنمای زمان پاسخ** — `azd ai agent invoke` مثال‌ها اکنون اشاره می‌کنند که زمان تأخیر کل و زمان تا نخستین بایت را چاپ می‌کند
- **📌 بنر نسخه** در README ریشه که به یادگیرندگان اشاره می‌کند `azd version` و `azd upgrade`

#### تغییرات
- **✅ مبنای اعتبارسنجی به‌روزرسانی شد** از `azd 1.23.12` (مارس ۲۰۲۶) به `azd 1.25.6` (ژوئن ۲۰۲۶) در سراسر READMEهای فصل‌ها و مستندات کارگاه
- **🤖 یادداشت افزونه فصل ۲** به‌روزرسانی شد از `azure.ai.agents` `0.1.18-preview` به `0.1.40-preview`
- **🧪 مثال اعتبارسنجی کارگاه** (`azd version` خروجی) به‌روزرسانی شد تا `1.25.6`
- **🧭 README «امروز چه چیزهای تازه‌ای در azd وجود دارد»"** به‌روزرسانی شد تا چرخهٔ عمر سرتاسری عامل، افزونه‌های جدید هوش مصنوعی و اصلاحات اخیر برای بهبود تجربهٔ کاربری را برجسته کند (`azd init` بی‌اثری تکرار اجرا، `azd auth login` پاک‌سازی توکن‌های منقضی، `azd tool` پرسش هنگام اجرای نخست)
- **📖 فصل ۲، agents.md (گزینهٔ ۴)** اکنون یادگیرندگان را به فرمان‌های چرخهٔ عمر پس از استقرار راهنمایی می‌کند، نه اینکه آموزش را در `azd up`

#### رفع‌شده
- **🏷️ نام‌گذاری محصول** — یادداشتی دربارهٔ تغییر نام تجاری Aspire اضافه شد («.NET Aspire» اکنون فقط «Aspire» نام دارد)؛ پشتیبانی azd از Aspire بدون تغییر است
- **🔎 اعتبارسنجی زندهٔ انتشار** بر اساس فید انتشار Azure Developer CLI تأیید شد: CLI پایدار `1.25.6` (2026-06-12) و `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### فایل‌های به‌روزشده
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

#### شفاف‌سازی آشنایی مبتدیان، اعتبارسنجی راه‌اندازی و پاک‌سازی نهایی فرمان‌های AZD
**این نسخه در ادامهٔ دور اعتبارسنجی AZD 1.23، مستندات را با تمرکز بر مبتدیان بازبینی می‌کند: راهنمای احراز هویت با اولویت AZD را روشن‌تر می‌کند، اسکریپت‌های اعتبارسنجی راه‌اندازی محلی می‌افزاید، فرمان‌های کلیدی را با CLI زندهٔ AZD بررسی می‌کند و آخرین ارجاع‌های منسوخ فرمان در منبع انگلیسی را که خارج از تغییرات نسخه بودند حذف می‌کند.**

#### افزوده‌شده
- **🧪 اسکریپت‌های اعتبارسنجی راه‌اندازی برای مبتدیان** با `validate-setup.ps1` و `validate-setup.sh` تا یادگیرندگان بتوانند پیش از شروع فصل ۱، وجود ابزارهای لازم را تأیید کنند
- **✅ مراحل اعتبارسنجی راه‌اندازی در آغاز** در README ریشه و README فصل ۱ تا پیش‌نیازهای ازدست‌رفته پیش از `azd up`

#### تغییرات
- **🔐 راهنمای احراز هویت برای مبتدیان** اکنون به‌طور یکپارچه `azd auth login` را به‌عنوان مسیر اصلی گردش‌کارهای AZD در نظر می‌گیرد و `az login` را اختیاری معرفی می‌کند، مگر اینکه مستقیماً از فرمان‌های Azure CLI استفاده شود
- **📚 روند آشنایی فصل ۱** اکنون یادگیرندگان را به اعتبارسنجی راه‌اندازی محلی پیش از نصب، احراز هویت و نخستین مراحل استقرار راهنمایی می‌کند
- **🛠️ پیام‌های اعتبارسنج** اکنون الزامات مسدودکننده را برای مسیر مبتدیِ صرفاً AZD، به‌روشنی از هشدارهای اختیاری Azure CLI جدا می‌کند
- **📖 مستندات پیکربندی، عیب‌یابی و مثال‌ها** اکنون احراز هویت الزامی AZD و ورود اختیاری به Azure CLI را از هم متمایز می‌کنند؛ پیش‌تر هر دو بدون توضیح زمینه ارائه می‌شدند

#### رفع‌شده
- **📋 ارجاع‌های باقی‌مانده به فرمان‌های منبع انگلیسی** به‌روزرسانی شدند تا با شکل‌های کنونی AZD مطابقت داشته باشند، از جمله `azd config show` در برگهٔ تقلب و `azd monitor --overview` در جایی که منظور راهنمای مرور کلی Azure Portal بود
- **🧭 ادعاهای مربوط به مبتدیان در فصل ۱** ملایم‌تر شدند تا از وعدهٔ بیش‌ازحد دربارهٔ تضمین عملکرد بدون خطا یا بازگشت به عقب در همهٔ قالب‌ها و منابع Azure جلوگیری شود
- **🔎 اعتبارسنجی زندهٔ CLI** پشتیبانی کنونی از `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`و `azd down --force --purge`

#### فایل‌های به‌روزشده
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

#### اعتبارسنجی AZD 1.23.12، گسترش محیط کارگاه و به‌روزرسانی مدل هوش مصنوعی
**این نسخه با `azd` `1.23.12`یک دور اعتبارسنجی مستندات انجام می‌دهد، مثال‌های منسوخ فرمان‌های AZD را به‌روزرسانی می‌کند، راهنمای مدل‌های هوش مصنوعی را با پیش‌فرض‌های کنونی تازه می‌کند و دستورالعمل‌های کارگاه را فراتر از GitHub Codespaces گسترش می‌دهد تا از کانتینرهای توسعه و کلون‌های محلی نیز پشتیبانی کند.**

#### افزوده‌شده
- **✅ یادداشت‌های اعتبارسنجی در فصل‌های اصلی و مستندات کارگاه** تا مبنای AZD آزمایش‌شده برای یادگیرندگانِ استفاده‌کننده از نسخه‌های جدیدتر یا قدیمی‌تر CLI روشن باشد
- **⏱️ راهنمای مهلت زمانی استقرار** برای استقرار برنامه‌های هوش مصنوعیِ زمان‌بر با استفاده از `azd deploy --timeout 1800`
- **🔎 مراحل بررسی افزونه** با `azd extension show azure.ai.agents` در مستندات گردش‌کار هوش مصنوعی
- **🌐 راهنمای گسترده‌تر محیط کارگاه** که GitHub Codespaces، کانتینرهای توسعه و کلون‌های محلی با MkDocs را پوشش می‌دهد

#### تغییرات
- **📚 READMEهای مقدمهٔ فصل‌ها** اکنون به‌طور یکپارچه اعتبارسنجی بر اساس `azd 1.23.12` را در بخش‌های مبانی، پیکربندی، زیرساخت، چندعاملی، پیش از استقرار، عیب‌یابی و تولید ذکر می‌کنند
- **🛠️ ارجاع‌های فرمان AZD** در سراسر مستندات به شکل‌های کنونی به‌روزرسانی شدند:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` یا `azd env get-value(s)` بسته به زمینه
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` در جایی که منظور مرور کلی Application Insights بود
- **🧪 مثال‌های تأمین منابع برای پیش‌نمایش** ساده‌سازی شدند تا از کاربردهای پشتیبانی‌شدهٔ کنونی مانند `azd provision --preview` و `azd provision --preview -e production`
- **🧭 روند کارگاه** به‌روزرسانی شد تا یادگیرندگان بتوانند آزمایشگاه‌ها را در Codespaces، یک کانتینر توسعه یا یک کلون محلی به پایان برسانند، نه اینکه فرض شود فقط Codespaces قابل استفاده است
- **🔐 راهنمای احراز هویت** اکنون `azd auth login` را برای گردش‌کارهای AZD ترجیح می‌دهد و `az login` را در صورت استفادهٔ مستقیم از فرمان‌های Azure CLI اختیاری می‌داند

#### رفع‌شده
- **🪟 فرمان‌های نصب ویندوز** با شکل کنونی `winget` حروف بزرگ‌وکوچک نام بسته در راهنمای نصب یکسان‌سازی شدند
- **🐧 راهنمای نصب لینوکس** اصلاح شد تا از دستورالعمل‌های پشتیبانی‌نشدهٔ ویژهٔ توزیع‌ها برای `azd` مدیر بسته جلوگیری کند و در صورت لزوم به‌جای آن به دارایی‌های انتشار ارجاع دهد
- **📦 نمونه‌های مدل هوش مصنوعی** از پیش‌فرض‌های قدیمی‌تر مانند `gpt-35-turbo` و `text-embedding-ada-002` به نمونه‌های فعلی مانند `gpt-4.1-mini`, `gpt-4.1`، و `text-embedding-3-large`
- **📋 قطعه‌کدهای استقرار و عیب‌یابی** اصلاح شدند تا در گزارش‌ها، اسکریپت‌ها و مراحل عیب‌یابی از فرمان‌های فعلی محیط و وضعیت استفاده کنند
- **⚙راهنمای GitHub Actions** از `Azure/setup-azd@v1.0.0` به‌روزرسانی شد و از `Azure/setup-azd@v2`
- **🤖 راهنمای رضایت/Copilot** از `azd mcp consent` به‌روزرسانی شد و به `azd copilot consent list`

#### بهبود
- **🧠 راهنمای فصل هوش مصنوعی** اکنون رفتار وابسته به پیش‌نمایشِ `azd ai` ، ورود مخصوص هر مستأجر، استفادهٔ فعلی از افزونه‌ها و توصیه‌های به‌روز استقرار مدل را بهتر توضیح می‌دهد
- **🧪 دستورالعمل‌های کارگاه** اکنون از نمونه‌های نسخه‌ای واقع‌گرایانه‌تر و زبانی شفاف‌تر برای راه‌اندازی محیط در آزمایشگاه‌های عملی استفاده می‌کنند
- **📈 مستندات تولید و عیب‌یابی** اکنون با نمونه‌های فعلی پایش، مدل جایگزین و ردهٔ هزینه هماهنگ‌تر هستند

#### فایل‌های به‌روزشده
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

#### فرمان‌های AZD AI CLI، اعتبارسنجی محتوا و گسترش قالب‌ها
**این نسخه موارد زیر را اضافه می‌کند: `azd ai`, `azd extension`، و `azd mcp` پوشش فرمان‌ها در همهٔ فصل‌های مرتبط با هوش مصنوعی، پیوندهای خراب و کد منسوخ‌شده در agents.md را اصلاح می‌کند، برگهٔ تقلب را به‌روز می‌کند و بخش Example Templates را با توضیحات اعتبارسنجی‌شده و قالب‌های جدید Azure AI AZD بازنگری می‌کند.**

#### افزوده شد
- **🤖 پوشش AZD AI CLI** در ۷ فایل (که پیش‌تر فقط در فصل ۸ بود):
  - `docs/chapter-01-foundation/azd-basics.md` — بخش جدید «افزونه‌ها و فرمان‌های هوش مصنوعی» که معرفی می‌کند `azd extension`, `azd ai agent init`، و `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — گزینهٔ ۴: `azd ai agent init` همراه با جدول مقایسه (رویکرد قالب در برابر مانیفست)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — زیربخش‌های «افزونه‌های AZD برای Foundry» و «استقرار عامل‌محور»
  - `docs/chapter-05-multi-agent/README.md` — شروع سریع اکنون هر دو مسیر استقرار مبتنی بر قالب و مانیفست را نشان می‌دهد
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — بخش استقرار اکنون شامل گزینهٔ `azd ai agent init` است
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — زیربخش «فرمان‌های افزونهٔ AZD AI برای عیب‌یابی»
  - `resources/cheat-sheet.md` — بخش جدید «فرمان‌های هوش مصنوعی و افزونه‌ها» با `azd extension`, `azd ai agent init`, `azd mcp`، و `azd infra generate`
- **📦 قالب‌های نمونهٔ جدید AZD AI** در `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — چت RAG مبتنی بر ‎.NET با Blazor WebAssembly، Semantic Kernel و پشتیبانی از چت صوتی
  - **azure-search-openai-demo-java** — چت RAG جاوا با استفاده از Langchain4J و ACA/گزینه‌های استقرار AKS
  - **contoso-creative-writer** — برنامهٔ نویسندگی خلاق چندعاملی با استفاده از Azure AI Agent Service، Bing Grounding و Prompty
  - **serverless-chat-langchainjs** — RAG بدون سرور با استفاده از Azure Functions + LangChain.js + Cosmos DB و پشتیبانی از توسعهٔ محلی با Ollama
  - **chat-with-your-data-solution-accelerator** — شتاب‌دهندهٔ سازمانی RAG با درگاه مدیریت، یکپارچه‌سازی Teams و PostgreSQL/گزینه‌های Cosmos DB
  - **azure-ai-travel-agents** — برنامهٔ مرجع ارکستراسیون چندعاملی MCP با سرورهایی در .NET، Python، Java و TypeScript
  - **azd-ai-starter** — قالب آغازین Bicep حداقلی برای زیرساخت Azure AI
  - **🔗 پیوند به گالری Awesome AZD AI** — ارجاع به [گالری awesome-azd AI](https://azure.github.io/awesome-azd/?tags=ai) (بیش از ۸۰ قالب)

#### اصلاح شد
- **🔗 ناوبری agents.md**: پیوندهای قبلی و/بعدی اکنون با ترتیب درس‌های فصل ۲ در README مطابقت دارند (یکپارچه‌سازی Microsoft Foundry → عامل‌ها → استقرار مدل هوش مصنوعی)
- **🔗 پیوندهای خراب agents.md**: `production-ai-practices.md` به `../chapter-08-production/production-ai-practices.md` (۳ مورد)
- **📦 کد منسوخ‌شدهٔ agents.md**: جایگزین شد `opencensus` با `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 API نامعتبر agents.md**: منتقل شد `max_tokens` از `create_agent()` به `create_run()` به‌عنوان `max_completion_tokens`
- **🔢 شمارش توکن در agents.md**: جایگزین شد: برآورد تقریبی `len//4` با `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: سرویس‌ها از «Cognitive Search + App Service» به «Azure AI Search + Azure Container Apps» اصلاح شدند (میزبان پیش‌فرض در اکتبر ۲۰۲۴ تغییر کرد)
- **contoso-chat**: توضیحات برای اشاره به Azure AI Foundry + Prompty به‌روزرسانی شد تا با عنوان و پشتهٔ فناوری واقعی مخزن مطابقت داشته باشد

#### حذف شد
- **ai-document-processing**: ارجاع به قالب غیرفعال حذف شد (مخزن به‌عنوان قالب AZD به‌صورت عمومی در دسترس نیست)

#### بهبود یافت
- **📝 تمرین‌های agents.md**: تمرین ۱ اکنون خروجی مورد انتظار و مرحلهٔ `azd monitor` را نشان می‌دهد؛ تمرین ۲ شامل کد کامل ثبت‌نام است؛ تمرین ۳ راهنمای مبهم را با فرمان‌های مشخص `FunctionTool` جایگزین می‌کند `prepdocs.py` فرمان‌ها
- **📚 منابع agents.md**: پیوندهای مستندات به مستندات و شروع سریع فعلی Azure AI Agent Service به‌روزرسانی شدند
- **📋 جدول مراحل بعدی agents.md**: پیوند آزمایشگاه کارگاه هوش مصنوعی برای پوشش کامل فصل افزوده شد

#### فایل‌های به‌روزشده
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### بهبود ناوبری دوره
**این نسخه ناوبری فصل‌ها در README.md را با قالب جدولی بهبودیافته ارتقا می‌دهد.**

#### تغییر کرد
- **جدول نقشهٔ دوره**: با پیوندهای مستقیم درس‌ها، برآورد مدت‌زمان و رتبه‌بندی پیچیدگی بهبود یافت
- **پاک‌سازی پوشه‌ها**: پوشه‌های قدیمیِ تکراری حذف شدند (استقرار/، شروع‌به‌کار/، پیش از استقرار/، عیب‌یابی/)
- **اعتبارسنجی پیوندها**: بیش از ۲۱ پیوند داخلی در جدول نقشهٔ دوره تأیید شدند

### [v3.16.0] - 2026-02-05

#### به‌روزرسانی نام محصولات
**این نسخه ارجاع‌های محصول را با نام‌گذاری فعلی Microsoft به‌روزرسانی می‌کند.**

#### تغییر کرد
- **Microsoft Foundry ← Microsoft Foundry**: همهٔ ارجاع‌ها در فایل‌های غیرترجمه‌شده به‌روزرسانی شدند
- **Azure AI Agent Service ← Foundry Agents**: نام سرویس برای هماهنگی با نام‌گذاری فعلی به‌روزرسانی شد

#### فایل‌های به‌روزشده
- `README.md` - صفحهٔ اصلی دوره
- `changelog.md` - تاریخچهٔ نسخه‌ها
- `course-outline.md` - ساختار دوره
- `docs/chapter-02-ai-development/agents.md` - راهنمای عامل‌های هوش مصنوعی
- `examples/README.md` - مستندات نمونه‌ها
- `workshop/README.md` - صفحهٔ اصلی کارگاه
- `workshop/docs/index.md` - نمایهٔ کارگاه
- `workshop/docs/instructions/*.md` - همهٔ فایل‌های دستورالعمل کارگاه

---

### [v3.15.0] - 2026-02-05

#### بازسازی عمدهٔ مخزن: نام‌گذاری پوشه‌ها بر اساس فصل
**این نسخه مستندات را برای ناوبری شفاف‌تر به پوشه‌های اختصاصی فصل‌بندی‌شده بازسازی می‌کند.**

#### تغییر نام پوشه‌ها
پوشه‌های قدیمی با پوشه‌هایی شماره‌گذاری‌شده بر اساس فصل جایگزین شدند:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- افزودهٔ جدید: `docs/chapter-05-multi-agent/`

#### انتقال فایل‌ها
| فایل | از | به |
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
| همهٔ فایل‌های پیش از استقرار | pre-deployment/ | chapter-06-pre-deployment/ |
| همهٔ فایل‌های عیب‌یابی | troubleshooting/ | chapter-07-troubleshooting/ |

#### افزوده شد
- **📚 فایل‌های README فصل‌ها**: در هر پوشهٔ فصل یک README.md ایجاد شد که شامل موارد زیر است:
  - اهداف یادگیری و مدت‌زمان
  - جدول درس‌ها همراه با توضیحات
  - فرمان‌های شروع سریع
  - ناوبری به فصل‌های دیگر

#### تغییر کرد
- **🔗 همهٔ پیوندهای داخلی به‌روزرسانی شدند**: بیش از ۷۸ مسیر در سراسر فایل‌های مستندات به‌روزرسانی شد
- **🗺README.md اصلی**: نقشهٔ دوره با ساختار جدید فصل‌ها به‌روزرسانی شد
- **📝 نمونه‌ها/README.md**: ارجاع‌های متقابل به پوشه‌های فصل به‌روزرسانی شدند

#### حذف شد
- ساختار پوشهٔ قدیمی (getting-started/، microsoft-foundry/، deployment/، pre-deployment/، troubleshooting/، ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### بازسازی مخزن: ناوبری فصل‌ها
**این نسخه فایل‌های README ناوبری فصل‌ها را اضافه کرد (در نسخهٔ v3.15.0 جایگزین شد).**

---

### [v3.13.0] - 2026-02-05

#### راهنمای جدید عامل‌های هوش مصنوعی
**این نسخه راهنمای جامعی برای استقرار عامل‌های هوش مصنوعی با Azure Developer CLI اضافه می‌کند.**

#### افزوده شد
- **🤖 docs/microsoft-foundry/agents.md**: راهنمای کامل شامل موارد زیر:
  - عامل‌های هوش مصنوعی چه هستند و چه تفاوتی با چت‌بات‌ها دارند
  - سه قالب عامل برای شروع سریع (Foundry Agents، Prompty، RAG)
  - الگوهای معماری عامل (عامل تکی، RAG، چندعاملی)
  - پیکربندی و سفارشی‌سازی ابزارها
  - پایش و رهگیری معیارها
  - ملاحظات هزینه و بهینه‌سازی
  - سناریوهای رایج عیب‌یابی
  - سه تمرین عملی همراه با معیارهای موفقیت

#### ساختار محتوا
- **مقدمه**: مفاهیم عامل برای تازه‌کاران
- **شروع سریع**: استقرار عامل‌ها با `azd init --template get-started-with-ai-agents`
- **الگوهای معماری**: نمودارهای بصری الگوهای عامل
- **پیکربندی**: راه‌اندازی ابزار و متغیرهای محیطی
- **پایش**: یکپارچه‌سازی Application Insights
- **تمرین‌ها**: یادگیری عملی مرحله‌ای (هرکدام ۲۰ تا ۴۵ دقیقه)

---

### [v3.12.0] - 2026-02-05

#### به‌روزرسانی محیط DevContainer
**این نسخه پیکربندی کانتینر توسعه را با ابزارهای جدید و پیش‌فرض‌های بهتر برای تجربهٔ یادگیری AZD به‌روزرسانی می‌کند.**

#### تغییر کرد
- **🐳 تصویر پایه**: به‌روزرسانی شد از `python:3.12-bullseye` به `python:3.12-bookworm` (آخرین نسخهٔ پایدار Debian)
- **📛 نام کانتینر**: برای وضوح بیشتر از «Python 3» به «AZD for Beginners» تغییر نام یافت

#### افزوده شد
- **🔧 ویژگی‌های جدید Dev Container**:
  - `azure-cli` با پشتیبانی فعال‌شدهٔ Bicep
  - `node:20` (نسخهٔ LTS برای قالب‌های AZD)
  - `github-cli` برای مدیریت قالب‌ها
  - `docker-in-docker` برای استقرارهای برنامهٔ کانتینری

- **🔌 هدایت پورت**: پورت‌های ازپیش‌پیکربندی‌شده برای توسعهٔ رایج:
  - 8000 (پیش‌نمایش MkDocs)
  - 3000 (برنامه‌های وب)
  - 5000 (Python Flask)
  - 8080 (رابط‌های API)

- **🧩 افزونه‌های جدید VS Code**:
  - `ms-python.vscode-pylance` - تکمیل هوشمند پیشرفتهٔ Python
  - `ms-azuretools.vscode-azurefunctions` - پشتیبانی از Azure Functions
  - `ms-azuretools.vscode-docker` پشتیبانی از Docker
  - `ms-azuretools.vscode-bicep` پشتیبانی از زبان Bicep
  - `ms-azure-devtools.azure-resource-groups` مدیریت منابع Azure
  - `yzhang.markdown-all-in-one` ویرایش Markdown
  - `DavidAnson.vscode-markdownlint` بررسی خطای Markdown
  - `bierner.markdown-mermaid` پشتیبانی از نمودارهای Mermaid
  - `redhat.vscode-yaml` پشتیبانی از YAML (برای azure.yaml)
  - `eamodio.gitlens` نمایش بصری Git
  - `mhutchie.git-graph` تاریخچه Git

- **⚙تنظیمات VS Code**: تنظیمات پیش‌فرضی برای مفسر Python، قالب‌بندی هنگام ذخیره و حذف فاصله‌های اضافی اضافه شد

- **📦 به‌روزرسانی requirements-dev.txt**:
  - افزونه کوچک‌سازی MkDocs اضافه شد
  - pre-commit برای کیفیت کد اضافه شد
  - بسته‌های Azure SDK اضافه شدند (azure-identity, azure-mgmt-resource)

#### رفع‌شده
- **فرمان پس از ایجاد**: اکنون نصب AZD و Azure CLI را هنگام راه‌اندازی کانتینر بررسی می‌کند

---

### [v3.11.0] - 2026-02-05

#### بازنگری README با تمرکز بر تازه‌کاران
**این نسخه، README.md را به‌طور چشمگیری برای تازه‌کاران دسترس‌پذیرتر می‌کند و منابع ضروری برای توسعه‌دهندگان هوش مصنوعی را می‌افزاید.**

#### افزوده‌شده
- **🆚 مقایسه Azure CLI و AZD**: توضیحی روشن دربارهٔ زمان استفاده از هر ابزار، همراه با مثال‌های عملی
- **🌟 پیوندهای برگزیدهٔ AZD**: پیوندهای مستقیم به گالری الگوهای جامعه و منابع مشارکت:
  - [گالری برگزیدهٔ AZD](https://azure.github.io/awesome-azd/) - بیش از ۲۰۰ الگوی آمادهٔ استقرار
  - [ارسال یک الگو](https://github.com/Azure/awesome-azd/issues) - مشارکت جامعه
- **🎯 راهنمای شروع سریع**: بخش ساده‌شدهٔ شروع کار در ۳ گام (نصب ← ورود ← استقرار)
- **📊 جدول راهنمایی بر پایهٔ تجربه**: راهنمایی روشن برای انتخاب نقطهٔ شروع بر اساس تجربهٔ توسعه‌دهنده

#### تغییریافته
- **ساختار README**: برای ارائهٔ تدریجی اطلاعات بازآرایی شد؛ اطلاعات کلیدی در ابتدا آمده‌اند
- **بخش مقدمه**: بازنویسی شد تا «جادوی `azd up`» را برای تازه‌کاران کامل توضیح دهد
- **محتوای تکراری حذف شد**: بخش تکراری عیب‌یابی حذف شد
- **فرمان‌های عیب‌یابی**: اصلاح شد `azd logs` ارجاع به استفاده از `azd monitor --logs`

#### اصلاح شد
- **🔐 فرمان‌های احراز هویت**: افزوده شد `azd auth login` و `azd auth logout` به cheat-sheet.md
- **ارجاع‌های نامعتبر به فرمان‌ها**: موارد باقی‌ماندهٔ `azd logs` از بخش عیب‌یابی README حذف شدند

#### یادداشت‌ها
- **دامنه**: تغییرات در README اصلی و منابع اعمال شدند/cheat-sheet.md
- **مخاطبان هدف**: این بهبودها به‌طور ویژه برای توسعه‌دهندگانی در نظر گرفته شده‌اند که با AZD آشنایی ندارند

---

### [v3.10.0] - 2026-02-05

#### به‌روزرسانی دقت فرمان‌های Azure Developer CLI
**این نسخه فرمان‌های ناموجود AZD را در سراسر مستندات اصلاح می‌کند و اطمینان می‌دهد که همهٔ نمونه‌کدها از نحو معتبر Azure Developer CLI استفاده می‌کنند.**

#### اصلاح‌شده
- **🔧 فرمان‌های ناموجود AZD حذف شدند**: ممیزی و اصلاح جامع فرمان‌های نامعتبر:
  - `azd logs` (وجود ندارد) ← با `azd monitor --logs` یا گزینه‌های جایگزین Azure CLI جایگزین شد
  - `azd service` زیر‌فرمان‌ها (وجود ندارند) ← با `azd show` و Azure CLI جایگزین شدند
  - `azd infra import/export/validate` (وجود ندارند) ← حذف شدند یا با گزینه‌های جایگزین معتبر جایگزین شدند
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` پرچم‌ها (وجود ندارند) ← حذف شدند
  - `azd provision --what-if/--rollback` پرچم‌ها (وجود ندارند) ← برای استفاده از `--preview`
  - `azd config validate` (وجود ندارد) ← با `azd config list`
  - `azd info`, `azd history`, `azd metrics` (وجود ندارند) ← حذف شدند

- **📚 فایل‌های به‌روزشده با اصلاح فرمان‌ها**:
  - `resources/cheat-sheet.md`: بازنگری اساسی در مرجع فرمان‌ها
  - `docs/deployment/deployment-guide.md`: راهبردهای بازگشت به نسخهٔ قبلی و استقرار اصلاح شدند
  - `docs/troubleshooting/debugging.md`: بخش‌های تحلیل گزارش اصلاح شدند
  - `docs/troubleshooting/common-issues.md`: فرمان‌های عیب‌یابی به‌روزرسانی شدند
  - `docs/troubleshooting/ai-troubleshooting.md`: بخش اشکال‌زدایی AZD اصلاح شد
  - `docs/getting-started/azd-basics.md`: فرمان‌های نظارت اصلاح شدند
  - `docs/getting-started/first-project.md`: نمونه‌های نظارت و اشکال‌زدایی به‌روزرسانی شدند
  - `docs/getting-started/installation.md`: نمونه‌های راهنما و نسخه اصلاح شدند
  - `docs/pre-deployment/application-insights.md`: فرمان‌های مشاهدهٔ گزارش اصلاح شدند
  - `docs/pre-deployment/coordination-patterns.md`: فرمان‌های اشکال‌زدایی عامل اصلاح شدند

- **📝 مرجع نسخه به‌روزرسانی شد**: 
  - `docs/getting-started/installation.md`: مقدار ثابت `1.5.0` نسخه به مقدار عمومی تغییر یافت `1.x.x` همراه با پیوند به نسخه‌های انتشار

#### تغییریافته
- **راهبردهای بازگشت به نسخهٔ قبلی**: مستندات برای استفاده از بازگشت مبتنی بر Git به‌روزرسانی شدند (AZD قابلیت بازگشت داخلی ندارد)
- **مشاهدهٔ گزارش‌ها**: ارجاع‌های `azd logs` با `azd monitor --logs`, `azd monitor --live`و فرمان‌های Azure CLI جایگزین شدند
- **بخش عملکرد**: پرچم‌های موازی ناموجود/و استقرار افزایشی حذف شدند و گزینه‌های جایگزین معتبر ارائه شدند

#### جزئیات فنی
- **فرمان‌های معتبر AZD**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **پرچم‌های معتبر azd monitor**: `--live`, `--logs`, `--overview`
- **قابلیت‌های حذف‌شده**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### یادداشت‌ها
- **تأیید**: فرمان‌ها با Azure Developer CLI نسخهٔ v1.23.x اعتبارسنجی شدند

---

### [v3.9.0] - 2026-02-05

#### تکمیل کارگاه و به‌روزرسانی کیفیت مستندات
**این نسخه، ماژول‌های تعاملی کارگاه را تکمیل می‌کند، همهٔ پیوندهای خراب مستندات را اصلاح می‌کند و کیفیت کلی محتوا را برای توسعه‌دهندگان هوش مصنوعی که از Microsoft AZD استفاده می‌کنند بهبود می‌بخشد.**

#### افزوده‌شده
- **📝 CONTRIBUTING.md**: سند جدید راهنمای مشارکت، شامل موارد زیر:
  - دستورالعمل‌های روشن برای گزارش مشکلات و پیشنهاد تغییرات
  - استانداردهای مستندسازی برای محتوای جدید
  - راهنمای نمونه‌کد و قراردادهای پیام کامیت
  - اطلاعات مشارکت در جامعه

#### تکمیل‌شده
- **🎯 ماژول ۷ کارگاه (جمع‌بندی)**: ماژول جمع‌بندی به‌طور کامل تکمیل شد و شامل موارد زیر است:
  - خلاصه‌ای جامع از دستاوردهای کارگاه
  - بخش مفاهیم کلیدی آموخته‌شده دربارهٔ AZD، الگوها و Microsoft Foundry
  - پیشنهادهایی برای ادامهٔ مسیر یادگیری
  - تمرین‌های چالشی کارگاه همراه با درجهٔ دشواری
  - پیوندهای بازخورد و پشتیبانی جامعه

- **📚 ماژول ۳ کارگاه (کالبدشکافی)**: اهداف یادگیری با موارد زیر به‌روزرسانی شدند:
  - راهنمای فعال‌سازی GitHub Copilot با سرورهای MCP
  - درک ساختار پوشه‌های الگوی AZD
  - زیرساخت به‌عنوان کد (Bicep) الگوهای سازمان‌دهی
  - دستورالعمل‌های آزمایشگاه عملی

- **🔧 ماژول ۶ کارگاه (تخریب)**: با موارد زیر تکمیل شد:
  - اهداف پاک‌سازی منابع و مدیریت هزینه
  - `azd down` استفاده برای حذف ایمن زیرساخت
  - راهنمای بازیابی سرویس‌های شناختیِ حذف نرم‌شده
  - پیشنهادهای اکتشافی تکمیلی برای GitHub Copilot و Azure Portal

#### اصلاح‌شده
- **🔗 اصلاح پیوندهای خراب**: بیش از ۱۵ پیوند داخلی خراب در مستندات برطرف شدند:
  - `docs/ai-foundry/ai-model-deployment.md`: مسیرها به microsoft-foundry-integration.md اصلاح شدند
  - `docs/troubleshooting/ai-troubleshooting.md`: مسیرهای ai-model-deployment.md و production-ai-practices.md اصلاح شدند
  - `docs/getting-started/first-project.md`: cicd-integration.md ناموجود با deployment-guide.md جایگزین شد
  - `examples/retail-scenario.md`: مسیرهای راهنمای پرسش‌های متداول و عیب‌یابی اصلاح شدند
  - `examples/container-app/microservices/README.md`: مسیرهای صفحهٔ اصلی دوره و راهنمای استقرار اصلاح شدند
  - `resources/faq.md` و `resources/glossary.md`: ارجاع‌های فصل هوش مصنوعی به‌روزرسانی شدند
  - `course-outline.md`: ارجاع‌های راهنمای مدرس و آزمایشگاه کارگاه هوش مصنوعی اصلاح شدند

- **📅 نشان وضعیت کارگاه**: از «در دست ساخت» به وضعیت فعال کارگاه همراه با تاریخ فوریهٔ ۲۰۲۶ تغییر یافت

- **🔗 ناوبری کارگاه**: پیوندهای خراب ناوبری در README.md کارگاه که به پوشهٔ lab-1-azd-basics ناموجود اشاره داشتند اصلاح شدند

#### تغییریافته
- **ارائهٔ کارگاه**: هشدار «در دست ساخت» حذف شد؛ کارگاه اکنون کامل و آمادهٔ استفاده است
- **یکپارچگی ناوبری**: اطمینان حاصل شد که همهٔ ماژول‌های کارگاه ناوبری مناسب میان ماژول‌ها دارند
- **ارجاع‌های مسیر یادگیری**: ارجاع‌های متقابل فصل‌ها برای استفاده از مسیرهای درست microsoft-foundry به‌روزرسانی شدند

#### اعتبارسنجی‌شده
- ✅ همهٔ فایل‌های Markdown انگلیسی دارای پیوندهای داخلی معتبر هستند
- ✅ ماژول‌های ۰ تا ۷ کارگاه با اهداف یادگیری تکمیل شده‌اند
- ✅ ناوبری میان فصل‌ها و ماژول‌ها به‌درستی کار می‌کند
- ✅ محتوا برای توسعه‌دهندگان هوش مصنوعی که از Microsoft AZD استفاده می‌کنند مناسب است
- ✅ زبان و ساختار مناسب تازه‌کاران در سراسر محتوا حفظ شده است
- ✅ CONTRIBUTING.md راهنمایی روشنی برای مشارکت‌کنندگان جامعه ارائه می‌دهد

#### پیاده‌سازی فنی
- **اعتبارسنجی پیوندها**: یک اسکریپت خودکار PowerShell همهٔ پیوندهای داخلی فایل‌های .md را بررسی کرد
- **ممیزی محتوا**: بازبینی دستی کامل‌بودن کارگاه و تناسب آن برای تازه‌کاران
- **سامانهٔ ناوبری**: الگوهای یکپارچهٔ ناوبری فصل‌ها و ماژول‌ها اعمال شدند

#### یادداشت‌ها
- **دامنه**: تغییرات فقط در مستندات انگلیسی اعمال شدند
- **ترجمه‌ها**: پوشه‌های ترجمه در این نسخه به‌روزرسانی نشدند (ترجمهٔ خودکار بعداً همگام‌سازی خواهد شد)
- **مدت‌زمان کارگاه**: کارگاه کامل اکنون ۳ تا ۴ ساعت آموزش عملی ارائه می‌دهد

---

### [v3.8.0] - 2025-11-19

#### مستندات پیشرفته: نظارت، امنیت و الگوهای چندعاملی
**این نسخه درس‌های جامع درجهٔ A دربارهٔ یکپارچه‌سازی Application Insights، الگوهای احراز هویت و هماهنگی چندعاملی برای استقرارهای عملیاتی اضافه می‌کند.**

#### افزوده‌شده
- **📊 درس یکپارچه‌سازی Application Insights**: در `docs/pre-deployment/application-insights.md`:
  - استقرار متمرکز بر AZD با تأمین خودکار منابع
  - قالب‌های کامل Bicep برای Application Insights و Log Analytics
  - برنامه‌های Python آماده‌به‌کار با تله‌متری سفارشی (بیش از ۱٬۲۰۰ خط)
  - هوش مصنوعی/الگوهای نظارت بر LLM (توکن مدل‌های Microsoft Foundry/ردیابی هزینه)
  - ۶ نمودار Mermaid (معماری، رهگیری توزیع‌شده، جریان تله‌متری)
  - ۳ تمرین عملی (هشدارها، داشبوردها، نظارت بر هوش مصنوعی)
  - نمونه‌های پرس‌وجوی Kusto و راهبردهای بهینه‌سازی هزینه
  - پخش زندهٔ سنجه‌ها و اشکال‌زدایی بی‌درنگ
  - ۴۰ تا ۵۰ دقیقه زمان یادگیری با الگوهای آمادهٔ محیط عملیاتی

- **🔐 درس الگوهای احراز هویت و امنیت**: در `docs/getting-started/authsecurity.md`:
  - ۳ الگوی احراز هویت (رشته‌های اتصال، Key Vault، هویت مدیریت‌شده)
  - قالب‌های کامل زیرساخت Bicep برای استقرارهای امن
  - کد برنامهٔ Node.js با یکپارچه‌سازی Azure SDK
  - ۳ تمرین کامل (فعال‌سازی هویت مدیریت‌شده، هویت تخصیص‌یافته به کاربر، چرخش Key Vault)
  - بهترین روش‌های امنیتی و پیکربندی‌های RBAC
  - راهنمای عیب‌یابی و تحلیل هزینه
  - الگوهای احراز هویت بدون گذرواژه، آمادهٔ محیط عملیاتی

- **🤖 درس الگوهای هماهنگی چندعاملی**: در `docs/pre-deployment/coordination-patterns.md`:
  - ۵ الگوی هماهنگی (ترتیبی، موازی، سلسله‌مراتبی، رویدادمحور، اجماعی)
  - پیاده‌سازی کامل سرویس هماهنگ‌کننده (Python/Flask، بیش از ۱٬۵۰۰ خط)
  - ۳ پیاده‌سازی عامل تخصصی (پژوهشگر، نویسنده، ویراستار)
  - یکپارچه‌سازی Service Bus برای صف‌بندی پیام‌ها
  - مدیریت وضعیت Cosmos DB برای سامانه‌های توزیع‌شده
  - ۶ نمودار Mermaid برای نمایش تعامل عامل‌ها
  - ۳ تمرین پیشرفته (مدیریت مهلت زمانی، منطق تلاش مجدد، قطع‌کنندهٔ مدار)
  - جزئیات هزینه ($240-565/ماه) همراه با راهبردهای بهینه‌سازی
  - یکپارچه‌سازی Application Insights برای نظارت

#### بهبودیافته
- **فصل پیش از استقرار**: اکنون شامل الگوهای جامع نظارت و هماهنگی است
- **فصل شروع به کار**: با الگوهای حرفه‌ای احراز هویت بهبود یافته است
- **آمادگی برای محیط عملیاتی**: پوشش کامل از امنیت تا مشاهده‌پذیری
- **طرح کلی دوره**: برای ارجاع به درس‌های جدید در فصل‌های ۳ و ۶ به‌روزرسانی شد

#### تغییریافته
- **روند یادگیری**: یکپارچه‌سازی بهتر امنیت و نظارت در سراسر دوره
- **کیفیت مستندات**: استانداردهای درجهٔ A یکپارچه (95-97%) در درس‌های جدید
- **الگوهای محیط عملیاتی**: پوشش کامل سرتاسری برای استقرارهای سازمانی

#### بهبودیافته
- **تجربهٔ توسعه‌دهنده**: مسیر روشن از توسعه تا نظارت محیط عملیاتی
- **استانداردهای امنیتی**: الگوهای حرفه‌ای برای مدیریت احراز هویت و اسرار
- **مشاهده‌پذیری**: یکپارچه‌سازی کامل Application Insights با AZD
- **بارهای کاری هوش مصنوعی**: نظارت تخصصی برای مدل‌های Microsoft Foundry و سامانه‌های چندعاملی

#### اعتبارسنجی‌شده
- ✅ همهٔ درس‌ها شامل کد کامل و قابل اجرا هستند (نه قطعه‌کدهای ناقص)
- ✅ نمودارهای Mermaid برای یادگیری بصری (در مجموع ۱۹ نمودار در ۳ درس)
- ✅ تمرین‌های عملی همراه با مراحل راستی‌آزمایی (در مجموع ۹ تمرین)
- ✅ قالب‌های Bicep آمادهٔ محیط عملیاتی که با استفاده از قابل استقرار هستند `azd up`
- ✅ تحلیل هزینه و راهبردهای بهینه‌سازی
- ✅ راهنماهای عیب‌یابی و بهترین روش‌ها
- ✅ نقاط بررسی دانش همراه با فرمان‌های راستی‌آزمایی

#### نتایج درجه‌بندی مستندات
- **docs/pre-deployment/application-insights.md**: - راهنمای جامع نظارت
- **docs/getting-started/authsecurity.md**: - الگوهای امنیتی حرفه‌ای
- **docs/pre-deployment/coordination-patterns.md**: - معماری‌های پیشرفتهٔ چندعاملی
- **محتوای جدید به‌طور کلی**: - استانداردهای باکیفیت و یکپارچه

#### پیاده‌سازی فنی
- **Application Insights**: تحلیل گزارش‌ها + تله‌متری سفارشی + ردیابی توزیع‌شده
- **احراز هویت**: الگوهای هویت مدیریت‌شده + Key Vault + RBAC
- **چندعاملی**: Service Bus + Cosmos DB + Container Apps + ارکستراسیون
- **پایش**: معیارهای زنده + پرس‌وجوهای Kusto + هشدارها + داشبوردها
- **مدیریت هزینه**: راهبردهای نمونه‌برداری، سیاست‌های نگه‌داری، کنترل بودجه

### [v3.7.0] - 2025-11-19

#### بهبود کیفیت مستندات و افزودن نمونه مدل‌های جدید Microsoft Foundry
**این نسخه کیفیت مستندات را در سراسر مخزن بهبود می‌دهد و نمونه‌ای کامل برای استقرار Microsoft Foundry Models همراه با رابط گفت‌وگوی gpt-4.1 اضافه می‌کند.**

#### افزوده‌شده
- **🤖 نمونه گفت‌وگوی Microsoft Foundry Models**: استقرار کامل gpt-4.1 با پیاده‌سازی عملی در `examples/azure-openai-chat/`:
  - زیرساخت کامل Microsoft Foundry Models (استقرار مدل gpt-4.1)
  - رابط گفت‌وگوی خط فرمان پایتون با تاریخچه مکالمه
  - یکپارچه‌سازی Key Vault برای ذخیره امن کلید API
  - ردیابی میزان استفاده از توکن و برآورد هزینه
  - محدودسازی نرخ درخواست و مدیریت خطا
  - README جامع با راهنمای استقرار ۳۵ تا ۴۵ دقیقه‌ای
  - ۱۱ فایل آماده استفاده در محیط عملیاتی (قالب‌های Bicep، برنامه پایتون، پیکربندی)
- **📚 تمرین‌های مستندسازی**: تمرین‌های عملی به راهنمای پیکربندی افزوده شد:
  - تمرین ۱: پیکربندی چندمحیطی (۱۵ دقیقه)
  - تمرین ۲: تمرین مدیریت اسرار (۱۰ دقیقه)
  - معیارهای روشن موفقیت و مراحل تأیید
- **✅ تأیید استقرار**: بخش تأیید به راهنمای استقرار افزوده شد:
  - رویه‌های بررسی سلامت
  - فهرست معیارهای موفقیت
  - خروجی‌های مورد انتظار برای همه فرمان‌های استقرار
  - مرجع سریع عیب‌یابی

#### بهبودیافته
- **نمونه‌ها/README.md**: به‌روزرسانی‌شده تا کیفیت درجه A (93%):
  - افزودن azure-openai-chat به همه بخش‌های مرتبط
  - به‌روزرسانی تعداد نمونه‌های محلی از ۳ به ۴
  - افزودن به جدول نمونه‌های برنامه‌های هوش مصنوعی
  - یکپارچه‌سازی با شروع سریع برای کاربران نیمه‌حرفه‌ای
  - افزودن به بخش الگوهای Microsoft Foundry
  - به‌روزرسانی ماتریس مقایسه و بخش‌های بررسی فناوری
- **کیفیت مستندات**: بهبود از B+ (87%) → A- (92%) در سراسر پوشه docs:
  - افزودن خروجی‌های مورد انتظار به نمونه‌های فرمان مهم
  - گنجاندن مراحل تأیید تغییرات پیکربندی
  - تقویت یادگیری عملی با تمرین‌های کاربردی

#### تغییریافته
- **مسیر یادگیری**: یکپارچه‌سازی بهتر نمونه‌های هوش مصنوعی برای فراگیران نیمه‌حرفه‌ای
- **ساختار مستندات**: تمرین‌های کاربردی‌تر با نتایج روشن
- **فرایند تأیید**: افزودن معیارهای صریح موفقیت به گردش‌کارهای کلیدی

#### بهبودیافته
- **تجربه توسعه‌دهنده**: استقرار Microsoft Foundry Models اکنون ۳۵ تا ۴۵ دقیقه طول می‌کشد (در مقایسه با ۶۰ تا ۹۰ دقیقه برای گزینه‌های پیچیده)
- **شفافیت هزینه**: برآوردهای روشن هزینه ($50-200/ماه) برای نمونه Microsoft Foundry Models
- **مسیر یادگیری**: توسعه‌دهندگان هوش مصنوعی با azure-openai-chat نقطه شروع روشنی دارند
- **استانداردهای مستندسازی**: خروجی‌های مورد انتظار و مراحل تأیید یکپارچه

#### اعتبارسنجی‌شده
- ✅ نمونه Microsoft Foundry Models با موفقیت کار می‌کند و `azd up`
- ✅ هر ۱۱ فایل پیاده‌سازی از نظر نحوی صحیح است
- ✅ دستورالعمل‌های README با تجربه واقعی استقرار مطابقت دارند
- ✅ پیوندهای مستندات در بیش از ۸ مکان به‌روزرسانی شده‌اند
- ✅ نمایه نمونه‌ها ۴ نمونه محلی را به‌درستی نشان می‌دهد
- ✅ هیچ پیوند خارجی تکراری در جدول‌ها وجود ندارد
- ✅ همه ارجاعات ناوبری صحیح هستند

#### پیاده‌سازی فنی
- **معماری Microsoft Foundry Models**: الگوی gpt-4.1 + Key Vault + Container Apps
- **امنیت**: آماده استفاده از هویت مدیریت‌شده، اسرار در Key Vault
- **پایش**: یکپارچه‌سازی Application Insights
- **مدیریت هزینه**: ردیابی توکن و بهینه‌سازی میزان استفاده
- **استقرار**: یک `azd up` فرمان برای راه‌اندازی کامل

### [v3.6.0] - 2025-11-19

#### به‌روزرسانی عمده: نمونه‌های استقرار Container App
**این نسخه نمونه‌های جامع و آماده استفاده در محیط عملیاتی را برای استقرار برنامه‌های کانتینری با استفاده از Azure Developer CLI معرفی می‌کند (AZD)، همراه با مستندات کامل و یکپارچه‌سازی در مسیر یادگیری.**

#### افزوده‌شده
- **🚀 نمونه‌های Container App**: نمونه‌های محلی جدید در `examples/container-app/`:
  - [راهنمای جامع](examples/container-app/README.md): مروری کامل بر استقرارهای کانتینری، شروع سریع، الگوهای عملیاتی و پیشرفته
  - [رابط برنامه‌نویسی کاربردی ساده Flask](../../examples/container-app/simple-flask-api): رابط REST مناسب مبتدیان با مقیاس‌پذیری تا صفر، کاوشگرهای سلامت، پایش و عیب‌یابی
  - [معماری ریزخدمات](../../examples/container-app/microservices): استقرار چندسرویسی آماده استفاده در محیط عملیاتی (درگاه API، محصول، سفارش، کاربر، اعلان)، پیام‌رسانی ناهمگام، Service Bus، Cosmos DB، Azure SQL، ردیابی توزیع‌شده، استقرار آبی-سبز/استقرار قناری
- **بهترین روش‌ها**: امنیت، پایش، بهینه‌سازی هزینه و CI/راهنمای CD برای بارهای کاری کانتینری
- **نمونه‌های کد**: کامل `azure.yaml`، قالب‌های Bicep و پیاده‌سازی سرویس‌ها با چند زبان (Python، Node.js، C#، Go)
- **آزمایش و عیب‌یابی**: سناریوهای آزمون سرتاسری، فرمان‌های پایش، راهنمای عیب‌یابی

#### تغییریافته
- **README.md**: به‌روزرسانی‌شده برای معرفی و پیوند به نمونه‌های جدید Container App در بخش «نمونه‌های محلی - برنامه‌های کانتینری»
- **نمونه‌ها/README.md**: به‌روزرسانی‌شده برای برجسته‌کردن نمونه‌های Container App، افزودن مواردی به ماتریس مقایسه و به‌روزرسانی فناوری/ارجاعات معماری
- **طرح دوره و راهنمای مطالعه**: به‌روزرسانی‌شده برای ارجاع به نمونه‌های جدید Container App و الگوهای استقرار در فصل‌های مرتبط

#### اعتبارسنجی‌شده
- ✅ همه نمونه‌های جدید با استفاده از `azd up` قابل استقرار هستند و از بهترین روش‌ها پیروی می‌کنند
- ✅ پیوندهای متقابل مستندات و ناوبری به‌روزرسانی شده‌اند
- ✅ نمونه‌ها سناریوهای مبتدی تا پیشرفته، از جمله ریزخدمات عملیاتی، را پوشش می‌دهند

#### یادداشت‌ها
- **دامنه**: فقط مستندات و نمونه‌های انگلیسی
- **گام‌های بعدی**: گسترش با الگوهای کانتینری پیشرفته‌تر و خودکارسازی CI/و CD در نسخه‌های آینده

### [v3.5.0] - 2025-11-19

#### تغییر نام محصول: Microsoft Foundry
**این نسخه تغییر نام جامعی را از «Microsoft Foundry» به «Microsoft Foundry» در سراسر مستندات انگلیسی پیاده‌سازی می‌کند تا بازتاب‌دهنده تغییر نام رسمی مایکروسافت باشد.**

#### تغییریافته
- **🔄 به‌روزرسانی نام محصول**: تغییر نام کامل از «Microsoft Foundry» به «Microsoft Foundry»
  - به‌روزرسانی همه ارجاعات در مستندات انگلیسی در `docs/` پوشه
  - تغییر نام پوشه: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - تغییر نام فایل: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - در مجموع، ۲۳ ارجاع محتوایی در ۷ فایل مستندات به‌روزرسانی شد

- **📁 تغییرات ساختار پوشه‌ها**:
  - `docs/ai-foundry/` تغییر نام یافت به `docs/microsoft-foundry/`
  - همه ارجاعات متقابل برای بازتاب ساختار جدید پوشه‌ها به‌روزرسانی شدند
  - پیوندهای ناوبری در سراسر مستندات اعتبارسنجی شدند

- **📄 تغییر نام فایل‌ها**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - همه پیوندهای داخلی برای ارجاع به نام فایل جدید به‌روزرسانی شدند

#### فایل‌های به‌روزرسانی‌شده
- **مستندات فصل‌ها** (۷ فایل):
  - `docs/microsoft-foundry/ai-model-deployment.md` - ۳ به‌روزرسانی پیوند ناوبری
  - `docs/microsoft-foundry/ai-workshop-lab.md` - ۴ ارجاع به نام محصول به‌روزرسانی شد
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - از قبل از Microsoft Foundry استفاده می‌کرد (از به‌روزرسانی‌های قبلی)
  - `docs/microsoft-foundry/production-ai-practices.md` - ۳ ارجاع به‌روزرسانی شد (مرور کلی، بازخورد جامعه، مستندات)
  - `docs/getting-started/azd-basics.md` - ۴ پیوند ارجاع متقابل به‌روزرسانی شد
  - `docs/getting-started/first-project.md` - ۲ پیوند ناوبری فصل به‌روزرسانی شد
  - `docs/getting-started/installation.md` - ۲ پیوند فصل بعدی به‌روزرسانی شد
  - `docs/troubleshooting/ai-troubleshooting.md` - ۳ ارجاع به‌روزرسانی شد (ناوبری، جامعه Discord)
  - `docs/troubleshooting/common-issues.md` - ۱ پیوند ناوبری به‌روزرسانی شد
  - `docs/troubleshooting/debugging.md` - ۱ پیوند ناوبری به‌روزرسانی شد

- **فایل‌های ساختار دوره** (۲ فایل):
  - `README.md` - ۱۷ ارجاع به‌روزرسانی شد (مرور کلی دوره، عنوان فصل‌ها، بخش الگوها، دیدگاه‌های جامعه)
  - `course-outline.md` - ۱۴ ارجاع به‌روزرسانی شد (مرور کلی، اهداف یادگیری، منابع فصل)

#### اعتبارسنجی‌شده
- ✅ هیچ ارجاعی به مسیر پوشه «ai-foundry» در مستندات انگلیسی باقی نمانده است
- ✅ هیچ ارجاعی به نام محصول «Microsoft Foundry» در مستندات انگلیسی باقی نمانده است
- ✅ همه پیوندهای ناوبری با ساختار جدید پوشه‌ها کار می‌کنند
- ✅ تغییر نام فایل‌ها و پوشه‌ها با موفقیت انجام شد
- ✅ ارجاعات متقابل بین فصل‌ها اعتبارسنجی شدند

#### یادداشت‌ها
- **دامنه**: تغییرات فقط در مستندات انگلیسیِ پوشه `docs/` اعمال شدند
- **ترجمه‌ها**: پوشه‌های ترجمه (`translations/`) در این نسخه به‌روزرسانی نشدند
- **کارگاه**: مطالب کارگاه (`workshop/`) در این نسخه به‌روزرسانی نشدند
- **نمونه‌ها**: ممکن است فایل‌های نمونه هنوز به نام‌گذاری قدیمی ارجاع دهند (که در به‌روزرسانی آینده رسیدگی خواهد شد)
- **پیوندهای خارجی**: نشانی‌های اینترنتی خارجی و ارجاعات مخزن GitHub بدون تغییر باقی می‌مانند

#### راهنمای مهاجرت برای مشارکت‌کنندگان
اگر شاخه‌های محلی یا مستنداتی دارید که به ساختار قبلی ارجاع می‌دهند:
1. ارجاعات پوشه را به‌روزرسانی کنید: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. ارجاعات فایل را به‌روزرسانی کنید: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. نام محصول را جایگزین کنید: «Microsoft Foundry» → «Microsoft Foundry»
4. بررسی کنید که همه پیوندهای داخلی مستندات همچنان کار می‌کنند

---

### [v3.4.0] - 2025-10-24

#### بهبودهای پیش‌نمایش و اعتبارسنجی زیرساخت
**این نسخه پشتیبانی جامعی از قابلیت پیش‌نمایش جدید Azure Developer CLI را معرفی می‌کند و تجربه کاربری کارگاه را بهبود می‌بخشد.**

#### افزوده‌شده
- **🧪 مستندات قابلیت azd provision --preview**: پوشش جامع قابلیت جدید پیش‌نمایش زیرساخت
  - مرجع فرمان و نمونه‌های کاربرد در برگه تقلب
  - یکپارچه‌سازی جزئیات در راهنمای فراهم‌سازی، همراه با موارد کاربرد و مزایا
  - یکپارچه‌سازی بررسی‌های پیش از اجرا برای اعتبارسنجی ایمن‌تر استقرار
  - به‌روزرسانی راهنمای شروع کار با روش‌های استقرار ایمنی‌محور
- **🚧 بنر وضعیت کارگاه**: بنر حرفه‌ای HTML برای نمایش وضعیت توسعه کارگاه
  - طراحی گرادیانی با نشانه‌های ساخت‌وساز برای ارتباط روشن با کاربران
  - مهر زمانی آخرین به‌روزرسانی برای شفافیت
  - طراحی واکنش‌گرا برای همه انواع دستگاه‌ها

#### بهبودیافته
- **ایمنی زیرساخت**: قابلیت پیش‌نمایش در سراسر مستندات استقرار یکپارچه شد
- **اعتبارسنجی پیش از استقرار**: اکنون اسکریپت‌های خودکار شامل آزمون پیش‌نمایش زیرساخت هستند
- **گردش‌کار توسعه‌دهنده**: توالی فرمان‌ها به‌روزرسانی شد تا پیش‌نمایش را به‌عنوان بهترین روش دربرگیرد
- **تجربه کارگاه**: انتظارات کاربران درباره وضعیت توسعه محتوا به‌روشنی تعیین شد

#### تغییریافته
- **بهترین روش‌های استقرار**: گردش‌کار پیش‌نمایش‌محور اکنون روش پیشنهادی است
- **روند مستندسازی**: اعتبارسنجی زیرساخت در فرایند یادگیری به مراحل ابتدایی‌تر منتقل شد
- **ارائه کارگاه**: اطلاع‌رسانی حرفه‌ای وضعیت با جدول زمانی روشن توسعه

#### بهبودیافته
- **رویکرد ایمنی‌محور**: اکنون می‌توان تغییرات زیرساخت را پیش از استقرار اعتبارسنجی کرد
- **همکاری تیمی**: نتایج پیش‌نمایش را می‌توان برای بازبینی و تأیید به اشتراک گذاشت
- **آگاهی از هزینه**: درک بهتر هزینه منابع پیش از فراهم‌سازی
- **کاهش ریسک**: کاهش شکست‌های استقرار از طریق اعتبارسنجی پیشاپیش

#### پیاده‌سازی فنی
- **یکپارچه‌سازی چندمستندی**: قابلیت پیش‌نمایش در ۴ فایل کلیدی مستند شده است
- **الگوهای فرمان**: نحو و نمونه‌های یکپارچه در سراسر مستندات
- **یکپارچه‌سازی بهترین روش‌ها**: پیش‌نمایش در گردش‌کارها و اسکریپت‌های اعتبارسنجی گنجانده شد
- **نشانگرهای بصری**: برچسب‌های روشن «جدید» برای یافتن آسان قابلیت

#### زیرساخت کارگاه
- **اطلاع‌رسانی وضعیت**: بنر حرفه‌ای HTML با سبک گرادیانی
- **تجربه کاربری**: نمایش روشن وضعیت توسعه از سردرگمی جلوگیری می‌کند
- **ارائه حرفه‌ای**: ضمن تعیین انتظارات، اعتبار مخزن را حفظ می‌کند
- **شفافیت زمانی**: مهر زمانی آخرین به‌روزرسانی اکتبر ۲۰۲۵ برای پاسخ‌گویی

### [v3.3.0] - 2025-09-24

#### مطالب پیشرفته کارگاه و تجربه یادگیری تعاملی
**این نسخه مطالب جامعی برای کارگاه، همراه با راهنماهای تعاملی مبتنی بر مرورگر و مسیرهای یادگیری ساختاریافته، معرفی می‌کند.**

#### افزوده‌شده
- **🎥 راهنمای تعاملی کارگاه**: تجربه کارگاه مبتنی بر مرورگر با قابلیت پیش‌نمایش MkDocs
- **📝 دستورالعمل‌های ساختاریافته کارگاه**: مسیر یادگیری هدایت‌شده ۷ مرحله‌ای، از آشنایی تا سفارشی‌سازی
  - ۰-مقدمه: مروری بر کارگاه و راه‌اندازی
  - ۱-انتخاب-قالب-هوش‌مصنوعی: آشنایی با قالب‌ها و فرایند انتخاب
  - ۲-اعتبارسنجی-قالب-هوش‌مصنوعی: رویه‌های استقرار و اعتبارسنجی
  - ۳-کالبدشکافی-قالب-هوش‌مصنوعی: شناخت معماری قالب
  - ۴-پیکربندی-قالب-هوش‌مصنوعی: پیکربندی و سفارشی‌سازی
  - ۵-سفارشی‌سازی-قالب-هوش‌مصنوعی: تغییرات و تکرارهای پیشرفته
  - ۶-تخریب-زیرساخت: پاک‌سازی و مدیریت منابع
  - ۷-جمع‌بندی: خلاصه و گام‌های بعدی
- **🛠️ ابزارهای کارگاه**: پیکربندی MkDocs با پوسته Material برای تجربه یادگیری بهتر
- **🎯 مسیر یادگیری عملی**: روش‌شناسی ۳ مرحله‌ای (آشنایی → استقرار → سفارشی‌سازی)
- **📱 یکپارچه‌سازی GitHub Codespaces**: راه‌اندازی یکپارچه محیط توسعه

#### بهبودیافته
- **آزمایشگاه کارگاه هوش مصنوعی**: گسترش‌یافته با تجربه یادگیری ساختاریافته و جامع ۲ تا ۳ ساعته
- **مستندات کارگاه**: ارائه حرفه‌ای با ناوبری و ابزارهای بصری
- **پیشرفت یادگیری**: راهنمایی روشن و گام‌به‌گام از انتخاب قالب تا استقرار عملیاتی
- **تجربه توسعه‌دهنده**: ابزارهای یکپارچه برای گردش‌کارهای توسعه ساده‌تر

#### بهبودیافته
- **دسترس‌پذیری**: رابط مبتنی بر مرورگر با جست‌وجو، قابلیت کپی و تغییر پوسته
- **یادگیری با سرعت دلخواه**: ساختار کارگاه انعطاف‌پذیر، متناسب با سرعت‌های یادگیری متفاوت
- **کاربرد عملی**: سناریوهای واقعی استقرار قالب‌های هوش مصنوعی
- **یکپارچگی با جامعه**: یکپارچه‌سازی Discord برای پشتیبانی و همکاری در کارگاه

#### قابلیت‌های کارگاه
- **جست‌وجوی داخلی**: یافتن سریع واژه‌های کلیدی و درس‌ها
- **کپی بلوک‌های کد**: قابلیت کپی با قرار دادن نشانگر روی همه نمونه‌های کد
- **تغییر پوسته**: تیره/پشتیبانی از حالت روشن برای سلیقه‌های مختلف
- **دارایی‌های بصری**: تصاویر صفحه و نمودارها برای درک بهتر
- **یکپارچه‌سازی راهنما**: دسترسی مستقیم به Discord برای پشتیبانی جامعه

### [v3.2.0] - 2025-09-17

#### بازآرایی اساسی ناوبری و سامانه یادگیری فصل‌محور
**این نسخه ساختار یادگیری جامعِ فصل‌محوری را معرفی می‌کند و ناوبری را در سراسر مخزن بهبود می‌دهد.**

#### افزوده‌شده
- **📚 سامانه یادگیری فصل‌محور**: بازسازی کل دوره در قالب ۸ فصل آموزشی پیشرونده
  - فصل ۱: مبانی و شروع سریع (⭐ - ۳۰ تا ۴۵ دقیقه)
  - فصل ۲: توسعه با اولویت هوش مصنوعی (⭐⭐ - ۱ تا ۲ ساعت)
  - فصل ۳: پیکربندی و احراز هویت (⭐⭐ - ۴۵ تا ۶۰ دقیقه)
  - فصل ۴: زیرساخت به‌عنوان کد و استقرار (⭐⭐⭐ - ۱ تا ۱٫۵ ساعت)
  - فصل ۵: راهکارهای هوش مصنوعی چندعاملی (⭐⭐⭐⭐ - ۲ تا ۳ ساعت)
  - فصل ۶: اعتبارسنجی و برنامه‌ریزی پیش از استقرار (⭐⭐ - ۱ ساعت)
  - فصل ۷: عیب‌یابی و اشکال‌زدایی (⭐⭐ - ۱ تا ۱٫۵ ساعت)
  - فصل ۸: الگوهای تولید و سازمانی (⭐⭐⭐⭐ - ۲ تا ۳ ساعت)
- **📚 سامانه جامع ناوبری**: سربرگ‌ها و پابرگ‌های ناوبری یکپارچه در سراسر مستندات
- **🎯 پیگیری پیشرفت**: چک‌لیست تکمیل دوره و سامانه ارزیابی یادگیری
- **🗺راهنمای مسیر یادگیری**: نقاط شروع روشن برای سطوح مختلف تجربه و هدف‌ها
- **🔗 ناوبری ارجاع متقابل**: فصل‌های مرتبط و پیش‌نیازها با پیوندهای روشن

#### بهبودیافته
- **ساختار README**: تبدیل‌شده به بستری ساختاریافته برای یادگیری، با سازمان‌دهی فصل‌محور
- **ناوبری مستندات**: اکنون هر صفحه شامل بافت فصل و راهنمای پیشرفت است
- **سازمان‌دهی الگوها**: نمونه‌ها و الگوها به فصل‌های آموزشی مناسب نگاشت شده‌اند
- **یکپارچه‌سازی منابع**: برگه‌های تقلب، پرسش‌های متداول و راهنماهای مطالعه به فصل‌های مرتبط پیوند داده شده‌اند
- **یکپارچه‌سازی کارگاه**: آزمایشگاه‌های عملی به چندین هدف یادگیری فصل نگاشت شده‌اند

#### تغییریافته
- **روند یادگیری**: گذار از مستندات خطی به یادگیری انعطاف‌پذیر فصل‌محور
- **جایگاه پیکربندی**: بازجای‌گذاری راهنمای پیکربندی به‌عنوان فصل ۳ برای بهبود روند یادگیری
- **یکپارچه‌سازی محتوای هوش مصنوعی**: یکپارچه‌سازی بهتر محتوای ویژه هوش مصنوعی در سراسر مسیر یادگیری
- **محتوای تولید**: تجمیع الگوهای پیشرفته در فصل ۸ برای فراگیران سازمانی

#### بهبودیافته
- **تجربه کاربری**: مسیرهای راهنمای ناوبری روشن و نشانگرهای پیشرفت فصل
- **دسترس‌پذیری**: الگوهای ناوبری یکپارچه برای پیمایش آسان‌تر دوره
- **ارائه حرفه‌ای**: ساختار دوره به سبک دانشگاهی، مناسب برای آموزش دانشگاهی و سازمانی
- **کارایی یادگیری**: کاهش زمان یافتن محتوای مرتبط از طریق سازمان‌دهی بهتر

#### پیاده‌سازی فنی
- **سربرگ‌های ناوبری**: استانداردسازی ناوبری فصل‌ها در بیش از ۴۰ فایل مستندات
- **ناوبری پابرگ**: راهنمای پیشرفت یکپارچه و نشانگرهای تکمیل فصل
- **پیونددهی متقابل**: سامانه جامع پیونددهی داخلی برای ارتباط دادن مفاهیم مرتبط
- **نگاشت فصل‌ها**: الگوها و نمونه‌ها به‌روشنی به اهداف یادگیری مرتبط شده‌اند

#### بهبود راهنمای مطالعه
- **📚 اهداف جامع یادگیری**: بازسازی راهنمای مطالعه برای هماهنگی با سامانه ۸ فصلی
- **🎯 ارزیابی فصل‌محور**: هر فصل شامل اهداف یادگیری مشخص و تمرین‌های عملی است
- **📋 پیگیری پیشرفت**: برنامه هفتگی یادگیری با نتایج قابل‌اندازه‌گیری و چک‌لیست‌های تکمیل
- **❓ پرسش‌های ارزیابی**: پرسش‌های سنجش دانش برای هر فصل، همراه با نتایج حرفه‌ای
- **🛠تمرین‌های عملی**: فعالیت‌های عملی با سناریوهای واقعی استقرار و عیب‌یابی
- **📊 پیشرفت مهارت**: پیشرفت روشن از مفاهیم پایه تا الگوهای سازمانی، با تمرکز بر توسعه شغلی
- **🎓 چارچوب گواهی‌نامه**: نتایج توسعه حرفه‌ای و سامانه به‌رسمیت‌شناختن در جامعه
- **⏱مدیریت زمان‌بندی**: برنامه یادگیری ساختاریافته ۱۰ هفته‌ای با ارزیابی نقاط عطف

### [v3.1.0] - 2025-09-17

#### بهبود راهکارهای هوش مصنوعی چندعاملی
**این نسخه راهکار خرده‌فروشی چندعاملی را با نام‌گذاری بهتر عامل‌ها و مستندات بهبودیافته ارتقا می‌دهد.**

#### تغییریافته
- **اصطلاح‌شناسی چندعاملی**: جایگزینی «Cora agent» با «Customer agent» در سراسر راهکار چندعاملی خرده‌فروشی برای درک روشن‌تر
- **معماری عامل‌ها**: به‌روزرسانی همه مستندات، الگوهای ARM و نمونه‌های کد برای استفاده از نام‌گذاری یکپارچه «Customer agent»
- **نمونه‌های پیکربندی**: مدرن‌سازی الگوهای پیکربندی عامل‌ها با قراردادهای نام‌گذاری به‌روزشده
- **یکپارچگی مستندات**: اطمینان از استفاده همه ارجاع‌ها از نام‌های حرفه‌ای و توصیفی عامل‌ها

#### بهبودیافته
- **بسته الگوی ARM**: به‌روزرسانی retail-multiagent-arm-template با ارجاع به Customer agent
- **نمودارهای معماری**: به‌روزرسانی نمودارهای Mermaid با نام‌گذاری جدید عامل‌ها
- **نمونه‌های کد**: اکنون کلاس‌های Python و نمونه‌های پیاده‌سازی از نام‌گذاری CustomerAgent استفاده می‌کنند
- **متغیرهای محیطی**: به‌روزرسانی همه اسکریپت‌های استقرار برای استفاده از CUSTOMER_AGENT_NAME قراردادها

#### بهبودیافته
- **تجربه توسعه‌دهنده**: نقش‌ها و مسئولیت‌های عامل‌ها در مستندات روشن‌تر شده‌اند
- **آمادگی برای تولید**: هماهنگی بهتر با قراردادهای نام‌گذاری سازمانی
- **محتوای آموزشی**: نام‌گذاری شهودی‌تر عامل‌ها برای اهداف آموزشی
- **کاربردپذیری الگوها**: درک ساده‌تر عملکرد عامل‌ها و الگوهای استقرار

#### جزئیات فنی
- به‌روزرسانی نمودارهای معماری Mermaid با ارجاع به CustomerAgent
- جایگزینی نام کلاس‌های CoraAgent با CustomerAgent در نمونه‌های Python
- تغییر پیکربندی‌های JSON الگوی ARM برای استفاده از نوع عامل «customer»
- به‌روزرسانی متغیرهای محیطی از CORA_AGENT_* به CUSTOMER_AGENT_* الگوها
- به‌روزرسانی همه فرمان‌های استقرار و پیکربندی‌های کانتینر

### [v3.0.0] - 2025-09-12

#### تغییرات اساسی - تمرکز بر توسعه‌دهندگان هوش مصنوعی و یکپارچه‌سازی Microsoft Foundry
**این نسخه مخزن را به منبعی جامع برای یادگیری با تمرکز بر هوش مصنوعی و یکپارچه‌سازی Microsoft Foundry تبدیل می‌کند.**

#### افزوده‌شده
- **🤖 مسیر یادگیری با اولویت هوش مصنوعی**: بازسازی کامل با اولویت دادن به توسعه‌دهندگان و مهندسان هوش مصنوعی
- **راهنمای یکپارچه‌سازی Microsoft Foundry**: مستندات جامع برای اتصال AZD به سرویس‌های Microsoft Foundry
- **الگوهای استقرار مدل‌های هوش مصنوعی**: راهنمای مفصلی درباره انتخاب مدل، پیکربندی و راهبردهای استقرار در محیط تولید
- **آزمایشگاه کارگاه هوش مصنوعی**: کارگاه عملی ۲ تا ۳ ساعته برای تبدیل برنامه‌های هوش مصنوعی به راهکارهای قابل استقرار با AZD
- **بهترین شیوه‌های هوش مصنوعی در محیط تولید**: الگوهای آماده برای سازمان‌ها به‌منظور مقیاس‌پذیری، پایش و ایمن‌سازی بارهای کاری هوش مصنوعی
- **راهنمای عیب‌یابی ویژه هوش مصنوعی**: راهنمای جامع عیب‌یابی Microsoft Foundry Models، Cognitive Services و مشکلات استقرار هوش مصنوعی
- **مجموعه الگوهای هوش مصنوعی**: مجموعه‌ای برگزیده از الگوهای Microsoft Foundry همراه با رتبه‌بندی پیچیدگی
- **مطالب کارگاه**: ساختار کامل کارگاه همراه با آزمایشگاه‌های عملی و مطالب مرجع

#### بهبودیافته
- **ساختار README**: متمرکز بر توسعه‌دهندگان هوش مصنوعی، با داده‌های ۴۵٪ علاقه جامعه از Discord مایکروسافت فاندری
- **مسیرهای یادگیری**: مسیر اختصاصی توسعه‌دهندگان هوش مصنوعی در کنار مسیرهای سنتی دانشجویان و مهندسان DevOps
- **پیشنهادهای الگو**: الگوهای برگزیده هوش مصنوعی، از جمله azure-search-openai-demo، contoso-chat و openai-chat-app-quickstart
- **یکپارچه‌سازی جامعه**: پشتیبانی بهبودیافته جامعه Discord با کانال‌ها و گفتگوهای ویژه هوش مصنوعی

#### تمرکز بر امنیت و تولید
- **الگوهای Managed Identity**: پیکربندی‌های احراز هویت و امنیت ویژه هوش مصنوعی
- **بهینه‌سازی هزینه**: پیگیری میزان استفاده از توکن و کنترل بودجه برای بارهای کاری هوش مصنوعی
- **استقرار چندمنطقه‌ای**: راهبردهای استقرار سراسری برنامه‌های هوش مصنوعی
- **پایش عملکرد**: معیارهای ویژه هوش مصنوعی و یکپارچه‌سازی Application Insights

#### کیفیت مستندات
- **ساختار دوره خطی**: پیشرفت منطقی از الگوهای مبتدی تا پیشرفته استقرار هوش مصنوعی
- **نشانی‌های اینترنتی اعتبارسنجی‌شده**: اعتبارسنجی و دسترس‌پذیری همه پیوندهای مخازن خارجی
- **مرجع کامل**: اعتبارسنجی و کارکرد همه پیوندهای مستندات داخلی
- **آماده برای تولید**: الگوهای استقرار سازمانی همراه با نمونه‌های دنیای واقعی

### [v2.0.0] - 2025-09-09

#### تغییرات اساسی - بازسازی مخزن و بهبود حرفه‌ای
**این نسخه بازنگری چشمگیری در ساختار مخزن و شیوه ارائه محتوا به‌شمار می‌رود.**

#### افزوده‌شده
- **چارچوب یادگیری ساختاریافته**: اکنون همه صفحات مستندات شامل بخش‌های مقدمه، اهداف یادگیری و نتایج یادگیری هستند
- **سامانه ناوبری**: افزودن پیوندهای درس قبلی/و درس بعدی در سراسر مستندات برای هدایت روند یادگیری
- **راهنمای مطالعه**: فایل جامع study-guide.md شامل اهداف یادگیری، تمرین‌ها و مطالب ارزیابی
- **ارائه حرفه‌ای**: حذف همه نمادهای ایموجی برای بهبود دسترس‌پذیری و ظاهر حرفه‌ای
- **ساختار محتوای بهبودیافته**: سازمان‌دهی و روند مطالب آموزشی بهبود یافته است

#### تغییریافته
- **قالب مستندات**: استانداردسازی همه مستندات با ساختاری یکپارچه و متمرکز بر یادگیری
- **روند ناوبری**: پیاده‌سازی روندی منطقی در میان همه مطالب آموزشی
- **ارائه محتوا**: حذف عناصر تزئینی به‌نفع قالب‌بندی روشن و حرفه‌ای
- **ساختار پیوندها**: به‌روزرسانی همه پیوندهای داخلی برای پشتیبانی از سامانه ناوبری جدید

#### بهبودیافته
- **دسترس‌پذیری**: حذف وابستگی به ایموجی برای سازگاری بهتر با صفحه‌خوان‌ها
- **ظاهر حرفه‌ای**: ارائه‌ای ساده به سبک دانشگاهی، مناسب یادگیری سازمانی
- **تجربه یادگیری**: رویکردی ساختاریافته با اهداف و نتایج روشن برای هر درس
- **سازمان‌دهی محتوا**: روند منطقی بهتر و پیوند میان موضوعات مرتبط

### [v1.0.0] - 2025-09-09

#### انتشار اولیه - مخزن جامع یادگیری AZD

#### افزوده‌شده
- **ساختار اصلی مستندات**
  - مجموعه کامل راهنمای شروع کار
  - مستندات جامع استقرار و آماده‌سازی زیرساخت
  - منابع مفصل عیب‌یابی و راهنماهای اشکال‌زدایی
  - ابزارها و رویه‌های اعتبارسنجی پیش از استقرار

- **بخش شروع کار**
  - مبانی AZD: مفاهیم و اصطلاحات اصلی
  - راهنمای نصب: دستورالعمل‌های راه‌اندازی ویژه هر پلتفرم
  - راهنمای پیکربندی: راه‌اندازی محیط و احراز هویت
  - آموزش نخستین پروژه: یادگیری عملی گام‌به‌گام

- **بخش استقرار و آماده‌سازی زیرساخت**
  - راهنمای استقرار: مستندات کامل گردش کار
  - راهنمای آماده‌سازی زیرساخت: زیرساخت به‌عنوان کد با Bicep
  - بهترین شیوه‌های استقرار در محیط تولید
  - الگوهای معماری چندسرویسی

- **بخش اعتبارسنجی پیش از استقرار**
  - برنامه‌ریزی ظرفیت: اعتبارسنجی دسترس‌پذیری منابع Azure
  - انتخاب SKU: راهنمای جامع سطوح سرویس
  - بررسی‌های پیش از اجرا: اسکریپت‌های اعتبارسنجی خودکار (PowerShell و Bash)
  - ابزارهای برآورد هزینه و برنامه‌ریزی بودجه

- **بخش عیب‌یابی**
  - مشکلات رایج: مسائل پرتکرار و راهکارهای آن‌ها
  - راهنمای اشکال‌زدایی: روش‌های نظام‌مند عیب‌یابی
  - تکنیک‌ها و ابزارهای پیشرفته تشخیص مشکل
  - پایش و بهینه‌سازی عملکرد

- **منابع و مراجع**
  - برگه تقلب فرمان‌ها: مرجع سریع فرمان‌های ضروری
  - واژه‌نامه: تعاریف جامع اصطلاحات و سرواژه‌ها
  - پرسش‌های متداول: پاسخ‌های مفصل به پرسش‌های رایج
  - پیوند به منابع خارجی و ارتباط با جامعه

- **نمونه‌ها و الگوها**
  - نمونه برنامه وب ساده
  - الگوی استقرار وب‌سایت ایستا
  - پیکربندی برنامه کانتینری
  - الگوهای یکپارچه‌سازی پایگاه داده
  - نمونه‌های معماری ریزخدمات
  - پیاده‌سازی توابع بدون سرور

#### ویژگی‌ها
- **پشتیبانی از چند پلتفرم**: راهنماهای نصب و پیکربندی برای Windows، macOS و Linux
- **سطوح مهارتی گوناگون**: محتوای طراحی‌شده برای همه، از دانشجویان تا توسعه‌دهندگان حرفه‌ای
- **تمرکز عملی**: نمونه‌های عملی و سناریوهای دنیای واقعی
- **پوشش جامع**: از مفاهیم پایه تا الگوهای پیشرفته سازمانی
- **رویکرد امنیت‌محور**: بهترین شیوه‌های امنیتی در سراسر محتوا گنجانده شده‌اند
- **بهینه‌سازی هزینه**: راهنمای استقرار مقرون‌به‌صرفه و مدیریت منابع

#### کیفیت مستندات
- **نمونه‌های کد مفصل**: نمونه‌کدهای عملی و آزموده‌شده
- **دستورالعمل‌های گام‌به‌گام**: راهنمایی روشن و کاربردی
- **مدیریت جامع خطا**: عیب‌یابی مشکلات رایج
- **یکپارچه‌سازی بهترین شیوه‌ها**: استانداردها و توصیه‌های صنعت
- **سازگاری نسخه‌ها**: به‌روز با جدیدترین سرویس‌های Azure و قابلیت‌های azd

## بهبودهای آینده برنامه‌ریزی‌شده

### نسخه 3.1.0 (برنامه‌ریزی‌شده)
#### گسترش پلتفرم هوش مصنوعی
- **پشتیبانی از چندین مدل**: الگوهای یکپارچه‌سازی برای Hugging Face، Azure Machine Learning و مدل‌های سفارشی
- **چارچوب‌های عامل هوش مصنوعی**: الگوهایی برای استقرارهای LangChain، Semantic Kernel و AutoGen
- **الگوهای پیشرفته RAG**: گزینه‌های پایگاه داده برداری فراتر از Azure AI Search (Pinecone، Weaviate و غیره)
- **مشاهده‌پذیری هوش مصنوعی**: پایش بهبودیافته عملکرد مدل، میزان استفاده از توکن و کیفیت پاسخ

#### تجربه توسعه‌دهنده
- **افزونه VS Code**: تجربه توسعه یکپارچه AZD و Microsoft Foundry
- **یکپارچه‌سازی GitHub Copilot**: تولید الگوهای AZD با کمک هوش مصنوعی
- **آموزش‌های تعاملی**: تمرین‌های عملی کدنویسی با اعتبارسنجی خودکار برای سناریوهای هوش مصنوعی
- **محتوای ویدئویی**: آموزش‌های ویدئویی مکمل برای یادگیرندگان دیداری، با تمرکز بر استقرارهای هوش مصنوعی

### نسخه 4.0.0 (برنامه‌ریزی‌شده)
#### الگوهای سازمانی هوش مصنوعی
- **چارچوب حاکمیت**: حاکمیت مدل‌های هوش مصنوعی، انطباق و سوابق ممیزی
- **هوش مصنوعی چندمستاجری**: الگوهایی برای ارائه خدمات به چندین مشتری با سرویس‌های هوش مصنوعی ایزوله
- **استقرار هوش مصنوعی لبه‌ای**: یکپارچه‌سازی با Azure IoT Edge و نمونه‌های کانتینر
- **هوش مصنوعی ابر ترکیبی**: الگوهای استقرار چندابری و ترکیبی برای بارهای کاری هوش مصنوعی

#### قابلیت‌های پیشرفته
- **خودکارسازی خط لوله هوش مصنوعی**: یکپارچه‌سازی MLOps با خط لوله‌های Azure Machine Learning
- **امنیت پیشرفته**: الگوهای اعتماد صفر، نقاط پایانی خصوصی و حفاظت پیشرفته در برابر تهدیدها
- **بهینه‌سازی عملکرد**: راهبردهای پیشرفته تنظیم و مقیاس‌پذیری برای برنامه‌های هوش مصنوعی با توان عملیاتی بالا
- **توزیع جهانی**: الگوهای تحویل محتوا و ذخیره‌سازی نهانی لبه‌ای برای برنامه‌های هوش مصنوعی

### نسخه 3.0.0 (برنامه‌ریزی‌شده) - با انتشار فعلی جایگزین شده است
#### افزوده‌های پیشنهادی - اکنون در v3.0.0 پیاده‌سازی شده‌اند
- ✅ **محتوای متمرکز بر هوش مصنوعی**: یکپارچه‌سازی جامع Microsoft Foundry (تکمیل‌شده)
- ✅ **آموزش‌های تعاملی**: آزمایشگاه کارگاه عملی هوش مصنوعی (تکمیل‌شده)
- ✅ **ماژول امنیت پیشرفته**: الگوهای امنیتی ویژه هوش مصنوعی (تکمیل‌شده)
- ✅ **بهینه‌سازی عملکرد**: راهبردهای تنظیم بارهای کاری هوش مصنوعی (تکمیل‌شده)

### نسخه 2.1.0 (برنامه‌ریزی‌شده) - بخشی از آن در نسخه 3.0.0 پیاده‌سازی شده است
#### بهبودهای جزئی - برخی در نسخه فعلی تکمیل شده‌اند
- ✅ **نمونه‌های بیشتر**: سناریوهای استقرار متمرکز بر هوش مصنوعی (تکمیل‌شده)
- ✅ **پرسش‌های متداول گسترده‌تر**: پرسش‌ها و عیب‌یابی ویژه هوش مصنوعی (تکمیل‌شده)
- **یکپارچه‌سازی ابزارها**: راهنماهای بهبودیافته برای یکپارچه‌سازی با IDEها و ویرایشگرها
- ✅ **گسترش نظارت**: الگوهای نظارت و هشداردهی ویژه هوش مصنوعی (تکمیل‌شده)

#### مواردی که برای نسخه‌های آینده برنامه‌ریزی شده‌اند
- **مستندات سازگار با موبایل**: طراحی واکنش‌گرا برای یادگیری با موبایل
- **دسترسی آفلاین**: بسته‌های مستندات قابل‌بارگیری
- **یکپارچه‌سازی پیشرفته IDE**: افزونه VS Code برای گردش‌کارهای AZD + هوش مصنوعی
- **داشبورد جامعه**: معیارهای لحظه‌ای جامعه و پیگیری مشارکت‌ها

## مشارکت در گزارش تغییرات

### گزارش تغییرات
هنگام مشارکت در این مخزن، لطفاً مطمئن شوید که ورودی‌های گزارش تغییرات شامل موارد زیر باشند:

1. **شماره نسخه**: بر اساس نسخه‌بندی معنایی (major.minor.patch)
2. **تاریخ**: تاریخ انتشار یا به‌روزرسانی با قالب YYYY-MM-DD
3. **دسته‌بندی**: افزوده‌شده، تغییر‌یافته، منسوخ‌شده، حذف‌شده، رفع‌شده، امنیتی
4. **شرح روشن**: شرحی مختصر از آنچه تغییر کرده است
5. **ارزیابی تأثیر**: تأثیر تغییرات بر کاربران فعلی

### دسته‌بندی تغییرات

#### افزوده‌شده
- قابلیت‌ها، بخش‌های مستندات یا توانمندی‌های جدید
- نمونه‌ها، الگوها یا منابع آموزشی جدید
- ابزارها، اسکریپت‌ها یا برنامه‌های کمکی جدید

#### تغییر‌یافته
- اصلاحات در قابلیت‌ها یا مستندات موجود
- به‌روزرسانی‌هایی برای بهبود وضوح یا دقت
- بازآرایی محتوا یا ساختار

#### منسوخ‌شده
- قابلیت‌ها یا رویکردهایی که به‌تدریج کنار گذاشته می‌شوند
- بخش‌های مستنداتی که قرار است حذف شوند
- روش‌هایی که جایگزین‌های بهتری دارند

#### حذف‌شده
- قابلیت‌ها، مستندات یا نمونه‌هایی که دیگر کاربردی نیستند
- اطلاعات قدیمی یا رویکردهای منسوخ‌شده
- محتوای تکراری یا ادغام‌شده

#### رفع‌شده
- اصلاح خطاهای موجود در مستندات یا کد
- رفع مسائل یا مشکلات گزارش‌شده
- بهبود دقت یا عملکرد

#### امنیتی
- بهبودها یا اصلاحات مرتبط با امنیت
- به‌روزرسانی بهترین رویه‌های امنیتی
- رفع آسیب‌پذیری‌های امنیتی

### راهنمای نسخه‌بندی معنایی

#### نسخه اصلی (X.0.0)
- تغییرات ناسازگاری که نیازمند اقدام کاربر هستند
- بازآرایی چشمگیر محتوا یا ساختار
- تغییراتی که رویکرد یا روش‌شناسی بنیادین را دگرگون می‌کنند

#### نسخه فرعی (X.Y.0)
- قابلیت‌ها یا محتوای جدید
- بهبودهایی که سازگاری با نسخه‌های پیشین را حفظ می‌کنند
- نمونه‌ها، ابزارها یا منابع بیشتر

#### نسخه اصلاحی (X.Y.Z)
- رفع اشکال‌ها و اصلاحات
- بهبودهای جزئی در محتوای موجود
- شفاف‌سازی‌ها و بهبودهای کوچک

## بازخوردها و پیشنهادهای جامعه

برای بهبود این منبع آموزشی، فعالانه از بازخورد جامعه استقبال می‌کنیم:

### نحوه ارائه بازخورد
- **مسائل GitHub**: گزارش مشکلات یا پیشنهاد بهبودها (از گزارش مسائل ویژه هوش مصنوعی استقبال می‌شود)
- **گفت‌وگوهای Discord**: ایده‌هایتان را مطرح کنید و با جامعه Microsoft Foundry تعامل داشته باشید
- **درخواست‌های ادغام**: بهبودهای مستقیم محتوا را مشارکت دهید، به‌ویژه الگوها و راهنماهای هوش مصنوعی
- **Discord مایکروسافت فاندری**: مشارکت کنید در #کانال Azure برای گفت‌وگوهای AZD + هوش مصنوعی
- **انجمن‌های جامعه**: در گفت‌وگوهای گسترده‌تر توسعه‌دهندگان Azure مشارکت کنید

### دسته‌بندی‌های بازخورد
- **دقت محتوای هوش مصنوعی**: اصلاح اطلاعات مربوط به یکپارچه‌سازی و استقرار سرویس‌های هوش مصنوعی
- **تجربه یادگیری**: پیشنهادهایی برای بهبود روند یادگیری توسعه‌دهندگان هوش مصنوعی
- **محتوای مفقود هوش مصنوعی**: درخواست الگوها، روش‌ها یا نمونه‌های بیشتر برای هوش مصنوعی
- **دسترس‌پذیری**: بهبودهایی متناسب با نیازهای یادگیری گوناگون
- **یکپارچه‌سازی ابزارهای هوش مصنوعی**: پیشنهادهایی برای یکپارچه‌سازی بهتر با گردش‌کار توسعه هوش مصنوعی
- **الگوهای هوش مصنوعی در محیط عملیاتی**: درخواست الگوهای استقرار هوش مصنوعی سازمانی

### تعهد به پاسخ‌گویی
- **پاسخ به مسائل**: برای مشکلات گزارش‌شده، ظرف ۴۸ ساعت
- **درخواست‌های قابلیت**: ارزیابی ظرف یک هفته
- **مشارکت‌های جامعه**: بازبینی ظرف یک هفته
- **مسائل امنیتی**: اولویت فوری با پاسخ‌دهی سریع‌شده

## برنامه نگهداری

### به‌روزرسانی‌های منظم
- **بازبینی‌های ماهانه**: دقت محتوا و اعتبارسنجی پیوندها
- **به‌روزرسانی‌های فصلی**: افزودن و بهبودهای عمده محتوا
- **بازبینی‌های شش‌ماهه**: بازآرایی و بهبود جامع
- **انتشارهای سالانه**: به‌روزرسانی نسخه اصلی همراه با بهبودهای چشمگیر

### نظارت و تضمین کیفیت
- **آزمایش خودکار**: اعتبارسنجی منظم نمونه‌های کد و پیوندها
- **ادغام بازخورد جامعه**: به‌کارگیری منظم پیشنهادهای کاربران
- **به‌روزرسانی‌های فناوری**: هم‌راستایی با جدیدترین سرویس‌های Azure و انتشارهای azd
- **ممیزی‌های دسترس‌پذیری**: بازبینی منظم اصول طراحی فراگیر

## سیاست پشتیبانی نسخه‌ها

### پشتیبانی از نسخه فعلی
- **جدیدترین نسخه اصلی**: پشتیبانی کامل همراه با به‌روزرسانی‌های منظم
- **نسخه اصلی پیشین**: به‌روزرسانی‌های امنیتی و اصلاحات حیاتی به‌مدت ۱۲ ماه
- **نسخه‌های قدیمی**: فقط پشتیبانی جامعه؛ بدون به‌روزرسانی رسمی

### راهنمای مهاجرت
هنگام انتشار نسخه‌های اصلی، موارد زیر را ارائه می‌کنیم:
- **راهنماهای مهاجرت**: دستورالعمل‌های گام‌به‌گام برای گذار
- **یادداشت‌های سازگاری**: جزئیات تغییرات ناسازگاری
- **پشتیبانی ابزارها**: اسکریپت‌ها یا ابزارهای کمکی برای تسهیل مهاجرت
- **پشتیبانی جامعه**: انجمن‌های اختصاصی برای پرسش‌های مربوط به مهاجرت

---

**پیمایش**
- **درس پیشین**: [راهنمای مطالعه](resources/study-guide.md)
- **درس بعدی**: بازگشت به [README اصلی](README.md)

**از تازه‌ترین تغییرات باخبر بمانید**: برای دریافت اعلان درباره انتشارهای جدید و به‌روزرسانی‌های مهم مطالب آموزشی، این مخزن را دنبال کنید.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->