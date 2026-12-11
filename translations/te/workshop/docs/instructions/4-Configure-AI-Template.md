# 4. ఒక టెంప్లేట్‌ను కాన్ఫిగర్ చేయండి

> [!TIP]
> **ఈ మాడ్యూల్ ముగిసేసరికి, మీరు చేయగలిగేవి:**

    - [ ] Explain the purpose and structure of `azure.yaml`
    - [ ] Distinguish application services, infrastructure parameters, and lifecycle hooks
    - [ ] Configure the selected environment using inputs supported by the template
    - [ ] **Lab 4:** Review a configuration change before provisioning it

---

## 1. అసలు టెంప్లేట్‌తో ప్రారంభించండి

ప్రారంభించిన రిపాజిటరీలోని [`azure.yaml` AI ఏజెంట్లతో ప్రారంభించండి లో](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/azure.yaml) ఫైల్‌ను తెరవండి. అప్‌స్ట్రీమ్ టెంప్లేట్ ఈ వర్క్‌షాప్‌కు స్వతంత్రంగా మారవచ్చు. కింది **ఉద్ధరణ** నవంబర్ 4, 2026న తనిఖీ చేయబడింది; ఇది పూర్తి ఫైల్‌కు ప్రత్యామ్నాయం కాదు:

```yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json
name: azd-get-started-with-ai-agents
metadata:
  template: azd-get-started-with-ai-agents@2.5.0
requiredVersions:
  azd: ">=1.14.0"
services:
  api_and_frontend:
    project: ./src
    language: py
    host: containerapp
    docker:
      image: api_and_frontend
      remoteBuild: true
```

- `name` AZD ప్రాజెక్ట్‌ను గుర్తిస్తుంది; `metadata.template` టెంప్లేట్ సంస్కరణను నమోదు చేస్తుంది.
- `requiredVersions.azd` టెంప్లేట్‌కు అవసరమైన కనిష్ఠ వెర్షన్‌ను సూచిస్తుంది; పాత CLIనే కొనసాగించాలనే సిఫార్సు కాదు. ప్రస్తుతం మద్దతు ఉన్న AZD విడుదలను ఉపయోగించండి.
- `services` అప్లికేషన్ డిప్లాయ్‌మెంట్ లక్ష్యాలను నిర్వచిస్తుంది. ఈ టెంప్లేట్ తన Python API, ఫ్రంట్‌ఎండ్‌లను ఒకే Container Apps సర్వీస్‌గా డిప్లాయ్ చేస్తుంది.
- `project` దీనికి సంబంధించి ఉంటుంది `azure.yaml`.
- `remoteBuild` రిమోట్ కంటైనర్ బిల్డ్‌ను అభ్యర్థిస్తుంది. మీ గుర్తింపుకు ఇప్పటికీ అవసరమైన Azure అనుమతులు ఉండాలి.

టెంప్లేట్‌లోని Bicep ఫైళ్లు `infra/`లో, `services` జాబితాలో మాత్రమే కాకుండా, Microsoft Foundry, మోడల్ డిప్లాయ్‌మెంట్‌లు, స్టోరేజ్, ఐచ్ఛిక AI Search వంటి వనరులను ప్రకటిస్తాయి.

## 2. లైఫ్‌సైకిల్ హుక్స్‌ను అర్థం చేసుకోండి

పరిశీలించండి `hooks` విభాగాన్ని, దానిలో సూచించిన స్క్రిప్ట్‌లను టెంప్లేట్‌ను అమలు చేయడానికి ముందు పరిశీలించండి. సమీక్షించిన సంస్కరణలో ఇవి ఉన్నాయి:

| హుక్ | ఉద్దేశ్యం | ముఖ్యమైన ప్రవర్తన |
|------|---------|--------------------|
| `preup` | దీనికి ముందు టెంప్లేట్ ఎన్విరాన్‌మెంట్ ఇన్‌పుట్‌లను ధృవీకరించండి `up` వర్క్‌ఫ్లో | ప్లాట్‌ఫారమ్-నిర్దిష్ట షెల్ స్క్రిప్ట్‌లు విఫలమైతే వర్క్‌ఫ్లోను ఆపగలవు |
| `postdeploy` | అప్లికేషన్ డిప్లాయ్‌మెంట్ తర్వాత టెంప్లేట్-నిర్దిష్ట సెటప్‌ను అమలు చేయండి | పరిశీలించండి `continueOnError` మరియు స్క్రిప్ట్ అవుట్‌పుట్‌ను చూడండి; డిప్లాయ్‌మెంట్ విజయవంతమైందంటే ప్రతి సెటప్ పని విజయవంతమైందని నిర్ధారణ కాదు |

