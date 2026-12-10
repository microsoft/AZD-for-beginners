# Flask र App Service मा Azure SQL

**स्तर:** मध्यम · **समय:** पूर्वापेक्षासहित ३०–६० मिनेट

यो नमुनाले Python Flask को पढ्ने API लाई **Linux App Service** र Basic
Azure SQL डेटाबेसमा डिप्लोय गर्छ। स्रोत, Bicep र azd कन्फिगरेसन समावेश छन्। यो
सिकाइका लागि बनाइएको एप्लिकेसन हो, उत्पादनका लागि तयार डेटाबेस आर्किटेक्चर होइन।

## तपाईंले के सिक्नुहुनेछ

- Bicep प्रयोग गरेर App Service, SQL र अनुगमनका स्रोतहरू उपलब्ध गराउने।
- प्रमाण-पत्रहरू कमिट नगरी एन्क्रिप्टेड SQL जडान कन्फिगर गर्ने।
- Gunicorn worker सुरु हुनुअघि स्किमा प्रारम्भ गर्ने।
- पहिल्यै भरिएको डेटा, नभेटिएका प्रतिक्रियाहरू र डेटाबेसको स्वास्थ्य जाँच गर्ने।

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service — Flask]
    Web -->|ODBC + encrypted SQL connection| SQL[Azure SQL — products table]
    Web -. application log traces .-> AI[Application Insights]
