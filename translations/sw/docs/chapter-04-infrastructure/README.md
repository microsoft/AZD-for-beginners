# Sura ya 4: Miundombinu kama Msimbo na Usambazaji

**📚 Kozi**: [AZD For Beginners](../../README.md) | **⏱️ Muda**: Saa 2–3 za kusoma; tenga muda wa ziada kwa mazoezi ya usambazaji | **⭐ Ugumu**: Wastani

---

## Muhtasari

Sura hii inahusu Miundombinu kama Msimbo (IaC) na miundo ya Bicep, utoaji wa rasilimali, na mikakati ya usambazaji kwa kutumia Azure Developer CLI.

> **Wigo wa mapitio:** Amri za sura hii zilipitiwa kulingana na `azd 1.37.2` mnamo Novemba.
> Uthibitishaji tofauti wa sampuli wa [Uthibitishaji wa sampuli wa Desemba](../../examples/VALIDATION.md) hutumia
> `azd 1.40.2` na unajumuisha ukaguzi teule wa Azure wa moja kwa moja, si kila kipande cha somo.

## Malengo ya Kujifunza

Baada ya kukamilisha sura hii, utaweza:
- Kuelewa muundo na sintaksia ya violezo vya Bicep
- Kutoa rasilimali za Azure kwa kutumia `azd provision`
- Kusambaza programu kwa kutumia `azd deploy`
- Kutumia mikakati ya usambazaji ya blue-green na rolling

---

## 📚 Masomo

| # | Somo | Maelezo | Muda |
|---|--------|-------------|------|
| 1 | [Kutoa Rasilimali](provisioning.md) | Usimamizi wa rasilimali za Azure kwa AZD | Dakika 45 |
| 2 | [Mwongozo wa Usambazaji](deployment-guide.md) | Mikakati ya usambazaji wa programu | Dakika 45 |
| 3 | [Kuandika Kiolezo Chako Mwenyewe](custom-templates.md) | Kuunda na kuchapisha violezo vya azd vinavyoweza kutumika tena | Dakika 30 |

---

## 🚀 Anza Haraka

Kutoka kwenye mzizi wa hazina, tumia sampuli ya Flask inayotunzwa huku Docker ikiwa inaendeshwa.
Kagua kwanza, kisha toa rasilimali na usambaze katika mazingira uliyochagua ya kujifunzia pekee.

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

Vinginevyo, `azd up` huunganisha utoaji wa rasilimali na usambazaji; usiiendeshe kama
Hatua ya ziada inayohitajika. Baada ya uthibitishaji, kagua `azd down` na uthibitishe
kuondolewa kwa rasilimali za mazingira yaliyochaguliwa.

---

## 📁 Muundo wa Mradi wa AZD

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

## 🔧 Amri Muhimu

| Amri | Maelezo |
|---------|-------------|
| `azd init` | Anzisha mradi |
| `azd provision` | Unda rasilimali za Azure |
| `azd deploy` | Sambaza msimbo wa programu |
| `azd up` | toa rasilimali + sambaza |
| `azd down` | Kagua na ufute rasilimali zinazosimamiwa za mazingira yaliyochaguliwa |

---

## 🔗 Urambazaji

| Mwelekeo | Sura |
|-----------|---------|
| **Iliyotangulia** | [Sura ya 3: Usanidi](../chapter-03-configuration/README.md) |
| **Inayofuata** | [Sura ya 5: Suluhisho za Mawakala Wengi](../chapter-05-multi-agent/README.md) |

---

## 📖 Nyenzo Zinazohusiana

- [Ukaguzi Kabla ya Usambazaji](../chapter-06-pre-deployment/README.md)
- [Mifano ya Container App](../../examples/container-app/README.md)
- [Mfano wa Programu ya Hifadhidata](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->