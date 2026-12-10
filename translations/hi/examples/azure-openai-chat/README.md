# Azure OpenAI चैट — स्थानीय CLI और AZD इन्फ्रास्ट्रक्चर

**स्तर:** मध्यम · **समय:** सेटअप सहित 35–60 मिनट

यह नमूना एक **Azure OpenAI संसाधन और Key Vault**, का प्रावधान करता है, फिर
इंटरैक्टिव Python चैट CLI **आपकी मशीन पर चलाता है**. यह वेब एप्लिकेशन होस्ट नहीं करता
या Container App। डिफ़ॉल्ट मॉडल `gpt-4.1`, संस्करण `2025-04-14`, क्षमता
`GlobalStandard` 20 के साथ परिनियोजित होता है। प्रावधान करने से पहले अपने चुने हुए क्षेत्र में वर्तमान उपलब्धता और कोटा जाँचें; मॉडल के जीवनचक्र की तारीखें बदल सकती हैं।
अपने चुने हुए क्षेत्र में प्रावधान करने से पहले जाँचें; मॉडल के जीवनचक्र की तारीखें बदल सकती हैं।

## सीखने के उद्देश्य

- Bicep और azd से मॉडल इन्फ्रास्ट्रक्चर का प्रावधान करें।
- परिनियोजन आउटपुट में API key रखे बिना Key Vault से उसे प्राप्त करें।
- Chat Completions अनुरोध भेजें और बातचीत का इतिहास बनाए रखें।
- टोकन की गिनती और लागत अनुमानों की सीमाओं को समझें।

```mermaid
flowchart LR
    Deploy[azd provision + Bicep] --> AOAI[Azure OpenAI deployment]
    Deploy --> KV[Key Vault stores endpoint + API key]
    Shell[Your authenticated Azure CLI] -->|Read secret into local environment| KV
    Chat[Local Python chat CLI] -->|HTTPS + API key| AOAI
```

इस नमूने में managed-identity रनटाइम एकीकरण, बहु-क्षेत्र फ़ेलओवर, कस्टम
दर सीमाक, स्ट्रीमिंग मोड या होस्टेड कंप्यूट शामिल नहीं हैं। OpenAI SDK
दोबारा प्रयास योग्य विफलताओं पर अधिकतम दो बार पुनः प्रयास करता है; CLI बाकी त्रुटियाँ दिखाता है।

## आवश्यकताएँ

