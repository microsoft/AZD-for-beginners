# 2. Thibitisha Kiolezo

> Mwongozo wa chanzo ulipitiwa kulingana na AZD 1.37.2 na mfano wa sasa tarehe 4 Novemba 2026. Picha za skrini ni za vielelezo; urambazaji kwenye tovuti, mipangilio chaguomsingi ya kiolezo na upatikanaji wa huduma unaweza kubadilika. Ukaguzi huu haukujumuisha usambazaji wa moja kwa moja kwenye Azure.

> [!TIP]
> **Mwisho wa moduli hii, utaweza:**

    - [ ] Identify the sample's prerequisites and intended resources
    - [ ] Deploy the selected template into an intentional environment
    - [ ] Verify the application and agent behavior separately from deployment success
    - [ ] **Lab 2:** Record evidence of a working baseline, or an actionable deployment blocker

---

## 1. Angalia mahitaji ya awali

Zana ya [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) hudhibiti usambazaji wa programu kwa kutumia usanidi, miundombinu na msimbo wa kiolezo. Angalia toleo ulilosakinisha:

```bash
azd version
```

Tumia [usakinishaji wa sasa/maelekezo ya kusasisha](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd) ikihitajika. Mfano uliopitiwa unahitaji AZD `>=1.14.0`, lakini inashauriwa kutumia toleo la sasa linaloungwa mkono. Viendelezi vya AI vya hiari vina mahitaji tofauti ya matoleo; mtiririko wa kawaida wa `azd up` mfano huu hauhitaji kiendelezi cha mawakala.

Kabla ya kuunda rasilimali, soma [usanidi wa akaunti ya Azure](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/azure_account_setup.md) na [mwongozo wa usambazaji](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deployment.md). Thibitisha usajili wako, ruhusa, upatikanaji wa modeli, kiwango cha kikanda na gharama zinazotarajiwa. Akaunti ya Azure isiyolipishwa haihakikishi ufikiaji au matumizi yasiyolipishwa ya kila huduma inayohitajika.

## 2. Fungua mfano uliochaguliwa

Tumia [Anza kutumia AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents) hifadhi ya msimbo iliyoanzishwa katika Moduli ya 1. Ikiwa hujaianzisha, chagua mojawapo ya njia hizi mbadala:

