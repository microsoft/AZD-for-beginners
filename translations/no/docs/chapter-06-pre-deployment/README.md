# Kapittel 6: Planlegging og validering før distribusjon

**📚 Kurs**: [AZD for nybegynnere](../../README.md) | **⏱Varighet**: 2–4 timer lesing; ekstra tid til tilpassede laboratorieøvelser | **⭐ Kompleksitet**: Middels–avansert

---

## Oversikt

Dette kapittelet tar for seg viktige trinn for planlegging og validering før du distribuerer programmet ditt. Lær hvordan du unngår kostbare feil med god kapasitetsplanlegging, valg av SKU og forhåndskontroller.

> **Omfang:** Veiledningen for kommandoene i kapittelet ble gjennomgått mot `azd 1.37.2`
> i november. Den separate [valideringen av desembereksempelet](../../examples/VALIDATION.md)
> bruker `azd 1.40.2` og viser at forhåndsvisninger og kvoter ikke er kapasitets
> reservasjoner. Lengre leksjonsfragmenter er ikke komplette distribusjonsprosjekter.

## Læringsmål

Når du har fullført dette kapittelet, kan du:
- Kjøre forhåndskontroller før distribusjon
- Planlegge kapasitet og anslå ressursbehov
- Velge passende SKU-er for kostnadsoptimalisering
- Konfigurere Application Insights for overvåking
- Forstå mønstre for koordinering av flere agenter og kravene til distribusjon av dem

---

## 📚 Leksjoner

| # | Leksjon | Beskrivelse | Tid |
|---|--------|-------------|------|
| 1 | [Forhåndskontroller](preflight-checks.md) | Validere konfigurasjonen før distribusjon | 15 min |
| 2 | [Kapasitetsplanlegging](capacity-planning.md) | Anslå ressursbehov | 20 min |
| 3 | [Valg av SKU](sku-selection.md) | Velge passende prisnivåer | 15 min |
| 4 | [Application Insights](application-insights.md) | Konfigurere overvåking | 20 min |
| 5 | [Koordineringsmønstre](coordination-patterns.md) | Avansert utforming av orkestrering med flere agenter | 60–75 min |

---

## 🚀 Hurtigstart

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

## ☑️ Sjekkliste før distribusjon

### Før `azd provision`

- [ ] Kvoten er bekreftet for regionen
- [ ] SKU-er er valgt på passende måte
- [ ] Kostnadsoverslaget er gjennomgått
- [ ] Navnekonvensjonen er konsekvent
- [ ] Sikkerhet/RBAC er konfigurert

### Før `azd deploy`

- [ ] Miljøvariabler er angitt
- [ ] Hemmeligheter ligger i Key Vault
- [ ] Tilkoblingsstrenger er bekreftet
- [ ] Helsesjekker er konfigurert

---

## 💰 Veiledning for valg av SKU

| Arbeidsbelastning | Utvikling | Produksjon |
|----------|-------------|------------|
| Container Apps | Forbruk | Forbruk eller dedikert arbeidsbelastningsprofil, basert på målt belastning |
| App Service | B1/B2 | P1v3+ |
| Azure OpenAI-modeller | Støttet distribusjonstype med betaling etter forbruk | Betaling etter forbruk eller klargjort gjennomstrømming; modell/avhengig av regionen |
| AI Search | Gratis/Basic innenfor grensene | Basic- eller Standard-nivå dimensjonert etter indeks, replikaer og spørringsbelastning |

---

## 🔗 Navigasjon

| Retning | Kapittel |
|-----------|---------|
| **Forrige** | [Kapittel 5: Multi-Agent](../chapter-05-multi-agent/README.md) |
| **Neste** | [Kapittel 7: Feilsøking](../chapter-07-troubleshooting/README.md) |

---

## 📖 Relaterte ressurser

- [Konfigurasjonsveiledning](../chapter-03-configuration/configuration.md)
- [Distribusjonsveiledning](../chapter-04-infrastructure/deployment-guide.md)
- [Vanlige problemer](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->