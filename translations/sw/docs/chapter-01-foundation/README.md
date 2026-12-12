# Sura ya 1: Misingi na Mwanzo wa Haraka

**📚 Kozi**: [AZD kwa Wanaoanza](../../README.md) | **⏱Muda**: Dakika 75–120, ikijumuisha utumaji wa kwanza; mazoezi ya ziada huchukua muda zaidi | **⭐ Ugumu**: Mwanzo

---

## Muhtasari

Sura hii inatanguliza Azure Developer CLI (azd) na misingi yake. Utajifunza dhana kuu, kusakinisha zana, na kupeleka programu yako ya kwanza kwenye Azure.

> **Wigo wa ukaguzi:** Amri za sura hii zilikaguliwa kwa kutumia `azd 1.37.2` mnamo Novemba.
> Uthibitishaji tofauti wa sampuli wa [Desemba](../../examples/VALIDATION.md) unatumia
> `azd 1.40.2` na unajumuisha ukaguzi teule wa moja kwa moja wa Azure, si kila kipande cha somo.

## Malengo ya Kujifunza

Baada ya kukamilisha sura hii, utaweza:
- Kuelewa Azure Developer CLI ni nini na jinsi inavyotofautiana na Azure CLI
- Kusakinisha na kusanidi AZD kwenye mfumo wako
- Kupeleka programu yako ya kwanza kwenye Azure kwa kutumia `azd up`
- Kusafisha rasilimali kwa kutumia `azd down`

---

## 📚 Masomo

| # | Somo | Maelezo | Muda |
|---|--------|-------------|------|
| 1 | [Misingi ya AZD](azd-basics.md) | Dhana kuu, istilahi na muundo wa mradi | Dakika 15 |
| 2 | [Usakinishaji na Usanidi](installation.md) | Miongozo ya usakinishaji mahususi kwa kila mfumo | Dakika 10 |
| 3 | [Mradi Wako wa Kwanza](first-project.md) | Mazoezi ya vitendo: Peleka programu ya wavuti kwenye Azure | Dakika 20 |
| 4 | [Leta Programu Yako Mwenyewe](bring-your-own-app.md) | Ongeza azd kwenye mradi uliopo tayari | Dakika 15 |
| 5 | [Dev Containers na Codespaces](dev-containers.md) | Mazingira ya azd yanayoweza kuundwa upya kwa kutumia dev containers | Dakika 15 |

---

## ✅ Anza Hapa: Thibitisha Usanidi Wako

Kabla ya kuanza, hakikisha kuwa mashine yako ya ndani iko tayari kutumia kiolezo cha Sura ya 1:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Ikiwa hati ya amri inaripoti kuwa zana hazipo, zisakinishe kwanza kisha uendelee na sura hii.

---

## 🚀 Mwanzo wa Haraka

Tekeleza amri hizi za Bash kutoka kwenye mzizi wa hazina huku Docker ikiendeshwa. Tumia
sampuli ya Flask ya ndani inayodumishwa; violezo vya zamani vya todo vimehifadhiwa kwenye kumbukumbu.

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

Jibu la afya linalotarajiwa: HTTP 200 na `"status": "healthy"`. Fuata
[mwongozo wa sampuli](../../../../examples/container-app/simple-flask-api) kwa ukaguzi wa CRUD.
Thibitisha kuwa rasilimali zimeondolewa kwenye Azure; usitumie force au purge kama chaguo-msingi.

---

## ✅ Vigezo vya Mafanikio

Baada ya kukamilisha sura hii, unapaswa kuweza:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 Urambazaji

| Mwelekeo | Sura |
|-----------|---------|
| **Inayofuata** | [Sura ya 2: Uendelezaji Unaotanguliza AI](../chapter-02-ai-development/README.md) |
| **Ruka hadi** | [Sura ya 3: Usanidi](../chapter-03-configuration/README.md) |

---

## 📖 Nyenzo Zinazohusiana

- [Muhtasari wa Amri](../../resources/cheat-sheet.md)
- [Maswali Yanayoulizwa Mara kwa Mara](../../resources/faq.md)
- [Kamusi ya Istilahi](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->