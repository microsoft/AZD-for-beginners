# Retail Multi-Agent Infrastructure Scaffold

**Advanced architecture example — hindi isang gumaganang multi-agent application.**

[Course home](../../README.md) ·
[Chapter 5](../../docs/chapter-05-multi-agent/README.md) ·
[Architecture blueprint](../retail-scenario.md)

## Ano ang dine-deploy nito

Ang directory na ito ay naglalaman ng ARM template, mga parameter, at isang Bash deployment script.
Walang **`azure.yaml` o retail application source**.

| Mapagkukunan | Aktuwal na estado pagkatapos mag-provision |
|---|---|
| Pangunahing Azure OpenAI account | `chat` deployment gamit ang `gpt-6.1-sol` bersyon `2026-09-29`, `GlobalStandard` |
| Pangalawang OpenAI account (opsyonal) | `inventory` deployment, modelo `gpt-5.4-mini` bersyon `2026-03-17`, `GlobalStandard` |
| Account para sa mga embedding (opsyonal) | `embedding` deployment, `text-embedding-3-small` bersyon `1`, `GlobalStandard`; walang pipeline ng pag-index |
| OpenAI account ng grader | `grader` deployment, modelo `gpt-6.1-sol` bersyon `2026-09-29`, `GlobalStandard`; walang evaluator |
| AI Search | Walang laman na serbisyo; walang index o dokumento |
| Storage | Walang laman `documents` at `uploads` mga blob container |
| Cosmos DB | Serverless account, `chathistory` database, `conversations` container na naka-partition ayon sa `/userId`, TTL ng item na 30 araw |
| Container Apps | Parehong tumatakbo ang router at frontend `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` sa port 80 |
| Key Vault (opsyonal) | Walang laman na vault na may naka-enable na RBAC; **walang mga lihim o pagtatalaga ng tungkulin** |
| Application Insights / Log Analytics (opsyonal) | Mga resource at pagkolekta ng log ng kapaligiran; walang custom na instrumentation ng app, alerto, o dashboard |
| Document Intelligence | S0 account; walang workflow sa pagproseso ng dokumento |

Ang Legacy Bing Search v7 ay na-retire noong Agosto 11, 2025 at **hindi dine-deploy**.
Walang ipinatupad na kapalit na web-grounding integration.

**Hindi kasama:** mga customer/inventory agents, router `/chat` API, frontend chat UI,
search schema o ingestion scripts, Azure Container Registry, private endpoints,
managed identities, RBAC assignments, automatic failover, Front Door, red-team
scanner, evaluation CLI, authentication, o CI/CD.

Ang mensahe ng tagumpay ng ARM ay kumpirmasyon lamang ng provisioning ng resource. Hindi nito pinapatunayan
ang functionality ng application, seguridad, availability, o kahandaan para sa produksyon.

## Mga kinakailangan at gastos

- Bash (Git Bash/WSL sa Windows) at
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, na available bilang `python3`, para sa paunang pagsusuri ng SKU/quota para sa read-only na lifecycle ng modelo/SKU/quota
  bago magsimula. Python standard library lang ang ginagamit nito.
