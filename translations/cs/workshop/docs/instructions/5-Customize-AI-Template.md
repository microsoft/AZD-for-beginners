# 5. Přizpůsobení šablony

[!TIP]
> **NA KONCI TOHOTO MODULU BUDETE UMĚT:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Stanovení výchozího stavu

Použijte inicializované [Začínáme s agenty AI](https://github.com/Azure-Samples/get-started-with-ai-agents) úložiště z předchozích modulů. Než cokoli změníte, zaznamenejte revizi šablony, verzi AZD, vybrané prostředí, nasazení modelu a funkční ukázkové otázky.

Ukázka implementuje chatovací aplikaci využívající agenta. Pouhým nastavením proměnných prostředí nebo uložením dalších souborů s pokyny se z ní **nestane** maloobchodní systém se dvěma agenty. Další agenti, obslužné rutiny nástrojů, směrování, autorizace a přístup k datům vyžadují kód aplikace.

Ve Foundry zkontrolujte pokyny a nástroje aktuálně nasazeného agenta. Otestujte jednu faktickou otázku, jednu otázku vyžadující vyhledávání a jednu otázku, na kterou ukázková data nedokážou odpovědět. Citace ověřte podle skutečných zdrojových dokumentů; nepředpokládejte, že plynulá odpověď je správná.

## 5.2 Přizpůsobení vyhledávání znalostí

Šablona podporuje vyhledávání založené na souborech a volitelnou integraci Azure AI Search. Při indexování a konfiguraci nástrojů postupujte podle [aktuální příručky k AI Search](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) .

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

Povolení služby je pouze jednou částí vyhledávání. Než nahrajete vlastní data:

1. Ověřte, že máte oprávnění dokumenty používat, a odstraňte citlivé informace.
2. Vyberte model pro vkládání podporovaný ve vaší oblasti a nastavte jeho kompatibilní verzi, typ nasazení a rozměry vektorů.
3. Vytvořte/a naplňte index pomocí postupu popsaného v ukázce.
4. Nakonfigurujte nástroj pro vyhledávání agenta tak, aby používal tento index.
5. Otestujte vyhledávání, citace, autorizaci a chování v případě, že neexistuje žádný relevantní dokument.

Nepřecházejte z `text-embedding-3-small` na jiný model pro vkládání, aniž byste ověřili rozměry a znovu vytvořili/vektory, případně je podle potřeby znovu zaindexovali. Název jako `retail-products` nepředstavuje implementovaný katalog ani zásady řízení přístupu.

## 5.3 Trasování a monitorování

Postupujte podle [příručky k pozorovatelnosti této ukázky](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Ověřte, že požadovaný prostředek Application Insights a připojení již existují; při změně nastavení infrastruktury použijte `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Odešlete testovací požadavek a pak zkontrolujte protokoly aplikace Container App a zobrazení trasování agenta ve Foundry. Prověřte latenci, volání nástrojů, chyby a korelaci mezi požadavkem a trasováním. Nepředpokládejte, že je telemetrie propojená jen proto, že nasazení proběhlo úspěšně.

Ponechte `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` zakázané, pokud jste výslovně neprověřili souhlas, redakci, dobu uchovávání a řízení přístupu. Trasování může obsahovat citlivé argumenty nástrojů nebo obsah dokumentů, i když běžné protokoly aplikace vypadají neškodně.

## 5.4 Vyhodnocování agentů

Vstupním bodem pro vyhodnocování v ukázce je nyní [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py), nikoli adresář `evals/` . V kořenovém adresáři ukázky použijte prostředí Python, které splňuje zdokumentované požadavky:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Než testy spustíte, splňte [předpoklady pro vyhodnocování](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). Testy načítají konfiguraci z vybraného `.azure/<environment>/.env`; ověřte, že je vybráno zamýšlené prostředí. Mezi důležité vstupy patří:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, ve formátu požadovaném aktuální verzí ukázky (v prověřené verzi se používá `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, nasazení modelu používaného jako hodnotitel

Prostudujte testy, abyste porozuměli výběru evaluátoru, prahovým hodnotám, požadovaným rolím a nákladům na modely. Dokončený běh automaticky neznamená, že byla splněna kvalitativní podmínka; zkontrolujte skóre, neúspěšné případy,/případy s chybami a propojené výsledky ve Foundry.

### Samostatné rozšíření AZD pro vyhodnocování

Výše uvedený test Pythonu představuje **postup specifický pro tuto ukázku**. Volitelné `azure.ai.evaluations` rozšíření představuje jiný postup s vlastní `evals/azure.eval.yaml` konfigurací. Instaluje se samostatně a není součástí obecně dostupného balíčku `microsoft.foundry` 1.0:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

Úplný postup nastavení rozšíření najdete v části [pracovní postupy vyhodnocování a migrace](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). Od beta.22 rozšíření agents nepoužívejte odebrané `azd ai agent eval` příkazy. Instalací rozšíření evaluations se testy Pythonu v ukázce nepřevedou ani se automaticky nevytvoří konfigurace vyhodnocování.

Pro samostatné cvičení s **hostovaným agentem GA**, použijte prázdnou složku mimo ukázku z tohoto workshopu a postupujte podle [návodu Foundry od místního prostředí ke cloudu](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Vyžaduje AZD 1.37.0+, balíček `microsoft.foundry` , Python 3.13+ a aktuální verzi uv. Prohlédnete si `azure.yaml`, otestujete lokálně pomocí Agent Inspector, nasadíte zdrojový kód pro vzdálené sestavení ve Foundry a vygenerujete/a zkontrolujete datovou sadu a hodnoticí rubriku, než nakonfigurujete `azd ai eval init --name quality`. Nenahrazujte testy této ukázky ani nepředpokládejte, že instalace balíčku změní způsob jejího hostování.

## 5.5 Red teaming AI a průběžné vyhodnocování

Aktuální ukázka poskytuje [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). Před spuštěním splňte její předpoklady a zkontrolujte zamýšlený cíl i náklady:

```bash
pytest tests/test_red_teaming.py -s
```

Použijte testovací nasazení, k němuž máte oprávnění, a syntetická data. Projděte vygenerované útoky a výsledky; toto skenování nedokazuje, že je aplikace zabezpečená nebo vyhovuje předpisům.

Příručka k [pozorovatelnosti](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) také popisuje průběžné vyhodnocování nakonfigurované při spuštění kontejneru. Vyhodnocuje skutečné interakce uživatelů, nikoli generovaný testovací provoz, a podpora evaluátorů se liší podle oblasti. Bez interakcí nevzniknou žádné záznamy vyhodnocování. Ověřte verzi nainstalované ukázky a konfiguraci evaluátoru namísto předpokladu, že všechna nasazení mají stejné výchozí nastavení.

Autentizace je oddělená od vyhodnocování. Postupujte podle zdokumentovaného nastavení identity/a přístupu v ukázce. Nelze se spoléhat na žádné zdokumentované „náhradní řešení se základním ověřováním“ pro ochranu veřejného koncového bodu.

## 5.6 Návrhové cvičení: přizpůsobení pro maloobchod

> [!WARNING]
> **Návrhové cvičení, nikoli dokončené nasazení**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Sepište krátký plán, který se bude zabývat těmito oblastmi:

| Oblast | Rozhodnutí a podklady ke shromáždění |
|------|----------------------------------|
| Odpovědnosti agentů | Začněte jedním agentem, nebo zdůvodněte oddělené agenty Shopper a Loyalty a logiku směrování |
| Data | Definujte syntetický katalog/a datovou sadu odměn i odpovědnost za jejich aktualizace |
| Nástroje | Nejprve implementujte obslužné rutiny pouze pro čtení; pro případné zápisy určete autorizaci a ověřování |
| Modely | Vyberte dostupnou verzi modelu/a/kombinace SKU a ověřte kvótu; nevyužívané modely nezřizujte |
| Vyhledávání | Definujte indexování, rozměry vkládání, citace a řízení přístupu na úrovni dokumentů |
| Vyhodnocování | Přidejte případy pro očekávané odpovědi, nepodporované otázky, použití nástrojů a bezpečnost s výslovně stanovenými prahovými hodnotami |
| Provoz | Definujte telemetrii, latenci/rozpočty na chyby, limity nákladů a odpovědnost za vyčištění |

Uložení `custom-agents/shopper-agent-instructions.md` nezpůsobí, že ji ukázka načte. Najděte kód aplikace, který vytváří/nebo aktualizuje agenta, a připojte k němu své prověřené pokyny; před testováním ověřte výslednou verzi agenta. Pokyny nemohou udělit přístup k datům ani nástrojům, které jste neimplementovali.

Provádějte vždy jen jednu změnu, znovu nasaďte dotčené komponenty a zopakujte výchozí otázky i vyhodnocování. Pro srovnání si ponechte funkční revizi. Inspiraci pro architekturu najdete v [maloobchodním plánu](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md), který také nepředstavuje úplnou maloobchodní aplikaci.

> [!NOTE]
> **NA KONCI TÉTO LABORATORNÍ ÚLOHY BYSTE MĚLI MÍT**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Pokračujte k [Odstranění infrastruktury](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->