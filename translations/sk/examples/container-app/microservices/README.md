# Mikroservisy s dvoma službami — Azure Container Apps

**Úroveň:** Stredne pokročilý · **Doba:** 45–60 minút vrátane nastavenia

Tento ukážkový príklad implementuje **Node.js API Gateway** a **len na čítanie Python
Product Service**. Sú zahrnuté zdrojové kódy, Dockerfiles, Bicep a konfigurácia azd.
Nie je to systém pripravený pre produkčné prostredie.

## Čo sa naučíte

- Nasadiť dve služby nezávisle.
- Použiť interný backend FQDN cez HTTPS.
- Overiť odpovede úspechu, nenájdenia a nedostupnej služby.
- Pochopiť telemetriu a nezávislé škálovacie hranice.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

Produktový katalóg obsahuje päť pevných produktov v pamäti. Neexistujú **POST,
PUT ani DELETE spracovatelia**, databáza, Service Bus, objednávková / používateľská / notifikačná služba,
C# ani Go kód. To sú nápady na budúci vývoj, nie zahrnuté funkcie.
Brána neautentifikuje používateľov; interný prístup nie je náhradou
za autorizáciu aplikácie.

## Predpoklady

Dokončite [jedno Flask API](../../../../../examples/container-app/simple-flask-api) ako prvé.
Nainštalujte aktuálnu stabilnú verziu azd (overené vydanie k 2026-12-10: 1.40.1), Azure CLI,
a Docker so spusteným démonom. Potrebujete predplatné Azure a oprávnenia na vytváranie zdrojov
a priraďovanie rolí, ako aj regionálnu kvótu služby Container Apps.

```bash
azd version
az version
docker info
azd auth login
az login
```

Použite rovnaké predplatné v oboch nástrojoch CLI. Nižšie uvedené príkazy sú pre Bash.

## Nasadenie a overenie

Zo základného adresára repozitára:

```bash
cd examples/container-app/microservices
azd env new microservices-demo
azd up
GATEWAY_URL=$(azd env get-value API_GATEWAY_URL)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
GATEWAY_NAME=$(azd env get-value API_GATEWAY_NAME)
PRODUCT_NAME=$(azd env get-value PRODUCT_SERVICE_NAME)

curl --fail-with-body "${GATEWAY_URL}/health"
curl --fail-with-body "${GATEWAY_URL}/api/products"
curl --fail-with-body "${GATEWAY_URL}/api/products/1"
curl -i "${GATEWAY_URL}/api/products/999"
```

**Úspech:** health 200; list 200 s **piatimi** produktmi; produkt 1 je laptop
s cenou 999,99 a zásobou 50; neznámy produkt vracia 404.
Popisy sú zahrnuté v odpovediach; časové pečiatky sa líšia.

Počiatočné nasadenie používa verejné hello-world obrazy na porte 80, takže sa nesnaží
sťahovať neexistujúce obrazy z prázdneho registra. Service-špecifické Bicep moduly
a parametrové súbory ich nahrádzajú zostavenými obrazmi a portmi/probami aplikácie počas
`azd deploy`. Hlavné parametre zachovávajú názvy uverejnených obrazov pre neskoršie nasadenie.

Pri integrácii zostávajú hlavnými vstupmi `environmentName`, `location`,
`apiGatewayImage`, a `productServiceImage`. Hodnoty obrazov sa viažu na
`SERVICE_API_GATEWAY_IMAGE_NAME` a `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
Parametre služby využívajú `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, a `PRODUCT_SERVICE_HOST` výstupy. Koncový bod registra
je `AZURE_CONTAINER_REGISTRY_ENDPOINT`; verejný koncový bod overovania je
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` je interná adresa URL HTTPS.
Nie sú potrebné žiadne nové prihlasovacie údaje ani parametre zriaďovania dodávané používateľom.

## Služby a sieť

| Služba | Exponované koncové body | Predvolené zdroje |
|---|---|---|
| Brána | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 replík |
| Produkt | GET `/`, `/health`, `/products`, `/products/<id>` | 0,5 vCPU, 1 GiB, 1–10 replík |

Produktový prístup má `external: false` a `allowInsecure: false`. Bicep injektuje
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` do brány. HTTP by
presmerovalo; HTTPS zodpovedá nakonfigurovanému prístupu. Krátky DNS názov musí zodpovedať
**skutočnému názvu Container App**, nie logickému názvu služby `product-service`.
Nepokúšajte sa volať internú URL priamo zo svojho laptopu.

