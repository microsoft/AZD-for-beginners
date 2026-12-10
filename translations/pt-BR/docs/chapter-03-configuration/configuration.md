# Guia de configuração

**Navegação do capítulo:**
- **📚 Página inicial do curso**: [AZD para iniciantes](../../README.md)
- **📖 Capítulo atual**: Capítulo 3 - Configuração e autenticação
- **⬅Anterior**: [Seu primeiro projeto](../chapter-01-foundation/first-project.md)
- **➡Próximo**: [Guia de implantação](../chapter-04-infrastructure/deployment-guide.md)
- **🚀 Próximo capítulo**: [Capítulo 4: Infraestrutura como código](../chapter-04-infrastructure/deployment-guide.md)

## Introdução

> Revisado com base em `azd 1.37.2` (novembro de 2026). Os comandos Bash pressupõem um projeto azd inicializado. Salvo quando descritos explicitamente como arquivos completos, os trechos de YAML/Bicep devem ser mesclados aos arquivos correspondentes do projeto, não são projetos independentes executáveis.

Este guia abrangente aborda todos os aspectos da configuração do Azure Developer CLI para otimizar os fluxos de trabalho de desenvolvimento e implantação. Você aprenderá sobre a hierarquia de configuração, o gerenciamento de ambientes, os métodos de autenticação e os padrões avançados de configuração que permitem implantações eficientes e seguras no Azure.

## Objetivos de aprendizagem

Ao final desta lição, você irá:
- Dominar a hierarquia de configuração do azd e entender como as configurações são priorizadas
- Definir configurações globais e específicas de projeto de maneira eficaz
- Gerenciar vários ambientes com configurações diferentes
- Implementar padrões seguros de autenticação e autorização
- Entender padrões avançados de configuração para cenários complexos

## Resultados de aprendizagem

Após concluir esta lição, você será capaz de:
- Configurar o azd para otimizar os fluxos de trabalho de desenvolvimento
- Configurar e gerenciar vários ambientes de implantação
- Implementar práticas seguras de gerenciamento de configuração
- Solucionar problemas relacionados à configuração
- Personalizar o comportamento do azd para requisitos organizacionais específicos

Este guia abrangente aborda todos os aspectos da configuração do Azure Developer CLI para otimizar os fluxos de trabalho de desenvolvimento e implantação.

## Entendendo agentes de IA em um projeto azd

Se você está começando a usar agentes de IA, veja uma maneira simples de entendê-los no contexto do azd.

### O que é um agente?

Um agente é um software que pode receber uma solicitação, raciocinar sobre ela e executar ações, muitas vezes chamando um modelo de IA, consultando dados ou invocando outros serviços. Em um projeto azd, um agente é apenas mais um **serviço** ao lado do frontend web ou do backend de API.

### Como os agentes se encaixam na estrutura de um projeto azd

Um projeto azd é composto por três camadas: **infraestrutura**, **código**, e **configuração**. Os agentes se integram a essas camadas da mesma forma que qualquer outro serviço:

| Camada | O que faz para um aplicativo tradicional | O que faz para um agente |
|-------|-------------------------------------|---------------------------|
| **Infraestrutura** (`infra/`) | Provisiona um aplicativo web e um banco de dados | Provisiona um endpoint de modelo de IA, um índice de pesquisa ou um host para o agente |
| **Código** (`src/`) | Contém o código-fonte do frontend e da API | Contém a lógica do agente e as definições de prompts |
| **Configuração** (`azure.yaml`) | Lista os serviços e seus destinos de hospedagem | Lista o agente como um serviço, apontando para seu código e host |

### O papel de `azure.yaml`

Você não precisa memorizar a sintaxe agora. Conceitualmente, `azure.yaml` é o arquivo em que você informa ao azd: *"Estes são os serviços que compõem meu aplicativo e aqui é onde encontrar o código deles."*

Quando seu projeto inclui um agente de IA, `azure.yaml` simplesmente lista esse agente como um dos serviços. O azd então sabe que deve provisionar a infraestrutura adequada (como um endpoint do Microsoft Foundry Models ou um Container App para hospedar o agente) e implantar o código do agente, assim como faria para um aplicativo web ou uma API.

Isso significa que não há nada fundamentalmente novo a aprender. Se você entende como o azd gerencia um serviço web, já entende como ele gerencia um agente.

