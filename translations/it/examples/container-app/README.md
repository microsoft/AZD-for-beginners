# Esempi di Distribuzione Container App con AZD

Questa directory contiene due esempi didattici con codice sorgente, Dockerfile,
infrastruttura Bicep, e `azure.yaml`. Nessuno dei due è pronto per la produzione.

## Scegli un esempio

| Esempio | Cosa è implementato | Prerequisito |
|---|---|---|
| [Simple Flask API](../../../../examples/container-app/simple-flask-api) | API CRUD Python singola, elementi in memoria, sonde di integrità, scaling HTTP | Conoscenza base di CLI e HTTP |
| [Two-service microservices](../../../../examples/container-app/microservices) | Gateway Node.js, servizio prodotto Python solo lettura interno, telemetria e scaling | Completa prima l'esempio single-service |

Prevedi 30–60 minuti includendo setup e verifica. I tempi di provisioning di Azure variano.

## Prerequisiti

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) per comandi di verifica
- Docker con il suo demone in esecuzione per la creazione di queste immagini container
- Una sottoscrizione Azure con permessi di creazione risorse e quota regionale sufficiente
- Bash per gli esempi shell, o comandi PowerShell equivalenti

```bash
azd version
az version
docker info
azd auth login
az login
```

I due strumenti hanno sessioni di accesso separate. Usa una versione stabile e aggiornata di azd; l’attuale
versione convalidata al momento della revisione (2026-12-10) è la 1.40.1. Le precedenti indicazioni sulla versione minima non costituiscono una
garanzia di compatibilità.

## Avvio rapido

Dalla radice del repository:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Previsto: HTTP 200 con `"status": "healthy"`. Segui il README di esempio per creare,
leggere, aggiornare ed eliminare un elemento, e per ispezionare i registri.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

Il provisioning iniziale utilizza un'immagine pubblica hello-world sulla porta 80. Specifica del servizio
I file di parametri Bicep consentono a `azd deploy` di sostituirlo con l'immagine dell'applicazione compilata
e la porta/app corretta per le probe (8000 per Flask/prodotto, 8080 per il gateway).
Mantieni questi file con le loro impostazioni `azure.yaml` `module`.

## Configurazione: cosa cambia cosa

`azure.yaml` seleziona directory sorgente, lingue, host e moduli di deployment.
CPU/memoria del contenitore, ingress, probe, conteggi delle repliche e regole di scalabilità sono definiti
in **Bicep**, non in proprietà di servizio arbitrarie `resources`, `scale` o `regions`.

`azd env set SOME_VALUE ...` memorizza un valore localmente. Cambia una risorsa distribuita
solo quando un parametro, una mappatura dell'ambiente o un hook consumano esplicitamente quel
valore. Questi esempi non consumano `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE` o impostazioni personalizzate canary dai valori dell'ambiente azd.
Modifica il Bicep pertinente ed esegui `azd up` per riprovisionare e distribuire.

Non mettere il codice sorgente dell'applicazione sotto `infra/`. `project` deve puntare alla directory
sorgente contenente il Dockerfile e il manifesto delle dipendenze.

## Monitoraggio e costi

- `azd monitor --logs` apre una vista del portale; non è un flusso di log del terminale.
  Usa `az containerapp logs show --follow` con il nome effettivo della risorsa.
- La semplice API scrive i log stdout raccolti tramite Container Apps/Log Analytics.
  La risorsa Application Insights di cui è stato effettuato il provisioning non viene strumentata automaticamente.
- Il gateway dei microservizi usa l'SDK di Application Insights per Node.js; il servizio Python
  usa la distribuzione OpenTelemetry supportata da Microsoft per le richieste Flask,
  le dipendenze supportate e i log dell'applicazione quando è impostata la relativa stringa di connessione.
