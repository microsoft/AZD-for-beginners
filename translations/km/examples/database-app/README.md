# Flask និង Azure SQL លើ App Service

**កម្រិត:** មធ្យម · **រយៈពេល:** ៣០–៦០ នាទី បន្ទាប់ពីបំពេញតម្រូវការជាមុន

ដាក់ពង្រាយ Flask API ដែលអាចអានបានតែប៉ុណ្ណោះ ជាមួយ Azure Developer CLI (`azd`). គំរូនេះប្រើ
សញ្ញាសម្ងាត់ Microsoft Entra ជំនួសឱ្យពាក្យសម្ងាត់ SQL។ អត្តសញ្ញាណដែលគ្រប់គ្រងគឺជាអត្តសញ្ញាណ Azure
ដែលបានចាត់តាំងឱ្យកម្មវិធីរបស់អ្នក; Azure ផ្គត់ផ្គង់ព័ត៌មានសម្ងាត់របស់វា។

នេះ **Dockerfile ដូចគ្នាដំណើរការទាំងក្នុងមូលដ្ឋាន និងក្នុង Linux App Service**. មិនដូចកូដប្រភព/ZIP
ការដាក់ពង្រាយនេះដំឡើងកម្មវិធីបញ្ជាប្រព័ន្ធ Microsoft SQL ODBC ពិតប្រាកដ ព្រមទាំង
កញ្ចប់ Python។ មិនត្រូវការពាក្យសម្ងាត់ សោ API ឬព័ត៌មានសម្ងាត់អ្នកគ្រប់គ្រង registry
ទេ។

## អ្វីដែលអ្នកនឹងរៀន

អ្នកនឹងរៀបចំហេដ្ឋារចនាសម្ព័ន្ធ ហើយចាប់ផ្តើមដំណើរការមូលដ្ឋានទិន្នន័យក្នុងនាមជាអ្នកគ្រប់គ្រងការដាក់ឱ្យ
ប្រើប្រាស់ ហើយបន្ទាប់មកដំណើរការ API ជាអត្តសញ្ញាណដាច់ដោយឡែកដែលមានសិទ្ធិតែអាន។

អ្នកក៏នឹងចេះបែងចែកករណីផលិតផលដែលមិនមាន (404) ពីការដាច់សេវាមូលដ្ឋានទិន្នន័យ (503 នៅ
ចំណុចបញ្ចប់សម្រាប់ពិនិត្យភាពរួចរាល់), ហើយដំណើរការតេស្តនៅក្នុងមូលដ្ឋាន ដោយមិនចាំបាច់មានការជាវ Azure។

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

ធនធាន៖ ក្រុមធនធានដែលបែងចែកជាក់លាក់, ផែនការ App Service សម្រាប់ Linux កម្រិត B1, Web App ដែលប្រើកុងតឺន័រ,
Azure Container Registry កម្រិត Basic, អត្តសញ្ញាណដែលបានគ្រប់គ្រងដែលកំណត់ដោយអ្នកប្រើ, SQL ដែលប្រើតែ Entra
ម៉ាស៊ីនមេ, មូលដ្ឋានទិន្នន័យ SQL កម្រិត Basic ទំហំ 2 GB, Application Insights និង Log Analytics។

## លក្ខខណ្ឌចាំបាច់

សម្រាប់ការដាក់ឱ្យប្រើប្រាស់ សូមដំឡើងឧបករណ៍ខាងក្រោម។ Docker ត្រូវតែដំណើរការជា Linux containers។
Python របស់ម៉ាស៊ីន host ប្រើតែ deployment hooks ក្នុង standard library ប៉ុណ្ណោះ; វាមិនចាំបាច់មាន
Flask, pyodbc ឬ ODBC driver ដែលបានដំឡើងនៅលើម៉ាស៊ីនមូលដ្ឋានទេ។

ប្រើ **គណនី Azure, tenant និង subscription ដូចគ្នា** សម្រាប់ `az` និង `azd`.
គំរូលំនាំដើមរំពឹងថា អ្នកដាក់ពង្រាយជាមនុស្ស មិនមែនជា CI service principal ទេ។

