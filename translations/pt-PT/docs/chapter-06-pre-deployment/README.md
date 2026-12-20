# Capítulo 6: Planeamento e validação pré-implementação

**📚 Curso**: [AZD para principiantes](../../README.md) | **⏱️ Duração**: 2–4 horas de leitura; tempo adicional para laboratórios adaptados | **⭐ Complexidade**: Intermédia–Avançada

---

## Visão geral

Este capítulo aborda os passos essenciais de planeamento e validação a realizar antes de implementar a sua aplicação. Aprenda a evitar erros dispendiosos com um planeamento adequado da capacidade, a seleção de SKU e verificações prévias.

> **Âmbito da revisão:** As orientações sobre comandos do capítulo foram revistas em relação a `azd 1.37.2`
> em novembro. A validação separada do exemplo de [dezembro](../../examples/VALIDATION.md)
> utiliza `azd 1.40.2` e demonstra que as pré-visualizações e as quotas não são reservas de capacidade. Os fragmentos mais longos das lições não são projetos de implementação completos.
> Os fragmentos mais longos das lições não são projetos de implementação completos.

## Objetivos de aprendizagem

Ao concluir este capítulo, irá:
- Executar verificações prévias antes da implementação
- Planear a capacidade e estimar os requisitos de recursos
- Selecionar SKU adequadas para otimizar os custos
- Configurar o Application Insights para monitorização
- Compreender os padrões de coordenação multiagente e os respetivos requisitos de implementação

---

## 📚 Lições

| # | Lição | Descrição | Tempo |
|---|--------|-------------|------|
| 1 | [Verificações prévias](preflight-checks.md) | Validar a configuração antes da implementação | 15 min |
| 2 | [Planeamento da capacidade](capacity-planning.md) | Estimar os requisitos de recursos | 20 min |
| 3 | [Seleção de SKU](sku-selection.md) | Escolher os escalões de preços adequados | 15 min |
| 4 | [Application Insights](application-insights.md) | Configurar a monitorização | 20 min |
| 5 | [Padrões de coordenação](coordination-patterns.md) | Conceção avançada de orquestração multiagente | 60–75 min |

---

## 🚀 Início rápido

```bash
# Check subscription quotas
az vm list-usage --location eastus --output table

# Preview infrastructure changes (inspect template hooks before running)
azd provision --preview

# Validate Bicep syntax
az bicep build --file infra/main.bicep

# Check environment configuration
azd env get-values
```

---

## ☑️ Lista de verificação pré-implementação

### Antes de `azd provision`

- [ ] A quota foi verificada para a região
- [ ] As SKU foram selecionadas adequadamente
- [ ] A estimativa de custos foi analisada
- [ ] A convenção de nomenclatura é consistente
- [ ] Segurança/O RBAC está configurado

### Antes de `azd deploy`

- [ ] As variáveis de ambiente estão definidas
- [ ] Os segredos estão no Key Vault
- [ ] As cadeias de ligação foram verificadas
- [ ] As verificações de estado estão configuradas

---

## 💰 Guia de seleção de SKU

| Carga de trabalho | Desenvolvimento | Produção |
|----------|-------------|------------|
| Container Apps | Consumo | Consumo ou perfil de carga de trabalho dedicado, com base na carga medida |
| App Service | B1/B2 | P1v3+ |
| Modelos do Azure OpenAI | Tipo de implementação pay-as-you-go suportado | Pay-as-you-go ou débito aprovisionado; o modelo/depende da região |
| AI Search | Gratuito/Basic dentro dos limites | Escalão Basic ou Standard dimensionado de acordo com o índice, as réplicas e a carga de consultas |

---

## 🔗 Navegação

| Direção | Capítulo |
|-----------|---------|
| **Anterior** | [Capítulo 5: Multiagente](../chapter-05-multi-agent/README.md) |
| **Seguinte** | [Capítulo 7: Resolução de problemas](../chapter-07-troubleshooting/README.md) |

---

## 📖 Recursos relacionados

- [Guia de configuração](../chapter-03-configuration/configuration.md)
- [Guia de implementação](../chapter-04-infrastructure/deployment-guide.md)
- [Problemas comuns](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->