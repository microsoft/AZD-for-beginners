# 1. peatükk: alused ja kiirkäivitus

**📚 Kursus**: [AZD algajatele](../../README.md) | **⏱Kestus**: 75–120 minutit, sealhulgas esimene juurutus; lisaülesanded võtavad kauem | **⭐ Keerukus**: Algaja

---

## Ülevaade

Selles peatükis tutvustatakse Azure Developer CLI (azd) põhitõdesid. Õpid tundma peamisi mõisteid, paigaldama tööriistu ja juurutama Azure’i oma esimese rakenduse.

> **Ülevaatuse ulatus:** Peatüki käsud vaadati üle, kasutades `azd 1.37.2` novembris.
> Eraldi [detsembrikuine näidiste valideerimine](../../examples/VALIDATION.md) kasutab
> `azd 1.40.2` ning hõlmab valitud Azure’i reaalajas kontrolle, mitte kõiki õppetükkide fragmente.

## Õpieesmärgid

Selle peatüki läbimise järel oskad:
- mõista, mis on Azure Developer CLI ja mille poolest see erineb Azure CLI-st
- paigaldada ja seadistada AZD oma platvormil
- juurutada oma esimese rakenduse Azure’i, kasutades `azd up`
- puhastada ressursid, kasutades `azd down`

---

## 📚 Õppetunnid

| # | Õppetund | Kirjeldus | Aeg |
|---|--------|-------------|------|
| 1 | [AZD põhitõed](azd-basics.md) | Põhimõisted, terminoloogia ja projekti struktuur | 15 min |
| 2 | [Paigaldamine ja seadistamine](installation.md) | Platvormipõhised paigaldusjuhendid | 10 min |
| 3 | [Sinu esimene projekt](first-project.md) | Praktiline harjutus: veebirakenduse juurutamine Azure’i | 20 min |
| 4 | [Too oma rakendus](bring-your-own-app.md) | Lisa azd olemasolevale projektile | 15 min |
| 5 | [Arenduskonteinerid ja Codespaces](dev-containers.md) | Korduvkasutatavad azd-keskkonnad arenduskonteineritega | 15 min |

---

## ✅ Alusta siit: kontrolli seadistust

Enne alustamist veendu, et sinu kohalik arvuti on 1. peatüki malli jaoks valmis:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Kui skript teatab puuduvatest tööriistadest, paigalda need esmalt ja jätka seejärel peatükiga.

---

## 🚀 Kiirkäivitus

Käivita need Bashi käsud hoidla juurkataloogist, kui Docker töötab. Kasuta
hooldatavat kohalikku Flaski näidisrakendust; vanemad todo-mallid on arhiveeritud.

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

Eeldatav tervisekontrolli vastus: HTTP 200 koos väärtusega `"status": "healthy"`. Vaata
[näidisjuhendist](../../../../examples/container-app/simple-flask-api) CRUD-kontrolle.
Veendu, et ressursid on Azure’is eemaldatud; ära kasuta vaikimisi sundimist ega jäädavat kustutamist.

---

## ✅ Edukriteeriumid

Selle peatüki läbimise järel peaksid oskama:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 Navigeerimine

| Suund | Peatükk |
|-----------|---------|
| **Järgmine** | [2. peatükk: tehisintellekt esikohal arendus](../chapter-02-ai-development/README.md) |
| **Hüppa peatükki** | [3. peatükk: konfiguratsioon](../chapter-03-configuration/README.md) |

---

## 📖 Seotud ressursid

- [Käskude spikker](../../resources/cheat-sheet.md)
- [KKK](../../resources/faq.md)
- [Sõnastik](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->