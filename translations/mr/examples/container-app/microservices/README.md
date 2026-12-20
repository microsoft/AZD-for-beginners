# दोन-सेवा मायक्रोसर्व्हिसेस — Azure कंटेनर अॅप्स

**पातळी:** मध्यम · **वेळ:** सेटअपसहित ४५–६० मिनिटे

हा शिक्षण नमुना **Node.js API Gateway** आणि **फक्त-वाचण्यायोग्य Python उत्पादन सेवा** अमलात आणतो.
स्रोत, Dockerfiles, Bicep, आणि azd कॉन्फिगरेशन यांचा समावेश आहे.
हा उत्पादनासाठी पूर्ण तयार प्रणाली नाही.

## आपण काय शिकाल

- दोन सेवा स्वतंत्रपणे तैनात करा.
- अंतर्गत बॅकएंड FQDN वापरा HTTPS वर.
- यशस्वी, न सापडलेले, आणि अनुपलब्ध-सेवा प्रतिक्रिया सत्यापित करा.
- टेलिमेट्री आणि स्वतंत्र स्केलिंग मर्यादा समजून घ्या.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

उत्पादन कॅटलॉगमध्ये मेमरीमध्ये पाच निश्चित उत्पादने असतात. **कोणतेही POST,
PUT, किंवा DELETE हँडलर्स नाहीत**, डेटाबेस, सर्व्हिस बस, ऑर्डर/यूजर/नोटिफिकेशन सेवा,
C#, किंवा Go कोड नाही. ते भविष्यातील विकास कल्पना आहेत, समाविष्ट वैशिष्ट्ये नाहीत.
गेटवे वापरकर्त्यांचे प्रमाणीकरण करत नाही; अंतर्गत इनग्रेस हे
अनुप्रयोग अधिकृततेचे पर्याय नाही.

## पूर्वस्थिती

प्रथम [एकल Flask API](../../../../../examples/container-app/simple-flask-api) पूर्ण करा.
सध्याची स्थिर azd आवृत्ती स्थापित करा (2026-12-10 रोजी सत्यापित केलेली आवृत्ती: 1.40.1), Azure CLI,
आणि डेमन चालू असलेले Docker. तुम्हाला Azure सदस्यता, संसाधन
निर्मिती आणि भूमिका-नियुक्तीच्या परवानग्या, तसेच Container Apps साठी प्रादेशिक कोटा आवश्यक आहे.

```bash
azd version
az version
docker info
azd auth login
az login
```

दोन्ही CLI टूल्समध्ये एकसारखी सदस्यता वापरा. खालील आदेश Bash वापरतात.

## तैनाती आणि पडताळणी

रेपॉजिटरी रूटमधून:

```bash
cd examples/container-app/microservices
azd env new microservices-demo
azd up
GATEWAY_URL=$(azd env get-value API_GATEWAY_URL)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
GATEWAY_NAME=$(azd env get-value API_GATEWAY_NAME)
PRODUCT_NAME=$(azd env get-value PRODUCT_SERVICE_NAME)

curl --fail-with-body "${GATEWAY_URL}/health"
curl --fail-with-body "${GATEWAY_URL}/api/products"
curl --fail-with-body "${GATEWAY_URL}/api/products/1"
curl -i "${GATEWAY_URL}/api/products/999"
```

**यश:** health 200; list 200 सह **पाच** उत्पादने; उत्पादन 1 एक लॅपटॉप आहे
ज्याची किंमत 999.99 आहे आणि साठा 50 आहे; अज्ञात उत्पादन 404 परत करते.
वर्णने प्रतिसादांमध्ये समाविष्ट आहेत; टाइमस्टॅम्प वेगवेगळे असतात.

प्रारंभिक पुरवठा हे सार्वजनिक hello-world इमेजेस पोर्ट 80 वर वापरतो त्यामुळे ते रिकामा रजिस्ट्रीतून अस्तित्वात नसलेले इमेजेस डाउनलोड करण्याचा प्रयत्न करत नाहीत.
सेवा-विशिष्ट Bicep मॉड्यूल्स
आणि पॅरामीटर फाइल्स त्यांना तयार केलेल्या प्रतिमा आणि अ‍ॅप पोर्ट्स/प्रोब्स सह बदलतात
`azd deploy` दरम्यान. मुख्य पॅरामीटर्स प्रकाशित प्रतिमा नावे नंतरच्या पुरवठ्यासाठी टिकवून ठेवतात.

