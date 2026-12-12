# Flask na Azure SQL kwenye Huduma ya App

**Kiwango:** Wastani · **Muda:** Dakika 30–60 baada ya mahitaji ya awali

Sambaza API ya Flask ya kusoma pekee kwa kutumia Azure Developer CLI (`azd`). Sampuli hii hutumia
tokeni za Microsoft Entra badala ya nywila za SQL. Utambulisho unaodhibitiwa ni utambulisho wa Azure
uliokabidhiwa kwa programu yako; Azure hutoa vitambulisho vyake.

Hiyo **Dockerfile ileile huendeshwa katika mazingira ya eneo lako na kwenye Linux App Service**. Tofauti na chanzo/ZIP
usambazaji, hii husakinisha kiendeshi halisi cha mfumo cha Microsoft SQL ODBC pamoja na
vifurushi vya Python. Hakuna nywila, funguo za API, au hati tambulishi za msimamizi wa sajili zinazohitajika
.

## Unachojifunza

Utaandaa miundombinu, utaanzisha hifadhidata kama msimamizi wa
uwekaji, kisha uendeshe API kwa kutumia utambulisho tofauti wenye ruhusa za kusoma pekee.

Pia utatofautisha bidhaa isiyopatikana (404) na hitilafu ya hifadhidata (503 kwenye
endpoint ya utayari), na uendeshe majaribio ya ndani bila usajili wa Azure.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Rasilimali: kikundi maalum cha rasilimali, mpango wa App Service wa Linux wa B1, programu ya wavuti ya kontena,
Azure Container Registry ya Basic, utambulisho unaosimamiwa uliokabidhiwa na mtumiaji, SQL ya Entra pekee
seva, hifadhidata ya SQL ya Basic ya GB 2, Application Insights, na Log Analytics.

## Mahitaji ya awali

Kwa ajili ya usambazaji, sakinisha zana zilizo hapa chini. Docker lazima iwe inaendesha kontena za Linux.
Python ya mashine mwenyeji huendesha tu hooks za usambazaji za maktaba ya kawaida; haihitaji
Flask, pyodbc, au kiendeshi cha ODBC kilichosakinishwa ndani ya mfumo.

Tumia **akaunti ileile ya Azure, tenant na subscription** kwa `az` na `azd`.
Kiolezo chaguomsingi kinatarajia mtumiaji binadamu wa utumaji, si service principal ya CI.

• **Azure Developer CLI:** Imara `azd` **1.40.1 au matoleo mapya zaidi**, pamoja na usaidizi wa kupeleka kontena za App Service.
• **Azure CLI:** Ingia ukitumia utambulisho unaoweza kuwa msimamizi wa SQL Entra.
• **Docker:** Jenga na endesha Linux `amd64` kontena, ikiwemo kwenye mashine za usanidi za ARM.
• **Python:** Python 3.10+ kwenye mashine mwenyeji kwa ajili ya hooks; picha ya programu hutumia **3.15.3**, toleo thabiti la hivi karibuni lililothibitishwa tarehe 2026-12-10.
• **PowerShell 7:** Inahitajika kwa hooks za azd za Windows. Hooks za POSIX hutumia `sh` na `python3`.
• **Ruhusa za Azure:** Uundaji wa rasilimali pamoja na `Microsoft.Authorization/roleAssignments/write`, kwa mfano Contributor na Role Based Access Control Administrator katika upeo wa uwekaji. Utoaji wa rasilimali hukabidhi AcrPull yenye upeo wa ACR kwa programu na AcrPush kwa mtekelezaji wa uwekaji.
• **Mitandao:** Jua anwani ya IPv4 ya umma inayotumiwa na mashine yako kwa muunganisho unaotoka. VPN au proksi ya kampuni inaweza kubadilisha anwani inayoonekana na SQL.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Vitegemezi vya Python vimefungwa kwenye matoleo thabiti yaliyokaguliwa tarehe 2026-12-10:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1, na
microsoft-opentelemetry 1.6.0. Picha hutumia Debian 13 (Trixie), inayoungwa mkono na
Microsoft ODBC Driver 18, na husakinisha kilicho cha sasa `msodbcsql18` kifurushi kutoka
hazina ya Microsoft ya Debian 13. Ujenzi hukubali EULA ya kiendeshi hicho.
Muundo wa Docker kwa chaguo-msingi hutumia faharasa ya umma ya PyPI; `PYTHON_PACKAGE_INDEX` ni
kigezo cha hiari cha ujenzi kwa kioo cha vifurushi cha HTTPS kinachoaminika cha shirika.
Usiweke kamwe vitambulisho vya kuingia kwenye kioo katika hoja za ujenzi.

## Sambaza na uanzishe

