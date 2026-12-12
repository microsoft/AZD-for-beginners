# Microservices à deux services — Azure Container Apps

**Niveau :** Intermédiaire · **Durée :** 45–60 minutes incluant la configuration

Cet exemple pédagogique implémente une **passerelle API Node.js** et un **service produit Python en lecture seule**.
Le code source, les Dockerfiles, Bicep et la configuration azd sont inclus.
Ce n'est pas un système renforcé pour la production.

## Ce que vous apprendrez

- Déployer deux services indépendamment.
- Utiliser un FQDN interne backend via HTTPS.
- Vérifier les réponses de succès, non trouvé et service indisponible.
- Comprendre la télémétrie et les frontières de mise à l’échelle indépendantes.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

Le catalogue produit contient cinq produits fixes en mémoire. Il n’y a **aucun gestionnaire POST,
PUT ou DELETE**, base de données, Service Bus, service commande/utilisateur/notification,
code C# ou Go. Ce sont des idées de développements futurs, non incluses ici.
La passerelle n’authentifie pas les utilisateurs ; l’ingress interne ne remplace pas
l’autorisation applicative.

## Prérequis

Terminez l’ [API Flask unique](../../../../../examples/container-app/simple-flask-api) en premier.
Installez une version stable actuelle d’azd (version validée le 2026-12-10 : 1.40.1), Azure CLI,
et Docker avec le démon en cours d’exécution. Vous avez besoin d’un abonnement Azure et d’autorisations de création de ressources
et d’attribution de rôles, ainsi que d’un quota régional pour Container Apps.

```bash
azd version
az version
docker info
azd auth login
az login
```

Utilisez le même abonnement dans les deux outils CLI. Les commandes ci-dessous utilisent Bash.

## Déployer et vérifier

Depuis la racine du dépôt :

```bash
cd examples/container-app/microservices
azd env new microservices-demo
azd up
GATEWAY_URL=$(azd env get-value API_GATEWAY_URL)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
GATEWAY_NAME=$(azd env get-value API_GATEWAY_NAME)
PRODUCT_NAME=$(azd env get-value PRODUCT_SERVICE_NAME)

curl --fail-with-body "${GATEWAY_URL}/health"
curl --fail-with-body "${GATEWAY_URL}/api/products"
curl --fail-with-body "${GATEWAY_URL}/api/products/1"
curl -i "${GATEWAY_URL}/api/products/999"
```

**Succès :** health 200 ; list 200 avec **cinq** produits ; produit 1 est un Ordinateur portable
au prix de 999,99 avec un stock de 50 ; un produit inconnu retourne 404.
Les descriptions sont incluses dans les réponses ; les horodatages varient.

La mise en service initiale utilise des images hello-world publiques sur le port 80 afin de ne pas
essayer de récupérer des images inexistantes depuis un registre vide. Les modules Bicep spécifiques aux services
et les fichiers de paramètres les remplacent par des images construites et des ports/probes d'app pendant
`azd deploy`. Les paramètres principaux conservent les noms des images publiées pour une mise en service ultérieure.

Pour l’intégration, les principales entrées restent `environmentName`, `location`,
`apiGatewayImage`, et `productServiceImage`. Les valeurs des images sont associées à
`SERVICE_API_GATEWAY_IMAGE_NAME` et `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
Les paramètres du service consomment `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, et `PRODUCT_SERVICE_HOST` sorties. Le point de terminaison du registre
est `AZURE_CONTAINER_REGISTRY_ENDPOINT`; le point de terminaison public de vérification est
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` est une URL HTTPS interne.
Il n’y a pas de nouveaux identifiants fournis par l’utilisateur ni de nouveaux paramètres de provisionnement.

## Services et réseau

| Service | Points d'extrémité exposés | Ressources par défaut |
|---|---|---|
| Gateway | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 répliques |
| Product | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, 1 GiB, 1–10 répliques |

L'ingress du produit dispose de `external: false` et `allowInsecure: false`. Bicep injecte
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` dans la passerelle. HTTP pourrait
rediriger ; HTTPS correspond à l'entrée configurée. Un nom DNS court doit correspondre au
**nom réel de l'application Container**, pas à la clé de service logique `product-service`.
N'essayez pas d'appeler l'URL interne directement depuis votre ordinateur portable.

