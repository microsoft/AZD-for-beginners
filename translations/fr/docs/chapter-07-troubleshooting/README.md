# Chapitre 7 : Dépannage et débogage

**📚 Cours**: [AZD pour débutants](../../README.md) | **⏱️ Durée**: 1 à 1,5 heure | **⭐ Difficulté**: Intermédiaire

---

## Aperçu

Ce chapitre vous aide à diagnostiquer et à résoudre les problèmes courants rencontrés avec Azure Developer CLI, des échecs de déploiement aux problèmes propres à l’IA.

> **Périmètre de la vérification:** Les instructions de commande du chapitre ont été vérifiées par rapport à `azd 1.37.2`
> en novembre. La validation distincte des exemples de [décembre](../../examples/VALIDATION.md)
> utilise `azd 1.40.2` et consigne les défaillances réelles des services ainsi que leurs limites.
> Remplacez les noms et les ID des ressources par des valeurs d’exemple ; ne publiez jamais de diagnostics privés bruts.

## Objectifs d’apprentissage

À la fin de ce chapitre, vous pourrez :
- Diagnostiquer les échecs courants de déploiement AZD
- Déboguer les problèmes d’authentification et d’autorisations
- Résoudre les problèmes de connectivité des services d’IA
- Utiliser le portail Azure et l’interface CLI pour le dépannage

---

## 📚 Leçons

| # | Leçon | Description | Durée |
|---|--------|-------------|------|
| 1 | [Problèmes courants](common-issues.md) | Problèmes fréquemment rencontrés | 30 min |
| 2 | [Guide de débogage](debugging.md) | Stratégies de débogage étape par étape | 45 min |
| 3 | [Dépannage de l’IA](ai-troubleshooting.md) | Problèmes propres à l’IA | 30 min |

---

## 🚨 Solutions rapides

### Problèmes d’authentification
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### Échecs de provisionnement
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### Conflits de ressources
Examinez d’abord la ressource existante et les erreurs de déploiement. Ne supprimez pas un environnement partagé ou de production pour résoudre un conflit de nommage. Pour un **nouvel environnement éphémère**, utilisez un nom unique :

```bash
azd env new different-name
azd up
```

### Quota dépassé
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

Modifier `AZURE_LOCATION` ne déplace pas les ressources existantes et peut entraîner des conflits d’emplacement lors d’un nouveau déploiement.

---

## 📋 Référence des codes d’erreur

| Erreur | Cause | Solution |
|-------|-------|----------|
| `AuthenticationError` | Non connecté | `azd auth login` |
| `ResourceNotFound` | Ressource manquante | Vérifiez les noms des ressources |
| `QuotaExceeded` | Limites d’abonnement | Demandez une augmentation de quota |
| `InvalidTemplate` | Erreur de syntaxe Bicep | `az bicep build` |
| `Conflict` | La ressource existe | Utilisez un nouveau nom ou supprimez la ressource |
| `Forbidden` | Autorisations insuffisantes | Vérifiez les rôles RBAC |

---

## 🔄 Réinitialisation et récupération

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

La réinitialisation complète supprime les données et peut modifier les points de terminaison. Effectuez une sauvegarde au préalable et examinez les invites de suppression interactives. `--force --purge` ne convient que pour les environnements éphémères lorsqu’une suppression irréversible est souhaitée.

---

## 🔗 Navigation

| Direction | Chapitre |
|-----------|---------|
| **Précédent** | [Chapitre 6 : Avant le déploiement](../chapter-06-pre-deployment/README.md) |
| **Suivant** | [Chapitre 8 : Production](../chapter-08-production/README.md) |

---

## 📖 Ressources connexes

- [Vérifications préalables au déploiement](../chapter-06-pre-deployment/preflight-checks.md)
- [Guide de configuration](../chapter-03-configuration/configuration.md)
- [Problèmes GitHub d’AZD](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->