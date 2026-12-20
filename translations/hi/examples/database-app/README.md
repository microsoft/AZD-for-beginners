# App Service पर Flask और Azure SQL

**स्तर:** मध्यम · **समय:** पूर्वापेक्षाएँ पूरी करने के बाद 30–60 मिनट

Azure Developer CLI के साथ केवल-पठन Flask API परिनियोजित करें (`azd`)। इस नमूने में उपयोग किए गए हैं
SQL पासवर्ड के बजाय Microsoft Entra टोकन। प्रबंधित पहचान आपके एप्लिकेशन को असाइन की गई Azure
पहचान है; Azure इसके क्रेडेंशियल उपलब्ध कराता है।

एक ही **Dockerfile स्थानीय रूप से और Linux App Service में चलता है**. स्रोत/ZIP
परिनियोजन के विपरीत, यह वास्तविक Microsoft SQL ODBC सिस्टम ड्राइवर के साथ-साथ
Python पैकेज भी इंस्टॉल करता है। पासवर्ड, API कुंजियों या रजिस्ट्री एडमिन क्रेडेंशियल की
आवश्यकता नहीं है।

## आप क्या सीखेंगे

आप इन्फ्रास्ट्रक्चर उपलब्ध कराएँगे, परिनियोजन
व्यवस्थापक के रूप में डेटाबेस शुरू करेंगे, और फिर API को एक अलग केवल-पठन पहचान के रूप में चलाएँगे।

आप अनुपलब्ध उत्पाद को (404) डेटाबेस आउटेज से भी अलग पहचानेंगे (रेडीनेस एंडपॉइंट पर
503 से)और Azure सदस्यता के बिना स्थानीय परीक्षण चलाएँगे।

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

संसाधन: समर्पित संसाधन समूह, B1 Linux App Service प्लान, कंटेनर Web App,
Basic Azure Container Registry, उपयोगकर्ता-असाइन की गई प्रबंधित पहचान, केवल-Entra SQL
सर्वर, Basic 2-GB SQL डेटाबेस, Application Insights और Log Analytics।

## पूर्वापेक्षाएँ

परिनियोजन के लिए नीचे दिए गए टूल इंस्टॉल करें। Docker में Linux कंटेनर चलने चाहिए।
होस्ट Python केवल मानक-लाइब्रेरी परिनियोजन हुक चलाता है; उसे
Flask, pyodbc या स्थानीय रूप से इंस्टॉल किए गए ODBC ड्राइवर की आवश्यकता नहीं है।

इसके लिए **एक ही Azure खाते, टेनेंट और सदस्यता** का उपयोग करें `az` और `azd`.
डिफ़ॉल्ट टेम्पलेट किसी मानव परिनियोजन उपयोगकर्ता की अपेक्षा करता है, CI सेवा प्रिंसिपल की नहीं।

• **Azure Developer CLI:** स्थिर `azd` **1.40.1 या उसके बाद का संस्करण**, जिसमें App Service कंटेनर परिनियोजन का समर्थन हो।
• **Azure CLI:** ऐसी पहचान से साइन इन करें जिसे SQL Entra व्यवस्थापक बनाया जा सके।
• **Docker:** Linux कंटेनर बनाएँ और चलाएँ `amd64` ARM डेवलपमेंट मशीनों पर भी।
• **Python:** हुक के लिए होस्ट पर Python 3.10+; एप्लिकेशन इमेज में **3.15.3**, 2026-12-10 को सत्यापित नवीनतम स्थिर रिलीज़ का उपयोग होता है।
• **PowerShell 7:** Windows azd हुक के लिए आवश्यक। POSIX हुक उपयोग करते हैं `sh` और `python3`.
• **Azure अनुमतियाँ:** संसाधन बनाने के साथ-साथ `Microsoft.Authorization/roleAssignments/write`, उदाहरण के लिए परिनियोजन के दायरे में Contributor और Role Based Access Control Administrator। प्रोविज़निंग, ऐप को ACR-स्कोप वाला AcrPull और परिनियोजक को AcrPush असाइन करती है।
• **नेटवर्किंग:** अपनी मशीन का सार्वजनिक आउटबाउंड IPv4 पता पता करें। VPN या कॉर्पोरेट प्रॉक्सी से SQL को दिखने वाला पता बदल सकता है।

```powershell
azd version
az version
docker version
azd auth login
az login
```

