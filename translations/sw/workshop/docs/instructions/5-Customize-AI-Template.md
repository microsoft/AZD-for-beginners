# 5. Kubinafsisha Kiolezo

[!TIP]
> **MWISHONI MWA MODULI HII UTAWEZA:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Kuweka msingi wa marejeleo

Tumia [Kuanza Kutumia Mawakala wa AI](https://github.com/Azure-Samples/get-started-with-ai-agents) hifadhi iliyotayarishwa kutoka kwenye moduli zilizotangulia. Rekodi masahihisho ya kiolezo, toleo la AZD, mazingira yaliyochaguliwa, uwekaji wa modeli na maswali ya sampuli yanayofanya kazi kabla ya kufanya mabadiliko yoyote.

Sampuli hii hutekeleza programu ya gumzo inayotumia wakala. Hai **geuki** kuwa mfumo wa rejareja wenye mawakala wawili kwa kuweka tu vigeu vya mazingira au kuhifadhi faili za ziada za maagizo. Mawakala wa ziada, vidhibiti vya zana, uelekezaji, uidhinishaji na ufikiaji wa data vinahitaji msimbo wa programu.

Kagua maagizo na zana za wakala uliowekwa kwa sasa katika Foundry. Jaribu swali moja la ukweli, swali moja la urejeshaji, na swali moja ambalo data ya sampuli haiwezi kujibu. Thibitisha nukuu kwa kulinganisha na hati halisi za chanzo badala ya kudhani kuwa jibu fasaha ni sahihi.

## 5.2 Kubinafsisha urejeshaji wa maarifa

Kiolezo hiki kinaauni urejeshaji unaotegemea faili na ujumuishaji wa hiari wa Azure AI Search. Fuata [mwongozo wa sasa wa AI Search](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) kwa ajili ya kuorodhesha na kusanidi zana.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

Kuwasha huduma ni sehemu moja tu ya mchakato wa urejeshaji. Kabla ya kupakia data yako mwenyewe:

1. Thibitisha kuwa una ruhusa ya kutumia hati hizo na uondoe taarifa nyeti.
2. Chagua modeli ya upachikaji inayotumika katika eneo lako na uweke toleo linalooana, aina ya uwekaji na vipimo vya vekta.
3. Unda/jaza faharasa kwa kutumia mchakato wa sampuli ulioandikwa.
4. Sanidi zana ya urejeshaji ya wakala itumie faharasa hiyo.
5. Jaribu urejeshaji, nukuu, uidhinishaji na tabia wakati hakuna hati inayohusika.

Usibadilishe kutoka `text-embedding-3-small` kwenda kwa modeli tofauti ya upachikaji bila kukagua vipimo na kujenga upya/kuorodhesha vekta upya inavyohitajika. Jina kama `retail-products` si katalogi iliyotekelezwa wala sera ya udhibiti wa ufikiaji.

## 5.3 Ufuatiliaji na uangalizi

Fuata [mwongozo wa uangalizi wa sampuli](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Hakikisha kuwa rasilimali ya Application Insights na muunganisho unaohitajika tayari vipo; ukibadilisha mipangilio ya miundombinu, tumia `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Tuma ombi la majaribio, kisha kagua kumbukumbu za programu za Container App na mwonekano wa ufuatiliaji wa wakala katika Foundry. Kagua muda wa kusubiri, miito ya zana, hitilafu na uhusiano kati ya ombi na ufuatiliaji. Usidhani kuwa telemetry imeunganishwa kwa sababu tu uwekaji umefaulu.

Acha `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` ikiwa imezimwa isipokuwa umekagua kwa uwazi ridhaa, uondoaji wa taarifa nyeti, muda wa kuhifadhi data na vidhibiti vya ufikiaji. Ufuatiliaji unaweza kuwa na hoja nyeti za zana au maudhui ya hati hata kama kumbukumbu za kawaida za programu zinaonekana kutokuwa na madhara.

## 5.4 Tathmini ya wakala

Sehemu ya kuanzia ya tathmini katika sampuli hii sasa ni [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py), si saraka ya `evals/` . Kutoka kwenye mzizi wa sampuli, tumia mazingira ya Python yanayotimiza mahitaji yake yaliyoandikwa:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Kabla ya kuendesha, kamilisha [masharti ya awali ya tathmini](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). Majaribio hupakia usanidi kutoka kwenye `.azure/<environment>/.env`iliyochaguliwa; thibitisha kuwa mazingira yaliyokusudiwa yamechaguliwa. Ingizo muhimu ni pamoja na:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, kwa kutumia umbizo linalohitajika na sampuli ya sasa (toleo lililokaguliwa hutumia `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, linalotumika kama uwekaji wa modeli ya mwamuzi

Kagua majaribio ili kuelewa chaguo la kitathmini, viwango vya kupita, majukumu yanayohitajika na gharama za modeli. Jaribio lililokamilika halimaanishi moja kwa moja kuwa kigezo cha ubora kimefaulu; kagua alama, hali zilizoshindwa/na zilizokuwa na hitilafu, pamoja na matokeo yaliyounganishwa ya Foundry.

### Kiendelezi tofauti cha tathmini cha AZD

Jaribio la Python hapo juu ni **mchakato mahususi wa sampuli**. Kiendelezi cha hiari cha `azure.ai.evaluations` ni mchakato tofauti, wenye `evals/azure.eval.yaml` usanidi wake. Husakinishwa kando, hakijajumuishwa katika kifurushi cha `microsoft.foundry` 1.0 kinachopatikana kwa jumla:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

Kwa maelezo kamili ya usanidi wa kiendelezi, angalia [michakato ya tathmini na uhamishaji](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). Tangu agents extension beta.22, usitumie tena amri za `azd ai agent eval` . Kusakinisha kiendelezi cha tathmini hakubadilishi majaribio ya Python ya sampuli wala kuunda usanidi wa tathmini kiotomatiki.

Kwa zoezi tofauti la **wakala mwenyeji linalopatikana kwa jumla**, tumia folda tupu nje ya sampuli ya warsha hii na ufuate [mwongozo wa Foundry wa kuhamisha kutoka mazingira ya ndani hadi kwenye wingu](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Hutumia AZD 1.37.0+, kifurushi cha `microsoft.foundry` , Python 3.13+, na uv ya sasa. Utakagua `azure.yaml`, ujaribu ndani ya mazingira ya ndani kwa Agent Inspector, upeleke msimbo chanzo ili Foundry ijenge kwa mbali, na utengeneze/na ukague seti ya data na rubriki kabla ya kusanidi `azd ai eval init --name quality`. Usibadilishe majaribio ya sampuli hii wala kudhani kuwa kusakinisha kifurushi kutabadilisha modeli yake ya upangishaji.

## 5.5 Majaribio ya usalama ya AI na tathmini endelevu

Sampuli ya sasa hutoa [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). Kamilisha masharti yake ya awali na ukague lengwa na gharama zinazokusudiwa kabla ya kuendesha:

```bash
pytest tests/test_red_teaming.py -s
```

Tumia uwekaji wa majaribio ulioidhinishwa na data sanisi. Kagua mashambulizi na matokeo yaliyotengenezwa; uchanganuzi huu hauthibitishi kuwa programu ni salama au inatii kanuni.

Mwongozo wa [uangalizi](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) pia unaeleza tathmini endelevu inayosanidiwa wakati wa kuwasha kontena. Hutathmini mwingiliano halisi wa watumiaji, si trafiki ya majaribio iliyotengenezwa, na usaidizi wa vitathmini hutofautiana kulingana na eneo. Bila mwingiliano, hakutakuwa na maingizo ya tathmini. Thibitisha toleo la sampuli lililosakinishwa na usanidi wa kitathmini badala ya kudhani kuwa kila uwekaji una mipangilio-msingi sawa.

Uthibitishaji ni tofauti na tathmini. Fuata nyaraka za sampuli kuhusu usanidi wa utambulisho/na ufikiaji. Hakuna “mbadala wa uthibitishaji wa msingi” ulioandikwa ambao unaweza kutegemewa kulinda kituo cha mwisho cha umma.

## 5.6 Zoezi la usanifu: ubinafsishaji wa rejareja

> [!WARNING]
> **Zoezi la usanifu, si uwekaji uliokamilika**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Andika mpango mfupi unaojibu masuala yafuatayo:

| Eneo | Uamuzi na ushahidi wa kukusanya |
|------|----------------------------------|
| Majukumu ya wakala | Anza na wakala mmoja, au toa sababu za kuwa na mawakala tofauti wa Mnunuzi na Uaminifu na mantiki ya uelekezaji |
| Data | Fafanua katalogi sanisi/na seti ya data ya zawadi, pamoja na wajibu wa kusasisha |
| Zana | Tekeleza vidhibiti vya kusoma pekee kwanza; bainisha uidhinishaji na uthibitishaji kwa shughuli zozote za kuandika |
| Modeli | Chagua modeli inayopatikana/na toleo lake/mchanganyiko wa SKU na uthibitishe mgao wa matumizi; epuka kutoa modeli ambazo hazitatumika |
| Urejeshaji | Fafanua uorodheshaji, vipimo vya upachikaji, nukuu na vidhibiti vya ufikiaji katika kiwango cha hati |
| Tathmini | Ongeza hali za majibu yanayotarajiwa, maswali yasiyoweza kujibiwa, matumizi ya zana na usalama zenye viwango vya wazi |
| Uendeshaji | Fafanua telemetry, muda wa kusubiri/bajeti ya hitilafu, vikomo vya gharama na wajibu wa kufanya usafishaji |

Kuhifadhi `custom-agents/shopper-agent-instructions.md` hakusababishi sampuli kupakia maudhui hayo. Tafuta msimbo wa programu unaounda/na kusasisha wakala, unganisha maagizo yako yaliyokaguliwa hapo, na uthibitishe toleo la wakala lililotokana nayo kabla ya kujaribu. Maagizo hayawezi kutoa ufikiaji wa data au zana ambazo hujatekeleza.

Tekeleza mabadiliko moja kwa wakati, peleka upya vipengele vilivyoathiriwa, kisha endesha tena maswali na tathmini zako za msingi. Hifadhi toleo linalofanya kazi kwa ajili ya kulinganisha. Kwa mawazo ya usanifu, angalia [ramani ya usanifu wa rejareja](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md), ambayo pia si programu kamili ya rejareja.

> [!NOTE]
> **MWISHONI MWA SOMO HILI UNATAKIWA KUWA NA**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Endelea hadi [Kuondoa Miundombinu](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->