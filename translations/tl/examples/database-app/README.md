# Flask at Azure SQL sa App Service

**Antas:** Katamtaman · **Oras:** 30–60 minuto pagkatapos matugunan ang mga paunang kinakailangan

Mag-deploy ng read-only na Flask API gamit ang Azure Developer CLI (`azd`). Gumagamit ang sample na ito ng
mga token ng Microsoft Entra sa halip na mga password ng SQL. Ang managed identity ay isang Azure
identity na itinalaga sa iyong application; ibinibigay ng Azure ang mga kredensyal nito.

Ang **parehong Dockerfile ay tumatakbo nang lokal at sa Linux App Service**. Di tulad ng source/ZIP
na deployment, ini-install nito ang aktuwal na Microsoft SQL ODBC system driver pati na rin ang
mga Python package. Walang mga password, API key, o kredensyal ng admin ng registry na
kinakailangan.

## Ano ang iyong matututunan

Ipo-provision mo ang imprastraktura, i-initialize ang database bilang
administrator ng deployment, at pagkatapos ay patakbuhin ang API bilang hiwalay na read-only na identity.

Matutukoy mo rin ang nawawalang produkto (404) mula sa pagkakabigo ng database (503 sa
endpoint ng kahandaan), at magpapatakbo ng mga lokal na pagsubok nang walang subscription sa Azure.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Mga mapagkukunan: nakalaang resource group, B1 Linux App Service plan, Web App na container,
Basic Azure Container Registry, identity na pinamamahalaan at itinalaga ng user, SQL na Entra-only
server, Basic na SQL database na 2 GB, Application Insights, at Log Analytics.

## Mga Kinakailangan

Para sa deployment, i-install ang mga tool sa ibaba. Dapat nagpapatakbo ang Docker ng mga Linux container.
Ang Python ng host ay nagpapatakbo lamang ng mga deployment hook ng standard library; hindi nito kailangan ng
Flask, pyodbc, o isang lokal na naka-install na ODBC driver.

Gamitin ang **parehong Azure account, tenant, at subscription** para sa `az` at `azd`.
Inaasahan ng default na template ang isang deployment user na tao, hindi isang CI service principal.

• **Azure Developer CLI:** Stable `azd` **1.40.1 o mas bago**, na sumusuporta sa pag-deploy ng mga container sa App Service.
• **Azure CLI:** Mag-sign in gamit ang isang identity na maaaring maging administrator ng SQL Entra.
• **Docker:** Bumuo at magpatakbo ng mga Linux `amd64` container, kabilang ang mga ito sa mga ARM development machine.
• **Python:** Python 3.10+ sa host para sa mga hook; ginagamit ng image ng application ang **3.15.3**, pinakabagong stable na release na na-verify noong 2026-12-10.
• **PowerShell 7:** Kinakailangan para sa mga azd hook sa Windows. Ginagamit ng mga POSIX hook ang `sh` at `python3`.
• **Mga pahintulot sa Azure:** Paggawa ng resource at `Microsoft.Authorization/roleAssignments/write`, halimbawa, Contributor at Role Based Access Control Administrator sa saklaw ng deployment. Itinatakda ng provisioning ang AcrPull na saklaw sa ACR para sa app at AcrPush para sa nagde-deploy.
• **Networking:** Alamin ang pampublikong outbound IPv4 address ng iyong makina. Maaaring baguhin ng VPN o corporate proxy ang address na nakikita ng SQL.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Naka-pin ang mga dependency ng Python sa mga matatag na release na sinuri noong 2026-12-10:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1, at
microsoft-opentelemetry 1.6.0. Ginagamit ng image ang Debian 13 (Trixie), na sinusuportahan ng
Microsoft ODBC Driver 18, at ini-install ang kasalukuyang `msodbcsql18` package mula sa
repositoryo ng Debian 13 ng Microsoft. Tinatanggap sa pagbuo ang EULA ng driver na iyon.
Nakatakda bilang default ang pampublikong PyPI index para sa Docker build; `PYTHON_PACKAGE_INDEX` ay isang
opsyonal na argumento sa pagbuo para sa pinagkakatiwalaang HTTPS package mirror ng isang organisasyon.
Huwag kailanman maglagay ng mga kredensyal ng mirror sa mga argumento sa pagbuo.

## I-deploy at simulan

Ginagamit ng mga sumusunod na command ang PowerShell mula sa root ng repository. Ibigay ang sarili mong
pampublikong IPv4 address nang pribado; huwag mag-paste ng impormasyon ng account o mga token sa
Git, mga isyu, o mga log. `azd` nagse-save ng mga value ng environment sa hindi isinasamang `.azure`
direktoryo.

