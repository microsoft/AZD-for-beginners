# Talaan ng mga pagbabago - AZD For Beginners

## Panimula

Itinatala sa changelog na ito ang lahat ng mahahalagang pagbabago, update, at pagpapahusay sa repositoryo ng AZD For Beginners. Sinusunod namin ang mga prinsipyo ng semantic versioning at pinananatili ang talaang ito upang matulungan ang mga user na maunawaan ang mga pagkakaiba sa pagitan ng mga bersyon.

## Mga Layunin sa Pagkatuto

Sa pagsusuri sa changelog na ito, magagawa mong:
- Manatiling may alam tungkol sa mga bagong feature at idinagdag na content
- Maunawaan ang mga pagpapahusay sa kasalukuyang dokumentasyon
- Subaybayan ang mga pag-aayos ng bug at pagwawasto upang matiyak ang katumpakan
- Subaybayan ang pag-unlad ng mga materyales sa pag-aaral sa paglipas ng panahon

## Mga Kinalabasan sa Pagkatuto

Pagkatapos suriin ang mga entry sa changelog, magagawa mong:
- Tukuyin ang bagong content at mga mapagkukunang magagamit sa pag-aaral
- Maunawaan kung aling mga seksyon ang na-update o napahusay
- Planuhin ang iyong landas sa pag-aaral batay sa pinakabagong mga materyales
- Magbigay ng feedback at mungkahi para sa mga pagpapahusay sa hinaharap

## Kasaysayan ng mga Bersyon

### [Unreleased] - 2026-12-10

#### Modernisasyon at pagberipika ng mga sample
- Itinala ang azd **1.40.2**, mga kasalukuyang dependency ng lokal na application, at ang pagkakaiba ng kasalukuyang core release at ng minimum na bersyon ng Foundry bundle.
- Modernisado ang apat na lokal na application at bineripika ang dokumentadong gawi ng mga ito na nakabatay sa Azure: Flask CRUD, gateway/mga kahilingan sa produkto at magkakaugnay na telemetry, pagpapatuloy ng datos sa SQL gamit ang tamang managed identity, at chat na walang password na may kasaysayan ng pag-uusap.
- Itinama ang modelo ng retail/bersyon/mga default ng SKU at nagdagdag ng synthetic na Entra-based na inference checker na may mga pananggalang para sa nakumpletong tugon, eksaktong sagot, hugis ng embedding, redirect, at pribadong error. Tumatakbo ang labing-isang regression test ng retail nang walang Azure credentials sa documentation CI.
- Binubuo ang kumpletong Bookworm dev-container features image at itinama ang mga problema sa Docker feature, opsyonal na pag-install ng Node package, at pag-package ng Azure CLI.
- Naka-pin ang sampung external na repositoryo at naidokumento ang kinalabasan ng lahat ng 20 component: apat na image, dalawang C# pag-compile ng API at limang pagsusuri sa build ng Java module/ang natapos; siyam na unit ang nananatiling naka-block.

#### Dokumentasyon at landas sa pag-aaral
- Iniugnay ang [talaan ng beripikasyon ng sample](examples/VALIDATION.md) mula sa kurso at mga entry point ng kabanata, at pinaghiwalay ang mga makasaysayang pagsusuri sa kabanata mula sa mga bagong isinagawang pagsusuri sa sample.
- Na-update ang [gabay sa pag-aaral](resources/study-guide.md) at mga mabilisang pagsisimula para sa baguhan upang gamitin ang pinananatiling Flask sample sa halip na mga naka-archive na todo template.
- Pinag-iba ang mga lokal na application na maaaring patakbuhin, mga placeholder ng retail, mga build ng external na source, model inference, at gawaing paghahanda para sa produksyon.
- Idinokumento ang limang magkakahiwalay na plano sa external deployment, mga input na synthetic lamang, authentication na walang password, at tahasang pagtatalaga ng responsibilidad sa paglilinis.

#### Mga Limitasyon at Privacy
- Nananatiling naka-block ang buong provisioning ng retail sa maraming rehiyon dahil sa kapasidad ng serbisyo at restriksiyon sa provisioning sa panig ng serbisyo. Ang matagumpay na inventory/embedding inference ay hindi nagpapatunay na gumagana ang buong retail application.
- Nagkaroon ng mga pampublikong PyPI TLS failure ang default na post-create ng dev container; nagtagumpay ang tahasang daan sa mirror na beripikado ang certificate. Hindi sinubukan ang runtime ng privileged Docker-in-Docker at ang interactive na pagsisimula ng Codespaces.
- Gumamit ang mga external build check ng malinis at pampublikong source, at tahasang nilagyan ng label ang mga alternatibong pampublikong transportasyon ng package; walang ginamit na external cloud deployment, pribadong data, nakaimbak na API key, o password.
- Hindi isinama sa mga pampublikong talaan ang mga pribadong account/identifier ng resource, halaga ng endpoint, environment dump, token, output ng modelo, at vector. Nananatiling makasaysayan ang mga naka-archive na sanggunian at mas lumang entry sa changelog, hindi mga kasalukuyang rekomendasyon sa deployment.
- Kumpleto na ang hiwalay na inaprubahang paglilinis ng retail, at tahasang bineripika ang kawalan ng resource group. Nananatili at pinananatili ang nakatalagang chat Foundry group; wala na ang mga orihinal na pansamantalang group at ang hindi nagamit na fallback group. Walang muling isinumiteng kahilingan sa pagtanggal at walang tinanggal na hindi kaugnay na resource o isinagawang soft-delete purge.

### [v3.25.0] - 2026-11-09

#### Pangkalahatang magagamit na ngayon ang Microsoft Foundry extension 1.0

