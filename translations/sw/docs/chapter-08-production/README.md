# Sura ya 8: Miundo ya Uzalishaji na Biashara

**📚 Kozi**: [AZD For Beginners](../../README.md) | **⏱⏱ Muda**: Saa 2–3 | **⭐ Ugumu**: Ya juu

---

## Muhtasari

Sura hii inashughulikia miundo ya utumiaji iliyo tayari kwa biashara, uimarishaji wa usalama, ufuatiliaji na uboreshaji wa gharama kwa mzigo wa kazi wa AI wa uzalishaji.

Huu ni mwongozo wa marejeleo ya usanifu, si kiolezo kamili cha uzalishaji kinachoweza kutumika. Mifano haijumuishi maelezo ya ujumuishaji ambayo lazima uyaongeze na kuyajaribu katika programu yako; kusoma orodha hakuthibitishi kuwa mfumo uko tayari kwa uzalishaji.

> **Taarifa ya Foundry GA (2026-11-09):** Tumia `azd >= 1.37.0` na kifurushi cha `microsoft.foundry` 1.0 kilichopatikana kwa ujumla kwa mtiririko wa kazi wa Foundry; tathmini husakinishwa kando. Tazama [upeo wa toleo na uhamishaji](production-ai-practices.md#recent-release-changes-and-fixes) na [mfano wa pipeline iliyothibitishwa](production-ai-practices.md#cicd-pipeline-configuration). Huu ni ukaguzi wa nyaraka, si uthibitishaji wa utumiaji wa moja kwa moja au hali ya jumla ya GA kwa vipengele vya hiari vya onyesho la kuchungulia.

> **Ushahidi wa mfano (2026-12-10):** Tazama [rekodi ya uthibitishaji ya azd 1.40.2](../../examples/VALIDATION.md)
> kwa ukaguzi mahususi wa programu ya moja kwa moja na mapengo yaliyosalia. Ukaguzi huo
> hauthibitishi kuwa mfumo uko tayari kwa uzalishaji, una ustahimilivu, au unatumia miundo iliyo hapa.

## Malengo ya Kujifunza

Baada ya kukamilisha sura hii, utaweza:
- Kutumia programu zinazostahimili hitilafu katika maeneo mengi
- Kutumia miundo ya usalama ya biashara
- Kusanidi ufuatiliaji wa kina
- Kuboresha gharama kwa kiwango kikubwa
- Kusanidi pipeline za CI/CD kwa kutumia AZD

---

## 📚 Masomo

| # | Somo | Maelezo | Muda |
|---|--------|-------------|------|
| 1 | [Mbinu Bora za AI ya Uzalishaji](production-ai-practices.md) | Miundo ya utumiaji wa biashara | Dakika 90 |

---

## 🚀 Orodha ya Ukaguzi wa Uzalishaji

- [ ] Utumiaji katika maeneo mengi kwa ajili ya ustahimilivu
- [ ] Utambulisho unaodhibitiwa kwa uthibitishaji (hakuna funguo)
- [ ] Application Insights kwa ufuatiliaji
- [ ] Bajeti na arifa za gharama zimesanidiwa
- [ ] Uchanganuzi wa usalama umewashwa
- [ ] CI/Ujumuishaji wa pipeline ya CD
- [ ] Mpango wa urejeshaji baada ya janga

---

## 🏗️ Miundo ya Usanifu

### Muundo wa 1: AI ya huduma ndogo ndogo

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### Muundo wa 2: AI inayoendeshwa na matukio

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 Mbinu Bora za Usalama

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

## 💰 Uboreshaji wa Gharama

| Mkakati | Kizuizi Kikuu |
|----------|---------|
| Punguza hadi sifuri (Container Apps) | Inahitaji kichochezi kinachofaa; huduma nyingine bado zitatoza gharama |
| Tumia viwango vya matumizi kwa ajili ya uundaji | Linganisha bei za huduma zilizochaguliwa na mzigo wa kazi |
| Upimaji uliopangwa | Pima kupitia miundombinu inayotumika/otomatiki |
| Uhifadhi wa muda mrefu/uwezo uliotolewa | Ni pale tu inapoungwa mkono; ahadi zinaweza kuongeza gharama za uwezo usiotumika |

Tumia [muundo kamili wa rasilimali ya bajeti](production-ai-practices.md#2-cost-monitoring-and-budgets) ukiwa na tarehe halali ya kuanza, upeo wa utozaji, wapokeaji na ruhusa. Bajeti hutuma arifa; haizuii matumizi. Akiba hutegemea matumizi yaliyopimwa na asilimia zake hazijahakikishwa.

---

## 📊 Kusanidi Ufuatiliaji

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 Urambazaji

| Mwelekeo | Sura |
|-----------|---------|
| **Iliyotangulia** | [Sura ya 7: Utatuzi wa Matatizo](../chapter-07-troubleshooting/README.md) |
| **Kozi Imekamilika** | [Ukurasa wa Mwanzo wa Kozi](../../README.md) |

---

## 📖 Nyenzo Zinazohusiana

- [Mwongozo wa Mawakala wa AI](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [Suluhisho za Mawakala Wengi](../chapter-05-multi-agent/README.md)
- [Mfano wa Huduma Ndogo Ndogo](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->