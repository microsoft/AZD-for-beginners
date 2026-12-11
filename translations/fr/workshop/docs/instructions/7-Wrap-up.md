# 7. Conclusion et prochaines étapes

> [!TIP]
> **LES PRINCIPAUX MESSAGES À RETENIR SONT**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. Ce que vous avez accompli

Félicitations ! Dans cet atelier, vous avez réussi à :

| Module | Réalisation |
|:---|:---|
| **Module 1** | Découvrir Azure Developer CLI et sélectionner un modèle d’IA |
| **Module 2** | Déployer et valider une solution complète d’agents d’IA |
| **Module 3** | Déconstruire le modèle pour en comprendre l’architecture |
| **Module 4** | Explorer la configuration `azure.yaml` et les hooks du cycle de vie |
| **Module 5** | Personnaliser le modèle pour votre propre scénario |
| **Module 6** | Démonter l’infrastructure en toute sécurité et gérer les ressources |

---

## 2. Concepts clés maîtrisés

### Azure Developer CLI (azd)
- `azd init` - Initialiser des projets à partir de modèles
- `azd up` - Approvisionner et déployer en une seule commande
- `azd env` - Gérer les variables d’environnement
- `azd down` - Nettoyer les ressources en toute sécurité

### Structure d’un modèle AZD
- `azure.yaml` - Configuration et hooks de déploiement
- `infra/` - Infrastructure-as-code Bicep
- `src/` - Code source de l’application
- `scripts/` - Scripts d’automatisation et de configuration

### Capacités de Microsoft Foundry
- Service d’agent d’IA pour des assistants intelligents
- File Search et Azure AI Search pour la récupération des connaissances
- Traçage, surveillance et évaluation intégrés
- Red teaming pour valider la sécurité de l’IA

---

## 3. Poursuivez votre parcours d’apprentissage

### Prochaines étapes recommandées

| Parcours | Ressource | Durée |
|:---|:---|:---|
| **Terminer le cours** | [Programme AZD pour les débutants](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | À votre rythme |
| **Essayer un autre modèle** | [Modèles Microsoft Foundry](https://ai.azure.com/templates) | 1-2 heures |
| **Approfondir** | [Documentation Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | En continu |
| **Communauté** | [Discord Azure](https://aka.ms/foundry/discord) | Rejoignez-nous dès aujourd’hui ! |

### Modèles suggérés à essayer ensuite

1. **[Premiers pas avec le chat IA](https://github.com/Azure-Samples/get-started-with-ai-chat)** - Chat de base avec vos données
2. **[Démo Azure Search OpenAI](https://github.com/Azure-Samples/azure-search-openai-demo)** - Modèles RAG avancés
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - Scénarios de vente au détail en entreprise

---

## 4. Défi de l’atelier

Prêt à mettre vos compétences à l’épreuve ? Essayez ces défis :

| Défi | Description | Difficulté |
|:---|:---|:---|
| **1. Scénario multi-agents** | Déployer et personnaliser pour un autre secteur (p. ex., santé, finance) | ⭐⭐ |
| **2. Base de connaissances personnalisée** | Ajouter vos propres fichiers de données et créer un index de recherche personnalisé | ⭐⭐⭐ |
| **3. Déploiement en production** | Configurer CI/CD avec GitHub Actions à l’aide de `azd pipeline config` | ⭐⭐⭐⭐ |

---

## 5. Partagez vos commentaires

Vos commentaires nous aident à améliorer cet atelier !

- **Problèmes GitHub** : [Envoyer des commentaires](https://github.com/microsoft/azd-for-beginners/issues) - ajoutez le tag `Workshop`
- **Discord** : Rejoignez [Microsoft Foundry Discord](https://aka.ms/foundry/discord) - publiez dans `#get-help`
- **Contributions** : Aidez à améliorer l’atelier en envoyant des pull requests !

---

## Merci ! 🎉

Merci d’avoir terminé l’atelier AZD pour les développeurs d’IA. Nous espérons que cette expérience vous a donné les compétences et l’assurance nécessaires pour créer et déployer des applications d’IA sur Azure.

**Continuez à créer, continuez à apprendre, et bienvenue dans la communauté des développeurs Azure AI !**

---

| | |
|:---|:---|
| **📚 Accueil du cours** | [AZD pour les débutants](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 Documentation** | [Documentation Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ Modèles d’IA** | [Modèles Microsoft Foundry](https://ai.azure.com/templates) |
| **💬 Communauté** | [Discord Azure](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->