# Conteneurs de développement et GitHub Codespaces pour azd

**Navigation du chapitre:**
- **📚 Page d’accueil du cours**: [AZD pour les débutants](../../README.md)
- **📖 Chapitre actuel**: Chapitre 1 - Fondements et démarrage rapide
- **⬅️ Précédent**: [Apportez votre propre application](bring-your-own-app.md)
- **🚀 Chapitre suivant**: [Chapitre 2 : Développement axé sur l’IA](../chapter-02-ai-development/README.md)

> Cible de l’examen des commandes et de la configuration : `azd 1.37.2` (novembre 2026). La création des conteneurs et les déploiements Azure n’ont pas été exécutés dans le cadre de cet examen.

## Introduction

Installer azd, le bon environnement d’exécution de langage, Docker et Azure CLI sur chaque machine est fastidieux — et c’est la principale raison pour laquelle un tutoriel qui « fonctionne sur ma machine » échoue chez quelqu’un d’autre. Un **conteneur de développement** résout ce problème en décrivant l’ensemble de votre chaîne d’outils dans un fichier. Toute personne qui ouvre le projet dans VS Code ou GitHub Codespaces obtient exactement le même environnement, avec azd déjà installé. Cette leçon vous montre comment en ajouter un.

## Objectifs d’apprentissage

À la fin de cette leçon, vous pourrez :
- Comprendre ce qu’est un conteneur de développement et pourquoi il est utile avec azd
- Ajouter un fichier `.devcontainer/devcontainer.json` minimal à un projet
- Inclure azd, Azure CLI et Docker à l’aide des *fonctionnalités Dev Container*
- Ouvrir le projet dans GitHub Codespaces ou VS Code

## Résultats d’apprentissage

Après avoir terminé cette leçon, vous pourrez :
- Créer un fichier `devcontainer.json` pour un projet azd
- Ajouter azd et les outils Azure sans installation manuelle
- Exécuter `azd up` depuis un conteneur ou un Codespace

---

## Qu’est-ce qu’un conteneur de développement ?

Un conteneur de développement est un environnement de développement basé sur Docker, défini par un fichier `.devcontainer/devcontainer.json` dans votre dépôt. Lorsque vous ouvrez le projet :

- **VS Code** (avec l’extension Dev Containers) crée le conteneur et s’y connecte.
- **GitHub Codespaces** crée le même conteneur dans le cloud et fournit un éditeur accessible depuis un navigateur.

Dans les deux cas, chaque contributeur dispose des mêmes outils — fini les dépannages du type « as-tu installé azd ? ».

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## Étape 1 : créer le fichier devcontainer

Créez `.devcontainer/devcontainer.json` à la racine de votre projet :

```json
{
  "name": "azd-project",
  "image": "mcr.microsoft.com/devcontainers/base:bookworm",
  "features": {
    "ghcr.io/devcontainers/features/azure-cli:1": {},
    "ghcr.io/azure/azure-dev/azd:0": { "version": "1.40.2" },
    "ghcr.io/devcontainers/features/docker-in-docker:2": {},
    "ghcr.io/devcontainers/features/node:1": {}
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-azuretools.azure-dev",
        "ms-azuretools.vscode-bicep"
      ]
    }
  },
  "forwardPorts": [3000],
  "postCreateCommand": "azd version"
}
```

Rôle de chaque élément :

| Élément | Fonction |
|-----|---------|
| `image` | Le système d’exploitation de base du conteneur |
| `features` | Installateurs préconfigurés — ici : Azure CLI, **azd**, Docker et Node.js |
| `customizations.vscode.extensions` | Installe automatiquement les extensions VS Code azd et Bicep |
| `forwardPorts` | Rend le port de votre application accessible dans votre navigateur |
| `postCreateCommand` | S’exécute une fois la création du conteneur terminée (ici, une vérification de bon fonctionnement) |

> La version de la fonctionnalité (`azd:0`) et la version de l’interface de ligne de commande installée sont différentes. Définissez l’option `version` sur `"1.40.2"` pour épingler la version de l’interface de ligne de commande ; n’utilisez pas une version de l’interface de ligne de commande comme étiquette de la fonctionnalité. Cette épingle a été mise à jour le 10 décembre 2026 ; l’examen de novembre ci-dessus reste historique.

