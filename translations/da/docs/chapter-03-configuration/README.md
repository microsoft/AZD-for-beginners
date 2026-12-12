# Kapitel 3: Konfiguration og godkendelse

**📚 Kursus**: [AZD for begyndere](../../README.md) | **⏱️ Varighed**: 90-150 minutter inklusive integrationsøvelse | **⭐ Kompleksitet**: Mellemniveau

---

## Oversigt

Dette kapitel gennemgår konfiguration af miljøer, mønstre for godkendelse og bedste praksis for sikkerhed i forbindelse med implementeringer med Azure Developer CLI.

> **Gennemgangens omfang:** Kapitlets kommandoer blev gennemgået i forhold til `azd 1.37.2` i november.
> Den separate [validering af decembereksemplet](../../examples/VALIDATION.md) bruger
> `azd 1.40.2` og omfatter udvalgte livekontroller i Azure, ikke alle lektionsfragmenter.

## Læringsmål

Når du har gennemført dette kapitel, kan du:
- Få styr på AZD-konfigurationshierarkiet
- Administrere flere miljøer (udvikling, staging, produktion)
- Implementere sikker godkendelse med administrerede identiteter
- Konfigurere miljøspecifikke indstillinger

---

## 📚 Lektioner

| # | Lektion | Beskrivelse | Tid |
|---|--------|-------------|------|
| 1 | [Konfigurationsvejledning](configuration.md) | Opsætning og administration af miljøer | 30 min. |
| 2 | [Godkendelse og sikkerhed](authsecurity.md) | Mønstre for administrerede identiteter og RBAC | 30 min. |

---

## 🚀 Hurtig start

Kør fra roden af en **allerede initialiseret azd-applikation**, ikke kursuslageret. Brug ubrugte miljønavne, hvis disse allerede findes.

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

`SKU_NAME` er kun illustrativt: det påvirker kun infrastrukturen, hvis din skabelon udtrykkeligt bruger det. Almindelige `azd env set` værdier gemmes lokalt i klartekst; de er ikke sikker opbevaring af hemmeligheder.

---

## 🔧 Konfigurationshierarki

Hold tre forskellige konfigurationsområder adskilt: globale præferencer (`azd config`), projektstruktur (`azure.yaml`), og værdier pr. miljø (`azd env`). Flag tilsidesætter kun de indstillinger, de rent faktisk understøtter; der findes ingen universel overlejring af vilkårlige miljøvariabler på `azure.yaml` eller Bicep.

---

## 🔐 Bedste praksis for sikkerhed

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

## 🔗 Navigation

| Retning | Kapitel |
|-----------|---------|
| **Forrige** | [Kapitel 2: AI-udvikling](../chapter-02-ai-development/README.md) |
| **Næste** | [Kapitel 4: Infrastruktur](../chapter-04-infrastructure/README.md) |

---

## 📖 Relaterede ressourcer

- [Kontroller før implementering](../chapter-06-pre-deployment/README.md)
- [Fejlfinding](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->