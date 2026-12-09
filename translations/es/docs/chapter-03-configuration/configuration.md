# Guía de configuración

**Navegación del capítulo:**
- **📚 Inicio del curso**: [AZD para principiantes](../../README.md)
- **📖 Capítulo actual**: Capítulo 3: Configuración y autenticación
- **⬅️ Anterior**: [Tu primer proyecto](../chapter-01-foundation/first-project.md)
- **➡️ Siguiente**: [Guía de implementación](../chapter-04-infrastructure/deployment-guide.md)
- **🚀 Capítulo siguiente**: [Capítulo 4: Infraestructura como código](../chapter-04-infrastructure/deployment-guide.md)

## Introducción

> Revisado con fecha de `azd 1.37.2` (noviembre de 2026). Los comandos de Bash presuponen que se inicializó un proyecto de azd. A menos que se indique explícitamente que es un archivo completo, los fragmentos de YAML/y Bicep son fragmentos que se deben combinar con los archivos correspondientes del proyecto, no proyectos independientes listos para ejecutarse.

Esta guía completa abarca todos los aspectos de la configuración de Azure Developer CLI para optimizar los flujos de trabajo de desarrollo e implementación. Aprenderás sobre la jerarquía de configuración, la administración de entornos, los métodos de autenticación y los patrones de configuración avanzados que permiten realizar implementaciones de Azure de forma eficiente y segura.

## Objetivos de aprendizaje

Al finalizar esta lección, podrás:
- Dominar la jerarquía de configuración de azd y comprender cómo se priorizan los ajustes
- Configurar eficazmente los ajustes globales y específicos del proyecto
- Administrar varios entornos con diferentes configuraciones
- Implementar patrones seguros de autenticación y autorización
- Comprender patrones de configuración avanzados para escenarios complejos

## Resultados del aprendizaje

Al completar esta lección, podrás:
- Configurar azd para optimizar los flujos de trabajo de desarrollo
- Configurar y administrar varios entornos de implementación
- Implementar prácticas seguras de administración de la configuración
- Solucionar problemas relacionados con la configuración
- Personalizar el comportamiento de azd para requisitos organizativos específicos

Esta guía completa abarca todos los aspectos de la configuración de Azure Developer CLI para optimizar los flujos de trabajo de desarrollo e implementación.

## Comprender los agentes de IA en un proyecto de azd

Si no conoces los agentes de IA, aquí tienes una forma sencilla de entender cómo encajan en el mundo de azd.

### ¿Qué es un agente?

Un agente es un software que puede recibir una solicitud, razonar sobre ella y realizar acciones, a menudo mediante la llamada a un modelo de IA, la búsqueda de datos o la invocación de otros servicios. En un proyecto de azd, un agente es simplemente otro **servicio** junto con la interfaz web o el back-end de la API.

### Cómo encajan los agentes en la estructura de un proyecto de azd

Un proyecto de azd consta de tres capas: **infraestructura**, **código**, y **configuración**. Los agentes se integran en estas capas igual que cualquier otro servicio:

| Capa | Función en una aplicación tradicional | Función en un agente |
|-------|-------------------------------------|---------------------------|
| **Infraestructura** (`infra/`) | Aprovisiona una aplicación web y una base de datos | Aprovisiona un punto de conexión de modelo de IA, un índice de búsqueda o un host de agentes |
| **Código** (`src/`) | Contiene el código fuente de la interfaz y de la API | Contiene la lógica del agente y las definiciones de prompts |
| **Configuración** (`azure.yaml`) | Enumera los servicios y sus destinos de hospedaje | Enumera el agente como servicio e indica dónde están su código y su host |

### El papel de `azure.yaml`

No necesitas memorizar la sintaxis ahora mismo. En términos conceptuales, `azure.yaml` es el archivo donde le indicas a azd: *"Estos son los servicios que componen mi aplicación y aquí es donde se encuentra su código."*

Cuando el proyecto incluye un agente de IA, `azure.yaml` simplemente lo enumera como uno de los servicios. Así, azd sabe que debe aprovisionar la infraestructura adecuada (como un punto de conexión de Microsoft Foundry Models o una Container App para hospedar el agente) e implementar el código del agente, igual que haría con una aplicación web o una API.

Esto significa que no hay nada fundamentalmente nuevo que aprender. Si entiendes cómo azd administra un servicio web, ya entiendes cómo administra un agente.

## Jerarquía de configuración