Ang provisioning ay nagbabago ng mga Azure resource at lumilikha ng mga nakadokumentong pagtatalaga ng tungkulin.
Suriin ang template at mga implikasyon sa gastos bago ito patakbuhin.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Pumili ng sinusuportahang rehiyon kapag na-prompt. `AZURE_PRINCIPAL_ID`, na ibinigay ng azd,
nagiging administrator ng SQL Entra. Naka-disable ang pagpapatotoo gamit ang SQL password.
Nag-iiwan ang provisioning ng nakabinbing reference ng container image; magsisimulang maghatid ang site
ng application lamang pagkatapos `azd deploy` bumuo, mag-push, at pumili ng image nito.

Ang `postprovision` hook:

1. Bumubuo ng lokal na kopya ng image ng application na may natatanging tag.
2. Kumukuha ng access token na limitado sa SQL mula sa session ng Azure CLI, gamit ang
   na-provision na subscription.
3. Ipinapasa ang token na iyon sa isang panandaliang container sa pamamagitan ng **stdin**, hindi bilang mga argumentong ipinapasa sa command,
   environment file, layer ng image, o mga output ng deployment.
4. Lumilikha ng `dbo.products` at naglalagay ng limang row bilang panimulang datos lamang kapag walang laman ang table.
5. Lumilikha ng contained database user para sa managed identity ng app at nagbibigay ng pahintulot na
   **SELECT sa `dbo.products` lamang**. Iniiwasan ng tahasang paggawa batay sa SID ang pangangailangang magkaroon ng
   mga pahintulot na magbasa ng direktoryo para sa identity ng SQL server. Para sa `TYPE = E`
   mga managed identity, ine-encode ng SID na ito ang **client ID**, hindi ang
   object/principal ID. Binabasa ng hook ang `WEB_IDENTITY_CLIENT_ID`; pinipili ng app ang
   parehong identity sa pamamagitan ng `AZURE_CLIENT_ID`. Nananatiling tama ang mga principal ID para sa
   mga assignment ng Azure role, ngunit hindi dapat gamitin para sa SQL SID na ito.
6. Nagsasagawa ng commit nang atomiko, o nagro-roll back kapag nagkaroon ng pagkabigo, pagkatapos ay inaalis ang container at
   image na may natatanging tag. Isinaserialisa ng transactional application lock ang mga bootstrap run.
   Nananatili sa ODBC ang pagmamay-ari ng transaksyon (`autocommit=False` at
   `commit()`/`rollback()`); walang tahasang SQL `BEGIN TRANSACTION` na idinaragdag bukod pa rito.
   Nai-log lamang ang tagumpay kapag nakumpleto na ang commit at pagsasara ng koneksyon.

Hindi kailanman ini-initialize ng app ang schema o nagse-seed ng data sa startup at wala itong pahintulot sa DDL/pagsulat
na mga pahintulot. Ang Gunicorn ay naghahatid lamang ng mga request. Saglit na muling sumusubok ang bootstrap para sa pagiging handa ng SQL
kahandaan. Kapag nabigo ito, tingnan ang iyong pagkakakilanlan sa CLI, administrator ng SQL Entra, at
address ng firewall, pagkatapos ay subukang muli:

```powershell
azd hooks run postprovision
azd deploy
```

Pagtanggal/pagpapalit sa pagkakakilanlan ng application ay hindi tahimik na muling magtatalaga sa isang umiiral na
SQL user: mabibigo ang bootstrap upang masuri muna ng administrator ang user na iyon.
Ang paglipat mula sa mas lumang bersyong nakabatay sa password ng sample na ito ay dapat gumamit ng isang
**bagong azd environment**; pag-convert sa pagpapatotoo at mga user ng umiiral na server
ay isang hiwalay na paglilipat na pang-administratibo.

## I-verify ang na-deploy na API

Pagkatapos ng deployment, tawagin ang mga endpoint sa ibaba. Walang UI sa browser ang API o mga write
route. Katanggap-tanggap ang walang laman na talahanayan; sa database na hindi pa nagagalaw, dapat kang makakita ng limang
produkto.

`/health` sinusuri kung kayang mag-query ng app sa **aktuwal na talahanayan ng mga produkto**, hindi lamang
magbukas ng koneksyon. Kaya natutukoy nito ang nawawalang schema at nawawalang SELECT
pahintulot pati na rin ang mga pagkabigo sa koneksyon.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Inaasahan: home 200; health 200 na may `status: healthy`; limang produkto; Laptop na may presyong
1299.99; ID na wala ay 404. Ang pagkabigo ng database ay nagbabalik ng health 503 at query 500,
na may mga generic na error na hindi naglalantad ng mga detalye ng koneksyon/ng account.

