# 6. Uklanjanje infrastrukture

> [!TIP]
> **DO KRAJA OVOG MODULA MOĆI ĆETE:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## Dodatne vježbe

Prije nego što uklonimo projekt, odvojite nekoliko minuta za samostalno istraživanje.

> [!NOTE]
> **Isprobajte ove poticaje za istraživanje**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## Uklonite infrastrukturu

> [!WARNING]
> **Ako ste dovršili i vježbu s hostanim agentom GA**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. Uklanjanje infrastrukture jednostavno je kao:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. Potvrdite odabrano okruženje i pregledajte resurse koje želite izbrisati. Time se uklanjaju resursi Azurea i mogu se uništiti podaci. Zadržite upit za potvrdu u ovom tijeku učenja. Po završetku vidjet ćete izlaz sličan ovome:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. Provjerite brisanje na portalu i potražite resurse izvan opsega implementacije. Izvješćivanje o troškovima i ažuriranje kvota mogu kasniti. Lokalna `.azure` konfiguracija ostaje osim ako je izričito ne uklonite.

1. `azd down --purge` dodatno zahtijeva trajno brisanje podržanih resursa označenih za meko brisanje. Upotrijebite ga samo ako oporavak nije potreban i ako razumijete pravila zadržavanja/i zaštite od trajnog brisanja. To ne jamči trenutačno oslobađanje kvote.

1. Nemojte ponovno implementirati samo da biste provjerili čišćenje. Kasniji namjerni `azd up` može ponovno stvoriti resurse koristeći preostale lokalne ulazne podatke te ponovno uzrokovati troškove. Ažuriranja modela obično koriste podržane promjene dodjele resursa, a ne uklanjanje infrastrukture.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->