# Luku 8: Tuotanto- ja yritysmallit

**📚 Kurssi**: [AZD For Beginners](../../README.md) | **⏱Kesto**: 2–3 tuntia | **⭐ Vaativuus**: Edistynyt

---

## Yleiskatsaus

Tässä luvussa käsitellään yrityskäyttöön soveltuvia käyttöönottomalleja, tietoturvan vahvistamista, valvontaa ja tuotantokäytön tekoälykuormien kustannusten optimointia.

Tämä on arkkitehtuuriviite, ei täydellinen käyttöönotettava tuotantomalli. Esimerkeistä puuttuu integraatiotietoja, jotka sinun on lisättävä ja testattava omassa sovelluksessasi. Tarkistuslistan lukeminen ei takaa valmiutta tuotantokäyttöön.

> **Foundryn GA-päivitys (2026-11-09):** Käytä `azd >= 1.37.0` ja yleisesti saatavilla olevaa `microsoft.foundry` 1.0-pakettia Foundry-työnkulkuun; arvioinnit asennetaan erikseen. Katso [julkaisun laajuus ja siirtyminen](production-ai-practices.md#recent-release-changes-and-fixes) sekä [todennettu pipeline-esimerkki](production-ai-practices.md#cicd-pipeline-configuration). Tämä on dokumentaation tarkistus, ei käynnissä olevan käyttöönoton validointi eikä kaikkien valinnaisten esikatseluominaisuuksien yleisen saatavuuden vahvistus.

> **Esimerkkinäyttö (2026-12-10):** Katso [azd 1.40.2:n validointitietue](../../examples/VALIDATION.md)
> yksittäisten käynnissä olevan sovelluksen tarkistusten ja jäljellä olevien puutteiden osalta. Nämä tarkistukset eivät
> osoita tuotantovalmiutta, häiriönsietokykyä tai tässä kuvattujen mallien käyttöönottoa.

## Oppimistavoitteet

Tämän luvun suoritettuasi osaat:
- ottaa käyttöön usean alueen häiriönsietokykyisiä sovelluksia
- toteuttaa yritystason tietoturvamalleja
- määrittää kattavan valvonnan
- optimoida kustannuksia suuressa mittakaavassa
- CI/CD-putket AZD:n avulla

---

## 📚 Oppitunnit

| # | Oppitunti | Kuvaus | Aika |
|---|--------|-------------|------|
| 1 | [Tekoälyn tuotantokäytännöt](production-ai-practices.md) | Yritystason käyttöönottomallit | 90 min |

---

## 🚀 Tuotantokäytön tarkistuslista

- [ ] Usean alueen käyttöönotto häiriönsietokyvyn varmistamiseksi
- [ ] Hallittu identiteetti todennukseen (ei avaimia)
- [ ] Application Insights valvontaan
- [ ] Kustannusbudjetit ja hälytykset määritetty
- [ ] Tietoturvatarkistus käytössä
- [ ] CI/CD-putkien integrointi
- [ ] Katastrofista palautumisen suunnitelma

---

## 🏗️ Arkkitehtuurimallit

### Malli 1: Tekoälyn mikropalvelut

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### Malli 2: Tapahtumapohjainen tekoäly

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 Tietoturvan parhaat käytännöt

```bicep
// Illustrative properties from different resources, NOT a standalone Bicep file.
// Attach identity to the application host:
identity: {
  type: 'SystemAssigned'
}

// AI account properties (also require private endpoints, DNS and app connectivity):
properties: {
  publicNetworkAccess: 'Disabled'
  networkAcls: {
    defaultAction: 'Deny'
  }
}
```

---

## 💰 Kustannusten optimointi

| Strategia | Keskeinen rajoite |
|----------|---------|
| Skaalaa nollaan (Container Apps) | Edellyttää soveltuvaa käynnistintä; muista palveluista aiheutuu silti kustannuksia |
| Käytä kehitysympäristössä kulutukseen perustuvia tasoja | Vertaa valittujen palveluiden hinnoittelua ja kuormitusta |
| Ajastettu skaalaus | Skaalaa tuetun infrastruktuurin/automaatiolla |
| Varaussopimukset/varattu kapasiteetti | Vain tuen piirissä olevissa tilanteissa; sitoumukset voivat kasvattaa käyttämättömyyden kustannuksia |

Käytä [täydellistä budjettiresurssimallia](production-ai-practices.md#2-cost-monitoring-and-budgets) ja anna kelvollinen aloituspäivä, laskutuslaajuus, vastaanottajat ja tarvittavat käyttöoikeudet. Budjetti lähettää hälytyksiä, mutta ei rajoita kulutusta. Säästöt riippuvat mitatusta käyttöasteesta, eikä niitä voida taata prosentteina.

---

## 📊 Valvonnan määritys

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 Siirtyminen

| Suunta | Luku |
|-----------|---------|
| **Edellinen** | [Luku 7: Vianmääritys](../chapter-07-troubleshooting/README.md) |
| **Kurssi suoritettu** | [Kurssin etusivu](../../README.md) |

---

## 📖 Aiheeseen liittyviä resursseja

- [Tekoälyagenttien opas](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [Moniagenttiratkaisut](../chapter-05-multi-agent/README.md)
- [Mikropalveluesimerkki](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->