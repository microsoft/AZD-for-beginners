# Flask és Azure SQL az App Service-en

**Szint:** Középhaladó · **Idő:** 30–60 perc az előfeltételek teljesítése után

Csak olvasható Flask API üzembe helyezése az Azure Developer CLI használatával (`azd`). Ez a minta a
Microsoft Entra-tokeneket használja SQL-jelszavak helyett. A felügyelt identitás egy Azure-
identitás, amelyet az alkalmazásához rendelnek; az Azure biztosítja hozzá a hitelesítő adatokat.

Az **ugyanaz a Dockerfile helyben és a Linux App Service-ben is fut**. A forráskód/ZIP
telepítéssel ellentétben ez a tényleges Microsoft SQL ODBC rendszer-illesztőprogramot is telepíti, valamint
a Python-csomagokat is. Jelszó, API-kulcs vagy registry-rendszergazdai hitelesítő adat
megadása nem szükséges.

## Amit megtanulsz

Kiépíted az infrastruktúrát, inicializálod az adatbázist telepítési
rendszergazdaként, majd az API-t különálló, csak olvasási jogosultságú identitásként futtatod.

Azt is meg tudod különböztetni, ha egy termék hiányzik (404) az adatbázis-kimaradástól (503 a
készenléti végponton), és helyi teszteket futtathatsz Azure-előfizetés nélkül.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Erőforrások: dedikált erőforráscsoport, B1 Linux App Service-csomag, konténeres Web App,
Basic Azure Container Registry, felhasználó által hozzárendelt felügyelt identitás, kizárólag Entra-alapú SQL
kiszolgáló, Basic 2 GB-os SQL-adatbázis, Application Insights és Log Analytics.

## Előfeltételek

A telepítéshez telepítse az alábbi eszközöket. A Dockernek Linux-konténereket kell futtatnia.
A gazdagép Pythonja csak szabványos könyvtárat használó telepítési hookokat futtat; nincs szüksége
Flaskre, pyodbc-ra vagy helyileg telepített ODBC-illesztőprogramra.

Használd ugyanazt az **Azure-fiókot, bérlőt és előfizetést** a `az` és `azd`.
Az alapértelmezett sablon emberi telepítési felhasználót vár el, nem pedig CI-szolgáltatásnevet.

• **Azure Developer CLI:** Stabil `azd` **1.40.1 vagy újabb**, App Service-konténeres üzembehelyezési támogatással.
• **Azure CLI:** Jelentkezzen be olyan identitással, amely SQL Entra-rendszergazdává tehető.
• **Docker:** Linux-rendszerű `amd64` konténerek készítése és futtatása, ARM-alapú fejlesztői gépeken is.
• **Python:** A hookokhoz a gazdagépen Python 3.10+ szükséges; az alkalmazás lemezképe a **3.15.3**, 2026-12-10-én ellenőrzött legújabb stabil kiadást használja.
• **PowerShell 7:** A Windows azd hookokhoz szükséges. A POSIX hookok a `sh` és `python3`.
• **Azure-engedélyek:** Erőforrások létrehozása, valamint `Microsoft.Authorization/roleAssignments/write`például Contributor és Role Based Access Control Administrator a telepítés hatókörében. A kiépítés az alkalmazáshoz ACR-hatókörű AcrPull, a telepítést végzőhöz pedig AcrPush szerepkört rendel.
• **Hálózat:** Ismerje a gépe nyilvános kimenő IPv4-címét. A VPN vagy a vállalati proxy módosíthatja azt a címet, amelyet az SQL lát.

```powershell
azd version
az version
docker version
azd auth login
az login
```

A Python-függőségek a 2026-12-10-én ellenőrzött stabil kiadásokra vannak rögzítve:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1, valamint
microsoft-opentelemetry 1.6.0. Az image Debian 13-at használ (Trixie), amelyet a
Microsoft ODBC Driver 18 támogat, és telepíti a jelenlegi `msodbcsql18` csomagot a
Microsoft Debian 13-as tárházából. A buildelés elfogadja az illesztőprogram EULA-ját.
A Docker-build alapértelmezés szerint a nyilvános PyPI-indexet használja; `PYTHON_PACKAGE_INDEX` egy
szervezet által megbízhatónak tartott HTTPS-csomagtükör opcionális build argumentuma.
Soha ne helyezz el tükör-hitelesítő adatokat build argumentumokban.

## Telepítés és inicializálás

Az alábbi parancsok a PowerShellt használják az adattár gyökérkönyvtárából. Adja meg saját
nyilvános IPv4-címét bizalmasan; ne illesszen be fiókadatokat vagy tokeneket a
Gitbe, hibajegyekbe vagy naplókba. `azd` a környezeti értékeket a figyelmen kívül hagyott `.azure`
könyvtárban tárolja.

