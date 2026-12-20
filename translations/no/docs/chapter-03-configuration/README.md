# Kapittel 3: Konfigurasjon og autentisering

**📚 Kurs**: [AZD For Beginners](../../README.md) | **⏱️ Varighet**: 90–150 minutter, inkludert integreringsøvelse | **⭐ Kompleksitet**: Middels

---

## Oversikt

Dette kapitlet dekker miljøkonfigurasjon, autentiseringsmønstre og beste praksis for sikkerhet ved utrulling med Azure Developer CLI.

> **Omfang for gjennomgangen:** Kapittelkommandoene ble gjennomgått mot `azd 1.37.2` i november.
> Den separate [valideringen av desembereksemplene](../../examples/VALIDATION.md) bruker
> `azd 1.40.2` og inkluderer utvalgte livekontroller i Azure, ikke hvert leksjonsfragment.

## Læringsmål

Når du har fullført dette kapitlet, vil du kunne:
- Mestre AZD-konfigurasjonshierarkiet
- Administrere flere miljøer (dev, staging, prod)
- Implementere sikker autentisering med administrerte identiteter
- Konfigurere miljøspesifikke innstillinger

---

## 📚 Leksjoner

| # | Leksjon | Beskrivelse | Tid |
|---|--------|-------------|------|
| 1 | [Konfigurasjonsveiledning](configuration.md) | Oppsett og administrasjon av miljøer | 30 min |
| 2 | [Autentisering og sikkerhet](authsecurity.md) | Mønstre for administrert identitet og RBAC | 30 min |

---

## 🚀 Hurtigstart

Kjør fra roten av et **allerede initialisert azd-program**, ikke kurslageret. Bruk ubrukte miljønavn hvis disse allerede finnes.

```bash
# Create multiple environments
azd env new dev
azd env new staging
azd env new prod

# Switch environments
azd env select prod

# Set environment variables
azd env set AZURE_LOCATION eastus
azd env set SKU_NAME P1v3

# View configuration
azd env get-values
```

`SKU_NAME` er kun illustrerende: det påvirker infrastrukturen bare hvis malen din bruker det eksplisitt. Vanlige `azd env set` verdier lagres lokalt i klartekst; de er ikke sikker lagring av hemmeligheter.

---

## 🔧 Konfigurasjonshierarki

Hold tre ulike konfigurasjonsflater adskilt: globale preferanser (`azd config`), prosjektstruktur (`azure.yaml`), og verdier per miljø (`azd env`). Flagg overstyrer bare innstillingene de faktisk støtter; det finnes ingen universell overlagring av vilkårlige miljøvariabler inn i `azure.yaml` eller Bicep.

---

## 🔐 Beste praksis for sikkerhet

```bash
# Runtime managed identity must be enabled in infrastructure and granted RBAC.
# To authenticate azd itself on an Azure host with an assigned identity:
# azd auth login --managed-identity

# Check AZD authentication status
azd auth login --check-status

# Optional: verify Azure CLI context if you plan to run az commands
az account show

# Re-authenticate if needed
azd auth login

# Optional: refresh Azure CLI authentication for az commands
az login
```

---

## 🔗 Navigasjon

| Retning | Kapittel |
|-----------|---------|
| **Forrige** | [Kapittel 2: AI-utvikling](../chapter-02-ai-development/README.md) |
| **Neste** | [Kapittel 4: Infrastruktur](../chapter-04-infrastructure/README.md) |

---

## 📖 Relaterte ressurser

- [Kontroller før utrulling](../chapter-06-pre-deployment/README.md)
- [Feilsøking](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->