La passerelle a un délai d’attente de cinq secondes pour les appels de produits. Les identifiants de produit manquants
renvoient 404 ; les défaillances de transport/les autres défaillances du backend renvoient 503. La passerelle
`/health` ne vérifie que la passerelle, et non la disponibilité du backend.
Les réponses ne révèlent pas les adresses du backend ni les détails des exceptions. Un JSON mal formé
renvoie 400, un corps JSON trop volumineux renvoie 413, et les routes inconnues renvoient 404 au format JSON.

## Fichiers et configuration

```text
azure.yaml
infra/main.bicep
infra/main.parameters.json
infra/abbreviations.json
infra/core/container-apps-environment.bicep
infra/core/monitor.bicep
infra/app/api-gateway.bicep
infra/app/api-gateway.parameters.json
infra/app/product-service.bicep
infra/app/product-service.parameters.json
src/api-gateway/{app.js,app.test.js,telemetry.test.js,package.json,package-lock.json,Dockerfile}
src/product-service/{main.py,requirements.txt,Dockerfile}
```

La mise à l'échelle, le processeur/mémoire, les ports et les sondes sont définis dans `infra/app/*.bicep`. Modifiez ces
fichiers et exécutez `azd up` pour appliquer l'infrastructure et redéployer. Il n'y a pas
de paramètre d'environnement `GATEWAY_MAX_REPLICAS` dans cet exemple.

Pour les modifications uniquement au niveau du code :

```bash
azd deploy product-service
azd deploy api-gateway
```

L’image Node utilise Node 26 LTS ; l’image Python utilise Python 3.15, qui satisfait
aux exigences de Microsoft OpenTelemetry 1.6.0 `Python >=3.10` requises. Les deux s’exécutent avec des utilisateurs non privilégiés et sont liés à
`0.0.0.0`. Les sondes Ingress/utilisent le port 8080 (pour la passerelle) et le port 8000 (pour le produit), respectivement.
Les extractions d’images privées utilisent des identités gérées distinctes limitées au registre, et non des mots de passe d’administrateur du registre. `AcrPull`,
Le compte administrateur du registre est désactivé.

Pour les tests de régression du code source, utilisez localement Python 3.15 et Node.js 26.12.1 ou une version ultérieure de la branche 26.x :

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

