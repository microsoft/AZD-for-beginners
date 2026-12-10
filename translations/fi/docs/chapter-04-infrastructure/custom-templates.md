# Oman azd-mallin laatiminen

**Luvun navigointi:**
- **📚 Kurssin etusivu**: [AZD aloittelijoille](../../README.md)
- **📖 Nykyinen luku**: Luku 4 – Infrastruktuuri koodina ja käyttöönotto
- **⬅️ Edellinen**: [Käyttöönotto-opas](deployment-guide.md)
- **🚀 Seuraava luku**: [Luku 5: Moniagenttiratkaisut](../chapter-05-multi-agent/README.md)

> Tarkistettu versiota `azd 1.37.2` (marraskuu 2026). Tämä on **ohje oman mallin laatimiseen osittaisine tiedostoineen**, : tämä ei ole täydellinen malli, vaan sinun on toimitettava sovelluskoodi ja `modules/web.bicep` sen ympäristöineen, rekistereineen, Container App -sovelluksineen ja tulosteineen ennen käyttöönottoa. Tässä tarkistuksessa ei suoritettu Azure-resurssien provisiointia.

## Johdanto

Tähän asti olet *käyttänyt* malleja, joissa on `azd init --template <name>`. Kun projektisi rakenne alkaa kuitenkin miellyttää tiimiäsi – esimerkiksi Container App, Cosmos DB ja sopiva valvonta – haluat ehkä tehdä siitä oman uudelleenkäytettävän mallisi. Malli on yksinkertaisesti Git-repositorio, jonka rakenne on ennakoitavissa ja jota azd osaa lukea. Tässä oppitunnissa näytetään, miten sellainen luodaan alusta alkaen, testataan ja (halutessasi) julkaistaan yhteisön galleriassa.

## Oppimistavoitteet

Tämän oppitunnin päätteeksi osaat:
- Ymmärtää, mikä tekee kansiosta ”azd-mallin”
- Tuntea vaaditut tiedostot ja kansiorakenteen
- Lisätä `azure.yaml` ja `infra/` joita muut voivat käyttää uudelleen
- Testata mallisi paikallisesti ennen jakamista
- Julkaista sen ja (halutessasi) lähettää sen Awesome AZD:hen

## Oppimistulokset

Tämän oppitunnin suoritettuasi osaat:
- Luoda uuden mallirepositorion perusrakenteen
- Parametrisoida infrastruktuurin niin, että se toimii missä tahansa tilauksessa
- Validoida mallin komennoilla `azd init` ja `azd up`
- Lisätä yhteisögallerian vaatimat metatiedot

---

## Mikä malli oikeastaan on?

azd-malli on **Git-repositorio** joka sisältää vähintään seuraavat:

| Tiedosto / kansio | Kuvaus | Pakollinen? |
|---------------|---------|-----------|
| `azure.yaml` | Kuvaa palvelut, isännät ja infrastruktuurin tarjoajan | ✅ Kyllä |
| `infra/` | Bicep- tai Terraform-provisiointimääritykset | Pakollinen tässä nimenomaisessa IaC-esimerkissä; generoidun infrastruktuurin projektit voivat jättää sen pois |
| `src/` (tai koodisi) | Sovelluskoodi, jonka azd ottaa käyttöön | Pakollinen lähdekoodipohjaisille palveluille; kaikissa malleissa ei ole sovelluskoodia |
| `README.md` | Mallin käyttöohjeet | ✅ Erittäin suositeltava |
| `.azdo/` tai `.github/` | CI/CD-putken määritykset | Valinnainen |
| `.devcontainer/` | Toistettava kehitysympäristö | Valinnainen |
| `azure.yaml` `metadata` | Mallin tunnistetiedot/telemetriatiedot | Suositeltava; Git-repositorion julkaiseminen ei edellytä sitä |

Tässä ei ole mitään taianomaista: kun suoritat komennon `azd init --template you/your-repo`, azd kloonaa repositorion ja lukee `azure.yaml`.

---

## Vaihe 1: Luo repositorion perusrakenne

Luo kansiorakenne käsin tai aloita minimaalisesta mallista ja muokkaa sitä:

```bash
mkdir my-azd-template && cd my-azd-template
git init

# Create the standard layout
mkdir -p src infra
```

Tyypillinen valmis rakenne näyttää tältä:

```
my-azd-template/
├── azure.yaml              # ← template definition
├── README.md               # ← how to use it
├── infra/
│   ├── main.bicep          # entry point
│   ├── main.parameters.json
│   └── modules/
│       └── web.bicep
├── src/
│   └── app/                # your application code
└── .github/
    └── workflows/
        └── azure-dev.yml   # optional CI/CD
```

---

## Vaihe 2: Kirjoita `azure.yaml`

Tämä on mallin ydin. Se kertoo azd:lle, mitä otetaan käyttöön ja miten:

```yaml
# azure.yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json
name: my-azd-template
metadata:
  template: my-azd-template@1.0.0   # name@version — used by the gallery and telemetry
infra:
  provider: bicep                   # built-in alternative: terraform
  path: infra
services:
  web:
    project: ./src/app
    language: js                    # js | python | dotnet | java | go
    host: containerapp              # appservice | containerapp | function | aks | staticwebapp
```

> Kenttää `metadata.template` gallerian telemetria käyttää käyttökertojen laskemiseen. Käytä `name@version` käytäntöä.

---

## Vaihe 3: Parametrisoi infrastruktuuri

Tärkein sääntö *uudelleenkäytettävälle* mallille: **älä koskaan kovakoodaa nimiä, alueita tai tilauskohtaisia arvoja.** Käytä parametreja ja resurssitunnistekuviota, jotta sama malli toimii kenen tahansa tilauksessa.

```bicep
// infra/main.bicep
targetScope = 'subscription'

@minLength(1)
@description('Primary location for all resources')
param location string

@minLength(1)
@maxLength(64)
@description('Name of the environment (used to generate resource names)')
param environmentName string

// Generate globally-unique, stable names from the environment + subscription
var resourceToken = uniqueString(subscription().id, environmentName, location)
var tags = { 'azd-env-name': environmentName }

resource rg 'Microsoft.Resources/resourceGroups@2021-04-01' = {
  name: 'rg-${environmentName}'
  location: location
  tags: tags
}

module web 'modules/web.bicep' = {
  name: 'web'
  scope: rg
  params: {
    name: 'app-${resourceToken}'
    location: location
    tags: tags
  }
}

output SERVICE_WEB_ENDPOINT_URL string = web.outputs.uri
```

Mallille sopivan infrastruktuurin luomiseen tarvitaan kaksi asiaa:

1. **`azd-env-name` tunniste** — azd käyttää sitä resurssien seurantaan ja siivoamiseen ympäristökohtaisesti.
2. **`uniqueString(...)` resurssitunniste** — luo vakaan hajautusarvon päätteeksi törmäysten vähentämiseksi; se ei takaa maailmanlaajuista yksilöllisyyttä.

Puuttuvan `modules/web.bicep` on hyväksyttävä `name`, `location`, ja `tags`, luotava Container Apps -ympäristö/rekisteri ja sovellus, merkittävä sovellus tunnisteella `azd-service-name: web`, ja vietävä `uri`. Sen on myös tuotava näkyviin valitun koonti- ja/käyttöönottokulun (tarvitsemat rekisteriarvot `AZURE_CONTAINER_REGISTRY_ENDPOINT` esimerkiksi juurimoduulista). Pelkkä päätepistetuloste ei kytke palveluiden etsintää, sovellusasetuksia tai rekisterin todennusta.

Anna yhteensopiva parametritiedosto, joka lukee azd:n ympäristöstä lisäämät arvot:

Tallenna seuraava nimellä `infra/main.parameters.json`:

```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": { "value": "${AZURE_ENV_NAME}" },
    "location": { "value": "${AZURE_LOCATION}" }
  }
}
```

azd korvaa arvot `${AZURE_ENV_NAME}` ja `${AZURE_LOCATION}` automaattisesti nykyisestä ympäristöstä.

---

## Vaihe 4: Testaa mallisi paikallisesti

Varmista ennen jakamista, että malli toimii puhtaasta alkutilasta.

**Testaa paikallisesta kansiosta** (Git-pushia ei tarvita):

```bash
# From an empty directory, initialize using your local template path
mkdir /tmp/test-run && cd /tmp/test-run
azd init --template /path/to/my-azd-template .

# Provision + deploy end to end
azd auth login
azd up
```

