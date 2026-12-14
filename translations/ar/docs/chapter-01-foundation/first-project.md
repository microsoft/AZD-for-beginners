# مشروعك الأول - درس عملي

**التنقل بين الفصول:**
- **📚 الصفحة الرئيسية للدورة**: [AZD للمبتدئين](../../README.md)
- **📖 الفصل الحالي**: الفصل 1 - الأساسيات والبدء السريع
- **⬅️ السابق**: [التثبيت والإعداد](installation.md)
- **➡️ التالي**: [استخدام تطبيقك الخاص](bring-your-own-app.md)
- **🚀 الفصل التالي**: [الفصل 2: التطوير بالذكاء الاصطناعي أولاً](../chapter-02-ai-development/microsoft-foundry-integration.md)

## مقدمة

مرحباً بك في أول مشروع لك باستخدام Azure Developer CLI! ستَنشر تطبيق مهام يتضمن واجهة React أمامية وواجهة API باستخدام Node.js وAzure Cosmos DB. يحتفظ القالب بالاسم التاريخي `todo-nodejs-mongo`؛ وتستخدم بنيته التحتية الحالية Cosmos DB for NoSQL، لذا راجع ملف README الذي تم تنزيله و `infra/` بدلاً من استنتاج واجهة قاعدة البيانات من الاسم.

> تمت المراجعة بالاستناد إلى `azd 1.37.2` والمستودع العام للقالب في نوفمبر 2026. تستخدم الأمثلة أدناه Bash؛ كما يتطلب استخراج JSON `jq`. تتحمل عمليات النشر على Azure رسوماً، ولم تُنفذ أثناء هذه المراجعة.

> **إشعار بشأن القالب المؤرشف (2026-12-10):** المستودعات الخارجية `todo-*` المستودعات
> المستخدمة في هذا الشرح التاريخي مؤرشفة الآن. لم يتم التحقق من توافق/وقت تشغيل التبعيات
> مع الاختبارات الحالية للنماذج في هذه الدورة. للحصول على
> أول عملية نشر معتمدة، اتبع
> [شرح واجهة Flask API المحلية](../../examples/container-app/simple-flask-api/README.md).
> لا تعتبر أوامر القالب الأقدم أدناه المسار الموصى به حالياً.

## أهداف التعلم

بعد إكمال هذا الدرس، ستتمكن من:
- إتقان سير عمل تهيئة مشاريع azd باستخدام القوالب
- فهم بنية مشروع Azure Developer CLI وملفات التكوين
- تنفيذ نشر كامل للتطبيق على Azure مع توفير البنية التحتية
- تطبيق استراتيجيات تحديث التطبيق وإعادة نشره
- إدارة بيئات متعددة للتطوير والتجهيز
- تطبيق ممارسات تنظيف الموارد وإدارة التكاليف

## نواتج التعلم

عند إكمال هذا الدرس، ستتمكن من:
- تهيئة مشاريع azd وضبط إعداداتها من القوالب بصورة مستقلة
- استكشاف بنية مشاريع azd وتعديلها بفعالية
- نشر تطبيقات متكاملة على Azure باستخدام أوامر مفردة
- استكشاف أخطاء النشر الشائعة ومشكلات المصادقة وإصلاحها
- إدارة بيئات Azure متعددة لمراحل النشر المختلفة
- تطبيق سير عمل النشر المستمر لتحديثات التطبيق

## البدء

### قائمة التحقق من المتطلبات الأساسية
- ✅ تثبيت Azure Developer CLI ([دليل التثبيت](installation.md))
- ✅ إكمال المصادقة في AZD باستخدام `azd auth login`
- ✅ تثبيت Git على نظامك
- ✅ Node.js 22 LTS (أو إصدار مدعوم يتطلبه القالب الذي تم تنزيله)
- ✅ Visual Studio Code (موصى به)

قبل المتابعة، شغّل أداة التحقق من الإعداد من جذر المستودع:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### التحقق من إعدادك
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### التحقق من مصادقة Azure CLI الاختيارية

```bash
az account show
```

### التحقق من إصدار Node.js
```bash
node --version
```

## الخطوة 1: اختيار قالب وتهيئته

لنبدأ بقالب تطبيق مهام شائع يتضمن واجهة React أمامية وواجهة خلفية لـ API باستخدام Node.js.

