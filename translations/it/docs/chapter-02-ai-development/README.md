# Capitolo 2: sviluppo basato sull'IA

**📚 Corso**: [AZD per principianti](../../README.md) | **⏱️ Durata**: 4-5 ore, workshop incluso | **⭐ Complessità**: Intermedio

---

## Panoramica

Questo capitolo si concentra sulla distribuzione di applicazioni basate sull'IA usando Azure Developer CLI e i servizi Microsoft Foundry. Dalle semplici app di chat con IA agli agenti intelligenti con strumenti.

> **Aggiornamento sulla disponibilità generale di Foundry (2026-11-09):** Il `microsoft.foundry` pacchetto 1.0 è [disponibile a livello generale](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Usa `azd >= 1.37.0`; le valutazioni richiedono ancora un'installazione separata. La [guida dettagliata per gli agenti ospitati](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) illustra i test locali con Agent Inspector e la distribuzione del codice da remoto. Si tratta di una revisione della documentazione, non della convalida di una distribuzione live; le funzionalità di anteprima facoltative mantengono il proprio stato.

> **Evidenze di esempio (2026-12-10):** Il [resoconto di convalida di azd 1.40.2](../../examples/VALIDATION.md)
> include l'inferenza locale senza password tramite CLI per la chat. Ciò non convalida la
> guida dettagliata per gli agenti ospitati, le valutazioni o le applicazioni RAG esterne complete per agenti/applicazioni per agenti.

## Obiettivi di apprendimento

Al termine di questo capitolo, saprai:
- Distribuire applicazioni di IA usando modelli AZD predefiniti
- Comprendere l'integrazione di Microsoft Foundry con AZD
- Installare il pacchetto GA e testare localmente un agente ospitato prima di distribuirne il codice sorgente in Foundry
- Esaminare `azure.yaml`, gli elementi per la valutazione e la pulizia dei progetti nuovi o riutilizzati
- Configurare e personalizzare agenti IA con strumenti
- Distribuire applicazioni RAG (generazione aumentata tramite recupero) di informazioni

---

## 📚 Lezioni

| # | Lezione | Descrizione | Durata |
|---|--------|-------------|------|
| 1 | [Integrazione di Microsoft Foundry](microsoft-foundry-integration.md) | Pacchetto GA, flusso di lavoro da agente ospitato locale al cloud e valutazioni | 60 min |
| 2 | [Guida agli agenti IA](agents.md) | Distribuire agenti intelligenti con strumenti | 45 min |
| 3 | [Distribuzione di modelli di IA](ai-model-deployment.md) | Distribuire e configurare modelli di IA | 30 min |
| 4 | [Laboratorio pratico sull'IA](ai-workshop-lab.md) | Attività pratica: esplora un modello e pianifica la conversione | 2-3 ore |

---

## 🚀 Avvio rapido

Scegli un'opzione in una nuova directory vuota. L'argomento `.` inizializza la directory corrente; altrimenti AZD può creare una sottodirectory senza modificare la directory di lavoro della shell.

Per il **flusso di distribuzione del codice di un agente ospitato GA**, inizia dalla [guida dettagliata](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Richiede AZD 1.37.0 o versione successiva, una versione aggiornata di uv, Python 3.13 o versione successiva, autorizzazioni Foundry e quota per i modelli. I modelli applicativi completi riportati di seguito sono alternative, non prerequisiti per questa guida.

```bash
# Option 1: RAG Chat Application
azd init --template azure-search-openai-demo .
azd up

# Option 2: AI Agents
azd init --template get-started-with-ai-agents .
azd up

# Option 3: Quick Chat App
azd init --template openai-chat-app-quickstart .
azd up
```

---

## 🤖 Modelli di IA in evidenza

| Modello | Descrizione | Servizi |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | Chat RAG con citazioni | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | Agente IA con strumenti | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Chat IA di base | OpenAI + Container Apps |

---

## 💰 Costi

Questi sono intervalli indicativi, non preventivi o limiti; il traffico dei modelli, le SKU di calcolo di Search/la regione e le funzionalità facoltative possono comportare costi superiori. Prima del provisioning, consulta le indicazioni sui prezzi aggiornate dell'esempio scelto.

| Ambiente | Costo mensile stimato |
|-------------|----------------------|
| Sviluppo | $80-150 |
| Staging | $150-300 |
| Produzione | $300-3,500+ |

**Pulizia:** Esamina `azd down` prima di confermare: per un progetto Foundry appena creato, elimina il gruppo di risorse e tutto ciò che contiene. Per un progetto Foundry riutilizzato, lascia invariati il progetto e le risorse dell'agente; segui le [indicazioni per la pulizia della guida dettagliata](microsoft-foundry-integration.md#7-clean-up-deliberately) per rimuovere separatamente le risorse indesiderate.

---

## 🔗 Navigazione

| Direzione | Capitolo |
|-----------|---------|
| **Precedente** | [Capitolo 1: Fondamenti](../chapter-01-foundation/README.md) |
| **Successivo** | [Capitolo 3: Configurazione](../chapter-03-configuration/README.md) |
| **Vai a** | [Capitolo 8: Modelli per la produzione](../chapter-08-production/README.md) |

---

## 📖 Risorse correlate

- [Risoluzione dei problemi dell'IA](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [Pratiche di IA per la produzione](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->