# 1. Selectați un șablon

> [!TIP]
> **La sfârșitul acestui modul, veți putea:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. O analogie cu construirea unei case

Construirea de la zero a unei aplicații AI moderne, pregătite pentru mediul enterprise, poate fi descurajantă. E puțin ca și cum ți-ai construi singur o casă nouă, cărămidă cu cărămidă. Da, se poate! Dar nu este cea mai eficientă modalitate de a obține rezultatul dorit! 

În schimb, de multe ori pornim de la un _plan de proiectare_ existent și colaborăm cu un arhitect pentru a-l adapta cerințelor noastre personale. Și aceasta este exact abordarea pe care trebuie să o adoptăm atunci când construim aplicații inteligente. Mai întâi, găsiți o arhitectură de proiectare potrivită domeniului problemei dvs. Apoi, colaborați cu un arhitect de soluții pentru a personaliza și dezvolta soluția pentru scenariul dvs. specific.

Dar unde putem găsi aceste planuri de proiectare? Și cum găsim un arhitect dispus să ne învețe cum să personalizăm și să implementăm aceste planuri pe cont propriu? În acest atelier, răspundem la aceste întrebări prezentându-vă trei tehnologii:

1. [Azure Developer CLI](https://aka.ms/azd) - un instrument open-source care accelerează parcursul dezvoltatorului, de la dezvoltarea locală (build) la implementarea în cloud (ship).
1. [Șabloane Microsoft Foundry](https://ai.azure.com/templates) - depozite open-source standardizate care conțin cod exemplu, infrastructură și fișiere de configurare pentru implementarea unei arhitecturi de soluție AI.
1. [Modul Agent GitHub Copilot](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) - un agent de programare bazat pe cunoștințe despre Azure, care ne poate îndruma în navigarea bazei de cod și efectuarea modificărilor, folosind limbaj natural.

Cu aceste instrumente la îndemână, putem acum să _descoperim_ șablonul potrivit, să-l _implementăm_ pentru a valida că funcționează și să-l _personalizăm_ pentru scenariile noastre specifice. Să începem și să aflăm cum funcționează.


---

## 2. Azure Developer CLI

[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (sau `azd`) este un instrument open-source în linie de comandă care vă poate accelera parcursul de la cod la cloud, cu un set de comenzi ușor de folosit de dezvoltatori, care funcționează consecvent în mediile IDE (dezvoltare) și CI/CD (devops).

Cu `azd`, parcursul implementării poate fi atât de simplu:

- `azd init` - Inițializează un proiect AI nou dintr-un șablon AZD existent.
- `azd up` - Asigură infrastructura și implementează aplicația într-un singur pas.
- `azd monitor` - Oferă monitorizare și diagnosticare în timp real pentru aplicația implementată.
- `azd pipeline config` - Configurează fluxuri CI/CD pentru automatizarea implementării în Azure.

**🎯 | EXERCIȚIU**: <br/> Explorați acum instrumentul în linie de comandă `azd` în mediul curent al atelierului. Acesta poate fi GitHub Codespaces, un container de dezvoltare sau o clonă locală cu cerințele preliminare instalate. Începeți prin a tasta această comandă pentru a vedea ce poate face instrumentul:

```bash title="" linenums="0"
azd help
```

![Flux](../../../../../translated_images/ro/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. Șablonul AZD

Pentru ca `azd` să facă acest lucru, trebuie să cunoască infrastructura care trebuie asigurată, setările de configurare care trebuie aplicate și aplicația care trebuie implementată. Aici intervin [șabloanele AZD](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp). 

Șabloanele AZD sunt depozite open-source care combină cod exemplu cu fișierele de infrastructură și configurare necesare pentru implementarea arhitecturii soluției.
Folosind o abordare _Infrastructure-as-Code_ (IaC), acestea permit controlul versiunilor pentru definițiile resurselor șablonului și setările de configurare (la fel ca pentru codul sursă al aplicației) - creând fluxuri de lucru reutilizabile și consecvente pentru utilizatorii proiectului respectiv.

Atunci când creați sau reutilizați un șablon AZD pentru scenariul _dvs._, luați în considerare aceste întrebări:

1. Ce construiți? → Există un șablon cu cod de pornire pentru acel scenariu?
1. Cum este proiectată soluția dvs.? → Există un șablon care include resursele necesare?
1. Cum este implementată soluția dvs.? → Luați în considerare `azd deploy` cu cârlige de preprocesare/postprocesare!
1. Cum o puteți optimiza și mai mult? → Luați în considerare monitorizarea integrată și fluxurile de automatizare!

**🎯 | EXERCIȚIU**: <br/> 
Vizitați galeria [Awesome AZD](https://azure.github.io/awesome-azd/) și folosiți filtrele pentru a explora cele peste 250 de șabloane disponibile în prezent. Încercați să găsiți unul care să corespundă cerințelor scenariului _dvs._

![Cod](../../../../../translated_images/ro/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. Șabloane pentru aplicații AI

Pentru aplicațiile bazate pe AI, Microsoft oferă șabloane specializate care folosesc **Microsoft Foundry** și **Foundry Agents**. Aceste șabloane accelerează procesul de construire a unor aplicații inteligente, pregătite pentru producție.

### Șabloane Microsoft Foundry și Foundry Agents

Selectați un șablon de mai jos pentru implementare. Fiecare șablon este disponibil în [Awesome AZD](https://azure.github.io/awesome-azd/) și poate fi inițializat cu o singură comandă.

| Șablon | Descriere | Comandă de implementare |
|----------|-------------|----------------|
| **[Chat AI cu RAG](https://github.com/Azure-Samples/azure-search-openai-demo)** | Aplicație de chat bazată pe căutare | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[Începeți cu agenții AI](https://github.com/Azure-Samples/get-started-with-ai-agents)** | Aplicație de chat cu agenți; folosită pe parcursul acestui atelier | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[Începeți cu chatul AI](https://github.com/Azure-Samples/get-started-with-ai-chat)** | Aplicație de chat AI de pornire | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

Acestea sunt alternative: inițializați **un singur** șablon într-un director propriu, gol. Argumentul final `.` selectează acel director; omiterea lui în versiunile AZD curente creează un subdirector cu numele șablonului. Inițializarea descarcă un proiect; `azd up` efectuează implementarea facturabilă, după ce verificați cerințele preliminare, resursele, disponibilitatea regiunii și cota.

### Pornire rapidă

1. **Răsfoiți șabloanele**: Vizitați [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) și filtrați după `AI`, `Agents` sau `Microsoft Foundry`
2. **Selectați șablonul**: Alegeți unul care corespunde cazului dvs. de utilizare
3. **Inițializați**: Rulați comanda `azd init` pentru șablonul ales
4. **Implementați**: Rulați `azd up` pentru a asigura resursele și a implementa

**🎯 | EXERCIȚIU**: <br/>
Selectați unul dintre șabloanele de mai sus în funcție de scenariul dvs.:

- **Continuați acest atelier?** → Alegeți **Începeți cu agenții AI**
- **Construiți un chat bazat pe căutare?** → Explorați separat **Chat AI cu RAG**
- **Aveți nevoie de o altă arhitectură?** → Căutați în galerie și verificați depozitul real, starea implementării și cerințele preliminare

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **Explorați mai multe șabloane**
> Galeria [Awesome AZD](https://azure.github.io/awesome-azd/) conține peste 250 de șabloane. Folosiți filtrele pentru a găsi șabloane care corespund cerințelor dvs. specifice privind limbajul, cadrul de lucru și serviciile Azure.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->