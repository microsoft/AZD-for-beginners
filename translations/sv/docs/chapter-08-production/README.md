# Kapitel 8: Produktions- och företagsmönster

**📚 Kurs**: [AZD For Beginners](../../README.md) | **⏱Varaktighet**: 2–3 timmar | **⭐ Komplexitet**: Avancerad

---

## Översikt

Det här kapitlet tar upp driftsättningsmönster redo för företag, säkerhetshärdning, övervakning och kostnadsoptimering för AI-arbetsbelastningar i produktion.

Det här är en arkitekturreferens, inte en komplett driftsättningsbar produktionsmall. Exemplen utelämnar integrationsdetaljer som måste tillhandahållas och testas i din egen applikation. Att läsa checklistan innebär inte att produktionsberedskapen är certifierad.

> **Foundry GA-uppdatering (2026-11-09):** Använd `azd >= 1.37.0` och det allmänt tillgängliga `microsoft.foundry` 1.0-paketet för Foundry-arbetsflödet; utvärderingar installeras separat. Se [versionsomfattning och migrering](production-ai-practices.md#recent-release-changes-and-fixes) och [det autentiserade pipeline-exemplet](production-ai-practices.md#cicd-pipeline-configuration). Det här är en dokumentationsgranskning, inte validering av en aktiv driftsättning eller en generell GA-status för valfria förhandsversionsfunktioner.

> **Exempel på belägg (2026-12-10):** Se [valideringsposten för azd 1.40.2](../../examples/VALIDATION.md)
> för specifika kontroller av aktiva applikationer och återstående brister. Dessa kontroller
> fastställer inte produktionsberedskap, återhämtningstålighet eller driftsättning av mönstren här.

## Lärandemål

När du har slutfört det här kapitlet kan du:
- Distribuera program med återhämtningstålighet i flera regioner
- Implementera säkerhetsmönster för företag
- Konfigurera omfattande övervakning
- Optimera kostnader i stor skala
- Konfigurera CI/CD-pipelines med AZD

---

## 📚 Lektioner

| # | Lektion | Beskrivning | Tid |
|---|--------|-------------|------|
| 1 | [AI-praxis för produktion](production-ai-practices.md) | Driftsättningsmönster för företag | 90 min |

---

## 🚀 Produktionschecklista

- [ ] Driftsättning i flera regioner för återhämtningstålighet
- [ ] Hanterad identitet för autentisering (inga nycklar)
- [ ] Application Insights för övervakning
- [ ] Kostnadsbudgetar och aviseringar har konfigurerats
- [ ] Säkerhetsskanning är aktiverad
- [ ] CI/CD-pipelineintegrering
- [ ] Plan för haveriberedskap

---

## 🏗️ Arkitekturmönster

### Mönster 1: AI med mikrotjänster

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### Mönster 2: Händelsestyrd AI

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 Bästa säkerhetspraxis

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

## 💰 Kostnadsoptimering

| Strategi | Huvudsaklig begränsning |
|----------|---------|
| Skala ned till noll (Container Apps) | Kräver en lämplig utlösare; andra tjänster medför fortfarande kostnader |
| Använd förbrukningsnivåer för utveckling | Jämför priser för valda tjänster och arbetsbelastning |
| Schemalagd skalning | Skala via infrastruktur som stöds/automatisering |
| Reservationer/förallokerad kapacitet | Endast när det stöds; åtaganden kan öka kostnaderna för inaktiv kapacitet |

Använd [det kompletta mönstret för budgetresurser](production-ai-practices.md#2-cost-monitoring-and-budgets) med ett giltigt startdatum, faktureringsomfattning, mottagare och behörigheter. En budget skickar aviseringar; den begränsar inte utgifterna. Besparingarna beror på uppmätt användning och några procentsatser kan inte garanteras.

---

## 📊 Konfigurera övervakning

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 Navigering

| Riktning | Kapitel |
|-----------|---------|
| **Föregående** | [Kapitel 7: Felsökning](../chapter-07-troubleshooting/README.md) |
| **Kursen slutförd** | [Kursstartsida](../../README.md) |

---

## 📖 Relaterade resurser

- [Guide för AI-agenter](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [Lösningar med flera agenter](../chapter-05-multi-agent/README.md)
- [Exempel på mikrotjänster](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->