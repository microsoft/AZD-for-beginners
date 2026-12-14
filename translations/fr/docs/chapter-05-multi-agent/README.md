# Chapitre 5 : Solutions d’IA multi-agents

**📚 Cours**: [AZD pour débutants](../../README.md) | **⏱️ Durée**: 2-3 heures | **⭐ Complexité**: Avancé

---

## Présentation

Ce chapitre présente des modèles avancés d’architecture multi-agents, l’orchestration des agents et le travail de conception nécessaire aux déploiements en production.

> **Périmètre de la révision:** Les recommandations relatives aux commandes de ce chapitre ont été vérifiées par rapport à `azd 1.37.2`
> en novembre. La [validation de l’exemple de décembre](../../examples/VALIDATION.md)
> utilise `azd 1.40.2`; les appels au modèle Retail ne certifient pas le bon fonctionnement d’une application multi-agents.

## Objectifs d’apprentissage

À la fin de ce chapitre, vous pourrez :
- Comprendre les modèles d’architecture multi-agents
- Déployer des systèmes d’agents IA coordonnés
- Mettre en œuvre la communication entre agents
- Repérer les exigences de mise en œuvre et d’exploitation avant la mise en production

---

## 📚 Leçons

| # | Leçon | Description | Durée |
|---|--------|-------------|------|
| 1 | [Notions de base sur les systèmes multi-agents](multi-agent-basics.md) | Exercice pratique : déployer une application multi-agents fonctionnelle avec `azd up` | 45 min |
| 2 | [Modèles de coordination](../chapter-06-pre-deployment/coordination-patterns.md) | Stratégies d’orchestration des agents (se poursuit au chapitre 6) | 30 min |
| 3 | [Déploiement de modèles ARM](../../examples/retail-multiagent-arm-template/README.md) | Squelette d’infrastructure et vérifications synthétiques des modèles ; aucune application d’agent | Selon le plan |

> **Commencez par la leçon 1.** C’est la seule leçon entièrement pratique et déployable de ce chapitre. La leçon 2 se trouve au chapitre 6 ((elle est partagée avec la planification préalable au déploiement)), et la [solution multi-agents Retail](../../examples/retail-scenario.md) est un modèle d’architecture — une référence de conception, et non un modèle exécutable en une seule commande.

---

## 🚀 Démarrage rapide

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **Quelle approche?** Utilisez `azd init --template` pour partir d’un exemple fonctionnel. Utilisez `azd ai agent init` de manière interactive, ou `azd ai agent init --template <path-to-azure.yaml>` pour adopter un projet d’agent actuel. Consultez la [référence de l’interface CLI AZD AI](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) pour connaître les exigences de version et la migration de l’évaluation.

Exécutez ces solutions de remplacement dans des dossiers vides distincts. Le flux de travail GA Foundry nécessite `azd >= 1.37.0`; son flux interactif ne génère pas le pipeline Service Bus personnalisé de la leçon sur la coordination. Pour les tests locaux, le déploiement du code et le nettoyage des projets nouveaux ou réutilisés, suivez le [guide pas à pas sur les agents hébergés](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Architecture multi-agents

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Solution à la une : Multi-Agent Retail

La [solution multi-agents Retail](../../examples/retail-scenario.md) propose
l’architecture suivante ; ces agents ne sont pas implémentés par ses conteneurs factices
:

- **Agent client**: Gère les interactions et les préférences des utilisateurs
- **Agent d’inventaire**: Gère les stocks et le traitement des commandes
- **Orchestrateur**: Coordonne les agents
- **Mémoire partagée**: Gestion du contexte entre agents

### Services utilisés

| Service | Objectif |
|---------|---------|
| Modèles Microsoft Foundry | Compréhension du langage |
| Azure AI Search | Catalogue de produits |
| Cosmos DB | État et mémoire des agents |
| Container Apps | Hébergement des agents |
| Application Insights | Surveillance |

---

## 🔗 Navigation

| Direction | Chapitre |
|-----------|---------|
| **Précédent** | [Chapitre 4 : Infrastructure](../chapter-04-infrastructure/README.md) |
| **Suivant** | [Chapitre 6 : Pré-déploiement](../chapter-06-pre-deployment/README.md) |

---

## 📖 Ressources associées

- [Guide des agents IA](../chapter-02-ai-development/agents.md)
- [Pratiques de l’IA en production](../chapter-08-production/production-ai-practices.md)
- [Dépannage de l’IA](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->