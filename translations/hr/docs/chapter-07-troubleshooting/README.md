# Poglavlje 7: Otklanjanje poteškoća i ispravljanje pogrešaka

**📚 Tečaj**: [AZD za početnike](../../README.md) | **⏱Trajanje**: 1–1,5 sati | **⭐ Složenost**: Srednja

---

## Pregled

Ovo poglavlje pomaže vam dijagnosticirati i riješiti uobičajene probleme pri radu s Azure Developer CLI-jem. Obuhvaća sve, od neuspjelih implementacija do problema specifičnih za AI.

> **Opseg pregleda:** Smjernice za naredbe u ovom poglavlju provjerene su prema `azd 1.37.2`
> u studenome. Zasebna [validacija primjera iz prosinca](../../examples/VALIDATION.md)
> koristi `azd 1.40.2` i bilježi stvarne pogreške i ograničenja servisa.
> Zamijenite ogledne nazive resursa i ID-jeve; nikad ne objavljujte izvorne privatne dijagnostičke podatke.

## Ciljevi učenja

Nakon završetka ovog poglavlja moći ćete:
- Dijagnosticirati uobičajene pogreške implementacije AZD-a
- Otklanjati poteškoće s autentifikacijom i dozvolama
- Rješavati probleme s povezivanjem AI servisa
- Koristiti Azure Portal i CLI za otklanjanje poteškoća

---

## 📚 Lekcije

| # | Lekcija | Opis | Trajanje |
|---|--------|-------------|------|
| 1 | [Uobičajeni problemi](common-issues.md) | Često susretani problemi | 30 min |
| 2 | [Vodič za ispravljanje pogrešaka](debugging.md) | Strategije za ispravljanje pogrešaka korak po korak | 45 min |
| 3 | [Otklanjanje poteškoća s AI-jem](ai-troubleshooting.md) | Problemi specifični za AI | 30 min |

---

## 🚨 Brza rješenja

### Problemi s autentifikacijom
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### Neuspjelo stvaranje resursa
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### Sukobi resursa
Najprije pregledajte postojeći resurs i pogreške implementacije. Nemojte brisati zajedničko ni produkcijsko okruženje da biste riješili sukob naziva. Za **novo privremeno okruženje**, upotrijebite jedinstven naziv:

```bash
azd env new different-name
azd up
```

### Prekoračena kvota
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

Promjena `AZURE_LOCATION` ne premješta postojeće resurse i može uzrokovati sukobe lokacija pri ponovnoj implementaciji.

---

## 📋 Referenca kodova pogrešaka

| Pogreška | Uzrok | Rješenje |
|-------|-------|----------|
| `AuthenticationError` | Niste prijavljeni | `azd auth login` |
| `ResourceNotFound` | Nedostaje resurs | Provjerite nazive resursa |
| `QuotaExceeded` | Ograničenja pretplate | Zatražite povećanje kvote |
| `InvalidTemplate` | Pogreška sintakse Bicepa | `az bicep build` |
| `Conflict` | Resurs već postoji | Upotrijebite novi naziv ili izbrišite resurs |
| `Forbidden` | Nedovoljne dozvole | Provjerite RBAC uloge |

---

## 🔄 Ponovno postavljanje i oporavak

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

Potpuno ponovno postavljanje briše podatke i može promijeniti krajnje točke. Najprije izradite sigurnosnu kopiju i pregledajte interaktivne upite za brisanje. `--force --purge` prikladno je samo za privremena okruženja kada namjeravate nepovratno izbrisati podatke.

---

## 🔗 Navigacija

| Smjer | Poglavlje |
|-----------|---------|
| **Prethodno** | [Poglavlje 6: Prije implementacije](../chapter-06-pre-deployment/README.md) |
| **Sljedeće** | [Poglavlje 8: Produkcija](../chapter-08-production/README.md) |

---

## 📖 Povezani resursi

- [Provjere prije implementacije](../chapter-06-pre-deployment/preflight-checks.md)
- [Vodič za konfiguraciju](../chapter-03-configuration/configuration.md)
- [Problemi na GitHubu za AZD](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->