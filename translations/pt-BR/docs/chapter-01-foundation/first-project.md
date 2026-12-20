# Seu primeiro projeto - Tutorial prático

**Navegação do capítulo:**
- **📚 Início do curso**: [AZD para iniciantes](../../README.md)
- **📖 Capítulo atual**: Capítulo 1 - Fundamentos e início rápido
- **⬅️ Anterior**: [Instalação e configuração](installation.md)
- **➡️ Próximo**: [Traga seu próprio aplicativo](bring-your-own-app.md)
- **🚀 Próximo capítulo**: [Capítulo 2: Desenvolvimento com IA em primeiro lugar](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Introdução

Boas-vindas ao seu primeiro projeto do Azure Developer CLI! Você implantará um aplicativo de tarefas com um frontend React, uma API Node.js e o Azure Cosmos DB. O modelo mantém o nome histórico `todo-nodejs-mongo`; sua infraestrutura atual usa o Cosmos DB for NoSQL, então confira o README baixado e `infra/` em vez de deduzir a API do banco de dados pelo nome.

> Revisado com base em `azd 1.37.2` e no modelo público em novembro de 2026. Os exemplos abaixo usam Bash; a extração de JSON também requer `jq`. As implantações do Azure geram custos e não foram executadas durante esta revisão.

> **Aviso sobre modelo arquivado (2026-12-10):** Os repositórios externos `todo-*` usados neste passo a passo histórico
> estão arquivados. A compatibilidade de suas dependências e/ambientes de execução
> não é verificada pelos testes de exemplo atuais deste curso. Para uma primeira implantação
> mantida, siga o passo a passo da
> [API Flask local](../../examples/container-app/simple-flask-api/README.md).
> Não considere os comandos do modelo antigo abaixo como o caminho atualmente recomendado.

## Objetivos de aprendizagem

Ao concluir este tutorial, você poderá:
- Dominar o fluxo de trabalho de inicialização de projetos azd usando modelos
- Entender a estrutura dos projetos do Azure Developer CLI e os arquivos de configuração
- Executar a implantação completa de um aplicativo no Azure com provisionamento de infraestrutura
- Implementar atualizações de aplicativos e estratégias de reimplantação
- Gerenciar vários ambientes de desenvolvimento e preparação
- Aplicar práticas de limpeza de recursos e gerenciamento de custos

## Resultados de aprendizagem

Ao concluir, você poderá:
- Inicializar e configurar projetos azd a partir de modelos por conta própria
- Navegar pelas estruturas de projetos azd e modificá-las com eficiência
- Implantar aplicativos full-stack no Azure usando comandos únicos
- Solucionar problemas comuns de implantação e autenticação
- Gerenciar vários ambientes do Azure para diferentes etapas de implantação
- Implementar fluxos de trabalho de implantação contínua para atualizações de aplicativos

## Introdução

### Lista de verificação de pré-requisitos
- ✅ Azure Developer CLI instalado ([Guia de instalação](installation.md))
- ✅ Autenticação do AZD concluída com `azd auth login`
- ✅ Git instalado no sistema
- ✅ Node.js 22 LTS (ou uma versão compatível exigida pelo modelo baixado)
- ✅ Visual Studio Code (recomendado)

Antes de continuar, execute o validador de configuração na raiz do repositório:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### Verificar sua configuração
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Verificar a autenticação opcional da CLI do Azure

```bash
az account show
```

### Verificar a versão do Node.js
```bash
node --version
```

## Etapa 1: escolher e inicializar um modelo

Vamos começar com um modelo popular de aplicativo de tarefas que inclui um frontend React e um backend de API Node.js.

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

### O que acabou de acontecer?
- O código do modelo foi baixado para seu diretório local
- Foi criado um arquivo `azure.yaml` com definições de serviço
- O código da infraestrutura foi configurado no diretório `infra/` de infraestrutura
- Uma configuração de ambiente foi criada

## Etapa 2: explorar a estrutura do projeto

Vamos examinar o que o azd criou para nós:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

Você verá:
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

### Principais arquivos a conhecer

**azure.yaml** - O coração do seu projeto azd:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - Definição da infraestrutura:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## Etapa 3: personalizar seu projeto (Opcional)

Antes de implantar, você pode personalizar o aplicativo:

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

Esses dois valores personalizados demonstram apenas o armazenamento local. O modelo padrão não consome `WEBSITE_TITLE` nem `API_VERSION`, portanto, eles não alteram o aplicativo. A edição explícita do código acima altera o título exibido.

## Etapa 4: implantar no Azure

Agora vem a parte empolgante: implantar tudo no Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### O que acontece durante a implantação?

O fluxo de trabalho provisiona a infraestrutura e empacota o código/e faz a implantação. A ordem exata pode ser personalizada por meio de `workflows.up` em `azure.yaml`; este modelo especifica primeiro o provisionamento e depois a implantação. Não presuma que existe uma ordem universal de fases para todos os modelos.

### Resultado esperado
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## Etapa 5: testar seu aplicativo

### Acessar seu aplicativo
Clique na URL fornecida na saída da implantação ou obtenha-a quando quiser:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Testar o aplicativo de tarefas
1. **Adicionar uma tarefa** - Clique em "Add Todo" e insira uma tarefa
2. **Marcar como concluída** - Marque os itens concluídos
3. **Excluir itens** - Remova as tarefas de que não precisa mais

### Monitorar seu aplicativo
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Verificar sua implantação

Antes de continuar, siga esta lista rápida para confirmar que tudo realmente funciona — não presuma que "a implantação foi bem-sucedida" significa "o aplicativo funciona":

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

**A implantação está verificada quando:**
- ✅ `azd show` exibe uma URL de endpoint acessível
- ✅ A URL abre no navegador sem erros
- ✅ Os principais recursos funcionam (adicionar/concluir/excluir uma tarefa)
- ✅ `azd monitor --logs` mostra solicitações chegando sem erros inesperados

Se alguma verificação falhar, consulte [Capítulo 7: Solução de problemas](../chapter-07-troubleshooting/README.md).

## Etapa 6: fazer alterações e reimplantar

Vamos fazer uma alteração e ver como é fácil atualizar:

### Modificar a API
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Adicione um cabeçalho de resposta personalizado:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Implantar somente as alterações no código
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## Etapa 7: gerenciar vários ambientes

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

## Etapa 8: limpar os recursos

Quando terminar de experimentar, limpe os recursos para evitar cobranças contínuas:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Aplicativo clássico vs. aplicativo com IA: o mesmo fluxo de trabalho

Você acabou de implantar um aplicativo Web tradicional. Mas e se quisesse implantar um aplicativo com IA — por exemplo, um aplicativo de chat com tecnologia dos modelos do Microsoft Foundry?

A boa notícia: **o fluxo de trabalho é idêntico.**

| Etapa | Aplicativo clássico de tarefas | Aplicativo de chat com IA |
|------|-----------------|-------------|
| Inicializar (diretório vazio) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Autenticar | `azd auth login` | `azd auth login` |
| Implantar | `azd up` | `azd up` |
| Monitorar | `azd monitor` | `azd monitor` |
| Limpar | `azd down --force --purge` | `azd down --force --purge` |

Os comandos do ciclo de vida são os mesmos, mas os pré-requisitos são diferentes. Um modelo de IA pode exigir acesso a modelos, cota regional, ingestão de dados e configuração adicional. Leia o README antes de implantar; `azd up` não pode fornecer permissões ou cotas ausentes.

Este é o princípio fundamental do azd: **um fluxo de trabalho, qualquer carga de trabalho.** As habilidades praticadas neste tutorial — inicializar, implantar, monitorar, reimplantar e limpar — também se aplicam a aplicativos e agentes de IA.

---

## O que você aprendeu

Parabéns! Você concluiu com sucesso:
- ✅ Inicializou um projeto azd a partir de um modelo
- ✅ Explorou a estrutura do projeto e os principais arquivos
- ✅ Implantou um aplicativo full-stack no Azure
- ✅ Fez alterações no código e reimplantou
- ✅ Gerenciou vários ambientes
- ✅ Limpou os recursos

## 🎯 Exercícios de validação de habilidades

### Exercício 1: implantar um modelo diferente (15 minutos)
**Objetivo**: Demonstrar domínio do fluxo de trabalho de inicialização e implantação do azd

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
- [ ] O aplicativo é implantado sem erros
- [ ] É possível acessar a URL do aplicativo no navegador
- [ ] O aplicativo funciona corretamente (adicionar/remover tarefas)
- [ ] Todos os recursos foram limpos com sucesso

### Exercício 2: personalizar a configuração (20 minutos)
**Objetivo**: Praticar o armazenamento local de valores de ambiente sem confundi-lo com a configuração em tempo de execução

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
- [ ] Ambiente personalizado criado com sucesso
- [ ] Variáveis de ambiente definidas e recuperáveis
- [ ] `azd env get-value APP_TITLE` exibe `My Custom Todo App`
- [ ] É possível explicar por que esses valores não alteram o aplicativo padrão, a menos que o código/ou a infraestrutura os utilize

### Exercício 3: fluxo de trabalho com vários ambientes (25 minutos)
**Objetivo**: Dominar o gerenciamento de ambientes e as estratégias de implantação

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
- [ ] Os dois ambientes foram implantados com sucesso
- [ ] É possível alternar entre ambientes usando `azd env select`
- [ ] As variáveis de ambiente diferem entre os ambientes
- [ ] Os dois ambientes foram limpos com sucesso

## 📊 Seu progresso

**Tempo investido**: ~60 a 90 minutos  
**Habilidades adquiridas**:
- ✅ Inicialização de projetos com base em modelos
- ✅ Provisionamento de recursos do Azure
- ✅ Fluxos de trabalho de implantação de aplicativos
- ✅ Gerenciamento de ambientes
- ✅ Gerenciamento de configuração
- ✅ Limpeza de recursos e gerenciamento de custos

**Próximo nível**: Você está pronto para o [Guia de configuração](../chapter-03-configuration/configuration.md) para aprender padrões avançados de configuração!

## Solução de problemas comuns

### Erros de autenticação
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Falhas de implantação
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

## Próximas etapas

Agora que concluiu seu primeiro projeto, explore estes tópicos avançados:

### 1. Personalizar a infraestrutura
- [Infraestrutura como código](../chapter-04-infrastructure/provisioning.md)
- [Adicionar infraestrutura de banco de dados](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. Configurar CI/CD
- [Guia de implantação](../chapter-04-infrastructure/deployment-guide.md) - Fluxos de trabalho completos de CI/CD
- [Documentação do Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - Configuração de pipelines

### 3. Práticas recomendadas para produção
- [Guia de implantação](../chapter-04-infrastructure/deployment-guide.md) - Segurança, desempenho e monitoramento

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
- [Microsoft Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### Comunidade e suporte
- [Azure Developer CLI no GitHub](https://github.com/Azure/azure-dev)
- [Comunidade de desenvolvedores do Azure](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Modelos e exemplos
- [Galeria oficial de modelos](https://azure.github.io/awesome-azd/)
- [Contribuições de modelos da comunidade](https://github.com/Azure/awesome-azd)
- [Código-fonte do modelo de tarefas](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Parabéns por concluir seu primeiro projeto azd!** Agora você está pronto para criar e implantar aplicativos incríveis no Azure com confiança.

---

**Navegação do capítulo:**
- **📚 Início do curso**: [AZD para iniciantes](../../README.md)
- **📖 Capítulo atual**: Capítulo 1 - Fundamentos e início rápido
- **⬅️ Anterior**: [Instalação e configuração](installation.md)
- **➡️ Próximo**: [Traga seu próprio aplicativo](bring-your-own-app.md)
- **🚀 Próximo capítulo**: [Capítulo 2: Desenvolvimento com IA em primeiro lugar](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->