# Dev Containers e GitHub Codespaces per azd

**Navigazione del capitolo:**
- **📚 Home del corso**: [AZD per principianti](../../README.md)
- **📖 Capitolo corrente**: Capitolo 1 - Fondamenti e avvio rapido
- **⬅️ Precedente**: [Usa la tua app](bring-your-own-app.md)
- **🚀 Capitolo successivo**: [Capitolo 2: sviluppo basato sull'IA](../chapter-02-ai-development/README.md)

> Data di riferimento per la revisione dei comandi e della configurazione: `azd 1.37.2` (novembre 2026). La creazione dei container e le distribuzioni in Azure non sono state eseguite nell'ambito di questa revisione.

## Introduzione

Installare azd, il runtime del linguaggio giusto, Docker e l'interfaccia della riga di comando di Azure su ogni macchina è una seccatura ed è il motivo principale per cui un tutorial che «funziona sul mio computer» non funziona per qualcun altro. Un **container di sviluppo** risolve il problema descrivendo l'intera toolchain in un file. Chiunque apra il progetto in VS Code o GitHub Codespaces ottiene esattamente lo stesso ambiente, con azd già installato. Questa lezione mostra come aggiungerne uno.

## Obiettivi di apprendimento

Al termine di questa lezione, sarai in grado di:
- Capire cos'è un container di sviluppo e perché è utile con azd
- Aggiungere un `.devcontainer/devcontainer.json` a un progetto
- Includere azd, l'interfaccia della riga di comando di Azure e Docker tramite le *funzionalità*
- Aprire il progetto in GitHub Codespaces o VS Code

## Risultati di apprendimento

Al termine di questa lezione, sarai in grado di:
- Creare un `devcontainer.json` per un progetto azd
- Aggiungere azd e gli strumenti di Azure senza installazioni manuali
- Eseguire `azd up` da un container o da un Codespace

---

## Cos'è un container di sviluppo?

Un container di sviluppo è un ambiente di sviluppo basato su Docker, definito da un `.devcontainer/devcontainer.json` file nel tuo repository. Quando apri il progetto:

- **VS Code** (con l'estensione Dev Containers) crea il container e vi si collega.
- **GitHub Codespaces** crea lo stesso container nel cloud e fornisce un editor accessibile dal browser.

In entrambi i casi, ogni collaboratore dispone degli stessi strumenti: niente indagini per scoprire se hai installato azd.

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## Passaggio 1: crea il file devcontainer

Crea `.devcontainer/devcontainer.json` nella cartella principale del progetto:

```json
{
  "name": "azd-project",
  "image": "mcr.microsoft.com/devcontainers/base:bookworm",
  "features": {
    "ghcr.io/devcontainers/features/azure-cli:1": {},
    "ghcr.io/azure/azure-dev/azd:0": { "version": "1.40.2" },
    "ghcr.io/devcontainers/features/docker-in-docker:2": {},
    "ghcr.io/devcontainers/features/node:1": {}
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-azuretools.azure-dev",
        "ms-azuretools.vscode-bicep"
      ]
    }
  },
  "forwardPorts": [3000],
  "postCreateCommand": "azd version"
}
```

A cosa serve ogni parte:

| Chiave | Scopo |
|-----|---------|
| `image` | Il sistema operativo di base del container |
| `features` | Programmi di installazione preconfigurati, in questo caso: interfaccia della riga di comando di Azure, **azd**, Docker e Node.js |
| `customizations.vscode.extensions` | Installa automaticamente le estensioni di VS Code per azd e Bicep |
| `forwardPorts` | Rende accessibile dal browser la porta della tua app |
| `postCreateCommand` | Viene eseguito una volta creato il container (in questo caso, un controllo di funzionamento) |

> La versione della funzionalità (`azd:0`) e la versione dell'interfaccia della riga di comando installata sono diverse. Imposta l'opzione della funzionalità `version` su `"1.40.2"` per fissare la versione dell'interfaccia della riga di comando; non usare una versione dell'interfaccia come tag della funzionalità. Questo valore fissato è stato aggiornato il 10 dicembre 2026; la revisione di novembre riportata sopra resta un dato storico.

Il repository del corso usa l'immagine di sviluppo pubblicata per Python 3.15/Debian Bookworm
e Node.js 26 LTS. Le immagini dell'applicazione sono state testate separatamente; questo
non certifica una compilazione completa di Codespaces o delle funzionalità Dev Containers.

---

## Passaggio 2: abbina la funzionalità al linguaggio della tua app

Sostituisci la funzionalità `node` con quella usata dalla tua app:

```jsonc
// Python project
"ghcr.io/devcontainers/features/python:1": {},

// .NET project
"ghcr.io/devcontainers/features/dotnet:2": {},

// Java project
"ghcr.io/devcontainers/features/java:1": {},

// Go project
"ghcr.io/devcontainers/features/go:1": {}
```

Mantieni `docker-in-docker` quando crei immagini in locale. Una compilazione ACR remota configurata (`docker.remoteBuild: true`) è un'alternativa; il tipo di host, da solo, non richiede sempre Docker in locale.

---

## Passaggio 3: aprilo

**In VS Code:**
1. Installa l'estensione **Dev Containers** .
2. Apri la cartella del progetto.
3. Fai clic su **Riapri nel container** quando richiesto (oppure esegui *Dev Containers: Riapri nel container*).

**In GitHub Codespaces:**
1. Invia il repository a GitHub.
2. Fai clic su **Code → Codespaces → Create codespace on main**.
3. Attendi che il container venga creato: azd sarà pronto nel terminale.

Se il comando post-creazione del repository non riesce a scaricare i pacchetti Python a causa
di un errore durante la negoziazione TLS, controlla prima la rete e le indicazioni della tua organizzazione.
Se ti fidi del mirror pubblico PyPI di Tsinghua e sei autorizzato a usarlo, puoi
riprovare una volta il comando nel terminale del container senza modificare la configurazione
del container:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

In questo modo le richieste dei pacchetti vengono inviate a quel mirror di terze parti, mantenendo
attiva la verifica TLS. È una soluzione alternativa facoltativa, non un requisito.

---

## Passaggio 4: distribuisci dall'interno del container

azd è preinstallato nel container, quindi il normale flusso di lavoro funziona senza modifiche:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **Perché `--use-device-code`?** In un container remoto o in un Codespace non c'è un browser locale a cui reindirizzare, quindi l'accesso con codice del dispositivo è il metodo più affidabile. Per completare l'accesso, dovrai inserire un codice in una scheda del browser.

---

## Problemi comuni

| Problema | Soluzione |
|---------|-----|
| `azd up` impossibile creare un'immagine | Aggiungi la `docker-in-docker` funzionalità |
| L'accesso tramite browser si blocca in Codespaces | Usa `azd auth login --use-device-code` |
| Gli strumenti variano da un membro del team all'altro | Fissa la versione dell'interfaccia della riga di comando tramite l'opzione della funzionalità azd `version` e fissa le versioni dei runtime dei linguaggi |
| L'app non è raggiungibile nel browser | Aggiungi la porta a `forwardPorts` |

---

## Riepilogo

- Un container di sviluppo rende riproducibile per tutti la toolchain di azd.
- Aggiungi azd, l'interfaccia della riga di comando di Azure e Docker tramite le funzionalità Dev Container *funzionalità*.
- Scegli la funzionalità per il linguaggio adatta alla tua app e mantieni `docker-in-docker` per gli host container.
- Usa l'accesso con codice del dispositivo quando lavori in Codespaces.

---

## 🔗 Navigazione

| Direzione | Risorsa |
|-----------|----------|
| **Precedente** | [Usa la tua app](bring-your-own-app.md) |
| **Home del capitolo** | [Capitolo 1: Fondamenti e avvio rapido](README.md) |
| **Capitolo successivo** | [Capitolo 2: sviluppo basato sull'IA](../chapter-02-ai-development/README.md) |

## 📖 Risorse correlate

- [Installazione e configurazione](installation.md)
- [Promemoria dei comandi](../../resources/cheat-sheet.md)
- [Specifiche ufficiali di Dev Containers](https://containers.dev/)
- [Funzionalità Dev Container di azd](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->