A kiépítés módosítja az Azure-erőforrásokat, és létrehozza a dokumentált szerepkör-hozzárendeléseket.
A futtatás előtt tekintse át a sablont és a költségvonzatokat.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Amikor a rendszer kéri, válasszon egy támogatott régiót. `AZURE_PRINCIPAL_ID`, amelyet az azd biztosít,
az SQL Entra-rendszergazda lesz. Az SQL-jelszavas hitelesítés le van tiltva.
Az üzembe helyezés függőben hagy egy konténerkép-hivatkozást; a webhely csak akkor kezdi kiszolgálni
az alkalmazást, miután `azd deploy` elkészíti, feltölti és kiválasztja a konténerképét.

A `postprovision` hook:

1. Az alkalmazáskonténer-kép egyedi címkével ellátott helyi másolatát készíti el.
2. SQL-hatókörű hozzáférési tokent szerez be az Azure CLI-munkamenetből, a
   kiépített előfizetés használatával.
3. Ezt a tokent egy rövid élettartamú konténernek adja át a **standard bemenetén keresztül**, nem parancssori argumentumként,
   környezeti fájlban, képrétegben vagy telepítési kimenetben.
4. Létrehozza `dbo.products` és csak akkor tölt fel öt sort, ha a tábla üres.
5. Önálló adatbázis-felhasználót hoz létre az alkalmazás felügyelt identitásához, és megadja neki a
   **SELECT-jogosultságot a `dbo.products` táblára, és csak arra**. Az explicit SID-alapú létrehozással elkerülhető, hogy szükség legyen
   az SQL-kiszolgáló identitásához szükséges címtárolvasási jogosultságokra. Felügyelt `TYPE = E`
   identitások esetén ez a SID az identitás **ügyfél-azonosítóját**, kódolja, nem pedig az
   objektum/szolgáltatásnév-azonosítóját. A hook ezt olvassa be `WEB_IDENTITY_CLIENT_ID`; az alkalmazás
   ugyanazt az identitást a `AZURE_CLIENT_ID`használatával választja ki. Az objektum-/szolgáltatásnév-azonosítók továbbra is megfelelőek az
   Azure-szerepkör-hozzárendelésekhez, de ehhez az SQL SID-hez nem használhatók.
6. Atomi módon véglegesít, hiba esetén pedig visszagörget, majd eltávolítja a konténerét és az
   egyedi címkével ellátott képet. A tranzakciós alkalmazászár sorosítja a bootstrap-futtatásokat.
   A tranzakció tulajdonjoga az ODBC-nél marad (`autocommit=False` és
   `commit()`/`rollback()`); nem kerül hozzá explicit SQL- `BEGIN TRANSACTION` utasítás.
   A sikert csak a véglegesítés és a kapcsolat lezárásának befejeződése után naplózza.

Az alkalmazás indításkor soha nem inicializál sémát, és nem tölt be kezdőadatokat, továbbá nincs DDL/írási
jogosultsága. A Gunicorn egyszerűen kiszolgálja a kéréseket. A bootstrap rövid ideig újrapróbálkozik az SQL
készenlétének ellenőrzéséig. Ha ez sikertelen, ellenőrizd a CLI-identitásodat, az SQL Entra-rendszergazdát és a
tűzfal címét, majd próbáld újra:

```powershell
azd hooks run postprovision
azd deploy
```

Az alkalmazásidentitás törlése/lecserélése nem képezi le észrevétlenül egy meglévő
SQL-felhasználót: a rendszerindítási folyamat meghiúsul, így a rendszergazda előbb ellenőrizheti ezt a felhasználót.
A minta régebbi, jelszóalapú verziójáról történő migrációhoz egy
**új azd-környezetet kell használni**; egy meglévő kiszolgáló hitelesítésének és felhasználóinak átalakítása
külön rendszergazdai migráció.

## A telepített API ellenőrzése

A telepítés után hívd meg az alábbi végpontokat. Az API-nak nincs böngészős felülete vagy írási
útvonalai. Az üres tábla is érvényes; egy érintetlen adatbázisban öt
terméket kell látnod.

`/health` ellenőrzi, hogy az alkalmazás le tudja-e kérdezni a **tényleges products táblát**, nem csupán
kapcsolatot nyitni. Ezért észleli a hiányzó sémát és a hiányzó SELECT
jogosultságot, valamint a kapcsolódási hibákat.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Elvárt: a főoldal 200-as, az állapot-ellenőrzés pedig 200-as választ ad a következővel `status: healthy`; öt termék; a Laptop ára
1299.99; nem létező azonosító esetén 404. Adatbázishiba esetén az állapot-ellenőrzés 503-at, a lekérdezés pedig 500-at ad vissza,
általános hibaüzenetekkel, amelyek nem fedik fel a kapcsolat/fiókadatait.

