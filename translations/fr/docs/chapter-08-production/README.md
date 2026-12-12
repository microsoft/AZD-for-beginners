# Chapitre 8 : Modèles de production et d’entreprise

**📚 Cours**: [AZD pour les débutants](../../README.md) | **⏱️ Durée**: 2 à 3 heures | **⭐ Complexité**: Avancé

---

## Vue d’ensemble

Ce chapitre présente des modèles de déploiement prêts pour l’entreprise, le renforcement de la sécurité, la surveillance et l’optimisation des coûts pour les charges de travail d’IA en production.

Il s’agit d’une référence architecturale, et non d’un modèle complet déployable en production. Les exemples omettent des détails d’intégration que vous devez fournir et tester dans votre propre application ; la lecture de la liste de vérification ne certifie pas que votre solution est prête pour la production.

> **Mise à jour sur la disponibilité générale de Foundry (2026-11-09):** Utilisez `azd >= 1.37.0` et le bundle 1.0 désormais disponible de manière générale `microsoft.foundry` pour le flux de travail Foundry ; les évaluations sont installées séparément. Consultez [le périmètre de la version et la migration](production-ai-practices.md#recent-release-changes-and-fixes) ainsi que l’ [exemple de pipeline authentifié](production-ai-practices.md#cicd-pipeline-configuration). Il s’agit d’une revue de la documentation, et non d’une validation d’un déploiement en direct ni d’une déclaration générale de disponibilité pour les fonctionnalités facultatives en préversion.

> **Exemple de preuves (2026-12-10):** Consultez le [rapport de validation d’azd 1.40.2](../../examples/VALIDATION.md)
> pour connaître les vérifications spécifiques effectuées sur une application en direct et les lacunes restantes. Ces vérifications ne
> garantissent ni la préparation à la production, ni la résilience, ni le déploiement des modèles présentés ici.

## Objectifs d’apprentissage

À la fin de ce chapitre, vous pourrez :
- Déployer des applications résilientes dans plusieurs régions
- Mettre en œuvre des modèles de sécurité d’entreprise
- Configurer une surveillance complète
- Optimiser les coûts à grande échelle
- Configurer des pipelines d’intégration continue/et de livraison continue avec AZD

---

## 📚 Leçons

| # | Leçon | Description | Durée |
|---|--------|-------------|------|
| 1 | [Bonnes pratiques pour l’IA en production](production-ai-practices.md) | Modèles de déploiement d’entreprise | 90 min |

---

## 🚀 Liste de vérification pour la production

- [ ] Déploiement multirégion pour assurer la résilience
- [ ] Identité managée pour l’authentification (sans clés)
- [ ] Application Insights pour la surveillance
- [ ] Budgets et alertes de coûts configurés
- [ ] Analyse de sécurité activée
- [ ] Intégration continue/et livraison continue dans le pipeline
- [ ] Plan de reprise après sinistre

---

## 🏗️ Modèles d’architecture

### Modèle 1 : IA en microservices

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### Modèle 2 : IA pilotée par les événements

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 Bonnes pratiques de sécurité

```bicep
// Illustrative properties from different resources, NOT a standalone Bicep file.
// Attach identity to the application host:
identity: {
  type: 'SystemAssigned'
}

// AI account properties (also require private endpoints, DNS and app connectivity):
properties: {
  publicNetworkAccess: 'Disabled'
  networkAcls: {
    defaultAction: 'Deny'
  }
}
```

---

## 💰 Optimisation des coûts

| Stratégie | Contrainte principale |
|----------|---------|
| Mise à l’échelle jusqu’à zéro (Container Apps) | Nécessite un déclencheur adapté ; les autres services continuent d’entraîner des coûts |
| Utiliser les niveaux de consommation pour le développement | Comparer les tarifs des services sélectionnés et la charge de travail |
| Mise à l’échelle planifiée | Mise à l’échelle au moyen de l’infrastructure prise en charge/automatisation |
| Réservations/capacité provisionnée | Uniquement lorsque cette option est prise en charge ; les engagements peuvent augmenter les coûts liés aux ressources inutilisées |

Utilisez le [modèle complet de ressource de budget](production-ai-practices.md#2-cost-monitoring-and-budgets) avec une date de début valide, une portée de facturation, des destinataires et des autorisations. Un budget envoie des alertes ; il ne plafonne pas les dépenses. Les économies dépendent de l’utilisation mesurée et ne sont pas garanties sous forme de pourcentages.

---

## 📊 Configuration de la surveillance

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 Navigation

| Direction | Chapitre |
|-----------|---------|
| **Précédent** | [Chapitre 7 : Dépannage](../chapter-07-troubleshooting/README.md) |
| **Cours terminé** | [Accueil du cours](../../README.md) |

---

## 📖 Ressources connexes

- [Guide des agents d’IA](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [Solutions multi-agents](../chapter-05-multi-agent/README.md)
- [Exemple de microservices](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->