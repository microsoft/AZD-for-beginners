# Microsoft Foundry integravimas su AZD

**Skyriaus naršymas:**
- **📚 Kurso pradžia**: [AZD pradedantiesiems](../../README.md)
- **📖 Dabartinis skyrius**: 2 skyrius – DI grindžiamas kūrimas
- **⬅️ Ankstesnis skyrius**: [1 skyrius: pirmasis projektas](../chapter-01-foundation/first-project.md)
- **➡️ Kitas**: [DI agentai](agents.md)
- **🚀 Kitas skyrius**: [3 skyrius: konfigūracija](../chapter-03-configuration/configuration.md)

## Apžvalga

Šiame vadove parodoma, kaip integruoti Microsoft Foundry paslaugas su Azure Developer CLI (AZD) siekiant supaprastinti DI programų diegimą. Microsoft Foundry yra išsami platforma DI programoms kurti, diegti ir valdyti, o AZD supaprastina infrastruktūros ir diegimo procesą.

## Kas yra Microsoft Foundry?

Microsoft Foundry – vieninga Microsoft platforma DI kūrimui, apimanti:

- **Modelių katalogas**: Prieiga prie pažangiausių DI modelių
- **Prompt Flow**: Vizualus DI darbo eigų kūrimo įrankis
- **Microsoft Foundry portalas**: Integruota DI programų kūrimo aplinka
- **Diegimo parinktys**: Įvairios prieglobos ir mastelio keitimo parinktys
- **Sauga ir saugumas**: Integruotos atsakingo DI funkcijos

## AZD + Microsoft Foundry: geriau kartu

| Funkcija | Microsoft Foundry | AZD integravimo pranašumas |
|---------|-----------------|------------------------|
| **Modelio diegimas** | Diegimas portale rankiniu būdu | Automatizuoti, pakartojami diegimai |
| **Infrastruktūra** | Projekto ir išteklių konfigūracija | Pradėkite nuo `azure.yaml`; prireikus eksportuokite į Bicep arba Terraform |
| **Aplinkų valdymas** | Dėmesys vienai aplinkai | Kelios aplinkos (kūrimo/paruošimo/produkcinė) |
| **CI/CD integravimas** | Diegimo ir vertinimo paslaugos | Pakartotinai naudokite konfigūraciją GitHub Actions arba Azure DevOps |
| **Išlaidų valdymas** | Pagrindinė stebėsena | Aplinkai pritaikytas išlaidų optimizavimas |

## Būtinosios sąlygos

- Azure prenumerata su reikiamomis teisėmis
- Azure Developer CLI 1.37.0 arba naujesnė GA Foundry darbo eigai
- Prieiga prie Microsoft Foundry Models paslaugų
- Pagrindinės Microsoft Foundry žinios

