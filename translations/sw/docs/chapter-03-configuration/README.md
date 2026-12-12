# Sura ya 3: Usanidi na Uthibitishaji

**📚 Kozi**: [AZD kwa Wanaoanza](../../README.md) | **⏱Muda**: Dakika 90–150, pamoja na mazoezi ya ujumuishaji | **⭐ Ugumu**: Wastani

---

## Muhtasari

Sura hii inashughulikia usanidi wa mazingira, mbinu za uthibitishaji na mbinu bora za usalama kwa matumizi ya Azure Developer CLI.

> **Wigo wa mapitio:** Amri za sura zilihakikiwa dhidi ya `azd 1.37.2` mnamo Novemba.
> Uthibitishaji tofauti wa sampuli wa [Desemba](../../examples/VALIDATION.md) hutumia
> `azd 1.40.2` na unajumuisha ukaguzi teule wa moja kwa moja wa Azure, si kila kipande cha somo.

## Malengo ya Kujifunza

Ukimaliza sura hii, utaweza:
- Kumudu mpangilio wa vipaumbele wa usanidi wa AZD
- Kusimamia mazingira mengi (maendeleo, majaribio, uzalishaji)
- Kutumia uthibitishaji salama kwa kutumia vitambulisho vinavyosimamiwa
- Kusanidi mipangilio mahususi kwa kila mazingira

---

## 📚 Masomo

| # | Somo | Maelezo | Muda |
|---|--------|-------------|------|
| 1 | [Mwongozo wa Usanidi](configuration.md) | Kuweka na kusimamia mazingira | Dakika 30 |
| 2 | [Uthibitishaji na Usalama](authsecurity.md) | Mbinu za vitambulisho vinavyosimamiwa na RBAC | Dakika 30 |

---

## 🚀 Anza Haraka

Tekeleza kutoka kwenye mzizi wa programu ya azd **ambayo tayari imeanzishwa**, si kutoka kwenye hazina ya kozi. Tumia majina ya mazingira ambayo hayajatumiwa ikiwa haya tayari yapo.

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

`SKU_NAME` ni ya mfano: huathiri miundombinu tu ikiwa kiolezo chako kitaitumia waziwazi. Thamani za kawaida za `azd env set` huhifadhiwa kwenye kifaa chako zikiwa maandishi ya kawaida; si hifadhi salama ya siri.

---

## 🔧 Mpangilio wa Vipaumbele vya Usanidi

Weka kando maeneo matatu tofauti ya usanidi: mapendeleo ya jumla (`azd config`), muundo wa mradi (`azure.yaml`), na thamani za kila mazingira (`azd env`). Bendera hubatilisha mipangilio inayoiunga mkono tu; hakuna mfumo wa jumla wa kufunika vigezo holela vya mazingira juu ya `azure.yaml` au Bicep.

---

## 🔐 Mbinu Bora za Usalama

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

## 🔗 Urambazaji

| Mwelekeo | Sura |
|-----------|---------|
| **Iliyotangulia** | [Sura ya 2: Uendelezaji wa AI](../chapter-02-ai-development/README.md) |
| **Inayofuata** | [Sura ya 4: Miundombinu](../chapter-04-infrastructure/README.md) |

---

## 📖 Nyenzo Zinazohusiana

- [Ukaguzi Kabla ya Usambazaji](../chapter-06-pre-deployment/README.md)
- [Utatuzi wa Matatizo](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->