• **Azure Developer CLI:** កំណែស្ថិរភាព `azd` **1.40.1 ឬថ្មីជាងនេះ**, ដែលគាំទ្រការដាក់ឱ្យប្រើប្រាស់កុងតឺន័រ App Service។
• **Azure CLI:** ចូលដោយប្រើអត្តសញ្ញាណដែលអាចក្លាយជាអ្នកគ្រប់គ្រង SQL Entra។
• **Docker:** បង្កើត និងដំណើរការ Linux `amd64` កុងតឺន័រ រួមទាំងនៅលើម៉ាស៊ីនអភិវឌ្ឍន៍ ARM។
• **Python:** ត្រូវមាន Python 3.10+ នៅលើម៉ាស៊ីនសម្រាប់ hooks; រូបភាពកម្មវិធីប្រើប្រាស់ **3.15.3**, កំណែស្ថិរភាពចុងក្រោយបំផុត ដែលបានផ្ទៀងផ្ទាត់នៅថ្ងៃទី 2026-12-10។
• **PowerShell 7:** ត្រូវការសម្រាប់ hooks របស់ azd នៅលើ Windows។ hooks របស់ POSIX ប្រើ `sh` និង `python3`.
• **សិទ្ធិ Azure:** ការបង្កើតធនធាន បូកនឹង `Microsoft.Authorization/roleAssignments/write`, ឧទាហរណ៍ Contributor និង Role Based Access Control Administrator នៅក្នុងវិសាលភាពនៃការដាក់ឱ្យប្រើប្រាស់។ ការផ្តល់ធនធានកំណត់ AcrPull ដែលមានវិសាលភាពត្រឹម ACR ឱ្យកម្មវិធី និង AcrPush ឱ្យអ្នកដាក់ឱ្យប្រើប្រាស់។
• **បណ្តាញ:** ត្រូវដឹងពីអាសយដ្ឋាន IPv4 សាធារណៈសម្រាប់ចេញទៅក្រៅរបស់ម៉ាស៊ីនអ្នក។ VPN ឬប្រូកស៊ីរបស់ក្រុមហ៊ុនអាចធ្វើឱ្យអាសយដ្ឋានដែល SQL មើលឃើញផ្លាស់ប្តូរ។

```powershell
azd version
az version
docker version
azd auth login
az login
```

កញ្ចប់ដែល Python ពឹងផ្អែកលើត្រូវបានកំណត់ទៅកំណែស្ថិរភាពដែលបានពិនិត្យនៅថ្ងៃទី 2026-12-10៖
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 និង
microsoft-opentelemetry 1.6.0។ រូបភាពនេះប្រើ Debian 13 (Trixie), ដែលគាំទ្រដោយ
Microsoft ODBC Driver 18 ហើយដំឡើងកញ្ចប់បច្ចុប្បន្ន `msodbcsql18` កញ្ចប់ពី
ឃ្លាំង Debian 13 របស់ Microsoft។ ការបង្កើតទទួលយក EULA របស់កម្មវិធីបញ្ជានោះ។
តាមលំនាំដើម ការបង្កើត Docker ប្រើសន្ទស្សន៍ PyPI សាធារណៈ; `PYTHON_PACKAGE_INDEX` គឺជា
អាគុយម៉ង់បង្កើតស្រេចចិត្តសម្រាប់កញ្ចក់កញ្ចប់ HTTPS ដែលអង្គការជឿទុកចិត្ត។
កុំដាក់ព័ត៌មានសម្គាល់ការចូលប្រើរបស់កញ្ចក់ក្នុងអាគុយម៉ង់បង្កើតជាដាច់ខាត។

## ដាក់ពង្រាយ និងចាប់ផ្តើមដំណើរការ

