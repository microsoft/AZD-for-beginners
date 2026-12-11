# 6. Smantellamento dell'infrastruttura

> [!TIP]
> **AL TERMINE DI QUESTO MODULO SARAI IN GRADO DI:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## Esercizi bonus

Prima di smantellare il progetto, dedica qualche minuto a esplorare liberamente.

> [!NOTE]
> **Prova questi spunti di esplorazione**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## Deprovisioning dell'infrastruttura

> [!WARNING]
> **Se hai completato anche l'esercizio con l'agente ospitato da GA**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. Smantellare l'infrastruttura è semplice:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. Conferma l'ambiente selezionato e controlla le risorse che verranno eliminate. Questa operazione rimuove le risorse di Azure e può distruggere i dati. Per questo flusso di apprendimento, mantieni la richiesta di conferma. Al termine, vedrai un output simile a:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. Verifica l'eliminazione nel portale e controlla che non ci siano risorse al di fuori dell'ambito della distribuzione. La rendicontazione dei costi e gli aggiornamenti delle quote possono subire ritardi. La configurazione locale `.azure` rimane, a meno che tu non la rimuova esplicitamente.

1. `azd down --purge` richiede inoltre l'eliminazione permanente delle risorse supportate contrassegnate per l'eliminazione temporanea. Usalo solo se non è necessario recuperarle e se comprendi i criteri di conservazione/e di protezione dalla cancellazione definitiva. Non garantisce il rilascio immediato delle quote.

1. Non eseguire nuovamente la distribuzione solo per verificare la pulizia. Una successiva operazione intenzionale di distribuzione `azd up` può ricreare le risorse usando gli input locali rimanenti e comporta nuovamente dei costi. Gli aggiornamenti del modello normalmente utilizzano modifiche di provisioning supportate, non lo smantellamento.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->