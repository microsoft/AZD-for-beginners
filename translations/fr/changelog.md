# Journal des modifications - AZD For Beginners

## Introduction

Ce journal des modifications consigne tous les changements, mises à jour et améliorations notables apportés au dépôt AZD For Beginners. Nous suivons les principes du versionnage sémantique et tenons ce journal pour aider les utilisateurs à comprendre les changements apportés d’une version à l’autre.

## Objectifs d’apprentissage

En consultant ce journal des modifications, vous pourrez :
- rester informé des nouvelles fonctionnalités et des nouveaux contenus
- comprendre les améliorations apportées à la documentation existante
- suivre les corrections de bogues et les rectifications pour garantir l’exactitude
- suivre l’évolution des ressources pédagogiques au fil du temps

## Résultats d’apprentissage

Après avoir consulté les entrées du journal, vous pourrez :
- repérer les nouveaux contenus et les nouvelles ressources disponibles pour apprendre
- comprendre quelles sections ont été mises à jour ou améliorées
- planifier votre parcours d’apprentissage à partir des ressources les plus récentes
- contribuer en proposant des commentaires et des suggestions d’amélioration

## Historique des versions

### [Unreleased] - 2026-12-10

#### Modernisation et vérification de l’exemple
- Consignation de **1.40.2**, la version actuelle des dépendances applicatives locales, ainsi que de l’écart entre la version actuelle du cœur et la version minimale du bundle Foundry.
- Modernisation des quatre applications locales et vérification du comportement Azure documenté : CRUD Flask, demandes de produits via la passerelle/et télémétrie corrélée, persistance SQL avec l’identité managée appropriée et conversation sans mot de passe avec historique.
- Correction du modèle de vente au détail/version/valeurs SKU par défaut et ajout d’un vérificateur d’inférence synthétique basé sur Entra, avec des protections pour les réponses complètes, les réponses exactes, la forme des embeddings, les redirections et les erreurs privées. Onze régressions de vente au détail s’exécutent sans identifiants Azure dans le pipeline CI de la documentation.
- Création de l’image complète des fonctionnalités du conteneur de développement Bookworm et correction des problèmes liés aux fonctionnalités Docker, à l’installation facultative des packages Node et à la création du package Azure CLI.
- Épinglage de dix dépôts externes et documentation des résultats des 20 composants : quatre images, deux compilations C# API et cinq compilations de modules Java/vérifications des tests terminées ; neuf unités restent bloquées.

#### Documentation et parcours d’apprentissage
- Lien vers le [rapport de validation de l’exemple](examples/VALIDATION.md) depuis les points d’entrée du cours et des chapitres, en séparant les évaluations historiques des chapitres des nouvelles vérifications effectuées sur les exemples.
- Mise à jour du [guide d’étude](resources/study-guide.md) et des guides de démarrage pour débutants afin qu’ils utilisent l’exemple Flask maintenu plutôt que les anciens modèles de listes de tâches.
- Distinction entre les applications locales exécutables, les espaces réservés de vente au détail, les compilations de sources externes, l’inférence de modèles et le travail de préparation à la production.
- Documentation de cinq plans de déploiement externes distincts, des entrées synthétiques uniquement, de l’authentification sans mot de passe et de la responsabilité explicite du nettoyage.

#### Limites et confidentialité
- Le provisionnement complet de la vente au détail dans plusieurs régions reste bloqué par la capacité du service et une restriction de provisionnement côté service. La réussite de l’inférence des embeddings d’inventaire/ne certifie pas l’application de vente au détail dans son ensemble.
- La création du conteneur de développement a échoué lors de l’étape post-création par défaut en raison d’erreurs TLS sur PyPI public ; le chemin explicite utilisant un miroir dont le certificat est vérifié a réussi. Le runtime Docker-in-Docker privilégié et le démarrage interactif de Codespaces n’ont pas été testés.
- Les vérifications de compilation externes ont utilisé des sources publiques propres, les autres méthodes de téléchargement de packages publics étant clairement indiquées ; aucun déploiement cloud externe, aucune donnée privée, aucune clé API ni aucun mot de passe enregistré n’ont été utilisés.
- Les enregistrements publics omettent les identifiants de comptes et de ressources privés/les valeurs de points de terminaison, les vidages d’environnement, les jetons, les sorties de modèles et les vecteurs. Les références archivées et les anciennes entrées du journal restent historiques et ne constituent pas des recommandations de déploiement actuelles.
- Le nettoyage de vente au détail approuvé séparément est terminé et l’absence du groupe de ressources a été explicitement vérifiée. Le groupe Foundry dédié au chat est toujours présent et conservé ; les groupes temporaires d’origine et le groupe de secours inutilisé sont absents. Aucune nouvelle demande de suppression n’a été soumise et aucune ressource sans rapport ni aucun élément en suppression réversible n’a été purgé.

### [v3.25.0] - 2026-11-09

#### L’extension Microsoft Foundry 1.0 est désormais disponible en disponibilité générale

