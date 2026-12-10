# 2. Provjera predloška

> Smjernice za izvor provjerene su prema AZD-u 1.37.2 i aktualnom primjeru 4. studenoga 2026. Snimke zaslona služe samo kao ilustracija; navigacija na portalu, zadane vrijednosti predloška i dostupnost usluga mogu se promijeniti. Ovom provjerom nije provedena aktivna implementacija na Azureu.

> [!TIP]
> **Do kraja ovog modula moći ćete:**

    - [ ] Identify the sample's prerequisites and intended resources
    - [ ] Deploy the selected template into an intentional environment
    - [ ] Verify the application and agent behavior separately from deployment success
    - [ ] **Lab 2:** Record evidence of a working baseline, or an actionable deployment blocker

---

## 1. Provjerite preduvjete

Alat [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) upravlja implementacijom aplikacije koristeći konfiguraciju, infrastrukturu i kod predloška. Provjerite instaliranu verziju:

```bash
azd version
```

Upotrijebite [upute za instalaciju/ažuriranje](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd) ako je potrebno. Pregledani primjer navodi AZD `>=1.14.0`, no preporučuje se aktualno podržano izdanje. Neobavezna AI proširenja imaju zasebne zahtjeve za verziju; uobičajeni `azd up` tijek rada ovog primjera ne zahtijeva proširenje agents.

Prije dodjele resursa pročitajte [postavljanje Azure računa](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/azure_account_setup.md) i [vodič za implementaciju](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deployment.md). Potvrdite svoju pretplatu, dozvole, dostupnost modela, regionalnu kvotu i očekivane troškove. Azure besplatni račun ne jamči pristup svim potrebnim uslugama ni njihovu besplatnu upotrebu.

## 2. Otvorite odabrani primjer

Upotrijebite repozitorij [Get Started with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents) inicijaliziran u 1. modulu. Ako ga niste inicijalizirali, odaberite jednu od ovih alternativa:

