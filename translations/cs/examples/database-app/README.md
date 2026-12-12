# Flask a Azure SQL na App Service

**Úroveň:** Středně pokročilá · **Čas:** 30–60 minut po splnění předpokladů

Nasaďte rozhraní API Flask pouze pro čtení pomocí Azure Developer CLI (`azd`). Tento příklad používá
tokeny Microsoft Entra místo hesel SQL. Spravovaná identita je identita Azure
přiřazená vaší aplikaci; Azure poskytuje její přihlašovací údaje.

Tentýž **Dockerfile funguje lokálně i v Linux App Service**. Na rozdíl od zdrojového/ZIP
nasazení se tím nainstaluje skutečný systémový ovladač Microsoft SQL ODBC a také
balíčky Pythonu. Nejsou potřeba žádná hesla, klíče API ani přihlašovací údaje správce registru
vyžadovány.

## Co se naučíte

Zřídíte infrastrukturu, inicializujete databázi jako nasazovacího
správce a poté spustíte API pod samostatnou identitou pouze pro čtení.

Také rozlišíte chybějící produkt (404) od výpadku databáze (503 na
endpointu připravenosti), a spustíte místní testy bez předplatného Azure.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Zdroje: vyhrazená skupina prostředků, plán App Service B1 pro Linux, kontejnerová webová aplikace,
základní Azure Container Registry, uživatelem přiřazená spravovaná identita, SQL pouze pro Entra
server, základní databáze SQL o velikosti 2 GB, Application Insights a Log Analytics.

## Předpoklady

Pro nasazení nainstalujte níže uvedené nástroje. Docker musí používat linuxové kontejnery.
Hostitelský Python spouští pouze hooky nasazení využívající standardní knihovnu; nepotřebuje
Flask, pyodbc ani lokálně nainstalovaný ovladač ODBC.

Použijte **stejný účet Azure, tenant a předplatné** pro `az` a `azd`.
Výchozí šablona očekává lidského uživatele pro nasazení, nikoli instanční objekt služby CI.

• **Azure Developer CLI:** Stabilní `azd` **1.40.1 nebo novější**, s podporou nasazování kontejnerů v App Service.
• **Azure CLI:** Přihlaste se pomocí identity, kterou lze nastavit jako správce SQL Entra.
• **Docker:** Sestavujte a spouštějte Linux `amd64` kontejnery, a to i na vývojových počítačích ARM.
• **Python:** Python 3.10+ na hostiteli pro háčky; image aplikace používá **3.15.3**, nejnovější stabilní verzi ověřenou dne 2026-12-10.
• **PowerShell 7:** Vyžadováno pro háčky azd ve Windows. Háčky POSIX používají `sh` a `python3`.
• **Oprávnění Azure:** Vytváření prostředků plus `Microsoft.Authorization/roleAssignments/write`, například Contributor a Role Based Access Control Administrator v rozsahu nasazení. Zřizování přiřazuje aplikaci roli AcrPull omezenou na ACR a nasazovateli roli AcrPush.
• **Sítě:** Zjistěte veřejnou odchozí adresu IPv4 svého počítače. VPN nebo firemní proxy mohou změnit adresu, kterou vidí SQL.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Závislosti Pythonu jsou připnuty ke stabilním vydáním ověřeným dne 10. 12. 2026:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 a
microsoft-opentelemetry 1.6.0. Obraz používá Debian 13 (Trixie), podporovaný
Microsoft ODBC Driver 18 a instaluje aktuální `msodbcsql18` balíček z
úložiště Microsoftu pro Debian 13. Sestavení přijímá licenční smlouvu EULA daného ovladače.
Sestavení Dockeru ve výchozím nastavení používá veřejný index PyPI; `PYTHON_PACKAGE_INDEX` je
volitelný argument sestavení pro důvěryhodné zrcadlo balíčků organizace dostupné přes HTTPS.
Nikdy nevkládejte přihlašovací údaje k zrcadlu do argumentů sestavení.

## Nasazení a inicializace