```bash
# Browse available templates
azd template list

# Initialize the todo app template
mkdir my-first-azd-app
cd my-first-azd-app
azd init --template todo-nodejs-mongo .

# Follow the prompts:
# - Enter an environment name: "dev"
# - Choose a subscription (if you have multiple)
# - Choose a region: "East US 2" (or your preferred region)
```

### ما الذي حدث للتو؟
- تم تنزيل شيفرة القالب إلى الدليل المحلي
- تم إنشاء ملف `azure.yaml` يحتوي على تعريفات الخدمات
- تم إعداد شيفرة البنية التحتية في الدليل `infra/` الدليل
- تم إنشاء تكوين للبيئة

## الخطوة 2: استكشاف بنية المشروع

لنلقِ نظرة على ما أنشأه azd لنا:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

ينبغي أن ترى:
```
my-first-azd-app/
├── .azure/
│   ├── config.json              # Selected local environment
│   └── dev/                     # Environment-specific files
├── .devcontainer/               # Development container config
├── .github/workflows/           # GitHub Actions CI/CD
├── .vscode/                     # VS Code settings
├── infra/                       # Infrastructure as code (Bicep)
│   ├── main.bicep              # Main infrastructure template
│   ├── main.parameters.json     # Parameters for deployment
│   └── app/                    # Application infrastructure modules
├── src/
│   ├── api/                    # Node.js backend API
│   │   ├── src/               # API source code
│   │   └── package.json       # Node.js dependencies
│   └── web/                   # React frontend
│       ├── src/               # React source code
│       └── package.json       # React dependencies
├── azure.yaml                  # azd project configuration
└── README.md                   # Project documentation
```

### الملفات الأساسية التي ينبغي فهمها

**azure.yaml** - جوهر مشروع azd:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - تعريف البنية التحتية:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## الخطوة 3: تخصيص مشروعك (اختياري)

قبل النشر، يمكنك تخصيص التطبيق:

### تعديل الواجهة الأمامية
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

أجرِ تغييراً بسيطاً:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### تكوين متغيرات البيئة
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

توضح هاتان القيمتان المخصصتان التخزين المحلي فقط. لا يستخدم القالب الأصلي `WEBSITE_TITLE` أو `API_VERSION`؛ لذا لا تؤثران في التطبيق. أما تعديل الشيفرة صراحةً أعلاه فيغيّر العنوان المعروض.

## الخطوة 4: النشر على Azure

والآن إلى الجزء المشوق - نشر كل شيء على Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### ما الذي يحدث أثناء النشر؟

توفر العملية البنية التحتية وتجهز الحزم، ثم/تنشر الشيفرة. يمكن تخصيص الترتيب الدقيق عبر `workflows.up` في `azure.yaml`؛ ويحدد هذا القالب التوفير ثم النشر. لا تفترض وجود ترتيب موحد للمراحل في جميع القوالب.

### المخرجات المتوقعة
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## الخطوة 5: اختبار تطبيقك

### الوصول إلى تطبيقك
انقر على عنوان URL الوارد في مخرجات النشر، أو احصل عليه في أي وقت:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### اختبار تطبيق المهام
1. **إضافة عنصر مهمة** - انقر على "Add Todo" وأدخل مهمة
2. **وضع علامة «مكتمل»** - حدد المهام المكتملة
3. **حذف العناصر** - أزل المهام التي لم تعد بحاجة إليها

### مراقبة تطبيقك
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ التحقق من النشر

قبل المتابعة، نفّذ قائمة التحقق السريعة هذه للتأكد من أن كل شيء يعمل فعلاً—لا تفترض أن «نجاح النشر» يعني أن «التطبيق يعمل»:

```bash
# 1. Confirm the endpoint exists and is reachable
azd show

# 2. Smoke-test the endpoint (expects HTTP 200)
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
curl --fail --show-error --location "$WEB_URL"

# 3. Test the API's actual list route (the template has no /health route)
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail --show-error "$API_URL/lists"
```

**يُتحقق من النشر عندما:**
- ✅ `azd show` يعرض عنوان URL لنقطة نهاية يمكن الوصول إليها
- ✅ يفتح عنوان URL في متصفحك دون أخطاء
- ✅ تعمل الميزات الأساسية (إضافة/إكمال/حذف مهمة)
- ✅ `azd monitor --logs` يعرض وصول الطلبات دون أخطاء غير متوقعة

إذا لم يجتز أي فحص، فانتقل إلى [الفصل 7: استكشاف الأخطاء وإصلاحها](../chapter-07-troubleshooting/README.md).

