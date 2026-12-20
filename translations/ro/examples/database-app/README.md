# Flask și Azure SQL pe App Service

**Nivel:** Intermediar · **Durată:** 30–60 de minute după parcurgerea materialelor preliminare

Implementați un API Flask doar pentru citire cu Azure Developer CLI (`azd`). Acest exemplu folosește
tokenuri Microsoft Entra în locul parolelor SQL. O identitate gestionată este o identitate Azure
atribuită aplicației dvs.; Azure îi furnizează acreditările.

Același **Dockerfile rulează local și în Linux App Service**. Spre deosebire de o implementare de tip sursă/ZIP
implementare, aceasta instalează driverul de sistem Microsoft SQL ODBC propriu-zis, precum și
pachetele Python. Nu sunt parole, chei API sau acreditări de administrator pentru registru
necesare.

## Ce vei învăța

Veți configura infrastructura, inițializa baza de date în calitate de
administrator de implementare, apoi veți rula API-ul ca identitate separată, cu acces doar pentru citire.

De asemenea, vei distinge un produs care lipsește (404) de o indisponibilitate a bazei de date (503 la
endpointul de verificare a disponibilității), și vei rula teste locale fără un abonament Azure.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Resurse: grup de resurse dedicat, plan App Service Linux B1, aplicație Web în container,
Azure Container Registry Basic, identitate gestionată atribuită utilizatorului, SQL exclusiv Entra
server, bază de date SQL Basic de 2 GB, Application Insights și Log Analytics.

## Cerințe preliminare

Pentru implementare, instalați instrumentele de mai jos. Docker trebuie să ruleze containere Linux.
Python-ul de pe gazdă execută doar hook-uri de implementare din biblioteca standard; nu are nevoie de
Flask, pyodbc sau de un driver ODBC instalat local.

Utilizați **același cont Azure, același tenant și același abonament** pentru `az` și `azd`.
Șablonul implicit se așteaptă la un utilizator uman pentru implementare, nu la un principal de serviciu CI.

• **Azure Developer CLI:** Stabilă `azd` **1.40.1 sau o versiune ulterioară**, cu suport pentru implementarea containerelor App Service.
• **Azure CLI:** Conectați-vă cu o identitate care poate deveni administratorul SQL Entra.
• **Docker:** Construiți și rulați Linux `amd64` containere, inclusiv pe mașini de dezvoltare ARM.
• **Python:** Python 3.10+ pe gazdă pentru hook-uri; imaginea aplicației folosește **3.15.3**, cea mai recentă versiune stabilă verificată la 2026-12-10.
• **PowerShell 7:** Necesar pentru hook-urile azd din Windows. Hook-urile POSIX folosesc `sh` și `python3`.
• **Permisiuni Azure:** Crearea resurselor, plus `Microsoft.Authorization/roleAssignments/write`, de exemplu Contributor și Role Based Access Control Administrator la nivelul domeniului de implementare. Procesul de provisionare atribuie AcrPull cu domeniul de aplicare ACR aplicației și AcrPush celui care efectuează implementarea.
• **Rețelistică:** Aflați adresa IPv4 publică de ieșire a mașinii. Un VPN sau un proxy corporativ poate schimba adresa pe care o vede SQL.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Dependențele Python sunt fixate la versiuni stabile verificate la 2026-12-10:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 și
microsoft-opentelemetry 1.6.0. Imaginea folosește Debian 13 (Trixie), susținută de
Microsoft ODBC Driver 18 și instalează versiunea curentă a `msodbcsql18` pachetului din
depozitul Microsoft pentru Debian 13. Procesul de construire acceptă EULA-ul driverului respectiv.
Compilarea Docker folosește implicit indexul public PyPI; `PYTHON_PACKAGE_INDEX` este un
argument opțional de compilare pentru oglinda HTTPS de pachete de încredere a unei organizații.
Nu includeți niciodată acreditările oglinzii în argumentele de compilare.

## Implementare și inițializare

Următoarele comenzi folosesc PowerShell din directorul rădăcină al depozitului. Furnizați în mod privat propria
adresă IPv4 publică; nu lipiți informații despre cont sau tokenuri în
Git, probleme sau jurnale. `azd` stochează valorile de mediu sub ignoratul `.azure`
director.

