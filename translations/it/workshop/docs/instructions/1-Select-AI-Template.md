# 1. Seleziona un modello

> [!TIP]
> **Al termine di questo modulo sarai in grado di:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. Un'analogia con la costruzione

Creare da zero un'applicazione AI moderna, pronta per le aziende _può sembrare scoraggiante_ . È un po' come costruire da soli una casa nuova, mattone dopo mattone. Sì, si può fare! Ma non è il modo più efficace per ottenere il risultato desiderato! 

Invece, spesso partiamo da un _progetto di riferimento_, e collaboriamo con un architetto per adattarlo alle nostre esigenze personali. Ed è proprio questo l'approccio da adottare per creare applicazioni intelligenti. Per prima cosa, individua un'architettura di riferimento adatta al tuo problema. Poi collabora con un architetto di soluzioni per personalizzare e sviluppare la soluzione per il tuo scenario specifico.

Ma dove possiamo trovare questi progetti di riferimento? E come possiamo trovare un architetto disposto a insegnarci a personalizzare e distribuire autonomamente questi progetti? In questo workshop risponderemo a queste domande presentandoti tre tecnologie:

1. [Azure Developer CLI](https://aka.ms/azd) : uno strumento open source che accelera il percorso di sviluppo, dallo sviluppo locale (compilazione) alla distribuzione nel cloud (rilascio).
1. [Microsoft Foundry Templates](https://ai.azure.com/templates) : repository open source standardizzati che contengono codice di esempio, infrastruttura e file di configurazione per distribuire un'architettura di soluzioni AI.
1. [Modalità agente di GitHub Copilot](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) : un agente di programmazione basato sulle conoscenze di Azure, che può guidarci nell'esplorazione della codebase e nell'apportare modifiche usando il linguaggio naturale.

Con questi strumenti a disposizione, possiamo _individuare_ il modello giusto, _distribuirlo_ per verificarne il funzionamento e _personalizzarlo_ in base ai nostri scenari specifici. Iniziamo e scopriamo come funzionano.


---

## 2. Azure Developer CLI

Azure Developer CLI [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (ossia `azd`) è uno strumento open source da riga di comando che può accelerare il percorso dal codice al cloud grazie a una serie di comandi intuitivi per gli sviluppatori, che funzionano in modo coerente in tutti gli ambienti IDE (di sviluppo) e CI/e CD (DevOps) .

Con `azd`, il percorso di distribuzione può essere semplice quanto:

- `azd init` Inizializzare un nuovo progetto AI a partire da un modello AZD esistente.
- `azd up` Effettuare il provisioning dell'infrastruttura e distribuire l'applicazione in un unico passaggio.
- `azd monitor` Ottenere monitoraggio e diagnostica in tempo reale per l'applicazione distribuita.
- `azd pipeline config` Configurare pipeline CI/e CD per automatizzare la distribuzione in Azure.

**🎯 | ESERCIZIO**: <br/> Esplora lo `azd` strumento da riga di comando nel tuo ambiente di workshop attuale. Potrebbe trattarsi di GitHub Codespaces, di un dev container o di una copia locale con i prerequisiti installati. Inizia digitando questo comando per scoprire cosa può fare lo strumento:

```bash title="" linenums="0"
azd help
```

![Flow](../../../../../translated_images/it/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. Il modello AZD

Per `azd` riuscirci, deve conoscere l'infrastruttura di cui effettuare il provisioning, le impostazioni di configurazione da applicare e l'applicazione da distribuire. È qui che entrano in gioco i [modelli AZD](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp) . 

I modelli AZD sono repository open source che combinano codice di esempio con i file di infrastruttura e configurazione necessari per distribuire l'architettura della soluzione.
Utilizzando un approccio _Infrastructure-as-Code_ (IaC) , consentono di tenere sotto controllo le versioni delle definizioni delle risorse e delle impostazioni di configurazione dei modelli (proprio come il codice sorgente dell'app) , creando flussi di lavoro riutilizzabili e coerenti per tutti gli utenti del progetto.

Quando crei o riutilizzi un modello AZD per _il tuo_ scenario, considera queste domande:

1. Che cosa stai creando? → Esiste un modello con codice iniziale per questo scenario?
1. Qual è l'architettura della tua soluzione? → Esiste un modello con le risorse necessarie?
1. Come viene distribuita la tua soluzione? → Valuta `azd deploy` gli hook di pre-/e post-elaborazione!!
1. Come puoi ottimizzarla ulteriormente? → Valuta il monitoraggio integrato e le pipeline di automazione!

**🎯 | ESERCIZIO**: <br/> 
Visita la [raccolta Awesome AZD](https://azure.github.io/awesome-azd/) e usa i filtri per esplorare gli oltre 250 modelli attualmente disponibili. Prova a trovarne uno adatto ai _tuoi_ requisiti dello scenario.

![Codice](../../../../../translated_images/it/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. Modelli di app AI

Per le applicazioni basate sull'AI, Microsoft offre modelli specializzati con **Microsoft Foundry** e **Foundry Agents**. . Questi modelli accelerano il percorso verso la creazione di applicazioni intelligenti pronte per la produzione.

### Modelli di Microsoft Foundry e Foundry Agents

Seleziona un modello qui sotto da distribuire. Ogni modello è disponibile su [Awesome AZD](https://azure.github.io/awesome-azd/) e può essere inizializzato con un unico comando.

| Modello | Descrizione | Comando di distribuzione |
|----------|-------------|----------------|
| **[Chat AI con RAG](https://github.com/Azure-Samples/azure-search-openai-demo)** | Applicazione di chat basata sulla ricerca | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[Inizia a usare gli agenti AI](https://github.com/Azure-Samples/get-started-with-ai-agents)** | Applicazione di chat basata su agenti; usata in tutto questo workshop | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[Inizia a usare la chat AI](https://github.com/Azure-Samples/get-started-with-ai-chat)** | Applicazione di chat AI di base | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

Queste sono alternative: inizializza **un** modello in una directory vuota dedicata. L'elemento finale `.` seleziona quella directory; nelle versioni attuali di AZD, omettendolo viene creata una sottodirectory con il nome del modello. L'inizializzazione scarica un progetto; `azd up` esegue la distribuzione a pagamento dopo che avrai verificato i prerequisiti, le risorse, la disponibilità nella regione e la quota.

### Avvio rapido

1. **Esplora i modelli**: Visita [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) e filtra per `AI`, `Agents`, oppure `Microsoft Foundry`
2. **Seleziona il modello**: Scegline uno adatto al tuo caso d'uso
3. **Inizializza**: Esegui il comando `azd init` relativo al modello scelto
4. **Distribuisci**: Esegui `azd up` per effettuare il provisioning e la distribuzione

**🎯 | ESERCIZIO**: <br/>
Seleziona uno dei modelli qui sopra in base al tuo scenario:

- **Per continuare questo workshop?** → Scegli **Inizia a usare gli agenti AI**
- **Per creare una chat basata sulla ricerca?** → Esplora **Chat AI con RAG** separatamente
- **Ti serve un'altra architettura?** → Cerca nella raccolta e verifica il repository effettivo, lo stato dell'implementazione e i prerequisiti

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **Esplora altri modelli**
> La [raccolta Awesome AZD](https://azure.github.io/awesome-azd/) contiene oltre 250 modelli. Usa i filtri per trovare modelli che soddisfino i tuoi requisiti specifici relativi a linguaggio, framework e servizi Azure.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->