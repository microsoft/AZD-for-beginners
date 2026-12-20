# Luku 6: Käyttöönottoa edeltävä suunnittelu ja validointi

**📚 Kurssi**: [AZD aloittelijoille](../../README.md) | **⏱Kesto**: 2–4 tuntia lukemista; lisäksi aikaa mukautettuihin harjoituksiin | **⭐ Vaativuus**: Keskitaso–edistynyt

---

## Yleiskatsaus

Tässä luvussa käsitellään olennaisia suunnittelu- ja validointivaiheita ennen sovelluksen käyttöönottoa. Opi välttämään kalliit virheet asianmukaisella kapasiteettisuunnittelulla, SKU-valinnalla ja käyttöönottoa edeltävillä tarkistuksilla.

> **Katselmoinnin laajuus:** Luvun komentojen ohjeistus tarkistettiin seuraavia vasten `azd 1.37.2`
> marraskuussa. Erillinen [joulukuun esimerkkien validointi](../../examples/VALIDATION.md)
> käyttää `azd 1.40.2` ja osoittaa, etteivät esikatselut ja kiintiöt ole kapasiteetti
> varauksia. Pidemmät oppituntikatkelmat eivät ole kokonaisia käyttöönottoprojekteja.

## Oppimistavoitteet

Tämän luvun suoritettuasi osaat:
- Suorittaa käyttöönottoa edeltävät tarkistukset ennen käyttöönottoa
- Suunnitella kapasiteettia ja arvioida resurssitarpeita
- Valita sopivat SKU:t kustannusten optimoimiseksi
- Määrittää Application Insightsin valvontaa varten
- Ymmärtää usean agentin koordinointimallit ja niiden käyttöönottoa koskevat vaatimukset

---

## 📚 Oppitunnit

| # | Oppitunti | Kuvaus | Aika |
|---|--------|-------------|------|
| 1 | [Käyttöönottoa edeltävät tarkistukset](preflight-checks.md) | Vahvista määritykset ennen käyttöönottoa | 15 min |
| 2 | [Kapasiteettisuunnittelu](capacity-planning.md) | Arvioi resurssitarpeet | 20 min |
| 3 | [SKU:n valinta](sku-selection.md) | Valitse sopivat hinnoittelutasot | 15 min |
| 4 | [Application Insights](application-insights.md) | Määritä valvonta | 20 min |
| 5 | [Koordinointimallit](coordination-patterns.md) | Edistynyt usean agentin orkestroinnin suunnittelu | 60–75 min |

---

## 🚀 Pika-aloitus

```bash
# Check subscription quotas
az vm list-usage --location eastus --output table

# Preview infrastructure changes (inspect template hooks before running)
azd provision --preview

# Validate Bicep syntax
az bicep build --file infra/main.bicep

# Check environment configuration
azd env get-values
```

---

## ☑️ Käyttöönottoa edeltävä tarkistuslista

### Ennen käyttöönottoa `azd provision`

- [ ] Alueen kiintiö vahvistettu
- [ ] SKU:t valittu asianmukaisesti
- [ ] Kustannusarvio tarkistettu
- [ ] Nimeämiskäytäntö yhdenmukainen
- [ ] Tietoturva/RBAC määritetty

### Ennen käyttöönottoa `azd deploy`

- [ ] Ympäristömuuttujat asetettu
- [ ] Salaisuudet Key Vaultissa
- [ ] Yhteysmerkkijonot vahvistettu
- [ ] Kuntotarkistukset määritetty

---

## 💰 SKU:n valintaopas

| Työkuorma | Kehitys | Tuotanto |
|----------|-------------|------------|
| Container Apps | Kulutuksen mukaan | Kulutuksen mukaan tai erillinen työkuormaprofiili mitatun kuormituksen perusteella |
| App Service | B1/B2 | P1v3 tai uudempi |
| Azure OpenAI -mallit | Tuettu käytön mukaan laskutettava käyttöönottotyyppi | Käytön mukaan laskutettava tai varattu läpimenokapasiteetti; malli/riippuu alueesta |
| AI Search | Maksuton/Basic rajoitusten puitteissa | Basic- tai Standard-taso indeksin, replikoiden ja kyselykuorman mukaan mitoitettuna |

---

## 🔗 Siirtyminen

| Suunta | Luku |
|-----------|---------|
| **Edellinen** | [Luku 5: Useita agentteja](../chapter-05-multi-agent/README.md) |
| **Seuraava** | [Luku 7: Vianmääritys](../chapter-07-troubleshooting/README.md) |

---

## 📖 Aiheeseen liittyvät resurssit

- [Määritysopas](../chapter-03-configuration/configuration.md)
- [Käyttöönotto-opas](../chapter-04-infrastructure/deployment-guide.md)
- [Yleiset ongelmat](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->