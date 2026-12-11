# Flask మరియు Azure SQL on App Service

**స్థాయి:** మధ్యస్థ · **సమయం:** ముందస్తు అవసరాలతో కలిపి 30–60 నిమిషాలు

ఈ నమూనా Python Flask రీడ్ APIని **Linux App Service** మరియు Basic
Azure SQL డేటాబేస్‌కు డిప్లాయ్ చేస్తుంది. సోర్స్, Bicep, azd కాన్ఫిగరేషన్ చేర్చబడ్డాయి. ఇది ఒక
నేర్చుకునే అప్లికేషన్; ఉత్పత్తి-సిద్ధమైన డేటాబేస్ నిర్మాణం కాదు.

## మీరు ఏమి నేర్చుకుంటారు

- Bicepతో App Service, SQL, మరియు మానిటరింగ్ వనరులను ప్రొవిజన్ చేయండి.
- ఆధారాలను కమిట్ చేయకుండా ఎన్‌క్రిప్ట్ చేసిన SQL కనెక్టివిటీని కాన్ఫిగర్ చేయండి.
- Gunicorn workers ప్రారంభమయ్యే ముందు స్కీమాను ప్రారంభించండి.
- సీడ్ చేసిన డేటా, కనుగొనబడని ప్రతిస్పందనలు, మరియు డేటాబేస్ ఆరోగ్యాన్ని ధృవీకరించండి.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service — Flask]
    Web -->|ODBC + encrypted SQL connection| SQL[Azure SQL — products table]
    Web -. application log traces .-> AI[Application Insights]
