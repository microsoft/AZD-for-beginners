# 6. Infrastruktuurin purkaminen

> [!TIP]
> **TÄMÄN MODUULIN LOPUSSA OSAAT:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## Lisätehtävät

Ennen kuin purat projektin, käytä muutama minuutti vapaamuotoiseen kokeiluun.

> [!NOTE]
> **Kokeile näitä tutkimistehtäviä**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## Poista infrastruktuuri käytöstä

> [!WARNING]
> **Jos suoritit myös GA:n isännöidyn agentin harjoituksen**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. Infrastruktuurin purkaminen käy näin helposti:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. Vahvista valittu ympäristö ja tarkista poistettavat resurssit. Tämä poistaa Azure-resursseja ja voi tuhota tietoja. Säilytä vahvistuskehotteen valinta tässä oppimistyönkulussa. Kun toiminto on valmis, näet seuraavan kaltaisen tulosteen:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. Tarkista poistaminen portaalissa ja etsi resursseja, jotka jäävät käyttöönoton laajuuden ulkopuolelle. Kustannusraportointi ja kiintiöiden päivitykset voivat viivästyä. Paikallinen `.azure` kokoonpano säilyy, ellet poista sitä erikseen.

1. `azd down --purge` pyytää lisäksi tuettujen soft delete -tilassa olevien resurssien pysyvää poistamista. Käytä sitä vain, jos palautusta ei tarvita ja ymmärrät säilytys-/ja purge protection -käytännöt. Se ei takaa kiintiön välitöntä vapautumista.

1. Älä ota ympäristöä uudelleen käyttöön vain siivouksen varmistamiseksi. Myöhempi tarkoituksellinen `azd up` voi luoda resurssit uudelleen jäljellä olevien paikallisten syötteiden avulla ja aiheuttaa jälleen kustannuksia. Mallin päivityksissä käytetään tavallisesti tuettuja käyttöönoton muutoksia, ei purkamista.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->