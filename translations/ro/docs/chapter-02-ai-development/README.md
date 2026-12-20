# Capitolul 2: Dezvoltare bazată pe AI

**📚 Curs**: [AZD For Beginners](../../README.md) | **⏱Durată**: 4–5 ore, inclusiv atelierul | **⭐ Complexitate**: Intermediar

---

## Prezentare generală

Acest capitol se concentrează pe implementarea aplicațiilor bazate pe AI folosind Azure Developer CLI și serviciile Microsoft Foundry. De la aplicații simple de chat cu AI la agenți inteligenți cu instrumente.

> **Actualizare Foundry GA (2026-11-09):** Pachetul `microsoft.foundry` 1.0 este [disponibil în versiunea generală](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Folosiți `azd >= 1.37.0`; evaluările necesită o instalare separată. Ghidul pentru [agentul găzduit](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) prezintă testarea locală cu Agent Inspector și implementarea codului la distanță. Aceasta este o examinare a documentației, nu o validare a unei implementări live; funcțiile opționale de previzualizare își păstrează propriul statut.

> **Dovezi din exemple (2026-12-10):** Înregistrarea de validare [azd 1.40.2](../../examples/VALIDATION.md)
> include inferență locală fără parolă prin CLI pentru chat. Aceasta nu validează
> ghidul pentru agentul găzduit, evaluările sau aplicațiile RAG externe complete pentru agenți/.

## Obiective de învățare

După parcurgerea acestui capitol, veți putea:
- Implementa aplicații AI folosind șabloane AZD predefinite
- Înțelege integrarea Microsoft Foundry cu AZD
- Instala pachetul GA și testa local un agent găzduit înainte de a-i implementa codul sursă în Foundry
- Examinați `azure.yaml`, activele de evaluare și curățarea proiectelor noi, comparativ cu cele reutilizate
- Configura și personaliza agenți AI cu instrumente
- Implementa aplicații RAG (generare augmentată prin regăsire) de informații

---

## 📚 Lecții

| # | Lecție | Descriere | Durată |
|---|--------|-------------|------|
| 1 | [Integrarea Microsoft Foundry](microsoft-foundry-integration.md) | Pachetul GA, fluxul de lucru de la agent găzduit testat local la implementarea în cloud și evaluările | 60 min |
| 2 | [Ghid pentru agenți AI](agents.md) | Implementați agenți inteligenți cu instrumente | 45 min |
| 3 | [Implementarea modelelor AI](ai-model-deployment.md) | Implementați și configurați modele AI | 30 min |
| 4 | [Atelier practic AI](ai-workshop-lab.md) | Practic: explorați un șablon și planificați conversia | 2–3 ore |

---

## 🚀 Pornire rapidă

Alegeți o opțiune într-un director nou și gol. Comanda de la final `.` inițializează directorul curent; în caz contrar, AZD poate crea un subdirector fără să schimbe directorul de lucru al shell-ului.

Pentru **fluxul de implementare a codului pentru agentul găzduit GA**, începeți cu [ghidul pas cu pas](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Sunt necesare AZD 1.37.0+, versiunea curentă uv, Python 3.13+, permisiuni Foundry și cotă pentru modele. Șabloanele complete de aplicații de mai jos sunt alternative, nu cerințe preliminare pentru acest ghid.

```bash
# Option 1: RAG Chat Application
azd init --template azure-search-openai-demo .
azd up

# Option 2: AI Agents
azd init --template get-started-with-ai-agents .
azd up

# Option 3: Quick Chat App
azd init --template openai-chat-app-quickstart .
azd up
```

---

## 🤖 Șabloane AI recomandate

| Șablon | Descriere | Servicii |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | Chat RAG cu citări | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | Agent AI cu instrumente | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Chat AI de bază | OpenAI + Container Apps |

---

## 💰 Estimarea costurilor

Acestea sunt intervale orientative, nu oferte sau plafoane; traficul modelului, SKU-urile de calcul Search/și regiunea, precum și funcțiile opționale, pot duce la costuri mai mari. Consultați informațiile actuale despre prețuri pentru exemplul ales înainte de a aloca resurse.

| Mediu | Cost lunar estimat |
|-------------|----------------------|
| Dezvoltare | $80-150 |
| Pregătire | $150-300 |
| Producție | $300-3,500+ |

**Curățare:** Examinați `azd down` înainte de confirmare: pentru un proiect Foundry nou creat, se șterg grupul de resurse și toate resursele din acesta. Pentru un proiect Foundry reutilizat, proiectul și resursele agentului rămân; urmați [instrucțiunile de curățare din ghid](microsoft-foundry-integration.md#7-clean-up-deliberately) pentru a elimina separat resursele nedorite.

---

## 🔗 Navigare

| Direcție | Capitol |
|-----------|---------|
| **Anterior** | [Capitolul 1: Fundamente](../chapter-01-foundation/README.md) |
| **Următorul** | [Capitolul 3: Configurare](../chapter-03-configuration/README.md) |
| **Treci la** | [Capitolul 8: Modele de producție](../chapter-08-production/README.md) |

---

## 📖 Resurse conexe

- [Depanarea problemelor AI](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [Practici AI pentru producție](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->