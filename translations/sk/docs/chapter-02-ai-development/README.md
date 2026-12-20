# Kapitola 2: Vývoj s AI na prvom mieste

**📚 Kurz**: [AZD pre začiatočníkov](../../README.md) | **⏱Trvanie**: 4 – 5 hodín vrátane workshopu | **⭐ Náročnosť**: Stredne pokročilá

---

## Prehľad

Táto kapitola sa zameriava na nasadzovanie aplikácií využívajúcich AI pomocou Azure Developer CLI a služieb Microsoft Foundry. Od jednoduchých chatovacích aplikácií s AI až po inteligentných agentov s nástrojmi.

> **Aktualizácia Foundry GA (2026-11-09):** Balík `microsoft.foundry` je [všeobecne dostupný](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Použite `azd >= 1.37.0`; hodnotenia sa naďalej inštalujú samostatne. V [návode na hostovaného agenta](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) sa dozviete o testovaní pomocou lokálneho Agent Inspector a nasadzovaní kódu na diaľku. Ide o kontrolu dokumentácie, nie o overenie živého nasadenia; voliteľné funkcie vo verzii Preview si zachovávajú svoj vlastný stav.

> **Ukážkové dôkazy (2026-12-10):** Záznam [o overení azd 1.40.2](../../examples/VALIDATION.md)
> zahŕňa lokálnu inferenciu cez chatovacie CLI bez hesla. Nepotvrdzuje však
> návod na hostovaného agenta, hodnotenia ani úplné externé aplikácie RAG/pre agentov.

## Ciele vzdelávania

Po dokončení tejto kapitoly budete vedieť:
- Nasadzovať aplikácie AI pomocou vopred pripravených šablón AZD
- Porozumieť integrácii Microsoft Foundry s AZD
- Nainštalovať balík GA a lokálne otestovať hostovaného agenta pred nasadením jeho zdrojového kódu do Foundry
- Skontrolovať `azure.yaml`podklady na hodnotenie a postup čistenia nových a opätovne použitých projektov
- Konfigurovať a prispôsobovať agentov AI s nástrojmi
- Nasadzovať aplikácie RAG ((generovanie rozšírené vyhľadávaním)) aplikácie

---

## 📚 Lekcie

| # | Lekcia | Opis | Čas |
|---|--------|-------------|------|
| 1 | [Integrácia Microsoft Foundry](microsoft-foundry-integration.md) | Balík GA, postup od lokálneho hostovaného agenta do cloudu a hodnotenia | 60 min |
| 2 | [Sprievodca agentmi AI](agents.md) | Nasadzovanie inteligentných agentov s nástrojmi | 45 min |
| 3 | [Nasadenie modelu AI](ai-model-deployment.md) | Nasadenie a konfigurácia modelov AI | 30 min |
| 4 | [Praktický workshop s AI](ai-workshop-lab.md) | Praktické cvičenie: preskúmajte šablónu a naplánujte jej konverziu | 2 – 3 hodiny |

---

## 🚀 Rýchly začiatok

V novom prázdnom adresári vyberte jednu možnosť. Záverečný príkaz `.` inicializuje aktuálny adresár; inak môže AZD vytvoriť podadresár bez zmeny pracovného adresára shellu.

Pre **postup nasadenia kódu hostovaného agenta GA**, začnite [podrobným návodom](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Vyžaduje sa AZD 1.37.0 alebo novší, aktuálna verzia uv, Python 3.13 alebo novší, povolenia Foundry a kvóta modelu. Úplné šablóny aplikácií uvedené nižšie sú alternatívami, nie predpokladmi tohto návodu.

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

## 🤖 Odporúčané šablóny AI

| Šablóna | Opis | Služby |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | Chat RAG s citáciami | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | Agent AI s nástrojmi | Služba AI Agent |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Základný chat s AI | OpenAI + Container Apps |

---

## 💰 Informácie o nákladoch

Ide o orientačné rozpätia, nie o cenové ponuky ani horné limity; prevádzka modelu, výpočtové SKU služby Search/a región či voliteľné funkcie môžu tieto hodnoty prekročiť. Pred vytvorením prostriedkov si pozrite aktuálne cenové informácie pre vybranú ukážku.

| Prostredie | Odhadované mesačné náklady |
|-------------|----------------------|
| Vývoj | $80-150 |
| Prípravné prostredie | $150-300 |
| Produkcia | $300-3,500+ |

**Čistenie:** Pred potvrdením skontrolujte `azd down` : pri novovytvorenom projekte Foundry sa odstráni skupina prostriedkov aj všetko, čo sa v nej nachádza. Pri opätovne použitom projekte Foundry zostanú projekt a prostriedky agenta zachované; samostatné odstránenie nechcených prostriedkov nájdete v pokynoch na [čistenie v návode](microsoft-foundry-integration.md#7-clean-up-deliberately) .

---

## 🔗 Navigácia

| Smer | Kapitola |
|-----------|---------|
| **Predchádzajúca** | [Kapitola 1: Základy](../chapter-01-foundation/README.md) |
| **Nasledujúca** | [Kapitola 3: Konfigurácia](../chapter-03-configuration/README.md) |
| **Preskočiť na** | [Kapitola 8: Vzory pre produkciu](../chapter-08-production/README.md) |

---

## 📖 Súvisiace zdroje

- [Riešenie problémov s AI](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [Osvedčené postupy pre produkčné AI](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->