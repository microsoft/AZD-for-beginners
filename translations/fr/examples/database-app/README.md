# Flask et Azure SQL sur App Service

**Niveau:** Intermédiaire · **Durée:** 30–60 minutes après les prérequis

Déployer une API Flask en lecture seule avec Azure Developer CLI (`azd`). Cet exemple utilise
des jetons Microsoft Entra plutôt que des mots de passe SQL. Une identité managée est une identité Azure
attribuée à votre application ; Azure fournit ses informations d’identification.

Le **même Dockerfile fonctionne localement et dans Linux App Service**. Contrairement à un déploiement à partir du code source/ZIP
déploiement, cela installe le véritable pilote système ODBC Microsoft SQL ainsi que
les packages Python. Aucun mot de passe, aucune clé API ni aucun identifiant d’administrateur de registre n’est
requis.

## Ce que vous apprendrez

Vous allez provisionner l’infrastructure et initialiser la base de données en tant qu’administrateur du déploiement
puis exécuter l’API avec une identité distincte en lecture seule.

Vous distinguerez également un produit introuvable (404) d’une panne de base de données (503 sur
le point de terminaison de disponibilité), et exécuterez des tests locaux sans abonnement Azure.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Ressources : groupe de ressources dédié, plan App Service Linux B1, application web conteneurisée,
Azure Container Registry Basic, identité managée attribuée par l’utilisateur, SQL
Server avec authentification Entra uniquement, base de données SQL Basic de 2 Go, Application Insights et Log Analytics.

## Prérequis

Pour le déploiement, installez les outils ci-dessous. Docker doit exécuter des conteneurs Linux.
Python sur l’hôte exécute uniquement les hooks de déploiement de la bibliothèque standard ; il n’a pas besoin de
Flask, de pyodbc ni d’un pilote ODBC installé localement.

Utilisez le **même compte Azure, même locataire et même abonnement** pour `az` et `azd`.
Le modèle par défaut s’attend à ce qu’un utilisateur humain effectue le déploiement, et non à un principal de service CI.

• **Azure Developer CLI:** Stable `azd` **1.40.1 ou version ultérieure**, avec la prise en charge du déploiement de conteneurs App Service.
• **Azure CLI:** Connectez-vous avec une identité qui peut devenir l’administrateur SQL Entra.
• **Docker:** Créer et exécuter des conteneurs Linux `amd64` , y compris sur les machines de développement ARM.
• **Python:** Python 3.10+ sur l’hôte pour les hooks ; l’image de l’application utilise **3.15.3**, la dernière version stable vérifiée le 2026-12-10.
• **PowerShell 7:** Requis pour les hooks azd sous Windows. Les hooks POSIX utilisent `sh` et `python3`.
• **Autorisations Azure:** Création de ressources, ainsi que `Microsoft.Authorization/roleAssignments/write`, par exemple Contributor et Role Based Access Control Administrator à la portée du déploiement. Le provisionnement attribue AcrPull, limité à ACR, à l’application et AcrPush au responsable du déploiement.
• **Réseau:** Connaissez l’adresse IPv4 publique de sortie de votre machine. Un VPN ou un proxy d’entreprise peut modifier l’adresse que SQL voit.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Les dépendances Python sont épinglées sur des versions stables vérifiées le 2026-12-10 :
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 et
microsoft-opentelemetry 1.6.0. L’image utilise Debian 13 (Trixie), pris en charge par
Microsoft ODBC Driver 18, et installe le dernier `msodbcsql18` paquet provenant du
dépôt Debian 13 de Microsoft. La compilation accepte l’EULA de ce pilote.
La compilation Docker utilise par défaut l’index public PyPI ; `PYTHON_PACKAGE_INDEX` est un
argument de compilation facultatif destiné au miroir HTTPS de paquets de confiance d’une organisation.
Ne placez jamais les identifiants du miroir dans les arguments de compilation.

## Déployer et initialiser

Les commandes suivantes utilisent PowerShell depuis la racine du dépôt. Fournissez votre propre
adresse IPv4 publique en privé ; ne collez pas d’informations de compte ni de jetons dans
Git, les tickets ou les journaux. `azd` enregistre les valeurs d’environnement dans le répertoire ignoré `.azure`
répertoire.

