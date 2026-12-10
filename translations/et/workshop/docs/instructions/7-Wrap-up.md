# 7. Kokkuvõte ja järgmised sammud

> [!TIP]
> **PEAMISED MÕTTED ON**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. Mida saavutasid

Palju õnne! Selles töötoas õnnestus sul:

| Moodul | Saavutus |
|:---|:---|
| **Moodul 1** | Tutvuda Azure Developer CLI-ga ja valida tehisintellekti mall |
| **Moodul 2** | Juurutada ja valideerida terviklik tehisintellekti agentide lahendus |
| **Moodul 3** | Võtta mall osadeks, et mõista selle arhitektuuri |
| **Moodul 4** | Tutvuda `azure.yaml` konfiguratsiooni ja elutsükli konksudega |
| **Moodul 5** | Kohandada malli enda kasutusjuhtumi jaoks |
| **Moodul 6** | Eemaldada taristu turvaliselt ja hallata ressursse |

---

## 2. Omandatud põhimõisted

### Azure Developer CLI (azd)
- `azd init` - Algata projekte mallide põhjal
- `azd up` - Valmista ette ja juuruta ühe käsuga
- `azd env` - Halda keskkonnamuutujaid
- `azd down` - Puhasta ressursid turvaliselt

### AZD malli struktuur
- `azure.yaml` - Konfigureerimis- ja juurutuskonksud
- `infra/` - Bicepi taristu koodina
- `src/` - Rakenduse lähtekood
- `scripts/` - Automatiseerimis- ja seadistusskriptid

### Microsoft Foundry võimalused
- AI Agenti teenus nutikate assistentide loomiseks
- Failiotsing ja Azure AI Search teadmiste leidmiseks
- Sisseehitatud jälgimine, seire ja hindamine
- Red teaming tehisintellekti ohutuse valideerimiseks

---

## 3. Jätka oma õpiteekonda

### Soovitatavad järgmised sammud

| Õpitee | Ressurss | Aeg |
|:---|:---|:---|
| **Läbi terve kursus** | [AZD algajatele õppekava](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | Oma tempos |
| **Proovi mõnda teist malli** | [Microsoft Foundry mallid](https://ai.azure.com/templates) | 1–2 tundi |
| **Süvitsi tutvumine** | [Azure Developer CLI dokumentatsioon](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | Pidev |
| **Kogukond** | [Azure Discord](https://aka.ms/foundry/discord) | Liitu juba täna! |

### Soovitatud mallid, mida järgmisena proovida

1. **[Alusta tehisintellekti vestlusega](https://github.com/Azure-Samples/get-started-with-ai-chat)** - Põhivestlus sinu andmetega
2. **[Azure Search OpenAI demo](https://github.com/Azure-Samples/azure-search-openai-demo)** - Täiustatud RAG-mustrid
3. **[Contoso vestlus](https://github.com/Azure-Samples/contoso-chat)** - Ettevõtete jaemüügi kasutusjuhtumid

---

## 4. Töötoa väljakutse

Kas oled valmis oma oskusi proovile panema? Proovi neid väljakutseid:

| Väljakutse | Kirjeldus | Raskusaste |
|:---|:---|:---|
| **1. Mitme agendiga kasutusjuhtum** | Juuruta ja kohanda lahendus mõne teise valdkonna jaoks (nt tervishoid, rahandus) | ⭐⭐ |
| **2. Kohandatud teadmistebaas** | Lisa oma andmefailid ja loo kohandatud otsinguindeks | ⭐⭐⭐ |
| **3. Tootmiskeskkonda juurutamine** | Seadista CI/CD GitHub Actionsiga, kasutades `azd pipeline config` | ⭐⭐⭐⭐ |

---

## 5. Jaga oma tagasisidet

Sinu tagasiside aitab meil seda töötuba täiustada!

- **GitHubi probleemid**: [Postita tagasiside](https://github.com/microsoft/azd-for-beginners/issues) - lisa silt `Workshop`
- **Discord**: Liitu [Microsoft Foundry Discord](https://aka.ms/foundry/discord) - postita kanalisse `#get-help`
- **Kaastööd**: Aita töötuba täiustada, esitades pull request'e!

---

## Aitäh! 🎉

Täname, et läbisid AZD tehisintellekti arendajate töötoa. Loodame, et see kogemus andis sulle oskused ja enesekindluse Azure'is tehisintellekti rakenduste loomiseks ja juurutamiseks.

**Jätka loomist ja õppimist ning tere tulemast Azure'i tehisintellekti arendajate kogukonda!**

---

| | |
|:---|:---|
| **📚 Kursuse avaleht** | [AZD algajatele](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 Dokumentatsioon** | [Azure Developer CLI dokumendid](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ Tehisintellekti mallid** | [Microsoft Foundry mallid](https://ai.azure.com/templates) |
| **💬 Kogukond** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->