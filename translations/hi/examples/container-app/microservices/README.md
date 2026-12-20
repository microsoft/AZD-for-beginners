# दो-सेवा माइक्रोसर्विसेज़ — Azure Container Apps

**स्तर:** मध्यम · **समय:** सेटअप सहित 45–60 मिनट

इस शिक्षण नमूने में एक **Node.js API Gateway** और एक **केवल-पठन Python
Product Service**. इसमें स्रोत, Dockerfiles, Bicep और azd कॉन्फ़िगरेशन शामिल हैं।
यह उत्पादन के लिए कठोर बनाया गया सिस्टम नहीं है।

## आप क्या सीखेंगे

- दो सेवाओं को स्वतंत्र रूप से डिप्लॉय करें।
- HTTPS पर आंतरिक बैकएंड FQDN का उपयोग करें।
- सफलता, न मिलने और अनुपलब्ध सेवा के प्रतिसादों की पुष्टि करें।
- टेलीमेट्री और स्वतंत्र स्केलिंग सीमाओं को समझें।

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

उत्पाद कैटलॉग में मेमोरी में पाँच नियत उत्पाद हैं। इसमें **कोई POST,
PUT या DELETE हैंडलर नहीं हैं**, डेटाबेस, Service Bus, ऑर्डर/उपयोगकर्ता/अधिसूचना सेवा,
C#या Go कोड नहीं है। ये भविष्य के विकास के विचार हैं, शामिल सुविधाएँ नहीं।
गेटवे उपयोगकर्ताओं को प्रमाणित नहीं करता; आंतरिक इनग्रेस,
एप्लिकेशन प्राधिकरण का विकल्प नहीं है।

## आवश्यकताएँ

पहले [एकल Flask API](../../../../../examples/container-app/simple-flask-api) पूरा करें।
वर्तमान स्थिर azd (इंस्टॉल करें)(2026-12-10 को मान्य रिलीज़: 1.40.1), Azure CLI,
और डेमन चालू होने के साथ Docker। आपको Azure सदस्यता, संसाधन
बनाने और भूमिका असाइन करने की अनुमतियाँ, और Container Apps क्षेत्रीय कोटा चाहिए।

```bash
azd version
az version
docker info
azd auth login
az login
```

दोनों CLI टूल में एक ही सदस्यता का उपयोग करें। नीचे दिए गए कमांड Bash का उपयोग करते हैं।

## डिप्लॉय करें और सत्यापित करें

रिपॉज़िटरी के रूट से:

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

**सफलता:** हेल्थ 200; सूची 200, जिसमें **पाँच** उत्पाद हों; उत्पाद 1 का नाम Laptop है,
कीमत 999.99 और स्टॉक 50 है; अज्ञात उत्पाद 404 लौटाता है।
प्रतिसादों में विवरण शामिल होते हैं; टाइमस्टैम्प बदलते रहते हैं।

शुरुआती प्रावधान में पोर्ट 80 पर सार्वजनिक hello-world इमेज इस्तेमाल होती हैं, ताकि यह
खाली रजिस्ट्री से ऐसी इमेज पुल करने की कोशिश न करे जो मौजूद नहीं हैं। सेवा-विशिष्ट Bicep मॉड्यूल
और पैरामीटर फ़ाइलें उन्हें बिल्ड की गई इमेज और ऐप पोर्ट से/बदलती हैं
`azd deploy`। मुख्य पैरामीटर बाद के प्रावधान के लिए प्रकाशित इमेज नाम बनाए रखते हैं।

इंटीग्रेशन के लिए, मुख्य इनपुट बने रहते हैं `environmentName`, `location`,
`apiGatewayImage`और `productServiceImage`। इमेज मान इनसे जुड़ते हैं
`SERVICE_API_GATEWAY_IMAGE_NAME` और `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
सेवा पैरामीटर इनका उपयोग करते हैं `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`और `PRODUCT_SERVICE_HOST` आउटपुट। रजिस्ट्री एंडपॉइंट
यह `AZURE_CONTAINER_REGISTRY_ENDPOINT`है; सार्वजनिक सत्यापन एंडपॉइंट
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` एक आंतरिक HTTPS URL है।
उपयोगकर्ता द्वारा दिए जाने वाले कोई नए क्रेडेंशियल या प्रावधान पैरामीटर नहीं हैं।

