# „Dev Containers“ ir „GitHub Codespaces“ naudojant azd

**Skyriaus navigacija:**
- **📚 Kurso pradžia**: [AZD pradedantiesiems](../../README.md)
- **📖 Dabartinis skyrius**: 1 skyrius – pagrindai ir greita pradžia
- **⬅️ Ankstesnis**: [Naudokite savo programą](bring-your-own-app.md)
- **🚀 Kitas skyrius**: [2 skyrius: dirbtiniu intelektu grindžiamas kūrimas](../chapter-02-ai-development/README.md)

> Komandų ir konfigūracijos peržiūros data: `azd 1.37.2` (2026 m. lapkritis). Peržiūrint nebuvo kuriami konteineriai ir diegiama į Azure.

## Įvadas

Kiekviename kompiuteryje įdiegti azd, reikiamą programavimo kalbos vykdymo aplinką, Docker ir Azure CLI – varginantis darbas ir pagrindinė priežastis, kodėl mokomoji medžiaga, kuri „veikia mano kompiuteryje“, neveikia kitiems. Šią problemą išsprendžia vienas **kūrimo aplinkos konteineris** – visą įrankių grandinę galima aprašyti viename faile. Kiekvienas, atidaręs projektą naudodamas VS Code arba GitHub Codespaces, gauna visiškai tokią pačią aplinką, kurioje azd jau įdiegtas. Šioje pamokoje parodysime, kaip jį pridėti.

## Mokymosi tikslai

Baigę šią pamoką, galėsite:
- Suprasti, kas yra kūrimo aplinkos konteineris ir kuo jis naudingas naudojant azd
- Pridėti minimalų `.devcontainer/devcontainer.json` į projektą
- Naudojant „Dev Container“ funkcijas pridėti azd, Azure CLI ir Docker *funkcijas*
- Atidaryti projektą naudojant „GitHub Codespaces“ arba VS Code

## Mokymosi rezultatai

Baigę šią pamoką galėsite:
- Sukurti `devcontainer.json` azd projektui
- Pridėti azd ir Azure įrankius jų neįdiegiant rankiniu būdu
- Paleisti `azd up` konteineryje arba „Codespace“ aplinkoje

---

## Kas yra kūrimo aplinkos konteineris?

Kūrimo aplinkos konteineris – tai Docker pagrindu sukurta kūrimo aplinka, aprašyta jūsų saugykloje esančiame `.devcontainer/devcontainer.json` faile. Atidarius projektą:

- **VS Code** (su „Dev Containers“ plėtiniu) sukuria konteinerį ir prie jo prijungia.
- **„GitHub Codespaces“** sukuria tą patį konteinerį debesyje ir pateikia naršyklėje veikiantį redaktorių.

Abiem atvejais kiekvienas projekto dalyvis gauna tuos pačius įrankius – nebereikia aiškintis, ar įdiegėte azd.

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## 1 žingsnis: sukurkite devcontainer failą

Sukurkite `.devcontainer/devcontainer.json` projekto šakniniame kataloge:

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

Ką daro kiekviena dalis:

| Raktas | Paskirtis |
|-----|---------|
| `image` | Pagrindinė konteinerio OS |
| `features` | Iš anksto paruošti diegimo įrankiai – šiuo atveju: Azure CLI, **azd**, Docker ir Node.js |
| `customizations.vscode.extensions` | Automatiškai įdiegia azd ir „Bicep“ plėtinius, skirtus VS Code |
| `forwardPorts` | Padaro jūsų programos prievadą pasiekiamą naršyklėje |
| `postCreateCommand` | Paleidžiama vieną kartą, sukūrus konteinerį (šiuo atveju – patikra, ar viskas veikia) |

> Funkcijos versija (`azd:0`) ir įdiegtos CLI versija skiriasi. Nustatykite funkcijos `version` parinktį į `"1.40.2"` – taip užfiksuosite CLI versiją; nenaudokite CLI versijos kaip funkcijos žymos. Ši versija atnaujinta 2026 m. gruodžio 10 d.; anksčiau nurodyta lapkričio mėnesio peržiūra lieka istorinė.

Kurso saugykloje naudojamas paskelbtas Python 3.15/kūrimo atvaizdas su Debian Bookworm
ir Node.js 26 LTS. Programų atvaizdai buvo išbandyti atskirai;
tai nepatvirtina, kad buvo sukurta visa „Codespaces“ arba „Dev Containers“ funkcijų aplinka.

