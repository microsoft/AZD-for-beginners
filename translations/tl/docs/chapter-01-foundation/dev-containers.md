# Dev Containers at GitHub Codespaces para sa azd

**Pag-navigate sa Kabanata:**
- **📚 Pangunahing Pahina ng Kurso**: [AZD para sa mga Baguhan](../../README.md)
- **📖 Kasalukuyang Kabanata**: Kabanata 1 - Mga Pundasyon at Mabilisang Pagsisimula
- **⬅️ Nakaraan**: [Gamitin ang Sarili Mong App](bring-your-own-app.md)
- **🚀 Susunod na Kabanata**: [Kabanata 2: Pag-develop na Inuuna ang AI](../chapter-02-ai-development/README.md)

> Target ng pagsusuri ng command at configuration: `azd 1.37.2` (Nobyembre 2026). Hindi isinagawa bilang bahagi ng pagsusuring ito ang paggawa ng container at pag-deploy sa Azure.

## Panimula

Nakakapagod mag-install ng azd, ng tamang runtime ng wika, Docker, at Azure CLI sa bawat makina—at ito ang pangunahing dahilan kung bakit pumapalya sa iba ang tutorial na “gumagana sa makina ko.” Ang isang **dev container** ang lumulutas dito sa pamamagitan ng paglalarawan sa buong toolchain mo sa isang file. Pare-parehong environment ang makukuha ng sinumang magbukas ng proyekto sa VS Code o GitHub Codespaces, at naka-install na rito ang azd. Ipinapakita sa araling ito kung paano magdagdag nito.

## Mga Layunin sa Pagkatuto

Sa pagtatapos ng araling ito, magagawa mong:
- Maunawaan kung ano ang dev container at kung paano ito nakatutulong sa azd
- Magdagdag ng payak na `.devcontainer/devcontainer.json` sa isang proyekto
- Isama ang azd, Azure CLI, at Docker sa pamamagitan ng Dev Container *mga feature*
- Buksan ang proyekto sa GitHub Codespaces o VS Code

## Mga Kinalabasan ng Pagkatuto

Pagkatapos makumpleto ang araling ito, magagawa mong:
- Sumulat ng `devcontainer.json` para sa isang azd na proyekto
- Magdagdag ng azd at mga tool ng Azure nang hindi manu-manong nag-i-install
- Patakbuhin ang `azd up` mula sa loob ng container o Codespace

---

## Ano ang Dev Container?

Ang dev container ay isang Docker-based na development environment na inilalarawan ng isang `.devcontainer/devcontainer.json` file sa repository mo. Kapag binuksan mo ang proyekto:

- **Ang VS Code** (na may extension na Dev Containers) ang bumubuo ng container at kumokonekta rito.
- **Ang GitHub Codespaces** ay bumubuo ng kaparehong container sa cloud at nagbibigay sa iyo ng editor na ginagamit sa browser.

Sa alinmang paraan, magkakapareho ang mga tool ng lahat ng contributor—wala nang pag-aayos ng problemang “na-install mo ba ang azd?”

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## Hakbang 1: Gumawa ng devcontainer File

Gumawa ng `.devcontainer/devcontainer.json` sa root ng proyekto mo:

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

Narito ang ginagawa ng bawat bahagi:

| Susi | Layunin |
|-----|---------|
| `image` | Ang batayang OS para sa container |
| `features` | Mga paunang-buong installer—dito: Azure CLI, **azd**, Docker, at Node.js |
| `customizations.vscode.extensions` | Awtomatikong nag-i-install ng mga extension ng azd at Bicep para sa VS Code |
| `forwardPorts` | Inilalantad sa browser mo ang port ng app |
| `postCreateCommand` | Tumatakbo nang isang beses matapos mabuo ang container (dito, isang pagsusuri kung maayos ang takbo) |

> Ang bersyon ng feature (`azd:0`) at ang bersyon ng CLI na naka-install ay magkaiba. Itakda ang opsyon ng feature na `version` sa `"1.40.2"` para i-pin ang CLI; huwag gumamit ng bersyon ng CLI bilang tag ng feature. Na-update ang pin na ito noong Disyembre 10, 2026; nananatiling makasaysayan ang pagsusuri noong Nobyembre sa itaas.

