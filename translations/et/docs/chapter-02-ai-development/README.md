# Peatükk 2: tehisintellektikeskne arendus

**📚 Kursus**: [AZD algajatele](../../README.md) | **⏱Kestus**: 4–5 tundi, sealhulgas töötuba | **⭐ Keerukus**: Keskmine

---

## Ülevaade

Selles peatükis keskendutakse tehisintellektil põhinevate rakenduste juurutamisele Azure Developer CLI ja Microsoft Foundry teenuste abil. Alates lihtsatest tehisintellekti vestlusrakendustest kuni tööriistu kasutavate intelligentsete agentideni.

> **Foundry üldkättesaadavuse uuendus (2026-11-09):** Kogu `microsoft.foundry` 1.0 komplekt on [üldkättesaadav](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Kasuta `azd >= 1.37.0`; hindamised tuleb endiselt eraldi installida. [Majutatud agendi juhend](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) käsitleb kohalikku testimist Agent Inspectoriga ja koodi kaugjuurutamist. See on dokumentatsiooni ülevaatus, mitte juurutuse reaalajas valideerimine; valikulised eelversiooni funktsioonid säilitavad oma staatuse.

## Õpieesmärgid

Selle peatüki läbimise järel oskad:
- Juurutada tehisintellektirakendusi AZD valmismallide abil
- Mõista Microsoft Foundry ja AZD integratsiooni
- Installida üldkättesaadava komplekti ning testida majutatud agenti kohapeal enne selle lähtekoodi Foundrysse juurutamist
- Tutvuda `azure.yaml`hindamisvaradega ning uue ja taaskasutatava projekti puhastamisega
- Konfigureerida ja kohandada tööriistadega tehisintellekti agente
- Juurutada RAG-i (otsinguga täiendatud genereerimise) rakendusi

---

## 📚 Õppetunnid

| # | Õppetund | Kirjeldus | Aeg |
|---|--------|-------------|------|
| 1 | [Microsoft Foundry integratsioon](microsoft-foundry-integration.md) | Üldkättesaadav komplekt, majutatud agendi kohalikust keskkonnast pilve viimise töövoog ja hindamised | 60 min |
| 2 | [Tehisintellekti agentide juhend](agents.md) | Juuruta tööriistadega intelligentseid agente | 45 min |
| 3 | [Tehisintellekti mudeli juurutamine](ai-model-deployment.md) | Juuruta ja konfigureeri tehisintellekti mudeleid | 30 min |
| 4 | [Tehisintellekti töötuba](ai-workshop-lab.md) | Praktiline töö: uuri malli ja kavanda selle teisendamist | 2–3 tundi |

---

## 🚀 Kiiralustus

Vali uues tühjas kataloogis üks võimalus. Lõpus olev `.` initsialiseerib praeguse kataloogi; muul juhul saab AZD luua alamkataloogi, muutmata sinu kesta praegust töökataloogi.

Selle jaoks, et kasutada **üldkättesaadava majutatud agendi koodi juurutamise töövoogu**, alusta [juhendatud läbikäigust](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Selleks on vaja AZD versiooni 1.37.0 või uuemat, ajakohast uvi, Pythonit 3.13 või uuemat, Foundry õigusi ja mudeli kvooti. Allolevad täielikud rakendusemallid on alternatiivid, mitte selle juhendi eeltingimused.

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

## 🤖 Esiletõstetud tehisintellektimallid

| Mall | Kirjeldus | Teenused |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG-vestlus viidetega | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | Tööriistadega tehisintellekti agent | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Lihtne tehisintellekti vestlus | OpenAI + Container Apps |

---

## 💰 Kuludega arvestamine

Need on näitlikud vahemikud, mitte hinnapakkumised ega ülempiirid; mudeli kasutus, Searchi/arvutusressursside SKU-d, piirkond ja valikulised funktsioonid võivad kulusid suurendada. Enne ressursside loomist vaata üle valitud näidise kehtivad hinnastamisjuhised.

| Keskkond | Hinnanguline kuukulu |
|-------------|----------------------|
| Arendus | $80-150 |
| Testkeskkond | $150-300 |
| Tootmiskeskkond | $300-3,500+ |

**Puhastamine:** Vaata üle `azd down` enne kinnitamist: äsja loodud Foundry projekti korral kustutab see ressursirühma ja kõik selle ressursid. Taaskasutatava Foundry projekti korral jätab see projekti ja agendi ressursid alles; järgi [juhendis toodud puhastamisjuhiseid](microsoft-foundry-integration.md#7-clean-up-deliberately) soovimatute ressursside eraldi eemaldamiseks.

---

## 🔗 Navigeerimine

| Suund | Peatükk |
|-----------|---------|
| **Eelmine** | [Peatükk 1: Alused](../chapter-01-foundation/README.md) |
| **Järgmine** | [Peatükk 3: Konfigureerimine](../chapter-03-configuration/README.md) |
| **Jäta vahele** | [Peatükk 8: Tootmismustrid](../chapter-08-production/README.md) |

---

## 📖 Seotud materjalid

- [Tehisintellekti tõrkeotsing](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [Tehisintellekti kasutamise head tavad tootmiskeskkonnas](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->