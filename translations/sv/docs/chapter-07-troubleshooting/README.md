# Kapitel 7: Felsökning och avlusning

**📚 Kurs**: [AZD för nybörjare](../../README.md) | **⏱Varaktighet**: 1–1,5 timmar | **⭐ Svårighetsgrad**: Medel

---

## Översikt

I det här kapitlet får du hjälp att diagnostisera och lösa vanliga problem när du arbetar med Azure Developer CLI. Från distributionsfel till AI-specifika problem.

> **Granskningsomfattning:** Kapitlets kommandovägledning granskades mot `azd 1.37.2`
> i november. Den separata [valideringen av exempel i december](../../examples/VALIDATION.md)
> använder `azd 1.40.2` och dokumenterar faktiska tjänstefel och begränsningar.
> Ersätt exempel på resursnamn och ID:n; publicera aldrig rå, privat diagnostikinformation.

## Lärandemål

När du har slutfört det här kapitlet kan du:
- Diagnostisera vanliga distributionsfel i AZD
- Felsöka problem med autentisering och behörigheter
- Lösa problem med anslutning till AI-tjänster
- Använda Azure Portal och CLI för felsökning

---

## 📚 Lektioner

| # | Lektion | Beskrivning | Tid |
|---|--------|-------------|------|
| 1 | [Vanliga problem](common-issues.md) | Problem som ofta förekommer | 30 min |
| 2 | [Felsökningsguide](debugging.md) | Felsökningsstrategier steg för steg | 45 min |
| 3 | [AI-felsökning](ai-troubleshooting.md) | AI-specifika problem | 30 min |

---

## 🚨 Snabba lösningar

### Autentiseringsproblem
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### Etableringsfel
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### Resurskonflikter
Kontrollera först den befintliga resursen och distributionsfelen. Ta inte bort en delad miljö eller produktionsmiljö för att lösa en namnkonflikt. För en **ny miljö som kan tas bort**, använder du ett unikt namn:

```bash
azd env new different-name
azd up
```

### Kvoten har överskridits
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

Att ändra `AZURE_LOCATION` flyttar inte befintliga resurser och kan orsaka platskonflikter vid omdistribution.

---

## 📋 Referens för felkoder

| Fel | Orsak | Lösning |
|-------|-------|----------|
| `AuthenticationError` | Inte inloggad | `azd auth login` |
| `ResourceNotFound` | Resurs saknas | Kontrollera resursnamnen |
| `QuotaExceeded` | Prenumerationsgränser | Begär en kvothöjning |
| `InvalidTemplate` | Syntaxfel i Bicep | `az bicep build` |
| `Conflict` | Resursen finns redan | Använd ett nytt namn eller ta bort resursen |
| `Forbidden` | Otillräckliga behörigheter | Kontrollera RBAC-roller |

---

## 🔄 Återställning och återhämtning

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

En fullständig återställning tar bort data och kan ändra slutpunkter. Säkerhetskopiera först och granska de interaktiva bekräftelserna för borttagning. `--force --purge` är endast lämplig för miljöer som kan tas bort när avsikten är att utföra en oåterkallelig borttagning.

---

## 🔗 Navigering

| Riktning | Kapitel |
|-----------|---------|
| **Föregående** | [Kapitel 6: Förberedelser inför distribution](../chapter-06-pre-deployment/README.md) |
| **Nästa** | [Kapitel 8: Produktion](../chapter-08-production/README.md) |

---

## 📖 Relaterade resurser

- [Kontroller före distribution](../chapter-06-pre-deployment/preflight-checks.md)
- [Konfigurationsguide](../chapter-03-configuration/configuration.md)
- [AZD-problem på GitHub](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->