## الخطوة 6: إجراء تغييرات وإعادة النشر

لنجري تغييراً ونرَ مدى سهولة التحديث:

### تعديل واجهة API
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

إضافة ترويسة استجابة مخصصة:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### نشر تغييرات الشيفرة فقط
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## الخطوة 7: إدارة بيئات متعددة

أنشئ بيئة تجهيز لاختبار التغييرات قبل الإنتاج:

```bash
# Create a new staging environment
azd env new staging

# Deploy to staging
azd up

# Switch back to dev environment
azd env select dev

# List all environments
azd env list
```

### مقارنة البيئات
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## الخطوة 8: تنظيف الموارد

عند الانتهاء من التجربة، نظّف الموارد لتجنب استمرار الرسوم:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## التطبيق التقليدي مقابل التطبيق المدعوم بالذكاء الاصطناعي: سير العمل نفسه

لقد نشرت للتو تطبيق ويب تقليدياً. لكن ماذا لو أردت نشر تطبيق مدعوم بالذكاء الاصطناعي بدلاً منه—مثل تطبيق دردشة يعتمد على Microsoft Foundry Models؟

والخبر السار: **سير العمل متطابق.**

| الخطوة | تطبيق المهام التقليدي | تطبيق دردشة بالذكاء الاصطناعي |
|------|-----------------|-------------|
| التهيئة (دليل فارغ) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| المصادقة | `azd auth login` | `azd auth login` |
| النشر | `azd up` | `azd up` |
| المراقبة | `azd monitor` | `azd monitor` |
| التنظيف | `azd down --force --purge` | `azd down --force --purge` |

أوامر دورة الحياة واحدة، لكن المتطلبات الأساسية تختلف. قد يتطلب قالب الذكاء الاصطناعي الوصول إلى النماذج، وحصة إقليمية، واستيعاب البيانات، وتكويناً إضافياً. اقرأ ملف README الخاص به قبل النشر؛ `azd up` لا يمكنه توفير الأذونات أو الحصة المفقودة.

هذا هو المبدأ الأساسي لـ azd: **سير عمل واحد، وأي عبء عمل.** تنطبق المهارات التي مارستها في هذا الدرس—التهيئة والنشر والمراقبة وإعادة النشر والتنظيف—بالقدر نفسه على تطبيقات الذكاء الاصطناعي ووكلائه.

---

## ما تعلمته

تهانينا! لقد أنجزت بنجاح:
- ✅ تهيئة مشروع azd باستخدام قالب
- ✅ استكشاف بنية المشروع والملفات الأساسية
- ✅ نشر تطبيق متكامل على Azure
- ✅ إجراء تغييرات على الشيفرة وإعادة النشر
- ✅ إدارة بيئات متعددة
- ✅ تنظيف الموارد

## 🎯 تمارين التحقق من المهارات

### التمرين 1: نشر قالب مختلف (15 دقيقة)
**الهدف**: إثبات إتقان سير عمل azd init والنشر

```bash
# Try Python + MongoDB stack
mkdir todo-python && cd todo-python
azd init --template todo-python-mongo .
azd up

# Verify deployment
azd show
curl --fail "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Clean up
azd down --force --purge
```

**معايير النجاح:**
- [ ] نشر التطبيق دون أخطاء
- [ ] إمكانية الوصول إلى عنوان URL للتطبيق عبر المتصفح
- [ ] عمل التطبيق على النحو الصحيح (إضافة/إزالة المهام)
- [ ] تنظيف جميع الموارد بنجاح

### التمرين 2: تخصيص التكوين (20 دقيقة)
**الهدف**: التدرب على تخزين قيم البيئة محلياً دون الخلط بينها وبين تكوين وقت التشغيل

```bash
# Return to your original my-first-azd-app directory first

# Create custom environment
azd env new custom-config

# Set custom variables
azd env set APP_TITLE "My Custom Todo App"
azd env set API_VERSION "2.0.0"
azd env set ENABLE_DEBUG "true"

# Verify variables
azd env get-values | grep APP_TITLE

# Check one value exactly; expected: My Custom Todo App
azd env get-value APP_TITLE
```

**معايير النجاح:**
- [ ] إنشاء البيئة المخصصة بنجاح
- [ ] تعيين متغيرات البيئة وإمكانية استرجاعها
- [ ] `azd env get-value APP_TITLE` يعرض `My Custom Todo App`
- [ ] القدرة على شرح سبب عدم تغيير هذه القيم للتطبيق الأصلي ما لم تستهلكها الشيفرة/أو البنية التحتية