ពាក្យបញ្ជាខាងក្រោមប្រើ PowerShell ពីថតឫសនៃឃ្លាំងកូដ។ សូមផ្តល់
អាសយដ្ឋាន IPv4 សាធារណៈផ្ទាល់ខ្លួនរបស់អ្នកដោយសម្ងាត់; កុំបិទភ្ជាប់ព័ត៌មានគណនី ឬថូខិនទៅក្នុង
Git, issues ឬកំណត់ហេតុ។ `azd` រក្សាទុកតម្លៃអថេរបរិស្ថាននៅក្រោមថតដែលមិនត្រូវបានតាមដាន `.azure`
ថត។

ការរៀបចំធនធាននឹងផ្លាស់ប្តូរធនធាន Azure និងបង្កើតការកំណត់តួនាទីដែលបានចងក្រងជាឯកសារ។
ពិនិត្យមើលគំរូ និងផលប៉ះពាល់លើការចំណាយ មុនពេលដំណើរការវា។

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

ជ្រើសរើសតំបន់ដែលគាំទ្រ នៅពេលមានការស្នើសុំ។ `AZURE_PRINCIPAL_ID`, ដែលផ្តល់ដោយ azd,
ក្លាយជាអ្នកគ្រប់គ្រង SQL Entra។ ការផ្ទៀងផ្ទាត់ភាពត្រឹមត្រូវដោយពាក្យសម្ងាត់ SQL ត្រូវបានបិទ។
ការផ្តល់ធនធានទុកឱ្យមានការយោងទៅកាន់រូបភាពកុងតឺន័រដែលមិនទាន់បានកំណត់។ គេហទំព័រចាប់ផ្តើមផ្តល់សេវា
កម្មវិធីនេះបានតែបន្ទាប់ពី `azd deploy` បង្កើត បញ្ជូនទៅឃ្លាំង និងជ្រើសរើសរូបភាពរបស់វា។

នេះ `postprovision` hook:

1. បង្កើតច្បាប់ចម្លងក្នុងមូលដ្ឋាននៃរូបភាពកម្មវិធី ដែលមានស្លាកតែមួយគត់។
2. ទទួលបាន access token ដែលមានវិសាលភាព SQL ពីសម័យ Azure CLI របស់អ្នក ដោយប្រើ
   subscription ដែលបានរៀបចំ។
3. បញ្ជូន token នោះទៅកាន់ container ដែលមានអាយុកាលខ្លី តាមរយៈ **stdin**, មិនមែនជាអាគុយម៉ង់ពាក្យបញ្ជាទេ,
   ឯកសារបរិស្ថាន ស្រទាប់រូបភាព ឬលទ្ធផលនៃការដាក់ពង្រាយទេ។
4. បង្កើត `dbo.products` ហើយបញ្ចូលទិន្នន័យចំនួនប្រាំជួរ តែនៅពេលតារាងទទេប៉ុណ្ណោះ។
5. បង្កើតអ្នកប្រើប្រាស់មូលដ្ឋានទិន្នន័យដែលមានកំណត់សម្រាប់ managed identity របស់កម្មវិធី ហើយផ្តល់សិទ្ធិ
   **SELECT លើ `dbo.products` តែប៉ុណ្ណោះ**. ការបង្កើតដោយផ្អែកលើ SID យ៉ាងច្បាស់លាស់ ជៀសវាងតម្រូវឱ្យមាន
   សិទ្ធិអានថតសម្រាប់អត្តសញ្ញាណម៉ាស៊ីនមេ SQL។ សម្រាប់ `TYPE = E`
   managed identities ទាំងនេះ SID នេះអ៊ិនកូដ **client ID**, មិនមែនជា
   object/principal ID របស់វាទេ។ hook អាន `WEB_IDENTITY_CLIENT_ID`; កម្មវិធីជ្រើសរើស
   អត្តសញ្ញាណដដែលតាមរយៈ `AZURE_CLIENT_ID`.
   Principal ID នៅតែត្រឹមត្រូវសម្រាប់ការកំណត់តួនាទី Azure ប៉ុន្តែមិនត្រូវប្រើសម្រាប់ SQL SID នេះទេ។
