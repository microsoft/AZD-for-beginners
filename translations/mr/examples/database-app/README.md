# Flask आणि App Service वरील Azure SQL

**स्तर:** मध्यम · **वेळ:** पूर्वतयारीनंतर 30–60 मिनिटे

Azure Developer CLI वापरून केवळ-वाचनीय Flask API तैनात करा (`azd`). या नमुन्यात
SQL पासवर्डऐवजी Microsoft Entra टोकन वापरले आहेत. व्यवस्थापित ओळख ही तुमच्या ॲप्लिकेशनला नियुक्त केलेली Azure
ओळख आहे; Azure तिची क्रेडेन्शियल्स पुरवते.

हा **तोच Dockerfile स्थानिक पातळीवर आणि Linux App Service मध्ये चालतो**. सोर्स/ZIP
तैनातीपेक्षा, यात प्रत्यक्ष Microsoft SQL ODBC सिस्टीम ड्रायव्हर आणि
Python पॅकेजेस स्थापित होतात. पासवर्ड, API की किंवा रजिस्ट्रीचे प्रशासक क्रेडेन्शियल्स
आवश्यक नाहीत.

## तुम्ही काय शिकाल

तुम्ही इन्फ्रास्ट्रक्चरची तरतूद कराल, तैनाती
प्रशासक म्हणून डेटाबेस सुरू कराल आणि नंतर स्वतंत्र केवळ-वाचनीय ओळख वापरून API चालवाल.

तुम्ही अनुपलब्ध उत्पादन आणि डेटाबेसमधील बिघाड यांतील फरकही ओळखाल (404) डेटाबेस बंद असण्यापासून (तयारी तपासणी एंडपॉइंटवरील
404)503 प्रतिसाद, आणि Azure सदस्यत्वाशिवाय स्थानिक चाचण्या चालवाल.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

संसाधने: स्वतंत्र resource group, B1 Linux App Service plan, container Web App,
Basic Azure Container Registry, वापरकर्ता-नियुक्त managed identity, केवळ-Entra SQL
server, Basic 2-GB SQL database, Application Insights आणि Log Analytics.

## पूर्वतयारी

तैनातीसाठी खालील साधने स्थापित करा. Docker मध्ये Linux containers चालू असणे आवश्यक आहे.
होस्टवरील Python फक्त मानक-लायब्ररी तैनाती हुक चालवते; त्याला
Flask, pyodbc किंवा स्थानिकरीत्या स्थापित ODBC ड्रायव्हरची गरज नाही.

यासाठी **तेच Azure खाते, tenant आणि subscription** वापरा `az` आणि `azd`.
डीफॉल्ट टेम्पलेट CI service principal ऐवजी मानवी तैनाती वापरकर्त्याची अपेक्षा करते.

• **Azure Developer CLI:** स्थिर आवृत्ती `azd` **1.40.1 किंवा त्यानंतरची**, App Service container deployment समर्थनासह.
• **Azure CLI:** SQL Entra प्रशासक बनू शकणाऱ्या ओळखीने साइन इन करा.
• **Docker:** Linux `amd64` containers तयार करा आणि चालवा; ARM विकास मशीनवरही.
• **Python:** होस्टवरील हुकसाठी Python 3.10+; ॲप्लिकेशन इमेजमध्ये **3.15.3**, 2026-12-10 रोजी पडताळलेली नवीनतम स्थिर आवृत्ती वापरली आहे.
• **PowerShell 7:** Windows azd hooks साठी आवश्यक. POSIX hooks मध्ये `sh` आणि `python3`.
• **Azure परवानग्या:** संसाधने तयार करणे, तसेच `Microsoft.Authorization/roleAssignments/write`उदाहरणार्थ, तैनातीच्या व्याप्तीवर Contributor आणि Role Based Access Control Administrator. तरतूद करताना ॲपला ACR-व्याप्तीचे AcrPull आणि तैनात करणाऱ्याला AcrPush नियुक्त केले जाते.
• **नेटवर्किंग:** तुमच्या मशीनचा सार्वजनिक आउटबाउंड IPv4 पत्ता माहीत असावा. VPN किंवा कॉर्पोरेट प्रॉक्सीमुळे SQL ला दिसणारा पत्ता बदलू शकतो.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Python अवलंबित्वे 2026-12-10 रोजी तपासलेल्या स्थिर आवृत्त्यांवर निश्चित केली आहेत:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 आणि
microsoft-opentelemetry 1.6.0. इमेज Debian 13 (Trixie)वापरते; याला समर्थन आहे
Microsoft ODBC Driver 18 चे, आणि त्यात सध्याचे `msodbcsql18` पॅकेज
Microsoft च्या Debian 13 repository मधून स्थापित केले जाते. बिल्ड करताना त्या ड्रायव्हरचा EULA स्वीकारला जातो.
Docker बिल्डमध्ये डीफॉल्टने सार्वजनिक PyPI इंडेक्स वापरला जातो; `PYTHON_PACKAGE_INDEX` हे
संस्थेच्या विश्वसनीय HTTPS पॅकेज मिररसाठी पर्यायी बिल्ड आर्ग्युमेंट आहे.
मिररची क्रेडेन्शियल्स बिल्ड आर्ग्युमेंटमध्ये कधीही ठेवू नका.

