# Luku 4: Infrastruktuuri koodina ja käyttöönotto

**📚 Kurssi**: [AZD For Beginners](../../README.md) | **⏱️ Kesto**: 2–3 tuntia lukemista; varaa lisäaikaa käyttöönottotehtäviin | **⭐ Vaativuus**: Keskitaso

---

## Yleiskatsaus

Tässä luvussa käsitellään infrastruktuuria koodina (IaC) -malleja Bicep-mallipohjilla, resurssien provisiointia ja käyttöönottostrategioita Azure Developer CLI:n avulla.

> **Tarkastelun laajuus:** Luvun komennot tarkistettiin version mukaisesti `azd 1.37.2` marraskuussa.
> Erillinen [joulukuun esimerkkien validointi](../../examples/VALIDATION.md) käyttää
> `azd 1.40.2` ja sisältää valikoituja live-tarkistuksia Azureen, ei jokaisen oppitunnin katkelman tarkistusta.

## Oppimistavoitteet

Suorittamalla tämän luvun voit:
- Ymmärtää Bicep-mallipohjien rakenteen ja syntaksin
- Provisionoida Azure-resursseja komennolla `azd provision`
- Ottaa sovelluksia käyttöön komennolla `azd deploy`
- Toteuttaa sinivihreitä ja vaiheittaisia käyttöönottostrategioita

---

## 📚 Oppitunnit

| # | Oppitunti | Kuvaus | Aika |
|---|--------|-------------|------|
| 1 | [Resurssien provisiointi](provisioning.md) | Azure-resurssien hallinta AZD:llä | 45 min |
| 2 | [Käyttöönotto-opas](deployment-guide.md) | Sovellusten käyttöönottostrategiat | 45 min |
| 3 | [Oman mallipohjan laatiminen](custom-templates.md) | Rakenna ja julkaise uudelleenkäytettäviä azd-mallipohjia | 30 min |

---

## 🚀 Pika-aloitus

Käytä repositorion juuresta käsin ylläpidettyä Flask-esimerkkiä Dockerin ollessa käynnissä.
Esikatsele ensin, ja provisioi ja ota käyttöön vasta valitsemassasi oppimisympäristössä.

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new infrastructure-practice

# Preview what will be created
azd provision --preview

# Provision infrastructure only
azd provision

# Deploy code only
azd deploy

# Verify the application, not just provisioning
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Vaihtoehtoisesti, `azd up` yhdistää provisioinnin ja käyttöönoton; älä suorita sitä
lisävaadittuna vaiheena. Tarkistuksen jälkeen tarkastele `azd down` ja varmista
valitun ympäristön resurssien poistaminen.

---

## 📁 AZD-projektin rakenne

```
my-project/
├── azure.yaml            # ← Project definition
├── infra/                # ← Infrastructure as Code
│   ├── main.bicep        # Entry point
│   ├── main.parameters.json
│   └── modules/          # Reusable components
│       ├── web.bicep
│       └── database.bicep
└── src/                  # Application code
    └── api/
```

---

## 🔧 Keskeiset komennot

| Komento | Kuvaus |
|---------|-------------|
| `azd init` | Alusta projekti |
| `azd provision` | Luo Azure-resurssit |
| `azd deploy` | Ota sovelluskoodi käyttöön |
| `azd up` | provisiointi + käyttöönotto |
| `azd down` | Tarkastele ja poista valitun ympäristön hallittuja resursseja |

---

## 🔗 Navigointi

| Suunta | Luku |
|-----------|---------|
| **Edellinen** | [Luku 3: Määritys](../chapter-03-configuration/README.md) |
| **Seuraava** | [Luku 5: Moniagenttiratkaisut](../chapter-05-multi-agent/README.md) |

---

## 📖 Aiheeseen liittyviä resursseja

- [Käyttöönottoa edeltävät tarkistukset](../chapter-06-pre-deployment/README.md)
- [Container App -esimerkit](../../examples/container-app/README.md)
- [Tietokantasovelluksen esimerkki](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->