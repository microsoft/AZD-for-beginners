# 2 skyrius: kūrimas pirmiausia pasitelkiant DI

**📚 Kursas**: [AZD pradedantiesiems](../../README.md) | **⏱️ Trukmė**: 4–5 valandos, įskaitant praktinį užsiėmimą | **⭐ Sudėtingumas**: Vidutinis

---

## Apžvalga

Šiame skyriuje daugiausia dėmesio skiriama DI pagrįstų programų diegimui naudojant Azure Developer CLI ir Microsoft Foundry paslaugas. Nuo paprastų DI pokalbių programų iki išmaniųjų agentų su įrankiais.

> **Foundry GA atnaujinimas (2026-11-09):** Šis `microsoft.foundry` 1.0 paketas yra [visuotinai prieinamas](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Naudokite `azd >= 1.37.0`; vertinimai ir toliau diegiami atskirai. [priglobto agento nuosekli instrukcija](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) apima vietinį testavimą naudojant Agent Inspector ir nuotolinį kodo diegimą. Tai dokumentacijos peržiūra, o ne veikiančio diegimo patvirtinimas; pasirenkamų peržiūros funkcijų būsena išlieka atskira.

> **Pavyzdį pagrindžiantys duomenys (2026-12-10):** Įraše apie [azd 1.40.2 patvirtinimą](../../examples/VALIDATION.md)
> aprašytas vietinis pokalbių CLI išvadų vykdymas be slaptažodžio. Tai nepatvirtina
> priglobto agento nuoseklios instrukcijos, vertinimų ar visų išorinių RAG/agentų programų.

## Mokymosi tikslai

Baigę šį skyrių, galėsite:
- Diegti DI programas naudodami iš anksto paruoštus AZD šablonus
- Suprasti Microsoft Foundry integraciją su AZD
- Įdiegti GA paketą ir išbandyti priglobtą agentą vietoje prieš diegiant jo išeities kodą į Foundry
- Peržiūrėti `azure.yaml`, vertinimo išteklius ir naujo arba pakartotinai naudojamo projekto išvalymą
- Konfigūruoti ir tinkinti DI agentus su įrankiais
- Diegti RAG (paieška papildytos generacijos) programas

---

## 📚 Pamokos

| # | Pamoka | Aprašymas | Trukmė |
|---|--------|-------------|------|
| 1 | [Microsoft Foundry integracija](microsoft-foundry-integration.md) | GA paketas, priglobto agento vietinio ir debesijos darbo eiga bei vertinimai | 60 min. |
| 2 | [DI agentų vadovas](agents.md) | Diekite išmaniuosius agentus su įrankiais | 45 min. |
| 3 | [DI modelio diegimas](ai-model-deployment.md) | Diekite ir konfigūruokite DI modelius | 30 min. |
| 4 | [DI praktinis užsiėmimas](ai-workshop-lab.md) | Praktinė veikla: išnagrinėkite šabloną ir suplanuokite jo pritaikymą | 2–3 valandos |

---

## 🚀 Greita pradžia

Naujame tuščiame kataloge pasirinkite vieną parinktį. Pabaigoje esanti `.` inicijuoja dabartinį katalogą; kitu atveju AZD gali sukurti pakatalogį, nepakeisdama jūsų apvalkalo darbinio katalogo.

Jei norite naudoti **GA priglobto agento kodo diegimo būdą**, pradėkite nuo [nuoseklios instrukcijos](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Reikalinga AZD 1.37.0 arba naujesnė versija, naujausia uv versija, Python 3.13 arba naujesnė versija, Foundry teisės ir modelio kvota. Toliau pateikti išsamūs programų šablonai yra alternatyvos, o ne būtinos šios instrukcijos sąlygos.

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

## 🤖 Rekomenduojami DI šablonai

| Šablonas | Aprašymas | Paslaugos |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG pokalbiai su citatomis | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | DI agentas su įrankiais | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Paprastas DI pokalbis | OpenAI + Container Apps |

---

## 💰 Išlaidų įvertinimas

Tai tik orientaciniai intervalai, o ne pasiūlymai ar viršutinės ribos; modelio srautas, Search/skaičiavimo SKU, regionas ir pasirinktinės funkcijos gali lemti didesnes išlaidas. Prieš parengdami išteklius, peržiūrėkite aktualias pasirinkto pavyzdžio kainodaros rekomendacijas.

| Aplinka | Numatomos mėnesio išlaidos |
|-------------|----------------------|
| Kūrimas | $80-150 |
| Parengiamoji aplinka | $150-300 |
| Gamybinė aplinka | $300-3,500+ |

**Išvalymas:** Prieš patvirtindami peržiūrėkite `azd down` : jei kuriamas naujas Foundry projektas, bus panaikinta išteklių grupė ir viskas, kas joje yra. Jei naudojamas jau esantis Foundry projektas, projektas ir agento ištekliai paliekami; norėdami atskirai pašalinti nepageidaujamus išteklius, vadovaukitės [nuoseklios instrukcijos išvalymo rekomendacijomis](microsoft-foundry-integration.md#7-clean-up-deliberately) .

---

## 🔗 Navigacija

| Kryptis | Skyrius |
|-----------|---------|
| **Ankstesnis** | [1 skyrius: pagrindai](../chapter-01-foundation/README.md) |
| **Kitas** | [3 skyrius: konfigūravimas](../chapter-03-configuration/README.md) |
| **Pereiti į** | [8 skyrius: gamybos šablonai](../chapter-08-production/README.md) |

---

## 📖 Susiję ištekliai

- [DI trikčių šalinimas](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [DI taikymo praktika gamyboje](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->