Le provisionnement modifie les ressources Azure et crée les attributions de rôles documentées.
Examinez le modèle et les implications en matière de coûts avant de l’exécuter.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Choisissez une région prise en charge lorsque vous y êtes invité. `AZURE_PRINCIPAL_ID`, fourni par azd,
devient l’administrateur SQL Entra. L’authentification SQL par mot de passe est désactivée.
Le provisionnement laisse une référence d’image de conteneur en attente ; le site commence à servir
l’application uniquement après `azd deploy` construit, envoie et sélectionne son image.

Le `postprovision` hook :

1. Génère une copie locale de l’image de l’application avec une balise unique.
2. Obtient un jeton d’accès limité à SQL à partir de votre session Azure CLI, à l’aide de l’abonnement
   approvisionné.
3. Transmet ce jeton à un conteneur éphémère sur **stdin**, et non comme argument de commande,
   un fichier d’environnement, une couche d’image ou des sorties de déploiement.
4. Crée `dbo.products` et y insère cinq lignes uniquement lorsque la table est vide.
5. Crée un utilisateur de base de données contenu pour l’identité managée de l’application et lui accorde
   **SELECT sur `dbo.products` uniquement**. La création explicite basée sur le SID évite d’exiger
   des autorisations de lecture de l’annuaire pour l’identité du serveur SQL. Pour `TYPE = E`
   les identités managées, ce SID encode le **ID client**, et non son
   identifiant d’objet/de principal. Le hook lit `WEB_IDENTITY_CLIENT_ID`; l’application sélectionne
   la même identité au moyen de `AZURE_CLIENT_ID`. Les ID de principal restent appropriés pour
   les attributions de rôles Azure, mais ne doivent pas être utilisés pour ce SID SQL.
6. Valide la transaction de manière atomique, ou l’annule en cas d’échec, puis supprime son conteneur et son
   image portant la même balise unique. Un verrou applicatif transactionnel sérialise les exécutions de bootstrap.
   La propriété de la transaction reste du ressort d’ODBC (`autocommit=False` et
   `commit()`/`rollback()`); aucune instruction SQL explicite `BEGIN TRANSACTION` n’est ajoutée en plus.
   La réussite n’est consignée qu’une fois la validation de la transaction et la fermeture de la connexion terminées.

L’application n’initialise jamais le schéma ni n’insère de données au démarrage et ne dispose d’aucun droit DDL/écriture
autorisations. Gunicorn se contente de traiter les requêtes. L’amorçage réessaie brièvement pour vérifier la disponibilité SQL
de l’instance. En cas d’échec, vérifiez votre identité CLI, l’administrateur SQL Entra et l’adresse du
pare-feu, puis réessayez :

```powershell
azd hooks run postprovision
azd deploy
```

La suppression/le remplacement de l’identité de l’application ne réassocie pas silencieusement un utilisateur SQL existant
Utilisateur SQL : l’amorçage échoue afin qu’un administrateur puisse d’abord examiner cet utilisateur.
La migration depuis une ancienne version de cet exemple reposant sur un mot de passe doit utiliser un
**nouvel environnement azd**; la conversion de l’authentification et des utilisateurs d’un serveur existant
constitue une migration administrative distincte.

## Vérifier l’API déployée

Après le déploiement, appelez les points de terminaison ci-dessous. L’API ne dispose pas d’interface utilisateur dans un navigateur ni de routes d’écriture
Une table vide est valide ; sur une base de données vierge, vous devriez voir cinq
produits.

`/health` vérifie que l’application peut interroger la **véritable table des produits**, et non simplement
établir une connexion. Elle détecte donc l’absence de schéma et d’autorisation SELECT
ainsi que les échecs de connexion.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Attendu : accueil 200 ; état de santé 200 avec `status: healthy`; cinq produits ; Laptop au prix de
1299.99 ; ID inexistant 404. Une défaillance de la base de données renvoie un état de santé 503 et une requête 500,
avec des erreurs génériques qui ne révèlent pas les détails de connexion/du compte.

## Validation locale sans Azure

