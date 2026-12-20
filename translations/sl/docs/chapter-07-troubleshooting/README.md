# 7. poglavje: Odpravljanje težav in razhroščevanje

**📚 Tečaj**: [AZD za začetnike](../../README.md) | **⏱Trajanje**: 1–1,5 ure | **⭐ Zahtevnost**: Srednja

---

## Pregled

To poglavje vam pomaga diagnosticirati in odpraviti pogoste težave pri delu z Azure Developer CLI. Obravnava vse od napak pri uvajanju do težav, povezanih z umetno inteligenco.

> **Obseg pregleda:** Navodila za ukaze v tem poglavju so bila preverjena glede na `azd 1.37.2`
> novembra. Ločeno [preverjanje decembrskega vzorca](../../examples/VALIDATION.md)
> uporablja `azd 1.40.2` in beleži dejanske napake storitev ter njihove omejitve.
> Zamenjajte primere imen virov in ID-jev; nikoli ne objavite neobdelanih zasebnih diagnostičnih podatkov.

## Učni cilji

Po koncu tega poglavja boste znali:
- diagnosticirati pogoste napake pri uvajanju z AZD
- odpravljati težave z avtentikacijo in dovoljenji
- odpraviti težave s povezljivostjo storitev umetne inteligence
- uporabljati Azure Portal in CLI za odpravljanje težav

---

## 📚 Lekcije

| # | Lekcija | Opis | Čas |
|---|--------|-------------|------|
| 1 | [Pogoste težave](common-issues.md) | Pogosto naletene težave | 30 min |
| 2 | [Vodnik za razhroščevanje](debugging.md) | Strategije za razhroščevanje po korakih | 45 min |
| 3 | [Odpravljanje težav z umetno inteligenco](ai-troubleshooting.md) | Težave, značilne za umetno inteligenco | 30 min |

---

## 🚨 Hitri popravki

### Težave z avtentikacijo
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### Napake pri zagotavljanju virov
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### Spori med viri
Najprej preglejte obstoječi vir in napake pri uvajanju. Zaradi spora glede poimenovanja ne brišite okolja v skupni rabi ali produkcijskega okolja. Za **novo okolje, namenjeno odstranitvi**, uporabite enolično ime:

```bash
azd env new different-name
azd up
```

### Presežena kvota
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

Spreminjanje `AZURE_LOCATION` ne premakne obstoječih virov in lahko pri ponovnem uvajanju povzroči spore glede lokacije.

---

## 📋 Referenca kod napak

| Napaka | Vzrok | Rešitev |
|-------|-------|----------|
| `AuthenticationError` | Niste prijavljeni | `azd auth login` |
| `ResourceNotFound` | Manjkajoči vir | Preverite imena virov |
| `QuotaExceeded` | Omejitve naročnine | Zahtevajte povečanje kvote |
| `InvalidTemplate` | Napaka v sintaksi Bicep | `az bicep build` |
| `Conflict` | Vir že obstaja | Uporabite novo ime ali izbrišite vir |
| `Forbidden` | Nezadostna dovoljenja | Preverite vloge RBAC |

---

## 🔄 Ponastavitev in obnovitev

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

Popolna ponastavitev izbriše podatke in lahko spremeni končne točke. Najprej ustvarite varnostno kopijo in preglejte pozive za interaktivno brisanje. `--force --purge` je primeren samo za okolja, namenjena odstranitvi, kadar nameravate izvesti nepovratno brisanje.

---

## 🔗 Krmarjenje

| Smer | Poglavje |
|-----------|---------|
| **Prejšnje** | [6. poglavje: Pred uvajanjem](../chapter-06-pre-deployment/README.md) |
| **Naslednje** | [8. poglavje: Produkcija](../chapter-08-production/README.md) |

---

## 📖 Povezani viri

- [Preverjanja pred uvajanjem](../chapter-06-pre-deployment/preflight-checks.md)
- [Vodnik za konfiguracijo](../chapter-03-configuration/configuration.md)
- [Težave v AZD na GitHubu](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->