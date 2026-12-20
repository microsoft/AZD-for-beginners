# Kabanata 6: Pagpaplano at Pagpapatunay Bago ang Deployment

**📚 Kurso**: [AZD Para sa mga Baguhan](../../README.md) | **⏱️ Tagal**: 2–4 na oras ng pagbabasa; dagdag na oras para sa mga inangkop na lab | **⭐ Antas ng Kahirapan**: Katamtaman–Masulong

---

## Pangkalahatang-ideya

Saklaw ng kabanatang ito ang mahahalagang hakbang sa pagpaplano at pagpapatunay bago i-deploy ang iyong application. Alamin kung paano maiwasan ang magastos na pagkakamali sa pamamagitan ng wastong pagpaplano ng kapasidad, pagpili ng SKU, at mga pagsusuri bago ang deployment.

> **Saklaw ng pagsusuri:** Sinuri ang gabay sa mga command ng kabanata batay sa `azd 1.37.2`
> noong Nobyembre. Ang hiwalay na [pagpapatunay ng sample noong Disyembre](../../examples/VALIDATION.md)
> ay gumagamit ng `azd 1.40.2` at nagpapakita na ang mga preview at quota ay hindi reserbasyon ng kapasidad
> Hindi kumpletong mga deployment project ang mas mahahabang bahagi ng aralin.

## Mga Layunin sa Pag-aaral

Pagkatapos makumpleto ang kabanatang ito, magagawa mong:
- Magpatakbo ng mga pagsusuri bago ang deployment
- Magplano ng kapasidad at tantiyahin ang mga kinakailangang resource
- Pumili ng mga angkop na SKU para ma-optimize ang gastos
- I-configure ang Application Insights para sa monitoring
- Unawain ang mga pattern ng koordinasyon ng maraming agent at ang mga kinakailangan sa deployment ng mga ito

---

## 📚 Mga Aralin

| # | Aralin | Paglalarawan | Oras |
|---|--------|-------------|------|
| 1 | [Mga Pagsusuri Bago ang Deployment](preflight-checks.md) | Patunayan ang configuration bago ang deployment | 15 minuto |
| 2 | [Pagpaplano ng Kapasidad](capacity-planning.md) | Tantiyahin ang mga kinakailangang resource | 20 minuto |
| 3 | [Pagpili ng SKU](sku-selection.md) | Pumili ng mga angkop na antas ng presyo | 15 minuto |
| 4 | [Application Insights](application-insights.md) | I-configure ang monitoring | 20 minuto |
| 5 | [Mga Pattern ng Koordinasyon](coordination-patterns.md) | Masulong na disenyo ng orkestrasyon ng maraming agent | 60–75 minuto |

---

## 🚀 Mabilisang Pagsisimula

```bash
# Check subscription quotas
az vm list-usage --location eastus --output table

# Preview infrastructure changes (inspect template hooks before running)
azd provision --preview

# Validate Bicep syntax
az bicep build --file infra/main.bicep

# Check environment configuration
azd env get-values
```

---

## ☑️ Checklist Bago ang Deployment

### Bago `azd provision`

- [ ] Napatunayan ang quota para sa rehiyon
- [ ] Nakapili ng mga angkop na SKU
- [ ] Nasuri ang tantiya ng gastos
- [ ] Pare-pareho ang kombensiyon sa pagbibigay ng pangalan
- [ ] Seguridad/Na-configure ang RBAC

### Bago `azd deploy`

- [ ] Naitakda ang mga variable ng environment
- [ ] Nasa Key Vault ang mga lihim
- [ ] Napatunayan ang mga connection string
- [ ] Na-configure ang mga pagsusuri sa kalusugan

---

## 💰 Gabay sa Pagpili ng SKU

| Workload | Pagbuo | Produksyon |
|----------|-------------|------------|
| Container Apps | Consumption | Consumption o nakalaang profile ng workload, batay sa nasukat na load |
| App Service | B1/B2 | P1v3 pataas |
| Mga modelo ng Azure OpenAI | Sinusuportahang uri ng deployment na bayad batay sa paggamit | Bayad batay sa paggamit o naka-provision na throughput; nakadepende ang modelo sa/rehiyon |
| AI Search | Libre/Basic sa loob ng mga limitasyon | Basic o Standard na antas na iniangkop sa index, mga replica, at load ng query |

---

## 🔗 Nabigasyon

| Direksiyon | Kabanata |
|-----------|---------|
| **Nauna** | [Kabanata 5: Multi-Agent](../chapter-05-multi-agent/README.md) |
| **Susunod** | [Kabanata 7: Pag-troubleshoot](../chapter-07-troubleshooting/README.md) |

---

## 📖 Mga Kaugnay na Mapagkukunan

- [Gabay sa Configuration](../chapter-03-configuration/configuration.md)
- [Gabay sa Deployment](../chapter-04-infrastructure/deployment-guide.md)
- [Mga Karaniwang Isyu](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->