```

स्रोतहरू: समर्पित स्रोत समूह, B1 Linux App Service plan, Python 3.11 Web
App, SQL server र Basic 2-GB database, Application Insights र Log Analytics।
Web App ले **स्रोत/ZIP डिप्लोयमेन्ट र Oryx निर्भरता स्थापना प्रयोग गर्छ**;
`azd deploy` यसले वैकल्पिक Dockerfile निर्माण वा डिप्लोय गर्दैन।

## पूर्वापेक्षाहरू

- हालको स्थिर [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (समीक्षा गर्दा प्रकाशित संस्करण: 1.37.2).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) पुष्टि गर्नका लागि।
- Azure सदस्यता, सूचीबद्ध स्रोतहरू सिर्जना गर्ने अनुमति र क्षेत्रीय कोटा।
- Python **3.11** स्थानीय विकासका लागि; कमिट गरिएको `pyodbc==5.0.1` आवश्यक पर्न सक्छ
  नयाँ Python संस्करणहरूमा नेटिभ निर्माण उपकरणहरू।
- Microsoft ODBC Driver 18 (वा 17) स्थानीय मेसिनहरूमा SQL Server का लागि। `pip install
  pyodbc` ले प्रणाली ड्राइभर स्थापना गर्दैन। हेर्नुहोस्
  [ODBC स्थापना](https://learn.microsoft.com/sql/connect/odbc/download-odbc-driver-for-sql-server).
- वैकल्पिक कन्टेनर स्थानीय रूपमा परीक्षण गर्ने भएमा मात्र Docker।

```bash
azd version
az version
azd auth login
az login
```

दुवै उपकरणमा एउटै सदस्यता प्रयोग गर्नुहोस्। तलका आदेशहरूले Bash प्रयोग गर्छन्।

## डिप्लोय गर्नुहोस्

रिपोजिटरीको मूल डाइरेक्टरीबाट:

```bash
cd examples/database-app
azd env new sql-demo
azd provision
azd deploy
WEB_URL=$(azd env get-value WEB_APP_URI)
WEB_NAME=$(azd env get-value WEB_APP_NAME)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
```

समर्थित क्षेत्र छान्नुहोस्। `sqlAdminLogin` को पूर्वनिर्धारित मान `sqladmin`हो; आवश्यक
`sqlAdminPassword` सुरक्षित प्यारामिटर हो। सोध्दा बलियो पासवर्ड दिनुहोस्।
डिप्लोयमेन्टका प्रमाण-पत्रहरू Git र समस्या प्रतिवेदनहरूबाट बाहिर राख्नुहोस्। हालको जडान
स्ट्रिङको इन्टरपोलेसनले पासवर्डमा जडान-स्ट्रिङका सीमाङ्ककहरू नभएको अपेक्षा गर्छ, जस्तै
; `;`त्यस्ता मानहरू प्रयोग गर्नुअघि एस्केपिङ मिलाउनुहोस्।

Bicep ले स्टार्टअप कमान्ड सेट गर्छ, जसले `init_database()` **चलाउँछ, त्यसपछि** Gunicorn
worker सुरु हुन्छ। यो आवश्यक छ, किनकि `app:app` इम्पोर्ट गर्दा
Python को `if __name__ == '__main__'` ब्लक चल्दैन। नयाँ डेटाबेसमा प्रारम्भ प्रक्रियाले
सिर्जना गर्छ `products` र पाँचवटा पङ्क्ति थप्छ। यो सिकाइका लागि साधारण नमुना डेटा हो,
एकैसाथ धेरै काम गर्न मिल्ने migration framework होइन; धेरै instance मा विस्तार गर्नुअघि उचित migration प्रयोग गर्नुहोस्।

जडान
स्ट्रिङमा ड्राइभर स्पष्ट रूपमा नतोकिएमा एपले स्थापित Microsoft ODBC Driver 18 र त्यसपछि 17 छान्छ। यदि दुवै छैनन् भने, सुरु गर्दा
स्थापना गर्न सकिने स्पष्ट त्रुटि देखिन्छ। तपाईंले छानेको App Service runtime मा ड्राइभर उपलब्ध छ कि छैन
त्यो आफैँ उपलब्ध छ भनी नमानिकन जाँच्नुहोस्।

## पुष्टि गर्नुहोस्

```bash
curl --fail-with-body "${WEB_URL}/"
curl --fail-with-body "${WEB_URL}/health"
curl --fail-with-body "${WEB_URL}/products"
curl --fail-with-body "${WEB_URL}/products/1"
curl -i "${WEB_URL}/products/999"
```

अपेक्षित नतिजा:

- `/` ले endpoint सम्बन्धी जानकारी फर्काउँछ।
- `/health` ले 200 र `{"status":"healthy","database":"connected"}`.
- `/products` फर्काउँछ; नयाँ डेटाबेसमा पाँचवटा नमुना उत्पादन फर्काउँछ।
- `/products/1` ले 1299.99 मूल्य भएको Laptop फर्काउँछ।
- नभएको उत्पादनले 404 र `{"error":"Product not found"}`.

API पढ्ने-मात्र हो। यसमा POST/PUT/DELETE route वा ब्राउजर UI छैन।
डेटाबेस जडान विफल हुँदा `/health`ले 503 फर्काउँछ; यो सफलता होइन।

## फाइलहरू र कन्फिगरेसन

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

`SQL_CONNECTION_STRING` लाई सुरक्षित Bicep प्यारामिटरका रूपमा Web App मोड्युलमा पठाइन्छ
र डिप्लोयमेन्ट आउटपुटमा होइन, App Service सेटिङहरूमा राखिन्छ।
`APPLICATIONINSIGHTS_CONNECTION_STRING` ले लग निर्यात कन्फिगर गर्छ।
`SCM_DO_BUILD_DURING_DEPLOYMENT=true` ले सर्भर-साइड निर्भरता स्थापना सक्षम गर्छ।
मनपरी `azd env` मान सेट गर्दा एप सेटिङहरू स्वतः परिवर्तन हुँदैनन्।

SQL firewall को `0.0.0.0` नियमले जडान अनुमति दिन्छ **Azure सेवाहरूबाट,
अन्य ग्राहकका सदस्यताहरू समेत**, SQL प्रमाणीकरणको अधीनमा। यो
यो एप वा सदस्यतामा मात्र सीमित छैन। SQL सार्वजनिक नेटवर्क पहुँच सक्षम गरिएको छ।
उत्पादनमा जानुअघि सीमित नेटवर्किङ र गैर-प्रशासक एप पहिचान प्रयोग गर्नुहोस्।

## स्थानीय विकास

Python 3.11 र स्थापित Microsoft SQL ODBC driver प्रयोग गर्नुहोस्:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/web/requirements.txt
export SQL_CONNECTION_STRING='Server=tcp:YOUR_SERVER.database.windows.net,1433;Database=YOUR_DATABASE;UID=YOUR_USER;PWD=YOUR_PASSWORD;Encrypt=yes;TrustServerCertificate=no;Connection Timeout=30;'
python src/web/app.py
```

प्लेसहोल्डरहरू सुरक्षित रूपमा बदल्नुहोस्। प्रतिलिपि गरिएको `.env` फाइल **यो एप्लिकेसनले स्वतः लोड गर्दैन**
। यसको सट्टा हालको shell मा भेरिएबलहरू निर्यात गर्नुहोस्।
ल्यापटपबाट Azure SQL प्रयोग गर्दा, अस्थायी रूपमा आफ्नो सार्वजनिक IP मात्र अनुमति दिनुहोस्:

