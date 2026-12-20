# मल्टी-एजेंट ग्राहक सहायता — रिटेल आर्किटेक्चर ब्लूप्रिंट

**अध्याय 5: मल्टी-एजेंट AI समाधान**

- [कोर्स का मुख्य पृष्ठ](../README.md)
- [अध्याय 5](../docs/chapter-05-multi-agent/README.md)
- [पूर्वापेक्षा: AI एकीकरण](../docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- [अगला: क्षमता नियोजन](../docs/chapter-06-pre-deployment/capacity-planning.md)
- [ARM इन्फ्रास्ट्रक्चर ढाँचा](retail-multiagent-arm-template/README.md)

> **आर्किटेक्चर गाइड, कार्यशील एप्लिकेशन नहीं.** एकमात्र रिटेल कार्यान्वयन
> फ़ाइलें `azuredeploy.json`, `azuredeploy.parameters.json`और `deploy.sh` में
> `retail-multiagent-arm-template/`. Router/फ़्रंटएंड कंटेनर hello-world
> प्लेसहोल्डर हैं। स्थानीय स्तर पर कोई रिटेल एजेंट, UI, ingestion pipeline, evaluator, scanner या
> एप्लिकेशन टेस्ट सूट मौजूद नहीं है।

## अवलोकन

**लक्ष्य:** ग्राहक एजेंट और इन्वेंट्री एजेंट वाली ग्राहक-सहायता प्रणाली डिज़ाइन करना, यह पहचानना कि इन्फ्रास्ट्रक्चर क्या उपलब्ध कराता है, और छूटे हुए एप्लिकेशन
कॉन्ट्रैक्ट और सत्यापन की योजना बनाना।
और सत्यापन।

**लक्षित पाठक:** वे डेवलपर जिन्होंने स्थानीय
[चैट सैंपल](../../../examples/azure-openai-chat) और [दो-सेवा कंटेनर सैंपल](../../../examples/container-app/microservices).
आर्किटेक्चर के अध्ययन के लिए 2–3 घंटे रखें। एप्लिकेशन बनाना एक अलग
प्रोजेक्ट है: 80–120 डेवलपमेंट घंटे अनुभवी डेवलपरों के लिए केवल एक उदाहरणात्मक नियोजन
अनुमान है, **डिलीवरी का वादा नहीं**; प्रोडक्शन को मज़बूत बनाना, परीक्षण,
सुरक्षा समीक्षा और संचालन के लिए अतिरिक्त काम आवश्यक है।

### सीखने के परिणाम

- रूटिंग, grounding, टूल अनुमतियों और बातचीत के स्वामित्व को समझाएँ।
- मॉडल पहचानकर्ताओं, डिप्लॉयमेंट नामों, API संस्करणों और ARM संस्करणों में अंतर करें।
- मेल खाते वेक्टर आयामों के साथ दस्तावेज़ ingestion और retrieval डिज़ाइन करें।
- सत्यापित किए जा सकने वाले कार्यात्मक, मूल्यांकन और विफलता-पुनर्प्राप्ति संबंधी आवश्यकताएँ परिभाषित करें।
- वैकल्पिक आर्किटेक्चर लक्ष्यों को वास्तव में प्रोविज़न किए गए संसाधनों से अलग रखें।

## समाधान आर्किटेक्चर

```mermaid
flowchart TB
    User[Customer] --> Frontend[Frontend — must build]
    Frontend --> Router[Authenticated router — must build]
    Router --> Customer[Customer agent — must build]
    Router --> Inventory[Inventory agent — must build]
    Customer --> Chat[Primary chat deployment]
    Inventory --> Mini[Optional mini deployment]
    Customer --> Search[AI Search — empty service]
    Inventory --> Stock[Inventory source + tool — must build]
    Search --> Index[Index + ingestion — must build]
    Blob[Blob documents] --> Processor[Document pipeline — must build]
    Processor --> DocAI[Document Intelligence]
    Processor --> Embeddings[Optional embeddings deployment]
    Processor --> Index
    Router --> Cosmos[Cosmos DB chat-history container]
    Router -. instrument .-> Insights[Optional Application Insights]
    Customer -. instrument .-> Insights
    Eval[Evaluation runner — must build] --> Grader[Grader deployment]
```

यह एक **लक्षित एप्लिकेशन आर्किटेक्चर है**, चल रही एजेंट
सेवाओं का आरेख नहीं। ARM ढाँचा केवल अंतर्निहित सेवाएँ और दो प्लेसहोल्डर
कंटेनर बनाता है। Front Door, registry, managed identities, role assignments,
private endpoints, failover, एप्लिकेशन instrumentation और alerts शामिल नहीं हैं।

### ज़िम्मेदारियाँ और कॉन्ट्रैक्ट

| घटक | आवश्यक व्यवहार | इसे पूर्ण मानने से पहले के प्रमाण |
|---|---|---|
| फ़्रंटएंड | उपयोगकर्ताओं को प्रमाणित करें, चैट दिखाएँ, दस्तावेज़ सुरक्षित रूप से अपलोड करें | UI और अपलोड परीक्षण, सुलभ त्रुटि संदेश |
| Router | अनुरोधों को अधिकृत करें, एजेंट चुनें, टूल कॉल की सीमाएँ तय करें/टाइमआउट | रूटिंग परीक्षण, प्राधिकरण जाँच, विफलता परीक्षण |
| ग्राहक एजेंट | नीति-आधारित उत्तरों को/स्वीकृत स्रोतों में उत्पाद संबंधी जानकारी से जोड़ें | सही उद्धरण, डेटा न होने पर उत्तर देने से परहेज़ |
| इन्वेंट्री टूल | सीमित दायरे वाली अनुमतियों के साथ प्रामाणिक स्टॉक पढ़ें | नियतात्मक स्टॉक परीक्षण; उपलब्धता की मनगढ़ंत जानकारी नहीं |
| दस्तावेज़ pipeline | निकालें, हिस्सों में बाँटें, embeddings बनाएँ, index करें, अपडेट करें/हटाएँ | इंडेक्स किए गए फ़िक्स्चर और retry/dead-letter व्यवहार |
| बातचीत का स्टोरेज | उपयोगकर्ताओं को अलग रखें, retention लागू करें | उपयोगकर्ताओं के बीच प्राधिकरण और TTL परीक्षण |
| मूल्यांकन runner | आउटपुट की तुलना ground truth और rubric से करें | कवरेज, विफलताओं की संख्या, दोहराए जा सकने वाली रिपोर्टें |

Router को स्वागत-कक्ष और टूल को प्रतिबंधित आंतरिक प्रणालियों की तरह समझें:
किसी विशेषज्ञ को चुनने का अर्थ यह नहीं कि आपको हर ग्राहक के रिकॉर्ड तक पहुँचने की अनुमति है।
पहचान और अनुमतियाँ एप्लिकेशन कोड तथा डेटा सेवाओं में लागू करें, prompts में नहीं।

## इन्फ्रास्ट्रक्चर बनाम एप्लिकेशन

प्रोविज़न करने [ढाँचे की README](retail-multiagent-arm-template/README.md) से पहले
पढ़ें। इसमें सटीक संसाधन, मोड, लागतें और सीमाएँ दी गई हैं।

| तार्किक उपयोग | ARM डिप्लॉयमेंट नाम | मॉडल / संस्करण | डिफ़ॉल्ट क्षेत्र |
|---|---|---|---|
| ग्राहक चैट | `gpt-4.1-chat` | `gpt-4.1` / `2025-04-14` | `eastus2` |
| इन्वेंट्री | `gpt-4.1-mini-inventory` | `gpt-4.1-mini` / `2025-04-14` | `westus2`, वैकल्पिक |
| Embeddings | `text-embedding-ada-002` | `text-embedding-ada-002` / `2` | `francecentral`, वैकल्पिक |
| मूल्यांकन | `gpt-4.1-grader` | `gpt-4.1` / `2025-04-14` | डिफ़ॉल्ट रूप से प्राथमिक क्षेत्र |

मॉडल/संस्करण/प्रत्येक क्षेत्र में SKU की उपलब्धता और कोटा **जाँचें**. Chat/mini/grader
का उपयोग `GlobalStandard`करें; embeddings के लिए `Standard`का उपयोग होता है। क्षमता-इकाई से TPM के बीच मैपिंग
मॉडल-विशिष्ट होती है। अलग-अलग क्षमता इकाइयों को जोड़कर सार्वभौमिक कोटा की गारंटी न मानें।

Azure OpenAI अनुरोध का `model` आर्ग्युमेंट **डिप्लॉयमेंट नाम**, होता है,
ज़रूरी नहीं कि वह कैटलॉग मॉडल पहचानकर्ता हो। Data-plane API संस्करण `2024-10-21`
मॉडल संस्करण से अलग होता है `2025-04-14` और ARM संसाधन `apiVersion`.
किसी अनुपलब्ध मॉडल की समस्या केवल data-plane API संस्करण बदलकर ठीक नहीं की जा सकती।

`--no-multi-region` द्वितीयक और embeddings खातों को छोड़ देता है। एक प्राथमिक चैट खाता और
एक स्वतंत्र grader खाता फिर भी रहता है। अलग-अलग मॉडल खाते अपने-आप
failover उपलब्ध नहीं कराते; इसके लिए एप्लिकेशन रूटिंग, संगत डिप्लॉयमेंट, health checks,
retry सीमाएँ और डेटा-रेज़िडेंसी समीक्षा आवश्यक हैं।

## कार्यान्वयन रोडमैप

### 1. एक परीक्षण किए गए इंटरैक्शन से शुरुआत करें

बड़ा ढाँचा प्रोविज़न करने से पहले, inference कनेक्टिविटी स्थापित करने के लिए
स्थानीय चैट सैंपल का उपयोग करें। ग्राहक का एक प्रतिनिधि प्रश्न, स्वीकृत
उत्तर स्रोत, अपेक्षित उद्धरण और स्रोत अनुपलब्ध होने पर विफलता का व्यवहार तय करें।

### 2. रूटिंग और टूल की सीमाएँ तय करें

अपना router source, dependency manifest, Dockerfile और परीक्षण बनाएँ। एक
उदाहरणात्मक कॉन्ट्रैक्ट ऐसा हो सकता है: `POST /chat` के साथ `{"message":"...","conversation_id":"..."}`.
**यह endpoint एक डिज़ाइन प्रस्ताव है; इसे ARM template में लागू नहीं किया गया है.**

बॉडी के प्रकारों और/सीमाओं की जाँच करें, प्रमाणीकरण से उपयोगकर्ता की पहचान प्राप्त करें,
बातचीत के स्वामित्व को लागू करें, अनुरोध टाइमआउट तय करें और अर्थपूर्ण त्रुटि कोड लौटाएँ।
HTTP विफलताओं या खाली उत्तरों को एजेंट के सफल परिणाम न मानें।

### 3. Grounding और ingestion लागू करें

ARM template कोई search index नहीं बनाता। यह एक **संदर्भ JSON
अंश है, जिसे अपनी index परिभाषा में अनुकूलित करना होगा**, यह repo में पहले से मौजूद फ़ाइल नहीं है:

```json
{
  "name": "retail-product-index",
  "fields": [
    {"name": "id", "type": "Edm.String", "key": true},
    {"name": "title", "type": "Edm.String", "searchable": true},
    {"name": "content", "type": "Edm.String", "searchable": true},
    {"name": "category", "type": "Edm.String", "filterable": true},
    {
      "name": "content_vector",
      "type": "Collection(Edm.Single)",
      "searchable": true,
      "dimensions": 1536,
      "vectorSearchProfile": "retail-profile"
    }
  ],
  "vectorSearch": {
    "algorithms": [{"name": "retail-hnsw", "kind": "hnsw"}],
    "profiles": [{"name": "retail-profile", "algorithm": "retail-hnsw"}]
  }
}
```

प्रोफ़ाइल वेक्टर फ़ील्ड को उसके एल्गोरिदम से जोड़ती है। आयामों का मेल
वास्तविक embedding आउटपुट से होना चाहिए (इस `ada-002` डिप्लॉयमेंट के लिए 1536)है। Python retrieval के लिए,
इसका उपयोग करें `azure.search.documents.models.VectorizedQuery` अधूरी ऐसी
डिक्शनरी के बजाय जिसमें vector query kind नहीं है:

```python
# Reference function only: supply an authenticated async SearchClient and an embedding.
from azure.search.documents.models import VectorizedQuery

async def retrieve(search_client, embedding):
    results = await search_client.search(
        search_text=None,
        vector_queries=[VectorizedQuery(
            vector=embedding,
            k_nearest_neighbors=5,
            fields="content_vector"
        )],
        select=["id", "title", "content"]
    )
    return [document async for document in results]
```

एक अलग ingestion कार्यान्वयन बनाएँ जो:

1. अपलोड की पहुँच को अधिकृत करे और content type तथा आकार की जाँच करे।
2. प्रमाणित SDK कॉल का उपयोग करके निजी blobs पढ़े। केवल निजी blob URL
   एक **पठनीय** Document Intelligence इनपुट नहीं है; डाउनलोड किए गए bytes को
   `AnalyzeDocumentRequest(bytes_source=...)` के साथ भेजें
   या पहुँच संबंधी आवश्यकताओं की समीक्षा के बाद उचित सीमित दायरे वाला, कम समय के लिए मान्य SAS इस्तेमाल करें।
3. टेक्स्ट निकाले, उसे embedding सीमाओं के अनुरूप हिस्सों में बाँटे और embeddings बनाए।
4. स्थिर व मान्य दस्तावेज़ कुंजियाँ बनाए और मेल खाते vectors के साथ हिस्से अपलोड करे।
5. प्रति-दस्तावेज़ indexing परिणाम जाँचे, retries संभाले और/पुराना डेटा हटाए।

मनमानी उपयोगकर्ता कुंजी के मान/को OData filters में न जोड़ें। फ़ील्ड की allowlist बनाएँ,
मान के प्रकार सत्यापित करें और string के उद्धरण चिह्नों को escape करें। Boolean और संख्यात्मक filters के लिए
उद्धरणों में बंद strings नहीं, बल्कि टाइप किए गए literals चाहिए।

### 4. वेब grounding

**Bing Search v7 को 11 अगस्त, 2025 को रिटायर कर दिया गया था.** पुराना `Microsoft.Bing/accounts`
संसाधन और `api.bing.microsoft.com/v7.0/search` उदाहरण, समर्थित
कार्यान्वयन पथ नहीं हैं। Microsoft Foundry में वर्तमान में समर्थित grounding एकीकरण और उसके SDK, अनुमतियों, बिलिंग तथा उद्धरण संबंधी आवश्यकताओं का मूल्यांकन करें;
यहाँ इनमें से कुछ भी लागू नहीं किया गया है।
यह रिटायर किए गए endpoint का सीधा विकल्प नहीं है।

### 5. टेलीमेट्री और मूल्यांकन जोड़ें

Application Insights बनाने से कोड में instrumentation अपने-आप नहीं जुड़ता। नया एप्लिकेशन बनाते समय समर्थित Azure Monitor
OpenTelemetry instrumentation का उपयोग करें, सेवाओं के बीच trace
context आगे पहुँचाएँ और ग्राहक prompts, दस्तावेज़ या secrets लॉग करने से बचें।
किसी query को छोटा करने से **यह** गुमनाम नहीं हो जाती।

अनुरोध की अवधि, रूटिंग/और टूल की विफलताएँ, retrieval की प्रासंगिकता, उद्धरणों की
शुद्धता, token उपयोग और उत्तर से परहेज़ मापें। मूल्यांकन मामलों के साथ ground-truth इन्वेंट्री/और नीति संबंधी तथ्य
संग्रहित करें: grader केवल प्रश्न और उत्तर से तथ्यात्मक सटीकता का विश्वसनीय निर्धारण
नहीं कर सकता।

Grader डिप्लॉयमेंट, मूल्यांकन runner नहीं होता। संस्करणयुक्त rubric लागू करें,
संरचित आउटपुट/schema सत्यापन, स्कोर-सीमा जाँच, transport विफलताओं की गणना
और मानव-समीक्षित मामलों का उपयोग करें। अधूरे/और त्रुटिपूर्ण मामलों की अलग रिपोर्ट दें; उन्हें
सफल ग्रेड में न बदलें और न ही चुपचाप शून्य-गुणवत्ता वाले मॉडल उत्तरों के रूप में शामिल करें।

इसी तरह, कुछ keyword जाँचें सुरक्षा प्रमाणन नहीं होतीं। विफल HTTP
अनुरोध, अनुपस्थित परीक्षण रणनीति या खाली उत्तर से परीक्षण का परिणाम **अनिर्णीत या
विफल**, होना चाहिए; इससे “100% सुरक्षित” स्कोर नहीं मिलना चाहिए। प्रोडक्शन के लिए तैयार होने का कोई दावा करने से पहले उचित
टूलिंग और मानवीय समीक्षा के साथ अधिकृत परीक्षण करें।

### 6. अपना एप्लिकेशन डिप्लॉय करें

अपनी source डायरेक्टरी, manifests, परीक्षण, registry और image-pull
अनुमतियाँ बनाएँ। प्लेसहोल्डर को निर्मित images से बदलें और ingress/probes को
हर app के listening port से मेल खाने के लिए अपडेट करें। Bicep
या स्पष्ट रूप से समर्थित azd environment mapping में runtime environment variables कॉन्फ़िगर करें।

कोई सामान्य `config` डिक्शनरी नहीं है, जो azd service के अंतर्गत रखे जाने पर अपने-आप
runtime environment variables बनाती हो। `azd env set` केवल उन्हीं संसाधनों को बदलता है जो
उन मानों का स्पष्ट रूप से उपयोग करते हैं। इस ढाँचे में कोई canary, regions list या fine-tuning hook
लागू नहीं किया गया है।

## व्यावहारिक डिज़ाइन अभ्यास

ये **आर्किटेक्चर अभ्यास हैं,**, चलाए जा सकने वाले रिटेल starter code के दावे नहीं।

### अभ्यास 1: सीमा सत्यापित करें

**शुरुआती बिंदु:** में मौजूद तीन फ़ाइलें `retail-multiagent-arm-template/`.
**लक्ष्य:** प्रोविज़निंग और एप्लिकेशन की कार्यक्षमता में अंतर करना।
खोलें `azuredeploy.json`, दोनों container images ढूँढ़ें और `targetPort` मानों को,
फिर repo में अनुपस्थित एप्लिकेशन घटकों की सूची बनाएँ।

**सफलता के मानदंड / बताएँ कि:** दोनों images port 80 पर सुनने वाले hello-world प्लेसहोल्डर हैं;
एजेंट, चैट UI, router handlers, index/ingestion, evaluator और scanner
अनुपस्थित हैं। प्लेसहोल्डर root अनुरोध का सफल होना यह सत्यापित नहीं करता कि `/chat`.
**आम समस्या:** जैसे संसाधन नामों को `retail-router` काम करने वाला कोड समझ लेना है।

### अभ्यास 2: वेक्टर कॉन्फ़िगरेशन का पता लगाएँ

**शुरुआती बिंदु:** ऊपर दिया गया index JSON।
**लक्ष्य:** field → profile → algorithm संबंध को समझना।
पहचानें कि अलग आउटपुट आयाम वाले embedding मॉडल पर जाने पर किन मानों को बदलना होगा, फिर
फ़ंक्शन की जाँच करें। `retrieve` फ़ंक्शन

**सफलता के मानदंड / बताएँ कि:** field को `dimensions` वास्तविक वेक्टर लंबाई के अनुसार बदलें;
को `vectorSearchProfile` घोषित profile और उसके algorithm के अनुरूप रखें;
query में `fields` वेक्टर फ़ील्ड का नाम होना चाहिए। embedding मॉडल बदलने पर मौजूदा दस्तावेज़ vectors
फिर से बनाएँ।
**आम समस्या:** असंगत vectors रखते हुए केवल मॉडल का नाम बदल देना।

### अभ्यास 3: विफलता परीक्षण परिभाषित करें

**शुरुआती बिंदु:** ज़िम्मेदारियों की तालिका।
**लक्ष्य:** झूठी सफलता को रोकना।
अनुपलब्ध inventory API, मेल खाते दस्तावेज़ों से रहित search index और HTTP 503 लौटाने वाले मूल्यांकन अनुरोध के लिए
अपेक्षित व्यवहार लिखें।

**सफलता के मानदंड / बताएँ कि:** इन्वेंट्री के मान गढ़े नहीं जाएँ; संदर्भ अनुपलब्ध होने पर स्पष्ट रूप से उत्तर देने से परहेज़ या
मामला आगे भेजा जाए; मूल्यांकन गुणवत्ता या सुरक्षा में सफल होने के बजाय transport विफलता की
रिपोर्ट करे। एप्लिकेशन बनाते समय चलाए जा सकने वाले परीक्षण जोड़ें।
**आम समस्या:** हर अपवाद को पकड़कर खाली उत्तर के साथ आगे बढ़ना।

## लागत, समस्या-निवारण और सफ़ाई

- खाली search indexes और प्लेसहोल्डर
  apps होने पर भी इन्फ्रास्ट्रक्चर पर लगातार शुल्क लगता है। वर्तमान क्षेत्रीय कीमतें देखें; “न्यूनतम” या मल्टी-रीजन का अर्थ मुफ़्त होना नहीं है।
- Token लागत मॉडल, cached/और uncached इनपुट, आउटपुट तथा डिप्लॉयमेंट SKU पर निर्भर करती है।
  रूटिंग से तभी बचत हो सकती है जब मापा गया वर्कलोड और गुणवत्ता के परिणाम इसे उचित ठहराएँ;
  60–80% की निश्चित बचत की गारंटी नहीं है।
- प्रोविज़न करने से पहले मॉडल की उपलब्धता और कोटा जाँचें; अनुमति,
  डिप्लॉयमेंट नाम, क्षेत्र, मॉडल संस्करण और API संस्करण से जुड़ी त्रुटियों में अंतर करें।
- गायब `setup-data.sh`, evaluator CLI या `pytest tests/` कमांड न चलाएँ।
  उनका कार्यान्वयन आपके डेवलपमेंट backlog का हिस्सा है।
- यह ढाँचा केवल ARM है: इसके
  [सत्यापन और सफ़ाई संबंधी निर्देशों का पालन करें](retail-multiagent-arm-template/README.md).
  `azd down` इन संसाधनों का प्रबंधन नहीं करता।

## संबंधित संसाधन

- [कार्यशील स्थानीय चैट सैंपल](../../../examples/azure-openai-chat)
- [कार्यशील दो-सेवा कंटेनर सैंपल](../../../examples/container-app/microservices)
- [AI Search वेक्टर indexes](https://learn.microsoft.com/azure/search/vector-search-how-to-create-index)
- [Container Apps दस्तावेज़](https://learn.microsoft.com/azure/container-apps/)
- [समस्या-निवारण](../docs/chapter-07-troubleshooting/common-issues.md)
- [समस्या की रिपोर्ट करें](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->