## सेवाएँ और नेटवर्किंग

| सेवा | उपलब्ध एंडपॉइंट | डिफ़ॉल्ट संसाधन |
|---|---|---|
| Gateway | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 प्रतिकृतियाँ |
| Product | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, 1 GiB, 1–10 प्रतिकृतियाँ |

Product इनग्रेस में `external: false` और `allowInsecure: false`हैं। Bicep इसे इंजेक्ट करता है
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` गेटवे में। HTTP
रीडायरेक्ट करेगा; HTTPS कॉन्फ़िगर किए गए इनग्रेस से मेल खाता है। छोटा DNS नाम
**वास्तविक Container App नाम**, से मेल खाना चाहिए, तार्किक सेवा कुंजी से नहीं `product-service`.
अपने लैपटॉप से सीधे आंतरिक URL पर कॉल करने की कोशिश न करें।

गेटवे के पास उत्पाद कॉल के लिए पाँच सेकंड का टाइमआउट है। अनुपलब्ध उत्पाद ID
404 के रूप में आगे भेजी जाती हैं; ट्रांसपोर्ट विफलताएँ/और अन्य बैकएंड विफलताएँ 503 लौटाती हैं। गेटवे
`/health` केवल गेटवे की जाँच करता है, बैकएंड की उपलब्धता की नहीं।
प्रतिसादों में बैकएंड पते या अपवाद का विवरण नहीं दिखाया जाता। अमान्य JSON
400 लौटाता है, बहुत बड़ा JSON बॉडी 413 लौटाता है, और अज्ञात रूट JSON 404 लौटाते हैं।

## फ़ाइलें और कॉन्फ़िगरेशन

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

स्केलिंग, CPU/मेमोरी, पोर्ट और प्रोब सेट किए जाते हैं `infra/app/*.bicep`में। उन
फ़ाइलों को बदलें और चलाएँ `azd up` इन्फ्रास्ट्रक्चर लागू करने और फिर से डिप्लॉय करने के लिए। इस नमूने में कोई
`GATEWAY_MAX_REPLICAS` एनवायरनमेंट-वैरिएबल पैरामीटर नहीं है।

केवल कोड में बदलाव के लिए:

```bash
azd deploy product-service
azd deploy api-gateway
```

Node इमेज Node 26 LTS का उपयोग करती है; Python इमेज Python 3.15 का उपयोग करती है, जो
Microsoft OpenTelemetry 1.6.0 की `Python >=3.10` आवश्यकता पूरी करती है। दोनों नॉन-रूट उपयोगकर्ताओं के रूप में चलते हैं और बाइंड होते हैं
`0.0.0.0`पर। इनग्रेस/प्रोब क्रमशः पोर्ट 8080 (गेटवे) और 8000 (प्रोडक्ट)का उपयोग करते हैं।
निजी इमेज पुल करने के लिए अलग-अलग मैनेज्ड आइडेंटिटी का उपयोग होता है, जिनका दायरा रजिस्ट्री तक सीमित है, `AcrPull`,
रजिस्ट्री एडमिन पासवर्ड का नहीं। रजिस्ट्री एडमिन खाता अक्षम है।

स्रोत रिग्रेशन टेस्ट के लिए, स्थानीय रूप से Python 3.15 और Node.js 26.12.1 या नया 26.x उपयोग करें:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

अपेक्षित परिणाम: छह उत्पाद टेस्ट और Node के आठ टेस्ट परिणाम सफल होते हैं। गेटवे टेस्ट
एक स्थानीय टेस्ट बैकएंड की जाँच करते हैं, जिसमें टाइमआउट, डिस्कनेक्शन, बैकएंड 500,
404, अमान्य ID, अमान्य JSON और बहुत बड़ा इनपुट शामिल है। इन्हें Azure
क्रेडेंशियल की ज़रूरत नहीं होती। सक्षम-टेलीमेट्री रिग्रेशन भी नए
प्रोसेस में वास्तविक SDK की जाँच करते हैं और Azure पर भेजने के बजाय स्थानीय रूप से स्पैन कैप्चर करते हैं।
सटीक स्थिर रिलीज़, आधिकारिक स्रोत और वैकल्पिक पैकेज-मिरर बिल्ड आर्ग्युमेंट के लिए [वर्ज़न और HTTP टेस्ट गाइड](../README.md#versions-and-local-regression-checks)
देखें।

## Docker के साथ स्थानीय विकास

इस उदाहरण डायरेक्टरी से चलाएँ। उपयोगकर्ता-निर्धारित नेटवर्क का उपयोग करें, **न कि `localhost`
एक कंटेनर से दूसरे तक पहुँचने के लिए**:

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

अपेक्षित परिणाम: पाँच उत्पाद। HTTP का उपयोग केवल इस स्थानीय Docker नेटवर्क के लिए होता है।

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## निगरानी

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` पोर्टल का दृश्य खोलता है; यह टर्मिनल लॉग स्ट्रीम नहीं करता।
Node SDK को शुरू होना चाहिए **Express और Axios लोड होने से पहले**. Application
Insights 3.17.1, परीक्षण किए गए Node.js 26.15.0 रनटाइम का समर्थन करता है (इसकी Node 26 इंजन
रेंज `^26.12.1`)है। npm overrides जानबूझकर इसके exporter को
`1.0.0-beta.47`पर रखते हैं, जो Azure Monitor 1.21.0 की डिपेंडेंसी से मेल खाता है, और OpenTelemetry API को
पर `1.9.1`रखते हैं, जो SDK 2.x की peer range के भीतर है। Exporter `beta.48` SDK 3.x
डिपेंडेंसी लाता है; इस ग्राफ़ में API की दोनों पीढ़ियों को अनुमति देने से रजिस्ट्रेशन
त्रुटियाँ और no-op tracer provider हुआ। जब तक कोई SDK अपडेट
सक्षम-टेलीमेट्री रिग्रेशन पास नहीं करता, इन संगतता सीमाओं को बनाए रखें।
HTTP instrumentation override, `@opentelemetry/instrumentation-http` को पिन करता है
`0.222.0` ताकि यह समस्या ठीक हो [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
यह रिलीज़, आने वाले request spans से ज्ञात संवेदनशील query parameters—जैसे signed URL
क्रेडेंशियल—को हटाती है। टेलीमेट्री रिग्रेशन इस हटाने की जाँच करता है,
और गैर-संवेदनशील query parameters को बनाए रखता है।

Node SDK गेटवे रिक्वेस्ट/और डिपेंडेंसी एकत्र करता है। Python समर्थित
`microsoft-opentelemetry` distro का उपयोग करता है, बंद किए जा चुके OpenCensus का नहीं। Flask बनाने से पहले,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
स्वचालित Flask request instrumentation, समर्थित dependency
instrumentation और एप्लिकेशन लॉग कॉन्फ़िगर करता है। इंपोर्ट करें `Flask` **उस** कॉल के बाद:
instrumentor इसकी जगह लेता है `flask.Flask`इसलिए इससे पहले का `from flask import Flask`
लॉगिंग और HTTP dependencies काम करने पर भी, बिना instrumentation वाली क्लास रखता है।
distro,
`APPLICATIONINSIGHTS_CONNECTION_STRING` को एनवायरनमेंट से पढ़ता है, जिसे Bicep
Container Apps secret के रूप में इंजेक्ट करता है। यह मान न होने पर कोई टेलीमेट्री exporter
शुरू नहीं होता, इसलिए स्थानीय टेस्ट ऑफ़लाइन चलते हैं। Node और Python instrumentation को
मानक trace context आगे भेजना चाहिए; Azure ingestion और क्रॉस-सर्विस सहसंबंध की
अब भी डिप्लॉयमेंट में पुष्टि करनी होगी।

आने वाले HTTP SERVER spans को भरना चाहिए `requests`; बाहर जाने वाले HTTP CLIENT
spans को भरना चाहिए `dependencies`। Python `logger.info` मैसेज को भरते हैं `traces`,
को, `requests`को नहीं, भले ही उनके टेक्स्ट में “Request” लिखा हो। गेटवे `console.log`
मैसेज stdout लॉग बने रहते हैं; console telemetry सक्षम नहीं है। Sampling और
ingestion में देरी के कारण इन टेबलों में पंक्तियों की संख्या समान होना ज़रूरी नहीं है।
अनसेट रनटाइम `OTEL_SERVICE_NAME` वैकल्पिक भूमिका उत्पन्न करता है, जैसे
`unknown_service:python3.15`; केवल इससे यह साबित नहीं होता कि request tracing काम नहीं कर रही है।
यह रनटाइम वैरिएबल अभी Bicep द्वारा इंजेक्ट या azd env से मैप नहीं किया जाता।

Application Insights Logs में रिक्वेस्ट जनरेट करें और जाँचें:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Python एप्लिकेशन मैसेज के लिए:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

ingestion में देरी और sampling का ध्यान रखें; रिक्वेस्ट की सटीक संख्या या
गारंटीकृत लेटेंसी की अपेक्षा न करें। कोई कस्टम अलर्ट या डैशबोर्ड कॉन्फ़िगर नहीं हैं।

## व्यावहारिक अभ्यास

### अभ्यास 1: कैटलॉग में बदलाव करें

**शुरुआती स्थिति:** `src/product-service/main.py`.
**लक्ष्य:** स्वतंत्र सेवा डिप्लॉयमेंट की पुष्टि करना।
नियत `products` सूची में Laptop का स्टॉक 50 से 49 करें, चलाएँ
`azd deploy product-service`और फिर अनुरोध करें `${GATEWAY_URL}/api/products/1`.

**सफलता के मानदंड / समाधान:** HTTP 200 और `"stock":49`। स्टॉक को 50 पर बहाल करें और फिर से डिप्लॉय करें।
**सामान्य समस्या:** कैटलॉग की मालिक सेवा के बजाय गेटवे में बदलाव करना।
इससे स्रोत डेटा बदलता है, स्थायी इन्वेंट्री डेटाबेस नहीं।

### अभ्यास 2: प्रतिकृति कॉन्फ़िगरेशन की पुष्टि करें

**शुरुआती स्थिति:** `infra/app/product-service.bicep`.
**लक्ष्य:** ऑटोस्केलिंग का अनुमान लगाए बिना इन्फ्रास्ट्रक्चर बदलाव देखना।
बदलें `minReplicas: 1` में `minReplicas: 2`और चलाएँ `azd up`फिर:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**सफलता के मानदंड:** कॉन्फ़िगर की गई न्यूनतम संख्या 2 है और अधिकतम संख्या 10 ही रहती है।
न्यूनतम संख्या 1 पर बहाल करें और चलाएँ `azd up`.
**सामान्य समस्या:** `azd deploy` अकेले चलाने से असंबंधित साझा
इन्फ्रास्ट्रक्चर में बदलाव लागू नहीं होते। `maxReplicas` को विफलता के अनुकरण के लिए शून्य पर सेट न करें।
यह कॉन्फ़िगरेशन की पुष्टि करता है, लोड टेस्ट या तत्काल प्रतिकृति संख्या की गारंटी नहीं।

### अभ्यास 3: स्थानीय रूप से अनुपलब्ध-सेवा हैंडलिंग की जाँच करें

**शुरुआती स्थिति:** ऊपर दिए गए दोनों स्थानीय Docker कंटेनर चल रहे हैं।
**लक्ष्य:** बैकएंड विफलता को अनुपलब्ध उत्पाद से अलग पहचानना।
केवल उत्पाद कंटेनर रोकें:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**सफलता के मानदंड:** रुके रहने पर गेटवे 503 लौटाता है, जिसमें
`"error":"Product service unavailable"`होता है; फिर से शुरू करने के बाद सूची 200 लौटाती है।
ज़रूरत पड़ने पर थोड़ी देर स्टार्टअप के बाद दोबारा प्रयास करें।
**सामान्य समस्या:** गेटवे रोकने से एक अलग तरह की विफलता की जाँच होती है (कोई HTTP प्रतिसाद नहीं).

## लागत और उत्पादन संबंधी कमियाँ

डिफ़ॉल्ट न्यूनतम प्रतिकृतियाँ कंप्यूट को चालू रखती हैं। रजिस्ट्री और निगरानी पर भी
खर्च आता है। कोई सत्यापित निश्चित $50/मासिक कुल लागत नहीं है: क्षेत्रीय CPU/मेमोरी,
प्रतिकृति घंटे, अनुरोध, रजिस्ट्री और लॉग रिटेंशन का अनुमान लगाने के लिए
[Azure मूल्य कैलकुलेटर](https://azure.microsoft.com/pricing/calculator/).
का उपयोग करें। सीखने के संसाधनों को तुरंत हटा दें।

उत्पादन के लिए प्रमाणीकरण/प्राधिकरण, सीमित दायरे वाली मैनेज्ड आइडेंटिटी,
स्थायी डेटा, इनपुट/और प्रतिसाद सत्यापन, ऑब्ज़र्वेबिलिटी की पुष्टि,
लोड और/विफलता परीक्षण, CI/और CD, अलर्ट और रिकवरी प्रक्रियाएँ ज़रूरी हैं। ऑर्डर
सेवा, क्यू या डेटाबेस जोड़ना एक अलग कार्यान्वयन काम है, न कि पूरा किया हुआ
अभ्यास या यहाँ पहले से उपलब्ध सुविधा।

## समस्या निवारण और सफ़ाई

- **पहले प्रावधान के दौरान इमेज नहीं मिली:** बूटस्ट्रैप में सार्वजनिक इमेज का उपयोग होना चाहिए;
  मुख्य इमेज पैरामीटर के डिफ़ॉल्ट और डिप्लॉयमेंट मॉड्यूल मैपिंग की पुष्टि करें।
- **503 उत्पाद:** उत्पाद लॉग, इमेज रिविज़न और इंजेक्ट किए गए आंतरिक HTTPS URL की जाँच करें।
- **अनपेक्षित पथ पर 404:** उत्पाद API केवल-पठन है; किसी ऐसे CRUD हैंडलर के बजाय रूट की पुष्टि करें जो मौजूद ही नहीं है।
- **टेलीमेट्री नहीं:** कनेक्शन स्ट्रिंग उजागर किए बिना रनटाइम कनेक्शन स्ट्रिंग की जाँच करें और
  ingestion में देरी होने दें। पुष्टि करें कि कनेक्शन-स्ट्रिंग एनवायरनमेंट वैरिएबल
  स्टार्टअप से पहले मौजूद है; स्थानीय रन में जानबूझकर टेलीमेट्री अक्षम रहती है।
  SDK स्टार्टअप को फ़्रेमवर्क इंपोर्ट से पहले रखें और कमिट की गई लॉकफ़ाइल इंस्टॉल करें
  के साथ `npm ci`; OpenTelemetry API की मिली-जुली पीढ़ियाँ चुपचाप
  Node provider को अक्षम कर सकती हैं। केवल लॉग ट्रेस से Flask request instrumentation साबित नहीं होती।

इस नमूना डायरेक्टरी से:

```bash
azd down
```

हटाने के संकेतों की समीक्षा करें और पुष्टि करें कि समर्पित संसाधन समूह हटा दिया गया है।

[पिछला: Flask API](../../../../../examples/container-app/simple-flask-api) · [अगला: डेटाबेस ऐप](../../../../../examples/database-app) ·
[AI विकास](../../../docs/chapter-02-ai-development/README.md) ·
[कोर्स होम](../../../README.md) · [समस्या की रिपोर्ट करें](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->