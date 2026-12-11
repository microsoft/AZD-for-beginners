# 6. Видалення інфраструктури

> [!TIP]
> **ПІСЛЯ ЗАВЕРШЕННЯ ЦЬОГО МОДУЛЯ ВИ ЗМОЖЕТЕ:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## Додаткові вправи

Перш ніж видаляти проєкт, приділіть кілька хвилин вільному дослідженню.

> [!NOTE]
> **Спробуйте виконати ці дослідницькі завдання**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## Видалення інфраструктури

> [!WARNING]
> **Якщо ви також виконали вправу з агентом, розміщеним у GA**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. Видалити інфраструктуру так само просто, як:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. Підтвердьте вибране середовище та перегляньте ресурси, які буде видалено. Це видаляє ресурси Azure і може призвести до знищення даних. Для цього навчального процесу залиште запит на підтвердження. Після завершення ви побачите результат, подібний до такого:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. Переконайтеся на порталі, що ресурси видалено, і перевірте, чи залишилися ресурси поза межами розгортання. Звіти про витрати та оновлення квот можуть надходити із затримкою. Локальна конфігурація `.azure` залишається, якщо ви не видалите її явно.

1. `azd down --purge` додатково запитує остаточне видалення підтримуваних ресурсів, які перебувають у стані програмного видалення. Використовуйте цей параметр, лише якщо відновлення не потрібне та ви розумієте правила зберігання даних і захисту від остаточного видалення. Це не гарантує негайного звільнення квоти.

1. Не розгортайте ресурси повторно лише для перевірки очищення. Пізніше навмисне виконання `azd up` може повторно створити ресурси з використанням решти локальних вхідних даних і знову призвести до витрат. Оновлення моделі зазвичай виконуються за допомогою підтримуваних змін конфігурації, а не видалення.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->