# Capitolo 5: Soluzioni di IA multi-agente

**📚 Corso**: [AZD per principianti](../../README.md) | **⏱️ Durata**: 2-3 ore | **⭐ Complessità**: Avanzata

---

## Panoramica

Questo capitolo illustra i modelli avanzati di architettura multi-agente, l'orchestrazione degli agenti e il lavoro di progettazione necessario per le distribuzioni in produzione.

> **Ambito della revisione:** Le indicazioni sui comandi del capitolo sono state verificate rispetto a `azd 1.37.2`
> a novembre. La [convalida dell'esempio di dicembre](../../examples/VALIDATION.md)
> utilizza `azd 1.40.2`; le chiamate al modello Retail non attestano il funzionamento di un'applicazione multi-agente.

## Obiettivi di apprendimento

Al termine di questo capitolo, sarai in grado di:
- Comprendere i modelli di architettura multi-agente
- Distribuire sistemi coordinati di agenti IA
- Implementare la comunicazione tra agenti
- Individuare i requisiti di implementazione e operativi prima della messa in produzione

---

## 📚 Lezioni

| # | Lezione | Descrizione | Durata |
|---|--------|-------------|------|
| 1 | [Fondamenti degli agenti multi-agente](multi-agent-basics.md) | Esercitazione pratica: distribuisci un'app multi-agente funzionante con `azd up` | 45 min |
| 2 | [Modelli di coordinamento](../chapter-06-pre-deployment/coordination-patterns.md) | Strategie di orchestrazione degli agenti (prosegue nel Capitolo 6) | 30 min |
| 3 | [Distribuzione del modello ARM](../../examples/retail-multiagent-arm-template/README.md) | Struttura di base dell'infrastruttura e verifiche sintetiche del modello; nessuna applicazione agente | Dipende dal piano |

> **Inizia dalla lezione 1.** È l'unica lezione di questo capitolo interamente pratica e distribuibile. La lezione 2 si trova nel Capitolo 6 ((è condivisa con la pianificazione pre-distribuzione)), e la [Soluzione multi-agente Retail](../../examples/retail-scenario.md) è un modello architetturale: un riferimento di progettazione, non un modello distribuibile con un solo comando.

---

## 🚀 Avvio rapido

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **Quale approccio?** Usa `azd init --template` per partire da un esempio funzionante. Usa `azd ai agent init` in modo interattivo, oppure `azd ai agent init --template <path-to-azure.yaml>` per adottare un progetto agente aggiornato. Consulta il [riferimento di AZD AI CLI](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) per i requisiti di versione e la migrazione della valutazione.

Esegui queste alternative in cartelle vuote separate. Il flusso di lavoro GA Foundry richiede `azd >= 1.37.0`; il relativo flusso interattivo non genera la pipeline personalizzata di Service Bus della lezione sul coordinamento. Per i test locali, la distribuzione del codice e la pulizia dei progetti nuovi o riutilizzati, segui la [guida dettagliata sugli agenti ospitati](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Architettura multi-agente

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Soluzione in evidenza: multi-agente Retail

La [Soluzione multi-agente Retail](../../examples/retail-scenario.md) propone
la seguente architettura; questi agenti non sono implementati dai relativi contenitori segnaposto:
contenitori:

- **Agente cliente**: Gestisce le interazioni e le preferenze degli utenti
- **Agente inventario**: Gestisce le scorte e l'elaborazione degli ordini
- **Orchestratore**: Coordina gli agenti
- **Memoria condivisa**: Gestione del contesto tra agenti

### Servizi utilizzati

| Servizio | Scopo |
|---------|---------|
| Modelli Microsoft Foundry | Comprensione del linguaggio |
| Azure AI Search | Catalogo prodotti |
| Cosmos DB | Stato e memoria degli agenti |
| Container Apps | Hosting degli agenti |
| Application Insights | Monitoraggio |

---

## 🔗 Navigazione

| Direzione | Capitolo |
|-----------|---------|
| **Precedente** | [Capitolo 4: Infrastruttura](../chapter-04-infrastructure/README.md) |
| **Successivo** | [Capitolo 6: Pre-distribuzione](../chapter-06-pre-deployment/README.md) |

---

## 📖 Risorse correlate

- [Guida agli agenti IA](../chapter-02-ai-development/agents.md)
- [Pratiche per l'IA in produzione](../chapter-08-production/production-ai-practices.md)
- [Risoluzione dei problemi di IA](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->