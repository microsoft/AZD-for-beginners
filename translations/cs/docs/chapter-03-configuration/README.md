# Kapitola 3: Konfigurace a ověřování

**📚 Kurz**: [AZD pro začátečníky](../../README.md) | **⏱️ Doba trvání**: 90–150 minut včetně praktického cvičení integrace | **⭐ Složitost**: Středně pokročilá

---

## Přehled

Tato kapitola se věnuje konfiguraci prostředí, způsobům ověřování a osvědčeným bezpečnostním postupům při nasazování pomocí Azure Developer CLI.

> **Rozsah kontroly:** Příkazy v kapitole byly ověřeny vůči `azd 1.37.2` v listopadu.
> Samostatná [prosincová validace ukázek](../../examples/VALIDATION.md) používá
> `azd 1.40.2` a zahrnuje vybrané kontroly Azure za provozu, nikoli každý fragment lekcí.

## Cíle výuky

Po dokončení této kapitoly budete umět:
- Zvládnout hierarchii konfigurace AZD
- Spravovat více prostředí (vývoj, příprava, produkce)
- Zavést bezpečné ověřování pomocí spravovaných identit
- Konfigurovat nastavení specifická pro prostředí

---

## 📚 Lekce

| # | Lekce | Popis | Čas |
|---|--------|-------------|------|
| 1 | [Průvodce konfigurací](configuration.md) | Nastavení a správa prostředí | 30 min |
| 2 | [Ověřování a zabezpečení](authsecurity.md) | Vzory pro spravované identity a RBAC | 30 min |

---

## 🚀 Rychlý začátek

Spusťte z kořenového adresáře **již inicializované aplikace azd**, nikoli z úložiště kurzu. Pokud tato jména prostředí již existují, použijte nepoužívaná.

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

`SKU_NAME` je pouze ilustrativní: ovlivní infrastrukturu jen tehdy, pokud ji vaše šablona výslovně využívá. Běžné `azd env set` hodnoty se ukládají lokálně v prostém textu; nejde o bezpečné úložiště tajných údajů.

---

## 🔧 Hierarchie konfigurace

Rozlišujte tři různé oblasti konfigurace: globální předvolby (`azd config`), strukturu projektu (`azure.yaml`)a hodnoty pro jednotlivá prostředí (`azd env`). Příznaky přepisují pouze nastavení, která skutečně podporují; neexistuje žádné univerzální překrytí libovolných proměnných prostředí do `azure.yaml` ani Bicep.

---

## 🔐 Osvědčené bezpečnostní postupy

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

## 🔗 Navigace

| Směr | Kapitola |
|-----------|---------|
| **Předchozí** | [Kapitola 2: Vývoj s umělou inteligencí](../chapter-02-ai-development/README.md) |
| **Další** | [Kapitola 4: Infrastruktura](../chapter-04-infrastructure/README.md) |

---

## 📖 Související zdroje

- [Kontroly před nasazením](../chapter-06-pre-deployment/README.md)
- [Řešení problémů](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->