# 6. Infrastruktur abbauen

> [!TIP]
> **AM ENDE DIESES MODULS KÖNNEN SIE:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## Bonusübungen

Bevor wir das Projekt abbauen, nehmen Sie sich ein paar Minuten Zeit für eine offene Erkundung.

> [!NOTE]
> **Anregungen für die Erkundung**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## Infrastruktur außer Betrieb nehmen

> [!WARNING]
> **Wenn Sie auch die Übung mit dem von GA gehosteten Agenten abgeschlossen haben**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. Die Infrastruktur lässt sich ganz einfach abbauen:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. Bestätigen Sie die ausgewählte Umgebung und prüfen Sie die zu löschenden Ressourcen. Dadurch werden Azure-Ressourcen entfernt und Daten können verloren gehen. Lassen Sie die Bestätigungsaufforderung für diesen Lernablauf aktiviert. Nach Abschluss wird eine ähnliche Ausgabe angezeigt:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. Überprüfen Sie die Löschung im Portal und suchen Sie nach Ressourcen außerhalb des Bereitstellungsumfangs. Kostenberichte und Quota-Aktualisierungen können verzögert sein. Die lokale Konfiguration `.azure` bleibt erhalten, sofern Sie sie nicht ausdrücklich entfernen.

1. `azd down --purge` fordert zusätzlich die dauerhafte Löschung unterstützter, softgelöschter Ressourcen an. Verwenden Sie diese Option nur, wenn keine Wiederherstellung erforderlich ist und Sie die Richtlinien zur Aufbewahrung/zum Löschschutz kennen. Sie garantiert keine sofortige Freigabe von Quotas.

1. Stellen Sie nicht erneut bereit, nur um die Bereinigung zu überprüfen. Ein späteres, bewusst ausgeführtes `azd up` kann Ressourcen anhand der verbleibenden lokalen Eingaben neu erstellen und verursacht erneut Kosten. Modellaktualisierungen erfolgen normalerweise über unterstützte Bereitstellungsänderungen, nicht durch einen Abbau.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->