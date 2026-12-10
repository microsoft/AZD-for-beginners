# Azure OpenAI Chat — स्थानिक CLI आणि AZD पायाभूत सुविधा

**स्तर:** मध्यम · **वेळ:** सेटअपसह 35–60 मिनिटे

हा नमुना तयार करतो **Azure OpenAI संसाधन आणि Key Vault**, आणि नंतर चालवतो
परस्परसंवादी Python chat CLI **तुमच्या मशीनवर**. तो वेब अनुप्रयोग होस्ट करत नाही
किंवा Container App होस्ट करत नाही. डीफॉल्ट मॉडेल आहे `gpt-4.1`, आवृत्ती `2025-04-14`, क्षमता
`GlobalStandard` २०. तरतूद करण्यापूर्वी
तुम्ही निवडलेल्या प्रदेशातील सध्याची उपलब्धता आणि कोटा तपासा; मॉडेलच्या जीवनचक्राच्या तारखा बदलू शकतात.

## शिकण्याची उद्दिष्टे

- Bicep आणि azd वापरून मॉडेलची पायाभूत सुविधा तयार करा.
- तैनातीच्या आउटपुटमध्ये API की न ठेवता Key Vault मधून ती मिळवा.
- Chat Completions विनंत्या पाठवा आणि संभाषणाचा इतिहास राखा.
- टोकनची संख्या आणि खर्चाच्या अंदाजांच्या मर्यादा समजून घ्या.

```mermaid
flowchart LR
    Deploy[azd provision + Bicep] --> AOAI[Azure OpenAI deployment]
    Deploy --> KV[Key Vault stores endpoint + API key]
    Shell[Your authenticated Azure CLI] -->|Read secret into local environment| KV
    Chat[Local Python chat CLI] -->|HTTPS + API key| AOAI
```

या नमुन्यात managed-identity runtime integration, बहुप्रादेशिक failover, सानुकूल
rate limiter, streaming mode किंवा होस्ट केलेली compute सुविधा नाही. OpenAI SDK
पुन्हा प्रयत्न करता येण्याजोग्या अपयशांसाठी दोन वेळांपर्यंत पुन्हा प्रयत्न करते; उरलेल्या त्रुटी CLI दाखवते.

## पूर्वतयारी

