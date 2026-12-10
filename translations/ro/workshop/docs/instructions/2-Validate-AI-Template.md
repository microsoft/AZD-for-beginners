# 2. Validați un șablon

> Ghidul sursă a fost verificat în raport cu AZD 1.37.2 și exemplul actual la 4 noiembrie 2026. Capturile de ecran au scop ilustrativ; navigarea în portal, valorile implicite ale șablonului și disponibilitatea serviciilor se pot schimba. Această verificare nu a efectuat o implementare Azure în timp real.

> [!TIP]
> **La finalul acestui modul, veți putea:**

    - [ ] Identify the sample's prerequisites and intended resources
    - [ ] Deploy the selected template into an intentional environment
    - [ ] Verify the application and agent behavior separately from deployment success
    - [ ] **Lab 2:** Record evidence of a working baseline, or an actionable deployment blocker

---

## 1. Verificați cerințele preliminare

[Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) gestionează implementarea aplicațiilor folosind configurația, infrastructura și codul șablonului. Verificați versiunea instalată:

```bash
azd version
```

Dacă este necesar, folosiți [instrucțiunile actuale de instalare/actualizare](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd). Exemplul verificat declară AZD `>=1.14.0`, dar se recomandă o versiune acceptată actuală. Extensiile opționale de inteligență artificială au cerințe de versiune separate; fluxul normal `azd up` al acestui exemplu nu necesită extensia agents.

Înainte de a furniza resurse, citiți [configurarea contului Azure](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/azure_account_setup.md) și [ghidul de implementare](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deployment.md) al exemplului. Confirmați abonamentul, permisiunile, disponibilitatea modelului, cota regională și costurile estimate. Un cont Azure gratuit nu garantează accesul sau utilizarea gratuită a fiecărui serviciu necesar.

## 2. Deschideți exemplul selectat

Folosiți depozitul [Get Started with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents) inițializat în Modulul 1. Dacă nu l-ați inițializat, alegeți una dintre aceste alternative:

- Deschideți un [Codespace pentru exemplu](https://github.com/codespaces/new/Azure-Samples/get-started-with-ai-agents).
- Clonați exemplul și urmați instrucțiunile de configurare locală/într-un container de dezvoltare.
- Într-un **director gol**, rulați:

```bash
azd init --template Azure-Samples/get-started-with-ai-agents .
```

Nu inițializați un al doilea șablon peste un proiect existent. Rulați comenzile următoare din rădăcina exemplului, care conține `azure.yaml`, nu din rădăcina depozitului cursului.

Exemplul găzduiește o aplicație de chat susținută de un agent în Container Apps și furnizează resurse Foundry auxiliare. Consultați arhitectura actuală și serviciile opționale, în loc să considerați o captură de ecran veche drept inventarul exact al resurselor.

![Arhitectură ilustrativă](../../../../../translated_images/ro/architecture.8cec470ec15c65c7.webp)

## 3. Implementați în mod intenționat

```bash
azd auth login
azd up
```

Examinați solicitările:

1. Alegeți un nume unic pentru mediul AZD.
2. Selectați abonamentul dorit, nu pur și simplu primul abonament oferit.
3. Selectați o regiune acceptată de modelul/versiunea/SKU-ul necesar și de cota dvs.
4. Citiți rezultatul furnizării, al implementării și al hook-urilor de după implementare.

Valorile implicite verificate includ `gpt-5-mini`, versiunea `2025-08-07` și `GlobalStandard`. Verificați șablonul inițializat și [combinațiile acceptate de model/regiune](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support). Nu există nicio regiune despre care să se garanteze în mod universal că va funcționa.

Durata implementării variază. Dacă furnizarea eșuează, păstrați eroarea și remediați-i cauza înainte de a încerca din nou. Nu ștergeți implementarea și nu eliminați definitiv resursele ca pas generic de depanare.

## 4. Validați aplicația

```bash
azd show
```

Deschideți punctul final pentru `api_and_frontend` sau găsiți Container App în grupul de resurse al implementării în [portalul Azure](https://portal.azure.com/). Dacă este necesară autentificarea, urmați instrucțiunile exemplului privind accesul/autentificarea; nu dezactivați autentificarea pentru a trece un test simplu.

![Ecran ilustrativ al aplicației](../../../../../translated_images/ro/03-test-application.471910da12c3038e.webp)

Încercați câteva [întrebări de exemplu](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/sample_questions.md):

- O întrebare generală, factuală.
- O întrebare al cărei răspuns ar trebui să se găsească în documentele încărcate pentru exemplu.
- O întrebare la care nu se poate răspunde pe baza acelor documente.

Verificați dacă interfața de utilizator se încarcă, API-ul răspunde, regăsirea folosește datele așteptate, citările corespund conținutului sursei și întrebările fără răspuns sunt gestionate corespunzător. Un mesaj `azd up` de succes nu este suficient pentru a confirma aceste rezultate.

## 5. Inspectați agentul implementat

Deschideți proiectul în [portalul Foundry](https://ai.azure.com/). În fluxul portalului verificat, selectați **Build**, apoi **Agents** și găsiți agentul creat de exemplu. Etichetele de navigare se pot schimba.

Înregistrați:

- Numele și versiunea agentului.
- Implementarea modelului configurată pentru acesta.
- Instrucțiunile efective și instrumentele activate.
- Fișierele sau indexul de căutare conectate și dacă configurarea s-a finalizat cu succes.

Exemplul verificat folosește un identificator de agent în formatul `agent_name:agent_version` pentru testele de evaluare. Nu copiați un identificator clasic de agent/flux de conversație dintr-o captură de ecran veche într-un flux de lucru API mai nou.

Comparați documentele încărcate cu `src/files/` în versiunea inițializată. Capturile de ecran anterioare arătau 32 de fișiere; numărul respectiv nu este o valoare implicită actuală garantată. Verificați orice răspuns despre clienții/produsele din exemplu în raport cu datele-sursă sintetice reale și nu încărcați date reale despre clienți pentru acest exercițiu.

## 6. Comparați cu mediul de testare

Deschideți mediul de testare al agentului selectat în Foundry și puneți aceeași întrebare despre regăsire. Comparați versiunea configurată a agentului, instrumentele, citările și calitatea răspunsului cu cele ale aplicației implementate.

Răspunsurile sunt probabilistice; potrivirea cuvânt cu cuvânt nu este criteriul. Dacă rezultatele diferă semnificativ, verificați dacă aplicația și mediul de testare vizează același proiect, agent/versiune și sursă de cunoștințe.

## 7. Verificați cerințele preliminare pentru observabilitate

[Ghidul de observabilitate](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md) al exemplului este sursa de referință pentru configurarea urmăririi, evaluării și testării red-team.

În valorile implicite ale infrastructurii verificate, Application Insights este activat, dar **urmărirea clientului este dezactivată** (`ENABLE_AZURE_MONITOR_TRACING=false`). Crearea unei resurse de monitorizare nu dovedește că aplicația exportă urme. Modulul 5 explică activarea urmăririi și generarea unei solicitări de test.

Folosiți jurnalele aplicației din Container App pentru a investiga erorile de pornire/API. În Foundry, inspectați vizualizările disponibile pentru urmărirea și monitorizarea agentului. Înregistrările de evaluare necesită configurația relevantă, evaluatoare/regiuni acceptate și solicitări efective; nu se garantează că vor apărea automat la fiecare rulare.

Lăsați captura conținutului solicitărilor/răspunsurilor dezactivată, cu excepția cazului în care au fost analizate cerințele privind confidențialitatea, păstrarea, accesul și redactarea.

## 8. Înțelegeți valorile de mediu

AZD stochează mediul selectat în `.azure/<environment-name>/`. Intrările persistente și rezultatele implementării pot fi citite cu:

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

`azd env get-values` enumeră toate valorile, care pot include configurații sensibile. Nu lipiți rezultatul în probleme sau jurnale publice.

AZD folosește mediul selectat atunci când rulează comenzile/hook-urile sale, în timp ce variabilele de mediu ale procesului pot influența, de asemenea, comenzile și șabloanele. Aceasta **nu** exportă valorile în shell-ul părinte sau în fiecare proces Python pornit independent. Urmați [instrucțiunile de dezvoltare locală](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/local_development.md) ale exemplului.

Valorile implicite ale șablonului pot fi aplicate în `infra/main.parameters.json` fără să apară ca valori locale explicite. Setarea unei variabile arbitrare nu modifică infrastructura decât dacă șablonul o utilizează.

De exemplu, pentru a selecta explicit valorile implicite verificate pentru model:

```bash
azd env set AZURE_AI_AGENT_MODEL_NAME gpt-5-mini
azd env set AZURE_AI_AGENT_MODEL_VERSION 2025-08-07
azd env set AZURE_AI_AGENT_DEPLOYMENT_SKU GlobalStandard
azd provision --preview
azd up
```

Verificați mai întâi compatibilitatea, capacitatea, disponibilitatea și modificările planificate. Actualizările infrastructurii necesită furnizare; numai `azd deploy` nu este suficient. Schimbările la modele acceptate nu necesită, de regulă, eliminarea întregii aplicații.

`azd env refresh` preia rezultatele implementării pentru un mediu accesibil; nu reconstruiește toate intrările personalizate, nu sincronizează secretele și nu înlocuiește gestionarea configurației.

## 9. Înregistrați configurația de referință

- [ ] Mediul, abonamentul, regiunea și modelul corecte au fost verificate.
- [ ] Furnizarea, implementarea și hook-urile necesare de configurare s-au finalizat fără erori nerezolvate.
- [ ] Accesul la aplicație, chatul, regăsirea și citările au fost verificate.
- [ ] Agentul/versiunea și sursa de cunoștințe au fost identificate.
- [ ] Cerințele preliminare pentru observabilitate și eventualele blocaje rămase au fost documentate.

Continuați cu [Deconstruiți un șablon](3-Deconstruct-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->