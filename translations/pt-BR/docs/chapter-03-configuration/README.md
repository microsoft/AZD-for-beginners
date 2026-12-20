# Capítulo 3: Configuração e autenticação

**📚 Curso**: [AZD para iniciantes](../../README.md) | **⏱️ Duração**: 90–150 minutos, incluindo prática de integração | **⭐ Complexidade**: Intermediário

---

## Visão geral

Este capítulo aborda a configuração de ambientes, padrões de autenticação e práticas recomendadas de segurança para implantações com o Azure Developer CLI.

> **Escopo da revisão:** Os comandos do capítulo foram revisados em relação a `azd 1.37.2` em novembro.
> A [validação de exemplo de dezembro](../../examples/VALIDATION.md) usa
> `azd 1.40.2` e inclui verificações selecionadas no Azure ativo, não todos os fragmentos das lições.

## Objetivos de aprendizagem

Ao concluir este capítulo, você poderá:
- Dominar a hierarquia de configuração do AZD
- Gerenciar vários ambientes (dev, staging, prod)
- Implementar autenticação segura com identidades gerenciadas
- Configurar definições específicas do ambiente

---

## 📚 Lições

| # | Lição | Descrição | Tempo |
|---|--------|-------------|------|
| 1 | [Guia de configuração](configuration.md) | Configuração e gerenciamento do ambiente | 30 min |
| 2 | [Autenticação e segurança](authsecurity.md) | Padrões de identidade gerenciada e RBAC | 30 min |

---

## 🚀 Início rápido

Execute na raiz de um **aplicativo azd já inicializado**, , não no repositório do curso. Use nomes de ambiente não utilizados se estes já existirem.

```bash
# Create multiple environments
azd env new dev
azd env new staging
azd env new prod

# Switch environments
azd env select prod

# Set environment variables
azd env set AZURE_LOCATION eastus
azd env set SKU_NAME P1v3

# View configuration
azd env get-values
```

`SKU_NAME` é ilustrativo: ele afeta a infraestrutura somente se o seu template o consumir explicitamente. Valores comuns `azd env set` são salvos localmente em texto simples; não são armazenamento seguro de segredos.

---

## 🔧 Hierarquia de configuração

Mantenha separadas três superfícies de configuração distintas: preferências globais (`azd config`), estrutura do projeto (`azure.yaml`)e valores por ambiente (`azd env`). Os sinalizadores substituem apenas as configurações que realmente suportam; não há uma sobreposição universal de variáveis de ambiente arbitrárias em `azure.yaml` ou Bicep.

---

## 🔐 Práticas recomendadas de segurança

```bash
# Runtime managed identity must be enabled in infrastructure and granted RBAC.
# To authenticate azd itself on an Azure host with an assigned identity:
# azd auth login --managed-identity

# Check AZD authentication status
azd auth login --check-status

# Optional: verify Azure CLI context if you plan to run az commands
az account show

# Re-authenticate if needed
azd auth login

# Optional: refresh Azure CLI authentication for az commands
az login
```

---

## 🔗 Navegação

| Direção | Capítulo |
|-----------|---------|
| **Anterior** | [Capítulo 2: Desenvolvimento com IA](../chapter-02-ai-development/README.md) |
| **Próximo** | [Capítulo 4: Infraestrutura](../chapter-04-infrastructure/README.md) |

---

## 📖 Recursos relacionados

- [Verificações pré-implantação](../chapter-06-pre-deployment/README.md)
- [Solução de problemas](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->