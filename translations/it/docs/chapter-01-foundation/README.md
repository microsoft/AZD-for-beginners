# Capitolo 1: Fondamenti e avvio rapido

**📚 Corso**: [AZD per principianti](../../README.md) | **⏱Durata**: 75-120 minuti, compreso il primo deployment; gli esercizi aggiuntivi richiedono più tempo | **⭐ Complessità**: Principiante

---

## Panoramica

Questo capitolo introduce Azure Developer CLI (azd) e i suoi concetti fondamentali. Imparerai i concetti chiave, installerai gli strumenti e distribuirai la tua prima applicazione in Azure.

> **Ambito della revisione:** I comandi del capitolo sono stati verificati rispetto a `azd 1.37.2` a novembre.
> La convalida separata degli esempi di [dicembre](../../examples/VALIDATION.md) utilizza
> `azd 1.40.2` e include controlli selezionati e live su Azure, non tutti i frammenti delle lezioni.

## Obiettivi di apprendimento

Al termine di questo capitolo, sarai in grado di:
- Capire cos'è Azure Developer CLI e in che cosa differisce da Azure CLI
- Installare e configurare AZD sulla tua piattaforma
- Distribuire la tua prima applicazione in Azure con `azd up`
- Pulire le risorse con `azd down`

---

## 📚 Lezioni

| # | Lezione | Descrizione | Durata |
|---|--------|-------------|------|
| 1 | [Fondamenti di AZD](azd-basics.md) | Concetti fondamentali, terminologia e struttura del progetto | 15 min |
| 2 | [Installazione e configurazione](installation.md) | Guide all'installazione specifiche per piattaforma | 10 min |
| 3 | [Il tuo primo progetto](first-project.md) | Pratica: distribuisci un'app web in Azure | 20 min |
| 4 | [Usa la tua app](bring-your-own-app.md) | Aggiungi azd a un progetto esistente | 15 min |
| 5 | [Dev Container e Codespaces](dev-containers.md) | Ambienti azd riproducibili con dev container | 15 min |

---

## ✅ Inizia qui: verifica la configurazione

Prima di iniziare, verifica che il tuo computer sia pronto per il modello del Capitolo 1:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Se lo script segnala strumenti mancanti, installali prima di continuare con il capitolo.

---

## 🚀 Avvio rapido

Esegui questi comandi Bash dalla directory principale del repository, con Docker in esecuzione. Usa l'esempio Flask locale
mantenuto; i vecchi modelli todo sono archiviati.

```bash
# Check installation
azd version

# Authenticate for AZD
# Optional: az login if you plan to run Azure CLI commands directly
azd auth login

# Review and deploy the local sample
cd examples/container-app/simple-flask-api
azd up

# Verify before cleanup
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"

# Review the selected environment before confirming removal
azd down
```

Risposta di stato prevista: HTTP 200 con `"status": "healthy"`. Segui la
[guida dell'esempio](../../../../examples/container-app/simple-flask-api) per i controlli CRUD.
Verifica la rimozione delle risorse in Azure; non usare force o purge come opzione predefinita.

---

## ✅ Criteri di riuscita

Al termine di questo capitolo, dovresti essere in grado di:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 Navigazione

| Direzione | Capitolo |
|-----------|---------|
| **Successivo** | [Capitolo 2: Sviluppo AI-first](../chapter-02-ai-development/README.md) |
| **Vai a** | [Capitolo 3: Configurazione](../chapter-03-configuration/README.md) |

---

## 📖 Risorse correlate

- [Promemoria dei comandi](../../resources/cheat-sheet.md)
- [Domande frequenti](../../resources/faq.md)
- [Glossario](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->