# App Service मा Flask र Azure SQL

**स्तर:** मध्यम · **समय:** पूर्वापेक्षापछि ३०–६० मिनेट

Azure Developer CLI प्रयोग गरी पढ्ने-मात्र Flask API डिप्लोय गर्नुहोस् (`azd`)। यो नमुनाले
SQL पासवर्डको सट्टा Microsoft Entra टोकनहरू प्रयोग गर्छ। Managed identity भनेको तपाईंको अनुप्रयोगलाई तोकिएको Azure
पहिचान हो; Azure ले यसको प्रमाणपत्र उपलब्ध गराउँछ।

एउटै **Dockerfile स्थानीय रूपमा र Linux App Service मा चल्छ**. स्रोत/ZIP
डिप्लोयमेन्टभन्दा फरक, यसले वास्तविक Microsoft SQL ODBC प्रणाली ड्राइभरका साथै
Python प्याकेजहरू पनि स्थापना गर्छ। पासवर्ड, API कुञ्जी वा registry प्रशासक प्रमाणहरू
आवश्यक पर्दैन।

## तपाईंले के सिक्नुहुनेछ

तपाईंले पूर्वाधार तयार पार्नुहुनेछ, डिप्लोयमेन्ट
प्रशासकका रूपमा डाटाबेस सुरु गर्नुहुनेछ, र त्यसपछि छुट्टै पढ्ने-मात्र पहिचानका रूपमा API चलाउनुहुनेछ।

तपाईंले अनुपस्थित उत्पादनलाई (404) डाटाबेस अवरोधबाट (तत्परताको अन्तिम बिन्दुमा
503 बाट)छुट्याउन र Azure सदस्यता बिना स्थानीय परीक्षण चलाउन पनि सिक्नुहुनेछ।

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

स्रोतहरू: समर्पित स्रोत समूह, B1 Linux App Service योजना, कन्टेनर Web App,
Basic Azure Container Registry, प्रयोगकर्ता-तोकिएको managed identity, Entra-मात्र SQL
सर्भर, Basic 2-GB SQL डाटाबेस, Application Insights र Log Analytics।

## पूर्वापेक्षाहरू

डिप्लोयमेन्टका लागि तलका उपकरणहरू स्थापना गर्नुहोस्। Docker ले Linux कन्टेनर चलाइरहेको हुनुपर्छ।
होस्टको Python ले केवल मानक-लाइब्रेरी डिप्लोयमेन्ट हुकहरू चलाउँछ; यसलाई
Flask, pyodbc वा स्थानीय रूपमा स्थापित ODBC ड्राइभर आवश्यक पर्दैन।

यी दुवैका लागि **एउटै Azure खाता, टेन्यान्ट र सदस्यता** प्रयोग गर्नुहोस् `az` र `azd`.
पूर्वनिर्धारित टेम्प्लेटले CI सेवा प्रिन्सिपल होइन, मानवीय डिप्लोयमेन्ट प्रयोगकर्ता अपेक्षा गर्छ।

• **Azure Developer CLI:** स्थिर `azd` **१.४०.१ वा पछिल्लो**, संस्करण, App Service कन्टेनर डिप्लोयमेन्ट समर्थनसहित।
• **Azure CLI:** SQL Entra प्रशासक बन्न सक्ने पहिचानबाट साइन इन गर्नुहोस्।
• **Docker:** Linux कन्टेनरहरू निर्माण र चलाउनुहोस् `amd64` ARM विकास मेसिनहरूमा समेत।
• **Python:** हुकहरूका लागि होस्टमा Python 3.10+; अनुप्रयोगको इमेजले **3.15.3**, 2026-12-10 मा प्रमाणित पछिल्लो स्थिर संस्करण प्रयोग गर्छ।
• **PowerShell 7:** Windows azd हुकहरूका लागि आवश्यक। POSIX हुकहरूले `sh` र `python3`.
• **Azure अनुमतिहरू:** स्रोत सिर्जना र `Microsoft.Authorization/roleAssignments/write`उदाहरणका लागि, डिप्लोयमेन्ट क्षेत्रको Contributor र Role Based Access Control Administrator। प्रोभिजनिङले एपलाई ACR-सीमित AcrPull र डिप्लोयरलाई AcrPush भूमिका तोक्छ।
• **नेटवर्किङ:** आफ्नो मेसिनको सार्वजनिक बाह्य IPv4 ठेगाना थाहा राख्नुहोस्। VPN वा कर्पोरेट प्रोक्सीले SQL ले देख्ने ठेगाना बदल्न सक्छ।

