# Poglavlje 3: konfiguracija i autentifikacija

**📚 Tečaj**: [AZD For Beginners](../../README.md) | **⏱️ Trajanje**: 90–150 minuta, uključujući praktičnu integraciju | **⭐ Složenost**: Srednja razina

---

## Pregled

Ovo poglavlje obrađuje konfiguraciju okruženja, obrasce autentifikacije i najbolje sigurnosne prakse za implementacije uz Azure Developer CLI.

> **Opseg pregleda:** Naredbe poglavlja provjerene su u odnosu na `azd 1.37.2` u studenome.
> Zasebna provjera uzorka [iz prosinca](../../examples/VALIDATION.md) koristi
> `azd 1.40.2` i uključuje odabrane provjere u aktivnom okruženju Azurea, a ne svaki fragment lekcije.

## Ciljevi učenja

Po završetku ovog poglavlja moći ćete:
- Usvojiti hijerarhiju konfiguracije AZD-a
- Upravljati višestrukim okruženjima (razvojno, pripremno, produkcijsko)
- Implementirati sigurnu autentifikaciju pomoću upravljanih identiteta
- Konfigurirati postavke specifične za okruženje

---

## 📚 Lekcije

| # | Lekcija | Opis | Vrijeme |
|---|--------|-------------|------|
| 1 | [Vodič za konfiguraciju](configuration.md) | Postavljanje i upravljanje okruženjem | 30 min |
| 2 | [Autentifikacija i sigurnost](authsecurity.md) | Obrasci upravljanih identiteta i RBAC-a | 30 min |

---

## 🚀 Brzi početak

Pokrenite iz korijenske mape **već inicijalizirane aplikacije azd**, a ne iz repozitorija tečaja. Ako ta imena okruženja već postoje, upotrijebite neiskorištena.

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

`SKU_NAME` služi kao primjer: utječe na infrastrukturu samo ako ga vaš predložak izričito upotrebljava. Uobičajene `azd env set` vrijednosti pohranjuju se lokalno kao otvoreni tekst; to nije sigurna pohrana tajni.

---

## 🔧 Hijerarhija konfiguracije

Razlikujte tri različita područja konfiguracije: globalne postavke (`azd config`), strukturu projekta (`azure.yaml`), i vrijednosti za pojedino okruženje (`azd env`). Zastavice nadjačavaju samo postavke koje doista podržavaju; ne postoji univerzalni sloj koji proizvoljne varijable okruženja prenosi na `azure.yaml` ili Bicep.

---

## 🔐 Najbolje sigurnosne prakse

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

## 🔗 Navigacija

| Smjer | Poglavlje |
|-----------|---------|
| **Prethodno** | [Poglavlje 2: razvoj uz AI](../chapter-02-ai-development/README.md) |
| **Sljedeće** | [Poglavlje 4: infrastruktura](../chapter-04-infrastructure/README.md) |

---

## 📖 Povezani resursi

- [Provjere prije implementacije](../chapter-06-pre-deployment/README.md)
- [Rješavanje problema](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->