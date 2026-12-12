# Infrastructure multi-agent pour le commerce de détail — squelette

**Exemple d’architecture avancée — pas une application multi-agent fonctionnelle.**

[Accueil du cours](../../README.md) ·
[Chapitre 5](../../docs/chapter-05-multi-agent/README.md) ·
[Plan d’architecture](../retail-scenario.md)

## Ce qui est déployé

Ce répertoire contient un modèle ARM, des paramètres et un script de déploiement Bash.
Il n’y a **aucun `azure.yaml` code source d’application de vente au détail**.

| Ressource | État réel après le provisionnement |
|---|---|
| Compte Azure OpenAI principal | `chat` déploiement utilisant `gpt-6.1-sol` version `2026-09-29`, `GlobalStandard` |
| Compte OpenAI secondaire (facultatif) | `inventory` déploiement, modèle `gpt-5.4-mini` version `2026-03-17`, `GlobalStandard` |
| Compte d’incorporations (facultatif) | `embedding` déploiement, `text-embedding-3-small` version `1`, `GlobalStandard`; aucun pipeline d’indexation |
| Compte OpenAI du système d’évaluation | `grader` déploiement, modèle `gpt-6.1-sol` version `2026-09-29`, `GlobalStandard`; aucun évaluateur |
| AI Search | Service vide ; aucun index ni document |
| Stockage | Vide `documents` et `uploads` conteneurs d’objets blob |
| Cosmos DB | Compte serverless, `chathistory` base de données, `conversations` conteneur partitionné par `/userId`, durée de vie des éléments de 30 jours |
| Container Apps | Le routeur et le frontend s’exécutent tous deux `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` sur le port 80 |
| Key Vault (facultatif) | Coffre vide avec RBAC activé ; **aucun secret ni attribution de rôle** |
| Application Insights / Log Analytics (facultatif) | Ressources et collecte des journaux de l’environnement ; aucune instrumentation d’application personnalisée, alerte ou tableau de bord |
| Document Intelligence | Compte S0 ; aucun flux de traitement de documents |

Bing Search v7, ancien service, a été retiré le 11 août 2025 et n’est **pas provisionné**.
Aucune intégration de remplacement pour l’ancrage Web n’est implémentée.

**Non inclus:** clients/agents d’inventaire, routeur `/chat` API, interface de clavardage frontend,
schéma de recherche ou scripts d’ingestion, registre Azure Container Registry, points de terminaison privés,
identités managées, attributions RBAC, basculement automatique, Front Door, analyseur red team
CLI d’évaluation, authentification ou intégration continue/CD.

Un message de réussite ARM confirme uniquement le provisionnement des ressources. Il ne certifie pas
les fonctionnalités, la sécurité ou la disponibilité de l’application, ni son état de préparation pour la production.

## Prérequis et coûts

- Bash (Git Bash/WSL sous Windows) et
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, disponible en tant que `python3`, pour la vérification préalable en lecture seule du cycle de vie des modèles/SKU/quota
  Il utilise uniquement la bibliothèque standard de Python.
