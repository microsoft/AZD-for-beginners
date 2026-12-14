# Hoofdstuk 3: Configuratie en authenticatie

**📚 Cursus**: [AZD For Beginners](../../README.md) | **⏱Duur**: 90-150 minuten, inclusief integratieoefeningen | **⭐ Complexiteit**: Gemiddeld

---

## Overzicht

In dit hoofdstuk komen omgevingsconfiguratie, authenticatiepatronen en aanbevolen beveiligingsmethoden voor implementaties met Azure Developer CLI aan bod.

> **Reikwijdte van de controle:** De opdrachten in dit hoofdstuk zijn gecontroleerd aan de hand van `azd 1.37.2` in november.
> De afzonderlijke [validatie van het voorbeeld in december](../../examples/VALIDATION.md) gebruikt
> `azd 1.40.2` en bevat geselecteerde livecontroles in Azure, niet elk lesfragment.

## Leerdoelen

Na het voltooien van dit hoofdstuk kun je:
- De AZD-configuratiehiërarchie beheersen
- Meerdere omgevingen beheren (ontwikkeling, staging, productie)
- Beveiligde authenticatie met beheerde identiteiten implementeren
- Omgevingsspecifieke instellingen configureren

---

## 📚 Lessen

| # | Les | Beschrijving | Tijd |
|---|--------|-------------|------|
| 1 | [Configuratiehandleiding](configuration.md) | Omgevingen instellen en beheren | 30 min |
| 2 | [Authenticatie en beveiliging](authsecurity.md) | Patronen voor beheerde identiteiten en RBAC | 30 min |

---

## 🚀 Snel aan de slag

Voer dit uit vanuit de hoofdmap van een **reeds geïnitialiseerde azd-applicatie**, en niet vanuit de cursusrepository. Gebruik ongebruikte omgevingsnamen als deze al bestaan.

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

`SKU_NAME` is bedoeld ter illustratie: het heeft alleen invloed op de infrastructuur als je sjabloon deze expliciet gebruikt. Gewone `azd env set` waarden worden lokaal in platte tekst opgeslagen; dit is geen veilige opslag voor geheimen.

---

## 🔧 Configuratiehiërarchie

Houd drie verschillende configuratieoppervlakken gescheiden: globale voorkeuren (`azd config`), de projectstructuur (`azure.yaml`)en waarden per omgeving (`azd env`). Vlaggen overschrijven alleen de instellingen waarvoor ze daadwerkelijk ondersteuning bieden; er is geen universele overlay van willekeurige omgevingsvariabelen op `azure.yaml` of Bicep.

---

## 🔐 Aanbevolen beveiligingsmethoden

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

## 🔗 Navigatie

| Richting | Hoofdstuk |
|-----------|---------|
| **Vorige** | [Hoofdstuk 2: AI-ontwikkeling](../chapter-02-ai-development/README.md) |
| **Volgende** | [Hoofdstuk 4: Infrastructuur](../chapter-04-infrastructure/README.md) |

---

## 📖 Gerelateerde bronnen

- [Controles vóór implementatie](../chapter-06-pre-deployment/README.md)
- [Probleemoplossing](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->