# 4. Configurer un modèle

> [!TIP]
> **À la fin de ce module, vous serez en mesure de :**

    - [ ] Explain the purpose and structure of `azure.yaml`
    - [ ] Distinguish application services, infrastructure parameters, and lifecycle hooks
    - [ ] Configure the selected environment using inputs supported by the template
    - [ ] **Lab 4:** Review a configuration change before provisioning it

---

## 1. Commencez par le modèle réel

Ouvrez le [`azure.yaml` dans Bien démarrer avec les agents IA](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/azure.yaml) dans le dépôt que vous avez initialisé. Le modèle en amont peut changer indépendamment de cet atelier. L'**extrait** suivant a été vérifié le 4 novembre 2026 ; il ne remplace pas le fichier complet :

```yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json
name: azd-get-started-with-ai-agents
metadata:
  template: azd-get-started-with-ai-agents@2.5.0
requiredVersions:
  azd: ">=1.14.0"
services:
  api_and_frontend:
    project: ./src
    language: py
    host: containerapp
    docker:
      image: api_and_frontend
      remoteBuild: true
```

- `name` identifie le projet AZD ; `metadata.template` enregistre la version du modèle.
- `requiredVersions.azd` correspond à la version minimale du modèle, et non à une recommandation de rester sur une ancienne version de l’interface de ligne de commande. Utilisez une version actuelle et prise en charge d’AZD.
- `services` définit les cibles de déploiement de l’application. Ce modèle déploie son API Python et son interface utilisateur en tant qu’un seul service Container Apps.
- `project` est relatif à `azure.yaml`.
- `remoteBuild` demande une compilation de conteneur à distance. Votre identité doit toujours disposer des autorisations Azure requises.

Les fichiers Bicep du modèle sous `infra/`, et non la seule liste `services`, déclarent des ressources telles que Microsoft Foundry, les déploiements de modèles, le stockage et la recherche IA facultative.

## 2. Comprendre les hooks du cycle de vie

Examinez la section `hooks` et les scripts référencés avant d’exécuter le modèle. La version examinée contient :

| Hook | Objectif | Comportement important |
|------|---------|--------------------|
| `preup` | Valider les entrées de l’environnement du modèle avant le flux de travail `up` | Les scripts shell propres à chaque plateforme peuvent interrompre le flux de travail en cas d’échec |
| `postdeploy` | Exécuter la configuration propre au modèle après le déploiement de l’application | Examinez `continueOnError` et la sortie du script ; un déploiement réussi ne prouve pas que toutes les tâches de configuration ont abouti |

Cette version ne contient **pas** le hook `postprovision` / `write_env` plus ancien présenté dans les documents antérieurs de l’atelier. Ne copiez pas de références à des scripts de hook qui n’existent plus.

Les clés de hook sélectionnent les événements du cycle de vie ; `posix` et `windows` sélectionnent les implémentations de plateforme. `shell`, `run`, `interactive` et `continueOnError` contrôlent l’exécution. Ce sont des scripts exécutables avec vos autorisations : examinez-les comme vous le feriez pour du code d’application.

Consultez la [documentation sur les hooks AZD](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility) pour connaître le cycle de vie complet.

## 3. Suivre les entrées de l’environnement jusqu’à l’infrastructure

Exécutez ces commandes depuis le dépôt d’exemple initialisé :

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

Examinez `infra/main.parameters.json` pour voir quelles variables d’environnement le modèle utilise réellement. Définir un nom arbitraire avec `azd env set` ne modifie pas automatiquement une ressource Azure.

Les valeurs par défaut examinées comprennent :

