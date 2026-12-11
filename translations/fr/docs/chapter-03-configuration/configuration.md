# Guide de configuration

**Navigation dans le chapitre:**
- **📚 Accueil du cours**: [AZD pour les débutants](../../README.md)
- **📖 Chapitre actuel**: Chapitre 3 - Configuration et authentification
- **⬅️ Précédent**: [Votre premier projet](../chapter-01-foundation/first-project.md)
- **➡️ Suivant**: [Guide de déploiement](../chapter-04-infrastructure/deployment-guide.md)
- **🚀 Chapitre suivant**: [Chapitre 4 : Infrastructure as Code](../chapter-04-infrastructure/deployment-guide.md)

## Introduction

> Vérifié en fonction de `azd 1.37.2` (novembre 2026). Les commandes Bash supposent qu’un projet azd a été initialisé. Sauf indication explicite qu’il s’agit d’un fichier complet, les extraits YAML/Bicep sont des fragments à fusionner avec les fichiers de projet correspondants, et non des projets autonomes exécutables.

Ce guide complet couvre tous les aspects de la configuration d’Azure Developer CLI pour optimiser les flux de développement et de déploiement. Vous découvrirez la hiérarchie de configuration, la gestion des environnements, les méthodes d’authentification et les modèles de configuration avancés qui permettent des déploiements Azure efficaces et sécurisés.

## Objectifs d’apprentissage

À la fin de cette leçon, vous pourrez :
- Maîtriser la hiérarchie de configuration d’azd et comprendre les priorités entre les paramètres
- Configurer efficacement les paramètres globaux et propres au projet
- Gérer plusieurs environnements avec différentes configurations
- Mettre en œuvre des modèles sécurisés d’authentification et d’autorisation
- Comprendre les modèles de configuration avancés pour les scénarios complexes

## Résultats d’apprentissage

Après avoir terminé cette leçon, vous serez en mesure de :
- Configurer azd pour optimiser les flux de développement
- Configurer et gérer plusieurs environnements de déploiement
- Mettre en œuvre des pratiques sécurisées de gestion de la configuration
- Résoudre les problèmes liés à la configuration
- Personnaliser le comportement d’azd en fonction des exigences propres à une organisation

Ce guide complet couvre tous les aspects de la configuration d’Azure Developer CLI pour optimiser les flux de développement et de déploiement.

## Comprendre les agents d’IA dans un projet azd

Si les agents d’IA sont nouveaux pour vous, voici une façon simple de les concevoir dans l’univers azd.

### Qu’est-ce qu’un agent ?

Un agent est un logiciel qui peut recevoir une demande, la traiter et agir — souvent en appelant un modèle d’IA, en recherchant des données ou en invoquant d’autres services. Dans un projet azd, un agent est simplement un autre **service** aux côtés de votre interface web ou de votre API backend.

### Place des agents dans la structure d’un projet azd

Un projet azd comprend trois couches : **l’infrastructure**, **le code**, et la **configuration**. Les agents s’intègrent à ces couches comme n’importe quel autre service :

| Couche | Rôle dans une application traditionnelle | Rôle pour un agent |
|-------|-------------------------------------|---------------------------|
| **Infrastructure** (`infra/`) | Met en place une application web et une base de données | Met en place un point de terminaison de modèle d’IA, un index de recherche ou un hôte d’agent |
| **Code** (`src/`) | Contient le code source de votre interface et de votre API | Contient la logique de votre agent et les définitions de ses invites |
| **Configuration** (`azure.yaml`) | Répertorie vos services et leurs cibles d’hébergement | Répertorie votre agent comme service et indique son code et son hôte |

### Le rôle de `azure.yaml`

Vous n’avez pas besoin d’en mémoriser la syntaxe tout de suite. En résumé, `azure.yaml` est le fichier dans lequel vous indiquez à azd : *"Voici les services qui composent mon application et l’emplacement de leur code."*

Lorsque votre projet inclut un agent d’IA, `azure.yaml` répertorie simplement cet agent parmi les services. azd sait alors qu’il doit mettre en place l’infrastructure appropriée (comme un point de terminaison Microsoft Foundry Models ou une Container App pour héberger l’agent) et déployer le code de votre agent — comme il le ferait pour une application web ou une API.

Cela signifie qu’il n’y a rien de fondamentalement nouveau à apprendre. Si vous comprenez comment azd gère un service web, vous comprenez déjà comment il gère un agent.

## Hiérarchie de configuration

