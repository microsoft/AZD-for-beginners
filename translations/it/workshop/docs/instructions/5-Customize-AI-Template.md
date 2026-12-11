# 5. Personalizzare un modello

[!TIP]
> **AL TERMINE DI QUESTO MODULO SARAI IN GRADO DI:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Stabilire una baseline

Usa il repository inizializzato [Introduzione agli agenti IA](https://github.com/Azure-Samples/get-started-with-ai-agents) nei moduli precedenti. Registra la revisione del modello, la versione di AZD, l'ambiente selezionato, la distribuzione del modello e le domande di esempio funzionanti prima di apportare modifiche.

L'esempio implementa un'applicazione di chat basata su un agente. Non **si** trasforma in un sistema di vendita al dettaglio con due agenti semplicemente impostando variabili di ambiente o salvando file di istruzioni aggiuntivi. Agenti aggiuntivi, gestori di strumenti, instradamento, autorizzazione e accesso ai dati richiedono codice applicativo.

Esamina in Foundry le istruzioni e gli strumenti dell'agente attualmente distribuito. Prova una domanda fattuale, una domanda di recupero delle informazioni e una domanda a cui i dati di esempio non possono rispondere. Verifica le citazioni confrontandole con i documenti di origine effettivi, invece di presumere che una risposta scorrevole sia corretta.

## 5.2 Personalizzare il recupero delle informazioni

Il modello supporta il recupero basato su file e l'integrazione facoltativa con Azure AI Search. Segui la [guida aggiornata di AI Search](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) per la configurazione dell'indicizzazione e degli strumenti.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

Abilitare il servizio è solo una parte del processo di recupero. Prima di caricare i tuoi dati:

1. Verifica di avere l'autorizzazione a usare i documenti e rimuovi le informazioni sensibili.
2. Seleziona un modello di embedding supportato nella tua area e imposta una versione compatibile, il tipo di distribuzione e le dimensioni dei vettori.
3. Crea/e popola l'indice usando la procedura documentata dell'esempio.
4. Configura lo strumento di recupero dell'agente affinché usi tale indice.
5. Verifica il recupero, le citazioni, l'autorizzazione e il comportamento quando non esiste alcun documento pertinente.

Non passare da `text-embedding-3-small` a un modello di embedding diverso senza verificare le dimensioni e ricostruire/reindicizzare i vettori, se necessario. Un nome come `retail-products` non costituisce un catalogo implementato né una politica di controllo degli accessi.

## 5.3 Tracciamento e monitoraggio

Segui la [guida all'osservabilità dell'esempio](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Verifica che la risorsa Application Insights richiesta e la connessione esistano già; se modifichi le impostazioni dell'infrastruttura, usa `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Invia una richiesta di prova, quindi esamina i log dell'applicazione del Container App e la vista di tracciamento dell'agente in Foundry. Controlla latenza, chiamate agli strumenti, errori e correlazione tra la richiesta e la traccia. Non presumere che la telemetria sia connessa solo perché la distribuzione è riuscita.

Lascia `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` disabilitato, a meno che tu non abbia esaminato esplicitamente il consenso, la redazione, la conservazione e i controlli di accesso. Le tracce possono contenere argomenti sensibili degli strumenti o contenuti dei documenti, anche quando i normali log dell'applicazione sembrano innocui.

## 5.4 Valutazione dell'agente

Il punto di ingresso per la valutazione dell'esempio è ora [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py), non una `evals/` directory. Dalla radice dell'esempio, usa un ambiente Python che soddisfi i requisiti documentati:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Prima di eseguire, completa i [prerequisiti della valutazione](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). I test caricano la configurazione dall' `.azure/<environment>/.env`selezionato; verifica che sia selezionato l'ambiente previsto. Gli input importanti includono:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, usando il formato richiesto dall'esempio attuale (la versione revisionata usa `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, utilizzato come distribuzione del modello di valutazione

Esamina i test per comprendere la scelta del valutatore, le soglie, i ruoli richiesti e i costi dei modelli. Un'esecuzione completata non equivale automaticamente al superamento di un controllo di qualità; esamina i punteggi, i casi non superati/o in errore e i risultati collegati in Foundry.

### Estensione separata per le valutazioni di AZD

Il test Python precedente è un flusso di lavoro **specifico dell'esempio**. L'estensione facoltativa `azure.ai.evaluations` è un flusso di lavoro diverso, con una propria `evals/azure.eval.yaml` configurazione. Si installa separatamente e non è inclusa nel pacchetto `microsoft.foundry` 1.0 disponibile a tutti:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

Per configurare completamente l'estensione, consulta [i flussi di lavoro di valutazione e la migrazione](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). A partire dalla versione beta.22 dell'estensione agents, non usare i comandi `azd ai agent eval` rimossi. Installare l'estensione per le valutazioni non converte i test Python dell'esempio né crea automaticamente una configurazione di valutazione.

Per un esercizio separato sugli **agenti ospitati GA**, usa una cartella vuota al di fuori dell'esempio di questo workshop e segui la [procedura guidata di Foundry dal locale al cloud](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Richiede AZD 1.37.0 o versioni successive, il pacchetto `microsoft.foundry` , Python 3.13 o versioni successive e una versione aggiornata di uv. Esaminerai `azure.yaml`, proverai in locale con Agent Inspector, distribuirai il codice sorgente per una compilazione remota in Foundry e genererai/esaminerai un set di dati e una rubrica prima di configurare `azd ai eval init --name quality`. Non sostituire i test di questo esempio né presumere che l'installazione del pacchetto ne modifichi il modello di hosting.

## 5.5 Red teaming dell'IA e valutazione continua

L'esempio attuale fornisce [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). Completa i relativi prerequisiti ed esamina l'obiettivo previsto e i costi prima dell'esecuzione:

```bash
pytest tests/test_red_teaming.py -s
```

Usa una distribuzione di test autorizzata e dati sintetici. Esamina gli attacchi generati e i risultati; questa scansione non dimostra che un'applicazione sia sicura o conforme.

La [guida all'osservabilità](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) descrive anche la valutazione continua configurata all'avvio del container. Valuta le interazioni reali degli utenti, non il traffico di test generato, e il supporto dei valutatori varia in base all'area. Se non ci sono interazioni, non vengono registrate valutazioni. Verifica la versione installata dell'esempio e la configurazione del valutatore, invece di presumere che ogni distribuzione abbia le stesse impostazioni predefinite.

L'autenticazione è separata dalla valutazione. Segui la procedura documentata nell'esempio per configurare l'identità e/l'accesso. Non è documentato alcun «fallback di autenticazione di base» su cui fare affidamento per proteggere un endpoint pubblico.

## 5.6 Esercizio di progettazione: personalizzazione per il commercio al dettaglio

> [!WARNING]
> **Esercizio di progettazione, non una distribuzione completata**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Scrivi un breve piano che affronti questi aspetti:

| Area | Decisione e prove da raccogliere |
|------|----------------------------------|
| Responsabilità dell'agente | Inizia con un solo agente oppure giustifica agenti Shopper e Loyalty separati e la logica di instradamento |
| Dati | Definisci un catalogo sintetico/e un set di dati sui premi, specificando chi è responsabile degli aggiornamenti |
| Strumenti | Implementa prima gestori di sola lettura; specifica autorizzazione e convalida per ogni scrittura |
| Modelli | Scegli una versione del modello/disponibile/e verifica le combinazioni di SKU e la quota; evita di distribuire modelli inutilizzati |
| Recupero | Definisci l'indicizzazione, le dimensioni degli embedding, le citazioni e i controlli di accesso a livello di documento |
| Valutazione | Aggiungi casi relativi a risposte attese, domande non supportate, uso degli strumenti e sicurezza, con soglie esplicite |
| Operazioni | Definisci la telemetria, la latenza/i budget per gli errori, i limiti di costo e chi è responsabile della pulizia |

Salvare `custom-agents/shopper-agent-instructions.md` non fa sì che l'esempio lo carichi. Individua il codice dell'applicazione che crea/e aggiorna l'agente, collega lì le istruzioni che hai esaminato e verifica la versione dell'agente risultante prima di eseguire i test. Le istruzioni non possono concedere accesso a dati o strumenti che non hai implementato.

Applica una modifica alla volta, ridistribuisci i componenti interessati e ripeti le domande della baseline e le valutazioni. Conserva una revisione funzionante per il confronto. Per trovare ispirazione per l'architettura, consulta il [blueprint per il commercio al dettaglio](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md), che non è neanche un'applicazione completa per il commercio al dettaglio.

> [!NOTE]
> **AL TERMINE DI QUESTO LABORATORIO DOVRESTI AVERE**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Prosegui con [Rimuovere l'infrastruttura](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->