# Kapitel 2: AI-first-utveckling

**📚 Kurs**: [AZD för nybörjare](../../README.md) | **⏱️ Varaktighet**: 4–5 timmar inklusive workshoppen | **⭐ Komplexitet**: Medel

---

## Översikt

I det här kapitlet går vi igenom hur du distribuerar AI-drivna program med Azure Developer CLI och Microsoft Foundry-tjänster. Från enkla AI-chattappar till intelligenta agenter med verktyg.

> **Foundry GA-uppdatering (2026-11-09):** Det `microsoft.foundry` 1.0-paketet är [allmänt tillgängligt](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Använd `azd >= 1.37.0`; utvärderingar kräver fortfarande en separat installation. Den [genomgången av koddistribution för värdbaserade agenter](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) omfattar lokal testning med Agent Inspector och fjärrdistribution av kod. Det här är en dokumentationsgranskning, inte en validering av en live-distribution; valfria förhandsversionsfunktioner har fortsatt sin egen status.

> **Exempel på verifiering (2026-12-10):** En [valideringspost för azd 1.40.2](../../examples/VALIDATION.md)
> omfattar lösenordslös inferens med lokal chatt via CLI. Det validerar inte
> genomgången av värdbaserade agenter, utvärderingar eller fullständiga externa RAG-/agentapplikationer.

## Lärandemål

När du har slutfört det här kapitlet kan du:
- Distribuera AI-applikationer med färdiga AZD-mallar
- Förstå integrationen mellan Microsoft Foundry och AZD
- Installera GA-paketet och testa en värdbaserad agent lokalt innan du distribuerar dess källkod till Foundry
- Granska `azure.yaml`, utvärderingstillgångar och rensning av nya respektive återanvända projekt
- Konfigurera och anpassa AI-agenter med verktyg
- Distribuera (RAG (hämtförstärkt generering)) applikationer

---

## 📚 Lektioner

| # | Lektion | Beskrivning | Tid |
|---|--------|-------------|------|
| 1 | [Microsoft Foundry-integration](microsoft-foundry-integration.md) | GA-paket, arbetsflöde från lokal testning av värdbaserade agenter till molnet samt utvärderingar | 60 min |
| 2 | [Guide till AI-agenter](agents.md) | Distribuera intelligenta agenter med verktyg | 45 min |
| 3 | [Distribution av AI-modeller](ai-model-deployment.md) | Distribuera och konfigurera AI-modeller | 30 min |
| 4 | [Praktisk AI-workshop](ai-workshop-lab.md) | Praktiskt: Utforska en mall och planera din konvertering | 2–3 timmar |

---

## 🚀 Snabbstart

Välj ett alternativ i en ny, tom katalog. Det avslutande `.` initierar den aktuella katalogen; annars kan AZD skapa en underkatalog utan att ändra skalets arbetskatalog.

För **GA-flödet för koddistribution av värdbaserade agenter**, börja med den [stegvisa genomgången](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Det krävs AZD 1.37.0+, en aktuell version av uv, Python 3.13+, Foundry-behörigheter och modellkvot. De fullständiga applikationsmallarna nedan är alternativ, inte förutsättningar för genomgången.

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

## 🤖 Utvalda AI-mallar

| Mall | Beskrivning | Tjänster |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG-chatt med källhänvisningar | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | AI-agent med verktyg | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Enkel AI-chatt | OpenAI + Container Apps |

---

## 💰 Kostnadsmedvetenhet

Det här är ungefärliga intervall, inte offerter eller pristak; modelltrafik, Search-/beräknings-SKU:er, region och valfria funktioner kan överskrida dem. Läs den aktuella prisinformationen för det exempel du valt innan du etablerar resurser.

| Miljö | Uppskattad månadskostnad |
|-------------|----------------------|
| Utveckling | $80-150 |
| Testmiljö | $150-300 |
| Produktion | $300-3,500+ |

**Rensning:** Granska `azd down` innan du bekräftar: om du har skapat ett nytt Foundry-projekt tas resursgruppen och allt i den bort. Om du återanvänder ett Foundry-projekt lämnas projektet och agentresurserna kvar; följ [vägledning om rensning i genomgången](microsoft-foundry-integration.md#7-clean-up-deliberately) för att ta bort oönskade resurser separat.

---

## 🔗 Navigering

| Riktning | Kapitel |
|-----------|---------|
| **Föregående** | [Kapitel 1: Grunderna](../chapter-01-foundation/README.md) |
| **Nästa** | [Kapitel 3: Konfiguration](../chapter-03-configuration/README.md) |
| **Hoppa till** | [Kapitel 8: Produktionsmönster](../chapter-08-production/README.md) |

---

## 📖 Relaterade resurser

- [Felsökning av AI](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [Bästa praxis för AI i produktion](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->