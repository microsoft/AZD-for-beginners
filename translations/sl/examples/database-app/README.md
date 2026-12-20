# Flask in Azure SQL na App Service

**Raven:** Srednja zahtevnost · **Čas:** 30–60 minut po izpolnitvi predpogojev

Razmestite API Flask samo za branje z Azure Developer CLI (`azd`). Ta vzorec uporablja
žetone Microsoft Entra namesto gesel SQL. Upravljana identiteta je identiteta Azure
dodeljena vaši aplikaciji; Azure zagotavlja njene poverilnice.

Ista **datoteka Dockerfile deluje lokalno in v storitvi Linux App Service**. Za razliko od uvedbe z izvorno/datoteko ZIP
ta namesti dejanski sistemski gonilnik Microsoft SQL ODBC ter
pakete Python. Gesla, ključi API ali poverilnice skrbnika registra niso
potrebni.

## Kaj se boste naučili

Vzpostavili boste infrastrukturo, inicializirali zbirko podatkov kot skrbnik za uvajanje
in nato API zagnali pod ločeno identiteto z dovoljenji samo za branje.

Razlikovali boste tudi med manjkajočim izdelkom (404) in izpadom zbirke podatkov (503 na
končni točki pripravljenosti), ter izvajali lokalne teste brez naročnine Azure.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Viri: namenska skupina virov, načrt B1 Linux App Service, spletna aplikacija v vsebniku,
osnovni Azure Container Registry, uporabniško dodeljena upravljana identiteta, strežnik SQL samo za Entra
in osnovna 2-GB zbirka podatkov SQL, Application Insights in Log Analytics.

## Predpogoji

Za uvedbo namestite spodnja orodja. Docker mora poganjati vsebnike Linux.
Gostiteljski Python izvaja samo uvajalne kljuke iz standardne knjižnice; zanj niso potrebni
Flask, pyodbc ali lokalno nameščen gonilnik ODBC.

Uporabite **isti račun Azure, istega najemnika in isto naročnino** za `az` in `azd`.
Privzeta predloga pričakuje uporabnika za uvajanje, ki je fizična oseba, ne pa glavnega uporabnika storitve CI.

• **Azure Developer CLI:** stabilna `azd` **1.40.1 ali novejša**, s podporo za uvajanje vsebnikov App Service.
• **Azure CLI:** Vpišite se z identiteto, ki lahko postane skrbnik SQL Entra.
• **Docker:** Gradite in zaženite Linuxove `amd64` vsebnike, tudi na razvojnih računalnikih ARM.
• **Python:** Python 3.10+ v gostitelju za kljuke; slika aplikacije uporablja **3.15.3**, najnovejšo stabilno izdajo, preverjeno 10. 12. 2026.
• **PowerShell 7:** Obvezno za kljuke azd v sistemu Windows. Kluke POSIX uporabljajo `sh` in `python3`.
• **Dovoljenja Azure:** Ustvarjanje virov ter `Microsoft.Authorization/roleAssignments/write`, na primer Contributor in Role Based Access Control Administrator v obsegu uvajanja. Priprava dodeli v aplikaciji AcrPull z obsegom ACR, uvajalcu pa AcrPush.
• **Omrežje:** Poznati morate javni odhodni naslov IPv4 svojega računalnika. VPN ali poslovni posredniški strežnik lahko spremeni naslov, ki ga vidi SQL.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Odvisnosti Pythona so zaklenjene na stabilne izdaje, preverjene dne 2026-12-10:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 in
microsoft-opentelemetry 1.6.0. Slika uporablja Debian 13 (Trixie), ki ga podpira
Microsoft ODBC Driver 18 ter namesti aktualni `msodbcsql18` paket iz
Microsoftovega repozitorija za Debian 13. Med gradnjo se sprejme EULA tega gonilnika.
Gradnja Dockerja privzeto uporablja javni indeks PyPI; `PYTHON_PACKAGE_INDEX` je
neobvezen argument za gradnjo za zaupanja vreden HTTPS-zrcalni strežnik paketov organizacije.
Poverilnic zrcalnega strežnika nikoli ne vključujte v argumente gradnje.

## Namestitev in inicializacija