```powershell
azd version
az version
docker version
azd auth login
az login
```

Python निर्भरताहरू 2026-12-10 मा जाँचिएका स्थिर संस्करणहरूमा निश्चित छन्:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 र
microsoft-opentelemetry 1.6.0। इमेजले Debian 13 (Trixie)प्रयोग गर्छ, जुन
Microsoft ODBC Driver 18 ले समर्थन गर्छ, र हालको `msodbcsql18` प्याकेज
Microsoft को Debian 13 रिपोजिटरीबाट स्थापना गर्छ। निर्माण गर्दा उक्त ड्राइभरको EULA स्वीकार गरिन्छ।
Docker निर्माणले पूर्वनिर्धारित रूपमा सार्वजनिक PyPI इन्डेक्स प्रयोग गर्छ; `PYTHON_PACKAGE_INDEX` संस्थाले विश्वास गरेको HTTPS प्याकेज मिररका लागि
ऐच्छिक निर्माण आर्गुमेन्ट हो।
निर्माण आर्गुमेन्टमा मिररका प्रमाणहरू कहिल्यै नराख्नुहोस्।

## डिप्लोय र सुरु गर्नुहोस्

तलका आदेशहरू रिपोजिटरीको मूल डाइरेक्टरीबाट PowerShell प्रयोग गर्छन्। आफ्नो
सार्वजनिक IPv4 ठेगाना गोप्य रूपमा दिनुहोस्; खाता जानकारी वा टोकनहरू
Git, समस्याहरू वा लगहरूमा नटाँस्नुहोस्। `azd` ले वातावरण मानहरू बेवास्ता गरिने `.azure`
डाइरेक्टरीमा भण्डारण गर्छ।

प्रोभिजनिङले Azure स्रोतहरू परिवर्तन गर्छ र कागजातमा उल्लेखित भूमिका तोकाइहरू सिर्जना गर्छ।
चलाउनु अघि टेम्प्लेट र लागतका प्रभावहरू समीक्षा गर्नुहोस्।

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

संकेत गर्दा समर्थित क्षेत्र छान्नुहोस्। `AZURE_PRINCIPAL_ID`azd ले उपलब्ध गराएको
SQL Entra प्रशासक बन्छ। SQL पासवर्ड प्रमाणीकरण बन्द गरिएको छ।
प्रोभिजनिङले पेन्डिङ कन्टेनर इमेज सन्दर्भ छोड्छ; साइटले अनुप्रयोग सेवा दिन
त्यसपछि मात्र सुरु गर्छ जब `azd deploy` निर्माण र पुश गर्छ र यसको इमेज चयन गर्छ।

यो `postprovision` हुकले:

1. अनुप्रयोगको इमेजको अद्वितीय ट्याग भएको स्थानीय प्रतिलिपि बनाउँछ।
2. प्रोभिजन गरिएको सदस्यता प्रयोग गरी Azure CLI सत्रबाट SQL-सीमित पहुँच टोकन प्राप्त गर्छ।
   प्रोभिजन गरिएको सदस्यता प्रयोग गरी।
3. त्यो टोकन अल्पकालीन कन्टेनरमा **stdin**, मार्फत दिन्छ, कमान्ड आर्गुमेन्टमा होइन,
   वातावरण फाइल, इमेज लेयर वा डिप्लोयमेन्ट आउटपुटमा पनि होइन।
