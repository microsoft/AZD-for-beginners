# మీ స్వంత azd టెంప్లేట్‌ను రూపొందించడం

**అధ్యాయ నావిగేషన్:**
- **📚 కోర్సు హోమ్**: [ప్రారంభకుల కోసం AZD](../../README.md)
- **📖 ప్రస్తుత అధ్యాయం**: అధ్యాయం 4 - కోడ్‌గా మౌలిక సదుపాయాలు & డిప్లాయ్‌మెంట్
- **⬅మునుపటి**: [డిప్లాయ్‌మెంట్ గైడ్](deployment-guide.md)
- **🚀 తదుపరి అధ్యాయం**: [అధ్యాయం 5: మల్టీ-ఏజెంట్ పరిష్కారాలు](../chapter-05-multi-agent/README.md)

> సమీక్షించినది `azd 1.37.2` (నవంబర్ 2026). ఇది ఒక **కొన్ని ఫైళ్లు మాత్రమే ఉన్న టెంప్లేట్ రచనా మార్గదర్శకం**, ఇది పూర్తి టెంప్లేట్ కాదు: మీరు అప్లికేషన్ కోడ్‌ను అందించి `modules/web.bicep` దాని ఎన్విరాన్‌మెంట్, రిజిస్ట్రీ, Container App, మరియు అవుట్‌పుట్‌లను పూర్తి చేయాలి; ఆ తర్వాతే డిప్లాయ్ చేయాలి. ఈ సమీక్షలో Azure ప్రొవిజనింగ్ అమలు చేయలేదు.

## పరిచయం

ఇప్పటివరకు మీరు *ఉపయోగించారు* టెంప్లేట్‌లను `azd init --template <name>`. కానీ మీ బృందానికి నచ్చిన ప్రాజెక్ట్ నిర్మాణం—ఉదాహరణకు Cosmos DB మరియు సరైన మానిటరింగ్‌తో కూడిన Container App—మీకు లభించిన తర్వాత, దాన్ని మీ స్వంత పునర్వినియోగ టెంప్లేట్‌గా మార్చాలనుకుంటారు. టెంప్లేట్ అనేది azd చదవగలిగే ముందుగా నిర్ణయించిన నిర్మాణం గల Git రిపాజిటరీ మాత్రమే. ఈ పాఠం మొదటి నుంచి ఒకదాన్ని ఎలా నిర్మించాలో, పరీక్షించాలో, మరియు (ఐచ్ఛికంగా) కమ్యూనిటీ గ్యాలరీలో ప్రచురించాలో చూపిస్తుంది.

## అభ్యాస లక్ష్యాలు

ఈ పాఠం ముగిసే సమయానికి, మీరు:
- ఒక ఫోల్డర్‌ను "azd టెంప్లేట్"గా మార్చేది ఏమిటో అర్థం చేసుకుంటారు
- అవసరమైన ఫైళ్లు మరియు ఫోల్డర్ నిర్మాణం తెలుసుకుంటారు
- ఒక `azure.yaml` మరియు `infra/` ఇతరులు పునర్వినియోగించగలిగేలా చేర్చుతారు
- పంచుకునే ముందు మీ టెంప్లేట్‌ను స్థానికంగా పరీక్షిస్తారు
- దాన్ని ప్రచురించి (ఐచ్ఛికంగా) Awesome AZD‌కు సమర్పిస్తారు

## అభ్యాస ఫలితాలు

ఈ పాఠాన్ని పూర్తి చేసిన తర్వాత, మీరు వీటిని చేయగలరు:
- కొత్త టెంప్లేట్ రిపాజిటరీకి ప్రారంభ నిర్మాణాన్ని సృష్టించడం
- ఏ సబ్‌స్క్రిప్షన్‌లోనైనా పనిచేసేలా మౌలిక సదుపాయాలకు పారామీటర్లు ఇవ్వడం
- దీనితో టెంప్లేట్‌ను ధృవీకరించడం `azd init` మరియు `azd up`
- కమ్యూనిటీ గ్యాలరీకి అవసరమైన మెటాడేటాను జోడించడం

---

## టెంప్లేట్ అంటే నిజంగా ఏమిటి?

azd టెంప్లేట్ అనేది **ఒక Git రిపాజిటరీ** ఇందులో కనీసం ఇవి ఉంటాయి:

| ఫైల్ / ఫోల్డర్ | ప్రయోజనం | అవసరమా? |
|---------------|---------|-----------|
| `azure.yaml` | సేవలు, హోస్ట్‌లు, మరియు ఇన్‌ఫ్రా ప్రొవైడర్‌ను వివరిస్తుంది | ✅ అవును |
| `infra/` | Bicep లేదా Terraform ప్రొవిజనింగ్ నిర్వచనాలు | ఈ స్పష్టమైన IaC ఉదాహరణకు అవసరం; రూపొందించిన మౌలిక సదుపాయాల ప్రాజెక్టులు దీన్ని వదిలేయవచ్చు |
| `src/` (లేదా మీ కోడ్) | azd డిప్లాయ్ చేసే అప్లికేషన్ కోడ్ | సోర్స్-ఆధారిత సేవలకు అవసరం; అన్ని టెంప్లేట్‌లలో అప్లికేషన్ కోడ్ ఉండదు |
| `README.md` | టెంప్లేట్‌ను ఎలా ఉపయోగించాలి | ✅ బలంగా సిఫార్సు చేయబడింది |
| `.azdo/` లేదా `.github/` | CI/CD పైప్‌లైన్ నిర్వచనాలు | ఐచ్ఛికం |
| `.devcontainer/` | పునరుత్పాదించగల డెవలప్‌మెంట్ ఎన్విరాన్‌మెంట్ | ఐచ్ఛికం |
| `azure.yaml` `metadata` | టెంప్లేట్ గుర్తింపు/టెలిమెట్రీ సమాచారం | సిఫార్సు చేయబడింది; Git రిపాజిటరీని ప్రచురించడానికి ఇది అవసరం లేదు |

ఇందులో ప్రత్యేక మాయాజాలం ఏమీ లేదు: మీరు `azd init --template you/your-repo`ను అమలు చేసినప్పుడు, azd రిపోను క్లోన్ చేసి చదువుతుంది `azure.yaml`.

---

## దశ 1: రిపాజిటరీకి ప్రారంభ నిర్మాణం సృష్టించండి

ఫోల్డర్ నిర్మాణాన్ని చేతితో సృష్టించండి లేదా కనిష్ఠ టెంప్లేట్‌తో ప్రారంభించి దాన్ని సవరించండి:

```bash
mkdir my-azd-template && cd my-azd-template
git init

# Create the standard layout
mkdir -p src infra
```

సాధారణంగా పూర్తయిన నిర్మాణం ఇలా ఉంటుంది:

```
my-azd-template/
├── azure.yaml              # ← template definition
├── README.md               # ← how to use it
├── infra/
│   ├── main.bicep          # entry point
│   ├── main.parameters.json
│   └── modules/
│       └── web.bicep
├── src/
│   └── app/                # your application code
└── .github/
    └── workflows/
        └── azure-dev.yml   # optional CI/CD
```

---

## దశ 2: వ్రాయండి `azure.yaml`

ఇది టెంప్లేట్‌లోని ప్రధాన భాగం. ఏమి డిప్లాయ్ చేయాలో, ఎలా చేయాలో ఇది azd‌కు చెబుతుంది:

```yaml
# azure.yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json
name: my-azd-template
metadata:
  template: my-azd-template@1.0.0   # name@version — used by the gallery and telemetry
infra:
  provider: bicep                   # built-in alternative: terraform
  path: infra
services:
  web:
    project: ./src/app
    language: js                    # js | python | dotnet | java | go
    host: containerapp              # appservice | containerapp | function | aks | staticwebapp
```

> ఈ `metadata.template` ఫీల్డ్‌ను గ్యాలరీ టెలిమెట్రీ వినియోగాన్ని లెక్కించడానికి ఉపయోగిస్తుంది. ఈ `name@version` పద్ధతిని అనుసరించండి.

---

## దశ 3: మౌలిక సదుపాయాలకు పారామీటర్లు ఇవ్వండి

ఒక *పునర్వినియోగ* టెంప్లేట్‌కు అత్యంత ముఖ్యమైన నియమం: **పేర్లు, ప్రాంతాలు లేదా సబ్‌స్క్రిప్షన్-నిర్దిష్ట విలువలను ఎప్పుడూ హార్డ్‌కోడ్ చేయవద్దు.** పారామీటర్లు మరియు రిసోర్స్ టోకెన్ పద్ధతిని ఉపయోగించండి, తద్వారా అదే టెంప్లేట్ ఎవరి సబ్‌స్క్రిప్షన్‌లోనైనా పనిచేస్తుంది.

```bicep
// infra/main.bicep
targetScope = 'subscription'

@minLength(1)
@description('Primary location for all resources')
param location string

@minLength(1)
@maxLength(64)
@description('Name of the environment (used to generate resource names)')
param environmentName string

// Generate globally-unique, stable names from the environment + subscription
var resourceToken = uniqueString(subscription().id, environmentName, location)
var tags = { 'azd-env-name': environmentName }

resource rg 'Microsoft.Resources/resourceGroups@2021-04-01' = {
  name: 'rg-${environmentName}'
  location: location
  tags: tags
}

module web 'modules/web.bicep' = {
  name: 'web'
  scope: rg
  params: {
    name: 'app-${resourceToken}'
    location: location
    tags: tags
  }
}

output SERVICE_WEB_ENDPOINT_URL string = web.outputs.uri
```

