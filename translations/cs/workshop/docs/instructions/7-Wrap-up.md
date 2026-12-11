# 7. Shrnutí a další kroky

> [!TIP]
> **HLAVNÍ POSLÁNÍ JSOU**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. Co jste se naučili

Gratulujeme! V tomto workshopu se vám podařilo:

| Modul | Výsledek |
|:---|:---|
| **Modul 1** | Objevili jste Azure Developer CLI a vybrali šablonu s AI |
| **Modul 2** | Nasadili jste a ověřili kompletní řešení s agenty AI |
| **Modul 3** | Rozebrali jste šablonu, abyste porozuměli její architektuře |
| **Modul 4** | Prozkoumali jste `azure.yaml` konfiguraci a hooky životního cyklu |
| **Modul 5** | Přizpůsobili jste šablonu vlastnímu scénáři |
| **Modul 6** | Bezpečně jste odstranili infrastrukturu a spravovali prostředky |

---

## 2. Klíčové zvládnuté koncepty

### Azure Developer CLI (azd)
- `azd init` - Inicializace projektů ze šablon
- `azd up` - Zřízení prostředků a nasazení jediným příkazem
- `azd env` - Správa proměnných prostředí
- `azd down` - Bezpečné čištění prostředků

### Struktura šablony AZD
- `azure.yaml` - Hooky konfigurace a nasazení
- `infra/` - Infrastruktura jako kód v Bicep
- `src/` - Zdrojový kód aplikace
- `scripts/` - Skripty pro automatizaci a nastavení

### Možnosti Microsoft Foundry
- Služba AI Agent pro inteligentní asistenty
- File Search a Azure AI Search pro vyhledávání znalostí
- Integrované trasování, monitorování a vyhodnocování
- Red teaming pro ověření bezpečnosti AI

---

## 3. Pokračujte ve svém vzdělávání

### Doporučené další kroky

| Cesta | Zdroj | Čas |
|:---|:---|:---|
| **Dokončit kurz** | [Učební plán AZD pro začátečníky](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | Samostudium |
| **Vyzkoušet jinou šablonu** | [Šablony Microsoft Foundry](https://ai.azure.com/templates) | 1–2 hodiny |
| **Podrobné informace** | [Dokumentace k Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | Průběžně |
| **Komunita** | [Azure Discord](https://aka.ms/foundry/discord) | Připojte se ještě dnes! |

### Doporučené šablony k vyzkoušení

1. **[Začít s AI chatem](https://github.com/Azure-Samples/get-started-with-ai-chat)** - Základní chat s vašimi daty
2. **[Ukázka Azure Search OpenAI](https://github.com/Azure-Samples/azure-search-openai-demo)** - Pokročilé vzory RAG
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - Scénáře pro maloobchodní podniky

---

## 4. Výzva workshopu

Chcete si ověřit své dovednosti? Vyzkoušejte tyto výzvy:

| Výzva | Popis | Obtížnost |
|:---|:---|:---|
| **1. Scénář s více agenty** | Nasaďte a přizpůsobte řešení pro jiné odvětví (např. zdravotnictví, finance) | ⭐⭐ |
| **2. Vlastní znalostní báze** | Přidejte vlastní datové soubory a vytvořte vlastní vyhledávací index | ⭐⭐⭐ |
| **3. Produkční nasazení** | Nastavte CI/CD pomocí GitHub Actions s využitím `azd pipeline config` | ⭐⭐⭐⭐ |

---

## 5. Podělte se o zpětnou vazbu

Vaše zpětná vazba nám pomáhá tento workshop vylepšovat!

- **GitHub Issues**: [Zveřejněte zpětnou vazbu](https://github.com/microsoft/azd-for-beginners/issues) - označte štítkem `Workshop`
- **Discord**: Připojte se k [Microsoft Foundry Discord](https://aka.ms/foundry/discord) - napište do kanálu `#get-help`
- **Příspěvky**: Pomozte vylepšit workshop odesláním pull requestů!

---

## Děkujeme! 🎉

Děkujeme, že jste dokončili workshop AZD pro vývojáře AI. Doufáme, že vám tato zkušenost poskytla dovednosti a jistotu potřebné k vytváření a nasazování aplikací AI v Azure.

**Pokračujte v tvorbě, pokračujte v učení a vítejte v komunitě vývojářů Azure AI!**

---

| | |
|:---|:---|
| **📚 Domovská stránka kurzu** | [AZD pro začátečníky](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 Dokumentace** | [Dokumentace k Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ Šablony AI** | [Šablony Microsoft Foundry](https://ai.azure.com/templates) |
| **💬 Komunita** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->