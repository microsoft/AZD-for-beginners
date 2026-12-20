# Kabanata 3: Configuration at Authentication

**📚 Kurso**: [AZD For Beginners](../../README.md) | **⏱️ Tagal**: 90–150 minuto kasama ang pagsasanay sa integration | **⭐ Antas ng Hirap**: Katamtaman

---

## Pangkalahatang-ideya

Saklaw ng kabanatang ito ang configuration ng environment, mga pattern ng authentication, at pinakamahuhusay na kagawian sa seguridad para sa mga deployment ng Azure Developer CLI.

> **Saklaw ng pagsusuri:** Sinuri ang mga command ng kabanata batay sa `azd 1.37.2` noong Nobyembre.
> Ang hiwalay na [pagpapatunay sa mga sample noong Disyembre](../../examples/VALIDATION.md) ay gumagamit ng
> `azd 1.40.2` at may kasamang piling live na pagsusuri sa Azure, hindi lahat ng fragment ng aralin.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang kabanatang ito, magagawa mong:
- Mahusay na gamitin ang hierarchy ng configuration ng AZD
- Pamahalaan ang maraming environment (dev, staging, prod)
- Magpatupad ng ligtas na authentication gamit ang mga managed identity
- Mag-configure ng mga setting na partikular sa bawat environment

---

## 📚 Mga Aralin

| # | Aralin | Paglalarawan | Oras |
|---|--------|-------------|------|
| 1 | [Gabay sa Configuration](configuration.md) | Pagse-set up at pamamahala ng environment | 30 minuto |
| 2 | [Authentication at Seguridad](authsecurity.md) | Mga pattern ng managed identity at RBAC | 30 minuto |

---

## 🚀 Mabilis na Pagsisimula

Patakbuhin mula sa root directory ng isang **nasimulan nang azd application**, hindi sa repository ng kurso. Gumamit ng mga hindi pa ginagamit na pangalan ng environment kung ginagamit na ang mga ito.

```bash
# Create multiple environments
azd env new dev
azd env new staging
azd env new prod

# Switch environments
azd env select prod

# Set environment variables
azd env set AZURE_LOCATION eastus
azd env set SKU_NAME P1v3

# View configuration
azd env get-values
```

`SKU_NAME` ay para lamang sa paglalarawan: maaapektuhan lang nito ang imprastraktura kung tahasang ginagamit ito ng iyong template. Ang mga karaniwang `azd env set` value ay lokal na sine-save bilang plaintext; hindi ligtas na imbakan ng mga lihim ang mga ito.

---

## 🔧 Hierarchy ng Configuration

Panatilihing magkakahiwalay ang tatlong magkaibang bahagi ng configuration: mga pandaigdigang kagustuhan (`azd config`), istruktura ng proyekto (`azure.yaml`), at mga value para sa bawat environment (`azd env`). Ino-override lang ng mga flag ang mga setting na talagang sinusuportahan ng mga ito; walang pangkalahatang overlay ng mga arbitraryong variable ng environment papunta sa `azure.yaml` o Bicep.

---

## 🔐 Pinakamahuhusay na Kagawian sa Seguridad

```bash
# Runtime managed identity must be enabled in infrastructure and granted RBAC.
# To authenticate azd itself on an Azure host with an assigned identity:
# azd auth login --managed-identity

# Check AZD authentication status
azd auth login --check-status

# Optional: verify Azure CLI context if you plan to run az commands
az account show

# Re-authenticate if needed
azd auth login

# Optional: refresh Azure CLI authentication for az commands
az login
```

---

## 🔗 Nabigasyon

| Direksyon | Kabanata |
|-----------|---------|
| **Nakaraan** | [Kabanata 2: Pagbuo ng AI](../chapter-02-ai-development/README.md) |
| **Susunod** | [Kabanata 4: Imprastraktura](../chapter-04-infrastructure/README.md) |

---

## 📖 Mga Kaugnay na Mapagkukunan

- [Mga Pagsusuri Bago ang Deployment](../chapter-06-pre-deployment/README.md)
- [Pag-troubleshoot](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->