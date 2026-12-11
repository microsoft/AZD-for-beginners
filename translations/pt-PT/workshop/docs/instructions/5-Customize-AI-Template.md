# 5. Personalizar um modelo

[!TIP]
> **NO FINAL DESTE MÓDULO, SERÁ CAPAZ DE:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Estabelecer uma linha de base

Utilize o repositório inicializado [Introdução aos agentes de IA](https://github.com/Azure-Samples/get-started-with-ai-agents) dos módulos anteriores. Registe a revisão do modelo, a versão do AZD, o ambiente selecionado, a implementação do modelo e as perguntas de exemplo que funcionam antes de alterar qualquer coisa.

O exemplo implementa uma aplicação de chat baseada num agente. **Não** se transforma num sistema de retalho com dois agentes apenas por definir variáveis de ambiente ou guardar ficheiros de instruções adicionais. A inclusão de agentes, processadores de ferramentas, encaminhamento, autorização e acesso a dados requer código da aplicação.

Inspecione as instruções e as ferramentas do agente atualmente implementado no Foundry. Teste uma pergunta factual, uma pergunta de recuperação de informação e uma pergunta à qual os dados de exemplo não possam responder. Verifique as citações em relação aos documentos de origem reais, em vez de presumir que uma resposta fluente está correta.

## 5.2 Personalizar a recuperação de conhecimento

O modelo suporta a recuperação baseada em ficheiros e a integração opcional com o Azure AI Search. Siga o [guia atual do AI Search](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) para configurar a indexação e as ferramentas.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

Ativar o serviço é apenas uma parte da recuperação. Antes de carregar os seus próprios dados:

1. Confirme que tem permissão para utilizar os documentos e remova as informações confidenciais.
2. Selecione um modelo de incorporação suportado na sua região e defina a respetiva versão compatível, o tipo de implementação e as dimensões dos vetores.
3. Crie/preencha o índice utilizando o processo documentado do exemplo.
4. Configure a ferramenta de recuperação do agente para utilizar esse índice.
5. Teste a recuperação, as citações, a autorização e o comportamento quando não existe nenhum documento relevante.

Não mude de `text-embedding-3-small` para outro modelo de incorporação sem verificar as dimensões e reconstruir/reindexar os vetores conforme necessário. Um nome como `retail-products` não corresponde a um catálogo implementado nem a uma política de controlo de acesso.

## 5.3 Rastreamento e monitorização

Siga o [guia de observabilidade do exemplo](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Certifique-se de que o recurso necessário do Application Insights e a ligação já existem; se alterar as definições da infraestrutura, utilize `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Envie um pedido de teste e, em seguida, inspecione os registos da aplicação do Container App e a vista de rastreamento do agente no Foundry. Verifique a latência, as chamadas às ferramentas, os erros e a correlação entre o pedido e o rastreio. Não presuma que a telemetria está ligada apenas porque a implementação foi bem-sucedida.

Mantenha `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` desativado, a menos que tenha revisto explicitamente o consentimento, a redação, a retenção e os controlos de acesso. Os rastreios podem conter argumentos confidenciais de ferramentas ou conteúdo de documentos, mesmo quando os registos normais da aplicação parecem inofensivos.

## 5.4 Avaliação do agente

O ponto de entrada de avaliação do exemplo é agora [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py), e não um diretório `evals/`. A partir da raiz do exemplo, utilize um ambiente Python que cumpra os requisitos documentados:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Antes de executar, cumpra os [pré-requisitos da avaliação](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). Os testes carregam a configuração do `.azure/<environment>/.env` selecionado; confirme que o ambiente pretendido está selecionado. Entre os dados de entrada importantes incluem-se:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, utilizando o formato exigido pelo exemplo atual (a versão revista utiliza `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, utilizado como implementação do modelo de avaliação

Inspecione os testes para compreender a escolha do avaliador, os limiares, as funções necessárias e os custos dos modelos. A conclusão de uma execução não significa automaticamente que o controlo de qualidade foi aprovado; inspecione as pontuações, os casos com falhas/erros e os resultados associados no Foundry.

### Extensão de avaliações do AZD separada

O teste Python acima é um **fluxo de trabalho específico do exemplo**. A extensão opcional `azure.ai.evaluations` corresponde a um fluxo de trabalho diferente, com a sua própria configuração `evals/azure.eval.yaml`. É instalada separadamente e não está incluída no pacote `microsoft.foundry` 1.0 geralmente disponível:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

Para obter instruções completas de configuração da extensão, consulte [fluxos de trabalho de avaliação e migração](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). A partir de agents extension beta.22, não utilize os comandos `azd ai agent eval` removidos. A instalação da extensão de avaliações não converte os testes Python do exemplo nem cria automaticamente uma configuração de avaliação.

Para um **exercício separado com agentes alojados GA**, utilize uma pasta vazia fora do exemplo deste workshop e siga o [tutorial do Foundry do ambiente local à cloud](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Este utiliza AZD 1.37.0+, o pacote `microsoft.foundry`, Python 3.13+ e a versão atual do uv. Irá inspecionar `azure.yaml`, testar localmente com o Agent Inspector, implementar o código-fonte para uma compilação remota do Foundry e gerar/rever um conjunto de dados e uma grelha de avaliação antes de configurar `azd ai eval init --name quality`. Não substitua os testes deste exemplo nem presuma que a instalação do pacote altera o respetivo modelo de alojamento.

## 5.5 Testes de intrusão de IA e avaliação contínua

O exemplo atual disponibiliza [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). Cumpra os respetivos pré-requisitos e reveja o destino pretendido e os custos antes de executar:

```bash
pytest tests/test_red_teaming.py -s
```

Utilize uma implementação de teste autorizada e dados sintéticos. Reveja os ataques e os resultados gerados; esta análise não comprova que uma aplicação seja segura ou esteja em conformidade.

O [guia de observabilidade](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) também descreve a avaliação contínua configurada no arranque do contentor. Esta avalia interações reais dos utilizadores, não tráfego de teste gerado, e o suporte dos avaliadores varia consoante a região. Sem interações, não existem entradas de avaliação. Verifique a versão instalada do exemplo e a configuração do avaliador, em vez de presumir que todas as implementações têm as mesmas predefinições.

A autenticação é independente da avaliação. Siga a configuração documentada de identidade/acesso do exemplo. Não existe nenhuma «alternativa de autenticação básica» documentada em que possa confiar para proteger um ponto de acesso público.

## 5.6 Exercício de conceção: personalização para o retalho

> [!WARNING]
> **Exercício de conceção, não uma implementação concluída**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Escreva um plano breve que aborde:

| Área | Decisão e evidências a recolher |
|------|----------------------------------|
| Responsabilidades dos agentes | Comece com um agente ou justifique agentes Shopper e Loyalty separados e a lógica de encaminhamento |
| Dados | Defina um conjunto de dados sintético de catálogo/recompensas e a responsabilidade pelas atualizações |
| Ferramentas | Implemente primeiro processadores só de leitura; especifique a autorização e a validação para quaisquer operações de escrita |
| Modelos | Escolha combinações de modelos/versões/SKU disponíveis e verifique a quota; evite aprovisionar modelos que não serão utilizados |
| Recuperação | Defina a indexação, as dimensões da incorporação, as citações e os controlos de acesso ao nível do documento |
| Avaliação | Adicione casos de respostas esperadas, perguntas sem resposta suportada, utilização de ferramentas e segurança, com limiares explícitos |
| Operações | Defina a telemetria, os orçamentos de latência/erros, os limites de custos e a responsabilidade pela limpeza |

Guardar `custom-agents/shopper-agent-instructions.md` não faz com que o exemplo o carregue. Localize o código da aplicação que cria/atualiza o agente, associe aí as instruções revistas e verifique a versão resultante do agente antes de testar. As instruções não podem conceder acesso a dados ou ferramentas que não tenha implementado.

Aplique uma alteração de cada vez, volte a implementar os componentes afetados e execute novamente as perguntas da linha de base e as avaliações. Mantenha uma revisão funcional para comparação. Para se inspirar na arquitetura, consulte o [modelo de referência para o retalho](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md), que também não é uma aplicação de retalho completa.

> [!NOTE]
> **NO FINAL DESTE LABORATÓRIO, DEVERÁ TER**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Continue para [Remover a infraestrutura](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->