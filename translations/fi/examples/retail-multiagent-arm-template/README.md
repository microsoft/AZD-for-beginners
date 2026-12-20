# Vähittäiskaupan moni-agenttinen infrastruktuurin runko

**Kehittynyt arkkitehtuuriesimerkki — ei toimiva moni-agenttisovellus.**

[Kurssin etusivu](../../README.md) ·
[Luku 5](../../docs/chapter-05-multi-agent/README.md) ·
[Arkkitehtuurin suunnitelma](../retail-scenario.md)

## Mitä tämä ottaa käyttöön

Tämä hakemisto sisältää ARM-mallin, parametrit ja Bash-käyttöönotto skriptin.
Ei ole **mitään `azure.yaml`- tai vähittäiskäyttöön tarkoitettua sovelluksen lähdekoodia**.

| Resurssi | Todellinen tila käyttöönoton jälkeen |
|---|---|
| Ensisijainen Azure OpenAI -tili | `chat` käyttöönotto käyttäen `gpt-6.1-sol` versiota `2026-09-29`, `GlobalStandard` |
| Toissijainen OpenAI-tili (valinnainen) | `inventory` käyttöönotto, malli `gpt-5.4-mini` versio `2026-03-17`, `GlobalStandard` |
| Upotustili (valinnainen) | `embedding` käyttöönotto, `text-embedding-3-small` versio `1`, `GlobalStandard`; ei indeksointiputkea |
| Arvioijan OpenAI-tili | `grader` käyttöönotto, malli `gpt-6.1-sol` versio `2026-09-29`, `GlobalStandard`; ei arvioijaa |
| AI Search | Tyhjä palvelu; ei indeksiä eikä asiakirjoja |
| Tallennus | Tyhjä `documents` ja `uploads` blob-säilöt |
| Cosmos DB | Serverless-tili, `chathistory` tietokanta, `conversations` säilö, osioitu avaimella `/userId`, 30 päivän kohteen TTL |
| Container Apps | Reititin ja käyttöliittymä suoritetaan `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` portissa 80 |
| Key Vault (valinnainen) | Tyhjä RBAC-käyttöoikeuksilla varustettu holvi; **ei salaisuuksia eikä roolimäärittelyjä** |
| Application Insights / Log Analytics (valinnainen) | Resurssit ja ympäristön lokien keruu; ei mukautettua sovelluksen instrumentointia, hälytyksiä tai koontinäyttöjä |
| Document Intelligence | S0-tili; ei asiakirjojen käsittelyn työnkulkua |

Legacy Bing Search v7 poistettiin käytöstä 11. elokuuta 2025 eikä sitä ole **otettu käyttöön**.
Korvaavaa web-perustuvaa integrointia ei ole toteutettu.

**Ei sisälly:** asiakas-/varastoagentit, reititin `/chat` API, käyttöliittymän chat UI,
hakukaavan tai ingestiokäsikirjoituksia, Azure Container Registry, yksityiset päätepisteet,
hallitut identiteetit, RBAC-määritykset, automaattinen failover, Front Door, red-team
skanneri, arviointityökalu CLI, autentikointi tai CI/CD.

ARM:n onnistumisviesti vahvistaa vain resurssien käyttöönoton. Se ei takaa
sovelluksen toiminnallisuutta, turvallisuutta, käytettävyyttä tai tuotantovalmiutta.

## Edellytykset ja kustannukset

- Bash (Git Bash/Windowsin WSL) ja
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, saatavilla muodossa `python3`, vain luku -tilassa tehtävää mallin elinkaaren/SKU-/kiintiön
  ennakkotarkistusta varten. Se käyttää vain Pythonin vakiokirjastoa.
