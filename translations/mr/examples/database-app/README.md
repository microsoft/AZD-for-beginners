# App Service वरील Flask आणि Azure SQL

**स्तर:** मध्यम · **कालावधी:** पूर्वतयारीसह ३०–६० मिनिटे

हा नमुना Python Flask read API यावर डिप्लॉय करतो **Linux App Service** आणि Basic
Azure SQL डेटाबेस. सोर्स, Bicep आणि azd कॉन्फिगरेशन समाविष्ट आहेत. हा
शिकण्यासाठीचा ॲप्लिकेशन आहे; उत्पादनासाठी तयार डेटाबेस आर्किटेक्चर नाही.

## तुम्ही काय शिकाल

- Bicep वापरून App Service, SQL आणि मॉनिटरिंग संसाधने तयार करा.
- क्रेडेन्शियल्स कमिट न करता एन्क्रिप्टेड SQL कनेक्टिव्हिटी कॉन्फिगर करा.
- Gunicorn वर्कर्स सुरू होण्यापूर्वी स्कीमा सुरू करा.
- सीड केलेला डेटा, न सापडलेल्या प्रतिसादांचे वर्तन आणि डेटाबेसची स्थिती तपासा.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service — Flask]
    Web -->|ODBC + encrypted SQL connection| SQL[Azure SQL — products table]
    Web -. application log traces .-> AI[Application Insights]
