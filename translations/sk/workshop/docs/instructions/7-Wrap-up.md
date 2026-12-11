# 7. Zhrnutie a ďalšie kroky

> [!TIP]
> **HLAVNÉ POSOLSTVÁ SÚ**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. Čo ste dosiahli

Gratulujeme! V tomto workshope ste úspešne:

| Modul | Dosiahnutý cieľ |
|:---|:---|
| **Modul 1** | Spoznali Azure Developer CLI a vybrali šablónu AI |
| **Modul 2** | Nasadili a overili kompletné riešenie s agentmi AI |
| **Modul 3** | Rozobrali šablónu, aby ste porozumeli jej architektúre |
| **Modul 4** | Preskúmali konfiguráciu `azure.yaml` a háky životného cyklu |
| **Modul 5** | Prispôsobili šablónu vlastnému scenáru |
| **Modul 6** | Bezpečne odstránili infraštruktúru a spravovali prostriedky |

---

## 2. Osvojené kľúčové koncepty

### Azure Developer CLI (azd)
- `azd init` - Inicializácia projektov zo šablón
- `azd up` - Zriaďovanie a nasadzovanie jedným príkazom
- `azd env` - Správa premenných prostredia
- `azd down` - Bezpečné čistenie prostriedkov

### Štruktúra šablóny AZD
- `azure.yaml` - Konfigurácia a háky nasadenia
- `infra/` - Infraštruktúra ako kód v Bicepe
- `src/` - Zdrojový kód aplikácie
- `scripts/` - Automatizácia a inštalačné skripty

### Možnosti Microsoft Foundry
- Služba agentov AI pre inteligentných asistentov
- Vyhľadávanie súborov a Azure AI Search na vyhľadávanie informácií
- Zabudované trasovanie, monitorovanie a vyhodnocovanie
- Red teaming na overenie bezpečnosti AI

---

## 3. Pokračujte vo svojej vzdelávacej ceste

### Odporúčané ďalšie kroky

| Možnosť | Zdroj | Čas |
|:---|:---|:---|
| **Dokončenie kurzu** | [Učebné osnovy AZD pre začiatočníkov](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | vlastným tempom |
| **Vyskúšanie ďalšej šablóny** | [Šablóny Microsoft Foundry](https://ai.azure.com/templates) | 1 – 2 hodiny |
| **Podrobnejšie štúdium** | [Dokumentácia k Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | priebežne |
| **Komunita** | [Discord Azure](https://aka.ms/foundry/discord) | Pridajte sa ešte dnes! |

### Navrhované šablóny na vyskúšanie

1. **[Začíname s chatom AI](https://github.com/Azure-Samples/get-started-with-ai-chat)** - Základný chat s vašimi údajmi
2. **[Ukážka Azure Search OpenAI](https://github.com/Azure-Samples/azure-search-openai-demo)** - Pokročilé vzory RAG
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - Podnikové maloobchodné scenáre

---

## 4. Výzva workshopu

Ste pripravení otestovať svoje zručnosti? Vyskúšajte tieto výzvy:

| Výzva | Popis | Náročnosť |
|:---|:---|:---|
| **1. Scenár s viacerými agentmi** | Nasaďte a prispôsobte riešenie pre iné odvetvie (napr. zdravotníctvo, financie) | ⭐⭐ |
| **2. Vlastná vedomostná báza** | Pridajte vlastné dátové súbory a vytvorte vlastný index vyhľadávania | ⭐⭐⭐ |
| **3. Produkčné nasadenie** | Nastavte CI/CD pomocou GitHub Actions s využitím `azd pipeline config` | ⭐⭐⭐⭐ |

---

## 5. Podeľte sa o svoju spätnú väzbu

Vaša spätná väzba nám pomáha zlepšovať tento workshop!

- **Problémy na GitHube**: [Odoslať spätnú väzbu](https://github.com/microsoft/azd-for-beginners/issues) - označte ju pomocou `Workshop`
- **Discord**: Pridajte sa na [Discord Microsoft Foundry](https://aka.ms/foundry/discord) - uverejnite príspevok v `#get-help`
- **Príspevky**: Pomôžte zlepšiť workshop odoslaním žiadostí o stiahnutie!

---

## Ďakujeme! 🎉

Ďakujeme, že ste dokončili workshop AZD pre vývojárov AI. Dúfame, že vám táto skúsenosť poskytla zručnosti a sebadôveru potrebné na vytváranie a nasadzovanie aplikácií AI v Azure.

**Pokračujte v tvorbe, učte sa a vitajte v komunite vývojárov Azure AI!**

---

| | |
|:---|:---|
| **📚 Domovská stránka kurzu** | [AZD pre začiatočníkov](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 Dokumentácia** | [Dokumentácia k Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ Šablóny AI** | [Šablóny Microsoft Foundry](https://ai.azure.com/templates) |
| **💬 Komunita** | [Discord Azure](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->