- Tilaus, jolla on oikeudet kaikkien lueteltujen resurssien luomiseen.
- Tarkista **kunkin mallin/version/SKU:n saatavuus kullakin valitulla alueella** sekä
  tilauksesi kiintiö. Oletusarvot ovat esimerkkejä, eivät takuita.
  Tutustu [mallien saatavuuteen](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Valitse erillinen resurssiryhmä, jonka voit poistaa testauksen jälkeen.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Oletussijainnit: ensisijainen `eastus2`, toissijainen `westus3`, upotukset `francecentral`;
arvioija käyttää oletusarvoisesti ensisijaista aluetta, ellei `graderLocation` toimiteta.
`--no-multi-region` ohittaa toissijaiset ja upotustilit; se ei ohita
arvioijan tiliä.

Search-palvelusta veloitetaan kun se on käytössä, vaikka se olisi tyhjä. Konttien vähimmäiskopiot,
tallennuksen moninkertaisuus, Cosmos DB -pyynnöt/tallennus, mallin tokenit, Document Intelligence
-kutsut ja lokien vastaanotto/tallennus voivat lisätä kuluja. Ei ole olemassa **kiinteää tai validoitua
kuukausittaista kokonaissummaa**. Arvioi tarkat SKU:t
[Azure-hinnoittelulaskurilla](https://azure.microsoft.com/pricing/calculator/) ja
määritä budjetti ennen käyttöönottoa.

### Käyttöönottotilat

Nämä asetukset koskevat resurssikokoja, **eivät tuotanto- tai SLA-sertifikaatteja**:

| Tila | Chat / mini / embedding / grader kapasiteettiyksiköt | Reitittimen replikaatiot | Frontend-replikaatiot | Hakukerros | Tallennus |
|---|---|---|---|---|---|
| minimaalinen | 10 / 10 / 20 / 5 | 0–3 | 1–2 | perus, 1 replika | Standard_LRS |
| vakio | 20 / 15 / 30 / 15 | 1–3 | 1–2 | vakio, 1 replika | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 2 replikaa | Standard_GRS |

Mallikapasiteettiyksiköt ovat mallikohtaisia/SKU-kohtaisia; älä summioi niitä universaalina TPM
takuuna. Premium ei mahdollista zonivarmennettuja Container Appseja: se vaatii
lisäverkon suunnittelua. Basic Search tukee vektorihaun palvelun rajoitusten puitteissa; se ei ole lähtökohtaisesti ristiriidassa vektorien kanssa.


`GlobalStandard` käsittelyä ei ole rajattu tilisi alueelle. Jos sinulla on
tietojen sijaintia koskevia vaatimuksia, valitse tuettu alueellinen/data-zone-SKU ja päivitä
sekä käyttöönotto että sitä vastaavat ennakkotarkistukset ennen käyttöä.

## 🚀 Pikainen käyttöönotto

Tutustu ensin `azuredeploy.json` ja `azuredeploy.parameters.json`. Alla olevat komennot
**luovat laskutettavia Azure-resursseja**; ne eivät ole offline-tarkistuksia.

Repositorion juuresta:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

Skripti käyttää omaan hakemistoonsa suhteutettuja polkuja ja tarkistaa kirjautumisen/työkalujen/argumentit,
hylkää mallit, joita ei ole lueteltu kyseisellä alueella yleisesti saatavilla oleviksi/SKU:iksi, tarkistaa
mallien yhteenlaskettua kapasiteettia suhteessa käytettävissä olevaan kiintiöön, luo resurssiryhmän, jos
sitä ei ole, validoi käyttöönoton, ottaa resurssit käyttöön ja
näyttää ei-salaiset tulosteet. Ei `jq`, tietojen täyttämistä, salaisuuksien hakua tai
käyttöönoton jälkeistä sovelluksen määritystä ei vaadita eikä tehdä.

Käytä `--subscription "$SUBSCRIPTION_ID"` tilauksen kohdentamiseen muuttamatta
jaettuja Azure CLI:n oletusasetuksia. Suorita vain luku -mallitarkistusta varten
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
Suorita sen offline-regressiot komennolla
`python3 -m unittest discover -s . -p "test_*.py"`.

Skriptin oletuskomentoriviarvot ylikirjoittavat vastaavat arvot
parametritiedostossa. Muokkaa parametritiedostoa asetuksia kuten toissijainen/kolmas
alue; käytä suoraa CLI-käyttöönottoa, jos tarvitset mielivaltaisia parametriylikirjoituksia:

```bash
az group create --name retail-learning-rg --location eastus2
az deployment group create \
  --resource-group retail-learning-rg \
  --name retail-learning \
  --template-file azuredeploy.json \
  --parameters azuredeploy.parameters.json \
  --parameters projectName=retail environmentName=dev \
    deploymentMode=minimal enableMultiRegion=false
```

Provisionointi voi kestää 15–45 minuuttia tai pidempään, ja voi epäonnistua alueellisten määrärajojen tai
mallin elinkaarirajoitusten vuoksi. Älä yritä uudelleen sokeasti: lue epäonnistunut toiminto ensin.

## Konfigurointivaihtoehdot

| Parametri | Oletusarvo mallipohjassa | Merkitys |
|---|---|---|
| `projectName` | Pakollinen (`retail` parametritiedostossa) | 3–10 pienaakkosta/numeroa |
| `location` | Resurssiryhmän sijainti | Ensisijainen alue (`eastus2` parametritiedostossa) |
| `secondaryLocation` | `westus3` | Minimallin tilin alue |
| `tertiaryLocation` | `francecentral` | Upotustilin alue |
| `graderLocation` | Ensisijainen alue | Erillisen arvioijan tilin alue |
| `environmentName` | `dev` | `dev`, `staging`, tai `prod`; vain nimi, ei kovennuksen valitsin |
| `deploymentMode` | `standard` | SKU/kapasiteetin valinta |
| `enableMultiRegion` | `true` | Lisää toissijaiset tilit ja upotustilit |
| `enableMonitoring` | `true` | Lisää Insights/työtilan ja ympäristön lokien keruu |
| `enableSecurity` | `true` | Luo vain tyhjä RBAC-yhteensopiva holvi |

Harhaanjohtava `openAiApiVersion`-parametri poistettiin: dataplane-API-version
ei ohjaa ARM-resurssiversioita tai malliversioita. Mallinimi/-versioparit
ovat `variables.modelDeployments`; tarkista ne yhdessä käyttöönoton SKU:n kanssa.

## Vahvista provisiointi

Käytä käyttöönoton nimeä skriptin tulosteesta tai `az deployment group list`.
Suoran käyttöönoton tapauksessa yllä:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Odotettu: käyttöönoton tila `Succeeded`. Virheen sattuessa tarkista operaation
virhetiedot. Pelkkä resurssilistan tuloste ei ole luotettava provisiointitilan tarkastus.

Testaa paikkamerkki **root**, ei olematonta agenttipäätettä:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Odotettu: HTTP 200 hello-world -sivu, **ei keskusteluvastaus**. HTTP-virhe
ei ole onnistuneen vahvistuksen merkki.

Testataksesi kaikki neljä mallin käyttöönottoa käyttäen **ainoastaan synteettisiä syötteitä** (laskutettavia),
käytä salasanatonta savutestaustyökalua. Kirjautuneella identiteetilläsi on oltava päättely
rooli, kuten **Cognitive Services OpenAI User**, joka on rajattu uusiin tileihin tai
niiden omaan ryhmään. Pelkkä hallintatason käyttöoikeus ei anna mallin
päättelyoikeutta. Mallipohja ei määritä tätä roolia puolestasi.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

Suorita tämä tästä esimerkkihakemistosta sen jälkeen, kun olet tehnyt **usean alueen** käyttöönoton.
Yhden alueen pika-aloitus ohittaa tarkoituksella inventaarion ja upotukset, joten se
ei läpäise tätä neljän käyttöönoton tarkistusta. Määritä `SUBSCRIPTION_ID` ja `RG` yksityisesti;
älä vie niiden arvoja tai käyttöönoton tulostetta versionhallintaan.

Odotettu: valmis keskustelu/inventaario/arvioija tarkistaa positiivisen tokenien käytön ja
kaksi äärellistä, nollasta poikkeavaa 1 536-ulotteista upotusvektoria. Inventaarion tarkistus käyttää
keksittyä tuotetta ja varmistaa sen SKU-tunnuksen. Tarkistin käyttää lyhytikäisiä Entra
tunnuksia muistissa, ei koskaan nouda API-avaimia, kieltäytyy uudelleenohjauksista eikä
tulosta päätepisteitä, resurssitunnisteita, mallitekstiä tai upotusarvoja.

Responses-pyynnöissä asetetaan `store: false`; tämä ei poista käytöstä Azuren sovellettavia
palvelun lokitus- tai väärinkäytösten valvontakäytäntöjä. Azure vastaanottaa synteettiset testi
pyynnöt, ja `GlobalStandard` käsittelyä voi tapahtua tilin alueen ulkopuolella.
Päättelytokenit lasketaan mukaan tulostusrajaan; keskeneräinen vastaus on
epäonnistunut tarkistus, ei onnistunut pelkkä HTTP-testi. Nämä ovat käyttöönoton savutestejä, eivät näyttöä toteutetusta agentista, inventaariointegraatiosta, hakuprosessista,
tai alueiden välisestä vikasietokytkennästä.
.

## 🔧 Käyttöönoton jälkeen: Seuraavat askeleet

Tämä on **kehitysjono**, ei valmis harjoitus:

1. Toteuta todennetut asiakas-/varastoagentit ja reitityssopimus.
2. Toteuta frontend ja varmista sen konfiguraatio.
3. Luo ja täytä hakemisto, jonka ulottuvuus/profiili vastaa upotusmalliasi, ja käsittele dokumenttien virheitä ja päivityksiä.
4. Luo rekisteri ja määritä kuvanvetotunnus/valtuudet.
5. Rakenna ja työnnä todelliset kuvat. Vaihda Container Appin sisääntulon portit ja tarkastusmekanismit
   vastaamaan kyseisiä kuvia ennen testausta; portti 80 kuuluu tällä hetkellä paikkamerkeille.
6. Määritä salaisuudet tai hallinnoidut identiteetit ja rajatut datatasoroolit. Älä
6. Määritä salaisuudet tai hallitut identiteetit ja rajatut data-tason roolit. Älä
   viittaa kuvitteellisiin salaisiin nimiin: tämä malli ei luo sovelluksen salaisuuksia.
7. Instrumentoi sovellukset, määritä hälytykset, testaa virheiden/elinvoimaisuuden palautus ja arvioi
   tulokset edustavan totuuden ja ihmisen tarkastelun perusteella.

Katso [arkkitehtuurisuunnitelma](../retail-scenario.md) suunnittelun rajojen osalta.

## Vianmääritys ja turvallisuusrajat

- **Malli ei ole käytettävissä:** päivitä malli/versio/SKU ja alue yhdessä. Komentosarja
  pysähtyy ennen resurssien luomista, jos elinkaarta, SKU:ta tai kiintiötä ei voida vahvistaa.
  Suorat `az deployment` komennot ohittavat komentosarjan mallin ennakkotarkistuksen.
- **Searchin alueellinen kapasiteettipula:** `InsufficientResourcesAvailable` voi ilmetä jopa
  senkin jälkeen, kun ARM-validointi onnistuu. Tarkista epäonnistuneen käyttöönoton toiminto; mallin
  kiintiötarkistukset eivät varaa Search-kapasiteettia. Käytä hyväksyttyä tuettua aluetta
  tai yritä uudelleen vasta kapasiteetin muututtua ja poista osittain luodut testiresurssit.
- **Valvonta ei ole käytössä:** ympäristön lokikohde on `none`, ei
  virheellinen tyhjä Log Analytics -määritys.
- **Vain paikkamerkkejä:** `/chat`, agenttien arviointia ja tiedostojen sisäänlukua ei ole käytettävissä.
- **Verkko/identiteetti:** julkiset päätepisteet ja paikallinen todennus ovat käytössä.
  Pelkkä Key Vault RBAC:n käyttöönotto ei luo roolimäärityksiä tai identiteettejä.
- **Tuotanto:** lisää todennus, rajatut identiteetit, salaisuuksien hallinta,
  tarvittaessa yksityinen verkkoyhteys, käytettävyysratkaisu ja toimintatestit.
  Usean alueen mallikohtaiset tilit eivät yksinään tarjoa vikasietoisuutta.

## Siivous

Tässä ei ole AZD-projektia; `azd down` ei ole siivouskomento.
Tarkistettuasi, että ryhmä sisältää vain oppimateriaalisi:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Odotettu tila poiston jälkeen: `false`. Key Vaultin ja Cognitive Servicesin
pehmeästi poistetut resurssit voivat säilyttää nimet; puhdistus vaatii asianmukaiset oikeudet.
Tarkista Käyttökustannusten hallinta viiveellisten käytön veloitusten varalta.

[Ilmoita ongelmasta](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->