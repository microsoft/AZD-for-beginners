# Flask a Azure SQL na App Service

**Úroveň:** Stredne pokročilý · **Čas:** 30–60 minút po splnení predpokladov

Nasadiť rozhranie API Flask iba na čítanie pomocou Azure Developer CLI (`azd`). Táto ukážka používa
Tokeny Microsoft Entra namiesto hesiel SQL. Spravovaná identita je identita Azure
priradená vašej aplikácii; Azure poskytuje jej prihlasovacie údaje.

Ten **istý Dockerfile funguje lokálne aj v službe Linux App Service**. zdrojového/ZIP
nasadenia sa nainštaluje skutočný systémový ovládač Microsoft SQL ODBC, ako aj
balíky Pythonu. Heslá, kľúče API ani prihlasovacie údaje správcu registra nie sú
potrebné.

## Čo sa naučíte

Zriadite infraštruktúru, inicializujete databázu ako správca nasadenia
a potom spustíte API ako samostatnú identitu s prístupom iba na čítanie.

Budete tiež rozlišovať chýbajúci produkt (404) od výpadku databázy (503 na
koncovom bode kontroly pripravenosti), a spúšťať lokálne testy bez predplatného Azure.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Zdroje: vyhradená skupina prostriedkov, plán služby App Service pre Linux B1, kontajnerová webová aplikácia,
Azure Container Registry úrovne Basic, identita spravovaná používateľom, SQL
server s autentifikáciou výhradne cez Entra, databáza SQL úrovne Basic s kapacitou 2 GB, Application Insights a Log Analytics.

## Predpoklady

Na nasadenie nainštalujte nižšie uvedené nástroje. Docker musí používať linuxové kontajnery.
Python na hostiteľskom počítači spúšťa iba nasadzovacie hooky zo štandardnej knižnice; nepotrebuje
Flask, pyodbc ani lokálne nainštalovaný ovládač ODBC.

Použite **ten istý účet Azure, toho istého tenanta a to isté predplatné** pre `az` a `azd`.
Predvolená šablóna predpokladá používateľa na nasadenie, ktorým je človek, nie servisný objekt CI.

• **Azure Developer CLI:** Stabilná verzia `azd` **1.40.1 alebo novšia**, s podporou nasadzovania kontajnerov v App Service.
• **Azure CLI:** Prihláste sa pomocou identity, ktorá môže byť správcom SQL Entra.
• **Docker:** Zostavujte a spúšťajte linuxové `amd64` kontajnery vrátane nasadzovania na vývojových počítačoch ARM.
• **Python:** Python 3.10+ na hostiteľskom počítači pre háky; obraz aplikácie používa **3.15.3**, najnovšiu stabilnú verziu overenú 10. 12. 2026.
• **PowerShell 7:** Vyžaduje sa pre háky azd vo Windows. Háky POSIX používajú `sh` a `python3`.
• **Povolenia Azure:** Vytváranie prostriedkov a `Microsoft.Authorization/roleAssignments/write`, napríklad Contributor a Role Based Access Control Administrator v rozsahu nasadenia. Pri zriaďovaní sa aplikácii priradí rola AcrPull s rozsahom ACR a nasadzujúcemu sa priradí AcrPush.
• **Sieťové pripojenie:** Zistite verejnú odchádzajúcu adresu IPv4 svojho počítača. Sieť VPN alebo firemný proxy server môžu zmeniť adresu, ktorú vidí SQL.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Závislosti Pythonu sú pripnuté na stabilné vydania overené 2026-12-10:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 a
microsoft-opentelemetry 1.6.0. Obraz používa Debian 13 (Trixie), podporovaný ovládačom
Microsoft ODBC Driver 18, a inštaluje aktuálny `msodbcsql18` balík z
úložiska Microsoftu pre Debian 13. Zostavenie akceptuje licenčnú zmluvu EULA tohto ovládača.
Zostavenie Dockeru predvolene používa verejný index PyPI; `PYTHON_PACKAGE_INDEX` je
nepovinným argumentom zostavenia pre dôveryhodné zrkadlo balíkov organizácie.
Nikdy nevkladajte prihlasovacie údaje zrkadla do argumentov zostavenia.

## Nasadiť a inicializovať

