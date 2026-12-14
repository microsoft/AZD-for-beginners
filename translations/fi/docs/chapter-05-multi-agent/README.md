# Luku 5: Moniagenttiset tekoälyratkaisut

**📚 Kurssi**: [AZD For Beginners](../../README.md) | **⏱Kesto**: 2–3 tuntia | **⭐ Vaativuus**: Edistynyt

---

## Yleiskatsaus

Tässä luvussa käsitellään edistyneitä moniagenttiarkkitehtuurin malleja, agenttien orkestrointia ja tuotantokäyttöönottojen edellyttämää suunnittelutyötä.

> **Tarkistuksen laajuus:** Luvun komentojen ohjeistus tarkistettiin suhteessa `azd 1.37.2`
> marraskuussa. Joulukuun [esimerkin validointi](../../examples/VALIDATION.md)
> käyttää `azd 1.40.2`; vähittäiskaupan mallikutsut eivät todista toimivan moniagenttisovelluksen olemassaoloa.

## Oppimistavoitteet

Tämän luvun suoritettuasi osaat:
- ymmärtää moniagenttiarkkitehtuurin malleja
- ottaa käyttöön koordinoituja tekoälyagenttijärjestelmiä
- toteuttaa agenttien välistä viestintää
- tunnistaa toteutukseen ja käyttöön liittyvät vaatimukset ennen tuotantokäyttöä

---

## 📚 Oppitunnit

| # | Oppitunti | Kuvaus | Aika |
|---|--------|-------------|------|
| 1 | [Moniagenttien perusteet](multi-agent-basics.md) | Käytännön harjoitus: ota käyttöön toimiva moniagenttisovellus käyttäen `azd up` | 45 min |
| 2 | [Koordinointimallit](../chapter-06-pre-deployment/coordination-patterns.md) | Agenttien orkestrointistrategiat (jatkuu luvussa 6) | 30 min |
| 3 | [ARM-mallin käyttöönotto](../../examples/retail-multiagent-arm-template/README.md) | Infrastruktuurin runko ja synteettiset mallintarkistukset; ei agenttisovellusta | Suunnitelmasta riippuva |

> **Aloita oppitunnista 1.** Se on luvun ainoa kokonaan käytännönläheinen, käyttöönotettava oppitunti. Oppitunti 2 on luvussa 6 ((se on yhteinen käyttöönottoa edeltävän suunnittelun kanssa)), ja [Retail Multi-Agent Solution](../../examples/retail-scenario.md) on arkkitehtuurikuvaus – suunnittelun viite, ei yhdellä komennolla käyttöön otettava mallipohja.

---

## 🚀 Pika-aloitus

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **Mikä lähestymistapa?** Käytä `azd init --template` aloittaaksesi toimivasta esimerkistä. Käytä `azd ai agent init` vuorovaikutteisesti tai `azd ai agent init --template <path-to-azure.yaml>` ottaaksesi käyttöön nykyisen agenttiprojektin. Katso [AZD AI CLI -viite](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) versiovaatimukset ja arvioinnin siirtäminen uuteen käytäntöön.

Suorita nämä vaihtoehdot erillisissä tyhjissä kansioissa. GA Foundryn työnkulku edellyttää `azd >= 1.37.0`; sen vuorovaikutteinen työnkulku ei luo koordinointia käsittelevän oppitunnin mukautettua Service Bus -putkea. Noudata paikallista testausta, koodin käyttöönottoa sekä uuden ja uudelleenkäytetyn projektin siivousta varten [isännöityjen agenttien vaiheittaista opasta](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Moniagenttiarkkitehtuuri

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Esittelyratkaisu: Retail Multi-Agent

Seuraava [Retail Multi-Agent Solution](../../examples/retail-scenario.md) esittää
seuraavan arkkitehtuurin; sen paikkamerkkien
säilöt eivät toteuta näitä agentteja:

- **Asiakasagentti**: Käsittelee käyttäjän vuorovaikutuksia ja mieltymyksiä
- **Varastoagentti**: Hallinnoi varastoa ja tilausten käsittelyä
- **Orkestroija**: Koordinoi agenttien välistä toimintaa
- **Jaettu muisti**: Agenttien välisen kontekstin hallinta

### Käytetyt palvelut

| Palvelu | Tarkoitus |
|---------|---------|
| Microsoft Foundry Models | Kielen ymmärtäminen |
| Azure AI Search | Tuoteluettelo |
| Cosmos DB | Agentin tila ja muisti |
| Container Apps | Agenttien isännöinti |
| Application Insights | Valvonta |

---

## 🔗 Siirtyminen

| Suunta | Luku |
|-----------|---------|
| **Edellinen** | [Luku 4: Infrastruktuuri](../chapter-04-infrastructure/README.md) |
| **Seuraava** | [Luku 6: Käyttöönottoa edeltävät valmistelut](../chapter-06-pre-deployment/README.md) |

---

## 📖 Aiheeseen liittyvät resurssit

- [Tekoälyagenttien opas](../chapter-02-ai-development/agents.md)
- [Tekoälyn tuotantokäytännöt](../chapter-08-production/production-ai-practices.md)
- [Tekoälyn vianmääritys](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->