# Exemple de fiche de validation

Date de l’examen : **10 décembre 2026**. Cette fiche distingue les applications locales exécutables
des structures d’infrastructure, des fragments pédagogiques illustratifs et des
projets externes. Une compilation réussie ou un test simulé ne prouve pas le déploiement.

## Plan et référence de publication

1. Vérifier les métadonnées des versions publiques et les cycles de vie des/environnements d’exécution pris en charge.
2. Mettre à jour les quatre applications locales et l’infrastructure Retail, si nécessaire.
3. Exécuter les tests ciblés des applications, les compilations des conteneurs, la validation de l’infrastructure,
   les vérifications des liens en anglais et la compilation stricte de l’atelier.
4. Effectuer des tests Azure isolés lorsque l’authentification, le quota régional et l’accès réseau
   le permettent ; consigner explicitement les blocages.
5. Vérifier les identifiants dans le diff avant de soumettre la pull request.

La version stable actuelle d’azd est la
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
Le conteneur de développement fixe cette version principale de la CLI ; le `azd:0` tag de fonctionnalité est une
version distincte. La version minimale requise du bundle Foundry, **1.37.0**, est
une version minimale, et ne signifie pas qu’il s’agit de la dernière version publiée.

La version 1.40.2 conserve les guillemets, les barres obliques inverses et les retours à la ligne lors de la substitution d’environnement Bicep/Terraform
Répéter `azd pipeline config` pour les pipelines existants
et examiner la gestion des variables régénérées. La prise en charge des fournisseurs d’extensions dans
`azd infra generate` est en **version préliminaire**, et n’est pas requise pour ces exemples.

