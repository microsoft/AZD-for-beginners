# 2 skyrius: AI-pirmoji plėtra

**📚 Kursas**: [AZD pradedantiesiems](../../README.md) | **⏱️ Trukmė**: 4-5 valandos įskaitant seminarą | **⭐ Sudėtingumas**: Vidutinis

---

## Apžvalga

Šis skyrius skirtas diegti AI pagrindu veikiančias programas naudojant Azure Developer CLI ir Microsoft Foundry paslaugas. Nuo paprastų AI pokalbių programėlių iki intelektualių agentų su įrankiais.

> **Foundry GA atnaujinimas (2026-11-09):** „`microsoft.foundry` 1.0“ paketas yra [plačiai prieinamas](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Naudokite `azd >= 1.37.0`; vertinimai išlieka atskira diegimo dalimi. [Hostingomo agento vedlys](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) apima vietinį Agent Inspector testavimą ir nuotolinį kodo diegimą. Tai dokumentacijos apžvalga, o ne tiesioginis diegimo patvirtinimas; pasirenkamos peržiūros funkcijos išsaugo savo būseną.

## Mokymosi tikslai

Užbaigę šį skyrių, jūs:
- Diegsite DI programėles naudodami iš anksto sukurtus AZD šablonus
- Suprasite Microsoft Foundry integraciją su AZD
- Įdiegsite GA paketą ir išbandysite talpinamą agentą vietoje prieš diegiant jo šaltinį Foundry aplinkoje
- Peržvelgsite `azure.yaml`, vertinimo priemones ir projektų valymą naujo prieš pakartotinai naudojamą
- Konfigūruosite ir pritaikysite DI agentus su įrankiais
- Diegsite RAG (Retrieval-Augmented Generation) programėles

---

## 📚 Pamokos

| # | Pamoka | Aprašymas | Trukmė |
|---|--------|-------------|------|
| 1 | [Microsoft Foundry integracija](microsoft-foundry-integration.md) | GA paketas, vietinis ir debesų paslaugų agentų srautas bei vertinimai | 60 min |
| 2 | [DI agentų vadovas](agents.md) | Išdėstykite išmanius agentus su įrankiais | 45 min |
| 3 | [DI modelio diegimas](ai-model-deployment.md) | Diegti ir konfigūruoti DI modelius | 30 min |
| 4 | [DI dirbtuvės laboratorija](ai-workshop-lab.md) | Praktika: Išnagrinėkite šabloną ir suplanuokite konversiją | 2-3 valandos |

---

## 🚀 Greitas pradėjimas

Pasirinkite vieną variantą naujame tuščiame kataloge. Sekantis `.` inicializuoja esamą katalogą; kitu atveju AZD gali sukurti poaplankį nekeisdamas jūsų apvalkalo darbinio katalogo.

Dėl **GA talpinamo agento kodo diegimo kelio** pradėkite nuo [gido vedamo žingsnio](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Tam reikalingas AZD 1.37.0+, dabartinis uv, Python 3.13+, Foundry leidimai ir modelio kvota. Toliau pateikti pilni programos šablonai yra alternatyvos, o ne prielaidos tam gidui.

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

## 🤖 Rekomenduojami AI šablonai

| Šablonas | Aprašymas | Paslaugos |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG pokalbis su nuorodomis | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | AI agentas su įrankiais | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Pagrindinis AI pokalbis | OpenAI + Container Apps |

---

## 💰 Sąnaudų suvokimas

Tai iliustraciniai intervalai, ne kainos ar ribos; modelio srautas, Search/compute SKU, regionas ir papildomos funkcijos gali viršyti juos. Prieš pradėdami patikrinkite pasirinktos pavyzdinės versijos dabartines kainų gaires.

| Aplinka | Numatomos mėnesinės sąnaudos |
|-------------|----------------------|
| Vystymas | 80–150 $ |
| Testavimas | 150–300 $ |
| Gamyba | 300–3 500+ $ |

**Valymas:** Prieš patvirtindami peržiūrėkite `azd down`: naujai sukurtam Foundry projektui ši komanda ištrina išteklių grupę ir viską joje. Pakartotinai naudojamam Foundry projektui ji palieka projektą ir agentų išteklius vietoje; norėdami atskirai pašalinti nepageidaujamus išteklius, vadovaukitės [valymo gairėmis](microsoft-foundry-integration.md#7-clean-up-deliberately).

---

## 🔗 Navigacija

| Kryptis | Skyrius |
|-----------|---------|
| **Ankstesnis** | [1 skyrius: Pagrindai](../chapter-01-foundation/README.md) |
| **Kitas** | [3 skyrius: Konfigūracija](../chapter-03-configuration/README.md) |
| **Praleisti iki** | [8 skyrius: Gamybos modeliai](../chapter-08-production/README.md) |

---

## 📖 Susiję ištekliai

- [DI trikčių šalinimas](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [Gamybos DI praktikos](../chapter-08-production/production-ai-practices.md)
- [Programų įžvalgos](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->