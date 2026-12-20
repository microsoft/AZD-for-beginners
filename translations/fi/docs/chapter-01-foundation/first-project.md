# Ensimmäinen projektisi – käytännön opas

**Luvun navigointi:**
- **📚 Kurssin etusivu**: [AZD aloittelijoille](../../README.md)
- **📖 Nykyinen luku**: Luku 1 – perusteet ja pika-aloitus
- **⬅️ Edellinen**: [Asennus ja määritys](installation.md)
- **➡️ Seuraava**: [Käytä omaa sovellustasi](bring-your-own-app.md)
- **🚀 Seuraava luku**: [Luku 2: Tekoäly ensin -kehitys](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Johdanto

Tervetuloa ensimmäiseen Azure Developer CLI -projektiisi! Otat käyttöön todo-sovelluksen, jossa on React-käyttöliittymä, Node.js-rajapinta ja Azure Cosmos DB. Mallipohjan historiallinen nimi on `todo-nodejs-mongo`; sen nykyinen infrastruktuuri käyttää Cosmos DB:tä NoSQL:lle, joten tutustu ladattuun README-tiedostoon ja `infra/` älä päättele tietokantarajapintaa nimestä.

> Tarkistettu seuraavien perusteella: `azd 1.37.2` ja julkinen mallipohja marraskuussa 2026. Esimerkeissä käytetään Bashia; JSON-tietojen poimintaan tarvitaan lisäksi `jq`. Azure-käyttöönotosta aiheutuu kuluja, eikä sitä suoritettu tämän tarkistuksen aikana.

> **Ilmoitus arkistoidusta mallipohjasta (2026-12-10):** Ulkoiset `todo-*` tietovarastot
> tässä historiallisessa esittelyssä ovat nyt arkistoituja. Niiden riippuvuuksien/ajonaikaisen ympäristön
> yhteensopivuutta ei ole varmennettu tämän kurssin nykyisillä esimerkkitesteillä. Jos haluat tehdä
> ylläpidetyn ensikäyttöönoton, seuraa
> [paikallisen Flask-rajapinnan esittelyä](../../examples/container-app/simple-flask-api/README.md).
> Älä pidä alla olevia vanhemman mallipohjan komentoja nykyisin suositeltuna toimintatapana.

## Oppimistavoitteet

Tämän opastuksen suoritettuasi osaat:
- hallita azd-projektin alustamisen työnkulun mallipohjien avulla
- ymmärtää Azure Developer CLI -projektirakenteen ja määritystiedostot
- ottaa sovelluksen kokonaan käyttöön Azuressa infrastruktuurin valmistelun kanssa
- toteuttaa sovelluspäivityksiä ja uudelleenkäyttöönottoja
- hallita useita kehitys- ja testausympäristöjä
- soveltaa resurssien siivous- ja kustannustenhallintakäytäntöjä

## Oppimistulokset

Opastuksen suoritettuasi osaat:
- alustaa ja määrittää azd-projekteja mallipohjista itsenäisesti
- selata ja muokata azd-projektien rakenteita tehokkaasti
- ottaa täyden pinon sovelluksia käyttöön Azuressa yksittäisillä komennoilla
- ratkaista yleisiä käyttöönotto- ja tunnistautumisongelmia
- hallita useita Azure-ympäristöjä käyttöönoton eri vaiheita varten
- toteuttaa sovelluspäivitysten jatkuvan käyttöönoton työnkulkuja

## Aloittaminen

### Edellytysten tarkistuslista
- ✅ Azure Developer CLI asennettu ([Asennusopas](installation.md))
- ✅ AZD-tunnistautuminen suoritettu komennolla `azd auth login`
- ✅ Git asennettu järjestelmääsi
- ✅ Node.js 22 LTS (tai ladatun mallipohjan edellyttämä tuettu versio)
- ✅ Visual Studio Code (suositellaan)

Suorita ennen jatkamista asennuksen tarkistin tietovaraston juurihakemistosta:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### Tarkista asennus
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Tarkista valinnainen Azure CLI -tunnistautuminen

```bash
az account show
```

### Tarkista Node.js-versio
```bash
node --version
```

## Vaihe 1: Valitse ja alusta mallipohja

Aloitetaan suositulla todo-sovellusmallipohjalla, johon sisältyvät React-käyttöliittymä ja Node.js-rajapinnan taustajärjestelmä.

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

### Mitä juuri tapahtui?
- Mallipohjan koodi ladattiin paikalliseen hakemistoosi
- Luotiin `azure.yaml` tiedosto, jossa määritellään palvelut
- Infrastruktuurikoodi luotiin hakemistoon `infra/` -hakemisto
- Ympäristön määritystiedosto luotiin

## Vaihe 2: Tutustu projektin rakenteeseen

Tarkastellaan, mitä azd loi:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

Sinun pitäisi nähdä:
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

### Tärkeät tiedostot

**azure.yaml** – azd-projektisi ydin:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** – infrastruktuurin määritelmä:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## Vaihe 3: Mukauta projektia (Valinnainen)

Voit mukauttaa sovellusta ennen käyttöönottoa:

### Muokkaa käyttöliittymää
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Tee yksinkertainen muutos:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Määritä ympäristömuuttujat
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

Nämä kaksi mukautettua arvoa osoittavat vain paikallisen tallennuksen. Vakio-mallipohja ei käytä arvoja `WEBSITE_TITLE` tai `API_VERSION`, joten ne eivät muuta sovellusta. Yllä oleva nimenomainen lähdekoodimuutos vaihtaa näytettävän otsikon.

## Vaihe 4: Ota käyttöön Azuressa

Nyt päästään jännittävään vaiheeseen – otetaan kaikki käyttöön Azuressa!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Mitä käyttöönoton aikana tapahtuu?

Työnkulku valmistelee infrastruktuurin ja pakkaa/koodin käyttöönottoa varten. Tarkkaa järjestystä voi mukauttaa asetuksella `workflows.up` tiedostossa `azure.yaml`; tämä mallipohja määrittää ensin valmistelun ja sitten käyttöönoton. Älä oleta kaikkien mallipohjien noudattavan samaa vaiheiden järjestystä.

### Odotettu tulos
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## Vaihe 5: Testaa sovelluksesi

### Avaa sovelluksesi
Napsauta käyttöönoton tulosteessa olevaa URL-osoitetta tai hae se milloin tahansa:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Testaa Todo-sovellus
1. **Lisää tehtävä** – Napsauta ”Add Todo” ja kirjoita tehtävä
2. **Merkitse valmiiksi** – Merkitse valmiit tehtävät valituiksi
3. **Poista tehtäviä** – Poista tehtävät, joita et enää tarvitse

### Seuraa sovellustasi
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Varmista käyttöönotto

Käy tämä nopea tarkistuslista läpi ennen jatkamista ja varmista, että kaikki todella toimii – älä oleta, että ”käyttöönotto onnistui” tarkoittaa ”sovellus toimii”:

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

**Käyttöönotto on varmennettu, kun:**
- ✅ `azd show` näyttää tavoitettavissa olevan päätepisteen URL-osoitteen
- ✅ URL-osoite avautuu selaimessa virheittä
- ✅ Keskeiset ominaisuudet toimivat (lisää/merkitse valmiiksi/poista tehtävä)
- ✅ `azd monitor --logs` näyttää saapuvat pyynnöt ilman odottamattomia virheitä

Jos jokin tarkistus epäonnistuu, siirry kohtaan [Luku 7: Vianmääritys](../chapter-07-troubleshooting/README.md).

## Vaihe 6: Tee muutoksia ja ota uudelleen käyttöön

Tehdään muutos ja katsotaan, miten helposti päivitys onnistuu:

### Muokkaa rajapintaa
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Lisää mukautettu vastausotsake:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Ota käyttöön vain koodimuutokset
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## Vaihe 7: Hallitse useita ympäristöjä

Luo testiympäristö, jossa voit testata muutoksia ennen tuotantoon vientiä:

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

### Ympäristöjen vertailu
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## Vaihe 8: Siivoa resurssit

Kun olet lopettanut kokeilun, siivoa resurssit jatkuvien kulujen välttämiseksi:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Perinteinen sovellus ja tekoälysovellus: sama työnkulku

Otit juuri käyttöön perinteisen verkkosovelluksen. Entä jos haluaisitkin ottaa käyttöön tekoälysovelluksen – esimerkiksi Microsoft Foundry -malleihin perustuvan keskustelusovelluksen?

Hyvä uutinen: **työnkulku on sama.**

| Vaihe | Perinteinen Todo-sovellus | Tekoälypohjainen keskustelusovellus |
|------|-----------------|-------------|
| Alusta (tyhjä hakemisto) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Tunnistaudu | `azd auth login` | `azd auth login` |
| Ota käyttöön | `azd up` | `azd up` |
| Seuraa | `azd monitor` | `azd monitor` |
| Siivoa | `azd down --force --purge` | `azd down --force --purge` |

Elinkaarikomennot ovat samat, mutta edellytykset vaihtelevat. Tekoälymallipohja voi edellyttää mallin käyttöoikeutta, alueellista kiintiötä, tietojen käsittelyä ja lisämäärityksiä. Lue README ennen käyttöönottoa; `azd up` ei voi antaa puuttuvia käyttöoikeuksia tai kiintiötä.

Tämä on azd:n keskeinen periaate: **yksi työnkulku, mikä tahansa kuormitus.** Tässä opastuksessa harjoittelemasi taidot – alustus, käyttöönotto, seuranta, uudelleenkäyttöönotto ja siivous – pätevät yhtä lailla tekoälysovelluksiin ja agentteihin.

---

## Mitä opit

Onnittelut! Olet onnistuneesti:
- ✅ alustanut azd-projektin mallipohjasta
- ✅ tutustunut projektin rakenteeseen ja tärkeisiin tiedostoihin
- ✅ ottanut täyden pinon sovelluksen käyttöön Azuressa
- ✅ muuttanut koodia ja ottanut sen uudelleen käyttöön
- ✅ hallinnut useita ympäristöjä
- ✅ siivonnut resurssit

## 🎯 Taitojen harjoitustehtävät

### Harjoitus 1: Ota käyttöön toinen mallipohja (15 minuuttia)
**Tavoite**: Osoita, että hallitset azd init -komennon ja käyttöönottotyönkulun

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

**Onnistumiskriteerit:**
- [ ] Sovellus otetaan käyttöön virheittä
- [ ] Sovelluksen URL-osoite avautuu selaimessa
- [ ] Sovellus toimii oikein (lisää/poista tehtäviä)
- [ ] Kaikki resurssit on siivottu onnistuneesti

### Harjoitus 2: Mukauta määrityksiä (20 minuuttia)
**Tavoite**: Harjoittele ympäristöarvojen tallentamista paikallisesti sekoittamatta sitä ajonaikaiseen määritykseen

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

**Onnistumiskriteerit:**
- [ ] Mukautettu ympäristö luotu onnistuneesti
- [ ] Ympäristömuuttujat asetettu ja haettavissa
- [ ] `azd env get-value APP_TITLE` tulostaa `My Custom Todo App`
- [ ] Osaat selittää, miksi nämä arvot eivät muuta vakiosovellusta, ellei koodi tai/infrastruktuuri käytä niitä

### Harjoitus 3: Usean ympäristön työnkulku (25 minuuttia)
**Tavoite**: Hallitse ympäristöjen hallinta- ja käyttöönottostrategiat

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

**Onnistumiskriteerit:**
- [ ] Kaksi ympäristöä luotu eri määrityksillä
- [ ] Molemmat ympäristöt otettu käyttöön onnistuneesti
- [ ] Osaat vaihtaa ympäristöjen välillä komennolla `azd env select`
- [ ] Ympäristömuuttujat eroavat ympäristöjen välillä
- [ ] Molemmat ympäristöt siivottu onnistuneesti

## 📊 Edistymisesi

**Käytetty aika**: ~60–90 minuuttia  
**Hankitut taidot**:
- ✅ Mallipohjaisen projektin alustaminen
- ✅ Azure-resurssien valmistelu
- ✅ Sovellusten käyttöönottotyönkulut
- ✅ Ympäristöjen hallinta
- ✅ Määritysten hallinta
- ✅ Resurssien siivous ja kustannusten hallinta

**Seuraava taso**: Olet valmis tutustumaan [Määritysopas](../chapter-03-configuration/configuration.md) ja oppimaan edistyneitä määritysmalleja!

## Yleisten ongelmien vianmääritys

### Tunnistautumisvirheet
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Käyttöönottovirheet
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Resurssien nimiristiriidat
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Portti-/Verkko-ongelmat
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Seuraavat vaiheet

Nyt kun olet saanut ensimmäisen projektisi valmiiksi, tutustu näihin edistyneisiin aiheisiin:

### 1. Mukauta infrastruktuuria
- [Infrastruktuuri koodina](../chapter-04-infrastructure/provisioning.md)
- [Lisää tietokantainfrastruktuuri](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. Ota käyttöön jatkuva integrointi/ja toimitus
- [Käyttöönotto-opas](../chapter-04-infrastructure/deployment-guide.md) – Täydelliset jatkuvan integroinnin/ja toimituksen työnkulut
- [Azure Developer CLI -dokumentaatio](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) – Putken määritys

### 3. Tuotannon parhaat käytännöt
- [Käyttöönotto-opas](../chapter-04-infrastructure/deployment-guide.md) – Tietoturva, suorituskyky ja seuranta

### 4. Tutustu muihin mallipohjiin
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

## Lisäresurssit

### Oppimateriaalit
- [Azure Developer CLI -dokumentaatio](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### Yhteisö ja tuki
- [Azure Developer CLI GitHubissa](https://github.com/Azure/azure-dev)
- [Azure-kehittäjäyhteisö](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow – azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Mallipohjat ja esimerkit
- [Virallinen mallipohjavalikoima](https://azure.github.io/awesome-azd/)
- [Yhteisön mallipohjat](https://github.com/Azure/awesome-azd)
- [Todo-mallipohjan lähdekoodi](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Onnittelut ensimmäisen azd-projektisi valmistumisesta!** Olet nyt valmis rakentamaan ja ottamaan upeita sovelluksia käyttöön Azuressa luottavaisin mielin.

---

**Luvun navigointi:**
- **📚 Kurssin etusivu**: [AZD aloittelijoille](../../README.md)
- **📖 Nykyinen luku**: Luku 1 – perusteet ja pika-aloitus
- **⬅️ Edellinen**: [Asennus ja määritys](installation.md)
- **➡️ Seuraava**: [Käytä omaa sovellustasi](bring-your-own-app.md)
- **🚀 Seuraava luku**: [Luku 2: Tekoäly ensin -kehitys](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->