# 7. Povzetek in naslednji koraki

> [!TIP]
> **KLJUČNA SPOROČILA SO**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. Kaj ste dosegli

Čestitamo! V tej delavnici ste uspešno:

| Modul | Dosežek |
|:---|:---|
| **Modul 1** | Spoznali Azure Developer CLI in izbrali predlogo za UI |
| **Modul 2** | Namestili in preverili celovito rešitev z agenti UI |
| **Modul 3** | Razčlenili predlogo, da bi razumeli njeno arhitekturo |
| **Modul 4** | Raziskali `azure.yaml` konfiguracijo in kavlje življenjskega cikla |
| **Modul 5** | Prilagodili predlogo za svoj primer uporabe |
| **Modul 6** | Varno odstranili infrastrukturo in upravljali vire |

---

## 2. Ključni osvojeni koncepti

### Azure Developer CLI (azd)
- `azd init` - Inicializirajte projekte iz predlog
- `azd up` - Zagotovite vire in izvedite uvedbo z enim ukazom
- `azd env` - Upravljajte spremenljivke okolja
- `azd down` - Varno počistite vire

### Struktura predloge AZD
- `azure.yaml` - Kavlji za konfiguracijo in uvedbo
- `infra/` - Infrastruktura kot koda v Bicepu
- `src/` - Izvorna koda aplikacije
- `scripts/` - Skripti za avtomatizacijo in nastavitev

### Zmogljivosti Microsoft Foundry
- Storitev AI Agent za inteligentne pomočnike
- File Search in Azure AI Search za pridobivanje znanja
- Vgrajeno sledenje, spremljanje in vrednotenje
- Red teaming za preverjanje varnosti UI

---

## 3. Nadaljujte svojo učno pot

### Priporočeni naslednji koraki

| Pot | Vir | Čas |
|:---|:---|:---|
| **Zaključi tečaj** | [Učni načrt AZD za začetnike](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | V svojem tempu |
| **Preizkusi drugo predlogo** | [Predloge Microsoft Foundry](https://ai.azure.com/templates) | 1–2 uri |
| **Poglobljen pregled** | [Dokumentacija Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | V teku |
| **Skupnost** | [Azure Discord](https://aka.ms/foundry/discord) | Pridružite se še danes! |

### Predlagane predloge za naslednji preizkus

1. **[Začnite s klepetom UI](https://github.com/Azure-Samples/get-started-with-ai-chat)** - Osnovni klepet z vašimi podatki
2. **[Predstavitev Azure Search OpenAI](https://github.com/Azure-Samples/azure-search-openai-demo)** - Napredni vzorci RAG
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - Maloprodajni scenariji za podjetja

---

## 4. Izziv delavnice

Ste pripravljeni preizkusiti svoje znanje? Poskusite te izzive:

| Izziv | Opis | Zahtevnost |
|:---|:---|:---|
| **1. Scenarij z več agenti** | Namestite in prilagodite za drugo panogo (npr. zdravstvo, finance) | ⭐⭐ |
| **2. Zbirka znanja po meri** | Dodajte svoje podatkovne datoteke in ustvarite iskalni indeks po meri | ⭐⭐⭐ |
| **3. Uvedba v produkcijo** | Nastavite CI/CD z GitHub Actions z uporabo `azd pipeline config` | ⭐⭐⭐⭐ |

---

## 5. Delite svoje povratne informacije

Vaše povratne informacije nam pomagajo izboljšati to delavnico!

- **Težave GitHub**: [Objavite povratne informacije](https://github.com/microsoft/azd-for-beginners/issues) - označite z `Workshop`
- **Discord**: Pridružite se [Discordu Microsoft Foundry](https://aka.ms/foundry/discord) - objavite v `#get-help`
- **Prispevki**: Pomagajte izboljšati delavnico tako, da pošljete zahteve za združitev!

---

## Hvala! 🎉

Hvala, ker ste opravili delavnico AZD za razvijalce UI. Upamo, da vam je ta izkušnja dala znanje in samozavest za ustvarjanje in uvajanje aplikacij UI v Azure.

**Še naprej ustvarjajte in se učite ter dobrodošli v skupnosti razvijalcev UI v Azure!**

---

| | |
|:---|:---|
| **📚 Domača stran tečaja** | [AZD za začetnike](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 Dokumentacija** | [Dokumentacija Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ Predloge UI** | [Predloge Microsoft Foundry](https://ai.azure.com/templates) |
| **💬 Skupnost** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->