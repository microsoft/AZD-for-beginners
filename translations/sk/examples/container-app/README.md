# Príklady nasadenia Container App pomocou AZD

Tento adresár obsahuje dva vzorové príklady s ukážkovým kódom, Dockerfile,
infraštruktúrou v Bicep a `azure.yaml`. Žiadny nie je pripravený pre produkciu.

## Vyberte príklad

| Príklad | Čo je implementované | Predpoklady |
|---|---|---|
| [Jednoduché Flask API](../../../../examples/container-app/simple-flask-api) | Jednoduché Python CRUD API, položky v pamäti, health probe, škálovanie HTTP | Základné znalosti CLI a HTTP |
| [Dva mikroservisy](../../../../examples/container-app/microservices) | Node.js gateway, interná read-only Python produktová služba, telemetria a škálovanie | Najskôr dokončiť vzor s jednou službou |

Počítajte s 30–60 minútami vrátane nastavenia a overenia. Časy provisioning v Azure sa líšia.

## Predpoklady

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) pre verifikačné príkazy
- Docker s bežiacim démonom pre build týchto kontajnerových obrazov
- Predplatné Azure s oprávneniami na vytváranie zdrojov a dostatočnou regionálnou kvótou
- Bash pre shellové príklady alebo ekvivalentné PowerShell príkazy

```bash
azd version
az version
docker info
azd auth login
az login
```

Tieto dva nástroje majú samostatné prihlasovacie relácie. Používajte aktuálnu stabilnú verziu azd; aktuálna
overená verzia v čase kontroly (2026-12-10) je 1.40.1. Staršie tvrdenia o minimálnej verzii nie sú
zárukou kompatibility.

## Rýchly štart

Z koreňového adresára repozitára:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Očakávajte: HTTP 200 s `"status": "healthy"`. Nasledujte README vzoru na vytvorenie,
čítanie, aktualizáciu a odstránenie položky a prehliadanie logov.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

Počiatočný provisioning používa verejný obraz hello-world na porte 80. Parametre Bicep špecifické pre službu umožňujú, aby
`azd deploy` nahradil tento obraz vytvoreným aplikačným obrázkom
a správnym portom/probami aplikácie (8000 pre Flask/produkt, 8080 pre gateway).
Tieto súbory si ponechajte s ich `azure.yaml` `module` nastaveniami.

## Konfigurácia: čo mení čo

`azure.yaml` vyberá zdrojové adresáre, jazyky, hostiteľov a moduly nasadenia.
CPU/pamäť kontajnera, prístup, probe, počet replík a pravidlá škálovania sú definované
v **Bicep**, nie ľubovoľnými `resources`, `scale` alebo `regions` vlastnosťami služby.

`azd env set SOME_VALUE ...` ukladá hodnotu lokálne. Mení len nasadený
zdroj, keď parameter, mapovanie prostredia alebo hook explicitne využíva túto
hodnotu. Tieto príklady nevyužívajú `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE` ani vlastné canary nastavenia z azd environment hodnôt.
Upravte príslušný Bicep a spustite `azd up` na znovu-provisioning a deploy.

Neumiestňujte zdroj aplikácie pod `infra/`. `project` musí ukazovať na zdrojový
adresár obsahujúci Dockerfile a manifest závislostí.

## Monitorovanie a náklady

- `azd monitor --logs` otvorí zobrazenie na portáli; nejde o prúd záznamov terminálu.
  Použite `az containerapp logs show --follow` so skutočným názvom prostriedku.
- Jednoduché rozhranie API zapisuje protokoly stdout zhromaždené prostredníctvom služby Container Apps/Log Analytics.
  Jeho zriadený prostriedok Application Insights sa neinštrumentuje automaticky.
- Brána mikroslužieb používa súpravu SDK Application Insights pre Node.js; služba Pythonu
  používa podporovanú distribúciu Microsoft OpenTelemetry pre požiadavky Flask,
  podporované závislosti a protokoly aplikácie, keď je nastavený jej reťazec pripojenia.
