# Microservicii cu două servicii — Azure Container Apps

**Nivel:** Intermediar · **Durată:** 45–60 minute inclusiv configurarea

Acest exemplu de învățare implementează un **Node.js API Gateway** și un **Serviciu Python
Product doar în citire**. Sunt incluse codul sursă, Dockerfiles, Bicep și configurația azd.
Nu este un sistem pregătit pentru producție.

## Ce vei învăța

- Cum să implementezi două servicii independent.
- Cum să folosești un FQDN backend intern peste HTTPS.
- Cum să verifici răspunsurile de succes, neidentificat, și serviciu indisponibil.
- Cum să înțelegi telemetria și limitele de scalare independente.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

Catalogul de produse conține cinci produse fixe în memorie. Nu există **handleri POST,
PUT sau DELETE**, baze de date, Service Bus, servicii de comandă/utilizator/notificare,
cod C# sau Go. Acestea sunt idei de dezvoltare viitoare, nu caracteristici incluse.
Gateway-ul nu autentifică utilizatorii; accesul intern nu înlocuiește
autorizarea aplicației.

## Cerințe preliminare

Finalizați [singurul API Flask](../../../../../examples/container-app/simple-flask-api) mai întâi.
Instalați o versiune stabilă actuală de azd (versiune validată la 2026-12-10: 1.40.1), Azure CLI,
și Docker cu daemonul pornit. Aveți nevoie de un abonament Azure, de permisiuni pentru crearea resurselor
și atribuirea rolurilor, precum și de cotă regională pentru Container Apps.

```bash
azd version
az version
docker info
azd auth login
az login
```

Folosește același abonament în ambele instrumente CLI. Comenzile de mai jos sunt în Bash.

## Implementare și verificare

Din directorul rădăcină al depozitului:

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

**Succes:** health 200; list 200 cu **cinci** produse; produsul 1 este un Laptop
la prețul de 999.99 cu stoc 50; produsul necunoscut returnează 404.
Descrierile sunt incluse în răspunsuri; marcajele temporale variază.

Provisionarea inițială folosește imagini publice hello-world pe portul 80 astfel încât
să nu încerce să tragă imagini inexistente dintr-un registru gol. Modulele Bicep
și fișierele de parametri specifice serviciului le înlocuiesc cu imagini construite și porturile/probele aplicației în timpul
`azd deploy`. Parametrii principali păstrează numele imaginilor publicate pentru provisioning-ul ulterior.

Pentru integrare, intrările principale rămân `environmentName`, `location`,
`apiGatewayImage`, și `productServiceImage`. Valorile imaginii se asociază cu
`SERVICE_API_GATEWAY_IMAGE_NAME` și `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
Parametrii serviciului utilizează `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, și `PRODUCT_SERVICE_HOST` ieșiri. Endpointul registrului
este `AZURE_CONTAINER_REGISTRY_ENDPOINT`; endpointul public de verificare este
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` este un URL HTTPS intern.
Nu există acreditări noi furnizate de utilizator sau parametri de configurare.

## Servicii și rețelistică

| Serviciu | Endpoint-uri expuse | Resurse implicite |
|---|---|---|
| Gateway | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 replici |
| Product | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, 1 GiB, 1–10 replici |

Ingresul pentru produs are `external: false` și `allowInsecure: false`. Bicep injectează
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` în gateway. HTTP ar
redirect; HTTPS corespunde ingress-ului configurat. Un nume DNS scurt trebuie să corespundă
**numele real al Container App**, nu cheii logice a serviciului `product-service`.
Nu încercați să apelați direct URL-ul intern de pe laptopul dvs.

Gateway-ul are un timeout de cinci secunde pentru apelurile de produse. ID-urile de produs lipsă
sunt returnate ca 404; erorile de transport/și alte erori de backend returnează 503. Gateway-ul
`/health` verifică doar gateway-ul, nu disponibilitatea backend-ului.
Răspunsurile nu expun adresele backend-urilor sau detaliile excepțiilor. JSON-ul malformat
returnează 400, un corp JSON prea mare returnează 413, iar rutele necunoscute returnează JSON 404.

## Fișiere și configurare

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

Scalarea, CPU/memorie, porturile și probele sunt setate în `infra/app/*.bicep`. Modificați acele
fișiere și rulați `azd up` pentru a aplica infrastructura și a redeploya. Nu există
un parametru de variabilă de mediu `GATEWAY_MAX_REPLICAS` în acest exemplu.

Pentru modificări numai de cod:

```bash
azd deploy product-service
azd deploy api-gateway
```