## तैनात करा आणि प्रारंभ करा

पुढील कमांड्स repository च्या मूळ निर्देशिकेतून PowerShell वापरतात. तुमचा
सार्वजनिक IPv4 पत्ता खाजगीरीत्या द्या; खातेविषयक माहिती किंवा टोकन
Git, issues किंवा logs मध्ये पेस्ट करू नका. `azd` पर्यावरण मूल्ये दुर्लक्षित `.azure`
निर्देशिकेत साठवते.

तरतूद प्रक्रियेमुळे Azure संसाधनांमध्ये बदल होतात आणि दस्तऐवजीकरण केलेल्या भूमिका-नियुक्त्या तयार होतात.
चालवण्यापूर्वी टेम्पलेट आणि खर्चावरील परिणाम तपासा.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

विचारल्यावर समर्थित प्रदेश निवडा. `AZURE_PRINCIPAL_ID`, azd द्वारे पुरवलेला,
SQL Entra प्रशासक बनतो. SQL पासवर्ड प्रमाणीकरण अक्षम केले आहे.
तरतूद प्रक्रियेमुळे प्रलंबित container image संदर्भ राहतो; साइट ॲप्लिकेशन देणे सुरू करते
फक्त तेव्हाच, जेव्हा `azd deploy` बिल्ड करते, पुश करते आणि त्याची इमेज निवडते.

हा `postprovision` हुक:

1. ॲप्लिकेशन इमेजची अद्वितीय टॅग असलेली स्थानिक प्रत तयार करतो.
2. तुमच्या Azure CLI सत्रातून SQL-व्याप्तीचे access token मिळवतो आणि तरतूद केलेले
   subscription वापरतो.
3. हे टोकन अल्पकाळ चालणाऱ्या container ला **stdin**, द्वारे देतो; कमांड आर्ग्युमेंट्समध्ये नाही,
   environment file, image layer किंवा deployment outputs मध्येही नाही.
4. तयार करतो `dbo.products` आणि तक्ता रिकामा असेल तेव्हाच पाच नोंदी भरतो.
5. ॲपच्या managed identity साठी contained database user तयार करतो आणि
   **फक्त `dbo.products` वर SELECT परवानगी देतो**. स्पष्ट SID-आधारित निर्मितीमुळे SQL server ओळखीसाठी
   डिरेक्टरी-वाचन परवानग्यांची गरज टळते. Managed `TYPE = E`
   identities साठी, हा SID ओळखीचा **client ID**, एन्कोड करतो; तिचा
   object/principal ID नाही. हुक `WEB_IDENTITY_CLIENT_ID`वाचतो; ॲप निवडतो
   तीच ओळख वापरून `AZURE_CLIENT_ID`. Azure भूमिका-नियुक्त्यांसाठी Principal IDs योग्य असतात, पण या SQL SID साठी वापरू नयेत.
   या SQL SID साठी वापरू नये.
6. अणुरूप पद्धतीने commit करतो किंवा अपयश आल्यास rollback करतो, नंतर त्याचा container आणि
   अद्वितीय टॅग असलेली image काढून टाकतो. Transactional application lock मुळे bootstrap runs क्रमाने होतात.
   Transaction ची मालकी ODBC कडेच राहते (`autocommit=False` आणि
   `commit()`/`rollback()`); त्यावर अतिरिक्त स्पष्ट SQL `BEGIN TRANSACTION` जोडले जात नाही.
   Commit आणि connection बंद होण्याची प्रक्रिया पूर्ण झाल्यावरच यश नोंदवले जाते.

