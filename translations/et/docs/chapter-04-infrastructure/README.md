# 4. peatükk: infrastruktuur koodina ja juurutamine

**📚 Kursus**: [AZD For Beginners](../../README.md) | **⏱️ Kestus**: 2–3 tundi lugemist; jäta juurutusharjutusteks lisaaega | **⭐ Keerukusaste**: Kesktase

---

## Ülevaade

Selles peatükis käsitletakse infrastruktuuri koodina (IaC) mustreid Bicepi mallide, ressursside ettevalmistamise ja Azure Developer CLI abil juurutamise strateegiate abil.

> **Ülevaatuse ulatus:** Peatüki käsud vaadati üle `azd 1.37.2` novembris.
> Eraldi [detsembrikuu näidiste valideerimine](../../examples/VALIDATION.md) kasutab
> `azd 1.40.2` ning hõlmab valitud Azure'i reaalajas kontrolle, mitte iga õppetunni fragmenti.

## Õpieesmärgid

Peatüki läbimise järel oskad:
- mõista Bicepi malli struktuuri ja süntaksit
- varustada Azure'i ressursse käsuga `azd provision`
- juurutada rakendusi käsuga `azd deploy`
- rakendada sinakasrohelise ja jooksva juurutamise strateegiaid

---

## 📚 Õppetunnid

| # | Õppetund | Kirjeldus | Aeg |
|---|--------|-------------|------|
| 1 | [Ressursside ettevalmistamine](provisioning.md) | Azure'i ressursside haldamine AZD abil | 45 min |
| 2 | [Juurutamise juhend](deployment-guide.md) | Rakenduste juurutamise strateegiad | 45 min |
| 3 | [Oma malli loomine](custom-templates.md) | Korduvkasutatavate azd mallide loomine ja avaldamine | 30 min |

---

## 🚀 Kiiralustus

Kasuta hoidla juurkataloogist hallatavat Flaski näidist, kui Docker töötab.
Vaata kõigepealt eelvaadet ning seejärel varusta ja juuruta ressursse ainult enda valitud õpikeskkonnas.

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

Teise võimalusena `azd up` ühendab ressursside ettevalmistamise ja juurutamise; ära käivita seda
täiendava kohustusliku toiminguna. Pärast kontrollimist vaata üle `azd down` ja kinnita
valitud keskkonna ressursside eemaldamine.

---

## 📁 AZD projekti struktuur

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

## 🔧 Olulised käsud

| Käsk | Kirjeldus |
|---------|-------------|
| `azd init` | Initsialiseeri projekt |
| `azd provision` | Loo Azure'i ressursid |
| `azd deploy` | Juuruta rakenduse kood |
| `azd up` | ressursside ettevalmistamine + juurutamine |
| `azd down` | Vaata üle ja kustuta valitud keskkonna hallatavad ressursid |

---

## 🔗 Navigeerimine

| Suund | Peatükk |
|-----------|---------|
| **Eelmine** | [3. peatükk: Konfigureerimine](../chapter-03-configuration/README.md) |
| **Järgmine** | [5. peatükk: Mitme agendiga lahendused](../chapter-05-multi-agent/README.md) |

---

## 📖 Seotud ressursid

- [Juurutamise-eelsed kontrollid](../chapter-06-pre-deployment/README.md)
- [Container Appi näited](../../examples/container-app/README.md)
- [Andmebaasirakenduse näide](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->