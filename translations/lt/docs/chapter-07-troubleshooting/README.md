# 7 skyrius: trikčių šalinimas ir derinimas

**📚 Kursas**: [AZD pradedantiesiems](../../README.md) | **⏱️ Trukmė**: 1–1,5 val. | **⭐ Sudėtingumas**: Vidutinis

---

## Apžvalga

Šiame skyriuje sužinosite, kaip diagnozuoti ir spręsti dažniausias problemas dirbant su „Azure Developer CLI“ – nuo diegimo trikčių iki su DI susijusių problemų.

> **Peržiūros apimtis:** Šiame skyriuje pateiktos komandų naudojimo gairės buvo patikrintos pagal `azd 1.37.2`
> lapkritį. Atskirai [gruodžio mėnesio pavyzdžių patikra](../../examples/VALIDATION.md)
> naudoja `azd 1.40.2` ir užfiksuoja faktinius paslaugų sutrikimus bei apribojimus.
> Pakeiskite pavyzdinius išteklių pavadinimus ir ID; niekada neskelbkite neapdorotų privačios diagnostikos duomenų.

## Mokymosi tikslai

Baigę šį skyrių, gebėsite:
- Diagnozuoti dažniausias AZD diegimo triktis
- Derinti autentifikavimo ir teisių problemas
- Spręsti prisijungimo prie DI paslaugų problemas
- Naudoti „Azure“ portalą ir CLI trikčių šalinimui

---

## 📚 Pamokos

| # | Pamoka | Aprašymas | Trukmė |
|---|--------|-------------|------|
| 1 | [Dažniausios problemos](common-issues.md) | Dažnai pasitaikančios problemos | 30 min. |
| 2 | [Derinimo vadovas](debugging.md) | Nuoseklios derinimo strategijos | 45 min. |
| 3 | [DI trikčių šalinimas](ai-troubleshooting.md) | Su DI susijusios problemos | 30 min. |

---

## 🚨 Greiti sprendimai

### Autentifikavimo problemos
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### Išteklių parengimo nesėkmės
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### Išteklių konfliktai
Pirmiausia patikrinkite esamą išteklių ir diegimo klaidas. Nespręskite pavadinimų konflikto ištrindami bendro naudojimo ar gamybinę aplinką. Jei norite sukurti **naują laikiną aplinką**, naudokite unikalų pavadinimą:

```bash
azd env new different-name
azd up
```

### Viršyta kvota
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

Pakeitus `AZURE_LOCATION` esami ištekliai neperkeliami, o iš naujo diegiant gali kilti vietos konfliktų.

---

## 📋 Klaidų kodų žinynas

| Klaida | Priežastis | Sprendimas |
|-------|-------|----------|
| `AuthenticationError` | Neprisijungta | `azd auth login` |
| `ResourceNotFound` | Trūksta ištekliaus | Patikrinkite išteklių pavadinimus |
| `QuotaExceeded` | Prenumeratos apribojimai | Prašykite padidinti kvotą |
| `InvalidTemplate` | „Bicep“ sintaksės klaida | `az bicep build` |
| `Conflict` | Išteklius jau yra | Naudokite naują pavadinimą arba ištrinkite |
| `Forbidden` | Nepakanka teisių | Patikrinkite RBAC vaidmenis |

---

## 🔄 Atkūrimas ir pradinis nustatymas iš naujo

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

Atliekant visišką nustatymą iš naujo, duomenys ištrinami, o galiniai punktai gali pasikeisti. Pirmiausia sukurkite atsarginę kopiją ir atidžiai perskaitykite interaktyvius ištrynimo raginimus. `--force --purge` tinka tik laikinoms aplinkoms, kai sąmoningai ketinama atlikti negrįžtamą ištrynimą.

---

## 🔗 Naršymas

| Kryptis | Skyrius |
|-----------|---------|
| **Ankstesnis** | [6 skyrius: parengimas prieš diegimą](../chapter-06-pre-deployment/README.md) |
| **Kitas** | [8 skyrius: gamybinė aplinka](../chapter-08-production/README.md) |

---

## 📖 Susiję ištekliai

- [Patikros prieš diegimą](../chapter-06-pre-deployment/preflight-checks.md)
- [Konfigūravimo vadovas](../chapter-03-configuration/configuration.md)
- [AZD problemos „GitHub“ platformoje](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->