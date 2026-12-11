# 5. Personalizarea unui șablon

[!TIP]
> **LA FINALUL ACESTUI MODUL VEȚI PUTEA:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Stabilirea unei baze de referință

Folosiți depozitul inițializat [Get Started with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents) din modulele anterioare. Înregistrați revizia șablonului, versiunea AZD, mediul selectat, implementarea modelului și întrebările de testare funcționale înainte de a face orice modificare.

Exemplul implementează o aplicație de chat susținută de un agent. **Nu** devine un sistem de retail cu doi agenți doar prin setarea variabilelor de mediu sau salvarea unor fișiere suplimentare cu instrucțiuni. Agenții suplimentari, handler-ele de instrumente, rutarea, autorizarea și accesul la date necesită cod la nivelul aplicației.

Examinați în Foundry instrucțiunile și instrumentele agentului implementat în prezent. Testați o întrebare factuală, una care necesită regăsirea informațiilor și una la care datele eșantionului nu pot răspunde. Verificați citările în raport cu documentele-sursă reale, în loc să presupuneți că un răspuns fluent este corect.

## 5.2 Personalizarea regăsirii cunoștințelor

Șablonul acceptă regăsirea bazată pe fișiere și integrarea opțională cu Azure AI Search. Urmați [ghidul actual pentru AI Search](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) pentru indexare și configurarea instrumentelor.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

Activarea serviciului este doar o parte a procesului de regăsire. Înainte de a încărca propriile date:

1. Confirmați că aveți permisiunea de a utiliza documentele și eliminați informațiile sensibile.
2. Selectați un model de încorporări acceptat în regiunea dvs. și setați versiunea compatibilă, tipul de implementare și dimensiunile vectorilor.
3. Creați/populați indexul folosind procesul documentat al eșantionului.
4. Configurați instrumentul de regăsire al agentului pentru a utiliza acel index.
5. Testați regăsirea, citările, autorizarea și comportamentul în cazul în care nu există niciun document relevant.

Nu comutați de la `text-embedding-3-small` la un alt model de încorporări fără să verificați dimensiunile și să reconstruiți/reindexați vectorii după cum este necesar. Un nume precum `retail-products` nu reprezintă un catalog implementat sau o politică de control al accesului.

## 5.3 Urmărire și monitorizare

