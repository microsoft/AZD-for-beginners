# Kapitel 6: Planering och validering före driftsättning

**📚 Kurs**: [AZD för nybörjare](../../README.md) | **⏱️ Varaktighet**: 2–4 timmars läsning; extra tid för anpassade labbar | **⭐ Komplexitet**: Medel–avancerad

---

## Översikt

I det här kapitlet går vi igenom viktiga planerings- och valideringssteg innan du distribuerar programmet. Lär dig att undvika kostsamma misstag genom korrekt kapacitetsplanering, val av SKU och kontroller före driftsättning.

> **Granskningens omfattning:** Vägledningen för kapitelkommandon har granskats mot `azd 1.37.2`
> i november. Den separata [exempelvalideringen från december](../../examples/VALIDATION.md)
> använder `azd 1.40.2` och visar att förhandsgranskningar och kvoter inte är kapacitetsreservationer
> Längre lektionsfragment är inte fullständiga distributionsprojekt.

## Lärandemål

När du har slutfört det här kapitlet kommer du att kunna:
- Köra kontroller före driftsättning
- Planera kapacitet och uppskatta resursbehov
- Välja lämpliga SKU:er för kostnadsoptimering
- Konfigurera Application Insights för övervakning
- Förstå samordningsmönster för flera agenter och deras distributionskrav

---

## 📚 Lektioner

| # | Lektion | Beskrivning | Tid |
|---|--------|-------------|------|
| 1 | [Kontroller före driftsättning](preflight-checks.md) | Validera konfigurationen före driftsättning | 15 min |
| 2 | [Kapacitetsplanering](capacity-planning.md) | Uppskatta resursbehov | 20 min |
| 3 | [Val av SKU](sku-selection.md) | Välj lämpliga prisnivåer | 15 min |
| 4 | [Application Insights](application-insights.md) | Konfigurera övervakning | 20 min |
| 5 | [Samordningsmönster](coordination-patterns.md) | Avancerad design för orkestrering av flera agenter | 60–75 min |

---

## 🚀 Snabbstart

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

## ☑️ Checklista före driftsättning

### Före `azd provision`

- [ ] Kvoten har verifierats för regionen
- [ ] Lämpliga SKU:er har valts
- [ ] Kostnadsuppskattningen har granskats
- [ ] Namngivningskonventionen är konsekvent
- [ ] Säkerhet/RBAC har konfigurerats

### Före `azd deploy`

- [ ] Miljövariabler har angetts
- [ ] Hemligheter finns i Key Vault
- [ ] Anslutningssträngar har verifierats
- [ ] Hälsokontroller har konfigurerats

---

## 💰 Guide för val av SKU

| Arbetsbelastning | Utveckling | Produktion |
|----------|-------------|------------|
| Container Apps | Förbrukning | Förbrukning eller dedikerad arbetsbelastningsprofil, baserat på uppmätt belastning |
| App Service | B1/B2 | P1v3+ |
| Azure OpenAI-modeller | Distribueringstyp med betalning efter användning som stöds | Betalning efter användning eller provisionerad genomströmning; modell/regionsberoende |
| AI Search | Gratis/Basic inom gränserna | Basic- eller Standard-nivå dimensionerad efter index, repliker och frågebelastning |

---

## 🔗 Navigering

| Riktning | Kapitel |
|-----------|---------|
| **Föregående** | [Kapitel 5: Flera agenter](../chapter-05-multi-agent/README.md) |
| **Nästa** | [Kapitel 7: Felsökning](../chapter-07-troubleshooting/README.md) |

---

## 📖 Relaterade resurser

- [Konfigurationsguide](../chapter-03-configuration/configuration.md)
- [Distributionsguide](../chapter-04-infrastructure/deployment-guide.md)
- [Vanliga problem](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->