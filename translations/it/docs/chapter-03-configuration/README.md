# Capitolo 3: Configurazione e autenticazione

**📚 Corso**: [AZD per principianti](../../README.md) | **⏱️ Durata**: 90-150 minuti, inclusa la pratica di integrazione | **⭐ Complessità**: Intermedio

---

## Panoramica

Questo capitolo tratta la configurazione degli ambienti, i modelli di autenticazione e le procedure consigliate per la sicurezza nelle distribuzioni con Azure Developer CLI.

> **Ambito della revisione:** I comandi del capitolo sono stati verificati rispetto a `azd 1.37.2` a novembre.
> La verifica separata [dei campioni di dicembre](../../examples/VALIDATION.md) utilizza
> `azd 1.40.2` e include controlli selezionati su Azure live, non ogni frammento delle lezioni.

## Obiettivi di apprendimento

Completando questo capitolo, sarai in grado di:
- Padroneggiare la gerarchia di configurazione di AZD
- Gestire più ambienti (sviluppo, staging, produzione)
- Implementare un'autenticazione sicura con identità gestite
- Configurare impostazioni specifiche per l'ambiente

---

## 📚 Lezioni

| # | Lezione | Descrizione | Durata |
|---|--------|-------------|------|
| 1 | [Guida alla configurazione](configuration.md) | Configurazione e gestione degli ambienti | 30 min |
| 2 | [Autenticazione e sicurezza](authsecurity.md) | Modelli con identità gestite e RBAC | 30 min |

---

## 🚀 Avvio rapido

Esegui dalla directory principale di un'applicazione **azd già inizializzata**, non dal repository del corso. Usa nomi di ambiente non utilizzati se questi esistono già.

```bash
# Create multiple environments
azd env new dev
azd env new staging
azd env new prod

# Switch environments
azd env select prod

# Set environment variables
azd env set AZURE_LOCATION eastus
azd env set SKU_NAME P1v3

# View configuration
azd env get-values
```

`SKU_NAME` è a scopo illustrativo: influisce sull'infrastruttura solo se il tuo modello la utilizza esplicitamente. I normali `azd env set` valori vengono salvati localmente in testo semplice; non sono una modalità sicura per archiviare segreti.

---

## 🔧 Gerarchia di configurazione

Tieni distinte tre diverse superfici di configurazione: le preferenze globali (`azd config`), la struttura del progetto (`azure.yaml`), e i valori specifici per ambiente (`azd env`). I flag sovrascrivono solo le impostazioni che supportano effettivamente; non esiste una sovrapposizione universale di variabili d'ambiente arbitrarie su `azure.yaml` o Bicep.

---

## 🔐 Procedure consigliate per la sicurezza

```bash
# Runtime managed identity must be enabled in infrastructure and granted RBAC.
# To authenticate azd itself on an Azure host with an assigned identity:
# azd auth login --managed-identity

# Check AZD authentication status
azd auth login --check-status

# Optional: verify Azure CLI context if you plan to run az commands
az account show

# Re-authenticate if needed
azd auth login

# Optional: refresh Azure CLI authentication for az commands
az login
```

---

## 🔗 Navigazione

| Direzione | Capitolo |
|-----------|---------|
| **Precedente** | [Capitolo 2: Sviluppo con l'IA](../chapter-02-ai-development/README.md) |
| **Successivo** | [Capitolo 4: Infrastruttura](../chapter-04-infrastructure/README.md) |

---

## 📖 Risorse correlate

- [Controlli pre-distribuzione](../chapter-06-pre-deployment/README.md)
- [Risoluzione dei problemi](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->