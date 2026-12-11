# 4. سانچے کو ترتیب دیں

> [!TIP]
> **اس ماڈیول کے اختتام تک، آپ یہ کر سکیں گے:**

    - [ ] Explain the purpose and structure of `azure.yaml`
    - [ ] Distinguish application services, infrastructure parameters, and lifecycle hooks
    - [ ] Configure the selected environment using inputs supported by the template
    - [ ] **Lab 4:** Review a configuration change before provisioning it

---

## 1. اصل سانچے سے آغاز کریں

کھولیں [`azure.yaml` Get Started with AI Agents میں](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/azure.yaml) اس ذخیرے میں جسے آپ نے ابتدا میں تیار کیا ہے۔ اصل سانچہ اس ورکشاپ سے آزادانہ طور پر تبدیل ہو سکتا ہے۔ درج ذیل **اقتباس** 4 نومبر 2026 کو جانچا گیا تھا؛ یہ مکمل فائل کا متبادل نہیں ہے:

```yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json
name: azd-get-started-with-ai-agents
metadata:
  template: azd-get-started-with-ai-agents@2.5.0
requiredVersions:
  azd: ">=1.14.0"
services:
  api_and_frontend:
    project: ./src
    language: py
    host: containerapp
    docker:
      image: api_and_frontend
      remoteBuild: true
```

- `name` AZD پروجیکٹ کی شناخت کرتا ہے؛ `metadata.template` سانچے کا ورژن درج کرتا ہے۔
- `requiredVersions.azd` سانچے کی کم از کم ضرورت ہے، پرانے CLI پر قائم رہنے کی سفارش نہیں۔ AZD کا موجودہ معاونت یافتہ ورژن استعمال کریں۔
- `services` ایپلیکیشن کی تعیناتی کے اہداف متعین کرتا ہے۔ یہ سانچہ اپنی Python API اور فرنٹ اینڈ کو ایک Container Apps سروس کے طور پر تعینات کرتا ہے۔
- `project` کے لحاظ سے ہے `azure.yaml`.
- `remoteBuild` ریموٹ کنٹینر بلڈ کی درخواست کرتا ہے۔ آپ کی شناخت کے پاس اب بھی مطلوبہ Azure اجازتیں ہونی چاہئیں۔

سانچے کی Bicep فائلیں جو `infra/`، نہ کہ `services` فہرست ہی، Microsoft Foundry، ماڈل ڈیپلائمنٹس، اسٹوریج اور اختیاری AI Search جیسے وسائل متعین کرتی ہیں۔

## 2. لائف سائیکل ہُکس کو سمجھیں

معائنہ کریں `hooks` حصے اور اس میں حوالہ دیے گئے اسکرپٹس کو سانچہ چلانے سے پہلے۔ زیرِ جائزہ ورژن میں یہ شامل ہیں:

| ہُک | مقصد | اہم رویہ |
|------|---------|--------------------|
| `preup` | سانچے کے ماحول کے ان پٹس کی توثیق کریں، اس سے پہلے کہ `up` ورک فلو | پلیٹ فارم کے لحاظ سے مختلف شیل اسکرپٹس ناکامی کی صورت میں ورک فلو روک سکتے ہیں |
| `postdeploy` | ایپلیکیشن کی تعیناتی کے بعد سانچے کے لیے مخصوص سیٹ اپ چلائیں | معائنہ کریں `continueOnError` اور اسکرپٹ کے آؤٹ پٹ کا جائزہ لیں؛ کامیاب تعیناتی اس بات کا ثبوت نہیں کہ سیٹ اپ کے ہر کام کی تکمیل ہوئی |

یہ ورژن **پرانے** ہُک `postprovision` / `write_env` کو شامل نہیں کرتا، جو پہلے ورکشاپ کے مواد میں دکھایا گیا تھا۔ ایسے اسکرپٹس کے ہُک حوالہ جات نقل نہ کریں جو اب موجود نہیں ہیں۔

ہُک کیز لائف سائیکل ایونٹس منتخب کرتی ہیں؛ `posix` اور `windows` پلیٹ فارم کے مطابق عمل درآمد منتخب کرتے ہیں۔ `shell`, `run`, `interactive`، اور `continueOnError` عمل درآمد کو کنٹرول کرتی ہیں۔ یہ قابلِ اجرا اسکرپٹس ہیں جنہیں آپ کی اجازتوں کے ساتھ چلایا جاتا ہے، اس لیے ان کا بھی اسی طرح جائزہ لیں جیسے ایپلیکیشن کوڈ کا لیتے ہیں۔

دیکھیں [AZD ہُکس کی دستاویزات](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility) مکمل لائف سائیکل کے لیے۔

## 3. ماحول کے ان پٹس کو انفراسٹرکچر تک پہنچتے ہوئے دیکھیں

یہ کمانڈز ابتدائی طور پر تیار کردہ نمونے کے ذخیرے سے چلائیں:

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

معائنہ کریں `infra/main.parameters.json` یہ دیکھنے کے لیے کہ سانچہ حقیقتاً کون سے ماحول کے متغیرات استعمال کرتا ہے۔ کسی بھی من مانے نام کی قدر `azd env set` مقرر کرنے سے Azure کا کوئی وسیلہ خودکار طور پر تبدیل نہیں ہوتا۔

جائزہ لیے گئے طے شدہ ان پٹس میں شامل ہیں:

| ان پٹ | طے شدہ قدر / مقصد |
|-------|-------------------|
| `AZURE_AI_AGENT_MODEL_NAME` | `gpt-5-mini` |
| `AZURE_AI_AGENT_MODEL_VERSION` | `2025-08-07` |
| `AZURE_AI_AGENT_DEPLOYMENT_SKU` | `GlobalStandard` |
| `AZURE_AI_AGENT_DEPLOYMENT_CAPACITY` | `80`؛ کوٹے کی اکائیاں ماڈل اور تعیناتی کی قسم پر منحصر ہوتی ہیں |
| `AZURE_AI_EMBED_MODEL_NAME` | `text-embedding-3-small` |
| `AZURE_AI_EMBED_DIMENSIONS` | `1536` |
| `USE_APPLICATION_INSIGHTS` | `true` |
| `USE_AZURE_AI_SEARCH_SERVICE` | `false` |
| `ENABLE_AZURE_MONITOR_TRACING` | `false` |
| `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` | `false`؛ ڈیٹا کے استعمال کا جائزہ لیے بغیر اسے غیر فعال رکھیں |

یہ صرف نمونے سے مخصوص ان پٹس ہیں، AZD کی عالمی ترتیبات نہیں۔ [ماڈل اور خطے کی معاونت سے متعلق دستاویزات](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support) اور ماڈل، SKU، گنجائش یا مقام منتخب کرنے سے پہلے اپنی سبسکرپشن کا کوٹا دیکھیں۔ گنجائش کی ہر اکائی کو 1,000 ٹوکن فی منٹ نہ سمجھیں۔

کوئی دوسرا چیٹ ماڈل منتخب کرنے کے لیے، اس کے موافق **نام، ورژن، فارمیٹ، SKU اور گنجائش کو ایک ساتھ اپ ڈیٹ کریں**, اس کے مطابق [نمونے کی تخصیص سے متعلق رہنما](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md)صرف نام تبدیل کرنے سے ورژن یا تعیناتی کی قسم غیر موافق رہ سکتی ہے۔

## 4. لیب: اختیاری سرچ اور ٹریسنگ فعال کریں

> [!WARNING]
> **ان ترتیبات سے قابلِ بل وسائل شامل ہو سکتے ہیں**

    Check the planned resources and current Azure prices first. Provisioning preview is not a cost estimator. Enabling search does not create your custom document index or ingest a product catalog automatically.

```bash
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd env set USE_APPLICATION_INSIGHTS true
azd env set ENABLE_AZURE_MONITOR_TRACING true

# Inspect the infrastructure changes and any configured preview hooks
azd provision --preview

# Apply the resource changes and deploy the application
azd up
```

انفراسٹرکچر میں تبدیلیوں کے لیے پروویژننگ درکار ہے؛ `azd deploy` صرف ایپلیکیشن سروسز تعینات کرتا ہے۔ سرچ انڈیکسنگ اور معاونت یافتہ بازیافت کے اختیارات کے لیے، اس رہنما پر عمل کریں: [AI Search گائیڈ](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md)۔ مانیٹرنگ کے لیے، اس پر عمل کریں: [آبزرویبیلٹی گائیڈ](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md).

پرامپٹ//جوابی مواد کی ریکارڈنگ حقیقی صارفین کے ڈیٹا پر مطلوبہ رضامندی، رسائی کے کنٹرولز، برقرار رکھنے کی پالیسی اور حساس معلومات چھپانے کے طریقے کے بغیر فعال نہ کریں۔

## 5. موجودہ وسائل اور CI/CD

کسی Foundry پروجیکٹ کو دوبارہ استعمال کرنے کے لیے، نمونے کی [موجودہ وسائل سے متعلق ہدایات](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md#use-existing-resources)پر عمل کریں۔ `AZURE_EXISTING_AIPROJECT_RESOURCE_ID` تعیناتی کا راستہ تبدیل کرتا ہے؛ اس صورت میں سانچہ آپ کے لیے Application Insights یا AI Search نہیں بناتا۔ انحصارات، رول اسائنمنٹس اور ماڈل ڈیپلائمنٹس کی واضح طور پر تصدیق کریں۔

یہ `pipeline.variables` سیکشن تیار کردہ پائپ لائن کو دی جانے والی قدروں کو کنٹرول کرتا ہے؛ یہ سیکرٹس محفوظ کرنے کی جگہ نہیں اور نہ ہی Azure وسائل بناتا ہے۔ ایپ میں managed identity اور CI/CD کے لیے OIDC کو ترجیح دیں۔ AZD ماحول کی فائلیں سادہ متن میں ہوتی ہیں اور انہیں کمٹ نہیں کرنا چاہیے۔

AZD ایک قابلِ اعتماد، مقامی طور پر تیار کردہ dotenv فائل درآمد کرنے کی سہولت دیتا ہے:

```bash
azd env set --file .env
```

درآمد کرنے سے پہلے اس فائل کا جائزہ لیں، اور مشترکہ ٹرمینلز یا CI لاگز میں راز رکھنے والی ماحول کی فائلیں نہ دکھائیں۔

## 6. اپنی سمجھ جانچیں

- کون سی `azure.yaml` سروس ایپلیکیشن تعینات کرتی ہے؟
- آپ کی تبدیل کردہ ہر قدر کو کون سا انفراسٹرکچر پیرامیٹر استعمال کرتا ہے؟
- کن تبدیلیوں کے لیے صرف تعیناتی کے بجائے پروویژننگ درکار ہے؟
- کیا منتخب کردہ خطہ اور سبسکرپشن ماڈل اور کوٹے کو سپورٹ کرتے ہیں؟
- کیا سیٹ اپ کے تمام ہُکس کامیاب ہوئے، اور کیا آپ تعینات کردہ ایپلیکیشن کے رویے کی تصدیق کر سکتے ہیں؟

آگے بڑھیں: [سانچے کو حسبِ ضرورت بنائیں](5-Customize-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->