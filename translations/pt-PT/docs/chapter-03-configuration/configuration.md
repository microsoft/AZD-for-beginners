# Guia de Configuração

**Navegação do Capítulo:**
- **📚 Página Inicial do Curso**: [AZD para Principiantes](../../README.md)
- **📖 Capítulo Atual**: Capítulo 3 - Configuração e Autenticação
- **⬅️ Anterior**: [O Seu Primeiro Projeto](../chapter-01-foundation/first-project.md)
- **➡️ Seguinte**: [Guia de Implementação](../chapter-04-infrastructure/deployment-guide.md)
- **🚀 Capítulo Seguinte**: [Capítulo 4: Infraestrutura como Código](../chapter-04-infrastructure/deployment-guide.md)

## Introdução

> Revisto com base em `azd 1.37.2` (novembro de 2026). Os comandos Bash pressupõem um projeto azd inicializado. Salvo indicação explícita de que se trata de um ficheiro completo, os exemplos de YAML/Bicep são fragmentos a integrar nos ficheiros correspondentes do projeto, não projetos autónomos executáveis.

Este guia abrangente aborda todos os aspetos da configuração do Azure Developer CLI para otimizar os fluxos de trabalho de desenvolvimento e implementação. Aprenderá sobre a hierarquia de configuração, a gestão de ambientes, os métodos de autenticação e os padrões de configuração avançados que permitem implementações eficientes e seguras no Azure.

## Objetivos de Aprendizagem

No final desta lição, irá:
- Dominar a hierarquia de configuração do azd e compreender a prioridade das definições
- Configurar eficazmente as definições globais e específicas de cada projeto
- Gerir vários ambientes com configurações diferentes
- Implementar padrões seguros de autenticação e autorização
- Compreender padrões de configuração avançados para cenários complexos

## Resultados de Aprendizagem

Depois de concluir esta lição, será capaz de:
- Configurar o azd para otimizar os fluxos de trabalho de desenvolvimento
- Criar e gerir vários ambientes de implementação
- Implementar práticas seguras de gestão da configuração
- Resolver problemas relacionados com a configuração
- Personalizar o comportamento do azd para requisitos específicos da organização

Este guia abrangente aborda todos os aspetos da configuração do Azure Developer CLI para otimizar os fluxos de trabalho de desenvolvimento e implementação.

## Compreender os Agentes de IA num Projeto azd

Se está a começar a trabalhar com agentes de IA, eis uma forma simples de os compreender no contexto do azd.

### O Que É um Agente?

Um agente é um programa que pode receber um pedido, raciocinar sobre ele e executar ações, muitas vezes através da chamada a um modelo de IA, da pesquisa de dados ou da invocação de outros serviços. Num projeto azd, um agente é apenas mais um **serviço** a par do frontend Web ou do backend da API.

### Como os Agentes se Integram na Estrutura de um Projeto azd

Um projeto azd é composto por três camadas: **infraestrutura**, **código**, e **configuração**. Os agentes integram-se nestas camadas da mesma forma que qualquer outro serviço:

| Camada | O Que Faz para uma Aplicação Tradicional | O Que Faz para um Agente |
|-------|-------------------------------------|---------------------------|
| **Infraestrutura** (`infra/`) | Aprovisiona uma aplicação Web e uma base de dados | Aprovisiona um ponto final de modelo de IA, um índice de pesquisa ou um anfitrião de agente |
| **Código** (`src/`) | Contém o código-fonte do frontend e da API | Contém a lógica do agente e as definições dos prompts |
| **Configuração** (`azure.yaml`) | Lista os serviços e os respetivos destinos de alojamento | Lista o agente como um serviço, apontando para o seu código e anfitrião |

### O Papel de `azure.yaml`

Não precisa de memorizar a sintaxe para já. Em termos conceptuais, `azure.yaml` é o ficheiro onde indica ao azd: *"Estes são os serviços que compõem a minha aplicação e é aqui que se encontra o respetivo código."*

Quando o projeto inclui um agente de IA, `azure.yaml` limita-se a listar esse agente como um dos serviços. O azd sabe então que deve aprovisionar a infraestrutura adequada (como um ponto final do Microsoft Foundry Models ou uma Container App para alojar o agente) e implementar o código do agente, tal como faria para uma aplicação Web ou uma API.

