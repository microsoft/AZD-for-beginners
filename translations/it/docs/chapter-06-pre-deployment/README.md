# Capitolo 6: Pianificazione e convalida pre-distribuzione

**📚 Corso**: [AZD per principianti](../../README.md) | **⏱Durata**: 2-4 ore di lettura; tempo aggiuntivo per i laboratori adattati | **⭐ Complessità**: Intermedio-avanzato

---

## Panoramica

Questo capitolo illustra le fasi essenziali di pianificazione e convalida da completare prima di distribuire l'applicazione. Scopri come evitare errori costosi pianificando correttamente la capacità, scegliendo gli SKU e svolgendo i controlli preliminari.

> **Ambito della revisione:** Le indicazioni sui comandi del capitolo sono state verificate rispetto a `azd 1.37.2`
> a novembre. La convalida separata dell'esempio di [dicembre](../../examples/VALIDATION.md)
> utilizza `azd 1.40.2` e dimostra che le anteprime e le quote non costituiscono riserve di
> capacità. I frammenti delle lezioni più lunghe non sono progetti di distribuzione completi.

## Obiettivi di apprendimento

Al termine di questo capitolo, sarai in grado di:
- Eseguire i controlli preliminari prima della distribuzione
- Pianificare la capacità e stimare i requisiti delle risorse
- Selezionare gli SKU appropriati per ottimizzare i costi
- Configurare Application Insights per il monitoraggio
- Comprendere i modelli di coordinamento multi-agente e i relativi requisiti di distribuzione

---

## 📚 Lezioni

| # | Lezione | Descrizione | Tempo |
|---|--------|-------------|------|
| 1 | [Controlli preliminari](preflight-checks.md) | Convalidare la configurazione prima della distribuzione | 15 min |
| 2 | [Pianificazione della capacità](capacity-planning.md) | Stimare i requisiti delle risorse | 20 min |
| 3 | [Selezione degli SKU](sku-selection.md) | Scegliere i livelli tariffari appropriati | 15 min |
| 4 | [Application Insights](application-insights.md) | Configurare il monitoraggio | 20 min |
| 5 | [Modelli di coordinamento](coordination-patterns.md) | Progettazione avanzata dell'orchestrazione multi-agente | 60-75 min |

---

## 🚀 Avvio rapido

```bash
# Check subscription quotas
az vm list-usage --location eastus --output table

# Preview infrastructure changes (inspect template hooks before running)
azd provision --preview

# Validate Bicep syntax
az bicep build --file infra/main.bicep

# Check environment configuration
azd env get-values
```

---

## ☑️ Checklist pre-distribuzione

### Prima della distribuzione `azd provision`

- [ ] Verifica della quota per l'area geografica
- [ ] SKU selezionati in modo appropriato
- [ ] Stima dei costi esaminata
- [ ] Convenzione di denominazione coerente
- [ ] Sicurezza/RBAC configurato

### Prima della distribuzione `azd deploy`

- [ ] Variabili di ambiente impostate
- [ ] Segreti archiviati in Key Vault
- [ ] Stringhe di connessione verificate
- [ ] Controlli di integrità configurati

---

## 💰 Guida alla selezione degli SKU

| Carico di lavoro | Sviluppo | Produzione |
|----------|-------------|------------|
| Container Apps | A consumo | A consumo o profilo di carico di lavoro dedicato, in base al carico misurato |
| App Service | B1/B2 | P1v3 o superiore |
| Modelli Azure OpenAI | Tipo di distribuzione a consumo supportato | A consumo o con velocità effettiva con provisioning; il modello/dipende dall'area geografica |
| AI Search | Gratuito/Basic entro i limiti | Livello Basic o Standard dimensionato in base all'indice, alle repliche e al carico di query |

---

## 🔗 Navigazione

| Direzione | Capitolo |
|-----------|---------|
| **Precedente** | [Capitolo 5: Multi-agente](../chapter-05-multi-agent/README.md) |
| **Successivo** | [Capitolo 7: Risoluzione dei problemi](../chapter-07-troubleshooting/README.md) |

---

## 📖 Risorse correlate

- [Guida alla configurazione](../chapter-03-configuration/configuration.md)
- [Guida alla distribuzione](../chapter-04-infrastructure/deployment-guide.md)
- [Problemi comuni](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->