ॲप स्टार्टअपवेळी schema सुरू करत नाही किंवा डेटा भरत नाही आणि त्याच्याकडे DDL/लेखन
परवानग्या नाहीत. Gunicorn फक्त विनंत्या पुरवते. Bootstrap SQL
तयार होण्यासाठी थोडा वेळ पुन्हा प्रयत्न करते. अपयश आल्यास तुमची CLI ओळख, SQL Entra प्रशासक आणि
फायरवॉल पत्ता तपासा, मग पुन्हा प्रयत्न करा:

```powershell
azd hooks run postprovision
azd deploy
```

हटवणे/ॲप्लिकेशनची ओळख बदलल्याने अस्तित्वात असलेला
SQL user आपोआप पुन्हा नकाशित होत नाही: प्रशासकाला आधी त्या user चे पुनरावलोकन करता यावे म्हणून bootstrap अपयशी ठरतो.
या नमुन्याच्या जुन्या पासवर्ड-आधारित आवृत्तीतून स्थलांतर करताना
**नवे azd environment**; वापरा; विद्यमान server चे प्रमाणीकरण आणि users रूपांतरित करणे
हे स्वतंत्र प्रशासकीय स्थलांतर आहे.

## तैनात केलेली API पडताळा

तैनातीनंतर खालील endpoints कॉल करा. API मध्ये ब्राउझर UI किंवा लेखन
मार्ग नाहीत. रिकामा तक्ता वैध आहे; न वापरलेल्या डेटाबेसमध्ये तुम्हाला पाच
उत्पादने दिसली पाहिजेत.

`/health` हे तपासते की ॲप **प्रत्यक्ष products तक्ता**, फक्त
connection उघडू शकते एवढेच नव्हे, तर त्याची चौकशीही करू शकते. त्यामुळे connection मधील बिघाडाबरोबरच schema आणि SELECT परवानगी नसणेही आढळते.
तसेच connection मधील बिघाडही आढळतो.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

अपेक्षित: home 200; health 200 आणि `status: healthy`; पाच उत्पादने; Laptop ची किंमत
1299.99; अस्तित्वात नसलेला ID 404. डेटाबेस बिघाड झाल्यास health 503 आणि query 500 परत करतात,
आणि connection/खात्याचा तपशील उघड न करणारे सर्वसाधारण त्रुटी संदेश देतात.

## Azure शिवाय स्थानिक पडताळणी

या कमांड्स प्रत्यक्ष runtime तयार करतात आणि मानक-लायब्ररी युनिट चाचण्या चालवतात.
चाचण्या SQL connections आणि credentials चे मॉक करतात; **Flask routing किंवा प्रतिसाद** serialization चे नाही.
Azure login, SQL service, secret किंवा telemetry destination
आवश्यक नाही.

खालील HTTP fixture हे स्पष्टपणे **मॉक केलेले SQL आहे**: ते Gunicorn आणि
HTTP करार पडताळते; Azure SQL प्रमाणीकरण किंवा SQL syntax नाही. चाचणी फाइल्स ॲप्लिकेशन इमेजमधून वगळल्या आहेत.
चाचणी फाइल्स ॲप्लिकेशन इमेजमध्ये समाविष्ट नाहीत.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

प्रत्यक्ष स्थानिक HTTP smoke check साठी अद्वितीय container नाव आणि न वापरलेला port निवडा:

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

विनंत्या करण्यापूर्वी Gunicorn सुरू होण्यासाठी थोडा वेळ थांबा. अपयश तपासण्यासाठी,
इमेज नेहमीप्रमाणे चालवा **SQL सेटिंग्जशिवाय**: `/` 200च राहते आणि `/health`
503 परत करते. बनावट डेटाबेस सक्षम करणारा runtime switch जाणीवपूर्वक दिलेला नाही.

तरतूद न करता इन्फ्रास्ट्रक्चर compile करा:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## प्रत्यक्ष SQL सह स्थानिक विकास