Isto significa que não há nada de fundamentalmente novo para aprender. Se compreender como o azd gere um serviço Web, já compreenderá como gere um agente.

## Hierarquia de Configuração

O azd tem áreas de configuração distintas, não uma única sobreposição universal:
- **Preferências globais do utilizador**: `~/.azd/config.json`, geridas por `azd config`.
- **Definição do projeto**: `azure.yaml` especifica os serviços, a infraestrutura e os hooks.
- **Seleção do ambiente local**: `.azure/config.json`.
- **Valores por ambiente**: `.azure/<name>/.env`, geridos por `azd env`; existem definições adicionais no ficheiro desse ambiente `config.json`.
- **Sinalizadores e variáveis de processo**: substituem apenas as definições suportadas por um determinado comando/fornecedor.

Um valor arbitrário em `azd env set` não se torna automaticamente um parâmetro de infraestrutura nem uma definição da aplicação implementada. Faça referência explícita ao mesmo no ficheiro de parâmetros, numa configuração de serviço suportada ou num hook.

## Configuração Global

### Definir Valores Globais Predefinidos
```bash
# Set default subscription
azd config set defaults.subscription "12345678-1234-1234-1234-123456789abc"

# Set default location
azd config set defaults.location "eastus2"

# View all global configuration
azd config show

# Remove a configuration
azd config unset defaults.location
```

### Definições Globais Comuns
```bash
# Discover supported settings instead of inventing configuration keys
azd config options
azd config list-alpha

# Explicit opt-in only: use Azure CLI credentials rather than azd's default login
azd config set auth.useAzCliAuth true
# Restore azd's default credential behavior
azd config unset auth.useAzCliAuth

# Use per-command flags for supported behavior
azd show --output json
azd deploy --timeout 1800   # seconds; stops waiting, not the Azure-side deployment
```

## 🏗️ Configuração do Projeto

### Estrutura do azure.yaml
O ficheiro `azure.yaml` é o coração do seu projeto azd:

```yaml
# Minimum configuration
name: my-awesome-app
metadata:
  template: my-template@1.0.0

# Service definitions
services:
  # Frontend service
  web:
    project: ./src/web              # Source code location
    language: js                    # Programming language
    host: appservice               # Azure service type
    dist: dist                     # Build output directory
    
  # Backend API service  
  api:
    project: ./src/api
    language: python
    host: containerapp
    docker:
      context: .
      path: Dockerfile
    
# Infrastructure configuration
infra:
  provider: bicep                   # Infrastructure provider
  path: ./infra                    # Infrastructure code location

# Deployment hooks
hooks:
  preprovision:                    # Before infrastructure deployment
    shell: sh
    run: |
      echo "Preparing infrastructure..."
      ./scripts/validate-config.sh
      
  postprovision:                   # After infrastructure deployment
    shell: pwsh
    run: |
      Write-Host "Infrastructure deployed successfully"
      ./scripts/setup-database.ps1
      
  predeploy:                       # Before application deployment
    shell: sh
    run: |
      echo "Building application..."
      npm run build
      
  postdeploy:                      # After application deployment
    shell: sh
    run: |
      echo "Running post-deployment tests..."
      npm run test:integration

# Pipeline configuration
pipeline:
  provider: github                 # CI/CD provider
  variables:
    - AZURE_CLIENT_ID
    - AZURE_TENANT_ID
  secrets:
    - AZURE_CLIENT_SECRET
```

Este é um **exemplo de definição de projeto**, não um modelo inicial fornecido. Crie os diretórios de origem, os scripts de hooks, os scripts de pacotes e os ficheiros correspondentes `infra/main.bicep`/`main.parameters.json` referenciados antes de o executar. As bases de dados pertencem à infraestrutura; `postgres` não é um anfitrião de serviço integrado. Os parâmetros de infraestrutura devem ser colocados no ficheiro de parâmetros do fornecedor, não em `infra.parameters`.

### Opções de Configuração de Serviços

#### Tipos de Anfitrião
```yaml
services:
  web-static:
    host: staticwebapp           # Azure Static Web Apps
    
  web-dynamic:
    host: appservice            # Azure App Service
    
  api-containers:
    host: containerapp          # Azure Container Apps
    
  api-functions:
    host: function              # Azure Functions
    
  api-spring:
    host: springapp             # Azure Spring Apps
```

