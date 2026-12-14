# Container App-telepítési példák AZD-vel

Ez a könyvtár két tanulási mintapéldát tartalmaz forráskóddal, Dockerfile-okkal,
Bicep-infrastruktúrával és `azure.yaml`egyikkel sem érhető el éles környezetre kész állapot.

## Válasszon példát

| Példa | Megvalósított funkciók | Előfeltétel |
|---|---|---|
| [Egyszerű Flask API](../../../../examples/container-app/simple-flask-api) | Egyetlen Python CRUD API, memóriabeli elemek, állapotellenőrzések, HTTP-alapú skálázás | Alapszintű CLI- és HTTP-ismeretek |
| [Két szolgáltatásból álló mikroszolgáltatás-alkalmazás](../../../../examples/container-app/microservices) | Node.js-átjáró, belső, csak olvasható Python-termékszolgáltatás, telemetria és skálázás | Először végezze el az egyszolgáltatásos mintát |

A beállítással és az ellenőrzéssel együtt 30–60 percet szánjon rá. Az Azure-erőforrások létrehozásának ideje változó.

## Előfeltételek

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) az ellenőrző parancsokhoz
- Docker futó démonnal a konténerképek elkészítéséhez
- Azure-előfizetés erőforrás-létrehozási jogosultságokkal és elegendő regionális kvótával
- Bash a shellpéldákhoz, vagy ennek megfelelő PowerShell-parancsok

```bash
azd version
az version
docker info
azd auth login
az login
```

A két eszköz külön bejelentkezési munkamenetet használ. Használjon aktuális stabil azd-verziót; a jelenleg
az ellenőrzés időpontjában érvényesített kiadás (2026-12-10) 1.40.1. A régebbi, minimális verzióra vonatkozó állítások nem jelentenek
kompatibilitási garanciát.

## Gyors kezdés

A tárház gyökeréből:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Várt eredmény: HTTP 200, a következővel: `"status": "healthy"`. Kövesse a minta README-fájljának útmutatását egy elem létrehozásához,
beolvasásához, frissítéséhez és törléséhez, valamint a naplók megtekintéséhez.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

A kezdeti üzembe helyezés egy nyilvános hello-world rendszerképet használ a 80-as porton. A szolgáltatásspecifikus
Bicep-paraméterfájlok lehetővé teszik, hogy `azd deploy` lecserélje a lefordított alkalmazás rendszerképére
és a megfelelő alkalmazásportot/az ellenőrzésekhez (Flask esetén 8000/a termékszolgáltatásnál, az átjárónál 8080.).
Ezeket a fájlokat tartsa együtt a hozzájuk tartozó `azure.yaml` `module` beállításokkal.

## Konfiguráció: mi mit módosít

`azure.yaml` kiválasztja a forráskönyvtárakat, a nyelveket, a gazdagépeket és a telepítési modulokat.
A konténer CPU-ja/memóriája, bejövő forgalma, ellenőrzései, replika-számai és skálázási szabályai itt vannak meghatározva:
a **Bicepben**, nem tetszőleges `resources`, `scale`vagy `regions` szolgáltatástulajdonságok.

`azd env set SOME_VALUE ...` helyben tárol egy értéket. Csak akkor módosít egy üzembe helyezett
erőforrást, ha egy paraméter, környezeti leképezés vagy hook kifejezetten felhasználja ezt az
értéket. Ezek a példák nem használják fel az `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`azd környezeti értékeiből származó vagy az egyéni canary-beállításokat.
Szerkessze a megfelelő Bicep-fájlt, majd futtassa a `azd up` parancsot az erőforrások újbóli kiépítéséhez és a telepítéshez.

Ne helyezze az alkalmazás forráskódját ide: `infra/`. `project` ennek arra a forrás
könyvtárra kell mutatnia, amely a Dockerfile-t és a függőségeket leíró jegyzéket tartalmazza.

## Monitorozás és költségek

- `azd monitor --logs` portálnézetet nyit meg; nem folyamatos terminálnapló.
  Használja a `az containerapp logs show --follow` parancsot a tényleges erőforrásnévvel.
