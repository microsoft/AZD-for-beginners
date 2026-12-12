# Luku 2: Tekoäly edellä -kehitys

**📚 Kurssi**: [AZD aloittelijoille](../../README.md) | **⏱️ Kesto**: 4–5 tuntia, työpaja mukaan lukien | **⭐ Vaativuus**: Keskitaso

---

## Yleiskatsaus

Tässä luvussa keskitytään tekoälypohjaisten sovellusten käyttöönottoon Azure Developer CLI:n ja Microsoft Foundry -palveluiden avulla. Yksinkertaisista tekoälychat-sovelluksista älykkäisiin työkalujen avulla toimiviin agentteihin.

> **Foundryn GA-päivitys (2026-11-09):** 1.0-paketti on `microsoft.foundry` yleisesti saatavilla [. Käytä](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/); arvioinnit asennetaan edelleen erikseen. `azd >= 1.37.0`Isännöidyn agentin esittely [kattaa paikallisen Agent Inspector -testauksen ja koodin käyttöönoton etäympäristössä. Tämä on dokumentaation katselmointi, ei käyttöönoton reaaliaikainen validointi; valinnaisilla esikatseluominaisuuksilla on edelleen oma tilansa.](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) Esimerkkiaineisto

> **Esimerkkinäyttö (2026-12-10):** Validoitu [azd 1.40.2 -tietue](../../examples/VALIDATION.md)
> sisältää salasanattoman paikallisen chatin CLI-päättelyn. Se ei validoi
> isännöidyn agentin esittelyä, arviointeja tai kattavia ulkoista RAG-tekniikkaa hyödyntäviä/agenttisovelluksia.

## Oppimistavoitteet

Tämän luvun suoritettuasi osaat:
- Ottaa tekoälysovelluksia käyttöön valmiiden AZD-mallien avulla
- Ymmärtää Microsoft Foundry -integraation AZD:n kanssa
- Asentaa GA-paketin ja testata isännöityä agenttia paikallisesti ennen sen lähdekoodin käyttöönottoa Foundryssa
- Tarkastella `azure.yaml`-arviointeja, arviointiaineistoja sekä uuden ja uudelleenkäytetyn projektin siivousta
- Määrittää ja mukauttaa tekoälyagentteja työkalujen avulla
- Ottaa käyttöön RAG- (hakua hyödyntävä generointi) -sovelluksia

---

## 📚 Oppitunnit

| # | Oppitunti | Kuvaus | Aika |
|---|--------|-------------|------|
| 1 | [Microsoft Foundry -integraatio](microsoft-foundry-integration.md) | GA-paketti, isännöidyn agentin paikallisesta pilveen -työnkulku ja arvioinnit | 60 min |
| 2 | [Tekoälyagenttien opas](agents.md) | Ota älykkäitä työkaluja käyttäviä agentteja käyttöön | 45 min |
| 3 | [Tekoälymallin käyttöönotto](ai-model-deployment.md) | Ota tekoälymalleja käyttöön ja määritä niitä | 30 min |
| 4 | [Tekoälytyöpajan laboratorio](ai-workshop-lab.md) | Käytännön harjoitus: tutustu malliin ja suunnittele sen muuntaminen | 2–3 tuntia |

---

## 🚀 Pika-aloitus

Valitse yksi vaihtoehto uudessa tyhjässä hakemistossa. Lopussa oleva `.` alustaa nykyisen hakemiston; muussa tapauksessa AZD voi luoda alihakemiston muuttamatta komentotulkin työhakemistoa.

GA-isännöidyn agentin koodin käyttöönottopolkua varten **aloita**, opastetusta esittelystä [. Se edellyttää AZD-versiota 1.37.0 tai uudempaa, ajantasaista uv-versiota, Python 3.13:a tai uudempaa, Foundry-käyttöoikeuksia ja mallikiintiötä. Alla olevat täydelliset sovellusmallit ovat vaihtoehtoja, eivät tämän esittelyn edellytyksiä.](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)🤖 Suositellut tekoälymallit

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

## Malli

| Kuvaus | Palvelut | azure-search-openai-demo |
|----------|-------------|----------|
| [RAG-chat viittauksineen](https://github.com/Azure-Samples/azure-search-openai-demo) | OpenAI + AI Search | get-started-with-ai-agents |
| [Työkaluja käyttävä tekoälyagentti](https://github.com/Azure-Samples/get-started-with-ai-agents) | AI Agent Service | openai-chat-app-quickstart |
| [Perustason tekoälychat](https://github.com/Azure-Samples/openai-chat-app-quickstart) | OpenAI + Container Apps | 💰 Kustannustietoisuus |

---

## Nämä ovat suuntaa-antavia vaihteluvälejä, eivät tarjouksia tai ylärajoja; mallin käyttömäärät, Searchin

laskentayksiköt, alue ja valinnaiset ominaisuudet voivat nostaa kustannuksia niiden yli. Tarkista valitsemasi esimerkin ajantasaiset hinnoitteluohjeet ennen resurssien käyttöönottoa./Ympäristö

| Arvioitu kuukausikustannus | Kehitys |
|-------------|----------------------|
| Testaus | $80-150 |
| Tuotanto | $150-300 |
| Siivous | $300-3,500+ |

**Tarkista:** ennen vahvistamista: jos Foundry-projekti on luotu uutena, tämä poistaa resurssiryhmän ja kaiken sen sisällön. Jos Foundry-projektia käytetään uudelleen, projekti ja agenttiresurssit säilyvät; poista tarpeettomat resurssit erikseen noudattamalla `azd down` esittelyn siivousohjeita [.](microsoft-foundry-integration.md#7-clean-up-deliberately) 🔗 Siirtyminen

---

## Suunta

| Luku | Edellinen |
|-----------|---------|
| **Luku 1: Perusteet** | [Seuraava](../chapter-01-foundation/README.md) |
| **Luku 3: Määritykset** | [Siirry lukuun](../chapter-03-configuration/README.md) |
| **Luku 8: Tuotantokäytännöt** | [📖 Aiheeseen liittyvät resurssit](../chapter-08-production/README.md) |

---

## Tekoälyn vianmääritys

- [Tekoälyn tuotantokäytännöt](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [Application Insights](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->