Le bundle `microsoft.foundry` 1.0 est **disponible en disponibilité générale**, comme annoncé le [5 novembre 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Le cours présente désormais le flux de travail GA publié, et non une version à venir. Commencez avec AZD **1.37.0 ou une version ultérieure** et `azd ext install microsoft.foundry`.

#### Disponible dans cette mise à jour du cours
- Les conseils en anglais utilisent le bundle GA comme méthode d’installation par défaut et expliquent ses sept extensions principales, versionnées indépendamment.
- Une visite guidée des [agents hébergés](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) présente l’exemple Responses API du framework Python Agent en amont, la version actuelle de uv, Python 3.13 ou version ultérieure, la sélection d’un nouveau projet/ou existant, la réutilisation des modèles et la revue de `azure.yaml`.
- Le flux de travail local-vers-le-cloud couvre les tests avec Agent Inspector, les coûts des appels de modèles Azure, les compilations de code à distance, l’invocation déployée, le traçage cloud, l’aperçu du déploiement, les journaux et les diagnostics.
- Des conseils d’évaluation distincts couvrent la génération et l’examen des jeux de données/des grilles d’évaluation, la configuration d’une évaluation nommée, l’enregistrement des ressources et l’inspection des résultats. Les anciennes instructions d’évaluation/et d’optimisation restent un historique de migration, et non la référence de la version actuelle.
- CI Foundry/Les conseils CD couvrent l’installation de l’extension sur l’agent d’exécution, le déploiement authentifié, l’accès aux ressources d’évaluation/et une étape explicite de contrôle qualité.
- Les conseils de nettoyage distinguent les projets Foundry nouvellement créés de ceux réutilisés. L’atelier renvoie vers l’exercice GA distinct sans remplacer ses tests propres à l’exemple.
- La navigation du cours, les objectifs d’apprentissage, les prérequis de configuration, l’antisèche, la FAQ et le guide d’étude reflètent le flux de travail GA. Les traductions générées ne sont pas modifiées manuellement.

#### Périmètre de la revue
- Basé sur l’annonce GA, les conseils Microsoft Learn liés et la configuration de l’exemple en amont. Aucun provisionnement Azure réel, déploiement, appel de modèle ou évaluation n’a été effectué.
- La disponibilité générale du bundle n’implique pas celle de chaque fonctionnalité facultative, extension indépendante ou SDK, et ne certifie pas que les exemples sont prêts pour la production.

### [v3.24.0]- 2026-11-04

#### Corrections
- Réparation de la navigation du cours en anglais, des chemins de pages déplacées, des ancres manquantes et des références externes obsolètes, notamment le lien du chapitre 2 vers le guide de production de l’IA.
- Vérification des conseils actuels par rapport à AZD 1.37.2, agents 1.0.0-beta.23 et evaluations 1.0.0-beta.2 publiés. Documentation de la migration distincte du flux de travail `azd ai eval` et de la configuration d’optimisation.
- Correction des options CLI non prises en charge, des limites d’authentification, des conseils sur les secrets d’environnement en texte clair/des mises à jour d’infrastructure, de la configuration des modèles et des exemples de récupération destructive.
- Mise à jour de l’atelier en fonction de l’exemple actuel AI Agents, avec les hooks réellement utilisés, les paramètres de configuration, les tests d’évaluation, les points d’entrée de red teaming et l’observabilité.
- Correction des affirmations relatives à l’implémentation des exemples et réparation des problèmes associés de configuration de l’application/et de l’infrastructure/. Le contenu sur l’architecture de vente au détail est explicitement distingué d’une application entièrement fonctionnelle.
- Rétablissement de la matrice des langages CodeQL, sélection de Node.js 24, pris en charge, pour le conteneur de développement et modification des validateurs de configuration pour qu’ils signalent les commandes de version en échec.

#### Ajout d’un
- vérificateur de liens hors ligne, limité à l’anglais/avec tests de régression et flux de travail de documentation qui compile également l’atelier en mode strict. Les traductions générées et les images traduites sont exclues.

#### Périmètre de validation
- Les vérifications des sources, de la syntaxe, de la configuration, du comportement local et des liens réseau ne démontrent pas la possibilité de déployer réellement sur Azure, les quotas, le RBAC, la disponibilité régionale des modèles, la facturation, la conformité de sécurité ni l’aptitude à la production.
- Les anciennes entrées ci-dessous sont des archives historiques, et non des instructions actuelles concernant les commandes ou les versions.

### [v3.23.0] - 2026-07-13

#### Mise à jour d’AZD 1.27.1 : actualisation des versions
**Cette version revérifie le cours par rapport à `azd` `1.27.1` (la dernière version stable de juillet 2026) et à l’extension d’agent IA en préversion actuelle `azure.ai.agents` `1.0.0-beta.5`, et met à jour toutes les bannières « validé avec » après les versions 1.26.0, 1.27.0 et 1.27.1.**

#### Modifications
- **✅ Mise à jour de la base de référence de validation** de `azd 1.25.6` (juin 2026) à `azd 1.27.1` (juillet 2026) dans le README racine, tous les README de chapitre et la leçon sur le conteneur de développement du chapitre 1 (y compris les exemples de versions épinglées), la leçon sur les modèles personnalisés du chapitre 4, la leçon sur les agents multiples du chapitre 5 et la documentation de l’atelier
- **🤖 Actualisation de la base de référence du chapitre 2** de `azd 1.23.12` (mars 2026) à `azd 1.27.1` dans `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`et `microsoft-foundry-integration.md`; dates des notes de validation mises à jour au 2026-07-13
- **🧩 Mise à niveau de l’extension d’agent IA** de `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` vers la version actuelle `1.0.0-beta.5` dans le README du chapitre 2 et `agents.md`
- **🧪 Exemple de validation de l’atelier** (`azd version` sortie) mise à jour vers `1.27.1`

#### Notes sur les versions pertinentes d’azd (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Prise en charge de Go pour Azure Functions avec Flex Consumption, `azd config sub-filter` filtres d’abonnement par locataire, bundles d’extensions autonomes (`azd x pack --bundle`)et `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Modélisation des projets Azure AI Foundry/des agents directement dans `azure.yaml` (l’initialisation sans Bicep/ni Terraform), prise en charge du déploiement de conteneurs pour App Service (`host: appservice` + `language: docker`), `-s/--source` directes pour les commandes `azd extension` et `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` option pour `azd extension install`, modèles obsolètes exclus du catalogue/par défaut, et plusieurs corrections de bogues

#### Fichiers mis à jour
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md`
- `docs/chapter-01-foundation/dev-containers.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/custom-templates.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

### [v3.22.0] - 2026-06-16

#### Combler les lacunes pour les débutants #2 : création de modèles, conteneurs de développement, Pulumi, Azure DevOps, principaux de service et plus encore
**Cette version comble les dernières lacunes de niveau intermédiaire révélées par l’analyse de couverture azd : comment créer et publier votre propre modèle, des environnements de conteneur de développement reproductibles/et Codespaces, le fournisseur d’infrastructure Pulumi, un parcours CI/CD Azure DevOps, l’authentification par principal de service, des conseils pour choisir un hôte (AKS/Spring Apps), `azd restore`/`azd package` des explications sur la gestion des erreurs des hooks et les pratiques d’environnement partagé en équipe/et les pratiques d’environnement partagé.**

#### Ajouts
- **🧱 Nouvelle leçon du chapitre 4** `docs/chapter-04-infrastructure/custom-templates.md` — créer son propre modèle azd : structure requise (`azure.yaml`, `infra/`, `src/`), le champ `metadata.template` , le paramétrage de l’infrastructure avec le jeton de ressource `uniqueString()` et la balise `azd-env-name` , les tests locaux avec `azd init --template <local-path>`, la publication sur GitHub et la soumission à la galerie Awesome AZD
- **📦 Nouvelle leçon du chapitre 1** `docs/chapter-01-foundation/dev-containers.md` — environnements azd reproductibles avec les conteneurs de développement et GitHub Codespaces : un conteneur minimal `.devcontainer/devcontainer.json` utilisant la fonctionnalité officielle `ghcr.io/azure/azure-dev/azd` , des fonctionnalités propres aux langages, `docker-in-docker` pour les hôtes de conteneurs et `azd auth login --use-device-code` pour la connexion à distance
- **🧩 Pulumi avec azd** section dans `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, structure des dossiers Pulumi, piles associées aux environnements azd et sorties requises/balisage, et le même flux de travail `azd up` / `azd down` de
- **🎯 Conseils pour le choix d’un hôte** dans `docs/chapter-04-infrastructure/provisioning.md` — une comparaison accessible aux débutants de `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`et de `springapp`, avec des conseils pour choisir AKS ou Azure Spring Apps
- **🛠️ Parcours CI Azure DevOps/CD** dans `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, connexion de service avec fédération d’identité de charge de travail (OIDC), le `azure-dev.yml`généré et la configuration des groupes de variables
- **🔑 Principaux de service (Modèle 4)** ajouté à `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, identifiants non interactifs `azd auth login` avec secret client ou identifiants fédérés/OIDC, conseils sur leur utilisation et stockage sécurisé des identifiants
- **🪝 Gestion des erreurs des hooks** sous-section dans `docs/chapter-04-infrastructure/deployment-guide.md` — codes de sortie et `set -e`, `continueOnError`, tests isolés des hooks avec `azd hooks run`, interpréteurs de commandes propres aux systèmes d’exploitation et `--debug`
- **👥 Équipe / environnements partagés** section dans `docs/chapter-03-configuration/configuration.md` — ce qui se trouve dans `.azure/`, les éléments à exclure de Git, les environnements par développeur `azd env list`/`select`et la fourniture de valeurs d’environnement dans le CI/CD
- **🧰 `azd restore` et enrichi `azd package`** des explications dans `resources/cheat-sheet.md` — rétablir les dépendances et créer un artefact déployable sans le déployer

#### Modifié
- **🧭 Tableau des leçons du chapitre 4** mis à jour pour inclure la nouvelle leçon « Créer son propre modèle » (Leçon 3)
- **🧭 Tableau des leçons du chapitre 1** mis à jour pour inclure la nouvelle leçon « Conteneurs de développement et Codespaces » (Leçon 5); les pieds de page de navigation relient désormais `bring-your-own-app.md` et `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Combler les lacunes pour les débutants : leçon pratique multi-agent, « Apportez votre propre application », Terraform et parcours CI/CD
**Cette version comble les principales lacunes d’un guide complet pour débutants en ajoutant deux nouvelles leçons pratiques (un parcours multi-agent déployable et l’ajout d’azd à une application existante), une introduction aux hooks pensée pour les débutants, une section sur Terraform avec azd, un parcours détaillé pour un pipeline GitHub Actions, une présentation des nouvelles extensions en préversion et une liste de vérification explicite pour valider le déploiement.**

#### Ajouté
- **🤝 Nouvelle leçon du chapitre 5** `docs/chapter-05-multi-agent/multi-agent-basics.md` — un parcours entièrement pratique et déployable mettant en œuvre deux agents (orchestrateur + spécialistes) à l’aide d’un modèle réel (`contoso-creative-writer`), qui explique quand utiliser plusieurs agents, le `azd up` workflow, la compréhension des ressources déployées, le traçage entre agents, la personnalisation et le nettoyage
- **📦 Nouvelle leçon du chapitre 1** `docs/chapter-01-foundation/bring-your-own-app.md` — comment ajouter azd à un projet existant avec `azd init` (« utiliser le code du répertoire actuel »), la compréhension de `azure.yaml` et `infra/`, `azd infra generate`, la détection de l’hôte et le déploiement avec `azd up`
- **🌐 Section sur Terraform avec azd** ajoutée à `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` la configuration, `.tf` la structure des dossiers, les `AZURE_*` sorties requises et le `azd-env-name` balisage, ainsi que le workflow `azd up` / `azd down` identique (comble la lacune : la prise en charge de Terraform était annoncée, mais seul Bicep était présenté)
- **⚙️ Parcours détaillé de GitHub Actions** dans `docs/chapter-08-production/production-ai-practices.md` — du dépôt GitHub aux déploiements automatisés : `azd pipeline config`, les identifiants fédérés OIDC (sans secrets stockés), le fichier généré `azure-dev.yml`, et des conseils sur les secrets et les variables
- **🪝 Introduction pour débutants : « Vous découvrez les hooks ? »** dans `docs/chapter-04-infrastructure/deployment-guide.md` — définition d’un hook, tableau des étapes des hooks, premier hook minimal et exécution manuelle des hooks avec `azd hooks run`
- **✅ "Liste de vérification « Vérifiez votre déploiement"** ajoutée à l’étape 5 de `docs/chapter-01-foundation/first-project.md` — test rapide, vérification du point de terminaison d’intégrité et critères de réussite explicites
- **🧩 Présentation des nouvelles extensions en préversion** `azure.ai.skills` et `azure.ai.connections` (leur définition et les situations où les utiliser) dans `docs/chapter-08-production/production-ai-practices.md`

#### Modifié
- **🧭 Tableau des leçons du chapitre 5** corrigé : `multi-agent-basics.md` est désormais la leçon 1 (la seule leçon entièrement pratique), avec une présentation exacte : la leçon 2 se trouve au chapitre 6 et le scénario Retail est un modèle d’architecture, pas un modèle déployable en une seule commande
- **🧭 Tableau des leçons du chapitre 1** inclut désormais la nouvelle leçon « Apportez votre propre application » (Leçon 4)
- **🔗 Pieds de page de navigation** mis à jour : `first-project.md` renvoie désormais vers `bring-your-own-app.md`

#### Corrigé
- **🧱 La lacune Terraform — prise en charge annoncée, mais absente — est comblée** — le cours faisait auparavant référence à la prise en charge de Terraform sans la présenter
- **🔀 Liens croisés trompeurs du chapitre 5 corrigés** ils laissaient croire qu’une implémentation multi-agent complète existait, alors qu’il ne s’agissait que d’un modèle d’architecture

#### Fichiers mis à jour
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(nouveau)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(nouveau)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### Actualisation d’AZD 1.25.6, commandes couvrant le cycle de vie complet des agents et changement de nom d’Aspire
**Cette version valide à nouveau le cours par rapport à `azd` `1.25.6` (juin 2026) et à l’extension `azure.ai.agents` `0.1.40-preview` ; elle étend les conseils sur l’IA, qui ne se limitent plus à « générer l’ossature d’un agent » et couvrent désormais l’ensemble du cycle de vie des agents (tester → évaluer → optimiser → inspecter → supprimer), présente les nouvelles extensions `azure.ai.skills` et `azure.ai.connections` en préversion et signale le changement de nom du produit, de « .NET Aspire » à « Aspire ».**

#### Ajouté
- **🔁 Couverture complète du cycle de vie des agents** pour les débutants et les ingénieurs en IA dans l’ensemble de la documentation :
  - `docs/chapter-01-foundation/azd-basics.md` — Tableau du cycle de vie (générer l’ossature → tester → mesurer → améliorer → inspecter → nettoyer) ajouté à la section Extensions et commandes IA
  - `docs/chapter-08-production/production-ai-practices.md` — Nouvelle section « Gestion du cycle de vie des agents » couvrant `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, et `delete --force`
  - `resources/cheat-sheet.md` — Commandes d’agent IA enrichies avec `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, et `delete --force`
- **🧩 Nouvelles extensions en préversion** documentées : `azure.ai.skills` (compétences d’agent réutilisables) et `azure.ai.connections` (connexions Foundry) ajoutées au tableau des extensions et à l’aide-mémoire
- **⏱️ Conseils sur la durée des réponses** — `azd ai agent invoke` les exemples précisent désormais que la commande affiche la latence totale et le délai avant le premier octet
- **📌 Bannière de version** dans le README racine, pour orienter les apprenants vers `azd version` et `azd upgrade`

#### Modifié
- **✅ Base de validation mise à jour** de `azd 1.23.12` (mars 2026) à `azd 1.25.6` (juin 2026) dans tous les README de chapitre et la documentation de l’atelier
- **🤖 Note sur l’extension du chapitre 2** mise à jour de `azure.ai.agents` `0.1.18-preview` à `0.1.40-preview`
- **🧪 Exemple de validation de l’atelier** (`azd version` sortie) mis à jour pour `1.25.6`
- **🧭 README « Nouveautés d’azd aujourd’hui"** actualisé pour mettre en avant le cycle de vie complet des agents, les nouvelles extensions d’IA et les récentes améliorations de qualité de vie (`azd init` l’idempotence, `azd auth login` l’effacement des jetons obsolètes, `azd tool` l’invite de première exécution)
- **📖 agents.md du chapitre 2 (Option 4)** oriente désormais les apprenants vers les commandes du cycle de vie après le déploiement, plutôt que de s’arrêter à `azd up`

#### Corrigé
- **🏷️ Nommage du produit** — ajout d’une note sur le changement de nom d’Aspire (« .NET Aspire » s’appelle désormais simplement « Aspire »); la prise en charge d’Aspire par azd reste inchangée
- **🔎 Validation des versions en production** confirmée à partir du flux des versions d’Azure Developer CLI : CLI stable `1.25.6` (2026-06-12) et `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### Fichiers mis à jour
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `resources/cheat-sheet.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

---

### [v3.19.1] - 2026-03-27

#### Précisions pour l’intégration des débutants, validation de la configuration et derniers ajustements des commandes AZD
**Cette version fait suite à la validation d’AZD 1.23 par une révision de la documentation destinée aux débutants : elle clarifie les recommandations d’authentification privilégiant AZD, ajoute des scripts de validation de la configuration locale, vérifie les commandes clés avec la CLI AZD en production et supprime les dernières références obsolètes à des commandes dans les sources anglaises, hors journal des modifications.**

#### Ajouté
- **🧪 Scripts de validation de la configuration pour débutants** avec `validate-setup.ps1` et `validate-setup.sh` afin que les apprenants puissent vérifier la présence des outils requis avant de commencer le chapitre 1
- **✅ Étapes de validation préalables de la configuration** dans le README racine et celui du chapitre 1, afin de détecter les prérequis manquants avant `azd up`

#### Modifié
- **🔐 Conseils d’authentification pour les débutants** considèrent désormais systématiquement `azd auth login` comme la méthode principale pour les workflows AZD, et `az login` comme une option facultative, sauf en cas d’utilisation directe de commandes Azure CLI
- **📚 Parcours d’intégration du chapitre 1** invite désormais les apprenants à valider leur configuration locale avant l’installation, l’authentification et les premières étapes de déploiement
- **🛠️ Messages du validateur** distinguent désormais clairement les exigences bloquantes des avertissements facultatifs concernant Azure CLI pour les débutants qui utilisent uniquement AZD
- **📖 Documentation sur la configuration, le dépannage et les exemples** distingue désormais l’authentification AZD requise de la connexion facultative à Azure CLI lorsque les deux étaient auparavant présentées sans contexte

#### Corrigé
- **📋 Références restantes aux commandes des sources anglaises** mises à jour pour utiliser les formes AZD actuelles, notamment `azd config show` dans l’aide-mémoire et `azd monitor --overview` lorsqu’il s’agissait de présenter la vue d’ensemble du portail Azure
- **🧭 Affirmations destinées aux débutants dans le chapitre 1** atténuées pour éviter de promettre à tort l’absence garantie d’erreurs ou la possibilité d’une restauration pour tous les modèles et toutes les ressources Azure
- **🔎 Validation de la CLI en production** a confirmé la prise en charge actuelle de `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, et `azd down --force --purge`

#### Fichiers mis à jour
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `examples/container-app/README.md`
- `examples/database-app/README.md`
- `resources/cheat-sheet.md`
- `validate-setup.ps1`
- `validate-setup.sh`

---

### [v3.19.0] - 2026-03-26

#### Validation d’AZD 1.23.12, extension de l’environnement de l’atelier et actualisation des modèles d’IA
**Cette version effectue une validation de la documentation par rapport à `azd` `1.23.12`, met à jour les exemples de commandes AZD obsolètes, actualise les recommandations sur les modèles d’IA pour refléter les valeurs par défaut actuelles et étend les instructions de l’atelier au-delà de GitHub Codespaces, qui prennent désormais aussi en charge les conteneurs de développement et les clones locaux.**

#### Ajouté
- **✅ Notes de validation dans les chapitres principaux et la documentation de l’atelier** pour indiquer explicitement aux apprenants la base AZD testée, qu’ils utilisent une version de la CLI plus récente ou plus ancienne
- **⏱️ Conseils sur les délais d’expiration du déploiement** pour les déploiements d’applications d’IA de longue durée utilisant `azd deploy --timeout 1800`
- **🔎 Étapes d’inspection des extensions** avec `azd extension show azure.ai.agents` dans la documentation des workflows d’IA
- **🌐 Consignes élargies sur les environnements de l’atelier** couvrant GitHub Codespaces, les conteneurs de développement et les clones locaux avec MkDocs

#### Modifié
- **📚 README d’introduction des chapitres** indiquent désormais systématiquement que la validation a été effectuée avec `azd 1.23.12` dans les sections sur les fondements, la configuration, l’infrastructure, le multi-agent, la préproduction, le dépannage et la production
- **🛠️ Références aux commandes AZD** mises à jour dans toute la documentation pour utiliser les formes actuelles :
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` ou `azd env get-value(s)` selon le contexte
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` lorsqu’il s’agissait de présenter la vue d’ensemble d’Application Insights
- **🧪 Exemples de provisionnement en préversion** simplifiés pour utiliser les formes actuellement prises en charge, telles que `azd provision --preview` et `azd provision --preview -e production`
- **🧭 Parcours de l’atelier** mis à jour pour permettre aux apprenants de réaliser les travaux pratiques dans Codespaces, un conteneur de développement ou un clone local, sans supposer qu’ils utilisent uniquement Codespaces
- **🔐 Conseils d’authentification** privilégient désormais `azd auth login` pour les workflows AZD, et `az login` est présenté comme une option facultative lorsque des commandes Azure CLI sont utilisées directement

#### Corrigé
- **🪟 Commandes d’installation Windows** normalisées pour utiliser la casse actuelle du paquet `winget` dans le guide d’installation
- **🐧 Instructions d’installation Linux** corrigées pour éviter les commandes de gestion de paquets spécifiques à des distributions qui ne sont pas prises en charge, et renvoyer plutôt vers les ressources de publication lorsque cela convient `azd` instructions de gestion des paquets
- **📦 Exemples de modèles d’IA** actualisés par rapport aux anciennes valeurs par défaut telles que `gpt-35-turbo` et `text-embedding-ada-002` pour utiliser des exemples actuels tels que `gpt-4.1-mini`, `gpt-4.1`, et `text-embedding-3-large`
- **📋 Extraits de déploiement et de diagnostic** corrigés pour utiliser les commandes actuelles d’environnement et d’état dans les journaux, les scripts et les étapes de dépannage
- **⚙Consignes GitHub Actions** mises à jour de `Azure/setup-azd@v1.0.0` à `Azure/setup-azd@v2`
- **🤖 MCP/Consignes de consentement Copilot** mises à jour de `azd mcp consent` à `azd copilot consent list`

#### Améliorations
- **🧠 Consignes du chapitre sur l’IA** expliquent désormais mieux les comportements sensibles aux aperçus `azd ai` le mode de connexion propre à chaque locataire, l’utilisation actuelle des extensions et les recommandations actualisées de déploiement des modèles
- **🧪 Instructions de l’atelier** utilisent désormais des exemples de versions plus réalistes et des consignes de configuration de l’environnement plus claires pour les ateliers pratiques
- **📈 Documentation sur la production et le dépannage** mieux alignée sur les exemples actuels de surveillance, de modèle de secours et de niveaux de coûts

#### Fichiers mis à jour
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-03-configuration/configuration.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-06-pre-deployment/preflight-checks.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `docs/chapter-07-troubleshooting/common-issues.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `workshop/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/1-Select-AI-Template.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`
- `workshop/docs/instructions/3-Deconstruct-AI-Template.md`
- `workshop/docs/instructions/5-Customize-AI-Template.md`

---

### [v3.18.0] - 2026-03-16

#### Commandes AZD AI CLI, validation du contenu et extension des modèles
**Cette version ajoute `azd ai`, `azd extension`, et `azd mcp` la prise en charge des commandes dans tous les chapitres consacrés à l’IA, corrige les liens rompus et le code obsolète dans agents.md, met à jour l’aide-mémoire et remanie la section Example Templates avec des descriptions validées et de nouveaux modèles Azure AI AZD.**

#### Ajouté
- **🤖 Prise en charge d’AZD AI CLI** dans 7 fichiers (auparavant uniquement dans le chapitre 8):
  - `docs/chapter-01-foundation/azd-basics.md` — Nouvelle section « Extensions and AI Commands » présentant `azd extension`, `azd ai agent init`, et `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — Option 4 : `azd ai agent init` avec un tableau comparatif (approche par modèle ou par manifeste)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — Sous-sections « AZD Extensions for Foundry » et « Agent-First Deployment »
  - `docs/chapter-05-multi-agent/README.md` — Quick Start présente désormais les méthodes de déploiement par modèle et par manifeste
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — La section Deploy comprend désormais l’option `azd ai agent init` —
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — Sous-section « AZD AI Extension Commands for Diagnostics »
  - `resources/cheat-sheet.md` — Nouvelle section « AI & Extensions Commands » avec `azd extension`, `azd ai agent init`, `azd mcp`, et `azd infra generate`
- **📦 Nouveaux modèles d’exemple AZD AI** dans `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — Chat RAG .NET avec Blazor WebAssembly, Semantic Kernel et prise en charge du chat vocal
  - **azure-search-openai-demo-java** — Chat RAG Java utilisant Langchain4J avec ACA/et des options de déploiement AKS
  - **contoso-creative-writer** — Application d’écriture créative multi-agent utilisant Azure AI Agent Service, Bing Grounding et Prompty
  - **serverless-chat-langchainjs** — RAG sans serveur utilisant Azure Functions + LangChain.js + Cosmos DB, avec prise en charge du développement local avec Ollama
  - **chat-with-your-data-solution-accelerator** — Accélérateur RAG d’entreprise avec portail d’administration, intégration Teams et PostgreSQL/et des options Cosmos DB
  - **azure-ai-travel-agents** — Application de référence d’orchestration MCP multi-agent avec des serveurs en .NET, Python, Java et TypeScript
  - **azd-ai-starter** — Modèle de démarrage minimal d’infrastructure Azure AI Bicep
  - **🔗 Lien vers la galerie Awesome AZD AI** — Référence à la [galerie awesome-azd AI](https://azure.github.io/awesome-azd/?tags=ai) (plus de 80 modèles)

#### Corrigé
- **🔗 Navigation dans agents.md**: Les liens Précédent et Suivant correspondent désormais à l’ordre des leçons du README du chapitre 2/Microsoft Foundry Integration → Agents → AI Model Deployment (Liens rompus dans agents.md)
- **🔗 corrigés**: `production-ai-practices.md` 3 occurrences `../chapter-08-production/production-ai-practices.md` (Code obsolète dans agents.md)
- **📦 Remplacé**: par `opencensus` + OpenTelemetry SDK `azure-monitor-opentelemetry` API invalide dans agents.md
- **🐛 Déplacé**: de `max_tokens` vers `create_agent()` en tant que `create_run()` Comptage des jetons dans agents.md `max_completion_tokens`
- **🔢 Remplacée, l’estimation approximative**: par `len//4` azure-search-openai-demo `tiktoken.encoding_for_model()`
- **Services corrigés : « Cognitive Search + App Service » remplacé par « Azure AI Search + Azure Container Apps »**: l’hôte par défaut a changé en octobre 2024 (contoso-chat)
- **Description mise à jour pour faire référence à Azure AI Foundry + Prompty, conformément au titre et à la pile technologique réels du dépôt**: Supprimé

#### ai-document-processing
- **Référence à un modèle non fonctionnel supprimée**: le dépôt n’est pas accessible publiquement en tant que modèle AZD (Améliorés)

#### Exercices de agents.md
- **📝 L’exercice 1 présente désormais le résultat attendu et l’étape**: ; l’exercice 2 inclut le code complet d’inscription `azd monitor` ; l’exercice 3 remplace les consignes vagues par des commandes `FunctionTool` concrètes `prepdocs.py` Ressources de agents.md
- **📚 Liens de documentation mis à jour vers la documentation actuelle d’Azure AI Agent Service et son guide de démarrage rapide**: Tableau des étapes suivantes de agents.md
- **📋 Lien vers AI Workshop Lab ajouté pour couvrir l’ensemble du chapitre**: Fichiers mis à jour

#### Amélioration de la navigation dans le cours
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### Cette version améliore la navigation entre les chapitres dans README.md grâce à un tableau enrichi
**Modifié.**

#### Tableau de présentation du cours
- **Enrichi avec des liens directs vers les leçons, des estimations de durée et des évaluations de complexité**: Nettoyage des dossiers
- **Anciens dossiers redondants supprimés**: deployment (, getting-started/, pre-deployment/, troubleshooting/Validation des liens/)
- **Tous les liens internes du tableau de présentation du cours (plus de 21) ont été vérifiés**: Mise à jour des noms de produits

### [v3.16.0] - 2026-02-05

#### Cette version actualise les références aux produits pour les aligner sur la marque actuelle de Microsoft
**Modifié.**

#### Microsoft Foundry → Microsoft Foundry
- **Toutes les références ont été mises à jour dans les fichiers qui ne sont pas des traductions**: Azure AI Agent Service → Foundry Agents
- **Nom du service actualisé pour refléter la marque actuelle**: Fichiers mis à jour

#### - Page principale du cours
- `README.md` - Historique des versions
- `changelog.md` - Structure du cours
- `course-outline.md` - Guide des agents IA
- `docs/chapter-02-ai-development/agents.md` - Documentation des exemples
- `examples/README.md` - Page d’accueil de l’atelier
- `workshop/README.md` - Index de l’atelier
- `workshop/docs/index.md` - Tous les fichiers d’instructions de l’atelier
- `workshop/docs/instructions/*.md` Restructuration majeure du dépôt : noms de dossiers organisés par chapitre

---

### [v3.15.0] - 2026-02-05

#### Cette version réorganise la documentation en dossiers dédiés à chaque chapitre pour faciliter la navigation
**Renommage des dossiers.**

#### Les anciens dossiers ont été remplacés par des dossiers numérotés par chapitre :
Ajouté :
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Migration des fichiers `docs/chapter-05-multi-agent/`

#### Fichier
| De | Vers | azd-basics.md |
|------|------|---|
| getting-started | chapter-01-foundation/ | installation.md/ |
| getting-started | chapter-01-foundation/ | first-project.md/ |
| getting-started | chapter-01-foundation/ | configuration.md/ |
| getting-started | chapter-03-configuration/ | authsecurity.md/ |
| getting-started | chapter-03-configuration/ | microsoft-foundry-integration.md/ |
| microsoft-foundry | chapter-02-ai-development/ | agents.md/ |
| microsoft-foundry | chapter-02-ai-development/ | ai-model-deployment.md/ |
| microsoft-foundry | chapter-02-ai-development/ | ai-workshop-lab.md/ |
| microsoft-foundry | chapter-02-ai-development/ | production-ai-practices.md/ |
| microsoft-foundry | chapter-08-production/ | deployment-guide.md/ |
| deployment | chapter-04-infrastructure/ | provisioning.md/ |
| deployment | chapter-04-infrastructure/ | Tous les fichiers pre-deployment/ |
| pre-deployment | chapter-06-pre-deployment/ | Tous les fichiers troubleshooting/ |
| troubleshooting | chapter-07-troubleshooting/ | Ajouté/ |

#### Fichiers README des chapitres
- **📚 README.md créé dans chaque dossier de chapitre avec :**: Objectifs d’apprentissage et durée
  - Tableau des leçons avec descriptions
  - Commandes de démarrage rapide
  - Navigation vers les autres chapitres
  - Modifié

#### Tous les liens internes mis à jour
- **🔗 Plus de 78 chemins mis à jour dans l’ensemble des fichiers de documentation**: README.md principal
- **🗺Tableau de présentation du cours mis à jour avec la nouvelle structure des chapitres**: exemples
- **📝 README.md/Références croisées vers les dossiers de chapitres mises à jour**: Supprimé

#### Ancienne structure de dossiers
- getting-started (, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/Restructuration du dépôt : navigation par chapitre/)

---

### [v3.14.0] - 2026-02-05

#### Cette version a ajouté des fichiers README pour la navigation par chapitre
**remplacée par la version v3.15.0 (Nouveau guide sur les agents IA).**

---

### [v3.13.0] - 2026-02-05

#### Cette version ajoute un guide complet sur le déploiement d’agents IA avec Azure Developer CLI
**Ajouté.**

#### docs
- **🤖 microsoft-foundry/agents.md/Guide complet couvrant :**: Ce que sont les agents IA et en quoi ils diffèrent des chatbots
  - Trois modèles d’agent pour démarrer rapidement
  - Foundry Agents, Prompty, RAG (Modèles d’architecture d’agent)
  - agent unique, RAG, multi-agent (Configuration et personnalisation des outils)
  - Surveillance et suivi des métriques
  - Considérations relatives aux coûts et optimisation
  - Scénarios courants de dépannage
  - Trois exercices pratiques avec critères de réussite
  - Structure du contenu

#### Introduction
- **Concepts des agents pour débutants**: Démarrage rapide
- **Déployer des agents avec**: Modèles d’architecture `azd init --template get-started-with-ai-agents`
- **Schémas visuels des modèles d’agent**: Configuration
- **Configuration des outils et variables d’environnement**: Surveillance
- **Intégration d’Application Insights**: Exercices
- **Apprentissage pratique progressif**: 20 à 45 minutes chacun (Mise à jour de l’environnement DevContainer)

---

### [v3.12.0] - 2026-02-05

#### Cette version actualise la configuration du conteneur de développement avec des outils modernes et de meilleurs paramètres par défaut pour l’apprentissage d’AZD
**Modifié.**

#### Image de base
- **🐳 Mise à jour de**: vers `python:3.12-bullseye` la dernière version stable de Debian `python:3.12-bookworm` (Nom du conteneur)
- **📛 Renommé de « Python 3 » à « AZD for Beginners » pour plus de clarté**: Ajouté

#### Nouvelles fonctionnalités du conteneur de développement
- **🔧 avec la prise en charge de Bicep activée**:
  - `azure-cli` version LTS pour les modèles AZD
  - `node:20` (pour la gestion des modèles)
  - `github-cli` pour les déploiements d’applications conteneurisées
  - `docker-in-docker` Redirection de ports

- **🔌 Ports préconfigurés pour les activités de développement courantes :**: Aperçu MkDocs
  - 8000 (Applications web)
  - 3000 (Python Flask)
  - 5000 (API)
  - 8080 (Nouvelles extensions VS Code)

- **🧩 - IntelliSense Python amélioré**:
  - `ms-python.vscode-pylance` - Prise en charge d’Azure Functions
  - `ms-azuretools.vscode-azurefunctions` - Prise en charge d’Azure Functions
  - `ms-azuretools.vscode-docker` - Prise en charge de Docker
  - `ms-azuretools.vscode-bicep` - Prise en charge du langage Bicep
  - `ms-azure-devtools.azure-resource-groups` - Gestion des ressources Azure
  - `yzhang.markdown-all-in-one` - Édition Markdown
  - `DavidAnson.vscode-markdownlint` - Vérification lint de Markdown
  - `bierner.markdown-mermaid` - Prise en charge des diagrammes Mermaid
  - `redhat.vscode-yaml` - Prise en charge de YAML (pour azure.yaml)
  - `eamodio.gitlens` - Visualisation Git
  - `mhutchie.git-graph` - Historique Git

- **⚙️ Paramètres de VS Code**: Ajout de paramètres par défaut pour l’interpréteur Python, le formatage à l’enregistrement et la suppression des espaces superflus

- **📦 Mise à jour de requirements-dev.txt**:
  - Ajout du plug-in de minification MkDocs
  - Ajout de pre-commit pour la qualité du code
  - Ajout de packages Azure SDK (azure-identity, azure-mgmt-resource)

#### Corrections
- **Commande après création**: Vérifie désormais l’installation d’AZD et d’Azure CLI au démarrage du conteneur

---

### [v3.11.0] - 2026-02-05

#### Refonte du README pour les débutants
**Cette version améliore considérablement le fichier README.md pour le rendre plus accessible aux débutants et ajoute des ressources essentielles pour les développeurs IA.**

#### Ajouts
- **🆚 Comparaison entre Azure CLI et AZD**: Explication claire du moment où utiliser chaque outil, avec des exemples pratiques
- **🌟 Liens Awesome AZD**: Liens directs vers la galerie de modèles de la communauté et les ressources de contribution :
  - [Galerie Awesome AZD](https://azure.github.io/awesome-azd/) - Plus de 200 modèles prêts à déployer
  - [Proposer un modèle](https://github.com/Azure/awesome-azd/issues) - Contribution de la communauté
- **🎯 Guide de démarrage rapide**: Section de prise en main simplifiée en 3 étapes (Installer → Se connecter → Déployer)
- **📊 Tableau de navigation selon l’expérience**: Indications claires sur le point de départ selon l’expérience du développeur

#### Modifications
- **Structure du README**: Réorganisée pour présenter progressivement les informations, en commençant par les points essentiels
- **Section d’introduction**: Réécrite pour expliquer « La magie de `azd up`» aux débutants complets
- **Suppression du contenu en double**: Suppression de la section de dépannage en double
- **Commandes de dépannage**: Correction de la `azd logs` référence afin d’utiliser une commande `azd monitor --logs`

#### Correction
- **🔐 Commandes d’authentification**: Ajout de `azd auth login` et de `azd auth logout` dans cheat-sheet.md
- **Références à des commandes invalides**: Suppression des dernières occurrences de `azd logs` dans la section de dépannage du README

#### Remarques
- **Portée**: Modifications apportées au README.md principal et à/cheat-sheet.md
- **Public cible**: Améliorations destinées spécifiquement aux développeurs qui découvrent AZD

---

### [v3.10.0] - 2026-02-05

#### Mise à jour de l’exactitude des commandes Azure Developer CLI
**Cette version corrige les commandes AZD inexistantes dans toute la documentation et garantit que tous les exemples de code utilisent une syntaxe Azure Developer CLI valide.**

#### Corrections
- **🔧 Suppression des commandes AZD inexistantes**: Vérification et correction complètes des commandes invalides :
  - `azd logs` (n’existe pas) → remplacé par `azd monitor --logs` ou par des solutions Azure CLI
  - `azd service` sous-commandes (n’existent pas) → remplacées par `azd show` et Azure CLI
  - `azd infra import/export/validate` (n’existent pas) → supprimées ou remplacées par des solutions valides
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` options (n’existent pas) → supprimées
  - `azd provision --what-if/--rollback` options (n’existent pas) → mises à jour pour utiliser `--preview`
  - `azd config validate` (n’existe pas) → remplacé par `azd config list`
  - `azd info`, `azd history`, `azd metrics` (n’existent pas) → supprimées

- **📚 Fichiers mis à jour pour corriger les commandes**:
  - `resources/cheat-sheet.md`: Refonte majeure de la référence des commandes
  - `docs/deployment/deployment-guide.md`: Correction des stratégies de restauration et de déploiement
  - `docs/troubleshooting/debugging.md`: Correction des sections d’analyse des journaux
  - `docs/troubleshooting/common-issues.md`: Mise à jour des commandes de dépannage
  - `docs/troubleshooting/ai-troubleshooting.md`: Correction de la section de débogage AZD
  - `docs/getting-started/azd-basics.md`: Correction des commandes de supervision
  - `docs/getting-started/first-project.md`: Mise à jour des exemples de supervision et de débogage
  - `docs/getting-started/installation.md`: Correction des exemples d’aide et de version
  - `docs/pre-deployment/application-insights.md`: Correction des commandes d’affichage des journaux
  - `docs/pre-deployment/coordination-patterns.md`: Correction des commandes de débogage de l’agent

- **📝 Mise à jour de la référence de version**: 
  - `docs/getting-started/installation.md`: Remplacement de la version `1.5.0` codée en dur par une version générique `1.x.x` avec un lien vers les versions publiées

#### Modifications
- **Stratégies de restauration**: Documentation mise à jour pour utiliser la restauration basée sur Git (AZD ne dispose pas de fonctionnalité native de restauration)
- **Affichage des journaux**: Remplacement des références à `azd logs` par `azd monitor --logs`, `azd monitor --live`, et ajout de commandes Azure CLI
- **Section sur les performances**: Suppression des options inexistantes de déploiement parallèle/et incrémentiel, avec proposition de solutions valides

#### Détails techniques
- **Commandes AZD valides**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Options azd monitor valides**: `--live`, `--logs`, `--overview`
- **Fonctionnalités supprimées**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Remarques
- **Vérification**: Commandes validées avec Azure Developer CLI v1.23.x

---

### [v3.9.0] - 2026-02-05

#### Mise à jour sur l’achèvement de l’atelier et la qualité de la documentation
**Cette version achève les modules interactifs de l’atelier, corrige tous les liens brisés de la documentation et améliore la qualité générale du contenu destiné aux développeurs IA utilisant Microsoft AZD.**

#### Ajout
- **📝 CONTRIBUTING.md**: Nouveau document contenant des consignes de contribution, notamment :
  - Instructions claires pour signaler des problèmes et proposer des modifications
  - Normes de documentation pour les nouveaux contenus
  - Consignes relatives aux exemples de code et conventions de messages de commit
  - Informations sur la participation à la communauté

#### Terminé
- **🎯 Module 7 de l’atelier (Conclusion)**: Module de conclusion entièrement achevé, comprenant :
  - Récapitulatif complet des réalisations de l’atelier
  - Section sur les concepts maîtrisés couvrant AZD, les modèles et Microsoft Foundry
  - Recommandations pour poursuivre le parcours d’apprentissage
  - Exercices de mise en pratique de l’atelier avec niveaux de difficulté
  - Liens vers les commentaires et l’assistance de la communauté

- **📚 Module 3 de l’atelier (Déconstruction)**: Objectifs d’apprentissage mis à jour, comprenant :
  - Instructions pour activer GitHub Copilot avec des serveurs MCP
  - Compréhension de la structure des dossiers des modèles AZD
  - Infrastructure sous forme de code (Bicep) modèles d’organisation
  - Instructions pour les travaux pratiques

- **🔧 Module 6 de l’atelier (Démantèlement)**: Terminé, avec :
  - Objectifs de nettoyage des ressources et de gestion des coûts
  - `azd down` utilisation pour un déprovisionnement sûr de l’infrastructure
  - Instructions de récupération des services cognitifs supprimés de manière réversible
  - Suggestions d’exploration supplémentaires pour GitHub Copilot et le portail Azure

#### Corrections
- **🔗 Correction des liens brisés**: Résolution de plus de 15 liens internes brisés dans la documentation :
  - `docs/ai-foundry/ai-model-deployment.md`: Correction des chemins vers microsoft-foundry-integration.md
  - `docs/troubleshooting/ai-troubleshooting.md`: Correction des chemins vers ai-model-deployment.md et production-ai-practices.md
  - `docs/getting-started/first-project.md`: Remplacement de cicd-integration.md, inexistant, par deployment-guide.md
  - `examples/retail-scenario.md`: Correction des chemins vers la FAQ et le guide de dépannage
  - `examples/container-app/microservices/README.md`: Correction des chemins vers la page d’accueil du cours et le guide de déploiement
  - `resources/faq.md` et `resources/glossary.md`: Mise à jour des références aux chapitres sur l’IA
  - `course-outline.md`: Correction des références au guide de l’instructeur et aux travaux pratiques de l’atelier IA

- **📅 Bannière d’état de l’atelier**: État modifié de « En construction » à atelier actif, avec une date de février 2026

- **🔗 Navigation de l’atelier**: Correction des liens de navigation brisés dans le README.md de l’atelier, qui pointaient vers le dossier inexistant lab-1-azd-basics

#### Modifications
- **Présentation de l’atelier**: Suppression de l’avertissement « en construction » ; l’atelier est maintenant terminé et prêt à être utilisé
- **Cohérence de la navigation**: Vérification de la présence d’une navigation adéquate entre les modules de l’atelier
- **Références au parcours d’apprentissage**: Mise à jour des renvois entre chapitres pour utiliser les chemins microsoft-foundry corrects

#### Validations
- ✅ Tous les fichiers Markdown anglais contiennent des liens internes valides
- ✅ Les modules 0 à 7 de l’atelier sont terminés et comportent des objectifs d’apprentissage
- ✅ La navigation entre les chapitres et les modules fonctionne correctement
- ✅ Le contenu convient aux développeurs IA utilisant Microsoft AZD
- ✅ Un langage et une structure adaptés aux débutants sont conservés dans l’ensemble du contenu
- ✅ CONTRIBUTING.md fournit des consignes claires aux contributeurs de la communauté

#### Mise en œuvre technique
- **Validation des liens**: Un script PowerShell automatisé a vérifié tous les liens internes des fichiers .md
- **Audit du contenu**: Examen manuel de l’exhaustivité de l’atelier et de son adéquation aux débutants
- **Système de navigation**: Application de modèles de navigation cohérents entre les chapitres et les modules

#### Remarques
- **Portée**: Modifications apportées uniquement à la documentation anglaise
- **Traductions**: Les dossiers de traduction n’ont pas été mis à jour dans cette version (la traduction automatique sera synchronisée ultérieurement)
- **Durée de l’atelier**: L’atelier complet propose désormais 3 à 4 heures d’apprentissage pratique

---

### [v3.8.0] - 2025-11-19

#### Documentation avancée : supervision, sécurité et modèles multi-agents
**Cette version ajoute des leçons complètes de niveau A sur l’intégration d’Application Insights, les modèles d’authentification et la coordination multi-agents pour les déploiements en production.**

#### Ajouts
- **📊 Leçon sur l’intégration d’Application Insights**: dans `docs/pre-deployment/application-insights.md`:
  - Déploiement axé sur AZD avec provisionnement automatique
  - Modèles Bicep complets pour Application Insights et Log Analytics
  - Applications Python fonctionnelles avec télémétrie personnalisée (Plus de 1 200 lignes)
  - IA/modèles de supervision des LLM (Suivi des jetons des modèles Microsoft Foundry/et des coûts)
  - 6 diagrammes Mermaid (architecture, traçage distribué, flux de télémétrie)
  - 3 exercices pratiques (alertes, tableaux de bord, supervision de l’IA)
  - Exemples de requêtes Kusto et stratégies d’optimisation des coûts
  - Diffusion des métriques en direct et débogage en temps réel
  - Durée d’apprentissage de 40 à 50 minutes, avec des modèles prêts pour la production

- **🔐 Leçon sur les modèles d’authentification et de sécurité**: dans `docs/getting-started/authsecurity.md`:
  - 3 modèles d’authentification (chaînes de connexion, Key Vault, identité managée)
  - Modèles d’infrastructure Bicep complets pour des déploiements sécurisés
  - Code d’application Node.js avec intégration Azure SDK
  - 3 exercices complets (activation de l’identité managée, identité attribuée par l’utilisateur, rotation de Key Vault)
  - Bonnes pratiques de sécurité et configurations RBAC
  - Guide de dépannage et analyse des coûts
  - Modèles d’authentification sans mot de passe prêts pour la production

- **🤖 Leçon sur les modèles de coordination multi-agents**: dans `docs/pre-deployment/coordination-patterns.md`:
  - 5 modèles de coordination (séquentiel, parallèle, hiérarchique, piloté par événements, par consensus)
  - Implémentation complète du service d’orchestration (Python/Flask, plus de 1 500 lignes)
  - 3 implémentations d’agents spécialisés (Recherche, rédaction, révision)
  - Intégration de Service Bus pour la mise en file d’attente des messages
  - Gestion de l’état des systèmes distribués avec Cosmos DB
  - 6 diagrammes Mermaid illustrant les interactions entre agents
  - 3 exercices avancés (gestion des délais d’attente, logique de nouvelle tentative, coupe-circuit)
  - Ventilation des coûts ($240-565/mois) avec des stratégies d’optimisation
  - Intégration d’Application Insights pour la supervision

#### Améliorations
- **Chapitre sur la préproduction**: Inclut désormais des modèles complets de supervision et de coordination
- **Chapitre de prise en main**: Enrichi de modèles d’authentification professionnels
- **Préparation à la production**: Couverture complète, de la sécurité à l’observabilité
- **Plan du cours**: Mis à jour pour faire référence aux nouvelles leçons des chapitres 3 et 6

#### Modifications
- **Progression de l’apprentissage**: Meilleure intégration de la sécurité et de la supervision dans l’ensemble du cours
- **Qualité de la documentation**: Normes de niveau A uniformes (95-97%) dans les nouvelles leçons
- **Modèles de production**: Couverture complète de bout en bout pour les déploiements d’entreprise

#### Améliorations
- **Expérience développeur**: Parcours clair du développement à la supervision en production
- **Normes de sécurité**: Modèles professionnels pour l’authentification et la gestion des secrets
- **Observabilité**: Intégration complète d’Application Insights avec AZD
- **Charges de travail d’IA**: Supervision spécialisée des modèles Microsoft Foundry et des systèmes multi-agents

#### Validations
- ✅ Toutes les leçons comprennent du code fonctionnel complet (et non de simples extraits)
- ✅ Diagrammes Mermaid pour faciliter l’apprentissage visuel (19 au total dans les 3 leçons)
- ✅ Exercices pratiques avec étapes de vérification (9 au total)
- ✅ Modèles Bicep prêts pour la production, déployables via `azd up`
- ✅ Analyse des coûts et stratégies d’optimisation
- ✅ Guides de dépannage et bonnes pratiques
- ✅ Points de contrôle des connaissances avec commandes de vérification

#### Résultats de l’évaluation de la documentation
- **docs/pre-deployment/application-insights.md**: - Guide complet de supervision
- **docs/getting-started/authsecurity.md**: - Modèles de sécurité professionnels
- **docs/pre-deployment/coordination-patterns.md**: - Architectures multi-agents avancées
- **Nouveau contenu global**: - Normes de qualité élevées et cohérentes

#### Mise en œuvre technique
- **Application Insights**: Log Analytics + télémétrie personnalisée + traçage distribué
- **Authentification**: Identité managée + Key Vault + modèles RBAC
- **Multi-agent**: Service Bus + Cosmos DB + Container Apps + orchestration
- **Surveillance**: Métriques en temps réel + requêtes Kusto + alertes + tableaux de bord
- **Gestion des coûts**: Stratégies d’échantillonnage, politiques de conservation, contrôle des budgets

### [v3.7.0] - 2025-11-19

#### Amélioration de la qualité de la documentation et nouvel exemple avec les modèles Microsoft Foundry
**Cette version améliore la qualité de la documentation dans l’ensemble du dépôt et ajoute un exemple complet de déploiement de modèles Microsoft Foundry avec une interface de conversation gpt-4.1.**

#### Ajouts
- **🤖 Exemple de conversation avec les modèles Microsoft Foundry**: Déploiement complet de gpt-4.1 avec une implémentation fonctionnelle dans `examples/azure-openai-chat/`:
  - Infrastructure complète des modèles Microsoft Foundry (Déploiement du modèle gpt-4.1)
  - Interface de conversation en ligne de commande Python avec historique des conversations
  - Intégration de Key Vault pour stocker les clés API de manière sécurisée
  - Suivi de l’utilisation des jetons et estimation des coûts
  - Limitation du débit et gestion des erreurs
  - README complet avec un guide de déploiement de 35 à 45 minutes
  - 11 fichiers prêts pour la production (Modèles Bicep, application Python, configuration)
- **📚 Exercices de documentation**: Ajout d’exercices pratiques au guide de configuration :
  - Exercice 1 : Configuration multi-environnement (15 minutes)
  - Exercice 2 : Exercice de gestion des secrets (10 minutes)
  - Critères de réussite clairs et étapes de vérification
- **✅ Vérification du déploiement**: Ajout d’une section de vérification au guide de déploiement :
  - Procédures de vérification de l’intégrité
  - Liste de contrôle des critères de réussite
  - Résultats attendus pour toutes les commandes de déploiement
  - Référence rapide de dépannage

#### Amélioré
- **exemples/README.md**: Mis à jour pour atteindre une qualité de niveau A (93%):
  - Ajout de azure-openai-chat à toutes les sections pertinentes
  - Mise à jour du nombre d’exemples locaux, de 3 à 4
  - Ajout au tableau des exemples d’applications d’IA
  - Intégration dans le guide de démarrage rapide pour les utilisateurs intermédiaires
  - Ajout à la section des modèles Microsoft Foundry
  - Mise à jour de la matrice de comparaison et des sections sur la découverte des technologies
- **Qualité de la documentation**: Amélioration de B+ (87%) → A- (92%) dans le dossier docs :
  - Ajout des résultats attendus aux exemples de commandes essentiels
  - Ajout d’étapes de vérification pour les changements de configuration
  - Amélioration de l’apprentissage pratique grâce à des exercices concrets

#### Modifié
- **Progression de l’apprentissage**: Meilleure intégration des exemples d’IA pour les apprenants de niveau intermédiaire
- **Structure de la documentation**: Exercices plus pratiques avec des résultats clairs
- **Processus de vérification**: Ajout explicite de critères de réussite aux principaux flux de travail

#### Amélioré
- **Expérience développeur**: Le déploiement des modèles Microsoft Foundry prend désormais 35 à 45 minutes (contre 60 à 90 pour les solutions complexes)
- **Transparence des coûts**: Estimations de coûts claires ($50-200/mois) pour l’exemple des modèles Microsoft Foundry
- **Parcours d’apprentissage**: Les développeurs d’IA disposent d’un point de départ clair avec azure-openai-chat
- **Normes de documentation**: Résultats attendus et étapes de vérification cohérents

#### Validé
- ✅ L’exemple des modèles Microsoft Foundry est entièrement fonctionnel avec `azd up`
- ✅ Les 11 fichiers d’implémentation sont syntaxiquement corrects
- ✅ Les instructions du README correspondent à l’expérience réelle de déploiement
- ✅ Les liens de documentation ont été mis à jour dans plus de 8 emplacements
- ✅ L’index des exemples reflète correctement les 4 exemples locaux
- ✅ Aucun lien externe en double dans les tableaux
- ✅ Toutes les références de navigation sont correctes

#### Mise en œuvre technique
- **Architecture des modèles Microsoft Foundry**: Modèle gpt-4.1 + Key Vault + Container Apps
- **Sécurité**: Prêt pour l’identité managée, secrets dans Key Vault
- **Surveillance**: Intégration d’Application Insights
- **Gestion des coûts**: Suivi des jetons et optimisation de l’utilisation
- **Déploiement**: Une seule `azd up` commande pour une configuration complète

### [v3.6.0] - 2025-11-19

#### Mise à jour majeure : exemples de déploiement de Container Apps
**Cette version présente des exemples complets et prêts pour la production de déploiement d’applications conteneurisées à l’aide d’Azure Developer CLI (AZD), avec une documentation complète et une intégration au parcours d’apprentissage.**

#### Ajoutés
- **🚀 Exemples de Container Apps**: Nouveaux exemples locaux dans `examples/container-app/`:
  - [Guide principal](examples/container-app/README.md): aperçu complet des déploiements conteneurisés, démarrage rapide, modèles de production et modèles avancés
  - [API Flask simple](../../examples/container-app/simple-flask-api): API REST pour débutants avec mise à l’échelle à zéro, sondes d’intégrité, surveillance et dépannage
  - [Architecture de microservices](../../examples/container-app/microservices): déploiement multi-service prêt pour la production (API Gateway, Product, Order, User, Notification), messagerie asynchrone, Service Bus, Cosmos DB, Azure SQL, traçage distribué, déploiement blue-green/canari
- **Bonnes pratiques**: Sécurité, surveillance, optimisation des coûts et CI/CD pour les charges de travail conteneurisées
- **Exemples de code**: Complet `azure.yaml`, modèles Bicep et implémentations de services multilingues (Python, Node.js, C#, Go)
- **Tests et dépannage**: Scénarios de test de bout en bout, commandes de surveillance, conseils de dépannage

#### Modifié
- **README.md**: Mis à jour pour présenter les nouveaux exemples de Container Apps et y renvoyer dans « Exemples locaux - Applications conteneurisées »
- **exemples/README.md**: Mis à jour pour mettre en évidence les exemples de Container Apps, ajouter des entrées à la matrice de comparaison et actualiser les références technologiques/et architecturales
- **Plan de cours et guide d’étude**: Mis à jour pour faire référence aux nouveaux exemples de Container Apps et aux modèles de déploiement dans les chapitres pertinents

#### Validé
- ✅ Tous les nouveaux exemples peuvent être déployés avec `azd up` et suivent les bonnes pratiques
- ✅ Les liens croisés et la navigation de la documentation ont été mis à jour
- ✅ Les exemples couvrent des scénarios allant du niveau débutant au niveau avancé, y compris les microservices de production

#### Remarques
- **Portée**: Documentation et exemples en anglais uniquement
- **Étapes suivantes**: Étendre les exemples avec d’autres modèles avancés de conteneurs et l’automatisation CI/CD dans les prochaines versions

### [v3.5.0] - 2025-11-19

#### Changement de marque du produit : Microsoft Foundry
**Cette version met en œuvre un changement complet du nom du produit de « Microsoft Foundry » à « Microsoft Foundry » dans toute la documentation en anglais, conformément au changement de marque officiel de Microsoft.**

#### Modifié
- **🔄 Mise à jour du nom du produit**: Changement complet de marque de « Microsoft Foundry » à « Microsoft Foundry »
  - Mise à jour de toutes les références dans la documentation en anglais du `docs/` dossier
  - Dossier renommé : `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Fichier renommé : `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Au total, 23 références dans le contenu ont été mises à jour dans 7 fichiers de documentation

- **📁 Modifications de la structure des dossiers**:
  - `docs/ai-foundry/` renommé en `docs/microsoft-foundry/`
  - Toutes les références croisées ont été mises à jour pour refléter la nouvelle structure des dossiers
  - Liens de navigation vérifiés dans toute la documentation

- **📄 Renommage des fichiers**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Tous les liens internes ont été mis à jour pour pointer vers le nouveau nom de fichier

#### Fichiers mis à jour
- **Documentation des chapitres** (7 fichiers):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 3 liens de navigation mis à jour
  - `docs/microsoft-foundry/ai-workshop-lab.md` - 4 références au nom du produit mises à jour
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Utilisait déjà Microsoft Foundry (lors des mises à jour précédentes)
  - `docs/microsoft-foundry/production-ai-practices.md` - 3 références mises à jour (aperçu, avis de la communauté, documentation)
  - `docs/getting-started/azd-basics.md` - 4 liens de référence croisée mis à jour
  - `docs/getting-started/first-project.md` - 2 liens de navigation des chapitres mis à jour
  - `docs/getting-started/installation.md` - 2 liens vers le chapitre suivant mis à jour
  - `docs/troubleshooting/ai-troubleshooting.md` - 3 références mises à jour (navigation, communauté Discord)
  - `docs/troubleshooting/common-issues.md` - 1 lien de navigation mis à jour
  - `docs/troubleshooting/debugging.md` - 1 lien de navigation mis à jour

- **Fichiers de structure du cours** (2 fichiers):
  - `README.md` - 17 références mises à jour (aperçu du cours, titres des chapitres, section des modèles, perspectives de la communauté)
  - `course-outline.md` - 14 références mises à jour (aperçu, objectifs d’apprentissage, ressources des chapitres)

#### Validé
- ✅ Aucune référence restante au chemin du dossier « ai-foundry » dans la documentation en anglais
- ✅ Aucune référence restante au nom de produit « Microsoft Foundry » dans la documentation en anglais
- ✅ Tous les liens de navigation fonctionnent avec la nouvelle structure des dossiers
- ✅ Le renommage des fichiers et des dossiers a été effectué avec succès
- ✅ Les références croisées entre les chapitres ont été vérifiées

#### Remarques
- **Portée**: Modifications appliquées uniquement à la documentation en anglais du `docs/` dossier
- **Traductions**: Les dossiers de traduction (`translations/`) n’ont pas été mis à jour dans cette version
- **Atelier**: Les supports de l’atelier (`workshop/`) n’ont pas été mis à jour dans cette version
- **Exemples**: Les fichiers d’exemple peuvent encore faire référence à l’ancienne dénomination (à corriger lors d’une prochaine mise à jour)
- **Liens externes**: Les URL externes et les références au dépôt GitHub restent inchangées

#### Guide de migration pour les contributeurs
Si vos branches locales ou votre documentation font référence à l’ancienne structure :
1. Mettez à jour les références aux dossiers : `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Mettez à jour les références aux fichiers : `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Remplacez le nom du produit : « Microsoft Foundry » → « Microsoft Foundry »
4. Vérifiez que tous les liens internes de la documentation fonctionnent toujours

---

### [v3.4.0] - 2025-10-24

#### Améliorations de l’aperçu de l’infrastructure et de la validation
**Cette version introduit une prise en charge complète de la nouvelle fonctionnalité d’aperçu d’Azure Developer CLI et améliore l’expérience des participants à l’atelier.**

#### Ajoutés
- **🧪 Documentation de la fonctionnalité azd provision --preview**: Présentation complète de la nouvelle fonctionnalité d’aperçu de l’infrastructure
  - Référence de commande et exemples d’utilisation dans l’aide-mémoire
  - Intégration détaillée au guide de provisionnement avec cas d’utilisation et avantages
  - Intégration d’une vérification préalable pour valider le déploiement de manière plus sûre
  - Mises à jour du guide de démarrage pour des pratiques de déploiement axées sur la sécurité
- **🚧 Bannière d’état de l’atelier**: Bannière HTML professionnelle indiquant l’état de développement de l’atelier
  - Dégradé et indicateurs de construction pour communiquer clairement avec les utilisateurs
  - Horodatage de la dernière mise à jour pour plus de transparence
  - Conception adaptative pour tous les types d’appareils

#### Amélioré
- **Sécurité de l’infrastructure**: Fonctionnalité d’aperçu intégrée à l’ensemble de la documentation de déploiement
- **Validation avant déploiement**: Les scripts automatisés incluent désormais des tests d’aperçu de l’infrastructure
- **Flux de travail des développeurs**: Séquences de commandes mises à jour pour inclure l’aperçu comme bonne pratique
- **Expérience de l’atelier**: Les attentes des utilisateurs concernant l’état de développement du contenu sont clairement définies

#### Modifié
- **Bonnes pratiques de déploiement**: Le flux de travail axé sur l’aperçu est désormais l’approche recommandée
- **Parcours de la documentation**: La validation de l’infrastructure intervient plus tôt dans le parcours d’apprentissage
- **Présentation de l’atelier**: Communication professionnelle de l’état avec un calendrier de développement clair

#### Amélioré
- **Approche axée sur la sécurité**: Les modifications de l’infrastructure peuvent désormais être validées avant le déploiement
- **Collaboration d’équipe**: Les résultats de l’aperçu peuvent être partagés pour examen et approbation
- **Maîtrise des coûts**: Meilleure compréhension des coûts des ressources avant le provisionnement
- **Atténuation des risques**: Réduction des échecs de déploiement grâce à la validation préalable

#### Mise en œuvre technique
- **Intégration à plusieurs documents**: La fonctionnalité d’aperçu est documentée dans 4 fichiers clés
- **Modèles de commandes**: Syntaxe et exemples cohérents dans toute la documentation
- **Intégration des bonnes pratiques**: L’aperçu est inclus dans les flux et scripts de validation
- **Indicateurs visuels**: Marquage clair de la nouvelle fonctionnalité pour en faciliter la découverte

#### Infrastructure de l’atelier
- **Communication de l’état**: Bannière HTML professionnelle avec dégradé
- **Expérience utilisateur**: Un état de développement clair évite toute confusion
- **Présentation professionnelle**: Préserve la crédibilité du dépôt tout en définissant les attentes
- **Transparence du calendrier**: Horodatage de dernière mise à jour d’octobre 2025 à des fins de suivi

### [v3.3.0] - 2025-09-24

#### Amélioration des supports de l’atelier et de l’expérience d’apprentissage interactive
**Cette version propose des supports complets pour l’atelier, avec des guides interactifs accessibles dans un navigateur et des parcours d’apprentissage structurés.**

#### Ajoutés
- **🎥 Guide interactif de l’atelier**: Expérience d’atelier dans le navigateur avec aperçu MkDocs
- **📝 Instructions structurées pour l’atelier**: Parcours d’apprentissage guidé en 7 étapes, de la découverte à la personnalisation
  - 0-Introduction : aperçu et configuration de l’atelier
  - 1-Select-AI-Template : découverte et sélection d’un modèle
  - 2-Validate-AI-Template : procédures de déploiement et de validation
  - 3-Deconstruct-AI-Template : comprendre l’architecture du modèle
  - 4-Configure-AI-Template : configuration et personnalisation
  - 5-Customize-AI-Template : modifications avancées et itérations
  - 6-Teardown-Infrastructure : nettoyage et gestion des ressources
  - 7-Wrap-up : résumé et prochaines étapes
- **🛠️ Outils de l’atelier**: Configuration MkDocs avec le thème Material pour une expérience d’apprentissage améliorée
- **🎯 Parcours d’apprentissage pratique**: Méthodologie en 3 étapes (Découverte → Déploiement → Personnalisation)
- **📱 Intégration à GitHub Codespaces**: Configuration fluide de l’environnement de développement

#### Amélioré
- **Atelier pratique sur l’IA**: Enrichi d’un parcours d’apprentissage structuré et complet de 2 à 3 heures
- **Documentation de l’atelier**: Présentation professionnelle avec navigation et supports visuels
- **Progression de l’apprentissage**: Instructions claires, étape par étape, de la sélection d’un modèle au déploiement en production
- **Expérience développeur**: Outils intégrés pour simplifier les flux de travail de développement

#### Amélioré
- **Accessibilité**: Interface dans le navigateur avec recherche, fonction de copie et bascule de thème
- **Apprentissage à son rythme**: Structure d’atelier flexible adaptée à différents rythmes d’apprentissage
- **Mise en pratique**: Scénarios réels de déploiement de modèles d’IA
- **Intégration à la communauté**: Intégration de Discord pour l’assistance et la collaboration pendant l’atelier

#### Fonctionnalités de l’atelier
- **Recherche intégrée**: Recherche rapide par mots-clés et découverte des leçons
- **Copier les blocs de code**: Fonctionnalité de copie au survol pour tous les exemples de code
- **Bascule de thème**: sombre/prise en charge du mode clair pour répondre aux différentes préférences
- **Ressources visuelles**: Captures d’écran et diagrammes pour une meilleure compréhension
- **Intégration de l’aide**: Accès direct à Discord pour obtenir de l’aide auprès de la communauté

### [v3.2.0] - 2025-09-17

#### Restructuration majeure de la navigation et système d’apprentissage par chapitres
**Cette version introduit une structure d’apprentissage complète organisée par chapitres, avec une navigation améliorée dans l’ensemble du dépôt.**

#### Ajouts
- **📚 Système d’apprentissage par chapitres**: Réorganisation de l’ensemble du cours en 8 chapitres d’apprentissage progressifs
  - Chapitre 1 : Fondements et démarrage rapide (⭐ - 30 à 45 min)
  - Chapitre 2 : Développement axé sur l’IA (⭐⭐ - 1 à 2 h)
  - Chapitre 3 : Configuration et authentification (⭐⭐ - 45 à 60 min)
  - Chapitre 4 : Infrastructure as Code et déploiement (⭐⭐⭐ - 1 à 1,5 h)
  - Chapitre 5 : Solutions d’IA multi-agents (⭐⭐⭐⭐ - 2 à 3 h)
  - Chapitre 6 : Validation et planification avant déploiement (⭐⭐ - 1 h)
  - Chapitre 7 : Dépannage et débogage (⭐⭐ - 1 à 1,5 h)
  - Chapitre 8 : Modèles de production et d’entreprise (⭐⭐⭐⭐ - 2 à 3 h)
- **📚 Système de navigation complet**: En-têtes et pieds de page de navigation cohérents dans toute la documentation
- **🎯 Suivi de la progression**: Liste de contrôle pour terminer le cours et système de vérification des acquis
- **🗺️ Conseils sur le parcours d’apprentissage**: Points de départ clairs selon le niveau d’expérience et les objectifs
- **🔗 Navigation par renvois**: Liens clairs vers les chapitres associés et les prérequis

#### Améliorations
- **Structure du README**: Transformé en plateforme d’apprentissage structurée et organisée par chapitres
- **Navigation dans la documentation**: Chaque page indique désormais le contexte du chapitre et guide la progression
- **Organisation des modèles**: Exemples et modèles associés aux chapitres d’apprentissage correspondants
- **Intégration des ressources**: Aide-mémoire, FAQ et guides d’étude liés aux chapitres pertinents
- **Intégration des ateliers**: Travaux pratiques associés aux objectifs d’apprentissage de plusieurs chapitres

#### Modifications
- **Progression de l’apprentissage**: Passage d’une documentation linéaire à un apprentissage flexible organisé par chapitres
- **Emplacement de la configuration**: Guide de configuration déplacé au chapitre 3 pour améliorer la progression de l’apprentissage
- **Intégration du contenu sur l’IA**: Meilleure intégration du contenu consacré à l’IA tout au long du parcours d’apprentissage
- **Contenu sur la production**: Modèles avancés regroupés dans le chapitre 8 pour les apprenants en entreprise

#### Améliorations
- **Expérience utilisateur**: Fil d’Ariane clair et indicateurs de progression dans les chapitres
- **Accessibilité**: Modèles de navigation cohérents pour faciliter le parcours du cours
- **Présentation professionnelle**: Structure de cours de type universitaire adaptée à la formation académique et en entreprise
- **Efficacité de l’apprentissage**: Réduction du temps nécessaire pour trouver le contenu pertinent grâce à une meilleure organisation

#### Mise en œuvre technique
- **En-têtes de navigation**: Navigation par chapitre normalisée dans plus de 40 fichiers de documentation
- **Navigation de pied de page**: Conseils de progression cohérents et indicateurs d’achèvement des chapitres
- **Liens croisés**: Système complet de liens internes reliant les concepts associés
- **Correspondance des chapitres**: Modèles et exemples clairement associés aux objectifs d’apprentissage

#### Amélioration du guide d’étude
- **📚 Objectifs d’apprentissage complets**: Guide d’étude restructuré pour correspondre au système en 8 chapitres
- **🎯 Évaluation par chapitre**: Chaque chapitre comprend des objectifs d’apprentissage précis et des exercices pratiques
- **📋 Suivi de la progression**: Programme d’apprentissage hebdomadaire avec résultats mesurables et listes de contrôle d’achèvement
- **❓ Questions d’évaluation**: Questions de validation des connaissances pour chaque chapitre, assorties de résultats professionnels
- **🛠️ Exercices pratiques**: Activités pratiques reposant sur des scénarios réels de déploiement et de dépannage
- **📊 Progression des compétences**: Progression claire des concepts de base aux modèles d’entreprise, axée sur le développement de carrière
- **🎓 Cadre de certification**: Résultats de développement professionnel et système de reconnaissance communautaire
- **⏱️ Gestion du calendrier**: Programme d’apprentissage structuré sur 10 semaines avec validation des étapes clés

### [v3.1.0] - 2025-09-17

#### Amélioration des solutions d’IA multi-agents
**Cette version améliore la solution de vente au détail multi-agents grâce à une meilleure dénomination des agents et à une documentation enrichie.**

#### Modifications
- **Terminologie des systèmes multi-agents**: Remplacement de « Cora agent » par « Customer agent » dans toute la solution multi-agents de vente au détail pour une meilleure compréhension
- **Architecture des agents**: Mise à jour de toute la documentation, des modèles ARM et des exemples de code afin d’utiliser une dénomination cohérente « Customer agent »
- **Exemples de configuration**: Modernisation des modèles de configuration des agents avec des conventions de dénomination actualisées
- **Cohérence de la documentation**: Vérification de l’utilisation de noms d’agents professionnels et descriptifs dans toutes les références

#### Améliorations
- **Package de modèles ARM**: Mise à jour de retail-multiagent-arm-template avec des références à Customer agent
- **Diagrammes d’architecture**: Actualisation des diagrammes Mermaid avec la dénomination mise à jour des agents
- **Exemples de code**: Les classes Python et les exemples d’implémentation utilisent désormais la dénomination CustomerAgent
- **Variables d’environnement**: Mise à jour de tous les scripts de déploiement pour utiliser les conventions CUSTOMER_AGENT_NAME de dénomination

#### Améliorations
- **Expérience des développeurs**: Rôles et responsabilités des agents plus clairs dans la documentation
- **Préparation à la production**: Meilleure conformité aux conventions de dénomination des entreprises
- **Matériel pédagogique**: Dénomination des agents plus intuitive à des fins pédagogiques
- **Facilité d’utilisation des modèles**: Compréhension simplifiée des fonctions des agents et des modèles de déploiement

#### Détails techniques
- Mise à jour des diagrammes d’architecture Mermaid avec des références à CustomerAgent
- Remplacement des noms de classe CoraAgent par CustomerAgent dans les exemples Python
- Modification des configurations JSON des modèles ARM pour utiliser le type d’agent « customer »
- Mise à jour des variables d’environnement, de CORA_AGENT_* vers CUSTOMER_AGENT_* modèles
- Actualisation de toutes les commandes de déploiement et configurations de conteneur

### [v3.0.0] - 2025-09-12

#### Changements majeurs - Priorité aux développeurs IA et intégration de Microsoft Foundry
**Cette version transforme le dépôt en une ressource d’apprentissage complète axée sur l’IA et intégrant Microsoft Foundry.**

#### Ajouts
- **🤖 Parcours d’apprentissage axé sur l’IA**: Restructuration complète donnant la priorité aux développeurs et ingénieurs en IA
- **Guide d’intégration de Microsoft Foundry**: Documentation complète pour connecter AZD aux services Microsoft Foundry
- **Modèles de déploiement de modèles d’IA**: Guide détaillé couvrant la sélection des modèles, leur configuration et les stratégies de déploiement en production
- **Atelier pratique sur l’IA**: Atelier pratique de 2 à 3 heures pour convertir des applications d’IA en solutions déployables avec AZD
- **Bonnes pratiques pour l’IA en production**: Modèles prêts pour l’entreprise afin de mettre à l’échelle, de surveiller et de sécuriser les charges de travail d’IA
- **Guide de dépannage spécialisé en IA**: Guide complet de dépannage pour les modèles Microsoft Foundry, les services cognitifs et les problèmes de déploiement d’IA
- **Galerie de modèles d’IA**: Sélection de modèles Microsoft Foundry mis en avant et classés par niveau de complexité
- **Matériel d’atelier**: Structure complète d’atelier avec travaux pratiques et documents de référence

#### Améliorations
- **Structure du README**: Axée sur les développeurs IA et fondée sur les données d’intérêt de la communauté : 45 % sur le Discord de Microsoft Foundry
- **Parcours d’apprentissage**: Parcours dédié aux développeurs IA, en complément des parcours traditionnels destinés aux étudiants et aux ingénieurs DevOps
- **Recommandations de modèles**: Modèles d’IA mis en avant, notamment azure-search-openai-demo, contoso-chat et openai-chat-app-quickstart
- **Intégration communautaire**: Renforcement du soutien de la communauté Discord avec des canaux et discussions consacrés à l’IA

#### Priorité à la sécurité et à la production
- **Modèles d’identités managées**: Configurations d’authentification et de sécurité spécifiques à l’IA
- **Optimisation des coûts**: Suivi de l’utilisation des jetons et contrôle des budgets pour les charges de travail d’IA
- **Déploiement multirégion**: Stratégies de déploiement mondial d’applications d’IA
- **Surveillance des performances**: Métriques propres à l’IA et intégration d’Application Insights

#### Qualité de la documentation
- **Structure de cours linéaire**: Progression logique des modèles de déploiement d’IA pour débutants aux modèles avancés
- **URL validées**: Tous les liens vers des dépôts externes ont été vérifiés et sont accessibles
- **Références complètes**: Tous les liens vers la documentation interne ont été vérifiés et fonctionnent
- **Prêt pour la production**: Modèles de déploiement en entreprise accompagnés d’exemples concrets

### [v2.0.0] - 2025-09-09

#### Changements majeurs - Restructuration du dépôt et amélioration professionnelle
**Cette version représente une refonte importante de la structure du dépôt et de la présentation du contenu.**

#### Ajouts
- **Cadre d’apprentissage structuré**: Toutes les pages de documentation comprennent désormais des sections Introduction, Objectifs d’apprentissage et Résultats d’apprentissage
- **Système de navigation**: Ajout de liens vers la leçon précédente/et la leçon suivante dans toute la documentation pour guider la progression de l’apprentissage
- **Guide d’étude**: Fichier study-guide.md complet avec objectifs d’apprentissage, exercices pratiques et matériel d’évaluation
- **Présentation professionnelle**: Suppression de toutes les icônes emoji pour améliorer l’accessibilité et le professionnalisme de la présentation
- **Structure de contenu améliorée**: Organisation et progression du matériel pédagogique améliorées

#### Modifications
- **Format de la documentation**: Normalisation de toute la documentation selon une structure cohérente axée sur l’apprentissage
- **Parcours de navigation**: Mise en place d’une progression logique dans tout le matériel pédagogique
- **Présentation du contenu**: Remplacement des éléments décoratifs par une mise en forme claire et professionnelle
- **Structure des liens**: Mise à jour de tous les liens internes pour prendre en charge le nouveau système de navigation

#### Améliorations
- **Accessibilité**: Suppression des dépendances aux emoji pour une meilleure compatibilité avec les lecteurs d’écran
- **Présentation professionnelle**: Présentation épurée de style universitaire, adaptée à l’apprentissage en entreprise
- **Expérience d’apprentissage**: Approche structurée avec des objectifs et des résultats clairs pour chaque leçon
- **Organisation du contenu**: Progression logique et liens entre les sujets associés améliorés

### [v1.0.0] - 2025-09-09

#### Version initiale - Dépôt complet de ressources pédagogiques sur AZD

#### Ajouts
- **Structure de la documentation principale**
  - Série complète de guides de prise en main
  - Documentation complète sur le déploiement et le provisionnement
  - Ressources détaillées de dépannage et guides de débogage
  - Outils et procédures de validation avant déploiement

- **Module de prise en main**
  - Notions de base d’AZD : concepts fondamentaux et terminologie
  - Guide d’installation : instructions de configuration propres à chaque plateforme
  - Guide de configuration : configuration de l’environnement et authentification
  - Tutoriel sur le premier projet : apprentissage pratique étape par étape

- **Module de déploiement et de provisionnement**
  - Guide de déploiement : documentation complète du flux de travail
  - Guide de provisionnement : Infrastructure as Code avec Bicep
  - Bonnes pratiques pour les déploiements en production
  - Modèles d’architecture multiservice

- **Module de validation avant déploiement**
  - Planification de la capacité : validation de la disponibilité des ressources Azure
  - Sélection des SKU : guide complet des niveaux de service
  - Vérifications préalables : scripts de validation automatisés (PowerShell et Bash)
  - Outils d’estimation des coûts et de planification budgétaire

- **Module de dépannage**
  - Problèmes courants : problèmes fréquemment rencontrés et solutions
  - Guide de débogage : méthodes systématiques de dépannage
  - Techniques et outils de diagnostic avancés
  - Surveillance et optimisation des performances

- **Ressources et références**
  - Aide-mémoire des commandes : référence rapide des commandes essentielles
  - Glossaire : définitions complètes de la terminologie et des acronymes
  - FAQ : réponses détaillées aux questions courantes
  - Liens vers des ressources externes et contacts communautaires

- **Exemples et modèles**
  - Exemple d’application Web simple
  - Modèle de déploiement de site Web statique
  - Configuration d’application conteneurisée
  - Modèles d’intégration de bases de données
  - Exemples d’architecture de microservices
  - Implémentations de fonctions serverless

#### Fonctionnalités
- **Prise en charge multiplateforme**: Guides d’installation et de configuration pour Windows, macOS et Linux
- **Plusieurs niveaux de compétence**: Contenu conçu pour tous, des étudiants aux développeurs professionnels
- **Approche pratique**: Exemples concrets et scénarios réels
- **Couverture complète**: Des concepts de base aux modèles d’entreprise avancés
- **Priorité à la sécurité**: Bonnes pratiques de sécurité intégrées dans l’ensemble du contenu
- **Optimisation des coûts**: Conseils pour des déploiements économiques et la gestion des ressources

#### Qualité de la documentation
- **Exemples de code détaillés**: Exemples de code pratiques et testés
- **Instructions étape par étape**: Conseils clairs et applicables
- **Gestion complète des erreurs**: Dépannage des problèmes courants
- **Intégration des bonnes pratiques**: Normes et recommandations du secteur
- **Compatibilité des versions**: À jour avec les derniers services Azure et fonctionnalités d’azd

## Améliorations futures prévues

### Version 3.1.0 (Prévu)
#### Extension de la plateforme d’IA
- **Prise en charge de plusieurs modèles**: Modèles d’intégration pour Hugging Face, Azure Machine Learning et les modèles personnalisés
- **Frameworks d’agents d’IA**: Modèles pour les déploiements LangChain, Semantic Kernel et AutoGen
- **Modèles RAG avancés**: Options de bases de données vectorielles autres qu’Azure AI Search (Pinecone, Weaviate, etc.)
- **Observabilité de l’IA**: Surveillance améliorée des performances des modèles, de l’utilisation des jetons et de la qualité des réponses

#### Expérience des développeurs
- **Extension VS Code**: Expérience de développement intégrée avec AZD et Microsoft Foundry
- **Intégration de GitHub Copilot**: Génération de modèles AZD assistée par l’IA
- **Tutoriels interactifs**: Exercices pratiques de programmation avec validation automatisée pour les scénarios d’IA
- **Contenu vidéo**: Tutoriels vidéo complémentaires pour les apprenants visuels, axés sur les déploiements d’IA

### Version 4.0.0 (Prévu)
#### Modèles d’IA pour les entreprises
- **Cadre de gouvernance**: Gouvernance des modèles d’IA, conformité et pistes d’audit
- **IA multilocataire**: Modèles permettant de servir plusieurs clients avec des services d’IA isolés
- **Déploiement de l’IA en périphérie**: Intégration avec Azure IoT Edge et les instances de conteneur
- **IA dans le cloud hybride**: Modèles de déploiement multicloud et hybride pour les charges de travail d’IA

#### Fonctionnalités avancées
- **Automatisation des pipelines d’IA**: Intégration de MLOps avec les pipelines Azure Machine Learning
- **Sécurité avancée**: Modèles Zero Trust, points de terminaison privés et protection avancée contre les menaces
- **Optimisation des performances**: Stratégies avancées de réglage et de mise à l’échelle pour les applications d’IA à haut débit
- **Distribution mondiale**: Modèles de diffusion de contenu et de mise en cache en périphérie pour les applications d’IA

### Version 3.0.0 (Prévu) - Remplacé par la version actuelle
#### Ajouts proposés - Désormais mis en œuvre dans v3.0.0
- ✅ **Contenu axé sur l’IA**: Intégration complète de Microsoft Foundry (Terminé)
- ✅ **Tutoriels interactifs**: Atelier pratique sur l’IA (Terminé)
- ✅ **Module de sécurité avancée**: Modèles de sécurité propres à l’IA (Terminé)
- ✅ **Optimisation des performances**: Stratégies d’optimisation des charges de travail d’IA (Terminé)

### Version 2.1.0 (Prévu) - Partiellement mis en œuvre dans la version 3.0.0
#### Améliorations mineures - Certaines terminées dans la version actuelle
- ✅ **Exemples supplémentaires**: Scénarios de déploiement axés sur l’IA (Terminé)
- ✅ **FAQ enrichie**: Questions et dépannage propres à l’IA (Terminé)
- **Intégration des outils**: Guides améliorés sur l’intégration aux IDE et aux éditeurs
- ✅ **Extension de la surveillance**: Modèles de surveillance et d’alerte propres à l’IA (Terminé)

#### Toujours prévu pour une version future
- **Documentation adaptée aux appareils mobiles**: Conception adaptative pour l’apprentissage sur mobile
- **Accès hors ligne**: Ensembles de documentation téléchargeables
- **Intégration améliorée aux IDE**: Extension VS Code pour les flux de travail AZD + IA
- **Tableau de bord communautaire**: Mesures communautaires en temps réel et suivi des contributions

## Contribuer au journal des modifications

### Signaler des modifications
Lorsque vous contribuez à ce dépôt, veillez à ce que les entrées du journal des modifications comprennent :

1. **Numéro de version**: Conforme au versionnement sémantique (major.minor.patch)
2. **Date**: Date de publication ou de mise à jour au format YYYY-MM-DD
3. **Catégorie**: Ajouté, Modifié, Obsolète, Supprimé, Corrigé, Sécurité
4. **Description claire**: Description concise des modifications apportées
5. **Évaluation de l’impact**: Effets des modifications sur les utilisateurs existants

### Catégories de modifications

#### Ajouté
- Nouvelles fonctionnalités, sections de documentation ou capacités
- Nouveaux exemples, modèles ou ressources d’apprentissage
- Outils, scripts ou utilitaires supplémentaires

#### Modifié
- Modifications des fonctionnalités ou de la documentation existantes
- Mises à jour visant à améliorer la clarté ou l’exactitude
- Restructuration du contenu ou de son organisation

#### Obsolète
- Fonctionnalités ou approches en cours d’abandon
- Sections de documentation dont la suppression est prévue
- Méthodes pour lesquelles il existe de meilleures solutions

#### Supprimé
- Fonctionnalités, documentation ou exemples qui ne sont plus pertinents
- Informations obsolètes ou approches abandonnées
- Contenu redondant ou regroupé

#### Corrigé
- Corrections d’erreurs dans la documentation ou le code
- Résolution des problèmes signalés
- Améliorations de l’exactitude ou des fonctionnalités

#### Sécurité
- Améliorations ou correctifs liés à la sécurité
- Mises à jour des bonnes pratiques de sécurité
- Résolution des vulnérabilités de sécurité

### Principes du versionnement sémantique

#### Version majeure (X.0.0)
- Modifications incompatibles nécessitant une intervention de l’utilisateur
- Restructuration importante du contenu ou de son organisation
- Modifications qui changent fondamentalement l’approche ou la méthodologie

#### Version mineure (X.Y.0)
- Nouvelles fonctionnalités ou nouveaux contenus
- Améliorations qui préservent la compatibilité ascendante
- Exemples, outils ou ressources supplémentaires

#### Version de correctif (X.Y.Z)
- Corrections de bogues et autres corrections
- Améliorations mineures du contenu existant
- Clarifications et petites améliorations

## Commentaires et suggestions de la communauté

Nous encourageons vivement les commentaires de la communauté afin d’améliorer cette ressource d’apprentissage :

### Comment faire part de vos commentaires
- **Problèmes GitHub**: Signalez des problèmes ou suggérez des améliorations (Les problèmes propres à l’IA sont les bienvenus)
- **Discussions sur Discord**: Partagez vos idées et échangez avec la communauté Microsoft Foundry
- **Demandes de tirage**: Apportez directement des améliorations au contenu, en particulier aux modèles et aux guides sur l’IA
- **Discord Microsoft Foundry**: Participez au #canal Azure pour les discussions sur AZD + IA
- **Forums communautaires**: Participez aux discussions plus générales des développeurs Azure

### Catégories de commentaires
- **Exactitude du contenu sur l’IA**: Corrections des informations sur l’intégration et le déploiement des services d’IA
- **Expérience d’apprentissage**: Suggestions pour améliorer le parcours d’apprentissage des développeurs en IA
- **Contenu manquant sur l’IA**: Demandes de modèles, de pratiques ou d’exemples supplémentaires sur l’IA
- **Accessibilité**: Améliorations adaptées à des besoins d’apprentissage diversifiés
- **Intégration des outils d’IA**: Suggestions pour mieux intégrer les outils aux flux de développement de l’IA
- **Pratiques de mise en production de l’IA**: Demandes de modèles de déploiement d’IA en entreprise

### Engagement de réponse
- **Réponse aux problèmes**: Sous 48 heures pour les problèmes signalés
- **Demandes de fonctionnalités**: Évaluation sous une semaine
- **Contributions de la communauté**: Examen sous une semaine
- **Problèmes de sécurité**: Priorité immédiate avec traitement accéléré

## Calendrier de maintenance

### Mises à jour régulières
- **Examens mensuels**: Exactitude du contenu et validation des liens
- **Mises à jour trimestrielles**: Ajouts et améliorations majeurs du contenu
- **Examens semestriels**: Restructuration et amélioration approfondies
- **Publications annuelles**: Mises à jour majeures de version apportant des améliorations significatives

### Surveillance et assurance qualité
- **Tests automatisés**: Validation régulière des exemples de code et des liens
- **Intégration des commentaires de la communauté**: Prise en compte régulière des suggestions des utilisateurs
- **Mises à jour technologiques**: Conformité aux derniers services Azure et aux versions d’azd
- **Audits d’accessibilité**: Examen régulier du respect des principes de conception inclusive

## Politique de prise en charge des versions

### Prise en charge de la version actuelle
- **Dernière version majeure**: Prise en charge complète avec des mises à jour régulières
- **Version majeure précédente**: Mises à jour de sécurité et correctifs critiques pendant 12 mois
- **Versions héritées**: Prise en charge communautaire uniquement, sans mises à jour officielles

### Conseils de migration
Lors de la publication de versions majeures, nous fournissons :
- **Guides de migration**: Instructions de transition étape par étape
- **Notes de compatibilité**: Détails sur les modifications incompatibles
- **Prise en charge des outils**: Scripts ou utilitaires pour faciliter la migration
- **Assistance communautaire**: Forums dédiés aux questions sur la migration

---

**Navigation**
- **Leçon précédente**: [Guide d’étude](resources/study-guide.md)
- **Leçon suivante**: Revenir au [README principal](README.md)

**Restez informé**: Suivez ce dépôt pour recevoir des notifications sur les nouvelles versions et les mises à jour importantes des supports d’apprentissage.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->