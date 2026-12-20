# Capítulo 5: Soluções de IA multiagente

**📚 Curso**: [AZD para iniciantes](../../README.md) | **⏱️ Duração**: 2–3 horas | **⭐ Complexidade**: Avançado

---

## Visão geral

Este capítulo aborda padrões avançados de arquitetura multiagente, orquestração de agentes e o trabalho de design necessário para implantações em produção.

> **Escopo da revisão:** As orientações sobre comandos do capítulo foram revisadas com base em `azd 1.37.2`
> em novembro. A [validação da amostra de dezembro](../../examples/VALIDATION.md)
> usa `azd 1.40.2`; as chamadas ao modelo de varejo não certificam um aplicativo multiagente funcional.

## Objetivos de aprendizagem

Ao concluir este capítulo, você será capaz de:
- Compreender padrões de arquitetura multiagente
- Implantar sistemas coordenados de agentes de IA
- Implementar comunicação entre agentes
- Identificar os requisitos de implementação e operação antes da entrada em produção

---

## 📚 Aulas

| # | Aula | Descrição | Tempo |
|---|--------|-------------|------|
| 1 | [Noções básicas de multiagentes](multi-agent-basics.md) | Prática: implante um aplicativo multiagente funcional com `azd up` | 45 min |
| 2 | [Padrões de coordenação](../chapter-06-pre-deployment/coordination-patterns.md) | Estratégias de orquestração de agentes (continua no Capítulo 6) | 30 min |
| 3 | [Implantação de modelo ARM](../../examples/retail-multiagent-arm-template/README.md) | Estrutura de infraestrutura e verificações sintéticas de modelo; nenhum aplicativo de agente | Depende do plano |

> **Comece pela Aula 1.** É a única aula totalmente prática e implantável deste capítulo. A Aula 2 está no Capítulo 6 (ela também é abordada no planejamento pré-implantação), e a [Solução multiagente para o varejo](../../examples/retail-scenario.md) é um modelo de arquitetura — uma referência de design, não um modelo que pode ser implantado com um único comando.

---

## 🚀 Início rápido

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **Qual abordagem?** Use `azd init --template` para começar com um exemplo funcional. Use `azd ai agent init` interativamente ou `azd ai agent init --template <path-to-azure.yaml>` para adotar um projeto de agente atual. Consulte a [referência da CLI do AZD AI](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) para ver os requisitos de versão e a migração da avaliação.

Execute essas alternativas em pastas vazias separadas. O fluxo de trabalho do Foundry em disponibilidade geral requer `azd >= 1.37.0`; o fluxo interativo não gera o pipeline personalizado do Service Bus da aula sobre coordenação. Para testes locais, implantação de código e limpeza de projetos novos ou reutilizados, siga o [guia passo a passo de agentes hospedados](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Arquitetura multiagente

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Solução em destaque: multiagente para o varejo

A [Solução multiagente para o varejo](../../examples/retail-scenario.md) propõe
a seguinte arquitetura; esses agentes não são implementados pelos contêineres de espaço reservado
dela:

- **Agente do cliente**: Gerencia as interações e preferências do usuário
- **Agente de inventário**: Gerencia o estoque e o processamento de pedidos
- **Orquestrador**: Coordena os agentes
- **Memória compartilhada**: Gerenciamento de contexto entre agentes

### Serviços utilizados

| Serviço | Finalidade |
|---------|---------|
| Modelos do Microsoft Foundry | Compreensão da linguagem |
| Azure AI Search | Catálogo de produtos |
| Cosmos DB | Estado e memória do agente |
| Container Apps | Hospedagem de agentes |
| Application Insights | Monitoramento |

---

## 🔗 Navegação

| Direção | Capítulo |
|-----------|---------|
| **Anterior** | [Capítulo 4: Infraestrutura](../chapter-04-infrastructure/README.md) |
| **Próximo** | [Capítulo 6: Pré-implantação](../chapter-06-pre-deployment/README.md) |

---

## 📖 Recursos relacionados

- [Guia de agentes de IA](../chapter-02-ai-development/agents.md)
- [Práticas de IA para produção](../chapter-08-production/production-ai-practices.md)
- [Solução de problemas de IA](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->