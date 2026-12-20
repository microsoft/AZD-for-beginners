# Kabanata 1: Mga Pundasyon at Mabilisang Pagsisimula

**📚 Kurso**: [AZD Para sa mga Nagsisimula](../../README.md) | **⏱️ Tagal**: 75–120 minuto kasama ang unang deployment; mas matagal ang mga karagdagang pagsasanay | **⭐ Antas ng Kahirapan**: Baguhan

---

## Pangkalahatang-ideya

Ipinapakilala sa kabanatang ito ang mga pangunahing kaalaman sa Azure Developer CLI (azd) . Matututuhan mo ang mga pangunahing konsepto, i-install ang mga tool, at i-deploy ang una mong application sa Azure.

> **Saklaw ng Pagsusuri:** Sinuri ang mga command sa kabanata batay sa `azd 1.37.2` noong Nobyembre.
> Ang hiwalay na [pagpapatunay sa mga sample noong Disyembre](../../examples/VALIDATION.md) ay gumagamit ng
> `azd 1.40.2` at may piling live na pagsusuri sa Azure, hindi lahat ng bahagi ng mga aralin.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang kabanatang ito, magagawa mong:
- Maunawaan kung ano ang Azure Developer CLI at kung paano ito naiiba sa Azure CLI
- I-install at i-configure ang AZD sa iyong platform
- I-deploy ang una mong application sa Azure gamit ang `azd up`
- Linisin ang mga resource gamit ang `azd down`

---

## 📚 Mga Aralin

| # | Aralin | Paglalarawan | Oras |
|---|--------|-------------|------|
| 1 | [Mga Pangunahing Kaalaman sa AZD](azd-basics.md) | Mga pangunahing konsepto, terminolohiya, at istruktura ng proyekto | 15 minuto |
| 2 | [Pag-install at Pag-setup](installation.md) | Mga gabay sa pag-install na partikular sa bawat platform | 10 minuto |
| 3 | [Ang Una Mong Proyekto](first-project.md) | Praktikal na pagsasanay: Mag-deploy ng web app sa Azure | 20 minuto |
| 4 | [Gamitin ang Sarili Mong App](bring-your-own-app.md) | Idagdag ang azd sa isang kasalukuyang proyekto mo | 15 minuto |
| 5 | [Mga Dev Container at Codespaces](dev-containers.md) | Mga azd environment na maaaring muling likhain gamit ang mga dev container | 15 minuto |

---

## ✅ Magsimula Dito: Suriin ang Iyong Setup

Bago ka magsimula, tiyaking handa na ang lokal mong makina para sa template ng Kabanata 1:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Kung may nawawalang tool na iulat ang script, ayusin muna ang mga iyon bago magpatuloy sa kabanata.

---

## 🚀 Mabilisang Pagsisimula

Patakbuhin ang mga Bash command na ito mula sa ugat ng repository habang tumatakbo ang Docker. Gamitin ang
pinananatiling lokal na Flask sample; naka-archive na ang mga mas lumang todo template.

```bash
# Check installation
azd version

# Authenticate for AZD
# Optional: az login if you plan to run Azure CLI commands directly
azd auth login

# Review and deploy the local sample
cd examples/container-app/simple-flask-api
azd up

# Verify before cleanup
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"

# Review the selected environment before confirming removal
azd down
```

Inaasahang tugon sa health check: HTTP 200 na may `"status": "healthy"`. Sundin ang
[gabay sa sample](../../../../examples/container-app/simple-flask-api) para sa mga pagsusuri sa CRUD.
Tiyaking naalis na ang mga resource sa Azure; huwag gawing default ang force o purge.

---

## ✅ Pamantayan ng Tagumpay

Pagkatapos makumpleto ang kabanatang ito, dapat magawa mong:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 Pag-navigate

| Direksyon | Kabanata |
|-----------|---------|
| **Susunod** | [Kabanata 2: Pag-develop na Inuuna ang AI](../chapter-02-ai-development/README.md) |
| **Lumaktaw sa** | [Kabanata 3: Configuration](../chapter-03-configuration/README.md) |

---

## 📖 Mga Kaugnay na Mapagkukunan

- [Mabilisang Gabay sa mga Command](../../resources/cheat-sheet.md)
- [Mga Madalas Itanong](../../resources/faq.md)
- [Talasalitaan](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->