# Osnove večagentnih sistemov – uvedite svoj prvi usklajeni sistem UI

**Krmarjenje po poglavjih:**
- **📚 Domača stran tečaja**: [AZD za začetnike](../../README.md)
- **📖 Trenutno poglavje**: Poglavje 5 – Rešitve UI z več agenti
- **⬅️ Prejšnje**: [Poglavje 4: Infrastruktura](../chapter-04-infrastructure/README.md)
- **➡️ Naslednje**: [Vzorci usklajevanja](../chapter-06-pre-deployment/coordination-patterns.md)

> Navodila za ukaze so bila preverjena glede na izdano `azd 1.37.2` referenčno različico. Uvedbe v oblaku niso bile izvedene.

## Uvod

V prejšnjih poglavjih ste uvedli eno aplikacijo, v 2. poglavju pa enega agenta UI. V tej lekciji naredimo naslednji korak: uvedemo **sistem z več agenti**, v katerem več specializiranih agentov sodeluje pri reševanju težave, ki je noben posamezen agent ne bi mogel dobro rešiti sam.

Dobra novica za začetnike: **ne potrebujete novih ukazov.** Rešitev z več agenti je še vedno projekt azd. Še vedno boste `azd init`, `azd up`, preizkusili in `azd down`—natanko po poteku dela, ki ga že poznate. Spremeni se *zgradba* aplikacije v notranjosti.

## Učni cilji

Ob koncu te lekcije boste:
- razumeli, kaj pomeni »več agentov« in kdaj je dodatna zapletenost upravičena
- prepoznali običajne vloge v sistemu z več agenti (usklajevalnik + specialisti)
- uvedli delujočo predlogo za več agentov z `azd up`
- razumeli vire Azure, ki podpirajo aplikacijo z več agenti
- znali varno preveriti, prilagoditi in odstraniti rešitev

## Učni izidi

Po koncu te lekcije boste znali:
- pojasniti razliko med enim agentom in sistemom z več agenti
- izbrati med enim agentom z orodji in pravo zasnovo z več agenti
- z azd uvesti in od začetka do konca preizkusiti predlogo za več agentov
- ugotoviti, kje se izvaja posamezen agent in kako komunicirajo
- počistiti vse vire, da se izognete nadaljnjim stroškom

---

## Kaj je sistem z več agenti?

En agent UI je en model z naborom navodil in (po želji) nekaj orodji. To dobro deluje pri osredotočenih opravilih. Ko pa opravilo postane obsežnejše — raziskovanje, pisanje, urejanje in preverjanje dejstev — zaradi združevanja vsega v en poziv agent deluje počasneje, manj zanesljivo in ga je težje odpravljati napake.

Sistem **z več agenti** razdeli delo med specialiste, od katerih vsak dobro opravlja eno nalogo, njihovo delo pa usklajuje usklajevalnik:

```mermaid
graph TD
    User([User request]) --> Orchestrator[Orchestrator Agent<br/>Plans and routes the work]
    Orchestrator --> Researcher[Researcher Agent<br/>Gathers facts]
    Orchestrator --> Writer[Writer Agent<br/>Drafts content]
    Orchestrator --> Editor[Editor Agent<br/>Reviews and refines]
    Researcher --> Orchestrator
    Writer --> Orchestrator
    Editor --> Orchestrator
    Orchestrator --> Result([Final answer])
```

### Dve vlogi, ki ju boste vedno srečali

| Vloga | Naloga | Primer |
|------|-----|---------|
| **Usklajevalnik** | Odloča *kaj se zgodi naslednje* in usmerja delo med agenti | »Najprej raziskovanje, nato pisanje in urejanje« |
| **Specialist** | Opravi eno osredotočeno nalogo in vrne rezultat | »Raziskovalec«, ki zbira samo dejstva |

### Ali res potrebujete več agentov?

Začnite preprosto. Po rešitvi z več agenti posezite **le** če velja kaj od naslednjega:

- ✅ Opravilo ima **različne faze** ki jim koristijo različna navodila (raziskovanje v primerjavi s pisanjem in pregledom)
- ✅ Želite, da specialisti delujejo **vzporedno** in tako prihranijo čas
- ✅ Različni koraki potrebujejo **različna orodja ali vire podatkov**
- ✅ Vsak korak mora biti **mogoče neodvisno preizkusiti in odpravljati napake**

Če je vaše opravilo eno samo vprašanje in odgovor ali preprost klic orodja, je **en agent z orodji** (2. poglavje) preprostejši, cenejši in lažji za upravljanje.

> **Nasvet za začetnike:** »Več agentov« ne pomeni »boljše«. Vsak agent poveča zakasnitev in stroške ter doda novo stvar, ki jo je treba spremljati. Dodajte agente samo, če je težavo očitno mogoče razdeliti na dele.

---

## Dva načina za izdelavo rešitev z več agenti v Azure

| Pristop | Kaj je to | Najprimernejše za |
|----------|-----------|----------|
| **En agent + orodja** | En agent Foundry, ki kliče funkcije/orodja | Preprosti poteki dela, začetek |
| **Več usklajenih agentov** | Več agentov z usklajevalnikom | Različne faze, vzporedno delo, specializacija |

Ta lekcija se osredotoča na drugi pristop z uporabo **že pripravljene predloge**, da si lahko ogledate delujoč sistem z več agenti, preden izdelate svojega.

---

## Praktična vaja: uvedba delujoče aplikacije z več agenti

