# 6. Infrastruktūros išardymas

> [!TIP]
> **BAIGĘ ŠĮ MODULĮ GALĖSITE:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## Papildomos užduotys

Prieš išardydami projektą, skirkite kelias minutes laisvai tyrinėti.

> [!NOTE]
> **Išbandykite šiuos tyrinėjimo pasiūlymus**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## Infrastruktūros panaikinimas

> [!WARNING]
> **Jei taip pat atlikote GA priglobto agento užduotį**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. Infrastruktūrą panaikinti taip paprasta:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. Patvirtinkite pasirinktą aplinką ir peržiūrėkite ištrinamus išteklius. Taip pašalinami „Azure“ ištekliai ir gali būti sunaikinti duomenys. Šioje mokymosi eigoje palikite patvirtinimo raginimą. Baigę matysite panašią išvestį:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. Patikrinkite, ar ištekliai ištrinti, portale ir ar nėra išteklių, nepatenkančių į diegimo apimtį. Išlaidų ataskaitos ir kvotų atnaujinimai gali vėluoti. Vietinė `.azure` konfigūracija lieka, nebent ją pašalinsite aiškiai.

1. `azd down --purge` taip pat pateikia nuolatinio palaikomų išteklių, pažymėtų kaip ištrinti, ištrynimo užklausą. Naudokite šią parinktį tik tada, kai atkūrimo nereikia ir suprantate saugojimo / galutinio ištrynimo apsaugos strategijas. Ji negarantuoja, kad kvota bus atlaisvinta iš karto.

1. Nediekite iš naujo vien tam, kad patikrintumėte, ar išvalyta. Vėliau sąmoningai paleidus `azd up` ištekliai gali būti sukurti iš naujo naudojant likusius vietinius įvesties duomenis, o už juos vėl bus skaičiuojamas mokestis. Modelių naujinimai paprastai atliekami naudojant palaikomus parengimo pakeitimus, o ne išardant infrastruktūrą.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->