> **Foundry GA naujinys (2026-11-09):** Šis `microsoft.foundry` plėtinių paketas pasiekė 1.0 versiją ir bendrąjį prieinamumą [2026 m. lapkričio 5 d.](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Toliau pateiktame vadove vadovaujamasi tuo pranešimu ir susietu Microsoft Learn trumpuoju vadovu. Tai dokumentacijos peržiūra, o ne tiesioginis diegimo patvirtinimas. Pasirenkamos peržiūros funkcijos ir atskirai išleisti plėtiniai išlaiko savo leidimo būseną.

**Mokymosi rezultatai:** Įdiegti GA paketą, peržiūrėti agento `azure.yaml`veikimą, palyginti vietinius ir įdiegtus atsakymus bei paaiškinti vertinimo, CI/CD ir išvalymo ribas. Žingsnis po žingsnio aprašytą agento diegimą rasite [priglobto agento vadove](#hosted-agent-walkthrough-ga). Toliau pateikti išteklių fragmentai apima kitus integravimo šablonus.

## Pagrindiniai integravimo šablonai

**Pavyzdžių apimtis:** Toliau pateiktas Bicep kodas apima iliustracinius išteklių fragmentus, o ne visą diegiamą šabloną. Apgaubiančiame šablone turi būti apibrėžti pavadinimai, `location`nurodomi ištekliai, tapatybės, išvestys ir programos priegloba. Kaip veikiantį pagrindą naudokite susietą pavyzdį. Bash pavyzdžiams reikia atskiro autentifikavimo naudojant Azure CLI, nepriklausomai nuo `azd auth login`.

### 1 šablonas: Microsoft Foundry Models integravimas

**Naudojimo atvejis**: Pokalbių programų su Azure OpenAI modeliais Microsoft Foundry diegimas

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

**Infrastruktūra (main.bicep):**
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

Iškvietėjui reikia susietos valdomosios tapatybės ir `Cognitive Services OpenAI User` paskyros lygmens; išjungus raktus prieiga nesuteikiama. Prieš diegdami patikrinkite regiono/modelio/SKU pasiekiamumą ir kvotą.

### 2 šablonas: AI Search + RAG integravimas

**Naudojimo atvejis**: Paieška papildyto generavimo (RAG) programų diegimas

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

Šiam integravimui nėra `Microsoft.Search/searchServices/dataConnections` ARM ištekliaus. Sukonfigūruokite Search indeksą, duomenų šaltinį, indeksavimo priemonę/įgūdžių rinkinį arba vektorizatorių naudodami palaikomas Search duomenų plokštumos API. Jei Search iškviečia įterpčių modelį, įjunkite jo valdomąją tapatybę, suteikite atitinkamą modelio vaidmenį ir sukonfigūruokite jo įterpčių įgūdį/vektorizatorių. Žr. [integruotą vektorizavimą](https://learn.microsoft.com/azure/search/vector-search-integrated-vectorization).

### 3 šablonas: Document Intelligence integravimas

**Naudojimo atvejis**: Dokumentų apdorojimo ir analizės darbo eigos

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

## 🔧 Konfigūravimo šablonai

### Aplinkos kintamųjų sąranka

Išskyrus dokumentuotus AZD parametrus, tokius kaip `AZURE_LOCATION`, tai yra **pasirinktiniai šablono įvesties pavadinimai**. Jie neturi poveikio, nebent šablonas/programa juos naudoja per parametrų ir pagrindinės aplinkos susiejimus. Jei naudojate `azure-search-openai-demo`, vietoj to naudokite tikruosius pavadinimus, tokius kaip `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` ir `AZURE_SEARCH_SERVICE_SKU` . Modelio pajėgumas nėra paskyros SKU.

**Produkcinė konfigūracija:**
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

**Kūrimo konfigūracija:**
```bash
# Cost-optimized settings for development
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set AZURE_DOCUMENT_INTELLIGENCE_SKU "F0"  # Free tier
```

### Saugi konfigūracija naudojant Key Vault

Pirmenybę teikite Entra ID ir išjunkite vietinį autentifikavimą raktais. Toliau pateiktas variantas tėra **senesnė autentifikavimo raktais alternatyva** programoms, kurioms reikalingi raktai: paskyroje turi būti įjungtas autentifikavimas raktais, programos tapatybė turi būti susieta su jos pagrindiniu kompiuteriu, o Key Vault prieiga turi veikti/tinklo konfigūracija. Nesiekite raktų gavimo su `disableLocalAuth: true` tikėdamiesi, kad skambučiai naudojant raktus veiks.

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

## Diegimo darbo eigos

### AZD plėtiniai, skirti Foundry

GA darbo eigai įdiekite `microsoft.foundry` paketą, o ne po vieną rinkite pagrindinius plėtinius:

```bash
# Check the core CLI, then sign in and install the GA bundle
azd version
azd auth login
azd ext install microsoft.foundry

# Verify installation and update the bundle when needed
azd ext list --installed
azd ext upgrade microsoft.foundry
```

Paketas įdiegia agentus, ryšius, inspektorių, projektus, procedūras, įgūdžius ir įrankių rinkinius. Jis neprideda `microsoft.foundry` komandų grupės. Vertinimai, duomenų rinkiniai, tikslinimas ir pasirinktiniai modeliai prireikus įdiegiami atskirai. Žr. [plėtinių pakavimo nuorodą](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions).

### Priglobto agento vadovas (GA)

A **priglobtas agentas** vykdo jūsų agento kodą Foundry valdomuose skaičiavimo ištekliuose. Šiame pratime naudojamas pirminis paprastas Python Agent Framework Responses API pavyzdys, o ne kituose kursuose pateikti klasikiniai Agent Service SDK fragmentai.

#### 1. Pasiruoškite ir inicijuokite

Naudokite tuščią katalogą už šio kurso saugyklos ribų. Įdiekite Python 3.13 arba naujesnę versiją ir naujausią [uv laidą](https://docs.astral.sh/uv/getting-started/installation/). Atskiras uv diegimas gali naudoti `uv self update`. Patikrinkite [priglobto agento teises](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions), modelio prieinamumą ir kvotą savo prenumeratoje bei regione prieš kurdami išteklius. Už Azure išteklius ir vietinius modelio iškvietimus taikomi mokesčiai.

Užbaikite `azd auth login` ir anksčiau aprašytą paketo diegimą. Vietiniame pavyzdžio kode naudojamas `DefaultAzureCredential`; jei naudosite Azure CLI kredencialus, prisijunkite naudodami `az login` tą pačią paskyrą ir nuomotoją kaip AZD. Prisijungimas prie AZD nereiškia, kad prisijungta prie Azure CLI.

Paleiskite šią vienos eilutės komandą Bash arba PowerShell aplinkoje:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

Pasirinkite naują arba esamą Foundry projektą ir numatytą prenumeratą bei regioną. Jei norite pakartotinai naudoti modelio diegimą, prie inicijavimo komandos pridėkite `--model-deployment <existing-deployment-name>` ir **ją paleiskite**, tada pasirinkite esamą projektą. Likusias komandas vykdykite kataloge, kuriame yra sugeneruotas `azure.yaml` .

#### 2. Peržiūrėkite diegimo apibrėžtį

Atidarykite `azure.yaml` ir raskite šiuos parametrus [pirminiame pavyzdyje](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml):

| Parametras | Ką patikrinti |
|---------|---------------|
| `host: azure.ai.project` ir `deployments` | Numatytas Foundry projektas ir modelio pavadinimas, versija, diegimo SKU bei pajėgumas |
| `host: azure.ai.agent` ir `project` | Priglobtas agentas ir katalogas, kuriame yra jo šaltinio kodas |
| `codeConfiguration` | Python vykdymo aplinka ir įvesties taškas; peržiūrėtame pavyzdyje naudojami `python_3_13` ir `main.py` |
| `uses` | Priklausomybė nuo Foundry projekto paslaugos |
| `container.resources` | CPU ir atminties paskirstymas, nors kodas kompiliuojamas nuotoliniu būdu |
| `env` | Modelio diegimo susiejimas ir `PYTHONNOUSERSITE: "1"` naudotojo svetainės paketų įkėlimo išjungimas |
| `infra.provider` | `microsoft.foundry`, kuris sugeneruoja reikiamą infrastruktūrą |

Kartu įrašykite peržiūrėtą `azure.yaml` ir agento kodą. Norint pradėti, ranka rašytos infrastruktūros nereikia; jei reikia redaguojamų parengimo failų, vadovaukitės [infrastruktūros eksportavimo](https://learn.microsoft.com/azure/foundry/agents/concepts/cli-infrastructure) instrukcijomis, skirtomis Bicep arba Terraform, ir toliau naudokite `azd provision`. Neįrašykite kredencialų ar `.azure/` aplinkos būsenos.

#### 3. Paruoškite išteklius ir išbandykite vietoje

```bash
azd provision
azd ai agent run
```

Paruošiant išteklius gali būti sukurti trūkstami modelių diegimai **net ir pakartotinai naudojamame projekte**. Peržiūrėkite modelio raginimus ir pasirinkite prieinamą internetinio diegimo tipą, pavyzdžiui, Global Standard arba Data Zone Standard; kvota ir palaikymas regione skiriasi.

Vietinis paleidimas paruošia priklausomybes ir atidaro **Agent Inspector**, kur galite tikrinti užklausas, atsakymus ir įrankių/bei modelio veiklą. Palikite jį veikti ir atidarykite antrą terminalą tame pačiame projekto kataloge:

```bash
azd ai agent invoke --local "Explain one benefit of keeping agent deployment settings with application code."
```

**Kontrolinis punktas:** Patvirtinkite, kad gaunate tinkamą atsakymą ir galite peržiūrėti susijusią vietinę veiklą. Vietinis vykdymas vis tiek iškviečia jūsų Azure modelio diegimą; tai nėra bandymas neprisijungus ar nemokamai. Naudokite sintetinius raginimus ir neatskleiskite paslapčių ar jautrių duomenų inspektoriaus išvestyje.

#### 4. Įdiekite ir palyginkite

Baigę sustabdykite vietinį vykdymą paspausdami Ctrl+C. Prieš iškviesdami nuotoliniu būdu, sukonfigūruokite arba patikrinkite projekto [Application Insights ryšį ir prieigą prie sekimo duomenų](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources#connect-application-insights-for-agent-tracing).

```bash
azd deploy
azd ai agent invoke "Explain one benefit of keeping agent deployment settings with application code."
```

Naudojant kodo diegimo režimą, AZD įkelia šaltinio kodą nuotoliniam Foundry komponavimui; šiuo keliu nereikia vietoje kurti konteinerio. Diegimo išvestyje pateikiamos žaidimų aikštelės ir galinio punkto nuorodos. Patikrinkite įdiegto agento atsakymą ir jo debesies sekimo įrašą; vien vietiniai inspektoriaus įvykiai neįrodo, kad debesies sekimas veikia.

Vėlesniems pakeitimams peržiūrėkite palaikomą priglobto agento konfigūraciją naudodami `azd deploy --preview`. Perduokite žurnalus srautu su `azd ai agent monitor --follow`, o sąrankos ir prieigos problemas diagnozuokite naudodami `azd ai agent doctor`. Diegimo peržiūra nėra išsami infrastruktūros ar saugos patikra.

#### 5. Pridėkite pakartojamą kokybės patikrą

Įdiekite atskirai išleistą vertinimų plėtinį, tada sugeneruokite juodraštinius bandymo išteklius:

```bash
azd ext install azure.ai.evaluations
azd ai eval generate
```

Aprašykite numatytą agento elgseną ir pasirinkite **duomenų rinkinį bei vertintoją**, tada **Įjunkite**. Prieš konfigūruodami vertinimą, peržiūrėkite ir redaguokite sugeneruotus atvejus bei vertinimo kriterijus, įskaitant klausimo, į kurį atsakyti negalima, atvejį:

```bash
azd ai eval init --name quality
```

Pasirinkite peržiūrėtą duomenų rinkinį ir kriterijus bei patvirtinkite vertintojo modelio diegimą. Patikrinkite `evals/azure.eval.yaml` ir su juo susijusią vertinimo paslaugos nuorodą `azure.yaml`, tada užregistruokite išteklius ir paleiskite:

```bash
azd up
azd ai eval run start --eval quality
```

Peržiūrėkite balus ir nepavykusius arba klaidų turinčius atvejus; užbaigtas vertinimas savaime nereiškia, kad kokybė atitinka reikalavimus. Generavimas ir vertinimas taip pat kainuoja modelio naudojimo mokesčius. Įrašykite nekonfidencialią konfigūraciją, duomenų rinkinius ir kriterijus, kad komandos nariai galėtų palyginti pakeitimus. `azd ai agent optimize` gali pakartotinai naudoti suderinamą vertinimą kaip pradinį atskaitos tašką, tačiau prieš aiškiai jį diegdami peržiūrėkite kandidatus. Žr. [kokybės vartus ir perkėlimą](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) senesniems projektams ir CI.

#### 6. Pakartotinai naudokite darbo eigą CI/CD

Po sėkmingo `azd up`paleiskite `azd pipeline config` ir peržiūrėkite sugeneruotą GitHub Actions arba Azure DevOps darbo eigą. Įdiekite `microsoft.foundry` vykdymo aplinkoje ir `azure.ai.evaluations` jei vykdote vertinimus. Išsaugokite sugeneruotus išsiregistravimo, prisijungimo ir aplinkos parametrus; vien įdiegus autentifikavimas nebus nustatytas.

Kiekvienam etapui naudokite atskirą AZD aplinką, suteikite dujotiekio tapatybei reikiamas išteklių ir Foundry teises, o kredencialus laikykite dujotiekio paslaptyse arba naudokite federuotąją tapatybę. Įrašykite vertinimo išteklius ir patikrinkite, ar tapatybė gali pasiekti nurodytus duomenų rinkinius/ir vertintojus. Žr. [kurso dujotiekio pavyzdį](../chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration) ir [Foundry CI/CD vadovą](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli).

#### 7. Sąmoningai išvalykite išteklius

Jei tai **naujas šioje aplinkoje sukurtas projektas**, prieš patvirtindami peržiūrėkite išteklius, kuriuos išvardija `azd down` : išteklių grupė ir visa, kas joje yra, bus ištrinta.

Jei tai **pakartotinai naudojamas projektas**, `azd down` palieka projektą, priglobtą agentą ir kitus išteklius. Pašalinkite tik nebereikalingus jums priklausančius išteklius, vadovaudamiesi [trumpojo vadovo išvalymo instrukcijomis](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources); nešalinkite bendrinamos išteklių grupės, norėdami išvalyti vieną pratimą.

**Užbaigimo patikra:** Paaiškinkite, kurie parametrai valdo vietinę ir debesijos elgseną, parodykite vietinius ir įdiegtus atsakymus, peržiūrėkite vertinimo rezultatą ir nurodykite, kurie ištekliai lieka po išvalymo.

### Pasirinktinai: sukurkite pradinį projektą naudodami Microsoft Foundry įgūdį

Įdiekite [Microsoft Foundry įgūdį](https://learn.microsoft.com/azure/foundry/how-to/develop/use-microsoft-foundry-skill) savo kodo agento aplinkoje, tada atidarykite atskirą tuščią aplanką. Paprašykite jo sukurti paprastą Python Agent Framework Responses API pavyzdį kodo diegimo režimu, paaiškinti sugeneruotą `azure.yaml`ir pasiūlyti prenumeratą, regioną, projektą bei modelio diegimą. Reikalaukite patvirtinimo **prieš kuriant Azure išteklius**, paprašykite vietinio bandymo ir sustokite prieš diegdami. Peržiūrėkite jo išvestį ir tęskite pirmiau nurodytus diegimo veiksmus tik tada, kai būsite pasiruošę.

Esamuose projektuose `--template`/`-t` pakeičia pasenusią rašybą `--manifest`/`-m`; pakeitus vėliavėlę senieji manifestai ar įdėtinė agento konfigūracija nemigruojami. Žr. [AI CLI nuorodą](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init).

### Diegimas viena komanda

```bash
# Deploy everything with one command
azd up

# Or deploy incrementally
azd provision  # Infrastructure only
azd deploy     # Application only

# For long-running AI app deployments in azd 1.23.11+
azd deploy --timeout 1800
```

### Diegimas konkrečiai aplinkai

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

## Stebėjimas ir observabilumas

### Integravimas su Application Insights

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

Taip sukuriamas „Insights“ išteklius, bet telemetrijos instrumentavimas neatliekamas. Kai jūsų programa pradės siųsti išeinančių modelio iškvietimų intervalus, vykdykite šią pavyzdinę užklausą „Application Insights Logs“ (pritaikykite filtrą pagal tikruosius intervalų pavadinimus):

```kusto
dependencies
| where target contains "openai"
| summarize RequestCount = count(), AvgDuration = avg(duration),
    SuccessRate = countif(success == true) * 100.0 / count()
  by bin(timestamp, 5m)
```

### Išlaidų stebėjimas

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

Nurodykite tikrą gavėją ir patikrinkite atsiskaitymo aprėpties teises. Biudžetas siunčia įspėjimus; tai nėra išlaidų limitas.

## 🔐 Saugos geriausios praktikos

### Valdomosios tapatybės konfigūravimas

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

### Tinklo sauga

Šiam galinio punkto fragmentui taip pat reikia privačios DNS zonos / grupės, VNet saitų, programos VNet ryšio ir aiškios viešosios prieigos politikos. Vien sukūrus privatų galinį punktą viešoji prieiga neišjungiama.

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

## Našumo optimizavimas

### Spartinimo strategijos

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

„Azure Cache for Redis Basic/Standard/Premium“ yra [planuojama nutraukti](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq); naujiems diegimams naudokite „Azure Managed Redis“ ir vadovaukitės naujausiomis šablono / autentifikavimo rekomendacijomis. Spartinamus DI atsakymus apribokite pagal autorizavimą, modelį / instrukcijas ir duomenų versiją, nustatykite galiojimo laiką; niekada nesidalykite privačiais atsakymais vien pagal užklausos tekstą.

### Automatinio mastelio keitimo konfigūravimas

**Dalinio ištekliaus aprašas:** sujunkite šiuos mastelio keitimo / įeinančio srauto nustatymus su visa „Container App“ konfigūracija, kurioje yra valdoma aplinka, konteinerio atvaizdas ir išteklių limitai. Daugiau replikų modelio kvotos nepadidina.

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

## Dažniausių problemų trikčių šalinimas

### 1 problema: viršyta „OpenAI“ kvota

**Požymiai:**
- Diegimas nepavyksta dėl kvotos klaidų
- Programos žurnaluose pateikiamos 429 klaidos

**Sprendimai:**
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

Pirmiau nurodytas talpos kintamasis taikomas tik tinkintam šablonui, kuriame numatyta jį naudoti. RAG pavyzdyje naudokite `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`. Nekeiskite `AZURE_LOCATION` norėdami perkelti esamus išteklius vietoje; naujam regionui sukurkite atskirą aplinką ir suplanuokite perkėlimą / valymą.

### 2 problema: autentifikavimo klaidos

**Požymiai:**
- 401/403 klaidos kviečiant DI paslaugas
- Pranešimai „Prieiga uždrausta“

**Sprendimai:**
```bash
# Verify role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Check managed identity configuration
az containerapp identity show --name YOUR_APP --resource-group YOUR_RG

# Validate Key Vault access
az keyvault secret show --vault-name YOUR_KV --name openai-api-key --query id -o tsv
```

### 3 problema: modelių diegimo problemos

**Požymiai:**
- Diegime modeliai nepasiekiami
- Nepavyksta naudoti konkrečių modelių versijų

**Sprendimai:**
```bash
# List available models by region
az cognitiveservices model list --location eastus

# Update model version in bicep template
# Check model capacity requirements
```

## Šablonų pavyzdžiai

Tai alternatyvos, o ne nuosekliai vykdomos komandos. Kiekvieną pradėkite atskirame tuščiame kataloge. Aiškiai nurodžius paskirties vietą `.`, inicijavimas vyksta dabartiniame kataloge; kitu atveju dabartinė AZD versija gali sukurti šablono pavadinimu pavadintą poaplankį, nepakeisdama dabartinio apvalkalo darbinio katalogo.

### RAG pokalbių programa („Python“)

**Saugykla**: [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo)

**Paslaugos**: Azure OpenAI + Azure AI Search + Azure Container Apps + Azure Blob Storage

**Aprašas**: RAG pokalbių informacinė programa, skirta klausimams apie jūsų dokumentus, naudojanti „Azure AI Search“ paiešką. Prieš naudodami peržiūrėkite, kokius modelius palaiko dabartinis pavyzdys, pasirinktines funkcijas, išlaidų rekomendacijas ir paruošimo gamybinei aplinkai gaires; pavyzdžio diegimas savaime nereiškia, kad programa paruošta naudoti gamybinėje aplinkoje.

**Greita pradžia**:
```bash
azd init --template azure-search-openai-demo .
azd up
```

### RAG pokalbių programa (.NET)

**Saugykla**: [azure-search-openai-demo-csharp](https://github.com/Azure-Samples/azure-search-openai-demo-csharp)

**Paslaugos**: Azure OpenAI + Azure AI Search + Azure Container Apps + Semantic Kernel

**Aprašas**: .NET/C# atitikmuo „Python“ RAG pokalbių pavyzdžiui. Sukurta naudojant ASP.NET Core Minimal API ir „Blazor WebAssembly“ sąsają. Apima balso pokalbius, GPT-4o-mini vaizdų palaikymą ir papildomą .NET MAUI Blazor Hybrid darbalaukio / mobiliąją kliento programą.

**Greita pradžia**:
```bash
azd init --template azure-search-openai-demo-csharp .
azd up
```

### RAG pokalbių programa („Java“)

**Saugykla**: [azure-search-openai-demo-java](https://github.com/Azure-Samples/azure-search-openai-demo-java)

**Paslaugos**: Azure OpenAI + Azure AI Search + Azure Container Apps / AKS + Langchain4J + Azure Cosmos DB

**Aprašas**: „Java“ versija RAG pokalbių pavyzdžio, kuriame DI orkestravimui naudojama „Langchain4J“. Palaikoma mikropaslaugų, įvykiais grindžiama architektūra, kelios paieškos strategijos (teksto, vektorinė, mišri), dokumentų įkėlimas naudojant „Azure Document Intelligence“ ir diegimas „Azure Container Apps“ arba „Azure Kubernetes Service“.

**Greita pradžia**:
```bash
azd init --template azure-search-openai-demo-java .
azd up
```

### Įmonių mažmeninės prekybos kopilotas su „Microsoft Foundry“

**Saugykla**: [contoso-chat](https://github.com/Azure-Samples/contoso-chat)

**Paslaugos**: Azure OpenAI + Microsoft Foundry + Prompty + Azure AI Search + Azure Container Apps + Azure Cosmos DB

**Aprašas**: Visapusis mažmeninės prekybos RAG kopilotas, kuriame naudojami „Microsoft Foundry“ ir „Prompty“. „Contoso Outdoor“ mažmenininko pokalbių robotas atsakymus grindžia produktų katalogo ir klientų užsakymų duomenimis. Demonstruojama visa „GenAIOps“ darbo eiga — prototipų kūrimas naudojant „Prompty“, vertinimas pasitelkiant DI pagalbininkus vertintojus ir diegimas į „Container Apps“ per AZD.

**Greita pradžia**:
```bash
azd init --template contoso-chat .
azd up
```

### Kūrybinio rašymo kelių agentų programa

**Saugykla**: [contoso-creative-writer](https://github.com/Azure-Samples/contoso-creative-writer)

**Paslaugos**: Azure OpenAI + Azure AI Agent Service + Bing Grounding + Azure AI Search + Azure Container Apps

**Aprašas**: Kelių agentų pavyzdys, demonstruojantis DI agentų orkestravimą naudojant „Prompty“. Tyrimų agentas („Bing Grounding“ paslaugoje „Azure AI Agent Service“), produktų agentas („Azure AI Search“), rašymo agentas ir redagavimo agentas bendradarbiauja kurdami gerai ištirtus straipsnius. Apima CI/CD su vertinimu „GitHub Actions“.

**Greita pradžia**:
```bash
azd init --template contoso-creative-writer .
azd up
```

### Serverless RAG pokalbiai („JavaScript“ / „TypeScript“)

**Saugykla**: [serverless-chat-langchainjs](https://github.com/Azure-Samples/serverless-chat-langchainjs)

**Paslaugos**: Azure OpenAI + Azure Functions + Azure Static Web Apps + Azure Cosmos DB for NoSQL + LangChain.js

**Aprašas**: Visiškai serverless RAG pokalbių robotas, naudojantis „LangChain.js“, „Azure Functions“ API ir „Azure Static Web Apps“ prieglobai. „Azure Cosmos DB“ naudojama kaip vektorių saugykla ir pokalbių istorijos duomenų bazė. Palaikomas vietinis kūrimas naudojant „Ollama“, kad bandymai nieko nekainuotų.

**Greita pradžia**:
```bash
azd init --template serverless-chat-langchainjs .
azd up
```

### „Chat with Your Data“ sprendimo spartintuvas

**Saugykla**: [chat-with-your-data-solution-accelerator](https://github.com/Azure-Samples/chat-with-your-data-solution-accelerator)

**Paslaugos**: Microsoft Foundry + Azure Container Apps (žiniatinklio programa / API / įtraukimas) + Azure AI Search su Cosmos DB arba PostgreSQL su pgvector

**Aprašas**: Dokumentais pagrįstas pokalbių spartintuvas su nuorodomis į šaltinius. Dabartiniame pavyzdyje „React“ sąsaja, „FastAPI“ posistemė ir „Functions“ įtraukimo darbuotojas veikia „Container Apps“; galimi orkestratoriai – „Agent Framework“ ir „LangGraph“. Duomenų bazė / paieškos būdas pasirenkami diegiant. Tai pradinis sprendimas, o ne paruošta naudoti gamybinė sistema; nemanykite, kad senesni „App Service“, „Semantic Kernel“ ar „Prompt Flow“ variantai apibūdina dabartinį numatytąjį variantą.

**Greita pradžia**:
```bash
azd init --template chat-with-your-data-solution-accelerator .
azd up
```

### DI kelionių agentai — kelių agentų MCP orkestravimas

**Saugykla**: [azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents)

**Paslaugos**: Azure OpenAI + Microsoft Foundry + Azure Container Apps + MCP Servers (.NET, Python, Java, TypeScript)

**Aprašas**: Kelių agentų DI orkestravimo informacinė programa, naudojanti tris sistemas („LangChain.js“, „LlamaIndex.TS“ ir „Microsoft Agent Framework“). Joje yra keturiomis kalbomis sukurti MCP („Model Context Protocol“) serveriai, įdiegti kaip serverless „Azure Container Apps“ su „OpenTelemetry“ stebėjimu.

**Greita pradžia**:
```bash
azd init --template azure-ai-travel-agents .
azd up
```

> **Peržiūrėkite daugiau šablonų**: apsilankykite [„Awesome AZD AI Template Gallery“](https://azure.github.io/awesome-azd/?tags=ai), kur rasite šiuo metu prieinamus įvairių kalbų ir scenarijų šablonus. Kiekvienas susietas pavyzdys yra išorinėje saugykloje, o ne vietinis šio kurso pavyzdys; prieš diegdami patikrinkite dabartines jo prielaidas ir naudojimo gamybinėje aplinkoje gaires.

## Tolesni veiksmai

1. **Išbandykite pavyzdžius**: pradėkite nuo iš anksto sukurto šablono, atitinkančio jūsų naudojimo atvejį
2. **Pritaikykite savo poreikiams**: pakeiskite infrastruktūrą ir programos kodą
3. **Pridėkite stebėjimą**: įdiekite visapusišką observabilumą
4. **Optimizuokite išlaidas**: patikslinkite konfigūraciją pagal savo biudžetą
5. **Apsaugokite diegimą**: įdiekite įmonėms skirtus saugos šablonus
6. **Išplėskite iki gamybinės aplinkos**: pridėkite kelių regionų ir didelio pasiekiamumo funkcijas

## 🎯 Praktinės užduotys

### 1 užduotis: įdiekite „Microsoft Foundry Models“ pokalbių programą (30 minučių)
**Tikslas**: įdiegti ir išbandyti informacinę DI pokalbių programą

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

**Sėkmės kriterijai:**
- [ ] Diegimas užbaigiamas be kvotos klaidų
- [ ] Naršyklėje galima pasiekti pokalbių sąsają
- [ ] Galima užduoti klausimus ir gauti DI sugeneruotus atsakymus
- [ ] „Application Insights“ rodo telemetrijos duomenis
- [ ] Ištekliai sėkmingai išvalyti

**Išlaidos:** prieš diegdami peržiūrėkite dabartinį pavyzdžio išlaidų vadovą ir pasirinktus SKU. Kol ištekliai neištrinami, už juos toliau skaičiuojamas mokestis; fiksuota 30 minučių sąmata netaikoma visoms konfigūracijoms.

### 2 užduotis: sukonfigūruokite kelių modelių diegimą (45 minutės)
**Tikslas**: įdiegti kelis DI modelius su skirtingomis konfigūracijomis

**Pradinė sąlyga:** esama „Azure OpenAI“ paskyra ir AZD išteklių grupės modulis, galintis iškviesti šį failą. Redaktoriumi sukurkite `infra/ai-models.bicep` ir įrašykite toliau pateiktą turinį. Jis neįdiegiamas automatiškai vien todėl, kad yra aplanke `infra/`.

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

Paskyrą valdančiame išteklių grupės aprėpties modulyje pridėkite modulio iškvietimą (pritaikykite simbolio pavadinimą savo paskyrai):

```bicep
module additionalModels 'ai-models.bicep' = {
  name: 'additional-models'
  params: {
    openAiAccountName: openAIAccount.name
  }
}
```

Nedeklaruokite tų pačių diegimų abiejuose moduliuose. Jei AZD įvesties taškas apima prenumeratos aprėptį, iškvieskite šį modulį iš jo antrinio išteklių grupės aprėpties modulio ir atitinkamai pakoreguokite santykinį kelią. Sukurkite tą pirminį modulį naudodami `az bicep build --file <path-to-containing-module>`, tada:

```bash
azd provision
az cognitiveservices account deployment list \
  --name YOUR_OPENAI_ACCOUNT --resource-group YOUR_RG \
  --query "[].{deployment:name,model:properties.model.name,version:properties.model.version,capacity:sku.capacity}" -o table
```

**Sėkmės kriterijai:**
- [ ] Keli modeliai sėkmingai įdiegti
- [ ] Pritaikyti skirtingi talpos nustatymai
- [ ] Modeliai pasiekiami per API
- [ ] Iš programos galima iškviesti abu modelius

### 3 užduotis: įdiekite išlaidų stebėjimą (20 minučių)
**Tikslas**: nustatyti biudžeto įspėjimus ir išlaidų sekimą

**Pradinė sąlyga:** pirmiau pateiktas biudžeto šablonas ir infrastruktūros modulis, apimantis išteklių grupę. Redaktoriumi pridėkite šį išteklių; perduokite `budgetStartDate` iš savo parametrų susiejimo (nedeklaruokite parametro pakartotinai, jei jis jau deklaruotas). Pakeiskite gavėją ir patvirtinkite, kad turite teisę rašyti biudžetą.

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

Tikėtinas rezultatas: atsakyme yra `amount: 200`, abi ribinės vertės ir jūsų nurodytas gavėjas. Faktinius mokesčius peržiūrėkite portalo „Cost Management“; išlaidų duomenys pateikiami pavėluotai, todėl per trumpą užduotį įspėjimas nebūtinai bus išsiųstas.

**Sėkmės kriterijai:**
- [ ] „Azure“ sukurtas biudžeto įspėjimas
- [ ] Sukonfigūruoti el. pašto pranešimai
- [ ] „Azure“ portale galima peržiūrėti išlaidų duomenis
- [ ] Tinkamai nustatytos biudžeto ribos

## 💡 Dažnai užduodami klausimai

<details>
<summary><strong>Kaip sumažinti „Microsoft Foundry Models“ išlaidas kūrimo metu?</strong></summary>

1. **Patikrinkite kainodarą**: „Azure OpenAI“ modeliams netaikoma universali nemokama 50 000 žetonų mėnesinė kvota
2. **Tinkamai parinkite talpą**: šiems standartiniams tekstiniams modeliams talpa `10` paprastai reiškia 10 000 TPM, o ne 10 TPM. Sumažinus šį spartos limitą, vieno žetono kaina nesumažėja
3. **Naudokite azd down**: ištrinkite laikinus išteklius, kai aktyviai nekuriate (tai nėra išteklių atlaisvinimas)
4. **Spartinkite atsakymus**: pakartotinėms užklausoms įdiekite „Redis“ spartinančiąją atmintinę
5. **Naudokite užklausų inžineriją**: sumažinkite žetonų naudojimą kurdami efektyvias užklausas

```bash
# Development configuration
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
azd provision
# Caching requires application code and infrastructure; no universal AZD toggle.
```
</details>

<details>
<summary><strong>Kuo skiriasi „Microsoft Foundry Models“ ir „OpenAI API“?</strong></summary>

**„Microsoft Foundry Models“**:
- Įmonėms skirta sauga ir atitiktis reikalavimams
- Integravimas į privatų tinklą
- SLA garantijos
- Autentifikavimas naudojant valdomąją tapatybę
- Galimos didesnės kvotos

**„OpenAI API“**: atskiro teikėjo / API pasiūlymas su savo modelių prieinamumu, kainodara, autentifikavimu ir įmonių ryšio galimybėmis. Palyginkite dabartinius pasiūlymus, o ne manykite, kad jis pasiekiamas tik per viešąjį internetą arba kad jame modeliai visada pateikiami pirmiausia.

Rinkitės pagal savo organizacijos poreikius; šiame kurse pateikti „Azure“ valdomosios tapatybės ir privataus saito pavyzdžiai taikomi „Azure“ priglobtoms paslaugoms, bet ne kiekvienam „Foundry“ katalogo modeliui / teikėjui.
</details>

<details>
<summary><strong>Kaip spręsti „Microsoft Foundry Models“ kvotos viršijimo klaidas?</strong></summary>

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
<summary><strong>Ar galiu naudoti savo duomenis su „Microsoft Foundry Models“?</strong></summary>

Taip! RAG (paieška papildyto generavimo) naudokite **Azure AI Search**:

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

Žr. šabloną [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo).
</details>

<details>
<summary><strong>Kaip apsaugoti DI modelių galinius punktus?</strong></summary>

**Geriausios praktikos**:
1. Naudokite valdomą tapatybę (be API raktų)
2. Įjunkite privačius galinius punktus
3. Konfigūruokite tinklo saugos grupes
4. Įdiekite užklausų dažnio ribojimą
5. Naudokite „Azure Key Vault“ slaptoms reikšmėms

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

## Bendruomenė ir palaikymas

- **„Microsoft Foundry“ „Discord“**: [#Azure kanalas](https://discord.gg/microsoft-azure)
- **AZD „GitHub“**: [Problemos ir diskusijos](https://github.com/Azure/azure-dev)
- **„Microsoft Learn“**: [Oficiali dokumentacija](https://learn.microsoft.com/azure/ai-studio/)
- **Agento įgūdžiai**: [„Microsoft Foundry“ įgūdis svetainėje skills.sh](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry) - Įdiekite „Azure“ ir „Foundry“ agento įgūdžius savo redaktoriuje naudodami `npx skills add microsoft/github-copilot-for-azure`

---

**Skyriaus naršymas:**
- **📚 Kurso pradžia**: [AZD pradedantiesiems](../../README.md)
- **📖 Dabartinis skyrius**: 2 skyrius – DI pirmiausia grindžiamas kūrimas
- **⬅️ Ankstesnis skyrius**: [1 skyrius: Jūsų pirmasis projektas](../chapter-01-foundation/first-project.md)
- **➡️ Kitas**: [DI agentai](agents.md)
- **🚀 Kitas skyrius**: [3 skyrius: Konfigūracija](../chapter-03-configuration/configuration.md)

**Reikia pagalbos?** Prisijunkite prie mūsų bendruomenės diskusijų arba pateikite problemą saugykloje. „Azure AI“ ir AZD bendruomenė pasirengusi padėti jums pasiekti sėkmę!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->