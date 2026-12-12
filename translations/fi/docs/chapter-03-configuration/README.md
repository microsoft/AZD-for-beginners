# Luku 3: Määritys ja todennus

**📚 Kurssi**: [AZD for Beginners](../../README.md) | **⏱️ Kesto**: 90–150 minuuttia, sisältäen integraatioharjoituksen | **⭐ Vaativuus**: Keskitaso

---

## Yleiskatsaus

Tässä luvussa käsitellään ympäristön määritystä, todennusmalleja ja Azure Developer CLI -käyttöönottojen tietoturvan parhaita käytäntöjä.

> **Tarkastelun laajuus:** Luvun komennot tarkistettiin suhteessa `azd 1.37.2` marraskuussa.
> Erillinen [joulukuun esimerkkien validointi](../../examples/VALIDATION.md) käyttää
> `azd 1.40.2` ja sisältää valikoituja Azure-ympäristössä tehtäviä tarkistuksia, ei jokaista oppitunnin osaa.

## Oppimistavoitteet

Tämän luvun suoritettuasi osaat:
- Hallitse AZD-määrityshierarkiaa
- Hallitse useita ympäristöjä (kehitys, staging, tuotanto)
- Ota käyttöön suojattu todennus hallituilla identiteeteillä
- Määritä ympäristökohtaiset asetukset

---

## 📚 Oppitunnit

| # | Oppitunti | Kuvaus | Aika |
|---|--------|-------------|------|
| 1 | [Määritysopas](configuration.md) | Ympäristöjen käyttöönotto ja hallinta | 30 min |
| 2 | [Todennus ja tietoturva](authsecurity.md) | Hallittujen identiteettien ja RBAC:n mallit | 30 min |

---

## 🚀 Pika-aloitus

Suorita komento **jo alustetun azd-sovelluksen juuresta**, älä kurssin tietovarastosta. Käytä käyttämättömiä ympäristönimiä, jos nämä nimet ovat jo käytössä.

```bash
# Create multiple environments
azd env new dev
azd env new staging
azd env new prod

# Switch environments
azd env select prod

# Set environment variables
azd env set AZURE_LOCATION eastus
azd env set SKU_NAME P1v3

# View configuration
azd env get-values
```

`SKU_NAME` on havainnollistava: se vaikuttaa infrastruktuuriin vain, jos mallisi käyttää sitä nimenomaisesti. Tavalliset `azd env set` arvot tallennetaan paikallisesti selkokielisinä; ne eivät ole turvallinen salaisuuksien tallennuspaikka.

---

## 🔧 Määrityshierarkia

Pidä kolme erillistä määrityspintaa erillään: yleiset asetukset (`azd config`), projektin rakenne (`azure.yaml`), ja ympäristökohtaiset arvot (`azd env`). Liput ohittavat vain ne asetukset, joita ne todella tukevat; mielivaltaisia ympäristömuuttujia ei voi siirtää yleisesti `azure.yaml` tai Bicepiin.

---

## 🔐 Tietoturvan parhaat käytännöt

```bash
# Runtime managed identity must be enabled in infrastructure and granted RBAC.
# To authenticate azd itself on an Azure host with an assigned identity:
# azd auth login --managed-identity

# Check AZD authentication status
azd auth login --check-status

# Optional: verify Azure CLI context if you plan to run az commands
az account show

# Re-authenticate if needed
azd auth login

# Optional: refresh Azure CLI authentication for az commands
az login
```

---

## 🔗 Siirtyminen

| Suunta | Luku |
|-----------|---------|
| **Edellinen** | [Luku 2: Tekoälykehitys](../chapter-02-ai-development/README.md) |
| **Seuraava** | [Luku 4: Infrastruktuuri](../chapter-04-infrastructure/README.md) |

---

## 📖 Aiheeseen liittyviä resursseja

- [Käyttöönottoa edeltävät tarkistukset](../chapter-06-pre-deployment/README.md)
- [Vianmääritys](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->