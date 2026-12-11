# 5. Prilagodba predloška

[!TIP]
> **DO KRAJA OVOG MODULA MOĆI ĆETE:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Uspostavljanje početne vrijednosti

Upotrijebite inicijalizirani [Početak rada s agentima umjetne inteligencije](https://github.com/Azure-Samples/get-started-with-ai-agents) repozitorij iz prethodnih modula. Zabilježite reviziju predloška, verziju AZD-a, odabrano okruženje, implementaciju modela i radna ogledna pitanja prije bilo kakvih promjena.

Uzorak implementira aplikaciju za čavrljanje koju pokreće agent. Ona **ne** postaje sustav maloprodaje s dva agenta samo postavljanjem varijabli okruženja ili spremanjem dodatnih datoteka s uputama. Dodatni agenti, rukovatelji alatima, usmjeravanje, autorizacija i pristup podacima zahtijevaju kod aplikacije.

U odjeljku Foundry pregledajte upute i alate trenutačno implementiranog agenta. Isprobajte jedno činjenično pitanje, jedno pitanje za dohvat informacija i jedno pitanje na koje uzorak podataka ne može odgovoriti. Provjerite citate prema stvarnim izvornim dokumentima umjesto da pretpostavite kako je tečan odgovor točan.

## 5.2 Prilagodba dohvaćanja znanja

Predložak podržava dohvaćanje na temelju datoteka i neobaveznu integraciju s Azure AI Searchom. Slijedite [aktualni vodič za AI Search](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) za indeksiranje i konfiguraciju alata.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

Omogućavanje usluge samo je jedan dio dohvaćanja. Prije prijenosa vlastitih podataka:

1. Provjerite imate li dopuštenje za upotrebu dokumenata i uklonite osjetljive podatke.
2. Odaberite model ugrađivanja podržan u svojoj regiji i postavite kompatibilnu verziju, vrstu implementacije i dimenzije vektora.
3. Stvorite/popunite indeks prema dokumentiranom postupku u uzorku.
4. Konfigurirajte alat za dohvaćanje agenta tako da upotrebljava taj indeks.
5. Testirajte dohvaćanje, citate, autorizaciju i ponašanje kada ne postoji nijedan relevantan dokument.

Nemojte prijeći s `text-embedding-3-small` na drugi model ugrađivanja bez provjere dimenzija i ponovne izrade/ponovnog indeksiranja vektora prema potrebi. Naziv kao što je `retail-products` nije implementirani katalog niti pravilo za kontrolu pristupa.

## 5.3 Praćenje i nadzor

Slijedite [vodič za opažljivost uzorka](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Provjerite postoje li već potreban resurs Application Insights i veza; ako mijenjate postavke infrastrukture, upotrijebite `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Pošaljite probni zahtjev, a zatim pregledajte zapisnike aplikacije Container Appa i prikaz praćenja agenta u odjeljku Foundry. Provjerite latenciju, pozive alata, pogreške i korelaciju između zahtjeva i praćenja. Nemojte pretpostaviti da je telemetrija povezana samo zato što je implementacija uspjela.

Ostavite `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` onemogućeno osim ako niste izričito pregledali privolu, redakciju, zadržavanje i kontrole pristupa. Praćenja mogu sadržavati osjetljive argumente alata ili sadržaj dokumenata čak i kada se uobičajeni zapisnici aplikacije čine bezazlenima.

## 5.4 Evaluacija agenta

Ulazna točka za evaluaciju u uzorku sada je [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py), a ne `evals/` direktorij. U korijenskom direktoriju uzorka upotrijebite Pythonovo okruženje koje zadovoljava dokumentirane zahtjeve:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Prije pokretanja dovršite [preduvjete za evaluaciju](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). Testovi učitavaju konfiguraciju iz odabranog `.azure/<environment>/.env`; potvrdite da je odabrano željeno okruženje. Važni ulazni podaci obuhvaćaju:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, u obliku koji zahtijeva trenutačni uzorak (u pregledanoj se verziji upotrebljava `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, koji služi kao implementacija modela za procjenjivanje

Pregledajte testove da biste razumjeli odabir evaluatora, pragove, potrebne uloge i troškove modela. Dovršeno pokretanje ne znači automatski da su zadovoljeni kriteriji kvalitete; pregledajte ocjene, neuspjele/slučajeve s pogreškama i povezane rezultate u odjeljku Foundry.

### Zasebno proširenje AZD evaluations

Gornji Pythonov test predstavlja **tijek rada specifičan za uzorak**. Neobavezno `azure.ai.evaluations` proširenje predstavlja drukčiji tijek rada s vlastitom `evals/azure.eval.yaml` konfiguracijom. Instalira se zasebno i nije uključeno u općenito dostupni paket `microsoft.foundry` 1.0:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

Potpune upute za postavljanje proširenja potražite u odjeljku [Tijekovi rada za evaluaciju i migracija](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). Od beta.22 proširenja agents nemojte upotrebljavati uklonjene `azd ai agent eval` naredbe. Instaliranjem proširenja za evaluacije ne pretvaraju se Pythonovi testovi uzorka niti se automatski stvara konfiguracija evaluacije.

Za zasebnu vježbu s **GA agentom u hostiranom okruženju**, upotrijebite praznu mapu izvan uzorka u ovoj radionici i slijedite [upute za Foundry od lokalnog okruženja do oblaka](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Za to su potrebni AZD 1.37.0 ili noviji, paket `microsoft.foundry` , Python 3.13 ili noviji i aktualna verzija uv. Pregledat ćete `azure.yaml`, lokalno testirat ćete s Agent Inspectorom, implementirat ćete izvorni kod za udaljenu izradu u Foundryju i generirati/pregledati skup podataka i rubriku prije konfiguriranja `azd ai eval init --name quality`. Nemojte zamijeniti testove ovog uzorka niti pretpostaviti da instalacija paketa mijenja njegov model hostiranja.

## 5.5 AI red teaming i kontinuirana evaluacija

Trenutačni uzorak nudi [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). Ispunite preduvjete i prije pokretanja pregledajte cilj i troškove:

```bash
pytest tests/test_red_teaming.py -s
```

Upotrijebite ovlaštenu probnu implementaciju i sintetičke podatke. Pregledajte generirane napade i rezultate; ovo skeniranje ne dokazuje da je aplikacija sigurna ili usklađena s propisima.

U [vodiču za opažljivost](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) opisan je i postupak kontinuirane evaluacije konfigurirane pri pokretanju aplikacije Container App. Njome se evaluiraju stvarne interakcije korisnika, a ne generirani probni promet, a podrška za evaluatore razlikuje se ovisno o regiji. Bez interakcija nema unosa evaluacije. Provjerite instaliranu verziju uzorka i konfiguraciju evaluatora umjesto da pretpostavite kako sve implementacije imaju iste zadane postavke.

Autentifikacija je odvojena od evaluacije. Slijedite dokumentirane upute uzorka za postavljanje identiteta i/pristupa. Ne postoji dokumentirana „zamjenska osnovna autentifikacija” na koju biste se mogli osloniti za zaštitu javne krajnje točke.

## 5.6 Vježba dizajna: prilagodba za maloprodaju

> [!WARNING]
> **Vježba dizajna, a ne dovršena implementacija**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Napišite kratak plan koji obuhvaća:

| Područje | Odluka i dokazi koje treba prikupiti |
|------|----------------------------------|
| Odgovornosti agenta | Započnite s jednim agentom ili obrazložite odvojene agente Shopper i Loyalty te logiku usmjeravanja |
| Podaci | Definirajte sintetički katalog/skup podataka o nagradama i odgovornost za njegova ažuriranja |
| Alati | Najprije implementirajte rukovatelje samo za čitanje; za sve upise navedite autorizaciju i provjeru valjanosti |
| Modeli | Odaberite dostupan model/verziju/kombinacije SKU-ova i provjerite kvotu; izbjegavajte dodjelu resursa neiskorištenim modelima |
| Dohvaćanje | Definirajte indeksiranje, dimenzije ugrađivanja, citate i kontrole pristupa na razini dokumenta |
| Evaluacija | Dodajte slučajeve s očekivanim odgovorima, pitanjima na koja se ne može odgovoriti, upotrebom alata i sigurnosnim zahtjevima, uz izričito navedene pragove |
| Operacije | Definirajte telemetriju, latenciju/proračune za pogreške, ograničenja troškova i odgovornost za čišćenje |

Spremanje `custom-agents/shopper-agent-instructions.md` ne uzrokuje učitavanje toga u uzorku. Pronađite kod aplikacije koji stvara/i ažurira agenta, povežite ondje pregledane upute i prije testiranja provjerite rezultirajuću verziju agenta. Upute ne mogu dodijeliti pristup podacima ili alatima koje niste implementirali.

Primijenite jednu po jednu promjenu, ponovno implementirajte zahvaćene komponente i ponovite početna pitanja i evaluacije. Sačuvajte radnu reviziju za usporedbu. Za ideje o arhitekturi pogledajte [nacrt rješenja za maloprodaju](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md), koji također nije cjelovita maloprodajna aplikacija.

> [!NOTE]
> **DO KRAJA OVOG LABORATORIJA TREBALI BISTE IMATI**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Nastavite na [Uklanjanje infrastrukture](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->