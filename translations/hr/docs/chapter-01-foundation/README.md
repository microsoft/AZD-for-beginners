# Poglavlje 1: Temelji i brzi početak

**📚 Tečaj**: [AZD za početnike](../../README.md) | **⏱️ Trajanje**: 75–120 minuta, uključujući prvo uvođenje; dodatne vježbe traju dulje | **⭐ Složenost**: Početna razina

---

## Pregled

Ovo poglavlje predstavlja osnove alata Azure Developer CLI (azd) . Naučit ćete osnovne koncepte, instalirati alate i uvesti svoju prvu aplikaciju u Azure.

> **Opseg pregleda:** Naredbe u ovom poglavlju provjerene su prema `azd 1.37.2` u studenome.
> Zasebna [validacija primjera u prosincu](../../examples/VALIDATION.md) koristi
> `azd 1.40.2` i obuhvaća odabrane provjere uživo u Azureu, a ne sve dijelove lekcija.

## Ciljevi učenja

Po završetku ovog poglavlja moći ćete:
- Razumjeti što je Azure Developer CLI i po čemu se razlikuje od Azure CLI-ja
- Instalirati i konfigurirati AZD na svojoj platformi
- Uvesti svoju prvu aplikaciju u Azure pomoću `azd up`
- Očistiti resurse pomoću `azd down`

---

## 📚 Lekcije

| # | Lekcija | Opis | Trajanje |
|---|--------|-------------|------|
| 1 | [Osnove alata AZD](azd-basics.md) | Osnovni koncepti, terminologija i struktura projekta | 15 min |
| 2 | [Instalacija i postavljanje](installation.md) | Upute za instalaciju specifične za platformu | 10 min |
| 3 | [Vaš prvi projekt](first-project.md) | Praktični rad: uvođenje web-aplikacije u Azure | 20 min |
| 4 | [Dodajte vlastitu aplikaciju](bring-your-own-app.md) | Dodajte azd postojećem projektu | 15 min |
| 5 | [Razvojni spremnici i Codespaces](dev-containers.md) | Ponovljiva okruženja azd-a s razvojnim spremnicima | 15 min |

---

## ✅ Započnite ovdje: provjerite postavljanje

Prije početka provjerite je li vaše lokalno računalo spremno za predložak iz 1. poglavlja:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Ako skripta prijavi alate koji nedostaju, najprije ih instalirajte, a zatim nastavite s poglavljem.

---

## 🚀 Brzi početak

Pokrenite ove naredbe Bash iz korijenske mape repozitorija dok je Docker pokrenut. Upotrijebite
održavani lokalni primjer Flask; stariji predlošci todo arhivirani su.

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

Očekivani odgovor provjere ispravnosti: HTTP 200 s vrijednošću `"status": "healthy"`. Slijedite
[vodič za primjer](../../../../examples/container-app/simple-flask-api) za provjere CRUD-a.
Potvrdite uklanjanje resursa u Azureu; nemojte prema zadanim postavkama upotrebljavati prisilno brisanje ni trajno brisanje.

---

## ✅ Kriteriji uspjeha

Po završetku ovog poglavlja trebali biste moći:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 Navigacija

| Smjer | Poglavlje |
|-----------|---------|
| **Sljedeće** | [Poglavlje 2: Razvoj uz AI na prvom mjestu](../chapter-02-ai-development/README.md) |
| **Preskoči na** | [Poglavlje 3: Konfiguracija](../chapter-03-configuration/README.md) |

---

## 📖 Povezani resursi

- [Kratki pregled naredbi](../../resources/cheat-sheet.md)
- [Često postavljana pitanja](../../resources/faq.md)
- [Pojmovnik](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->