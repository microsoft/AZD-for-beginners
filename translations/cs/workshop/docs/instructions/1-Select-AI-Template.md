# 1. Vyberte šablonu

> [!TIP]
> **Na konci tohoto modulu budete schopni:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. Přirovnání ke stavbě

Vytvořit moderní podnikovou aplikaci s AI _od nuly_ může být náročné. Je to trochu jako stavět si nový dům vlastníma rukama, cihlu po cihle. Ano, dá se to zvládnout! Není to však nejefektivnější způsob, jak dosáhnout požadovaného výsledku! 

Místo toho často začínáme s existujícím _návrhem_, a spolupracujeme s architektem na jeho přizpůsobení našim osobním požadavkům. A přesně takový přístup je třeba zvolit při vytváření inteligentních aplikací. Nejprve najděte vhodnou architekturu, která odpovídá vašemu problému. Poté spolupracujte s architektem řešení na přizpůsobení a vývoji řešení pro váš konkrétní scénář.

Kde ale tyto návrhy najdeme? A jak najdeme architekta, který nás naučí, jak si tyto návrhy přizpůsobit a nasadit vlastními silami? V tomto workshopu na tyto otázky odpovíme a představíme vám tři technologie:

1. [Azure Developer CLI](https://aka.ms/azd) – open-source nástroj, který urychluje cestu vývojáře od místního vývoje (sestavení) k nasazení v cloudu (nasazení).
1. [Šablony Microsoft Foundry](https://ai.azure.com/templates) – standardizované open-source repozitáře obsahující ukázkový kód, infrastrukturu a konfigurační soubory pro nasazení architektury řešení s AI.
1. [Režim agenta GitHub Copilot](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) – programovací agent založený na znalostech Azure, který nám může pomoci orientovat se v kódové základně a provádět změny pomocí přirozeného jazyka.

S těmito nástroji nyní můžeme _najít_ vhodnou šablonu, _nasadit_ ji a ověřit, že funguje, a _přizpůsobit_ ji našim konkrétním scénářům. Pojďme se do toho pustit a zjistit, jak to funguje.


---

## 2. Azure Developer CLI

Nástroj [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (neboli `azd`) je open-source nástroj příkazového řádku, který může urychlit vaši cestu od kódu ke cloudu pomocí sady příkazů přívětivých pro vývojáře, které fungují jednotně napříč vaším IDE (vývojovým) a CI/CD (DevOps) prostředím.

S nástrojem `azd`může být nasazení tak jednoduché jako:

- `azd init` – Inicializuje nový projekt s AI z existující šablony AZD.
- `azd up` – Zřídí infrastrukturu a nasadí aplikaci v jediném kroku.
- `azd monitor` – Poskytne monitorování a diagnostiku nasazené aplikace v reálném čase.
- `azd pipeline config` – Nastaví kanály CI/CD pro automatizaci nasazování do Azure.

**🎯 | CVIČENÍ**: <br/> Prozkoumejte nyní nástroj `azd` příkazového řádku ve svém aktuálním prostředí workshopu. Může jít o GitHub Codespaces, vývojový kontejner nebo místní klon s nainstalovanými předpoklady. Začněte zadáním tohoto příkazu a zjistěte, co nástroj umí:

```bash title="" linenums="0"
azd help
```

![Flow](../../../../../translated_images/cs/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. Šablona AZD

Aby `azd` toho dosáhl, potřebuje znát infrastrukturu, kterou má zřídit, nastavení konfigurace, která má vynutit, a aplikaci, kterou má nasadit. Právě k tomu slouží [šablony AZD](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp) . 

Šablony AZD jsou open-source repozitáře, které kombinují ukázkový kód s infrastrukturou a konfiguračními soubory potřebnými k nasazení architektury řešení.
Díky přístupu _Infrastruktura jako kód_ (IaC) lze definice prostředků šablony a nastavení konfigurace spravovat pomocí verzování (stejně jako zdrojový kód aplikace) – a vytvářet tak opakovaně použitelné a konzistentní pracovní postupy pro všechny uživatele daného projektu.

Při vytváření nebo opětovném použití šablony AZD pro _váš_ scénář zvažte tyto otázky:

1. Co vytváříte? → Existuje šablona se základním kódem pro tento scénář?
1. Jak je vaše řešení navrženo? → Existuje šablona s potřebnými prostředky?
1. Zvažte `azd deploy` s/háčky pro předzpracování a následné zpracování!
1. Jak ho můžete dále optimalizovat? → Zvažte integrované monitorování a automatizační kanály!

**🎯 | CVIČENÍ**: <br/> 
Navštivte galerii [Awesome AZD](https://azure.github.io/awesome-azd/) a pomocí filtrů prozkoumejte více než 250 aktuálně dostupných šablon. Zkuste najít takovou, která odpovídá _vašim_ požadavkům na scénář.

![Code](../../../../../translated_images/cs/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. Šablony aplikací s AI

Pro aplikace využívající AI nabízí Microsoft specializované šablony, které obsahují **Microsoft Foundry** a **agenty Foundry**. Tyto šablony urychlují cestu k vytváření inteligentních aplikací připravených pro produkční prostředí.

### Šablony Microsoft Foundry a Foundry Agents

Níže vyberte šablonu k nasazení. Každá šablona je k dispozici v galerii [Awesome AZD](https://azure.github.io/awesome-azd/) a lze ji inicializovat jediným příkazem.

| Šablona | Popis | Příkaz pro nasazení |
|----------|-------------|----------------|
| **[Chat s AI a RAG](https://github.com/Azure-Samples/azure-search-openai-demo)** | Chatovací aplikace s vyhledáváním | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[Začínáme s agenty AI](https://github.com/Azure-Samples/get-started-with-ai-agents)** | Chatovací aplikace využívající agenty; používá se v celém tomto workshopu | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[Začínáme s chatem s AI](https://github.com/Azure-Samples/get-started-with-ai-chat)** | Základní chatovací aplikace s AI | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

Jde o alternativy: inicializujte **jednu** šablonu ve vlastním prázdném adresáři. Závěrečný `.` určuje tento adresář; jeho vynecháním se v aktuálních verzích AZD vytvoří podadresář pojmenovaný podle šablony. Inicializací se stáhne projekt; `azd up` spustí zpoplatněné nasazení až poté, co zkontrolujete předpoklady, prostředky, podporu oblasti a kvótu.

### Rychlý start

1. **Procházet šablony**: Navštivte [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) a filtrujte podle `AI`, `Agents`, případně `Microsoft Foundry`
2. **Vyberte šablonu**: Zvolte šablonu odpovídající vašemu případu použití
3. **Inicializujte**: Spusťte příkaz `azd init` pro vybranou šablonu
4. **Nasaďte**: Spusťte `azd up` pro zřízení prostředků a nasazení

**🎯 | CVIČENÍ**: <br/>
Vyberte jednu z výše uvedených šablon podle svého scénáře:

- **Pokud pokračujete v tomto workshopu?** → Vyberte **Začínáme s agenty AI**
- **Vytváříte-li chat s výsledky podloženými vyhledáváním?** → Prozkoumejte **Chat s AI a RAG** samostatně
- **Potřebujete jinou architekturu?** → Prohledejte galerii a ověřte skutečný repozitář, stav implementace a předpoklady

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **Prozkoumejte další šablony**
> Galerie [Awesome AZD](https://azure.github.io/awesome-azd/) obsahuje více než 250 šablon. Pomocí filtrů najděte šablony odpovídající vašim konkrétním požadavkům na jazyk, framework a služby Azure.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->