Naslednji ukazi uporabljajo PowerShell iz korenskega imenika repozitorija. Zasebno navedite svoj
javni naslov IPv4; podatkov o računu ali žetonov ne prilepite v
Git, prijave ali dnevnike. `azd` shranjuje okoljske vrednosti v prezrtem `.azure`
imeniku.

Oskrba spreminja vire Azure in ustvarja dokumentirane dodelitve vlog.
Pred zagonom preglejte predlogo in stroškovne posledice.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Ob pozivu izberite podprto regijo. `AZURE_PRINCIPAL_ID`, ki ga zagotovi azd,
postane skrbnik SQL Entra. Preverjanje pristnosti z geslom SQL je onemogočeno.
Po zagotavljanju ostane sklic na sliko vsebnika v čakanju; spletno mesto začne streči
aplikacijo šele potem, ko `azd deploy` zgradi, potisne in izbere svojo sliko.

Kavelj `postprovision` ը:

1. Ustvari lokalno kopijo slike aplikacije z enolično oznako.
2. Pridobi žeton za dostop z obsegom SQL iz vaše seje Azure CLI z uporabo
   dodeljene naročnine.
3. Ta žeton posreduje kratkoživečemu vsebniku prek **stdin**, ne pa kot argumente ukazne vrstice,
   datoteko s spremenljivkami okolja, plast slike ali izhode uvajanja.
4. Ustvari `dbo.products` in doda pet vrstic le, če je tabela prazna.
5. Ustvari uporabnika baze podatkov z omejenimi pravicami za upravljano identiteto aplikacije in mu dodeli
   **pravico SELECT za `dbo.products` samo**. Izrecno ustvarjanje na podlagi SID odpravi potrebo po
   dovoljenjih za branje imenika za identiteto strežnika SQL. Pri `TYPE = E`
   upravljanih identitetah ta SID kodira **ID odjemalca**, in ne njenega
   object/principal ID. Kavelj bere `WEB_IDENTITY_CLIENT_ID`; aplikacija izbere
   isto identiteto prek `AZURE_CLIENT_ID`. ID-ji entitet so še vedno ustrezni za
   dodelitve vlog Azure, vendar jih ne smete uporabiti za ta SID SQL.
6. Transakcijo potrdi atomarno ali jo ob napaki povrne, nato pa odstrani vsebnik in
   sliko z enolično oznako. Transakcijsko zaklepanje na ravni aplikacije serializira zagonske izvajanja.
   Lastništvo transakcije ostane pri ODBC (`autocommit=False` in
   `commit()`/`rollback()`); dodatna izrecna poizvedba SQL `BEGIN TRANSACTION` ni dodana.
   Uspeh se zabeleži šele, ko sta potrditev transakcije in zaprtje povezave zaključena.

Aplikacija ob zagonu nikoli ne inicializira sheme ali vnese začetnih podatkov in nima dovoljenj za DDL/pisanje
dovoljenj. Gunicorn zgolj streže zahtevke. Bootstrap kratek čas znova poskuša preveriti
pripravljenost SQL. Če ne uspe, preverite svojo identiteto CLI, skrbnika SQL Entra in
naslov požarnega zidu, nato poskusite znova:

```powershell
azd hooks run postprovision
azd deploy
```

Brisanje/zamenjava identitete aplikacije ne preslika brez opozorila obstoječega
uporabnika SQL: inicializacija spodleti, da lahko skrbnik najprej pregleda tega uporabnika.
Pri selitvi s starejše različice tega vzorca, ki je temeljila na geslih, je treba uporabiti
**novo okolje azd**; pretvorba avtentikacije obstoječega strežnika in njegovih uporabnikov
je ločena skrbniška selitev.

## Preverite uvedeni API

Po uvedbi pokličite spodnje končne točke. API nima brskalniškega uporabniškega vmesnika ali zapisovalnih
poti. Prazna tabela je veljavna; v nedotaknjeni zbirki podatkov bi morali videti pet
izdelkov.

`/health` preveri, ali lahko aplikacija poizveduje po **dejanski tabeli products**, ne zgolj
vzpostavi povezavo. Zato zazna manjkajočo shemo in manjkajoče dovoljenje SELECT
ter tudi napake pri povezavi.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Pričakovano: domača stran 200; preverjanje stanja 200 z `status: healthy`; pet izdelkov; prenosnik po ceni
1299.99; neobstoječi ID 404. Napaka zbirke podatkov vrne preverjanje stanja 503 in poizvedbo 500,
s splošnimi napakami, ki ne razkrivajo podrobnosti o povezavi/računu.

