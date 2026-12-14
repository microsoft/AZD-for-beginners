# Flask e Azure SQL su App Service

**Livello:** Intermedio · **Tempo:** 30–60 minuti dopo i prerequisiti

Distribuisci un'API Flask di sola lettura con Azure Developer CLI (`azd`). Questo esempio usa
token Microsoft Entra anziché password SQL. Un'identità gestita è un'identità Azure
assegnata alla tua applicazione; Azure ne fornisce le credenziali.

Lo **stesso Dockerfile funziona localmente e in Linux App Service**. A differenza di una distribuzione del codice sorgente in formato/ZIP
deployment, qui viene installato il vero driver di sistema Microsoft SQL ODBC, oltre ai
pacchetti Python. Non sono necessarie password, chiavi API o credenziali di amministratore del registro
richieste.

## Cosa imparerai

Effettuerai il provisioning dell'infrastruttura, inizializzerai il database come
amministratore della distribuzione, quindi eseguirai l'API con un'identità separata di sola lettura.

Inoltre distinguerai un prodotto mancante (404) da un'interruzione del database (503 sull'
endpoint di readiness), ed eseguirai test locali senza un abbonamento Azure.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Risorse: gruppo di risorse dedicato, piano App Service Linux B1, app Web containerizzata,
Registro Azure Container Registry di livello Basic, identità gestita assegnata dall'utente, SQL
server con autenticazione esclusivamente tramite Entra, database SQL Basic da 2 GB, Application Insights e Log Analytics.

## Prerequisiti

Per il deployment, installa gli strumenti seguenti. Docker deve essere in esecuzione con container Linux.
Python sull'host esegue solo gli hook di deployment della libreria standard; non ha bisogno di
Flask, pyodbc o di un driver ODBC installato localmente.

Usa lo **stesso account Azure, tenant e sottoscrizione** per `az` e `azd`.
Il modello predefinito presuppone un utente umano per la distribuzione, non un'entità servizio CI.

• **Azure Developer CLI:** Stabile `azd` **1.40.1 o versioni successive**, con supporto per la distribuzione di container in App Service.
• **Azure CLI:** Accedi con un'identità che possa diventare l'amministratore SQL di Entra.
• **Docker:** Crea ed esegui container Linux `amd64` anche su macchine di sviluppo ARM.
• **Python:** Python 3.10+ nell'host per gli hook; l'immagine dell'applicazione usa **3.15.3**, la versione stabile più recente verificata il 2026-12-10.
• **PowerShell 7:** Necessario per gli hook azd di Windows. Gli hook POSIX usano `sh` e `python3`.
• **Autorizzazioni di Azure:** Creazione delle risorse, oltre a `Microsoft.Authorization/roleAssignments/write`, ad esempio Contributor e Role Based Access Control Administrator nell'ambito della distribuzione. Il provisioning assegna AcrPull con ambito ACR all'app e AcrPush a chi esegue la distribuzione.
• **Rete:** Verifica l'indirizzo IPv4 pubblico in uscita della tua macchina. Una VPN o un proxy aziendale potrebbe modificare l'indirizzo rilevato da SQL.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Le dipendenze Python sono bloccate a versioni stabili verificate il 2026-12-10:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 e
microsoft-opentelemetry 1.6.0. L'immagine usa Debian 13 (Trixie), supportata da
Microsoft ODBC Driver 18 e installa quello attuale `msodbcsql18` come pacchetto dal
repository Debian 13 di Microsoft. La compilazione accetta l'EULA di quel driver.
La compilazione Docker usa per impostazione predefinita l'indice PyPI pubblico; `PYTHON_PACKAGE_INDEX` è un
argomento di compilazione opzionale per il mirror HTTPS attendibile di un'organizzazione.
Non inserire mai le credenziali del mirror negli argomenti di compilazione.

## Distribuire e inizializzare

I comandi seguenti utilizzano PowerShell dalla radice del repository. Fornisci privatamente il tuo
indirizzo IPv4 pubblico; non incollare informazioni dell’account o token in
Git, issue o log. `azd` memorizza i valori dell’ambiente nella directory ignorata `.azure`
directory.

