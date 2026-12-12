# Chapitre 3 : Configuration et authentification

**📚 Cours**: [AZD pour débutants](../../README.md) | **⏱️ Durée**: 90 à 150 minutes, pratique de l’intégration comprise | **⭐ Complexité**: Intermédiaire

---

## Vue d’ensemble

Ce chapitre traite de la configuration des environnements, des modèles d’authentification et des bonnes pratiques de sécurité pour les déploiements avec Azure Developer CLI.

> **Périmètre de la vérification:** Les commandes du chapitre ont été vérifiées par rapport à `azd 1.37.2` en novembre.
> La validation distincte de [l’exemple de décembre](../../examples/VALIDATION.md) utilise
> `azd 1.40.2` et comprend certaines vérifications Azure en direct, mais pas chaque fragment de leçon.

## Objectifs d’apprentissage

À la fin de ce chapitre, vous pourrez :
- Maîtriser la hiérarchie de configuration d’AZD
- Gérer plusieurs environnements (dev, staging, prod)
- Mettre en œuvre une authentification sécurisée avec des identités managées
- Configurer des paramètres propres à chaque environnement

---

## 📚 Leçons

| # | Leçon | Description | Durée |
|---|--------|-------------|------|
| 1 | [Guide de configuration](configuration.md) | Configuration et gestion des environnements | 30 min |
| 2 | [Authentification et sécurité](authsecurity.md) | Modèles d’identité managée et de RBAC | 30 min |

---

## 🚀 Démarrage rapide

Exécutez la commande depuis la racine d’une application **azd déjà initialisée**, et non depuis le dépôt du cours. Utilisez des noms d’environnement inutilisés si ceux-ci existent déjà.

```bash
# Create multiple environments
azd env new dev
azd env new staging
azd env new prod

# Switch environments
azd env select prod

# Set environment variables
azd env set AZURE_LOCATION eastus
azd env set SKU_NAME P1v3

# View configuration
azd env get-values
```

`SKU_NAME` est donné à titre d’illustration : il n’affecte l’infrastructure que si votre modèle l’utilise explicitement. Les valeurs ordinaires `azd env set` sont enregistrées localement en texte brut ; elles ne constituent pas un stockage sécurisé des secrets.

---

## 🔧 Hiérarchie de configuration

Distinguez bien trois surfaces de configuration : les préférences globales (`azd config`), la structure du projet (`azure.yaml`), et les valeurs propres à chaque environnement (`azd env`). Les indicateurs ne remplacent que les paramètres qu’ils prennent effectivement en charge ; il n’existe pas de mécanisme universel qui superpose des variables d’environnement arbitraires à `azure.yaml` ou à Bicep.

---

## 🔐 Bonnes pratiques de sécurité

```bash
# Runtime managed identity must be enabled in infrastructure and granted RBAC.
# To authenticate azd itself on an Azure host with an assigned identity:
# azd auth login --managed-identity

# Check AZD authentication status
azd auth login --check-status

# Optional: verify Azure CLI context if you plan to run az commands
az account show

# Re-authenticate if needed
azd auth login

# Optional: refresh Azure CLI authentication for az commands
az login
```

---

## 🔗 Navigation

| Direction | Chapitre |
|-----------|---------|
| **Précédent** | [Chapitre 2 : Développement avec l’IA](../chapter-02-ai-development/README.md) |
| **Suivant** | [Chapitre 4 : Infrastructure](../chapter-04-infrastructure/README.md) |

---

## 📖 Ressources connexes

- [Vérifications préalables au déploiement](../chapter-06-pre-deployment/README.md)
- [Dépannage](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->