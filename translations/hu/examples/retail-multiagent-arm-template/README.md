# Kiskereskedelmi Többügynökös Infrastruktúra Keret

**Fejlett architektúra példa — nem működő többügynökös alkalmazás.**

[Tanfolyam főoldala](../../README.md) ·
[5. fejezet](../../docs/chapter-05-multi-agent/README.md) ·
[Architektúra tervrajz](../retail-scenario.md)

## Amit ez telepít

Ez a könyvtár tartalmaz egy ARM sablont, paramétereket és egy Bash telepítő scriptet.
Nincs **`azure.yaml` vagy kiskereskedelmi alkalmazásforrás**.

| Erőforrás | Tényleges állapot az üzembe helyezés után |
|---|---|
| Elsődleges Azure OpenAI-fiók | `chat` telepítés, amely a `gpt-6.1-sol` verziót használja `2026-09-29`, `GlobalStandard` |
| Másodlagos OpenAI-fiók (nem kötelező) | `inventory` telepítés, modell: `gpt-5.4-mini` verzió: `2026-03-17`, `GlobalStandard` |
| Beágyazási fiók (nem kötelező) | `embedding` telepítés, `text-embedding-3-small` verzió: `1`, `GlobalStandard`; nincs indexelési folyamat |
| Értékelő OpenAI-fiók | `grader` telepítés, modell: `gpt-6.1-sol` verzió: `2026-09-29`, `GlobalStandard`; nincs kiértékelő |
| AI Search | Üres szolgáltatás; nincs index vagy dokumentum |
| Tárhely | Üres `documents` és `uploads` blobtárolók |
| Cosmos DB | Kiszolgáló nélküli fiók, `chathistory` adatbázis, `conversations` particionált tároló, particionálás alapja: `/userId`, 30 napos elemek élettartama (TTL) |
| Container Apps | Az útválasztó és a frontend egyaránt a `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` 80-as porton fut |
| Key Vault (nem kötelező) | Üres, RBAC-kompatibilis tároló; **nincsenek titkos értékek vagy szerepkör-hozzárendelések** |
| Application Insights / Log Analytics (nem kötelező) | Erőforrások és környezeti naplók gyűjtése; nincsenek egyéni alkalmazásműszerezések, riasztások vagy irányítópultok |
| Document Intelligence | S0-fiók; nincs dokumentumfeldolgozási munkafolyamat |

A Legacy Bing Search v7 2025. augusztus 11-én megszűnt és **nem került előkészítésre**.
Nincs megvalósítva helyettesítő webes alapozás integráció.

**Nem tartalmazza:** ügyfél/készlet ügynökök, router `/chat` API, frontend chat UI,
keresési séma vagy betöltő szkriptek, Azure Container Registry, privát végpontok,
kezelt identitások, RBAC hozzárendelések, automatikus failover, Front Door, red-team
szkenner, értékelő CLI, hitelesítés vagy CI/CD.

Egy ARM sikerüzenet csak az erőforrás előkészítését igazolja. Nem tanúsítja
az alkalmazás működését, biztonságát, elérhetőségét vagy éles üzemre készült állapotát.

## Előfeltételek és költségek

- Bash (Git Bash/WSL Windows rendszeren) és
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, így érhető el: `python3`, a modell életciklusának csak olvasási/SKU/kvóta
  előzetes ellenőrzéséhez. Kizárólag a Python standard könyvtárát használja.