Il provisioning modifica le risorse di Azure e crea le assegnazioni di ruolo documentate.
Esamina il modello e le implicazioni sui costi prima di eseguirlo.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Scegli una regione supportata quando richiesto. `AZURE_PRINCIPAL_ID`, fornita da azd,
diventa l'amministratore SQL Entra. L'autenticazione SQL tramite password è disabilitata.
Il provisioning lascia un riferimento a un'immagine del contenitore in sospeso; il sito inizia a servire
l'applicazione solo dopo `azd deploy` crea, esegue il push e seleziona la propria immagine.

Il `postprovision` hook:

1. Crea una copia locale dell’immagine dell’applicazione con un tag univoco.
2. Ottiene un token di accesso con ambito SQL dalla sessione di Azure CLI, usando la
   sottoscrizione sottoposta a provisioning.
3. Passa quel token a un container di breve durata su **stdin**, non come argomenti del comando,
   un file di ambiente, un livello dell’immagine o gli output della distribuzione.
4. Crea `dbo.products` e inserisce cinque righe solo se la tabella è vuota.
5. Crea un utente del database contenuto per l’identità gestita dell’app e concede
   **SELECT su `dbo.products` soltanto**. La creazione esplicita basata su SID evita di richiedere
   autorizzazioni di lettura della directory per l’identità del server SQL. Per `TYPE = E`
   le identità gestite, questo SID codifica l’ **ID client**, e non il suo
   ID oggetto/ID principale. L’hook legge `WEB_IDENTITY_CLIENT_ID`; l’app seleziona
   la stessa identità tramite `AZURE_CLIENT_ID`. Gli ID principali restano corretti per
   le assegnazioni di ruoli di Azure, ma non devono essere usati per questo SID SQL.
6. Esegue il commit in modo atomico oppure esegue il rollback in caso di errore, quindi rimuove il container e l’immagine
   con tag univoco. Un lock applicativo transazionale serializza le esecuzioni di bootstrap.
   La gestione della transazione resta a carico di ODBC (`autocommit=False` e
   `commit()`/`rollback()`); non viene aggiunta alcuna istruzione SQL esplicita `BEGIN TRANSACTION` in aggiunta.
   Il successo viene registrato solo dopo il completamento del commit e della chiusura della connessione.

L'app non inizializza mai lo schema né inserisce dati all'avvio e non dispone di/permessi DDL di scrittura
. Gunicorn si limita a servire le richieste. Il bootstrap riprova brevemente per verificare la disponibilità di SQL
. Se non ci riesce, controlla la tua identità CLI, l'amministratore SQL Entra e l'indirizzo del
firewall, quindi riprova:

```powershell
azd hooks run postprovision
azd deploy
```

Eliminazione/sostituzione dell'identità dell'applicazione non rimappa silenziosamente un utente SQL esistente
utente SQL: l'inizializzazione non riesce, così un amministratore può esaminare prima quell'utente.
La migrazione da una versione precedente di questo esempio basata su password dovrebbe usare un
**nuovo ambiente azd**; la conversione dell'autenticazione e degli utenti di un server esistente
è una migrazione amministrativa separata.

## Verifica l’API distribuita

Dopo il deployment, chiama gli endpoint riportati di seguito. L’API non ha un’interfaccia nel browser né consente di definire
route. Una tabella vuota è valida; su un database mai modificato dovresti vedere cinque
prodotti.

`/health` verifica che l'app possa interrogare la **tabella effettiva dei prodotti**, e non solo
aprire una connessione. Rileva quindi l'assenza dello schema e dei permessi SELECT
oltre agli errori di connessione.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Previsto: home 200; health 200 con `status: healthy`; cinque prodotti; Laptop al prezzo di
1299.99; un ID inesistente restituisce 404. Un errore del database restituisce health 503 e query 500,
con errori generici che non ripetono i dettagli della connessione/dell'account.

## Validazione locale senza Azure

