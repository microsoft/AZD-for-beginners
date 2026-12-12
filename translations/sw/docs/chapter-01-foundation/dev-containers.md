# Dev Containers na GitHub Codespaces kwa azd

**Urambazaji wa Sura:**
- **📚 Ukurasa Mkuu wa Kozi**: [AZD kwa Wanaoanza](../../README.md)
- **📖 Sura ya Sasa**: Sura ya 1 - Misingi na Mwanzo wa Haraka
- **⬅️ Iliyotangulia**: [Leta Programu Yako Mwenyewe](bring-your-own-app.md)
- **🚀 Sura Inayofuata**: [Sura ya 2: Uendelezaji Unaotanguliza AI](../chapter-02-ai-development/README.md)

> Lengo la ukaguzi wa amri na usanidi: `azd 1.37.2` (Novemba 2026). Miundo ya kontena na uwekaji wa Azure havikutekelezwa kama sehemu ya ukaguzi huu.

## Utangulizi

Kusakinisha azd, mazingira sahihi ya utekelezaji wa lugha, Docker na Azure CLI kwenye kila mashine ni kazi ngumu—na ndiyo sababu kuu inayofanya mafunzo ambayo "yanafanya kazi kwenye mashine yangu" yashindwe kwa mtu mwingine. Kontena la **maendeleo** hutatua tatizo hili kwa kueleza mnyororo mzima wa zana zako katika faili moja. Mtu yeyote anayefungua mradi katika VS Code au GitHub Codespaces hupata mazingira yaleyale kabisa, huku azd ikiwa tayari imesakinishwa. Somo hili linakuonyesha jinsi ya kuongeza moja.

## Malengo ya Kujifunza

Mwisho wa somo hili, utaweza:
- Kuelewa kontena la maendeleo ni nini na kwa nini linasaidia kutumia azd
- Kuongeza `.devcontainer/devcontainer.json` ndogo kabisa kwenye mradi
- Kujumuisha azd, Azure CLI na Docker kupitia *vipengele*
- Kufungua mradi katika GitHub Codespaces au VS Code

## Matokeo ya Kujifunza

Baada ya kukamilisha somo hili, utaweza:
- Kuandika `devcontainer.json` kwa mradi wa azd
- Kuongeza azd na zana za Azure bila kuzisakinisha mwenyewe
- Kuendesha `azd up` ndani ya kontena au Codespace

---

## Kontena la Maendeleo ni Nini?

Kontena la maendeleo ni mazingira ya uendelezaji yanayotegemea Docker, yanayofafanuliwa na faili ya `.devcontainer/devcontainer.json` katika hazina yako. Unapofungua mradi:

- **VS Code** (ikiwa na kiendelezi cha Dev Containers) huunda kontena na kuunganisha nayo.
- **GitHub Codespaces** huunda kontena hilohilo katika wingu na kukupa kihariri kinachotumika kupitia kivinjari.

Kwa vyovyote vile, kila mchangiaji hupata zana zinazofanana—hakuna tena utatuzi wa matatizo wa "je, ulisakinisha azd?".

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## Hatua ya 1: Unda Faili ya devcontainer

Unda `.devcontainer/devcontainer.json` katika mzizi wa mradi wako:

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

Kazi ya kila sehemu:

| Kipengele | Kazi |
|-----|---------|
| `image` | Mfumo wa uendeshaji wa msingi wa kontena |
| `features` | Visakinishi vilivyojengwa awali—hapa: Azure CLI, **azd**, Docker na Node.js |
| `customizations.vscode.extensions` | Husakinisha kiotomatiki viendelezi vya VS Code vya azd na Bicep |
| `forwardPorts` | Huweka mlango wa programu yako wazi ili uweze kuifikia kupitia kivinjari |
| `postCreateCommand` | Huendeshwa mara moja baada ya kontena kujengwa (hapa, ukaguzi wa msingi wa utendaji) |

> Toleo la kipengele (`azd:0`) na toleo la CLI lililosakinishwa ni vitu tofauti. Weka chaguo la `version` kipengele kuwa `"1.40.2"` ili kubainisha toleo la CLI; usitumie toleo la CLI kama lebo ya kipengele. Toleo hili lililobainishwa lilisasishwa tarehe 10 Desemba 2026; ukaguzi wa Novemba uliotajwa hapo juu bado ni wa kihistoria.