4. सिर्जना गर्छ `dbo.products` र तालिका खाली हुँदा मात्र पाँच पङ्क्ति भर्छ।
5. एपको managed identity का लागि contained database प्रयोगकर्ता सिर्जना गर्छ र
   **SELECT को अनुमति `dbo.products` केवल**. स्पष्ट SID-आधारित सिर्जनाले SQL सर्भर पहिचानका लागि
   डाइरेक्टरी पढ्ने अनुमति आवश्यक नपर्ने बनाउँछ। `TYPE = E`
   managed identity का लागि यो SID ले पहिचानको **client ID**, लाई सङ्केत गर्छ,
   object/principal ID लाई होइन। हुकले `WEB_IDENTITY_CLIENT_ID`पढ्छ; एपले
   मार्फत यही पहिचान चयन गर्छ। `AZURE_CLIENT_ID`Azure भूमिका तोकाइका लागि Principal ID सही हुन्छन्, तर यो SQL SID मा प्रयोग गर्नु हुँदैन।
   Azure भूमिका तोकाइका लागि सही हुन्छन्, तर यो SQL SID मा प्रयोग गर्नु हुँदैन।
6. सफलतापूर्वक कमिट गर्छ, वा असफलतामा रोलब्याक गर्छ, त्यसपछि आफ्नो कन्टेनर र
   अद्वितीय ट्याग भएको इमेज हटाउँछ। लेनदेनात्मक application lock ले बुटस्ट्र्याप चलाइहरूलाई क्रमबद्ध गर्छ।
   लेनदेनको स्वामित्व ODBC मै रहन्छ (`autocommit=False` र
   `commit()`/`rollback()`)माथि कुनै स्पष्ट SQL थपिँदैन। `BEGIN TRANSACTION` थपिँदैन।
   कमिट र जडान बन्द गर्ने काम पूरा भएपछि मात्र सफलता लग गरिन्छ।

एपले सुरु हुँदा स्किमा प्रारम्भ गर्दैन वा डाटा भरिँदैन, र यससँग DDL/लेख्ने
अनुमति पनि हुँदैन। Gunicorn ले अनुरोधहरू मात्र सेवा गर्छ। बुटस्ट्र्यापले SQL
तयारीका लागि छोटो समय पुनः प्रयास गर्छ। असफल भएमा CLI पहिचान, SQL Entra प्रशासक र
फायरवाल ठेगाना जाँचेर पुनः प्रयास गर्नुहोस्:

```powershell
azd hooks run postprovision
azd deploy
```

एपको पहिचान मेटाउनु वा/प्रतिस्थापन गर्नुले पहिलेको SQL प्रयोगकर्तालाई चुपचाप नयाँ पहिचानमा नक्साङ्कन गर्दैन:
प्रशासकले पहिले उक्त प्रयोगकर्ता समीक्षा गर्न सकून् भनेर बुटस्ट्र्याप असफल हुन्छ।
यस नमुनाको पुरानो पासवर्ड-आधारित संस्करणबाट स्थानान्तरण गर्दा
**नयाँ azd वातावरण**; प्रयोग गर्नुहोस्। विद्यमान सर्भरको प्रमाणीकरण र प्रयोगकर्ताहरू रूपान्तरण गर्नु
छुट्टै प्रशासकीय स्थानान्तरण हो।

## डिप्लोय गरिएको API जाँच्नुहोस्

डिप्लोयमेन्टपछि तलका अन्तिम बिन्दुहरू कल गर्नुहोस्। API मा ब्राउजर UI वा लेख्ने
मार्गहरू छैनन्। खाली तालिका मान्य हुन्छ; नछोइएको डाटाबेसमा पाँचवटा
उत्पादन देखिनुपर्छ।

`/health` ले एपले **वास्तविक products तालिका**, क्वेरी गर्न सक्छ कि
भनी जाँच्छ; जडान मात्र खोल्न सक्छ कि होइन। त्यसैले जडान विफलताका साथै स्किमा वा SELECT अनुमति नभएको अवस्था पनि पत्ता लगाउँछ।
जडान विफलताका साथै स्किमा वा SELECT अनुमति नभएको अवस्था पनि पत्ता लगाउँछ।

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

