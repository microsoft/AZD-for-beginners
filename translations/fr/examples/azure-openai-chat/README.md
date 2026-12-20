# Chat Azure OpenAI sans mot de passe

Cet exemple intermédiaire crée un **compte Microsoft Foundry, un projet,
et un déploiement de modèle dédiés**, puis exécute une interface CLI de chat Python sur votre machine. Elle utilise
l’authentification Microsoft Entra et l’API OpenAI **v1 Responses API**. Aucune clé API, aucun mot de passe,
aucun secret Key Vault ni aucune application de chat hébergée ne sont nécessaires.

La valeur par défaut est `gpt-6.1-sol`, version `2026-09-29`, `GlobalStandard`, capacité de 10.
Le catalogue de modèles Azure indiquait cette version comme `GenerallyAvailable` dans la région East US 2
au 10 décembre 2026. La disponibilité et les quotas dépendent de votre abonnement. Consultez
le catalogue actuel et les [recommandations sur le cycle de vie des modèles](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
avant le déploiement ; ne sélectionnez pas de versions dépréciées ou retirées.

## Ce que vous allez apprendre

- Provisionnez un projet et un modèle Foundry isolés avec azd/Bicep.
- Accordez à l’identité connectée `Cognitive Services OpenAI User` l’accès.
- Utilisez le renouvellement automatique des jetons sans enregistrer d’identifiants dans l’application.
- Conservez l’historique des conversations localement et interprétez l’utilisation sans inventer de coûts.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Prérequis

Utilisez la version stable actuelle [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(version vérifiée : **1.40.2**), Azure CLI et Python **3.11+**. Le compte qui effectue
le déploiement doit être autorisé à créer des ressources Foundry, des déploiements de modèles et des
attributions de rôles. L’inférence utilise l’identité connectée, et non les seules
autorisations de gestion des ressources.

```bash
azd auth login
az login
azd version
az version
```

Sélectionnez l’abonnement prévu pour chaque outil. Ne copiez pas de jetons ni de détails de compte
dans le code source, les captures d’écran, les rapports de problèmes ou les descriptions de PR.

## Approvisionner et exécuter

Depuis la racine du dépôt, initialisez l’environnement de l’exemple :

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

Examinez les modifications apportées à la ressource et à l’attribution des rôles avant d’accepter. Il n’y a aucun
service d’application dans `azure.yaml`; `azd provision` crée l’infrastructure.
Le projet s’appelle `chat-learning` dans le compte nouvellement créé.

**Bash:**

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

**PowerShell:**

```powershell
$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT
$env:AZURE_OPENAI_MODEL = azd env get-value AZURE_OPENAI_MODEL
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r src\requirements.txt
python src\chat.py
```

Attendu : le nom du modèle et la limite de jetons apparaissent, suivis de `You:`.
une brève salutation. Une réponse réussie comprend du texte et un nombre de jetons non nul.
Le SDK utilise `DefaultAzureCredential` et actualise automatiquement les jetons.
L’authentification par clé locale est désactivée sur le compte.

Commandes : `stats`, `clear`, et `quit`/`exit`. `clear` supprime l'historique des conversations
mais préserve les totaux d'utilisation de la session. Les requêtes définissent `store=False`; l'application
ne conserve son historique qu'en mémoire. Cela ne garantit pas l'absence de journalisation ou de conservation des données côté service
: consultez les politiques de traitement des données de votre service.

## Configuration et coûts

| Variable d’exécution | Signification |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Point de terminaison de ressource HTTPS requis, sans chemin d’API |
| `AZURE_OPENAI_MODEL` | Nom du déploiement ; valeur par défaut `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Budget de sortie, raisonnement inclus ; valeur par défaut : 4096, plage : 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | Tarif USD facultatif par tranche de 1 000 jetons d’entrée |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | Tarif USD facultatif par tranche de 1 000 jetons de sortie |

Définissez **les deux** tarifs ou aucun des deux. Sans eux, la CLI indique `not configured`,
pas une estimation trompeuse de zéro dollar. Les tarifs ne sont jamais déduits d’un déploiement
nom. Les estimations configurées ne tiennent pas compte des remises sur les entrées mises en cache, des SKU/région
différences, des nouvelles tentatives ou des taxes ; vérifiez [les tarifs actuels](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

Pour sélectionner un autre modèle actuel, modifiez `openAIModelName`, `openAIModelVersion`,
et `openAICapacity` dans `infra/main.bicep`, vérifiez le cycle de vie du catalogue/SKU/quota, et
réapprovisionnez. Une variable de modèle d’exécution ne sélectionne qu’un déploiement existant.
L’exemple omet délibérément la température, qui n’est pas prise en charge par tous les
modèles de raisonnement. Il utilise `max_output_tokens` plutôt que l’ancien `max_tokens`.

## Vérifier et résoudre les problèmes

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Il s’agit de tests de régression simulés, pas d’une preuve d’inférence dans le cloud. Vérifiez l’inférence en direct
en exécutant la CLI après le provisionnement. Testez le contexte en lui demandant de se souvenir
`cedar`, puis en lui demandant quel mot vous avez indiqué. La formulation exacte du modèle varie.

- **403:** vérifiez le locataire connecté et `Cognitive Services OpenAI User` le rôle ;
  la propagation des nouvelles attributions de rôle peut prendre plusieurs minutes.
- **404:** vérifiez le point de terminaison, le nom du déploiement, l’état du modèle et l’environnement sélectionné.
- **429:** patientez et vérifiez le quota régional. Les échanges ayant échoué ne sont pas enregistrés dans l’historique local.
- **Réponse incomplète:** augmentez le budget de jetons de sortie ou examinez les filtres de contenu.
- **Longue conversation:** utilisez `clear`; l’exemple ne réduit pas le contexte.

Les points de terminaison publics sont activés à des fins d’apprentissage. Ajoutez l’authentification de l’application et des contrôles réseau,
ainsi que des mécanismes d’évaluation, de surveillance et de persistance avant de créer un service hébergé.
Ce projet ne déploie pas d’agents, de basculement automatique ni de mesures de sécurisation pour la production.

## Nettoyage

Depuis ce répertoire d’exemple, examinez attentivement les ressources avant de confirmer :

```bash
azd down
```

**Migration:** les anciennes révisions créaient un compte OpenAI reposant sur une clé API et Key
Vault. Cette révision crée un compte différent, sans mot de passe/topologie de projet.
Utilisez un **nouvel environnement**, puis examinez séparément tout ancien environnement et supprimez-le ;
un redéploiement incrémentiel ne supprime pas automatiquement les éléments de l'ancien coffre-fort, notamment les/secrets.

[API v1 et authentification](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [Index des exemples](../README.md) · [Accueil du cours](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->