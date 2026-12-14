# Sura ya 2: Uendelezaji unaoanza na AI

**📚 Kozi**: [AZD kwa Wanaoanza](../../README.md) | **⏱️ Muda**: Saa 4-5, ikijumuisha warsha | **⭐ Utata**: Wastani

---

## Muhtasari

Sura hii inalenga kusambaza programu zinazotumia AI kwa kutumia Azure Developer CLI na huduma za Microsoft Foundry. Kuanzia programu rahisi za mazungumzo za AI hadi mawakala mahiri wenye zana.

> **Sasisho la Foundry GA (2026-11-09):** Kifurushi cha `microsoft.foundry` 1.0 sasa kinapatikana [kwa wote](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Tumia `azd >= 1.37.0`; tathmini bado husakinishwa kando. Mchakato wa [mwongozo wa wakala mwenyeji](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) unajumuisha majaribio ya ndani kwa kutumia Agent Inspector na usambazaji wa msimbo wa mbali. Huu ni uhakiki wa nyaraka, si uthibitishaji wa usambazaji wa moja kwa moja; vipengele vya hiari vya onyesho la kuchungulia vina hali zao wenyewe.

> **Ushahidi wa mfano (2026-12-10):** Rekodi ya uthibitishaji ya [azd 1.40.2](../../examples/VALIDATION.md)
> inajumuisha makisio ya ndani ya CLI ya mazungumzo bila nenosiri. Hilo halithibitishi
> mwongozo wa wakala mwenyeji, tathmini, au programu kamili za wakala za RAG ya nje/.

## Malengo ya Kujifunza

Baada ya kukamilisha sura hii, utaweza:
- Kusambaza programu za AI kwa kutumia violezo vilivyotayarishwa awali vya AZD
- Kuelewa muunganisho wa Microsoft Foundry na AZD
- Kusakinisha kifurushi cha GA na kujaribu wakala mwenyeji katika mazingira ya ndani kabla ya kusambaza msimbo wake wa chanzo kwenye Foundry
- Kukagua `azure.yaml`, vipengee vya tathmini na usafishaji wa miradi mipya dhidi ya iliyotumika tena
- Kusanidi na kubinafsisha mawakala wa AI kwa kutumia zana
- Kusambaza programu za RAG (Uzalishaji Ulioboreshwa kwa Urejeshaji) za programu

---

## 📚 Masomo

| # | Somo | Maelezo | Muda |
|---|--------|-------------|------|
| 1 | [Muunganisho wa Microsoft Foundry](microsoft-foundry-integration.md) | Kifurushi cha GA, mtiririko wa kazi wa wakala mwenyeji kutoka mazingira ya ndani hadi wingu, na tathmini | Dakika 60 |
| 2 | [Mwongozo wa Mawakala wa AI](agents.md) | Sambaza mawakala mahiri wenye zana | Dakika 45 |
| 3 | [Usambazaji wa Miundo ya AI](ai-model-deployment.md) | Sambaza na usanidi miundo ya AI | Dakika 30 |
| 4 | [Warsha ya AI](ai-workshop-lab.md) | Mazoezi ya vitendo: Chunguza kiolezo na upange ubadilishaji wake | Saa 2-3 |

---

## 🚀 Anza Haraka

Chagua chaguo moja katika saraka mpya tupu. Herufi ya mwisho `.` huanzisha saraka ya sasa; la sivyo, AZD inaweza kuunda saraka ndogo bila kubadilisha saraka inayotumika kwenye shell yako.

Kwa njia ya **usambazaji wa msimbo wa wakala mwenyeji wa GA**, anza na [mwongozo wa hatua kwa hatua](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Inahitaji AZD 1.37.0+, uv ya sasa, Python 3.13+, ruhusa za Foundry na mgao wa modeli. Violezo kamili vya programu vilivyo hapa chini ni mbadala, si sharti la mwongozo huo.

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

## 🤖 Violezo Maarufu vya AI

| Kiolezo | Maelezo | Huduma |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | Mazungumzo ya RAG yenye marejeleo | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | Wakala wa AI wenye zana | Huduma ya Wakala wa AI |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Mazungumzo ya msingi ya AI | OpenAI + Container Apps |

---

## 💰 Ufahamu wa Gharama

Haya ni makadirio ya mfano, si bei rasmi wala vikomo; matumizi ya modeli, viwango vya/kompyuta vya Search, eneo na vipengele vya hiari vinaweza kuzidi makadirio hayo. Kagua mwongozo wa sasa wa bei wa mfano uliochagua kabla ya kuandaa rasilimali.

| Mazingira | Gharama ya Kila Mwezi Inayokadiriwa |
|-------------|----------------------|
| Uendelezaji | $80-150 |
| Majaribio | $150-300 |
| Uzalishaji | $300-3,500+ |

**Usafishaji:** Kagua `azd down` kabla ya kuthibitisha: kwa mradi mpya wa Foundry ulioundwa, kitafuta kikundi cha rasilimali na kila kitu kilichomo. Kwa mradi wa Foundry uliotumika tena, huacha mradi na rasilimali za wakala zikiwa mahali pake; fuata [mwongozo wa usafishaji wa hatua kwa hatua](microsoft-foundry-integration.md#7-clean-up-deliberately) ili kuondoa kando rasilimali zisizohitajika.

---

## 🔗 Urambazaji

| Mwelekeo | Sura |
|-----------|---------|
| **Iliyotangulia** | [Sura ya 1: Misingi](../chapter-01-foundation/README.md) |
| **Inayofuata** | [Sura ya 3: Usanidi](../chapter-03-configuration/README.md) |
| **Ruka hadi** | [Sura ya 8: Miundo ya Uzalishaji](../chapter-08-production/README.md) |

---

## 📖 Nyenzo Zinazohusiana

- [Utatuzi wa Matatizo ya AI](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [Mbinu Bora za AI katika Mazingira ya Uzalishaji](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->