Následující příkazy používají PowerShell z kořene repozitáře. Svou vlastní
veřejnou IPv4 adresu sdělte soukromě; nevkládejte informace o účtu ani tokeny do
Gitu, hlášení ani protokolů. `azd` ukládá hodnoty prostředí do ignorovaného `.azure`
adresáře.

Zřizování mění prostředky Azure a vytváří zdokumentovaná přiřazení rolí.
Před spuštěním zkontrolujte šablonu a její dopady na náklady.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Po výzvě vyberte podporovanou oblast. `AZURE_PRINCIPAL_ID`, kterou poskytuje azd,
se stane správcem SQL Entra. Ověřování pomocí hesla SQL je zakázáno.
Zřizování ponechá odkaz na obraz kontejneru ve stavu čekání; web začne poskytovat
aplikaci až poté, co `azd deploy` sestaví, odešle a vybere její obraz.

Tento `postprovision` hook:

1. Vytvoří lokální kopii obrazu aplikace s jedinečným tagem.
2. Získá přístupový token s oborem SQL z vaší relace Azure CLI pomocí
   zřízeného předplatného.
3. Předá tento token krátkodobému kontejneru na **standardním vstupu**, nikoli jako argumenty příkazu,
   souboru prostředí, vrstvě obrazu ani výstupech nasazení.
4. Vytvoří `dbo.products` a naplní ji pěti řádky pouze tehdy, když je tabulka prázdná.
5. Vytvoří omezeného uživatele databáze pro spravovanou identitu aplikace a udělí mu oprávnění
   **SELECT pouze na `dbo.products` pouze**. Explicitní vytvoření na základě SID nevyžaduje
   oprávnění ke čtení adresáře pro identitu serveru SQL. U `TYPE = E`
   spravovaných identit toto SID kóduje **ID klienta**, nikoli její
   ID objektu/ID objektu zabezpečení. Hook čte `WEB_IDENTITY_CLIENT_ID`; aplikace vybírá
   stejnou identitu prostřednictvím `AZURE_CLIENT_ID`. ID objektů zabezpečení jsou nadále správná pro
   přiřazení rolí Azure, ale pro toto SID SQL se nesmějí používat.
6. Provede potvrzení transakce atomicky, nebo při selhání vrátí změny zpět, a poté odstraní svůj kontejner a
   obraz s jedinečným tagem. Transakční aplikační zámek serializuje spuštění inicializace.
   Vlastnictví transakce zůstává na straně ODBC (`autocommit=False` a
   `commit()`/`rollback()`); nepřidává se žádný explicitní příkaz SQL `BEGIN TRANSACTION` navíc.
   Úspěch se zaznamená až po dokončení potvrzení transakce a uzavření připojení.

Aplikace při spuštění nikdy neinicializuje schéma ani nevkládá počáteční data a nemá žádná DDL/zápisová
oprávnění. Gunicorn pouze obsluhuje požadavky. Bootstrap krátce opakuje pokusy o dosažení připravenosti SQL
Pokud se to nezdaří, zkontrolujte svou identitu CLI, správce SQL Entra a
adresu firewallu a zkuste to znovu:

```powershell
azd hooks run postprovision
azd deploy
```

Odstranění/výměna identity aplikace tiše nepřevede existujícího
uživatele SQL: inicializace selže, aby správce mohl tohoto uživatele nejprve zkontrolovat.
Migrace ze starší verze tohoto příkladu založené na heslech by měla použít
**nové prostředí azd**; převod ověřování a uživatelů existujícího serveru
je samostatná administrativní migrace.

## Ověřte nasazené API

Po nasazení zavolejte níže uvedené endpointy. API nemá uživatelské rozhraní v prohlížeči ani zápisové
trasy. Prázdná tabulka je v pořádku; v nedotčené databázi byste měli vidět pět
produktů.

`/health` ověřuje, že aplikace dokáže provádět dotazy nad **skutečnou tabulkou products**, nejen
otevřít připojení. Odhalí proto chybějící schéma a chybějící oprávnění SELECT
stejně jako chyby připojení.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Očekává se: home 200; health 200 s `status: healthy`; pěti produkty; Laptop s cenou
1299.99; neexistující ID 404. Selhání databáze vrátí health 503 a query 500,
s obecnými chybami, které neprozrazují podrobnosti o připojení/účtu.

