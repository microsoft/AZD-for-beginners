# Chat con Azure OpenAI senza password

Questo esempio di livello intermedio crea un **account Microsoft Foundry dedicato, un progetto,
e la distribuzione di un modello**, quindi esegue un'interfaccia CLI di chat Python sul tuo computer. Usa
l'accesso Microsoft Entra e l'API **Responses v1 di OpenAI**. Non sono necessari una chiave API, una password,
un segreto di Key Vault o un'applicazione di chat ospitata.

Il valore predefinito è `gpt-6.1-sol`, versione `2026-09-29`, `GlobalStandard`, capacità 10.
Il catalogo dei modelli Azure indicava questa versione come `GenerallyAvailable` nell'area East US 2
il 10 dicembre 2026. La disponibilità e le quote dipendono dalla sottoscrizione. Consulta
il catalogo aggiornato e [le indicazioni sul ciclo di vita del modello](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
prima della distribuzione; non selezionare versioni deprecate o ritirate.

## Cosa imparerai

- Effettua il provisioning di un progetto e di un modello Foundry isolati con azd/Bicep.
- Concedi all'identità che ha effettuato l'accesso `Cognitive Services OpenAI User` l'accesso.
- Usa il rinnovo automatico dei token senza salvare le credenziali nell'applicazione.
- Conserva la cronologia delle conversazioni localmente e interpreta l'utilizzo senza inventare costi.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Prerequisiti

Usa la versione stabile corrente [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(versione verificata: **1.40.2**), Azure CLI e Python **3.11+**. L'account che esegue
la distribuzione deve essere autorizzato a creare risorse Foundry, distribuzioni di modelli e
assegnazioni di ruolo. L'inferenza usa l'identità autenticata, non le autorizzazioni di gestione delle risorse
da sole.

```bash
azd auth login
az login
azd version
az version
```

Seleziona l'abbonamento desiderato per ogni strumento. Non copiare token o dettagli dell'account
nel codice sorgente, negli screenshot, nelle segnalazioni di problemi o nelle descrizioni delle PR.

## Fornire ed eseguire

Dalla radice del repository, inizializza l'ambiente dell'esempio:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

Esamina le modifiche alle risorse e alle assegnazioni dei ruoli prima di accettarle. Non ci sono
servizi applicativi in `azure.yaml`; `azd provision` crea l'infrastruttura.
Il progetto si chiama `chat-learning` all'interno dell'account appena creato.

**Bash:**

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

**PowerShell:**

```powershell
$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT
$env:AZURE_OPENAI_MODEL = azd env get-value AZURE_OPENAI_MODEL
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r src\requirements.txt
python src\chat.py
```

Previsto: vengono visualizzati il nome del modello e il limite di token, seguiti da `You:`. Chiedi un
breve saluto. Una risposta riuscita include testo e un conteggio di token diverso da zero.
L'SDK usa `DefaultAzureCredential` e aggiorna automaticamente i token.
L'autenticazione con chiave locale è disabilitata sull'account.

Comandi: `stats`, `clear`, e `quit`/`exit`. `clear` rimuove la cronologia della conversazione
ma conserva i totali di utilizzo della sessione. Le richieste impostano `store=False`; l'applicazione
conserva la cronologia solo in memoria. Ciò non garantisce l'assenza totale di attività del servizio quali
la registrazione o la conservazione: consulta le norme del tuo servizio sul trattamento dei dati.

## Configurazione e costi

| Variabile di runtime | Significato |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Endpoint della risorsa HTTPS obbligatorio, senza un percorso API |
| `AZURE_OPENAI_MODEL` | Nome della distribuzione; valore predefinito `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Budget di output, incluso il ragionamento; valore predefinito 4096, intervallo 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | Tariffa opzionale in USD per 1.000 token di input |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | Tariffa opzionale in USD per 1.000 token di output |

Imposta **entrambi** i prezzi oppure nessuno dei due. In assenza di questi, la CLI segnala `not configured`,
non una stima fuorviante di zero dollari. Le tariffe non vengono mai dedotte dal nome di un deployment
nome. Le stime configurate non tengono conto degli sconti sugli input memorizzati nella cache, SKU/regione
differenze, tentativi o tasse; verifica [i prezzi attuali](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

Per selezionare un altro modello attuale, modifica `openAIModelName`, `openAIModelVersion`,
e `openAICapacity` in `infra/main.bicep`, verifica il ciclo di vita del catalogo/SKU/quota e
esegui nuovamente il provisioning. Una variabile di modello in fase di runtime seleziona solo una distribuzione esistente.
L'esempio omette intenzionalmente temperature, che non è supportato da tutti i
modelli di ragionamento. Utilizza `max_output_tokens` anziché quello legacy `max_tokens`.

## Verifica e risoluzione dei problemi

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Questi sono test di regressione simulati, non una prova dell’inferenza nel cloud. Verifica l’inferenza in tempo reale
eseguendo la CLI dopo il provisioning. Verifica il contesto chiedendogli di ricordare
`cedar`, poi chiedendogli quale parola hai fornito. La formulazione esatta del modello varia.

- **403:** controlla il tenant connesso e `Cognitive Services OpenAI User` il ruolo;
  la propagazione delle nuove assegnazioni di ruolo può richiedere diversi minuti.
- **404:** controlla l’endpoint, il nome della distribuzione, lo stato del modello e l’ambiente selezionato.
- **429:** attendi e verifica la quota regionale. I turni non riusciti non vengono salvati nella cronologia locale.
- **Risposta incompleta:** aumenta il budget di token di output o controlla i filtri dei contenuti.
- **Conversazione lunga:** usa `clear`; l’esempio non tronca il contesto.

Gli endpoint pubblici sono abilitati per l'apprendimento. Aggiungi autenticazione dell'applicazione, controlli di rete
valutazione, monitoraggio e persistenza prima di creare un servizio ospitato.
Questo progetto non distribuisce agenti, failover automatico né misure di hardening per la produzione.

## Pulizia

Da questa directory di esempio, esamina le risorse esatte prima di confermare:

```bash
azd down
```

**Migrazione:** le revisioni precedenti creavano un account OpenAI basato su chiave API e un Key
Vault. Questa revisione crea una topologia diversa di account senza password/progetto.
Usa un **nuovo ambiente**, quindi esamina separatamente ed elimina eventuali ambienti precedenti;
una ridistribuzione incrementale non elimina automaticamente il vecchio vault/segreti.

[API v1 e autenticazione](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [Indice degli esempi](../README.md) · [Pagina iniziale del corso](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->