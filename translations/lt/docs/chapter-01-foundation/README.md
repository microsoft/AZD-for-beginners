# 1 skyrius: pagrindai ir greita pradžia

**📚 Kursas**: [AZD pradedantiesiems](../../README.md) | **⏱Trukmė**: 75–120 minučių, įskaitant pirmąjį diegimą; papildomos užduotys užtrunka ilgiau | **⭐ Sudėtingumas**: Pradedantiesiems

---

## Apžvalga

Šiame skyriuje pristatomi Azure Developer CLI (azd) pagrindai. Sužinosite pagrindines sąvokas, įsidiegsite įrankius ir į Azure įdiegsite pirmąją programą.

> **Peržiūros apimtis:** Šio skyriaus komandos buvo peržiūrėtos pagal `azd 1.37.2` lapkritį.
> Atskiras [gruodžio pavyzdžio patvirtinimas](../../examples/VALIDATION.md) naudoja
> `azd 1.40.2` ir apima pasirinktas tiesiogines Azure patikras, bet ne kiekvieną pamokos fragmentą.

## Mokymosi tikslai

Baigę šį skyrių, gebėsite:
- Suprasti, kas yra Azure Developer CLI ir kuo jis skiriasi nuo Azure CLI
- Įdiegti ir sukonfigūruoti AZD savo platformoje
- Įdiegti pirmąją programą į Azure naudojant `azd up`
- Išvalyti išteklius naudojant `azd down`

---

## 📚 Pamokos

| # | Pamoka | Aprašymas | Laikas |
|---|--------|-------------|------|
| 1 | [AZD pagrindai](azd-basics.md) | Pagrindinės sąvokos, terminija ir projekto struktūra | 15 min. |
| 2 | [Diegimas ir sąranka](installation.md) | Platformai skirti diegimo vadovai | 10 min. |
| 3 | [Pirmasis projektas](first-project.md) | Praktinė užduotis: įdiekite žiniatinklio programą į Azure | 20 min. |
| 4 | [Naudokite savo programą](bring-your-own-app.md) | Pridėkite azd prie jau turimo projekto | 15 min. |
| 5 | [Dev konteineriai ir Codespaces](dev-containers.md) | Atkuriamos azd aplinkos naudojant dev konteinerius | 15 min. |

---

## ✅ Pradėkite čia: patikrinkite sąranką

Prieš pradėdami įsitikinkite, kad jūsų vietinis kompiuteris paruoštas 1 skyriaus šablonui:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Jei scenarijus praneša apie trūkstamus įrankius, pirmiausia juos įdiekite ir tik tada tęskite skyrių.

---

## 🚀 Greita pradžia

Vykdykite šias Bash komandas iš saugyklos šakninio katalogo, kai Docker veikia. Naudokite
prižiūrimą vietinį Flask pavyzdį; senesni todo šablonai yra archyvuoti.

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

Numatomas sveikatos patikros atsakymas: HTTP 200 su `"status": "healthy"`. CRUD patikroms atlikti vadovaukitės
[pavyzdžio vadovu](../../../../examples/container-app/simple-flask-api) .
Patikrinkite, ar Azure ištekliai pašalinti; pagal numatytuosius nustatymus nenaudokite force ar purge.

---

## ✅ Sėkmės kriterijai

Baigę šį skyrių, turėtumėte gebėti:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 Navigacija

| Kryptis | Skyrius |
|-----------|---------|
| **Kitas** | [2 skyrius: kūrimas, pirmiausia pasitelkiant DI](../chapter-02-ai-development/README.md) |
| **Pereiti į** | [3 skyrius: konfigūracija](../chapter-03-configuration/README.md) |

---

## 📖 Susiję ištekliai

- [Komandų atmintinė](../../resources/cheat-sheet.md)
- [DUK](../../resources/faq.md)
- [Žodynėlis](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->