# Capítulo 8: Padrões de produção e empresariais

**📚 Curso**: [AZD For Beginners](../../README.md) | **⏱️ Duração**: 2–3 horas | **⭐ Complexidade**: Avançado

---

## Visão geral

Este capítulo aborda padrões de implantação prontos para uso empresarial, fortalecimento da segurança, monitoramento e otimização de custos para cargas de trabalho de IA em produção.

Esta é uma referência arquitetural, não um modelo completo de produção pronto para implantação. Os exemplos omitem detalhes de integração que devem ser fornecidos e testados em seu próprio aplicativo; ler a lista de verificação não certifica a prontidão para produção.

> **Atualização sobre disponibilidade geral do Foundry (2026-11-09):** Use `azd >= 1.37.0` e o `microsoft.foundry` pacote 1.0 disponível de forma geral para o fluxo de trabalho do Foundry; as avaliações são instaladas separadamente. Consulte [escopo da versão e migração](production-ai-practices.md#recent-release-changes-and-fixes) e o [exemplo de pipeline autenticado](production-ai-practices.md#cicd-pipeline-configuration). Esta é uma revisão da documentação, não uma validação de implantação ao vivo nem uma declaração geral de disponibilidade para recursos opcionais em versão prévia.

> **Evidências de exemplo (2026-12-10):** Consulte o [registro de validação do azd 1.40.2](../../examples/VALIDATION.md)
> para verificações específicas de aplicativos ao vivo e lacunas restantes. Essas verificações não
> comprovam a prontidão para produção, a resiliência ou a implantação dos padrões apresentados aqui.

## Objetivos de aprendizagem

Ao concluir este capítulo, você poderá:
- Implantar aplicativos resilientes em várias regiões
- Implementar padrões de segurança empresariais
- Configurar monitoramento abrangente
- Otimizar custos em escala
- Configurar CI/pipelines de CD com AZD

---

## 📚 Lições

| # | Lição | Descrição | Tempo |
|---|--------|-------------|------|
| 1 | [Práticas de IA em produção](production-ai-practices.md) | Padrões de implantação empresarial | 90 min |

---

## 🚀 Lista de verificação de produção

- [ ] Implantação em várias regiões para resiliência
- [ ] Identidade gerenciada para autenticação (sem chaves)
- [ ] Application Insights para monitoramento
- [ ] Orçamentos e alertas de custo configurados
- [ ] Verificação de segurança habilitada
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

### Padrão 2: IA orientada a eventos

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 Práticas recomendadas de segurança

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
| Escalar até zero (Container Apps) | Requer um gatilho adequado; outros serviços ainda geram custos |
| Use níveis de consumo para desenvolvimento | Compare os preços dos serviços selecionados e a carga de trabalho |
| Escalonamento agendado | Escalonar por meio de infraestrutura compatível/automação |
| Reservas/capacidade provisionada | Somente quando houver suporte; os compromissos podem aumentar os custos de recursos ociosos |

Use o [padrão completo de recurso de orçamento](production-ai-practices.md#2-cost-monitoring-and-budgets) com uma data de início válida, escopo de cobrança, destinatários e permissões. Um orçamento envia alertas; ele não limita os gastos. A economia depende da utilização medida e não há garantia de percentuais específicos.

---

## 📊 Configuração do monitoramento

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
| **Anterior** | [Capítulo 7: Solução de problemas](../chapter-07-troubleshooting/README.md) |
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
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->