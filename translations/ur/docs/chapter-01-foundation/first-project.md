# آپ کا پہلا پروجیکٹ - عملی رہنما

**بابوں میں نیویگیشن:**
- **📚 کورس کا ہوم پیج**: [ابتدائی افراد کے لیے AZD](../../README.md)
- **📖 موجودہ باب**: باب 1 - بنیاد اور فوری آغاز
- **⬅️ پچھلا**: [انسٹالیشن اور سیٹ اپ](installation.md)
- **➡️ اگلا**: [اپنی ایپ لائیں](bring-your-own-app.md)
- **🚀 اگلا باب**: [باب 2: AI-مرکوز ڈیولپمنٹ](../chapter-02-ai-development/microsoft-foundry-integration.md)

## تعارف

اپنے پہلے Azure Developer CLI پروجیکٹ میں خوش آمدید! آپ ایک ٹو ڈو ایپلیکیشن تعینات کریں گے جس میں React فرنٹ اینڈ، Node.js API، اور Azure Cosmos DB شامل ہیں۔ ٹیمپلیٹ کا تاریخی نام برقرار ہے `todo-nodejs-mongo`؛ اس کا موجودہ انفراسٹرکچر Cosmos DB for NoSQL استعمال کرتا ہے، اس لیے ڈاؤن لوڈ کی گئی README دیکھیں اور `infra/` نام سے ڈیٹابیس API کا اندازہ نہ لگائیں۔

> جائزہ لیا گیا `azd 1.37.2` اور نومبر 2026 میں عوامی ٹیمپلیٹ کے مطابق۔ ذیل کی مثالوں میں Bash استعمال کیا گیا ہے؛ JSON نکالنے کے لیے `jq`کی بھی ضرورت ہے۔ Azure تعیناتیوں پر لاگت آتی ہے، اور اس جائزے کے دوران انہیں انجام نہیں دیا گیا۔

> **آرکائیو شدہ ٹیمپلیٹ کا نوٹس (2026-12-10):** بیرونی `todo-*` ریپوزٹریز
> جو اس تاریخی رہنمائی میں استعمال ہوئی ہیں، اب آرکائیو ہو چکی ہیں۔ ان کے انحصار کی/رن ٹائم
> مطابقت کی تصدیق اس کورس کے موجودہ نمونہ ٹیسٹوں سے نہیں کی گئی ہے۔ اگر آپ ایک
> برقرار رکھے گئے پہلے ڈیپلائمنٹ کا طریقہ چاہتے ہیں تو
> [مقامی Flask API کی رہنمائی](../../examples/container-app/simple-flask-api/README.md).
> کی پیروی کریں۔ ذیل میں دی گئی پرانی ٹیمپلیٹ کمانڈز کو موجودہ تجویز کردہ طریقہ نہ سمجھیں۔

## سیکھنے کے اہداف

اس ٹیوٹوریل کو مکمل کرنے کے بعد، آپ یہ کر سکیں گے:
- ٹیمپلیٹس استعمال کرتے ہوئے azd پروجیکٹ کی ابتدا کے عمل میں مہارت حاصل کرنا
- Azure Developer CLI پروجیکٹ کی ساخت اور کنفیگریشن فائلوں کو سمجھنا
- انفراسٹرکچر کی فراہمی سمیت ایپلیکیشن کی مکمل تعیناتی کرنا
- ایپلیکیشن کی اپ ڈیٹس اور دوبارہ تعیناتی کی حکمتِ عملیوں پر عمل کرنا
- ڈیولپمنٹ اور اسٹیجنگ کے لیے متعدد ماحول کا انتظام کرنا
- وسائل کی صفائی اور لاگت کے انتظام کے طریقے اپنانا

## سیکھنے کے نتائج

