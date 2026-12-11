# 6. بنیادی ڈھانچے کو ختم کرنا

> [!TIP]
> **اس ماڈیول کے اختتام تک آپ یہ کر سکیں گے:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## اضافی مشقیں

پروجیکٹ کو ختم کرنے سے پہلے، کھلی نوعیت کی کچھ کھوج کرنے کے لیے چند منٹ نکالیں۔

> [!NOTE]
> **کھوج کے لیے ان سوالات کو آزمائیں**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## بنیادی ڈھانچے کی فراہمی ختم کریں

> [!WARNING]
> **اگر آپ نے GA ہوسٹڈ ایجنٹ کی مشق بھی مکمل کی ہے**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. بنیادی ڈھانچے کو ختم کرنا اتنا ہی آسان ہے:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. منتخب ماحول کی تصدیق کریں اور حذف کیے جانے والے وسائل کا جائزہ لیں۔ اس سے Azure کے وسائل ہٹ جاتے ہیں اور ڈیٹا تباہ ہو سکتا ہے۔ اس تعلیمی عمل کے لیے تصدیقی پرامپٹ برقرار رکھیں۔ مکمل ہونے پر آپ کو اس سے ملتا جلتا آؤٹ پٹ دکھائی دے گا:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. پورٹل میں حذف ہونے کی تصدیق کریں اور تعیناتی کے دائرۂ کار سے باہر موجود وسائل کی جانچ کریں۔ لاگت کی رپورٹنگ اور کوٹا کی تازہ کاریاں تاخیر سے ہو سکتی ہیں۔ مقامی `.azure` کنفیگریشن باقی رہتی ہے، جب تک کہ آپ اسے واضح طور پر حذف نہ کریں۔

1. `azd down --purge` اضافی طور پر، معاونت یافتہ soft-deleted وسائل کو مستقل طور پر حذف کرنے کی درخواست کرتا ہے۔ اسے صرف اسی صورت میں استعمال کریں جب بحالی درکار نہ ہو اور آپ برقرار رکھنے/حذف سے تحفظ کی پالیسیوں کو سمجھتے ہوں۔ یہ کوٹا فوری طور پر جاری ہونے کی ضمانت نہیں دیتا۔

1. صفائی کی تصدیق کے لیے دوبارہ تعیناتی نہ کریں۔ بعد میں جان بوجھ کر کیا گیا `azd up`، باقی مقامی اِن پٹس استعمال کرتے ہوئے وسائل دوبارہ بنا سکتا ہے، اور دوبارہ اخراجات کا باعث بنے گا۔ ماڈل کی تازہ کاریاں عموماً معاونت یافتہ فراہمی کی تبدیلیوں کے ذریعے کی جاتی ہیں، نہ کہ بنیادی ڈھانچے کو ختم کرکے۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->