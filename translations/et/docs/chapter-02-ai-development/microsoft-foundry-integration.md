# Microsoft Foundry lõiming AZD-ga

**Peatüki navigeerimine:**
- **📚 Kursuse avaleht**: [AZD algajatele](../../README.md)
- **📖 Praegune peatükk**: Peatükk 2 – tehisintellektikeskne arendus
- **⬅️ Eelmine peatükk**: [Peatükk 1: sinu esimene projekt](../chapter-01-foundation/first-project.md)
- **➡️ Järgmine**: [AI-agendid](agents.md)
- **🚀 Järgmine peatükk**: [Peatükk 3: konfiguratsioon](../chapter-03-configuration/configuration.md)

## Ülevaade

See juhend näitab, kuidas lõimida Microsoft Foundry teenuseid Azure Developer CLI-ga (AZD) tehisintellektirakenduste sujuvamaks juurutamiseks. Microsoft Foundry pakub terviklikku platvormi tehisintellektirakenduste loomiseks, juurutamiseks ja haldamiseks, samas kui AZD lihtsustab taristu ja juurutamise protsessi.

## Mis on Microsoft Foundry?

Microsoft Foundry on Microsofti ühtne tehisintellekti arendusplatvorm, mis hõlmab järgmist:

- **Mudelivalik**: Juurdepääs tipptasemel tehisintellektimudelitele
- **Prompt Flow**: Tehisintellekti töövoogude visuaalne kujundaja
- **Microsoft Foundry portaal**: Tehisintellektirakenduste integreeritud arenduskeskkond
- **Juurutussuvandid**: Mitu majutamise ja skaleerimise võimalust
- **Ohutus ja turvalisus**: Sisseehitatud vastutustundliku tehisintellekti funktsioonid

## AZD + Microsoft Foundry: koos veel parem

| Funktsioon | Microsoft Foundry | AZD-ga lõimimise eelis |
|---------|-----------------|------------------------|
| **Mudeli juurutamine** | Käsitsi juurutamine portaalis | Automatiseeritud ja korratavad juurutused |
| **Taristu** | Projekti ja ressursside konfiguratsioon | Alusta väärtusest `azure.yaml`; vajaduse korral eralda Bicep või Terraform |
| **Keskkondade haldus** | Keskendumine ühele keskkonnale | Mitu keskkonda (arendus/eeltootmine/tootmine) |
| **Pidev integratsioon/ja pideva tarnimise lõiming** | Juurutus- ja hindamisteenused | Kasuta konfiguratsiooni uuesti GitHub Actionsis või Azure DevOpsis |
| **Kulude haldus** | Põhiseire | Keskkonnapõhine kulude optimeerimine |

## Eeltingimused

- Sobivate õigustega Azure'i tellimus
- GA Foundry töövoo jaoks Azure Developer CLI versioon 1.37.0 või uuem
- Juurdepääs Microsoft Foundry Modelsi teenustele
- Microsoft Foundry põhiteadmised

