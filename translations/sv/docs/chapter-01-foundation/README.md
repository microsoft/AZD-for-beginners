# Kapitel 1: Grunderna och snabbstart

**📚 Kurs**: [AZD för nybörjare](../../README.md) | **⏱Varaktighet**: 75–120 minuter inklusive den första distributionen; ytterligare övningar tar längre tid | **⭐ Svårighetsgrad**: Nybörjare

---

## Översikt

I det här kapitlet introduceras Azure Developer CLI (azd) och dess grunder. Du får lära dig grundläggande begrepp, installera verktygen och distribuera ditt första program till Azure.

> **Granskningens omfattning:** Kapitelkommandona granskades mot `azd 1.37.2` i november.
> Den separata [valideringen av exempel i december](../../examples/VALIDATION.md) använder
> `azd 1.40.2` och omfattar utvalda livekontroller i Azure, inte varje lektionsfragment.

## Lärandemål

När du har slutfört det här kapitlet kommer du att kunna:
- Förstå vad Azure Developer CLI är och hur det skiljer sig från Azure CLI
- Installera och konfigurera AZD på din plattform
- Distribuera ditt första program till Azure med `azd up`
- Rensa bort resurser med `azd down`

---

## 📚 Lektioner

| # | Lektion | Beskrivning | Tid |
|---|--------|-------------|------|
| 1 | [Grunderna i AZD](azd-basics.md) | Grundläggande begrepp, terminologi och projektstruktur | 15 min |
| 2 | [Installation och konfiguration](installation.md) | Installationsguider för olika plattformar | 10 min |
| 3 | [Ditt första projekt](first-project.md) | Praktisk övning: Distribuera en webbapp till Azure | 20 min |
| 4 | [Använd din egen app](bring-your-own-app.md) | Lägg till azd i ett befintligt projekt som du redan har | 15 min |
| 5 | [Dev-containrar och Codespaces](dev-containers.md) | Reproducerbara azd-miljöer med dev-containrar | 15 min |

---

## ✅ Börja här: Verifiera din konfiguration

Innan du börjar bör du kontrollera att din lokala dator är redo för mallen i kapitel 1:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Om skriptet rapporterar att verktyg saknas bör du åtgärda det först och sedan fortsätta med kapitlet.

---

## 🚀 Snabbstart

Kör dessa Bash-kommandon från lagringsplatsens rotkatalog medan Docker körs. Använd det
underhållna lokala Flask-exemplet; de äldre todo-mallarna är arkiverade.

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

Förväntat hälsosvar: HTTP 200 med `"status": "healthy"`. Följ
[exempelguiden](../../../../examples/container-app/simple-flask-api) för CRUD-kontroller.
Bekräfta att resurserna har tagits bort i Azure; använd inte force eller purge som standard.

---

## ✅ Framgångskriterier

När du har slutfört det här kapitlet ska du kunna:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 Navigering

| Riktning | Kapitel |
|-----------|---------|
| **Nästa** | [Kapitel 2: AI-först-utveckling](../chapter-02-ai-development/README.md) |
| **Hoppa till** | [Kapitel 3: Konfiguration](../chapter-03-configuration/README.md) |

---

## 📖 Relaterade resurser

- [Kommandofusklapp](../../resources/cheat-sheet.md)
- [Vanliga frågor](../../resources/faq.md)
- [Ordlista](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->