```

వనరులు: ప్రత్యేక resource group, B1 Linux App Service plan, Python 3.11 Web
App, SQL server మరియు Basic 2-GB database, Application Insights, మరియు Log Analytics.
Web App **సోర్స్/ZIP డిప్లాయ్‌మెంట్ మరియు Oryx డిపెండెన్సీ ఇన్‌స్టాలేషన్‌ను ఉపయోగిస్తుంది**;
`azd deploy` ఐచ్ఛిక Dockerfileను బిల్డ్ చేయదు లేదా డిప్లాయ్ చేయదు.

## ముందస్తు అవసరాలు

- ప్రస్తుత స్థిరమైన [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (సమీక్ష సమయంలో ప్రచురితమైన విడుదల: 1.37.2).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) ధృవీకరణ కోసం.
- Azure subscription, జాబితాలోని వనరులను సృష్టించడానికి అనుమతులు, మరియు ప్రాంతీయ కోటా.
- Python **3.11** స్థానిక అభివృద్ధి కోసం; కమిట్ చేసిన `pyodbc==5.0.1` అవసరం కావచ్చు
  కొత్త Python వెర్షన్‌లలో స్థానిక బిల్డ్ టూల్స్.
- Microsoft ODBC Driver 18 (లేదా 17) స్థానిక కంప్యూటర్లలో SQL Server కోసం. `pip install
  pyodbc` సిస్టమ్ డ్రైవర్‌ను ఇన్‌స్టాల్ చేయదు. చూడండి
  [ODBC ఇన్‌స్టాలేషన్](https://learn.microsoft.com/sql/connect/odbc/download-odbc-driver-for-sql-server).
- ఐచ్ఛిక కంటైనర్‌ను స్థానికంగా పరీక్షిస్తే మాత్రమే Docker.

```bash
azd version
az version
azd auth login
az login
```

రెండు టూల్స్‌లోనూ ఒకే subscription ఉపయోగించండి. దిగువ కమాండ్లు Bashను ఉపయోగిస్తాయి.

## డిప్లాయ్ చేయండి

రిపాజిటరీ రూట్ నుంచి:

```bash
cd examples/database-app
azd env new sql-demo
azd provision
azd deploy
WEB_URL=$(azd env get-value WEB_APP_URI)
WEB_NAME=$(azd env get-value WEB_APP_NAME)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
```

మద్దతు ఉన్న ప్రాంతాన్ని ఎంచుకోండి. `sqlAdminLogin` డిఫాల్ట్‌గా `sqladmin`ఉంటుంది; అవసరమైన
`sqlAdminPassword` సురక్షిత పారామీటర్. అడిగినప్పుడు బలమైన పాస్‌వర్డ్ ఇవ్వండి.
డిప్లాయ్‌మెంట్ ఆధారాలను Gitలో లేదా ఇష్యూ నివేదికల్లో ఉంచవద్దు. ప్రస్తుత కనెక్షన్
స్ట్రింగ్ ఇంటర్‌పొలేషన్‌లో పాస్‌వర్డ్‌లో కనెక్షన్-స్ట్రింగ్ డీలిమిటర్లు ఉండకూడదని
వంటి `;`అనుకుంటుంది; అటువంటి విలువలను ఉపయోగించే ముందు ఎస్కేపింగ్‌ను సర్దుబాటు చేయండి.

Bicep ఒక స్టార్టప్ కమాండ్‌ను సెట్ చేస్తుంది; అది `init_database()` **కు ముందు** Gunicorn
workers ప్రారంభమవుతాయి. ఎందుకంటే దిగుమతి చేయడం `app:app` అమలు చేయదు
Python యొక్క `if __name__ == '__main__'` బ్లాక్‌ను. కొత్త డేటాబేస్‌లో, ప్రారంభీకరణ
సృష్టించి `products` ఐదు వరుసలను చొప్పిస్తుంది. ఇది సరళమైన బోధనా సీడ్ మాత్రమే;
సమాంతర మైగ్రేషన్ ఫ్రేమ్‌వర్క్ కాదు. ఇన్‌స్టాన్స్‌లను స్కేల్ అవుట్ చేయడానికి ముందు సరైన మైగ్రేషన్‌లను ఉపయోగించండి.

కనెక్షన్ స్ట్రింగ్‌లో డ్రైవర్‌ను స్పష్టంగా పేర్కొనకపోతే, యాప్ ముందుగా ఇన్‌స్టాల్ చేసిన Microsoft ODBC Driver 18ను, ఆ తర్వాత 17ను ఎంచుకుంటుంది.
రెండూ లేకపోతే, ఇన్‌స్టాలేషన్‌కు సంబంధించిన స్పష్టమైన సూచనతో స్టార్టప్ విఫలమవుతుంది.
మీరు ఎంచుకున్న App Service రన్‌టైమ్‌లో డ్రైవర్ అందుబాటులో ఉందో లేదో ధృవీకరించండి; అందుబాటులో ఉందని ఊహించవద్దు.
అది అందుబాటులో ఉందని ఊహించకుండా ధృవీకరించండి.

## ధృవీకరించండి

```bash
curl --fail-with-body "${WEB_URL}/"
curl --fail-with-body "${WEB_URL}/health"
curl --fail-with-body "${WEB_URL}/products"
curl --fail-with-body "${WEB_URL}/products/1"
curl -i "${WEB_URL}/products/999"
```

ఆశించిన ఫలితం:

- `/` ఎండ్‌పాయింట్ సమాచారం అందిస్తుంది.
- `/health` 200తో పాటు `{"status":"healthy","database":"connected"}`.
- `/products` కొత్త డేటాబేస్‌లో సీడ్ చేసిన ఐదు ఉత్పత్తులను అందిస్తుంది.
- `/products/1` 1299.99 ధరతో Laptopను అందిస్తుంది.
- లేని ఉత్పత్తికి 404తో పాటు `{"error":"Product not found"}`.

API రీడ్-ఓన్లీ. POST/PUT/DELETE రూట్ లేదా బ్రౌజర్ UI లేదు.
డేటాబేస్ కనెక్టివిటీ వైఫల్యం 503ను అందిస్తుంది; `/health`ఇది విజయవంతమైన ఫలితం కాదు.

## ఫైళ్లు మరియు కాన్ఫిగరేషన్

```text
azure.yaml                         # Python App Service source deployment
infra/main.bicep
infra/main.parameters.json
infra/abbreviations.json
infra/resources/sql-server.bicep
infra/resources/sql-database.bicep
infra/resources/app-service-plan.bicep
infra/resources/web-app.bicep       # Settings + initialization/startup command
infra/resources/app-insights.bicep
src/web/app.py
src/web/requirements.txt
src/web/Dockerfile                 # Optional local container, not the azd target
.env.sample
```

`SQL_CONNECTION_STRING` Web App మాడ్యూల్‌కు సురక్షిత Bicep పారామీటర్‌గా పంపబడుతుంది
మరియు App Service సెట్టింగ్‌లలో నిల్వ చేయబడుతుంది; డిప్లాయ్‌మెంట్ అవుట్‌పుట్‌లలో కాదు.
`APPLICATIONINSIGHTS_CONNECTION_STRING` లాగ్ ఎగుమతిని కాన్ఫిగర్ చేస్తుంది.
`SCM_DO_BUILD_DURING_DEPLOYMENT=true` సర్వర్-సైడ్ డిపెండెన్సీ ఇన్‌స్టాలేషన్‌ను ప్రారంభిస్తుంది.
ఏకపక్ష `azd env` విలువలను సెట్ చేయడం వల్ల యాప్ సెట్టింగ్‌లు ఆటోమేటిక్‌గా మారవు.

SQL ఫైర్‌వాల్‌లోని `0.0.0.0` నియమం, ఈ చిరునామాల నుంచి కనెక్షన్‌లను అనుమతిస్తుంది: **Azure సేవలు,
ఇతర కస్టమర్ల subscriptions సహా**, SQL authentication‌కు లోబడి. ఇది
ఈ యాప్‌కు లేదా subscription‌కు మాత్రమే పరిమితం కాదు. SQL పబ్లిక్ నెట్‌వర్క్ యాక్సెస్ ప్రారంభించబడి ఉంది.
ఉత్పత్తి వినియోగానికి ముందు నిర్దిష్ట పరిధి నెట్‌వర్కింగ్ మరియు అడ్మిన్ కాని అప్లికేషన్ గుర్తింపును ఉపయోగించండి.

## స్థానిక అభివృద్ధి

Python 3.11 మరియు ఇన్‌స్టాల్ చేసిన Microsoft SQL ODBC driverను ఉపయోగించండి:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/web/requirements.txt
export SQL_CONNECTION_STRING='Server=tcp:YOUR_SERVER.database.windows.net,1433;Database=YOUR_DATABASE;UID=YOUR_USER;PWD=YOUR_PASSWORD;Encrypt=yes;TrustServerCertificate=no;Connection Timeout=30;'
python src/web/app.py
```