azd tiene distintas superficies de configuración, no una única capa universal:
- **Preferencias globales del usuario**: `~/.azd/config.json`, administradas por `azd config`.
- **La definición del proyecto**: `azure.yaml` especifica los servicios, la infraestructura y los hooks.
- **Selección del entorno local**: `.azure/config.json`.
- **Valores específicos de cada entorno**: `.azure/<name>/.env`, administrados por `azd env`; los ajustes adicionales se encuentran en el entorno `config.json`.
- **Indicadores y variables del proceso**: solo anulan los ajustes compatibles con un comando específico/proveedor.

Un valor `azd env set` arbitrario no se convierte automáticamente en un parámetro de infraestructura ni en un ajuste de la aplicación implementada. Haz referencia a él explícitamente en el archivo de parámetros, en una configuración de servicio compatible o en un hook.

## Configuración global

### Establecer valores predeterminados globales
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

### Ajustes globales comunes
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

## 🏗️ Configuración del proyecto

### Estructura de azure.yaml
El archivo `azure.yaml` es el núcleo de tu proyecto de azd:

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

Este es un **ejemplo de definición de proyecto**, no una plantilla inicial proporcionada. Crea los directorios de código fuente, los scripts de hooks, los scripts de paquetes y los archivos correspondientes que se mencionan `infra/main.bicep`/`main.parameters.json` antes de ejecutarlo. Las bases de datos pertenecen a la infraestructura; `postgres` no es un host de servicios integrado. Los parámetros de infraestructura van en el archivo de parámetros del proveedor, no en `infra.parameters`.

### Opciones de configuración de servicios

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

#### Hooks de compilación específicos del lenguaje

Los siguientes fragmentos de servicios ilustran hooks; combínalos con el valor real de cada servicio `project` y `host`. `buildCommand` y `startCommand` no son propiedades genéricas de los servicios de azd. Configura el inicio en la aplicación, el Dockerfile o la infraestructura del host.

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

## 🌟 Administración de entornos

### Crear entornos
```bash
# Create a new environment
azd env new development

# Create with specific location
azd env new staging --location "westus2"

# Create from template
azd env new production --subscription "prod-sub-id" --location "eastus"
```

### Configuración del entorno
Los valores principales del entorno se guardan en `.azure/<env-name>/.env`, incluidos `AZURE_ENV_NAME`, `AZURE_SUBSCRIPTION_ID`y `AZURE_LOCATION`. Usa `azd env config get/set` para otros ajustes JSON del entorno. El siguiente JSON representa un **estado conceptual de la aplicación**, no un esquema de configuración de azd; no lo copies en los archivos de azd:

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

### Variables de entorno

**Solo para demostración en texto sin formato.** Los valores normales de `azd env set` se escriben en `.azure/<name>/.env` y se pueden mostrar con comandos de lectura. No uses la clave de API del ejemplo como credencial real. Para los secretos, usa `azd env set-secret` y una conexión explícita en tiempo de ejecución.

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

### Plantillas de entorno
Crea un **no secreto y mantenido manualmente** `.env.example` en la raíz del proyecto para que la configuración sea coherente. azd no carga automáticamente un archivo llamado `env.template`:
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

### Compartir entornos con un equipo

Cuando varias personas trabajan en un proyecto, deben ponerse de acuerdo sobre **qué se comparte con el repositorio y qué se mantiene local**. azd guarda cada entorno en una carpeta `.azure/` , y no todo su contenido debería confirmarse en el repositorio.

**Qué contiene `.azure/`:**

```
.azure/
├── config.json              # which env is currently selected (local)
└── <env-name>/
    ├── config.json          # additional environment settings
    └── .env                 # subscription, location, outputs; may contain secrets!
```

**Qué se debe incluir en gitignore.** La configuración predeterminada de azd `.gitignore` ya excluye `.azure/`. Déjalo así: los archivos `.env` pueden contener secretos, y los identificadores de recursos corresponden a quien los aprovisionó. Cada integrante del equipo crea su entorno **propio** localmente:

```bash
# Every developer runs this once to get their own isolated environment
azd env new dev-alice
azd up
```

**Cambiar de entorno.** Un desarrollador que administra varios entornos selecciona el activo antes de ejecutar comandos:

```bash
azd env list                 # see all local environments and which is default
azd env select staging       # make 'staging' the active environment
azd env get-values           # confirm you're pointed at the right one
```