Nasledujúce príkazy používajú PowerShell z koreňového adresára repozitára. Zadajte svoju vlastnú
verejnú IPv4 adresu súkromne; nevkladajte informácie o účte ani tokeny do
Gitu, hlásení problémov ani protokolov. `azd` ukladá hodnoty prostredia do ignorovaného `.azure`
adresára.

Zriadenie mení prostriedky Azure a vytvára zdokumentované priradenia rolí.
Pred spustením skontrolujte šablónu a súvisiace náklady.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Po zobrazení výzvy vyberte podporovanú oblasť. `AZURE_PRINCIPAL_ID`, poskytnutý nástrojom azd,
sa stáva správcom SQL Entra. Overovanie pomocou hesla SQL je vypnuté.
Zriaďovanie ponechá nevyriešený odkaz na obraz kontajnera; lokalita začne poskytovať
aplikáciu až po `azd deploy` zostavení, odoslaní a výbere jej obrazu.

Tento `postprovision` háčik:

1. Vytvorí jedinečne označenú lokálnu kópiu obrazu aplikácie.
2. Získa token prístupu určený pre SQL z relácie Azure CLI pomocou
   zriadeného predplatného.
3. Odovzdá tento token krátkodobému kontajneru cez **stdin**, nie ako argumenty príkazu,
   súbor prostredia, vrstvu obrazu ani výstupy nasadenia.
4. Vytvorí `dbo.products` a naplní piatimi riadkami iba vtedy, keď je tabuľka prázdna.
5. Vytvorí používateľa databázy pre spravovanú identitu aplikácie a udelí
   **SELECT na `dbo.products` iba**. Explicitné vytvorenie založené na SID nevyžaduje
   oprávnenia na čítanie adresára pre identitu servera SQL. V prípade `TYPE = E`
   spravovaných identít toto SID kóduje identifikátor **klienta**, a nie jej
   objektu/služby `WEB_IDENTITY_CLIENT_ID`; aplikácia vyberá
   tú istú identitu prostredníctvom `AZURE_CLIENT_ID`. ID služieb zostávajú správne pre
   priradenia rolí Azure, ale pre toto SID SQL sa nesmú použiť.
6. Potvrdí transakciu atómovo alebo pri zlyhaní vykoná rollback, potom odstráni svoj kontajner a
   jedinečne označený obraz. Transakčný zámok aplikácie serializuje spustenia inicializácie.
   Vlastníctvo transakcie zostáva na strane ODBC (`autocommit=False` a
   `commit()`/`rollback()`); nepridáva sa explicitný SQL `BEGIN TRANSACTION` navyše.
   Úspech sa zaznamená do protokolu až po dokončení potvrdenia transakcie a uzavretia pripojenia.

Aplikácia pri spustení nikdy neinicializuje schému ani nenapĺňa údaje a nemá oprávnenia DDL na/zápis
oprávnenia. Gunicorn iba obsluhuje požiadavky. Bootstrap krátko opakuje pokusy, aby SQL bolo
pripravené. Ak sa to nepodarí, skontrolujte svoju identitu CLI, správcu SQL Entra a
adresu brány firewall a skúste to znova:

```powershell
azd hooks run postprovision
azd deploy
```

Odstránenie/nahradenie identity aplikácie potichu nepremapuje existujúceho
používateľa SQL: inicializácia zlyhá, aby správca mohol najprv skontrolovať tohto používateľa.
Migrácia zo staršej verzie tejto ukážky založenej na hesle by mala používať
**nové prostredie azd**; konverzia autentifikácie a používateľov existujúceho servera
je samostatná administratívna migrácia.

## Overte nasadené API

Po nasadení zavolajte nižšie uvedené koncové body. API nemá webové používateľské rozhranie ani zapisovacie
trasy. Prázdna tabuľka je v poriadku; v nedotknutej databáze by ste mali vidieť päť
produktov.

`/health` overuje, či aplikácia dokáže vykonať dotaz na **skutočnú tabuľku products**, nielen
otvoriť pripojenie. Preto odhalí chýbajúcu schému a chýbajúce oprávnenie SELECT
aj zlyhania pripojenia.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Očakáva sa: home 200; health 200 s `status: healthy`; päť produktov; Laptop s cenou
1299.99; neexistujúce ID 404. Zlyhanie databázy vráti health 503 a query 500,
so všeobecnými chybami, ktoré neodhaľujú údaje o/účte pripojenia.

