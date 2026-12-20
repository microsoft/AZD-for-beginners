# Kabanata 2: Pag-develop na AI-First

**📚 Kurso**: [AZD para sa mga Baguhan](../../README.md) | **⏱️ Tagal**: 4–5 oras, kasama ang workshop | **⭐ Antas ng Kahirapan**: Katamtaman

---

## Pangkalahatang-ideya

Nakatuon ang kabanatang ito sa pag-deploy ng mga application na pinapagana ng AI gamit ang Azure Developer CLI at mga serbisyo ng Microsoft Foundry. Mula sa mga simpleng AI chat app hanggang sa mga intelligent agent na may mga tool.

> **Update sa GA ng Foundry (2026-11-09):** Ang `microsoft.foundry` 1.0 na bundle ay [pangkalahatang magagamit](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Gamitin ang `azd >= 1.37.0`; nananatiling hiwalay na pag-install ang mga evaluation. Sinasaklaw ng [gabay sa hosted agent](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) ang pagsubok gamit ang Agent Inspector nang lokal at ang pag-deploy ng code nang remote. Pagsusuri ito ng dokumentasyon, hindi pagpapatunay ng live na deployment; nananatili ang kani-kanilang status ng mga opsyonal na feature na preview.

> **Halimbawang ebidensya (2026-12-10):** Ang [talaan ng pagpapatunay ng azd 1.40.2](../../examples/VALIDATION.md)
> ay may kasamang passwordless na inference ng chat CLI nang lokal. Hindi nito pinapatunayan ang
> gabay sa hosted agent, mga evaluation, o kumpletong panlabas na RAG/application ng agent.

## Mga Layunin sa Pagkatuto

Kapag natapos mo ang kabanatang ito, magagawa mong:
- Mag-deploy ng mga AI application gamit ang mga paunang binuong AZD template
- Unawain ang integrasyon ng Microsoft Foundry sa AZD
- I-install ang GA bundle at subukan nang lokal ang isang hosted agent bago i-deploy ang source nito sa Foundry
- Suriin ang `azure.yaml`, mga asset para sa evaluation, at paglilinis ng mga bagong proyekto kumpara sa mga muling ginamit na proyekto
- Mag-configure at mag-customize ng mga AI agent na may mga tool
- Mag-deploy ng mga RAG (Retrieval-Augmented Generation) application

---

## 📚 Mga Aralin

| # | Aralin | Paglalarawan | Tagal |
|---|--------|-------------|------|
| 1 | [Integrasyon ng Microsoft Foundry](microsoft-foundry-integration.md) | GA bundle, workflow mula lokal hanggang cloud para sa hosted agent, at mga evaluation | 60 minuto |
| 2 | [Gabay sa mga AI Agent](agents.md) | Mag-deploy ng mga intelligent agent na may mga tool | 45 minuto |
| 3 | [Pag-deploy ng AI Model](ai-model-deployment.md) | Mag-deploy at mag-configure ng mga AI model | 30 minuto |
| 4 | [AI Workshop Lab](ai-workshop-lab.md) | Praktikal na gawain: Siyasatin ang isang template at planuhin ang conversion nito | 2–3 oras |

---

## 🚀 Mabilisang Pagsisimula

Pumili ng isang opsyon sa isang bagong walang lamang direktoryo. Ang nasa hulihan na `.` ay nagpapasimula sa kasalukuyang direktoryo; kung hindi, makakagawa ang AZD ng subdirectory nang hindi binabago ang gumaganang direktoryo ng iyong shell.

Para sa **landas ng pag-deploy ng code ng GA hosted agent**, magsimula sa [may gabay na hakbang-hakbang](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Nangangailangan ito ng AZD 1.37.0 o mas bago, kasalukuyang uv, Python 3.13 o mas bago, mga pahintulot sa Foundry, at quota para sa model. Mga alternatibo ang buong application template sa ibaba, hindi mga paunang kailangang sundin para sa gabay na iyon.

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

## 🤖 Mga Tampok na AI Template

| Template | Paglalarawan | Mga Serbisyo |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG chat na may mga pagsipi | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | AI agent na may mga tool | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Pangunahing AI chat | OpenAI + Container Apps |

---

## 💰 Pagtatantiya sa Gastos

Mga halimbawang saklaw lamang ang mga ito, hindi mga sipi ng presyo o limitasyon; maaaring lumampas sa mga ito ang trapiko ng model, mga SKU ng compute ng Search/, rehiyon, at mga opsyonal na feature. Suriin ang kasalukuyang gabay sa pagpepresyo para sa napili mong sample bago maglaan ng mga resource.

| Kapaligiran | Tinatayang Buwanang Gastos |
|-------------|----------------------|
| Pag-develop | $80-150 |
| Staging | $150-300 |
| Produksyon | $300-3,500+ |

**Paglilinis:** Suriin ang `azd down` bago kumpirmahin: kung bagong likhang Foundry project ito, buburahin nito ang resource group at lahat ng nasa loob nito. Kung dati nang ginagamit ang Foundry project, pananatilihin nito ang project at mga resource ng agent; sundin ang [gabay sa paglilinis ng walkthrough](microsoft-foundry-integration.md#7-clean-up-deliberately) upang hiwalay na alisin ang mga hindi kailangang resource.

---

## 🔗 Nabigasyon

| Direksyon | Kabanata |
|-----------|---------|
| **Nakaraan** | [Kabanata 1: Mga Pundasyon](../chapter-01-foundation/README.md) |
| **Susunod** | [Kabanata 3: Configuration](../chapter-03-configuration/README.md) |
| **Lumaktaw sa** | [Kabanata 8: Mga Pattern para sa Produksyon](../chapter-08-production/README.md) |

---

## 📖 Mga Kaugnay na Mapagkukunan

- [Pag-troubleshoot ng AI](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [Mga Kasanayan sa AI para sa Produksyon](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->