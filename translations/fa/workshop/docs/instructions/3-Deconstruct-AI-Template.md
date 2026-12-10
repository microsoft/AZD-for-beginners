# 3. کالبدشکافی یک قالب

> [!TIP]
> **تا پایان این ماژول، می‌توانید:**

    - [ ] Use GitHub Copilot and optional MCP tools for Azure documentation and read-only exploration
    - [ ] Identify the template's application, infrastructure, configuration, and test entry points
    - [ ] Verify generated explanations against actual repository files
    - [ ] **Lab 3:** Trace one request and one configuration input through the project

---

## 1. فعال‌سازی GitHub Copilot

نمونه هوش مصنوعی راه‌اندازی‌شده را در VS Code باز کنید و [GitHub Copilot](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) را فعال کنید. با حسابی وارد شوید که طرح واجد شرایطی دارد؛ محدودیت‌های استفاده متفاوت‌اند. پیش از تأیید تغییرات، از Copilot بخواهید مخزن را توضیح دهد.

### سرورهای MCP اختیاری

این سرویس‌ها می‌توانند ابزارهای بیشتری ارائه دهند:

- [سرور Azure MCP](https://learn.microsoft.com/azure/developer/azure-mcp-server/overview)
- [سرور Microsoft Learn MCP](https://learn.microsoft.com/training/support/mcp)

در VS Code، [راهنمای پیکربندی MCP](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) را مرور کنید و در صورت نیاز `.vscode/mcp.json` را ایجاد کنید:

```json
{
  "servers": {
    "Azure MCP Server": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@azure/mcp@latest", "server", "start"]
    },
    "microsoft.docs.mcp": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

دستور `npx` به نصب پشتیبانی‌شده Node.js/npm نیاز دارد و کد اجرایی را بارگیری می‌کند. بسته را بررسی کنید و برای داشتن راه‌اندازی تیمیِ تکرارپذیر، نسخه‌ای تأییدشده را پین کنید. سرورها را با استفاده از کنترل‌های MCP در VS Code راه‌اندازی و ابزارهای موجودشان را بررسی کنید؛ نام‌ها ممکن است بین نسخه‌ها تغییر کنند.

**احراز هویت جداگانه است.** برای AZD از `azd auth login` استفاده کنید. برای ابزارهای Azure MCP، جریان احراز هویت مستندشدهٔ آن را دنبال کنید؛ ورود به AZD به‌تنهایی یک نشست MCP ایجاد نمی‌کند. هرگاه یک تمرین یا هوک از Azure CLI استفاده می‌کند، جداگانه از `az login` استفاده کنید.

درخواست‌های فقط‌خواندنی را امتحان کنید:

1. «از Microsoft Learn MCP برای یافتن مستندات پیکربندی Azure Developer CLI استفاده کن.»
2. «`azure.yaml` این مخزن را توضیح بده؛ برای هر هوک، به فایل‌های پیاده‌سازی‌کننده ارجاع بده.»
3. «با استفاده از ابزارهای موجود Azure MCP، منابع مستقرشدهٔ من را بدون ایجاد هیچ تغییری فهرست کن.»

مستأجر/اشتراک انتخاب‌شده و هر فراخوانی ابزار پیشنهادی را بررسی کنید. صرفاً برای بررسی معماری، ایجاد یا حذف منابع یا تغییر دسترسی را تأیید نکنید.

## 2. درک معماری

این نمونه میزبان یک بک‌اند Python FastAPI و یک فرانت‌اند React/TypeScript در Azure Container Apps است. بک‌اند با عاملی در یک پروژهٔ Microsoft Foundry ارتباط برقرار می‌کند. بازیابی و مشاهده‌پذیری به ویژگی‌های فعال‌شدهٔ قالب و راه‌اندازی موفق بستگی دارند؛ صرفاً به این دلیل که برنامه مستقر شده است، تضمین‌شده نیستند.

![معماری نمونه](../../../../../translated_images/fa/architecture.8cec470ec15c65c7.webp)

این نمودار را با [راهنمای استقرار بالادستی فعلی](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deployment.md) و منابع واقعی‌تان مقایسه کنید. استقرار مدل پیکربندی‌شده، ابزارهای عامل، هویت مدیریت‌شده، انتساب نقش‌ها و منابع اختیاری AI Search/Application Insights را بررسی کنید.

**تمرین:** از Copilot بخواهید یک درخواست گفت‌وگو را از فرانت‌اند، از طریق API، تا Foundry ردیابی کند و به فایل‌ها و توابع ارجاع دهد. آن ارجاعات را باز کنید و توضیحات را راستی‌آزمایی کنید. صرفاً از روی یک نمودار، وجود احراز هویت، مسیریابی یا مجوزدهیِ پیاده‌سازی‌شده را نتیجه‌گیری نکنید.

## 3. ساختار مخزن

مسیرهای منتخب زیر در ۴ نوامبر ۲۰۲۶ با نمونه تطبیق داده شدند. نسخهٔ راه‌اندازی‌شدهٔ شما همچنان مرجع اصلی است:

```text
get-started-with-ai-agents/
  azure.yaml
  docker-compose.yaml
  requirements-dev.txt
  .devcontainer/
  infra/
    main.bicep
    main.parameters.json
    api.bicep
    core/
  src/
    Dockerfile
    pyproject.toml
    requirements.txt
    api/
      main.py
      routes.py
      search_index_manager.py
    frontend/
      package.json
      src/
    files/
  scripts/
    validate_env_vars.sh
    validate_env_vars.ps1
    postdeploy.sh
    postdeploy.ps1
  tests/
    test_evaluation.py
    test_red_teaming.py
  docs/
    deployment.md
    deploy_customization.md
    ai_search.md
    observability.md
    local_development.md
    troubleshooting.md
```

### زیرساخت و پیکربندی

`infra/main.bicep` منابع را هماهنگ می‌کند؛ `main.parameters.json` ورودی‌های قالب را به مقادیر محیط AZD متصل می‌کند. `azure.yaml` سرویس برنامه و هوک‌های چرخهٔ عمر را انتخاب می‌کند. برای یافتن اینکه واقعاً چه چیزی تغییر می‌کند، ورودی‌ای مانند `USE_AZURE_AI_SEARCH_SERVICE` را در این فایل‌ها دنبال کنید.

### برنامه و هویت

`src/api/` و `src/frontend/` را با هم بخوانید. مشخص کنید عامل کجا ایجاد یا بازیابی می‌شود، دستورالعمل‌ها/ابزارها کجا پیکربندی می‌شوند و هر فراخوانی Azure از کدام هویت استفاده می‌کند. فایل‌های نمونه در `src/files/` داده‌های نمایشی هستند، نه فهرستی از محصولات یا مدل مجوزدهیِ آمادهٔ تولید.

### آزمون‌ها و مشاهده‌پذیری

نقطه‌های ورود فعلی ارزیابی و آزمون تیم قرمز در `tests/` قرار دارند؛ ارجاعات قدیمی به پوشه‌های `evals/` و `airedteaming/` برای این نمونه منسوخ شده‌اند. پیش از اجرای آزمون‌های ابری، پیش‌نیازها و هزینه‌ها را در `docs/observability.md` بخوانید. این آزمون‌های Python از افزونهٔ اختیاری `azure.ai.evaluations` AZD جدا هستند.

## 4. راستی‌آزمایی یافته‌ها

- مسیر API، تعامل با عامل و کد بازیابی را برای یک پرسش نمونه مشخص کنید.
- توضیح دهید کدام هویت به Foundry دسترسی دارد و کدام پیکربندی نقطهٔ پایانی آن را انتخاب می‌کند.
- اسکریپت‌های واقعیِ پیش از راه‌اندازی و پس از استقرار و رفتارشان هنگام بروز خطا را پیدا کنید.
- وابستگی‌ها یا ویژگی‌های اختیاری‌ای را که در استقرار شما وجود ندارند، فهرست کنید.

به [پیکربندی یک قالب](4-Configure-AI-Template.md) ادامه دهید.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->