## Lokal na pagpapatunay nang walang Azure

Binubuo ng mga command na ito ang aktuwal na runtime at pinapatakbo ang mga unit test ng standard library.
Ginagaya ng mga test ang mga koneksyon at kredensyal sa SQL, **hindi** ang pagruruta ng Flask o ang tugon
na pagse-serialize. Walang Azure login, serbisyo ng SQL, lihim, o destinasyon ng telemetry na
kailangan.

Ang HTTP fixture sa ibaba ay tahasang **ginawang mock na SQL**: sinusuri nito ang Gunicorn at ang
kontrata ng HTTP, hindi ang pagpapatotoo ng Azure SQL o syntax ng SQL. Hindi kasama ang mga test file
sa image ng application.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

Para sa isang live na lokal na HTTP smoke check, pumili ng natatanging pangalan ng container at hindi pa nagagamit na port:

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

Maghintay sandali para makapagsimula ang Gunicorn bago magpadala ng mga request. Para tingnan kung may mga failure,
patakbuhin nang normal ang image **nang walang mga setting ng SQL**: `/` ay nananatiling 200 at `/health`
nagbabalik ng 503. Sadyang walang runtime switch na nagpapagana ng pekeng database.

I-compile ang imprastraktura nang hindi nagpo-provision:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Lokal na pag-develop gamit ang tunay na SQL

Gumamit ng naka-install na Python 3.15 at Microsoft ODBC Driver 18 para sa native na development.
Ginagamit ng app ang iyong Azure CLI identity kapag `AZURE_CLIENT_ID` ay hindi nakatakda. Itinatakda ng Azure ang
variable na iyon sa nakatalagang managed identity sa naka-deploy na container.

