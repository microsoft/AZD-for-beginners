# App Service पर Flask और Azure SQL

**स्तर:** मध्यम · **समय:** पूर्वापेक्षाओं सहित 30–60 मिनट

यह नमूना Python Flask रीड API को **Linux App Service** और Basic
Azure SQL डेटाबेस पर डिप्लॉय करता है। इसमें स्रोत, Bicep और azd कॉन्फ़िगरेशन शामिल हैं। यह एक
शिक्षण एप्लिकेशन है, प्रोडक्शन के लिए तैयार डेटाबेस आर्किटेक्चर नहीं।

## आप क्या सीखेंगे

- Bicep से App Service, SQL और मॉनिटरिंग संसाधनों का प्रावधान करें।
- क्रेडेंशियल कमिट किए बिना एन्क्रिप्टेड SQL कनेक्टिविटी कॉन्फ़िगर करें।
- Gunicorn वर्कर शुरू होने से पहले स्कीमा आरंभ करें।
- सीड किए गए डेटा, न मिले उत्तरों और डेटाबेस की सेहत की पुष्टि करें।

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service — Flask]
    Web -->|ODBC + encrypted SQL connection| SQL[Azure SQL — products table]
    Web -. application log traces .-> AI[Application Insights]
```

संसाधन: समर्पित संसाधन समूह, B1 Linux App Service प्लान, Python 3.11 Web
App, SQL सर्वर और Basic 2-GB डेटाबेस, Application Insights और Log Analytics।
Web App में **सोर्स/ZIP डिप्लॉयमेंट और Oryx निर्भरता इंस्टॉलेशन का उपयोग होता है**;
`azd deploy` यह वैकल्पिक Dockerfile को बिल्ड या डिप्लॉय नहीं करता।

## पूर्वापेक्षाएँ

- वर्तमान स्थिर [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (समीक्षा के समय प्रकाशित रिलीज़: 1.37.2).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) सत्यापन के लिए।
- Azure सदस्यता, सूचीबद्ध संसाधन बनाने की अनुमतियाँ और क्षेत्रीय कोटा।
- Python **3.11** स्थानीय डेवलपमेंट के लिए; कमिट की गई `pyodbc==5.0.1` के लिए आवश्यक हो सकते हैं
  नए Python संस्करणों पर नेटिव बिल्ड टूल।
- Microsoft ODBC Driver 18 (या 17) स्थानीय मशीनों पर SQL Server के लिए। `pip install
  pyodbc` सिस्टम ड्राइवर इंस्टॉल नहीं करता। देखें
  [ODBC इंस्टॉलेशन](https://learn.microsoft.com/sql/connect/odbc/download-odbc-driver-for-sql-server).
- वैकल्पिक कंटेनर को स्थानीय रूप से जाँचने के लिए ही Docker।

```bash
azd version
az version
azd auth login
az login
```

दोनों टूल में एक ही सदस्यता का उपयोग करें। नीचे दिए गए कमांड Bash का उपयोग करते हैं।

## डिप्लॉय करें

रिपॉज़िटरी के रूट से:

```bash
cd examples/database-app
azd env new sql-demo
azd provision
azd deploy
WEB_URL=$(azd env get-value WEB_APP_URI)
WEB_NAME=$(azd env get-value WEB_APP_NAME)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
```

समर्थित क्षेत्र चुनें। `sqlAdminLogin` डिफ़ॉल्ट रूप से `sqladmin`पर सेट है; आवश्यक
`sqlAdminPassword` एक सुरक्षित पैरामीटर है। संकेत मिलने पर मज़बूत पासवर्ड दें।
डिप्लॉयमेंट क्रेडेंशियल को Git और इश्यू रिपोर्ट से बाहर रखें। मौजूदा कनेक्शन
स्ट्रिंग इंटरपोलेशन ऐसे पासवर्ड की अपेक्षा करता है जिसमें कनेक्शन-स्ट्रिंग डिलिमिटर, जैसे
शामिल न हों `;`; ऐसे मानों का उपयोग करने से पहले एस्केपिंग को अनुकूलित करें।

Bicep एक स्टार्टअप कमांड सेट करता है जो `init_database()` **चलाता है, इससे पहले कि** Gunicorn
वर्कर शुरू हों। यह ज़रूरी है, क्योंकि `app:app` चलाने पर
Python के `if __name__ == '__main__'` ब्लॉक का निष्पादन नहीं होता। नए डेटाबेस पर, इनिशियलाइज़ेशन
बनाता है `products` और पाँच पंक्तियाँ जोड़ता है। यह शिक्षण के लिए एक साधारण सीड है,
एक साथ कई इंस्टेंस पर काम करने वाला माइग्रेशन फ़्रेमवर्क नहीं; इंस्टेंस बढ़ाने से पहले उचित माइग्रेशन का उपयोग करें।

यदि कनेक्शन स्ट्रिंग में ड्राइवर का स्पष्ट नाम नहीं है, तो ऐप पहले इंस्टॉल किए गए Microsoft ODBC Driver 18 और फिर 17 को चुनता है।
यदि दोनों में से कोई भी मौजूद नहीं है, तो स्टार्टअप में कार्रवाई योग्य इंस्टॉलेशन त्रुटि आती है।
चुने गए App Service रनटाइम में ड्राइवर की उपलब्धता की पुष्टि करें,
यह मानकर न चलें कि वह वहाँ मौजूद होगा।

## सत्यापित करें

```bash
curl --fail-with-body "${WEB_URL}/"
curl --fail-with-body "${WEB_URL}/health"
curl --fail-with-body "${WEB_URL}/products"
curl --fail-with-body "${WEB_URL}/products/1"
curl -i "${WEB_URL}/products/999"
```

अपेक्षित परिणाम:

- `/` एंडपॉइंट की जानकारी देता है।
- `/health` 200 के साथ `{"status":"healthy","database":"connected"}`.
- `/products` नए डेटाबेस पर पाँच सीड किए गए उत्पाद देता है।
- `/products/1` 1299.99 कीमत वाला Laptop देता है।
- ग़ैर-मौजूद उत्पाद 404 के साथ `{"error":"Product not found"}`.

API केवल पढ़ने के लिए है। इसमें POST/PUT/DELETE रूट या ब्राउज़र UI नहीं है।
डेटाबेस कनेक्टिविटी विफल होने पर `/health`से 503 मिलता है; यह सफलता नहीं है।

## फ़ाइलें और कॉन्फ़िगरेशन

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

`SQL_CONNECTION_STRING` Web App मॉड्यूल को सुरक्षित Bicep पैरामीटर के रूप में दिया जाता है
और App Service सेटिंग्स में रखा जाता है, डिप्लॉयमेंट आउटपुट में नहीं।
`APPLICATIONINSIGHTS_CONNECTION_STRING` लॉग एक्सपोर्ट कॉन्फ़िगर करता है।
`SCM_DO_BUILD_DURING_DEPLOYMENT=true` सर्वर-साइड निर्भरता इंस्टॉलेशन सक्षम करता है।
मनमाने `azd env` मान सेट करने से ऐप सेटिंग्स अपने-आप नहीं बदलतीं।

SQL फ़ायरवॉल का `0.0.0.0` नियम कनेक्शन की अनुमति देता है **Azure सेवाओं से,
अन्य ग्राहकों की सदस्यताओं सहित**, SQL प्रमाणीकरण की शर्त पर। यह
केवल इस ऐप या सदस्यता तक सीमित नहीं है। SQL सार्वजनिक नेटवर्क पहुँच सक्षम है।
प्रोडक्शन में जाने से पहले सीमित नेटवर्किंग और गैर-एडमिन ऐप पहचान का उपयोग करें।

## स्थानीय डेवलपमेंट

Python 3.11 और इंस्टॉल किए गए Microsoft SQL ODBC ड्राइवर का उपयोग करें:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/web/requirements.txt
export SQL_CONNECTION_STRING='Server=tcp:YOUR_SERVER.database.windows.net,1433;Database=YOUR_DATABASE;UID=YOUR_USER;PWD=YOUR_PASSWORD;Encrypt=yes;TrustServerCertificate=no;Connection Timeout=30;'
python src/web/app.py
```

