# 3. టెంప్లేట్‌ను విడమరచి అర్థం చేసుకోండి

> [!TIP]
> **ఈ మాడ్యూల్ పూర్తయ్యే సమయానికి, మీరు చేయగలిగేవి:**

    - [ ] Use GitHub Copilot and optional MCP tools for Azure documentation and read-only exploration
    - [ ] Identify the template's application, infrastructure, configuration, and test entry points
    - [ ] Verify generated explanations against actual repository files
    - [ ] **Lab 3:** Trace one request and one configuration input through the project

---

## 1. GitHub Copilotను సక్రియం చేయండి

ప్రారంభించిన AI నమూనాను VS Codeలో తెరిచి, [GitHub Copilot](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode)ను సక్రియం చేయండి. అర్హతగల ప్లాన్ ఉన్న ఖాతాతో సైన్ ఇన్ చేయండి; వినియోగ పరిమితులు మారవచ్చు. మార్పులకు అనుమతి ఇచ్చే ముందు రిపాజిటరీని వివరించమని Copilotను అడగండి.

### ఐచ్ఛిక MCP సర్వర్‌లు

ఈ సేవలు అదనపు సాధనాలను అందించగలవు:

- [Azure MCP Server](https://learn.microsoft.com/azure/developer/azure-mcp-server/overview)
- [Microsoft Learn MCP Server](https://learn.microsoft.com/training/support/mcp)

VS Codeలో, [MCP కాన్ఫిగరేషన్ మార్గదర్శకాన్ని](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) సమీక్షించి, అవసరమైతే `.vscode/mcp.json` సృష్టించండి:

```json
{
  "servers": {
    "Azure MCP Server": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@azure/mcp@latest", "server", "start"]
    },
    "microsoft.docs.mcp": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

ఈ `npx` కమాండ్‌కు మద్దతు ఉన్న Node.js/npm ఇన్‌స్టాలేషన్ అవసరం, అలాగే ఎక్జిక్యూటబుల్ కోడ్‌ను డౌన్‌లోడ్ చేస్తుంది. ప్యాకేజీని సమీక్షించి, బృందంలో పునరుత్పాదించగల సెటప్ కోసం ఆమోదించిన సంస్కరణను నిర్దిష్టంగా ఎంచుకోండి. VS Code MCP నియంత్రణలను ఉపయోగించి సర్వర్‌లను ప్రారంభించి, అందుబాటులో ఉన్న వాటి సాధనాలను పరిశీలించండి; సంస్కరణల మధ్య పేర్లు మారవచ్చు.

**ప్రామాణీకరణ వేరుగా ఉంటుంది.** AZD కోసం `azd auth login` ను ఉపయోగించండి. Azure MCP సాధనాల కోసం దాని డాక్యుమెంటేషన్‌లోని ప్రామాణీకరణ విధానాన్ని అనుసరించండి; AZDలో సైన్ ఇన్ చేయడం మాత్రమే MCP సెషన్‌ను ప్రారంభించదు. వ్యాయామం లేదా హుక్ Azure CLIని ఉపయోగించినప్పుడు మాత్రమే విడిగా `az login` ను ఉపయోగించండి.

చదవడానికి మాత్రమే అనుమతించే ప్రాంప్ట్‌లను ప్రయత్నించండి:

1. “Azure Developer CLI కాన్ఫిగరేషన్ డాక్యుమెంటేషన్‌ను కనుగొనడానికి Microsoft Learn MCPను ఉపయోగించండి.”
2. “ఈ రిపాజిటరీలోని `azure.yaml`ను వివరించండి; ప్రతి హుక్‌ను అమలు చేసే ఫైళ్లను సూచించండి.”
3. “అందుబాటులో ఉన్న Azure MCP సాధనాలను ఉపయోగించి, ఏదీ మార్చకుండా నా డిప్లాయ్ చేసిన వనరులను జాబితా చేయండి.”

ఎంచుకున్న టెనెంట్,/సబ్‌స్క్రిప్షన్‌తో పాటు ప్రతిపాదించిన ప్రతి సాధన కాల్‌ను తనిఖీ చేయండి. ఆర్కిటెక్చర్‌ను అన్వేషించడం కోసమే వనరుల సృష్టి, తొలగింపు లేదా యాక్సెస్ మార్పులకు ఆమోదం ఇవ్వకండి.

## 2. ఆర్కిటెక్చర్‌ను అర్థం చేసుకోండి

ఈ నమూనాలో Python FastAPI బ్యాకెండ్, React/TypeScript ఫ్రంట్‌ఎండ్ Azure Container Appsలో హోస్ట్ చేయబడ్డాయి. బ్యాకెండ్ Microsoft Foundry ప్రాజెక్ట్‌లోని ఏజెంట్‌తో కమ్యూనికేట్ చేస్తుంది. రిట్రీవల్, పరిశీలన సామర్థ్యాలు ప్రారంభించిన టెంప్లేట్ ఫీచర్‌లు మరియు విజయవంతమైన సెటప్‌పై ఆధారపడి ఉంటాయి; అప్లికేషన్ డిప్లాయ్ అయిందనే కారణంతో అవి తప్పనిసరిగా అందుబాటులో ఉంటాయని హామీ లేదు.

![ఉదాహరణ ఆర్కిటెక్చర్](../../../../../translated_images/te/architecture.8cec470ec15c65c7.webp)

ఈ రేఖాచిత్రాన్ని [ప్రస్తుత అప్‌స్ట్రీమ్ డిప్లాయ్‌మెంట్ గైడ్‌తో](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deployment.md) మరియు మీ వాస్తవ వనరులతో పోల్చండి. కాన్ఫిగర్ చేసిన మోడల్ డిప్లాయ్‌మెంట్, ఏజెంట్ సాధనాలు, నిర్వహిత గుర్తింపు, పాత్ర కేటాయింపులు, ఐచ్ఛిక AI Search/మరియు Application Insights వనరులను తనిఖీ చేయండి.

**వ్యాయామం:** ఫైల్, ఫంక్షన్ సూచనలతో ఫ్రంట్‌ఎండ్ నుంచి API మీదుగా Foundry వరకు చాట్ అభ్యర్థనను అనుసరించమని Copilotను అడగండి. ఆ సూచనలను తెరిచి, వివరణను ధృవీకరించండి. రేఖాచిత్రం ఒక్కటినే ఆధారంగా చేసుకుని అమలు చేసిన ప్రామాణీకరణ, రూటింగ్ లేదా అధీకరణ గురించి ఊహించవద్దు.

## 3. రిపాజిటరీ నిర్మాణం

క్రింద ఎంచుకున్న పాత్‌లను 2026 నవంబర్ 4న నమూనాతో సరిపోల్చి తనిఖీ చేశారు. మీరు ప్రారంభించిన రివిజన్‌నే ప్రామాణిక సమాచారంగా పరిగణించండి:

```text
get-started-with-ai-agents/
  azure.yaml
  docker-compose.yaml
  requirements-dev.txt
  .devcontainer/
  infra/
    main.bicep
    main.parameters.json
    api.bicep
    core/
  src/
    Dockerfile
    pyproject.toml
    requirements.txt
    api/
      main.py
      routes.py
      search_index_manager.py
    frontend/
      package.json
      src/
    files/
  scripts/
    validate_env_vars.sh
    validate_env_vars.ps1
    postdeploy.sh
    postdeploy.ps1
  tests/
    test_evaluation.py
    test_red_teaming.py
  docs/
    deployment.md
    deploy_customization.md
    ai_search.md
    observability.md
    local_development.md
    troubleshooting.md
```

### మౌలిక సదుపాయాలు, కాన్ఫిగరేషన్

`infra/main.bicep` వనరులను సమన్వయపరుస్తుంది; `main.parameters.json` టెంప్లేట్ ఇన్‌పుట్‌లను AZD వాతావరణ విలువలతో అనుసంధానిస్తుంది. `azure.yaml` అప్లికేషన్ సర్వీస్‌, లైఫ్‌సైకిల్ హుక్‌లను ఎంచుకుంటుంది. `USE_AZURE_AI_SEARCH_SERVICE` వంటి ఇన్‌పుట్‌ను ఈ ఫైళ్ల ద్వారా అనుసరించి, వాస్తవంగా ఏమి మారుతుందో కనుగొనండి.

### అప్లికేషన్, గుర్తింపు

చదవండి `src/api/` మరియు `src/frontend/` కలిపి. ఏజెంట్ ఎక్కడ సృష్టించబడుతుందో లేదా తిరిగి పొందబడుతుందో, సూచనలు ఎక్కడ/సాధనాలు కాన్ఫిగర్ చేయబడతాయో, ప్రతి Azure కాల్‌కు ఏ గుర్తింపు ఉపయోగించబడుతుందో గుర్తించండి. `src/files/` కింద ఉన్న నమూనా ఫైళ్లు ప్రదర్శన డేటా మాత్రమే; అవి ప్రొడక్షన్ కేటలాగ్ లేదా అధీకరణ నమూనా కావు.

### పరీక్షలు, పరిశీలన సామర్థ్యాలు

ప్రస్తుత మూల్యాంకనం, రెడ్-టీమింగ్ ఎంట్రీ పాయింట్‌లు `tests/`కింద ఉన్నాయి; పాత `evals/` మరియు `airedteaming/` డైరెక్టరీ సూచనలు ఈ నమూనాకు చెల్లవు. క్లౌడ్ పరీక్షలు అమలు చేయడానికి ముందు ముందస్తు అవసరాలు, ఖర్చుల కోసం `docs/observability.md` చదవండి. ఈ Python పరీక్షలు ఐచ్ఛిక `azure.ai.evaluations` AZD ఎక్స్‌టెన్షన్‌కు వేరుగా ఉంటాయి.

## 4. మీ కనుగొన్న విషయాలను ధృవీకరించండి

- ఒక నమూనా ప్రశ్నకు సంబంధించిన API రూట్‌, ఏజెంట్ పరస్పర చర్య, రిట్రీవల్ కోడ్‌ను గుర్తించండి.
- Foundryను ఏ గుర్తింపు యాక్సెస్ చేస్తుందో, దాని ఎండ్‌పాయింట్‌ను ఏ కాన్ఫిగరేషన్ ఎంచుకుంటుందో వివరించండి.
- వాస్తవ ప్రీ-అప్‌, పోస్ట్-డిప్లాయ్ స్క్రిప్ట్‌లను, వాటి లోపాల నిర్వహణ విధానాన్ని కనుగొనండి.
- మీ డిప్లాయ్‌మెంట్‌లో లేని ఏవైనా డిపెండెన్సీలు లేదా ఐచ్ఛిక ఫీచర్‌లను జాబితా చేయండి.

కొనసాగండి: [టెంప్లేట్‌ను కాన్ఫిగర్ చేయండి](4-Configure-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->