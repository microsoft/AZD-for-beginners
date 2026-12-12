# Kumbukumbu ya Mabadiliko - AZD Kwa Wanaoanza

## Utangulizi

Kumbukumbu hii ya mabadiliko inaandika mabadiliko, masasisho na maboresho yote muhimu katika hazina ya AZD Kwa Wanaoanza. Tunafuata kanuni za ulinganishaji wa matoleo ya kisemantiki na tunatunza kumbukumbu hii ili kuwasaidia watumiaji kuelewa kilichobadilika kati ya matoleo.

## Malengo ya Kujifunza

Kwa kupitia kumbukumbu hii ya mabadiliko, utaweza:
- Kufuatilia vipengele vipya na maudhui yaliyoongezwa
- Kuelewa maboresho yaliyofanywa kwenye nyaraka zilizopo
- Kufuatilia marekebisho ya hitilafu ili kuhakikisha usahihi
- Kufuatilia mabadiliko ya nyenzo za kujifunzia kadiri muda unavyopita

## Matokeo ya Kujifunza

Baada ya kupitia maingizo ya kumbukumbu ya mabadiliko, utaweza:
- Kutambua maudhui na nyenzo mpya zinazopatikana kwa ajili ya kujifunzia
- Kuelewa sehemu zilizosasishwa au kuboreshwa
- Kupanga njia yako ya kujifunza kwa kutumia nyenzo za sasa zaidi
- Kutoa maoni na mapendekezo kwa ajili ya maboresho ya baadaye

## Historia ya Matoleo

### [Unreleased] - 2026-12-10

#### Uboreshaji na uthibitishaji wa sampuli
- Imerekodiwa azd **1.40.2**, vitegemezi vya programu ya sasa ya ndani, na tofauti kati ya toleo kuu la sasa na toleo la chini kabisa la kifurushi cha Foundry.
- Imefanywa ya kisasa programu nne za ndani na kuthibitishwa tabia yake iliyoandikwa, inayotegemea Azure: CRUD ya Flask, lango/maombi ya bidhaa na telemetry inayohusishwa, uhifadhi wa SQL kwa kutumia utambulisho unaosimamiwa unaofaa, na gumzo lisilo na nenosiri lenye historia ya mazungumzo.
- Imerekebishwa modeli ya rejareja/toleo/chaguomsingi za SKU na kuongezwa kikagua makisio kinachotumia Entra sanisi chenye vizuizi vya majibu yaliyokamilika, majibu halisi, umbo la embedding, uelekezaji upya na hitilafu za faragha. Majaribio kumi na moja ya rejareja yanaendeshwa bila stakabadhi za Azure katika CI ya nyaraka.
- Imeundwa picha kamili ya vipengele vya kontena ya maendeleo ya Bookworm na kurekebisha matatizo ya vipengele vya Docker, usakinishaji wa hiari wa kifurushi cha Node na ufungashaji wa Azure CLI.
- Yamewekwa matoleo mahususi kwa hazina kumi za nje na kuandikwa matokeo yote 20 ya vipengele: picha nne, miunganisho miwili ya C# API na majaribio matano ya ujenzi wa moduli za Java/yamekamilika; vitengo tisa bado vimezuiwa.

#### Nyaraka na njia ya kujifunza
- Imeunganishwa [rekodi ya uthibitishaji wa sampuli](examples/VALIDATION.md) kutoka kwenye kozi na sehemu za kuanzia za sura, huku mapitio ya kihistoria ya sura yakitenganishwa na ukaguzi mpya uliofanywa wa sampuli.
- Imesasishwa [mwongozo wa masomo](resources/study-guide.md) na maelekezo ya haraka kwa wanaoanza ili kutumia sampuli ya Flask inayodumishwa badala ya violezo vya todo vilivyohifadhiwa kwenye kumbukumbu.
- Zimetofautishwa programu za ndani zinazoweza kuendeshwa, vielelezo vya rejareja, miundo ya chanzo cha nje, makisio ya modeli na kazi ya kuwa tayari kwa uzalishaji.
- Zimeandikwa mipango mitano tofauti ya usambazaji wa nje, ingizo sanisi pekee, uthibitishaji usio na nenosiri na wajibu wazi wa usafishaji.

#### Vizuizi na faragha
- Utoaji kamili wa rejareja katika maeneo mengi bado umezuiwa na uwezo wa huduma na kizuizi cha utoaji kinachotokana na huduma. Ufanisi wa orodha/wa makisio ya embedding hauthibitishi programu nzima ya rejareja.
- Uundaji wa awali wa kontena la maendeleo kwa kawaida ulikumbana na hitilafu za TLS za PyPI ya umma; njia dhahiri ya kioo iliyothibitishwa kwa cheti ilifaulu. Uendeshaji wa Docker-in-Docker wenye mapendeleo na uanzishaji wa Codespaces unaohitaji mwingiliano havikujaribiwa.
- Ukaguzi wa miundo ya nje ulitumia msimbo safi wa chanzo cha umma, huku njia mbadala za usafirishaji wa vifurushi vya umma zikiwa zimewekewa lebo wazi; hakuna usambazaji wa wingu la nje, data ya faragha, funguo za API zilizohifadhiwa wala manenosiri yaliyotumika.
- Rekodi za umma hazijumuishi akaunti za faragha/vitambulishi vya rasilimali, thamani za endpoint, utupaji wa mazingira, tokeni, matokeo ya modeli na vekta. Marejeleo yaliyohifadhiwa kwenye kumbukumbu na maingizo ya zamani ya kumbukumbu ya mabadiliko ni ya kihistoria, si mapendekezo ya sasa ya usambazaji.
- Usafishaji wa rejareja ulioidhinishwa kando umekamilika, na kutokuwepo kwa kikundi cha rasilimali kumethibitishwa wazi. Kikundi maalumu cha Foundry cha gumzo bado kipo na kimehifadhiwa; vikundi vya muda vya awali na kikundi mbadala kisichotumika havipo. Hakuna ufutaji uliotumwa tena wala ufutaji wa rasilimali zisizohusiana au usafishaji wa ufutaji laini uliofanywa.

### [v3.25.0] - 2026-11-09

#### Kiendelezi cha Microsoft Foundry 1.0 sasa kinapatikana kwa ujumla

