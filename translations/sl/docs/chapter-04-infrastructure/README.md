# Poglavje 4: Infrastruktura kot koda in uvajanje

**📚 Tečaj**: [AZD za začetnike](../../README.md) | **⏱Trajanje**: 2–3 ure branja; za vaje z uvajanjem si vzemite dodaten čas | **⭐ Zahtevnost**: Srednja

---

## Pregled

To poglavje obravnava vzorce infrastrukture kot kode (IaC) s predlogami Bicep, zagotavljanjem virov in strategijami uvajanja z uporabo Azure Developer CLI.

> **Obseg pregleda:** Ukazi v poglavju so bili preverjeni glede na `azd 1.37.2` novembra.
> Ločeno [decembrsko preverjanje vzorca](../../examples/VALIDATION.md) uporablja
> `azd 1.40.2` in vključuje izbrane preveritve v živo v Azure, ne pa vsakega odlomka lekcije.

## Učni cilji

Po zaključku tega poglavja boste znali:
- razumeti zgradbo in sintakso predlog Bicep
- zagotavljati vire Azure z orodjem `azd provision`
- uvajati aplikacije z orodjem `azd deploy`
- izvajati strategije uvajanja blue-green in postopnega uvajanja

---

## 📚 Lekcije

| # | Lekcija | Opis | Čas |
|---|--------|-------------|------|
| 1 | [Zagotavljanje virov](provisioning.md) | Upravljanje virov Azure z AZD | 45 min |
| 2 | [Vodnik za uvajanje](deployment-guide.md) | Strategije uvajanja aplikacij | 45 min |
| 3 | [Ustvarjanje lastne predloge](custom-templates.md) | Izdelajte in objavite predloge azd za večkratno uporabo | 30 min |

---

## 🚀 Hitri začetek

V korenu repozitorija uporabite vzdrževani vzorec Flask, pri čemer naj Docker deluje.
Najprej si oglejte predogled, nato pa zagotovite vire in izvedite uvajanje samo v izbranem učnem okolju.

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

Druga možnost je, `azd up` združuje zagotavljanje virov in uvajanje; ne zaženite ga kot
dodatnega obveznega koraka. Po preverjanju preglejte `azd down` in potrdite
odstranitev virov izbranega okolja.

---

## 📁 Struktura projekta AZD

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

## 🔧 Osnovni ukazi

| Ukaz | Opis |
|---------|-------------|
| `azd init` | Inicializirajte projekt |
| `azd provision` | Ustvarite vire Azure |
| `azd deploy` | Uvedite kodo aplikacije |
| `azd up` | zagotavljanje virov + uvajanje |
| `azd down` | Preglejte in izbrišite upravljane vire izbranega okolja |

---

## 🔗 Navigacija

| Smer | Poglavje |
|-----------|---------|
| **Prejšnje** | [Poglavje 3: Konfiguracija](../chapter-03-configuration/README.md) |
| **Naslednje** | [Poglavje 5: Rešitve z več agenti](../chapter-05-multi-agent/README.md) |

---

## 📖 Sorodni viri

- [Preverjanja pred uvajanjem](../chapter-06-pre-deployment/README.md)
- [Primeri aplikacij Container App](../../examples/container-app/README.md)
- [Primer aplikacije z zbirko podatkov](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->