Python निर्भरताएँ 2026-12-10 को जाँची गई स्थिर रिलीज़ पर पिन की गई हैं:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 और
microsoft-opentelemetry 1.6.0। इमेज Debian 13 (Trixie)का उपयोग करती है, जो इसके द्वारा समर्थित है
Microsoft ODBC Driver 18, और वर्तमान `msodbcsql18` पैकेज को
Microsoft के Debian 13 रिपॉज़िटरी से इंस्टॉल करती है। बिल्ड के दौरान उस ड्राइवर का EULA स्वीकार किया जाता है।
Docker बिल्ड में डिफ़ॉल्ट रूप से सार्वजनिक PyPI इंडेक्स का उपयोग होता है; `PYTHON_PACKAGE_INDEX` एक
वैकल्पिक बिल्ड आर्ग्युमेंट है, जिसका उपयोग किसी संगठन के विश्वसनीय HTTPS पैकेज मिरर के लिए किया जा सकता है।
मिरर क्रेडेंशियल को बिल्ड आर्ग्युमेंट में कभी न रखें।

## परिनियोजित करें और आरंभ करें

नीचे दिए गए कमांड रिपॉज़िटरी की रूट डायरेक्टरी से PowerShell का उपयोग करते हैं। अपना
सार्वजनिक IPv4 पता निजी तौर पर दें; खाते की जानकारी या टोकन
Git, इश्यू या लॉग में न चिपकाएँ। `azd` पर्यावरण मानों को अनदेखी की गई `.azure`
डायरेक्टरी में संग्रहीत करता है।

प्रोविज़निंग से Azure संसाधन बदलते हैं और दस्तावेज़ीकृत भूमिका असाइनमेंट बनते हैं।
इसे चलाने से पहले टेम्पलेट और लागत पर पड़ने वाले प्रभावों की समीक्षा करें।

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

संकेत मिलने पर समर्थित क्षेत्र चुनें। `AZURE_PRINCIPAL_ID`, जिसे azd उपलब्ध कराता है,
SQL Entra व्यवस्थापक बन जाता है। SQL पासवर्ड प्रमाणीकरण अक्षम है।
प्रोविज़निंग से कंटेनर इमेज का लंबित संदर्भ बनता है; साइट एप्लिकेशन तभी परोसना शुरू करती है
जब `azd deploy` बिल्ड करता है, पुश करता है और उसकी इमेज चुनता है।

यह `postprovision` हुक:

1. एप्लिकेशन इमेज की विशिष्ट टैग वाली स्थानीय कॉपी बनाता है।
2. आपके Azure CLI सत्र से SQL-स्कोप वाला एक्सेस टोकन प्राप्त करता है, जिसमें प्रोविज़न की गई
   सदस्यता का उपयोग होता है।
3. उस टोकन को stdin पर एक अल्पकालिक कंटेनर में भेजता है, **stdin**, कमांड आर्ग्युमेंट में नहीं,
   पर्यावरण फ़ाइल, इमेज लेयर या परिनियोजन आउटपुट में नहीं।
4. बनाता है `dbo.products` और केवल तब पाँच पंक्तियाँ भरता है जब तालिका खाली हो।
5. ऐप की प्रबंधित पहचान के लिए कंटेन्ड डेटाबेस उपयोगकर्ता बनाता है और उसे
   **केवल `dbo.products` पर SELECT की अनुमति देता है**. स्पष्ट SID-आधारित निर्माण से SQL सर्वर पहचान के लिए
   डायरेक्टरी पढ़ने की अनुमतियों की आवश्यकता नहीं पड़ती। `TYPE = E`
   प्रबंधित पहचानों के लिए यह SID पहचान के **क्लाइंट ID**, को एन्कोड करता है,
   ऑब्जेक्ट/प्रिंसिपल ID को नहीं। हुक पढ़ता है `WEB_IDENTITY_CLIENT_ID`; ऐप उसी पहचान का चयन करता है
   के माध्यम से `AZURE_CLIENT_ID`। Azure भूमिका असाइनमेंट के लिए प्रिंसिपल ID सही रहते हैं,
   लेकिन इस SQL SID के लिए उनका उपयोग नहीं किया जाना चाहिए।
6. परमाणु रूप से कमिट करता है, या विफलता पर रोलबैक करता है, फिर अपना कंटेनर और
   विशिष्ट टैग वाली इमेज हटाता है। ट्रांज़ैक्शनल एप्लिकेशन लॉक बूटस्ट्रैप रन को क्रमबद्ध करता है।
   ट्रांज़ैक्शन का स्वामित्व ODBC के पास रहता है (`autocommit=False` और
   `commit()`/`rollback()`); इसके अतिरिक्त स्पष्ट SQL `BEGIN TRANSACTION` नहीं जोड़ा जाता है।
   सफलता तभी लॉग की जाती है जब कमिट और कनेक्शन बंद करने की प्रक्रिया पूरी हो जाती है।

