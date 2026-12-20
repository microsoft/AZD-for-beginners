# Capítulo 8: Padrões de Produção e Empresariais

**📚 Curso**: [AZD para Iniciantes](../../README.md) | **⏱️ Duração**: 2-3 horas | **⭐ Complexidade**: Avançada

---

## Descrição geral

Este capítulo aborda padrões de implementação preparados para ambientes empresariais, reforço da segurança, monitorização e otimização de custos para cargas de trabalho de IA em produção.

Esta é uma referência arquitetural, não um modelo completo de produção pronto a implementar. Os exemplos omitem detalhes de integração que terão de ser fornecidos e testados na sua própria aplicação; a leitura da lista de verificação não certifica a prontidão para produção.

> **Atualização do Foundry GA (2026-11-09):** Utilize `azd >= 1.37.0` e o `microsoft.foundry` pacote 1.0 geralmente disponível para o fluxo de trabalho do Foundry; as avaliações são instaladas separadamente. Consulte o [âmbito da versão e a migração](production-ai-practices.md#recent-release-changes-and-fixes) e o [exemplo de pipeline autenticado](production-ai-practices.md#cicd-pipeline-configuration). Esta é uma revisão da documentação, não uma validação de uma implementação em funcionamento nem uma declaração geral de disponibilidade GA para funcionalidades de pré-visualização opcionais.

> **Evidências de exemplo (2026-12-10):** Consulte o [registo de validação do azd 1.40.2](../../examples/VALIDATION.md)
> para verificações específicas de aplicações em funcionamento e lacunas ainda existentes. Essas verificações não
> comprovam a prontidão para produção, a resiliência ou a implementação dos padrões aqui descritos.

## Objetivos de aprendizagem

Ao concluir este capítulo, será capaz de:
- Implementar aplicações resilientes em várias regiões
- Implementar padrões de segurança empresariais
- Configurar uma monitorização abrangente
- Otimizar os custos à escala
- Configurar pipelines de CI/CD com AZD

---

## 📚 Lições

| # | Lição | Descrição | Duração |
|---|--------|-------------|------|
| 1 | [Práticas de IA em Produção](production-ai-practices.md) | Padrões de implementação empresariais | 90 min |

---

## 🚀 Lista de verificação de produção

- [ ] Implementação em várias regiões para resiliência
- [ ] Identidade gerida para autenticação (sem chaves)
- [ ] Application Insights para monitorização
- [ ] Orçamentos e alertas de custos configurados
- [ ] Análise de segurança ativada
- [ ] CI/Integração de pipeline de CD
- [ ] Plano de recuperação de desastres

---

## 🏗️ Padrões de arquitetura

### Padrão 1: IA de microsserviços

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### Padrão 2: IA orientada por eventos

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 Melhores práticas de segurança

```bicep
// Illustrative properties from different resources, NOT a standalone Bicep file.
// Attach identity to the application host:
identity: {
  type: 'SystemAssigned'
}

// AI account properties (also require private endpoints, DNS and app connectivity):
properties: {
  publicNetworkAccess: 'Disabled'
  networkAcls: {
    defaultAction: 'Deny'
  }
}
```

---

## 💰 Otimização de custos

| Estratégia | Principal restrição |
|----------|---------|
| Reduzir a zero (Container Apps) | Requer um acionador adequado; os outros serviços continuam a gerar custos |
| Utilizar escalões de consumo para desenvolvimento | Comparar os preços dos serviços selecionados e a carga de trabalho |
| Dimensionamento agendado | Dimensionar através de infraestrutura suportada/automatização |
| Reservas/capacidade aprovisionada | Apenas quando suportado; os compromissos podem aumentar os custos de inatividade |

Utilize o [padrão completo de recurso de orçamento](production-ai-practices.md#2-cost-monitoring-and-budgets) com uma data de início válida, âmbito de faturação, destinatários e permissões. Um orçamento envia alertas; não limita as despesas. As poupanças dependem da utilização medida e não são garantidas em percentagens.

---

## 📊 Configuração da monitorização

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 Navegação

| Direção | Capítulo |
|-----------|---------|
| **Anterior** | [Capítulo 7: Resolução de problemas](../chapter-07-troubleshooting/README.md) |
| **Curso concluído** | [Página inicial do curso](../../README.md) |

---

## 📖 Recursos relacionados

- [Guia de agentes de IA](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [Soluções multiagente](../chapter-05-multi-agent/README.md)
- [Exemplo de microsserviços](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->