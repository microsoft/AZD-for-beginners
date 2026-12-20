# Exemplu de înregistrare a validării

Data revizuirii: **10 decembrie 2026**. Această înregistrare distinge aplicațiile locale
executabile de structurile de infrastructură, fragmentele ilustrative de lecții și
proiectele externe. O compilare reușită sau un test simulat nu dovedește implementarea.

## Planul și versiunea de referință

1. Verificați metadatele publice ale versiunilor și ciclurile de viață ale runtime-urilor/modelelor acceptate.
2. Actualizați cele patru aplicații locale și infrastructura retail acolo unde este necesar.
3. Rulați teste țintite ale aplicațiilor, compilări de containere, validarea infrastructurii,
   verificări ale linkurilor în limba engleză și compilarea strictă a atelierului.
4. Efectuați teste Azure izolate acolo unde autentificarea, cota regională și accesul
   la rețea permit acest lucru; consemnați explicit blocajele.
5. Verificați dacă diff-ul conține credențiale înainte de a trimite pull request-ul.

Versiunea stabilă curentă azd este
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
Containerul de dezvoltare fixează această versiune a CLI-ului de bază; eticheta `azd:0` caracteristicii are o
versiune separată. Versiunea minimă a CLI-ului de bază pentru pachetul Foundry, **1.37.0**, rămâne
un minim, nu o afirmație că este cea mai recentă versiune.

Versiunea 1.40.2 păstrează ghilimelele, barele oblice inverse și liniile noi în timpul substituirii de mediu Bicep/Terraform
. Rulați din nou `azd pipeline config` pentru pipeline-urile existente
și verificați modul regenerat de gestionare a variabilelor. Suportul pentru furnizorii de extensii în
`azd infra generate` este în **previzualizare**, și nu este o cerință pentru aceste exemple.