> **Foundry GA värskendus (2026-11-09):** Laienduste `microsoft.foundry` komplekt jõudis versioonini 1.0 ja üldkättesaadavuseni kuupäeval [5. novembril 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Allpool olev juhend järgib seda teadaannet ja lingitud Microsoft Learni kiirjuhendit. See on dokumentatsiooni ülevaatus, mitte juurutuse reaalajas valideerimine. Valikulised eelvaatefunktsioonid ja eraldi välja antud laiendused säilitavad oma väljalaskeoleku.

**Õpiväljundid:** Installi GA-komplekt, vaata üle agendi `azure.yaml`, võrdle kohalikke ja juurutatud vastuseid ning selgita hindamise, pideva integratsiooni/pideva tarnimise ja koristamise piire. Üksikasjaliku agendi juurutusjuhendi leiad siit: [majutatud agendi juhend](#hosted-agent-walkthrough-ga). Allolevad ressursilõigud käsitlevad muid lõimemustreid.

## Peamised lõimemustrid

**Näidete ulatus:** Allolev Bicep sisaldab näitlikke ressursilõike, mitte täielikku juurutatavat malli. Ümbritsev mall peab määratlema nimed, `location`, viidatud ressursid, identiteedid, väljundid ja rakenduse majutamise. Käivitatava lähtepunktina kasuta lingitud näidist. Bashi näited nõuavad Azure CLI autentimist eraldi käsust `azd auth login`.

### Muster 1: Microsoft Foundry Modelsi lõiming

**Kasutusjuht**: Vestlusrakenduste juurutamine Microsoft Foundry Azure OpenAI mudelitega

```yaml
# azure.yaml
name: ai-chat-app
services:
  api:
    project: ./api
    host: containerapp
    env:
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
```

**Taristu (main.bicep):**
```bicep
// Microsoft Foundry Models Account
resource openAIAccount 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: openAIAccountName
  location: location
  kind: 'OpenAI'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: openAIAccountName
    disableLocalAuth: true
  }
}

// Deploy GPT model
resource gptDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAIAccount
  name: 'gpt-4.1-mini'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 30 // 30,000 TPM for this text-model deployment type
  }
}
```

Kutsujal peab olema seotud hallatav identiteet ja `Cognitive Services OpenAI User` konto ulatuses; võtmete keelamine ei anna õigusi. Enne juurutamist kontrolli piirkonna/mudeli/SKU saadavust ja kvooti.

### Muster 2: AI Search + RAG-i lõiming

**Kasutusjuht**: Otsinguga täiendatud genereerimise ((RAG)) rakenduste juurutamine

```bicep
// Azure AI Search
resource searchService 'Microsoft.Search/searchServices@2023-11-01' = {
  name: searchServiceName
  location: location
  sku: {
    name: 'basic'
  }
  properties: {
    replicaCount: 1
    partitionCount: 1
    hostingMode: 'default'
  }
}

```

Selle lõimingu jaoks puudub `Microsoft.Search/searchServices/dataConnections` ARM-i ressurss. Seadista Searchi indeks, andmeallikas, indekseerija/oskuste kogum või vektoriseerija toetatud Searchi andmetasandi API-de kaudu. Kui Search kutsub manustamismudelit, luba selle hallatav identiteet, anna sellele vastav mudeliroll ning seadista manustamisoskus/või vektoriseerija. Vaata [integreeritud vektoriseerimist](https://learn.microsoft.com/azure/search/vector-search-integrated-vectorization).

### Muster 3: Document Intelligence'i lõiming

**Kasutusjuht**: Dokumentide töötlemise ja analüüsi töövood

```bicep
// Document Intelligence service
resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: documentIntelligenceName
  location: location
  kind: 'FormRecognizer'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: documentIntelligenceName
  }
}

// Storage for document processing
resource storageAccount 'Microsoft.Storage/storageAccounts@2023-01-01' = {
  name: storageAccountName
  location: location
  sku: {
    name: 'Standard_LRS'
  }
  kind: 'StorageV2'
  properties: {
    accessTier: 'Hot'
    allowBlobPublicAccess: false
  }
}
```

## 🔧 Konfiguratsioonimustrid

### Keskkonnamuutujate seadistamine

Kui jätta kõrvale dokumenteeritud AZD sätted, näiteks `AZURE_LOCATION`, on need **kohandatud malli sisendnimed**. Need ei avalda mõju, kui mall/neid parameetrite ja hostkeskkonna vastenduste kaudu ei tarbi. Kasuta `azure-search-openai-demo`puhul selle tegelikke nimesid, näiteks `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` ja `AZURE_SEARCH_SERVICE_SKU` selle asemel. Mudeli läbilaskevõime ei ole konto SKU.

**Tootmiskonfiguratsioon:**
```bash
# Core AI services
azd env set AZURE_OPENAI_ENDPOINT "https://your-openai.openai.azure.com/"
azd env set AZURE_SEARCH_ENDPOINT "https://your-search.search.windows.net"
azd env set AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT "https://your-formrec.cognitiveservices.azure.com/"

# Model configurations
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd env set AZURE_OPENAI_EMBEDDING_MODEL "text-embedding-3-large"

# Performance settings
azd env set AZURE_OPENAI_CAPACITY 30
azd env set AZURE_SEARCH_SKU "standard"
```

**Arenduskeskkonna konfiguratsioon:**
```bash
# Cost-optimized settings for development
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set AZURE_DOCUMENT_INTELLIGENCE_SKU "F0"  # Free tier
```

### Turvaline konfiguratsioon Key Vaultiga

Eelista Entra ID-d, jättes kohaliku võtmeautentimise keelatuks. Järgnev on ainult **pärandvariant võtmeautentimisega** rakenduste jaoks, mis vajavad võtmeid: selleks on vaja lubatud võtmeautentimisega kontot, rakenduse hostiga seotud identiteeti ja toimivat Key Vaulti juurdepääsu/ning võrgundust. Ära kombineeri võtme toomist sättega `disableLocalAuth: true` ja eelda, et võtmega tehtavad päringud toimivad.

```bicep
// Key Vault for secrets
resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: keyVaultName
  location: location
  properties: {
    tenantId: tenant().tenantId
    enableRbacAuthorization: false // This fragment deliberately uses access policies
    sku: {
      family: 'A'
      name: 'standard'
    }
    accessPolicies: [
      {
        tenantId: tenant().tenantId
        objectId: webAppIdentity.properties.principalId
        permissions: {
          secrets: ['get']
        }
      }
    ]
  }
}

// Store OpenAI key securely
resource openAIKeySecret 'Microsoft.KeyVault/vaults/secrets@2023-02-01' = {
  parent: keyVault
  name: 'openai-api-key'
  properties: {
    value: openAIAccount.listKeys().key1
  }
}
```

## Juurutuse töövood

### Foundry AZD-laiendused

GA töövoo jaoks installi `microsoft.foundry` komplekt, selle asemel et põhilaiendusi ükshaaval kokku panna:

```bash
# Check the core CLI, then sign in and install the GA bundle
azd version
azd auth login
azd ext install microsoft.foundry

# Verify installation and update the bundle when needed
azd ext list --installed
azd ext upgrade microsoft.foundry
```

Komplekt installib agendid, ühendused, inspektori, projektid, rutiinid, oskused ja tööriistakastid. See ei lisa käsurühma `microsoft.foundry` . Hindamised, andmestikud, peenhäälestus ja kohandatud mudelid installitakse vajaduse korral eraldi. Vaata [laienduste pakendamise juhendit](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions).

### Majutatud agendi juhend (GA)

Üks **majutatud agent** käitab sinu agendikoodi Foundry hallatavas arvutuskeskkonnas. Selles harjutuses kasutatakse algset lihtsat Python Agent Framework Responses API näidist, mitte teistes õppetundides leiduvate klassikalise Agent Service SDK koodilõikude näidist.

#### 1. Valmistumine ja lähtestamine

Kasuta tühja kataloogi väljaspool selle kursuse hoidlat. Installi Python 3.13 või uuem versioon ning ajakohane [uv väljalase](https://docs.astral.sh/uv/getting-started/installation/). Eraldiseisvad uv installid võivad kasutada käsku `uv self update`. Kontrolli [majutatud agendi õigusi](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions), mudeli saadavust ja kvooti oma tellimuses ja piirkonnas enne ressursside loomist. Azure'i ressursid ja kohalikud mudelikutsed on tasulised.

Lõpeta ülaltoodud `azd auth login` ja komplekti installimine. Kohaliku näidiskoodi jaoks kasutatakse käsku `DefaultAzureCredential`; kui kasutad Azure CLI identimisteavet, logi sisse käsuga `az login` sama konto ja rentniku kaudu nagu AZD-s. AZD-ga sisselogimine ei tähenda Azure CLI-sse sisselogimist.

Käivita see üherealine käsk Bashis või PowerShellis:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

Vali uus või olemasolev Foundry projekt ning soovitud tellimus ja piirkond. Olemasoleva mudelijuurutuse taaskasutamiseks lisa lähtestuskäsule `--model-deployment <existing-deployment-name>` käsk **enne selle käivitamist**, ja vali olemasolev projekt. Ülejäänud käskude jaoks jää kataloogi, mis sisaldab loodud faili `azure.yaml` .

#### 2. Juurutuse määratluse ülevaatamine

Ava fail `azure.yaml` ja leia need sätted [algsest näidisest](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml):

| Säte | Mida kontrollida |
|---------|---------------|
| `host: azure.ai.project` ja `deployments` | Soovitud Foundry projekt ja mudeli nimi, versioon, juurutuse SKU ning võimsus |
| `host: azure.ai.agent` ja `project` | Majutatud agent ja selle lähtekoodi sisaldav kataloog |
| `codeConfiguration` | Pythoni käituskeskkond ja sisenemispunkt; üle vaadatud näidis kasutab väärtusi `python_3_13` ja `main.py` |
| `uses` | Sõltuvus Foundry projekti teenusest |
| `container.resources` | Protsessori ja mälu eraldus, kuigi kood koostatakse kaugkeskkonnas |
| `env` | Mudeli juurutuse vastendus ja säte `PYTHONNOUSERSITE: "1"` kasutajasaidil olevate pakettide laadimise keelamiseks |
| `infra.provider` | `microsoft.foundry`, mis loob vajaliku taristu |

Kinnita üle vaadatud fail `azure.yaml` ja agendikood koos. Alustamiseks pole käsitsi kirjutatud taristukoodi vaja; kui soovid muudetavaid ettevalmistusfaile, järgi juhendit [taristu eraldamiseks](https://learn.microsoft.com/azure/foundry/agents/concepts/cli-infrastructure) Bicepi või Terraformi jaoks ja jätka kasutades `azd provision`. Ära kinnita identimisteavet ega `.azure/` keskkonnaolekut.

#### 3. Ressursside loomine ja kohalik testimine

```bash
azd provision
azd ai agent run
```

Ressursside loomisel võidakse luua puuduvad mudelijuurutused **ka korduskasutatavas projektis**. Vaata mudeliviibad üle ja vali saadaolev veebipõhine juurutustüüp, näiteks Global Standard või Data Zone Standard; kvoot ja piirkondlik tugi on erinevad.

Kohalik käivitus valmistab sõltuvused ette ja avab **Agent Inspectori**, , kus saad päringuid, vastuseid ning tööriista- ja/mudelitegevust kontrollida. Jäta see tööle ja ava samas projektikataloogis teine terminal:

```bash
azd ai agent invoke --local "Explain one benefit of keeping agent deployment settings with application code."
```

**Kontrollpunkt:** Veendu, et saad asjakohase vastuse ja näed sellega seotud kohalikku tegevust. Ka kohalik käitus kutsub sinu Azure'i mudelijuurutust; see pole võrguühenduseta ega tasuta test. Kasuta sünteetilisi viipasid ning väldi saladuste või tundlike andmete avaldamist inspektori väljundis.

#### 4. Juurutamine ja võrdlemine

Kui oled lõpetanud, peata kohalik käitus klahvikombinatsiooniga Ctrl+C. Enne kaugkäivitust seadista või kontrolli projekti [Application Insightsi ühendust ja jälgede lugemise õigusi](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources#connect-application-insights-for-agent-tracing).

```bash
azd deploy
azd ai agent invoke "Explain one benefit of keeping agent deployment settings with application code."
```

Koodijuurutuse režiimis laadib AZD lähtekoodi üles Foundry kaugkoosteks; selleks pole kohalikku konteineri koostamist vaja. Juurutuse väljund sisaldab mänguväljaku ja lõpp-punkti linke. Kontrolli juurutatud agendi vastust ja selle pilvejälge; ainult kohalikud Inspectori sündmused ei tõenda, et pilvejälgede salvestamine toimib.

Edaspidiste muudatuste jaoks vaata toetatud majutatud agendi konfiguratsioon üle käsuga `azd deploy --preview`. Vaata logisid käsuga `azd ai agent monitor --follow`või diagnoosi seadistus- ja juurdepääsuprobleeme käsuga `azd ai agent doctor`. Juurutuse eelvaade ei asenda täielikku taristu- ega turbeülevaatust.

#### 5. Korratava kvaliteedikontrolli lisamine

Installi eraldi välja antud hindamislaiendus ja loo seejärel testimise mustandvarad:

```bash
azd ext install azure.ai.evaluations
azd ai eval generate
```

Kirjelda agendi soovitud käitumist ja vali **andmestik ning hindaja**, seejärel **lülita sisse**. Enne hindamise seadistamist vaata loodud testjuhtumid ja hindamisrubriik üle ning muuda neid, lisades ka sobimatu küsimuse juhtumi:

```bash
azd ai eval init --name quality
```

Vali üle vaadatud andmestik ja rubriik ning kinnita hindamismudeli juurutus. Kontrolli `evals/azure.eval.yaml` ja selle hindamisteenuse viidet failis `azure.yaml`, seejärel registreeri varad ja käivita hindamine:

```bash
azd up
azd ai eval run start --eval quality
```

Kontrolli hindeid ning nurjunud või tõrgetega juhtumeid; hindamise lõpetamine ei tähenda automaatselt kvaliteedikontrolli läbimist. Ka genereerimise ja hindamise eest tuleb mudelitasu maksta. Kinnita mittekonfidentsiaalne konfiguratsioon, andmestikud ja rubriigid, et meeskonnaliikmed saaksid muudatusi võrrelda. `azd ai agent optimize` Saab ühilduvat hindamist kasutada lähtealusena, kuid vaata kandidaadid enne nende selgesõnalist juurutamist üle. Vaata [kvaliteediväravaid ja migreerimist](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) vanemate projektide ja CI jaoks.

#### 6. Töövoo taaskasutamine CI-s/ja CD-s

Pärast edukat `azd up`käsku käivita `azd pipeline config` ja vaata loodud GitHub Actionsi või Azure DevOpsi töövoog üle. Installi `microsoft.foundry` käituskeskkonda ning `azure.ai.evaluations` kui käivitad hindamisi. Säilita loodud koodi väljavõtmise, sisselogimise ja keskkonna sätted; installimine üksi ei autendi konveierit.

Kasuta iga etapi jaoks eraldi AZD keskkonda, anna konveieri identiteedile vajalikud ressursi- ja Foundry õigused ning hoia identimisteavet konveieri saladustes või kasuta liitidentiteeti. Kinnita hindamisvarad ja kontrolli, et identiteedil oleks juurdepääs viidatud andmestikele/ja hindajatele. Vaata [kursuse konveieri näidet](../chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration) ja [Foundry CI//CD juhendit](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli).

#### 7. Korista ressursid läbimõeldult

Kui tegu on **uue projektiga, mille see keskkond lõi**, vaata loetletud ressursid käsuga `azd down` üle enne kinnitamist: see kustutab ressursirühma ja kõik selles sisalduva.

Kui tegu on **taaskasutatava projektiga**, `azd down` jätab alles projekti, majutatud agendi ja muud ressursid. Eemalda ainult soovimatud ressursid, mis kuuluvad sulle, järgides [kiirjuhendi koristusjuhiseid](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources); ära kustuta ühe harjutuse koristamiseks jagatud ressursirühma.

**Lõpetamise kontroll:** Selgita, millised sätted juhivad kohalikku ja pilvekäitumist, näita kohalikke ja juurutatud vastuseid, vaata hindamistulemus üle ning tee kindlaks, millised ressursid pärast koristamist alles jäävad.

### Valikuline: loo karkass Microsoft Foundry Skilliga

Installi [Microsoft Foundry Skill](https://learn.microsoft.com/azure/foundry/how-to/develop/use-microsoft-foundry-skill) oma koodiagendi keskkonda ja ava seejärel eraldi tühi kaust. Palu sellel luua lihtsa Python Agent Framework Responses API näidise karkass koodijuurutuse režiimis, selgitada loodud faili `azure.yaml`, ning teha ettepanek tellimuse, piirkonna, projekti ja mudelijuurutuse kohta. Nõua enne Azure'i ressursside loomist heakskiitu **ning**, paluda kohalikku testi ja peatuda enne juurutamist. Vaata selle väljund üle ning jätka ülaltoodud juurutustoimingutega alles siis, kui oled valmis.

Olemasolevate projektide puhul `--template`/`-t` asendab aegunud `--manifest`/`-m` kirjapildi; lipu muutmine ei migreeri pärandmanifestide ega pesastatud agendikonfiguratsiooni. Vt [AI CLI viitejuhend](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init).

### Ühe käsuga juurutamine

```bash
# Deploy everything with one command
azd up

# Or deploy incrementally
azd provision  # Infrastructure only
azd deploy     # Application only

# For long-running AI app deployments in azd 1.23.11+
azd deploy --timeout 1800
```

### Keskkonnapõhised juurutused

```bash
# Development environment
azd env new development
azd env set AZURE_LOCATION eastus
azd env set ENVIRONMENT_TYPE dev
azd up

# Production environment
azd env new production
azd env set AZURE_LOCATION westus2
azd env set ENVIRONMENT_TYPE prod
azd env set AZURE_OPENAI_CAPACITY 100
azd up
```

## Seire ja vaadeldavus

### Application Insightsi integreerimine

```bicep
// Application Insights for AI application monitoring
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
  }
}

// Custom metrics for AI operations
```

See loob Insightsi ressursi, mitte telemeetriainstrumentatsiooni. Kui teie rakendus hakkab väljuvate mudelikutsete kohta span-andmeid väljastama, käivitage Application Insightsi logides see näidispäring (kohandage filtrit tegelikele span-nimedele):

```kusto
dependencies
| where target contains "openai"
| summarize RequestCount = count(), AvgDuration = avg(duration),
    SuccessRate = countif(success == true) * 100.0 / count()
  by bin(timestamp, 5m)
```

### Kulude jälgimine

```bicep
// Supply the first day of the current UTC month, e.g. 2026-11-01T00:00:00Z.
param budgetStartDate string

// Budget alert for AI services
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-services-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 500
    category: 'Cost'
    notifications: {
      notification1: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'admin@company.com'
        ]
      }
    }
  }
}
```

Kasutage tegelikku adressaati ja kontrollige arveldusulatuse õigusi. Eelarve saadab teavitusi, kuid ei piira kulutusi.

## 🔐 Turvalisuse head tavad

### Hallatava identiteedi konfigureerimine

```bicep
// Managed identity for the web application
resource webAppIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: '${appName}-identity'
  location: location
}

// Assign OpenAI User role
resource openAIRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, webAppIdentity.id, 'Cognitive Services OpenAI User')
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: webAppIdentity.properties.principalId
    principalType: 'ServicePrincipal'
  }
}
```

### Võrguturve

See lõpp-punkti fragment vajab ka privaatset DNS-tsooni/rühma, VNeti linke, rakenduse VNeti ühenduvust ja selgesõnalist avaliku juurdepääsu poliitikat. Ainult privaatse lõpp-punkti loomine ei keela avalikku juurdepääsu.

```bicep
// Private endpoints for AI services
resource openAIPrivateEndpoint 'Microsoft.Network/privateEndpoints@2023-04-01' = {
  name: '${openAIAccountName}-pe'
  location: location
  properties: {
    subnet: {
      id: virtualNetwork.properties.subnets[0].id
    }
    privateLinkServiceConnections: [
      {
        name: 'openai-connection'
        properties: {
          privateLinkServiceId: openAIAccount.id
          groupIds: ['account']
        }
      }
    ]
  }
}
```

## Jõudluse optimeerimine

### Vahemällu salvestamise strateegiad

```yaml
# azure.yaml - Redis cache integration
services:
  api:
    project: ./api
    host: containerapp
    env:
      REDIS_CONNECTION_STRING: ${REDIS_CONNECTION_STRING}
      CACHE_TTL: "3600"
```

```bicep
// Existing Azure Cache for Redis example; use Azure Managed Redis for new designs.
resource redisCache 'Microsoft.Cache/redis@2023-04-01' = {
  name: redisCacheName
  location: location
  properties: {
    sku: {
      name: 'Basic'
      family: 'C'
      capacity: 1
    }
    enableNonSslPort: false
    minimumTlsVersion: '1.2'
  }
}
```

Azure Cache for Redis Basic/Standard/Premiumi tugi lõpetatakse [kasutuselt kõrvaldamise ajakava](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq); kasutage uute juurutuste jaoks Azure Managed Redist ja järgige selle ajakohaseid malli/autentimisjuhiseid. Piiritlege vahemällu salvestatud AI-vastused autoriseerimise, mudeli/juhiste ja andmete versiooni järgi ning määrake aegumine; ärge jagage privaatseid vastuseid üksnes päringu teksti põhjal.

### Automaatse skaleerimise konfigureerimine

**Osaline ressursimääratlus:** ühendage need skaleerimise/ja sissetuleva liikluse sätted täieliku Container Appiga, millel on hallatav keskkond, konteineripilt ja ressursipiirangud. Rohkem koopiaid ei suurenda mudeli kvooti.

```bicep
// Container App with auto-scaling
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: containerAppName
  location: location
  properties: {
    configuration: {
      ingress: {
        external: true
        targetPort: 8000
      }
    }
    template: {
      scale: {
        minReplicas: 1
        maxReplicas: 10
        rules: [
          {
            name: 'http-scaling'
            http: {
              metadata: {
                concurrentRequests: '30'
              }
            }
          }
        ]
      }
    }
  }
}
```

## Levinud probleemide tõrkeotsing

### Probleem 1: OpenAI kvoot on ületatud

**Tunnused:**
- Juurutamine nurjub kvoodivigade tõttu
- Rakenduse logides kuvatakse 429 vead

**Lahendused:**
```bash
# Check current quota usage
az cognitiveservices usage list --location eastus

# Try a different region in a NEW disposable environment, not by moving resources
azd env new quota-region-test
azd env set AZURE_LOCATION westus2
azd up

# Alternative: select the ORIGINAL environment before reducing its capacity
# azd env select <original-environment>
azd env set AZURE_OPENAI_CAPACITY 10
azd provision
```

Ülaltoodud mahu muutuja kehtib ainult kohandatud malli puhul, mis on selle kasutamiseks seadistatud. RAG-i näidise jaoks kasutage `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`. Ärge muutke `AZURE_LOCATION` olemasolevate ressursside kohapealseks teisaldamiseks; looge uue piirkonna jaoks eraldi keskkond ning kavandage migreerimine ja/koristamine.

### Probleem 2: autentimise tõrked

**Tunnused:**
- 401/AI-teenuste kutsumisel kuvatakse 403 vead
- Teated „Juurdepääs keelatud”

**Lahendused:**
```bash
# Verify role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Check managed identity configuration
az containerapp identity show --name YOUR_APP --resource-group YOUR_RG

# Validate Key Vault access
az keyvault secret show --vault-name YOUR_KV --name openai-api-key --query id -o tsv
```

### Probleem 3: mudeli juurutamise probleemid

**Tunnused:**
- Mudelid pole juurutuses saadaval
- Teatud mudeliversioonid ei tööta

**Lahendused:**
```bash
# List available models by region
az cognitiveservices model list --location eastus

# Update model version in bicep template
# Check model capacity requirements
```

## Näidismallid

Need on alternatiivid, mitte järjestikku käivitatavad käsud. Käivitage igaüks eraldi tühjas kataloogis. Selgesõnaline `.` sihtkoht jätab lähtestamise praegusesse kataloogi; muidu võib praegune AZD luua mallinimelise alamkataloogi, muutmata kesta töökataloogi.

### RAG-vestlusrakendus (Python)

**Andmehoidla**: [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo)

**Teenused**: Azure OpenAI + Azure AI Search + Azure Container Apps + Azure Blob Storage

**Kirjeldus**: RAG-vestluse näidisrakendus, mille abil saab Azure AI Searchi otsingufunktsiooni kasutades esitada küsimusi oma dokumentide kohta. Enne kasutamist tutvuge praeguse näidise toetatud mudelite, valikuliste funktsioonide, kulujuhiste ja tootmiskeskkonna jaoks vajalike täiustustega; näidise juurutamine ei muuda rakendust automaatselt tootmiskõlblikuks.

**Kiirstart**:
```bash
azd init --template azure-search-openai-demo .
azd up
```

### RAG-vestlusrakendus (.NET)

**Andmehoidla**: [azure-search-openai-demo-csharp](https://github.com/Azure-Samples/azure-search-openai-demo-csharp)

**Teenused**: Azure OpenAI + Azure AI Search + Azure Container Apps + Semantic Kernel

**Kirjeldus**: .NET-i/C# vastav Pythonis loodud RAG-vestluse näidislahendus. Loodud ASP.NET Core Minimal API ja Blazor WebAssembly kasutajaliidesega. Sisaldab häälvestlust, GPT-4o-mini nägemistuge ning kaasrakendust .NET MAUI Blazor Hybrid töölaua- ja/mobiiliklienti.

**Kiirstart**:
```bash
azd init --template azure-search-openai-demo-csharp .
azd up
```

### RAG-vestlusrakendus (Java)

**Andmehoidla**: [azure-search-openai-demo-java](https://github.com/Azure-Samples/azure-search-openai-demo-java)

**Teenused**: Azure OpenAI + Azure AI Search + Azure Container Apps / AKS + Langchain4J + Azure Cosmos DB

**Kirjeldus**: RAG-vestluse näidise Java-versioon, mis kasutab tehisintellekti korraldamiseks Langchain4J-d. Toetab mikroteenuste sündmuspõhist arhitektuuri ja mitut otsingustrateegiat (tekst-, vektor- ja hübriidotsing), dokumentide üleslaadimist Azure Document Intelligence'i abil ning juurutamist kas Azure Container Appsis või Azure Kubernetes Service'is.

**Kiirstart**:
```bash
azd init --template azure-search-openai-demo-java .
azd up
```

### Ettevõtte jaemüügi Copilot Microsoft Foundryga

**Andmehoidla**: [contoso-chat](https://github.com/Azure-Samples/contoso-chat)

**Teenused**: Azure OpenAI + Microsoft Foundry + Prompty + Azure AI Search + Azure Container Apps + Azure Cosmos DB

**Kirjeldus**: Algusest lõpuni jaemüügi RAG-i Copilot, mis kasutab Microsoft Foundryt ja Promptyt. Contoso Outdoor jaemüüja vestlusrobot, mis tugineb tootekataloogi ja klienditellimuste andmetele. Näitab kogu GenAIOpsi töövoogu — prototüübi loomine Promptyga, hindamine tehisintellekti abil töötavate hindajatega ning juurutamine AZD abil Container Appsi.

**Kiirstart**:
```bash
azd init --template contoso-chat .
azd up
```

### Loovkirjutamise mitme agendiga rakendus

**Andmehoidla**: [contoso-creative-writer](https://github.com/Azure-Samples/contoso-creative-writer)

**Teenused**: Azure OpenAI + Azure AI Agent Service + Bing Grounding + Azure AI Search + Azure Container Apps

**Kirjeldus**: Mitme agendiga näidis, mis demonstreerib Prompty abil AI-agentide orkestreerimist. Kasutab uurimisagenti (Bing Groundingut Azure AI Agent Service'is), tooteagenti (Azure AI Searchi), kirjutajaagenti ja toimetajaagenti, kes koostavad koostöös põhjalikult uuritud artikleid. Sisaldab CI/ja CD-d koos hindamisega GitHub Actionsis.

**Kiirstart**:
```bash
azd init --template contoso-creative-writer .
azd up
```

### Serverita RAG-vestlus (JavaScript/TypeScript)

**Andmehoidla**: [serverless-chat-langchainjs](https://github.com/Azure-Samples/serverless-chat-langchainjs)

**Teenused**: Azure OpenAI + Azure Functions + Azure Static Web Apps + Azure Cosmos DB for NoSQL + LangChain.js

**Kirjeldus**: Täielikult serverita RAG-vestlusrobot, mis kasutab LangChain.js-i, Azure Functionsi API jaoks ja Azure Static Web Appsi majutuseks. Azure Cosmos DB-d kasutatakse nii vektorandmehoidla kui ka vestlusajaloo andmebaasina. Toetab kohalikku arendust Ollamaga, et testida tasuta.

**Kiirstart**:
```bash
azd init --template serverless-chat-langchainjs .
azd up
```

### Vestlus teie andmetega — lahenduse kiirendi

**Andmehoidla**: [chat-with-your-data-solution-accelerator](https://github.com/Azure-Samples/chat-with-your-data-solution-accelerator)

**Teenused**: Microsoft Foundry + Azure Container Apps (veeb/API/andmete sissevõtt) + Azure AI Search koos Cosmose DB-ga või PostgreSQL koos pgvectoriga

**Kirjeldus**: Dokumentidele tugineva vestluse kiirendi koos viidetega. Praegune näidis majutab Reacti kasutajaliidest, FastAPI taustateenust ja Functionsi andmete sissevõtu töötlust Container Appsis; orkestreerimiseks saab valida Agent Frameworki või LangGraphi. Andmebaasi/otsinguvõimalused valitakse juurutamisel. See on lähtepunkt, mitte valmislahendus tootmiskeskkonna jaoks; ärge eeldage, et vanemad App Service'i, Semantic Kerneli või Prompt Flow variandid kirjeldavad praegust vaikekonfiguratsiooni.

**Kiirstart**:
```bash
azd init --template chat-with-your-data-solution-accelerator .
azd up
```

### AI-reisiagendid — mitme agendi MCP-orkestreerimine

**Andmehoidla**: [azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents)

**Teenused**: Azure OpenAI + Microsoft Foundry + Azure Container Apps + MCP-serverid (.NET, Python, Java, TypeScript)

**Kirjeldus**: Mitme agendi AI-orkestreerimise näidisrakendus, mis kasutab kolme raamistikku (LangChain.js, LlamaIndex.TS ja Microsoft Agent Framework). Sisaldab MCP (Model Context Protocoli) servereid neljas keeles, mis on juurutatud serverita Azure Container Appsina koos OpenTelemetry seirega.

**Kiirstart**:
```bash
azd init --template azure-ai-travel-agents .
azd up
```

> **Sirvi veel malle**: Külasta [Awesome AZD AI Template Galleryt](https://azure.github.io/awesome-azd/?tags=ai) et näha praegu saadaolevaid malle eri keelte ja kasutusjuhtude jaoks. Iga lingitud näide asub välises andmehoidlas ega kuulu selle kursuse kohalike näidete hulka; enne juurutamist kontrollige selle ajakohaseid eeltingimusi ja tootmiskeskkonna juhiseid.

## Järgmised sammud

1. **Proovi näiteid**: Alusta oma kasutusjuhtumiga sobivast valmis mallist
2. **Kohanda vastavalt oma vajadustele**: Muuda taristut ja rakenduse koodi
3. **Lisa seire**: Rakenda terviklik vaadeldavus
4. **Optimeeri kulusid**: Häälesta konfiguratsioon oma eelarve järgi
5. **Turva juurutus**: Rakenda ettevõttekeskkonna turbemustreid
6. **Skaleeri tootmiskeskkonnaks**: Lisa mitme piirkonna ja kõrge käideldavuse funktsioonid

## 🎯 Praktilised harjutused

### Harjutus 1: juuruta Microsoft Foundry Models vestlusrakendus (30 minutit)
**Eesmärk**: Juuruta ja testi AI-vestluse näidisrakendust

```bash
# Initialize template
mkdir ai-chat-demo && cd ai-chat-demo
azd init --template azure-search-openai-demo .

# Set environment variables
azd env set AZURE_LOCATION eastus2
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 30

# Deploy
azd up

# Test the application
azd show
# Open the web endpoint shown; do not assume a service name/JSON shape.

# Monitor AI operations
azd monitor

# Review the listed resources and confirm cleanup
azd down
```

**Edu kriteeriumid:**
- [ ] Juurutus lõpeb kvoodivigadeta
- [ ] Vestlusliidesele pääseb brauseris ligi
- [ ] Küsimusi saab esitada ja tehisintellektilt vastuseid saada
- [ ] Application Insights kuvab telemeetriat
- [ ] Ressursid on edukalt kustutatud

**Kulu:** Enne juurutamist tutvuge näidise ajakohase kulujuhendi ja valitud SKU-dega. Arveldamine jätkub kuni ressursside kustutamiseni; iga konfiguratsiooni puhul ei kehti kindel 30-minutiline kuluhinnang.

### Harjutus 2: konfigureeri mitme mudeli juurutus (45 minutit)
**Eesmärk**: Juuruta mitu eri konfiguratsiooniga AI-mudelit

**Lähtepunkt:** Olemasolev Azure OpenAI konto ja AZD ressursirühma moodul, mis saab seda faili kutsuda. Loo redaktoris järgmise sisuga fail `infra/ai-models.bicep` . Seda ei juurutata automaatselt pelgalt selle tõttu, et see asub `infra/`.

```bicep
param openAiAccountName string

resource openAi 'Microsoft.CognitiveServices/accounts@2023-05-01' existing = {
  name: openAiAccountName
}

// gpt-4.1-mini for general chat
resource gpt4omini 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-4.1-mini'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 30
  }
}

// Text embedding for search
resource embedding 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'text-embedding-3-large'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'text-embedding-3-large'
      version: '1'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 50
  }
  dependsOn: [gpt4omini]
}
```

Konto omavas ressursirühma ulatusega moodulis lisa mooduli väljakutse (kohanda sümboli nime oma tegelikule kontole vastavaks):

```bicep
module additionalModels 'ai-models.bicep' = {
  name: 'additional-models'
  params: {
    openAiAccountName: openAIAccount.name
  }
}
```

Ära deklareeri samu juurutusi mõlemas moodulis. Kui AZD-i sisenemispunkt on tellimuse ulatusega, kutsu seda ressursirühma ulatusega alamoodulist ja kohanda suhtelist teed. Koosta seda sisaldav moodul käsuga `az bicep build --file <path-to-containing-module>`, seejärel:

```bash
azd provision
az cognitiveservices account deployment list \
  --name YOUR_OPENAI_ACCOUNT --resource-group YOUR_RG \
  --query "[].{deployment:name,model:properties.model.name,version:properties.model.version,capacity:sku.capacity}" -o table
```

**Edu kriteeriumid:**
- [ ] Mitu mudelit on edukalt juurutatud
- [ ] Rakendatud on erinevad mahu sätted
- [ ] Mudelid on API kaudu kättesaadavad
- [ ] Rakendusest saab kutsuda mõlemat mudelit

### Harjutus 3: rakenda kulude jälgimine (20 minutit)
**Eesmärk**: Seadista eelarveteavitused ja kulude jälgimine

**Lähtepunkt:** Ülaltoodud eelarvemuster ja ressursirühma ulatusega taristumoodul. Lisa see ressurss redaktori abil; edasta `budgetStartDate` parameetrite vastendusest (ära deklareeri parameetrit uuesti, kui see on juba deklareeritud). Asenda adressaat ja veendu, et sul on eelarve kirjutamise õigus.

```bicep
param budgetStartDate string
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-monthly-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 200
    category: 'Cost'
    notifications: {
      notification1: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: ['your-email@example.com']
      }
      notification2: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 100
        contactEmails: ['your-email@example.com']
      }
    }
  }
}
```

```bash
# Deploy budget alert
azd provision

# Verify the budget at its resource-group scope
az rest --method get \
  --url "https://management.azure.com/subscriptions/YOUR_SUB/resourceGroups/YOUR_RG/providers/Microsoft.Consumption/budgets/ai-monthly-budget?api-version=2024-08-01"
```

Oodatud tulemus: vastus sisaldab `amount: 200`, mõlemat lävendit ja sinu adressaati. Kontrolli portaali kuluhalduse jaotises tegelikke tasusid; kuluandmed viibivad ning lühikese harjutuse ajal ei pruugi teavitus käivituda.

**Edu kriteeriumid:**
- [ ] Azure'is on eelarveteavitus loodud
- [ ] Meiliteavitused on konfigureeritud
- [ ] Azure'i portaalis saab kuluandmeid vaadata
- [ ] Eelarvelävendid on sobivalt määratud

## 💡 Korduma kippuvad küsimused

<details>
<summary><strong>Kuidas vähendada arenduse ajal Microsoft Foundry Modelsi kulusid?</strong></summary>

1. **Kontrolli hindu**: Azure OpenAI mudelite jaoks pole universaalset tasuta 50 000 tokeni suurust kuupiirangut
2. **Vali võimsus sobivaks**: Maht `10` tähistab nende Standardi tekstimudelite puhul tavaliselt 10 000 TPM-i, mitte 10 TPM-i. Selle päringumäära vähendamine ei vähenda tokeni hinda
3. **Kasuta käsku azd down**: Kustuta ajutised ressursid, kui sa aktiivselt ei arenda (see ei tähenda ressursside eraldamise lõpetamist)
4. **Salvesta vastused vahemällu**: Rakenda korduvate päringute jaoks Redis-vahemälu
5. **Kasuta promptide koostamise võtteid**: Vähenda tokenite kasutust tõhusate promptidega

```bash
# Development configuration
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
azd provision
# Caching requires application code and infrastructure; no universal AZD toggle.
```
</details>

<details>
<summary><strong>Mis vahe on Microsoft Foundry Modelsil ja OpenAI API-l?</strong></summary>

**Microsoft Foundry Models**:
- Ettevõttetaseme turve ja vastavus
- Privaatvõrgu integreerimine
- SLA-garantiid
- Hallatava identiteedi autentimine
- Saadaval on suuremad kvoodid

**OpenAI API**: Eraldi teenusepakkuja/API-pakkumine, millel on eraldi mudelite saadavus, hinnakujundus, autentimine ja ettevõtetele mõeldud ühenduvusvõimalused. Võrdle praeguseid pakkumisi, selle asemel et eeldada, et teenus kasutab ainult avalikku internetti või pakub alati esimesena uusimaid mudeleid.

Vali oma organisatsiooni vajaduste järgi; selle kursuse Azure'i-põhised hallatava identiteedi ja privaatlingi näited kehtivad Azure'is majutatud teenustele, mitte kõigile mudeli/teenusepakkujatele Foundry kataloogis.
</details>

<details>
<summary><strong>Kuidas lahendada Microsoft Foundry Modelsi kvoodi ületamise tõrkeid?</strong></summary>

```bash
# Check current quota
az cognitiveservices usage list --location eastus2

# Try different region
azd env new quota-region-test
azd env set AZURE_LOCATION westus2
azd up

# Alternative: select the original environment before reducing capacity
# azd env select <original-environment>
azd env set AZURE_OPENAI_CAPACITY 10
azd provision

# Request quota increase
# Go to Azure Portal > Quotas > Request increase
```
</details>

<details>
<summary><strong>Kas saan kasutada Microsoft Foundry Modelsiga oma andmeid?</strong></summary>

Jah! Kasuta **Azure AI Searchi** RAG-i jaoks (Retrieval Augmented Generation ehk otsinguga täiendatud genereerimine):

```yaml
# azure.yaml
services:
  ai:
    project: ./api
    host: containerapp
    env:
      AZURE_SEARCH_ENDPOINT: ${AZURE_SEARCH_ENDPOINT}
      AZURE_SEARCH_INDEX: ${AZURE_SEARCH_INDEX}
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
```

Vaata malli [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) . li
</details>

<details>
<summary><strong>Kuidas AI-mudelite lõpp-punkte turvata?</strong></summary>

**Parimad tavad**:
1. Kasuta hallatavat identiteeti (ilma API-võtmeteta)
2. Luba privaatsed lõpp-punktid
3. Konfigureeri võrguturberühmad
4. Piira päringute sagedust
5. Kasuta saladuste jaoks Azure Key Vaulti

```bicep
// Managed Identity authentication
resource webAppIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: 'web-identity'
  location: location
}

resource openAIRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, webAppIdentity.id)
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: webAppIdentity.properties.principalId
  }
}
```
</details>

## Kogukond ja tugi

- **Microsoft Foundry Discord**: [#Azure'i kanal](https://discord.gg/microsoft-azure)
- **AZD GitHub**: [Probleemid ja arutelud](https://github.com/Azure/azure-dev)
- **Microsoft Learn**: [Ametlik dokumentatsioon](https://learn.microsoft.com/azure/ai-studio/)
- **Agendi oskused**: [Microsoft Foundry oskus saidil skills.sh](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry) - Installi Azure'i ja Foundry agendi oskused oma redaktorisse, kasutades `npx skills add microsoft/github-copilot-for-azure`

---

**Peatükkide navigeerimine:**
- **📚 Kursuse avaleht**: [AZD algajatele](../../README.md)
- **📖 Praegune peatükk**: Peatükk 2 – tehisintellektikeskne arendus
- **⬅Eelmine peatükk**: [Peatükk 1: sinu esimene projekt](../chapter-01-foundation/first-project.md)
- **➡Järgmine**: [AI-agendid](agents.md)
- **🚀 Järgmine peatükk**: [Peatükk 3: konfiguratsioon](../chapter-03-configuration/configuration.md)

**Vajad abi?** Liitu meie kogukonna aruteludega või ava hoidlas probleem. Azure AI + AZD kogukond aitab sul edu saavutada!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->