# 7. Yhteenveto ja seuraavat vaiheet

> [!TIP]
> **TÄRKEIMMÄT OPIT OVAT**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. Mitä sait aikaan

Onnittelut! Tässä työpajassa onnistuit:

| Moduuli | Saavutus |
|:---|:---|
| **Moduuli 1** | Tutustuit Azure Developer CLI:hin ja valitsit tekoälymallin |
| **Moduuli 2** | Otit käyttöön ja validoit kokonaisen tekoälyagenttiratkaisun |
| **Moduuli 3** | Purit mallin osiin ymmärtääksesi sen arkkitehtuurin |
| **Moduuli 4** | Tutustuit `azure.yaml` konfiguraatioon ja elinkaarikoukkuihin |
| **Moduuli 5** | Mukautit mallin omaan käyttötarkoitukseesi |
| **Moduuli 6** | Purit infrastruktuurin turvallisesti ja hallitsit resursseja |

---

## 2. Keskeiset hallitsemasi käsitteet

### Azure Developer CLI (azd)
- `azd init` - Alusta projekteja malleista
- `azd up` - Valmistele resurssit ja ota ne käyttöön yhdellä komennolla
- `azd env` - Hallitse ympäristömuuttujia
- `azd down` - Siivoa resurssit turvallisesti

### AZD-mallin rakenne
- `azure.yaml` - Konfigurointi- ja käyttöönottokoukut
- `infra/` - Bicep-infrastruktuuri koodina
- `src/` - Sovelluksen lähdekoodi
- `scripts/` - Automaatio- ja asennuskomentosarjat

### Microsoft Foundryn ominaisuudet
- Tekoälyagenttipalvelu älykkäitä avustajia varten
- File Search ja Azure AI Search tiedon hakuun
- Sisäänrakennettu jäljitys, valvonta ja arviointi
- Red teaming tekoälyn turvallisuuden validointiin

---

## 3. Jatka oppimismatkaasi

### Suositellut seuraavat vaiheet

| Polku | Resurssi | Aika |
|:---|:---|:---|
| **Suorita kurssi** | [AZD for Beginners -opetuskokonaisuus](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | Omaan tahtiin |
| **Kokeile toista mallia** | [Microsoft Foundry -mallit](https://ai.azure.com/templates) | 1–2 tuntia |
| **Syväsukellus** | [Azure Developer CLI -dokumentaatio](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | Jatkuvaa |
| **Yhteisö** | [Azure Discord](https://aka.ms/foundry/discord) | Liity jo tänään! |

### Seuraavaksi kokeiltavia malleja

1. **[Aloita tekoälykeskustelulla](https://github.com/Azure-Samples/get-started-with-ai-chat)** - Peruskeskustelu omien tietojesi pohjalta
2. **[Azure Search OpenAI Demo](https://github.com/Azure-Samples/azure-search-openai-demo)** - Edistyneet RAG-mallit
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - Yritystason vähittäiskaupan käyttötapaukset

---

## 4. Työpajan haaste

Oletko valmis testaamaan taitojasi? Kokeile näitä haasteita:

| Haaste | Kuvaus | Vaikeustaso |
|:---|:---|:---|
| **1. Usean agentin käyttötapaus** | Ota ratkaisu käyttöön ja mukauta sitä toiselle toimialalle (esim. terveydenhuolto, rahoitus) | ⭐⭐ |
| **2. Mukautettu tietämyskanta** | Lisää omia datatiedostoja ja luo mukautettu hakuindeksi | ⭐⭐⭐ |
| **3. Tuotantoonvienti** | Määritä CI//CD GitHub Actionsilla käyttäen `azd pipeline config` | ⭐⭐⭐⭐ |

---

## 5. Anna palautetta

Palautteesi auttaa meitä parantamaan tätä työpajaa!

- **GitHub-ongelmat**: [Anna palautetta](https://github.com/microsoft/azd-for-beginners/issues) - lisää tunnisteeksi `Workshop`
- **Discord**: Liity [Microsoft Foundry Discord](https://aka.ms/foundry/discord) - kirjoita kanavalle `#get-help`
- **Osallistuminen**: Auta parantamaan työpajaa lähettämällä pull requesteja!

---

## Kiitos! 🎉

Kiitos, että suoritit AZD for AI Developers -työpajan. Toivomme, että tämä kokemus on antanut sinulle taidot ja itseluottamuksen tekoälysovellusten rakentamiseen ja käyttöönottoon Azuressa.

**Jatka rakentamista ja oppimista – tervetuloa Azure AI -kehittäjäyhteisöön!**

---

| | |
|:---|:---|
| **📚 Kurssin etusivu** | [AZD for Beginners](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 Dokumentaatio** | [Azure Developer CLI -dokumentaatio](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ Tekoälymallit** | [Microsoft Foundry -mallit](https://ai.azure.com/templates) |
| **💬 Yhteisö** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->