# 6. Nedlukning af infrastrukturen

> [!TIP]
> **VED SLUTNINGEN AF DETTE MODUL VIL DU KUNNE:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## Bonusøvelser

Inden du nedlægger projektet, kan du bruge et par minutter på at udforske mulighederne på egen hånd.

> [!NOTE]
> **Prøv disse forslag til udforskning**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## Fjern infrastrukturen

> [!WARNING]
> **Hvis du også har gennemført øvelsen med GA-hosted-agenten**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. Det er nemt at nedlægge infrastrukturen:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. Bekræft det valgte miljø, og gennemgå de ressourcer, der skal slettes. Dette fjerner Azure-ressourcer og kan ødelægge data. Behold bekræftelsesprompten til dette læringsforløb. Når processen er fuldført, vises et output, der ligner følgende:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. Kontrollér sletningen i portalen, og se efter ressourcer uden for udrulningens omfang. Omkostningsrapportering og kvoteopdateringer kan være forsinkede. Lokal `.azure` konfiguration forbliver, medmindre du udtrykkeligt fjerner den.

1. `azd down --purge` anmoder desuden om permanent sletning af understøttede blødt slettede ressourcer. Brug den kun, hvis gendannelse ikke er nødvendig, og du forstår opbevarings-/politikker for beskyttelse mod permanent sletning. Det garanterer ikke, at kvoten frigives med det samme.

1. Foretag ikke en ny udrulning blot for at kontrollere oprydningen. En senere, bevidst `azd up` kan genskabe ressourcer ved hjælp af de resterende lokale input og medføre nye omkostninger. Opdateringer af modellen foretages normalt ved hjælp af understøttede ændringer i klargøringen, ikke ved nedlukning.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->