- वर्तमान स्थिर [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (समीक्षा के समय प्रकाशित रिलीज़: 1.37.2).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.10+** (3.11 की अनुशंसा की जाती है) और एक वर्चुअल एनवायरनमेंट।
- ऐसी Azure सदस्यता जिसमें Cognitive Services और Key Vault
  संसाधन बनाने, मॉडल परिनियोजित करने और वॉल्ट के सीक्रेट पढ़ने की अनुमति हो।
- क्षेत्रीय उपलब्धता और `GlobalStandard` कोटा `gpt-4.1`। पहुँच की आवश्यकताएँ
  सदस्यता और सुविधा पर निर्भर करती हैं; स्वीकृति की समय-सीमा की कोई गारंटी नहीं है।

```bash
azd version
az version
python --version
azd auth login
az login
```

ये अलग-अलग प्रमाणीकरण सत्र हैं। नीचे दिए गए कमांड चलाने से पहले दोनों
टूल में एक ही सदस्यता चुनें।

## त्वरित शुरुआत (Bash)

रिपॉज़िटरी के रूट से चलाएँ:

```bash
cd examples/azure-openai-chat
azd env new myopenai
azd provision
```

समर्थित क्षेत्र चुनें। प्रावधान करने पर एक संसाधन समूह, OpenAI खाता,
मॉडल परिनियोजन, Key Vault और `openai-endpoint`/`openai-api-key` सीक्रेट बनते हैं।
परिनियोजित करने के लिए कोई **सेवाएँ नहीं हैं** में `azure.yaml`.

गैर-सीक्रेट आउटपुट लोड करें और सीक्रेट को अपने मौजूदा शेल में प्राप्त करें:

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
KV_NAME="$(azd env get-value AZURE_KEY_VAULT_NAME)"
export AZURE_OPENAI_API_KEY="$(az keyvault secret show \
  --vault-name "$KV_NAME" --name openai-api-key --query value --output tsv)"

python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

PowerShell में, सक्रिय करने के लिए `.\.venv\Scripts\Activate.ps1` का उपयोग करें और एनवायरनमेंट
वेरिएबल इस तरह सेट करें: `$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT`
(और मॉडल के लिए भी इसी तरह)। API key प्राप्त करने के लिए उपयोग करें
`$env:AZURE_OPENAI_API_KEY = az keyvault secret show --vault-name $KV_NAME --name openai-api-key --query value -o tsv`.
पहले सेट करें `$KV_NAME = azd env get-value AZURE_KEY_VAULT_NAME` ।

API key को प्रिंट, कमिट या इश्यू रिपोर्ट में पेस्ट न करें। CLI प्रोसेस
एनवायरनमेंट वेरिएबल पढ़ता है; यह **नहीं** Key Vault सीक्रेट प्राप्त करता या `.env` फ़ाइलें लोड करता है।
`config.py` स्टार्टअप पर एंडपॉइंट, टोकन सीमा और तापमान की पुष्टि करता है।

अपेक्षित आउटपुट (कंटेंट और उपयोग अलग-अलग हो सकते हैं):

```text
Azure OpenAI Chat Application
Model: gpt-4.1
...
You: Say hello in one sentence.
Assistant: Hello! How can I help you today?
[Tokens: ... | Cost: $...]
```

कमांड: `stats` कुल दिखाता है, `clear` बातचीत का इतिहास मिटाता है, और
`quit`/`exit` सत्र समाप्त करता है। कोई `--stream`, `--show-tokens`, `tokens`,
या `cost` कमांड नहीं हैं।

## परिनियोजन की पुष्टि करें

ऊपर दिए गए शेल वेरिएबल लोड करने के बाद:

```bash
curl --fail-with-body \
  "${AZURE_OPENAI_ENDPOINT%/}/openai/deployments/${AZURE_OPENAI_MODEL}/chat/completions?api-version=2024-10-21" \
  -H "Content-Type: application/json" \
  -H "api-key: $AZURE_OPENAI_API_KEY" \
  -d '{"messages":[{"role":"user","content":"Say hello!"}],"max_tokens":50}'

az keyvault secret list --vault-name "$KV_NAME" --query "[].name" -o table
```

सफलता: API HTTP 200 लौटाता है, जिसमें `choices[0].message.content` और `usage`;
वॉल्ट में `openai-api-key` और `openai-endpoint`मौजूद हैं। सफल ARM परिनियोजन
अपने आप अनुमान चलने की पुष्टि नहीं करता।

## फ़ाइलें और कॉन्फ़िगरेशन

```text
azure.yaml                         # Infrastructure-only AZD project
infra/main.bicep                   # Subscription deployment
infra/main.parameters.json         # Environment, location, principal ID
infra/resources/openai.bicep       # Account + model
infra/resources/keyvault.bicep     # Vault + deploying user's secret access policy
infra/resources/secrets.bicep      # Writes secrets, no key output
src/chat.py                        # Interactive CLI
src/config.py                      # Environment validation
src/requirements.txt               # Python packages
```

प्रावधान किए गए मॉडल का/संस्करण/या क्षमता बदलने के लिए, डिफ़ॉल्ट मानों को
`infra/main.bicep` में संपादित करें और चलाएँ `azd provision`। `AZURE_OPENAI_MODEL` अपने
शेल में सेट करने से केवल **मौजूदा परिनियोजन नाम**; चुना जाता है; इससे कोई दूसरा मॉडल परिनियोजित नहीं होता।

| रनटाइम वेरिएबल | डिफ़ॉल्ट / स्रोत |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | आवश्यक; azd का गैर-सीक्रेट आउटपुट |
| `AZURE_OPENAI_API_KEY` | आवश्यक; Key Vault से प्राप्त करें |
| `AZURE_OPENAI_MODEL` | `gpt-4.1`; Azure परिनियोजन का नाम |
| `AZURE_OPENAI_MAX_TOKENS` | 800 (मान्य सीमा 1–4096) |
| `AZURE_OPENAI_TEMPERATURE` | 0.7 (सीमा 0–2) |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | 0.002 USD; केवल उदाहरण के लिए, बिना कैश वाले इनपुट की दर |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | 0.008 USD; केवल उदाहरण के लिए, आउटपुट की दर |

## लागत और सुरक्षा की सीमाएँ

लागत का प्रदर्शन एक **अनुमान है**, Azure बिलिंग नहीं। इसमें API टोकन
उपयोग को कॉन्फ़िगर की गई दरों से गुणा किया जाता है और कैश किए गए इनपुट की छूट,
क्षेत्रीय/SKU के अंतर, कर, कीमतों में बदलाव या विफल/अनुरोधों पर दोबारा किए गए प्रयासों का हिसाब नहीं रखा जाता।
दूसरे मॉडल या SKU का उपयोग करते समय **दोनों दरें** बदलें और वर्तमान दरें जाँचें:
[Azure OpenAI की कीमतें](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

उदाहरण के लिए, डिफ़ॉल्ट दरों पर हर अनुरोध में 500 बिना कैश किए गए इनपुट और 200 आउटपुट टोकन वाले 100 अनुरोधों की लागत
होगी `100 × (500/1000 × .002 + 200/1000 × .008) = $0.26`.
Key Vault की कार्रवाइयों/और स्टोरेज के अलग शुल्क लगते हैं। कोई निश्चित $50/मासिक
शुल्क नहीं है; इस स्थानीय CLI और टेम्पलेट में होस्टेड कंप्यूट भी नहीं है।

वॉल्ट में परिनियोजन करने वाले प्रिंसिपल के लिए एक्सेस पॉलिसी है; यह RBAC या
managed-identity एप्लिकेशन का उदाहरण नहीं है। सिखाने के उद्देश्य से सार्वजनिक एंडपॉइंट और API-key प्रमाणीकरण
का उपयोग किया गया है। अनुमतियाँ सीमित करें और उपयुक्त पहचान तथा/नेटवर्क
नियंत्रण जोड़ें, फिर इसे प्रोडक्शन के लिए अपनाएँ।

## व्यावहारिक अभ्यास

### 1. संदर्भ की पुष्टि करें और उसे रीसेट करें

**CLI शुरू:** करें। **लक्ष्य:** इतिहास देखें।
कहें “शब्द cedar याद रखना,” फिर पूछें “मैंने तुमसे कौन-सा शब्द याद रखने को कहा था?”
चलाएँ `stats`; दो सफल टर्न में आदान-प्रदान किए गए संदेशों की संख्या दो होनी चाहिए।
चलाएँ `clear` और `stats`; आदान-प्रदान किए गए संदेशों की संख्या शून्य होनी चाहिए (टोकन का कुल योग बना रहता है).
मॉडल के सटीक शब्दों की गारंटी नहीं होती।

### 2. जवाब की सीमा बदलें

**शुरू करें:** CLI से बाहर निकलें और वही शेल खुला रखें।
चलाएँ `export AZURE_OPENAI_MAX_TOKENS=100`, फिर से शुरू करें `python src/chat.py`और पूछें
azd की संक्षिप्त व्याख्या। जाँचें कि बैनर में 100 दिख रहा है।
इसे वापस पहले जैसा करने के लिए चलाएँ `unset AZURE_OPENAI_MAX_TOKENS`। जवाब की छोटी सीमा से
पहले से भेजे गए इतिहास के टोकन कम नहीं होते।

### आम समस्याएँ

- **एनवायरनमेंट वेरिएबल मौजूद नहीं हैं:** प्रावधान करने से शेल वेरिएबल एक्सपोर्ट नहीं होते;
  एक्सपोर्ट के चरण दोहराएँ। नए टर्मिनल में उन्हें फिर से सेट करना होगा।
- **Key Vault पढ़ने पर 403:** Azure CLI की सदस्यता/लॉगिन और वॉल्ट की एक्सेस पॉलिसी में
  प्रिंसिपल की पुष्टि करें। पॉलिसी में बदलाव लागू होने में समय लग सकता है।
- **अनुमान चलाने पर 404:** परिनियोजन का नाम, एंडपॉइंट और परिनियोजन की स्थिति जाँचें।
- **अनुमान चलाने पर 429:** दर सीमा रीसेट होने तक प्रतीक्षा करें; क्षेत्रीय मॉडल कोटा जाँचें।
  CLI विफल टर्न को इतिहास से हटा देता है, इसलिए दोबारा प्रयास करने पर वे डुप्लिकेट नहीं होते।
- **संदर्भ की लंबाई:** यह नमूना लंबी बातचीत को छोटा नहीं करता; उपयोग करें `clear`.
- **मॉडल अनुपलब्ध/या सेवानिवृत्त:** वर्तमान मॉडल उपलब्धता देखें और
  मॉडल/संस्करण/और SKU—तीनों को साथ में अपडेट करें; API संस्करण और मॉडल संस्करण अलग-अलग सेटिंग हैं।

## साफ़ करें और आगे बढ़ें

```bash
azd down
unset AZURE_OPENAI_API_KEY
```

Key Vault में सॉफ्ट-डिलीट प्रतिधारण अवधि सात दिन है; स्थायी रूप से मिटाने के लिए अलग अनुमतियाँ चाहिए।
कोई कमिट किया हुआ टेस्ट सूट नहीं है; ऐसा `pytest tests/` कमांड न चलाएँ जो मौजूद ही नहीं है।
कोड का विस्तार करने से पहले नकली API परीक्षण जोड़ें।

[कंटेनर के उदाहरण](../../../../examples/container-app) · [रिटेल आर्किटेक्चर ब्लूप्रिंट](../retail-scenario.md) ·
[कोर्स का होम पेज](../../README.md) · [समस्या की रिपोर्ट करें](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->