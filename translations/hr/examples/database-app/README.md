# Flask i Azure SQL na App Service

**Razina:** Srednja · **Vrijeme:** 30–60 minuta nakon preduvjeta

Razmjestite Flask API samo za čitanje pomoću Azure Developer CLI (`azd`). Ovaj primjer upotrebljava
Microsoft Entra tokene umjesto SQL lozinki. Upravljani identitet identitet je Azurea
dodijeljen vašoj aplikaciji; Azure osigurava njegove vjerodajnice.

Taj **isti Dockerfile radi lokalno i u Linux App Serviceu**. Za razliku od izvornog/ZIP
postavljanja, ovo instalira stvarni Microsoft SQL ODBC sistemski upravljački program, kao i
Python paketi. Nisu potrebne lozinke, API ključevi ni administratorske vjerodajnice registra
.

## Što ćete naučiti

Osigurat ćete infrastrukturu, inicijalizirati bazu podataka kao implementacijski
administrator, a zatim pokrenuti API kao zaseban identitet samo za čitanje.

Također ćete razlikovati proizvod koji nedostaje (404) od prekida rada baze podataka (503 na
krajnjoj točki za provjeru spremnosti), a lokalne ćete testove pokretati bez pretplate na Azure.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Resursi: namjenska grupa resursa, plan usluge App Service za Linux B1, web-aplikacija s kontejnerom,
osnovni Azure Container Registry, identitet kojim upravlja korisnik, SQL samo za Entra
poslužitelj, osnovna SQL baza podataka od 2 GB, Application Insights i Log Analytics.

## Preduvjeti

Za implementaciju instalirajte alate u nastavku. Docker mora pokretati Linux spremnike.
Python na hostu pokreće samo standardne hookove za implementaciju; nije potrebno instalirati
Flask, pyodbc ili lokalno instalirani upravljački program ODBC.

Upotrijebite **isti Azure račun, tenant i pretplatu** za `az` i `azd`.
Zadani predložak očekuje korisnički račun stvarne osobe za implementaciju, a ne servisni principal za CI.

• **Azure Developer CLI:** stabilna verzija `azd` **1.40.1 ili novija**, uz podršku za implementaciju spremnika u App Service.
• **Azure CLI:** Prijavite se identitetom koji se može postaviti kao administrator Entra za SQL.
• **Docker:** Izradite i pokrenite Linux `amd64` spremnike, uključujući i na razvojnim računalima s ARM-om.
• **Python:** Python 3.10+ na računalu domaćinu za hookove; slika aplikacije koristi **3.15.3**, najnovije stabilno izdanje potvrđeno 10. 12. 2026.
• **PowerShell 7:** Obavezno za azd hookove u sustavu Windows. POSIX hookovi koriste `sh` i `python3`.
• **Dozvole za Azure:** Stvaranje resursa te `Microsoft.Authorization/roleAssignments/write`, primjerice Contributor i Role Based Access Control Administrator u opsegu implementacije. Dodjelom se aplikaciji dodjeljuje AcrPull u opsegu ACR-a, a osobi koja provodi implementaciju AcrPush.
• **Umrežavanje:** Saznajte javnu odlaznu IPv4 adresu svojeg računala. VPN ili korporativni proxy mogu promijeniti adresu koju vidi SQL.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Pythonove ovisnosti zaključane su na stabilna izdanja provjerena 10. 12. 2026.:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 i
microsoft-opentelemetry 1.6.0. Slika koristi Debian 13 (Trixie), uz podršku za
Microsoft ODBC Driver 18 te instalira trenutačni `msodbcsql18` paket iz
Microsoftova repozitorija za Debian 13. Tijekom izrade prihvaća se EULA tog upravljačkog programa.
Izrada Docker slike prema zadanim postavkama koristi javni indeks PyPI; `PYTHON_PACKAGE_INDEX` je
neobavezni argument izrade za pouzdanu HTTPS zrcalnu lokaciju paketa u organizaciji.
Nikad nemojte stavljati vjerodajnice za zrcalnu lokaciju u argumente izrade.

## Implementirajte i inicijalizirajte

Sljedeće naredbe upotrebljavaju PowerShell iz korijena repozitorija. Svoju
javnu IPv4 adresu navedite privatno; nemojte lijepiti podatke o računu ni tokene u
Git, sustave za praćenje problema ni zapisnike. `azd` pohranjuje vrijednosti okruženja u zanemarenom `.azure`
direktoriju.

