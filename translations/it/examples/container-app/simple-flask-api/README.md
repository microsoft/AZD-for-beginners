# API Flask Semplice — Azure Container Apps

**Livello:** Principiante · **Tempo:** 30–45 minuti incluso il setup

Distribuisci una API CRUD Python Flask con Azure Developer CLI (azd). Sono inclusi sorgenti, Dockerfile,
Bicep e parametri di distribuzione. Questo è un **esempio didattico**, non
un'API pronta per la produzione.

## Cosa imparerai

- Costruire e pubblicare un container tramite azd.
- Configurare ingress e probe di liveness/readiness.
- Verificare le risposte CRUD e ispezionare i log dell'applicazione.
- Comprendere perché i dati in memoria non sono adatti per applicazioni durature.

```mermaid
flowchart LR
    Client -->|HTTPS| API[Flask API — Container App]
    API --> Memory[Process-local item dictionary]
    API -->|stdout| Logs[Container Apps / Log Analytics]
```

**Importante:** gli elementi sono contenuti in un solo processo. Il default è **un worker Gunicorn,
0–1 repliche**, evitando intenzionalmente dati incoerenti tra worker/repliche.
Gli elementi si perdono al riavvio, cambio di revisione o scale-to-zero. Aumentare le repliche
richiede uno storage persistente condiviso. L'API non dispone di autenticazione o autorizzazione.

## Prerequisiti

- [versione stabile corrente di azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (versione convalidata al momento della revisione, 2026-12-10: 1.40.1).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) per la verifica.
- Docker con il relativo daemon in esecuzione; è necessario per la compilazione predefinita delle immagini in locale.
- Una sottoscrizione Azure, autorizzazioni per la creazione di risorse e l'assegnazione di ruoli e quota regionale di Container Apps.
- Bash per i comandi riportati di seguito (o PowerShell equivalente).
- Python 3.15 per lo sviluppo locale facoltativo.

```bash
azd version
az version
docker info
azd auth login
az login
```

Gli strumenti CLI hanno sessioni di login separate. Usa la stessa sottoscrizione in entrambi.

## Avvio rapido

Dalla root del repository:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
API_NAME=$(azd env get-value API_NAME)
curl --fail-with-body "${API_URL}/health"
```

Atteso: HTTP 200 e JSON con `"status":"healthy"`,
`"service":"simple-flask-api"` e un timestamp UTC corrente.
Il provisioning e la build dell'immagine solitamente richiedono diversi minuti; i tempi variano.

Il provisioning iniziale usa un'immagine hello-world pubblica in ascolto sulla porta 80.
`azure.yaml` seleziona `infra/app/api.bicep` e il file parametri corrispondente per
la distribuzione del servizio, che cambia immagine, ingress e probe sulla porta 8000.
Non eliminare quei parametri di distribuzione.

Per l'integrazione, gli input Bicep principali restano `environmentName`, `location`,
e opzionali `apiImage`. `main.parameters.json` li associa a `AZURE_ENV_NAME`,
`AZURE_LOCATION`, e `SERVICE_API_IMAGE_NAME` (con il fallback di bootstrap).
La distribuzione del servizio utilizza gli output principali `AZURE_CONTAINER_ENVIRONMENT_ID`,
`AZURE_CONTAINER_REGISTRY_NAME`, e `AZURE_CONTAINER_REGISTRY_ENDPOINT`.
Utilizza `API_NAME`, `API_ENDPOINT`, e `AZURE_RESOURCE_GROUP` per la verifica.
Non sono necessarie nuove credenziali fornite dall'utente né parametri di provisioning.

## Verifica CRUD

Esegui i seguenti comandi in sequenza mentre la stessa replica rimane attiva:

```bash
# Create: HTTP 201; note the returned id (1 for a fresh process).
curl -i -X POST "${API_URL}/api/items" \
  -H "Content-Type: application/json" \
  -d '{"name":"Test Item","description":"My first item"}'

# Read list: HTTP 200, total 1 in a fresh process.
curl --fail-with-body "${API_URL}/api/items"

# Replace 1 if your create response returned another id.
curl --fail-with-body "${API_URL}/api/items/1"
curl -i -X PUT "${API_URL}/api/items/1" \
  -H "Content-Type: application/json" -d '{"name":"Updated Item"}'
