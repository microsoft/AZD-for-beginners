# Poglavlje 8: Produkcijski i poslovni obrasci

**📚 Tečaj**: [AZD za početnike](../../README.md) | **⏱️ Trajanje**: 2–3 sata | **⭐ Složenost**: Napredno

---

## Pregled

Ovo poglavlje obuhvaća obrasce implementacije spremne za poslovnu upotrebu, ojačavanje sigurnosti, nadzor i optimizaciju troškova za produkcijska AI radna opterećenja.

Ovo je arhitekturna referenca, a ne potpuni predložak za produkcijsku implementaciju. U primjerima su izostavljeni detalji integracije koje trebate dodati i testirati u vlastitoj aplikaciji; čitanje kontrolnog popisa ne potvrđuje spremnost za produkciju.

> **Ažuriranje Foundry GA (2026-11-09):** Upotrijebite `azd >= 1.37.0` i općenito dostupni paket `microsoft.foundry` 1.0 za tijek rada Foundry; evaluacije se instaliraju zasebno. Pogledajte [opseg izdanja i migraciju](production-ai-practices.md#recent-release-changes-and-fixes) i [primjer autentificiranog cjevovoda](production-ai-practices.md#cicd-pipeline-configuration). Ovo je pregled dokumentacije, a ne provjera aktivne implementacije niti opća potvrda GA statusa za neobavezne pretpregledne značajke.

> **Primjer dokaza (2026-12-10):** Pogledajte [zapisnik provjere azd 1.40.2](../../examples/VALIDATION.md)
> za konkretne provjere aktivne aplikacije i preostale nedostatke. Te provjere ne
> potvrđuju spremnost za produkciju, otpornost ni implementaciju ovdje opisanih obrazaca.

## Ciljevi učenja

Po završetku ovog poglavlja moći ćete:
- Implementirati aplikacije otporne na kvarove u više regija
- Primijeniti obrasce poslovne sigurnosti
- Konfigurirati sveobuhvatan nadzor
- Optimizirati troškove u velikom opsegu
- Postaviti cjevovode CI/CD s AZD-om

---

## 📚 Lekcije

| # | Lekcija | Opis | Trajanje |
|---|--------|-------------|------|
| 1 | [Prakse za produkcijski AI](production-ai-practices.md) | Obrasci poslovne implementacije | 90 min |

---

## 🚀 Produkcijski kontrolni popis

- [ ] Implementacija u više regija radi otpornosti
- [ ] Upravljani identitet za autentifikaciju (bez ključeva)
- [ ] Application Insights za nadzor
- [ ] Konfigurirani proračuni i upozorenja o troškovima
- [ ] Omogućeno sigurnosno skeniranje
- [ ] Integracija cjevovoda CI/CD
- [ ] Plan oporavka od katastrofe

---

## 🏗️ Arhitekturni obrasci

### Obrazac 1: AI mikrousluge

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### Obrazac 2: AI vođen događajima

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 Najbolje sigurnosne prakse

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

## 💰 Optimizacija troškova

| Strategija | Glavno ograničenje |
|----------|---------|
| Skaliranje na nulu (Container Apps) | Potreban je odgovarajući okidač; ostale usluge i dalje stvaraju troškove |
| Za razvoj koristite razine potrošnje | Usporedite cijene odabranih usluga i radnog opterećenja |
| Planirano skaliranje | Skalirajte pomoću podržane infrastrukture/automatizacija |
| Rezervacije/predviđeni kapacitet | Samo ako je podržano; obveze mogu povećati troškove neiskorištenih resursa |

Upotrijebite [potpuni obrazac resursa proračuna](production-ai-practices.md#2-cost-monitoring-and-budgets) s valjanim datumom početka, opsegom naplate, primateljima i dozvolama. Proračun šalje upozorenja; ne ograničava potrošnju. Uštede ovise o izmjerenoj iskorištenosti i zajamčeni postoci nisu navedeni.

---

## 📊 Postavljanje nadzora

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 Navigacija

| Smjer | Poglavlje |
|-----------|---------|
| **Prethodno** | [Poglavlje 7: Otklanjanje poteškoća](../chapter-07-troubleshooting/README.md) |
| **Tečaj je dovršen** | [Početna stranica tečaja](../../README.md) |

---

## 📖 Povezani resursi

- [Vodič za AI agente](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [Rješenja s više agenata](../chapter-05-multi-agent/README.md)
- [Primjer mikrousluga](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->