## Lokálna validácia bez Azure

Tieto príkazy zostavia skutočné runtime prostredie a spustia jednotkové testy štandardnej knižnice.
Testy simulujú pripojenia k SQL a prihlasovacie údaje, **nie** smerovanie Flasku ani odpoveďovú
serializáciu. Nie sú potrebné prihlásenie do Azure, služba SQL, tajný údaj ani cieľ telemetrie
potrebné.

Nižšie uvedený HTTP fixture je výslovne **simulované SQL**: overuje Gunicorn a
kontrakt HTTP, nie autentifikáciu Azure SQL ani syntax SQL. Testovacie súbory sú vylúčené
z obrazu aplikácie.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

Na rýchlu kontrolu lokálneho HTTP v reálnom čase zvoľte jedinečný názov kontajnera a nepoužitý port:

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

Chvíľu počkajte, kým sa Gunicorn spustí, a až potom odosielajte požiadavky. Ak chcete skontrolovať zlyhania,
spustite obraz bežným spôsobom **bez nastavení SQL**: `/` zostáva 200 a `/health`
vracia 503. Zámerne neexistuje prepínač za behu, ktorý by povolil falošnú databázu.

Kompilujte infraštruktúru bez jej zriaďovania:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Lokálny vývoj so skutočným SQL

Na natívny vývoj použite nainštalovaný Python 3.15 a Microsoft ODBC Driver 18.
Aplikácia používa vašu identitu Azure CLI, keď `AZURE_CLIENT_ID` nie je nastavená. Azure nastaví
túto premennú na priradenú spravovanú identitu v nasadenom kontajneri.

