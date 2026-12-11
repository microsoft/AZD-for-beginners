# 6. Az infrastruktúra lebontása

> [!TIP]
> **A MODUL VÉGÉRE KÉPES LESZEL:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## Bónuszfeladatok

Mielőtt lebontanánk a projektet, szánj néhány percet kötetlen felfedezésre.

> [!NOTE]
> **Próbáld ki ezeket a felfedező feladatokat**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## Infrastruktúra-erőforrások megszüntetése

> [!WARNING]
> **Ha a GA által üzemeltetett ügynökös gyakorlatot is elvégezted**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. Az infrastruktúra lebontása ilyen egyszerű:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. Erősítsd meg a kiválasztott környezetet, és tekintsd át a törlendő erőforrásokat. Ez eltávolítja az Azure-erőforrásokat, és adatvesztést okozhat. Hagyd meg a megerősítő promptot ehhez a tanulási munkafolyamathoz. Ha kész, az alábbihoz hasonló kimenetet látsz:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. Ellenőrizd a törlést a portálon, és nézd meg, maradtak-e erőforrások a telepítés hatókörén kívül. A költségjelentések és a kvótafrissítések késhetnek. A helyi `.azure` konfiguráció megmarad, hacsak kifejezetten el nem távolítod.

1. `azd down --purge` emellett a támogatott, soft delete állapotú erőforrások végleges törlését kéri. Csak akkor használd, ha nincs szükség helyreállításra, és tisztában vagy a megőrzési/purge-protection-szabályzatokkal. Ez nem garantálja a kvóta azonnali felszabadítását.

1. Ne telepítsd újra csak a takarítás ellenőrzéséhez. Egy későbbi, szándékosan indított `azd up` újra létrehozhatja az erőforrásokat a megmaradt helyi bemenetek felhasználásával, és ismét költségekkel jár. A modellek frissítése általában támogatott kiépítési módosításokkal történik, nem lebontással.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->