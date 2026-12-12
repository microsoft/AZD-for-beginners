# Kapitel 8: Produktions- og virksomhedsmønstre

**📚 Kursus**: [AZD for begyndere](../../README.md) | **⏱️ Varighed**: 2-3 timer | **⭐ Kompleksitet**: Avanceret

---

## Oversigt

Dette kapitel gennemgår udrulningsmønstre, der er klar til virksomheder, sikkerhedshærdning, overvågning og omkostningsoptimering for AI-arbejdsbelastninger i produktion.

Dette er en arkitekturreference, ikke en komplet produktionsskabelon, der kan udrulles. Eksemplerne udelader integrationsdetaljer, som skal tilføjes og testes i din egen applikation; gennemgang af tjeklisten bekræfter ikke, at løsningen er produktionsklar.

> **Opdatering om Foundry GA (2026-11-09):** Brug `azd >= 1.37.0` og den generelt tilgængelige `microsoft.foundry` 1.0-pakke til Foundry-arbejdsgangen; evalueringer installeres separat. Se [udgivelsens omfang og migrering](production-ai-practices.md#recent-release-changes-and-fixes) og [eksemplet på en godkendt pipeline](production-ai-practices.md#cicd-pipeline-configuration). Dette er en dokumentationsgennemgang, ikke en validering af en aktiv udrulning eller en generel GA-status for valgfrie preview-funktioner.

> **Eksempler på dokumentation (2026-12-10):** Se [valideringsrapporten for azd 1.40.2](../../examples/VALIDATION.md)
> for konkrete kontroller af aktive applikationer og resterende mangler. Disse kontroller
> fastslår ikke, at løsningen er produktionsklar, robust eller at mønstrene her er udrullet.

## Læringsmål

Når du har gennemført dette kapitel, kan du:
- Udrulle robuste applikationer på tværs af flere regioner
- Implementere sikkerhedsmønstre til virksomheder
- Konfigurere omfattende overvågning
- Optimere omkostninger i stor skala
- Opsætte CI/CD-pipelines med AZD

---

## 📚 Lektioner

| # | Lektion | Beskrivelse | Tid |
|---|--------|-------------|------|
| 1 | [AI-praksis til produktion](production-ai-practices.md) | Udrulningsmønstre til virksomheder | 90 min. |

---

## 🚀 Tjekliste til produktion

- [ ] Udrulning i flere regioner for robusthed
- [ ] Administreret identitet til godkendelse (ingen nøgler)
- [ ] Application Insights til overvågning
- [ ] Omkostningsbudgetter og beskeder konfigureret
- [ ] Sikkerhedsscanning aktiveret
- [ ] CI/Integration af CD-pipeline
- [ ] Plan for nødgenoprettelse

---

## 🏗️ Arkitekturmønstre

### Mønster 1: AI-mikrotjenester

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### Mønster 2: Hændelsesdrevet AI

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 Bedste praksis for sikkerhed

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

## 💰 Omkostningsoptimering

| Strategi | Primær begrænsning |
|----------|---------|
| Skalering til nul (Container Apps) | Kræver en egnet udløser; andre tjenester medfører stadig omkostninger |
| Brug forbrugslag til udvikling | Sammenlign priser på de valgte tjenester og arbejdsbelastningen |
| Planlagt skalering | Skalering via understøttet infrastruktur/automatisering |
| Reservationer/klargjort kapacitet | Kun når det understøttes; forpligtelser kan øge omkostningerne ved inaktiv kapacitet |

Brug [det komplette mønster for budgetressourcer](production-ai-practices.md#2-cost-monitoring-and-budgets) med en gyldig startdato, faktureringsomfang, modtagere og tilladelser. Et budget sender beskeder; det begrænser ikke forbruget. Besparelser afhænger af den målte udnyttelse og er ikke garanteret i procent.

---

## 📊 Konfiguration af overvågning

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 Navigation

| Retning | Kapitel |
|-----------|---------|
| **Forrige** | [Kapitel 7: Fejlfinding](../chapter-07-troubleshooting/README.md) |
| **Kurset er fuldført** | [Kursusstartside](../../README.md) |

---

## 📖 Relaterede ressourcer

- [Vejledning til AI-agenter](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [Løsninger med flere agenter](../chapter-05-multi-agent/README.md)
- [Eksempel på mikrotjenester](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->