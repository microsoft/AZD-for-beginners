# 6. Usuwanie infrastruktury

> [!TIP]
> **POD KONIEC TEGO MODUŁU BĘDZIESZ POTRAFIĆ:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## Dodatkowe ćwiczenia

Zanim usuniesz projekt, poświęć kilka minut na swobodną eksplorację.

> [!NOTE]
> **Propozycje tematów do eksploracji**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## Usuwanie infrastruktury

> [!WARNING]
> **Jeśli wykonano również ćwiczenie z agentem hostowanym przez GA**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. Usunięcie infrastruktury jest proste:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. Potwierdź wybrane środowisko i sprawdź zasoby, które zostaną usunięte. Spowoduje to usunięcie zasobów platformy Azure i może doprowadzić do utraty danych. Na potrzeby tego procesu szkoleniowego pozostaw monit z prośbą o potwierdzenie. Po zakończeniu zobaczysz wynik podobny do tego:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. Sprawdź w portalu, czy zasoby zostały usunięte, i poszukaj zasobów poza zakresem wdrożenia. Raportowanie kosztów i aktualizacja limitów przydziału mogą być opóźnione. Lokalna `.azure` konfiguracja pozostanie, chyba że usuniesz ją jawnie.

1. `azd down --purge` dodatkowo żąda trwałego usunięcia obsługiwanych zasobów z usunięciem miękkim. Używaj tego tylko wtedy, gdy odzyskiwanie danych nie jest potrzebne i rozumiesz zasady przechowywania danych/i ochrony przed trwałym usunięciem. Nie gwarantuje to natychmiastowego zwolnienia limitu przydziału.

1. Nie wdrażaj ponownie tylko po to, by sprawdzić, czy zasoby zostały usunięte. Późniejsze celowe `azd up` może ponownie utworzyć zasoby na podstawie pozostałych lokalnych danych wejściowych i ponownie naliczyć opłaty. Aktualizacje modelu zwykle wykorzystują obsługiwane zmiany aprowizacji, a nie usuwanie infrastruktury.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->