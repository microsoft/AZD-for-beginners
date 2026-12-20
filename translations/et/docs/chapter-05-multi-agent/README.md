# 5. peatükk: mitmeagendilised tehisintellektilahendused

**📚 Kursus**: [AZD For Beginners](../../README.md) | **⏱Kestus**: 2–3 tundi | **⭐ Keerukus**: Edasijõudnutele

---

## Ülevaade

Selles peatükis käsitletakse mitmeagendilise arhitektuuri täiustatud mustreid, agentide orkestreerimist ja tootmiskeskkonda juurutamiseks vajalikke kavandustöid.

> **Ülevaatuse ulatus:** Peatüki käsujuhised vaadati üle, võrreldes `azd 1.37.2`
> versiooniga novembris. [detsembrikuine näidisvalideerimine](../../examples/VALIDATION.md)
> kasutab `azd 1.40.2`; jaemüügi mudelikutsed ei tõenda töötava mitmeagendilise rakenduse olemasolu.

## Õpieesmärgid

Selle peatüki läbimise järel oskad:
- mõista mitmeagendilise arhitektuuri mustreid
- juurutada koordineeritud tehisintellektiagentide süsteeme
- rakendada agentidevahelist suhtlust
- teha enne tootmiskeskkonda viimist kindlaks rakendamise ja käitamise nõuded

---

## 📚 Õppetunnid

| # | Õppetund | Kirjeldus | Aeg |
|---|--------|-------------|------|
| 1 | [Mitmeagendiliste süsteemide alused](multi-agent-basics.md) | Praktiline: juuruta töötav mitmeagendiline rakendus, kasutades `azd up` | 45 min |
| 2 | [Koordineerimismustrid](../chapter-06-pre-deployment/coordination-patterns.md) | Agentide orkestreerimise strateegiad (jätkub 6. peatükis) | 30 min |
| 3 | [ARM-i malliga juurutamine](../../examples/retail-multiagent-arm-template/README.md) | Taristu karkass ja sünteetilise mudeli kontrollid; agendirakendust pole | Plaanist sõltuv |

> **Alusta 1. õppetunnist.** See on peatüki ainus täielikult praktiline ja juurutatav õppetund. 2. õppetund asub 6. peatükis ((see on ühine juurutuseelse kavandamisega)), ja [Retaili mitmeagendiline lahendus](../../examples/retail-scenario.md) on arhitektuurikavand – kujunduslik viide, mitte ühe käsuga kasutatav mall.

---

## 🚀 Kiirkäivitus

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **Millist lähenemisviisi?** Kasuta `azd init --template` töötava näidise põhjal alustamiseks. Kasuta `azd ai agent init` interaktiivselt või `azd ai agent init --template <path-to-azure.yaml>` praeguse agendiprojekti kasutuselevõtuks. Vaata [AZD AI CLI viidet](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) versiooninõuete ja hindamise migratsiooni kohta.

Käivita neid alternatiive eraldi tühjades kaustades. GA Foundry töövoog nõuab `azd >= 1.37.0`; selle interaktiivne voog ei loo koordineerimise õppetunnis kirjeldatud kohandatud Service Busi konveierit. Kohalikuks testimiseks, koodi juurutamiseks ning uue ja taaskasutatud projekti puhastamiseks järgi [majutatud agendi juhendit](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Mitmeagendiline arhitektuur

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Esiletõstetud lahendus: Retaili mitmeagendiline lahendus

Lahendus [Retaili mitmeagendiline lahendus](../../examples/retail-scenario.md) esitab
järgmise arhitektuuri; neid agente ei ole selle kohatäite
konteinerites rakendatud:

- **Kliendiagent**: Käsitleb kasutaja suhtlust ja eelistusi
- **Laoseisuagent**: Haldab laoseisu ja tellimuste töötlemist
- **Orkestreerija**: Koordineerib agentide tegevust
- **Jagatud mälu**: Agentideülese konteksti haldamine

### Kasutatavad teenused

| Teenus | Eesmärk |
|---------|---------|
| Microsoft Foundry mudelid | Keele mõistmine |
| Azure AI Search | Tootekataloog |
| Cosmos DB | Agendi olek ja mälu |
| Container Apps | Agentide majutamine |
| Application Insights | Seire |

---

## 🔗 Navigeerimine

| Suund | Peatükk |
|-----------|---------|
| **Eelmine** | [4. peatükk: taristu](../chapter-04-infrastructure/README.md) |
| **Järgmine** | [6. peatükk: juurutuseelne ettevalmistus](../chapter-06-pre-deployment/README.md) |

---

## 📖 Seotud materjalid

- [Tehisintellektiagentide juhend](../chapter-02-ai-development/agents.md)
- [Tehisintellekti tootmiskeskkonna head tavad](../chapter-08-production/production-ai-practices.md)
- [Tehisintellekti tõrkeotsing](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->