مکمل کرنے کے بعد، آپ یہ کر سکیں گے:
- ٹیمپلیٹس سے azd پروجیکٹس خود شروع اور کنفیگر کرنا
- azd پروجیکٹ کی ساخت میں مؤثر طور پر کام کرنا اور اس میں تبدیلیاں کرنا
- واحد کمانڈز استعمال کرکے مکمل اسٹیک والی ایپلیکیشنز Azure پر تعینات کرنا
- تعیناتی کے عام مسائل اور توثیق کے مسائل حل کرنا
- تعیناتی کے مختلف مراحل کے لیے متعدد Azure ماحول کا انتظام کرنا
- ایپلیکیشن اپ ڈیٹس کے لیے مسلسل تعیناتی کے ورک فلو نافذ کرنا

## شروع کریں

### شرائط کی فہرست
- ✅ Azure Developer CLI انسٹال ہے ([انسٹالیشن کی رہنمائی](installation.md))
- ✅ AZD کی توثیق مکمل ہے، بذریعہ `azd auth login`
- ✅ آپ کے سسٹم پر Git انسٹال ہے
- ✅ Node.js 22 LTS (یا ڈاؤن لوڈ کیے گئے ٹیمپلیٹ کے لیے درکار کوئی معاون ورژن)
- ✅ Visual Studio Code (تجویز کردہ)

آگے بڑھنے سے پہلے، ریپوزٹری کی جڑ سے سیٹ اپ کی توثیق کرنے والا ٹول چلائیں:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### اپنے سیٹ اپ کی تصدیق کریں
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### اختیاری Azure CLI توثیق کی تصدیق کریں

```bash
az account show
```

### Node.js ورژن چیک کریں
```bash
node --version
```

## مرحلہ 1: ٹیمپلیٹ منتخب کرکے ابتدا کریں

آئیے ایک مقبول ٹو ڈو ایپلیکیشن ٹیمپلیٹ سے آغاز کریں، جس میں React فرنٹ اینڈ اور Node.js API بیک اینڈ شامل ہیں۔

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

### ابھی کیا ہوا؟
- ٹیمپلیٹ کا کوڈ آپ کی مقامی ڈائریکٹری میں ڈاؤن لوڈ کیا
- سروس کی تعریفوں والی ایک `azure.yaml` فائل بنائی
- انفراسٹرکچر کوڈ `infra/` ڈائریکٹری میں ترتیب دیا
- ماحول کی کنفیگریشن بنائی

## مرحلہ 2: پروجیکٹ کی ساخت دیکھیں

آئیے دیکھتے ہیں کہ azd نے ہمارے لیے کیا بنایا ہے:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

آپ کو یہ نظر آنا چاہیے:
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

### سمجھنے کے لیے اہم فائلیں

**azure.yaml** - آپ کے azd پروجیکٹ کا مرکزی حصہ:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - انفراسٹرکچر کی تعریف:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## مرحلہ 3: اپنے پروجیکٹ کو حسبِ ضرورت بنائیں (اختیاری)

تعیناتی سے پہلے، آپ ایپلیکیشن کو اپنی ضرورت کے مطابق بنا سکتے ہیں:

### فرنٹ اینڈ میں ترمیم کریں
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

ایک سادہ تبدیلی کریں:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### ماحول کے متغیرات کنفیگر کریں
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

یہ دو حسبِ ضرورت اقدار صرف مقامی اسٹوریج کا مظاہرہ کرتی ہیں۔ اسٹاک ٹیمپلیٹ انہیں استعمال نہیں کرتا `WEBSITE_TITLE` یا `API_VERSION`، اس لیے ان سے ایپ تبدیل نہیں ہوتی۔ اوپر کی واضح سورس ترمیم دکھائے جانے والے عنوان کو بدلتی ہے۔

## مرحلہ 4: Azure پر تعینات کریں

اب دلچسپ مرحلہ ہے - ہر چیز Azure پر تعینات کریں!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### تعیناتی کے دوران کیا ہو رہا ہے؟

