# Kapitola 7: Riešenie problémov a ladenie

**📚 Kurz**: [AZD For Beginners](../../README.md) | **⏱Trvanie**: 1 – 1,5 hodiny | **⭐ Zložitosť**: Stredne pokročilá

---

## Prehľad

Táto kapitola vám pomôže diagnostikovať a riešiť bežné problémy pri práci s Azure Developer CLI. Zaoberá sa všetkým od zlyhaní nasadenia až po problémami špecifickými pre AI.

> **Rozsah kontroly:** Pokyny ku príkazom v kapitole boli skontrolované podľa `azd 1.37.2`
> v novembri. Samostatná [decembrová validácia ukážok](../../examples/VALIDATION.md)
> používa `azd 1.40.2` a zaznamenáva skutočné zlyhania služieb a ich obmedzenia.
> Nahraďte ukážkové názvy a ID prostriedkov; nikdy nezverejňujte nespracované súkromné diagnostické údaje.

## Ciele vzdelávania

Po absolvovaní tejto kapitoly budete vedieť:
- Diagnostikovať bežné zlyhania nasadenia AZD
- Ladiť problémy s overovaním a povoleniami
- Riešiť problémy s pripojením k službám AI
- Riešiť problémy pomocou Azure Portal a CLI

---

## 📚 Lekcie

| # | Lekcia | Opis | Čas |
|---|--------|-------------|------|
| 1 | [Bežné problémy](common-issues.md) | Často sa vyskytujúce problémy | 30 min |
| 2 | [Sprievodca ladením](debugging.md) | Stratégie ladenia krok za krokom | 45 min |
| 3 | [Riešenie problémov s AI](ai-troubleshooting.md) | Problémy špecifické pre AI | 30 min |

---

## 🚨 Rýchle opravy

### Problémy s overovaním
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### Zlyhania pri zriaďovaní
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### Konflikty prostriedkov
Najprv skontrolujte existujúci prostriedok a chyby nasadenia. Neodstraňujte zdieľané ani produkčné prostredie, aby ste vyriešili konflikt názvov. Pre **nové jednorazové prostredie**, použite jedinečný názov:

```bash
azd env new different-name
azd up
```

### Prekročená kvóta
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

Zmena `AZURE_LOCATION` nepresunie existujúce prostriedky a pri opätovnom nasadení môže spôsobiť konflikty umiestnenia.

---

## 📋 Referenčný zoznam kódov chýb

| Chyba | Príčina | Riešenie |
|-------|-------|----------|
| `AuthenticationError` | Nie ste prihlásení | `azd auth login` |
| `ResourceNotFound` | Chýbajúci prostriedok | Skontrolujte názvy prostriedkov |
| `QuotaExceeded` | Limity predplatného | Požiadajte o zvýšenie kvóty |
| `InvalidTemplate` | Chyba syntaxe Bicep | `az bicep build` |
| `Conflict` | Prostriedok už existuje | Použite nový názov alebo prostriedok odstráňte |
| `Forbidden` | Nedostatočné povolenia | Skontrolujte roly RBAC |

---

## Obnovenie a zotavenie

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

Úplné obnovenie vymaže údaje a môže zmeniť koncové body. Najprv vytvorte zálohu a skontrolujte interaktívne výzvy na potvrdenie odstránenia. `--force --purge` je vhodné iba pre jednorazové prostredia, keď sa počíta s nevratným odstránením.

---

## 🔗 Navigácia

| Smer | Kapitola |
|-----------|---------|
| **Predchádzajúca** | [Kapitola 6: Pred nasadením](../chapter-06-pre-deployment/README.md) |
| **Nasledujúca** | [Kapitola 8: Produkcia](../chapter-08-production/README.md) |

---

## 📖 Súvisiace zdroje

- [Kontroly pred nasadením](../chapter-06-pre-deployment/preflight-checks.md)
- [Sprievodca konfiguráciou](../chapter-03-configuration/configuration.md)
- [Problémy AZD na GitHube](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->