curl -i -X DELETE "${API_URL}/api/items/1"
curl -i "${API_URL}/api/items/1"
```

Successo: POST 201, letture/PUT 200, DELETE 204 senza corpo, poi elemento mancante 404.
JSON malformato/non oggetto, un nome vuoto/o non di tipo stringa, oppure una descrizione non di tipo stringa
restituiscono 400. Le richieste non valide non creano né modificano elementi.
Se un elemento scompare tra una richiesta e l’altra, verifica se c’è stato un riavvio o un ridimensionamento a zero delle istanze;
si tratta di una limitazione intenzionale della memoria, non di persistenza.

| Endpoint | Metodi |
|---|---|
| `/` | GET — informazioni servizio |
| `/health` | GET — liveness/readiness |
| `/api/items` | GET, POST |
| `/api/items/{id}` | GET, PUT, DELETE |

## Log e configurazione

```bash
az containerapp logs show --name "$API_NAME" --resource-group "$RG_NAME" --follow
```

Atteso: avvio Gunicorn, log accessi richieste e messaggi dell'applicazione.
`azd monitor --logs` apre una vista portale; non effettua streaming sul terminale.
Application Insights è predisposto ma **non strumentato da questo codice Flask**;
usa Container Apps/Log Analytics per i log stdout.

Modifica `infra/app/api.bicep` per CPU/memoria, limiti replica o regole di scalabilità, poi
esegui `azd up`. I default sono 0.5 vCPU, 1 GiB, minimo 0 / massimo 1 replica e
soglia HTTP di 50 richieste concorrenti. Scale-to-zero può aggiungere latenza cold-start.

Le password di amministratore del registro sono disabilitate. L'app scarica immagini private usando la propria
identità gestita e un'assegnazione con ambito limitato al registro `AcrPull` . Mantieni l'identità
e l'assegnazione del ruolo insieme al modulo dell'app quando adatti questo esempio.
I nomi degli ambienti sono limitati a 25 caratteri, così il nome dell'app generato rientra nel limite di
32 caratteri di Container Apps.

Arbitrari `azd env set MAX_REPLICAS`, `API_KEY`, `LOG_LEVEL`, o
I valori di `SCALE_TO_ZERO_TIMEOUT` **non sono collegati a questo modello o app**.
Impostare un valore non lo rende automaticamente una variabile di ambiente a runtime.
L'immagine lega esplicitamente la porta 8000; aggiornare insieme Dockerfile, Bicep ingress e probe
se si cambia la porta.

## File

```text
azure.yaml
infra/main.bicep
infra/main.parameters.json
infra/app/container-apps.bicep       # Environment, registry, monitoring
infra/app/api.bicep                  # App, ingress, probes, scale settings
infra/app/api.parameters.json        # Image and resource values for azd deploy
src/app.py
src/Dockerfile
src/requirements.txt
```

## Sviluppo locale

Da questa directory di esempio:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/requirements.txt
python -m unittest discover -s src -p 'test_app.py' -v
python src/app.py
```

In un altro terminale, testa `http://localhost:8000/health` e gli endpoint CRUD.
Oppure costruisci e esegui l'immagine reale:

```bash
docker build -t flask-api:local ./src
docker run --rm -p 8000:8000 flask-api:local
```

Risultato atteso dei test del sorgente: cinque test superati. Coprono CRUD, JSON malformato,
input non valido senza modifiche, controllo dello stato di salute e route mancanti. L’immagine viene eseguita come
utente non root con un worker Gunicorn; non aumentare il numero di worker senza sostituire
il dizionario locale al processo. Consulta la [guida ai test delle versioni e HTTP](../README.md#versions-and-local-regression-checks)
per le versioni fissate, i riferimenti ufficiali, la configurazione dei mirror e i test su container reali.

Per modifiche solo al codice dopo il primo deployment, esegui `azd deploy api`.
Per modifiche a Bicep, esegui `azd up` per ripristinare e distribuire.

## Esercizi pratici

### 1. Validare il rifiuto dell'input

**Punto di partenza:** API distribuita, `API_URL` sopra.
**Obiettivo:** verificare che l'API rifiuti forme JSON non valide e nomi mancanti.

```bash
curl -i -X POST "${API_URL}/api/items" \
  -H "Content-Type: application/json" -d '[]'
curl -i -X POST "${API_URL}/api/items" \
  -H "Content-Type: application/json" -d '{"name":""}'
```

**Criteri di successo / soluzione:** entrambi restituiscono 400 con un errore JSON, non 500.
**Problema comune:** omissione dell'header content-type JSON.

### 2. Aggiungere un endpoint versione in sola lettura

**Punto di partenza:** `src/app.py`. **Obiettivo:** estendere e ridistribuire l'API.
Aggiungi questo prima del blocco `if __name__ == '__main__':`:

```python
@app.route('/version', methods=['GET'])
def version():
    return jsonify({'version': '1.0.0'})
```

Esegui `azd deploy api`, poi `curl --fail-with-body "${API_URL}/version"`.
**Criteri di successo:** HTTP 200 e `{"version":"1.0.0"}`.
**Problema comune:** mettere la route dopo la chiamata bloccante `app.run()` quando
si testa con `python src/app.py`.

### Punto di controllo conoscenza

Perché un solo worker non è sufficiente per dati durevoli? Perché anche un solo processo perde
il proprio dizionario al riavvio. Una versione di produzione richiede storage condiviso persistente,
autenticazione, autorizzazione, migrazioni, test e monitoraggio operativo.

## Costi e risoluzione dei problemi

Questa non è una distribuzione garantita a costo zero: il registro Basic e l'archiviazione/ingestione dei log
possono causare costi anche se il calcolo dell'app è a zero. Usa il
[calcolatore prezzi](https://azure.microsoft.com/pricing/calculator/) per la tua regione.

- **Errore build Docker:** confermare `docker info`, accesso alla rete e dipendenze.
- **App non in salute:** controllare i log della console/sistema e verificare che porta immagine, ingress,
  e probe siano coerenti. Un segnaposto non deve essere probe sulla porta Flask.
- **403/permessi:** confermare permessi di sottoscrizione e creazione risorse.
- **Elementi scompaiono:** lo stato in memoria si resetta al riavvio/scala a zero; aggiungere un database
  per comportamento duraturo.

## Pulizia e passi successivi

```bash
azd down
```

Rivedi il prompt di cancellazione e verifica che il gruppo di risorse dedicato sia rimosso.
Non usare la pulizia distruttiva su un gruppo di risorse contenente dati non correlati.

[Prossimo: app database](../../../../../examples/database-app) · [Microservizi](../../../../../examples/container-app/microservices) ·
[Panoramica container](../README.md) · [Home corso](../../../README.md) ·
[Segnala un problema](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->