# అధ్యాయం 1: పునాది & త్వరిత ప్రారంభం

**📚 కోర్సు**: [ప్రారంభకుల కోసం AZD](../../README.md) | **⏱వ్యవధి**: మొదటి deploymentతో కలిపి 75-120 నిమిషాలు; అదనపు అభ్యాసాలకు ఎక్కువ సమయం పడుతుంది | **⭐ క్లిష్టత**: ప్రారంభ స్థాయి

---

## అవలోకనం

ఈ అధ్యాయం Azure Developer CLI (azd) ప్రాథమికాలను పరిచయం చేస్తుంది. మీరు ముఖ్య భావనలను నేర్చుకుని, సాధనాలను ఇన్‌స్టాల్ చేసి, మీ మొదటి అప్లికేషన్‌ను Azureలో deploy చేస్తారు.

> **సమీక్ష పరిధి:** అధ్యాయం ఆదేశాలను దీనితో సరిపోల్చి సమీక్షించారు `azd 1.37.2` నవంబరులో.
> ప్రత్యేకమైన [డిసెంబర్ నమూనా ధృవీకరణ](../../examples/VALIDATION.md) దీనిని ఉపయోగిస్తుంది
> `azd 1.40.2` మరియు ప్రతి పాఠ భాగాన్ని కాకుండా, ఎంపిక చేసిన ప్రత్యక్ష Azure తనిఖీలను కలిగి ఉంటుంది.

## అభ్యసన లక్ష్యాలు

ఈ అధ్యాయాన్ని పూర్తి చేసిన తర్వాత, మీరు:
- Azure Developer CLI అంటే ఏమిటో, అది Azure CLIకి ఎలా భిన్నంగా ఉంటుందో అర్థం చేసుకోవాలి
- మీ ప్లాట్‌ఫారమ్‌లో AZDను ఇన్‌స్టాల్ చేసి, కాన్ఫిగర్ చేయాలి
- మీ మొదటి అప్లికేషన్‌ను Azureలో deploy చేయాలి `azd up`
- వనరులను శుభ్రం చేయాలి `azd down`

---

## 📚 పాఠాలు

| # | పాఠం | వివరణ | సమయం |
|---|--------|-------------|------|
| 1 | [AZD ప్రాథమికాలు](azd-basics.md) | ముఖ్య భావనలు, పరిభాష, ప్రాజెక్ట్ నిర్మాణం | 15 నిమిషాలు |
| 2 | [ఇన్‌స్టాలేషన్ & సెటప్](installation.md) | ప్రతి ప్లాట్‌ఫారమ్‌కు ప్రత్యేకమైన ఇన్‌స్టాలేషన్ మార్గదర్శకాలు | 10 నిమిషాలు |
| 3 | [మీ మొదటి ప్రాజెక్ట్](first-project.md) | ప్రయోగాత్మక అభ్యాసం: Azureలో వెబ్ యాప్‌ను deploy చేయండి | 20 నిమిషాలు |
| 4 | [మీ స్వంత యాప్‌ను తీసుకురండి](bring-your-own-app.md) | మీ వద్ద ఇప్పటికే ఉన్న ప్రాజెక్ట్‌కు azdను జోడించండి | 15 నిమిషాలు |
| 5 | [Dev Containers & Codespaces](dev-containers.md) | Dev containersతో పునరుత్పత్తి చేయగల azd వాతావరణాలు | 15 నిమిషాలు |

---

## ✅ ఇక్కడ ప్రారంభించండి: మీ సెటప్‌ను ధృవీకరించండి

ప్రారంభించే ముందు, Chapter 1 టెంప్లేట్‌ను ఉపయోగించడానికి మీ స్థానిక మెషీన్ సిద్ధంగా ఉందని నిర్ధారించండి:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

స్క్రిప్ట్‌లో అవసరమైన సాధనాలు లేవని చూపిస్తే, ముందుగా వాటిని సరిచేసి, ఆ తర్వాత అధ్యాయాన్ని కొనసాగించండి.

---

## 🚀 త్వరిత ప్రారంభం

Docker నడుస్తున్నప్పుడు repository root నుంచి ఈ Bash ఆదేశాలను అమలు చేయండి. నిర్వహించబడుతున్న
స్థానిక Flask నమూనాను ఉపయోగించండి; పాత todo టెంప్లేట్‌లు ఆర్కైవ్ చేయబడ్డాయి.

```bash
# Check installation
azd version

# Authenticate for AZD
# Optional: az login if you plan to run Azure CLI commands directly
azd auth login

# Review and deploy the local sample
cd examples/container-app/simple-flask-api
azd up

# Verify before cleanup
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"

# Review the selected environment before confirming removal
azd down
```

ఆరోగ్య తనిఖీకి ఆశించిన ప్రతిస్పందన: HTTP 200 మరియు `"status": "healthy"`. CRUD తనిఖీల కోసం
[నమూనా మార్గదర్శిని](../../../../examples/container-app/simple-flask-api) అనుసరించండి.
Azureలో వనరులు తొలగించబడ్డాయని నిర్ధారించండి; డిఫాల్ట్‌గా force లేదా purge ఉపయోగించవద్దు.

---

## ✅ విజయ ప్రమాణాలు

ఈ అధ్యాయాన్ని పూర్తి చేసిన తర్వాత, మీరు ఇవి చేయగలగాలి:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 నావిగేషన్

| దిశ | అధ్యాయం |
|-----------|---------|
| **తర్వాతి** | [అధ్యాయం 2: AI-ప్రథమ అభివృద్ధి](../chapter-02-ai-development/README.md) |
| **దాటవెళ్లి** | [అధ్యాయం 3: కాన్ఫిగరేషన్](../chapter-03-configuration/README.md) |

---

## 📖 సంబంధిత వనరులు

- [ఆదేశాల త్వరిత సూచిక](../../resources/cheat-sheet.md)
- [తరచుగా అడిగే ప్రశ్నలు](../../resources/faq.md)
- [పదకోశం](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->