# Guide d’étude - Objectifs d’apprentissage complets

**Navigation du parcours d’apprentissage**
- **📚 Accueil du cours** : [AZD pour les débutants](../README.md)
- **📖 Commencer l’apprentissage** : [Chapitre 1 : Fondements et démarrage rapide](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Suivi de la progression** : [Achèvement du cours](../README.md#-course-completion--certification)

## Introduction

Ce guide d’étude complet propose des objectifs d’apprentissage structurés, des concepts clés, des exercices pratiques et du matériel d’évaluation pour vous aider à maîtriser Azure Developer CLI (azd). Utilisez ce guide pour suivre votre progression et vous assurer d’avoir abordé tous les sujets essentiels.

## Objectifs d’apprentissage

En terminant ce guide d’étude, vous pourrez :
- Maîtriser tous les concepts fondamentaux et avancés d’Azure Developer CLI
- Développer des compétences pratiques en déploiement et en gestion d’applications Azure
- Acquérir de l’assurance dans le dépannage et l’optimisation des déploiements
- Comprendre les pratiques de déploiement prêtes pour la production et les considérations de sécurité

## Résultats d’apprentissage

Après avoir terminé toutes les sections de ce guide d’étude, vous serez en mesure de :
- Concevoir, déployer et gérer des architectures d’application complètes à l’aide d’azd
- Mettre en œuvre des stratégies complètes de surveillance, de sécurité et d’optimisation des coûts
- Résoudre de manière autonome des problèmes de déploiement complexes
- Créer des modèles personnalisés et contribuer à la communauté azd

## Structure d’apprentissage en 8 chapitres

### Chapitre 1 : Fondements et démarrage rapide (semaine 1)
**Durée** : 30 à 45 minutes | **Complexité** : ⭐

#### Objectifs d’apprentissage
- Comprendre les concepts fondamentaux et la terminologie d’Azure Developer CLI
- Installer et configurer correctement AZD sur votre plateforme de développement
- Déployer votre première application à l’aide d’un modèle existant
- Utiliser efficacement l’interface de ligne de commande AZD

#### Concepts clés à maîtriser
- Structure et composants d’un projet AZD (azure.yaml, infra/, src/)
- Flux de travail de déploiement basés sur des modèles
- Principes de base de la configuration d’environnement
- Gestion des groupes de ressources et des abonnements

#### Exercices pratiques
1. **Vérification de l’installation** : Installez AZD et vérifiez l’installation avec `azd version`
2. **Premier déploiement** : Déployez correctement le modèle todo-nodejs-mongo
3. **Configuration de l’environnement** : Configurez vos premières variables d’environnement
4. **Exploration des ressources** : Parcourez les ressources déployées dans le portail Azure

#### Questions d’évaluation
- Quels sont les composants fondamentaux d’un projet AZD ?
- Comment initialiser un nouveau projet à partir d’un modèle ?
- Quelle est la différence entre `azd up` et `azd deploy` ?
- Comment gérer plusieurs environnements avec AZD ?

---

### Chapitre 2 : Développement axé sur l’IA (semaine 2)
**Durée** : 4 à 5 heures, atelier compris | **Complexité** : ⭐⭐

#### Objectifs d’apprentissage
- Intégrer les services Microsoft Foundry aux flux de travail AZD
- Utiliser le bundle GA `microsoft.foundry` avec AZD 1.37.0+ pour le développement d’agents hébergés
- Déployer et configurer des applications optimisées par l’IA
- Comprendre les modèles d’implémentation RAG (génération augmentée par récupération)
- Gérer les déploiements de modèles d’IA et leur mise à l’échelle

#### Concepts clés à maîtriser
- Intégration du service Microsoft Foundry Models et gestion des API
- Configuration d’AI Search et indexation vectorielle
- Stratégies de déploiement de modèles et planification de la capacité
- Surveillance des applications d’IA et optimisation des performances
- Local Agent Inspector par rapport aux traces cloud, au déploiement du code source et aux ressources d’évaluation sous contrôle de version

#### Exercices pratiques
1. **Déploiement d’un agent conversationnel IA** : Déployez le modèle azure-search-openai-demo
2. **Implémentation de RAG** : Configurez l’indexation et la récupération de documents
3. **Configuration des modèles** : Configurez plusieurs modèles d’IA à des fins différentes
4. **Surveillance de l’IA** : Implémentez Application Insights pour les charges de travail d’IA
5. **Agent hébergé GA** : Suivez le [guide pas à pas sur les agents hébergés](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) ; comparez les réponses locales et cloud, examinez un résultat d’évaluation et vérifiez qui est responsable du nettoyage

#### Questions d’évaluation
- Comment configurer les services Microsoft Foundry Models dans un modèle AZD ?
- Quels sont les composants clés d’une architecture RAG ?
- Comment gérer la capacité et la mise à l’échelle des modèles d’IA ?
- Quelles métriques de surveillance sont importantes pour les applications d’IA ?
- Quelles extensions sont incluses dans `microsoft.foundry`, et pourquoi les évaluations sont-elles installées séparément ?
- Pourquoi les tests d’agents locaux entraînent-ils quand même des frais liés aux modèles Azure ?
- Que laisse derrière lui `azd down` lorsque vous réutilisez un projet Foundry existant ?

---

### Chapitre 3 : Configuration et authentification (semaine 3)
**Durée** : 45 à 60 minutes | **Complexité** : ⭐⭐

#### Objectifs d’apprentissage
- Maîtriser les stratégies de configuration et de gestion des environnements
- Mettre en œuvre des modèles d’authentification sécurisés et des identités managées
- Organiser les ressources selon des conventions de nommage appropriées
- Configurer des déploiements multi-environnements (dev, staging, prod)

#### Concepts clés à maîtriser
- Hiérarchie des environnements et priorité des configurations
- Identité managée et authentification par principal de service
- Intégration de Key Vault pour la gestion des secrets
- Gestion des paramètres propres à chaque environnement

#### Exercices pratiques
1. **Configuration multi-environnements** : Configurez des environnements dev, staging et prod
2. **Configuration de la sécurité** : Implémentez l’authentification par identité managée
3. **Gestion des secrets** : Intégrez Azure Key Vault pour les données sensibles
4. **Gestion des paramètres** : Créez des configurations propres à chaque environnement

#### Questions d’évaluation
- Comment configurer différents environnements avec AZD ?
- Quels sont les avantages d’utiliser une identité managée plutôt que des principaux de service ?
- Comment gérer les secrets d’application de manière sécurisée ?
- Quelle est la hiérarchie de configuration dans AZD ?

---

### Chapitre 4 : Infrastructure en tant que code et déploiement (semaines 4 à 5)
**Durée** : 1 à 1,5 heure | **Complexité** : ⭐⭐⭐

#### Objectifs d’apprentissage
- Créer et personnaliser des modèles d’infrastructure Bicep
- Mettre en œuvre des modèles et des flux de travail de déploiement avancés
- Comprendre les stratégies de provisionnement des ressources
- Concevoir des architectures évolutives à plusieurs services

- Déployer des applications conteneurisées à l’aide d’Azure Container Apps et d’AZD


#### Concepts clés à maîtriser
- Structure des modèles Bicep et bonnes pratiques
- Dépendances entre ressources et ordre de déploiement
- Fichiers de paramètres et modularité des modèles
- Hooks personnalisés et automatisation du déploiement
- Modèles de déploiement d’applications conteneurisées (démarrage rapide, production, microservices)

#### Exercices pratiques
1. **Création d’un modèle personnalisé** : Créez un modèle d’application à plusieurs services
2. **Maîtrise de Bicep** : Créez des composants d’infrastructure modulaires et réutilisables
3. **Automatisation du déploiement** : Implémentez des hooks avant et après déploiement
4. **Conception de l’architecture** : Déployez une architecture complexe de microservices
5. **Déploiement d’applications conteneurisées** : Déployez les exemples [API Flask simple](../../../examples/container-app/simple-flask-api) et [Architecture de microservices](../../../examples/container-app/microservices) à l’aide d’AZD

#### Questions d’évaluation
- Comment créer des modèles Bicep personnalisés pour AZD ?
- Quelles sont les bonnes pratiques pour organiser le code d’infrastructure ?
- Comment gérer les dépendances entre ressources dans les modèles ?
- Quels modèles de déploiement permettent des mises à jour sans interruption de service ?

---

### Chapitre 5 : Solutions d’IA multi-agents (semaines 6 à 7)
**Durée** : 2 à 3 heures | **Complexité** : ⭐⭐⭐⭐

#### Objectifs d’apprentissage
- Concevoir et mettre en œuvre des architectures d’IA multi-agents
- Orchestrer la coordination et la communication entre agents
- Déployer des solutions d’IA prêtes pour la production avec surveillance
- Comprendre la spécialisation des agents et les modèles de flux de travail
- Intégrer des microservices conteneurisés dans le cadre de solutions multi-agents

#### Concepts clés à maîtriser
- Modèles d’architecture multi-agents et principes de conception
- Protocoles de communication entre agents et flux de données
- Équilibrage de charge et stratégies de mise à l’échelle pour les agents d’IA
- Surveillance en production des systèmes multi-agents
- Communication entre services dans des environnements conteneurisés

#### Exercices pratiques
1. **Analyse de l’architecture de vente au détail** : Analysez le modèle d’architecture de vente au détail et déterminez quels composants de l’application doivent être implémentés avant le déploiement
2. **Personnalisation des agents** : Modifiez le comportement des agents Customer et Inventory
3. **Mise à l’échelle de l’architecture** : Implémentez l’équilibrage de charge et la mise à l’échelle automatique
4. **Surveillance en production** : Configurez une surveillance et des alertes complètes
5. **Intégration de microservices** : Étendez l’exemple [Architecture de microservices](../../../examples/container-app/microservices) pour prendre en charge des flux de travail basés sur des agents

#### Questions d’évaluation
- Comment concevoir des modèles efficaces de communication entre agents ?
- Quelles sont les considérations clés pour mettre à l’échelle les charges de travail d’agents d’IA ?
- Comment surveiller et déboguer des systèmes d’IA multi-agents ?
- Quels modèles de production garantissent la fiabilité des agents d’IA ?

---

### Chapitre 6 : Validation et planification avant déploiement (semaine 8)
**Durée** : 1 heure | **Complexité** : ⭐⭐

#### Objectifs d’apprentissage
- Effectuer une planification complète de la capacité et une validation des ressources
- Choisir les références SKU Azure optimales pour maîtriser les coûts
- Mettre en œuvre des vérifications préalables et une validation automatisées
- Planifier les déploiements en appliquant des stratégies d’optimisation des coûts

#### Concepts clés à maîtriser
- Quotas de ressources Azure et limites de capacité
- Critères de sélection des SKU et optimisation des coûts
- Scripts de validation automatisés et tests
- Planification du déploiement et évaluation des risques

#### Exercices pratiques
1. **Analyse de capacité** : Analysez les besoins en ressources de vos applications
2. **Optimisation des SKU** : Comparez et choisissez des niveaux de service économiques
3. **Automatisation de la validation** : Implémentez des scripts de vérification avant déploiement
4. **Planification des coûts** : Établissez des estimations de coûts et des budgets de déploiement

#### Questions d’évaluation
- Comment valider la capacité Azure avant le déploiement ?
- Quels facteurs influencent les décisions de sélection des SKU ?
- Comment automatiser la validation avant déploiement ?
- Quelles stratégies permettent d’optimiser les coûts de déploiement ?

---

### Chapitre 7 : Dépannage et débogage (semaine 9)
**Durée** : 1 à 1,5 heure | **Complexité** : ⭐⭐

#### Objectifs d’apprentissage
- Développer des méthodes systématiques de débogage pour les déploiements AZD
- Résoudre les problèmes courants de déploiement et de configuration
- Déboguer les problèmes propres à l’IA et les problèmes de performances
- Mettre en œuvre la surveillance et les alertes pour détecter les problèmes de façon proactive

#### Concepts clés à maîtriser
- Techniques de diagnostic et stratégies de journalisation
- Modèles de défaillance courants et solutions correspondantes
- Surveillance et optimisation des performances
- Procédures de réponse aux incidents et de récupération

#### Exercices pratiques
1. **Compétences de diagnostic** : Entraînez-vous avec des déploiements volontairement défectueux
2. **Analyse des journaux** : Utilisez efficacement Azure Monitor et Application Insights
3. **Optimisation des performances** : Optimisez les applications lentes
4. **Procédures de récupération** : Mettez en œuvre des procédures de sauvegarde et de reprise après sinistre

#### Questions d’évaluation
- Quelles sont les défaillances de déploiement AZD les plus courantes ?
- Comment déboguer les problèmes d’authentification et d’autorisations ?
- Quelles stratégies de surveillance aident à prévenir les problèmes en production ?
- Comment optimiser les performances des applications dans Azure ?

---

### Chapitre 8 : Modèles de production et d’entreprise (semaines 10 à 11)
**Durée** : 2 à 3 heures | **Complexité** : ⭐⭐⭐⭐

#### Objectifs d’apprentissage
- Mettre en œuvre des stratégies de déploiement de niveau entreprise
- Concevoir des modèles de sécurité et des cadres de conformité
- Mettre en place la surveillance, la gouvernance et la gestion des coûts
- Créer des pipelines CI/CD évolutifs intégrant AZD
- Appliquer les bonnes pratiques pour les déploiements d’applications conteneurisées en production (sécurité, surveillance, coûts, CI/CD)

#### Concepts clés à maîtriser
- Exigences de sécurité et de conformité des entreprises
- Cadres de gouvernance et mise en œuvre des stratégies
- Surveillance avancée et gestion des coûts
- Intégration CI/CD et pipelines de déploiement automatisés
- Stratégies de déploiement bleu-vert et canari pour les charges de travail conteneurisées

#### Exercices pratiques
1. **Sécurité d’entreprise** : Mettez en œuvre des modèles de sécurité complets
2. **Cadre de gouvernance** : Configurez Azure Policy et la gestion des ressources
3. **Surveillance avancée** : Créez des tableaux de bord et des alertes automatisées
4. **Intégration CI/CD** : Créez des pipelines de déploiement automatisés
5. **Applications conteneurisées en production** : Appliquez des mesures de sécurité, de surveillance et d’optimisation des coûts à l’exemple [Architecture de microservices](../../../examples/container-app/microservices)

#### Questions d’évaluation
- Comment mettre en œuvre la sécurité d’entreprise dans les déploiements AZD ?
- Quels modèles de gouvernance garantissent la conformité et la maîtrise des coûts ?
- Comment concevoir une surveillance évolutive pour les systèmes de production ?
- Quels modèles CI/CD fonctionnent le mieux avec les flux de travail AZD ?

#### Objectifs d’apprentissage
- Comprendre les principes fondamentaux et les concepts clés d’Azure Developer CLI
- Installer et configurer correctement azd dans votre environnement de développement
- Effectuer votre premier déploiement à l’aide d’un modèle existant
- Parcourir la structure d’un projet azd et comprendre ses composants clés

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
# Deploy a simple web application:
1. Initialize project in an empty directory: azd init --template todo-nodejs-mongo .
2. Review project structure and configuration files
3. Deploy to Azure: azd up
4. Test the deployed application
5. Clean up resources: azd down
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
3. Comment les environnements aident-ils à gérer différentes cibles de déploiement ?
4. Quelles méthodes d’authentification peut-on utiliser avec azd ?
5. Que se passe-t-il lorsque vous exécutez `azd up` pour la première fois ?

---

## Suivi de la progression et cadre d’évaluation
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
3. Comment configurer différentes SKU selon les environnements ?
4. Quelles sont les implications de sécurité des différentes méthodes d’authentification ?
5. Comment gérer les secrets et les données de configuration sensibles ?

### Module 3 : Déploiement et approvisionnement (semaine 4)

#### Objectifs d’apprentissage
- Maîtriser les flux de travail de déploiement et les bonnes pratiques
- Comprendre l’infrastructure en tant que code avec les modèles Bicep
- Mettre en œuvre des architectures complexes à plusieurs services
- Optimiser les performances et la fiabilité des déploiements

#### Concepts clés à maîtriser
- Structure et modules des modèles Bicep
- Dépendances et ordre des ressources
- Stratégies de déploiement (bleu-vert, mises à jour progressives)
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

**Exercice 3.2 : Application multi-service**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Exercice 3.3 : Intégration de base de données**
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
2. Comment gérer les migrations de base de données dans les déploiements azd ?
3. Quelles stratégies permettent des déploiements sans interruption ?
4. Comment gérer les dépendances entre les services ?
5. Quels sont les éléments à prendre en compte pour les déploiements multirégionaux ?

### Module 4 : Validation avant déploiement (semaine 5)

#### Objectifs d’apprentissage
- Mettre en œuvre des vérifications complètes avant le déploiement
- Maîtriser la planification de la capacité et la validation des ressources
- Comprendre la sélection des SKU et l’optimisation des coûts
- Créer des pipelines de validation automatisés

#### Concepts clés à maîtriser
- Quotas et limites des ressources Azure
- Critères de sélection des SKU et incidences sur les coûts
- Scripts et outils de validation automatisés
- Méthodes de planification de la capacité
- Tests de performance et optimisation

#### Exercices pratiques

**Exercice 4.1 : Planification de la capacité**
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
1. Quels facteurs devraient influencer les décisions de sélection des SKU ?
2. Comment valider la disponibilité des ressources Azure avant le déploiement ?
3. Quels sont les composants clés d’un système de vérification préalable ?
4. Comment estimer et contrôler les coûts de déploiement ?
5. Quelle surveillance est essentielle pour la planification de la capacité ?

### Module 5 : Dépannage et débogage (semaine 6)

#### Objectifs d’apprentissage
- Maîtriser les méthodologies systématiques de dépannage
- Développer une expertise dans le débogage des problèmes de déploiement complexes
- Mettre en œuvre une surveillance et des alertes complètes
- Élaborer des procédures de réponse aux incidents et de récupération

#### Concepts clés à maîtriser
- Modèles courants d’échec de déploiement
- Techniques d’analyse et de corrélation des journaux
- Surveillance des performances et optimisation
- Détection et réponse aux incidents de sécurité
- Reprise après sinistre et continuité des activités

#### Exercices pratiques

**Exercice 5.1 : Scénarios de dépannage**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Exercice 5.2 : Mise en œuvre de la surveillance**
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
1. Quelle est l’approche systématique pour dépanner les déploiements azd ?
2. Comment corréler les journaux entre plusieurs services et ressources ?
3. Quelles métriques de surveillance sont les plus importantes pour détecter rapidement les problèmes ?
4. Comment mettre en œuvre des procédures efficaces de reprise après sinistre ?
5. Quels sont les composants clés d’un plan de réponse aux incidents ?

### Module 6 : Sujets avancés et bonnes pratiques (semaines 7-8)

#### Objectifs d’apprentissage
- Mettre en œuvre des modèles de déploiement de niveau entreprise
- Maîtriser l’intégration CI/CD et l’automatisation
- Développer des modèles personnalisés et contribuer à la communauté
- Comprendre les exigences avancées en matière de sécurité et de conformité

#### Concepts clés à maîtriser
- Modèles d’intégration de pipelines CI/CD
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

**Exercice 6.2 : Développement de modèles personnalisés**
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
2. Quels sont les principaux éléments à prendre en compte pour développer des modèles personnalisés ?
3. Comment mettre en œuvre la gouvernance et la conformité dans les déploiements azd ?
4. Quelles sont les bonnes pratiques pour les déploiements à l’échelle de l’entreprise ?
5. Comment contribuer efficacement à la communauté azd ?

## Projets pratiques

### Projet 1 : Site web de portfolio personnel
**Complexité** : Débutant  
**Durée** : 1-2 semaines

Créez et déployez un site web de portfolio personnel à l’aide de :
- L’hébergement de sites web statiques sur Azure Storage
- La configuration d’un domaine personnalisé
- L’intégration d’un CDN pour des performances mondiales
- Un pipeline de déploiement automatisé

**Livrables** :
- Site web fonctionnel déployé sur Azure
- Modèle azd personnalisé pour les déploiements de portfolios
- Documentation du processus de déploiement
- Analyse des coûts et recommandations d’optimisation

### Projet 2 : Application de gestion des tâches
**Complexité** : Intermédiaire  
**Durée** : 2-3 semaines

Créez une application complète de gestion des tâches avec :
- Un front-end React déployé sur App Service
- Un back-end d’API Node.js avec authentification
- Une base de données PostgreSQL avec migrations
- Une surveillance par Application Insights

**Livrables** :
- Application complète avec authentification des utilisateurs
- Schéma de base de données et scripts de migration
- Tableaux de bord de surveillance et règles d’alerte
- Configuration de déploiement multienvironnement

### Projet 3 : Plateforme de commerce électronique basée sur des microservices
**Complexité** : Avancé  
**Durée** : 4-6 semaines

Concevez et mettez en œuvre une plateforme de commerce électronique basée sur des microservices :
- Plusieurs services d’API (catalogue, commandes, paiements, utilisateurs)
- Intégration d’une file d’attente de messages avec Service Bus
- Cache Redis pour optimiser les performances
- Journalisation et surveillance complètes

**Exemple de référence** : Consultez [l’architecture de microservices](../../../examples/container-app/microservices) pour découvrir un exemple pédagogique à deux services et un guide de déploiement. Les files d’attente, la persistance, l’authentification, le traitement des paiements et le renforcement de la sécurité en production sont des travaux distincts du projet.

**Livrables** :
- Architecture complète de microservices
- Modèles de communication interservices
- Tests de performance et optimisation
- Mise en œuvre de la sécurité prête pour la production

## Évaluation et certification

### Vérifications des connaissances

Réalisez ces évaluations après chaque module :

**Évaluation du module 1** : Concepts de base et installation
- Questions à choix multiples sur les concepts fondamentaux
- Tâches pratiques d’installation et de configuration
- Exercice de déploiement simple

**Évaluation du module 2** : Configuration et environnements
- Scénarios de gestion des environnements
- Exercices de dépannage de configuration
- Mise en œuvre de la configuration de sécurité

**Évaluation du module 3** : Déploiement et approvisionnement
- Défis de conception d’infrastructure
- Scénarios de déploiement multi-service
- Exercices d’optimisation des performances

**Évaluation du module 4** : Validation avant déploiement
- Études de cas sur la planification de la capacité
- Scénarios d’optimisation des coûts
- Mise en œuvre d’un pipeline de validation

**Évaluation du module 5** : Dépannage et débogage
- Exercices de diagnostic de problèmes
- Tâches de mise en œuvre de la surveillance
- Simulations de réponse aux incidents

**Évaluation du module 6** : Sujets avancés
- Conception de pipelines CI/CD
- Développement de modèles personnalisés
- Scénarios d’architecture d’entreprise

### Projet final de synthèse

Concevez et mettez en œuvre une solution complète qui démontre la maîtrise de tous les concepts :

**Exigences** :
- Architecture d’application multiniveau
- Plusieurs environnements de déploiement
- Surveillance et alertes complètes
- Mise en œuvre de la sécurité et de la conformité
- Optimisation des coûts et réglage des performances
- Documentation et guides d’exploitation complets

**Critères d’évaluation** :
- Qualité de la mise en œuvre technique
- Exhaustivité de la documentation
- Respect de la sécurité et des bonnes pratiques
- Optimisation des performances et des coûts
- Efficacité du dépannage et de la surveillance

## Ressources d’étude et références

### Documentation officielle
- [Documentation d’Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Documentation de Bicep](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Centre d’architecture Azure](https://learn.microsoft.com/en-us/azure/architecture/)

### Ressources communautaires
- [Galerie de modèles AZD](https://azure.github.io/awesome-azd/)
- [Organisation GitHub Azure-Samples](https://github.com/Azure-Samples)
- [Dépôt GitHub d’Azure Developer CLI](https://github.com/Azure/azure-dev)

### Environnements de pratique
- [Compte Azure gratuit](https://azure.microsoft.com/free/)
- [Offre gratuite d’Azure DevOps](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Outils supplémentaires
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Pack d’extensions Azure Tools](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Recommandations de calendrier d’étude

### Études à temps plein (8 semaines)
- **Semaines 1-2** : Modules 1-2 (Premiers pas, Configuration)
- **Semaines 3-4** : Modules 3-4 (Déploiement, Pré-déploiement)
- **Semaines 5-6** : Modules 5-6 (Dépannage, Sujets avancés)
- **Semaines 7-8** : Projets pratiques et évaluation finale

### Études à temps partiel (16 semaines)
- **Semaines 1-4** : Module 1 (Premiers pas)
- **Semaines 5-7** : Module 2 (Configuration et environnements)
- **Semaines 8-10** : Module 3 (Déploiement et approvisionnement)
- **Semaines 11-12** : Module 4 (Validation avant déploiement)
- **Semaines 13-14** : Module 5 (Dépannage et débogage)
- **Semaines 15-16** : Module 6 (Sujets avancés et évaluation)

---

## Suivi des progrès et cadre d’évaluation

### Liste de contrôle de fin de chapitre

Suivez votre progression dans chaque chapitre à l’aide de ces résultats mesurables :

#### 📚 Chapitre 1 : Fondements et démarrage rapide
- [ ] **Installation terminée** : AZD est installé et vérifié sur votre plateforme
- [ ] **Premier déploiement** : Modèle todo-nodejs-mongo déployé avec succès
- [ ] **Configuration de l’environnement** : Premières variables d’environnement configurées
- [ ] **Navigation des ressources** : Ressources déployées explorées dans le portail Azure
- [ ] **Maîtrise des commandes** : À l’aise avec les commandes AZD de base

#### 🤖 Chapitre 2 : Développement axé sur l’IA  
- [ ] **Déploiement d’un modèle d’IA** : azure-search-openai-demo déployé avec succès
- [ ] **Mise en œuvre de RAG** : Indexation et récupération de documents configurées
- [ ] **Configuration des modèles** : Plusieurs modèles d’IA configurés à des fins différentes
- [ ] **Surveillance de l’IA** : Application Insights mis en œuvre pour les charges de travail d’IA
- [ ] **Optimisation des performances** : Performances de l’application d’IA réglées

#### ⚙️ Chapitre 3 : Configuration et authentification
- [ ] **Configuration multienvironnement** : Environnements dev, staging et prod configurés
- [ ] **Mise en œuvre de la sécurité** : Authentification par identité managée configurée
- [ ] **Gestion des secrets** : Azure Key Vault intégré pour les données sensibles
- [ ] **Gestion des paramètres** : Configurations spécifiques aux environnements créées
- [ ] **Maîtrise de l’authentification** : Modèles d’accès sécurisés mis en œuvre

#### 🏗️ Chapitre 4 : Infrastructure en tant que code et déploiement
- [ ] **Création de modèle personnalisé** : Modèle d’application multi-service créé
- [ ] **Maîtrise de Bicep** : Composants d’infrastructure modulaires et réutilisables créés
- [ ] **Automatisation du déploiement** : Hooks avant et après déploiement mis en œuvre
- [ ] **Conception de l’architecture** : Architecture complexe de microservices déployée
- [ ] **Optimisation du modèle** : Modèles optimisés pour les performances et les coûts

#### 🎯 Chapitre 5 : Solutions d’IA multi-agents
- [ ] **Examen de l’architecture de vente au détail** : Composants d’application manquants identifiés, et mise en œuvre et validation planifiées
- [ ] **Personnalisation des agents** : Comportements des agents Customer et Inventory modifiés
- [ ] **Mise à l’échelle de l’architecture** : Équilibrage de charge et mise à l’échelle automatique mis en œuvre
- [ ] **Surveillance en production** : Surveillance et alertes complètes configurées
- [ ] **Réglage des performances** : Performances du système multi-agents optimisées

#### 🔍 Chapitre 6 : Validation et planification avant déploiement
- [ ] **Analyse de la capacité** : Besoins en ressources des applications analysés
- [ ] **Optimisation des SKU** : Niveaux de service rentables sélectionnés
- [ ] **Automatisation de la validation** : Scripts de vérification avant déploiement mis en œuvre
- [ ] **Planification des coûts** : Estimations des coûts de déploiement et budgets créés
- [ ] **Évaluation des risques** : Risques liés au déploiement identifiés et atténués

#### 🚨 Chapitre 7 : Dépannage et débogage
- [ ] **Compétences diagnostiques** : Déploiements volontairement défectueux débogués avec succès
- [ ] **Analyse des journaux** : Azure Monitor et Application Insights utilisés efficacement
- [ ] **Réglage des performances** : Applications lentes optimisées
- [ ] **Procédures de récupération** : Sauvegarde et reprise après sinistre mises en œuvre
- [ ] **Configuration de la surveillance** : Surveillance proactive et alertes créées

#### 🏢 Chapitre 8 : Modèles de production et d’entreprise
- [ ] **Sécurité d’entreprise** : Modèles de sécurité complets mis en œuvre
- [ ] **Cadre de gouvernance** : Azure Policy et gestion des ressources configurés
- [ ] **Surveillance avancée** : Tableaux de bord et alertes automatisées créés
- [ ] **Intégration CI/CD** : Pipelines de déploiement automatisés créés
- [ ] **Mise en œuvre de la conformité** : Exigences de conformité d’entreprise respectées

### Calendrier d’apprentissage et jalons

#### Semaines 1-2 : Établir les bases
- **Jalon** : Première application d’IA déployée à l’aide d’AZD
- **Validation** : Application fonctionnelle accessible via une URL publique
- **Compétences** : Workflows AZD de base et intégration de services d’IA

#### Semaines 3-4 : Maîtriser la configuration
- **Jalon** : Déploiement multienvironnement avec authentification sécurisée
- **Validation** : Même application déployée en dev/staging/prod
- **Compétences** : Gestion des environnements et mise en œuvre de la sécurité

#### Semaines 5-6 : Expertise en infrastructure
- **Jalon** : Modèle personnalisé pour une application complexe à plusieurs services
- **Validation** : Modèle réutilisable déployé par un autre membre de l’équipe
- **Compétences** : Maîtrise de Bicep et automatisation de l’infrastructure

#### Semaines 7-8 : Mise en œuvre avancée de l’IA
- **Jalon** : Solution d’IA multi-agents prête pour la production
- **Validation** : Système gérant une charge réelle avec surveillance
- **Compétences** : Orchestration multi-agents et optimisation des performances

#### Semaines 9-10 : Préparation à la production
- **Jalon** : Déploiement de niveau entreprise entièrement conforme
- **Validation** : Réussite de l’examen de sécurité et de l’audit d’optimisation des coûts
- **Compétences** : Gouvernance, surveillance et intégration CI/CD

### Évaluation et certification

#### Méthodes de validation des connaissances
1. **Déploiements pratiques** : Applications fonctionnelles pour chaque chapitre
2. **Revues de code** : Évaluation de la qualité des modèles et des configurations
3. **Résolution de problèmes** : Scénarios de dépannage et solutions
4. **Enseignement entre pairs** : Expliquez les concepts à d’autres apprenants
5. **Contribution à la communauté** : Partagez des modèles ou des améliorations

#### Résultats du développement professionnel
- **Projets de portfolio** : Déploiements d’apprentissage et exercices d’architecture ; la préparation à la production nécessite une mise en œuvre et une revue distinctes
- **Compétences techniques** : Expertise en AZD et en déploiement d’IA conforme aux normes du secteur
- **Capacités de résolution de problèmes** : Dépannage et optimisation autonomes
- **Reconnaissance par la communauté** : Participation active à la communauté des développeurs Azure
- **Avancement professionnel** : Compétences directement applicables aux postes dans le cloud et l’IA

#### Indicateurs de réussite
- **Taux de réussite des déploiements** : >95 % de déploiements réussis
- **Temps de dépannage** : <30 minutes pour les problèmes courants
- **Optimisation des performances** : Améliorations démontrables des coûts et des performances
- **Revue de sécurité** : Documentez les contrôles et les lacunes restantes au regard des exigences de votre organisation ; la réussite du cours ne certifie pas la conformité
- **Transfert des connaissances** : Capacité à accompagner d’autres développeurs

### Apprentissage continu et participation à la communauté

#### Se tenir à jour
- **Mises à jour Azure** : Suivez les notes de version d’Azure Developer CLI
- **Événements communautaires** : Participez à des événements destinés aux développeurs Azure et IA
- **Documentation** : Contribuez à la documentation et aux exemples de la communauté
- **Boucle de rétroaction** : Faites part de vos commentaires sur le contenu du cours et les services Azure

#### Développement de carrière
- **Réseau professionnel** : Entrez en contact avec des experts Azure et IA
- **Occasions de prise de parole** : Présentez vos apprentissages lors de conférences ou de rencontres
- **Contribution à l’open source** : Contribuez aux modèles et outils AZD
- **Mentorat** : Guidez d’autres développeurs dans leur parcours d’apprentissage d’AZD

---

**Navigation dans les chapitres :**
- **📚 Accueil du cours** : [AZD pour les débutants](../README.md)
- **📖 Commencer l’apprentissage** : [Chapitre 1 : Fondements et démarrage rapide](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Suivi de la progression** : Suivez votre progression dans le parcours d’apprentissage complet en 8 chapitres
- **🤝 Communauté** : [Discord Azure](https://discord.gg/microsoft-azure) pour obtenir de l’aide et échanger

**Suivi de la progression de l’apprentissage** : Utilisez ce guide structuré pour maîtriser Azure Developer CLI grâce à un apprentissage progressif et pratique, assorti de résultats mesurables et de bénéfices pour votre développement professionnel.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->