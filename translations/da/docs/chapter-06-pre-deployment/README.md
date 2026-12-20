# Kapitel 6: Planlægning og validering før implementering

**📚 Kursus**: [AZD for begyndere](../../README.md) | **⏱Varighed**: 2-4 timers læsning; ekstra tid til tilpassede øvelser | **⭐ Kompleksitet**: Mellemøvet–avanceret

---

## Oversigt

Dette kapitel gennemgår vigtige planlægnings- og valideringstrin, du skal udføre, før du implementerer din applikation. Lær at undgå dyre fejl med korrekt kapacitetsplanlægning, valg af SKU'er og kontrol før implementering.

> **Gennemgangens omfang:** Kapitlets vejledning i kommandoer blev gennemgået i forhold til `azd 1.37.2`
> i november. Den separate [validering af eksemplet fra december](../../examples/VALIDATION.md)
> bruger `azd 1.40.2` og viser, at forhåndsvisninger og kvoter ikke er kapacitets
> reservationer. Længere lektioner er ikke komplette implementeringsprojekter.

## Læringsmål

Når du har gennemført dette kapitel, kan du:
- Udføre kontroller før implementering
- Planlægge kapacitet og estimere ressourcebehov
- Vælge passende SKU'er for at optimere omkostningerne
- Konfigurere Application Insights til overvågning
- Forstå mønstre for koordinering mellem flere agenter og deres krav til implementering

---

## 📚 Lektioner

| # | Lektion | Beskrivelse | Tid |
|---|--------|-------------|------|
| 1 | [Kontroller før implementering](preflight-checks.md) | Validere konfigurationen før implementering | 15 min. |
| 2 | [Kapacitetsplanlægning](capacity-planning.md) | Estimere ressourcebehov | 20 min. |
| 3 | [Valg af SKU](sku-selection.md) | Vælge passende prisniveauer | 15 min. |
| 4 | [Application Insights](application-insights.md) | Konfigurere overvågning | 20 min. |
| 5 | [Koordineringsmønstre](coordination-patterns.md) | Avanceret design af orkestrering mellem flere agenter | 60-75 min. |

---

## 🚀 Hurtig start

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

## ☑️ Tjekliste før implementering

### Før `azd provision`

- [ ] Kvoten er bekræftet for området
- [ ] SKU'er er valgt korrekt
- [ ] Omkostningsestimatet er gennemgået
- [ ] Navngivningskonventionen er ensartet
- [ ] Sikkerhed/RBAC er konfigureret

### Før `azd deploy`

- [ ] Miljøvariabler er angivet
- [ ] Hemmeligheder er gemt i Key Vault
- [ ] Forbindelsesstrenge er bekræftet
- [ ] Tilstandskontroller er konfigureret

---

## 💰 Vejledning til valg af SKU

| Arbejdsbelastning | Udvikling | Produktion |
|----------|-------------|------------|
| Container Apps | Forbrugsbaseret | Forbrugsbaseret eller dedikeret arbejdsbelastningsprofil, baseret på målt belastning |
| App Service | B1/B2 | P1v3+ |
| Azure OpenAI-modeller | Understøttet implementeringstype med betaling efter forbrug | Betaling efter forbrug eller provisioneret gennemstrømning; model/afhænger af området |
| AI Search | Gratis/Basic inden for grænserne | Basic- eller Standard-niveau tilpasset indeks, replikaer og forespørgselsbelastning |

---

## 🔗 Navigation

| Retning | Kapitel |
|-----------|---------|
| **Forrige** | [Kapitel 5: Multi-agent](../chapter-05-multi-agent/README.md) |
| **Næste** | [Kapitel 7: Fejlfinding](../chapter-07-troubleshooting/README.md) |

---

## 📖 Relaterede ressourcer

- [Konfigurationsvejledning](../chapter-03-configuration/configuration.md)
- [Implementeringsvejledning](../chapter-04-infrastructure/deployment-guide.md)
- [Almindelige problemer](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->