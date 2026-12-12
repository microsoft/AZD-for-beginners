# Mikroslužby se dvěma službami — Azure Container Apps

**Úroveň:** Středně pokročilá · **Doba:** 45–60 minut včetně nastavení

Tato výuková ukázka implementuje **Bránu API v Node.js** a **službu
Produkt v Pythonu, pouze pro čtení**. Ukázka obsahuje zdrojový kód, soubory Dockerfile, konfiguraci Bicep a azd.
Nejde o systém zabezpečený pro produkční prostředí.

## Co se naučíte

- Nasazovat dvě služby nezávisle.
- Používat interní FQDN backendu přes HTTPS.
- Ověřit úspěšné odpovědi, odpovědi pro nenalezené položky a odpovědi při nedostupnosti služby.
- Porozumět telemetrii a hranicím nezávislého škálování.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

Katalog produktů obsahuje pět pevných produktů uložených v paměti. Nejsou zde **žádné obslužné rutiny POST,
PUT ani DELETE**, databáze, Service Bus, objednávkové/uživatelské/ani oznamovací služby,
kód v jazyce C#ani Go. Jde o náměty na budoucí vývoj, nikoli o zahrnuté funkce.
Brána neověřuje uživatele; interní příchozí provoz není náhradou
za autorizaci na úrovni aplikace.

## Požadavky

Nejprve dokončete [jednoduché Flask API](../../../../../examples/container-app/simple-flask-api) .
Nainstalujte aktuální stabilní verzi azd (ověřená verze k 10. 12. 2026: 1.40.1), Azure CLI
a Docker se spuštěným démonem. Potřebujete předplatné Azure, oprávnění k vytváření
prostředků a přiřazování rolí a kvótu pro Container Apps v dané oblasti.

```bash
azd version
az version
docker info
azd auth login
az login
```

V obou nástrojích CLI použijte stejné předplatné. Níže uvedené příkazy používají Bash.

## Nasazení a ověření

Z kořenové složky úložiště spusťte:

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

**Úspěšný výsledek:** stavová kontrola 200; seznam 200 s **pěti** produkty; produktem 1 je notebook
s cenou 999.99 a zásobou 50; neznámý produkt vrátí 404.
Odpovědi obsahují popisy; časová razítka se liší.

Počáteční zřízení používá veřejné obrazy hello-world na portu 80, aby se systém nepokoušel
stahovat neexistující obrazy z prázdného registru. Moduly Bicep specifické pro jednotlivé služby
a soubory parametrů je nahradí sestavenými obrazy a porty aplikací/a kontrolami
`azd deploy`. Hlavní parametry zachovávají názvy publikovaných obrazů pro pozdější zřízení.

Pro integraci zůstávají hlavní vstupy `environmentName`, `location`,
`apiGatewayImage`, a `productServiceImage`. Hodnoty obrazů se přiřazují k
`SERVICE_API_GATEWAY_IMAGE_NAME` a `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
Parametry služeb využívají `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, a `PRODUCT_SERVICE_HOST` výstupy. Koncový bod registru
je `AZURE_CONTAINER_REGISTRY_ENDPOINT`; veřejný koncový bod pro ověření
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` je interní adresa URL HTTPS.
Nejsou zde žádné nové přihlašovací údaje dodávané uživatelem ani parametry zřizování.

## Služby a síťové propojení

| Služba | Zpřístupněné koncové body | Výchozí prostředky |
|---|---|---|
| Brána | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 replik |
| Produkt | GET `/`, `/health`, `/products`, `/products/<id>` | 0,5 vCPU, 1 GiB, 1–10 replik |

Příchozí provoz produktu má `external: false` a `allowInsecure: false`. Bicep vkládá
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` do brány. HTTP by
přesměrovalo; HTTPS odpovídá nakonfigurovanému příchozímu provozu. Krátký název DNS musí odpovídat
**skutečnému názvu aplikace Container App**, nikoli logickému klíči služby `product-service`.
Nepokoušejte se volat interní adresu URL přímo ze svého notebooku.

Brána má pro volání produktu pětisekundový časový limit. Chybějící ID produktu
se vracejí jako 404; chyby přenosu/a jiné chyby backendu vracejí 503. Brána
`/health` kontroluje pouze bránu, nikoli dostupnost backendu.
Odpovědi nezpřístupňují adresy backendu ani podrobnosti výjimek. Neplatný JSON
vrací 400, příliš velké tělo JSON vrací 413 a neznámé trasy vracejí JSON 404.

## Soubory a konfigurace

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

Škálování, procesor/a paměť, porty a kontroly jsou nastaveny v souboru `infra/app/*.bicep`. Upravte tyto
soubory a spusťte `azd up` pro použití infrastruktury a opětovné nasazení. Tato ukázka nemá žádný parametr
`GATEWAY_MAX_REPLICAS` proměnné prostředí.

Pouze při změnách kódu:

```bash
azd deploy product-service
azd deploy api-gateway
```

