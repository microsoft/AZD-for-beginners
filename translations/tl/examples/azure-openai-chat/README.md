# Passwordless na Azure OpenAI Chat

Gumagawa ang intermediate na sample na ito ng **nakalaang Microsoft Foundry account, project,
at model deployment**, pagkatapos ay nagpapatakbo ito ng Python chat CLI sa iyong makina. Gumagamit ito ng
pag-sign in sa Microsoft Entra at ng OpenAI **v1 Responses API**. Hindi kailangan ng API key, password,
lihim sa Key Vault, o naka-host na chat application.

Ang default ay `gpt-6.1-sol`, bersyon `2026-09-29`, `GlobalStandard`, kapasidad na 10.
Iniulat ng catalog ng modelo ng Azure ang bersyong ito bilang `GenerallyAvailable` sa East US 2
noong Disyembre 10, 2026. Nakadepende sa iyong subscription ang availability at mga quota. Tingnan ang
kasalukuyang catalog at [gabay sa lifecycle ng modelo](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
bago mag-deploy; huwag pumili ng mga deprecated o retiradong bersyon.

## Ang matututuhan mo

- Maglaan ng nakahiwalay na proyekto at modelo sa Foundry gamit ang azd/Bicep.
- Bigyan ng pahintulot ang naka-sign-in na identity `Cognitive Services OpenAI User` na makapasok.
- Gumamit ng awtomatikong pag-refresh ng token nang hindi nagse-save ng mga kredensyal sa application.
- Panatilihin nang lokal ang kasaysayan ng pag-uusap at unawain ang paggamit nang hindi nag-iimbento ng mga gastos.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Mga kinakailangan

Gamitin ang kasalukuyang stable na [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(bersyong sinuri: **1.40.2**), Azure CLI, at Python **3.11+**. Ang account na nagsasagawa ng
deployment ay dapat may pahintulot na gumawa ng mga resource ng Foundry, deployment ng modelo, at
mga pagtatalaga ng tungkulin. Gumagamit ang inference ng naka-sign-in na pagkakakilanlan, hindi umaasa sa mga pahintulot sa pamamahala ng resource
lamang.

```bash
azd auth login
az login
azd version
az version
```

Piliin ang nilalayong subscription para sa bawat tool. Huwag kopyahin ang mga token o detalye ng account
sa source, mga screenshot, ulat ng isyu, o paglalarawan ng PR.

## Maglaan at magpatakbo

Mula sa ugat ng repository, simulan ang environment ng sample:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

Suriin ang mga pagbabago sa resource at pagtatalaga ng tungkulin bago tanggapin. Walang
mga serbisyo ng application sa `azure.yaml`; `azd provision` ang lumilikha ng imprastraktura.
Ang proyekto ay pinangalanang `chat-learning` sa loob ng bagong likhang account.

**Bash:**

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

**PowerShell:**

```powershell
$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT
$env:AZURE_OPENAI_MODEL = azd env get-value AZURE_OPENAI_MODEL
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r src\requirements.txt
python src\chat.py
```

Inaasahan: lilitaw ang pangalan ng modelo at limitasyon ng token, na susundan ng `You:`. Humingi ng
maikling pagbati. Kasama sa matagumpay na tugon ang text at bilang ng token na higit sa zero.
Ginagamit ng SDK ang `DefaultAzureCredential` at awtomatikong nire-refresh ang mga token.
Naka-disable sa account ang pagpapatotoo gamit ang lokal na key.

Mga command: `stats`, `clear`, at `quit`/`exit`. `clear` inaalis ang kasaysayan ng pag-uusap
ngunit pinananatili ang kabuuang paggamit ng session. Itinatakda ng mga request ang `store=False`; ang application
ay nagtatago lamang ng kasaysayan nito sa memorya. Hindi ito garantiya na walang pag-log o pagpapanatili ng data sa panig ng serbisyo
o pagpapanatili ng data: suriin ang mga patakaran ng iyong serbisyo sa pangangasiwa ng data.

## Pag-configure at mga gastos

| Variable ng runtime | Kahulugan |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Kinakailangang HTTPS resource endpoint, walang API path |
| `AZURE_OPENAI_MODEL` | Pangalan ng deployment; default `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Limitasyon ng output kasama ang pangangatwiran; default na 4096, saklaw na 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | Opsyonal na rate sa USD bawat 1,000 input token |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | Opsyonal na rate sa USD bawat 1,000 output token |

Itakda ang **parehong** presyo o huwag magtakda ng alinman. Kung wala ang mga ito, iuulat ng CLI `not configured`,
hindi isang mapanlinlang na tantiya na zero ang halaga. Hindi kailanman hinuhulaan ang mga rate mula sa pangalan ng deployment. Hindi isinasaalang-alang ng mga naka-configure na pagtatantya ang mga diskwento sa naka-cache na input, SKU
rehiyonal na/pagkakaiba, mga muling pagsubok, o mga buwis; tiyakin ang
kasalukuyang pagpepresyo [kasalukuyang pagpepresyo](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

Para pumili ng ibang kasalukuyang modelo, baguhin ang `openAIModelName`, `openAIModelVersion`,
at `openAICapacity` sa `infra/main.bicep`, tingnan ang siklo ng buhay ng catalog/SKU/quota, at
muling maglaan. Ang variable ng runtime model ay pumipili lamang ng umiiral na deployment.
Sadyang hindi isinama sa halimbawa ang temperature, na hindi sinusuportahan ng bawat
modelo ng pangangatwiran. Gumagamit ito ng `max_output_tokens` sa halip na legacy `max_tokens`.

## I-verify at i-troubleshoot

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Mga mock regression test ito, hindi patunay ng cloud inference. Beripikahin ang live inference
sa pamamagitan ng pagpapatakbo ng CLI pagkatapos mag-provision. Subukan ang konteksto sa pamamagitan ng paghiling dito na tandaan
`cedar`, pagkatapos ay itanong kung aling salita ang ibinigay mo. Nag-iiba ang eksaktong pananalita ng modelo.

- **403:** tingnan ang tenant na naka-sign in at `Cognitive Services OpenAI User` role;
  maaaring abutin ng ilang minuto bago mailapat ang mga bagong pagtatalaga ng role.
- **404:** tingnan ang endpoint, pangalan ng deployment, status ng modelo, at napiling environment.
- **429:** maghintay at tiyakin ang quota sa rehiyon. Hindi napupunta sa lokal na history ang mga nabigong turn.
- **Hindi kumpletong tugon:** taasan ang budget para sa output token o suriin ang mga filter ng content.
- **Mahabang pag-uusap:** gamitin `clear`; hindi pinuputol ng sample ang konteksto.

Pinagana ang mga pampublikong endpoint para sa pag-aaral. Magdagdag ng authentication ng application, mga kontrol sa network,
pagsusuri, pagsubaybay, at pagpapanatili ng data bago bumuo ng naka-host na serbisyo.
Hindi nagde-deploy ang proyektong ito ng mga agent, awtomatikong failover, o pagpapatibay para sa production.

## Paglilinis

Mula sa sample na direktoryong ito, suriin ang eksaktong mga resource bago kumpirmahin:

```bash
azd down
```

**Paglipat:** ang mga naunang rebisyon ay lumikha ng account sa OpenAI na nakabatay sa API key at Key
Vault. Lumilikha ang rebisyong ito ng ibang topolohiya ng proyekto para sa account na walang password./topolohiya ng proyekto.
Gumamit ng **bagong environment**, pagkatapos ay hiwalay na suriin at alisin ang anumang lumang environment;
hindi awtomatikong tinatanggal ng incremental na muling pag-deploy ang mga lihim ng lumang vault/mga lihim.

[v1 API at awtentikasyon](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [Indeks ng mga halimbawa](../README.md) · [Pangunahing pahina ng kurso](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->