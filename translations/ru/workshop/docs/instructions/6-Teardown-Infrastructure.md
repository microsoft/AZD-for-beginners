# 6. Удаление инфраструктуры

> [!TIP]
> **К КОНЦУ ЭТОГО МОДУЛЯ ВЫ СМОЖЕТЕ:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## Дополнительные упражнения

Прежде чем удалить проект, уделите несколько минут свободному исследованию.

> [!NOTE]
> **Попробуйте эти задания для исследования**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## Удаление инфраструктуры

> [!WARNING]
> **Если вы также выполнили упражнение с размещенным агентом GA**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. Удалить инфраструктуру так же просто:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. Подтвердите выбранную среду и проверьте ресурсы, которые будут удалены. Это удаляет ресурсы Azure и может привести к уничтожению данных. Для этого процесса обучения оставьте запрос подтверждения. После завершения вы увидите результат, похожий на следующий:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. Проверьте удаление на портале и убедитесь, что не осталось ресурсов за пределами области развертывания. Обновление сведений о расходах и квотах может происходить с задержкой. Локальная конфигурация `.azure` сохранится, если не удалить ее явно.

1. `azd down --purge` также запрашивает безвозвратное удаление поддерживаемых ресурсов, удаленных с возможностью восстановления. Используйте его только в том случае, если восстановление не требуется и вы понимаете правила хранения и защиты от очистки. Это не гарантирует немедленное восстановление квоты.

1. Не выполняйте повторное развертывание только для проверки очистки. Последующий намеренный вызов `azd up` может заново создать ресурсы, используя оставшиеся локальные входные данные, и снова привести к расходам. Обновления модели обычно выполняются с помощью поддерживаемых изменений развертывания, а не путем удаления инфраструктуры.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->