- Otvorite [Codespace za primjer](https://github.com/codespaces/new/Azure-Samples/get-started-with-ai-agents).
- Klonirajte primjer i slijedite lokalne upute za postavljanje/dev-containera.
- U **praznom direktoriju**, pokrenite:

```bash
azd init --template Azure-Samples/get-started-with-ai-agents .
```

Nemojte inicijalizirati drugi predložak preko postojećeg projekta. Sljedeće naredbe pokrećite iz korijenskog direktorija primjera koji sadrži `azure.yaml`, a ne iz korijenskog direktorija repozitorija tečaja.

Primjer ugošćuje aplikaciju za čavrljanje s agentom u Container Apps i dodjeljuje resurse Foundryja koji je podržavaju. Pregledajte aktualnu arhitekturu i neobavezne usluge, nemojte smatrati staru snimku zaslona točnim popisom resursa.

![Ilustracija arhitekture](../../../../../translated_images/hr/architecture.8cec470ec15c65c7.webp)

## 3. Pažljivo provedite implementaciju

```bash
azd auth login
azd up
```

Pregledajte upite:

1. Odaberite jedinstveni naziv okruženja AZD.
2. Odaberite željenu pretplatu, a ne samo onu koja se prva ponudi.
3. Odaberite regiju koja podržava potrebni model/i njegovu verziju/SKU te vašu kvotu.
4. Pročitajte izlazne podatke dodjele resursa, implementacije i kuka nakon implementacije.

Pregledane zadane vrijednosti obuhvaćaju `gpt-5-mini`, verziju `2025-08-07`i `GlobalStandard`. Provjerite inicijalizirani predložak i kombinacije [podržanih modela/i regija](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support). Ne postoji regija za koju je zajamčeno da će raditi u svim slučajevima.

Trajanje implementacije može se razlikovati. Ako dodjela resursa ne uspije, sačuvajte poruku o pogrešci i otklonite njezin uzrok prije ponovnog pokušaja. Nemojte brisati implementaciju ni trajno uklanjati resurse kao opći korak za otklanjanje poteškoća.

## 4. Provjerite aplikaciju

```bash
azd show
```

Otvorite krajnju točku za `api_and_frontend`, ili pronađite Container App u grupi resursa implementacije na [portalu Azure](https://portal.azure.com/). Slijedite upute primjera za pristup i/provjeru autentičnosti ako je potrebna prijava; nemojte onemogućiti provjeru autentičnosti samo da biste uspješno proveli osnovni test.

![Ilustracija zaslona aplikacije](../../../../../translated_images/hr/03-test-application.471910da12c3038e.webp)

Isprobajte nekoliko [primjera pitanja](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/sample_questions.md):

- Opće činjenično pitanje.
- Pitanje čiji bi odgovor trebao biti u prenesenim dokumentima primjera.
- Pitanje na koje nije moguće odgovoriti na temelju tih dokumenata.

Provjerite učitava li se korisničko sučelje, odgovara li API, dohvaćaju li se očekivani podaci, odgovaraju li citati sadržaju izvora i postupa li se primjereno s pitanjima na koja nije moguće odgovoriti. Uspješna `azd up` poruka sama po sebi ne potvrđuje navedene rezultate.

## 5. Pregledajte implementiranog agenta

Otvorite projekt na [portalu Foundry](https://ai.azure.com/). U pregledanom tijeku rada portala odaberite **Build**, pa **Agents**, i pronađite agenta koji je izradio primjer. Oznake navigacije mogu se promijeniti.

Zabilježite:

- Naziv i verziju agenta.
- Implementaciju modela koja je za njega konfigurirana.
- Stvarne upute i omogućene alate.
- Koje su datoteke ili koji indeks pretraživanja povezani te je li postavljanje uspješno dovršeno.

Pregledani primjer upotrebljava identifikator agenta u obliku `agent_name:agent_version` za testove evaluacije. Nemojte kopirati identifikator/niti classic agenta iz stare snimke zaslona u noviji tijek rada API-ja.

Usporedite prenesene dokumente s `src/files/` u svojoj inicijaliziranoj verziji. Starije snimke zaslona prikazivale su 32 datoteke; taj broj nije zajamčena aktualna zadana vrijednost. Odgovore o kupcima primjera/i proizvodima usporedite sa stvarnim sintetičkim izvornim podacima i nemojte za ovu vježbu prenositi stvarne podatke o kupcima.

## 6. Usporedite s igralištem

Otvorite igralište odabranog agenta u Foundryju i postavite isto pitanje za dohvaćanje podataka. Usporedite konfiguriranu verziju agenta, alate, citate i kvalitetu odgovora s implementiranom aplikacijom.

Odgovori su probabilistički; podudaranje riječ po riječ nije mjerilo. Ako se rezultati znatno razlikuju, provjerite koriste li aplikacija i igralište isti projekt, istu/verziju agenta i isti izvor znanja.

## 7. Provjerite preduvjete za opažljivost

Vodič za [opažljivost primjera](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md) mjerodavan je izvor za postavljanje praćenja, evaluacije i testiranja crvenim timom.

U pregledanim zadanim postavkama infrastrukture omogućena je usluga Application Insights, ali **praćenje klijenta onemogućeno je** (`ENABLE_AZURE_MONITOR_TRACING=false`). Stvaranje resursa za nadzor ne dokazuje da aplikacija izvozi tragove. U 5. modulu obrađuje se omogućavanje praćenja i slanje probnog zahtjeva.

Za istraživanje problema pri pokretanju upotrijebite zapisnike aplikacije Container Appa/i pogrešaka API-ja. U Foundryju pregledajte dostupne prikaze praćenja i nadzora agenta. Unosi evaluacije zahtijevaju odgovarajuću konfiguraciju, podržanu regiju evaluatora/i stvarne zahtjeve; nije zajamčeno da će se automatski pojaviti pri svakom pokretanju.

Ostavite bilježenje sadržaja upita/i odgovora onemogućenim, osim ako nisu provjereni zahtjevi za privatnost, zadržavanje, pristup i uklanjanje osjetljivih podataka.

## 8. Razumijevanje vrijednosti okruženja

AZD pohranjuje odabrano okruženje u `.azure/<environment-name>/`. Trajne ulazne vrijednosti i izlazne vrijednosti implementacije možete dohvatiti naredbom:

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

`azd env get-values` prikazuje sve vrijednosti, među kojima mogu biti i osjetljive konfiguracijske vrijednosti. Nemojte lijepiti taj izlaz u javne prijave problema ili zapisnike.

AZD koristi odabrano okruženje prilikom pokretanja svojih naredbi/i kuka, dok varijable okruženja procesa također mogu utjecati na naredbe i predloške. Time se **ne** izvoze vrijednosti u nadređenu ljusku ni u svaki zasebno pokrenuti Pythonov proces. Slijedite [upute primjera za lokalni razvoj](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/local_development.md).

Zadane vrijednosti predloška mogu se primijeniti u `infra/main.parameters.json` a da se ne pojave kao izričite lokalne vrijednosti. Postavljanje proizvoljne varijable ne mijenja infrastrukturu osim ako je predložak ne koristi.

Na primjer, da biste izričito odabrali pregledane zadane vrijednosti modela:

```bash
azd env set AZURE_AI_AGENT_MODEL_NAME gpt-5-mini
azd env set AZURE_AI_AGENT_MODEL_VERSION 2025-08-07
azd env set AZURE_AI_AGENT_DEPLOYMENT_SKU GlobalStandard
azd provision --preview
azd up
```

Najprije provjerite kompatibilnost, kapacitet, dostupnost i planirane promjene. Za ažuriranje infrastrukture potrebna je dodjela resursa; `azd deploy` samo po sebi nije dovoljno. Promjene na podržanom modelu obično ne zahtijevaju uklanjanje cijele aplikacije.

`azd env refresh` dohvaća izlazne vrijednosti implementacije za dostupno okruženje; ne rekonstruira sve prilagođene ulazne vrijednosti, ne sinkronizira tajne i ne zamjenjuje upravljanje konfiguracijom.

## 9. Zabilježite početno stanje

- [ ] Potvrđeni su odgovarajuće okruženje, pretplata, regija i model.
- [ ] Dodjela resursa, implementacija i potrebni kukovi za postavljanje dovršeni su bez neriješenih pogrešaka.
- [ ] Provjereni su pristup aplikaciji, čavrljanje, dohvaćanje podataka i citati.
- [ ] Utvrđeni su verzija/agenta i izvor znanja.
- [ ] Dokumentirani su preduvjeti za opažljivost i sve preostale prepreke.

Nastavite na [Raščlanjivanje predloška](3-Deconstruct-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->