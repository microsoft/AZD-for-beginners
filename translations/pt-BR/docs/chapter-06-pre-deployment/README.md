# Capítulo 6: Planejamento e validação pré-implantação

**📚 Curso**: [AZD para iniciantes](../../README.md) | **⏱️ Duração**: 2 a 4 horas de leitura; tempo adicional para laboratórios adaptados | **⭐ Complexidade**: Intermediário a avançado

---

## Visão geral

Este capítulo aborda etapas essenciais de planejamento e validação antes de implantar seu aplicativo. Aprenda a evitar erros dispendiosos com o planejamento adequado da capacidade, a seleção de SKUs e as verificações prévias.

> **Escopo da revisão:** As orientações de comandos deste capítulo foram revisadas com base em `azd 1.37.2`
> em novembro. A validação separada do exemplo de [dezembro](../../examples/VALIDATION.md)
> usa `azd 1.40.2` e demonstra que prévias e cotas não são reservas de capacidade
> Trechos de lições mais longos não são projetos de implantação completos.

## Objetivos de aprendizagem

Ao concluir este capítulo, você será capaz de:
- Executar verificações prévias antes da implantação
- Planejar a capacidade e estimar os requisitos de recursos
- Selecionar SKUs adequados para otimizar custos
- Configurar o Application Insights para monitoramento
- Entender padrões de coordenação multiagente e seus requisitos de implantação

---

## 📚 Lições

| # | Lição | Descrição | Tempo |
|---|--------|-------------|------|
| 1 | [Verificações prévias](preflight-checks.md) | Validar a configuração antes da implantação | 15 min |
| 2 | [Planejamento de capacidade](capacity-planning.md) | Estimar os requisitos de recursos | 20 min |
| 3 | [Seleção de SKU](sku-selection.md) | Escolher os níveis de preço adequados | 15 min |
| 4 | [Application Insights](application-insights.md) | Configurar o monitoramento | 20 min |
| 5 | [Padrões de coordenação](coordination-patterns.md) | Design avançado de orquestração multiagente | 60 a 75 min |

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

## ☑️ Lista de verificação pré-implantação

### Antes da implantação `azd provision`

- [ ] Cota verificada para a região
- [ ] SKUs selecionados adequadamente
- [ ] Estimativa de custos revisada
- [ ] Convenção de nomenclatura consistente
- [ ] Segurança/RBAC configurado

### Antes da implantação `azd deploy`

- [ ] Variáveis de ambiente definidas
- [ ] Segredos no Key Vault
- [ ] Strings de conexão verificadas
- [ ] Verificações de integridade configuradas

---

## 💰 Guia de seleção de SKU

| Carga de trabalho | Desenvolvimento | Produção |
|----------|-------------|------------|
| Container Apps | Consumo | Consumo ou perfil de carga de trabalho dedicado, com base na carga medida |
| App Service | B1/B2 | P1v3+ |
| Modelos do Azure OpenAI | Tipo de implantação compatível com pagamento conforme o uso | Pagamento conforme o uso ou taxa de transferência provisionada; o modelo depende da/região |
| AI Search | Gratuito/Basic dentro dos limites | Camada Basic ou Standard dimensionada de acordo com o índice, as réplicas e a carga de consultas |

---

## 🔗 Navegação

| Direção | Capítulo |
|-----------|---------|
| **Anterior** | [Capítulo 5: Multiagente](../chapter-05-multi-agent/README.md) |
| **Próximo** | [Capítulo 7: Solução de problemas](../chapter-07-troubleshooting/README.md) |

---

## 📖 Recursos relacionados

- [Guia de configuração](../chapter-03-configuration/configuration.md)
- [Guia de implantação](../chapter-04-infrastructure/deployment-guide.md)
- [Problemas comuns](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->