- सध्याचे स्थिर [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (पुनरावलोकनाच्या वेळी प्रकाशित झालेले प्रकाशन: 1.37.2).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.10+** (3.11 ची शिफारस) आणि virtual environment.
- Cognitive Services आणि Key Vault संसाधने तयार करण्याची, मॉडेल तैनात करण्याची आणि vault मधील secrets वाचण्याची परवानगी असलेली Azure subscription
  संसाधने, मॉडेल तैनात करणे आणि vault मधील secrets वाचणे.
- प्रादेशिक उपलब्धता आणि `GlobalStandard` यासाठीचा कोटा `gpt-4.1`. प्रवेशाच्या आवश्यकता
  subscription आणि वैशिष्ट्यानुसार बदलतात; मंजुरीसाठी निश्चित कालमर्यादा नाही.

```bash
azd version
az version
python --version
azd auth login
az login
```

ही स्वतंत्र प्रमाणीकरण सत्रे आहेत. खालील कमांड चालवण्यापूर्वी दोन्ही
साधनांमध्ये एकच subscription निवडा.

## जलद सुरुवात (Bash)

रिपॉझिटरीच्या मूळ निर्देशिकेतून चालवा:

```bash
cd examples/azure-openai-chat
azd env new myopenai
azd provision
```

समर्थित प्रदेश निवडा. यामुळे resource group, OpenAI खाते,
मॉडेल deployment, Key Vault आणि `openai-endpoint`/`openai-api-key` secrets तयार होतील.
तैनात करण्यासाठी **कोणत्याही सेवा नाहीत** मध्ये `azure.yaml`.

गुपित नसलेले आउटपुट लोड करा आणि secret सध्याच्या shell मध्ये मिळवा:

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

PowerShell मध्ये सक्रिय करण्यासाठी `.\.venv\Scripts\Activate.ps1` आणि environment
चल सेट करण्यासाठी `$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT`
(आणि मॉडेलसाठीही त्याचप्रमाणे). API की मिळवण्यासाठी वापरा
`$env:AZURE_OPENAI_API_KEY = az keyvault secret show --vault-name $KV_NAME --name openai-api-key --query value -o tsv`.
प्रथम `$KV_NAME = azd env get-value AZURE_KEY_VAULT_NAME` सेट करा.

API की छापू नका, commit करू नका किंवा issue अहवालात पेस्ट करू नका. CLI process
environment variables वाचते; ती **स्वतः** Key Vault secrets मिळवत नाही किंवा `.env` फाइल लोड करत नाही.
`config.py` सुरुवातीला endpoint, token limit आणि temperature यांची पडताळणी करते.

अपेक्षित आउटपुट (मजकूर आणि वापर बदलू शकतात):

```text
Azure OpenAI Chat Application
Model: gpt-4.1
...
You: Say hello in one sentence.
Assistant: Hello! How can I help you today?
[Tokens: ... | Cost: $...]
```

कमांड: `stats` एकूण दाखवते, `clear` संभाषणाचा इतिहास पुसते आणि
`quit`/`exit` सत्र संपवते. येथे `--stream`, `--show-tokens`, `tokens`,
किंवा `cost` कमांड नाहीत.

## deployment ची पडताळणी करा

वरील shell variables लोड केल्यानंतर:

```bash
curl --fail-with-body \
  "${AZURE_OPENAI_ENDPOINT%/}/openai/deployments/${AZURE_OPENAI_MODEL}/chat/completions?api-version=2024-10-21" \
  -H "Content-Type: application/json" \
  -H "api-key: $AZURE_OPENAI_API_KEY" \
  -d '{"messages":[{"role":"user","content":"Say hello!"}],"max_tokens":50}'

az keyvault secret list --vault-name "$KV_NAME" --query "[].name" -o table
```

यशस्वी: API HTTP 200 परत करते आणि त्यात `choices[0].message.content` आणि `usage`;
vault मध्ये `openai-api-key` आणि `openai-endpoint`यांची नोंद दिसते. यशस्वी ARM deployment
एवढ्यानेच inference ची पडताळणी होत नाही.

## फाइल्स आणि कॉन्फिगरेशन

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

तरतूद केलेले मॉडेल बदलण्यासाठी/आवृत्ती/क्षमता, मधील डीफॉल्ट मूल्ये संपादित करा
`infra/main.bicep` आणि चालवा `azd provision`सेट केल्याने `AZURE_OPENAI_MODEL` तुमच्या
shell मध्ये फक्त एखादे **अस्तित्वात असलेले deployment नाव**; निवडले जाते; त्यामुळे दुसरे मॉडेल तैनात होत नाही.

| रनटाइम व्हेरिएबल | डीफॉल्ट / स्रोत |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | आवश्यक; azd मधील गुपित नसलेले आउटपुट |
| `AZURE_OPENAI_API_KEY` | आवश्यक; Key Vault मधून मिळवा |
| `AZURE_OPENAI_MODEL` | `gpt-4.1`; Azure deployment नाव |
| `AZURE_OPENAI_MAX_TOKENS` | 800 (पडताळणीची मर्यादा 1–4096) |
| `AZURE_OPENAI_TEMPERATURE` | 0.7 (मर्यादा 0–2) |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | 0.002 USD; उदाहरणार्थ, cache न केलेल्या इनपुटचा दर |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | 0.008 USD; उदाहरणार्थ, आउटपुटचा दर |

## खर्च आणि सुरक्षिततेच्या मर्यादा

खर्चाचे प्रदर्शन हा **अंदाज**, आहे, Azure बिलिंग नाही. ते API टोकन
वापराला कॉन्फिगर केलेल्या दरांनी गुणते; cache केलेल्या इनपुटवरील सवलत,
प्रादेशिक/SKU मधील फरक, कर, किंमतीतील बदल किंवा अयशस्वी/पुन्हा प्रयत्न केलेल्या कॉल्सचा विचार करत नाही.
दुसरे मॉडेल किंवा SKU वापरताना **दोन्ही दर** बदला आणि सध्याची किंमत तपासा
[Azure OpenAI किंमत](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

उदाहरणार्थ, प्रत्येकी 500 cache न केलेले इनपुट टोकन आणि 200 आउटपुट टोकन असलेल्या 100 विनंत्यांचा खर्च
डीफॉल्ट दरांनुसार `100 × (500/1000 × .002 + 200/1000 × .008) = $0.26`.
Key Vault ऑपरेशन्स आणि/साठवणुकीचे वेगळे शुल्क असते. यासाठी ठरावीक $50/महिन्याचे
शुल्क नाही आणि टेम्पलेटमध्ये होस्ट केलेली compute सुविधाही नाही.

vault मध्ये deployment करणाऱ्या principal साठी access policy वापरली आहे; हे RBAC किंवा
managed-identity application चे उदाहरण नाही. शिकवण्यासाठी public endpoints आणि API-key authentication
वापरले आहेत. उत्पादनासाठी रूपांतर करण्यापूर्वी परवानग्या मर्यादित करा आणि योग्य identity/नेटवर्क
नियंत्रणे जोडा.

## प्रात्यक्षिक सराव

### १. संदर्भ तपासा आणि तो रीसेट करा

**सुरू करा:** CLI चालू असताना. **उद्दिष्ट:** इतिहास पाहणे.
“Cedar हा शब्द लक्षात ठेव,” असे सांगा; मग “मी तुला कोणता शब्द लक्षात ठेवायला सांगितला?” असे विचारा.
चालवा `stats`; दोन यशस्वी फेऱ्यांमध्ये देवाणघेवाण झालेले संदेश दोन मोजले गेले पाहिजेत.
चालवा `clear` आणि `stats`; देवाणघेवाण झालेले संदेश शून्य असले पाहिजेत (टोकनची एकूण संख्या मात्र तशीच राहते).
मॉडेल नेमके कोणते शब्द वापरेल हे निश्चित नसते.

### २. प्रतिसादाची मर्यादा बदला

**सुरू करा:** CLI मधून बाहेर पडा; तोच shell उघडा ठेवा.
चालवा `export AZURE_OPENAI_MAX_TOKENS=100`, पुन्हा सुरू करा `python src/chat.py`, आणि विचारा
azd चे थोडक्यात स्पष्टीकरण द्या. बॅनरमध्ये 100 दिसते का ते तपासा.
पुन्हा पूर्ववत करण्यासाठी वापरा `unset AZURE_OPENAI_MAX_TOKENS`. प्रतिसादाची मर्यादा कमी केल्याने आधीच पाठवलेल्या
इतिहासातील टोकनची संख्या कमी होत नाही.

### सामान्य समस्या

- **Environment variables गहाळ आहेत:** तरतूद प्रक्रियेमुळे shell मूल्ये निर्यात होत नाहीत;
  निर्यात करण्याच्या पायऱ्या पुन्हा करा. नवीन terminal उघडल्यावर ती पुन्हा सेट करावी लागतील.
- **Key Vault वाचताना 403 त्रुटी:** Azure CLI मधील subscription आणि/लॉगिन तसेच principal ची
  vault access policy मधील नोंद तपासा. policy मधील बदल लागू होण्यासाठी वेळ लागू शकतो.
- **inference मध्ये 404 त्रुटी:** deployment नाव, endpoint आणि deployment स्थिती तपासा.
- **inference मध्ये 429 त्रुटी:** rate limit रीसेट होईपर्यंत थांबा; प्रादेशिक मॉडेल कोटा तपासा.
  पुन्हा प्रयत्न करताना त्यांची पुनरावृत्ती होऊ नये म्हणून CLI अयशस्वी फेऱ्या इतिहासातून काढून टाकते.
- **संदर्भाची लांबी:** हा नमुना लांब संभाषणे कमी करत नाही; वापरा `clear`.
- **मॉडेल अनुपलब्ध/निवृत्त:** सध्याची मॉडेल उपलब्धता तपासा आणि
  मॉडेल/आवृत्ती/आणि SKU एकत्र अद्ययावत करा; API आवृत्ती आणि मॉडेल आवृत्ती या वेगळ्या सेटिंग्ज आहेत.

## साफसफाई आणि पुढील पावले

```bash
azd down
unset AZURE_OPENAI_API_KEY
```

Key Vault मधील soft-delete retention कालावधी सात दिवसांचा असतो; purge करण्यासाठी स्वतंत्र परवानग्या आवश्यक आहेत.
commit केलेला test suite नाही; अस्तित्वात नसलेली `pytest tests/` कमांड चालवू नका.
कोडचा विस्तार करण्यापूर्वी mock केलेल्या API चाचण्या जोडा.

[Container उदाहरणे](../../../../examples/container-app) · [Retail architecture blueprint](../retail-scenario.md) ·
[अभ्यासक्रमाचे मुख्य पान](../../README.md) · [समस्या नोंदवा](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->