Imaginea Node folosește Node 26 LTS; imaginea Python folosește Python 3.15, care respectă
cerința impusă de Microsoft OpenTelemetry 1.6.0 `Python >=3.10` este îndeplinită. Ambele rulează ca utilizatori non-root și se leagă la
`0.0.0.0`. Verificările Ingress/folosesc portul 8080 (gateway) și 8000 (produs), respectiv.
Descărcările private de imagini folosesc identități gestionate separate, cu domeniu de aplicare limitat la registru `AcrPull`,
nu parole de administrator ale registrului. Contul de administrator al registrului este dezactivat.

Pentru testele de regresie ale codului sursă, utilizați local Python 3.15 și Node.js 26.12.1 sau o versiune ulterioară din seria 26.x:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

Se așteaptă: trec șase teste ale produsului și opt rezultate ale testelor Node. Testele Gateway
exercită un backend local de testare, inclusiv timeout, deconectare, eroare 500 a backendului,
404, ID-uri nevalide, JSON malformat și date de intrare prea mari. Nu au nevoie de acreditări
Azure. Regresiile cu telemetria activată exercită, de asemenea, SDK-urile reale în procese noi,
capturând local span-urile în loc să le trimită către Azure.
Consultați [ghidul privind versiunile și testele HTTP](../README.md#versions-and-local-regression-checks)
pentru versiunile stabile exacte, sursele oficiale și argumentele opționale de compilare pentru oglinda de pachete.

## Dezvoltare locală cu Docker

Rulați din acest director exemplu. Folosiți o rețea definită de utilizator, **nu `localhost`
pentru ca un container să ajungă la celălalt**:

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

Așteptat: cinci produse. HTTP este folosit numai pentru această rețea locală Docker.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## Monitorizare

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` deschide o vizualizare de portal; nu transmite în flux jurnalele terminalului.
SDK-ul Node trebuie pornit **înainte de încărcarea Express și Axios**. Application
Insights 3.17.1 acceptă mediul de execuție Node.js 26.15.0 testat (motorul său Node 26
are intervalul `^26.12.1`). Suprascrierile npm mențin în mod deliberat exporterul său la
`1.0.0-beta.47`, corespunzând dependenței din Azure Monitor 1.21.0, iar API-ul OpenTelemetry
la `1.9.1`, în intervalul de dependențe peer al SDK-ului 2.x. Exporterul `beta.48` introduce SDK 3.x
dependențe; permiterea ambelor generații API în acest graf a cauzat erori de înregistrare
și un furnizor de trasare no-op. Păstrați aceste constrângeri de compatibilitate până când
o actualizare a SDK-ului trece testul de regresie pentru telemetria activată.
Suprascrierea pentru instrumentarea HTTP fixează versiunea `@opentelemetry/instrumentation-http` la
`0.222.0` pentru a remedia [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
Această versiune redactează parametrii de interogare sensibili cunoscuți, precum datele de autentificare din URL-uri semnate,
din spanurile cererilor primite. Testul de regresie pentru telemetrie verifică această
redactare, păstrând în același timp parametrii de interogare care nu sunt sensibili.

SDK-ul Node colectează solicitările gateway-ului/și dependențele. Python folosește distribuția acceptată
`microsoft-opentelemetry` distro, nu OpenCensus, care a fost retras. Înainte de crearea aplicației Flask,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
configurează instrumentarea automată a solicitărilor Flask și instrumentarea dependențelor acceptate
și jurnalele aplicației. Importă `Flask` **după** apelul respectiv: instrumentorul
înlocuiește `flask.Flask`, astfel încât o importare anterioară `from flask import Flask`
păstrează o clasă fără instrumentare chiar dacă jurnalele și dependențele HTTP funcționează.
Distro-ul citește
`APPLICATIONINSIGHTS_CONNECTION_STRING` din mediul de execuție, injectată ca un
secret Container Apps prin Bicep. Nu este pornit niciun exportator de telemetrie atunci când acea valoare
lipsește, astfel încât testele locale funcționează offline. Instrumentarea Node și Python ar trebui să
propagheze contextul standard de trasare; ingestia în Azure și corelarea între servicii
necesită în continuare verificare după implementare.

Spanurile HTTP SERVER de intrare ar trebui să populeze `requests`; cele HTTP CLIENT de ieșire
populează `dependencies`. Mesajele Python `logger.info` populează `traces`,
nu `requests`, chiar și atunci când textul lor spune „Request”. Mesajele Gateway `console.log`
rămân jurnale stdout; telemetria consolei nu este activată. Eșantionarea și
întârzierea ingestiei înseamnă că aceste tabele nu au neapărat același număr de rânduri.
Un runtime nesetat `OTEL_SERVICE_NAME` produce un rol de rezervă precum
`unknown_service:python3.15`; acest lucru, de unul singur, nu înseamnă că urmărirea solicitărilor este defectă.
Acea variabilă de runtime nu este injectată în prezent de Bicep și nici mapată din azd env.

În Application Insights Logs, generați solicitări și inspectați:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Pentru mesajele aplicației Python:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

Permiteți întârzierea ingestiei și eșantionarea; nu vă așteptați la un număr exact de solicitări sau o
latență garantată. Nu sunt configurate alerte personalizate sau tablouri de bord.

## Exerciții practice

### Exercițiul 1: Modificați catalogul

**Punct de plecare:** `src/product-service/main.py`.
**Scop:** verificați implementarea serviciului independent.
Schimbați stocul Laptopului de la 50 la 49 în lista fixă `products`, rulați
`azd deploy product-service`, apoi solicitați `${GATEWAY_URL}/api/products/1`.

**Criterii de succes / soluție:** HTTP 200 cu `"stock":49`. Restaurați 50 și redeployați.
**Problemă frecventă:** editarea gateway-ului în locul serviciului care deține catalogul.
Aceasta modifică datele sursă, nu o bază de date persistentă de inventar.

### Exercițiul 2: Verificați configurarea replicilor

**Punct de plecare:** `infra/app/product-service.bicep`.
**Scop:** observați o modificare de infrastructură fără a ghici autoscalarea.
Schimbați `minReplicas: 1` la `minReplicas: 2`, rulați `azd up`, apoi:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**Criterii de succes:** minimul configurat este 2 și maximul rămâne 10.
Restaurați minimul la 1 și rulați `azd up`.
**Problemă frecventă:** `azd deploy` singur nu aplică modificările infrastructurii partajate fără legătură.
Nu setați `maxReplicas` la zero ca simulare a unui eșec.
Acest lucru verifică configurația, nu un test de încărcare sau un număr garantat instantaneu de replici.

### Exercițiul 3: Testați gestionarea serviciului indisponibil local

**Punct de plecare:** ambele containere locale Docker de mai sus rulează.
**Scop:** distingeți eșecul backend de un produs lipsă.
Opriți doar containerul produs:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**Criterii de succes:** în timp ce este oprit, gateway-ul returnează 503 cu
`"error":"Product service unavailable"`; după repornire, lista returnează 200.
Reîncercați după o scurtă întârziere de pornire dacă este necesar.
**Problemă frecventă:** oprirea gateway-ului testează un eșec diferit (fără răspuns HTTP).

## Costuri și lacune în producție

Replicile minime implicite mențin compute-ul activ. Registry și monitorizarea implică, de asemenea,
costuri. Nu există un total fix validat de 50$ pe lună: estimați CPU/memorie regională,
ore de replici, solicitări, registry și păstrarea jurnalelor în
[calculatorul de prețuri Azure](https://azure.microsoft.com/pricing/calculator/).
Ștergeți resursele de învățare prompt.

Munca de producție include autentificarea/autorizarea, identități gestionate cu domeniu de aplicare limitat,
date persistente, intrări/validarea răspunsurilor, verificarea observabilității,
încărcare și/testarea defecțiunilor, CI/CD, alerte și proceduri de recuperare. Adăugarea unei comenzi
serviciu, coadă sau bază de date este o sarcină de implementare separată, nu un exercițiu finalizat
sau o funcționalitate deja disponibilă aici.

## Depanare și curățare

- **Imagine negăsită la prima furnizare:** procesul bootstrap ar trebui să folosească imaginea publică;
  verificați valorile implicite ale parametrului pentru imaginea principală și mapările modulului de implementare.
- **503 produse:** verificați jurnalele produsului, revizia imaginii și URL-ul HTTPS intern injectat.
- **404 cale neașteptată:** API-ul produsului este doar pentru citire; verificați ruta, nu un handler CRUD inexistent.
- **Fără telemetrie:** inspectați șirurile de conexiune din timpul execuției fără a le expune și
  permiteți o întârziere la ingestie. Confirmați că variabila de mediu pentru șirul de conexiune este
  prezentă înainte de pornire; rulările locale lasă intenționat telemetria dezactivată.
  Păstrați pornirea SDK înaintea importurilor frameworkului și instalați fișierul lockfile inclus în commit
  cu `npm ci`; generațiile mixte ale API-ului OpenTelemetry pot dezactiva în mod silențios furnizorul
  Node. Numai înregistrarea urmelor nu dovedește instrumentarea cererilor Flask.

Din acest director exemplu:

```bash
azd down
```

Revizuiți solicitările de ștergere și verificați că grupul de resurse dedicat este eliminat.

[Anterior: Flask API](../../../../../examples/container-app/simple-flask-api) · [Următor: Aplicație bază de date](../../../../../examples/database-app) ·
[Dezvoltare AI](../../../docs/chapter-02-ai-development/README.md) ·
[Pagina principală a cursului](../../../README.md) · [Raportați o problemă](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->