मूळ विकासासाठी Python 3.15 आणि Microsoft ODBC Driver 18 स्थापित करा.
ॲप तुमची Azure CLI ओळख वापरते, जेव्हा `AZURE_CLIENT_ID` सेट केलेले नसते. Azure तैनात container मध्ये
हे चल नियुक्त केलेल्या managed identity वर सेट करते.

तरतूद केलेल्या SQL Entra प्रशासक म्हणून साइन इन करा किंवा प्रशासकाला
योग्य डेटाबेस परवानग्यांसह स्वतंत्र विकासक user तयार करण्यास सांगा. खात्री करा की
विकासकाचा फायरवॉल नियम तुमच्या सध्याच्या आउटबाउंड पत्त्याशी जुळतो.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` हा फक्त संदर्भ आहे, **आपोआप लोड होत नाही**. ॲप तयार करते
स्वतंत्र होस्टनाव/डेटाबेस सेटिंग्जमधून एन्क्रिप्ट केलेली connection string आणि देते
प्रत्येक connection साठी नवीन Entra access token. ODBC pooling अक्षम केले आहे, त्यामुळे
बंद केलेली token-प्रमाणित connections अनपेक्षितपणे पुन्हा वापरली जात नाहीत.

## निरीक्षण आणि समस्यानिवारण

ॲप्लिकेशन वापरते **Microsoft OpenTelemetry Distro**, ज्याची आता शिफारस केली जाते
नवीन Python instrumentation आणि OpenCensus स्थलांतरांसाठी Microsoft Learn द्वारे.
ते Flask आधी सुरू होते आणि केवळ नाव दिलेला `database_app` logger निवडते.
Application Insights सेटिंग्ज इन्फ्रास्ट्रक्चरद्वारे पुरवल्या जातात; त्या commit केलेल्या
connection strings किंवा छापलेल्या deployment outputs मधून नाहीत.

स्वयंचलित Flask request telemetry आणि नाव दिलेले application logs सक्षम होतात, जेव्हा
`APPLICATIONINSIGHTS_CONNECTION_STRING` उपस्थित असते. हे **नाही** कॉन्फिगर करत
SQL auditing, SQL dependency spans, alerts किंवा private networking. स्थानिक चाचण्यांमध्ये
telemetry अक्षम असते. एकाच process मध्ये Microsoft आणि Azure Monitor distros दोन्ही सुरू करू नका,
किंवा App Service auto-instrumentation ची पुनरावृत्ती सक्षम करू नका.

विनंत्यांनंतर, ingestion विलंब लक्षात घेऊन Application Insights Logs तपासा:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Image deployment अयशस्वी:** azd आवृत्ती, Docker, ACR endpoint output आणि रजिस्ट्री भूमिका-नियुक्त्यांचा प्रसार तपासा. प्रसारानंतर `azd deploy` पुन्हा प्रयत्न करा; रजिस्ट्रीचे प्रशासक पासवर्ड सक्षम करू नका.
• **ODBC त्रुटी:** इमेजमध्ये Driver 18 स्थापित आहे आणि `libgssapi-krb5-2`आहे. मूळ विकासासाठीही हाच समर्थित ड्रायव्हर हवा; फक्त pyodbc स्थापित करणे पुरेसे नाही.
• **Bootstrap अयशस्वी:** CLI ओळख आणि subscription azd शी जुळतात याची खात्री करा, `SQL_CLIENT_IP`तपासा, मग हुक पुन्हा चालवा. हा हुक मुद्दामच मूळ credential/आणि driver अपवाद दडपतो.
  अपयशांमध्ये फक्त SQLSTATE आणि संख्यात्मक SQL त्रुटी कोड नोंदवले जातात; ड्रायव्हरचा
  संदेश कधीच नाही. SQLSTATE `42000` आणि SQL कोड `40615` हे SQL फायरवॉल नकार दर्शवते.
  प्रॉक्सीमार्गे वापरलेली HTTPS echo-IP सेवा, सार्वजनिक पत्ता वेगळा दाखवू शकते
  SQL कनेक्शनसाठी वापरल्या जाणाऱ्या आउटबाउंड पत्त्यापेक्षा/TDS कनेक्शन. प्रत्यक्ष
  SQL client चा egress पत्ता खाजगीरीत्या पडताळा आणि फक्त तोच अचूक IPv4 पत्ता परवानगी द्या;
  समस्यानिवारणासाठी फायरवॉल सर्व client पत्त्यांसाठी कधीही खुला करू नका.
• **Health 503:** schema, contained user SID, SELECT grant आणि SQL फायरवॉल तपासा. connection त्रुटी टाळण्यासाठी TLS पडताळणी कधीही अक्षम करू नका.
  Runtime logs मध्ये फक्त SQLSTATE आणि संख्यात्मक SQL कोड असतात. login अपयशांसाठी,
  SQL SID निवडलेल्या managed identity चा **client ID एन्कोड करतो याची खात्री करा.**.
  विद्यमान user चा SID वेगळा असल्यास bootstrap मुद्दाम नकार देते;
  प्रशासकाने त्या नमुना user चे पुनरावलोकन करून तो पुन्हा तयार करावा, शांतपणे
  त्याचे mapping बदलू नये.
• **Schema मधील बदल:** प्रशासकीय bootstrap/migrations अद्यतनित करा आणि हुक पुन्हा चालवा. `azd deploy` एकट्याने schema बदलू शकत नाही, हे जाणीवपूर्वक आहे.

## सराव, खर्च आणि स्वच्छता

अनुपलब्ध product ID वापरून पाहा, नंतर प्रशासक म्हणून SQL Query
Editor द्वारे उत्पादनाची किंमत शून्य करा. `/products/1` याने परत केले पाहिजे `0.0`, नाही `null`.
त्यानंतर मूळ किंमत पुन्हा सेट करा. उत्पादन डेटावर सराव करू नका.

B1 App Service, Basic SQL आणि Basic ACR साठी सतत शुल्क लागते; Log Analytics
ingestion आणि storage मुळे अतिरिक्त खर्च होऊ शकतो. वेब ॲप थांबवल्याने App Service
plan चे शुल्क थांबत नाही. पाहा [pricing calculator](https://azure.microsoft.com/pricing/calculator/).

**शिकवणीसाठी केलेल्या सोयी:** SQL सार्वजनिक नेटवर्किंग सक्षम आहे. `AllowAzureServices`
Entra अधिकृततेच्या अधीन राहून, इतर ग्राहकांच्या subscriptions मधून आलेल्या Azure-originated traffic ला देखील परवानगी देते.
या ॲपलाही, तरी Entra अधिकृततेच्या अधीन राहून. `DeveloperBootstrap` परवानगी देते
दिलेल्या एका IP ला आणि तो कायम ठेवते, त्यामुळे bootstrap पुन्हा चालवल्यावर/स्थानिक विकास कार्यरत राहतो.
गरज उरल्यावर तो नियम काढून टाका किंवा azd वापरून संपूर्ण नमुना हटवा.
उत्पादन वापरासाठी API प्रमाणीकरण आणि private/व्याप्ती-निश्चित नेटवर्किंग, औपचारिक
migrations, observability पुनरावलोकन, backup/आणि recovery चाचण्या, तसेच dependency अद्यतनेही आवश्यक आहेत.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

हटवण्याची सूचना तपासा आणि फक्त नमुन्यासाठीची स्वतंत्र संसाधने काढून टाका.
तुमची स्थानिक चाचणी image वापरून काढून टाका `docker image rm database-app:local`.

## अधिकृत संदर्भ

या स्रोतांच्या आधारे अंमलबजावणीचे पुनरावलोकन केले गेले **2026-12-10**.
Cloud deployment, Entra authentication/परवानग्या आणि telemetry ingestion यांची पडताळणी करण्यासाठी अजूनही
प्रत्यक्ष subscription आवश्यक आहे; स्थानिक मॉक त्यांची खात्री देत नाहीत.

• [Python स्थिर आवृत्त्या](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: Python सेटअप](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Microsoft OpenTelemetry Distro स्रोत](https://github.com/microsoft/opentelemetry-distro-python)
• [azd सह App Service containers](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [azd hooks](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [Linux वरील ODBC Driver 18](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [ODBC Entra access tokens](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [SID आणि TYPE सह CREATE USER](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Azure SQL Entra कॉन्फिगरेशन](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[कंटेनरची उदाहरणे](../../../../examples/container-app) · [अभ्यासक्रमाचे मुख्यपृष्ठ](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->