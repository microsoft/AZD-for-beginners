# Kapitola 2: Vývoj s AI na prvním místě

**📚 Kurz**: [AZD pro začátečníky](../../README.md) | **⏱️ Délka**: 4–5 hodin včetně workshopu | **⭐ Obtížnost**: Středně pokročilá

---

## Přehled

Tato kapitola se zaměřuje na nasazování aplikací využívajících umělou inteligenci pomocí Azure Developer CLI a služeb Microsoft Foundry. Od jednoduchých chatovacích aplikací s AI až po inteligentní agenty s nástroji.

> **Aktualizace GA pro Foundry (2026-11-09):** Balíček `microsoft.foundry` verze 1.0 je [obecně dostupný](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Použijte `azd >= 1.37.0`; vyhodnocování se stále instaluje samostatně. Průvodce [hostovaným agentem](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) se věnuje místnímu testování pomocí Agent Inspector a nasazení kódu do vzdáleného prostředí. Jde o kontrolu dokumentace, nikoli o ověření živého nasazení; volitelné funkce ve verzi preview si zachovávají svůj vlastní stav.

> **Ukázkový důkaz (2026-12-10):** Záznam o ověření verze [azd 1.40.2](../../examples/VALIDATION.md)
> zahrnuje místní odvozování odpovědí v chatovacím CLI bez hesla. To však neověřuje
> průvodce hostovaným agentem, vyhodnocování ani kompletní externí aplikace RAG/s agenty.

## Cíle vzdělávání

Po dokončení této kapitoly budete umět:
- Nasazovat aplikace s AI pomocí předpřipravených šablon AZD
- Porozumět integraci Microsoft Foundry s AZD
- Nainstalovat balíček GA a místně otestovat hostovaného agenta, než nasadíte jeho zdrojový kód do Foundry
- Prověřit `azure.yaml`, podklady pro vyhodnocování a čištění nových projektů i projektů, které se znovu používají
- Konfigurovat a přizpůsobovat agenty AI pomocí nástrojů
- Nasazovat aplikace RAG (generování rozšířené o vyhledávání) aplikace

---

## 📚 Lekce

| # | Lekce | Popis | Čas |
|---|--------|-------------|------|
| 1 | [Integrace Microsoft Foundry](microsoft-foundry-integration.md) | Balíček GA, pracovní postup hostovaného agenta od místního prostředí do cloudu a vyhodnocování | 60 min |
| 2 | [Průvodce agenty AI](agents.md) | Nasazování inteligentních agentů s nástroji | 45 min |
| 3 | [Nasazení modelu AI](ai-model-deployment.md) | Nasazování a konfigurace modelů AI | 30 min |
| 4 | [Praktický workshop s AI](ai-workshop-lab.md) | Praktická část: prozkoumejte šablonu a naplánujte její převod | 2–3 hodiny |

---

## 🚀 Rychlý začátek

Vyberte jednu možnost v novém prázdném adresáři. Závěrečný `.` inicializuje aktuální adresář; jinak může AZD vytvořit podadresář, aniž by změnil pracovní adresář vašeho shellu.

Pro cestu nasazení kódu hostovaného agenta ve verzi **GA**, začněte s [podrobným průvodcem](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Vyžaduje AZD 1.37.0+, aktuální verzi uv, Python 3.13+, oprávnění ve Foundry a kvótu pro model. Níže uvedené úplné šablony aplikací jsou alternativami, nikoli předpoklady pro tento průvodce.

```bash
# Option 1: RAG Chat Application
azd init --template azure-search-openai-demo .
azd up

# Option 2: AI Agents
azd init --template get-started-with-ai-agents .
azd up

# Option 3: Quick Chat App
azd init --template openai-chat-app-quickstart .
azd up
```

---

## 🤖 Doporučené šablony AI

| Šablona | Popis | Služby |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | Chat RAG s citacemi | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | Agent AI s nástroji | Služba AI Agent |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Základní chat s AI | OpenAI + Container Apps |

---

## 💰 Informace o nákladech

Jde o orientační rozmezí, nikoli cenové nabídky nebo limity; provoz modelu, skladové jednotky výpočetních prostředků Search/a region i volitelné funkce je mohou překročit. Před zřízením prostředků si prostudujte aktuální pokyny k cenám pro vybranou ukázku.

| Prostředí | Odhadované měsíční náklady |
|-------------|----------------------|
| Vývoj | $80-150 |
| Přípravné prostředí | $150-300 |
| Produkce | $300-3,500+ |

**Vyčištění:** Před potvrzením si prostudujte `azd down` : u nově vytvořeného projektu Foundry se odstraní skupina prostředků i vše, co obsahuje. U znovu použitého projektu Foundry zůstanou projekt i prostředky agenta zachovány; nežádoucí prostředky odstraňte samostatně podle pokynů k vyčištění v [průvodci](microsoft-foundry-integration.md#7-clean-up-deliberately) .

---

## 🔗 Navigace

| Směr | Kapitola |
|-----------|---------|
| **Předchozí** | [Kapitola 1: Základy](../chapter-01-foundation/README.md) |
| **Další** | [Kapitola 3: Konfigurace](../chapter-03-configuration/README.md) |
| **Přejít na** | [Kapitola 8: Produkční postupy](../chapter-08-production/README.md) |

---

## 📖 Související zdroje

- [Řešení problémů s AI](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [Osvědčené postupy pro AI v produkčním prostředí](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->