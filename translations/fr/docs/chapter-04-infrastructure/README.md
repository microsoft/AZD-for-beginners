# Chapitre 4 : Infrastructure en tant que code et déploiement

**📚 Cours**: [AZD pour débutants](../../README.md) | **⏱️ Durée**: 2 à 3 heures de lecture ; prévoyez du temps supplémentaire pour les exercices de déploiement | **⭐ Complexité**: Intermédiaire

---

## Vue d’ensemble

Ce chapitre présente les modèles d’infrastructure en tant que code (IaC) avec des modèles Bicep, le provisionnement des ressources et des stratégies de déploiement à l’aide d’Azure Developer CLI.

> **Périmètre de la vérification:** Les commandes du chapitre ont été vérifiées par rapport à `azd 1.37.2` en novembre.
> La validation distincte [de l’échantillon de décembre](../../examples/VALIDATION.md) utilise
> `azd 1.40.2` et comprend certaines vérifications en direct sur Azure, et non chaque fragment de leçon.

## Objectifs d’apprentissage

À la fin de ce chapitre, vous serez en mesure de :
- Comprendre la structure et la syntaxe des modèles Bicep
- Provisionner des ressources Azure avec `azd provision`
- Déployer des applications avec `azd deploy`
- Mettre en œuvre des stratégies de déploiement bleu-vert et progressif

---

## 📚 Leçons

| # | Leçon | Description | Durée |
|---|--------|-------------|------|
| 1 | [Provisionnement des ressources](provisioning.md) | Gestion des ressources Azure avec AZD | 45 min |
| 2 | [Guide de déploiement](deployment-guide.md) | Stratégies de déploiement d’applications | 45 min |
| 3 | [Créer votre propre modèle](custom-templates.md) | Créer et publier des modèles azd réutilisables | 30 min |

---

## 🚀 Démarrage rapide

Depuis la racine du dépôt, utilisez l’exemple Flask maintenu, avec Docker en cours d’exécution.
Commencez par prévisualiser, puis provisionnez et déployez uniquement dans l’environnement d’apprentissage de votre choix.

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new infrastructure-practice

# Preview what will be created
azd provision --preview

# Provision infrastructure only
azd provision

# Deploy code only
azd deploy

# Verify the application, not just provisioning
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Sinon, `azd up` combine le provisionnement et le déploiement ; ne l’exécutez pas comme
une étape supplémentaire obligatoire. Après vérification, examinez `azd down` et confirmez
la suppression des ressources de l’environnement sélectionné.

---

## 📁 Structure du projet AZD

```
my-project/
├── azure.yaml            # ← Project definition
├── infra/                # ← Infrastructure as Code
│   ├── main.bicep        # Entry point
│   ├── main.parameters.json
│   └── modules/          # Reusable components
│       ├── web.bicep
│       └── database.bicep
└── src/                  # Application code
    └── api/
```

---

## 🔧 Commandes essentielles

| Commande | Description |
|---------|-------------|
| `azd init` | Initialiser le projet |
| `azd provision` | Créer des ressources Azure |
| `azd deploy` | Déployer le code de l’application |
| `azd up` | provisionner + déployer |
| `azd down` | Examiner et supprimer les ressources gérées de l’environnement sélectionné |

---

## 🔗 Navigation

| Direction | Chapitre |
|-----------|---------|
| **Précédent** | [Chapitre 3 : Configuration](../chapter-03-configuration/README.md) |
| **Suivant** | [Chapitre 5 : Solutions multi-agents](../chapter-05-multi-agent/README.md) |

---

## 📖 Ressources associées

- [Vérifications préalables au déploiement](../chapter-06-pre-deployment/README.md)
- [Exemples d’applications conteneurisées](../../examples/container-app/README.md)
- [Exemple d’application de base de données](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->