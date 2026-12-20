# Kapitola 1: Základy a rychlý start

**📚 Kurz**: [AZD pro začátečníky](../../README.md) | **⏱️ Doba trvání**: 75–120 minut včetně prvního nasazení; další cvičení zaberou více času | **⭐ Obtížnost**: Začátečník

---

## Přehled

Tato kapitola představuje Azure Developer CLI (azd) a jeho základy. Seznámíte se se základními koncepty, nainstalujete nástroje a nasadíte svou první aplikaci do Azure.

> **Rozsah kontroly:** Příkazy v této kapitole byly ověřeny podle `azd 1.37.2` v listopadu.
> Samostatná [prosincová validace ukázek](../../examples/VALIDATION.md) používá
> `azd 1.40.2` a zahrnuje vybrané živé kontroly Azure, nikoli každý fragment lekce.

## Cíle výuky

Po dokončení této kapitoly budete umět:
- Porozumět tomu, co je Azure Developer CLI a jak se liší od Azure CLI
- Nainstalovat a nakonfigurovat AZD na své platformě
- Nasadit svou první aplikaci do Azure pomocí `azd up`
- Vyčistit prostředky pomocí `azd down`

---

## 📚 Lekce

| # | Lekce | Popis | Čas |
|---|--------|-------------|------|
| 1 | [Základy AZD](azd-basics.md) | Základní koncepty, terminologie a struktura projektu | 15 min |
| 2 | [Instalace a nastavení](installation.md) | Průvodci instalací pro jednotlivé platformy | 10 min |
| 3 | [Váš první projekt](first-project.md) | Praktické cvičení: Nasazení webové aplikace do Azure | 20 min |
| 4 | [Použití vlastní aplikace](bring-your-own-app.md) | Přidání azd do existujícího projektu | 15 min |
| 5 | [Vývojové kontejnery a Codespaces](dev-containers.md) | Reprodukovatelná prostředí azd s vývojovými kontejnery | 15 min |

---

## ✅ Začněte zde: Ověřte své nastavení

Než začnete, ověřte, že je váš místní počítač připravený na šablonu z 1. kapitoly:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Pokud skript oznámí, že některé nástroje chybí, nejprve je doinstalujte a potom pokračujte kapitolou.

---

## 🚀 Rychlý start

Spusťte tyto příkazy Bash z kořenového adresáře repozitáře, zatímco běží Docker. Použijte
udržovanou místní ukázkovou aplikaci Flask; starší šablony todo jsou archivované.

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

Očekávaná odpověď kontroly stavu: HTTP 200 s `"status": "healthy"`. Postupujte podle
[průvodce ukázkou](../../../../examples/container-app/simple-flask-api) a ověřte operace CRUD.
Ověřte odebrání prostředků v Azure; jako výchozí postup nepoužívejte force ani purge.

---

## ✅ Kritéria úspěchu

Po dokončení této kapitoly byste měli umět:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 Navigace

| Směr | Kapitola |
|-----------|---------|
| **Další** | [Kapitola 2: Vývoj s AI na prvním místě](../chapter-02-ai-development/README.md) |
| **Přeskočit na** | [Kapitola 3: Konfigurace](../chapter-03-configuration/README.md) |

---

## 📖 Související zdroje

- [Stručný přehled příkazů](../../resources/cheat-sheet.md)
- [Časté dotazy](../../resources/faq.md)
- [Slovníček](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->