Brána má pri volaniach produktov päťsekundový časový limit. Chýbajúce ID produktov
sa prejavia ako 404; zlyhania prenosu/iné zlyhania backendu vracajú 503. Brána
`/health` kontroluje iba bránu, nie dostupnosť backendu.
Odpovede neodhaľujú adresy backendov ani podrobnosti o výnimkách. Nesprávne naformátovaný JSON
vracia 400, príliš veľké telo JSON vracia 413 a neznáme trasy vracajú JSON 404.

## Súbory a konfigurácia

```text
azure.yaml
infra/main.bicep
infra/main.parameters.json
infra/abbreviations.json
infra/core/container-apps-environment.bicep
infra/core/monitor.bicep
infra/app/api-gateway.bicep
infra/app/api-gateway.parameters.json
infra/app/product-service.bicep
infra/app/product-service.parameters.json
src/api-gateway/{app.js,app.test.js,telemetry.test.js,package.json,package-lock.json,Dockerfile}
src/product-service/{main.py,requirements.txt,Dockerfile}
```

Škálovanie, CPU/pamäť, porty a probe sa nastavujú v `infra/app/*.bicep`. Zmeňte tieto
súbory a spustite `azd up` na použitie infraštruktúry a opätovné nasadenie. V tomto príklade neexistuje
`GATEWAY_MAX_REPLICAS` parameter prostredia.

Pre zmeny len kódu:

```bash
azd deploy product-service
azd deploy api-gateway
```

Obraz Node používa Node 26 LTS; obraz Python používa Python 3.15, ktorý spĺňa
Microsoft OpenTelemetry 1.6.0 `Python >=3.10` požiadavku. Obe bežia ako používatelia bez oprávnení root a počúvajú na
`0.0.0.0`. Kontroly Ingress/používajú port 8080 (brána) a 8000 (produkt), v uvedenom poradí.
Sťahovanie súkromných obrazov využíva samostatné spravované identity s oprávneniami obmedzenými na register `AcrPull`,
nie heslá správcu registra. Účet správcu registra je vypnutý.

Na lokálne testy regresie zdrojového kódu používajte Python 3.15 a Node.js 26.12.1 alebo novšiu verziu 26.x:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

