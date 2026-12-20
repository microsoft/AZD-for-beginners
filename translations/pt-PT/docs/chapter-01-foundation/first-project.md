# O seu primeiro projeto - Tutorial prático

**Navegação do capítulo:**
- **📚 Página inicial do curso**: [AZD para principiantes](../../README.md)
- **📖 Capítulo atual**: Capítulo 1 - Fundamentos e início rápido
- **⬅️ Anterior**: [Instalação e configuração](installation.md)
- **➡️ Seguinte**: [Traga a sua própria aplicação](bring-your-own-app.md)
- **🚀 Capítulo seguinte**: [Capítulo 2: Desenvolvimento com IA em primeiro lugar](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Introdução

Bem-vindo ao seu primeiro projeto do Azure Developer CLI! Vai implementar uma aplicação de tarefas com um frontend React, uma API Node.js e o Azure Cosmos DB. O modelo mantém o nome histórico `todo-nodejs-mongo`; a infraestrutura atual utiliza o Cosmos DB for NoSQL, por isso consulte o README transferido e o `infra/` em vez de deduzir a API da base de dados a partir do nome.

> Revisto com base em `azd 1.37.2` e no modelo público em novembro de 2026. Os exemplos abaixo utilizam Bash; a extração de JSON também requer `jq`. As implementações do Azure implicam custos e não foram executadas durante esta revisão.

> **Aviso sobre o modelo arquivado (2026-12-10):** Os repositórios externos `todo-*` utilizados neste tutorial histórico
> estão agora arquivados. A compatibilidade das respetivas dependências e/ambientes de execução
> não foi verificada pelos testes de exemplo atuais deste curso. Para uma primeira implementação
> com manutenção ativa, siga o tutorial da
> [API Flask local](../../examples/container-app/simple-flask-api/README.md).
> Não considere os comandos do modelo antigo abaixo como o percurso atualmente recomendado.

## Objetivos de aprendizagem

Ao concluir este tutorial, irá:
- Dominar o fluxo de inicialização de projetos azd através de modelos
- Compreender a estrutura dos projetos do Azure Developer CLI e os ficheiros de configuração
- Executar a implementação completa de uma aplicação no Azure, incluindo o aprovisionamento da infraestrutura
- Implementar atualizações da aplicação e estratégias de nova implementação
- Gerir vários ambientes de desenvolvimento e preparação
- Aplicar práticas de limpeza de recursos e gestão de custos

## Resultados de aprendizagem

No final, será capaz de:
- Inicializar e configurar autonomamente projetos azd a partir de modelos
- Explorar e modificar eficazmente as estruturas de projetos azd
- Implementar aplicações de pilha completa no Azure com comandos únicos
- Resolver problemas comuns de implementação e autenticação
- Gerir vários ambientes do Azure para diferentes fases de implementação
- Implementar fluxos de trabalho de implementação contínua para atualizações de aplicações

## Introdução

### Lista de verificação de pré-requisitos
- ✅ Azure Developer CLI instalado ([Guia de instalação](installation.md))
- ✅ Autenticação AZD concluída com `azd auth login`
- ✅ Git instalado no seu sistema
- ✅ Node.js 22 LTS (ou uma versão suportada exigida pelo modelo transferido)
- ✅ Visual Studio Code (recomendado)

Antes de continuar, execute o validador de configuração a partir da raiz do repositório:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### Verificar a configuração
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Verificar a autenticação opcional do Azure CLI

```bash
az account show
```

### Verificar a versão do Node.js
```bash
node --version
```

## Passo 1: Escolher e inicializar um modelo

Vamos começar com um modelo popular de aplicação de tarefas, que inclui um frontend React e um backend de API Node.js.

```bash
# Browse available templates
azd template list

# Initialize the todo app template
mkdir my-first-azd-app
cd my-first-azd-app
azd init --template todo-nodejs-mongo .

# Follow the prompts:
# - Enter an environment name: "dev"
# - Choose a subscription (if you have multiple)
# - Choose a region: "East US 2" (or your preferred region)
```

### O que aconteceu?
- O código do modelo foi transferido para o diretório local
- Foi criado um ficheiro `azure.yaml` com definições de serviços
- Foi configurado código de infraestrutura no diretório `infra/` directory
- Foi criada uma configuração de ambiente

## Passo 2: Explorar a estrutura do projeto

Vamos analisar o que o azd criou:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

Deverá ver:
```
my-first-azd-app/
├── .azure/
│   ├── config.json              # Selected local environment
│   └── dev/                     # Environment-specific files
├── .devcontainer/               # Development container config
├── .github/workflows/           # GitHub Actions CI/CD
├── .vscode/                     # VS Code settings
├── infra/                       # Infrastructure as code (Bicep)
│   ├── main.bicep              # Main infrastructure template
│   ├── main.parameters.json     # Parameters for deployment
│   └── app/                    # Application infrastructure modules
├── src/
│   ├── api/                    # Node.js backend API
│   │   ├── src/               # API source code
│   │   └── package.json       # Node.js dependencies
│   └── web/                   # React frontend
│       ├── src/               # React source code
│       └── package.json       # React dependencies
├── azure.yaml                  # azd project configuration
└── README.md                   # Project documentation
```

### Ficheiros principais a conhecer

**azure.yaml** - O elemento central do seu projeto azd:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - Definição da infraestrutura:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## Passo 3: Personalizar o projeto (Opcional)

Antes de implementar, pode personalizar a aplicação:

### Modificar o frontend
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Faça uma alteração simples:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Configurar variáveis de ambiente
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

Estes dois valores personalizados demonstram apenas o armazenamento local. O modelo predefinido não utiliza `WEBSITE_TITLE` nem `API_VERSION`, pelo que não alteram a aplicação. A edição explícita do código acima altera o título apresentado.

## Passo 4: Implementar no Azure

Agora vem a parte emocionante: implementar tudo no Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### O que acontece durante a implementação?

O fluxo de trabalho aprovisiona a infraestrutura e empacota o código/implementa o código. A ordem exata pode ser personalizada através de `workflows.up` em `azure.yaml`; este modelo especifica primeiro o aprovisionamento e depois a implementação. Não conte com uma ordem universal das fases para todos os modelos.

### Resultado esperado
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## Passo 5: Testar a aplicação

### Aceder à aplicação
Clique no URL apresentado no resultado da implementação ou obtenha-o em qualquer altura:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Testar a aplicação de tarefas
1. **Adicionar uma tarefa** - Clique em «Add Todo» e introduza uma tarefa
2. **Marcar como concluída** - Assinale as tarefas concluídas
3. **Eliminar tarefas** - Remova as tarefas de que já não precisa

### Monitorizar a aplicação
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Verificar a implementação

Antes de avançar, percorra esta lista de verificação rápida para confirmar que tudo funciona realmente — não presuma que «a implementação foi bem-sucedida» significa que «a aplicação funciona»:

```bash
# 1. Confirm the endpoint exists and is reachable
azd show

# 2. Smoke-test the endpoint (expects HTTP 200)
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
curl --fail --show-error --location "$WEB_URL"

# 3. Test the API's actual list route (the template has no /health route)
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail --show-error "$API_URL/lists"
```

**A implementação está verificada quando:**
- ✅ `azd show` apresenta um URL de ponto final acessível
- ✅ O URL abre no browser sem erros
- ✅ As funcionalidades principais funcionam (adicionar/concluir/eliminar uma tarefa)
- ✅ `azd monitor --logs` mostra pedidos recebidos sem erros inesperados

Se alguma verificação falhar, consulte [o Capítulo 7: Resolução de problemas](../chapter-07-troubleshooting/README.md).

## Passo 6: Efetuar alterações e implementar novamente

Vamos fazer uma alteração e ver como é fácil atualizar:

### Modificar a API
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Adicionar um cabeçalho de resposta personalizado:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Implementar apenas as alterações ao código
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## Passo 7: Gerir vários ambientes

Crie um ambiente de preparação para testar as alterações antes da produção:

```bash
# Create a new staging environment
azd env new staging

# Deploy to staging
azd up

# Switch back to dev environment
azd env select dev

# List all environments
azd env list
```

### Comparação de ambientes
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## Passo 8: Limpar os recursos

Quando terminar as experiências, limpe os recursos para evitar custos contínuos:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Aplicação clássica vs. aplicação com IA: o mesmo fluxo de trabalho

Acabou de implementar uma aplicação Web tradicional. Mas e se quisesse implementar uma aplicação com IA — por exemplo, uma aplicação de chat baseada nos modelos do Microsoft Foundry?

A boa notícia: **o fluxo de trabalho é idêntico.**

| Passo | Aplicação clássica de tarefas | Aplicação de chat com IA |
|------|-----------------|-------------|
| Inicializar (diretório vazio) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Autenticar | `azd auth login` | `azd auth login` |
| Implementar | `azd up` | `azd up` |
| Monitorizar | `azd monitor` | `azd monitor` |
| Limpar | `azd down --force --purge` | `azd down --force --purge` |

Os comandos do ciclo de vida são os mesmos, mas os pré-requisitos diferem. Um modelo de IA pode exigir acesso a modelos, quota regional, ingestão de dados e configuração adicional. Leia o respetivo README antes da implementação; `azd up` não consegue fornecer as permissões ou a quota em falta.

Este é o princípio fundamental do azd: **um fluxo de trabalho, qualquer carga de trabalho.** As competências que praticou neste tutorial — inicializar, implementar, monitorizar, implementar novamente e limpar — aplicam-se igualmente a aplicações e agentes de IA.

---

## O que aprendeu

Parabéns! Concluiu com êxito as seguintes tarefas:
- ✅ Inicializou um projeto azd a partir de um modelo
- ✅ Explorou a estrutura do projeto e os ficheiros principais
- ✅ Implementou uma aplicação de pilha completa no Azure
- ✅ Alterou o código e implementou novamente
- ✅ Geriu vários ambientes
- ✅ Limpou os recursos

## 🎯 Exercícios de validação de competências

### Exercício 1: Implementar outro modelo (15 minutos)
**Objetivo**: Demonstrar domínio do fluxo de trabalho de inicialização e implementação do azd

```bash
# Try Python + MongoDB stack
mkdir todo-python && cd todo-python
azd init --template todo-python-mongo .
azd up

# Verify deployment
azd show
curl --fail "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Clean up
azd down --force --purge
```

**Critérios de sucesso:**
- [ ] A aplicação é implementada sem erros
- [ ] É possível aceder ao URL da aplicação no browser
- [ ] A aplicação funciona corretamente (adicionar/remover tarefas)
- [ ] Todos os recursos foram limpos com êxito

### Exercício 2: Personalizar a configuração (20 minutos)
**Objetivo**: Praticar o armazenamento local de valores de ambiente sem o confundir com a configuração em tempo de execução

```bash
# Return to your original my-first-azd-app directory first

# Create custom environment
azd env new custom-config

# Set custom variables
azd env set APP_TITLE "My Custom Todo App"
azd env set API_VERSION "2.0.0"
azd env set ENABLE_DEBUG "true"

# Verify variables
azd env get-values | grep APP_TITLE

# Check one value exactly; expected: My Custom Todo App
azd env get-value APP_TITLE
```

**Critérios de sucesso:**
- [ ] Ambiente personalizado criado com êxito
- [ ] Variáveis de ambiente definidas e recuperáveis
- [ ] `azd env get-value APP_TITLE` apresenta `My Custom Todo App`
- [ ] É possível explicar por que motivo estes valores não alteram a aplicação predefinida, a menos que o código/ou a infraestrutura os utilize

### Exercício 3: Fluxo de trabalho com vários ambientes (25 minutos)
**Objetivo**: Dominar a gestão de ambientes e as estratégias de implementação

```bash
# Create dev environment
azd env new dev-$(whoami)
azd env set ENVIRONMENT_TYPE dev
azd env set LOG_LEVEL debug
azd up

# Note dev URL
DEV_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Dev: $DEV_URL"

# Create staging environment
azd env new staging-$(whoami)
azd env set ENVIRONMENT_TYPE staging
azd env set LOG_LEVEL info
azd up

# Note staging URL
STAGING_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Staging: $STAGING_URL"

# Compare environments
azd env list

# Test both environments
curl --fail "$DEV_URL"
curl --fail "$STAGING_URL"

# Clean up both
azd env select dev-$(whoami) && azd down --force --purge
azd env select staging-$(whoami) && azd down --force --purge
```

**Critérios de sucesso:**
- [ ] Dois ambientes criados com configurações diferentes
- [ ] Ambos os ambientes implementados com êxito
- [ ] É possível alternar entre ambientes utilizando `azd env select`
- [ ] As variáveis de ambiente diferem entre os ambientes
- [ ] Ambos os ambientes foram limpos com êxito

## 📊 O seu progresso

**Tempo investido**: ~60-90 minutos  
**Competências adquiridas**:
- ✅ Inicialização de projetos com base em modelos
- ✅ Aprovisionamento de recursos do Azure
- ✅ Fluxos de trabalho de implementação de aplicações
- ✅ Gestão de ambientes
- ✅ Gestão da configuração
- ✅ Limpeza de recursos e gestão de custos

**Próximo nível**: Está preparado para o [Guia de configuração](../chapter-03-configuration/configuration.md) para aprender padrões avançados de configuração!

## Resolução de problemas comuns

### Erros de autenticação
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Falhas de implementação
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Conflitos de nomes de recursos
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Porta/Problemas de rede
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Passos seguintes

Agora que concluiu o seu primeiro projeto, explore estes tópicos avançados:

### 1. Personalizar a infraestrutura
- [Infraestrutura como código](../chapter-04-infrastructure/provisioning.md)
- [Adicionar infraestrutura de base de dados](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. Configurar CI/CD
- [Guia de implementação](../chapter-04-infrastructure/deployment-guide.md) - Fluxos de trabalho completos de CI/CD
- [Documentação do Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - Configuração do pipeline

### 3. Boas práticas de produção
- [Guia de implementação](../chapter-04-infrastructure/deployment-guide.md) - Segurança, desempenho e monitorização

### 4. Explorar mais modelos
```bash
# Browse templates by category
azd template list --filter web
azd template list --filter api
azd template list --filter database

# Try different technology stacks
# Choose ONE in a new empty directory, not all three in the same project
azd init --template todo-python-mongo .
# azd init --template todo-csharp-sql .
# azd init --template todo-java-mongo .
```

## Recursos adicionais

### Materiais de aprendizagem
- [Documentação do Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Centro de Arquitetura do Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Estrutura Well-Architected do Azure](https://learn.microsoft.com/en-us/azure/well-architected/)

### Comunidade e suporte
- [GitHub do Azure Developer CLI](https://github.com/Azure/azure-dev)
- [Comunidade de programadores do Azure](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Modelos e exemplos
- [Galeria oficial de modelos](https://azure.github.io/awesome-azd/)
- [Contributos da comunidade para modelos](https://github.com/Azure/awesome-azd)
- [Código-fonte do modelo de tarefas](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Parabéns por concluir o seu primeiro projeto azd!** Está agora preparado para criar e implementar aplicações incríveis no Azure com confiança.

---

**Navegação do capítulo:**
- **📚 Página inicial do curso**: [AZD para principiantes](../../README.md)
- **📖 Capítulo atual**: Capítulo 1 - Fundamentos e início rápido
- **⬅️ Anterior**: [Instalação e configuração](installation.md)
- **➡️ Seguinte**: [Traga a sua própria aplicação](bring-your-own-app.md)
- **🚀 Capítulo seguinte**: [Capítulo 2: Desenvolvimento com IA em primeiro lugar](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->