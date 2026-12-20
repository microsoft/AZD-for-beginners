# Kabanata 8: Mga Pattern para sa Produksyon at Enterprise

**📚 Kurso**: [AZD para sa mga Baguhan](../../README.md) | **⏱️ Tagal**: 2–3 oras | **⭐ Antas ng pagiging komplikado**: Advanced

---

## Pangkalahatang-ideya

Saklaw ng kabanatang ito ang mga pattern ng deployment na handa para sa enterprise, pagpapatibay ng seguridad, pagsubaybay, at pag-optimize ng gastos para sa mga AI workload sa produksyon.

Sanggunian ito sa arkitektura, hindi isang kumpletong template na puwedeng i-deploy sa produksyon. Hindi kasama sa mga halimbawa ang mga detalye ng integrasyong kailangang ibigay at subukan sa sarili mong application; hindi nagpapatunay na handa na sa produksyon ang pagbabasa sa checklist.

> **Update para sa Foundry GA (2026-11-09):** Gamitin ang `azd >= 1.37.0` at ang karaniwang magagamit na `microsoft.foundry` bundle na 1.0 para sa workflow ng Foundry; hiwalay na ini-install ang mga pagsusuri. Tingnan ang [saklaw ng release at paglilipat](production-ai-practices.md#recent-release-changes-and-fixes) at ang [halimbawa ng pipeline na gumagamit ng pagpapatotoo](production-ai-practices.md#cicd-pipeline-configuration). Pagsusuri ito ng dokumentasyon, hindi pagpapatunay ng aktuwal na deployment o pangkalahatang pahayag na GA na ang mga opsyonal na feature na preview.

> **Halimbawang ebidensiya (2026-12-10):** Tingnan ang [talaan ng pagpapatunay ng azd 1.40.2](../../examples/VALIDATION.md)
> para sa mga partikular na pagsusuri sa aktuwal na application at mga natitirang kakulangan. Hindi
> pinatutunayan ng mga pagsusuring iyon na handa na sa produksyon, matatag, o na-deploy na ang mga pattern dito.

## Mga Layunin sa Pagkatuto

Sa pagtatapos ng kabanatang ito, magagawa mong:
- Mag-deploy ng mga application na matatag sa maraming rehiyon
- Magpatupad ng mga pattern ng seguridad para sa enterprise
- Mag-configure ng komprehensibong pagsubaybay
- Mag-optimize ng mga gastos sa malawakang paggamit
- Mag-set up ng mga pipeline ng CI/CD gamit ang AZD

---

## 📚 Mga Aralin

| # | Aralin | Paglalarawan | Oras |
|---|--------|-------------|------|
| 1 | [Mga Kasanayan sa AI para sa Produksyon](production-ai-practices.md) | Mga pattern ng deployment para sa enterprise | 90 minuto |

---

## 🚀 Checklist para sa Produksyon

- [ ] Deployment sa maraming rehiyon para sa katatagan
- [ ] Pinamamahalaang pagkakakilanlan para sa pagpapatotoo (walang mga key)
- [ ] Application Insights para sa pagsubaybay
- [ ] Naka-configure ang mga badyet at alerto sa gastos
- [ ] Naka-enable ang pag-scan para sa seguridad
- [ ] CI/Integrasyon ng pipeline ng CD
- [ ] Plano para sa pagbawi sakaling magkaroon ng sakuna

---

## 🏗️ Mga Pattern ng Arkitektura

### Pattern 1: AI na may mga microservice

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### Pattern 2: AI na batay sa mga event

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 Mga Pinakamahusay na Kasanayan sa Seguridad

```bicep
// Illustrative properties from different resources, NOT a standalone Bicep file.
// Attach identity to the application host:
identity: {
  type: 'SystemAssigned'
}

// AI account properties (also require private endpoints, DNS and app connectivity):
properties: {
  publicNetworkAccess: 'Disabled'
  networkAcls: {
    defaultAction: 'Deny'
  }
}
```

---

## 💰 Pag-optimize ng Gastos

| Estratehiya | Pangunahing Limitasyon |
|----------|---------|
| Pag-scale pababa sa zero (Container Apps) | Nangangailangan ng angkop na trigger; patuloy na nagkakaroon ng gastos ang iba pang serbisyo |
| Gumamit ng mga tier na nakabatay sa konsumo para sa development | Ihambing ang pagpepresyo ng mga napiling serbisyo at workload |
| Pag-scale ayon sa iskedyul | Mag-scale gamit ang suportadong imprastraktura/automation |
| Mga reserbasyon/nakalaang kapasidad | Kung suportado lamang; maaaring tumaas ang gastos kapag hindi ginagamit ang mga naka-commit na kapasidad |

Gamitin ang [kumpletong pattern ng resource para sa badyet](production-ai-practices.md#2-cost-monitoring-and-budgets) na may wastong petsa ng pagsisimula, saklaw ng pagsingil, mga tatanggap, at pahintulot. Nagpapadala ng mga alerto ang badyet; hindi nito nililimitahan ang paggastos. Nakadepende ang matitipid sa nasukat na paggamit at hindi garantisado ang mga porsiyento.

---

## 📊 Pag-set up ng Pagsubaybay

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 Nabigasyon

| Direksiyon | Kabanata |
|-----------|---------|
| **Nauna** | [Kabanata 7: Pag-troubleshoot](../chapter-07-troubleshooting/README.md) |
| **Kumpleto na ang Kurso** | [Home ng Kurso](../../README.md) |

---

## 📖 Mga Kaugnay na Mapagkukunan

- [Gabay sa mga AI Agent](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [Mga Solusyong Multi-Agent](../chapter-05-multi-agent/README.md)
- [Halimbawa ng mga Microservice](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->