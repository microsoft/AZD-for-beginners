# Hoofdstuk 4: Infrastructuur als code en implementatie

**📚 Cursus**: [AZD voor beginners](../../README.md) | **⏱️ Duur**: 2-3 uur leestijd; trek extra tijd uit voor implementatieoefeningen | **⭐ Complexiteit**: Gemiddeld

---

## Overzicht

Dit hoofdstuk behandelt patronen voor infrastructuur als code (IaC) met Bicep-sjablonen, het inrichten van resources en implementatiestrategieën met Azure Developer CLI.

> **Reikwijdte van de controle:** De opdrachten in dit hoofdstuk zijn gecontroleerd aan de hand van `azd 1.37.2` in november.
> De afzonderlijke [validatie van het voorbeeld in december](../../examples/VALIDATION.md) gebruikt
> `azd 1.40.2` en omvat geselecteerde livecontroles in Azure, niet elk lesfragment.

## Leerdoelen

Na het voltooien van dit hoofdstuk kun je:
- De structuur en syntaxis van Bicep-sjablonen begrijpen
- Azure-resources inrichten met `azd provision`
- Applicaties implementeren met `azd deploy`
- Blue-green- en rolling-implementatiestrategieën toepassen

---

## 📚 Lessen

| # | Les | Beschrijving | Tijd |
|---|--------|-------------|------|
| 1 | [Resources inrichten](provisioning.md) | Azure-resources beheren met AZD | 45 min |
| 2 | [Implementatiehandleiding](deployment-guide.md) | Strategieën voor applicatie-implementatie | 45 min |
| 3 | [Je eigen sjabloon maken](custom-templates.md) | Herbruikbare azd-sjablonen bouwen en publiceren | 30 min |

---

## 🚀 Snel aan de slag

Gebruik vanuit de hoofdmap van de repository het onderhouden Flask-voorbeeld terwijl Docker actief is.
Bekijk eerst het voorbeeld en richt daarna alleen resources in en implementeer ze in de leeromgeving van je keuze.

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new infrastructure-practice

# Preview what will be created
azd provision --preview

# Provision infrastructure only
azd provision

# Deploy code only
azd deploy

# Verify the application, not just provisioning
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Je kunt ook `azd up` combineert het inrichten en implementeren; voer dit niet uit als
een aanvullende verplichte stap. Controleer na verificatie `azd down` en bevestig
de verwijdering van de resources van de geselecteerde omgeving.

---

## 📁 AZD-projectstructuur

```
my-project/
├── azure.yaml            # ← Project definition
├── infra/                # ← Infrastructure as Code
│   ├── main.bicep        # Entry point
│   ├── main.parameters.json
│   └── modules/          # Reusable components
│       ├── web.bicep
│       └── database.bicep
└── src/                  # Application code
    └── api/
```

---

## 🔧 Essentiële opdrachten

| Opdracht | Beschrijving |
|---------|-------------|
| `azd init` | Project initialiseren |
| `azd provision` | Azure-resources maken |
| `azd deploy` | Applicatiecode implementeren |
| `azd up` | inrichten + implementeren |
| `azd down` | Controleer en verwijder de beheerde resources van de geselecteerde omgeving |

---

## 🔗 Navigatie

| Richting | Hoofdstuk |
|-----------|---------|
| **Vorige** | [Hoofdstuk 3: Configuratie](../chapter-03-configuration/README.md) |
| **Volgende** | [Hoofdstuk 5: Multi-agentoplossingen](../chapter-05-multi-agent/README.md) |

---

## 📖 Gerelateerde bronnen

- [Controles vóór implementatie](../chapter-06-pre-deployment/README.md)
- [Voorbeelden van container-apps](../../examples/container-app/README.md)
- [Voorbeeld van een database-app](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->