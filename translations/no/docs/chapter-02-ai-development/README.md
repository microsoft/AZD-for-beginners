# Kapittel 2: AI-først-utvikling

**📚 Kurs**: [AZD for nybegynnere](../../README.md) | **⏱️ Varighet**: 4–5 timer, inkludert workshopen | **⭐ Kompleksitet**: Middels

---

## Oversikt

Dette kapittelet handler om å distribuere AI-drevne applikasjoner ved hjelp av Azure Developer CLI og Microsoft Foundry-tjenester. Fra enkle AI-chatapper til intelligente agenter med verktøy.

> **Foundry GA-oppdatering (2026-11-09):** Den `microsoft.foundry` 1.0-pakken er [generelt tilgjengelig](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Bruk `azd >= 1.37.0`; evalueringer må fortsatt installeres separat. Gjennomgangen av den [vertsbaserte agenten](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) dekker testing med Agent Inspector lokalt og distribusjon av kode eksternt. Dette er en gjennomgang av dokumentasjonen, ikke en validering av en aktiv distribusjon; valgfrie forhåndsversjonsfunksjoner beholder sin egen status.

> **Eksempel på dokumentasjon (2026-12-10):** Valideringsoppføringen for [azd 1.40.2](../../examples/VALIDATION.md)
> omfatter passordløs lokal inferens med chat-CLI. Dette validerer ikke
> gjennomgangen av den vertsbaserte agenten, evalueringer eller komplette eksterne RAG-/agentapplikasjoner.

## Læringsmål

Når du har fullført dette kapittelet, kan du:
- Distribuere AI-applikasjoner ved hjelp av forhåndsbygde AZD-maler
- Forstå integrasjonen mellom Microsoft Foundry og AZD
- Installere GA-pakken og teste en vertsbasert agent lokalt før kildekoden distribueres til Foundry
- Se gjennom `azure.yaml`, evalueringsressurser og opprydding i nye kontra gjenbrukte prosjekter
- Konfigurere og tilpasse AI-agenter med verktøy
- Distribuere RAG- (genereringsapplikasjoner med gjenfinning) -applikasjoner

---

## 📚 Leksjoner

| # | Leksjon | Beskrivelse | Tid |
|---|--------|-------------|------|
| 1 | [Microsoft Foundry-integrasjon](microsoft-foundry-integration.md) | GA-pakke, arbeidsflyt fra lokal vert til sky og evalueringer | 60 min |
| 2 | [Veiledning for AI-agenter](agents.md) | Distribuer intelligente agenter med verktøy | 45 min |
| 3 | [Distribusjon av AI-modeller](ai-model-deployment.md) | Distribuer og konfigurer AI-modeller | 30 min |
| 4 | [Praktisk AI-verksted](ai-workshop-lab.md) | Praktisk: Utforsk en mal og planlegg konverteringen | 2–3 timer |

---

## 🚀 Hurtigstart

Velg ett alternativ i en ny, tom katalog. Punktumet til slutt `.` initialiserer gjeldende katalog; ellers kan AZD opprette en underkatalog uten å endre gjeldende arbeidskatalog i skallet.

For **distribusjonsløypen for GA-agentkode**, begynn med den [veiledede gjennomgangen](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Den krever AZD 1.37.0+, oppdatert uv, Python 3.13+, Foundry-tillatelser og modellkvote. De komplette applikasjonsmalene nedenfor er alternativer, ikke forutsetninger for denne gjennomgangen.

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

## 🤖 Utvalgte AI-maler

| Mal | Beskrivelse | Tjenester |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG-chat med kildehenvisninger | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | AI-agent med verktøy | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Enkel AI-chat | OpenAI + Container Apps |

---

## 💰 Kostnadsoversikt

Dette er veiledende intervaller, ikke pristilbud eller øvre grenser; modelltrafikk, Search-/beregnings-SKU-er, region og valgfrie funksjoner kan føre til høyere kostnader. Se gjeldende prisveiledning for eksempelet du har valgt før du klargjør ressurser.

| Miljø | Estimert månedlig kostnad |
|-------------|----------------------|
| Utvikling | $80-150 |
| Testmiljø | $150-300 |
| Produksjon | $300-3,500+ |

**Opprydding:** Se gjennom `azd down` før du bekrefter: For et nyopprettet Foundry-prosjekt sletter dette ressursgruppen og alt den inneholder. For et gjenbrukt Foundry-prosjekt lar det prosjektet og agentressursene være på plass; følg [veiledningen for opprydding i gjennomgangen](microsoft-foundry-integration.md#7-clean-up-deliberately) for å fjerne uønskede ressurser separat.

---

## 🔗 Navigasjon

| Retning | Kapittel |
|-----------|---------|
| **Forrige** | [Kapittel 1: Grunnlag](../chapter-01-foundation/README.md) |
| **Neste** | [Kapittel 3: Konfigurasjon](../chapter-03-configuration/README.md) |
| **Hopp til** | [Kapittel 8: Produksjonsmønstre](../chapter-08-production/README.md) |

---

## 📖 Relaterte ressurser

- [Feilsøking av AI](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [Beste praksis for AI i produksjon](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->