azd possède plusieurs surfaces de configuration distinctes, et non une couche de superposition universelle :
- **Préférences globales de l’utilisateur**: `~/.azd/config.json`, gérées par `azd config`.
- **Définition du projet**: `azure.yaml` spécifie les services, l’infrastructure et les hooks.
- **Sélection de l’environnement local**: `.azure/config.json`.
- **Valeurs propres à chaque environnement**: `.azure/<name>/.env`, gérées par `azd env`; des paramètres supplémentaires se trouvent dans le fichier `config.json`.
- **Options et variables de processus**: ne remplacent que les paramètres pris en charge par une commande donnée/fournisseur.

Une valeur `azd env set` arbitraire ne devient pas automatiquement un paramètre d’infrastructure ou un paramètre de l’application déployée. Référencez-la explicitement dans le fichier de paramètres, la configuration de service prise en charge ou un hook.

## Configuration globale

### Définir les valeurs par défaut globales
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

### Paramètres globaux courants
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

## 🏗️ Configuration du projet

### Structure de azure.yaml
Le fichier `azure.yaml` est au cœur de votre projet azd :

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

Il s’agit d’un exemple de **définition de projet**, et non d’un modèle de démarrage fourni. Créez les répertoires sources, les scripts de hook, les scripts de package et les fichiers `infra/main.bicep`/`main.parameters.json` correspondants mentionnés avant de l’exécuter. Les bases de données doivent figurer dans l’infrastructure ; `postgres` n’est pas un hôte de service intégré. Les paramètres d’infrastructure doivent figurer dans le fichier de paramètres du fournisseur, et non dans `infra.parameters`.

### Options de configuration des services

#### Types d’hôtes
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

#### Hooks de génération propres aux langages

Les fragments de service suivants illustrent des hooks ; fusionnez-les avec les éléments réels `project` et `host`. `buildCommand` et `startCommand` ne sont pas des propriétés génériques de service azd. Configurez le démarrage dans l’application, le Dockerfile ou l’infrastructure de l’hôte.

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

## 🌟 Gestion des environnements

### Créer des environnements
```bash
# Create a new environment
azd env new development

# Create with specific location
azd env new staging --location "westus2"

# Create from template
azd env new production --subscription "prod-sub-id" --location "eastus"
```

### Configuration de l’environnement
Les valeurs principales de l’environnement se trouvent dans `.azure/<env-name>/.env`, notamment `AZURE_ENV_NAME`, `AZURE_SUBSCRIPTION_ID`, et `AZURE_LOCATION`. Utilisez `azd env config get/set` pour les paramètres JSON d’environnement supplémentaires. Le JSON suivant représente un **état conceptuel de l’application**, et non un schéma de configuration azd ; ne le copiez pas dans les fichiers d’azd :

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

### Variables d’environnement

**Démonstration en texte brut uniquement.** Les valeurs ordinaires `azd env set` sont écrites dans `.azure/<name>/.env` et peuvent être affichées par les commandes de lecture. N’utilisez pas la clé API de l’exemple comme véritable identifiant. Pour les secrets, utilisez `azd env set-secret` et configurez explicitement leur utilisation à l’exécution.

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

### Modèles d’environnement
Créez un fichier **non secret, géré manuellement** `.env.example` à la racine du projet pour assurer une configuration cohérente. azd ne charge pas automatiquement un fichier nommé `env.template`:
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

### Partager des environnements avec une équipe

Lorsque plusieurs personnes travaillent sur un projet, vous devez vous mettre d’accord sur **ce qui est versionné avec le dépôt et ce qui reste local**. azd conserve chaque environnement dans un dossier `.azure/` , et il ne faut pas valider tous ses fichiers dans le dépôt.

**Contenu de `.azure/`:**

```
.azure/
├── config.json              # which env is currently selected (local)
└── <env-name>/
    ├── config.json          # additional environment settings
    └── .env                 # subscription, location, outputs; may contain secrets!
```

**À exclure avec gitignore.** Le fichier `.gitignore` par défaut d’azd exclut déjà `.azure/`. Ne changez rien : les fichiers `.env` peuvent contenir des secrets, et les ID de ressources sont propres à la personne qui les a créés. Chaque membre de l’équipe crée son propre **environnement** local :

```bash
# Every developer runs this once to get their own isolated environment
azd env new dev-alice
azd up
```

**Basculer entre les environnements.** Un développeur qui gère plusieurs environnements sélectionne celui qui est actif avant d’exécuter des commandes :

```bash
azd env list                 # see all local environments and which is default
azd env select staging       # make 'staging' the active environment
azd env get-values           # confirm you're pointed at the right one
```

