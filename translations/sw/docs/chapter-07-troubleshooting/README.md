# Sura ya 7: Utatuzi wa Matatizo na Hitilafu

**📚 Kozi**: [AZD Kwa Wanaoanza](../../README.md) | **⏱Muda**: Saa 1–1.5 | **⭐ Ugumu**: Wastani

---

## Muhtasari

Sura hii inakusaidia kutambua na kutatua matatizo ya kawaida unapotumia Azure Developer CLI. Inashughulikia kila kitu kuanzia hitilafu za uwekaji hadi matatizo mahususi ya AI.

> **Wigo wa ukaguzi:** Mwongozo wa amri katika sura hii ulikaguliwa kwa kuzingatia `azd 1.37.2`
> mwezi Novemba. Uthibitishaji tofauti wa sampuli za [Desemba](../../examples/VALIDATION.md)
> unatumia `azd 1.40.2` na kurekodi hitilafu halisi za huduma na mipaka yake.
> Badilisha majina na vitambulisho vya rasilimali za mfano; usichapishe kamwe taarifa ghafi za uchunguzi wa faragha.

## Malengo ya Kujifunza

Baada ya kukamilisha sura hii, utaweza:
- Kutambua hitilafu za kawaida za uwekaji wa AZD
- Kutatua matatizo ya uthibitishaji na ruhusa
- Kutatua matatizo ya muunganisho wa huduma za AI
- Kutumia Azure Portal na CLI kutatua matatizo

---

## 📚 Masomo

| # | Somo | Maelezo | Muda |
|---|--------|-------------|------|
| 1 | [Matatizo ya Kawaida](common-issues.md) | Matatizo yanayotokea mara nyingi | Dakika 30 |
| 2 | [Mwongozo wa Utatuzi](debugging.md) | Mikakati ya hatua kwa hatua ya utatuzi | Dakika 45 |
| 3 | [Utatuzi wa AI](ai-troubleshooting.md) | Matatizo mahususi ya AI | Dakika 30 |

---

## 🚨 Marekebisho ya Haraka

### Matatizo ya Uthibitishaji
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### Hitilafu za Utoaji wa Rasilimali
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### Migongano ya Rasilimali
Kagua kwanza rasilimali iliyopo na hitilafu za uwekaji. Usifute mazingira ya pamoja au ya uzalishaji ili kutatua mgongano wa majina. Kwa **mazingira mapya yanayoweza kutupwa**, tumia jina la kipekee:

```bash
azd env new different-name
azd up
```

### Kikomo cha Kiasi Kimezidishwa
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

Kubadilisha `AZURE_LOCATION` hakuhamishi rasilimali zilizopo na kunaweza kusababisha migongano ya maeneo wakati wa kupeleka tena.

---

## 📋 Marejeleo ya Misimbo ya Hitilafu

| Hitilafu | Sababu | Suluhisho |
|-------|-------|----------|
| `AuthenticationError` | Hujaingia | `azd auth login` |
| `ResourceNotFound` | Rasilimali haipo | Kagua majina ya rasilimali |
| `QuotaExceeded` | Vikomo vya usajili | Omba ongezeko la kiwango |
| `InvalidTemplate` | Hitilafu ya sintaksia ya Bicep | `az bicep build` |
| `Conflict` | Rasilimali ipo | Tumia jina jipya au ufute |
| `Forbidden` | Ruhusa hazitoshi | Kagua majukumu ya RBAC |

---

## 🔄 Kuweka Upya na Urejeshaji

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

Kuweka upya kwa nguvu hufuta data na kunaweza kubadilisha vituo vya mwisho. Hifadhi nakala kwanza na ukague vidokezo shirikishi vya ufutaji. `--force --purge` inafaa tu kwa mazingira yanayoweza kutupwa pale ambapo ufutaji usioweza kutenduliwa unakusudiwa.

---

## 🔗 Urambazaji

| Mwelekeo | Sura |
|-----------|---------|
| **Iliyotangulia** | [Sura ya 6: Kabla ya Uwekaji](../chapter-06-pre-deployment/README.md) |
| **Inayofuata** | [Sura ya 8: Uzalishaji](../chapter-08-production/README.md) |

---

## 📖 Nyenzo Zinazohusiana

- [Ukaguzi wa Kabla ya Uwekaji](../chapter-06-pre-deployment/preflight-checks.md)
- [Mwongozo wa Usanidi](../chapter-03-configuration/configuration.md)
- [Masuala ya AZD kwenye GitHub](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->