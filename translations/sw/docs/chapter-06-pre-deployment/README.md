# Sura ya 6: Upangaji na Uthibitishaji Kabla ya Usambazaji

**📚 Kozi**: [AZD kwa Wanaoanza](../../README.md) | **⏱Muda**: Saa 2–4 za kusoma; muda wa ziada kwa maabara yaliyorekebishwa | **⭐ Utata**: Wastani–Juu

---

## Muhtasari

Sura hii inashughulikia hatua muhimu za upangaji na uthibitishaji kabla ya kusambaza programu yako. Jifunze kuepuka makosa ya gharama kubwa kwa kupanga uwezo ipasavyo, kuchagua SKU, na kufanya ukaguzi wa awali.

> **Wigo wa mapitio:** Mwongozo wa amri za sura ulipitiwa kulingana na `azd 1.37.2`
> mwezi wa Novemba. Uthibitishaji tofauti wa sampuli ya [Desemba](../../examples/VALIDATION.md)
> hutumia `azd 1.40.2` na unaonyesha kuwa hakikisho na mgao wa kiasi si nafasi zilizohifadhiwa za uwezo. Vipande virefu vya masomo si miradi kamili ya usambazaji.
> Vipande virefu vya masomo si miradi kamili ya usambazaji.

## Malengo ya Kujifunza

Baada ya kukamilisha sura hii, utaweza:
- Kufanya ukaguzi wa awali kabla ya usambazaji
- Kupanga uwezo na kukadiria mahitaji ya rasilimali
- Kuchagua SKU zinazofaa ili kuboresha gharama
- Kusanidi Application Insights kwa ajili ya ufuatiliaji
- Kuelewa mifumo ya uratibu wa mawakala wengi na mahitaji yake ya usambazaji

---

## 📚 Masomo

| # | Somo | Maelezo | Muda |
|---|--------|-------------|------|
| 1 | [Ukaguzi wa Awali](preflight-checks.md) | Thibitisha usanidi kabla ya usambazaji | Dakika 15 |
| 2 | [Upangaji wa Uwezo](capacity-planning.md) | Kadiria mahitaji ya rasilimali | Dakika 20 |
| 3 | [Uteuzi wa SKU](sku-selection.md) | Chagua viwango vya bei vinavyofaa | Dakika 15 |
| 4 | [Application Insights](application-insights.md) | Sanidi ufuatiliaji | Dakika 20 |
| 5 | [Mifumo ya Uratibu](coordination-patterns.md) | Muundo wa hali ya juu wa upangaji wa mawakala wengi | Dakika 60–75 |

---

## 🚀 Anza Haraka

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

## ☑️ Orodha Hakiki ya Kabla ya Usambazaji

### Kabla ya `azd provision`

- [ ] Mgao wa kiasi wa eneo umethibitishwa
- [ ] SKU zimechaguliwa ipasavyo
- [ ] Makadirio ya gharama yamepitiwa
- [ ] Mkataba wa majina unatumika kwa uthabiti
- [ ] Usalama/RBAC imesanidiwa

### Kabla ya `azd deploy`

- [ ] Vigezo vya mazingira vimewekwa
- [ ] Siri zimehifadhiwa kwenye Key Vault
- [ ] Mifuatano ya muunganisho imethibitishwa
- [ ] Ukaguzi wa hali umesanidiwa

---

## 💰 Mwongozo wa Uteuzi wa SKU

| Mzigo wa kazi | Uendelezaji | Uzalishaji |
|----------|-------------|------------|
| Container Apps | Matumizi | Matumizi au wasifu maalum wa mzigo wa kazi, kulingana na mzigo uliopimwa |
| App Service | B1/B2 | P1v3+ |
| Miundo ya Azure OpenAI | Aina ya usambazaji inayotumika ya malipo kulingana na matumizi | Malipo kulingana na matumizi au upitishaji uliotengwa; modeli hutegemea/eneo |
| AI Search | Bila malipo/Basic ndani ya vikomo | Kiwango cha Basic au Standard kilichopimwa kulingana na faharasa, nakala na mzigo wa hoja |

---

## 🔗 Urambazaji

| Mwelekeo | Sura |
|-----------|---------|
| **Iliyotangulia** | [Sura ya 5: Mawakala Wengi](../chapter-05-multi-agent/README.md) |
| **Inayofuata** | [Sura ya 7: Utatuzi wa Matatizo](../chapter-07-troubleshooting/README.md) |

---

## 📖 Nyenzo Zinazohusiana

- [Mwongozo wa Usanidi](../chapter-03-configuration/configuration.md)
- [Mwongozo wa Usambazaji](../chapter-04-infrastructure/deployment-guide.md)
- [Matatizo ya Kawaida](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->