# 1. Valitse malli

> [!TIP]
> **Tämän moduulin päätteeksi osaat:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. Vertauskuva rakentamiseen

Modernin, yrityskäyttöön valmiin tekoälysovelluksen rakentaminen _alusta alkaen_ voi tuntua vaativalta. Se muistuttaa hieman uuden kodin rakentamista yksin tiili kerrallaan. Kyllä, se onnistuu! Mutta se ei ole tehokkain tapa saavuttaa haluttu lopputulos! 

Sen sijaan aloitamme usein olemassa olevasta _suunnitelmasta_, ja mukautamme sitä arkkitehdin kanssa vastaamaan omia tarpeitamme. Juuri näin kannattaa toimia myös älykkäitä sovelluksia rakennettaessa. Etsi ensin ongelmaasi sopiva hyvä arkkitehtuurimalli. Työskentele sitten ratkaisuarkkitehdin kanssa ja mukauta sekä kehitä ratkaisu omaan käyttötapaukseesi sopivaksi.

Mutta mistä näitä suunnitelmia löytyy? Entä miten löydämme arkkitehdin, joka opettaa meitä mukauttamaan ja ottamaan nämä suunnitelmat käyttöön itse? Tässä työpajassa vastaamme näihin kysymyksiin esittelemällä kolme teknologiaa:

1. [Azure Developer CLI](https://aka.ms/azd) – avoimen lähdekoodin työkalu, joka nopeuttaa kehittäjän matkaa paikallisesta kehityksestä (koontiin) pilveen käyttöönottoon (julkaisuun).
1. [Microsoft Foundry Templates](https://ai.azure.com/templates) – standardoituja avoimen lähdekoodin tietovarastoja, jotka sisältävät esimerkkikoodia sekä infrastruktuuri- ja määritystiedostoja tekoälyratkaisun arkkitehtuurin käyttöönottoon.
1. [GitHub Copilot Agent Mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) – Azure-tietämykseen perustuva koodausagentti, joka auttaa navigoimaan koodikannassa ja tekemään muutoksia luonnollisella kielellä.

Näiden työkalujen avulla voimme nyt _etsiä_ sopivan mallin, _ottaa_ sen käyttöön ja varmistaa, että se toimii, sekä _mukauttaa_ sen omiin käyttötapauksiimme sopivaksi. Tutustutaan näihin ja opitaan, miten ne toimivat.


---

## 2. Azure Developer CLI

on [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (eli `azd`) on avoimen lähdekoodin komentorivityökalu, joka voi nopeuttaa koodista pilveen -matkaasi kehittäjäystävällisillä komennoilla, jotka toimivat yhdenmukaisesti eri IDE-ympäristöissä (kehitys-) ja CI-/CD- (DevOps-) ympäristöissä.

Sen `azd`avulla käyttöönotto voi olla niinkin yksinkertaista kuin:

- `azd init` – alustaa uuden tekoälyprojektin olemassa olevasta AZD-mallista.
- `azd up` – valmistelee infrastruktuurin ja ottaa sovelluksen käyttöön yhdellä vaiheella.
- `azd monitor` – tarjoaa käyttöönotetun sovelluksen reaaliaikaisen valvonnan ja diagnostiikan.
- `azd pipeline config` – määrittää CI-/CD-putket Azureen käyttöönoton automatisointia varten.

**🎯 | HARJOITUS**: <br/> Tutustu `azd` komentorivityökaluun nykyisessä työpajaympäristössäsi. Se voi olla GitHub Codespaces, dev-kontti tai paikallinen klooni, johon tarvittavat edellytykset on asennettu. Aloita kirjoittamalla tämä komento nähdäksesi, mitä työkalulla voi tehdä:

```bash title="" linenums="0"
azd help
```

![Flow](../../../../../translated_images/fi/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. AZD-malli

Jotta `azd` voi tehdä tämän, sen on tiedettävä, mitä infrastruktuuria valmistellaan, mitä määritysasetuksia käytetään ja mikä sovellus otetaan käyttöön. Tässä [AZD-mallit](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp) tulevat mukaan. 

AZD-mallit ovat avoimen lähdekoodin tietovarastoja, joissa yhdistyvät esimerkkikoodi sekä ratkaisuarkkitehtuurin käyttöönottoon tarvittavat infrastruktuuri- ja määritystiedostot.
Käyttämällä _infrastruktuuria koodina_ ((IaC)) mallien resurssimääritykset ja määritysasetukset voidaan versioida (aivan kuten sovelluksen lähdekoodi) – näin projektin käyttäjät saavat käyttöönsä uudelleenkäytettäviä ja yhdenmukaisia työnkulkuja.

Kun luot AZD-mallin tai käytät sitä uudelleen _omaan_ käyttötapaukseesi, pohdi seuraavia kysymyksiä:

1. Mitä olet rakentamassa? → Löytyykö tähän käyttötapaukseen sopivaa mallia, jossa on aloituskoodi?
1. Miten ratkaisusi arkkitehtuuri on suunniteltu? → Löytyykö mallista tarvittavat resurssit?
1. Miten ratkaisusi otetaan käyttöön? → Mieti `azd deploy` käyttöönottoa edeltäviä/ja sen jälkeisiä käsittelykoukkuja!
1. Miten voit optimoida sitä lisää? → Mieti sisäänrakennettua valvontaa ja automatisointiputkia!

**🎯 | HARJOITUS**: <br/> 
Käy [Awesome AZD](https://azure.github.io/awesome-azd/) -galleriassa ja tutustu suodattimien avulla yli 250 saatavilla olevaan malliin. Etsi niistä käyttötapaukseesi sopiva malli _omaan_ tilanteeseesi.

![Code](../../../../../translated_images/fi/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. Tekoälysovellusmallit

Tekoälypohjaisia sovelluksia varten Microsoft tarjoaa erikoistuneita malleja, joissa on mukana **Microsoft Foundry** ja **Foundry Agents**. Nämä mallit nopeuttavat älykkäiden, tuotantokäyttöön valmiiden sovellusten rakentamista.

### Microsoft Foundry- ja Foundry Agents -mallit

Valitse alta malli käyttöönottoa varten. Jokainen malli on saatavilla [Awesome AZD](https://azure.github.io/awesome-azd/) -galleriassa, ja sen voi alustaa yhdellä komennolla.

| Malli | Kuvaus | Käyttöönottokomento |
|----------|-------------|----------------|
| **[Tekoälychat RAG-toiminnolla](https://github.com/Azure-Samples/azure-search-openai-demo)** | Hakuun perustuva chat-sovellus | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[Aloita tekoälyagenttien käyttö](https://github.com/Azure-Samples/get-started-with-ai-agents)** | Agenttipohjainen chat-sovellus, jota käytetään koko työpajassa | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[Aloita tekoälychatin käyttö](https://github.com/Azure-Samples/get-started-with-ai-chat)** | Aloittelijoille tarkoitettu tekoälychat-sovellus | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

Nämä ovat vaihtoehtoja: alusta **yksi** malli omaan tyhjään hakemistoonsa. Lopussa oleva `.` määrittää kyseisen hakemiston; jos se jätetään pois nykyisissä AZD-versioissa, malli luo oman nimensä mukaisen alihakemiston. Alustus lataa projektin; `azd up` suorittaa maksullisen käyttöönoton, kun olet tarkistanut edellytykset, resurssit, alueiden tuen ja kiintiöt.

### Pika-aloitus

1. **Selaa malleja**: Siirry osoitteeseen [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) ja suodata `AI`, `Agents`, tai `Microsoft Foundry`
2. **Valitse malli**: Valitse käyttötapaukseesi sopiva malli
3. **Alusta**: Suorita valitsemasi mallin `azd init` komento
4. **Ota käyttöön**: Suorita `azd up` infrastruktuurin valmistelua ja käyttöönottoa varten

**🎯 | HARJOITUS**: <br/>
Valitse yllä olevista malleista käyttötapaukseesi sopiva:

- **Työpajan jatkaminen?** → Valitse **Aloita tekoälyagenttien käyttö**
- **Hakuun perustuvan chatin rakentaminen?** → Tutustu malliin **Tekoälychat RAG-toiminnolla** erikseen
- **Tarvitsetko toisenlaisen arkkitehtuurin??** → Etsi malli galleriasta ja tarkista sen varsinainen tietovarasto, toteutuksen tila ja edellytykset

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **Tutustu muihin malleihin**
> Yli [Awesome AZD -galleria](https://azure.github.io/awesome-azd/) sisältää yli 250 mallia. Etsi suodattimien avulla malleja, jotka vastaavat juuri sinun kieliä, kehystä ja Azure-palveluita koskevia vaatimuksiasi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->