# Chapitre 6 : Planification et validation avant le déploiement

**📚 Cours**: [AZD pour débutants](../../README.md) | **⏱Durée**: 2 à 4 heures de lecture ; temps supplémentaire pour les ateliers adaptés | **⭐ Complexité**: Intermédiaire–avancé

---

## Aperçu

Ce chapitre présente les étapes essentielles de planification et de validation à effectuer avant de déployer votre application. Apprenez à éviter les erreurs coûteuses grâce à une planification adéquate de la capacité, au choix des SKU et aux vérifications préalables.

> **Périmètre de la révision:** Les instructions de commande du chapitre ont été vérifiées par rapport à `azd 1.37.2`
> en novembre. La validation distincte de l’échantillon de [validation de décembre](../../examples/VALIDATION.md)
> utilise `azd 1.40.2` et montre que les aperçus et les quotas ne constituent pas des réservations de capacité
> Les fragments de leçon plus longs ne sont pas des projets de déploiement complets.

## Objectifs d’apprentissage

À l’issue de ce chapitre, vous pourrez :
- Effectuer des vérifications préalables avant le déploiement
- Planifier la capacité et estimer les besoins en ressources
- Choisir les SKU appropriés pour optimiser les coûts
- Configurer Application Insights pour la surveillance
- Comprendre les modèles de coordination multi-agents et leurs exigences de déploiement

---

## 📚 Leçons

| # | Leçon | Description | Durée |
|---|--------|-------------|------|
| 1 | [Vérifications préalables](preflight-checks.md) | Valider la configuration avant le déploiement | 15 min |
| 2 | [Planification de la capacité](capacity-planning.md) | Estimer les besoins en ressources | 20 min |
| 3 | [Choix des SKU](sku-selection.md) | Choisir les niveaux tarifaires appropriés | 15 min |
| 4 | [Application Insights](application-insights.md) | Configurer la surveillance | 20 min |
| 5 | [Modèles de coordination](coordination-patterns.md) | Conception avancée de l’orchestration multi-agents | 60 à 75 min |

---

## 🚀 Démarrage rapide

```bash
# Check subscription quotas
az vm list-usage --location eastus --output table

# Preview infrastructure changes (inspect template hooks before running)
azd provision --preview

# Validate Bicep syntax
az bicep build --file infra/main.bicep

# Check environment configuration
azd env get-values
```

---

## ☑️ Liste de vérification avant le déploiement

### Avant `azd provision`

- [ ] Quota vérifié pour la région
- [ ] SKU choisis de manière appropriée
- [ ] Estimation des coûts examinée
- [ ] Convention de nommage cohérente
- [ ] Sécurité/RBAC configuré

### Avant `azd deploy`

- [ ] Variables d’environnement définies
- [ ] Secrets stockés dans Key Vault
- [ ] Chaînes de connexion vérifiées
- [ ] Vérifications d’intégrité configurées

---

## 💰 Guide de sélection des SKU

| Charge de travail | Développement | Production |
|----------|-------------|------------|
| Container Apps | Consommation | Consommation ou profil de charge de travail dédié, selon la charge mesurée |
| App Service | B1/B2 | P1v3+ |
| Modèles Azure OpenAI | Type de déploiement à l’usage pris en charge | À l’usage ou débit provisionné ; modèle/selon la région |
| AI Search | Gratuit/Basic dans les limites | Niveau Basic ou Standard dimensionné selon l’index, les réplicas et la charge de requêtes |

---

## 🔗 Navigation

| Direction | Chapitre |
|-----------|---------|
| **Précédent** | [Chapitre 5 : Multi-agents](../chapter-05-multi-agent/README.md) |
| **Suivant** | [Chapitre 7 : Dépannage](../chapter-07-troubleshooting/README.md) |

---

## 📖 Ressources connexes

- [Guide de configuration](../chapter-03-configuration/configuration.md)
- [Guide de déploiement](../chapter-04-infrastructure/deployment-guide.md)
- [Problèmes courants](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->