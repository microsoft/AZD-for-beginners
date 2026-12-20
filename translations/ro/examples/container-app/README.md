# Exemple de implementare a aplicațiilor container cu AZD

Acest director conține două mostre de învățare cu cod sursă, Dockerfile-uri,
infrastructură Bicep și `azure.yaml`. Nici una nu este pregătită pentru producție.

## Alegeți un exemplu

| Mostră | Ce este implementat | Precondiție |
|---|---|---|
| [API Flask simplu](../../../../examples/container-app/simple-flask-api) | API CRUD Python unic, elemente în memorie, sonde de sănătate, scalare HTTP | Cunoștințe de bază CLI și HTTP |
| [Microservicii cu două servicii](../../../../examples/container-app/microservices) | Gateway Node.js, serviciu intern Python doar citire pentru produs, telemetrie și scalare | Completați mai întâi mostra cu un singur serviciu |

Alocați 30–60 de minute incluzând configurarea și verificarea. Timpurile de aprovizionare Azure variază.

## Precondiții

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) pentru comenzile de verificare
- Docker cu daemon-ul său pornit pentru construirea acestor imagini de container
- Un abonament Azure cu permisiuni de creare resurse și cotă regională suficientă
- Bash pentru exemplele din shell, sau comenzi echivalente PowerShell

```bash
azd version
az version
docker info
azd auth login
az login
```

Cele două instrumente au sesiuni de autentificare separate. Folosiți o versiune stabilă actuală de azd; versiunea curentă
validată la momentul revizuirii (2026-12-10) este 1.40.1. Afirmațiile privind versiuni minime mai vechi nu constituie o
garanție de compatibilitate.

## Pornire rapidă

Din rădăcina depozitului:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Așteptat: HTTP 200 cu `"status": "healthy"`. Urmați exemplul din README pentru a crea,
citi, actualiza și șterge un element, și pentru a inspecta jurnalele.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

Provisionarea inițială folosește o imagine publică hello-world pe portul 80. Fișierele de parametri specifice serviciului
Bicep permit lui `azd deploy` să o înlocuiască cu imaginea aplicației construite
și cu portul/probele aplicației corecte (8000 pentru Flask/product, 8080 pentru gateway).
Păstrează aceste fișiere cu setările lor `azure.yaml` `module`.

## Configurare: ce modifică ce

`azure.yaml` selectează directoarele sursă, limbajele, gazdele și modulele de implementare.
CPU/memoria containerului, ingress, probele, numărul de replici și regulile de scalare sunt definite
în **Bicep**, nu în proprietăți arbitrare `resources`, `scale` sau `regions` ale serviciului.

`azd env set SOME_VALUE ...` stochează o valoare locală. Aceasta schimbă o
resursă implementată doar când un parametru, o mapare de mediu sau un hook consumă în mod explicit acea
valoare. Aceste exemple nu consumă `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE` sau setări personalizate de canary din valorile mediului azd.
Editează fișierul Bicep relevant și rulează `azd up` pentru a reproviziona și implementa din nou.

Nu pune codul sursă al aplicației sub `infra/`. `project` trebuie să indice către directorul
sursă care conține Dockerfile și manifestul dependențelor.

## Monitorizare și costuri

- `azd monitor --logs` deschide o vizualizare în portal; nu este un flux de jurnale de terminal.
  Utilizați `az containerapp logs show --follow` cu numele efectiv al resursei.
- API-ul simplu scrie jurnalele stdout colectate prin Container Apps/Log Analytics.
  Resursa Application Insights provisionată nu este instrumentată automat.
- Gateway-ul de microservicii utilizează SDK-ul Application Insights pentru Node.js; serviciul Python
  utilizează distribuția Microsoft OpenTelemetry acceptată pentru solicitările Flask,
  dependențele acceptate și jurnalele aplicației atunci când este setat șirul său de conexiune.
