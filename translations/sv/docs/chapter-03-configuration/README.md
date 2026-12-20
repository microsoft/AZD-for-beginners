# Kapitel 3: Konfiguration och autentisering

**📚 Kurs**: [AZD For Beginners](../../README.md) | **⏱️ Varaktighet**: 90–150 minuter inklusive integrationsövning | **⭐ Komplexitet**: Medel

---

## Översikt

Det här kapitlet behandlar miljökonfiguration, autentiseringsmönster och säkerhetsrutiner för distributioner med Azure Developer CLI.

> **Granskningsomfattning:** Kapitelkommandona granskades mot `azd 1.37.2` i november.
> Den separata [decembervalideringen av exempel](../../examples/VALIDATION.md) använder
> `azd 1.40.2` och omfattar utvalda livekontroller i Azure, inte varje lektionsfragment.

## Lärandemål

När du har slutfört det här kapitlet kan du:
- Bemästra konfigurationshierarkin i AZD
- Hantera flera miljöer (dev, staging, prod)
- Implementera säker autentisering med hanterade identiteter
- Konfigurera miljöspecifika inställningar

---

## 📚 Lektioner

| # | Lektion | Beskrivning | Tid |
|---|--------|-------------|------|
| 1 | [Konfigurationsguide](configuration.md) | Konfigurera och hantera miljöer | 30 min |
| 2 | [Autentisering och säkerhet](authsecurity.md) | Mönster för hanterad identitet och RBAC | 30 min |

---

## 🚀 Snabbstart

Kör från roten av en **redan initierad azd-applikation**, inte kursens kodförråd. Använd oanvända miljönamn om dessa redan finns.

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

`SKU_NAME` är illustrativt: det påverkar infrastrukturen endast om din mall uttryckligen använder det. Vanliga `azd env set` värden sparas lokalt i klartext; de är inte säker lagring av hemligheter.

---

## 🔧 Konfigurationshierarki

Håll isär tre olika konfigurationsytor: globala inställningar (`azd config`), projektstruktur (`azure.yaml`), och värden per miljö (`azd env`). Flaggor åsidosätter endast de inställningar som de faktiskt stöder; det finns ingen universell överlagring av godtyckliga miljövariabler till `azure.yaml` eller Bicep.

---

## 🔐 Säkerhetsrutiner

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

## 🔗 Navigering

| Riktning | Kapitel |
|-----------|---------|
| **Föregående** | [Kapitel 2: AI-utveckling](../chapter-02-ai-development/README.md) |
| **Nästa** | [Kapitel 4: Infrastruktur](../chapter-04-infrastructure/README.md) |

---

## 📖 Relaterade resurser

- [Kontroller före distribution](../chapter-06-pre-deployment/README.md)
- [Felsökning](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->