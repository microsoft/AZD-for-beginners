# 1. Choisir un modèle

> [!TIP]
> **À la fin de ce module, vous serez en mesure de :**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. Une analogie avec la construction

Construire _à partir de zéro_ une application d’IA moderne, prête pour l’entreprise, peut être intimidant. C’est un peu comme construire soi-même sa nouvelle maison, brique par brique. Oui, c’est possible ! Mais ce n’est pas la manière la plus efficace d’obtenir le résultat souhaité !

À la place, nous commençons souvent par un _plan de conception_ existant et travaillons avec un architecte pour l’adapter à nos besoins. C’est exactement l’approche à adopter pour créer des applications intelligentes. Tout d’abord, trouvez une bonne architecture de conception adaptée à votre domaine de problème. Ensuite, travaillez avec un architecte de solutions pour personnaliser et développer la solution en fonction de votre scénario.

Mais où trouver ces plans de conception ? Et comment trouver un architecte prêt à nous apprendre à personnaliser et à déployer nous-mêmes ces plans ? Dans cet atelier, nous répondons à ces questions en vous présentant trois technologies :

1. [Azure Developer CLI](https://aka.ms/azd) - un outil open source qui accélère le parcours du développeur, du développement local (build) au déploiement dans le cloud (ship).
1. [Microsoft Foundry Templates](https://ai.azure.com/templates) - des dépôts open source standardisés contenant des exemples de code, ainsi que des fichiers d’infrastructure et de configuration pour déployer une architecture de solution d’IA.
1. [GitHub Copilot Agent Mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) - un agent de programmation s’appuyant sur les connaissances d’Azure, qui peut nous guider dans l’exploration de la base de code et la modification de celle-ci en utilisant le langage naturel.

Avec ces outils, nous pouvons maintenant _découvrir_ le modèle approprié, le _déployer_ pour vérifier qu’il fonctionne et le _personnaliser_ en fonction de nos scénarios spécifiques. Voyons comment ils fonctionnent.


---

## 2. Azure Developer CLI

[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (ou `azd`) est un outil open source en ligne de commande qui peut accélérer votre parcours du code au cloud grâce à un ensemble de commandes conviviales pour les développeurs, qui fonctionnent de manière cohérente dans votre IDE (développement) et vos environnements CI/CD (DevOps).

Avec `azd`, votre parcours de déploiement peut se résumer à :

- `azd init` - Initialise un nouveau projet d’IA à partir d’un modèle AZD existant.
- `azd up` - Provisionne l’infrastructure et déploie votre application en une seule étape.
- `azd monitor` - Fournit une surveillance et des diagnostics en temps réel pour votre application déployée.
- `azd pipeline config` - Configure des pipelines CI/CD pour automatiser le déploiement sur Azure.

**🎯 | EXERCICE**: <br/> Explorez dès maintenant l’outil en ligne de commande `azd` dans votre environnement d’atelier actuel. Il peut s’agir de GitHub Codespaces, d’un conteneur de développement ou d’un clone local avec les prérequis installés. Commencez par saisir cette commande pour voir ce que l’outil peut faire :

```bash title="" linenums="0"
azd help
```

![Flux](../../../../../translated_images/fr/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. Le modèle AZD

Pour que `azd` puisse y parvenir, il doit connaître l’infrastructure à provisionner, les paramètres de configuration à appliquer et l’application à déployer. C’est là qu’interviennent les [modèles AZD](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp).

Les modèles AZD sont des dépôts open source qui associent des exemples de code aux fichiers d’infrastructure et de configuration nécessaires au déploiement de l’architecture de solution.
En adoptant une approche _Infrastructure as Code_ (IaC), ils permettent de gérer les définitions de ressources des modèles et les paramètres de configuration dans le contrôle de version (comme le code source de l’application), créant ainsi des flux de travail réutilisables et cohérents pour les utilisateurs du projet.

Lorsque vous créez ou réutilisez un modèle AZD pour _votre_ scénario, posez-vous les questions suivantes :

1. Que construisez-vous ? → Existe-t-il un modèle contenant du code de démarrage pour ce scénario ?
1. Comment votre solution est-elle architecturée ? → Existe-t-il un modèle qui comporte les ressources nécessaires ?
1. Comment votre solution est-elle déployée ? → Pensez à `azd deploy` avec des hooks de prétraitement et de post-traitement !
1. Comment pouvez-vous l’optimiser davantage ? → Pensez à la surveillance intégrée et aux pipelines d’automatisation !

**🎯 | EXERCICE**: <br/> 
Consultez la galerie [Awesome AZD](https://azure.github.io/awesome-azd/) et utilisez les filtres pour explorer les plus de 250 modèles actuellement disponibles. Voyez si vous pouvez en trouver un qui correspond aux exigences de _votre_ scénario.

![Code](../../../../../translated_images/fr/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. Modèles d’applications d’IA

Pour les applications basées sur l’IA, Microsoft propose des modèles spécialisés intégrant **Microsoft Foundry** et **Foundry Agents**. Ces modèles accélèrent la création d’applications intelligentes prêtes pour la production.

### Modèles Microsoft Foundry et Foundry Agents

Sélectionnez un modèle ci-dessous à déployer. Chaque modèle est disponible sur [Awesome AZD](https://azure.github.io/awesome-azd/) et peut être initialisé à l’aide d’une seule commande.

| Modèle | Description | Commande de déploiement |
|----------|-------------|----------------|
| **[Discussion IA avec RAG](https://github.com/Azure-Samples/azure-search-openai-demo)** | Application de discussion dont les réponses s’appuient sur la recherche | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[Démarrer avec les agents d’IA](https://github.com/Azure-Samples/get-started-with-ai-agents)** | Application de discussion reposant sur un agent ; utilisée tout au long de cet atelier | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[Démarrer avec la discussion IA](https://github.com/Azure-Samples/get-started-with-ai-chat)** | Application de discussion IA de base | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

Il s’agit de solutions alternatives : initialisez **un seul** modèle dans son propre répertoire vide. L’argument final `.` sélectionne ce répertoire ; si vous l’omettez avec les versions actuelles d’AZD, un sous-répertoire portant le nom du modèle sera créé. L’initialisation télécharge un projet ; `azd up` effectue le déploiement facturable, après que vous avez vérifié les prérequis, les ressources, la prise en charge de la région et les quotas.

### Démarrage rapide

1. **Parcourir les modèles** : Visitez [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) et filtrez par `AI`, `Agents` ou `Microsoft Foundry`
2. **Sélectionner votre modèle** : Choisissez-en un qui correspond à votre cas d’utilisation
3. **Initialiser** : Exécutez la commande `azd init` pour le modèle choisi
4. **Déployer** : Exécutez `azd up` pour provisionner et déployer

**🎯 | EXERCICE**: <br/>
Sélectionnez l’un des modèles ci-dessus en fonction de votre scénario :

- **Vous poursuivez cet atelier ?** → Choisissez **Démarrer avec les agents d’IA**
- **Vous créez une application de discussion basée sur la recherche ?** → Découvrez séparément **Discussion IA avec RAG**
- **Besoin d’une autre architecture ?** → Parcourez la galerie et vérifiez le dépôt, l’état de l’implémentation et les prérequis

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **Découvrez d’autres modèles**
> La [galerie Awesome AZD](https://azure.github.io/awesome-azd/) contient plus de 250 modèles. Utilisez les filtres pour trouver des modèles qui répondent à vos exigences spécifiques en matière de langage, de framework et de services Azure.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->