# Atelier AZD pentru dezvoltatori AI

> Ghidul sursei a fost revizuit în raport cu AZD 1.37.2 la 4 noiembrie 2026. Capturile de ecran sunt ilustrative; disponibilitatea serviciilor, etichetele din portal și valorile implicite ale șabloanelor se pot modifica.

> [!IMPORTANT]  
> **Acest atelier include un ghid pe care îl poți previzualiza în browserul local. Pentru a începe, deschide depozitul în GitHub Codespaces, într-un container de dezvoltare sau într-o clonă locală cu MkDocs instalat — apoi așteaptă până când vezi un terminal VS Code activ și tastează:**  
> Din rădăcina depozitului cursului, instalează `requirements-dev.txt`, apoi rulează `python -m mkdocs serve --config-file workshop/mkdocs.yml` în prim-plan.
> **Ar trebui să apară o fereastră pop-up care îți oferă opțiunea de a deschide pagina de previzualizare într-un browser.**

Bun venit la atelierul practic de învățare a Azure Developer CLI (AZD), axat pe implementarea aplicațiilor AI. Acest atelier te ajută să dobândești o înțelegere aplicată a șabloanelor AZD în 3 pași:

1. **Descoperire** - găsește șablonul potrivit pentru tine.
1. **Implementare** - implementează soluția și verifică dacă funcționează
1. **Personalizare** - modifică și iterează pentru a o face să fie a ta!

Pe parcursul acestui atelier, vei face cunoștință și cu instrumentele și fluxurile de lucru esențiale pentru dezvoltatori, care te vor ajuta să-ți eficientizezi întregul parcurs de dezvoltare.

| | | 
|:---|:---|
| **📚 Pagina principală a cursului**| [AZD pentru începători](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md)|
| **📖 Documentație** | [Începe cu șabloanele AI](https://learn.microsoft.com/en-us/azure/ai-foundry/how-to/develop/ai-template-get-started)|
| **🛠️Șabloane AI** | [Șabloane Microsoft Foundry](https://ai.azure.com/templates) |
|**🚀 Pașii următori** | [Acceptă provocarea](instructions/7-Wrap-up.md#4-workshop-challenge) |
| | |

## Prezentarea generală a atelierului

**Durată:** 3-4 ore  
**Nivel:** Începător spre intermediar  
**Cerințe preliminare:** Familiaritate cu Azure, conceptele AI, VS Code și instrumentele de linie de comandă.

Acesta este un atelier practic în care înveți exersând. După ce finalizezi exercițiile, îți recomandăm să parcurgi programa AZD pentru începători, pentru a-ți continua parcursul de învățare privind cele mai bune practici de securitate și productivitate.

| Durată| Modul  | Obiectiv |
|:---|:---|:---|
| 15 min | Introducere | Prezintă contextul și înțelege obiectivele |
| 30 min | Selectarea șablonului AI | Explorează opțiunile și alege un șablon de pornire | 
| 30 min | Validarea șablonului AI | Implementează soluția implicită în Azure |
| 30 min | Analizarea șablonului AI | Explorează structura și configurația |
| 30 min | Configurarea șablonului AI | Activează și încearcă funcțiile disponibile |
| 30 min | Personalizarea șablonului AI | Adaptează șablonul la nevoile tale |
| 30 min | Dezafectarea infrastructurii | Curăță și eliberează resursele |
| 15 min | Concluzii și pașii următori | Resurse de învățare, provocarea atelierului |
| | |

## Ce vei învăța

Gândește-te la șablonul AZD ca la un mediu de testare pentru învățare, în care poți explora diverse capacități și instrumente pentru dezvoltarea completă pe Microsoft Foundry. La sfârșitul acestui atelier, ar trebui să ai o înțelegere intuitivă a diverselor instrumente și concepte din acest context.

| Concept  | Obiectiv |
|:---|:---|
| **Azure Developer CLI** | Înțelege comenzile și fluxurile de lucru ale instrumentului|
| **Șabloane AZD**| Înțelege structura proiectului și configurația|
| **Agent Azure AI**| Furnizează și implementează un proiect Microsoft Foundry  |
| **Azure AI Search**| Activează ingineria contextului cu agenți |
| **Observabilitate**| Explorează urmărirea, monitorizarea și evaluările |
| **Red teaming**| Explorează testarea adversarială și măsurile de atenuare |
| | |

## Modulele atelierului

Ești gata să începi? Parcurge modulele atelierului:

- [Modulul 1: Selectarea șablonului AI](instructions/1-Select-AI-Template.md)
- [Modulul 2: Validarea șablonului AI](instructions/2-Validate-AI-Template.md) 
- [Modulul 3: Analizarea șablonului AI](instructions/3-Deconstruct-AI-Template.md)
- [Modulul 4: Configurarea șablonului AI](instructions/4-Configure-AI-Template.md)
- [Modulul 5: Personalizarea șablonului AI](instructions/5-Customize-AI-Template.md)
- [Modulul 6: Dezafectarea infrastructurii](instructions/6-Teardown-Infrastructure.md)
- [Modulul 7: Concluzii și pașii următori](instructions/7-Wrap-up.md)

## Ai feedback?

Deschide o problemă în acest depozit (eticheteaz-o cu `Workshop`) sau alătură-te nouă pe [Discord](https://aka.ms/foundry/discord) și postează pe canalul `#get-help`

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->