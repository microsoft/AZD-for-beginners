# Peatükk 7: Tõrkeotsing ja silumine

**📚 Kursus**: [AZD algajatele](../../README.md) | **⏱️ Kestus**: 1–1,5 tundi | **⭐ Keerukus**: Kesktase

---

## Ülevaade

See peatükk aitab diagnoosida ja lahendada levinud probleeme, mis tekivad Azure Developer CLI-ga töötamisel. Käsitleme nii juurutamise nurjumisi kui ka tehisintellektiga seotud probleeme.

> **Ülevaatuse ulatus:** Peatüki käsujuhiseid vaadati üle versiooni `azd 1.37.2`
> suhtes novembris. Eraldi [detsembrikuise näidise valideerimine](../../examples/VALIDATION.md)
> kasutab `azd 1.40.2` ning dokumenteerib tegelikud teenusetõrked ja piirangud.
> Asenda näidisressursside nimed ja ID-d; ära kunagi avalda tooreid privaatseid diagnostikaandmeid.

## Õpieesmärgid

Selle peatüki läbimisel oskad:
- AZD juurutamise levinud tõrkeid diagnoosida
- Autentimis- ja õiguste probleeme siluda
- Tehisintellektiteenustega ühenduvuse probleeme lahendada
- Tõrkeotsinguks Azure'i portaali ja CLI-d kasutada

---

## 📚 Õppetunnid

| # | Õppetund | Kirjeldus | Aeg |
|---|--------|-------------|------|
| 1 | [Levinud probleemid](common-issues.md) | Sageli ette tulevad probleemid | 30 min |
| 2 | [Silumisjuhend](debugging.md) | Samm-sammulised silumisstrateegiad | 45 min |
| 3 | [Tehisintellektiga seotud tõrkeotsing](ai-troubleshooting.md) | Tehisintellektiga seotud probleemid | 30 min |

---

## 🚨 Kiirparandused

### Autentimisprobleemid
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### Ettevalmistamise nurjumised
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### Ressursikonfliktid
Kontrolli esmalt olemasolevat ressurssi ja juurutustõrkeid. Ära kustuta nimekonflikti lahendamiseks jagatud või tootmiskeskkonda. Kui tegu on **uue ajutise keskkonnaga,**, kasuta kordumatut nime:

```bash
azd env new different-name
azd up
```

### Kvoot ületatud
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

Asukoha muutmine `AZURE_LOCATION` ei teisalda olemasolevaid ressursse ja võib kordusjuurutamisel põhjustada asukohakonflikte.

---

## 📋 Tõrkekoodide viited

| Tõrge | Põhjus | Lahendus |
|-------|-------|----------|
| `AuthenticationError` | Pole sisse logitud | `azd auth login` |
| `ResourceNotFound` | Ressurss puudub | Kontrolli ressursinimesid |
| `QuotaExceeded` | Tellimuse limiidid | Taotle kvoodi suurendamist |
| `InvalidTemplate` | Bicepi süntaksiviga | `az bicep build` |
| `Conflict` | Ressurss on olemas | Kasuta uut nime või kustuta |
| `Forbidden` | Ebapiisavad õigused | Kontrolli RBAC-i rolle |

---

## 🔄 Lähtestamine ja taastamine

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

Täielik lähtestamine kustutab andmed ja võib lõpp-punkte muuta. Tee esmalt varukoopia ning vaata interaktiivsed kustutamiskinnitused üle. `--force --purge` sobib ainult ajutiste keskkondade jaoks, kui soovitakse pöördumatut kustutamist.

---

## 🔗 Navigeerimine

| Suund | Peatükk |
|-----------|---------|
| **Eelmine** | [Peatükk 6: Juurutamiseelsed toimingud](../chapter-06-pre-deployment/README.md) |
| **Järgmine** | [Peatükk 8: Tootmiskeskkond](../chapter-08-production/README.md) |

---

## 📖 Seotud ressursid

- [Juurutamiseelsed kontrollid](../chapter-06-pre-deployment/preflight-checks.md)
- [Konfigureerimisjuhend](../chapter-03-configuration/configuration.md)
- [AZD GitHubi probleemid](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->