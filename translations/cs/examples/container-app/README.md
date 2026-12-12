# Příklady nasazení kontejnerových aplikací s AZD

Tento adresář obsahuje dva výukové příklady se zdrojovým kódem, Dockerfiles,
infrastrukturou Bicep a `azure.yaml`. Žádný z nich není vhodný pro produkci.

## Vyberte příklad

| Vzorek | Co je implementováno | Požadavky |
|---|---|---|
| [Jednoduché Flask API](../../../../examples/container-app/simple-flask-api) | Jednoduché Python CRUD API, položky v paměti, zdravotní kontroly, HTTP škálování | Základní znalosti CLI a HTTP |
| [Dvouservisní mikroslužby](../../../../examples/container-app/microservices) | Node.js brána, interní read-only Python produktová služba, telemetrie a škálování | Nejprve dokončete příklad s jednou službou |

Počítejte s 30–60 minutami včetně nastavení a ověření. Doba poskytování Azure se liší.

## Požadavky

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) pro ověřovací příkazy
- Docker s běžícím démonem pro sestavení těchto kontejnerových obrazů
- Předplatné Azure s oprávněními pro vytváření zdrojů a dostatečnou regionální kvótou
- Bash pro příklady shellu, nebo ekvivalentní příkazy PowerShellu

```bash
azd version
az version
docker info
azd auth login
az login
```

Tyto dva nástroje mají oddělené přihlašovací relace. Používejte aktuální stabilní verzi azd; aktuální
ověřená verze v době kontroly (2026-12-10) je 1.40.1. Starší tvrzení o minimální verzi nejsou
zárukou kompatibility.

## Rychlý start

Ze kořenového adresáře repozitáře:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Očekává se: HTTP 200 s `"status": "healthy"`. Postupujte podle README příkladu pro vytvoření,
čtení, aktualizaci a smazání položky a pro prohlížení záznamů.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

Počáteční nasazení používá veřejný hello-world obraz na portu 80. Konkrétní
konfigurační soubory Bicep umožňují `azd deploy` nahradit ho sestaveným obrazem aplikace
a správným portem/probování aplikace (8000 pro Flask/produkty, 8080 pro bránu).
Tyto soubory uchovávejte se svými `azure.yaml` `module` nastaveními.

## Konfigurace: co co mění

`azure.yaml` vybírá zdrojové adresáře, jazyky, hostitele a moduly nasazení.
CPU/paměť kontejneru, příchozí připojení, sondy, počet replik a škálovací pravidla jsou definovány
v **Bicepu**, nikoli v libovolných `resources`, `scale` nebo `regions` vlastnostech služby.

`azd env set SOME_VALUE ...` ukládá hodnotu lokálně. Změní nasazený
zdroj pouze tehdy, pokud ji parametr, mapování prostředí nebo hák výslovně spotřebuje.
Tyto příklady nekonzumují `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE` ani vlastní nastavení canary z hodnot prostředí azd.
Upravte příslušný Bicep a spusťte `azd up` pro opětovné poskytování a nasazení.

Nevkládejte zdroj aplikace pod `infra/`. `project` musí ukazovat na zdrojový
adresář obsahující Dockerfile a manifest závislostí.

## Monitorování a náklady

- `azd monitor --logs` otevírá zobrazení portálu; nejde o proud protokolů terminálu.
  Použijte `az containerapp logs show --follow` se skutečným názvem prostředku.
- Jednoduché API zapisuje protokoly stdout shromažďované prostřednictvím Container Apps/Log Analytics.
  Zřízený prostředek Application Insights se automaticky neinstrumentuje.
- Brána mikroslužeb používá sadu SDK Application Insights pro Node.js; služba Python
  používá podporovanou distribuci Microsoft OpenTelemetry pro požadavky Flask,
  podporované závislosti a protokoly aplikace, pokud je nastaven její připojovací řetězec.
