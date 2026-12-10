# Microsoft Foundryn integrointi AZD:hen

**Luvun navigointi:**
- **📚 Kurssin etusivu**: [AZD for Beginners](../../README.md)
- **📖 Nykyinen luku**: Luku 2 – Tekoälylähtöinen kehitys
- **⬅️ Edellinen luku**: [Luku 1: Ensimmäinen projektisi](../chapter-01-foundation/first-project.md)
- **➡️ Seuraava**: [Tekoälyagentit](agents.md)
- **🚀 Seuraava luku**: [Luku 3: Määritys](../chapter-03-configuration/configuration.md)

## Yleiskatsaus

Tässä oppaassa näytetään, miten Microsoft Foundry -palvelut integroidaan Azure Developer CLI:n kanssa (AZD) tekoälysovellusten käyttöönoton sujuvoittamiseksi. Microsoft Foundry tarjoaa kattavan alustan tekoälysovellusten rakentamiseen, käyttöönottoon ja hallintaan, kun taas AZD yksinkertaistaa infrastruktuuria ja käyttöönottoa.

## Mikä Microsoft Foundry on?

Microsoft Foundry on Microsoftin yhtenäinen tekoälyn kehitysalusta, joka sisältää seuraavat:

- **Malliluettelo**: Pääsy huipputason tekoälymalleihin
- **Prompt Flow**: Tekoälyn työnkulkujen visuaalinen suunnittelutyökalu
- **Microsoft Foundry -portaali**: Tekoälysovellusten integroitu kehitysympäristö
- **Käyttöönottovaihtoehdot**: Useita isännöinti- ja skaalausvaihtoehtoja
- **Turvallisuus**: Sisäänrakennetut vastuullisen tekoälyn ominaisuudet

## AZD + Microsoft Foundry: yhdessä parempia

| Ominaisuus | Microsoft Foundry | AZD-integroinnin hyöty |
|---------|-----------------|------------------------|
| **Mallin käyttöönotto** | Manuaalinen käyttöönotto portaalissa | Automatisoidut, toistettavat käyttöönotot |
| **Infrastruktuuri** | Projektin ja resurssien määritys | Aloita seuraavasta: `azure.yaml`; luo tarvittaessa Bicep- tai Terraform-tiedostot |
| **Ympäristön hallinta** | Keskitytään yhteen ympäristöön | Useita ympäristöjä (kehitys/esituotanto/tuotanto) |
| **Jatkuva integrointi// jatkuvan toimituksen integrointi** | Käyttöönotto- ja arviointipalvelut | Käytä määritystä uudelleen GitHub Actionsissa tai Azure DevOpsissa |
| **Kustannusten hallinta** | Perustason seuranta | Ympäristökohtainen kustannusten optimointi |

## Edellytykset

- Azure-tilaus, johon sinulla on asianmukaiset käyttöoikeudet
- Azure Developer CLI 1.37.0 tai uudempi GA Foundry -työnkulkua varten
- Pääsy Microsoft Foundry Models -palveluihin
- Microsoft Foundryn perusteiden tuntemus