Le dépôt du cours utilise l’image de développement Python 3.15/Debian Bookworm
et Node.js 26 LTS. Les images de l’application ont été testées séparément ;
cela ne certifie pas une création complète de Codespaces ou de fonctionnalité Dev Containers.

---

## Étape 2 : adapter la fonctionnalité au langage de votre application

Remplacez la fonctionnalité `node` par celle qui correspond au langage utilisé par votre application :

```jsonc
// Python project
"ghcr.io/devcontainers/features/python:1": {},

// .NET project
"ghcr.io/devcontainers/features/dotnet:2": {},

// Java project
"ghcr.io/devcontainers/features/java:1": {},

// Go project
"ghcr.io/devcontainers/features/go:1": {}
```

Conservez `docker-in-docker` lors de la création d’images en local. Une création configurée à distance via ACR (`docker.remoteBuild: true`) est une autre possibilité ; le type d’hôte ne nécessite pas toujours Docker en local.

---

## Étape 3 : l’ouvrir

**Dans VS Code:**
1. Installez l’extension **Dev Containers** .
2. Ouvrez le dossier du projet.
3. Cliquez sur **Rouvrir dans un conteneur** lorsque vous y êtes invité (ou exécutez *Dev Containers : Rouvrir dans un conteneur*).

**Dans GitHub Codespaces:**
1. Poussez le dépôt vers GitHub.
2. Cliquez sur **Code → Codespaces → Créer un codespace sur main**.
3. Attendez la création du conteneur — azd sera prêt dans le terminal.

Si la commande post-création du dépôt ne parvient pas à télécharger les paquets Python en raison
d’un échec de négociation TLS, vérifiez d’abord votre réseau et les consignes de votre organisation.
Si vous faites confiance au miroir public Tsinghua PyPI et que vous êtes autorisé à l’utiliser, vous pouvez
relancer la commande une fois dans le terminal du conteneur sans modifier la configuration
du conteneur :

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

Cela envoie les requêtes de téléchargement des paquets à ce miroir tiers et maintient la
vérification TLS activée. Il s’agit d’une solution de contournement facultative, pas d’une obligation.

---

## Étape 4 : déployer depuis le conteneur

azd est déjà installé dans le conteneur ; le flux de travail habituel fonctionne donc directement :

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **Pourquoi `--use-device-code`?** Dans un conteneur distant ou un Codespace, aucun navigateur local ne peut être ouvert pour la redirection ; la connexion par code d’appareil est donc la méthode fiable. Vous devrez saisir un code dans un onglet de navigateur pour terminer la connexion.

---

## Problèmes courants

| Problème | Solution |
|---------|-----|
| `azd up` ne parvient pas à créer une image | Ajoutez la fonctionnalité `docker-in-docker` correspondante |
| La connexion par navigateur se bloque dans Codespaces | Utilisez `azd auth login --use-device-code` |
| Les outils diffèrent d’un membre de l’équipe à l’autre | Épinglez la version de l’interface de ligne de commande via l’option `version` de la fonctionnalité azd et épinglez les environnements d’exécution de langage |
| L’application est inaccessible dans le navigateur | Ajoutez le port à `forwardPorts` |

---

## Résumé

- Un conteneur de développement permet de reproduire à l’identique la chaîne d’outils azd de toute l’équipe.
- Ajoutez azd, Azure CLI et Docker à l’aide des fonctionnalités *Dev Container*.
- Adaptez la fonctionnalité de langage à votre application et conservez `docker-in-docker` pour les hôtes de conteneurs.
- Utilisez la connexion par code d’appareil dans Codespaces.

---

## 🔗 Navigation

| Direction | Ressource |
|-----------|----------|
| **Précédent** | [Apportez votre propre application](bring-your-own-app.md) |
| **Accueil du chapitre** | [Chapitre 1 : Fondements et démarrage rapide](README.md) |
| **Chapitre suivant** | [Chapitre 2 : Développement axé sur l’IA](../chapter-02-ai-development/README.md) |

## 📖 Ressources associées

- [Installation et configuration](installation.md)
- [Aide-mémoire des commandes](../../resources/cheat-sheet.md)
- [Spécification officielle Dev Containers](https://containers.dev/)
- [Fonctionnalité de conteneur de développement azd](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->