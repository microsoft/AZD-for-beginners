# Exemples de déploiement d'applications conteneurisées avec AZD

Ce répertoire contient deux exemples d’apprentissage avec code source, Dockerfiles,
infrastructure Bicep et `azure.yaml`. Aucun n’est renforcé pour la production.

## Choisissez un exemple

| Exemple | Ce qui est implémenté | Prérequis |
|---|---|---|
| [Simple API Flask](../../../../examples/container-app/simple-flask-api) | API CRUD Python unique, éléments en mémoire, sondes de santé, mise à l’échelle HTTP | Connaissances de base en CLI et HTTP |
| [Microservices à deux services](../../../../examples/container-app/microservices) | Passerelle Node.js, service produit Python en lecture seule interne, télémétrie et mise à l’échelle | Compléter d’abord l'exemple à service unique |

Prévoyez 30 à 60 minutes incluant la configuration et la vérification. Les temps de provisionnement Azure varient.

## Prérequis

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) pour les commandes de vérification
- Docker avec son démon en fonctionnement pour construire ces images conteneurisées
- Un abonnement Azure avec des permissions de création de ressources et un quota régional suffisant
- Bash pour les exemples shell, ou commandes PowerShell équivalentes

```bash
azd version
az version
docker info
azd auth login
az login
```

Les deux outils ont des sessions de connexion distinctes. Utilisez une version stable actuelle d’azd ; la version actuelle
validée au moment de la vérification (2026-12-10) est 1.40.1. Les anciennes affirmations concernant la version minimale ne constituent pas une
garantie de compatibilité.

## Démarrage rapide

Depuis la racine du dépôt :

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Attendu : HTTP 200 avec `"status": "healthy"`. Suivez le README d'exemple pour créer,
lire, mettre à jour et supprimer un élément, et pour inspecter les logs.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

Le provisioning initial utilise une image publique hello-world sur le port 80. Les fichiers
de paramètres Bicep spécifiques au service permettent à `azd deploy` de la remplacer par l'image de l'application construite
et le port/app probes corrects (8000 pour Flask/produit, 8080 pour la passerelle).
Gardez ces fichiers avec leurs paramètres `azure.yaml` `module`.

## Configuration : ce qui change quoi

`azure.yaml` sélectionne les répertoires source, les langues, les hôtes et les modules de déploiement.
Le CPU/mémoire du conteneur, l’ingress, les probes, le nombre de réplicas et les règles de mise à l’échelle sont définis
en **Bicep**, pas dans des propriétés de service `resources`, `scale` ou `regions` arbitraires.

`azd env set SOME_VALUE ...` stocke une valeur localement. Elle ne modifie une ressource déployée
que lorsqu’un paramètre, un mappage d’environnement ou un hook consomme explicitement cette
valeur. Ces exemples ne consomment pas `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`, ni des réglages canary personnalisés à partir des valeurs d’environnement azd.
Modifiez le Bicep pertinent et exécutez `azd up` pour re-provisionner et déployer.

Ne placez pas le code source de l’application sous `infra/`. `project` doit pointer vers le répertoire source
contenant le Dockerfile et le manifeste des dépendances.

## Surveillance et coûts

- `azd monitor --logs` ouvre une vue du portail ; il ne s’agit pas d’un flux de journaux de terminal.
  Utilisez `az containerapp logs show --follow` avec le nom réel de la ressource.
- La simple API écrit les journaux stdout collectés via Container Apps/Log Analytics.
  La ressource Application Insights provisionnée n’est pas instrumentée automatiquement.
- La passerelle de microservices utilise le SDK Application Insights pour Node.js ; le service Python
  utilise la distribution Microsoft OpenTelemetry prise en charge pour les requêtes Flask,
  les dépendances prises en charge et les journaux de l’application lorsque sa chaîne de connexion est définie.
