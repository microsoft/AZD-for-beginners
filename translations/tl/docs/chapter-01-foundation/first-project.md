# Ang Iyong Unang Proyekto - Gabay na May Aktuwal na Pagsasanay

**Pag-navigate sa Kabanata:**
- **📚 Pangunahing Pahina ng Kurso**: [AZD para sa mga Nagsisimula](../../README.md)
- **📖 Kasalukuyang Kabanata**: Kabanata 1 - Mga Pundasyon at Mabilisang Pagsisimula
- **⬅️ Nakaraan**: [Pag-install at Pag-setup](installation.md)
- **➡️ Susunod**: [Gamitin ang Sarili Mong App](bring-your-own-app.md)
- **🚀 Susunod na Kabanata**: [Kabanata 2: Pag-develop na Nakatuon sa AI](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Panimula

Maligayang pagdating sa una mong proyekto gamit ang Azure Developer CLI! Magde-deploy ka ng todo application na may React frontend, Node.js API, at Azure Cosmos DB. Napanatili sa template ang makasaysayang pangalan nitong `todo-nodejs-mongo`; gumagamit ang kasalukuyang imprastraktura nito ng Cosmos DB for NoSQL, kaya suriin ang na-download na README at `infra/` sa halip na ipagpalagay ang database API batay sa pangalan.

> Sinuri batay sa `azd 1.37.2` at sa pampublikong template noong Nobyembre 2026. Bash ang ginagamit sa mga halimbawa sa ibaba; kailangan din ng `jq`para sa pagkuha ng JSON. May mga singil ang mga deployment sa Azure at hindi ito isinagawa sa pagsusuring ito.

> **Paunawa tungkol sa naka-archive na template (2026-12-10):** Ang mga panlabas na `todo-*` repository
> na ginamit sa makasaysayang gabay na ito ay naka-archive na ngayon. Hindi napatunayan ng mga kasalukuyang sample test ng kursong ito ang pagiging tugma ng kanilang/runtime
> . Para sa unang deployment na pinananatili at sinusuportahan, sundin ang
> lokal na gabay sa Flask API
> [Huwag ituring na kasalukuyang inirerekomendang paraan ang mga mas lumang command ng template sa ibaba.](../../examples/container-app/simple-flask-api/README.md).
> Mga Layunin sa Pagkatuto

## Sa pagtatapos ng tutorial na ito, magagawa mong:

Matutunan nang lubusan ang daloy ng pagsisimula ng proyekto sa azd gamit ang mga template
- Maunawaan ang istruktura ng proyekto ng Azure Developer CLI at ang mga configuration file nito
- Isagawa ang kumpletong pag-deploy ng application sa Azure kasama ang paglalaan ng imprastraktura
- Magpatupad ng mga estratehiya para sa pag-update at muling pag-deploy ng application
- Mamahala ng maraming environment para sa development at staging
- Magsanay sa paglilinis ng mga resource at pamamahala ng gastos
- Mga Kinalabasan ng Pagkatuto

## Pagkatapos nito, magagawa mong:

Magpasimula at mag-configure nang mag-isa ng mga proyekto sa azd mula sa mga template
- Mabisang mag-navigate at magbago ng mga istruktura ng proyekto sa azd
- Mag-deploy ng mga full-stack na application sa Azure gamit ang iisang command
- Mag-troubleshoot ng mga karaniwang problema sa deployment at authentication
- Mamahala ng maraming Azure environment para sa iba’t ibang yugto ng deployment
- Magpatupad ng mga tuloy-tuloy na daloy ng deployment para sa mga update ng application
- Pagsisimula

## Checklist ng mga Kinakailangan

### ✅ Naka-install ang Azure Developer CLI
- Gabay sa Pag-install ([✅ Nakumpleto ang authentication sa AZD gamit ang](installation.md))
- ✅ Naka-install ang Git sa iyong system `azd auth login`
- ✅ Node.js 22 LTS
- o isang sinusuportahang bersyon na kailangan ng na-download na template (✅ Visual Studio Code)
- inirerekomenda (Bago magpatuloy, patakbuhin ang validator ng setup mula sa ugat ng repository:)

Windows

**macOS:** `./validate-setup.ps1`

**Linux / Suriin ang Iyong Setup:** `bash ./validate-setup.sh`

### Suriin ang opsyonal na authentication sa Azure CLI
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Suriin ang bersyon ng Node.js

```bash
az account show
```

### Hakbang 1: Pumili at Magpasimula ng Template
```bash
node --version
```

## Magsimula tayo sa isang sikat na template ng todo application na may React frontend at Node.js API backend.

Ano ang Nangyari?

```bash
# Browse available templates
azd template list

# Initialize the todo app template
mkdir my-first-azd-app
cd my-first-azd-app
azd init --template todo-nodejs-mongo .

# Follow the prompts:
# - Enter an environment name: "dev"
# - Choose a subscription (if you have multiple)
# - Choose a region: "East US 2" (or your preferred region)
```

### Na-download ang code ng template sa iyong lokal na direktoryo
- Nagawa ang isang
- file na naglalaman ng mga depinisyon ng serbisyo `azure.yaml` Na-set up ang code ng imprastraktura sa direktoryong
- Nagawa ang configuration ng environment `infra/` Hakbang 2: Suriin ang Istruktura ng Proyekto
- Tingnan natin kung ano ang ginawa ng azd para sa atin:

## Dapat mong makita ang:

Mahahalagang File na Dapat Maunawaan

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

azure.yaml
```
my-first-azd-app/
├── .azure/
│   ├── config.json              # Selected local environment
│   └── dev/                     # Environment-specific files
├── .devcontainer/               # Development container config
├── .github/workflows/           # GitHub Actions CI/CD
├── .vscode/                     # VS Code settings
├── infra/                       # Infrastructure as code (Bicep)
│   ├── main.bicep              # Main infrastructure template
│   ├── main.parameters.json     # Parameters for deployment
│   └── app/                    # Application infrastructure modules
├── src/
│   ├── api/                    # Node.js backend API
│   │   ├── src/               # API source code
│   │   └── package.json       # Node.js dependencies
│   └── web/                   # React frontend
│       ├── src/               # React source code
│       └── package.json       # React dependencies
├── azure.yaml                  # azd project configuration
└── README.md                   # Project documentation
```

### - Pinakasentro ng iyong proyekto sa azd:

**infra** main.bicep
```bash
# View the project configuration
cat azure.yaml
```

**- Depinisyon ng imprastraktura:/Hakbang 3: I-customize ang Iyong Proyekto** Opsyonal
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## Bago mag-deploy, maaari mong i-customize ang application: (Baguhin ang Frontend)

Gumawa ng simpleng pagbabago:

### I-configure ang mga Environment Variable
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Ipinapakita ng dalawang custom value na ito ang lokal na pag-iimbak lamang. Hindi ginagamit ng karaniwang template ang
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### o
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

, kaya hindi nagbabago ang app dahil dito. Ang tahasang pag-edit sa source sa itaas ang nagpapabago sa ipinapakitang pamagat. `WEBSITE_TITLE` Hakbang 4: Mag-deploy sa Azure `API_VERSION`Narito na ang kapana-panabik na bahagi - i-deploy ang lahat sa Azure

## Ano ang Nangyayari Habang Nagde-deploy?

Naglalaan ng imprastraktura at nagpa-package ang daloy ng trabaho!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### ng code para i-deploy. Maaaring i-customize ang eksaktong pagkakasunod-sunod sa pamamagitan ng

sa/; tinutukoy ng template na ito ang paglalaan bago ang deployment. Huwag ipagpalagay na iisa ang pagkakasunod-sunod ng mga yugto para sa lahat ng template. `workflows.up` Inaasahang Output `azure.yaml`Hakbang 5: Subukan ang Iyong Application

### Buksan ang Iyong Application
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## Pindutin ang URL na nasa output ng deployment, o kunin ito anumang oras:

### Subukan ang Todo App
Magdagdag ng todo item
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### - Pindutin ang "Add Todo" at maglagay ng gawain
1. **Markahang kumpleto** - Lagyan ng tsek ang mga nakumpletong gawain
2. **Magtanggal ng mga item** - Alisin ang mga todo na hindi mo na kailangan
3. **Subaybayan ang Iyong Application** ✅ Tiyakin ang Iyong Deployment

### Bago magpatuloy, sundin ang mabilisang checklist na ito upang tiyaking gumagana nga ang lahat—huwag ipagpalagay na nangangahulugang "gumagana ang app" ang "matagumpay ang deployment":
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### Napatunayang gumagana ang deployment kapag

nagpapakita ng URL ng endpoint na maa-access

```bash
# 1. Confirm the endpoint exists and is reachable
azd show

# 2. Smoke-test the endpoint (expects HTTP 200)
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
curl --fail --show-error --location "$WEB_URL"

# 3. Test the API's actual list route (the template has no /health route)
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail --show-error "$API_URL/lists"
```

**✅ Nabubuksan ang URL sa browser mo nang walang error:**
- ✅ `azd show` ✅ Gumagana ang mga pangunahing feature
- magdagdag
- kumpletuhin (magtanggal ng todo/nagpapakitang dumarating ang mga request nang walang hindi inaasahang error/Kung may pumalyang pagsusuri, pumunta sa)
- ✅ `azd monitor --logs` Kabanata 7: Pag-troubleshoot

Hakbang 6: Gumawa ng mga Pagbabago at Muling Mag-deploy [Gumawa tayo ng pagbabago at tingnan kung gaano kadaling mag-update:](../chapter-07-troubleshooting/README.md).

## Baguhin ang API

Magdagdag ng custom na response header:

### I-deploy Lamang ang mga Pagbabago sa Code
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Hakbang 7: Mamahala ng Maramihang Environment
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Gumawa ng staging environment upang subukan ang mga pagbabago bago ang production:
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## Paghahambing ng mga Environment

Hakbang 8: Linisin ang mga Resource

```bash
# Create a new staging environment
azd env new staging

# Deploy to staging
azd up

# Switch back to dev environment
azd env select dev

# List all environments
azd env list
```

### Kapag tapos ka nang mag-eksperimento, maglinis upang maiwasan ang patuloy na mga singil:
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## Tradisyonal na App at App na Pinapagana ng AI: Parehong Daloy ng Trabaho

Kaka-deploy mo lang ng tradisyonal na web application. Pero paano kung gusto mong mag-deploy ng app na pinapagana ng AI—halimbawa, chat application na gumagamit ng Microsoft Foundry Models?

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Ang magandang balita:

magkapareho ang daloy ng trabaho

Hakbang **Tradisyonal na Todo App.**

| AI Chat App | Magpasimula | walang lamang direktoryo |
|------|-----------------|-------------|
| Mag-authenticate (Mag-deploy) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Subaybayan | `azd auth login` | `azd auth login` |
| Maglinis | `azd up` | `azd up` |
| Magkapareho ang mga command sa lifecycle, pero magkakaiba ang mga kinakailangan. Maaaring mangailangan ang AI template ng access sa modelo, quota sa rehiyon, pag-ingest ng data, at karagdagang configuration. Basahin ang README nito bago mag-deploy; | `azd monitor` | `azd monitor` |
| hindi nito maibibigay ang nawawalang mga pahintulot o quota. | `azd down --force --purge` | `azd down --force --purge` |

Ito ang pangunahing prinsipyo ng azd: `azd up` iisang daloy ng trabaho, anumang workload

Ang mga kasanayang isinagawa mo sa tutorial na ito—pagsisimula, pag-deploy, pagsubaybay, muling pag-deploy, at paglilinis—ay magagamit din sa mga AI application at agent. **Ang Natutuhan Mo.** Binabati kita

---

## Matagumpay mong:

✅ Napasimulan ang proyekto sa azd mula sa isang template! ✅ Nasuri ang istruktura ng proyekto at mahahalagang file
- ✅ Na-deploy ang full-stack na application sa Azure
- ✅ Nabago ang code at muling na-deploy
- ✅ Napamahalaan ang maraming environment
- ✅ Nalinis ang mga resource
- 🎯 Mga Pagsasanay sa Pagpapatunay ng Kasanayan
- Pagsasanay 1: Mag-deploy ng Ibang Template

## 15 minuto

### Layunin (Ipakita ang kahusayan sa azd init at daloy ng pag-deploy)
**Pamantayan ng Tagumpay**: Nag-deploy ang application nang walang error

```bash
# Try Python + MongoDB stack
mkdir todo-python && cd todo-python
azd init --template todo-python-mongo .
azd up

# Verify deployment
azd show
curl --fail "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Clean up
azd down --force --purge
```

**Naa-access ang URL ng application sa browser:**
- [ ] Gumagana nang tama ang application
- [ ] magdagdag
- [ ] magtanggal ng mga todo (Matagumpay na nalinis ang lahat ng resource/Pagsasanay 2: I-customize ang Configuration)
- [ ] 20 minuto

### Layunin (Magsanay sa lokal na pag-iimbak ng mga value ng environment nang hindi napagkakamalang configuration ng runtime)
**Pamantayan ng Tagumpay**: Matagumpay na nagawa ang custom na environment

```bash
# Return to your original my-first-azd-app directory first

# Create custom environment
azd env new custom-config

# Set custom variables
azd env set APP_TITLE "My Custom Todo App"
azd env set API_VERSION "2.0.0"
azd env set ENABLE_DEBUG "true"

# Verify variables
azd env get-values | grep APP_TITLE

# Check one value exactly; expected: My Custom Todo App
azd env get-value APP_TITLE
```

**Naitakda at nakuha ang mga environment variable:**
- [ ] nagpi-print ng
- [ ] Maipaliwanag kung bakit hindi binabago ng mga value na ito ang karaniwang app maliban kung ginagamit ng code
- [ ] `azd env get-value APP_TITLE` o ng imprastraktura ang mga ito `My Custom Todo App`
- [ ] Pagsasanay 3: Daloy ng Trabaho sa Maramihang Environment/25 minuto

### Layunin (Mahusay na pamahalaan ang mga environment at estratehiya sa pag-deploy)
**Pamantayan ng Tagumpay**: Nagawa ang dalawang environment na may magkakaibang configuration

```bash
# Create dev environment
azd env new dev-$(whoami)
azd env set ENVIRONMENT_TYPE dev
azd env set LOG_LEVEL debug
azd up

# Note dev URL
DEV_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Dev: $DEV_URL"

# Create staging environment
azd env new staging-$(whoami)
azd env set ENVIRONMENT_TYPE staging
azd env set LOG_LEVEL info
azd up

# Note staging URL
STAGING_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Staging: $STAGING_URL"

# Compare environments
azd env list

# Test both environments
curl --fail "$DEV_URL"
curl --fail "$STAGING_URL"

# Clean up both
azd env select dev-$(whoami) && azd down --force --purge
azd env select staging-$(whoami) && azd down --force --purge
```

**Matagumpay na na-deploy ang dalawang environment:**
- [ ] Nakakapagpalipat-lipat sa mga environment gamit ang
- [ ] Magkakaiba ang mga environment variable sa bawat environment
- [ ] Matagumpay na nalinis ang dalawang environment `azd env select`
- [ ] 📊 Ang Iyong Pag-usad
- [ ] Oras na Ginugol

## 60-90 minuto

**Mga Nakuhang Kasanayan**: ~✅ Pagsisimula ng proyekto batay sa template  
**✅ Paglalaan ng mga Azure resource**:
- ✅ Mga daloy ng pag-deploy ng application
- ✅ Pamamahala ng environment
- ✅ Pamamahala ng configuration
- ✅ Paglilinis ng resource at pamamahala ng gastos
- Susunod na Antas
- Handa ka na para sa

**Gabay sa Configuration**: upang matutuhan ang mga mas masulong na pattern ng configuration [Pag-troubleshoot ng mga Karaniwang Isyu](../chapter-03-configuration/configuration.md) Mga Error sa Authentication!

## Mga Pagkabigo sa Deployment

### Mga Salungatan sa Pangalan ng Resource
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Port
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Mga Isyu sa Network
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Mga Susunod na Hakbang/Ngayong natapos mo na ang una mong proyekto, tuklasin ang mga mas masulong na paksang ito:
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## 1. I-customize ang Imprastraktura

Infrastructure as Code

### Magdagdag ng imprastraktura ng database
- [2. Mag-set Up ng CI](../chapter-04-infrastructure/provisioning.md)
- [CD](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### Gabay sa Deployment/- Kumpletong mga daloy ng trabaho sa CI
- [CD](../chapter-04-infrastructure/deployment-guide.md) Dokumentasyon ng Azure Developer CLI/- Configuration ng pipeline
- [3. Mga Pinakamahusay na Kasanayan sa Production](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) Gabay sa Deployment

### - Seguridad, performance, at pagsubaybay
- [4. Tumuklas ng Higit pang Template](../chapter-04-infrastructure/deployment-guide.md) Karagdagang Mapagkukunan

### Mga Materyal sa Pag-aaral
```bash
# Browse templates by category
azd template list --filter web
azd template list --filter api
azd template list --filter database

# Try different technology stacks
# Choose ONE in a new empty directory, not all three in the same project
azd init --template todo-python-mongo .
# azd init --template todo-csharp-sql .
# azd init --template todo-java-mongo .
```

## Dokumentasyon ng Azure Developer CLI

### Azure Architecture Center
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Komunidad at Suporta](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Developer CLI sa GitHub](https://learn.microsoft.com/en-us/azure/well-architected/)

### Komunidad ng Azure Developer
- [Stack Overflow - azure-developer-cli](https://github.com/Azure/azure-dev)
- [Mga Template at Halimbawa](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Opisyal na Gallery ng Template](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Mga Ambag ng Komunidad sa mga Template
- [Pinagmulan ng Todo Template](https://azure.github.io/awesome-azd/)
- [Binabati kita sa pagkumpleto ng una mong proyekto sa azd](https://github.com/Azure/awesome-azd)
- [Handa ka na ngayong bumuo at mag-deploy ng mahuhusay na application sa Azure nang may kumpiyansa.](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Pag-navigate sa Kabanata!** Pangunahing Pahina ng Kurso

---

**AZD para sa mga Nagsisimula:**
- **📚 Kasalukuyang Kabanata**: [Kabanata 1 - Mga Pundasyon at Mabilisang Pagsisimula](../../README.md)
- **📖 ️ Nakaraan**: Pag-install at Pag-setup
- **⬅️ Susunod**: [Gamitin ang Sarili Mong App](installation.md)
- **➡Susunod na Kabanata**: [Kabanata 2: Pag-develop na Nakatuon sa AI](bring-your-own-app.md)
- **🚀 Susunod na Kabanata**: [Kabanata 2: Pag-develop na Nakatuon sa AI](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->