ورک فلو انفراسٹرکچر فراہم کرتا اور/کوڈ پیکج کرتا ہے۔ درست ترتیب کو حسبِ ضرورت بنایا جا سکتا ہے `workflows.up` میں `azure.yaml`؛ یہ ٹیمپلیٹ پہلے provision اور پھر deploy کی ترتیب بتاتا ہے۔ ہر ٹیمپلیٹ میں مراحل کی ایک ہی ترتیب فرض نہ کریں۔

### متوقع آؤٹ پٹ
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## مرحلہ 5: اپنی ایپلیکیشن آزمائیں

### اپنی ایپلیکیشن تک رسائی حاصل کریں
تعیناتی کے آؤٹ پٹ میں دیے گئے URL پر کلک کریں، یا کسی بھی وقت اسے حاصل کریں:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### ٹو ڈو ایپ آزمائیں
1. **ٹو ڈو آئٹم شامل کریں** - "Add Todo" پر کلک کریں اور ایک کام درج کریں
2. **مکمل ہونے کی نشان دہی کریں** - مکمل شدہ آئٹمز پر نشان لگائیں
3. **آئٹمز حذف کریں** - ایسے ٹو ڈوز ہٹائیں جن کی اب ضرورت نہیں

### اپنی ایپلیکیشن کی نگرانی کریں
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ اپنی تعیناتی کی تصدیق کریں

آگے بڑھنے سے پہلے، اس مختصر فہرست پر عمل کرکے تصدیق کریں کہ سب کچھ واقعی کام کر رہا ہے—یہ نہ سمجھیں کہ "تعیناتی کامیاب" ہونے کا مطلب ہے کہ "ایپ کام کرتی ہے":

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

**تعیناتی کی تصدیق تب ہوتی ہے جب:**
- ✅ `azd show` قابلِ رسائی اینڈ پوائنٹ URL دکھاتا ہے
- ✅ URL آپ کے براؤزر میں بغیر کسی خرابی کے کھلتا ہے
- ✅ بنیادی خصوصیات کام کرتی ہیں (شامل کریں/مکمل کریں/ٹو ڈو حذف کریں)
- ✅ `azd monitor --logs` درخواستیں موصول ہونے کی اطلاع دیتا ہے اور کوئی غیر متوقع خرابی نہیں ہوتی

اگر کوئی جانچ ناکام ہو تو یہاں جائیں: [باب 7: مسائل کا حل](../chapter-07-troubleshooting/README.md).

## مرحلہ 6: تبدیلیاں کرکے دوبارہ تعینات کریں

آئیے ایک تبدیلی کرتے ہیں اور دیکھتے ہیں کہ اسے اپ ڈیٹ کرنا کتنا آسان ہے:

### API میں ترمیم کریں
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

ایک حسبِ ضرورت جوابی ہیڈر شامل کریں:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### صرف کوڈ کی تبدیلیاں تعینات کریں
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## مرحلہ 7: متعدد ماحول کا انتظام کریں

پروڈکشن سے پہلے تبدیلیوں کی جانچ کے لیے اسٹیجنگ ماحول بنائیں:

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

### ماحول کا موازنہ
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## مرحلہ 8: وسائل کی صفائی کریں

تجربہ مکمل ہونے پر، جاری اخراجات سے بچنے کے لیے صفائی کریں:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## روایتی ایپ بمقابلہ AI سے چلنے والی ایپ: ایک جیسا ورک فلو

آپ نے ابھی ایک روایتی ویب ایپلیکیشن تعینات کی ہے۔ لیکن اگر آپ AI سے چلنے والی ایپ تعینات کرنا چاہیں تو؟ مثلاً Microsoft Foundry Models سے تقویت یافتہ چیٹ ایپلیکیشن؟

اچھی خبر یہ ہے کہ: **ورک فلو یکساں ہے.**

