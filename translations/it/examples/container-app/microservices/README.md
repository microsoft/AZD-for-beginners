# Microservizi a due servizi — Azure Container Apps

**Livello:** Intermedio · **Durata:** 45–60 minuti, inclusa la configurazione

Questo esempio didattico implementa un **gateway API Node.js** e un **servizio prodotti Python
di sola lettura**. Sono inclusi codice sorgente, Dockerfile, Bicep e configurazione azd.
Non è un sistema rinforzato per l'uso in produzione.

## Cosa imparerai

- Distribuire due servizi in modo indipendente.
- Usare un FQDN backend interno tramite HTTPS.
- Verificare le risposte di successo, elemento non trovato e servizio non disponibile.
- Comprendere la telemetria e i confini di scalabilità indipendente.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

Il catalogo dei prodotti contiene cinque prodotti fissi in memoria. Non sono presenti handler **POST,
PUT o DELETE**, database, Service Bus, servizio ordini o/utenti/servizio notifiche,
C#, né codice Go. Sono idee per sviluppi futuri, non funzionalità incluse.
Il gateway non autentica gli utenti; l'ingress interno non sostituisce
l'autorizzazione a livello applicativo.

## Prerequisiti

Completa prima [l'API Flask singola](../../../../../examples/container-app/simple-flask-api) .
Installa una versione stabile corrente di azd (versione convalidata il 2026-12-10: 1.40.1), Azure CLI
e Docker con il demone in esecuzione. Servono una sottoscrizione Azure, autorizzazioni per la creazione di risorse e l'assegnazione di ruoli, oltre a una quota regionale di Container Apps.
Usa la stessa sottoscrizione in entrambi gli strumenti CLI. I comandi seguenti usano Bash.

```bash
azd version
az version
docker info
azd auth login
az login
```

Usa la stessa sottoscrizione in entrambi gli strumenti CLI. I comandi seguenti usano Bash.

## Distribuzione e verifica

Dalla radice del repository:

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

**Esito positivo:** health 200; elenco 200 con **cinque** prodotti; il prodotto 1 è un Laptop
al prezzo di 999.99 con scorte pari a 50; un prodotto sconosciuto restituisce 404.
Le risposte includono le descrizioni; i timestamp variano.

Il provisioning iniziale usa immagini pubbliche hello-world sulla porta 80, così da non tentare
di recuperare immagini inesistenti da un registro vuoto. I moduli Bicep specifici dei servizi
e i file dei parametri le sostituiscono con immagini compilate e porte delle app/con probe durante
`azd deploy`. I parametri principali conservano i nomi delle immagini pubblicate per i provisioning successivi.

Per l'integrazione, gli input principali restano `environmentName`, `location`,
`apiGatewayImage`, e `productServiceImage`. I valori delle immagini sono associati a
`SERVICE_API_GATEWAY_IMAGE_NAME` e `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
I parametri dei servizi usano `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, e `PRODUCT_SERVICE_HOST` gli output. L'endpoint del registro
è `AZURE_CONTAINER_REGISTRY_ENDPOINT`; l'endpoint di verifica pubblico
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` è un URL HTTPS interno.
Non ci sono nuove credenziali fornite dall'utente né parametri di provisioning.

## Servizi e rete

| Servizio | Endpoint esposti | Risorse predefinite |
|---|---|---|
| Gateway | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 repliche |
| Prodotto | GET `/`, `/health`, `/products`, `/products/<id>` | 0,5 vCPU, 1 GiB, 1–10 repliche |

L'ingress del servizio prodotti ha `external: false` e `allowInsecure: false`. Bicep inietta
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` nel gateway. HTTP eseguirebbe un
reindirizzamento; HTTPS corrisponde all'ingress configurato. Un nome DNS breve deve corrispondere al
**nome effettivo della Container App**, non alla chiave logica del servizio `product-service`.
Non tentare di chiamare direttamente l'URL interno dal laptop.

Il gateway ha un timeout di cinque secondi per le chiamate al servizio prodotti. Gli ID prodotto mancanti
propagano una risposta 404; gli errori di trasporto/gli altri errori del backend restituiscono 503. Il gateway
`/health` controlla solo il gateway, non la disponibilità del backend.
Le risposte non espongono gli indirizzi del backend né i dettagli delle eccezioni. Il JSON malformato
restituisce 400, un corpo JSON troppo grande restituisce 413 e le route sconosciute restituiscono JSON 404.

## File e configurazione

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

Scalabilità, CPU/memoria, porte e probe sono impostati in `infra/app/*.bicep`. Modifica questi
file ed esegui `azd up` per applicare l'infrastruttura e ridistribuire. In questo esempio non c'è alcun
`GATEWAY_MAX_REPLICAS` parametro di variabile d'ambiente.

Per modifiche al solo codice:

```bash
azd deploy product-service
azd deploy api-gateway
```

L'immagine Node usa Node 26 LTS; l'immagine Python usa Python 3.15, che soddisfa
il requisito di Microsoft OpenTelemetry 1.6.0. Entrambe vengono eseguite come utenti non root e fanno bind su `Python >=3.10` il requisito. Entrambe vengono eseguite come utenti non root e fanno bind su
`0.0.0.0`. L'ingress/usa la porta 8080 per i probe (gateway) e la porta 8000 (prodotto), rispettivamente.
I pull di immagini private usano identità gestite separate, con ambito limitato al registro, `AcrPull`,
non password di amministratore del registro. L'account amministratore del registro è disabilitato.

Per i test di regressione del codice sorgente, usa localmente Python 3.15 e Node.js 26.12.1 o una versione 26.x successiva:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

Risultato atteso: sei test dei prodotti e otto risultati dei test Node superati. I test del gateway
esercitano un backend di test locale, inclusi timeout, disconnessione, errore 500 del backend,
404, ID non validi, JSON malformato e input troppo grande. Non richiedono credenziali Azure.
I test di regressione con telemetria abilitata esercitano anche gli SDK reali in processi
separati, acquisendo gli span localmente anziché inviarli ad Azure.
Consulta la [guida alle versioni e ai test HTTP](../README.md#versions-and-local-regression-checks)
per le versioni stabili esatte, le fonti ufficiali e gli argomenti facoltativi di compilazione per i mirror dei pacchetti.

## Sviluppo locale con Docker

Esegui dalla directory di questo esempio. Usa una rete definita dall'utente, **non `localhost`
per raggiungere un container dall'altro**:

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

Risultato atteso: cinque prodotti. HTTP viene usato solo per questa rete Docker locale.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## Monitoraggio

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` apre una visualizzazione nel portale; non trasmette i log al terminale.
L'SDK Node deve avviarsi **prima del caricamento di Express e Axios**. Application
Insights 3.17.1 supporta il runtime Node.js 26.15.0 testato (il suo intervallo di versioni del motore Node 26
è `^26.12.1`). Gli override npm mantengono intenzionalmente l'exporter alla versione
`1.0.0-beta.47`, corrispondente alla dipendenza di Azure Monitor 1.21.0, e OpenTelemetry API
alla versione `1.9.1`, nell'intervallo peer dell'SDK 2.x. L'exporter `beta.48` introduce dipendenze dell'SDK 3.x
Consentire entrambe le generazioni di API in questo grafo ha causato errori di registrazione
e un provider tracer no-op. Mantieni questi vincoli di compatibilità finché
un aggiornamento dell'SDK non supera il test di regressione con telemetria abilitata.
L'override della strumentazione HTTP fissa `@opentelemetry/instrumentation-http` alla versione
`0.222.0` per correggere [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
Questa versione oscura dai span delle richieste in ingresso i parametri di query noti come sensibili, ad esempio le credenziali degli URL firmati.
La regressione della telemetria verifica questa
oscurazione, mantenendo i parametri di query non sensibili.

L'SDK Node raccoglie le richieste del gateway/e le dipendenze. Python usa la distro supportata, non OpenCensus ritirato. Prima di creare Flask,
`microsoft-opentelemetry` la distro supportata, non OpenCensus ritirato. Prima di creare Flask,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
configura la strumentazione automatica delle richieste Flask, la strumentazione delle dipendenze supportate
e i log dell'applicazione. Importa `Flask` **dopo** questa chiamata: lo strumentatore
sostituisce `flask.Flask`, quindi un'operazione precedente `from flask import Flask`
mantiene una classe non strumentata anche se il logging e le dipendenze HTTP funzionano.
La distro legge
`APPLICATIONINSIGHTS_CONNECTION_STRING` dall'ambiente, dove Bicep lo inietta come segreto di Container Apps. Nessun exporter di telemetria viene avviato se il valore
è assente, quindi i test locali funzionano offline. La strumentazione Node e Python dovrebbe
propagare il contesto di traccia standard; l'ingestione in Azure e la correlazione tra servizi
richiedono comunque una verifica dopo la distribuzione.
Le tracce SERVER HTTP in ingresso dovrebbero valorizzare

; le tracce HTTP CLIENT in uscita `requests`valorizzano
. I messaggi Python `dependencies`valorizzano `logger.info` e non `traces`,
, anche quando il testo dice «Request». I messaggi del gateway `requests`restano nei log stdout; la telemetria della console non è abilitata. Il campionamento e `console.log`
i ritardi di ingestione fanno sì che queste tabelle non abbiano necessariamente lo stesso numero di righe.
Una variabile di runtime non impostata
genera un ruolo di fallback come `OTEL_SERVICE_NAME` ; questo da solo non significa che il tracciamento delle richieste sia interrotto.
`unknown_service:python3.15`Questa variabile di runtime non viene attualmente iniettata da Bicep né associata a una variabile d'ambiente azd.
In Application Insights Logs, genera richieste e controlla:

Per i messaggi dell'applicazione Python:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Per i messaggi dell'applicazione Python:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

Considera i ritardi di ingestione e il campionamento; non aspettarti un numero esatto di richieste o
una latenza garantita. Non sono configurati avvisi o dashboard personalizzati.

## Esercizi pratici

### Esercizio 1: Modificare il catalogo

**Punto di partenza:** `src/product-service/main.py`.
**Obiettivo:** verificare la distribuzione indipendente dei servizi.
Modifica le scorte di Laptop da 50 a 49 nell'elenco fisso `products` e poi esegui
`azd deploy product-service`, quindi richiedi `${GATEWAY_URL}/api/products/1`.

**Criteri di successo / soluzione:** HTTP 200 con `"stock":49`. Ripristina 50 e ridistribuisci.
**Problema comune:** modificare il gateway invece del servizio proprietario del catalogo.
Questo modifica i dati sorgente, non un database di inventario persistente.

### Esercizio 2: Verificare la configurazione delle repliche

**Punto di partenza:** `infra/app/product-service.bicep`.
**Obiettivo:** osservare una modifica all'infrastruttura senza fare supposizioni sulla scalabilità automatica.
Modifica `minReplicas: 1` in `minReplicas: 2`, esegui `azd up`, quindi:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**Criteri di successo:** il minimo configurato è 2 e il massimo resta 10.
Ripristina il minimo a 1 ed esegui `azd up`.
**Problema comune:** `azd deploy` da solo non applica le modifiche all'infrastruttura condivisa non correlata. Non impostare
a zero come simulazione di errore. `maxReplicas` Questo verifica la configurazione, non un test di carico né un numero di repliche istantaneo garantito.
Questo verifica la configurazione, non un test di carico né un numero di repliche istantaneo garantito.

### Esercizio 3: Testare localmente la gestione dei servizi non disponibili

**Punto di partenza:** entrambi i container Docker locali qui sopra sono in esecuzione.
**Obiettivo:** distinguere un errore del backend da un prodotto mancante.
Arresta solo il container dei prodotti:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**Criteri di successo:** mentre è arrestato, il gateway restituisce 503 con
`"error":"Product service unavailable"`; dopo il riavvio, l'elenco restituisce 200.
Se necessario, riprova dopo una breve attesa per l'avvio.
**Problema comune:** arrestare il gateway verifica un errore diverso (nessuna risposta HTTP).

## Costi e lacune per la produzione

Il numero minimo predefinito di repliche mantiene le risorse di calcolo in esecuzione. Anche il registro e il monitoraggio comportano costi.
Non esiste un totale mensile fisso convalidato: stima i costi regionali di CPU $50/e memoria,/ore di replica, richieste, registro e conservazione dei log con il
calcolatore dei prezzi di Azure
[Calcolatore prezzi di Azure](https://azure.microsoft.com/pricing/calculator/).
Elimina tempestivamente le risorse didattiche.

Il lavoro necessario per la produzione comprende autenticazione/e autorizzazione, identità gestite con ambito limitato,
dati persistenti, convalida di input e/risposte, verifica dell'osservabilità,
test di carico e/di errore, CI/e CD, avvisi e procedure di ripristino. Aggiungere un servizio ordini,
una coda o un database è un'attività di implementazione separata, non un esercizio completo
né una funzionalità già disponibile qui.

## Risoluzione dei problemi e pulizia

- **Immagine non trovata durante il primo provisioning:** il bootstrap dovrebbe usare l'immagine pubblica;
  verifica i valori predefiniti dei parametri delle immagini principali e le associazioni dei moduli di distribuzione.
- **503 prodotti:** controlla i log del servizio prodotti, la revisione dell'immagine e l'URL HTTPS interno iniettato.
- **404 percorso imprevisto:** l'API dei prodotti è di sola lettura; verifica la route, non un handler CRUD inesistente.
- **Nessuna telemetria:** controlla le stringhe di connessione del runtime senza esporle e
  attendi l'ingestione. Verifica che la variabile d'ambiente della stringa di connessione sia
  presente prima dell'avvio; le esecuzioni locali lasciano intenzionalmente disabilitata la telemetria.
  Mantieni l'avvio dell'SDK prima delle importazioni del framework e installa il lockfile incluso
  con `npm ci`; generazioni miste di OpenTelemetry API possono disabilitare silenziosamente il provider
  Node. I soli log delle tracce non dimostrano che la strumentazione delle richieste Flask funzioni.

Da questa directory di esempio:

```bash
azd down
```

Esamina le richieste di conferma dell'eliminazione e verifica che il gruppo di risorse dedicato sia stato rimosso.

[Precedente: API Flask](../../../../../examples/container-app/simple-flask-api) · [Successivo: App database](../../../../../examples/database-app) ·
[Sviluppo AI](../../../docs/chapter-02-ai-development/README.md) ·
[Home del corso](../../../README.md) · [Segnala un problema](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->