Amri zifuatazo hutumia PowerShell kutoka kwenye mzizi wa hazina. Toa yako mwenyewe
anwani ya IPv4 ya umma kwa faragha; usibandike maelezo ya akaunti au tokeni kwenye
Git, masuala, au kumbukumbu za mfumo. `azd` huhifadhi thamani za mazingira ndani ya saraka iliyopuuzwa ya `.azure`
saraka.

Uwekaji wa rasilimali hubadilisha rasilimali za Azure na kuunda ugawaji wa majukumu ulioandikwa.
Kagua kiolezo na athari za gharama kabla ya kukiendesha.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Chagua eneo linalotumika unapoombwa. `AZURE_PRINCIPAL_ID`, inayotolewa na azd,
anakuwa msimamizi wa SQL Entra. Uthibitishaji kwa nenosiri la SQL umezimwa.
Utoaji huacha rejeleo la picha ya kontena likisubiri; tovuti huanza kuhudumia
programu tu baada ya `azd deploy` kuunda, kusukuma, na kuchagua picha yake.

Hii `postprovision` hook:

1. Hujenga nakala ya ndani ya image ya programu yenye lebo ya kipekee.
2. Hupata tokeni ya ufikiaji yenye upeo wa SQL kutoka kwenye kipindi chako cha Azure CLI, kwa kutumia
   usajili uliotayarishwa.
3. Hupitisha tokeni hiyo kwa kontena la muda mfupi kupitia **stdin**, si hoja za amri,
   faili ya mazingira, safu ya image, au matokeo ya deployment.
4. Huunda `dbo.products` na hujaza safu tano tu wakati jedwali liko tupu.
5. Huunda mtumiaji wa hifadhidata iliyofungwa kwa utambulisho unaodhibitiwa wa programu na kumpa ruhusa ya
   **SELECT kwenye `dbo.products` pekee**. Uundaji wa wazi unaotegemea SID huepusha hitaji la
   ruhusa za kusoma saraka kwa utambulisho wa seva ya SQL. Kwa `TYPE = E`
   utambulisho unaodhibitiwa, SID hii husimba **client ID**, si
   object/principal ID. Hook husoma `WEB_IDENTITY_CLIENT_ID`; programu huchagua
   utambulisho huo huo kupitia `AZURE_CLIENT_ID`. Principal IDs hubaki sahihi kwa
   ukabidhi wa majukumu ya Azure, lakini hazipaswi kutumiwa kwa SID hii ya SQL.
6. Hufanya commit kwa atomiki, au hurudisha nyuma iwapo kutatokea hitilafu, kisha huondoa kontena lake na
   image yenye lebo ya kipekee. Kufuli la programu la kiamala husawazisha uendeshaji wa bootstrap.
   Umiliki wa muamala hubaki kwa ODBC (`autocommit=False` na
   `commit()`/`rollback()`); hakuna SQL ya wazi `BEGIN TRANSACTION` inayoongezwa juu yake.
   Mafanikio huandikwa kwenye kumbukumbu baada tu ya commit na kufungwa kwa muunganisho kukamilika.

Programu haiundi kamwe schema wala kuingiza data za awali wakati wa kuanza, na haina DDL/ya kuandika
ruhusa. Gunicorn huhudumia maombi tu. Bootstrap hujaribu kwa muda mfupi kuhakikisha SQL iko katika hali ya
utayari. Ikishindwa, angalia utambulisho wako wa CLI, msimamizi wa SQL Entra, na
anwani ya ngome ya mtandao, kisha ujaribu tena:

```powershell
azd hooks run postprovision
azd deploy
```

Kufuta/kubadilisha utambulisho wa programu hakumhamishii kimyakimya
mtumiaji wa SQL aliyepo: mchakato wa kuanzisha mfumo hushindwa ili msimamizi aweze kumkagua kwanza mtumiaji huyo.
Uhamishaji kutoka toleo la zamani la sampuli hii linalotumia nenosiri unapaswa kutumia
**mazingira mapya ya azd**; kubadilisha uthibitishaji na watumiaji wa seva iliyopo
ni uhamishaji tofauti wa kiutawala.

## Thibitisha API iliyowekwa

Baada ya kusambaza, piga endpointi zilizo hapa chini. API haina kiolesura cha kivinjari wala njia za kuandika
data. Jedwali tupu ni halali; kwenye hifadhidata ambayo haijabadilishwa unapaswa kuona bidhaa tano
.

`/health` hukagua kwamba programu inaweza kuuliza data kutoka kwenye **jedwali halisi la bidhaa**, si tu
kufungua muunganisho. Kwa hiyo, hutambua schema isiyokuwepo na ruhusa ya SELECT isiyokuwepo
pamoja na hitilafu za muunganisho.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Yanayotarajiwa: ukurasa wa nyumbani 200; health 200 ikiwa na `status: healthy`; bidhaa tano; Laptop yenye bei ya
1299.99; ID isiyopo 404. Hitilafu ya hifadhidata hurudisha health 503 na query 500,
ikiwa na makosa ya jumla ambayo hayaonyeshi maelezo ya muunganisho/ya akaunti.