Furnizarea configurează resurse Azure și creează atribuțiile de rol documentate.
Examinați șablonul și implicațiile asupra costurilor înainte de a-l rula.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Alegeți o regiune acceptată când vi se solicită. `AZURE_PRINCIPAL_ID`, furnizat de azd,
devine administratorul Entra pentru SQL. Autentificarea SQL cu parolă este dezactivată.
Procesul de provisionare lasă o referință în așteptare la o imagine de container; site-ul începe să servească
aplicația numai după ce `azd deploy` construiește, publică și selectează imaginea sa.

Acest `postprovision` cârlig:

1. Construiește o copie locală a imaginii aplicației, cu o etichetă unică.
2. Obține un token de acces cu domeniul SQL din sesiunea Azure CLI, folosind abonamentul
   configurat.
3. Transmite tokenul unui container cu durată scurtă de viață prin **intrarea standard**, nu ca argumente ale comenzii,
   fișier de mediu, strat al imaginii sau rezultate ale implementării.
4. Creează `dbo.products` și inserează cinci rânduri numai dacă tabelul este gol.
5. Creează un utilizator de bază de date autonom pentru identitatea gestionată a aplicației și acordă
   **SELECT pe `dbo.products` doar**. Crearea explicită pe baza SID-ului evită necesitatea unor
   permisiuni de citire a directorului pentru identitatea serverului SQL. Pentru `TYPE = E`
   identitățile gestionate, acest SID codifică **ID-ul clientului,**, nu ID-ul său de
   obiect/principal. Cârligul citește `WEB_IDENTITY_CLIENT_ID`; aplicația selectează
   aceeași identitate prin `AZURE_CLIENT_ID`. ID-urile principalului rămân corecte pentru
   atribuiri de roluri Azure, dar nu trebuie folosite pentru acest SID SQL.
6. Face commit-ul atomic sau revine asupra modificărilor în caz de eșec, apoi elimină containerul și
   imaginea cu eticheta unică. Un blocaj tranzacțional al aplicației serializează rulările de inițializare.
   Gestionarea tranzacției rămâne în sarcina ODBC (`autocommit=False` și
   `commit()`/`rollback()`); nu se adaugă explicit `BEGIN TRANSACTION` suplimentar.
   Succesul este înregistrat numai după finalizarea commit-ului și închiderea conexiunii.

Aplicația nu inițializează niciodată schema și nu inserează date la pornire și nu are operațiuni DDL de/scriere
permise. Gunicorn doar deservește solicitările. Bootstrap reîncearcă pentru scurt timp verificarea disponibilității SQL. Dacă eșuează, verifică identitatea CLI, administratorul SQL Entra și adresa firewallului, apoi încearcă din nou:
pregătirea
firewallului, apoi încearcă din nou:

```powershell
azd hooks run postprovision
azd deploy
```

Ștergerea/înlocuirea identității aplicației nu remapează în mod silențios un utilizator SQL existent
utilizator SQL: procesul de inițializare eșuează, astfel încât un administrator să poată examina mai întâi utilizatorul respectiv.
Migrarea de la o versiune mai veche, bazată pe parolă, a acestui exemplu ar trebui să utilizeze un
**mediu azd nou**; conversia autentificării și a utilizatorilor unui server existent
este o migrare administrativă separată.

## Verificați API-ul implementat

După implementare, apelați endpointurile de mai jos. API-ul nu are interfață web sau rute de
scriere. Un tabel gol este valid; într-o bază de date neatinsă ar trebui să vedeți cinci
produse.

`/health` verifică dacă aplicația poate interoga tabelul **propriu-zis de produse**, nu doar
să deschidă o conexiune. Prin urmare, detectează lipsa schemei și a permisiunii SELECT
precum și eșecurile de conexiune.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Așteptat: home 200; health 200 cu `status: healthy`; cinci produse; Laptop cu prețul
1299.99; ID inexistent 404. O eroare a bazei de date returnează health 503 și query 500,
cu erori generice care nu divulgă detaliile de conexiune/detaliile contului.

## Validare locală fără Azure

