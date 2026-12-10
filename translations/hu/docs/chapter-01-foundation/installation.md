# Telepítési és beállítási útmutató

**Fejezetnavigáció:**
- **📚 Tanfolyam kezdőlapja**: [AZD kezdőknek](../../README.md)
- **📖 Aktuális fejezet**: 1. fejezet – Alapok és gyors kezdés
- **⬅️ Előző**: [Az AZD alapjai](azd-basics.md)
- **➡️ Következő**: [Az első projekted](first-project.md)
- **🚀 Következő fejezet**: [2. fejezet: MI-központú fejlesztés](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Bevezetés

Ez az átfogó útmutató végigvezet az Azure Developer CLI telepítésén és konfigurálásán (azd) a rendszereden. Megismerheted a különböző operációs rendszerekhez elérhető telepítési módszereket, a hitelesítés beállítását és a kezdeti konfigurációt, hogy előkészítsd a fejlesztői környezetedet az Azure-ba történő üzembe helyezésekhez.

## Tanulási célok

A lecke végére képes leszel:
- Sikeresen telepíteni az Azure Developer CLI-t az operációs rendszeredre
- Többféle módszerrel beállítani az Azure-hitelesítést
- Előkészíteni a fejlesztői környezetet a szükséges előfeltételekkel
- Megérteni a különböző telepítési lehetőségeket, és hogy mikor melyiket érdemes használni
- Elhárítani a gyakori telepítési és beállítási problémákat

## Tanulási eredmények

A lecke elvégzése után képes leszel:
- Az platformodnak megfelelő módszerrel telepíteni az azd-t
- Az azd auth login használatával hitelesíteni magad az Azure-ban
- Ellenőrizni a telepítést, és kipróbálni az alapvető azd-parancsokat
- Az optimális azd-használathoz beállítani a fejlesztői környezetet
- Önállóan megoldani a gyakori telepítési problémákat

Ez az útmutató segít telepíteni és konfigurálni az Azure Developer CLI-t a rendszereden, az operációs rendszertől és a fejlesztői környezettől függetlenül.

## Előfeltételek

Az azd telepítése előtt győződj meg róla, hogy rendelkezel a következőkkel:
- **Azure-előfizetés** - [Hozz létre ingyenes fiókot](https://azure.microsoft.com/free/)
- **Azure CLI** (nem kötelező) – Azokhoz a példákhoz, amelyek kifejezetten futtatják a `az`parancsot; az azd ettől függetlenül hitelesít
- **Git** – Sablonok klónozásához és verziókezeléshez
- **Docker** (nem kötelező) – Konténerizált alkalmazásokhoz

**A 2. fejezet Foundry GA-útvonala:** Használd az AZD **1.37.0 vagy újabb verzióját**, telepítsd a csomagot a `azd ext install microsoft.foundry`segítségével, és használd a Python **3.13+** és az aktuális **uv** verziót a hosztolt ügynökmintához. A kódtelepítési mód távolról végzi az összeállítást, ezért nincs szükség helyi Docker-buildre. A Foundry-engedélyekre, a regionális modell-elérhetőségre és a kvótára továbbra is szükség van; lásd a [hosztolt ügynök beállítását](../chapter-02-ai-development/microsoft-foundry-integration.md#1-prepare-and-initialize).

## Telepítési módszerek

### Windows

#### 1. lehetőség: Windows Package Manager (Ajánlott)
```cmd
winget install microsoft.azd
```

#### 2. lehetőség: PowerShell-telepítőszkript
```powershell
# Useful when winget is unavailable
powershell -ex AllSigned -c "Invoke-RestMethod 'https://aka.ms/install-azd.ps1' | Invoke-Expression"
```

#### 3. lehetőség: Chocolatey
```cmd
choco install azd
```

#### 4. lehetőség: Kézi telepítés
1. Töltsd le a legújabb kiadást innen: [GitHub](https://github.com/Azure/azure-dev/releases)
2. Bontsd ki ide: `C:\Program Files\azd\`
3. Add hozzá a PATH környezeti változóhoz

### macOS

#### 1. lehetőség: Homebrew (Ajánlott)
```bash
brew tap azure/azd
brew install azd
```

#### 2. lehetőség: Telepítőszkript
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### 3. lehetőség: Kézi telepítés
Töltsd le a macOS-architektúrádnak megfelelő archívumot innen: [a kiadás fájljai](https://github.com/Azure/azure-dev/releases)bontsd ki, majd add hozzá a `azd` bináris fájlt a `PATH`.

### Linux

#### 1. lehetőség: Telepítőszkript (Ajánlott)
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### 2. lehetőség: Csomagkezelők

**Kézi telepítés a kiadás fájljaiból:**
```bash
# Download the latest archive for your Linux architecture from:
# https://github.com/Azure/azure-dev/releases
# Then extract it and add the azd binary to your PATH.
```

### GitHub Codespaces

Egyes Codespaces- és fejlesztőikonténer-környezetek már tartalmazzák a következőt: `azd`de ellenőrizd ezt, ne vedd biztosra:

```bash
azd version
```

Ha a `azd` hiányzik, telepítsd a környezethez tartozó szabványos szkripttel.

### Docker

```bash
# Run azd in a container
docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest

# Create an alias for easier use
alias azd='docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest azd'
```

Ez az ideiglenes konténer nem őrzi meg a bejelentkezési állapotot az egyes futtatások között. Ismételt üzembe helyezésekhez használd a [fejlesztőikonténer-beállítást](dev-containers.md); a konténeres buildekhez olyan Docker-démonra is szükség van, amely a konténerből elérhető.

## ✅ Telepítés ellenőrzése

A telepítés után ellenőrizd, hogy az azd megfelelően működik-e:

```bash
# Check version
azd version

# View help
azd --help

# List available templates
azd template list
```

Várt kimenet:
```
azd version 1.x.x (commit xxxxxx)
```

**Megjegyzés**: A tényleges verziószám eltérő lehet. A legújabb verzióért tekintsd meg az [Azure Developer CLI kiadásait](https://github.com/Azure/azure-dev/releases) .

**✅ Telepítési ellenőrzőlista:**
- [ ] `azd version` hibamentesen megjeleníti a verziószámot
- [ ] `azd --help` megjeleníti a parancsdokumentációt
- [ ] `azd template list` megjeleníti az elérhető sablonokat
- [ ] Létrehozhatsz egy tesztkönyvtárat, és futtathatod a következőt: `azd init` sikeresen

**Ha minden ellenőrzés sikeres, folytathatod ezzel: [Az első projekted](first-project.md)!**

## Hitelesítés beállítása

### Ajánlott kezdő beállítás

Az AZD-központú munkafolyamatokhoz jelentkezz be ezzel: `azd auth login`.

```bash
# Required for AZD commands such as azd up
azd auth login

# Verify AZD authentication status
azd auth login --check-status
```

Csak akkor jelentkezz be az Azure CLI-vel, ha a tanfolyam során saját magad szeretnéd futtatni az `az` parancsokat.

### Azure CLI-hitelesítés (Nem kötelező)
```bash
# Install Azure CLI if not already installed
# Windows: winget install Microsoft.AzureCLI
# macOS: brew install azure-cli
# Linux: see the Azure CLI install docs for your distribution

# Login to Azure
az login

# Verify authentication
az account show
```

### Melyik bejelentkezési folyamatot használd?

- Használd a `azd auth login` lehetőséget, ha a kezdő AZD-útvonalat követed, és főként a `azd` parancsokat futtatod.
- Használd a `az login` lehetőséget is, ha olyan Azure CLI-parancsokat szeretnél futtatni, mint a `az account show` vagy közvetlenül szeretnéd megvizsgálni az erőforrásokat.
- Ha egy gyakorlat az `azd` és a `az` parancsokat is tartalmazza, futtasd le mindkét bejelentkezési parancsot egyszer az elején.

### Eszközkódos hitelesítés
Ha böngésző nélküli rendszert használsz, vagy problémád van a böngészővel:
```bash
azd auth login --use-device-code
```

### Szolgáltatásnév (CI/CD)
Automatizált környezetekhez:
```bash
azd auth login \
  --client-id "<client-id>" \
  --client-secret "<client-secret>" \
  --tenant-id "<tenant-id>"
```

### A teljes beállítás ellenőrzése

Ha gyorsan ellenőriznéd, hogy minden készen áll-e az 1. fejezet megkezdése előtt:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

## Konfiguráció

### Globális konfiguráció
```bash
# Set default subscription
azd config set defaults.subscription "<subscription-id>"

# Set default location
azd config set defaults.location eastus2

# View all configuration
azd config show
```

### Környezeti változók
Add hozzá a rendszerhéj profiljához (`.bashrc`, `.zshrc`, `.profile`):
```bash
# Azure configuration
export AZURE_SUBSCRIPTION_ID="your-subscription-id"
export AZURE_LOCATION="eastus2"

# Enable diagnostics per command rather than relying on undocumented variables
azd version --debug
```

## IDE-integráció

### Visual Studio Code
Telepítsd az Azure Developer CLI-bővítményt:
1. Nyisd meg a VS Code-ot
2. Nyisd meg a bővítményeket (Ctrl+Shift+X)
3. Keress rá erre: „Azure Developer CLI”
4. Telepítsd a bővítményt

Funkciók:
- IntelliSense az azure.yaml fájlhoz
- Integrált terminálparancsok
- Sablonok böngészése
- Üzembe helyezések figyelése

### GitHub Codespaces
Hozz létre egy `.devcontainer/devcontainer.json`:
```json
{
  "name": "Azure Developer CLI",
  "image": "mcr.microsoft.com/devcontainers/base:ubuntu",
  "features": {
    "ghcr.io/azure/azure-dev/azd:latest": {}
  },
  "postCreateCommand": "azd version"
}
```

### IntelliJ/JetBrains
1. Telepítsd az Azure-bővítményt
2. Állítsd be az Azure-hitelesítő adatokat
3. Használd az integrált terminált az azd-parancsokhoz

## 🐛 Telepítési hibák elhárítása

### Gyakori problémák

#### Hozzáférés megtagadva (Windows)
```powershell
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### PATH-problémák
Add hozzá manuálisan az azd-t a PATH-hoz:

**Windows:**
```cmd
setx PATH "%PATH%;C:\Program Files\azd\"
```

**macOS/Linux:**
```bash
echo 'export PATH=$PATH:/usr/local/bin' >> ~/.bashrc
source ~/.bashrc
```

#### Hálózat/Proxyproblémák
```bash
# Configure standard proxy environment variables for the current Bash session
export HTTP_PROXY="http://proxy:8080"
export HTTPS_PROXY="http://proxy:8080"
# Use your organization's trusted CA configuration; do not disable TLS validation.
```

#### Verzióütközések
```bash
# Remove old installations
# Windows: winget uninstall microsoft.azd
# macOS: brew uninstall azd
# Linux: remove the previous azd binary or symlink before reinstalling

# Clean configuration
rm -rf ~/.azd
```

### További segítség kérése
```bash
# Enable debug logging
azd show --debug

# View current configuration
azd config show

# View current deployment status
azd show
```

## Az azd frissítése

### Frissítések ellenőrzése
Az azd figyelmeztet, ha újabb kiadás érhető el, az aktuális buildet pedig a következő paranccsal ellenőrizheted:
```bash
azd version
```

### Kézi frissítések

**Windows (winget):**
```cmd
winget upgrade microsoft.azd
```

**macOS (Homebrew):**
```bash
brew upgrade azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

## 💡 Gyakran ismételt kérdések

<details>
<summary><strong>Mi a különbség az azd és az az CLI között?</strong></summary>

**Azure CLI (az)**: Alacsony szintű eszköz egyedi Azure-erőforrások kezelésére
- `az webapp create`, `az storage account create`
- Egyszerre egy erőforrás
- Az infrastruktúra-kezelésre összpontosít

**Azure Developer CLI (azd)**: Magas szintű eszköz teljes alkalmazások üzembe helyezésére
- `azd up` a teljes alkalmazást telepíti az összes erőforrással együtt
- Sablonalapú munkafolyamatok
- A fejlesztői hatékonyságra összpontosít

**Függetlenek egymástól**: Az azd alapértelmezés szerint saját hitelesítést használ. Csak akkor telepítsd az Azure CLI-t és jelentkezz be vele, ha `az` parancsokat futtatsz, vagy kifejezetten a `azd config set auth.useAzCliAuth true`.
</details>

<details>
<summary><strong>Használhatom az azd-t meglévő Azure-erőforrásokkal?</strong></summary>

Igen! A következőket teheted:
1. Meglévő erőforrásokat importálhatsz az azd-környezetekbe
2. Meglévő erőforrásokra hivatkozhatsz a Bicep-sablonjaidban
3. Az azd-t új üzembe helyezésekhez használhatod meglévő infrastruktúra mellett

Részletekért lásd a [Konfigurációs útmutatót](../chapter-03-configuration/configuration.md) .
</details>

<details>
<summary><strong>Működik az azd az Azure Governmenttel vagy az Azure Chinával?</strong></summary>

Igen, konfiguráld a felhőt:
```bash
# Azure Government (azd)
azd config set cloud.name AzureUSGovernment
azd auth login

# Azure China (alternative)
azd config set cloud.name AzureChinaCloud
azd auth login
```

Ha az Azure CLI-t is használod, külön konfiguráld a `az cloud set --name ...` beállítását. A sablonszolgáltatások és a modellek elérhetősége felhőnként eltérő.
</details>

<details>
<summary><strong>Használhatom az azd-t CI/CD-folyamatokban?</strong></summary>

Természetesen! Az azd automatizálásra készült:
- GitHub Actions-integráció
- Azure DevOps-támogatás
- Szolgáltatásnév-alapú hitelesítés
- Interaktív beavatkozást nem igénylő mód

Lásd az [Üzembe helyezési útmutatót](../chapter-04-infrastructure/deployment-guide.md) a CI/CD-munkafolyamatokhoz.
</details>

<details>
<summary><strong>Mennyibe kerül az azd használata?</strong></summary>

Maga az azd **teljesen ingyenes** és nyílt forráskódú. Csak a következőkért kell fizetned:
- Az általad üzembe helyezett Azure-erőforrások
- Az Azure-használat költségei (számítási kapacitás, tárhely stb.)

Használd a `azd provision --preview` parancsot a tervezett erőforrások megtekintéséhez, majd becsüld meg a költségüket az [Azure díjkalkulátorral](https://azure.microsoft.com/pricing/calculator/). Az előnézet nem számítja ki az árakat.
</details>

## Következő lépések

1. **Fejezd be a hitelesítés beállítását**: Győződj meg róla, hogy hozzáférsz az Azure-előfizetésedhez
2. **Próbáld ki az első üzembe helyezést**: Kövesd az [Első projekt útmutatóját](first-project.md)
3. **Fedezd fel a sablonokat**: Böngészd át az elérhető sablonokat ezzel: `azd template list`
4. **Állítsd be az IDE-t**: Készítsd elő a fejlesztői környezetedet

## Támogatás

Ha problémába ütközöl:
- [Hivatalos dokumentáció](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Problémák bejelentése](https://github.com/Azure/azure-dev/issues)
- [Közösségi beszélgetések](https://github.com/Azure/azure-dev/discussions)
- [Azure-támogatás](https://azure.microsoft.com/support/)
- [**Azure Agent Skills**](https://skills.sh/microsoft/github-copilot-for-azure) – Kérj útmutatást az Azure-parancsokhoz közvetlenül a szerkesztődben ezzel: `npx skills add microsoft/github-copilot-for-azure`

---

**Fejezetnavigáció:**
- **📚 Tanfolyam kezdőlapja**: [AZD kezdőknek](../../README.md)
- **📖 Aktuális fejezet**: 1. fejezet – Alapok és gyors kezdés
- **⬅️ Előző**: [Az AZD alapjai](azd-basics.md) 
- **➡️ Következő**: [Az első projekted](first-project.md)
- **🚀 Következő fejezet**: [2. fejezet: MI-központú fejlesztés](../chapter-02-ai-development/microsoft-foundry-integration.md)

**✅ Telepítés kész!** Folytasd ezzel: [Az első projekted](first-project.md) az azd-vel történő fejlesztés megkezdéséhez.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->