**Proporcionar valores predeterminados no secretos al equipo.** Confirma `.env.example` fuera del directorio `.azure/` ignorado. Los nuevos integrantes del equipo lo copian en un archivo local ignorado, completan los valores y lo importan explícitamente con `azd env set --file <local-file>`. Nunca importes marcadores de posición vacíos sobre un entorno que ya funciona.

**Entornos en CI/y CD.** Las canalizaciones no leen tu carpeta `.azure/` local. En su lugar, proporciona los valores del entorno como variables de canalización/y secretos; azd los lee del entorno del proceso:

```bash
# In CI, azd reads these from the environment, not from .azure/
export AZURE_ENV_NAME=production
export AZURE_LOCATION=eastus2
export AZURE_SUBSCRIPTION_ID="<sub-id>"
azd provision --no-prompt
azd deploy --no-prompt
```

> **Regla general:** El código de infraestructura (`infra/`, `azure.yaml`) se comparte en Git; el estado del entorno *y los secretos* (`.azure/`) son específicos de cada desarrollador y canalización. `azd pipeline config` configura automáticamente las variables de canalización por ti.

## 🔐 Configuración de autenticación

### Integración con Azure CLI
```bash
# Explicit opt-in; NOT the default
azd config set auth.useAzCliAuth true

# Login with specific tenant
az login --tenant "<tenant-id>"

# Set default subscription
az account set --subscription "<subscription-id>"
```

### Autenticación con entidad de servicio
Para canalizaciones de CI/y CD:
```bash
# Set environment variables
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
export AZURE_TENANT_ID="your-tenant-id"

# Authenticate azd explicitly (prefer pipeline federation over a long-lived secret)
azd auth login --client-id "$AZURE_CLIENT_ID" \
  --client-secret "$AZURE_CLIENT_SECRET" --tenant-id "$AZURE_TENANT_ID"
```

### Identidad administrada
Para entornos hospedados en Azure:
```bash
# Enable managed identity authentication
azd auth login --managed-identity
# Alternative: choose an identity assigned to the host by client ID
azd auth login --managed-identity --client-id "<managed-identity-client-id>"
```

## 🏗️ Configuración de infraestructura

### Parámetros de Bicep
Configura los parámetros de infraestructura en `infra/main.parameters.json`:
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

### Configuración de Terraform
En proyectos de Terraform, azd sustituye los marcadores de posición en `infra/main.tfvars.json`. Estos nombres deben coincidir con las variables de entrada declaradas en Terraform:
```json
{
  "environment_name": "${AZURE_ENV_NAME}",
  "location": "${AZURE_LOCATION}",
  "app_service_sku": "B1"
}
```

## 🚀 Configuración de implementación

### Configuración de compilación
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

### Configuración de Docker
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
Las rutas son relativas al proyecto del servicio. El Dockerfile debe declarar cualquier valor `ARG` que utilice. En una compilación de varias etapas, coloca al final la etapa que se va a implementar o usa un flujo de empaquetado personalizado; `docker.target` no es una propiedad compatible en el esquema revisado.

## 🔧 Configuración avanzada

### Nombres personalizados de recursos
```yaml
# azure.yaml fragment: override resource-group discovery where appropriate
resourceGroup: rg-${AZURE_ENV_NAME}
```

Define los nombres reales de los recursos en Bicep/y Terraform, y asegúrate de que la creación del grupo de recursos sea coherente con este ajuste. No existen claves de configuración genéricas `naming.storageAccount` ni `naming.keyVault` .

### Configuración de red
```json
{
  "vnetAddressPrefix": { "value": "10.0.0.0/16" },
  "subnetAddressPrefix": { "value": "10.0.1.0/24" },
  "enablePrivateEndpoints": { "value": true }
}
```

Combina estas entradas de parámetros **ilustrativas** en `infra/main.parameters.json` dentro de `parameters`, y declara y utiliza los parámetros correspondientes en Bicep. Por sí solas, no hacen nada.

