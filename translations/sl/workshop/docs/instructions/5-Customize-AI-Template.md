# 5. Prilagoditev predloge

[!TIP]
> **OB KONCU TEGA MODULA BOSTE ZNALI:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Določitev izhodiščnega stanja

Uporabite inicializirani [Začetek z agenti AI](https://github.com/Azure-Samples/get-started-with-ai-agents) repozitorij iz prejšnjih modulov. Pred kakršnimi koli spremembami zabeležite revizijo predloge, različico AZD, izbrano okolje, uvedbo modela in delujoča vzorčna vprašanja.

Vzorec implementira aplikacijo za klepet, ki jo podpira agent. Ne **postane** sistem za maloprodajo z dvema agentoma zgolj z nastavitvijo spremenljivk okolja ali shranjevanjem dodatnih datotek z navodili. Dodatni agenti, obravnavalniki orodij, usmerjanje, avtorizacija in dostop do podatkov zahtevajo kodo aplikacije.

V storitvi Foundry preglejte navodila in orodja trenutno uvedenega agenta. Preizkusite eno stvarno vprašanje, eno vprašanje za iskanje informacij in eno vprašanje, na katero vzorčni podatki ne morejo odgovoriti. Citirane navedbe preverite glede na dejanske izvorne dokumente; ne predpostavljajte, da je tekoč odgovor pravilen.

## 5.2 Prilagoditev iskanja po zbirki znanja

Predloga podpira iskanje po datotekah in neobvezno integracijo storitve Azure AI Search. Za indeksiranje in konfiguracijo orodij upoštevajte [aktualni vodnik za AI Search](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) .

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

Omogočanje storitve je le del iskanja. Preden naložite svoje podatke:

1. Potrdite, da imate dovoljenje za uporabo dokumentov, in odstranite občutljive podatke.
2. Izberite vdelavni model, ki je podprt v vaši regiji, ter nastavite združljivo različico, vrsto uvedbe in vektorske dimenzije.
3. Ustvarite/in napolnite indeks po postopku, opisanem za vzorec.
4. Konfigurirajte orodje za iskanje agenta tako, da uporablja ta indeks.
5. Preizkusite iskanje, citate, avtorizacijo in vedenje, kadar ni ustreznega dokumenta.

Ne preklopite z `text-embedding-3-small` na drug vdelavni model, ne da bi preverili dimenzije in znova zgradili/po potrebi znova indeksirali vektorje. Ime, kot je `retail-products` , ni implementiran katalog ali pravilnik za nadzor dostopa.

## 5.3 Sledenje in spremljanje

Upoštevajte [vodnik vzorca za opazljivost](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Prepričajte se, da zahtevani vir Application Insights in povezava že obstajata; če spreminjate nastavitve infrastrukture, uporabite `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Pošljite preskusno zahtevo, nato pa preglejte dnevnike aplikacije Container App in pogled sledenja agenta v storitvi Foundry. Preverite zakasnitev, klice orodij, napake ter povezavo med zahtevo in sledjo. Ne predpostavljajte, da je telemetrija povezana samo zato, ker je bila uvedba uspešna.

Pustite `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` onemogočeno, razen če ste izrecno pregledali soglasje, odstranjevanje občutljivih podatkov, hranjenje in nadzor dostopa. Sledi lahko vsebujejo občutljive argumente orodij ali vsebino dokumentov, tudi kadar so običajni dnevniki aplikacije videti neškodljivi.

## 5.4 Vrednotenje agenta

Vstopna točka za vrednotenje vzorca je zdaj [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py), ne pa `evals/` imenik. V korenski mapi vzorca uporabite okolje Python, ki izpolnjuje dokumentirane zahteve:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Pred zagonom izpolnite [predpogoje za vrednotenje](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). Preskusi naložijo konfiguracijo iz izbranega `.azure/<environment>/.env`; preverite, ali je izbrano pravo okolje. Med pomembnimi vnosi so:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, v obliki, ki jo zahteva aktualni vzorec (v pregledani različici je uporabljeno `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, ki se uporablja kot uvedba modela za presojo

Preglejte preskuse, da boste razumeli izbiro ocenjevalnika, pragove, zahtevane vloge in stroške modela. Zaključen zagon še ne pomeni, da je merilo kakovosti uspešno prestano; preglejte ocene, neuspešne/in napačno izvedene primere ter povezane rezultate v Foundry.

### Ločena razširitev AZD za vrednotenje

Zgornji preskus Python je **potek dela, specifičen za vzorec**. Neobvezna `azure.ai.evaluations` razširitev je drugačen potek dela z lastno `evals/azure.eval.yaml` konfiguracijo. Namesti se ločeno in ni vključena v splošno dostopen sveženj `microsoft.foundry` 1.0:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

Celotno nastavitev razširitve najdete v razdelku [poteki dela za vrednotenje in selitev](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). Od različice beta.22 razširitve agents ne uporabljajte odstranjenih `azd ai agent eval` ukazov. Namestitev razširitve evaluations ne pretvori preskusov Python v vzorcu in samodejno ne ustvari konfiguracije za vrednotenje.

Za ločeno vajo z **gostovanim agentom GA**, uporabite prazno mapo zunaj vzorca te delavnice in upoštevajte [vodnik Foundry za prehod iz lokalnega okolja v oblak](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Zahteva AZD 1.37.0+, sveženj `microsoft.foundry` , Python 3.13+ in aktualni uv. Pregledali boste `azure.yaml`, lokalno preskusili z orodjem Agent Inspector, uvedli izvorno kodo za oddaljeno gradnjo v Foundry ter ustvarili/in pregledali nabor podatkov ter rubriko, preden konfigurirate `azd ai eval init --name quality`. Ne zamenjajte preskusov tega vzorca in ne predpostavljajte, da namestitev svežnja spremeni model gostovanja.

## 5.5 Rdeče ekipno testiranje UI in neprekinjeno vrednotenje

Aktualni vzorec ponuja [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). Pred zagonom izpolnite predpogoje ter preglejte predvideni cilj in stroške:

```bash
pytest tests/test_red_teaming.py -s
```

Uporabite pooblaščeno preskusno uvedbo in sintetične podatke. Preglejte ustvarjene napade in rezultate; to pregledovanje ne dokazuje, da je aplikacija varna ali skladna s predpisi.

V [vodniku za opazljivost](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) je opisana tudi neprekinjena evalvacija, konfigurirana ob zagonu vsebnika. Ocenjuje dejanske interakcije uporabnikov, ne pa ustvarjenega preskusnega prometa, podpora za ocenjevalnike pa se razlikuje glede na regijo. Brez interakcij ni vnosov vrednotenja. Preverite nameščeno različico vzorca in konfiguracijo ocenjevalnika, namesto da predpostavljate, da imajo vse uvedbe enake privzete nastavitve.

identitete/dostopa. Ni dokumentirane »nadomestne možnosti z osnovnim preverjanjem pristnosti«, na katero bi se lahko zanesli pri zaščiti javne končne točke.

## 5.6 Načrtovalska vaja: prilagoditev za maloprodajo

> [!WARNING]
> **Načrtovalska vaja, ne dokončana uvedba**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Napišite kratek načrt, ki obravnava:

| Področje | Odločitev in dokazi, ki jih je treba zbrati |
|------|----------------------------------|
| Odgovornosti agenta | Začnite z enim agentom ali utemeljite ločena agenta Shopper in Loyalty ter logiko usmerjanja |
| Podatki | Določite sintetični katalog/nabor podatkov o nagradah in odgovornost za posodobitve |
| Orodja | Najprej implementirajte samo bralne obravnavalnike; določite avtorizacijo in preverjanje za vse operacije zapisovanja |
| Modeli | Izberite razpoložljiv model/različico/kombinacije SKU-jev in preverite kvoto; izogibajte se zagotavljanju virov za neuporabljene modele |
| Iskanje | Določite indeksiranje, dimenzije vdelav, citate in nadzor dostopa na ravni dokumentov |
| Vrednotenje | Dodajte primere pričakovanih odgovorov, vprašanj brez podlage, uporabe orodij in varnosti z izrecnimi pragovi |
| Operacije | Določite telemetrijo, zakasnitev/proračune za napake, omejitve stroškov in odgovornost za čiščenje |

Shranjevanje `custom-agents/shopper-agent-instructions.md` ne povzroči, da bi ga vzorec naložil. Poiščite kodo aplikacije, ki ustvari/posodobi agenta, vanjo vključite pregledana navodila in pred preskušanjem preverite nastalo različico agenta. Navodila ne morejo omogočiti dostopa do podatkov ali orodij, ki jih niste implementirali.

Uvedite po eno spremembo naenkrat, znova uvedite prizadete komponente ter ponovite izhodiščna vprašanja in vrednotenja. Ohranite delujočo revizijo za primerjavo. Za navdih pri arhitekturi si oglejte [načrt za maloprodajo](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md), ki prav tako ni popolna maloprodajna aplikacija.

> [!NOTE]
> **OB KONCU TE VAJE BI MORALI IMETI**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Nadaljujte z [odstranitvijo infrastrukture](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->