ప్లేస్‌హోల్డర్‌లను సురక్షితంగా భర్తీ చేయండి. కాపీ చేసిన `.env` ఫైల్‌ను **ఈ అప్లికేషన్ ఆటోమేటిక్‌గా లోడ్ చేయదు**
బదులుగా, మీ ప్రస్తుత షెల్‌లో వేరియబుల్‌లను ఎగుమతి చేయండి.
ల్యాప్‌టాప్ నుంచి Azure SQLను యాక్సెస్ చేసేందుకు, తాత్కాలికంగా మీ స్వంత పబ్లిక్ IPకే అనుమతించండి:

```bash
SQL_SERVER=$(azd env get-value SQL_SERVER_NAME)
MY_IP=YOUR_PUBLIC_IP
az sql server firewall-rule create -g "$RG_NAME" -s "$SQL_SERVER" \
  -n AllowMyLearningIP --start-ip-address "$MY_IP" --end-ip-address "$MY_IP"
```

పరీక్షించిన తర్వాత నియమాన్ని తొలగించండి:

```bash
az sql server firewall-rule delete -g "$RG_NAME" -s "$SQL_SERVER" -n AllowMyLearningIP
```

ఈ ఉదాహరణ డైరెక్టరీ నుంచి ఐచ్ఛిక కంటైనర్ పరీక్ష:

```bash
docker build -t sql-flask:local src/web
docker run --rm -p 8000:8000 -e SQL_CONNECTION_STRING sql-flask:local
```

ఈ ఇమేజ్, దాని
Bookworm బేస్‌కు సరిపోయే Debian 12 ప్యాకేజీ రిపాజిటరీని ఉపయోగించి Driver 18ను ఇన్‌స్టాల్ చేసి, డేటాబేస్‌ను ఒక్కసారి ప్రారంభించి, ఆపై Gunicornను ప్రారంభిస్తుంది.

## మానిటరింగ్ మరియు సమస్య పరిష్కారం

ప్రారంభ సమస్యలను గుర్తించేటప్పుడు App Service ఫైల్‌సిస్టమ్ అప్లికేషన్ లాగ్‌లను ప్రారంభించి/టెయిల్ చేయండి:

```bash
az webapp log config --name "$WEB_NAME" --resource-group "$RG_NAME" \
  --application-logging filesystem --level information
az webapp log tail --name "$WEB_NAME" --resource-group "$RG_NAME"
```