- La scalabilità fino a zero può ridurre i costi di calcolo, ma il registro container e l'acquisizione dei log/l'archiviazione
  possono comunque comportare costi. Le impostazioni predefinite dei microservizi mantengono attive le repliche.
  Stima i costi in base all'area geografica e all'utilizzo nel
  [calcolatore dei prezzi di Azure](https://azure.microsoft.com/pricing/calculator/).

## Modelli avanzati — implementazioni non incluse

Queste sono indicazioni di progettazione, non progetti locali aggiuntivi o snippet da copiare e incollare:

- **Dati persistenti e autenticazione:** sostituire gli archivi in memoria e aggiungere
  l'autenticazione/autorizzazione Microsoft Entra ID prima della produzione.
- **Blue-green/canary:** utilizzare la modalità multi-revisione di Container Apps, etichette delle revisioni,
  pesi del traffico, verifica dello stato e procedure di rollback.
  Non è presente alcuna configurazione `deploymentStrategy: canary` azd in questi esempi.
  Vedi [gestione delle revisioni](https://learn.microsoft.com/azure/container-apps/revisions).
- **Multi-regione:** crea ambienti e app separati in Bicep e progetta
  il routing globale e la coerenza dei dati. Un elenco di servizi `regions` non è un
  meccanismo di distribuzione azd.
- **Queue workers:** aggiungi la sorgente del worker, dipendenze, risorse della coda, un gestore
  identità con ruoli di data-plane e una regola di scala autenticata. Non copiare
  un percorso `src/worker` vuoto e aspettarti un progetto eseguibile.
- **Dapr:** fornisci componenti, configura il sidecar, installa l’SDK corrispondente,
  e implementa la gestione degli errori di stato/pub-sub.
- **Segreti:** usa identità gestita e assegnazioni di ruolo ove possibile. Creare
  semplicemente un Key Vault non concede alle applicazioni l’accesso o il caricamento dei segreti.

## Versioni e controlli di regressione locali

Le immagini utilizzano Node.js 26 LTS e Python 3.15. Microsoft OpenTelemetry 1.6.0
dichiara `Python >=3.10` senza un limite superiore; i suoi classificatori PyPI attualmente
elencano versioni fino alla 3.14, il che non costituisce un'esclusione esplicita della 3.15.
Le dipendenze sono bloccate a versioni stabili verificate il 2026-12-10.

• **API Python**: Flask 3.1.3, Werkzeug 3.1.9 e Gunicorn 27.0.1.
• **Gateway**: Express 5.3.0, Axios 1.22.0 e Application Insights 3.17.1.
  `npm ci` utilizza il lockfile con integrità verificata incluso nel repository.
  Le sostituzioni di compatibilità mantengono exporter `1.0.0-beta.47` e l'API OpenTelemetry
  `1.9.1` per il grafo OpenTelemetry 2.x dell'SDK; exporter `beta.48` introduce un
  grafo 3.x incompatibile. La regressione dell'SDK abilitato effettivo protegge questo confine.
• **Telemetria Python**: `microsoft-opentelemetry` 1.6.0 sostituisce il pacchetto ritirato
  `opencensus-ext-azure`. La sua distribuzione stabile include prerelease upstream
  strumentazioni OpenTelemetry/exporter; questo è il set di dipendenze del pacchetto supportato,
  non significa che ogni pacchetto transitivo sia GA.
• **Pull delle immagini**: ogni app ha una propria identità gestita assegnata dall'utente con
  ambito limitato al registro `AcrPull`; le password di amministratore del registro sono disabilitate. Il
  principale di distribuzione necessita dell'autorizzazione per creare assegnazioni di ruolo, oltre che risorse.
  `LegacyRegistryPermissions` seleziona esplicitamente la modalità RBAC di ACR per `AcrPull`;
  il passaggio ad ABAC richiede ruoli di repository diversi.

Esegui prima i comandi di test del codice sorgente di ciascun esempio. Poi, dalla radice del repository,
esegui i test smoke HTTP condivisi contro **solo i tuoi container locali**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

Pubblica la porta del prodotto 8000 come porta host 8001 per i controlli diretti del prodotto.
Gli URL non impostati saltano quel campione. Arresta solo il container del prodotto, quindi verifica la gestione degli errori
con `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
e lo stesso comando unittest (lascia `PRODUCT_URL` non impostato). Riavvialo subito dopo.
I test coprono operazioni CRUD reali, prodotti di sola lettura, inoltro del gateway ed errori 503
sanificati. Non sono necessarie operazioni o credenziali Azure.

Riferimenti ufficiali: [ciclo di vita di Python](https://devguide.python.org/versions/),
[versioni di Node.js](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[supporto per API e runtime di Microsoft OpenTelemetry 1.6.0](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[cronologia delle release upstream](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
e [raccomandazione di onboarding di Microsoft](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Le build Docker usano per impostazione predefinita PyPI pubblico/npm. Se il tuo ambiente utilizza un mirror approvato
un mirror anonimo, passa `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` oppure
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`. Non inserire mai credenziali negli
argomenti di build, file di lock, `.env` file, né nel codice sorgente sottoposto a commit. Rigenera il lockfile npm
con `npm install --package-lock-only --omit-lockfile-registry-resolved` in modo che
feed specifici dell'ambiente/URL degli account non vengano registrati; gli hash di integrità rimangono.

I modelli Bicep usano API stabili:
[Container Apps/ambienti 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
e [gruppi di risorse 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
La compilazione locale non dimostra che la distribuzione avrà esito positivo; i bundle di tipi Bicep meno recenti potrebbero
segnalare che lo schema Registry più recente non è disponibile.

### Istantanea di convalida — 2026-12-10

L’immagine del gateway è stata compilata correttamente sul motore Docker ARM64 locale
(Node.js 26.15.0). Entrambe le immagini Python sono state ricompilate e testate con
`--platform linux/amd64`, eseguendo Python 3.15.3. Tutte le immagini vengono eseguite con UID 1000. È stato utilizzato un mirror anonimo approvato
per i pacchetti, poiché gli handshake TLS con i CDN pubblici dei pacchetti non sono riusciti nell’
ambiente di test; non sono stati disabilitati i controlli dei certificati né sono state declassate le versioni.
`azd` imposta per impostazione predefinita le compilazioni delle immagini di Container Apps su AMD64; i test locali delle immagini non sono un
sostituto della convalida della distribuzione e dell’acquisizione della telemetria in Azure.

• **Test del codice sorgente**: Flask 5/5, prodotto 6/6, gateway 8/8 superati, incluso un timeout reale di
  cinque secondi su ciascun endpoint di prodotto del gateway. Entrambe le immagini Python hanno superato
  `python -m pip check`; gateway `npm ls --omit=dev` non ha segnalato problemi.
• **Test di verifica HTTP**: tutte e tre le suite sono state superate nei container compilati su
  porte loopback assegnate dinamicamente. L'arresto del solo container del prodotto
  ha prodotto risposte 503 sanificate del gateway; il suo riavvio ha ripristinato risposte 200.
  I test con il container arrestato/riavviato hanno intenzionalmente omesso le due suite non correlate.
  Questi controlli full-stack usavano inizialmente Python 3.14; dopo l'aggiornamento alla versione 3.15.3,
  entrambe le immagini Python hanno superato nuovamente i test del codice sorgente, i controlli delle dipendenze e i reali
  controlli CRUD HTTP di Gunicorn/in sola lettura su AMD64.
• **Avvio della telemetria**: l'esportatore console della distribuzione Microsoft installata
  ha emesso offline uno span reale di richiesta Flask. L'esportazione e l'acquisizione in Azure non sono state
  testate. Le successive regressioni con telemetria abilitata hanno riprodotto l'assenza di span
  SERVER prima della correzione dell'ordine di importazione del framework. Anche Node ha richiesto un grafo di dipendenze OpenTelemetry pulito e
  compatibile: le precedenti versioni API miste
  lasciavano un provider no-op nonostante il superamento dei soli test HTTP. Il lock corretto
  viene generato senza i precedenti avvisi di risoluzione dei peer e l'SDK reale
  ora esporta localmente gli span delle richieste/e delle dipendenze con un ID di traccia condiviso.
• **Infrastruttura**: questi comandi eseguiti solo localmente hanno compilato entrambi i template principali
  e i relativi moduli di servizio con Bicep 0.48.1:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

Il compilatore ha segnalato `BCP081` per Registry API 2026-11-01 (tipi non ancora presenti in
quel bundle locale del compilatore) e ha segnalato una versione più recente di Bicep; nessuno strumento globale è stato
aggiornato. `git diff --check -- examples/container-app` ha avuto esito positivo. Quello del repository, il
controllo offline dei link ha convalidato tutti e tre i README modificati: 15 link locali, zero
errori (eseguito in un container usa e getta perché l'host era privo di Markdown).
Nessuna risorsa Azure
operazioni, distribuzione cloud, pubblicazione di immagini o verifica della telemetria in tempo reale
provisioning/deployment e propagazione di Azure RBAC
restano verifiche di integrazione separate.

## Pulizia

Dalla directory di esempio:

```bash
azd down
```

Rivedere le richieste di eliminazione e confermare che il gruppo di risorse dedicato sia stato rimosso.
Non utilizzare questi esempi come base per la produzione senza ulteriori progettazioni e test.

[Indice degli esempi](../README.md) · [Pagina principale del corso](../../README.md) ·
[Documentazione Container Apps](https://learn.microsoft.com/azure/container-apps/) ·
[Segnala un problema](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->