## Helyi ellenőrzés Azure nélkül

Ezek a parancsok felépítik a tényleges futtatókörnyezetet, és futtatják a standard könyvtári egységteszteket.
A tesztek SQL-kapcsolatokat és hitelesítő adatokat szimulálnak, **nem** a Flask útválasztását vagy a válasz
szerializálását. Azure-bejelentkezés, SQL-szolgáltatás, titok vagy telemetriai célpont nem
szükséges.

Az alábbi HTTP-fixture kifejezetten **mockolt SQL**: a Gunicorn működését és a
HTTP-szerződést ellenőrzi, nem pedig az Azure SQL-hitelesítést vagy az SQL-szintaxist. A tesztfájlok ki vannak zárva
az alkalmazás rendszerképéből.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

Élő, helyi HTTP-alapellenőrzéshez válassz egyedi konténernevet és egy szabad portot:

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

Várjon egy pillanatot, amíg a Gunicorn elindul, mielőtt kéréseket küldene. A hibák ellenőrzéséhez,
futtassa a lemezképet a szokásos módon **SQL-beállítások nélkül**: `/` 200 marad, és `/health`
503-at ad vissza. Szándékosan nincs olyan futásidejű kapcsoló, amely engedélyezné a hamis adatbázist.

Infrastruktúra fordítása kiépítés nélkül:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Helyi fejlesztés valódi SQL-adatbázissal

A natív fejlesztéshez használj telepített Python 3.15-öt és Microsoft ODBC Driver 18-at.
Az alkalmazás az Azure CLI-identitásodat használja, ha `AZURE_CLIENT_ID` nincs beállítva. Az Azure beállítja
ezt a változót a telepített konténerhez rendelt felügyelt identitásra.

