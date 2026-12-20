# 6. peatükk: juurutuseelne planeerimine ja valideerimine

**📚 Kursus**: [AZD algajatele](../../README.md) | **⏱Kestus**: 2–4 tundi lugemist; kohandatud laboritöödeks kulub lisaaega | **⭐ Keerukus**: Kesktase–edasijõudnud

---

## Ülevaade

Selles peatükis käsitletakse olulisi planeerimis- ja valideerimistoiminguid enne rakenduse juurutamist. Õpi õige võimsuse planeerimise, SKU-de valimise ja juurutuseelsete kontrollidega kulukaid vigu vältima.

> **Ülevaatuse ulatus:** Peatüki käsujuhiseid võrreldi versiooniga `azd 1.37.2`
> novembris. Eraldi [detsembrikuu näidisvalideerimine](../../examples/VALIDATION.md)
> kasutab `azd 1.40.2` ja näitab, et eelvaated ja kvoodid ei ole võimsuse
> reserveeringud. Pikemad õppetükkide fragmendid ei ole täielikud juurutusprojektid.

## Õpieesmärgid

Peatüki läbimise järel oskad:
- teha enne juurutamist juurutuseelseid kontrolle
- planeerida võimsust ja hinnata ressursivajadust
- valida kulude optimeerimiseks sobivaid SKU-sid
- seadistada jälgimiseks Application Insightsi
- mõista mitme agendi koostöömustreid ja nende juurutusnõudeid

---

## 📚 Õppetunnid

| # | Õppetund | Kirjeldus | Aeg |
|---|--------|-------------|------|
| 1 | [Juurutuseelsed kontrollid](preflight-checks.md) | Kontrolli konfiguratsiooni enne juurutamist | 15 min |
| 2 | [Võimsuse planeerimine](capacity-planning.md) | Hinda ressursivajadust | 20 min |
| 3 | [SKU valimine](sku-selection.md) | Vali sobivad hinnatasemed | 15 min |
| 4 | [Application Insights](application-insights.md) | Seadista jälgimine | 20 min |
| 5 | [Koostöömustrid](coordination-patterns.md) | Täpsem mitme agendi orkestreerimise kavandamine | 60–75 min |

---

## 🚀 Kiirstart

```bash
# Check subscription quotas
az vm list-usage --location eastus --output table

# Preview infrastructure changes (inspect template hooks before running)
azd provision --preview

# Validate Bicep syntax
az bicep build --file infra/main.bicep

# Check environment configuration
azd env get-values
```

---

## ☑️ Juurutuseelne kontrollnimekiri

### Enne `azd provision`

- [ ] Piirkonna kvoot kontrollitud
- [ ] Sobivad SKU-d valitud
- [ ] Kuluhinnang üle vaadatud
- [ ] Nimetamistava järjepidev
- [ ] Turbe/RBAC seadistatud

### Enne `azd deploy`

- [ ] Keskkonnamuutujad määratud
- [ ] Saladused Key Vaultis
- [ ] Ühendusstringid kontrollitud
- [ ] Tervisekontrollid seadistatud

---

## 💰 SKU valimise juhend

| Töökoormus | Arendus | Tootmine |
|----------|-------------|------------|
| Container Apps | Tarbimispõhine | Tarbimispõhine või spetsiaalne töökoormusprofiil, mõõdetud koormuse põhjal |
| App Service | B1/B2 | P1v3+ |
| Azure OpenAI mudelid | Toetatud juurutustüüp, mille eest tasutakse kasutuse järgi | Kasutuspõhine tasumine või reserveeritud läbilaskevõime; mudeli/piirkonnast sõltuv |
| AI Search | Free/Basic piirangute piires | Basic- või Standard-tase, mille suurus vastab indeksi, koopiate ja päringute koormusele |

---

## 🔗 Navigeerimine

| Suund | Peatükk |
|-----------|---------|
| **Eelmine** | [5. peatükk: Mitme agendi süsteemid](../chapter-05-multi-agent/README.md) |
| **Järgmine** | [7. peatükk: Tõrkeotsing](../chapter-07-troubleshooting/README.md) |

---

## 📖 Seotud ressursid

- [Konfigureerimisjuhend](../chapter-03-configuration/configuration.md)
- [Juurutusjuhend](../chapter-04-infrastructure/deployment-guide.md)
- [Levinud probleemid](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->