6. ធ្វើ commit ជាលក្ខណៈអាតូមិក ឬត្រឡប់ប្រតិបត្តិការវិញនៅពេលបរាជ័យ បន្ទាប់មកលុប container និង
   រូបភាពដែលមានស្លាកតែមួយគត់។ សោកម្មវិធីប្រតិបត្តិការធានាឱ្យការដំណើរការ bootstrap មិនប្រព្រឹត្តក្នុងពេលតែមួយ។
   ការគ្រប់គ្រងប្រតិបត្តិការនៅជាមួយ ODBC (`autocommit=False` និង
   `commit()`/`rollback()`); មិនមាន SQL `BEGIN TRANSACTION` បន្ថែមពីលើនេះទេ។
   កត់ត្រាភាពជោគជ័យតែក្រោយពេល commit និងបិទការតភ្ជាប់រួចរាល់ប៉ុណ្ណោះ។

កម្មវិធីមិនដែលចាប់ផ្តើមកំណត់ schema ឬបញ្ចូលទិន្នន័យដំបូងនៅពេលចាប់ផ្តើមទេ ហើយក៏គ្មានសិទ្ធិ DDL/សម្រាប់សរសេរ
ទេ។ Gunicorn គ្រាន់តែបម្រើសំណើប៉ុណ្ណោះ។ Bootstrap ព្យាយាមឡើងវិញក្នុងរយៈពេលខ្លី ដើម្បីពិនិត្យ SQL
ថាត្រៀមរួចរាល់ឬអត់។ ប្រសិនបើបរាជ័យ សូមពិនិត្យអត្តសញ្ញាណ CLI របស់អ្នក អ្នកគ្រប់គ្រង SQL Entra និង
អាសយដ្ឋានជញ្ជាំងភ្លើង រួចព្យាយាមម្តងទៀត៖

```powershell
azd hooks run postprovision
azd deploy
```

ការលុប/ការជំនួសអត្តសញ្ញាណកម្មវិធីមិនកែភ្ជាប់អ្នកប្រើ
SQL ដែលមានស្រាប់ដោយស្ងាត់ៗទេ៖ ការចាប់ផ្ដើមដំបូងនឹងបរាជ័យ ដើម្បីឱ្យអ្នកគ្រប់គ្រងអាចពិនិត្យអ្នកប្រើនោះជាមុន។
ការធ្វើចំណាកស្រុកពីកំណែចាស់ជាងនេះនៃគំរូដែលប្រើពាក្យសម្ងាត់ គួរប្រើ
**បរិស្ថាន azd ថ្មី**; ការបម្លែងការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ និងអ្នកប្រើប្រាស់របស់ម៉ាស៊ីនមេដែលមានស្រាប់
គឺជាការធ្វើចំណាកស្រុកផ្នែករដ្ឋបាលដាច់ដោយឡែក។

## ផ្ទៀងផ្ទាត់ API ដែលបានដាក់ឱ្យដំណើរការ

បន្ទាប់ពីដាក់ឱ្យដំណើរការ សូមហៅ endpoint ខាងក្រោម។ API មិនមាន UI ក្នុងកម្មវិធីរុករក ឬសមត្ថភាពសរសេរ
តាមផ្លូវទេ។ តារាងទទេគឺត្រឹមត្រូវ; នៅលើមូលដ្ឋានទិន្នន័យដែលមិនទាន់បានកែប្រែ អ្នកគួរតែឃើញផលិតផលចំនួនប្រាំ
។

`/health` ពិនិត្យថាកម្មវិធីអាចសួរទិន្នន័យពី **តារាងផលិតផលពិតប្រាកដ**, មិនមែនត្រឹមតែ
បើកការតភ្ជាប់ប៉ុណ្ណោះទេ។ ដូច្នេះ វារកឃើញស្គីម៉ាដែលខ្វះ និងការអនុញ្ញាត SELECT ដែលខ្វះ
ក៏ដូចជាការបរាជ័យក្នុងការតភ្ជាប់ផងដែរ។

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