Kifurushi cha `microsoft.foundry` 1.0 ni **kinapatikana moja kwa moja na kwa ujumla**, kama ilivyotangazwa tarehe [5 Novemba 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Kozi sasa inafundisha mtiririko wa kazi wa toleo rasmi la GA, si toleo lijalo. Anza kutumia AZD **1.37.0 au toleo jipya zaidi** na `azd ext install microsoft.foundry`.

#### Kinapatikana katika sasisho hili la kozi
- Mwongozo wa Kiingereza unatumia kifurushi cha GA kama njia chaguomsingi ya usakinishaji na kueleza viendelezi vyake saba vya msingi, vinavyotolea matoleo kivyake.
- Mafunzo ya [wakala anayopangishwa](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) yanaangazia sampuli ya Responses API ya Python Agent Framework ya chanzo cha awali, uv ya sasa, Python 3.13+, uteuzi mpya wa/mradi uliopo, matumizi tena ya modeli na mapitio ya `azure.yaml`.
- Mtiririko wa kazi kutoka ndani hadi wingu unajumuisha majaribio ya Agent Inspector, gharama za miito ya modeli inayotumia Azure, miundo ya msimbo wa mbali, uombaji wa iliyosambazwa, ufuatiliaji wa wingu, hakikisho la usambazaji, kumbukumbu na uchunguzi.
- Mwongozo tofauti wa tathmini unaeleza uundaji na mapitio ya seti za data/rubriki, usanidi wa tathmini yenye jina, usajili wa vipengee na ukaguzi wa matokeo. Maelekezo ya zamani ya uboreshaji wa tathmini/yanabaki kuwa historia ya uhamishaji, si msingi wa sasa wa toleo.
- Mwongozo wa Foundry CI/CD unajumuisha usakinishaji wa kiendelezi kwenye runner, usambazaji ulioidhinishwa, ufikiaji wa vipengee vya tathmini/na kigezo dhahiri cha ubora.
- Mwongozo wa usafishaji unatofautisha miradi ya Foundry iliyoundwa upya na ile iliyotumika tena. Warsha inaunganisha kwenye zoezi tofauti la GA bila kubadilisha majaribio yake mahususi ya sampuli.
- Urambazaji wa kozi, malengo ya kujifunza, masharti ya awali ya usanidi, karatasi ya muhtasari, Maswali Yanayoulizwa Mara kwa Mara na mwongozo wa masomo vinaakisi mtiririko wa kazi wa GA. Tafsiri zilizozalishwa hazihaririwi kwa mikono.

#### Wigo wa mapitio
- Kwa kutegemea tangazo la GA, mwongozo wa Microsoft Learn uliounganishwa na usanidi wa sampuli ya chanzo cha awali. Hakuna utoaji halisi wa Azure, usambazaji, uombaji wa modeli wala tathmini iliyofanywa.
- GA ya kifurushi haimaanishi kuwa kila kipengele cha hiari, kiendelezi huru au SDK kimefikia GA, wala kuthibitisha kuwa mifano hiyo iko tayari kwa uzalishaji.

### [v3.24.0]- 2026-11-04

#### Imerekebishwa
- Imerekebishwa urambazaji wa kozi ya Kiingereza, njia za kurasa zilizohamishwa, viungo vya ndani vilivyokosekana na marejeleo ya nje yaliyopitwa na wakati, yakiwemo kiungo cha Sura ya 2 kuelekea mwongozo wa AI ya uzalishaji.
- Mwongozo wa sasa umepitiwa kwa kulinganisha na AZD 1.37.2, agents 1.0.0-beta.23 na evaluations 1.0.0-beta.2 zilizochapishwa. Umeandikwa mtiririko tofauti wa `azd ai eval` uhamishaji wa usanidi wa workflow na uboreshaji.
- Imerekebishwa bendera za CLI zisizotumika, mipaka ya uthibitishaji, maelekezo ya siri za mazingira/kwa maandishi ya kawaida, masasisho ya miundombinu, usanidi wa modeli na mifano ya urejeshaji inayofuta data.
- Warsha imesasishwa kwa kulinganisha na sampuli ya sasa ya AI Agents, ikijumuisha hooks halisi, ingizo za usanidi, majaribio ya tathmini, sehemu za kuanzia za red-teaming na uangalizi.
- Imerekebishwa madai ya utekelezaji wa mifano na matatizo yanayohusiana ya programu/miundombinu/ya usanidi. Maudhui ya usanifu wa rejareja yametofautishwa wazi na programu kamili inayofanya kazi.
- Imerejeshwa matriksi ya lugha ya CodeQL, imechaguliwa Node.js 24 inayotumika kwa kontena la maendeleo, na vidhibiti vya usanidi vimefanywa kuripoti amri za matoleo zilizoshindwa.

#### Imeongezwa
- Kikagua kiungo cha nje kinachotumia Kiingereza pekee/bila muunganisho wa intaneti, majaribio ya urejeleaji na mtiririko wa nyaraka unaojenga pia warsha katika hali kali. Tafsiri zilizozalishwa na picha zilizotafsiriwa hazijajumuishwa.

#### Wigo wa uthibitishaji
- Ukaguzi wa chanzo, sintaksia, usanidi, tabia ya ndani na viungo vya mtandao hauthibitishi uwezekano wa usambazaji halisi wa Azure, mgao wa rasilimali, RBAC, upatikanaji wa modeli katika eneo, utozaji, uzingatiaji wa usalama wala utayari wa uzalishaji.
- Maingizo ya zamani hapa chini ni rekodi za kihistoria, si maelekezo ya sasa ya amri au matoleo.

### [v3.23.0] - 2026-07-13

#### Usasishaji wa AZD 1.27.1: Kusasisha Ulinganifu wa Toleo
**Toleo hili linathibitisha upya kozi kwa kulinganisha na `azd` `1.27.1` (Julai 2026, toleo thabiti la hivi karibuni) na kiendelezi cha sasa cha AI agent cha onyesho la kukagua `azure.ai.agents` `1.0.0-beta.5`, na kusasisha mabango yote ya “imethibitishwa kwa kulinganisha na” baada ya matoleo 1.26.0, 1.27.0 na 1.27.1.**

#### Mabadiliko
- **✅ Msingi wa uthibitishaji umesasishwa** kutoka `azd 1.25.6` (Juni 2026) hadi `azd 1.27.1` (Julai 2026) katika README ya msingi, README zote za sura, somo la kontena la maendeleo la Sura ya 1 (pamoja na mifano ya matoleo yaliyowekwa mahususi), somo la violezo maalum la Sura ya 4, somo la mawakala wengi la Sura ya 5 na nyaraka za warsha
- **🤖 Msingi wa Sura ya 2 umesasishwa** kutoka `azd 1.23.12` (Machi 2026) hadi `azd 1.27.1` katika `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`, na `microsoft-foundry-integration.md`; tarehe za dokezo la uthibitishaji zimesasishwa kuwa 2026-07-13
- **🧩 Toleo la kiendelezi cha AI agent limepandishwa** kutoka `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` hadi toleo la sasa la `1.0.0-beta.5` katika README ya Sura ya 2 na `agents.md`
- **🧪 Mfano wa uthibitishaji wa warsha** (`azd version` matokeo) yamesasishwa kuwa `1.27.1`

#### Dokezo kuhusu matoleo husika ya azd (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Usaidizi wa Go kwa Azure Functions kwenye Flex Consumption, `azd config sub-filter` vichujio vya usajili kwa kila mpangaji, vifurushi vya viendelezi vinavyojitosheleza (`azd x pack --bundle`), na `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Kuunda modeli za miradi ya Azure AI Foundry/mawakala moja kwa moja katika `azure.yaml` (bila Bicep/bila Terraform), usaidizi wa uwekaji wa kontena kwa App Service (`host: appservice` + `language: docker`), amri za moja kwa moja za `-s/--source` kwa `azd extension` na `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` bendera ya `azd extension install`, modeli zilizopitwa na wakati zimeondolewa kwenye katalogi/maswali ya mgao kwa chaguomsingi, pamoja na marekebisho kadhaa ya hitilafu

#### Faili Zilizosasishwa
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md`
- `docs/chapter-01-foundation/dev-containers.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/custom-templates.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

### [v3.22.0] - 2026-06-16

#### Kujaza Mapengo kwa Wanaoanza #2: Uandishi wa Violezo, Kontena za Maendeleo, Pulumi, Azure DevOps, Service Principals na Mengineyo
**Toleo hili linaziba mapengo ya kati yaliyosalia yaliyojitokeza katika uchanganuzi wa azd-coverage: jinsi ya kuandika na kuchapisha kiolezo chako mwenyewe, mazingira ya dev-container/na Codespaces yanayoweza kuzalishwa tena, mtoa huduma wa miundombinu wa Pulumi, mafunzo ya Azure DevOps CI/CD, uthibitishaji wa service principal, mwongozo wa kuchagua jukwaa la kupangisha (AKS/Spring Apps), `azd restore`/`azd package` maelezo, ushughulikiaji wa hitilafu za hook na mbinu za mazingira ya pamoja ya/timu.**

#### Yameongezwa
- **🧱 Somo jipya la Sura ya 4** `docs/chapter-04-infrastructure/custom-templates.md` — kuandika kiolezo chako cha azd: muundo unaohitajika (`azure.yaml`, `infra/`, `src/`), `metadata.template` sehemu `uniqueString()` tokeni ya rasilimali na `azd-env-name` lebo, kupima ndani kwa kutumia `azd init --template <local-path>`, kuchapisha kwenye GitHub na kuwasilisha kwenye jumba la Awesome AZD
- **📦 Somo jipya la Sura ya 1** `docs/chapter-01-foundation/dev-containers.md` — mazingira ya azd yanayoweza kuzalishwa tena kwa kutumia Dev Containers na GitHub Codespaces: `.devcontainer/devcontainer.json` ndogo zaidi kwa kutumia kipengele rasmi cha `ghcr.io/azure/azure-dev/azd` , vipengele mahususi vya lugha, `docker-in-docker` kwa wapangishaji wa kontena na `azd auth login --use-device-code` kwa kuingia kwa mbali
- **🧩 Pulumi na azd** sehemu katika `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, mpangilio wa folda za Pulumi, stack zilizopangwa kulingana na mazingira ya azd na matokeo yanayohitajika/uwekaji wa lebo na `azd up` / `azd down` mtiririko wa kazi
- **🎯 Mwongozo wa kuchagua jukwaa la kupangisha** katika `docs/chapter-04-infrastructure/provisioning.md` — ulinganisho unaoeleweka kwa wanaoanza wa `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`, na `springapp`, pamoja na mwongozo wa wakati wa kuchagua AKS au Azure Spring Apps
- **🛠️ Mafunzo ya Azure DevOps CI/CD** katika `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, muunganisho wa huduma wenye muungano wa utambulisho wa mzigo wa kazi (OIDC), faili iliyozalishwa ya `azure-dev.yml`na usanidi wa kikundi cha vigezo
- **🔑 Service Principals (Mchoro wa 4)** umeongezwa kwenye `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, utekelezaji usiohitaji mwingiliano `azd auth login` kwa kutumia siri ya mteja dhidi ya taarifa za utambulisho zilizounganishwa/za OIDC, wakati wa kuzitumia na uhifadhi salama wa stakabadhi
- **🪝 Ushughulikiaji wa hitilafu za hook** sehemu ndogo katika `docs/chapter-04-infrastructure/deployment-guide.md` — misimbo ya kutoka na `set -e`, `continueOnError`, kupima hooks kivyake kwa kutumia `azd hooks run`, makasha ya amri mahususi kwa mfumo wa uendeshaji na `--debug`
- **👥 Timu na / mazingira ya pamoja** sehemu katika `docs/chapter-03-configuration/configuration.md` — vitu vinavyohifadhiwa ndani ya `.azure/`, vitu vya kuweka kwenye gitignore, mazingira kwa kila msanidi programu `azd env list`/`select`na kutoa thamani za mazingira katika CI/CD
- **🧰 `azd restore` na kupanua `azd package`** maelezo katika `resources/cheat-sheet.md` — kurejesha vitegemezi na kujenga kifurushi kinachoweza kupelekwa bila kukipeleka

#### Yaliyobadilishwa
- **🧭 Jedwali la masomo ya Sura ya 4** limesasishwa kujumuisha somo jipya la "Kuandika Kiolezo Chako Mwenyewe" (Somo la 3)
- **🧭 Jedwali la masomo ya Sura ya 1** limesasishwa kujumuisha somo jipya la "Dev Containers na Codespaces" (Somo la 5); viungo vya chini vya urambazaji vimeunganishwa kati ya `bring-your-own-app.md` na `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Kuziba Mapengo kwa Vitendo kwa Wanaoanza: Somo la Vitendo la Mawakala Wengi, "Leta Programu Yako Mwenyewe," Terraform, na/Mwongozo wa CI/CD
**Toleo hili linaziba mapengo makubwa zaidi katika mwongozo kamili wa wanaoanza kwa kuongeza masomo mawili mapya ya vitendo (mwongozo wa vitendo wa mawakala wengi unaoweza kupelekwa na kuongeza azd kwenye programu iliyopo), utangulizi unaofaa kwa wanaoanza kuhusu hooks, sehemu ya Terraform pamoja na azd, mwongozo wa hatua kwa hatua wa pipeline ya GitHub Actions, ufafanuzi wa viendelezi vipya vya onyesho la awali, na orodha ya wazi ya ukaguzi wa kuthibitisha upelekaji.**

#### Yaliyoongezwa
- **🤝 Somo jipya la Sura ya 5** `docs/chapter-05-multi-agent/multi-agent-basics.md` — mwongozo wa vitendo kabisa wa mawakala wawili unaoweza kupelekwa (mratibu + wataalamu) kwa kutumia kiolezo halisi (`contoso-creative-writer`), unaoeleza wakati wa kutumia mawakala wengi, `azd up` mtiririko wa kazi, kuelewa rasilimali zilizowekwa, ufuatiliaji kati ya mawakala, ubinafsishaji na usafishaji
- **📦 Somo jipya la Sura ya 1** `docs/chapter-01-foundation/bring-your-own-app.md` — jinsi ya kuongeza azd kwenye mradi uliopo kwa kutumia `azd init` ("tumia msimbo katika saraka ya sasa"), kuelewa `azure.yaml` na `infra/`, `azd infra generate`, utambuzi wa mwenyeji, na kupeleka kwa kutumia `azd up`
- **🌐 Sehemu ya Terraform pamoja na azd** imeongezwa kwenye `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` usanidi, `.tf` muundo wa folda, `AZURE_*` matokeo yanayohitajika na `azd-env-name` uwekaji wa lebo, na `azd up` / `azd down` mtiririko wa kazi (huziba pengo la kudai kuwa Terraform inatumika lakini kuonyesha Bicep pekee)
- **⚙️ Mwongozo wa hatua kwa hatua wa GitHub Actions** katika `docs/chapter-08-production/production-ai-practices.md` — kuanzia hazina ya GitHub hadi upelekaji wa kiotomatiki: `azd pipeline config`, vitambulisho vilivyounganishwa vya OIDC (hakuna siri zilizohifadhiwa), vilivyotengenezwa `azure-dev.yml`, na mwongozo kuhusu siri dhidi ya vigeu
- **🪝 Utangulizi kwa wanaoanza wa "Mgeni kwenye hooks?"** katika `docs/chapter-04-infrastructure/deployment-guide.md` — hook ni nini, jedwali la hatua za hook, hook ya kwanza rahisi, na jinsi ya kuendesha hooks kwa mikono kwa kutumia `azd hooks run`
- **✅ "Orodha ya ukaguzi ya "Thibitisha Upelekaji Wako"** imeongezwa kwenye Hatua ya 5 ya `docs/chapter-01-foundation/first-project.md` — jaribio la haraka, ukaguzi wa endpoint ya afya, na vigezo vya wazi vya mafanikio
- **🧩 Ufafanuzi wa viendelezi vipya vya onyesho la awali** `azure.ai.skills` na `azure.ai.connections` (ni nini na wakati wa kuvitumia) katika `docs/chapter-08-production/production-ai-practices.md`

#### Yaliyobadilishwa
- **🧭 Jedwali la masomo ya Sura ya 5** limerekebishwa: `multi-agent-basics.md` sasa ni Somo la 1 (somo pekee la vitendo kabisa), huku lebo zikieleza kwa usahihi kuwa Somo la 2 limo katika Sura ya 6 na hali ya Retail ni mchoro wa usanifu, si kiolezo cha amri moja
- **🧭 Jedwali la masomo ya Sura ya 1** sasa linajumuisha somo jipya la "Leta Programu Yako Mwenyewe" (Somo la 4)
- **🔗 Viungo vya chini vya urambazaji** vimesasishwa: `first-project.md` sasa linaelekeza mbele kwenye `bring-your-own-app.md`

#### Imerekebishwa
- **🧱 Pengo la Terraform la "imedaiwa lakini haikuonyeshwa" limezibwa** — awali kozi ilitaja usaidizi wa Terraform bila kuionyesha
- **🔀 Viungo vya kuvuka vya Sura ya 5 vinavyopotosha vimerekebishwa** vilivyodokeza kuwa utekelezaji kamili wa mawakala wengi ulikuwepo ilhali kulikuwa na mchoro wa usanifu pekee

#### Faili Zilizosasishwa
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(jipya)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(jipya)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### Usasishaji wa AZD 1.25.6, Amri Kamili za Mzunguko wa Maisha wa Wakala na Kubadilishwa kwa Jina la Aspire
**Toleo hili linathibitisha upya kozi kulingana na `azd` `1.25.6` (Juni 2026) na `azure.ai.agents` `0.1.40-preview` kiendelezi, linapanua mwongozo wa AI kutoka "kuunda kiunzi cha wakala" hadi mzunguko kamili wa maisha wa wakala (jaribu → tathmini → boresha → kagua → futa), linaangazia vipya `azure.ai.skills` na `azure.ai.connections` viendelezi vya onyesho la awali, na linabainisha mabadiliko ya jina la bidhaa kutoka ".NET Aspire" hadi "Aspire".**

#### Yaliyoongezwa
- **🔁 Ufafanuzi kamili wa mzunguko wa maisha wa wakala** kwa wanaoanza na wahandisi wa AI katika nyaraka zote:
  - `docs/chapter-01-foundation/azd-basics.md` — Jedwali la mzunguko wa maisha (unda kiunzi → jaribu → pima → boresha → kagua → safisha) limeongezwa kwenye sehemu ya Viendelezi na Amri za AI
  - `docs/chapter-08-production/production-ai-practices.md` — Sehemu mpya ya "Kusimamia Mzunguko wa Maisha wa Wakala" inayojumuisha `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, na `delete --force`
  - `resources/cheat-sheet.md` — Amri za Wakala wa AI zilizopanuliwa kwa `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, na `delete --force`
- **🧩 Viendelezi vipya vya onyesho la awali** vimeandikwa: `azure.ai.skills` (stadi za wakala zinazoweza kutumika tena) na `azure.ai.connections` (miunganisho ya Foundry) vimeongezwa kwenye jedwali la viendelezi na mwongozo wa marejeo wa haraka
- **⏱️ Mwongozo wa muda wa majibu** — `azd ai agent invoke` mifano sasa inabainisha kuwa huchapisha ucheleweshaji wa jumla na muda hadi baiti ya kwanza
- **📌 Bango la toleo** katika README kuu linalowaelekeza wanafunzi kwenye `azd version` na `azd upgrade`

#### Yaliyobadilishwa
- **✅ Msingi wa uthibitishaji umesasishwa** kutoka `azd 1.23.12` (Machi 2026) hadi `azd 1.25.6` (Juni 2026) katika README za sura zote na nyaraka za warsha
- **🤖 Dokezo la kiendelezi katika Sura ya 2** limesasishwa kutoka `azure.ai.agents` `0.1.18-preview` hadi `0.1.40-preview`
- **🧪 Mfano wa uthibitishaji wa warsha** (`azd version` matokeo) yamesasishwa kuwa `1.25.6`
- **🧭 README ya "Nini Kipya katika azd Leo"** imesasishwa ili kuangazia mzunguko kamili wa maisha wa wakala, viendelezi vipya vya AI, na marekebisho ya hivi karibuni yanayorahisisha matumizi (`azd init` utendaji usiobadilika wa marudio, `azd auth login` kufuta tokeni zilizopitwa na wakati, `azd tool` kidokezo cha mara ya kwanza)
- **📖 agents.md ya Sura ya 2 (Chaguo la 4)** sasa linawaelekeza wanafunzi kwenye amri za mzunguko wa maisha baada ya upelekaji badala ya kuishia kwenye `azd up`

#### Imerekebishwa
- **🏷️ Majina ya bidhaa** — dokezo kuhusu kubadilishwa kwa jina la Aspire limeongezwa (".NET Aspire" sasa inaitwa tu "Aspire"); usaidizi wa azd kwa Aspire haujabadilika
- **🔎 Uthibitishaji wa toleo la moja kwa moja** umethibitishwa kwa kutumia mpasho wa matoleo ya Azure Developer CLI: CLI thabiti `1.25.6` (2026-06-12) na `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### Faili Zilizosasishwa
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `resources/cheat-sheet.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

---

### [v3.19.1] - 2026-03-27

#### Ufafanuzi wa Utangulizi kwa Wanaoanza, Uthibitishaji wa Usanidi na Usafishaji wa Mwisho wa Amri za AZD
**Toleo hili linafuatia ukaguzi wa uthibitishaji wa AZD 1.23 kwa kupitia nyaraka kwa mtazamo wa wanaoanza: linafafanua mwongozo wa uthibitishaji unaoanza na AZD, linaongeza hati za kuthibitisha usanidi wa ndani, linathibitisha amri muhimu dhidi ya AZD CLI ya moja kwa moja, na kuondoa marejeo ya mwisho yaliyopitwa na wakati ya amri katika chanzo cha Kiingereza nje ya kumbukumbu ya mabadiliko.**

#### Yaliyoongezwa
- **🧪 Hati za kuthibitisha usanidi kwa wanaoanza** zenye `validate-setup.ps1` na `validate-setup.sh` ili wanafunzi waweze kuthibitisha zana zinazohitajika kabla ya kuanza Sura ya 1
- **✅ Hatua za awali za kuthibitisha usanidi** katika README kuu na README ya Sura ya 1 ili kubaini mahitaji ya lazima yanayokosekana kabla ya `azd up`

#### Yaliyobadilishwa
- **🔐 Mwongozo wa uthibitishaji kwa wanaoanza** sasa unachukulia kwa uthabiti `azd auth login` kuwa njia kuu ya mtiririko wa kazi wa AZD, huku `az login` ikitajwa kuwa ya hiari isipokuwa amri za Azure CLI zitumike moja kwa moja
- **📚 Mtiririko wa utangulizi wa Sura ya 1** sasa unawaelekeza wanafunzi kuthibitisha usanidi wao wa ndani kabla ya hatua za usakinishaji, uthibitishaji na upelekaji wa kwanza
- **🛠️ Ujumbe wa zana ya uthibitishaji** sasa unatofautisha wazi mahitaji ya lazima na maonyo ya hiari ya Azure CLI kwa njia ya wanaoanza inayotumia AZD pekee
- **📖 Nyaraka za usanidi, utatuzi wa matatizo na mifano** sasa zinatofautisha kati ya uthibitishaji unaohitajika wa AZD na kuingia kwa hiari kwenye Azure CLI pale ambapo awali vilielezwa bila muktadha

#### Imerekebishwa
- **📋 Marejeo yaliyosalia ya amri katika chanzo cha Kiingereza** yamesasishwa kwa miundo ya sasa ya AZD, ikijumuisha `azd config show` katika mwongozo wa marejeo ya haraka na `azd monitor --overview` pale ambapo ilikusudiwa kuwa mwongozo wa muhtasari wa Azure Portal
- **🧭 Madai kwa wanaoanza katika Sura ya 1** yamepunguzwa makali ili kuepuka kuahidi kupita kiasi kuwa hakutakuwa na hitilafu au tabia ya kurejesha mabadiliko katika violezo na rasilimali zote za Azure
- **🔎 Uthibitishaji wa CLI ya moja kwa moja** umethibitisha usaidizi wa sasa kwa `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, na `azd down --force --purge`

#### Faili Zilizosasishwa
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `examples/container-app/README.md`
- `examples/database-app/README.md`
- `resources/cheat-sheet.md`
- `validate-setup.ps1`
- `validate-setup.sh`

---

### [v3.19.0] - 2026-03-26

#### Uthibitishaji wa AZD 1.23.12, Upanuzi wa Mazingira ya Warsha na Usasishaji wa Modeli za AI
**Toleo hili linafanya ukaguzi wa uthibitishaji wa nyaraka kulingana na `azd` `1.23.12`, linasasisha mifano ya amri za AZD iliyopitwa na wakati, linafanya upya mwongozo wa modeli za AI ili ulingane na mipangilio chaguomsingi ya sasa, na kupanua maagizo ya warsha zaidi ya GitHub Codespaces ili pia kusaidia dev containers na nakala za ndani.**

#### Yaliyoongezwa
- **✅ Dokezo za uthibitishaji katika sura kuu na nyaraka za warsha** ili kuweka wazi kwa wanafunzi msingi wa AZD uliojaribiwa wanapotumia matoleo mapya au ya zamani ya CLI
- **⏱️ Mwongozo wa muda wa kuisha kwa upelekaji** kwa upelekaji wa programu za AI unaochukua muda mrefu kwa kutumia `azd deploy --timeout 1800`
- **🔎 Hatua za kukagua viendelezi** kwa kutumia `azd extension show azure.ai.agents` katika nyaraka za mtiririko wa kazi wa AI
- **🌐 Mwongozo mpana zaidi kuhusu mazingira ya warsha** unaohusu GitHub Codespaces, dev containers na nakala za ndani kwa kutumia MkDocs

#### Yaliyobadilishwa
- **📚 README za utangulizi wa sura** sasa zinabainisha kwa uthabiti kuwa uthibitishaji ulifanywa kwa kutumia `azd 1.23.12` katika sehemu za msingi, usanidi, miundombinu, mawakala wengi, maandalizi ya kabla ya upelekaji, utatuzi wa matatizo na uzalishaji
- **🛠️ Marejeo ya amri za AZD** yamesasishwa kwa miundo ya sasa katika nyaraka zote:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` au `azd env get-value(s)` kulingana na muktadha
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` pale ambapo muhtasari wa Application Insights ulikusudiwa
- **🧪 Mifano ya onyesho la awali la Provision** imerahisishwa ili kutumia miundo inayotumika sasa kama vile `azd provision --preview` na `azd provision --preview -e production`
- **🧭 Mtiririko wa warsha** umesasishwa ili wanafunzi waweze kukamilisha mazoezi katika Codespaces, dev container au nakala ya ndani badala ya kudhani kuwa ni Codespaces pekee inayotumika
- **🔐 Mwongozo wa uthibitishaji** sasa unapendelea kutumia `azd auth login` kwa mtiririko wa kazi wa AZD, huku `az login` ikiwekwa kuwa ya hiari wakati amri za Azure CLI zinapotumika moja kwa moja

#### Imerekebishwa
- **🪟 Amri za usakinishaji wa Windows** zimesanifishwa kulingana na herufi kubwa na ndogo za kifurushi cha sasa `winget` katika mwongozo wa usakinishaji
- **🐧 Mwongozo wa usakinishaji wa Linux** umerekebishwa ili kuepuka maagizo yasiyotumika yanayotegemea usambazaji kuhusu `azd` kidhibiti vifurushi, na badala yake kuelekeza kwenye vipengee vya matoleo panapofaa
- **📦 Mifano ya modeli za AI** imesasishwa kutoka mipangilio ya zamani kama `gpt-35-turbo` na `text-embedding-ada-002` hadi mifano ya sasa kama `gpt-4.1-mini`, `gpt-4.1`, na `text-embedding-3-large`
- **📋 Vijisehemu vya uwekaji na uchunguzi** vimesahihishwa ili kutumia mazingira ya sasa na amri za hali katika kumbukumbu, hati na hatua za utatuzi
- **⚙Mwongozo wa GitHub Actions** umesasishwa kutoka `Azure/setup-azd@v1.0.0` hadi `Azure/setup-azd@v2`
- **🤖 MCP/Mwongozo wa idhini ya Copilot** umesasishwa kutoka `azd mcp consent` hadi `azd copilot consent list`

#### Yaliyoboreshwa
- **🧠 Mwongozo wa sura ya AI** sasa unaeleza vyema zaidi tabia `azd ai` inayoathiriwa na hali ya onyesho la kukagua, kuingia kulingana na mpangaji, matumizi ya sasa ya viendelezi na mapendekezo yaliyosasishwa ya uwekaji wa modeli
- **🧪 Maelekezo ya warsha** sasa yanatumia mifano halisi zaidi ya matoleo na lugha iliyo wazi zaidi ya usanidi wa mazingira kwa maabara za vitendo
- **📈 Nyaraka za uzalishaji na utatuzi** sasa zinaendana vyema zaidi na mifano ya sasa ya ufuatiliaji, modeli mbadala na viwango vya gharama

#### Faili Zilizosasishwa
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-03-configuration/configuration.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-06-pre-deployment/preflight-checks.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `docs/chapter-07-troubleshooting/common-issues.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `workshop/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/1-Select-AI-Template.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`
- `workshop/docs/instructions/3-Deconstruct-AI-Template.md`
- `workshop/docs/instructions/5-Customize-AI-Template.md`

---

### [v3.18.0] - 2026-03-16

#### Amri za AZD AI CLI, Uthibitishaji wa Maudhui na Upanuzi wa Violezo
**Toleo hili linaongeza `azd ai`, `azd extension`, na `azd mcp` usaidizi wa amri katika sura zote zinazohusu AI, hurekebisha viungo vilivyovunjika na msimbo uliopitwa na wakati katika agents.md, husasisha karatasi ya marejeleo ya haraka, na kuboresha kabisa sehemu ya Violezo vya Mfano kwa maelezo yaliyothibitishwa na violezo vipya vya Azure AI AZD.**

#### Vilivyoongezwa
- **🤖 Ujumuishaji wa AZD AI CLI** katika faili 7 (hapo awali ulikuwa katika Sura ya 8 pekee):
  - `docs/chapter-01-foundation/azd-basics.md` — Sehemu mpya ya "Viendelezi na Amri za AI" inayotambulisha `azd extension`, `azd ai agent init`, na `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — Chaguo la 4: `azd ai agent init` pamoja na jedwali la ulinganisho (mbinu ya kiolezo dhidi ya manifest)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — Vifungu vidogo vya "Viendelezi vya AZD vya Foundry" na "Uwekaji wa Kipaumbele kwa Wakala"
  - `docs/chapter-05-multi-agent/README.md` — Anza Haraka sasa inaonyesha njia za uwekaji kwa kutumia kiolezo na manifest
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Sehemu ya Uwekaji sasa inajumuisha `azd ai agent init` chaguo
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — Kifungu kidogo cha "Amri za Kiendelezi cha AZD AI za Uchunguzi"
  - `resources/cheat-sheet.md` — Sehemu mpya ya "Amri za AI na Viendelezi" yenye `azd extension`, `azd ai agent init`, `azd mcp`, na `azd infra generate`
- **📦 Violezo vipya vya mifano ya AZD AI** katika `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — Gumzo la RAG la .NET lenye Blazor WebAssembly, Semantic Kernel na usaidizi wa gumzo la sauti
  - **azure-search-openai-demo-java** — Gumzo la RAG la Java linalotumia Langchain4J pamoja na ACA/chaguo za uwekaji za AKS
  - **contoso-creative-writer** — Programu ya uandishi bunifu ya mawakala wengi inayotumia Azure AI Agent Service, Bing Grounding na Prompty
  - **serverless-chat-langchainjs** — RAG isiyo na seva inayotumia Azure Functions + LangChain.js + Cosmos DB na usaidizi wa uundaji wa ndani wa Ollama
  - **chat-with-your-data-solution-accelerator** — Kiharakisha cha RAG cha biashara chenye tovuti ya usimamizi, ujumuishaji wa Teams na PostgreSQL/chaguo za Cosmos DB
  - **azure-ai-travel-agents** — Programu ya marejeleo ya uratibu wa MCP ya mawakala wengi yenye seva za .NET, Python, Java na TypeScript
  - **azd-ai-starter** — Kiolezo cha msingi cha miundombinu ya Azure AI cha Bicep
  - **🔗 Kiungo cha Awesome AZD AI Gallery** — Marejeleo ya [galari ya awesome-azd AI](https://azure.github.io/awesome-azd/?tags=ai) (violezo zaidi ya 80)

#### Vilivyorekebishwa
- **🔗 Urambazaji wa agents.md**: Viungo vya Iliyotangulia/na Inayofuata sasa vinafuata mpangilio wa masomo ya README ya Sura ya 2 (Muunganisho wa Microsoft Foundry → Mawakala → Uwekaji wa Modeli za AI)
- **🔗 Viungo vilivyovunjika katika agents.md**: `production-ai-practices.md` vimesahihishwa kuwa `../chapter-08-production/production-ai-practices.md` (matukio 3)
- **📦 Msimbo uliopitwa na wakati katika agents.md**: Umebadilishwa `opencensus` kwa `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 API isiyo sahihi katika agents.md**: Imehamishwa `max_tokens` kutoka `create_agent()` hadi `create_run()` kama `max_completion_tokens`
- **🔢 Hesabu ya tokeni katika agents.md**: Makadirio yasiyo sahihi `len//4` yamebadilishwa na `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: Huduma zimesahihishwa kutoka "Cognitive Search + App Service" hadi "Azure AI Search + Azure Container Apps" (mwenyeji chaguomsingi alibadilishwa Oktoba 2024)
- **contoso-chat**: Maelezo yamesasishwa ili kurejelea Azure AI Foundry + Prompty, kulingana na jina halisi na mkusanyiko wa teknolojia wa repo

#### Imeondolewa
- **ai-document-processing**: Marejeleo ya kiolezo yasiyofanya kazi yameondolewa (repo haipatikani kwa umma kama kiolezo cha AZD)

#### Yaliyoboreshwa
- **📝 Mazoezi ya agents.md**: Zoezi la 1 sasa linaonyesha matokeo yanayotarajiwa na hatua ya `azd monitor` ; Zoezi la 2 linajumuisha msimbo kamili wa usajili; Zoezi la 3 linabadilisha mwongozo usio wazi kwa amri mahususi za `FunctionTool` ; Zoezi la 3 linabadilisha mwongozo usio wazi kwa amri mahususi za `prepdocs.py` amri
- **📚 Nyenzo za agents.md**: Viungo vya nyaraka vimesasishwa ili kuelekeza kwenye nyaraka na mwongozo wa kuanza haraka wa sasa wa Azure AI Agent Service
- **📋 Jedwali la Hatua Zifuatazo la agents.md**: Kiungo cha AI Workshop Lab kimeongezwa ili kukamilisha ushughulikiaji wa sura nzima

#### Faili Zilizosasishwa
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### Uboreshaji wa Urambazaji wa Kozi
**Toleo hili huboresha urambazaji wa sura katika README.md kwa kutumia muundo bora wa jedwali.**

#### Vilivyobadilishwa
- **Jedwali la Ramani ya Kozi**: Limeboreshwa kwa viungo vya moja kwa moja vya masomo, makadirio ya muda na ukadiriaji wa ugumu
- **Usafishaji wa Folda**: Folda za zamani zilizokuwa zinajirudia zimeondolewa (deployment/, getting-started/, pre-deployment/, troubleshooting/)
- **Uthibitishaji wa Viungo**: Viungo vyote vya ndani zaidi ya 21 katika jedwali la Ramani ya Kozi vimethibitishwa

### [v3.16.0] - 2026-02-05

#### Masasisho ya Majina ya Bidhaa
**Toleo hili linasasisha marejeleo ya bidhaa ili yatumie chapa ya sasa ya Microsoft.**

#### Vilivyobadilishwa
- **Microsoft Foundry → Microsoft Foundry**: Marejeleo yote yamesasishwa katika faili zisizo za tafsiri
- **Azure AI Agent Service → Foundry Agents**: Jina la huduma limesasishwa ili kuakisi chapa ya sasa

#### Faili Zilizosasishwa
- `README.md` - Ukurasa mkuu wa kozi
- `changelog.md` - Historia ya matoleo
- `course-outline.md` - Muundo wa kozi
- `docs/chapter-02-ai-development/agents.md` - Mwongozo wa mawakala wa AI
- `examples/README.md` - Nyaraka za mifano
- `workshop/README.md` - Ukurasa wa mwanzo wa warsha
- `workshop/docs/index.md` - Fahirisi ya warsha
- `workshop/docs/instructions/*.md` - Faili zote za maelekezo ya warsha

---

### [v3.15.0] - 2026-02-05

#### Upangaji Upya Mkuu wa Repo: Majina ya Folda kwa Sura
**Toleo hili linapangilia upya nyaraka katika folda mahususi za sura ili kurahisisha urambazaji.**

#### Kubadilishwa kwa Majina ya Folda
Folda za zamani zimebadilishwa na folda zenye nambari za sura:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Imeongezwa mpya: `docs/chapter-05-multi-agent/`

#### Uhamishaji wa Faili
| Faili | Kutoka | Kwenda |
|------|------|---|
| azd-basics.md | getting-started/ | chapter-01-foundation/ |
| installation.md | getting-started/ | chapter-01-foundation/ |
| first-project.md | getting-started/ | chapter-01-foundation/ |
| configuration.md | getting-started/ | chapter-03-configuration/ |
| authsecurity.md | getting-started/ | chapter-03-configuration/ |
| microsoft-foundry-integration.md | microsoft-foundry/ | chapter-02-ai-development/ |
| agents.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-model-deployment.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-workshop-lab.md | microsoft-foundry/ | chapter-02-ai-development/ |
| production-ai-practices.md | microsoft-foundry/ | chapter-08-production/ |
| deployment-guide.md | deployment/ | chapter-04-infrastructure/ |
| provisioning.md | deployment/ | chapter-04-infrastructure/ |
| Faili zote za uwekaji kabla ya uzalishaji | pre-deployment/ | chapter-06-pre-deployment/ |
| Faili zote za utatuzi | troubleshooting/ | chapter-07-troubleshooting/ |

#### Vilivyoongezwa
- **📚 Faili za README za sura**: README.md imeundwa katika kila folda ya sura ikiwa na:
  - Malengo ya kujifunza na muda
  - Jedwali la masomo lenye maelezo
  - Amri za kuanza haraka
  - Urambazaji kwenda sura nyingine

#### Vilivyobadilishwa
- **🔗 Viungo vyote vya ndani vimesasishwa**: Zaidi ya njia 78 zimesasishwa katika faili zote za nyaraka
- **🗺️ README.md kuu**: Ramani ya Kozi imesasishwa kwa muundo mpya wa sura
- **📝 mifano/README.md**: Marejeleo mtambuka yamesasishwa ili kuelekeza kwenye folda za sura

#### Vilivyoondolewa
- Muundo wa zamani wa folda (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### Upangaji Upya wa Repo: Urambazaji wa Sura
**Toleo hili liliongeza faili za README za urambazaji wa sura (limepitwa na toleo la v3.15.0).**

---

### [v3.13.0] - 2026-02-05

#### Mwongozo Mpya wa Mawakala wa AI
**Toleo hili linaongeza mwongozo wa kina wa kupeleka mawakala wa AI kwa kutumia Azure Developer CLI.**

#### Vilivyoongezwa
- **🤖 nyaraka/microsoft-foundry/agents.md**: Mwongozo kamili unaohusu:
  - Mawakala wa AI ni nini na wanatofautianaje na roboti za mazungumzo
  - Violezo vitatu vya mawakala vya kuanza haraka (Foundry Agents, Prompty, RAG)
  - Miundo ya usanifu wa mawakala (wakala mmoja, RAG, mawakala wengi)
  - Usanidi na ubinafsishaji wa zana
  - Ufuatiliaji na ufuatiliaji wa vipimo
  - Mazingatio ya gharama na uboreshaji
  - Matukio ya kawaida ya utatuzi
  - Mazoezi matatu ya vitendo yenye vigezo vya mafanikio

#### Muundo wa Maudhui
- **Utangulizi**: Dhana za mawakala kwa wanaoanza
- **Anza Haraka**: Peleka mawakala kwa kutumia `azd init --template get-started-with-ai-agents`
- **Miundo ya Usanifu**: Michoro inayoonyesha miundo ya mawakala
- **Usanidi**: Usanidi wa zana na vigeu vya mazingira
- **Ufuatiliaji**: Ujumuishaji wa Application Insights
- **Mazoezi**: Mafunzo ya vitendo ya hatua kwa hatua (Dakika 20–45 kila moja)

---

### [v3.12.0] - 2026-02-05

#### Sasisho la Mazingira la DevContainer
**Toleo hili linasasisha usanidi wa kontena la uendelezaji kwa zana za kisasa na mipangilio chaguomsingi bora kwa uzoefu wa kujifunza AZD.**

#### Vilivyobadilishwa
- **🐳 Picha ya Msingi**: Imesasishwa kutoka `python:3.12-bullseye` hadi `python:3.12-bookworm` (toleo thabiti la hivi karibuni la Debian)
- **📛 Jina la Kontena**: Limebadilishwa kutoka "Python 3" hadi "AZD for Beginners" ili liwe wazi zaidi

#### Vilivyoongezwa
- **🔧 Vipengele Vipya vya Dev Container**:
  - `azure-cli` ikiwa na usaidizi wa Bicep uliowezeshwa
  - `node:20` (toleo la LTS kwa violezo vya AZD)
  - `github-cli` kwa usimamizi wa violezo
  - `docker-in-docker` kwa uwekaji wa programu za kontena

- **🔌 Usambazaji wa Milango**: Milango iliyosanidiwa awali kwa maendeleo ya kawaida:
  - 8000 (Onyesho la kukagua la MkDocs)
  - 3000 (Programu za wavuti)
  - 5000 (Python Flask)
  - 8080 (API)

- **🧩 Viendelezi Vipya vya VS Code**:
  - `ms-python.vscode-pylance` - Utabiri mahiri ulioboreshwa wa Python
  - `ms-azuretools.vscode-azurefunctions` - Usaidizi wa Azure Functions
  - `ms-azuretools.vscode-docker` - Usaidizi wa Docker
  - `ms-azuretools.vscode-bicep` - Usaidizi wa lugha ya Bicep
  - `ms-azure-devtools.azure-resource-groups` - Usimamizi wa rasilimali za Azure
  - `yzhang.markdown-all-in-one` - Uhariri wa Markdown
  - `DavidAnson.vscode-markdownlint` - Ukaguzi wa Markdown
  - `bierner.markdown-mermaid` - Usaidizi wa michoro ya Mermaid
  - `redhat.vscode-yaml` - Usaidizi wa YAML (kwa azure.yaml)
  - `eamodio.gitlens` - Taswira ya Git
  - `mhutchie.git-graph` - Historia ya Git

- **⚙Mipangilio ya VS Code**: Mipangilio chaguomsingi ya mkalimani wa Python, uumbizaji wakati wa kuhifadhi, na kuondoa nafasi nyeupe imeongezwa

- **📦 requirements-dev.txt imesasishwa**:
  - Programu-jalizi ya minify ya MkDocs imeongezwa
  - pre-commit kwa ubora wa msimbo imeongezwa
  - Vifurushi vya Azure SDK vimeongezwa (azure-identity, azure-mgmt-resource)

#### Imerekebishwa
- **Amri ya Baada ya Uundaji**: Sasa huthibitisha usakinishaji wa AZD na Azure CLI wakati kontena linapoanza

---

### [v3.11.0] - 2026-02-05

#### Marekebisho Makubwa ya README Yanayowafaa Wanaoanza
**Toleo hili huboresha kwa kiasi kikubwa README.md ili iwe rahisi kueleweka kwa wanaoanza na huongeza nyenzo muhimu kwa wasanidi wa AI.**

#### Imeongezwa
- **🆚 Ulinganisho wa Azure CLI na AZD**: Maelezo wazi kuhusu wakati wa kutumia kila zana pamoja na mifano ya vitendo
- **🌟 Viungo Bora vya AZD**: Viungo vya moja kwa moja vya ghala la violezo vya jumuiya na nyenzo za kuchangia:
  - [Ghala la Viungo Bora vya AZD](https://azure.github.io/awesome-azd/) - Violezo zaidi ya 200 vilivyo tayari kutumwa
  - [Wasilisha Kiolezo](https://github.com/Azure/awesome-azd/issues) - Mchango wa jumuiya
- **🎯 Mwongozo wa Kuanza Haraka**: Sehemu ya hatua 3 za kuanza imerahisishwa (Sakinisha → Ingia → Tuma)
- **📊 Jedwali la Urambazaji Kulingana na Uzoefu**: Mwongozo wazi wa mahali pa kuanzia kulingana na uzoefu wa msanidi

#### Imebadilishwa
- **Muundo wa README**: Imepangwa upya ili kuwasilisha maelezo hatua kwa hatua - taarifa muhimu kwanza
- **Sehemu ya Utangulizi**: Imeandikwa upya ili kueleza "Uchawi wa `azd up`" kwa wanaoanza kabisa
- **Maudhui Yanayojirudia Yameondolewa**: Sehemu inayojirudia ya utatuzi wa matatizo imeondolewa
- **Amri za Utatuzi wa Matatizo**: Imerekebishwa `azd logs` marejeleo ili kutumia halali `azd monitor --logs`

#### Imerekebishwa
- **🔐 Amri za Uthibitishaji**: Imeongezwa `azd auth login` na `azd auth logout` kwenye cheat-sheet.md
- **Marejeleo ya Amri Batili**: Zilizosalia zimeondolewa `azd logs` kutoka sehemu ya utatuzi wa matatizo ya README

#### Maelezo
- **Wigo**: Mabadiliko yametumika kwenye README.md kuu na nyenzo/cheat-sheet.md
- **Hadhira Lengwa**: Maboresho yamelenga hasa wasanidi ambao ni wapya katika AZD

---

### [v3.10.0] - 2026-02-05

#### Sasisho la Usahihi wa Amri za Azure Developer CLI
**Toleo hili husahihisha amri za AZD ambazo hazipo kwenye nyaraka zote, na kuhakikisha mifano yote ya msimbo inatumia sintaksia halali ya Azure Developer CLI.**

#### Imerekebishwa
- **🔧 Amri za AZD Zisizokuwepo Zimeondolewa**: Ukaguzi wa kina na urekebishaji wa amri batili:
  - `azd logs` (haipo) → imebadilishwa na `azd monitor --logs` au mbadala za Azure CLI
  - `azd service` subamri (hazipo) → zimebadilishwa na `azd show` na Azure CLI
  - `azd infra import/export/validate` (hazipo) → zimeondolewa au kubadilishwa na mbadala halali
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` bendera (hazipo) → zimeondolewa
  - `azd provision --what-if/--rollback` bendera (hazipo) → zimesasishwa ili kutumia `--preview`
  - `azd config validate` (haipo) → imebadilishwa na `azd config list`
  - `azd info`, `azd history`, `azd metrics` (hazipo) → zimeondolewa

- **📚 Faili Zilizosasishwa kwa Marekebisho ya Amri**:
  - `resources/cheat-sheet.md`: Marekebisho makubwa ya marejeleo ya amri
  - `docs/deployment/deployment-guide.md`: Mikakati ya kurejesha na kutuma imerekebishwa
  - `docs/troubleshooting/debugging.md`: Sehemu za uchanganuzi wa kumbukumbu zimesahihishwa
  - `docs/troubleshooting/common-issues.md`: Amri za utatuzi wa matatizo zimesasishwa
  - `docs/troubleshooting/ai-troubleshooting.md`: Sehemu ya utatuzi wa AZD imerekebishwa
  - `docs/getting-started/azd-basics.md`: Amri za ufuatiliaji zimesahihishwa
  - `docs/getting-started/first-project.md`: Mifano ya ufuatiliaji na utatuzi imesasishwa
  - `docs/getting-started/installation.md`: Mifano ya usaidizi na toleo imerekebishwa
  - `docs/pre-deployment/application-insights.md`: Amri za kutazama kumbukumbu zimesahihishwa
  - `docs/pre-deployment/coordination-patterns.md`: Amri za utatuzi wa wakala zimerekebishwa

- **📝 Marejeleo ya Toleo Yamesasishwa**: 
  - `docs/getting-started/installation.md`: Thamani ya `1.5.0` toleo iliyowekwa moja kwa moja imebadilishwa kuwa ya jumla `1.x.x` pamoja na kiungo cha matoleo

#### Imebadilishwa
- **Mikakati ya Kurejesha**: Nyaraka zimesasishwa ili kutumia urejeshaji unaotegemea Git (AZD haina uwezo wa kurejesha uliojengewa ndani)
- **Kutazama Kumbukumbu**: Marejeleo ya `azd logs` yamebadilishwa na `azd monitor --logs`, `azd monitor --live`, na amri za Azure CLI
- **Sehemu ya Utendaji**: Bendera za kutuma sambamba ambazo hazipo zimeondolewa/bendera za utumaji wa nyongeza, na mbadala halali zimetolewa

#### Maelezo ya Kiufundi
- **Amri Halali za AZD**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Bendera Halali za azd monitor**: `--live`, `--logs`, `--overview`
- **Vipengele Vilivyoondolewa**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Maelezo
- **Uthibitishaji**: Amri zimethibitishwa dhidi ya Azure Developer CLI v1.23.x

---

### [v3.9.0] - 2026-02-05

#### Sasisho la Kukamilisha Warsha na Ubora wa Nyaraka
**Toleo hili linakamilisha moduli za warsha shirikishi, hurekebisha viungo vyote vya nyaraka vilivyovunjika, na huboresha ubora wa jumla wa maudhui kwa wasanidi wa AI wanaotumia Microsoft AZD.**

#### Imeongezwa
- **📝 CONTRIBUTING.md**: Hati mpya ya miongozo ya kuchangia yenye:
  - Maelekezo wazi ya kuripoti matatizo na kupendekeza mabadiliko
  - Viwango vya nyaraka kwa maudhui mapya
  - Miongozo ya mifano ya msimbo na kanuni za ujumbe wa commit
  - Taarifa kuhusu ushirikishwaji wa jumuiya

#### Imekamilishwa
- **🎯 Moduli ya 7 ya Warsha (Hitimisho)**: Moduli ya hitimisho imekamilishwa kikamilifu, ikiwa na:
  - Muhtasari wa kina wa mafanikio ya warsha
  - Sehemu ya dhana kuu zilizofahamika kuhusu AZD, violezo na Microsoft Foundry
  - Mapendekezo ya kuendeleza safari ya kujifunza
  - Mazoezi ya changamoto ya warsha yenye ukadiriaji wa ugumu
  - Viungo vya maoni na usaidizi wa jumuiya

- **📚 Moduli ya 3 ya Warsha (Kuchanganua)**: Malengo ya kujifunza yamesasishwa, yakiwa na:
  - Mwongozo wa kuwezesha GitHub Copilot kwa seva za MCP
  - Uelewa wa muundo wa folda za violezo vya AZD
  - Miundombinu kama msimbo (Bicep) miundo ya upangaji
  - Maelekezo ya maabara ya vitendo

- **🔧 Moduli ya 6 ya Warsha (Kuvunja Miundombinu)**: Imekamilishwa kwa:
  - Malengo ya kusafisha rasilimali na kudhibiti gharama
  - `azd down` matumizi kwa ajili ya kuondoa miundombinu kwa usalama
  - Mwongozo wa kurejesha huduma za utambuzi zilizofutwa kwa muda
  - Mapendekezo ya ziada ya uchunguzi wa GitHub Copilot na Azure Portal

#### Imerekebishwa
- **🔗 Marekebisho ya Viungo Vilivyovunjika**: Viungo zaidi ya 15 vya ndani vya nyaraka vilivyovunjika vimetatuliwa:
  - `docs/ai-foundry/ai-model-deployment.md`: Njia za microsoft-foundry-integration.md zimerekebishwa
  - `docs/troubleshooting/ai-troubleshooting.md`: Njia za ai-model-deployment.md na production-ai-practices.md zimesahihishwa
  - `docs/getting-started/first-project.md`: cicd-integration.md isiyokuwepo imebadilishwa na deployment-guide.md
  - `examples/retail-scenario.md`: Njia za FAQ na mwongozo wa utatuzi wa matatizo zimerekebishwa
  - `examples/container-app/microservices/README.md`: Njia za ukurasa wa mwanzo wa kozi na mwongozo wa utumaji zimesahihishwa
  - `resources/faq.md` na `resources/glossary.md`: Marejeleo ya sura ya AI yamesasishwa
  - `course-outline.md`: Marejeleo ya mwongozo wa mwalimu na maabara ya warsha ya AI yamerekebishwa

- **📅 Bango la Hali ya Warsha**: Limesasishwa kutoka "Inajengwa" hadi hali ya warsha inayoendelea, pamoja na tarehe ya Februari 2026

- **🔗 Urambazaji wa Warsha**: Viungo vya urambazaji vilivyovunjika kwenye README.md ya warsha, vilivyoelekeza kwenye folda ya lab-1-azd-basics isiyokuwepo, vimerekebishwa

#### Imebadilishwa
- **Uwasilishaji wa Warsha**: Onyo la "inajengwa" limeondolewa; sasa warsha imekamilika na iko tayari kutumika
- **Ulinganifu wa Urambazaji**: Imehakikishwa kuwa moduli zote za warsha zina urambazaji sahihi kati ya moduli
- **Marejeleo ya Mkondo wa Kujifunza**: Marejeleo mtambuka ya sura yamesasishwa ili kutumia njia sahihi za microsoft-foundry

#### Imethibitishwa
- ✅ Faili zote za Markdown za Kiingereza zina viungo halali vya ndani
- ✅ Moduli za warsha 0-7 zimekamilika na zina malengo ya kujifunza
- ✅ Urambazaji kati ya sura na moduli unafanya kazi ipasavyo
- ✅ Maudhui yanafaa kwa wasanidi wa AI wanaotumia Microsoft AZD
- ✅ Lugha na muundo unaowafaa wanaoanza vimedumishwa kote
- ✅ CONTRIBUTING.md ina mwongozo wazi kwa wachangiaji wa jumuiya

#### Utekelezaji wa Kiufundi
- **Uthibitishaji wa Viungo**: Hati ya kiotomatiki ya PowerShell ilithibitisha viungo vyote vya ndani vya .md
- **Ukaguzi wa Maudhui**: Mapitio ya mikono ya ukamilifu wa warsha na ufaafu wake kwa wanaoanza
- **Mfumo wa Urambazaji**: Miundo thabiti ya urambazaji wa sura na moduli imetumika

#### Maelezo
- **Wigo**: Mabadiliko yametumika kwenye nyaraka za Kiingereza pekee
- **Tafsiri**: Folda za tafsiri hazijasasishwa katika toleo hili (tafsiri ya kiotomatiki itasawazishwa baadaye)
- **Muda wa Warsha**: Warsha kamili sasa inatoa saa 3-4 za mafunzo ya vitendo

---

### [v3.8.0] - 2025-11-19

#### Nyaraka za Kina: Ufuatiliaji, Usalama na Miundo ya Mawakala Wengi
**Toleo hili linaongeza masomo ya kina yenye kiwango cha A kuhusu ujumuishaji wa Application Insights, miundo ya uthibitishaji na uratibu wa mawakala wengi kwa utumaji wa uzalishaji.**

#### Imeongezwa
- **📊 Somo la Ujumuishaji wa Application Insights**: katika `docs/pre-deployment/application-insights.md`:
  - Utumaji unaolenga AZD wenye utoaji wa rasilimali kiotomatiki
  - Violezo kamili vya Bicep vya Application Insights + Log Analytics
  - Programu za Python zinazofanya kazi zenye telemetry maalum (Zaidi ya mistari 1,200)
  - AI/Miundo ya ufuatiliaji wa LLM (Tokeni za Microsoft Foundry Models/ufuatiliaji wa gharama)
  - Michoro 6 ya Mermaid (usanifu, ufuatiliaji uliosambazwa, mtiririko wa telemetry)
  - Mazoezi 3 ya vitendo (arifa, dashibodi, ufuatiliaji wa AI)
  - Mifano ya hoja za Kusto na mikakati ya kuboresha gharama
  - Utiririshaji wa vipimo vya moja kwa moja na utatuzi wa hitilafu kwa wakati halisi
  - Muda wa kujifunza wa dakika 40-50 wenye miundo iliyo tayari kwa uzalishaji

- **🔐 Somo la Miundo ya Uthibitishaji na Usalama**: katika `docs/getting-started/authsecurity.md`:
  - Miundo 3 ya uthibitishaji (mifuatano ya muunganisho, Key Vault, utambulisho unaosimamiwa)
  - Violezo kamili vya miundombinu ya Bicep kwa utumaji salama
  - Msimbo wa programu ya Node.js wenye ujumuishaji wa Azure SDK
  - Mazoezi 3 kamili (kuwezesha utambulisho unaosimamiwa, utambulisho uliogawiwa mtumiaji, mzunguko wa Key Vault)
  - Mbinu bora za usalama na mipangilio ya RBAC
  - Mwongozo wa utatuzi wa matatizo na uchanganuzi wa gharama
  - Miundo ya uthibitishaji isiyotumia nenosiri iliyo tayari kwa uzalishaji

- **🤖 Somo la Miundo ya Uratibu wa Mawakala Wengi**: katika `docs/pre-deployment/coordination-patterns.md`:
  - Miundo 5 ya uratibu (mfuatano, sambamba, kihierarkia, inayoendeshwa na matukio, makubaliano)
  - Utekelezaji kamili wa huduma ya mratibu (Python/Flask, zaidi ya mistari 1,500)
  - Utekelezaji wa mawakala 3 maalum (Mtafiti, Mwandishi, Mhariri)
  - Ujumuishaji wa Service Bus kwa kupanga foleni za ujumbe
  - Usimamizi wa hali wa Cosmos DB kwa mifumo iliyosambazwa
  - Michoro 6 ya Mermaid inayoonyesha mwingiliano wa mawakala
  - Mazoezi 3 ya kina (ushughulikiaji wa muda kuisha, mantiki ya kujaribu tena, kizuia mzunguko)
  - Uchanganuzi wa gharama ($240-565/mwezi) pamoja na mikakati ya uboreshaji
  - Ujumuishaji wa Application Insights kwa ufuatiliaji

#### Imeboreshwa
- **Sura ya Kabla ya Utumaji**: Sasa inajumuisha miundo ya kina ya ufuatiliaji na uratibu
- **Sura ya Kuanza**: Imeimarishwa kwa miundo ya kitaalamu ya uthibitishaji
- **Utayari wa Uzalishaji**: Ufikiaji kamili kuanzia usalama hadi uangalizi
- **Muhtasari wa Kozi**: Imesasishwa ili kurejelea masomo mapya katika Sura za 3 na 6

#### Imebadilishwa
- **Mfuatano wa Kujifunza**: Ujumuishaji bora zaidi wa usalama na ufuatiliaji katika kozi nzima
- **Ubora wa Nyaraka**: Viwango thabiti vya kiwango cha A (95-97%) katika masomo mapya
- **Miundo ya Uzalishaji**: Ufikiaji kamili wa mwanzo hadi mwisho kwa utumaji wa biashara

#### Imeboreshwa
- **Uzoefu wa Msanidi**: Njia iliyo wazi kutoka uendelezaji hadi ufuatiliaji wa uzalishaji
- **Viwango vya Usalama**: Miundo ya kitaalamu ya uthibitishaji na usimamizi wa siri
- **Uangalizi**: Ujumuishaji kamili wa Application Insights na AZD
- **Mizigo ya Kazi ya AI**: Ufuatiliaji maalum wa Microsoft Foundry Models na mifumo ya mawakala wengi

#### Imethibitishwa
- ✅ Masomo yote yana msimbo kamili unaofanya kazi (si vipande vya msimbo)
- ✅ Michoro ya Mermaid kwa ajili ya kujifunza kwa kuona (19 kwa jumla katika masomo 3)
- ✅ Mazoezi ya vitendo yenye hatua za uthibitishaji (9 kwa jumla)
- ✅ Violezo vya Bicep vilivyo tayari kwa uzalishaji vinavyoweza kutumwa kupitia `azd up`
- ✅ Uchanganuzi wa gharama na mikakati ya uboreshaji
- ✅ Miongozo ya utatuzi wa matatizo na mbinu bora
- ✅ Vipimo vya uelewa vyenye amri za uthibitishaji

#### Matokeo ya Upimaji wa Nyaraka
- **docs/pre-deployment/application-insights.md**: - Mwongozo wa kina wa ufuatiliaji
- **docs/getting-started/authsecurity.md**: - Miundo ya kitaalamu ya usalama
- **docs/pre-deployment/coordination-patterns.md**: - Miundo ya kina ya usanifu wa mawakala wengi
- **Maudhui Mapya kwa Jumla**: - Viwango thabiti vya ubora wa juu

#### Utekelezaji wa Kiufundi
- **Application Insights**: Log Analytics + telemetry maalum + ufuatiliaji uliosambazwa
- **Uthibitishaji**: Managed Identity + Key Vault + mifumo ya RBAC
- **Mawakala Wengi**: Service Bus + Cosmos DB + Container Apps + uratibu
- **Ufuatiliaji**: Vipimo vya moja kwa moja + hoja za Kusto + arifa + dashibodi
- **Usimamizi wa Gharama**: Mikakati ya sampuli, sera za kuhifadhi, vidhibiti vya bajeti

### [v3.7.0] - 2025-11-19

#### Maboresho ya Ubora wa Hati na Mfano Mpya wa Miundo ya Microsoft Foundry
**Toleo hili huboresha ubora wa hati katika hazina nzima na kuongeza mfano kamili wa uwekaji wa Microsoft Foundry Models wenye kiolesura cha mazungumzo cha gpt-4.1.**

#### Imeongezwa
- **🤖 Mfano wa Mazungumzo wa Microsoft Foundry Models**: Uwekaji kamili wa gpt-4.1 wenye utekelezaji unaofanya kazi katika `examples/azure-openai-chat/`:
  - Miundombinu kamili ya Microsoft Foundry Models (Uwekaji wa modeli ya gpt-4.1)
  - Kiolesura cha mazungumzo cha mstari wa amri cha Python chenye historia ya mazungumzo
  - Muunganisho wa Key Vault kwa uhifadhi salama wa funguo za API
  - Ufuatiliaji wa matumizi ya tokeni na makadirio ya gharama
  - Udhibiti wa kiwango cha maombi na ushughulikiaji wa hitilafu
  - README ya kina yenye mwongozo wa uwekaji wa dakika 35–45
  - Faili 11 zilizo tayari kwa uzalishaji (Violezo vya Bicep, programu ya Python, usanidi)
- **📚 Mazoezi ya Hati**: Mazoezi ya vitendo yameongezwa kwenye mwongozo wa usanidi:
  - Zoezi la 1: Usanidi wa mazingira mengi (Dakika 15)
  - Zoezi la 2: Mazoezi ya usimamizi wa siri (Dakika 10)
  - Vigezo wazi vya mafanikio na hatua za uthibitishaji
- **✅ Uthibitishaji wa Uwekaji**: Sehemu ya uthibitishaji imeongezwa kwenye mwongozo wa uwekaji:
  - Taratibu za ukaguzi wa hali
  - Orodha hakiki ya vigezo vya mafanikio
  - Matokeo yanayotarajiwa kwa amri zote za uwekaji
  - Mwongozo wa haraka wa utatuzi wa matatizo

#### Yameboreshwa
- **mifano/README.md**: Imesasishwa kufikia ubora wa daraja A (93%):
  - azure-openai-chat imeongezwa kwenye sehemu zote husika
  - Idadi ya mifano ya ndani imesasishwa kutoka 3 hadi 4
  - Imeongezwa kwenye jedwali la Mifano ya Programu za AI
  - Imejumuishwa kwenye Mwanzo wa Haraka kwa Watumiaji wa Kati
  - Imeongezwa kwenye sehemu ya Violezo vya Microsoft Foundry
  - Matrix ya Ulinganisho na sehemu za ugunduzi wa teknolojia zimesasishwa
- **Ubora wa Hati**: Imeboreshwa kutoka B+ (87%) → A- (92%) katika folda ya docs:
  - Matokeo yanayotarajiwa yameongezwa kwenye mifano muhimu ya amri
  - Hatua za uthibitishaji zimejumuishwa kwa mabadiliko ya usanidi
  - Mafunzo ya vitendo yameboreshwa kwa mazoezi ya kimatendo

#### Yamebadilishwa
- **Mfuatano wa Mafunzo**: Muunganisho bora wa mifano ya AI kwa wanafunzi wa kiwango cha kati
- **Muundo wa Hati**: Mazoezi yanayotekelezeka zaidi yenye matokeo wazi
- **Mchakato wa Uthibitishaji**: Vigezo wazi vya mafanikio vimeongezwa kwenye utiririshaji muhimu wa kazi

#### Yameboreshwa
- **Uzoefu wa Msanidi Programu**: Uwekaji wa Microsoft Foundry Models sasa huchukua dakika 35–45 (ikilinganishwa na dakika 60–90 kwa njia mbadala changamano)
- **Uwazi wa Gharama**: Makadirio ya gharama yaliyo wazi ($50-200/mwezi) kwa mfano wa Microsoft Foundry Models
- **Njia ya Mafunzo**: Watengenezaji wa AI wana sehemu wazi ya kuanzia kupitia azure-openai-chat
- **Viwango vya Hati**: Matokeo yanayotarajiwa na hatua za uthibitishaji zilizo thabiti

#### Yamethibitishwa
- ✅ Mfano wa Microsoft Foundry Models unafanya kazi kikamilifu kwa kutumia `azd up`
- ✅ Faili zote 11 za utekelezaji zina sintaksia sahihi
- ✅ Maelekezo ya README yanaendana na uzoefu halisi wa uwekaji
- ✅ Viungo vya hati vimesasishwa katika zaidi ya maeneo 8
- ✅ Orodha ya mifano inaonyesha kwa usahihi mifano 4 ya ndani
- ✅ Hakuna viungo vya nje vilivyorudiwa kwenye majedwali
- ✅ Marejeleo yote ya urambazaji ni sahihi

#### Utekelezaji wa Kiufundi
- **Muundo wa Microsoft Foundry Models**: Muundo wa gpt-4.1 + Key Vault + Container Apps
- **Usalama**: Tayari kwa Managed Identity, siri zimehifadhiwa kwenye Key Vault
- **Ufuatiliaji**: Muunganisho wa Application Insights
- **Usimamizi wa Gharama**: Ufuatiliaji wa tokeni na uboreshaji wa matumizi
- **Uwekaji**: Amri moja `azd up` kwa usanidi kamili

### [v3.6.0] - 2025-11-19

#### Sasisho Kubwa: Mifano ya Uwekaji wa Container App
**Toleo hili linatanguliza mifano ya kina na iliyo tayari kwa uzalishaji ya uwekaji wa programu za kontena kwa kutumia Azure Developer CLI (AZD), likiwa na hati kamili na muunganisho kwenye njia ya mafunzo.**

#### Imeongezwa
- **🚀 Mifano ya Container App**: Mifano mipya ya ndani katika `examples/container-app/`:
  - [Mwongozo Mkuu](examples/container-app/README.md): Muhtasari kamili wa uwekaji wa programu za kontena, mwanzo wa haraka, mifumo ya uzalishaji na ya kina
  - [API Rahisi ya Flask](../../examples/container-app/simple-flask-api): REST API inayofaa kwa wanaoanza, yenye kupunguza hadi sufuri, uchunguzi wa afya, ufuatiliaji na utatuzi wa matatizo
  - [Muundo wa Microservices](../../examples/container-app/microservices): Uwekaji wa huduma nyingi ulio tayari kwa uzalishaji (API Gateway, Product, Order, User, Notification), ujumbe usiosawazishwa, Service Bus, Cosmos DB, Azure SQL, ufuatiliaji uliosambazwa, blue-green/uwekaji wa canary
- **Mbinu Bora**: Usalama, ufuatiliaji, uboreshaji wa gharama na CI/Mwongozo wa CD kwa mizigo ya kazi ya programu za kontena
- **Sampuli za Msimbo**: Kamili `azure.yaml`, violezo vya Bicep na utekelezaji wa huduma kwa lugha nyingi (Python, Node.js, C#, Go)
- **Upimaji na Utatuzi wa Matatizo**: Matukio ya majaribio ya mwanzo hadi mwisho, amri za ufuatiliaji, mwongozo wa utatuzi wa matatizo

#### Yamebadilishwa
- **README.md**: Imesasishwa ili kuangazia na kuunganisha mifano mipya ya container app katika "Mifano ya Ndani - Programu za Kontena"
- **mifano/README.md**: Imesasishwa ili kuangazia mifano ya container app, kuongeza safu kwenye matrix ya ulinganisho na kusasisha marejeleo ya teknolojia/na muundo
- **Muhtasari wa Kozi na Mwongozo wa Masomo**: Imesasishwa ili kurejelea mifano mipya ya container app na mifumo ya uwekaji katika sura husika

#### Yamethibitishwa
- ✅ Mifano yote mipya inaweza kuwekwa kwa kutumia `azd up` na inafuata mbinu bora
- ✅ Viungo vya hati na urambazaji vimesasishwa
- ✅ Mifano inashughulikia hali kuanzia za wanaoanza hadi za kina, ikijumuisha microservices za uzalishaji

#### Maelezo
- **Wigo**: Hati na mifano ya Kiingereza pekee
- **Hatua Zinazofuata**: Kupanua kwa mifumo ya ziada ya kina ya kontena na uendeshaji otomatiki wa CI/CD katika matoleo yajayo

### [v3.5.0] - 2025-11-19

#### Kubadilisha Jina la Bidhaa: Microsoft Foundry
**Toleo hili linatekeleza mabadiliko ya kina ya jina la bidhaa kutoka "Microsoft Foundry" hadi "Microsoft Foundry" katika hati zote za Kiingereza, kuakisi jina jipya rasmi la Microsoft.**

#### Yamebadilishwa
- **🔄 Sasisho la Jina la Bidhaa**: Kubadilisha jina kikamilifu kutoka "Microsoft Foundry" hadi "Microsoft Foundry"
  - Marejeleo yote katika hati za Kiingereza yamesasishwa kwenye `docs/` folda
  - Folda imepewa jina jipya: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Faili imepewa jina jipya: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Jumla: marejeleo 23 ya maudhui yamesasishwa katika faili 7 za hati

- **📁 Mabadiliko ya Muundo wa Folda**:
  - `docs/ai-foundry/` imepewa jina jipya kuwa `docs/microsoft-foundry/`
  - Marejeleo yote ya ndani yamesasishwa ili kuakisi muundo mpya wa folda
  - Viungo vya urambazaji vimethibitishwa katika hati zote

- **📄 Majina Mapya ya Faili**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Viungo vyote vya ndani vimesasishwa kurejelea jina jipya la faili

#### Faili Zilizosasishwa
- **Hati za Sura** (faili 7):
  - `docs/microsoft-foundry/ai-model-deployment.md` - Sasisho 3 za viungo vya urambazaji
  - `docs/microsoft-foundry/ai-workshop-lab.md` - Marejeleo 4 ya jina la bidhaa yamesasishwa
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Tayari yalikuwa yanatumia Microsoft Foundry (kutoka kwa sasisho zilizotangulia)
  - `docs/microsoft-foundry/production-ai-practices.md` - Marejeleo 3 yamesasishwa (muhtasari, maoni ya jamii, hati)
  - `docs/getting-started/azd-basics.md` - Viungo 4 vya marejeleo mtambuka vimesasishwa
  - `docs/getting-started/first-project.md` - Viungo 2 vya urambazaji wa sura vimesasishwa
  - `docs/getting-started/installation.md` - Viungo 2 vya sura inayofuata vimesasishwa
  - `docs/troubleshooting/ai-troubleshooting.md` - Marejeleo 3 yamesasishwa (urambazaji, jamii ya Discord)
  - `docs/troubleshooting/common-issues.md` - Kiungo 1 cha urambazaji kimesasishwa
  - `docs/troubleshooting/debugging.md` - Kiungo 1 cha urambazaji kimesasishwa

- **Faili za Muundo wa Kozi** (faili 2):
  - `README.md` - Marejeleo 17 yamesasishwa (muhtasari wa kozi, majina ya sura, sehemu ya violezo, maarifa ya jamii)
  - `course-outline.md` - Marejeleo 14 yamesasishwa (muhtasari, malengo ya kujifunza, nyenzo za sura)

#### Yamethibitishwa
- ✅ Hakuna marejeleo yaliyosalia ya njia ya folda ya "ai-foundry" katika hati za Kiingereza
- ✅ Hakuna marejeleo yaliyosalia ya jina la bidhaa "Microsoft Foundry" katika hati za Kiingereza
- ✅ Viungo vyote vya urambazaji vinafanya kazi katika muundo mpya wa folda
- ✅ Kubadilisha majina ya faili na folda kumekamilika kwa mafanikio
- ✅ Marejeleo mtambuka kati ya sura yamethibitishwa

#### Maelezo
- **Wigo**: Mabadiliko yametumika kwa hati za Kiingereza katika `docs/` folda pekee
- **Tafsiri**: Folda za tafsiri (`translations/`) hazijasasishwa katika toleo hili
- **Warsha**: Nyenzo za warsha (`workshop/`) hazijasasishwa katika toleo hili
- **Mifano**: Huenda faili za mifano bado zikatumia majina ya zamani (jambo litakaloshughulikiwa katika sasisho lijalo)
- **Viungo vya Nje**: URL za nje na marejeleo ya hazina ya GitHub hayajabadilishwa

#### Mwongozo wa Uhamishaji kwa Wachangiaji
Ikiwa una matawi ya ndani au hati zinazorejelea muundo wa zamani:
1. Sasisha marejeleo ya folda: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Sasisha marejeleo ya faili: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Badilisha jina la bidhaa: "Microsoft Foundry" → "Microsoft Foundry"
4. Thibitisha kuwa viungo vyote vya ndani vya hati bado vinafanya kazi

---

### [v3.4.0] - 2025-10-24

#### Maboresho ya Muhtasari wa Miundombinu na Uthibitishaji
**Toleo hili linatanguliza usaidizi wa kina kwa kipengele kipya cha majaribio cha Azure Developer CLI na kuboresha uzoefu wa watumiaji wa warsha.**

#### Imeongezwa
- **🧪 Hati za Kipengele cha azd provision --preview**: Ufafanuzi wa kina wa uwezo mpya wa muhtasari wa miundombinu
  - Marejeleo ya amri na mifano ya matumizi kwenye karatasi ya vidokezo
  - Muunganisho wa kina kwenye mwongozo wa utoaji, wenye matukio ya matumizi na manufaa
  - Muunganisho wa ukaguzi wa kabla ya kuanza kwa uthibitishaji salama zaidi wa uwekaji
  - Sasisho za mwongozo wa kuanza kwa kutumia mbinu zinazotanguliza usalama wa uwekaji
- **🚧 Bango la Hali ya Warsha**: Bango la kitaalamu la HTML linaloonyesha hali ya utayarishaji wa warsha
  - Muundo wa rangi zinazopishana wenye viashiria vya ujenzi kwa mawasiliano wazi na watumiaji
  - Muhuri wa muda wa sasisho la mwisho kwa uwazi
  - Muundo unaojirekebisha kwa vifaa vyote vya mkononi

#### Yameboreshwa
- **Usalama wa Miundombinu**: Utendaji wa muhtasari umejumuishwa katika hati zote za uwekaji
- **Uthibitishaji wa Kabla ya Uwekaji**: Skripti za kiotomatiki sasa zinajumuisha majaribio ya muhtasari wa miundombinu
- **Mtiririko wa Kazi wa Msanidi Programu**: Mfuatano wa amri umesasishwa ili kujumuisha muhtasari kama mbinu bora
- **Uzoefu wa Warsha**: Watumiaji wamewekewa matarajio wazi kuhusu hali ya utayarishaji wa maudhui

#### Yamebadilishwa
- **Mbinu Bora za Uwekaji**: Mtiririko wa kazi unaotanguliza muhtasari sasa unapendekezwa
- **Mtiririko wa Hati**: Uthibitishaji wa miundombinu umehamishwa mapema katika mchakato wa kujifunza
- **Uwasilishaji wa Warsha**: Mawasiliano ya kitaalamu kuhusu hali yenye ratiba wazi ya utayarishaji

#### Yameboreshwa
- **Mbinu Inayotanguliza Usalama**: Mabadiliko ya miundombinu sasa yanaweza kuthibitishwa kabla ya uwekaji
- **Ushirikiano wa Timu**: Matokeo ya muhtasari yanaweza kushirikiwa ili yapitiwe na kuidhinishwa
- **Uelewa wa Gharama**: Uelewa bora wa gharama za rasilimali kabla ya kuzitoa
- **Kupunguza Hatari**: Kushindwa kwa uwekaji kumepunguzwa kupitia uthibitishaji wa mapema

#### Utekelezaji wa Kiufundi
- **Muunganisho wa Hati Nyingi**: Kipengele cha muhtasari kimefafanuliwa katika faili 4 muhimu
- **Miundo ya Amri**: Sintaksia na mifano thabiti katika hati nzima
- **Ujumuishaji wa Mbinu Bora**: Muhtasari umejumuishwa katika mitiririko na skripti za uthibitishaji
- **Viashiria vya Kuonekana**: Alama zilizo wazi za kipengele KIPYA ili kurahisisha ugunduzi

#### Miundombinu ya Warsha
- **Mawasiliano ya Hali**: Bango la kitaalamu la HTML lenye mtindo wa rangi zinazopishana
- **Uzoefu wa Mtumiaji**: Hali wazi ya utayarishaji huzuia mkanganyiko
- **Uwasilishaji wa Kitaalamu**: Hudumisha uaminifu wa hazina huku ikiweka matarajio wazi
- **Uwazi wa Ratiba**: Muhuri wa muda wa sasisho la mwisho la Oktoba 2025 kwa uwajibikaji

### [v3.3.0] - 2025-09-24

#### Nyenzo za Warsha Zilizoboreshwa na Uzoefu wa Kujifunza kwa Mwingiliano
**Toleo hili linatanguliza nyenzo kamili za warsha zenye miongozo shirikishi inayotumia kivinjari na njia za mafunzo zilizopangwa.**

#### Imeongezwa
- **🎥 Mwongozo Shirikishi wa Warsha**: Uzoefu wa warsha unaotumia kivinjari wenye uwezo wa kuhakiki MkDocs
- **📝 Maelekezo Yaliyopangwa ya Warsha**: Njia ya mafunzo yenye hatua 7, kuanzia ugunduzi hadi ubinafsishaji
  - 0-Introduction: Muhtasari na usanidi wa warsha
  - 1-Select-AI-Template: Mchakato wa kutafuta na kuchagua kiolezo
  - 2-Validate-AI-Template: Taratibu za uwekaji na uthibitishaji
  - 3-Deconstruct-AI-Template: Kuelewa muundo wa kiolezo
  - 4-Configure-AI-Template: Usanidi na ubinafsishaji
  - 5-Customize-AI-Template: Marekebisho na marudio ya kina
  - 6-Teardown-Infrastructure: Usafishaji na usimamizi wa rasilimali
  - 7-Wrap-up: Muhtasari na hatua zinazofuata
- **🛠Zana za Warsha**: Usanidi wa MkDocs wenye mandhari ya Material kwa uzoefu bora wa kujifunza
- **🎯 Njia ya Mafunzo ya Vitendo**: Mbinu ya hatua 3 (Ugunduzi → Uwekaji → Ubinafsishaji)
- **📱 Muunganisho wa GitHub Codespaces**: Usanidi rahisi wa mazingira ya uendelezaji

#### Yameboreshwa
- **Maabara ya Warsha ya AI**: Imepanuliwa kwa uzoefu wa mafunzo uliopangwa wa kina wa saa 2–3
- **Hati za Warsha**: Uwasilishaji wa kitaalamu wenye urambazaji na visaidizi vya kuona
- **Mfuatano wa Mafunzo**: Mwongozo wazi wa hatua kwa hatua kuanzia kuchagua kiolezo hadi uwekaji wa uzalishaji
- **Uzoefu wa Msanidi Programu**: Zana zilizounganishwa kwa mitiririko ya kazi ya uendelezaji iliyorahisishwa

#### Yameboreshwa
- **Ufikikaji**: Kiolesura kinachotumia kivinjari chenye utafutaji, uwezo wa kunakili na kubadilisha mandhari
- **Mafunzo ya Kujitegemea**: Muundo wa warsha unaobadilika kulingana na kasi tofauti za kujifunza
- **Matumizi ya Vitendo**: Matukio halisi ya uwekaji wa violezo vya AI
- **Muunganisho wa Jamii**: Muunganisho wa Discord kwa usaidizi na ushirikiano wa warsha

#### Vipengele vya Warsha
- **Utafutaji Uliojengewa Ndani**: Ugunduzi wa haraka wa maneno muhimu na masomo
- **Nakili Vitalu vya Msimbo**: Uwezo wa kunakili kwa kuelekeza kishale juu ya mifano yote ya msimbo
- **Badilisha Mandhari**: ya giza/usaidizi wa hali ya mwanga kwa mapendeleo mbalimbali
- **Vipengee vya Picha**: Picha za skrini na michoro kwa ajili ya kuelewa kwa urahisi zaidi
- **Muunganisho wa Usaidizi**: Ufikiaji wa moja kwa moja wa Discord kwa usaidizi wa jumuiya

### [v3.2.0] - 2025-09-17

#### Mabadiliko Makubwa ya Muundo wa Urambazaji na Mfumo wa Kujifunza kwa Sura
**Toleo hili linaanzisha muundo mpana wa kujifunza kwa sura pamoja na urambazaji ulioboreshwa katika hazina nzima.**

#### Vilivyoongezwa
- **📚 Mfumo wa Kujifunza kwa Sura**: Kozi nzima imepangwa upya kuwa sura 8 za kujifunza zinazoendelea hatua kwa hatua
  - Sura ya 1: Misingi na Mwanzo wa Haraka (⭐ - dakika 30-45)
  - Sura ya 2: Uendelezaji Unaoanza na AI (⭐⭐ - saa 1-2)
  - Sura ya 3: Usanidi na Uthibitishaji (⭐⭐ - dakika 45-60)
  - Sura ya 4: Miundombinu kama Msimbo na Usambazaji (⭐⭐⭐ - saa 1-1.5)
  - Sura ya 5: Suluhisho za AI za Mawakala Wengi (⭐⭐⭐⭐ - saa 2-3)
  - Sura ya 6: Uthibitishaji na Upangaji Kabla ya Usambazaji (⭐⭐ - saa 1)
  - Sura ya 7: Utatuzi wa Matatizo na Hitilafu (⭐⭐ - saa 1-1.5)
  - Sura ya 8: Miundo ya Uzalishaji na Biashara (⭐⭐⭐⭐ - saa 2-3)
- **📚 Mfumo Kamili wa Urambazaji**: Vichwa na vijachini vya urambazaji vinavyofanana katika nyaraka zote
- **🎯 Ufuatiliaji wa Maendeleo**: Orodha hakiki ya kukamilisha kozi na mfumo wa kuthibitisha ujifunzaji
- **🗺Mwongozo wa Njia ya Kujifunza**: Sehemu za kuanzia zilizo wazi kwa viwango na malengo mbalimbali ya uzoefu
- **🔗 Urambazaji wa Marejeo Mtambuka**: Sura zinazohusiana na mahitaji ya awali zimeunganishwa kwa uwazi

#### Vilivyoboreshwa
- **Muundo wa README**: Umegeuzwa kuwa jukwaa la kujifunzia lililopangwa kwa sura
- **Urambazaji wa Nyaraka**: Kila ukurasa sasa una muktadha wa sura na mwongozo wa hatua za maendeleo
- **Mpangilio wa Violezo**: Mifano na violezo vimepangwa kulingana na sura zinazofaa za kujifunza
- **Muunganisho wa Rasilimali**: Karatasi za marejeo ya haraka, Maswali Yanayoulizwa Mara kwa Mara na miongozo ya masomo zimeunganishwa na sura husika
- **Muunganisho wa Warsha**: Maabara za vitendo zimehusishwa na malengo ya kujifunza ya sura nyingi

#### Vilivyobadilishwa
- **Mfuatano wa Kujifunza**: Kutoka nyaraka za mfuatano mmoja hadi ujifunzaji unaonyumbulika wa sura
- **Mahali pa Usanidi**: Mwongozo wa usanidi umehamishwa kuwa Sura ya 3 ili kuboresha mtiririko wa kujifunza
- **Muunganisho wa Maudhui ya AI**: Muunganisho bora wa maudhui mahususi ya AI katika safari nzima ya kujifunza
- **Maudhui ya Uzalishaji**: Miundo ya kina imekusanywa katika Sura ya 8 kwa wanafunzi wa biashara

#### Vilivyoboreshwa
- **Uzoefu wa Mtumiaji**: Viashiria vya wazi vya urambazaji na maendeleo ya sura
- **Ufikivu**: Miundo thabiti ya urambazaji ili kurahisisha kupitia kozi
- **Uwasilishaji wa Kitaalamu**: Muundo wa kozi wa mtindo wa chuo kikuu unaofaa kwa mafunzo ya kitaaluma na ya kampuni
- **Ufanisi wa Kujifunza**: Muda mfupi zaidi wa kutafuta maudhui yanayofaa kutokana na mpangilio ulioboreshwa

#### Utekelezaji wa Kiufundi
- **Vichwa vya Urambazaji**: Urambazaji sanifu wa sura katika zaidi ya faili 40 za nyaraka
- **Urambazaji wa Kijachini**: Mwongozo thabiti wa maendeleo na viashiria vya kukamilisha sura
- **Uunganishaji wa Viungo**: Mfumo kamili wa viungo vya ndani unaounganisha dhana zinazohusiana
- **Ulinganishaji wa Sura**: Violezo na mifano vimehusishwa wazi na malengo ya kujifunza

#### Uboreshaji wa Mwongozo wa Masomo
- **📚 Malengo Kamili ya Kujifunza**: Mwongozo wa masomo umepangwa upya ili ulingane na mfumo wa sura 8
- **🎯 Tathmini kwa Msingi wa Sura**: Kila sura ina malengo mahususi ya kujifunza na mazoezi ya vitendo
- **📋 Ufuatiliaji wa Maendeleo**: Ratiba ya kujifunza ya kila wiki yenye matokeo yanayopimika na orodha hakiki za kukamilisha
- **❓ Maswali ya Tathmini**: Maswali ya kuthibitisha maarifa kwa kila sura yenye matokeo ya kitaalamu
- **🛠Mazoezi ya Vitendo**: Shughuli za vitendo zenye hali halisi za usambazaji na utatuzi wa matatizo
- **📊 Maendeleo ya Ujuzi**: Maendeleo yaliyo wazi kutoka dhana za msingi hadi miundo ya biashara, yakilenga maendeleo ya kikazi
- **🎓 Mfumo wa Uthibitishaji**: Matokeo ya maendeleo ya kitaaluma na mfumo wa kutambuliwa na jumuiya
- **⏱Usimamizi wa Ratiba**: Mpango wa kujifunza uliopangwa wa wiki 10 wenye uthibitishaji wa hatua muhimu

### [v3.1.0] - 2025-09-17

#### Suluhisho Zilizoboreshwa za AI za Mawakala Wengi
**Toleo hili linaboresha suluhisho la rejareja la mawakala wengi kwa majina bora ya mawakala na nyaraka zilizoboreshwa.**

#### Vilivyobadilishwa
- **Istilahi za Mawakala Wengi**: "Cora agent" imebadilishwa kuwa "Customer agent" katika suluhisho la rejareja la mawakala wengi ili kurahisisha uelewa
- **Muundo wa Mawakala**: Nyaraka zote, violezo vya ARM na mifano ya msimbo imesasishwa ili kutumia jina thabiti la "Customer agent"
- **Mifano ya Usanidi**: Miundo ya usanidi wa mawakala imefanywa ya kisasa kwa kutumia kanuni mpya za majina
- **Uthabiti wa Nyaraka**: Imehakikishwa kuwa marejeo yote yanatumia majina ya mawakala ya kitaalamu na yenye maelezo

#### Vilivyoboreshwa
- **Kifurushi cha Kiolezo cha ARM**: Kiolezo cha retail-multiagent-arm-template kimesasishwa na marejeo ya Customer agent
- **Michoro ya Muundo**: Michoro ya Mermaid imesasishwa kwa majina mapya ya mawakala
- **Mifano ya Msimbo**: Madarasa ya Python na mifano ya utekelezaji sasa vinatumia jina CustomerAgent
- **Vigezo vya Mazingira**: Hati zote za usambazaji zimesasishwa ili kutumia CUSTOMER_AGENT_NAME kanuni

#### Vilivyoboreshwa
- **Uzoefu wa Msanidi Programu**: Majukumu na wajibu wa mawakala vimefafanuliwa wazi zaidi katika nyaraka
- **Utayari wa Uzalishaji**: Ulinganifu bora na kanuni za majina za biashara
- **Nyenzo za Kujifunzia**: Majina ya mawakala yanayoeleweka kwa urahisi zaidi kwa madhumuni ya elimu
- **Urahisi wa Kutumia Violezo**: Uelewa rahisi wa kazi za mawakala na miundo ya usambazaji

#### Maelezo ya Kiufundi
- Michoro ya muundo ya Mermaid imesasishwa na marejeo ya CustomerAgent
- Majina ya madarasa ya CoraAgent yamebadilishwa kuwa CustomerAgent katika mifano ya Python
- Usanidi wa JSON wa kiolezo cha ARM umebadilishwa ili kutumia aina ya wakala ya "customer"
- Vigezo vya mazingira vimesasishwa kutoka CORA_AGENT_* hadi CUSTOMER_AGENT_* miundo
- Amri zote za usambazaji na usanidi wa kontena zimesasishwa

### [v3.0.0] - 2025-09-12

#### Mabadiliko Makubwa - Kuzingatia Wasanidi wa AI na Muunganisho wa Microsoft Foundry
**Toleo hili linabadilisha hazina kuwa nyenzo kamili ya kujifunzia inayolenga AI, yenye muunganisho wa Microsoft Foundry.**

#### Vilivyoongezwa
- **🤖 Njia ya Kujifunza Inayoanza na AI**: Muundo mzima umefanywa upya ili kutanguliza wasanidi na wahandisi wa AI
- **Mwongozo wa Muunganisho wa Microsoft Foundry**: Nyaraka kamili kuhusu kuunganisha AZD na huduma za Microsoft Foundry
- **Miundo ya Usambazaji wa Modeli za AI**: Mwongozo wa kina unaohusu kuchagua modeli, usanidi na mikakati ya usambazaji wa uzalishaji
- **Maabara ya Warsha ya AI**: Warsha ya vitendo ya saa 2-3 ya kubadilisha programu za AI ziwe suluhisho zinazoweza kusambazwa kwa AZD
- **Mbinu Bora za AI ya Uzalishaji**: Miundo iliyo tayari kwa biashara ya kupanua, kufuatilia na kulinda mizigo ya kazi ya AI
- **Mwongozo Mahususi wa Utatuzi wa Matatizo ya AI**: Mwongozo kamili wa kutatua matatizo ya Microsoft Foundry Models, Cognitive Services na usambazaji wa AI
- **Mkusanyiko wa Violezo vya AI**: Mkusanyiko uliochaguliwa wa violezo vya Microsoft Foundry vyenye ukadiriaji wa ugumu
- **Nyenzo za Warsha**: Muundo kamili wa warsha wenye maabara za vitendo na nyenzo za marejeo

#### Vilivyoboreshwa
- **Muundo wa README**: Unaolenga wasanidi wa AI, ukiwa na data ya asilimia 45 ya kuvutiwa na jumuiya kutoka Microsoft Foundry Discord
- **Njia za Kujifunza**: Safari maalumu ya wasanidi wa AI sambamba na njia za kawaida za wanafunzi na wahandisi wa DevOps
- **Mapendekezo ya Violezo**: Violezo bora vya AI vikiwemo azure-search-openai-demo, contoso-chat na openai-chat-app-quickstart
- **Muunganisho wa Jumuiya**: Usaidizi ulioboreshwa wa jumuiya ya Discord wenye vituo na majadiliano mahususi ya AI

#### Kuzingatia Usalama na Uzalishaji
- **Miundo ya Utambulisho Unaodhibitiwa**: Usanidi wa uthibitishaji na usalama mahususi wa AI
- **Uboreshaji wa Gharama**: Ufuatiliaji wa matumizi ya tokeni na udhibiti wa bajeti kwa mizigo ya kazi ya AI
- **Usambazaji wa Kanda Nyingi**: Mikakati ya kusambaza programu za AI duniani kote
- **Ufuatiliaji wa Utendaji**: Vipimo mahususi vya AI na muunganisho wa Application Insights

#### Ubora wa Nyaraka
- **Muundo wa Kozi wa Mfuatano**: Mfuatano wa kimantiki kutoka mwanzo hadi miundo ya kina ya usambazaji wa AI
- **URL Zilizothibitishwa**: Viungo vyote vya hazina za nje vimethibitishwa na vinaweza kufikiwa
- **Marejeo Kamili**: Viungo vyote vya nyaraka za ndani vimethibitishwa na vinafanya kazi
- **Tayari kwa Uzalishaji**: Miundo ya usambazaji wa biashara yenye mifano ya ulimwengu halisi

### [v2.0.0] - 2025-09-09

#### Mabadiliko Makubwa - Mpangilio Upya wa Hazina na Uboreshaji wa Kitaalamu
**Toleo hili linafanya maboresho makubwa katika muundo wa hazina na uwasilishaji wa maudhui.**

#### Vilivyoongezwa
- **Mfumo wa Kujifunza Uliopangwa**: Kurasa zote za nyaraka sasa zina sehemu za Utangulizi, Malengo ya Kujifunza na Matokeo ya Kujifunza
- **Mfumo wa Urambazaji**: Viungo vya Somo Lililotangulia/na somo linalofuata vimeongezwa katika nyaraka zote ili kuongoza maendeleo ya kujifunza
- **Mwongozo wa Masomo**: study-guide.md ya kina yenye malengo ya kujifunza, mazoezi ya vitendo na nyenzo za tathmini
- **Uwasilishaji wa Kitaalamu**: Aikoni zote za emoji zimeondolewa ili kuboresha ufikivu na mwonekano wa kitaalamu
- **Muundo wa Maudhui Ulioboreshwa**: Mpangilio na mtiririko wa nyenzo za kujifunzia umeboreshwa

#### Vilivyobadilishwa
- **Muundo wa Nyaraka**: Nyaraka zote zimesanifishwa kwa muundo thabiti unaozingatia kujifunza
- **Mtiririko wa Urambazaji**: Mfuatano wa kimantiki wa nyenzo zote za kujifunzia umetekelezwa
- **Uwasilishaji wa Maudhui**: Vipengee vya mapambo vimeondolewa na kubadilishwa kwa uumbizaji wazi na wa kitaalamu
- **Muundo wa Viungo**: Viungo vyote vya ndani vimesasishwa ili kusaidia mfumo mpya wa urambazaji

#### Vilivyoboreshwa
- **Ufikivu**: Utegemezi wa emoji umeondolewa ili kuboresha uoanifu na visoma skrini
- **Mwonekano wa Kitaalamu**: Uwasilishaji safi wa mtindo wa kitaaluma unaofaa kwa mafunzo ya biashara
- **Uzoefu wa Kujifunza**: Mbinu iliyopangwa yenye malengo na matokeo yaliyo wazi kwa kila somo
- **Mpangilio wa Maudhui**: Mtiririko bora wa kimantiki na uhusiano kati ya mada zinazohusiana

### [v1.0.0] - 2025-09-09

#### Toleo la Awali - Hazina Kamili ya Kujifunzia AZD

#### Vilivyoongezwa
- **Muundo Mkuu wa Nyaraka**
  - Mfululizo kamili wa mwongozo wa kuanza
  - Nyaraka kamili za usambazaji na utoaji wa rasilimali
  - Nyenzo za kina za utatuzi wa matatizo na miongozo ya utatuzi wa hitilafu
  - Zana na taratibu za uthibitishaji kabla ya usambazaji

- **Moduli ya Kuanza**
  - Misingi ya AZD: Dhana na istilahi kuu
  - Mwongozo wa Usakinishaji: Maelekezo ya usanidi mahususi kwa kila jukwaa
  - Mwongozo wa Usanidi: Usanidi wa mazingira na uthibitishaji
  - Mafunzo ya Mradi wa Kwanza: Kujifunza kwa vitendo hatua kwa hatua

- **Moduli ya Usambazaji na Utoaji wa Rasilimali**
  - Mwongozo wa Usambazaji: Nyaraka kamili za mtiririko wa kazi
  - Mwongozo wa Utoaji wa Rasilimali: Miundombinu kama Msimbo kwa kutumia Bicep
  - Mbinu bora za usambazaji wa uzalishaji
  - Miundo ya usanifu wa huduma nyingi

- **Moduli ya Uthibitishaji Kabla ya Usambazaji**
  - Upangaji wa Uwezo: Uthibitishaji wa upatikanaji wa rasilimali za Azure
  - Uteuzi wa SKU: Mwongozo kamili wa viwango vya huduma
  - Ukaguzi wa Awali: Hati za kiotomatiki za uthibitishaji (PowerShell na Bash)
  - Zana za kukadiria gharama na kupanga bajeti

- **Moduli ya Utatuzi wa Matatizo**
  - Matatizo ya Kawaida: Matatizo yanayojitokeza mara kwa mara na suluhisho zake
  - Mwongozo wa Utatuzi wa Hitilafu: Mbinu za kimfumo za kutatua matatizo
  - Mbinu na zana za kina za uchunguzi
  - Ufuatiliaji na uboreshaji wa utendaji

- **Rasilimali na Marejeo**
  - Karatasi ya Marejeo ya Amri: Marejeo ya haraka ya amri muhimu
  - Faharasa: Ufafanuzi kamili wa istilahi na vifupisho
  - Maswali Yanayoulizwa Mara kwa Mara: Majibu ya kina kwa maswali ya kawaida
  - Viungo vya rasilimali za nje na miunganisho ya jumuiya

- **Mifano na Violezo**
  - Mfano wa Programu Rahisi ya Wavuti
  - Kiolezo cha usambazaji wa Tovuti Tuli
  - Usanidi wa Programu ya Kontena
  - Miundo ya muunganisho wa hifadhidata
  - Mifano ya usanifu wa huduma ndogo ndogo
  - Utekelezaji wa vitendaji visivyo na seva

#### Vipengele
- **Usaidizi wa Majukwaa Mengi**: Miongozo ya usakinishaji na usanidi wa Windows, macOS na Linux
- **Viwango Mbalimbali vya Ujuzi**: Maudhui yaliyoundwa kwa wanafunzi hadi wasanidi wa kitaalamu
- **Msisitizo wa Vitendo**: Mifano ya vitendo na hali halisi
- **Wigo Kamili**: Kutoka dhana za msingi hadi miundo ya kina ya biashara
- **Mbinu Inayotanguliza Usalama**: Mbinu bora za usalama zimejumuishwa katika maudhui yote
- **Uboreshaji wa Gharama**: Mwongozo wa usambazaji wenye gharama nafuu na usimamizi wa rasilimali

#### Ubora wa Nyaraka
- **Mifano ya Kina ya Msimbo**: Sampuli za msimbo za vitendo zilizojaribiwa
- **Maelekezo ya Hatua kwa Hatua**: Mwongozo ulio wazi na unaotekelezeka
- **Ushughulikiaji Kamili wa Hitilafu**: Utatuzi wa matatizo ya kawaida
- **Ujumuishaji wa Mbinu Bora**: Viwango na mapendekezo ya sekta
- **Uoanifu wa Matoleo**: Imesasishwa kulingana na huduma za Azure na vipengele vya azd vya hivi karibuni

## Maboresho ya Baadaye Yaliyopangwa

### Toleo la 3.1.0 (Yamepangwa)
#### Upanuzi wa Jukwaa la AI
- **Usaidizi wa Modeli Nyingi**: Miundo ya muunganisho wa Hugging Face, Azure Machine Learning na modeli maalum
- **Mifumo ya Mawakala wa AI**: Violezo vya usambazaji wa LangChain, Semantic Kernel na AutoGen
- **Miundo ya Kina ya RAG**: Chaguo za hifadhidata za vekta zaidi ya Azure AI Search (Pinecone, Weaviate, n.k.)
- **Uangalizi wa AI**: Ufuatiliaji ulioboreshwa wa utendaji wa modeli, matumizi ya tokeni na ubora wa majibu

#### Uzoefu wa Msanidi Programu
- **Kiendelezi cha VS Code**: Uzoefu jumuishi wa uendelezaji wa AZD + Microsoft Foundry
- **Muunganisho wa GitHub Copilot**: Uzalishaji wa violezo vya AZD kwa usaidizi wa AI
- **Mafunzo Yanayoingiliana**: Mazoezi ya usimbaji kwa vitendo yenye uthibitishaji wa kiotomatiki kwa hali za AI
- **Maudhui ya Video**: Mafunzo ya video ya ziada kwa wanaojifunza kwa kuona, yakilenga usambazaji wa AI

### Toleo la 4.0.0 (Yamepangwa)
#### Miundo ya AI ya Biashara
- **Mfumo wa Utawala**: Utawala wa modeli za AI, uzingatiaji wa kanuni na kumbukumbu za ukaguzi
- **AI ya Wapangaji Wengi**: Miundo ya kuhudumia wateja wengi kwa huduma za AI zilizotengwa
- **Usambazaji wa AI Pembezoni**: Muunganisho wa Azure IoT Edge na matukio ya kontena
- **AI ya Wingu Mseto**: Miundo ya usambazaji wa mawingu mengi na wingu mseto kwa mizigo ya kazi ya AI

#### Vipengele vya Kina
- **Uotomatishaji wa Mabomba ya AI**: Muunganisho wa MLOps na mabomba ya Azure Machine Learning
- **Usalama wa Kina**: Miundo ya uaminifu sifuri, vituo vya faragha na ulinzi wa kina dhidi ya vitisho
- **Uboreshaji wa Utendaji**: Mikakati ya kina ya kurekebisha na kupanua programu za AI zenye utendaji wa juu
- **Usambazaji wa Kimataifa**: Miundo ya usambazaji wa maudhui na uhifadhi wa akiba pembezoni kwa programu za AI

### Toleo la 3.0.0 (Yamepangwa) - Limebadilishwa na Toleo la Sasa
#### Nyongeza Zilizopendekezwa - Sasa Zimetekelezwa katika v3.0.0
- ✅ **Maudhui Yanayolenga AI**: Muunganisho kamili wa Microsoft Foundry (Yamekamilika)
- ✅ **Mafunzo Yanayoingiliana**: Maabara ya warsha ya AI ya vitendo (Yamekamilika)
- ✅ **Moduli ya Usalama wa Kina**: Miundo ya usalama mahususi ya AI (Yamekamilika)
- ✅ **Uboreshaji wa Utendaji**: Mikakati ya kurekebisha mzigo wa kazi wa AI (Imekamilika)

### Toleo la 2.1.0 (Imepangwa) - Imetekelezwa kwa sehemu katika v3.0.0
#### Maboresho Madogo - Baadhi Yamekamilika Katika Toleo la Sasa
- ✅ **Mifano ya Ziada**: Matukio ya utumiaji wa AI yanayolenga upelekaji (Imekamilika)
- ✅ **Maswali Yanayoulizwa Mara kwa Mara Yaliyopanuliwa**: Maswali mahususi kuhusu AI na utatuzi wa matatizo (Imekamilika)
- **Ujumuishaji wa Zana**: Miongozo iliyoboreshwa ya ujumuishaji na IDE na vihariri
- ✅ **Upanuzi wa Ufuatiliaji**: Miundo mahususi ya ufuatiliaji na arifa za AI (Imekamilika)

#### Bado Imepangwa kwa Toleo la Baadaye
- **Nyaraka Zinazofaa kwa Simu za Mkononi**: Muundo unaojirekebisha kwa ajili ya kujifunza kupitia simu za mkononi
- **Ufikiaji Nje ya Mtandao**: Vifurushi vya nyaraka vinavyoweza kupakuliwa
- **Ujumuishaji Ulioboreshwa wa IDE**: Kiendelezi cha VS Code kwa mtiririko wa kazi wa AZD + AI
- **Dashibodi ya Jumuiya**: Takwimu za jumuiya za wakati halisi na ufuatiliaji wa michango

## Kuchangia kwenye Rekodi ya Mabadiliko

### Kuripoti Mabadiliko
Unapochangia kwenye hazina hii, tafadhali hakikisha kuwa maingizo ya rekodi ya mabadiliko yanajumuisha:

1. **Nambari ya Toleo**: Kwa kufuata uwekaji matoleo wa kisemantiki (major.minor.patch)
2. **Tarehe**: Tarehe ya kutolewa au kusasishwa katika umbizo la YYYY-MM-DD
3. **Kategoria**: Zilizoongezwa, Zilizobadilishwa, Zilizoacha Kutumika, Zilizoondolewa, Zilizorekebishwa, Usalama
4. **Maelezo Wazi**: Maelezo mafupi ya kilichobadilika
5. **Tathmini ya Athari**: Jinsi mabadiliko yanavyoathiri watumiaji waliopo

### Kategoria za Mabadiliko

#### Zilizoongezwa
- Vipengele vipya, sehemu za nyaraka au uwezo mpya
- Mifano, violezo au nyenzo mpya za kujifunzia
- Zana, hati za programu au huduma saidizi za ziada

#### Zilizobadilishwa
- Marekebisho ya utendaji au nyaraka zilizopo
- Masasisho ya kuboresha uwazi au usahihi
- Kupanga upya maudhui au muundo

#### Zilizoacha Kutumika
- Vipengele au mbinu ambazo zinaondolewa hatua kwa hatua
- Sehemu za nyaraka zilizopangiwa kuondolewa
- Mbinu ambazo zina njia mbadala bora zaidi

#### Zilizoondolewa
- Vipengele, nyaraka au mifano ambayo haina umuhimu tena
- Taarifa zilizopitwa na wakati au mbinu zilizoacha kutumika
- Maudhui yanayojirudia au yaliyounganishwa

#### Zilizorekebishwa
- Marekebisho ya makosa katika nyaraka au msimbo
- Utatuzi wa masuala au matatizo yaliyoripotiwa
- Maboresho ya usahihi au utendaji

#### Usalama
- Maboresho au marekebisho yanayohusiana na usalama
- Masasisho ya mbinu bora za usalama
- Utatuzi wa udhaifu wa kiusalama

### Miongozo ya Uwekaji Matoleo wa Kisemantiki

#### Toleo Kuu (X.0.0)
- Mabadiliko yasiyooana na ya awali yanayohitaji hatua kutoka kwa mtumiaji
- Upangaji upya mkubwa wa maudhui au muundo
- Mabadiliko yanayobadili mbinu au utaratibu wa msingi

#### Toleo Dogo (X.Y.0)
- Vipengele vipya au maudhui yaliyoongezwa
- Maboresho yanayodumisha uoanifu na matoleo ya awali
- Mifano, zana au nyenzo za ziada

#### Toleo la Kiraka (X.Y.Z)
- Marekebisho ya hitilafu na masahihisho
- Maboresho madogo ya maudhui yaliyopo
- Ufafanuzi na maboresho madogo

## Maoni na Mapendekezo ya Jumuiya

Tunakaribisha kikamilifu maoni ya jumuiya ili kuboresha nyenzo hii ya kujifunzia:

### Jinsi ya Kutoa Maoni
- **Masuala ya GitHub**: Ripoti matatizo au pendekeza maboresho (Masuala mahususi ya AI yanakaribishwa)
- **Majadiliano ya Discord**: Shiriki mawazo na ushirikiane na jumuiya ya Microsoft Foundry
- **Maombi ya Mabadiliko**: Changia maboresho ya moja kwa moja ya maudhui, hasa violezo na miongozo ya AI
- **Discord ya Microsoft Foundry**: Shiriki katika #chaneli ya Azure kwa majadiliano ya AZD + AI
- **Mijadala ya Jumuiya**: Shiriki katika majadiliano mapana zaidi ya wasanidi programu wa Azure

### Kategoria za Maoni
- **Usahihi wa Maudhui ya AI**: Masahihisho ya taarifa kuhusu ujumuishaji na upelekaji wa huduma za AI
- **Uzoefu wa Kujifunza**: Mapendekezo ya kuboresha mtiririko wa kujifunza kwa wasanidi wa AI
- **Maudhui ya AI Yanayokosekana**: Maombi ya violezo, miundo au mifano ya ziada ya AI
- **Ufikivu**: Maboresho yanayokidhi mahitaji mbalimbali ya kujifunza
- **Ujumuishaji wa Zana za AI**: Mapendekezo ya ujumuishaji bora zaidi na mtiririko wa kazi wa uendelezaji wa AI
- **Miundo ya AI ya Uzalishaji**: Maombi ya miundo ya upelekaji wa AI ya makampuni

### Ahadi ya Kujibu
- **Kujibu Masuala**: Ndani ya saa 48 kwa matatizo yaliyoripotiwa
- **Maombi ya Vipengele**: Tathmini ndani ya wiki moja
- **Michango ya Jumuiya**: Kukaguliwa ndani ya wiki moja
- **Masuala ya Usalama**: Kipaumbele cha haraka na majibu yaliyoharakishwa

## Ratiba ya Matengenezo

### Masasisho ya Kawaida
- **Ukaguzi wa Kila Mwezi**: Usahihi wa maudhui na uthibitishaji wa viungo
- **Masasisho ya Kila Robo Mwaka**: Ongezeko na maboresho makubwa ya maudhui
- **Ukaguzi wa Nusu Mwaka**: Upangaji upya na uboreshaji wa kina
- **Matoleo ya Kila Mwaka**: Masasisho ya toleo kuu yenye maboresho makubwa

### Ufuatiliaji na Uhakikisho wa Ubora
- **Upimaji wa Kiotomatiki**: Uthibitishaji wa mara kwa mara wa mifano ya msimbo na viungo
- **Ujumuishaji wa Maoni ya Jumuiya**: Kujumuisha mapendekezo ya watumiaji mara kwa mara
- **Masasisho ya Teknolojia**: Kuoanisha na huduma za hivi karibuni za Azure na matoleo ya azd
- **Ukaguzi wa Ufikivu**: Ukaguzi wa mara kwa mara wa kanuni za muundo jumuishi

## Sera ya Usaidizi wa Matoleo

### Usaidizi wa Toleo la Sasa
- **Toleo Kuu la Hivi Karibuni**: Usaidizi kamili pamoja na masasisho ya mara kwa mara
- **Toleo Kuu Lililotangulia**: Masasisho ya usalama na marekebisho muhimu kwa miezi 12
- **Matoleo ya Zamani**: Usaidizi wa jumuiya pekee, hakuna masasisho rasmi

### Mwongozo wa Kuhamia
Matoleo makuu yanapotolewa, tunatoa:
- **Miongozo ya Kuhamia**: Maelekezo ya kuhama hatua kwa hatua
- **Maelezo ya Uoanifu**: Maelezo kuhusu mabadiliko yasiyooana na ya awali
- **Usaidizi wa Zana**: Hati za programu au huduma saidizi za kusaidia kuhama
- **Usaidizi wa Jumuiya**: Mijadala maalum kwa maswali kuhusu kuhama

---

**Urambazaji**
- **Somo Lililotangulia**: [Mwongozo wa Kujifunza](resources/study-guide.md)
- **Somo Linalofuata**: Rudi kwa [README Kuu](README.md)

**Pata Taarifa za Hivi Punde**: Fuatilia hazina hii ili upokee arifa kuhusu matoleo mapya na masasisho muhimu ya nyenzo za kujifunzia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->