- Az egyszerű API stdout-naplókat ír, amelyeket a Container Apps/Log Analytics gyűjt össze.
  A kiépített Application Insights-erőforrás nincs automatikusan műszerezve.
- A mikroszolgáltatások átjárója a Node.js Application Insights SDK-t használja; a Python
  szolgáltatás a Flask-kérésekhez, a támogatott függőségekhez
  és az alkalmazásnaplókhoz a támogatott Microsoft OpenTelemetry disztribúciót használja, ha be van állítva a kapcsolati karakterlánca.
- A nullára skálázás csökkentheti a számítási költségeket, de a tárolóregisztrációs adatbázis és a naplóadatok betöltésének/tárolása
  továbbra is költséggel járhat. A mikroszolgáltatások alapértelmezett beállításai futó replikákat tartanak fenn.
  Becsülje meg a régióra és a használatra vonatkozó költségeket az
  [Azure díjkalkulátorában](https://azure.microsoft.com/pricing/calculator/).

## Haladó minták – nem tartalmaznak megvalósítást

Ezek tervezési irányok, nem további helyi projektek vagy másolható és futtatható kódrészletek:

- **Tartós adatok és hitelesítés:** cserélje le a memóriabeli tárolókat, és adjon hozzá
  Microsoft Entra ID-hitelesítést/és jogosultság-ellenőrzést az éles használat előtt.
- **Kék-zöld/canary:** használja a Container Apps több revíziós módját, a revíziók
  címkéit, a forgalmi súlyozást, az állapotellenőrzést és a visszaállítási eljárásokat.
  Ezekben a mintákban nincs `deploymentStrategy: canary` azd-konfiguráció.
  Lásd: [revíziókezelés](https://learn.microsoft.com/azure/container-apps/revisions).
- **Több régió:** hozzon létre külön környezeteket és alkalmazásokat a Bicepben, és tervezze meg a
  globális forgalomirányítást és az adatok konzisztenciáját. Egy szolgáltatás `regions` lista nem az azd
  telepítési mechanizmusa.
- **Üzenetsor-feldolgozók:** adjon hozzá feldolgozói forráskódot, függőségeket, üzenetsor-erőforrásokat, adatsíkbeli szerepkörökkel rendelkező felügyelt
  identitást és hitelesített skálázási szabályt. Ne másoljon egy üres
  útvonalat `src/worker` abban a reményben, hogy futtatható projektet kap.
- **Dapr:** építse ki az összetevőket, konfigurálja az oldalkocsit, telepítse a megfelelő SDK-t,
  és valósítsa meg az állapotkezelést/és a pub-sub hibakezelést.
- **Titkok:** lehetőség szerint használjon felügyelt identitást és szerepkör-hozzárendeléseket. Önmagában egy
  Key Vault létrehozása nem ad hozzáférést az alkalmazásoknak, és nem tölti be a titkokat.

## Verziók és helyi regressziós ellenőrzések

A rendszerképek Node.js 26 LTS-t és Python 3.15-öt használnak. A Microsoft OpenTelemetry 1.6.0
felső korlátozás nélküli verziót határoz meg `Python >=3.10` ; a PyPI osztályozói jelenleg
a 3.14-ig terjedő verziókat sorolják fel, ami nem jelenti a 3.15 kifejezett kizárását.
A függőségek stabil kiadásokra vannak rögzítve, amelyeket 2026-12-10-én ellenőriztünk.

• **Python API-k**: Flask 3.1.3, Werkzeug 3.1.9 és Gunicorn 27.0.1.
• **Átjáró**: Express 5.3.0, Axios 1.22.0 és Application Insights 3.17.1.
  `npm ci` a verziókezelésben tárolt, integritás-ellenőrzött lockfile-t használja.
  A kompatibilitási felülírások megtartják az exportőrt `1.0.0-beta.47` és az OpenTelemetry API-t
  `1.9.1` az SDK OpenTelemetry 2.x függőségi gráfjához; az exportőr `beta.48` egy inkompatibilis
  3.x-es gráfot hoz be. A tényleges, engedélyezett SDK-t használó regressziós ellenőrzés védi ezt a határt.
• **Python-telemetria**: `microsoft-opentelemetry` Az 1.6.0 a már nem támogatott
  `opencensus-ext-azure`csomagot váltja le. Stabil disztribúciója upstream előzetes kiadású
  OpenTelemetry-műszerezéseket és/exportőröket tartalmaz; ez a támogatott csomag
  függőségi készlete, nem pedig annak állítása, hogy minden tranzitív csomag GA-kiadás.
• **Rendszerkép-letöltések**: minden alkalmazásnak saját, felhasználóhoz rendelt felügyelt identitása van, amely
  a tárolóregisztrációs adatbázisra korlátozott `AcrPull`; a regisztrációs adatbázis rendszergazdai jelszavai le vannak tiltva. A telepítést végző
  fő entitásnak az erőforrások létrehozásán kívül szerepkör-hozzárendelési jogosultságra is szüksége van.
  `LegacyRegistryPermissions` kifejezetten az ACR RBAC-módját választja; az `AcrPull`;
  ABAC-ra váltás más adattárszerepköröket igényel.

Először kövesse az egyes minták forrástesztelési utasításait. Ezután a tárház gyökeréből
futtassa a közös HTTP-füstteszteket az **kizárólag helyi konténereken**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

A közvetlen termékellenőrzésekhez tegye közzé a termék 8000-es portját a gazdagép 8001-es portjaként.
A beállítatlan URL-ek kihagyják az adott mintát. Állítsa le csak a termékkonténert, majd tesztelje a hibakezelést a
segítségével `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
és ugyanazzal az unittest-paranccsal (hagyja `PRODUCT_URL` beállítatlanul). Ezután indítsa újra.
A tesztek valódi CRUD-műveleteket, csak olvasható termékadatokat, átjárón keresztüli továbbítást és biztonságosan megtisztított
503-as hibákat ellenőriznek. Nincs szükség Azure-műveletekre vagy hitelesítő adatokra.

Hivatalos hivatkozások: [Python életciklusa](https://devguide.python.org/versions/),
[Node.js-kiadások](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Microsoft OpenTelemetry 1.6.0 API- és futtatókörnyezeti támogatása](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[upstream kiadási előzmények](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
és [a Microsoft bevezetési ajánlása](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

A Docker-build alapértelmezés szerint nyilvános PyPI-t és/npm-et használ. Ha a környezetében jóváhagyott
névtelen tükröt használ, adja meg a `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` vagy
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`beállítást. Soha ne tegyen hitelesítő adatokat a build
argumentumaiba, lockfile-okba, `.env` fájlokba vagy a verziókezelésben tárolt forráskódba. Generálja újra az npm lockfile-t a
segítségével, hogy `npm install --package-lock-only --omit-lockfile-registry-resolved` ne kerüljenek bele
környezetfüggő csomagforrás-/fiók-URL-ek; az integritási hash-ek megmaradnak.

A Bicep-sablonok stabil API-kat használnak:
[Container Apps/környezetek 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
és [erőforráscsoportok 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
A helyi fordítás nem bizonyítja, hogy az üzembe helyezés sikeres lesz; a régebbi Bicep-típuscsomagok
figyelmeztethetnek arra, hogy az új Registry-séma nem érhető el.

### Ellenőrzési pillanatkép – 2026-12-10

Az átjáró rendszerképe sikeresen elkészült a helyi ARM64 Docker-motoron
(Node.js 26.15.0-val). Mindkét Python-rendszerképet újraépítettük és teszteltük a
`--platform linux/amd64`segítségével, Python 3.15.3-mal. Minden rendszerkép UID 1000-ként fut. Jóváhagyott, névtelen
csomagtükröt használtunk, mert a tesztkörnyezetben meghiúsultak a nyilvános csomag-CDN-ek TLS-kézfogásai;
nem tiltottuk le a tanúsítvány-ellenőrzéseket, és nem váltottunk régebbi verziókra.
`azd` alapértelmezés szerint AMD64-re fordítja a Container Apps-rendszerképeket; a helyi rendszerképtesztek nem helyettesítik az
Azure-ban történő üzembe helyezés és telemetria-adatbetöltés ellenőrzését.

• **Forrástesztek**: Flask: 5/5, termék: 6/6, átjáró: 8/8 teszt sikeres, beleértve a valódi
  öt másodperces időkorlátot minden átjáró-termékútvonalon. Mindkét Python-rendszerkép tesztje sikeres volt,
  `python -m pip check`; az átjáró `npm ls --omit=dev` nem jelzett problémát.
• **HTTP-füsttesztek**: mindhárom tesztcsomag sikeresen lefutott a lefordított konténereken,
  dinamikusan hozzárendelt visszacsatolási portokon. Csak a termékkonténer leállítása
  biztonságosan megtisztított 503-as átjáróválaszokat eredményezett; újraindítása visszaállította a 200-as válaszokat.
  A leállított/majd újraindított szolgáltatás tesztjei szándékosan kihagyták a két, nem kapcsolódó tesztcsomagot.
  Ezek a teljes veremre kiterjedő ellenőrzések kezdetben Python 3.14-et használtak; a 3.15.3-ra frissítés után
  mindkét Python-rendszerkép sikeresen teljesítette a forrástesztek, függőség-ellenőrzések és valódi
  Gunicorn HTTP CRUD-/és csak olvasható ellenőrzések ismételt futtatását AMD64-en.
• **Telemetria indítása**: a telepített Microsoft-disztribúció konzolexportőre
  valódi Flask-kérés span-jét bocsátotta ki offline módban. Az Azure-ba történő exportálást és adatbetöltést
  nem teszteltük. A telemetria engedélyezése utáni regressziós vizsgálatokban a javítás előtt hiányoztak a
  SERVER spanjek a keretrendszer importálási sorrendje miatt. A Node esetén is tiszta,
  kompatibilis OpenTelemetry-függőségi gráfra volt szükség: a korábbi, vegyes API-verziók
  no-op szolgáltatót eredményeztek, noha a csak HTTP-re kiterjedő tesztek sikeresek voltak. A javított lockfile
  figyelmeztetések nélkül generálódik, amelyek korábban a peer-függőségek feloldásakor jelentkeztek, és a valódi SDK
  most helyben rögzített kérésekből exportálja a/függőségi spaneket közös trace ID-val.
• **Infrastruktúra**: ezek a kizárólag helyi parancsok a Bicep 0.48.1-gyel fordították le mindkét fő sablont
  és azok szolgáltatásmoduljait:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

A fordító figyelmeztetést adott `BCP081` a Registry API 2026-11-01-verziójához tartozó (típusok miatt, amelyek még nem szerepeltek
a helyi fordítócsomagban,) és újabb Bicep-verziót ajánlott; globális eszközöket nem
frissítettünk. `git diff --check -- examples/container-app` sikeres volt. A tárház offline hivatkozásellenőrzője mindhárom módosított README-fájlt ellenőrizte: 15 helyi hivatkozás, nulla
hiba.
A (ellenőrzés egy eldobható konténerben futott, mert a gazdagépen nem volt Markdown).
Nem végeztünk Azure-erőforrásokkal kapcsolatos
műveleteket, felhőbeli üzembe helyezést, rendszerképközzétételt vagy élő telemetria-ellenőrzést ezeknél a mintáknál. Az erőforrások
kiépítése,/telepítése és az Azure RBAC propagálása
külön integrációs ellenőrzések maradnak.

## Takarítás

A minta könyvtárából:

```bash
azd down
```

Tekintse át a törlési felszólításokat, és győződjön meg arról, hogy a dedikált erőforráscsoport törlődött.
Ne használja ezeket a mintákat éles környezet alapjaként további tervezés és tesztelés nélkül.

[Példák jegyzéke](../README.md) · [Tanfolyam kezdőlapja](../../README.md) ·
[Container Apps dokumentációja](https://learn.microsoft.com/azure/container-apps/) ·
[Hiba bejelentése](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->