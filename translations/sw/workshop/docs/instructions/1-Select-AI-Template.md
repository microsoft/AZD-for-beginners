# 1. Chagua Kiolezo

> [!TIP]
> **Kufikia mwisho wa moduli hii, utaweza:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. Mfano wa Ujenzi

Kuunda programu ya kisasa ya AI iliyo tayari kwa biashara _kuanzia mwanzo_ kunaweza kuonekana kuwa kazi ngumu. Ni kama kujenga nyumba yako mpya mwenyewe, tofali baada ya tofali. Ndiyo, inawezekana! Lakini hiyo si njia bora zaidi ya kupata matokeo unayotaka! 

Badala yake, mara nyingi tunaanza na _ramani ya usanifu_, iliyopo na kufanya kazi na mbunifu ili kuibinafsisha kulingana na mahitaji yetu. Na huo ndio mtazamo hasa wa kutumia tunapounda programu mahiri. Kwanza, tafuta usanifu mzuri unaofaa kwa tatizo lako. Kisha fanya kazi na mbunifu wa suluhisho ili kubinafsisha na kuunda suluhisho kwa ajili ya hali yako mahususi.

Lakini tunaweza kupata wapi ramani hizi za usanifu? Na tunawezaje kumpata mbunifu aliye tayari kutufundisha jinsi ya kubinafsisha na kusambaza ramani hizi sisi wenyewe? Katika warsha hii, tunajibu maswali hayo kwa kukutambulisha kwa teknolojia tatu:

