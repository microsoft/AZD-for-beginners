# Első projekted – gyakorlati útmutató

**Fejezetnavigáció:**
- **📚 Tanfolyam kezdőlapja**: [AZD kezdőknek](../../README.md)
- **📖 Aktuális fejezet**: 1. fejezet – Alapok és gyors kezdés
- **⬅️ Előző**: [Telepítés és beállítás](installation.md)
- **➡️ Következő**: [Saját alkalmazás használata](bring-your-own-app.md)
- **🚀 Következő fejezet**: [2. fejezet: AI-központú fejlesztés](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Bevezetés

Üdvözlünk az első Azure Developer CLI-projektedben! Egy teendőkezelő alkalmazást fogsz üzembe helyezni React frontenddel, Node.js API-val és Azure Cosmos DB-vel. A sablon megtartja a korábbi nevét `todo-nodejs-mongo`; a jelenlegi infrastruktúrája a Cosmos DB for NoSQL-t használja, ezért nézd meg a letöltött README-fájlt, és `infra/` ne következtess az adatbázis API-jára a névből.

> Ellenőrizve a `azd 1.37.2` és a nyilvános sablon alapján 2026 novemberében. Az alábbi példák Bash-t használnak; a JSON-adatok kinyeréséhez szükség van a `jq`segédprogramra is. Az Azure-üzembe helyezések költségekkel járnak; az ellenőrzés során nem hajtottunk végre ilyeneket.

> **Figyelmeztetés archivált sablonra (2026-12-10):** A jelen útmutatóban történetileg használt külső `todo-*` adattárak
> már archiválva vannak. A függőségeik/futtatókörnyezetének
> kompatibilitását a tanfolyam jelenlegi mintatesztjei nem ellenőrzik. Karbantartott, első üzembe helyezéshez
> kövesd a
> [helyi Flask API-útmutatót](../../examples/container-app/simple-flask-api/README.md).
> Az alábbi régebbi sablonparancsokat ne tekintsd jelenleg ajánlott megoldásnak.

## Tanulási célok

Az útmutató elvégzésével a következőkre leszel képes:
- Elsajátítod az azd-projekt sablonokkal történő inicializálásának munkafolyamatát
- Megérted az Azure Developer CLI projektstruktúráját és konfigurációs fájljait
- Teljes alkalmazás-üzembe helyezést hajtasz végre az Azure-ban, az infrastruktúra kiépítésével együtt
- Alkalmazásfrissítési és újratelepítési stratégiákat valósítasz meg
- Több környezetet kezelsz fejlesztéshez és előkészítéshez
- Erőforrás-törlési és költségkezelési gyakorlatokat alkalmazol

## Tanulási eredmények

A tananyag elvégzése után képes leszel a következőkre:
- Önállóan inicializálod és konfigurálod az azd-projekteket sablonokból
- Hatékonyan navigálsz az azd-projektstruktúrákban, és módosítod azokat
- Teljes veremű alkalmazásokat helyezel üzembe az Azure-ban egyetlen paranccsal
- Elhárítod a gyakori üzembehelyezési és hitelesítési problémákat
- Több Azure-környezetet kezelsz az üzembe helyezés különböző szakaszaihoz
- Folyamatos üzembehelyezési munkafolyamatokat valósítasz meg az alkalmazásfrissítésekhez

## Első lépések

### Előfeltételek ellenőrzőlistája
- ✅ Az Azure Developer CLI telepítve van ([Telepítési útmutató](installation.md))
- ✅ Az AZD-hitelesítés megtörtént ezzel: `azd auth login`
- ✅ A Git telepítve van a rendszereden
- ✅ Node.js 22 LTS (vagy a letöltött sablon által megkövetelt támogatott verzió)
- ✅ Visual Studio Code (ajánlott)

A folytatás előtt futtasd a beállítás-ellenőrzőt az adattár gyökérkönyvtárából:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### A beállítás ellenőrzése
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Az opcionális Azure CLI-hitelesítés ellenőrzése

```bash
az account show
```

### A Node.js-verzió ellenőrzése
```bash
node --version
```

## 1. lépés: Sablon kiválasztása és inicializálása

Kezdjük egy népszerű teendőkezelő-alkalmazássablonnal, amely React frontenddel és Node.js API-backenddel rendelkezik.

```bash
# Browse available templates
azd template list

# Initialize the todo app template
mkdir my-first-azd-app
cd my-first-azd-app
azd init --template todo-nodejs-mongo .

# Follow the prompts:
# - Enter an environment name: "dev"
# - Choose a subscription (if you have multiple)
# - Choose a region: "East US 2" (or your preferred region)
```

### Mi történt?
- A sablonkód letöltődött a helyi könyvtáradba
- Létrehozott egy `azure.yaml` fájlt, amely tartalmazza a szolgáltatásdefiníciókat
- Beállította az infrastruktúra kódját az `infra/` könyvtárban
- Létrehozott egy környezetkonfigurációt

## 2. lépés: A projektstruktúra áttekintése

Nézzük meg, mit hozott létre nekünk az azd:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

A következőket kell látnod:
```
my-first-azd-app/
├── .azure/
│   ├── config.json              # Selected local environment
│   └── dev/                     # Environment-specific files
├── .devcontainer/               # Development container config
├── .github/workflows/           # GitHub Actions CI/CD
├── .vscode/                     # VS Code settings
├── infra/                       # Infrastructure as code (Bicep)
│   ├── main.bicep              # Main infrastructure template
│   ├── main.parameters.json     # Parameters for deployment
│   └── app/                    # Application infrastructure modules
├── src/
│   ├── api/                    # Node.js backend API
│   │   ├── src/               # API source code
│   │   └── package.json       # Node.js dependencies
│   └── web/                   # React frontend
│       ├── src/               # React source code
│       └── package.json       # React dependencies
├── azure.yaml                  # azd project configuration
└── README.md                   # Project documentation
```

### Fontos fájlok áttekintése

**azure.yaml** – Az azd-projekted központi eleme:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** – Infrastruktúra-definíció:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## 3. lépés: A projekt testreszabása (Nem kötelező)

Az üzembe helyezés előtt testreszabhatod az alkalmazást:

### A frontend módosítása
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Végezz el egy egyszerű módosítást:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Környezeti változók beállítása
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

Ez a két egyéni érték csak a helyi tárolást szemlélteti. Az alapértelmezett sablon nem használja a `WEBSITE_TITLE` vagy a `API_VERSION`értékeket, ezért ezek nem módosítják az alkalmazást. A fenti, forráskódban végzett konkrét módosítás megváltoztatja a megjelenített címet.

## 4. lépés: Üzembe helyezés az Azure-ban

Most jön az izgalmas rész – helyezzünk üzembe mindent az Azure-ban!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Mi történik az üzembe helyezés során?

A munkafolyamat kiépíti az infrastruktúrát, csomagolja, majd/üzembe helyezi a kódot. A pontos sorrend a következővel szabható testre: `workflows.up` a `azure.yaml`fájlban; ez a sablon először a kiépítést, majd az üzembe helyezést végzi. Ne feltételezd, hogy minden sablon ugyanazt a fázissorrendet használja.

### Várható kimenet
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## 5. lépés: Az alkalmazás tesztelése

### Az alkalmazás megnyitása
Kattints az üzembehelyezési kimenetben megadott URL-re, vagy kérd le bármikor:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### A teendőkezelő alkalmazás tesztelése
1. **Teendő hozzáadása** – Kattints a „Teendő hozzáadása” gombra, és írj be egy feladatot
2. **Megjelölés késznek** – Jelöld be az elkészült feladatokat
3. **Elemek törlése** – Távolítsd el a már nem szükséges teendőket

### Az alkalmazás figyelése
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Az üzembe helyezés ellenőrzése

Mielőtt továbbmennél, végezd el ezt a gyors ellenőrzőlistát, hogy megbizonyosodj arról, valóban minden működik – ne feltételezd, hogy az „üzembe helyezés sikerült” azt jelenti, hogy „az alkalmazás működik”:

```bash
# 1. Confirm the endpoint exists and is reachable
azd show

# 2. Smoke-test the endpoint (expects HTTP 200)
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
curl --fail --show-error --location "$WEB_URL"

# 3. Test the API's actual list route (the template has no /health route)
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail --show-error "$API_URL/lists"
```

**Az üzembe helyezés akkor tekinthető ellenőrzöttnek, ha:**
- ✅ `azd show` elérhető végpont URL-jét jeleníti meg
- ✅ Az URL hiba nélkül megnyílik a böngésződben
- ✅ Az alapvető funkciók működnek (hozzáadás/befejezés/egy teendő törlése)
- ✅ `azd monitor --logs` hiba nélkül jelzi a beérkező kéréseket

Ha valamelyik ellenőrzés sikertelen, ugorj ide: [7. fejezet: Hibaelhárítás](../chapter-07-troubleshooting/README.md).

## 6. lépés: Módosítások és újratelepítés

Végezzünk el egy módosítást, és nézzük meg, milyen egyszerű frissíteni az alkalmazást:

### Az API módosítása
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Egyéni válaszfejléc hozzáadása:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Csak a kódmódosítások üzembe helyezése
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## 7. lépés: Több környezet kezelése

Hozz létre egy előkészítési környezetet a módosítások élesítés előtti teszteléséhez:

```bash
# Create a new staging environment
azd env new staging

# Deploy to staging
azd up

# Switch back to dev environment
azd env select dev

# List all environments
azd env list
```

### Környezetek összehasonlítása
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## 8. lépés: Erőforrások törlése

Ha befejezted a kísérletezést, töröld az erőforrásokat a további költségek elkerülése érdekében:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Hagyományos és AI-alapú alkalmazás: ugyanaz a munkafolyamat

Most üzembe helyeztél egy hagyományos webalkalmazást. De mi lenne, ha inkább egy AI-alapú alkalmazást szeretnél üzembe helyezni – például egy Microsoft Foundry-modellekre épülő csevegőalkalmazást?

A jó hír az, hogy **a munkafolyamat ugyanaz.**

| Lépés | Hagyományos teendőkezelő alkalmazás | AI-csevegőalkalmazás |
|------|-----------------|-------------|
| Inicializálás (üres könyvtár) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Hitelesítés | `azd auth login` | `azd auth login` |
| Üzembe helyezés | `azd up` | `azd up` |
| Figyelés | `azd monitor` | `azd monitor` |
| Törlés | `azd down --force --purge` | `azd down --force --purge` |

Az életciklus-parancsok azonosak, de az előfeltételek eltérnek. Egy AI-sablonhoz modellhozzáférésre, regionális kvótára, adatbetöltésre és további konfigurációra lehet szükség. Üzembe helyezés előtt olvasd el a README-fájlt; az `azd up` nem tudja pótolni a hiányzó engedélyeket vagy kvótát.

Ez az azd alapelve: **egy munkafolyamat, bármilyen számítási feladat.** Az ebben az útmutatóban gyakorolt készségek – inicializálás, üzembe helyezés, figyelés, újratelepítés és törlés – ugyanúgy alkalmazhatók AI-alkalmazásokra és ügynökökre is.

---

## A tanultak összefoglalása

Gratulálunk! Sikeresen elvégezted a következőket:
- ✅ Inicializáltál egy azd-projektet sablonból
- ✅ Áttekintetted a projektstruktúrát és a fontos fájlokat
- ✅ Üzembe helyeztél egy teljes veremű alkalmazást az Azure-ban
- ✅ Módosítottad a kódot, majd újra üzembe helyezted az alkalmazást
- ✅ Több környezetet kezeltél
- ✅ Törölted az erőforrásokat

## 🎯 Készségek ellenőrzése – gyakorlatok

### 1. gyakorlat: Másik sablon üzembe helyezése (15 perc)
**Cél**: Az azd init és az üzembehelyezési munkafolyamat magabiztos használatának bemutatása

```bash
# Try Python + MongoDB stack
mkdir todo-python && cd todo-python
azd init --template todo-python-mongo .
azd up

# Verify deployment
azd show
curl --fail "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Clean up
azd down --force --purge
```

**Sikerkritériumok:**
- [ ] Az alkalmazás hiba nélkül üzembe helyeződik
- [ ] Az alkalmazás URL-je megnyitható a böngészőben
- [ ] Az alkalmazás megfelelően működik (hozzáadni/teendőket törölni)
- [ ] Minden erőforrást sikeresen töröltél

### 2. gyakorlat: Konfiguráció testreszabása (20 perc)
**Cél**: A helyi környezetiérték-tárolás gyakorlása anélkül, hogy összetévesztenéd a futásidejű konfigurációval

```bash
# Return to your original my-first-azd-app directory first

# Create custom environment
azd env new custom-config

# Set custom variables
azd env set APP_TITLE "My Custom Todo App"
azd env set API_VERSION "2.0.0"
azd env set ENABLE_DEBUG "true"

# Verify variables
azd env get-values | grep APP_TITLE

# Check one value exactly; expected: My Custom Todo App
azd env get-value APP_TITLE
```

**Sikerkritériumok:**
- [ ] Az egyéni környezet sikeresen létrejött
- [ ] A környezeti változók be vannak állítva, és lekérdezhetők
- [ ] `azd env get-value APP_TITLE` kiírja `My Custom Todo App`
- [ ] Meg tudod magyarázni, hogy ezek az értékek miért nem módosítják az alapértelmezett alkalmazást, hacsak a kód vagy az/infrastruktúra nem használja őket

### 3. gyakorlat: Többkörnyezetes munkafolyamat (25 perc)
**Cél**: A környezetkezelés és az üzembehelyezési stratégiák elsajátítása

```bash
# Create dev environment
azd env new dev-$(whoami)
azd env set ENVIRONMENT_TYPE dev
azd env set LOG_LEVEL debug
azd up

# Note dev URL
DEV_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Dev: $DEV_URL"

# Create staging environment
azd env new staging-$(whoami)
azd env set ENVIRONMENT_TYPE staging
azd env set LOG_LEVEL info
azd up

# Note staging URL
STAGING_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Staging: $STAGING_URL"

# Compare environments
azd env list

# Test both environments
curl --fail "$DEV_URL"
curl --fail "$STAGING_URL"

# Clean up both
azd env select dev-$(whoami) && azd down --force --purge
azd env select staging-$(whoami) && azd down --force --purge
```

**Sikerkritériumok:**
- [ ] Két környezetet hoztál létre eltérő konfigurációval
- [ ] Mindkét környezet sikeresen üzembe helyeződött
- [ ] A környezetek között a következővel tudsz váltani: `azd env select`
- [ ] A környezeti változók eltérnek a környezetek között
- [ ] Mindkét környezetet sikeresen törölted

## 📊 Haladásod

**Ráfordított idő**: ~60–90 perc  
**Elsajátított készségek**:
- ✅ Sablonalapú projektinicializálás
- ✅ Azure-erőforrások kiépítése
- ✅ Alkalmazás-üzembehelyezési munkafolyamatok
- ✅ Környezetkezelés
- ✅ Konfigurációkezelés
- ✅ Erőforrások törlése és költségkezelés

**Következő szint**: Készen állsz a következőre: [Konfigurációs útmutató](../chapter-03-configuration/configuration.md) a haladó konfigurációs minták megismeréséhez!

## Gyakori problémák hibaelhárítása

### Hitelesítési hibák
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Üzembehelyezési hibák
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Erőforrásnév-ütközések
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Port- és/hálózati problémák
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Következő lépések

Most, hogy befejezted az első projektedet, ismerkedj meg ezekkel a haladó témakörökkel:

### 1. Az infrastruktúra testreszabása
- [Infrastruktúra kódként](../chapter-04-infrastructure/provisioning.md)
- [Adatbázis-infrastruktúra hozzáadása](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. CI/CD/beállítása
- [Üzembehelyezési útmutató](../chapter-04-infrastructure/deployment-guide.md) – Teljes CI/CD/munkafolyamatok
- [Az Azure Developer CLI dokumentációja](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) – Folyamatkonfiguráció

### 3. Éles környezetre vonatkozó bevált gyakorlatok
- [Üzembehelyezési útmutató](../chapter-04-infrastructure/deployment-guide.md) – Biztonság, teljesítmény és figyelés

### 4. További sablonok felfedezése
```bash
# Browse templates by category
azd template list --filter web
azd template list --filter api
azd template list --filter database

# Try different technology stacks
# Choose ONE in a new empty directory, not all three in the same project
azd init --template todo-python-mongo .
# azd init --template todo-csharp-sql .
# azd init --template todo-java-mongo .
```

## További források

### Tananyagok
- [Az Azure Developer CLI dokumentációja](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### Közösség és támogatás
- [Azure Developer CLI a GitHubon](https://github.com/Azure/azure-dev)
- [Azure fejlesztői közösség](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow – azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Sablonok és példák
- [Hivatalos sablongaléria](https://azure.github.io/awesome-azd/)
- [Közösségi sablonhozzájárulások](https://github.com/Azure/awesome-azd)
- [A teendőkezelő-sablon forráskódja](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Gratulálunk az első azd-projekted befejezéséhez!** Most már magabiztosan készíthetsz és helyezhetsz üzembe lenyűgöző alkalmazásokat az Azure-ban.

---

**Fejezetnavigáció:**
- **📚 Tanfolyam kezdőlapja**: [AZD kezdőknek](../../README.md)
- **📖 Aktuális fejezet**: 1. fejezet – Alapok és gyors kezdés
- **⬅️ Előző**: [Telepítés és beállítás](installation.md)
- **➡️ Következő**: [Saját alkalmazás használata](bring-your-own-app.md)
- **🚀 Következő fejezet**: [2. fejezet: AI-központú fejlesztés](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->