ऐप स्टार्टअप के समय स्कीमा शुरू नहीं करता और डेटा नहीं भरता, तथा उसके पास DDL/लिखने की
अनुमति नहीं है। Gunicorn केवल अनुरोध परोसता है। बूटस्ट्रैप SQL की तैयारी के लिए थोड़ी देर तक पुनः प्रयास करता है।
यदि यह विफल हो, तो अपनी CLI पहचान, SQL Entra व्यवस्थापक और
फ़ायरवॉल पते की जाँच करें, फिर दोबारा प्रयास करें:

```powershell
azd hooks run postprovision
azd deploy
```

हटाने या/एप्लिकेशन पहचान बदलने से मौजूदा SQL उपयोगकर्ता की मैपिंग अपने-आप नहीं बदलती:
बूटस्ट्रैप विफल हो जाता है, ताकि व्यवस्थापक पहले उस उपयोगकर्ता की समीक्षा कर सके।
इस नमूने के पुराने पासवर्ड-आधारित संस्करण से माइग्रेशन के लिए
**नया azd वातावरण**; का उपयोग करना चाहिए; मौजूदा सर्वर के प्रमाणीकरण और उपयोगकर्ताओं को बदलना
एक अलग प्रशासनिक माइग्रेशन है।

## परिनियोजित API की पुष्टि करें

परिनियोजन के बाद नीचे दिए गए एंडपॉइंट कॉल करें। API में ब्राउज़र UI या लिखने वाले
रूट नहीं हैं। खाली तालिका मान्य है; बिना बदलाव वाले डेटाबेस पर आपको पाँच
उत्पाद दिखने चाहिए।

`/health` यह जाँचता है कि ऐप वास्तविक **products तालिका**, से क्वेरी कर सकता है,
सिर्फ़ कनेक्शन खोलना नहीं। इसलिए यह कनेक्शन विफलताओं के साथ-साथ अनुपलब्ध स्कीमा और SELECT की अनुमति न होने का भी पता लगाता है।
।

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

अपेक्षित परिणाम: home 200; health 200 और `status: healthy`; पाँच उत्पाद; Laptop की कीमत
1299.99; मौजूद न होने वाली ID के लिए 404। डेटाबेस विफल होने पर health 503 और query 500 लौटाते हैं,
सामान्य त्रुटियों के साथ, जिनमें कनेक्शन/खाते का विवरण शामिल नहीं होता।

## Azure के बिना स्थानीय सत्यापन

ये कमांड वास्तविक रनटाइम बनाते हैं और मानक-लाइब्रेरी यूनिट टेस्ट चलाते हैं।
परीक्षण SQL कनेक्शन और क्रेडेंशियल का मॉक बनाते हैं, **Flask रूटिंग या प्रतिक्रिया** सीरियलाइज़ेशन का नहीं।
Azure लॉगिन, SQL सेवा, सीक्रेट या टेलीमेट्री गंतव्य की
आवश्यकता नहीं है।

नीचे दिया गया HTTP फ़िक्स्चर स्पष्ट रूप से **मॉक किए गए SQL का उपयोग करता है**: यह Gunicorn और
HTTP अनुबंध की पुष्टि करता है, Azure SQL प्रमाणीकरण या SQL सिंटैक्स की नहीं। परीक्षण फ़ाइलें एप्लिकेशन इमेज से बाहर रखी गई हैं।
।

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

वास्तविक स्थानीय HTTP स्मोक जाँच के लिए, कंटेनर का एक विशिष्ट नाम और उपयोग में न आने वाला पोर्ट चुनें:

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

अनुरोध भेजने से पहले Gunicorn को शुरू होने के लिए थोड़ा समय दें। विफलताएँ जाँचने के लिए,
इमेज को सामान्य रूप से चलाएँ **SQL सेटिंग के बिना**: `/` 200 ही रहता है और `/health`
503 लौटाता है। ऐसा कोई रनटाइम स्विच जानबूझकर नहीं है जो नकली डेटाबेस सक्षम करे।

प्रोविज़निंग किए बिना इन्फ्रास्ट्रक्चर कंपाइल करें:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## वास्तविक SQL के साथ स्थानीय विकास