प्लेसहोल्डर को सुरक्षित रूप से बदलें। कॉपी की गई `.env` फ़ाइल को **यह एप्लिकेशन अपने-आप लोड नहीं करता**
। इसके बजाय अपने मौजूदा शेल में एनवायरनमेंट वेरिएबल एक्सपोर्ट करें।
लैपटॉप से Azure SQL के लिए, अस्थायी रूप से केवल अपने सार्वजनिक IP को अनुमति दें:

```bash
SQL_SERVER=$(azd env get-value SQL_SERVER_NAME)
MY_IP=YOUR_PUBLIC_IP
az sql server firewall-rule create -g "$RG_NAME" -s "$SQL_SERVER" \
  -n AllowMyLearningIP --start-ip-address "$MY_IP" --end-ip-address "$MY_IP"
```

जाँच के बाद नियम हटाएँ:

```bash
az sql server firewall-rule delete -g "$RG_NAME" -s "$SQL_SERVER" -n AllowMyLearningIP
```

इस उदाहरण डायरेक्टरी से वैकल्पिक कंटेनर जाँच:

```bash
docker build -t sql-flask:local src/web
docker run --rm -p 8000:8000 -e SQL_CONNECTION_STRING sql-flask:local
```

यह इमेज अपने Debian 12 पैकेज रिपॉज़िटरी से Driver 18 इंस्टॉल करती है, जो इसके
Bookworm बेस से मेल खाता है; फिर डेटाबेस को एक बार आरंभ करके Gunicorn शुरू करती है।

