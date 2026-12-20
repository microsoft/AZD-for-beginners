# Capítulo 7: Resolução de problemas e depuração

**📚 Curso**: [AZD para principiantes](../../README.md) | **⏱Duração**: 1–1,5 horas | **⭐ Complexidade**: Intermédia

---

## Descrição geral

Este capítulo ajuda-o a diagnosticar e resolver problemas comuns ao trabalhar com o Azure Developer CLI. Desde falhas de implementação a problemas específicos de IA.

> **Âmbito da revisão:** As orientações de comandos do capítulo foram revistas com base em `azd 1.37.2`
> em novembro. A validação independente de [exemplos de dezembro](../../examples/VALIDATION.md)
> utiliza `azd 1.40.2` e regista falhas e limitações reais dos serviços.
> Substitua os nomes e os IDs de recursos de exemplo; nunca publique diagnósticos privados sem os ocultar.

## Objetivos de aprendizagem

Ao concluir este capítulo, será capaz de:
- Diagnosticar falhas comuns de implementação do AZD
- Depurar problemas de autenticação e permissões
- Resolver problemas de conectividade dos serviços de IA
- Utilizar o Portal do Azure e a CLI para resolver problemas

---

## 📚 Lições

| # | Lição | Descrição | Tempo |
|---|--------|-------------|------|
| 1 | [Problemas comuns](common-issues.md) | Problemas encontrados com frequência | 30 min |
| 2 | [Guia de depuração](debugging.md) | Estratégias de depuração passo a passo | 45 min |
| 3 | [Resolução de problemas de IA](ai-troubleshooting.md) | Problemas específicos de IA | 30 min |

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

### Falhas de aprovisionamento
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### Conflitos de recursos
Comece por inspecionar o recurso existente e os erros de implementação. Não elimine um ambiente partilhado ou de produção para resolver um conflito de nomes. Para um **novo ambiente descartável**, utilize um nome exclusivo:

```bash
azd env new different-name
azd up
```

### Quota excedida
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

Alterar `AZURE_LOCATION` não migra os recursos existentes e pode causar conflitos de localização numa nova implementação.

---

## 📋 Referência de códigos de erro

| Erro | Causa | Solução |
|-------|-------|----------|
| `AuthenticationError` | Sessão não iniciada | `azd auth login` |
| `ResourceNotFound` | Recurso em falta | Verifique os nomes dos recursos |
| `QuotaExceeded` | Limites da subscrição | Peça um aumento da quota |
| `InvalidTemplate` | Erro de sintaxe do Bicep | `az bicep build` |
| `Conflict` | O recurso já existe | Utilize um nome novo ou elimine-o |
| `Forbidden` | Permissões insuficientes | Verifique as funções RBAC |

---

## 🔄 Reposição e recuperação

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

A reposição completa elimina dados e pode alterar pontos finais. Faça primeiro uma cópia de segurança e reveja os pedidos de confirmação de eliminação. `--force --purge` só é adequada para ambientes descartáveis quando se pretende uma eliminação irreversível.

---

## 🔗 Navegação

| Direção | Capítulo |
|-----------|---------|
| **Anterior** | [Capítulo 6: Pré-implementação](../chapter-06-pre-deployment/README.md) |
| **Seguinte** | [Capítulo 8: Produção](../chapter-08-production/README.md) |

---

## 📖 Recursos relacionados

- [Verificações pré-implementação](../chapter-06-pre-deployment/preflight-checks.md)
- [Guia de configuração](../chapter-03-configuration/configuration.md)
- [Problemas no GitHub do AZD](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->