| مرحلہ | روایتی ٹو ڈو ایپ | AI چیٹ ایپ |
|------|-----------------|-------------|
| ابتدا کریں (خالی ڈائریکٹری) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| توثیق کریں | `azd auth login` | `azd auth login` |
| تعینات کریں | `azd up` | `azd up` |
| نگرانی کریں | `azd monitor` | `azd monitor` |
| صفائی کریں | `azd down --force --purge` | `azd down --force --purge` |

لائف سائیکل کی کمانڈز یکساں ہیں، لیکن پیشگی تقاضے مختلف ہوتے ہیں۔ AI ٹیمپلیٹ میں ماڈل تک رسائی، علاقائی کوٹہ، ڈیٹا داخل کرنا، اور اضافی کنفیگریشن درکار ہو سکتی ہے۔ تعیناتی سے پہلے اس کی README پڑھیں؛ `azd up` غائب اجازتیں یا کوٹہ فراہم نہیں کر سکتا۔

یہ azd کا بنیادی اصول ہے: **ایک ورک فلو، ہر قسم کا ورک لوڈ.** اس ٹیوٹوریل میں آپ نے جو مہارتیں سیکھی ہیں—ابتدا کرنا، تعینات کرنا، نگرانی کرنا، دوبارہ تعینات کرنا، اور صفائی کرنا—وہ AI ایپلیکیشنز اور ایجنٹس پر بھی یکساں طور پر لاگو ہوتی ہیں۔

---

## آپ نے کیا سیکھا

مبارک ہو! آپ نے کامیابی سے یہ کام کیے ہیں:
- ✅ ٹیمپلیٹ سے azd پروجیکٹ شروع کیا
- ✅ پروجیکٹ کی ساخت اور اہم فائلیں دیکھیں
- ✅ Azure پر مکمل اسٹیک والی ایپلیکیشن تعینات کی
- ✅ کوڈ میں تبدیلیاں کرکے دوبارہ تعینات کیا
- ✅ متعدد ماحول کا انتظام کیا
- ✅ وسائل کی صفائی کی

## 🎯 مہارت کی توثیق کی مشقیں

### مشق 1: ایک مختلف ٹیمپلیٹ تعینات کریں (15 منٹ)
**مقصد**: azd init اور تعیناتی کے ورک فلو میں مہارت کا مظاہرہ کریں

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

**کامیابی کے معیار:**
- [ ] ایپلیکیشن بغیر کسی خرابی کے تعینات ہو
- [ ] براؤزر میں ایپلیکیشن کے URL تک رسائی ممکن ہو
- [ ] ایپلیکیشن درست طور پر کام کرے (شامل کرنا/ٹو ڈوز ہٹانا)
- [ ] تمام وسائل کامیابی سے صاف کیے گئے ہوں

### مشق 2: کنفیگریشن حسبِ ضرورت بنائیں (20 منٹ)
**مقصد**: مقامی ماحول کی قدریں محفوظ کرنے کی مشق کریں، اور انہیں رن ٹائم کنفیگریشن نہ سمجھیں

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

**کامیابی کے معیار:**
- [ ] حسبِ ضرورت ماحول کامیابی سے بنایا گیا ہو
- [ ] ماحول کے متغیرات سیٹ کیے جا سکیں اور دوبارہ حاصل کیے جا سکیں
- [ ] `azd env get-value APP_TITLE` پرنٹ کرتا ہے `My Custom Todo App`
- [ ] یہ وضاحت کر سکیں کہ یہ قدریں اسٹاک ایپ کو کیوں نہیں بدلتی، جب تک کوڈ/یا انفراسٹرکچر انہیں استعمال نہ کرے

### مشق 3: متعدد ماحول کا ورک فلو (25 منٹ)
**مقصد**: ماحول کے انتظام اور تعیناتی کی حکمتِ عملیوں میں مہارت حاصل کریں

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

