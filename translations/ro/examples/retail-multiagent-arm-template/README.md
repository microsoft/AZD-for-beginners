# Schelet de infrastructură Multi-Agent pentru Retail

**Exemplu avansat de arhitectură — nu o aplicație multi-agent funcțională.**

[Pagina cursului](../../README.md) ·
[Capitolul 5](../../docs/chapter-05-multi-agent/README.md) ·
[Plan de arhitectură](../retail-scenario.md)

## Ce se implementează

Acest director conține un șablon ARM, parametri și un script de implementare Bash.
Nu există **nicio sursă `azure.yaml` sau aplicație retail**.

| Resursă | Starea reală după furnizare |
|---|---|
| Cont principal Azure OpenAI | `chat` implementare utilizând `gpt-6.1-sol` versiune `2026-09-29`, `GlobalStandard` |
| Cont OpenAI secundar (opțional) | `inventory` implementare, model `gpt-5.4-mini` versiune `2026-03-17`, `GlobalStandard` |
| Cont pentru embeddings (opțional) | `embedding` implementare, `text-embedding-3-small` versiune `1`, `GlobalStandard`; fără flux de indexare |
| Cont OpenAI pentru evaluare | `grader` implementare, model `gpt-6.1-sol` versiune `2026-09-29`, `GlobalStandard`; fără evaluator |
| AI Search | Serviciu gol; fără index sau documente |
| Stocare | Gol `documents` și `uploads` containere de bloburi |
| Cosmos DB | Cont serverless, `chathistory` bază de date, `conversations` container partiționat după `/userId`, TTL de 30 de zile pentru elemente |
| Container Apps | Routerul și frontendul rulează ambele `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` pe portul 80 |
| Key Vault (opțional) | Seif gol cu RBAC activat; **fără secrete sau atribuiri de roluri** |
| Application Insights / Log Analytics (opțional) | Resurse și colectarea jurnalelor de mediu; fără instrumentare personalizată a aplicației, alerte sau tablouri de bord |
| Document Intelligence | Cont S0; fără flux de procesare a documentelor |

Bing Search v7 clasic a fost retras pe 11 august 2025 și **nu este disponibil**.
Nu este implementată nicio integrare de fundamentare web de înlocuire.

**Nu sunt incluse:** agenți client/inventar, API-ul routerului `/chat`, interfața de chat frontend,
schema căutării sau scripturi de ingestie, Azure Container Registry, endpoint-uri private,
identități gestionate, atribuiri RBAC, failover automat, Front Door, scanner red-team,
CLI evaluare, autentificare sau CI/CD.

Un mesaj de succes ARM confirmă doar aprovizionarea resurselor. Nu certifică
funcționalitatea aplicației, securitatea, disponibilitatea sau pregătirea pentru producție.

## Cerințe preliminare și costuri

- Bash (Git Bash/WSL pe Windows) și
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, disponibil ca `python3`, pentru verificarea preliminară, doar în citire, a ciclului de viață al modelului/SKU/cotă
  Verificare preliminară. Folosește doar biblioteca standard Python.
