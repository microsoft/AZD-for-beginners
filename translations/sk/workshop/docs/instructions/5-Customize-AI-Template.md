# 5. Prispôsobenie šablóny

[!TIP]
> **NA KONCI TOHTO MODULU BUDETE VEDIEŤ:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Stanovenie základnej úrovne

Použite inicializované úložisko [Get Started with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents) z predchádzajúcich modulov. Pred vykonaním akýchkoľvek zmien zaznamenajte revíziu šablóny, verziu AZD, vybraté prostredie, nasadenie modelu a funkčné vzorové otázky.

Vzorová aplikácia implementuje chatovaciu aplikáciu podporovanú agentom. Nestane sa z nej systém maloobchodného predaja s dvoma agentmi len nastavením premenných prostredia alebo uložením ďalších súborov s pokynmi. Ďalší agenti, obslužné rutiny nástrojov, smerovanie, autorizácia a prístup k údajom vyžadujú aplikačný kód.

Vo Foundry skontrolujte pokyny a nástroje aktuálne nasadeného agenta. Otestujte jednu faktickú otázku, jednu otázku vyžadujúcu vyhľadávanie a jednu otázku, na ktorú vzorové údaje nedokážu odpovedať. Citácie overte podľa skutočných zdrojových dokumentov a nepredpokladajte, že plynulá odpoveď je správna.

## 5.2 Prispôsobenie vyhľadávania v znalostnej báze

Šablóna podporuje vyhľadávanie na základe súborov a voliteľnú integráciu so službou Azure AI Search. Pri indexovaní a konfigurácii nástrojov postupujte podľa [aktuálnej príručky k AI Search](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md).

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

Povolenie služby je len jednou súčasťou vyhľadávania. Pred nahraním vlastných údajov:

1. Potvrďte, že máte povolenie používať dokumenty, a odstráňte citlivé informácie.
2. Vyberte model vkladania podporovaný vo vašej oblasti a nastavte jeho kompatibilnú verziu, typ nasadenia a rozmery vektorov.
3. Vytvorte/naplňte index podľa zdokumentovaného postupu vzorovej aplikácie.
4. Nakonfigurujte nástroj na vyhľadávanie agenta tak, aby používal daný index.
5. Otestujte vyhľadávanie, citácie, autorizáciu a správanie v prípade, že neexistuje žiadny relevantný dokument.

Neprechádzajte z `text-embedding-3-small` na iný model vkladania bez kontroly rozmerov a podľa potreby opätovného vytvorenia/opätovného indexovania vektorov. Názov ako `retail-products` nepredstavuje implementovaný katalóg ani zásady riadenia prístupu.

## 5.3 Trasovanie a monitorovanie

