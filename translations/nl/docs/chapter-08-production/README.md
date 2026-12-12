# Hoofdstuk 8: productie- en enterprisepatronen

**📚 Cursus**: [AZD For Beginners](../../README.md) | **⏱️ Duur**: 2-3 uur | **⭐ Complexiteit**: Gevorderd

---

## Overzicht

Dit hoofdstuk behandelt implementatiepatronen die klaar zijn voor enterprisegebruik, beveiligingsversterking, monitoring en kostenoptimalisatie voor AI-workloads in productie.

Dit is een architectuurreferentie, geen volledige implementeerbare productiesjabloon. Voorbeelden laten integratiedetails weg die je zelf in je toepassing moet aanleveren en testen; het lezen van de checklist bevestigt niet dat je toepassing klaar is voor productie.

> **Foundry GA-update (2026-11-09):** Gebruik `azd >= 1.37.0` en de algemeen beschikbare `microsoft.foundry` 1.0-bundel voor de Foundry-workflow; evaluaties worden afzonderlijk geïnstalleerd. Zie [releasescope en migratie](production-ai-practices.md#recent-release-changes-and-fixes) en het [voorbeeld van een geverifieerde pipeline](production-ai-practices.md#cicd-pipeline-configuration). Dit is een documentatiebeoordeling, geen validatie van een live-implementatie en ook geen algemene GA-status voor optionele previewfuncties.

> **Voorbeeldevidence (2026-12-10):** Zie het [validatierecord van azd 1.40.2](../../examples/VALIDATION.md)
> voor specifieke controles van live toepassingen en resterende hiaten. Deze controles
> tonen niet aan dat de patronen hier klaar zijn voor productie of veerkrachtig zijn, noch dat ze zijn geïmplementeerd.

## Leerdoelen

Na het voltooien van dit hoofdstuk kun je:
- Veerkrachtige toepassingen in meerdere regio's implementeren
- Enterprisebeveiligingspatronen toepassen
- Uitgebreide monitoring configureren
- Kosten op schaal optimaliseren
- CI/CD-pipelines met AZD opzetten

---

## 📚 Lessen

| # | Les | Beschrijving | Tijd |
|---|--------|-------------|------|
| 1 | [AI-praktijken voor productie](production-ai-practices.md) | Implementatiepatronen voor enterprisegebruik | 90 min |

---

## 🚀 Productiechecklist

- [ ] Implementatie in meerdere regio's voor veerkracht
- [ ] Beheerde identiteit voor verificatie (geen sleutels)
- [ ] Application Insights voor monitoring
- [ ] Kostenbudgetten en waarschuwingen geconfigureerd
- [ ] Beveiligingsscans ingeschakeld
- [ ] CI/CD-pipeline-integratie
- [ ] Herstelplan bij calamiteiten

---

## 🏗️ Architectuurpatronen

### Patroon 1: AI-microservices

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### Patroon 2: gebeurtenisgestuurde AI

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 Aanbevolen procedures voor beveiliging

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

## 💰 Kostenoptimalisatie

| Strategie | Belangrijkste beperking |
|----------|---------|
| Schalen naar nul (Container Apps) | Vereist een geschikte trigger; andere services blijven kosten met zich meebrengen |
| Gebruik verbruiksniveaus voor ontwikkeling | Vergelijk de prijzen van geselecteerde services en de workload |
| Geplande schaalvergroting | Schalen via ondersteunde infrastructuur/automatisering |
| Reserveringen/ingerichte capaciteit | Alleen indien ondersteund; vastleggingen kunnen de kosten voor ongebruikte capaciteit verhogen |

Gebruik het [volledige patroon voor budgetresources](production-ai-practices.md#2-cost-monitoring-and-budgets) met een geldige startdatum, factureringsbereik, ontvangers en machtigingen. Een budget verstuurt waarschuwingen; het beperkt de uitgaven niet. Besparingen zijn afhankelijk van het gemeten gebruik en percentages worden niet gegarandeerd.

---

## 📊 Monitoring instellen

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 Navigatie

| Richting | Hoofdstuk |
|-----------|---------|
| **Vorige** | [Hoofdstuk 7: Problemen oplossen](../chapter-07-troubleshooting/README.md) |
| **Cursus voltooid** | [Startpagina van de cursus](../../README.md) |

---

## 📖 Verwante bronnen

- [Handleiding voor AI-agents](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [Oplossingen met meerdere agents](../chapter-05-multi-agent/README.md)
- [Microservices-voorbeeld](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->