Ginagamit ng repository ng kurso ang inilathalang Python 3.15/Debian Bookworm development
image at Node.js 26 LTS. Sinubukan nang hiwalay ang mga image ng application;
hindi nito pinatutunayan na kumpleto ang pagbuo ng Codespaces o Dev Containers feature.

---

## Hakbang 2: Itugma ang Feature sa Wika ng App Mo

Palitan ang `node` feature ayon sa ginagamit ng app mo:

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

Panatilihin ang `docker-in-docker` kapag lokal na bumubuo ng mga image. Maaari ring gumamit ng naka-configure na remote ACR build (`docker.remoteBuild: true`) ; hindi palaging nangangahulugan ang uri ng host lamang na kailangan ng lokal na Docker.

---

## Hakbang 3: Buksan Ito

**Sa VS Code:**
1. I-install ang **Dev Containers** extension.
2. Buksan ang folder ng proyekto.
3. I-click ang **Muling Buksan sa Container** kapag na-prompt (o patakbuhin ang *Dev Containers: Muling Buksan sa Container*).

**Sa GitHub Codespaces:**
1. I-push ang repo sa GitHub.
2. I-click ang **Code → Codespaces → Gumawa ng codespace sa main**.
3. Hintaying mabuo ang container—handa nang gamitin ang azd sa terminal.

Kung hindi makapag-download ng mga Python package ang post-create command ng repository dahil
sa pumalyang TLS handshake, suriin muna ang network mo at ang mga tagubilin ng organisasyon.
Kung pinagkakatiwalaan mo at pinahihintulutan kang gumamit ng pampublikong Tsinghua PyPI mirror, maaari mong
subukang patakbuhin muli ang command nang isang beses sa terminal ng container nang hindi binabago ang configuration ng
container:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

Ipinapadala nito ang mga kahilingan para sa package sa third-party mirror na iyon at pinananatiling naka-enable ang
pag-verify ng TLS. Opsyonal na solusyon ito; hindi ito kinakailangan.

---

## Hakbang 4: Mag-deploy Mula sa Loob ng Container

Naka-preinstall na ang azd sa container, kaya gagana lang ang karaniwang workflow:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **Bakit `--use-device-code`?** Sa remote container o Codespace, walang lokal na browser kung saan maaaring mag-redirect, kaya maaasahang paraan ang pag-login gamit ang device code. Magpe-paste ka ng code sa tab ng browser para makumpleto ang pag-sign in.

---

## Mga Karaniwang Problema

| Problema | Solusyon |
|---------|-----|
| `azd up` hindi makabuo ng image | Idagdag ang `docker-in-docker` feature |
| Hindi gumagana ang pag-login sa browser sa Codespaces | Gamitin ang `azd auth login --use-device-code` |
| Magkakaiba ang mga tool ng mga kasamahan sa team | I-pin ang CLI gamit ang opsyon ng azd feature na `version` at i-pin ang mga runtime ng wika |
| Hindi maabot ang app sa browser | Idagdag ang port sa `forwardPorts` |

---

## Buod

- Ginagawang pare-parehong magagamit ng lahat ang toolchain ng azd ang dev container.
- Idagdag ang azd, Azure CLI, at Docker gamit ang mga Dev Container *feature*.
- Itugma ang language feature sa app mo at panatilihin ang `docker-in-docker` para sa mga container host.
- Gumamit ng pag-login gamit ang device code kapag tumatakbo sa loob ng Codespaces.

---

## 🔗 Pag-navigate

| Direksyon | Resource |
|-----------|----------|
| **Nakaraan** | [Gamitin ang Sarili Mong App](bring-your-own-app.md) |
| **Pangunahing Pahina ng Kabanata** | [Kabanata 1: Mga Pundasyon at Mabilisang Pagsisimula](README.md) |
| **Susunod na Kabanata** | [Kabanata 2: Pag-develop na Inuuna ang AI](../chapter-02-ai-development/README.md) |

## 📖 Mga Kaugnay na Resource

- [Pag-install at Pag-setup](installation.md)
- [Mabilisang Gabay sa mga Command](../../resources/cheat-sheet.md)
- [Opisyal na detalye ng Dev Containers](https://containers.dev/)
- [azd Dev Container feature](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->