## Místní validace bez Azure

Tyto příkazy sestaví skutečné běhové prostředí a spustí jednotkové testy standardní knihovny.
Testy simulují připojení k SQL a přihlašovací údaje, **nikoli** směrování Flasku ani
serializaci odpovědí. Přihlášení k Azure, služba SQL, tajný údaj ani cíl telemetrie nejsou
zapotřebí.

Následující HTTP fixture výslovně používá **mockované SQL**: ověřuje Gunicorn a
kontrakt HTTP, nikoli ověřování Azure SQL ani syntaxi SQL. Testovací soubory jsou vyloučeny
z obrazu aplikace.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

Pro živou lokální kontrolu HTTP zvolte jedinečný název kontejneru a nepoužívaný port:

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

Chvíli počkejte, než se Gunicorn spustí, a teprve potom odesílejte požadavky. Chcete-li ověřit selhání,
spusťte image běžným způsobem **bez nastavení SQL**: `/` zůstává na hodnotě 200 a `/health`
vrací stav 503. Záměrně neexistuje žádný přepínač za běhu, který by povoloval falešnou databázi.

Zkompilujte infrastrukturu bez zajišťování prostředků:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Lokální vývoj se skutečným SQL

Pro nativní vývoj použijte nainstalovaný Python 3.15 a Microsoft ODBC Driver 18.
Aplikace používá vaši identitu Azure CLI, když `AZURE_CLIENT_ID` není nastavena. Azure nastavuje
tuto proměnnou na přiřazenou spravovanou identitu v nasazeném kontejneru.

