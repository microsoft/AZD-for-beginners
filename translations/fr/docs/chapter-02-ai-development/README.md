# Chapitre 2 : Développement axé sur l’IA

**📚 Cours**: [AZD pour les débutants](../../README.md) | **⏱️ Durée**: 4 à 5 heures, atelier compris | **⭐ Complexité**: Intermédiaire

---

## Présentation

Ce chapitre porte sur le déploiement d’applications basées sur l’IA à l’aide d’Azure Developer CLI et des services Microsoft Foundry. Des simples applications de chat avec l’IA aux agents intelligents dotés d’outils.

> **Mise à jour sur la disponibilité générale de Foundry (2026-11-09):** Le `microsoft.foundry` bundle 1.0 est [disponible de manière générale](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Utilisez `azd >= 1.37.0`; les évaluations restent une installation distincte. Le [parcours de déploiement d’agents hébergés](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) couvre les tests locaux avec Agent Inspector et le déploiement de code à distance. Il s’agit d’une revue de la documentation, et non d’une validation d’un déploiement en direct ; les fonctionnalités facultatives en préversion conservent leur propre statut.

> **Exemple de preuve (2026-12-10):** Le [rapport de validation d’azd 1.40.2](../../examples/VALIDATION.md)
> inclut l’inférence locale sans mot de passe via l’interface CLI de chat. Cela ne valide pas le
> parcours des agents hébergés, les évaluations ni les applications complètes d’agents RAG externes/d’agent.

## Objectifs d’apprentissage

À la fin de ce chapitre, vous pourrez :
- Déployer des applications d’IA à l’aide de modèles AZD prédéfinis
- Comprendre l’intégration de Microsoft Foundry à AZD
- Installer le bundle disponible de manière générale et tester un agent hébergé localement avant de déployer son code source dans Foundry
- Examiner `azure.yaml`, les ressources d’évaluation et le nettoyage des projets nouveaux ou réutilisés
- Configurer et personnaliser des agents d’IA avec des outils
- Déployer des applications RAG (Génération augmentée par récupération) applications

---

## 📚 Leçons

| # | Leçon | Description | Durée |
|---|--------|-------------|------|
| 1 | [Intégration de Microsoft Foundry](microsoft-foundry-integration.md) | Bundle en disponibilité générale, parcours local-vers-cloud pour les agents hébergés et évaluations | 60 min |
| 2 | [Guide des agents d’IA](agents.md) | Déployer des agents intelligents dotés d’outils | 45 min |
| 3 | [Déploiement de modèles d’IA](ai-model-deployment.md) | Déployer et configurer des modèles d’IA | 30 min |
| 4 | [Atelier pratique sur l’IA](ai-workshop-lab.md) | Pratique : explorer un modèle et planifier sa conversion | 2 à 3 heures |

---

## 🚀 Démarrage rapide

Choisissez une option dans un nouveau répertoire vide. Le `.` initialise le répertoire actuel ; sinon, AZD peut créer un sous-répertoire sans modifier le répertoire de travail de votre shell.

Pour le **parcours de déploiement de code d’agents hébergés en disponibilité générale**, commencez par le [parcours guidé](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Il nécessite AZD 1.37.0 ou une version ultérieure, une version actuelle d’uv, Python 3.13 ou une version ultérieure, des autorisations Foundry et un quota de modèles. Les modèles d’application complets ci-dessous sont des solutions alternatives, et non des prérequis pour ce parcours.

```bash
# Option 1: RAG Chat Application
azd init --template azure-search-openai-demo .
azd up

# Option 2: AI Agents
azd init --template get-started-with-ai-agents .
azd up

# Option 3: Quick Chat App
azd init --template openai-chat-app-quickstart .
azd up
```

---

## 🤖 Modèles d’IA à la une

| Modèle | Description | Services |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | Chat RAG avec citations | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | Agent d’IA avec outils | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Chat IA élémentaire | OpenAI + Container Apps |

---

## 💰 Coûts à prévoir

Il s’agit de fourchettes indicatives, et non de devis ou de plafonds ; le trafic des modèles, les références de calcul de Search/et la région, ainsi que les fonctionnalités facultatives, peuvent entraîner des coûts supérieurs. Consultez les informations tarifaires à jour de l’exemple choisi avant le provisionnement.

| Environnement | Coût mensuel estimé |
|-------------|----------------------|
| Développement | $80-150 |
| Préproduction | $150-300 |
| Production | $300-3,500+ |

**Nettoyage:** Examinez `azd down` avant de confirmer : pour un projet Foundry nouvellement créé, cette action supprime le groupe de ressources et tout ce qu’il contient. Pour un projet Foundry réutilisé, elle laisse le projet et les ressources de l’agent en place ; suivez les [instructions de nettoyage du parcours](microsoft-foundry-integration.md#7-clean-up-deliberately) pour supprimer séparément les ressources dont vous ne voulez plus.

---

## 🔗 Navigation

| Direction | Chapitre |
|-----------|---------|
| **Précédent** | [Chapitre 1 : Fondements](../chapter-01-foundation/README.md) |
| **Suivant** | [Chapitre 3 : Configuration](../chapter-03-configuration/README.md) |
| **Passer à** | [Chapitre 8 : Modèles de production](../chapter-08-production/README.md) |

---

## 📖 Ressources associées

- [Dépannage de l’IA](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [Bonnes pratiques pour l’IA en production](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->