Aceste comenzi construiesc mediul real de execuție și rulează testele unitare ale bibliotecii standard.
Testele simulează conexiunile SQL și acreditările, **nu** rutarea Flask sau răspunsurile
serializate. Nu este nevoie de autentificare Azure, serviciu SQL, secret sau destinație de telemetrie
pentru aceasta.

Fixture-ul HTTP de mai jos este în mod explicit **SQL simulată**: verifică Gunicorn și
contractul HTTP, nu autentificarea Azure SQL sau sintaxa SQL. Fișierele de test sunt excluse
din imaginea aplicației.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

Pentru o verificare locală HTTP rapidă, în timp real, alegeți un nume unic pentru container și un port neutilizat:

```powershell
$Name = "database-app-mock-$([guid]::NewGuid().ToString('N').Substring(0,12))"
docker run -d --platform linux/amd64 --name $Name -p 127.0.0.1:18080:8000 `
  --mount "type=bind,source=$Sample\tests,target=/tests,readonly" `
  database-app:local gunicorn --bind 0.0.0.0:8000 --pythonpath /app `
  --chdir /tests mock_wsgi:application
try {
    curl.exe --fail-with-body http://127.0.0.1:18080/health
    curl.exe --fail-with-body http://127.0.0.1:18080/products
} finally {
    docker rm -f $Name
}
```

Așteptați puțin să pornească Gunicorn înainte de a face solicitări. Pentru a verifica erorile,
rulați imaginea în mod normal **fără setări SQL**: `/` rămâne 200 și `/health`
returnează 503. În mod deliberat, nu există un comutator la runtime care să activeze o bază de date fictivă.

Compilați infrastructura fără a o aproviziona:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Dezvoltare locală cu SQL real

Pentru dezvoltarea nativă, utilizați Python 3.15 și Microsoft ODBC Driver 18 instalate.
Aplicația utilizează identitatea dvs. Azure CLI atunci când `AZURE_CLIENT_ID` nu este setată. Azure setează
variabila respectivă la identitatea gestionată atribuită în containerul implementat.

Conectați-vă ca administrator SQL Entra provisionat sau cereți unui administrator
să creeze un utilizator separat pentru dezvoltator, cu permisiunile corespunzătoare pentru baza de date. Asigurați-vă
că regula de firewall a dezvoltatorului corespunde adresei dvs. de ieșire curente.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` este o referință, **care nu este încărcată automat**. Aplicația construiește un
șir de conexiune criptat, folosind setări separate pentru gazdă/și baza de date și furnizează
un token de acces Entra nou pentru fiecare conexiune. Poolingul ODBC este dezactivat, astfel încât
conexiunile închise autentificate prin token să nu fie reutilizate în mod neașteptat.

## Monitorizare și depanare

Aplicația utilizează **Microsoft OpenTelemetry Distro**, recomandat acum de
Microsoft Learn pentru instrumentarea Python în proiectele noi și migrările de la OpenCensus.
Se inițializează înainte de Flask și selectează doar `database_app` loggerul.
Setările Application Insights sunt furnizate prin infrastructură, nu prin
șiruri de conexiune stocate în depozit sau rezultate de implementare afișate.

Telemetria automată a solicitărilor Flask și jurnalele aplicației cu nume sunt activate atunci când
`APPLICATIONINSIGHTS_CONNECTION_STRING` este prezentă. Acest lucru **nu** configurează
auditarea SQL, spanuri de dependență SQL, alerte sau rețelistică privată. Testele locale
lasă telemetria dezactivată. Nu inițializați atât distribuțiile Microsoft, cât și Azure Monitor
în același proces și nu activați instrumentarea automată duplicată pentru App Service.

