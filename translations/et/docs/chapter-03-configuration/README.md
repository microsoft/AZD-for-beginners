# 3. peatükk: konfigureerimine ja autentimine

**📚 Kursus**: [AZD algajatele](../../README.md) | **⏱Kestus**: 90–150 minutit, sealhulgas integratsiooni harjutamine | **⭐ Keerukus**: Kesktase

---

## Ülevaade

Selles peatükis käsitletakse keskkonna konfigureerimist, autentimismustreid ja Azure Developer CLI juurutuste turvalisuse parimaid tavasid.

> **Ülevaatuse ulatus:** Peatüki käsud vaadati üle versiooni `azd 1.37.2` põhjal novembris.
> Eraldi [detsembrikuine näidiste valideerimine](../../examples/VALIDATION.md) kasutab
> `azd 1.40.2` ning hõlmab valitud Azure'i reaalajas kontrolle, mitte iga õppetüki fragmenti.

## Õpieesmärgid

Peatüki läbimise järel oskad:
- AZD konfiguratsioonihierarhiat hallata
- hallata mitut keskkonda (arendus-, test- ja tootmiskeskkond)
- rakendada hallatavate identiteetidega turvalist autentimist
- konfigureerida keskkonnapõhiseid sätteid

---

## 📚 Õppetunnid

| # | Õppetund | Kirjeldus | Aeg |
|---|--------|-------------|------|
| 1 | [Konfigureerimise juhend](configuration.md) | Keskkonna seadistamine ja haldamine | 30 min |
| 2 | [Autentimine ja turvalisus](authsecurity.md) | Hallatavate identiteetide ja RBAC-i mustrid | 30 min |

---

## 🚀 Kiirstart

Käivita **juba lähtestatud azd-rakenduse juurkaustast**, mitte kursusehoidlast. Kui need on juba olemas, kasuta kasutamata keskkonnanimesid.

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

`SKU_NAME` on näitlik: see mõjutab taristut ainult siis, kui sinu mall seda selgesõnaliselt kasutab. Tavalised `azd env set` väärtused salvestatakse kohapeal lihttekstina; need ei ole turvaline saladuste hoidmise viis.

---

## 🔧 Konfiguratsioonihierarhia

Hoia lahus kolm erinevat konfiguratsioonikihti: globaalsed eelistused (`azd config`), projekti struktuur (`azure.yaml`)ja keskkonnapõhised väärtused (`azd env`). Lipud alistavad ainult neid sätteid, mida need tegelikult toetavad; suvaliste keskkonnamuutujate automaatset ülekandmist `azure.yaml` ega Bicepisse ei toimu.

---

## 🔐 Turvalisuse parimad tavad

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

## 🔗 Navigeerimine

| Suund | Peatükk |
|-----------|---------|
| **Eelmine** | [2. peatükk: tehisintellekti arendus](../chapter-02-ai-development/README.md) |
| **Järgmine** | [4. peatükk: taristu](../chapter-04-infrastructure/README.md) |

---

## 📖 Seotud materjalid

- [Juurutuseelsed kontrollid](../chapter-06-pre-deployment/README.md)
- [Tõrkeotsing](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->