- Előfizetés, amely jogosultságot biztosít az összes felsorolt erőforrás létrehozására.
- Ellenőrizze **minden modell/verziójának/és SKU-jának elérhetőségét minden kiválasztott régióban** valamint
  az előfizetéséhez tartozó kvótát. Az alapértelmezett értékek példák, nem garanciák.
  Tekintse meg [a modellek elérhetőségét](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Válasszon egy külön erre a célra létrehozott erőforráscsoportot, amelyet a tesztelés után törölhet.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Alapértelmezett helyek: elsődleges `eastus2`, másodlagos `westus3`, beágyazások `francecentral`;
az értékelő alapértelmezés szerint az elsődleges régiót használja, kivéve, ha `graderLocation` meg van adva.
`--no-multi-region` kihagyja a másodlagos és a beágyazási fiókokat; nem hagyja ki az
értékelői fiókot.

A Search díjköteles, amíg előkészítve van, még akkor is, ha üres. A konténer minimális replikái,
a tároló redundanciája, Cosmos DB kérések/tárolás, modell tokenek, Document Intelligence
hívások, és a napló betöltése/tárolása további költségeket okozhat. Nincs **fix vagy validált
havi összes** költség. Becslést készítsen a pontos SKU-król az
[Azure árazó kalkulátor](https://azure.microsoft.com/pricing/calculator/) segítségével, és
állítson be költségkeretet a telepítés előtt.

### Telepítési módok

Ezek az értékek erőforrás méretek, **nem éles üzem vagy SLA tanúsítványok**:

| Mód | Chat / mini / embedding / grader kapacitás egységek | Router példányok | Frontend példányok | Search szint | Tároló |
|---|---|---|---|---|---|
| minimális | 10 / 10 / 20 / 5 | 0–3 | 1–2 | alap, 1 példány | Standard_LRS |
| standard | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standard, 1 példány | Standard_ZRS |
| prémium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 2 példány | Standard_GRS |

A modell kapacitás egységek modell/SKU specifikusak; ne összegezze őket általános TPM
garanciaként. A prémium nem engedélyezi a zónaredundáns Container Apps-et: ez további
hálózati tervezést igényel. Az alap Search támogatja a vektoros keresést, szolgálati
korlátok függvényében; nem alapból inkompatibilis a vektorokkal.

`GlobalStandard` az adatfeldolgozás nem korlátozódik a fiók régiójára. Ha
adattárolási helyre vonatkozó követelményei vannak, válasszon egy támogatott regionális/data-zone SKU-t, és frissítse
használat előtt mind az üzembe helyezést, mind a hozzá tartozó előzetes ellenőrzéseket.

## 🚀 Gyors Telepítés

Először nézze át a `azuredeploy.json` és `azuredeploy.parameters.json` fájlokat. Az alábbi parancsok
**számlázandó Azure erőforrásokat hoznak létre**; nem offline ellenőrzések.

A tárház gyökérkönyvtárából:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

A szkript a saját könyvtárához viszonyított elérési utakat használ, ellenőrzi a bejelentkezési/eszközök/argumentumait,
elutasítja azokat a modelleket, amelyek az adott régiójukban nincsenek általánosan elérhetőként feltüntetve/SKU-t, ellenőrzi
az összesített modellkapacitást a rendelkezésre álló kvótával, és létrehozza az erőforráscsoportot, ha
az még nem létezik, ellenőrzi az üzembe helyezést, létrehozza, és
nem titkos kimeneteket jelenít meg. Nem `jq`, adatfeltöltés, titkok lekérése vagy
az üzembe helyezés utáni alkalmazásbeállítás szükséges vagy kerül végrehajtásra.

Használja `--subscription "$SUBSCRIPTION_ID"` egy előfizetés megadásához anélkül, hogy módosítaná
a megosztott Azure CLI-alapértelmezéseket. Csak olvasási modell-ellenőrzéshez futtassa
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
Az offline regressziókat a következővel futtassa
`python3 -m unittest discover -s . -p "test_*.py"`.

A szkript alapértelmezett parancssori értékei felülírják a paraméter fájl megfelelő értékeit.
Szerkessze a paraméter fájlt például másodlagos/harmadlagos
régiók beállításához; közvetlen CLI telepítéssel hajthat végre tetszőleges paraméter felülírást:

```bash
az group create --name retail-learning-rg --location eastus2
az deployment group create \
  --resource-group retail-learning-rg \
  --name retail-learning \
  --template-file azuredeploy.json \
  --parameters azuredeploy.parameters.json \
  --parameters projectName=retail environmentName=dev \
    deploymentMode=minimal enableMultiRegion=false
```

A kiépítés 15–45 percig vagy tovább is tarthat, és meghiúsulhat régiók szerinti kvóták vagy
a modell életciklus korlátozásai miatt. Ne próbálkozzon vakon újra: először olvassa el a sikertelen műveletet.

## Konfigurációs opciók

| Paraméter | Alapértelmezett érték a sablonban | Jelentés |
|---|---|---|
| `projectName` | Kötelező (`retail` a paraméterfájlban) | 3–10 kisbetű/számjegy |
| `location` | Erőforráscsoport helye | Elsődleges régió (`eastus2` a paraméterfájlban) |
| `secondaryLocation` | `westus3` | A mini modellfiók régiója |
| `tertiaryLocation` | `francecentral` | A beágyazási fiók régiója |
| `graderLocation` | Elsődleges régió | A független értékelő fiókjának régiója |
| `environmentName` | `dev` | `dev`, `staging`, vagy `prod`; csak a név, nem biztonsági megerősítési kapcsoló |
| `deploymentMode` | `standard` | SKU/kapacitás kiválasztása |
| `enableMultiRegion` | `true` | Másodlagos és beágyazási fiókok hozzáadása |
| `enableMonitoring` | `true` | Insights-munkaterület és környezeti naplógyűjtés hozzáadása/munkaterület és környezeti naplógyűjtés |
| `enableSecurity` | `true` | Csak egy üres, RBAC-kompatibilis tároló létrehozása |

A félrevezető `openAiApiVersion` paraméter eltávolításra került: egy adatforgalmi API verzió
nem irányítja az ARM erőforrásverziókat vagy a modellverziókat. A modell név/verzió párok
megtalálhatók az `variables.modelDeployments`-ben; ellenőrizze őket a telepítési SKU-val együtt.

## Telepítés ellenőrzése

Használja a telepítés nevét a szkript kimenetéből vagy az `az deployment group list`-ből.
A közvetlen fenti telepítés esetén:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Várt állapot: telepítési állapot `Succeeded`. Sikertelenség esetén vizsgálja meg a művelet hiba
részleteit. Csak az erőforrás-lista kimenete nem megbízható telepítési állapot ellenőrzés.

Tesztelje a **root** helyőrzőt, ne nem létező ügynök végpontot:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Várt eredmény: HTTP 200 hello-world oldal, **nem csevegő válasz**. Egy HTTP hiba
nem számít sikeres ellenőrzésnek.

Mind a négy modelltelepítés teszteléséhez **kizárólag szintetikus bemenetekkel** (díjköteles),
használja a jelszó nélküli gyorsellenőrzőt. A bejelentkezett identitásának következtetési
szerepkörre van szüksége, például **Cognitive Services OpenAI User**, az új fiókokra vagy
a hozzájuk tartozó dedikált csoportra kiterjedő hatókörrel. A felügyeleti sík engedélye önmagában nem biztosít jogosultságot a modell
inferenciájára. A sablon nem rendeli hozzá ezt a szerepkört.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

Futtassa ezt ebből a mintakönyvtárból egy **több régiós** telepítés után. A
az egyrégiós gyors kezdés szándékosan kihagyja a leltárt és a beágyazásokat, ezért
nem felel meg ennek a négy telepítésre vonatkozó ellenőrzésnek. Állítsa be `SUBSCRIPTION_ID` és `RG` privát módon;
ne véglegesítse az értékeiket vagy a telepítés kimenetét.

Elvárt: befejezett csevegés/készlet/értékelői ellenőrzések pozitív tokenhasználattal és
két véges, nem nulla, 1536 dimenziós beágyazási vektort. A készletellenőrzés használ egy
kitalált terméket, és ellenőrzi az SKU-ját. Az ellenőrző rövid élettartamú Entra
tokeneket használ a memóriában, soha nem kér le API-kulcsokat, elutasítja az átirányításokat, és nem
ír ki végpontokat, erőforrás-azonosítókat, modell szövegét vagy beágyazási értékeket.

A Responses-kérések a következőt állítják be `store: false`; ez nem kapcsolja ki az Azure vonatkozó
szolgáltatásnaplózási vagy visszaélés-figyelési szabályzatait. Az Azure megkapja a szintetikus teszt
kéréseket, és `GlobalStandard` az adatfeldolgozás a fiók régióján kívül is történhet.
A gondolkodási tokenek beleszámítanak a kimeneti korlátba; a hiányos válasz
sikertelen ellenőrzés, nem pedig sikeres, kizárólag HTTP-alapú teszt. Ezek telepítési smoke tesztek,
nem pedig egy megvalósított ügynök, készletintegráció, lekérdezési folyamat
vagy régiók közötti feladatátvétel bizonyítékai.

## 🔧 Telepítés utáni lépések

Ez egy **fejlesztési feladatlista**, nem egy befejezett feladat:

1. Hitelesített ügyfél/készlet ügynökök és útválasztó szerződés megvalósítása.
2. Frontend megvalósítása és konfigurációjának validálása.
3. Keresési index létrehozása és feltöltése az ön beágyazási modelljének
   dimenziójával/profiljával, valamint dokumentumhibák és frissítések kezelése.
4. Regiszter létrehozása és képletöltéshez szükséges identitás/jogosultság beállítása.
5. Valódi képek építése és feltöltése. A konténeralkalmazás bejövő portjainak és ellenőrzéseinek módosítása,
   hogy megfeleljenek ezeknek a képeknek tesztelés előtt; itt a 80-as port a helyőrzőké.
6. Titkok vagy kezelt identitások és korlátozott adat-plane szerepkörök konfigurálása. Ne
   hivatkozzon képzeletbeli titoknevekre: ez a sablon nem hoz létre alkalmazási titkokat.
7. Alkalmazások instrumentálása, riasztások beállítása, hiba/helyreállítás tesztelése és az
   eredmények értékelése reprezentatív valós adatok és emberi ellenőrzés alapján.

Lásd az [architektúra tervrajzot](../retail-scenario.md) a tervezési határokért.

## Hibakeresés és biztonsági határok

- **A modell nem érhető el:** frissítse a modellt/verziót/SKU-t és régiót együtt. A szkript
  leáll az erőforrások létrehozása előtt, ha az életciklus, az SKU vagy a kvóta nem erősíthető meg.
  A közvetlen `az deployment` parancsok megkerülik a szkript modell-előzetes ellenőrzését.
- **Regionális kapacitás keresése:** `InsufficientResourcesAvailable` akár akkor is előfordulhat
  az ARM-ellenőrzés sikeressége után. Vizsgálja meg a sikertelen telepítési műveletet; a modell
  kvótaellenőrzései nem foglalnak le Search-kapacitást. Használjon jóváhagyott, támogatott régiót
  vagy csak a kapacitás változása után próbálkozzon újra, és távolítsa el a részleges teszterőforrásokat.
- **A monitorozás letiltva:** a környezet naplózási célhelye `none`, nem pedig egy
  érvénytelen, üres Log Analytics-konfiguráció.
- **Csak helyőrzők:** `/chat`, az ügynökök kiértékelése és a fájlbetöltés nem létezik.
- **Hálózat/identitás:** nyilvános végpontok és helyi hitelesítés vannak engedélyezve.
  A Key Vault RBAC puszta engedélyezése nem hoz létre szerepkör-hozzárendeléseket vagy identitásokat.
- **Éles környezet:** adjon hozzá hitelesítést, hatókörrel korlátozott identitásokat, titokkezelést,
  szükség esetén privát hálózatot, rendelkezésreállási tervet és üzemeltetési teszteket.
  A több régiót használó modellfiókok önmagukban nem biztosítanak feladatátvételt.

## Takarítás

Itt nincs AZD projekt; az `azd down` nem a takarító parancs.
Miután ellenőrizte, hogy a csoport csak a tanuló erőforrásokat tartalmazza:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Várt eredmény a törlés befejezése után: `false`. A Key Vault és Cognitive Services
lágyan törölt erőforrásai megtarthatják neveiket; a végleges törléshez megfelelő jogosultságok szükségesek.
Ellenőrizze a Költségkezelést a késleltetett használati díjak miatt.

[Hibabejelentés](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->