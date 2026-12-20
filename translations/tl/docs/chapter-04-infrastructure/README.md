# Kabanata 4: Infrastructure as Code at Deployment

**📚 Kurso**: [AZD For Beginners](../../README.md) | **⏱️ Tagal**: 2–3 oras na pagbabasa; maglaan ng dagdag na oras para sa mga pagsasanay sa deployment | **⭐ Antas ng Kahirapan**: Katamtaman

---

## Pangkalahatang-ideya

Saklaw ng kabanatang ito ang Infrastructure as Code (IaC) mga pattern gamit ang mga Bicep template, paglalaan ng mga resource, at mga estratehiya sa deployment gamit ang Azure Developer CLI.

> **Saklaw ng pagsusuri:** Sinuri ang mga command sa kabanata batay sa `azd 1.37.2` noong Nobyembre.
> Ang hiwalay na [pagpapatunay sa sample noong Disyembre](../../examples/VALIDATION.md) ay gumagamit ng
> `azd 1.40.2` at may kasamang piling live na pagsusuri sa Azure, hindi lahat ng fragment ng aralin.

## Mga Layunin sa Pagkatuto

Sa pagkumpleto ng kabanatang ito, magagawa mong:
- Unawain ang istruktura at syntax ng mga Bicep template
- Maglaan ng mga Azure resource gamit ang `azd provision`
- Mag-deploy ng mga application gamit ang `azd deploy`
- Magpatupad ng mga estratehiya sa blue-green at rolling deployment

---

## 📚 Mga Aralin

| # | Aralin | Paglalarawan | Oras |
|---|--------|-------------|------|
| 1 | [Paglalaan ng mga Resource](provisioning.md) | Pamamahala ng mga Azure resource gamit ang AZD | 45 minuto |
| 2 | [Gabay sa Deployment](deployment-guide.md) | Mga estratehiya sa deployment ng application | 45 minuto |
| 3 | [Paggawa ng Sarili Mong Template](custom-templates.md) | Bumuo at mag-publish ng mga template ng azd na magagamit muli | 30 minuto |

---

## 🚀 Mabilis na Pagsisimula

Mula sa ugat ng repository, gamitin ang pinananatiling Flask sample habang tumatakbo ang Docker.
Mag-preview muna, saka maglaan ng mga resource at mag-deploy lamang sa napili mong kapaligiran sa pag-aaral.

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new infrastructure-practice

# Preview what will be created
azd provision --preview

# Provision infrastructure only
azd provision

# Deploy code only
azd deploy

# Verify the application, not just provisioning
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Bilang alternatibo, `azd up` pinagsasama nito ang paglalaan ng mga resource at deployment; huwag itong patakbuhin bilang
karagdagang kinakailangang hakbang. Pagkatapos ng beripikasyon, suriin ang `azd down` at tiyakin ang
pag-aalis ng mga resource ng napiling kapaligiran.

---

## 📁 Istruktura ng Proyektong AZD

```
my-project/
├── azure.yaml            # ← Project definition
├── infra/                # ← Infrastructure as Code
│   ├── main.bicep        # Entry point
│   ├── main.parameters.json
│   └── modules/          # Reusable components
│       ├── web.bicep
│       └── database.bicep
└── src/                  # Application code
    └── api/
```

---

## 🔧 Mahahalagang Command

| Command | Paglalarawan |
|---------|-------------|
| `azd init` | Inisyalisa ang proyekto |
| `azd provision` | Lumikha ng mga Azure resource |
| `azd deploy` | I-deploy ang code ng application |
| `azd up` | maglaan ng mga resource + mag-deploy |
| `azd down` | Suriin at tanggalin ang mga pinamamahalaang resource ng napiling kapaligiran |

---

## 🔗 Nabigasyon

| Direksyon | Kabanata |
|-----------|---------|
| **Nauna** | [Kabanata 3: Configuration](../chapter-03-configuration/README.md) |
| **Susunod** | [Kabanata 5: Mga Solusyong Multi-Agent](../chapter-05-multi-agent/README.md) |

---

## 📖 Mga Kaugnay na Resource

- [Mga Pagsusuri Bago ang Deployment](../chapter-06-pre-deployment/README.md)
- [Mga Halimbawa ng Container App](../../examples/container-app/README.md)
- [Halimbawa ng Database App](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->