# Dev Containers ja GitHub Codespaces azd:lle

**Luvun navigointi:**
- **📚 Kurssin etusivu**: [AZD aloittelijoille](../../README.md)
- **📖 Nykyinen luku**: Luku 1 – Perusteet ja pika-aloitus
- **⬅️ Edellinen**: [Tuo oma sovelluksesi](bring-your-own-app.md)
- **🚀 Seuraava luku**: [Luku 2: Tekoälylähtöinen kehitys](../chapter-02-ai-development/README.md)

> Komentojen ja määritysten tarkastelun kohde: `azd 1.37.2` (marraskuu 2026). Konttien koontia tai Azureen käyttöönottoa ei suoritettu osana tätä tarkastelua.

## Johdanto

azd:n, oikean kieliajoympäristön, Dockerin ja Azure CLI:n asentaminen jokaiseen koneeseen on työlästä – ja se on tärkein syy siihen, miksi opas, joka ”toimii omalla koneellani”, ei toimi jonkun muun koneella. **Kehityskontti** ratkaisee tämän kuvaamalla koko työkaluketjusi tiedostossa. Jokainen, joka avaa projektin VS Codessa tai GitHub Codespacesissa, saa täsmälleen saman ympäristön, johon azd on jo asennettu. Tässä oppitunnissa näytetään, miten sellainen lisätään.

## Oppimistavoitteet

Tämän oppitunnin lopuksi osaat:
- Ymmärtää, mikä kehityskontti on ja miten siitä on hyötyä azd:n kanssa
- Lisätä yksinkertaisen `.devcontainer/devcontainer.json` projektiin
- Sisällyttää azd:n, Azure CLI:n ja Dockerin Dev Container -ominaisuuksien avulla *ominaisuudet*
- Avata projektin GitHub Codespacesissa tai VS Codessa

## Oppimistulokset

Tämän oppitunnin suoritettuasi osaat:
- Kirjoittaa `devcontainer.json` azd-projektille
- Lisätä azd:n ja Azure-työkalut asentamatta niitä manuaalisesti
- Suorittaa `azd up` kontin tai Codespacen sisältä

---

## Mikä on kehityskontti?

Kehityskontti on Docker-pohjainen kehitysympäristö, joka määritellään `.devcontainer/devcontainer.json` tiedostossa projektin tietovarastossa. Kun avaat projektin:

- **VS Code** (Dev Containers -laajennuksen avulla) kokoaa kontin ja yhdistää sen siihen.
- **GitHub Codespaces** kokoaa saman kontin pilvessä ja tarjoaa selainpohjaisen editorin.

Kummassakin tapauksessa jokainen projektin tekijä saa käyttöönsä samat työkalut – ei enää ”asensitko azd:n?” -vianmääritystä.

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## Vaihe 1: Luo devcontainer-tiedosto

Luo `.devcontainer/devcontainer.json` projektin juureen:

```json
{
  "name": "azd-project",
  "image": "mcr.microsoft.com/devcontainers/base:bookworm",
  "features": {
    "ghcr.io/devcontainers/features/azure-cli:1": {},
    "ghcr.io/azure/azure-dev/azd:0": { "version": "1.40.2" },
    "ghcr.io/devcontainers/features/docker-in-docker:2": {},
    "ghcr.io/devcontainers/features/node:1": {}
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-azuretools.azure-dev",
        "ms-azuretools.vscode-bicep"
      ]
    }
  },
  "forwardPorts": [3000],
  "postCreateCommand": "azd version"
}
```

Osien tehtävät:

| Avain | Tarkoitus |
|-----|---------|
| `image` | Kontin peruskäyttöjärjestelmä |
| `features` | Valmiit asennusohjelmat – tässä: Azure CLI, **azd**, Docker ja Node.js |
| `customizations.vscode.extensions` | Asentaa azd- ja Bicep-laajennukset automaattisesti VS Codeen |
| `forwardPorts` | Avaa sovelluksesi portin selaimessa käytettäväksi |
| `postCreateCommand` | Suoritetaan kerran kontin kokoamisen jälkeen (tässä tapauksessa perustoimintojen tarkistus) |

> Ominaisuuden versio (`azd:0`) ja asennetun CLI:n versio ovat eri asioita. Aseta ominaisuuden `version` asetus `"1.40.2"` määrittämään CLI-versio; älä käytä CLI-versiota ominaisuuden tunnisteena. Tämä versio lukittiin uudelleen 10. joulukuuta 2026; yllä oleva marraskuun tarkastelu on edelleen historiallinen.

