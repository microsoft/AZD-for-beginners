# Hoofdstuk 6: Planning en validatie vóór de implementatie

**📚 Cursus**: [AZD For Beginners](../../README.md) | **⏱Duur**: 2-4 uur lezen; extra tijd voor aangepaste labs | **⭐ Complexiteit**: Gemiddeld–gevorderd

---

## Overzicht

Dit hoofdstuk behandelt essentiële plannings- en validatiestappen vóór de implementatie van je toepassing. Leer kostbare fouten te voorkomen met een goede capaciteitsplanning, SKU-selectie en controles voorafgaand aan de implementatie.

> **Reikwijdte van de beoordeling:** De opdrachtinstructies in dit hoofdstuk zijn gecontroleerd aan de hand van `azd 1.37.2`
> in november. De afzonderlijke [voorbeeldvalidatie van december](../../examples/VALIDATION.md)
> gebruikt `azd 1.40.2` en laat zien dat previews en quota geen capaciteits
> reserveringen zijn. Langere lesfragmenten zijn geen volledige implementatieprojecten.

## Leerdoelen

Na het voltooien van dit hoofdstuk kun je:
- Controles voorafgaand aan de implementatie uitvoeren
- Capaciteit plannen en resourcevereisten schatten
- Geschikte SKU's selecteren om kosten te optimaliseren
- Application Insights configureren voor bewaking
- Patronen voor coördinatie tussen meerdere agents en de vereisten voor hun implementatie begrijpen

---

## 📚 Lessen

| # | Les | Beschrijving | Tijd |
|---|--------|-------------|------|
| 1 | [Controles voorafgaand aan de implementatie](preflight-checks.md) | Configuratie valideren vóór de implementatie | 15 min |
| 2 | [Capaciteitsplanning](capacity-planning.md) | Resourcevereisten schatten | 20 min |
| 3 | [SKU-selectie](sku-selection.md) | Geschikte prijscategorieën kiezen | 15 min |
| 4 | [Application Insights](application-insights.md) | Bewaking configureren | 20 min |
| 5 | [Coördinatiepatronen](coordination-patterns.md) | Geavanceerd ontwerp voor orkestratie met meerdere agents | 60-75 min |

---

## 🚀 Snel aan de slag

```bash
# Check subscription quotas
az vm list-usage --location eastus --output table

# Preview infrastructure changes (inspect template hooks before running)
azd provision --preview

# Validate Bicep syntax
az bicep build --file infra/main.bicep

# Check environment configuration
azd env get-values
```

---

## ☑️ Checklist vóór de implementatie

### Vóór `azd provision`

- [ ] Quota voor de regio gecontroleerd
- [ ] SKU's op de juiste manier geselecteerd
- [ ] Kostenraming beoordeeld
- [ ] Naamgevingsconventie consistent
- [ ] Beveiliging/RBAC geconfigureerd

### Vóór `azd deploy`

- [ ] Omgevingsvariabelen ingesteld
- [ ] Geheimen in Key Vault
- [ ] Verbindingsreeksen gecontroleerd
- [ ] Healthchecks geconfigureerd

---

## 💰 Handleiding voor SKU-selectie

| Workload | Ontwikkeling | Productie |
|----------|-------------|------------|
| Container Apps | Verbruik | Verbruik of een toegewezen workloadprofiel, gebaseerd op gemeten belasting |
| App Service | B1/B2 | P1v3+ |
| Azure OpenAI-modellen | Ondersteund implementatietype met betalen per gebruik | Betalen per gebruik of ingerichte doorvoer; model/afhankelijk van regio |
| AI Search | Gratis/Basic binnen de limieten | Basic- of Standard-categorie, afgestemd op de index, replica's en querybelasting |

---

## 🔗 Navigatie

| Richting | Hoofdstuk |
|-----------|---------|
| **Vorige** | [Hoofdstuk 5: Meerdere agents](../chapter-05-multi-agent/README.md) |
| **Volgende** | [Hoofdstuk 7: Problemen oplossen](../chapter-07-troubleshooting/README.md) |

---

## 📖 Gerelateerde bronnen

- [Configuratiehandleiding](../chapter-03-configuration/configuration.md)
- [Implementatiehandleiding](../chapter-04-infrastructure/deployment-guide.md)
- [Veelvoorkomende problemen](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->