#### Hooks de Compilação Específicos da Linguagem

Os seguintes fragmentos de serviço ilustram hooks; integre-os com os valores reais de cada serviço para `project` e `host`. `buildCommand` e `startCommand` não são propriedades genéricas de serviço do azd. Configure o arranque na aplicação, no Dockerfile ou na infraestrutura de alojamento.

```yaml
services:
  node-app:
    project: ./src/node
    host: appservice
    language: js
    hooks:
      prepackage:
        shell: sh
        run: npm run build
    
  python-app:
    project: ./src/python
    host: appservice
    language: python
    
  dotnet-app:
    project: ./src/dotnet
    host: appservice
    language: csharp
    
  java-app:
    project: ./src/java
    host: appservice
    language: java
```

## 🌟 Gestão de Ambientes

### Criar Ambientes
```bash
# Create a new environment
azd env new development

# Create with specific location
azd env new staging --location "westus2"

# Create from template
azd env new production --subscription "prod-sub-id" --location "eastus"
```

### Configuração do Ambiente
Os valores essenciais do ambiente encontram-se em `.azure/<env-name>/.env`, incluindo `AZURE_ENV_NAME`, `AZURE_SUBSCRIPTION_ID`e `AZURE_LOCATION`. Utilize `azd env config get/set` para definições JSON adicionais do ambiente. O JSON seguinte representa **o estado conceptual da aplicação**, não um esquema de configuração do azd; não o copie para os ficheiros do azd:

```json
{
  "version": 1,
  "environmentName": "development",
  "subscriptionId": "12345678-1234-1234-1234-123456789abc",
  "location": "eastus2",
  "resourceGroupName": "rg-myapp-dev-eastus2",
  "services": {
    "web": {
      "resourceId": "/subscriptions/.../resourceGroups/.../providers/Microsoft.Web/sites/web-abc123",
      "endpoints": ["https://web-abc123.azurewebsites.net"]
    },
    "api": {
      "resourceId": "/subscriptions/.../resourceGroups/.../providers/Microsoft.App/containerApps/api-def456",
      "endpoints": ["https://api-def456.azurecontainerapps.io"]
    }
  }
}
```

### Variáveis de Ambiente

**Demonstração apenas com texto simples.** Os valores normais de `azd env set` são escritos em `.azure/<name>/.env` e podem ser apresentados por comandos de leitura. Não utilize a chave de API do exemplo como credencial real. Para segredos, utilize `azd env set-secret` e uma ligação explícita em tempo de execução.

```bash
# Set environment-specific variables
azd env set DATABASE_URL "postgresql://user:pass@host:5432/db"
azd env set API_KEY "secret-api-key"
azd env set DEBUG "true"

# View environment variables
azd env get-values

# Expected output:
# DATABASE_URL=postgresql://user:pass@host:5432/db
# API_KEY=secret-api-key
# DEBUG=true

# Remove environment variable
azd env unset DEBUG

# Verify removal
azd env get-values | grep DEBUG
# (should return nothing)
```

### Modelos de Ambiente
Crie um ficheiro **sem segredos e mantido manualmente** `.env.example` na raiz do projeto para uma configuração consistente. O azd não carrega automaticamente um ficheiro chamado `env.template`:
```bash
# Required variables
AZURE_SUBSCRIPTION_ID=
AZURE_LOCATION=

# Application settings
DATABASE_NAME=
API_BASE_URL=
STORAGE_ACCOUNT_NAME=

# Optional development settings
DEBUG=false
LOG_LEVEL=info
```

### Partilhar Ambientes numa Equipa

Quando mais de uma pessoa trabalha num projeto, é necessário acordar **o que é partilhado no repositório e o que fica local**. O azd mantém cada ambiente numa pasta `.azure/` e nem todo o seu conteúdo deve ser incluído num commit.

**Conteúdo de `.azure/`:**

```
.azure/
├── config.json              # which env is currently selected (local)
└── <env-name>/
    ├── config.json          # additional environment settings
    └── .env                 # subscription, location, outputs; may contain secrets!
```

**O que excluir com gitignore.** O ficheiro predefinido do azd `.gitignore` já exclui `.azure/`. Mantenha essa exclusão: os ficheiros `.env` podem conter segredos e os IDs de recursos são específicos de quem os aprovisionou. Cada membro da equipa cria localmente o seu **próprio** ambiente:

```bash
# Every developer runs this once to get their own isolated environment
azd env new dev-alice
azd up
```

**Alternar entre ambientes.** Um programador que gere vários ambientes seleciona o ambiente ativo antes de executar comandos:

```bash
azd env list                 # see all local environments and which is default
azd env select staging       # make 'staging' the active environment
azd env get-values           # confirm you're pointed at the right one
```

**Fornecer valores predefinidos sem segredos à equipa.** Inclua num commit o ficheiro `.env.example` fora do diretório ignorado `.azure/` . Os novos membros da equipa copiam-no para um ficheiro local ignorado, preenchem os valores e importam-no explicitamente com `azd env set --file <local-file>`. Nunca importe marcadores vazios sobre um ambiente funcional.

**Ambientes em CI/CD.** Os pipelines não leem a sua pasta local `.azure/` . Em vez disso, forneça os valores do ambiente como variáveis/segredos do pipeline, e o azd lê-os a partir do ambiente do processo:

```bash
# In CI, azd reads these from the environment, not from .azure/
export AZURE_ENV_NAME=production
export AZURE_LOCATION=eastus2
export AZURE_SUBSCRIPTION_ID="<sub-id>"
azd provision --no-prompt
azd deploy --no-prompt
```

> **Regra geral:** o código de infraestrutura (`infra/`, `azure.yaml`) é partilhado no Git; o *estado e os segredos* (`.azure/`) do ambiente são específicos de cada programador e de cada pipeline. `azd pipeline config` configura automaticamente as variáveis do pipeline.

## 🔐 Configuração da Autenticação

### Integração com o Azure CLI
```bash
# Explicit opt-in; NOT the default
azd config set auth.useAzCliAuth true

# Login with specific tenant
az login --tenant "<tenant-id>"

# Set default subscription
az account set --subscription "<subscription-id>"
```

### Autenticação com Principal de Serviço
Para pipelines de CI/CD:
```bash
# Set environment variables
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
export AZURE_TENANT_ID="your-tenant-id"

# Authenticate azd explicitly (prefer pipeline federation over a long-lived secret)
azd auth login --client-id "$AZURE_CLIENT_ID" \
  --client-secret "$AZURE_CLIENT_SECRET" --tenant-id "$AZURE_TENANT_ID"
```

### Identidade Gerida
Para ambientes alojados no Azure:
```bash
# Enable managed identity authentication
azd auth login --managed-identity
# Alternative: choose an identity assigned to the host by client ID
azd auth login --managed-identity --client-id "<managed-identity-client-id>"
```

## 🏗️ Configuração da Infraestrutura

### Parâmetros Bicep
Configure os parâmetros de infraestrutura em `infra/main.parameters.json`:
```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": {
      "value": "${AZURE_ENV_NAME}"
    },
    "location": {
      "value": "${AZURE_LOCATION}"
    },
    "appServiceSkuName": {
      "value": "B1"
    },
    "databaseSkuName": {
      "value": "Standard_B1ms"
    }
  }
}
```

### Configuração do Terraform
Em projetos Terraform, o azd substitui os marcadores em `infra/main.tfvars.json`. Estes nomes têm de corresponder às variáveis de entrada declaradas no Terraform:
```json
{
  "environment_name": "${AZURE_ENV_NAME}",
  "location": "${AZURE_LOCATION}",
  "app_service_sku": "B1"
}
```

## 🚀 Configuração da Implementação

### Configuração da Compilação
```yaml
# In azure.yaml
services:
  web:
    project: ./src/web
    host: appservice
    language: js
    dist: build
    hooks:
      prepackage:
        shell: sh
        run: |
          set -e
          NODE_ENV=production REACT_APP_API_URL="$API_URL" npm run build:prod
    
  api:
    project: ./src/api
    host: appservice
    language: python
    hooks:
      prepackage:
        shell: sh
        run: |
          set -e
          python -m pip install -r requirements.txt
          PYTHONPATH=src python -m pytest tests/
```

### Configuração do Docker
```yaml
services:
  api:
    project: ./src/api
    host: containerapp
    docker:
      context: .
      path: Dockerfile
      buildArgs:
        - NODE_ENV=production
        - API_VERSION=v1.0.0
```
Os caminhos são relativos ao projeto do serviço. O Dockerfile tem de declarar quaisquer valores `ARG` que utilize. Para uma compilação em várias fases, coloque a fase implementável em último lugar ou utilize um fluxo de empacotamento personalizado; `docker.target` não é uma propriedade suportada no esquema revisto.