**Fournir des valeurs par défaut non secrètes à l’équipe.** Validez le fichier `.env.example` en dehors du répertoire `.azure/` ignoré. Les nouveaux membres de l’équipe le copient dans un fichier local ignoré, le remplissent et l’importent explicitement avec `azd env set --file <local-file>`. N’importez jamais des valeurs de remplacement vides par-dessus un environnement fonctionnel.

**Environnements dans CI/CD.** Les pipelines ne lisent pas votre dossier local `.azure/` . Fournissez plutôt les valeurs de l’environnement sous forme de variables de pipeline/et de secrets ; azd les lit dans l’environnement du processus :

```bash
# In CI, azd reads these from the environment, not from .azure/
export AZURE_ENV_NAME=production
export AZURE_LOCATION=eastus2
export AZURE_SUBSCRIPTION_ID="<sub-id>"
azd provision --no-prompt
azd deploy --no-prompt
```

> **Règle générale:** le code d’infrastructure (`infra/`, `azure.yaml`) est partagé dans Git ; l’état et les *secrets de l’environnement* (`.azure/`) sont propres à chaque développeur et à chaque pipeline. `azd pipeline config` configure automatiquement les variables du pipeline.

## 🔐 Configuration de l’authentification

### Intégration Azure CLI
```bash
# Explicit opt-in; NOT the default
azd config set auth.useAzCliAuth true

# Login with specific tenant
az login --tenant "<tenant-id>"

# Set default subscription
az account set --subscription "<subscription-id>"
```

### Authentification par principal de service
Pour les pipelines CI/CD :
```bash
# Set environment variables
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
export AZURE_TENANT_ID="your-tenant-id"

# Authenticate azd explicitly (prefer pipeline federation over a long-lived secret)
azd auth login --client-id "$AZURE_CLIENT_ID" \
  --client-secret "$AZURE_CLIENT_SECRET" --tenant-id "$AZURE_TENANT_ID"
```

### Identité managée
Pour les environnements hébergés sur Azure :
```bash
# Enable managed identity authentication
azd auth login --managed-identity
# Alternative: choose an identity assigned to the host by client ID
azd auth login --managed-identity --client-id "<managed-identity-client-id>"
```

## 🏗️ Configuration de l’infrastructure

### Paramètres Bicep
Configurez les paramètres d’infrastructure dans `infra/main.parameters.json`:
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

### Configuration Terraform
Pour les projets Terraform, azd remplace les espaces réservés dans `infra/main.tfvars.json`. Ces noms doivent correspondre aux variables d’entrée Terraform déclarées :
```json
{
  "environment_name": "${AZURE_ENV_NAME}",
  "location": "${AZURE_LOCATION}",
  "app_service_sku": "B1"
}
```

## 🚀 Configuration du déploiement

### Configuration de la génération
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

### Configuration de Docker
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
Les chemins sont relatifs au projet de service. Le Dockerfile doit déclarer toutes les valeurs `ARG` qu’il utilise. Pour une génération en plusieurs étapes, placez en dernier l’étape déployable ou utilisez un flux de packaging personnalisé ; `docker.target` n’est pas une propriété prise en charge dans le schéma vérifié.

## 🔧 Configuration avancée

### Nommage personnalisé des ressources
```yaml
# azure.yaml fragment: override resource-group discovery where appropriate
resourceGroup: rg-${AZURE_ENV_NAME}
```

Définissez les noms réels des ressources dans Bicep/et Terraform, et veillez à ce que la création du groupe de ressources soit cohérente avec ce paramètre. Il n’existe aucune clé de configuration générique `naming.storageAccount` ou `naming.keyVault` .

### Configuration réseau
```json
{
  "vnetAddressPrefix": { "value": "10.0.0.0/16" },
  "subnetAddressPrefix": { "value": "10.0.1.0/24" },
  "enablePrivateEndpoints": { "value": true }
}
```

Fusionnez ces entrées de paramètres **à titre d’illustration** dans `infra/main.parameters.json` sous `parameters`, puis déclarez et utilisez les paramètres correspondants dans Bicep. Elles n’ont aucun effet à elles seules.

