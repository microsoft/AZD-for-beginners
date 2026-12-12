# Infrastruttura di Multi-Agente per il Retail

**Esempio avanzato di architettura — non un'applicazione multi-agente funzionante.**

[Home del corso](../../README.md) ·
[Capitolo 5](../../docs/chapter-05-multi-agent/README.md) ·
[Progetto dell'architettura](../retail-scenario.md)

## Cosa viene distribuito

Questa cartella contiene un template ARM, parametri, e uno script Bash di distribuzione.
Non c'è **nessun `azure.yaml` o sorgente di applicazione retail**.

| Risorsa | Stato effettivo dopo il provisioning |
|---|---|
| Account Azure OpenAI principale | `chat` distribuzione che usa `gpt-6.1-sol` versione `2026-09-29`, `GlobalStandard` |
| Account OpenAI secondario (facoltativo) | `inventory` distribuzione, modello `gpt-5.4-mini` versione `2026-03-17`, `GlobalStandard` |
| Account per gli embeddings (facoltativo) | `embedding` distribuzione, `text-embedding-3-small` versione `1`, `GlobalStandard`; nessuna pipeline di indicizzazione |
| Account OpenAI per la valutazione | `grader` distribuzione, modello `gpt-6.1-sol` versione `2026-09-29`, `GlobalStandard`; nessun valutatore |
| AI Search | Servizio vuoto; nessun indice o documento |
| Archiviazione | Vuoto `documents` e `uploads` contenitori blob |
| Cosmos DB | Account serverless, `chathistory` database, `conversations` contenitore partizionato per `/userId`, TTL degli elementi di 30 giorni |
| Container Apps | Il router e il frontend vengono eseguiti entrambi `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` sulla porta 80 |
| Key Vault (facoltativo) | Vault vuoto con RBAC abilitato; **nessun segreto o assegnazione di ruoli** |
| Application Insights / Log Analytics (facoltativo) | Raccolta dei log delle risorse e dell'ambiente; nessuna strumentazione personalizzata dell'app, nessun avviso o dashboard |
| Document Intelligence | Account S0; nessun flusso di lavoro per l'elaborazione dei documenti |

Il Legacy Bing Search v7 è stato ritirato l’11 agosto 2025 ed è **non provisionato**.
Non è stata implementata alcuna integrazione sostitutiva di web grounding.

**Non inclusi:** agenti clienti/inventario, API router `/chat`, interfaccia chat frontend,
schema di ricerca o script di ingestion, Azure Container Registry, endpoint privati,
identità gestite, assegnazioni RBAC, failover automatico, Front Door, scanner red-team,
CLI di valutazione, autenticazione o CI/CD.

Un messaggio di successo ARM conferma solo il provisioning delle risorse. Non certifica
la funzionalità dell’applicazione, la sicurezza, la disponibilità o la prontezza per la produzione.

## Prerequisiti e costi

- Bash (Git Bash/WSL su Windows) e
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, disponibile come `python3`, per la verifica preliminare del ciclo di vita dei modelli in sola lettura/SKU/quote
  verifica preliminare. Usa solo la libreria standard di Python.
- Una sottoscrizione con autorizzazioni per creare tutte le risorse elencate.
- Verifica la disponibilità di **ciascun modello/versione/SKU in ogni area geografica selezionata** e
  le quote per la tua sottoscrizione. I valori predefiniti sono esempi, non garanzie.
  Consulta [la disponibilità dei modelli](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Scegli un gruppo di risorse dedicato che puoi eliminare dopo i test.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Località predefinite: primary `eastus2`, secondary `westus3`, embeddings; `francecentral`;
il grader utilizza per impostazione predefinita la regione primary, a meno che `graderLocation` non venga fornito.
`--no-multi-region` esclude gli account secondary ed embeddings; non esclude l'account
del grader.

Search viene addebitato mentre è provisionato anche se vuoto. Replica minima del contenitore,
ridondanza dello storage, richieste/storage Cosmos DB, token modello, chiamate Document Intelligence
e ingestion/storage dei log possono aggiungere costi. Non esiste un **totale mensile fisso o validato**.
Stimare gli SKU esatti nel
[calcolatore prezzi Azure](https://azure.microsoft.com/pricing/calculator/) e
configurare un budget prima della distribuzione.

### Modalità di distribuzione

Queste impostazioni indicano le dimensioni delle risorse, **non certificazioni di produzione o SLA**:

| Modalità | Unità capacità chat / mini / embedding / grader | Replica router | Replica frontend | Livello search | Storage |
|---|---|---|---|---|---|
| minimo | 10 / 10 / 20 / 5 | 0–3 | 1–2 | base, 1 replica | Standard_LRS |
| standard | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standard, 1 replica | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 2 repliche | Standard_GRS |

Le unità di capacità modello sono specifiche per modello/SKU; non sommarle come garanzia universale TPM.
Premium non abilita Container Apps ridondanti per zona: ciò richiede
una progettazione aggiuntiva di rete. Basic Search supporta la ricerca vettoriale, soggetta a
limiti del servizio; non è intrinsecamente incompatibile con i vettori.

`GlobalStandard` l'elaborazione non è limitata alla regione dell'account. Se hai
requisiti di residenza dei dati, seleziona, tra quelle supportate a livello regionale,/lo SKU data-zone e aggiorna
sia la distribuzione sia i relativi controlli preliminari corrispondenti prima dell'uso.

## 🚀 Distribuzione rapida

Rivedere prima `azuredeploy.json` e `azuredeploy.parameters.json`. I comandi
seguenti **creano risorse Azure fatturabili**; non sono controlli offline.

Dalla radice del repository:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

Lo script utilizza percorsi relativi alla propria directory, verifica l’accesso/agli strumenti/e agli argomenti,
rifiuta i modelli non indicati come generalmente disponibili per la rispettiva area geografica/e SKU, verifica
la capacità complessiva del modello rispetto alla quota disponibile, crea il gruppo di risorse se
non esiste, convalida la distribuzione, effettua il provisioning e
mostra gli output non segreti. Nessun `jq`, popolamento dei dati, recupero dei segreti o
configurazione dell’applicazione successiva alla distribuzione è necessaria o viene eseguita.

Usa `--subscription "$SUBSCRIPTION_ID"` per selezionare una sottoscrizione senza modificare
le impostazioni predefinite condivise di Azure CLI. Per un controllo di sola lettura del modello, esegui
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
Esegui i test di regressione offline con
`python3 -m unittest discover -s . -p "test_*.py"`.

I valori predefiniti della riga di comando dello script sovrascrivono i valori corrispondenti nel
file dei parametri. Modificare il file dei parametri per impostazioni come regioni secondarie/terziarie;
usare la distribuzione CLI diretta se necessarie sovrascritture arbitrarie dei parametri:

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

Il provisioning può impiegare 15–45 minuti o più, e può fallire per quote regionali o restrizioni
sul ciclo di vita del modello. Non riprovare ciecamente: leggere prima l’operazione fallita.

## Opzioni di configurazione

| Parametro | Predefinito nel modello | Significato |
|---|---|---|
| `projectName` | Obbligatorio (`retail` nel file dei parametri) | da 3 a 10 lettere minuscole/cifre |
| `location` | Località del gruppo di risorse | Regione primaria (`eastus2` nel file dei parametri) |
| `secondaryLocation` | `westus3` | Regione dell'account del modello Mini |
| `tertiaryLocation` | `francecentral` | Regione dell'account Embeddings |
| `graderLocation` | Regione primaria | Regione dell'account del valutatore indipendente |
| `environmentName` | `dev` | `dev`, `staging`, oppure `prod`; solo il nome, non un'opzione di rafforzamento della sicurezza |
| `deploymentMode` | `standard` | SKU/selezione della capacità |
| `enableMultiRegion` | `true` | Aggiungi account secondari e di embeddings |
| `enableMonitoring` | `true` | Aggiungi Insights/area di lavoro e raccolta dei log dell'ambiente |
| `enableSecurity` | `true` | Crea solo un vault vuoto abilitato per RBAC |

Il fuorviante parametro `openAiApiVersion` è stato rimosso: una versione API data-plane
non controlla versioni risorsa ARM o versioni modello. Coppie nome/versione modello
sono in `variables.modelDeployments`; verificarle insieme allo SKU di distribuzione.

## Verifica del provisioning

Usare il nome di distribuzione dall’output dello script o `az deployment group list`.
Per la distribuzione diretta sopra:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Previsto: stato distribuzione `Succeeded`. In caso di errore, ispezionare i dettagli dell’operazione.
L’output della lista delle risorse da solo non è un controllo affidabile dello stato del provisioning.

Testare il placeholder **root**, non un endpoint agente inesistente:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Previsto: pagina hello-world HTTP 200, **non una risposta chat**. Un errore HTTP
non conta come verifica riuscita.

Per testare tutti e quattro i deployment del modello con **solo input sintetici** (a pagamento),
usa il verificatore di test smoke senza password. L'identità con cui hai effettuato l'accesso deve avere un ruolo di inferenza
come **Cognitive Services OpenAI User**, con ambito limitato ai nuovi account o
al relativo gruppo dedicato. Le sole autorizzazioni sul piano di gestione non concedono l'inferenza del modello
. Il modello non assegna quel ruolo per te.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

Esegui questa operazione da questa directory di esempio dopo un **multi-regione** deployment. Il
percorso rapido per una singola regione salta intenzionalmente l'inventario e gli embedding, quindi
non può superare questo controllo dei quattro deployment. Imposta `SUBSCRIPTION_ID` e `RG` in modo privato;
non includere nei commit i loro valori né l'output del deployment.

Previsto: chat completata/inventario/i controlli del valutatore verificano un utilizzo positivo di token e
due vettori di embedding finiti, non nulli, di 1.536 dimensioni. Il controllo dell'inventario usa
un prodotto inventato e ne verifica lo SKU. Il verificatore usa token Entra di breve durata
in memoria, non recupera mai chiavi API, rifiuta i reindirizzamenti e non
stampa endpoint, identificatori delle risorse, testo del modello o valori degli embedding.

Le richieste Responses impostano `store: false`; questo non disabilita le policy applicabili di Azure
di registrazione del servizio o di monitoraggio degli abusi. Azure riceve le richieste di test sintetiche
e `GlobalStandard` l'elaborazione può avvenire al di fuori dell'area dell'account.
I token di ragionamento contribuiscono al limite di output; una risposta incompleta è un
controllo non superato, non un test riuscito basato solo su HTTP. Si tratta di test di verifica dell'installazione,
non di prove dell'implementazione di un agente, di un'integrazione con l'inventario, di una pipeline di recupero delle informazioni
o del failover tra aree.

## 🔧 Post-distribuzione: Passi successivi

Questo è un **backlog di sviluppo**, non un esercizio concluso:

1. Implementare agenti clienti/inventario autenticati e il contratto router.
2. Implementare il frontend e validarne la configurazione.
3. Creare e popolare un indice di ricerca con una dimensione/profilo corrispondente al vostro
   modello embedding, e gestire errori e aggiornamenti documenti.
4. Creare un registro e configurare identità/autorizzazioni pull immagini.
5. Costruire e spingere immagini reali. Modificare le porte ingress/probe di Container App per
   adattarsi a quelle immagini prima del test; la porta 80 qui appartiene ai placeholder.
6. Configurare segreti o identità gestite e ruoli scoped data-plane. Non
   fare riferimento a nomi segreti immaginari: questo template non crea segreti applicativi.
7. Strumentare le applicazioni, configurare avvisi, testare fallimenti/recupero e valutare
   i risultati con ground truth rappresentativo e revisione umana.

Consultare il [modello architetturale](../retail-scenario.md) per i limiti di progettazione.

## Risoluzione problemi e limiti di sicurezza

- **Modello non disponibile:** aggiorna modello/versione/SKU e area insieme. Lo script
  si arresta prima della creazione delle risorse se il ciclo di vita, lo SKU o la quota non possono essere confermati.
  I comandi diretti `az deployment` aggirano il controllo preliminare del modello dello script.
- **Capacità regionale di Search:** `InsufficientResourcesAvailable` può verificarsi anche
  dopo che la convalida ARM è riuscita. Esamina l'operazione di distribuzione non riuscita; i controlli della quota del modello
  non riservano capacità di Search. Usa un'area supportata approvata
  oppure riprova solo dopo una variazione della capacità e rimuovi le risorse di test parziali.
- **Monitoraggio disabilitato:** la destinazione dei log dell'ambiente è `none`, non una
  configurazione vuota e non valida di Log Analytics.
- **Solo segnaposto:** `/chat`, la valutazione dell'agente e l'acquisizione di file non esistono.
- **Rete/e identità:** gli endpoint pubblici e l'autenticazione locale sono abilitati.
  La semplice abilitazione di RBAC di Key Vault non crea assegnazioni di ruolo né identità.
- **Produzione:** aggiungi autenticazione, identità con ambito limitato, gestione dei segreti,
  rete privata ove opportuno, progettazione della disponibilità e test operativi.
  I soli account modello multiregione non garantiscono il failover.

## Pulizia

Non esiste un progetto AZD qui; `azd down` non è il comando di pulizia.
Dopo aver verificato che il gruppo contenga solo risorse di apprendimento:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Previsto dopo la cancellazione: `false`. Risorse soft-deleted di Key Vault e Cognitive Services
possono mantenere i nomi; il purge richiede autorizzazioni appropriate.
Verificare Cost Management per addebiti di utilizzo ritardati.

[Segnala un problema](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->