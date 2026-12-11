# 7. Sammanfattning och nästa steg

> [!TIP]
> **DE VIKTIGASTE LÄRDOMARNA ÄR**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. Vad du har åstadkommit

Grattis! I den här workshopen har du:

| Modul | Resultat |
|:---|:---|
| **Modul 1** | Upptäckt Azure Developer CLI och valt en AI-mall |
| **Modul 2** | Distribuerat och validerat en komplett AI-agentlösning |
| **Modul 3** | Plockat isär mallen för att förstå dess arkitektur |
| **Modul 4** | Utforskat konfigurationen för `azure.yaml` och livscykelkrokar |
| **Modul 5** | Anpassat mallen för ditt eget scenario |
| **Modul 6** | Säkert tagit bort infrastrukturen och hanterat resurser |

---

## 2. Viktiga begrepp du har lärt dig

### Azure Developer CLI (azd)
- `azd init` - Initiera projekt från mallar
- `azd up` - Etablera och distribuera med ett enda kommando
- `azd env` - Hantera miljövariabler
- `azd down` - Rensa resurser på ett säkert sätt

### AZD-mallens struktur
- `azure.yaml` - Konfigurations- och distributionskrokar
- `infra/` - Infrastruktur som kod med Bicep
- `src/` - Programmets källkod
- `scripts/` - Automatiserings- och installationsskript

### Microsoft Foundry-funktioner
- AI Agent Service för intelligenta assistenter
- File Search och Azure AI Search för kunskapsinhämtning
- Inbyggd spårning, övervakning och utvärdering
- Red teaming för validering av AI-säkerhet

---

## 3. Fortsätt din läranderesa

### Rekommenderade nästa steg

| Väg | Resurs | Tid |
|:---|:---|:---|
| **Slutför kursen** | [AZD for Beginners Curriculum](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | I egen takt |
| **Prova en annan mall** | [Microsoft Foundry Templates](https://ai.azure.com/templates) | 1–2 timmar |
| **Fördjupning** | [Azure Developer CLI Documentation](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | Löpande |
| **Gemenskap** | [Azure Discord](https://aka.ms/foundry/discord) | Gå med i dag! |

### Föreslagna mallar att prova härnäst

1. **[Kom igång med AI-chatt](https://github.com/Azure-Samples/get-started-with-ai-chat)** - Grundläggande chatt med dina data
2. **[Azure Search OpenAI Demo](https://github.com/Azure-Samples/azure-search-openai-demo)** - Avancerade RAG-mönster
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - Scenarier för detaljhandel på företagsnivå

---

## 4. Workshoputmaning

Är du redo att testa dina färdigheter? Prova de här utmaningarna:

| Utmaning | Beskrivning | Svårighetsgrad |
|:---|:---|:---|
| **1. Scenario med flera agenter** | Distribuera och anpassa för en annan bransch (t.ex. sjukvård, finans) | ⭐⭐ |
| **2. Anpassad kunskapsbas** | Lägg till egna datafiler och skapa ett anpassat sökindex | ⭐⭐⭐ |
| **3. Produktionsdistribution** | Konfigurera CI/CD med GitHub Actions med hjälp av `azd pipeline config` | ⭐⭐⭐⭐ |

---

## 5. Dela din feedback

Din feedback hjälper oss att förbättra den här workshopen!

- **GitHub Issues**: [Skicka feedback](https://github.com/microsoft/azd-for-beginners/issues) - tagga med `Workshop`
- **Discord**: Gå med i [Microsoft Foundry Discord](https://aka.ms/foundry/discord) - skriv i `#get-help`
- **Bidrag**: Hjälp till att förbättra workshopen genom att skicka in pull-begäranden!

---

## Tack! 🎉

Tack för att du har slutfört AZD-workshopen för AI-utvecklare. Vi hoppas att den här upplevelsen har gett dig de färdigheter och det självförtroende du behöver för att skapa och distribuera AI-applikationer på Azure.

**Fortsätt skapa, fortsätt lära dig och välkommen till Azure AI-utvecklargemenskapen!**

---

| | |
|:---|:---|
| **📚 Kursens startsida** | [AZD For Beginners](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 Dokumentation** | [Azure Developer CLI Docs](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ AI-mallar** | [Microsoft Foundry Templates](https://ai.azure.com/templates) |
| **💬 Gemenskap** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->