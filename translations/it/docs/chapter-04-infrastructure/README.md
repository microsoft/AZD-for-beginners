# Capitolo 4: Infrastructure as Code e distribuzione

**📚 Corso**: [AZD per principianti](../../README.md) | **⏱️ Durata**: 2-3 ore di lettura; prevedi tempo aggiuntivo per gli esercizi di distribuzione | **⭐ Complessità**: Intermedio

---

## Panoramica

Questo capitolo tratta i pattern di Infrastructure as Code (IaC) con modelli Bicep, provisioning delle risorse e strategie di distribuzione con Azure Developer CLI.

> **Ambito della revisione:** I comandi del capitolo sono stati verificati rispetto a `azd 1.37.2` a novembre.
> La convalida separata [del campione di dicembre](../../examples/VALIDATION.md) utilizza
> `azd 1.40.2` e include controlli selezionati su Azure live, non tutti i frammenti delle lezioni.

## Obiettivi di apprendimento

Al termine di questo capitolo, sarai in grado di:
- Comprendere la struttura e la sintassi dei modelli Bicep
- Eseguire il provisioning delle risorse di Azure con `azd provision`
- Distribuire applicazioni con `azd deploy`
- Implementare strategie di distribuzione blue-green e rolling

---

## 📚 Lezioni

| # | Lezione | Descrizione | Durata |
|---|--------|-------------|------|
| 1 | [Provisioning delle risorse](provisioning.md) | Gestione delle risorse di Azure con AZD | 45 min |
| 2 | [Guida alla distribuzione](deployment-guide.md) | Strategie di distribuzione delle applicazioni | 45 min |
| 3 | [Creazione di un modello personalizzato](custom-templates.md) | Creare e pubblicare modelli azd riutilizzabili | 30 min |

---

## 🚀 Avvio rapido

Dalla directory radice del repository, usa l'esempio Flask mantenuto con Docker in esecuzione.
Esegui prima l'anteprima, quindi effettua il provisioning e la distribuzione solo nell'ambiente di apprendimento scelto.

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new infrastructure-practice

# Preview what will be created
azd provision --preview

# Provision infrastructure only
azd provision

# Deploy code only
azd deploy

# Verify the application, not just provisioning
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

In alternativa, `azd up` combina il provisioning e la distribuzione; non eseguirlo come
un passaggio obbligatorio aggiuntivo. Dopo la verifica, esamina `azd down` e conferma
la rimozione delle risorse dell'ambiente selezionato.

---

## 📁 Struttura del progetto AZD

```
my-project/
├── azure.yaml            # ← Project definition
├── infra/                # ← Infrastructure as Code
│   ├── main.bicep        # Entry point
│   ├── main.parameters.json
│   └── modules/          # Reusable components
│       ├── web.bicep
│       └── database.bicep
└── src/                  # Application code
    └── api/
```

---

## 🔧 Comandi essenziali

| Comando | Descrizione |
|---------|-------------|
| `azd init` | Inizializzare il progetto |
| `azd provision` | Creare le risorse di Azure |
| `azd deploy` | Distribuire il codice dell'applicazione |
| `azd up` | provisioning + distribuzione |
| `azd down` | Esaminare ed eliminare le risorse gestite dell'ambiente selezionato |

---

## 🔗 Navigazione

| Direzione | Capitolo |
|-----------|---------|
| **Precedente** | [Capitolo 3: Configurazione](../chapter-03-configuration/README.md) |
| **Successivo** | [Capitolo 5: Soluzioni multi-agente](../chapter-05-multi-agent/README.md) |

---

## 📖 Risorse correlate

- [Controlli pre-distribuzione](../chapter-06-pre-deployment/README.md)
- [Esempi di Container App](../../examples/container-app/README.md)
- [Esempio di app con database](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->