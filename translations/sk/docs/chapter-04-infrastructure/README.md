# Kapitola 4: Infraštruktúra ako kód a nasadzovanie

**📚 Kurz**: [AZD pre začiatočníkov](../../README.md) | **⏱️ Trvanie**: 2 – 3 hodiny čítania; na cvičenia s nasadzovaním si vyhraďte viac času | **⭐ Náročnosť**: Stredne pokročilá

---

## Prehľad

Táto kapitola sa venuje (IaC) vzorom infraštruktúry ako kódu so šablónami Bicep, zriaďovaniu prostriedkov a stratégiám nasadzovania pomocou Azure Developer CLI.

> **Rozsah kontroly:** Príkazy v kapitole boli skontrolované voči `azd 1.37.2` v novembri.
> Samostatné [overenie ukážok v decembri](../../examples/VALIDATION.md) používa
> `azd 1.40.2` a zahŕňa vybrané živé kontroly Azure, nie každý fragment lekcie.

## Ciele vzdelávania

Po absolvovaní tejto kapitoly budete vedieť:
- Porozumieť štruktúre a syntaxi šablón Bicep
- Zriaďovať prostriedky Azure pomocou `azd provision`
- Nasadzovať aplikácie pomocou `azd deploy`
- Implementovať stratégie nasadzovania typu blue-green a postupného nasadzovania

---

## 📚 Lekcie

| # | Lekcia | Opis | Čas |
|---|--------|-------------|------|
| 1 | [Zriaďovanie prostriedkov](provisioning.md) | Správa prostriedkov Azure pomocou AZD | 45 min |
| 2 | [Sprievodca nasadzovaním](deployment-guide.md) | Stratégie nasadzovania aplikácií | 45 min |
| 3 | [Vytvorenie vlastnej šablóny](custom-templates.md) | Vytváranie a publikovanie opakovane použiteľných šablón azd | 30 min |

---

## 🚀 Rýchly štart

V koreňovom adresári úložiska použite udržiavanú ukážku Flask so spusteným Dockerom.
Najprv zobrazte ukážku a až potom zriaďujte prostriedky a nasadzujte aplikáciu vo zvolenom školiacom prostredí.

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

Prípadne, `azd up` spája zriaďovanie a nasadzovanie; nespúšťajte ho ako
ďalší povinný krok. Po overení skontrolujte `azd down` a potvrďte
odstránenie prostriedkov zvoleného prostredia.

---

## 📁 Štruktúra projektu AZD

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

## 🔧 Základné príkazy

| Príkaz | Opis |
|---------|-------------|
| `azd init` | Inicializovať projekt |
| `azd provision` | Vytvoriť prostriedky Azure |
| `azd deploy` | Nasadiť kód aplikácie |
| `azd up` | zriaďovanie + nasadenie |
| `azd down` | Skontrolovať a odstrániť spravované prostriedky zvoleného prostredia |

---

## 🔗 Navigácia

| Smer | Kapitola |
|-----------|---------|
| **Predchádzajúca** | [Kapitola 3: Konfigurácia](../chapter-03-configuration/README.md) |
| **Nasledujúca** | [Kapitola 5: Riešenia s viacerými agentmi](../chapter-05-multi-agent/README.md) |

---

## 📖 Súvisiace zdroje

- [Kontroly pred nasadením](../chapter-06-pre-deployment/README.md)
- [Príklady aplikácií Container Apps](../../examples/container-app/README.md)
- [Príklad databázovej aplikácie](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->