Ces commandes compilent le véritable environnement d’exécution et lancent les tests unitaires de la bibliothèque standard.
Les tests simulent les connexions SQL et les identifiants, **pas** le routage Flask ou le format des réponses
sérialisées. Aucune connexion à Azure, aucun service SQL, secret ou destination de télémétrie n’est
nécessaire.

Le test HTTP ci-dessous utilise explicitement du **SQL simulé**: : il vérifie Gunicorn et le
contrat HTTP, et non l’authentification Azure SQL ou la syntaxe SQL. Les fichiers de test sont exclus
de l’image de l’application.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

Pour effectuer un test HTTP local en conditions réelles, choisissez un nom de conteneur unique et un port inutilisé :

```powershell
$Name = "database-app-mock-$([guid]::NewGuid().ToString('N').Substring(0,12))"
docker run -d --platform linux/amd64 --name $Name -p 127.0.0.1:18080:8000 `
  --mount "type=bind,source=$Sample\tests,target=/tests,readonly" `
  database-app:local gunicorn --bind 0.0.0.0:8000 --pythonpath /app `
  --chdir /tests mock_wsgi:application
try {
    curl.exe --fail-with-body http://127.0.0.1:18080/health
    curl.exe --fail-with-body http://127.0.0.1:18080/products
} finally {
    docker rm -f $Name
}
```

Attendez un instant que Gunicorn démarre avant d’envoyer des requêtes. Pour vérifier les échecs,
exécutez l’image normalement **sans paramètres SQL**: `/` reste à 200 et `/health`
renvoie 503. Il n’existe délibérément aucun commutateur d’exécution permettant d’activer une fausse base de données.

Compiler l’infrastructure sans provisionnement :

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Développement local avec du vrai SQL

Utilisez une installation de Python 3.15 et Microsoft ODBC Driver 18 pour le développement natif.
L’application utilise votre identité Azure CLI lorsque `AZURE_CLIENT_ID` n’est pas définie. Azure définit
cette variable sur l’identité managée attribuée dans le conteneur déployé.

Connectez-vous en tant qu’administrateur SQL Entra provisionné, ou demandez à un administrateur
de créer un utilisateur développeur distinct disposant des autorisations de base de données appropriées. Assurez-vous
que la règle de pare-feu du développeur correspond à votre adresse de sortie actuelle.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` est une référence, **qui n’est pas automatiquement chargée**. L’application construit une
chaîne de connexion chiffrée à partir de paramètres distincts de nom d’hôte/paramètres de base de données et fournit
un nouveau jeton d’accès Entra pour chaque connexion. Le regroupement ODBC est désactivé afin que
les connexions fermées authentifiées par jeton ne soient pas réutilisées de manière inattendue.

## Supervision et dépannage

L’application utilise la **Microsoft OpenTelemetry Distro**, désormais recommandée par
Microsoft Learn pour les nouvelles instrumentations Python et les migrations depuis OpenCensus.
Elle s’initialise avant Flask et sélectionne uniquement le journaliseur nommé `database_app` .
Les paramètres d’Application Insights sont fournis par l’infrastructure, et non enregistrés dans le dépôt sous forme de
chaînes de connexion ni affichés dans les sorties de déploiement.

La télémétrie automatique des requêtes Flask et les journaux d’application nommés sont activés lorsque
`APPLICATIONINSIGHTS_CONNECTION_STRING` est présent. Cela **ne** configure pas
L’audit SQL, les spans de dépendance SQL, les alertes ou le réseau privé. Les tests locaux
laissent la télémétrie désactivée. N’initialisez pas les distributions Microsoft et Azure Monitor
dans le même processus, et n’activez pas la double instrumentation automatique d’App Service.