### التمرين 3: سير عمل متعدد البيئات (25 دقيقة)
**الهدف**: إتقان إدارة البيئات واستراتيجيات النشر

```bash
# Create dev environment
azd env new dev-$(whoami)
azd env set ENVIRONMENT_TYPE dev
azd env set LOG_LEVEL debug
azd up

# Note dev URL
DEV_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Dev: $DEV_URL"

# Create staging environment
azd env new staging-$(whoami)
azd env set ENVIRONMENT_TYPE staging
azd env set LOG_LEVEL info
azd up

# Note staging URL
STAGING_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Staging: $STAGING_URL"

# Compare environments
azd env list

# Test both environments
curl --fail "$DEV_URL"
curl --fail "$STAGING_URL"

# Clean up both
azd env select dev-$(whoami) && azd down --force --purge
azd env select staging-$(whoami) && azd down --force --purge
```

**معايير النجاح:**
- [ ] إنشاء بيئتين بإعدادات مختلفة
- [ ] نشر كلتا البيئتين بنجاح
- [ ] القدرة على التبديل بين البيئات باستخدام `azd env select`
- [ ] اختلاف متغيرات البيئة بين البيئتين
- [ ] تنظيف كلتا البيئتين بنجاح

## 📊 تقدمك

**الوقت المستثمَر**: ~60-90 دقيقة  
**المهارات المكتسبة**:
- ✅ تهيئة المشاريع اعتماداً على القوالب
- ✅ توفير موارد Azure
- ✅ سير عمل نشر التطبيقات
- ✅ إدارة البيئات
- ✅ إدارة التكوين
- ✅ تنظيف الموارد وإدارة التكاليف

**المستوى التالي**: أنت مستعد لـ [دليل التكوين](../chapter-03-configuration/configuration.md) لتعلم أنماط التكوين المتقدمة!

## استكشاف المشكلات الشائعة وإصلاحها

### أخطاء المصادقة
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### إخفاقات النشر
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### تعارض أسماء الموارد
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### المنفذ/مشكلات الشبكة
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## الخطوات التالية

بعد إكمال مشروعك الأول، استكشف هذه الموضوعات المتقدمة:

### 1. تخصيص البنية التحتية
- [البنية التحتية بصفتها شيفرة](../chapter-04-infrastructure/provisioning.md)
- [إضافة بنية تحتية لقاعدة بيانات](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. إعداد CI/وCD
- [دليل النشر](../chapter-04-infrastructure/deployment-guide.md) - مسارات عمل CI/وCD متكاملة
- [وثائق Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - تكوين مسار العمل

### 3. أفضل ممارسات الإنتاج
- [دليل النشر](../chapter-04-infrastructure/deployment-guide.md) - الأمان والأداء والمراقبة

### 4. استكشاف المزيد من القوالب
```bash
# Browse templates by category
azd template list --filter web
azd template list --filter api
azd template list --filter database

# Try different technology stacks
# Choose ONE in a new empty directory, not all three in the same project
azd init --template todo-python-mongo .
# azd init --template todo-csharp-sql .
# azd init --template todo-java-mongo .
```

## موارد إضافية

### مواد تعليمية
- [وثائق Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [مركز بنية Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [إطار عمل Azure Well-Architected](https://learn.microsoft.com/en-us/azure/well-architected/)

### المجتمع والدعم
- [مستودع Azure Developer CLI على GitHub](https://github.com/Azure/azure-dev)
- [مجتمع Azure Developer](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### القوالب والأمثلة
- [معرض القوالب الرسمي](https://azure.github.io/awesome-azd/)
- [مساهمات المجتمع بالقوالب](https://github.com/Azure/awesome-azd)
- [مصدر قالب المهام](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**تهانينا على إكمال مشروعك الأول باستخدام azd!** أنت الآن مستعد لبناء تطبيقات رائعة ونشرها على Azure بثقة.

---

**التنقل بين الفصول:**
- **📚 الصفحة الرئيسية للدورة**: [AZD للمبتدئين](../../README.md)
- **📖 الفصل الحالي**: الفصل 1 - الأساسيات والبدء السريع
- **⬅️ السابق**: [التثبيت والإعداد](installation.md)
- **➡️ التالي**: [استخدام تطبيقك الخاص](bring-your-own-app.md)
- **🚀 الفصل التالي**: [الفصل 2: التطوير بالذكاء الاصطناعي أولاً](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->