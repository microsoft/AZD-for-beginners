# Capitolo 8: modelli per la produzione e le aziende

**📚 Corso**: [AZD For Beginners](../../README.md) | **⏱️ Durata**: 2-3 ore | **⭐ Complessità**: Avanzato

---

## Panoramica

Questo capitolo illustra modelli di distribuzione pronti per le aziende, il rafforzamento della sicurezza, il monitoraggio e l'ottimizzazione dei costi per i carichi di lavoro IA in produzione.

Questo è un riferimento architetturale, non un modello completo distribuibile in produzione. Gli esempi omettono dettagli di integrazione che dovrai fornire e testare nella tua applicazione; leggere la checklist non certifica la prontezza per la produzione.

> **Aggiornamento GA di Foundry (2026-11-09):** Usa `azd >= 1.37.0` e il bundle 1.0 generalmente disponibile `microsoft.foundry` per il flusso di lavoro di Foundry; le valutazioni si installano separatamente. Consulta [l'ambito della versione e la migrazione](production-ai-practices.md#recent-release-changes-and-fixes) e l'esempio di pipeline [autenticata](production-ai-practices.md#cicd-pipeline-configuration). Si tratta di una revisione della documentazione, non di una convalida di distribuzioni live né di uno status GA generalizzato per le funzionalità opzionali in anteprima.

> **Evidenze di esempio (2026-12-10):** Consulta il [record di convalida di azd 1.40.2](../../examples/VALIDATION.md)
> per controlli specifici sulle applicazioni live e sulle lacune rimanenti. Tali controlli non
> dimostrano la prontezza per la produzione, la resilienza o la distribuzione dei modelli descritti qui.

## Obiettivi di apprendimento

Al termine di questo capitolo, sarai in grado di:
- Distribuire applicazioni resilienti multi-area
- Implementare modelli di sicurezza aziendale
- Configurare un monitoraggio completo
- Ottimizzare i costi su larga scala
- Configurare pipeline di CI/CD con AZD

---

## 📚 Lezioni

| # | Lezione | Descrizione | Durata |
|---|--------|-------------|------|
| 1 | [Pratiche IA per la produzione](production-ai-practices.md) | Modelli di distribuzione aziendale | 90 min |

---

## 🚀 Checklist per la produzione

- [ ] Distribuzione multi-area per la resilienza
- [ ] Identità gestita per l'autenticazione (senza chiavi)
- [ ] Application Insights per il monitoraggio
- [ ] Budget e avvisi di costo configurati
- [ ] Analisi di sicurezza abilitate
- [ ] Integrazione della pipeline di CI/CD
- [ ] Piano di ripristino di emergenza

---

## 🏗️ Modelli architetturali

### Modello 1: IA a microservizi

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### Modello 2: IA basata su eventi

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 Procedure consigliate per la sicurezza

```bicep
// Illustrative properties from different resources, NOT a standalone Bicep file.
// Attach identity to the application host:
identity: {
  type: 'SystemAssigned'
}

// AI account properties (also require private endpoints, DNS and app connectivity):
properties: {
  publicNetworkAccess: 'Disabled'
  networkAcls: {
    defaultAction: 'Deny'
  }
}
```

---

## 💰 Ottimizzazione dei costi

| Strategia | Vincolo principale |
|----------|---------|
| Ridimensionamento a zero (Container Apps) | Richiede un trigger adatto; gli altri servizi continuano a generare costi |
| Usa i piani a consumo per lo sviluppo | Confronta i prezzi dei servizi selezionati e il carico di lavoro |
| Ridimensionamento pianificato | Ridimensiona tramite l'infrastruttura supportata/automazione |
| Prenotazioni/capacità con provisioning | Solo se supportato; gli impegni possono aumentare i costi delle risorse inattive |

Usa il [modello completo di risorsa budget](production-ai-practices.md#2-cost-monitoring-and-budgets) con una data di inizio valida, un ambito di fatturazione, destinatari e autorizzazioni. Un budget invia avvisi; non limita la spesa. I risparmi dipendono dall'utilizzo misurato e non sono garantiti in percentuali.

---

## 📊 Configurazione del monitoraggio

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 Navigazione

| Direzione | Capitolo |
|-----------|---------|
| **Precedente** | [Capitolo 7: Risoluzione dei problemi](../chapter-07-troubleshooting/README.md) |
| **Corso completato** | [Home del corso](../../README.md) |

---

## 📖 Risorse correlate

- [Guida agli agenti IA](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [Soluzioni multi-agente](../chapter-05-multi-agent/README.md)
- [Esempio di microservizi](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->