# 7. Pangwakas at mga Susunod na Hakbang

> [!TIP]
> **ANG MGA PANGUNAHING MENSAHE AY**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. Mga Nagawa Mo

Binabati ka namin! Sa workshop na ito, matagumpay mong nagawa ang mga sumusunod:

| Module | Nagawa |
|:---|:---|
| **Module 1** | Natuklasan ang Azure Developer CLI at pumili ng template ng AI |
| **Module 2** | Nag-deploy at nag-validate ng kumpletong solusyon ng mga AI agent |
| **Module 3** | Sinuri ang template upang maunawaan ang arkitektura nito |
| **Module 4** | Sinaliksik ang `azure.yaml` configuration at mga lifecycle hook |
| **Module 5** | Inangkop ang template para sa sarili mong sitwasyon |
| **Module 6** | Ligtas na inalis ang imprastraktura at pinamahalaan ang mga resource |

---

## 2. Mga Pangunahing Konseptong Natutuhan

### Azure Developer CLI (azd)
- `azd init` - Magsimula ng mga proyekto mula sa mga template
- `azd up` - Maglaan ng mga resource at mag-deploy gamit ang iisang command
- `azd env` - Pamahalaan ang mga variable ng kapaligiran
- `azd down` - Ligtas na linisin ang mga resource

### Istruktura ng AZD Template
- `azure.yaml` - Configuration at mga deployment hook
- `infra/` - Infrastructure-as-code gamit ang Bicep
- `src/` - Source code ng application
- `scripts/` - Mga script para sa automation at pag-setup

### Mga Kakayahan ng Microsoft Foundry
- Serbisyo ng AI Agent para sa mga matalinong assistant
- File Search at Azure AI Search para sa pagkuha ng kaalaman
- Mga built-in na kakayahan para sa tracing, pagsubaybay, at pagsusuri
- Red teaming para sa pagpapatunay ng kaligtasan ng AI

---

## 3. Ipagpatuloy ang Iyong Paglalakbay sa Pagkatuto

### Mga Inirerekomendang Susunod na Hakbang

| Landas | Resource | Tagal |
|:---|:---|:---|
| **Kumpletuhin ang Kurso** | [Kurikulum ng AZD for Beginners](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | Sariling bilis |
| **Subukan ang Ibang Template** | [Mga Template ng Microsoft Foundry](https://ai.azure.com/templates) | 1–2 oras |
| **Mas Malalim na Pag-aaral** | [Dokumentasyon ng Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | Patuloy |
| **Komunidad** | [Azure Discord](https://aka.ms/foundry/discord) | Sumali ngayon! |

### Mga Iminumungkahing Template na Susunod na Susubukan

1. **[Magsimula sa AI Chat](https://github.com/Azure-Samples/get-started-with-ai-chat)** - Pangunahing chat gamit ang iyong data
2. **[Demo ng Azure Search OpenAI](https://github.com/Azure-Samples/azure-search-openai-demo)** - Mga advanced na pattern ng RAG
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - Mga sitwasyon sa retail para sa mga negosyo

---

## 4. Hamon sa Workshop

Handa ka na bang subukan ang iyong mga kasanayan? Subukan ang mga hamong ito:

| Hamon | Paglalarawan | Antas ng Hirap |
|:---|:---|:---|
| **1. Sitwasyon ng Maraming Agent** | I-deploy at i-customize para sa ibang industriya (hal., pangangalagang pangkalusugan, pananalapi) | ⭐⭐ |
| **2. Pasadyang Knowledge Base** | Idagdag ang sarili mong mga data file at gumawa ng pasadyang search index | ⭐⭐⭐ |
| **3. Deployment sa Produksyon** | I-set up ang CI/CD gamit ang GitHub Actions sa pamamagitan ng `azd pipeline config` | ⭐⭐⭐⭐ |

---

## 5. Ibahagi ang Iyong Feedback

Makakatulong ang iyong feedback na pagandahin namin ang workshop na ito!

- **Mga Isyu sa GitHub**: [Mag-post ng feedback](https://github.com/microsoft/azd-for-beginners/issues) - lagyan ng tag na `Workshop`
- **Discord**: Sumali sa [Microsoft Foundry Discord](https://aka.ms/foundry/discord) - mag-post sa `#get-help`
- **Mga Kontribusyon**: Tulungan kaming pagandahin ang workshop sa pamamagitan ng pagsusumite ng mga pull request!

---

## Salamat! 🎉

Salamat sa pagkumpleto sa workshop na AZD for AI Developers. Umaasa kaming nagbigay sa iyo ang karanasang ito ng mga kasanayan at kumpiyansang kailangan upang bumuo at mag-deploy ng mga AI application sa Azure.

**Patuloy na bumuo at matuto, at maligayang pagdating sa komunidad ng mga developer ng Azure AI!**

---

| | |
|:---|:---|
| **📚 Pangunahing Pahina ng Kurso** | [AZD For Beginners](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 Dokumentasyon** | [Mga Dokumento ng Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ Mga Template ng AI** | [Mga Template ng Microsoft Foundry](https://ai.azure.com/templates) |
| **💬 Komunidad** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->