ఈ సంస్కరణలో **లేదు** పాత `postprovision` / `write_env` హుక్, ఇది మునుపటి వర్క్‌షాప్ మెటీరియల్‌లో చూపబడింది. ఇప్పుడు లేని స్క్రిప్ట్‌లకు హుక్ సూచనలను కాపీ చేయవద్దు.

హుక్ కీలు లైఫ్‌సైకిల్ ఈవెంట్‌లను ఎంచుకుంటాయి; `posix` మరియు `windows` ప్లాట్‌ఫారమ్ అమలులను ఎంచుకుంటాయి. `shell`, `run`, `interactive`, అలాగే `continueOnError` అమలును నియంత్రిస్తాయి. ఇవి మీ అనుమతులతో అమలయ్యే స్క్రిప్ట్‌లు కాబట్టి, అప్లికేషన్ కోడ్‌ను సమీక్షించినట్లే వీటినీ సమీక్షించండి.

పూర్తి లైఫ్‌సైకిల్ కోసం [AZD హుక్స్ డాక్యుమెంటేషన్‌ను](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility) చూడండి.

## 3. ఎన్విరాన్‌మెంట్ ఇన్‌పుట్‌లను ఇన్‌ఫ్రాస్ట్రక్చర్ వరకు అనుసరించండి

ప్రారంభించిన నమూనా రిపాజిటరీ నుంచి ఈ ఆదేశాలను అమలు చేయండి:

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

పరిశీలించండి `infra/main.parameters.json` టెంప్లేట్ నిజంగా ఏ ఎన్విరాన్‌మెంట్ వేరియబుల్స్‌ను ఉపయోగిస్తుందో తెలుసుకోవడానికి. ఏకపక్ష పేరును సెట్ చేసినంత మాత్రాన `azd env set` Azure వనరు ఆటోమేటిక్‌గా మారదు.

సమీక్షించిన డిఫాల్ట్‌లలో ఇవి ఉన్నాయి:

| ఇన్‌పుట్ | డిఫాల్ట్ / ఉద్దేశ్యం |
|-------|-------------------|
| `AZURE_AI_AGENT_MODEL_NAME` | `gpt-5-mini` |
| `AZURE_AI_AGENT_MODEL_VERSION` | `2025-08-07` |
| `AZURE_AI_AGENT_DEPLOYMENT_SKU` | `GlobalStandard` |
| `AZURE_AI_AGENT_DEPLOYMENT_CAPACITY` | `80`; కోటా యూనిట్లు మోడల్, డిప్లాయ్‌మెంట్ రకంపై ఆధారపడి ఉంటాయి |
| `AZURE_AI_EMBED_MODEL_NAME` | `text-embedding-3-small` |
| `AZURE_AI_EMBED_DIMENSIONS` | `1536` |
| `USE_APPLICATION_INSIGHTS` | `true` |
| `USE_AZURE_AI_SEARCH_SERVICE` | `false` |
| `ENABLE_AZURE_MONITOR_TRACING` | `false` |
| `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` | `false`; డేటా నిర్వహణను సమీక్షించే వరకు నిలిపి ఉంచండి |

ఇవి నమూనాకు ప్రత్యేకమైన ఇన్‌పుట్‌లు; ప్రపంచవ్యాప్తంగా వర్తించే AZD సెట్టింగ్‌లు కావు. మోడల్‌ను ఎంచుకునే ముందు [మోడల్, ప్రాంతం మద్దతు డాక్యుమెంటేషన్‌ను](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support) మరియు మీ సబ్‌స్క్రిప్షన్ కోటాను తనిఖీ చేయండి. ప్రతి కెపాసిటీ యూనిట్‌ను నిమిషానికి 1,000 టోకెన్‌లుగా భావించవద్దు.

వేరే చాట్ మోడల్‌ను ఎంచుకోవడానికి, దానికి అనుకూలమైన **పేరు, వెర్షన్, ఫార్మాట్, SKU, కెపాసిటీని అన్నింటినీ కలిపి అప్‌డేట్ చేయండి**, దీనిలోని మార్గదర్శకాలను అనుసరించి [నమూనాను అనుకూలీకరించడానికి](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md). పేరును మాత్రమే మార్చితే, వెర్షన్ లేదా డిప్లాయ్‌మెంట్ రకం అనుకూలంగా లేకుండా పోవచ్చు.

## 4. ల్యాబ్: ఐచ్ఛిక శోధన, ట్రేసింగ్‌ను ప్రారంభించండి