## Uthibitishaji wa ndani bila Azure

Amri hizi huunda mazingira halisi ya utekelezaji na kuendesha majaribio ya vitengo vya maktaba ya kawaida.
Majaribio huiga miunganisho ya SQL na vitambulisho vya kuingia, **si** uelekezaji wa Flask au ubadilishaji wa majibu
kuwa mfululizo. Hakuna kuingia katika Azure, huduma ya SQL, siri, au mahali pa telemetry
vinavyohitajika.

Kifaa cha majaribio cha HTTP hapa chini kinatumia kwa makusudi **SQL ya kuiga**: kinathibitisha Gunicorn na
mkataba wa HTTP, wala si uthibitishaji wa Azure SQL au sintaksia ya SQL. Faili za majaribio hazijajumuishwa
kwenye picha ya programu.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

Kwa ukaguzi wa awali wa HTTP wa ndani unaoendelea, chagua jina la kipekee la kontena na nambari ya mlango isiyotumika:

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

Subiri kwa muda mfupi Gunicorn ianze kabla ya kutuma maombi. Ili kuangalia hitilafu,
endesha image kama kawaida **bila mipangilio ya SQL**: `/` inabaki 200 na `/health`
inarudisha 503. Kwa makusudi, hakuna swichi ya wakati wa utekelezaji inayowezesha hifadhidata bandia.

Kompila miundombinu bila kuiandaa:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Utengenezaji wa ndani kwa kutumia SQL halisi

Tumia Python 3.15 iliyosakinishwa na Microsoft ODBC Driver 18 kwa ajili ya uendelezaji wa asili.
Programu hutumia utambulisho wako wa Azure CLI wakati `AZURE_CLIENT_ID` haijawekwa. Azure huweka
kigezo hicho kuwa utambulisho unaodhibitiwa uliokabidhiwa kwenye kontena lililotumwa.