Kurssin tietovarasto käyttää julkaistua Python 3.15 -versiota/Debian Bookworm -kehitysnäköistiedostoa
ja Node.js 26 LTS:ää. Sovelluksen näköistiedostot testattiin erikseen; tämä ei takaa, että Codespaces- tai Dev Containers -ominaisuuskoonti toimisi kokonaisuudessaan.
Tämä ei takaa, että Codespaces- tai Dev Containers -ominaisuuskoonti toimisi kokonaisuudessaan.

---

## Vaihe 2: Sovita ominaisuus sovelluksesi kieleen

Vaihda `node` ominaisuus siihen, mitä sovelluksesi käyttää:

```jsonc
// Python project
"ghcr.io/devcontainers/features/python:1": {},

// .NET project
"ghcr.io/devcontainers/features/dotnet:2": {},

// Java project
"ghcr.io/devcontainers/features/java:1": {},

// Go project
"ghcr.io/devcontainers/features/go:1": {}
```

Säilytä `docker-in-docker` paikallisia näköistiedostoja kootessasi. Määritetty etäkoonti ACR:ssä (`docker.remoteBuild: true`) on vaihtoehto; pelkkä isäntäkoneen tyyppi ei aina edellytä paikallista Dockeria.

---

## Vaihe 3: Avaa se

**VS Codessa:**
1. Asenna **Dev Containers** -laajennus.
2. Avaa projektikansio.
3. Valitse **Avaa uudelleen kontissa** kehotettaessa (tai suorita komento *Dev Containers: Avaa uudelleen kontissa*).

**GitHub Codespacesissa:**
1. Lähetä tietovarasto GitHubiin.
2. Valitse **Code → Codespaces → Create codespace on main**.
3. Odota, että kontti kootaan – azd on valmis käytettäväksi päätteessä.

Jos tietovaraston luontia seuraava komento ei pysty lataamaan Python-paketteja
TLS-kättelyvirheen vuoksi, tarkista ensin verkkoyhteys ja organisaatiosi ohjeet.
Jos luotat julkiseen Tsinghuan PyPI-peiliin ja sinulla on lupa käyttää sitä, voit
yrittää suorittaa komennon uudelleen kerran kontin päätteessä muuttamatta kontin
määrityksiä:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

Tämä lähettää pakettipyynnöt kolmannen osapuolen peilipalvelimelle ja pitää TLS:n
varmennuksen käytössä. Tämä on valinnainen kiertotapa, ei vaatimus.

---

## Vaihe 4: Ota käyttöön kontin sisältä

azd on esiasennettu konttiin, joten tavallinen työnkulku toimii suoraan:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **Miksi `--use-device-code`?** Etäkontissa tai Codespacessa ei ole paikallista selainta uudelleenohjausta varten, joten laitekoodilla kirjautuminen on luotettavin tapa. Kirjoitat koodin selaimen välilehteen kirjautumisen viimeistelemiseksi.

---

## Yleiset ongelmat

| Ongelma | Korjaus |
|---------|-----|
| `azd up` ei pysty kokoamaan näköistiedostoa | Lisää `docker-in-docker` -ominaisuus |
| Selainkirjautuminen jumiutuu Codespacesissa | Käytä `azd auth login --use-device-code` |
| Työkalut eroavat tiimin jäsenten välillä | Lukitse CLI-versio azd-ominaisuuden `version` asetuksella ja lukitse kielten suoritusympäristöjen versiot |
| Sovellusta ei voi avata selaimessa | Lisää portti kohteeseen `forwardPorts` |

---

## Yhteenveto

- Kehityskontti tekee azd-työkaluketjustasi toistettavan kaikille.
- Lisää azd, Azure CLI ja Docker Dev Container -ominaisuuksien avulla *ominaisuudet*.
- Sovita kieliominaisuus sovellukseesi ja säilytä `docker-in-docker` kontti-isäntiä varten.
- Käytä laitekoodilla kirjautumista Codespacesissa.

---

## 🔗 Navigointi

| Suunta | Resurssi |
|-----------|----------|
| **Edellinen** | [Tuo oma sovelluksesi](bring-your-own-app.md) |
| **Luvun etusivu** | [Luku 1: Perusteet ja pika-aloitus](README.md) |
| **Seuraava luku** | [Luku 2: Tekoälylähtöinen kehitys](../chapter-02-ai-development/README.md) |

## 📖 Aiheeseen liittyvät resurssit

- [Asennus ja käyttöönotto](installation.md)
- [Komentojen pikaopas](../../resources/cheat-sheet.md)
- [Virallinen Dev Containers -määritys](https://containers.dev/)
- [azd:n Dev Container -ominaisuus](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->