# Hoofdstuk 7: Problemen oplossen en debuggen

**📚 Cursus**: [AZD For Beginners](../../README.md) | **⏱Duur**: 1-1,5 uur | **⭐ Complexiteit**: Gemiddeld

---

## Overzicht

In dit hoofdstuk leer je veelvoorkomende problemen met Azure Developer CLI vaststellen en oplossen. Van mislukte implementaties tot problemen die specifiek zijn voor AI.

> **Reikwijdte van de controle:** De opdrachtinstructies in dit hoofdstuk zijn gecontroleerd aan de hand van `azd 1.37.2`
> in november. De afzonderlijke [validatie van het voorbeeld in december](../../examples/VALIDATION.md)
> gebruikt `azd 1.40.2` en legt daadwerkelijke servicefouten en beperkingen vast.
> Vervang voorbeeldnamen en -ID's van resources; publiceer nooit onbewerkte privédiagnostische gegevens.

## Leerdoelen

Na het voltooien van dit hoofdstuk kun je:
- Veelvoorkomende AZD-implementatiefouten vaststellen
- Problemen met verificatie en machtigingen opsporen
- Problemen met de connectiviteit van AI-services oplossen
- Azure Portal en CLI gebruiken om problemen op te lossen

---

## 📚 Lessen

| # | Les | Beschrijving | Duur |
|---|--------|-------------|------|
| 1 | [Veelvoorkomende problemen](common-issues.md) | Veelvoorkomende problemen | 30 min |
| 2 | [Handleiding voor debuggen](debugging.md) | Stapsgewijze strategieën voor debuggen | 45 min |
| 3 | [Problemen met AI oplossen](ai-troubleshooting.md) | Problemen die specifiek zijn voor AI | 30 min |

---

## 🚨 Snelle oplossingen

### Problemen met verificatie
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### Mislukte inrichting
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### Conflicten met resources
Controleer eerst de bestaande resource en implementatiefouten. Verwijder geen gedeelde of productieomgeving om een naamconflict op te lossen. Voor een **nieuwe wegwerpomgeving**, gebruik je een unieke naam:

```bash
azd env new different-name
azd up
```

### Quotalimiet overschreden
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

Het wijzigen van `AZURE_LOCATION` verplaatst bestaande resources niet en kan bij een nieuwe implementatie locatieconflicten veroorzaken.

---

## 📋 Naslag voor foutcodes

| Fout | Oorzaak | Oplossing |
|-------|-------|----------|
| `AuthenticationError` | Niet aangemeld | `azd auth login` |
| `ResourceNotFound` | Resource ontbreekt | Controleer de resourcenamen |
| `QuotaExceeded` | Abonnementsbeperkingen | Vraag een quotaverhoging aan |
| `InvalidTemplate` | Bicep-syntaxisfout | `az bicep build` |
| `Conflict` | Resource bestaat al | Gebruik een nieuwe naam of verwijder de resource |
| `Forbidden` | Onvoldoende machtigingen | Controleer de RBAC-rollen |

---

## 🔄 Opnieuw instellen en herstellen

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

Bij een volledige reset worden gegevens verwijderd en kunnen eindpunten veranderen. Maak eerst een back-up en controleer de interactieve verwijderingsprompts. `--force --purge` is alleen geschikt voor wegwer omgevingen waarin onomkeerbare verwijdering de bedoeling is.

---

## 🔗 Navigatie

| Richting | Hoofdstuk |
|-----------|---------|
| **Vorige** | [Hoofdstuk 6: Voor de implementatie](../chapter-06-pre-deployment/README.md) |
| **Volgende** | [Hoofdstuk 8: Productie](../chapter-08-production/README.md) |

---

## 📖 Gerelateerde informatiebronnen

- [Controles vóór de implementatie](../chapter-06-pre-deployment/preflight-checks.md)
- [Configuratiehandleiding](../chapter-03-configuration/configuration.md)
- [AZD GitHub-problemen](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->