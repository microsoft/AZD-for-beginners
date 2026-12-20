# Kapittel 1: Grunnlag og rask start

**📚 Kurs**: [AZD for nybegynnere](../../README.md) | **⏱️ Varighet**: 75–120 minutter inkludert den første distribusjonen; ekstra øvelser tar lengre tid | **⭐ Kompleksitet**: Nybegynner

---

## Oversikt

Dette kapittelet introduserer Azure Developer CLI (azd) -grunnprinsippene. Du lærer de viktigste konseptene, installerer verktøyene og distribuerer din første applikasjon til Azure.

> **Omfang for gjennomgang:** Kommandoene i kapittelet ble gjennomgått mot `azd 1.37.2` i november.
> Den separate [valideringen av eksemplene i desember](../../examples/VALIDATION.md) bruker
> `azd 1.40.2` og inkluderer utvalgte direktekontroller i Azure, ikke alle fragmentene i leksjonene.

## Læringsmål

Når du har fullført dette kapittelet, kan du:
- Forstå hva Azure Developer CLI er, og hvordan det skiller seg fra Azure CLI
- Installere og konfigurere AZD på plattformen din
- Distribuere din første applikasjon til Azure med `azd up`
- Rydde opp i ressurser med `azd down`

---

## 📚 Leksjoner

| # | Leksjon | Beskrivelse | Tid |
|---|--------|-------------|------|
| 1 | [Grunnleggende om AZD](azd-basics.md) | Kjernebegreper, terminologi og prosjektstruktur | 15 min |
| 2 | [Installasjon og oppsett](installation.md) | Installasjonsveiledninger for ulike plattformer | 10 min |
| 3 | [Ditt første prosjekt](first-project.md) | Praktisk øvelse: Distribuer en nettapp til Azure | 20 min |
| 4 | [Bruk din egen app](bring-your-own-app.md) | Legg til azd i et eksisterende prosjekt du allerede har | 15 min |
| 5 | [Dev-containere og Codespaces](dev-containers.md) | Reproduserbare azd-miljøer med dev-containere | 15 min |

---

## ✅ Start her: Valider oppsettet ditt

Før du begynner, må du kontrollere at den lokale maskinen din er klar for malen i kapittel 1:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Hvis skriptet rapporterer at verktøy mangler, må du installere dem først og deretter fortsette med kapittelet.

---

## 🚀 Rask start

Kjør disse Bash-kommandoene fra rotmappen til repositoriet mens Docker kjører. Bruk
det vedlikeholdte lokale Flask-eksemplet; de eldre todo-malene er arkivert.

```bash
# Check installation
azd version

# Authenticate for AZD
# Optional: az login if you plan to run Azure CLI commands directly
azd auth login

# Review and deploy the local sample
cd examples/container-app/simple-flask-api
azd up

# Verify before cleanup
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"

# Review the selected environment before confirming removal
azd down
```

Forventet helsesvar: HTTP 200 med `"status": "healthy"`. Følg
[veiledningen for eksemplet](../../../../examples/container-app/simple-flask-api) for CRUD-kontroller.
Bekreft at ressursene er fjernet i Azure; ikke bruk force eller purge som standard.

---

## ✅ Suksesskriterier

Når du har fullført dette kapittelet, skal du kunne:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 Navigasjon

| Retning | Kapittel |
|-----------|---------|
| **Neste** | [Kapittel 2: AI-først-utvikling](../chapter-02-ai-development/README.md) |
| **Hopp til** | [Kapittel 3: Konfigurasjon](../chapter-03-configuration/README.md) |

---

## 📖 Relaterte ressurser

- [Hurtigreferanse for kommandoer](../../resources/cheat-sheet.md)
- [Vanlige spørsmål](../../resources/faq.md)
- [Ordliste](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->