Dodjela resursa mijenja Azureove resurse i stvara dokumentirane dodjele uloga.
Prije pokretanja pregledajte predložak i moguće troškove.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Odaberite podržanu regiju kada se to zatraži. `AZURE_PRINCIPAL_ID`, koju pruža azd,
postaje administrator SQL-a u Entri. Provjera autentičnosti lozinkom za SQL onemogućena je.
Nakon dodjele resursa ostaje nerazriješena referenca na sliku spremnika; web-mjesto počinje posluživati
aplikaciju tek nakon što `azd deploy` izgradi, prenese i odabere svoju sliku.

Taj `postprovision` kuka:

1. Izrađuje lokalnu kopiju slike aplikacije s jedinstvenom oznakom.
2. Dohvaća pristupni token ograničen na SQL iz sesije Azure CLI-ja, koristeći
   dodijeljenu pretplatu.
3. Prosljeđuje taj token kratkotrajnom spremniku putem **standardnog ulaza**, a ne kao argumente naredbe,
   datoteku okruženja, sloj slike ni izlaze implementacije.
4. Stvara `dbo.products` i unosi pet redaka samo ako je tablica prazna.
5. Stvara ograničenog korisnika baze podataka za upravljani identitet aplikacije i dodjeljuje mu
   **dozvolu SELECT nad `dbo.products` isključivo**. Izričito stvaranje na temelju SID-a izbjegava potrebu za
   dozvolama za čitanje direktorija za identitet SQL poslužitelja. Za `TYPE = E`
   upravljane identitete, ovaj SID kodira **ID klijenta**, a ne njegov
   ID objekta/principala. Hook čita `WEB_IDENTITY_CLIENT_ID`; aplikacija odabire
   isti identitet putem `AZURE_CLIENT_ID`.
   ID-i principala i dalje su ispravni za dodjele uloga u Azureu, ali se ne smiju upotrebljavati za ovaj SQL SID.
6. Atomarno potvrđuje transakciju ili je vraća u slučaju pogreške, a zatim uklanja svoju
   sliku s jedinstvenom oznakom. Transakcijsko zaključavanje aplikacije serijalizira pokretanja inicijalizacije.
   Vlasništvo nad transakcijom ostaje na strani ODBC-a (`autocommit=False` i
   `commit()`/`rollback()`)ne dodaje se izričita SQL naredba `BEGIN TRANSACTION` povrh toga.
   Uspjeh se bilježi tek nakon dovršetka potvrde i zatvaranja veze.

Aplikacija pri pokretanju nikad ne inicijalizira shemu niti unosi početne podatke i nema DDL/upisnih
dozvola. Gunicorn jednostavno obrađuje zahtjeve. Bootstrap nakratko ponavlja provjeru spremnosti sustava SQL
za rad. Ako ne uspije, provjerite svoj CLI identitet, SQL Entra administratora i
adresu vatrozida, a zatim pokušajte ponovno:

```powershell
azd hooks run postprovision
azd deploy
```

Brisanje/zamjena identiteta aplikacije neće neprimjetno preslikati postojećeg
SQL korisnika: početno postavljanje neće uspjeti pa administrator može najprije pregledati tog korisnika.
Migracija sa starije verzije ovog primjera koja se temelji na lozinkama trebala bi koristiti
**novo okruženje azd**; promjena autentikacije i korisnika postojećeg poslužitelja
zasebna je administrativna migracija.

## Provjerite implementirani API

Nakon implementacije pozovite krajnje točke u nastavku. API nema korisničko sučelje u pregledniku ni rute za zapisivanje
Prazna tablica je valjana; u netaknutoj bazi podataka trebali biste vidjeti pet
proizvoda.

`/health` provjerava može li aplikacija izvršiti upit nad **stvarnom tablicom proizvoda**, a ne samo
otvoriti vezu. Stoga otkriva nedostajuću shemu i nedostatak dozvole za SELECT
kao i neuspjehe povezivanja.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Očekivano: home 200; health 200 s `status: healthy`; pet proizvoda; Laptop po cijeni
1299.99; ID koji ne postoji 404. Pogreška baze podataka vraća health 503 i query 500,
s generičkim pogreškama koje ne otkrivaju podatke o vezi/računa.

