# Hoofdstuk 1: Fundamenten en snel aan de slag

**📚 Cursus**: [AZD voor beginners](../../README.md) | **⏱️ Duur**: 75-120 minuten inclusief de eerste implementatie; aanvullende oefeningen duren langer | **⭐ Complexiteit**: Beginnersniveau

---

## Overzicht

In dit hoofdstuk maak je kennis met Azure Developer CLI (azd) en de basisprincipes ervan. Je leert de belangrijkste concepten, installeert de tools en implementeert je eerste toepassing in Azure.

> **Reikwijdte van de controle:** De opdrachten in dit hoofdstuk zijn gecontroleerd aan de hand van `azd 1.37.2` in november.
> De afzonderlijke [validatie van het voorbeeld in december](../../examples/VALIDATION.md) gebruikt
> `azd 1.40.2` en bevat een selectie van live controles in Azure, niet elk lesfragment.

## Leerdoelen

Na het voltooien van dit hoofdstuk kun je:
- Begrijpen wat Azure Developer CLI is en waarin het verschilt van Azure CLI
- AZD op je platform installeren en configureren
- Je eerste toepassing implementeren in Azure met `azd up`
- Resources opruimen met `azd down`

---

## 📚 Lessen

| # | Les | Beschrijving | Tijd |
|---|--------|-------------|------|
| 1 | [AZD-basisprincipes](azd-basics.md) | Kernconcepten, terminologie en projectstructuur | 15 min |
| 2 | [Installatie en configuratie](installation.md) | Installatiehandleidingen per platform | 10 min |
| 3 | [Je eerste project](first-project.md) | Praktijkoefening: een web-app implementeren in Azure | 20 min |
| 4 | [Je eigen app gebruiken](bring-your-own-app.md) | azd toevoegen aan een bestaand project | 15 min |
| 5 | [Dev-containers en Codespaces](dev-containers.md) | Reproduceerbare azd-omgevingen met dev-containers | 15 min |

---

## ✅ Begin hier: controleer je configuratie

Controleer voordat je begint of je lokale computer klaar is voor de sjabloon uit hoofdstuk 1:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Als het script ontbrekende tools meldt, installeer die dan eerst en ga daarna verder met het hoofdstuk.

---

## 🚀 Snel aan de slag

Voer deze Bash-opdrachten uit vanuit de hoofdmap van de repository terwijl Docker actief is. Gebruik het
onderhouden lokale Flask-voorbeeldproject; de oudere todo-sjablonen zijn gearchiveerd.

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

Verwachte health-respons: HTTP 200 met `"status": "healthy"`. Volg de
[handleiding bij het voorbeeld](../../../../examples/container-app/simple-flask-api) voor CRUD-controles.
Controleer in Azure of de resources zijn verwijderd; gebruik force of purge niet standaard.

---

## ✅ Succescriteria

Na het voltooien van dit hoofdstuk kun je:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 Navigatie

| Richting | Hoofdstuk |
|-----------|---------|
| **Volgende** | [Hoofdstuk 2: AI-first ontwikkeling](../chapter-02-ai-development/README.md) |
| **Overslaan naar** | [Hoofdstuk 3: Configuratie](../chapter-03-configuration/README.md) |

---

## 📖 Gerelateerde bronnen

- [Spiekbrief met opdrachten](../../resources/cheat-sheet.md)
- [Veelgestelde vragen](../../resources/faq.md)
- [Woordenlijst](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->