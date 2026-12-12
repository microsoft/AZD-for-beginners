# Kapittel 8: Produksjons- og virksomhetsmønstre

**📚 Kurs**: [AZD For Beginners](../../README.md) | **⏱️ Varighet**: 2–3 timer | **⭐ Kompleksitet**: Avansert

---

## Oversikt

Dette kapittelet dekker distribusjonsmønstre klare for virksomhetsbruk, sikkerhetsforsterkning, overvåking og kostnadsoptimalisering for produksjonsbaserte AI-arbeidsbelastninger.

Dette er en arkitekturreferanse, ikke en komplett distribuerbar produksjonsmal. Eksemplene utelater integrasjonsdetaljer som må legges til og testes i din egen applikasjon. Gjennomgang av sjekklisten bekrefter ikke at løsningen er klar for produksjon.

> **Oppdatering om Foundry GA (2026-11-09):** Bruk `azd >= 1.37.0` og den generelt tilgjengelige `microsoft.foundry` 1.0-pakken for Foundry-arbeidsflyten. Evalueringer installeres separat. Se [omfang for versjonen og migrering](production-ai-practices.md#recent-release-changes-and-fixes) og [eksempelet på en autentisert pipeline](production-ai-practices.md#cicd-pipeline-configuration). Dette er en dokumentasjonsgjennomgang, ikke validering av en aktiv distribusjon eller en generell GA-status for valgfrie forhåndsversjonsfunksjoner.

> **Eksempeldokumentasjon (2026-12-10):** Se [valideringsoppføringen for azd 1.40.2](../../examples/VALIDATION.md)
> for konkrete kontroller av aktive applikasjoner og gjenværende mangler. Disse kontrollene
> bekrefter ikke at løsningen er klar for produksjon, robust eller at mønstrene her er distribuert.

## Læringsmål

Når du har fullført dette kapittelet, kan du:
- Distribuere robuste applikasjoner på tvers av flere regioner
- Implementere sikkerhetsmønstre for virksomheter
- Konfigurere omfattende overvåking
- Optimalisere kostnader i stor skala
- Konfigurere CI/CD-pipelines med AZD

---

## 📚 Leksjoner

| # | Leksjon | Beskrivelse | Tid |
|---|--------|-------------|------|
| 1 | [AI-praksis for produksjon](production-ai-practices.md) | Distribusjonsmønstre for virksomheter | 90 min |

---

## 🚀 Sjekkliste for produksjon

- [ ] Distribusjon i flere regioner for robusthet
- [ ] Administrert identitet for autentisering (ingen nøkler)
- [ ] Application Insights for overvåking
- [ ] Kostnadsbudsjetter og varsler konfigurert
- [ ] Sikkerhetsskanning aktivert
- [ ] CI/CD-pipelineintegrasjon
- [ ] Plan for nødgjenoppretting

---

## 🏗️ Arkitekturmønstre

### Mønster 1: AI-mikrotjenester

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### Mønster 2: Hendelsesdrevet AI

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 Beste praksis for sikkerhet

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

## 💰 Kostnadsoptimalisering

| Strategi | Viktigste begrensning |
|----------|---------|
| Skaler ned til null (Container Apps) | Krever en egnet utløser; andre tjenester påfører fortsatt kostnader |
| Bruk forbruksnivåer for utvikling | Sammenlign prisene på de valgte tjenestene og arbeidsbelastningen |
| Planlagt skalering | Skaler ved hjelp av støttet infrastruktur/automatisering |
| Reservasjoner/klargjort kapasitet | Bare når det støttes; forpliktelser kan øke kostnadene ved inaktivitet |

Bruk [det komplette mønsteret for budsjettressurser](production-ai-practices.md#2-cost-monitoring-and-budgets) med gyldig startdato, faktureringsomfang, mottakere og tillatelser. Et budsjett sender varsler; det begrenser ikke forbruket. Besparelser avhenger av målt utnyttelse og garanteres ikke i prosent.

---

## 📊 Konfigurering av overvåking

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 Navigasjon

| Retning | Kapittel |
|-----------|---------|
| **Forrige** | [Kapittel 7: Feilsøking](../chapter-07-troubleshooting/README.md) |
| **Kurset er fullført** | [Kursoversikt](../../README.md) |

---

## 📖 Relaterte ressurser

- [Veiledning for AI-agenter](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [Løsninger med flere agenter](../chapter-05-multi-agent/README.md)
- [Eksempel på mikrotjenester](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->