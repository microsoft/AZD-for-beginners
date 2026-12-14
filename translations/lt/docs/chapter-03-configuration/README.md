# 3 skyrius: konfigūracija ir autentifikavimas

**📚 Kursas**: [AZD pradedantiesiems](../../README.md) | **⏱️ Trukmė**: 90–150 minučių, įskaitant integravimo praktiką | **⭐ Sudėtingumas**: Vidutinis

---

## Apžvalga

Šiame skyriuje aptariama aplinkos konfigūracija, autentifikavimo modeliai ir geriausios „Azure Developer CLI“ diegimų saugos praktikos.

> **Peržiūros aprėptis:** Skyriaus komandos buvo patikrintos pagal `azd 1.37.2` lapkritį.
> Atskiras [gruodžio pavyzdžio patvirtinimas](../../examples/VALIDATION.md) naudoja
> `azd 1.40.2` ir apima pasirinktas tiesiogines „Azure“ patikras, bet ne kiekvieną pamokos fragmentą.

## Mokymosi tikslai

Baigę šį skyrių, gebėsite:
- Puikiai išmanyti AZD konfigūracijos hierarchiją
- Tvarkyti kelias aplinkas (kūrimo, parengiamąją, gamybinę)
- Įdiegti saugų autentifikavimą naudojant valdomas tapatybes
- Konfigūruoti konkrečiai aplinkai skirtus parametrus

---

## 📚 Pamokos

| # | Pamoka | Aprašymas | Trukmė |
|---|--------|-------------|------|
| 1 | [Konfigūracijos vadovas](configuration.md) | Aplinkos nustatymas ir tvarkymas | 30 min. |
| 2 | [Autentifikavimas ir sauga](authsecurity.md) | Valdomos tapatybės ir RBAC modeliai | 30 min. |

---

## 🚀 Greitoji pradžia

Vykdykite iš **jau inicijuotos azd programos šakninio katalogo**, o ne iš kurso saugyklos. Jei šie aplinkų pavadinimai jau naudojami, pasirinkite kitus.

```bash
# Create multiple environments
azd env new dev
azd env new staging
azd env new prod

# Switch environments
azd env select prod

# Set environment variables
azd env set AZURE_LOCATION eastus
azd env set SKU_NAME P1v3

# View configuration
azd env get-values
```

`SKU_NAME` yra tik pavyzdys: jis paveikia infrastruktūrą tik tuo atveju, jei jūsų šablone jis aiškiai naudojamas. Įprastos `azd env set` reikšmės išsaugomos vietoje paprastu tekstu; jos nėra saugi slaptų duomenų saugykla.

---

## 🔧 Konfigūracijos hierarchija

Atskirai tvarkykite tris skirtingas konfigūracijos sritis: visuotines nuostatas (`azd config`), projekto struktūrą (`azure.yaml`)ir kiekvienos aplinkos reikšmes (`azd env`). Vėliavėlės pakeičia tik tuos parametrus, kuriuos iš tikrųjų palaiko; nėra universalaus savavališkų aplinkos kintamųjų taikymo ant `azure.yaml` arba Bicep.

---

## 🔐 Geriausios saugos praktikos

```bash
# Runtime managed identity must be enabled in infrastructure and granted RBAC.
# To authenticate azd itself on an Azure host with an assigned identity:
# azd auth login --managed-identity

# Check AZD authentication status
azd auth login --check-status

# Optional: verify Azure CLI context if you plan to run az commands
az account show

# Re-authenticate if needed
azd auth login

# Optional: refresh Azure CLI authentication for az commands
az login
```

---

## 🔗 Navigacija

| Kryptis | Skyrius |
|-----------|---------|
| **Ankstesnis** | [2 skyrius: DI kūrimas](../chapter-02-ai-development/README.md) |
| **Kitas** | [4 skyrius: infrastruktūra](../chapter-04-infrastructure/README.md) |

---

## 📖 Susiję ištekliai

- [Patikros prieš diegimą](../chapter-06-pre-deployment/README.md)
- [Trikčių šalinimas](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->