Přihlaste se jako zřízený správce SQL Entra nebo požádejte správce
aby vytvořil samostatný účet vývojáře s odpovídajícími oprávněními k databázi. Ujistěte se
že pravidlo brány firewall pro vývojáře odpovídá vaší aktuální odchozí adrese.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` je odkazem, **nenačítá se automaticky**. Aplikace vytvoří
šifrovaný připojovací řetězec z oddělených nastavení názvu hostitele/databáze a poskytne
pro každé připojení nový přístupový token Entra. Sdružování připojení ODBC je zakázáno, aby se
uzavřená připojení ověřená tokenem neočekávaně znovu nepoužívala.

## Monitorování a řešení problémů

Aplikace používá **Microsoft OpenTelemetry Distro**, nyní doporučované službou
Microsoft Learn pro novou instrumentaci v Pythonu a migrace z OpenCensus.
Inicializuje se před Flaskem a vybírá pouze pojmenovaný `database_app` protokolovací záznamník.
Nastavení Application Insights se předávají prostřednictvím infrastruktury, nikoli ukládáním do repozitáře
připojovacích řetězců nebo vypisováním výstupů nasazení.

Automatická telemetrie požadavků Flasku a pojmenované aplikační protokoly jsou povoleny, když
`APPLICATIONINSIGHTS_CONNECTION_STRING` je k dispozici. To **ne** konfiguruje
auditování SQL, závislostní spany SQL, upozornění ani privátní síťové připojení. Lokální testy
ponechávají telemetrii vypnutou. Neinicializujte distribuce Microsoft i Azure Monitor
v jednom procesu ani nepovolujte duplicitní automatickou instrumentaci App Service.

Po požadavcích zkontrolujte protokoly Application Insights, počítejte s prodlevou při ingestování:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Nasazení image se nezdařilo:** Zkontrolujte verzi azd, Docker, výstup endpointu ACR a propagaci přiřazení role v registru. Opakujte `azd deploy` po propagaci; nepovolujte hesla správce registru.
• **Chyby ODBC:** Image nainstaluje Driver 18 a `libgssapi-krb5-2`. Nativní vývoj potřebuje stejný podporovaný ovladač; samotná instalace pyodbc nestačí.
• **Selhání bootstrapu:** Ověřte, že identita CLI a předplatné odpovídají azd, zkontrolujte `SQL_CLIENT_IP`, poté znovu spusťte hook. Hook záměrně potlačuje nezpracované výjimky přihlašovacích údajů/výjimky ovladače.
  Selhání uvádějí pouze SQLSTATE a číselné kódy chyb SQL, nikdy zprávu
  ovladače. SQLSTATE `42000` s kódem SQL `40615` označuje blokování firewallem SQL.
  Veřejnou IP adresu, kterou zjistí služba HTTPS pro zjištění IP použitá přes proxy, může být odlišná od odchozí adresy
  IP adresy používané odchozím připojením SQL/TDS. Ověřte skutečnou
  výstupní adresu klienta SQL soukromým způsobem a povolte pouze tuto konkrétní adresu IPv4;
  nikdy kvůli řešení potíží nerozšiřujte pravidla firewallu na všechny klientské adresy.
• **Kontrola stavu 503:** Zkontrolujte schéma, SID obsaženého uživatele, oprávnění SELECT a firewall SQL. Nikdy nevypínejte ověřování TLS, abyste obešli chybu připojení.
  Provozní protokoly obsahují pouze SQLSTATE a číselné kódy SQL. V případě selhání přihlášení
  ověřte, že SID SQL kóduje **ID klienta**.
  Bootstrap záměrně odmítne existujícího uživatele s jiným SID; správce
  musí tohoto ukázkového uživatele zkontrolovat a znovu vytvořit, místo aby jej bez upozornění
  přemapoval.
• **Změny schématu:** Aktualizujte administrativní bootstrap/migrace a znovu spusťte hook. `azd deploy` samotné záměrně nemohou změnit schéma.

## Cvičení, náklady a úklid

Zkuste chybějící ID produktu a potom pomocí SQL Query nastavte cenu produktu na nulu
Editor jako správce. `/products/1` by měl vrátit `0.0`, nikoli `null`.
Poté obnovte původní cenu. Neprovádějte testy na produkčních datech.

B1 App Service, Basic SQL a Basic ACR jsou průběžně zpoplatněné; u Log Analytics
mohou příjem a ukládání dat zvýšit náklady. Zastavení webové aplikace nezastaví u App Service účtování
plánových poplatků. Podívejte se na [kalkulačku cen](https://azure.microsoft.com/pricing/calculator/).

**Výukové zkratky:** Veřejné síťové připojení SQL je povoleno. `AllowAzureServices`
umožňuje provoz pocházející z Azure z předplatných jiných zákazníků a také
tuto aplikaci; stále se na ni vztahuje autorizace Entra. `DeveloperBootstrap` umožňuje vaší
jedné zadané IP adrese a přetrvává, takže opětovné spuštění bootstrapu/funguje pro místní vývoj.
Až toto pravidlo přestanete potřebovat, odeberte ho nebo pomocí azd odeberte celý ukázkový projekt.
Produkční prostředí také vyžaduje ověřování API, soukromé/síťové připojení s omezeným rozsahem, formální
migrace, kontrolu observability, zálohování/testování obnovy a aktualizace závislostí.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Zkontrolujte výzvu k odstranění a odstraňte pouze prostředky vyhrazené pro ukázku.
Odeberte vlastní místní testovací image pomocí `docker image rm database-app:local`.

## Oficiální reference

Implementace byla posouzena na základě těchto zdrojů dne **2026-12-10**.
Nasazení do cloudu, ověřování Entra/oprávnění a příjem telemetrie stále
vyžadují k ověření skutečné předplatné; místní mocky to nedokazují.

• [Stabilní verze Pythonu](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: nastavení Pythonu](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Zdrojový kód distribuce Microsoft OpenTelemetry](https://github.com/microsoft/opentelemetry-distro-python)
• [Kontejnery App Service s azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [Hooky azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [ODBC Driver 18 v Linuxu](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [Přístupové tokeny Entra pro ODBC](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER se SID a TYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Konfigurace Entra pro Azure SQL](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Příklady kontejnerů](../../../../examples/container-app) · [Domovská stránka kurzu](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->