## Lokalno preverjanje brez Azure

Ti ukazi zgradijo dejansko izvajalno okolje in zaženejo teste enot standardne knjižnice.
Testi simulirajo povezave SQL in poverilnice, **ne** usmerjanja v Flasku ali serializacije odzivov
serializacije. Nobena prijava v Azure, storitev SQL, skrivnost ali cilj telemetrije ni
potrebna.

Spodnja testna priprava HTTP izrecno uporablja **simulirani SQL**: preverja Gunicorn in pogodbo HTTP, ne preverjanja pristnosti za Azure SQL ali sintakse SQL. Preskusne datoteke so izključene
iz slike aplikacije.
iz slike aplikacije.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

Za sprotno lokalno preverjanje HTTP izberite enolično ime vsebnika in nezasedena vrata:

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

Pred pošiljanjem zahtev počakajte trenutek, da se Gunicorn zažene. Če želite preveriti napake,
sliko zaženite običajno **brez nastavitev SQL**: `/` ostane 200 in `/health`
vrne 503. Namerno ni stikala med izvajanjem, ki bi omogočilo lažno zbirko podatkov.

Prevedite infrastrukturo brez zagotavljanja virov:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Lokalni razvoj z resničnim SQL

Za razvoj v izvornem okolju uporabite nameščeni Python 3.15 in Microsoft ODBC Driver 18.
Aplikacija uporablja vašo identiteto Azure CLI, ko `AZURE_CLIENT_ID` ni nastavljena. Azure nastavi
to spremenljivko na dodeljeno upravljano identiteto v vsebniku po uvedbi.

