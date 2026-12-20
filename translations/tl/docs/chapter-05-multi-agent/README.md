# Kabanata 5: Mga Solusyon sa Multi-Agent AI

**📚 Kurso**: [AZD For Beginners](../../README.md) | **⏱Tagal**: 2–3 oras | **⭐ Antas ng pagiging komplikado**: Pang-advanced

---

## Pangkalahatang-ideya

Saklaw ng kabanatang ito ang mga advanced na pattern ng arkitektura para sa multi-agent, pag-oorkestra ng mga agent, at gawaing pangdisenyo na kailangan para sa mga deployment sa produksyon.

> **Saklaw ng pagsusuri:** Sinuri ang gabay sa mga command ng kabanata batay sa `azd 1.37.2`
> noong Nobyembre. Ang [pagpapatunay ng sample noong Disyembre](../../examples/VALIDATION.md)
> ay gumagamit ng `azd 1.40.2`; hindi pinatutunayan ng mga tawag sa retail model na gumagana ang isang multi-agent application.

## Mga Layunin sa Pagkatuto

Sa pagtatapos ng kabanatang ito, magagawa mong:
- Maunawaan ang mga pattern ng arkitektura para sa multi-agent
- Mag-deploy ng mga pinagsama-samang AI agent system
- Magpatupad ng komunikasyon sa pagitan ng mga agent
- Tukuyin ang mga kinakailangan sa pagpapatupad at pagpapatakbo bago ang produksyon

---

## 📚 Mga Aralin

| # | Aralin | Paglalarawan | Oras |
|---|--------|-------------|------|
| 1 | [Mga Batayan ng Multi-Agent](multi-agent-basics.md) | Praktikal: mag-deploy ng gumaganang multi-agent app gamit ang `azd up` | 45 minuto |
| 2 | [Mga Pattern ng Koordinasyon](../chapter-06-pre-deployment/coordination-patterns.md) | Mga estratehiya sa pag-oorkestra ng agent (ipinagpapatuloy sa Kabanata 6) | 30 minuto |
| 3 | [Pag-deploy ng ARM Template](../../examples/retail-multiagent-arm-template/README.md) | Balangkas ng imprastraktura at mga sintetikong pagsusuri ng modelo; walang agent application | Depende sa plano |

> **Magsimula sa Aralin 1.** Ito lang ang araling may ganap na praktikal na gawain at maaaring i-deploy sa kabanatang ito. Nasa Kabanata 6 ang Aralin 2 (ibinabahagi ito sa pagpaplano bago ang deployment), at ang [Retail Multi-Agent Solution](../../examples/retail-scenario.md) ay blueprint ng arkitektura—sanggunian sa disenyo, hindi template na maipapatupad sa iisang command.

---

## 🚀 Mabilis na Pagsisimula

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **Aling paraan?** Gamitin ang `azd init --template` upang magsimula sa gumaganang sample. Gamitin ang `azd ai agent init` nang interactive, o `azd ai agent init --template <path-to-azure.yaml>` upang gumamit ng kasalukuyang proyekto ng agent. Tingnan ang [sanggunian ng AZD AI CLI](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) para sa mga kinakailangan sa bersyon at paglipat ng pagsusuri.

Patakbuhin ang mga alternatibong ito sa magkakahiwalay at walang lamang folder. Nangangailangan ang GA Foundry workflow ng `azd >= 1.37.0`; hindi ginagawa ng interactive nitong daloy ang custom na Service Bus pipeline sa aralin tungkol sa koordinasyon. Para sa lokal na pagsubok, pag-deploy ng code, at paglilinis ng bago at muling ginamit na proyekto, sundin ang [gabay sa hosted-agent](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Arkitektura ng Multi-Agent

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Tampok na Solusyon: Retail Multi-Agent

Ang [Retail Multi-Agent Solution](../../examples/retail-scenario.md) ay nagmumungkahi ng
sumusunod na arkitektura; hindi ipinapatupad ang mga agent na ito ng mga placeholder nitong
container:

- **Agent ng Customer**: Namamahala sa mga pakikipag-ugnayan at kagustuhan ng user
- **Agent ng Imbentaryo**: Namamahala sa stock at pagproseso ng order
- **Orkestrador**: Nag-uugnay sa mga agent
- **Pinagsasaluhang Memorya**: Namamahala sa konteksto sa pagitan ng mga agent

### Mga Serbisyong Ginagamit

| Serbisyo | Layunin |
|---------|---------|
| Mga Modelo ng Microsoft Foundry | Pag-unawa sa wika |
| Azure AI Search | Katalogo ng produkto |
| Cosmos DB | Estado at memorya ng agent |
| Container Apps | Pagho-host ng agent |
| Application Insights | Pagsubaybay |

---

## 🔗 Nabigasyon

| Direksiyon | Kabanata |
|-----------|---------|
| **Nauna** | [Kabanata 4: Imprastraktura](../chapter-04-infrastructure/README.md) |
| **Susunod** | [Kabanata 6: Bago ang Deployment](../chapter-06-pre-deployment/README.md) |

---

## 📖 Mga Kaugnay na Mapagkukunan

- [Gabay sa AI Agents](../chapter-02-ai-development/agents.md)
- [Mga Kasanayan sa AI para sa Produksyon](../chapter-08-production/production-ai-practices.md)
- [Pag-troubleshoot ng AI](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->