### Configuration de la supervision
Mettez en place Application Insights et Log Analytics dans Bicep/ou Terraform, puis configurez la télémétrie de l’application dans votre SDK. Il n’existe aucun bloc générique de premier niveau `monitoring` dans `azure.yaml` qui crée ces ressources. Consultez l’élément [infrastructure de supervision](../chapter-04-infrastructure/provisioning.md#-monitoring-and-observability).

## 🎯 Configurations propres à chaque environnement

### Environnement de développement
```bash
# .azure/development/.env
DEBUG=true
LOG_LEVEL=debug
ENABLE_HOT_RELOAD=true
MOCK_EXTERNAL_APIS=true
```

### Environnement de préproduction
```bash
# .azure/staging/.env
DEBUG=false
LOG_LEVEL=info
ENABLE_MONITORING=true
USE_PRODUCTION_APIS=true
```

### Environnement de production
```bash
# .azure/production/.env
DEBUG=false
LOG_LEVEL=error
ENABLE_MONITORING=true
ENABLE_SECURITY_HEADERS=true
```

## 🔍 Validation de la configuration

### Valider la configuration
```bash
# Inspect supported global settings and current project
azd config options
azd show

# Test environment variables
azd env get-values

# Validate infrastructure
azd provision --preview
```

### Scripts de configuration
Créez des scripts de validation dans `scripts/`:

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

## 🎓 Bonnes pratiques

### 1. Utiliser des variables d’environnement
```yaml
# Good: Use environment variables
database:
  connectionString: ${DATABASE_CONNECTION_STRING}

```

Évitez de coder en dur des valeurs sensibles (configuration illustrative distincte, et non une deuxième `database` clé dans le même fichier):

```yaml
# Avoid: Hardcode sensitive values
database:
  connectionString: "Server=myserver;Database=mydb;User=myuser;Password=mypassword"
```

### 2. Organiser les fichiers de configuration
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

### 3. Considérations relatives au contrôle de version
```bash
# .gitignore
.azure/*/config.json         # Environment configs (contain resource IDs)
.azure/*/.env               # Environment variables (may contain secrets)
.env                        # Local environment file
```

### 4. Documenter la configuration
Documentez votre configuration dans `CONFIG.md`:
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

## 🎯 Exercices pratiques

### Exercice 1 : Configuration multi-environnement (15 minutes)

**Objectif**: Créez et configurez trois environnements locaux avec des valeurs différentes. Commencez dans un projet initialisé ; si ces noms existent déjà, choisissez-en d’autres. Ces valeurs propres à l’application ne modifient pas les paramètres d’exécution de la télémétrie/tant que votre modèle ne les utilise pas.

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

**Critères de réussite:**
- [ ] Trois environnements créés avec succès
- [ ] Chaque environnement possède une configuration unique
- [ ] Possibilité de passer d’un environnement à l’autre sans erreur
- [ ] `azd env list` affiche les trois environnements

### Exercice 2 : Références aux secrets Key Vault (10 à 20 minutes)

**Objectif**: Stockez une référence Key Vault plutôt qu’une valeur en texte brut. **Prérequis:** un environnement initialisé, une connexion Azure et l’accès à un Key Vault avec les autorisations nécessaires pour créer/et lire un secret de test. Les opérations sur le coffre peuvent entraîner des frais.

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

**Critères de réussite:**
- [ ] La commande interactive indique le coffre sélectionné et la référence au secret
- [ ] Le fichier local `.env` contient une référence plutôt que le secret de test
- [ ] Possibilité d’expliquer que l’identité d’exécution/et la consommation du secret doivent toujours être configurées

**Problèmes courants:** une erreur 403 nécessite le rôle de plan de données approprié pour le coffre et un délai de propagation ; `azd env set ... --secret` n’est pas une commande valide. Ne supposez pas que la sortie ordinaire est masquée. `get-values`/`get-value` Supprimez la référence de formation avec `azd env unset TRAINING_API_KEY`; cela ne supprime pas le secret du coffre, que vous devez nettoyer séparément si vous l’avez créé.

## Étapes suivantes

- [Votre premier projet](../chapter-01-foundation/first-project.md) - Mettre la configuration en pratique
- [Guide de déploiement](../chapter-04-infrastructure/deployment-guide.md) - Utiliser la configuration pour le déploiement
- [Approvisionnement des ressources](../chapter-04-infrastructure/provisioning.md) - Configurations prêtes pour la production

## Références

- [Référence de configuration azd](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [Schéma de azure.yaml](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-schema)
- [Variables d’environnement](https://learn.microsoft.com/azure/developer/azure-developer-cli/manage-environment-variables)

---

**Navigation dans le chapitre:**
- **📚 Page d’accueil du cours**: [AZD For Beginners](../../README.md)
- **📖 Chapitre actuel**: Chapitre 3 - Configuration et authentification
- **⬅️ Précédent**: [Your First Project](../chapter-01-foundation/first-project.md)
- **➡️ Chapitre suivant**: [Chapter 4: Infrastructure as Code](../chapter-04-infrastructure/deployment-guide.md)
- **Leçon suivante**: [Authentication & Security](authsecurity.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->