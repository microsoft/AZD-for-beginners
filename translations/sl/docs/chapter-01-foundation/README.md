# Poglavje 1: Osnove in hitri začetek

**📚 Tečaj**: [AZD za začetnike](../../README.md) | **⏱Trajanje**: 75–120 minut, vključno s prvo uvedbo; dodatne vaje zahtevajo več časa | **⭐ Zahtevnost**: Začetna

---

## Pregled

V tem poglavju so predstavljene osnove orodja Azure Developer CLI (azd) . Spoznali boste ključne koncepte, namestili orodja in uvedli svojo prvo aplikacijo v Azure.

> **Obseg pregleda:** Ukazi v poglavju so bili preverjeni glede na `azd 1.37.2` novembra.
> Ločeno [preverjanje vzorca iz decembra](../../examples/VALIDATION.md) uporablja
> `azd 1.40.2` in vključuje izbrane preglede v živo v Azure, ne pa vseh delov lekcij.

## Cilji učenja

Po zaključku tega poglavja boste znali:
- razumeti, kaj je Azure Developer CLI in kako se razlikuje od Azure CLI
- namestiti in konfigurirati AZD na svoji platformi
- uvesti svojo prvo aplikacijo v Azure z orodjem `azd up`
- počistiti vire z orodjem `azd down`

---

## 📚 Lekcije

| # | Lekcija | Opis | Čas |
|---|--------|-------------|------|
| 1 | [Osnove AZD](azd-basics.md) | Ključni koncepti, terminologija in struktura projekta | 15 min |
| 2 | [Namestitev in nastavitev](installation.md) | Navodila za namestitev za posamezne platforme | 10 min |
| 3 | [Vaš prvi projekt](first-project.md) | Praktična vaja: uvedite spletno aplikacijo v Azure | 20 min |
| 4 | [Uporabite svojo aplikacijo](bring-your-own-app.md) | Dodajte azd v obstoječi projekt | 15 min |
| 5 | [Razvojni vsebniki in Codespaces](dev-containers.md) | Ponovljiva okolja azd z razvojnimi vsebniki | 15 min |

---

## ✅ Začnite tukaj: preverite nastavitev

Pred začetkom preverite, ali je vaš računalnik pripravljen za predlogo iz 1. poglavja:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Če skript sporoči, da manjkajo orodja, jih najprej namestite, nato pa nadaljujte s poglavjem.

---

## 🚀 Hitri začetek

Te ukaze Bash zaženite iz korenske mape repozitorija, medtem ko Docker deluje. Uporabite
vzdrževani lokalni vzorec Flask; starejše predloge todo so arhivirane.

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

Pričakovani zdravstveni odziv: HTTP 200 z vrednostjo `"status": "healthy"`. Za preverjanje operacij CRUD upoštevajte
[navodila za vzorec](../../../../examples/container-app/simple-flask-api) .
V Azure preverite, ali so bili viri odstranjeni; kot privzeto možnost ne uporabljajte prisilnega brisanja ali trajnega izbrisa.

---

## ✅ Merila uspeha

Po zaključku tega poglavja boste znali:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 Krmarjenje

| Smer | Poglavje |
|-----------|---------|
| **Naslednje** | [Poglavje 2: Razvoj z umetno inteligenco na prvem mestu](../chapter-02-ai-development/README.md) |
| **Preskoči na** | [Poglavje 3: Konfiguracija](../chapter-03-configuration/README.md) |

---

## 📖 Povezani viri

- [Kratek pregled ukazov](../../resources/cheat-sheet.md)
- [Pogosta vprašanja](../../resources/faq.md)
- [Slovar](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->