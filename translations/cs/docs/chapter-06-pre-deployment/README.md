# Kapitola 6: Plánování a ověřování před nasazením

**📚 Kurz**: [AZD pro začátečníky](../../README.md) | **⏱️ Délka**: 2–4 hodiny čtení; další čas na upravená cvičení | **⭐ Složitost**: Středně pokročilá až pokročilá

---

## Přehled

Tato kapitola se věnuje nezbytným krokům plánování a ověřování před nasazením aplikace. Naučte se předcházet nákladným chybám správným plánováním kapacity, výběrem SKU a předběžnými kontrolami.

> **Rozsah kontroly:** Pokyny k příkazům v kapitole byly ověřeny podle `azd 1.37.2`
> v listopadu. Samostatná [prosincová ukázková validace](../../examples/VALIDATION.md)
> používá `azd 1.40.2` a ukazuje, že náhledy a kvóty nejsou rezervacemi kapacity
> Delší fragmenty lekcí nejsou úplnými projekty nasazení.

## Cíle výuky

Po dokončení této kapitoly budete umět:
- Provádět předběžné kontroly před nasazením
- Plánovat kapacitu a odhadovat požadavky na prostředky
- Vybírat vhodné SKU pro optimalizaci nákladů
- Konfigurovat Application Insights pro monitorování
- Rozumět vzorům koordinace více agentů a požadavkům na jejich nasazení

---

## 📚 Lekce

| # | Lekce | Popis | Čas |
|---|--------|-------------|------|
| 1 | [Předběžné kontroly](preflight-checks.md) | Ověření konfigurace před nasazením | 15 min |
| 2 | [Plánování kapacity](capacity-planning.md) | Odhad požadavků na prostředky | 20 min |
| 3 | [Výběr SKU](sku-selection.md) | Výběr vhodných cenových úrovní | 15 min |
| 4 | [Application Insights](application-insights.md) | Konfigurace monitorování | 20 min |
| 5 | [Vzory koordinace](coordination-patterns.md) | Pokročilý návrh orchestrace více agentů | 60–75 min |

---

## 🚀 Rychlý začátek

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

## ☑️ Kontrolní seznam před nasazením

### Před `azd provision`

- [ ] Ověřena kvóta pro oblast
- [ ] Vybrána vhodná SKU
- [ ] Zkontrolován odhad nákladů
- [ ] Dodržena jednotná konvence pojmenování
- [ ] Zabezpečení/Nakonfigurováno RBAC

### Před `azd deploy`

- [ ] Nastaveny proměnné prostředí
- [ ] Tajné kódy jsou v Key Vault
- [ ] Ověřeny připojovací řetězce
- [ ] Nakonfigurovány kontroly stavu

---

## 💰 Průvodce výběrem SKU

| Typ úlohy | Vývoj | Produkce |
|----------|-------------|------------|
| Container Apps | Spotřební | Spotřební nebo vyhrazený profil úloh podle naměřené zátěže |
| App Service | B1/B2 | P1v3+ |
| Modely Azure OpenAI | Podporovaný typ nasazení s platbou podle využití | Platba podle využití nebo zajištěná propustnost; model/závisí na oblasti |
| AI Search | Bezplatná/Basic v rámci limitů | Úroveň Basic nebo Standard dimenzovaná podle indexu, replik a zátěže dotazů |

---

## 🔗 Navigace

| Směr | Kapitola |
|-----------|---------|
| **Předchozí** | [Kapitola 5: Více agentů](../chapter-05-multi-agent/README.md) |
| **Další** | [Kapitola 7: Řešení potíží](../chapter-07-troubleshooting/README.md) |

---

## 📖 Související zdroje

- [Průvodce konfigurací](../chapter-03-configuration/configuration.md)
- [Průvodce nasazením](../chapter-04-infrastructure/deployment-guide.md)
- [Běžné problémy](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->