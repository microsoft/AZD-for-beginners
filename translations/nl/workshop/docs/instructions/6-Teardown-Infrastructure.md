# 6. Infrastructuur afbreken

> [!TIP]
> **AAN HET EINDE VAN DEZE MODULE KUN JE:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## Extra oefeningen

Neem voordat we het project afbreken een paar minuten de tijd om zelf op ontdekkingstocht te gaan.

> [!NOTE]
> **Probeer deze verkenningsopdrachten**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## Infrastructuur afbreken

> [!WARNING]
> **Als je ook de oefening met de door GA gehoste agent hebt voltooid**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. Infrastructuur afbreken is zo eenvoudig als:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. Bevestig de geselecteerde omgeving en controleer de resources die worden verwijderd. Hiermee worden Azure-resources verwijderd en kunnen gegevens verloren gaan. Behoud de bevestigingsprompt voor deze leerworkflow. Na afloop zie je uitvoer die lijkt op:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. Controleer de verwijdering in de portal en controleer op resources buiten het bereik van de implementatie. Kostenrapportage en quota-updates kunnen vertraging oplopen. De lokale `.azure` configuratie blijft behouden, tenzij je deze expliciet verwijdert.

1. `azd down --purge` verzoekt daarnaast om permanente verwijdering van ondersteunde soft-deleted resources. Gebruik dit alleen als herstel niet nodig is en je de bewaartermijn begrijpt/en het beleid voor purge protection. Dit garandeert niet dat quota onmiddellijk vrijkomen.

1. Voer niet opnieuw een implementatie uit alleen om de opschoning te controleren. Een latere bewuste `azd up` kan resources opnieuw aanmaken met de resterende lokale invoer en brengt opnieuw kosten met zich mee. Modelupdates gebruiken normaal gesproken ondersteunde provisioningwijzigingen, niet het afbreken.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->