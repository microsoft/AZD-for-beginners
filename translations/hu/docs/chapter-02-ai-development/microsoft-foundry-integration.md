# A Microsoft Foundry integrációja az AZD-vel

**Fejezetnavigáció:**
- **📚 A tanfolyam kezdőlapja**: [AZD kezdőknek](../../README.md)
- **📖 Aktuális fejezet**: 2. fejezet – AI-központú fejlesztés
- **⬅️ Előző fejezet**: [1. fejezet: Az első projekted](../chapter-01-foundation/first-project.md)
- **➡️ Következő**: [AI-ügynökök](agents.md)
- **🚀 Következő fejezet**: [3. fejezet: Konfiguráció](../chapter-03-configuration/configuration.md)

## Áttekintés

Ez az útmutató bemutatja, hogyan integrálhatók a Microsoft Foundry szolgáltatásai az Azure Developer CLI-vel (AZD) az AI-alkalmazások egyszerűsített üzembe helyezéséhez. A Microsoft Foundry átfogó platformot biztosít az AI-alkalmazások létrehozásához, üzembe helyezéséhez és kezeléséhez, míg az AZD leegyszerűsíti az infrastruktúra és az üzembe helyezés folyamatát.

## Mi az a Microsoft Foundry?

A Microsoft Foundry a Microsoft egységes AI-fejlesztési platformja, amely a következőket foglalja magában:

- **Modellkatalógus**: Hozzáférés a legkorszerűbb AI-modellekhez
- **Prompt Flow**: Vizuális tervező AI-munkafolyamatokhoz
- **Microsoft Foundry Portal**: Integrált fejlesztőkörnyezet AI-alkalmazásokhoz
- **Üzembehelyezési lehetőségek**: Többféle üzemeltetési és skálázási lehetőség
- **Biztonság és védelem**: Beépített felelős AI-funkciók

## AZD + Microsoft Foundry: együtt még jobb

| Funkció | Microsoft Foundry | Az AZD-integráció előnye |
|---------|-----------------|------------------------|
| **Modell üzembe helyezése** | Manuális üzembe helyezés a portálon | Automatizált, megismételhető üzembe helyezések |
| **Infrastruktúra** | Projekt- és erőforrás-konfiguráció | Kiindulás innen: `azure.yaml`; szükség esetén Bicep- vagy Terraform-fájlokra válthat |
| **Környezetkezelés** | Egyetlen környezetre összpontosít | Többkörnyezetes (fejlesztői/tesztelési/éles) |
| **CI/CD-integráció** | Üzembehelyezési és értékelési szolgáltatások | A konfiguráció újrafelhasználása a GitHub Actionsben vagy az Azure DevOpsban |
| **Költségkezelés** | Alapszintű monitorozás | Környezetenkénti költségoptimalizálás |

## Előfeltételek

- Megfelelő jogosultságokkal rendelkező Azure-előfizetés
- Az Azure Developer CLI 1.37.0-s vagy újabb verziója a Foundry GA-munkafolyamatához
- Hozzáférés a Microsoft Foundry Models szolgáltatásokhoz
- Alapszintű jártasság a Microsoft Foundry használatában

