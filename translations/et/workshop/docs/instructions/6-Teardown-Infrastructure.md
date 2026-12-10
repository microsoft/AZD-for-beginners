# 6. Taristu kasutusest kõrvaldamine

> [!TIP]
> **SELLE MOODULI LÕPUKS OSKAD:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## Boonusharjutused

Enne projekti mahavõtmist võta mõni minut aega, et omal käel uurida.

> [!NOTE]
> **Proovi neid uurimisülesandeid**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## Taristu kasutusest kõrvaldamine

> [!WARNING]
> **Kui täitsid ka GA hostitud agendi harjutuse**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. Taristu mahavõtmine on lihtne:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. Kinnita valitud keskkond ja vaata üle kustutatavad ressursid. See eemaldab Azure'i ressursid ja võib andmed hävitada. Jäta kinnitusküsimus selle õppevoo jaoks alles. Kui toiming on lõpetatud, näed järgmiselaadset väljundit:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. Kontrolli portaalis, kas kustutamine õnnestus, ja otsi ressursse, mis jäävad juurutuse ulatusest välja. Kulude aruandlus ja kvootide uuendamine võivad viibida. Kohalik `.azure` konfiguratsioon jääb alles, kui sa seda sõnaselgelt ei eemalda.

1. `azd down --purge` taotleb lisaks toetatud pehme kustutamisega kustutatud ressursside jäädavat kustutamist. Kasuta seda ainult siis, kui taastamine pole vajalik ja mõistad säilitamis-/kustutuskaitse poliitikaid. See ei taga kvoodi kohest vabanemist.

1. Ära juuruta uuesti ainult puhastamise kontrollimiseks. Hilisem tahtlik `azd up` võib allesjäänud kohalike sisendite põhjal ressursid uuesti luua ja sellega taas kulusid tekitada. Mudeli värskendamisel kasutatakse tavaliselt toetatud juurutusmuudatusi, mitte taristu mahavõtmist.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->