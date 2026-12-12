# Azure OpenAI -chat ilman salasanaa

Tämä välivaiheen esimerkki luo **erillisen Microsoft Foundry -tilin, projektin,
sekä mallin käyttöönoton**, suorittaa sitten koneellasi Python-chat-CLI:n. Se käyttää
Microsoft Entra -kirjautumista ja OpenAI:n **v1 Responses APIa**. Ei API-avainta, salasanaa,
Key Vault -salaisuutta tai isännöityä chat-sovellusta tarvita.

Oletusarvo on `gpt-6.1-sol`, versio `2026-09-29`, `GlobalStandard`, kapasiteetti 10.
Azure-malliluettelo ilmoitti tämän version `GenerallyAvailable` alueella East US 2
10. joulukuuta 2026. Saatavuus ja kiintiöt riippuvat tilauksestasi. Tarkista
nykyinen luettelo ja [mallin elinkaariohjeet](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
ennen käyttöönottoa; älä valitse vanhentuneita tai käytöstä poistettuja versioita.

## Mitä opit

- Ota käyttöön eristetty Foundry-projekti ja malli azd:n avulla/Bicepillä.
- Myönnä kirjautuneelle identiteetille `Cognitive Services OpenAI User` käyttöoikeus.
- Käytä automaattista tunnisteen päivitystä tallentamatta tunnistetietoja sovellukseen.
- Säilytä keskusteluhistoria paikallisesti ja tulkitse käyttöä keksimättä kustannuksia.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Ennakkoedellytykset

Käytä uusinta vakaata versiota [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(versio tarkistettu: **1.40.2**), Azure CLI:tä ja Pythonia. **3.11+**. Tili, joka suorittaa
käyttöönoton, tarvitsee oikeudet luoda Foundry-resursseja, mallien käyttöönottoja ja
roolimäärityksiä. Päättelyssä käytetään kirjautuneen käyttäjän identiteettiä, ei pelkästään resurssien hallintaan liittyviä
käyttöoikeuksia.

```bash
azd auth login
az login
azd version
az version
```

Valitse kullekin työkalulle tarkoitettu tilaus. Älä kopioi tokeneita tai tilin
tietoja lähdekoodiin, kuvakaappauksiin, ongelmaraportteihin tai PR-kuvauksiin.

## Ota käyttöön ja suorita

Alusta esimerkin ympäristö repositorion juurihakemistosta:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

Tarkista resurssi- ja roolimäärittelymuutokset ennen hyväksymistä. Sovelluspalveluita ei ole
kohteessa `azure.yaml`; `azd provision` luo infrastruktuurin.
Projektin nimi on `chat-learning` juuri luodun tilin sisällä.

**Bash:**

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

**PowerShell:**

```powershell
$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT
$env:AZURE_OPENAI_MODEL = azd env get-value AZURE_OPENAI_MODEL
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r src\requirements.txt
python src\chat.py
```

Odotettu tulos: mallin nimi ja tokenraja näkyvät, ja niitä seuraa `You:`.
Pyydä lyhyttä tervehdystä. Onnistunut vastaus sisältää tekstiä ja nollasta poikkeavan tokenmäärän.
SDK käyttää `DefaultAzureCredential` ja päivittää tunnukset automaattisesti.
Paikallinen avaintodennus on poistettu käytöstä tilillä.

Komennot: `stats`, `clear`, ja `quit`/`exit`. `clear` poistaa keskusteluhistorian
mutta säilyttää istunnon käyttömäärät. Pyynnöt asettavat `store=False`; sovellus
säilyttää historiansa vain muistissa. Tämä ei takaa, ettei palveluntarjoajan puolella tapahdu
lokitusta tai tietojen säilyttämistä: tutustu palvelusi tietojenkäsittelykäytäntöihin.

## Määritykset ja kustannukset

| Suoritusajan muuttuja | Merkitys |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Pakollinen HTTPS-resurssin päätepiste ilman API-polkua |
| `AZURE_OPENAI_MODEL` | Käyttöönoton nimi; oletusarvo `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Tulostebudjetti, päättely mukaan lukien; oletusarvo 4096, vaihteluväli 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | Valinnainen USD-hinta 1 000 syötetokenia kohden |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | Valinnainen USD-hinta 1 000 tulostetokenia kohden |

Aseta **molemmat** hinnat tai älä kumpaakaan. Ilman niitä CLI ilmoittaa `not configured`,
ei harhaanjohtavaa nollan dollarin arviota. Hintoja ei koskaan päätellä käyttöönoton
nimestä. Määritetyt arviot eivät huomioi välimuistiin tallennetun syötteen alennuksia tai SKU:n/alueellisia
eroja, uusintayrityksiä tai veroja; tarkista [ajantasaiset hinnat](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

Jos haluat valita toisen tällä hetkellä käytössä olevan mallin, muuta `openAIModelName`, `openAIModelVersion`,
ja `openAICapacity` kohdassa `infra/main.bicep`, tarkista luettelon elinkaari/SKU/kiintiö sekä
ota käyttöön uudelleen. Suorituksenaikainen mallimuuttuja valitsee vain olemassa olevan käyttöönoton.
Esimerkissä lämpötila jätetään tarkoituksella pois, sillä sitä eivät tue kaikki
päättelymallit. Siinä käytetään `max_output_tokens` eikä vanhaa `max_tokens`.

## Tarkistaminen ja vianmääritys

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Nämä ovat simuloituja regressiotestejä, eivät todiste pilvi-inferenssistä. Varmista reaaliaikainen inferenssi
suorittamalla CLI käyttöönoton jälkeen. Testaa kontekstia pyytämällä sitä muistamaan
`cedar`, ja kysymällä sitten, minkä sanan annoit sille. Mallin tarkka sanamuoto vaihtelee.

- **403:** tarkista kirjautuneena oleva vuokraaja ja `Cognitive Services OpenAI User` rooli;
  uusien roolimäärittelyjen päivittyminen voi kestää useita minuutteja.
- **404:** tarkista päätepiste, käyttöönoton nimi, mallin tila ja valittu ympäristö.
- **429:** odota ja tarkista alueellinen kiintiö. Epäonnistuneet vuorot eivät tallennu paikalliseen historiaan.
- **Puutteellinen vastaus:** kasvata tulostokenien budjettia tai tarkista sisältösuodattimet.
- **Pitkä keskustelu:** käytä `clear`; esimerkki ei rajaa kontekstia.

Julkiset päätepisteet ovat käytössä oppimista varten. Lisää sovelluksen todennus ja verkkoyhteyksien
rajoitukset, arviointi, valvonta ja pysyvä tallennus ennen ylläpidetyn palvelun rakentamista.
Tämä projekti ei ota käyttöön agentteja, automaattista vikasietoista siirtymistä eikä tuotantokäyttöön tarvittavaa koventamista.

## Siivous

Tarkista tästä esimerkkihakemistosta tarkat resurssit ennen vahvistamista:

```bash
azd down
```

**Siirto:** aiemmat versiot loivat API-avaimeen perustuvan OpenAI-tilin ja Key
Vaultin. Tämä versio luo erilaisen, salasanattoman tilin/projektitopologian.
Käytä **uutta ympäristöä**, tarkista ja poista sitten erikseen mahdollinen vanha ympäristö;
asteittainen uudelleenasennus ei poista automaattisesti vanhan holvin/salaisuuksia.

[v1-API ja todennus](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [Esimerkkihakemisto](../README.md) · [Kurssin etusivu](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->