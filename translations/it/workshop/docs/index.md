# Workshop AZD per sviluppatori di IA

> Indicazioni sulle fonti verificate rispetto ad AZD 1.37.2 il 4 novembre 2026. Gli screenshot sono a scopo illustrativo; la disponibilità dei servizi, le etichette del portale e le impostazioni predefinite dei modelli possono cambiare.

> [!IMPORTANT]  
> **Questo workshop include una guida che puoi visualizzare in anteprima nel browser locale. Per iniziare, apri il repository in GitHub Codespaces, in un contenitore di sviluppo o in una copia locale con MkDocs installato; poi attendi che nel terminale di VS Code sia attiva una sessione e digita:**  
> Dalla radice del repository del corso, installa `requirements-dev.txt`e poi esegui `python -m mkdocs serve --config-file workshop/mkdocs.yml` in primo piano.
> **Dovresti vedere una finestra di dialogo a comparsa che ti invita ad aprire la pagina di anteprima in un browser.**

Benvenuti al workshop pratico per imparare Azure Developer CLI (AZD) con particolare attenzione alla distribuzione di applicazioni di IA. Questo workshop ti aiuterà ad acquisire una comprensione pratica dei modelli AZD in 3 passaggi:

1. **Esplorazione** - trova il modello più adatto a te.
1. **Distribuzione** - distribuisci e verifica che funzioni
1. **Personalizzazione** - modifica e itera per renderlo tuo!

Durante il workshop, scoprirai anche strumenti e flussi di lavoro fondamentali per gli sviluppatori, che ti aiuteranno a semplificare l'intero percorso di sviluppo.

| | | 
|:---|:---|
| **📚 Pagina iniziale del corso**| [AZD per principianti](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md)|
| **📖 Documentazione** | [Inizia con i modelli di IA](https://learn.microsoft.com/en-us/azure/ai-foundry/how-to/develop/ai-template-get-started)|
| **🛠Modelli di IA** | [Modelli di Microsoft Foundry](https://ai.azure.com/templates) |
|**🚀 Prossimi passaggi** | [Mettiti alla prova](instructions/7-Wrap-up.md#4-workshop-challenge) |
| | |

## Panoramica del workshop

**Durata:** 3-4 ore  
**Livello:** Da principiante a intermedio  
**Prerequisiti:** Familiarità con Azure, i concetti di IA, VS Code e gli strumenti da riga di comando.

Questo è un workshop pratico in cui impari facendo. Dopo aver completato gli esercizi, ti consigliamo di consultare il programma AZD per principianti per proseguire il tuo percorso di apprendimento sulle best practice di sicurezza e produttività.

| Tempo| Modulo  | Obiettivo |
|:---|:---|:---|
| 15 min | Introduzione | Definire il contesto e comprendere gli obiettivi |
| 30 min | Selezionare un modello di IA | Esplorare le opzioni e scegliere un modello iniziale | 
| 30 min | Convalidare il modello di IA | Distribuire la soluzione predefinita in Azure |
| 30 min | Analizzare la struttura del modello di IA | Esplorare la struttura e la configurazione |
| 30 min | Configurare il modello di IA | Attivare e provare le funzionalità disponibili |
| 30 min | Personalizzare il modello di IA | Adattare il modello alle proprie esigenze |
| 30 min | Rimuovere l'infrastruttura | Pulire e rilasciare le risorse |
| 15 min | Conclusione e prossimi passaggi | Risorse di apprendimento, sfida del workshop |
| | |

## Cosa imparerai

Considera il modello AZD come un ambiente di apprendimento in cui esplorare diverse funzionalità e strumenti per lo sviluppo end-to-end su Microsoft Foundry. Al termine di questo workshop, dovresti avere una comprensione intuitiva dei vari strumenti e concetti in questo ambito.

| Concetto  | Obiettivo |
|:---|:---|
| **Azure Developer CLI** | Comprendere i comandi e i flussi di lavoro dello strumento|
| **Modelli AZD**| Comprendere la struttura e la configurazione del progetto|
| **Agente Azure AI**| Effettuare il provisioning e distribuire un progetto Microsoft Foundry  |
| **Azure AI Search**| Abilitare l'ingegneria del contesto con gli agenti |
| **Osservabilità**| Esplorare tracce, monitoraggio e valutazioni |
| **Red teaming**| Esplorare i test avversari e le misure di mitigazione |
| | |

## Moduli del workshop

Pronto per iniziare? Segui i moduli del workshop:

- [Modulo 1: Selezionare un modello di IA](instructions/1-Select-AI-Template.md)
- [Modulo 2: Convalidare il modello di IA](instructions/2-Validate-AI-Template.md) 
- [Modulo 3: Analizzare la struttura del modello di IA](instructions/3-Deconstruct-AI-Template.md)
- [Modulo 4: Configurare il modello di IA](instructions/4-Configure-AI-Template.md)
- [Modulo 5: Personalizzare il modello di IA](instructions/5-Customize-AI-Template.md)
- [Modulo 6: Rimuovere l'infrastruttura](instructions/6-Teardown-Infrastructure.md)
- [Modulo 7: Conclusione e prossimi passaggi](instructions/7-Wrap-up.md)

## Hai un feedback?

Apri una segnalazione in questo repository (con il tag `Workshop`) oppure unisciti a noi su [Discord](https://aka.ms/foundry/discord) e scrivi nel nostro `#get-help` canale

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->