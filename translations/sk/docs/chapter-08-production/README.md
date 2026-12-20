# Kapitola 8: Vzory pre produkciu a podnikové prostredie

**📚 Kurz**: [AZD For Beginners](../../README.md) | **⏱️ Trvanie**: 2 – 3 hodiny | **⭐ Zložitosť**: Pokročilá

---

## Prehľad

Táto kapitola sa venuje vzorom nasadzovania pripraveným pre podnikové prostredie, spevňovaniu zabezpečenia, monitorovaniu a optimalizácii nákladov pri produkčných úlohách AI.

Toto je architektonická referencia, nie úplná produkčná šablóna pripravená na nasadenie. V príkladoch chýbajú podrobnosti integrácie, ktoré treba doplniť a otestovať vo vlastnej aplikácii; prečítanie kontrolného zoznamu nepotvrdzuje pripravenosť na produkciu.

> **Aktualizácia Foundry GA (2026-11-09):** Používajte `azd >= 1.37.0` a všeobecne dostupný `microsoft.foundry` balík 1.0 pre pracovný postup Foundry; vyhodnocovanie sa inštaluje samostatne. Pozrite si [rozsah vydania a migráciu](production-ai-practices.md#recent-release-changes-and-fixes) a [príklad autentifikovaného kanála](production-ai-practices.md#cicd-pipeline-configuration). Ide o kontrolu dokumentácie, nie o overenie nasadenia v reálnom prostredí ani o všeobecné potvrdenie dostupnosti voliteľných funkcií vo verzii GA.

> **Ukážkové dôkazy (2026-12-10):** Pozrite si [záznam o overení azd 1.40.2](../../examples/VALIDATION.md)
> konkrétne kontroly aplikácie v reálnom prostredí a zostávajúce nedostatky. Tieto kontroly
> nepotvrdzujú pripravenosť na produkciu, odolnosť ani nasadenie vzorov uvedených v tejto kapitole.

## Ciele vzdelávania

Po absolvovaní tejto kapitoly budete vedieť:
- Nasadzovať odolné aplikácie vo viacerých regiónoch
- Implementovať vzory zabezpečenia pre podnikové prostredie
- Konfigurovať komplexné monitorovanie
- Optimalizovať náklady pri veľkom rozsahu
- Nastaviť CI/a CD kanály pomocou AZD

---

## 📚 Lekcie

| # | Lekcia | Popis | Čas |
|---|--------|-------------|------|
| 1 | [Postupy pre produkčné prostredie AI](production-ai-practices.md) | Vzory nasadzovania pre podnikové prostredie | 90 min |

---

## 🚀 Kontrolný zoznam pre produkčné prostredie

- [ ] Nasadenie vo viacerých regiónoch na zvýšenie odolnosti
- [ ] Spravovaná identita na autentifikáciu (bez kľúčov)
- [ ] Application Insights na monitorovanie
- [ ] Nastavené rozpočty a upozornenia na náklady
- [ ] Povolené bezpečnostné skenovanie
- [ ] Integrácia kanála CI/a CD
- [ ] Plán obnovy po havárii

---

## 🏗️ Architektonické vzory

### Vzor 1: Mikroslužby AI

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### Vzor 2: AI riadená udalosťami

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 Osvedčené postupy zabezpečenia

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

## 💰 Optimalizácia nákladov

| Stratégia | Hlavné obmedzenie |
|----------|---------|
| Škálovanie na nulu (Container Apps) | Vyžaduje vhodný spúšťač; ostatné služby naďalej vytvárajú náklady |
| Na vývoj používajte úrovne s platbou podľa spotreby | Porovnajte ceny vybraných služieb a pracovné zaťaženie |
| Plánované škálovanie | Škálujte pomocou podporovanej infraštruktúry/automatizácia |
| Rezervácie/zriadená kapacita | Len pri podporovaných službách; záväzky môžu zvýšiť náklady na nevyužité zdroje |

Použite [kompletný vzor rozpočtového zdroja](production-ai-practices.md#2-cost-monitoring-and-budgets) s platným dátumom začiatku, rozsahom fakturácie, príjemcami a oprávneniami. Rozpočet odosiela upozornenia; neobmedzuje výdavky. Úspory závisia od nameranej miery využitia a ich percentuálna výška nie je zaručená.

---

## 📊 Nastavenie monitorovania

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 Navigácia

| Smer | Kapitola |
|-----------|---------|
| **Predchádzajúca** | [Kapitola 7: Riešenie problémov](../chapter-07-troubleshooting/README.md) |
| **Kurz je dokončený** | [Domovská stránka kurzu](../../README.md) |

---

## 📖 Súvisiace zdroje

- [Príručka agentov AI](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [Riešenia s viacerými agentmi](../chapter-05-multi-agent/README.md)
- [Príklad mikroslužieb](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->