# Kapitola 8: Produkční vzory a vzory pro podniky

**📚 Kurz**: [AZD pro začátečníky](../../README.md) | **⏱️ Délka**: 2–3 hodiny | **⭐ Složitost**: Pokročilá

---

## Přehled

Tato kapitola se věnuje vzorům nasazení připraveným pro podnikové prostředí, posílení zabezpečení, monitorování a optimalizaci nákladů na produkční úlohy AI.

Toto je architektonická reference, nikoli kompletní produkční šablona připravená k nasazení. Příklady vynechávají podrobnosti integrace, které je nutné doplnit a otestovat ve vlastní aplikaci; přečtení kontrolního seznamu nepotvrzuje připravenost na produkční provoz.

> **Aktualizace Foundry GA (2026-11-09):** Použijte `azd >= 1.37.0` a obecně dostupný `microsoft.foundry` balíček 1.0 pro pracovní postup Foundry; vyhodnocování se instaluje samostatně. Viz [rozsah vydání a migrace](production-ai-practices.md#recent-release-changes-and-fixes) a [příklad ověřeného kanálu](production-ai-practices.md#cicd-pipeline-configuration). Jde o kontrolu dokumentace, nikoli o ověření nasazení v reálném prostředí ani o plošné potvrzení stavu GA u volitelných funkcí ve verzi Preview.

> **Ukázkové důkazy (2026-12-10):** Viz [záznam o ověření azd 1.40.2](../../examples/VALIDATION.md)
> s konkrétními kontrolami živé aplikace a zbývajícími nedostatky. Tyto kontroly nepotvrzují
> připravenost na produkční provoz, odolnost ani nasazení zde uvedených vzorů.

## Cíle výuky

Po dokončení této kapitoly budete umět:
- Nasazovat aplikace odolné vůči výpadku v několika oblastech
- Implementovat vzory zabezpečení pro podnikové prostředí
- Konfigurovat komplexní monitorování
- Optimalizovat náklady při rozsáhlém provozu
- Nastavit CI//CD kanály pomocí AZD

---

## 📚 Lekce

| # | Lekce | Popis | Čas |
|---|--------|-------------|------|
| 1 | [Postupy pro produkční AI](production-ai-practices.md) | Vzory nasazení pro podnikové prostředí | 90 min |

---

## 🚀 Kontrolní seznam pro produkční provoz

- [ ] Nasazení ve více oblastech pro zajištění odolnosti
- [ ] Spravovaná identita pro ověřování (bez klíčů)
- [ ] Application Insights pro monitorování
- [ ] Nakonfigurované rozpočty a upozornění na náklady
- [ ] Povolené bezpečnostní skenování
- [ ] Integrace kanálu CI//CD
- [ ] Plán zotavení po havárii

---

## 🏗️ Architektonické vzory

### Vzor 1: Mikroslužby s AI

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### Vzor 2: AI řízená událostmi

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 Doporučené postupy zabezpečení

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

## 💰 Optimalizace nákladů

| Strategie | Hlavní omezení |
|----------|---------|
| Škálování na nulu (Container Apps) | Vyžaduje vhodný spouštěč; ostatní služby stále generují náklady |
| Pro vývoj používejte cenové úrovně založené na spotřebě | Porovnejte ceny vybraných služeb a úlohy |
| Plánované škálování | Škálování prostřednictvím podporované infrastruktury/automatizace |
| Rezervace/zřízená kapacita | Pouze při podpoře; závazky mohou zvýšit náklady na nevyužité zdroje |

Použijte [kompletní vzor prostředku rozpočtu](production-ai-practices.md#2-cost-monitoring-and-budgets) s platným počátečním datem, rozsahem fakturace, příjemci a oprávněními. Rozpočet odesílá upozornění; neomezuje výdaje. Úspory závisí na naměřeném využití a jejich výše není zaručena.

---

## 📊 Nastavení monitorování

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 Navigace

| Směr | Kapitola |
|-----------|---------|
| **Předchozí** | [Kapitola 7: Řešení problémů](../chapter-07-troubleshooting/README.md) |
| **Kurz dokončen** | [Domovská stránka kurzu](../../README.md) |

---

## 📖 Související zdroje

- [Průvodce agenty AI](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [Řešení s více agenty](../chapter-05-multi-agent/README.md)
- [Příklad mikroslužeb](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->