**Testaa sen jälkeen resurssien purkaminen**—hyvä malli siivoaa kaiken kokonaan:

```bash
azd down --force --purge
```

Jos `azd down` jättää resursseja jäljelle, tarkista ympäristön/resurssiryhmän tunnistus, ulkoiset/jaetut resurssit, käyttöoikeudet, lukitukset ja poistamissuojaus. `--purge` ei poista paikallista `.azure/` tilaa.

> **Vinkki:** Kun olet toimittanut kaikki puuttuvat tiedostot, suorita ensin `azd provision --preview` . Tarkista koukut ennen esikatselua, sillä ne voivat suorittaa sivuvaikutuksia aiheuttavia komentoja. Esikatselu ei ole kustannusarvio eikä takuu provisioinnin onnistumisesta.

---

## Vaihe 5: Julkaise malli

Työnnä repositorio GitHubiin (julkisena, jos haluat muiden käyttävän sitä):

```bash
# Return to the SOURCE template folder, not /tmp/test-run.
# Review .gitignore and staged content; never commit .azure/ or secrets.
git add azure.yaml infra src README.md .gitignore
git commit -m "Add reusable azd template"
gh repo create my-azd-template --public --source=. --push
```

Nyt kuka tahansa voi käyttää sitä:

```bash
azd init --template your-github-username/my-azd-template .
```

---

## Vaihe 6 (Valinnainen): Lähetä malli Awesome AZD:hen

Awesome AZD [galleria](https://azure.github.io/awesome-azd/) sisältää yhteisön malleja. Jotta repositoriosi voidaan lisätä galleriaan, siinä tulisi olla:

- ✅ Selkeä `README.md` sekä edellytykset, arkkitehtuurikaavio ja kustannustiedot
- ✅ Toimiva `azure.yaml` ja `metadata.template`
- ✅ Infrastruktuuri, joka provisioituu ongelmitta uudessa tilauksessa
- ✅ `LICENSE` tiedosto
- ✅ (Suositeltava) A `.devcontainer/` yhden napsautuksen Codespaces-käyttöä varten

Lähetä malli avaamalla pull request, joka lisää sen gallerian datatiedostoon. Noudata osallistumisohjetta [Awesome AZD -repositoriossa](https://github.com/Azure/awesome-azd).

---

## Yleiset sudenkuopat

| Sudenkuoppa | Korjaus |
|---------|-----|
| Kovakoodatut resurssien nimet | Käytä `uniqueString()` resurssitunnistetta |
| `azd down` jättää resursseja | Merkitse jokainen resurssi tunnisteella (tai resurssiryhmä) tunnisteella `azd-env-name` |
| Malli toimii sinulla mutta ei muilla | Poista tilaus- ja vuokraajatunnukset sekä oletukset alueesta |
| Tulosteita ei ole kytketty sovellukseen | Sovita `azd-service-name`/`resourceName` käyttöönottoa varten ja yhdistä tulosteet sovellusasetuksiin nimenomaisesti |
| Galleriaan lähetetty malli hylätään | Lisää `README.md`, `LICENSE`, ja `metadata.template` |

---

## Yhteenveto

- Malli on yksinkertaisesti Git-repositorio, jossa on `azure.yaml`, `infra/`ja oma koodisi.
- Parametrisoi kaikki – nimet, alueet ja tunnukset – jotta se toimii kaikkialla.
- Merkitse resurssit aina tunnisteella `azd-env-name` jotta `azd down` toimii.
- Testaa paikallisesti komennolla `azd init --template <local-path>` ennen julkaisua.
- Lisää metatiedot ja README, kun lähetät mallin Awesome AZD:hen.

---

## 🔗 Navigointi

| Suunta | Resurssi |
|-----------|----------|
| **Edellinen** | [Käyttöönotto-opas](deployment-guide.md) |
| **Luvun etusivu** | [Luku 4: Infrastruktuuri koodina](README.md) |
| **Seuraava luku** | [Luku 5: Moniagenttiratkaisut](../chapter-05-multi-agent/README.md) |

## 📖 Aiheeseen liittyvät resurssit

- [Resurssien provisiointi](provisioning.md)
- [Awesome AZD -galleria](https://azure.github.io/awesome-azd/)
- [Virallinen azd-mallien dokumentaatio](https://learn.microsoft.com/azure/developer/azure-developer-cli/make-azd-compatible)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->