| Dépendance | Version publiée actuelle vérifiée | Source en amont |
|---|---|---|
| Python | 3.15.3 dans les images d’applications testées | [Téléchargements Python](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Versions de Node.js](https://nodejs.org/en/about/previous-releases) |
| Flask | 3.1.3 | [PyPI](https://pypi.org/project/Flask/) |
| Werkzeug | 3.1.9 | [PyPI](https://pypi.org/project/Werkzeug/) |
| Gunicorn | 27.0.1 | [PyPI](https://pypi.org/project/gunicorn/) |
| pyodbc | 5.5.0 | [PyPI](https://pypi.org/project/pyodbc/) |
| OpenAI Python | 3.66.0 | [PyPI](https://pypi.org/project/openai/) |
| Azure Identity | 1.27.1 | [PyPI](https://pypi.org/project/azure-identity/) |
| Microsoft OpenTelemetry distro | 1.6.0 | [PyPI](https://pypi.org/project/microsoft-opentelemetry/) |
| Express | 5.3.0 | [npm](https://www.npmjs.com/package/express) |
| Axios | 1.22.0 | [npm](https://www.npmjs.com/package/axios) |
| Application Insights Node | 3.17.1 | [npm](https://www.npmjs.com/package/applicationinsights) |

Les métadonnées du registre ne prouvent pas que l’installation a eu lieu. La première installation de dépendances utilisait
un index auquel manquaient des versions récentes d’OpenAI. PyPI public répertoriait la version 3.66.0, mais son fichier wheel
le point de terminaison de téléchargement des métadonnées/a échoué lors de la négociation TLS depuis l’hôte de validation.
La même version **balise de publication GitHub officielle 3.66.0** a été installée avec succès et a réussi
`pip check`, six tests de régression simulés et l’inférence en direct. Aucune vérification de certificat
n’a été désactivée. La voie d’installation PyPI standard reste tributaire de l’accès de votre
réseau au CDN des paquets.

## Matrice des applications et de l’infrastructure

| Exemple | Périmètre | État de la validation |
|---|---|---|
| [API Flask](../../../examples/container-app/simple-flask-api) | Application CRUD en mémoire | Image AMD64 Python 3.15, tests de régression CRUD ciblés, requêtes HTTP CRUD réelles en local et après déploiement, cohérence des dépendances, Bicep, aperçu azd et déploiement Azure complet réussis |
| [Microservices](../../../examples/container-app/microservices) | Passerelle et API de produits en lecture seule | Images Node 26/et Python 3.15, tests de régression ciblés, requêtes HTTP réelles/de reprise après défaillance, aperçus Bicep et Azure/déploiements, ingestion effective des requêtes du serveur et trois opérations corrélées entre services réussis |
| [Base de données](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 26 tests de régression des conteneurs, ODBC 18 natif, Gunicorn sans privilèges, schéma Bicep/déploiement Azure avec aperçu et dans West US 3 réussis. Deux exécutions d’amorçage, vérification sur une nouvelle connexion des cinq produits persistés et de l’identité SQL correcte, ainsi que lectures HTTP réelles avec identité managée réussies |
| [Chat](../../../examples/azure-openai-chat) | CLI locale, projet Foundry sans mot de passe/modèle | Six tests de régression, cohérence des dépendances, Bicep, validation du modèle Azure, aperçu azd 1.40.2/approvisionnement du paquet/inférence en direct et historique de conversation réussis |
| [Retail](../../../examples/retail-multiagent-arm-template) | Infrastructure et espaces réservés Hello World | Déploiement standard/dans une seule région, West US 3, et les deux vérifications HTTP des espaces réservés réussis. Suivi : 11 tests de régression sur la confidentialité des réponses du modèle/d’inférence/réelle des embeddings/et d’inventaire réussis ; l’approvisionnement multirégion complet reste bloqué, comme indiqué ci-dessous |

Le modèle par défaut du chat `gpt-6.1-sol` (`2026-09-29`) et le modèle par défaut de l’inventaire Retail
`gpt-5.4-mini` (`2026-03-17`) étaient répertoriés dans le catalogue `GenerallyAvailable` East US 2. Les embeddings Retail utilisent la version
du modèle `text-embedding-3-small` et non l’ancien modèle d’embedding `1`Ada
. Il s’agit d’une observation datée, et non d’une garantie de disponibilité
dans chaque région ou abonnement. Vérifier chaque région séparément et exclure les versions
obsolètes/qui ont été retirées avant l’approvisionnement.

Le nouveau compte Foundry dédié/et son projet/ont été approvisionnés avec succès. L’inférence v1 réelle
sans mot de passe a renvoyé le mot demandé avec 31 jetons signalés ;
une deuxième requête a correctement utilisé le contexte de conversation précédent. Le compte indique
`disableLocalAuth: true`. Aucune clé API n’a été récupérée ni enregistrée.

Le test Retail montre pourquoi une validation ARM réussie et un quota de modèle ne constituent pas
des réservations de capacité : Azure AI Search dans East US 2 a renvoyé `InsufficientResourcesAvailable`.
L’opération ayant échoué a été examinée. Avec l’approbation explicite de l’utilisateur, un test distinct
standard à région unique dans West US 3/a ensuite été approvisionné avec succès. Les points de terminaison des espaces réservés des deux tests
ont été vérifiés, et la ressource Search de la nouvelle tentative complète
a indiqué que l’approvisionnement standard avait réussi. Ces premiers tests n’ont pas
validé l’approvisionnement multirégion, l’inférence des embeddings d’inventaire/ni une application d’agent fonctionnelle. Le suivi ci-dessous ajoute des appels réels à l’inventaire et aux embeddings
mais ne prétend pas fournir une application d’agent fonctionnelle.
L’évaluation complète du modèle par défaut a également détecté de véritables défauts de configuration : le modèle d’inventaire actuel

était absent de West US 2, et la référence SKU d’embedding régionale sélectionnée
était absente de France Central. Les paramètres par défaut utilisent désormais West US 3 pour l’inventaire et
pour les embeddings. Les vérifications des modèles par défaut concernant les quatre modèles
`GlobalStandard` la version/et la référence SKU, ainsi que les quotas agrégés,/réussissent dans les trois régions configurées. Le traitement mondial
n’implique pas la résidence des données dans la région du compte.
La mise à jour de la télémétrie modifie le comportement, elle ne se limite pas à une mise à niveau des dépendances : les SDK doivent démarrer

avant l’importation de leurs frameworks Web. Le graphe de dépendances transitives d’OpenTelemetry pour Node
nécessitait également les substitutions d’API
et d’exportateur compatibles documentées ; mélanger aveuglément/des générations de fournisseurs produisait une traçabilité inactive. De vrais tests de régression du SDK couvrent désormais
ce cas, et les images Azure reconstruites ont émis les spans serveur des deux services avec des identifiants
d’opération partagés. L’exemple Flask simple reste limité à stdout ; une ressource Insights
n’instrumente pas automatiquement cette application.
Le test SQL dans le cloud a révélé deux défauts qui n’étaient pas visibles lors des lectures simulées. L’utilisateur

de la base de données doit être associé à l’
identifiant client **de l’identité managée, et la connexion ODBC**, doit gérer une seule transaction avec une validation explicite. Une transaction imbriquée avait auparavant
journalisé un succès sans enregistrer le schéma,
`BEGIN TRANSACTION` les lignes initiales ni l’utilisateur. Les tests de régression avec état couvrent désormais la validation et l’annulation.
L’image reconstruite a terminé deux fois l’amorçage ; une nouvelle connexion d’administrateur
a ensuite vérifié qu’exactement cinq lignes avaient été persistées et que l’utilisateur SQL correspondait à l’identifiant client. L’application
déployée a renvoyé, grâce à son identité managée, la réponse d’intégrité attendue, cinq
produits avec les champs JSON et les prix exacts, le détail correspondant d’un produit, ainsi qu’un
404 correct pour un produit introuvable. L’authentification SQL Entra uniquement est activée et
l’authentification de l’administrateur du registre est désactivée.
La première région SQL a renvoyé

; une nouvelle tentative dans West US 3, explicitement approuvée, `ProvisioningDisabled`a réussi. L’adresse du proxy HTTPS de l’hôte de validation différait également de son adresse de connexion SQL. Seule l’adresse client exacte
observée par SQL a été autorisée pour l’amorçage ; aucun jeton, aucune adresse ni aucune erreur de connexion brute
n’a été publiée.
Les ressources Foundry dédiées sont conservées à la demande de l’utilisateur et peuvent
continuer à entraîner des frais. Le nettoyage des six autres groupes de ressources de test a été

autorisé et demandé. L’absence des six groupes temporaires d’origine est désormais confirmée,
y compris celle du groupe Microservices qui était encore en attente. Les ressources Retail de suivi
avaient initialement été conservées pour examen ; leur suppression, approuvée séparément,
est maintenant terminée et l’absence du groupe a été vérifiée. L’absence du groupe de secours inutilisé
est également confirmée. Les ressources Foundry dédiées au chat
sont toujours conservées. Aucun groupe de ressources sans rapport avec ces tests n’a été ciblé.
Couverture de suivi et plans de déploiement sûrs
Le suivi utilise du texte de test généré et des sources publiques propres, et non des données

## d’applications privées. Les éléments publics comprennent les versions de paquets, les identifiants de commits publics,

les vérifications et leurs résultats ; ils excluent les identifiants, les points de terminaison privés, les identifiants de compte et de
ressource, les vidages bruts d’environnement, le texte des modèles et les valeurs vectorielles.
Les compilations et les tests locaux sont distincts du déploiement dans le cloud. Les cinq plans de
déploiement externes ci-dessous ne sont

ni exécutés ni approuvés pour l’approvisionnement
; chacun **nécessite de vérifier à nouveau la disponibilité du service, les quotas, les autorisations et la confidentialité.**; Appels réels à l’inventaire Retail et aux embeddings
Une tentative multirégion isolée a créé un déploiement d’inventaire dans West US 3

### et un déploiement d’embedding dans France Central. Le modèle d’inventaire a correctement

répondu à une question inventée sur la référence SKU d’un produit
avec une réponse complète et une utilisation des jetons positive.
Le modèle d’embedding a renvoyé deux vecteurs à index unique, finis et non nuls, de/1 536 dimensions
avec une utilisation positive. Les deux appels ont utilisé des jetons
Entra à courte durée de vie en mémoire de processus ; aucune clé API n’a été récupérée. **Le déploiement standard de l’environnement de base dans East US 2 a tout de même rencontré un échec de capacité Search après**, la validation ARM réussie et un aperçu limité à la création. Une solution de repli dans West US 3, explicitement approuvée,
a ensuite été bloquée par une restriction d’approvisionnement côté service ;

aucun groupe de secours n’a été créé. Les autres tentatives d’approvisionnement ont été interrompues. Azure
Support doit résoudre cette restriction ; changer d’identités, de régions ou d’API
ne constitue pas une solution de contournement.
À la demande de l’utilisateur, les deux orchestrations ARM initiales ont été annulées et l’annulation
confirmée
. Les ressources de suivi terminées ont d’abord été conservées

pour examen. L’utilisateur a ensuite approuvé la suppression du seul groupe de validation Retail restant
et a explicitement demandé de conserver le groupe Foundry dédié au chat. `Canceled`La suppression Retail est terminée et une vérification explicite ultérieure confirme
que le groupe est absent. Le groupe Foundry conservé est toujours présent ; les six groupes temporaires initiaux
et le groupe de secours inutilisé ont également été vérifiés et sont absents.
La vérification finale était en lecture seule : aucune suppression n’a été soumise de nouveau, aucun élément supprimé de façon réversible
n’a été purgé et aucun approvisionnement supplémentaire n’a été tenté. Les ressources Foundry conservées
peuvent toujours entraîner des frais ; la facturation des ressources supprimées peut être mise à jour avec retard.
La création d’un nouveau compte d’évaluation principal
et d’un environnement de base multirégion complet ne sont
pas certifiées

Le déploiement Foundry du chat conservé n’a pas été ciblé./Le vérificateur de fumée
**synthétique et réutilisable**. exige les quatre déploiements et échoue si l’un d’eux manque. Ses vérifications de réponse,

de forme des embeddings, de destination HTTPS, de refus des redirections et de masquage des erreurs [sont couvertes par la suite de tests Retail. Une réponse HTTP réussie sans texte attendu complet,](../../../examples/retail-multiagent-arm-template/verify_inference.py)
sans utilisation positive ni forme de vecteur requise ne constitue pas une réussite.
Compilation complète de l’image du conteneur de développement
L’image complète des fonctionnalités se compile avec succès sur
Python 3.15 Bookworm

### La tentative avec

Trixie a révélé deux défauts de configuration : la fonctionnalité Docker exigeait la sélection **de Docker CE**. et le paquet Azure CLI de la distribution avait des importations
défectueuses. Bookworm installe le paquet Azure CLI de Microsoft
avec son propre environnement Python ; la CLI et l’application n’ont pas besoin (`moby: false`)de la même version de l’interpréteur. L’installation facultative des paquets Node a également été
ajustée pour éviter une voie d’accès au registre npm défaillante et inutile. `monitor` L’image terminée a été `rdbms` Elle indique Python d’application
Azure CLI
et le Python
fourni avec la CLI

Le correctif Python de l’image du conteneur de développement diffère de celui des
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
images d’application 3.15.3 testées séparément ; une balise de version mineure identique **3.15.2**, n’implique pas un correctif de version identique. **2.94.1**, La commande postCreate par défaut
échoue toujours lors de la négociation TLS avec l’hôte de fichiers PyPI public sur ce réseau de validation. **3.14.10**. Avec un miroir public sélectionné explicitement et dont le certificat est vérifié, la commande postCreate et la compilation stricte de l’atelier
réussissent. Lors de cette exécution,
l’aide MySQL et la compilation Bicep réelle

réussissent également. Le miroir est facultatif et n’est pas intégré à la configuration par défaut ; voir le **guide du conteneur de développement
. Aucune vérification de certificat n’a été désactivée.**. Les compilations ont utilisé une copie publique exportée sans Git,
sans état cloud, profils utilisateur,
agents SSH, authentification au registre, fichiers d’environnement privés ni socket Docker de l’hôte monté. Aucun conteneur privilégié n’a été exécuté. L’installation des fonctionnalités Docker `az monitor --help`et les outils client sont couverts ; le comportement du démon Docker-in-Docker privilégié et le démarrage interactif de VS Code
Codespaces ne sont
pas [certifiés par ces vérifications.](../docs/chapter-01-foundation/dev-containers.md).
Épinglage des sources externes et périmètre de validation

Le suivi externe utilise ces commits publics exacts, et non une branche évolutive./Les builds ont utilisé une copie publique exportée sans Git
ni état cloud, profils utilisateur,
agents SSH, authentification au registre, fichiers d’environnement privés ni socket Docker de l’hôte monté. Aucun conteneur privilégié n’a été exécuté. L’installation des fonctionnalités Docker
et les outils client sont couverts ; le comportement du démon Docker-in-Docker privilégié et le démarrage interactif de
VS Code/Codespaces ne sont **pas** certifiés par ces vérifications.

### Références de sources externes et périmètre de validation

Le suivi externe utilise ces commits publics exacts, et non une branche évolutive.
Le dénominateur est **20 unités d’application déployables**: déclarées séparément
comptent séparément, tandis qu’une image combinée d’API/et d’interface frontale compte une fois.
La compilation du code source, la création d’images de conteneurs, les tests HTTP locaux et le
déploiement sur Azure constituent des niveaux de preuve différents ; aucun ne remplace le suivant.

| Dépôt externe | Archivé | Unités | Commit public épinglé |
|---|---|---:|---|
| todo-nodejs-mongo | Oui | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | Oui | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | Oui | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | Oui | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | Non | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | Non | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | Non | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | Non | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | Oui | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | Non | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

Les sources archivées restent des références historiques, que la compilation
réussisse ou non. Les cinq plans ci-dessous s’appliquent uniquement aux références maintenues et n’autorisent ni
l’exécution dans le cloud ni les modifications de leur code source amont.

**Onze des 20 vérifications au niveau des unités terminées:** quatre images de conteneur, deux API C# API
compilations de versions et cinq compilations de modules Java/tests (sept tests réussis).
Seule l’image Go a utilisé le chemin de paquet par défaut ; les trois autres images réussies
ont utilisé un miroir Python public explicite. Les deux API C# ont nécessité le
point de terminaison NuGet v2 officiel alternatif. Il ne s’agit pas de onze réussites de bout en bout de l’application
ou de déploiement Azure. Le résultat Search concerne son image backend, pas
l’empaquetage de l’interface frontale ni les hooks de déploiement.

Les **neuf autres unités n’ont pas abouti**. Les téléchargements Python par défaut ont échoué à cause du TLS du site de fichiers public ;
npm a tout de même généré des erreurs d’installation internes ou échoué au niveau TLS
avec la vérification des certificats activée et TLS 1.2 sélectionné. Un code de sortie npm égal à
zéro n’a pas été accepté comme réussite lorsque des outils de compilation requis étaient absents.
L’API todo Python archivée présente également un défaut indépendant dans ses dépendances de test :
ses exigences déclarées omettent `httpx`, si bien que la collecte des tests a échoué avant toute
exécution de test ou opération sur la base de données.

### Preuves de compilation externes au niveau des unités

Les chemins source ci-dessous sont relatifs aux dépôts publics épinglés. Les commandes de langage
ont été exécutées dans des conteneurs Linux jetables, dans les répertoires indiqués ;
les commandes Java ont été exécutées depuis la racine du dépôt. Les lignes d’images font référence à
`docker build -f Dockerfile .` depuis le contexte public indiqué, avec une configuration client Docker sans authentification
et sans montage de son socket dans un conteneur. Aucun code d’application amont n’a été modifié. Les copies des Dockerfiles Python ont utilisé
uniquement un ajustement du transport des paquets.
uniquement un ajustement du transport des paquets.
Les versions du SDK/de base/et de l’environnement d’exécution déclarées par les sources externes ont été testées, sans
modernisation ni certification par rapport à la référence actuelle de la version locale de ce cours.

| Unité | Chemin source | Commande et résultat |
|---|---|---|
| Interface web Node todo | `src/web` | `npm ci --include=dev`: code de sortie 0 avec erreur interne du gestionnaire de sortie npm ; `npm run build`: code de sortie 127, manquant `tsc` |
| API Node todo | `src/api` | Même résultat d’installation ; `npm run build`: code de sortie 127, précompilation manquante `eslint` |
| C# API SQL | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` et `dotnet build Todo.Api.csproj -c Release --no-restore`: les deux avec code de sortie 0, deux avertissements liés aux valeurs nullables |
| C# Interface web SQL | `src/web` | `npm ci --include=dev`: code de sortie 0 avec erreur interne ; `npm run build`: code de sortie 127, manquant `tsc` |
| C# API Function | `src/api` | Même restauration avec configuration explicite : code de sortie 0 ; `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: code de sortie 0, y compris la restauration de WorkerExtensions généré |
| C# Interface web Function | `src/web` | `npm ci --include=dev`: code de sortie 0 avec erreur interne ; `npm run build`: code de sortie 127, manquant `tsc` |
| API Python todo | `src/api` | Compilation Docker par défaut : échec TLS PyPI. La compilation avec `pip install -r requirements.txt -r requirements-test.txt`: code de sortie 0 ; `pytest -s -q tests`: code de sortie 4 pendant l’importation, manquant `httpx`. Aucune compilation d’image avec miroir n’a réussi |
| Interface web Python todo | `src/web` | `npm ci --include=dev`: code de sortie 0 avec erreur interne ; `npm run build`: code de sortie 127, manquant `tsc` |
| Store Node | `node-service` | Compilation du Dockerfile : code de sortie 1 à `npm install`; aucune image |
| Store Python | `python-service` | Compilation de la copie du Dockerfile avec miroir : code de sortie 0 |
| Store Go | `go-service` | Compilation du Dockerfile par défaut : code de sortie 0 ; le `GET /inventory?id=smoke` test local isolé du réseau a renvoyé la réponse standard attendue |
| Image combinée AI Chat | `src` | Copie du Dockerfile avec miroir : code de sortie 1 lors de la configuration APT de NodeSource/après les dépendances Python. L’amorçage pnpm séparé a échoué en mode TLS strict ; la compilation de l’interface frontale n’a pas été atteinte |
| Image combinée AI Agents | `src` | Mêmes échecs à l’étape de compilation de l’image et d’amorçage pnpm ; la compilation de l’interface frontale n’a pas été atteinte |
| Image backend Search | `app/backend` | Compilation de la copie du Dockerfile avec miroir : code de sortie 0 ; interface frontale, tests, hooks et test cloud non exécutés |
| Image de l’API Contoso Chat | `src/api` | Compilation de la copie du Dockerfile avec miroir : code de sortie 0 ; aucune inférence/évaluation |
| Passerelle API Java | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: code de sortie 0, quatre tests |
| Clients Java | `src/spring-petclinic-customers-service` | Même commande Maven avec `-pl spring-petclinic-customers-service`: code de sortie 0, un test |
| Vétérinaires Java | `src/spring-petclinic-vets-service` | Même commande Maven avec `-pl spring-petclinic-vets-service`: code de sortie 0, un test |
| Visites Java | `src/spring-petclinic-visits-service` | Même commande Maven avec `-pl spring-petclinic-visits-service`: code de sortie 0, un test |
| Agent de chat Java | `src/spring-petclinic-chat-agent` | Même commande Maven avec `-pl spring-petclinic-chat-agent`: code de sortie 0 ; aucun test signalé ni modèle appelé |

Les cinq interfaces frontales todo/et API dont la compilation npm a échoué ont utilisé
`npm ci --include=dev` avec `NODE_OPTIONS=--tls-max-v1.2` SSL strict toujours
activé. La tentative partagée `npm install -g pnpm@10.6.0` pour les deux démarrages rapides d’IA
s’est terminée avec le code 1 à la suite d’une alerte de négociation TLS. Les vérifications syntaxiques et les installations de dépendances terminées ne sont pas comptabilisées comme des compilations d’application réussies.
Les vérifications syntaxiques et les installations de dépendances terminées ne sont pas comptabilisées comme des compilations d’application réussies.

L’autre source Python a été
`https://pypi.tuna.tsinghua.edu.cn/simple`, sélectionnée explicitement avec
`--index-url` dans des espaces de compilation vierges, jamais comme paramètre permanent de l’hôte.
La vérification des certificats est restée activée. Un miroir public constitue un choix distinct en matière de confiance dans l’approvisionnement des paquets, et non un moyen d’envoyer des dépendances privées ou
des données d’application ; utilisez une source approuvée par votre organisation pour votre propre travail.
utilisez une source approuvée par votre organisation pour votre propre travail.

Les deux compilations C# ont utilisé des conteneurs du SDK .NET 8 et un `/workspace/NuGet.Config`
éphémère dont la liste de sources de paquets ne contenait que `https://www.nuget.org/api/v2/`.
La compilation Function a également transmis explicitement cette source pour la restauration de WorkerExtensions généré. Ces paramètres temporaires n’ont pas été enregistrés dans le dépôt amont.
Ces paramètres temporaires n’ont pas été enregistrés dans le dépôt amont.
La compilation réussie de sources archivées ne constitue pas une approbation de la prise en charge à l’exécution.

Aucun hook AZD externe, déploiement cloud, appel de modèle, changement de base de données partagée
ni test d’exécution privilégié n’a été réalisé. La compilation Java et les/tests ne certifient pas ses
images de conteneur ni ses services. Le test HTTP Go est le seul test externe d’exécution de service
présent ici ; les autres vérifications réussies concernent uniquement la compilation et les/tests.

### Plan de déploiement externe : API Store sur Container Apps

Utilisez un nouveau groupe dédié dans une région approuvée séparément. La configuration de base nécessite
un registre privé, un environnement Container Apps, trois services, Log Analytics,
Application Insights, Cosmos DB, une base de données des commandes, un/conteneur et l’état Dapr.
Le conteneur Cosmos a un maximum de mise à l’échelle automatique de 4 000 RU/s. Désactivez l’API facultative
Management pour le premier test au lieu d’accepter sa valeur par défaut Bicep.

Avant le provisionnement, résolvez les paramètres de nom d’utilisateur et de/mot de passe du registre amont
ainsi que le composant d’état basé sur une clé Cosmos. Préférez les extractions du registre à l’aide d’une identité managée limitée et l’accès à l’état Dapr pris en charge via Entra. N’écrivez pas les identifiants dans un fichier de
paramètres et ne modifiez pas discrètement le modèle externe en prétendant qu’il a été validé.
Ce plan nécessite une configuration sans mot de passe, examinée séparément, avant approbation.
Ce plan nécessite une configuration sans mot de passe, examinée séparément, avant approbation.
Ensuite, compilez et/envoyez les trois images, validez le modèle examiné et son aperçu,
déployez, puis testez `/`, `/inventory?id=smoke`et effectuez des écritures de commandes synthétiques
explicitement approuvées/et des lectures. Conservez toutes les ressources jusqu’à l’examen par l’utilisateur ; ne supprimez que le
groupe dédié exact après approbation distincte du nettoyage.

### Plan de déploiement externe : démarrage rapide AI Chat

Utilisez un nouveau groupe et un projet IA, pas le projet de cours conservé. La configuration de base amont comprend
un compte et un/projet IA et un déploiement de chat, Storage, un registre,
la surveillance, un environnement Container Apps, une/application, une identité de charge de travail et des attributions de rôles.
Search est facultatif et désactivé par défaut. Vérifiez la/version/et la capacité du modèle
dans le catalogue régional actuel au lieu de supposer que ses valeurs par défaut restent
appropriées.

Examinez les `preup` scripts de validation de l’environnement et les `postdeploy` avant de les exécuter
`azd up`. Confirmez la région, le quota du modèle, les autorisations d’attribution de rôles et
l’accès sans clé de la charge de travail ; laissez désactivé l’enregistrement du contenu GenAI. Après validation du modèle
et/aperçu, puis approbation explicite du déploiement, testez la racine de l’interface et une
requête `/chat` synthétique dont la sortie est complète. Conservez les nouvelles ressources jusqu’à
l’examen ; le nettoyage nécessite l’approbation du groupe exact, y compris pour le comportement de suppression réversible.

### Plan de déploiement externe : démarrage rapide AI Agents

Utilisez un autre nouveau groupe et un nouveau/projet dans une région autorisée par le Bicep épinglé
(`eastus`, `eastus2`, `swedencentral`, `westus`, ou `westus3`), sous réserve de la disponibilité actuelle des modèles
d’agent. La configuration de base comprend un compte et un/projet IA, un modèle,/Storage, un registre, la surveillance, un environnement Container Apps et une
application, une identité de charge de travail/et des attributions de rôles. Search et les embeddings facultatifs sont désactivés par défaut.
Les paramètres de modèle du fichier de paramètres et de la solution de repli Bicep diffèrent ; résolvez-les explicitement.
Examinez tous les hooks AZD, désactivez le traçage du contenu des messages, validez le modèle choisi,

sa version,
son SKU,/sa capacité et préparez un aperçu limité à la création avant approbation./sa capacité et préparez un aperçu limité à la création avant approbation./sa capacité et préparez un aperçu limité à la création avant approbation.
Ensuite, provisionnez et/déployez selon le processus examiné, `azd up` testez `/`et faites fonctionner
le point de terminaison de l’exemple avec des entrées synthétiques. L’évaluation de l’agent ou les `/agent` flux de travail de l’équipe rouge sont des opérations distinctes et facturables, et non des vérifications automatiques
de bon fonctionnement. Conservez les ressources et tout état de test synthétique jusqu’à l’examen ; le nettoyage
nécessite une autorisation distincte pour le groupe exact.
nécessite une autorisation distincte pour le groupe exact.

### Plan de déploiement externe : démonstration Search + OpenAI

Choisissez d’abord la cible d’hébergement : les valeurs Bicep par défaut du dépôt épinglé sélectionnent App Service avec un
plan B1, malgré les mentions de Container Apps dans son README. Le plan initial comprend un
nouveau plan B1, une/Web App, Search Basic, des déploiements de chat OpenAI et d’/embeddings, Storage et
la surveillance. Laissez désactivés Speech facultatif, l’historique Cosmos, l’évaluation et l’ingestion cloud.
Sélectionnez explicitement les noms et versions de modèles actuels, les noms de déploiement, les SKU et les
capacités ; ses substitutions d’environnement ne sont pas des valeurs par défaut de déploiement validées.

Examinez les hooks AZD et le comportement d’indexation, utilisez uniquement les documents générés et confirmez les rôles Entra pour l’accès de l’application à
Search,/OpenAI et/Storage. Après les vérifications régionales,
la validation,/l’aperçu et l’approbation du déploiement, exécutez le flux `azd up`examiné, vérifiez
`/`et examinez une réponse synthétique avec les citations attendues. Ne placez jamais de `/chat` documents privés dans le répertoire de données d’exemple.
Search peut entraîner des frais même après l’interruption d’un déploiement.
Conservez le groupe dédié pour examen et
demandez ultérieurement l’approbation du nettoyage pour ce périmètre précis.

### Plan de déploiement externe : Java sur Container Apps

Utilisez un nouveau groupe dédié dans une région autorisée par le dépôt amont. La configuration de base comprend un
registre, des identités, un réseau virtuel, un/sous-réseau, un environnement Container Apps, trois composants Java gérés,
cinq services d’application, une base de données MySQL Flexible Server,/la surveillance et
OpenAI. Les valeurs par défaut de la base de données sont Burstable B1ms, 20 Go, une sauvegarde de sept jours et aucune haute disponibilité.
Examinez la valeur par défaut obsolète pour les embeddings et l’ancienneté des images au regard de leur cycle de vie actuel
et de la prise en charge des images avant de choisir une configuration de déploiement.

Résolvez d’abord une deuxième incohérence : les paramètres sélectionnent des images MCR précompilées et datées, tandis que
décrit des compilations depuis les sources et son `azure.yaml` flux de travail personnalisé `up` ne fait que provisionner. Choisissez explicitement entre les images précompilées et celles compilées depuis les sources ; aucune de ces
voies n’est certifiée par une compilation Maven. Résolvez également le processus d’initialisation du mot de passe administrateur
et la règle étendue de pare-feu de la base de données pour les services Azure avant approbation.
et la règle étendue de pare-feu de la base de données pour les services Azure avant approbation.
Privilégiez un accès à la base de données sans mot de passe/pour l’amorçage lorsqu’il est pris en charge ; aucun mot de passe
fichier ni ligne de commande contenant des secrets n’est autorisé par ce plan. Après ces
décisions, examinez les hooks, validez/la prévisualisation, déployez le chemin d’image sélectionné et
testez la passerelle ainsi que les routes Petclinic en lecture seule. Un appel synthétique à l’agent conversationnel constitue
une vérification distincte du modèle. Conservez tout pour examen ; le nettoyage ultérieur doit être
limité au groupe spécifiquement autorisé, et non à des ressources externes réutilisées.

## Documentation et limites de couverture

La suite de tests unitaires existante du vérificateur de liens passe, et la compilation stricte de l’atelier MkDocs
passe après restauration `requirements-dev.txt` dans un environnement isolé.
La vérification finale hors ligne en anglais indique **67 fichiers, 725 liens locaux, aucun échec**;
ses 272 URL externes sont répertoriées, mais ne sont pas consultées.

Les chapitres en anglais contiennent des fragments partiels de Bicep/YAML/et d’intégration Python, des commandes manuelles
et des modèles externes maintenus indépendamment. Ce ne sont **pas tous
des applications autonomes exécutables**. N’exécutez pas chaque bloc de code délimité comme un script
et ne présentez pas les projets externes comme vérifiés par ces tests locaux. Les examens datés existants de
novembre constituent des éléments historiques, et non des tests nouvellement exécutés en décembre.

L’inventaire initial des blocs de code de l’audit, couvrant le README racine, les chapitres en anglais,
les ressources et l’atelier, a trouvé **42 blocs Python**, tous analysables par la fonction de Python 3.13
`ast.parse`. Cela vérifie
uniquement la syntaxe, et non les imports, la compatibilité des services, l’absence de code d’application environnant,
les identifiants ni le comportement à l’exécution. Le même inventaire comprend 105 fragments Bicep,
59 blocs YAML et 474 blocs Bash simples ; ils n’ont pas été exécutés en masse.
Les scripts de configuration Bash/et les scripts de vente au détail, ainsi que le script de configuration PowerShell, passent les vérifications syntaxiques.
L’audit initial n’a pas compilé l’image du conteneur de développement ni ses/fonctionnalités de bout en bout ;
les résultats de suivi distinguent la compilation d’une image du bon fonctionnement des outils et de l’exécution
post-création.

Les fichiers générés `translations/` et `translated_images/` ne sont pas modifiés.
Aucun identifiant de compte, aucune information d’environnement exportée ni aucune chaîne de connexion ou donnée d’authentification réelle
ne doit figurer dans ce rapport de validation.

Les dix dépôts externes liés par l’index des exemples sont accessibles. Cinq sont
archivés : les quatre liens `todo-*` et les liens `contoso-chat`correspondants. Ils sont désormais explicitement considérés comme des
références historiques ; le guide de démarrage rapide à la racine utilise l’API Flask locale maintenue.
Les éléments de preuve de compilation épinglés ci-dessus ne démontrent pas que les cinq applications externes maintenues
se déploient ou fonctionnent de bout en bout.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->