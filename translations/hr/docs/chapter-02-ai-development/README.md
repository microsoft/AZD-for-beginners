# Poglavlje 2: Razvoj usmjeren na AI

**📚 Tečaj**: [AZD za početnike](../../README.md) | **⏱Trajanje**: 4–5 sati, uključujući radionicu | **⭐ Složenost**: Srednja

---

## Pregled

Ovo se poglavlje usredotočuje na implementaciju aplikacija temeljenih na AI-ju pomoću alata Azure Developer CLI i usluga Microsoft Foundry. Od jednostavnih aplikacija za razgovor s AI-jem do inteligentnih agenata s alatima.

> **Ažuriranje o općoj dostupnosti Foundryja (2026-11-09):** Paket `microsoft.foundry` 1.0 je [općenito dostupan](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Upotrijebite `azd >= 1.37.0`; evaluacije se i dalje instaliraju zasebno. Vodič za [agenta na hostingu](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) obuhvaća lokalno testiranje s pomoću alata Agent Inspector i udaljenu implementaciju koda. Ovo je pregled dokumentacije, a ne provjera implementacije uživo; neobavezne pretpregledne značajke i dalje imaju vlastiti status.

> **Primjer dokaza (2026-12-10):** Zapis o provjeri valjanosti za [azd 1.40.2](../../examples/VALIDATION.md)
> obuhvaća lokalno zaključivanje putem CLI-ja za razgovor bez lozinke. Time se ne potvrđuje valjanost
> vodiča za agenta na hostingu, evaluacija ni cjelovitih vanjskih RAG/aplikacija agenata.

## Ciljevi učenja

Po završetku ovog poglavlja moći ćete:
- Implementirati aplikacije s AI-jem pomoću unaprijed izrađenih AZD predložaka
- Razumjeti integraciju usluge Microsoft Foundry s alatom AZD
- Instalirati paket opće dostupnosti i lokalno testirati agenta na hostingu prije implementacije njegova izvornog koda u Foundry
- Pregledati `azure.yaml`, resurse za evaluaciju i čišćenje novih i ponovno upotrijebljenih projekata
- Konfigurirati i prilagoditi agente AI-ja pomoću alata
- Implementirati RAG (generiranje prošireno dohvaćanjem) aplikacije

---

## 📚 Lekcije

| # | Lekcija | Opis | Trajanje |
|---|--------|-------------|------|
| 1 | [Integracija s uslugom Microsoft Foundry](microsoft-foundry-integration.md) | Paket opće dostupnosti, tijek rada agenta na hostingu od lokalnog okruženja do oblaka i evaluacije | 60 min |
| 2 | [Vodič za agente AI-ja](agents.md) | Implementacija inteligentnih agenata s alatima | 45 min |
| 3 | [Implementacija modela AI-ja](ai-model-deployment.md) | Implementacija i konfiguracija modela AI-ja | 30 min |
| 4 | [Praktična radionica o AI-ju](ai-workshop-lab.md) | Praktični rad: istražite predložak i isplanirajte konverziju | 2–3 sata |

---

## 🚀 Brzi početak

Odaberite jednu mogućnost u novom praznom direktoriju. Završna naredba `.` inicijalizira trenutačni direktorij; u suprotnom AZD može stvoriti poddirektorij bez promjene radnog direktorija vaše ljuske.

Za **put implementacije koda agenta na hostingu opće dostupnosti**, započnite s [vođenim vodičem](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Potrebni su AZD 1.37.0+, aktualni uv, Python 3.13+, dozvole za Foundry i kvota za modele. Predlošci cjelovitih aplikacija u nastavku predstavljaju alternative, a nisu preduvjet za taj vodič.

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

## 🤖 Istaknuti predlošci za AI

| Predložak | Opis | Usluge |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | Razgovor temeljen na RAG-u s citatima | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | Agent AI-ja s alatima | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Osnovni razgovor s AI-jem | OpenAI + Container Apps |

---

## 💰 Troškovi

Ovo su okvirni rasponi, a ne ponude ni gornje granice; promet modela, SKU-ovi računalnih resursa usluge Search/i regija te neobavezne značajke mogu povećati troškove. Prije dodjele resursa provjerite aktualne smjernice za cijene odabranog primjera.

| Okruženje | Procijenjeni mjesečni trošak |
|-------------|----------------------|
| Razvojno | $80-150 |
| Pripremno | $150-300 |
| Produkcijsko | $300-3,500+ |

**Čišćenje:** Pregledajte `azd down` prije potvrde: za novostvoreni projekt Foundry briše se grupa resursa i sve što se u njoj nalazi. Za ponovno upotrijebljeni projekt Foundry projekt i resursi agenta ostaju sačuvani; slijedite [upute za čišćenje u vodiču](microsoft-foundry-integration.md#7-clean-up-deliberately) kako biste zasebno uklonili neželjene resurse.

---

## 🔗 Navigacija

| Smjer | Poglavlje |
|-----------|---------|
| **Prethodno** | [Poglavlje 1: Osnove](../chapter-01-foundation/README.md) |
| **Sljedeće** | [Poglavlje 3: Konfiguracija](../chapter-03-configuration/README.md) |
| **Preskoči na** | [Poglavlje 8: Produkcijski obrasci](../chapter-08-production/README.md) |

---

## 📖 Povezani resursi

- [Rješavanje problema s AI-jem](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [Prakse za produkcijski AI](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->