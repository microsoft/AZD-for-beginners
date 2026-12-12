# Sura ya 5: Suluhisho za AI za Mawakala Wengi

**📚 Kozi**: [AZD For Beginners](../../README.md) | **⏱Muda**: saa 2–3 | **⭐ Utata**: Ya juu

---

## Muhtasari

Sura hii inashughulikia mifumo ya hali ya juu ya usanifu wa mawakala wengi, uratibu wa mawakala na kazi ya usanifu inayohitajika kwa ajili ya uwekaji wa mifumo katika uzalishaji.

> **Wigo wa mapitio:** Mwongozo wa amri za sura ulipitiwa kulingana na `azd 1.37.2`
> mwezi Novemba. Uthibitishaji wa sampuli ya [Desemba](../../examples/VALIDATION.md)
> hutumia `azd 1.40.2`; miito ya modeli ya rejareja haithibitishi kuwa kuna programu ya mawakala wengi inayofanya kazi.

## Malengo ya Kujifunza

Baada ya kukamilisha sura hii, utaweza:
- Kuelewa mifumo ya usanifu wa mawakala wengi
- Kuweka mifumo ya mawakala wa AI wanaoratibiwa
- Kutekeleza mawasiliano kati ya mawakala
- Kutambua mahitaji ya utekelezaji na uendeshaji kabla ya kupeleka mfumo katika uzalishaji

---

## 📚 Masomo

| # | Somo | Maelezo | Muda |
|---|--------|-------------|------|
| 1 | [Misingi ya Mawakala Wengi](multi-agent-basics.md) | Jaribio la vitendo: peleka programu ya mawakala wengi inayofanya kazi ukitumia `azd up` | dakika 45 |
| 2 | [Mifumo ya Uratibu](../chapter-06-pre-deployment/coordination-patterns.md) | Mikakati ya kuratibu mawakala (inaendelea katika Sura ya 6) | dakika 30 |
| 3 | [Uwekaji kwa kutumia Kiolezo cha ARM](../../examples/retail-multiagent-arm-template/README.md) | Mfumo wa msingi wa miundombinu na ukaguzi wa modeli sanisi; hakuna programu ya wakala | Hutegemea mpango |

> **Anza na Somo la 1.** Hili ndilo somo pekee katika sura hii linalotoa mazoezi kamili ya vitendo na linaloweza kupelekwa. Somo la 2 linaendelea katika Sura ya 6 (linashirikiwa na upangaji wa kabla ya uwekaji), na [Suluhisho la Mawakala Wengi la Rejareja](../../examples/retail-scenario.md) ni mwongozo wa usanifu—marejeleo ya muundo, si kiolezo cha kutekeleza kwa amri moja.

---

## 🚀 Anza Haraka

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **Ni mbinu ipi?** Tumia `azd init --template` ili uanze na sampuli inayofanya kazi. Tumia `azd ai agent init` kwa njia ya maingiliano, au `azd ai agent init --template <path-to-azure.yaml>` ili kutumia mradi wa sasa wa mawakala. Tazama [Marejeleo ya AZD AI CLI](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) kwa mahitaji ya toleo na uhamishaji wa tathmini.

Tekeleza njia hizi mbadala katika folda tofauti zilizo tupu. Mchakato wa Foundry wa GA unahitaji `azd >= 1.37.0`; mtiririko wake wa maingiliano hautengenezi bomba maalum la Service Bus katika somo la uratibu. Kwa majaribio ya ndani, uwekaji wa msimbo na usafishaji wa miradi mipya dhidi ya iliyotumika tena, fuata [mwongozo wa wakala unaopangishwa](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Usanifu wa Mawakala Wengi

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Suluhisho Lililoangaziwa: Mawakala Wengi wa Rejareja

Suluhisho la [Mawakala Wengi la Rejareja](../../examples/retail-scenario.md) linapendekeza
usanifu ufuatao; mawakala hawa hawajatekelezwa na
kontena zake za mfano:

- **Wakala wa Mteja**: Hushughulikia mwingiliano na mapendeleo ya watumiaji
- **Wakala wa Orodha ya Bidhaa**: Husimamia hesabu ya bidhaa na uchakataji wa maagizo
- **Mratibu**: Huratibu mawasiliano kati ya mawakala
- **Kumbukumbu ya Pamoja**: Usimamizi wa muktadha kati ya mawakala

### Huduma Zinazotumika

| Huduma | Madhumuni |
|---------|---------|
| Miundo ya Microsoft Foundry | Uelewa wa lugha |
| Azure AI Search | Katalogi ya bidhaa |
| Cosmos DB | Hali na kumbukumbu za mawakala |
| Container Apps | Upangishaji wa mawakala |
| Application Insights | Ufuatiliaji |

---

## 🔗 Urambazaji

| Mwelekeo | Sura |
|-----------|---------|
| **Iliyotangulia** | [Sura ya 4: Miundombinu](../chapter-04-infrastructure/README.md) |
| **Inayofuata** | [Sura ya 6: Kabla ya Uwekaji](../chapter-06-pre-deployment/README.md) |

---

## 📖 Nyenzo Zinazohusiana

- [Mwongozo wa Mawakala wa AI](../chapter-02-ai-development/agents.md)
- [Mbinu za AI za Uzalishaji](../chapter-08-production/production-ai-practices.md)
- [Utatuzi wa Matatizo ya AI](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->