---

## 2 žingsnis: pritaikykite funkciją programos kalbai

Pakeiskite `node` funkciją į tą, kurią naudoja jūsų programa:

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

Palikite `docker-in-docker` kai atvaizdus kuriate vietoje. Sukonfigūruotas nuotolinis ACR kūrimas (`docker.remoteBuild: true`) yra alternatyva; vien pagrindinio kompiuterio tipas ne visada reiškia, kad reikia naudoti vietinį Docker.

---

## 3 žingsnis: atidarykite aplinką

**VS Code:**
1. Įdiekite **„Dev Containers“** plėtinį.
2. Atidarykite projekto aplanką.
3. Spustelėkite **Atidaryti iš naujo konteineryje** paraginus tai padaryti (arba paleiskite komandą *„Dev Containers“: atidaryti iš naujo konteineryje*).

**„GitHub Codespaces“:**
1. Nusiųskite saugyklą į GitHub.
2. Spustelėkite **Code → Codespaces → Create codespace on main**.
3. Palaukite, kol bus sukurtas konteineris – azd bus paruoštas terminale.

Jei saugyklos komanda, paleidžiama po sukūrimo, negali atsisiųsti Python paketų dėl
TLS rankos paspaudimo klaidos, pirmiausia patikrinkite tinklą ir savo organizacijos rekomendacijas.
Jei pasitikite viešu Tsinghua PyPI veidrodžiu ir turite leidimą juo naudotis, galite
dar kartą paleisti komandą konteinerio terminale, nekeisdami konteinerio
konfigūracijos:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

Taip paketų užklausos siunčiamos į trečiosios šalies veidrodį, o TLS
tikrinimas lieka įjungtas. Tai pasirenkamas sprendimas, o ne būtinas veiksmas.

---

## 4 žingsnis: diekite iš konteinerio

azd jau įdiegtas konteineryje, todėl įprasta darbo eiga veikia iš karto:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **Kodėl `--use-device-code`?** Nuotoliniame konteineryje arba „Codespace“ aplinkoje nėra vietinės naršyklės, į kurią būtų galima nukreipti, todėl patikimiausias būdas prisijungti – naudojant įrenginio kodą. Norėdami užbaigti prisijungimą, įklijuosite kodą naršyklės skirtuke.

---

## Dažniausios problemos

| Problema | Sprendimas |
|---------|-----|
| `azd up` nepavyksta sukurti atvaizdo | Pridėkite `docker-in-docker` funkciją |
| Prisijungimas per naršyklę „Codespaces“ aplinkoje stringa | Naudokite `azd auth login --use-device-code` |
| Komandos nariai naudoja skirtingus įrankius | Užfiksuokite CLI versiją naudodami azd funkcijos `version` parinktį ir užfiksuokite programavimo kalbų vykdymo aplinkų versijas |
| Programa nepasiekiama naršyklėje | Pridėkite prievadą prie `forwardPorts` |

---

## Santrauka

- Kūrimo aplinkos konteineris užtikrina, kad visi galėtų atkurti tą pačią azd įrankių grandinę.
- Pridėkite azd, Azure CLI ir Docker naudodami „Dev Container“ *funkcijas*.
- Pasirinkite programos kalbą atitinkančią funkciją ir palikite `docker-in-docker` konteineriuose veikiantiems pagrindiniams kompiuteriams.
- Naudodami „Codespaces“ prisijunkite įrenginio kodu.

---

## 🔗 Navigacija

| Kryptis | Išteklius |
|-----------|----------|
| **Ankstesnis** | [Naudokite savo programą](bring-your-own-app.md) |
| **Skyriaus pradžia** | [1 skyrius: pagrindai ir greita pradžia](README.md) |
| **Kitas skyrius** | [2 skyrius: dirbtiniu intelektu grindžiamas kūrimas](../chapter-02-ai-development/README.md) |

## 📖 Susiję ištekliai

- [Diegimas ir sąranka](installation.md)
- [Komandų atmintinė](../../resources/cheat-sheet.md)
- [Oficiali „Dev Containers“ specifikacija](https://containers.dev/)
- [azd kūrimo aplinkos konteinerio funkcija](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->