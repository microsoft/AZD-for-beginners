# 1. Pumili ng Template

> [!TIP]
> **Sa pagtatapos ng modyul na ito, magagawa mong:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. Analohiya ng Tagapagbuo

Nakakatakot _mula sa simula_ ang pagbuo ng makabagong AI application na handa para sa enterprise. Medyo katulad ito ng pagtatayo ng sarili mong bahay, ladrilyo kada ladrilyo. Oo, magagawa ito! Pero hindi ito ang pinakamabisang paraan para makuha ang ninanais na resulta! 

Sa halip, madalas tayong magsimula sa isang umiiral nang _plano ng disenyo_, at makipagtulungan sa isang arkitekto para iangkop ito sa ating mga personal na kinakailangan. At ito mismo ang paraang dapat gamitin sa pagbuo ng mga matatalinong application. Una, humanap ng mahusay na arkitektura ng disenyo na angkop sa problemang nilulutas mo. Pagkatapos, makipagtulungan sa isang solution architect para iangkop at buuin ang solusyon para sa partikular mong sitwasyon.

Pero saan natin mahahanap ang mga planong ito ng disenyo? At paano tayo makakahanap ng arkitektong handang magturo sa atin kung paano iangkop at i-deploy ang mga planong ito nang mag-isa? Sa workshop na ito, sasagutin natin ang mga tanong na ito sa pamamagitan ng pagpapakilala sa iyo sa tatlong teknolohiya:

1. [Azure Developer CLI](https://aka.ms/azd) - isang open-source na tool na nagpapabilis sa proseso ng developer mula sa lokal na pagbuo (buoin) hanggang sa pag-deploy sa cloud (ilunsad).
1. [Microsoft Foundry Templates](https://ai.azure.com/templates) - mga standardized na open-source repository na naglalaman ng sample code, imprastraktura, at mga configuration file para sa pag-deploy ng arkitektura ng solusyon sa AI.
1. [GitHub Copilot Agent Mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) - isang coding agent na gumagamit ng kaalaman tungkol sa Azure at makagagabay sa atin sa pag-navigate sa codebase at paggawa ng mga pagbabago gamit ang natural na wika.

Taglay ang mga tool na ito, maaari na nating _tuklasin_ ang tamang template, _i-deploy_ ito para matiyak na gumagana ito, at _iangkop_ ito sa mga partikular nating sitwasyon. Simulan na natin at alamin kung paano gumagana ang mga ito.


---

## 2. Azure Developer CLI

Ang [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (o `azd`) ay isang open-source na command-line tool na makapagpapabilis sa paglalakbay ng code mo patungo sa cloud, gamit ang hanay ng mga command na madaling gamitin ng mga developer at pare-pareho ang paggana sa iba't ibang IDE (pagbuo) at CI/CD (devops) na kapaligiran.

Sa `azd`, maaari kasing maging simple ang proseso ng pag-deploy mo gaya nito:

- `azd init` - Nagsisimula ng bagong AI project mula sa umiiral na AZD template.
- `azd up` - Naglalaan ng imprastraktura at nagde-deploy ng application mo sa isang hakbang.
- `azd monitor` - Nagbibigay ng real-time na pagsubaybay at diagnostic para sa na-deploy mong application.
- `azd pipeline config` Mag-set up ng mga pipeline ng CI/CD para i-automate ang pag-deploy sa Azure.

**🎯 | EHERSISYO**: <br/> Galugarin ang `azd` command-line tool sa kasalukuyan mong kapaligiran ng workshop. Maaari itong maging GitHub Codespaces, isang dev container, o isang lokal na clone na may naka-install na mga kinakailangan. Magsimula sa pag-type ng command na ito para makita kung ano ang magagawa ng tool:

```bash title="" linenums="0"
azd help
```

![Daloy](../../../../../translated_images/tl/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. Ang AZD Template

Para `azd` maisagawa ito, kailangang malaman ng [AZD templates](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp) ang imprastrakturang ilalaan, ang mga setting ng configuration na ipatutupad, at ang application na ide-deploy. Dito pumapasok ang mga ito. 

Mga open-source na repository ang AZD templates na pinagsasama ang sample code, imprastraktura, at mga configuration file na kailangan para i-deploy ang arkitektura ng solusyon.
Sa paggamit ng paraang _Infrastructure-as-Code_ (IaC) na ito, pinapayagan nilang kontrolin ang bersyon ng mga depinisyon ng resource at setting ng configuration ng template (gaya ng source code ng application) - na lumilikha ng mga workflow na magagamit muli at pare-pareho para sa mga gumagamit ng project na iyon.

Kapag gumagawa o muling gumagamit ng AZD template para sa _iyong_ sitwasyon, isaalang-alang ang mga tanong na ito:

1. Ano ang binubuo mo? → May template ba na may panimulang code para sa sitwasyong iyon?
1. Paano idinisenyo ang arkitektura ng solusyon mo? → May template ba na naglalaman ng mga kinakailangang resource?
1. Paano ide-deploy ang solusyon mo? → Isaalang-alang ang `azd deploy` mga pre/at post-processing hook!
1. Paano pa ito ma-optimize? → Isaalang-alang ang built-in na pagsubaybay at mga pipeline ng automation!

**🎯 | EHERSISYO**: <br/> 
Pumunta sa [Awesome AZD](https://azure.github.io/awesome-azd/) gallery at gamitin ang mga filter para tuklasin ang mahigit 250 template na kasalukuyang available. Tingnan kung makakahanap ka ng akma sa _iyong_ mga kinakailangan para sa sitwasyon mo.

![Code](../../../../../translated_images/tl/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. Mga Template ng AI App

Para sa mga application na pinapagana ng AI, nagbibigay ang Microsoft ng mga espesyalisadong template na nagtatampok sa **Microsoft Foundry** at **Foundry Agents**. Pinabibilis ng mga template na ito ang paggawa ng matatalino at handa para sa produksyon na mga application.

### Mga Template ng Microsoft Foundry at Foundry Agents

Pumili ng template sa ibaba para i-deploy. Available ang bawat template sa [Awesome AZD](https://azure.github.io/awesome-azd/) at masisimulan gamit ang iisang command.

| Template | Paglalarawan | Command ng Pag-deploy |
|----------|-------------|----------------|
| **[AI Chat with RAG](https://github.com/Azure-Samples/azure-search-openai-demo)** | Chat application na nakabatay sa paghahanap | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[Magsimula sa AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents)** | Chat application na pinapagana ng agent; ginagamit sa buong workshop na ito | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[Magsimula sa AI Chat](https://github.com/Azure-Samples/get-started-with-ai-chat)** | Panimulang AI chat application | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

Mga alternatibo ang mga ito: magsimula ng **isang** template sa sarili nitong walang lamang direktoryo. Pinipili ng panghuling `.` ang direktoryong iyon; kapag inalis ito sa kasalukuyang mga bersyon ng AZD, gagawa ang mga ito ng subdirectory na pinangalanan ayon sa template. Nagda-download ng project ang pagsisimula; `azd up` isinasagawa ang deployment na may bayad matapos mong suriin ang mga kinakailangan, resource, suporta sa rehiyon, at quota.

### Mabilisang Pagsisimula

1. **Mag-browse ng mga template**: Pumunta sa [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) at mag-filter ayon sa `AI`, `Agents`, o `Microsoft Foundry`
2. **Piliin ang iyong template**: Pumili ng akma sa gamit mo
3. **Simulan**: Patakbuhin ang `azd init` command para sa pinili mong template
4. **I-deploy**: Patakbuhin ang `azd up` para maglaan ng mga resource at mag-deploy

**🎯 | EHERSISYO**: <br/>
Pumili ng isa sa mga template sa itaas batay sa sitwasyon mo:

- **Pagpapatuloy sa workshop na ito?** → Piliin ang **Magsimula sa AI Agents**
- **Pagbuo ng chat na nakabatay sa paghahanap?** → Tuklasin ang **AI Chat with RAG** nang hiwalay
- **Nangangailangan ng ibang arkitektura?** → Hanapin ito sa gallery at tiyakin ang aktuwal na repository, katayuan ng implementasyon, at mga kinakailangan

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **Tumuklas ng Higit pang Template**
> Naglalaman ang [Awesome AZD Gallery](https://azure.github.io/awesome-azd/) ng mahigit 250 template. Gamitin ang mga filter para maghanap ng mga template na tumutugma sa iyong mga partikular na kinakailangan sa wika, framework, at mga serbisyo ng Azure.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->