1. [Azure Developer CLI](https://aka.ms/azd) - zana huria inayoharakisha safari ya msanidi kutoka uundaji wa ndani (ujenzi) hadi usambazaji kwenye wingu (usambazaji).
1. [Microsoft Foundry Templates](https://ai.azure.com/templates) - hazina sanifu za programu huria zilizo na msimbo wa mfano, miundombinu na faili za usanidi za kusambaza usanifu wa suluhisho la AI.
1. [GitHub Copilot Agent Mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) - wakala wa usimbaji unaotumia maarifa ya Azure, unaoweza kutuongoza katika kuchunguza msingi wa msimbo na kufanya mabadiliko kwa kutumia lugha ya kawaida.

Tukiwa na zana hizi, sasa tunaweza _kugundua_ kiolezo sahihi, _kukisambaza_ ili kuthibitisha kuwa kinafanya kazi, na _kukibinafsisha_ ili kifae hali zetu mahususi. Hebu tuanze na tujifunze jinsi zinavyofanya kazi.


---

## 2. Azure Developer CLI

The [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (au `azd`) ni zana huria ya mstari wa amri inayoweza kuharakisha safari yako ya kupeleka msimbo kwenye wingu kwa kutumia seti ya amri zinazomfaa msanidi na zinazofanya kazi kwa uthabiti katika IDE yako (za uundaji) na mazingira ya CI/CD (ya DevOps) .

Ukitumia `azd`, safari yako ya usambazaji inaweza kuwa rahisi hivi:

- `azd init` - Huanzisha mradi mpya wa AI kutoka kwa kiolezo cha AZD kilichopo.
- `azd up` - Hutoa miundombinu na kusambaza programu yako kwa hatua moja.
- `azd monitor` - Hupata ufuatiliaji na uchunguzi wa wakati halisi kwa programu yako iliyosambazwa.
- `azd pipeline config` - Sanidi mifumo ya CI/CD ili kuendesha usambazaji wa Azure kiotomatiki.

**🎯 | ZOEZI**: <br/> Chunguza `azd` zana ya mstari wa amri katika mazingira yako ya sasa ya warsha. Hii inaweza kuwa GitHub Codespaces, kontena la dev, au nakala ya ndani iliyo na mahitaji ya awali yaliyosakinishwa. Anza kwa kuandika amri hii ili uone kile ambacho zana inaweza kufanya:

```bash title="" linenums="0"
azd help
```

![Flow](../../../../../translated_images/sw/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. Kiolezo cha AZD

Ili `azd` kufanikisha hili, kinahitaji kujua miundombinu ya kutoa, mipangilio ya usanidi ya kutekeleza, na programu ya kusambaza. Hapa ndipo [violezo vya AZD](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp) vinapohusika. 

Violezo vya AZD ni hazina za programu huria zinazochanganya msimbo wa mfano na faili za miundombinu na usanidi zinazohitajika ili kusambaza usanifu wa suluhisho.
Kwa kutumia mbinu ya _Miundombinu kama Msimbo_ (IaC) vinawezesha ufafanuzi wa rasilimali za kiolezo na mipangilio ya usanidi kudhibitiwa kwa matoleo (kama tu msimbo chanzo wa programu) - na kuunda michakato inayoweza kutumika tena na iliyo thabiti kwa watumiaji wa mradi huo.

Unapounda au kutumia tena kiolezo cha AZD kwa _hali_ yako, zingatia maswali haya:

1. Unaunda nini? → Je, kuna kiolezo chenye msimbo wa kuanzia kwa hali hiyo?
1. Suluhisho lako limeundwaje? → Je, kuna kiolezo chenye rasilimali zinazohitajika?
1. Suluhisho lako linasambazwaje? → Fikiria kuhusu `azd deploy` ndoano za kabla na/baada ya uchakataji!
1. Unawezaje kuliboresha zaidi? → Fikiria kuhusu ufuatiliaji na mifumo ya kiotomatiki iliyojengewa ndani!

**🎯 | ZOEZI**: <br/> 
Tembelea [ghala la Awesome AZD](https://azure.github.io/awesome-azd/) na utumie vichujio kuchunguza violezo zaidi ya 250 vinavyopatikana kwa sasa. Angalia kama unaweza kupata kiolezo kinacholingana na _mahitaji ya_ hali yako.

![Code](../../../../../translated_images/sw/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. Violezo vya Programu za AI

Kwa programu zinazotumia AI, Microsoft hutoa violezo maalumu vyenye **Microsoft Foundry** na **Foundry Agents**. Violezo hivi huharakisha safari yako ya kuunda programu mahiri zilizo tayari kwa matumizi ya uzalishaji.

### Violezo vya Microsoft Foundry na Foundry Agents

Chagua kiolezo hapa chini ili kukisambaza. Kila kiolezo kinapatikana kwenye [Awesome AZD](https://azure.github.io/awesome-azd/) na kinaweza kuanzishwa kwa amri moja.

| Kiolezo | Maelezo | Amri ya Usambazaji |
|----------|-------------|----------------|
| **[Gumzo la AI lenye RAG](https://github.com/Azure-Samples/azure-search-openai-demo)** | Programu ya gumzo inayotegemea utafutaji | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[Anza kutumia Mawakala wa AI](https://github.com/Azure-Samples/get-started-with-ai-agents)** | Programu ya gumzo inayoendeshwa na wakala; inatumika katika warsha hii yote | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[Anza kutumia Gumzo la AI](https://github.com/Azure-Samples/get-started-with-ai-chat)** | Programu ya kuanzia ya gumzo la AI | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

Hivi ni mbadala: anzisha **kiolezo kimoja** katika saraka yake tupu. Kigezo cha mwisho `.` huchagua saraka hiyo; kukiacha kwenye matoleo ya sasa ya AZD huunda saraka ndogo yenye jina la kiolezo. Uanzishaji hupakua mradi; `azd up` hufanya usambazaji unaotozwa ada baada ya kupitia mahitaji ya awali, rasilimali, upatikanaji wa eneo na mgao wa matumizi.

### Mwanzo wa Haraka

1. **Vinjari violezo**: Tembelea [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) na uchuje kulingana na `AI`, `Agents`, au `Microsoft Foundry`
2. **Chagua kiolezo chako**: Chagua kinacholingana na matumizi yako
3. **Anzisha**: Tekeleza amri ya `azd init` kiolezo ulichochagua
4. **Sambaza**: Tekeleza `azd up` ili kutoa rasilimali na kusambaza

**🎯 | ZOEZI**: <br/>
Chagua mojawapo ya violezo vilivyo hapo juu kulingana na hali yako:

- **Kuendelea na warsha hii?** → Chagua **Anza kutumia Mawakala wa AI**
- **Kuunda gumzo linalotegemea utafutaji?** → Chunguza **Gumzo la AI lenye RAG** kando
- **Unahitaji usanifu mwingine?** → Tafuta kwenye ghala na uhakikishe hazina halisi, hali ya utekelezaji na mahitaji ya awali

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **Chunguza Violezo Zaidi**
> The [Ghala la Awesome AZD](https://azure.github.io/awesome-azd/) lina violezo zaidi ya 250. Tumia vichujio kupata violezo vinavyokidhi mahitaji yako mahususi ya lugha, mfumo wa uundaji na huduma za Azure.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->