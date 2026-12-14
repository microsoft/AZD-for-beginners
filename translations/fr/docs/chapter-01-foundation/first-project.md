# Votre premier projet – tutoriel pratique

**Navigation dans les chapitres:**
- **📚 Accueil du cours**: [AZD pour les débutants](../../README.md)
- **📖 Chapitre actuel**: Chapitre 1 - Fondements et démarrage rapide
- **⬅️ Précédent**: [Installation et configuration](installation.md)
- **➡️ Suivant**: [Apportez votre propre application](bring-your-own-app.md)
- **🚀 Chapitre suivant**: [Chapitre 2 : Développement axé sur l’IA](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Introduction

Bienvenue dans votre premier projet Azure Developer CLI! Vous allez déployer une application de gestion de tâches avec un frontend React, une API Node.js et Azure Cosmos DB. Le modèle conserve son nom historique `todo-nodejs-mongo`; son infrastructure actuelle utilise Cosmos DB for NoSQL. Consultez donc le fichier README téléchargé et `infra/` au lieu de déduire l’API de la base de données à partir de son nom.

> Vérifié par rapport à `azd 1.37.2` et au modèle public en novembre 2026. Les exemples ci-dessous utilisent Bash ; l’extraction JSON nécessite également `jq`. Les déploiements Azure entraînent des frais et n’ont pas été exécutés lors de cette vérification.

> **Avis concernant le modèle archivé (2026-12-10):** Les `todo-*` dépôts externes
> utilisés dans ce tutoriel historique sont désormais archivés. La compatibilité de leurs dépendances et de leur/environnement d’exécution
> n’est pas vérifiée par les tests d’exemple actuels de ce cours. Pour un premier déploiement
> maintenu, suivez le tutoriel sur l’API Flask
> [locale](../../examples/container-app/simple-flask-api/README.md).
> Ne considérez pas les anciennes commandes de modèle ci-dessous comme la méthode actuellement recommandée.

## Objectifs d’apprentissage

À la fin de ce tutoriel, vous serez en mesure de :
- Maîtriser le flux de travail d’initialisation de projets azd à l’aide de modèles
- Comprendre la structure des projets Azure Developer CLI et leurs fichiers de configuration
- Déployer une application de bout en bout sur Azure, avec mise en place de l’infrastructure
- Mettre en œuvre des stratégies de mise à jour et de redéploiement des applications
- Gérer plusieurs environnements de développement et de préproduction
- Appliquer des pratiques de nettoyage des ressources et de gestion des coûts

## Résultats d’apprentissage

À la fin de ce tutoriel, vous serez en mesure de :
- Initialiser et configurer de manière autonome des projets azd à partir de modèles
- Parcourir et modifier efficacement les structures de projets azd
- Déployer des applications complètes sur Azure à l’aide de commandes uniques
- Résoudre les problèmes courants de déploiement et d’authentification
- Gérer plusieurs environnements Azure pour différentes étapes de déploiement
- Mettre en œuvre des flux de déploiement continu pour les mises à jour d’applications

## Prise en main

### Liste de vérification des prérequis
- ✅ Azure Developer CLI installé ([Guide d’installation](installation.md))
- ✅ Authentification AZD effectuée avec `azd auth login`
- ✅ Git installé sur votre système
- ✅ Node.js 22 LTS (ou une version prise en charge requise par le modèle téléchargé)
- ✅ Visual Studio Code (recommandé)

Avant de continuer, exécutez le validateur de configuration depuis la racine du dépôt :

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### Vérifier votre configuration
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Vérifier l’authentification facultative d’Azure CLI

```bash
az account show
```

### Vérifier la version de Node.js
```bash
node --version
```

## Étape 1 : Choisir et initialiser un modèle

Commençons par un modèle populaire d’application de gestion de tâches, qui comprend un frontend React et un backend d’API Node.js.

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

### Que vient-il de se passer ?
- Le code du modèle a été téléchargé dans votre répertoire local
- Un fichier `azure.yaml` a été créé avec les définitions des services
- Le code de l’infrastructure a été configuré dans le répertoire `infra/` directory
- Une configuration d’environnement a été créée

## Étape 2 : Explorer la structure du projet

Examinons ce qu’azd a créé pour nous :

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

Vous devriez voir :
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

### Fichiers clés à comprendre

**azure.yaml** - Le cœur de votre projet azd :
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - Définition de l’infrastructure :
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## Étape 3 : Personnaliser votre projet (Facultatif)

Avant le déploiement, vous pouvez personnaliser l’application :

### Modifier le frontend
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Effectuez une modification simple :
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Configurer les variables d’environnement
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

Ces deux valeurs personnalisées ne sont stockées que localement. Le modèle standard ne les utilise pas, ni `WEBSITE_TITLE` ni `API_VERSION`, elles ne modifient donc pas l’application. La modification explicite du code ci-dessus change le titre affiché.

## Étape 4 : Déployer sur Azure

Passons à la partie passionnante : déployer l’ensemble sur Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Que se passe-t-il pendant le déploiement ?

Le flux de travail met en place l’infrastructure et empaquette le code/puis le déploie. L’ordre exact peut être personnalisé via `workflows.up` dans `azure.yaml`; ce modèle spécifie la mise en place, puis le déploiement. Ne partez pas du principe que toutes les phases se déroulent toujours dans le même ordre pour chaque modèle.

### Résultat attendu
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## Étape 5 : Tester votre application

### Accéder à votre application
Cliquez sur l’URL indiquée dans le résultat du déploiement, ou récupérez-la à tout moment :
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Tester l’application de gestion de tâches
1. **Ajouter une tâche** - Cliquez sur « Ajouter une tâche » et saisissez une tâche
2. **Marquer comme terminée** - Cochez les tâches terminées
3. **Supprimer des tâches** - Supprimez les tâches dont vous n’avez plus besoin

### Surveiller votre application
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Vérifier votre déploiement

Avant de poursuivre, parcourez cette liste de vérification rapide pour confirmer que tout fonctionne réellement — ne partez pas du principe que « le déploiement a réussi » signifie que « l’application fonctionne » :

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

**Le déploiement est vérifié lorsque:**
- ✅ `azd show` affiche une URL de point de terminaison accessible
- ✅ L’URL s’ouvre dans votre navigateur sans erreur
- ✅ Les fonctionnalités principales fonctionnent (ajout/terminaison/suppression d’une tâche)
- ✅ `azd monitor --logs` affiche les requêtes reçues sans erreurs inattendues

Si une vérification échoue, consultez le [Chapitre 7 : Dépannage](../chapter-07-troubleshooting/README.md).

## Étape 6 : Modifier et redéployer

Apportons une modification et voyons à quel point la mise à jour est facile :

### Modifier l’API
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Ajoutez un en-tête de réponse personnalisé :
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Déployer uniquement les modifications du code
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## Étape 7 : Gérer plusieurs environnements

Créez un environnement de préproduction pour tester les modifications avant la production :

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

### Comparaison des environnements
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## Étape 8 : Nettoyer les ressources

Lorsque vous avez terminé vos essais, nettoyez les ressources pour éviter des frais récurrents :

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Application classique ou application optimisée par l’IA : le même flux de travail

Vous venez de déployer une application Web traditionnelle. Mais si vous vouliez plutôt déployer une application optimisée par l’IA — par exemple une application de clavardage reposant sur Microsoft Foundry Models ?

Bonne nouvelle : **le flux de travail est identique.**

| Étape | Application classique de gestion de tâches | Application de clavardage IA |
|------|-----------------|-------------|
| Initialiser (répertoire vide) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| S’authentifier | `azd auth login` | `azd auth login` |
| Déployer | `azd up` | `azd up` |
| Surveiller | `azd monitor` | `azd monitor` |
| Nettoyer | `azd down --force --purge` | `azd down --force --purge` |

Les commandes du cycle de vie sont les mêmes, mais les prérequis diffèrent. Un modèle d’IA peut nécessiter l’accès à des modèles, un quota régional, l’ingestion de données et une configuration supplémentaire. Lisez son fichier README avant le déploiement ; `azd up` ne peut pas fournir les autorisations ou le quota manquants.

Voici le principe fondamental d’azd : **un flux de travail, n’importe quelle charge de travail.** Les compétences mises en pratique dans ce tutoriel — initialiser, déployer, surveiller, redéployer et nettoyer — s’appliquent aussi bien aux applications et aux agents d’IA.

---

## Ce que vous avez appris

Félicitations! Vous avez réussi à :
- ✅ Initialiser un projet azd à partir d’un modèle
- ✅ Explorer la structure du projet et les fichiers clés
- ✅ Déployer une application complète sur Azure
- ✅ Modifier le code et redéployer
- ✅ Gérer plusieurs environnements
- ✅ Nettoyer les ressources

## 🎯 Exercices de validation des compétences

### Exercice 1 : Déployer un autre modèle (15 minutes)
**Objectif**: Démontrer la maîtrise du flux de travail d’initialisation et de déploiement avec azd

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

**Critères de réussite:**
- [ ] L’application se déploie sans erreur
- [ ] L’URL de l’application est accessible dans le navigateur
- [ ] L’application fonctionne correctement (ajouter/supprimer des tâches)
- [ ] Toutes les ressources ont été nettoyées avec succès

### Exercice 2 : Personnaliser la configuration (20 minutes)
**Objectif**: S’exercer à stocker des valeurs d’environnement localement sans les confondre avec la configuration d’exécution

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

**Critères de réussite:**
- [ ] L’environnement personnalisé a été créé avec succès
- [ ] Les variables d’environnement ont été définies et peuvent être récupérées
- [ ] `azd env get-value APP_TITLE` affiche `My Custom Todo App`
- [ ] Peut expliquer pourquoi ces valeurs ne modifient pas l’application standard tant que le code ou l’infrastructure ne les/utilise pas

### Exercice 3 : Flux de travail multi-environnements (25 minutes)
**Objectif**: Maîtriser la gestion des environnements et les stratégies de déploiement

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

**Critères de réussite:**
- [ ] Deux environnements ont été créés avec des configurations différentes
- [ ] Les deux environnements ont été déployés avec succès
- [ ] Peut basculer d’un environnement à l’autre à l’aide de `azd env select`
- [ ] Les variables d’environnement diffèrent d’un environnement à l’autre
- [ ] Les deux environnements ont été nettoyés avec succès

## 📊 Votre progression

**Temps investi**: ~60 à 90 minutes  
**Compétences acquises**:
- ✅ Initialisation de projets à partir de modèles
- ✅ Mise en place de ressources Azure
- ✅ Flux de travail de déploiement d’applications
- ✅ Gestion des environnements
- ✅ Gestion de la configuration
- ✅ Nettoyage des ressources et gestion des coûts

**Étape suivante**: Vous êtes prêt à consulter le [Guide de configuration](../chapter-03-configuration/configuration.md) pour découvrir des modèles de configuration avancés!

## Résolution des problèmes courants

### Erreurs d’authentification
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Échecs de déploiement
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Conflits de noms de ressources
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Problèmes de port/et de réseau
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Étapes suivantes

Maintenant que vous avez terminé votre premier projet, explorez ces sujets avancés :

### 1. Personnaliser l’infrastructure
- [Infrastructure en tant que code](../chapter-04-infrastructure/provisioning.md)
- [Ajouter une infrastructure de base de données](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. Configurer le CI/et le CD
- [Guide de déploiement](../chapter-04-infrastructure/deployment-guide.md) - Flux de travail CI/et CD complets
- [Documentation Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - Configuration des pipelines

### 3. Bonnes pratiques pour la production
- [Guide de déploiement](../chapter-04-infrastructure/deployment-guide.md) - Sécurité, performances et surveillance

### 4. Découvrir d’autres modèles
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

## Ressources supplémentaires

### Ressources pédagogiques
- [Documentation Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Centre d’architecture Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Cadre Well-Architected Azure](https://learn.microsoft.com/en-us/azure/well-architected/)

### Communauté et assistance
- [Azure Developer CLI sur GitHub](https://github.com/Azure/azure-dev)
- [Communauté des développeurs Azure](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Modèles et exemples
- [Galerie officielle de modèles](https://azure.github.io/awesome-azd/)
- [Contributions de modèles de la communauté](https://github.com/Azure/awesome-azd)
- [Code source du modèle de gestion de tâches](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Félicitations pour avoir terminé votre premier projet azd!** Vous êtes maintenant prêt à créer et à déployer en toute confiance des applications remarquables sur Azure.

---

**Navigation dans les chapitres:**
- **📚 Accueil du cours**: [AZD pour les débutants](../../README.md)
- **📖 Chapitre actuel**: Chapitre 1 - Fondements et démarrage rapide
- **⬅️ Précédent**: [Installation et configuration](installation.md)
- **➡️ Suivant**: [Apportez votre propre application](bring-your-own-app.md)
- **🚀 Chapitre suivant**: [Chapitre 2 : Développement axé sur l’IA](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->