Prihláste sa ako zriadený správca SQL Entra alebo požiadajte správcu
aby vytvoril samostatného vývojárskeho používateľa s príslušnými oprávneniami k databáze. Uistite sa
že pravidlo brány firewall pre vývojára zodpovedá vašej aktuálnej odchádzajúcej adrese.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` je referenciou, **nie je automaticky načítaná**. Aplikácia vytvorí
šifrovaný pripájací reťazec z oddelených nastavení názvu hostiteľa/databázy a poskytuje
pre každé pripojenie nový prístupový token Entra. Združovanie pripojení ODBC je vypnuté, takže
uzavreté pripojenia overené tokenom sa neočakávane nepoužívajú opätovne.

## Monitorovanie a riešenie problémov

Aplikácia používa **Microsoft OpenTelemetry Distro**, teraz odporúčané spoločnosťou
Microsoft Learn pre novú inštrumentáciu Pythonu a migrácie z OpenCensus.
Inicializuje sa pred Flaskom a vyberá iba pomenovaný `database_app` logger.
Nastavenia služby Application Insights sa poskytujú prostredníctvom infraštruktúry, nie vo forme commitnutých
reťazcov pripojenia ani vypisovaných výstupov nasadenia.

Automatická telemetria požiadaviek Flask a pomenované aplikačné protokoly sa aktivujú, keď
`APPLICATIONINSIGHTS_CONNECTION_STRING` je prítomná. Tým sa **nekonfiguruje** auditovanie SQL, úseky závislostí SQL, upozornenia ani súkromné sieťovanie. Lokálne testy
ponechávajú telemetriu vypnutú. Neinicializujte súčasne distribúcie Microsoft aj Azure Monitor
v tom istom procese ani nepovoľujte duplicitnú automatickú inštrumentáciu App Service.
.

Po požiadavkách skontrolujte denníky Application Insights, pričom počítajte s oneskorením pri prijímaní údajov:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Nasadenie obrazu zlyhá:** Skontrolujte verziu azd, Docker, výstup koncového bodu ACR a propagáciu priradenia roly v registri. Opakujte `azd deploy` po propagácii; nepovoľujte heslá správcu registra.
• **Chyby ODBC:** Obraz obsahuje ovládač Driver 18 a `libgssapi-krb5-2`. Natívny vývoj vyžaduje rovnaký podporovaný ovládač; samotná inštalácia pyodbc nestačí.
• **Inicializácia zlyhá:** Skontrolujte, či identita CLI a predplatné zodpovedajú azd, skontrolujte `SQL_CLIENT_IP`a potom znova spustite hook. Hook zámerne potláča nespracované poverenia/výnimky ovládača.
  Zlyhania uvádzajú iba SQLSTATE a číselné kódy chýb SQL, nikdy nie správy ovládača
  správa. SQLSTATE `42000` s kódom SQL `40615` označuje zamietnutie prístupom cez bránu firewall SQL.
  Služba HTTPS na zistenie IP, ku ktorej sa pristupuje cez proxy, môže uvádzať inú verejnú
  IP než odchádzajúca adresa použitá pripojením SQL/TDS. Súkromne overte skutočnú
  odchádzajúcu adresu klienta SQL a povoľte iba túto presnú adresu IPv4;
  pri riešení problémov nikdy nerozširujte bránu firewall na všetky adresy klientov.
• **Kontrola stavu 503:** Skontrolujte schému, SID obsiahnutého používateľa, oprávnenie SELECT a bránu firewall SQL. Nikdy nevypínajte overovanie TLS, aby ste obišli chybu pripojenia.
  Prevádzkové záznamy obsahujú iba SQLSTATE a číselné kódy SQL. Pri zlyhaniach prihlásenia
  overte, či SID SQL zakóduje ID klienta vybratej spravovanej identity **ID klienta**.
  Inicializácia zámerne odmieta existujúceho používateľa s iným SID;
  správca musí tohto ukážkového používateľa skontrolovať a znova vytvoriť, nie ho potichu
  prepojiť na iné SID.
• **Zmeny schémy:** Aktualizujte administratívne zavádzacie/migrácie a znova spustite hook. `azd deploy` samotný zámerne nedokáže meniť schému.

## Cvičenia, náklady a čistenie

Skúste neexistujúce ID produktu a potom nastavte cenu produktu na nulu pomocou SQL Query
Editora ako správca. `/products/1` by mal vrátiť `0.0`, nie `null`.
Potom obnovte pôvodnú cenu. Necvičte na produkčných dátach.

B1 App Service, Basic SQL a Basic ACR generujú priebežné poplatky; Log Analytics
príjem a ukladanie údajov môžu zvýšiť náklady. Zastavením webovej aplikácie sa nezastavia poplatky za plán App Service
plánu. Pozrite si [kalkulačku cien](https://azure.microsoft.com/pricing/calculator/).

**Výučbové skratky:** Verejné sieťové pripojenie SQL je povolené. `AllowAzureServices`
povoľuje prenosy pochádzajúce z Azure z predplatných iných zákazníkov, ako aj
túto aplikáciu, pričom sa naďalej vyžaduje autorizácia Entra. `DeveloperBootstrap` povoľuje vašu
jedinú zadanú IP adresu a pretrváva, takže opätovné spustenie bootstrapu/lokálny vývoj funguje.
Keď ju už nepotrebujete, odstráňte toto pravidlo alebo odstráňte celú ukážku pomocou azd.
Produkčné prostredie potrebuje aj overovanie API, súkromné/sieťové pripojenie s obmedzeným rozsahom, formálne
migrácie, kontrolu pozorovateľnosti, zálohovanie/testovanie obnovy a aktualizácie závislostí.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Skontrolujte výzvu na odstránenie a odstráňte iba zdroje vyhradené pre ukážku.
Odstráňte vlastný lokálny testovací obraz pomocou `docker image rm database-app:local`.

## Oficiálne referencie

Implementácia bola preskúmaná na základe týchto zdrojov dňa **2026-12-10**.
Nasadenie v cloude, autentifikácia Entra/oprávnenia a príjem telemetrie stále
vyžadujú skutočné predplatné na overenie; lokálne makety to nedokazujú.

• [Stabilné vydania Pythonu](https://www.python.org/downloads/)
• [Nastavenie Pythonu pre Microsoft OpenTelemetry](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Zdrojový kód distribúcie Microsoft OpenTelemetry](https://github.com/microsoft/opentelemetry-distro-python)
• [Kontajnery App Service s azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [Hooky azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [ODBC Driver 18 v Linuxe](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [Prístupové tokeny Entra pre ODBC](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER so SID a TYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Konfigurácia Entra v Azure SQL](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Príklady kontajnerov](../../../../examples/container-app) · [Domovská stránka kurzu](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->