Questi comandi compilano il runtime effettivo ed eseguono i test unitari della libreria standard.
I test simulano connessioni SQL e credenziali, **non** il routing di Flask o la risposta
serializzata. Non c'è alcun accesso ad Azure, servizio SQL, segreto o destinazione di telemetria che sia
necessario.

La fixture HTTP riportata di seguito è esplicitamente **SQL simulato**: verifica Gunicorn e il
contratto HTTP, non l'autenticazione di Azure SQL né la sintassi SQL. I file di test sono esclusi
dall'immagine dell'applicazione.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

Per un test smoke HTTP locale su un'istanza attiva, scegli un nome univoco per il container e una porta non utilizzata:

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

Attendi un momento che Gunicorn si avvii prima di inviare richieste. Per verificare gli errori,
esegui normalmente l’immagine **senza impostazioni SQL**: `/` rimane 200 e `/health`
restituisce 503. Non esiste intenzionalmente alcuna opzione di runtime che abiliti un database fittizio.

Compilare l'infrastruttura senza eseguire il provisioning:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Sviluppo locale con SQL reale

Usa Python 3.15 installato e Microsoft ODBC Driver 18 per lo sviluppo nativo.
L'app usa la tua identità di Azure CLI quando `AZURE_CLIENT_ID` non è impostata. Azure imposta
quella variabile sull'identità gestita assegnata nel contenitore distribuito.