| Dependență | Versiunea curentă verificată | Sursa originală |
|---|---|---|
| Python | 3.15.3 în imaginile aplicațiilor testate | [Descărcări Python](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Versiuni Node.js](https://nodejs.org/en/about/previous-releases) |
| Flask | 3.1.3 | [PyPI](https://pypi.org/project/Flask/) |
| Werkzeug | 3.1.9 | [PyPI](https://pypi.org/project/Werkzeug/) |
| Gunicorn | 27.0.1 | [PyPI](https://pypi.org/project/gunicorn/) |
| pyodbc | 5.5.0 | [PyPI](https://pypi.org/project/pyodbc/) |
| OpenAI Python | 3.66.0 | [PyPI](https://pypi.org/project/openai/) |
| Azure Identity | 1.27.1 | [PyPI](https://pypi.org/project/azure-identity/) |
| Distribuția Microsoft OpenTelemetry | 1.6.0 | [PyPI](https://pypi.org/project/microsoft-opentelemetry/) |
| Express | 5.3.0 | [npm](https://www.npmjs.com/package/express) |
| Axios | 1.22.0 | [npm](https://www.npmjs.com/package/axios) |
| Application Insights Node | 3.17.1 | [npm](https://www.npmjs.com/package/applicationinsights) |

Metadatele registrului nu dovedesc instalarea. Prima instalare a dependențelor a folosit
un index din care lipseau versiunile recente OpenAI. PyPI public lista 3.66.0, dar punctul său de acces pentru metadatele
descărcarea/wheel-ului nu a reușit negocierea TLS de pe gazda de validare.
Aceeași **etichetă oficială a versiunii 3.66.0 pe GitHub** s-a instalat cu succes și a trecut
`pip check`, șase teste de regresie simulate și inferența în timp real. Nu a fost dezactivată
nicio verificare a certificatelor. Calea standard de instalare prin PyPI depinde în continuare de accesul
rețelei la CDN-ul pachetelor.

## Matricea aplicațiilor și a infrastructurii

| Exemplu | Domeniu | Starea validării |
|---|---|---|
| [Flask API](../../../examples/container-app/simple-flask-api) | Aplicație CRUD în memorie | Au trecut: imaginea Python 3.15 AMD64, testele de regresie CRUD țintite, operațiile CRUD HTTP reale locale și implementate, verificarea consistenței dependențelor, Bicep, azd preview și implementarea completă în Azure |
| [Microservices](../../../examples/container-app/microservices) | Gateway și API de produse doar pentru citire | Node 26/imagini Python 3.15, teste de regresie țintite, recuperare HTTP reală/după erori, Bicep, previzualizări Azure/implementări, ingestia efectivă a cererilor către server și trei operații corelate între servicii au trecut |
| [Database](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 26 de teste de regresie pentru container, ODBC 18 nativ, Gunicorn fără root, Bicep/schemă, previzualizare Azure și implementare în West US 3 au trecut. Au trecut și două rulări de inițializare, verificarea printr-o conexiune nouă a cinci produse persistente și a identității SQL corecte, precum și citirile HTTP efective cu identitate gestionată |
| [Chat](../../../examples/azure-openai-chat) | CLI local, proiect Foundry fără parolă/model | Șase teste de regresie, consistența dependențelor, Bicep, validarea șabloanelor Azure, azd 1.40.2 preview/package/provision, inferența în timp real și istoricul conversației au trecut |
| [Retail](../../../examples/retail-multiagent-arm-template) | Infrastructură și substituenți hello-world | Implementarea Standard/într-o singură regiune West US 3 și ambele verificări HTTP ale substituenților au trecut. Verificări ulterioare: 11 teste de regresie privind confidențialitatea răspunsurilor modelului/și/inferența reală pentru inventar/embedding au trecut; provizionarea completă în mai multe regiuni rămâne blocată, după cum se detaliază mai jos |

Modelul implicit pentru chat `gpt-6.1-sol` (`2026-09-29`) și cel implicit pentru inventarul retail
`gpt-5.4-mini` (`2026-03-17`) erau listate ca `GenerallyAvailable` în catalogul
East US 2. Embedding-urile retail folosesc `text-embedding-3-small` versiunea `1`, nu modelul de embedding
Ada vechi. Aceasta este o observație valabilă la data verificării, nu o promisiune de disponibilitate
în fiecare regiune sau abonament. Verificați fiecare regiune separat și excludeți
versiunile învechite/retrase înainte de provizionare.

Noul cont Foundry dedicat/proiectul/modelul au fost provizionate cu succes. Inferența v1 reală
fără parolă a returnat cuvântul solicitat, cu 31 de tokenuri raportate;
o a doua cerere a folosit corect contextul conversației anterioare. Contul raportează
`disableLocalAuth: true`. Nicio cheie API nu a fost preluată sau salvată.

Testul retail arată de ce validarea ARM reușită și cota de model nu sunt
rezervări de capacitate: Search din East US 2 a returnat `InsufficientResourcesAvailable`.
Operațiunea eșuată a fost inspectată. Cu aprobarea explicită a utilizatorului, un test separat
standard/într-o singură regiune, West US 3, a fost apoi provizionat cu succes. Punctele de acces
substituente ale ambelor teste au fost verificate, iar resursa Search din încercarea completă
a raportat provizionarea reușită la nivelul standard. Testele inițiale nu au
validat provizionarea în mai multe regiuni, inferența pentru inventar/embedding sau o aplicație
agent funcțională. Verificarea ulterioară de mai jos adaugă apeluri reale pentru inventar și embedding,
dar nu afirmă existența unei aplicații agent funcționale.

Verificarea completă a modelelor implicite a identificat și defecte reale de configurare: modelul
curent pentru inventar lipsea din West US 2, iar SKU-ul regional selectat pentru embedding
lipsea din France Central. Valorile implicite folosesc acum West US 3 pentru inventar și
`GlobalStandard` pentru embedding-uri. Toate verificările pentru cele patru modele implicite/versiuni/SKU-uri și cota
agregată trec în cele trei regiuni configurate. Procesarea globală nu
implică rezidența datelor în regiunea contului.

Actualizarea de telemetrie modifică și comportamentul, nu doar versiunea unei dependențe: SDK-urile trebuie să pornească
înainte de importarea framework-urilor web. Graful dependențelor tranzitive OpenTelemetry pentru Node
a necesitat și suprascrierile documentate și compatibile pentru API/exportator; combinarea fără discernământ a
generațiilor de furnizori a produs urmărire fără efect. Testele de regresie pentru span-uri SDK reale acoperă acum
acest caz, iar imaginile Azure recompilate au emis span-uri de server pentru ambele servicii, cu
ID-uri de operație comune. Exemplul simplu Flask rămâne limitat la stdout; o resursă Insights
nu instrumentează automat acea aplicație.

Testul SQL în cloud a descoperit două defecte pe care citirile simulate nu le-au expus.
Utilizatorul bazei de date trebuie să fie asociat cu **ID-ul de client**, al identității gestionate, iar conexiunea ODBC
trebuie să dețină o singură tranzacție cu commit explicit. Un
`BEGIN TRANSACTION` imbricat înregistra anterior succesul fără a persista schema,
rândurile inițiale sau utilizatorul. Testele de regresie cu stare acoperă acum commit și rollback.
Imaginea recompilată a finalizat inițializarea de două ori; o nouă conexiune de administrator
a verificat apoi exact cinci rânduri persistente și utilizatorul SQL asociat ID-ului de client.
Identitatea gestionată a aplicației implementate a returnat răspunsul de sănătate așteptat, cinci
produse cu câmpurile JSON și prețurile exacte, detaliile corespunzătoare ale unui produs și un
răspuns 404 corect pentru un produs inexistent. Autentificarea SQL exclusiv prin Entra este activată, iar
autentificarea administratorului registrului este dezactivată.

Prima regiune SQL a returnat `ProvisioningDisabled`; o nouă încercare în
West US 3, aprobată explicit, a reușit. Adresa proxy HTTPS a gazdei de validare
era, de asemenea, diferită de adresa conexiunii sale SQL. Pentru inițializare a fost permisă numai
adresa exactă a clientului observată de SQL; nu au fost publicate tokenuri, adrese sau erori brute
de conexiune.

Resursele Foundry dedicate sunt păstrate la cererea utilizatorului și pot
continua să genereze costuri. Curățarea tuturor celorlalte șase grupuri de resurse de test a fost
autorizată și trimisă spre executare. S-a confirmat acum că toate cele șase grupuri temporare inițiale
sunt absente, inclusiv grupul microservices anterior în așteptare. Resursele retail
pentru verificarea ulterioară au fost inițial păstrate pentru revizuire; curățarea lor, aprobată separat,
este acum completă, iar absența grupului a fost verificată. S-a confirmat și absența
grupului de rezervă neutilizat. Resursele Foundry dedicate chatului
rămân păstrate. Niciun grup de resurse fără legătură nu a fost vizat.

## Acoperirea verificărilor ulterioare și planuri de implementare sigure

Verificarea ulterioară folosește text de test generat și surse publice curate, nu date private
ale aplicației. Dovezile publice includ versiunile pachetelor, ID-urile commiturilor publice,
verificările și rezultatele; exclud credențiale, puncte de acces private, identificatori de cont
și resurse, dumpuri brute de mediu, textul modelului și valorile vectorilor.

Compilările și testele locale sunt separate de implementarea în cloud. Cele cinci planuri externe
de implementare de mai jos sunt **neexecutate și neaprobate pentru provizionare**; fiecare
necesită verificări noi ale disponibilității serviciilor, cotei, permisiunilor și confidențialității.

### Apeluri reale pentru inventarul retail și embedding

O încercare izolată în mai multe regiuni a creat o implementare pentru inventar în West US 3
și una pentru embedding în France Central. Modelul de inventar a
răspuns corect la o întrebare despre un produs/SKU inventat, cu un răspuns complet și un consum pozitiv
de tokenuri. Modelul de embedding a returnat doi vectori indexați unic, finiți și nenuli,
cu **1.536 de dimensiuni**, și consum pozitiv. Ambele apeluri au folosit
tokenuri Entra de scurtă durată în memoria procesului; nu a fost preluată nicio cheie API.

Structura standard din East US 2 a întâmpinat în continuare o eroare de capacitate Search după
validarea ARM reușită și o previzualizare doar pentru creare. O încercare de rezervă în
West US 3, aprobată explicit, a fost apoi blocată de o restricție de provizionare la nivelul serviciului;
aceasta nu a creat niciun grup de rezervă. Alte încercări de provizionare au fost oprite. Asistența Azure
trebuie să rezolve această restricție; schimbarea identităților, regiunilor sau API-urilor nu este
o soluție alternativă.

La cererea utilizatorului, ambele orchestrări ARM inițiale au fost anulate și
confirmate `Canceled`. Resursele finalizate ale verificării ulterioare au fost inițial păstrate
pentru revizuire. Utilizatorul a aprobat ulterior ștergerea doar a grupului de validare retail
rămas și a păstrat explicit grupul Foundry dedicat chatului.
Ștergerea grupului retail s-a încheiat, iar o verificare explicită ulterioară a existenței confirmă
că grupul este absent. Grupul Foundry păstrat rămâne prezent; toate cele șase grupuri temporare
inițiale și grupul de rezervă neutilizat au fost, de asemenea, verificate și sunt absente.
Verificarea finală a fost doar pentru citire: nicio ștergere nu a fost retrimisă, niciun element șters reversibil
nu a fost eliminat definitiv și nu s-a încercat nicio provizionare suplimentară. Resursele Foundry
păstrate pot genera în continuare costuri; înregistrările de facturare pentru resursele șterse pot întârzia.

Crearea de conturi noi pentru sistemul principal/de evaluare și o structură completă în mai multe regiuni rămân
**necertificate**. Implementarea Foundry păstrată pentru chat nu a fost vizată.

Instrumentul reutilizabil [de verificare rapidă sintetică](../../../examples/retail-multiagent-arm-template/verify_inference.py)
necesită toate cele patru implementări și eșuează dacă lipsește vreuna. Verificările sale privind răspunsul,
forma embedding-urilor, destinația HTTPS, refuzul redirecționărilor și redactarea erorilor
sunt acoperite de suita de teste retail. Un răspuns HTTP reușit fără textul așteptat
complet, consum pozitiv sau forma cerută a vectorului nu reprezintă un test trecut.

### Compilarea completă a imaginii containerului de dezvoltare

Imaginea completă cu funcționalități se compilează cu succes pe **Python 3.15 Bookworm**. Încercarea
cu Trixie a expus două defecte de configurare: funcționalitatea Docker necesita
selectarea Docker CE (`moby: false`), iar pachetul Azure CLI al distribuției avea
importuri `monitor` și `rdbms` defecte. Bookworm instalează pachetul Azure CLI de la Microsoft
cu propriul mediu Python; CLI-ul și aplicația nu necesită
aceeași versiune a interpretorului. Instalarea opțională a pachetelor Node a fost, de asemenea,
ajustată pentru a evita o cale inutilă către registrul npm care eșua.

Imaginea finalizată a fost
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
Aceasta raportează Python al aplicației **3.15.2**, Azure CLI **2.94.1**, și Python
inclus în CLI **3.14.10**. Versiunea patch Python a imaginii containerului de dezvoltare diferă de
cea a imaginilor aplicațiilor 3.15.3 testate separat; o etichetă cu aceeași versiune minoră
nu implică o versiune patch identică.

Comanda **implicită de după creare eșuează în continuare la negocierea TLS cu gazda publică de fișiere PyPI
în rețeaua folosită pentru această validare**. Cu un mirror public selectat explicit,
al cărui certificat a fost verificat, pașii de după creare și compilarea strictă a atelierului
trec. În acea rulare, `az monitor --help`, ajutorul MySQL și compilarea efectivă Bicep
trec și ele. Mirror-ul este opțional și nu este inclus în configurația implicită; consultați
și [ghidul containerului de dezvoltare](../docs/chapter-01-foundation/dev-containers.md).
Nu a fost dezactivată nicio verificare a certificatelor.

Compilările au folosit o copie publică exportată fără starea Git/cloud, profiluri de utilizator,
agenți SSH, autentificare la registru, fișiere private de mediu sau un socket Docker
al gazdei montat. Nu a fost rulat niciun container privilegiat. Sunt acoperite instalarea funcționalității Docker
și instrumentele client; comportamentul daemonului Docker-in-Docker privilegiat și pornirea interactivă
VS Code/Codespaces **nu** sunt certificate de aceste verificări.

### Commituri fixe ale surselor externe și domeniul validării

Verificarea externă ulterioară folosește aceste commituri publice exacte, nu o ramură în schimbare.
Numitorul este **20 de unități de aplicație implementabile**: declarate separat
serviciile se numără separat, în timp ce o imagine combinată API/și frontend se numără o singură dată&#46;
Compilarea sursei, crearea imaginii containerului, testarea HTTP locală și implementarea Azure
reprezintă niveluri diferite de dovezi; niciunul nu îl înlocuiește pe următorul&#46;

| Depozit extern | Arhivat | Unități | Commit public fixat |
|---|---|---:|---|
| todo-nodejs-mongo | Da | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | Da | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | Da | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | Da | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | Nu | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | Nu | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | Nu | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | Nu | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | Da | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | Nu | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

Sursele arhivate rămân referințe istorice, indiferent dacă o compilare
reușește&#46; Cele cinci planuri de mai jos se aplică numai referințelor menținute și nu
autorizează execuția în cloud sau modificări ale codului din amonte&#46;

**Unsprezece din 20 de verificări la nivel de unitate finalizate:** patru imagini de container, două API&#45;uri C# API
compilări Release și compilări pentru cinci module Java/teste (șapte teste au trecut).
Numai imaginea Go a folosit calea implicită pentru pachete; celelalte trei imagini reușite
au folosit o oglindă publică Python explicită&#46; Ambele API&#45;uri C# au necesitat
punctul final alternativ oficial NuGet v2&#46; Acestea nu reprezintă unsprezece treceri cu succes ale aplicației de la un capăt la altul
sau ale implementării Azure&#46; Rezultatul Search acoperă imaginea backend, nu
împachetarea frontendului sau hook&#45;urile de implementare&#46;

Celelalte **nouă unități nu au fost finalizate**. Descărcările Python implicite au eșuat din cauza
TLS al fișierului public; npm a produs în continuare erori interne de instalare sau erori TLS
cu verificarea certificatelor activată și TLS 1&#46;2 selectat&#46; Un cod de ieșire npm de
zero nu a fost acceptat ca reușită atunci când lipseau instrumentele de compilare necesare&#46;
API&#45;ul Python todo arhivat are și o problemă independentă legată de dependențele de testare&#58;
cerințele declarate omit `httpx`, astfel încât colectarea testelor a eșuat înainte de orice
test sau operație asupra bazei de date&#46;

### Dovezi externe privind compilarea la nivel de unitate

Căile sursă de mai jos sunt relative la depozitele publice fixate&#46; Comenzile pentru limbaje
au fost rulate în containere Linux temporare, în directoarele indicate;
comenzile Java au fost rulate din rădăcina depozitului&#46; Rândurile pentru imagini se referă la compilarea
`docker build -f Dockerfile .` din contextul public indicat, folosind o configurație a clientului Docker cu autentificare goală, fără a&#45;i monta socketul într&#45;un
container&#46; Codul aplicației din amonte nu a fost modificat&#46; Copiile Dockerfile Python au folosit
doar o ajustare a transportului pachetelor&#46;
Versiunile declarate ale SDK&#45;ului, imaginii de bază și runtime&#45;ului din sursele externe
au fost testate, nu/modernizate sau certificate în raport cu baza de referință actuală a versiunilor locale din acest curs&#46;/Unitate
Cale sursă

| Comandă și rezultat | Aplicația web todo Node | API todo Node |
|---|---|---|
| &#58; cod de ieșire 0, cu o eroare internă a gestionarului de ieșire npm; | `src/web` | `npm ci --include=dev`&#58; cod de ieșire 127, lipsește `npm run build`Aplicația web todo Node `tsc` |
| API todo Node | `src/api` | Același rezultat al instalării; `npm run build`&#58; cod de ieșire 127, lipsește prebuild `eslint` |
| API C# SQL | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` și `dotnet build Todo.Api.csproj -c Release --no-restore`&#58; ambele cu cod de ieșire 0, două avertismente privind valorile nullable |
| Aplicație web C# SQL | `src/web` | `npm ci --include=dev`&#58; cod de ieșire 0 cu eroare internă; `npm run build`&#58; cod de ieșire 127, lipsește `tsc` |
| API Function C# Același restore cu configurație explicită&#58; cod de ieșire 0; | `src/api` | &#58; cod de ieșire 0, inclusiv restore&#45;ul generat pentru WorkerExtensions `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`Aplicație web Function C |
| API todo Python# Compilarea Docker implicită&#58; eroare TLS PyPI&#46; Cu oglinda | `src/web` | `npm ci --include=dev`&#58; cod de ieșire 0; `npm run build`&#58; cod de ieșire 4 la import, lipsește `tsc` |
| &#46; Nicio compilare reușită a imaginii cu oglindă | `src/api` | Aplicație web todo Python `pip install -r requirements.txt -r requirements-test.txt`&#58; cod de ieșire 0 cu eroare internă; `pytest -s -q tests`&#58; cod de ieșire 127, lipsește `httpx`Node Store |
| Compilarea Dockerfile&#58; cod de ieșire 1 la | `src/web` | `npm ci --include=dev`; nicio imagine `npm run build`Python Store `tsc` |
| Compilarea de copiere Dockerfile cu oglindă&#58; cod de ieșire 0 | `node-service` | Go Store `npm install`Compilarea Dockerfile implicită&#58; cod de ieșire 0; răspunsul standard așteptat a fost returnat local, cu rețeaua izolată |
| Imagine combinată AI Chat | `python-service` | Copierea Dockerfile cu oglindă&#58; cod de ieșire 1 la configurarea NodeSource |
| APT, după dependențele Python&#46; Inițializarea separată pnpm a eșuat din cauza TLS strict; compilarea frontendului nu a fost atinsă | `go-service` | Imagine combinată AI Agents `GET /inventory?id=smoke` Aceleași eșecuri la etapa de compilare a imaginii și la inițializarea pnpm; compilarea frontendului nu a fost atinsă |
| Imagine backend Search | `src` | Compilarea de copiere Dockerfile cu oglindă&#58; cod de ieșire 0; frontendul, testele, hook&#45;urile și testarea cloud nu au fost rulate/Imagine API Contoso Chat |
| Compilarea de copiere Dockerfile cu oglindă&#58; cod de ieșire 0; nicio evaluare a inferenței | `src` | Gateway API Java |
| &#58; cod de ieșire 0, patru teste | `app/backend` | Clienți Java |
| Aceeași comandă Maven cu | `src/api` | &#58; cod de ieșire 0, un test/Veterinari Java |
| Aceeași comandă Maven cu | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`&#58; cod de ieșire 0, un test |
| Consultații Java | `src/spring-petclinic-customers-service` | Aceeași comandă Maven cu `-pl spring-petclinic-customers-service`&#58; cod de ieșire 0, un test |
| Agent de chat Java | `src/spring-petclinic-vets-service` | Aceeași comandă Maven cu `-pl spring-petclinic-vets-service`&#58; cod de ieșire 0; nu au fost raportate teste și nu a fost invocat niciun model |
| Cele cinci frontenduri todo | `src/spring-petclinic-visits-service` | API&#45;urile care nu au reușit compilarea npm au folosit `-pl spring-petclinic-visits-service`cu |
| și SSL strict activat în continuare&#46; Încercarea comună | `src/spring-petclinic-chat-agent` | pentru cele două porniri rapide AI s&#45;a încheiat cu codul 1 din cauza unei alerte TLS la negociere&#46; Verificările de sintaxă și instalările de dependențe finalizate nu sunt considerate compilări reușite ale aplicației&#46; `-pl spring-petclinic-chat-agent`Sursa Python alternativă a fost |

, selectată explicit cu/în spații de compilare curate, niciodată ca setare permanentă a gazdei&#46;
`npm ci --include=dev` Verificarea certificatelor a rămas activată&#46; O oglindă publică implică o decizie separată privind încrederea în sursa pachetelor, nu o modalitate de a trimite dependențe private sau `NODE_OPTIONS=--tls-max-v1.2` date ale aplicației; pentru propriile lucrări, folosiți o sursă aprobată de organizație&#46;
Ambele compilări C `npm install -g pnpm@10.6.0` au folosit containere cu &#46;NET 8 SDK și un
a cărui listă de surse de pachete conținea numai
Compilarea Function a transmis explicit acea sursă și pentru restore&#45;ul generat al

WorkerExtensions&#46; Aceste setări temporare nu au fost comise în amonte&#46;
`https://pypi.tuna.tsinghua.edu.cn/simple`Compilarea reușită a surselor arhivate nu constituie o recomandare privind suportul runtime&#46;
`--index-url` Nu au fost rulate hook&#45;uri AZD externe, implementări în cloud, apeluri de model, modificări ale bazelor de date partajate
sau teste runtime cu privilegii&#46; Compilarea Java
și testele nu certifică imaginile
de container sau serviciile&#46; Testul HTTP Go este singurul test runtime extern al unui serviciu de aici; celelalte verificări reușite sunt doar compilări

și teste&#46;# Plan de implementare extern&#58; API Store pe Container Apps `/workspace/NuGet.Config`
Folosiți un grup dedicat nou într&#45;o regiune aprobată separat&#46; Configurația de bază necesită `https://www.nuget.org/api/v2/`.
un registru privat, un mediu Container Apps, trei servicii, Log Analytics,
Application Insights, Cosmos DB, o bază de date pentru comenzi
în container și starea Dapr&#46;

Containerul Cosmos are un maximum autoscalat de 4&#46;000 RU
s&#46; Dezactivați API&#45;ul opțional/Management pentru primul test, în loc să acceptați valoarea implicită Bicep&#46;
Înainte de provisionare, rezolvați parametrii pentru numele de utilizator al registrului din amonte
și parolă/și componenta de stare bazată pe cheia Cosmos&#46; Preferați extragerile din registru cu identitate gestionată cu scop restrâns și accesul la starea Dapr bazat pe Entra, dacă este acceptat&#46; Nu scrieți acreditările într&#45;un fișier de parametri și nu modificați în tăcere șablonul extern, pretinzând că a fost validat&#46;

### Acest plan necesită o configurație fără parolă, revizuită separat, înainte de aprobare&#46;

Apoi compilați
și trimiteți cele trei imagini, validați șablonul revizuit și previzualizarea,
implementați și testați/, precum și scrieri sintetice
explicite și aprobate ale comenzilor/și citiri&#46; Păstrați toate resursele până la revizuirea de către utilizator; ștergeți numai grupul dedicat exact, după o aprobare separată pentru curățare&#46;
Plan de implementare extern&#58; pornire rapidă AI Chat

Folosiți un grup nou și un proiect AI, nu proiectul păstrat al cursului&#46; Configurația de bază din amonte/include un cont AI
proiect și implementare de chat, Storage, registru,
monitorizare, mediu Container Apps
aplicație, identitate de încărcare și atribuiri de roluri&#46;
Search este opțional și dezactivat implicit&#46; Verificați versiunea modelului din amonte
și capacitatea/în catalogul regional actual, în loc să presupuneți că valorile implicite sunt încă potrivite&#46;
Revizuiți `/`, `/inventory?id=smoke`validarea mediului și
scripturile înainte de a le rula/&#46; Confirmați regiunea, cota modelului, permisiunile de atribuire a rolurilor și
accesul fără chei al încărcării; păstrați dezactivată înregistrarea conținutului GenAI&#46; După validarea șablonului,

### previzualizare și aprobare explicită a implementării, testați rădăcina interfeței și o

solicitare
sintetică, cu rezultat complet&#46; Păstrați noile resurse până la/revizuire; curățarea necesită aprobarea grupului exact, inclusiv pentru comportamentul de ștergere logică&#46;
Plan de implementare extern&#58; pornire rapidă AI Agents/Folosiți un alt grup nou și un
proiect într&#45;o regiune permisă de Bicep&#45;ul fixat/, sau/, în funcție de disponibilitatea actuală a
agentului
și a modelului&#46; Configurația de bază are un cont AI,

proiect, model, `preup` Storage, registru, monitorizare, un mediu Container Apps `postdeploy` aplicație, identitate de
`azd up`încărcare și atribuiri de roluri&#46; Search și embeddings sunt opționale și dezactivate implicit&#46;
Setările modelului de rezervă din fișierul de parametri și din Bicep diferă; stabiliți&#45;le explicit&#46;
Revizuiți toate hook&#45;urile AZD, dezactivați urmărirea conținutului mesajelor, validați modelul ales/versiunea
SKU&#45;ul `/chat` și capacitatea și pregătiți o previzualizare care creează doar resurse înainte de aprobare&#46;
Apoi provisionați

### și implementați cu fluxul

revizuit, testați/, și verificați
(`eastus`, `eastus2`, `swedencentral`, `westus`punctul final al exemplului cu intrări sintetice&#46; Evaluarea agentului sau `westus3`)fluxurile red&#45;team sunt operațiuni separate, facturabile, nu verificări automate
de testare sumară&#46; Păstrați resursele și orice stare de test sintetică până la revizuire; curățarea/necesită o autorizare separată pentru grupul exact&#46;/Plan de implementare extern&#58; demonstrație Search &#43; OpenAI
Mai întâi alegeți ținta de găzduire&#58; valorile implicite Bicep fixate aleg App Service cu un/plan B1, deși README&#45;ul menționează Container Apps&#46; Planul inițial constă dintr&#45;un
plan B1 nou
Web App, Basic Search, implementări de chat OpenAI

și embeddings, Storage și
monitorizare&#46; Lăsați dezactivate Speech, istoricul Cosmos, evaluarea și ingerarea în cloud, toate opționale&#46;/Selectați explicit numele actuale ale modelelor, versiunile, numele implementărilor, SKU&#45;urile și/capacitățile; substituțiile din mediul său nu sunt valori implicite validate pentru implementare&#46;/Revizuiți hook&#45;urile AZD și comportamentul de indexare, folosiți doar documente generate și confirmați
rolurile Entra pentru accesul aplicației la Search/OpenAI `azd up` și Storage&#46; După verificările regionale, `/`validare
previzualizare și aprobare a implementării, rulați fluxul `/agent` revizuit, verificați
și controlați un
răspuns sintetic cu citările așteptate&#46; Nu plasați niciodată
documente private în directorul cu date inițiale&#46; Search poate genera costuri chiar

### și după întreruperea unei implementări&#46; Păstrați grupul dedicat pentru revizuire și

solicitați ulterior aprobarea pentru curățarea cu domeniu exact&#46;
Plan de implementare extern&#58; Java pe Container Apps
Folosiți un grup dedicat nou într&#45;o regiune permisă de sursa din amonte&#46; Configurația de bază include un/registru, identități, VNet/subrețea, mediu Container Apps, trei componente Java gestionate,
cinci servicii de aplicație, server MySQL Flexible Server
pentru baza de date, monitorizare și
OpenAI&#46; Valorile implicite ale bazei de date sunt Burstable B1ms, 20 GB, backup de șapte zile și fără HA&#46;

Revizuiți valoarea implicită veche pentru embeddings și imaginile datate în raport cu ciclul de viață actual
și suportul imaginilor înainte de a alege configurația de implementare&#46;/Rezolvați mai întâi o a doua nepotrivire&#58; parametrii selectează imagini MCR precompilate și datate, în timp ce/descrie compilări din sursă, iar fluxul său personalizat
doar provisionază&#46; Alegeți explicit între imagini precompilate și imagini compilate din sursă; niciuna dintre variante/nu este certificată printr&#45;o compilare Maven&#46; Rezolvați și inițializarea parolei de administrator `azd up`și regula amplă de firewall pentru baza de date, care permite serviciile Azure, înainte de aprobare&#46;
`/`Aplicație web todo Node `/chat` API todo Node
API C
Aplicație web C
API Function C

### Aplicație web Function C

API todo Python
Aplicație web todo Python/Node Store
Python Store/Go Store
Imagine combinată AI Chat
Imagine combinată AI Agents
Imagine backend Search

Imagine API Contoso Chat
Gateway API Java `azure.yaml` Clienți Java `up` Veterinari Java
Consultații Java
Agent de chat Java
&#45;
Preferă accesul inițial la baza de date fără parolă/acolo unde este acceptat; utilizarea unui fișier cu parolă
sau a unei linii de comandă care conține secrete nu este autorizată prin acest plan. După aceste
decizii, revizuiți hook-urile, validați/previzualizarea, implementați calea de imagine selectată și
testați gateway-ul și rutele Petclinic numai pentru citire. Un apel sintetic către agentul de chat este
o verificare separată a modelului. Păstrați totul pentru revizuire; curățarea ulterioară trebuie să fie
limitată la grupul autorizat în mod specific, nu la resurse externe reutilizate.

## Limitele documentației și ale acoperirii testelor

Suita existentă de teste unitare pentru verificarea linkurilor trece, iar compilarea strictă MkDocs pentru atelier
trece după restaurarea `requirements-dev.txt` într-un mediu izolat.
Verificarea finală offline în limba engleză raportează **67 de fișiere, 725 de linkuri locale, zero eșecuri**;
cele 272 de adrese URL externe sunt inventariate, nu accesate.

Capitolele în limba engleză conțin fragmente parțiale Bicep/YAML/și de integrare Python, comenzi manuale
și șabloane externe întreținute independent. Acestea **nu sunt toate
aplicații autonome executabile**. Nu executați fiecare bloc delimitat ca pe un script
și nu descrieți proiectele externe ca fiind verificate de aceste teste locale. Recenziile existente, datate
noiembrie, rămân dovezi istorice, nu teste noi executate în decembrie.

Inventarul inițial al blocurilor delimitate din README-ul rădăcină, capitolele în limba engleză, resursele și atelierul a identificat
42 de blocuri Python **toate parsabile cu Python 3.13**, toate parsabile cu Python 3.13
`ast.parse`. Acest lucru verifică
doar sintaxa, nu importurile, compatibilitatea serviciilor, codul lipsă din aplicația înconjurătoare, acreditările sau comportamentul în timpul execuției. Același inventar include 105 fragmente Bicep
și 59 de blocuri YAML, precum și 474 de blocuri Bash simple; acestea nu au fost executate în masă.
și 59 de blocuri YAML, precum și 474 de blocuri Bash simple; acestea nu au fost executate în masă.
Scripturile Bash de configurare/pentru retail și scriptul de configurare PowerShell trec verificările sintactice.
Auditul inițial nu a construit imaginea dev-container și funcționalitățile/cap-coadă;
rezultatele ulterioare disting între construirea unei imagini și funcționarea instrumentelor și execuția post-create
.

Fișierele generate `translations/` și `translated_images/` nu sunt editate.
Înregistrarea de validare nu trebuie să conțină acreditări active, extrase de mediu, identificatori de cont sau șiruri de conexiune.
Înregistrarea de validare nu trebuie să conțină acreditări active, extrase de mediu, identificatori de cont sau șiruri de conexiune.

Toate cele zece depozite externe legate în indexul exemplelor sunt accesibile. Cinci sunt arhivate: cele patru
arhivate: cele patru `todo-*` linkuri și `contoso-chat`. Acum sunt în mod explicit
referințe istorice; ghidul de pornire rapidă din rădăcină folosește API-ul Flask local, întreținut.
Dovezile de compilare fixate în versiune de mai sus nu demonstrează că cele cinci aplicații externe întreținute
se implementează sau rulează cap-coadă.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->