Urmați [ghidul de observabilitate al eșantionului](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Asigurați-vă că resursa Application Insights necesară și conexiunea există deja; dacă modificați setările infrastructurii, folosiți `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Trimiteți o solicitare de testare, apoi inspectați jurnalele aplicației Container App și vizualizarea urmăririi agentului în Foundry. Verificați latența, apelurile instrumentelor, erorile și corelarea dintre solicitare și urmă. Nu presupuneți că telemetria este conectată doar pentru că implementarea a reușit.

Lăsați `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` dezactivat, cu excepția cazului în care ați verificat în mod explicit consimțământul, redactarea, păstrarea și controalele de acces. Urmele pot conține argumente sensibile ale instrumentelor sau conținut de documente, chiar și atunci când jurnalele obișnuite ale aplicației par inofensive.

## 5.4 Evaluarea agentului

Punctul de intrare pentru evaluare al eșantionului este acum [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py), nu un director `evals/`. Din rădăcina eșantionului, folosiți un mediu Python care îndeplinește cerințele documentate:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Înainte de a rula, îndepliniți [cerințele preliminare pentru evaluare](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). Testele încarcă configurația din `.azure/<environment>/.env` selectat; confirmați că este selectat mediul dorit. Printre intrările importante se numără:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, folosind formatul necesar pentru eșantionul actual (versiunea examinată folosește `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, utilizat ca implementare a modelului evaluator

Examinați testele pentru a înțelege alegerea evaluatorului, pragurile, rolurile necesare și costurile modelului. O rulare finalizată nu înseamnă automat că a fost trecută poarta de calitate; examinați scorurile, cazurile eșuate/cu erori și rezultatele Foundry asociate.

### Extensia separată AZD pentru evaluări

Testul Python de mai sus este un **flux de lucru specific eșantionului**. Extensia opțională `azure.ai.evaluations` este un flux de lucru diferit, cu propria configurație `evals/azure.eval.yaml`. Se instalează separat și nu este inclusă în pachetul `microsoft.foundry` 1.0 disponibil în general:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

Pentru configurarea completă a extensiei, consultați [fluxurile de lucru pentru evaluare și migrare](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). Începând cu agents extension beta.22, nu folosiți comenzile `azd ai agent eval` eliminate. Instalarea extensiei pentru evaluări nu convertește testele Python ale eșantionului și nici nu creează automat o configurație de evaluare.

Pentru un **exercițiu separat cu un agent găzduit GA**, folosiți un folder gol în afara eșantionului acestui atelier și urmați [instrucțiunile de utilizare Foundry de la nivel local la cloud](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Acesta folosește AZD 1.37.0+, pachetul `microsoft.foundry`, Python 3.13+ și versiunea curentă de uv. Veți inspecta `azure.yaml`, veți testa local cu Agent Inspector, veți implementa codul sursă pentru o compilare Foundry la distanță și veți genera/examina un set de date și o rubrică înainte de a configura `azd ai eval init --name quality`. Nu înlocuiți testele acestui eșantion și nu presupuneți că instalarea pachetului îi schimbă modelul de găzduire.

## 5.5 Red teaming pentru AI și evaluare continuă

Eșantionul actual oferă [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). Îndepliniți cerințele preliminare și examinați ținta și costurile preconizate înainte de a rula:

```bash
pytest tests/test_red_teaming.py -s
```

Folosiți o implementare de test autorizată și date sintetice. Examinați atacurile și rezultatele generate; această scanare nu demonstrează că o aplicație este sigură sau conformă.

[Ghidul de observabilitate](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) descrie și evaluarea continuă configurată la pornirea containerului. Aceasta evaluează interacțiunile reale ale utilizatorilor, nu traficul de testare generat, iar compatibilitatea evaluatorului variază în funcție de regiune. Fără interacțiuni, nu există intrări de evaluare. Verificați versiunea instalată a eșantionului și configurația evaluatorului, în loc să presupuneți că toate implementările au aceleași valori implicite.

Autentificarea este separată de evaluare. Urmați instrucțiunile documentate ale eșantionului pentru configurarea identității/accesului. Nu există niciun „fallback de autentificare de bază” documentat pe care să vă puteți baza pentru protejarea unui punct final public.

## 5.6 Exercițiu de proiectare: personalizare pentru retail

> [!WARNING]
> **Exercițiu de proiectare, nu o implementare finalizată**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Scrieți un plan scurt care să abordeze:

| Domeniu | Decizie și dovezi de colectat |
|------|----------------------------------|
| Responsabilitățile agenților | Începeți cu un singur agent sau justificați agenți Shopper și Loyalty separați și logica de rutare |
| Date | Definiți un set de date sintetic pentru catalog/recompense și responsabilitatea pentru actualizări |
| Instrumente | Implementați mai întâi handlere doar pentru citire; specificați autorizarea și validarea pentru orice operații de scriere |
| Modele | Alegeți combinații disponibile de model/versiune/SKU și verificați cota; evitați configurarea modelelor neutilizate |
| Regăsire | Definiți indexarea, dimensiunile încorporărilor, citările și controalele de acces la nivel de document |
| Evaluare | Adăugați cazuri pentru răspunsuri așteptate, întrebări fără răspuns, utilizarea instrumentelor și siguranță, cu praguri explicite |
| Operațiuni | Definiți telemetria, bugetele de latență/erori, limitele de cost și responsabilitatea pentru curățare |

Salvarea `custom-agents/shopper-agent-instructions.md` nu face ca eșantionul să o încarce. Găsiți codul aplicației care creează/actualizează agentul, conectați acolo instrucțiunile examinate și verificați versiunea agentului rezultată înainte de testare. Instrucțiunile nu pot acorda acces la date sau instrumente pe care nu le-ați implementat.

Aplicați câte o modificare pe rând, reimplementați componentele afectate și rulați din nou întrebările de referință și evaluările. Păstrați o revizie funcțională pentru comparație. Pentru inspirație privind arhitectura, consultați [planul de arhitectură pentru retail](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md), care, de asemenea, nu este o aplicație de retail completă.

> [!NOTE]
> **LA FINALUL ACESTUI LABORATOR AR TREBUI SĂ AVEȚI**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Continuați la [Eliminarea infrastructurii](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->