# Kapitola 1: Základy a rýchly začiatok

**📚 Kurz**: [AZD pre začiatočníkov](../../README.md) | **⏱Trvanie**: 75 – 120 minút vrátane prvého nasadenia; ďalšie cvičenia trvajú dlhšie | **⭐ Náročnosť**: Začiatočník

---

## Prehľad

Táto kapitola predstavuje Azure Developer CLI (azd) – základy. Naučíte sa základné koncepty, nainštalujete nástroje a nasadíte svoju prvú aplikáciu do Azure.

> **Rozsah kontroly:** Príkazy v kapitole boli skontrolované podľa `azd 1.37.2` v novembri.
> Samostatná [validácia decembrovej ukážky](../../examples/VALIDATION.md) využíva
> `azd 1.40.2` a zahŕňa vybrané živé kontroly Azure, nie každý fragment lekcie.

## Ciele vzdelávania

Po dokončení tejto kapitoly budete:
- Pochopiť, čo je Azure Developer CLI a čím sa líši od Azure CLI
- Nainštalovať a nakonfigurovať AZD na svojej platforme
- Nasadiť svoju prvú aplikáciu do Azure pomocou `azd up`
- Vyčistiť prostriedky pomocou `azd down`

---

## 📚 Lekcie

| # | Lekcia | Popis | Čas |
|---|--------|-------------|------|
| 1 | [Základy AZD](azd-basics.md) | Základné koncepty, terminológia a štruktúra projektu | 15 min |
| 2 | [Inštalácia a nastavenie](installation.md) | Návody na inštaláciu pre jednotlivé platformy | 10 min |
| 3 | [Váš prvý projekt](first-project.md) | Prakticky: Nasadenie webovej aplikácie do Azure | 20 min |
| 4 | [Použite vlastnú aplikáciu](bring-your-own-app.md) | Pridajte azd do existujúceho projektu, ktorý už máte | 15 min |
| 5 | [Vývojové kontajnery a Codespaces](dev-containers.md) | Reprodukovateľné prostredia azd s vývojovými kontajnermi | 15 min |

---

## ✅ Začnite tu: Overte nastavenie

Skôr než začnete, overte, či je váš lokálny počítač pripravený na šablónu kapitoly 1:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Ak skript oznámi chýbajúce nástroje, najprv ich nainštalujte a potom pokračujte kapitolou.

---

## 🚀 Rýchly začiatok

Spustite tieto príkazy Bash z koreňového priečinka repozitára, keď je Docker spustený. Použite
udržiavanú lokálnu ukážku Flask; staršie šablóny todo sú archivované.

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

Očakávaná odpoveď kontroly stavu: HTTP 200 s `"status": "healthy"`. Postupujte podľa
[príručky k ukážke](../../../../examples/container-app/simple-flask-api) a vykonajte kontroly CRUD.
Potvrďte odstránenie prostriedkov v Azure; ako predvolenú možnosť nepoužívajte force ani purge.

---

## ✅ Kritériá úspechu

Po dokončení tejto kapitoly by ste mali vedieť:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 Navigácia

| Smer | Kapitola |
|-----------|---------|
| **Ďalej** | [Kapitola 2: Vývoj s AI na prvom mieste](../chapter-02-ai-development/README.md) |
| **Preskočiť na** | [Kapitola 3: Konfigurácia](../chapter-03-configuration/README.md) |

---

## 📖 Súvisiace zdroje

- [Prehľad príkazov](../../resources/cheat-sheet.md)
- [Časté otázky](../../resources/faq.md)
- [Slovník pojmov](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->