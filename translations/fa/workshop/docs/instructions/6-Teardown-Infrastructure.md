# ۶. برچیدن زیرساخت

> [!TIP]
> **در پایان این ماژول می‌توانید:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## تمرین‌های تکمیلی

پیش از برچیدن پروژه، چند دقیقه را به کاوشی آزاد اختصاص دهید.

> [!NOTE]
> **این پیشنهادهای کاوش را امتحان کنید**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## حذف زیرساخت

> [!WARNING]
> **اگر تمرین عامل میزبانی‌شده GA را هم تکمیل کرده‌اید**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. برچیدن زیرساخت به همین سادگی است:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. محیط انتخاب‌شده را تأیید کنید و منابعی را که قرار است حذف شوند بررسی کنید. این کار منابع Azure را حذف می‌کند و ممکن است داده‌ها را از بین ببرد. برای این روند آموزشی، پیام تأیید را نگه دارید. پس از اتمام، خروجی‌ای مشابه زیر خواهید دید:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. حذف را در پورتال تأیید کنید و منابع خارج از محدوده استقرار را بررسی کنید. گزارش هزینه‌ها و به‌روزرسانی سهمیه‌ها ممکن است با تأخیر انجام شوند. پیکربندی محلی `.azure` باقی می‌ماند، مگر اینکه خودتان آن را حذف کنید.

1. `azd down --purge` همچنین حذف دائمی منابع پشتیبانی‌شده‌ای را درخواست می‌کند که به‌صورت نرم حذف شده‌اند. فقط زمانی از آن استفاده کنید که نیازی به بازیابی ندارید و خط‌مشی‌های نگهداری/محافظت در برابر پاک‌سازی را می‌دانید. این کار آزادسازی فوری سهمیه را تضمین نمی‌کند.

1. فقط برای تأیید پاک‌سازی، دوباره استقرار انجام ندهید. اجرای عمدی بعدیِ `azd up` می‌تواند با استفاده از ورودی‌های محلی باقی‌مانده، منابع را دوباره ایجاد کند و هزینه‌های دیگری در پی داشته باشد. به‌روزرسانی‌های مدل معمولاً با تغییرات پشتیبانی‌شده در تهیه منابع انجام می‌شوند، نه با برچیدن زیرساخت.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->