# Poglavlje 6: Planiranje i provjera prije implementacije

**📚 Tečaj**: [AZD For Beginners](../../README.md) | **⏱️ Trajanje**: 2–4 sata čitanja; dodatno vrijeme za prilagođene laboratorijske vježbe | **⭐ Složenost**: Srednja – napredna

---

## Pregled

Ovo poglavlje obuhvaća ključne korake planiranja i provjere prije implementacije aplikacije. Naučite kako izbjeći skupe pogreške pravilnim planiranjem kapaciteta, odabirom SKU-ova i provjerama prije implementacije.

> **Opseg pregleda:** Upute za naredbe ovog poglavlja provjerene su u odnosu na `azd 1.37.2`
> u studenome. Zasebna [provjera prosinačkog primjera](../../examples/VALIDATION.md)
> koristi `azd 1.40.2` i pokazuje da pregledi i kvota nisu rezervacije kapaciteta
> Dulji fragmenti lekcija nisu cjeloviti projekti implementacije.

## Ciljevi učenja

Po završetku ovog poglavlja moći ćete:
- Izvršiti provjere prije implementacije
- Planirati kapacitet i procijeniti potrebne resurse
- Odabrati odgovarajuće SKU-ove radi optimizacije troškova
- Konfigurirati Application Insights za nadzor
- Razumjeti obrasce koordinacije više agenata i preduvjete za njihovu implementaciju

---

## 📚 Lekcije

| # | Lekcija | Opis | Trajanje |
|---|--------|-------------|------|
| 1 | [Provjere prije implementacije](preflight-checks.md) | Provjera konfiguracije prije implementacije | 15 min |
| 2 | [Planiranje kapaciteta](capacity-planning.md) | Procjena potrebnih resursa | 20 min |
| 3 | [Odabir SKU-ova](sku-selection.md) | Odabir odgovarajućih cjenovnih razina | 15 min |
| 4 | [Application Insights](application-insights.md) | Konfiguracija nadzora | 20 min |
| 5 | [Obrasci koordinacije](coordination-patterns.md) | Napredni dizajn orkestracije više agenata | 60–75 min |

---

## 🚀 Brzi početak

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

## ☑️ Kontrolni popis prije implementacije

### Prije `azd provision`

- [ ] Provjerena kvota za regiju
- [ ] Odabrani odgovarajući SKU-ovi
- [ ] Pregledana procjena troškova
- [ ] Dosljedna konvencija imenovanja
- [ ] Sigurnost/Konfiguriran RBAC

### Prije `azd deploy`

- [ ] Postavljene varijable okruženja
- [ ] Tajne pohranjene u Key Vaultu
- [ ] Provjereni nizovi za povezivanje
- [ ] Konfigurirane provjere stanja

---

## 💰 Vodič za odabir SKU-ova

| Radno opterećenje | Razvojno okruženje | Produkcijsko okruženje |
|----------|-------------|------------|
| Container Apps | Potrošnja | Potrošnja ili namjenski profil radnog opterećenja, ovisno o izmjerenom opterećenju |
| App Service | B1/B2 | P1v3+ |
| Modeli Azure OpenAI | Podržana vrsta implementacije s plaćanjem prema potrošnji | Plaćanje prema potrošnji ili rezervirani protok; model/ovisi o regiji |
| AI Search | Free/Basic unutar ograničenja | Razina Basic ili Standard, prilagođena indeksu, replikama i opterećenju upita |

---

## 🔗 Navigacija

| Smjer | Poglavlje |
|-----------|---------|
| **Prethodno** | [Poglavlje 5: Više agenata](../chapter-05-multi-agent/README.md) |
| **Sljedeće** | [Poglavlje 7: Otklanjanje poteškoća](../chapter-07-troubleshooting/README.md) |

---

## 📖 Povezani resursi

- [Vodič za konfiguraciju](../chapter-03-configuration/configuration.md)
- [Vodič za implementaciju](../chapter-04-infrastructure/deployment-guide.md)
- [Uobičajeni problemi](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->