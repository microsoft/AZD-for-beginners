# Bring Your Own App - Az azd hozzáadása egy meglévő projekthez

**Fejezet navigáció:**
- **📚 Tanfolyam kezdőlapja**: [AZD kezdőknek](../../README.md)
- **📖 Jelenlegi fejezet**: 1. fejezet - Alapok és gyors kezdés
- **⬅️ Előző**: [Az első projekted](first-project.md)
- **➡️ Következő**: [Dev Containers és Codespaces](dev-containers.md)

> Parancs- és konfigurációs áttekintés célja: `azd 1.37.2` (2026. november). A generált fájlok a felismert alkalmazástól függnek; az Azure-telepítés nem történt meg ebben az áttekintésben.

## Bevezetés

A [Az első projekted](first-project.md) fejezetben egy sablonból kiindulva telepítettél alkalmazást. De a legtöbbször már *van* egy alkalmazásod – egy Node.js API, egy Python Flask szolgáltatás, egy .NET webalkalmazás – amely egy mappában ül a gépeden. Ez a lecke megmutatja, hogyan lehet hozzáadni az azd-t a meglévő kódhoz, hogy aztán sablon nélkül telepíthesd `azd up` segítségével.

## Tanulási célok

A lecke végére képes leszel:
- Megérteni az azd projekt elindításának három módját
- Lefuttatni `azd init` egy meglévő kódbázison belül
- Megérteni, hogy mit csinál az `azure.yaml` és az `infra/` mappa az alkalmazásod számára
- Tudni, mikor engedd, hogy azd infrastruktúrát generáljon, és mikor írj sajátot
- Telepíteni a meglévő alkalmazásodat Azure-ra `azd up` segítségével

## Tanulási eredmények

A lecke elvégzése után képes leszel:
- Inicializálni az azd-t egy már meglévő projektben
- Elolvasni és szerkeszteni egy alapvető `azure.yaml` fájlt
- Előállítani kezdő infrastruktúrát `azd infra generate`-tel
- Megválasztani egy megfelelő Azure hosztot az alkalmazásodhoz
- Telepíteni és eltakarítani a saját alkalmazásodat

---

## Három mód az azd projekt elindítására

| Kiindulópont | Parancs | Mikor használd |
|----------------|---------|-------------|
| **Sablonból** | `azd init --template <name> .` (üres mappa) | Tanuláshoz vagy új alkalmazás indításához egy bevált mintából |
| **A meglévő kódodból** | `azd init` (a projekt mappádban) | Már van alkalmazásod, és telepíteni szeretnéd |
| **Git tárolóból** | `azd init --from-code` (egy klónozott tárolóban) | Az azd használatba vétele egy meglévő tárolóhoz |

Az első lehetőséget már gyakoroltad. Ez a lecke a másodikra fókuszál – a leggyakoribb valós forgatókönyvre.

---

## 1. lépés: Futtasd az `azd init`-t a projektedben

Nyiss meg egy terminált **a meglévő projektmappádban** és futtasd:

```bash
cd my-existing-app
azd init
```

Az azd megkérdezi, hogyan szeretnéd inicializálni. Válaszd:

```
? How do you want to initialize your app?
> Use code in the current directory
  Select a template
```

Válaszd a **"Használja a kódot a jelenlegi könyvtárban."** lehetőséget. Az azd ezután átvizsgálja a mappádat, észleli a nyelvet és a keretrendszert, és egy hosztot javasol.

### Amit az azd észlel

Az azd megkeresi az alkalmazás jeleit, mint például `package.json`, `requirements.txt`, `pom.xml`, `*.csproj` vagy egy `Dockerfile`. A kódból induló folyamat nem egy általános hoszt-választó varázsló minden támogatott telepítési célponthoz:

| Az alkalmazásod | Valószínűleg észlelt hoszt |
|----------|----------------------|
| Támogatott Node.js / Python / .NET webalkalmazás | Jellemzően Azure Container Apps; ellenőrizd a generált definíciót |
| Konténerizált alkalmazás (`Dockerfile`) | Azure Container Apps |
| Function app vagy Static Web Apps projekt | Használj hozzáillő sablont vagy írj saját `azure.yaml` és infrastruktúrát, ha a kódból induló út nem támogatja az elrendezésedet |

Erősítsd meg az észlelt szolgáltatást, és az azd legenerálja a szükséges fájlokat.

---

## 2. lépés: Értsd meg, mit hozott létre az azd

Az init után nézd meg `azure.yaml`-t. A generált infrastruktúra folyamata implicit módon is kezelheti az infrastruktúrát, amíg nem futtatod `azd infra generate`-t; ne feltételezd, hogy az `infra/` már létezik:

```
my-existing-app/
├── azure.yaml          # ← NEW: tells azd what to deploy and where
├── infra/              # Materialized with azd infra generate when using implicit infrastructure
│   ├── main.bicep
│   └── main.parameters.json
├── src/ (your code)    # unchanged
└── ...                 # your existing files, untouched
```

### `azure.yaml` — a projekt definíciója

Ez az azd projekt magja. A következő **illustratív App Service definíció** illeszkedő App Service infrastruktúrát igényel; nem indok a generált Container Apps hoszt megváltoztatására infrastruktúra módosítása nélkül:

```yaml
# azure.yaml
name: my-existing-app
services:
  web:
    project: ./src           # path to your app code
    language: js             # js | python | dotnet | java
    host: appservice         # appservice | containerapp | function | staticwebapp
```

Az `services` blokk a kulcsfontosságú rész: minden bejegyzés leképezi a kódod egy mappáját egy Azure hosztra. Ha az alkalmazásodnak van frontendje és API-ja is, akkor két szolgáltatásod lesz.

### `infra/` — az Azure erőforrásaid kódként

Az `infra/` mappa tartalmazza azokat a Bicep fájlokat, amelyek az alkalmazásod számára szükséges Azure erőforrásokat definiálják (például az App Service, az adatbázis stb.). Nem kell ezeket kézzel írnod — az azd létrehoz egy működő kezdőpontot. Később *szerkesztheted* őket, hogy új erőforrásokat adj hozzá vagy szigorítsd a biztonságot (erről részletesen a [4. fejezetben](../chapter-04-infrastructure/README.md)).

> **Tipp:** Szeretnéd látni vagy testreszabni a generált infrastruktúrát a telepítés előtt? Futtasd az `azd infra generate` parancsot (elérhető `azd infra synth` néven is), hogy az IaC-t lemezre írd, így átnézheted és verziókezelheted.

---

## 3. lépés: Kötelező konfiguráció beállítása

Ha az alkalmazásodnak beállításokra vagy titkokra van szüksége (például kapcsolati karakterlánc, API-kulcs), ne kódold ezeket be közvetlenül. Használd a környezeti értékeket:

```bash
# Create an environment
azd env new dev

# Set a non-secret value
azd env set API_VERSION 1.0.0
```

Ez csak helyi értéket tárol. Ahhoz, hogy az alkalmazást befolyásolja, explicit módon használd fel az infrastruktúra paramétereiben, egy támogatott szolgáltatásbeállításban vagy egy hook-ként; tetszőleges változó beállítása nem konfigurálja a telepített futtatókörnyezetet.

Igazi titkok esetén tárold őket a Key Vault-ban, és hivatkozz rájuk az infrastruktúrádból – lásd a [3. fejezet: Konfiguráció és hitelesítés](../chapter-03-configuration/authsecurity.md) részt.

---

## 4. lépés: Telepítés

Használd most ugyanazt a munkafolyamatot, amit már ismersz:

```bash
# Authenticate (required for azd)
azd auth login

# Preview the resources that will be created
azd provision --preview

# Provision infrastructure and deploy your code
azd up
```

Amikor befejeződik, az azd kiírja az alkalmazásod URL-jét. Ellenőrizd ugyanúgy, mint bármely azd alkalmazás esetén:

```bash
azd show           # show endpoints
azd monitor --logs # check logs if needed
```

---

## Gyakori első alkalommal jelentkező problémák

| Tünet | Valószínű ok | Javítás |
|---------|--------------|-----|
| azd nem észlelte az alkalmazásomat | Hiányzó manifest (pl. `package.json`) | Add hozzá a manifestet, vagy válaszd ki kézzel a hostot a `azd init` során |
| A build meghiúsul a `azd up` alatt | Az alkalmazásnak szüksége van build lépésre | Állítsd be az alkalmazás csomag scriptjeit vagy a szolgáltatás `prepackage` hook-ját; a telepítési kimenethez használj `dist`, ne `buildCommand`/`outputPath` |
| Az alkalmazás elindul, de hibákat ad vissza | Hiányzó konfiguráció/titok | Kösd be az értékeket a futó alkalmazás beállításaiba vagy egy Key Vault hivatkozásba; az `azd env set` önmagában nem elég |
| Rossz host lett kiválasztva | Az automatikus észlelés nem felel meg az igényeidnek | Módosítsd mind az `host:`-t, mind a megfelelő infrastruktúrát, vagy válassz hozzá illeszkedő sablont |

További információért lásd a [7. fejezet: Hibakeresés](../chapter-07-troubleshooting/README.md) részt.

---

## Takarítás

```bash
azd down --force --purge
```

---

## Összefoglaló

- Az `azd init` → **„Használd a jelenlegi könyvtár kódját”** az azd hozzáadását jelenti egy már meglévő alkalmazáshoz.
- Az `azure.yaml` leképezi a kódkönyvtáraidat Azure hosztokra; az `infra/` Bicep-ként definiálja az erőforrásokat.
- Az `azd infra generate` lehetővé teszi a generált infrastruktúra átnézését vagy testreszabását.
- Egyszer inicializálva a meglévő alkalmazásod pontosan ugyanazt az `azd up` / `azd down` munkafolyamatot használja, mint egy sablonalapú alkalmazás.

---

## 🔗 Navigáció

| Irány | Lecke |
|-----------|--------|
| **Előző** | [Az első projekted](first-project.md) |
| **Következő** | [Dev konténerek és Codespaces](dev-containers.md) |

## 📖 Kapcsolódó források

- [AZD Alapok](azd-basics.md)
- [4. fejezet: Infrastruktúra kódként](../chapter-04-infrastructure/README.md)
- [Konfiguráció & Hitelesítés](../chapter-03-configuration/authsecurity.md)
- [Parancs Gyorsmutató](../../resources/cheat-sheet.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->