```

संसाधने: स्वतंत्र resource group, B1 Linux App Service plan, Python 3.11 Web
App, SQL server आणि Basic 2-GB डेटाबेस, Application Insights आणि Log Analytics.
Web App वापरते **सोर्स/ZIP डिप्लॉयमेंट आणि Oryx डिपेन्डन्सी इन्स्टॉलेशन**;
`azd deploy` पर्यायी Dockerfile बिल्ड किंवा डिप्लॉय करत नाही.

## पूर्वतयारी

- सध्याची स्थिर आवृत्ती [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (परीक्षणाच्या वेळी प्रकाशित आवृत्ती: 1.37.2).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) पडताळणीसाठी.
- Azure subscription, सूचीबद्ध संसाधने तयार करण्याच्या परवानग्या आणि त्या प्रदेशासाठीचा कोटा.
- Python **3.11** स्थानिक विकासासाठी; कमिट केलेल्या `pyodbc==5.0.1` ला कदाचित आवश्यक असतील
  नवीन Python आवृत्त्यांवर नेटिव्ह बिल्ड टूल्स.
- Microsoft ODBC Driver 18 (किंवा 17) स्थानिक मशीनवरील SQL Server साठी. `pip install
  pyodbc` सिस्टम ड्रायव्हर इन्स्टॉल करत नाही. पाहा
  [ODBC इन्स्टॉलेशन](https://learn.microsoft.com/sql/connect/odbc/download-odbc-driver-for-sql-server).
- पर्यायी कंटेनरची स्थानिक चाचणी करायची असल्यासच Docker.

```bash
azd version
az version
azd auth login
az login
```

दोन्ही टूल्समध्ये समान subscription वापरा. खालील कमांड Bash वापरतात.

## डिप्लॉय करा

रिपॉझिटरीच्या रूटमधून:

```bash
cd examples/database-app
azd env new sql-demo
azd provision
azd deploy
WEB_URL=$(azd env get-value WEB_APP_URI)
WEB_NAME=$(azd env get-value WEB_APP_NAME)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
```

समर्थित प्रदेश निवडा. `sqlAdminLogin` चे डीफॉल्ट मूल्य `sqladmin`आहे; आवश्यक
`sqlAdminPassword` हा सुरक्षित पॅरामीटर आहे. विचारल्यावर मजबूत पासवर्ड द्या.
डिप्लॉयमेंट क्रेडेन्शियल्स Git आणि इश्यू रिपोर्टमध्ये टाकू नका. सध्याच्या कनेक्शन
स्ट्रिंगमधील इंटरपोलेशननुसार पासवर्डमध्ये कनेक्शन-स्ट्रिंग डिलिमिटर नसावेत, जसे की
; `;`अशी मूल्ये वापरण्यापूर्वी एस्केपिंगमध्ये योग्य बदल करा.

Bicep एक स्टार्टअप कमांड सेट करते, जी चालवते `init_database()` **याच्या** आधी
वर्कर्स सुरू होतात. कारण इम्पोर्ट केल्याने `app:app` अंमलात येत नाही
Python चा `if __name__ == '__main__'` ब्लॉक. नवीन डेटाबेसवर, इनिशियलायझेशन
तयार करते `products` आणि पाच पंक्ती घालते. हा शिकवण्यासाठीचा साधा सीड डेटा आहे;
एकाच वेळी अनेक प्रक्रिया हाताळणारी migration framework नाही. अनेक instances वाढवण्यापूर्वी योग्य migrations वापरा.

कनेक्शन
स्ट्रिंगमध्ये स्पष्टपणे ड्रायव्हर दिला नसेल, तर ॲप आधी इन्स्टॉल केलेला Microsoft ODBC Driver 18, आणि नंतर 17 निवडतो. दोन्ही उपलब्ध नसल्यास, स्टार्टअपमध्ये
काय करायचे ते सांगणारी इन्स्टॉलेशन त्रुटी येते. निवडलेल्या
App Service रनटाइममध्ये ड्रायव्हर उपलब्ध आहे का ते गृहीत न धरता तपासा.

## पडताळणी

```bash
curl --fail-with-body "${WEB_URL}/"
curl --fail-with-body "${WEB_URL}/health"
curl --fail-with-body "${WEB_URL}/products"
curl --fail-with-body "${WEB_URL}/products/1"
curl -i "${WEB_URL}/products/999"
```

अपेक्षित परिणाम:

- `/` एंडपॉइंटची माहिती परत करतो.
- `/health` 200 प्रतिसाद आणि `{"status":"healthy","database":"connected"}`.
- `/products` नवीन डेटाबेसवर सीड केलेली पाच उत्पादने परत करतो.
- `/products/1` 1299.99 किमतीचा Laptop परत करतो.
- नसलेले उत्पादन 404 प्रतिसाद आणि `{"error":"Product not found"}`.

API केवळ-वाचनासाठी आहे. POST/PUT/DELETE मार्ग किंवा ब्राउझर UI नाही.
डेटाबेस कनेक्टिव्हिटी अयशस्वी झाल्यास, `/health`कडून 503 प्रतिसाद मिळतो; तो यशाचा प्रतिसाद नाही.

## फाइल्स आणि कॉन्फिगरेशन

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

`SQL_CONNECTION_STRING` Web App मॉड्यूलला सुरक्षित Bicep पॅरामीटर म्हणून दिले जाते
आणि App Service सेटिंग्जमध्ये साठवले जाते; डिप्लॉयमेंट आउटपुटमध्ये नाही.
`APPLICATIONINSIGHTS_CONNECTION_STRING` लॉग एक्सपोर्ट कॉन्फिगर करते.
`SCM_DO_BUILD_DURING_DEPLOYMENT=true` सर्व्हर-साइड डिपेन्डन्सी इन्स्टॉलेशन सक्षम करते.
मनमानी `azd env` मूल्ये सेट केल्याने ॲप सेटिंग्ज आपोआप बदलत नाहीत.

SQL फायरवॉलचा `0.0.0.0` नियम यांच्याकडून येणाऱ्या कनेक्शनना परवानगी देतो **Azure सेवा,
यात इतर ग्राहकांच्या subscriptions चाही समावेश आहे**, SQL ऑथेंटिकेशनच्या अधीन. तो
फक्त या ॲप किंवा subscription पुरता मर्यादित नाही. SQL सार्वजनिक नेटवर्क प्रवेश सक्षम आहे.
उत्पादनात वापरण्यापूर्वी मर्यादित नेटवर्किंग आणि नॉन-अ‍ॅडमिन ॲप्लिकेशन आयडेंटिटी वापरा.

## स्थानिक विकास

Python 3.11 आणि इन्स्टॉल केलेला Microsoft SQL ODBC ड्रायव्हर वापरा:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/web/requirements.txt
export SQL_CONNECTION_STRING='Server=tcp:YOUR_SERVER.database.windows.net,1433;Database=YOUR_DATABASE;UID=YOUR_USER;PWD=YOUR_PASSWORD;Encrypt=yes;TrustServerCertificate=no;Connection Timeout=30;'
python src/web/app.py
```

प्लेसहोल्डर्स सुरक्षितपणे बदला. कॉपी केलेली `.env` फाइल **या ॲप्लिकेशनद्वारे आपोआप लोड होत नाही**
त्याऐवजी, सध्याच्या शेलमध्ये व्हेरिएबल्स एक्सपोर्ट करा.
लॅपटॉपवरून Azure SQL वापरताना, तात्पुरते फक्त तुमच्या सार्वजनिक IP ला परवानगी द्या:

```bash
SQL_SERVER=$(azd env get-value SQL_SERVER_NAME)
MY_IP=YOUR_PUBLIC_IP
az sql server firewall-rule create -g "$RG_NAME" -s "$SQL_SERVER" \
  -n AllowMyLearningIP --start-ip-address "$MY_IP" --end-ip-address "$MY_IP"
```

चाचणीनंतर नियम काढून टाका:

```bash
az sql server firewall-rule delete -g "$RG_NAME" -s "$SQL_SERVER" -n AllowMyLearningIP
```

या उदाहरणाच्या डिरेक्टरीतून पर्यायी कंटेनर चाचणी:

```bash
docker build -t sql-flask:local src/web
docker run --rm -p 8000:8000 -e SQL_CONNECTION_STRING sql-flask:local
```

ही इमेज तिच्या Bookworm बेसशी जुळणाऱ्या Debian 12 पॅकेज रिपॉझिटरीचा वापर करून Driver 18 इन्स्टॉल करते,
डेटाबेस एकदा इनिशियलाइझ करते, आणि मग Gunicorn सुरू करते.

## मॉनिटरिंग आणि समस्या निवारण

सक्षम करा/स्टार्टअप समस्यांचे निदान करताना App Service फाइलसिस्टम ॲप्लिकेशन लॉग्स टेल करा:

```bash
az webapp log config --name "$WEB_NAME" --resource-group "$RG_NAME" \
  --application-logging filesystem --level information
az webapp log tail --name "$WEB_NAME" --resource-group "$RG_NAME"
```

हा कोड ॲप्लिकेशन **लॉग ट्रेसेस** लेगसी OpenCensus हँडलरद्वारे एक्सपोर्ट करतो.
तो Flask विनंतीचे स्वयंचलित/डिपेन्डन्सी ट्रेसिंग, Live Metrics,
SQL ऑडिटिंग, डायग्नॉस्टिक सेटिंग्ज किंवा अलर्ट्स कॉन्फिगर करत नाही. त्यासाठी स्वतंत्र सेटअप आवश्यक आहे.
नवीन इन्स्ट्रुमेंटेशनसाठी Azure Monitor OpenTelemetry वापरणे पसंत करा.

API विनंत्या केल्यानंतर Application Insights Logs मध्ये:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products" or message contains "Health check"
| project timestamp, message, severityLevel
```

डेटा इनजेशन होण्यासाठी वेळ द्या. Request टेबलमधील किंवा Live Metrics मधील ॲक्टिव्हिटी ही केवळ लॉगवर आधारित इन्स्ट्रुमेंटेशन पूर्ण झाल्याची
निश्चिती करण्याचा निकष नाही.

- **ड्रायव्हर उपलब्ध नाही:** तपासा `pyodbc.drivers()` रनटाइममध्ये आणि
  समर्थित Microsoft ODBC ड्रायव्हर इन्स्टॉल करा. केवळ Python पॅकेज पुरेसे नाही.
- **कनेक्शन अयशस्वी:** SQL सेटिंग्ज, क्रेडेन्शियल्स, फायरवॉल आणि निवडलेले
  subscription तपासा. त्रुटी टाळण्यासाठी एन्क्रिप्शन बंद करू नका.
- **Products टेबल उपलब्ध नाही:** Bicep स्टार्टअप कमांड डिप्लॉय झाली आहे याची खात्री करा;
  फक्त `gunicorn app:app` सुरू केल्याने इनिशियलायझेशन होत नाही.
- **पॅकेज बिल्ड अयशस्वी:** Python 3.11 वापरा किंवा नेटिव्ह बिल्डसाठी आवश्यक गोष्टी पुरवा.
- **शून्य-किंमतीचा डेटा:** शून्य ही वैध दशांश किंमत आहे; ती 0.0 म्हणून सिरीयलाइझ झाली पाहिजे,
  असे नाही `null`.

## प्रात्यक्षिक सराव

### सराव 1: नसलेल्या उत्पादनाच्या वर्तनाची पडताळणी करा

**सुरुवातीची स्थिती:** डिप्लॉय केलेला API आणि `WEB_URL` वरील माहिती.
**उद्दिष्ट:** नसलेली पंक्ती आणि बिघडलेला डेटाबेस यांतील फरक ओळखा.
विनंती करा `/health` आणि `/products/999` वरील कमांड वापरून.
**यशाचे निकष / अपेक्षित:** health साठी 200, नसलेल्या उत्पादनासाठी 404 (500 किंवा 503 नाही).
**सामान्य समस्या:** न सापडल्याचा प्रतिसाद म्हणजे SQL कनेक्शन बिघडले आहे असे समजणे.

### सराव 2: सीड केलेले मूल्य बदला

**सुरुवातीची स्थिती:** नमुना डेटाबेसशी कनेक्ट केलेला Azure SQL Query Editor.
**उद्दिष्ट:** API डेटा प्रोसेस मेमरीऐवजी SQL मध्ये साठवला जातो हे दाखवणे.

```sql
UPDATE products SET price = 0 WHERE id = 1;
SELECT id, name, price FROM products WHERE id = 1;
```

विनंती करा `${WEB_URL}/products/1`. **यशाचे निकष:** किंमत `0.0`, इतकी आहे; `null`.
मूळ मूल्य परत सेट करा:

```sql
UPDATE products SET price = 1299.99 WHERE id = 1;
```

**सामान्य समस्या:** Python मधील seed list बदलल्याने SQL मध्ये आधीच असलेल्या पंक्ती अपडेट होत नाहीत.
स्कीमा किंवा/डेटावरील सराव उत्पादन डेटाबेसवर करू नका.

### सराव 3: केवळ-वाचनासाठीचा count endpoint जोडा

**सुरुवातीची स्थिती:** `src/web/app.py`.
**उद्दिष्ट:** पॅरामीटर नसलेली aggregate query वापरून API वाढवा.
ब्लॉकच्या आधी हे `if __name__ == '__main__':` जोडा:

```python
@app.route('/product-count')
def product_count():
    from contextlib import closing
    with closing(get_db_connection()) as conn, closing(conn.cursor()) as cursor:
        cursor.execute("SELECT COUNT(*) FROM products")
        return jsonify({'count': cursor.fetchone()[0]})