- Isang subscription na may mga pahintulot na gawin ang lahat ng nakalistang resource.
- Suriin ang availability ng **bawat modelo/bersyon/SKU sa bawat napiling rehiyon** at
  quota para sa iyong subscription. Mga halimbawa ang mga default, hindi mga garantiya.
  Sumangguni sa [availability ng modelo](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Pumili ng dedikadong resource group na maaari mong tanggalin pagkatapos ng pagsubok.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Mga default na lokasyon: pangunahin `eastus2`, pangalawa `westus3`, embeddings `francecentral`;
naka-default ang grader sa pangunahing rehiyon maliban kung ang `graderLocation` ay ibinigay.
`--no-multi-region` nilalaktawan ang mga account na pangalawa at embeddings; hindi nito nilalaktawan ang
account ng grader.

Sisingilin ang Search habang nakaprovide kahit walang laman. Ang minimum replicas ng container,
storage redundancy, Cosmos DB requests/storage, token ng model, tawag sa Document Intelligence,
at pag-ingest/pag-imbak ng log ay maaaring magdagdag ng singil. Walang **nakapirming o na-validate na
kabuuan kada buwan**. Tantiyahin ang eksaktong SKUs sa
[Azure pricing calculator](https://azure.microsoft.com/pricing/calculator/) at
magtakda ng budget bago mag-deploy.

### Mga paraan ng deployment

Ang mga setting na ito ay laki ng resource, **hindi sertipikasyon para sa produksyon o SLA**:

| Mode | Chat / mini / embedding / grader capacity units | Router replicas | Frontend replicas | Search tier | Storage |
|---|---|---|---|---|---|
| minimal | 10 / 10 / 20 / 5 | 0–3 | 1–2 | basic, 1 replica | Standard_LRS |
| standard | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standard, 1 replica | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 2 replicas | Standard_GRS |

Ang mga model capacity units ay specific sa model/SKU; huwag pagsamahin bilang pangkalahatang TPM
garantiya. Hindi nagbibigay ang Premium ng zone-redundant Container Apps: nangangailangan iyon
ng karagdagang disenyo sa networking. Sinusuportahan ng Basic Search ang vector search, alinsunod sa
limitasyon ng serbisyo; hindi ito sadyang hindi compatible sa mga vector.

`GlobalStandard` Hindi limitado sa rehiyon ng account ang pagpoproseso. Kung mayroon kang
mga kinakailangan sa pananatili ng data, pumili ng sinusuportahang panrehiyong/SKU ng data-zone at i-update ang
parehong deployment at katugmang mga preflight check nito bago gamitin.

## 🚀 Mabilis na Deployment

Suriin muna ang `azuredeploy.json` at `azuredeploy.parameters.json`. Ang mga utos sa ibaba
**gumagawa ng may bayad na Azure resources**; hindi ito offline na pagsuri.

Mula sa root ng repository:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

Gumagamit ang script ng mga path na batay sa sarili nitong direktoryo, sinusuri ang mga tool sa pag-login/mga tool/mga argumento,
tinatanggihan ang mga modelong hindi nakalista bilang karaniwang available sa rehiyon nila/SKU, sinusuri ang
pinagsama-samang kapasidad ng modelo kumpara sa available na quota, ginagawa ang resource group kung
wala, bine-validate ang deployment, nagpo-provision, at
nagpapakita ng mga output na walang lihim. Walang `jq`, paglalagay ng data, pagkuha ng lihim, o
kinakailangan o isinasagawa ang pag-setup ng application pagkatapos ng deployment.

Gamitin `--subscription "$SUBSCRIPTION_ID"` upang pumili ng subscription nang hindi binabago
ang mga nakabahaging default ng Azure CLI. Para sa isang read-only na pagsusuri ng modelo, patakbuhin
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
Patakbuhin ang mga offline regression nito gamit ang
`python3 -m unittest discover -s . -p "test_*.py"`.

Pinapalitan ng default na command-line values ng script ang katumbas na values sa
parameters file. I-edit ang parameters file para sa mga setting tulad ng secondary/tertiary
regions; gamitin ang direct CLI deployment kung kailangan ng arbitrary parameter overrides:

```bash
az group create --name retail-learning-rg --location eastus2
az deployment group create \
  --resource-group retail-learning-rg \
  --name retail-learning \
  --template-file azuredeploy.json \
  --parameters azuredeploy.parameters.json \
  --parameters projectName=retail environmentName=dev \
    deploymentMode=minimal enableMultiRegion=false
```

Ang provisioning ay maaaring tumagal ng 15–45 minuto o higit pa, at maaaring mabigo dahil sa regional quotas o
mga limitasyon sa lifecycle ng model. Huwag basta-basta mag-retry: basahin muna ang failed operation.

## Mga opsyon sa konfigurasyon

| Parameter | Default sa template | Kahulugan |
|---|---|---|
| `projectName` | Kinakailangan (`retail` sa file ng mga parameter) | 3–10 maliliit na titik/mga digit |
| `location` | Lokasyon ng resource group | Pangunahing rehiyon (`eastus2` sa file ng mga parameter) |
| `secondaryLocation` | `westus3` | Rehiyon ng Mini model account |
| `tertiaryLocation` | `francecentral` | Rehiyon ng embeddings account |
| `graderLocation` | Pangunahing rehiyon | Rehiyon ng independent grader account |
| `environmentName` | `dev` | `dev`, `staging`, o `prod`; pangalan lamang, hindi toggle para sa hardening |
| `deploymentMode` | `standard` | SKU/pagpili ng kapasidad |
| `enableMultiRegion` | `true` | Magdagdag ng mga secondary at embeddings account |
| `enableMonitoring` | `true` | Magdagdag ng Insights/pagkolekta ng log ng workspace at environment |
| `enableSecurity` | `true` | Gumawa lamang ng walang-lamang vault na naka-enable ang RBAC |

Ang nakaliligaw na `openAiApiVersion` parameter ay tinanggal: ang data-plane API version
ay hindi kumokontrol sa ARM resource versions o model versions. Ang mga pangalan/bersyon ng modelo
ay nasa `variables.modelDeployments`; suriin ito kasabay ng deployment SKU.

## Suriin ang provisioning

Gamitin ang deployment name mula sa output ng script o `az deployment group list`.
Para sa direct deployment sa itaas:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Inaasahan: estado ng deployment ay `Succeeded`. Para sa pagkabigo, suriin ang detalye ng error
ng operasyon. Ang paglista lang ng resources ay hindi maaasahang pagsuri sa estado ng provisioning.

Subukan ang placeholder na **root**, hindi isang hindi umiiral na agent endpoint:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Inaasahan: HTTP 200 hello-world page, **hindi chat response**. Ang error sa HTTP
ay hindi katumbas ng matagumpay na pagsuri.

Para subukan ang lahat ng apat na deployment ng modelo gamit ang **mga synthetic input lamang** (may bayad),
gamitin ang passwordless smoke checker. Kailangan ng naka-sign in mong identity ng inference
role gaya ng **Cognitive Services OpenAI User**, na naka-scope sa mga bagong account o
nakalaang grupo ng mga ito. Ang pahintulot sa management plane lamang ay hindi nagbibigay ng model
inference. Hindi itinatalaga ng template ang role na iyon para sa iyo.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

Patakbuhin ito mula sa direktoryo ng sample na ito pagkatapos ng isang **multi-region** deployment. Ang
sadyang nilalaktawan ng mabilisang pagsisimula para sa single-region ang inventory at mga embedding, kaya hindi ito
makapapasa sa pagsusuring ito para sa apat na deployment. Itakda ang `SUBSCRIPTION_ID` at `RG` nang pribado;
huwag i-commit ang mga value ng mga ito o ang output ng deployment.

Inaasahan: nakumpletong chat/imbentaryo/sinusuri ng grader kung positibo ang paggamit ng token at
dalawang may hangganan, hindi sero, na embedding vector na may 1,536 dimensyon. Ginagamit ng pagsusuri ng imbentaryo ang
isang inimbentong produkto at bine-verify ang SKU nito. Gumagamit ang checker ng mga panandaliang Entra
token sa memorya, hindi kailanman kumukuha ng mga API key, tumatanggi sa mga redirect, at hindi
nagpi-print ng mga endpoint, identifier ng resource, text ng modelo, o mga value ng embedding.

Itinatakda ng mga request sa Responses ang `store: false`; hindi nito pinapahinto ang naaangkop na
mga patakaran sa pag-log ng serbisyo o pagsubaybay sa pang-aabuso. Natatanggap ng Azure ang mga synthetic na test
na request, at `GlobalStandard` maaaring maganap ang pagproseso sa labas ng rehiyon ng account.
Kasama sa limitasyon sa output ang mga token ng pangangatwiran; ang hindi kumpletong tugon ay isang
nabigong pagsusuri, hindi matagumpay na pagsubok na HTTP lang. Mga smoke test ito para sa deployment,
hindi katibayan ng naipatupad na agent, integrasyon sa imbentaryo, pipeline ng pagkuha ng impormasyon,
o failover sa pagitan ng mga rehiyon.

## 🔧 Post-Deployment: Mga Susunod na Hakbang

Ito ay isang **development backlog**, hindi isang tapos na ehersisyo:

1. Ipatupad ang authenticated na customer/inventory agents at ang router contract.
2. Ipatupad ang frontend at suriin ang konfigurasyon nito.
3. Gumawa at punan ang search index na may dimensyon/profile na tumutugma sa iyong
   embedding model, at pangasiwaan ang mga pagkabigo at update ng dokumento.
4. Gumawa ng registry at i-configure ang image-pull identity/permissions.
5. Bumuo at itulak ang totoong mga imahe. Baguhin ang Container App ingress ports at probes upang
   tumugma sa mga imahe bago subukan; ang port 80 dito ay para sa mga placeholder.
6. I-configure ang mga sikreto o managed identities at mga scoped na data-plane roles. Huwag
   mag-reference ng mga imahinaryo na pangalan ng sikreto: ang template na ito ay hindi gumagawa ng anumang sikreto ng application.
7. I-instrument ang mga application, i-configure ang mga alert, subukan ang pagkabigo/pag-recover, at suriin
   ang mga resulta gamit ang representative ground truth at pagsusuring pantao.

Tingnan ang [architecture blueprint](../retail-scenario.md) para sa mga hangganan ng disenyo.

## Pag-troubleshoot at mga hangganan ng seguridad

- **Hindi available ang modelo:** i-update ang modelo/bersyon/SKU at rehiyon nang magkasama. Ang script
  ay humihinto bago gumawa ng mga resource kung hindi makukumpirma ang lifecycle, SKU, o quota.
  Direktang `az deployment` nilalaktawan ng mga command ang paunang pagsusuri ng modelo ng script.
- **Kapasidad ng Search sa rehiyon:** `InsufficientResourcesAvailable` ay maaaring mangyari kahit
  matagumpay na ang validation ng ARM. Suriin ang nabigong operasyon sa deployment; ang mga pagsusuri sa modelo
  ng quota ay hindi naglalaan ng kapasidad ng Search. Gumamit ng aprubadong sinusuportahang rehiyon
  o subukang muli lamang kapag nagbago ang kapasidad, at alisin ang mga bahagyang nalikhang resource sa pagsubok.
- **Hindi pinagana ang pagsubaybay:** ang destination ng log ng environment ay `none`, hindi isang
  walang laman at di-wastong configuration ng Log Analytics.
- **Mga placeholder lamang:** `/chat`, pagsusuri ng agent, at pag-ingest ng file ay wala.
- **Network/pagkakakilanlan:** pinagana ang mga pampublikong endpoint at lokal na pagpapatotoo.
  Ang pagpapagana lamang sa Key Vault RBAC ay hindi lumilikha ng mga pagtatalaga ng role o mga identity.
- **Produksyon:** magdagdag ng pagpapatotoo, mga identity na may limitadong saklaw, pamamahala ng lihim,
  pribadong networking kung naaangkop, disenyo para sa availability, at mga pagsubok sa operasyon.
  Hindi nagbibigay ng failover ang mga multi-region na account ng modelo lamang.

## Paglilinis

Walang AZD project dito; ang `azd down` ay hindi command para sa paglilinis.
Pagkatapos tiyakin na ang grupo ay naglalaman lamang ng iyong mga learning resource:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Inaasahan pagkatapos ng pagtanggal: `false`. Ang Key Vault at Cognitive Services
na soft-deleted na mga resource ay maaaring magpanatili ng mga pangalan; kailangan ng tamang pahintulot para sa purging.
Suriin ang Cost Management para sa mga delayed usage charges.

[Mag-ulat ng isyu](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->