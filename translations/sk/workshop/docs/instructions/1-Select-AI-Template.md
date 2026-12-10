# 1. Vyberte šablónu

> [!TIP]
> **Na konci tohto modulu budete vedieť:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. Analógia so staviteľom

Vybudovať modernú podnikovú aplikáciu s umelou inteligenciou _od základov_ môže byť náročné. Je to trochu ako postaviť si svojpomocne nový dom, tehlu po tehle. Áno, dá sa to! Nie je to však najefektívnejší spôsob, ako dosiahnuť požadovaný výsledok!

Namiesto toho často začíname s existujúcim _návrhovým plánom_ a spolupracujeme s architektom, aby sme ho prispôsobili našim osobným požiadavkám. A presne takýto prístup treba zvoliť pri vytváraní inteligentných aplikácií. Najprv nájdite vhodnú návrhovú architektúru, ktorá zodpovedá vašej oblasti problému. Potom spolupracujte s architektom riešení, aby ste riešenie prispôsobili a vyvinuli pre svoj konkrétny scenár.

Kde však nájdeme tieto návrhové plány? A ako nájdeme architekta, ktorý nás naučí, ako si tieto plány prispôsobiť a nasadiť samostatne? V tomto workshope odpovieme na tieto otázky a predstavíme vám tri technológie:

1. [Azure Developer CLI](https://aka.ms/azd) - nástroj s otvoreným zdrojovým kódom, ktorý urýchľuje cestu vývojára od lokálneho vývoja (build) až po nasadenie do cloudu (ship).
1. [Microsoft Foundry Templates](https://ai.azure.com/templates) - štandardizované úložiská s otvoreným zdrojovým kódom, ktoré obsahujú vzorový kód, infraštruktúru a konfiguračné súbory na nasadenie architektúry riešenia s umelou inteligenciou.
1. [GitHub Copilot Agent Mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) - kódovací agent založený na znalostiach Azure, ktorý nám môže pomôcť orientovať sa v kódovej základni a vykonávať zmeny pomocou prirodzeného jazyka.

S týmito nástrojmi môžeme teraz _nájsť_ tú správnu šablónu, _nasadiť_ ju a overiť, či funguje, a _prispôsobiť_ ju našim konkrétnym scenárom. Poďme sa do toho pustiť a zistiť, ako fungujú.


---

## 2. Azure Developer CLI

[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (alebo `azd`) je nástroj príkazového riadka s otvoreným zdrojovým kódom, ktorý môže urýchliť vašu cestu od kódu ku cloudu pomocou sady príkazov prispôsobených vývojárom, ktoré fungujú jednotne v prostredí IDE (vývoj) aj v prostrediach CI/CD (devops).

S `azd` môže byť cesta nasadenia taká jednoduchá:

- `azd init` - Inicializuje nový projekt s umelou inteligenciou z existujúcej šablóny AZD.
- `azd up` - Zriadi infraštruktúru a nasadí vašu aplikáciu v jednom kroku.
- `azd monitor` - Získajte monitorovanie a diagnostiku nasadenej aplikácie v reálnom čase.
- `azd pipeline config` - Nastavte kanály CI/CD na automatizáciu nasadzovania do Azure.

**🎯 | CVIČENIE**: <br/> Preskúmajte teraz nástroj príkazového riadka `azd` v aktuálnom prostredí workshopu. Môže ísť o GitHub Codespaces, vývojový kontajner alebo lokálny klon s nainštalovanými predpokladmi. Začnite zadaním tohto príkazu a pozrite sa, čo tento nástroj dokáže:

```bash title="" linenums="0"
azd help
```

![Tok](../../../../../translated_images/sk/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. Šablóna AZD

Aby `azd` mohlo dosiahnuť tento cieľ, musí poznať infraštruktúru, ktorú má zriadiť, konfiguračné nastavenia, ktoré má uplatniť, a aplikáciu, ktorú má nasadiť. Práve tu prichádzajú na rad [šablóny AZD](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp).

Šablóny AZD sú úložiská s otvoreným zdrojovým kódom, ktoré kombinujú vzorový kód s infraštruktúrou a konfiguračnými súbormi potrebnými na nasadenie architektúry riešenia.
Vďaka prístupu _Infraštruktúra ako kód_ (IaC) umožňujú spravovať definície zdrojov šablóny a konfiguračné nastavenia prostredníctvom systému na správu verzií (rovnako ako zdrojový kód aplikácie) a vytvárať tak opakovane použiteľné a konzistentné pracovné postupy pre používateľov daného projektu.

Pri vytváraní alebo opätovnom použití šablóny AZD pre _váš_ scenár zvážte tieto otázky:

1. Čo vytvárate? → Existuje šablóna so základným kódom pre tento scenár?
1. Ako je vaše riešenie navrhnuté? → Existuje šablóna s potrebnými zdrojmi?
1. Ako sa vaše riešenie nasadzuje? → Zvážte `azd deploy` s háčikmi na predspracovanie a následné spracovanie!
1. Ako ho môžete ešte viac optimalizovať? → Zvážte vstavané monitorovanie a automatizačné kanály!

**🎯 | CVIČENIE**: <br/>
Navštívte galériu [Awesome AZD](https://azure.github.io/awesome-azd/) a pomocou filtrov preskúmajte viac ako 250 dostupných šablón. Skúste nájsť takú, ktorá zodpovedá požiadavkám _vášho_ scenára.

![Kód](../../../../../translated_images/sk/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. Šablóny aplikácií s umelou inteligenciou

Pre aplikácie využívajúce umelú inteligenciu poskytuje Microsoft špecializované šablóny s technológiami **Microsoft Foundry** a **Foundry Agents**. Tieto šablóny urýchľujú cestu k vytváraniu inteligentných aplikácií pripravených na produkčné nasadenie.

### Šablóny Microsoft Foundry a Foundry Agents

Vyberte si nižšie šablónu na nasadenie. Každá šablóna je dostupná na [Awesome AZD](https://azure.github.io/awesome-azd/) a možno ju inicializovať jediným príkazom.

| Šablóna | Popis | Príkaz na nasadenie |
|----------|-------------|----------------|
| **[AI Chat with RAG](https://github.com/Azure-Samples/azure-search-openai-demo)** | Chatovacia aplikácia s odpoveďami založenými na vyhľadávaní | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[Get Started with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents)** | Chatovacia aplikácia s agentmi; používa sa v celom tomto workshope | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[Get Started with AI Chat](https://github.com/Azure-Samples/get-started-with-ai-chat)** | Základná chatovacia aplikácia s umelou inteligenciou | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

Ide o alternatívy: inicializujte **jednu** šablónu v jej vlastnom prázdnom priečinku. Záverečný `.` určuje tento priečinok; ak ho v aktuálnych verziách AZD vynecháte, vytvorí sa podpriečinok pomenovaný podľa šablóny. Inicializáciou sa stiahne projekt; `azd up` vykoná spoplatnené nasadenie po tom, ako skontrolujete predpoklady, zdroje, podporu regiónu a kvóty.

### Rýchly štart

1. **Prehliadnite si šablóny**: Navštívte [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) a filtrujte podľa `AI`, `Agents` alebo `Microsoft Foundry`
2. **Vyberte šablónu**: Zvoľte si takú, ktorá zodpovedá vášmu prípadu použitia
3. **Inicializujte**: Spustite príkaz `azd init` pre vybranú šablónu
4. **Nasaďte**: Spustite `azd up` na zriadenie a nasadenie

**🎯 | CVIČENIE**: <br/>
Vyberte si jednu z vyššie uvedených šablón podľa svojho scenára:

- **Pokračujete v tomto workshope?** → Vyberte **Get Started with AI Agents**
- **Vytvárate chat s odpoveďami založenými na vyhľadávaní?** → Samostatne preskúmajte **AI Chat with RAG**
- **Potrebujete inú architektúru?** → Vyhľadajte ju v galérii a overte skutočné úložisko, stav implementácie a predpoklady

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **Preskúmajte ďalšie šablóny**
> Galéria [Awesome AZD](https://azure.github.io/awesome-azd/) obsahuje viac ako 250 šablón. Pomocou filtrov nájdite šablóny zodpovedajúce vašim konkrétnym požiadavkám na jazyk, framework a služby Azure.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->