```

चालवा `azd deploy web`, मग विनंती करा `${WEB_URL}/product-count`.
**यशाचे निकष:** 200 आणि `{"count":5}` बदल न केलेल्या सीड डेटाबेसवरील परिणाम.
**सामान्य समस्या:** मार्ग बदलून पुन्हा डिप्लॉय करायला विसरणे.
उत्पादनासाठी, त्रुटी हाताळणी आणि/चाचण्या जोडा; या छोट्या सरावाचा भर क्वेरीवर आहे.

## खर्च, उत्पादनासाठीच्या उणिवा आणि स्वच्छता

B1 App Service आणि Basic डेटाबेस तरतूद केलेले असताना त्यांचे बिल आकारले जाते. Web App थांबवले तरी
App Service plan चे बिलिंग **बंद** होत नाही. लॉग्स आणि स्टोरेजचाही खर्च वाढू शकतो.
सध्याच्या प्रादेशिक किमतींसाठी [Azure pricing calculator](https://azure.microsoft.com/pricing/calculator/)
वापरा. F1 वर स्विच करतानाही बंद करणे आवश्यक आहे `alwaysOn`;
हा एका ओळीने करता येणारा थेट पर्याय नाही. SQL serverless आपोआप मोफत नसते.

उत्पादनासाठीच्या कामांमध्ये किमान-अधिकार असलेली ॲप आयडेंटिटी (SQL admin ऐवजी),
ऑथेंटिकेशन/ऑथरायझेशन, खाजगी नेटवर्किंग, सुरक्षित migrations, कनेक्शन
पूलिंग/लाइफसायकलचे पुनरावलोकन, टेलिमेट्री, ऑडिटिंग, अलर्ट्स, चाचण्या आणि पुनर्प्राप्ती प्रक्रिया यांचा समावेश होतो.
Redis कॅशिंग आणि अतिरिक्त टेबल्स या विकासाच्या कल्पना आहेत; अंमलात आणलेले सराव नाहीत.

या उदाहरणाच्या डिरेक्टरीतून:

```bash
azd down
```

हटवण्याच्या सूचनेचे पुनरावलोकन करा आणि स्वतंत्र resource group काढला गेला आहे याची खात्री करा.
संबंधित नसलेला डेटा असलेले गट हटवू नका.

[कंटेनरची उदाहरणे](../../../../examples/container-app) ·
[AI विकास](../../docs/chapter-02-ai-development/README.md) ·
[कोर्सचे मुख्यपृष्ठ](../../README.md) · [समस्या कळवा](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->