| Entrée | Valeur par défaut / objectif |
|-------|-------------------|
| `AZURE_AI_AGENT_MODEL_NAME` | `gpt-5-mini` |
| `AZURE_AI_AGENT_MODEL_VERSION` | `2025-08-07` |
| `AZURE_AI_AGENT_DEPLOYMENT_SKU` | `GlobalStandard` |
| `AZURE_AI_AGENT_DEPLOYMENT_CAPACITY` | `80` ; les unités de quota dépendent du modèle et du type de déploiement |
| `AZURE_AI_EMBED_MODEL_NAME` | `text-embedding-3-small` |
| `AZURE_AI_EMBED_DIMENSIONS` | `1536` |
| `USE_APPLICATION_INSIGHTS` | `true` |
| `USE_AZURE_AI_SEARCH_SERVICE` | `false` |
| `ENABLE_AZURE_MONITOR_TRACING` | `false` |
| `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` | `false` ; laissez cette option désactivée tant que le traitement des données n’a pas été examiné |

Il s’agit d’entrées propres à l’exemple, et non de paramètres AZD globaux. Consultez la [documentation sur la prise en charge des modèles et des régions](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support) ainsi que le quota de votre abonnement avant de choisir un modèle, une référence SKU, une capacité ou un emplacement. Ne considérez pas chaque unité de capacité comme équivalant à 1 000 jetons par minute.

Pour sélectionner un autre modèle de conversation, mettez à jour ensemble son **nom, sa version, son format, sa référence SKU et sa capacité** compatibles, en suivant le [guide de personnalisation de l’exemple](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md). Modifier uniquement le nom peut entraîner une incompatibilité de version ou de type de déploiement.

## 4. Atelier : activer la recherche et le traçage facultatifs

> [!WARNING]
> **Ces paramètres peuvent ajouter des ressources facturables**

    Check the planned resources and current Azure prices first. Provisioning preview is not a cost estimator. Enabling search does not create your custom document index or ingest a product catalog automatically.

```bash
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd env set USE_APPLICATION_INSIGHTS true
azd env set ENABLE_AZURE_MONITOR_TRACING true

# Inspect the infrastructure changes and any configured preview hooks
azd provision --preview

# Apply the resource changes and deploy the application
azd up
```

Les modifications de l’infrastructure nécessitent un provisionnement ; `azd deploy` ne déploie que les services d’application. Pour l’indexation de recherche et les options de récupération prises en charge, suivez le [guide AI Search](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md). Pour la surveillance, suivez le [guide d’observabilité](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md).

N’activez pas la capture du contenu des invites et des réponses sur des données client réelles sans le consentement requis, les contrôles d’accès, une politique de conservation et la rédaction.

## 5. Ressources existantes et CI/CD

Pour réutiliser un projet Foundry, suivez les [instructions sur les ressources existantes](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md#use-existing-resources) de l’exemple. Définir `AZURE_EXISTING_AIPROJECT_RESOURCE_ID` modifie le chemin de déploiement ; dans ce scénario, le modèle ne crée pas Application Insights ni AI Search pour vous. Vérifiez explicitement les dépendances, les attributions de rôles et les déploiements de modèles.

La section `pipeline.variables` contrôle les valeurs transmises à un pipeline généré ; ce n’est pas un magasin de secrets et elle ne crée pas de ressources Azure. Privilégiez l’identité managée dans l’application et OIDC pour CI/CD. Les fichiers d’environnement AZD sont en texte brut et ne doivent pas être ajoutés au dépôt.

AZD prend en charge l’importation d’un fichier dotenv fiable préparé localement :

```bash
azd env set --file .env
```

Examinez ce fichier avant de l’importer et n’affichez pas les fichiers d’environnement contenant des secrets dans des terminaux partagés ou les journaux CI.

## 6. Vérifiez votre compréhension

- Quel service `azure.yaml` déploie l’application ?
- Quel paramètre d’infrastructure utilise chaque valeur que vous avez modifiée ?
- Quelles modifications nécessitent un provisionnement plutôt qu’un simple déploiement ?
- La région et l’abonnement sélectionnés prennent-ils en charge le modèle et le quota ?
- Tous les hooks de configuration ont-ils réussi, et pouvez-vous vérifier le comportement de l’application déployée ?

Continuez avec [Personnaliser un modèle](5-Customize-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->