### Configuración de supervisión
Aprovisiona Application Insights y Log Analytics en Bicep/y Terraform, y configura la telemetría de la aplicación en tu SDK. No hay ningún bloque genérico de nivel superior `monitoring` en `azure.yaml` que cree estos recursos. Consulta [la infraestructura de supervisión](../chapter-04-infrastructure/provisioning.md#-monitoring-and-observability).

## 🎯 Configuraciones específicas de cada entorno

### Entorno de desarrollo
```bash
# .azure/development/.env
DEBUG=true
LOG_LEVEL=debug
ENABLE_HOT_RELOAD=true
MOCK_EXTERNAL_APIS=true
```

### Entorno de pruebas
```bash
# .azure/staging/.env
DEBUG=false
LOG_LEVEL=info
ENABLE_MONITORING=true
USE_PRODUCTION_APIS=true
```

### Entorno de producción
```bash
# .azure/production/.env
DEBUG=false
LOG_LEVEL=error
ENABLE_MONITORING=true
ENABLE_SECURITY_HEADERS=true
```

## 🔍 Validación de la configuración

### Validar la configuración
```bash
# Inspect supported global settings and current project
azd config options
azd show

# Test environment variables
azd env get-values

# Validate infrastructure
azd provision --preview
```

### Scripts de configuración
Crea scripts de validación en `scripts/`:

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

## 🎓 Prácticas recomendadas

### 1. Usa variables de entorno
```yaml
# Good: Use environment variables
database:
  connectionString: ${DATABASE_CONNECTION_STRING}

```

Evita codificar valores confidenciales directamente (configuración ilustrativa independiente, no una segunda clave `database` en el mismo archivo):

```yaml
# Avoid: Hardcode sensitive values
database:
  connectionString: "Server=myserver;Database=mydb;User=myuser;Password=mypassword"
```

### 2. Organiza los archivos de configuración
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

### 3. Consideraciones sobre el control de versiones
```bash
# .gitignore
.azure/*/config.json         # Environment configs (contain resource IDs)
.azure/*/.env               # Environment variables (may contain secrets)
.env                        # Local environment file
```

### 4. Documentación de la configuración
Documenta la configuración en `CONFIG.md`:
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

## 🎯 Ejercicios prácticos

### Ejercicio 1: Configuración de varios entornos (15 minutos)

**Objetivo**: Crea y configura tres entornos locales con distintos valores. Empieza con un proyecto inicializado; si esos nombres ya existen, usa otros que estén disponibles. Estos valores específicos de la aplicación no cambian la configuración de tiempo de ejecución de la telemetría/hasta que la plantilla los utilice.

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

**Criterios de éxito:**
- [ ] Se crearon correctamente tres entornos
- [ ] Cada entorno tiene una configuración única
- [ ] Se puede cambiar de entorno sin errores
- [ ] `azd env list` muestra los tres entornos

### Ejercicio 2: Referencias a secretos de Key Vault (10-20 minutos)

**Objetivo**: Almacena una referencia a Key Vault en lugar del texto sin formato. **Punto de partida:** un entorno inicializado, inicio de sesión en Azure y acceso a un Key Vault con permisos para crear/y leer un secreto ficticio. Las operaciones del almacén pueden generar cargos.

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

**Criterios de éxito:**
- [ ] El comando interactivo muestra el almacén seleccionado y la referencia al secreto
- [ ] El archivo local `.env` contiene una referencia en lugar del secreto ficticio
- [ ] Se puede explicar que la identidad en tiempo de ejecución/y el consumo de RBAC aún deben configurarse

**Problemas comunes:** un error 403 requiere el rol correcto del plano de datos del almacén y tiempo para que se propague; `azd env set ... --secret` no es un comando válido. No se debe suponer que la salida normal `get-values`/`get-value` está redactada. Elimina la referencia de prueba con `azd env unset TRAINING_API_KEY`; esto no elimina el secreto del almacén, que deberás limpiar por separado si lo creaste.

## Pasos siguientes

- [Tu primer proyecto](../chapter-01-foundation/first-project.md) - Pon en práctica la configuración
- [Guía de implementación](../chapter-04-infrastructure/deployment-guide.md) - Usa la configuración para implementar
- [Aprovisionamiento de recursos](../chapter-04-infrastructure/provisioning.md) - Configuraciones listas para producción

## Referencias

- [Referencia de configuración de azd](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [Esquema de azure.yaml](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-schema)
- [Variables de entorno](https://learn.microsoft.com/azure/developer/azure-developer-cli/manage-environment-variables)

---

**Navegación del capítulo:**
- **📚 Inicio del curso**: [AZD para principiantes](../../README.md)
- **📖 Capítulo actual**: Capítulo 3 - Configuración y autenticación
- **⬅️ Anterior**: [Tu primer proyecto](../chapter-01-foundation/first-project.md)
- **➡️ Capítulo siguiente**: [Capítulo 4: Infraestructura como código](../chapter-04-infrastructure/deployment-guide.md)
- **Siguiente lección**: [Autenticación y seguridad](authsecurity.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->