- Un abonament cu permisiuni pentru a crea toate resursele enumerate.
- Verificați disponibilitatea pentru **fiecare model/versiune/SKU în fiecare regiune selectată** și
  cota pentru abonamentul dvs. Valorile implicite sunt exemple, nu garanții.
  Consultați [disponibilitatea modelelor](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Alegeți un grup de resurse dedicat pe care îl puteți șterge după testare.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Locații implicite: principală `eastus2`, secundară `westus3`, embeddings `francecentral`;
evaluatorul folosește implicit regiunea principală, cu excepția cazului în care `graderLocation` este furnizat.
`--no-multi-region` omite conturile secundare și embeddings; nu omite contul de
evaluator.

Căutarea este taxată cât timp este aprovizionată chiar dacă este goală. Replica minimă a containerelor,
redundanța stocării, solicitările/stocarea Cosmos DB, tokenii modelului, apelurile Inteligenței Documentare
și ingestia/stocarea logurilor pot adăuga costuri. Nu există un **total lunar fix sau validat**.
Estimați SKU-urile exacte în
[calculatorul de prețuri Azure](https://azure.microsoft.com/pricing/calculator/) și
configurați un buget înainte de implementare.

### Moduri de implementare

Aceste setări sunt dimensiuni ale resurselor, **nu certificate de producție sau SLA**:

| Mod | Unități capacitate chat / mini / embedding / evaluator | Replici router | Replici frontend | Nivel căutare | Stocare |
|---|---|---|---|---|---|
| minim | 10 / 10 / 20 / 5 | 0–3 | 1–2 | basic, 1 replică | Standard_LRS |
| standard | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standard, 1 replică | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 2 replici | Standard_GRS |

Unitățile de capacitate pentru model sunt specifice modelului/SKU; nu le adunați ca un TPM universal
garantat. Premium nu activează Container Apps cu redundanță zonală: asta necesită
un design de rețea suplimentar. Căutarea Basic suportă căutarea vectorială, sub rezerva
limitelor serviciului; nu este incompatibilă în mod inerent cu vectorii.

`GlobalStandard` procesarea nu este limitată la regiunea contului. Dacă aveți
cerințe privind rezidența datelor, selectați un SKU regional acceptat/SKU de zonă de date și actualizați
atât implementarea, cât și verificările prealabile corespunzătoare, înainte de utilizare.

## 🚀 Implementare rapidă

Revizuiți mai întâi `azuredeploy.json` și `azuredeploy.parameters.json`. Comenzile
de mai jos **crează resurse Azure taxabile**; nu sunt verificări offline.

Din rădăcina depozitului:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

Scriptul utilizează căi relative la propriul director și verifică autentificarea/instrumentele/argumentele,
respinge modelele care nu sunt listate ca fiind disponibile în general pentru regiunea lor/SKU, verifică
capacitatea agregată a modelului în raport cu cota disponibilă, creează grupul de resurse dacă
lipsește, validează implementarea, asigură resursele și
afișează rezultate care nu sunt secrete. Nu sunt necesare `jq`, popularea datelor, recuperarea secretelor sau
configurarea aplicației după implementare și nu sunt efectuate.

Folosește `--subscription "$SUBSCRIPTION_ID"` pentru a selecta un abonament fără a modifica
valorile implicite partajate ale Azure CLI. Pentru o verificare doar în citire a modelului, rulează
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
Rulează testele de regresie offline ale acestuia cu
`python3 -m unittest discover -s . -p "test_*.py"`.

Valorile implicite ale liniei de comandă ale scriptului suprascriu valorile corespunzătoare din
fișierul de parametri. Editează fișierul de parametri pentru setări cum ar fi regiunile secundare/terțiare;
folosește implementarea directă CLI dacă ai nevoie de suprascrieri arbitrare ale parametrilor:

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

Provisionarea poate dura 15–45 de minute sau mai mult și poate eșua din cauza cotelor regionale sau
a restricțiilor ciclului de viață al modelului. Nu reîncerca orbeste: citește întâi operația eșuată.

## Opțiuni de configurare

| Parametru | Valoare implicită în șablon | Semnificație |
|---|---|---|
| `projectName` | Obligatoriu (`retail` în fișierul de parametri) | 3–10 litere mici/cifre |
| `location` | Locația grupului de resurse | Regiune principală (`eastus2` în fișierul de parametri) |
| `secondaryLocation` | `westus3` | Regiunea contului de model mini |
| `tertiaryLocation` | `francecentral` | Regiunea contului de embeddings |
| `graderLocation` | Regiune principală | Regiunea contului evaluatorului independent |
| `environmentName` | `dev` | `dev`, `staging`, sau `prod`; doar numele, nu un comutator de consolidare a securității |
| `deploymentMode` | `standard` | SKU/selecția capacității |
| `enableMultiRegion` | `true` | Adăugarea conturilor secundare și de embeddings |
| `enableMonitoring` | `true` | Adăugarea Insights/colectarea jurnalelor spațiului de lucru și ale mediului |
| `enableSecurity` | `true` | Crearea exclusivă a unui seif gol cu RBAC activat |

Parametrul înșelător `openAiApiVersion` a fost eliminat: o versiune API de data-plane
nu controlează versiunile resurselor ARM sau versiunile modelului. Perechile nume/versiune ale modelului
sunt în `variables.modelDeployments`; verifică-le împreună cu SKU-ul de implementare.

## Verifică provisionarea

Folosește numele de implementare din ieșirea scriptului sau `az deployment group list`.
Pentru implementarea directă de mai sus:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Se așteaptă: starea implementării `Succeeded`. Pentru o eroare, inspectează detaliile erorii operației.
Ieșirea listei de resurse singură nu este o verificare fiabilă a stării provisionării.

Testează placeholder-ul **root**, nu un endpoint inexisten agent:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Se așteaptă: pagină HTTP 200 hello-world, **nu un răspuns de chat**. O eroare HTTP
nu este considerată o verificare reușită.

Pentru a testa toate cele patru implementări de modele cu **doar intrări sintetice** (facturabile),
folosiți verificatorul de testare fără parolă. Identitatea cu care v-ați autentificat are nevoie de o permisiune de inferență
precum rolul **Cognitive Services OpenAI User**, atribuită noilor conturi sau
grupului dedicat acestora. Permisiunea la nivelul planului de gestionare, de una singură, nu acordă acces la inferența modelului
propriu-zisă. Șablonul nu atribuie acest rol în locul dvs.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

Rulați acest lucru din directorul acestui exemplu după o **implementare multiregională** . Implementarea
rapidă pentru o singură regiune omite intenționat inventarul și embeddingurile, așa că
nu poate trece această verificare pentru cele patru implementări. Setați `SUBSCRIPTION_ID` și `RG` în mod privat;
nu faceți commit cu valorile acestora sau cu rezultatul implementării.

Așteptat: conversație finalizată/inventar/verificările evaluatorului cu utilizare pozitivă a tokenurilor și
doi vectori de încorporare finiți, nenuli, cu 1.536 de dimensiuni. Verificarea inventarului folosește
un produs fictiv și îi verifică SKU-ul. Verificatorul folosește tokenuri Entra
cu durată scurtă, păstrate în memorie, nu recuperează chei API, refuză redirecționările și nu
afișează endpointuri, identificatori de resurse, textul modelului sau valorile vectorilor de încorporare.

Solicitările Responses setează `store: false`; acest lucru nu dezactivează politicile aplicabile ale Azure privind
jurnalizarea serviciului sau monitorizarea abuzurilor. Azure primește solicitările sintetice de testare
și `GlobalStandard` procesarea poate avea loc în afara regiunii contului.
Tokenurile de raționament se iau în calcul la limita de ieșire; un răspuns incomplet reprezintă o verificare eșuată, nu un test reușit doar la nivel HTTP.
Acestea sunt teste smoke de implementare,
nu dovezi ale unui agent implementat, ale integrării inventarului, ale unui pipeline de regăsire,
sau ale failoverului între regiuni.

## 🔧 După implementare: Pașii următori

Aceasta este o **listă de sarcini pentru dezvoltare**, nu un exercițiu finalizat:

1. Implementează agenți autentificați pentru clienți/inventar și contractul routerului.
2. Implementează frontend-ul și validează-i configurația.
3. Creează și populează un index de căutare cu o dimensiune/profil care să corespundă
   modelului tău de embedding și gestionează eșecurile și actualizările documentelor.
4. Creează un registru și configurează identitatea/permisiunile pentru pull image.
5. Construiește și împinge imagini reale. Schimbă porturile și probele de acces Container App
   să corespundă acelor imagini înainte de testare; aici portul 80 aparține placeholder-elor.
6. Configurează secrete sau identități gestionate și roluri scoped de data-plane. Nu
   face referire la nume imaginare de secrete: acest șablon nu creează secrete de aplicație.
7. Instrumentează aplicațiile, configurează alertele, testează eșec/recuperare și evaluează
   rezultatele cu ground truth reprezentativ și revizuire umană.

Vezi [planul arhitectural](../retail-scenario.md) pentru limitele proiectării.

## Depanare și limite de securitate

- **Model indisponibil:** actualizați modelul/versiunea/SKU-ul și regiunea împreună. Scriptul
  se oprește înainte de crearea resurselor dacă ciclul de viață, SKU-ul sau cota nu pot fi confirmate.
  Comenzile directe `az deployment` ocolesc verificarea preliminară a modelului din script.
- **Capacitatea regională Search:** `InsufficientResourcesAvailable` poate fi insuficientă chiar
  după ce validarea ARM reușește. Inspectați operațiunea de implementare eșuată; verificările de
  cotă pentru model nu rezervă capacitatea Search. Folosiți o regiune acceptată și aprobată
  sau reîncercați numai după modificarea capacității și eliminați resursele parțiale de testare.
- **Monitorizarea dezactivată:** destinația jurnalelor de mediu este `none`, nu o
  configurație Log Analytics goală și nevalidă.
- **Doar substituenți:** `/chat`, evaluarea agentului și ingestia fișierelor nu există.
- **Rețea/identitate:** punctele finale publice și autentificarea locală sunt activate.
  Simpla activare a RBAC pentru Key Vault nu creează atribuiri de roluri sau identități.
- **Producție:** adăugați autentificare, identități cu domeniu de aplicare restrâns, gestionarea secretelor,
  rețelistică privată, după caz, o arhitectură de disponibilitate și teste operaționale.
  Conturile de model cu mai multe regiuni nu asigură, prin ele însele, comutarea automată în caz de defecțiune.

## Curățare

Nu există niciun proiect AZD aici; `azd down` nu este comanda de curățare.
După ce verifici că grupul conține doar resursele tale de învățare:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Se așteaptă după terminarea ștergerii: `false`. Resursele Key Vault și Cognitive Services
șterse soft pot păstra nume; purjarea necesită permisiuni corespunzătoare.
Verifică Cost Management pentru taxe întârziate de utilizare.

[Raportează o problemă](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->