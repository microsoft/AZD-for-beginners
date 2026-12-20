# Capítulo 7: Solução de problemas e depuração

**📚 Curso**: [AZD For Beginners](../../README.md) | **⏱️ Duração**: 1 a 1,5 horas | **⭐ Complexidade**: Intermediário

---

## Visão geral

Este capítulo ajuda você a diagnosticar e resolver problemas comuns ao trabalhar com o Azure Developer CLI, desde falhas de implantação até problemas específicos de IA.

> **Escopo da revisão:** As orientações sobre os comandos do capítulo foram revisadas com base em `azd 1.37.2`
> em novembro. A validação separada de exemplos de [dezembro](../../examples/VALIDATION.md)
> usa `azd 1.40.2` e registra falhas e limitações reais dos serviços.
> Substitua nomes e IDs de recursos de exemplo; nunca publique dados brutos de diagnóstico privado.

## Objetivos de aprendizagem

Ao concluir este capítulo, você poderá:
- Diagnosticar falhas comuns de implantação do AZD
- Depurar problemas de autenticação e permissões
- Resolver problemas de conectividade com serviços de IA
- Usar o Portal do Azure e a CLI para solucionar problemas

---

## 📚 Lições

| # | Lição | Descrição | Duração |
|---|--------|-------------|------|
| 1 | [Problemas comuns](common-issues.md) | Problemas frequentes | 30 min |
| 2 | [Guia de depuração](debugging.md) | Estratégias de depuração passo a passo | 45 min |
| 3 | [Solução de problemas de IA](ai-troubleshooting.md) | Problemas específicos de IA | 30 min |

---

## 🚨 Soluções rápidas

### Problemas de autenticação
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### Falhas no provisionamento
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### Conflitos de recursos
Inspecione primeiro o recurso existente e os erros de implantação. Não exclua um ambiente compartilhado ou de produção para resolver um conflito de nomenclatura. Para um **novo ambiente descartável**, use um nome exclusivo:

```bash
azd env new different-name
azd up
```

### Cota excedida
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

Alterar `AZURE_LOCATION` não move os recursos existentes e pode causar conflitos de localização em uma nova implantação.

---

## 📋 Referência de códigos de erro

| Erro | Causa | Solução |
|-------|-------|----------|
| `AuthenticationError` | Não conectado | `azd auth login` |
| `ResourceNotFound` | Recurso ausente | Verifique os nomes dos recursos |
| `QuotaExceeded` | Limites da assinatura | Solicite um aumento de cota |
| `InvalidTemplate` | Erro de sintaxe do Bicep | `az bicep build` |
| `Conflict` | O recurso já existe | Use um novo nome ou exclua o recurso |
| `Forbidden` | Permissões insuficientes | Verifique as funções do RBAC |

---

## 🔄 Redefinição e recuperação

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

A redefinição completa exclui dados e pode alterar os endpoints. Faça um backup primeiro e revise as solicitações interativas de exclusão. `--force --purge` só é apropriado em ambientes descartáveis quando a intenção é realizar uma exclusão irreversível.

---

## 🔗 Navegação

| Direção | Capítulo |
|-----------|---------|
| **Anterior** | [Capítulo 6: Pré-implantação](../chapter-06-pre-deployment/README.md) |
| **Próximo** | [Capítulo 8: Produção](../chapter-08-production/README.md) |

---

## 📖 Recursos relacionados

- [Verificações pré-implantação](../chapter-06-pre-deployment/preflight-checks.md)
- [Guia de configuração](../chapter-03-configuration/configuration.md)
- [Problemas do AZD no GitHub](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->