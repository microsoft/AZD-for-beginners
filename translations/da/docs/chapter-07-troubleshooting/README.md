# Kapitel 7: Fejlfinding og debugging

**📚 Kursus**: [AZD for begyndere](../../README.md) | **⏱️ Varighed**: 1-1,5 timer | **⭐ Sværhedsgrad**: Mellemniveau

---

## Oversigt

Dette kapitel hjælper dig med at diagnosticere og løse almindelige problemer, når du arbejder med Azure Developer CLI. Fra fejl under udrulning til AI-specifikke problemer.

> **Gennemgangens omfang:** Kapitlets vejledning om kommandoer blev gennemgået i forhold til `azd 1.37.2`
> i november. Den separate [validering af eksempler i december](../../examples/VALIDATION.md)
> bruger `azd 1.40.2` og registrerer faktiske tjenestefejl og begrænsninger.
> Erstat eksempler på ressourcenavne og id'er; offentliggør aldrig rå private diagnosticeringsdata.

## Læringsmål

Når du har gennemført dette kapitel, kan du:
- Diagnosticere almindelige fejl ved AZD-udrulning
- Fejlfinde problemer med godkendelse og tilladelser
- Løse problemer med forbindelsen til AI-tjenester
- Bruge Azure Portal og CLI til fejlfinding

---

## 📚 Lektioner

| # | Lektion | Beskrivelse | Tid |
|---|--------|-------------|------|
| 1 | [Almindelige problemer](common-issues.md) | Ofte forekommende problemer | 30 min. |
| 2 | [Fejlfindingsvejledning](debugging.md) | Trinvis fejlfindingsstrategi | 45 min. |
| 3 | [Fejlfinding af AI](ai-troubleshooting.md) | AI-specifikke problemer | 30 min. |

---

## 🚨 Hurtige løsninger

### Problemer med godkendelse
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### Fejl ved klargøring
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### Ressourcekonflikter
Undersøg først den eksisterende ressource og fejlene ved udrulningen. Slet ikke et delt produktionsmiljø for at løse en navnekonflikt. Til et **nyt, midlertidigt miljø**, skal du bruge et entydigt navn:

```bash
azd env new different-name
azd up
```

### Kvote overskredet
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

Ændring af `AZURE_LOCATION` flytter ikke eksisterende ressourcer og kan medføre placeringskonflikter ved genudrulning.

---

## 📋 Reference over fejlkoder

| Fejl | Årsag | Løsning |
|-------|-------|----------|
| `AuthenticationError` | Ikke logget ind | `azd auth login` |
| `ResourceNotFound` | Ressource mangler | Kontrollér ressourcenavne |
| `QuotaExceeded` | Abonnementsgrænser | Anmod om en kvoteforøgelse |
| `InvalidTemplate` | Bicep-syntaksfejl | `az bicep build` |
| `Conflict` | Ressourcen findes | Brug et nyt navn, eller slet ressourcen |
| `Forbidden` | Utilstrækkelige tilladelser | Kontrollér RBAC-roller |

---

## 🔄 Nulstilling og gendannelse

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

En fuld nulstilling sletter data og kan ændre slutpunkter. Tag en sikkerhedskopi først, og gennemgå de interaktive sletteprompter. `--force --purge` er kun passende for midlertidige miljøer, hvor det er hensigten at foretage en uigenkaldelig sletning.

---

## 🔗 Navigation

| Retning | Kapitel |
|-----------|---------|
| **Forrige** | [Kapitel 6: Før udrulning](../chapter-06-pre-deployment/README.md) |
| **Næste** | [Kapitel 8: Produktion](../chapter-08-production/README.md) |

---

## 📖 Relaterede ressourcer

- [Kontroller før udrulning](../chapter-06-pre-deployment/preflight-checks.md)
- [Konfigurationsvejledning](../chapter-03-configuration/configuration.md)
- [AZD-problemer på GitHub](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->