- Un abonnement disposant des autorisations nécessaires pour créer toutes les ressources répertoriées.
- Vérifiez la disponibilité de **chaque modèle/version/SKU de modèle dans chaque région sélectionnée** et
  le quota de votre abonnement. Les valeurs par défaut sont des exemples, pas des garanties.
  Consultez [la disponibilité des modèles](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Choisissez un groupe de ressources dédié que vous pourrez supprimer après les tests.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Régions par défaut : principale `eastus2`, secondaire `westus3`, incorporations `francecentral`;
l’évaluateur utilise par défaut la région principale, sauf si `graderLocation` est fourni.
`--no-multi-region` ignore les comptes secondaires et d’incorporations ; il n’ignore pas le
compte de l’évaluateur.

Search est facturé pendant qu’il est provisionné, même s’il est vide. Le nombre minimal de réplicas de Container Apps,
la redondance du stockage, les requêtes Cosmos DB/le stockage, les jetons de modèle, les appels à Document Intelligence
et l’ingestion des journaux/de stockage peuvent entraîner des frais. Il n’existe **aucun total mensuel fixe ou validé
mensuel**. Estimez les SKU exacts dans le
[calculateur de prix Azure](https://azure.microsoft.com/pricing/calculator/) et
configurez un budget avant le déploiement.

### Modes de déploiement

Ces paramètres définissent la taille des ressources ; ce ne sont **ni des certifications de production ni des certifications SLA**:

| Mode | Chat / mini / incorporations / unités de capacité de l’évaluateur | Réplicas du routeur | Réplicas du frontend | Niveau Search | Stockage |
|---|---|---|---|---|---|
| minimal | 10 / 10 / 20 / 5 | 0–3 | 1–2 | basic, 1 réplica | Standard_LRS |
| standard | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standard, 1 réplica | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 2 réplicas | Standard_GRS |

Les unités de capacité des modèles sont spécifiques au SKU du modèle ;/ne les additionnez pas comme s’il s’agissait d’une garantie universelle de TPM
garantie. Le niveau Premium n’active pas la redondance interzone de Container Apps : celle-ci nécessite une conception réseau supplémentaire. Basic Search prend en charge la recherche vectorielle, sous réserve des limites du
service ; il n’est pas intrinsèquement incompatible avec les vecteurs.
le traitement n’est pas limité à la région du compte. Si vous avez des

`GlobalStandard` exigences de résidence des données, sélectionnez un SKU régional de zone de données pris en charge
et mettez à jour/le déploiement et les vérifications préalables correspondantes avant utilisation.
les deux

## 🚀 Déploiement rapide

Examinez `azuredeploy.json` et `azuredeploy.parameters.json` d’abord. Les commandes
ci-dessous **créent des ressources Azure facturables ;**; elles ne constituent pas des vérifications hors ligne.

Depuis la racine du dépôt :

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

Le script utilise des chemins relatifs à son propre répertoire, vérifie la connexion, les outils,/les arguments,/rejette les modèles qui ne sont pas répertoriés comme étant en disponibilité générale pour leur région et leur
SKU, vérifie/la capacité totale des modèles par rapport au quota disponible, crée le groupe de ressources s’il est absent, valide le déploiement, provisionne les ressources et
affiche les résultats non secrets. Aucun
renseignement de données, récupération de secrets ni
configuration d’application après le déploiement n’est nécessaire ou effectué. `jq`Il n’y a pas de
étape de configuration de l’application après le déploiement, requise ou exécutée.

Utilisez `--subscription "$SUBSCRIPTION_ID"` pour cibler un abonnement sans modifier
les paramètres Azure CLI partagés. Pour vérifier les modèles en lecture seule, exécutez
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
Exécutez ses tests de régression hors ligne avec
`python3 -m unittest discover -s . -p "test_*.py"`.

Les valeurs par défaut des arguments de ligne de commande du script remplacent les valeurs correspondantes dans le
fichier de paramètres. Modifiez ce fichier pour définir des paramètres tels que les régions secondaire/et tertiaire ;
utilisez un déploiement CLI direct si vous avez besoin de remplacements de paramètres arbitraires :

```bash
az group create --name retail-learning-rg --location eastus2
az deployment group create \
  --resource-group retail-learning-rg \
  --name retail-learning \
  --template-file azuredeploy.json \
  --parameters azuredeploy.parameters.json \
  --parameters projectName=retail environmentName=dev \
    deploymentMode=minimal enableMultiRegion=false
```

Le provisionnement peut prendre 15 à 45 minutes, voire davantage, et échouer en raison des quotas régionaux ou
des restrictions du cycle de vie des modèles. Ne relancez pas aveuglément : examinez d’abord l’opération ayant échoué.

## Options de configuration

| Paramètre | Valeur par défaut du modèle | Signification |
|---|---|---|
| `projectName` | Obligatoire (`retail` dans le fichier de paramètres) | 3 à 10 lettres minuscules/chiffres |
| `location` | Emplacement du groupe de ressources | Région principale (`eastus2` dans le fichier de paramètres) |
| `secondaryLocation` | `westus3` | Région du compte du modèle Mini |
| `tertiaryLocation` | `francecentral` | Région du compte d’incorporations |
| `graderLocation` | Région principale | Région du compte indépendant de l’évaluateur |
| `environmentName` | `dev` | `dev`, `staging`, ou `prod`; nom uniquement, pas un paramètre de renforcement de la sécurité |
| `deploymentMode` | `standard` | SKU/sélection de capacité |
| `enableMultiRegion` | `true` | Ajouter des comptes secondaires et d’incorporations |
| `enableMonitoring` | `true` | Ajouter Insights/espace de travail et collecte des journaux de l’environnement |
| `enableSecurity` | `true` | Créer uniquement un coffre vide avec RBAC activé |

Le paramètre trompeur `openAiApiVersion` a été supprimé : une version d’API du plan de données
ne contrôle ni les versions des ressources ARM ni celles des modèles. Les paires nom de modèle/et version
se trouvent dans `variables.modelDeployments`; vérifiez-les avec le SKU de déploiement.

## Vérifier le provisionnement

Utilisez le nom de déploiement indiqué dans la sortie du script ou `az deployment group list`.
Pour le déploiement direct ci-dessus :

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Attendu : état du déploiement `Succeeded`. En cas d’échec, examinez les détails de l’erreur de l’opération
. La sortie de la liste des ressources ne permet pas à elle seule de vérifier de façon fiable l’état du provisionnement.

Tester le placeholder **racine**, et non un point de terminaison d’agent inexistant :

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Attendu : page HTTP 200 hello-world, **pas une réponse de clavardage**. Une erreur HTTP ne
compte pas comme une vérification réussie.

Pour tester les quatre déploiements de modèles avec **uniquement des entrées synthétiques** (facturables),
utilisez le vérificateur de test rapide sans mot de passe. Votre identité connectée doit disposer d’un rôle d’inférence,
tel que **Cognitive Services OpenAI User**, attribué aux nouveaux comptes ou
à leur groupe dédié. Les autorisations du plan de gestion ne donnent pas à elles seules accès à l’inférence des modèles. Le modèle ne vous attribue pas ce rôle.
Le modèle ne vous attribue pas ce rôle.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

Exécutez cette commande depuis le répertoire de cet exemple après un déploiement **multirégion** . Le
démarrage rapide monorégion ignore volontairement l’inventaire et les incorporations ; il
ne peut donc pas réussir cette vérification des quatre déploiements. Définissez `SUBSCRIPTION_ID` et `RG` de façon privée ;
ne validez pas leurs valeurs ni la sortie du déploiement.

Résultat attendu : vérifications terminées pour le clavardage,/l’inventaire et/l’évaluateur, avec une utilisation positive de jetons et
deux vecteurs d’incorporation finis, non nuls et de 1 536 dimensions. La vérification de l’inventaire utilise
un produit fictif et vérifie son SKU. Le vérificateur utilise des jetons Entra de courte durée
en mémoire, ne récupère jamais de clés API, refuse les redirections et n’affiche pas
les points de terminaison, les identifiants de ressources, le texte des modèles ni les valeurs d’incorporation.

Les requêtes de réponse définissent `store: false`; cela ne désactive pas les politiques de journalisation de service ou de surveillance des abus d’Azure applicables. Azure reçoit les requêtes de test synthétiques, et
le traitement peut avoir lieu en dehors de la région du compte.
Les jetons de raisonnement sont comptabilisés dans la limite de sortie ; une réponse incomplète constitue un `GlobalStandard` échec de la vérification, et non un test HTTP réussi uniquement. Il s’agit de tests rapides du déploiement,
et non de preuves qu’un agent, une intégration d’inventaire, un pipeline de récupération
ou un basculement interrégional a été implémenté.
ni d’un
pipeline de récupération ou basculement interrégional.

## 🔧 Après le déploiement : prochaines étapes

Il s’agit d’un **arriéré de développement**, et non d’un exercice terminé :

1. Implémenter des agents d’inventaire client authentifiés/et le contrat du routeur.
2. Implémenter le frontend et valider sa configuration.
3. Créer et alimenter un index de recherche avec un profil de dimension/correspondant à votre modèle
   d’incorporation, et gérer les échecs et les mises à jour des documents.
4. Créer un registre et configurer les autorisations/d’identité pour extraire les images.
5. Générer et envoyer de vraies images. Modifier les ports d’entrée et les sondes de Container App pour
   qu’ils correspondent à ces images avant les tests ; le port 80 correspond ici aux placeholders.
6. Configurer les secrets ou les identités managées et les rôles de plan de données à portée limitée. Ne
   faites pas référence à des noms de secrets imaginaires : ce modèle ne crée aucun secret d’application.
7. Instrumenter les applications, configurer les alertes, tester la reprise/après défaillance et évaluer
   les résultats à l’aide de données de référence représentatives et d’une vérification humaine.

Consultez le [plan d’architecture](../retail-scenario.md) pour connaître les limites de conception.

## Dépannage et limites de sécurité

- **Modèle indisponible:** Mettez à jour conjointement le/version/SKU et la région du modèle. Le script
  s’arrête avant la création des ressources si le cycle de vie, le SKU ou le quota ne peuvent être confirmés.
  Les commandes `az deployment` directes contournent la vérification préalable des modèles du script.
- **La capacité régionale de Search:** `InsufficientResourcesAvailable` peut être insuffisante, même
  après la validation ARM. Examinez l’opération de déploiement ayant échoué ; les vérifications de quota des modèles ne réservent pas de capacité Search. Utilisez une région prise en charge et approuvée
  ou ne réessayez qu’après une modification de capacité, puis supprimez les ressources de test partielles.
  puis supprimez les ressources de test partielles.
- **Surveillance désactivée:** la destination des journaux de l’environnement est `none`, et non une configuration Log Analytics vide
  non valide.
- **Placeholders uniquement:** `/chat`, l’évaluation des agents et l’ingestion de fichiers n’existent pas.
- **Réseau/et identité:** les points de terminaison publics et l’authentification locale sont activés.
  Activer RBAC pour Key Vault ne crée à lui seul ni attribution de rôle ni identité.
- **Production:** ajoutez l’authentification, des identités à portée limitée, la gestion des secrets,
  un réseau privé le cas échéant, une conception de disponibilité et des tests opérationnels.
  Des comptes de modèles multirégionaux ne fournissent pas à eux seuls le basculement.

## Nettoyage

Il n’y a aucun projet AZD ici ; `azd down` n’est pas la commande de nettoyage.
Après avoir vérifié que le groupe ne contient que vos ressources d’apprentissage :

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Résultat attendu une fois la suppression terminée : `false`. Les ressources Key Vault et Cognitive Services
supprimées de façon réversible peuvent conserver leurs noms ; leur purge nécessite les autorisations appropriées.
Vérifiez les frais d’utilisation différés dans Cost Management.

[Signaler un problème](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->