- La mise à l’échelle à zéro peut réduire les coûts de calcul, mais le registre et l’ingestion des journaux/de stockage
  peuvent tout de même engendrer des coûts. Les paramètres par défaut des microservices maintiennent les réplicas en cours d’exécution.
  Estimez les coûts selon votre région et votre utilisation dans le
  [calculateur de tarification Azure](https://azure.microsoft.com/pricing/calculator/).

## Modèles avancés — mises en œuvre non incluses

Ce sont des orientations de conception, pas des projets locaux supplémentaires ni des extraits à copier-coller :

- **Données persistantes et authentification :** remplacez les magasins en mémoire et ajoutez
  l’authentification/autorisation Microsoft Entra ID avant la production.
- **Blue-green/canary :** utilisez le mode multi-révisions de Container Apps, les étiquettes de révision,
  les poids de trafic, la vérification de santé et les procédures de rollback.
  Il n’y a pas de configuration `deploymentStrategy: canary` azd dans ces exemples.
  Voir [gestion des révisions](https://learn.microsoft.com/azure/container-apps/revisions).
- **Multi-région :** créez des environnements et applications séparés dans Bicep et concevez
  un routage global et la cohérence des données. Une liste `regions` de services n’est pas un
  mécanisme de déploiement azd.
- **Travailleurs de file d’attente :** ajoutez la source du travailleur, les dépendances, les ressources de file d’attente, une identité managée
  avec des rôles plane-données, et une règle d’échelle authentifiée. Ne copiez pas
  un chemin `src/worker` vide en espérant un projet fonctionnel.
- **Dapr :** provisionnez les composants, configurez le sidecar, installez le SDK correspondant,
  et implémentez la gestion d’erreurs état/pub-sub.
- **Secrets :** utilisez l’identité managée et les attributions de rôles autant que possible. Créer un Key Vault
  ne donne pas automatiquement accès aux applications ni ne charge les secrets.

## Versions et vérifications de régression locales

Les images utilisent Node.js 26 LTS et Python 3.15. Microsoft OpenTelemetry 1.6.0
déclare `Python >=3.10` sans limite supérieure ; ses classificateurs PyPI actuels
répertorient des versions jusqu’à 3.14, ce qui n’exclut pas explicitement 3.15.
Les dépendances sont épinglées sur des versions stables vérifiées le 2026-12-10.

• **API Python**: Flask 3.1.3, Werkzeug 3.1.9 et Gunicorn 27.0.1.
• **Passerelle**: Express 5.3.0, Axios 1.22.0 et Application Insights 3.17.1.
  `npm ci` utilise le fichier de verrouillage validé par contrôle d’intégrité et inclus dans le dépôt.
  Les remplacements de compatibilité conservent l’exportateur `1.0.0-beta.47` et l’API OpenTelemetry
  `1.9.1` pour le graphe OpenTelemetry 2.x du SDK ; l’exportateur `beta.48` intègre un graphe
  3.x incompatible. La régression réelle du SDK activé protège cette limite.
• **Télémétrie Python**: `microsoft-opentelemetry` 1.6.0 remplace
  `opencensus-ext-azure`. Sa distribution stable inclut les versions préliminaires en amont des instrumentations
  OpenTelemetry/et des exportateurs ; il s’agit de l’ensemble des dépendances du paquet pris en charge,
  et non d’une affirmation selon laquelle chaque paquet transitif est en version GA.
• **Extraction des images**: chaque application dispose de sa propre identité managée attribuée par l’utilisateur, avec une portée
  limitée au registre `AcrPull`; les mots de passe administrateur du registre sont désactivés. Le principal de déploiement
  doit pouvoir créer des attributions de rôles ainsi que des ressources.
  `LegacyRegistryPermissions` sélectionne explicitement le mode RBAC d’ACR pour `AcrPull`;
  le passage à ABAC nécessite des rôles de référentiel différents.

Exécutez d’abord les commandes de test de source propres à chaque exemple. Ensuite, depuis la racine du dépôt,
exécutez les tests de fumée HTTP partagés contre **uniquement vos conteneurs locaux**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

Exposez le port 8000 du produit sur le port hôte 8001 pour les vérifications directes du produit.
Si les URL ne sont pas définies, cet exemple est ignoré. Arrêtez uniquement votre conteneur produit, puis testez la gestion des échecs
avec `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
et la même commande unittest (laissez `PRODUCT_URL` non défini). Redémarrez-le ensuite.
Les tests couvrent de véritables opérations CRUD, les produits en lecture seule, le transfert via la passerelle et la suppression des détails sensibles dans les
échecs 503. Aucune opération Azure ni aucun identifiant d’accès ne sont requis.

Références officielles : [Cycle de vie de Python](https://devguide.python.org/versions/),
[Versions de Node.js](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Prise en charge de l’API et des environnements d’exécution de Microsoft OpenTelemetry 1.6.0](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[historique des versions en amont](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
et [recommandation d’intégration de Microsoft](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Les builds Docker utilisent par défaut le PyPI public/npm. Si votre environnement utilise un miroir anonyme approuvé
transmettez `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` ou
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`. Ne placez jamais d’identifiants dans les arguments de build
les fichiers de verrouillage, `.env` fichiers, ni le code source versionné. Régénérez le fichier de verrouillage npm
avec `npm install --package-lock-only --omit-lockfile-registry-resolved` afin que
les URL de compte du dépôt propres à l’environnement/ne soient pas enregistrées ; les hachages d’intégrité sont conservés.

Les modèles Bicep utilisent des API stables :
[Container Apps/environnements 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
et [groupes de ressources 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
La compilation locale ne prouve pas la réussite du déploiement ; les bundles de types Bicep plus anciens peuvent
avertir que le schéma Registry le plus récent n’est pas disponible.

### Instantané de validation — 2026-12-10

L’image de la passerelle a été créée avec succès sur le moteur Docker ARM64 local
(Node.js 26.15.0). Les deux images Python ont été recréées et testées avec
`--platform linux/amd64`, avec Python 3.15.3 en cours d’exécution. Toutes les images s’exécutent avec l’UID 1000. Un miroir anonyme approuvé
de paquets a été utilisé, car les négociations TLS avec le CDN public de paquets ont échoué dans l’
environnement de test ; aucune vérification de certificat n’a été désactivée et aucune version n’a été rétrogradée.
`azd` définit par défaut les créations d’images Container Apps pour AMD64 ; les tests d’images locaux ne remplacent pas une
validation du déploiement et de l’ingestion de télémétrie dans Azure.

• **Tests du code source**: Flask 5/5, produit 6/6, passerelle 8/8 réussis, notamment avec un véritable
  délai d’expiration de cinq secondes sur chaque route produit de la passerelle. Les deux images Python ont réussi
  `python -m pip check`; la passerelle `npm ls --omit=dev` n’a signalé aucun problème.
• **Tests de vérification rapide HTTP**: les trois suites ont réussi sur les conteneurs construits, sur des
  ports de bouclage attribués dynamiquement. L’arrêt du seul conteneur produit
  a généré des réponses 503 assainies de la passerelle ; son redémarrage a rétabli des réponses 200.
  Les exécutions avec arrêt/redémarrage ont volontairement omis les deux suites sans rapport.
  Ces vérifications de la pile complète utilisaient initialement Python 3.14 ; après la mise à jour vers Python 3.15.3,
  les deux images Python ont réussi leurs tests du code source, leurs vérifications des dépendances et leurs véritables
  vérifications CRUD HTTP avec Gunicorn/en lecture seule, à nouveau sur AMD64.
• **Démarrage de la télémétrie**: l’exportateur console de la distribution Microsoft installée
  a émis hors ligne une véritable étendue de requête Flask. L’exportation et l’ingestion Azure n’ont
  pas été testées. Les régressions ultérieures avec télémétrie activée ont reproduit l’absence d’
  étendues SERVER avant la correction de l’ordre d’importation du framework. Node a également nécessité un graphe de dépendances OpenTelemetry propre et
  compatible : le mélange antérieur des versions d’API
  laissait un fournisseur inactif malgré la réussite des tests HTTP seuls. Le fichier de verrouillage corrigé
  est généré sans les avertissements précédents de résolution des pairs, et le véritable SDK
  exporte désormais localement les étendues de requête capturées/de dépendance avec un ID de trace partagé.
• **Infrastructure**: ces commandes exécutées uniquement en local ont compilé les deux modèles principaux
  ainsi que leurs modules de service avec Bicep 0.48.1 :

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

Le compilateur a émis un avertissement `BCP081` pour Registry API 2026-11-01 (types qui ne sont pas encore présents dans
ce bundle de compilateur local) et a signalé une version plus récente de Bicep ; aucun outil global n’a été
mis à jour. `git diff --check -- examples/container-app` a réussi. Le
vérificateur de liens hors ligne du dépôt a validé les trois README modifiés : 15 liens locaux, zéro
échec (exécuté dans un conteneur éphémère, car l’hôte ne disposait pas de Markdown).
Aucune
opération sur des ressources Azure, aucun déploiement dans le cloud, aucune publication d’images ni vérification de la télémétrie en direct
n’ont été effectués pour ces exemples. Le provisionnement/le déploiement et la propagation d’Azure RBAC
restent des vérifications d’intégration distinctes.

## Nettoyage

Depuis le répertoire de l’exemple :

```bash
azd down
```

Vérifiez les invites de suppression et confirmez que le groupe de ressources dédié est supprimé.
N’utilisez pas ces exemples comme base de production sans conception et tests supplémentaires.

[Index des exemples](../README.md) · [Accueil du cours](../../README.md) ·
[Documentation Container Apps](https://learn.microsoft.com/azure/container-apps/) ·
[Signaler un problème](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->