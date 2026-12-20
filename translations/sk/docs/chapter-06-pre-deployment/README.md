# Kapitola 6: Plánovanie a validácia pred nasadením

**📚 Kurz**: [AZD For Beginners](../../README.md) | **⏱Trvanie**: 2 – 4 hodiny čítania; ďalší čas na prispôsobené laboratórne cvičenia | **⭐ Náročnosť**: Stredne pokročilá až pokročilá

---

## Prehľad

Táto kapitola sa venuje základným krokom plánovania a validácie pred nasadením aplikácie. Zistite, ako predísť nákladným chybám správnym plánovaním kapacity, výberom SKU a predbežnými kontrolami.

> **Rozsah kontroly:** Pokyny ku príkazom v kapitole boli skontrolované podľa `azd 1.37.2`
> v novembri. Samostatná [validácia decembrovej ukážky](../../examples/VALIDATION.md)
> využíva `azd 1.40.2` a ukazuje, že náhľady a kvóta nie sú rezerváciami kapacity
> Rozsiahlejšie úryvky lekcií nie sú kompletnými projektmi nasadenia.

## Ciele vzdelávania

Po absolvovaní tejto kapitoly budete vedieť:
- Spúšťať predbežné kontroly pred nasadením
- Plánovať kapacitu a odhadovať požiadavky na zdroje
- Vyberať vhodné SKU na optimalizáciu nákladov
- Konfigurovať Application Insights na monitorovanie
- Rozumieť vzorom koordinácie viacerých agentov a požiadavkám na ich nasadenie

---

## 📚 Lekcie

| # | Lekcia | Popis | Čas |
|---|--------|-------------|------|
| 1 | [Predbežné kontroly](preflight-checks.md) | Overenie konfigurácie pred nasadením | 15 min |
| 2 | [Plánovanie kapacity](capacity-planning.md) | Odhad požiadaviek na zdroje | 20 min |
| 3 | [Výber SKU](sku-selection.md) | Výber vhodných cenových úrovní | 15 min |
| 4 | [Application Insights](application-insights.md) | Konfigurácia monitorovania | 20 min |
| 5 | [Vzory koordinácie](coordination-patterns.md) | Návrh pokročilej orchestrácie viacerých agentov | 60 – 75 min |

---

## 🚀 Rýchly začiatok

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

## ☑️ Kontrolný zoznam pred nasadením

### Pred `azd provision`

- [ ] Kvóta overená pre danú oblasť
- [ ] Vybrané vhodné SKU
- [ ] Skontrolovaný odhad nákladov
- [ ] Dodržaná jednotná konvencia pomenovania
- [ ] Zabezpečenie/Je nakonfigurované RBAC

### Pred `azd deploy`

- [ ] Nastavené premenné prostredia
- [ ] Tajné kľúče uložené v Key Vault
- [ ] Overené pripájacie reťazce
- [ ] Nakonfigurované kontroly stavu

---

## 💰 Sprievodca výberom SKU

| Typ záťaže | Vývoj | Produkcia |
|----------|-------------|------------|
| Container Apps | Spotrebný model | Spotrebný alebo vyhradený profil úloh podľa nameranej záťaže |
| App Service | B1/B2 | P1v3+ |
| Modely Azure OpenAI | Podporovaný typ nasadenia s platbou podľa spotreby | Platba podľa spotreby alebo rezervovaná priepustnosť; model/závisí od oblasti |
| AI Search | Free/Basic v rámci limitov | Úroveň Basic alebo Standard s kapacitou prispôsobenou indexu, replikám a záťaži dotazov |

---

## 🔗 Navigácia

| Smer | Kapitola |
|-----------|---------|
| **Predchádzajúca** | [Kapitola 5: Viacerí agenti](../chapter-05-multi-agent/README.md) |
| **Nasledujúca** | [Kapitola 7: Riešenie problémov](../chapter-07-troubleshooting/README.md) |

---

## 📖 Súvisiace zdroje

- [Sprievodca konfiguráciou](../chapter-03-configuration/configuration.md)
- [Sprievodca nasadením](../chapter-04-infrastructure/deployment-guide.md)
- [Bežné problémy](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->