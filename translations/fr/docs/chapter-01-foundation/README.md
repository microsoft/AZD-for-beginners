# Chapitre 1 : Fondements et démarrage rapide

**📚 Cours**: [AZD pour les débutants](../../README.md) | **⏱️ Durée**: 75 à 120 minutes, déploiement initial compris ; les exercices supplémentaires prennent plus de temps | **⭐ Complexité**: Débutant

---

## Présentation

Ce chapitre présente Azure Developer CLI (azd) et ses principes fondamentaux. Vous découvrirez les concepts clés, installerez les outils et déploierez votre première application sur Azure.

> **Périmètre de vérification:** Les commandes du chapitre ont été vérifiées par rapport à `azd 1.37.2` en novembre.
> La validation distincte des exemples de [décembre](../../examples/VALIDATION.md) utilise
> `azd 1.40.2` et comprend certaines vérifications en direct sur Azure, mais pas chaque fragment de leçon.

## Objectifs d’apprentissage

À l’issue de ce chapitre, vous pourrez :
- Comprendre ce qu’est Azure Developer CLI et en quoi il diffère d’Azure CLI
- Installer et configurer AZD sur votre plateforme
- Déployer votre première application sur Azure avec `azd up`
- Nettoyer les ressources avec `azd down`

---

## 📚 Leçons

| # | Leçon | Description | Durée |
|---|--------|-------------|------|
| 1 | [Les bases d’AZD](azd-basics.md) | Concepts clés, terminologie et structure de projet | 15 min |
| 2 | [Installation et configuration](installation.md) | Guides d’installation spécifiques à chaque plateforme | 10 min |
| 3 | [Votre premier projet](first-project.md) | Mise en pratique : déployer une application web sur Azure | 20 min |
| 4 | [Utiliser votre propre application](bring-your-own-app.md) | Ajouter azd à un projet existant | 15 min |
| 5 | [Conteneurs de développement et Codespaces](dev-containers.md) | Environnements azd reproductibles avec des conteneurs de développement | 15 min |

---

## ✅ Commencez ici : validez votre configuration

Avant de commencer, vérifiez que votre machine locale est prête à utiliser le modèle du chapitre 1 :

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Si le script signale des outils manquants, installez-les d’abord, puis poursuivez le chapitre.

---

## 🚀 Démarrage rapide

Exécutez ces commandes Bash depuis la racine du dépôt, avec Docker en cours d’exécution. Utilisez l’exemple Flask local
maintenu ; les anciens modèles de liste de tâches sont archivés.

```bash
# Check installation
azd version

# Authenticate for AZD
# Optional: az login if you plan to run Azure CLI commands directly
azd auth login

# Review and deploy the local sample
cd examples/container-app/simple-flask-api
azd up

# Verify before cleanup
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"

# Review the selected environment before confirming removal
azd down
```

Réponse de santé attendue : HTTP 200 avec `"status": "healthy"`. Suivez le
[guide de l’exemple](../../../../examples/container-app/simple-flask-api) pour vérifier les opérations CRUD.
Vérifiez dans Azure que les ressources ont bien été supprimées ; n’utilisez pas force ou purge par défaut.

---

## ✅ Critères de réussite

À l’issue de ce chapitre, vous devriez pouvoir :

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 Navigation

| Direction | Chapitre |
|-----------|---------|
| **Suivant** | [Chapitre 2 : Développement axé sur l’IA](../chapter-02-ai-development/README.md) |
| **Passer au** | [Chapitre 3 : Configuration](../chapter-03-configuration/README.md) |

---

## 📖 Ressources associées

- [Aide-mémoire des commandes](../../resources/cheat-sheet.md)
- [FAQ](../../resources/faq.md)
- [Glossaire](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->