Postupujte podľa [príručky vzorovej aplikácie k pozorovateľnosti](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Overte, či už existuje požadovaný prostriedok Application Insights a pripojenie; ak meníte nastavenia infraštruktúry, použite `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Odošlite testovaciu požiadavku a potom skontrolujte aplikačné protokoly aplikácie Container App a zobrazenie trasovania agenta vo Foundry. Skontrolujte latenciu, volania nástrojov, chyby a koreláciu medzi požiadavkou a trasovaním. Nepredpokladajte, že telemetria je prepojená len preto, že nasadenie prebehlo úspešne.

Ponechajte `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` vypnuté, pokiaľ ste výslovne neskontrolovali súhlas, redakciu údajov, uchovávanie a riadenie prístupu. Trasovania môžu obsahovať citlivé argumenty nástrojov alebo obsah dokumentov, aj keď bežné aplikačné protokoly vyzerajú neškodne.

## 5.4 Vyhodnocovanie agenta

Vstupným bodom na vyhodnocovanie vzorovej aplikácie je teraz [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py), nie adresár `evals/`. V koreňovom adresári vzorovej aplikácie použite prostredie Python, ktoré spĺňa zdokumentované požiadavky:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Pred spustením splňte [požiadavky na vyhodnocovanie](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). Testy načítavajú konfiguráciu z vybratého `.azure/<environment>/.env`; potvrďte, že je vybraté zamýšľané prostredie. Medzi dôležité vstupy patria:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, v požadovanom formáte aktuálnej vzorovej aplikácie (kontrolovaná verzia používa `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, používaný ako nasadenie modelu posudzovateľa

Prezrite si testy, aby ste porozumeli výberu vyhodnocovača, prahovým hodnotám, požadovaným rolám a nákladom na modely. Dokončený beh automaticky neznamená, že kontrola kvality prešla; skontrolujte skóre, neúspešné/chybové prípady a prepojené výsledky vo Foundry.

### Samostatné rozšírenie AZD evaluations

Vyššie uvedený test v jazyku Python je **pracovný postup špecifický pre vzorovú aplikáciu**. Voliteľné rozšírenie `azure.ai.evaluations` predstavuje odlišný pracovný postup s vlastnou konfiguráciou `evals/azure.eval.yaml`. Inštaluje sa samostatne a nie je súčasťou všeobecne dostupného balíka `microsoft.foundry` 1.0:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

Kompletné nastavenie rozšírenia nájdete v časti [pracovné postupy vyhodnocovania a migrácia](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). Od verzie agents extension beta.22 nepoužívajte odstránené príkazy `azd ai agent eval`. Inštaláciou rozšírenia evaluations sa testy vzorovej aplikácie v jazyku Python nekonvertujú a automaticky sa nevytvorí konfigurácia vyhodnocovania.

Pre samostatné **cvičenie s agentom hostovaným vo verzii GA** použite prázdny priečinok mimo vzorovej aplikácie tohto workshopu a postupujte podľa [postupu Foundry od lokálneho prostredia ku cloudu](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Vyžaduje AZD 1.37.0+, balík `microsoft.foundry`, Python 3.13+ a aktuálnu verziu uv. Prezriete si `azure.yaml`, vykonáte lokálne testovanie pomocou Agent Inspector, nasadíte zdrojový kód na vzdialené zostavenie vo Foundry a vygenerujete/skontrolujete množinu údajov a rubriku pred konfiguráciou `azd ai eval init --name quality`. Nenahrádzajte tým testy tejto vzorovej aplikácie a nepredpokladajte, že inštalácia balíka zmení jej model hostovania.

## 5.5 Red teaming AI a priebežné vyhodnocovanie

Aktuálna vzorová aplikácia poskytuje [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). Pred spustením splňte požiadavky a skontrolujte zamýšľaný cieľ a náklady:

```bash
pytest tests/test_red_teaming.py -s
```

Použite autorizované testovacie nasadenie a syntetické údaje. Skontrolujte vygenerované útoky a výsledky; toto skenovanie nepotvrdzuje, že aplikácia je zabezpečená alebo v súlade s predpismi.

[Príručka k pozorovateľnosti](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) opisuje aj priebežné vyhodnocovanie nakonfigurované pri spustení kontajnera. Vyhodnocujú sa skutočné interakcie používateľov, nie generovaná testovacia prevádzka, a podpora vyhodnocovačov sa líši podľa oblasti. Bez interakcií sa nevytvoria žiadne záznamy vyhodnocovania. Overte verziu nainštalovanej vzorovej aplikácie a konfiguráciu vyhodnocovača namiesto predpokladu, že každé nasadenie má rovnaké predvolené nastavenia.

Autentifikácia je oddelená od vyhodnocovania. Postupujte podľa zdokumentovaného nastavenia identity/prístupu vo vzorovej aplikácii. Nie je zdokumentovaný žiadny „záložný mechanizmus základnej autentifikácie“, na ktorý by ste sa mohli spoľahnúť pri ochrane verejne dostupného koncového bodu.

## 5.6 Návrhové cvičenie: prispôsobenie pre maloobchod

> [!WARNING]
> **Návrhové cvičenie, nie dokončené nasadenie**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Napíšte krátky plán, v ktorom sa vyjadríte k týmto bodom:

| Oblasť | Rozhodnutie a dôkazy, ktoré treba zhromaždiť |
|------|----------------------------------|
| Zodpovednosti agentov | Začnite s jedným agentom alebo zdôvodnite oddelených agentov Shopper a Loyalty a logiku smerovania |
| Údaje | Definujte syntetický katalóg/množinu údajov o odmenách a určte, kto zodpovedá za aktualizácie |
| Nástroje | Najskôr implementujte obslužné rutiny iba na čítanie; pri každom zápise určte autorizáciu a validáciu |
| Modely | Vyberte dostupné kombinácie modelu/verzie/SKU a overte kvótu; nevyužívané modely neuvádzajte do prevádzky |
| Vyhľadávanie | Definujte indexovanie, rozmery vkladania, citácie a riadenie prístupu na úrovni dokumentov |
| Vyhodnocovanie | Pridajte prípady očakávaných odpovedí, nepodporovaných otázok, používania nástrojov a bezpečnosti s výslovne stanovenými prahovými hodnotami |
| Prevádzka | Definujte telemetriu, rozpočty na latenciu/chyby, nákladové limity a zodpovednosť za vyčistenie |

Uložením súboru `custom-agents/shopper-agent-instructions.md` sa vzorová aplikácia nenastaví tak, aby ho načítala. Nájdite aplikačný kód, ktorý vytvára/aktualizuje agenta, pripojte k nemu skontrolované pokyny a pred testovaním overte výslednú verziu agenta. Pokyny nemôžu udeliť prístup k údajom ani nástrojom, ktoré ste neimplementovali.

Vždy vykonajte jednu zmenu, znova nasaďte dotknuté komponenty a opätovne spustite základné otázky a vyhodnocovania. Zachovajte funkčnú revíziu na porovnanie. Inšpiráciu pre architektúru nájdete v [maloobchodnom pláne](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md), ktorý tiež nie je kompletnou maloobchodnou aplikáciou.

> [!NOTE]
> **NA KONCI TOHTO LABORATÓRNEHO CVIČENIA BY STE MALI MAŤ**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Pokračujte na stránku [Vyradenie infraštruktúry](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->