## Hierarquia de configuração

O azd possui áreas de configuração distintas, não uma única camada universal de sobreposição:
- **Preferências globais do usuário**: `~/.azd/config.json`, gerenciadas por `azd config`.
- **Definição do projeto**: `azure.yaml` especifica serviços, infraestrutura e hooks.
- **Seleção do ambiente local**: `.azure/config.json`.
- **Valores por ambiente**: `.azure/<name>/.env`, gerenciados por `azd env`; configurações adicionais ficam no `config.json`.
- **Flags e variáveis de processo**: substituem apenas as configurações compatíveis com um determinado comando/provedor.

Um valor arbitrário de `azd env set` não se torna automaticamente um parâmetro de infraestrutura ou uma configuração do aplicativo implantado. Faça referência explícita a ele no arquivo de parâmetros, em uma configuração de serviço compatível ou em um hook.

## Configuração global

### Definindo padrões globais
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

### Configurações globais comuns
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

## 🏗️ Configuração do projeto

### Estrutura do azure.yaml
O arquivo `azure.yaml` é o coração do seu projeto azd:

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

Este é um **exemplo de definição de projeto**, não um projeto inicial fornecido. Crie os diretórios de código-fonte, scripts de hook, scripts de pacote e arquivos `infra/main.bicep`/`main.parameters.json` correspondentes mencionados antes de executá-lo. Bancos de dados pertencem à infraestrutura; `postgres` não é um host de serviço integrado. Os parâmetros de infraestrutura ficam no arquivo de parâmetros do provedor, não em `infra.parameters`.

### Opções de configuração de serviço

#### Tipos de host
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

#### Hooks de build específicos de linguagem

Os trechos de serviço a seguir ilustram hooks; mescle-os com os valores reais de cada serviço para `project` e `host`. `buildCommand` e `startCommand` não são propriedades genéricas de serviço do azd. Configure a inicialização no aplicativo, no Dockerfile ou na infraestrutura do host.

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

## 🌟 Gerenciamento de ambientes

### Criando ambientes
```bash
# Create a new environment
azd env new development

# Create with specific location
azd env new staging --location "westus2"

# Create from template
azd env new production --subscription "prod-sub-id" --location "eastus"
```

### Configuração de ambiente
Os valores principais do ambiente ficam em `.azure/<env-name>/.env`, incluindo `AZURE_ENV_NAME`, `AZURE_SUBSCRIPTION_ID`e `AZURE_LOCATION`. Use `azd env config get/set` para configurações adicionais de ambiente em JSON. O JSON a seguir representa **um estado conceitual do aplicativo**, não um esquema de configuração do azd; não o copie para os arquivos do azd:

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

### Variáveis de ambiente

**Apenas uma demonstração em texto simples.** Os valores comuns de `azd env set` são gravados em `.azure/<name>/.env` e podem ser exibidos por comandos de leitura. Não use a chave de API do exemplo como credencial real. Para segredos, use `azd env set-secret` e uma integração explícita em tempo de execução.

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

### Modelos de ambiente
Crie um **arquivo sem segredos e mantido manualmente** `.env.example` na raiz do projeto para garantir uma configuração consistente. O azd não carrega automaticamente um arquivo chamado `env.template`:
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

### Compartilhando ambientes com a equipe

Quando mais de uma pessoa trabalha em um projeto, é preciso definir **o que é compartilhado no repositório e o que permanece local**. O azd mantém cada ambiente em uma pasta `.azure/` e nem todo o seu conteúdo deve ser incluído em commits.

**O que há em `.azure/`:**

```
.azure/
├── config.json              # which env is currently selected (local)
└── <env-name>/
    ├── config.json          # additional environment settings
    └── .env                 # subscription, location, outputs; may contain secrets!
```

**O que incluir no gitignore.** O `.gitignore` padrão do azd já exclui `.azure/`. Mantenha-o assim: os arquivos `.env` podem conter segredos, e os IDs de recursos são específicos de quem os provisionou. Cada integrante cria seu **próprio** ambiente localmente:

```bash
# Every developer runs this once to get their own isolated environment
azd env new dev-alice
azd up
```

**Alternando entre ambientes.** Um desenvolvedor que gerencia vários ambientes seleciona o ambiente ativo antes de executar comandos:

```bash
azd env list                 # see all local environments and which is default
azd env select staging       # make 'staging' the active environment
azd env get-values           # confirm you're pointed at the right one
```

**Fornecendo padrões sem segredos à equipe.** Inclua em um commit o arquivo `.env.example` fora do diretório ignorado `.azure/` . Novos integrantes da equipe o copiam para um arquivo local ignorado, preenchem os valores e o importam explicitamente com `azd env set --file <local-file>`. Nunca importe campos vazios sobre um ambiente que já funciona.

**Ambientes em CI/CD.** Pipelines não leem sua pasta local `.azure/` . Em vez disso, forneça os valores de ambiente como variáveis/segredos do pipeline, e o azd os lerá do ambiente do processo:

```bash
# In CI, azd reads these from the environment, not from .azure/
export AZURE_ENV_NAME=production
export AZURE_LOCATION=eastus2
export AZURE_SUBSCRIPTION_ID="<sub-id>"
azd provision --no-prompt
azd deploy --no-prompt
```

> **Regra geral:** o código de infraestrutura (`infra/`, `azure.yaml`) é compartilhado no Git; o *estado do ambiente e os segredos* (`.azure/`) são específicos de cada desenvolvedor e pipeline. `azd pipeline config` configura as variáveis do pipeline automaticamente para você.

## 🔐 Configuração de autenticação

### Integração com Azure CLI
```bash
# Explicit opt-in; NOT the default
azd config set auth.useAzCliAuth true

# Login with specific tenant
az login --tenant "<tenant-id>"

# Set default subscription
az account set --subscription "<subscription-id>"
```

### Autenticação com entidade de serviço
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

### Identidade gerenciada
Para ambientes hospedados no Azure:
```bash
# Enable managed identity authentication
azd auth login --managed-identity
# Alternative: choose an identity assigned to the host by client ID
azd auth login --managed-identity --client-id "<managed-identity-client-id>"
```

## 🏗️ Configuração de infraestrutura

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
Para projetos Terraform, o azd substitui os espaços reservados em `infra/main.tfvars.json`. Esses nomes devem corresponder às variáveis de entrada declaradas no Terraform:
```json
{
  "environment_name": "${AZURE_ENV_NAME}",
  "location": "${AZURE_LOCATION}",
  "app_service_sku": "B1"
}
```

## 🚀 Configuração de implantação

### Configuração de build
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
Os caminhos são relativos ao projeto do serviço. O Dockerfile deve declarar todos os valores de `ARG` que utiliza. Para um build de várias etapas, coloque a etapa implantável por último ou use um fluxo de empacotamento personalizado; `docker.target` não é uma propriedade compatível com o esquema revisado.

## 🔧 Configuração avançada

### Nomenclatura personalizada de recursos
```yaml
# azure.yaml fragment: override resource-group discovery where appropriate
resourceGroup: rg-${AZURE_ENV_NAME}
```

Defina os nomes reais dos recursos em Bicep/Terraform e mantenha a criação de grupos de recursos consistente com essa configuração. Não existem chaves de configuração genéricas `naming.storageAccount` ou `naming.keyVault` .

### Configuração de rede
```json
{
  "vnetAddressPrefix": { "value": "10.0.0.0/16" },
  "subnetAddressPrefix": { "value": "10.0.1.0/24" },
  "enablePrivateEndpoints": { "value": true }
}
```

Mescle estas **entradas ilustrativas de parâmetros** em `infra/main.parameters.json` sob `parameters`e declare e utilize os parâmetros correspondentes em Bicep. Elas não fazem nada por si só.