După efectuarea solicitărilor, verificați jurnalele Application Insights, ținând cont de întârzierea de ingerare:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Implementarea imaginii eșuează:** Verificați versiunea azd, Docker, rezultatul endpointului ACR și propagarea atribuirii rolului în registru. Reîncercați `azd deploy` după propagare; nu activați parolele de administrator ale registrului.
• **Erori ODBC:** Imaginea instalează Driver 18 și `libgssapi-krb5-2`. Pentru dezvoltarea nativă este necesar același driver acceptat; instalarea doar a pyodbc nu este suficientă.
• **Inițializarea eșuează:** Confirmați că identitatea CLI și abonamentul corespund celor din azd, verificați `SQL_CLIENT_IP`, apoi rulați din nou hook-ul. Hook-ul suprimă intenționat excepțiile brute ale acreditărilor/driverului.
  Eșecurile raportează doar SQLSTATE și codurile numerice de eroare SQL, niciodată mesajul driverului
  Mesajul. SQLSTATE `42000` cu codul SQL `40615` indică o respingere de către paravanul de protecție SQL.
  Un serviciu HTTPS de eco-IP accesat printr-un proxy poate raporta o adresă IP publică diferită
  de adresa de ieșire utilizată de conexiunea SQL/TDS. Verificați adresa efectivă
  de ieșire a clientului SQL în mod privat și permiteți doar acea adresă IPv4 exactă;
  nu extindeți niciodată paravanul de protecție la toate adresele clienților pentru depanare.
• **Starea de sănătate 503:** Verificați schema, SID-ul utilizatorului cuprins, permisiunea SELECT și paravanul de protecție SQL. Nu dezactivați niciodată verificarea TLS pentru a ocoli o eroare de conexiune.
  Jurnalele de execuție conțin doar SQLSTATE și coduri numerice SQL. Pentru erorile de autentificare,
  verificați dacă SID-ul SQL codifică **ID-ul clientului**.
  Bootstrapul respinge în mod deliberat un utilizator existent cu un SID diferit; un
  administrator trebuie să verifice și să recreeze acel utilizator de test, în loc să îl remapeze în tăcere
  la altă identitate.
• **Modificări de schemă:** Actualizați bootstrapul administrativ/migrările și rulați din nou hook-ul. `azd deploy` singur nu poate modifica schema în mod intenționat.

## Exerciții, costuri și curățenie

Încercați un ID de produs inexistent, apoi setați prețul unui produs la zero printr-o interogare SQL
Editor ca administrator. `/products/1` ar trebui să returneze `0.0`, nu `null`.
Restabiliți prețul inițial ulterior. Nu exersați pe date de producție.

B1 App Service, Basic SQL și Basic ACR generează costuri recurente; Log Analytics
ingerarea și stocarea pot genera costuri suplimentare. Oprirea aplicației web nu oprește costurile App Service aferente
planului. Consultați [calculatorul de prețuri](https://azure.microsoft.com/pricing/calculator/).

**Scurtături pentru predare:** Rețeaua publică SQL este activată. `AllowAzureServices`
permite traficul provenit din Azure de la abonamentele altor clienți, precum și
această aplicație, în continuare supusă autorizării Entra. `DeveloperBootstrap` permite adresa ta
IP furnizată și persistă, astfel încât, la rerularea procesului de bootstrap,/dezvoltarea locală să funcționeze.
Eliminați acea regulă când nu mai este necesară sau eliminați întregul exemplu cu azd.
În producție sunt necesare și autentificarea API, rețele private/cu domeniu de aplicare restrâns, migrații formale
revizuirea observabilității și copii de siguranță/testarea recuperării și actualizări ale dependențelor.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Examinați solicitarea de ștergere și eliminați doar resursele dedicate ale eșantionului.
Eliminați propria imagine de test locală folosind `docker image rm database-app:local`.

## Referințe oficiale

Implementarea a fost revizuită în raport cu aceste surse la **2026-12-10**.
Implementarea în cloud, autentificarea Entra/permisiunile și ingestia telemetriei încă
necesită un abonament real pentru verificare; simulările locale nu le dovedesc.

• [Versiuni stabile Python](https://www.python.org/downloads/)
• [Configurarea Python pentru Microsoft OpenTelemetry](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Codul sursă Microsoft OpenTelemetry Distro](https://github.com/microsoft/opentelemetry-distro-python)
• [Containere App Service cu azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [Cârlige azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [Driverul ODBC 18 pe Linux](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [Tokenuri de acces Entra pentru ODBC](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER cu SID și TYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Configurarea Entra pentru Azure SQL](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Exemple de containere](../../../../examples/container-app) · [Pagina principală a cursului](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->