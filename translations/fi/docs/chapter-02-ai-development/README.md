# Luku 2: Tekoäly edellä -kehitys

**📚 Kurssi**: [AZD aloittelijoille](../../README.md) | **⏱️ Kesto**: 4–5 tuntia, työpaja mukaan lukien | **⭐ Vaativuus**: Keskitaso

---

## Yleiskatsaus

Tässä luvussa keskitytään tekoälypohjaisten sovellusten käyttöönottoon Azure Developer CLI:n ja Microsoft Foundry -palveluiden avulla. Esimerkkeinä ovat yksinkertaiset tekoälychat-sovellukset ja työkaluja käyttävät älykkäät agentit.

> **Foundryn yleiseen saatavuuteen liittyvä päivitys (2026-11-09):** Koko `microsoft.foundry` 1.0-paketti on [yleisesti saatavilla](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Käytä `azd >= 1.37.0`; arvioinnit asennetaan edelleen erikseen. [Isännöidyn agentin opas](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) käsittelee paikallista testausta Agent Inspectorilla ja koodin käyttöönottoa etänä. Tämä on dokumentaation tarkistus, ei käyttöönoton reaaliaikainen validointi; valinnaisilla esikatselutoiminnoilla on edelleen oma tilansa.

## Oppimistavoitteet

Tämän luvun suoritettuasi osaat:
- ottaa tekoälysovelluksia käyttöön valmiiden AZD-mallien avulla
- ymmärtää Microsoft Foundryn ja AZD:n integroinnin
- asentaa GA-paketin ja testata isännöityä agenttia paikallisesti ennen sen lähdekoodin käyttöönottoa Foundryssa
- Tarkistaa `azure.yaml`, arviointiresurssit sekä uuden ja uudelleenkäytetyn projektin siivouksen
- määrittää ja mukauttaa työkaluja käyttäviä tekoälyagentteja
- ottaa käyttöön RAG- (hakuun perustuvan täydennetyn generoinnin) sovelluksia

---

## 📚 Oppitunnit

| # | Oppitunti | Kuvaus | Aika |
|---|--------|-------------|------|
| 1 | [Microsoft Foundry -integraatio](microsoft-foundry-integration.md) | GA-paketti, isännöidyn agentin paikallisesta pilveen -työnkulku ja arvioinnit | 60 min |
| 2 | [Tekoälyagenttien opas](agents.md) | Ota käyttöön työkaluja käyttäviä älykkäitä agentteja | 45 min |
| 3 | [Tekoälymallin käyttöönotto](ai-model-deployment.md) | Ota käyttöön ja määritä tekoälymalleja | 30 min |
| 4 | [Tekoälytyöpaja](ai-workshop-lab.md) | Käytännön harjoitus: tutustu malliin ja suunnittele sen muuntaminen | 2–3 tuntia |

---

## 🚀 Pika-aloitus

Valitse yksi vaihtoehto uudessa tyhjässä hakemistossa. Lopussa oleva `.` alustaa nykyisen hakemiston; muussa tapauksessa AZD voi luoda alihakemiston muuttamatta komentotulkin työhakemistoa.

Käytä **GA-tasoista isännöidyn agentin koodin käyttöönottopolkua varten**, lähtökohtana [ohjattua opasta](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Se edellyttää AZD-versiota 1.37.0 tai uudempaa, ajantasaista uv-versiota, Python-versiota 3.13 tai uudempaa, Foundry-käyttöoikeuksia ja mallikiintiötä. Alla olevat täydelliset sovellusmallit ovat vaihtoehtoja, eivät oppaan edellytyksiä.

```bash
# Option 1: RAG Chat Application
azd init --template azure-search-openai-demo .
azd up

# Option 2: AI Agents
azd init --template get-started-with-ai-agents .
azd up

# Option 3: Quick Chat App
azd init --template openai-chat-app-quickstart .
azd up
```

---

## 🤖 Esittelyssä olevat tekoälymallit

| Malli | Kuvaus | Palvelut |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG-chat viitteineen | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | Työkaluja käyttävä tekoälyagentti | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Perustason tekoälychat | OpenAI + Container Apps |

---

## 💰 Kustannusten huomioiminen

Nämä ovat suuntaa antavia vaihteluvälejä, eivät tarjouksia tai ylärajoja; mallin liikenne ja Search-/laskentayksiköiden SKU:t, alue ja valinnaiset ominaisuudet voivat nostaa kustannukset niiden yli. Tarkista valitsemasi esimerkin ajantasaiset hinnoitteluohjeet ennen resurssien käyttöönottoa.

| Ympäristö | Arvioitu kuukausikustannus |
|-------------|----------------------|
| Kehitys | $80-150 |
| Esituotanto | $150-300 |
| Tuotanto | $300-3,500+ |

**Siivous:** Tarkista `azd down` ennen vahvistamista: jos Foundry-projekti on luotu uutena, tämä poistaa resurssiryhmän ja kaiken sen sisällön. Jos Foundry-projekti on uudelleenkäytössä, projekti ja agenttiresurssit säilyvät; poista tarpeettomat resurssit erikseen noudattamalla [oppaan siivousohjeita](microsoft-foundry-integration.md#7-clean-up-deliberately) .

---

## 🔗 Siirtyminen

| Suunta | Luku |
|-----------|---------|
| **Edellinen** | [Luku 1: Perusteet](../chapter-01-foundation/README.md) |
| **Seuraava** | [Luku 3: Määritys](../chapter-03-configuration/README.md) |
| **Siirry lukuun** | [Luku 8: Tuotantomallit](../chapter-08-production/README.md) |

---

## 📖 Aiheeseen liittyvät resurssit

- [Tekoälyn vianmääritys](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [Tekoälyn tuotantokäytännöt](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->