```bash
SQL_SERVER=$(azd env get-value SQL_SERVER_NAME)
MY_IP=YOUR_PUBLIC_IP
az sql server firewall-rule create -g "$RG_NAME" -s "$SQL_SERVER" \
  -n AllowMyLearningIP --start-ip-address "$MY_IP" --end-ip-address "$MY_IP"
```

परीक्षणपछि नियम हटाउनुहोस्:

```bash
az sql server firewall-rule delete -g "$RG_NAME" -s "$SQL_SERVER" -n AllowMyLearningIP
```

यस उदाहरणको डाइरेक्टरीबाट वैकल्पिक कन्टेनर परीक्षण:

```bash
docker build -t sql-flask:local src/web
docker run --rm -p 8000:8000 -e SQL_CONNECTION_STRING sql-flask:local
```

यो इमेजले Debian 12 प्याकेज रिपोजिटरी प्रयोग गरेर Driver 18 स्थापना गर्छ, जुन यसको
Bookworm आधारसँग मेल खान्छ; त्यसपछि डेटाबेस एकपटक प्रारम्भ गरी Gunicorn सुरु गर्छ।

## अनुगमन र समस्या निवारण

सक्षम गर्नुहोस्/स्टार्टअप जाँच गर्दा App Service फाइल प्रणालीका एप्लिकेसन लगहरू हेर्न:

```bash
az webapp log config --name "$WEB_NAME" --resource-group "$RG_NAME" \
  --application-logging filesystem --level information
az webapp log tail --name "$WEB_NAME" --resource-group "$RG_NAME"
```

यो कोडले एप्लिकेसनका **लग ट्रेसहरू** पुरानो OpenCensus handler मार्फत निर्यात गर्छ।
यसले Flask अनुरोधहरूको स्वचालित/निर्भरता ट्रेसिङ, Live Metrics,
SQL auditing, diagnostic setting वा alert कन्फिगर गर्दैन। तिनका लागि छुट्टै सेटअप चाहिन्छ।
नयाँ instrumentation का लागि Azure Monitor OpenTelemetry प्रयोग गर्नुहोस्।

API अनुरोधहरू गरेपछि Application Insights Logs मा:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products" or message contains "Health check"
| project timestamp, message, severityLevel
```

डेटा आउन केही समय लाग्न सक्छ। Request-table वा Live Metrics को गतिविधि यो लग-मात्र instrumentation पूरा भएको
मापदण्ड होइन।

- **ड्राइभर छैन:** जाँच गर्नुहोस् `pyodbc.drivers()` runtime मा र समर्थित
  Microsoft ODBC driver स्थापना गर्नुहोस्। Python प्याकेज मात्र पर्याप्त हुँदैन।
- **जडान विफल:** SQL सेटिङ, प्रमाण-पत्र, firewall र छानिएको
  सदस्यता जाँच्नुहोस्। त्रुटि छल्न encryption बन्द नगर्नुहोस्।
- **Products तालिका छैन:** Bicep को startup command डिप्लोय भएको पुष्टि गर्नुहोस्;
  लाई मात्र `gunicorn app:app` चलाउँदा प्रारम्भ प्रक्रिया हुँदैन।
- **प्याकेज निर्माण विफल:** Python 3.11 प्रयोग गर्नुहोस् वा नेटिभ निर्माणका पूर्वापेक्षाहरू उपलब्ध गराउनुहोस्।
- **शून्य मूल्यको डेटा:** शून्य मान्य दशमलव मूल्य हो; यसलाई 0.0 का रूपमा serialize गर्नुपर्छ,
  होइन `null`.

## व्यावहारिक अभ्यासहरू

### अभ्यास १: नभेटिएको उत्पादनको व्यवहार जाँच्नुहोस्

**सुरुआती अवस्था:** डिप्लोय गरिएको API र `WEB_URL` माथि दिइएको।
**लक्ष्य:** नभेटिएको पङ्क्ति र बिग्रिएको डेटाबेस छुट्याउनुहोस्।
अनुरोध गर्नुहोस् `/health` र `/products/999` माथिका आदेशहरू प्रयोग गरेर।
**सफलताको मापदण्ड / उत्तर:** health 200, नभएको उत्पादन 404 (500 वा 503 होइन).
**सामान्य समस्या:** नभेटिएको प्रतिक्रिया आउनुले SQL जडान बिग्रिएको प्रमाणित गर्छ भनी मान्नु।

### अभ्यास २: नमुना मान बदल्नुहोस्

**सुरुआती अवस्था:** नमुना डेटाबेसमा जडान गरिएको Azure SQL Query Editor।
**लक्ष्य:** API डेटा process memory मा नभई SQL मा राखिएको छ भनी देखाउनुहोस्।

```sql
UPDATE products SET price = 0 WHERE id = 1;
SELECT id, name, price FROM products WHERE id = 1;
```

अनुरोध गर्नुहोस् `${WEB_URL}/products/1`. **सफलताको मापदण्ड:** मूल्य `0.0`, होइन `null`.
मान पुनःस्थापना गर्नुहोस्:

```sql
UPDATE products SET price = 1299.99 WHERE id = 1;
```

**सामान्य समस्या:** Python seed सूची सम्पादन गर्दा SQL मा पहिल्यै रहेका पङ्क्तिहरू अद्यावधिक हुँदैनन्।
स्किमा सम्बन्धी/डेटा अभ्यासहरू उत्पादन डेटाबेसमा नचलाउनुहोस्।

### अभ्यास ३: पढ्ने-मात्र count endpoint थप्नुहोस्

**सुरुआती अवस्था:** `src/web/app.py`.
**लक्ष्य:** प्यारामिटरविहीन aggregate query प्रयोग गरेर API विस्तार गर्नुहोस्।
अघि यो थप्नुहोस् `if __name__ == '__main__':` ब्लक:

```python
@app.route('/product-count')
def product_count():
    from contextlib import closing
    with closing(get_db_connection()) as conn, closing(conn.cursor()) as cursor:
        cursor.execute("SELECT COUNT(*) FROM products")
        return jsonify({'count': cursor.fetchone()[0]})