- Škálovanie na nulu môže znížiť náklady na výpočtové zdroje, ale register a príjem protokolov/úložisko
  môžu stále niečo stáť. Predvolené nastavenia mikroslužieb ponechávajú repliky spustené.
  Odhadnite náklady pre svoj región a využitie v
  [kalkulačke cien Azure](https://azure.microsoft.com/pricing/calculator/).

## Pokročilé vzory — nie sú súčasťou implementácií

Toto sú návrhy dizajnu, nie dodatočné lokálne projekty alebo kopíruj-a-spusti kúsky:

- **Perzistentné dáta a autentifikácia:** nahraďte uloženie v pamäti a pridajte
  Microsoft Entra ID autentifikáciu/autorizáciu pred produkciou.
- **Blue-green/canary:** použite režim viacerých revízií Container Apps, štítky revízií,
  váhy prevádzky, overenie zdravia a rollback procedúry.
  Tieto vzory neobsahujú azd konfiguráciu `deploymentStrategy: canary`.
  Pozrite si [revision management](https://learn.microsoft.com/azure/container-apps/revisions).
- **Multi-region:** vytvorte samostatné prostredia a aplikácie v Bicep a navrhnite
  globálne smerovanie a konzistenciu dát. Zoznam služieb `regions` nie je mechanizmus
  nasadenia v azd.
- **Queue workers:** pridajte zdroj pracovníka, závislosti, frontové zdroje, spravovanú
  identitu s rolami na dátovej rovine a autentifikované pravidlo škálovania. Nekopírujte
  prázdnu cestu `src/worker` s očakávaním spustiteľného projektu.
- **Dapr:** provisionujte komponenty, nakonfigurujte sidecar, nainštalujte príslušné SDK
  a implementujte spracovanie chýb stavu/pub-sub.
- **Tajomstvá:** používajte spravovanú identitu a priradenie rolí, kde je to možné. Samotné
  vytvorenie Key Vaultu nezaručuje aplikáciám prístup ani načítanie tajomstiev.

## Verzie a lokálne regresné kontroly

Obrazy používajú Node.js 26 LTS a Python 3.15. Microsoft OpenTelemetry 1.6.0
deklaruje `Python >=3.10` bez hornej hranice; jeho klasifikátory PyPI v súčasnosti
uvádzajú verzie až po 3.14, čo nie je výslovným vylúčením verzie 3.15.
Závislosti sú pripnuté na stabilné vydania overené 10. 12. 2026.

• **Rozhrania API pre Python**: Flask 3.1.3, Werkzeug 3.1.9 a Gunicorn 27.0.1.
• **Brána**: Express 5.3.0, Axios 1.22.0 a Application Insights 3.17.1.
  `npm ci` používa uzamykací súbor uložený v repozitári, ktorého integrita je overená.
  Kompatibilitné prepísania zachovávajú exportér `1.0.0-beta.47` a rozhranie OpenTelemetry API
  `1.9.1` pre graf OpenTelemetry 2.x súpravy SDK; exportér `beta.48` sťahuje
  nekompatibilný graf 3.x. Skutočná regresná skúška so zapnutým SDK stráži túto hranicu.
• **Telemetria Pythonu**: `microsoft-opentelemetry` 1.6.0 nahrádza vyradený
  `opencensus-ext-azure`. Jeho stabilná distribúcia zahŕňa predbežné upstreamové vydania
  inštrumentácií OpenTelemetry/exportérov; ide o
  súbor závislostí podporovaného balíka, nie o tvrdenie, že každý tranzitívny balík je GA.
• **Sťahovanie obrazov**: každá aplikácia má vlastnú identitu spravovanú používateľom s
  rozsahom obmedzeným na register `AcrPull`; heslá správcu registra sú vypnuté. Nasadzujúci
  subjekt potrebuje oprávnenie vytvárať priradenia rolí aj prostriedky.
  `LegacyRegistryPermissions` výslovne vyberá režim RBAC služby ACR na `AcrPull`;
  prepnutie na ABAC vyžaduje iné roly úložiska.

Najprv vykonajte príkazy zdrojových testov pre každú vzorku. Potom z koreňového adresára repozitára
spustite spoločné dymové testy HTTP proti **iba vašim lokálnym kontajnerom**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

Sprístupnite port produktu 8000 ako port hostiteľa 8001 na priame kontroly produktu.
Nenastavené adresy URL túto vzorku preskočia. Zastavte iba kontajner svojho produktu a potom otestujte spracovanie zlyhania
pomocou `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
a rovnakým príkazom unittest ((ponechajte `PRODUCT_URL` nenastavené). Potom ho znova spustite.
Testy pokrývajú skutočné CRUD operácie, produkty iba na čítanie, preposielanie cez bránu a sanitizované
zlyhania 503. Nie sú potrebné žiadne operácie Azure ani prihlasovacie údaje.

Oficiálne referencie: [Životný cyklus Pythonu](https://devguide.python.org/versions/),
[Vydania Node.js](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Podpora API a runtime v Microsoft OpenTelemetry 1.6.0](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[história upstreamových vydaní](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
a [odporúčanie spoločnosti Microsoft na začatie používania](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Zostavenia Dockeru predvolene používajú verejné PyPI/npm. Ak vaše prostredie používa schválené
anonymné zrkadlo, zadajte `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` alebo
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`Nikdy nevkladajte prihlasovacie údaje do zostavovacích
argumentov, uzamykacích súborov, `.env` súborov ani do zdrojového kódu uloženého v repozitári. Znova vytvorte zámok npm
pomocou `npm install --package-lock-only --omit-lockfile-registry-resolved` aby
adresy URL zdrojov špecifických pre prostredie/účtov sa nezaznamenávajú; kontrolné súčty integrity zostávajú.

Šablóny Bicep používajú stabilné rozhrania API:
[Container Apps/prostredia 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
a [skupiny prostriedkov 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
Lokálna kompilácia nedokazuje úspešnosť nasadenia; staršie balíky typov Bicep môžu
upozorniť, že najnovšia schéma Registry nie je k dispozícii.

### Snímka validácie — 2026-12-10

Obraz brány sa úspešne zostavil v lokálnom Docker engine pre ARM64
(Node.js 26.15.0). Oba obrazy Pythonu boli znova zostavené a otestované s verziou
`--platform linux/amd64`, pričom používajú Python 3.15.3. Všetky obrazy bežia pod UID 1000. Použilo sa schválené anonymné
zrkadlo balíkov, pretože TLS handshaky s verejnou CDN balíkov zlyhali v
testovacom prostredí; žiadne kontroly certifikátov neboli vypnuté a žiadne verzie neboli downgradované.
`azd` nastavuje zostavovanie obrazov Container Apps predvolene na AMD64; testy lokálnych obrazov nie sú
náhradou za overenie nasadenia a prijímania telemetrie v Azure.

• **Testy zdrojového kódu**: Flask 5/5, product 6/6, gateway 8/8 prešlo, vrátane skutočného
  päťsekundového časového limitu na každej gateway product route. Oba obrazy Pythonu prešli
  `python -m pip check`; gateway `npm ls --omit=dev` nehlásila žiadne problémy.
• **HTTP smoke testy**: všetky tri sady testov prešli voči zostaveným kontajnerom na
  dynamicky pridelených portoch loopbacku. Zastavenie iba kontajnera product
  viedlo k sanitizovaným odpovediam gateway 503; po jeho opätovnom spustení sa obnovili odpovede 200.
  Zastavené/a opätovné testovacie behy zámerne vynechali dve nesúvisiace sady testov.
  Tieto kontroly celého zásobníka spočiatku používali Python 3.14; po aktualizácii na 3.15.3,
  oba obrazy Pythonu prešli testami zdrojového kódu, kontrolami závislostí a skutočnými
  HTTP CRUD testami cez Gunicorn/kontrolami iba na čítanie aj na AMD64.
• **Spustenie telemetrie**: konzolový exportér nainštalovanej distribúcie Microsoftu
  offline emitoval skutočný span požiadavky Flask. Export a príjem do Azure sa
  netestovali. Následné regresné testy so zapnutou telemetriou znovu odhalili chýbajúce
  spany SERVER pred opravou poradia importov frameworku. Node tiež vyžadoval čistý,
  kompatibilný graf závislostí OpenTelemetry: predchádzajúce zmiešané verzie API
  ponechávali poskytovateľa no-op napriek úspešným testom iba cez HTTP. Opravený uzamykací súbor
  sa generuje bez predchádzajúcich upozornení na riešenie peer závislostí a skutočné SDK
  teraz exportuje lokálne zachytené požiadavky/a spany závislostí so zdieľaným ID trasovania.
• **Infraštruktúra**: tieto príkazy určené len na lokálne použitie skompilovali obe hlavné šablóny
  a ich servisné moduly pomocou Bicep 0.48.1:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

Kompilátor varoval `BCP081` pre Registry API 2026-11-01 (typy, ktoré ešte nie sú dostupné v
tomto lokálnom balíku kompilátora) a ponúkol novšiu verziu Bicepu; žiadne globálne nástroje neboli
aktualizované. `git diff --check -- examples/container-app` V úložisku
offline kontrola odkazov overila všetky tri upravené súbory README: 15 lokálnych odkazov, nula
zlyhaní (spustená v dočasnom kontajneri, pretože na hostiteľovi chýbala podpora Markdownu).
Nevykonali sa žiadne operácie s prostriedkami Azure
nasadzovanie do cloudu, publikovanie obrazov ani overovanie telemetrie v reálnom čase
sa pri týchto ukážkach nevykonali. Zriaďovanie/nasadzovanie a šírenie Azure RBAC
zostávajú samostatnými integračnými kontrolami.

## Vyčistenie

Z adresára vzoru:

```bash
azd down
```

Skontrolujte výzvy na vymazanie a potvrďte odstránenie dedikovanej skupiny zdrojov.
Nepoužívajte tieto príklady ako produkčný základ bez dodatočného návrhu a testov.

[Index príkladov](../README.md) · [Domov kurzu](../../README.md) ·
[Dokumentácia Container Apps](https://learn.microsoft.com/azure/container-apps/) ·
[Nahlásiť problém](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->