अपेक्षित: home 200; health 200 र `status: healthy`; पाँच उत्पादन; Laptop को मूल्य
1299.99; नभेटिएको ID ले 404 दिन्छ। डाटाबेस विफलतामा health ले 503 र query ले 500 दिन्छ,
जडानको/खाता विवरण नखुलाउने सामान्य त्रुटिसहित।

## Azure बिना स्थानीय प्रमाणीकरण

यी आदेशहरूले वास्तविक रनटाइम निर्माण गर्छन् र मानक-लाइब्रेरी एकाइ परीक्षण चलाउँछन्।
परीक्षणहरूले SQL जडान र प्रमाणपत्रहरूलाई नक्कल गर्छन्, **Flask रुटिङ वा प्रतिक्रिया** क्रमाङ्कनलाई होइन।
Azure लगइन, SQL सेवा, गोप्य मान वा टेलिमेट्री गन्तव्य
आवश्यक पर्दैन।

तलको HTTP फिक्स्चर स्पष्ट रूपमा **नक्कली SQL हो**: यसले Gunicorn र
HTTP करार जाँच्छ, Azure SQL प्रमाणीकरण वा SQL सिन्ट्याक्स होइन। परीक्षण फाइलहरू अनुप्रयोग इमेजबाट हटाइएका छन्।
परीक्षण फाइलहरू अनुप्रयोग इमेजबाट हटाइएका छन्।

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

प्रत्यक्ष स्थानीय HTTP धुवाँ परीक्षणका लागि अद्वितीय कन्टेनर नाम र प्रयोग नभएको पोर्ट छान्नुहोस्:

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

अनुरोध गर्नुअघि Gunicorn सुरु हुन केही क्षण पर्खनुहोस्। विफलता जाँच्न,
इमेजलाई सामान्य रूपमा चलाउनुहोस् **SQL सेटिङहरू बिना**: `/` 200 नै रहन्छ र `/health`
503 फर्काउँछ। नक्कली डाटाबेस सक्षम गर्ने रनटाइम स्विच जानाजानी राखिएको छैन।

प्रोभिजन नगरी पूर्वाधार कम्पाइल गर्नुहोस्:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## वास्तविक SQL सहित स्थानीय विकास

नेटिभ विकासका लागि स्थापित Python 3.15 र Microsoft ODBC Driver 18 प्रयोग गर्नुहोस्।
एपले तपाईंको Azure CLI पहिचान प्रयोग गर्छ, यदि `AZURE_CLIENT_ID` सेट गरिएको छैन भने। Azure ले डिप्लोय गरिएको कन्टेनरमा यो चर
तोकिएको managed identity मा सेट गर्छ।