Attendu : les six tests du produit et les huit résultats des tests Node passent. Les tests de la passerelle
mettent à l’épreuve un backend de test local, notamment les délais d’attente, les déconnexions, les erreurs 500 du backend,
les erreurs 404, les ID non valides, les JSON mal formés et les entrées trop volumineuses. Ils ne nécessitent aucun identifiant
Azure. Les tests de régression de la télémétrie activée mettent également à l’épreuve les SDK réels dans de nouveaux
processus, en capturant les spans localement plutôt qu’en les envoyant à Azure.
Voir le [guide des tests de version et HTTP](../README.md#versions-and-local-regression-checks)
pour connaître les versions stables exactes, les sources officielles et les arguments facultatifs de compilation du miroir de paquets.

## Développement local avec Docker

Exécutez depuis ce répertoire d'exemple. Utilisez un réseau défini par l'utilisateur, **pas `localhost`
d'un conteneur pour atteindre l'autre** :

```bash
docker network create azd-microservices-demo
docker build -t local-product ./src/product-service
docker build -t local-gateway ./src/api-gateway
docker run -d --name azd-product --network azd-microservices-demo \
  -p 127.0.0.1:8001:8000 local-product
docker run -d --name azd-gateway --network azd-microservices-demo \
  -p 127.0.0.1:8080:8080 -e PRODUCT_SERVICE_URL=http://azd-product:8000 local-gateway
curl --fail-with-body http://localhost:8080/api/products
```

Attendu : cinq produits. HTTP est utilisé uniquement pour ce réseau Docker local.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## Surveillance

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` ouvre une vue du portail ; il ne diffuse pas les journaux du terminal.
Le SDK Node doit démarrer **avant le chargement d’Express et d’Axios**. Application
Insights 3.17.1 prend en charge l’environnement d’exécution Node.js 26.15.0 testé (sa plage de versions du moteur Node 26
est `^26.12.1`). Les substitutions npm maintiennent délibérément son exportateur à
`1.0.0-beta.47`, conformément à la dépendance d’Azure Monitor 1.21.0, ainsi que l’API OpenTelemetry
à la version `1.9.1`, dans la plage de dépendances homologues du SDK 2.x. Exporter `beta.48` introduit des dépendances du SDK 3.x
; autoriser les deux générations d’API dans ce graphe a provoqué des erreurs d’enregistrement
et un fournisseur de trace inopérant. Maintenez ces contraintes de compatibilité jusqu’à ce que
une mise à jour du SDK réussisse le test de régression de la télémétrie activée.
La substitution de l’instrumentation HTTP épingle `@opentelemetry/instrumentation-http` à
`0.222.0` pour corriger [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
Cette version masque les paramètres de requête sensibles connus, comme les identifiants
des URL signées, dans les spans des requêtes entrantes. Le test de régression de la télémétrie vérifie cette
occultation tout en préservant les paramètres de requête non sensibles.

Le SDK Node collecte les requêtes de passerelle/dépendances. Python utilise la distribution prise en charge
`microsoft-opentelemetry` distribution, et non OpenCensus, qui est obsolète. Avant que Flask soit créé,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
configure l’instrumentation automatique des requêtes Flask et l’instrumentation des dépendances prises en charge
et la journalisation de l’application. Importez `Flask` **après** cet appel : l’
instrumenteur remplace `flask.Flask`, de sorte qu’un import antérieur de `from flask import Flask`
conserve une classe non instrumentée, même si la journalisation et les dépendances HTTP fonctionnent.
La distribution lit
`APPLICATIONINSIGHTS_CONNECTION_STRING` depuis l’environnement, où elle est injectée comme un
secret Container Apps par Bicep. Aucun exportateur de télémétrie n’est démarré lorsque cette valeur
est absente, de sorte que les tests locaux fonctionnent hors ligne. L’instrumentation Node et Python devrait
propager le contexte de trace standard ; l’ingestion dans Azure et la corrélation interservices
doivent encore être vérifiées lors du déploiement.

Les spans SERVER HTTP entrants doivent alimenter `requests`; les spans HTTP CLIENT sortants
les spans alimentent `dependencies`. Les messages Python `logger.info` alimentent `traces`,
ne `requests`, même lorsque leur texte indique « Request ». Les messages de passerelle `console.log`
restent des journaux stdout ; la télémétrie console n’est pas activée. L’échantillonnage et
le délai d’ingestion signifient que ces tables n’ont pas nécessairement le même nombre de lignes.
Une variable d’exécution non définie `OTEL_SERVICE_NAME` produit un rôle de secours tel que
`unknown_service:python3.15`; cela seul ne signifie pas que le traçage des requêtes est défectueux.
Cette variable d’exécution n’est actuellement ni injectée par Bicep ni mappée depuis azd env.

Dans Application Insights Logs, générez des requêtes et inspectez :

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Pour les messages d'application Python :

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

Prenez en compte le délai d'ingestion et l'échantillonnage ; ne vous attendez pas à un nombre exact de requêtes ni à une
latence garantie. Aucun alertes personnalisées ou tableaux de bord ne sont configurés.

## Exercices pratiques

### Exercice 1 : Modifier le catalogue

**Point de départ :** `src/product-service/main.py`.
**Objectif :** vérifier le déploiement indépendant du service.
Modifiez le stock de Laptop de 50 à 49 dans la liste fixe `products`, exécutez
`azd deploy product-service`, puis demandez `${GATEWAY_URL}/api/products/1`.

**Critères de réussite / solution :** HTTP 200 avec `"stock":49`. Restaurez 50 et redéployez.
**Problème courant :** modification de la passerelle au lieu du service qui possède le catalogue.
Cela change les données sources, pas une base de données d'inventaire persistante.

### Exercice 2 : Vérifier la configuration des réplicas

**Point de départ :** `infra/app/product-service.bicep`.
**Objectif :** observer un changement d'infrastructure sans deviner l'autoscaling.
Changez `minReplicas: 1` en `minReplicas: 2`, exécutez `azd up`, puis :

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**Critères de réussite :** le minimum configuré est 2 et le maximum reste 10.
Restaurez le minimum à 1 et exécutez `azd up`.
**Problème courant :** `azd deploy` seul ne s'applique pas aux infrastructures partagées non liées.
Ne définissez pas `maxReplicas` à zéro comme simulation d'échec.
Ceci vérifie la configuration, ce n'est pas un test de charge ou un nombre de réplicas instantané garanti.

### Exercice 3 : Tester localement la gestion des services indisponibles

**Point de départ :** les deux conteneurs Docker locaux ci-dessus sont en cours d'exécution.
**Objectif :** distinguer une panne du backend d'un produit manquant.
Arrêtez uniquement le conteneur produit :

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**Critères de réussite :** pendant l'arrêt, la passerelle renvoie 503 avec
`"error":"Product service unavailable"` ; après redémarrage, la liste renvoie 200.
Réessayez après un court délai de démarrage si nécessaire.
**Problème courant :** arrêter la passerelle teste une panne différente (pas de réponse HTTP).

## Coûts et lacunes en production

Les réplicas minimum par défaut gardent le calcul en fonctionnement. Le registre et la surveillance entraînent également
des frais. Il n'y a pas de total fixe validé à 50 $/mois : estimez le processeur/mémoire régional,
les heures de réplicas, les requêtes, le registre et la rétention des journaux dans le
[calculateur de prix Azure](https://azure.microsoft.com/pricing/calculator/).
Supprimez rapidement les ressources d'apprentissage.

Le travail de production inclut l’authentification/l’autorisation, les identités gérées à portée limitée,
les données persistantes, la validation des entrées/des réponses, la vérification de l’observabilité,
tests de charge/tests de défaillance, CI/CD, alertes et procédures de récupération. Ajouter un
service de commande, une file d’attente ou une base de données est une tâche de mise en œuvre distincte, pas un exercice achevé
ni une fonctionnalité déjà disponible ici.

## Dépannage et nettoyage

- **Image introuvable lors du premier provisionnement:** le bootstrap doit utiliser l’image publique ;
  vérifiez les valeurs par défaut du paramètre d’image principal et les correspondances du module de déploiement.
- **503 produits:** vérifiez les journaux du produit, la révision de l’image et l’URL HTTPS interne injectée.
- **404 chemin inattendu:** l’API du produit est en lecture seule ; vérifiez la route, pas un gestionnaire CRUD inexistant.
- **Aucune télémétrie:** inspectez les chaînes de connexion à l’exécution sans les exposer et
  prévoyez un délai d’ingestion. Vérifiez que la variable d’environnement de chaîne de connexion est
  présente avant le démarrage ; les exécutions locales désactivent volontairement la télémétrie.
  conservez le démarrage du SDK avant les imports du framework et installez le fichier de verrouillage validé
  avec `npm ci`; des générations mixtes de l’API OpenTelemetry peuvent désactiver silencieusement le
  fournisseur Node. Les traces seules ne prouvent pas que l’instrumentation des requêtes Flask fonctionne.

Depuis ce répertoire d'exemple :

```bash
azd down
```

Examinez les messages de suppression et vérifiez que le groupe de ressources dédié est supprimé.

[Précédent : Flask API](../../../../../examples/container-app/simple-flask-api) · [Suivant : application base de données](../../../../../examples/database-app) ·
[Développement IA](../../../docs/chapter-02-ai-development/README.md) ·
[Accueil du cours](../../../README.md) · [Signaler un problème](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->