> **Foundry GA-frissítés (2026-11-09):** A `microsoft.foundry` bővítménycsomag elérte az 1.0-s verziót, és általánosan elérhetővé vált ekkor: [2026. november 5.](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Az alábbi útmutató ezt a bejelentést és a hivatkozott Microsoft Learn rövid útmutatót követi. Ez dokumentáció-ellenőrzés, nem éles üzembehelyezési teszt. Az opcionális előzetes verziójú funkciók és a külön kiadott bővítmények megőrzik saját kiadási állapotukat.

**Tanulási eredmények:** Telepítsd a GA-csomagot, tekintsd át egy ügynök `azure.yaml`-ját, hasonlítsd össze a helyi és az üzembe helyezett válaszokat, és magyarázd el az értékelés, a CI/CD és a takarítás határait. Az ügynök üzembe helyezésének lépésenkénti bemutatásáért lásd a [üzemeltetett ügynökről szóló útmutatót](#hosted-agent-walkthrough-ga). Az alábbi erőforrás-részletek más integrációs mintákat mutatnak be.

## Alapvető integrációs minták

**A példák hatóköre:** Az alábbi Bicep-kód szemléltető erőforrás-részleteket tartalmaz, nem teljes, üzembe helyezhető sablont. A befoglaló sablonnak definiálnia kell a neveket, a `location`hivatkozott erőforrásokat, identitásokat, kimeneteket és az alkalmazás üzemeltetését. Kiindulásként használj egy hivatkozott mintát, amely futtatható. A Bash-példákhoz az Azure CLI-hitelesítés külön szükséges az `azd auth login`.

### 1. minta: Microsoft Foundry Models-integráció

**Felhasználási eset**: Csevegőalkalmazások üzembe helyezése Microsoft Foundry-beli Azure OpenAI-modellekkel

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

**Infrastruktúra (main.bicep):**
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

A hívónak csatolt felügyelt identitásra és `Cognitive Services OpenAI User` fiókszintű jogosultságra van szüksége; a kulcsok letiltása nem biztosít hozzáférést. Üzembe helyezés előtt ellenőrizd a régió/modell/és SKU-elérhetőségét, valamint a kvótát.

### 2. minta: AI Search + RAG-integráció

**Felhasználási eset**: Visszakereséssel bővített generálási ((RAG)) alkalmazások üzembe helyezése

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

Nincs ehhez az integrációhoz tartozó `Microsoft.Search/searchServices/dataConnections` ARM-erőforrás. A Search-adatsík támogatott API-jaival konfigurálj Search-indexet, adatforrást, indexelőt/és készletet vagy vektorizálót. Ha a Search beágyazási modellt hív meg, engedélyezd a felügyelt identitását, rendeld hozzá a megfelelő modell-szerepkört, és konfiguráld a beágyazási készletet/vagy vektorizálót. Lásd: [integrált vektorizálás](https://learn.microsoft.com/azure/search/vector-search-integrated-vectorization).

### 3. minta: Document Intelligence-integráció

**Felhasználási eset**: Dokumentumfeldolgozási és -elemzési munkafolyamatok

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

## 🔧 Konfigurációs minták

### Környezeti változók beállítása

A dokumentált AZD-beállításokon, például a(z) `AZURE_LOCATION`beállításon kívül ezek **egyéni sablonbemeneti nevek**. Csak akkor van hatásuk, ha a sablon/alkalmazásparamétereken és üzemeltetőkörnyezeti leképezéseken keresztül használja fel őket. A(z) `azure-search-openai-demo`esetében használd a tényleges neveket, például a(z) `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` és a(z) `AZURE_SEARCH_SERVICE_SKU` neveket. A modellkapacitás nem a fiók SKU-ja.

**Éles környezet konfigurációja:**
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

**Fejlesztői környezet konfigurációja:**
```bash
# Cost-optimized settings for development
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set AZURE_DOCUMENT_INTELLIGENCE_SKU "F0"  # Free tier
```

### Biztonságos konfiguráció Key Vaulttal

Részesítsd előnyben az Entra ID-t, és tiltsd le a helyi kulcsalapú hitelesítést. Az alábbi megoldás csak egy **elavult kulcsalapú hitelesítési alternatíva** olyan alkalmazásokhoz, amelyeknek kulcsokra van szükségük: ehhez engedélyezni kell a kulcsalapú hitelesítést a fiókon, csatolni kell az alkalmazás identitását az üzemeltetőhöz, és működnie kell a Key Vault-hozzáférésnek/és a hálózatkezelésnek. Ne kombináld a kulcsok lekérését a(z) `disableLocalAuth: true` beállítással, arra számítva, hogy a kulcsalapú hívások működni fognak.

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

## Üzembehelyezési munkafolyamatok

### AZD-bővítmények a Foundryhoz

A GA-munkafolyamathoz telepítsd a `microsoft.foundry` csomagot a központi bővítmények egyenkénti összeválogatása helyett:

```bash
# Check the core CLI, then sign in and install the GA bundle
azd version
azd auth login
azd ext install microsoft.foundry

# Verify installation and update the bundle when needed
azd ext list --installed
azd ext upgrade microsoft.foundry
```

A csomag telepíti az agents, connections, inspector, projects, routines, skills és toolboxes bővítményeket. Nem ad hozzá `microsoft.foundry` parancscsoportot. Az értékeléseket, adatkészleteket, finomhangolást és egyéni modelleket szükség esetén külön kell telepíteni. Lásd a(z) [bővítménycsomagolási hivatkozást](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions).

### Üzemeltetett ügynök bemutatója (GA)

Egy **üzemeltetett ügynök** az ügynökkódot a Foundry által kezelt számítási erőforráson futtatja. Ez a gyakorlat az upstream, alapszintű Python Agent Framework Responses API-mintát használja, nem a más leckékben szereplő klasszikus Agent Service SDK-részleteket.

#### 1. Előkészítés és inicializálás

Használj egy üres könyvtárat a kurzus munkapéldányán kívül. Telepítsd a Python 3.13-as vagy újabb verzióját, valamint egy aktuális [uv-kiadást](https://docs.astral.sh/uv/getting-started/installation/). Az önálló uv-telepítések használhatják a(z) `uv self update`parancsot. Ellenőrizd [az üzemeltetett ügynökök használatához szükséges jogosultságokat](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions), a modell elérhetőségét és a kvótát az előfizetésedben és a régiódban az erőforrások létrehozása előtt. Az Azure-erőforrások és a helyi modellhívások költségekkel járnak.

Végezd el a fenti `azd auth login` és csomagtelepítést. A helyi mintakód a következőt használja: `DefaultAzureCredential`; Azure CLI-hitelesítő adatok használatakor jelentkezz be a(z) `az login` használatával, ugyanazzal a fiókkal és bérlővel, mint az AZD-ben. Az AZD-be történő bejelentkezés önmagában nem jelent bejelentkezést az Azure CLI-be.

Futtasd ezt az egysoros parancsot Bashben vagy PowerShellben:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

Válassz egy új vagy meglévő Foundry-projektet, valamint a kívánt előfizetést és régiót. Egy modellüzembehelyezés újrafelhasználásához add hozzá a(z) `--model-deployment <existing-deployment-name>` részt az inicializáló parancshoz **a futtatása előtt**, és válaszd ki a meglévő projektet. A további parancsokat abból a könyvtárból futtasd, amely a létrehozott `azure.yaml` fájlt tartalmazza.

#### 2. Az üzembehelyezési definíció áttekintése

Nyisd meg a(z) `azure.yaml` fájlt, és keresd meg ezeket a beállításokat az [upstream mintában](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml):

| Beállítás | Ellenőrizendő |
|---------|---------------|
| `host: azure.ai.project` és `deployments` | A kívánt Foundry-projekt és modell neve, verziója, üzembehelyezési SKU-ja és kapacitása |
| `host: azure.ai.agent` és `project` | Üzemeltetett ügynök, valamint a forráskódját tartalmazó könyvtár |
| `codeConfiguration` | Python-futtatókörnyezet és belépési pont; az áttekintett minta a következőt használja: `python_3_13` és `main.py` |
| `uses` | Függőség a Foundry projekt szolgáltatásától |
| `container.resources` | CPU- és memória-hozzárendelés, annak ellenére, hogy a kód távolról épül fel |
| `env` | Modellüzembehelyezési leképezés és a(z) `PYTHONNOUSERSITE: "1"` beállítás a felhasználói webhelycsomagok betöltésének letiltásához |
| `infra.provider` | `microsoft.foundry`, amely létrehozza a szükséges infrastruktúrát |

Véglegesítsd együtt az áttekintett `azure.yaml` fájlt és az ügynökkódot. A kezdéshez nem szükséges kézzel írt infrastruktúra; ha szerkeszthető kiépítési fájlokra van szükséged, kövesd az [infrastruktúra kinyerésére vonatkozó útmutatót](https://learn.microsoft.com/azure/foundry/agents/concepts/cli-infrastructure) Bicep- vagy Terraform-fájlokhoz, és folytasd a(z) `azd provision`használatával. Ne véglegesíts hitelesítő adatokat vagy `.azure/` környezeti állapotot.

#### 3. Erőforrások kiépítése és helyi tesztelés

```bash
azd provision
azd ai agent run
```

Az erőforrások kiépítése létrehozhat hiányzó modellüzembehelyezéseket **akkor is, ha egy meglévő projektet használsz újra**. Tekintsd át a modellparancsokat, és válassz egy elérhető online üzembehelyezési típust, például a Global Standardet vagy a Data Zone Standardet; a kvóta és a regionális támogatás változó.

A helyi futtatás előkészíti a függőségeket, majd megnyitja az **Agent Inspectort**, , ahol megtekintheted a kéréseket, válaszokat és az eszközök/modelltevékenységét. Hagyd futni, és nyiss egy második terminált ugyanabban a projektkönyvtárban:

```bash
azd ai agent invoke --local "Explain one benefit of keeping agent deployment settings with application code."
```

**Ellenőrzési pont:** Ellenőrizd, hogy releváns választ kapsz-e, és meg tudod-e tekinteni a kapcsolódó helyi tevékenységet. A helyi futtatás továbbra is az Azure-modellüzembehelyezést hívja meg; ez nem offline vagy ingyenes teszt. Használj szintetikus utasításokat, és kerüld a titkok vagy érzékeny adatok megjelenítését az Inspector kimenetében.

#### 4. Üzembe helyezés és összehasonlítás

Ha befejezted, állítsd le a helyi futtatást a Ctrl+C billentyűkombinációval. Távoli meghívás előtt konfiguráld vagy ellenőrizd a projekt [Application Insights-kapcsolatát és a nyomkövetések olvasásához szükséges hozzáférést](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources#connect-application-insights-for-agent-tracing).

```bash
azd deploy
azd ai agent invoke "Explain one benefit of keeping agent deployment settings with application code."
```

Kódtelepítési módban az AZD feltölti a forráskódot egy távoli Foundry-buildhez; ehhez az útvonalhoz nem szükséges helyi tárolóképet készíteni. Az üzembehelyezési kimenet játszótérre és végpontra mutató hivatkozásokat biztosít. Ellenőrizd az üzembe helyezett ügynök válaszát és a felhőbeli nyomkövetését; a helyi Inspector-események önmagukban nem bizonyítják, hogy a felhőbeli nyomkövetés működik.

A későbbi módosításokhoz tekintsd át a támogatott, üzemeltetett ügynökkonfigurációt a(z) `azd deploy --preview`segítségével. A naplók streameléséhez használd a(z) `azd ai agent monitor --follow`eszközt, a beállítási és hozzáférési problémák diagnosztizálásához pedig a(z) `azd ai agent doctor`eszközt. Az üzembehelyezési előnézet nem helyettesíti a teljes körű infrastruktúra- és biztonsági felülvizsgálatot.

#### 5. Megismételhető minőségellenőrzés hozzáadása

Telepítsd a külön kiadott értékelési bővítményt, majd hozz létre piszkozat teszteszközöket:

```bash
azd ext install azure.ai.evaluations
azd ai eval generate
```

Írd le az ügynök kívánt viselkedését, és válaszd ki a(z) **Adatkészlet és értékelő**, lehetőséget, majd **kapcsold be a(z)**. lehetőséget. Tekintsd át és szerkeszd a létrehozott eseteket és az értékelési rubrikát, beleértve egy nem támogatott kérdésre vonatkozó esetet, mielőtt konfigurálod az értékelést:

```bash
azd ai eval init --name quality
```

Válaszd ki az áttekintett adatkészletet és rubrikát, és erősítsd meg a bíráló modell üzembe helyezését. Vizsgáld meg a(z) `evals/azure.eval.yaml` fájlt és az értékelési szolgáltatásra vonatkozó hivatkozását a(z) `azure.yaml`fájlban, majd regisztráld az eszközöket, és futtasd a következőt:

```bash
azd up
azd ai eval run start --eval quality
```

Vizsgáld meg a pontszámokat, valamint a sikertelen vagy hibás eseteket; a befejezett értékelés nem jelent automatikusan megfelelő minőséget. A generálás és a pontozás szintén modellköltségekkel jár. Véglegesítsd a nem titkos konfigurációt, az adatkészleteket és az értékelési rubrikákat, hogy a csapattagok összehasonlíthassák a változásokat. `azd ai agent optimize` újra felhasználhat egy kompatibilis értékelést alapként, de a jelölteket tekintsd át, mielőtt kifejezetten üzembe helyeznél egyet. Lásd a(z) [minőségi kapukról és migrációról szóló útmutatót](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) régebbi projektekhez és CI-hez.

#### 6. A munkafolyamat újrafelhasználása CI/CD-ben

Sikeres `azd up`futtatás után futtasd a(z) `azd pipeline config` parancsot, és tekintsd át a létrehozott GitHub Actions- vagy Azure DevOps-munkafolyamatot. Telepítsd a(z) `microsoft.foundry` bővítményt a futtatóra, továbbá a(z) `azure.ai.evaluations` bővítményt is, ha értékeléseket futtatsz. Őrizd meg a generált checkout-, bejelentkezési és környezeti beállításokat; önmagában a telepítés nem hitelesíti a folyamatot.

Minden szakaszhoz használj külön AZD-környezetet, add meg a folyamat identitásának a szükséges erőforrás- és Foundry-jogosultságokat, a hitelesítő adatokat pedig tárold a folyamat titkai között, vagy használj összevont identitást. Véglegesítsd az értékelési eszközöket, és ellenőrizd, hogy az identitás hozzáfér-e a hivatkozott adatkészletekhez/és értékelőkhöz. Lásd a(z) [kurzus folyamatára vonatkozó példát](../chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration) és a(z) [Foundry CI/CD-útmutatót](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli).

#### 7. Körültekintő takarítás

Egy **az ebben a környezetben létrehozott új projekt**, esetében tekintsd át a(z) `azd down` által felsorolt erőforrásokat a megerősítés előtt: törli az erőforráscsoportot és annak teljes tartalmát.

Egy **újrafelhasznált projekt**, `azd down` esetén az AZD a helyén hagyja a projektet, az üzemeltetett ügynököt és a többi erőforrást. Csak a tulajdonodban lévő, nem kívánt erőforrásokat távolítsd el a(z) [rövid útmutató takarítási útmutatóját](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources)követve; egyetlen gyakorlat takarítása érdekében ne törölj megosztott erőforráscsoportot.

**A feladat elvégzésének ellenőrzése:** Magyarázd el, mely beállítások szabályozzák a helyi és a felhőbeli működést, mutasd be a helyi és az üzembe helyezett válaszokat, tekints át egy értékelési eredményt, és azonosítsd, mely erőforrások maradnak meg a takarítás után.

### Választható: váz létrehozása a Microsoft Foundry Skillel

Telepítsd a(z) [Microsoft Foundry Skillt](https://learn.microsoft.com/azure/foundry/how-to/develop/use-microsoft-foundry-skill) a kódolóügynök-gazdagéphez, majd nyiss meg egy külön, üres mappát. Kérd meg, hogy hozza létre az alapszintű Python Agent Framework Responses API-mintát kódtelepítési módban, magyarázza el a létrehozott `azure.yaml`részt, és javasolja az előfizetést, a régiót, a projektet és a modell üzembe helyezését. Kérj jóváhagyást **az Azure-erőforrások létrehozása előtt**, , kérj helyi tesztet, és állítsd le a folyamatot az üzembe helyezés előtt. Tekintsd át a kimenetét, és csak akkor folytasd a fenti üzembehelyezési lépésekkel, ha készen állsz.

Meglévő projektek esetén, `--template`/`-t` lecseréli az elavult `--manifest`/`-m` írásmódot; a jelző módosítása nem migrálja a régi manifesteket vagy a beágyazott ügynökkonfigurációt. Lásd az [AI CLI-referenciát](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init).

### Üzembe helyezés egyetlen paranccsal

```bash
# Deploy everything with one command
azd up

# Or deploy incrementally
azd provision  # Infrastructure only
azd deploy     # Application only

# For long-running AI app deployments in azd 1.23.11+
azd deploy --timeout 1800
```

### Környezetspecifikus üzembe helyezések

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

## Monitorozás és megfigyelhetőség

### Application Insights-integráció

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

Ez egy Insights-erőforrást hoz létre, nem telemetriainstrumentálást. Miután az alkalmazás kimenő modellhívásokhoz tartozó spaneket bocsát ki, futtassa ezt a szemléltető lekérdezést az Application Insights Logs szolgáltatásban (a szűrőt igazítsa a tényleges spannevekhez):

```kusto
dependencies
| where target contains "openai"
| summarize RequestCount = count(), AvgDuration = avg(duration),
    SuccessRate = countif(success == true) * 100.0 / count()
  by bin(timestamp, 5m)
```

### Költségmonitorozás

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

Valós címzettet használjon, és ellenőrizze a számlázási hatókörre vonatkozó engedélyeket. A költségkeret riasztásokat küld; nem korlátozza a költést.

## 🔐 Biztonsági ajánlott eljárások

### Felügyelt identitás konfigurálása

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

### Hálózati biztonság

Ehhez a végponttöredékhez privát DNS-zónára is szükség van/csoportra, VNet-hivatkozásokra, az alkalmazás VNet-kapcsolatára és kifejezett nyilvános hozzáférési szabályzatra. Egy privát végpont létrehozása önmagában nem tiltja le a nyilvános hozzáférést.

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

## Teljesítményoptimalizálás

### Gyorsítótárazási stratégiák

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

Azure Cache for Redis Basic/Standard/A Premium kivezetés alatt áll [kivezetési ütemterven van](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq); új üzembe helyezésekhez használja az Azure Managed Redis szolgáltatást, és kövesse annak aktuális sablonjában szereplő/hitelesítési útmutatást. A gyorsítótárazott AI-válaszokat jogosultság, modell/utasítások és adatverzió szerint különítse el, és állítson be lejáratot; soha ne osszon meg privát válaszokat kizárólag a lekérdezés szövege alapján.

### Automatikus skálázás konfigurálása

**Részleges erőforrás:** egyesítse ezeket a skálázási/bejövő forgalmi beállításokat egy teljes Container App-alkalmazásba, amely felügyelt környezettel, konténerképpel és erőforráskorlátokkal rendelkezik. A replikák számának növelése nem növeli a modellkvótát.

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

## Gyakori problémák elhárítása

### 1. probléma: az OpenAI-kvóta túllépése

**Tünetek:**
- Az üzembe helyezés kvótahibák miatt meghiúsul
- 429-es hibák az alkalmazásnaplókban

**Megoldások:**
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

A fenti kapacitásváltozó csak olyan egyéni sablonra vonatkozik, amely fel van készítve a használatára. A RAG-mintához használja a `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`értéket. Ne módosítsa a `AZURE_LOCATION` beállítást a meglévő erőforrások helyben történő áthelyezéséhez; új régióhoz hozzon létre külön környezetet, és tervezze meg az áttelepítést és az erőforrások/eltávolítását.

### 2. probléma: hitelesítési hibák

**Tünetek:**
- 401/403-as hibák az AI-szolgáltatások hívásakor
- „Hozzáférés megtagadva” üzenetek

**Megoldások:**
```bash
# Verify role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Check managed identity configuration
az containerapp identity show --name YOUR_APP --resource-group YOUR_RG

# Validate Key Vault access
az keyvault secret show --vault-name YOUR_KV --name openai-api-key --query id -o tsv
```

### 3. probléma: modellüzembe helyezési problémák

**Tünetek:**
- Az üzembe helyezésben nem érhetők el modellek
- Egyes modellverziók hibát jeleznek

**Megoldások:**
```bash
# List available models by region
az cognitiveservices model list --location eastus

# Update model version in bicep template
# Check model capacity requirements
```

## Példasablonok

Ezek alternatívák, nem egymást követő parancsok. Mindegyiket külön, üres könyvtárban indítsa el. A kifejezett `.` célútvonal gondoskodik arról, hogy az inicializálás az aktuális könyvtárban történjen; enélkül az AZD aktuális verziója létrehozhat egy sablon nevét viselő alkönyvtárat anélkül, hogy módosítaná a shell munkakönyvtárát.

### RAG-csevegőalkalmazás (Python)

**Adattár**: [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo)

**Szolgáltatások**: Azure OpenAI + Azure AI Search + Azure Container Apps + Azure Blob Storage

**Leírás**: RAG-csevegési referenciaváltozat, amellyel Azure AI Search-alapú visszakereséssel lehet kérdéseket feltenni a dokumentumokról. Használat előtt tekintse át az aktuális minta által támogatott modelleket, opcionális funkciókat, költségútmutatót és éles környezetre való felkészítést; egy minta üzembe helyezése önmagában nem tesz egy alkalmazást éles használatra alkalmassá.

**Első lépések**:
```bash
azd init --template azure-search-openai-demo .
azd up
```

### RAG-csevegőalkalmazás (.NET)

**Adattár**: [azure-search-openai-demo-csharp](https://github.com/Azure-Samples/azure-search-openai-demo-csharp)

**Szolgáltatások**: Azure OpenAI + Azure AI Search + Azure Container Apps + Semantic Kernel

**Leírás**: A .NET/C# megfelelője a Python-alapú RAG-csevegési mintának. ASP.NET Core Minimal API-val és Blazor WebAssembly felülettel készült. Hangalapú csevegést, GPT-4o-mini vision-támogatást és egy kiegészítő .NET MAUI Blazor Hybrid asztali/és mobilklienst is tartalmaz.

**Első lépések**:
```bash
azd init --template azure-search-openai-demo-csharp .
azd up
```

### RAG-csevegőalkalmazás (Java)

**Adattár**: [azure-search-openai-demo-java](https://github.com/Azure-Samples/azure-search-openai-demo-java)

**Szolgáltatások**: Azure OpenAI + Azure AI Search + Azure Container Apps / AKS + Langchain4J + Azure Cosmos DB

**Leírás**: A RAG-csevegési minta Java-változata, amely a Langchain4J-t használja az AI-folyamatok vezérléséhez. Támogatja a mikroszolgáltatások eseményvezérelt architektúráját és a különböző keresési stratégiákat (szöveges, vektoros, hibrid); dokumentumfeltöltés Azure Document Intelligence használatával; valamint az Azure Container Apps vagy az Azure Kubernetes Service szolgáltatásba történő üzembe helyezést.

**Első lépések**:
```bash
azd init --template azure-search-openai-demo-java .
azd up
```

### Vállalati kiskereskedelmi Copilot Microsoft Foundryval

**Adattár**: [contoso-chat](https://github.com/Azure-Samples/contoso-chat)

**Szolgáltatások**: Azure OpenAI + Microsoft Foundry + Prompty + Azure AI Search + Azure Container Apps + Azure Cosmos DB

**Leírás**: Végpontok közötti, Microsoft Foundryt és Promptyt használó kiskereskedelmi RAG-copilot. A Contoso Outdoor kiskereskedő chatbotja, amely a termékkatalógusból és az ügyfélrendelési adatokból merít. Bemutatja a teljes GenAIOps-munkafolyamatot — prototípus készítése Promptyval, értékelés AI-alapú értékelőkkel, majd üzembe helyezés AZD-vel a Container Apps szolgáltatásban.

**Első lépések**:
```bash
azd init --template contoso-chat .
azd up
```

### Kreatív írást segítő többügynökös alkalmazás

**Adattár**: [contoso-creative-writer](https://github.com/Azure-Samples/contoso-creative-writer)

**Szolgáltatások**: Azure OpenAI + Azure AI Agent Service + Bing Grounding + Azure AI Search + Azure Container Apps

**Leírás**: Többügynökös minta, amely Promptyval szemlélteti az AI-ügynökök összehangolását. Egy kutatóügynököt használ (Bing Grounding az Azure AI Agent Service-ben)egy termékügynököt (Azure AI Search)egy íróügynököt és egy szerkesztőügynököt, amelyek együttműködve jól kutatott cikkeket készítenek. CI/CD-folyamatot is tartalmaz kiértékeléssel a GitHub Actionsben.

**Első lépések**:
```bash
azd init --template contoso-creative-writer .
azd up
```

### Kiszolgáló nélküli RAG-csevegés (JavaScript/TypeScript)

**Adattár**: [serverless-chat-langchainjs](https://github.com/Azure-Samples/serverless-chat-langchainjs)

**Szolgáltatások**: Azure OpenAI + Azure Functions + Azure Static Web Apps + Azure Cosmos DB for NoSQL + LangChain.js

**Leírás**: Teljesen kiszolgáló nélküli RAG-chatbot LangChain.js használatával; az API-t az Azure Functions, a tárhelyet pedig az Azure Static Web Apps biztosítja. Az Azure Cosmos DB-t vektortárként és a csevegési előzmények adatbázisaként is használja. Támogatja a helyi fejlesztést Ollamával, költségmentes teszteléshez.

**Első lépések**:
```bash
azd init --template serverless-chat-langchainjs .
azd up
```

### Csevegés az adataival – megoldásgyorsító

**Adattár**: [chat-with-your-data-solution-accelerator](https://github.com/Azure-Samples/chat-with-your-data-solution-accelerator)

**Szolgáltatások**: Microsoft Foundry + Azure Container Apps (webes felület/API/adatbetöltés) + Azure AI Search Cosmos DB-vel, vagy PostgreSQL pgvectorral

**Leírás**: Dokumentumokra alapozott, hivatkozásokat megjelenítő csevegési megoldásgyorsító. Az aktuális minta React-felületet, FastAPI-háttérrendszert és Functions-adatbetöltő feldolgozót futtat a Container Apps szolgáltatásban; a folyamatvezérlő lehet Agent Framework vagy LangGraph. Az adatbázis/alapú visszakeresési lehetőségek az üzembe helyezéskor választhatók ki. Kiindulási alap, nem kulcsrakész éles rendszer; ne feltételezze, hogy a régebbi App Service-, Semantic Kernel- vagy Prompt Flow-változatok írják le az aktuális alapértelmezést.

**Első lépések**:
```bash
azd init --template chat-with-your-data-solution-accelerator .
azd up
```

### AI-utazási ügynökök — többügynökös MCP-folyamatvezérlés

**Adattár**: [azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents)

**Szolgáltatások**: Azure OpenAI + Microsoft Foundry + Azure Container Apps + MCP-kiszolgálók (.NET, Python, Java, TypeScript)

**Leírás**: Referencialkalmazás többügynökös AI-folyamatvezérléshez, három keretrendszer használatával (LangChain.js, LlamaIndex.TS és Microsoft Agent Framework). MCP-funkciókkal (Model Context Protocol) kiszolgálókat tartalmaz négy nyelven; ezek kiszolgáló nélküli Azure Container Apps-példányokként, OpenTelemetry-monitorozással vannak üzembe helyezve.

**Első lépések**:
```bash
azd init --template azure-ai-travel-agents .
azd up
```

> **További sablonok böngészése**: Látogassa meg az [Awesome AZD AI Template Gallery galériát](https://azure.github.io/awesome-azd/?tags=ai) az aktuálisan elérhető, különböző nyelvekhez és forgatókönyvekhez készült sablonokért. Minden hivatkozott példa külső adattár, nem a tananyag részeként helyben biztosított példa; üzembe helyezés előtt tekintse át az aktuális előfeltételeket és az éles környezetre vonatkozó útmutatást.

## Következő lépések

1. **Próbálja ki a példákat**: Kezdje az igényeinek megfelelő, előre elkészített sablonnal
2. **Szabja testre az igényei szerint**: Módosítsa az infrastruktúrát és az alkalmazáskódot
3. **Adjon hozzá monitorozást**: Valósítson meg átfogó megfigyelhetőséget
4. **Optimalizálja a költségeket**: Finomhangolja a konfigurációkat a költségkeretéhez
5. **Tegye biztonságossá az üzembe helyezést**: Valósítson meg vállalati biztonsági mintákat
6. **Skálázza éles környezetre**: Adjon hozzá több régiót és magas rendelkezésre állást biztosító funkciókat

## 🎯 Gyakorlati feladatok

### 1. gyakorlat: Microsoft Foundry Models csevegőalkalmazás üzembe helyezése (30 perc)
**Cél**: AI-csevegési referencialkalmazás üzembe helyezése és tesztelése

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

**Sikerkritériumok:**
- [ ] Az üzembe helyezés kvótahibák nélkül befejeződik
- [ ] A csevegőfelület elérhető a böngészőben
- [ ] Kérdéseket lehet feltenni, és AI-alapú válaszok érkeznek
- [ ] Az Application Insights telemetriai adatokat jelenít meg
- [ ] Az erőforrások sikeresen törölve

**Költség:** Üzembe helyezés előtt tekintse át a minta aktuális költségútmutatóját és a kiválasztott termékváltozatokat. A számlázás az erőforrások törléséig folytatódik; nem minden konfigurációra érvényes az egységes, 30 perces költségbecslés.

### 2. gyakorlat: Többmodellű üzembe helyezés konfigurálása (45 perc)
**Cél**: Több AI-modell üzembe helyezése különböző konfigurációkkal

**Kiindulási pont:** Meglévő Azure OpenAI-fiók és egy AZD-erőforráscsoport-modul, amely meg tudja hívni ezt a fájlt. A szerkesztővel hozza létre a `infra/ai-models.bicep` fájlt az alábbi tartalommal. Nem kerül automatikusan üzembe pusztán azért, mert a `infra/`.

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

fiókot tartalmazó, erőforráscsoport-hatókörű modulból adjon hozzá egy modulhívást (a szimbólum nevét igazítsa a tényleges fiókhoz):

```bicep
module additionalModels 'ai-models.bicep' = {
  name: 'additional-models'
  params: {
    openAiAccountName: openAIAccount.name
  }
}
```

Ne deklarálja ugyanazokat az üzembe helyezéseket mindkét modulban. Ha az AZD belépési pontja előfizetés-hatókörű, ezt az erőforráscsoport-hatókörű gyermekmodulból hívja meg, és módosítsa a relatív elérési utat. Ezt a befoglaló modult a következővel építse fel: `az bicep build --file <path-to-containing-module>`, majd:

```bash
azd provision
az cognitiveservices account deployment list \
  --name YOUR_OPENAI_ACCOUNT --resource-group YOUR_RG \
  --query "[].{deployment:name,model:properties.model.name,version:properties.model.version,capacity:sku.capacity}" -o table
```

**Sikerkritériumok:**
- [ ] Több modell sikeresen üzembe helyezve
- [ ] Eltérő kapacitásbeállítások alkalmazva
- [ ] A modellek API-n keresztül elérhetők
- [ ] Mindkét modell meghívható az alkalmazásból

### 3. gyakorlat: Költségmonitorozás megvalósítása (20 perc)
**Cél**: Költségkeret-riasztások és költségkövetés beállítása

**Kiindulási pont:** A fenti költségkeret-minta és egy erőforráscsoport-hatókörű infrastruktúramodul. A szerkesztővel adja hozzá ezt az erőforrást; adja át a `budgetStartDate` paraméter-hozzárendelésből (ne deklarálja újra a paramétert, ha már szerepel)értéket. Cserélje le a címzettet, és ellenőrizze, hogy rendelkezik-e költségkeret-írási jogosultsággal.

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

Várt eredmény: a válasz tartalmazza a `amount: 200`értéket, mindkét küszöbértéket és a címzettet. A tényleges díjak megtekintéséhez ellenőrizze a Cost Managementet a portálon; a költségadatok késéssel érkeznek, és rövid gyakorlat alatt nem feltétlenül aktiválódik riasztás.

**Sikerkritériumok:**
- [ ] Költségkeret-riasztás létrehozva az Azure-ban
- [ ] E-mail-értesítések konfigurálva
- [ ] A költségadatok megtekinthetők az Azure Portalon
- [ ] A költségkeret-küszöbértékek megfelelően beállítva

## 💡 Gyakran ismételt kérdések

<details>
<summary><strong>Hogyan csökkenthetem a Microsoft Foundry Models költségeit fejlesztés közben?</strong></summary>

1. **Ellenőrizze az árakat**: Nincs minden Azure OpenAI-modellre érvényes, havi 50 000 tokenes ingyenes keret
2. **Válasszon megfelelő kapacitást**: A kapacitás `10` ezeknél a Standard szöveges modelleknél jellemzően 10 000 TPM-nek felel meg, nem 10 TPM-nek. Ennek a sebességkorlátnak a csökkentése nem mérsékli a tokenenkénti árat
3. **Használja az azd down parancsot**: A nem használt fejlesztési erőforrásokat törölje (ez nem felszabadítás)
4. **Válaszok gyorsítótárazása**: Ismétlődő lekérdezésekhez valósítson meg Redis-gyorsítótárat
5. **Használjon prompttervezést**: Hatékony promptokkal csökkentse a tokenfelhasználást

```bash
# Development configuration
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
azd provision
# Caching requires application code and infrastructure; no universal AZD toggle.
```
</details>

<details>
<summary><strong>Mi a különbség a Microsoft Foundry Models és az OpenAI API között?</strong></summary>

**Microsoft Foundry Models**:
- Vállalati biztonság és megfelelőség
- Privát hálózati integráció
- SLA-garanciák
- Felügyelt identitással történő hitelesítés
- Magasabb kvóták érhetők el

**OpenAI API**: Külön szolgáltató/API-ajánlattal, amely saját modellkínálattal, árakkal, hitelesítéssel és vállalati kapcsolódási lehetőségekkel rendelkezik. A jelenlegi ajánlatokat hasonlítsa össze ahelyett, hogy feltételezné: kizárólag a nyilvános interneten érhető el, vagy mindig elsőként kapja meg a modelleket.

A szervezet igényei alapján válasszon; a tananyag Azure-specifikus, felügyelt identitásra és privát hivatkozásokra vonatkozó példái az Azure-ban üzemeltetett szolgáltatásokra érvényesek, nem a Foundry-katalógus minden/szolgáltatójára.
</details>

<details>
<summary><strong>Hogyan kezeljem a Microsoft Foundry Models kvótájának túllépésére vonatkozó hibákat?</strong></summary>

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
<summary><strong>Használhatom a saját adataimat a Microsoft Foundry Models szolgáltatással?</strong></summary>

Igen! Használja az **Azure AI Search szolgáltatást** RAG-hoz (visszakereséssel bővített generáláshoz):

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

Tekintse meg az [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) sablont.
</details>

<details>
<summary><strong>Hogyan tehetem biztonságossá az AI-modellek végpontjait?</strong></summary>

**Bevált gyakorlatok**:
1. Használj felügyelt identitást (API-kulcsok nélkül)
2. Engedélyezd a privát végpontokat
3. Állítsd be a hálózati biztonsági csoportokat
4. Vezess be sebességkorlátozást
5. Használd az Azure Key Vaultot a titkos értékek tárolására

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

## Közösség és támogatás

- **Microsoft Foundry Discord**: [#Azure-csatorna](https://discord.gg/microsoft-azure)
- **AZD GitHub**: [Hibák és beszélgetések](https://github.com/Azure/azure-dev)
- **Microsoft Learn**: [Hivatalos dokumentáció](https://learn.microsoft.com/azure/ai-studio/)
- **Ügynökkészségek**: [Microsoft Foundry-készség a skills.sh oldalon](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry) - Telepítsd az Azure + Foundry ügynökkészségeket a szerkesztődbe a következővel: `npx skills add microsoft/github-copilot-for-azure`

---

**Fejezetnavigáció:**
- **📚 A kurzus főoldala**: [AZD kezdőknek](../../README.md)
- **📖 Aktuális fejezet**: 2. fejezet – AI-központú fejlesztés
- **⬅️ Előző fejezet**: [1. fejezet: Az első projekted](../chapter-01-foundation/first-project.md)
- **➡️ Következő**: [AI-ügynökök](agents.md)
- **🚀 Következő fejezet**: [3. fejezet: Konfiguráció](../chapter-03-configuration/configuration.md)

**Segítségre van szükséged??** Csatlakozz a közösségi beszélgetéseinkhez, vagy nyiss egy hibajegyet a tárházban. Az Azure AI + AZD közösség segít, hogy sikeres legyél!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->