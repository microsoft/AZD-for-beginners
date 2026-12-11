# 7. Zaključak i sljedeći koraci

> [!TIP]
> **GLAVNE PORUKE KOJE TREBA ZAPAMTITI**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. Što ste postigli

Čestitamo! Na ovoj ste radionici uspješno:

| Modul | Postignuće |
|:---|:---|
| **Modul 1** | Upoznali Azure Developer CLI i odabrali AI predložak |
| **Modul 2** | Implementirali i provjerili cjelovito rješenje s AI agentima |
| **Modul 3** | Raščlanili predložak da biste razumjeli njegovu arhitekturu |
| **Modul 4** | Istražili `azure.yaml` konfiguraciju i kuke životnog ciklusa |
| **Modul 5** | Prilagodili predložak vlastitom scenariju |
| **Modul 6** | Sigurno uklonili infrastrukturu i upravljali resursima |

---

## 2. Usvojeni ključni koncepti

### Azure Developer CLI (azd)
- `azd init` - Inicijalizacija projekata iz predložaka
- `azd up` - Dodjela resursa i implementacija jednom naredbom
- `azd env` - Upravljanje varijablama okruženja
- `azd down` - Sigurno čišćenje resursa

### Struktura AZD predloška
- `azure.yaml` - Kuke za konfiguraciju i implementaciju
- `infra/` - Infrastruktura kao kod pomoću Bicepa
- `src/` - Izvorni kod aplikacije
- `scripts/` - Skripte za automatizaciju i postavljanje

### Mogućnosti servisa Microsoft Foundry
- AI Agent Service za inteligentne asistente
- File Search i Azure AI Search za dohvaćanje znanja
- Ugrađeno praćenje, nadzor i vrednovanje
- Red teaming za provjeru sigurnosti umjetne inteligencije

---

## 3. Nastavite svoj put učenja

### Preporučeni sljedeći koraci

| Put | Resurs | Vrijeme |
|:---|:---|:---|
| **Završite tečaj** | [Nastavni plan AZD for Beginners](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | Vlastitim tempom |
| **Isprobajte drugi predložak** | [Predlošci Microsoft Foundry](https://ai.azure.com/templates) | 1–2 sata |
| **Detaljno istraživanje** | [Dokumentacija za Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | Kontinuirano |
| **Zajednica** | [Azure Discord](https://aka.ms/foundry/discord) | Pridružite se već danas! |

### Predloženi predlošci za sljedeće isprobavanje

1. **[Započnite s AI čavrljanjem](https://github.com/Azure-Samples/get-started-with-ai-chat)** - Osnovno čavrljanje s vašim podacima
2. **[Azure Search OpenAI Demo](https://github.com/Azure-Samples/azure-search-openai-demo)** - Napredni obrasci RAG-a
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - Maloprodajni scenariji za poduzeća

---

## 4. Radionički izazov

Jeste li spremni iskušati svoje vještine? Isprobajte ove izazove:

| Izazov | Opis | Težina |
|:---|:---|:---|
| **1. Scenarij s više agenata** | Implementirajte i prilagodite za drugu industriju (npr. zdravstvo, financije) | ⭐⭐ |
| **2. Prilagođena baza znanja** | Dodajte vlastite podatkovne datoteke i izradite prilagođeni indeks pretraživanja | ⭐⭐⭐ |
| **3. Produkcijska implementacija** | Postavite CI/CD pomoću GitHub Actions uz `azd pipeline config` | ⭐⭐⭐⭐ |

---

## 5. Podijelite svoje povratne informacije

Vaše nam povratne informacije pomažu poboljšati ovu radionicu!

- **GitHub Issues**: [Objavite povratne informacije](https://github.com/microsoft/azd-for-beginners/issues) - označite s `Workshop`
- **Discord**: Pridružite se [Microsoft Foundry Discordu](https://aka.ms/foundry/discord) - objavite u `#get-help`
- **Doprinosi**: Pomozite poboljšati radionicu slanjem zahtjeva za povlačenje!

---

## Hvala! 🎉

Hvala vam što ste završili radionicu AZD for AI Developers. Nadamo se da vam je ovo iskustvo pružilo vještine i samopouzdanje za izradu i implementaciju AI aplikacija na platformi Azure.

**Nastavite graditi, nastavite učiti i dobro došli u zajednicu razvojnih inženjera za Azure AI!**

---

| | |
|:---|:---|
| **📚 Početna stranica tečaja** | [AZD za početnike](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 Dokumentacija** | [Dokumentacija za Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ AI predlošci** | [Predlošci Microsoft Foundry](https://ai.azure.com/templates) |
| **💬 Zajednica** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->