प्रोभिजन गरिएको SQL Entra प्रशासकका रूपमा साइन इन गर्नुहोस्, वा प्रशासकलाई
उपयुक्त डाटाबेस अनुमतिसहित छुट्टै विकासकर्ता प्रयोगकर्ता सिर्जना गर्न लगाउनुहोस्।
विकासकर्ताको फायरवाल नियम हालको बाह्य ठेगानासँग मेल खान्छ भनी सुनिश्चित गर्नुहोस्।

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` सन्दर्भ मात्र हो, **स्वतः लोड हुँदैन**. एपले
अलग होस्टनाम/डाटाबेस सेटिङहरूबाट इन्क्रिप्टेड जडान स्ट्रिङ बनाउँछ र
हरेक जडानका लागि नयाँ Entra पहुँच टोकन उपलब्ध गराउँछ। ODBC पूलिङ बन्द गरिएको छ, ताकि
बन्द गरिएका टोकन-प्रमाणित जडानहरू अनपेक्षित रूपमा पुनः प्रयोग नहुन्।

## अनुगमन र समस्या निवारण

अनुप्रयोगले **Microsoft OpenTelemetry Distro**, प्रयोग गर्छ, जसलाई नयाँ Python इन्स्ट्रुमेन्टेसन र OpenCensus स्थानान्तरणका लागि
Microsoft Learn ले अहिले सिफारिस गर्छ।
यो Flask भन्दा पहिले सुरु हुन्छ र नाम दिइएको `database_app` लगकर्ता मात्र चयन गर्छ।
Application Insights सेटिङहरू पूर्वाधारमार्फत उपलब्ध गराइन्छन्; जडान स्ट्रिङहरू कमिट गरिँदैनन्
वा डिप्लोयमेन्ट आउटपुटमा छापिँदैनन्।

स्वचालित Flask अनुरोध टेलिमेट्री र नाम दिइएका अनुप्रयोग लगहरू सक्षम हुन्छन्, जब
`APPLICATIONINSIGHTS_CONNECTION_STRING` उपस्थित हुन्छ। यसले **गर्दैन** सेटअप
SQL auditing, SQL dependency spans, alert वा निजी नेटवर्किङको। स्थानीय परीक्षणले
टेलिमेट्री बन्द राख्छ। एउटै प्रक्रियामा Microsoft र Azure Monitor दुवै distro सुरु नगर्नुहोस्,
वा App Service को स्वचालित इन्स्ट्रुमेन्टेसन दोहोर्‍याएर सक्षम नगर्नुहोस्।

अनुरोधहरूपछि, डेटा ग्रहणमा ढिलाइ हुन सक्ने भएकाले Application Insights Logs हेर्नुहोस्:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **इमेज डिप्लोयमेन्ट असफल:** azd संस्करण, Docker, ACR endpoint आउटपुट र registry भूमिका तोकाइ प्रसारण जाँच्नुहोस्। प्रसारण `azd deploy` पछि पुनः प्रयास गर्नुहोस्; registry प्रशासक पासवर्ड सक्षम नगर्नुहोस्।
• **ODBC त्रुटिहरू:** इमेजले Driver 18 स्थापना गर्छ र `libgssapi-krb5-2`। नेटिभ विकासमा पनि यही समर्थित ड्राइभर चाहिन्छ; pyodbc मात्र स्थापना गर्नु पर्याप्त छैन।
• **बुटस्ट्र्याप असफल:** CLI पहिचान र सदस्यता azd सँग मेल खान्छन् भनी पुष्टि गर्नुहोस्, `SQL_CLIENT_IP`जाँच्नुहोस्, त्यसपछि हुक पुनः चलाउनुहोस्। हुकले कच्चा प्रमाणसम्बन्धी/ड्राइभर अपवादहरू जानाजानी दबाउँछ।
  विफलतामा SQLSTATE र सङ्ख्यात्मक SQL त्रुटि कोड मात्र देखाइन्छ, ड्राइभरको
  सन्देश कहिल्यै होइन। SQLSTATE `42000` र SQL कोड `40615` ले SQL फायरवालले अस्वीकार गरेको जनाउँछ।
  प्रोक्सीमार्फत पहुँच गरिएको HTTPS echo-IP सेवाले फरक सार्वजनिक
  IP देखाउन सक्छ, जुन SQL/TDS जडानका लागि प्रयोग गरिएको बाह्य ठेगानाभन्दा फरक हुन्छ। वास्तविक
  SQL क्लाइन्टको बाहिरिने ठेगाना गोप्य रूपमा प्रमाणित गरी ठ्याक्कै त्यही IPv4 ठेगाना मात्र अनुमति दिनुहोस्;
  समस्या निवारणका लागि फायरवाल सबै क्लाइन्ट ठेगानाहरूमा कहिल्यै नखोल्नुहोस्।
• **Health 503:** स्किमा, contained user SID, SELECT अनुमति र SQL फायरवाल जाँच्नुहोस्। जडान त्रुटि छल्न TLS प्रमाणीकरण कहिल्यै बन्द नगर्नुहोस्।
  रनटाइम लगमा SQLSTATE र सङ्ख्यात्मक SQL कोड मात्र हुन्छन्। लगइन असफलतामा,
  SQL SID ले चयन गरिएको managed identity को **client ID**.
  सङ्केत गर्छ भनी जाँच्नुहोस्।
  बुटस्ट्र्यापले फरक SID भएको विद्यमान प्रयोगकर्ता जानाजानी अस्वीकार गर्छ;
  प्रशासकले त्यस नमुना प्रयोगकर्तालाई चुपचाप पुनः नक्साङ्कन गर्नुको सट्टा समीक्षा गरेर पुनः सिर्जना गर्नुपर्छ।
• **स्किमा परिवर्तनहरू:** प्रशासकीय बुटस्ट्र्याप/स्थानान्तरण अद्यावधिक गरी हुक पुनः चलाउनुहोस्। `azd deploy` एक्लैले स्किमा परिवर्तन गर्न जानाजानी सक्दैन।

## अभ्यास, लागत र सफाइ

अनुपस्थित उत्पादन ID प्रयास गर्नुहोस्, त्यसपछि प्रशासकका रूपमा SQL Query
Editor प्रयोग गरी कुनै उत्पादनको मूल्य शून्यमा सेट गर्नुहोस्। `/products/1` ले `0.0`होइन, `null`.
फर्काउनुपर्छ। त्यसपछि मूल मूल्य पुनःस्थापित गर्नुहोस्। उत्पादन डाटामा अभ्यास नगर्नुहोस्।

B1 App Service, Basic SQL र Basic ACR मा निरन्तर शुल्क लाग्छ; Log Analytics
डेटा ग्रहण र भण्डारणले थप लागत ल्याउन सक्छ। वेब एप रोक्दा App Service
योजना शुल्क रोकिन्न। हेर्नुहोस् [मूल्य गणक](https://azure.microsoft.com/pricing/calculator/).

**शिक्षणका लागि गरिएका सरलीकरणहरू:** SQL सार्वजनिक नेटवर्किङ सक्षम छ। `AllowAzureServices`
ले Azure बाट आउने अन्य ग्राहकका सदस्यताहरूको ट्राफिकलाई पनि अनुमति दिन्छ, र
त्यो पनि Entra प्रमाणीकरणको अधीनमा हुन्छ। `DeveloperBootstrap` ले तपाईंले उपलब्ध गराएको
एउटै IP लाई अनुमति दिन्छ र बुटस्ट्र्याप पुनः चलाउँदा पनि स्थानीय/विकास चलोस् भनेर कायम रहन्छ।
आवश्यक नहुँदा त्यो नियम हटाउनुहोस्, वा azd प्रयोग गरेर सम्पूर्ण नमुना हटाउनुहोस्।
उत्पादनका लागि API प्रमाणीकरण, निजी/सीमित नेटवर्किङ र औपचारिक
स्थानान्तरण, अवलोकनीयता समीक्षा, ब्याकअप/पुनःप्राप्ति परीक्षण र निर्भरता अद्यावधिक पनि आवश्यक छन्।

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

मेटाउने सूचना समीक्षा गरी नमुनाका समर्पित स्रोतहरू मात्र हटाउनुहोस्।
आफ्नो स्थानीय परीक्षण इमेज हटाउन प्रयोग गर्नुहोस् `docker image rm database-app:local`.

## आधिकारिक सन्दर्भहरू

कार्यान्वयनलाई यी स्रोतहरूसँग 2026-12-10 मा समीक्षा गरिएको थियो। **2026-12-10**.
क्लाउड डिप्लोयमेन्ट, Entra प्रमाणीकरण/अनुमति र टेलिमेट्री डेटा ग्रहणको
पुष्टि गर्न अझै वास्तविक सदस्यता चाहिन्छ; स्थानीय नक्कली परीक्षणले तिनलाई प्रमाणित गर्दैन।

• [Python का स्थिर संस्करणहरू](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: Python सेटअप](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Microsoft OpenTelemetry Distro स्रोत](https://github.com/microsoft/opentelemetry-distro-python)
• [azd प्रयोग गरी App Service कन्टेनरहरू](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [azd हुकहरू](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [Linux मा ODBC Driver 18](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [ODBC Entra पहुँच टोकनहरू](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [SID र TYPE सहित CREATE USER](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Azure SQL Entra कन्फिगरेसन](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[कन्टेनरका उदाहरणहरू](../../../../examples/container-app) · [पाठ्यक्रमको गृहपृष्ठ](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->