លទ្ធផលរំពឹងទុក៖ home 200; health 200 ជាមួយ `status: healthy`; ផលិតផលចំនួនប្រាំ; Laptop មានតម្លៃ
1299.99; ID ដែលមិនមាន 404។ ការបរាជ័យរបស់មូលដ្ឋានទិន្នន័យនឹងត្រឡប់ health 503 និង query 500,
ដោយមានកំហុសទូទៅដែលមិនបង្ហាញព័ត៌មានលម្អិតអំពីការតភ្ជាប់/គណនី។

## ការផ្ទៀងផ្ទាត់ក្នុងមូលដ្ឋានដោយមិនប្រើ Azure

ពាក្យបញ្ជាទាំងនេះបង្កើត runtime ពិតប្រាកដ និងដំណើរការតេស្តឯកតារបស់បណ្ណាល័យស្តង់ដារ។
តេស្តទាំងនេះធ្វើត្រាប់តាមការតភ្ជាប់ SQL និងព័ត៌មានសម្ងាត់, **មិនមែន** ការកំណត់ផ្លូវ Flask ឬការឆ្លើយតប
ការធ្វើសៀរៀលទេ។ មិនចាំបាច់មានការចូល Azure សេវា SQL សម្ងាត់ ឬគោលដៅ telemetry
ទេ។

HTTP fixture ខាងក្រោមត្រូវបានកំណត់ឱ្យប្រើ **SQL ក្លែងធ្វើ**: វាផ្ទៀងផ្ទាត់ Gunicorn និង
កិច្ចសន្យា HTTP មិនមែនការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ Azure SQL ឬវាក្យសម្ព័ន្ធ SQL ទេ។ ឯកសារសាកល្បងត្រូវបានដកចេញ
ពីរូបភាពកម្មវិធី។

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

សម្រាប់ការត្រួតពិនិត្យ smoke test HTTP នៅ local ដែលកំពុងដំណើរការផ្ទាល់ សូមជ្រើសរើសឈ្មោះ container តែមួយគត់ និង port ដែលមិនទាន់បានប្រើ៖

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

សូមរង់ចាំបន្តិចឱ្យ Gunicorn ចាប់ផ្តើម មុនពេលផ្ញើសំណើ។ ដើម្បីពិនិត្យមើលការបរាជ័យ,
ដំណើរការ image តាមធម្មតា **ដោយគ្មានការកំណត់ SQL**: `/` នៅតែជា 200 ហើយ `/health`
ត្រឡប់ 503។ ដោយចេតនា មិនមានជម្រើសប្តូរពេលដំណើរការដែលបើកមូលដ្ឋានទិន្នន័យក្លែងក្លាយទេ។

ចងក្រងហេដ្ឋារចនាសម្ព័ន្ធដោយមិនផ្គត់ផ្គង់ធនធាន៖

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## ការអភិវឌ្ឍន៍នៅក្នុងមូលដ្ឋានដោយប្រើ SQL ពិតប្រាកដ

ប្រើ Python 3.15 និង Microsoft ODBC Driver 18 ដែលបានដំឡើង សម្រាប់ការអភិវឌ្ឍដើម។
កម្មវិធីប្រើអត្តសញ្ញាណ Azure CLI របស់អ្នក នៅពេល `AZURE_CLIENT_ID` មិនត្រូវបានកំណត់។ Azure កំណត់
អថេរនោះឱ្យមានតម្លៃជាអត្តសញ្ញាណដែលបានគ្រប់គ្រងដែលបានកំណត់ក្នុង container ដែលបានដាក់ឱ្យប្រើប្រាស់។

