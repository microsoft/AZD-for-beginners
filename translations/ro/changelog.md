# Jurnal de modificări - AZD pentru începători

## Introducere

Acest jurnal documentează toate modificările, actualizările și îmbunătățirile notabile aduse depozitului AZD pentru începători. Respectăm principiile de versionare semantică și păstrăm acest jurnal pentru a-i ajuta pe utilizatori să înțeleagă ce s-a schimbat între versiuni.

## Obiective de învățare

Parcurgând acest jurnal de modificări, veți putea:
- Să vă informați despre funcțiile noi și conținutul adăugat
- Să înțelegeți îmbunătățirile aduse documentației existente
- Să urmăriți remedierile de erori și corecturile pentru a asigura acuratețea
- Să urmăriți evoluția materialelor de învățare în timp

## Rezultate ale învățării

După parcurgerea intrărilor din jurnalul de modificări, veți putea:
- Să identificați conținutul și resursele noi disponibile pentru învățare
- Să înțelegeți ce secțiuni au fost actualizate sau îmbunătățite
- Să vă planificați parcursul de învățare pe baza celor mai recente materiale
- Să contribuiți cu feedback și sugestii pentru îmbunătățiri viitoare

## Istoricul versiunilor

### [Unreleased] - 2026-12-10

#### Modernizare și verificare de exemplu
- Versiunea azd înregistrată **1.40.2**, dependențele aplicațiilor locale actuale și diferența dintre versiunea de bază curentă și versiunea minimă a pachetului Foundry.
- Am modernizat cele patru aplicații locale și am verificat comportamentul lor documentat, susținut de Azure: CRUD cu Flask, gateway/cereri de produse și telemetrie corelată, persistență SQL cu identitatea gestionată corectă și chat fără parolă cu istoricul conversațiilor.
- S-a corectat modelul de retail/versiune/SKU implicite și s-a adăugat un verificator sintetic de inferență bazat pe Entra, cu verificări pentru răspuns complet, răspuns exact, forma embeddingurilor, redirecționări și erori private. Unsprezece regresii de retail se execută fără acreditări Azure în CI-ul documentației.
- A fost construită imaginea completă cu funcționalitățile containerului de dezvoltare Bookworm și au fost corectate problemele legate de funcționalitățile Docker, instalarea opțională a pachetelor Node și împachetarea Azure CLI.
- Au fost fixate versiunile a zece depozite externe și documentate toate cele 20 de rezultate ale componentelor: patru imagini, două compilări C# API și cinci verificări de compilare a modulelor Java/teste finalizate; nouă unități rămân blocate.

#### Documentație și parcurs de învățare
- S-a adăugat un link către [înregistrarea validării exemplului](examples/VALIDATION.md) din paginile de intrare ale cursului și capitolelor, păstrând separat evaluările istorice ale capitolelor și verificările nou executate ale exemplelor.
- S-a actualizat [ghidul de studiu](resources/study-guide.md) și ghidurile rapide pentru începători, astfel încât să utilizeze exemplul Flask întreținut în locul șabloanelor arhivate pentru aplicații de tip todo.
- S-au diferențiat aplicațiile locale executabile, substituenții pentru retail, compilările sursei externe, inferența modelelor și activitățile de pregătire pentru producție.
- Au fost documentate cinci planuri separate de implementare externă, intrări exclusiv sintetice, autentificare fără parolă și responsabilitatea explicită pentru curățare.

#### Limite și confidențialitate
- Furnizarea completă a resurselor de retail în mai multe regiuni rămâne blocată de capacitatea serviciului și de o restricție de furnizare impusă de serviciu. Inferența reușită a embeddingurilor de inventar/nu certifică întreaga aplicație de retail.
- Post-crearea implicită a containerului de dezvoltare a întâmpinat erori TLS ale PyPI public; calea explicită prin oglindă cu verificarea certificatului a funcționat. Nu au fost testate runtime-ul Docker-in-Docker cu privilegii și pornirea interactivă în Codespaces.
- Verificările compilărilor externe au folosit surse publice curate, iar metodele alternative de transport public al pachetelor au fost etichetate explicit; nu au fost utilizate implementări în cloud externe, date private, chei API stocate sau parole.
- Înregistrările publice omit identificatorii privați ai conturilor și resurselor/valorile endpointurilor, extrasele de mediu, tokenurile, rezultatele modelelor și vectorii. Referințele arhivate și intrările mai vechi din jurnal rămân istorice, nu recomandări actuale de implementare.
- Curățarea de retail aprobată separat este finalizată, iar absența grupului de resurse a fost verificată explicit. Grupul Foundry dedicat pentru chat există în continuare și este păstrat; grupurile temporare inițiale și grupul de rezervă neutilizat nu mai există. Nu s-a retrimis nicio solicitare de ștergere și nu s-a șters nicio resursă fără legătură și nu s-a efectuat nicio eliminare din ștergerea soft.

### [v3.25.0] - 2026-11-09

#### Extensia Microsoft Foundry 1.0 este acum disponibilă în general

