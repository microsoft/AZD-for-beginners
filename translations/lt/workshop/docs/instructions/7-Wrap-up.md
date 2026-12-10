# 7. Apibendrinimas ir tolesni žingsniai

> [!TIP]
> **SVARBIAUSIOS IŠVADOS**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. Ką nuveikėte

Sveikiname! Šiame praktiniame seminare sėkmingai:

| Modulis | Pasiekimas |
|:---|:---|
| **1 modulis** | Susipažinote su Azure Developer CLI ir pasirinkote DI šabloną |
| **2 modulis** | Įdiegėte ir patvirtinote, kad veikia visas DI agentų sprendimas |
| **3 modulis** | Išskaidėte šabloną, kad suprastumėte jo architektūrą |
| **4 modulis** | Išnagrinėjote `azure.yaml` konfigūraciją ir gyvavimo ciklo kablius |
| **5 modulis** | Pritaikėte šabloną savo scenarijui |
| **6 modulis** | Saugiai pašalinote infrastruktūrą ir valdėte išteklius |

---

## 2. Įsisavintos pagrindinės sąvokos

### Azure Developer CLI (azd)
- `azd init` – inicijuokite projektus pagal šablonus
- `azd up` – paruoškite išteklius ir įdiekite viena komanda
- `azd env` – tvarkykite aplinkos kintamuosius
- `azd down` – saugiai išvalykite išteklius

### AZD šablono struktūra
- `azure.yaml` – konfigūracijos ir diegimo kabliai
- `infra/` – „Bicep“ infrastruktūra kaip kodas
- `src/` – programos šaltinio kodas
- `scripts/` – automatizavimo ir sąrankos scenarijai

### „Microsoft Foundry“ galimybės
- DI agentų tarnyba išmaniesiems asistentams
- Failų paieška ir „Azure AI Search“ žinių paieškai
- Įtaisytasis sekimas, stebėsena ir vertinimas
- Komandinis DI saugos patikrinimas

---

## 3. Tęskite mokymosi kelionę

### Rekomenduojami tolesni žingsniai

| Kelias | Išteklius | Trukmė |
|:---|:---|:---|
| **Užbaikite kursą** | [AZD pradedantiesiems skirta mokymo programa](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | Savo tempu |
| **Išbandykite kitą šabloną** | [„Microsoft Foundry“ šablonai](https://ai.azure.com/templates) | 1–2 val. |
| **Išsami pažintis** | [„Azure Developer CLI“ dokumentacija](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | Nuolat |
| **Bendruomenė** | [„Azure“ „Discord“](https://aka.ms/foundry/discord) | Prisijunkite šiandien! |

### Siūlomi išbandyti šablonai

1. **[Pradėkite naudoti DI pokalbius](https://github.com/Azure-Samples/get-started-with-ai-chat)** – paprastas pokalbis su jūsų duomenimis
2. **[„Azure Search“ ir „OpenAI“ demonstracija](https://github.com/Azure-Samples/azure-search-openai-demo)** – pažangūs RAG šablonai
3. **[„Contoso“ pokalbiai](https://github.com/Azure-Samples/contoso-chat)** – mažmeninės prekybos scenarijai įmonėms

---

## 4. Praktinio seminaro iššūkis

Norite išbandyti savo įgūdžius? Pamėginkite įveikti šiuos iššūkius:

| Iššūkis | Aprašas | Sudėtingumas |
|:---|:---|:---|
| **1. Kelių agentų scenarijus** | Įdiekite ir pritaikykite kitai sričiai (pvz., sveikatos priežiūrai ar finansams) | ⭐⭐ |
| **2. Tinkinta žinių bazė** | Pridėkite savo duomenų failus ir sukurkite tinkintą paieškos indeksą | ⭐⭐⭐ |
| **3. Diegimas gamybinėje aplinkoje** | Nustatykite CI/CD naudodami „GitHub Actions“ ir `azd pipeline config` | ⭐⭐⭐⭐ |

---

## 5. Pasidalykite atsiliepimais

Jūsų atsiliepimai padeda mums tobulinti šį praktinį seminarą!

- **„GitHub“ problemos**: [Pateikite atsiliepimą](https://github.com/microsoft/azd-for-beginners/issues) – pridėkite žymą `Workshop`
- **„Discord“**: prisijunkite prie [„Microsoft Foundry“ „Discord“](https://aka.ms/foundry/discord) – rašykite kanale `#get-help`
- **Prisidėjimas**: padėkite tobulinti praktinį seminarą pateikdami pakeitimų užklausas!

---

## Ačiū! 🎉

Dėkojame, kad baigėte praktinį seminarą „AZD for AI Developers“. Tikimės, kad įgijote įgūdžių ir pasitikėjimo, reikalingų kuriant ir diegiant DI programas „Azure“.

**Kurkite, mokykitės ir sveiki prisijungę prie „Azure“ DI kūrėjų bendruomenės!**

---

| | |
|:---|:---|
| **📚 Kurso pradžios puslapis** | [AZD pradedantiesiems](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 Dokumentacija** | [„Azure Developer CLI“ dokumentacija](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ DI šablonai** | [„Microsoft Foundry“ šablonai](https://ai.azure.com/templates) |
| **💬 Bendruomenė** | [„Azure“ „Discord“](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->