Ang `microsoft.foundry` 1.0 bundle ay **live na at pangkalahatang magagamit**, gaya ng inanunsyo noong [Nobyembre 5, 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Itinuturo na ngayon ng kurso ang inilabas na GA workflow, hindi ang paparating na release. Magsimula sa AZD **1.37.0 o mas bago** at `azd ext install microsoft.foundry`.

#### Magagamit sa update ng kursong ito
- Ginagamit ng gabay sa Ingles ang GA bundle bilang default na paraan ng pag-install at ipinapaliwanag ang pitong core extension na may magkakahiwalay na bersyon.
- Saklaw ng [walkthrough ng hosted agent](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) ang upstream na Python Agent Framework Responses API sample, kasalukuyang uv, Python 3.13+, pagpili ng bago/at kasalukuyang proyekto, muling paggamit ng modelo, at pagsusuri sa `azure.yaml`.
- Saklaw ng workflow mula lokal hanggang cloud ang pagsubok sa Agent Inspector, mga gastos sa model call na nakabatay sa Azure, remote code build, tinawag na deployment, cloud tracing, preview ng deployment, log, at diagnostic.
- Saklaw ng hiwalay na gabay sa pagsusuri ang paggawa at pagsusuri ng mga dataset/rubric, pag-configure ng pinangalanang pagsusuri, pagpaparehistro ng mga asset, at pagsisiyasat sa mga resulta. Ang mas lumang mga tagubilin sa pagsusuri/at pag-optimize ay kasaysayan ng migrasyon, hindi ang batayan ng kasalukuyang release.
- Foundry CI/Kasama sa gabay sa CD ang pag-install ng extension sa runner, deployment na may authentication, mga asset ng pagsusuri/access, at tahasang gate ng kalidad.
- Pinag-iiba ng gabay sa paglilinis ang mga bagong likhang Foundry project sa mga muling ginamit. Nag-uugnay ang workshop sa hiwalay na GA exercise nang hindi pinapalitan ang mga test na partikular sa sample nito.
- Sumasalamin sa GA workflow ang nabigasyon ng kurso, mga layunin sa pag-aaral, mga paunang kailangan sa pag-setup, cheat sheet, FAQ, at gabay sa pag-aaral. Hindi manu-manong ine-edit ang mga nabuong salin.

#### Saklaw ng pagsusuri
- Batay sa anunsyo ng GA, naka-link na gabay sa Microsoft Learn, at upstream sample configuration. Walang isinagawang live na Azure provisioning, deployment, model invocation, o pagsusuri.
- Hindi nangangahulugan ang GA ng bundle na GA na rin ang bawat opsyonal na feature, hiwalay na extension, o SDK, at hindi rin nito pinatutunayang handa sa produksyon ang mga halimbawa.

### [v3.24.0]- 2026-11-04

#### Inayos
- Inayos ang nabigasyon ng kurso sa Ingles, mga path ng inilipat na pahina, nawawalang anchor, at lumang external na sanggunian, kabilang ang link ng Kabanata 2 patungo sa gabay sa production AI.
- Sinuri ang kasalukuyang gabay ayon sa inilathalang AZD 1.37.2, agents 1.0.0-beta.23, at evaluations 1.0.0-beta.2. Idinokumento ang hiwalay na `azd ai eval` workflow at migrasyon ng configuration para sa pag-optimize.
- Itinama ang mga hindi suportadong CLI flag, hangganan ng authentication, gabay sa plaintext na environment/at lihim, mga update sa imprastraktura, configuration ng modelo, at mga halimbawa ng mapanirang pagbawi.
- In-update ang workshop ayon sa kasalukuyang AI Agents sample, kabilang ang mga aktuwal na hook, input sa configuration, pagsusuri ng evaluation, entry point ng red-teaming, at observability.
- Itinama ang mga pahayag tungkol sa implementasyon ng halimbawa at inayos ang kaugnay na application/at imprastraktura/mga isyu sa configuration. Tahasang pinag-iba ang materyal tungkol sa retail architecture sa isang ganap na gumaganang application.
- Ibinalik ang matrix ng mga wika sa CodeQL, pinili ang suportadong Node.js 24 para sa dev container, at tiniyak na iuulat ng mga validator sa setup ang mga nabigong utos ng bersyon.

#### Idinagdag ang
- English-only na offline na link/anchor checker, regression test, at workflow ng dokumentasyon na bumubuo rin sa workshop sa strict mode. Hindi isinasama ang mga nabuong salin at isinaling larawan.

#### Saklaw ng beripikasyon
- Hindi pinatutunayan ng mga pagsusuri sa source, syntax, configuration, lokal na gawi, at network link ang live na kakayahang i-deploy sa Azure, quota, RBAC, availability ng modelo sa rehiyon, pagsingil, pagsunod sa seguridad, o kahandaan sa produksyon.
- Mga makasaysayang tala ang mga mas lumang entry sa ibaba, hindi kasalukuyang tagubilin sa command o release.

### [v3.23.0] - 2026-07-13

#### Pag-update ng Bersyon ng AZD 1.27.1
**Muling bineripika sa bersyong ito ang kurso ayon sa `azd` `1.27.1` (pinakabagong stable release noong Hulyo 2026) at kasalukuyang preview AI agent extension `azure.ai.agents` `1.0.0-beta.5`, kaya na-update ang lahat ng banner na nagsasaad ng "validated against" kasunod ng mga release na 1.26.0, 1.27.0, at 1.27.1.**

#### Mga Pagbabago
- **✅ Na-update ang batayan ng beripikasyon** mula `azd 1.25.6` (Hunyo 2026) patungong `azd 1.27.1` (Hulyo 2026) sa root README, lahat ng README ng kabanata, aralin tungkol sa dev container sa Kabanata 1 (kabilang ang mga halimbawang may naka-pin na bersyon), aralin tungkol sa mga custom template sa Kabanata 4, aralin tungkol sa multi-agent sa Kabanata 5, at mga dokumento ng workshop
- **🤖 Na-update ang batayan ng Kabanata 2** mula `azd 1.23.12` (Marso 2026) patungong `azd 1.27.1` sa `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`, at `microsoft-foundry-integration.md`na-update ang mga petsa sa tala ng beripikasyon sa 2026-07-13
- **🧩 In-upgrade ang AI agent extension** mula `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` sa kasalukuyang `1.0.0-beta.5` release sa README ng Kabanata 2 at `agents.md`
- **🧪 Halimbawa ng beripikasyon ng workshop** (`azd version` output) na-update sa `1.27.1`

#### Mga tala tungkol sa mahahalagang azd release (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Suporta sa Go para sa Azure Functions sa Flex Consumption, `azd config sub-filter` mga filter ng subscription para sa bawat tenant, mga extension bundle na nakapag-iisa (`azd x pack --bundle`), at `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Pagmomodelo ng mga proyekto sa Azure AI Foundry/agents nang direkta sa `azure.yaml` (walang Bicep/walang Terraform init), suporta sa container deployment para sa App Service (`host: appservice` + `language: docker`), direktang `-s/--source` para sa `azd extension` mga command, at `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` flag para sa `azd extension install`, hindi isinama bilang default sa catalog ang mga hindi na ginagamit na modelo/mga prompt para sa quota bilang default, at ilang pag-aayos ng bug

#### Mga Na-update na File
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

#### Pagpuno sa mga Kakulangan para sa Baguhan #2: Paggawa ng Template, Dev Container, Pulumi, Azure DevOps, Service Principal, at Iba Pa
**Isinasara ng bersyong ito ang natitirang mga kakulangan sa antas-intermedyo na natukoy ng pagsusuri ng azd-coverage: kung paano gumawa at maglathala ng sarili mong template, mga reproducible na kapaligiran ng dev container/at Codespaces, Pulumi infrastructure provider, walkthrough ng Azure DevOps CI/at CD, authentication gamit ang service principal, gabay sa pagpili ng host (AKS/Spring Apps), `azd restore`/`azd package` mga paliwanag, paghawak ng error sa hook, at mga kagawian para sa kapaligirang/pinaghahatian ng team.**

#### Idinagdag
- **🧱 Bagong aralin sa Kabanata 4** `docs/chapter-04-infrastructure/custom-templates.md` — paggawa ng sarili mong azd template: kinakailangang istruktura (`azure.yaml`, `infra/`, `src/`), ang `metadata.template` field, paglalagay ng parameter sa imprastraktura gamit ang `uniqueString()` resource token at `azd-env-name` tag, lokal na pagsubok gamit ang `azd init --template <local-path>`, paglalathala sa GitHub, at pagsusumite sa Awesome AZD gallery
- **📦 Bagong aralin sa Kabanata 1** `docs/chapter-01-foundation/dev-containers.md` — mga reproducible na azd environment gamit ang Dev Containers at GitHub Codespaces: isang minimum na `.devcontainer/devcontainer.json` gamit ang opisyal na `ghcr.io/azure/azure-dev/azd` feature, mga feature na partikular sa wika, `docker-in-docker` para sa mga container host, at `azd auth login --use-device-code` para sa remote na pag-sign in
- **🧩 Pulumi sa azd** seksyon sa `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, layout ng Pulumi folder, mga stack na naka-map sa azd environment, mga kinakailangang output/paglalagay ng tag, at kaparehong `azd up` / `azd down` workflow
- **🎯 Gabay sa pagpili ng host** sa `docs/chapter-04-infrastructure/provisioning.md` — paghahambing na madaling maunawaan ng baguhan sa `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`, at `springapp`, kasama ang gabay kung kailan pipiliin ang AKS o Azure Spring Apps
- **🛠️ Walkthrough ng Azure DevOps CI/at CD** sa `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, service connection na may workload identity federation (OIDC), ang nabuong `azure-dev.yml`, at pag-setup ng variable group
- **🔑 Mga Service Principal (Pattern 4)** idinagdag sa `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, hindi interactive na `azd auth login` gamit ang client secret kumpara sa federated/mga kredensyal ng OIDC, kung kailan gagamitin ang mga ito, at ligtas na pag-iimbak ng kredensyal
- **🪝 Paghawak ng error sa hook** subsection sa `docs/chapter-04-infrastructure/deployment-guide.md` — mga exit code at `set -e`, `continueOnError`, hiwa-hiwalay na pagsubok sa mga hook gamit ang `azd hooks run`, mga shell na partikular sa OS, at `--debug`
- **👥 Mga / kapaligirang pinaghahatian** seksyon sa `docs/chapter-03-configuration/configuration.md` — kung ano ang nasa `.azure/`, ano ang dapat idagdag sa gitignore, mga environment ng bawat developer, `azd env list`/`select`, at pagbibigay ng mga halaga ng environment sa CI/at CD
- **🧰 `azd restore` at pinalawak na `azd package`** mga paliwanag sa `resources/cheat-sheet.md` — pagpapanumbalik ng mga dependency at pagbuo ng artifact na handa nang i-deploy nang hindi ito dini-deploy

#### Binago
- **🧭 Talahanayan ng mga aralin sa Kabanata 4** na-update upang maisama ang bagong araling "Pagbuo ng Sarili Mong Template" (Aralin 3)
- **🧭 Talahanayan ng mga aralin sa Kabanata 1** na-update upang maisama ang bagong araling "Dev Containers at Codespaces" (Aralin 5); pinag-ugnay ang mga footer ng nabigasyon sa pagitan ng `bring-your-own-app.md` at `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Pagsagot sa mga Kakulangan ng Baguhan: Praktikal na Aralin sa Maraming Agent, "Gamitin ang Sarili Mong App," Terraform, at CI/CD Walkthrough
**Tinutugunan ng bersiyong ito ang pinakamalalaking kakulangan para sa isang kumpletong gabay para sa mga baguhan, sa pamamagitan ng pagdaragdag ng dalawang bagong praktikal na aralin (isang walkthrough ng maraming agent na handa nang i-deploy at pagdaragdag ng azd sa isang umiiral nang app), isang panimulang pagpapakilala sa hooks para sa mga baguhan, isang seksiyon tungkol sa Terraform kasama ng azd, isang sunud-sunod na walkthrough ng GitHub Actions pipeline, isang paliwanag tungkol sa mga bagong preview extension, at isang tahasang checklist para sa pagberipika ng deployment.**

#### Idinagdag
- **🤝 Bagong aralin sa Kabanata 5** `docs/chapter-05-multi-agent/multi-agent-basics.md` — isang ganap na praktikal na walkthrough ng dalawang agent na handa nang i-deploy (orchestrator + mga espesyalista) gamit ang isang aktuwal na template (`contoso-creative-writer`), na tumatalakay kung kailan gagamit ng maraming agent, sa `azd up` workflow, pag-unawa sa mga na-deploy na resource, pagsubaybay sa pagitan ng mga agent, pag-aangkop, at paglilinis
- **📦 Bagong aralin sa Kabanata 1** `docs/chapter-01-foundation/bring-your-own-app.md` — kung paano magdagdag ng azd sa isang umiiral na proyekto gamit ang `azd init` ("gamitin ang code sa kasalukuyang direktoryo"), pag-unawa sa `azure.yaml` at `infra/`, `azd infra generate`, pagtukoy sa host, at pag-deploy gamit ang `azd up`
- **🌐 seksiyon tungkol sa Terraform kasama ng azd** idinagdag sa `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` config, `.tf` istruktura ng folder, mga kinakailangang `AZURE_*` output at `azd-env-name` paglalagay ng tag, at kaparehong `azd up` / `azd down` workflow (tinutugunan nito ang kakulangang nagsasabing suportado ang Terraform ngunit Bicep lang ang ipinakita)
- **⚙️ Sunud-sunod na walkthrough ng GitHub Actions** sa `docs/chapter-08-production/production-ai-practices.md` — mula sa GitHub repo hanggang sa mga awtomatikong deployment: `azd pipeline config`, mga federated credential na OIDC (walang nakaimbak na secret), ang nabuong `azure-dev.yml`, at gabay tungkol sa mga secret kumpara sa mga variable
- **🪝 Panimulang pagpapakilala para sa mga baguhang "Bago ka lang ba sa hooks?"** sa `docs/chapter-04-infrastructure/deployment-guide.md` — kung ano ang hook, talahanayan ng mga yugto ng hook, isang payak na unang hook, at manu-manong pagpapatakbo ng mga hook gamit ang `azd hooks run`
- **✅ "Checklist na "Beripikahin ang Iyong Deployment"** idinagdag sa Hakbang 5 ng `docs/chapter-01-foundation/first-project.md` — pagsubok ng pangunahing paggana, pagsusuri sa health endpoint, at tahasang pamantayan ng tagumpay
- **🧩 Paliwanag tungkol sa mga bagong preview extension** `azure.ai.skills` at `azure.ai.connections` (kung ano ang mga ito at kung kailan dapat gamitin ang mga ito) sa `docs/chapter-08-production/production-ai-practices.md`

#### Binago
- **🧭 Talahanayan ng mga aralin sa Kabanata 5** itinama: `multi-agent-basics.md` ay Aralin 1 na ngayon (ang tanging araling ganap na praktikal), at malinaw na nilagyan ng tapat na paglalarawan na nasa Kabanata 6 ang Aralin 2 at blueprint ng arkitektura ang Retail scenario, hindi template na maitatakda sa iisang utos
- **🧭 Talahanayan ng mga aralin sa Kabanata 1** kasama na ngayon ang bagong araling "Gamitin ang Sarili Mong App" (Aralin 4)
- **🔗 Mga footer ng nabigasyon** na-update: `first-project.md` may pasulong na link na ngayon patungo sa `bring-your-own-app.md`

#### Inayos
- **🧱 Tinugunan ang kakulangang Terraform na "binanggit pero hindi ipinakita"** — dati nang binabanggit sa kurso ang suporta sa Terraform nang hindi ito ipinapakita
- **🔀 Itinama ang mga mapanlinlang na cross-link sa Kabanata 5** na nagbigay ng impresyong may ganap na implementasyon ng maraming agent kahit blueprint lang ng arkitektura ang mayroon

#### Mga Na-update na File
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(bago)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(bago)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### Pag-update sa AZD 1.25.6, Buong mga Utos para sa Siklo ng Buhay ng Agent at Pagpapalit ng Pangalan ng Aspire
**Muling bini-beripika ng bersiyong ito ang kurso laban sa `azd` `1.25.6` (Hunyo 2026) at sa `azure.ai.agents` `0.1.40-preview` extension, at pinalalawak ang gabay sa AI mula sa "pagbuo ng balangkas ng agent" tungo sa kumpletong siklo ng buhay ng agent (subukan → suriin → i-optimize → siyasatin → tanggalin), inilalahad ang mga bagong `azure.ai.skills` at `azure.ai.connections` preview extension, at binabanggit ang pagpapalit ng pangalan ng produkto mula ".NET Aspire" tungo sa "Aspire".**

#### Idinagdag
- **🔁 Saklaw ng buong siklo ng buhay ng agent** para sa mga baguhan at AI engineer sa buong dokumentasyon:
  - `docs/chapter-01-foundation/azd-basics.md` — Talahanayan ng siklo ng buhay (bumuo ng balangkas → subukan → sukatin → pagandahin → siyasatin → linisin) idinagdag sa seksiyon ng mga Extension at Utos para sa AI
  - `docs/chapter-08-production/production-ai-practices.md` — Bagong seksiyong "Pamamahala sa Siklo ng Buhay ng Agent" na sumasaklaw sa `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, at `delete --force`
  - `resources/cheat-sheet.md` — Pinalawak na mga Utos para sa AI Agent gamit ang `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, at `delete --force`
- **🧩 Mga bagong preview extension** naidokumento: `azure.ai.skills` (mga kasanayan ng agent na magagamit muli) at `azure.ai.connections` (mga koneksiyon sa Foundry) idinagdag sa talahanayan ng mga extension at cheat sheet
- **⏱️ Gabay sa oras ng pagtugon** — `azd ai agent invoke` ipinapakita na ngayon sa mga halimbawa na inililimbag nito ang kabuuang latency at oras bago dumating ang unang byte
- **📌 Banner ng bersiyon** sa root README na nagtuturo sa mga mag-aaral sa `azd version` at `azd upgrade`

#### Binago
- **✅ Na-update ang batayang bersiyon para sa validation** mula `azd 1.23.12` (Marso 2026) hanggang `azd 1.25.6` (Hunyo 2026) sa lahat ng README ng kabanata at dokumentasyon ng workshop
- **🤖 Tala tungkol sa extension sa Kabanata 2** na-update mula `azure.ai.agents` `0.1.18-preview` tungo sa `0.1.40-preview`
- **🧪 Halimbawa ng validation ng workshop** (`azd version` output) na-update upang `1.25.6`
- **🧭 README na "Ano ang Bago sa azd Ngayon""** muling inayos upang itampok ang siklo ng buhay ng agent mula simula hanggang wakas, mga bagong AI extension, at mga kamakailang pagpapahusay sa kadalian ng paggamit (`azd init` idempotency, `azd auth login` paglilinis ng lumang token, `azd tool` prompt sa unang pagpapatakbo)
- **📖 agents.md ng Kabanata 2 (Opsyon 4)** itinuturo na ngayon sa mga mag-aaral ang mga utos para sa siklo ng buhay pagkatapos ng deployment sa halip na huminto sa `azd up`

#### Inayos
- **🏷️ Pagpapangalan ng produkto** — nagdagdag ng tala tungkol sa pagpapalit ng pangalan ng Aspire (".NET Aspire" ay "Aspire" na lamang ngayon); walang nagbago sa suporta ng azd para sa Aspire
- **🔎 Live na beripikasyon ng release** nakumpirma batay sa release feed ng Azure Developer CLI: stable na CLI `1.25.6` (2026-06-12) at `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### Mga Na-update na File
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

#### Paglilinaw sa Pagsisimula ng mga Baguhan, Validation ng Setup at Panghuling Paglilinis ng mga Utos ng AZD
**Ipinagpapatuloy ng bersiyong ito ang validation sweep ng AZD 1.23 sa pamamagitan ng pagrepaso sa dokumentasyong nakatuon sa mga baguhan: nililinaw nito ang gabay sa pagpapatotoo na inuuna ang AZD, nagdaragdag ng mga script para sa lokal na validation ng setup, bineberipika ang mahahalagang utos batay sa live na AZD CLI, at inaalis ang mga huling lumang sanggunian sa utos mula sa pinagmulang tekstong Ingles sa labas ng changelog.**

#### Idinagdag
- **🧪 Mga script para sa validation ng setup ng baguhan** gamit ang `validate-setup.ps1` at `validate-setup.sh` upang makumpirma ng mga mag-aaral ang mga kinakailangang tool bago simulan ang Kabanata 1
- **✅ Mga hakbang sa paunang validation ng setup** sa root README at README ng Kabanata 1 upang matukoy ang mga nawawalang prerequisite bago ang `azd up`

#### Binago
- **🔐 Gabay sa pagpapatotoo para sa mga baguhan** ay palaging itinuturing na ngayon ang `azd auth login` bilang pangunahing landas para sa mga workflow ng AZD, at `az login` ay inilalahad bilang opsyonal maliban kung direktang ginagamit ang mga utos ng Azure CLI
- **📚 Daloy ng pagsisimula sa Kabanata 1** itinuturo na ngayon sa mga mag-aaral na i-validate ang kanilang lokal na setup bago ang pag-install, pagpapatotoo, at mga unang hakbang sa deployment
- **🛠️ Mga mensahe ng validator** malinaw nang pinaghihiwalay ang mga kailangang matugunan bago magpatuloy at ang mga opsyonal na babala tungkol sa Azure CLI para sa landas ng baguhan na AZD lang ang ginagamit
- **📖 Mga dokumento tungkol sa configuration, pag-troubleshoot, at mga halimbawa** malinaw nang pinag-iiba ang kinakailangang pagpapatotoo sa AZD at ang opsyonal na pag-sign in sa Azure CLI kung saan dati itong ipinakita nang walang konteksto

#### Inayos
- **📋 Natitirang mga sanggunian sa utos mula sa pinagmulang tekstong Ingles** na-update sa kasalukuyang mga anyo ng AZD, kabilang ang `azd config show` sa cheat sheet at `azd monitor --overview` kung saan nilalayong magbigay ng pangkalahatang-ideya ng Azure Portal
- **🧭 Mga pahayag para sa mga baguhan sa Kabanata 1** pinalambot upang maiwasan ang labis na pangako ng garantisadong walang error o rollback sa lahat ng template at resource ng Azure
- **🔎 Live na validation ng CLI** nakumpirma ang kasalukuyang suporta para sa `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, at `azd down --force --purge`

#### Mga Na-update na File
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

#### Validation ng AZD 1.23.12, Pagpapalawak ng Kapaligiran ng Workshop at Pag-update ng Modelo ng AI
**Nagsasagawa ang bersiyong ito ng validation sweep sa dokumentasyon batay sa `azd` `1.23.12`, ina-update ang mga lumang halimbawa ng utos ng AZD, pinananariwa ang gabay sa modelo ng AI ayon sa kasalukuyang mga default, at pinalalawak ang mga tagubilin sa workshop upang masuportahan hindi lamang ang GitHub Codespaces kundi pati ang mga dev container at lokal na clone.**

#### Idinagdag
- **✅ Mga tala sa validation sa mahahalagang kabanata at dokumentasyon ng workshop** upang malinaw na maipakita sa mga mag-aaral ang nasubok na batayang bersiyon ng AZD para sa mga gumagamit ng mas bago o mas lumang build ng CLI
- **⏱️ Gabay sa timeout ng deployment** para sa mga deployment ng AI app na matagal patakbuhin gamit ang `azd deploy --timeout 1800`
- **🔎 Mga hakbang sa pagsusuri ng extension** gamit ang `azd extension show azure.ai.agents` sa mga dokumento tungkol sa AI workflow
- **🌐 Mas malawak na gabay sa kapaligiran ng workshop** na sumasaklaw sa GitHub Codespaces, mga dev container, at lokal na clone gamit ang MkDocs

#### Binago
- **📚 Mga README ng panimula ng kabanata** palagi nang nagtatala ng validation batay sa `azd 1.23.12` sa mga seksiyon tungkol sa pundasyon, configuration, imprastraktura, maraming agent, bago mag-deploy, pag-troubleshoot, at produksyon
- **🛠️ Mga sanggunian sa utos ng AZD** na-update sa kasalukuyang mga anyo sa buong dokumentasyon:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` o `azd env get-value(s)` depende sa konteksto
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` kung nilalayong magbigay ng pangkalahatang-ideya ng Application Insights
- **🧪 Mga halimbawa ng Provision preview** pin pasimple sa kasalukuyang sinusuportahang paggamit gaya ng `azd provision --preview` at `azd provision --preview -e production`
- **🧭 Daloy ng workshop** na-update upang makumpleto ng mga mag-aaral ang mga lab sa Codespaces, isang dev container, o isang lokal na clone sa halip na ipagpalagay na Codespaces lang ang maaaring gamitin
- **🔐 Gabay sa pagpapatotoo** mas pinipili na ngayon ang `azd auth login` para sa mga workflow ng AZD, at `az login` itinuturing na opsyonal kapag direktang ginagamit ang mga utos ng Azure CLI

#### Inayos
- **🪟 Mga utos sa pag-install para sa Windows** iniayon sa kasalukuyang `winget` pagsulat ng pangalan ng package sa gabay sa pag-install
- **🐧 Gabay sa pag-install para sa Linux** itinama upang maiwasan ang mga tagubilin sa package manager na hindi suportado at partikular sa distribusyon, at sa halip ay ituro ang mga release asset kung naaangkop `azd` mga tagubilin sa package manager
- **📦 Mga halimbawa ng AI model** na-update mula sa mga lumang default tulad ng `gpt-35-turbo` at `text-embedding-ada-002` patungo sa mga kasalukuyang halimbawa gaya ng `gpt-4.1-mini`, `gpt-4.1`at `text-embedding-3-large`
- **📋 Mga snippet para sa deployment at diagnostics** itinama upang gumamit ng kasalukuyang mga environment at status command sa mga log, script, at hakbang sa pag-troubleshoot
- **⚙Gabay sa GitHub Actions** na-update mula sa `Azure/setup-azd@v1.0.0` patungo sa `Azure/setup-azd@v2`
- **🤖 Gabay sa pahintulot para sa MCP/at Copilot** na-update mula sa `azd mcp consent` patungo sa `azd copilot consent list`

#### Mga Pagpapahusay
- **🧠 sa gabay tungkol sa AI** na mas malinaw na ngayong nagpapaliwanag sa pag-uugaling sensitibo sa preview `azd ai` pag-login na partikular sa tenant, kasalukuyang paggamit ng extension, at na-update na mga rekomendasyon sa pag-deploy ng model
- **🧪 Mga tagubilin sa workshop** na gumagamit na ngayon ng mas makatotohanang mga halimbawa ng bersyon at mas malinaw na pananalita tungkol sa pag-set up ng environment para sa mga praktikal na lab
- **📈 Dokumentasyon para sa production at pag-troubleshoot** na mas nakaayon na ngayon sa kasalukuyang mga halimbawa ng monitoring, fallback model, at cost tier

#### Mga Na-update na File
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

#### Mga Command ng AZD AI CLI, Pagpapatunay ng Nilalaman at Pagpapalawak ng Template
**Idinaragdag ng bersyong ito ang `azd ai`, `azd extension`at `azd mcp` saklaw ng mga command sa lahat ng kabanatang may kaugnayan sa AI, inaayos ang mga sirang link at hindi na ginagamit na code sa agents.md, ina-update ang cheat sheet, at lubusang binabago ang seksyong Example Templates sa pamamagitan ng mga napatunayang paglalarawan at bagong Azure AI AZD template.**

#### Idinagdag
- **🤖 Saklaw ng AZD AI CLI** sa 7 file (na dati ay nasa Kabanata 8 lamang):
  - `docs/chapter-01-foundation/azd-basics.md` — Bagong seksyong "Extensions and AI Commands" na nagpapakilala sa `azd extension`, `azd ai agent init`at `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — Opsyon 4: `azd ai agent init` na may talahanayan ng paghahambing (diskarte sa template kumpara sa manifest)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — Mga subseksiyong "AZD Extensions for Foundry" at "Agent-First Deployment"
  - `docs/chapter-05-multi-agent/README.md` — Ipinapakita na ngayon ng Quick Start ang mga landas ng deployment gamit ang template at manifest
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Kasama na ngayon sa seksyong Deploy ang `azd ai agent init` opsyon
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — Subseksiyong "AZD AI Extension Commands for Diagnostics"
  - `resources/cheat-sheet.md` — Bagong seksyong "AI & Extensions Commands" na may `azd extension`, `azd ai agent init`, `azd mcp`at `azd infra generate`
- **📦 Mga bagong halimbawang AZD AI template** sa `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — .NET RAG chat na may Blazor WebAssembly, Semantic Kernel, at suporta sa voice chat
  - **azure-search-openai-demo-java** — Java RAG chat gamit ang Langchain4J at ACA/mga opsyon sa deployment ng AKS
  - **contoso-creative-writer** — App para sa malikhaing pagsulat gamit ang maraming agent, sa pamamagitan ng Azure AI Agent Service, Bing Grounding, at Prompty
  - **serverless-chat-langchainjs** — Serverless RAG gamit ang Azure Functions + LangChain.js + Cosmos DB, na may suporta sa lokal na development gamit ang Ollama
  - **chat-with-your-data-solution-accelerator** — Enterprise RAG accelerator na may admin portal, integrasyon sa Teams, at PostgreSQL/mga opsyon sa Cosmos DB
  - **azure-ai-travel-agents** — Sanggunian ng app para sa orkestrasyon ng maraming MCP agent, na may mga server sa .NET, Python, Java, at TypeScript
  - **azd-ai-starter** — Minimal na Bicep starter template para sa imprastraktura ng Azure AI
  - **🔗 Link papunta sa Awesome AZD AI Gallery** — Sanggunian sa [awesome-azd AI gallery](https://azure.github.io/awesome-azd/?tags=ai) (mahigit 80 template)

#### Inayos
- **🔗 ang nabigasyon sa agents.md**: Tumutugma na ngayon ang mga link na Nakaraan/at Susunod sa pagkakasunod-sunod ng mga aralin sa README ng Kabanata 2 (Microsoft Foundry Integration → Agents → AI Model Deployment)
- **🔗 ang mga sirang link sa agents.md**: `production-ai-practices.md` itinatama upang tumuro sa `../chapter-08-production/production-ai-practices.md` (3 paglitaw)
- **📦 ang hindi na ginagamit na code sa agents.md**: Pinalitan ang `opencensus` ng `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 ang di-wastong API sa agents.md**: Inilipat ang `max_tokens` mula sa `create_agent()` papunta sa `create_run()` bilang `max_completion_tokens`
- **🔢 ang pagbibilang ng token sa agents.md**: Pinalitan ang magaspang na `len//4` pagtatantiya ng `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: Itinama ang mga serbisyo mula sa "Cognitive Search + App Service" tungo sa "Azure AI Search + Azure Container Apps" (binago ang default na host noong Oktubre 2024)
- **contoso-chat**: Na-update ang paglalarawan upang tukuyin ang Azure AI Foundry + Prompty, alinsunod sa aktuwal na pamagat at tech stack ng repository

#### Inalis
- **ang ai-document-processing**: Inalis ang sanggunian sa template na hindi gumagana (hindi naa-access ng publiko ang repository bilang AZD template)

#### Pinahusay
- **📝 ang mga pagsasanay sa agents.md**: Ipinapakita na ngayon sa Exercise 1 ang inaasahang output at `azd monitor` hakbang; kasama sa Exercise 2 ang buong `FunctionTool` registration code; pinapalitan sa Exercise 3 ang malabong gabay ng mga kongkretong `prepdocs.py` command
- **📚 Mga mapagkukunan sa agents.md**: Na-update ang mga link sa dokumentasyon upang tumuro sa kasalukuyang dokumentasyon at quickstart ng Azure AI Agent Service
- **📋 Talahanayan ng Next Steps sa agents.md**: Idinagdag ang link sa AI Workshop Lab para sa kumpletong saklaw ng kabanata

#### Mga Na-update na File
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### Pagpapahusay sa Nabigasyon ng Kurso
**Pinahusay ng bersyong ito ang nabigasyon sa mga kabanata ng README.md gamit ang pinahusay na format ng talahanayan.**

#### Binago
- **Talahanayan ng Course Map**: Pinahusay ito sa pamamagitan ng mga direktang link sa aralin, pagtatantiya ng tagal, at mga rating ng pagiging kumplikado
- **Paglilinis ng mga Folder**: Inalis ang mga kalabisan at lumang folder (deployment/, getting-started/, pre-deployment/, troubleshooting/)
- **Pagpapatunay ng Link**: Napatunayan ang lahat ng mahigit 21 panloob na link sa talahanayan ng Course Map

### [v3.16.0] - 2026-02-05

#### Mga Update sa Pangalan ng Produkto
**Ina-update ng bersyong ito ang mga pagtukoy sa produkto upang tumugma sa kasalukuyang branding ng Microsoft.**

#### Binago
- **Microsoft Foundry → Microsoft Foundry**: Na-update ang lahat ng pagtukoy sa mga file na hindi salin
- **Azure AI Agent Service → Foundry Agents**: Na-update ang pangalan ng serbisyo upang tumugma sa kasalukuyang branding

#### Mga Na-update na File
- `README.md` - Pangunahing landing page ng kurso
- `changelog.md` - Kasaysayan ng bersyon
- `course-outline.md` - Istruktura ng kurso
- `docs/chapter-02-ai-development/agents.md` - Gabay sa mga AI agent
- `examples/README.md` - Dokumentasyon ng mga halimbawa
- `workshop/README.md` - Landing page ng workshop
- `workshop/docs/index.md` - Indeks ng workshop
- `workshop/docs/instructions/*.md` - Lahat ng file ng mga tagubilin sa workshop

---

### [v3.15.0] - 2026-02-05

#### Malaking Muling Pag-aayos ng Repository: Mga Pangalan ng Folder Batay sa Kabanata
**Muling isinaayos ng bersyong ito ang dokumentasyon sa mga nakalaang folder ng kabanata para sa mas malinaw na nabigasyon.**

#### Pagpapalit ng Pangalan ng mga Folder
Pinalitan ang mga lumang folder ng mga folder na may numero ng kabanata:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Idinagdag ang bago: `docs/chapter-05-multi-agent/`

#### Paglipat ng mga File
| File | Mula sa | Papunta sa |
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
| Lahat ng file ng pre-deployment | pre-deployment/ | chapter-06-pre-deployment/ |
| Lahat ng file ng pag-troubleshoot | troubleshooting/ | chapter-07-troubleshooting/ |

#### Idinagdag
- **📚 Mga README file ng kabanata**: Gumawa ng README.md sa bawat folder ng kabanata na may:
  - Mga layunin sa pagkatuto at tagal
  - Talahanayan ng mga aralin at paglalarawan
  - Mga command para sa mabilis na pagsisimula
  - Nabigasyon papunta sa iba pang kabanata

#### Binago
- **🔗 Na-update ang lahat ng panloob na link**: Na-update ang mahigit 78 path sa lahat ng file ng dokumentasyon
- **🗺Pangunahing README.md**: Na-update ang Course Map gamit ang bagong istruktura ng kabanata
- **📝 examples/README.md**: Na-update ang mga cross-reference sa mga folder ng kabanata

#### Inalis
- Ang lumang istruktura ng folder (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### Muling Pag-aayos ng Repository: Nabigasyon sa mga Kabanata
**Idinagdag ng bersyong ito ang mga README file para sa nabigasyon sa mga kabanata (pinalitan ng v3.15.0).**

---

### [v3.13.0] - 2026-02-05

#### Bagong Gabay sa mga AI Agent
**Idinaragdag ng bersyong ito ang komprehensibong gabay sa pag-deploy ng mga AI agent gamit ang Azure Developer CLI.**

#### Idinagdag
- **🤖 docs/microsoft-foundry/agents.md**: Komprehensibong gabay na sumasaklaw sa:
  - Ano ang mga AI agent at paano naiiba ang mga ito sa mga chatbot
  - Tatlong template ng agent para sa mabilis na pagsisimula (Foundry Agents, Prompty, RAG)
  - Mga pattern ng arkitektura ng agent (iisang agent, RAG, maraming agent)
  - Pag-configure at pag-customize ng tool
  - Pagsubaybay sa monitoring at mga sukatan
  - Mga konsiderasyon sa gastos at pag-optimize
  - Mga karaniwang sitwasyon sa pag-troubleshoot
  - Tatlong praktikal na pagsasanay na may pamantayan ng tagumpay

#### Istruktura ng Nilalaman
- **Panimula**: Mga konsepto ng agent para sa mga nagsisimula
- **Mabilis na Pagsisimula**: Mag-deploy ng mga agent gamit ang `azd init --template get-started-with-ai-agents`
- **Mga Pattern ng Arkitektura**: Mga biswal na diagram ng mga pattern ng agent
- **Pag-configure**: Pag-set up ng tool at mga variable ng environment
- **Monitoring**: Integrasyon sa Application Insights
- **Mga Pagsasanay**: Sunud-sunod na praktikal na pagkatuto (20–45 minuto bawat isa)

---

### [v3.12.0] - 2026-02-05

#### Update sa DevContainer Environment
**Ina-update ng bersyong ito ang configuration ng development container gamit ang mga makabagong tool at mas mahuhusay na default para sa karanasan sa pag-aaral ng AZD.**

#### Binago
- **🐳 Base Image**: Na-update mula sa `python:3.12-bullseye` patungo sa `python:3.12-bookworm` (pinakabagong stable na Debian)
- **📛 Pangalan ng Container**: Pinalitan ang pangalan mula "Python 3" tungo sa "AZD for Beginners" para sa kalinawan

#### Idinagdag
- **🔧 Mga Bagong Feature ng Dev Container**:
  - `azure-cli` na pinagana ang suporta sa Bicep
  - `node:20` (Bersyong LTS para sa mga AZD template)
  - `github-cli` para sa pamamahala ng template
  - `docker-in-docker` para sa mga deployment ng container app

- **🔌 Pagpapasa ng Port**: Paunang na-configure ang mga port para sa karaniwang development:
  - 8000 (Preview ng MkDocs)
  - 3000 (Mga web app)
  - 5000 (Python Flask)
  - 8080 (Mga API)

- **🧩 Mga Bagong Extension ng VS Code**:
  - `ms-python.vscode-pylance` - Pinahusay na Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Suporta para sa Azure Functions
  - `ms-azuretools.vscode-docker` - Suporta sa Docker
  - `ms-azuretools.vscode-bicep` - Suporta sa wikang Bicep
  - `ms-azure-devtools.azure-resource-groups` - Pamamahala ng mga Azure resource
  - `yzhang.markdown-all-in-one` - Pag-edit ng Markdown
  - `DavidAnson.vscode-markdownlint` - Pag-check ng lint sa Markdown
  - `bierner.markdown-mermaid` - Suporta sa mga diagram ng Mermaid
  - `redhat.vscode-yaml` - Suporta sa YAML (para sa azure.yaml)
  - `eamodio.gitlens` - Biswalisasyon ng Git
  - `mhutchie.git-graph` - Kasaysayan ng Git

- **⚙️ Mga Setting ng VS Code**: Nagdagdag ng mga default na setting para sa Python interpreter, pag-format sa pag-save, at pag-aalis ng whitespace

- **📦 In-update ang requirements-dev.txt**:
  - Nagdagdag ng MkDocs minify plugin
  - Nagdagdag ng pre-commit para sa kalidad ng code
  - Nagdagdag ng mga package ng Azure SDK (azure-identity, azure-mgmt-resource)

#### Mga Pag-aayos
- **Utos Pagkatapos Gumawa**: Bineberipika na ngayon ang pag-install ng AZD at Azure CLI sa pagsisimula ng container

---

### [v3.11.0] - 2026-02-05

#### Malaking Pagbabago sa README para sa mga Baguhan
**Lubos na pinahusay ng bersiyong ito ang README.md upang mas madaling maunawaan ng mga baguhan, at nagdagdag ito ng mahahalagang mapagkukunan para sa mga AI developer.**

#### Mga Idinagdag
- **🆚 Paghahambing ng Azure CLI at AZD**: Malinaw na paliwanag kung kailan gagamitin ang bawat tool, na may mga praktikal na halimbawa
- **🌟 Mga Kapaki-pakinabang na Link ng AZD**: Mga direktang link sa gallery ng mga template ng komunidad at mga mapagkukunan para sa mga nag-aambag:
  - [Gallery ng Mga Kapaki-pakinabang na AZD](https://azure.github.io/awesome-azd/) - Mahigit 200 template na handa nang i-deploy
  - [Magsumite ng Template](https://github.com/Azure/awesome-azd/issues) - Kontribusyon ng komunidad
- **🎯 Gabay sa Mabilisang Pagsisimula**: Pinadaling seksyon ng pagsisimula sa 3 hakbang (I-install → Mag-log in → I-deploy)
- **📊 Talahanayan ng Nabigasyon Batay sa Karanasan**: Malinaw na gabay kung saan magsisimula batay sa karanasan ng developer

#### Mga Binago
- **Estruktura ng README**: Inayos para unti-unting ilahad ang impormasyon—inuuna ang mahahalagang detalye
- **Panimulang Seksyon**: Muling isinulat upang ipaliwanag ang “The Magic of `azd up`” para sa mga ganap na baguhan
- **Inalis ang Dobleng Nilalaman**: Inalis ang dobleng seksyon ng pag-troubleshoot
- **Mga Utos para sa Pag-troubleshoot**: Inayos ang `azd logs` sanggunian upang gumamit ng wastong `azd monitor --logs`

#### Inayos ang
- **🔐 Mga Utos para sa Pagpapatotoo**: Idinagdag ang `azd auth login` at `azd auth logout` sa cheat-sheet.md
- **Mga Di-wastong Sanggunian sa Utos**: Inalis ang natitirang `azd logs` mula sa seksyon ng pag-troubleshoot ng README

#### Mga Tala
- **Saklaw**: Inilapat ang mga pagbabago sa pangunahing README.md at sa mga mapagkukunan/cheat-sheet.md
- **Target na Mambabasa**: Partikular na nakatuon ang mga pagpapahusay sa mga developer na bago sa AZD

---

### [v3.10.0] - 2026-02-05

#### Pag-update sa Katumpakan ng Mga Utos ng Azure Developer CLI
**Itinatama ng bersiyong ito ang mga utos ng AZD na hindi umiiral sa buong dokumentasyon, upang matiyak na gumagamit ng wastong syntax ng Azure Developer CLI ang lahat ng halimbawa ng code.**

#### Mga Inayos
- **🔧 Inalis ang Mga Utos ng AZD na Hindi Umiiral**: Masusing pagsusuri at pagwawasto sa mga di-wastong utos:
  - `azd logs` (ay hindi umiiral) → pinalitan ng `azd monitor --logs` o mga alternatibong Azure CLI
  - `azd service` mga subcommand (ay hindi umiiral) → pinalitan ng `azd show` at Azure CLI
  - `azd infra import/export/validate` (ay hindi umiiral) → inalis o pinalitan ng mga wastong alternatibo
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` mga flag (ay hindi umiiral) → inalis
  - `azd provision --what-if/--rollback` mga flag (ay hindi umiiral) → binago upang gamitin ang `--preview`
  - `azd config validate` (ay hindi umiiral) → pinalitan ng `azd config list`
  - `azd info`, `azd history`, `azd metrics` (ay hindi umiiral) → inalis

- **📚 Mga File na In-update Kasama ng Mga Pagwawasto sa Utos**:
  - `resources/cheat-sheet.md`: Malaking pagbabago sa sanggunian ng mga utos
  - `docs/deployment/deployment-guide.md`: Inayos ang mga estratehiya sa rollback at deployment
  - `docs/troubleshooting/debugging.md`: Itinama ang mga seksyon sa pagsusuri ng log
  - `docs/troubleshooting/common-issues.md`: In-update ang mga utos sa pag-troubleshoot
  - `docs/troubleshooting/ai-troubleshooting.md`: Inayos ang seksyon ng pag-debug ng AZD
  - `docs/getting-started/azd-basics.md`: Itinama ang mga utos sa monitoring
  - `docs/getting-started/first-project.md`: In-update ang mga halimbawa sa monitoring at pag-debug
  - `docs/getting-started/installation.md`: Inayos ang mga halimbawa ng tulong at bersiyon
  - `docs/pre-deployment/application-insights.md`: Itinama ang mga utos sa pagtingin ng log
  - `docs/pre-deployment/coordination-patterns.md`: Inayos ang mga utos sa pag-debug ng agent

- **📝 In-update ang Sanggunian sa Bersiyon**: 
  - `docs/getting-started/installation.md`: Pinalitan ang nakapirming `1.5.0` bersiyon ng pangkalahatang `1.x.x` na may link sa mga release

#### Mga Binago
- **Mga Estratehiya sa Rollback**: In-update ang dokumentasyon upang gumamit ng rollback na nakabatay sa Git (Walang likas na rollback feature ang AZD)
- **Pagtingin ng Log**: Pinalitan ang mga sanggunian sa `azd logs` ng `azd monitor --logs`, `azd monitor --live`, at mga utos ng Azure CLI
- **Seksyon ng Performance**: Inalis ang mga hindi umiiral na parallel/at incremental deployment flag; nagbigay ng mga wastong alternatibo

#### Mga Teknikal na Detalye
- **Mga Wastong Utos ng AZD**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Mga Wastong Flag ng azd monitor**: `--live`, `--logs`, `--overview`
- **Mga Inalis na Feature**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Mga Tala
- **Pagberipika**: Bineberipika ang mga utos gamit ang Azure Developer CLI v1.23.x

---

### [v3.9.0] - 2026-02-05

#### Pagkumpleto ng Workshop at Pag-update sa Kalidad ng Dokumentasyon
**Kinukumpleto ng bersiyong ito ang mga interactive na module ng workshop, inaayos ang lahat ng sirang link sa dokumentasyon, at pinahuhusay ang pangkalahatang kalidad ng nilalaman para sa mga AI developer na gumagamit ng Microsoft AZD.**

#### Mga Idinagdag
- **📝 CONTRIBUTING.md**: Bagong dokumento ng mga alituntunin sa pag-aambag na may:
  - Malinaw na tagubilin sa pag-uulat ng mga isyu at pagmumungkahi ng mga pagbabago
  - Mga pamantayan sa dokumentasyon para sa bagong nilalaman
  - Mga alituntunin sa halimbawa ng code at mga kumbensiyon sa commit message
  - Impormasyon tungkol sa pakikilahok sa komunidad

#### Nakumpleto
- **🎯 Module 7 ng Workshop (Pangwakas na Bahagi)**: Ganap nang nakumpleto ang pangwakas na module, na may:
  - Komprehensibong buod ng mga nagawa sa workshop
  - Seksyon ng mga pangunahing konseptong natutuhan tungkol sa AZD, mga template, at Microsoft Foundry
  - Mga rekomendasyon kung paano ipagpapatuloy ang pag-aaral
  - Mga pagsasanay sa hamon ng workshop na may mga antas ng kahirapan
  - Mga link para sa feedback at suporta ng komunidad

- **📚 Module 3 ng Workshop (Himayin)**: In-update ang mga layunin sa pag-aaral upang isama ang:
  - Gabay sa pag-activate ng GitHub Copilot gamit ang mga MCP server
  - Pag-unawa sa estruktura ng folder ng template ng AZD
  - Imprastraktura bilang code (Bicep) mga pattern ng organisasyon
  - Mga tagubilin sa praktikal na laboratoryo

- **🔧 Module 6 ng Workshop (Pag-aalis)**: Nakumpleto kasama ang:
  - Mga layunin sa paglilinis ng resource at pamamahala ng gastos
  - `azd down` paggamit para sa ligtas na pag-deprovision ng imprastraktura
  - Gabay sa pagbawi ng mga cognitive service na malambot ang pagkakatanggal
  - Mga dagdag na mungkahi sa paggalugad gamit ang GitHub Copilot at Azure Portal

#### Mga Inayos
- **🔗 Mga Pag-aayos sa Sirang Link**: Nalutas ang mahigit 15 sirang panloob na link sa dokumentasyon:
  - `docs/ai-foundry/ai-model-deployment.md`: Inayos ang mga path patungo sa microsoft-foundry-integration.md
  - `docs/troubleshooting/ai-troubleshooting.md`: Itinama ang mga path ng ai-model-deployment.md at production-ai-practices.md
  - `docs/getting-started/first-project.md`: Pinalitan ang hindi umiiral na cicd-integration.md ng deployment-guide.md
  - `examples/retail-scenario.md`: Inayos ang mga path ng FAQ at gabay sa pag-troubleshoot
  - `examples/container-app/microservices/README.md`: Itinama ang mga path ng home page ng kurso at gabay sa deployment
  - `resources/faq.md` at `resources/glossary.md`: In-update ang mga sanggunian sa kabanata tungkol sa AI
  - `course-outline.md`: Inayos ang mga sanggunian sa gabay ng instructor at laboratoryo ng AI workshop

- **📅 Banner ng Katayuan ng Workshop**: Pinalitan ang “Under Construction” ng aktibong katayuan ng workshop na may petsang Pebrero 2026

- **🔗 Nabigasyon ng Workshop**: Inayos ang mga sirang link sa nabigasyon sa workshop README.md na tumuturo sa hindi umiiral na folder na lab-1-azd-basics

#### Mga Binago
- **Presentasyon ng Workshop**: Inalis ang babalang “under construction”; kumpleto na at handa nang gamitin ang workshop
- **Pagkakapare-pareho ng Nabigasyon**: Tiniyak na may wastong nabigasyon sa pagitan ng mga module ang lahat ng module ng workshop
- **Mga Sanggunian sa Landas ng Pag-aaral**: In-update ang mga pagtukoy sa ibang kabanata upang gamitin ang mga wastong path ng microsoft-foundry

#### Na-validate
- ✅ May wastong panloob na link ang lahat ng English Markdown file
- ✅ Kumpleto ang mga module 0–7 ng workshop at may mga layunin sa pag-aaral
- ✅ Gumagana nang tama ang nabigasyon sa pagitan ng mga kabanata at module
- ✅ Angkop ang nilalaman para sa mga AI developer na gumagamit ng Microsoft AZD
- ✅ Napanatili sa kabuuan ang wikang madaling maunawaan ng baguhan at ang malinaw na estruktura
- ✅ Nagbibigay ang CONTRIBUTING.md ng malinaw na gabay para sa mga taga-ambag sa komunidad

#### Teknikal na Pagpapatupad
- **Pag-validate ng Link**: Bineberipika ng automated na PowerShell script ang lahat ng panloob na link sa .md
- **Pagsusuri ng Nilalaman**: Manu-manong pagsusuri sa pagkakumpleto ng workshop at pagiging angkop nito sa mga baguhan
- **Sistema ng Nabigasyon**: Inilapat ang magkakatugmang pattern ng nabigasyon sa mga kabanata at module

#### Mga Tala
- **Saklaw**: Sa dokumentasyong Ingles lamang inilapat ang mga pagbabago
- **Mga Pagsasalin**: Hindi na-update sa bersiyong ito ang mga folder ng pagsasalin (Isi-synchronize ang awtomatikong pagsasalin sa susunod)
- **Tagal ng Workshop**: Nagbibigay na ngayon ang kumpletong workshop ng 3–4 na oras ng praktikal na pag-aaral

---

### [v3.8.0] - 2025-11-19

#### Mas Masusing Dokumentasyon: Monitoring, Seguridad, at Mga Pattern ng Multi-Agent
**Nagdaragdag ang bersiyong ito ng komprehensibong mga araling A-grade tungkol sa integrasyon ng Application Insights, mga pattern ng pagpapatotoo, at koordinasyon ng multi-agent para sa mga deployment na pang-produksiyon.**

#### Mga Idinagdag
- **📊 Aralin sa Integrasyon ng Application Insights**: sa `docs/pre-deployment/application-insights.md`:
  - Deployment na nakatuon sa AZD at may awtomatikong provisioning
  - Kumpletong mga Bicep template para sa Application Insights at Log Analytics
  - Mga gumaganang Python application na may custom telemetry (Mahigit 1,200 linya)
  - AI/Mga pattern ng monitoring para sa LLM (Pagsubaybay sa token ng Microsoft Foundry Models/at gastos)
  - 6 na Mermaid diagram (arkitektura, distributed tracing, daloy ng telemetry)
  - 3 praktikal na pagsasanay (mga alerto, dashboard, monitoring ng AI)
  - Mga halimbawa ng Kusto query at mga estratehiya sa pag-optimize ng gastos
  - Live na streaming ng mga metric at pag-debug nang real time
  - 40–50 minutong oras ng pag-aaral, na may mga pattern na handa para sa produksiyon

- **🔐 Aralin sa Mga Pattern ng Pagpapatotoo at Seguridad**: sa `docs/getting-started/authsecurity.md`:
  - 3 pattern ng pagpapatotoo (mga connection string, Key Vault, managed identity)
  - Kumpletong mga Bicep template ng imprastraktura para sa mga secure na deployment
  - Node.js application code na may integrasyon ng Azure SDK
  - 3 kumpletong pagsasanay (pag-enable ng managed identity, user-assigned identity, pag-ikot ng Key Vault)
  - Mga pinakamahusay na kasanayan sa seguridad at mga configuration ng RBAC
  - Gabay sa pag-troubleshoot at pagsusuri ng gastos
  - Mga pattern ng pagpapatotoo na walang password at handa para sa produksiyon

- **🤖 Aralin sa Mga Pattern ng Koordinasyon ng Multi-Agent**: sa `docs/pre-deployment/coordination-patterns.md`:
  - 5 pattern ng koordinasyon (sunod-sunod, parallel, hierarchical, batay sa event, consensus)
  - Kumpletong implementasyon ng serbisyo ng orchestrator (Python/Flask, mahigit 1,500 linya)
  - 3 espesyalisadong implementasyon ng agent (Research, Writer, Editor)
  - Integrasyon ng Service Bus para sa paglalagay ng mensahe sa queue
  - Pamamahala ng estado gamit ang Cosmos DB para sa mga distributed system
  - 6 na Mermaid diagram na nagpapakita ng mga interaksiyon ng agent
  - 3 mas masusing pagsasanay (paghawak sa timeout, lohika ng muling pagsubok, circuit breaker)
  - Pagkakahati-hati ng gastos ($240-565/buwan) kasama ang mga estratehiya sa pag-optimize
  - Integrasyon ng Application Insights para sa monitoring

#### Pinahusay
- **Kabanata Bago ang Deployment**: May kasama na ngayong komprehensibong mga pattern ng monitoring at koordinasyon
- **Kabanata sa Pagsisimula**: Pinahusay gamit ang mga propesyonal na pattern ng pagpapatotoo
- **Kahandaan para sa Produksiyon**: Komprehensibong saklaw mula seguridad hanggang observability
- **Balangkas ng Kurso**: In-update upang tukuyin ang mga bagong aralin sa Kabanata 3 at 6

#### Mga Binago
- **Pag-usad ng Pag-aaral**: Mas mahusay na pagsasama ng seguridad at monitoring sa buong kurso
- **Kalidad ng Dokumentasyon**: Mga pare-parehong pamantayang A-grade (95-97%) sa mga bagong aralin
- **Mga Pattern para sa Produksiyon**: Komprehensibong saklaw mula simula hanggang wakas para sa mga deployment sa enterprise

#### Pinahusay
- **Karanasan ng Developer**: Malinaw na landas mula sa development hanggang monitoring sa produksiyon
- **Mga Pamantayan sa Seguridad**: Mga propesyonal na pattern para sa pamamahala ng pagpapatotoo at mga lihim
- **Observability**: Kumpletong integrasyon ng Application Insights sa AZD
- **Mga AI workload**: Espesyal na monitoring para sa Microsoft Foundry Models at mga multi-agent system

#### Na-validate
- ✅ May kumpletong gumaganang code ang lahat ng aralin (hindi lang mga snippet)
- ✅ May mga Mermaid diagram para sa biswal na pag-aaral (19 sa kabuuan sa 3 aralin)
- ✅ May mga praktikal na pagsasanay na may mga hakbang sa beripikasyon (9 sa kabuuan)
- ✅ Mga Bicep template na handa para sa produksiyon at maaaring i-deploy gamit ang `azd up`
- ✅ Pagsusuri ng gastos at mga estratehiya sa pag-optimize
- ✅ Mga gabay sa pag-troubleshoot at pinakamahusay na kasanayan
- ✅ Mga checkpoint ng kaalaman na may mga utos sa beripikasyon

#### Mga Resulta ng Pagmamarka sa Dokumentasyon
- **docs/pre-deployment/application-insights.md**: - Komprehensibong gabay sa monitoring
- **docs/getting-started/authsecurity.md**: - Mga propesyonal na pattern sa seguridad
- **docs/pre-deployment/coordination-patterns.md**: - Mas masusing arkitektura ng multi-agent
- **Pangkalahatang Bagong Nilalaman**: - Pare-parehong mataas na pamantayan ng kalidad

#### Teknikal na Implementasyon
- **Application Insights**: Log Analytics + pasadyang telemetry + distributed tracing
- **Pagpapatotoo**: Mga pattern ng Managed Identity + Key Vault + RBAC
- **Maraming Ahente**: Service Bus + Cosmos DB + Container Apps + orchestration
- **Pagsubaybay**: Mga live na sukatan + Kusto query + alerto + dashboard
- **Pamamahala ng Gastos**: Mga estratehiya sa sampling, patakaran sa pagpapanatili, mga kontrol sa badyet

### [v3.7.0] - 2025-11-19

#### Mga Pagpapahusay sa Kalidad ng Dokumentasyon at Bagong Halimbawa ng Microsoft Foundry Models
**Pinahusay ng bersiyong ito ang kalidad ng dokumentasyon sa buong repository at nagdagdag ng kumpletong halimbawa ng deployment ng Microsoft Foundry Models na may interface ng chat na gpt-4.1.**

#### Idinagdag
- **🤖 Halimbawa ng Chat ng Microsoft Foundry Models**: Kumpletong deployment ng gpt-4.1 na may gumaganang implementasyon sa `examples/azure-openai-chat/`:
  - Kumpletong imprastraktura ng Microsoft Foundry Models (Deployment ng modelong gpt-4.1)
  - Interface ng chat sa command line gamit ang Python at kasaysayan ng pag-uusap
  - Integrasyon ng Key Vault para sa ligtas na pag-iimbak ng API key
  - Pagsubaybay sa paggamit ng token at pagtantiya ng gastos
  - Paglilimita sa rate at pangangasiwa ng error
  - Komprehensibong README na may gabay sa deployment na 35-45 minuto
  - 11 file na handa para sa produksyon (Mga Bicep template, Python app, configuration)
- **📚 Mga Gawaing Pampagsasanay sa Dokumentasyon**: Nagdagdag ng mga praktikal na pagsasanay sa gabay sa configuration:
  - Pagsasanay 1: Configuration para sa maraming environment (15 minuto)
  - Pagsasanay 2: Pagsasanay sa pamamahala ng lihim (10 minuto)
  - Malinaw na pamantayan ng tagumpay at mga hakbang sa beripikasyon
- **✅ Pagberipika ng Deployment**: Nagdagdag ng seksyon ng beripikasyon sa gabay sa deployment:
  - Mga pamamaraan ng pagsusuri sa kalusugan
  - Checklist ng pamantayan ng tagumpay
  - Mga inaasahang output para sa lahat ng command sa deployment
  - Mabilisang sanggunian sa pag-troubleshoot

#### Pinahusay
- **mga halimbawa/README.md**: In-update upang makamit ang gradong A sa kalidad (93%):
  - Idinagdag ang azure-openai-chat sa lahat ng kaugnay na seksyon
  - In-update ang bilang ng mga lokal na halimbawa mula 3 tungo sa 4
  - Idinagdag sa talahanayan ng Mga Halimbawa ng AI Application
  - Isinama sa Mabilisang Pagsisimula para sa mga Intermedyang User
  - Idinagdag sa seksyon ng Mga Template ng Microsoft Foundry
  - In-update ang Comparison Matrix at mga seksyon ng pagtukoy sa teknolohiya
- **Kalidad ng Dokumentasyon**: Pinahusay mula B+ (87%) → A- (92%) sa buong folder ng docs:
  - Idinagdag ang mga inaasahang output sa mahahalagang halimbawa ng command
  - Isinama ang mga hakbang sa beripikasyon para sa mga pagbabago sa configuration
  - Pinahusay ang praktikal na pagkatuto sa pamamagitan ng mga hands-on na pagsasanay

#### Binago
- **Pagkakasunod-sunod ng Pagkatuto**: Mas mahusay na pagsasama ng mga halimbawa ng AI para sa mga intermedyang mag-aaral
- **Istruktura ng Dokumentasyon**: Mas praktikal na mga pagsasanay na may malinaw na kinalabasan
- **Proseso ng Beripikasyon**: Nagdagdag ng tahasang pamantayan ng tagumpay sa mahahalagang daloy ng trabaho

#### Pinahusay
- **Karanasan ng Developer**: Tumatagal na ngayon ng 35-45 minuto ang deployment ng Microsoft Foundry Models (kumpara sa 60-90 minuto para sa mas masasalimuot na alternatibo)
- **Pagiging Malinaw sa Gastos**: Malinaw na mga tantiya sa gastos ($50-200/buwan) para sa halimbawa ng Microsoft Foundry Models
- **Landas ng Pagkatuto**: May malinaw na panimulang punto ang mga developer ng AI sa azure-openai-chat
- **Mga Pamantayan sa Dokumentasyon**: Pare-parehong mga inaasahang output at hakbang sa beripikasyon

#### Napatunayan
- ✅ Ganap na gumagana ang halimbawa ng Microsoft Foundry Models gamit ang `azd up`
- ✅ Tama ang syntax ng lahat ng 11 file ng implementasyon
- ✅ Tumutugma ang mga tagubilin sa README sa aktuwal na karanasan sa deployment
- ✅ Na-update ang mga link sa dokumentasyon sa mahigit 8 lokasyon
- ✅ Tumpak na ipinapakita ng index ng mga halimbawa ang 4 na lokal na halimbawa
- ✅ Walang dobleng panlabas na link sa mga talahanayan
- ✅ Tama ang lahat ng sanggunian sa nabigasyon

#### Teknikal na Implementasyon
- **Arkitektura ng Microsoft Foundry Models**: Pattern ng gpt-4.1 + Key Vault + Container Apps
- **Seguridad**: Handa para sa Managed Identity, nasa Key Vault ang mga lihim
- **Pagsubaybay**: Integrasyon ng Application Insights
- **Pamamahala ng Gastos**: Pagsubaybay sa token at pag-optimize ng paggamit
- **Deployment**: Iisang `azd up` command para sa kumpletong pag-setup

### [v3.6.0] - 2025-11-19

#### Pangunahing Update: Mga Halimbawa ng Deployment ng Container App
**Ipinapakilala ng bersiyong ito ang komprehensibo at handa-para-sa-produksyon na mga halimbawa ng deployment ng container application gamit ang Azure Developer CLI (AZD), kasama ang kumpletong dokumentasyon at integrasyon sa landas ng pagkatuto.**

#### Idinagdag
- **🚀 Mga Halimbawa ng Container App**: Mga bagong lokal na halimbawa sa `examples/container-app/`:
  - [Pangunahing Gabay](examples/container-app/README.md): Kumpletong pangkalahatang-ideya ng mga deployment ng container, mabilisang pagsisimula, produksyon, at mga mas advanced na pattern
  - [Simpleng Flask API](../../examples/container-app/simple-flask-api): REST API para sa mga baguhan, na may scale-to-zero, health probe, pagsubaybay, at pag-troubleshoot
  - [Arkitektura ng Microservices](../../examples/container-app/microservices): Deployment ng maraming serbisyo na handa para sa produksyon (API Gateway, Product, Order, User, Notification), asynchronous na pagmemensahe, Service Bus, Cosmos DB, Azure SQL, distributed tracing, blue-green/canary deployment
- **Mga Pinakamahusay na Kasanayan**: Seguridad, pagsubaybay, pag-optimize ng gastos, at CI/Gabay sa CD para sa mga workload na containerized
- **Mga Halimbawa ng Code**: Kumpleto `azure.yaml`, mga Bicep template, at mga implementasyon ng serbisyo sa maraming wika (Python, Node.js, C#, Go)
- **Pagsubok at Pag-troubleshoot**: Mga senaryo ng end-to-end na pagsubok, mga command sa pagsubaybay, gabay sa pag-troubleshoot

#### Binago
- **README.md**: In-update upang itampok at i-link ang mga bagong halimbawa ng container app sa ilalim ng "Mga Lokal na Halimbawa - Mga Container Application"
- **mga halimbawa/README.md**: In-update upang itampok ang mga halimbawa ng container app, magdagdag ng mga entry sa comparison matrix, at baguhin ang mga sanggunian sa teknolohiya at/arkitektura
- **Balangkas ng Kurso at Gabay sa Pag-aaral**: In-update upang tukuyin ang mga bagong halimbawa ng container app at mga pattern ng deployment sa mga kaugnay na kabanata

#### Napatunayan
- ✅ Maaaring i-deploy ang lahat ng bagong halimbawa gamit ang `azd up` at sumusunod ang mga ito sa pinakamahuhusay na kasanayan
- ✅ Na-update ang mga cross-link at nabigasyon ng dokumentasyon
- ✅ Sumasaklaw ang mga halimbawa mula sa mga senaryo para sa baguhan hanggang sa advanced, kabilang ang mga production microservice

#### Mga Tala
- **Saklaw**: Dokumentasyon at mga halimbawa sa Ingles lamang
- **Mga Susunod na Hakbang**: Palawakin pa gamit ang mga karagdagang advanced na pattern ng container at automation ng CI/CD sa mga susunod na release

### [v3.5.0] - 2025-11-19

#### Pagpapalit ng Pangalan ng Produkto: Microsoft Foundry
**Ipinatutupad ng bersiyong ito ang komprehensibong pagpapalit ng pangalan ng produkto mula "Microsoft Foundry" tungo sa "Microsoft Foundry" sa lahat ng dokumentasyon sa Ingles, alinsunod sa opisyal na pagpapalit ng pangalan ng Microsoft.**

#### Binago
- **🔄 Pag-update ng Pangalan ng Produkto**: Kumpletong pagpapalit ng pangalan mula "Microsoft Foundry" tungo sa "Microsoft Foundry"
  - In-update ang lahat ng sanggunian sa dokumentasyon sa Ingles sa `docs/` folder
  - Pinalitan ang pangalan ng folder: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Pinalitan ang pangalan ng file: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Kabuuan: Na-update ang 23 sanggunian sa nilalaman sa 7 file ng dokumentasyon

- **📁 Mga Pagbabago sa Istruktura ng Folder**:
  - `docs/ai-foundry/` pinalitan ang pangalan bilang `docs/microsoft-foundry/`
  - Na-update ang lahat ng cross-reference upang ipakita ang bagong istruktura ng folder
  - Napatunayan ang mga link sa nabigasyon sa buong dokumentasyon

- **📄 Mga Pagpapalit ng Pangalan ng File**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Na-update ang lahat ng panloob na link upang tumukoy sa bagong pangalan ng file

#### Mga Na-update na File
- **Dokumentasyon ng Kabanata** (7 file):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 3 update sa mga link ng nabigasyon
  - `docs/microsoft-foundry/ai-workshop-lab.md` - Na-update ang 4 na sanggunian sa pangalan ng produkto
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Gumagamit na ng Microsoft Foundry (mula sa mga naunang update)
  - `docs/microsoft-foundry/production-ai-practices.md` - Na-update ang 3 sanggunian (pangkalahatang-ideya, puna ng komunidad, dokumentasyon)
  - `docs/getting-started/azd-basics.md` - Na-update ang 4 na link na cross-reference
  - `docs/getting-started/first-project.md` - Na-update ang 2 link sa nabigasyon ng kabanata
  - `docs/getting-started/installation.md` - Na-update ang 2 link sa susunod na kabanata
  - `docs/troubleshooting/ai-troubleshooting.md` - Na-update ang 3 sanggunian (nabigasyon, komunidad sa Discord)
  - `docs/troubleshooting/common-issues.md` - Na-update ang 1 link sa nabigasyon
  - `docs/troubleshooting/debugging.md` - Na-update ang 1 link sa nabigasyon

- **Mga File ng Istruktura ng Kurso** (2 file):
  - `README.md` - Na-update ang 17 sanggunian (pangkalahatang-ideya ng kurso, mga pamagat ng kabanata, seksyon ng mga template, mga pananaw ng komunidad)
  - `course-outline.md` - Na-update ang 14 na sanggunian (pangkalahatang-ideya, mga layunin sa pagkatuto, mga mapagkukunan ng kabanata)

#### Napatunayan
- ✅ Wala nang natitirang sanggunian sa path ng folder na "ai-foundry" sa mga dokumentong Ingles
- ✅ Wala nang natitirang sanggunian sa pangalan ng produktong "Microsoft Foundry" sa mga dokumentong Ingles
- ✅ Gumagana ang lahat ng link sa nabigasyon sa bagong istruktura ng folder
- ✅ Matagumpay na napalitan ang mga pangalan ng file at folder
- ✅ Napatunayan ang mga cross-reference sa pagitan ng mga kabanata

#### Mga Tala
- **Saklaw**: Inilapat ang mga pagbabago sa dokumentasyong Ingles sa `docs/` folder lamang
- **Mga Pagsasalin**: Mga folder ng pagsasalin (`translations/`) hindi na-update sa bersiyong ito
- **Workshop**: Mga materyal ng workshop (`workshop/`) hindi na-update sa bersiyong ito
- **Mga Halimbawa**: Maaaring gumagamit pa rin ng dating pagpapangalan ang mga file ng halimbawa (aayusin sa susunod na update)
- **Mga Panlabas na Link**: Hindi binago ang mga panlabas na URL at sanggunian sa GitHub repository

#### Gabay sa Paglipat para sa mga Contributor
Kung mayroon kang mga lokal na branch o dokumentasyong tumutukoy sa lumang istruktura:
1. I-update ang mga sanggunian sa folder: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. I-update ang mga sanggunian sa file: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Palitan ang pangalan ng produkto: "Microsoft Foundry" → "Microsoft Foundry"
4. Tiyaking gumagana pa rin ang lahat ng panloob na link ng dokumentasyon

---

### [v3.4.0] - 2025-10-24

#### Mga Pagpapahusay sa Preview at Pagberipika ng Imprastraktura
**Ipinapakilala ng bersiyong ito ang komprehensibong suporta para sa bagong preview feature ng Azure Developer CLI at pinapahusay ang karanasan ng user sa workshop.**

#### Idinagdag
- **🧪 Dokumentasyon ng Feature na azd provision --preview**: Komprehensibong pagsaklaw sa bagong kakayahang mag-preview ng imprastraktura
  - Sanggunian sa command at mga halimbawa ng paggamit sa cheat sheet
  - Detalyadong integrasyon sa gabay sa provisioning, kasama ang mga gamit at benepisyo
  - Integrasyon ng pagsusuri bago magsimula para sa mas ligtas na beripikasyon ng deployment
  - Mga update sa gabay sa pagsisimula na may mga kasanayan sa deployment na inuuna ang kaligtasan
- **🚧 Banner ng Katayuan ng Workshop**: Propesyonal na HTML banner na nagpapakita ng katayuan ng pagbuo ng workshop
  - Disenyong gradient na may mga palatandaan ng konstruksyon para sa malinaw na komunikasyon sa user
  - Timestamp ng huling update para sa pagiging malinaw
  - Disenyong tumutugon sa mobile para sa lahat ng uri ng device

#### Pinahusay
- **Kaligtasan ng Imprastraktura**: Isinama ang pagpapagana ng preview sa buong dokumentasyon ng deployment
- **Pagberipika Bago ang Deployment**: May kasama na ngayong pagsubok ng preview ng imprastraktura ang mga awtomatikong script
- **Daloy ng Trabaho ng Developer**: In-update ang pagkakasunod-sunod ng mga command upang isama ang preview bilang pinakamahusay na kasanayan
- **Karanasan sa Workshop**: Malinaw na ipinaalam sa mga user ang katayuan ng pagbuo ng nilalaman

#### Binago
- **Pinakamahuhusay na Kasanayan sa Deployment**: Inirerekomenda na ngayon ang daloy ng trabaho na unahin ang preview
- **Daloy ng Dokumentasyon**: Inilipat sa mas maagang bahagi ng proseso ng pagkatuto ang beripikasyon ng imprastraktura
- **Presentasyon ng Workshop**: Propesyonal na komunikasyon ng katayuan na may malinaw na iskedyul ng pagbuo

#### Pinahusay
- **Pamamaraang Inuuna ang Kaligtasan**: Maaari nang beripikahin ang mga pagbabago sa imprastraktura bago ang deployment
- **Pakikipagtulungan ng Koponan**: Maaaring ibahagi ang mga resulta ng preview para sa pagsusuri at pag-apruba
- **Kamalayan sa Gastos**: Mas mahusay na pagkaunawa sa mga gastos sa resource bago ang provisioning
- **Pagbawas ng Panganib**: Nabawasan ang mga pagkabigo sa deployment sa pamamagitan ng paunang beripikasyon

#### Teknikal na Implementasyon
- **Integrasyon sa Maraming Dokumento**: Idinokumento ang feature na preview sa 4 na mahahalagang file
- **Mga Pattern ng Command**: Pare-parehong syntax at mga halimbawa sa buong dokumentasyon
- **Integrasyon ng Pinakamahuhusay na Kasanayan**: Isinama ang preview sa mga daloy ng beripikasyon at script
- **Mga Biswal na Palatandaan**: Malinaw na mga markang BAGONG feature para madaling makita

#### Imprastraktura ng Workshop
- **Komunikasyon ng Katayuan**: Propesyonal na HTML banner na may gradient na estilo
- **Karanasan ng User**: Pinipigilan ng malinaw na katayuan ng pagbuo ang pagkalito
- **Propesyonal na Presentasyon**: Pinananatili ang kredibilidad ng repository habang nililinaw ang mga inaasahan
- **Pagiging Malinaw sa Iskedyul**: Timestamp ng huling update noong Oktubre 2025 para sa pananagutan

### [v3.3.0] - 2025-09-24

#### Pinahusay na mga Materyal ng Workshop at Interaktibong Karanasan sa Pagkatuto
**Ipinapakilala ng bersiyong ito ang komprehensibong mga materyal ng workshop na may mga interaktibong gabay na nakabatay sa browser at organisadong mga landas sa pagkatuto.**

#### Idinagdag
- **🎥 Interaktibong Gabay sa Workshop**: Karanasan sa workshop na nakabatay sa browser na may kakayahang mag-preview ng MkDocs
- **📝 Mga Organisadong Tagubilin sa Workshop**: Gabay na landas sa pagkatuto na may 7 hakbang, mula pagtuklas hanggang pagpapasadya
  - 0-Introduction: Pangkalahatang-ideya at pag-setup ng workshop
  - 1-Select-AI-Template: Proseso ng pagtuklas at pagpili ng template
  - 2-Validate-AI-Template: Mga pamamaraan ng deployment at beripikasyon
  - 3-Deconstruct-AI-Template: Pag-unawa sa arkitektura ng template
  - 4-Configure-AI-Template: Configuration at pagpapasadya
  - 5-Customize-AI-Template: Mga advanced na pagbabago at pag-ulit
  - 6-Teardown-Infrastructure: Paglilinis at pamamahala ng resource
  - 7-Wrap-up: Buod at mga susunod na hakbang
- **🛠️ Mga Tool ng Workshop**: Configuration ng MkDocs na may temang Material para sa pinahusay na karanasan sa pagkatuto
- **🎯 Hands-On na Landas sa Pagkatuto**: Pamamaraan na may 3 hakbang (Pagtuklas → Deployment → Pagpapasadya)
- **📱 Integrasyon ng GitHub Codespaces**: Madaling pag-setup ng kapaligiran sa pagbuo

#### Pinahusay
- **AI Workshop Lab**: Pinalawak upang magbigay ng komprehensibong organisadong karanasan sa pagkatuto na 2-3 oras
- **Dokumentasyon ng Workshop**: Propesyonal na presentasyon na may nabigasyon at mga biswal na pantulong
- **Pag-unlad sa Pagkatuto**: Malinaw na gabay sa bawat hakbang mula pagpili ng template hanggang deployment sa produksyon
- **Karanasan ng Developer**: Pinagsamang mga tool para sa mas episyenteng daloy ng trabaho sa pagbuo

#### Pinahusay
- **Accessibility**: Interface na nakabatay sa browser na may paghahanap, kakayahang kumopya, at pagpapalit ng tema
- **Pagkatutong Ayon sa Sariling Bilis**: Flexible na istruktura ng workshop na angkop sa iba't ibang bilis ng pagkatuto
- **Praktikal na Aplikasyon**: Mga totoong senaryo ng deployment ng AI template
- **Integrasyon ng Komunidad**: Integrasyon ng Discord para sa suporta at pakikipagtulungan sa workshop

#### Mga Feature ng Workshop
- **Built-in na Paghahanap**: Mabilisang pagtuklas ng keyword at aralin
- **Kopyahin ang mga Bloke ng Code**: Pag-andar ng pagkopya sa pag-hover para sa lahat ng halimbawa ng code
- **Pagpapalit ng Tema**: Madilim/suporta sa maliwanag na mode para sa iba't ibang kagustuhan
- **Mga Biswal na Asset**: Mga screenshot at diagram para sa mas madaling pag-unawa
- **Pagsasama ng Tulong**: Direktang access sa Discord para sa suporta ng komunidad

### [v3.2.0] - 2025-09-17

#### Malaking Pagbabago sa Istruktura ng Nabigasyon at Sistema ng Pagkatutong Batay sa mga Kabanata
**Ipinapakilala ng bersiyong ito ang komprehensibong istruktura ng pagkatuto batay sa mga kabanata, na may pinahusay na nabigasyon sa buong repositoryo.**

#### Idinagdag
- **📚 Sistema ng Pagkatutong Batay sa mga Kabanata**: Inayos muli ang buong kurso bilang 8 sunod-sunod na kabanata sa pagkatuto
  - Kabanata 1: Mga Saligan at Mabilis na Pagsisimula (⭐ - 30-45 minuto)
  - Kabanata 2: Pagbuo na Inuuna ang AI (⭐⭐ - 1-2 oras)
  - Kabanata 3: Pag-configure at Pagpapatotoo (⭐⭐ - 45-60 minuto)
  - Kabanata 4: Imprastraktura bilang Code at Pag-deploy (⭐⭐⭐ - 1-1.5 oras)
  - Kabanata 5: Mga Solusyon sa Multi-Agent na AI (⭐⭐⭐⭐ - 2-3 oras)
  - Kabanata 6: Pagpapatunay at Pagpaplano Bago ang Pag-deploy (⭐⭐ - 1 oras)
  - Kabanata 7: Pag-troubleshoot at Pag-debug (⭐⭐ - 1-1.5 oras)
  - Kabanata 8: Mga Pattern para sa Produksyon at Enterprise (⭐⭐⭐⭐ - 2-3 oras)
- **📚 Komprehensibong Sistema ng Nabigasyon**: Pare-parehong mga header at footer ng nabigasyon sa lahat ng dokumentasyon
- **🎯 Pagsubaybay sa Pag-usad**: Checklist sa pagkumpleto ng kurso at sistema ng pagpapatunay sa pagkatuto
- **🗺️ Gabay sa Landas ng Pagkatuto**: Malinaw na mga panimulang punto para sa iba't ibang antas ng karanasan at layunin
- **🔗 Nabigasyong may mga Sangguniang Krus**: Malinaw na naka-link ang mga kaugnay na kabanata at paunang kailangan

#### Pinahusay
- **Istruktura ng README**: Ginawang organisadong plataporma ng pagkatuto na may pagsasaayos batay sa mga kabanata
- **Nabigasyon sa Dokumentasyon**: May konteksto na ngayon ang kabanata at gabay sa pag-usad sa bawat pahina
- **Pagsasaayos ng mga Template**: Itinalaga ang mga halimbawa at template sa naaangkop na mga kabanata ng pagkatuto
- **Pagsasama ng mga Sanggunian**: Iniugnay ang mga cheat sheet, FAQ, at gabay sa pag-aaral sa mga nauugnay na kabanata
- **Pagsasama ng Workshop**: Iniugnay ang mga hands-on lab sa mga layunin ng pagkatuto sa maraming kabanata

#### Binago
- **Pag-usad sa Pagkatuto**: Mula sa sunod-sunod na dokumentasyon, ginawa itong flexible na pagkatutong batay sa mga kabanata
- **Paglalagay ng Gabay sa Pag-configure**: Inilipat ang gabay sa pag-configure sa Kabanata 3 para sa mas mahusay na daloy ng pagkatuto
- **Pagsasama ng Nilalaman tungkol sa AI**: Mas mahusay na isinama ang nilalamang partikular sa AI sa buong paglalakbay sa pagkatuto
- **Nilalaman para sa Produksyon**: Pinagsama-sama ang mga advanced na pattern sa Kabanata 8 para sa mga nag-aaral ng enterprise

#### Pinahusay
- **Karanasan ng Gumagamit**: Malinaw na mga breadcrumb sa nabigasyon at mga palatandaan ng pag-usad sa mga kabanata
- **Accessibility**: Pare-parehong mga pattern sa nabigasyon para mas madaling malibot ang kurso
- **Propesyonal na Presentasyon**: Istruktura ng kursong gaya sa unibersidad na angkop para sa pagsasanay sa akademya at korporasyon
- **Episyensya ng Pagkatuto**: Mas kaunting oras ang kailangan para mahanap ang kaugnay na nilalaman dahil sa pinahusay na pagsasaayos

#### Teknikal na Implementasyon
- **Mga Header ng Nabigasyon**: Pinag-isa ang nabigasyon sa mga kabanata sa mahigit 40 file ng dokumentasyon
- **Nabigasyon sa Footer**: Pare-parehong gabay sa pag-usad at mga palatandaan ng pagkumpleto ng kabanata
- **Pag-uugnay ng mga Pahina**: Komprehensibong sistema ng panloob na pag-uugnay na nagdurugtong sa mga kaugnay na konsepto
- **Pagmamapa ng mga Kabanata**: Malinaw na iniugnay ang mga template at halimbawa sa mga layunin ng pagkatuto

#### Pagpapahusay sa Gabay sa Pag-aaral
- **📚 Komprehensibong mga Layunin sa Pagkatuto**: Inayos muli ang gabay sa pag-aaral upang umayon sa sistemang may 8 kabanata
- **🎯 Pagtatasa Batay sa mga Kabanata**: May mga partikular na layunin sa pagkatuto at praktikal na pagsasanay ang bawat kabanata
- **📋 Pagsubaybay sa Pag-usad**: Lingguhang iskedyul ng pagkatuto na may nasusukat na resulta at mga checklist sa pagkumpleto
- **❓ Mga Tanong sa Pagtatasa**: Mga tanong sa pagpapatunay ng kaalaman para sa bawat kabanata na may mga propesyonal na resulta
- **🛠️ Mga Praktikal na Pagsasanay**: Mga hands-on na aktibidad na may totoong sitwasyon ng pag-deploy at pag-troubleshoot
- **📊 Pag-usad ng mga Kasanayan**: Malinaw na pag-angat mula sa mga batayang konsepto tungo sa mga pattern para sa enterprise, na nakatuon sa pag-unlad ng karera
- **🎓 Balangkas ng Sertipikasyon**: Mga resulta ng propesyonal na pag-unlad at sistema ng pagkilala ng komunidad
- **⏱️ Pamamahala ng Takdang Panahon**: Nakaayos na 10-linggong plano sa pagkatuto na may pagpapatunay sa mga milestone

### [v3.1.0] - 2025-09-17

#### Pinahusay na mga Solusyon sa Multi-Agent na AI
**Pinahusay ng bersiyong ito ang solusyon sa retail na multi-agent gamit ang mas mahusay na pagpapangalan sa mga agent at pinahusay na dokumentasyon.**

#### Binago
- **Terminolohiya ng Multi-Agent**: Pinalitan ang "Cora agent" ng "Customer agent" sa buong solusyon sa retail na multi-agent para mas madaling maunawaan
- **Arkitektura ng Agent**: In-update ang lahat ng dokumentasyon, ARM template, at halimbawa ng code upang gumamit ng pare-parehong pangalang "Customer agent"
- **Mga Halimbawa ng Pag-configure**: Pina-moderno ang mga pattern ng pag-configure ng agent gamit ang mga na-update na pamantayan sa pagpapangalan
- **Pagkakapare-pareho ng Dokumentasyon**: Tiniyak na gumagamit ang lahat ng sanggunian ng mga propesyonal at mapaglarawang pangalan ng agent

#### Pinahusay
- **Pakete ng ARM Template**: In-update ang retail-multiagent-arm-template upang gumamit ng mga sanggunian sa Customer agent
- **Mga Diagram ng Arkitektura**: In-update ang mga Mermaid diagram gamit ang mga bagong pangalan ng agent
- **Mga Halimbawa ng Code**: Gumagamit na ngayon ang mga Python class at halimbawa ng implementasyon ng pangalang CustomerAgent
- **Mga Variable ng Kapaligiran**: In-update ang lahat ng script sa pag-deploy upang gamitin ang CUSTOMER_AGENT_NAME mga pamantayan

#### Pinahusay
- **Karanasan ng Developer**: Mas malinaw na mga tungkulin at responsibilidad ng agent sa dokumentasyon
- **Kahandaan para sa Produksyon**: Mas mahusay na pag-aayon sa mga pamantayan sa pagpapangalan ng enterprise
- **Mga Materyal sa Pagkatuto**: Mas madaling maunawaang pangalan ng agent para sa mga layuning pang-edukasyon
- **Pagiging Madaling Gamitin ng Template**: Pinadaling pag-unawa sa mga tungkulin ng agent at mga pattern ng pag-deploy

#### Mga Teknikal na Detalye
- In-update ang mga Mermaid diagram ng arkitektura upang gumamit ng mga sanggunian sa CustomerAgent
- Pinalitan ang mga pangalan ng CoraAgent class ng CustomerAgent sa mga halimbawa ng Python
- Binago ang mga JSON configuration ng ARM template upang gamitin ang uri ng agent na "customer"
- In-update ang mga variable ng kapaligiran mula sa CORA_AGENT_* patungong CUSTOMER_AGENT_* na mga pattern
- In-update ang lahat ng command sa pag-deploy at configuration ng container

### [v3.0.0] - 2025-09-12

#### Malalaking Pagbabago - Pokus sa mga AI Developer at Pagsasama ng Microsoft Foundry
**Ginagawa ng bersiyong ito ang repositoryo bilang komprehensibong sanggunian sa pagkatutong nakatuon sa AI, na isinama sa Microsoft Foundry.**

#### Idinagdag
- **🤖 Landas ng Pagkatutong Inuuna ang AI**: Ganap na inayos muli upang bigyang-priyoridad ang mga AI developer at engineer
- **Gabay sa Pagsasama ng Microsoft Foundry**: Komprehensibong dokumentasyon para sa pagkonekta ng AZD sa mga serbisyo ng Microsoft Foundry
- **Mga Pattern sa Pag-deploy ng AI Model**: Detalyadong gabay tungkol sa pagpili ng modelo, pag-configure, at mga estratehiya sa pag-deploy para sa produksyon
- **AI Workshop Lab**: 2-3 oras na hands-on workshop para gawing mga solusyong maaaring i-deploy gamit ang AZD ang mga AI application
- **Mga Pinakamahusay na Kasanayan para sa AI sa Produksyon**: Mga pattern na handa para sa enterprise upang palakihin, subaybayan, at protektahan ang mga AI workload
- **Gabay sa Partikular na Pag-troubleshoot ng AI**: Komprehensibong pag-troubleshoot para sa Microsoft Foundry Models, Cognitive Services, at mga isyu sa pag-deploy ng AI
- **Gallery ng mga AI Template**: Piniling koleksiyon ng mga Microsoft Foundry template na may mga antas ng pagiging kumplikado
- **Mga Materyal sa Workshop**: Kumpletong istruktura ng workshop na may mga hands-on lab at sangguniang materyal

#### Pinahusay
- **Istruktura ng README**: Nakatuon sa mga AI developer at may datos na 45% na interes mula sa komunidad ng Microsoft Foundry Discord
- **Mga Landas sa Pagkatuto**: May nakalaang paglalakbay para sa mga AI developer, kasabay ng mga tradisyonal na landas para sa mga estudyante at DevOps engineer
- **Mga Rekomendasyon sa Template**: Mga tampok na AI template, kabilang ang azure-search-openai-demo, contoso-chat, at openai-chat-app-quickstart
- **Pagsasama sa Komunidad**: Pinahusay na suporta ng komunidad sa Discord, na may mga channel at talakayang partikular sa AI

#### Pokus sa Seguridad at Produksyon
- **Mga Pattern ng Managed Identity**: Mga configuration ng pagpapatotoo at seguridad na partikular sa AI
- **Pag-optimize ng Gastos**: Pagsubaybay sa paggamit ng token at pagkontrol sa badyet para sa mga AI workload
- **Pag-deploy sa Maraming Rehiyon**: Mga estratehiya para sa pandaigdigang pag-deploy ng AI application
- **Pagsubaybay sa Pagganap**: Mga sukatan na partikular sa AI at pagsasama sa Application Insights

#### Kalidad ng Dokumentasyon
- **Sunod-sunod na Istruktura ng Kurso**: Lohikal na pag-usad mula sa baguhan tungo sa mga advanced na pattern ng pag-deploy ng AI
- **Mga Napatunayang URL**: Napatunayan at naa-access ang lahat ng link sa mga panlabas na repositoryo
- **Kumpletong Sanggunian**: Napatunayan at gumagana ang lahat ng link sa panloob na dokumentasyon
- **Handa para sa Produksyon**: Mga pattern ng pag-deploy para sa enterprise na may mga halimbawa mula sa totoong sitwasyon

### [v2.0.0] - 2025-09-09

#### Malalaking Pagbabago - Muling Pagsasaayos ng Repositoryo at Propesyonal na Pagpapahusay
**Kinakatawan ng bersiyong ito ang malaking pagbabago sa istruktura ng repositoryo at presentasyon ng nilalaman.**

#### Idinagdag
- **Nakaayos na Balangkas sa Pagkatuto**: May mga seksiyong Panimula, Mga Layunin sa Pagkatuto, at Mga Kinalabasan ng Pagkatuto na ngayon ang lahat ng pahina ng dokumentasyon
- **Sistema ng Nabigasyon**: Idinagdag ang mga link sa Nakaraan/at Susunod na Aralin sa buong dokumentasyon upang gabayan ang pag-usad sa pagkatuto
- **Gabay sa Pag-aaral**: Komprehensibong study-guide.md na may mga layunin sa pagkatuto, pagsasanay, at materyal sa pagtatasa
- **Propesyonal na Presentasyon**: Inalis ang lahat ng emoji icon upang mapahusay ang accessibility at propesyonal na anyo
- **Pinahusay na Istruktura ng Nilalaman**: Pinahusay ang pagsasaayos at daloy ng mga materyal sa pagkatuto

#### Binago
- **Format ng Dokumentasyon**: Pinag-isa ang lahat ng dokumentasyon sa pare-parehong istrukturang nakatuon sa pagkatuto
- **Daloy ng Nabigasyon**: Ipinatupad ang lohikal na pag-usad sa lahat ng materyal sa pagkatuto
- **Presentasyon ng Nilalaman**: Inalis ang mga pandekorasyong elemento at pinalitan ng malinaw at propesyonal na pag-format
- **Istruktura ng mga Link**: In-update ang lahat ng panloob na link upang suportahan ang bagong sistema ng nabigasyon

#### Pinahusay
- **Accessibility**: Inalis ang pagdepende sa emoji upang mas maging tugma sa mga screen reader
- **Propesyonal na Anyo**: Malinis na presentasyong pang-akademiko na angkop para sa pagkatuto sa enterprise
- **Karanasan sa Pagkatuto**: Nakaayos na pamamaraan na may malinaw na mga layunin at kinalabasan para sa bawat aralin
- **Pagsasaayos ng Nilalaman**: Mas mahusay na lohikal na daloy at ugnayan ng magkakaugnay na paksa

### [v1.0.0] - 2025-09-09

#### Unang Release - Komprehensibong AZD Learning Repository

#### Idinagdag
- **Pangunahing Istruktura ng Dokumentasyon**
  - Kumpletong serye ng gabay sa pagsisimula
  - Komprehensibong dokumentasyon sa pag-deploy at paglalaan ng mga resource
  - Detalyadong sanggunian sa pag-troubleshoot at mga gabay sa pag-debug
  - Mga tool at pamamaraan sa pagpapatunay bago ang pag-deploy

- **Modyul sa Pagsisimula**
  - Mga Pangunahing Kaalaman sa AZD: Mga batayang konsepto at terminolohiya
  - Gabay sa Pag-install: Mga tagubilin sa pag-set up na partikular sa platform
  - Gabay sa Pag-configure: Pag-set up ng kapaligiran at pagpapatotoo
  - Tutorial sa Unang Proyekto: Sunod-sunod na hands-on na pagkatuto

- **Modyul sa Pag-deploy at Paglalaan ng mga Resource**
  - Gabay sa Pag-deploy: Kumpletong dokumentasyon ng daloy ng trabaho
  - Gabay sa Paglalaan ng mga Resource: Infrastructure as Code gamit ang Bicep
  - Mga pinakamahusay na kasanayan para sa mga pag-deploy sa produksyon
  - Mga pattern ng arkitekturang may maraming serbisyo

- **Modyul sa Pagpapatunay Bago ang Pag-deploy**
  - Pagpaplano ng Kapasidad: Pagpapatunay sa availability ng mga resource sa Azure
  - Pagpili ng SKU: Komprehensibong gabay sa mga service tier
  - Mga Pagsusuri Bago Ilunsad: Mga awtomatikong script ng pagpapatunay (PowerShell at Bash)
  - Mga tool sa pagtatantiya ng gastos at pagpaplano ng badyet

- **Modyul sa Pag-troubleshoot**
  - Mga Karaniwang Isyu: Mga problemang madalas maranasan at ang mga solusyon dito
  - Gabay sa Pag-debug: Mga sistematikong pamamaraan sa pag-troubleshoot
  - Mga advanced na pamamaraan at tool sa pagsusuri
  - Pagsubaybay at pag-optimize ng pagganap

- **Mga Resource at Sanggunian**
  - Cheat Sheet ng mga Command: Mabilisang sanggunian para sa mahahalagang command
  - Talahuluganan: Komprehensibong kahulugan ng mga termino at acronym
  - FAQ: Detalyadong sagot sa mga karaniwang tanong
  - Mga link sa panlabas na resource at koneksiyon sa komunidad

- **Mga Halimbawa at Template**
  - Halimbawa ng Simpleng Web Application
  - Template sa pag-deploy ng Static Website
  - Configuration ng Container Application
  - Mga pattern ng pagsasama ng database
  - Mga halimbawa ng arkitekturang microservices
  - Mga implementasyon ng serverless function

#### Mga Tampok
- **Suporta sa Maraming Platform**: Mga gabay sa pag-install at pag-configure para sa Windows, macOS, at Linux
- **Iba't Ibang Antas ng Kasanayan**: Dinisenyo ang nilalaman para sa lahat, mula sa mga estudyante hanggang sa mga propesyonal na developer
- **Praktikal na Pokus**: Mga hands-on na halimbawa at sitwasyon mula sa totoong mundo
- **Komprehensibong Saklaw**: Mula sa mga batayang konsepto hanggang sa mga advanced na pattern para sa enterprise
- **Pamamaraang Inuuna ang Seguridad**: Isinama ang mga pinakamahusay na kasanayan sa seguridad sa buong nilalaman
- **Pag-optimize ng Gastos**: Gabay para sa matipid na pag-deploy at pamamahala ng mga resource

#### Kalidad ng Dokumentasyon
- **Detalyadong mga Halimbawa ng Code**: Praktikal at nasubok na mga sample ng code
- **Mga Sunod-sunod na Tagubilin**: Malinaw at maisasagawang gabay
- **Komprehensibong Paghawak sa Error**: Pag-troubleshoot para sa mga karaniwang isyu
- **Pagsasama ng mga Pinakamahusay na Kasanayan**: Mga pamantayan at rekomendasyon ng industriya
- **Pagkakatugma ng Bersyon**: Napapanahon sa mga pinakabagong serbisyo ng Azure at feature ng azd

## Mga Nakaplanong Pagpapahusay sa Hinaharap

### Bersiyon 3.1.0 (Nakaplano)
#### Pagpapalawak ng AI Platform
- **Suporta sa Maraming Modelo**: Mga pattern ng pagsasama para sa Hugging Face, Azure Machine Learning, at mga custom na modelo
- **Mga Framework ng AI Agent**: Mga template para sa pag-deploy ng LangChain, Semantic Kernel, at AutoGen
- **Mga Advanced na Pattern ng RAG**: Mga opsyon sa vector database bukod sa Azure AI Search (Pinecone, Weaviate, atbp.)
- **Pagmamasid sa AI**: Pinahusay na pagsubaybay sa pagganap ng modelo, paggamit ng token, at kalidad ng tugon

#### Karanasan ng Developer
- **Extension para sa VS Code**: Pinagsamang karanasan sa pag-develop ng AZD + Microsoft Foundry
- **Pagsasama ng GitHub Copilot**: Pagbuo ng AZD template sa tulong ng AI
- **Mga Interaktibong Tutorial**: Mga hands-on na pagsasanay sa coding na may awtomatikong pagpapatunay para sa mga sitwasyon ng AI
- **Nilalamang Bidyo**: Mga karagdagang video tutorial para sa mga biswal na nag-aaral, na nakatuon sa mga pag-deploy ng AI

### Bersiyon 4.0.0 (Nakaplano)
#### Mga Pattern ng AI para sa Enterprise
- **Balangkas ng Pamamahala**: Pamamahala, pagsunod sa mga regulasyon, at mga audit trail para sa AI model
- **AI na May Maraming Tenant**: Mga pattern para maghatid ng mga serbisyo ng AI na nakahiwalay para sa maraming customer
- **Pag-deploy ng Edge AI**: Pagsasama sa Azure IoT Edge at mga container instance
- **AI sa Hybrid Cloud**: Mga pattern ng pag-deploy ng AI workload sa maraming cloud at hybrid na kapaligiran

#### Mga Advanced na Feature
- **Pag-automate ng AI Pipeline**: Pagsasama ng MLOps sa mga pipeline ng Azure Machine Learning
- **Advanced na Seguridad**: Mga pattern ng zero-trust, pribadong endpoint, at advanced na proteksiyon laban sa banta
- **Pag-optimize ng Pagganap**: Mga advanced na estratehiya sa pag-aayos at pagpapalawak para sa mga AI application na may mataas na throughput
- **Pandaigdigang Pamamahagi**: Mga pattern ng paghahatid ng nilalaman at pag-cache sa edge para sa mga AI application

### Bersiyon 3.0.0 (Nakaplano) - Pinalitan ng Kasalukuyang Release
#### Mga Iminungkahing Karagdagan - Naipatupad na Ngayon sa v3.0.0
- ✅ **Nilalamang Nakatuon sa AI**: Komprehensibong pagsasama ng Microsoft Foundry (Nakumpleto)
- ✅ **Mga Interaktibong Tutorial**: Hands-on na AI workshop lab (Nakumpleto)
- ✅ **Modyul sa Advanced na Seguridad**: Mga pattern ng seguridad na partikular sa AI (Nakumpleto)
- ✅ **Pag-optimize ng Performance**: Mga estratehiya sa pag-tune ng workload ng AI (Tapos na)

### Bersyon 2.1.0 (Nakaplano) - Bahagyang naipatupad sa v3.0.0
#### Mga Menor na Pagpapahusay - May Ilan Nang Nakumpleto sa Kasalukuyang Release
- ✅ **Mga Karagdagang Halimbawa**: Mga senaryo ng deployment na nakatuon sa AI (Tapos na)
- ✅ **Pinalawak na FAQ**: Mga tanong at pag-troubleshoot na partikular sa AI (Tapos na)
- **Pagsasama ng mga Tool**: Mga pinahusay na gabay sa pagsasama sa IDE at mga editor
- ✅ **Pagpapalawak ng Pagsubaybay**: Mga pattern ng pagsubaybay at pag-aalerto na partikular sa AI (Tapos na)

#### Nakaplano Pa para sa Susunod na Release
- **Dokumentasyong Akma sa Mobile**: Disenyong umaangkop para sa pag-aaral sa mobile
- **Offline na Access**: Mga nada-download na pakete ng dokumentasyon
- **Pinahusay na Pagsasama sa IDE**: Extension ng VS Code para sa mga workflow ng AZD + AI
- **Dashboard ng Komunidad**: Mga sukatan ng komunidad at pagsubaybay sa mga kontribusyon nang real-time

## Pag-aambag sa Changelog

### Pag-uulat ng mga Pagbabago
Kapag nag-aambag sa repositoryong ito, tiyaking kasama sa mga entry ng changelog ang:

1. **Numero ng Bersyon**: Alinsunod sa semantic versioning (major.minor.patch)
2. **Petsa**: Petsa ng release o pag-update sa format na YYYY-MM-DD
3. **Kategorya**: Added, Changed, Deprecated, Removed, Fixed, Security
4. **Malinaw na Paglalarawan**: Maikling paglalarawan ng mga binago
5. **Pagtatasa ng Epekto**: Kung paano naaapektuhan ng mga pagbabago ang mga kasalukuyang user

### Mga Kategorya ng Pagbabago

#### Idinagdag
- Mga bagong feature, seksyon ng dokumentasyon, o kakayahan
- Mga bagong halimbawa, template, o mapagkukunan sa pag-aaral
- Mga karagdagang tool, script, o utility

#### Binago
- Mga pagbabago sa umiiral na functionality o dokumentasyon
- Mga update para mapahusay ang kalinawan o katumpakan
- Muling pagsasaayos ng nilalaman o pagkakaayos

#### Hindi na Inirerekomenda
- Mga feature o paraang unti-unting inaalis
- Mga seksyon ng dokumentasyong nakatakdang alisin
- Mga paraang may mas mahusay na alternatibo

#### Inalis
- Mga feature, dokumentasyon, o halimbawang hindi na naaangkop
- Hindi napapanahong impormasyon o mga paraang hindi na inirerekomenda
- Paulit-ulit o pinagsama-samang nilalaman

#### Inayos
- Mga pagwawasto sa mga error sa dokumentasyon o code
- Paglutas sa mga iniulat na isyu o problema
- Mga pagpapahusay sa katumpakan o functionality

#### Seguridad
- Mga pagpapahusay o pag-aayos na may kaugnayan sa seguridad
- Mga update sa pinakamahuhusay na kagawian sa seguridad
- Pag-aayos sa mga kahinaan sa seguridad

### Mga Alituntunin sa Semantic Versioning

#### Pangunahing Bersyon (X.0.0)
- Mga pagbabagong hindi tugma sa nakaraan at nangangailangan ng aksyon ng user
- Malaking muling pagsasaayos ng nilalaman o pagkakaayos
- Mga pagbabagong nagpapalit sa pangunahing pamamaraan o metodolohiya

#### Menor na Bersyon (X.Y.0)
- Mga bagong feature o idinagdag na nilalaman
- Mga pagpapahusay na nananatiling tugma sa mga naunang bersyon
- Mga karagdagang halimbawa, tool, o mapagkukunan

#### Bersyon ng Patch (X.Y.Z)
- Mga pag-aayos ng bug at pagwawasto
- Mga maliliit na pagpapahusay sa umiiral na nilalaman
- Mga paglilinaw at maliliit na pagpapahusay

## Feedback at mga Mungkahi ng Komunidad

Aktibo naming hinihikayat ang feedback ng komunidad para mapahusay ang mapagkukunang ito sa pag-aaral:

### Paano Magbigay ng Feedback
- **Mga Isyu sa GitHub**: Mag-ulat ng mga problema o magmungkahi ng mga pagpapahusay (Tinatanggap ang mga isyung partikular sa AI)
- **Mga Talakayan sa Discord**: Magbahagi ng mga ideya at makipag-ugnayan sa komunidad ng Microsoft Foundry
- **Mga Pull Request**: Direktang mag-ambag ng mga pagpapahusay sa nilalaman, lalo na sa mga template at gabay sa AI
- **Discord ng Microsoft Foundry**: Makilahok sa #channel ng Azure para sa mga talakayan tungkol sa AZD + AI
- **Mga Forum ng Komunidad**: Makilahok sa mas malawak na mga talakayan para sa mga developer ng Azure

### Mga Kategorya ng Feedback
- **Katumpakan ng Nilalaman tungkol sa AI**: Mga pagwawasto sa impormasyon tungkol sa pagsasama at deployment ng mga serbisyo ng AI
- **Karanasan sa Pag-aaral**: Mga mungkahi para mapahusay ang daloy ng pag-aaral para sa mga developer ng AI
- **Nawawalang Nilalaman tungkol sa AI**: Mga kahilingan para sa karagdagang template, pattern, o halimbawa ng AI
- **Accessibility**: Mga pagpapahusay para matugunan ang magkakaibang pangangailangan sa pag-aaral
- **Pagsasama ng mga Tool para sa AI**: Mga mungkahi para sa mas mahusay na pagsasama sa mga workflow ng pag-develop ng AI
- **Mga Pattern para sa AI sa Production**: Mga kahilingan para sa mga pattern ng deployment ng AI sa enterprise

### Pangako sa Pagtugon
- **Pagtugon sa mga Isyu**: Sa loob ng 48 oras para sa mga iniulat na problema
- **Mga Kahilingan para sa Feature**: Pagsusuri sa loob ng isang linggo
- **Mga Kontribusyon ng Komunidad**: Pagsusuri sa loob ng isang linggo
- **Mga Isyu sa Seguridad**: Agarang prayoridad at pinabilis na pagtugon

## Iskedyul ng Pagpapanatili

### Mga Regular na Update
- **Mga Buwanang Pagsusuri**: Pagsusuri sa katumpakan ng nilalaman at mga link
- **Mga Update kada Tatlong Buwan**: Malalaking pagdaragdag at pagpapahusay sa nilalaman
- **Mga Pagsusuri kada Anim na Buwan**: Komprehensibong muling pagsasaayos at pagpapahusay
- **Mga Taunang Release**: Mga update sa pangunahing bersyon na may mahahalagang pagpapahusay

### Pagsubaybay at Pagtitiyak ng Kalidad
- **Awtomatikong Pagsusuri**: Regular na pagpapatunay sa mga halimbawa ng code at link
- **Pagsasama ng Feedback ng Komunidad**: Regular na pagsasama ng mga mungkahi ng user
- **Mga Update sa Teknolohiya**: Pag-aayon sa pinakabagong mga serbisyo ng Azure at release ng azd
- **Mga Audit sa Accessibility**: Regular na pagsusuri ayon sa mga prinsipyo ng inklusibong disenyo

## Patakaran sa Suporta sa Bersyon

### Suporta para sa Kasalukuyang Bersyon
- **Pinakabagong Pangunahing Bersyon**: Buong suporta at mga regular na update
- **Nakaraang Pangunahing Bersyon**: Mga update sa seguridad at kritikal na pag-aayos sa loob ng 12 buwan
- **Mga Legacy na Bersyon**: Suporta ng komunidad lamang; walang opisyal na mga update

### Gabay sa Paglipat
Kapag inilalabas ang mga pangunahing bersyon, nagbibigay kami ng:
- **Mga Gabay sa Paglipat**: Mga sunod-sunod na tagubilin sa paglipat
- **Mga Tala sa Pagkakatugma**: Mga detalye tungkol sa mga pagbabagong hindi tugma sa nakaraan
- **Suporta sa mga Tool**: Mga script o utility na tutulong sa paglipat
- **Suporta ng Komunidad**: Mga nakalaang forum para sa mga tanong tungkol sa paglipat

---

**Pag-navigate**
- **Nakaraang Aralin**: [Gabay sa Pag-aaral](resources/study-guide.md)
- **Susunod na Aralin**: Bumalik sa [Pangunahing README](README.md)

**Manatiling Naka-update**: Subaybayan ang repositoryong ito para makatanggap ng mga abiso tungkol sa mga bagong release at mahahalagang update sa mga materyales sa pag-aaral.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->