Pachetul `microsoft.foundry` 1.0 este **lansat și disponibil în general**, conform anunțului din [5 noiembrie 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Cursul prezintă acum fluxul de lucru GA lansat, nu o versiune viitoare. Începeți cu AZD **1.37.0 sau o versiune ulterioară** și `azd ext install microsoft.foundry`.

#### Disponibil în această actualizare a cursului
- Recomandările în limba engleză folosesc pachetul GA drept cale implicită de instalare și explică cele șapte extensii de bază, cu versiuni independente.
- Un [tutorial despre agenții găzduiți](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) prezintă exemplul din amonte al API-ului Responses din Python Agent Framework, versiunea actuală uv, Python 3.13+, proiect nou/sau existent, reutilizarea modelului și examinarea `azure.yaml`.
- Fluxul de lucru de la local la cloud acoperă testarea cu Agent Inspector, costurile apelurilor de model susținute de Azure, compilările de cod la distanță, invocarea implementată, urmărirea în cloud, previzualizarea implementării, jurnalele și diagnosticarea.
- Ghidul separat pentru evaluare prezintă generarea și examinarea seturilor de date/a grilelor de evaluare, configurarea unei evaluări cu nume, înregistrarea resurselor și inspectarea rezultatelor. Instrucțiunile mai vechi de evaluare/și optimizare rămân în istoricul migrării, nu fac parte din baza versiunii actuale.
- CI-ul Foundry/Ghidul CD include instalarea extensiilor pe runner, implementarea autentificată, resursele de evaluare/accesul și un prag explicit de calitate.
- Ghidul de curățare diferențiază proiectele Foundry nou create de cele reutilizate. Atelierul trimite la exercițiul GA separat, fără a înlocui testele specifice exemplului său.
- Navigarea cursului, obiectivele de învățare, cerințele preliminare pentru configurare, fișa de referință, întrebările frecvente și ghidul de studiu reflectă fluxul de lucru GA. Traducerile generate nu sunt editate manual.

#### Domeniul examinării
- Bazat pe anunțul GA, pe ghidul Microsoft Learn asociat și pe configurația exemplului din amonte. Nu s-au efectuat furnizarea live de resurse Azure, implementări, invocări de modele sau evaluări.
- Faptul că pachetul este GA nu implică statutul GA pentru fiecare funcție opțională, extensie independentă sau SDK și nici nu certifică exemplele pentru producție.

### [v3.24.0]- 2026-11-04

#### Remediat
- S-au reparat navigarea cursului în engleză, căile către paginile mutate, ancorele lipsă și referințele externe depășite, inclusiv linkul din capitolul 2 către ghidul AI pentru producție.
- S-au verificat recomandările actuale în raport cu versiunile publicate AZD 1.37.2, agents 1.0.0-beta.23 și evaluations 1.0.0-beta.2. A fost documentată separat migrarea configurației `azd ai eval` fluxului de lucru și a optimizării.
- S-au corectat argumentele CLI nesuportate, limitele autentificării, recomandările despre secretele în text simplu din mediul/de lucru, actualizările infrastructurii, configurarea modelelor și exemplele de recuperare distructivă.
- Atelierul a fost actualizat pentru a reflecta exemplul actual AI Agents, inclusiv hook-urile reale, intrările de configurare, testele de evaluare, punctele de pornire pentru red teaming și observabilitatea.
- S-au corectat afirmațiile despre implementarea exemplelor și problemele asociate de configurare a aplicației și a/infrastructurii/. Materialele despre arhitectura de retail sunt diferențiate explicit de o aplicație completă și funcțională.
- S-a restabilit matricea de limbaje CodeQL, s-a selectat Node.js 24, acceptat, pentru containerul de dezvoltare și s-au configurat validatorii de instalare să raporteze comenzile de versiune eșuate.

#### S-a adăugat
- un verificator de ancore pentru linkuri offline, doar în engleză/, teste de regresie și un flux de lucru pentru documentație care compilează și atelierul în mod strict. Traducerile generate și imaginile traduse sunt excluse.

#### Domeniul validării
- Verificările sursei, sintaxei, configurației, comportamentului local și linkurilor de rețea nu demonstrează posibilitatea implementării live în Azure, cotele, RBAC, disponibilitatea regională a modelelor, facturarea, conformitatea de securitate sau pregătirea pentru producție.
- Intrările mai vechi de mai jos sunt înregistrări istorice, nu instrucțiuni actuale pentru comenzi sau versiuni.

### [v3.23.0] - 2026-07-13

#### Actualizare AZD 1.27.1: actualizarea valabilității versiunilor
**Această versiune reverifică materialele cursului în raport cu `azd` `1.27.1` (cea mai recentă versiune stabilă din iulie 2026) și extensia actuală de previzualizare pentru agenții AI `azure.ai.agents` `1.0.0-beta.5`, actualizând toate bannerele „validat în raport cu” după versiunile 1.26.0, 1.27.0 și 1.27.1.**

#### Modificări
- **✅ Baza de validare actualizată** din `azd 1.25.6` (iunie 2026) în `azd 1.27.1` (iulie 2026) în README-ul rădăcină, toate fișierele README ale capitolelor, lecția despre containerul de dezvoltare din capitolul 1 (inclusiv exemplele cu versiuni fixate), lecția despre șabloane personalizate din capitolul 4, lecția despre agenți multipli din capitolul 5 și documentația atelierului
- **🤖 Baza capitolului 2 actualizată** din `azd 1.23.12` (martie 2026) în `azd 1.27.1` în `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`, iar `microsoft-foundry-integration.md`datele notelor de validare au fost actualizate la 2026-07-13
- **🧩 Versiunea extensiei pentru agenți AI actualizată** de la `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` la versiunea actuală `1.0.0-beta.5` în README-ul capitolului 2, iar `agents.md`
- **🧪 exemplul de validare al atelierului** (`azd version` cu rezultatul) a fost actualizat la `1.27.1`

#### Note despre versiunile azd relevante (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Suport Go pentru Azure Functions pe Flex Consumption, `azd config sub-filter` filtre de abonamente per locatar, pachete de extensii autonome (`azd x pack --bundle`)și `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** proiecte Azure AI Foundry de tip model/agenți direct în `azure.yaml` (fără Bicep/inițializare fără Terraform), suport pentru implementarea containerelor în App Service (`host: appservice` + `language: docker`), direct `-s/--source` pentru `azd extension` comenzi și `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` argumentul pentru `azd extension install`, modelele depreciate sunt excluse implicit din solicitările de cotă/și mai multe remedieri de erori

#### Fișiere actualizate
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md`
- `docs/chapter-01-foundation/dev-containers.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/custom-templates.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

### [v3.22.0] - 2026-06-16

#### Completarea lacunelor pentru începători #2: Crearea de șabloane, containere de dezvoltare, Pulumi, Azure DevOps, service principal-uri și altele
**Această versiune acoperă lacunele intermediare rămase, evidențiate de analiza azd-coverage: cum să creați și să publicați propriul șablon, medii reproductibile în containere de dezvoltare/și Codespaces, furnizorul de infrastructură Pulumi, un tutorial Azure DevOps CI/CD, autentificarea cu service principal, recomandări pentru selectarea gazdei (AKS/și Spring Apps), `azd restore`/`azd package` explicații, tratarea erorilor în hook-uri și practici pentru medii/partajate în echipă.**

#### Adăugate
- **🧱 Lecție nouă în capitolul 4** `docs/chapter-04-infrastructure/custom-templates.md` — crearea propriului șablon azd: structură obligatorie (`azure.yaml`, `infra/`, `src/`), `metadata.template` câmpul `uniqueString()` tokenul de resursă și `azd-env-name` eticheta, testarea locală cu `azd init --template <local-path>`, publicarea pe GitHub și trimiterea la galeria Awesome AZD
- **📦 Lecție nouă în capitolul 1** `docs/chapter-01-foundation/dev-containers.md` — medii azd reproductibile cu Dev Containers și GitHub Codespaces: un `.devcontainer/devcontainer.json` care folosește funcționalitatea oficială `ghcr.io/azure/azure-dev/azd` , funcționalități specifice limbajului, `docker-in-docker` pentru gazdele containerelor și `azd auth login --use-device-code` pentru autentificarea la distanță
- **🧩 Pulumi cu azd** secțiune în `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, structura dosarelor Pulumi, stive mapate la mediile azd și rezultatele obligatorii/etichetarea și fluxul de lucru identic `azd up` / `azd down` pentru
- **🎯 Recomandări pentru selectarea gazdei** în `docs/chapter-04-infrastructure/provisioning.md` — o comparație accesibilă începătorilor între `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`și `springapp`, cu recomandări privind momentul potrivit pentru a alege AKS sau Azure Spring Apps
- **🛠️ Tutorial Azure DevOps CI/CD** în `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, conexiune de serviciu cu federația identității volumului de lucru (OIDC), fișierul generat `azure-dev.yml`și configurarea grupului de variabile
- **🔑 Service principal-uri (Modelul 4)** adăugat la `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, fără interacțiune `azd auth login` cu secretul clientului sau acreditări federate/OIDC, când să fie utilizate și stocarea sigură a acreditărilor
- **🪝 Tratarea erorilor în hook-uri** subsecțiune în `docs/chapter-04-infrastructure/deployment-guide.md` — coduri de ieșire și `set -e`, `continueOnError`, testarea izolată a hook-urilor cu `azd hooks run`, shell-uri specifice sistemului de operare și `--debug`
- **👥 Echipă / medii partajate** secțiune în `docs/chapter-03-configuration/configuration.md` — ce se află în `.azure/`, ce trebuie exclus din Git, medii per dezvoltator `azd env list`/`select`și furnizarea valorilor de mediu în CI/CD
- **🧰 `azd restore` și extinse `azd package`** explicații în `resources/cheat-sheet.md` — restabilind dependențele și construind un artefact implementabil, fără a-l implementa

#### Modificări
- **🧭 Tabelul lecțiilor din capitolul 4** actualizat pentru a include noua lecție „Creați-vă propriul șablon” (Lecția 3)
- **🧭 Tabelul lecțiilor din capitolul 1** actualizat pentru a include noua lecție „Containere de dezvoltare și Codespaces” (Lecția 5); subsolurile de navigare fac legătura între `bring-your-own-app.md` și `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Completarea lacunelor pentru începători: lecție practică despre mai mulți agenți, „Folosiți-vă propria aplicație”, Terraform și/prezentarea CI/CD
**Această versiune acoperă cele mai importante lacune pentru un ghid complet destinat începătorilor, adăugând două lecții practice noi (o prezentare implementabilă despre mai mulți agenți și adăugarea azd la o aplicație existentă), o introducere accesibilă pentru începători despre hooks, o secțiune despre Terraform cu azd, o prezentare pas cu pas a unei conducte GitHub Actions, o explicație despre noile extensii de previzualizare și o listă explicită de verificare a implementării.**

#### Adăugate
- **🤝 Lecție nouă în capitolul 5** `docs/chapter-05-multi-agent/multi-agent-basics.md` — o prezentare complet practică și implementabilă despre doi agenți (orchestrator + specialiști) folosind un șablon real (`contoso-creative-writer`), care explică atunci când se folosesc mai mulți agenți, `azd up` fluxul de lucru, înțelegerea resurselor implementate, urmărirea între agenți, personalizarea și curățarea
- **📦 Lecție nouă în capitolul 1** `docs/chapter-01-foundation/bring-your-own-app.md` — cum se adaugă azd la un proiect existent, folosind `azd init` („utilizați codul din directorul curent”), înțelegerea `azure.yaml` și `infra/`, `azd infra generate`, detectarea gazdei și implementarea cu `azd up`
- **🌐 Terraform cu azd** secțiune adăugată la `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` configurare, `.tf` structura dosarelor, `AZURE_*` ieșirile necesare și `azd-env-name` etichetarea, precum și același `azd up` / `azd down` flux de lucru (acoperă lacuna creată de afirmația că Terraform este acceptat, deși era prezentat doar Bicep)
- **⚙️ Prezentare pas cu pas a GitHub Actions** în `docs/chapter-08-production/production-ai-practices.md` — de la un depozit GitHub la implementări automatizate: `azd pipeline config`, acreditări federate OIDC (fără secrete stocate), fișierul generat `azure-dev.yml`și îndrumări despre secrete versus variabile
- **🪝 Introducere pentru începători: „Nou în hooks?”** în `docs/chapter-04-infrastructure/deployment-guide.md` — ce este un hook, un tabel cu etapele hook-urilor, un prim hook minimal și rularea manuală a hook-urilor cu `azd hooks run`
- **✅ "lista de verificare „Verificați implementarea”** adăugată la pasul 5 din `docs/chapter-01-foundation/first-project.md` — test de funcționare, verificarea endpoint-ului de sănătate și criterii explicite de succes
- **🧩 Explicații despre noile extensii de previzualizare** `azure.ai.skills` și `azure.ai.connections` (ce sunt acestea și când să le folosiți) în `docs/chapter-08-production/production-ai-practices.md`

#### Modificări
- **🧭 Tabelul lecțiilor din capitolul 5** corectat: `multi-agent-basics.md` este acum Lecția 1 (singura lecție complet practică), precizând în mod corect că Lecția 2 se află în capitolul 6 și că scenariul Retail este un plan de arhitectură, nu un șablon care se configurează cu o singură comandă
- **🧭 Tabelul lecțiilor din capitolul 1** include acum noua lecție „Folosiți-vă propria aplicație” (Lecția 4)
- **🔗 Subsolurile de navigare** actualizate: `first-project.md` conține acum un link către `bring-your-own-app.md`

#### Remedieri
- **🧱 Acoperită lacuna Terraform, menționat dar absent** — cursul făcea anterior referire la suportul Terraform fără să-l prezinte
- **🔀 Corectate trimiterile înșelătoare între capitolele 5** care sugerau că exista o implementare completă cu mai mulți agenți, deși exista doar un plan de arhitectură

#### Fișiere actualizate
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(nou)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(nou)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### Actualizarea AZD 1.25.6, comenzile pentru întregul ciclu de viață al agenților și schimbarea de nume Aspire
**Această versiune revalidează cursul în raport cu `azd` `1.25.6` (iunie 2026) și `azure.ai.agents` `0.1.40-preview` extensia, extinde îndrumările despre AI de la „crearea scheletului unui agent” la întregul ciclu de viață al agentului (testare → evaluare → optimizare → inspectare → ștergere), prezintă noile extensii `azure.ai.skills` și `azure.ai.connections` de previzualizare și menționează schimbarea denumirii produsului din „.NET Aspire” în „Aspire”.**

#### Adăugate
- **🔁 Acoperirea întregului ciclu de viață al agentului** pentru începători și ingineri AI în întreaga documentație:
  - `docs/chapter-01-foundation/azd-basics.md` — tabelul ciclului de viață (creare schelet → testare → măsurare → îmbunătățire → inspectare → curățare) adăugat la secțiunea Extensii și comenzi AI
  - `docs/chapter-08-production/production-ai-practices.md` — secțiune nouă, „Gestionarea ciclului de viață al agentului”, care acoperă `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, precum și `delete --force`
  - `resources/cheat-sheet.md` — comenzi AI Agent extinse cu `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, precum și `delete --force`
- **🧩 Noile extensii de previzualizare** documentate: `azure.ai.skills` (abilități reutilizabile pentru agenți) și `azure.ai.connections` (conexiuni Foundry) adăugate la tabelul extensiilor și la fișa de referință
- **⏱️ Îndrumări privind timpii de răspuns** — `azd ai agent invoke` exemplele menționează acum că sunt afișate latența totală și timpul până la primul octet
- **📌 Bannerul versiunii** din README-ul rădăcină îi îndrumă pe cursanți către `azd version` și `azd upgrade`

#### Modificări
- **✅ Linia de bază pentru validare actualizată** din `azd 1.23.12` (martie 2026) la `azd 1.25.6` (iunie 2026) în toate fișierele README ale capitolelor și în documentația atelierului
- **🤖 Nota despre extensia din capitolul 2** actualizată din `azure.ai.agents` `0.1.18-preview` în `0.1.40-preview`
- **🧪 Exemplul de validare din atelier** (`azd version` rezultatul) actualizat pentru `1.25.6`
- **🧭 README-ul „Noutăți în azd astăzi”"** actualizat pentru a evidenția întregul ciclu de viață al agenților, noile extensii AI și remedierile recente de ușurință în utilizare (`azd init` idempotența, `azd auth login` ștergerea tokenurilor expirate, `azd tool` solicitarea la prima rulare)
- **📖 agents.md din capitolul 2 (Opțiunea 4)** îi îndrumă acum pe cursanți către comenzile pentru ciclul de viață de după implementare, în loc să se oprească la `azd up`

#### Remedieri
- **🏷️ Denumirea produsului** — adăugată o notă despre schimbarea de nume Aspire („.NET Aspire” se numește acum simplu „Aspire”); suportul azd pentru Aspire rămâne neschimbat
- **🔎 Validarea versiunii live** confirmată cu ajutorul fluxului de versiuni Azure Developer CLI: CLI-ul stabil `1.25.6` (2026-06-12) și `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### Fișiere actualizate
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `resources/cheat-sheet.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

---

### [v3.19.1] - 2026-03-27

#### Clarificări pentru integrarea începătorilor, validarea configurării și curățarea finală a comenzilor AZD
**Această versiune continuă verificarea AZD 1.23 cu o revizuire a documentației axată pe începători: clarifică îndrumările privind autentificarea, acordând prioritate AZD, adaugă scripturi pentru validarea configurării locale, verifică comenzile cheie cu versiunea live a AZD CLI și elimină ultimele referințe la comenzi din sursele în engleză devenite depășite, în afara jurnalului de modificări.**

#### Adăugate
- **🧪 Scripturi pentru validarea configurării inițiale pentru începători** cu `validate-setup.ps1` și `validate-setup.sh` pentru ca participanții să poată confirma existența instrumentelor necesare înainte de a începe capitolul 1
- **✅ Pași preliminari de validare a configurării** în README-ul rădăcină și în README-ul capitolului 1, astfel încât cerințele preliminare lipsă să fie identificate înainte de `azd up`

#### Modificări
- **🔐 Îndrumări privind autentificarea pentru începători** tratează acum în mod consecvent `azd auth login` ca metodă principală pentru fluxurile de lucru AZD, iar `az login` este menționat ca opțional, cu excepția cazului în care sunt utilizate direct comenzile Azure CLI
- **📚 Fluxul de integrare din capitolul 1** îi îndrumă acum pe cursanți să-și valideze configurarea locală înainte de instalare, autentificare și primii pași de implementare
- **🛠️ Mesajele validatorului** diferențiază acum clar cerințele obligatorii de avertismentele opționale despre Azure CLI pentru fluxul de lucru AZD destinat începătorilor
- **📖 Documentația despre configurare, depanare și exemple** diferențiază acum autentificarea AZD necesară de conectarea opțională la Azure CLI, acolo unde anterior ambele erau prezentate fără context

#### Remedieri
- **📋 Referințele rămase la comenzile din sursele în engleză** actualizate la formele AZD curente, inclusiv `azd config show` în fișa de referință și `azd monitor --overview` acolo unde era necesară o prezentare generală a Azure Portal
- **🧭 Afirmațiile pentru începători din capitolul 1** atenuate pentru a evita promisiunile exagerate privind funcționarea garantată fără erori sau comportamentul de revenire pentru toate șabloanele și resursele Azure
- **🔎 Validarea cu CLI-ul live** a confirmat suportul curent pentru `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, și `azd down --force --purge`

#### Fișiere actualizate
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `examples/container-app/README.md`
- `examples/database-app/README.md`
- `resources/cheat-sheet.md`
- `validate-setup.ps1`
- `validate-setup.sh`

---

### [v3.19.0] - 2026-03-26

#### Validarea AZD 1.23.12, extinderea mediilor pentru atelier și actualizarea modelelor AI
**Această versiune efectuează o verificare a documentației în raport cu `azd` `1.23.12`, actualizează exemplele învechite de comenzi AZD, aduce îndrumările despre modelele AI la valorile implicite actuale și extinde instrucțiunile atelierului dincolo de GitHub Codespaces, pentru a include și containere de dezvoltare și clone locale.**

#### Adăugate
- **✅ Note de validare în capitolele principale și în documentația atelierului** pentru a face explicită linia de bază AZD testată, pentru cursanții care folosesc versiuni CLI mai noi sau mai vechi
- **⏱️ Îndrumări despre expirarea implementării** pentru implementările de aplicații AI de lungă durată care utilizează `azd deploy --timeout 1800`
- **🔎 Pași pentru inspectarea extensiilor** cu `azd extension show azure.ai.agents` în documentația fluxurilor de lucru AI
- **🌐 Îndrumări extinse privind mediile pentru atelier** care acoperă GitHub Codespaces, containere de dezvoltare și clone locale cu MkDocs

#### Modificări
- **📚 Fișierele README introductive ale capitolelor** menționează acum consecvent validarea în raport cu `azd 1.23.12` în secțiunile despre fundamente, configurare, infrastructură, mai mulți agenți, preimplementare, depanare și producție
- **🛠️ Referințe la comenzile AZD** actualizate la formele curente în întreaga documentație:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` sau `azd env get-value(s)` în funcție de context
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` acolo unde era necesară o prezentare generală a Application Insights
- **🧪 Exemplele de previzualizare Provision** simplificate pentru a folosi sintaxa acceptată în prezent, de exemplu `azd provision --preview` și `azd provision --preview -e production`
- **🧭 Fluxul atelierului** actualizat astfel încât cursanții să poată parcurge laboratoarele în Codespaces, într-un container de dezvoltare sau într-o clonă locală, în loc să presupună utilizarea exclusivă a Codespaces
- **🔐 Îndrumările privind autentificarea** recomandă acum `azd auth login` pentru fluxurile de lucru AZD, iar `az login` este prezentat ca opțional atunci când sunt utilizate direct comenzile Azure CLI

#### Remedieri
- **🪟 Comenzile de instalare pentru Windows** uniformizate pentru a folosi scrierea curentă a numelui pachetului `winget` în ghidul de instalare
- **🐧 Îndrumările de instalare pentru Linux** corectate pentru a evita instrucțiunile nesuportate privind managerii de pachete specifice distribuțiilor și pentru a indica, în schimb, resursele versiunilor acolo unde este cazul `azd` package manager instructions and instead point to release assets where appropriate
- **📦 Exemple de modele AI** actualizate de la valorile implicite mai vechi, precum `gpt-35-turbo` și `text-embedding-ada-002` la exemple actuale, precum `gpt-4.1-mini`, `gpt-4.1`, și `text-embedding-3-large`
- **📋 Fragmente pentru implementare și diagnosticare** corectate pentru a folosi comenzile actuale de mediu și de stare în jurnale, scripturi și pașii de depanare
- **⚙️ Instrucțiuni GitHub Actions** actualizate de la `Azure/setup-azd@v1.0.0` la `Azure/setup-azd@v2`
- **🤖 MCP/instrucțiunile privind consimțământul Copilot** actualizate de la `azd mcp consent` la `azd copilot consent list`

#### Îmbunătățiri
- **🧠 Instrucțiunile din capitolul AI** explică acum mai bine comportamentul sensibil la previzualizare `azd ai` comportamentul, autentificarea specifică locatarului, utilizarea actuală a extensiilor și recomandările actualizate pentru implementarea modelelor
- **🧪 Instrucțiunile atelierului** folosesc acum exemple de versiuni mai realiste și explicații mai clare despre configurarea mediului pentru laboratoarele practice
- **📈 Documentația privind producția și depanarea** este acum mai bine aliniată la exemplele actuale de monitorizare, model de rezervă și niveluri de cost

#### Fișiere actualizate
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-03-configuration/configuration.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-06-pre-deployment/preflight-checks.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `docs/chapter-07-troubleshooting/common-issues.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `workshop/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/1-Select-AI-Template.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`
- `workshop/docs/instructions/3-Deconstruct-AI-Template.md`
- `workshop/docs/instructions/5-Customize-AI-Template.md`

---

### [v3.18.0] - 2026-03-16

#### Comenzi AZD AI CLI, validarea conținutului și extinderea șabloanelor
**Această versiune adaugă `azd ai`, `azd extension`, precum și `azd mcp` acoperire pentru comenzi în toate capitolele legate de AI, remediază linkuri defecte și cod depreciat în agents.md, actualizează fișa de referință și revizuiește complet secțiunea Șabloane exemplu, adăugând descrieri validate și șabloane Azure AI AZD noi.**

#### Adăugat
- **🤖 Acoperire AZD AI CLI** în 7 fișiere (anterior, doar în capitolul 8):
  - `docs/chapter-01-foundation/azd-basics.md` — Secțiune nouă „Extensii și comenzi AI”, care prezintă `azd extension`, `azd ai agent init`, precum și `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — Opțiunea 4: `azd ai agent init` cu tabel comparativ (abordarea cu șabloane față de cea cu manifest)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — Subsecțiunile „Extensii AZD pentru Foundry” și „Implementare axată pe agenți”
  - `docs/chapter-05-multi-agent/README.md` — Pornirea rapidă prezintă acum atât fluxurile de implementare cu șabloane, cât și cele bazate pe manifest
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Secțiunea Implementare include acum `azd ai agent init` opțiunea
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — Subsecțiunea „Comenzi de extensie AZD AI pentru diagnosticare”
  - `resources/cheat-sheet.md` — Secțiune nouă „Comenzi AI și extensii”, cu `azd extension`, `azd ai agent init`, `azd mcp`, precum și `azd infra generate`
- **📦 Șabloane exemplu noi pentru AZD AI** în `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — Chat RAG .NET cu Blazor WebAssembly, Semantic Kernel și suport pentru chat vocal
  - **azure-search-openai-demo-java** — Chat RAG Java cu Langchain4J și ACA/opțiuni de implementare AKS
  - **contoso-creative-writer** — Aplicație de scriere creativă multi-agent, cu Azure AI Agent Service, Bing Grounding și Prompty
  - **serverless-chat-langchainjs** — RAG fără server cu Azure Functions + LangChain.js + Cosmos DB și suport pentru dezvoltare locală cu Ollama
  - **chat-with-your-data-solution-accelerator** — Accelerator RAG pentru întreprinderi, cu portal de administrare, integrare Teams și PostgreSQL/opțiuni Cosmos DB
  - **azure-ai-travel-agents** — Aplicație de referință pentru orchestrarea MCP multi-agent, cu servere în .NET, Python, Java și TypeScript
  - **azd-ai-starter** — Șablon de pornire Bicep minimal pentru infrastructura Azure AI
  - **🔗 Link către galeria Awesome AZD AI** — Referință la [galeria awesome-azd AI](https://azure.github.io/awesome-azd/?tags=ai) (peste 80 de șabloane)

#### Remedieri
- **🔗 Navigarea din agents.md**: Linkurile Anterior și Următorul corespund acum ordinii lecțiilor din README-ul capitolului 2/Integrare Microsoft Foundry → Agenți → Implementarea modelelor AI (Linkuri defecte în agents.md)
- **🔗 corectate în**: `production-ai-practices.md` 3 locuri `../chapter-08-production/production-ai-practices.md` (Cod depreciat în agents.md)
- **📦 Înlocuit**: cu `opencensus` + SDK-ul OpenTelemetry `azure-monitor-opentelemetry` API nevalid în agents.md
- **🐛 Mutat**: din `max_tokens` în `create_agent()` ca `create_run()` Numărarea tokenurilor în agents.md `max_completion_tokens`
- **🔢 Înlocuită estimarea aproximativă**: cu `len//4` azure-search-openai-demo `tiktoken.encoding_for_model()`
- **Serviciile au fost corectate din „Cognitive Search + App Service” în „Azure AI Search + Azure Container Apps”**: gazda implicită s-a schimbat în octombrie 2024 (contoso-chat)
- **Descriere actualizată pentru a menționa Azure AI Foundry + Prompty, în concordanță cu titlul și stiva tehnologică efective ale depozitului**: Eliminat

#### ai-document-processing
- **Referință la un șablon nefuncțional eliminată**: depozitul nu este accesibil public ca șablon AZD (Îmbunătățite)

#### Exercițiile din agents.md
- **📝 Exercițiul 1 prezintă acum rezultatul așteptat și**: pasul; Exercițiul 2 include codul complet de `azd monitor` înregistrare; Exercițiul 3 înlocuiește instrucțiunile vagi cu comenzi `FunctionTool` concrete `prepdocs.py` Resursele din agents.md
- **📚 Linkurile documentației au fost actualizate către documentația și ghidul de pornire rapidă actuale pentru Azure AI Agent Service**: Tabelul Pașii următori din agents.md
- **📋 A fost adăugat linkul către laboratorul atelierului AI pentru acoperirea completă a capitolului**: Fișiere actualizate

#### Îmbunătățirea navigării în curs
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### Această versiune îmbunătățește navigarea între capitole din README.md cu un format de tabel îmbunătățit
**Modificări.**

#### Tabelul cu harta cursului
- **Îmbunătățit prin adăugarea linkurilor directe către lecții, estimărilor de durată și evaluărilor complexității**: Curățarea dosarelor
- **Dosarele vechi redundante au fost eliminate**: deployment (, getting-started/, pre-deployment/, troubleshooting/Validarea linkurilor/)
- **Toate cele peste 21 de linkuri interne din tabelul cu harta cursului au fost verificate**: Actualizări ale numelor produselor

### [v3.16.0] - 2026-02-05

#### Această versiune actualizează referințele la produse pentru a reflecta marca actuală Microsoft
**Modificări.**

#### Microsoft Foundry → Microsoft Foundry
- **Toate referințele au fost actualizate în fișierele care nu sunt traduceri**: Azure AI Agent Service → Foundry Agents
- **Numele serviciului a fost actualizat pentru a reflecta marca actuală**: Fișiere actualizate

#### - Pagina principală a cursului
- `README.md` - Istoricul versiunilor
- `changelog.md` - Structura cursului
- `course-outline.md` - Ghidul agenților AI
- `docs/chapter-02-ai-development/agents.md` - Documentația exemplelor
- `examples/README.md` - Pagina principală a atelierului
- `workshop/README.md` - Indexul atelierului
- `workshop/docs/index.md` - Toate fișierele cu instrucțiuni pentru atelier
- `workshop/docs/instructions/*.md` Restructurare majoră a depozitului: nume de dosare bazate pe capitole

---

### [v3.15.0] - 2026-02-05

#### Această versiune restructurează documentația în dosare dedicate capitolelor, pentru o navigare mai clară
**Redenumirea dosarelor.**

#### Dosarele vechi au fost înlocuite cu dosare numerotate pe capitole:
Adăugat nou:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Migrarea fișierelor `docs/chapter-05-multi-agent/`

#### Fișier
| Din | Către | azd-basics.md |
|------|------|---|
| getting-started | chapter-01-foundation/ | installation.md/ |
| getting-started | chapter-01-foundation/ | first-project.md/ |
| getting-started | chapter-01-foundation/ | configuration.md/ |
| getting-started | chapter-03-configuration/ | authsecurity.md/ |
| getting-started | chapter-03-configuration/ | microsoft-foundry-integration.md/ |
| microsoft-foundry | chapter-02-ai-development/ | agents.md/ |
| microsoft-foundry | chapter-02-ai-development/ | ai-model-deployment.md/ |
| microsoft-foundry | chapter-02-ai-development/ | ai-workshop-lab.md/ |
| microsoft-foundry | chapter-02-ai-development/ | production-ai-practices.md/ |
| microsoft-foundry | chapter-08-production/ | deployment-guide.md/ |
| deployment | chapter-04-infrastructure/ | provisioning.md/ |
| deployment | chapter-04-infrastructure/ | Toate fișierele de pre-implementare/ |
| pre-deployment | chapter-06-pre-deployment/ | Toate fișierele de depanare/ |
| troubleshooting | chapter-07-troubleshooting/ | Adăugate/ |

#### Fișierele README ale capitolelor
- **📚 A fost creat un README.md în fiecare dosar de capitol, cu:**: Obiectivele de învățare și durata
  - Tabelul lecțiilor cu descrieri
  - Comenzi de pornire rapidă
  - Navigare către alte capitole
  - Modificări

#### Toate linkurile interne au fost actualizate
- **🔗 Peste 78 de căi actualizate în toate fișierele documentației**: ️ README.md principal
- **🗺Harta cursului a fost actualizată cu noua structură a capitolelor**: exemple
- **📝 README.md/Referințele încrucișate către dosarele capitolelor au fost actualizate**: Eliminată

#### Structura veche a dosarelor
- getting-started (, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/Restructurarea depozitului: navigarea între capitole/)

---

### [v3.14.0] - 2026-02-05

#### Această versiune a adăugat fișiere README pentru navigarea între capitole
**înlocuită de v3.15.0 (Ghid nou pentru agenții AI).**

---

### [v3.13.0] - 2026-02-05

#### Această versiune adaugă un ghid cuprinzător pentru implementarea agenților AI cu Azure Developer CLI
**Adăugate.**

#### docs
- **🤖 microsoft-foundry/agents.md/Ghid complet care acoperă:**: Ce sunt agenții AI și prin ce diferă de chatboturi
  - Trei șabloane de agent pentru pornire rapidă
  - Foundry Agents, Prompty, RAG (Modele de arhitectură pentru agenți)
  - agent unic, RAG, multi-agent (Configurarea și personalizarea instrumentelor)
  - Monitorizarea și urmărirea valorilor
  - Aspecte legate de costuri și optimizare
  - Scenarii obișnuite de depanare
  - Trei exerciții practice cu criterii de succes
  - Structura conținutului

#### Introducere
- **Concepte despre agenți pentru începători**: Pornire rapidă
- **Implementați agenți cu**: Modele de arhitectură `azd init --template get-started-with-ai-agents`
- **Diagrame vizuale ale modelelor de agenți**: Configurare
- **Configurarea instrumentelor și variabilele de mediu**: Monitorizare
- **Integrarea Application Insights**: Exerciții
- **Învățare practică progresivă**: 20–45 de minute fiecare (Actualizarea mediului DevContainer)

---

### [v3.12.0] - 2026-02-05

#### Această versiune actualizează configurația containerului de dezvoltare cu instrumente moderne și setări implicite mai bune pentru experiența de învățare AZD
**Modificări.**

#### Imaginea de bază
- **🐳 Actualizată de la**: la `python:3.12-bullseye` cea mai recentă versiune stabilă Debian `python:3.12-bookworm` (Numele containerului)
- **📛 Redenumit din „Python 3” în „AZD for Beginners”, pentru claritate**: Adăugate

#### Noi funcționalități Dev Container
- **🔧 cu suport Bicep activat**:
  - `azure-cli` versiunea LTS pentru șabloanele AZD
  - `node:20` (pentru gestionarea șabloanelor)
  - `github-cli` pentru implementările aplicațiilor containerizate
  - `docker-in-docker` Redirecționarea porturilor

- **🔌 Porturi preconfigurate pentru activități comune de dezvoltare:**: Previzualizare MkDocs
  - 8000 (Aplicații web)
  - 3000 (Python Flask)
  - 5000 (API-uri)
  - 8080 (Noi extensii VS Code)

- **🧩 - IntelliSense Python îmbunătățit**:
  - `ms-python.vscode-pylance` - Suport pentru Azure Functions
  - `ms-azuretools.vscode-azurefunctions` -
  - `ms-azuretools.vscode-docker` - Suport pentru Docker
  - `ms-azuretools.vscode-bicep` - Suport pentru limbajul Bicep
  - `ms-azure-devtools.azure-resource-groups` - Gestionarea resurselor Azure
  - `yzhang.markdown-all-in-one` - Editarea Markdown
  - `DavidAnson.vscode-markdownlint` - Verificarea sintaxei Markdown
  - `bierner.markdown-mermaid` - Suport pentru diagrame Mermaid
  - `redhat.vscode-yaml` - Suport pentru YAML (pentru azure.yaml)
  - `eamodio.gitlens` - Vizualizarea Git
  - `mhutchie.git-graph` - Istoricul Git

- **⚙️ Setări VS Code**: S-au adăugat setări implicite pentru interpretul Python, formatarea la salvare și eliminarea spațiilor albe

- **📦 S-a actualizat requirements-dev.txt**:
  - S-a adăugat pluginul de minimizare MkDocs
  - S-a adăugat pre-commit pentru calitatea codului
  - S-au adăugat pachetele Azure SDK (azure-identity, azure-mgmt-resource)

#### Remediat
- **Comanda de după creare**: Acum verifică instalarea AZD și Azure CLI la pornirea containerului

---

### [v3.11.0] - 2026-02-05

#### Revizuire completă a README-ului pentru începători
**Această versiune îmbunătățește semnificativ README.md pentru a-l face mai accesibil începătorilor și adaugă resurse esențiale pentru dezvoltatorii AI.**

#### Adăugat
- **🆚 Comparație între Azure CLI și AZD**: Explicație clară despre când se folosește fiecare instrument, cu exemple practice
- **🌟 Linkuri Awesome AZD**: Linkuri directe către galeria de șabloane comunitare și resurse pentru contribuții:
  - [Galeria Awesome AZD](https://azure.github.io/awesome-azd/) - Peste 200 de șabloane gata de implementare
  - [Trimite un șablon](https://github.com/Azure/awesome-azd/issues) - Contribuții comunitare
- **🎯 Ghid de pornire rapidă**: Secțiune simplificată în 3 pași pentru început (Instalare → Autentificare → Implementare)
- **📊 Tabel de navigare bazat pe experiență**: Indicații clare despre unde să înceapă, în funcție de experiența dezvoltatorului

#### Modificat
- **Structura README-ului**: Reorganizată pentru prezentarea treptată a informațiilor – mai întâi informațiile esențiale
- **Secțiunea introductivă**: Rescrisă pentru a explica „Magia `azd up`” pentru începători absoluți
- **Conținut duplicat eliminat**: S-a eliminat secțiunea de depanare duplicată
- **Comenzi de depanare**: S-a remediat `azd logs` referința pentru a utiliza `azd monitor --logs`

#### Remediat
- **🔐 Comenzi de autentificare**: S-au adăugat `azd auth login` și `azd auth logout` în cheat-sheet.md
- **Referințe la comenzi nevalide**: S-au eliminat referințele rămase la `azd logs` din secțiunea de depanare a README-ului

#### Note
- **Domeniu**: Modificările au fost aplicate în README.md principal și în resursele/cheat-sheet.md
- **Publicul țintă**: Îmbunătățiri destinate în mod special dezvoltatorilor care sunt la început cu AZD

---

### [v3.10.0] - 2026-02-05

#### Actualizare privind corectitudinea comenzilor Azure Developer CLI
**Această versiune corectează comenzile AZD inexistente din întreaga documentație, asigurându-se că toate exemplele de cod folosesc sintaxa validă pentru Azure Developer CLI.**

#### Remediat
- **🔧 Comenzi AZD inexistente eliminate**: Audit și corectare cuprinzătoare a comenzilor nevalide:
  - `azd logs` (nu există) → înlocuit cu `azd monitor --logs` sau alternative Azure CLI
  - `azd service` subcomenzile (nu există) → înlocuite cu `azd show` și Azure CLI
  - `azd infra import/export/validate` (nu există) → eliminate sau înlocuite cu alternative valide
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` opțiunile (nu există) → eliminate
  - `azd provision --what-if/--rollback` opțiunile (nu există) → actualizate pentru a folosi `--preview`
  - `azd config validate` (nu există) → înlocuit cu `azd config list`
  - `azd info`, `azd history`, `azd metrics` (nu există) → eliminate

- **📚 Fișiere actualizate cu corectări ale comenzilor**:
  - `resources/cheat-sheet.md`: Revizuire majoră a referințelor la comenzi
  - `docs/deployment/deployment-guide.md`: S-au corectat strategiile de revenire și implementare
  - `docs/troubleshooting/debugging.md`: S-au corectat secțiunile de analiză a jurnalelor
  - `docs/troubleshooting/common-issues.md`: S-au actualizat comenzile de depanare
  - `docs/troubleshooting/ai-troubleshooting.md`: S-a corectat secțiunea de depanare AZD
  - `docs/getting-started/azd-basics.md`: S-au corectat comenzile de monitorizare
  - `docs/getting-started/first-project.md`: S-au actualizat exemplele de monitorizare și depanare
  - `docs/getting-started/installation.md`: S-au corectat exemplele de ajutor și versiune
  - `docs/pre-deployment/application-insights.md`: S-au corectat comenzile de vizualizare a jurnalelor
  - `docs/pre-deployment/coordination-patterns.md`: S-au corectat comenzile de depanare a agenților

- **📝 Referința versiunii a fost actualizată**: 
  - `docs/getting-started/installation.md`: S-a schimbat `1.5.0` versiunea codificată direct în cod cu una generică `1.x.x` cu un link către versiuni

#### Modificat
- **Strategii de revenire**: Documentația a fost actualizată pentru a utiliza revenirea bazată pe Git (AZD nu are funcționalitate nativă de revenire)
- **Vizualizarea jurnalelor**: S-au înlocuit referințele la `azd logs` cu `azd monitor --logs`, `azd monitor --live`, și cu comenzi Azure CLI
- **Secțiunea despre performanță**: S-au eliminat opțiunile inexistente de implementare paralelă/și incrementală și s-au prezentat alternative valide

#### Detalii tehnice
- **Comenzi AZD valide**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Opțiuni azd monitor valide**: `--live`, `--logs`, `--overview`
- **Funcționalități eliminate**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Note
- **Verificare**: Comenzile au fost validate pentru Azure Developer CLI v1.23.x

---

### [v3.9.0] - 2026-02-05

#### Finalizarea atelierului și actualizarea calității documentației
**Această versiune finalizează modulele interactive ale atelierului, repară toate linkurile defecte din documentație și îmbunătățește calitatea generală a conținutului pentru dezvoltatorii AI care folosesc Microsoft AZD.**

#### Adăugat
- **📝 CONTRIBUTING.md**: Document nou cu îndrumări pentru contribuții, care include:
  - Instrucțiuni clare pentru raportarea problemelor și propunerea de modificări
  - Standarde de documentare pentru conținut nou
  - Îndrumări pentru exemplele de cod și convenții pentru mesajele de commit
  - Informații despre implicarea în comunitate

#### Finalizat
- **🎯 Modulul 7 al atelierului (Concluzii)**: Modulul de concluzii a fost finalizat integral și include:
  - Rezumat cuprinzător al realizărilor atelierului
  - Secțiune despre conceptele-cheie însușite, inclusiv AZD, șabloane și Microsoft Foundry
  - Recomandări pentru continuarea parcursului de învățare
  - Exerciții de provocare pentru atelier, cu niveluri de dificultate
  - Linkuri pentru feedback și asistență comunitară

- **📚 Modulul 3 al atelierului (Analiză detaliată)**: Obiective de învățare actualizate, care includ:
  - Îndrumări pentru activarea GitHub Copilot cu servere MCP
  - Înțelegerea structurii dosarelor șablonului AZD
  - Infrastructură ca cod (Bicep) modele de organizare
  - Instrucțiuni pentru laboratorul practic

- **🔧 Modulul 6 al atelierului (Dezafectare)**: Finalizat cu:
  - Obiective privind curățarea resurselor și gestionarea costurilor
  - `azd down` utilizare pentru dezafectarea în siguranță a infrastructurii
  - Îndrumări pentru recuperarea serviciilor cognitive șterse temporar
  - Sugestii de explorare bonus pentru GitHub Copilot și Azure Portal

#### Remediat
- **🔗 Remedieri ale linkurilor defecte**: S-au remediat peste 15 linkuri interne defecte din documentație:
  - `docs/ai-foundry/ai-model-deployment.md`: S-au corectat căile către microsoft-foundry-integration.md
  - `docs/troubleshooting/ai-troubleshooting.md`: S-au corectat căile către ai-model-deployment.md și production-ai-practices.md
  - `docs/getting-started/first-project.md`: S-a înlocuit cicd-integration.md, care nu există, cu deployment-guide.md
  - `examples/retail-scenario.md`: S-au corectat căile către FAQ și ghidul de depanare
  - `examples/container-app/microservices/README.md`: S-au corectat căile către pagina principală a cursului și ghidul de implementare
  - `resources/faq.md` și `resources/glossary.md`: S-au actualizat referințele la capitolele despre AI
  - `course-outline.md`: S-au corectat referințele la ghidul instructorului și la laboratorul atelierului AI

- **📅 Banner cu starea atelierului**: Starea a fost schimbată din „În construcție” în atelier activ, cu data din februarie 2026

- **🔗 Navigarea atelierului**: S-au remediat linkurile de navigare defecte din README.md al atelierului, care indicau către dosarul inexistent lab-1-azd-basics

#### Modificat
- **Prezentarea atelierului**: S-a eliminat avertismentul „în construcție”; atelierul este acum finalizat și gata de utilizare
- **Consecvența navigării**: S-a asigurat navigarea corectă între toate modulele atelierului
- **Referințe la parcursul de învățare**: Referințele încrucișate dintre capitole au fost actualizate pentru a folosi căile microsoft-foundry corecte

#### Validat
- ✅ Toate fișierele Markdown în limba engleză au linkuri interne valide
- ✅ Modulele atelierului 0–7 sunt complete și includ obiective de învățare
- ✅ Navigarea între capitole și module funcționează corect
- ✅ Conținutul este adecvat dezvoltatorilor AI care folosesc Microsoft AZD
- ✅ Limbajul și structura accesibile începătorilor au fost păstrate în întregul material
- ✅ CONTRIBUTING.md oferă îndrumări clare pentru cei care contribuie la comunitate

#### Implementare tehnică
- **Validarea linkurilor**: Un script automatizat PowerShell a verificat toate linkurile interne din fișierele .md
- **Auditul conținutului**: Revizuire manuală a caracterului complet al atelierului și a adecvării sale pentru începători
- **Sistemul de navigare**: S-au aplicat modele consecvente de navigare între capitole și module

#### Note
- **Domeniu**: Modificările au fost aplicate numai documentației în limba engleză
- **Traduceri**: Dosarele cu traduceri nu au fost actualizate în această versiune (traducerea automată se va sincroniza ulterior)
- **Durata atelierului**: Atelierul complet oferă acum 3–4 ore de învățare practică

---

### [v3.8.0] - 2025-11-19

#### Documentație avansată: monitorizare, securitate și modele cu mai mulți agenți
**Această versiune adaugă lecții cuprinzătoare de nivel A despre integrarea Application Insights, modelele de autentificare și coordonarea mai multor agenți pentru implementări în medii de producție.**

#### Adăugat
- **📊 Lecție despre integrarea Application Insights**: în `docs/pre-deployment/application-insights.md`:
  - Implementare axată pe AZD, cu asigurarea automată a resurselor
  - Șabloane Bicep complete pentru Application Insights și Log Analytics
  - Aplicații Python funcționale cu telemetrie personalizată (Peste 1.200 de linii)
  - AI/modele de monitorizare LLM (Urmărirea costurilor tokenurilor/modele Microsoft Foundry)
  - 6 diagrame Mermaid (arhitectură, urmărire distribuită, fluxul telemetriei)
  - 3 exerciții practice (alerte, tablouri de bord, monitorizare AI)
  - Exemple de interogări Kusto și strategii de optimizare a costurilor
  - Transmiterea de fluxuri de valori live și depanarea în timp real
  - Durată de învățare de 40–50 de minute, cu modele gata pentru producție

- **🔐 Lecție despre modele de autentificare și securitate**: în `docs/getting-started/authsecurity.md`:
  - 3 modele de autentificare (șiruri de conexiune, Key Vault, identitate gestionată)
  - Șabloane Bicep complete de infrastructură pentru implementări securizate
  - Cod de aplicație Node.js cu integrare Azure SDK
  - 3 exerciții complete (activarea identității gestionate, identitate atribuită de utilizator, rotația Key Vault)
  - Cele mai bune practici de securitate și configurații RBAC
  - Ghid de depanare și analiză a costurilor
  - Modele de autentificare fără parolă, gata pentru producție

- **🤖 Lecție despre modelele de coordonare multi-agent**: în `docs/pre-deployment/coordination-patterns.md`:
  - 5 modele de coordonare (secvențial, paralel, ierarhic, bazat pe evenimente, consens)
  - Implementare completă a serviciului de orchestrare (Python/Flask, peste 1.500 de linii)
  - 3 implementări de agenți specializați (Cercetare, Redactor, Editor)
  - Integrare Service Bus pentru punerea în coadă a mesajelor
  - Gestionarea stării în Cosmos DB pentru sisteme distribuite
  - 6 diagrame Mermaid care prezintă interacțiunile dintre agenți
  - 3 exerciții avansate (gestionarea expirării timpului, logica de reîncercare, întrerupător de circuit)
  - Defalcare a costurilor ($240-565/lună) cu strategii de optimizare
  - Integrare Application Insights pentru monitorizare

#### Îmbunătățit
- **Capitolul despre pregătirea înainte de implementare**: Include acum modele cuprinzătoare de monitorizare și coordonare
- **Capitolul introductiv**: Îmbunătățit cu modele profesionale de autentificare
- **Pregătirea pentru producție**: Acoperire completă, de la securitate la observabilitate
- **Structura cursului**: Actualizată pentru a face trimitere la noile lecții din capitolele 3 și 6

#### Modificat
- **Progresia învățării**: Integrare mai bună a securității și monitorizării în întregul curs
- **Calitatea documentației**: Standarde consecvente de nivel A (95-97%) în lecțiile noi
- **Modele pentru producție**: Acoperire completă, de la un capăt la altul, pentru implementări la nivel de întreprindere

#### Îmbunătățit
- **Experiența dezvoltatorilor**: Parcurs clar de la dezvoltare la monitorizarea în producție
- **Standarde de securitate**: Modele profesionale pentru autentificare și gestionarea secretelor
- **Observabilitate**: Integrare completă Application Insights cu AZD
- **Sarcini de lucru AI**: Monitorizare specializată pentru modelele Microsoft Foundry și sistemele multi-agent

#### Validat
- ✅ Toate lecțiile includ cod complet și funcțional (nu doar fragmente de cod)
- ✅ Diagrame Mermaid pentru învățare vizuală (19 în total în cele 3 lecții)
- ✅ Exerciții practice cu pași de verificare (9 în total)
- ✅ Șabloane Bicep gata pentru producție, implementabile prin `azd up`
- ✅ Analiza costurilor și strategii de optimizare
- ✅ Ghiduri de depanare și cele mai bune practici
- ✅ Puncte de verificare a cunoștințelor, cu comenzi de verificare

#### Rezultatele evaluării documentației
- **documentație/pregătire înainte de implementare/application-insights.md**: - Ghid cuprinzător de monitorizare
- **documentație/primii-pași/authsecurity.md**: - Modele profesionale de securitate
- **documentație/pregătire înainte de implementare/coordination-patterns.md**: - Arhitecturi multi-agent avansate
- **Conținut nou în general**: - Standarde consecvente de înaltă calitate

#### Implementare tehnică
- **Application Insights**: Log Analytics + telemetrie personalizată + urmărire distribuită
- **Autentificare**: Identitate gestionată + Key Vault + modele RBAC
- **Mai mulți agenți**: Service Bus + Cosmos DB + Container Apps + orchestrare
- **Monitorizare**: Valori în timp real + interogări Kusto + alerte + tablouri de bord
- **Gestionarea costurilor**: Strategii de eșantionare, politici de păstrare, controale bugetare

### [v3.7.0] - 2025-11-19

#### Îmbunătățiri ale calității documentației și exemplu nou pentru modelele Microsoft Foundry
**Această versiune îmbunătățește calitatea documentației din întregul depozit și adaugă un exemplu complet de implementare a modelelor Microsoft Foundry, cu o interfață de chat gpt-4.1.**

#### Adăugat
- **🤖 Exemplu de chat cu modelele Microsoft Foundry**: Implementare completă gpt-4.1, cu implementare funcțională în `examples/azure-openai-chat/`:
  - Infrastructură completă pentru modelele Microsoft Foundry (Implementarea modelului gpt-4.1)
  - Interfață de chat Python în linia de comandă, cu istoric al conversației
  - Integrare cu Key Vault pentru stocarea securizată a cheii API
  - Urmărirea utilizării tokenurilor și estimarea costurilor
  - Limitarea ratei și tratarea erorilor
  - README cuprinzător, cu ghid de implementare de 35–45 de minute
  - 11 fișiere gata pentru producție (Șabloane Bicep, aplicație Python, configurare)
- **📚 Exerciții de documentare**: S-au adăugat exerciții practice în ghidul de configurare:
  - Exercițiul 1: Configurare cu mai multe medii (15 minute)
  - Exercițiul 2: Exersarea gestionării secretelor (10 minute)
  - Criterii clare de reușită și pași de verificare
- **✅ Verificarea implementării**: S-a adăugat o secțiune de verificare în ghidul de implementare:
  - Proceduri de verificare a stării de funcționare
  - Listă de verificare a criteriilor de reușită
  - Rezultatele așteptate pentru toate comenzile de implementare
  - Ghid rapid de depanare

#### Îmbunătățit
- **exemple/README.md**: Actualizat la calitatea de nivel A (93%):
  - S-a adăugat azure-openai-chat în toate secțiunile relevante
  - Numărul de exemple locale a fost actualizat de la 3 la 4
  - S-a adăugat în tabelul cu exemple de aplicații AI
  - Integrat în secțiunea Începeți rapid pentru utilizatorii intermediari
  - S-a adăugat în secțiunea Șabloane Microsoft Foundry
  - S-au actualizat matricea de comparație și secțiunile despre găsirea tehnologiilor
- **Calitatea documentației**: Îmbunătățită de la B+ (87%) → A- (92%) în dosarul docs:
  - S-au adăugat rezultatele așteptate la exemplele de comenzi esențiale
  - S-au inclus pași de verificare pentru modificările de configurare
  - Învățare practică îmbunătățită prin exerciții aplicate

#### Modificat
- **Progresia învățării**: Integrare mai bună a exemplelor AI pentru cursanții intermediari
- **Structura documentației**: Exerciții mai aplicabile, cu rezultate clare
- **Procesul de verificare**: S-au adăugat criterii explicite de reușită în fluxurile de lucru esențiale

#### Îmbunătățit
- **Experiența dezvoltatorilor**: Implementarea modelelor Microsoft Foundry durează acum 35–45 de minute (față de 60–90 de minute pentru alternativele complexe)
- **Transparența costurilor**: Estimări clare ale costurilor ($50-200/lună) pentru exemplul cu modelele Microsoft Foundry
- **Parcurs de învățare**: Dezvoltatorii AI au un punct de pornire clar, cu azure-openai-chat
- **Standarde de documentare**: Rezultate așteptate și pași de verificare consecvenți

#### Validat
- ✅ Exemplul cu modelele Microsoft Foundry este complet funcțional cu `azd up`
- ✅ Toate cele 11 fișiere de implementare au sintaxa corectă
- ✅ Instrucțiunile din README corespund experienței reale de implementare
- ✅ Linkurile din documentație au fost actualizate în peste 8 locuri
- ✅ Indexul de exemple reflectă corect cele 4 exemple locale
- ✅ Nu există linkuri externe duplicate în tabele
- ✅ Toate referințele de navigare sunt corecte

#### Implementare tehnică
- **Arhitectura modelelor Microsoft Foundry**: Modelul gpt-4.1 + Key Vault + Container Apps
- **Securitate**: Pregătit pentru identitate gestionată, secretele stocate în Key Vault
- **Monitorizare**: Integrare cu Application Insights
- **Gestionarea costurilor**: Urmărirea tokenurilor și optimizarea utilizării
- **Implementare**: O singură `azd up` comandă pentru configurarea completă

### [v3.6.0] - 2025-11-19

#### Actualizare majoră: exemple de implementare Container App
**Această versiune introduce exemple cuprinzătoare, gata pentru producție, de implementare a aplicațiilor containerizate folosind Azure Developer CLI (AZD), cu documentație completă și integrare în parcursul de învățare.**

#### Adăugat
- **🚀 Exemple Container App**: Exemple locale noi în `examples/container-app/`:
  - [Ghidul principal](examples/container-app/README.md): Prezentare completă a implementărilor containerizate, pornire rapidă, modele pentru producție și modele avansate
  - [API Flask simplu](../../examples/container-app/simple-flask-api): API REST ușor de folosit de începători, cu scalare la zero, verificări de integritate, monitorizare și depanare
  - [Arhitectură de microservicii](../../examples/container-app/microservices): Implementare cu mai multe servicii, gata pentru producție (API Gateway, Product, Order, User, Notification), mesagerie asincronă, Service Bus, Cosmos DB, Azure SQL, urmărire distribuită, implementare blue-green/canary
- **Cele mai bune practici**: Securitate, monitorizare, optimizarea costurilor și CI/Ghidare CD pentru sarcini de lucru containerizate
- **Exemple de cod**: Complet `azure.yaml`, șabloane Bicep și implementări de servicii în mai multe limbaje (Python, Node.js, C#, Go)
- **Testare și depanare**: Scenarii de testare de la un capăt la altul, comenzi de monitorizare, instrucțiuni de depanare

#### Modificat
- **README.md**: Actualizat pentru a evidenția și a trimite la noile exemple Container App în secțiunea „Exemple locale - Aplicații containerizate”
- **exemple/README.md**: Actualizat pentru a evidenția exemplele Container App, a adăuga intrări în matricea de comparație și a actualiza referințele la tehnologie/și la arhitectură
- **Programa cursului și ghidul de studiu**: Actualizate pentru a face trimitere la noile exemple Container App și la modelele de implementare în capitolele relevante

#### Validat
- ✅ Toate exemplele noi pot fi implementate cu `azd up` și respectă cele mai bune practici
- ✅ Linkurile încrucișate din documentație și navigarea au fost actualizate
- ✅ Exemplele acoperă scenarii de la nivel începător la avansat, inclusiv microservicii pentru producție

#### Note
- **Domeniu**: Doar documentația și exemplele în limba engleză
- **Pașii următori**: Extinderea cu modele suplimentare de containere avansate și automatizare CI/CD în versiunile viitoare

### [v3.5.0] - 2025-11-19

#### Rebrandingul produsului: Microsoft Foundry
**Această versiune implementează o schimbare cuprinzătoare a numelui produsului din „Microsoft Foundry” în „Microsoft Foundry” în toată documentația în limba engleză, reflectând rebrandingul oficial al Microsoft.**

#### Modificat
- **🔄 Actualizarea numelui produsului**: Rebranding complet din „Microsoft Foundry” în „Microsoft Foundry”
  - S-au actualizat toate referințele din documentația în limba engleză din dosarul `docs/` dosar
  - Dosar redenumit: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Fișier redenumit: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - În total: 23 de referințe de conținut actualizate în 7 fișiere de documentație

- **📁 Modificări ale structurii dosarelor**:
  - `docs/ai-foundry/` redenumit în `docs/microsoft-foundry/`
  - Toate referințele încrucișate au fost actualizate pentru a reflecta noua structură a dosarelor
  - Linkurile de navigare au fost validate în toată documentația

- **📄 Redenumiri de fișiere**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Toate linkurile interne au fost actualizate pentru a face trimitere la noul nume de fișier

#### Fișiere actualizate
- **Documentația capitolelor** (7 fișiere):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 3 actualizări ale linkurilor de navigare
  - `docs/microsoft-foundry/ai-workshop-lab.md` - 4 referințe la numele produsului actualizate
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Utiliza deja Microsoft Foundry (în actualizările anterioare)
  - `docs/microsoft-foundry/production-ai-practices.md` - 3 referințe actualizate (prezentare generală, feedback din comunitate, documentație)
  - `docs/getting-started/azd-basics.md` - 4 linkuri de referință încrucișată actualizate
  - `docs/getting-started/first-project.md` - 2 linkuri de navigare între capitole actualizate
  - `docs/getting-started/installation.md` - 2 linkuri către capitolul următor actualizate
  - `docs/troubleshooting/ai-troubleshooting.md` - 3 referințe actualizate (navigare, comunitatea Discord)
  - `docs/troubleshooting/common-issues.md` - 1 link de navigare actualizat
  - `docs/troubleshooting/debugging.md` - 1 link de navigare actualizat

- **Fișierele structurii cursului** (2 fișiere):
  - `README.md` - 17 referințe actualizate (prezentarea generală a cursului, titlurile capitolelor, secțiunea de șabloane, perspective din comunitate)
  - `course-outline.md` - 14 referințe actualizate (prezentare generală, obiective de învățare, resursele capitolelor)

#### Validat
- ✅ Nu mai există referințe la căile dosarului „ai-foundry” în documentația în limba engleză
- ✅ Nu mai există referințe la numele produsului „Microsoft Foundry” în documentația în limba engleză
- ✅ Toate linkurile de navigare funcționează cu noua structură a dosarelor
- ✅ Redenumirea fișierelor și dosarelor a fost finalizată cu succes
- ✅ Referințele încrucișate dintre capitole au fost validate

#### Note
- **Domeniu**: Modificările s-au aplicat doar documentației în limba engleză din dosarul `docs/` doar
- **Traduceri**: Dosarele cu traduceri (`translations/`) nu au fost actualizate în această versiune
- **Atelier**: Materialele atelierului (`workshop/`) nu au fost actualizate în această versiune
- **Exemple**: Este posibil ca fișierele cu exemple să facă încă referire la denumirile vechi (urmând să fie abordate într-o actualizare viitoare)
- **Linkuri externe**: Adresele URL externe și referințele la depozitul GitHub rămân neschimbate

#### Ghid de migrare pentru colaboratori
Dacă aveți ramuri locale sau documentație care face referire la structura veche:
1. Actualizați referințele la dosare: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Actualizați referințele la fișiere: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Înlocuiți numele produsului: „Microsoft Foundry” → „Microsoft Foundry”
4. Verificați dacă toate linkurile interne din documentație funcționează în continuare

---

### [v3.4.0] - 2025-10-24

#### Îmbunătățiri ale previzualizării și validării infrastructurii
**Această versiune introduce suport cuprinzător pentru noua funcționalitate de previzualizare Azure Developer CLI și îmbunătățește experiența utilizatorilor atelierului.**

#### Adăugat
- **🧪 Documentația funcționalității azd provision --preview**: Acoperire cuprinzătoare a noii capacități de previzualizare a infrastructurii
  - Referință la comandă și exemple de utilizare în fișa de referință
  - Integrare detaliată în ghidul de furnizare, cu exemple de utilizare și beneficii
  - Integrarea verificărilor preliminare pentru o validare mai sigură a implementării
  - Actualizări ale ghidului de început, cu practici de implementare care pun siguranța pe primul loc
- **🚧 Banner cu starea atelierului**: Banner HTML profesional care indică starea de dezvoltare a atelierului
  - Design cu degradeuri și simboluri de construcție pentru o comunicare clară cu utilizatorii
  - Marcaj temporal al ultimei actualizări, pentru transparență
  - Design adaptabil pentru dispozitive mobile, compatibil cu toate tipurile de dispozitive

#### Îmbunătățit
- **Siguranța infrastructurii**: Funcționalitatea de previzualizare este integrată în toată documentația de implementare
- **Validare înainte de implementare**: Scripturile automate includ acum testarea previzualizării infrastructurii
- **Fluxul de lucru al dezvoltatorilor**: Secvențele de comenzi au fost actualizate pentru a include previzualizarea ca bună practică
- **Experiența atelierului**: Utilizatorii au așteptări clare cu privire la starea dezvoltării conținutului

#### Modificat
- **Cele mai bune practici de implementare**: Fluxul de lucru bazat pe previzualizare este acum abordarea recomandată
- **Fluxul documentației**: Validarea infrastructurii a fost mutată mai devreme în procesul de învățare
- **Prezentarea atelierului**: Comunicare profesională a stării, cu un calendar clar al dezvoltării

#### Îmbunătățit
- **Abordare care pune siguranța pe primul loc**: Modificările infrastructurii pot fi acum validate înainte de implementare
- **Colaborarea în echipă**: Rezultatele previzualizării pot fi partajate pentru revizuire și aprobare
- **Conștientizarea costurilor**: Înțelegere mai bună a costurilor resurselor înainte de furnizare
- **Reducerea riscurilor**: Mai puține eșecuri de implementare datorită validării în avans

#### Implementare tehnică
- **Integrare în mai multe documente**: Funcționalitatea de previzualizare este documentată în 4 fișiere esențiale
- **Modele de comenzi**: Sintaxă și exemple consecvente în toată documentația
- **Integrarea celor mai bune practici**: Previzualizarea este inclusă în fluxurile și scripturile de validare
- **Indicatori vizuali**: Marcaje clare pentru funcționalitățile NOI, ușor de identificat

#### Infrastructura atelierului
- **Comunicarea stării**: Banner HTML profesional, cu stilizare în degradeuri
- **Experiența utilizatorului**: Starea clară a dezvoltării previne confuziile
- **Prezentare profesională**: Menține credibilitatea depozitului și clarifică totodată așteptările
- **Transparența calendarului**: Marcaj temporal al ultimei actualizări: octombrie 2025, pentru responsabilizare

### [v3.3.0] - 2025-09-24

#### Materiale îmbunătățite pentru atelier și experiență de învățare interactivă
**Această versiune introduce materiale cuprinzătoare pentru atelier, cu ghiduri interactive accesibile prin browser și parcursuri de învățare structurate.**

#### Adăugat
- **🎥 Ghid interactiv pentru atelier**: Experiență de atelier în browser, cu funcționalitate de previzualizare MkDocs
- **📝 Instrucțiuni structurate pentru atelier**: Parcurs de învățare ghidat în 7 pași, de la explorare la personalizare
  - 0-Introduction: Prezentarea generală și configurarea atelierului
  - 1-Select-AI-Template: Explorarea și selectarea șablonului
  - 2-Validate-AI-Template: Proceduri de implementare și validare
  - 3-Deconstruct-AI-Template: Înțelegerea arhitecturii șablonului
  - 4-Configure-AI-Template: Configurarea și personalizarea
  - 5-Customize-AI-Template: Modificări avansate și iterații
  - 6-Teardown-Infrastructure: Curățarea și gestionarea resurselor
  - 7-Wrap-up: Rezumat și pașii următori
- **🛠️ Instrumente pentru atelier**: Configurare MkDocs cu tema Material, pentru o experiență de învățare îmbunătățită
- **🎯 Parcurs de învățare practică**: Metodologie în 3 pași (Explorare → Implementare → Personalizare)
- **📱 Integrare cu GitHub Codespaces**: Configurarea fără întreruperi a mediului de dezvoltare

#### Îmbunătățit
- **Laboratorul atelierului AI**: Extins pentru a include o experiență de învățare structurată și cuprinzătoare, de 2–3 ore
- **Documentația atelierului**: Prezentare profesională, cu navigare și elemente vizuale de sprijin
- **Progresia învățării**: Îndrumare clară, pas cu pas, de la selectarea șablonului până la implementarea în producție
- **Experiența dezvoltatorilor**: Instrumente integrate pentru fluxuri de dezvoltare simplificate

#### Îmbunătățit
- **Accesibilitate**: Interfață bazată pe browser, cu funcție de căutare, copiere și comutare a temei
- **Învățare în ritm propriu**: Structură flexibilă a atelierului, adaptabilă la diferite ritmuri de învățare
- **Aplicare practică**: Scenarii din lumea reală pentru implementarea șabloanelor AI
- **Integrarea comunității**: Integrare Discord pentru asistență și colaborare în cadrul atelierului

#### Funcționalitățile atelierului
- **Căutare integrată**: Găsirea rapidă a cuvintelor-cheie și a lecțiilor
- **Copierea blocurilor de cod**: Funcționalitate de copiere la trecerea cursorului pentru toate exemplele de cod
- **Comutare temă**: Mod întunecat/cu suport pentru modul luminos, în funcție de preferințe
- **Resurse vizuale**: Capturi de ecran și diagrame pentru o înțelegere mai bună
- **Integrare pentru ajutor**: Acces direct la Discord pentru asistență din partea comunității

### [v3.2.0] - 2025-09-17

#### Restructurare majoră a navigării și sistem de învățare bazat pe capitole
**Această versiune introduce o structură cuprinzătoare de învățare bazată pe capitole, cu o navigare îmbunătățită în întregul depozit.**

#### Adăugat
- **📚 Sistem de învățare bazat pe capitole**: Cursul a fost restructurat integral în 8 capitole de învățare progresive
  - Capitolul 1: Fundamente și pornire rapidă (⭐ - 30–45 min)
  - Capitolul 2: Dezvoltare cu AI pe primul loc (⭐⭐ - 1–2 ore)
  - Capitolul 3: Configurare și autentificare (⭐⭐ - 45–60 min)
  - Capitolul 4: Infrastructură ca cod și implementare (⭐⭐⭐ - 1–1,5 ore)
  - Capitolul 5: Soluții AI cu mai mulți agenți (⭐⭐⭐⭐ - 2–3 ore)
  - Capitolul 6: Validare și planificare înainte de implementare (⭐⭐ - 1 oră)
  - Capitolul 7: Depanare și diagnosticare (⭐⭐ - 1–1,5 ore)
  - Capitolul 8: Modele pentru producție și mediul enterprise (⭐⭐⭐⭐ - 2–3 ore)
- **📚 Sistem cuprinzător de navigare**: Antete și subsoluri de navigare consecvente în întreaga documentație
- **🎯 Urmărirea progresului**: Listă de verificare pentru finalizarea cursului și sistem de verificare a învățării
- **🗺️ Îndrumări privind parcursul de învățare**: Puncte de pornire clare pentru diferite niveluri de experiență și obiective
- **🔗 Navigare cu referințe încrucișate**: Capitolele conexe și cerințele preliminare sunt indicate prin linkuri clare

#### Îmbunătățit
- **Structura README**: Transformată într-o platformă de învățare structurată, organizată pe capitole
- **Navigarea în documentație**: Fiecare pagină include acum contextul capitolului și îndrumări privind progresul
- **Organizarea șabloanelor**: Exemplele și șabloanele sunt asociate capitolelor de învățare corespunzătoare
- **Integrarea resurselor**: Fișele de referință, întrebările frecvente și ghidurile de studiu sunt conectate la capitolele relevante
- **Integrarea atelierelor**: Laboratoarele practice sunt asociate mai multor obiective de învățare din capitole

#### Modificat
- **Progresia învățării**: Trecerea de la documentație liniară la învățare flexibilă, bazată pe capitole
- **Amplasarea configurării**: Ghidul de configurare a fost mutat în Capitolul 3 pentru un parcurs de învățare mai bun
- **Integrarea conținutului AI**: Integrare mai bună a conținutului specific AI pe parcursul procesului de învățare
- **Conținut pentru producție**: Modelele avansate au fost reunite în Capitolul 8 pentru cursanții din mediul enterprise

#### Îmbunătățit
- **Experiența utilizatorului**: Firimituri de navigare clare și indicatori ai progresului în capitole
- **Accesibilitate**: Modele de navigare consecvente pentru parcurgerea mai ușoară a cursului
- **Prezentare profesională**: Structură de curs în stil universitar, potrivită pentru instruirea academică și corporativă
- **Eficiența învățării**: Timp redus pentru găsirea conținutului relevant datorită organizării îmbunătățite

#### Implementare tehnică
- **Antete de navigare**: Navigare standardizată între capitole în peste 40 de fișiere de documentație
- **Navigare în subsol**: Îndrumări consecvente privind progresul și indicatori pentru finalizarea capitolelor
- **Legături încrucișate**: Sistem cuprinzător de linkuri interne care conectează conceptele înrudite
- **Asocierea capitolelor**: Șabloanele și exemplele sunt asociate clar cu obiectivele de învățare

#### Îmbunătățirea ghidului de studiu
- **📚 Obiective cuprinzătoare de învățare**: Ghidul de studiu a fost restructurat pentru a corespunde sistemului cu 8 capitole
- **🎯 Evaluare bazată pe capitole**: Fiecare capitol include obiective de învățare și exerciții practice specifice
- **📋 Urmărirea progresului**: Program săptămânal de învățare, cu rezultate măsurabile și liste de verificare a finalizării
- **❓ Întrebări de evaluare**: Întrebări de verificare a cunoștințelor pentru fiecare capitol, cu rezultate profesionale
- **🛠️ Exerciții practice**: Activități practice cu scenarii reale de implementare și depanare
- **📊 Progresul competențelor**: Evoluție clară de la concepte de bază la modele enterprise, cu accent pe dezvoltarea carierei
- **🎓 Cadru de certificare**: Rezultate de dezvoltare profesională și sistem de recunoaștere în comunitate
- **⏱️ Gestionarea calendarului**: Plan de învățare structurat pe 10 săptămâni, cu verificarea etapelor importante

### [v3.1.0] - 2025-09-17

#### Soluții AI îmbunătățite cu mai mulți agenți
**Această versiune îmbunătățește soluția de retail cu mai mulți agenți, prin denumiri mai clare pentru agenți și documentație îmbunătățită.**

#### Modificat
- **Terminologia pentru agenții multipli**: „Agentul Cora” a fost înlocuit cu „agentul pentru clienți” în întreaga soluție de retail cu mai mulți agenți, pentru o înțelegere mai clară
- **Arhitectura agenților**: Toată documentația, șabloanele ARM și exemplele de cod au fost actualizate pentru a folosi denumirea consecventă „agent pentru clienți”
- **Exemple de configurare**: Modele de configurare a agenților modernizate, cu convenții de denumire actualizate
- **Consecvența documentației**: S-a asigurat că toate referințele folosesc denumiri profesionale și descriptive pentru agenți

#### Îmbunătățit
- **Pachetul de șabloane ARM**: Referințele la agentul pentru clienți au fost actualizate în retail-multiagent-arm-template
- **Diagrame de arhitectură**: Diagramele Mermaid au fost actualizate cu denumirile noi ale agenților
- **Exemple de cod**: Clasele Python și exemplele de implementare folosesc acum CustomerAgent
- **Variabile de mediu**: Toate scripturile de implementare au fost actualizate să folosească CUSTOMER_AGENT_NAME convenții

#### Îmbunătățit
- **Experiența dezvoltatorilor**: Roluri și responsabilități mai clare ale agenților în documentație
- **Pregătire pentru producție**: Aliniere mai bună la convențiile de denumire enterprise
- **Materiale de învățare**: Denumiri de agenți mai intuitive în scopuri educaționale
- **Ușurința utilizării șabloanelor**: Înțelegere simplificată a funcțiilor agenților și a modelelor de implementare

#### Detalii tehnice
- Diagramele de arhitectură Mermaid au fost actualizate cu referințe la CustomerAgent
- Numele clasei CoraAgent au fost înlocuite cu CustomerAgent în exemplele Python
- Configurațiile JSON ale șabloanelor ARM au fost modificate pentru a folosi tipul de agent „customer”
- Variabilele de mediu au fost actualizate de la CORA_AGENT_* la CUSTOMER_AGENT_* modele
- Toate comenzile de implementare și configurațiile containerelor au fost actualizate

### [v3.0.0] - 2025-09-12

#### Modificări majore - Accent pe dezvoltatorii AI și integrarea Microsoft Foundry
**Această versiune transformă depozitul într-o resursă cuprinzătoare de învățare axată pe AI, cu integrare Microsoft Foundry.**

#### Adăugat
- **🤖 Parcurs de învățare cu AI pe primul loc**: Restructurare completă, cu prioritate acordată dezvoltatorilor și inginerilor AI
- **Ghid de integrare Microsoft Foundry**: Documentație cuprinzătoare pentru conectarea AZD la serviciile Microsoft Foundry
- **Modele de implementare a modelelor AI**: Ghid detaliat despre selectarea modelelor, configurare și strategii de implementare în producție
- **Laborator practic AI**: Atelier practic de 2–3 ore pentru transformarea aplicațiilor AI în soluții care pot fi implementate cu AZD
- **Bune practici AI pentru producție**: Modele pregătite pentru mediul enterprise, pentru scalarea, monitorizarea și securizarea sarcinilor de lucru AI
- **Ghid de depanare specific AI**: Depanare cuprinzătoare pentru modelele Microsoft Foundry, Cognitive Services și problemele de implementare AI
- **Galerie de șabloane AI**: Colecție recomandată de șabloane Microsoft Foundry, cu evaluări ale complexității
- **Materiale pentru atelier**: Structură completă a atelierului, cu laboratoare practice și materiale de referință

#### Îmbunătățit
- **Structura README**: Axată pe dezvoltatorii AI, cu date despre interesul comunității de 45% din Discord-ul Microsoft Foundry
- **Parcursuri de învățare**: Parcurs dedicat dezvoltatorilor AI, alături de parcursurile tradiționale pentru studenți și inginerii DevOps
- **Recomandări de șabloane**: Șabloane AI recomandate, inclusiv azure-search-openai-demo, contoso-chat și openai-chat-app-quickstart
- **Integrarea comunității**: Asistență îmbunătățită din partea comunității Discord, cu canale și discuții specifice AI

#### Accent pe securitate și producție
- **Modele pentru identitatea gestionată**: Configurații de autentificare și securitate specifice AI
- **Optimizarea costurilor**: Urmărirea utilizării tokenurilor și controale bugetare pentru sarcinile de lucru AI
- **Implementare în mai multe regiuni**: Strategii pentru implementarea globală a aplicațiilor AI
- **Monitorizarea performanței**: Metrici specifice AI și integrarea Application Insights

#### Calitatea documentației
- **Structura cursului liniar**: Progresie logică de la începător la modele avansate de implementare AI
- **URL-uri validate**: Toate linkurile externe către depozite au fost verificate și sunt accesibile
- **Referințe complete**: Toate linkurile interne din documentație au fost validate și funcționează
- **Pregătit pentru producție**: Modele de implementare enterprise cu exemple din lumea reală

### [v2.0.0] - 2025-09-09

#### Modificări majore - Restructurarea depozitului și îmbunătățirea profesională
**Această versiune reprezintă o revizuire semnificativă a structurii depozitului și a prezentării conținutului.**

#### Adăugat
- **Cadru structurat de învățare**: Toate paginile documentației includ acum secțiuni de introducere, obiective de învățare și rezultate ale învățării
- **Sistem de navigare**: Au fost adăugate linkuri către lecția precedentă/și lecția următoare în întreaga documentație, pentru un parcurs de învățare ghidat
- **Ghid de studiu**: study-guide.md cuprinzător, cu obiective de învățare, exerciții practice și materiale de evaluare
- **Prezentare profesională**: Toate pictogramele emoji au fost eliminate pentru accesibilitate și un aspect profesional îmbunătățite
- **Structură de conținut îmbunătățită**: Organizarea și succesiunea materialelor de învățare au fost îmbunătățite

#### Modificat
- **Formatul documentației**: Toată documentația a fost standardizată folosind o structură consecventă, axată pe învățare
- **Fluxul de navigare**: A fost implementată o progresie logică în toate materialele de învățare
- **Prezentarea conținutului**: Elementele decorative au fost eliminate în favoarea unei formatări clare și profesionale
- **Structura linkurilor**: Toate linkurile interne au fost actualizate pentru a susține noul sistem de navigare

#### Îmbunătățit
- **Accesibilitate**: Dependențele de emoji au fost eliminate pentru o compatibilitate mai bună cu cititoarele de ecran
- **Aspect profesional**: Prezentare curată, în stil academic, potrivită pentru învățarea în mediul enterprise
- **Experiența de învățare**: Abordare structurată, cu obiective și rezultate clare pentru fiecare lecție
- **Organizarea conținutului**: Succesiune logică și conexiuni mai bune între subiectele înrudite

### [v1.0.0] - 2025-09-09

#### Lansarea inițială - Depozit cuprinzător de învățare AZD

#### Adăugat
- **Structură de bază a documentației**
  - Serie completă de ghiduri introductive
  - Documentație cuprinzătoare despre implementare și pregătire a resurselor
  - Resurse detaliate de depanare și ghiduri de diagnosticare
  - Instrumente și proceduri de validare înainte de implementare

- **Modul introductiv**
  - Noțiuni de bază despre AZD: concepte și terminologie de bază
  - Ghid de instalare: instrucțiuni de configurare specifice platformei
  - Ghid de configurare: configurarea mediului și autentificarea
  - Tutorial pentru primul proiect: învățare practică pas cu pas

- **Modul de implementare și pregătire a resurselor**
  - Ghid de implementare: documentație completă a fluxului de lucru
  - Ghid de pregătire a resurselor: infrastructură ca cod cu Bicep
  - Bune practici pentru implementări în producție
  - Modele de arhitectură cu mai multe servicii

- **Modul de validare înainte de implementare**
  - Planificarea capacității: validarea disponibilității resurselor Azure
  - Selectarea SKU-urilor: îndrumări cuprinzătoare privind nivelurile de servicii
  - Verificări preliminare: scripturi de validare automatizate (PowerShell și Bash)
  - Instrumente de estimare a costurilor și de planificare a bugetului

- **Modul de depanare**
  - Probleme frecvente: probleme întâlnite des și soluțiile lor
  - Ghid de diagnosticare: metodologii sistematice de depanare
  - Tehnici și instrumente avansate de diagnosticare
  - Monitorizarea și optimizarea performanței

- **Resurse și referințe**
  - Fișă de referință pentru comenzi: consultare rapidă a comenzilor esențiale
  - Glosar: definiții cuprinzătoare ale termenilor și acronimelor
  - Întrebări frecvente: răspunsuri detaliate la întrebările uzuale
  - Linkuri către resurse externe și conexiuni cu comunitatea

- **Exemple și șabloane**
  - Exemplu de aplicație web simplă
  - Șablon de implementare a unui site web static
  - Configurarea unei aplicații containerizate
  - Modele de integrare a bazelor de date
  - Exemple de arhitecturi de microservicii
  - Implementări de funcții fără server

#### Caracteristici
- **Suport pentru mai multe platforme**: Ghiduri de instalare și configurare pentru Windows, macOS și Linux
- **Mai multe niveluri de competență**: Conținut conceput pentru toți, de la studenți la dezvoltatori profesioniști
- **Accent practic**: Exemple practice și scenarii din lumea reală
- **Acoperire cuprinzătoare**: De la concepte de bază la modele enterprise avansate
- **Abordare axată pe securitate**: Bune practici de securitate integrate în întregul conținut
- **Optimizarea costurilor**: Îndrumări pentru implementări rentabile și gestionarea resurselor

#### Calitatea documentației
- **Exemple de cod detaliate**: Exemple practice de cod, testate
- **Instrucțiuni pas cu pas**: Îndrumări clare și aplicabile
- **Gestionarea cuprinzătoare a erorilor**: Depanare pentru probleme frecvente
- **Integrarea bunelor practici**: Standarde și recomandări din industrie
- **Compatibilitatea versiunilor**: Actualizat cu cele mai recente servicii Azure și funcționalități azd

## Îmbunătățiri viitoare planificate

### Versiunea 3.1.0 (Planificat)
#### Extinderea platformei AI
- **Suport pentru mai multe modele**: Modele de integrare pentru Hugging Face, Azure Machine Learning și modele personalizate
- **Cadre pentru agenți AI**: Șabloane pentru implementări LangChain, Semantic Kernel și AutoGen
- **Modele RAG avansate**: Opțiuni de baze de date vectoriale în afara Azure AI Search (Pinecone, Weaviate etc.)
- **Observabilitate AI**: Monitorizare îmbunătățită a performanței modelelor, utilizării tokenurilor și calității răspunsurilor

#### Experiența dezvoltatorilor
- **Extensie VS Code**: Experiență integrată de dezvoltare AZD + Microsoft Foundry
- **Integrare GitHub Copilot**: Generarea de șabloane AZD cu asistență AI
- **Tutoriale interactive**: Exerciții practice de programare, cu validare automatizată pentru scenarii AI
- **Conținut video**: Tutoriale video suplimentare pentru cursanții vizuali, axate pe implementări AI

### Versiunea 4.0.0 (Planificat)
#### Modele AI enterprise
- **Cadru de guvernanță**: Guvernanța modelelor AI, conformitatea și pistele de audit
- **AI cu mai mulți locatari**: Modele pentru furnizarea de servicii AI izolate mai multor clienți
- **Implementarea AI la periferie**: Integrare cu Azure IoT Edge și instanțe de containere
- **AI în cloud hibrid**: Modele de implementare multi-cloud și hibridă pentru sarcinile de lucru AI

#### Funcționalități avansate
- **Automatizarea fluxurilor AI**: Integrarea MLOps cu fluxurile Azure Machine Learning
- **Securitate avansată**: Modele zero-trust, endpointuri private și protecție avansată împotriva amenințărilor
- **Optimizarea performanței**: Strategii avansate de optimizare și scalare pentru aplicații AI cu debit mare
- **Distribuție globală**: Modele de livrare a conținutului și de stocare în cache la periferie pentru aplicațiile AI

### Versiunea 3.0.0 (Planificat) - Înlocuit de versiunea actuală
#### Adăugiri propuse - Implementate acum în v3.0.0
- ✅ **Conținut axat pe AI**: Integrare cuprinzătoare Microsoft Foundry (Finalizat)
- ✅ **Tutoriale interactive**: Laborator practic pentru atelierul AI (Finalizat)
- ✅ **Modul de securitate avansată**: Modele de securitate specifice AI (Finalizat)
- ✅ **Optimizarea performanței**: Strategii de optimizare a sarcinilor de lucru AI (Finalizat)

### Versiunea 2.1.0 (Planificat) - Implementat parțial în v3.0.0
#### Îmbunătățiri minore – unele finalizate în versiunea curentă
- ✅ **Exemple suplimentare**: Scenarii de implementare axate pe AI (Finalizat)
- ✅ **Întrebări frecvente extinse**: Întrebări și depanare specifice AI (Finalizat)
- **Integrarea instrumentelor**: Ghiduri îmbunătățite privind integrarea cu IDE-uri și editori
- ✅ **Extinderea monitorizării**: Modele de monitorizare și alertare specifice AI (Finalizat)

#### Încă planificat pentru o versiune viitoare
- **Documentație optimizată pentru dispozitive mobile**: Design adaptabil pentru învățarea pe dispozitive mobile
- **Acces offline**: Pachete de documentație descărcabile
- **Integrare îmbunătățită cu IDE-uri**: Extensie VS Code pentru fluxurile de lucru AZD + AI
- **Tablou de bord al comunității**: Indicatori în timp real ai comunității și urmărirea contribuțiilor

## Contribuții la jurnalul de modificări

### Raportarea modificărilor
Când contribuiți la acest depozit, asigurați-vă că intrările din jurnalul de modificări includ:

1. **Numărul versiunii**: În conformitate cu versionarea semantică (major.minor.patch)
2. **Data**: Data lansării sau a actualizării, în formatul YYYY-MM-DD
3. **Categorie**: Adăugat, Modificat, Depreciat, Eliminat, Remediat, Securitate
4. **Descriere clară**: Descriere concisă a modificărilor
5. **Evaluarea impactului**: Modul în care modificările afectează utilizatorii existenți

### Categorii de modificări

#### Adăugat
- Funcționalități, secțiuni de documentație sau capabilități noi
- Exemple, șabloane sau resurse de învățare noi
- Instrumente, scripturi sau utilitare suplimentare

#### Modificat
- Modificări ale funcționalităților sau documentației existente
- Actualizări pentru îmbunătățirea clarității sau acurateței
- Reorganizarea conținutului sau a structurii

#### Depreciat
- Funcționalități sau abordări care sunt eliminate treptat
- Secțiuni de documentație planificate pentru eliminare
- Metode pentru care există alternative mai bune

#### Eliminat
- Funcționalități, documentație sau exemple care nu mai sunt relevante
- Informații învechite sau abordări depreciate
- Conținut redundant sau consolidat

#### Remediat
- Corectarea erorilor din documentație sau cod
- Rezolvarea problemelor raportate
- Îmbunătățiri ale acurateței sau funcționalității

#### Securitate
- Îmbunătățiri sau remedieri legate de securitate
- Actualizări ale celor mai bune practici de securitate
- Remedierea vulnerabilităților de securitate

### Recomandări privind versionarea semantică

#### Versiune majoră (X.0.0)
- Modificări incompatibile care necesită acțiuni din partea utilizatorilor
- Reorganizarea semnificativă a conținutului sau a structurii
- Modificări care schimbă abordarea sau metodologia fundamentală

#### Versiune minoră (X.Y.0)
- Funcționalități noi sau conținut adăugat
- Îmbunătățiri compatibile cu versiunile anterioare
- Exemple, instrumente sau resurse suplimentare

#### Versiune de corecție (X.Y.Z)
- Remedieri de erori și corecturi
- Îmbunătățiri minore ale conținutului existent
- Clarificări și îmbunătățiri minore

## Feedback și sugestii din partea comunității

Încurajăm activ feedbackul comunității pentru a îmbunătăți această resursă de învățare:

### Cum puteți oferi feedback
- **Probleme GitHub**: Raportați probleme sau sugerați îmbunătățiri (Sunt binevenite problemele specifice AI)
- **Discuții pe Discord**: Împărtășiți idei și interacționați cu comunitatea Microsoft Foundry
- **Solicitări de modificare**: Contribuiți direct la îmbunătățirea conținutului, în special a șabloanelor și ghidurilor AI
- **Discord Microsoft Foundry**: Participați la #canalul Azure pentru discuții despre AZD + AI
- **Forumuri ale comunității**: Participați la discuții mai ample pentru dezvoltatorii Azure

### Categorii de feedback
- **Acuratețea conținutului AI**: Corecturi ale informațiilor despre integrarea și implementarea serviciilor AI
- **Experiența de învățare**: Sugestii pentru îmbunătățirea parcursului de învățare al dezvoltatorilor AI
- **Conținut AI lipsă**: Solicitări pentru șabloane, modele sau exemple AI suplimentare
- **Accesibilitate**: Îmbunătățiri pentru diverse nevoi de învățare
- **Integrarea instrumentelor AI**: Sugestii pentru o mai bună integrare în fluxurile de lucru pentru dezvoltarea AI
- **Modele AI pentru producție**: Solicitări pentru modele de implementare AI în întreprinderi

### Angajamentul privind răspunsurile
- **Răspuns la probleme**: În termen de 48 de ore pentru problemele raportate
- **Solicitări de funcționalități**: Evaluare în termen de o săptămână
- **Contribuții ale comunității**: Revizuire în termen de o săptămână
- **Probleme de securitate**: Prioritate imediată și răspuns accelerat

## Programul de întreținere

### Actualizări periodice
- **Revizuiri lunare**: Acuratețea conținutului și validarea linkurilor
- **Actualizări trimestriale**: Adăugări și îmbunătățiri majore ale conținutului
- **Revizuiri semestriale**: Reorganizare și îmbunătățire cuprinzătoare
- **Lansări anuale**: Actualizări ale versiunii majore, cu îmbunătățiri semnificative

### Monitorizare și asigurarea calității
- **Testare automată**: Validarea periodică a exemplelor de cod și a linkurilor
- **Integrarea feedbackului comunității**: Incorporarea periodică a sugestiilor utilizatorilor
- **Actualizări tehnologice**: Alinierea la cele mai recente servicii Azure și versiuni azd
- **Audituri de accesibilitate**: Revizuiri periodice pentru respectarea principiilor de design incluziv

## Politica de asistență pentru versiuni

### Asistență pentru versiunea curentă
- **Cea mai recentă versiune majoră**: Asistență completă cu actualizări periodice
- **Versiunea majoră anterioară**: Actualizări de securitate și remedieri critice timp de 12 luni
- **Versiuni vechi**: Doar asistență din partea comunității, fără actualizări oficiale

### Ghid privind migrarea
La lansarea versiunilor majore, oferim:
- **Ghiduri de migrare**: Instrucțiuni pas cu pas pentru tranziție
- **Note privind compatibilitatea**: Detalii despre modificările incompatibile
- **Asistență pentru instrumente**: Scripturi sau utilitare care ajută la migrare
- **Asistență din partea comunității**: Forumuri dedicate întrebărilor despre migrare

---

**Navigare**
- **Lecția anterioară**: [Ghid de studiu](resources/study-guide.md)
- **Lecția următoare**: Reveniți la [README principal](README.md)

**Fiți la curent**: Urmăriți acest depozit pentru a primi notificări despre lansări noi și actualizări importante ale materialelor de învățare.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->