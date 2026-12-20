# Luku 7: Vianmääritys ja virheenkorjaus

**📚 Kurssi**: [AZD aloittelijoille](../../README.md) | **⏱Kesto**: 1–1,5 tuntia | **⭐ Vaativuus**: Keskitaso

---

## Yleiskatsaus

Tämä luku auttaa diagnosoimaan ja ratkaisemaan yleisiä ongelmia Azure Developer CLI:tä käytettäessä. Aiheita ovat esimerkiksi käyttöönoton epäonnistumiset ja tekoälyyn liittyvät ongelmat.

> **Tarkistuksen laajuus:** Luvun komento-ohjeet tarkistettiin vertaamalla niitä komentoon `azd 1.37.2`
> marraskuussa. Erillinen [joulukuun esimerkkien validointi](../../examples/VALIDATION.md)
> käyttää `azd 1.40.2` ja kirjaa todelliset palveluvirheet ja rajat.
> Korvaa esimerkkien resurssien nimet ja tunnukset; älä koskaan julkaise suojaamattomia yksityisiä diagnostiikkatietoja.

## Oppimistavoitteet

Tämän luvun suoritettuasi osaat:
- diagnosoida AZD-käyttöönottojen yleisiä epäonnistumisia
- selvittää todennukseen ja käyttöoikeuksiin liittyviä ongelmia
- ratkaista tekoälypalvelujen yhteysongelmia
- käyttää Azure-portaalia ja CLI:tä vianmääritykseen

---

## 📚 Oppitunnit

| # | Oppitunti | Kuvaus | Aika |
|---|--------|-------------|------|
| 1 | [Yleiset ongelmat](common-issues.md) | Usein esiintyvät ongelmat | 30 min |
| 2 | [Virheenkorjausopas](debugging.md) | Vaiheittaiset virheenkorjausstrategiat | 45 min |
| 3 | [Tekoälyn vianmääritys](ai-troubleshooting.md) | Tekoälyyn liittyvät ongelmat | 30 min |

---

## 🚨 Pikakorjaukset

### Todennusongelmat
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### Resurssien provisioinnin epäonnistumiset
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### Resurssiristiriidat
Tarkista ensin olemassa oleva resurssi ja käyttöönoton virheet. Älä poista jaettua tai tuotantoympäristöä nimiristiriidan ratkaisemiseksi. Jos kyseessä on **uusi kertakäyttöinen ympäristö**, käytä yksilöllistä nimeä:

```bash
azd env new different-name
azd up
```

### Kiintiö ylitetty
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

Muuttaminen `AZURE_LOCATION` ei siirrä olemassa olevia resursseja ja voi aiheuttaa sijaintiristiriitoja uudelleenkäyttöönotossa.

---

## 📋 Virhekoodien viite

| Virhe | Syy | Ratkaisu |
|-------|-------|----------|
| `AuthenticationError` | Ei kirjautunut sisään | `azd auth login` |
| `ResourceNotFound` | Resurssi puuttuu | Tarkista resurssien nimet |
| `QuotaExceeded` | Tilausrajoitukset | Pyydä kiintiön korotusta |
| `InvalidTemplate` | Bicep-syntaksivirhe | `az bicep build` |
| `Conflict` | Resurssi on jo olemassa | Käytä uutta nimeä tai poista resurssi |
| `Forbidden` | Riittämättömät käyttöoikeudet | Tarkista RBAC-roolit |

---

## 🔄 Nollaus ja palautus

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

Täysi nollaus poistaa tietoja ja voi muuttaa päätepisteitä. Tee ensin varmuuskopio ja tarkista vuorovaikutteiset poistokehotteet. `--force --purge` soveltuu vain kertakäyttöisiin ympäristöihin, kun tarkoituksena on tehdä peruuttamaton poisto.

---

## 🔗 Navigointi

| Suunta | Luku |
|-----------|---------|
| **Edellinen** | [Luku 6: Ennen käyttöönottoa](../chapter-06-pre-deployment/README.md) |
| **Seuraava** | [Luku 8: Tuotanto](../chapter-08-production/README.md) |

---

## 📖 Aiheeseen liittyviä resursseja

- [Käyttöönottoa edeltävät tarkistukset](../chapter-06-pre-deployment/preflight-checks.md)
- [Määritysopas](../chapter-03-configuration/configuration.md)
- [AZD:n GitHub-ongelmat](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->