एकत्रीकरणासाठी, मुख्य इनपुट्स असेच राहतात `environmentName`, `location`,
`apiGatewayImage`, आणि `productServiceImage`. प्रतिमेची मूल्ये खालील घटकांशी जोडली जातात:
`SERVICE_API_GATEWAY_IMAGE_NAME` आणि `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
सेवा पॅरामीटर्स `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, आणि `PRODUCT_SERVICE_HOST` आउटपुट्स वापरतात.
आहे `AZURE_CONTAINER_REGISTRY_ENDPOINT`; सार्वजनिक पडताळणी एंडपॉइंट आहे
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` आंतरिक HTTPS URL आहे.
वापरकर्त्याने दिलेली कोणतीही नवीन क्रेडेन्शियल्स किंवा प्रोव्हिजनिंग पॅरामीटर्स नाहीत.

## सेवा आणि नेटवर्किंग

| सेवा | एक्सपोज केलेले एंडपॉइंट्स | डीफॉल्ट संसाधने |
|---|---|---|
| गेटवे | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 प्रतिकृती |
| उत्पादन | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, 1 GiB, 1–10 प्रतिकृती |

उत्पादन प्रवेशद्वारात `external: false` आणि `allowInsecure: false` आहेत. बिसेप इंजेक्ट करतो
गेटवेमध्ये `PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>`. HTTP असेल
पुनर्निर्देशित करा; HTTPS कॉन्फिगर केलेल्या इन्ग्रेसशी जुळते. एक लहान DNS नाव
**प्रत्यक्ष कंटेनर ऍप नावाशी** जुळले पाहिजे, लॉजिकल सेवा की `product-service` शी नाही.
आपल्या लॅपटॉपवरून थेट अंतर्गत URL कॉल करण्याचा प्रयत्न करू नका.

गेटवेकडे उत्पादन कॉल्ससाठी पाच सेकंदांची टाइमआउट मर्यादा आहे. उत्पादन IDs नसल्यास
ते 404 म्हणून पुढे पाठवले जातात; ट्रान्सपोर्टमधील अपयश/आणि इतर बॅकएंडमधील अपयश 503 परत करतात. Gateway
`/health` फक्त Gateway तपासतो, बॅकएंडची उपलब्धता नाही.
प्रतिसादांमध्ये बॅकएंडचे पत्ते किंवा अपवादांचा तपशील दिला जात नाही. सदोष JSON
मुळे 400 मिळतो, खूप मोठ्या JSON बॉडीमुळे 413 मिळतो आणि अज्ञात मार्गांसाठी JSON 404 मिळतो.

## फायली आणि संरचना

```text
azure.yaml
infra/main.bicep
infra/main.parameters.json
infra/abbreviations.json
infra/core/container-apps-environment.bicep
infra/core/monitor.bicep
infra/app/api-gateway.bicep
infra/app/api-gateway.parameters.json
infra/app/product-service.bicep
infra/app/product-service.parameters.json
src/api-gateway/{app.js,app.test.js,telemetry.test.js,package.json,package-lock.json,Dockerfile}
src/product-service/{main.py,requirements.txt,Dockerfile}
```

स्केलिंग, CPU/मेमरी, पोर्ट्स, आणि प्रॉब्स `infra/app/*.bicep` मध्ये सेट केल्या जातात. त्या
फायली बदला आणि इन्फ्रास्ट्रक्चर लागू करण्यासाठी आणि पुन्हा तैनात करण्यासाठी `azd up` चालवा. तिथे नाही
या नमुन्यातील `GATEWAY_MAX_REPLICAS` पर्यावरण-चरणबिंदू पॅरामीटर.

फक्त कोड-विषयक बदलांसाठी:

```bash
azd deploy product-service
azd deploy api-gateway
```

Node image मध्ये Node 26 LTS वापरले आहे; Python image मध्ये Python 3.15 वापरले आहे, जे पूर्ण करते
Microsoft OpenTelemetry 1.6.0 ची `Python >=3.10` आवश्यकता. दोन्ही non-root users म्हणून चालतात आणि bind करतात
`0.0.0.0`. Ingress/probes पोर्ट 8080 वापरतात (gateway) आणि 8000 (product)अनुक्रमे.
खासगी image pulls साठी registry-scoped स्वतंत्र managed identities वापरल्या जातात `AcrPull`,
registry admin passwords नाहीत. Registry admin खाते disabled आहे.

स्रोत रिग्रेशन चाचण्यांसाठी, स्थानिक पातळीवर Python 3.15 आणि Node.js 26.12.1 किंवा त्यानंतरची 26.x आवृत्ती वापरा:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

अपेक्षित: उत्पादनाच्या सहा चाचण्या आणि Node चाचण्यांचे आठ निकाल यशस्वी होतात. Gateway चाचण्या
स्थानिक चाचणी बॅकएंड वापरून timeout, disconnection, backend 500,
404, अवैध IDs, malformed JSON आणि आकारमर्यादेपेक्षा मोठ्या इनपुटची चाचणी करतात. त्यांना Azure
credentials लागत नाहीत. सक्षम केलेल्या telemetry regressions मध्येही नव्या
processes मध्ये वास्तविक SDKs ची चाचणी केली जाते; Azure कडे पाठवण्याऐवजी spans स्थानिकरित्या कॅप्चर केले जातात.
पहा [आवृत्ती आणि HTTP चाचणी मार्गदर्शक](../README.md#versions-and-local-regression-checks)
अचूक स्थिर releases, अधिकृत sources आणि पर्यायी package-mirror build arguments साठी.

## Docker सह स्थानिक विकास

या उदाहरण डिरेक्टरीमधून चालवा. वापरकर्त्याद्वारा परिभाषित नेटवर्क वापरा, **नाही `localhost`
एका कंटेनरमधून दुसऱ्या पर्यंत पोहोचण्यासाठी**:

```bash
docker network create azd-microservices-demo
docker build -t local-product ./src/product-service
docker build -t local-gateway ./src/api-gateway
docker run -d --name azd-product --network azd-microservices-demo \
  -p 127.0.0.1:8001:8000 local-product
docker run -d --name azd-gateway --network azd-microservices-demo \
  -p 127.0.0.1:8080:8080 -e PRODUCT_SERVICE_URL=http://azd-product:8000 local-gateway
curl --fail-with-body http://localhost:8080/api/products
```

अपेक्षित: पाच उत्पादने. HTTP फक्त या स्थानिक Docker नेटवर्कसाठी वापरला जातो.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## देखरेख

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` पोर्टल दृश्य उघडते; टर्मिनल लॉग प्रवाहित करत नाही.
Node SDK सुरू झाला पाहिजे **Express आणि Axios लोड होण्यापूर्वी**. Application
Insights 3.17.1 तपासलेल्या Node.js 26.15.0 रनटाइमला समर्थन देते (त्याच्या Node 26 इंजिनची
व्याप्ती आहे `^26.12.1`). npm overrides जाणीवपूर्वक त्याचा exporter या आवृत्तीवर ठेवतात
`1.0.0-beta.47`, जे Azure Monitor 1.21.0 च्या dependency शी जुळते, आणि OpenTelemetry API
या आवृत्तीवर `1.9.1`, SDK 2.x च्या peer range मध्ये. Exporter `beta.48` SDK 3.x dependencies आणतो;
या dependency graph मध्ये API च्या दोन्ही पिढ्यांना परवानगी दिल्यामुळे registration
त्रुटी आणि no-op tracer provider निर्माण झाला. सक्षम केलेल्या telemetry regression चाचणीत
SDK चे अद्यतन यशस्वी होईपर्यंत या compatibility मर्यादा कायम ठेवा.
HTTP instrumentation override `@opentelemetry/instrumentation-http` ची आवृत्ती
`0.222.0` वर निश्चित करते, याचे निराकरण करण्यासाठी [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
या release मध्ये स्वाक्षरी केलेल्या URL
credentials यांसारखे ज्ञात संवेदनशील query parameters येणाऱ्या request spans मधून लपवले जातात. telemetry regression चाचणी ही
लपवण्याची प्रक्रिया तपासते आणि असंवेदनशील query parameters जसेच्या तसे ठेवते.

Node SDK गेटवे विनंत्या गोळा करतो/अवलंबने. Python समर्थित
`microsoft-opentelemetry` distro वापरते, निवृत्त OpenCensus नाही. Flask तयार करण्यापूर्वी,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
स्वयंचलित Flask विनंती इन्स्ट्रुमेंटेशन आणि समर्थित अवलंबन
इन्स्ट्रुमेंटेशन आणि अॅप्लिकेशन लॉग कॉन्फिगर करते. आयात करा `Flask` **नंतर** त्या कॉलनंतर: तो
इन्स्ट्रुमेंटर बदलतो `flask.Flask`, त्यामुळे आधीचा `from flask import Flask`
लॉगिंग आणि HTTP अवलंबने कार्य करत असली तरीही इन्स्ट्रुमेंट न केलेला वर्ग कायम ठेवतो.
distro वाचते
`APPLICATIONINSIGHTS_CONNECTION_STRING` पर्यावरणातून, एक
Container Apps सिक्रेट म्हणून Bicep द्वारे इंजेक्ट केलेले. ते मूल्य
अनुपस्थित असते, त्यामुळे स्थानिक चाचण्या ऑफलाइन चालतात. Node आणि Python इन्स्ट्रुमेंटेशनने
मानक trace context पुढे पाठवावा; Azure ingestion आणि cross-service correlation
यांसाठी अजूनही deployment verification आवश्यक आहे.

येणाऱ्या HTTP SERVER spans ने नोंदवले पाहिजेत `requests`; बाहेर जाणाऱ्या HTTP CLIENT
spans नोंदवतात `dependencies`. Python `logger.info` संदेश नोंदवतात `traces`,
नाही `requests`, मजकुरात “Request” म्हटलेले असले तरी. Gateway `console.log`
संदेश stdout लॉग म्हणूनच राहतात; console telemetry सक्षम केलेले नाही. Sampling आणि
ingestion मधील विलंबामुळे या तक्त्यांमधील पंक्तींची संख्या समान असेलच असे नाही.
सेट न केलेला runtime `OTEL_SERVICE_NAME` यामुळे यासारखी पर्यायी भूमिका मिळते
`unknown_service:python3.15`; एवढ्यावरून request tracing बिघडले आहे असा अर्थ होत नाही.
हा runtime variable सध्या Bicep द्वारे inject केलेला नाही किंवा azd env मधून मॅप केलेला नाही.

Application Insights Logs मध्ये, विनंत्या तयार करा आणि तपासा:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Python अनुप्रयोग संदेशांसाठी:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

ग्रहण विलंब आणि नमुने घेण्याची परवानगी द्या; नेमक्या विनंतीची संख्या किंवा खात्रीशीर विलंब अपेक्षा करू नका.
कोणतीही सानुकूल संदेश किंवा डॅशबोर्ड तयार केलेले नाहीत.

## व्यावहारिक सराव

### सराव 1: कॅटलॉगमध्ये बदल करा

**प्रारंभ बिंदू:** `src/product-service/main.py`.
**उद्दिष्ट:** स्वतंत्र सेवा तैनातीची पडताळणी करा.
निश्चित `products` यादीत लैपटॉपचा साठा 50 वरून 49 मध्ये बदला,
`azd deploy product-service` चालवा, नंतर `${GATEWAY_URL}/api/products/1` अनुरोध करा.

**यशस्वी निकष / उपाय:** HTTP 200 सह `"stock":49`. 50 पुन्हा स्थापित करा आणि परत तैनात करा.
**सामान्य समस्या:** कॅटलॉगची मालकी असलेल्या सेवेऐवजी गेटवे संपादित करणे.
हे स्रोत डेटा बदलते, शाश्वत साठा डेटाबेस नाही.

### व्यायाम 2: प्रतिकृती संरचना तपासा

**सुरवातीचा बिंदू:** `infra/app/product-service.bicep`.
**उद्दिष्ट:** ऑटोस्केलिंगशिवाय पायाभूत सुविधा बदल निरीक्षण करा.
`minReplicas: 1` चे `minReplicas: 2` मध्ये बदल करा, `azd up` चालवा, नंतर:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**यशस्वी निकषः** कॉन्फिगर केलेले किमान 2 आहे आणि कमाल 10 राहते.
किमान 1 पुनर्संचयित करा आणि `azd up` चालवा.
**सामान्य समस्या:** फक्त `azd deploy` सादृश्य न वापरलेल्या साझा
इन्फ्रास्ट्रक्चरवर बदल लागू करत नाही. अपयश सिम्युलेशन म्हणून `maxReplicas` शून्य करू नका.
हे कॉन्फिगरेशनची पडताळणी करते, लोड-टेस्ट किंवा हमी instantaneous रेप्लिका संख्या नाही.

### व्यायाम 3: उपलब्ध नसलेल्या सेवा स्थानिकरित्या हाताळणे तपासा

**सुरुवातीची अवस्था:** वरील दोन्ही स्थानिक Docker कंटेनर चालू आहेत.
**ध्येय:** मागणीत उत्पादन नसल्यामुळे होणाऱ्या बॅकएंड अपयशामध्ये फरक दाखवा.
फक्त उत्पादन कंटेनर बंद करा:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**यशस्वी निकषः** बंद असताना, गेटवे 503 परत करतो
`"error":"Product service unavailable"` सह; पुनःसुरू केल्यानंतर, यादी 200 परत करते.
आवश्यक असल्यास लहान स्टार्टअप विलंबानंतर पुनःप्रयत्न करा.
**सामान्य समस्या:** गेटवे थांबवणे वेगळे अपयश तपासते (कोणताही HTTP प्रतिसाद नाही).

## खर्च व उत्पादनातील तटस्थता

डीफॉल्ट किमान रेप्लिका संगणन चालू ठेवतात. नोंदणी आणि देखरेख देखील खर्च करतो.
$50/महिना एकूण प्रमाणित निश्चित नाही: प्रादेशिक CPU/मेमरी,
रेप्लिका तास, विनंत्या, नोंदणी आणि लॉग ठेवण्याचा अंदाज घ्या.
[Azure किंमत गणक](https://azure.microsoft.com/pricing/calculator/).
शिक्षण साधने तत्परतेने हटवा.

उत्पादन-स्तरीय कामात प्रमाणीकरण/आणि अधिकारनियंत्रण, मर्यादित व्याप्तीच्या व्यवस्थापित ओळखी,
टिकाऊ डेटा, इनपुट/आणि प्रतिसादाचे प्रमाणीकरण, निरीक्षणक्षमतेची पडताळणी,
लोड/आणि अपयश चाचणी, CI/CD, सूचना, आणि पुनर्प्राप्ती प्रक्रिया. ऑर्डर जोडणे
सेवा, रांग किंवा डेटाबेस ही स्वतंत्र अंमलबजावणीची बाब आहे; हे पूर्ण झालेले
सरावाचे काम किंवा येथे आधीपासून उपलब्ध असलेले वैशिष्ट्य नाही.

## समस्या निवारण आणि साफसफाई

- **पहिल्या प्रोव्हिजनिंगदरम्यान इमेज सापडली नाही:** बूटस्ट्रॅपने सार्वजनिक इमेज वापरावी;
  मुख्य इमेज पॅरामीटरची डीफॉल्ट मूल्ये आणि डिप्लॉयमेंट मॉड्यूल मॅपिंग तपासा.
- **503 उत्पादने:** उत्पादनांचे लॉग, इमेजची आवृत्ती आणि इंजेक्ट केलेली अंतर्गत HTTPS URL तपासा.
- **404 अनपेक्षित मार्ग:** उत्पादन API फक्त-वाचनीय आहे; अस्तित्वात नसलेला CRUD हँडलर नव्हे, तर रूट तपासा.
- **टेलीमेट्री नाही:** रनटाइम कनेक्शन स्ट्रिंग उघड न करता तपासा आणि
  डेटा इनजेस्ट होण्यासाठी वेळ द्या. कनेक्शन-स्ट्रिंग एन्व्हायर्नमेंट व्हेरिएबल
  स्टार्टअपपूर्वी उपलब्ध असल्याची खात्री करा; स्थानिक रनमध्ये टेलीमेट्री जाणीवपूर्वक अक्षम ठेवली जाते.
  फ्रेमवर्क इम्पोर्ट करण्यापूर्वी SDK स्टार्टअप ठेवा आणि कमिट केलेली लॉकफाइल स्थापित करा
  यासह `npm ci`; OpenTelemetry API च्या वेगवेगळ्या पिढ्या एकत्र वापरल्यास
  Node provider शांतपणे अक्षम होऊ शकतो. केवळ ट्रेस लॉग केल्याने Flask रिक्वेस्ट इन्स्ट्रुमेंटेशन सिद्ध होत नाही.

या नमुना डिरेक्टरीमधून:

```bash
azd down
```

हटविण्याच्या सूचना पुनरावलोकन करा आणि समर्पित संसाधन गट हटविला गेला आहे याची खात्री करा.

[मागील: Flask API](../../../../../examples/container-app/simple-flask-api) · [पुढील: डेटाबेस अॅप](../../../../../examples/database-app) ·
[AI विकास](../../../docs/chapter-02-ai-development/README.md) ·
[कोर्स होम](../../../README.md) · [समस्या नोंदवा](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->