## Lokalna provjera bez Azurea

Ove naredbe izgrađuju stvarno izvršno okruženje i pokreću jedinične testove standardne biblioteke.
Testovi simuliraju SQL veze i vjerodajnice, **ne** Flask usmjeravanje ili obradu odgovora
serijalizacijom. Prijava na Azure, SQL usluga, tajna ni odredište telemetrije nisu
potrebni.

HTTP testni fixture u nastavku izričito je **simulirani SQL**: provjerava Gunicorn i
HTTP ugovor, a ne autentifikaciju u Azure SQL-u ni sintaksu SQL-a. Testne datoteke isključene su
iz slike aplikacije.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

Za brzu provjeru lokalnog HTTP-a uživo odaberite jedinstveni naziv spremnika i slobodan port:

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

Pričekajte trenutak da se Gunicorn pokrene prije slanja zahtjeva. Da biste provjerili pogreške,
pokrenite sliku uobičajeno **bez SQL postavki**: `/` ostaje 200, a `/health`
vraća 503. Namjerno ne postoji prekidač tijekom izvođenja koji omogućuje lažnu bazu podataka.

Kompilirajte infrastrukturu bez dodjele resursa:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Lokalni razvoj uz stvarni SQL

Za izvorni razvoj upotrijebite instalirani Python 3.15 i Microsoft ODBC Driver 18.
Aplikacija koristi vaš identitet Azure CLI-ja kada `AZURE_CLIENT_ID` nije postavljena. Azure postavlja
tu varijablu na dodijeljeni upravljani identitet u implementiranom spremniku.

