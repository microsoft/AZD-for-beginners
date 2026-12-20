# Kapittel 7: Feilsøking og avlusning

**📚 Kurs**: [AZD For Beginners](../../README.md) | **⏱️ Varighet**: 1–1,5 timer | **⭐ Vanskelighetsgrad**: Middels

---

## Oversikt

Dette kapittelet hjelper deg med å diagnostisere og løse vanlige problemer når du arbeider med Azure Developer CLI. Her ser vi på alt fra distribusjonsfeil til AI-spesifikke problemer.

> **Omfang for gjennomgang:** Veiledningen for kommandoer i kapittelet ble kontrollert mot `azd 1.37.2`
> i november. Den separate [valideringen av eksempler i desember](../../examples/VALIDATION.md)
> bruker `azd 1.40.2` og registrerer faktiske tjenestefeil og begrensninger.
> Erstatt eksemplenes ressursnavn og ID-er; publiser aldri rå, private diagnostikkdata.

## Læringsmål

Når du har fullført dette kapittelet, kan du:
- Diagnostisere vanlige AZD-distribusjonsfeil
- Feilsøke problemer med autentisering og tillatelser
- Løse problemer med tilkobling til AI-tjenester
- Bruke Azure Portal og CLI til feilsøking

---

## 📚 Leksjoner

| # | Leksjon | Beskrivelse | Tid |
|---|--------|-------------|------|
| 1 | [Vanlige problemer](common-issues.md) | Problemer som ofte oppstår | 30 min |
| 2 | [Feilsøkingsveiledning](debugging.md) | Trinnvise strategier for feilsøking | 45 min |
| 3 | [Feilsøking av AI](ai-troubleshooting.md) | AI-spesifikke problemer | 30 min |

---

## 🚨 Raske løsninger

### Problemer med autentisering
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### Feil under klargjøring
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### Ressurskonflikter
Undersøk først den eksisterende ressursen og distribusjonsfeilene. Ikke slett et delt miljø eller produksjonsmiljø for å løse en navnekonflikt. For et **nytt, midlertidig miljø**, bruk et unikt navn:

```bash
azd env new different-name
azd up
```

### Kvoten er overskredet
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

Hvis du endrer `AZURE_LOCATION` flyttes ikke eksisterende ressurser, og det kan føre til plasseringskonflikter ved ny distribusjon.

---

## 📋 Referanse for feilkoder

| Feil | Årsak | Løsning |
|-------|-------|----------|
| `AuthenticationError` | Ikke logget på | `azd auth login` |
| `ResourceNotFound` | Ressurs mangler | Kontroller ressursnavnene |
| `QuotaExceeded` | Abonnementsgrenser | Be om økt kvote |
| `InvalidTemplate` | Syntaksfeil i Bicep | `az bicep build` |
| `Conflict` | Ressursen finnes allerede | Bruk et nytt navn eller slett ressursen |
| `Forbidden` | Utilstrekkelige tillatelser | Kontroller RBAC-rollene |

---

## 🔄 Tilbakestilling og gjenoppretting

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

En fullstendig tilbakestilling sletter data og kan endre endepunkter. Ta sikkerhetskopi først, og gå gjennom de interaktive spørsmålene om sletting. `--force --purge` er bare aktuelt for midlertidige miljøer når det er meningen å utføre en irreversibel sletting.

---

## 🔗 Navigasjon

| Retning | Kapittel |
|-----------|---------|
| **Forrige** | [Kapittel 6: Før distribusjon](../chapter-06-pre-deployment/README.md) |
| **Neste** | [Kapittel 8: Produksjon](../chapter-08-production/README.md) |

---

## 📖 Relaterte ressurser

- [Kontroller før distribusjon](../chapter-06-pre-deployment/preflight-checks.md)
- [Konfigurasjonsveiledning](../chapter-03-configuration/configuration.md)
- [AZD-problemer på GitHub](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->