Jelentkezzen be a beállított SQL Entra-rendszergazdai fiókkal, vagy kérjen meg egy rendszergazdát
hogy hozzon létre egy külön fejlesztői felhasználót megfelelő adatbázis-jogosultságokkal. Győződjön meg arról
hogy a fejlesztői tűzfalszabály megfelel az aktuális kimenő IP-címének.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` egy hivatkozás, **nem töltődik be automatikusan**. Az alkalmazás egy
titkosított kapcsolati karakterláncot állít össze külön megadott gazdagépnév/adatbázis-beállításokból, és biztosít
minden kapcsolathoz egy új Entra-hozzáférési tokent. Az ODBC-kapcsolatkészletezés le van tiltva, így
a lezárt, tokennel hitelesített kapcsolatok nem kerülnek váratlanul újrafelhasználásra.

## Figyelés és hibakeresés

Az alkalmazás ezt használja: **Microsoft OpenTelemetry Distro**, amelyet most a
Microsoft Learn új Python-instrumentációhoz és OpenCensus-migrációkhoz ajánl.
Az alkalmazás a Flask előtt inicializálódik, és csak a megadott `database_app` logger
Az Application Insights beállításait az infrastruktúra biztosítja, nem pedig verziókezelőbe mentett
kapcsolati karakterláncok vagy kiírt telepítési kimenetek formájában.

Az automatikus Flask-kéréstelemetria és a névvel ellátott alkalmazásnaplók engedélyezve vannak, ha
`APPLICATIONINSIGHTS_CONNECTION_STRING` jelen van. Ez **nem** konfigurálja
az SQL-auditálást, az SQL-függőségi spaneket, a riasztásokat vagy a privát hálózatkezelést. A helyi tesztek
letiltva hagyják a telemetriát. Ne inicializálja ugyanabban a folyamatban a Microsoft és az Azure Monitor
disztribúcióit is, és ne engedélyezze az App Service ismétlődő automatikus műszerezését.

A kérések után az adatbetöltési késleltetés figyelembevételével vizsgálja meg az Application Insights naplóit:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **A rendszerkép telepítése sikertelen:** Ellenőrizze az azd verzióját, a Dockert, az ACR-végpont kimenetét és a registry-szerepkör-hozzárendelés propagálását. Próbálja újra `azd deploy` a propagálás után; ne engedélyezze a registry rendszergazdai jelszavait.
• **ODBC-hibák:** A rendszerkép telepíti a Driver 18-at, és `libgssapi-krb5-2`. A natív fejlesztéshez ugyanaz a támogatott illesztőprogram szükséges; önmagában a pyodbc telepítése nem elegendő.
• **A bootstrap sikertelen:** Ellenőrizze, hogy a CLI-identitás és az előfizetés megegyezik-e az azd által használttal, ellenőrizze `SQL_CLIENT_IP`, majd futtassa újra a hookot. A hook szándékosan elrejti a hitelesítő adatok nyers/illesztőprogram-kivételeit.
  A hibajelentések csak az SQLSTATE-et és a numerikus SQL-hibakódokat tartalmazzák, az illesztőprogram
  üzenetét soha. Az SQLSTATE `42000` az SQL-kóddal együtt `40615` SQL-tűzfal általi elutasítást jelez.
  A proxyn keresztül elért HTTPS echo-IP-szolgáltatás más nyilvános
  IP-címet jelezhet, mint a SQL által használt kimenő cím/TDS-kapcsolat. Ellenőrizze a tényleges
  SQL-ügyfél kimenő címét nem nyilvános módon, és csak ezt a pontos IPv4-címet engedélyezze;
  hibaelhárítás céljából soha ne tágítsa ki a tűzfalat az összes ügyfélcímre.
• **503-as állapot:** Ellenőrizze a sémát, az adatbázisban definiált felhasználó SID-jét, a SELECT jogosultságot és az SQL-tűzfalat. Kapcsolati hiba megkerüléséhez soha ne tiltsa le a TLS-ellenőrzést.
  A futásidejű naplók csak SQLSTATE-et és numerikus SQL-kódokat tartalmaznak. Bejelentkezési hibák esetén
  ellenőrizze, hogy az SQL SID a kiválasztott felügyelt identitás **ügyfél-azonosítóját**.
  A bootstrap szándékosan elutasítja a meglévő, eltérő SID-jű felhasználót; egy
  rendszergazdának felül kell vizsgálnia és újra létre kell hoznia ezt a mintafelhasználót, ahelyett hogy csendben
  újratérképezné.
• **Sémamódosítások:** Frissítse az adminisztratív bootstrap/migrációit, majd futtassa újra a hookot. `azd deploy` önmagában szándékosan nem módosíthatja a sémát.

## Gyakorlatok, költségek és takarítás

Próbáljon ki egy nem létező termékazonosítót, majd SQL Query segítségével állítsa nullára egy termék árát
Szerkesztőben rendszergazdaként. `/products/1` azt kell visszaadnia `0.0`, nem pedig `null`.
Utána állítsa vissza az eredeti árat. Ne gyakoroljon éles adatokon.

A B1 App Service, a Basic SQL és a Basic ACR folyamatos díjakkal jár; a Log Analytics
adatbetöltése és tárolása további költségeket jelenthet. A webalkalmazás leállítása nem állítja le az App Service
csomag díjait. Tekintse meg a [díjkalkulátort](https://azure.microsoft.com/pricing/calculator/).

**Oktatási célú egyszerűsítések:** Az SQL nyilvános hálózati hozzáférése engedélyezve van. `AllowAzureServices`
engedélyezi a más ügyfelek előfizetéseiből érkező, Azure-ből kiinduló forgalmat, valamint
ezt az alkalmazást is, továbbra is Entra-hitelesítéshez kötötten. `DeveloperBootstrap` engedélyezi az Ön által megadott
egyetlen IP-címet, és megmarad, így a bootstrap újbóli futtatásakor/működik a helyi fejlesztés.
Távolítsa el ezt a szabályt, ha már nincs rá szükség, vagy az azd használatával távolítsa el a teljes mintát.
Az éles környezethez API-hitelesítésre, privát/hatókörű hálózatra, formális
migrációkra, megfigyelhetőségi felülvizsgálatra, biztonsági mentés/és helyreállítás tesztelésére, valamint a függőségek frissítésére is szükség van.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Tekintse át a törlési párbeszédpanelt, és csak a mintához dedikált erőforrásokat távolítsa el.
Saját helyi tesztképét a következővel távolíthatja el `docker image rm database-app:local`.

## Hivatalos hivatkozások

A megvalósítást ezeknek a forrásoknak az alapján vizsgálták felül ekkor: **2026-12-10**.
Felhőalapú telepítés, Entra-hitelesítési/engedélyek és telemetriabetöltés továbbra is
valódi előfizetést igényelnek az ellenőrzéshez; a helyi mockok nem bizonyítják ezeket.

• [Python stabil kiadásai](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: Python beállítása](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Microsoft OpenTelemetry-disztribúció forrása](https://github.com/microsoft/opentelemetry-distro-python)
• [App Service-konténerek az azd használatával](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [azd-hookok](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [ODBC Driver 18 Linuxon](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [ODBC Entra hozzáférési tokenek](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER SID és TYPE megadásával](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Azure SQL Entra konfigurálása](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Konténerpéldák](../../../../examples/container-app) · [A kurzus kezdőlapja](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->