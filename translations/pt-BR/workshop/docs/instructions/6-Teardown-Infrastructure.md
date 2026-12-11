# 6. Desmontar a infraestrutura

> [!TIP]
> **AO FINAL DESTE MÓDULO, VOCÊ SERÁ CAPAZ DE:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## Exercícios bônus

Antes de desmontar o projeto, reserve alguns minutos para explorar livremente.

> [!NOTE]
> **Experimente estes desafios de exploração**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## Desprovisionar a infraestrutura

> [!WARNING]
> **Se você também concluiu o exercício com agente hospedado do GA**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. Desmontar a infraestrutura é tão simples quanto:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. Confirme o ambiente selecionado e revise os recursos que serão excluídos. Isso remove recursos do Azure e pode destruir dados. Mantenha o prompt de confirmação para este fluxo de aprendizado. Após a conclusão, você verá uma saída semelhante a:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. Verifique a exclusão no portal e confira se há recursos fora do escopo da implantação. Os relatórios de custos e as atualizações de cotas podem demorar. A configuração local `.azure` permanece, a menos que você a remova explicitamente.

1. `azd down --purge` também solicita a exclusão permanente dos recursos compatíveis com exclusão temporária. Use essa opção somente quando a recuperação não for necessária e você entender as políticas de retenção/proteção contra limpeza definitiva. Ela não garante a liberação imediata da cota.

1. Não faça uma nova implantação apenas para verificar a limpeza. Uma `azd up` intencional posterior pode recriar recursos usando os dados locais restantes e gerar cobranças novamente. As atualizações do modelo normalmente usam alterações de provisionamento compatíveis, e não a desmontagem.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->