Uvedli bomo **Contoso Creative Writer**, uradni vzorec Azure, ki usklajuje raziskovalne, produktne, pisne in uredniške agente za pripravo članka. Pred nadaljevanjem preverite [predpogoje in stroške vzorca](https://github.com/Azure-Samples/contoso-creative-writer#azure-account-requirements): potrebuje kvoto za modele, Azure AI Search, dostop do Bing Grounding, Python, Docker in kljuke, združljive z Bashom. Razpoložljivost modelov in regij je odvisna od vaše naročnine; izbira določene regije ne zagotavlja uspešne uvedbe.

### 1. korak: inicializacija predloge

```bash
# Create a working folder
mkdir creative-writer && cd creative-writer

# Initialize from the official multi-agent template
azd init --template Azure-Samples/contoso-creative-writer .
```

> Več predlog za več agentov lahko kadar koli poiščete v galeriji [Awesome AZD AI](https://azure.github.io/awesome-azd/?tags=ai). Druge možnosti, prijazne do začetnikov, vključujejo `get-started-with-ai-agents` in `azure-ai-travel-agents`.

### 2. korak: preverjanje pristnosti

```bash
# Required for azd workflows
azd auth login

# Also required by this sample's Azure CLI hooks
az login
```

### 3. korak: preverjanje okolja

```bash
# init normally creates/selects an environment; confirm it before proceeding
azd env list
# Only if you need an additional environment:
# azd env new dev
```

### 4. korak: predogled in nato uvedba

```bash
# See what will be created before spending anything (recommended)
azd provision --preview

# Provision infrastructure and deploy all agents in one step
azd up
```

`azd up` bo pozval k vnosu manjkajočih nastavitev naročnine in regije, nato pa pripravil vire in uvedel aplikacijo. Predogled ne rezervira kvote in ne zagotavlja uspeha; med predogledom priprave virov se lahko še vedno zaženejo kljuke predloge, zato jih najprej preglejte. Če želite podaljšati čas čakanja azd za vsako uvedbo **storitve** (ne pa priprave modela):

```bash
azd deploy --timeout 1800
```

Časovna omejitev prekine čakanje azd, ne prekliče pa uvedbe v Azure. Pred ponovnim poskusom preverite stanje vira.

> **Opozorilo glede stroškov in zmogljivosti:** Aplikacije z več agenti uvedejo modele UI, ki porabljajo kvoto in povzročajo stroške. Če ukaz `azd up` spodleti zaradi kvote za modele, glejte [Odpravljanje težav z UI](../chapter-07-troubleshooting/ai-troubleshooting.md) za rešitve glede regij in kvot ter 6. poglavje [Načrtovanje zmogljivosti](../chapter-06-pre-deployment/capacity-planning.md).

---

## Razumevanje uvedenih virov

Običajna aplikacija z več agenti, kot je ta, pripravi nabor virov Azure, ki neposredno ustrezajo odgovornostim na zgornjem diagramu:

| Vir | Zakaj je tu |
|----------|----------------|
| **Microsoft Foundry / Models** | Gosti jezikovne modele, ki jih uporablja vsak agent |
| **Azure AI Search** | Raziskovalnemu agentu omogoča iskanje po podatkih z utemeljitvijo |
| **Container Apps** (ali App Service) | Gosti usklajevalnik in kodo agentov |
| **Cosmos DB** (v nekaterih vzorcih) | Shranjuje skupno stanje/pomnilnik, ki se prenaša med agenti |
| **Application Insights** | Sledi zahtevam *med* agenti, da lahko odpravljate napake v poteku dela |

### Kako agenti komunicirajo med seboj

V večini vzorcev azd za več agentov **usklajevalnik deluje v kodi vaše aplikacije** (na primer z uporabo ogrodja, kot sta Semantic Kernel ali Microsoft Agent Framework). Usklajevalnik po vrsti pokliče vsakega specializiranega agenta, posreduje rezultate in sestavi končni odgovor. Agenti si kontekst delijo prek:

- **Funkcijskih/klicev orodij** — usklajevalnik pokliče specializiranega agenta in prejme rezultat
- **Skupnega pomnilnika** — zbirka podatkov (pogosto Cosmos DB) hrani stanje, ki ga lahko berejo vsi agenti
- **Sporočil/dogodkov** — za ohlapnejšo povezanost agenti komunicirajo prek čakalne vrste ali storitve Service Bus

> **Zakaj je to pomembno pri odpravljanju napak:** ker je vsak korak ločen, vam Application Insights pokaže, *kateri* agent je deloval počasi ali odpovedal. To je eden glavnih razlogov za razdelitev dela med agente.

---

## Preverjanje uvedbe

Pred nadaljevanjem preverite, ali sistem dejansko deluje:

```bash
# Show the deployed endpoints
azd show

# Open the app's monitoring dashboard
azd monitor

# Open Application Insights Logs (not a terminal log stream)
azd monitor --logs
```

Nato odprite URL aplikacije iz ukaza `azd show` in zahtevajte kratek članek. V pogledu za odpravljanje napak v vzorcu preglejte potek dela agentov. Iskanje transakcij v Application Insights lahko prikaže posamezne korake le, če jih vzorec instrumentira in poveže; azd samodejno ne doda razponov za agente.

**Merila uspešnosti:**
- ✅ `azd show` prikaže dostopno končno točko
- ✅ Zahteva ustvari rezultat, za katerega je jasno, da je nastal skozi več faz
- ✅ Pogled za odpravljanje napak prikaže več korakov agentov; če je sledenje omogočeno, po zajemu preverite ustrezno telemetrijo

---

## Prilagajanje: dodajanje ali spreminjanje agenta

Ker je vsak agent sestavljen samo iz navodil in orodij, ga je preprosto prilagoditi:

1. **Poiščite definicije agentov** v predlogi (pogosto v datoteki `prompts/`, `agents/`, ali v `*.prompty` naboru datotek).
2. **Prilagodite navodila agenta** — na primer uredniškemu agentu naročite, naj zagotavlja določen slog ali število besed.
3. **Znova uvedite samo kodo** (infrastruktura ostane nespremenjena):

   ```bash
   azd deploy
   ```

Če želite nadaljevati z lastnim projektom agenta *po meri* Foundry, v ločenem praznem imeniku uporabite paket GA z AZD 1.37.0 ali novejšim:

```bash
azd ext install microsoft.foundry
azd ai agent init
azd up
azd ai agent invoke      # test, with response timing
```

Oglejte si [vodnik za gostovane agente GA](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) za lokalno preizkušanje z Agent Inspectorjem, oddaljeno uvedbo kode in upravljanje čiščenja. Tudi [referenčni priročnik za AZD AI CLI](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) obravnava ločeno razširitev za vrednotenja, optimizacijo in brisanje agentov.

---

## Čiščenje

Aplikacije z več agenti izvajajo več storitev, ki povzročajo stroške. Ko končate, vse odstranite:

```bash
# Review the resources and confirm deletion interactively
azd down
```

Brisanje je nepovratno. Za začasno laboratorijsko okolje `azd down --force --purge` preskoči brisanje in podprte potrditve za čiščenje mehko izbrisanih virov; čiščenje je nepovratno, kjer je podprto, prepreči pa ga lahko zaščita pred čiščenjem. Mehko brisanje je težava pri ponovni uporabi imena, samo po sebi pa ne dokazuje, da še nastajajo stroški. Po čiščenju preverite ohranjene vire in obračunavanje./Preverite, ali so po čiščenju ostali viri in stroški.

Če ste gostovanega agenta inicializirali tudi v obstoječem projektu Foundry, `azd down` agent in drugi viri tega projekta ostanejo nedotaknjeni. Odstranite samo neželene vire, ki so v vaši lasti. Če gre za nov projekt Foundry, ustvarjen v njegovem okolju AZD, `azd down` izbriše skupino virov in vse, kar je v njej.

---

## Opomba o produkcijskih sistemih z več agenti

Rešitev [Retail Multi-Agent Solution](../../examples/retail-scenario.md) v tem repozitoriju je **načrt arhitekture**, in ne predloga za uvedbo z enim ukazom — opisuje, kako bi bil izdelan produkcijski maloprodajni sistem *lahko* in izrecno navaja, da bi celotna izdelava zahtevala veliko truda (ter izrecno navaja, da bi bila celotna izdelava obsežen projekt). Uporabite jo kot referenco za zasnovo *potem ko* ste tukaj uvedli delujoč vzorec. Za produkcijske vidike (odpornost, stroške, spremljanje, upravljanje)nadaljujte z [8. poglavje: Prakse za produkcijski UI](../chapter-08-production/production-ai-practices.md).

---

## Povzetek

- Sistem z več agenti razdeli delo med specialiste, ki jih usklajuje usklajevalnik.
- Uporabite ga samo, kadar ima opravilo različne faze, zahteva vzporedno izvajanje ali različna orodja za posamezne korake; sicer raje uporabite enega agenta.
- Potek dela azd ostane enak: `azd init` → `azd up` → preizkus → `azd down`.
- Prava predloga, kot je `contoso-creative-writer` vam omogoča, da si že danes ogledate in prilagodite delujočo aplikacijo z več agenti.
- Sledenje med agenti v Application Insights je ena največjih praktičnih prednosti zasnove z več agenti.

---

## 🔗 Krmarjenje

| Smer | Lekcija |
|-----------|--------|
| **Prejšnje** | [Poglavje 4: Infrastruktura](../chapter-04-infrastructure/README.md) |
| **Naslednje** | [Vzorci usklajevanja](../chapter-06-pre-deployment/coordination-patterns.md) |

## 📖 Povezani viri

- [Vodnik za agente UI](../chapter-02-ai-development/agents.md)
- [Vzorci usklajevanja](../chapter-06-pre-deployment/coordination-patterns.md)
- [Prakse za produkcijski UI](../chapter-08-production/production-ai-practices.md)
- [Odpravljanje težav z UI](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->