ఈ టెంప్లేట్‌కు అనుకూలంగా ఉండేలా చేసే రెండు అంశాలు:

1. **`azd-env-name` ట్యాగ్** — ప్రతి ఎన్విరాన్‌మెంట్‌కు వనరులను ట్రాక్ చేసి శుభ్రం చేయడానికి azd దీన్ని ఉపయోగిస్తుంది.
2. **`uniqueString(...)` రిసోర్స్ టోకెన్** — ఢీకొనే అవకాశాన్ని తగ్గించే స్థిరమైన హ్యాష్ ప్రత్యయాన్ని సృష్టిస్తుంది; ఇది ప్రపంచవ్యాప్త ప్రత్యేకతకు హామీ కాదు.

లేని `modules/web.bicep` తప్పనిసరిగా అంగీకరించాలి `name`, `location`, అలాగే `tags`, Container Apps ఎన్విరాన్‌మెంట్‌ను ప్రొవిజన్ చేయాలి/రిజిస్ట్రీ మరియు యాప్‌ను, యాప్‌కు ట్యాగ్ జోడించి `azd-service-name: web`, మరియు ఎగుమతి చేయాలి `uri`. ఎంచుకున్న బిల్డ్/డిప్లాయ్ విధానానికి అవసరమైన రిజిస్ట్రీ విలువలను కూడా అందుబాటులో ఉంచాలి (ఉదాహరణకు `AZURE_CONTAINER_REGISTRY_ENDPOINT` రూట్ మాడ్యూల్ నుంచి). ఎండ్‌పాయింట్ అవుట్‌పుట్ మాత్రమే ఇవ్వడం వల్ల సర్వీస్ డిస్కవరీ, అప్లికేషన్ సెట్టింగ్‌లు లేదా రిజిస్ట్రీ ఆథెంటికేషన్ అనుసంధానం కావు.

ఎన్విరాన్‌మెంట్ నుంచి azd చొప్పించే విలువలను చదివే సరిపోలే పారామీటర్ల ఫైల్‌ను అందించండి:

కింది వాటిని ఇలా సేవ్ చేయండి `infra/main.parameters.json`:

```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": { "value": "${AZURE_ENV_NAME}" },
    "location": { "value": "${AZURE_LOCATION}" }
  }
}
```

azd స్వయంచాలకంగా భర్తీ చేస్తుంది `${AZURE_ENV_NAME}` మరియు `${AZURE_LOCATION}` ప్రస్తుత ఎన్విరాన్‌మెంట్ నుంచి.

---

## దశ 4: మీ టెంప్లేట్‌ను స్థానికంగా పరీక్షించండి

పంచుకునే ముందు, శుభ్రమైన స్థితి నుంచి టెంప్లేట్ పనిచేస్తుందని నిరూపించండి.

**స్థానిక ఫోల్డర్ నుంచి పరీక్షించండి** (Git push అవసరం లేదు):

```bash
# From an empty directory, initialize using your local template path
mkdir /tmp/test-run && cd /tmp/test-run
azd init --template /path/to/my-azd-template .

# Provision + deploy end to end
azd auth login
azd up
```

**ఆపై తొలగింపు ప్రక్రియను పరీక్షించండి**—మంచి టెంప్లేట్ అన్నింటినీ పూర్తిగా శుభ్రం చేస్తుంది:

```bash
azd down --force --purge
```

ఒకవేళ `azd down` వనరులను మిగిల్చితే, ఎన్విరాన్‌మెంట్‌ను తనిఖీ చేయండి/రిసోర్స్-గ్రూప్ గుర్తింపు, బాహ్య/షేర్ చేసిన వనరులు, అనుమతులు, లాక్‌లు, మరియు purge protection. `--purge` స్థానిక `.azure/` స్థితిని తొలగించదు.

> **చిట్కా:** అవసరమైన అన్ని ఫైళ్లను అందించిన తర్వాత, ముందుగా అమలు చేయండి `azd provision --preview` . ప్రివ్యూకు ముందు హుక్స్‌ను పరిశీలించండి, ఎందుకంటే అవి ప్రభావం చూపే కమాండ్లను అమలు చేయవచ్చు. ప్రివ్యూ అనేది ధర అంచనా కాదు లేదా ప్రొవిజనింగ్ విజయవంతమవుతుందనే హామీ కాదు.

---

## దశ 5: టెంప్లేట్‌ను ప్రచురించండి

రిపాజిటరీని GitHub‌కు పుష్ చేయండి (ఇతరులు ఉపయోగించాలనుకుంటే పబ్లిక్‌గా ఉంచండి):

