# AZD para sa mga Baguhan: Isang Nakaayos na Paglalakbay sa Pagkatuto

![AZD para sa mga baguhan](../../translated_images/tl/azdbeginners.5527441dd9f74068.webp) 

[![Mga tagasubaybay sa GitHub](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![Mga fork sa GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![Mga star sa GitHub](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Discord ng Azure](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Discord ng Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Mga Awtomatikong Salin (Palaging Napapanahon)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabe](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgariano](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Tsino (Pinasimple)](../zh-CN/README.md) | [Tsino (Tradisyonal, Hong Kong)](../zh-HK/README.md) | [Tsino (Tradisyonal, Macau)](../zh-MO/README.md) | [Tsino (Tradisyonal, Taiwan)](../zh-TW/README.md) | [Kroato](../hr/README.md) | [Tseko](../cs/README.md) | [Dano](../da/README.md) | [Olandes](../nl/README.md) | [Estoniano](../et/README.md) | [Pinlandes](../fi/README.md) | [Pranses](../fr/README.md) | [Aleman](../de/README.md) | [Griyego](../el/README.md) | [Hebreo](../he/README.md) | [Hindi](../hi/README.md) | [Hungaro](../hu/README.md) | [Indones](../id/README.md) | [Italyano](../it/README.md) | [Hapon](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreano](../ko/README.md) | [Lituano](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polako](../pl/README.md) | [Portuges (Brazil)](../pt-BR/README.md) | [Portuges (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romaniano](../ro/README.md) | [Ruso](../ru/README.md) | [Serbiano (Cyrillic)](../sr/README.md) | [Slovako](../sk/README.md) | [Slovenian](../sl/README.md) | [Espanyol](../es/README.md) | [Swahili](../sw/README.md) | [Suweko](../sv/README.md) | [Tagalog (Filipino)](./README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turko](../tr/README.md) | [Ukrainiano](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

> **Mas Gustong Mag-clone nang Lokal?**
>
> May mga salin sa mahigit 50 wika ang repositoryong ito, kaya mas malaki ang ida-download. Para mag-clone nang walang mga salin, gamitin ang sparse checkout:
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
> Makukuha mo rito ang lahat ng kailangan para matapos ang kurso, at mas mabilis ang pag-download.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Ano ang Bago Ngayon sa azd

> **Batayang bersyon para sa pagpapatunay ng mga sample (2026-12-10):** Ang pinakabagong matatag na pangunahing release ay
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> Binabago ng release na ito ang pagpapalit ng mga value sa kapaligiran upang mapanatili ang mga panipi, backslash,
> at mga bagong linya sa mga parameter ng Bicep/at Terraform. Dapat patakbuhin muli ng mga kasalukuyang pipeline
> `azd pipeline config` at suriin ang mga nagawang pagbabago. Nananatiling
> `azd infra generate` preview ang bagong suporta sa extension-provider **preview**.
> Tingnan ang [talaan ng pagpapatunay ng mga sample](examples/VALIDATION.md) para malaman kung ano talaga ang
> nasuri; hindi patunay ng matagumpay na pag-deploy sa cloud ang pagsusuri sa release.

### Ano ang kahulugan ng mga pagsusuri sa mga sample noong Disyembre para sa iyong pag-aaral

Magsimula sa [apat na sample ng lokal na application](examples/README.md), na may
napetsahang ebidensiya ng pagpapatunay gamit ang Azure. Matagumpay ding nasubukan ang imbentaryo ng tingian at mga tawag sa embedding,
ngunit hindi pa rin matuloy ang kumpletong pag-deploy ng tingian sa maraming rehiyon;
placeholder lang ang mga container nito, hindi gumaganang multi-agent application.

Nabubuo ang buong Bookworm [dev-container image](docs/chapter-01-foundation/dev-containers.md)
Nagkaproblema sa pampublikong PyPI TLS ang default na post-create sa validation network;
matagumpay na nakumpleto ang pag-setup gamit ang tahasang mirror na may beripikadong certificate. Sa sampung naka-pin na
panlabas na repository, 11 sa 20 pagsusuri sa build ng component ang nakumpleto/at siyam ang
nanatiling naka-block. Hindi pinatutunayan ng mga resultang ito ang mga panlabas na pag-deploy sa Azure.
Gamitin ang [gabay sa pag-aaral](resources/study-guide.md) para sa landas ng pagsasanay at ang
[talaan ng pagpapatunay](examples/VALIDATION.md) para sa eksaktong ebidensiya at mga limitasyon.

> 📌 **Update sa Foundry GA (2026-11-09):** Ang **`microsoft.foundry` 1.0 bundle ay pangkalahatang magagamit na**, na inanunsyo noong [Nobyembre 5, 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Gamitin ang **`azd >= 1.37.0`** at i-install ito gamit ang `azd ext install microsoft.foundry`. Sundin ang [gabay sa hosted agent](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) para sa pag-setup, lokal na pagsubok, at pag-deploy. Batay ang update na ito sa nailathalang gabay, hindi sa aktuwal na pag-deploy sa Azure; hindi nangangahulugan ang pagiging GA ng bundle na pangkalahatang magagamit na ang bawat opsyonal na feature, extension, o SDK.

Sinusuportahan ng Azure Developer CLI ang maraming uri ng application, kabilang ang mga web app, API, at AI agent, sa pamamagitan ng mga sinusuportahang host, template, at extension.

Narito ang kahulugan nito para sa iyo:

- **Isang GA bundle para sa pagbuo sa Foundry.** `microsoft.foundry` Nag-i-install ito ng pitong pangunahing extension, kabilang ang mga agent, project, at Agent Inspector. Magkakasamang nananatili ang code ng agent at mga setting ng pag-deploy nito sa `azure.yaml`.
- **Subukan nang lokal, saka i-deploy ang iyong code.** Gamitin ang `azd ai agent init --deploy-mode code`, `azd provision`, at `azd ai agent run` para suriin ang mga lokal na kahilingan at tugon. Pagkatapos, gamitin ang `azd deploy` para sa malayuang pagbuo sa Foundry, nang hindi bumubuo ng lokal na container.
- **Sukatin nang hiwalay ang kalidad.** I-install ang **`azure.ai.evaluations`** para sa `azd ai eval generate`, `init`, at `run start`; hindi ito kasama sa bundle. Panatilihin ang mga nirepasong dataset at rubric kasama ng iyong code. Dapat sundin ng mga lumang project ang [gabay sa paglilipat para sa pagsusuri at pag-optimize](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Muling gamitin ang configuration sa CI/at CD.** Matapos ang matagumpay na `azd up`, mag-configure ng pipeline gamit ang `azd pipeline config`. I-install ang bundle sa runner at panatilihin ang nabuong mga setting ng pagpapatotoo at kapaligiran.
- **Mas maayos na mga pangunahing gawain sa araw-araw.** Ginawang `azd init` idempotent (ligtas patakbuhin nang paulit-ulit), awtomatikong nilinis ang `azd auth login` mga lumang token, at nagdagdag ng magiliw na `azd tool` prompt sa unang pag-setup.
- **Hindi nagbago ang pangunahing workflow.** Nagde-deploy ka man ng todo app, microservice, o solusyong AI na maraming agent, pareho pa rin ang mga command.

> **Paalala para sa mga gumagamit ng Aspire:** Simple na lang ang tawag ng Microsoft sa produkto na **Aspire** (dating “.NET Aspire”). Hindi nagbago ang suporta ng azd para sa Aspire—pangalan lang ang na-update.

Kung nagamit mo na dati ang azd, natural na karagdagan ang suporta nito sa AI—hindi ito hiwalay na tool o advanced na kurso. Kung nagsisimula ka pa lang, matututuhan mo ang iisang workflow na gumagana para sa lahat.

---

## 🚀 Ano ang Azure Developer CLI (azd)?

**Ang Azure Developer CLI (azd)** ay isang command-line tool na madaling gamitin ng mga developer at nagpapadali sa pag-deploy ng mga application sa Azure. Sa halip na mano-manong gumawa at magkonekta ng dose-dosenang resource sa Azure, maaari mong i-deploy ang buong application sa iisang command.

### Ang Mahika ng `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

Nagbibigay ang template ng configuration ng application at imprastraktura. Kailangan pa rin sa matagumpay na pag-deploy ang mga sinusuportahang serbisyo,/mga modelo, sapat na quota at pahintulot, mga tamang input, at beripikasyon ng na-deploy na application. `azd up` hindi awtomatikong nangangahulugang ligtas, sumusunod sa mga regulasyon, o handa na para sa produksyon ang isang template.

---

## ❓ Azure Developer CLI laban sa Azure CLI: Ano ang Pagkakaiba?

Ito ang pinakakaraniwang tanong ng mga baguhan. Narito ang simpleng sagot:

| Feature | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Layunin** | Pamahalaan ang mga indibidwal na resource sa Azure | I-deploy ang mga kumpletong application |
| **Pokus** | Nakatuon sa imprastraktura | Nakatuon sa application |
| **Halimbawa** | `az webapp create --name myapp...` | `azd up` |
| **Hirap Aralin** | Kailangang alam ang mga serbisyo ng Azure | Kailangan lang alam ang app mo |
| **Pinakamainam Para sa** | DevOps, Imprastraktura | Mga Developer, Prototyping |

### Simpleng Paghahambing

- **Ang Azure CLI** ay parang pagkakaroon ng lahat ng kagamitang kailangan sa paggawa ng bahay—martilyo, lagari, pako. Kaya mong gumawa ng kahit ano, pero kailangan mong alam ang konstruksyon.
- **Ang Azure Developer CLI** ay parang pagkuha ng kontratista—ilalarawan mo ang gusto mo, at sila na ang bahala sa paggawa.

### Kailan Gagamitin ang Bawat Isa

| Sitwasyon | Gamitin Ito |
|----------|----------|
| “Gusto kong mabilis na i-deploy ang web app ko” | `azd up` |
| “Storage account lang ang kailangan kong gawin” | `az storage account create` |
| “Bumubuo ako ng kumpletong AI application” | `azd init --template azure-search-openai-demo` |
| “Kailangan kong i-debug ang isang partikular na resource sa Azure” | `az resource show` |
| “Gusto kong mag-deploy sa naka-configure kong production environment” | Suriin ang configuration, access, gastos, at mga kinakailangan sa pagpapatakbo bago `azd up --environment production` |

### Magkasama Silang Gumagana!

Magkahiwalay ang pagpapatotoo at configuration ng AZD at Azure CLI. Gamitin ang `azd auth login` para sa AZD, at `az login` kapag tahasang nangangailangan ng Azure CLI ang isang hook o diagnostic command. Maaari mong gamitin ang pareho:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Maghanap ng mga Template sa Awesome AZD

Huwag magsimula sa wala! **Ang Awesome AZD** ay koleksiyon ng komunidad ng mga template na handa nang i-deploy:

| Resource | Paglalarawan |
|----------|-------------|
| 🔗 [**Awesome AZD Gallery**](https://azure.github.io/awesome-azd/) | Mag-browse ng mahigit 200 template na may pag-deploy sa isang click |
| 🔗 [**Magsumite ng Template**](https://github.com/Azure/awesome-azd/issues) | Mag-ambag ng sarili mong template sa komunidad |
| 🔗 [**GitHub Repository**](https://github.com/Azure/awesome-azd) | Lagyan ng star at tuklasin ang source |

### Mga Sikat na AI Template mula sa Awesome AZD

Pumili ng isang template at ilagay ito sa sarili nitong walang-lamang direktoryo; mga alternatibo ang mga command sa ibaba. Ang nasa hulihang `.` ay nagsisimula sa direktoryong iyon.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Magsimula sa 3 Hakbang

Bago ka magsimula, tiyaking handa ang iyong machine para sa template na gusto mong i-deploy:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Kung bumagsak ang alinman sa mga kinakailangang pagsusuri, ayusin muna iyon bago magpatuloy sa mabilisang pagsisimula.

### Hakbang 1: I-install ang AZD (2 minuto)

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

### Hakbang 2: Magpatotoo para sa AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Kung hindi ka sigurado kung alin ang kailangan mo, sundin ang buong proseso ng pag-setup sa [Pag-install at Pag-setup](docs/chapter-01-foundation/installation.md#authentication-setup).

### Hakbang 3: I-deploy ang Iyong Unang App

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Inaasahan: HTTP 200 na may `"status": "healthy"`. Mensaheng kumpleto na ang deployment
lamang ay hindi patunay na gumagana ang application. Naka-archive na ang mas lumang `todo-nodejs-mongo`
template; gamitin ang pinapanatiling lokal na sample para sa mabilisang pagsisimulang ito.

### Maglinis (Huwag Kalimutan!)

```bash
# Review the resources before confirming their removal
azd down
```

Patakbuhin ang paglilinis mula sa napiling direktoryo ng sample at suriin ang eksaktong kapaligiran
at pangkat ng resource bago kumpirmahin. Tiyakin sa Azure na naalis na ang mga ito; ang pagsusumite ng
kahilingan sa pagtanggal ay hindi nangangahulugang kumpleto na ang pagtanggal. Kailangan ng sarili nilang pagsusuri sa paglilinis ang mga muling ginamit na Foundry resource at retail ARM
deployment [pagsusuri sa paglilinis](examples/README.md#cleanup).
Huwag isama ang mga kredensyal, pribadong account/mga identifier ng resource, at dump ng kapaligiran
sa mga commit, issue, at pull request.

---

## 📚 Paano Gamitin ang Kursong Ito

Dinisenyo ang kursong ito para sa **unti-unting pagkatuto** - magsimula sa antas na komportable ka at unti-unting sumulong:

| Karanasan Mo | Dito Magsimula |
|-----------------|------------|
| **Baguhan sa Azure** | [Kabanata 1: Mga Batayan](#-chapter-1-foundation--quick-start) |
| **Pamilyar sa Azure, bago sa AZD** | [Kabanata 1: Mga Batayan](#-chapter-1-foundation--quick-start) |
| **Gustong mag-deploy ng mga AI app** | [Kabanata 2: Pagbuo na Inuuna ang AI](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Gustong magsanay nang aktuwal** | [🎓 Interaktibong Workshop](workshop/README.md) - ginabayang lab na 3-4 na oras |
| **Kailangan ng mga pattern para sa production** | [Kabanata 8: Production at Enterprise](#-chapter-8-production--enterprise-patterns) |

### Mabilisang Pag-setup

1. **Gumawa ng Fork ng Repository na Ito**: [![Mga GitHub fork](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **I-clone Ito**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Humingi ng Tulong**: [Komunidad ng Azure Discord](https://discord.com/invite/ByRwuEEgH4)

> **Mas Gusto Mong Mag-clone nang Lokal?**

> May kasamang mahigit 50 pagsasalin sa iba’t ibang wika ang repositoryong ito, kaya mas malaki ang ida-download. Para mag-clone nang walang mga pagsasalin, gamitin ang sparse checkout:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Makukuha mo rito ang lahat ng kailangan para matapos ang kurso, at mas mabilis itong ida-download.


## Pangkalahatang-ideya ng Kurso

Husayin ang Azure Developer CLI (azd) sa pamamagitan ng mga organisadong kabanatang idinisenyo para sa unti-unting pagkatuto. **Espesyal na pokus sa pag-deploy ng mga AI application gamit ang integrasyon ng Microsoft Foundry.**

### Bakit Mahalaga ang Kursong Ito para sa mga Makabagong Developer

Karaniwang nangangailangan ng gabay ang mga developer na nagde-deploy ng AI workload tungkol sa:
- Masalimuot na arkitektura ng AI na gumagamit ng maraming serbisyo
- Mga pinakamahusay na kasanayan sa pag-deploy ng AI para sa production  
- Integrasyon at configuration ng serbisyo ng Azure AI
- Pag-optimize ng gastos para sa mga AI workload
- Pag-troubleshoot ng mga isyung partikular sa pag-deploy ng AI

### Mga Layunin sa Pagkatuto

Sa pagtatapos ng organisadong kursong ito, magagawa mong:
- **Husayin ang mga Batayan ng AZD**: Mga pangunahing konsepto, pag-install, at configuration
- **Mag-deploy ng mga AI Application**: Gamitin ang AZD kasama ng mga serbisyo ng Microsoft Foundry
- **Magpatupad ng Infrastructure as Code**: Pamahalaan ang mga Azure resource gamit ang mga Bicep template
- **Mag-troubleshoot ng mga Deployment**: Lutasin ang mga karaniwang isyu at i-debug ang mga problema
- **I-optimize para sa Production**: Seguridad, pag-scale, pagsubaybay, at pamamahala ng gastos
- **Bumuo ng mga Multi-Agent na Solusyon**: Mag-deploy ng masalimuot na arkitektura ng AI

## Bago Ka Magsimula: Mga Account, Access, at Palagay

Bago simulan ang Kabanata 1, tiyaking naihanda mo na ang mga sumusunod. Ipinapalagay sa mga hakbang sa pag-install sa bandang huli ng gabay na naasikaso na ang mga batayang ito.

- **Isang Azure subscription**: Maaari kang gumamit ng kasalukuyang subscription mula sa trabaho o ng sarili mong account, o gumawa ng [libreng trial](https://aka.ms/azurefreetrial) para makapagsimula.
- **Pahintulot na gumawa ng mga Azure resource**: Para sa karamihan ng mga ehersisyo, dapat ay mayroon kang kahit man lang **Contributor** access sa target na subscription o pangkat ng resource. Ipinapalagay din sa ilang kabanata na kaya mong gumawa ng mga pangkat ng resource, managed identity, at RBAC assignment.
- [**Isang GitHub account**](https://github.com): Kapaki-pakinabang ito para gumawa ng fork ng repository, subaybayan ang sarili mong mga pagbabago, at gumamit ng GitHub Codespaces para sa workshop.
- **Mga paunang kailangan para sa runtime ng template**: Nangangailangan ang ilang template ng mga lokal na tool gaya ng Node.js, Python, Java, o Docker. Patakbuhin ang validator ng pag-setup bago magsimula para malaman agad kung may kulang na tool.
- **Batayang kaalaman sa terminal**: Hindi mo kailangang maging eksperto, pero dapat ay komportable kang magpatakbo ng mga command gaya ng `git clone`, `azd auth login`, at `azd up`.

> **Paggamit ng enterprise subscription?**
> Kung pinamamahalaan ng administrator ang Azure environment mo, tiyakin nang maaga na kaya mong mag-deploy ng mga resource sa subscription o pangkat ng resource na gagamitin mo. Kung hindi, humingi ng sandbox subscription o Contributor access bago magsimula.

> **Bago sa Azure?**
> Magsimula sa sarili mong Azure trial o subscription na pay-as-you-go sa https://aka.ms/azurefreetrial para makumpleto mo ang mga ehersisyo mula simula hanggang dulo nang hindi naghihintay ng mga pag-apruba sa antas ng tenant.

## 🗺️ Mapa ng Kurso: Mabilisang Pag-navigate sa mga Kabanata

May nakalaang README ang bawat kabanata na naglalaman ng mga layunin sa pagkatuto, mabilisang pagsisimula, at mga ehersisyo:

| Kabanata | Paksa | Mga Aralin | Tagal | Antas ng Hirap |
|---------|-------|---------|----------|------------|
| **[Kab. 1: Mga Batayan](docs/chapter-01-foundation/README.md)** | Pagsisimula | [Mga Batayan ng AZD](docs/chapter-01-foundation/azd-basics.md) &#124; [Pag-install](docs/chapter-01-foundation/installation.md) &#124; [Unang Proyekto](docs/chapter-01-foundation/first-project.md) | 30-45 min | ⭐ |
| **[Kab. 2: Pagbuo ng AI](docs/chapter-02-ai-development/README.md)** | Mga App na Inuuna ang AI | [Integrasyon ng Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [Mga AI agent](docs/chapter-02-ai-development/agents.md) &#124; [Pag-deploy ng Modelo](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Workshop](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1-2 oras | ⭐⭐ |
| **[Kab. 3: Configuration](docs/chapter-03-configuration/README.md)** | Pagpapatotoo at Seguridad | [Configuration](docs/chapter-03-configuration/configuration.md) &#124; [Pagpapatotoo at Seguridad](docs/chapter-03-configuration/authsecurity.md) | 45-60 min | ⭐⭐ |
| **[Kab. 4: Infrastructure](docs/chapter-04-infrastructure/README.md)** | IaC at Deployment | [Gabay sa Deployment](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Paglalaan ng Resource](docs/chapter-04-infrastructure/provisioning.md) | 1-1.5 oras | ⭐⭐⭐ |
| **[Kab. 5: Multi-Agent](docs/chapter-05-multi-agent/README.md)** | Mga Solusyon sa AI Agent | [Sitwasyon sa Retail](examples/retail-scenario.md) &#124; [Mga Pattern ng Koordinasyon](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2-3 oras | ⭐⭐⭐⭐ |
| **[Kab. 6: Bago ang Deployment](docs/chapter-06-pre-deployment/README.md)** | Pagpaplano at Pagpapatunay | [Mga Pagsusuri Bago Magsimula](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Pagpaplano ng Kapasidad](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [Pagpili ng SKU](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 oras | ⭐⭐ |
| **[Kab. 7: Pag-troubleshoot](docs/chapter-07-troubleshooting/README.md)** | Pag-debug at Pag-aayos | [Mga Karaniwang Isyu](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Pag-debug](docs/chapter-07-troubleshooting/debugging.md) &#124; [Mga Isyu sa AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1-1.5 oras | ⭐⭐ |
| **[Kab. 8: Production](docs/chapter-08-production/README.md)** | Mga Pattern ng Enterprise | [Mga Kasanayan para sa Production](docs/chapter-08-production/production-ai-practices.md) | 2-3 oras | ⭐⭐⭐⭐ |
| **[🎓 Workshop](workshop/README.md)** | Praktikal na Lab | [Panimula](workshop/docs/instructions/0-Introduction.md) &#124; [Pagpili](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Pagpapatunay](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Pag-unawa sa mga Bahagi](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Configuration](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Pag-aangkop](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Pag-aalis](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Pagbubuod](workshop/docs/instructions/7-Wrap-up.md) | 3-4 oras | ⭐⭐ |

**Kabuuang Tagal ng Kurso:** ~10-14 na oras | **Pag-usad ng Kasanayan:** Baguhan → Handa para sa Production

---

## 📚 Mga Kabanata sa Pagkatuto

*Piliin ang landas ng pagkatuto batay sa antas ng iyong karanasan at mga layunin*

### 🚀 Kabanata 1: Mga Batayan at Mabilisang Pagsisimula
**Mga Paunang Kailangan**: Azure subscription, batayang kaalaman sa command line  
**Tagal**: 30-45 minuto  
**Antas ng Hirap**: ⭐

#### Mga Matututuhan Mo
- Pag-unawa sa mga batayang konsepto ng Azure Developer CLI
- Pag-install ng AZD sa iyong platform
- Ang una mong matagumpay na deployment

#### Mga Mapagkukunan sa Pagkatuto
- **🎯 Dito Magsimula**: [Ano ang Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Teorya**: [Mga Batayan ng AZD](docs/chapter-01-foundation/azd-basics.md) - Mga pangunahing konsepto at terminolohiya
- **⚙️ Pag-setup**: [Pag-install at Pag-setup](docs/chapter-01-foundation/installation.md) - Mga gabay para sa partikular na platform
- **🛠️ Praktikal na Pagsasanay**: [Ang Una Mong Proyekto](docs/chapter-01-foundation/first-project.md) - Sunod-sunod na tutorial
- **📋 Mabilisang Sanggunian**: [Mabilisang Gabay sa mga Command](resources/cheat-sheet.md)

#### Mga Praktikal na Ehersisyo
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 Kinalabasan ng Kabanata**: Matagumpay na mag-deploy ng simpleng web application sa Azure gamit ang AZD

**✅ Pagpapatunay ng Tagumpay:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 Oras na Kakailanganin:** 30-45 minuto  
**📈 Antas ng Kasanayan Pagkatapos:** Kayang mag-deploy ng mga batayang application nang mag-isa

---

### 🤖 Kabanata 2: Pagbuo na Inuuna ang AI (Inirerekomenda para sa mga AI Developer)
**Mga Paunang Kailangan**: Nakumpleto na ang Kabanata 1  
**Tagal**: 1-2 oras  
**Antas ng Hirap**: ⭐⭐

#### Mga Matututuhan Mo
- Integrasyon ng Microsoft Foundry sa AZD
- Pag-deploy ng mga application na pinapagana ng AI
- Pag-unawa sa mga configuration ng serbisyo ng AI

#### Mga Mapagkukunan sa Pagkatuto
- **🎯 Dito Magsimula**: [Integrasyon ng Microsoft Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 Mga AI Agent**: [Gabay sa mga AI Agent](docs/chapter-02-ai-development/agents.md) - Mag-deploy ng mga matatalinong agent gamit ang AZD
- **📖 Mga Pattern**: [Pag-deploy ng Modelo ng AI](docs/chapter-02-ai-development/ai-model-deployment.md) - Mag-deploy at mamahala ng mga modelo ng AI
- **🛠️ Workshop**: [Lab para sa AI Workshop](docs/chapter-02-ai-development/ai-workshop-lab.md) - Ihanda ang mga AI solution mo para sa AZD
- **🎥 Interaktibong Gabay**: [Mga Materyal ng Workshop](workshop/README.md) - Pagkatuto sa browser gamit ang MkDocs * Kapaligiran ng DevContainer
- **📋 Mga Template**: [Mga Template ng Microsoft Foundry](#featured-microsoft-foundry-templates)
- **📝 Mga Halimbawa**: [Mga Halimbawa ng AZD Deployment](examples/README.md)

#### Mga Praktikal na Ehersisyo
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Kinalabasan ng Kabanata**: Mag-deploy at mag-configure ng chat application na pinapagana ng AI at may kakayahang RAG

**✅ Pagpapatunay ng Tagumpay:**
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

**📊 Oras na Kakailanganin:** 1-2 oras  
**📈 Antas ng Kasanayan Pagkatapos:** Kayang mag-deploy ng mga AI application para sa pagkatuto at tukuyin ang mga karagdagang kinakailangan para maging handa sa production
**💰 Pag-unawa sa Gastos:** Unawain ang $80-150/buwanang gastos sa development, $300-3500/buwanang gastos sa production

#### 💰 Mga Pagsasaalang-alang sa Gastos ng mga AI Deployment

**Kapaligiran sa Development (Tinatayang $80-150/buwan):**
- Mga Modelo ng Microsoft Foundry (Pay-as-you-go): $0-50/buwan (batay sa paggamit ng token)
- AI Search (Basic na tier): $75/buwan
- Container Apps (Consumption): $0-20/buwan
- Storage (Standard): $1-5/buwan

**Kapaligiran sa Production (Tinatayang $300-3,500+/buwan):**
- Mga Modelo ng Microsoft Foundry (PTU para sa pare-parehong performance): $3,000+/buwan O Pay-as-you-go kapag mataas ang paggamit
- AI Search (Standard na tier): $250/buwan
- Container Apps (Dedicated): $50-100/buwan
- Application Insights: $5-50/buwan
- Storage (Premium): $10-50/buwan

**💡 Mga Tip sa Pag-optimize ng Gastos:**
- Suriin ang presyo ng model inference at mga credit na partikular sa account; walang pangkalahatang libreng allowance na 50,000 token kada buwan ang Azure OpenAI
- Patakbuhin ang `azd down` para magtanggal ng mga resource kapag hindi na kailangan, matapos suriin ang napiling kapaligiran
- Magsimula sa pagsingil batay sa paggamit; mag-upgrade lang sa PTU para sa production
- Gamitin ang `azd provision --preview` para siyasatin ang nakaplanong infrastructure, pagkatapos ay tantiyahin ang presyo ng mga resultang resource gamit ang Azure Pricing Calculator
- Paganahin ang auto-scaling: magbayad lang para sa aktuwal na paggamit

**Pagsubaybay sa Gastos:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Kabanata 3: Configuration at Pagpapatotoo
**Mga Paunang Kailangan**: Nakumpleto na ang Kabanata 1  
**Tagal**: 45-60 minuto  
**Antas ng pagiging kumplikado**: ⭐⭐

#### Mga Matututunan Mo
- Pag-configure at pamamahala ng mga kapaligiran
- Mga pinakamahusay na kasanayan sa pagpapatotoo at seguridad
- Pagpapangalan at pagsasaayos ng mga resource

#### Mga Mapagkukunan sa Pag-aaral
- **📖 Configuration**: [Gabay sa Configuration](docs/chapter-03-configuration/configuration.md) - Pagse-set up ng kapaligiran
- **🔐 Seguridad**: [Mga pattern ng pagpapatotoo at pinamamahalaang pagkakakilanlan](docs/chapter-03-configuration/authsecurity.md) - Mga pattern ng pagpapatotoo
- **📝 Mga Halimbawa**: [Halimbawa ng Database App](examples/database-app/README.md) - Mga Halimbawa ng AZD Database

#### Mga Praktikal na Ehersisyo
- Mag-configure ng maraming kapaligiran (dev, staging, prod)
- Mag-set up ng pagpapatotoo gamit ang pinamamahalaang pagkakakilanlan
- Magpatupad ng mga configuration na partikular sa kapaligiran

**💡 Kinalabasan ng Kabanata**: Pamahalaan ang maraming kapaligiran gamit ang wastong pagpapatotoo at seguridad

---

### 🏗️ Kabanata 4: Infrastructure as Code at Deployment
**Mga Kinakailangan**: Nakumpleto na ang Mga Kabanata 1–3  
**Tagal**: 1–1.5 oras  
**Antas ng pagiging kumplikado**: ⭐⭐⭐

#### Mga Matututunan Mo
- Mga advanced na pattern sa deployment
- Infrastructure as Code gamit ang Bicep
- Mga estratehiya sa paglalaan ng resource

#### Mga Mapagkukunan sa Pag-aaral
- **📖 Deployment**: [Gabay sa Deployment](docs/chapter-04-infrastructure/deployment-guide.md) - Mga kumpletong workflow
- **🏗️ Paglalaan**: [Paglalaan ng mga Resource](docs/chapter-04-infrastructure/provisioning.md) - Pamamahala ng mga Azure resource
- **📝 Mga Halimbawa**: [Halimbawa ng Container App](../../examples/container-app) - Mga deployment na naka-container

#### Mga Praktikal na Ehersisyo
- Gumawa ng mga custom na Bicep template
- Mag-deploy ng mga application na may maraming serbisyo
- Magpatupad ng mga estratehiya sa blue-green deployment

**💡 Kinalabasan ng Kabanata**: Mag-deploy ng mga komplikadong application na may maraming serbisyo gamit ang mga custom na template ng imprastraktura

---

### 🎯 Kabanata 5: Mga Multi-Agent AI Solution (Advanced)
**Mga Kinakailangan**: Nakumpleto na ang Mga Kabanata 1–2  
**Tagal**: 2–3 oras  
**Antas ng pagiging kumplikado**: ⭐⭐⭐⭐

#### Mga Matututunan Mo
- Mga pattern ng arkitekturang multi-agent
- Orkestra at koordinasyon ng mga agent
- Mga deployment ng AI na handa para sa produksyon

#### Mga Mapagkukunan sa Pag-aaral
- **🤖 Tampok na Disenyo**: [Multi-Agent Solution para sa Retail](examples/retail-scenario.md) - Blueprint ng arkitektura, hindi isang kumpletong application
- **🛠️ Mga ARM Template**: [Pakete ng ARM Template](../../examples/retail-multiagent-arm-template) - Balangkas ng imprastraktura; suriin ang mga kinakailangan at nawawalang bahagi ng application
- **📖 Arkitektura**: [Mga pattern ng koordinasyon ng multi-agent](docs/chapter-06-pre-deployment/coordination-patterns.md) - Mga pattern

#### Mga Praktikal na Ehersisyo
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Kinalabasan ng Kabanata**: Unawain ang disenyo ng multi-agent at tukuyin ang kinakailangang gawain sa implementasyon, pagpapatunay, at pagpapatakbo na lampas sa balangkas ng imprastraktura

---

### 🔍 Kabanata 6: Pagpapatunay at Pagpaplano Bago ang Deployment
**Mga Kinakailangan**: Nakumpleto na ang Kabanata 4  
**Tagal**: 1 oras  
**Antas ng pagiging kumplikado**: ⭐⭐

#### Mga Matututunan Mo
- Pagpaplano ng kapasidad at pagpapatunay ng mga resource
- Mga estratehiya sa pagpili ng SKU
- Mga pagsusuri bago ang deployment at automation

#### Mga Mapagkukunan sa Pag-aaral
- **📊 Pagpaplano**: [Pagpaplano ng Kapasidad](docs/chapter-06-pre-deployment/capacity-planning.md) - Pagpapatunay ng mga resource
- **💰 Pagpili**: [Pagpili ng SKU](docs/chapter-06-pre-deployment/sku-selection.md) - Mga pagpipiliang matipid
- **✅ Pagpapatunay**: [Mga Pagsusuri Bago ang Deployment](docs/chapter-06-pre-deployment/preflight-checks.md) - Mga automated na script

#### Mga Praktikal na Ehersisyo
- Patakbuhin ang mga script para sa pagpapatunay ng kapasidad
- I-optimize ang pagpili ng SKU upang makatipid
- Magpatupad ng mga automated na pagsusuri bago ang deployment

**💡 Kinalabasan ng Kabanata**: Patunayan at i-optimize ang mga deployment bago isagawa

---

### 🚨 Kabanata 7: Pag-troubleshoot at Pag-debug
**Mga Kinakailangan**: Nakumpleto na ang alinmang kabanata tungkol sa deployment  
**Tagal**: 1–1.5 oras  
**Antas ng pagiging kumplikado**: ⭐⭐

#### Mga Matututunan Mo
- Mga sistematikong paraan ng pag-debug
- Mga karaniwang problema at solusyon
- Pag-troubleshoot na partikular sa AI

#### Mga Mapagkukunan sa Pag-aaral
- **🔧 Mga Karaniwang Problema**: [Mga Karaniwang Problema](docs/chapter-07-troubleshooting/common-issues.md) - Mga FAQ at solusyon
- **🕵️ Pag-debug**: [Gabay sa Pag-debug](docs/chapter-07-troubleshooting/debugging.md) - Mga estratehiya, sunod-sunod na hakbang
- **🤖 Mga Problema sa AI**: [Pag-troubleshoot na Partikular sa AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Mga problema sa serbisyo ng AI

#### Mga Praktikal na Ehersisyo
- Suriin ang mga pagkabigo sa deployment
- Lutasin ang mga problema sa pagpapatotoo
- I-debug ang konektibidad ng serbisyo ng AI

**💡 Kinalabasan ng Kabanata**: Malayang suriin at lutasin ang mga karaniwang problema sa deployment

---

### 🏢 Kabanata 8: Mga Pattern para sa Produksyon at Enterprise
**Mga Kinakailangan**: Nakumpleto na ang Mga Kabanata 1–4  
**Tagal**: 2–3 oras  
**Antas ng pagiging kumplikado**: ⭐⭐⭐⭐

#### Mga Matututunan Mo
- Mga estratehiya sa deployment para sa produksyon
- Mga pattern ng seguridad para sa enterprise
- Pagsubaybay at pag-optimize ng gastos

#### Mga Mapagkukunan sa Pag-aaral
- **🏭 Produksyon**: [Mga Pinakamahusay na Kasanayan para sa AI sa Produksyon](docs/chapter-08-production/production-ai-practices.md) - Mga pattern para sa enterprise
- **📝 Mga Halimbawa**: [Halimbawa ng Microservices](../../examples/microservices) - Mga komplikadong arkitektura
- **📊 Pagsubaybay**: [Pagsasama ng Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - Pagsubaybay

#### Mga Praktikal na Ehersisyo
- Magpatupad ng mga pattern ng seguridad para sa enterprise
- Mag-set up ng komprehensibong pagsubaybay
- Mag-deploy sa produksyon nang may wastong pamamahala

**💡 Kinalabasan ng Kabanata**: Mag-deploy ng mga application na handa para sa enterprise at may ganap na kakayahan sa produksyon

---

## 🎓 Pangkalahatang-ideya ng Workshop: Praktikal na Karanasan sa Pag-aaral

> **⚠️ KALAGAYAN NG WORKSHOP: Kasalukuyang Binubuo**  
> Kasalukuyang binubuo at pinipino ang mga materyal ng workshop. Gumagana na ang mga pangunahing module, ngunit hindi pa kumpleto ang ilang advanced na seksyon. Aktibo kaming nagsisikap na kumpletuhin ang lahat ng nilalaman. [Subaybayan ang progreso →](workshop/README.md)

### Mga Interaktibong Materyal ng Workshop
**Komprehensibong praktikal na pag-aaral gamit ang mga tool sa browser at mga ginabayang ehersisyo**

Nagbibigay ang aming mga materyal ng workshop ng organisado at interaktibong karanasan sa pag-aaral na pandagdag sa kurikulum sa itaas na hinati-hati sa mga kabanata. Idinisenyo ang workshop para sa sariling bilis ng pag-aaral at mga sesyong pinangungunahan ng instruktor.

#### 🛠️ Mga Tampok ng Workshop
- **Interface na Nakabatay sa Browser**: Kumpletong workshop na pinapagana ng MkDocs, na may mga tampok sa paghahanap, pagkopya, at tema
- **Pagsasama sa GitHub Codespaces**: Pagse-set up ng kapaligiran sa pag-develop sa isang pindot
- **Organisadong Landas ng Pag-aaral**: Mga ginabayang ehersisyo sa 8 module (3–4 na oras sa kabuuan)
- **Pamamaraang Paunti-unting Umuunlad**: Pagkilala → Pagpili → Pagpapatunay → Pagsusuri sa Estruktura → Configuration → Pagpapasadya → Pag-aalis → Pagtatapos
- **Interaktibong Kapaligiran ng DevContainer**: Mga tool at dependency na paunang na-configure

#### 📚 Estruktura ng mga Module ng Workshop
Sinusunod ng workshop ang **pamamaraang paunti-unting umuunlad na may 8 module** na magdadala sa iyo mula sa pagtuklas hanggang sa kahusayan sa deployment:

| Module | Paksa | Mga Gagawin Mo | Tagal |
|--------|-------|----------------|----------|
| **0. Panimula** | Pangkalahatang-ideya ng Workshop | Unawain ang mga layunin sa pag-aaral, kinakailangan, at estruktura ng workshop | 15 minuto |
| **1. Pagpili** | Pagtuklas ng Template | Siyasatin ang mga AZD template at piliin ang tamang AI template para sa iyong sitwasyon | 20 minuto |
| **2. Pagpapatunay** | I-deploy at Tiyakin | I-deploy ang template gamit ang `azd up` at tiyaking gumagana ang imprastraktura | 30 minuto |
| **3. Pagsusuri sa Estruktura** | Unawain ang Estruktura | Gamitin ang GitHub Copilot upang siyasatin ang arkitektura ng template, mga Bicep file, at organisasyon ng code | 30 minuto |
| **4. Configuration** | Masusing Pag-aaral sa azure.yaml | Pahusayin ang kaalaman sa `azure.yaml` configuration, mga lifecycle hook, at mga environment variable | 30 minuto |
| **5. Pagpapasadya** | Iangkop sa Iyo | Paganahin ang AI Search, tracing, evaluation, at iangkop para sa iyong sitwasyon | 45 minuto |
| **6. Pag-aalis** | Paglilinis | Ligtas na alisin ang mga resource gamit ang `azd down --purge` | 15 minuto |
| **7. Pagtatapos** | Mga Susunod na Hakbang | Balikan ang mga nagawa at mahahalagang konsepto, at ipagpatuloy ang iyong paglalakbay sa pag-aaral | 15 minuto |

**Daloy ng Workshop:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Pagsisimula sa Workshop
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Mga Kinalabasan ng Pag-aaral sa Workshop
Matapos makumpleto ang workshop, magagawa ng mga kalahok na:
- **Mag-deploy ng mga AI Application na Handa para sa Produksyon**: Gamitin ang AZD kasama ng mga serbisyo ng Microsoft Foundry
- **Pahusayin ang Kaalaman sa mga Arkitekturang Multi-Agent**: Magpatupad ng mga koordinadong solusyon gamit ang mga AI agent
- **Magpatupad ng mga Pinakamahusay na Kasanayan sa Seguridad**: I-configure ang pagpapatotoo at kontrol sa pag-access
- **Mag-optimize para sa Lawak**: Magdisenyo ng mga deployment na matipid at mahusay ang pagganap
- **Mag-troubleshoot ng mga Deployment**: Malayang lutasin ang mga karaniwang problema

#### 📖 Mga Mapagkukunan ng Workshop
- **🎥 Interaktibong Gabay**: [Mga Materyal ng Workshop](workshop/README.md) - Kapaligiran sa pag-aaral na nakabatay sa browser
- **📋 Mga Tagubilin sa Bawat Module**:
  - [0. Panimula](workshop/docs/instructions/0-Introduction.md) - Pangkalahatang-ideya at mga layunin ng workshop
  - [1. Pagpili](workshop/docs/instructions/1-Select-AI-Template.md) - Maghanap at pumili ng mga AI template
  - [2. Pagpapatunay](workshop/docs/instructions/2-Validate-AI-Template.md) - I-deploy at tiyakin ang mga template
  - [3. Pagsusuri sa Estruktura](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Siyasatin ang arkitektura ng template
  - [4. Configuration](workshop/docs/instructions/4-Configure-AI-Template.md) - Pahusayin ang kaalaman sa azure.yaml
  - [5. Pagpapasadya](workshop/docs/instructions/5-Customize-AI-Template.md) - Iangkop para sa iyong sitwasyon
  - [6. Pag-aalis](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Linisin at alisin ang mga resource
  - [7. Pagtatapos](workshop/docs/instructions/7-Wrap-up.md) - Pagbabalik-aral at mga susunod na hakbang
- **🛠️ AI Workshop Lab**: [AI Workshop Lab](docs/chapter-02-ai-development/ai-workshop-lab.md) - Mga ehersisyong nakatuon sa AI
- **💡 Mabilisang Pagsisimula**: [Gabay sa Pagse-set Up ng Workshop](workshop/README.md#browser-based-guide) - Pag-configure ng kapaligiran

**Angkop para sa**: Pagsasanay sa korporasyon, mga kurso sa unibersidad, pag-aaral sa sariling bilis, at mga bootcamp para sa developer.

---

## 📖 Mas Malalim na Pag-aaral: Mga Kakayahan ng AZD

Bukod sa mga pangunahing kaalaman, nag-aalok ang AZD ng mahuhusay na tampok para sa mga deployment sa produksyon:

- **Mga deployment na nakabatay sa template** - Gumamit ng mga paunang binuong template para sa mga karaniwang pattern ng application
- **Infrastructure as Code** - Pamahalaan ang mga Azure resource gamit ang Bicep o Terraform  
- **Pinagsamang mga workflow** - Maayos na maglaan ng mga resource, mag-deploy, at sumubaybay sa mga application
- **Madaling gamitin ng mga developer** - In-optimize para sa pagiging produktibo at karanasan ng developer

### **AZD + Microsoft Foundry: Tamang-tama para sa mga AI Deployment**

**Bakit Gagamit ng AZD para sa mga AI Solution?** Tinutugunan ng AZD ang mga pangunahing hamong kinakaharap ng mga AI developer:

- **Mga Template na Handa para sa AI** - Mga paunang na-configure na template para sa Microsoft Foundry Models, Azure AI Services, at mga workload ng ML
- **Mga Ligtas na AI Deployment** - Mga nakapaloob na pattern ng seguridad para sa mga serbisyo ng AI, API key, at endpoint ng modelo  
- **Mga Pattern ng AI para sa Produksyon** - Mga pinakamahusay na kasanayan para sa mga deployment ng AI application na nasusukat at matipid
- **Mga AI Workflow na Mula Simula Hanggang Wakas** - Mula sa pagbuo ng modelo hanggang sa deployment sa produksyon, na may wastong pagsubaybay
- **Pag-optimize ng Gastos** - Matalinong paglalaan ng resource at mga estratehiya sa pag-scale para sa mga AI workload
- **Pagsasama sa Microsoft Foundry** - Maayos na koneksyon sa katalogo ng modelo at mga endpoint ng Microsoft Foundry

---

## 🎯 Aklatan ng mga Template at Halimbawa

### Tampok: Mga Template ng Microsoft Foundry
**Magsimula rito kung magde-deploy ka ng mga AI application!**

> **Paalala:** Ipinapakita ng mga template na ito ang iba't ibang pattern ng AI. Ang ilan ay mula sa mga panlabas na Azure Sample, at ang iba naman ay mga lokal na implementasyon.

| Template | Kabanata | Antas ng pagiging kumplikado | Mga Serbisyo | Uri |
|----------|---------|------------|----------|------|
| [**Magsimula sa AI chat**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Kabanata 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Panlabas |
| [**Magsimula sa mga AI agent**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Kabanata 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Panlabas |
| [**Demo ng Azure Search + OpenAI**](https://github.com/Azure-Samples/azure-search-openai-demo) | Kabanata 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (default) + Storage | Panlabas |
| [**Mabilisang Pagsisimula sa OpenAI Chat App**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Kabanata 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Panlabas |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Kabanata 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Panlabas |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Kabanata 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Panlabas |
| [**Multi-Agent Solution para sa Retail**](examples/retail-scenario.md) | Kabanata 5 | ⭐⭐⭐⭐ | Iminungkahing arkitektura at balangkas ng imprastraktura; kailangan ang implementasyon ng application | **Lokal na blueprint** |

### Tampok: Mga Kumpletong Sitwasyon sa Pag-aaral
**Mga template sa pag-aaral na iniugnay sa mga kabanata; tiyakin ang katayuan ng bawat upstream na proyekto**

Ang mga `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, at `contoso-chat` repository ay **na-archive**
noong sinuri noong Disyembre 10, 2026. Mga makasaysayang sanggunian ang mga link sa ibaba,
hindi mga rekomendasyon sa deployment na pinananatili. Gamitin ang
[mga lokal na application](examples/README.md) o isang aktibong template na ang mga kinakailangan ay
nasuri mo na. Walang panlabas na template rito ang sertipikadong handa para sa produksyon.

| Template | Kabanata sa Pag-aaral | Antas ng pagiging kumplikado | Pangunahing Aral |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Kabanata 2 | ⭐ | Mga pangunahing pattern ng AI deployment |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Kabanata 2 | ⭐⭐ | Pagpapatupad ng RAG gamit ang Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Kabanata 2 | ⭐⭐ | Chat na pinapagana ng mga agent at mga test ng pagsusuri na partikular sa sample |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Kabanata 5 | ⭐⭐⭐ | Framework ng agent at pagtawag ng function |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Kabanata 8 | ⭐⭐⭐ | Orkestrasyon ng enterprise AI |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Kabanata 5 | ⭐⭐⭐⭐ | Arkitektura ng maraming agent na may mga Customer at Inventory agent |

### Pag-aaral Gamit ang mga Halimbawa

> **📌 Mga Lokal kumpara sa Panlabas na Halimbawa:**  
> **Mga Lokal na Halimbawa** (sa repo na ito) = Suriin ang README ng halimbawa para sa katayuan ng pagpapatupad at mga paunang kailangan
> **Mga Panlabas na Halimbawa** (Mga Sample ng Azure) = I-clone mula sa mga naka-link na repository

#### Mga Lokal na Halimbawa (Handa Nang Gamitin)
- [**Solusyon ng Maraming Agent para sa Retail**](examples/retail-scenario.md) - Blueprint ng arkitektura na may scaffold ng imprastraktura ng ARM
  - Mga iminungkahing tungkulin ng Customer at Inventory agent
  - Kailangang ipatupad at beripikahin ang monitoring, pagsusuri, at application code
  - Hindi sapat ang paglalaan ng mga resource para makagawa ng gumaganang retail application

#### Mga Lokal na Halimbawa - Mga Container Application (Mga Kabanata 2-5)
**Mga komprehensibong halimbawa ng container deployment sa repository na ito:**
- [**Mga Halimbawa ng Container App**](examples/container-app/README.md) - Kumpletong gabay sa mga deployment na naka-container
  - [Simpleng Flask API](../../examples/container-app/simple-flask-api) - Pangunahing REST API na may scale-to-zero
  - [Arkitektura ng Microservices](../../examples/container-app/microservices) - Sample para sa pag-aaral na may dalawang serbisyo; kailangan pa ng karagdagang trabaho para maging handa sa production
  - Mga pattern ng deployment para sa mabilisang pagsisimula, production, at advanced na paggamit
  - Gabay sa monitoring, seguridad, at pag-optimize ng gastos

#### Mga Panlabas na Halimbawa - Mga Simpleng Application (Mga Kabanata 1-2)
**Mga dating sanggunian at isang aktibong halimbawa ng container (suriin ang katayuan bago gamitin):**
- [Simpleng Web App - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Mga pangunahing pattern ng deployment
- [Static na Website - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Deployment ng static na content
- [Container App - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - Deployment ng REST API

#### Mga Panlabas na Halimbawa - Integrasyon ng Database (Mga Kabanata 3-4)  
- [Database App - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Mga pattern ng koneksyon sa database
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Daloy ng data na walang server

#### Mga Panlabas na Halimbawa - Mga Advanced na Pattern (Mga Kabanata 4-8)
- [Mga Java Microservice](https://github.com/Azure-Samples/java-microservices-aca-lab) - Mga arkitekturang may maraming serbisyo
- [Mga Container Apps Job](https://github.com/Azure-Samples/container-apps-jobs) - Pagproseso sa background  
- [Enterprise ML Pipeline](https://github.com/Azure/mlops-v2) - Mga reference pattern ng MLOps; hindi ito AZD template na magagamit agad

### Mga Koleksiyon ng Panlabas na Template
- [**Opisyal na AZD Template Gallery**](https://azure.github.io/awesome-azd/) - Piniling koleksiyon ng mga opisyal at community template
- [**Mga Template ng Azure Developer CLI**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Dokumentasyon ng template sa Microsoft Learn
- [**Direktoryo ng mga Halimbawa**](examples/README.md) - Mga lokal na halimbawa para sa pag-aaral na may detalyadong paliwanag

---

## 📚 Mga Mapagkukunan at Sanggunian sa Pag-aaral

### Mga Mabilisang Sanggunian
- [**Cheat Sheet ng mga Command**](resources/cheat-sheet.md) - Mahahalagang azd command na inayos ayon sa kabanata
- [**Talasalitaan**](resources/glossary.md) - Mga terminolohiyang Azure at azd  
- [**Mga Madalas Itanong**](resources/faq.md) - Mga karaniwang tanong na inayos ayon sa kabanata ng pag-aaral
- [**Gabay sa Pag-aaral**](resources/study-guide.md) - Komprehensibong mga pagsasanay

### Mga Workshop na Praktikal
- [**AI Workshop Lab**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Gawing handa sa AZD deployment ang mga AI solution mo (2-3 oras)
- [**Interactive na Workshop**](workshop/README.md) - Mga ginabayang pagsasanay na may 8 module gamit ang MkDocs at GitHub Codespaces
  - Sinusunod ang: Panimula → Pagpili → Pagpapatunay → Pagsusuri ng Estruktura → Pag-configure → Pag-aangkop → Pag-aalis → Pagtatapos

### Mga Panlabas na Mapagkukunan sa Pag-aaral
- [Dokumentasyon ng Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Pricing Calculator](https://azure.microsoft.com/pricing/calculator/)
- [Katayuan ng Azure](https://status.azure.com/)

### Mga Kasanayan sa AI Agent para sa Iyong Editor
- [**Mga Kasanayan sa Microsoft Azure sa skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 bukas na kasanayan para sa agent na sumasaklaw sa Azure AI, Foundry, deployment, diagnostics, pag-optimize ng gastos, at marami pa. I-install ang mga ito sa GitHub Copilot, Cursor, Claude Code, o anumang sinusuportahang agent:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Mabilisang Gabay sa Pag-troubleshoot

**Mga karaniwang problemang nararanasan ng mga baguhan at agarang solusyon:**

<details>
<summary><strong>❌ "azd: command not found"</strong></summary>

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
<summary><strong>❌ "No subscription found" o "Subscription not set"</strong></summary>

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
<summary><strong>❌ "InsufficientQuota" o "Quota exceeded"</strong></summary>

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
<summary><strong>❌ "azd up" fails halfway through</strong></summary>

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
<summary><strong>❌ "Authentication failed" o "Token expired"</strong></summary>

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
<summary><strong>❌ "Resource already exists" o mga salungatan sa pangalan</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ Masyadong matagal ang pag-deploy ng template</strong></summary>

**Karaniwang mga oras ng paghihintay:**
- Simpleng web app: 5-10 minuto
- App na may database: 10-15 minuto
- Mga AI application: 15-25 minuto (Mabagal ang paglalaan ng OpenAI)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ "Permission denied" o "Forbidden"</strong></summary>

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
<summary><strong>❌ Hindi makita ang URL ng na-deploy na application</strong></summary>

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

### 📚 Buong Mga Mapagkukunan sa Pag-troubleshoot

- **Gabay sa mga Karaniwang Isyu:** [Mga Detalyadong Solusyon](docs/chapter-07-troubleshooting/common-issues.md)
- **Mga Isyung Partikular sa AI:** [Pag-troubleshoot ng AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Gabay sa Pag-debug:** [Pag-debug nang Sunod-sunod](docs/chapter-07-troubleshooting/debugging.md)
- **Humingi ng Tulong:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Pagtatapos ng Kurso at Sertipikasyon

### Pagsubaybay sa Pag-usad
Subaybayan ang pag-usad mo sa pag-aaral sa bawat kabanata:

- [ ] **Kabanata 1**: Mga Saligan at Mabilisang Pagsisimula ✅
- [ ] **Kabanata 2**: Pag-develop na AI ang Prayoridad ✅  
- [ ] **Kabanata 3**: Pag-configure at Pagpapatunay ng Pagkakakilanlan ✅
- [ ] **Kabanata 4**: Imprastraktura bilang Code at Deployment ✅
- [ ] **Kabanata 5**: Mga Solusyon sa AI na Maraming Agent ✅
- [ ] **Kabanata 6**: Pagpapatunay at Pagpaplano Bago ang Deployment ✅
- [ ] **Kabanata 7**: Pag-troubleshoot at Pag-debug ✅
- [ ] **Kabanata 8**: Mga Pattern para sa Production at Enterprise ✅

### Pagpapatunay ng Natutuhan
Pagkatapos makumpleto ang bawat kabanata, patunayan ang kaalaman mo sa pamamagitan ng:
1. **Praktikal na Pagsasanay**: Kumpletuhin ang praktikal na deployment ng kabanata
2. **Pagsusuri ng Kaalaman**: Balikan ang seksiyon ng mga Madalas Itanong para sa kabanata mo
3. **Talakayan sa Komunidad**: Ibahagi ang karanasan mo sa Azure Discord
4. **Susunod na Kabanata**: Lumipat sa susunod na antas ng pagiging kumplikado

### Mga Benepisyo ng Pagtatapos ng Kurso
Kapag nakumpleto mo na ang lahat ng kabanata, magkakaroon ka ng:
- **Karanasan sa Production**: Nag-deploy ng mga aktuwal na AI application sa Azure
- **Mga Propesyonal na Kasanayan**: Mga kakayahan sa deployment na handa para sa enterprise  
- **Pagkilala ng Komunidad**: Aktibong miyembro ng komunidad ng mga developer ng Azure
- **Pag-unlad sa Karera**: Kasanayan sa AZD at deployment ng AI na mataas ang demand

---

## 🤝 Komunidad at Suporta

### Humingi ng Tulong at Suporta
- **Mga Teknikal na Isyu**: [Mag-ulat ng mga bug at humiling ng mga feature](https://github.com/microsoft/azd-for-beginners/issues)
- **Mga Tanong sa Pag-aaral**: [Komunidad ng Microsoft Azure Discord](https://discord.gg/microsoft-azure) at [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Tulong na Partikular sa AI**: Sumali sa [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Dokumentasyon**: [Opisyal na dokumentasyon ng Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Mga Kaalaman ng Komunidad mula sa Microsoft Foundry Discord

**Mga paksang tinatalakay ng komunidad:**
- Mga deployment na may maraming serbisyo, pamamahala ng credential, at kahandaan sa production
- Mga template na partikular sa AI, gabay sa pag-troubleshoot, at pinakamahuhusay na kasanayan

**Sumali sa aming komunidad upang:**
- Ibahagi ang mga karanasan mo sa AZD + AI at humingi ng tulong
- Makakuha ng maagang preview ng mga bagong AI template
- Mag-ambag sa pinakamahuhusay na kasanayan sa deployment ng AI
- Makaimpluwensiya sa pagbuo ng mga feature sa hinaharap para sa AI + AZD

### Pag-aambag sa Kurso
Tinatanggap namin ang mga kontribusyon! Pakibasa ang aming [Gabay sa Pag-aambag](CONTRIBUTING.md) para sa mga detalye tungkol sa:
- **Mga Pagpapahusay sa Nilalaman**: Pagandahin ang mga kasalukuyang kabanata at halimbawa
- **Mga Bagong Halimbawa**: Magdagdag ng mga sitwasyon at template mula sa totoong buhay  
- **Pagsasalin**: Tumulong na panatilihin ang suporta sa maraming wika
- **Mga Ulat sa Bug**: Pagandahin ang katumpakan at kalinawan
- **Mga Pamantayan ng Komunidad**: Sundin ang aming mga alituntunin para sa inklusibong komunidad

---

## 📄 Impormasyon Tungkol sa Kurso

### Lisensiya
Lisensiyado ang proyektong ito sa ilalim ng MIT License - tingnan ang [LICENSE](../../LICENSE) file para sa mga detalye.

### Mga Kaugnay na Mapagkukunan sa Pag-aaral ng Microsoft

Gumagawa ang aming team ng iba pang komprehensibong kurso sa pag-aaral:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j para sa mga Baguhan](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js para sa mga Baguhan](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain para sa mga Baguhan](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Mga Agent
[![AZD para sa mga Baguhan](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI para sa mga Baguhan](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP para sa mga Baguhan](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Mga AI Agent para sa mga Baguhan](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serye ng Generative AI
[![Generative AI para sa mga Baguhan](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generative AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generative AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generative AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Pangunahing Pag-aaral
[![ML para sa mga Baguhan](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Data Science para sa mga Baguhan](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI para sa mga Baguhan](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cybersecurity para sa mga Baguhan](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Web Development para sa mga Baguhan](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT para sa mga Baguhan](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Pag-develop ng XR para sa mga Baguhan](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serye ng Copilot
[![Copilot para sa AI Paired Programming](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot para sa C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Pakikipagsapalaran sa Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Nabigasyon sa Kurso

**🚀 Handa ka na bang magsimulang matuto?**

**Mga Nagsisimula**: Magsimula sa [Kabanata 1: Mga Pundasyon at Mabilisang Pagsisimula](#-chapter-1-foundation--quick-start)  
**Mga Developer ng AI**: Pumunta sa [Kabanata 2: Pag-develop na AI-First](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Mga Sanay na Developer**: Magsimula sa [Kabanata 3: Pag-configure at Pagpapatunay ng Pagkakakilanlan](#️-chapter-3-configuration--authentication)

**Mga Susunod na Hakbang**: [Simulan ang Kabanata 1 - Mga Batayan ng AZD](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->