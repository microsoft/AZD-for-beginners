# 6. Demontarea infrastructurii

> [!TIP]
> **LA FINALUL ACESTUI MODUL VEȚI PUTEA:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## Exerciții bonus

Înainte de a demonta proiectul, alocați câteva minute explorării libere.

> [!NOTE]
> **Încercați aceste sugestii de explorare**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## Dezafectarea infrastructurii

> [!WARNING]
> **Dacă ați finalizat și exercițiul cu agentul găzduit GA**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. Demontarea infrastructurii este la fel de simplă ca:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. Confirmați mediul selectat și examinați resursele care vor fi șterse. Această operațiune elimină resursele Azure și poate distruge date. Păstrați solicitarea de confirmare pentru acest flux de învățare. După finalizare, veți vedea un rezultat similar cu:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. Verificați ștergerea în portal și căutați resurse în afara domeniului implementării. Raportarea costurilor și actualizarea cotelor pot întârzia. Configurația locală `.azure` rămâne, dacă nu o eliminați explicit.

1. `azd down --purge` solicită, de asemenea, ștergerea permanentă a resurselor compatibile care au fost șterse temporar. Folosiți-o numai dacă nu este necesară recuperarea și dacă înțelegeți politicile de păstrare/protecție împotriva eliminării definitive. Aceasta nu garantează eliberarea imediată a cotei.

1. Nu redeplasați doar pentru a verifica eliminarea. O acțiune ulterioară, intenționată, `azd up` poate recrea resursele folosind intrările locale rămase și poate genera din nou costuri. Actualizările modelului folosesc, de obicei, modificări de provisionare acceptate, nu demontarea.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->