```bash
# Return to the SOURCE template folder, not /tmp/test-run.
# Review .gitignore and staged content; never commit .azure/ or secrets.
git add azure.yaml infra src README.md .gitignore
git commit -m "Add reusable azd template"
gh repo create my-azd-template --public --source=. --push
```

ఇప్పుడు ఎవరైనా దీన్ని ఉపయోగించవచ్చు:

```bash
azd init --template your-github-username/my-azd-template .
```

---

## దశ 6 (ఐచ్ఛికం): Awesome AZD‌కు సమర్పించండి

ఈ [Awesome AZD గ్యాలరీ](https://azure.github.io/awesome-azd/) కమ్యూనిటీ టెంప్లేట్‌లను జాబితా చేస్తుంది. జాబితాలో చేరేందుకు మీ రిపోలో ఇవి ఉండాలి:

- ✅ స్పష్టమైన `README.md` ముందస్తు అవసరాలు, నిర్మాణ రేఖాచిత్రం, మరియు ఖర్చు వివరాలతో
- ✅ పనిచేసే `azure.yaml` తో `metadata.template`
- ✅ కొత్త సబ్‌స్క్రిప్షన్‌లో సజావుగా ప్రొవిజన్ అయ్యే మౌలిక సదుపాయాలు
- ✅ ఒక `LICENSE` ఫైల్
- ✅ (సిఫార్సు చేయబడింది) ఒక `.devcontainer/` ఒక-క్లిక్ Codespaces కోసం

గ్యాలరీ డేటా ఫైల్‌కు మీ టెంప్లేట్‌ను జోడించే pull request‌ను తెరిచి, వద్ద ఉన్న సహకార మార్గదర్శినిని అనుసరించి సమర్పించండి [Awesome AZD రిపాజిటరీ](https://github.com/Azure/awesome-azd).

---

## సాధారణ సమస్యలు

| సమస్య | పరిష్కారం |
|---------|-----|
| హార్డ్‌కోడ్ చేసిన రిసోర్స్ పేర్లు | ఉపయోగించండి `uniqueString()` రిసోర్స్ టోకెన్ |
| `azd down` వనరులు మిగిలిపోతాయి | ప్రతి వనరుకు ట్యాగ్ జోడించండి (లేదా రిసోర్స్ గ్రూప్‌కు) తో `azd-env-name` |
| టెంప్లేట్ మీకు పనిచేస్తుంది, ఇతరులకు విఫలమవుతుంది | సబ్‌స్క్రిప్షన్ IDలు, టెనెంట్ IDలు, మరియు ప్రాంత అంచనాలను తొలగించండి |
| అవుట్‌పుట్‌లు యాప్‌కు అనుసంధానించబడలేదు | సరిపోల్చండి `azd-service-name`/`resourceName` డిప్లాయ్‌మెంట్ కోసం, మరియు అవుట్‌పుట్‌లను యాప్ సెట్టింగ్‌లకు స్పష్టంగా మ్యాప్ చేయండి |
| గ్యాలరీ సమర్పణ తిరస్కరించబడింది | జోడించండి `README.md`, `LICENSE`, అలాగే `metadata.template` |

---

## సారాంశం

- టెంప్లేట్ అనేది కేవలం Git రిపో మాత్రమే, అందులో `azure.yaml`, `infra/`, మరియు మీ కోడ్ ఉంటాయి.
- పేర్లు, ప్రాంతాలు, IDలు అన్నింటికీ పారామీటర్లు ఇవ్వండి—అది ఎక్కడైనా అమలయ్యేలా.
- వనరులకు ఎల్లప్పుడూ ట్యాగ్ జోడించండి `azd-env-name` తద్వారా `azd down` పనిచేస్తుంది.
- స్థానికంగా పరీక్షించండి `azd init --template <local-path>` ప్రచురించే ముందు.
- Awesome AZD‌కు సమర్పించడానికి మెటాడేటా మరియు README జోడించండి.

---

## 🔗 నావిగేషన్

| దిశ | వనరు |
|-----------|----------|
| **మునుపటి** | [డిప్లాయ్‌మెంట్ గైడ్](deployment-guide.md) |
| **అధ్యాయ హోమ్** | [అధ్యాయం 4: కోడ్‌గా మౌలిక సదుపాయాలు](README.md) |
| **తదుపరి అధ్యాయం** | [అధ్యాయం 5: మల్టీ-ఏజెంట్ పరిష్కారాలు](../chapter-05-multi-agent/README.md) |

## 📖 సంబంధిత వనరులు

- [వనరుల ప్రొవిజనింగ్](provisioning.md)
- [Awesome AZD గ్యాలరీ](https://azure.github.io/awesome-azd/)
- [అధికారిక azd టెంప్లేట్ డాక్యుమెంటేషన్](https://learn.microsoft.com/azure/developer/azure-developer-cli/make-azd-compatible)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->