## मॉनिटरिंग और समस्या निवारण

सक्षम करें/स्टार्टअप की समस्या जाँचते समय App Service फ़ाइल सिस्टम के ऐप्लिकेशन लॉग देखें:

```bash
az webapp log config --name "$WEB_NAME" --resource-group "$RG_NAME" \
  --application-logging filesystem --level information
az webapp log tail --name "$WEB_NAME" --resource-group "$RG_NAME"
```

यह कोड एप्लिकेशन **लॉग ट्रेस** को पुराने OpenCensus हैंडलर के ज़रिए एक्सपोर्ट करता है।
यह Flask अनुरोधों की स्वचालित/निर्भरता ट्रेसिंग, Live Metrics,
SQL ऑडिटिंग, डायग्नोस्टिक सेटिंग या अलर्ट कॉन्फ़िगर नहीं करता। इनके लिए अलग से सेटअप करना होगा।
नए इंस्ट्रूमेंटेशन के लिए Azure Monitor OpenTelemetry को प्राथमिकता दें।

API अनुरोध करने के बाद, Application Insights Logs में:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products" or message contains "Health check"
| project timestamp, message, severityLevel
```

डेटा आने में लगने वाली देरी का ध्यान रखें। इस केवल-लॉग इंस्ट्रूमेंटेशन के लिए Request-table या Live Metrics गतिविधि
को पूर्णता का मानदंड न मानें।

- **ड्राइवर मौजूद नहीं है:** रनटाइम में `pyodbc.drivers()` जाँचें और समर्थित
  Microsoft ODBC ड्राइवर इंस्टॉल करें। केवल Python पैकेज पर्याप्त नहीं है।
- **कनेक्शन विफल:** SQL सेटिंग्स, क्रेडेंशियल, फ़ायरवॉल और चुनी गई
  सदस्यता जाँचें। त्रुटि से बचने के लिए एन्क्रिप्शन बंद न करें।
- **Products टेबल मौजूद नहीं है:** पुष्टि करें कि Bicep स्टार्टअप कमांड डिप्लॉय किया गया था; केवल
  शुरू करने से `gunicorn app:app` इनिशियलाइज़ेशन छूट जाता है।
- **पैकेज बिल्ड विफल:** Python 3.11 का उपयोग करें या नेटिव बिल्ड की पूर्वापेक्षाएँ दें।
- **शून्य कीमत वाला डेटा:** शून्य एक मान्य दशमलव कीमत है; इसे 0.0 के रूप में सीरियलाइज़ होना चाहिए,
  न कि `null`.

## व्यावहारिक अभ्यास

### अभ्यास 1: ग़ैर-मौजूद उत्पाद के व्यवहार की पुष्टि करें

**शुरुआती स्थिति:** डिप्लॉय की गई API और ऊपर दिया गया `WEB_URL` ।
**लक्ष्य:** ग़ायब पंक्ति और खराब डेटाबेस में अंतर पहचानना।
ऊपर दिए गए कमांड से `/health` और `/products/999` के लिए अनुरोध भेजें।
**सफलता के मानदंड / जवाब:** health पर 200, ग़ैर-मौजूद उत्पाद पर 404 (500 या 503 नहीं).
**आम समस्या:** यह मान लेना कि not-found जवाब का अर्थ है SQL कनेक्शन टूटा हुआ है।

### अभ्यास 2: सीड किए गए मान को बदलें

**शुरुआती स्थिति:** Azure SQL Query Editor, नमूना डेटाबेस से कनेक्ट किया हुआ।
**लक्ष्य:** दिखाना कि API का डेटा SQL में रखा जाता है, प्रोसेस मेमोरी में नहीं।

```sql
UPDATE products SET price = 0 WHERE id = 1;
SELECT id, name, price FROM products WHERE id = 1;
```

अनुरोध `${WEB_URL}/products/1`. **सफलता के मानदंड:** कीमत `0.0`हो, न कि `null`.
मान वापस पहले जैसा करें:

```sql
UPDATE products SET price = 1299.99 WHERE id = 1;
```

**आम समस्या:** Python सीड सूची में बदलाव करने से SQL में पहले से मौजूद पंक्तियाँ अपडेट नहीं होतीं।
स्कीमा/और डेटा के अभ्यास प्रोडक्शन डेटाबेस पर न चलाएँ।

### अभ्यास 3: केवल-पढ़ने वाला count एंडपॉइंट जोड़ें

**शुरुआती स्थिति:** `src/web/app.py`.
**लक्ष्य:** बिना पैरामीटर वाली एग्रीगेट क्वेरी का उपयोग करके API का विस्तार करना।
ब्लॉक से पहले यह जोड़ें: `if __name__ == '__main__':` ब्लॉक:

```python
@app.route('/product-count')
def product_count():
    from contextlib import closing
    with closing(get_db_connection()) as conn, closing(conn.cursor()) as cursor:
        cursor.execute("SELECT COUNT(*) FROM products")
        return jsonify({'count': cursor.fetchone()[0]})
