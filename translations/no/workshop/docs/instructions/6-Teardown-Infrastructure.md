# 6. Avvikling av infrastrukturen

> [!TIP]
> **VED SLUTTEN AV DENNE MODULEN VIL DU KUNNE:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## Bonusøvelser

Før vi avvikler prosjektet, kan du bruke noen minutter på å utforske på egen hånd.

> [!NOTE]
> **Prøv disse utforskingsoppgavene**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## Avprovisjoner infrastrukturen

> [!WARNING]
> **Hvis du også fullførte øvelsen med GA-vertsagenten**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. Det er enkelt å avvikle infrastrukturen:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. Bekreft det valgte miljøet og gå gjennom ressursene som skal slettes. Dette fjerner Azure-ressurser og kan ødelegge data. Behold bekreftelsesforespørselen for denne læringsarbeidsflyten. Når prosessen er fullført, ser du utdata som ligner på dette:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. Kontroller slettingen i portalen, og se etter ressurser utenfor distribusjonens omfang. Kostnadsrapportering og kvoteoppdateringer kan være forsinket. Lokal `.azure` konfigurasjon blir værende med mindre du fjerner den eksplisitt.

1. `azd down --purge` ber i tillegg om permanent sletting av støttede mykslettede ressurser. Bruk den bare når gjenoppretting ikke er nødvendig, og når du forstår retningslinjene for oppbevaring//beskyttelse mot permanent sletting. Dette garanterer ikke at kvoten frigjøres umiddelbart.

1. Ikke distribuer på nytt bare for å bekrefte oppryddingen. En senere, bevisst `azd up` kan gjenskape ressurser ved hjelp av gjenværende lokale inndata, og medfører nye kostnader. Modelloppdateringer bruker vanligvis støttede provisjoneringsendringer, ikke avvikling.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->