# 5. Personalizar um modelo

[!TIP]
> **AO FINAL DESTE MÓDULO, VOCÊ SERÁ CAPAZ DE:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Estabelecer uma linha de base

Use o repositório [Introdução aos agentes de IA](https://github.com/Azure-Samples/get-started-with-ai-agents) inicializado nos módulos anteriores. Registre a revisão do modelo, a versão do AZD, o ambiente selecionado, a implantação do modelo e perguntas de exemplo que funcionam antes de fazer qualquer alteração.

O exemplo implementa um aplicativo de chat baseado em agente. Ele **não** se transforma em um sistema de varejo com dois agentes simplesmente definindo variáveis de ambiente ou salvando arquivos de instruções adicionais. Agentes extras, manipuladores de ferramentas, roteamento, autorização e acesso a dados exigem código do aplicativo.

Inspecione as instruções e ferramentas do agente implantado atualmente no Foundry. Teste uma pergunta factual, uma pergunta de recuperação e uma pergunta que os dados de exemplo não possam responder. Verifique as citações em relação aos documentos de origem reais, em vez de presumir que uma resposta fluente está correta.

## 5.2 Personalizar a recuperação de conhecimento

O modelo dá suporte à recuperação baseada em arquivos e à integração opcional com o Azure AI Search. Siga o [guia atual do AI Search](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) para configurar a indexação e as ferramentas.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

Habilitar o serviço é apenas uma parte da recuperação. Antes de carregar seus próprios dados:

1. Confirme que você tem permissão para usar os documentos e remova informações confidenciais.
2. Selecione um modelo de incorporação compatível com sua região e defina a versão compatível, o tipo de implantação e as dimensões do vetor.
3. Crie/preencha o índice usando o processo documentado no exemplo.
4. Configure a ferramenta de recuperação do agente para usar esse índice.
5. Teste a recuperação, as citações, a autorização e o comportamento quando não houver nenhum documento relevante.

Não alterne de `text-embedding-3-small` para outro modelo de incorporação sem verificar as dimensões e recriar/reindexar os vetores conforme necessário. Um nome como `retail-products` não é um catálogo implementado nem uma política de controle de acesso.

## 5.3 Rastreamento e monitoramento

Siga o [guia de observabilidade do exemplo](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Verifique se o recurso Application Insights necessário e a conexão já existem; se alterar as configurações de infraestrutura, use `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Envie uma solicitação de teste e inspecione os logs do aplicativo do Container App e a exibição de rastreamento do agente no Foundry. Verifique a latência, as chamadas de ferramentas, os erros e a correlação entre a solicitação e o rastreamento. Não presuma que a telemetria está conectada apenas porque a implantação foi bem-sucedida.

Mantenha `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` desabilitado, a menos que você tenha revisado explicitamente o consentimento, a remoção de dados confidenciais, a retenção e os controles de acesso. Os rastreamentos podem conter argumentos confidenciais de ferramentas ou conteúdo de documentos, mesmo quando os logs comuns do aplicativo parecem inofensivos.

## 5.4 Avaliação de agente

O ponto de entrada de avaliação do exemplo agora é [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py), não um diretório `evals/`. Na raiz do exemplo, use um ambiente Python que atenda aos requisitos documentados:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Antes de executar, conclua os [pré-requisitos da avaliação](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). Os testes carregam a configuração do `.azure/<environment>/.env` selecionado; confirme que o ambiente pretendido está selecionado. As entradas importantes incluem:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, usando o formato exigido pelo exemplo atual (a versão analisada usa `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, usado como implantação do modelo avaliador

Inspecione os testes para entender a escolha do avaliador, os limites, as funções necessárias e os custos do modelo. Uma execução concluída não é automaticamente uma avaliação de qualidade aprovada; inspecione as pontuações, os casos com falha/erro e os resultados vinculados do Foundry.

### Extensão de avaliações separada do AZD

O teste Python acima é um **fluxo de trabalho específico do exemplo**. A extensão opcional `azure.ai.evaluations` é um fluxo de trabalho diferente, com sua própria configuração `evals/azure.eval.yaml`. Ela é instalada separadamente, não está incluída no pacote `microsoft.foundry` 1.0 geralmente disponível:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

Para uma configuração completa da extensão, consulte [fluxos de trabalho de avaliação e migração](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). Desde agents extension beta.22, não use os comandos `azd ai agent eval` removidos. Instalar a extensão de avaliações não converte os testes Python do exemplo nem cria automaticamente uma configuração de avaliação.

Para um **exercício separado com agente hospedado em GA**, use uma pasta vazia fora do exemplo deste workshop e siga o [passo a passo do Foundry do ambiente local para a nuvem](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Ele usa AZD 1.37.0+, o pacote `microsoft.foundry`, Python 3.13+ e a versão atual do uv. Você inspecionará `azure.yaml`, fará testes localmente com o Agent Inspector, implantará o código-fonte para uma compilação remota do Foundry e gerará/analisará um conjunto de dados e uma rubrica antes de configurar `azd ai eval init --name quality`. Não substitua os testes deste exemplo nem presuma que a instalação do pacote altera o modelo de hospedagem.

## 5.5 Red teaming de IA e avaliação contínua

O exemplo atual fornece [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). Conclua os pré-requisitos e analise o alvo pretendido e os custos antes de executar:

```bash
pytest tests/test_red_teaming.py -s
```

Use uma implantação de teste autorizada e dados sintéticos. Analise os ataques e resultados gerados; essa verificação não comprova que um aplicativo é seguro ou está em conformidade.

O [guia de observabilidade](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) também descreve a avaliação contínua configurada na inicialização do contêiner. Ela avalia interações reais de usuários, não o tráfego de testes gerado, e o suporte do avaliador varia conforme a região. Sem interações, não há entradas de avaliação. Verifique a versão do exemplo instalada e a configuração do avaliador, em vez de presumir que todas as implantações têm os mesmos padrões.

A autenticação é separada da avaliação. Siga a configuração de identidade/acesso documentada no exemplo. Não há nenhum “fallback de autenticação básica” documentado com o qual contar para proteger um ponto de extremidade público.

## 5.6 Exercício de design: personalização para varejo

> [!WARNING]
> **Exercício de design, não uma implantação concluída**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Escreva um plano curto que aborde:

| Área | Decisão e evidências a coletar |
|------|----------------------------------|
| Responsabilidades do agente | Comece com um agente ou justifique agentes separados para Compras e Fidelidade, além da lógica de roteamento |
| Dados | Defina um conjunto de dados sintético de catálogo/recompensas e a responsabilidade pelas atualizações |
| Ferramentas | Implemente primeiro manipuladores somente de leitura; especifique autorização e validação para quaisquer gravações |
| Modelos | Escolha combinações de modelo/versão/SKU disponíveis e verifique a cota; evite provisionar modelos não utilizados |
| Recuperação | Defina a indexação, as dimensões de incorporação, as citações e os controles de acesso no nível do documento |
| Avaliação | Adicione casos de resposta esperada, perguntas sem suporte, uso de ferramentas e segurança, com limites explícitos |
| Operações | Defina a telemetria, os orçamentos de latência/erros, os limites de custo e a responsabilidade pela limpeza |

Salvar `custom-agents/shopper-agent-instructions.md` não faz com que o exemplo o carregue. Encontre o código do aplicativo que cria/atualiza o agente, conecte ali as instruções revisadas e verifique a versão resultante do agente antes de testar. As instruções não podem conceder acesso a dados ou ferramentas que você não tenha implementado.

Aplique uma alteração de cada vez, reimplante os componentes afetados e execute novamente as perguntas de linha de base e as avaliações. Mantenha uma revisão funcional para comparação. Para inspiração de arquitetura, consulte o [modelo de referência para varejo](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md), que também não é um aplicativo de varejo completo.

> [!NOTE]
> **AO FINAL DESTE LABORATÓRIO, VOCÊ DEVE TER**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Continue para [Desmontar a infraestrutura](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->