> **Foundryn GA-päivitys (2026-11-09):** Laajennuspaketin `microsoft.foundry` versio saavutti 1.0:n, ja se tuli yleisesti saataville [5. marraskuuta 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Alla oleva läpikäynti perustuu tähän ilmoitukseen ja linkitettyyn Microsoft Learn -pika-aloitusoppaaseen. Tämä on dokumentaation tarkistus, ei käynnissä olevan käyttöönoton validointi. Valinnaiset esikatseluominaisuudet ja erikseen julkaistut laajennukset säilyttävät oman julkaisutilansa.

**Oppimistavoitteet:** Asenna GA-paketti, tutustu agentin `azure.yaml`, vertaile paikallisia ja käyttöönotettuja vastauksia sekä selitä arvioinnin, jatkuvan integroinnin// jatkuvan toimituksen ja siivouksen rajaukset. Katso vaiheittainen agentin käyttöönotto-ohjeesta [isännöidyn agentin käyttöönoton läpikäynti](#hosted-agent-walkthrough-ga). Alla olevat resurssikatkelmat käsittelevät muita integrointimalleja.

## Keskeiset integrointimallit

**Esimerkkien laajuus:** Alla oleva Bicep sisältää havainnollistavia resurssikatkelmia, ei täydellistä käyttöönotettavaa mallipohjaa. Ympäröivässä mallipohjassa on määritettävä nimet, `location`, viitatut resurssit, identiteetit, tulosteet ja sovelluksen isännöinti. Käytä suoritettavaa aloituspistettä varten linkitettyä esimerkkiä. Bash-esimerkit edellyttävät Azure CLI -todennusta erikseen `azd auth login`.

### Malli 1: Microsoft Foundry Models -integrointi

**Käyttötapaus**: Ota käyttöön chat-sovelluksia, joissa käytetään Microsoft Foundryn Azure OpenAI -malleja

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

**Infrastruktuuri (main.bicep):**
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

Kutsujalla on oltava liitetty hallittu identiteetti ja `Cognitive Services OpenAI User` tilin laajuudessa; avainten poistaminen käytöstä ei myönnä käyttöoikeuksia. Tarkista alueen/mallin/SKU:n saatavuus ja kiintiö ennen käyttöönottoa.

### Malli 2: AI Search + RAG -integrointi

**Käyttötapaus**: Ota käyttöön hakuun perustuvan generoinnin (RAG) sovelluksia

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

Tälle integroinnille ei ole `Microsoft.Search/searchServices/dataConnections` ARM-resurssia. Määritä Search-indeksi, tietolähde, indeksoija/taitokokonaisuus tai vektorisoija tuetuilla Search-tason datan API-rajapinnoilla. Jos Search kutsuu upotusmallia, ota käyttöön sen hallittu identiteetti, myönnä sille tarvittava mallirooli ja määritä upotustaito/tai vektorisoija. Katso [integroitu vektorointi](https://learn.microsoft.com/azure/search/vector-search-integrated-vectorization).

### Malli 3: Document Intelligence -integrointi

**Käyttötapaus**: Asiakirjojen käsittelyn ja analysoinnin työnkulut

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

## 🔧 Määritysmallit

### Ympäristömuuttujien määrittäminen

Dokumentoitujen AZD-asetusten, kuten `AZURE_LOCATION`, lisäksi nämä ovat **mukautettuja mallipohjan syötenimiä**. Niillä ei ole vaikutusta, ellei mallipohja/sovellus käytä niitä parametrien ja isäntäympäristön määritysten kautta. Käytä `azure-search-openai-demo`, sen sijaan todellisia nimiä, kuten `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` ja `AZURE_SEARCH_SERVICE_SKU` . Mallin kapasiteetti ei ole tilin SKU.

**Tuotantoympäristön määritys:**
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

**Kehitysympäristön määritys:**
```bash
# Cost-optimized settings for development
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set AZURE_DOCUMENT_INTELLIGENCE_SKU "F0"  # Free tier
```

### Suojattu määritys Key Vaultin avulla

Suosi Entra ID:tä siten, että paikallinen avaintodennus on poistettu käytöstä. Seuraava on vain **vanha vaihtoehto avaintodennukselle** sovelluksille, jotka tarvitsevat avaimia: se edellyttää tiliä, jossa avaintodennus on käytössä, sovelluksen isäntään liitettyä sovellusidentiteettiä ja toimivaa Key Vault -käyttöä/sekä verkkoyhteyksiä. Älä yhdistä avainten noutoa asetukseen `disableLocalAuth: true` ja oleta, että avainpohjaiset kutsut toimivat.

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

## Käyttöönottotyönkulut

### Foundryn AZD-laajennukset

Asenna GA-työnkulkua varten `microsoft.foundry` paketti sen sijaan, että kokoaisit keskeiset laajennukset yksi kerrallaan:

```bash
# Check the core CLI, then sign in and install the GA bundle
azd version
azd auth login
azd ext install microsoft.foundry

# Verify installation and update the bundle when needed
azd ext list --installed
azd ext upgrade microsoft.foundry
```

Paketti asentaa agentit, yhteydet, tarkastimen, projektit, rutiinit, taidot ja työkalupakit. Se ei lisää `microsoft.foundry` komentoryhmää. Arvioinnit, tietojoukot, hienosäätö ja mukautetut mallit asennetaan tarvittaessa erikseen. Katso [laajennuspakettien viite](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions).

### Isännöidyn agentin läpikäynti (GA)

Isännöity **agentti** suorittaa agenttikoodisi Foundryn hallinnoimassa laskentaympäristössä. Tässä harjoituksessa käytetään alkuperäistä Python Agent Framework Responses API -perusesimerkkiä, ei muiden oppituntien klassisen Agent Service SDK:n katkelmia.

#### 1. Valmistele ja alusta

Käytä tyhjää hakemistoa tämän kurssin työhakemiston ulkopuolella. Asenna Python 3.13 tai uudempi sekä ajantasainen [uv-julkaisu](https://docs.astral.sh/uv/getting-started/installation/). Erillisissä uv-asennuksissa voidaan käyttää komentoa `uv self update`. Tarkista [isännöidyn agentin käyttöoikeudet](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions), mallin saatavuus ja kiintiö tilauksessasi ja alueellasi ennen resurssien luomista. Azure-resurssit ja paikalliset mallikutsut ovat maksullisia.

Suorita edellä kuvatut `azd auth login` ja paketin asennus. Paikallinen esimerkkikoodi käyttää `DefaultAzureCredential`; jos käytät Azure CLI -tunnistetietoja, kirjaudu sisään komennolla `az login` käyttäen samaa tiliä ja vuokraajaa kuin AZD:ssä. Pelkkä AZD:hen kirjautuminen ei kirjaa sinua Azure CLI:hin.

Suorita tämä yksirivinen komento Bashissa tai PowerShellissä:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

Valitse uusi tai aiemmin luotu Foundry-projekti sekä haluamasi tilaus ja alue. Jos haluat käyttää mallin käyttöönottoa uudelleen, lisää `--model-deployment <existing-deployment-name>` alustuskomentoon **ennen sen suorittamista**, ja valitse olemassa oleva projekti. Pysy hakemistossa, joka sisältää luodun `azure.yaml` tiedoston, kun suoritat loput komennot.

#### 2. Tutustu käyttöönoton määrittelyyn

Avaa `azure.yaml` ja etsi nämä asetukset [alkuperäisestä esimerkistä](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml):

| Asetus | Tarkistettava asia |
|---------|---------------|
| `host: azure.ai.project` ja `deployments` | Tarkoitettu Foundry-projekti ja mallin nimi, versio, käyttöönoton SKU ja kapasiteetti |
| `host: azure.ai.agent` ja `project` | Isännöity agentti ja hakemisto, joka sisältää sen lähdekoodin |
| `codeConfiguration` | Python-ajoaika ja käynnistyskohta; tarkastellussa esimerkissä käytetään arvoja `python_3_13` ja `main.py` |
| `uses` | Riippuvuus Foundry-projektipalvelusta |
| `container.resources` | Suoritin- ja muistivaraus, vaikka koodi käännetään etänä |
| `env` | Mallin käyttöönoton yhdistämismääritys ja asetus `PYTHONNOUSERSITE: "1"` käyttäjäkohtaisten sivustopakettien lataamisen poistamiseksi käytöstä |
| `infra.provider` | `microsoft.foundry`, joka luo tarvittavan infrastruktuurin |

Tallenna tarkistettu `azure.yaml` ja agenttikoodi samaan versiohallintaan. Aloittamiseen ei tarvita itse kirjoitettua infrastruktuuria; jos tarvitset muokattavia resurssien luontitiedostoja, seuraa ohjetta [infrastruktuurin irrottamisesta](https://learn.microsoft.com/azure/foundry/agents/concepts/cli-infrastructure) Bicepiä tai Terraformia varten ja jatka käyttöä komennolla `azd provision`. Älä tallenna tunnistetietoja tai `.azure/` ympäristön tilaa versiohallintaan.

#### 3. Luo resurssit ja testaa paikallisesti

```bash
azd provision
azd ai agent run
```

Resurssien luonti voi luoda puuttuvia mallin käyttöönottoja **myös uudelleenkäytettyyn projektiin**. Tarkista mallikehotteet ja valitse saatavilla oleva verkkokäyttöönottotyyppi, kuten Global Standard tai Data Zone Standard; kiintiöt ja alueellinen tuki vaihtelevat.

Paikallinen suoritus valmistelee riippuvuudet ja avaa **Agent Inspectorin**, jossa voit tarkastella pyyntöjä, vastauksia ja työkalujen/sekä mallin toimintaa. Jätä se käyntiin ja avaa toinen pääte samassa projektihakemistossa:

```bash
azd ai agent invoke --local "Explain one benefit of keeping agent deployment settings with application code."
```

**Tarkistuspiste:** Varmista, että saat asiaankuuluvan vastauksen ja pystyt tarkastelemaan siihen liittyvää paikallista toimintaa. Paikallinen suoritus kutsuu silti Azure-mallin käyttöönottoa; kyseessä ei ole offline- eikä maksuton testi. Käytä synteettisiä kehotteita äläkä paljasta tarkastimen tulosteissa salaisuuksia tai arkaluonteisia tietoja.

#### 4. Ota käyttöön ja vertaile

Pysäytä paikallinen suoritus näppäinyhdistelmällä Ctrl+C, kun olet valmis. Määritä tai tarkista ennen etäkutsua projektin [Application Insights -yhteys ja jälkien lukuoikeus](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources#connect-application-insights-for-agent-tracing).

```bash
azd deploy
azd ai agent invoke "Explain one benefit of keeping agent deployment settings with application code."
```

Koodin käyttöönottotilassa AZD lataa lähdekoodin etäkäyttöön Foundry-koontia varten; tätä polkua varten paikallista säilön koontia ei tarvita. Käyttöönoton tuloste sisältää leikkikentän ja päätepisteen linkit. Varmista, että käyttöönotettu agentti antaa vastauksen ja että sen pilvijälki näkyy; pelkät paikalliset Inspector-tapahtumat eivät todista pilvijäljityksen toimivuutta.

Kun teet myöhempiä muutoksia, tarkista isännöidyn agentin tuettu määritys komennolla `azd deploy --preview`. Suoratoista lokit komennolla `azd ai agent monitor --follow`, tai selvitä määritys- ja käyttöoikeusongelmia komennolla `azd ai agent doctor`. Käyttöönoton esikatselu ei ole kattava infrastruktuuri- tai tietoturvatarkastus.

#### 5. Lisää toistettava laatutarkistus

Asenna erikseen julkaistu arviointilaajennus ja luo sitten testiresurssien luonnokset:

```bash
azd ext install azure.ai.evaluations
azd ai eval generate
```

Kuvaile agentin tavoiteltua toimintaa ja valitse **tietojoukko ja arvioija**, ja sitten **Ota**. luodut testitapaukset ja arviointikriteeristö tarkasteluun ja muokkaa niitä, mukaan lukien tapaus, jossa kysytään tuetun aihealueen ulkopuolinen kysymys, ennen arvioinnin määrittämistä:

```bash
azd ai eval init --name quality
```

Valitse tarkistettu tietojoukko ja kriteeristö ja vahvista arviointimallin käyttöönotto. Tarkista `evals/azure.eval.yaml` ja sen arviointipalveluviite tiedostossa `azure.yaml`, rekisteröi sitten resurssit ja suorita:

```bash
azd up
azd ai eval run start --eval quality
```

Tarkastele pisteitä sekä epäonnistuneita tai virheellisiä tapauksia; arvioinnin valmistuminen ei automaattisesti tarkoita, että laatu läpäisee tarkistuksen. Myös generointi ja pisteytys aiheuttavat mallikustannuksia. Tallenna ei-salainen määritys, tietojoukot ja kriteeristöt, jotta tiimikaverit voivat vertailla muutoksia. `azd ai agent optimize` voi käyttää yhteensopivaa arviointia vertailukohtana, mutta tarkista ehdokkaat ennen niiden nimenomaista käyttöönottoa. Katso [laadunvarmistuksen portit ja siirtyminen](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) vanhojen projektien ja CI:n osalta.

#### 6. Käytä työnkulkua uudelleen CI:ssä/CD:ssä

Kun `azd up`on onnistunut, suorita `azd pipeline config` ja tarkista luotu GitHub Actions- tai Azure DevOps -työnkulku. Asenna `microsoft.foundry` suorittimeen sekä `azure.ai.evaluations` jos suoritat arviointeja. Säilytä luodut uloskuittaus-, kirjautumis- ja ympäristöasetukset; pelkkä asennus ei todenna putkea.

Käytä kullekin vaiheelle erillistä AZD-ympäristöä, myönnä putken identiteetille tarvittavat resurssi- ja Foundry-käyttöoikeudet ja säilytä tunnistetiedot putken salaisuuksissa tai käytä federoitua identiteettiä. Tallenna arviointiresurssit ja varmista, että identiteetti pääsee käyttämään viitattuja tietojoukkoja/ja arvioijia. Katso [kurssin putkiesimerkki](../chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration) ja [Foundryn CI-//CD-opas](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli).

#### 7. Siivoa harkiten

Jos kyseessä on **tämän ympäristön luoma uusi projekti**, tarkista komennon `azd down` luettelemat resurssit ennen vahvistamista: se poistaa resurssiryhmän ja kaiken sen sisällön.

Jos kyseessä on **uudelleenkäytetty projekti**, `azd down` komento jättää projektin, isännöidyn agentin ja muut resurssit ennalleen. Poista vain omistamasi tarpeettomat resurssit noudattamalla [pika-aloitusoppaan siivousohjeita](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources); älä poista jaettua resurssiryhmää yhden harjoituksen siivoamiseksi.

**Valmistumisen tarkistus:** Selitä, mitkä asetukset ohjaavat paikallista ja pilvessä tapahtuvaa toimintaa, näytä paikalliset ja käyttöönotetut vastaukset, tarkastele arvioinnin tulosta ja selvitä, mitkä resurssit jäävät jäljelle siivouksen jälkeen.

### Valinnainen: Luo runko Microsoft Foundry Skillin avulla

Asenna [Microsoft Foundry Skill](https://learn.microsoft.com/azure/foundry/how-to/develop/use-microsoft-foundry-skill) koodausagenttisi isäntään ja avaa sitten erillinen tyhjä kansio. Pyydä sitä luomaan koodin käyttöönottotilassa Python Agent Framework Responses API -perusesimerkki, selittämään luotu `azure.yaml`, ja ehdottamaan tilausta, aluetta, projektia ja mallin käyttöönottoa. Vaadi hyväksyntä **ennen Azure-resurssien luomista**, , pyydä paikallista testiä ja käske pysähtymään ennen käyttöönottoa. Tarkista sen tuloste ja jatka yllä oleviin käyttöönottovaiheisiin vasta, kun olet valmis.

Olemassa olevissa projekteissa `--template`/`-t` korvaa vanhentuneen `--manifest`/`-m` kirjoitusasun; lipun muuttaminen ei siirrä vanhoja manifesteja tai sisäkkäisiä agenttien määrityksiä. Katso [AI CLI -viiteopas](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init).

### Yhden komennon käyttöönotto

```bash
# Deploy everything with one command
azd up

# Or deploy incrementally
azd provision  # Infrastructure only
azd deploy     # Application only

# For long-running AI app deployments in azd 1.23.11+
azd deploy --timeout 1800
```

### Ympäristökohtaiset käyttöönotot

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

## Valvonta ja havainnoitavuus

### Application Insights -integrointi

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

Tämä luo Insights-resurssin, ei telemetriainstrumentointia. Kun sovelluksesi lähettää lähtevien mallikutsujen span-tietoja, suorita tämä havainnollistava kysely Application Insights -lokeissa (muokkaa suodatinta todellisten span-nimiesi mukaiseksi):

```kusto
dependencies
| where target contains "openai"
| summarize RequestCount = count(), AvgDuration = avg(duration),
    SuccessRate = countif(success == true) * 100.0 / count()
  by bin(timestamp, 5m)
```

### Kustannusten seuranta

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

Käytä todellista vastaanottajaa ja varmista laskutusalueen käyttöoikeudet. Budjetti lähettää hälytyksiä; se ei rajoita kulutusta.

## 🔐 Suojaamisen parhaat käytännöt

### Hallittujen identiteettien määritys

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

### Verkon suojaus

Tämä päätepisteen osa tarvitsee myös yksityisen DNS-vyöhykkeen/ryhmän, VNet-linkit, sovelluksen VNet-yhteyden ja nimenomaisen julkisen käytön käytännön. Pelkän yksityisen päätepisteen luominen ei poista julkista käyttöä käytöstä.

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

## Suorituskyvyn optimointi

### Välimuististrategiat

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

Azure Cache for Redis Basic/Standard/Premium on siirtymässä elinkaarensa loppuun [siirtymäpolulla](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq); käytä uusissa käyttöönotossa Azure Managed Redis -palvelua ja noudata sen ajantasaisia mallin/todennusohjeita. Rajaa välimuistissa olevat tekoälyvastaukset valtuutuksen, mallin/ohjeiden ja tietoversion mukaan ja määritä vanhenemisaika; älä koskaan jaa yksityisiä vastauksia pelkän kyselytekstin perusteella.

### Automaattisen skaalauksen määritys

**Osittaiset resurssi:** yhdistä nämä skaalauksen/sisääntuloasetukset täydelliseen Container App -sovellukseen, jossa on hallittu ympäristö, säilökuva ja resurssirajoitukset. Lisäreplicat eivät kasvata mallikiintiötä.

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

## Yleisten ongelmien vianmääritys

### Ongelma 1: OpenAI-kiintiö ylitetty

**Oireet:**
- Käyttöönotto epäonnistuu kiintiövirheiden vuoksi
- 429-virheitä sovelluslokeissa

**Ratkaisut:**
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

Yllä oleva kapasiteettimuuttuja koskee vain mukautettua mallia, joka on määritetty käyttämään sitä. RAG-esimerkissä käytä `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`. Älä muuta `AZURE_LOCATION` siirtääksesi olemassa olevia resursseja paikallaan; luo uudelle alueelle erillinen ympäristö ja suunnittele siirron/siivous.

### Ongelma 2: Todennusvirheet

**Oireet:**
- 401/403-virheitä tekoälypalveluita kutsuttaessa
- "Käyttö estetty" -viestejä

**Ratkaisut:**
```bash
# Verify role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Check managed identity configuration
az containerapp identity show --name YOUR_APP --resource-group YOUR_RG

# Validate Key Vault access
az keyvault secret show --vault-name YOUR_KV --name openai-api-key --query id -o tsv
```

### Ongelma 3: Mallin käyttöönotto-ongelmat

**Oireet:**
- Malleja ei ole saatavilla käyttöönotossa
- Tiettyjen malliversioiden käyttö epäonnistuu

**Ratkaisut:**
```bash
# List available models by region
az cognitiveservices model list --location eastus

# Update model version in bicep template
# Check model capacity requirements
```

## Esimerkkimallit

Nämä ovat vaihtoehtoja, eivät peräkkäin suoritettavia komentoja. Aloita kukin erillisessä tyhjässä hakemistossa. Nimenomainen `.` kohde pitää alustuksen nykyisessä hakemistossasi; muuten nykyinen AZD voi luoda mallin nimisen alihakemiston muuttamatta komentotulkin työhakemistoa.

### RAG-keskustelusovellus (Python)

**Tietovarasto**: [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo)

**Palvelut**: Azure OpenAI + Azure AI Search + Azure Container Apps + Azure Blob Storage

**Kuvaus**: RAG-keskustelusovelluksen viitesovellus asiakirjoja koskeviin kysymyksiin ja Azure AI Search -hakuun. Tarkista nykyisen esimerkin tuetut mallit, valinnaiset ominaisuudet, kustannusohjeet ja tuotantokäyttöön liittyvät vahvistukset ennen käyttöä; esimerkin käyttöönotto ei tee sovelluksesta tuotantovalmista.

**Pika-aloitus**:
```bash
azd init --template azure-search-openai-demo .
azd up
```

### RAG-keskustelusovellus (.NET)

**Tietovarasto**: [azure-search-openai-demo-csharp](https://github.com/Azure-Samples/azure-search-openai-demo-csharp)

**Palvelut**: Azure OpenAI + Azure AI Search + Azure Container Apps + Semantic Kernel

**Kuvaus**: .NET-versio/C# Pythonin RAG-keskusteluesimerkkiä vastaava toteutus. Rakennettu ASP.NET Core Minimal APIlla ja Blazor WebAssembly -käyttöliittymällä. Sisältää äänikeskustelun, GPT-4o-mini-näköominaisuuden sekä kumppanina toimivan .NET MAUI Blazor Hybrid -työpöytä-/ja mobiiliasiakkaan.

**Pika-aloitus**:
```bash
azd init --template azure-search-openai-demo-csharp .
azd up
```

### RAG-keskustelusovellus (Java)

**Tietovarasto**: [azure-search-openai-demo-java](https://github.com/Azure-Samples/azure-search-openai-demo-java)

**Palvelut**: Azure OpenAI + Azure AI Search + Azure Container Apps / AKS + Langchain4J + Azure Cosmos DB

**Kuvaus**: RAG-keskusteluesimerkin Java-versio, jossa tekoälyn orkestrointiin käytetään Langchain4J:tä. Tukee mikropalvelujen tapahtumapohjaista arkkitehtuuria sekä useita hakustrategioita (teksti, vektori, yhdistelmähaku), asiakirjojen lataamista Azure Document Intelligencen avulla sekä käyttöönottoa joko Azure Container Appsissa tai Azure Kubernetes Servicessä.

**Pika-aloitus**:
```bash
azd init --template azure-search-openai-demo-java .
azd up
```

### Yritystason vähittäiskaupan copilotti Microsoft Foundryn avulla

**Tietovarasto**: [contoso-chat](https://github.com/Azure-Samples/contoso-chat)

**Palvelut**: Azure OpenAI + Microsoft Foundry + Prompty + Azure AI Search + Azure Container Apps + Azure Cosmos DB

**Kuvaus**: Kokonaisvaltainen vähittäiskaupan RAG-copilotti, jossa käytetään Microsoft Foundrya ja Promptyä. Contoso Outdoor -jälleenmyyjän chatbot, joka perustaa vastauksensa tuoteluetteloon ja asiakkaiden tilaustietoihin. Esittelee koko GenAIOps-työnkulun — prototypoi Promptyllä, arvioi tekoälyavusteisilla arvioijilla ja ota käyttöön AZD:n avulla Container Appsissa.

**Pika-aloitus**:
```bash
azd init --template contoso-chat .
azd up
```

### Luovan kirjoittamisen moniagenttisovellus

**Tietovarasto**: [contoso-creative-writer](https://github.com/Azure-Samples/contoso-creative-writer)

**Palvelut**: Azure OpenAI + Azure AI Agent Service + Bing Grounding + Azure AI Search + Azure Container Apps

**Kuvaus**: Moniagenttiesimerkki, joka havainnollistaa tekoälyagenttien orkestrointia Promptyllä. Käyttää tutkimusagenttia (Bing Grounding Azure AI Agent Servicessä), tuoteagenttia (Azure AI Search), kirjoittaja-agenttia ja editoriagenttia hyvin taustoitettujen artikkelien yhteiseen tuottamiseen. Sisältää CI-/CD:n ja arvioinnin GitHub Actionsissa.

**Pika-aloitus**:
```bash
azd init --template contoso-creative-writer .
azd up
```

### Palvelimeton RAG-keskustelu (JavaScript/TypeScript)

**Tietovarasto**: [serverless-chat-langchainjs](https://github.com/Azure-Samples/serverless-chat-langchainjs)

**Palvelut**: Azure OpenAI + Azure Functions + Azure Static Web Apps + Azure Cosmos DB for NoSQL + LangChain.js

**Kuvaus**: Täysin palvelimeton RAG-chatbotti, jossa käytetään LangChain.js:ää, Azure Functionsia rajapintaan ja Azure Static Web Appsia isännöintiin. Azure Cosmos DB toimii sekä vektoritietokantana että keskusteluhistorian tietokantana. Tukee paikallista kehitystä Ollamalla maksuttomia testejä varten.

**Pika-aloitus**:
```bash
azd init --template serverless-chat-langchainjs .
azd up
```

### Chat with Your Data -ratkaisun kiihdytin

**Tietovarasto**: [chat-with-your-data-solution-accelerator](https://github.com/Azure-Samples/chat-with-your-data-solution-accelerator)

**Palvelut**: Microsoft Foundry + Azure Container Apps (verkko/rajapinta/sisäänluku) + Azure AI Search ja Cosmos DB tai PostgreSQL pgvectorilla

**Kuvaus**: Asiakirjoihin pohjaava, viitteitä sisältävä chat-ratkaisun kiihdytin. Nykyinen esimerkki isännöi React-käyttöliittymää, FastAPI-taustajärjestelmää ja Functions-sisäänlukutyöntekijää Container Appsissa; orkestrointivaihtoehdot ovat Agent Framework ja LangGraph. Tietokanta-/hakuvaihtoehdot valitaan käyttöönoton yhteydessä. Tämä on lähtökohta, ei valmis tuotantojärjestelmä; älä oleta, että vanhemmat App Service-, Semantic Kernel- tai Prompt Flow -versiot kuvaavat nykyistä oletusratkaisua.

**Pika-aloitus**:
```bash
azd init --template chat-with-your-data-solution-accelerator .
azd up
```

### Tekoälymatka-agentit — moniagenttinen MCP-orkestrointi

**Tietovarasto**: [azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents)

**Palvelut**: Azure OpenAI + Microsoft Foundry + Azure Container Apps + MCP-palvelimet (.NET, Python, Java, TypeScript)

**Kuvaus**: Viitesovellus moniagenttiseen tekoälyn orkestrointiin kolmella kehystyksellä (LangChain.js, LlamaIndex.TS ja Microsoft Agent Framework). Sisältää MCP- (Model Context Protocol -) palvelimia neljällä kielellä palvelimettomina Azure Container Apps -sovelluksina, joita valvotaan OpenTelemetryllä.

**Pika-aloitus**:
```bash
azd init --template azure-ai-travel-agents .
azd up
```

> **Selaa lisää malleja**: Käy [Awesome AZD AI Template Gallery -mallivalikoimassa](https://azure.github.io/awesome-azd/?tags=ai) ja tutustu tällä hetkellä saatavilla oleviin malleihin eri kielille ja käyttötarkoituksiin. Jokainen linkitetty esimerkki on ulkoinen tietovarasto, ei tämän kurssin mukana toimitettu paikallinen esimerkki; tutustu sen ajantasaisiin edellytyksiin ja tuotanto-ohjeisiin ennen käyttöönottoa.

## Seuraavat vaiheet

1. **Kokeile esimerkkejä**: Aloita valmiilla mallilla, joka vastaa käyttötapaustasi
2. **Mukauta tarpeisiisi**: Muokkaa infrastruktuuria ja sovelluskoodia
3. **Lisää valvonta**: Toteuta kattava havainnoitavuus
4. **Optimoi kustannukset**: Hienosäädä määritykset budjettisi mukaisiksi
5. **Suojaa käyttöönotto**: Toteuta yritystason suojausmalleja
6. **Skaalaa tuotantoon**: Lisää usean alueen ja korkean käytettävyyden ominaisuuksia

## 🎯 Käytännön harjoitukset

### Harjoitus 1: Ota Microsoft Foundry Models -keskustelusovellus käyttöön (30 minuuttia)
**Tavoite**: Ota tekoälyn keskustelusovelluksen viitesovellus käyttöön ja testaa sitä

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

**Onnistumiskriteerit:**
- [ ] Käyttöönotto valmistuu ilman kiintiövirheitä
- [ ] Keskustelukäyttöliittymää voi käyttää selaimessa
- [ ] Kysymyksiä voi esittää ja saada tekoälyn tuottamia vastauksia
- [ ] Application Insights näyttää telemetriatietoja
- [ ] Resurssit on siivottu onnistuneesti

**Kustannukset:** Tutustu esimerkin ajantasaiseen kustannusoppaaseen ja valittuihin SKU-tasoihin ennen käyttöönottoa. Laskutus jatkuu, kunnes resurssit poistetaan; kiinteä 30 minuutin kustannusarvio ei päde kaikkiin määrityksiin.

### Harjoitus 2: Määritä monen mallin käyttöönotto (45 minuuttia)
**Tavoite**: Ota käyttöön useita tekoälymalleja erilaisilla määrityksillä

**Lähtökohta:** Olemassa oleva Azure OpenAI -tili ja AZD-resurssiryhmän moduuli, joka voi kutsua tätä tiedostoa. Luo `infra/ai-models.bicep` editorillasi seuraavan sisältöinen tiedosto. Sitä ei oteta käyttöön automaattisesti vain siksi, että se sijaitsee `infra/`.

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

tilin omistavasta resurssiryhmätason moduulista käsin lisää moduulikutsu (muokkaa symbolin nimeä vastaamaan todellista tiliäsi):

```bicep
module additionalModels 'ai-models.bicep' = {
  name: 'additional-models'
  params: {
    openAiAccountName: openAIAccount.name
  }
}
```

Älä määritä samoja käyttöönottoja molemmissa moduuleissa. Jos AZD:n aloituspiste on tilaustasolla, kutsu tätä sen resurssiryhmätason alitason moduulista ja säädä suhteellista polkua. Rakenna kyseinen sisältävä moduuli komennolla `az bicep build --file <path-to-containing-module>`, ja sitten:

```bash
azd provision
az cognitiveservices account deployment list \
  --name YOUR_OPENAI_ACCOUNT --resource-group YOUR_RG \
  --query "[].{deployment:name,model:properties.model.name,version:properties.model.version,capacity:sku.capacity}" -o table
```

**Onnistumiskriteerit:**
- [ ] Useita malleja on otettu käyttöön onnistuneesti
- [ ] Kapasiteettiasetukset on määritetty eri malleille
- [ ] Mallit ovat käytettävissä rajapinnan kautta
- [ ] Molempia malleja voi kutsua sovelluksesta

### Harjoitus 3: Toteuta kustannusten seuranta (20 minuuttia)
**Tavoite**: Määritä budjettihälytykset ja kustannusten seuranta

**Lähtökohta:** Yllä oleva budjettimalli ja resurssiryhmätason infrastruktuurimoduuli. Lisää tämä resurssi editorillasi; välitä `budgetStartDate` parametrikartoituksesta (älä määritä parametria uudelleen, jos se on jo ilmoitettu). Korvaa vastaanottaja ja varmista, että sinulla on oikeus kirjoittaa budjettia.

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

Odotettu tulos: vastaus sisältää `amount: 200`, molemmat kynnysarvot ja vastaanottajasi. Tarkista todelliset veloitukset portaalin Kustannusten hallinnasta; kustannustiedot viivästyvät, eikä hälytyksen tarvitse laueta lyhyen harjoituksen aikana.

**Onnistumiskriteerit:**
- [ ] Budjettihälytys luotu Azuressa
- [ ] Sähköposti-ilmoitukset määritetty
- [ ] Kustannustietoja voi tarkastella Azure-portaalissa
- [ ] Budjettikynnykset määritetty asianmukaisesti

## 💡 Usein kysytyt kysymykset

<details>
<summary><strong>Miten voin vähentää Microsoft Foundry Models -kustannuksia kehityksen aikana?</strong></summary>

1. **Tarkista hinnoittelu**: Azure OpenAI -malleille ei ole yleistä 50 000 tokenin kuukausittaista maksutonta kiintiötä
2. **Mitoita kapasiteetti oikein**: Kapasiteetti `10` tarkoittaa näissä Standard-tekstimalleissa yleensä 10 000 TPM:ää, ei 10 TPM:ää. Tämän nopeusrajan pienentäminen ei vähennä token-kohtaisia hintoja
3. **Käytä komentoa azd down**: Poista väliaikaiset resurssit, kun et aktiivisesti kehitä (tämä ei ole resurssien vapauttamista)
4. **Välimuistita vastaukset**: Toteuta Redis-välimuisti toistuville kyselyille
5. **Käytä kehotetekniikkaa**: Vähennä tokenien käyttöä tehokkailla kehotteilla

```bash
# Development configuration
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
azd provision
# Caching requires application code and infrastructure; no universal AZD toggle.
```
</details>

<details>
<summary><strong>Mitä eroa on Microsoft Foundry Modelsilla ja OpenAI APIlla?</strong></summary>

**Microsoft Foundry Models**:
- Yritystason suojaus ja vaatimustenmukaisuus
- Yksityisen verkon integrointi
- SLA-takuut
- Hallittujen identiteettien todennus
- Saatavilla suurempia kiintiöitä

**OpenAI API**: Erillinen palveluntarjoaja/API-tarjonta, jolla on omat mallien saatavuus-, hinnoittelu-, todennus- ja yritysten verkkoyhteysvaihtoehtonsa. Vertaa nykyisiä tarjontoja sen sijaan, että olettaisit sen käyttävän vain julkista internetiä tai julkaisevan mallit aina ensimmäisenä.

Valitse organisaatiosi vaatimusten perusteella; tämän kurssin Azure-kohtaiset hallitun identiteetin ja private link -esimerkit koskevat Azure-isännöityjä palveluita, eivät kaikkia Foundry-luettelon/palveluntarjoajia.
</details>

<details>
<summary><strong>Miten käsittelen Microsoft Foundry Models -kiintiön ylitysvirheitä?</strong></summary>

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
<summary><strong>Voinko käyttää omia tietojani Microsoft Foundry Modelsin kanssa?</strong></summary>

Kyllä! Käytä **Azure AI Searchia** RAG-toteutukseen (Retrieval Augmented Generation):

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

Katso [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) malli.
</details>

<details>
<summary><strong>Miten suojaan tekoälymallien päätepisteet?</strong></summary>

**Parhaat käytännöt**:
1. Käytä hallittua identiteettiä (ei API-avaimia)
2. Ota yksityiset päätepisteet käyttöön
3. Määritä verkkoturvaryhmät
4. Ota käyttöön pyyntöjen nopeuden rajoitus
5. Käytä Azure Key Vaultia salaisuuksien tallentamiseen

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

## Yhteisö ja tuki

- **Microsoft Foundry Discord**: [#Azure-kanava](https://discord.gg/microsoft-azure)
- **AZD GitHubissa**: [Ongelmat ja keskustelut](https://github.com/Azure/azure-dev)
- **Microsoft Learn**: [Virallinen dokumentaatio](https://learn.microsoft.com/azure/ai-studio/)
- **Agent Skills**: [Microsoft Foundry -taito skills.sh-palvelussa](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry) - Asenna Azure- ja Foundry-agenttitaidot editoriisi käyttämällä `npx skills add microsoft/github-copilot-for-azure`

---

**Lukujen selaus:**
- **📚 Kurssin etusivu**: [AZD aloittelijoille](../../README.md)
- **📖 Nykyinen luku**: Luku 2 – tekoälylähtöinen kehitys
- **⬅️ Edellinen luku**: [Luku 1: Ensimmäinen projektisi](../chapter-01-foundation/first-project.md)
- **➡️ Seuraava**: [Tekoälyagentit](agents.md)
- **🚀 Seuraava luku**: [Luku 3: Määritys](../chapter-03-configuration/configuration.md)

**Tarvitsetko apua?** Osallistu yhteisömme keskusteluihin tai avaa ongelma repositoriossa. Azure AI + AZD -yhteisö auttaa sinua onnistumaan!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->