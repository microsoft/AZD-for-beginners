# Capítulo 3: Configuração e autenticação

**📚 Curso**: [AZD For Beginners](../../README.md) | **⏱️ Duração**: 90–150 minutos, incluindo prática de integração | **⭐ Complexidade**: Intermédia

---

## Descrição geral

Este capítulo aborda a configuração de ambientes, os padrões de autenticação e as melhores práticas de segurança para implementações com o Azure Developer CLI.

> **Âmbito da revisão:** Os comandos do capítulo foram revistos com base em `azd 1.37.2` em novembro.
> A validação separada do [exemplo de dezembro](../../examples/VALIDATION.md) utiliza
> `azd 1.40.2` e inclui verificações selecionadas em direto no Azure, não todos os fragmentos das lições.

## Objetivos de aprendizagem

Ao concluir este capítulo, irá:
- Dominar a hierarquia de configuração do AZD
- Gerir vários ambientes (desenvolvimento, preparação, produção)
- Implementar autenticação segura com identidades geridas
- Configurar definições específicas do ambiente

---

## 📚 Lições

| # | Lição | Descrição | Tempo |
|---|--------|-------------|------|
| 1 | [Guia de configuração](configuration.md) | Configuração e gestão de ambientes | 30 min |
| 2 | [Autenticação e segurança](authsecurity.md) | Padrões de identidade gerida e RBAC | 30 min |

---

## 🚀 Início rápido

Execute a partir da raiz de uma aplicação **azd já inicializada**, e não do repositório do curso. Utilize nomes de ambientes não utilizados, caso estes já existam.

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

`SKU_NAME` é meramente ilustrativo: só afeta a infraestrutura se o seu modelo o utilizar explicitamente. Os valores normais de `azd env set` são guardados localmente em texto simples; não constituem um armazenamento seguro de segredos.

---

## 🔧 Hierarquia de configuração

Mantenha separadas três superfícies de configuração diferentes: preferências globais (`azd config`), estrutura do projeto (`azure.yaml`)e valores por ambiente (`azd env`). Os sinalizadores substituem apenas as definições que suportam; não existe uma sobreposição universal de variáveis de ambiente arbitrárias sobre `azure.yaml` ou Bicep.

---

## 🔐 Melhores práticas de segurança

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
| **Seguinte** | [Capítulo 4: Infraestrutura](../chapter-04-infrastructure/README.md) |

---

## 📖 Recursos relacionados

- [Verificações pré-implementação](../chapter-06-pre-deployment/README.md)
- [Resolução de problemas](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->