# Jelszó nélküli Azure OpenAI-csevegés

Ez a középhaladó példa létrehoz egy **dedikált Microsoft Foundry-fiókot, projektet,
és modelltelepítést**, majd egy Pythonos chat-parancssori felületet futtat a gépeden. Ehhez
Microsoft Entra-bejelentkezést és az OpenAI **v1 Responses API-t használ**. Nincs szükség API-kulcsra, jelszóra,
Key Vault-titokra vagy hosztolt csevegőalkalmazásra.

Az alapértelmezett érték `gpt-6.1-sol`, verzió `2026-09-29`, `GlobalStandard`, kapacitás: 10.
Az Azure modellkatalógusa ezt a verziót `GenerallyAvailable` -ként tüntette fel az East US 2 régióban
2026. december 10-én. Az elérhetőség és a kvóták az előfizetésétől függenek. Ellenőrizze
az aktuális katalógust és [a modell életciklusára vonatkozó útmutatást](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
az üzembe helyezés előtt; ne válasszon elavult vagy kivezetett verziókat.

## Amit megtanulsz

- Hozzon létre egy elkülönített Foundry-projektet és modellt az azd használatával/Bicep.
- Biztosítson hozzáférést a bejelentkezett identitásnak `Cognitive Services OpenAI User` hozzáférést.
- Használjon automatikus tokenfrissítést anélkül, hogy hitelesítő adatokat mentene az alkalmazásban.
- Tartsa helyben a beszélgetési előzményeket, és értelmezze a használatot költségek kitalálása nélkül.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Előfeltételek

Használja a legfrissebb stabil verziót [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
((ellenőrzött kiadás: **1.40.2**), az Azure CLI-t és a Pythont **3.11+**. Az üzembe helyezést végző fióknak
engedéllyel kell rendelkeznie Foundry-erőforrások, modelltelepítések és
szerepkör-hozzárendelések létrehozásához. A következtetéshez a bejelentkezett identitást használja a rendszer, nem pusztán az erőforrás-kezelési
engedélyeket.

```bash
azd auth login
az login
azd version
az version
```

Válaszd ki az egyes eszközökhöz használni kívánt előfizetést. Ne másolj tokeneket vagy fiók-
adatokat a forráskódba, képernyőképekre, hibajelentésekbe vagy PR-leírásokba.

## Üzembe helyezés és futtatás

A tároló gyökérkönyvtárából inicializáld a minta környezetét:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

A jóváhagyás előtt tekintse át az erőforrás- és szerepkör-hozzárendelési módosításokat. Nincsenek
alkalmazásszolgáltatások a(z) `azure.yaml`; `azd provision` hozza létre az infrastruktúrát.
A projekt neve `chat-learning` az újonnan létrehozott fiókon belül.

**Bash:**

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

**PowerShell:**

```powershell
$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT
$env:AZURE_OPENAI_MODEL = azd env get-value AZURE_OPENAI_MODEL
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r src\requirements.txt
python src\chat.py
```

Elvárt: megjelenik a modell neve és a tokenkorlát, majd a `You:`. Kérj egy
rövid köszöntést. A sikeres válasz szöveget és nem nulla tokenszámot tartalmaz.
Az SDK a `DefaultAzureCredential` és automatikusan frissíti a tokeneket.
A fiókon le van tiltva a helyi kulcsalapú hitelesítés.

Parancsok: `stats`, `clear`, és `quit`/`exit`. `clear` törli a beszélgetési előzményeket
de megőrzi a munkamenet-használat összesített értékeit. A kérések beállítják `store=False`; az alkalmazás
csak a memóriában tartja meg az előzményeit. Ez nem garantálja, hogy a szolgáltatás oldalán ne legyen semmilyen
naplózás vagy adatmegőrzés: tekintse át a szolgáltató adatkezelési irányelveit.

## Konfiguráció és költségek

| Futásidejű változó | Jelentés |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Kötelező HTTPS-erőforrás-végpont, API-útvonal nélkül |
| `AZURE_OPENAI_MODEL` | Telepítés neve; alapértelmezett érték `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Kimeneti keret az érveléssel együtt; alapértelmezett érték: 4096, tartomány: 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | Opcionális USD-díj 1000 bemeneti tokenenként |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | Opcionális USD-díj 1000 kimeneti tokenenként |

Állítsa be **mindkét** árat, vagy egyiket sem. Nélkülük a CLI a következő állapotot jelzi `not configured`,
nem pedig félrevezető, nulla dolláros becslést. Az árakat soha nem következteti ki egy telepítés
nevéből. A beállított becslések nem veszik figyelembe a gyorsítótárazott bemeneti kedvezményeket, az SKU-/és régióbeli
különbségeket, az újrapróbálkozásokat vagy az adókat; ellenőrizze [az aktuális árakat](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

Egy másik aktuális modell kiválasztásához módosítsa `openAIModelName`, `openAIModelVersion`,
és `openAICapacity` a `infra/main.bicep`, ellenőrizze a katalógus életciklusát/SKU/kvótáját, és
helyezze újra üzembe. Egy futásidejű modellváltozó csak egy meglévő telepítést választ ki.
A példa szándékosan kihagyja a hőmérsékletet, amelyet nem minden
következtetési modell támogat. A példa ezt használja `max_output_tokens` nem pedig a régi `max_tokens`.

## Ellenőrzés és hibaelhárítás

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Ezek szimulált regressziós tesztek, nem bizonyítékok a felhőben végzett inferenciára. Ellenőrizd az éles inferenciát
az üzembe helyezés után a CLI futtatásával. Teszteld a kontextust úgy, hogy megkéred, jegyezzen meg
`cedar`, majd megkérdezed, melyik szót adtad meg. A modell pontos megfogalmazása változhat.

- **403:** ellenőrizze a bejelentkezett bérlőt és `Cognitive Services OpenAI User` szerepkört;
  az új szerepkör-hozzárendelések érvénybe lépése több percet is igénybe vehet.
- **404:** ellenőrizze a végpontot, az üzembe helyezés nevét, a modell állapotát és a kiválasztott környezetet.
- **429:** várjon, és ellenőrizze a régió kvótáját. A sikertelen fordulók nem kerülnek be a helyi előzményekbe.
- **Hiányos válasz:** növelje a kimeneti tokenek keretét, vagy vizsgálja meg a tartalomszűrőket.
- **Hosszú beszélgetés:** használja `clear`; a példa nem rövidíti le a kontextust.

A nyilvános végpontok tanulási célból engedélyezettek. Adjon hozzá alkalmazásszintű hitelesítést, hálózati
szabályozást, kiértékelést, monitorozást és perzisztenciát, mielőtt hosztolt szolgáltatást építene.
Ez a projekt nem telepít ügynököket, automatikus átállást vagy éles környezetre való megerősítést.

## Tisztítás

Ebből a mintakönyvtárból tekintse át a pontos erőforrásokat, mielőtt megerősíti:

```bash
azd down
```

**Migrálás:** a korábbi verziók API-kulcs-alapú OpenAI-fiókot és Key
Vaultot hoznak létre. Ez a verzió egy másik, jelszó nélküli fiók/projekt-topológiát hoz létre.
Használj egy **új környezetet**, majd külön ellenőrizd és távolítsd el a régi környezetet;
a fokozatos újratelepítés nem törli automatikusan a régi trezor/titkait.

[v1 API és hitelesítés](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [Példák jegyzéke](../README.md) · [A kurzus főoldala](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->