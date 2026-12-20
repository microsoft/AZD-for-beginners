# Mradi Wako wa Kwanza - Mafunzo ya Vitendo

**Urambazaji wa Sura:**
- **📚 Mwanzo wa Kozi**: [AZD kwa Wanaoanza](../../README.md)
- **📖 Sura ya Sasa**: Sura ya 1 - Misingi na Mwanzo wa Haraka
- **⬅️ Iliyotangulia**: [Usakinishaji na Usanidi](installation.md)
- **➡️ Inayofuata**: [Leta Programu Yako Mwenyewe](bring-your-own-app.md)
- **🚀 Sura Inayofuata**: [Sura ya 2: Uendelezaji Unaoanza na AI](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Utangulizi

Karibu kwenye mradi wako wa kwanza wa Azure Developer CLI! Utaweka programu ya orodha ya mambo ya kufanya yenye kiolesura cha React, API ya Node.js, na Azure Cosmos DB. Kiolezo hiki bado kina jina lake la kihistoria `todo-nodejs-mongo`; miundombinu yake ya sasa hutumia Cosmos DB for NoSQL, kwa hiyo kagua README uliyopakua na `infra/` badala ya kukisia API ya hifadhidata kutokana na jina.

> Imepitiwa kwa kuzingatia `azd 1.37.2` na kiolezo cha umma mnamo Novemba 2026. Mifano iliyo hapa chini hutumia Bash; uchimbaji wa JSON pia unahitaji `jq`. Uwekaji wa programu kwenye Azure hugharimu fedha, na haukutekelezwa wakati wa ukaguzi huu.

> **Ilani kuhusu kiolezo kilichohifadhiwa kwenye kumbukumbu (2026-12-10):** Hazina za nje za `todo-*` hifadhi msimbo
> zilizotumika katika mwongozo huu wa kihistoria sasa zimehifadhiwa kwenye kumbukumbu. Uoanifu wa utegemezi wake na/mazingira ya uendeshaji
> haujathibitishwa na majaribio ya sasa ya sampuli za kozi hii. Kwa uwekaji wa kwanza unaodumishwa,
> fuata mwongozo wa
> [API ya ndani ya Flask](../../examples/container-app/simple-flask-api/README.md).
> Usichukulie amri za kiolezo cha zamani zilizo hapa chini kuwa njia inayopendekezwa kwa sasa.

## Malengo ya Kujifunza

Ukikamilisha mafunzo haya, utaweza:
- Kumudu mtiririko wa kuanzisha mradi wa azd kwa kutumia violezo
- Kuelewa muundo wa mradi wa Azure Developer CLI na faili za usanidi
- Kutekeleza uwekaji kamili wa programu kwenye Azure pamoja na utoaji wa miundombinu
- Kutumia mikakati ya kusasisha programu na kuiweka tena
- Kudhibiti mazingira mengi ya uendelezaji na majaribio
- Kutumia mbinu za kusafisha rasilimali na kudhibiti gharama

## Matokeo ya Kujifunza

Baada ya kumaliza, utaweza:
- Kuanzisha na kusanidi miradi ya azd kutoka kwenye violezo bila usaidizi
- Kuelewa na kurekebisha muundo wa miradi ya azd kwa ufanisi
- Kuweka programu kamili kwenye Azure kwa kutumia amri moja
- Kutatua matatizo ya kawaida ya uwekaji na uthibitishaji
- Kudhibiti mazingira mengi ya Azure kwa hatua tofauti za uwekaji
- Kutumia mitiririko ya uwekaji endelevu kwa masasisho ya programu

## Kuanza

### Orodha ya Mahitaji ya Awali
- ✅ Azure Developer CLI imesakinishwa ([Mwongozo wa Usakinishaji](installation.md))
- ✅ Uthibitishaji wa AZD umekamilika kupitia `azd auth login`
- ✅ Git imesakinishwa kwenye mfumo wako
- ✅ Node.js 22 LTS (au toleo linalotumika linalohitajika na kiolezo kilichopakuliwa)
- ✅ Visual Studio Code (inapendekezwa)

Kabla ya kuendelea, endesha kithibitishaji cha usanidi kutoka kwenye mzizi wa hazina:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### Thibitisha Usanidi Wako
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Thibitisha uthibitishaji wa hiari wa Azure CLI

```bash
az account show
```

### Angalia toleo la Node.js
```bash
node --version
```

## Hatua ya 1: Chagua na Uanzishe Kiolezo

Tuanze na kiolezo maarufu cha programu ya orodha ya mambo ya kufanya chenye kiolesura cha React na upande wa nyuma wa API ya Node.js.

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

### Nini Kimefanyika Hivi Punde?
- Msimbo wa kiolezo umepakuliwa kwenye saraka yako ya ndani
- Faili ya `azure.yaml` iliyo na ufafanuzi wa huduma imeundwa
- Msimbo wa miundombinu umewekwa kwenye saraka ya `infra/` ya
- Usanidi wa mazingira umeundwa

## Hatua ya 2: Chunguza Muundo wa Mradi

Hebu tuchunguze kile ambacho azd imetuundia:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

Unapaswa kuona:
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

### Faili Muhimu za Kuelewa

**azure.yaml** - Kiini cha mradi wako wa azd:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - Ufafanuzi wa miundombinu:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## Hatua ya 3: Binafsisha Mradi Wako (Si lazima)

Kabla ya kuweka programu, unaweza kuibinafsisha:

### Rekebisha Kiolesura cha Mbele
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Fanya mabadiliko rahisi:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Sanidi Vigezo vya Mazingira
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

Thamani hizi mbili maalum zinaonyesha uhifadhi wa ndani pekee. Kiolezo cha kawaida hakitumii `WEBSITE_TITLE` au `API_VERSION`, kwa hiyo hazibadilishi programu. Mabadiliko dhahiri ya msimbo yaliyo hapo juu hubadilisha kichwa kinachoonyeshwa.

## Hatua ya 4: Weka kwenye Azure

Sasa sehemu ya kusisimua - weka kila kitu kwenye Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Nini Kinaendelea Wakati wa Uwekaji?

Mtiririko huu hutoa miundombinu na kufungasha/kisha huweka msimbo. Mpangilio halisi unaweza kubinafsishwa kupitia `workflows.up` katika `azure.yaml`; kiolezo hiki hubainisha utoaji ukifuatiwa na uwekaji. Usidhani kwamba mpangilio wa hatua ni sawa kwa kila kiolezo.

### Matokeo Yanayotarajiwa
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## Hatua ya 5: Jaribu Programu Yako

### Fikia Programu Yako
Bofya URL iliyo kwenye matokeo ya uwekaji, au ipate wakati wowote kwa kutumia:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Jaribu Programu ya Orodha ya Mambo ya Kufanya
1. **Ongeza kipengee kwenye orodha** - Bofya "Add Todo" na uweke kazi
2. **Weka alama kuwa imekamilika** - Weka alama kwenye kazi zilizokamilika
3. **Futa vipengee** - Ondoa vipengee vya orodha ambavyo huvihitaji tena

### Fuatilia Programu Yako
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Thibitisha Uwekaji Wako

Kabla ya kuendelea, pitia orodha hii fupi ili kuthibitisha kuwa kila kitu kinafanya kazi—usidhani kuwa "uwekaji umefaulu" maana yake ni "programu inafanya kazi":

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

**Uwekaji umethibitishwa wakati:**
- ✅ `azd show` inaorodhesha URL ya mwisho inayofikika
- ✅ URL inafunguka kwenye kivinjari chako bila hitilafu
- ✅ Vipengele vya msingi vinafanya kazi (ongeza/kamilisha/futa kipengee cha orodha)
- ✅ `azd monitor --logs` inaonyesha maombi yanayowasili bila hitilafu zisizotarajiwa

Ikiwa ukaguzi wowote hautafaulu, nenda kwenye [Sura ya 7: Utatuzi wa Matatizo](../chapter-07-troubleshooting/README.md).

## Hatua ya 6: Fanya Mabadiliko na Uweke Tena

Tufanye mabadiliko tuone jinsi ilivyo rahisi kusasisha:

### Rekebisha API
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Ongeza kichwa maalum cha jibu:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Weka Mabadiliko ya Msimbo Pekee
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## Hatua ya 7: Dhibiti Mazingira Mengi

Unda mazingira ya majaribio ili kupima mabadiliko kabla ya uzalishaji:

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

### Ulinganisho wa Mazingira
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## Hatua ya 8: Safisha Rasilimali

Ukimaliza kujaribu, safisha rasilimali ili kuepuka gharama zinazoendelea:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Programu ya Kawaida dhidi ya Programu Inayotumia AI: Mtiririko Uleule

Umeweka programu ya kawaida ya wavuti. Lakini vipi ikiwa ungetaka kuweka programu inayotumia AI—kwa mfano, programu ya mazungumzo inayotumia Microsoft Foundry Models?

Habari njema: **mtiririko wa kazi ni uleule.**

| Hatua | Programu ya Kawaida ya Orodha ya Mambo ya Kufanya | Programu ya Mazungumzo ya AI |
|------|-----------------|-------------|
| Anzisha (saraka tupu) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Thibitisha | `azd auth login` | `azd auth login` |
| Weka | `azd up` | `azd up` |
| Fuatilia | `azd monitor` | `azd monitor` |
| Safisha | `azd down --force --purge` | `azd down --force --purge` |

Amri za mzunguko wa maisha ni zilezile, lakini mahitaji ya awali hutofautiana. Kiolezo cha AI kinaweza kuhitaji ufikiaji wa modeli, kiwango cha juu cha matumizi cha eneo, uingizaji wa data na usanidi wa ziada. Soma README yake kabla ya uwekaji; `azd up` haiwezi kutoa ruhusa au kiwango cha juu cha matumizi kinachokosekana.

Hii ndiyo kanuni kuu ya azd: **mtiririko mmoja wa kazi, mzigo wowote wa kazi.** Ujuzi uliofanyia mazoezi kwenye mafunzo haya—kuanzisha, kuweka, kufuatilia, kuweka tena na kusafisha—unatumika pia kwa programu na mawakala wa AI.

---

## Ulichojifunza

Hongera! Umefanikiwa:
- ✅ Kuanzisha mradi wa azd kutoka kwenye kiolezo
- ✅ Kuchunguza muundo wa mradi na faili muhimu
- ✅ Kuweka programu kamili kwenye Azure
- ✅ Kufanya mabadiliko ya msimbo na kuweka tena
- ✅ Kudhibiti mazingira mengi
- ✅ Kusafisha rasilimali

## 🎯 Mazoezi ya Kuthibitisha Ujuzi

### Zoezi la 1: Weka Kiolezo Tofauti (dakika 15)
**Lengo**: Kuonyesha umahiri wa mtiririko wa azd init na uwekaji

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

**Vigezo vya Mafanikio:**
- [ ] Programu inawekwa bila hitilafu
- [ ] Unaweza kufikia URL ya programu kwenye kivinjari
- [ ] Programu inafanya kazi ipasavyo (ongeza/ondoa vipengee vya orodha)
- [ ] Rasilimali zote zimesafishwa kwa mafanikio

### Zoezi la 2: Binafsisha Usanidi (dakika 20)
**Lengo**: Kufanyia mazoezi uhifadhi wa thamani za mazingira ya ndani bila kuzichanganya na usanidi wa wakati wa uendeshaji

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

**Vigezo vya Mafanikio:**
- [ ] Mazingira maalum yameundwa kwa mafanikio
- [ ] Vigezo vya mazingira vimewekwa na vinaweza kurejeshwa
- [ ] `azd env get-value APP_TITLE` inaonyesha `My Custom Todo App`
- [ ] Unaweza kueleza kwa nini thamani hizi hazibadilishi programu ya kawaida isipokuwa msimbo au/miundombinu izitumie

### Zoezi la 3: Mtiririko wa Mazingira Mengi (dakika 25)
**Lengo**: Kumudu usimamizi wa mazingira na mikakati ya uwekaji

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

**Vigezo vya Mafanikio:**
- [ ] Mazingira mawili yameundwa kwa usanidi tofauti
- [ ] Mazingira yote mawili yamewekwa kwa mafanikio
- [ ] Unaweza kubadilisha kati ya mazingira kwa kutumia `azd env select`
- [ ] Vigezo vya mazingira vinatofautiana kati ya mazingira
- [ ] Mazingira yote mawili yamesafishwa kwa mafanikio

## 📊 Maendeleo Yako

**Muda Uliotumia**: ~dakika 60-90  
**Ujuzi Uliopata**:
- ✅ Kuanzisha mradi kwa kutumia violezo
- ✅ Kutoa rasilimali za Azure
- ✅ Mitiririko ya uwekaji wa programu
- ✅ Usimamizi wa mazingira
- ✅ Usimamizi wa usanidi
- ✅ Usafishaji wa rasilimali na usimamizi wa gharama

**Hatua Inayofuata**: Uko tayari kwa [Mwongozo wa Usanidi](../chapter-03-configuration/configuration.md) ili kujifunza mifumo ya usanidi ya kiwango cha juu!

## Utatuzi wa Matatizo ya Kawaida

### Hitilafu za Uthibitishaji
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Kushindwa kwa Uwekaji
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Migongano ya Majina ya Rasilimali
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Lango/Matatizo ya Mtandao
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Hatua Zinazofuata

Sasa kwa kuwa umekamilisha mradi wako wa kwanza, chunguza mada hizi za kiwango cha juu:

### 1. Binafsisha Miundombinu
- [Miundombinu kama Msimbo](../chapter-04-infrastructure/provisioning.md)
- [Ongeza miundombinu ya hifadhidata](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. Sanidi CI/CD
- [Mwongozo wa Uwekaji](../chapter-04-infrastructure/deployment-guide.md) - Mitiririko kamili ya CI/CD
- [Hati za Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - Usanidi wa bomba la uchakataji

### 3. Mbinu Bora za Uzalishaji
- [Mwongozo wa Uwekaji](../chapter-04-infrastructure/deployment-guide.md) - Usalama, utendaji na ufuatiliaji

### 4. Chunguza Violezo Zaidi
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

## Rasilimali za Ziada

### Nyenzo za Kujifunzia
- [Hati za Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Kituo cha Usanifu wa Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Mfumo wa Azure Well-Architected](https://learn.microsoft.com/en-us/azure/well-architected/)

### Jumuiya na Usaidizi
- [GitHub ya Azure Developer CLI](https://github.com/Azure/azure-dev)
- [Jumuiya ya Wasanidi wa Azure](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Violezo na Mifano
- [Matunzio Rasmi ya Violezo](https://azure.github.io/awesome-azd/)
- [Michango ya Violezo kutoka kwa Jumuiya](https://github.com/Azure/awesome-azd)
- [Chanzo cha Kiolezo cha Orodha ya Mambo ya Kufanya](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Hongera kwa kukamilisha mradi wako wa kwanza wa azd!** Sasa uko tayari kujenga na kuweka programu bora kwenye Azure kwa kujiamini.

---

**Urambazaji wa Sura:**
- **📚 Mwanzo wa Kozi**: [AZD kwa Wanaoanza](../../README.md)
- **📖 Sura ya Sasa**: Sura ya 1 - Misingi na Mwanzo wa Haraka
- **⬅️ Iliyotangulia**: [Usakinishaji na Usanidi](installation.md)
- **➡️ Inayofuata**: [Leta Programu Yako Mwenyewe](bring-your-own-app.md)
- **🚀 Sura Inayofuata**: [Sura ya 2: Uendelezaji Unaoanza na AI](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->