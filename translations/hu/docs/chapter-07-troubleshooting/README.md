# 7. fejezet: Hibaelhárítás és hibakeresés

**📚 Kurzus**: [AZD kezdőknek](../../README.md) | **⏱Időtartam**: 1–1,5 óra | **⭐ Nehézség**: Középhaladó

---

## Áttekintés

Ez a fejezet segítséget nyújt az Azure Developer CLI használata során felmerülő gyakori problémák diagnosztizálásához és megoldásához. A telepítési hibáktól az AI-specifikus problémákig.

> **Az ellenőrzés hatóköre:** A fejezet parancsaira vonatkozó útmutatást a(z) `azd 1.37.2`
> alapján novemberben felülvizsgáltuk. A különálló [decemberi mintavizsgálat](../../examples/VALIDATION.md)
> a(z) `azd 1.40.2` használatával rögzíti a tényleges szolgáltatáshibákat és korlátokat.
> Cserélje le a példában szereplő erőforrásneveket és azonosítókat; soha ne tegyen közzé nyers, privát diagnosztikai adatokat.

## Tanulási célok

A fejezet elvégzése után képes leszel a következőkre:
- A gyakori AZD-telepítési hibák diagnosztizálása
- Hitelesítési és jogosultsági problémák hibakeresése
- Az AI-szolgáltatások kapcsolódási problémáinak megoldása
- Az Azure Portal és a CLI használata hibaelhárításhoz

---

## 📚 Leckék

| # | Lecke | Leírás | Idő |
|---|--------|-------------|------|
| 1 | [Gyakori problémák](common-issues.md) | Gyakran előforduló problémák | 30 perc |
| 2 | [Hibakeresési útmutató](debugging.md) | Lépésről lépésre követhető hibakeresési stratégiák | 45 perc |
| 3 | [AI-hibaelhárítás](ai-troubleshooting.md) | AI-specifikus problémák | 30 perc |

---

## 🚨 Gyors megoldások

### Hitelesítési problémák
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### Létrehozási hibák
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### Erőforrás-ütközések
Először vizsgálja meg a meglévő erőforrást és a telepítési hibákat. Elnevezési ütközés megoldásához ne töröljön megosztott vagy éles környezetet. Egy **új, eldobható környezethez**, használjon egyedi nevet:

```bash
azd env new different-name
azd up
```

### Kvóta túllépve
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

A(z) `AZURE_LOCATION` módosítása nem helyezi át a meglévő erőforrásokat, és újratelepítéskor helyütközéseket okozhat.

---

## 📋 Hibakódok referenciája

| Hiba | Ok | Megoldás |
|-------|-------|----------|
| `AuthenticationError` | Nincs bejelentkezve | `azd auth login` |
| `ResourceNotFound` | Hiányzó erőforrás | Ellenőrizze az erőforrásneveket |
| `QuotaExceeded` | Előfizetési korlátok | Kérjen kvótaemelést |
| `InvalidTemplate` | Bicep-szintaktikai hiba | `az bicep build` |
| `Conflict` | Az erőforrás már létezik | Használjon új nevet, vagy törölje |
| `Forbidden` | Nem elegendő jogosultság | Ellenőrizze az RBAC-szerepköröket |

---

## 🔄 Visszaállítás és helyreállítás

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

A teljes visszaállítás törli az adatokat, és módosíthatja a végpontokat. Előtte készítsen biztonsági másolatot, és tekintse át az interaktív törlési felszólításokat. `--force --purge` csak eldobható környezetek esetén megfelelő, ha visszafordíthatatlan törlés a cél.

---

## 🔗 Navigáció

| Irány | Fejezet |
|-----------|---------|
| **Előző** | [6. fejezet: Telepítés előtti ellenőrzések](../chapter-06-pre-deployment/README.md) |
| **Következő** | [8. fejezet: Éles környezet](../chapter-08-production/README.md) |

---

## 📖 Kapcsolódó források

- [Telepítés előtti ellenőrzések](../chapter-06-pre-deployment/preflight-checks.md)
- [Konfigurációs útmutató](../chapter-03-configuration/configuration.md)
- [AZD GitHub-problémák](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->