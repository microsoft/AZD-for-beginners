# Poglavje 2: Razvoj z umetno inteligenco na prvem mestu

**📚 Tečaj**: [AZD za začetnike](../../README.md) | **⏱️ Trajanje**: 4–5 ur, vključno z delavnico | **⭐ Zahtevnost**: Srednja

---

## Pregled

To poglavje obravnava uvajanje aplikacij z umetno inteligenco z uporabo Azure Developer CLI in storitev Microsoft Foundry. Od preprostih aplikacij za klepet z umetno inteligenco do inteligentnih agentov z orodji.

> **Posodobitev GA za Foundry (2026-11-09):** Paket `microsoft.foundry` 1.0 je [splošno na voljo](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Uporabite `azd >= 1.37.0`; evalvacije je treba namestiti ločeno. V [vodenem postopku za gostujočega agenta](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) so prikazani lokalno preizkušanje z Agent Inspectorjem in uvajanje kode na daljavo. To je pregled dokumentacije, ne preverjanje delujoče uvedbe; izbirne funkcije v predogledu ohranijo svoj status.

> **Primer dokazila (2026-12-10):** Zapis o preverjanju za [azd 1.40.2](../../examples/VALIDATION.md)
> vključuje lokalno izvajanje sklepanja v CLI-ju za klepet brez gesla. To ne potrjuje
> vodenega postopka za gostujočega agenta, evalvacij ali celovitih zunanjih aplikacij RAG/za agente.

## Učni cilji

Po zaključku tega poglavja boste znali:
- Uvajati aplikacije z umetno inteligenco z uporabo vnaprej pripravljenih predlog AZD
- Razumeti integracijo Microsoft Foundry z AZD
- Namestiti paket GA in lokalno preizkusiti gostujočega agenta, preden njegovo izvorno kodo uvedete v Foundry
- Preglejte `azure.yaml`, sredstva za evalvacijo in čiščenje novih oziroma ponovno uporabljenih projektov
- Konfigurirati in prilagajati agente umetne inteligence z orodji
- Uvajati aplikacije RAG (generiranje z razširjenim priklicem) aplikacije

---

## 📚 Lekcije

| # | Lekcija | Opis | Čas |
|---|--------|-------------|------|
| 1 | [Integracija Microsoft Foundry](microsoft-foundry-integration.md) | Paket GA, potek dela gostujočega agenta od lokalnega okolja do oblaka in evalvacije | 60 min |
| 2 | [Vodnik za agente umetne inteligence](agents.md) | Uvajanje inteligentnih agentov z orodji | 45 min |
| 3 | [Uvajanje modelov umetne inteligence](ai-model-deployment.md) | Uvajanje in konfiguriranje modelov umetne inteligence | 30 min |
| 4 | [Praktična delavnica o umetni inteligenci](ai-workshop-lab.md) | Praktično delo: raziščite predlogo in načrtujte pretvorbo | 2–3 ure |

---

## 🚀 Hitri začetek

Izberite eno možnost v novem, praznem imeniku. Zaključni `.` inicializira trenutni imenik; sicer lahko AZD ustvari podimenik, ne da bi spremenil delovni imenik lupine.

Za pot uvajanja kode gostujočega agenta GA **začnite z**, vodenim postopkom [. Zanj potrebujete AZD 1.37.0 ali novejši, aktualno različico uv, Python 3.13 ali novejši, dovoljenja za Foundry in kvoto za modele. Spodnje celovite predloge aplikacij so alternativa temu vodenemu postopku, ne pa njegov predpogoj.](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)🤖 Izbrane predloge za umetno inteligenco

```bash
# Option 1: RAG Chat Application
azd init --template azure-search-openai-demo .
azd up

# Option 2: AI Agents
azd init --template get-started-with-ai-agents .
azd up

# Option 3: Quick Chat App
azd init --template openai-chat-app-quickstart .
azd up
```

---

## Predloga

| Opis | Storitve | azure-search-openai-demo |
|----------|-------------|----------|
| [Klepet RAG s citati](https://github.com/Azure-Samples/azure-search-openai-demo) | OpenAI + AI Search | get-started-with-ai-agents |
| [Agent umetne inteligence z orodji](https://github.com/Azure-Samples/get-started-with-ai-agents) | Storitev agentov AI | openai-chat-app-quickstart |
| [Osnovni klepet z umetno inteligenco](https://github.com/Azure-Samples/openai-chat-app-quickstart) | OpenAI + Container Apps | 💰 Stroški |

---

## To so ponazoritveni razponi, ne ponudbe ali zgornje meje; promet modela in računske enote Search

ter regija in izbirne funkcije lahko povzročijo višje stroške. Pred zagotavljanjem virov preverite aktualna priporočila za določanje cen izbranega vzorca./Okolje

| Ocenjeni mesečni stroški | Razvoj |
|-------------|----------------------|
| Testno okolje | $80-150 |
| Produkcija | $150-300 |
| Čiščenje | $300-3,500+ |

**Pred potrditvijo preglejte:** : za novo ustvarjen projekt Foundry se izbrišejo skupina virov in vsi viri v njej. Če projekt Foundry ponovno uporabite, projekt in vire agenta ohranite; za ločeno odstranitev neželenih virov upoštevajte `azd down` navodila za čiščenje vodenega postopka [.](microsoft-foundry-integration.md#7-clean-up-deliberately) 🔗 Krmarjenje

---

## Smer

| Poglavje | Prejšnje |
|-----------|---------|
| **Poglavje 1: Osnove** | [Naslednje](../chapter-01-foundation/README.md) |
| **Poglavje 3: Konfiguracija** | [Preskoči na](../chapter-03-configuration/README.md) |
| **Poglavje 8: Produkcijski vzorci** | [📖 Povezani viri](../chapter-08-production/README.md) |

---

## Odpravljanje težav z umetno inteligenco

- [Prakse za umetno inteligenco v produkciji](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [Application Insights](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->