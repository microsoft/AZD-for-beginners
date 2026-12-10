# 6. Pag-aalis ng Imprastraktura

> [!TIP]
> **SA PAGTATAPOS NG MODULE NA ITO, MAGAGAWA MO ANG MGA SUMUSUNOD:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## Mga Karagdagang Pagsasanay

Bago natin alisin ang proyekto, maglaan ng ilang minuto para magsiyasat nang malaya.

> [!NOTE]
> **Subukan ang mga Paksang Ito sa Pagsisiyasat**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## Alisin ang Paglalaan ng Imprastraktura

> [!WARNING]
> **Kung nakumpleto mo rin ang pagsasanay sa GA hosted-agent**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. Ganito kadaling alisin ang imprastraktura:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. Kumpirmahin ang napiling environment at suriin ang mga resource na tatanggalin. Inaalis nito ang mga resource sa Azure at maaaring makasira ng data. Panatilihin ang prompt ng kumpirmasyon para sa workflow ng pag-aaral na ito. Kapag kumpleto na, makakakita ka ng output na katulad ng sumusunod:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. I-verify ang pagtanggal sa portal at tingnan kung may mga resource na wala sa saklaw ng deployment. Maaaring matagalan bago maipakita sa pag-uulat ng gastos at mga update sa quota ang mga pagbabago. Nananatili ang lokal `.azure` na configuration maliban kung tahasan mo itong aalisin.

1. `azd down --purge` humihiling din ng permanenteng pagtanggal sa mga sinusuportahang resource na malambot na natanggal. Gamitin lamang ito kung hindi na kailangan ang pagbawi at nauunawaan mo ang mga patakaran sa pagpapanatili/at proteksyon laban sa tuluyang pagbura. Hindi nito ginagarantiya ang agarang paglaya ng quota.

1. Huwag muling mag-deploy para lamang tiyakin na nalinis na ang lahat. Ang sinadyang pagpapatakbo sa susunod ay `azd up` maaaring muling lumikha ng mga resource gamit ang natitirang lokal na input, at muling magkakaroon ng singil. Karaniwang gumagamit ang mga pag-update ng modelo ng mga sinusuportahang pagbabago sa provisioning, hindi ng pag-aalis.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->