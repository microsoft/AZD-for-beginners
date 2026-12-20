# Poglavje 3: Konfiguracija in preverjanje pristnosti

**📚 Tečaj**: [AZD For Beginners](../../README.md) | **⏱⏱ Trajanje**: 90–150 minut, vključno z vajami integracije | **⭐ ⭐ Zahtevnost**: Srednja

---

## Pregled

To poglavje obravnava konfiguracijo okolij, vzorce preverjanja pristnosti in najboljše varnostne prakse za uvajanje z Azure Developer CLI.

> **Obseg pregleda:** Ukazi v poglavju so bili preverjeni glede na `azd 1.37.2` novembra.
> Ločeno [decembrsko preverjanje vzorcev](../../examples/VALIDATION.md) uporablja
> `azd 1.40.2` in vključuje izbrane preverbe v živo v Azure, ne pa vseh delov lekcij.

## Cilji učenja

Po zaključku tega poglavja boste znali:
- Obvladati hierarhijo konfiguracije AZD
- Upravljati več okolij (razvojno, pripravljalno, produkcijsko)
- Izvajati varno preverjanje pristnosti z upravljanimi identitetami
- Konfigurirati nastavitve za posamezna okolja

---

## 📚 Lekcije

| # | Lekcija | Opis | Čas |
|---|--------|-------------|------|
| 1 | [Vodnik za konfiguracijo](configuration.md) | Nastavitev in upravljanje okolja | 30 min |
| 2 | [Preverjanje pristnosti in varnost](authsecurity.md) | Vzorci upravljane identitete in RBAC | 30 min |

---

## 🚀 Hitri začetek

Zaženite iz korenske mape **že inicializirane aplikacije azd**, ne pa iz repozitorija tečaja. Če ta imena okolij že obstajajo, uporabite neuporabljena imena.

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

`SKU_NAME` je zgolj ponazoritev: vpliva na infrastrukturo samo, če jo vaša predloga izrecno uporablja. Običajne `azd env set` vrednosti se shranijo lokalno v navadnem besedilu; niso varno mesto za shranjevanje skrivnosti.

---

## 🔧 Hierarhija konfiguracije

Ločujte tri različne konfiguracijske površine: globalne nastavitve (`azd config`), strukturo projekta (`azure.yaml`)in vrednosti za posamezna okolja (`azd env`). Zastavice preglasijo samo nastavitve, ki jih dejansko podpirajo; ni univerzalnega prekrivanja poljubnih spremenljivk okolja z `azure.yaml` ali Bicep.

---

## 🔐 Najboljše varnostne prakse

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

## 🔗 Krmarjenje

| Smer | Poglavje |
|-----------|---------|
| **Prejšnje** | [Poglavje 2: Razvoj z UI](../chapter-02-ai-development/README.md) |
| **Naslednje** | [Poglavje 4: Infrastruktura](../chapter-04-infrastructure/README.md) |

---

## 📖 Povezani viri

- [Preverjanja pred uvajanjem](../chapter-06-pre-deployment/README.md)
- [Odpravljanje težav](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->