- Škálování na nulu může snížit náklady na výpočetní výkon, ale registr a příjem protokolů/úložiště
  mohou stále něco stát. Výchozí nastavení mikroslužeb ponechávají repliky spuštěné.
  Odhadněte náklady pro svůj region a využití v
  [kalkulačce cen Azure](https://azure.microsoft.com/pricing/calculator/).

## Pokročilé vzory — neimplementované funkce

Toto jsou návrhové směry, nikoli dodatečné lokální projekty nebo příklady ke kopírování a spuštění:

- **Trvalá data a autentizace:** nahraďte úložiště v paměti a přidejte
  autentizaci/autorizaci Microsoft Entra ID před produkcí.
- **Blue-green/canary:** používejte režim více revizí Container Apps, štítky revizí,
  váhy provozu, zdravotní ověřování a postupy návratu zpět.
  Tyto příklady nemají `deploymentStrategy: canary` konfiguraci azd.
  Viz [správa revizí](https://learn.microsoft.com/azure/container-apps/revisions).
- **Multi-region:** vytvořte samostatná prostředí a aplikace v Bicepu a navrhněte
  globální směrování a konzistenci dat. Seznam `regions` služby není azd
  mechanismus nasazení.
- **Pracovníci front:** přidejte zdroj pracovníka, závislosti, prostředky fronty, spravovaný
  identita s rolemi datové roviny a ověřené škálovací pravidlo. Nekopírujte
  prázdnou `src/worker` cestu a neočekávejte spustitelný projekt.
- **Dapr:** zajištění komponent, konfigurace sidecaru, instalace odpovídajícího SDK,
  a implementace zpracování chyb stavu/pub-sub.
- **Tajné klíče:** pokud možno používejte spravovanou identitu a přiřazení rolí. Pouhé
  vytvoření Key Vaultu nezajišťuje aplikacím přístup ani nenačítá tajné klíče.

## Verze a místní regresní kontroly

Obrazy používají Node.js 26 LTS a Python 3.15. Microsoft OpenTelemetry 1.6.0
deklaruje `Python >=3.10` bez horního omezení; jeho klasifikátory PyPI v současnosti
uvádějí verze až do 3.14, což není výslovným vyloučením verze 3.15.
Závislosti jsou připnuté ke stabilním vydáním ověřeným dne 10. 12. 2026.

• **Rozhraní API Pythonu**: Flask 3.1.3, Werkzeug 3.1.9 a Gunicorn 27.0.1.
• **Brána**: Express 5.3.0, Axios 1.22.0 a Application Insights 3.17.1.
  `npm ci` používá commitnutý soubor zámku s ověřenou integritou.
  Kompatibilitní přepsání zachovávají exporter `1.0.0-beta.47` a API OpenTelemetry
  `1.9.1` pro graf OpenTelemetry 2.x SDK; exporter `beta.48` zavádí
  nekompatibilní graf 3.x. Regresní test se skutečně povoleným SDK tuto hranici hlídá.
• **Telemetrie Pythonu**: `microsoft-opentelemetry` 1.6.0 nahrazuje vyřazený
  `opencensus-ext-azure`. Jeho stabilní distribuce zahrnuje předběžná vydání upstreamu
  instrumentací OpenTelemetry/exportérů; jde o podporovanou sadu závislostí balíčku
  závislostí, nikoli o tvrzení, že jsou všechny tranzitivní balíčky ve verzi GA.
• **Stahování obrazů**: každá aplikace má vlastní uživatelem přiřazenou spravovanou identitu
  s rolí omezenou na registr `AcrPull`; hesla správce registru jsou zakázána. Nasazující
  identita potřebuje oprávnění k vytváření přiřazení rolí i prostředků.
  `LegacyRegistryPermissions` výslovně vybírá režim RBAC služby ACR pro `AcrPull`;
  přechod na ABAC vyžaduje jiné role pro úložiště.

Nejprve postupujte podle příkazů pro testování zdrojových kódů u každého vzorku. Poté z kořene repozitáře
spusťte sdílené testy HTTP smoke proti **pouze svým lokálním kontejnerům**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

Zpřístupněte port produktu 8000 jako port hostitele 8001 pro přímé kontroly produktu.
Nezadané adresy URL tuto ukázku přeskočí. Zastavte pouze svůj kontejner produktu a poté otestujte zpracování selhání
pomocí `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
a stejným příkazem unittest (ponechte `PRODUCT_URL` nenastavenou). Poté jej znovu spusťte.
Testy pokrývají skutečné operace CRUD, produkty pouze pro čtení, předávání přes bránu a sanitizovaná
selhání 503. Nejsou vyžadovány žádné operace Azure ani přihlašovací údaje.

Oficiální reference: [životní cyklus Pythonu](https://devguide.python.org/versions/),
[vydání Node.js](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[podpora API a runtime pro Microsoft OpenTelemetry 1.6.0](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[historie upstreamových vydání](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
a [doporučení Microsoftu pro onboarding](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Sestavení Dockeru ve výchozím nastavení používají veřejné PyPI/npm. Pokud vaše prostředí používá schválené
anonymní zrcadlo, předejte `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` nebo
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`. Nikdy nevkládejte přihlašovací údaje do sestavovacích
argumentů, uzamykacích souborů, `.env` souborů ani potvrzeného zdrojového kódu. Znovu vygenerujte zámkový soubor npm
pomocí `npm install --package-lock-only --omit-lockfile-registry-resolved` aby
zdrojů balíčků specifických pro prostředí/adresy URL účtů nebyly zaznamenány; kontrolní součty integrity zůstávají zachovány.

Šablony Bicep používají stabilní rozhraní API:
[Container Apps/prostředí 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
a [skupiny prostředků 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
Místní kompilace nedokazuje úspěšné nasazení; starší balíčky typů Bicep mohou
upozorňovat, že nejnovější schéma Registry není k dispozici.

### Snímek validace — 2026-12-10

Obraz gateway se úspěšně sestavil v místním Docker enginu ARM64
(Node.js 26.15.0). Oba obrazy Pythonu byly znovu sestaveny a otestovány s verzí
`--platform linux/amd64`, přičemž běží na Pythonu 3.15.3. Všechny obrazy běží s UID 1000. Byl použit schválený anonymní
zrcadlový server balíčků, protože TLS handshaky veřejných CDN balíčků selhaly v
testovacím prostředí; nebyly deaktivovány žádné kontroly certifikátů ani sníženy žádné verze.
`azd` nastavuje sestavování obrazů Container Apps na AMD64; testování místních obrazů nenahrazuje
ověření nasazení a příjmu telemetrie v Azure.

• **Testy zdrojového kódu**: Flask 5/5, produkt 6/6, brána 8/8 prošlo, včetně skutečného
  pětisekundového časového limitu na každé produktové trase brány. Oba obrazy Pythonu prošly
  `python -m pip check`; brána `npm ls --omit=dev` nehlásila žádné problémy.
• **HTTP smoke testy**: všechny tři sady testů prošly proti sestaveným kontejnerům na
  dynamicky přiřazených adresách zpětné smyčky. Zastavení pouze kontejneru produktu
  vedlo k sanitizovaným odpovědím brány 503; po jeho opětovném spuštění se obnovily odpovědi 200.
  Testy po zastavení/a opětovném spuštění záměrně vynechaly dvě nesouvisející sady testů.
  Tyto kontroly celého zásobníku zpočátku používaly Python 3.14; po aktualizaci na 3.15.3,
  oba obrazy Pythonu prošly testy zdrojového kódu, kontrolami závislostí a skutečnými
  kontrolami CRUD přes HTTP pomocí Gunicornu/pouze pro čtení, opět na AMD64.
• **Spuštění telemetrie**: konzolový exportér nainstalované distribuce Microsoftu
  offline vytvořil skutečný span požadavku Flasku. Export do Azure a jeho ingestování nebyly
  ověřovány. Následné regresní testy se zapnutou telemetrií znovu reprodukovaly chybějící
  spany SERVER před opravou pořadí importů frameworku. Node také vyžadoval čistý,
  kompatibilní graf závislostí OpenTelemetry: předchozí směs verzí API
  zanechávala poskytovatele no-op, přestože prošly pouze HTTP testy. Opravený lock
  se generuje bez dřívějších upozornění na řešení peer závislostí a skutečné SDK
  nyní exportuje lokálně zachycené spany požadavků/a závislostí se sdíleným ID trasování.
• **Infrastruktura**: tyto příkazy spouštěné pouze lokálně zkompilovaly obě hlavní šablony
  a jejich servisní moduly pomocí Bicep 0.48.1:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

Kompilátor vydal varování `BCP081` pro Registry API 2026-11-01 (typy dosud chybějící v
tomto lokálním balíčku kompilátoru) a oznámil novější verzi Bicep; žádné globální nástroje nebyly
aktualizovány. `git diff --check -- examples/container-app` prošlo. Repozitářová
offline kontrola odkazů ověřila všechny tři upravené soubory README: 15 místních odkazů, nula
neúspěšných kontrol ((spuštěno v dočasném kontejneru, protože hostiteli chyběl Markdown)).
Žádné operace s prostředky Azure
nasazení do cloudu, publikování obrazů ani ověření živé telemetrie
nebyly u těchto ukázek provedeny. Zřizování/nasazování a šíření Azure RBAC
zůstávají samostatnými integračními kontrolami.

## Úklid

Z adresáře příkladů:

```bash
azd down
```

Zkontrolujte výzvy k odstranění a potvrďte, že dedikovaná skupina prostředků je odstraněna.
Nepoužívejte tyto příklady jako produkční základ bez dalšího návrhu a testů.

[Index příkladů](../README.md) · [Domovská stránka kurzu](../../README.md) ·
[Dokumentace Container Apps](https://learn.microsoft.com/azure/container-apps/) ·
[Nahlásit problém](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->