Prijavite se kot vnaprej konfigurirani skrbnik SQL Entra ali pa naj skrbnik
ustvari ločen uporabniški račun za razvijalca z ustreznimi dovoljenji za zbirko podatkov. Prepričajte se
da se pravilo požarnega zidu za razvijalca ujema z vašim trenutnim odhodnim naslovom.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` je sklic, **ni samodejno naložen**. Aplikacija sestavi
šifriran niz povezave iz ločenih nastavitev za ime gostitelja/nastavitev zbirke podatkov in posreduje
nov žeton za dostop Entra za vsako povezavo. Združevanje povezav ODBC je onemogočeno, zato
se zaprte povezave, overjene z žetonom, ne uporabijo znova nepričakovano.

## Nadzor in odpravljanje težav

Aplikacija uporablja **Microsoft OpenTelemetry Distro**, ki ga zdaj priporoča
Microsoft Learn za novo instrumentacijo Pythona in migracije z OpenCensus.
Inicializira se pred Flaskom in izbere samo poimenovani `database_app` beležnik.
Nastavitve Application Insights se zagotavljajo prek infrastrukture, ne pa z uporabo
povezovalnih nizov ali izpisanih izhodov uvajanja.

Samodejna telemetrija zahtev Flask in poimenovani dnevniki aplikacije so omogočeni, ko
`APPLICATIONINSIGHTS_CONNECTION_STRING` je prisoten. To **ne** konfigurira
revizije SQL, razponov odvisnosti SQL, opozoril ali zasebnega omrežja. Lokalni preizkusi
pustijo telemetrijo onemogočeno. Ne inicializirajte niti distribucij Microsoft niti Azure Monitor v istem procesu
ali omogočite podvojeno samodejno instrumentacijo App Service.

Po zahtevah preglejte dnevnike Application Insights Logs, pri čemer upoštevajte zamik pri zajemanju:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Uvajanje slike ne uspe:** Preverite različico azd, Docker, izpis končne točke ACR in propagacijo dodelitve vloge v registru. Poskusite znova `azd deploy` po propagaciji; ne omogočite skrbniških gesel registra.
• **Napake ODBC:** Slika namesti gonilnik 18 in `libgssapi-krb5-2`. Za domači razvoj je potreben isti podprti gonilnik; sama namestitev pyodbc ne zadostuje.
• **Začetna nastavitev ne uspe:** Preverite, ali se identiteta CLI in naročnina ujemata z azd, preverite `SQL_CLIENT_IP`, nato znova zaženite kavelj. Kavelj namenoma prikrije neobdelane poverilnice/izjeme gonilnika.
  Napake poročajo samo o SQLSTATE in številskih kodah napak SQL, nikoli pa o sporočilu gonilnika
  sporočilo. SQLSTATE `42000` s kodo SQL `40615` označuje zavrnitev zaradi požarnega zidu SQL.
  Storitev HTTPS za preverjanje naslova IP, do katere dostopate prek posredniškega strežnika, lahko sporoči drug javni
  naslov IP kot odhodni naslov, ki ga uporablja povezava SQL/TDS. Zasebno preverite dejanski
  odhodni naslov odjemalca SQL in dovolite samo ta točni naslov IPv4;
  pri odpravljanju težav požarnega zidu nikoli ne razširite na vse naslove odjemalcev.
• **Zdravstveno preverjanje 503:** Preverite shemo, SID vsebovanega uporabnika, dovoljenje SELECT in požarni zid SQL. Nikoli ne onemogočite preverjanja TLS, da bi obšli napako povezave.
  Dnevniki izvajanja vsebujejo samo SQLSTATE in številske kode SQL. Pri napakah pri prijavi
  preverite, ali SQL SID kodira izbrano upravljano identiteto z njenim **ID-jem odjemalca**.
  Začetna nastavitev namenoma zavrne obstoječega uporabnika z drugačnim SID;
  skrbnik mora pregledati tega vzorčnega uporabnika in ga znova ustvariti, namesto da bi ga tiho
  preslikal drugače.
• **Spremembe sheme:** Posodobite skrbniške migracije za začetno nastavitev/in znova zaženite kavelj. `azd deploy` sama namenoma ne more spremeniti sheme.

## Vaje, stroški in čiščenje

Poskusite z neobstoječim ID-jem izdelka, nato nastavite ceno izdelka na nič prek SQL Query
Editor kot skrbnik. `/products/1` mora vrniti `0.0`, ne `null`.
Nato obnovite prvotno ceno. Ne preizkušajte na produkcijskih podatkih.

B1 App Service, Basic SQL in Basic ACR povzročajo stalne stroške; Log Analytics
zaužitje in shranjevanje lahko povzročita dodatne stroške. Zaustavitev spletne aplikacije ne ustavi stroškov paketa App Service
načrta. Oglejte si [kalkulator cen](https://azure.microsoft.com/pricing/calculator/).

**Učne bližnjice:** Javno omrežno povezovanje SQL je omogočeno. `AllowAzureServices`
dovoljuje promet iz Azure iz naročnin drugih strank, pa tudi
ta aplikacija, za katero še vedno velja avtorizacija Entra. `DeveloperBootstrap` dovoljuje vaš
en navedeni naslov IP in se ohrani, zato ponovno izvajanje zagonskega postopka/lokalni razvoj deluje.
Ko tega pravila ne potrebujete več, ga odstranite ali pa z azd odstranite celoten primer.
Za produkcijo so potrebni tudi preverjanje pristnosti API-ja, zasebno/omrežje z omejenim obsegom, formalne
migracije, pregled opazljivosti, varnostnih kopij/preizkušanje obnovitve in posodobitve odvisnosti.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Preglejte poziv za brisanje in odstranite samo vire, namenjene vzorcu.
Svojo lokalno testno sliko odstranite z `docker image rm database-app:local`.

## Uradne reference

Implementacija je bila pregledana glede na te vire dne **2026-12-10**.
uvajanje v oblak, preverjanje pristnosti Entra/dovoljenja in zajemanje telemetrije še vedno
zahtevajo dejansko naročnino za preverjanje; lokalni navidezni preizkusi tega ne dokazujejo.

• [Stabilne izdaje Pythona](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: nastavitev Pythona](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Izvor distribucije Microsoft OpenTelemetry](https://github.com/microsoft/opentelemetry-distro-python)
• [Vsebniki App Service z azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [Kavlji azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [ODBC Driver 18 v Linuxu](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [Dostopni žetoni Entra za ODBC](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER s SID in TYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Konfiguracija Azure SQL Entra](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Primeri vsebnikov](../../../../examples/container-app) · [Domov tečaja](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->