ចូលដោយប្រើគណនីអ្នកគ្រប់គ្រង SQL Entra ដែលបានផ្តល់ឱ្យ ឬសុំឱ្យអ្នកគ្រប់គ្រង
បង្កើតអ្នកប្រើប្រាស់អ្នកអភិវឌ្ឍន៍ដាច់ដោយឡែកម្នាក់ដែលមានសិទ្ធិលើមូលដ្ឋានទិន្នន័យសមស្រប។ ត្រូវប្រាកដថា
ច្បាប់ជញ្ជាំងភ្លើងសម្រាប់អ្នកអភិវឌ្ឍន៍ត្រូវគ្នានឹងអាសយដ្ឋានចេញបច្ចុប្បន្នរបស់អ្នក។

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` គឺជាការយោង **មិនត្រូវបានផ្ទុកដោយស្វ័យប្រវត្តិ**. កម្មវិធីបង្កើត
ខ្សែអក្សរតភ្ជាប់ដែលបានអ៊ិនគ្រីបពីឈ្មោះម៉ាស៊ីនដាច់ដោយឡែក/ការកំណត់មូលដ្ឋានទិន្នន័យ និងផ្គត់ផ្គង់
ថូខិនចូលប្រើ Entra ថ្មីមួយសម្រាប់ការតភ្ជាប់នីមួយៗ។ ការដាក់ជាក្រុម ODBC ត្រូវបានបិទ ដូច្នេះ
ការតភ្ជាប់ដែលបានផ្ទៀងផ្ទាត់ដោយថូខិន និងបិទរួច មិនត្រូវបានប្រើឡើងវិញដោយមិនបានរំពឹងទុកទេ។

## ការត្រួតពិនិត្យ និងរបាយការណ៍បញ្ហា

កម្មវិធីនេះប្រើប្រាស់ **Microsoft OpenTelemetry Distro**, ដែលឥឡូវនេះត្រូវបានណែនាំដោយ
Microsoft Learn សម្រាប់ការបន្ថែម instrumentation ថ្មីក្នុង Python និងការផ្លាស់ប្តូរពី OpenCensus។
វាចាប់ផ្ដើមដំណើរការមុន Flask ហើយជ្រើសរើសតែ `database_app` logger។
ការកំណត់ Application Insights ត្រូវបានផ្ដល់តាមរយៈហេដ្ឋារចនាសម្ព័ន្ធ ដោយមិនដាក់បញ្ចូល
ខ្សែតភ្ជាប់ក្នុងឃ្លាំងកូដ ឬបោះពុម្ពលទ្ធផលនៃការដាក់ពង្រាយ។

ការតេឡេមេត្រីសំណើ Flask ដោយស្វ័យប្រវត្តិ និងកំណត់ហេតុកម្មវិធីដែលមានឈ្មោះ ត្រូវបានបើកនៅពេល
`APPLICATIONINSIGHTS_CONNECTION_STRING` មានវត្តមាន។ វា **មិន** កំណត់រចនាសម្ព័ន្ធ
ការធ្វើសវនកម្ម SQL, SQL dependency spans, ការជូនដំណឹង ឬបណ្តាញឯកជនទេ។ ការធ្វើតេស្តក្នុងមូលដ្ឋាន
ទុកឱ្យ telemetry បិទ។ កុំចាប់ផ្តើម distros របស់ Microsoft និង Azure Monitor ទាំងពីរ
ក្នុងដំណើរការតែមួយ ឬបើក auto-instrumentation ស្ទួនសម្រាប់ App Service។

បន្ទាប់ពីធ្វើសំណើ សូមពិនិត្យ Application Insights Logs ដោយទុកពេលឱ្យទិន្នន័យចូលក្នុងប្រព័ន្ធ៖

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **ការដាក់ពង្រាយរូបភាពបរាជ័យ:** ពិនិត្យកំណែ azd, Docker, លទ្ធផល endpoint របស់ ACR និងការផ្សព្វផ្សាយការកំណត់តួនាទីនៅក្នុង registry។ ព្យាយាមម្តងទៀត `azd deploy` បន្ទាប់ពីការផ្សព្វផ្សាយរួច; កុំបើកពាក្យសម្ងាត់ admin របស់ registry។
• **កំហុស ODBC:** រូបភាពដំឡើង Driver 18 និង `libgssapi-krb5-2`។ ការអភិវឌ្ឍន៍ native ត្រូវការកម្មវិធីបញ្ជាដែលគាំទ្រដូចគ្នា; ការដំឡើង pyodbc តែមួយមុខមិនគ្រប់គ្រាន់ទេ។
• **Bootstrap បរាជ័យ:** បញ្ជាក់ថាអត្តសញ្ញាណ CLI និង subscription ត្រូវគ្នានឹង azd ហើយពិនិត្យ `SQL_CLIENT_IP`បន្ទាប់មកដំណើរការ hook ម្តងទៀត។ Hook នេះបង្ក្រាបដោយចេតនានូវកំហុសព័ត៌មានសម្ងាត់ឆៅរបស់/កម្មវិធីបញ្ជា។
  កំហុសបង្ហាញតែ SQLSTATE និងលេខកូដកំហុស SQL ជាលេខប៉ុណ្ណោះ មិនបង្ហាញ
  សាររបស់កម្មវិធីបញ្ជាទេ។ SQLSTATE `42000` ដែលមានកូដ SQL `40615` បង្ហាញថាមានការបដិសេធពី SQL firewall។
  សេវា HTTPS echo-IP ដែលចូលប្រើតាមរយៈ proxy អាចរាយការណ៍អាសយដ្ឋាន IP សាធារណៈខុសពី
  អាសយដ្ឋានចេញដែលការតភ្ជាប់/TDS របស់ SQL ប្រើ។ សូមផ្ទៀងផ្ទាត់
  អាសយដ្ឋានចេញរបស់ SQL client ជាលក្ខណៈឯកជន ហើយអនុញ្ញាតតែអាសយដ្ឋាន IPv4 នោះប៉ុណ្ណោះ;
  កុំពង្រីក firewall ដើម្បីអនុញ្ញាតអាសយដ្ឋាន client ទាំងអស់សម្រាប់ការដោះស្រាយបញ្ហាឡើយ។
• **សុខភាព 503:** ពិនិត្យ schema, SID របស់អ្នកប្រើប្រាស់ដែលផ្ទុកក្នុងមូលដ្ឋានទិន្នន័យ, សិទ្ធិ SELECT និង SQL firewall។ កុំបិទការផ្ទៀងផ្ទាត់ TLS ដើម្បីជៀសវាងកំហុសការតភ្ជាប់ឡើយ។
  កំណត់ហេតុពេលដំណើរការមានតែ SQLSTATE និងកូដ SQL ជាលេខប៉ុណ្ណោះ។ ចំពោះការបរាជ័យក្នុងការចូល
  សូមផ្ទៀងផ្ទាត់ថា SQL SID អ៊ិនកូដ **client ID**.
  របស់ managed identity ដែលបានជ្រើសរើស។ Bootstrap បដិសេធដោយចេតនាចំពោះអ្នកប្រើប្រាស់ដែលមាន SID ខុសគ្នា;
  អ្នកគ្រប់គ្រងត្រូវពិនិត្យ និងបង្កើតអ្នកប្រើប្រាស់គំរូនោះឡើងវិញ ជាជាង
  ផ្គូផ្គងវាឡើងវិញដោយស្ងាត់ៗ។
• **ការផ្លាស់ប្តូរ Schema:** ធ្វើបច្ចុប្បន្នភាពការចាប់ផ្ដើមរដ្ឋបាល/នៃ migrations ហើយដំណើរការ hook ម្តងទៀត។ `azd deploy` តែមួយមុខមិនអាចផ្លាស់ប្តូរ schema បានដោយចេតនាទេ។

## លំហាត់ ការចំណាយ និងការសម្អាត

សាកល្បងប្រើលេខសម្គាល់ផលិតផលដែលមិនមាន បន្ទាប់មកកំណត់តម្លៃផលិតផលមួយទៅសូន្យតាមរយៈ SQL Query
អ្នកកែសម្រួលក្នុងនាមជាអ្នកគ្រប់គ្រង។ `/products/1` គួរតែត្រឡប់មកវិញ `0.0`, មិនមែន `null`.
បន្ទាប់មក ស្ដារតម្លៃដើមវិញ។ កុំសាកល្បងលើទិន្នន័យប្រព័ន្ធដែលកំពុងដំណើរការផ្ទាល់។

B1 App Service, Basic SQL និង Basic ACR មានការគិតថ្លៃជាបន្តបន្ទាប់; Log Analytics
ការបញ្ចូលទិន្នន័យ និងការផ្ទុកអាចបន្ថែមការចំណាយ។ ការបញ្ឈប់ web app មិនបញ្ឈប់ការគិតថ្លៃរបស់ App Service
គម្រោងទេ។ សូមពិនិត្យមើល [កម្មវិធីគណនាតម្លៃ](https://azure.microsoft.com/pricing/calculator/).

**គន្លឹះខ្លីៗសម្រាប់ការបង្រៀន:** បណ្តាញសាធារណៈសម្រាប់ SQL ត្រូវបានបើក។ `AllowAzureServices`
អនុញ្ញាតចរាចរណ៍ដែលមានប្រភពពី Azure ពីការជាវរបស់អតិថិជនផ្សេងទៀត ព្រមទាំង
កម្មវិធីនេះ ដោយនៅតែតម្រូវឱ្យមានការអនុញ្ញាតពី Entra។ `DeveloperBootstrap` អនុញ្ញាតឱ្យអ្នកប្រើ
IP មួយដែលបានផ្តល់ ហើយរក្សាទុក ដូច្នេះការដំណើរការ bootstrap ម្តងទៀត/ការអភិវឌ្ឍក្នុងមូលដ្ឋានដំណើរការ។
លុបច្បាប់នេះចេញនៅពេលលែងត្រូវការវា ឬលុបគំរូទាំងមូលដោយប្រើ azd។
បរិស្ថានផលិតកម្មក៏ត្រូវការការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ API និងបណ្តាញឯកជន/ដែលកំណត់វិសាលភាព និងការធ្វើ migration ជាផ្លូវការ
ការពិនិត្យ observability និងការបម្រុងទុក/ការសាកល្បងស្ដារឡើងវិញ និងការធ្វើបច្ចុប្បន្នភាពភាពអាស្រ័យ។

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

ពិនិត្យប្រអប់បញ្ជាក់ការលុប ហើយលុបតែធនធានដែលឧទ្ទិសសម្រាប់គំរូប៉ុណ្ណោះ។
លុបរូបភាពសាកល្បងក្នុងមូលដ្ឋានផ្ទាល់ខ្លួនរបស់អ្នកដោយប្រើ `docker image rm database-app:local`.

## ឯកសារយោងផ្លូវការ

ការអនុវត្តត្រូវបានពិនិត្យដោយយោងតាមប្រភពទាំងនេះ នៅថ្ងៃទី **2026-12-10**.
ការដាក់ពង្រាយលើ Cloud, ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ Entra/សិទ្ធិអនុញ្ញាត និងការបញ្ចូលទិន្នន័យ telemetry នៅតែ
ត្រូវការការជាវជាក់ស្តែងដើម្បីផ្ទៀងផ្ទាត់; mock ក្នុងមូលដ្ឋានមិនអាចបញ្ជាក់បានទេ។

• [ការចេញផ្សាយ Python ដែលមានស្ថិរភាព](https://www.python.org/downloads/)
• [ការដំឡើង Microsoft OpenTelemetry សម្រាប់ Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [កូដប្រភព Microsoft OpenTelemetry Distro](https://github.com/microsoft/opentelemetry-distro-python)
• [កុងតឺន័រ App Service ជាមួយ azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [ហ៊ុក azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [ODBC Driver 18 លើ Linux](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [ថូខឹនចូលប្រើ Entra របស់ ODBC](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER ជាមួយ SID និង TYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [ការកំណត់រចនាសម្ព័ន្ធ Azure SQL Entra](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[ឧទាហរណ៍អំពីកុងតឺន័រ](../../../../examples/container-app) · [ទំព័រដើមវគ្គសិក្សា](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->