Ingia kama msimamizi wa SQL Entra aliyeandaliwa, au umwombe msimamizi
akuunde mtumiaji tofauti wa msanidi programu mwenye ruhusa zinazofaa za hifadhidata. Hakikisha
sheria ya ngome ya msanidi programu inalingana na anwani yako ya sasa ya kutoka.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` ni rejeleo, **halipakuliwi kiotomatiki**. Programu huunda
mfuatano wa muunganisho uliosimbwa kwa njia fiche kutokana na jina tofauti la mpangishaji/na mipangilio ya hifadhidata na kutoa
tokeni mpya ya ufikiaji ya Entra kwa kila muunganisho. Uwekaji kwenye dimbwi la ODBC umezimwa ili
miunganisho iliyofungwa iliyothibitishwa kwa tokeni isitumiwe tena bila kutarajiwa.

## Ufuatiliaji na utatuzi wa matatizo

Programu hutumia **Microsoft OpenTelemetry Distro**, inayopendekezwa sasa na
Microsoft Learn kwa ajili ya uwekaji wa instrumentation mpya ya Python na uhamishaji kutoka OpenCensus.
Huanzishwa kabla ya Flask na huchagua tu `database_app` logger iliyotajwa.
Mipangilio ya Application Insights hutolewa kupitia miundombinu, si kwa kuweka kwenye hazina
mifuatano ya muunganisho au kuchapisha matokeo ya uwekaji.

Telemetry ya kiotomatiki ya maombi ya Flask na kumbukumbu za programu zilizopewa majina huwashwa wakati
`APPLICATIONINSIGHTS_CONNECTION_STRING` ipo. Hii **haifanyi** usanidi
ukaguzi wa SQL, vipindi tegemezi vya SQL, arifa au mitandao ya faragha. Majaribio ya ndani
huacha telemetry ikiwa imezimwa. Usianzishe distros za Microsoft na Azure Monitor kwa pamoja
katika mchakato mmoja, wala kuwasha uingizaji otomatiki wa ala za App Service unaojirudia.

Baada ya maombi, kagua Application Insights Logs, ukizingatia ucheleweshaji wa kuingiza data:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Uwekaji wa picha unashindwa:** Kagua toleo la azd, Docker, matokeo ya endpoint ya ACR, na uenezaji wa ugawaji wa jukumu la registry. Jaribu tena `azd deploy` baada ya uenezaji; usiwashie nywila za msimamizi wa registry.
• **Hitilafu za ODBC:** Picha husakinisha Driver 18 na `libgssapi-krb5-2`. Uendelezaji asilia unahitaji kiendeshi kilekile kinachotumika; kusakinisha pyodbc pekee hakutoshi.
• **Bootstrap inashindwa:** Thibitisha kuwa utambulisho wa CLI na usajili vinaendana na azd, kagua `SQL_CLIENT_IP`, kisha endesha hook tena. Hook huficha kimakusudi maelezo ghafi ya kitambulisho/hitilafu za driver.
  Hitilafu huripoti SQLSTATE na misimbo ya nambari ya hitilafu za SQL pekee, kamwe si ujumbe wa
  driver. SQLSTATE `42000` pamoja na msimbo wa SQL `40615` huashiria kukataliwa na ngome ya SQL.
  Huduma ya HTTPS ya echo-IP inayofikiwa kupitia proksi inaweza kuripoti anwani tofauti ya umma ya
  IP ikilinganishwa na anwani ya kutoka inayotumiwa na muunganisho wa/TDS. Thibitisha anwani halisi ya kutoka kwa
  mteja wa SQL kwa njia ya faragha na uruhusu anwani hiyo halisi ya IPv4 pekee;
  usipanue kamwe ngome ili kujumuisha anwani zote za wateja kwa madhumuni ya utatuzi.
• **Hali 503:** Kagua schema, SID ya mtumiaji aliyejumuishwa, ruhusa ya SELECT, na ngome ya SQL. Usiwahi kuzima uthibitishaji wa TLS ili kukwepa hitilafu ya muunganisho.
  Kumbukumbu za runtime huwa na SQLSTATE na misimbo ya nambari ya SQL pekee. Kwa hitilafu za kuingia,
  thibitisha kuwa SID ya SQL inasimba **ID ya mteja ya utambulisho unaodhibitiwa uliochaguliwa**.
  Bootstrap hukataa kimakusudi mtumiaji aliyepo aliye na SID tofauti; msimamizi
  lazima akague na kuunda upya mtumiaji huyo wa mfano badala ya kimyakimya
  kuupa ramani upya.
• **Mabadiliko ya schema:** Sasisha bootstrap ya kiutawala/uhamishaji na uendeshe hook tena. `azd deploy` ikiwa peke yake, imekusudiwa kutoweza kubadilisha schema.

## Mazoezi, gharama, na usafishaji

Jaribu kitambulisho cha bidhaa kisichopatikana, kisha weka bei ya bidhaa kuwa sifuri kupitia SQL Query
Editor kama msimamizi. `/products/1` inapaswa kurejesha `0.0`, si `null`.
Rejesha bei ya awali baadaye. Usifanye majaribio kwenye data ya uzalishaji.

B1 App Service, Basic SQL, na Basic ACR husababisha gharama zinazoendelea; uingizaji na uhifadhi wa Log Analytics
vinaweza kuongeza gharama. Kusimamisha programu ya wavuti hakuzuii ada za App Service
za mpango. Angalia [kikokotoo cha bei](https://azure.microsoft.com/pricing/calculator/).

**Njia za mkato za kufundishia:** Mitandao ya umma ya SQL imewezeshwa. `AllowAzureServices`
huruhusu pia trafiki inayotoka Azure kutoka kwenye usajili wa wateja wengine pamoja na
programu hii, huku ikiendelea kuhitaji uidhinishaji wa Entra. `DeveloperBootstrap` inaruhusu anwani yako ya
IP moja iliyotolewa na hudumu ili kuendesha bootstrap tena/kunafanya maendeleo ya ndani yafanye kazi.
Ondoa kanuni hiyo usipoihitaji tena, au ondoa sampuli nzima kwa kutumia azd.
Mazingira ya uzalishaji yanahitaji pia uthibitishaji wa API, mitandao ya/faragha/yenye upeo maalum, rasmi
uhamishaji, ukaguzi wa ufuatiliaji, hifadhi rudufu/majaribio ya urejeshaji, na masasisho ya vitegemezi.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Kagua kidokezo cha kufuta na uondoe rasilimali zilizotengwa kwa sampuli pekee.
Ondoa picha yako mwenyewe ya majaribio ya ndani kwa kutumia `docker image rm database-app:local`.

## Marejeo Rasmi

Utekelezaji ulikaguliwa kwa kuzingatia vyanzo hivi tarehe **2026-12-10**.
Utekelezaji wa wingu, uthibitishaji wa Entra/ruhusa, na uingizaji wa telemetry bado
vinahitaji usajili halisi ili kuthibitishwa; mocks za ndani hazithibitishi.

• [Matoleo thabiti ya Python](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: usanidi wa Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Chanzo cha Microsoft OpenTelemetry Distro](https://github.com/microsoft/opentelemetry-distro-python)
• [Kontena za App Service kwa kutumia azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [Hooks za azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [ODBC Driver 18 kwenye Linux](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [Tokeni za ufikiaji za Entra za ODBC](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER yenye SID na TYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Usanidi wa Entra wa Azure SQL](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Mifano ya kontena](../../../../examples/container-app) · [Ukurasa wa nyumbani wa kozi](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->