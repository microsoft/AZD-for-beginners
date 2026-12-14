# Guide d’étude - Objectifs d’apprentissage complets

**Navigation dans le parcours d’apprentissage**
- **📚 Accueil du cours**: [AZD pour les débutants](../README.md)
- **📖 Commencer l’apprentissage**: [Chapitre 1 : Fondements et démarrage rapide](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Suivi de la progression**: [Achèvement du cours](../README.md#-course-completion--certification)

## Introduction

Ce guide d’étude complet présente des objectifs d’apprentissage structurés, des concepts clés, des exercices pratiques et du matériel d’évaluation pour vous aider à maîtriser Azure Developer CLI (azd). Utilisez ce guide pour suivre votre progression et vous assurer d’avoir couvert tous les sujets essentiels.

## Objectifs d’apprentissage

À l’issue de ce guide d’étude, vous pourrez :
- Maîtriser tous les concepts fondamentaux et avancés d’Azure Developer CLI
- Acquérir des compétences pratiques pour déployer et gérer des applications Azure
- Gagner en assurance dans le dépannage et l’optimisation des déploiements
- Comprendre les pratiques de déploiement prêtes pour la production et les considérations de sécurité

## Résultats d’apprentissage

Après avoir terminé toutes les sections de ce guide d’étude, vous serez en mesure de :
- Concevoir, déployer et gérer des architectures d’application complètes à l’aide d’azd
- Mettre en œuvre des stratégies complètes de supervision, de sécurité et d’optimisation des coûts
- Résoudre de façon autonome des problèmes de déploiement complexes
- Créer des modèles personnalisés et contribuer à la communauté azd

## Parcours d’apprentissage en 8 chapitres

Utilisez le [compte rendu de validation de l’exemple daté](../examples/VALIDATION.md) en parallèle de
ce guide. La référence de décembre est **azd 1.40.2**; ; la version minimale du bundle Foundry est
**1.37.0** et cela ne signifie pas qu’il s’agit de la dernière version. Un test de fumée est une vérification rapide
d’un service réel en cours d’exécution, par exemple de sa réponse de contrôle d’état. Une compilation réussie
ne prouve pas à elle seule que le service est déployé ou fonctionne.

Commencez par le [parcours d’apprentissage de l’application locale](../examples/README.md#recommended-learning-path).
Utilisez des données d’entrée générées et l’authentification par identité Microsoft Entra, et non des clés API enregistrées
ni de vraies données client. Le modèle de base pour le commerce de détail et les projets externes ont
des limites distinctes concernant l’implémentation, le réseau des packages et le déploiement ; appuyez-vous sur leurs
éléments de preuve consignés pour choisir un exercice, plutôt que de supposer que chaque exemple est
prêt à être exécuté tel quel.

### Chapitre 1 : Fondements et démarrage rapide (Semaine 1)
**Durée**: 75 à 120 minutes, premier déploiement compris | **Complexité**: ⭐

#### Objectifs d’apprentissage
- Comprendre les concepts fondamentaux et la terminologie d’Azure Developer CLI
- Installer et configurer AZD avec succès sur votre plateforme de développement
- Déployer votre première application à l’aide d’un modèle existant
- Maîtriser l’interface de ligne de commande AZD

#### Concepts clés à maîtriser
- Structure et composants d’un projet AZD (azure.yaml, infra/, src/)
- Flux de déploiement basés sur des modèles
- Notions de base sur la configuration des environnements
- Gestion des groupes de ressources et des abonnements

#### Exercices pratiques
1. **Vérification de l’installation**: Installez AZD et vérifiez avec `azd version`
2. **Premier déploiement**: Déployez [l’API Flask locale](../../../examples/container-app/simple-flask-api) et vérifiez son état de santé et ses réponses CRUD ; ne partez pas des anciens modèles de liste de tâches
3. **Configuration de l’environnement**: Configurez les variables de votre premier environnement
4. **Exploration des ressources**: Parcourez les ressources déployées dans le portail Azure
5. **Environnement de développement**: Vérifiez `azd version` dans le [conteneur de développement](../docs/chapter-01-foundation/dev-containers.md); distinguez la réussite de la création de l’image de la configuration post-création et du démarrage interactif
6. **Vérification du nettoyage**: Consultez `azd down` pour l’environnement sélectionné et confirmez que ses ressources disparaissent ; ne purgez ni ne supprimez automatiquement les projets réutilisés

#### Questions d’évaluation
- Quels sont les composants essentiels d’un projet AZD ?
- Comment initialiser un nouveau projet à partir d’un modèle ?
- Quelle est la différence entre `azd up` et `azd deploy`?
- Comment gérer plusieurs environnements avec AZD ?

---

### Chapitre 2 : Développement axé sur l’IA (Semaine 2)
**Durée**: 4 à 5 heures, atelier compris | **Complexité**: ⭐⭐

#### Objectifs d’apprentissage
- Intégrer les services Microsoft Foundry aux flux de travail AZD
- Utiliser le bundle GA `microsoft.foundry` avec AZD 1.37.0 ou version ultérieure pour le développement d’agents hébergés
- Déployer et configurer des applications optimisées par l’IA
- Comprendre le RAG (génération augmentée par récupération) et ses modèles d’implémentation
- Gérer le déploiement et la mise à l’échelle des modèles d’IA

#### Concepts clés à maîtriser
- Intégration du service Microsoft Foundry Models et gestion des API
- Configuration d’AI Search et indexation vectorielle
- Stratégies de déploiement des modèles et planification de la capacité
- Supervision des applications d’IA et optimisation des performances
- Local Agent Inspector par opposition aux traces cloud, au déploiement du code source et aux ressources d’évaluation dans le contrôle de version

#### Exercices pratiques
1. **Chat sans mot de passe**: Suivez [l’interface CLI de chat locale](../../../examples/azure-openai-chat) pour provisionner ses ressources dédiées et vérifier une réponse synthétique ainsi que l’historique des conversations
2. **Projet RAG facultatif**: Consultez [le plan de déploiement Search + OpenAI](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) avant d’indexer des documents générés ; la compilation de l’image du serveur principal ne certifie pas l’application complète
3. **Configuration des modèles**: Configurez plusieurs modèles d’IA pour différents usages
4. **Supervision de l’IA**: Mettez en œuvre Application Insights pour les charges de travail d’IA
5. **Agent hébergé GA**: Suivez [le guide pas à pas sur les agents hébergés](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); comparez les réponses locales et cloud, examinez un résultat d’évaluation et vérifiez qui est responsable du nettoyage

#### Questions d’évaluation
- Comment configurer les services Microsoft Foundry Models dans un modèle AZD ?
- Quels sont les composants clés d’une architecture RAG ?
- Comment gérer la capacité et la mise à l’échelle des modèles d’IA ?
- Quelles métriques de supervision sont importantes pour les applications d’IA ?
- Quelles extensions sont incluses dans `microsoft.foundry`et pourquoi les évaluations sont-elles installées séparément ?
- Pourquoi les tests d’agents locaux entraînent-ils toujours des frais liés aux modèles Azure ?
- Que laisse `azd down` lorsque vous réutilisez un projet Foundry existant ?
- Pourquoi le bon fonctionnement d’une interface CLI de chat locale ne prouve-t-il pas qu’une application d’agent hébergé ou RAG a été déployée ?

---

### Chapitre 3 : Configuration et authentification (Semaine 3)
**Durée**: 90 à 150 minutes, exercices d’intégration compris | **Complexité**: ⭐⭐

#### Objectifs d’apprentissage
- Maîtriser les stratégies de configuration et de gestion des environnements
- Mettre en œuvre des modèles d’authentification sécurisés et une identité managée
- Organiser les ressources à l’aide de conventions de nommage appropriées
- Configurer des déploiements multi-environnements (dev, staging, prod)

#### Concepts clés à maîtriser
- Hiérarchie des environnements et priorité des paramètres de configuration
- Authentification par identité managée et principal de service
- Intégration de Key Vault pour la gestion des secrets
- Gestion des paramètres propres à chaque environnement

#### Exercices pratiques
1. **Configuration multi-environnements**: Configurez les environnements dev, staging et prod
2. **Configuration de la sécurité**: Mettez en œuvre l’authentification par identité managée
3. **Gestion des secrets**: Intégrez Azure Key Vault pour les données sensibles
4. **Gestion des paramètres**: Créez des configurations propres à chaque environnement

#### Questions d’évaluation
- Comment configurer différents environnements avec AZD ?
- Quels sont les avantages de l’identité managée par rapport aux principaux de service ?
- Comment gérer les secrets d’application de manière sécurisée ?
- Quelle est la hiérarchie de configuration dans AZD ?

---

### Chapitre 4 : Infrastructure en tant que code et déploiement (Semaines 4 à 5)
**Durée**: 2 à 3 heures de lecture ; prévoyez du temps supplémentaire pour le déploiement | **Complexité**: ⭐⭐⭐

#### Objectifs d’apprentissage
- Créer et personnaliser des modèles d’infrastructure Bicep
- Mettre en œuvre des modèles et flux de déploiement avancés
- Comprendre les stratégies de provisionnement des ressources
- Concevoir des architectures évolutives à plusieurs services

- Déployer des applications conteneurisées avec Azure Container Apps et AZD


#### Concepts clés à maîtriser
- Structure des modèles Bicep et bonnes pratiques
- Dépendances entre ressources et ordre de déploiement
- Fichiers de paramètres et modularité des modèles
- Hooks personnalisés et automatisation du déploiement
- Modèles de déploiement d’applications conteneurisées (démarrage rapide, production, microservices)

#### Exercices pratiques
1. **Création d’un modèle personnalisé**: Créez un modèle d’application à plusieurs services
2. **Maîtrise de Bicep**: Créez des composants d’infrastructure modulaires et réutilisables
3. **Automatisation du déploiement**: Mettez en œuvre des hooks de pré-/et de post-déploiement
4. **Conception de l’architecture**: Déployez une architecture complexe de microservices
5. **Déploiement d’applications conteneurisées**: Déployez les exemples [Simple Flask API](../../../examples/container-app/simple-flask-api) et [Microservices Architecture](../../../examples/container-app/microservices) avec AZD

#### Questions d’évaluation
- Comment créer des modèles Bicep personnalisés pour AZD ?
- Quelles sont les bonnes pratiques pour organiser le code d’infrastructure ?
- Comment gérer les dépendances entre ressources dans les modèles ?
- Quels modèles de déploiement permettent des mises à jour sans interruption ?

---

### Chapitre 5 : Solutions d’IA multi-agents (Semaines 6 à 7)
**Durée**: 2 à 3 heures | **Complexité**: ⭐⭐⭐⭐

#### Objectifs d’apprentissage
- Concevoir et mettre en œuvre des architectures d’IA multi-agents
- Orchestrer la coordination et la communication entre agents
- Déterminer les travaux d’implémentation et de supervision nécessaires avant la mise en production
- Comprendre la spécialisation des agents et les modèles de flux de travail
- Intégrer des microservices conteneurisés dans des solutions multi-agents

#### Concepts clés à maîtriser
- Modèles d’architecture multi-agents et principes de conception
- Protocoles de communication entre agents et flux de données
- Stratégies d’équilibrage de charge et de mise à l’échelle des agents d’IA
- Supervision en production des systèmes multi-agents
- Communication entre services dans des environnements conteneurisés

#### Exercices pratiques
1. **Examen de l’architecture de vente au détail**: Analysez le plan directeur du commerce de détail et déterminez quels composants de l’application doivent être implémentés avant le déploiement
2. **Conception des agents**: Définissez le comportement des agents Customer et Inventory comme travaux d’implémentation ; les conteneurs de vente au détail ne contiennent aucun code d’agent
3. **Mise à l’échelle de l’architecture**: Élaborez des tests d’équilibrage de charge et de basculement au lieu de supposer qu’ils sont fournis
4. **Supervision en production**: Définissez les exigences de supervision et d’alerte ; le provisionnement d’Application Insights n’instrumente pas une application
5. **Intégration des microservices**: Étendez l’exemple [Microservices Architecture](../../../examples/container-app/microservices) pour prendre en charge des flux de travail basés sur des agents
6. **Test de fumée facultatif des modèles**: Consultez le contrôleur [d’inférence synthétique](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) de vente au détail après avoir obtenu séparément l’autorisation de provisionnement ; les quatre déploiements sont requis et l’inférence de modèle ne constitue pas un test de bout en bout d’un agent

#### Questions d’évaluation
- Comment concevoir des modèles de communication efficaces entre agents ?
- Quels sont les principaux éléments à prendre en compte pour mettre à l’échelle les charges de travail des agents d’IA ?
- Comment superviser et déboguer des systèmes d’IA multi-agents ?
- Quels modèles de production garantissent la fiabilité des agents d’IA ?

---

### Chapitre 6 : Validation et planification avant déploiement (Semaine 8)
**Durée**: 2 à 4 heures de lecture ; prévoyez davantage de temps pour adapter les travaux pratiques | **Complexité**: ⭐⭐

#### Objectifs d’apprentissage
- Effectuer une planification complète de la capacité et valider les ressources
- Choisir les références SKU Azure optimales pour maîtriser les coûts
- Mettre en œuvre des vérifications préalables automatisées et la validation
- Planifier les déploiements en appliquant des stratégies d’optimisation des coûts

#### Concepts clés à maîtriser
- Quotas de ressources Azure et limites de capacité
- Critères de sélection des références SKU et optimisation des coûts
- Scripts de validation automatisés et tests
- Planification des déploiements et évaluation des risques

#### Exercices pratiques
1. **Analyse de capacité**: Analysez les besoins en ressources de vos applications
2. **Optimisation des références SKU**: Comparez et choisissez des niveaux de service économiques
3. **Automatisation de la validation**: Mettez en œuvre des scripts de vérification avant déploiement
4. **Planification des coûts**: Établissez des estimations de coûts et des budgets de déploiement

#### Questions d’évaluation
- Comment valider la capacité Azure avant le déploiement ?
- Quels facteurs influencent le choix des références SKU ?
- Comment automatiser la validation avant déploiement ?
- Quelles stratégies permettent d’optimiser les coûts de déploiement ?
- Pourquoi la validation ARM et la disponibilité du quota de modèles peuvent-elles être confirmées alors qu’un service refuse toujours le provisionnement ?
- Que faire lorsque Azure signale une restriction de provisionnement au niveau du compte plutôt qu’un manque de capacité ?

---

### Chapitre 7 : Dépannage et débogage (Semaine 9)
**Durée**: 1 à 1,5 heure | **Complexité**: ⭐⭐

#### Objectifs d’apprentissage
- Élaborer des approches systématiques de débogage des déploiements AZD
- Résoudre les problèmes courants de déploiement et de configuration
- Déboguer les problèmes propres à l’IA et les problèmes de performances
- Mettre en œuvre la supervision et les alertes pour détecter les problèmes de manière proactive

#### Concepts clés à maîtriser
- Techniques de diagnostic et stratégies de journalisation
- Schémas courants de défaillance et leurs solutions
- Supervision et optimisation des performances
- Procédures de réponse aux incidents et de récupération

#### Exercices pratiques
1. **Compétences en diagnostic**: Entraînez-vous avec des déploiements volontairement défectueux
2. **Analyse des journaux**: Utilisez efficacement Azure Monitor et Application Insights
3. **Réglage des performances**: Optimisez les applications lentes
4. **Procédures de récupération**: Mettez en œuvre des procédures de sauvegarde et de récupération après sinistre
5. **Gestion sécurisée des échecs**: Masquez les diagnostics privés ; en cas de restriction de provisionnement côté service, interrompez les opérations et contactez le support Azure au lieu de modifier les identités, les régions ou les API pour la contourner

#### Questions d’évaluation
- Quels sont les échecs de déploiement AZD les plus courants ?
- Comment déboguer les problèmes d’authentification et d’autorisations ?
- Quelles stratégies de supervision aident à prévenir les problèmes en production ?
- Comment optimiser les performances d’une application dans Azure ?

---

### Chapitre 8 : Modèles de production et d’entreprise (Semaines 10 à 11)
**Durée**: 2 à 3 heures | **Complexité**: ⭐⭐⭐⭐

#### Objectifs d’apprentissage
- Mettre en œuvre des stratégies de déploiement de niveau entreprise
- Concevoir des modèles de sécurité et des cadres de conformité
- Mettre en place la supervision, la gouvernance et la gestion des coûts
- Créer des pipelines CI/et CD intégrés à AZD
- Appliquer les bonnes pratiques aux déploiements d’applications conteneurisées en production (sécurité, supervision, coûts, CI/et CD)

#### Concepts clés à maîtriser
- Exigences de sécurité et de conformité des entreprises
- Cadres de gouvernance et mise en œuvre des stratégies
- Supervision avancée et gestion des coûts
- CI/et intégration CD et pipelines de déploiement automatisés
- Stratégies de déploiement bleu-vert et canari pour les charges de travail conteneurisées

#### Exercices pratiques
1. **Sécurité d’entreprise**: Mettez en œuvre des modèles de sécurité complets
2. **Cadre de gouvernance**: Configurez Azure Policy et la gestion des ressources
3. **Supervision avancée**: Créez des tableaux de bord et des alertes automatisées
4. **CI/et intégration CD**: Créez des pipelines de déploiement automatisés
5. **Applications conteneurisées en production**: Appliquez les principes de sécurité, de surveillance et d’optimisation des coûts à l’exemple [Architecture de microservices](../../../examples/container-app/microservices) présenté

#### Questions d’évaluation
- Comment mettre en œuvre la sécurité d’entreprise dans les déploiements AZD ?
- Quels modèles de gouvernance garantissent la conformité et la maîtrise des coûts ?
- Comment concevoir une surveillance évolutive pour les systèmes de production ?
- Quels modèles de CI/CD conviennent le mieux aux workflows AZD ?

#### Objectifs d’apprentissage
- Comprendre les principes fondamentaux et les concepts clés d’Azure Developer CLI
- Installer et configurer azd dans votre environnement de développement
- Effectuer votre premier déploiement à l’aide d’un modèle existant
- Parcourir la structure d’un projet azd et en comprendre les composants clés

#### Concepts clés à maîtriser
- Modèles, environnements et services
- Structure de configuration de azure.yaml
- Commandes azd de base (init, up, down, deploy)
- Principes de l’infrastructure en tant que code
- Authentification et autorisation Azure

#### Exercices pratiques

**Exercice 1.1 : Installation et configuration**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**Exercice 1.2 : Premier déploiement**
```text
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
```

**Exercice 1.3 : Analyse de la structure du projet**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### Questions d’autoévaluation
1. Quels sont les trois concepts fondamentaux de l’architecture azd ?
2. À quoi sert le fichier azure.yaml ?
3. Comment les environnements facilitent-ils la gestion des différentes cibles de déploiement ?
4. Quelles méthodes d’authentification peut-on utiliser avec azd ?
5. Que se passe-t-il lorsque vous exécutez `azd up` pour la première fois ?

---

## Cadre de suivi des progrès et d’évaluation
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**Exercice 2.2 : Configuration avancée**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**Exercice 2.3 : Configuration de la sécurité**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### Questions d’autoévaluation
1. Comment azd gère-t-il la priorité des variables d’environnement ?
2. Que sont les hooks de déploiement et quand faut-il les utiliser ?
3. Comment configurer différents SKU pour différents environnements ?
4. Quelles sont les implications des différentes méthodes d’authentification pour la sécurité ?
5. Comment gérer les secrets et les données de configuration sensibles ?

### Module 3 : Déploiement et provisionnement (Semaine 4)

#### Objectifs d’apprentissage
- Maîtriser les workflows de déploiement et les bonnes pratiques
- Comprendre l’infrastructure en tant que code avec les modèles Bicep
- Mettre en œuvre des architectures multiservices complexes
- Optimiser les performances et la fiabilité des déploiements

#### Concepts clés à maîtriser
- Structure et modules des modèles Bicep
- Dépendances et ordre des ressources
- Stratégies de déploiement (blue-green, mises à jour progressives)
- Déploiements multirégionaux
- Migrations de bases de données et gestion des données

#### Exercices pratiques

**Exercice 3.1 : Infrastructure personnalisée**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**Exercice 3.2 : Application multiservice**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Exercice 3.3 : Intégration d’une base de données**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Questions d’autoévaluation
1. Quels sont les avantages de Bicep par rapport aux modèles ARM ?
2. Comment gérer les migrations de bases de données dans les déploiements azd ?
3. Quelles stratégies permettent de déployer sans interruption de service ?
4. Comment gérer les dépendances entre les services ?
5. Quels éléments faut-il prendre en compte pour les déploiements multirégionaux ?

### Module 4 : Validation avant déploiement (Semaine 5)

#### Objectifs d’apprentissage
- Mettre en place des vérifications complètes avant déploiement
- Maîtriser la planification des capacités et la validation des ressources
- Comprendre la sélection des SKU et l’optimisation des coûts
- Créer des pipelines de validation automatisés

#### Concepts clés à maîtriser
- Quotas et limites des ressources Azure
- Critères de sélection des SKU et conséquences sur les coûts
- Scripts et outils de validation automatisée
- Méthodes de planification des capacités
- Tests et optimisation des performances

#### Exercices pratiques

**Exercice 4.1 : Planification des capacités**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**Exercice 4.2 : Validation préalable**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**Exercice 4.3 : Optimisation des SKU**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### Questions d’autoévaluation
1. Quels facteurs doivent guider le choix des SKU ?
2. Comment vérifier la disponibilité des ressources Azure avant le déploiement ?
3. Quels sont les composants clés d’un système de vérification préalable ?
4. Comment estimer et maîtriser les coûts de déploiement ?
5. Quelle surveillance est indispensable à la planification des capacités ?

### Module 5 : Résolution des problèmes et débogage (Semaine 6)

#### Objectifs d’apprentissage
- Maîtriser les méthodes systématiques de résolution des problèmes
- Développer une expertise en débogage de problèmes de déploiement complexes
- Mettre en place une surveillance et des alertes complètes
- Élaborer des procédures de réponse aux incidents et de reprise

#### Concepts clés à maîtriser
- Schémas courants d’échec de déploiement
- Techniques d’analyse et de corrélation des journaux
- Surveillance et optimisation des performances
- Détection des incidents de sécurité et réponse
- Reprise après sinistre et continuité des activités

#### Exercices pratiques

**Exercice 5.1 : Scénarios de résolution des problèmes**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Exercice 5.2 : Mise en place de la surveillance**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**Exercice 5.3 : Réponse aux incidents**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Questions d’autoévaluation
1. Quelle est l’approche systématique de résolution des problèmes de déploiement azd ?
2. Comment corréler les journaux de plusieurs services et ressources ?
3. Quelles métriques de surveillance sont les plus importantes pour détecter les problèmes à un stade précoce ?
4. Comment mettre en place des procédures efficaces de reprise après sinistre ?
5. Quels sont les composants clés d’un plan de réponse aux incidents ?

### Module 6 : Sujets avancés et bonnes pratiques (Semaines 7 à 8)

#### Objectifs d’apprentissage
- Mettre en œuvre des modèles de déploiement adaptés aux entreprises
- Maîtriser la CI/CD, son intégration et son automatisation
- Développer des modèles personnalisés et contribuer à la communauté
- Comprendre les exigences avancées en matière de sécurité et de conformité

#### Concepts clés à maîtriser
- Modèles d’intégration des pipelines CI/CD
- Développement et distribution de modèles personnalisés
- Gouvernance et conformité en entreprise
- Configurations avancées de réseau et de sécurité
- Optimisation des performances et gestion des coûts

#### Exercices pratiques

**Exercice 6.1 : Intégration CI/CD**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Exercice 6.2 : Développement d’un modèle personnalisé**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**Exercice 6.3 : Mise en œuvre en entreprise**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Questions d’autoévaluation
1. Comment intégrer azd aux workflows CI/CD existants ?
2. Quels sont les éléments clés à prendre en compte pour développer des modèles personnalisés ?
3. Comment mettre en œuvre la gouvernance et la conformité dans les déploiements azd ?
4. Quelles sont les bonnes pratiques pour les déploiements à l’échelle de l’entreprise ?
5. Comment contribuer efficacement à la communauté azd ?

## Projets pratiques

### Projet 1 : Site web de portfolio personnel
**Complexité**: Débutant  
**Durée**: 1 à 2 semaines

Créez et déployez un site web de portfolio personnel avec :
- Hébergement de site web statique sur Azure Storage
- Configuration d’un domaine personnalisé
- Intégration d’un CDN pour des performances mondiales
- Pipeline de déploiement automatisé

**Livrables**:
- Site web fonctionnel déployé sur Azure
- Modèle azd personnalisé pour les déploiements de portfolio
- Documentation du processus de déploiement
- Analyse des coûts et recommandations d’optimisation

### Projet 2 : Application de gestion des tâches
**Complexité**: Intermédiaire  
**Durée**: 2 à 3 semaines

Créez une application full-stack de gestion des tâches avec :
- Interface React déployée sur App Service
- Backend API Node.js avec authentification
- Base de données PostgreSQL avec migrations
- Surveillance avec Application Insights

**Livrables**:
- Application complète avec authentification des utilisateurs
- Schéma de base de données et scripts de migration
- Tableaux de bord de surveillance et règles d’alerte
- Configuration de déploiement multienvironnement

### Projet 3 : Plateforme de commerce électronique à microservices
**Complexité**: Avancé  
**Durée**: 4 à 6 semaines

Concevez et mettez en œuvre une plateforme de commerce électronique basée sur des microservices :
- Plusieurs services API (catalogue, commandes, paiements, utilisateurs)
- Intégration d’une file de messages avec Service Bus
- Cache Redis pour optimiser les performances
- Journalisation et surveillance complètes

**Exemple de référence**: Consultez [Architecture de microservices](../../../examples/container-app/microservices) pour un exemple pédagogique à deux services et un guide de déploiement. Les files de messages, la persistance, l’authentification, le traitement des paiements et le renforcement de la sécurité pour la production constituent des travaux distincts du projet.

**Livrables**:
- Architecture de microservices complète
- Modèles de communication entre services
- Tests et optimisation des performances
- Mise en œuvre de la sécurité adaptée à la production

## Évaluation et certification

### Vérifications des connaissances

Effectuez ces évaluations après chaque module :

**Évaluation du module 1**: Concepts de base et installation
- Questions à choix multiples sur les concepts fondamentaux
- Tâches pratiques d’installation et de configuration
- Exercice de déploiement simple

**Évaluation du module 2**: Configuration et environnements
- Scénarios de gestion des environnements
- Exercices de résolution des problèmes de configuration
- Mise en œuvre de la configuration de sécurité

**Évaluation du module 3**: Déploiement et provisionnement
- Défis de conception d’infrastructure
- Scénarios de déploiement multiservice
- Exercices d’optimisation des performances

**Évaluation du module 4**: Validation avant déploiement
- Études de cas sur la planification des capacités
- Scénarios d’optimisation des coûts
- Mise en place d’un pipeline de validation

**Évaluation du module 5**: Résolution des problèmes et débogage
- Exercices de diagnostic des problèmes
- Tâches de mise en place de la surveillance
- Simulations de réponse aux incidents

**Évaluation du module 6**: Sujets avancés
- Conception de pipelines CI/CD
- Développement de modèles personnalisés
- Scénarios d’architecture d’entreprise

### Projet final de synthèse

Concevez et mettez en œuvre une solution complète démontrant votre maîtrise de tous les concepts :

**Exigences**:
- Architecture applicative multiniveau
- Plusieurs environnements de déploiement
- Surveillance et alertes complètes
- Mise en œuvre de la sécurité et de la conformité
- Optimisation des coûts et réglage des performances
- Documentation et procédures opérationnelles complètes

**Critères d’évaluation**:
- Qualité de la mise en œuvre technique
- Exhaustivité de la documentation
- Respect des exigences de sécurité et des bonnes pratiques
- Optimisation des performances et des coûts
- Efficacité de la résolution des problèmes et de la surveillance

## Ressources et références pour l’étude

### Documentation officielle
- [Documentation Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Documentation Bicep](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Centre d’architecture Azure](https://learn.microsoft.com/en-us/azure/architecture/)

### Ressources communautaires
- [Galerie de modèles AZD](https://azure.github.io/awesome-azd/)
- [Organisation GitHub Azure-Samples](https://github.com/Azure-Samples)
- [Dépôt GitHub Azure Developer CLI](https://github.com/Azure/azure-dev)

### Environnements de pratique
- [Compte gratuit Azure](https://azure.microsoft.com/free/)
- [Offre gratuite Azure DevOps](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Outils supplémentaires
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Pack d’extensions Azure Tools](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Recommandations de calendrier d’étude

### Étude à temps plein (8 semaines)
- **Semaines 1 à 2**: Modules 1 à 2 (Prise en main, configuration)
- **Semaines 3 à 4**: Modules 3 à 4 (Déploiement, pré-déploiement)
- **Semaines 5 à 6**: Modules 5 à 6 (Résolution des problèmes, sujets avancés)
- **Semaines 7 à 8**: Projets pratiques et évaluation finale

### Étude à temps partiel (16 semaines)
- **Semaines 1 à 4**: Module 1 (Prise en main)
- **Semaines 5 à 7**: Module 2 (Configuration et environnements)
- **Semaines 8 à 10**: Module 3 (Déploiement et provisionnement)
- **Semaines 11 à 12**: Module 4 (Validation avant déploiement)
- **Semaines 13 à 14**: Module 5 (Résolution des problèmes et débogage)
- **Semaines 15 à 16**: Module 6 (Sujets avancés et évaluation)

---

## Cadre de suivi des progrès et d’évaluation

### Liste de vérification des chapitres

Suivez votre progression dans chaque chapitre à l’aide de ces résultats mesurables :

#### 📚 Chapitre 1 : Fondamentaux et démarrage rapide
- [ ] **Installation terminée**: AZD installé et vérifié sur votre plateforme
- [ ] **Premier déploiement**: Modèle todo-nodejs-mongo déployé avec succès
- [ ] **Configuration de l’environnement**: Premières variables d’environnement configurées
- [ ] **Navigation parmi les ressources**: Ressources déployées explorées dans le portail Azure
- [ ] **Maîtrise des commandes**: Commandes AZD de base maîtrisées

#### 🤖 Chapitre 2 : Développement axé sur l’IA  
- [ ] **Déploiement d’un modèle d’IA**: azure-search-openai-demo déployé avec succès
- [ ] **Mise en œuvre de RAG**: Indexation et récupération des documents configurées
- [ ] **Configuration des modèles**: Plusieurs modèles d’IA configurés pour différents usages
- [ ] **Surveillance de l’IA**: Application Insights mis en place pour les charges de travail d’IA
- [ ] **Optimisation des performances**: Performances de l’application d’IA ajustées

#### ⚙️ Chapitre 3 : Configuration et authentification
- [ ] **Configuration multienvironnement**: Environnements dev, staging et prod configurés
- [ ] **Mise en œuvre de la sécurité**: Authentification par identité managée configurée
- [ ] **Gestion des secrets**: Azure Key Vault intégré pour les données sensibles
- [ ] **Gestion des paramètres**: Configurations propres à chaque environnement créées
- [ ] **Maîtrise de l’authentification**: Modèles d’accès sécurisés mis en œuvre

#### 🏗️ Chapitre 4 : Infrastructure en tant que code et déploiement
- [ ] **Création d’un modèle personnalisé**: Modèle d’application multiservice créé
- [ ] **Maîtrise de Bicep**: Composants d’infrastructure modulaires et réutilisables créés
- [ ] **Automatisation du déploiement**: Hooks mis en place avant/après déploiement
- [ ] **Conception de l’architecture**: Architecture de microservices complexe déployée
- [ ] **Optimisation des modèles**: Modèles optimisés pour les performances et les coûts

#### 🎯 Chapitre 5 : Solutions d’IA multi-agents
- [ ] **Examen de l’architecture de vente au détail**: Composants applicatifs manquants identifiés et leur mise en œuvre et validation planifiées
- [ ] **Personnalisation des agents**: Comportements des agents Customer et Inventory modifiés
- [ ] **Mise à l’échelle de l’architecture**: Équilibrage de charge et mise à l’échelle automatique mis en œuvre
- [ ] **Surveillance en production**: Surveillance et alertes complètes mises en place
- [ ] **Réglage des performances**: Performances du système multi-agents optimisées

#### 🔍 Chapitre 6 : Validation et planification avant déploiement
- [ ] **Analyse de la capacité**: Analyse des besoins en ressources des applications
- [ ] **Optimisation des SKU**: Sélection de niveaux de service économiques
- [ ] **Automatisation de la validation**: Mise en place de scripts de vérification avant le déploiement
- [ ] **Planification des coûts**: Établissement d’estimations des coûts de déploiement et de budgets
- [ ] **Évaluation des risques**: Identification et atténuation des risques liés au déploiement

#### 🚨 Chapitre 7 : Dépannage et débogage
- [ ] **Compétences diagnostiques**: Débogage réussi de déploiements volontairement défectueux
- [ ] **Analyse des journaux**: Utilisation efficace d’Azure Monitor et d’Application Insights
- [ ] **Optimisation des performances**: Optimisation des applications aux performances lentes
- [ ] **Procédures de récupération**: Mise en œuvre de procédures de sauvegarde et de reprise après sinistre
- [ ] **Configuration de la surveillance**: Mise en place d’une surveillance et d’alertes proactives

#### 🏢 Chapitre 8 : Modèles de production et d’entreprise
- [ ] **Sécurité d’entreprise**: Mise en œuvre de modèles de sécurité complets
- [ ] **Cadre de gouvernance**: Configuration d’Azure Policy et de la gestion des ressources
- [ ] **Surveillance avancée**: Création de tableaux de bord et automatisation des alertes
- [ ] **CI/Intégration CD**: Création de pipelines de déploiement automatisés
- [ ] **Mise en œuvre de la conformité**: Respect des exigences de conformité de l’entreprise

### Calendrier d’apprentissage et jalons

#### Semaines 1 à 2 : acquisition des bases
- **Jalon**: Déployer une première application d’IA à l’aide d’AZD
- **Validation**: Application fonctionnelle accessible via une URL publique
- **Compétences**: Flux de travail AZD de base et intégration de services d’IA

#### Semaines 3 à 4 : maîtrise de la configuration
- **Jalon**: Déploiement multi-environnement avec authentification sécurisée
- **Validation**: Même application déployée en développement/préproduction/production
- **Compétences**: Gestion des environnements et mise en œuvre de la sécurité

#### Semaines 5 à 6 : expertise en infrastructure
- **Jalon**: Modèle personnalisé pour une application complexe à plusieurs services
- **Validation**: Modèle réutilisable déployé par un autre membre de l’équipe
- **Compétences**: Maîtrise de Bicep et automatisation de l’infrastructure

#### Semaines 7 à 8 : mise en œuvre avancée de l’IA
- **Jalon**: Solution d’IA multi-agent prête pour la production
- **Validation**: Système capable de gérer une charge réelle avec surveillance
- **Compétences**: Orchestration multi-agent et optimisation des performances

#### Semaines 9 à 10 : préparation à la production
- **Jalon**: Déploiement de niveau entreprise entièrement conforme
- **Validation**: Réussite de l’examen de sécurité et de l’audit d’optimisation des coûts
- **Compétences**: Gouvernance, surveillance et CI/Intégration CD

### Évaluation et certification

#### Méthodes de validation des connaissances
1. **Déploiements pratiques**: Applications fonctionnelles pour chaque chapitre
2. **Revues de code**: Évaluation de la qualité des modèles et de la configuration
3. **Résolution de problèmes**: Scénarios de dépannage et solutions
4. **Enseignement entre pairs**: Expliquer les concepts à d’autres apprenants
5. **Contribution à la communauté**: Partager des modèles ou des améliorations

#### Résultats du développement professionnel
- **Projets de portfolio**: Déploiements d’apprentissage et exercices d’architecture ; la préparation à la production nécessite une mise en œuvre et une revue distinctes
- **Compétences techniques**: Expertise AZD et en déploiement d’IA conforme aux normes du secteur
- **Capacités de résolution de problèmes**: Dépannage et optimisation en autonomie
- **Reconnaissance par la communauté**: Participation active à la communauté des développeurs Azure
- **Évolution de carrière**: Compétences directement applicables aux rôles liés au cloud et à l’IA

#### Indicateurs de réussite
- **Taux de réussite des déploiements**: >95 % de déploiements réussis
- **Durée de dépannage**: <30 minutes pour les problèmes courants
- **Optimisation des performances**: Améliorations démontrables des coûts et des performances
- **Examen de sécurité**: Documentez les contrôles et les lacunes restantes au regard des exigences de votre organisation ; la fin du cours ne certifie pas la conformité
- **Transfert des connaissances**: Capacité à accompagner d’autres développeurs

### Apprentissage continu et participation à la communauté

#### Rester à jour
- **Mises à jour Azure**: Suivre les notes de publication d’Azure Developer CLI
- **Événements communautaires**: Participer aux événements destinés aux développeurs Azure et IA
- **Documentation**: Contribuer à la documentation et aux exemples de la communauté
- **Boucle de rétroaction**: Fournir des commentaires sur le contenu du cours et les services Azure

#### Développement de carrière
- **Réseau professionnel**: Établir des liens avec des experts Azure et IA
- **Occasions de prise de parole**: Présenter ses acquis lors de conférences ou de rencontres
- **Contribution à l’open source**: Contribuer aux modèles et outils AZD
- **Mentorat**: Accompagner d’autres développeurs dans leur apprentissage d’AZD

---

**Navigation entre les chapitres:**
- **📚 Accueil du cours**: [AZD pour les débutants](../README.md)
- **📖 Commencer l’apprentissage**: [Chapitre 1 : bases et démarrage rapide](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Suivi de la progression**: Suivez votre progression dans ce parcours d’apprentissage complet en 8 chapitres
- **🤝 Communauté**: [Discord Azure](https://discord.gg/microsoft-azure) pour obtenir de l’aide et échanger

**Suivi de la progression des études**: Utilisez ce guide structuré pour maîtriser Azure Developer CLI grâce à un apprentissage progressif et pratique, assorti de résultats mesurables et d’avantages pour votre développement professionnel.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->