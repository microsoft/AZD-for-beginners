# AZD pentru începători: un parcurs de învățare structurat

![AZD-pentru-începători](../../translated_images/ro/azdbeginners.5527441dd9f74068.webp) 

[![Urmăritori pe GitHub](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![Fork-uri pe GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![Stele pe GitHub](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Discord Azure](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Traduceri automate (Întotdeauna la zi)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabă](../ar/README.md) | [Bengaleză](../bn/README.md) | [Bulgară](../bg/README.md) | [Birmaneză (Myanmar)](../my/README.md) | [Chineză (Simplificată)](../zh-CN/README.md) | [Chineză (Tradițională, Hong Kong)](../zh-HK/README.md) | [Chineză (Tradițională, Macao)](../zh-MO/README.md) | [Chineză (Tradițională, Taiwan)](../zh-TW/README.md) | [Croată](../hr/README.md) | [Cehă](../cs/README.md) | [Daneză](../da/README.md) | [Neerlandeză](../nl/README.md) | [Estonă](../et/README.md) | [Finlandeză](../fi/README.md) | [Franceză](../fr/README.md) | [Germană](../de/README.md) | [Greacă](../el/README.md) | [Ebraică](../he/README.md) | [Hindi](../hi/README.md) | [Maghiară](../hu/README.md) | [Indoneziană](../id/README.md) | [Italiană](../it/README.md) | [Japoneză](../ja/README.md) | [Kannada](../kn/README.md) | [Khmeră](../km/README.md) | [Coreeană](../ko/README.md) | [Lituaniană](../lt/README.md) | [Malaeză](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepaleză](../ne/README.md) | [Pidgin nigerian](../pcm/README.md) | [Norvegiană](../no/README.md) | [Persană (Farsi)](../fa/README.md) | [Poloneză](../pl/README.md) | [Portugheză (Brazilia)](../pt-BR/README.md) | [Portugheză (Portugalia)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Română](./README.md) | [Rusă](../ru/README.md) | [Sârbă (Chirilică)](../sr/README.md) | [Slovacă](../sk/README.md) | [Slovenă](../sl/README.md) | [Spaniolă](../es/README.md) | [Swahili](../sw/README.md) | [Suedeză](../sv/README.md) | [Tagalog (Filipineză)](../tl/README.md) | [Tamilă](../ta/README.md) | [Telugu](../te/README.md) | [Thailandeză](../th/README.md) | [Turcă](../tr/README.md) | [Ucraineană](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnameză](../vi/README.md)

> **Preferi să clonezi local?**
>
> Acest depozit include traduceri în peste 50 de limbi, ceea ce mărește semnificativ dimensiunea descărcării. Pentru a clona fără traduceri, folosește checkout parțial:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Astfel obții tot ce îți trebuie pentru a parcurge cursul, cu o descărcare mult mai rapidă.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Noutăți despre azd astăzi

> **Versiunea de referință pentru validare a exemplelor (2026-12-10):** Cea mai recentă versiune stabilă de bază este
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> Această versiune modifică substituirea mediului pentru a păstra ghilimelele, barele oblice inverse
> și liniile noi în Bicep/și parametrii Terraform. Pipeline-urile existente ar trebui rulate din nou
> `azd pipeline config` și revizuite modificările generate. Noul
> `azd infra generate` suport pentru furnizorii de extensii rămâne în **previzualizare**.
> Consultă [înregistrarea validării exemplelor](examples/VALIDATION.md) pentru a vedea ce a fost efectiv
> verificat; o revizuire a versiunii nu dovedește o implementare reușită în cloud.

### Ce înseamnă verificările exemplelor din decembrie pentru parcursul tău de învățare

Începe cu [cele patru exemple locale de aplicații](examples/README.md), care au dovezi de verificare Azure datate. Apelurile pentru inventarul de retail și cele pentru embeddings
au trecut, de asemenea, verificările, însă implementarea completă de retail în mai multe regiuni rămâne blocată;
containerele sale sunt substituenți, nu o aplicație funcțională cu mai mulți agenți.
Imaginea completă Bookworm

pentru containerul de dezvoltare [se construiește. Configurarea implicită de după creare a întâmpinat erori TLS cu PyPI public în rețeaua de validare;](docs/chapter-01-foundation/dev-containers.md)
un mirror explicit, cu verificarea certificatului, a finalizat configurarea. Dintre cele zece
depozite externe fixate, 11 din 20 de verificări ale construirii componentelor
au fost finalizate, iar nouă/rămân blocate. Aceste rezultate nu certifică implementările externe Azure.
Folosește
ghidul de studiu [pentru un parcurs de exercițiu și](resources/study-guide.md) înregistrarea validării
[pentru dovezile exacte și limitări.](examples/VALIDATION.md) Actualizare privind disponibilitatea generală Foundry

> 📌 **Pachetul (2026-11-09):** 1.0 este disponibil în general **`microsoft.foundry` anunțat pe**, 5 noiembrie 2026 [. Folosește](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)și instalează-l cu **`azd >= 1.37.0`** . Urmează `azd ext install microsoft.foundry`tutorialul pentru agenți găzduiți [pentru configurare, testare locală și implementare. Această actualizare se bazează pe îndrumări publicate, nu pe o implementare Azure reală; disponibilitatea generală a pachetului nu înseamnă că fiecare caracteristică opțională, extensie sau SDK este disponibilă în general.](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) Azure Developer CLI acceptă numeroase tipuri de aplicații, inclusiv aplicații web, API-uri și agenți AI, prin gazde, șabloane și extensii acceptate.

Iată ce înseamnă asta pentru tine:

Un pachet GA pentru dezvoltarea cu Foundry

- **instalează șapte extensii de bază, inclusiv agenți, proiecte și Agent Inspector. Codul agentului și setările de implementare rămân împreună în.** `microsoft.foundry` Testează local, apoi implementează-ți codul `azure.yaml`.
- **Folosește.** , și `azd ai agent init --deploy-mode code`, `azd provision`pentru a inspecta solicitările și răspunsurile locale. Apoi folosește `azd ai agent run` pentru o compilare la distanță în Foundry, fără compilarea unui container local. `azd deploy` Măsoară calitatea separat
- **Instalează.** pentru **`azure.ai.evaluations`** , și `azd ai eval generate`, `init`; nu este inclus în pachet. Păstrează seturile de date și rubricile revizuite împreună cu codul. Pentru proiectele mai vechi, urmează `run start`ghidul de migrare pentru evaluare și optimizare [Reutilizează configurația în CI](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **CD/După o execuție reușită a.** , configurează un pipeline cu `azd up`. Instalează pachetul pe runner și păstrează setările de autentificare și de mediu generate. `azd pipeline config`Noțiuni de bază mai simple pentru activitatea de zi cu zi
- **Versiunile recente au făcut ca.** să fie idempotent `azd init` și sigur de rulat din nou (, au făcut ca)să curețe automat tokenurile expirate și au adăugat un mesaj util de `azd auth login` configurare la prima rulare. `azd tool` Fluxul de lucru de bază nu s-a schimbat
- **Indiferent dacă implementezi o aplicație de tip todo, un microserviciu sau o soluție AI cu mai mulți agenți, comenzile sunt aceleași..** Notă pentru utilizatorii Aspire

> **Microsoft se referă acum la produs pur și simplu ca la:** Aspire **denumit anterior „.NET Aspire”** (. Suportul azd pentru Aspire a rămas neschimbat — doar numele a fost actualizat.)Dacă ai mai folosit azd, suportul AI este o extensie firească, nu un instrument separat sau un nivel avansat. Dacă abia începi, vei învăța un singur flux de lucru, util pentru orice.

🚀 Ce este Azure Developer CLI

---

## azd (Azure Developer CLI)?

**azd (este un instrument de linie de comandă ușor de folosit de către dezvoltatori, care simplifică implementarea aplicațiilor în Azure. În loc să creezi și să conectezi manual zeci de resurse Azure, poți implementa aplicații întregi cu o singură comandă.)** Magia lui

### Șablonul furnizează aplicația și configurația infrastructurii. Pentru o implementare reușită sunt în continuare necesare servicii acceptate, `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

modele, cote și permisiuni suficiente, intrări corecte și verificarea aplicației implementate./nu face automat un șablon sigur, conform sau pregătit pentru producție. `azd up` ❓ Azure Developer CLI și Azure CLI: care este diferența?

---

## Aceasta este cea mai frecventă întrebare pusă de începători. Iată răspunsul simplu:

Caracteristică

| Azure CLI | **Azure Developer CLI (`az`)** | **Scop (`azd`)** |
|---------|---------------------|--------------------------------|
| **Gestionarea resurselor Azure individuale** | Implementarea aplicațiilor complete | Abordare |
| **Axată pe infrastructură** | Axată pe aplicații | Exemplu |
| **Nivelul de dificultate** | `az webapp create --name myapp...` | `azd up` |
| **Trebuie să cunoști serviciile Azure** | Trebuie doar să-ți cunoști aplicația | Recomandat pentru |
| **DevOps, infrastructură** | Dezvoltatori, prototipare | Analogie simplă |

### Azure CLI

- **este ca și cum ai avea toate uneltele pentru a construi o casă — ciocane, ferăstraie, cuie. Poți construi orice, dar trebuie să te pricepi la construcții.** Azure Developer CLI
- **este ca și cum ai angaja un antreprenor — îi spui ce vrei, iar el se ocupă de construcție.** Când să le folosești

### Scenariu

| Folosește | „Vreau să-mi implementez rapid aplicația web” |
|----------|----------|
| „Trebuie să creez doar un cont de stocare” | `azd up` |
| „Construiesc o aplicație AI completă” | `az storage account create` |
| „Trebuie să depanez o anumită resursă Azure” | `azd init --template azure-search-openai-demo` |
| „Vreau să implementez în mediul de producție configurat” | `az resource show` |
| Revizuiește configurația, accesul, costurile și controalele operaționale înainte de | Funcționează împreună `azd up --environment production` |

### AZD și Azure CLI au autentificare și configurare separate. Folosește!

pentru AZD și `azd auth login` atunci când un hook sau o comandă de diagnosticare necesită explicit Azure CLI. Le poți folosi pe amândouă: `az login` 🌟 Găsește șabloane în Awesome AZD
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## Nu începe de la zero

Awesome AZD! **este colecția comunității de șabloane gata de implementat:** Resursă

| Descriere | Galeria Awesome AZD |
|----------|-------------|
| 🔗 [**Explorează peste 200 de șabloane și implementează-le cu un singur clic**](https://azure.github.io/awesome-azd/) | Trimite un șablon |
| 🔗 [**Contribuie cu propriul șablon pentru comunitate**](https://github.com/Azure/awesome-azd/issues) | Depozitul GitHub |
| 🔗 [**Acordă o stea și explorează codul sursă**](https://github.com/Azure/awesome-azd) | Șabloane AI populare din Awesome AZD |

### Alege un șablon și folosește-l într-un director gol separat; comenzile de mai jos sunt alternative. Sufixul

inițializează directorul respectiv. `.` 🎯 Primii pași în 3 etape

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## Înainte de a începe, asigură-te că mașina ta este pregătită pentru șablonul pe care vrei să-l implementezi:

Windows

**macOS:**
```powershell
.\validate-setup.ps1
```

**Linux / Dacă vreo verificare obligatorie eșuează, rezolvă mai întâi problema, apoi continuă cu pornirea rapidă.:**
```bash
bash ./validate-setup.sh
```

Pasul 1: Instalează AZD

### 2 minute (Windows)

**macOS:**
```powershell
winget install microsoft.azd
```

**Linux:**
```bash
brew tap azure/azd && brew install azd
```

**Pasul 2: Autentifică-te pentru AZD:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

### Dacă nu știi sigur de care ai nevoie, urmează întregul proces de configurare din

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Instalare și configurare [.](docs/chapter-01-foundation/installation.md#authentication-setup).

### Pasul 3: Implementați prima aplicație

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Așteptat: HTTP 200 cu `"status": "healthy"`. Un mesaj de finalizare a implementării
singur nu dovedește că aplicația funcționează. Șablonul mai vechi `todo-nodejs-mongo`
este arhivat; pentru acest ghid de pornire rapidă, folosiți exemplul local întreținut.

### Curățare (Nu uitați!)

```bash
# Review the resources before confirming their removal
azd down
```

Rulați operațiunea de curățare din directorul exemplului selectat și verificați cu atenție mediul
și grupul de resurse înainte de confirmare. Verificați eliminarea în Azure; o solicitare de
ștergere nu înseamnă că ștergerea s-a încheiat. Resursele Foundry reutilizate și implementările ARM pentru retail
necesită propria [verificare a curățării](examples/README.md#cleanup).
Nu includeți acreditări, identificatori privați ai conturilor/sau date de mediu
în commituri, tichete și solicitări de extragere.

---

## 📚 Cum să parcurgeți acest curs

Acest curs este conceput pentru **învățare progresivă** — începeți de unde vă simțiți confortabil și avansați treptat:

| Experiența dvs. | Începeți aici |
|-----------------|------------|
| **Nu ați mai folosit Azure** | [Capitolul 1: Noțiuni fundamentale](#-chapter-1-foundation--quick-start) |
| **Cunoașteți Azure, dar nu și AZD** | [Capitolul 1: Noțiuni fundamentale](#-chapter-1-foundation--quick-start) |
| **Doriți să implementați aplicații AI** | [Capitolul 2: Dezvoltare axată pe AI](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Doriți exerciții practice** | [🎓 Atelier interactiv](workshop/README.md) — laborator ghidat de 3–4 ore |
| **Aveți nevoie de modele pentru producție** | [Capitolul 8: Producție și întreprinderi](#-chapter-8-production--enterprise-patterns) |

### Configurare rapidă

1. **Creați un fork al acestui depozit**: [![forkurile GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Clonați-l**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Cereți ajutor**: [Comunitatea Azure Discord](https://discord.com/invite/ByRwuEEgH4)

> **Preferi să clonezi local??**

> Acest depozit include peste 50 de traduceri, ceea ce mărește semnificativ dimensiunea descărcării. Pentru a clona fără traduceri, folosiți checkout-ul parțial:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Astfel, veți avea tot ce vă trebuie pentru a parcurge cursul, cu o descărcare mult mai rapidă.


## Prezentarea cursului

Stăpâniți Azure Developer CLI (azd) prin capitole structurate, concepute pentru învățare progresivă. **Accent special pe implementarea aplicațiilor AI cu integrarea Microsoft Foundry.**

### De ce este esențial acest curs pentru dezvoltatorii moderni

Dezvoltatorii care implementează sarcini de lucru AI au adesea nevoie de îndrumare pentru:
- Arhitecturi AI complexe cu mai multe servicii
- Cele mai bune practici pentru implementarea AI în producție  
- Integrarea și configurarea serviciilor Azure AI
- Optimizarea costurilor pentru sarcinile de lucru AI
- Depanarea problemelor specifice implementărilor AI

### Obiective de învățare

După parcurgerea acestui curs structurat, veți putea:
- **Stăpâni elementele fundamentale AZD**: Concepte de bază, instalare și configurare
- **Implementa aplicații AI**: Utiliza AZD cu serviciile Microsoft Foundry
- **Implementa infrastructura ca cod**: Gestiona resursele Azure cu șabloane Bicep
- **Depana implementările**: Rezolva probleme obișnuite și depana erori
- **Optimiza pentru producție**: Securitate, scalare, monitorizare și gestionarea costurilor
- **Construi soluții cu mai mulți agenți**: Implementa arhitecturi AI complexe

## Înainte de a începe: conturi, acces și ipoteze

Înainte de a începe Capitolul 1, asigurați-vă că aveți pregătite următoarele. Pașii de instalare din continuarea acestui ghid presupun că aceste cerințe de bază sunt deja îndeplinite.

- **Un abonament Azure**: Puteți folosi un abonament de la locul de muncă sau propriul cont ori puteți crea o [versiune de încercare gratuită](https://aka.ms/azurefreetrial) pentru a începe.
- **Permisiunea de a crea resurse Azure**: Pentru majoritatea exercițiilor, ar trebui să aveți cel puțin rolul de **Contributor** la nivelul abonamentului sau al grupului de resurse vizat. Unele capitole pot presupune, de asemenea, că puteți crea grupuri de resurse, identități gestionate și atribuiri RBAC.
- [**Un cont GitHub**](https://github.com): este util pentru a crea un fork al depozitului, a urmări propriile modificări și a folosi GitHub Codespaces pentru atelier.
- **Cerințe preliminare pentru mediul de execuție al șabloanelor**: Unele șabloane necesită instrumente locale precum Node.js, Python, Java sau Docker. Rulați validatorul de configurare înainte de a începe, pentru a identifica din timp instrumentele lipsă.
- **Familiaritate de bază cu terminalul**: Nu trebuie să fiți expert, dar ar trebui să vă simțiți confortabil să rulați comenzi precum `git clone`, `azd auth login`și `azd up`.

> **Lucrul cu un abonament de întreprindere?**
> Dacă mediul Azure este gestionat de un administrator, confirmați din timp că puteți implementa resurse în abonamentul sau grupul de resurse pe care intenționați să-l folosiți. Dacă nu, cereți un abonament sandbox sau acces Contributor înainte de a începe.

> **Dacă nu ați mai folosit Azure?**
> Începeți cu propria versiune de încercare Azure sau cu un abonament cu plată în funcție de utilizare la https://aka.ms/azurefreetrial pentru a parcurge exercițiile de la un capăt la altul fără să așteptați aprobări la nivel de locatar.

## 🗺️ Harta cursului: navigare rapidă după capitol

Fiecare capitol are un fișier README dedicat, cu obiective de învățare, ghiduri de pornire rapidă și exerciții:

| Capitol | Subiect | Lecții | Durată | Complexitate |
|---------|-------|---------|----------|------------|
| **[Cap. 1: Noțiuni fundamentale](docs/chapter-01-foundation/README.md)** | Noțiuni introductive | [Noțiuni de bază AZD](docs/chapter-01-foundation/azd-basics.md) &#124; [Instalare](docs/chapter-01-foundation/installation.md) &#124; [Primul proiect](docs/chapter-01-foundation/first-project.md) | 30–45 min | ⭐ |
| **[Cap. 2: Dezvoltare AI](docs/chapter-02-ai-development/README.md)** | Aplicații axate pe AI | [Integrare Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [Agenți AI](docs/chapter-02-ai-development/agents.md) &#124; [Implementarea modelelor](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Atelier](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1–2 ore | ⭐⭐ |
| **[Cap. 3: Configurare](docs/chapter-03-configuration/README.md)** | Autentificare și securitate | [Configurare](docs/chapter-03-configuration/configuration.md) &#124; [Autentificare și securitate](docs/chapter-03-configuration/authsecurity.md) | 45–60 min | ⭐⭐ |
| **[Cap. 4: Infrastructură](docs/chapter-04-infrastructure/README.md)** | IaC și implementare | [Ghid de implementare](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Furnizare](docs/chapter-04-infrastructure/provisioning.md) | 1–1,5 ore | ⭐⭐⭐ |
| **[Cap. 5: Mai mulți agenți](docs/chapter-05-multi-agent/README.md)** | Soluții cu agenți AI | [Scenariu de retail](examples/retail-scenario.md) &#124; [Modele de coordonare](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2–3 ore | ⭐⭐⭐⭐ |
| **[Cap. 6: Pregătirea implementării](docs/chapter-06-pre-deployment/README.md)** | Planificare și validare | [Verificări preliminare](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Planificarea capacității](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [Selectarea SKU-urilor](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 oră | ⭐⭐ |
| **[Cap. 7: Depanare](docs/chapter-07-troubleshooting/README.md)** | Depanați și remediați | [Probleme frecvente](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Depanare](docs/chapter-07-troubleshooting/debugging.md) &#124; [Probleme AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1–1,5 ore | ⭐⭐ |
| **[Cap. 8: Producție](docs/chapter-08-production/README.md)** | Modele pentru întreprinderi | [Practici pentru producție](docs/chapter-08-production/production-ai-practices.md) | 2–3 ore | ⭐⭐⭐⭐ |
| **[🎓 Atelier](workshop/README.md)** | Laborator practic | [Introducere](workshop/docs/instructions/0-Introduction.md) &#124; [Selectare](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Validare](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Descompunere](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Configurare](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Personalizare](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Eliminare](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Concluzii](workshop/docs/instructions/7-Wrap-up.md) | 3–4 ore | ⭐⭐ |

**Durata totală a cursului:** ~10–14 ore | **Evoluția competențelor:** Începător → Pregătit pentru producție

---

## 📚 Capitole de învățare

*Alegeți-vă traseul de învățare în funcție de experiență și obiective*

### 🚀 Capitolul 1: Noțiuni fundamentale și pornire rapidă
**Cerințe preliminare**: Abonament Azure, cunoștințe de bază privind linia de comandă  
**Durată**: 30–45 de minute  
**Complexitate**: ⭐

#### Ce veți învăța
- Înțelegerea noțiunilor fundamentale ale Azure Developer CLI
- Instalarea AZD pe platforma dvs.
- Prima implementare reușită

#### Resurse de învățare
- **🎯 Începeți aici**: [Ce este Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Teorie**: [Noțiuni de bază AZD](docs/chapter-01-foundation/azd-basics.md) — concepte și terminologie de bază
- **⚙️ Configurare**: [Instalare și configurare](docs/chapter-01-foundation/installation.md) — ghiduri specifice platformei
- **🛠️ Practică**: [Primul proiect](docs/chapter-01-foundation/first-project.md) — tutorial pas cu pas
- **📋 Referință rapidă**: [Fișă de referință pentru comenzi](resources/cheat-sheet.md)

#### Exerciții practice
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 Rezultatul capitolului**: Implementați cu succes o aplicație web simplă în Azure folosind AZD

**✅ Validarea succesului:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 Timp necesar:** 30–45 de minute  
**📈 Nivelul competențelor după capitol:** Poate implementa independent aplicații de bază

---

### 🤖 Capitolul 2: Dezvoltare axată pe AI (Recomandat dezvoltatorilor AI)
**Cerințe preliminare**: Capitolul 1 parcurs  
**Durată**: 1–2 ore  
**Complexitate**: ⭐⭐

#### Ce veți învăța
- Integrarea Microsoft Foundry cu AZD
- Implementarea aplicațiilor bazate pe AI
- Înțelegerea configurațiilor serviciilor AI

#### Resurse de învățare
- **🎯 Începeți aici**: [Integrarea Microsoft Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 Agenți AI**: [Ghid pentru agenții AI](docs/chapter-02-ai-development/agents.md) — implementați agenți inteligenți cu AZD
- **📖 Modele**: [Implementarea modelelor AI](docs/chapter-02-ai-development/ai-model-deployment.md) — implementați și gestionați modele AI
- **🛠️ Atelier**: [Laboratorul atelierului AI](docs/chapter-02-ai-development/ai-workshop-lab.md) — pregătiți-vă soluțiile AI pentru AZD
- **🎥 Ghid interactiv**: [Materialele atelierului](workshop/README.md) — învățare în browser cu MkDocs * Mediul DevContainer
- **📋 Șabloane**: [Șabloane Microsoft Foundry](#featured-microsoft-foundry-templates)
- **📝 Exemple**: [Exemple de implementare AZD](examples/README.md)

#### Exerciții practice
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Rezultatul capitolului**: Implementați și configurați o aplicație de chat bazată pe AI, cu funcții RAG

**✅ Validarea succesului:**
```bash
# After Chapter 2, you should be able to:
azd init --template azure-search-openai-demo .
azd up
# Test the AI chat interface
# Ask questions and get AI-powered responses with sources
# Verify search integration works
azd monitor  # Check Application Insights shows telemetry
azd down --force --purge
```

**📊 Timp necesar:** 1–2 ore  
**📈 Nivelul competențelor după capitol:** Poate implementa aplicații de învățare bazate pe AI și identifica cerințe suplimentare pentru pregătirea producției
**💰 Conștientizarea costurilor:** Înțelegeți $80-150/costurile lunare de dezvoltare, $300-3500/costurile lunare pentru producție

#### 💰 Considerații privind costurile implementărilor AI

**Mediu de dezvoltare (Estimat $80-150/lună):**
- Modele Microsoft Foundry (Plată în funcție de utilizare): $0-50/lună (în funcție de utilizarea tokenurilor)
- AI Search (Nivel Basic): $75/lună
- Container Apps (Consum): $0-20/lună
- Stocare (Standard): $1-5/lună

**Mediu de producție (Estimat $300-3,500+/lună):**
- Modele Microsoft Foundry (PTU pentru performanță constantă): $3,000+/lună SAU plată în funcție de utilizare la volum ridicat
- AI Search (Nivel Standard): $250/lună
- Container Apps (Dedicat): $50-100/lună
- Application Insights: $5-50/lună
- Stocare (Premium): $10-50/lună

**💡 Sfaturi pentru optimizarea costurilor:**
- Verificați prețurile pentru inferența modelelor și creditele specifice contului; Azure OpenAI nu include o alocație gratuită universală de 50.000 de tokenuri pe lună
- Rulați `azd down` pentru a șterge resursele când nu mai sunt necesare, după ce verificați mediul selectat
- Începeți cu facturarea în funcție de consum și treceți la PTU doar pentru producție
- Folosiți `azd provision --preview` pentru a inspecta infrastructura planificată, apoi calculați costul resurselor rezultate cu Azure Pricing Calculator
- Activați scalarea automată: plătiți doar pentru utilizarea efectivă

**Monitorizarea costurilor:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Capitolul 3: Configurare și autentificare
**Cerințe preliminare**: Capitolul 1 parcurs  
**Durată**: 45–60 de minute  
**Complexitate**: ⭐⭐

#### Ce vei învăța
- Configurarea și gestionarea mediilor
- Cele mai bune practici pentru autentificare și securitate
- Denumirea și organizarea resurselor

#### Resurse de învățare
- **📖 Configurare**: [Ghid de configurare](docs/chapter-03-configuration/configuration.md) - Configurarea mediului
- **🔐 Securitate**: [Modele de autentificare și identitate gestionată](docs/chapter-03-configuration/authsecurity.md) - Modele de autentificare
- **📝 Exemple**: [Exemplu de aplicație cu bază de date](examples/database-app/README.md) - Exemple AZD cu baze de date

#### Exerciții practice
- Configurează mai multe medii (dezvoltare, testare, producție)
- Configurează autentificarea cu identitate gestionată
- Implementează configurații specifice mediului

**💡 Rezultatul capitolului**: Gestionează mai multe medii folosind autentificarea și securitatea corespunzătoare

---

### 🏗️ Capitolul 4: Infrastructură ca cod și implementare
**Cerințe preliminare**: Capitolele 1-3 finalizate  
**Durată**: 1-1,5 ore  
**Complexitate**: ⭐⭐⭐

#### Ce vei învăța
- Modele avansate de implementare
- Infrastructură ca cod cu Bicep
- Strategii de furnizare a resurselor

#### Resurse de învățare
- **📖 Implementare**: [Ghid de implementare](docs/chapter-04-infrastructure/deployment-guide.md) - Fluxuri de lucru complete
- **🏗️ Furnizare**: [Furnizarea resurselor](docs/chapter-04-infrastructure/provisioning.md) - Gestionarea resurselor Azure
- **📝 Exemple**: [Exemplu de aplicație containerizată](../../examples/container-app) - Implementări containerizate

#### Exerciții practice
- Creează șabloane Bicep personalizate
- Implementează aplicații cu mai multe servicii
- Implementează strategii de implementare blue-green

**💡 Rezultatul capitolului**: Implementează aplicații complexe cu mai multe servicii folosind șabloane de infrastructură personalizate

---

### 🎯 Capitolul 5: Soluții AI cu mai mulți agenți (Avansat)
**Cerințe preliminare**: Capitolele 1-2 finalizate  
**Durată**: 2-3 ore  
**Complexitate**: ⭐⭐⭐⭐

#### Ce vei învăța
- Modele de arhitectură cu mai mulți agenți
- Orchestrarea și coordonarea agenților
- Implementări AI pregătite pentru producție

#### Resurse de învățare
- **🤖 Proiect recomandat**: [Soluție cu mai mulți agenți pentru retail](examples/retail-scenario.md) - Schiță de arhitectură, nu o aplicație completă
- **🛠️ Șabloane ARM**: [Pachet de șabloane ARM](../../examples/retail-multiagent-arm-template) - Schelet de infrastructură; verifică cerințele preliminare și componentele lipsă ale aplicației
- **📖 Arhitectură**: [Modele de coordonare a mai multor agenți](docs/chapter-06-pre-deployment/coordination-patterns.md) - Modele

#### Exerciții practice
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Rezultatul capitolului**: Înțelege proiectarea soluțiilor cu mai mulți agenți și identifică activitățile de implementare, validare și operare necesare dincolo de scheletul de infrastructură

---

### 🔍 Capitolul 6: Validare și planificare înainte de implementare
**Cerințe preliminare**: Capitolul 4 finalizat  
**Durată**: 1 oră  
**Complexitate**: ⭐⭐

#### Ce vei învăța
- Planificarea capacității și validarea resurselor
- Strategii de selectare a SKU-urilor
- Verificări preliminare și automatizare

#### Resurse de învățare
- **📊 Planificare**: [Planificarea capacității](docs/chapter-06-pre-deployment/capacity-planning.md) - Validarea resurselor
- **💰 Selectare**: [Selectarea SKU-urilor](docs/chapter-06-pre-deployment/sku-selection.md) - Opțiuni rentabile
- **✅ Validare**: [Verificări preliminare](docs/chapter-06-pre-deployment/preflight-checks.md) - Scripturi automatizate

#### Exerciții practice
- Rulează scripturi de validare a capacității
- Optimizează selecția SKU-urilor pentru reducerea costurilor
- Implementează verificări automate înainte de implementare

**💡 Rezultatul capitolului**: Validează și optimizează implementările înainte de executare

---

### 🚨 Capitolul 7: Depanare și depanare erori
**Cerințe preliminare**: Orice capitol despre implementare finalizat  
**Durată**: 1-1,5 ore  
**Complexitate**: ⭐⭐

#### Ce vei învăța
- Abordări sistematice de depanare
- Probleme frecvente și soluții
- Depanarea problemelor specifice AI

#### Resurse de învățare
- **🔧 Probleme frecvente**: [Probleme frecvente](docs/chapter-07-troubleshooting/common-issues.md) - Întrebări frecvente și soluții
- **🕵️ Depanare**: [Ghid de depanare](docs/chapter-07-troubleshooting/debugging.md) - Strategii pas cu pas
- **🤖 Probleme AI**: [Depanarea problemelor specifice AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Probleme ale serviciilor AI

#### Exerciții practice
- Diagnostichează eșecurile de implementare
- Rezolvă problemele de autentificare
- Depanează conectivitatea serviciilor AI

**💡 Rezultatul capitolului**: Diagnostichează și rezolvă independent problemele frecvente de implementare

---

### 🏢 Capitolul 8: Modele pentru producție și mediul enterprise
**Cerințe preliminare**: Capitolele 1-4 finalizate  
**Durată**: 2-3 ore  
**Complexitate**: ⭐⭐⭐⭐

#### Ce vei învăța
- Strategii de implementare în producție
- Modele de securitate pentru mediul enterprise
- Monitorizare și optimizarea costurilor

#### Resurse de învățare
- **🏭 Producție**: [Cele mai bune practici pentru AI în producție](docs/chapter-08-production/production-ai-practices.md) - Modele pentru mediul enterprise
- **📝 Exemple**: [Exemplu de microservicii](../../examples/microservices) - Arhitecturi complexe
- **📊 Monitorizare**: [Integrarea Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - Monitorizare

#### Exerciții practice
- Implementează modele de securitate pentru mediul enterprise
- Configurează monitorizarea cuprinzătoare
- Implementează în producție cu guvernanța adecvată

**💡 Rezultatul capitolului**: Implementează aplicații pregătite pentru mediul enterprise, cu toate funcționalitățile necesare producției

---

## 🎓 Prezentarea atelierului: experiență practică de învățare

> **⚠️ STAREA ATELIERULUI: în dezvoltare**  
> Materialele atelierului sunt în curs de dezvoltare și îmbunătățire. Modulele de bază sunt funcționale, însă unele secțiuni avansate sunt incomplete. Lucrăm activ la finalizarea întregului conținut. [Urmărește progresul →](workshop/README.md)

### Materiale interactive pentru atelier
**Învățare practică cuprinzătoare, cu instrumente în browser și exerciții ghidate**

Materialele atelierului nostru oferă o experiență de învățare interactivă și structurată, care completează programa pe capitole de mai sus. Atelierul este conceput atât pentru învățare în ritm propriu, cât și pentru sesiuni conduse de un instructor.

#### 🛠️ Funcționalitățile atelierului
- **Interfață bazată pe browser**: Atelier complet bazat pe MkDocs, cu funcții de căutare, copiere și schimbare a temei
- **Integrare cu GitHub Codespaces**: Configurarea mediului de dezvoltare cu un singur clic
- **Parcurs de învățare structurat**: Exerciții ghidate în 8 module (3-4 ore în total)
- **Metodologie progresivă**: Introducere → Selectare → Validare → Analiză structurală → Configurare → Personalizare → Dezafectare → Concluzii
- **Mediu DevContainer interactiv**: Instrumente și dependențe preconfigurate

#### 📚 Structura modulelor atelierului
Atelierul urmează o **metodologie progresivă în 8 module** care te conduce de la explorare la stăpânirea implementării:

| Modul | Subiect | Ce vei face | Durată |
|--------|-------|----------------|----------|
| **0. Introducere** | Prezentarea atelierului | Înțelege obiectivele de învățare, cerințele preliminare și structura atelierului | 15 min |
| **1. Selectare** | Descoperirea șabloanelor | Explorează șabloanele AZD și selectează șablonul AI potrivit pentru scenariul tău | 20 min |
| **2. Validare** | Implementare și verificare | Implementează șablonul folosind `azd up` și validează funcționarea infrastructurii | 30 min |
| **3. Analiză structurală** | Înțelegerea structurii | Folosește GitHub Copilot pentru a explora arhitectura șablonului, fișierele Bicep și organizarea codului | 30 min |
| **4. Configurare** | Analiză aprofundată a azure.yaml | Stăpânește `azure.yaml` configurarea, cârligele ciclului de viață și variabilele de mediu | 30 min |
| **5. Personalizare** | Personalizează-l pentru tine | Activează AI Search, urmărirea și evaluarea și personalizează-l pentru scenariul tău | 45 min |
| **6. Dezafectare** | Curățare | Dezafectează în siguranță resursele folosind `azd down --purge` | 15 min |
| **7. Concluzii** | Pașii următori | Recapitulează realizările și conceptele-cheie și continuă-ți parcursul de învățare | 15 min |

**Fluxul atelierului:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Începe atelierul
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Rezultatele învățării în cadrul atelierului
După finalizarea atelierului, participanții vor putea:
- **Să implementeze aplicații AI pregătite pentru producție**: Să utilizeze AZD cu serviciile Microsoft Foundry
- **Să stăpânească arhitecturile cu mai mulți agenți**: Să implementeze soluții coordonate cu agenți AI
- **Să aplice cele mai bune practici de securitate**: Să configureze autentificarea și controlul accesului
- **Să optimizeze pentru scalare**: Să proiecteze implementări rentabile și performante
- **Să depaneze implementările**: Să rezolve independent problemele frecvente

#### 📖 Resursele atelierului
- **🎥 Ghid interactiv**: [Materialele atelierului](workshop/README.md) - Mediu de învățare bazat pe browser
- **📋 Instrucțiuni pentru fiecare modul**:
  - [0. Introducere](workshop/docs/instructions/0-Introduction.md) - Prezentarea și obiectivele atelierului
  - [1. Selectare](workshop/docs/instructions/1-Select-AI-Template.md) - Găsește și selectează șabloane AI
  - [2. Validare](workshop/docs/instructions/2-Validate-AI-Template.md) - Implementează și verifică șabloanele
  - [3. Analiză structurală](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Explorează arhitectura șablonului
  - [4. Configurare](workshop/docs/instructions/4-Configure-AI-Template.md) - Stăpânește azure.yaml
  - [5. Personalizare](workshop/docs/instructions/5-Customize-AI-Template.md) - Personalizează pentru scenariul tău
  - [6. Dezafectare](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Curăță resursele
  - [7. Concluzii](workshop/docs/instructions/7-Wrap-up.md) - Recapitulare și pașii următori
- **🛠️ Laboratorul atelierului AI**: [Laboratorul atelierului AI](docs/chapter-02-ai-development/ai-workshop-lab.md) - Exerciții axate pe AI
- **💡 Pornire rapidă**: [Ghidul de configurare a atelierului](workshop/README.md#browser-based-guide) - Configurarea mediului

**Ideal pentru**: Formare profesională în companii, cursuri universitare, învățare în ritm propriu și bootcamp-uri pentru dezvoltatori.

---

## 📖 Analiză aprofundată: funcționalitățile AZD

Pe lângă noțiunile de bază, AZD oferă funcționalități puternice pentru implementări în producție:

- **Implementări bazate pe șabloane** - Folosește șabloane predefinite pentru modele uzuale de aplicații
- **Infrastructură ca cod** - Gestionează resursele Azure folosind Bicep sau Terraform  
- **Fluxuri de lucru integrate** - Furnizează, implementează și monitorizează aplicații fără întreruperi
- **Ușor de folosit de către dezvoltatori** - Optimizat pentru productivitatea și experiența dezvoltatorilor

### **AZD + Microsoft Foundry: soluția ideală pentru implementări AI**

**De ce să folosești AZD pentru soluții AI?** AZD abordează principalele provocări cu care se confruntă dezvoltatorii AI:

- **Șabloane pregătite pentru AI** - Șabloane preconfigurate pentru modelele Microsoft Foundry, Azure AI Services și sarcinile de lucru ML
- **Implementări AI securizate** - Modele de securitate integrate pentru servicii AI, chei API și endpoint-uri de modele  
- **Modele AI pentru producție** - Cele mai bune practici pentru implementări de aplicații AI scalabile și rentabile
- **Fluxuri de lucru AI complete** - De la dezvoltarea modelului la implementarea în producție, cu monitorizarea corespunzătoare
- **Optimizarea costurilor** - Strategii inteligente de alocare a resurselor și de scalare pentru sarcinile de lucru AI
- **Integrarea Microsoft Foundry** - Conectare fără întreruperi la catalogul de modele și la endpoint-urile Microsoft Foundry

---

## 🎯 Bibliotecă de șabloane și exemple

### Recomandat: șabloane Microsoft Foundry
**Începe aici dacă implementezi aplicații AI!**

> **Notă:** Aceste șabloane prezintă diverse modele AI. Unele sunt exemple externe Azure Samples, iar altele sunt implementări locale.

| Șablon | Capitol | Complexitate | Servicii | Tip |
|----------|---------|------------|----------|------|
| [**Începe să folosești chatul AI**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Capitolul 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Extern |
| [**Începe să folosești agenți AI**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Capitolul 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Extern |
| [**Demo Azure Search + OpenAI**](https://github.com/Azure-Samples/azure-search-openai-demo) | Capitolul 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (implicit) + Storage | Extern |
| [**Ghid introductiv rapid pentru aplicația de chat OpenAI**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Capitolul 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Extern |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Capitolul 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Extern |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Capitolul 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Extern |
| [**Soluție cu mai mulți agenți pentru retail**](examples/retail-scenario.md) | Capitolul 5 | ⭐⭐⭐⭐ | Arhitectură propusă și schelet de infrastructură; este necesară implementarea aplicației | **Schiță locală** |

### Recomandat: scenarii complete de învățare
**Șabloane de învățare asociate capitolelor; verifică starea fiecărui proiect din amonte**

Proiectele `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, și `contoso-chat` au fost **arhivate**
la verificarea din 10 decembrie 2026. Linkurile de mai jos sunt referințe istorice,
nu recomandări de implementare întreținute. Folosește
[aplicațiile locale](examples/README.md) sau un șablon activ ale cărui cerințe preliminare
le-ai verificat. Niciun șablon extern nu este certificat aici ca fiind pregătit pentru producție.

| Șablon | Capitol de învățare | Complexitate | Concepte-cheie învățate |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Capitolul 2 | ⭐ | Modele de bază pentru implementarea AI |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Capitolul 2 | ⭐⭐ | Implementare RAG cu Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Capitolul 2 | ⭐⭐ | Chat bazat pe agenți și teste de evaluare specifice exemplului |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Capitolul 5 | ⭐⭐⭐ | Cadru pentru agenți și apelarea funcțiilor |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Capitolul 8 | ⭐⭐⭐ | Orchestrare AI pentru întreprinderi |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Capitolul 5 | ⭐⭐⭐⭐ | Arhitectură cu mai mulți agenți: agenți pentru clienți și inventar |

### Tipul exemplelor de învățare

> **📌 Exemple locale vs. externe:**  
> **Exemple locale** (în acest depozit) = Consultați fișierul README al exemplului pentru starea implementării și cerințele preliminare
> **Exemple externe** (Azure Samples) = Clonați din depozitele asociate

#### Exemple locale (Gata de utilizare)
- [**Soluție pentru comerțul cu amănuntul cu mai mulți agenți**](examples/retail-scenario.md) - Schiță arhitecturală cu un cadru de infrastructură ARM
  - Roluri propuse pentru agenții pentru clienți și inventar
  - Monitorizarea, evaluarea și codul aplicației trebuie implementate și verificate
  - Simpla furnizare a resurselor nu creează o aplicație funcțională pentru comerțul cu amănuntul

#### Exemple locale - Aplicații containerizate (Capitolele 2-5)
**Exemple complete de implementare a containerelor din acest depozit:**
- [**Exemple de aplicații containerizate**](examples/container-app/README.md) - Ghid complet pentru implementări containerizate
  - [API Flask simplu](../../examples/container-app/simple-flask-api) - API REST de bază cu scalare la zero
  - [Arhitectură de microservicii](../../examples/container-app/microservices) - Exemplu de învățare cu două servicii; sunt necesare lucrări suplimentare pentru consolidarea în vederea utilizării în producție
  - Modele rapide, de producție și avansate de implementare
  - Recomandări privind monitorizarea, securitatea și optimizarea costurilor

#### Exemple externe - Aplicații simple (Capitolele 1-2)
**Referințe istorice și un exemplu activ de aplicație containerizată (verificați starea înainte de utilizare):**
- [Aplicație web simplă - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Modele de implementare de bază
- [Site web static - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Implementarea conținutului static
- [Aplicație containerizată - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - Implementarea unui API REST

#### Exemple externe - Integrarea bazelor de date (Capitolele 3-4)  
- [Aplicație de baze de date - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Modele de conectivitate la baze de date
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Flux de lucru de date fără server

#### Exemple externe - Modele avansate (Capitolele 4-8)
- [Microservicii Java](https://github.com/Azure-Samples/java-microservices-aca-lab) - Arhitecturi cu mai multe servicii
- [Joburi Container Apps](https://github.com/Azure-Samples/container-apps-jobs) - Procesare în fundal  
- [Conductă ML pentru întreprinderi](https://github.com/Azure/mlops-v2) - Modele de referință MLOps; nu este un șablon AZD gata de utilizare

### Colecții de șabloane externe
- [**Galeria oficială de șabloane AZD**](https://azure.github.io/awesome-azd/) - Colecție selectată de șabloane oficiale și ale comunității
- [**Șabloane Azure Developer CLI**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Documentație pentru șabloane Microsoft Learn
- [**Directorul de exemple**](examples/README.md) - Exemple locale de învățare cu explicații detaliate

---

## 📚 Resurse și referințe de învățare

### Referințe rapide
- [**Fișă de referință pentru comenzi**](resources/cheat-sheet.md) - Comenzi azd esențiale, organizate pe capitole
- [**Glosar**](resources/glossary.md) - Terminologie Azure și azd  
- [**Întrebări frecvente**](resources/faq.md) - Întrebări frecvente organizate pe capitolele de învățare
- [**Ghid de studiu**](resources/study-guide.md) - Exerciții practice complete

### Ateliere practice
- [**Laborator de atelier AI**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Faceți soluțiile AI implementabile cu AZD (2-3 ore)
- [**Atelier interactiv**](workshop/README.md) - Exerciții ghidate în 8 module cu MkDocs și GitHub Codespaces
  - Urmează: Introducere → Selectare → Validare → Descompunere → Configurare → Personalizare → Eliminare → Recapitulare

### Resurse externe de învățare
- [Documentația Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Centrul de arhitectură Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Calculator de prețuri Azure](https://azure.microsoft.com/pricing/calculator/)
- [Starea Azure](https://status.azure.com/)

### Competențe pentru agenți AI în editorul dvs.
- [**Competențe Microsoft Azure pe skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 de competențe deschise pentru agenți, dedicate Azure AI, Foundry, implementării, diagnosticării, optimizării costurilor și nu numai. Instalați-le în GitHub Copilot, Cursor, Claude Code sau în orice agent compatibil:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Ghid rapid de depanare

**Probleme frecvente întâlnite de începători și soluții imediate:**

<details>
<summary><strong>❌ „azd: command not found”</strong></summary>

```bash
# Install AZD first
# Windows (PowerShell):
winget install microsoft.azd

# macOS:
brew tap azure/azd && brew install azd

# Linux:
curl -fsSL https://aka.ms/install-azd.sh | bash

# Verify installation
azd version
```
</details>

<details>
<summary><strong>❌ „No subscription found” sau „Subscription not set”</strong></summary>

```bash
# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id-or-name>"

# Set for AZD environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# Verify
az account show
```
</details>

<details>
<summary><strong>❌ „InsufficientQuota” sau „Quota exceeded”</strong></summary>

```bash
# Try different Azure region
azd env set AZURE_LOCATION "westus2"
azd up

# Or use smaller SKUs in development
# Edit infra/main.parameters.json:
{
  "sku": "B1"  // Instead of "P1V2"
}
```
</details>

<details>
<summary><strong>❌ „azd up” eșuează la jumătatea procesului</strong></summary>

```bash
# Option 1: Inspect the error and retry after correcting its cause
azd show
azd up --debug

# Option 2: Just fix infrastructure
azd provision

# Option 3: Check detailed status
azd show

# Option 4: Check logs in Azure Monitor
azd monitor --logs
```
</details>

<details>
<summary><strong>❌ „Authentication failed” sau „Token expired”</strong></summary>

```bash
# Re-authenticate for AZD
azd auth logout
azd auth login

# Optional: refresh Azure CLI too if you are running az commands
az logout
az login

# Verify authentication
az account show
```
</details>

<details>
<summary><strong>❌ „Resource already exists” sau conflicte de denumire</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ Implementarea șablonului durează prea mult</strong></summary>

**Durate normale de așteptare:**
- Aplicație web simplă: 5-10 minute
- Aplicație cu bază de date: 10-15 minute
- Aplicații AI: 15-25 de minute (Furnizarea OpenAI este lentă)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ „Permission denied” sau „Forbidden”</strong></summary>

```bash
# Check your Azure role
az role assignment list --assignee $(az account show --query user.name -o tsv)

# You need at least "Contributor" role
# Ask your Azure admin to grant:
# - Contributor (for resources)
# - User Access Administrator (for role assignments)
```
</details>

<details>
<summary><strong>❌ Nu găsesc URL-ul aplicației implementate</strong></summary>

```bash
# Show all service endpoints
azd show

# Or open Azure Portal
azd monitor

# Check specific service
azd env get-values
# Look for *_URL variables
```
</details>

### 📚 Resurse complete pentru depanare

- **Ghid pentru probleme frecvente:** [Soluții detaliate](docs/chapter-07-troubleshooting/common-issues.md)
- **Probleme specifice AI:** [Depanarea problemelor AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Ghid de depanare:** [Depanare pas cu pas](docs/chapter-07-troubleshooting/debugging.md)
- **Obțineți ajutor:** [Discord Azure](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Finalizarea cursului și certificare

### Urmărirea progresului
Urmăriți-vă progresul de învățare pentru fiecare capitol:

- [ ] **Capitolul 1**: Noțiuni fundamentale și pornire rapidă ✅
- [ ] **Capitolul 2**: Dezvoltare axată pe AI ✅  
- [ ] **Capitolul 3**: Configurare și autentificare ✅
- [ ] **Capitolul 4**: Infrastructură ca cod și implementare ✅
- [ ] **Capitolul 5**: Soluții AI cu mai mulți agenți ✅
- [ ] **Capitolul 6**: Validare și planificare înainte de implementare ✅
- [ ] **Capitolul 7**: Depanare și diagnosticare ✅
- [ ] **Capitolul 8**: Modele pentru producție și întreprinderi ✅

### Verificarea învățării
După parcurgerea fiecărui capitol, verificați-vă cunoștințele astfel:
1. **Exercițiu practic**: Finalizați implementarea practică a capitolului
2. **Verificarea cunoștințelor**: Consultați secțiunea cu întrebări frecvente pentru capitolul respectiv
3. **Discuție în comunitate**: Împărtășiți-vă experiența pe Discord Azure
4. **Capitolul următor**: Treceți la următorul nivel de complexitate

### Avantajele finalizării cursului
După finalizarea tuturor capitolelor, veți avea:
- **Experiență de producție**: Aplicații AI reale implementate în Azure
- **Competențe profesionale**: Capacități de implementare pregătite pentru întreprinderi  
- **Recunoaștere în comunitate**: Calitatea de membru activ al comunității de dezvoltatori Azure
- **Avansare în carieră**: Expertiză căutată în implementarea AZD și AI

---

## 🤝 Comunitate și asistență

### Obțineți ajutor și asistență
- **Probleme tehnice**: [Raportați erori și solicitați funcționalități](https://github.com/microsoft/azd-for-beginners/issues)
- **Întrebări despre învățare**: [Comunitatea Microsoft Azure de pe Discord](https://discord.gg/microsoft-azure) și [![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Ajutor specific pentru AI**: Alăturați-vă comunității [![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Documentație**: [Documentația oficială Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Perspective ale comunității de pe Discord Microsoft Foundry

**Subiecte discutate de comunitate:**
- Implementări cu mai multe servicii, gestionarea acreditărilor și pregătirea pentru producție
- Șabloane specifice AI, ghiduri de depanare și bune practici

**Alăturați-vă comunității noastre pentru a:**
- Împărtăși experiențele AZD + AI și a primi ajutor
- Accesa previzualizări timpurii ale noilor șabloane AI
- Contribui la bunele practici pentru implementarea AI
- Influența dezvoltarea viitoare a funcționalităților AI + AZD

### Contribuții la curs
Contribuțiile sunt binevenite! Vă rugăm să citiți [Ghidul de contribuții](CONTRIBUTING.md) pentru detalii despre:
- **Îmbunătățirea conținutului**: Îmbunătățiți capitolele și exemplele existente
- **Exemple noi**: Adăugați scenarii și șabloane din lumea reală  
- **Traducere**: Ajutați la menținerea asistenței multilingve
- **Raportarea erorilor**: Îmbunătățiți acuratețea și claritatea
- **Standardele comunității**: Respectați regulile comunității noastre incluzive

---

## 📄 Informații despre curs

### Licență
Acest proiect este licențiat în baza licenței MIT - consultați fișierul [LICENSE](../../LICENSE) pentru detalii.

### Resurse de învățare Microsoft conexe

Echipa noastră oferă și alte cursuri complete de învățare:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j pentru începători](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js pentru începători](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain pentru începători](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenți
[![AZD pentru începători](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI pentru începători](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP pentru începători](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agenți AI pentru începători](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Seria despre AI generativă
[![AI generativă pentru începători](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI generativă (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![AI generativă (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![AI generativă (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Învățare fundamentală
[![Învățarea automată pentru începători](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Știința datelor pentru începători](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI pentru începători](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Securitate cibernetică pentru începători](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Dezvoltare web pentru începători](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT pentru începători](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Dezvoltare XR pentru începători](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Seria Copilot
[![Copilot pentru programare în pereche cu AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot pentru C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Aventura Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Navigarea cursului

**🚀 Ești gata să începi să înveți?**

**Începători**: Începeți cu [Capitolul 1: Fundamente și pornire rapidă](#-chapter-1-foundation--quick-start)  
**Dezvoltatori AI**: Treci la [Dezvoltare bazată pe AI](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Dezvoltatori cu experiență**: Începeți cu [Capitolul 3: Configurare și autentificare](#️-chapter-3-configuration--authentication)

**Pașii următori**: [Începeți Capitolul 1 - Noțiuni de bază AZD](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->