**کامیابی کے معیار:**
- [ ] مختلف کنفیگریشنز کے ساتھ دو ماحول بنائے گئے ہوں
- [ ] دونوں ماحول کامیابی سے تعینات کیے گئے ہوں
- [ ] ماحول کے درمیان سوئچ کر سکیں، استعمال کرتے ہوئے `azd env select`
- [ ] ماحول کے متغیرات دونوں ماحول میں مختلف ہوں
- [ ] دونوں ماحول کامیابی سے صاف کیے گئے ہوں

## 📊 آپ کی پیش رفت

**صرف کیا گیا وقت**: ~60-90 منٹ  
**حاصل کردہ مہارتیں**:
- ✅ ٹیمپلیٹ پر مبنی پروجیکٹ کی ابتدا
- ✅ Azure وسائل کی فراہمی
- ✅ ایپلیکیشن کی تعیناتی کے ورک فلو
- ✅ ماحول کا انتظام
- ✅ کنفیگریشن کا انتظام
- ✅ وسائل کی صفائی اور لاگت کا انتظام

**اگلا مرحلہ**: اب آپ تیار ہیں [کنفیگریشن گائیڈ](../chapter-03-configuration/configuration.md) اعلیٰ درجے کے کنفیگریشن طریقے سیکھنے کے لیے!

## عام مسائل کا حل

### توثیق کی خرابیاں
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### تعیناتی کی ناکامیاں
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### وسائل کے ناموں میں ٹکراؤ
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### پورٹ/نیٹ ورک کے مسائل
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## اگلے مراحل

اب جب کہ آپ نے اپنا پہلا پروجیکٹ مکمل کر لیا ہے، ان اعلیٰ درجے کے موضوعات کو دیکھیں:

### 1. انفراسٹرکچر حسبِ ضرورت بنائیں
- [کوڈ کے طور پر انفراسٹرکچر](../chapter-04-infrastructure/provisioning.md)
- [ڈیٹابیس کا انفراسٹرکچر شامل کریں](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. CI ترتیب دیں/CD
- [تعیناتی کی رہنمائی](../chapter-04-infrastructure/deployment-guide.md) - مکمل CI/CD ورک فلو
- [Azure Developer CLI کی دستاویزات](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - پائپ لائن کی کنفیگریشن

### 3. پروڈکشن کے بہترین طریقے
- [تعیناتی کی رہنمائی](../chapter-04-infrastructure/deployment-guide.md) - سیکیورٹی، کارکردگی، اور نگرانی

### 4. مزید ٹیمپلیٹس دیکھیں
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

## اضافی وسائل

### تعلیمی مواد
- [Azure Developer CLI کی دستاویزات](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### کمیونٹی اور معاونت
- [Azure Developer CLI کا GitHub](https://github.com/Azure/azure-dev)
- [Azure Developer Community](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### ٹیمپلیٹس اور مثالیں
- [سرکاری ٹیمپلیٹ گیلری](https://azure.github.io/awesome-azd/)
- [کمیونٹی کی جانب سے ٹیمپلیٹ کی شراکتیں](https://github.com/Azure/awesome-azd)
- [ٹو ڈو ٹیمپلیٹ کا ماخذ](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**اپنا پہلا azd پروجیکٹ مکمل کرنے پر مبارک ہو!** اب آپ اعتماد کے ساتھ Azure پر شاندار ایپلیکیشنز بنانے اور تعینات کرنے کے لیے تیار ہیں۔

---

**بابوں میں نیویگیشن:**
- **📚 کورس کا ہوم پیج**: [ابتدائی افراد کے لیے AZD](../../README.md)
- **📖 موجودہ باب**: باب 1 - بنیاد اور فوری آغاز
- **⬅️ پچھلا**: [انسٹالیشن اور سیٹ اپ](installation.md)
- **➡️ اگلا**: [اپنی ایپ لائیں](bring-your-own-app.md)
- **🚀 اگلا باب**: [باب 2: AI-مرکوز ڈیولپمنٹ](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->