- Fungua [Codespace ya mfano](https://github.com/codespaces/new/Azure-Samples/get-started-with-ai-agents).
- Nakili mfano na ufuate usanidi wake wa ndani wa/dev-container.
- Katika **saraka tupu**, tekeleza:

```bash
azd init --template Azure-Samples/get-started-with-ai-agents .
```

Usianzishe kiolezo cha pili juu ya mradi uliopo. Tekeleza amri zinazofuata ukiwa kwenye mzizi wa mfano ulio na `azure.yaml`, si mzizi wa hifadhi ya msimbo ya kozi.

Mfano huu huendesha programu ya gumzo inayotumia agent katika Container Apps na kuunda rasilimali za Foundry zinazoiunga mkono. Kagua usanifu wa sasa na huduma za hiari badala ya kuchukulia picha ya zamani ya skrini kuwa orodha kamili ya rasilimali.

![Mchoro wa usanifu wa mfano](../../../../../translated_images/sw/architecture.8cec470ec15c65c7.webp)

## 3. Sambaza kwa uangalifu

```bash
azd auth login
azd up
```

Kagua vidokezo:

1. Chagua jina la kipekee la mazingira ya AZD.
2. Chagua usajili unaokusudia kutumia, si usajili wowote unaotolewa kwanza tu.
3. Chagua eneo linalotumia toleo la modeli/linalohitajika/na SKU yake pamoja na kiwango chako.
4. Soma matokeo ya utoaji wa rasilimali, usambazaji na hook za baada ya usambazaji.

Mipangilio chaguomsingi iliyopitiwa inajumuisha `gpt-5-mini`, toleo `2025-08-07`, na `GlobalStandard`. Kagua kiolezo ulichoanzisha na [miundo ya modeli inayoungwa mkono/pamoja na maeneo yake](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support). Hakuna eneo linalohakikishwa kufanya kazi katika hali zote.

Muda wa usambazaji hutofautiana. Ikiwa utoaji wa rasilimali utashindwa, hifadhi ujumbe wa hitilafu na urekebishe kisababishi kabla ya kujaribu tena. Usifute usambazaji au kufuta rasilimali kabisa kama hatua ya jumla ya kutatua matatizo.

## 4. Thibitisha programu

```bash
azd show
```

Fungua anwani ya `api_and_frontend`, au tafuta Container App katika kikundi cha rasilimali cha usambazaji kwenye [tovuti ya Azure](https://portal.azure.com/). Fuata maelekezo ya ufikiaji na/uthibitishaji ya mfano ikiwa kuingia kunahitajika; usizime uthibitishaji ili tu kufanikisha jaribio la awali.

![Picha ya skrini ya programu ya mfano](../../../../../translated_images/sw/03-test-application.471910da12c3038e.webp)

Jaribu maswali machache ya [mfano](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/sample_questions.md):

- Swali la jumla la ukweli.
- Swali ambalo jibu lake linapaswa kupatikana kwenye nyaraka zilizopakiwa za mfano.
- Swali ambalo haliwezi kujibiwa kutokana na nyaraka hizo.

Thibitisha kwamba kiolesura kinafunguka, API inajibu, urejeshaji unatumia data inayotarajiwa, marejeo yanalingana na maudhui ya chanzo, na maswali yasiyoweza kujibiwa yanashughulikiwa ipasavyo. Ujumbe wa `azd up` mafanikio pekee hautoshi kuthibitisha matokeo haya.

## 5. Kagua agent iliyosambazwa

Fungua mradi wako katika [tovuti ya Foundry](https://ai.azure.com/). Katika mtiririko wa tovuti uliopitiwa, chagua **Build**, kisha **Agents**, na utafute agent iliyoundwa na mfano. Majina ya vipengee vya urambazaji yanaweza kubadilika.

Rekodi:

- Jina na toleo la agent.
- Usambazaji wa modeli uliosanidiwa kwa ajili yake.
- Maagizo halisi na zana zilizowezeshwa.
- Ni faili zipi au faharasa gani ya utafutaji imeunganishwa, na ikiwa usanidi umekamilika kwa mafanikio.

Mfano uliopitiwa hutumia kitambulisho cha agent katika muundo wa `agent_name:agent_version` kwa majaribio yake ya tathmini. Usinakili kitambulisho cha/thread cha agent ya zamani kutoka kwenye picha ya skrini na kukitumia katika mtiririko mpya wa API.

Linganisha nyaraka zilizopakiwa na `src/files/` katika toleo uliloanzisha. Picha za awali za skrini zilionyesha faili 32; idadi hiyo si mpangilio chaguomsingi wa sasa unaohakikishwa. Thibitisha majibu yoyote kuhusu wateja wa mfano/au bidhaa zake kwa kutumia data halisi ya chanzo ya kubuniwa, na usipakie data halisi ya wateja kwa zoezi hili.

## 6. Linganisha na playground

Fungua playground ya agent uliyochagua katika Foundry na uulize swali lilelile la urejeshaji. Linganisha toleo la agent lililosanidiwa, zana, marejeo na ubora wa jibu na zile za programu iliyosambazwa.

Majibu hutolewa kwa uwezekano; kufanana neno kwa neno si kigezo. Ikiwa matokeo yanatofautiana sana, hakikisha kuwa programu na playground vinatumia mradi, agent na toleo la/chanzo cha maarifa sawa.

## 7. Angalia mahitaji ya awali ya ufuatiliaji

Mwongozo wa [ufuatiliaji wa mfano](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md) ndio chanzo cha msingi cha maelekezo kuhusu usanidi wa ufuatiliaji, tathmini na red-teaming.

Katika mipangilio chaguomsingi ya miundombinu iliyopitiwa, Application Insights imewezeshwa lakini **ufuatiliaji wa mteja umezimwa** (`ENABLE_AZURE_MONITOR_TRACING=false`). Kuunda rasilimali ya ufuatiliaji hakuthibitishi kuwa programu inatuma ufuatiliaji. Moduli ya 5 inaeleza jinsi ya kuwezesha ufuatiliaji na kutuma ombi la majaribio.

Tumia kumbukumbu za programu za Container App kuchunguza hitilafu za uanzishaji/na hitilafu za API. Katika Foundry, kagua mitazamo ya ufuatiliaji na ufuatiliaji wa agent inayopatikana. Maingizo ya tathmini yanahitaji usanidi husika, eneo lenye tathmini zinazoungwa mkono/na maombi halisi; hayahakikishwi kuonekana kiotomatiki katika kila uendeshaji.

Acha kunasa maudhui ya kidokezo na/jibu kumezimwa isipokuwa mahitaji yake ya faragha, muda wa kuhifadhi, ufikiaji na kuficha taarifa nyeti yamepitiwa.

## 8. Elewa thamani za mazingira

AZD huhifadhi mazingira yaliyochaguliwa chini ya `.azure/<environment-name>/`. Ingizo zinazodumu na matokeo ya usambazaji yanaweza kusomwa kwa kutumia:

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

`azd env get-values` huorodhesha thamani zote, ambazo zinaweza kujumuisha usanidi nyeti. Usibandike matokeo hayo kwenye masuala au kumbukumbu za umma.

AZD hutumia mazingira yaliyochaguliwa wakati wa kutekeleza amri zake/za hook, huku vigezo vya mazingira vya mchakato pia vikiweza kuathiri amri na violezo. Hii **haimaanishi** kwamba thamani zitasafirishwa kwenda kwenye ganda kuu au kila mchakato wa Python ulioanzishwa kivyake. Fuata [maelekezo ya usanidi wa ndani](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/local_development.md).

Mipangilio chaguomsingi ya kiolezo inaweza kutumika katika `infra/main.parameters.json` bila kuonekana kama thamani za ndani zilizoainishwa wazi. Kuweka kigezo chochote tu hakubadilishi miundombinu isipokuwa kiolezo kikitumie kigezo hicho.

Kwa mfano, ili kuchagua wazi mipangilio chaguomsingi ya modeli iliyopitiwa:

```bash
azd env set AZURE_AI_AGENT_MODEL_NAME gpt-5-mini
azd env set AZURE_AI_AGENT_MODEL_VERSION 2025-08-07
azd env set AZURE_AI_AGENT_DEPLOYMENT_SKU GlobalStandard
azd provision --preview
azd up
```

Kagua uoanifu, uwezo, upatikanaji na mabadiliko yaliyopangwa kwanza. Mabadiliko ya miundombinu yanahitaji utoaji wa rasilimali; `azd deploy` peke yake haitoshi. Mabadiliko ya modeli zinazoungwa mkono kwa kawaida hayahitaji kuondoa programu nzima.

`azd env refresh` hupata matokeo ya usambazaji kwa mazingira unayoweza kufikia; hairejeshi ingizo zote maalum, haisawazishi siri, wala haichukui nafasi ya usimamizi wa usanidi.

## 9. Rekodi hali yako ya msingi

- [ ] Mazingira, usajili, eneo na modeli sahihi vimethibitishwa.
- [ ] Utoaji wa rasilimali, usambazaji na hook zinazohitajika za usanidi zimekamilika bila hitilafu zisizotatuliwa.
- [ ] Ufikiaji wa programu, gumzo, urejeshaji na marejeo vimekaguliwa.
- [ ] Toleo la/agent na chanzo cha maarifa vimetambuliwa.
- [ ] Mahitaji ya awali ya ufuatiliaji na vizuizi vyovyote vilivyosalia vimerekodiwa.

Endelea kwenye [Changanua Kiolezo](3-Deconstruct-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->