Après les requêtes, consultez les journaux Application Insights en tenant compte du délai d’ingestion :

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Échec du déploiement de l’image:** Vérifiez la version d’azd, Docker, la sortie du point de terminaison ACR et la propagation de l’attribution du rôle au registre. Réessayez `azd deploy` après la propagation ; n’activez pas les mots de passe d’administrateur du registre.
• **Erreurs ODBC:** L’image installe Driver 18 et `libgssapi-krb5-2`. Le développement natif nécessite le même pilote pris en charge ; installer pyodbc seul ne suffit pas.
• **Échec de l’amorçage:** Vérifiez que l’identité de la CLI et l’abonnement correspondent à ceux d’azd, vérifiez `SQL_CLIENT_IP`, puis relancez le hook. Le hook masque intentionnellement les exceptions brutes liées aux identifiants/du pilote.
  Les échecs ne signalent que le SQLSTATE et les codes d’erreur SQL numériques, jamais le
  message du pilote. Le SQLSTATE `42000` avec le code SQL `40615` indique un refus du pare-feu SQL.
  Un service HTTPS de type echo-IP auquel on accède par l’intermédiaire d’un proxy peut signaler une adresse IP publique différente
  de l’adresse de sortie utilisée par la connexion/TDS SQL. Vérifiez en privé l’adresse de sortie réelle du client
  SQL et n’autorisez que cette adresse IPv4 précise ;
  n’élargissez jamais le pare-feu à toutes les adresses des clients à des fins de dépannage.
• **État de santé 503:** Vérifiez le schéma, le SID de l’utilisateur contenu, l’autorisation SELECT et le pare-feu SQL. Ne désactivez jamais la vérification TLS pour contourner une erreur de connexion.
  Les journaux d’exécution ne contiennent que le SQLSTATE et les codes SQL numériques. En cas d’échec de connexion,
  vérifiez que le SID SQL encode l’identité managée sélectionnée, à savoir son **ID client**.
  L’amorçage rejette volontairement tout utilisateur existant dont le SID est différent ; un
  administrateur doit examiner et recréer cet utilisateur d’exemple plutôt que de le
  remapper silencieusement.
• **Modifications du schéma:** Mettez à jour les migrations d’amorçage administratives/et relancez le hook. `azd deploy` ne peut volontairement pas modifier le schéma à lui seul.

## Exercices, coûts et nettoyage

Essayez un ID de produit inexistant, puis définissez le prix d’un produit sur zéro via SQL Query
Éditeur en tant qu’administrateur. `/products/1` devrait renvoyer `0.0`, et non `null`.
Rétablissez ensuite le prix d’origine. Ne faites pas d’essais sur des données de production.

B1 App Service, SQL Basic et ACR Basic entraînent des frais récurrents ; l’ingestion et le stockage de Log Analytics
peuvent entraîner des coûts supplémentaires. L’arrêt de l’application web ne met pas fin aux frais du plan App Service
. Consultez le [calculateur de prix](https://azure.microsoft.com/pricing/calculator/).

**Raccourcis pédagogiques:** Le réseau public SQL est activé. `AllowAzureServices`
autorise le trafic d’origine Azure provenant des abonnements d’autres clients, ainsi que
cette application, toujours sous réserve de l’autorisation Entra. `DeveloperBootstrap` autorise votre
une seule adresse IP fournie et persiste, de sorte que la réexécution de l’amorçage/fonctionne pour le développement local.
Supprimez cette règle lorsqu’elle n’est plus nécessaire, ou supprimez l’ensemble de l’exemple avec azd.
La production nécessite également l’authentification de l’API et une mise en réseau privée/avec une portée définie, des
migrations, un examen de l’observabilité et des tests de restauration des sauvegardes/ainsi que des mises à jour des dépendances.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Examinez l’invite de suppression et ne supprimez que les ressources dédiées à l’exemple.
Supprimez votre propre image de test locale à l’aide de `docker image rm database-app:local`.

## Références officielles

La mise en œuvre a été examinée à la lumière de ces sources le **2026-12-10**.
Déploiement dans le cloud, authentification Entra/autorisations et ingestion de télémétrie nécessitent toujours
un abonnement réel pour être vérifiés ; les simulations locales ne le prouvent pas.

• [Versions stables de Python](https://www.python.org/downloads/)
• [Configuration de Microsoft OpenTelemetry pour Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Code source de Microsoft OpenTelemetry Distro](https://github.com/microsoft/opentelemetry-distro-python)
• [Conteneurs App Service avec azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [Hooks azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [ODBC Driver 18 sur Linux](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [Jetons d’accès Entra ODBC](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER avec SID et TYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Configuration d’Entra pour Azure SQL](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Exemples de conteneurs](../../../../examples/container-app) · [Accueil du cours](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->