ఈ కోడ్ అప్లికేషన్ **లాగ్ ట్రేస్‌లను** లెగసీ OpenCensus హ్యాండ్లర్ ద్వారా ఎగుమతి చేస్తుంది.
ఇది Flask అభ్యర్థనల కోసం ఆటోమేటిక్/డిపెండెన్సీ ట్రేసింగ్, Live Metrics,
SQL ఆడిటింగ్, డయాగ్నస్టిక్ సెట్టింగ్‌లు లేదా అలర్ట్‌లను కాన్ఫిగర్ చేయదు. వాటికి విడిగా సెటప్ అవసరం.
కొత్త ఇన్‌స్ట్రుమెంటేషన్ కోసం Azure Monitor OpenTelemetryను ఎంచుకోండి.

API అభ్యర్థనలు చేసిన తర్వాత, Application Insights Logsలో:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products" or message contains "Health check"
| project timestamp, message, severityLevel
```

డేటా చేరడానికి సమయం ఇవ్వండి. ఈ లాగ్-మాత్రమే ఇన్‌స్ట్రుమెంటేషన్‌కు Request పట్టిక లేదా Live Metrics కార్యకలాపం పూర్తయిందని నిర్ధారించే ప్రమాణం కాదు.
ఈ లాగ్-మాత్రమే ఇన్‌స్ట్రుమెంటేషన్‌కు పూర్తి ప్రమాణం కాదు.

- **డ్రైవర్ లేదు:** రన్‌టైమ్‌లో `pyodbc.drivers()` తనిఖీ చేసి, మద్దతు ఉన్న
  Microsoft ODBC driverను ఇన్‌స్టాల్ చేయండి. Python ప్యాకేజీ ఒక్కటే సరిపోదు.
- **కనెక్షన్ వైఫల్యం:** SQL సెట్టింగ్‌లు, ఆధారాలు, ఫైర్‌వాల్, మరియు ఎంచుకున్న
  subscriptionను తనిఖీ చేయండి. లోపాన్ని తప్పించుకోవడానికి ఎన్‌క్రిప్షన్‌ను నిలిపివేయవద్దు.
- **products పట్టిక లేదు:** Bicep స్టార్టప్ కమాండ్ డిప్లాయ్ అయిందో లేదో నిర్ధారించండి;
  కేవలం `gunicorn app:app` ప్రారంభించడం మాత్రమే ఇనిషియలైజేషన్‌ను దాటవేస్తుంది.
- **ప్యాకేజీ బిల్డ్ వైఫల్యం:** Python 3.11ను ఉపయోగించండి లేదా స్థానిక బిల్డ్‌కు అవసరమైన ముందస్తు అంశాలను అందించండి.
- **సున్నా ధర డేటా:** సున్నా చెల్లుబాటు అయ్యే దశాంశ ధర; అది 0.0గా సీరియలైజ్ కావాలి,
  కాదు `null`.

## ప్రయోగాత్మక వ్యాయామాలు

### వ్యాయామం 1: లేని ఉత్పత్తి ప్రవర్తనను ధృవీకరించండి

**ప్రారంభ స్థితి:** డిప్లాయ్ చేసిన API మరియు `WEB_URL` పైన పేర్కొన్నది.
**లక్ష్యం:** లేని వరుసను పనిచేయని డేటాబేస్‌ నుంచి వేరు చేయడం.
దీనికి అభ్యర్థన పంపండి `/health` మరియు `/products/999` పై కమాండ్లను ఉపయోగించి.
**విజయ ప్రమాణాలు / సమాధానం:** health 200, లేని ఉత్పత్తికి 404 (500 లేదా 503 కాకుండా).
**సాధారణ సమస్య:** నాట్-ఫౌండ్ ప్రతిస్పందన వస్తే SQL కనెక్షన్ పనిచేయడం లేదని అనుకోవడం.

### వ్యాయామం 2: సీడ్ చేసిన విలువను మార్చండి

**ప్రారంభ స్థితి:** నమూనా డేటాబేస్‌కు కనెక్ట్ చేసిన Azure SQL Query Editor.
**లక్ష్యం:** API డేటా ప్రాసెస్ మెమరీలో కాకుండా SQLలో నిల్వ ఉందని చూపించడం.

```sql
UPDATE products SET price = 0 WHERE id = 1;
SELECT id, name, price FROM products WHERE id = 1;
```

ఇది అమలు చేయండి `${WEB_URL}/products/1`. **విజయ ప్రమాణాలు:** ధర `0.0`గా ఉండాలి; `null`.
విలువను తిరిగి పునరుద్ధరించండి:

```sql
UPDATE products SET price = 1299.99 WHERE id = 1;
```

**సాధారణ సమస్య:** Python సీడ్ జాబితాను సవరించడం వల్ల SQLలో ఇప్పటికే ఉన్న వరుసలు అప్‌డేట్ కావు.
స్కీమా/డేటా వ్యాయామాలను ఉత్పత్తి డేటాబేస్‌లో అమలు చేయవద్దు.

### వ్యాయామం 3: రీడ్-ఓన్లీ కౌంట్ ఎండ్‌పాయింట్‌ను జోడించండి

**ప్రారంభ స్థితి:** `src/web/app.py`.
**లక్ష్యం:** పారామీటర్లు లేని అగ్రిగేట్ క్వెరీని ఉపయోగించి APIని విస్తరించడం.
దీనికి ముందు దీన్ని జోడించండి `if __name__ == '__main__':` బ్లాక్:

```python
@app.route('/product-count')
def product_count():
    from contextlib import closing
    with closing(get_db_connection()) as conn, closing(conn.cursor()) as cursor:
        cursor.execute("SELECT COUNT(*) FROM products")
        return jsonify({'count': cursor.fetchone()[0]})
