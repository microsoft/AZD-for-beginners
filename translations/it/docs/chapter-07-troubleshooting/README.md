# Capitolo 7: Risoluzione dei problemi e debug

**📚 Corso**: [AZD For Beginners](../../README.md) | **⏱️ Durata**: 1-1,5 ore | **⭐ Complessità**: Intermedio

---

## Panoramica

Questo capitolo ti aiuta a diagnosticare e risolvere i problemi più comuni durante l'utilizzo di Azure Developer CLI, dagli errori di distribuzione ai problemi specifici dell'IA.

> **Ambito della revisione:** Le indicazioni sui comandi del capitolo sono state verificate rispetto a `azd 1.37.2`
> a novembre. La [convalida separata degli esempi di dicembre](../../examples/VALIDATION.md)
> utilizza `azd 1.40.2` e registra gli errori e i limiti effettivi dei servizi.
> Sostituisci i nomi e gli ID di risorse di esempio; non pubblicare mai dati diagnostici privati non anonimizzati.

## Obiettivi di apprendimento

Al termine di questo capitolo, sarai in grado di:
- Diagnosticare gli errori di distribuzione più comuni di AZD
- Eseguire il debug dei problemi di autenticazione e autorizzazione
- Risolvere i problemi di connettività dei servizi di IA
- Usare il portale di Azure e l'interfaccia della riga di comando per la risoluzione dei problemi

---

## 📚 Lezioni

| # | Lezione | Descrizione | Durata |
|---|--------|-------------|------|
| 1 | [Problemi comuni](common-issues.md) | Problemi riscontrati di frequente | 30 min |
| 2 | [Guida al debug](debugging.md) | Strategie di debug passo passo | 45 min |
| 3 | [Risoluzione dei problemi dell'IA](ai-troubleshooting.md) | Problemi specifici dell'IA | 30 min |

---

## 🚨 Soluzioni rapide

### Problemi di autenticazione
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### Errori di provisioning
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### Conflitti tra risorse
Esamina prima la risorsa esistente e gli errori di distribuzione. Non eliminare un ambiente condiviso o di produzione per risolvere un conflitto di nomi. Per un **nuovo ambiente temporaneo**, usa un nome univoco:

```bash
azd env new different-name
azd up
```

### Quota superata
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

La modifica di `AZURE_LOCATION` non sposta le risorse esistenti e può causare conflitti di località durante una nuova distribuzione.

---

## 📋 Riferimento ai codici di errore

| Errore | Causa | Soluzione |
|-------|-------|----------|
| `AuthenticationError` | Accesso non effettuato | `azd auth login` |
| `ResourceNotFound` | Risorsa mancante | Controlla i nomi delle risorse |
| `QuotaExceeded` | Limiti della sottoscrizione | Richiedi un aumento della quota |
| `InvalidTemplate` | Errore di sintassi Bicep | `az bicep build` |
| `Conflict` | La risorsa esiste già | Usa un nuovo nome o elimina la risorsa |
| `Forbidden` | Autorizzazioni insufficienti | Controlla i ruoli RBAC |

---

## 🔄 Reimpostazione e ripristino

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

La reimpostazione completa elimina i dati e può modificare gli endpoint. Esegui prima un backup e controlla le richieste di conferma interattive prima di eliminare. `--force --purge` è appropriato solo per ambienti temporanei quando si intende procedere con un'eliminazione irreversibile.

---

## 🔗 Navigazione

| Direzione | Capitolo |
|-----------|---------|
| **Precedente** | [Capitolo 6: Preparazione alla distribuzione](../chapter-06-pre-deployment/README.md) |
| **Successivo** | [Capitolo 8: Produzione](../chapter-08-production/README.md) |

---

## 📖 Risorse correlate

- [Controlli prima della distribuzione](../chapter-06-pre-deployment/preflight-checks.md)
- [Guida alla configurazione](../chapter-03-configuration/configuration.md)
- [Segnalazioni GitHub di AZD](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->