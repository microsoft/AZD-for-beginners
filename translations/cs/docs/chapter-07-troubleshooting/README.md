# Kapitola 7: Řešení problémů a ladění

**📚 Kurz**: [AZD pro začátečníky](../../README.md) | **⏱️ Délka**: 1–1,5 hodiny | **⭐ Náročnost**: Střední

---

## Přehled

Tato kapitola vám pomůže diagnostikovat a řešit běžné problémy při práci s Azure Developer CLI. Od selhání nasazení až po problémy specifické pro AI.

> **Rozsah kontroly:** Pokyny k příkazům v této kapitole byly ověřeny podle `azd 1.37.2`
> v listopadu. Samostatná [validace ukázek z prosince](../../examples/VALIDATION.md)
> používá `azd 1.40.2` a zaznamenává skutečná selhání služeb a jejich omezení.
> Nahraďte názvy a ID ukázkových prostředků; nikdy nezveřejňujte nezpracované soukromé diagnostické údaje.

## Cíle výuky

Po dokončení této kapitoly budete umět:
- Diagnostikovat běžná selhání nasazení AZD
- Ladit problémy s ověřováním a oprávněními
- Řešit problémy s připojením ke službám AI
- Při řešení problémů používat Azure Portal a CLI

---

## 📚 Lekce

| # | Lekce | Popis | Čas |
|---|--------|-------------|------|
| 1 | [Běžné problémy](common-issues.md) | Často se vyskytující problémy | 30 min |
| 2 | [Průvodce laděním](debugging.md) | Strategie ladění krok za krokem | 45 min |
| 3 | [Řešení problémů s AI](ai-troubleshooting.md) | Problémy specifické pro AI | 30 min |

---

## 🚨 Rychlá řešení

### Problémy s ověřováním
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### Selhání zřizování
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### Konflikty prostředků
Nejprve zkontrolujte existující prostředek a chyby nasazení. Konflikt názvů neřešte odstraněním sdíleného nebo produkčního prostředí. Pro **nové prostředí určené k odstranění**, použijte jedinečný název:

```bash
azd env new different-name
azd up
```

### Překročení kvóty
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

Změna `AZURE_LOCATION` nepřesune existující prostředky a při opětovném nasazení může způsobit konflikty umístění.

---

## 📋 Přehled chybových kódů

| Chyba | Příčina | Řešení |
|-------|-------|----------|
| `AuthenticationError` | Nejste přihlášeni | `azd auth login` |
| `ResourceNotFound` | Chybějící prostředek | Zkontrolujte názvy prostředků |
| `QuotaExceeded` | Limity předplatného | Požádejte o navýšení kvóty |
| `InvalidTemplate` | Chyba syntaxe Bicep | `az bicep build` |
| `Conflict` | Prostředek již existuje | Použijte nový název nebo prostředek odstraňte |
| `Forbidden` | Nedostatečná oprávnění | Zkontrolujte role RBAC |

---

## 🔄 Resetování a obnovení

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

Úplný reset odstraní data a může změnit koncové body. Nejdříve vytvořte zálohu a projděte si interaktivní výzvy k odstranění. `--force --purge` je vhodný pouze pro prostředí určená k odstranění, pokud záměrně provádíte nevratné odstranění.

---

## 🔗 Navigace

| Směr | Kapitola |
|-----------|---------|
| **Předchozí** | [Kapitola 6: Před nasazením](../chapter-06-pre-deployment/README.md) |
| **Další** | [Kapitola 8: Produkční prostředí](../chapter-08-production/README.md) |

---

## 📖 Související zdroje

- [Kontroly před nasazením](../chapter-06-pre-deployment/preflight-checks.md)
- [Průvodce konfigurací](../chapter-03-configuration/configuration.md)
- [Problémy AZD na GitHubu](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->