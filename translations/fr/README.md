# AZD pour les débutants : un parcours d’apprentissage structuré

![AZD-for-beginners](../../translated_images/fr/azdbeginners.5527441dd9f74068.webp) 

[![Abonnés GitHub](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![Forks GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![Étoiles GitHub](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Discord Azure](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Traductions automatisées (Toujours à jour)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabe](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgare](../bg/README.md) | [Birman (Myanmar)](../my/README.md) | [Chinois (simplifié)](../zh-CN/README.md) | [Chinois (traditionnel, Hong Kong)](../zh-HK/README.md) | [Chinois (traditionnel, Macao)](../zh-MO/README.md) | [Chinois (traditionnel, Taïwan)](../zh-TW/README.md) | [Croate](../hr/README.md) | [Tchèque](../cs/README.md) | [Danois](../da/README.md) | [Néerlandais](../nl/README.md) | [Estonien](../et/README.md) | [Finnois](../fi/README.md) | [Français](./README.md) | [Allemand](../de/README.md) | [Grec](../el/README.md) | [Hébreu](../he/README.md) | [Hindi](../hi/README.md) | [Hongrois](../hu/README.md) | [Indonésien](../id/README.md) | [Italien](../it/README.md) | [Japonais](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Coréen](../ko/README.md) | [Lituanien](../lt/README.md) | [Malais](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Népalais](../ne/README.md) | [Pidgin nigérian](../pcm/README.md) | [Norvégien](../no/README.md) | [Persan (Farsi)](../fa/README.md) | [Polonais](../pl/README.md) | [Portugais (Brésil)](../pt-BR/README.md) | [Portugais (Portugal)](../pt-PT/README.md) | [Pendjabi (Gurmukhi)](../pa/README.md) | [Roumain](../ro/README.md) | [Russe](../ru/README.md) | [Serbe (Cyrillique)](../sr/README.md) | [Slovaque](../sk/README.md) | [Slovène](../sl/README.md) | [Espagnol](../es/README.md) | [Swahili](../sw/README.md) | [Suédois](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamoul](../ta/README.md) | [Télougou](../te/README.md) | [Thaï](../th/README.md) | [Turc](../tr/README.md) | [Ukrainien](../uk/README.md) | [Ourdou](../ur/README.md) | [Vietnamien](../vi/README.md)

> **Préférez cloner le dépôt en local?**
>
> Ce dépôt comprend des traductions dans plus de 50 langues, ce qui augmente considérablement la taille du téléchargement. Pour cloner le dépôt sans les traductions, utilisez un extrait partiel :
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Vous disposerez ainsi de tout le nécessaire pour suivre le cours, avec un téléchargement beaucoup plus rapide.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Nouveautés d’azd aujourd’hui

> **Référence de validation des exemples (2026-12-10):** La dernière version stable du cœur est
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> Cette version modifie la substitution des variables d’environnement afin de préserver les guillemets, les barres obliques inverses,
> et les nouvelles lignes dans les paramètres Bicep/et Terraform. Les pipelines existants doivent être réexécutés
> `azd pipeline config` et les modifications générées examinées. La nouvelle prise en charge des fournisseurs d’extensions reste en
> `azd infra generate` version préliminaire **préversion**.
> Consultez l’ [enregistrement de validation des exemples](examples/VALIDATION.md) pour connaître précisément ce qui a réellement
> été vérifié ; l’examen d’une version ne prouve pas qu’un déploiement cloud a réussi.

### Ce que signifient les vérifications des exemples de décembre pour votre apprentissage

Commencez par les [quatre exemples d’applications locaux](examples/README.md), qui disposent de
preuves de vérification datées et basées sur Azure. Les appels d’inventaire de vente au détail et d’intégration
ont également réussi, mais le déploiement complet de vente au détail multirégion reste bloqué ;
ses conteneurs sont des espaces réservés, et non une application multi-agents opérationnelle.

L’image complète du conteneur de développement Bookworm [dev-container](docs/chapter-01-foundation/dev-containers.md)
se compile. La création par défaut après la création a échoué à cause de problèmes TLS avec le PyPI public sur le réseau de validation ;
un miroir explicite avec vérification de certificat a permis de terminer la configuration. Parmi dix dépôts
externes épinglés, 11 des 20 vérifications de test de compilation des composants/ont été effectuées et neuf
restent bloquées. Ces résultats ne certifient pas les déploiements Azure externes.
Consultez le [guide d’étude](resources/study-guide.md) pour un parcours de pratique, et l’
[enregistrement de validation](examples/VALIDATION.md) pour les preuves exactes et les limites.

> 📌 **Mise à jour sur la disponibilité générale de Foundry (2026-11-09):** Le **`microsoft.foundry` bundle 1.0 est désormais en disponibilité générale**, annoncé le [5 novembre 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Utilisez **`azd >= 1.37.0`** et installez-le avec `azd ext install microsoft.foundry`. Suivez le [guide pas à pas des agents hébergés](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) pour la configuration, les tests locaux et le déploiement. Cette mise à jour s’appuie sur les instructions publiées, et non sur un déploiement Azure en direct ; la disponibilité générale du bundle ne signifie pas que toutes les fonctionnalités facultatives, extensions ou SDK sont en disponibilité générale.

Azure Developer CLI prend en charge de nombreux types d’applications, notamment les applications web, les API et les agents d’IA, par l’intermédiaire d’hôtes, de modèles et d’extensions pris en charge.

Voici ce que cela signifie pour vous :

- **Un bundle en disponibilité générale pour le développement Foundry.** `microsoft.foundry` installe sept extensions essentielles, notamment celles pour les agents, les projets et Agent Inspector. Le code des agents et les paramètres de déploiement restent réunis dans `azure.yaml`.
- **Testez localement, puis déployez votre code.** Utilisez `azd ai agent init --deploy-mode code`, `azd provision`, et `azd ai agent run` pour examiner les requêtes et les réponses locales. Utilisez ensuite `azd deploy` pour effectuer une compilation à distance dans Foundry, sans compilation de conteneur locale.
- **Évaluez la qualité séparément.** Installez **`azure.ai.evaluations`** pour `azd ai eval generate`, `init`, et `run start`; il n’est pas inclus dans le bundle. Conservez les jeux de données et les grilles d’évaluation examinés avec votre code. Pour les projets plus anciens, suivez le [guide de migration de l’évaluation et de l’optimisation](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Réutilisez la configuration dans l’intégration continue/et le déploiement continu.** Après une `azd up`réussie, configurez un pipeline avec `azd pipeline config`. Installez le bundle sur l’exécuteur et conservez les paramètres d’authentification et d’environnement générés.
- **Des tâches quotidiennes plus simples.** Les versions récentes ont rendu `azd init` idempotent (sans danger à réexécuter), ont permis de `azd auth login` supprimer automatiquement les jetons obsolètes et ont ajouté une invite conviviale de `azd tool` première configuration.
- **Le flux de travail principal n’a pas changé.** Que vous déployiez une application de tâches, un microservice ou une solution d’IA multi-agents, les commandes sont les mêmes.

> **Remarque pour les utilisateurs d’Aspire:** Microsoft désigne désormais le produit simplement sous le nom de **Aspire** (anciennement « .NET Aspire »). La prise en charge d’Aspire par azd n’a pas changé : seul le nom a été mis à jour.

Si vous avez déjà utilisé azd, la prise en charge de l’IA est une extension naturelle, et non un outil distinct ou un parcours avancé. Si vous débutez, vous apprendrez un flux de travail qui fonctionne pour tout.

---

## 🚀 Qu’est-ce qu’Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** est un outil en ligne de commande convivial pour les développeurs qui simplifie le déploiement d’applications sur Azure. Au lieu de créer et de connecter manuellement des dizaines de ressources Azure, vous pouvez déployer des applications entières avec une seule commande.

### La magie de `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

Le modèle fournit la configuration de l’application et de l’infrastructure. Un déploiement réussi nécessite toujours des services pris en charge/des modèles, des quotas et des autorisations suffisants, des entrées correctes ainsi que la vérification de l’application déployée. `azd up` ne garantit pas automatiquement qu’un modèle est sécurisé, conforme ou prêt pour la production.

---

## ❓ Azure Developer CLI et Azure CLI : quelle différence ?

C’est la question la plus fréquente chez les débutants. Voici la réponse simple :

| Fonctionnalité | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Objectif** | Gérer des ressources Azure individuelles | Déployer des applications complètes |
| **Approche** | Axée sur l’infrastructure | Axée sur les applications |
| **Exemple** | `az webapp create --name myapp...` | `azd up` |
| **Courbe d’apprentissage** | Il faut connaître les services Azure | Il suffit de connaître votre application |
| **Idéal pour** | DevOps, infrastructure | Développeurs, prototypage |

### Analogie simple

- **Azure CLI** ressemble à une boîte à outils pour construire une maison : marteaux, scies, clous. Vous pouvez tout construire, mais vous devez connaître le métier.
- **Azure Developer CLI** ressemble au fait d’engager un entrepreneur : vous décrivez ce que vous voulez, et il s’occupe de la construction.

### Quand utiliser chacun

| Scénario | À utiliser |
|----------|----------|
| « Je veux déployer rapidement mon application web » | `azd up` |
| « Je dois uniquement créer un compte de stockage » | `az storage account create` |
| « Je crée une application d’IA complète » | `azd init --template azure-search-openai-demo` |
| « Je dois déboguer une ressource Azure spécifique » | `az resource show` |
| « Je veux déployer dans mon environnement de production configuré » | Examinez la configuration, les accès, les coûts et les contrôles opérationnels avant de `azd up --environment production` |

### Ils fonctionnent ensemble!

AZD et Azure CLI ont des configurations et des authentifications distinctes. Utilisez `azd auth login` pour AZD, et `az login` lorsqu’un hook ou une commande de diagnostic nécessite explicitement Azure CLI. Vous pouvez utiliser les deux :
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Trouvez des modèles dans Awesome AZD

Ne partez pas de zéro! **Awesome AZD** est la collection communautaire de modèles prêts à être déployés :

| Ressource | Description |
|----------|-------------|
| 🔗 [**Galerie Awesome AZD**](https://azure.github.io/awesome-azd/) | Parcourez plus de 200 modèles et déployez-les en un clic |
| 🔗 [**Proposer un modèle**](https://github.com/Azure/awesome-azd/issues) | Contribuez votre propre modèle à la communauté |
| 🔗 [**Dépôt GitHub**](https://github.com/Azure/awesome-azd) | Ajoutez une étoile et explorez le code source |

### Modèles d’IA populaires d’Awesome AZD

Choisissez un modèle dans son propre répertoire vide ; les commandes ci-dessous sont des alternatives. Le `.` final initialise ce répertoire.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Démarrer en 3 étapes

Avant de commencer, vérifiez que votre machine est prête pour le modèle que vous souhaitez déployer :

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Si une vérification obligatoire échoue, corrigez le problème avant de poursuivre le démarrage rapide.

### Étape 1 : installer AZD (2 minutes)

**Windows:**
```powershell
winget install microsoft.azd
```

**macOS:**
```bash
brew tap azure/azd && brew install azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

### Étape 2 : s’authentifier pour AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Si vous ne savez pas lequel vous convient, suivez le processus complet de configuration dans [Installation et configuration](docs/chapter-01-foundation/installation.md#authentication-setup).

### Étape 3 : Déployez votre première application

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Attendu : HTTP 200 avec `"status": "healthy"`. Un message indiquant que le déploiement est terminé
à lui seul ne prouve pas que l’application fonctionne. L’ancien `todo-nodejs-mongo`
modèle est archivé ; utilisez l’exemple local maintenu pour ce démarrage rapide.

### Nettoyage (N’oubliez pas!)

```bash
# Review the resources before confirming their removal
azd down
```

Exécutez le nettoyage depuis le répertoire de l’exemple sélectionné et vérifiez précisément l’environnement
et le groupe de ressources avant de confirmer. Vérifiez la suppression dans Azure ; une demande de
suppression n’est pas une suppression terminée. Les ressources Foundry réutilisées et les déploiements ARM de vente au détail
nécessitent leur propre [vérification du nettoyage](examples/README.md#cleanup).
Ne placez pas les identifiants, les identifiants de compte privés/et les vidages d’environnement
dans des commits, des tickets ou des demandes de tirage.

---

## 📚 Comment suivre ce cours

Ce cours est conçu pour un apprentissage **progressif** : commencez au niveau qui vous convient et progressez à votre rythme :

| Votre expérience | Commencez ici |
|-----------------|------------|
| **Tout nouveau sur Azure** | [Chapitre 1 : Fondamentaux](#-chapter-1-foundation--quick-start) |
| **Vous connaissez Azure, mais pas AZD** | [Chapitre 1 : Fondamentaux](#-chapter-1-foundation--quick-start) |
| **Vous souhaitez déployer des applications d’IA** | [Chapitre 2 : Développement axé sur l’IA](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Vous souhaitez une pratique concrète** | [🎓 Atelier interactif](workshop/README.md) — atelier guidé de 3 à 4 heures |
| **Vous avez besoin de modèles pour la production** | [Chapitre 8 : Production et entreprise](#-chapter-8-production--enterprise-patterns) |

### Configuration rapide

1. **Faites un fork de ce dépôt**: [![Les forks GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Clonez-le**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Obtenir de l’aide**: [Communauté Azure sur Discord](https://discord.com/invite/ByRwuEEgH4)

> **Vous préférez cloner le dépôt localement?**

> Ce dépôt comprend plus de 50 traductions, ce qui augmente considérablement la taille du téléchargement. Pour cloner le dépôt sans les traductions, utilisez sparse checkout :
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Vous disposerez ainsi de tout le nécessaire pour suivre le cours, avec un téléchargement beaucoup plus rapide.


## Présentation du cours

Maîtrisez Azure Developer CLI (azd) à l’aide de chapitres structurés pour un apprentissage progressif. **Accent particulier sur le déploiement d’applications d’IA avec l’intégration de Microsoft Foundry.**

### Pourquoi ce cours est essentiel pour les développeurs d’aujourd’hui

Les développeurs qui déploient des charges de travail d’IA ont souvent besoin de conseils sur les sujets suivants :
- Architectures d’IA complexes à plusieurs services
- Bonnes pratiques de déploiement de l’IA en production  
- Intégration et configuration des services Azure AI
- Optimisation des coûts des charges de travail d’IA
- Résolution des problèmes de déploiement spécifiques à l’IA

### Objectifs d’apprentissage

À l’issue de ce cours structuré, vous pourrez :
- **Maîtriser les fondamentaux d’AZD**: Concepts de base, installation et configuration
- **Déployer des applications d’IA**: Utiliser AZD avec les services Microsoft Foundry
- **Mettre en œuvre l’infrastructure en tant que code**: Gérer les ressources Azure avec des modèles Bicep
- **Résoudre les problèmes de déploiement**: Résoudre les problèmes courants et déboguer les défaillances
- **Optimiser pour la production**: Sécurité, mise à l’échelle, surveillance et gestion des coûts
- **Créer des solutions multi-agents**: Déployer des architectures d’IA complexes

## Avant de commencer : comptes, accès et prérequis

Avant de commencer le chapitre 1, assurez-vous que les éléments suivants sont en place. Les étapes d’installation présentées plus loin dans ce guide supposent que ces prérequis sont déjà satisfaits.

- **Un abonnement Azure**: Vous pouvez utiliser un abonnement existant, fourni par votre entreprise ou associé à votre compte personnel, ou créer un [essai gratuit](https://aka.ms/azurefreetrial) pour commencer.
- **L’autorisation de créer des ressources Azure**: Pour la plupart des exercices, vous devez disposer au minimum d’un accès **Contributeur** à l’abonnement ou au groupe de ressources cible. Certains chapitres peuvent également supposer que vous pouvez créer des groupes de ressources, des identités managées et des affectations RBAC.
- [**Un compte GitHub**](https://github.com): il vous sera utile pour créer un fork du dépôt, suivre vos propres modifications et utiliser GitHub Codespaces pour l’atelier.
- **Prérequis pour l’environnement d’exécution des modèles**: Certains modèles nécessitent des outils locaux tels que Node.js, Python, Java ou Docker. Exécutez le validateur de configuration avant de commencer afin de détecter les outils manquants suffisamment tôt.
- **Une connaissance élémentaire du terminal**: Vous n’avez pas besoin d’être expert, mais vous devez être à l’aise pour exécuter des commandes telles que `git clone`, `azd auth login`, et `azd up`.

> **Utilisation d’un abonnement d’entreprise?**
> Si votre environnement Azure est géré par un administrateur, vérifiez à l’avance que vous pouvez déployer des ressources dans l’abonnement ou le groupe de ressources que vous comptez utiliser. Si ce n’est pas le cas, demandez un abonnement bac à sable ou un accès Contributeur avant de commencer.

> **Vous débutez sur Azure?**
> Commencez avec votre propre essai Azure ou un abonnement avec paiement à l’utilisation sur https://aka.ms/azurefreetrial afin de pouvoir effectuer les exercices de bout en bout sans attendre l’approbation au niveau du locataire.

## 🗺️ Parcours du cours : navigation rapide par chapitre

Chaque chapitre possède un README dédié avec des objectifs d’apprentissage, des démarrages rapides et des exercices :

| Chapitre | Thème | Leçons | Durée | Difficulté |
|---------|-------|---------|----------|------------|
| **[Ch. 1 : Fondamentaux](docs/chapter-01-foundation/README.md)** | Premiers pas | [Notions de base d’AZD](docs/chapter-01-foundation/azd-basics.md) &#124; [Installation](docs/chapter-01-foundation/installation.md) &#124; [Premier projet](docs/chapter-01-foundation/first-project.md) | 30 à 45 min | ⭐ |
| **[Ch. 2 : Développement IA](docs/chapter-02-ai-development/README.md)** | Applications axées sur l’IA | [Intégration de Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [Agents d’IA](docs/chapter-02-ai-development/agents.md) &#124; [Déploiement de modèles](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Atelier](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1 à 2 h | ⭐⭐ |
| **[Ch. 3 : Configuration](docs/chapter-03-configuration/README.md)** | Authentification et sécurité | [Configuration](docs/chapter-03-configuration/configuration.md) &#124; [Authentification et sécurité](docs/chapter-03-configuration/authsecurity.md) | 45 à 60 min | ⭐⭐ |
| **[Ch. 4 : Infrastructure](docs/chapter-04-infrastructure/README.md)** | IaC et déploiement | [Guide de déploiement](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Approvisionnement](docs/chapter-04-infrastructure/provisioning.md) | 1 à 1,5 h | ⭐⭐⭐ |
| **[Ch. 5 : Multi-agents](docs/chapter-05-multi-agent/README.md)** | Solutions d’agents d’IA | [Scénario de vente au détail](examples/retail-scenario.md) &#124; [Modèles de coordination](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2 à 3 h | ⭐⭐⭐⭐ |
| **[Ch. 6 : Pré-déploiement](docs/chapter-06-pre-deployment/README.md)** | Planification et validation | [Vérifications préalables](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Planification de la capacité](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [Sélection des SKU](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [Application Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 h | ⭐⭐ |
| **[Ch. 7 : Dépannage](docs/chapter-07-troubleshooting/README.md)** | Déboguer et corriger | [Problèmes courants](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Débogage](docs/chapter-07-troubleshooting/debugging.md) &#124; [Problèmes liés à l’IA](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1 à 1,5 h | ⭐⭐ |
| **[Ch. 8 : Production](docs/chapter-08-production/README.md)** | Modèles d’entreprise | [Pratiques de production](docs/chapter-08-production/production-ai-practices.md) | 2 à 3 h | ⭐⭐⭐⭐ |
| **[🎓 Atelier](workshop/README.md)** | Travaux pratiques | [Introduction](workshop/docs/instructions/0-Introduction.md) &#124; [Sélection](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Validation](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Déconstruction](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Configuration](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Personnalisation](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Démantèlement](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Conclusion](workshop/docs/instructions/7-Wrap-up.md) | 3 à 4 h | ⭐⭐ |

**Durée totale du cours:** ~10 à 14 heures | **Progression des compétences:** Débutant → prêt pour la production

---

## 📚 Chapitres d’apprentissage

*Choisissez votre parcours d’apprentissage en fonction de votre expérience et de vos objectifs*

### 🚀 Chapitre 1 : Fondamentaux et démarrage rapide
**Prérequis**: Abonnement Azure, connaissances de base de la ligne de commande  
**Durée**: 30 à 45 minutes  
**Difficulté**: ⭐

#### Ce que vous apprendrez
- Comprendre les principes fondamentaux d’Azure Developer CLI
- Installer AZD sur votre plateforme
- Effectuer votre premier déploiement réussi

#### Ressources d’apprentissage
- **🎯 Commencez ici**: [Qu’est-ce qu’Azure Developer CLI ?](#-what-is-azure-developer-cli-azd)
- **📖 Théorie**: [Notions de base d’AZD](docs/chapter-01-foundation/azd-basics.md) — concepts et terminologie de base
- **⚙️ Configuration**: [Installation et configuration](docs/chapter-01-foundation/installation.md) — guides spécifiques à chaque plateforme
- **🛠️ Mise en pratique**: [Votre premier projet](docs/chapter-01-foundation/first-project.md) — tutoriel étape par étape
- **📋 Référence rapide**: [Aide-mémoire des commandes](resources/cheat-sheet.md)

#### Exercices pratiques
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 Résultat du chapitre**: Déployer avec succès une application web simple sur Azure à l’aide d’AZD

**✅ Validation de la réussite:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 Temps requis:** 30 à 45 minutes  
**📈 Niveau de compétence atteint:** Peut déployer des applications de base de manière autonome

---

### 🤖 Chapitre 2 : Développement axé sur l’IA (Recommandé aux développeurs en IA)
**Prérequis**: Chapitre 1 terminé  
**Durée**: 1 à 2 heures  
**Difficulté**: ⭐⭐

#### Ce que vous apprendrez
- Intégration de Microsoft Foundry avec AZD
- Déployer des applications basées sur l’IA
- Comprendre les configurations des services d’IA

#### Ressources d’apprentissage
- **🎯 Commencez ici**: [Intégration de Microsoft Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 Agents d’IA**: [Guide des agents d’IA](docs/chapter-02-ai-development/agents.md) — déployer des agents intelligents avec AZD
- **📖 Modèles**: [Déploiement de modèles d’IA](docs/chapter-02-ai-development/ai-model-deployment.md) — déployer et gérer des modèles d’IA
- **🛠️ Atelier**: [Atelier pratique sur l’IA](docs/chapter-02-ai-development/ai-workshop-lab.md) — rendre vos solutions d’IA compatibles avec AZD
- **🎥 Guide interactif**: [Supports de l’atelier](workshop/README.md) — apprentissage dans le navigateur avec MkDocs * Environnement DevContainer
- **📋 Modèles**: [Modèles Microsoft Foundry](#featured-microsoft-foundry-templates)
- **📝 Exemples**: [Exemples de déploiement AZD](examples/README.md)

#### Exercices pratiques
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Résultat du chapitre**: Déployer et configurer une application de chat basée sur l’IA avec des fonctionnalités RAG

**✅ Validation de la réussite:**
```bash
# After Chapter 2, you should be able to:
azd init --template azure-search-openai-demo .
azd up
# Test the AI chat interface
# Ask questions and get AI-powered responses with sources
# Verify search integration works
azd monitor  # Check Application Insights shows telemetry
azd down --force --purge
```

**📊 Temps requis:** 1 à 2 heures  
**📈 Niveau de compétence atteint:** Peut déployer des applications d’apprentissage basées sur l’IA et repérer les exigences supplémentaires pour les rendre prêtes pour la production
**💰 Maîtrise des coûts:** Comprendre $80-150/les coûts mensuels de développement, $300-3500/les coûts mensuels de production

#### 💰 Considérations relatives aux coûts des déploiements d’IA

**Environnement de développement (Estimé à $80-150/par mois):**
- Modèles Microsoft Foundry (Paiement à l’utilisation): $0-50/par mois (en fonction de l’utilisation des jetons)
- AI Search (Niveau de base): $75/par mois
- Container Apps (Consommation): $0-20/par mois
- Stockage (Standard): $1-5/par mois

**Environnement de production (Estimé à $300-3,500+/par mois):**
- Modèles Microsoft Foundry (PTU pour des performances constantes): $3,000+/par mois OU paiement à l’utilisation en cas de volume élevé
- AI Search (Niveau Standard): $250/par mois
- Container Apps (Dédié): $50-100/par mois
- Application Insights : $5-50/par mois
- Stockage (Premium): $10-50/par mois

**💡 Conseils pour optimiser les coûts:**
- Vérifiez le tarif d’inférence des modèles et les crédits associés à votre compte ; Azure OpenAI ne comprend pas de quota gratuit universel de 50 000 jetons par mois
- Exécutez `azd down` pour supprimer les ressources dont vous n’avez plus besoin, après avoir vérifié l’environnement sélectionné
- Commencez par la facturation à la consommation et passez au PTU uniquement pour la production
- Utilisez `azd provision --preview` pour examiner l’infrastructure prévue, puis estimez le coût des ressources obtenues avec le Calculateur de prix Azure
- Activez la mise à l’échelle automatique : ne payez que l’utilisation réelle

**Suivi des coûts:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Chapitre 3 : Configuration et authentification
**Prérequis**: Chapitre 1 terminé  
**Durée**: 45 à 60 minutes  
**Complexité**: ⭐⭐

#### Ce que vous apprendrez
- Configuration et gestion de l’environnement
- Bonnes pratiques d’authentification et de sécurité
- Nommage et organisation des ressources

#### Ressources pédagogiques
- **📖 Configuration**: [Guide de configuration](docs/chapter-03-configuration/configuration.md) - Configuration de l’environnement
- **🔐 Sécurité**: [Méthodes d’authentification et identité managée](docs/chapter-03-configuration/authsecurity.md) - Méthodes d’authentification
- **📝 Exemples**: [Exemple d’application de base de données](examples/database-app/README.md) - Exemples AZD de bases de données

#### Exercices pratiques
- Configurer plusieurs environnements (dev, staging, prod)
- Configurer l’authentification par identité managée
- Mettre en œuvre des configurations propres à chaque environnement

**💡 Résultat du chapitre**: Gérer plusieurs environnements avec une authentification et une sécurité appropriées

---

### 🏗️ Chapitre 4 : Infrastructure as Code et déploiement
**Prérequis**: Chapitres 1 à 3 terminés  
**Durée**: 1 à 1,5 heure  
**Complexité**: ⭐⭐⭐

#### Ce que vous apprendrez
- Modèles de déploiement avancés
- Infrastructure as Code avec Bicep
- Stratégies de provisionnement des ressources

#### Ressources pédagogiques
- **📖 Déploiement**: [Guide de déploiement](docs/chapter-04-infrastructure/deployment-guide.md) - Flux de travail complets
- **🏗️ Provisionnement**: [Provisionnement des ressources](docs/chapter-04-infrastructure/provisioning.md) - Gestion des ressources Azure
- **📝 Exemples**: [Exemple d’application conteneurisée](../../examples/container-app) - Déploiements conteneurisés

#### Exercices pratiques
- Créer des modèles Bicep personnalisés
- Déployer des applications multiservices
- Mettre en œuvre des stratégies de déploiement blue-green

**💡 Résultat du chapitre**: Déployer des applications multiservices complexes à l’aide de modèles d’infrastructure personnalisés

---

### 🎯 Chapitre 5 : Solutions d’IA multi-agents (Avancé)
**Prérequis**: Chapitres 1 et 2 terminés  
**Durée**: 2 à 3 heures  
**Complexité**: ⭐⭐⭐⭐

#### Ce que vous apprendrez
- Modèles d’architecture multi-agents
- Orchestration et coordination des agents
- Déploiements d’IA prêts pour la production

#### Ressources pédagogiques
- **🤖 Conception à la une**: [Solution multi-agents pour le commerce de détail](examples/retail-scenario.md) - Schéma d’architecture, et non application complète
- **🛠️ Modèles ARM**: [Ensemble de modèles ARM](../../examples/retail-multiagent-arm-template) - Structure d’infrastructure ; vérifiez les prérequis et les composants d’application manquants
- **📖 Architecture**: [Modèles de coordination multi-agents](docs/chapter-06-pre-deployment/coordination-patterns.md) - Modèles

#### Exercices pratiques
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Résultat du chapitre**: Comprendre la conception multi-agents et cerner les travaux d’implémentation, de validation et d’exploitation nécessaires au-delà d’une structure d’infrastructure

---

### 🔍 Chapitre 6 : Validation et planification avant déploiement
**Prérequis**: Chapitre 4 terminé  
**Durée**: 1 heure  
**Complexité**: ⭐⭐

#### Ce que vous apprendrez
- Planification de la capacité et validation des ressources
- Stratégies de sélection des SKU
- Vérifications préalables et automatisation

#### Ressources pédagogiques
- **📊 Planification**: [Planification de la capacité](docs/chapter-06-pre-deployment/capacity-planning.md) - Validation des ressources
- **💰 Sélection**: [Sélection des SKU](docs/chapter-06-pre-deployment/sku-selection.md) - Choix économiques
- **✅ Validation**: [Vérifications préalables](docs/chapter-06-pre-deployment/preflight-checks.md) - Scripts automatisés

#### Exercices pratiques
- Exécuter des scripts de validation de la capacité
- Optimiser le choix des SKU en fonction des coûts
- Mettre en œuvre des vérifications automatisées avant déploiement

**💡 Résultat du chapitre**: Valider et optimiser les déploiements avant leur exécution

---

### 🚨 Chapitre 7 : Dépannage et débogage
**Prérequis**: Un chapitre sur le déploiement terminé  
**Durée**: 1 à 1,5 heure  
**Complexité**: ⭐⭐

#### Ce que vous apprendrez
- Méthodes de débogage systématiques
- Problèmes courants et solutions
- Dépannage spécifique à l’IA

#### Ressources pédagogiques
- **🔧 Problèmes courants**: [Problèmes courants](docs/chapter-07-troubleshooting/common-issues.md) - FAQ et solutions
- **🕵️ Débogage**: [Guide de débogage](docs/chapter-07-troubleshooting/debugging.md) - Stratégies étape par étape
- **🤖 Problèmes liés à l’IA**: [Dépannage spécifique à l’IA](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Problèmes liés aux services d’IA

#### Exercices pratiques
- Diagnostiquer les échecs de déploiement
- Résoudre les problèmes d’authentification
- Déboguer la connectivité des services d’IA

**💡 Résultat du chapitre**: Diagnostiquer et résoudre de manière autonome les problèmes de déploiement courants

---

### 🏢 Chapitre 8 : Modèles pour la production et les entreprises
**Prérequis**: Chapitres 1 à 4 terminés  
**Durée**: 2 à 3 heures  
**Complexité**: ⭐⭐⭐⭐

#### Ce que vous apprendrez
- Stratégies de déploiement en production
- Modèles de sécurité d’entreprise
- Surveillance et optimisation des coûts

#### Ressources pédagogiques
- **🏭 Production**: [Bonnes pratiques pour l’IA en production](docs/chapter-08-production/production-ai-practices.md) - Modèles d’entreprise
- **📝 Exemples**: [Exemple de microservices](../../examples/microservices) - Architectures complexes
- **📊 Surveillance**: [Intégration d’Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - Surveillance

#### Exercices pratiques
- Mettre en œuvre des modèles de sécurité d’entreprise
- Configurer une surveillance complète
- Déployer en production avec une gouvernance appropriée

**💡 Résultat du chapitre**: Déployer des applications prêtes pour l’entreprise, dotées de toutes les fonctionnalités de production

---

## 🎓 Présentation de l’atelier : une expérience d’apprentissage pratique

> **⚠️ ÉTAT DE L’ATELIER : développement en cours**  
> Le contenu de l’atelier est en cours d’élaboration et d’amélioration. Les modules principaux sont fonctionnels, mais certaines sections avancées sont incomplètes. Nous travaillons activement à terminer l’ensemble du contenu. [Suivre la progression →](workshop/README.md)

### Supports interactifs de l’atelier
**Une expérience d’apprentissage pratique complète avec des outils accessibles depuis le navigateur et des exercices guidés**

Nos supports d’atelier proposent une expérience d’apprentissage structurée et interactive qui complète le programme organisé par chapitres ci-dessus. L’atelier est conçu pour l’apprentissage autonome comme pour les sessions animées par un formateur.

#### 🛠️ Fonctionnalités de l’atelier
- **Interface accessible depuis le navigateur**: Atelier complet propulsé par MkDocs, avec des fonctions de recherche, de copie et de thèmes
- **Intégration à GitHub Codespaces**: Configuration de l’environnement de développement en un clic
- **Parcours d’apprentissage structuré**: Exercices guidés en 8 modules (3 à 4 heures au total)
- **Méthodologie progressive**: Introduction → Sélection → Validation → Déconstruction → Configuration → Personnalisation → Suppression → Conclusion
- **Environnement DevContainer interactif**: Outils et dépendances préconfigurés

#### 📚 Structure des modules de l’atelier
L’atelier suit une **méthodologie progressive en 8 modules** qui vous mène de la découverte à la maîtrise du déploiement :

| Module | Sujet | Activité | Durée |
|--------|-------|----------------|----------|
| **0. Introduction** | Présentation de l’atelier | Comprendre les objectifs d’apprentissage, les prérequis et la structure de l’atelier | 15 min |
| **1. Sélection** | Découverte de modèles | Explorer les modèles AZD et sélectionner le modèle d’IA adapté à votre situation | 20 min |
| **2. Validation** | Déployer et vérifier | Déployer le modèle avec `azd up` et vérifier le bon fonctionnement de l’infrastructure | 30 min |
| **3. Déconstruction** | Comprendre la structure | Utiliser GitHub Copilot pour explorer l’architecture du modèle, les fichiers Bicep et l’organisation du code | 30 min |
| **4. Configuration** | Analyse approfondie d’azure.yaml | Maîtriser `azure.yaml` la configuration, les hooks du cycle de vie et les variables d’environnement | 30 min |
| **5. Personnalisation** | Adaptez-le à vos besoins | Activer AI Search, le traçage et l’évaluation, puis adapter le tout à votre situation | 45 min |
| **6. Suppression** | Nettoyage | Déprovisionner les ressources en toute sécurité avec `azd down --purge` | 15 min |
| **7. Conclusion** | Étapes suivantes | Passer en revue les réalisations et les concepts clés, et poursuivre votre parcours d’apprentissage | 15 min |

**Déroulement de l’atelier:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Commencer l’atelier
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Objectifs d’apprentissage de l’atelier
À la fin de l’atelier, les participants pourront :
- **Déployer des applications d’IA en production**: Utiliser AZD avec les services Microsoft Foundry
- **Maîtriser les architectures multi-agents**: Mettre en œuvre des solutions coordonnées d’agents d’IA
- **Mettre en œuvre les bonnes pratiques de sécurité**: Configurer l’authentification et le contrôle d’accès
- **Optimiser pour la montée en charge**: Concevoir des déploiements économiques et performants
- **Résoudre les problèmes de déploiement**: Résoudre les problèmes courants de manière autonome

#### 📖 Ressources de l’atelier
- **🎥 Guide interactif**: [Supports de l’atelier](workshop/README.md) - Environnement d’apprentissage accessible depuis le navigateur
- **📋 Instructions module par module**:
  - [0. Introduction](workshop/docs/instructions/0-Introduction.md) - Présentation et objectifs de l’atelier
  - [1. Sélection](workshop/docs/instructions/1-Select-AI-Template.md) - Trouver et sélectionner des modèles d’IA
  - [2. Validation](workshop/docs/instructions/2-Validate-AI-Template.md) - Déployer et vérifier les modèles
  - [3. Déconstruction](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Explorer l’architecture des modèles
  - [4. Configuration](workshop/docs/instructions/4-Configure-AI-Template.md) - Maîtriser azure.yaml
  - [5. Personnalisation](workshop/docs/instructions/5-Customize-AI-Template.md) - Adapter le tout à votre situation
  - [6. Suppression](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Nettoyer les ressources
  - [7. Conclusion](workshop/docs/instructions/7-Wrap-up.md) - Bilan et prochaines étapes
- **🛠️ Atelier pratique sur l’IA**: [Atelier pratique sur l’IA](docs/chapter-02-ai-development/ai-workshop-lab.md) - Exercices axés sur l’IA
- **💡 Démarrage rapide**: [Guide de configuration de l’atelier](workshop/README.md#browser-based-guide) - Configuration de l’environnement

**Idéal pour**: La formation en entreprise, les cours universitaires, l’apprentissage autonome et les camps intensifs pour développeurs.

---

## 📖 Analyse approfondie : capacités d’AZD

Au-delà des notions de base, AZD offre des fonctionnalités puissantes pour les déploiements en production :

- **Déploiements basés sur des modèles** - Utiliser des modèles prédéfinis pour les modèles d’application courants
- **Infrastructure as Code** - Gérer les ressources Azure avec Bicep ou Terraform  
- **Flux de travail intégrés** - Approvisionner, déployer et surveiller les applications en toute simplicité
- **Conçu pour les développeurs** - Optimisé pour la productivité et l’expérience des développeurs

### **AZD + Microsoft Foundry : idéal pour les déploiements d’IA**

**Pourquoi choisir AZD pour les solutions d’IA?** AZD répond aux principaux défis auxquels sont confrontés les développeurs d’IA :

- **Modèles prêts pour l’IA** - Modèles préconfigurés pour les modèles Microsoft Foundry, Azure AI Services et les charges de travail ML
- **Déploiements d’IA sécurisés** - Modèles de sécurité intégrés pour les services d’IA, les clés d’API et les points de terminaison des modèles  
- **Modèles d’IA pour la production** - Bonnes pratiques pour des déploiements d’applications d’IA évolutifs et économiques
- **Flux de travail d’IA de bout en bout** - Du développement du modèle au déploiement en production, avec une surveillance appropriée
- **Optimisation des coûts** - Allocation intelligente des ressources et stratégies de mise à l’échelle pour les charges de travail d’IA
- **Intégration à Microsoft Foundry** - Connexion fluide au catalogue de modèles et aux points de terminaison Microsoft Foundry

---

## 🎯 Bibliothèque de modèles et d’exemples

### À la une : modèles Microsoft Foundry
**Commencez ici si vous déployez des applications d’IA!**

> **Remarque:** Ces modèles illustrent différentes approches de l’IA. Certains proviennent d’Azure Samples, d’autres sont des implémentations locales.

| Modèle | Chapitre | Complexité | Services | Type |
|----------|---------|------------|----------|------|
| [**Premiers pas avec le clavardage IA**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Chapitre 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Externe |
| [**Premiers pas avec les agents d’IA**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Chapitre 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Externe |
| [**Démo Azure Search + OpenAI**](https://github.com/Azure-Samples/azure-search-openai-demo) | Chapitre 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (par défaut) + Storage | Externe |
| [**Démarrage rapide de l’application de clavardage OpenAI**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Chapitre 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Externe |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Chapitre 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Externe |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Chapitre 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Externe |
| [**Solution multi-agents pour le commerce de détail**](examples/retail-scenario.md) | Chapitre 5 | ⭐⭐⭐⭐ | Architecture proposée et structure d’infrastructure ; implémentation de l’application nécessaire | **Schéma local** |

### À la une : parcours d’apprentissage complets
**Modèles d’apprentissage associés aux chapitres ; vérifiez l’état de chaque projet en amont**

Les `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, et `contoso-chat` dépôts ont été **archivés**
lors de la vérification du 10 décembre 2026. Les liens ci-dessous sont des références historiques,
et non des recommandations de déploiement maintenues. Utilisez les
[applications locales](examples/README.md) ou un modèle actif dont vous avez vérifié les prérequis
. Aucun modèle externe présenté ici n’est certifié prêt pour la production.

| Modèle | Chapitre d’apprentissage | Complexité | Principaux apprentissages |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Chapitre 2 | ⭐ | Modèles de déploiement d’IA de base |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Chapitre 2 | ⭐⭐ | Implémentation de RAG avec Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Chapitre 2 | ⭐⭐ | Chat basé sur des agents et tests d’évaluation spécifiques à l’exemple |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Chapitre 5 | ⭐⭐⭐ | Framework d’agents et appels de fonctions |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Chapitre 8 | ⭐⭐⭐ | Orchestration d’IA d’entreprise |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Chapitre 5 | ⭐⭐⭐⭐ | Architecture multi-agents avec des agents Client et Inventaire |

### Types d’apprentissage par l’exemple

> **📌 Exemples locaux ou externes:**  
> **Exemples locaux** (dans ce dépôt) = Consultez le fichier README de l’exemple pour connaître son état d’implémentation et ses prérequis
> **Exemples externes** (Exemples Azure) = Clonez les dépôts associés

#### Exemples locaux (Prêts à l’emploi)
- [**Solution multi-agents pour le commerce de détail**](examples/retail-scenario.md) - Plan d’architecture avec un modèle de base d’infrastructure ARM
  - Rôles proposés pour les agents Client et Inventaire
  - La surveillance, l’évaluation et le code de l’application doivent être implémentés et vérifiés
  - Le provisionnement des ressources ne suffit pas à produire une application de vente au détail fonctionnelle

#### Exemples locaux - Applications conteneurisées (Chapitres 2 à 5)
**Exemples complets de déploiement de conteneurs dans ce dépôt:**
- [**Exemples Container Apps**](examples/container-app/README.md) - Guide complet des déploiements conteneurisés
  - [API Flask simple](../../examples/container-app/simple-flask-api) - API REST de base avec mise à l’échelle jusqu’à zéro
  - [Architecture de microservices](../../examples/container-app/microservices) - Exemple pédagogique à deux services ; des mesures supplémentaires sont nécessaires pour la production
  - Modèles de déploiement de démarrage rapide, de production et avancés
  - Conseils en matière de surveillance, de sécurité et d’optimisation des coûts

#### Exemples externes - Applications simples (Chapitres 1 à 2)
**Références historiques et exemple actif de conteneur (vérifiez l’état avant utilisation):**
- [Application Web simple - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Modèles de déploiement de base
- [Site Web statique - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Déploiement de contenu statique
- [Container App - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - Déploiement d’API REST

#### Exemples externes - Intégration de bases de données (Chapitres 3 à 4)  
- [Application de base de données - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Modèles de connectivité aux bases de données
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Flux de travail de données sans serveur

#### Exemples externes - Modèles avancés (Chapitres 4 à 8)
- [Microservices Java](https://github.com/Azure-Samples/java-microservices-aca-lab) - Architectures multi-services
- [Tâches Container Apps](https://github.com/Azure-Samples/container-apps-jobs) - Traitement en arrière-plan  
- [Pipeline ML d’entreprise](https://github.com/Azure/mlops-v2) - Modèles de référence MLOps ; ne constitue pas un modèle AZD prêt à l’emploi

### Collections de modèles externes
- [**Galerie officielle de modèles AZD**](https://azure.github.io/awesome-azd/) - Collection sélectionnée de modèles officiels et communautaires
- [**Modèles Azure Developer CLI**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Documentation des modèles Microsoft Learn
- [**Répertoire d’exemples**](examples/README.md) - Exemples pédagogiques locaux avec explications détaillées

---

## 📚 Ressources et références pédagogiques

### Références rapides
- [**Aide-mémoire des commandes**](resources/cheat-sheet.md) - Commandes azd essentielles organisées par chapitre
- [**Glossaire**](resources/glossary.md) - Terminologie Azure et azd  
- [**FAQ**](resources/faq.md) - Questions fréquentes organisées par chapitre d’apprentissage
- [**Guide d’étude**](resources/study-guide.md) - Exercices pratiques complets

### Ateliers pratiques
- [**Atelier pratique sur l’IA**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Rendez vos solutions d’IA déployables avec AZD (2 à 3 heures)
- [**Atelier interactif**](workshop/README.md) - Exercices guidés en 8 modules avec MkDocs et GitHub Codespaces
  - Suit le parcours : Introduction → Sélection → Validation → Déconstruction → Configuration → Personnalisation → Démantèlement → Conclusion

### Ressources pédagogiques externes
- [Documentation Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Centre d’architecture Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Calculateur de prix Azure](https://azure.microsoft.com/pricing/calculator/)
- [État d’Azure](https://status.azure.com/)

### Compétences d’agent IA pour votre éditeur
- [**Compétences Microsoft Azure sur skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 compétences d’agent ouvertes pour Azure AI, Foundry, le déploiement, les diagnostics, l’optimisation des coûts et bien plus encore. Installez-les dans GitHub Copilot, Cursor, Claude Code ou tout agent compatible :
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Guide de dépannage rapide

**Problèmes fréquents chez les débutants et solutions immédiates:**

<details>
<summary><strong>❌ « azd: command not found »</strong></summary>

```bash
# Install AZD first
# Windows (PowerShell):
winget install microsoft.azd

# macOS:
brew tap azure/azd && brew install azd

# Linux:
curl -fsSL https://aka.ms/install-azd.sh | bash

# Verify installation
azd version
```
</details>

<details>
<summary><strong>❌ « No subscription found » ou « Subscription not set »</strong></summary>

```bash
# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id-or-name>"

# Set for AZD environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# Verify
az account show
```
</details>

<details>
<summary><strong>❌ « InsufficientQuota » ou « Quota exceeded »</strong></summary>

```bash
# Try different Azure region
azd env set AZURE_LOCATION "westus2"
azd up

# Or use smaller SKUs in development
# Edit infra/main.parameters.json:
{
  "sku": "B1"  // Instead of "P1V2"
}
```
</details>

<details>
<summary><strong>❌ « azd up » échoue en cours d’exécution</strong></summary>

```bash
# Option 1: Inspect the error and retry after correcting its cause
azd show
azd up --debug

# Option 2: Just fix infrastructure
azd provision

# Option 3: Check detailed status
azd show

# Option 4: Check logs in Azure Monitor
azd monitor --logs
```
</details>

<details>
<summary><strong>❌ « Authentication failed » ou « Token expired »</strong></summary>

```bash
# Re-authenticate for AZD
azd auth logout
azd auth login

# Optional: refresh Azure CLI too if you are running az commands
az logout
az login

# Verify authentication
az account show
```
</details>

<details>
<summary><strong>❌ « Resource already exists » ou conflits de noms</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ Le déploiement du modèle prend trop de temps</strong></summary>

**Délais d’attente normaux:**
- Application Web simple : 5 à 10 minutes
- Application avec base de données : 10 à 15 minutes
- Applications d’IA : 15 à 25 minutes (Le provisionnement d’OpenAI est lent)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ « Permission denied » ou « Forbidden »</strong></summary>

```bash
# Check your Azure role
az role assignment list --assignee $(az account show --query user.name -o tsv)

# You need at least "Contributor" role
# Ask your Azure admin to grant:
# - Contributor (for resources)
# - User Access Administrator (for role assignments)
```
</details>

<details>
<summary><strong>❌ Impossible de trouver l’URL de l’application déployée</strong></summary>

```bash
# Show all service endpoints
azd show

# Or open Azure Portal
azd monitor

# Check specific service
azd env get-values
# Look for *_URL variables
```
</details>

### 📚 Ressources complètes de dépannage

- **Guide des problèmes fréquents:** [Solutions détaillées](docs/chapter-07-troubleshooting/common-issues.md)
- **Problèmes spécifiques à l’IA:** [Dépannage de l’IA](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Guide de débogage:** [Débogage étape par étape](docs/chapter-07-troubleshooting/debugging.md)
- **Obtenir de l’aide:** [Discord Azure](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Fin du cours et certification

### Suivi de la progression
Suivez votre progression d’apprentissage à chaque chapitre :

- [ ] **Chapitre 1**: Fondamentaux et démarrage rapide ✅
- [ ] **Chapitre 2**: Développement axé sur l’IA ✅  
- [ ] **Chapitre 3**: Configuration et authentification ✅
- [ ] **Chapitre 4**: Infrastructure en tant que code et déploiement ✅
- [ ] **Chapitre 5**: Solutions d’IA multi-agents ✅
- [ ] **Chapitre 6**: Validation et planification préalables au déploiement ✅
- [ ] **Chapitre 7**: Dépannage et débogage ✅
- [ ] **Chapitre 8**: Modèles de production et d’entreprise ✅

### Vérification des acquis
Après chaque chapitre, vérifiez vos connaissances en :
1. **Exercice pratique**: Effectuant le déploiement pratique du chapitre
2. **Vérification des connaissances**: Consultant la section FAQ de votre chapitre
3. **Discussion communautaire**: Partageant votre expérience sur Azure Discord
4. **Chapitre suivant**: Passant au niveau de complexité suivant

### Avantages liés à la fin du cours
Après avoir terminé tous les chapitres, vous aurez :
- **Expérience en production**: Déployé de véritables applications d’IA sur Azure
- **Compétences professionnelles**: Capacités de déploiement prêtes pour l’entreprise  
- **Reconnaissance communautaire**: Statut de membre actif de la communauté des développeurs Azure
- **Évolution de carrière**: Expertise recherchée en déploiement AZD et IA

---

## 🤝 Communauté et assistance

### Obtenir de l’aide et du support
- **Problèmes techniques**: [Signaler des bogues et demander des fonctionnalités](https://github.com/microsoft/azd-for-beginners/issues)
- **Questions sur l’apprentissage**: [Communauté Microsoft Azure sur Discord](https://discord.gg/microsoft-azure) et [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Aide spécifique à l’IA**: Rejoignez le [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Documentation**: [Documentation officielle d’Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Informations de la communauté sur Microsoft Foundry Discord

**Sujets abordés par la communauté:**
- Déploiements multiservices, gestion des informations d’identification et préparation à la production
- Modèles spécifiques à l’IA, guides de dépannage et bonnes pratiques

**Rejoignez notre communauté pour:**
- Partager vos expériences AZD + IA et obtenir de l’aide
- Accéder aux aperçus anticipés de nouveaux modèles d’IA
- Contribuer aux bonnes pratiques de déploiement de l’IA
- Influencer le développement futur des fonctionnalités IA + AZD

### Contribuer au cours
Nous accueillons les contributions! Veuillez consulter notre [Guide de contribution](CONTRIBUTING.md) pour en savoir plus sur :
- **Améliorations du contenu**: Améliorer les chapitres et exemples existants
- **Nouveaux exemples**: Ajouter des scénarios et des modèles issus du monde réel  
- **Traduction**: Contribuer au maintien de la prise en charge multilingue
- **Rapports de bogues**: Améliorer la précision et la clarté
- **Normes communautaires**: Respecter nos règles communautaires inclusives

---

## 📄 Informations sur le cours

### Licence
Ce projet est sous licence MIT. Consultez le fichier [LICENSE](../../LICENSE) pour plus de détails.

### Ressources pédagogiques Microsoft associées

Notre équipe produit d’autres cours de formation complets :

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j pour débutants](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js pour débutants](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain pour débutants](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agents
[![AZD pour débutants](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA Edge pour débutants](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP pour débutants](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agents IA pour débutants](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Série sur l’IA générative
[![IA générative pour débutants](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA générative (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![IA générative (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![IA générative (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Apprentissage fondamental
[![ML pour débutants](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Science des données pour débutants](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![IA pour débutants](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cybersécurité pour débutants](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Développement Web pour débutants](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT pour débutants](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Développement XR pour débutants](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Série Copilot
[![Copilot pour la programmation en binôme avec l’IA](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot pour C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Aventure Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Navigation du cours

**🚀 Prêt à commencer à apprendre?**

**Débutants**: Commencez par [Chapitre 1 : Fondamentaux et démarrage rapide](#-chapter-1-foundation--quick-start)  
**Développeurs IA**: Passez à [Chapitre 2 : Développement axé sur l’IA](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Développeurs expérimentés**: Commencez par [Chapitre 3 : Configuration et authentification](#️-chapter-3-configuration--authentication)

**Prochaines étapes**: [Commencez le chapitre 1 – Les bases d’AZD](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->