# Mazungumzo ya Azure OpenAI Bila Nenosiri

Sampuli hii ya kiwango cha kati huunda **akaunti mahususi ya Microsoft Foundry, mradi,
na uwekaji wa modeli**, kisha huendesha CLI ya mazungumzo ya Python kwenye mashine yako. Inatumia
kuingia kwa Microsoft Entra na OpenAI **v1 Responses API**. Hakuna ufunguo wa API, nenosiri,
siri ya Key Vault, au programu ya mazungumzo inayopangishwa inayohitajika.

Chaguomsingi ni `gpt-6.1-sol`, toleo `2026-09-29`, `GlobalStandard`, uwezo wa 10.
Katalogi ya miundo ya Azure iliripoti toleo hili kuwa `GenerallyAvailable` katika East US 2
mnamo Desemba 10, 2026. Upatikanaji na viwango vya matumizi hutegemea usajili wako. Angalia
katalogi ya sasa na [mwongozo wa mzunguko wa maisha wa modeli](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
kabla ya kusambaza; usichague matoleo yaliyopitwa na wakati au yaliyositishwa.

## Utajifunza nini

- Sanidi mradi na modeli ya Foundry iliyotengwa kwa kutumia azd/Bicep.
- Ipe utambulisho ulioingia katika akaunti `Cognitive Services OpenAI User` ufikiaji.
- Tumia usasishaji wa tokeni kiotomatiki bila kuhifadhi vitambulisho kwenye programu.
- Hifadhi historia ya mazungumzo kwenye kifaa na ufasiri matumizi bila kubuni gharama.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Masharti ya awali

Tumia toleo thabiti la sasa [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(toleo lililothibitishwa: **1.40.2**), Azure CLI, na Python **3.11+**. Akaunti inayotekeleza
utumaji lazima iwe na ruhusa ya kuunda rasilimali za Foundry, utumaji wa modeli, na
majukumu. Inferensi hutumia utambulisho wa mtumiaji aliyeingia, si ruhusa za usimamizi wa rasilimali
pekee.

```bash
azd auth login
az login
azd version
az version
```

Chagua usajili unaofaa kwa kila zana. Usinakili tokeni au maelezo ya akaunti
kwenye msimbo wa chanzo, picha za skrini, ripoti za hitilafu, au maelezo ya PR.

## Sanidi na uendeshe

Kutoka kwenye mzizi wa hazina, anzisha mazingira ya sampuli:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

Kagua mabadiliko ya rasilimali na ugawaji wa majukumu kabla ya kuyakubali. Hakuna
huduma za programu katika `azure.yaml`; `azd provision` huunda miundombinu.
Mradi umepewa jina `chat-learning` ndani ya akaunti iliyoundwa hivi karibuni.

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

Inatarajiwa: jina la modeli na kikomo cha tokeni vinaonekana, zikifuatiwa na `You:`. Omba
salamu fupi. Jibu lililofanikiwa linajumuisha maandishi na idadi ya tokeni isiyo sifuri.
SDK hutumia `DefaultAzureCredential` na huonyesha upya tokeni kiotomatiki.
Uthibitishaji kwa kutumia ufunguo wa ndani umezimwa kwenye akaunti.

Amri: `stats`, `clear`, na `quit`/`exit`. `clear` huondoa historia ya mazungumzo
lakini huhifadhi jumla ya matumizi ya kipindi. Maombi huweka `store=False`; programu
huhifadhi historia yake kwenye kumbukumbu pekee. Hii si hakikisho la kutokuwepo kwa
uhifadhi wa kumbukumbu au wa data upande wa huduma: kagua sera za huduma yako kuhusu ushughulikiaji wa data.

## Usanidi na gharama

| Kigezo cha wakati wa utekelezaji | Maana |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Ncha ya rasilimali ya HTTPS inayohitajika, bila njia ya API |
| `AZURE_OPENAI_MODEL` | Jina la deployment; chaguomsingi `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Kikomo cha matokeo kinachojumuisha tokeni za tafakari; chaguomsingi 4096, masafa 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | Kiwango cha hiari cha USD kwa kila tokeni 1,000 za ingizo |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | Kiwango cha hiari cha USD kwa kila tokeni 1,000 za matokeo |

Weka **bei zote mbili** au usiweke yoyote. Bila hizo, CLI huripoti `not configured`,
si makadirio ya kupotosha ya dola sifuri. Viwango havikadiriwi kamwe kutokana na jina la deployment
jina. Makadirio yaliyosanidiwa hayazingatii punguzo la ingizo lililohifadhiwa kwenye akiba, SKU za/maeneo
tofauti, majaribio ya kurudia, au kodi; hakiki [bei za sasa](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

Ili kuchagua modeli nyingine ya sasa, badilisha `openAIModelName`, `openAIModelVersion`,
na `openAICapacity` katika `infra/main.bicep`, kagua mzunguko wa maisha wa katalogi/SKU/kikomo cha matumizi, na
toa tena rasilimali. Kigezo cha modeli ya wakati wa utekelezaji huchagua tu uwekaji uliopo.
Sampuli huacha kwa makusudi halijoto, ambayo haitumiki kwa kila
modeli ya kufikiri. Inatumia `max_output_tokens` badala ya ile ya zamani `max_tokens`.

## Thibitisha na utatue matatizo

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Haya ni majaribio ya regression yaliyoigwa, si uthibitisho wa inferensi ya wingu. Thibitisha inferensi ya moja kwa moja
kwa kuendesha CLI baada ya kusanidi. Jaribu muktadha kwa kuiuliza ikumbuke
`cedar`, kisha uulize ni neno gani ulilotoa. Maneno halisi ya modeli hutofautiana.

- **403:** hakikisha tenant uliyoingia nayo na `Cognitive Services OpenAI User` jukumu;
  ugawaji mpya wa majukumu unaweza kuchukua dakika kadhaa kuanza kutumika.
- **404:** hakikisha endpoint, jina la deployment, hali ya modeli na mazingira yaliyochaguliwa.
- **429:** subiri na uthibitishe kiwango cha juu cha matumizi cha eneo. Majaribio yaliyoshindwa hayaingii kwenye historia ya ndani.
- **Jibu lisilokamilika:** ongeza bajeti ya tokeni za matokeo au kagua vichujio vya maudhui.
- **Mazungumzo marefu:** tumia `clear`; mfano haupunguzi muktadha.

Endpoint za umma zimewashwa kwa ajili ya kujifunza. Ongeza uthibitishaji wa programu na mtandao
vidhibiti, tathmini, ufuatiliaji na uhifadhi wa data kabla ya kujenga huduma inayopangishwa.
Mradi huu hautoi mawakala, uhamishaji wa kiotomatiki hitilafu inapotokea, wala uimarishaji wa mifumo kwa matumizi ya uzalishaji.

## Usafishaji

Kagua rasilimali mahususi katika saraka hii ya sampuli kabla ya kuthibitisha:

```bash
azd down
```

**Uhamishaji:** matoleo ya awali yaliunda akaunti ya OpenAI inayotumia ufunguo wa API na Key
Vault. Toleo hili linaunda topolojia tofauti ya mradi wa akaunti isiyotumia nenosiri/wa mradi.
Tumia **mazingira mapya**, kisha kagua na uondoe kando mazingira yoyote ya zamani;
uwekaji upya wa hatua kwa hatua hauondoi kiotomatiki siri za vault ya zamani/siri.

[API ya v1 na uthibitishaji](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [Orodha ya mifano](../README.md) · [Ukurasa wa nyumbani wa kozi](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->