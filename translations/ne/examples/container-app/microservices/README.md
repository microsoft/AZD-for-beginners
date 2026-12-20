# दुई-सेवा माइक्रोसर्भिसहरू — Azure Container Apps

**स्तर:** मध्यम · **समय:** सेटअपसहित ४५–६० मिनेट

यस सिकाइ नमुनाले **Node.js API Gateway** र **पढ्न-मात्र मिल्ने Python
Product Service**. स्रोत, Dockerfiles, Bicep, र azd कन्फिगरेसन समावेश छन्।
यो उत्पादनका लागि पूर्ण रूपमा सुरक्षित बनाइएको प्रणाली होइन।

## तपाईंले के सिक्नुहुनेछ

- दुई सेवाहरूलाई स्वतन्त्र रूपमा डिप्लोय गर्ने।
- HTTPS मार्फत आन्तरिक ब्याकएन्ड FQDN प्रयोग गर्ने।
- सफलता, नपाइएको, र अनुपलब्ध सेवा प्रतिक्रियाहरू जाँच गर्ने।
- टेलिमेट्री र स्वतन्त्र स्केलिङका सीमाहरू बुझ्ने।

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

उत्पादन सूचीमा मेमोरीमा निश्चित गरिएका पाँचवटा उत्पादन छन्। यसमा **POST,
PUT, वा DELETE ह्यान्डलरहरू छैनन्**, डेटाबेस, Service Bus, अर्डर/प्रयोगकर्ता/सूचना सेवा,
C#वा Go कोड छैन। ती भविष्यका विकाससम्बन्धी विचार हुन्, समावेश गरिएका सुविधाहरू होइनन्।
गेटवेले प्रयोगकर्ताको प्रमाणीकरण गर्दैन; आन्तरिक इनग्रेसले
एप्लिकेसन प्राधिकरणको विकल्प दिँदैन।

## पूर्वापेक्षाहरू

पहिले [एकल Flask API](../../../../../examples/container-app/simple-flask-api) पूरा गर्नुहोस्।
हालको स्थिर azd (संस्करण स्थापना गर्नुहोस् (२०२६-१२-१० मा मान्य: 1.40.1)), Azure CLI,
र डेमन चलिरहेको Docker स्थापना गर्नुहोस्। तपाईंलाई Azure सदस्यता, स्रोत
सिर्जना र भूमिका तोक्ने अनुमति, तथा Container Apps का लागि क्षेत्रीय कोटा चाहिन्छ।

```bash
azd version
az version
docker info
azd auth login
az login
```

दुवै CLI उपकरणमा एउटै सदस्यता प्रयोग गर्नुहोस्। तलका आदेशहरूले Bash प्रयोग गर्छन्।

## डिप्लोय र जाँच गर्नुहोस्

रिपोजिटरीको मूल डाइरेक्टरीबाट:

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

**सफलता:** health 200; सूची 200 र **पाँच** उत्पादन; उत्पादन 1 भनेको Laptop हो
जसको मूल्य 999.99 र मौज्दात 50 छ; अज्ञात उत्पादनले 404 फर्काउँछ।
प्रतिक्रियाहरूमा विवरणहरू समावेश हुन्छन्; टाइमस्ट्याम्पहरू फरक हुन सक्छन्।

सुरुको प्रावधानले पोर्ट 80 मा सार्वजनिक hello-world इमेजहरू प्रयोग गर्छ, ताकि
खाली रजिस्ट्रीबाट नभएका इमेजहरू पुल गर्ने प्रयास नगरियोस्। सेवाविशेष Bicep मोड्युलहरू
र प्यारामिटर फाइलहरूले तिनलाई निर्मित इमेजहरू र एप पोर्टका/प्रोबहरूसहित बदल्छन्
`azd deploy`मा। मुख्य प्यारामिटरहरूले पछि प्रावधान गर्न प्रकाशित इमेज नामहरू जस्ताको तस्तै राख्छन्।

एकीकरणका लागि मुख्य इनपुटहरू यथावत् रहन्छन् `environmentName`, `location`,
`apiGatewayImage`र `productServiceImage`। इमेज मानहरू यसमा बाँधिन्छन्
`SERVICE_API_GATEWAY_IMAGE_NAME` र `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
। सेवा प्यारामिटरहरूले `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`र `PRODUCT_SERVICE_HOST` आउटपुटहरू प्रयोग गर्छन्। रजिस्ट्रीको एन्डपोइन्ट
हो `AZURE_CONTAINER_REGISTRY_ENDPOINT`; सार्वजनिक प्रमाणीकरण एन्डपोइन्ट
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` आन्तरिक HTTPS URL हो।
प्रयोगकर्ताले दिने नयाँ प्रमाण-पत्र वा प्रावधान प्यारामिटरहरू छैनन्।