- Scalarea la zero poate reduce costurile de calcul, dar registrul și ingestia/stocarea
  pot costa în continuare. Configurațiile implicite pentru microservicii mențin replicile în execuție.
  Estimați costurile în funcție de regiune și utilizare în
  [calculatorul de prețuri Azure](https://azure.microsoft.com/pricing/calculator/).

## Modele avansate — implementări neincluse

Acestea sunt direcții de proiectare, nu proiecte locale suplimentare sau fragmente de cod gata de rulare:

- **Date persistente și autentificare:** înlocuiți stocările în memorie și adăugați
  autentificare/autorizare Microsoft Entra ID înainte de producție.
- **Blue-green/canary:** utilizați modul cu mai multe revizuiri al Container Apps, etichete de revizuire,
  ponderi de trafic, verificări de sănătate și proceduri de revenire.
  Nu există o configurare `deploymentStrategy: canary` azd în aceste exemple.
  Consultați [gestionarea reviziilor](https://learn.microsoft.com/azure/container-apps/revisions).
- **Multi-regiune:** creați medii și aplicații separate în Bicep și proiectați
  rutare globală și consistență a datelor. O listă de servicii `regions` nu este un mecanism de implementare azd.
- **Lucrători în coadă:** adăugați sursa lucrătorului, dependențe, resurse de coadă, un serviciu gestionat
- **Lucrători în coadă:** adăugați sursa lucrătorului, dependențele, resursele cozii, un gestionat
  identitate cu roluri pe planul de date și o regulă de scalare autentificată. Nu copia
  o cale `src/worker` goală și să te aștepți la un proiect ce poate fi rulat.
- **Dapr:** provisionați componentele, configurați sidecar-ul, instalați SDK-ul corespunzător,
  și implementați gestionarea erorilor pentru state/pub-sub.
- **Secrete:** utilizați identitate gestionată și atribuirile de rol acolo unde este posibil. Simplul
  fapt de a crea un Key Vault nu oferă aplicațiilor acces sau încărcarea secretelor.

## Versiuni și verificări locale de regresie

Imaginile utilizează Node.js 26 LTS și Python 3.15. Microsoft OpenTelemetry 1.6.0
declară `Python >=3.10` fără o limită superioară; clasificatorii săi PyPI listează în prezent
versiuni până la 3.14, ceea ce nu reprezintă o excludere explicită a versiunii 3.15.
Dependențele sunt fixate la versiuni stabile verificate la 2026-12-10.

• **API-uri Python**: Flask 3.1.3, Werkzeug 3.1.9 și Gunicorn 27.0.1.
• **Gateway**: Express 5.3.0, Axios 1.22.0 și Application Insights 3.17.1.
  `npm ci` utilizează fișierul lock versionat și verificat pentru integritate.
  Suprascrierile de compatibilitate păstrează exporter `1.0.0-beta.47` și API-ul OpenTelemetry
  `1.9.1` pentru graful OpenTelemetry 2.x al SDK-ului; exporter `beta.48` preia un
  graf incompatibil 3.x. Testul real de regresie cu SDK-ul activat protejează această limită.
• **Telemetrie Python**: `microsoft-opentelemetry` 1.6.0 înlocuiește pachetul retras
  `opencensus-ext-azure`. Distribuția sa stabilă include versiuni preliminare upstream ale
  instrumentărilor OpenTelemetry/exportoarelor; acesta este setul de dependențe al pachetului acceptat
  și nu înseamnă că fiecare pachet tranzitiv este GA.
• **Descărcările imaginilor**: fiecare aplicație are propria identitate gestionată atribuită de utilizator, cu
  domeniu limitat la registry `AcrPull`; parolele de administrator ale registry-ului sunt dezactivate. Principalul care efectuează implementarea
  are nevoie de permisiunea de a crea atribuiri de roluri, precum și resurse.
  `LegacyRegistryPermissions` selectează explicit modul RBAC al ACR pentru `AcrPull`;
  trecerea la ABAC necesită roluri diferite pentru repository-uri.

Urmați mai întâi comenzile de testare a sursei pentru fiecare exemplu. Apoi, din rădăcina depozitului,
rulați testele comune de verificare rapidă HTTP numai pe **containerele dvs. locale**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

Publicați portul produsului 8000 ca port gazdă 8001 pentru verificările directe ale produsului.
URL-urile neconfigurate omit acel eșantion. Opriți doar containerul produsului, apoi testați tratarea erorilor
cu `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
și aceeași comandă unittest (lăsați `PRODUCT_URL` neconfigurat). Reporniți-l după aceea.
Testele acoperă operațiuni CRUD reale, produse cu acces doar pentru citire, redirecționarea prin gateway și sanitizarea
erorilor 503. Nu sunt necesare operațiuni Azure sau acreditări.

Referințe oficiale: [Ciclul de viață Python](https://devguide.python.org/versions/),
[Versiuni Node.js](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Suport API și runtime Microsoft OpenTelemetry 1.6.0](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[Istoricul lansărilor upstream](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
și [Recomandarea de integrare inițială a Microsoft](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Buildurile Docker folosesc implicit PyPI public/npm. Dacă mediul dvs. folosește un mirror aprobat
anonim, transmiteți `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` sau
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`. Nu includeți niciodată acreditări în build
argumente, fișiere lock, `.env` fișiere, sau codul sursă comis. Regenerați fișierul de blocare npm
cu `npm install --package-lock-only --omit-lockfile-registry-resolved` astfel încât
de flux specifice mediului/URL-urile conturilor să nu fie înregistrate; hashurile de integritate rămân.

Șabloanele Bicep folosesc API-uri stabile:
[Container Apps/medii 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
și [grupuri de resurse 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
Compilarea locală nu dovedește reușita implementării; pachetele mai vechi de tipuri Bicep pot
avertiza că cea mai recentă schemă Registry nu este disponibilă.

### Instantaneu de validare — 2026-12-10

Imaginea gateway-ului a fost construită cu succes pe motorul Docker local ARM64
(Node.js 26.15.0). Ambele imagini Python au fost reconstruite și testate cu
`--platform linux/amd64`, rulând Python 3.15.3. Toate imaginile rulează cu UID 1000. A fost utilizată o anonimă și aprobată
oglindă de pachete, deoarece negocierile TLS ale CDN-urilor publice de pachete au eșuat în
mediul de testare; nu au fost dezactivate verificările certificatelor și nu a fost retrogradată nicio versiune.
`azd` setează implicit compilările de imagini Container Apps la AMD64; testele locale ale imaginilor nu reprezintă un
substitut pentru validarea implementării și a ingestiei telemetriei în Azure.

• **Teste ale codului sursă**: Flask 5/5, produs 6/6, gateway 8/8 trecute, inclusiv un timeout real de
  cinci secunde pe fiecare rută de produs a gateway-ului. Ambele imagini Python au trecut
  `python -m pip check`; gateway-ul `npm ls --omit=dev` nu a raportat nicio problemă.
• **Teste HTTP de verificare rapidă**: toate cele trei suite au trecut în containerele construite, pe
  porturi loopback alocate dinamic. Oprirea doar a containerului produsului
  a generat răspunsuri 503 sanitizate de la gateway; repornirea lui a restabilit răspunsurile 200.
  Cele efectuate cu serviciul oprit/și cele de după repornire au omis intenționat cele două suite fără legătură.
  Aceste verificări complete ale stivei au folosit inițial Python 3.14; după actualizarea la 3.15.3,
  ambele imagini Python au trecut testele codului sursă, verificările dependențelor și verificările reale
  CRUD HTTP cu Gunicorn/doar în citire, din nou pe AMD64.
• **Pornirea telemetriei**: exporterul de consolă al distribuției Microsoft instalate
  a emis offline un span real pentru o cerere Flask. Exportul și ingestia în Azure nu au fost
  testate. Testele de regresie ulterioare cu telemetria activată au reprodus absența spanurilor
  SERVER înainte de remedierea ordinii importurilor framework-ului. Și Node a necesitat un graf de dependențe OpenTelemetry curat și
  compatibil: versiunile API mixte anterioare
  lăsau un provider fără operații, deși testele doar HTTP treceau. Fișierul lock reparat
  se generează fără avertismentele anterioare privind rezolvarea dependențelor peer, iar SDK-ul real
  exportă acum spanurile capturate local pentru cereri și/dependențe, cu un ID de urmă comun.
• **Infrastructură**: aceste comenzi rulate doar local au compilat ambele șabloane principale
  și modulele serviciilor lor cu Bicep 0.48.1:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

Compilatorul a avertizat `BCP081` pentru Registry API 2026-11-01 (tipuri care încă nu erau prezente în
acel pachet local de compilator) și a anunțat o versiune mai nouă de Bicep; niciun instrument global nu a fost
actualizat. `git diff --check -- examples/container-app` a trecut. Depozitul
verificatorul offline de linkuri a validat toate cele trei fișiere README editate: 15 linkuri locale, zero
erori (rulat într-un container temporar deoarece gazdei îi lipsea Markdown).
Nicio resursă Azure
operațiuni, implementare în cloud, publicare de imagini sau verificare a telemetriei în timp real
Furnizarea/implementarea și propagarea Azure RBAC
rămân verificări de integrare separate.

## Curățare

Din directorul exemplului:

```bash
azd down
```

Revizuiți solicitările de ștergere și confirmați că grupul de resurse dedicat este eliminat.
Nu utilizați aceste exemple ca bază pentru producție fără un design și teste suplimentare.

[Indexul exemplelor](../README.md) · [Pagina cursului](../../README.md) ·
[Documentația Container Apps](https://learn.microsoft.com/azure/container-apps/) ·
[Raportați o problemă](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->