```

चलाउनुहोस् `azd deploy web`, त्यसपछि अनुरोध गर्नुहोस् `${WEB_URL}/product-count`.
**सफलताको मापदण्ड:** 200 र `{"count":5}` अपरिवर्तित नमुना डेटाबेसमा।
**सामान्य समस्या:** route परिवर्तन गरेपछि पुनः डिप्लोय गर्न बिर्सनु।
उत्पादनका लागि त्रुटि व्यवस्थापन/र परीक्षण थप्नुहोस्; यो छोटो अभ्यास query मा केन्द्रित छ।

## लागत, उत्पादनका लागि बाँकी काम र सफाइ

B1 App Service र Basic डेटाबेस उपलब्ध गराइराख्दा शुल्क लाग्छ।
Web App बन्द गर्दा **पनि** App Service plan को शुल्क बन्द हुँदैन। लग र भण्डारणले थप लागत ल्याउन सक्छन्।
हालको क्षेत्रीय मूल्यका लागि [Azure pricing calculator](https://azure.microsoft.com/pricing/calculator/)
प्रयोग गर्नुहोस्। F1 मा स्विच गर्न `alwaysOn`;
बन्द गर्नुपर्छ; यो एकै लाइनमा साट्न मिल्ने विकल्प होइन। SQL serverless स्वतः निःशुल्क हुँदैन।

उत्पादनका लागि कम्तीमा आवश्यक अधिकार भएको एप पहिचान (SQL admin होइन),
प्रमाणीकरण/प्राधिकरण, निजी नेटवर्किङ, सुरक्षित migration, जडान
pooling/को जीवनचक्र समीक्षा, telemetry, auditing, alert, परीक्षण र recovery प्रक्रिया आवश्यक छन्।
Redis caching र थप तालिकाहरू विकासका विचार हुन्, लागू गरिएका अभ्यास होइनन्।

यस उदाहरणको डाइरेक्टरीबाट:

```bash
azd down
```

मेटाउने सूचनालाई समीक्षा गर्नुहोस् र समर्पित स्रोत समूह हटाइएको पुष्टि गर्नुहोस्।
असम्बन्धित डेटा भएका समूहहरू नमेटाउनुहोस्।

[कन्टेनरका उदाहरणहरू](../../../../examples/container-app) ·
[AI विकास](../../docs/chapter-02-ai-development/README.md) ·
[पाठ्यक्रमको मुख्य पृष्ठ](../../README.md) · [समस्या रिपोर्ट गर्नुहोस्](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->