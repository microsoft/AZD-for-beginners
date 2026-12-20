# Capítulo 5: Soluções de IA multiagente

**📚 Curso**: [AZD para principiantes](../../README.md) | **⏱️ Duração**: 2–3 horas | **⭐ Complexidade**: Avançado

---

## Visão geral

Este capítulo aborda padrões avançados de arquitetura multiagente, orquestração de agentes e o trabalho de conceção necessário para implementações em produção.

> **Âmbito da revisão:** As orientações sobre os comandos do capítulo foram revistas com base em `azd 1.37.2`
> em novembro. A [validação da amostra de dezembro](../../examples/VALIDATION.md)
> utiliza `azd 1.40.2`; as chamadas ao modelo de retalho não certificam uma aplicação multiagente funcional.

## Objetivos de aprendizagem

Ao concluir este capítulo, irá:
- Compreender padrões de arquitetura multiagente
- Implementar sistemas coordenados de agentes de IA
- Implementar a comunicação entre agentes
- Identificar os requisitos de implementação e operacionais antes da entrada em produção

---

## 📚 Lições

| # | Lição | Descrição | Tempo |
|---|--------|-------------|------|
| 1 | [Noções básicas de sistemas multiagente](multi-agent-basics.md) | Prática: implemente uma aplicação multiagente funcional com `azd up` | 45 min |
| 2 | [Padrões de coordenação](../chapter-06-pre-deployment/coordination-patterns.md) | Estratégias de orquestração de agentes (continua no Capítulo 6) | 30 min |
| 3 | [Implementação de modelos ARM](../../examples/retail-multiagent-arm-template/README.md) | Estrutura de infraestrutura e verificações de modelos sintéticos; sem aplicação de agentes | Dependente do plano |

> **Comece pela Lição 1.** É a única lição totalmente prática e implementável deste capítulo. A Lição 2 encontra-se no Capítulo 6 (é partilhada com o planeamento pré-implementação), e a [Solução multiagente para o retalho](../../examples/retail-scenario.md) é um esquema de arquitetura — uma referência de conceção, não um modelo que se implementa com um único comando.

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

> **Qual é a abordagem?** Utilize `azd init --template` de forma interativa, ou `azd ai agent init` para adotar um projeto de agentes atual. Consulte a `azd ai agent init --template <path-to-azure.yaml>` referência da CLI de IA do AZD [referência da CLI de IA do AZD](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) para conhecer os requisitos de versão e a migração da avaliação.

Execute estas alternativas em pastas vazias separadas. O fluxo de trabalho do Foundry GA requer `azd >= 1.37.0`; o respetivo fluxo interativo não gera o pipeline personalizado do Service Bus da lição sobre coordenação. Para testes locais, implementação de código e limpeza de projetos novos ou reutilizados, siga o [tutorial de agentes alojados](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Arquitetura multiagente

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Solução em destaque: Multiagente para o retalho

A [Solução multiagente para o retalho](../../examples/retail-scenario.md) propõe
a seguinte arquitetura; estes agentes não são implementados pelos seus contentores de marcador de posição
:

- **Agente do cliente**: Processa as interações e preferências dos utilizadores
- **Agente de inventário**: Gere o stock e o processamento de encomendas
- **Orquestrador**: Coordena os agentes
- **Memória partilhada**: Gestão do contexto entre agentes

### Serviços utilizados

| Serviço | Finalidade |
|---------|---------|
| Modelos do Microsoft Foundry | Compreensão da linguagem |
| Azure AI Search | Catálogo de produtos |
| Cosmos DB | Estado e memória do agente |
| Container Apps | Alojamento de agentes |
| Application Insights | Monitorização |

---

## 🔗 Navegação

| Direção | Capítulo |
|-----------|---------|
| **Anterior** | [Capítulo 4: Infraestrutura](../chapter-04-infrastructure/README.md) |
| **Seguinte** | [Capítulo 6: Pré-implementação](../chapter-06-pre-deployment/README.md) |

---

## 📖 Recursos relacionados

- [Guia de agentes de IA](../chapter-02-ai-development/agents.md)
- [Práticas de IA para produção](../chapter-08-production/production-ai-practices.md)
- [Resolução de problemas de IA](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->