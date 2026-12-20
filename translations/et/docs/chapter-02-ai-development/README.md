# Peatükk 2: tehisintellektikeskne arendus

**📚 Kursus**: [AZD algajatele](../../README.md) | **⏱️ Kestus**: 4–5 tundi koos töötoaga | **⭐ Keerukus**: Kesktase

---

## Ülevaade

Selles peatükis keskendutakse tehisintellektil põhinevate rakenduste juurutamisele Azure Developer CLI ja Microsoft Foundry teenuste abil. Alustame lihtsatest tehisintellekti vestlusrakendustest ja jõuame tööriistu kasutavate nutikate agentideni.

> **Foundry üldkättesaadavuse uuendus (2026-11-09):** Pakett `microsoft.foundry` 1.0 on [üldiselt saadaval](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Kasutage `azd >= 1.37.0`; hindamiste jaoks tuleb see endiselt eraldi installida. [Majutatud agendi juhend](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) käsitleb kohalikku testimist Agent Inspectoriga ja koodi juurutamist kaugkeskkonda. See on dokumentatsiooni ülevaatus, mitte aktiivse juurutuse valideerimine; valikulised eelvaatefunktsioonid säilitavad oma oleku.

> **Näidistõendid (2026-12-10):** Kirje [azd 1.40.2 valideerimise kirje](../../examples/VALIDATION.md)
> sisaldab paroolivaba vestlusrakenduse kohalikku järeldamist CLI kaudu. See ei valideeri
> majutatud agendi juhendit, hindamisi ega täielikke välise RAG-iga/agendirakendusi.

## Õpieesmärgid

Selle peatüki läbimise järel oskate:
- Juurutada tehisintellekti rakendusi AZD valmismallide abil
- Mõista Microsoft Foundry ja AZD integratsiooni
- Installida üldkättesaadava paketi ning testida majutatud agenti kohapeal enne selle lähtekoodi Foundrysse juurutamist
- Vaadata üle `azure.yaml`, hindamisvarad ning uue ja taaskasutatava projekti puhastamine
- Konfigureerida ja kohandada tööriistadega tehisintellekti agente
- Juurutada RAG-i (otsinguga täiendatud genereerimise) rakendusi

---

## 📚 Õppetunnid

| # | Õppetund | Kirjeldus | Aeg |
|---|--------|-------------|------|
| 1 | [Microsoft Foundry integratsioon](microsoft-foundry-integration.md) | Üldkättesaadav pakett, majutatud agendi kohalikust keskkonnast pilve viimise töövoog ja hindamised | 60 min |
| 2 | [Tehisintellekti agentide juhend](agents.md) | Juurutage tööriistadega nutikaid agente | 45 min |
| 3 | [Tehisintellekti mudeli juurutamine](ai-model-deployment.md) | Juurutage ja konfigureerige tehisintellekti mudeleid | 30 min |
| 4 | [Tehisintellekti töötuba](ai-workshop-lab.md) | Praktiline töö: tutvuge malliga ja kavandage selle teisendamine | 2–3 tundi |

---

## 🚀 Kiirstart

Valige uues tühjas kataloogis üks võimalus. Lõppu lisatav `.` initsialiseerib praeguse kataloogi; vastasel juhul võib AZD luua alamkataloogi, muutmata teie kesta töökataloogi.

Üldkättesaadava **majutatud agendi koodi juurutamise töövoo**, jaoks alustage [juhendatud läbivaatusest](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Selleks on vaja AZD versiooni 1.37.0 või uuemat, ajakohast uv-d, Python 3.13 või uuemat, Foundry õigusi ja mudelikvooti. Alltoodud täielikud rakendusmallid on alternatiivid, mitte selle juhendi eeldused.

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

## 🤖 Esiletõstetud tehisintellekti mallid

| Mall | Kirjeldus | Teenused |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG-vestlus viidetega | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | Tööriistadega tehisintellekti agent | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Lihtne tehisintellekti vestlus | OpenAI + Container Apps |

---

## 💰 Kuludega arvestamine

Need on näitlikud vahemikud, mitte hinnapakkumised ega ülempiirid; mudeli kasutusmaht, Searchi/arvutusressursi SKU-d, piirkond ja valikulised funktsioonid võivad kulusid suurendada. Enne ressursside loomist vaadake valitud näite ajakohaseid hinnastamisjuhiseid.

| Keskkond | Eeldatav kuukulu |
|-------------|----------------------|
| Arendus | $80-150 |
| Testkeskkond | $150-300 |
| Tootmiskeskkond | $300-3,500+ |

**Puhastamine:** Vaadake enne kinnitamist üle `azd down` : vastloodud Foundry projekti puhul kustutab see ressursirühma ja kõik selles sisalduva. Taaskasutatava Foundry projekti puhul jätab see projekti ja agendi ressursid alles; soovimatute ressursside eraldi eemaldamiseks järgige [läbivaatuse puhastamisjuhiseid](microsoft-foundry-integration.md#7-clean-up-deliberately) .

---

## 🔗 Navigeerimine

| Suund | Peatükk |
|-----------|---------|
| **Eelmine** | [Peatükk 1: alused](../chapter-01-foundation/README.md) |
| **Järgmine** | [Peatükk 3: konfigureerimine](../chapter-03-configuration/README.md) |
| **Jäta vahele ja mine** | [Peatükk 8: tootmismustrid](../chapter-08-production/README.md) |

---

## 📖 Seotud ressursid

- [Tehisintellekti tõrkeotsing](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [Tehisintellekti tootmiskasutuse head tavad](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->