> [!WARNING]
> **ఈ సెట్టింగ్‌లు బిల్ చేయబడే వనరులను జోడించవచ్చు**

    Check the planned resources and current Azure prices first. Provisioning preview is not a cost estimator. Enabling search does not create your custom document index or ingest a product catalog automatically.

```bash
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd env set USE_APPLICATION_INSIGHTS true
azd env set ENABLE_AZURE_MONITOR_TRACING true

# Inspect the infrastructure changes and any configured preview hooks
azd provision --preview

# Apply the resource changes and deploy the application
azd up
```

ఇన్‌ఫ్రాస్ట్రక్చర్ మార్పులకు ప్రొవిజనింగ్ అవసరం; `azd deploy` మాత్రమే అప్లికేషన్ సర్వీస్‌లను డిప్లాయ్ చేస్తుంది. శోధన ఇండెక్సింగ్, మద్దతు ఉన్న రిట్రీవల్ ఎంపికల కోసం, [AI Search మార్గదర్శకాన్ని](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md)అనుసరించండి. మానిటరింగ్ కోసం, [ఆబ్జర్వబిలిటీ మార్గదర్శకాన్ని](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md).

వాస్తవ కస్టమర్ డేటాపై ప్రాంప్ట్/ప్రతిస్పందన కంటెంట్ క్యాప్చర్‌ను అవసరమైన సమ్మతి, యాక్సెస్ నియంత్రణలు, నిల్వ విధానం, సున్నిత సమాచార తొలగింపు లేకుండా ప్రారంభించవద్దు.

## ఇప్పటికే ఉన్న వనరులు,/CD

Foundry ప్రాజెక్ట్‌ను మళ్లీ ఉపయోగించడానికి, నమూనాలోని [ఇప్పటికే ఉన్న వనరుల సూచనలను](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md#use-existing-resources)అనుసరించండి. సెట్టింగ్‌ను `AZURE_EXISTING_AIPROJECT_RESOURCE_ID` మార్చితే డిప్లాయ్‌మెంట్ మార్గం మారుతుంది; ఆ సందర్భంలో టెంప్లేట్ మీ కోసం Application Insights లేదా AI Search‌ను సృష్టించదు. డిపెండెన్సీలు, పాత్ర కేటాయింపులు, మోడల్ డిప్లాయ్‌మెంట్‌లను స్పష్టంగా ధృవీకరించండి.

ఆ `pipeline.variables` విభాగం రూపొందించిన పైప్‌లైన్‌కు పంపే విలువలను నియంత్రిస్తుంది; ఇది సీక్రెట్‌ల నిల్వ స్థలం కాదు, Azure వనరులను సృష్టించదు. యాప్‌లో managed identityని, CI/CD కోసం OIDCని ప్రాధాన్యంగా ఉపయోగించండి. AZD ఎన్విరాన్‌మెంట్ ఫైళ్లు సాదా టెక్స్ట్‌లో ఉంటాయి; వాటిని కమిట్ చేయకూడదు.

AZD విశ్వసనీయంగా, స్థానికంగా సిద్ధం చేసిన dotenv ఫైల్‌ను దిగుమతి చేసుకోవడానికి మద్దతు ఇస్తుంది:

```bash
azd env set --file .env
```

దిగుమతి చేయడానికి ముందు ఆ ఫైల్‌ను సమీక్షించండి. సీక్రెట్‌లు ఉన్న ఎన్విరాన్‌మెంట్ ఫైళ్లను షేర్ చేసిన టెర్మినల్‌లలో లేదా CI లాగ్‌లలో ముద్రించవద్దు.

## 6. మీ అవగాహనను తనిఖీ చేసుకోండి

- ఏ `azure.yaml` సర్వీస్ అప్లికేషన్‌ను డిప్లాయ్ చేస్తుంది?
- మీరు మార్చిన ప్రతి విలువను ఏ ఇన్‌ఫ్రాస్ట్రక్చర్ పారామీటర్ ఉపయోగిస్తుంది?
- ఏ మార్పులకు కేవలం డిప్లాయ్‌మెంట్ కాకుండా ప్రొవిజనింగ్ అవసరం?
- ఎంచుకున్న ప్రాంతం, సబ్‌స్క్రిప్షన్ మోడల్‌కు, కోటాకు మద్దతు ఇస్తున్నాయా?
- అన్ని సెటప్ హుక్స్ విజయవంతమయ్యాయా, డిప్లాయ్ చేసిన అప్లికేషన్ ప్రవర్తనను మీరు ధృవీకరించగలరా?

దీనికి కొనసాగండి: [టెంప్లేట్‌ను అనుకూలీకరించండి](5-Customize-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->