Obraz Node používá Node 26 LTS; obraz Python používá Python 3.15, který splňuje
požadavky Microsoft OpenTelemetry 1.6.0. Oba běží jako uživatelé bez oprávnění root a naslouchají na `Python >=3.10` portu
`0.0.0.0`. Kontroly příchozího provozu/používají port 8080 (pro bránu) a port 8000 (pro produkt)v uvedeném pořadí.
Soukromé stahování obrazů používá samostatné spravované identity s oprávněním omezeným na registr, `AcrPull`,
nikoli hesla správce registru. Účet správce registru je zakázán.

Pro regresní testy zdrojového kódu použijte místně Python 3.15 a Node.js 26.12.1 nebo novější verzi 26.x:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

Očekávaný výsledek: projde šest testů produktů a osm výsledků testů Node.
Testy brány používají místní testovací backend a zahrnují časový limit, odpojení, chybu backendu 500,
404, neplatná ID, neplatný JSON a příliš velký vstup. Nepotřebují přihlašovací údaje Azure.
Regresní testy se zapnutou telemetrií také testují skutečné sady SDK v nových
procesech a zachycují trasování místně, aniž by je odesílaly do Azure.
Přesné stabilní verze, oficiální zdroje a volitelné argumenty sestavení pro zrcadlo balíčků najdete v [příručce k verzím a testování HTTP](../README.md#versions-and-local-regression-checks)
.

## Místní vývoj s Dockerem

Spusťte z adresáře této ukázky. Použijte uživatelem definovanou síť, **nikoli `localhost`
přístup z jednoho kontejneru do druhého**:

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

Očekávaný výsledek: pět produktů. HTTP se používá pouze pro tuto místní síť Docker.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## Monitorování

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` otevře zobrazení na portálu; nepřenáší výpisy protokolu do terminálu.
Sada SDK Node se musí spustit **před načtením Express a Axios**. Aplikace
Insights 3.17.1 podporuje testované běhové prostředí Node.js 26.15.0 (jeho rozsah verzí enginu Node 26
je `^26.12.1`). Přepsání npm záměrně ponechávají jeho exportér na verzi
`1.0.0-beta.47`, která odpovídá závislosti Azure Monitor 1.21.0, a OpenTelemetry API
na verzi `1.9.1`, v rámci rozsahu peer závislostí sady SDK 2.x. Exportér `beta.48` zavádí závislosti sady SDK 3.x
. Povolení obou generací API v tomto grafu způsobilo chyby registrace
a nefunkčního poskytovatele trasování. Tato omezení kompatibility zachovejte, dokud
aktualizace sady SDK neprojde regresním testem se zapnutou telemetrií.
Přepsání instrumentace HTTP připíná verzi `@opentelemetry/instrumentation-http` na
`0.222.0` kvůli opravě chyby [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
Tato verze odstraňuje známé citlivé parametry dotazu, například přihlašovací údaje
podepsané adresy URL, z trasování příchozích požadavků. Regresní test telemetrie toto
odstranění ověřuje a zároveň zachovává necitlivé parametry dotazu.

Sada SDK Node shromažďuje požadavky brány/a závislosti. Python používá podporovanou
`microsoft-opentelemetry` distribuci, nikoli vyřazený OpenCensus. Před vytvořením aplikace Flask
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
konfiguruje automatickou instrumentaci požadavků Flask, podporovanou instrumentaci
závislostí a protokoly aplikace. Importujte `Flask` **až po** tomto volání: instrumentor
nahrazuje `flask.Flask`, takže dřívější `from flask import Flask`
zachová neinstruovanou třídu, i když protokolování a závislosti HTTP fungují.
Distribuce čte hodnotu
`APPLICATIONINSIGHTS_CONNECTION_STRING` z prostředí, kam ji Bicep vkládá jako tajný klíč
Container Apps. Pokud tato hodnota chybí, nespustí se žádný exportér telemetrie,
takže místní testy fungují bez připojení k síti. Instrumentace Node a Pythonu by měla
přenášet standardní kontext trasování; příjem dat v Azure a korelaci mezi službami je
stále nutné ověřit nasazením.

Příchozí HTTP SERVER spany by měly vyplnit pole `requests`; odchozí HTTP CLIENT
spany vyplňují pole `dependencies`. Zprávy Pythonu `logger.info` vyplňují pole `traces`,
nikoli `requests`, i když jejich text obsahuje slovo „Request“. Zprávy brány zůstávají v protokolech stdout; telemetrie konzole není povolena. Vzorkování a `console.log`
zpoždění příjmu dat znamenají, že tyto tabulky nemusí mít stejný počet řádků.
Počty řádků se proto nemusí shodovat.
Nenastavená proměnná běhového prostředí `OTEL_SERVICE_NAME` vytvoří záložní roli, například
`unknown_service:python3.15`; samo o sobě to neznamená, že trasování požadavků nefunguje.
Tato proměnná běhového prostředí se momentálně nevkládá pomocí Bicep ani nemapuje z prostředí azd.

V protokolech Application Insights vygenerujte požadavky a zkontrolujte:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Zprávy aplikace Python:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

Počítejte se zpožděním příjmu dat a vzorkováním; neočekávejte přesný počet požadavků ani
zaručenou latenci. Nejsou nakonfigurována žádná vlastní upozornění ani řídicí panely.

## Praktická cvičení

### Cvičení 1: Úprava katalogu

**Výchozí stav:** `src/product-service/main.py`.
**Cíl:** ověřit nezávislé nasazení služby.
Změňte zásobu notebooku z 50 na 49 v pevně daném `products` seznamu, spusťte
`azd deploy product-service`, poté požádejte o `${GATEWAY_URL}/api/products/1`.

**Kritéria úspěchu / řešení:** HTTP 200 s `"stock":49`. Obnovte hodnotu 50 a znovu nasaďte.
**Častý problém:** úprava brány místo služby, která vlastní katalog.
Tímto se mění zdrojová data, nikoli trvalá databáze skladových zásob.

### Cvičení 2: Ověření konfigurace replik

**Výchozí stav:** `infra/app/product-service.bicep`.
**Cíl:** pozorovat změnu infrastruktury bez odhadování automatického škálování.
Změňte `minReplicas: 1` na `minReplicas: 2`, spusťte `azd up`, poté:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**Kritéria úspěchu:** nastavené minimum je 2 a maximum zůstává 10.
Obnovte minimální hodnotu 1 a spusťte `azd up`.
**Častý problém:** `azd deploy` samostatně nepoužije změny nesouvisející sdílené
infrastruktury. Nenastavujte `maxReplicas` na nulu jako simulaci selhání.
Tím se ověřuje konfigurace, nikoli zátěžový test nebo zaručený okamžitý počet replik.

### Cvičení 3: Místní test obsluhy nedostupné služby

**Výchozí stav:** oba výše uvedené místní kontejnery Docker jsou spuštěné.
**Cíl:** rozlišit selhání backendu od chybějícího produktu.
Zastavte pouze kontejner produktu:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**Kritéria úspěchu:** během zastavení vrací brána 503 s
`"error":"Product service unavailable"`; po restartu vrátí seznam 200.
V případě potřeby to po krátké prodlevě při spouštění zkuste znovu.
**Častý problém:** zastavení brány testuje jiný typ selhání (bez odpovědi HTTP).

## Náklady a nedostatky pro produkční prostředí

Výchozí minimální počet replik udržuje výpočetní prostředky v provozu. Náklady vznikají také za
registr a monitorování. Ověřená pevná měsíční $50/celková částka neexistuje: odhadněte náklady na procesor v dané oblasti/paměť,
hodiny provozu replik, požadavky, registr a dobu uchovávání protokolů v nástroji
[Azure Pricing Calculator](https://azure.microsoft.com/pricing/calculator/).
. Výukové prostředky co nejdříve odstraňte.

Produkční nasazení vyžaduje autentizaci,/autorizaci, spravované identity s omezenými oprávněními,
trvalá data, ověřování vstupů/a odpovědí, ověření pozorovatelnosti,
zátěžové/a testování selhání, CI//CD, upozornění a postupy obnovy. Přidání služby pro objednávky,
fronty nebo databáze je samostatná implementační úloha, nikoli hotové
cvičení nebo funkce, která je již k dispozici.

## Řešení problémů a úklid

- **Obraz nebyl při prvním zřízení nalezen:** bootstrap by měl používat veřejný obraz;
  ověřte výchozí hodnoty parametrů hlavního obrazu a mapování modulů nasazení.
- **Produkty vracejí 503:** zkontrolujte protokoly produktu, revizi obrazu a vloženou interní adresu URL HTTPS.
- **Neočekávaná odpověď 404 na cestu:** API produktu je pouze pro čtení; ověřte trasu, nikoli neexistující obslužnou rutinu CRUD.
- **Žádná telemetrie:** zkontrolujte připojovací řetězce běhového prostředí, aniž byste je zpřístupnili, a
  počkejte na příjem dat. Před spuštěním ověřte, že je k dispozici proměnná prostředí s připojovacím řetězcem;
  místní běhy mají telemetrii záměrně vypnutou.
  Spouštění sady SDK musí předcházet importům frameworku; nainstalujte zamčené závislosti
  pomocí `npm ci`; smíšené generace OpenTelemetry API mohou poskytovatele Node
  nepozorovaně vypnout. Samotné protokoly trasování nedokazují, že funguje instrumentace požadavků Flask.

Z adresáře této ukázky spusťte:

```bash
azd down
```

Projděte si výzvy k potvrzení odstranění a ověřte, že byla vyhrazená skupina prostředků odebrána.

[Předchozí: Flask API](../../../../../examples/container-app/simple-flask-api) · [Další: Databázová aplikace](../../../../../examples/database-app) ·
[Vývoj s AI](../../../docs/chapter-02-ai-development/README.md) ·
[Domovská stránka kurzu](../../../README.md) · [Nahlásit problém](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->