Očakáva sa, že prejde šesť produktových testov a osem výsledkov testov Node. Testy brány
testujú lokálny testovací backend vrátane časového limitu, odpojenia, chyby 500 backendu,
chyby 404, neplatných ID, nesprávne formátovaného JSON a príliš veľkého vstupu. Nepotrebujú prihlasovacie údaje Azure.
Regresné testy so zapnutou telemetriou tiež testujú skutočné SDK v nových
procesoch a zachytávajú spany lokálne namiesto ich odosielania do Azure.
Pozrite si [sprievodcu verziami a testovaním HTTP](../README.md#versions-and-local-regression-checks)
kde nájdete presné stabilné vydania, oficiálne zdroje a voliteľné argumenty zostavenia na použitie zrkadla balíkov.

## Lokálny vývoj s Dockerom

Spustite z tohto adresára príkladu. Použite užívateľom definovanú sieť, **nie `localhost`
aby jeden kontajner mohol dosiahnuť druhý**:

```bash
docker network create azd-microservices-demo
docker build -t local-product ./src/product-service
docker build -t local-gateway ./src/api-gateway
docker run -d --name azd-product --network azd-microservices-demo \
  -p 127.0.0.1:8001:8000 local-product
docker run -d --name azd-gateway --network azd-microservices-demo \
  -p 127.0.0.1:8080:8080 -e PRODUCT_SERVICE_URL=http://azd-product:8000 local-gateway
curl --fail-with-body http://localhost:8080/api/products
```

Očakávané: päť produktov. HTTP sa používa len pre túto lokálnu Docker sieť.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## Monitorovanie

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` otvorí zobrazenie portálu; neprenáša streamom protokolové záznamy terminálu.
Node SDK sa musí spustiť **pred načítaním Express a Axios**. Application
Insights 3.17.1 podporuje testované runtime prostredie Node.js 26.15.0 (rozsah verzií enginu Node 26
je `^26.12.1`). Prepísania npm zámerne ponechávajú jeho exportér na
`1.0.0-beta.47`, čo zodpovedá závislosti Azure Monitor 1.21.0, a API OpenTelemetry
na `1.9.1`, v rámci rozsahu peer závislostí SDK 2.x. Exportér `beta.48` zavádza SDK 3.x
závislosti; povolenie oboch generácií API v tomto grafe spôsobilo chyby pri registrácii
chýb a nečinného poskytovateľa traceru. Tieto obmedzenia kompatibility zachovajte, kým
aktualizácia SDK neprejde regresným testom povolenej telemetrie.
Prepísanie instrumentácie HTTP uzamyká verziu `@opentelemetry/instrumentation-http` na
`0.222.0` na opravu [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
Toto vydanie rediguje známe citlivé parametre dopytu, napríklad podpísané URL
prihlasovacie údaje z prichádzajúcich spanov požiadaviek. Regresný test telemetrie kontroluje toto
redigovanie a zároveň zachováva necitlivé parametre dopytu.

Node SDK zhromažďuje požiadavky brány/závislosti. Python používa podporované
`microsoft-opentelemetry` distro, nie zastaraný OpenCensus. Pred vytvorením aplikácie Flask,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
konfiguruje automatickú inštrumentáciu požiadaviek Flasku, inštrumentáciu podporovaných závislostí
a aplikačné logy. Importujte `Flask` **po** tomto volaní: inštrumentor
nahrádza `flask.Flask`, takže skorší `from flask import Flask`
zachováva neinštrumentovanú triedu, aj keď protokolovanie a závislosti HTTP fungujú.
Distro načítava
`APPLICATIONINSIGHTS_CONNECTION_STRING` z prostredia, kde ju Bicep vkladá ako
tajomstvo Container Apps. Telemetrický exportér sa nespustí, ak táto hodnota
chýba, takže lokálne testy fungujú offline. Inštrumentácia v Node a Pythone by mala
šíriť štandardný kontext sledovania; ingestovanie do Azure a korelácia medzi službami
stále vyžadujú overenie pri nasadení.

Prichádzajúce HTTP SERVER spany by mali vypĺňať `requests`; odchádzajúce HTTP CLIENT
spany vypĺňajú `dependencies`. Správy Python `logger.info` vypĺňajú `traces`,
nie `requests`, ani keď ich text hovorí „Request“. Správy brány `console.log`
zostávajú protokolmi stdout; telemetria konzoly nie je povolená. Vzorkovanie a
oneskorenie ingestovania znamenajú, že tieto tabuľky nemusia mať nevyhnutne rovnaký počet riadkov.
Nenastavená runtime premenná `OTEL_SERVICE_NAME` vytvára záložnú rolu, napríklad
`unknown_service:python3.15`; samo osebe to neznamená, že trasovanie požiadaviek nefunguje.
Táto runtime premenná sa momentálne nevkladá pomocou Bicep ani nemapuje z azd env.

V Application Insights Logs generujte požiadavky a preskúmajte:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Pre správy Python aplikácie:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

Povoliť oneskorenie príjmu a vzorkovanie; neočakávajte presný počet požiadaviek ani
garantovanú latenciu. Nie sú nakonfigurované žiadne vlastné výstrahy ani panely.

## Praktické cvičenia

### Cvičenie 1: Úprava katalógu

**Východiskový bod:** `src/product-service/main.py`.
**Cieľ:** overiť nezávislé nasadenie služby.
Zmeňte stav zásob Laptopu z 50 na 49 v pevnom `products` zozname, spustite
`azd deploy product-service`, potom požiadajte o `${GATEWAY_URL}/api/products/1`.

**Kritériá úspechu / riešenie:** HTTP 200 s `"stock":49`. Obnovte 50 a nasadte znovu.
**Bežný problém:** úprava brány namiesto služby, ktorá vlastní katalóg.
Toto mení zdrojové údaje, nie trvalú inventárnu databázu.

### Cvičenie 2: Overenie konfigurácie replík

**Východiskový bod:** `infra/app/product-service.bicep`.
**Cieľ:** pozorovať infraštruktúrnu zmenu bez hádania automatického škálovania.
Zmeňte `minReplicas: 1` na `minReplicas: 2`, spustite `azd up`, potom:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**Kritériá úspechu:** konfigurovaný minimálny počet je 2 a maximum zostáva 10.
Obnovte minimum na 1 a spustite `azd up`.
**Bežný problém:** samotné `azd deploy` nemení nezávislú spoločnú
infraštruktúru. Nenastavujte `maxReplicas` na nulu ako simuláciu zlyhania.
Toto overuje konfiguráciu, nie záťažový test alebo garantovaný okamžitý počet replík.

### Cvičenie 3: Testovanie správy nedostupnej služby lokálne

**Východiskový bod:** oba lokálne Docker kontajnery vyššie bežia.
**Cieľ:** rozlíšiť zlyhanie backendu od neexistujúceho produktu.
Zastavte iba produktový kontajner:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**Kritériá úspechu:** počas zastavenia brána vracia 503 s
`"error":"Product service unavailable"`; po reštarte zoznam vracia 200.
V prípade potreby zopakujte po krátkom oneskorení štartu.
**Bežný problém:** zastavenie brány testuje iné zlyhanie (žiadna HTTP odpoveď).

## Náklady a medzery v produkcii

Predvolené minimálne repliky udržiavajú výpočtový výkon v chode. Denník a monitorovanie tiež prichádzajú
s poplatkami. Neexistuje validovaný pevný celkový poplatok 50 $ / mesiac: odhadnite regionálne CPU/pamäť,
hodiny replík, požiadavky, registráciu a uchovávanie logov v
[Azure kalkulačke cen](https://azure.microsoft.com/pricing/calculator/).
Naučené zdroje vymažte rýchlo.

Produkčná práca zahŕňa autentifikáciu/autorizáciu, spravované identity s obmedzeným rozsahom,
trvalé údaje, validáciu vstupov a/odpovedí, overenie pozorovateľnosti,
záťažové testy a/testovanie zlyhaní, CI/CD, upozornenia a postupy obnovy. Pridanie objednávkovej
služby, frontu alebo databázy je samostatná implementačná úloha, nie dokončeným
cvičením ani funkciou, ktorá je tu už dostupná.

## Riešenie problémov a vyčistenie

- **Obrázok sa pri prvom nasadení nenašiel:** bootstrap by mal používať verejný obraz;
  overte predvolené hodnoty hlavného parametra obrazu a mapovania v module nasadenia.
- **503 produktov:** skontrolujte protokoly produktu, revíziu obrazu a vloženú internú HTTPS URL.
- **404 neočakávaná cesta:** rozhranie API produktu je určené iba na čítanie; overte trasu, nie neexistujúcu obsluhu CRUD.
- **Žiadna telemetria:** skontrolujte reťazce pripojenia za behu bez toho, aby ste ich zverejnili, a
  počítajte s oneskorením pri ingestovaní. Overte, či je premenná prostredia s reťazcom pripojenia
  nastavená pred spustením; pri lokálnych behoch je telemetria zámerne vypnutá.
  Spustenie SDK ponechajte pred importmi frameworku a nainštalujte odovzdaný súbor lockfile
  s `npm ci`; zmiešané generácie rozhraní API OpenTelemetry môžu potichu vypnúť poskytovateľa
  Node. Samotné zaznamenané stopy nedokazujú, že je zapnutá inštrumentácia požiadaviek Flask.

Z tohto adresára príkladu:

```bash
azd down
```

Prečítajte si výzvy na odstránenie a overte, že je zrušená vyhradená skupina zdrojov.

[Predchádzajúce: Flask API](../../../../../examples/container-app/simple-flask-api) · [Ďalšie: Databázová aplikácia](../../../../../examples/database-app) ·
[Vývoj AI](../../../docs/chapter-02-ai-development/README.md) ·
[Domov kurzu](../../../README.md) · [Nahlásiť problém](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->