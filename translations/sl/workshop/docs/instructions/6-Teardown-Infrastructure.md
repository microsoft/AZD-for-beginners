# 6. Razgradnja infrastrukture

> [!TIP]
> **DO KONCA TEGA MODULA BOSTE ZNALI:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## Dodatne vaje

Preden razgradimo projekt, si vzemite nekaj minut za odprto raziskovanje.

> [!NOTE]
> **Preizkusite te predloge za raziskovanje**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## Odstranitev infrastrukture

> [!WARNING]
> **Če ste opravili tudi vajo z gostujočim agentom GA**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. Odstranjevanje infrastrukture je preprosto:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. Potrdite izbrano okolje in preglejte vire, ki bodo izbrisani. S tem odstranite vire Azure in lahko uničite podatke. V tem učnem postopku obdržite poziv za potrditev. Ko bo postopek končan, bo prikazan podoben izpis:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. Preverite izbris na portalu in poiščite vire zunaj obsega uvedbe. Poročanje o stroških in posodobitve kvot lahko zaostajajo. Lokalna `.azure` konfiguracija ostane, razen če jo izrecno odstranite.

1. `azd down --purge` poleg tega zahteva trajno brisanje podprtih mehko izbrisanih virov. Uporabite jo le, če obnovitev ni potrebna in razumete pravilnike o hrambi/zaščiti pred trajnim izbrisom. To ne zagotavlja takojšnje sprostitve kvote.

1. Ne izvedite ponovne uvedbe zgolj zato, da preverite čiščenje. Poznejša namerna `azd up` lahko znova ustvari vire na podlagi preostalih lokalnih vhodnih podatkov, kar znova povzroči stroške. Posodobitve modela običajno uporabljajo podprte spremembe pri zagotavljanju virov, ne pa njihove odstranitve.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->