## सेवा र नेटवर्किङ

| सेवा | उपलब्ध गराइएका एन्डपोइन्टहरू | पूर्वनिर्धारित स्रोतहरू |
|---|---|---|
| गेटवे | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 प्रतिकृतिहरू |
| उत्पादन | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, 1 GiB, 1–10 प्रतिकृतिहरू |

उत्पादन इनग्रेसमा `external: false` र `allowInsecure: false`छ। Bicep ले
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` लाई गेटवेमा राख्छ। HTTP ले
रिडाइरेक्ट गर्छ; HTTPS कन्फिगर गरिएको इनग्रेससँग मेल खान्छ। छोटो DNS नाम
**वास्तविक Container App नामसँग**, मेल खानुपर्छ, तार्किक सेवा कुञ्जीसँग होइन `product-service`.
ल्यापटपबाट सिधै आन्तरिक URL मा अनुरोध गर्ने प्रयास नगर्नुहोस्।

उत्पादनका अनुरोधका लागि गेटवेमा पाँच सेकेन्डको टाइमआउट छ। हराएका उत्पादन ID
ले 404 फर्काउँछन्; ट्रान्सपोर्ट असफलता/र अन्य ब्याकएन्ड असफलताले 503 फर्काउँछन्। गेटवेले
`/health` गेटवे मात्र जाँच्छ, ब्याकएन्ड उपलब्धता होइन।
प्रतिक्रियाहरूले ब्याकएन्ड ठेगाना वा अपवाद विवरण देखाउँदैनन्। गलत JSON
ले 400 फर्काउँछ, आकार सीमा नाघेको JSON ले 413 फर्काउँछ, र अज्ञात रुटहरूले JSON 404 फर्काउँछन्।

## फाइल र कन्फिगरेसन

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

स्केलिङ, CPU/मेमोरी, पोर्ट, र प्रोबहरू `infra/app/*.bicep`मा सेट गरिएका छन्। ती
फाइलहरू परिवर्तन गरी `azd up` चलाएर पूर्वाधार लागू र पुनःडिप्लोय गर्नुहोस्। यस नमुनामा
`GATEWAY_MAX_REPLICAS` वातावरण-चलको कुनै प्यारामिटर छैन।

कोड मात्र परिवर्तन गर्न:

```bash
azd deploy product-service
azd deploy api-gateway
```

Node इमेजले Node 26 LTS प्रयोग गर्छ; Python इमेजले Python 3.15 प्रयोग गर्छ, जुन
Microsoft OpenTelemetry 1.6.0 को `Python >=3.10` आवश्यकता पूरा गर्छ। दुवै गैर-मूल प्रयोगकर्ताका रूपमा चल्छन् र
`0.0.0.0`मा बाइन्ड हुन्छन्। इनग्रेस/प्रोबहरूले क्रमशः पोर्ट 8080 (गेटवे) र 8000 (उत्पादन)प्रयोग गर्छन्।
निजी इमेज पुलका लागि रजिस्ट्रीको दायरामा सीमित छुट्टाछुट्टै व्यवस्थित `AcrPull`,
पहिचानहरू प्रयोग गरिन्छ, र रजिस्ट्री प्रशासकका पासवर्ड होइनन्। रजिस्ट्री प्रशासक खाता बन्द गरिएको छ।

स्रोत कोडका प्रतिगमन परीक्षणका लागि स्थानीय रूपमा Python 3.15 र Node.js 26.12.1 वा त्यसपछिको 26.x प्रयोग गर्नुहोस्:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

अपेक्षित: उत्पादनका छवटा परीक्षण र Node का आठवटा परीक्षण नतिजा सफल हुन्छन्। गेटवेका परीक्षणहरूले
टाइमआउट, विच्छेदन, ब्याकएन्ड 500, 404, अमान्य ID, गलत JSON, र आकार सीमा नाघेको इनपुटसहित
स्थानीय परीक्षण ब्याकएन्ड जाँच्छन्। तिनलाई Azure
प्रमाण-पत्र चाहिँदैन। सक्षम टेलिमेट्रीका प्रतिगमन परीक्षणहरूले ताजा
प्रक्रियाहरूमा वास्तविक SDK पनि जाँच्छन् र Azure मा पठाउनुको सट्टा स्प्यानहरू स्थानीय रूपमा सङ्कलन गर्छन्।
सटीक स्थिर संस्करणहरू, आधिकारिक स्रोतहरू, र ऐच्छिक प्याकेज-मिरर बिल्ड आर्गुमेन्टका लागि [संस्करण र HTTP परीक्षण मार्गदर्शिका](../README.md#versions-and-local-regression-checks)
हेर्नुहोस्।

## Docker सँग स्थानीय विकास

यो उदाहरण डाइरेक्टरीबाट चलाउनुहोस्। प्रयोगकर्ता-परिभाषित नेटवर्क प्रयोग गर्नुहोस्, **होइन `localhost`
एउटा कन्टेनरबाट अर्कोमा पुग्न**:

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

अपेक्षित: पाँचवटा उत्पादन। HTTP यस स्थानीय Docker नेटवर्कमा मात्र प्रयोग हुन्छ।

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## अनुगमन

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` ले पोर्टलको दृश्य खोल्छ; यसले टर्मिनलका लगहरू निरन्तर देखाउँदैन।
Node SDK सुरु हुनुपर्छ **Express र Axios लोड हुनुअघि**. एप्लिकेसन
Insights 3.17.1 ले परीक्षण गरिएको Node.js 26.15.0 रनटाइमलाई समर्थन गर्छ (यसको Node 26 इन्जिन
दायरा `^26.12.1`)। npm ओभरराइडहरूले यसको एक्सपोर्टरलाई जानाजानी
`1.0.0-beta.47`मा राख्छन्, Azure Monitor 1.21.0 को निर्भरतासँग मिल्ने गरी, र OpenTelemetry API
लाई `1.9.1`मा राख्छन्, जुन SDK 2.x को पियर दायराभित्र पर्छ। एक्सपोर्टर `beta.48` ले SDK 3.x
निर्भरताहरू ल्याउँछ; यस निर्भरता संरचनामा दुवै API पुस्तालाई अनुमति दिँदा दर्ता
सम्बन्धी त्रुटि र निष्क्रिय ट्रेसर प्रदायक उत्पन्न भए।
सक्षम टेलिमेट्रीको प्रतिगमन परीक्षण सफल नभएसम्म यी अनुकूलता सीमाहरू कायम राख्नुहोस्।
HTTP इन्स्ट्रुमेन्टेसन ओभरराइडले `@opentelemetry/instrumentation-http` लाई
`0.222.0` मा पिन गर्छ, जसले [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
यो संस्करणले हस्ताक्षरित URL प्रमाण-पत्रजस्ता ज्ञात संवेदनशील क्वेरी प्यारामिटरहरू
आगमन अनुरोधका स्प्यानहरूबाट हटाउँछ। टेलिमेट्री प्रतिगमन परीक्षणले
गैर-संवेदनशील क्वेरी प्यारामिटरहरू जोगाउँदै यो हटाउने प्रक्रिया जाँच्छ।

Node SDK ले गेटवे अनुरोधहरू/निर्भरताहरू सङ्कलन गर्छ। Python ले अवकाशप्राप्त OpenCensus होइन, समर्थित
`microsoft-opentelemetry` distro प्रयोग गर्छ। Flask सिर्जना हुनुअघि,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
ले स्वचालित Flask अनुरोध इन्स्ट्रुमेन्टेसन, समर्थित निर्भरता
इन्स्ट्रुमेन्टेसन, र एप्लिकेसन लगहरू कन्फिगर गर्छ। `Flask` **लाई** त्यो कलपछि आयात गर्नुहोस्:
इन्स्ट्रुमेन्टरले `flask.Flask`लाई प्रतिस्थापन गर्छ, त्यसैले `from flask import Flask`
पहिलेको आयातले लगिङ र HTTP निर्भरताहरूले काम गरे पनि इन्स्ट्रुमेन्ट नभएको क्लास राख्छ।
distro ले वातावरणबाट
`APPLICATIONINSIGHTS_CONNECTION_STRING` पढ्छ, जसलाई Bicep ले
Container Apps को गोप्य मानका रूपमा थप्छ। त्यो मान नहुँदा टेलिमेट्री एक्सपोर्टर सुरु हुँदैन,
त्यसैले स्थानीय परीक्षणहरू अफलाइन चल्छन्। Node र Python इन्स्ट्रुमेन्टेसनले
मानक ट्रेस सन्दर्भ अगाडि पठाउनुपर्छ; Azure मा डेटा ग्रहण र सेवा-पार सहसम्बन्धका लागि
अझै डिप्लोयमेन्टमा प्रमाणीकरण आवश्यक छ।

आगमन HTTP SERVER स्प्यानहरूले `requests`भर्नुपर्छ; बहिर्गमन HTTP CLIENT
स्प्यानहरूले `dependencies`भर्नुपर्छ। Python का `logger.info` सन्देशहरू `traces`,
होइन `requests`मा भरिन्छन्, तिनको पाठमा “Request” लेखिएको भए पनि। गेटवेका `console.log`
सन्देशहरू stdout लगमै रहन्छन्; कन्सोल टेलिमेट्री सक्षम गरिएको छैन। नमुना चयन र
डेटा ग्रहणमा लाग्ने ढिलाइका कारण यी तालिकाहरूमा पङ्क्ति सङ्ख्या बराबर नहुन सक्छ।
रनटाइम `OTEL_SERVICE_NAME` सेट नभएमा
`unknown_service:python3.15`जस्तो वैकल्पिक भूमिका प्रयोग हुन्छ; यसले मात्र अनुरोध ट्रेसिङ बिग्रिएको जनाउँदैन।
त्यो रनटाइम चल हाल Bicep द्वारा थपिएको वा azd env बाट नक्साङ्कन गरिएको छैन।

Application Insights Logs मा अनुरोधहरू उत्पन्न गरी यी जाँच्नुहोस्:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Python एप्लिकेसन सन्देशहरूका लागि:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

डेटा ग्रहणमा लाग्ने ढिलाइ र नमुना चयनलाई ध्यानमा राख्नुहोस्; अनुरोध सङ्ख्या ठ्याक्कै मिल्ने वा
ढिलाइ निश्चित हुने अपेक्षा नगर्नुहोस्। अनुकूलित अलर्ट वा ड्यासबोर्डहरू कन्फिगर गरिएका छैनन्।

## व्यावहारिक अभ्यासहरू

### अभ्यास १: सूची परिमार्जन गर्नुहोस्

**सुरुआती अवस्था:** `src/product-service/main.py`.
**लक्ष्य:** सेवाको स्वतन्त्र डिप्लोयमेन्ट जाँच गर्नु।
निश्चित `products` सूचीमा Laptop को मौज्दात 50 बाट 49 मा परिवर्तन गर्नुहोस्,
`azd deploy product-service`चलाउनुहोस् `${GATEWAY_URL}/api/products/1`.

**सफलताको मापदण्ड / समाधान:** HTTP 200 र `"stock":49`। 50 मा फर्काएर पुनःडिप्लोय गर्नुहोस्।
**सामान्य समस्या:** सूचीको स्वामित्व भएको सेवाको सट्टा गेटवे सम्पादन गर्नु।
यसले स्रोत डेटा परिवर्तन गर्छ, स्थायी मौज्दात डेटाबेस होइन।

### अभ्यास २: प्रतिकृति कन्फिगरेसन जाँच गर्नुहोस्

**सुरुआती अवस्था:** `infra/app/product-service.bicep`.
**लक्ष्य:** स्वचालित स्केलिङबारे अन्दाज नगरी पूर्वाधार परिवर्तन देख्नु।
लाई `minReplicas: 1` मा परिवर्तन गर्नुहोस्, `minReplicas: 2`चलाउनुहोस् `azd up`त्यसपछि:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**सफलताको मापदण्ड:** कन्फिगर गरिएको न्यूनतम 2 हो र अधिकतम 10 नै रहन्छ।
न्यूनतमलाई 1 मा फर्काएर `azd up`.
**चलाउनुहोस्। सामान्य समस्या:** `azd deploy` मात्रले असम्बन्धित साझा
पूर्वाधारमा परिवर्तन लागू गर्दैन। `maxReplicas` लाई असफलता अनुकरण गर्न शून्यमा नराख्नुहोस्।
यसले कन्फिगरेसन जाँच्छ, लोड परीक्षण वा प्रतिकृतिको तत्काल निश्चित सङ्ख्या होइन।

### अभ्यास ३: स्थानीय रूपमा अनुपलब्ध सेवा व्यवस्थापन जाँच गर्नुहोस्

**सुरुआती अवस्था:** माथिका दुवै स्थानीय Docker कन्टेनर चलिरहेका छन्।
**लक्ष्य:** ब्याकएन्ड असफलता र हराएको उत्पादनबीच भेद छुट्याउनु।
उत्पादन कन्टेनर मात्र रोक्नुहोस्:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**सफलताको मापदण्ड:** रोकिएको अवस्थामा गेटवेले 503 र
`"error":"Product service unavailable"`फर्काउँछ; पुनःसुरु गरेपछि सूचीले 200 फर्काउँछ।
आवश्यक परे छोटो समय पर्खेर पुनःप्रयास गर्नुहोस्।
**सामान्य समस्या:** गेटवे रोक्दा फरक प्रकारको असफलता जाँचिन्छ (र HTTP प्रतिक्रिया आउँदैन).

## लागत र उत्पादनमा बाँकी काम

पूर्वनिर्धारित न्यूनतम प्रतिकृतिहरूले कम्प्युट स्रोत चलाइराख्छन्। रजिस्ट्री र अनुगमनमा पनि
शुल्क लाग्छ। मान्य गरिएको निश्चित $50/मासिक कुल लागत छैन: क्षेत्रीय CPU/मेमोरी,
प्रतिकृति घण्टा, अनुरोध, रजिस्ट्री, र लग भण्डारण अवधि
[Azure मूल्य गणकमा](https://azure.microsoft.com/pricing/calculator/).
अनुमान गर्नुहोस्। सिकाइका स्रोतहरू चाँडै मेटाउनुहोस्।

उत्पादनका लागि प्रमाणीकरण/प्राधिकरण, सीमित-दायराका व्यवस्थित पहिचानहरू,
स्थायी डेटा, इनपुट/प्रतिक्रिया प्रमाणीकरण, अवलोकनीयता प्रमाणीकरण,
लोड/र असफलता परीक्षण, CI/र CD, अलर्टहरू, र पुनःप्राप्ति प्रक्रियाहरू आवश्यक छन्। अर्डर
सेवा, क्यु, वा डेटाबेस थप्नु छुट्टै कार्यान्वयन काम हो, पूरा भइसकेको
अभ्यास वा यहाँ पहिले नै उपलब्ध सुविधा होइन।

## समस्या निवारण र सफाइ

- **पहिलो प्रावधानमा इमेज फेला परेन:** बुटस्ट्र्यापले सार्वजनिक इमेज प्रयोग गर्नुपर्छ;
  मुख्य इमेज प्यारामिटरका पूर्वनिर्धारित मान र डिप्लोयमेन्ट मोड्युलको नक्साङ्कन जाँच गर्नुहोस्।
- **503 उत्पादनहरू:** उत्पादनका लगहरू, इमेज संशोधन, र थपिएको आन्तरिक HTTPS URL जाँच गर्नुहोस्।
- **अपेक्षा नगरिएको 404 मार्ग:** उत्पादन API पढ्न-मात्र हो; नभएको CRUD ह्यान्डलर होइन, रुट जाँच गर्नुहोस्।
- **टेलिमेट्री छैन:** तिनलाई नदेखाई रनटाइमका कनेक्सन स्ट्रिङहरू जाँच गर्नुहोस् र
  डेटा ग्रहणका लागि समय दिनुहोस्। सुरु हुनुअघि कनेक्सन स्ट्रिङ वातावरण चल
  उपस्थित छ भनी पक्का गर्नुहोस्; स्थानीय रूपमा चलाउँदा जानाजानी टेलिमेट्री बन्द हुन्छ।
  SDK लाई फ्रेमवर्क आयात गर्नुअघि सुरु गराउनुहोस् र कमिट गरिएको लकफाइल
  मार्फत `npm ci`इन्स्टल गर्नुहोस्; OpenTelemetry API का मिश्रित पुस्ताले चुपचाप
  Node प्रदायक बन्द गर्न सक्छन्। लगमा ट्रेस हुनु मात्रले Flask अनुरोध इन्स्ट्रुमेन्टेसन प्रमाणित गर्दैन।

यो नमुना डाइरेक्टरीबाट:

```bash
azd down
```

मेटाउने अनुरोधहरू समीक्षा गर्नुहोस् र तोकिएको स्रोत समूह हटाइएको पुष्टि गर्नुहोस्।

[अघिल्लो: Flask API](../../../../../examples/container-app/simple-flask-api) · [अर्को: डेटाबेस एप](../../../../../examples/database-app) ·
[AI विकास](../../../docs/chapter-02-ai-development/README.md) ·
[पाठ्यक्रमको मुख्य पृष्ठ](../../../README.md) · [समस्या रिपोर्ट गर्नुहोस्](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->