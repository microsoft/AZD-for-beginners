# Kapittel 2: AI-først-utvikling

**📚 Kurs**: [AZD for nybegynnere](../../README.md) | **⏱️ Varighet**: 4–5 timer inkludert workshopen | **⭐ Kompleksitet**: Middels

---

## Oversikt

Dette kapittelet handler om å distribuere AI-drevne applikasjoner ved hjelp av Azure Developer CLI og Microsoft Foundry-tjenester. Fra enkle AI-chatapper til intelligente agenter med verktøy.

> **Foundry GA-oppdatering (2026-11-09):** Den `microsoft.foundry` 1.0-pakken er [generelt tilgjengelig](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Bruk `azd >= 1.37.0`; evalueringer installeres separat. Gjennomgangen av [vertsbaserte agenter](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) dekker lokal testing med Agent Inspector og ekstern distribusjon av kode. Dette er en dokumentasjonsgjennomgang, ikke en validering av en aktiv distribusjon; valgfrie forhåndsversjonsfunksjoner beholder sin egen status.

## Læringsmål

Når du har fullført dette kapittelet, kan du:
- Distribuere AI-applikasjoner ved hjelp av forhåndsbygde AZD-maler
- Forstå integrasjonen mellom Microsoft Foundry og AZD
- Installere GA-pakken og teste en vertsbasert agent lokalt før du distribuerer kildekoden til Foundry
- Gå gjennom `azure.yaml`, evalueringsressurser og opprydding for nye kontra gjenbrukte prosjekter
- Konfigurere og tilpasse AI-agenter med verktøy
- Distribuere RAG (generering med gjenfinning) applikasjoner

---

## 📚 Leksjoner

| # | Leksjon | Beskrivelse | Tid |
|---|--------|-------------|------|
| 1 | [Microsoft Foundry-integrasjon](microsoft-foundry-integration.md) | GA-pakke, arbeidsflyt fra lokal testing av vertsbaserte agenter til skyen og evalueringer | 60 min |
| 2 | [Veiledning for AI-agenter](agents.md) | Distribuer intelligente agenter med verktøy | 45 min |
| 3 | [Distribusjon av AI-modeller](ai-model-deployment.md) | Distribuer og konfigurer AI-modeller | 30 min |
| 4 | [Praktisk AI-øvelse](ai-workshop-lab.md) | Praktisk: Utforsk en mal og planlegg konverteringen | 2–3 timer |

---

## 🚀 Hurtigstart

Velg ett alternativ i en ny, tom katalog. Det avsluttende `.` initialiserer den gjeldende katalogen; ellers kan AZD opprette en underkatalog uten å endre arbeidskatalogen til skallet ditt.

For **GA-arbeidsflyten for kodeutrulling av vertsbaserte agenter**, begynn med den [veiledede gjennomgangen](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Den krever AZD 1.37.0+, en oppdatert versjon av uv, Python 3.13+, Foundry-tillatelser og modellkvote. De fullstendige applikasjonsmalene nedenfor er alternativer, ikke forutsetninger for denne gjennomgangen.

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
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Grunnleggende AI-chat | OpenAI + Container Apps |

---

## 💰 Kostnadsbevissthet

Dette er omtrentlige intervaller, ikke pristilbud eller øvre grenser; modelltrafikk, Search/beregnings-SKU-er, region og valgfrie funksjoner kan føre til høyere kostnader. Gå gjennom den gjeldende prisinformasjonen for eksempelet du har valgt før klargjøring.

| Miljø | Anslått månedlig kostnad |
|-------------|----------------------|
| Utvikling | $80-150 |
| Testmiljø | $150-300 |
| Produksjon | $300-3,500+ |

**Opprydding:** Gå gjennom `azd down` før du bekrefter: For et nyopprettet Foundry-prosjekt slettes ressursgruppen og alt innholdet i den. For et gjenbrukt Foundry-prosjekt beholdes prosjektet og agentressursene; følg [veiledningen for opprydding](microsoft-foundry-integration.md#7-clean-up-deliberately) for å fjerne uønskede ressurser separat.

---

## 🔗 Navigasjon

| Retning | Kapittel |
|-----------|---------|
| **Forrige** | [Kapittel 1: Grunnlag](../chapter-01-foundation/README.md) |
| **Neste** | [Kapittel 3: Konfigurasjon](../chapter-03-configuration/README.md) |
| **Hopp til** | [Kapittel 8: Produksjonsmønstre](../chapter-08-production/README.md) |

---

## 📖 Relaterte ressurser

- [Feilsøking for AI](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [Beste praksis for AI i produksjon](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->