Hazina ya kozi hutumia Python 3.15 iliyochapishwa/picha ya uendelezaji ya Debian Bookworm
na Node.js 26 LTS. Picha za programu zilijaribiwa kivyake;
hii haithibitishi kuwa muundo kamili wa Codespaces au kipengele cha Dev Containers umejengwa.

---

## Hatua ya 2: Linganisha Kipengele na Lugha ya Programu Yako

Badilisha kipengele cha `node` na kile kinachotumiwa na programu yako:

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

Tumia `docker-in-docker` unapojenga picha ndani ya kompyuta yako. Kujenga kupitia ACR ya mbali iliyosanidiwa (`docker.remoteBuild: true`) ni njia nyingine; aina ya mashine mwenyeji pekee haihitaji kila wakati Docker ya ndani.

---

## Hatua ya 3: Ifungue

**Katika VS Code:**
1. Sakinisha kiendelezi cha **Dev Containers** .
2. Fungua folda ya mradi.
3. Bofya **Fungua Upya katika Kontena** unapoulizwa (au endesha *Dev Containers: Fungua Upya katika Kontena*).

**Katika GitHub Codespaces:**
1. Pakia hazina kwenye GitHub.
2. Bofya **Code → Codespaces → Unda codespace kwenye main**.
3. Subiri kontena lijengwe—azd itakuwa tayari kwenye terminal.

Ikiwa amri ya baada ya kuunda ya hazina haiwezi kupakua vifurushi vya Python kwa sababu
ya hitilafu ya TLS wakati wa kuanzisha muunganisho, kwanza kagua mtandao wako na mwongozo wa shirika lako.
Ikiwa unaamini kioo cha umma cha Tsinghua PyPI na umeruhusiwa kukitumia, unaweza
kujaribu tena amri mara moja kwenye terminal ya kontena bila kubadilisha usanidi wa
kontena:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

Hii hutuma maombi ya vifurushi kwenye kioo hicho cha mtu mwingine na huacha uthibitishaji wa TLS
ukiwa umewashwa. Hii ni njia ya hiari ya kutatua tatizo, si sharti.

---

## Hatua ya 4: Sambaza Kutoka Ndani ya Kontena

azd tayari imesakinishwa kwenye kontena, kwa hiyo utaratibu wa kawaida hufanya kazi moja kwa moja:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **Kwa nini `--use-device-code`?** Katika kontena la mbali au Codespace hakuna kivinjari cha ndani cha kuelekezwa, kwa hiyo kuingia kwa kutumia msimbo wa kifaa ndiyo njia ya kuaminika. Utabandika msimbo kwenye kichupo cha kivinjari ili kukamilisha kuingia.

---

## Matatizo ya Kawaida

| Tatizo | Suluhisho |
|---------|-----|
| `azd up` haiwezi kujenga picha | Ongeza kipengele cha `docker-in-docker` feature |
| Kuingia kwa kivinjari kunakwama katika Codespaces | Tumia `azd auth login --use-device-code` |
| Zana zinatofautiana kati ya washiriki wa timu | Bainisha toleo la CLI kupitia chaguo la kipengele cha azd la `version` na ubainishe matoleo ya mazingira ya utekelezaji wa lugha |
| Programu haipatikani kwenye kivinjari | Ongeza mlango kwenye `forwardPorts` |

---

## Muhtasari

- Kontena la maendeleo hufanya mnyororo wa zana za azd uweze kurudiwa kwa kila mtu.
- Ongeza azd, Azure CLI na Docker kupitia vipengele vya Dev Container *vipengele*.
- Linganisha kipengele cha lugha na programu yako na utumie `docker-in-docker` kwa mashine zinazoendesha kontena.
- Tumia kuingia kwa msimbo wa kifaa unapoendesha ndani ya Codespaces.

---

## 🔗 Urambazaji

| Mwelekeo | Rasilimali |
|-----------|----------|
| **Iliyotangulia** | [Leta Programu Yako Mwenyewe](bring-your-own-app.md) |
| **Ukurasa Mkuu wa Sura** | [Sura ya 1: Misingi na Mwanzo wa Haraka](README.md) |
| **Sura Inayofuata** | [Sura ya 2: Uendelezaji Unaotanguliza AI](../chapter-02-ai-development/README.md) |

## 📖 Nyenzo Zinazohusiana

- [Usakinishaji na Usanidi](installation.md)
- [Orodha ya Marejeo ya Amri](../../resources/cheat-sheet.md)
- [Vipimo Rasmi vya Dev Containers](https://containers.dev/)
- [Kipengele cha Dev Container cha azd](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->