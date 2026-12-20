# AZD kwa Wanaoanza: Safari ya Kujifunza Iliyopangwa

![AZD kwa wanaoanza](../../translated_images/sw/azdbeginners.5527441dd9f74068.webp) 

[![Wanaofuatilia GitHub](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![Fork za GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![Nyota za GitHub](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Discord ya Azure](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Discord ya Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Tafsiri za Kiotomatiki (Zilizosasishwa Daima)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Kiarabu](../ar/README.md) | [Kibengali](../bn/README.md) | [Kibulgaria](../bg/README.md) | [Kiburma (Myanmar)](../my/README.md) | [Kichina (Kilichorahisishwa)](../zh-CN/README.md) | [Kichina (Cha Jadi, Hong Kong)](../zh-HK/README.md) | [Kichina (Cha Jadi, Macau)](../zh-MO/README.md) | [Kichina (Cha Jadi, Taiwan)](../zh-TW/README.md) | [Kikroatia](../hr/README.md) | [Kicheki](../cs/README.md) | [Kidenmaki](../da/README.md) | [Kiholanzi](../nl/README.md) | [Kiestonia](../et/README.md) | [Kifini](../fi/README.md) | [Kifaransa](../fr/README.md) | [Kijerumani](../de/README.md) | [Kigiriki](../el/README.md) | [Kiebrania](../he/README.md) | [Kihindi](../hi/README.md) | [Kihungari](../hu/README.md) | [Kiindonesia](../id/README.md) | [Kiitaliano](../it/README.md) | [Kijapani](../ja/README.md) | [Kikanada](../kn/README.md) | [Kikhmer](../km/README.md) | [Kikorea](../ko/README.md) | [Kilithuania](../lt/README.md) | [Kimalei](../ms/README.md) | [Kimalaialamu](../ml/README.md) | [Kimarathi](../mr/README.md) | [Kinepali](../ne/README.md) | [Pidgin ya Nigeria](../pcm/README.md) | [Kinorwei](../no/README.md) | [Kiajemi (Kiajemi)](../fa/README.md) | [Kipolandi](../pl/README.md) | [Kireno (Brazili)](../pt-BR/README.md) | [Kireno (Ureno)](../pt-PT/README.md) | [Kipunjabi (Gurmukhi)](../pa/README.md) | [Kiromania](../ro/README.md) | [Kirusi](../ru/README.md) | [Kiserbia (Kiriliki)](../sr/README.md) | [Kislovakia](../sk/README.md) | [Kislovenia](../sl/README.md) | [Kihispania](../es/README.md) | [Kiswahili](./README.md) | [Kiswidi](../sv/README.md) | [Kitagalogi (Kifilipino)](../tl/README.md) | [Kitamili](../ta/README.md) | [Kitelugu](../te/README.md) | [Kithai](../th/README.md) | [Kituruki](../tr/README.md) | [Kiukraini](../uk/README.md) | [Kiurdu](../ur/README.md) | [Kivietinamu](../vi/README.md)

> **Pendelea Kuiga Nakala Hapa Husika?**
>
> Hifadhi hii ina tafsiri katika lugha zaidi ya 50, jambo linaloongeza kwa kiasi kikubwa ukubwa wa upakuaji. Ili kuiga nakala bila tafsiri, tumia sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Hii hukupa kila kitu unachohitaji ili kukamilisha kozi, huku upakuaji ukiwa wa haraka zaidi.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Nini Kipya katika azd Leo

> **Msingi wa uthibitishaji wa sampuli (2026-12-10):** Toleo thabiti la hivi karibuni la msingi ni
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> Toleo hili hubadilisha ubadilishaji wa mazingira ili kuhifadhi alama za kunukuu, vistari vya kinyume,
> na mistari mipya katika Bicep/vigezo vya Terraform. Mifumo iliyopo inapaswa kutekelezwa tena
> `azd pipeline config` na kukagua mabadiliko yaliyotengenezwa. Usaidizi mpya wa
> `azd infra generate` mtoa huduma wa kiendelezi bado ni **wa majaribio**.
> Tazama [rekodi ya uthibitishaji wa sampuli](examples/VALIDATION.md) ili kuona kile ambacho kwa hakika
> kimekaguliwa; ukaguzi wa toleo si uthibitisho wa uwekaji uliofanikiwa kwenye wingu.

### Maana ya ukaguzi wa sampuli za Desemba kwa masomo yako

Anza na [sampuli nne za programu za ndani](examples/README.md)ambazo zina
ushahidi wa uthibitishaji uliounganishwa na Azure wenye tarehe. Orodha ya bidhaa za reja reja na miito ya embedding
pia ilifaulu, lakini uwekaji kamili wa reja reja katika maeneo mengi bado umezuiwa;
kontena zake ni vishikilia nafasi, si programu inayofanya kazi ya mawakala wengi.

Picha kamili ya kontena ya Bookworm [ya kontena la dev](docs/chapter-01-foundation/dev-containers.md)
hujengwa. Utekelezaji chaguomsingi wa baada ya uundaji ulikumbana na hitilafu za TLS za PyPI ya umma kwenye mtandao wa uthibitishaji;
kioo mahususi kilichothibitishwa cheti kilikamilisha usanidi. Katika hazina kumi za
nje zilizofungwa kwenye matoleo maalum, ukaguzi 11 kati ya 20 wa majaribio ya ujenzi wa vipengele/ulikamilika na tisa
bado zimezuiwa. Matokeo haya hayathibitishi uwekaji wa huduma za Azure za nje.
Tumia [mwongozo wa masomo](resources/study-guide.md) kwa njia ya mazoezi na
[rekodi ya uthibitishaji](examples/VALIDATION.md) kwa ushahidi na vikwazo kamili.

> 📌 **Taarifa mpya kuhusu Foundry GA (2026-11-09):** Kifurushi cha **`microsoft.foundry` 1.0 kinapatikana kwa matumizi ya jumla**, kilitangazwa mnamo [Novemba 5, 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Tumia **`azd >= 1.37.0`** na ukisakinishe kwa kutumia `azd ext install microsoft.foundry`. Fuata [mwongozo wa hatua kwa hatua wa wakala mwenyeji](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) kwa usanidi, majaribio ya ndani na uwekaji. Taarifa hii inategemea mwongozo uliochapishwa, si uwekaji halisi wa Azure; upatikanaji wa jumla wa kifurushi haumaanishi kwamba kila kipengele cha hiari, kiendelezi au SDK kinapatikana kwa matumizi ya jumla.

Azure Developer CLI hutumia aina nyingi za programu, zikiwemo programu za wavuti, API na mawakala wa AI, kupitia wapangishaji, violezo na viendelezi vinavyotumika.

Haya ndiyo maana yake kwako:

- **Kifurushi cha GA kwa uundaji wa Foundry.** `microsoft.foundry` husakinisha viendelezi saba vya msingi, vikiwemo mawakala, miradi na Agent Inspector. Msimbo wa wakala na mipangilio ya uwekaji hubaki pamoja katika `azure.yaml`.
- **Jaribu ndani, kisha peleka msimbo wako.** Tumia `azd ai agent init --deploy-mode code`, `azd provision`, na `azd ai agent run` kukagua maombi na majibu ya ndani. Kisha tumia `azd deploy` kwa ujenzi wa mbali katika Foundry, bila kujenga kontena ndani ya kifaa chako.
- **Pima ubora kivyake.** Sakinisha **`azure.ai.evaluations`** kwa `azd ai eval generate`, `init`, na `run start`; hakijajumuishwa kwenye kifurushi. Hifadhi seti za data na rubriki zilizokaguliwa pamoja na msimbo wako. Miradi ya zamani inapaswa kufuata [mwongozo wa uhamishaji wa tathmini na uboreshaji](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Tumia tena usanidi katika CI/CD.** Baada ya kufanikiwa kwa `azd up`, sanidi mfumo wa pipeline kwa kutumia `azd pipeline config`. Sakinisha kifurushi kwenye runner na uhifadhi mipangilio iliyotengenezwa ya uthibitishaji na mazingira.
- **Mambo ya msingi ya kila siku yamekuwa rahisi zaidi.** Matoleo ya hivi karibuni yamefanya `azd init` yawe salama kutekelezwa tena (bila kubadilisha matokeo), yamefanya `azd auth login` tokeni zilizopitwa na wakati zifutwe kiotomatiki, na kuongeza kidokezo rafiki cha `azd tool` usanidi wa mara ya kwanza.
- **Mtiririko mkuu wa kazi haujabadilika.** Iwe unapeleka programu ya todo, huduma ndogo au suluhisho la AI lenye mawakala wengi, amri ni zilezile.

> **Dokezo kwa watumiaji wa Aspire:** Microsoft sasa huita bidhaa hiyo kwa kifupi **Aspire** (zamani ilikuwa ".NET Aspire"). Usaidizi wa Aspire katika azd haujabadilika—jina pekee ndilo lililosasishwa.

Ikiwa umetumia azd hapo awali, usaidizi wa AI ni nyongeza ya kawaida—si zana tofauti wala njia ya juu. Ikiwa unaanza sasa, utajifunza mtiririko mmoja wa kazi unaofaa kwa kila kitu.

---

## 🚀 Azure Developer CLI ni nini (azd)?

**Azure Developer CLI (azd)** ni zana ya mstari wa amri inayomfaa msanidi programu na kurahisisha kupeleka programu kwenye Azure. Badala ya kuunda na kuunganisha rasilimali nyingi za Azure wewe mwenyewe, unaweza kupeleka programu nzima kwa amri moja.

### Uchawi wa `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

Kiolezo hutoa usanidi wa programu na miundombinu. Uwekaji uliofanikiwa bado unahitaji huduma zinazotumika,/miundo, mgao na ruhusa za kutosha, ingizo sahihi, na uthibitishaji wa programu iliyowekwa. `azd up` hakufanyi kiolezo kiwe salama, kizingatie kanuni au kiwe tayari kwa uzalishaji moja kwa moja.

---

## ❓ Azure Developer CLI dhidi ya Azure CLI: Kuna Tofauti Gani?

Hili ndilo swali linaloulizwa mara nyingi na wanaoanza. Hili ndilo jibu rahisi:

| Kipengele | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Lengo** | Kudhibiti rasilimali za Azure moja moja | Kuweka programu kamili |
| **Mtazamo** | Hujikita kwenye miundombinu | Hujikita kwenye programu |
| **Mfano** | `az webapp create --name myapp...` | `azd up` |
| **Muda wa Kujifunza** | Lazima ufahamu huduma za Azure | Unahitaji tu kuifahamu programu yako |
| **Inafaa Zaidi kwa** | DevOps, Miundombinu | Wasanidi programu, Uundaji wa mifano |

### Mfano Rahisi

- **Azure CLI** ni kama kuwa na zana zote za kujenga nyumba—nyundo, misumeno, misumari. Unaweza kujenga chochote, lakini unahitaji kujua ujenzi.
- **Azure Developer CLI** ni kama kumwajiri mkandarasi—unaeleza unachotaka, naye anashughulikia ujenzi.

### Wakati wa Kutumia Kila Moja

| Hali | Tumia Hii |
|----------|----------|
| "Nataka kupeleka programu yangu ya wavuti haraka" | `azd up` |
| "Nahitaji tu kuunda akaunti ya hifadhi" | `az storage account create` |
| "Ninaunda programu kamili ya AI" | `azd init --template azure-search-openai-demo` |
| "Nahitaji kutatua hitilafu katika rasilimali mahususi ya Azure" | `az resource show` |
| "Nataka kupeleka programu katika mazingira yangu ya uzalishaji yaliyosanidiwa" | Kagua usanidi, ufikiaji, gharama na masharti ya uendeshaji kabla ya `azd up --environment production` |

### Zinafanya Kazi Pamoja!

AZD na Azure CLI zina uthibitishaji na usanidi tofauti. Tumia `azd auth login` kwa AZD, na `az login` wakati hook au amri ya uchunguzi inapohitaji Azure CLI mahususi. Unaweza kutumia zote mbili:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Pata Violezo katika Awesome AZD

Usianze kutoka mwanzo! **Awesome AZD** ni mkusanyiko wa jumuiya wa violezo vilivyo tayari kupelekwa:

| Nyenzo | Maelezo |
|----------|-------------|
| 🔗 [**Matunzio ya Awesome AZD**](https://azure.github.io/awesome-azd/) | Vinjari violezo zaidi ya 200 na uvieneze kwa kubofya mara moja |
| 🔗 [**Wasilisha Kiolezo**](https://github.com/Azure/awesome-azd/issues) | Changia kiolezo chako mwenyewe kwa jumuiya |
| 🔗 [**Hazina ya GitHub**](https://github.com/Azure/awesome-azd) | Weka nyota na uchunguze msimbo chanzo |

### Violezo Maarufu vya AI kutoka Awesome AZD

Chagua kiolezo kimoja na ukitumie katika saraka yake tupu; amri zilizo hapa chini ni njia mbadala. Herufi `.` huanzisha saraka hiyo.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Anza kwa Hatua 3

Kabla ya kuanza, hakikisha kuwa mashine yako iko tayari kwa kiolezo unachotaka kupeleka:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Ikiwa ukaguzi wowote unaohitajika hautafaulu, rekebisha hilo kwanza kisha uendelee na mwanzo wa haraka.

### Hatua ya 1: Sakinisha AZD (Dakika 2)

**Windows:**
```powershell
winget install microsoft.azd
```

**macOS:**
```bash
brew tap azure/azd && brew install azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

### Hatua ya 2: Thibitisha utambulisho kwa AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Ikiwa huna uhakika ni ipi unayohitaji, fuata mtiririko kamili wa usanidi katika [Usakinishaji na Usanidi](docs/chapter-01-foundation/installation.md#authentication-setup).

### Hatua ya 3: Sambaza programu yako ya kwanza

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Inayotarajiwa: HTTP 200 yenye `"status": "healthy"`. Ujumbe wa kukamilika kwa usambazaji
peke yake si uthibitisho kwamba programu inafanya kazi. Kiolezo cha zamani cha `todo-nodejs-mongo`
kimehifadhiwa kwenye kumbukumbu; tumia sampuli ya ndani inayodumishwa kwa mwongozo huu wa kuanza haraka.

### Safisha (Usisahau!)

```bash
# Review the resources before confirming their removal
azd down
```

Tekeleza usafishaji kutoka kwenye saraka ya sampuli iliyochaguliwa na ukague mazingira halisi
na kikundi cha rasilimali kabla ya kuthibitisha. Thibitisha kuondolewa kwenye Azure; ombi la
kufuta lililotumwa halimaanishi kuwa limefutwa. Rasilimali za Foundry zinazotumiwa tena na usambazaji wa ARM wa rejareja
zinahitaji ukaguzi wao wenyewe wa [usafishaji](examples/README.md#cleanup).
Usijumuishe vitambulisho vya kuingia, vitambulishi vya akaunti binafsi/vya rasilimali, na nakala za mazingira
kwenye commits, issues, na pull requests.

---

## 📚 Jinsi ya Kutumia Kozi Hii

Kozi hii imeundwa kwa ajili ya **kujifunza hatua kwa hatua** - anza pale unapojisikia vizuri na uendelee hatua kwa hatua:

| Uzoefu Wako | Anzia Hapa |
|-----------------|------------|
| **Mgeni kabisa kwenye Azure** | [Sura ya 1: Misingi](#-chapter-1-foundation--quick-start) |
| **Unaijua Azure, mpya kwa AZD** | [Sura ya 1: Misingi](#-chapter-1-foundation--quick-start) |
| **Unataka kusambaza programu za AI** | [Sura ya 2: Uendelezaji unaoanza na AI](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Unataka mazoezi ya vitendo** | [🎓 Warsha shirikishi](workshop/README.md) - maabara elekezi ya saa 3-4 |
| **Unahitaji mifumo ya uzalishaji** | [Sura ya 8: Uzalishaji na biashara](#-chapter-8-production--enterprise-patterns) |

### Usanidi wa Haraka

1. **Forka hazina hii**: [![Fork za GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Iclone**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Pata Usaidizi**: [Jumuiya ya Azure Discord](https://discord.com/invite/ByRwuEEgH4)

> **Ungependa Kuclone Kwenye Kompyuta Yako?**

> Hazina hii inajumuisha tafsiri za lugha zaidi ya 50, zinazoongeza kwa kiasi kikubwa ukubwa wa upakuaji. Ili kuclone bila tafsiri, tumia sparse checkout:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Hii inakupa kila kitu unachohitaji kukamilisha kozi, huku upakuaji ukiwa wa haraka zaidi.


## Muhtasari wa Kozi

Bobea katika Azure Developer CLI (azd) kupitia sura zilizopangwa kwa ajili ya kujifunza hatua kwa hatua. **Mkazo maalum umewekwa kwenye usambazaji wa programu za AI kwa kutumia muunganisho wa Microsoft Foundry.**

### Kwa Nini Kozi Hii Ni Muhimu kwa Wasanidi wa Kisasa

Wasanidi wanaosambaza mizigo ya kazi ya AI kwa kawaida huhitaji mwongozo kuhusu:
- Miundo changamano ya AI inayotumia huduma nyingi
- Mbinu bora za kusambaza AI kwenye mazingira ya uzalishaji  
- Muunganisho na usanidi wa huduma za Azure AI
- Uboreshaji wa gharama za mizigo ya kazi ya AI
- Utatuzi wa matatizo mahususi ya usambazaji wa AI

### Malengo ya Kujifunza

Kwa kukamilisha kozi hii iliyopangwa, utaweza:
- **Bobea katika Misingi ya AZD**: Dhana kuu, usakinishaji na usanidi
- **Sambaza Programu za AI**: Tumia AZD pamoja na huduma za Microsoft Foundry
- **Tekeleza Miundombinu kama Msimbo**: Dhibiti rasilimali za Azure kwa kutumia violezo vya Bicep
- **Tatua Matatizo ya Usambazaji**: Tatua matatizo ya kawaida na uchunguze hitilafu
- **Boresha kwa Ajili ya Uzalishaji**: Usalama, upanuzi, ufuatiliaji na usimamizi wa gharama
- **Jenga Suluhisho za Mawakala Wengi**: Sambaza miundo changamano ya AI

## Kabla ya Kuanza: Akaunti, Ufikiaji na Mambo Yanayodhaniwa

Kabla ya kuanza Sura ya 1, hakikisha umeweka mambo yafuatayo. Hatua za usakinishaji zilizo mbele katika mwongozo huu zinadhani kuwa misingi hii tayari imeshughulikiwa.

- **Usajili wa Azure**: Unaweza kutumia usajili uliopo wa kazini au akaunti yako binafsi, au kuunda [jaribio lisilolipishwa](https://aka.ms/azurefreetrial) ili kuanza.
- **Ruhusa ya kuunda rasilimali za Azure**: Kwa mazoezi mengi, unapaswa kuwa na angalau ufikiaji wa **Mchangiaji** kwenye usajili au kikundi cha rasilimali lengwa. Baadhi ya sura zinaweza pia kudhani kuwa unaweza kuunda vikundi vya rasilimali, utambulisho unaodhibitiwa, na kazi za RBAC.
- [**Akaunti ya GitHub**](https://github.com): Hii ni muhimu kwa kuforka hazina, kufuatilia mabadiliko yako, na kutumia GitHub Codespaces kwa warsha.
- **Mahitaji ya awali ya uendeshaji wa violezo**: Baadhi ya violezo vinahitaji zana za ndani kama Node.js, Python, Java au Docker. Endesha kithibitishaji cha usanidi kabla ya kuanza ili utambue mapema zana zinazokosekana.
- **Uzoefu wa msingi wa kutumia terminal**: Huhitaji kuwa mtaalamu, lakini unapaswa kuwa na ujuzi wa kuendesha amri kama vile `git clone`, `azd auth login`, na `azd up`.

> **Kufanya kazi kwenye usajili wa biashara?**
> Ikiwa mazingira yako ya Azure yanasimamiwa na msimamizi, thibitisha mapema kuwa unaweza kusambaza rasilimali kwenye usajili au kikundi cha rasilimali unachopanga kutumia. Ikiwa huwezi, omba usajili wa majaribio au ufikiaji wa Mchangiaji kabla ya kuanza.

> **Mgeni kwenye Azure?**
> Anza na usajili wako binafsi wa majaribio ya Azure au wa kulipa kadri unavyotumia kwenye https://aka.ms/azurefreetrial ili uweze kukamilisha mazoezi yote bila kusubiri idhini za kiwango cha tenant.

## 🗺️ Ramani ya Kozi: Urambazaji wa Haraka kwa Sura

Kila sura ina README yake yenye malengo ya kujifunza, mwongozo wa kuanza haraka na mazoezi:

| Sura | Mada | Masomo | Muda | Ugumu |
|---------|-------|---------|----------|------------|
| **[Sura ya 1: Misingi](docs/chapter-01-foundation/README.md)** | Kuanza | [Misingi ya AZD](docs/chapter-01-foundation/azd-basics.md) &#124; [Usakinishaji](docs/chapter-01-foundation/installation.md) &#124; [Mradi wa Kwanza](docs/chapter-01-foundation/first-project.md) | Dakika 30-45 | ⭐ |
| **[Sura ya 2: Uendelezaji wa AI](docs/chapter-02-ai-development/README.md)** | Programu zinazoanza na AI | [Muunganisho wa Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [Mawakala wa AI](docs/chapter-02-ai-development/agents.md) &#124; [Usambazaji wa Miundo](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Warsha](docs/chapter-02-ai-development/ai-workshop-lab.md) | Saa 1-2 | ⭐⭐ |
| **[Sura ya 3: Usanidi](docs/chapter-03-configuration/README.md)** | Uthibitishaji na Usalama | [Usanidi](docs/chapter-03-configuration/configuration.md) &#124; [Uthibitishaji na Usalama](docs/chapter-03-configuration/authsecurity.md) | Dakika 45-60 | ⭐⭐ |
| **[Sura ya 4: Miundombinu](docs/chapter-04-infrastructure/README.md)** | IaC na Usambazaji | [Mwongozo wa Usambazaji](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Utoaji wa Rasilimali](docs/chapter-04-infrastructure/provisioning.md) | Saa 1-1.5 | ⭐⭐⭐ |
| **[Sura ya 5: Mawakala Wengi](docs/chapter-05-multi-agent/README.md)** | Suluhisho za Mawakala wa AI | [Hali ya Rejareja](examples/retail-scenario.md) &#124; [Miundo ya Uratibu](docs/chapter-06-pre-deployment/coordination-patterns.md) | Saa 2-3 | ⭐⭐⭐⭐ |
| **[Sura ya 6: Kabla ya Usambazaji](docs/chapter-06-pre-deployment/README.md)** | Mipango na Uthibitishaji | [Ukaguzi wa Awali](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Upangaji wa Uwezo](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [Uteuzi wa SKU](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | Saa 1 | ⭐⭐ |
| **[Sura ya 7: Utatuzi wa Matatizo](docs/chapter-07-troubleshooting/README.md)** | Chunguza na Rekebisha | [Matatizo ya Kawaida](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Utatuzi](docs/chapter-07-troubleshooting/debugging.md) &#124; [Matatizo ya AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | Saa 1-1.5 | ⭐⭐ |
| **[Sura ya 8: Uzalishaji](docs/chapter-08-production/README.md)** | Miundo ya Biashara | [Mbinu za Uzalishaji](docs/chapter-08-production/production-ai-practices.md) | Saa 2-3 | ⭐⭐⭐⭐ |
| **[🎓 Warsha](workshop/README.md)** | Maabara ya Vitendo | [Utangulizi](workshop/docs/instructions/0-Introduction.md) &#124; [Uteuzi](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Uthibitishaji](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Uchambuzi](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Usanidi](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Ubinafsishaji](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Kuondoa Rasilimali](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Muhtasari](workshop/docs/instructions/7-Wrap-up.md) | Saa 3-4 | ⭐⭐ |

**Jumla ya Muda wa Kozi:** ~Saa 10-14 | **Maendeleo ya Ujuzi:** Mwanzo → Tayari kwa Uzalishaji

---

## 📚 Sura za Kujifunza

*Chagua njia yako ya kujifunza kulingana na kiwango chako cha uzoefu na malengo*

### 🚀 Sura ya 1: Misingi na Kuanza Haraka
**Mahitaji ya Awali**: Usajili wa Azure, ujuzi wa msingi wa kutumia mstari wa amri  
**Muda**: Dakika 30-45  
**Ugumu**: ⭐

#### Utajifunza Nini
- Kuelewa misingi ya Azure Developer CLI
- Kusakinisha AZD kwenye mfumo wako
- Usambazaji wako wa kwanza uliofanikiwa

#### Rasilimali za Kujifunza
- **🎯 Anzia Hapa**: [Azure Developer CLI ni nini?](#-what-is-azure-developer-cli-azd)
- **📖 Nadharia**: [Misingi ya AZD](docs/chapter-01-foundation/azd-basics.md) - Dhana kuu na istilahi
- **⚙️ Usanidi**: [Usakinishaji na Usanidi](docs/chapter-01-foundation/installation.md) - Miongozo mahususi kwa kila mfumo
- **🛠️ Mazoezi ya Vitendo**: [Mradi Wako wa Kwanza](docs/chapter-01-foundation/first-project.md) - Mafunzo ya hatua kwa hatua
- **📋 Marejeleo ya Haraka**: [Orodha ya Amri za Kukumbuka](resources/cheat-sheet.md)

#### Mazoezi ya Vitendo
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 Matokeo ya Sura**: Sambaza kwa mafanikio programu rahisi ya wavuti kwenye Azure ukitumia AZD

**✅ Uthibitishaji wa Mafanikio:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 Muda Unaohitajika:** Dakika 30-45  
**📈 Kiwango cha Ujuzi Baada ya Sura:** Unaweza kusambaza programu za msingi bila usaidizi

---

### 🤖 Sura ya 2: Uendelezaji Unaoanza na AI (Inapendekezwa kwa Wasanidi wa AI)
**Mahitaji ya Awali**: Umekamilisha Sura ya 1  
**Muda**: Saa 1-2  
**Ugumu**: ⭐⭐

#### Utajifunza Nini
- Muunganisho wa Microsoft Foundry na AZD
- Kusambaza programu zinazotumia AI
- Kuelewa usanidi wa huduma za AI

#### Rasilimali za Kujifunza
- **🎯 Anzia Hapa**: [Muunganisho wa Microsoft Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 Mawakala wa AI**: [Mwongozo wa Mawakala wa AI](docs/chapter-02-ai-development/agents.md) - Sambaza mawakala mahiri kwa kutumia AZD
- **📖 Miundo**: [Usambazaji wa Miundo ya AI](docs/chapter-02-ai-development/ai-model-deployment.md) - Sambaza na udhibiti miundo ya AI
- **🛠️ Warsha**: [Maabara ya Warsha ya AI](docs/chapter-02-ai-development/ai-workshop-lab.md) - Andaa suluhisho zako za AI ili zitumie AZD
- **🎥 Mwongozo Shirikishi**: [Nyenzo za Warsha](workshop/README.md) - Kujifunza kupitia kivinjari kwa kutumia MkDocs * Mazingira ya DevContainer
- **📋 Violezo**: [Violezo vya Microsoft Foundry](#featured-microsoft-foundry-templates)
- **📝 Mifano**: [Mifano ya Usambazaji wa AZD](examples/README.md)

#### Mazoezi ya Vitendo
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Matokeo ya Sura**: Sambaza na usanidi programu ya gumzo inayotumia AI yenye uwezo wa RAG

**✅ Uthibitishaji wa Mafanikio:**
```bash
# After Chapter 2, you should be able to:
azd init --template azure-search-openai-demo .
azd up
# Test the AI chat interface
# Ask questions and get AI-powered responses with sources
# Verify search integration works
azd monitor  # Check Application Insights shows telemetry
azd down --force --purge
```

**📊 Muda Unaohitajika:** Saa 1-2  
**📈 Kiwango cha Ujuzi Baada ya Sura:** Unaweza kusambaza programu za AI za majaribio na kubaini mahitaji ya ziada ya kuziweka tayari kwa uzalishaji
**💰 Uelewa wa Gharama:** Fahamu $80-150/gharama za usanidi kwa mwezi, $300-3500/gharama za uzalishaji kwa mwezi

#### 💰 Mambo ya Kuzingatia Kuhusu Gharama za Usambazaji wa AI

**Mazingira ya Uendelezaji (Makadirio ya $80-150/kwa mwezi):**
- Miundo ya Microsoft Foundry (Lipa kadri unavyotumia): $0-50/kwa mwezi (kulingana na matumizi ya tokeni)
- AI Search (Kiwango cha Msingi): $75/kwa mwezi
- Container Apps (Matumizi): $0-20/kwa mwezi
- Hifadhi (Kiwango cha Kawaida): $1-5/kwa mwezi

**Mazingira ya Uzalishaji (Makadirio ya $300-3,500+/kwa mwezi):**
- Miundo ya Microsoft Foundry (PTU kwa utendaji thabiti): $3,000+/kwa mwezi AU lipa kadri unavyotumia kwa matumizi makubwa
- AI Search (Kiwango cha Kawaida): $250/kwa mwezi
- Container Apps (Maalum): $50-100/kwa mwezi
- Application Insights: $5-50/kwa mwezi
- Hifadhi (Kiwango cha Juu): $10-50/kwa mwezi

**💡 Vidokezo vya Kupunguza Gharama:**
- Angalia bei za uendeshaji wa miundo na salio mahususi za akaunti; Azure OpenAI haina kiwango cha jumla cha tokeni 50,000 za bure kila mwezi
- Endesha `azd down` ili kufuta rasilimali zisizohitajika tena, baada ya kukagua mazingira yaliyochaguliwa
- Anza na malipo yanayotegemea matumizi; hamia PTU kwa uzalishaji pekee
- Tumia `azd provision --preview` kukagua miundombinu iliyopangwa, kisha kokotoa bei ya rasilimali zitakazotokana nayo kwa kutumia Kikokotoo cha Bei cha Azure
- Washa upanuzi wa kiotomatiki: lipia matumizi halisi pekee

**Ufuatiliaji wa Gharama:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Sura ya 3: Usanidi na Uthibitishaji
**Mahitaji ya Awali**: Umekamilisha Sura ya 1  
**Muda**: Dakika 45-60  
**Ugumu**: ⭐⭐

#### Utajifunza Nini
- Kusanidi na kudhibiti mazingira
- Mbinu bora za uthibitishaji na usalama
- Kutaja na kupanga rasilimali

#### Nyenzo za Kujifunzia
- **📖 Usanidi**: [Mwongozo wa Usanidi](docs/chapter-03-configuration/configuration.md) - Kuweka mazingira
- **🔐 Usalama**: [Miundo ya uthibitishaji na utambulisho unaodhibitiwa](docs/chapter-03-configuration/authsecurity.md) - Miundo ya uthibitishaji
- **📝 Mifano**: [Mfano wa Programu ya Hifadhidata](examples/database-app/README.md) - Mifano ya Hifadhidata ya AZD

#### Mazoezi ya Vitendo
- Sanidi mazingira mengi (dev, staging, prod)
- Sanidi uthibitishaji wa utambulisho unaodhibitiwa
- Tekeleza usanidi mahususi kwa kila mazingira

**💡 Matokeo ya Sura**: Dhibiti mazingira mengi kwa kutumia uthibitishaji na usalama unaofaa

---

### 🏗️ Sura ya 4: Miundombinu kama Msimbo na Usambazaji
**Mahitaji ya Awali**: Sura za 1–3 zimekamilika  
**Muda**: Saa 1–1.5  
**Ugumu**: ⭐⭐⭐

#### Utajifunza Nini
- Miundo ya hali ya juu ya usambazaji
- Miundombinu kama Msimbo kwa kutumia Bicep
- Mikakati ya utoaji wa rasilimali

#### Nyenzo za Kujifunzia
- **📖 Usambazaji**: [Mwongozo wa Usambazaji](docs/chapter-04-infrastructure/deployment-guide.md) - Mitiririko kamili ya kazi
- **🏗Utoaji wa Rasilimali**: [Kutoa Rasilimali](docs/chapter-04-infrastructure/provisioning.md) - Usimamizi wa rasilimali za Azure
- **📝 Mifano**: [Mfano wa Programu ya Kontena](../../examples/container-app) - Usambazaji wa programu zilizowekwa kwenye kontena

#### Mazoezi ya Vitendo
- Unda violezo maalum vya Bicep
- Sambaza programu zenye huduma nyingi
- Tekeleza mikakati ya usambazaji wa blue-green

**💡 Matokeo ya Sura**: Sambaza programu changamano zenye huduma nyingi kwa kutumia violezo maalum vya miundombinu

---

### 🎯 Sura ya 5: Suluhisho za AI za Mawakala Wengi (Ya Hali ya Juu)
**Mahitaji ya Awali**: Sura za 1–2 zimekamilika  
**Muda**: Saa 2–3  
**Ugumu**: ⭐⭐⭐⭐

#### Utajifunza Nini
- Miundo ya usanifu wa mawakala wengi
- Uratibu na usimamizi wa mawakala
- Usambazaji wa AI ulio tayari kwa uzalishaji

#### Nyenzo za Kujifunzia
- **🤖 Muundo Ulioangaziwa**: [Suluhisho la Rejareja la Mawakala Wengi](examples/retail-scenario.md) - Mchoro wa usanifu, si programu kamili
- **🛠Violezo vya ARM**: [Kifurushi cha Violezo vya ARM](../../examples/retail-multiagent-arm-template) - Msingi wa miundombinu; kagua mahitaji ya awali na vipengele vya programu vinavyokosekana
- **📖 Usanifu**: [Miundo ya uratibu wa mawakala wengi](docs/chapter-06-pre-deployment/coordination-patterns.md) - Miundo

#### Mazoezi ya Vitendo
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Matokeo ya Sura**: Elewa usanifu wa mawakala wengi na utambue kazi za utekelezaji, uthibitishaji na uendeshaji zinazohitajika zaidi ya msingi wa miundombinu

---

### 🔍 Sura ya 6: Uthibitishaji na Upangaji Kabla ya Usambazaji
**Mahitaji ya Awali**: Sura ya 4 imekamilika  
**Muda**: Saa 1  
**Ugumu**: ⭐⭐

#### Utajifunza Nini
- Upangaji wa uwezo na uthibitishaji wa rasilimali
- Mikakati ya kuchagua SKU
- Ukaguzi wa kabla ya uzinduzi na uwekaji otomatiki

#### Nyenzo za Kujifunzia
- **📊 Upangaji**: [Upangaji wa Uwezo](docs/chapter-06-pre-deployment/capacity-planning.md) - Uthibitishaji wa rasilimali
- **💰 Uteuzi**: [Uteuzi wa SKU](docs/chapter-06-pre-deployment/sku-selection.md) - Chaguo za gharama nafuu
- **✅ Uthibitishaji**: [Ukaguzi wa Kabla ya Uzinduzi](docs/chapter-06-pre-deployment/preflight-checks.md) - Hati za otomatiki

#### Mazoezi ya Vitendo
- Tekeleza hati za uthibitishaji wa uwezo
- Boresha uteuzi wa SKU ili kupunguza gharama
- Tekeleza ukaguzi wa otomatiki kabla ya usambazaji

**💡 Matokeo ya Sura**: Thibitisha na boresha usambazaji kabla ya kuutekeleza

---

### 🚨 Sura ya 7: Utatuzi wa Matatizo na Utatuzi wa Hitilafu
**Mahitaji ya Awali**: Sura yoyote ya usambazaji imekamilika  
**Muda**: Saa 1–1.5  
**Ugumu**: ⭐⭐

#### Utajifunza Nini
- Mbinu za utatuzi wa hitilafu kwa utaratibu
- Matatizo ya kawaida na suluhisho zake
- Utatuzi wa matatizo mahususi ya AI

#### Nyenzo za Kujifunzia
- **🔧 Matatizo ya Kawaida**: [Matatizo ya Kawaida](docs/chapter-07-troubleshooting/common-issues.md) - Maswali yanayoulizwa mara kwa mara na suluhisho
- **🕵Utatuzi wa Hitilafu**: [Mwongozo wa Utatuzi wa Hitilafu](docs/chapter-07-troubleshooting/debugging.md) - Mikakati ya hatua kwa hatua
- **🤖 Matatizo ya AI**: [Utatuzi wa Matatizo Mahususi ya AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Matatizo ya huduma za AI

#### Mazoezi ya Vitendo
- Tambua sababu za kushindwa kwa usambazaji
- Tatua matatizo ya uthibitishaji
- Tatua matatizo ya muunganisho wa huduma za AI

**💡 Matokeo ya Sura**: Tambua na utatue matatizo ya kawaida ya usambazaji bila msaada

---

### 🏢 Sura ya 8: Miundo ya Uzalishaji na Biashara
**Mahitaji ya Awali**: Sura za 1–4 zimekamilika  
**Muda**: Saa 2–3  
**Ugumu**: ⭐⭐⭐⭐

#### Utajifunza Nini
- Mikakati ya usambazaji wa uzalishaji
- Miundo ya usalama wa biashara
- Ufuatiliaji na uboreshaji wa gharama

#### Nyenzo za Kujifunzia
- **🏭 Uzalishaji**: [Mbinu Bora za AI ya Uzalishaji](docs/chapter-08-production/production-ai-practices.md) - Miundo ya biashara
- **📝 Mifano**: [Mfano wa Huduma Ndogo Ndogo](../../examples/microservices) - Usanifu changamano
- **📊 Ufuatiliaji**: [Muunganisho wa Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - Ufuatiliaji

#### Mazoezi ya Vitendo
- Tekeleza miundo ya usalama wa biashara
- Sanidi ufuatiliaji wa kina
- Sambaza kwenye uzalishaji kwa usimamizi unaofaa

**💡 Matokeo ya Sura**: Sambaza programu zilizo tayari kwa biashara zenye uwezo kamili wa uzalishaji

---

## 🎓 Muhtasari wa Warsha: Ujifunzaji wa Vitendo

> **⚠HALI YA WARSHA: Inaendelezwa**  
> Nyenzo za warsha zinatengenezwa na kuboreshwa kwa sasa. Moduli kuu zinafanya kazi, lakini baadhi ya sehemu za hali ya juu hazijakamilika. Tunajitahidi kukamilisha maudhui yote. [Fuatilia maendeleo →](workshop/README.md)

### Nyenzo za Warsha Zinazoingiliana
**Ujifunzaji wa kina wa vitendo kwa kutumia zana za kivinjari na mazoezi yanayoongozwa**

Nyenzo zetu za warsha hutoa uzoefu wa ujifunzaji uliopangwa na unaoingiliana, unaokamilisha mtaala wa sura ulio hapo juu. Warsha imeundwa kwa ajili ya ujifunzaji wa kujitegemea na vipindi vinavyoongozwa na mwalimu.

#### 🛠️ Vipengele vya Warsha
- **Kiolesura cha Kivinjari**: Warsha kamili inayotumia MkDocs yenye vipengele vya kutafuta, kunakili na kubadilisha mandhari
- **Muunganisho wa GitHub Codespaces**: Sanidi mazingira ya uendelezaji kwa kubofya mara moja
- **Njia ya Ujifunzaji Iliyopangwa**: Mazoezi elekezi katika moduli 8 (Jumla ya saa 3–4)
- **Mbinu ya Hatua kwa Hatua**: Utangulizi → Uteuzi → Uthibitishaji → Uchambuzi wa Muundo → Usanidi → Ugeuzaji Kukufaa → Uondoaji → Hitimisho
- **Mazingira ya DevContainer Yanayoingiliana**: Zana na vitegemezi vilivyosaniwa mapema

#### 📚 Muundo wa Moduli za Warsha
Warsha hii inafuata **mbinu ya hatua kwa hatua yenye moduli 8** inayokupeleka kutoka ugunduzi hadi umahiri wa usambazaji:

| Moduli | Mada | Utachofanya | Muda |
|--------|-------|----------------|----------|
| **0. Utangulizi** | Muhtasari wa Warsha | Elewa malengo ya ujifunzaji, mahitaji ya awali na muundo wa warsha | Dakika 15 |
| **1. Uteuzi** | Ugunduzi wa Violezo | Chunguza violezo vya AZD na uchague kiolezo sahihi cha AI kwa hali yako | Dakika 20 |
| **2. Uthibitishaji** | Sambaza na Uhakiki | Sambaza kiolezo kwa kutumia `azd up` na uthibitishe kuwa miundombinu inafanya kazi | Dakika 30 |
| **3. Uchambuzi wa Muundo** | Elewa Muundo | Tumia GitHub Copilot kuchunguza usanifu wa violezo, faili za Bicep na mpangilio wa msimbo | Dakika 30 |
| **4. Usanidi** | Uchunguzi wa Kina wa azure.yaml | Bobea katika usanidi wa `azure.yaml` azure.yaml, vihanga vya mzunguko wa maisha na vigeu vya mazingira | Dakika 30 |
| **5. Ugeuzaji Kukufaa** | Ifanye Iwe Yako | Washa AI Search, ufuatiliaji na tathmini, kisha uibadilishe kulingana na hali yako | Dakika 45 |
| **6. Uondoaji** | Safisha | Ondoa rasilimali kwa usalama kwa kutumia `azd down --purge` | Dakika 15 |
| **7. Hitimisho** | Hatua Zinazofuata | Kagua mafanikio na dhana muhimu, kisha endelea na safari yako ya kujifunza | Dakika 15 |

**Mtiririko wa Warsha:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Kuanza na Warsha
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Matokeo ya Ujifunzaji wa Warsha
Baada ya kukamilisha warsha, washiriki wataweza:
- **Sambaza Programu za AI za Uzalishaji**: Tumia AZD pamoja na huduma za Microsoft Foundry
- **Bobea katika Usanifu wa Mawakala Wengi**: Tekeleza suluhisho za mawakala wa AI wanaoratibiwa
- **Tekeleza Mbinu Bora za Usalama**: Sanidi uthibitishaji na udhibiti wa ufikiaji
- **Boresha kwa Ukuaji**: Buni usambazaji wenye gharama nafuu na utendaji mzuri
- **Tatua Matatizo ya Usambazaji**: Tatua matatizo ya kawaida bila msaada

#### 📖 Nyenzo za Warsha
- **🎥 Mwongozo Unaotangamana**: [Nyenzo za Warsha](workshop/README.md) - Mazingira ya ujifunzaji yanayotumia kivinjari
- **📋 Maelekezo ya Kila Moduli**:
  - [0. Utangulizi](workshop/docs/instructions/0-Introduction.md) - Muhtasari na malengo ya warsha
  - [1. Uteuzi](workshop/docs/instructions/1-Select-AI-Template.md) - Tafuta na uchague violezo vya AI
  - [2. Uthibitishaji](workshop/docs/instructions/2-Validate-AI-Template.md) - Sambaza na uhakiki violezo
  - [3. Uchambuzi wa Muundo](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Chunguza usanifu wa violezo
  - [4. Usanidi](workshop/docs/instructions/4-Configure-AI-Template.md) - Bobea katika azure.yaml
  - [5. Ugeuzaji Kukufaa](workshop/docs/instructions/5-Customize-AI-Template.md) - Badilisha kulingana na hali yako
  - [6. Uondoaji](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Ondoa rasilimali
  - [7. Hitimisho](workshop/docs/instructions/7-Wrap-up.md) - Mapitio na hatua zinazofuata
- **🛠Maabara ya Warsha ya AI**: [Maabara ya Warsha ya AI](docs/chapter-02-ai-development/ai-workshop-lab.md) - Mazoezi yanayolenga AI
- **💡 Anza Haraka**: [Mwongozo wa Usanidi wa Warsha](workshop/README.md#browser-based-guide) - Usanidi wa mazingira

**Inafaa Kabisa kwa**: Mafunzo ya kampuni, kozi za chuo kikuu, ujifunzaji wa kujitegemea na programu za mafunzo ya wasanidi programu.

---

## 📖 Uchunguzi wa Kina: Uwezo wa AZD

Zaidi ya mambo ya msingi, AZD hutoa vipengele vyenye nguvu kwa usambazaji wa uzalishaji:

- **Usambazaji unaotegemea violezo** - Tumia violezo vilivyoundwa awali kwa miundo ya kawaida ya programu
- **Miundombinu kama Msimbo** - Dhibiti rasilimali za Azure kwa kutumia Bicep au Terraform  
- **Mitiririko ya kazi iliyounganishwa** - Toa rasilimali, sambaza na ufuatilie programu kwa urahisi
- **Rahisi kwa wasanidi programu** - Imeboreshwa kwa ajili ya tija na uzoefu wa wasanidi programu

### **AZD + Microsoft Foundry: Inafaa Kabisa kwa Usambazaji wa AI**

**Kwa Nini Utumie AZD kwa Suluhisho za AI?** AZD hutatua changamoto kuu zinazowakabili wasanidi programu wa AI:

- **Violezo Vilivyo Tayari kwa AI** - Violezo vilivyosaniwa awali kwa Microsoft Foundry Models, Azure AI Services na mizigo ya ML
- **Usambazaji Salama wa AI** - Miundo ya usalama iliyojengewa ndani kwa huduma za AI, funguo za API na vituo vya miundo  
- **Miundo ya AI ya Uzalishaji** - Mbinu bora za usambazaji wa programu za AI zinazoweza kupanuliwa na zenye gharama nafuu
- **Mitiririko ya Kazi ya AI ya Mwanzo hadi Mwisho** - Kuanzia uendelezaji wa modeli hadi usambazaji wa uzalishaji wenye ufuatiliaji unaofaa
- **Uboreshaji wa Gharama** - Ugawaji mahiri wa rasilimali na mikakati ya upanuzi kwa mizigo ya AI
- **Muunganisho wa Microsoft Foundry** - Muunganisho rahisi na katalogi ya miundo ya Microsoft Foundry pamoja na vituo vyake

---

## 🎯 Maktaba ya Violezo na Mifano

### Vilivyoangaziwa: Violezo vya Microsoft Foundry
**Anzia hapa ikiwa unasambaza programu za AI!**

> **Kumbuka:** Violezo hivi vinaonyesha miundo mbalimbali ya AI. Baadhi ni Azure Samples za nje, na vingine ni utekelezaji wa ndani.

| Kiolezo | Sura | Ugumu | Huduma | Aina |
|----------|---------|------------|----------|------|
| [**Anza kutumia gumzo la AI**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Sura ya 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Cha Nje |
| [**Anza kutumia mawakala wa AI**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Sura ya 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Cha Nje |
| [**Onyesho la Azure Search + OpenAI**](https://github.com/Azure-Samples/azure-search-openai-demo) | Sura ya 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (chaguomsingi) + Storage | Cha Nje |
| [**Mwanzo wa Haraka wa Programu ya Gumzo ya OpenAI**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Sura ya 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Cha Nje |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Sura ya 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Cha Nje |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Sura ya 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Cha Nje |
| [**Suluhisho la Rejareja la Mawakala Wengi**](examples/retail-scenario.md) | Sura ya 5 | ⭐⭐⭐⭐ | Usanifu unaopendekezwa na msingi wa miundombinu; utekelezaji wa programu unahitajika | **Mchoro wa ndani** |

### Vilivyoangaziwa: Matukio Kamili ya Ujifunzaji
**Violezo vya kujifunzia vilivyopangwa kulingana na sura; hakiki hali ya kila mradi wa chanzo**

Hizi `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, na `contoso-chat` hazina zilikuwa **zimehifadhiwa kwenye kumbukumbu**
ilipoangaliwa tarehe 10 Desemba 2026. Viungo vilivyo hapa chini ni marejeleo ya kihistoria,
si mapendekezo ya usambazaji yanayodumishwa. Tumia
[programu za ndani](examples/README.md) au kiolezo kinachotumika ambacho mahitaji yake ya awali
umeyakagua. Hakuna kiolezo cha nje kilichothibitishwa kuwa tayari kwa uzalishaji hapa.

| Kiolezo | Sura ya Kujifunzia | Ugumu | Ujifunzaji Muhimu |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Sura ya 2 | ⭐ | Miundo msingi ya utumiaji wa AI |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Sura ya 2 | ⭐⭐ | Utekelezaji wa RAG kwa kutumia Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Sura ya 2 | ⭐⭐ | Soga inayotumia mawakala na majaribio ya tathmini mahususi kwa sampuli |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Sura ya 5 | ⭐⭐⭐ | Mfumo wa mawakala na uitaaji wa vitendaji |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Sura ya 8 | ⭐⭐⭐ | Uratibu wa AI wa kiwango cha biashara |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Sura ya 5 | ⭐⭐⭐⭐ | Usanifu wa mawakala wengi wenye mawakala wa Wateja na Orodha ya Bidhaa |

### Aina ya Kujifunza kwa Mifano

> **📌 Mifano ya Ndani dhidi ya Mifano ya Nje:**  
> **Mifano ya Ndani** (katika hazina hii) = Kagua README ya mfano ili kuona hali ya utekelezaji na mahitaji ya awali
> **Mifano ya Nje** (Sampuli za Azure) = Nakili kutoka kwenye hazina zilizounganishwa

#### Mifano ya Ndani (Tayari Kutumika)
- [**Suluhisho la Mawakala Wengi la Rejareja**](examples/retail-scenario.md) - Mchoro wa usanifu wenye kiunzi cha miundombinu cha ARM
  - Majukumu yanayopendekezwa ya mawakala wa Wateja na Orodha ya Bidhaa
  - Ufuatiliaji, tathmini na msimbo wa programu lazima vitekelezwe na kuthibitishwa
  - Kutoa rasilimali pekee hakutoi programu ya rejareja inayofanya kazi

#### Mifano ya Ndani - Programu za Kontena (Sura za 2-5)
**Mifano kamili ya utumiaji wa kontena katika hazina hii:**
- [**Mifano ya Programu za Kontena**](examples/container-app/README.md) - Mwongozo kamili wa utumiaji wa programu zilizowekwa kwenye kontena
  - [API Rahisi ya Flask](../../examples/container-app/simple-flask-api) - API ya msingi ya REST yenye kuongeza au kupunguza hadi sufuri
  - [Usanifu wa Huduma Ndogo](../../examples/container-app/microservices) - Sampuli ya mafunzo ya huduma mbili; uimarishaji wa matumizi ya uzalishaji ni kazi ya ziada
  - Miundo ya utumiaji ya Mwanzo wa Haraka, Uzalishaji na Kina
  - Mwongozo wa ufuatiliaji, usalama na uboreshaji wa gharama

#### Mifano ya Nje - Programu Rahisi (Sura za 1-2)
**Marejeleo ya kihistoria na mfano hai wa kontena (angalia hali kabla ya kutumia):**
- [Programu Rahisi ya Wavuti - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Miundo msingi ya utumiaji
- [Tovuti Tuli - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Utumiaji wa maudhui tuli
- [Programu ya Kontena - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - Utumiaji wa API ya REST

#### Mifano ya Nje - Muunganisho wa Hifadhidata (Sura za 3-4)  
- [Programu ya Hifadhidata - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Miundo ya muunganisho wa hifadhidata
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Mtiririko wa kazi wa data usiohitaji seva

#### Mifano ya Nje - Miundo ya Kina (Sura za 4-8)
- [Huduma Ndogo za Java](https://github.com/Azure-Samples/java-microservices-aca-lab) - Miundo ya usanifu wa huduma nyingi
- [Kazi za Container Apps](https://github.com/Azure-Samples/container-apps-jobs) - Uchakataji wa kazi za usuli  
- [Mtiririko wa Kazi wa ML wa Kiwango cha Biashara](https://github.com/Azure/mlops-v2) - Miundo ya marejeleo ya MLOps; si kiolezo cha AZD kinachoweza kutumika moja kwa moja

### Mikusanyiko ya Violezo vya Nje
- [**Matunzio Rasmi ya Violezo vya AZD**](https://azure.github.io/awesome-azd/) - Mkusanyiko ulioratibiwa wa violezo rasmi na vya jumuiya
- [**Violezo vya Azure Developer CLI**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Nyaraka za violezo za Microsoft Learn
- [**Saraka ya Mifano**](examples/README.md) - Mifano ya kujifunzia ya ndani yenye maelezo ya kina

---

## 📚 Nyenzo na Marejeleo ya Kujifunzia

### Marejeleo ya Haraka
- [**Karatasi ya Marejeleo ya Amri**](resources/cheat-sheet.md) - Amri muhimu za azd zilizopangwa kulingana na sura
- [**Faharasa**](resources/glossary.md) - Istilahi za Azure na azd  
- [**Maswali Yanayoulizwa Mara kwa Mara**](resources/faq.md) - Maswali ya kawaida yaliyopangwa kulingana na sura za mafunzo
- [**Mwongozo wa Kujifunzia**](resources/study-guide.md) - Mazoezi ya kina ya kujipima

### Warsha za Vitendo
- [**Maabara ya Warsha ya AI**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Fanya suluhisho zako za AI ziweze kutumika kupitia AZD (saa 2-3)
- [**Warsha Shirikishi**](workshop/README.md) - Mazoezi 8 ya hatua kwa hatua kwa kutumia MkDocs na GitHub Codespaces
  - Hufuata: Utangulizi → Uteuzi → Uthibitishaji → Uchambuzi wa Muundo → Usanidi → Ubinafsishaji → Kuondoa → Hitimisho

### Nyenzo za Nje za Kujifunzia
- [Nyaraka za Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Kituo cha Usanifu wa Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Kikokotoo cha Bei za Azure](https://azure.microsoft.com/pricing/calculator/)
- [Hali ya Azure](https://status.azure.com/)

### Ujuzi wa Mawakala wa AI kwa Kihariri Chako
- [**Ujuzi wa Microsoft Azure kwenye skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - Ujuzi 37 wa mawakala huria kuhusu Azure AI, Foundry, utumiaji, uchunguzi, uboreshaji wa gharama na mengineyo. Usakinishe katika GitHub Copilot, Cursor, Claude Code au wakala wowote unaotumika:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Mwongozo wa Haraka wa Utatuzi wa Matatizo

**Matatizo ya kawaida wanayokumbana nayo wanaoanza na suluhisho za haraka:**

<details>
<summary><strong>❌ "azd: amri haipatikani"</strong></summary>

```bash
# Install AZD first
# Windows (PowerShell):
winget install microsoft.azd

# macOS:
brew tap azure/azd && brew install azd

# Linux:
curl -fsSL https://aka.ms/install-azd.sh | bash

# Verify installation
azd version
```
</details>

<details>
<summary><strong>❌ "Hakuna usajili uliopatikana" au "Usajili haujawekwa"</strong></summary>

```bash
# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id-or-name>"

# Set for AZD environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# Verify
az account show
```
</details>

<details>
<summary><strong>❌ "InsufficientQuota" au "Kiwango kilichowekwa kimezidishwa"</strong></summary>

```bash
# Try different Azure region
azd env set AZURE_LOCATION "westus2"
azd up

# Or use smaller SKUs in development
# Edit infra/main.parameters.json:
{
  "sku": "B1"  // Instead of "P1V2"
}
```
</details>

<details>
<summary><strong>❌ "azd up" inashindwa katikati ya mchakato</strong></summary>

```bash
# Option 1: Inspect the error and retry after correcting its cause
azd show
azd up --debug

# Option 2: Just fix infrastructure
azd provision

# Option 3: Check detailed status
azd show

# Option 4: Check logs in Azure Monitor
azd monitor --logs
```
</details>

<details>
<summary><strong>❌ "Uthibitishaji umeshindwa" au "Tokeni imeisha muda wake"</strong></summary>

```bash
# Re-authenticate for AZD
azd auth logout
azd auth login

# Optional: refresh Azure CLI too if you are running az commands
az logout
az login

# Verify authentication
az account show
```
</details>

<details>
<summary><strong>❌ "Rasilimali tayari ipo" au migongano ya majina</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ Utumiaji wa kiolezo unachukua muda mrefu sana</strong></summary>

**Muda wa kawaida wa kusubiri:**
- Programu rahisi ya wavuti: dakika 5-10
- Programu yenye hifadhidata: dakika 10-15
- Programu za AI: dakika 15-25 (Utoaji wa OpenAI ni wa polepole)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ "Ruhusa imekataliwa" au "Imekatazwa"</strong></summary>

```bash
# Check your Azure role
az role assignment list --assignee $(az account show --query user.name -o tsv)

# You need at least "Contributor" role
# Ask your Azure admin to grant:
# - Contributor (for resources)
# - User Access Administrator (for role assignments)
```
</details>

<details>
<summary><strong>❌ Haiwezi kupata URL ya programu iliyotumiwa</strong></summary>

```bash
# Show all service endpoints
azd show

# Or open Azure Portal
azd monitor

# Check specific service
azd env get-values
# Look for *_URL variables
```
</details>

### 📚 Nyenzo Kamili za Utatuzi wa Matatizo

- **Mwongozo wa Matatizo ya Kawaida:** [Suluhisho za Kina](docs/chapter-07-troubleshooting/common-issues.md)
- **Matatizo Mahususi ya AI:** [Utatuzi wa Matatizo ya AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Mwongozo wa Utatuzi:** [Utatuzi wa Hatua kwa Hatua](docs/chapter-07-troubleshooting/debugging.md)
- **Pata Usaidizi:** [Discord ya Azure](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Kukamilisha Kozi na Uthibitishaji

### Kufuatilia Maendeleo
Fuatilia maendeleo yako ya kujifunza katika kila sura:

- [ ] **Sura ya 1**: Misingi na Mwanzo wa Haraka ✅
- [ ] **Sura ya 2**: Uendelezaji Unaotanguliza AI ✅  
- [ ] **Sura ya 3**: Usanidi na Uthibitishaji ✅
- [ ] **Sura ya 4**: Miundombinu kama Msimbo na Utumiaji ✅
- [ ] **Sura ya 5**: Suluhisho za AI za Mawakala Wengi ✅
- [ ] **Sura ya 6**: Uthibitishaji na Upangaji wa Kabla ya Utumiaji ✅
- [ ] **Sura ya 7**: Utatuzi wa Matatizo na Urekebishaji wa Hitilafu ✅
- [ ] **Sura ya 8**: Miundo ya Uzalishaji na Kiwango cha Biashara ✅

### Uthibitishaji wa Kujifunza
Baada ya kukamilisha kila sura, thibitisha maarifa yako kwa:
1. **Zoezi la Vitendo**: Kamilisha utumiaji wa vitendo wa sura hiyo
2. **Jaribio la Maarifa**: Pitia sehemu ya Maswali Yanayoulizwa Mara kwa Mara ya sura yako
3. **Majadiliano ya Jumuiya**: Shiriki uzoefu wako kwenye Discord ya Azure
4. **Sura Inayofuata**: Nenda kwenye kiwango kinachofuata cha ugumu

### Faida za Kukamilisha Kozi
Ukikamilisha sura zote, utakuwa na:
- **Uzoefu wa Uzalishaji**: Umetumia programu halisi za AI kwenye Azure
- **Ujuzi wa Kitaalamu**: Uwezo wa utumiaji ulio tayari kwa mazingira ya biashara  
- **Kutambuliwa na Jumuiya**: Mwanachama hai wa jumuiya ya watengenezaji wa Azure
- **Maendeleo ya Kazi**: Utaalamu unaohitajika wa AZD na utumiaji wa AI

---

## 🤝 Jumuiya na Usaidizi

### Pata Usaidizi na Msaada
- **Matatizo ya Kiufundi**: [Ripoti hitilafu na uombe vipengele](https://github.com/microsoft/azd-for-beginners/issues)
- **Maswali kuhusu Kujifunza**: [Jumuiya ya Microsoft Azure kwenye Discord](https://discord.gg/microsoft-azure) na [![Discord ya Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Usaidizi Mahususi wa AI**: Jiunge na [![Discord ya Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Nyaraka**: [Nyaraka rasmi za Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Maarifa ya Jumuiya kutoka Discord ya Microsoft Foundry

**Mada zinazojadiliwa na jumuiya:**
- Utumiaji wa huduma nyingi, usimamizi wa vitambulisho na utayari wa mazingira ya uzalishaji
- Violezo mahususi vya AI, miongozo ya utatuzi wa matatizo na mbinu bora

**Jiunge na jumuiya yetu ili:**
- Kushiriki uzoefu wako wa AZD + AI na kupata usaidizi
- Kupata ufikiaji wa mapitio ya mapema ya violezo vipya vya AI
- Kuchangia katika mbinu bora za utumiaji wa AI
- Kushawishi uundaji wa vipengele vijavyo vya AI + AZD

### Kuchangia katika Kozi
Tunakaribisha michango! Tafadhali soma [Mwongozo wa Kuchangia](CONTRIBUTING.md) kwa maelezo kuhusu:
- **Uboreshaji wa Maudhui**: Boresha sura na mifano iliyopo
- **Mifano Mipya**: Ongeza matukio na violezo vya matumizi halisi  
- **Tafsiri**: Saidia kudumisha usaidizi wa lugha nyingi
- **Ripoti za Hitilafu**: Boresha usahihi na uwazi
- **Viwango vya Jumuiya**: Fuata miongozo yetu ya jumuiya inayojumuisha wote

---

## 📄 Taarifa za Kozi

### Leseni
Mradi huu umepewa leseni chini ya MIT License - tazama faili ya [LICENSE](../../LICENSE) kwa maelezo.

### Nyenzo Zinazohusiana za Kujifunzia za Microsoft

Timu yetu hutengeneza kozi nyingine pana za kujifunzia:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j kwa Wanaoanza](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js kwa Wanaoanza](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain kwa Wanaoanza](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Mawakala
[![AZD kwa Wanaoanza](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI kwa Wanaoanza](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP kwa Wanaoanza](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Mawakala wa AI kwa Wanaoanza](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Mfululizo wa AI Zalishi
[![AI Zalishi kwa Wanaoanza](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI Zalishi (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![AI Zalishi (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![AI Zalishi (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Mafunzo ya Msingi
[![ML kwa Wanaoanza](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Sayansi ya Data kwa Wanaoanza](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI kwa Wanaoanza](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Usalama wa Mtandao kwa Wanaoanza](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Utengenezaji wa Wavuti kwa Wanaoanza](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT kwa Wanaoanza](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Utengenezaji wa XR kwa Wanaoanza](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Mfululizo wa Copilot
[![Copilot kwa Upangaji Programu Shirikishi wa AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot kwa C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Matukio ya Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Urambazaji wa Kozi

**🚀 Uko Tayari Kuanza Kujifunza?**

**Wanaoanza**: Anza na [Sura ya 1: Misingi na Kuanza Haraka](#-chapter-1-foundation--quick-start)  
**Wasanidi wa AI**: Nenda kwenye [Sura ya 2: Uendelezaji Unaotanguliza AI](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Wasanidi Wenye Uzoefu**: Anza na [Sura ya 3: Usanidi na Uthibitishaji](#️-chapter-3-configuration--authentication)

**Hatua Zifuatazo**: [Anza Sura ya 1 - Misingi ya AZD](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->