Mag-sign in bilang naka-provision na SQL Entra administrator, o ipagawa sa isang administrator na
gumawa ng hiwalay na user para sa developer na may naaangkop na mga pahintulot sa database. Tiyaking
tumutugma ang panuntunan ng firewall para sa developer sa iyong kasalukuyang papalabas na address.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` ay isang sanggunian, **hindi awtomatikong nilo-load**. Bumubuo ang app ng isang
naka-encrypt na string ng koneksyon mula sa magkakahiwalay na setting ng hostname/setting ng database at nagbibigay
ng bagong Entra access token para sa bawat koneksyon. Naka-disable ang ODBC pooling kaya
hindi nagagamit muli nang hindi inaasahan ang mga saradong koneksyong napatunayan gamit ang token.

## Pagsubaybay at pag-troubleshoot

Ginagamit ng application ang **Microsoft OpenTelemetry Distro**, na inirerekomenda na ngayon ng
Microsoft Learn para sa bagong instrumentation ng Python at mga migration mula sa OpenCensus.
Nagsisimula ito bago ang Flask at pinipili lamang ang pinangalanang `database_app` logger.
Ang mga setting ng Application Insights ay ibinibigay sa pamamagitan ng imprastraktura, hindi
kino-commit ang mga connection string o inililimbag bilang mga output ng deployment.

Awtomatikong telemetry ng mga kahilingan ng Flask at mga pinangalanang log ng application ay pinapagana kapag
`APPLICATIONINSIGHTS_CONNECTION_STRING` ay naroroon. Ang ginagawa nito ay **hindi** i-configure ang
pag-audit ng SQL, mga span ng dependency ng SQL, mga alerto, o pribadong networking. Hindi pinapagana ng mga lokal na pagsubok ang telemetry.
Huwag mag-initialize ng parehong Microsoft at Azure Monitor
distros sa iisang proseso, o paganahin ang dobleng auto-instrumentation ng App Service.

Pagkatapos magsagawa ng mga request, tingnan ang Application Insights Logs at isaalang-alang ang pagkaantala sa ingestion:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Nabigo ang pag-deploy ng image:** Suriin ang bersyon ng azd, Docker, output ng ACR endpoint, at pagpapalaganap ng pagtatalaga ng tungkulin sa registry. Subukang muli `azd deploy` pagkatapos ng pagpapalaganap; huwag paganahin ang mga password ng admin ng registry.
• **Mga error sa ODBC:** Ini-install ng image ang Driver 18 at `libgssapi-krb5-2`. Kailangan din ng native development ang parehong sinusuportahang driver; hindi sapat ang pag-install ng pyodbc lamang.
• **Nabigo ang bootstrap:** Tiyaking tumutugma ang pagkakakilanlan at subscription ng CLI sa azd, at suriin ang `SQL_CLIENT_IP`, pagkatapos ay patakbuhin muli ang hook. Sadyang pinipigil ng hook ang hilaw na kredensyal/mga exception ng driver.
  Ang mga failure ay nag-uulat lamang ng SQLSTATE at mga numerikong SQL error code, hindi kailanman ng
  mensahe ng driver. Ang SQLSTATE `42000` na may SQL code `40615` ay nagpapahiwatig ng pagtanggi ng SQL firewall.
  Maaaring mag-ulat ang isang HTTPS echo-IP service na ina-access sa pamamagitan ng proxy ng ibang pampublikong
  IP kaysa sa palabas na address na ginagamit ng SQL/TDS connection. Tiyaking pribado mong alamin ang aktuwal na
  egress address ng SQL client at payagan lamang ang eksaktong IPv4 address na iyon;
  huwag kailanman palawakin ang firewall para saklawin ang lahat ng address ng client para sa pag-troubleshoot.
• **Health 503:** Suriin ang schema, SID ng contained user, grant na SELECT, at SQL firewall. Huwag kailanman i-disable ang pag-verify ng TLS para lampasan ang error sa koneksyon.
  Mga log ng runtime ay naglalaman lamang ng SQLSTATE at mga numerikong SQL code. Para sa mga pagkabigo sa pag-login,
  tiyaking naka-encode sa SQL SID ang **client ID ng napiling managed identity**.
  Sadyang tinatanggihan ng bootstrap ang umiiral na user na may ibang SID; dapat
  suriin at muling likhain ng isang administrator ang sample user na iyon sa halip na tahimik na
  baguhin ang pagmamapa nito.
• **Mga pagbabago sa schema:** I-update ang mga pang-administratibong bootstrap/migration at patakbuhin muli ang hook. `azd deploy` kapag nag-iisa ay sadyang hindi makapagbabago ng schema.

## Mga Ehersisyo, Gastos, at Paglilinis

Subukan ang isang nawawalang product ID, pagkatapos ay itakda sa zero ang presyo ng isang produkto sa pamamagitan ng SQL Query
Editor bilang administrator. `/products/1` dapat magbalik ng `0.0`, hindi `null`.
Ibalik sa orihinal na presyo pagkatapos. Huwag magsanay gamit ang data sa production.

May patuloy na singil ang B1 App Service, Basic SQL, at Basic ACR; maaaring magdagdag ng gastos ang Log Analytics
sa pag-ingest at pag-iimbak. Hindi tumitigil ang mga singil sa App Service kapag itinigil ang web app
plan. Sumangguni sa [calculator ng pagpepresyo](https://azure.microsoft.com/pricing/calculator/).

**Mga panturong shortcut:** Naka-enable ang pampublikong networking ng SQL. `AllowAzureServices`
nagpapahintulot ng trapikong nagmumula sa Azure mula sa mga subscription ng ibang customer, gayundin sa
app na ito, na saklaw pa rin ng pahintulot ng Entra. `DeveloperBootstrap` nagpapahintulot sa iyong
isang ibinigay na IP at nananatili ito upang gumana ang lokal na development kapag muling pinatakbo ang bootstrap/sa lokal na development.
Alisin ang panuntunang iyon kapag hindi na ito kailangan, o alisin ang buong sample gamit ang azd.
Kailangan din ng production ang pagpapatunay sa API at pribadong/networking na may limitadong saklaw, pormal na
mga migration, pagsusuri sa observability, pagsubok sa backup/at recovery, at mga update sa mga dependency.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Suriin ang prompt sa pagtanggal at alisin lamang ang mga resource na nakalaan para sa sample.
Alisin ang sarili mong lokal na test image gamit ang `docker image rm database-app:local`.

## Mga Opisyal na Sanggunian

Sinuri ang implementasyon batay sa mga source na ito noong **2026-12-10**.
Deployment sa cloud, pagpapatotoo gamit ang Entra/mga pahintulot, at pag-ingest ng telemetry ay nangangailangan pa rin ng
aktuwal na subscription para ma-verify; hindi ito napapatunayan ng mga lokal na mock.

• [Mga stable na release ng Python](https://www.python.org/downloads/)
• [Pag-setup ng Microsoft OpenTelemetry para sa Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Source ng Microsoft OpenTelemetry Distro](https://github.com/microsoft/opentelemetry-distro-python)
• [Mga container ng App Service gamit ang azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [Mga hook ng azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [ODBC Driver 18 sa Linux](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [Mga access token ng ODBC Entra](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER na may SID at TYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Configuration ng Azure SQL Entra](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Mga Halimbawa ng Container](../../../../examples/container-app) · [Pangunahing Pahina ng Kurso](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->