## 🔧 Configuração Avançada

### Nomenclatura Personalizada de Recursos
```yaml
# azure.yaml fragment: override resource-group discovery where appropriate
resourceGroup: rg-${AZURE_ENV_NAME}
```

Defina os nomes reais dos recursos em Bicep/Terraform e mantenha a criação de grupos de recursos consistente com esta definição. Não existem chaves de configuração genéricas `naming.storageAccount` ou `naming.keyVault` .

### Configuração de Rede
```json
{
  "vnetAddressPrefix": { "value": "10.0.0.0/16" },
  "subnetAddressPrefix": { "value": "10.0.1.0/24" },
  "enablePrivateEndpoints": { "value": true }
}
```

Integre estas **entradas de parâmetros ilustrativas** em `infra/main.parameters.json` na secção `parameters`e declare e utilize os parâmetros correspondentes em Bicep. Por si só, estas entradas não fazem nada.

### Configuração da Monitorização
Aprovisione o Application Insights e o Log Analytics em Bicep/Terraform e configure a telemetria da aplicação no seu SDK. Não existe um bloco genérico de nível superior `monitoring` em `azure.yaml` que crie estes recursos. Consulte [infraestrutura de monitorização](../chapter-04-infrastructure/provisioning.md#-monitoring-and-observability).

## 🎯 Configurações Específicas de Cada Ambiente

### Ambiente de Desenvolvimento
```bash
# .azure/development/.env
DEBUG=true
LOG_LEVEL=debug
ENABLE_HOT_RELOAD=true
MOCK_EXTERNAL_APIS=true
```

### Ambiente de Pré-produção
```bash
# .azure/staging/.env
DEBUG=false
LOG_LEVEL=info
ENABLE_MONITORING=true
USE_PRODUCTION_APIS=true
```

### Ambiente de Produção
```bash
# .azure/production/.env
DEBUG=false
LOG_LEVEL=error
ENABLE_MONITORING=true
ENABLE_SECURITY_HEADERS=true
```

## 🔍 Validação da Configuração

### Validar a Configuração
```bash
# Inspect supported global settings and current project
azd config options
azd show

# Test environment variables
azd env get-values

# Validate infrastructure
azd provision --preview
```

### Scripts de Configuração
Crie scripts de validação em `scripts/`:

```bash
#!/bin/bash
# scripts/validate-config.sh

echo "Validating configuration..."

# Check required environment variables
if [ -z "$AZURE_SUBSCRIPTION_ID" ]; then
  echo "Error: AZURE_SUBSCRIPTION_ID not set"
  exit 1
fi

# Ask azd to load the project (not full schema or infrastructure validation)
if ! azd show --output json; then
  echo "Error: Could not load the azd project"
  exit 1
fi

echo "Configuration validation passed!"
```

## 🎓 Boas Práticas

### 1. Utilize Variáveis de Ambiente
```yaml
# Good: Use environment variables
database:
  connectionString: ${DATABASE_CONNECTION_STRING}

```

Evite escrever valores sensíveis diretamente no código (configuração ilustrativa separada, não uma segunda chave `database` no mesmo ficheiro):

```yaml
# Avoid: Hardcode sensitive values
database:
  connectionString: "Server=myserver;Database=mydb;User=myuser;Password=mypassword"
```

### 2. Organize os Ficheiros de Configuração
```
.azure/
├── config.json              # Global project config
├── development/
│   ├── config.json         # Dev environment config
│   └── .env                # Dev environment variables
├── staging/
│   ├── config.json         # Staging environment config
│   └── .env                # Staging environment variables
└── production/
    ├── config.json         # Production environment config
    └── .env                # Production environment variables
```

### 3. Considerações sobre Controlo de Versões
```bash
# .gitignore
.azure/*/config.json         # Environment configs (contain resource IDs)
.azure/*/.env               # Environment variables (may contain secrets)
.env                        # Local environment file
```

### 4. Documentação da Configuração
Documente a sua configuração em `CONFIG.md`:
```markdown
# Configuration Guide

## Required Environment Variables
- `DATABASE_CONNECTION_STRING`: Connection string for the database
- `API_KEY`: API key for external service
- `STORAGE_ACCOUNT_KEY`: Azure Storage account key

## Environment-Specific Settings
- Development: Uses local database, debug logging enabled
- Staging: Uses staging database, info logging
- Production: Uses production database, error logging only
```

## 🎯 Exercícios Práticos

### Exercício 1: Configuração de Vários Ambientes (15 minutos)

**Objetivo**: Crie e configure três ambientes locais com valores diferentes. Comece num projeto inicializado; utilize nomes ainda não usados se estes já existirem. Estes valores específicos da aplicação não alteram as definições de telemetria/execução até que o modelo os utilize.

```bash
# Create development environment
azd env new dev
azd env set LOG_LEVEL debug
azd env set ENABLE_TELEMETRY false
azd env set APP_INSIGHTS_SAMPLING 100

# Create staging environment
azd env new staging
azd env set LOG_LEVEL info
azd env set ENABLE_TELEMETRY true
azd env set APP_INSIGHTS_SAMPLING 50

# Create production environment
azd env new production
azd env set LOG_LEVEL error
azd env set ENABLE_TELEMETRY true
azd env set APP_INSIGHTS_SAMPLING 10

# Verify each environment
azd env select dev && azd env get-values
azd env select staging && azd env get-values
azd env select production && azd env get-values
```

**Critérios de Sucesso:**
- [ ] Três ambientes criados com sucesso
- [ ] Cada ambiente tem uma configuração diferente
- [ ] É possível alternar entre ambientes sem erros
- [ ] `azd env list` mostra os três ambientes

### Exercício 2: Referências a Segredos do Key Vault (10 a 20 minutos)

**Objetivo**: Guarde uma referência do Key Vault em vez de texto simples. **Ponto de partida:** um ambiente inicializado, sessão iniciada no Azure e acesso a um Key Vault com permissões para criar/ler um segredo fictício. As operações no cofre podem implicar custos.

```bash
# Follow the interactive prompts; use a dummy training value, not a production key
azd env set-secret TRAINING_API_KEY

# Set non-secret config
azd env set DB_HOST "mydb.postgres.database.azure.com"
azd env set DB_NAME "production_db"

# Inspect .azure/<environment>/.env locally: TRAINING_API_KEY should
# contain an azd Key Vault reference, not the dummy secret text.
# Do not print resolved values in CI or shared terminal logs.
```

**Critérios de Sucesso:**
- [ ] O comando interativo apresenta o cofre selecionado e a referência ao segredo
- [ ] O ficheiro local `.env` contém uma referência em vez do segredo fictício
- [ ] É capaz de explicar que a identidade de execução/o RBAC e a utilização do segredo ainda têm de ser configurados

**Problemas comuns:** um erro 403 exige a função correta no plano de dados do cofre e tempo para a propagação; `azd env set ... --secret` não é um comando válido. Não se deve presumir que os resultados normais de `get-values`/`get-value` tenham os dados sensíveis ocultados. Remova a referência de treino com `azd env unset TRAINING_API_KEY`; isto não elimina o segredo do cofre, que terá de remover separadamente se o tiver criado.

## Próximos Passos

- [O Seu Primeiro Projeto](../chapter-01-foundation/first-project.md) - Aplicar a configuração na prática
- [Guia de Implementação](../chapter-04-infrastructure/deployment-guide.md) - Utilizar a configuração para a implementação
- [Aprovisionamento de Recursos](../chapter-04-infrastructure/provisioning.md) - Configurações prontas para produção

## Referências

- [Referência de Configuração do azd](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [Esquema do azure.yaml](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-schema)
- [Variáveis de Ambiente](https://learn.microsoft.com/azure/developer/azure-developer-cli/manage-environment-variables)

---

**Navegação do Capítulo:**
- **📚 Página inicial do curso**: [AZD For Beginners](../../README.md)
- **📖 Capítulo atual**: Capítulo 3 - Configuração e autenticação
- **⬅️ Anterior**: [O seu primeiro projeto](../chapter-01-foundation/first-project.md)
- **➡️ Próximo capítulo**: [Capítulo 4: Infraestrutura como código](../chapter-04-infrastructure/deployment-guide.md)
- **Próxima lição**: [Autenticação e segurança](authsecurity.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->