```

దీన్ని అమలు చేయండి `azd deploy web`ఆపై అభ్యర్థన పంపండి `${WEB_URL}/product-count`.
**విజయ ప్రమాణాలు:** దీనితో 200 `{"count":5}` మార్పులేని సీడ్ చేసిన డేటాబేస్‌లో.
**సాధారణ సమస్య:** రూట్‌ను మార్చి మళ్లీ డిప్లాయ్ చేయడం మర్చిపోవడం.
ఉత్పత్తి వినియోగానికి, ఎర్రర్ హ్యాండ్లింగ్/మరియు పరీక్షలను జోడించండి; ఈ చిన్న వ్యాయామం క్వెరీపై దృష్టి పెడుతుంది.

## ఖర్చులు, ఉత్పత్తి పరిమితులు, మరియు తొలగింపు

B1 App Service మరియు Basic డేటాబేస్ ప్రొవిజన్‌లో ఉన్నంతకాలం వాటికి బిల్లింగ్ జరుగుతుంది. Web Appను ఆపడం వల్ల
Web App **కాదు** App Service plan బిల్లింగ్ ఆగదు. లాగ్‌లు మరియు స్టోరేజ్‌కు అదనపు ఖర్చులు రావచ్చు.
ప్రస్తుత ప్రాంతీయ ధరల కోసం [Azure pricing calculator](https://azure.microsoft.com/pricing/calculator/)
ను ఉపయోగించండి. F1కు మారాలంటే కూడా నిలిపివేయాలి; `alwaysOn`;
ఇది ఒక్క లైన్‌లో మార్చి ఉపయోగించగల ప్రత్యామ్నాయం కాదు. SQL serverless ఆటోమేటిక్‌గా ఉచితం కాదు.

ఉత్పత్తి వినియోగానికి కనీస అనుమతులున్న అప్లికేషన్ గుర్తింపు అవసరం (SQL admin కాదు),
ఆథెంటికేషన్/ఆథరైజేషన్, ప్రైవేట్ నెట్‌వర్కింగ్, సురక్షిత మైగ్రేషన్‌లు, కనెక్షన్
పూలింగ్/లైఫ్‌సైకిల్ సమీక్ష, టెలిమెట్రీ, ఆడిటింగ్, అలర్ట్‌లు, పరీక్షలు, మరియు రికవరీ విధానాలు కూడా అవసరం.
Redis క్యాషింగ్ మరియు అదనపు పట్టికలు అభివృద్ధి ఆలోచనలు మాత్రమే; అమలు చేసిన వ్యాయామాలు కావు.

ఈ ఉదాహరణ డైరెక్టరీ నుంచి:

```bash
azd down
```

తొలగింపు ప్రాంప్ట్‌ను సమీక్షించి, ప్రత్యేక resource group తొలగించబడిందని నిర్ధారించండి.
సంబంధం లేని డేటా ఉన్న గ్రూపులను తొలగించవద్దు.

[కంటైనర్ ఉదాహరణలు](../../../../examples/container-app) ·
[AI అభివృద్ధి](../../docs/chapter-02-ai-development/README.md) ·
[కోర్సు హోమ్](../../README.md) · [సమస్యను నివేదించండి](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->