### Configuração de monitoramento
Provisione Application Insights e Log Analytics em Bicep/Terraform e configure a telemetria do aplicativo no seu SDK. Não há um bloco genérico de nível superior `monitoring` em `azure.yaml` que crie esses recursos. Consulte [infraestrutura de monitoramento](../chapter-04-infrastructure/provisioning.md#-monitoring-and-observability).

## 🎯 Configurações específicas de ambiente

### Ambiente de desenvolvimento
```bash
# .azure/development/.env
DEBUG=true
LOG_LEVEL=debug
ENABLE_HOT_RELOAD=true
MOCK_EXTERNAL_APIS=true
```

### Ambiente de homologação
```bash
# .azure/staging/.env
DEBUG=false
LOG_LEVEL=info
ENABLE_MONITORING=true
USE_PRODUCTION_APIS=true
```

### Ambiente de produção
```bash
# .azure/production/.env
DEBUG=false
LOG_LEVEL=error
ENABLE_MONITORING=true
ENABLE_SECURITY_HEADERS=true
```

## 🔍 Validação de configuração

### Validar configuração
```bash
# Inspect supported global settings and current project
azd config options
azd show

# Test environment variables
azd env get-values

# Validate infrastructure
azd provision --preview
```

### Scripts de configuração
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

## 🎓 Boas práticas

### 1. Use variáveis de ambiente
```yaml
# Good: Use environment variables
database:
  connectionString: ${DATABASE_CONNECTION_STRING}

```

Evite inserir valores confidenciais diretamente no código (configuração ilustrativa separada, não uma segunda chave `database` no mesmo arquivo):

```yaml
# Avoid: Hardcode sensitive values
database:
  connectionString: "Server=myserver;Database=mydb;User=myuser;Password=mypassword"
```

### 2. Organize os arquivos de configuração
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

### 3. Considerações sobre controle de versão
```bash
# .gitignore
.azure/*/config.json         # Environment configs (contain resource IDs)
.azure/*/.env               # Environment variables (may contain secrets)
.env                        # Local environment file
```

### 4. Documentação da configuração
Documente sua configuração em `CONFIG.md`:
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

## 🎯 Exercícios práticos

### Exercício 1: Configuração de múltiplos ambientes (15 minutos)

**Objetivo**: Crie e configure três ambientes locais com valores diferentes. Comece em um projeto inicializado; use nomes ainda não utilizados se estes já existirem. Esses valores específicos do aplicativo não alteram as configurações de telemetria/tempo de execução até que seu modelo os utilize.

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

**Critérios de sucesso:**
- [ ] Três ambientes criados com sucesso
- [ ] Cada ambiente tem uma configuração distinta
- [ ] É possível alternar entre ambientes sem erros
- [ ] `azd env list` mostra os três ambientes

### Exercício 2: Referências a segredos do Key Vault (10 a 20 minutos)

**Objetivo**: Armazene uma referência ao Key Vault em vez de texto simples. **Ponto de partida:** um ambiente inicializado, autenticação no Azure e acesso a um Key Vault com permissões para criar/ler um segredo fictício. Operações no cofre podem gerar cobranças.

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

**Critérios de sucesso:**
- [ ] O comando interativo informa o cofre selecionado e a referência ao segredo
- [ ] O arquivo local `.env` contém uma referência em vez do segredo fictício
- [ ] É possível explicar que a identidade em tempo de execução/o RBAC e o consumo ainda precisam ser configurados

**Problemas comuns:** um erro 403 exige a função correta no plano de dados do cofre e tempo para propagação; `azd env set ... --secret` não é um comando válido. Não suponha que a saída comum de `get-values`/`get-value` oculte dados confidenciais. Remova a referência de treinamento com `azd env unset TRAINING_API_KEY`; isso não exclui o segredo do cofre, que deve ser removido separadamente se você o criou.

## Próximos passos

- [Seu primeiro projeto](../chapter-01-foundation/first-project.md) - Aplique a configuração na prática
- [Guia de implantação](../chapter-04-infrastructure/deployment-guide.md) - Use a configuração para implantação
- [Provisionamento de recursos](../chapter-04-infrastructure/provisioning.md) - Configurações prontas para produção

## Referências

- [Referência de configuração do azd](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [Esquema do azure.yaml](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-schema)
- [Variáveis de ambiente](https://learn.microsoft.com/azure/developer/azure-developer-cli/manage-environment-variables)

---

**Navegação do capítulo:**
- **📚 Página inicial do curso**: [AZD para iniciantes](../../README.md)
- **📖 Capítulo atual**: Capítulo 3 - Configuração e autenticação
- **⬅️ Anterior**: [Seu primeiro projeto](../chapter-01-foundation/first-project.md)
- **➡️ Próximo capítulo**: [Capítulo 4: Infraestrutura como Código](../chapter-04-infrastructure/deployment-guide.md)
- **Próxima lição**: [Autenticação e segurança](authsecurity.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->