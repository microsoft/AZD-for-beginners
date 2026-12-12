# Record di convalida di esempio

Data di revisione: **10 dicembre 2026**. Questo record distingue le applicazioni locali eseguibili
dagli scaffold infrastrutturali, dai frammenti di lezione illustrativi e dai
progetti esterni. Una build riuscita o un test simulato non dimostrano l'avvenuta distribuzione.

## Piano e baseline di rilascio

1. Verificare i metadati dei rilasci pubblici e i cicli di vita/dei modelli di runtime supportati.
2. Aggiornare, se necessario, le quattro applicazioni locali e l'infrastruttura retail.
3. Eseguire test mirati delle applicazioni, build dei container, convalida dell'infrastruttura,
   controlli dei link in inglese e build rigorosa del workshop.
4. Eseguire test Azure isolati quando autenticazione, quota regionale e accesso
   alla rete lo consentono; registrare esplicitamente gli impedimenti.
5. Prima di inviare la pull request, verificare che il diff non contenga credenziali.

La versione stabile corrente di azd è
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
Il dev container fissa questa versione del core CLI; il `azd:0` tag della feature è una
versione separata. La versione minima del core richiesta dal bundle Foundry, **1.37.0**, rimane
un requisito minimo, non un'indicazione che sia l'ultima versione.

La versione 1.40.2 mantiene virgolette, barre rovesciate e nuove righe durante la sostituzione delle variabili d'ambiente di Bicep/Terraform
e richiede di rieseguire `azd pipeline config` per le pipeline esistenti
e di verificare la gestione delle variabili rigenerata. Il supporto dei provider di estensioni in
`azd infra generate` è **in anteprima**, e non è un requisito per questi esempi.

