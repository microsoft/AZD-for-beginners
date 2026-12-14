# Kapitola 4: Infrastruktura jako kód a nasazení

**📚 Kurz**: [AZD pro začátečníky](../../README.md) | **⏱️ Délka**: 2–3 hodiny čtení; na cvičení s nasazením si vyhraďte více času | **⭐ Složitost**: Středně pokročilá

---

## Přehled

Tato kapitola se zabývá infrastrukturou jako kódem (IaC) – vzory s šablonami Bicep, zřizováním prostředků a strategiemi nasazení pomocí Azure Developer CLI.

> **Rozsah kontroly:** Příkazy v této kapitole byly zkontrolovány oproti `azd 1.37.2` v listopadu.
> Samostatná [prosincová validace ukázek](../../examples/VALIDATION.md) používá
> `azd 1.40.2` a zahrnuje vybrané živé kontroly Azure, nikoli každý fragment lekce.

## Cíle výuky

Po dokončení této kapitoly budete umět:
- Porozumět struktuře a syntaxi šablon Bicep
- Zřizovat prostředky Azure pomocí `azd provision`
- Nasazovat aplikace pomocí `azd deploy`
- Implementovat strategie nasazení blue-green a postupného nasazování

---

## 📚 Lekce

| # | Lekce | Popis | Čas |
|---|--------|-------------|------|
| 1 | [Zřizování prostředků](provisioning.md) | Správa prostředků Azure pomocí AZD | 45 min |
| 2 | [Průvodce nasazením](deployment-guide.md) | Strategie nasazování aplikací | 45 min |
| 3 | [Vytvoření vlastní šablony](custom-templates.md) | Vytváření a publikování opakovaně použitelných šablon azd | 30 min |

---

## 🚀 Rychlý začátek

V kořenovém adresáři úložiště použijte udržovanou ukázkovou aplikaci Flask se spuštěným Dockerem.
Nejprve zobrazte náhled a poté zřiďte prostředky a nasaďte aplikaci pouze ve vámi zvoleném výukovém prostředí.

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new infrastructure-practice

# Preview what will be created
azd provision --preview

# Provision infrastructure only
azd provision

# Deploy code only
azd deploy

# Verify the application, not just provisioning
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Případně, `azd up` kombinuje zřizování a nasazení; nespouštějte jej jako
další povinný krok. Po ověření zkontrolujte `azd down` a potvrďte
odstranění prostředků vybraného prostředí.

---

## 📁 Struktura projektu AZD

```
my-project/
├── azure.yaml            # ← Project definition
├── infra/                # ← Infrastructure as Code
│   ├── main.bicep        # Entry point
│   ├── main.parameters.json
│   └── modules/          # Reusable components
│       ├── web.bicep
│       └── database.bicep
└── src/                  # Application code
    └── api/
```

---

## 🔧 Základní příkazy

| Příkaz | Popis |
|---------|-------------|
| `azd init` | Inicializovat projekt |
| `azd provision` | Vytvořit prostředky Azure |
| `azd deploy` | Nasadit kód aplikace |
| `azd up` | zřizování + nasazení |
| `azd down` | Zkontrolovat a odstranit spravované prostředky vybraného prostředí |

---

## 🔗 Navigace

| Směr | Kapitola |
|-----------|---------|
| **Předchozí** | [Kapitola 3: Konfigurace](../chapter-03-configuration/README.md) |
| **Další** | [Kapitola 5: Řešení s více agenty](../chapter-05-multi-agent/README.md) |

---

## 📖 Související zdroje

- [Kontroly před nasazením](../chapter-06-pre-deployment/README.md)
- [Příklady aplikací Container Apps](../../examples/container-app/README.md)
- [Příklad databázové aplikace](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->