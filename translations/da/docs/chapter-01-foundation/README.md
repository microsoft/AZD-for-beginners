# Kapitel 1: Grundlag og hurtig start

**📚 Kursus**: [AZD for begyndere](../../README.md) | **⏱Varighed**: 75-120 minutter inklusive den første udrulning; yderligere øvelser tager længere tid | **⭐ Sværhedsgrad**: Begynder

---

## Oversigt

Dette kapitel introducerer Azure Developer CLI (azd) grundlæggende funktioner. Du lærer de grundlæggende begreber, installerer værktøjerne og udruller din første applikation til Azure.

> **Gennemgangens omfang:** Kapitlets kommandoer blev gennemgået i forhold til `azd 1.37.2` i november.
> Den separate [validering af eksemplet i december](../../examples/VALIDATION.md) bruger
> `azd 1.40.2` og omfatter udvalgte livekontroller i Azure, ikke alle lektionsfragmenter.

## Læringsmål

Når du har gennemført dette kapitel, kan du:
- Forstå, hvad Azure Developer CLI er, og hvordan det adskiller sig fra Azure CLI
- Installere og konfigurere AZD på din platform
- Udrulle din første applikation til Azure med `azd up`
- Rydde op i ressourcer med `azd down`

---

## 📚 Lektioner

| # | Lektion | Beskrivelse | Tid |
|---|--------|-------------|------|
| 1 | [Grundlæggende om AZD](azd-basics.md) | Grundlæggende begreber, terminologi og projektstruktur | 15 min. |
| 2 | [Installation og konfiguration](installation.md) | Installationsvejledninger til specifikke platforme | 10 min. |
| 3 | [Dit første projekt](first-project.md) | Praktisk øvelse: Udrul en webapp til Azure | 20 min. |
| 4 | [Brug din egen app](bring-your-own-app.md) | Føj azd til et eksisterende projekt, du allerede har | 15 min. |
| 5 | [Dev-containere og Codespaces](dev-containers.md) | Reproducerbare azd-miljøer med dev-containere | 15 min. |

---

## ✅ Start her: Kontrollér din konfiguration

Før du går i gang, skal du sikre dig, at din lokale maskine er klar til skabelonen i kapitel 1:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Hvis scriptet melder om manglende værktøjer, skal du først installere dem og derefter fortsætte med kapitlet.

---

## 🚀 Hurtig start

Kør disse Bash-kommandoer fra rodmappen i repositoryet, mens Docker kører. Brug det
vedligeholdte lokale Flask-eksempel; de ældre todo-skabeloner er arkiveret.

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

Forventet sundhedsrespons: HTTP 200 med `"status": "healthy"`. Følg
[eksempelvejledningen](../../../../examples/container-app/simple-flask-api) for CRUD-kontroller.
Bekræft, at ressourcerne er fjernet i Azure; brug ikke force eller purge som standard.

---

## ✅ Succeskriterier

Når du har gennemført dette kapitel, bør du kunne:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 Navigation

| Retning | Kapitel |
|-----------|---------|
| **Næste** | [Kapitel 2: AI-først-udvikling](../chapter-02-ai-development/README.md) |
| **Spring til** | [Kapitel 3: Konfiguration](../chapter-03-configuration/README.md) |

---

## 📖 Relaterede ressourcer

- [Kommandooversigt](../../resources/cheat-sheet.md)
- [Ofte stillede spørgsmål](../../resources/faq.md)
- [Ordliste](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->