| Dipendenza | Versione corrente verificata | Fonte upstream |
|---|---|---|
| Python | 3.15.3 nelle immagini delle applicazioni testate | [Download di Python](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Release di Node.js](https://nodejs.org/en/about/previous-releases) |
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

I metadati del registro non dimostrano che l'installazione sia riuscita. Il primo tentativo di installazione delle dipendenze ha usato
un indice privo delle versioni recenti di OpenAI. PyPI pubblico riportava la versione 3.66.0, ma il relativo wheel
ha restituito metadati il cui endpoint di/download ha fallito l'handshake TLS dall'host di convalida.
Lo stesso **tag ufficiale 3.66.0 della release GitHub** è stato installato correttamente e ha superato
`pip check`, sei regressioni simulate e l'inferenza live. Non sono stati disabilitati i controlli dei certificati
standard. Il percorso d'installazione PyPI standard continua a dipendere dall'accesso della rete
al CDN dei pacchetti.

## Matrice di applicazioni e infrastruttura

| Esempio | Ambito | Stato della convalida |
|---|---|---|
| [API Flask](../../../examples/container-app/simple-flask-api) | Applicazione CRUD in memoria | Immagine Python 3.15 AMD64, regressioni CRUD mirate, CRUD HTTP locale e distribuito reali, coerenza delle dipendenze, Bicep, anteprima azd e distribuzione completa su Azure superati |
| [Microservizi](../../../examples/container-app/microservices) | Gateway e API di prodotto in sola lettura | Immagini Node 26/e Python 3.15, regressioni mirate, HTTP reale/con recupero dagli errori, anteprime Bicep e Azure/distribuzioni, acquisizione effettiva delle richieste del server e tre operazioni correlate tra servizi superate |
| [Database](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 26 regressioni del container, ODBC nativo 18, Gunicorn non root, schema/Bicep, anteprima Azure e distribuzione in West US 3 superati. Due esecuzioni del bootstrap, verifica tramite nuove connessioni di cinque prodotti persistenti e dell'identità SQL corretta, e letture HTTP effettive tramite identità gestita superate |
| [Chat](../../../examples/azure-openai-chat) | CLI locale, progetto Foundry senza password/modello | Sei regressioni, coerenza delle dipendenze, Bicep, convalida del template Azure e anteprima azd 1.40.2 superate/pacchetto/provisioning, inferenza live e cronologia delle conversazioni superati |
| [Retail](../../../examples/retail-multiagent-arm-template) | Infrastruttura e segnaposto hello-world | Distribuzione standard/in singola regione in West US 3 e controlli HTTP di entrambi i segnaposto superati. Verifica successiva: 11 regressioni sulla privacy delle risposte del modello/di risposta/e inferenza reale degli embedding/dell'inventario superate; il provisioning completo multiregione resta bloccato, come descritto di seguito |

Il modello predefinito della chat `gpt-6.1-sol` (`2026-09-29`) e il modello predefinito dell'inventario retail
`gpt-5.4-mini` (`2026-03-17`) erano elencati nel catalogo `GenerallyAvailable` di East US 2. Gli embedding retail usano la
versione `text-embedding-3-small` , non il modello di embedding Ada `1`obsoleto
. Questa è un'osservazione datata, non una garanzia di disponibilità in ogni regione o sottoscrizione. Verificare ogni regione separatamente ed escludere le versioni
deprecate
e/ritirate prima del provisioning.

Il nuovo account Foundry dedicato/e il progetto/del modello sono stati sottoposti correttamente a provisioning. L'inferenza v1 effettiva
senza password ha restituito la parola richiesta con 31 token segnalati; una seconda richiesta ha usato correttamente il contesto della conversazione precedente. L'account riporta
l'informazione
`disableLocalAuth: true`. Nessuna chiave API è stata recuperata o salvata.

Il test retail dimostra perché la convalida ARM riuscita e la quota del modello non sono
garanzie di capacità: Azure Search in East US 2 ha restituito `InsufficientResourcesAvailable`.
L'operazione non riuscita è stata esaminata. Con l'approvazione esplicita dell'utente, è stato quindi sottoposto a provisioning un test separato standard
in singola regione in West US 3/con esito positivo. Sono stati controllati gli endpoint segnaposto di entrambi i test e la risorsa Search del nuovo tentativo completo
ha segnalato il provisioning riuscito del livello standard. Quei test iniziali non hanno
convalidato il provisioning multiregione, l'inferenza degli embedding dell'inventario
né un'applicazione agent/funzionante. Il controllo successivo aggiunge chiamate effettive all'inventario e agli embedding
ma non dichiara che l'applicazione agent sia funzionante.
L'intero controllo dei modelli predefiniti ha inoltre rilevato difetti reali di configurazione: il modello corrente dell'inventario non era disponibile in West US 2 e lo SKU regionale selezionato per gli embedding

non era disponibile in France Central. I valori predefiniti ora usano West US 3 per l'inventario e
per gli embedding. I controlli su versione, SKU e quota aggregata dei modelli
predefiniti
`GlobalStandard` sono superati in tutte e tre le regioni configurate. L'elaborazione globale non/implica la residenza dei dati nella regione dell'account./L'aggiornamento della telemetria modifica il comportamento, non è solo un aggiornamento delle dipendenze: gli SDK devono avviarsi
prima dell'importazione dei framework web. Anche il grafo transitivo OpenTelemetry di Node
richiedeva le sostituzioni documentate e compatibili dell'API exporter; mescolare alla cieca

generazioni di provider produceva tracing inattivo. Ora le regressioni reali degli span SDK coprono
questo caso e le immagini Azure ricostruite hanno generato gli span server di entrambi i servizi con ID operazione condivisi. Il semplice esempio Flask continua a scrivere solo su stdout; una risorsa Insights
non strumenta automaticamente tale applicazione./Il test SQL sul cloud ha rilevato due difetti che le letture simulate non avevano rivelato. L'utente del database deve essere associato all'
ID client
dell'identità gestita e la connessione
ODBC deve gestire una singola transazione con un commit esplicito. Una transazione annidata
registrava in precedenza un esito positivo senza rendere persistenti lo schema,

le righe iniziali o l'utente. Le regressioni con stato ora coprono commit e rollback.
L'immagine ricostruita ha completato due volte il bootstrap; una nuova connessione amministrativa **ha quindi verificato esattamente cinque righe persistenti e l'utente SQL con l'ID client. L'identità gestita dell'app distribuita ha restituito la risposta di stato prevista, cinque**, prodotti con campi JSON e prezzi esatti, i dettagli del prodotto corrispondente e un
404 corretto per il prodotto mancante. L'autenticazione SQL solo Entra è abilitata e
`BEGIN TRANSACTION` l'autenticazione dell'amministratore del registro è disabilitata.
La prima regione SQL ha restituito
un errore; un tentativo in West US 3, approvato esplicitamente,
è riuscito. L'indirizzo del proxy HTTPS dell'host di convalida era inoltre
diverso dall'indirizzo della connessione SQL. Per il bootstrap è stato autorizzato solo l'indirizzo client esatto rilevato da SQL; non sono stati pubblicati token, indirizzi o errori di connessione grezzi.
Le risorse Foundry dedicate sono mantenute su richiesta dell'utente e possono
continuare a generare costi. La pulizia degli altri sei gruppi di risorse di test è stata
autorizzata e avviata. È ora confermata l'assenza di tutti e sei i gruppi temporanei originali, incluso il gruppo dei microservizi precedentemente in attesa. Le risorse retail successive erano state inizialmente mantenute per la revisione; la loro pulizia, approvata separatamente,

è ora completata e l'assenza del gruppo è stata verificata. È confermata anche l'assenza del gruppo di fallback inutilizzato. Le risorse Foundry dedicate alla chat `ProvisioningDisabled`sono mantenute. Non sono stati interessati gruppi di risorse non correlati.
Copertura successiva e piani di distribuzione sicuri
La verifica successiva usa testo di test generato e codice sorgente pubblico pulito, non dati
privati dell'applicazione. Le prove pubbliche includono versioni dei pacchetti, ID di commit pubblici,
controlli ed esiti; escludono credenziali, endpoint privati, identificatori di account e

risorse, dump grezzi dell'ambiente, testo dei modelli e valori dei vettori.
Le build e i test locali sono separati dalla distribuzione sul cloud. I cinque piani di
distribuzione esterni seguenti
non sono stati eseguiti né approvati per il provisioning
e ciascuno
richiede nuovi controlli di disponibilità del servizio, quota, autorizzazioni e privacy.
Chiamate effettive all'inventario retail e agli embedding
Un tentativo multiregione isolato ha creato una distribuzione dell'inventario in West US 3

## e una distribuzione degli embedding in France Central. Il modello dell'inventario ha risposto correttamente a

una domanda inventata sullo SKU di un prodotto con una risposta completata
e un utilizzo positivo di token. Il modello di embedding ha restituito due vettori indicizzati in modo univoco, finiti e non nulli
con
1.536 dimensioni

e un utilizzo positivo. Entrambe le chiamate hanno usato token Entra di breve durata in memoria del processo; non è stata recuperata alcuna chiave API.
Lo scaffold standard in East US 2 ha continuato a incontrare un errore di capacità di Search dopo **la convalida ARM riuscita e un'anteprima di sola creazione. Il fallback in West US 3, approvato esplicitamente, è stato poi bloccato da una restrizione di provisioning lato servizio;**; non ha creato alcun gruppo di fallback. I successivi tentativi di provisioning sono stati interrotti. Azure
Support deve risolvere tale restrizione; cambiare identità, regioni o API

### non è una soluzione alternativa.

Su richiesta dell'utente, entrambe le orchestrazioni ARM originali sono state annullate e
l'annullamento è stato confermato
. Le risorse completate nella verifica successiva sono state inizialmente mantenute/per la revisione. In seguito l'utente ha approvato l'eliminazione del solo gruppo di convalida retail rimanente e ha chiesto esplicitamente di mantenere il gruppo Foundry dedicato alla chat.
L'eliminazione del gruppo retail è stata completata e un successivo controllo esplicito ne conferma
l'assenza. Il gruppo Foundry mantenuto è ancora presente; è stata inoltre verificata l'assenza di tutti e sei i gruppi temporanei originali **e del gruppo di fallback inutilizzato.**, Il controllo finale era di sola lettura: non è stata ripetuta alcuna eliminazione, non sono stati eliminati elementi con soft delete
e non è stato tentato alcun provisioning aggiuntivo. Le risorse Foundry mantenute

possono continuare a generare costi; i dati di fatturazione delle risorse eliminate possono aggiornarsi in ritardo.
La creazione di un nuovo account primario del
grader e uno scaffold multiregione completo
non sono certificati
La distribuzione Foundry della chat mantenuta non è stata interessata.
Il

controllo di fumo sintetico riutilizzabile
richiede tutte e quattro le distribuzioni e fallisce se ne manca una. I controlli della risposta, `Canceled`della forma degli embedding, della destinazione HTTPS, del rifiuto dei reindirizzamenti e della redazione degli errori
sono coperti dalla suite di test retail. Una risposta HTTP positiva senza il testo previsto completo, un utilizzo positivo o la forma richiesta del vettore non è un esito positivo.
Build completa dell'immagine del dev container
L'immagine completa delle feature viene compilata correttamente su
Python 3.15 Bookworm
Il tentativo con
Trixie ha evidenziato due difetti di configurazione: la feature Docker richiedeva la selezione di
Docker CE
e il pacchetto Azure CLI della distribuzione aveva importazioni

non funzionanti. Bookworm installa Azure CLI di Microsoft/nel proprio ambiente Python; la CLI e l'applicazione non devono usare
**la stessa versione dell'interprete. È stata inoltre modificata l'installazione facoltativa dei pacchetti Node**. per evitare un percorso npm non necessario e non funzionante verso il registro.

L'immagine completata [è stata verificata.](../../../examples/retail-multiagent-arm-template/verify_inference.py)
Riporta Python dell'applicazione
Azure CLI
e il Python
incluso nel pacchetto

### La versione patch di Python dell'immagine del dev container è diversa da quella delle

immagini dell'applicazione 3.15.3 testate separatamente; un tag con la stessa versione minor **non implica una versione patch identica.**. Il comando predefinito
post-create continua a fallire a causa dell'handshake TLS con l'host dei file PyPI pubblici su questa rete di convalida.
Con un mirror pubblico selezionato esplicitamente e con certificati verificati, la compilazione post-create e quella rigorosa del workshop (`moby: false`)riescono. In quell'esecuzione passano anche
l'help di `monitor` MySQL `rdbms` e la compilazione effettiva di Bicep. Il mirror è facoltativo e non è integrato nella configurazione predefinita; consultare
la guida
del dev container
. Non è stata disabilitata la verifica dei certificati.

Le build hanno usato un checkout pubblico esportato senza Git
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
, stato cloud, profili utente, **3.15.2**, agent SSH, autenticazione al registro, file di ambiente privati o socket Docker dell'host montato. Non è stato eseguito alcun container privilegiato. Sono coperti l'installazione della feature Docker **2.94.1**, e gli strumenti client; il comportamento del daemon Docker-in-Docker privilegiato e
l'avvio interattivo di **3.14.10**. VS Code
Codespaces
non sono

certificati da questi controlli. **Pin delle sorgenti esterne e ambito della convalida
La verifica esterna successiva usa questi commit pubblici esatti, non un branch soggetto a modifiche.**. x
x
x `az monitor --help`x
x
x [x](../docs/chapter-01-foundation/dev-containers.md).
x

x/x
x
x
x
x/x **x** x

### x

x
Il denominatore è **20 unità applicative distribuibili**: dichiarate separatamente
i servizi si contano separatamente, mentre un'immagine combinata per API/e frontend si conta una sola volta.
La compilazione del codice sorgente, la creazione di immagini container, i test HTTP locali e la
distribuzione in Azure sono livelli di evidenza distinti; nessuno sostituisce quello successivo.

| Repository esterno | Archiviato | Unità | Commit pubblico fissato |
|---|---|---:|---|
| todo-nodejs-mongo | Sì | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | Sì | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | Sì | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | Sì | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | No | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | No | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | No | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | No | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | Sì | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | No | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

I sorgenti archiviati restano riferimenti storici, indipendentemente dal fatto che una compilazione
vada a buon fine. I cinque piani seguenti si applicano solo ai riferimenti mantenuti e non
autorizzano l'esecuzione nel cloud né modifiche al codice upstream.

**Completati undici dei 20 controlli a livello di unità:** quattro immagini container, due API C# API
compilazioni Release e compilazioni di cinque moduli Java/test (sette test superati).
Solo l'immagine Go ha usato il percorso predefinito dei pacchetti; le altre tre immagini riuscite
hanno usato un mirror pubblico esplicito di Python. Entrambe le API C# hanno richiesto l'endpoint
NuGet v2 ufficiale alternativo. Non si tratta di undici verifiche complete dell'applicazione
o di distribuzioni Azure superate. Il risultato di Search riguarda la sua immagine backend, non
il packaging del frontend o gli hook di distribuzione.

Le altre **nove unità non sono state completate**. I download Python predefiniti non sono riusciti a causa di errori TLS del
certificato dell'host dei file pubblici; npm ha continuato a produrre errori interni di installazione o errori TLS
con la verifica del certificato abilitata e TLS 1.2 selezionato. Un codice di uscita npm pari a
zero non è stato accettato come esito positivo quando mancavano strumenti di compilazione necessari.
Anche l'API todo Python archiviata presenta un difetto indipendente nelle dipendenze di test:
le requirements dichiarate non includono `httpx`, quindi la raccolta dei test è fallita prima di qualsiasi
test o operazione sul database.

### Evidenze di compilazione esterna a livello di unità

I percorsi del codice sorgente riportati sotto sono relativi ai repository pubblici fissati. I comandi
per i linguaggi sono stati eseguiti in container Linux temporanei, nelle directory indicate;
i comandi Java sono stati eseguiti dalla radice del repository. Le righe delle immagini si riferiscono a
`docker build -f Dockerfile .` dal contesto pubblico indicato, usando una configurazione client Docker con autenticazione
vuota e senza montare il socket in un container. Il codice applicativo upstream non è stato modificato. Le copie dei Dockerfile Python hanno usato
solo una modifica al trasporto dei pacchetti.
Le versioni base
dell'SDK/e del runtime dichiarate dalle fonti esterne/sono state verificate, non
aggiornate né certificate rispetto alla baseline di rilascio locale attuale del corso.

| Unità | Percorso sorgente | Comando ed esito |
|---|---|---|
| Web todo Node | `src/web` | `npm ci --include=dev`: uscita 0 con errore interno del gestore di uscita di npm; `npm run build`: uscita 127, mancante `tsc` |
| API todo Node | `src/api` | Stesso esito dell'installazione; `npm run build`: uscita 127, prebuild mancante `eslint` |
| API C# SQL | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` e `dotnet build Todo.Api.csproj -c Release --no-restore`: entrambe uscita 0, due avvisi di nullable |
| Web C# SQL | `src/web` | `npm ci --include=dev`: uscita 0 con errore interno; `npm run build`: uscita 127, mancante `tsc` |
| API Function C# Stesso ripristino con configurazione esplicita: uscita 0; | `src/api` | : uscita 0, incluso il ripristino generato di WorkerExtensions `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: uscita 0, incluso il ripristino generato di WorkerExtensions |
| Web Function C# SQL | `src/web` | `npm ci --include=dev`: uscita 0 con errore interno; `npm run build`: uscita 127, mancante `tsc` |
| API todo Python | `src/api` | Compilazione Docker predefinita: errore TLS PyPI. La compilazione con mirror `pip install -r requirements.txt -r requirements-test.txt`: uscita 0; `pytest -s -q tests`: uscita 4 durante l'importazione, mancante `httpx`. Nessuna compilazione dell'immagine con mirror completata |
| Web todo Python | `src/web` | `npm ci --include=dev`: uscita 0 con errore interno; `npm run build`: uscita 127, mancante `tsc` |
| Node Store | `node-service` | Compilazione Dockerfile: uscita 1 in `npm install`; nessuna immagine |
| Python Store | `python-service` | Compilazione della copia del Dockerfile con mirror: uscita 0 |
| Go Store | `go-service` | Compilazione Dockerfile predefinita: uscita 0; il test locale isolato dalla rete `GET /inventory?id=smoke` ha restituito la risposta standard prevista |
| Immagine combinata AI Chat | `src` | Compilazione della copia del Dockerfile con mirror: uscita 1 nella configurazione APT di NodeSource/dopo le dipendenze Python. L'avvio separato di pnpm è fallito per TLS rigoroso; la compilazione del frontend non è stata raggiunta |
| Immagine combinata AI Agents | `src` | Stessi errori nella fase di compilazione dell'immagine e nell'avvio di pnpm; la compilazione del frontend non è stata raggiunta |
| Immagine backend Search | `app/backend` | Compilazione della copia del Dockerfile con mirror: uscita 0; frontend, test, hook e test cloud non eseguiti |
| Immagine API Contoso Chat | `src/api` | Compilazione della copia del Dockerfile con mirror: uscita 0; nessuna valutazione/dell'inferenza |
| Gateway API Java | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: uscita 0, quattro test |
| Clienti Java | `src/spring-petclinic-customers-service` | Stesso comando Maven con `-pl spring-petclinic-customers-service`: uscita 0, un test |
| Veterinari Java | `src/spring-petclinic-vets-service` | Stesso comando Maven con `-pl spring-petclinic-vets-service`: uscita 0, un test |
| Visite Java | `src/spring-petclinic-visits-service` | Stesso comando Maven con `-pl spring-petclinic-visits-service`: uscita 0, un test |
| Agente di chat Java | `src/spring-petclinic-chat-agent` | Stesso comando Maven con `-pl spring-petclinic-chat-agent`: uscita 0; nessun test riportato né modello invocato |

I cinque frontend todo/e le API che non hanno superato la compilazione npm hanno usato
`npm ci --include=dev` con `NODE_OPTIONS=--tls-max-v1.2` SSL rigoroso ancora
abilitato. Il tentativo condiviso `npm install -g pnpm@10.6.0` per le due guide rapide AI
è terminato con codice 1 a causa di un avviso di handshake TLS. I controlli di sintassi e le installazioni delle dipendenze completate non sono considerati compilazioni applicative riuscite.
Le installazioni delle dipendenze completate non sono considerate compilazioni applicative riuscite.

La fonte Python alternativa è stata
`https://pypi.tuna.tsinghua.edu.cn/simple`, selezionata esplicitamente con
`--index-url` in ambienti di compilazione puliti, mai come impostazione permanente dell'host.
La verifica dei certificati è rimasta abilitata. Un mirror pubblico è una scelta distinta
relativa alla fiducia nella fornitura dei pacchetti, non un modo per inviare dipendenze private o
dati applicativi; per il proprio lavoro, usare una fonte approvata dall'organizzazione.

Entrambe le compilazioni C# hanno usato container .NET 8 SDK e un `/workspace/NuGet.Config`
temporaneo il cui elenco di fonti dei pacchetti conteneva solo `https://www.nuget.org/api/v2/`.
La compilazione Function ha inoltre passato esplicitamente quella fonte per il ripristino generato di
WorkerExtensions. Queste impostazioni temporanee non sono state inserite nel repository upstream.
La compilazione riuscita di sorgenti archiviati non costituisce un'approvazione del supporto in fase di esecuzione.

Non sono stati eseguiti hook AZD esterni, distribuzioni cloud, chiamate a modelli, modifiche a database condivisi
né test di runtime con privilegi. La compilazione Java/e i test non certificano le sue
immagini container o i servizi. Il test HTTP Go è l'unico test esterno di runtime di un servizio
qui; gli altri controlli riusciti sono solo compilazioni/e test.

### Piano di distribuzione esterna: API Store su Container Apps

Usare un nuovo gruppo dedicato in una regione approvata separatamente. La baseline richiede
un registro privato, un ambiente Container Apps, tre servizi, Log Analytics,
Application Insights, Cosmos DB, un database ordini/container e lo stato Dapr.
Il container Cosmos ha un limite massimo di scalabilità automatica di 4.000 RU/s. Disabilitare API
Management per il primo test, anziché accettarne il valore predefinito Bicep.

Prima del provisioning, risolvere i parametri relativi al nome utente del registro upstream/e alla password
e al componente di stato basato su chiave Cosmos. Preferire il pull dal registro con identità gestita con ambito limitato e l'accesso allo stato Dapr supportato tramite Entra. Non scrivere le credenziali in un
file di parametri né modificare silenziosamente il template esterno dichiarandolo poi convalidato.
Questo piano richiede una configurazione senza password, sottoposta a revisione separata, prima dell'approvazione.
Quindi compilare
e inviare le tre immagini, convalidare il template e l'anteprima revisionati,/distribuire e testare
, nonché eseguire scritture di ordini sintetici `/`, `/inventory?id=smoke`approvate esplicitamente
e letture. Mantenere tutte le risorse fino alla revisione dell'utente; eliminare solo il gruppo/dedicato esatto dopo un'approvazione separata della pulizia.
Piano di distribuzione esterna: guida rapida AI Chat

### Usare un nuovo gruppo e un progetto AI, non il progetto del corso mantenuto. La baseline

upstream include un account AI
e un progetto AI, una distribuzione di chat, Storage, un registro,/monitoraggio, un ambiente Container Apps
e un'app, identità del carico di lavoro e assegnazioni di ruoli./Search è facoltativo e disattivato per impostazione predefinita. Verificare la versione del modello upstream
e la/capacità/rispetto al catalogo regionale attuale, anziché presumere che i valori predefiniti siano ancora
appropriati.
Esaminare gli script di convalida dell'ambiente e

gli `preup` script `postdeploy` prima di eseguirli
`azd up`. Confermare la regione, la quota del modello, le autorizzazioni per l'assegnazione dei ruoli e
l'accesso senza chiave del carico di lavoro; mantenere disattivata la registrazione dei contenuti GenAI. Dopo la convalida del template,
l'anteprima/e l'approvazione esplicita della distribuzione, testare la radice dell'interfaccia utente e una
richiesta `/chat` sintetica con output completato. Mantenere le nuove risorse fino alla
revisione; la pulizia richiede l'approvazione del gruppo esatto, inclusi gli effetti dell'eliminazione temporanea.

### Piano di distribuzione esterna: guida rapida AI Agents

Usare un altro nuovo gruppo e/progetto in una regione consentita dal Bicep fissato
(`eastus`, `eastus2`, `swedencentral`, `westus`, oppure `westus3`), nel rispetto dell'attuale disponibilità dei
modelli/per gli agenti. La baseline include un account AI/e un progetto, un modello,
Storage, un registro, monitoraggio, un ambiente Container Apps/e un'app, identità del carico di lavoro
e assegnazioni di ruoli. Search e gli embedding facoltativi sono disattivati per impostazione predefinita.
Le impostazioni del modello nel file di parametri e nel fallback Bicep differiscono; risolvere esplicitamente la discrepanza.

Esaminare tutti gli hook AZD, disattivare il tracciamento del contenuto dei messaggi, convalidare il
modello/e la versione,/lo SKU,/la capacità e preparare un'anteprima di sola creazione prima dell'approvazione.
Quindi effettuare il provisioning/e distribuire con il flusso `azd up` revisionato, testare `/`, ed esercitare
l'endpoint `/agent` dell'esempio con input sintetici. La valutazione degli agenti o i flussi di lavoro
red-team sono operazioni distinte e a pagamento, non controlli automatici di test
rapido. Mantenere le risorse e gli eventuali dati di test sintetici fino alla revisione; la pulizia
richiede un'autorizzazione separata per il gruppo esatto.

### Piano di distribuzione esterna: demo Search + OpenAI

Per prima cosa scegliere la destinazione di hosting: Bicep, nella versione fissata, usa per impostazione predefinita App Service con un piano
B1, nonostante nel README si parli di Container Apps. Il piano iniziale prevede un nuovo piano
B1,/una Web App, Search Basic, distribuzioni di chat e/embedding OpenAI, Storage e
monitoraggio. Lasciare disattivati Speech facoltativo, cronologia Cosmos, valutazione e acquisizione cloud.
Selezionare esplicitamente nomi e versioni dei modelli attuali, nomi delle distribuzioni, SKU e
capacità; le sostituzioni dell'ambiente non sono valori predefiniti di distribuzione convalidati.

Esaminare gli hook AZD e il comportamento di indicizzazione, usare solo documenti generati e confermare i
ruoli Entra per l'accesso dell'app a Search,/OpenAI e/Storage. Dopo le verifiche regionali,
la convalida,/l'anteprima e l'approvazione della distribuzione, eseguire il flusso `azd up`revisionato, verificare
`/`e controllare una risposta sintetica `/chat` con le citazioni attese. Non inserire mai
documenti privati nella directory dei dati iniziali. Search può comportare costi anche
dopo un'interruzione della distribuzione. Mantenere il gruppo dedicato per la revisione e
richiedere in seguito l'approvazione della pulizia con ambito esatto.

### Piano di distribuzione esterna: Java su Container Apps

Usare un nuovo gruppo dedicato in una regione consentita da upstream. La baseline prevede un
registro, identità, subnet VNet,/un ambiente Container Apps, tre componenti Java gestiti,
cinque servizi applicativi, un database MySQL Flexible Server,/monitoraggio e
OpenAI. I valori predefiniti del database sono Burstable B1ms, 20 GB, backup di sette giorni e nessuna HA.
Esaminare il valore predefinito legacy per l'embedding e le immagini datate rispetto al ciclo di vita attuale
e al supporto delle immagini prima di scegliere una configurazione di distribuzione.

Risolvere prima una seconda discrepanza: i parametri selezionano immagini MCR precompilate e datate, mentre
descrive compilazioni dai sorgenti e il suo workflow personalizzato `azure.yaml` esegue soltanto il provisioning. `up` Scegliere esplicitamente tra immagini precompilate e immagini compilate dai sorgenti; nessuno dei due
percorsi è certificato da una compilazione Maven. Risolvere anche la procedura iniziale per la password
dell'amministratore e la regola firewall del database, troppo ampia, per i servizi Azure
prima dell'approvazione.
Preferire l'accesso di bootstrap al database senza password/ove supportato; nessun file di password
né riga di comando contenente segreti è autorizzato da questo piano. Dopo tali
decisioni, esaminare gli hook, convalidare l'anteprima/e distribuire il percorso dell'immagine selezionato, quindi
testare il gateway e gli endpoint Petclinic di sola lettura. Una chiamata sintetica a un agente di chat è
una verifica separata del modello. Conservare tutto per la revisione; la pulizia successiva deve essere
limitata al gruppo specificamente autorizzato, senza riutilizzare risorse esterne.

## Limiti della documentazione e della copertura

La suite unitaria esistente per il controllo dei link passa e la compilazione rigorosa di MkDocs per il workshop
passa dopo aver ripristinato `requirements-dev.txt` in un ambiente isolato.
La verifica finale offline in inglese segnala **67 file, 725 link locali, zero errori**;
i suoi 272 URL esterni sono censiti, non visitati.

I capitoli in inglese contengono frammenti parziali di Bicep/YAML/e integrazione Python, oltre a comandi manuali
e modelli esterni mantenuti in modo indipendente. Non sono **tutti
applicazioni autonome eseguibili**. Non eseguire ogni blocco delimitato come uno script
né descrivere progetti esterni come verificati da questi test locali. Le revisioni datate di
novembre già esistenti sono prove storiche, non test di dicembre eseguiti di recente.

L'inventario iniziale delle sezioni delimitate dell'audit, relativo al README principale, ai capitoli in inglese, alle
risorse e al workshop, ha rilevato **42 blocchi Python**, tutti analizzabili con Python 3.13 tramite
`ast.parse`. Questo verifica
solo la sintassi, non le importazioni, la compatibilità dei servizi, l'eventuale assenza del codice applicativo circostante,
delle credenziali o del comportamento in fase di esecuzione. Lo stesso inventario comprende 105 frammenti Bicep,
59 blocchi YAML e 474 blocchi Bash semplici; non sono stati eseguiti in massa.
Gli script Bash di configurazione/e retail, oltre allo script di configurazione PowerShell, superano i controlli sintattici.
L'audit iniziale non ha compilato l'immagine del dev-container/né le relative funzionalità end-to-end;
i risultati successivi distinguono la compilazione dell'immagine dal funzionamento degli strumenti e dall'esecuzione
post-creazione.

I file generati `translations/` e `translated_images/` non vengono modificati.
In questo verbale di convalida non devono comparire credenziali attive, dump dell'ambiente, identificativi di account o stringhe
di connessione.

Tutti e dieci i repository esterni collegati dall'indice degli esempi sono raggiungibili. Cinque sono
archiviati: i quattro `todo-*` link `contoso-chat`. Ora sono esplicitamente indicati come
riferimenti storici; la guida rapida principale usa l'API Flask locale mantenuta.
Le prove di compilazione con versioni bloccate riportate sopra non dimostrano che le cinque applicazioni esterne mantenute
vengano distribuite o funzionino end-to-end.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->