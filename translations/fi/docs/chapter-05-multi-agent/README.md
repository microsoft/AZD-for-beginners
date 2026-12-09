# Luku 5: Moniagenttiset tekoälyratkaisut

**📚 Kurssi**: [AZD Aloittelijoille](../../README.md) | **⏱️ Kesto**: 2-3 tuntia | **⭐ Vaativuus**: Edistynyt

---

## Yleiskatsaus

Tässä luvussa käsitellään edistyneitä moniagenttiarkkitehtuurimalleja, agenttien orkestrointia sekä tuotantovalmiita tekoälysovelluksia monimutkaisiin tilanteisiin.

> Komentoriviohjeistus tarkistettu julkaistua `azd 1.37.2` viitetta vastaan. Pilvijakelut eivät toteutettu.

## Oppimistavoitteet

Tämän luvun suorittamalla opit:
- Ymmärtämään moniagenttiarkkitehtuurimalleja
- Käyttämään koordinoituja tekoälyagenttijärjestelmiä
- Toteuttamaan agenttien välistä viestintää
- Rakentamaan tuotantovalmiita moniagenttiratkaisuja

---

## 📚 Oppitunnit

| # | Oppitunti | Kuvaus | Aika |
|---|--------|-------------|------|
| 1 | [Moni-agenttijärjestelmän perusteet](multi-agent-basics.md) | Käytännön harjoitus: ota käyttöön toimiva moni-agenttisovellus käyttämällä `azd up` | 45 min |
| 2 | [Koordinointimallit](../chapter-06-pre-deployment/coordination-patterns.md) | Agenttien orkestrointistrategiat (jatkuu luvussa 6) | 30 min |
| 3 | [ARM-mallin käyttöönotto](../../examples/retail-multiagent-arm-template/README.md) | Yhden napsautuksen käyttöönottoesimerkki | 30 min |

> **Aloita oppitunnista 1.** Se on tämän luvun ainoa täysin käytännönläheinen ja otettavissa käyttöön sopiva oppitunti. Oppitunti 2 löytyy luvusta 6 (se liittyy esiasennuksen suunnitteluun), ja [Retail Multi-Agent Solution](../../examples/retail-scenario.md) on arkkitehtuurisuunnitelma – suunnittelun viite, ei yhden käskyn mallipohja.

---

## 🚀 Nopean aloituksen opas

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **Mikä lähestymistapa?** Käytä `azd init --template` aloittaaksesi toimivasta mallista. Käytä `azd ai agent init` vuorovaikutteisesti tai `azd ai agent init --template <path-to-azure.yaml>` nykyisen agenttiprojektin omaksumiseen. Katso [AZD AI CLI -viite](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) versiovaatimuksista ja evaluoinnin siirrosta.

Suorita nämä vaihtoehdot erillisissä tyhjissä kansioissa. GA Foundry -työnkulku vaatii `azd >= 1.37.0`; sen vuorovaikutteinen toiminto ei luo mukautettua Service Bus -putkea koordinointitehtävässä. Paikalliseen testaukseen, koodin käyttöönottoon ja uusien-versus-uudelleenkäytettyjen-projektien siivoukseen noudata [isäntäagentin läpikäyntiä](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Moniagenttinen arkkitehtuuri

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Esitelty ratkaisu: Retail Multi-Agent

Ratkaisu [Retail Multi-Agent Solution](../../examples/retail-scenario.md) esittelee:

- **Asiakasagentti**: Käsittelee käyttäjän vuorovaikutuksia ja mieltymyksiä
- **Varastoagentti**: Hallinnoi varastoa ja tilausten käsittelyä
- **Orkestroija**: Koordinoi agenttien välillä
- **Jaettu muisti**: Agenttien välinen kontekstinhallinta

### Käytetyt palvelut

| Palvelu | Tarkoitus |
|---------|---------|
| Microsoft Foundry Models | Kielen ymmärtäminen |
| Azure AI Search | Tuotekatalogi |
| Cosmos DB | Agentin tila ja muisti |
| Container Apps | Agentin isännöinti |
| Application Insights | Seuranta |

---

## 🔗 Navigointi

| Suunta | Luku |
|-----------|---------|
| **Edellinen** | [Luku 4: Infrastruktuuri](../chapter-04-infrastructure/README.md) |
| **Seuraava** | [Luku 6: Esiasennus](../chapter-06-pre-deployment/README.md) |

---

## 📖 Liittyvät resurssit

- [AI Agents Guide](../chapter-02-ai-development/agents.md)
- [Production AI Practices](../chapter-08-production/production-ai-practices.md)
- [AI Troubleshooting](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->