Accedi come amministratore SQL di Entra preconfigurato, oppure chiedi a un amministratore
di creare un utente sviluppatore separato con le autorizzazioni appropriate per il database. Assicurati
che la regola del firewall per sviluppatori corrisponda al tuo indirizzo IP di uscita attuale.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` è un riferimento, **non viene caricato automaticamente**. L'app crea una
stringa di connessione crittografata a partire da un nome host separato/impostazioni del database e fornisce
un nuovo token di accesso Entra per ogni connessione. Il pooling ODBC è disabilitato, quindi
le connessioni chiuse autenticate tramite token non vengono riutilizzate inaspettatamente.

## Monitoraggio e risoluzione problemi

L'applicazione utilizza la **Microsoft OpenTelemetry Distro**, ora raccomandata da
Microsoft Learn per la nuova strumentazione Python e le migrazioni da OpenCensus.
Si inizializza prima di Flask e seleziona solo il cosiddetto `database_app` logger.
Le impostazioni di Application Insights vengono fornite tramite l'infrastruttura, evitando di archiviare nel repository
stringhe di connessione o di stampare output di distribuzione.

La telemetria automatica delle richieste Flask e i log applicativi denominati vengono abilitati quando
`APPLICATIONINSIGHTS_CONNECTION_STRING` è presente. Questo **non** configura
l’audit SQL, gli span delle dipendenze SQL, gli avvisi o il networking privato. I test locali
mantengono disattivata la telemetria. Non inizializzare le distro Microsoft e Azure Monitor
nello stesso processo né abilitare la strumentazione automatica duplicata di App Service.

Dopo le richieste, controlla i log di Application Insights, tenendo conto del ritardo di acquisizione:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **La distribuzione dell’immagine non riesce:** Controlla la versione di azd, Docker, l’output dell’endpoint ACR e la propagazione dell’assegnazione dei ruoli nel registro. Riprova `azd deploy` dopo la propagazione; non abilitare le password di amministrazione del registro.
• **Errori ODBC:** L’immagine installa Driver 18 e `libgssapi-krb5-2`. Per lo sviluppo nativo è necessario lo stesso driver supportato; installare solo pyodbc non è sufficiente.
• **Inizializzazione non riuscita:** Verifica che l’identità della CLI e la sottoscrizione corrispondano a quelle di azd, controlla `SQL_CLIENT_IP`, quindi esegui di nuovo l’hook. L’hook sopprime intenzionalmente le eccezioni non elaborate del driver/.
  Gli errori riportano solo SQLSTATE e codici di errore SQL numerici, mai il messaggio del
  driver. SQLSTATE `42000` con codice SQL `40615` indica un rifiuto da parte del firewall SQL.
  Un servizio HTTPS che restituisce l’IP e a cui si accede tramite un proxy può riportare un IP pubblico diverso dall’indirizzo in uscita usato dalla
  connessione TDS SQL. Verifica privatamente l’indirizzo di uscita effettivo del client/SQL e consenti solo quell’esatto indirizzo IPv4;
  non ampliare mai il firewall a tutti gli indirizzi dei client per risolvere il problema.
  I log di runtime contengono solo SQLSTATE e codici SQL numerici. In caso di errori di accesso,
• **Verifica lo schema, il SID dell’utente contenuto, il privilegio SELECT e il firewall SQL. Non disabilitare mai la verifica TLS per aggirare un errore di connessione.:** Verifica che il SID SQL codifichi l’ID client dell’identità gestita selezionata
  L’inizializzazione rifiuta intenzionalmente un utente esistente con un SID diverso; un
  amministratore deve esaminare e ricreare l’utente di esempio, anziché rimapparlo **silenziosamente**.
  I log di runtime contengono solo SQLSTATE e codici SQL numerici. Per gli errori di accesso,
  verifica che il SID SQL codifichi l’ID client dell’identità gestita selezionata
  L’inizializzazione rifiuta intenzionalmente un utente esistente con un SID diverso; un amministratore deve esaminare e ricreare l’utente di esempio, anziché rimapparlo silenziosamente.
• **Modifiche allo schema:** Aggiorna le migrazioni di inizializzazione amministrativa/e riesegui l’hook. `azd deploy` da solo non può modificare intenzionalmente lo schema.

## Esercizi, costi e pulizia

Prova un ID prodotto inesistente, quindi imposta a zero il prezzo di un prodotto tramite SQL Query
Editor come amministratore. `/products/1` dovrebbe restituire `0.0`, non `null`.
Ripristina il prezzo originale in seguito. Non eseguire prove sui dati di produzione.

B1 App Service, Basic SQL e Basic ACR comportano costi continuativi; Log Analytics
può comportare costi aggiuntivi per l'acquisizione e l'archiviazione. Arrestare l'app Web non interrompe gli addebiti di App Service
per il piano. Consulta il [calcolatore dei prezzi](https://azure.microsoft.com/pricing/calculator/).

**Scorciatoie didattiche:** La rete pubblica per SQL è abilitata. `AllowAzureServices`
consente il traffico proveniente da Azure dalle sottoscrizioni di altri clienti, oltre che da
questa app, sempre soggetto all'autorizzazione Entra. `DeveloperBootstrap` consente al tuo
unico IP fornito e rimane attiva, così che rieseguendo il bootstrap/lo sviluppo locale funzioni.
Rimuovi questa regola quando non è più necessaria oppure elimina l'intero esempio con azd.
In produzione servono inoltre autenticazione API, reti private/con ambito definito, migrazioni formali
revisione dell'osservabilità, test di backup/e di ripristino, e aggiornamenti delle dipendenze.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Esamina la richiesta di eliminazione e rimuovi solo le risorse dedicate dell'esempio.
Rimuovi la tua immagine di test locale con `docker image rm database-app:local`.

## Riferimenti ufficiali

L’implementazione è stata esaminata sulla base di queste fonti il **2026-12-10**.
Distribuzione cloud, autenticazione di Entra/autorizzazioni e acquisizione della telemetria richiedono ancora
una sottoscrizione effettiva per essere verificate; le simulazioni locali non le dimostrano.

• [Release stabili di Python](https://www.python.org/downloads/)
• [Configurazione di Python per Microsoft OpenTelemetry](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Codice sorgente della distribuzione Microsoft OpenTelemetry](https://github.com/microsoft/opentelemetry-distro-python)
• [Container di App Service con azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [Hook di azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [Driver ODBC 18 su Linux](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [Token di accesso Entra per ODBC](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER con SID e TYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Configurazione di Entra per Azure SQL](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Esempi di container](../../../../examples/container-app) · [Pagina iniziale del corso](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->