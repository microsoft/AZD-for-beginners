# 6. Уклањање инфраструктуре

> [!TIP]
> **НА КРАЈУ ОВОГ МОДУЛА МОЋИ ЋЕТЕ ДА:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## Додатне вежбе

Пре него што уклонимо пројекат, одвојите неколико минута за слободно истраживање.

> [!NOTE]
> **Испробајте ове предлоге за истраживање**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## Уклањање инфраструктуре

> [!WARNING]
> **Ако сте завршили и вежбу са хостованим агентом GA**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. Инфраструктуру је лако уклонити:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. Потврдите изабрано окружење и прегледајте ресурсе који ће бити избрисани. Тиме се уклањају Azure ресурси и подаци могу бити уништени. Оставите упит за потврду укљученим у овом процесу учења. По завршетку видећете излаз сличан следећем:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. Проверите брисање на порталу и потражите ресурсе изван опсега примене. Извештавање о трошковима и ажурирање квота могу каснити. Локална `.azure` конфигурација остаје ако је изричито не уклоните.

1. `azd down --purge` додатно захтева трајно брисање подржаних ресурса означених за меко брисање. Користите га само ако опоравак није потребан и разумете смернице о задржавању/и заштити од трајног брисања. То не гарантује да ће квота одмах бити ослобођена.

1. Немојте поново покретати примену само да бисте проверили да ли је чишћење успело. Касније намерно покретање `azd up` може поново да креира ресурсе на основу преосталих локалних уноса и поново изазове трошкове. Ажурирања модела обично користе подржане промене у обезбеђивању ресурса, а не њихово уклањање.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->