नेटिव विकास के लिए इंस्टॉल किया हुआ Python 3.15 और Microsoft ODBC Driver 18 उपयोग करें।
जब `AZURE_CLIENT_ID` सेट नहीं होता, तो ऐप आपकी Azure CLI पहचान का उपयोग करता है। Azure
परिनियोजित कंटेनर में इस वेरिएबल को असाइन की गई प्रबंधित पहचान पर सेट करता है।

प्रोविज़न किए गए SQL Entra व्यवस्थापक के रूप में साइन इन करें, या किसी व्यवस्थापक से
उचित डेटाबेस अनुमतियों वाला अलग डेवलपर उपयोगकर्ता बनवाएँ। सुनिश्चित करें कि
डेवलपर फ़ायरवॉल नियम आपके मौजूदा आउटबाउंड पते से मेल खाता हो।

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` एक संदर्भ है, **अपने-आप लोड नहीं होता**. ऐप एक
एन्क्रिप्टेड कनेक्शन स्ट्रिंग अलग होस्टनाम/और डेटाबेस सेटिंग से बनाता है तथा
हर कनेक्शन के लिए नया Entra एक्सेस टोकन देता है। ODBC पूलिंग अक्षम है, ताकि
बंद किए गए टोकन-प्रमाणित कनेक्शन अनपेक्षित रूप से दोबारा उपयोग न हों।

## निगरानी और समस्या-निवारण

एप्लिकेशन उपयोग करता है **Microsoft OpenTelemetry Distro**, जिसकी अब नए Python इंस्ट्रूमेंटेशन और OpenCensus माइग्रेशन के लिए
Microsoft Learn अनुशंसा करता है।
यह Flask से पहले आरंभ होता है और केवल नामित `database_app` लॉगर चुनता है।
Application Insights सेटिंग इन्फ्रास्ट्रक्चर के माध्यम से दी जाती हैं;
कनेक्शन स्ट्रिंग कमिट नहीं की जाती और परिनियोजन आउटपुट में प्रिंट नहीं की जाती।

जब
`APPLICATIONINSIGHTS_CONNECTION_STRING` मौजूद हो, तो Flask अनुरोधों की स्वचालित टेलीमेट्री और नामित एप्लिकेशन लॉग सक्षम होते हैं। यह **नहीं** कॉन्फ़िगर करता
SQL ऑडिटिंग, SQL डिपेंडेंसी स्पैन, अलर्ट या निजी नेटवर्किंग को। स्थानीय परीक्षण
टेलीमेट्री अक्षम रखते हैं। एक ही प्रक्रिया में Microsoft और Azure Monitor दोनों
Distro आरंभ न करें, और App Service की डुप्लिकेट ऑटो-इंस्ट्रूमेंटेशन सक्षम न करें।

अनुरोधों के बाद, डेटा आने में लगने वाली देरी को ध्यान में रखते हुए Application Insights Logs देखें:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **इमेज परिनियोजन विफल:** azd संस्करण, Docker, ACR एंडपॉइंट आउटपुट और रजिस्ट्री भूमिका असाइनमेंट के लागू होने की जाँच करें। लागू होने के बाद `azd deploy` दोबारा प्रयास करें; रजिस्ट्री एडमिन पासवर्ड सक्षम न करें।
• **ODBC त्रुटियाँ:** इमेज में Driver 18 इंस्टॉल है और `libgssapi-krb5-2`। नेटिव विकास के लिए भी यही समर्थित ड्राइवर चाहिए; केवल pyodbc इंस्टॉल करना पर्याप्त नहीं है।
• **बूटस्ट्रैप विफल:** पुष्टि करें कि CLI पहचान और सदस्यता azd से मेल खाते हैं, जाँचें `SQL_CLIENT_IP`, फिर हुक दोबारा चलाएँ। हुक जानबूझकर क्रेडेंशियल से जुड़ी कच्ची/ड्राइवर अपवादों को छिपाता है।
  विफलताओं में केवल SQLSTATE और संख्यात्मक SQL त्रुटि कोड दिए जाते हैं, ड्राइवर का
  संदेश कभी नहीं। SQLSTATE `42000` और SQL कोड `40615` SQL फ़ायरवॉल द्वारा अस्वीकृति दर्शाते हैं।
  प्रॉक्सी के माध्यम से ऐक्सेस की गई HTTPS echo-IP सेवा अलग सार्वजनिक
  IP बता सकती है, जो SQL/TDS कनेक्शन के लिए उपयोग किए गए आउटबाउंड पते से अलग हो। वास्तविक
  SQL क्लाइंट के बाहर जाने वाले पते की निजी तौर पर पुष्टि करें और केवल उसी सटीक IPv4 पते को अनुमति दें;
  समस्या-निवारण के लिए फ़ायरवॉल को सभी क्लाइंट पतों तक कभी न खोलें।
• **Health 503:** स्कीमा, कंटेन्ड उपयोगकर्ता SID, SELECT अनुमति और SQL फ़ायरवॉल जाँचें। कनेक्शन त्रुटि से बचने के लिए TLS सत्यापन कभी अक्षम न करें।
  रनटाइम लॉग में केवल SQLSTATE और संख्यात्मक SQL कोड होते हैं। लॉगिन विफलताओं के लिए,
  पुष्टि करें कि SQL SID चुनी गई प्रबंधित पहचान के **क्लाइंट ID**.
  को एन्कोड करता है। बूटस्ट्रैप जानबूझकर अलग SID वाले मौजूदा उपयोगकर्ता को अस्वीकार करता है;
  व्यवस्थापक को उस नमूना उपयोगकर्ता की समीक्षा करके उसे फिर से बनाना होगा, न कि चुपचाप
  उसकी मैपिंग बदलनी होगी।
• **स्कीमा में बदलाव:** प्रशासनिक बूटस्ट्रैप/माइग्रेशन अपडेट करें और हुक फिर से चलाएँ। `azd deploy` अकेले स्कीमा बदलने में सक्षम नहीं है।

## अभ्यास, लागत और सफ़ाई

किसी अनुपलब्ध उत्पाद ID को आज़माएँ, फिर व्यवस्थापक के रूप में SQL Query
Editor के माध्यम से किसी उत्पाद की कीमत शून्य पर सेट करें। `/products/1` को यह लौटाना चाहिए `0.0`, न कि `null`.
इसके बाद मूल कीमत बहाल करें। उत्पादन डेटा पर अभ्यास न करें।

B1 App Service, Basic SQL और Basic ACR पर लगातार शुल्क लगता है; Log Analytics
डेटा ग्रहण और संग्रहण से अतिरिक्त लागत आ सकती है। वेब ऐप रोकने से App Service
प्लान के शुल्क नहीं रुकते। देखें [मूल्य निर्धारण कैलकुलेटर](https://azure.microsoft.com/pricing/calculator/).

**प्रशिक्षण के लिए किए गए सरलीकरण:** SQL सार्वजनिक नेटवर्किंग सक्षम है। `AllowAzureServices`
Azure से आने वाले ऐसे ट्रैफ़िक की अनुमति देता है जो अन्य ग्राहकों की सदस्यताओं से आता है, साथ ही
इस ऐप से भी; फिर भी Entra प्राधिकरण लागू रहता है। `DeveloperBootstrap` आपके दिए गए
एक IP की अनुमति देता है और यह नियम बना रहता है, ताकि बूटस्ट्रैप दोबारा चलाने पर/स्थानीय विकास काम करे।
ज़रूरत न रहने पर उस नियम को हटाएँ, या azd से पूरा नमूना हटाएँ।
उत्पादन के लिए API प्रमाणीकरण, निजी/स्कोप वाला नेटवर्किंग, औपचारिक
माइग्रेशन, ऑब्ज़र्वेबिलिटी समीक्षा, बैकअप/और रिकवरी परीक्षण तथा निर्भरता अपडेट भी आवश्यक हैं।

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

हटाने के संकेत की समीक्षा करें और केवल नमूने के समर्पित संसाधन हटाएँ।
अपनी स्थानीय परीक्षण इमेज को इससे हटाएँ `docker image rm database-app:local`.

## आधिकारिक संदर्भ

कार्यान्वयन की इन स्रोतों के आधार पर समीक्षा की गई थी: **2026-12-10**.
क्लाउड परिनियोजन, Entra प्रमाणीकरण/अनुमतियों और टेलीमेट्री डेटा ग्रहण की पुष्टि के लिए अब भी
वास्तविक सदस्यता आवश्यक है; स्थानीय मॉक इनकी पुष्टि नहीं करते।

• [Python की स्थिर रिलीज़](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: Python सेटअप](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Microsoft OpenTelemetry Distro स्रोत](https://github.com/microsoft/opentelemetry-distro-python)
• [azd के साथ App Service कंटेनर](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [azd हुक](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [Linux पर ODBC Driver 18](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [ODBC Entra एक्सेस टोकन](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [SID और TYPE के साथ CREATE USER](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Azure SQL Entra कॉन्फ़िगरेशन](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[कंटेनर के उदाहरण](../../../../examples/container-app) · [पाठ्यक्रम का मुखपृष्ठ](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->