Prijavite se kao unaprijed postavljeni administrator SQL Entra ID-a ili zamolite administratora
da izradi zasebnog korisnika za razvoj s odgovarajućim dozvolama za bazu podataka. Provjerite
podudara li se pravilo vatrozida za razvojne programere s vašom trenutačnom odlaznom adresom.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` je referenca, **ne učitava se automatski**. Aplikacija izrađuje
šifrirani niz za povezivanje iz zasebnih postavki naziva hosta/i postavki baze podataka te daje
svjež token za pristup usluzi Entra za svaku vezu. ODBC udruživanje veza onemogućeno je kako se
zatvorene veze autentificirane tokenom ne bi neočekivano ponovno koristile.

## Nadzor i otklanjanje problema

Aplikacija koristi distribuciju **Microsoft OpenTelemetry Distro**, koju sada preporučuje
Microsoft Learn za novu instrumentaciju Pythona i migracije s OpenCensusa.
Inicijalizira se prije Flaska i odabire samo imenovani `database_app` zapisivač.
Postavke za Application Insights dobavljaju se putem infrastrukture, a u repozitorij se ne predaju
nizovi za povezivanje niti se ispisuju izlazi implementacije.

Automatska telemetrija Flask zahtjeva i imenovani zapisnici aplikacije omogućeni su kada
`APPLICATIONINSIGHTS_CONNECTION_STRING` je prisutan. To **ne** konfigurira
SQL reviziju, raspone ovisnosti SQL-a, upozorenja ni privatno umrežavanje. Lokalni testovi
ostavljaju telemetriju onemogućenom. Nemojte inicijalizirati ni Microsoftove ni Azure Monitorove
distribucije u istom procesu niti omogućiti dupliciranu automatsku instrumentaciju App Servicea.

Nakon zahtjeva pregledajte zapisnike servisa Application Insights, uzimajući u obzir kašnjenje pri unosu:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Implementacija slike ne uspijeva:** Provjerite verziju azd-a, Docker, izlaz krajnje točke ACR-a i propagaciju dodjele uloga u registru. Pokušajte ponovno `azd deploy` nakon propagacije; nemojte omogućiti administratorske lozinke registra.
• **Pogreške ODBC-a:** Slika instalira Driver 18 i `libgssapi-krb5-2`. Za izvorni razvoj potreban je isti podržani upravljački program; sama instalacija pyodbc-a nije dovoljna.
• **Pokretanje početne konfiguracije ne uspijeva:** Provjerite podudaraju li se identitet CLI-ja i pretplata s azd-om, provjerite `SQL_CLIENT_IP`, a zatim ponovno pokrenite kuku. Kuka namjerno skriva izvorne iznimke vjerodajnica/upravljačkog programa.
  Pogreške prikazuju samo SQLSTATE i numeričke SQL kodove pogrešaka, nikad poruku
  upravljačkog programa. SQLSTATE `42000` sa SQL kodom `40615` označava odbijanje vatrozidom SQL-a.
  Usluga HTTPS za odjek IP adrese kojoj se pristupa putem proxyja može prijaviti drukčiju javnu
  IP adresu od izlazne adrese koju koristi SQL/TDS veza. Privatno provjerite stvarnu izlaznu adresu
  SQL klijenta i dopustite samo tu točnu IPv4 adresu;
  nikad nemojte radi otklanjanja poteškoća proširiti pravila vatrozida na sve adrese klijenata.
• **Stanje 503:** Provjerite shemu, SID sadržanog korisnika, dopuštenje SELECT i vatrozid SQL-a. Nikad nemojte onemogućiti provjeru TLS-a radi zaobilaženja pogreške povezivanja.
  Dnevnici izvođenja sadrže samo SQLSTATE i numeričke SQL kodove. U slučaju neuspjele prijave
  provjerite kodira li SQL SID odabrani ID klijenta **upravljanog identiteta**.
  Početna konfiguracija namjerno odbija postojećeg korisnika s drukčijim SID-om;
  administrator mora pregledati i ponovno stvoriti tog oglednog korisnika, a ne ga tiho
  preslikati.
• **Promjene sheme:** Ažurirajte administrativne migracije/početne konfiguracije i ponovno pokrenite kuku. `azd deploy` samo po sebi namjerno ne može promijeniti shemu.

## Vježbe, troškovi i čišćenje

Pokušajte unijeti ID proizvoda koji ne postoji, a zatim postavite cijenu proizvoda na nulu putem SQL Query
Editora kao administrator. `/products/1` trebao bi vratiti `0.0`, a ne `null`.
Nakon toga vratite izvornu cijenu. Nemojte vježbati na produkcijskim podacima.

B1 App Service, Basic SQL i Basic ACR podrazumijevaju trajne troškove; Log Analytics
unos i pohrana podataka mogu povećati troškove. Zaustavljanje web-aplikacije ne zaustavlja troškove za App Service
plan. Poslužite se [kalkulatorom cijena](https://azure.microsoft.com/pricing/calculator/).

**Pojednostavljenja za podučavanje:** Omogućeno je javno umrežavanje SQL-a. `AllowAzureServices`
dopušta promet koji potječe iz Azurea iz pretplata drugih korisnika, kao i promet iz
ove aplikacije, koji je i dalje podložan autorizaciji putem Entra. `DeveloperBootstrap` dopušta
jednu navedenu IP adresu i ostaje spremljeno, pa ponovnim pokretanjem postupka inicijalnog postavljanja/lokalni razvoj ponovno funkcionira.
Uklonite to pravilo kad vam više ne bude potrebno ili uklonite cijeli primjer pomoću azd.
Za produkciju su potrebni i autentikacija API-ja, privatno/umrežavanje ograničenog opsega, formalne
migracije, pregled nadzora, testiranje sigurnosnih kopija i/oporavka te ažuriranja ovisnosti.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Pregledajte upit za brisanje i uklonite samo resurse namijenjene uzorku.
Uklonite vlastitu lokalnu testnu sliku pomoću `docker image rm database-app:local`.

## Službene reference

Implementacija je pregledana prema ovim izvorima na **2026-12-10**.
implementacija u oblaku, autentifikacija Entra/dozvole i unos telemetrijskih podataka i dalje
zahtijevaju stvarnu pretplatu za provjeru; lokalni mockovi to ne dokazuju.

• [stabilna izdanja Pythona](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: postavljanje za Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [izvorni kod distribucije Microsoft OpenTelemetry](https://github.com/microsoft/opentelemetry-distro-python)
• [spremnici servisa App Service uz azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [kuke azd-a](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [ODBC Driver 18 u Linuxu](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [pristupni tokeni ODBC Entra](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER sa SID-om i TYPE-om](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [konfiguracija Entra za Azure SQL](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Primjeri spremnika](../../../../examples/container-app) · [Početna stranica tečaja](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->