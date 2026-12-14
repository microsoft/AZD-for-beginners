# Luku 1: Perusteet ja pika-aloitus

**📚 Kurssi**: [AZD aloittelijoille](../../README.md) | **⏱️ Kesto**: 75–120 minuuttia ensimmäinen käyttöönotto mukaan lukien; lisäharjoitukset vievät kauemmin | **⭐ Vaativuus**: Aloittelija

---

## Yleiskatsaus

Tässä luvussa esitellään Azure Developer CLI:n (azd) perusteet. Opit keskeiset käsitteet, asennat työkalut ja otat ensimmäisen sovelluksesi käyttöön Azuressa.

> **Tarkistuksen laajuus:** Luvun komennot tarkistettiin `azd 1.37.2` marraskuussa.
> Erillinen [joulukuun esimerkkien validointi](../../examples/VALIDATION.md) käyttää
> `azd 1.40.2` ja sisältää valikoituja reaaliaikaisia Azure-tarkistuksia, ei kaikkia oppituntien osia.

## Oppimistavoitteet

Kun olet suorittanut tämän luvun, osaat:
- ymmärtää, mikä Azure Developer CLI on ja miten se eroaa Azure CLI:stä
- asentaa ja määrittää AZD:n omalle alustallesi
- ottaa ensimmäisen sovelluksesi käyttöön Azuressa komennolla `azd up`
- siivota resurssit komennolla `azd down`

---

## 📚 Oppitunnit

| # | Oppitunti | Kuvaus | Aika |
|---|--------|-------------|------|
| 1 | [AZD:n perusteet](azd-basics.md) | Keskeiset käsitteet, terminologia ja projektin rakenne | 15 min |
| 2 | [Asennus ja käyttöönotto](installation.md) | Alustakohtaiset asennusohjeet | 10 min |
| 3 | [Ensimmäinen projektisi](first-project.md) | Käytännössä: ota verkkosovellus käyttöön Azuressa | 20 min |
| 4 | [Oma sovelluksesi](bring-your-own-app.md) | Lisää azd jo olemassa olevaan projektiisi | 15 min |
| 5 | [Kehityssäiliöt ja Codespaces](dev-containers.md) | Toistettavat azd-ympäristöt kehityssäiliöiden avulla | 15 min |

---

## ✅ Aloita tästä: vahvista määrityksesi toimivuus

Varmista ennen aloittamista, että paikallinen koneesi on valmis luvun 1 mallia varten:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Jos komentosarja ilmoittaa puuttuvista työkaluista, asenna ne ensin ja jatka sitten lukua.

---

## 🚀 Pika-aloitus

Suorita nämä Bash-komennot repositorion juurihakemistosta Dockerin ollessa käynnissä. Käytä
ylläpidettyä paikallista Flask-esimerkkiä; vanhemmat todo-mallit on arkistoitu.

```bash
# Check installation
azd version

# Authenticate for AZD
# Optional: az login if you plan to run Azure CLI commands directly
azd auth login

# Review and deploy the local sample
cd examples/container-app/simple-flask-api
azd up

# Verify before cleanup
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"

# Review the selected environment before confirming removal
azd down
```

Terveystarkistuksen odotettu vastaus: HTTP 200 ja `"status": "healthy"`. Tutustu
[esimerkkioppaaseen](../../../../examples/container-app/simple-flask-api) CRUD-tarkistuksia varten.
Varmista, että resurssit on poistettu Azuresta; älä käytä force- tai purge-toimintoja oletusarvoisesti.

---

## ✅ Onnistumiskriteerit

Kun olet suorittanut tämän luvun, sinun pitäisi osata:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 Navigointi

| Suunta | Luku |
|-----------|---------|
| **Seuraava** | [Luku 2: Tekoäly edellä -kehitys](../chapter-02-ai-development/README.md) |
| **Siirry lukuun** | [Luku 3: Määritykset](../chapter-03-configuration/README.md) |

---

## 📖 Aiheeseen liittyviä resursseja

- [Komentojen pikaopas](../../resources/cheat-sheet.md)
- [Usein kysytyt kysymykset](../../resources/faq.md)
- [Sanasto](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->