```

चलाएँ `azd deploy web`और फिर `${WEB_URL}/product-count`.
**के लिए अनुरोध भेजें। सफलता के मानदंड:** 200 के साथ `{"count":5}` अछूते सीड किए गए डेटाबेस पर।
**आम समस्या:** रूट बदल देना, लेकिन उसे फिर से डिप्लॉय करना भूल जाना।
प्रोडक्शन के लिए, त्रुटि हैंडलिंग/और टेस्ट जोड़ें; यह छोटा अभ्यास क्वेरी पर केंद्रित है।

## लागत, प्रोडक्शन की कमियाँ और सफ़ाई

B1 App Service और Basic डेटाबेस प्रावधानित रहने तक बिल किए जाते हैं। Web App को रोकने से
Web App **App Service प्लान का बिल** बंद नहीं होता। लॉग और स्टोरेज की अतिरिक्त लागत हो सकती है।
मौजूदा क्षेत्रीय कीमतों के लिए [Azure pricing calculator](https://azure.microsoft.com/pricing/calculator/)
का उपयोग करें। F1 पर स्विच करने के लिए यह भी बंद करना होगा `alwaysOn`;
यह बिना बदलाव के इस्तेमाल किया जा सकने वाला विकल्प नहीं है। SQL serverless अपने-आप मुफ़्त नहीं होता।

प्रोडक्शन के काम में कम-से-कम विशेषाधिकार वाली ऐप पहचान शामिल है (SQL एडमिन),
प्रमाणीकरण/प्राधिकरण, निजी नेटवर्किंग, सुरक्षित माइग्रेशन, कनेक्शन
पूलिंग/जीवनचक्र समीक्षा, टेलीमेट्री, ऑडिटिंग, अलर्ट, टेस्ट और रिकवरी प्रक्रियाएँ।
Redis कैशिंग और अतिरिक्त टेबल डेवलपमेंट के विचार हैं, लागू किए गए अभ्यास नहीं।

इस उदाहरण डायरेक्टरी से:

```bash
azd down
```

हटाने के संकेत की समीक्षा करें और पुष्टि करें कि समर्पित संसाधन समूह हटा दिया गया है।
ऐसे समूह न हटाएँ जिनमें असंबंधित डेटा हो।

[कंटेनर उदाहरण](../../../../examples/container-app) ·
[AI डेवलपमेंट](../../docs/chapter-02-ai-development/README.md) ·
[कोर्स होम](../../README.md) · [समस्या की रिपोर्ट करें](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->