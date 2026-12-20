# Kabanata 7: Pag-troubleshoot at Pag-debug

**📚 Kurso**: [AZD para sa mga Baguhan](../../README.md) | **⏱️ Tagal**: 1–1.5 oras | **⭐ Antas ng kahirapan**: Katamtaman

---

## Pangkalahatang-ideya

Tinutulungan ka ng kabanatang ito na tukuyin at lutasin ang mga karaniwang problema kapag gumagamit ng Azure Developer CLI. Mula sa mga pagkabigo sa deployment hanggang sa mga problemang partikular sa AI.

> **Saklaw ng pagsusuri:** Sinuri ang gabay sa mga command ng kabanata batay sa `azd 1.37.2`
> noong Nobyembre. Ang hiwalay na [pagpapatunay sa sample noong Disyembre](../../examples/VALIDATION.md)
> ay gumagamit ng `azd 1.40.2` at nagtatala ng mga aktuwal na pagkabigo at limitasyon ng serbisyo.
> Palitan ang mga halimbawang pangalan at ID ng resource; huwag kailanman mag-publish ng hilaw na pribadong diagnostic data.

## Mga Layunin sa Pagkatuto

Matapos makumpleto ang kabanatang ito, magagawa mong:
- Tukuyin ang mga karaniwang pagkabigo sa deployment ng AZD
- Mag-debug ng mga problema sa pagpapatotoo at pahintulot
- Lutasin ang mga problema sa koneksyon ng mga serbisyo ng AI
- Gamitin ang Azure Portal at CLI sa pag-troubleshoot

---

## 📚 Mga Aralin

| # | Aralin | Paglalarawan | Oras |
|---|--------|-------------|------|
| 1 | [Mga Karaniwang Problema](common-issues.md) | Mga problemang madalas maranasan | 30 min |
| 2 | [Gabay sa Pag-debug](debugging.md) | Mga estratehiya sa pag-debug, sunod-sunod na hakbang | 45 min |
| 3 | [Pag-troubleshoot ng AI](ai-troubleshooting.md) | Mga problemang partikular sa AI | 30 min |

---

## 🚨 Mabilisang Pag-aayos

### Mga Problema sa Pagpapatotoo
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### Mga Pagkabigo sa Paglalaan
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### Mga Salungatan sa Resource
Suriin muna ang kasalukuyang resource at mga error sa deployment. Huwag magtanggal ng nakabahagi o production na environment para lutasin ang salungatan sa pangalan. Para sa isang **bagong environment na maaaring itapon**, gumamit ng natatanging pangalan:

```bash
azd env new different-name
azd up
```

### Lumampas sa Quota
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

Ang pagpapalit sa `AZURE_LOCATION` ay hindi naglilipat ng mga kasalukuyang resource at maaaring magdulot ng mga salungatan sa lokasyon kapag muling nag-deploy.

---

## 📋 Sanggunian sa mga Error Code

| Error | Sanhi | Solusyon |
|-------|-------|----------|
| `AuthenticationError` | Hindi naka-sign in | `azd auth login` |
| `ResourceNotFound` | Nawawalang resource | Suriin ang mga pangalan ng resource |
| `QuotaExceeded` | Mga limitasyon ng subscription | Humiling ng pagtaas ng quota |
| `InvalidTemplate` | Error sa syntax ng Bicep | `az bicep build` |
| `Conflict` | Umiiral na ang resource | Gumamit ng bagong pangalan o magtanggal |
| `Forbidden` | Hindi sapat ang mga pahintulot | Suriin ang mga tungkulin sa RBAC |

---

## 🔄 Pag-reset at Pagbawi

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

Nagtatanggal ng data ang hard reset at maaaring magbago ang mga endpoint. Gumawa muna ng backup at suriin ang mga prompt para sa interactive na pagtanggal. `--force --purge` angkop lamang ito sa mga environment na maaaring itapon kapag nilalayong magsagawa ng hindi na maibabalik na pagtanggal.

---

## 🔗 Pag-navigate

| Direksyon | Kabanata |
|-----------|---------|
| **Nakaraan** | [Kabanata 6: Bago ang Deployment](../chapter-06-pre-deployment/README.md) |
| **Susunod** | [Kabanata 8: Production](../chapter-08-production/README.md) |

---

## 📖 Mga Kaugnay na Mapagkukunan

- [Mga Pagsusuri Bago ang Deployment](../chapter-06-pre-deployment/preflight-checks.md)
- [Gabay sa Configuration](../chapter-03-configuration/configuration.md)
- [Mga Isyu sa GitHub ng AZD](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->