# 6 skyrius: planavimas ir tikrinimas prieš diegimą

**📚 Kursas**: [AZD pradedantiesiems](../../README.md) | **⏱️ Trukmė**: 2–4 val. skaitymo; papildomas laikas pritaikytoms laboratorinėms užduotims | **⭐ Sudėtingumas**: Vidutinis–pažengusiųjų

---

## Apžvalga

Šiame skyriuje aptariami svarbiausi planavimo ir tikrinimo veiksmai prieš diegiant programą. Sužinokite, kaip išvengti brangiai kainuojančių klaidų tinkamai planuojant pajėgumus, pasirenkant SKU ir atliekant patikras prieš diegimą.

> **Apžvalgos aprėptis:** Šio skyriaus komandų gairės buvo peržiūrėtos pagal `azd 1.37.2`
> lapkritį. Atskira [gruodžio mėnesio pavyzdžio validacija](../../examples/VALIDATION.md)
> naudoja `azd 1.40.2` ir parodo, kad peržiūros ir kvota nėra pajėgumo
> rezervacijos. Ilgesni pamokų fragmentai nėra užbaigti diegimo projektai.

## Mokymosi tikslai

Baigę šį skyrių, galėsite:
- Prieš diegdami atlikti patikras
- Planuoti pajėgumus ir įvertinti išteklių poreikius
- Pasirinkti tinkamus SKU, kad optimizuotumėte išlaidas
- Konfigūruoti Application Insights stebėsenai
- Suprasti kelių agentų koordinavimo šablonus ir jų diegimo reikalavimus

---

## 📚 Pamokos

| # | Pamoka | Aprašymas | Laikas |
|---|--------|-------------|------|
| 1 | [Patikros prieš diegimą](preflight-checks.md) | Prieš diegimą patikrinti konfigūraciją | 15 min. |
| 2 | [Pajėgumų planavimas](capacity-planning.md) | Įvertinti išteklių poreikius | 20 min. |
| 3 | [SKU pasirinkimas](sku-selection.md) | Pasirinkti tinkamus kainodaros lygius | 15 min. |
| 4 | [Application Insights](application-insights.md) | Konfigūruoti stebėseną | 20 min. |
| 5 | [Koordinavimo šablonai](coordination-patterns.md) | Pažangus kelių agentų orkestravimo projektavimas | 60–75 min. |

---

## 🚀 Greita pradžia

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

## ☑️ Kontrolinis sąrašas prieš diegimą

### Prieš `azd provision`

- [ ] Patikrinta regiono kvota
- [ ] Tinkamai pasirinkti SKU
- [ ] Peržiūrėtas išlaidų įvertis
- [ ] Nuosekliai laikomasi pavadinimų suteikimo tvarkos
- [ ] Saugumas/sukonfigūruotas RBAC

### Prieš `azd deploy`

- [ ] Nustatyti aplinkos kintamieji
- [ ] Paslaptys saugomos Key Vault
- [ ] Patikrintos ryšio eilutės
- [ ] Sukonfigūruotos sveikatos patikros

---

## 💰 SKU pasirinkimo vadovas

| Darbo krūvis | Kūrimas | Produkcija |
|----------|-------------|------------|
| Container Apps | Suvartojimu pagrįstas | Suvartojimu pagrįstas arba dedikuotas darbo krūvio profilis, parenkamas pagal išmatuotą apkrovą |
| App Service | B1/B2 | P1v3+ |
| Azure OpenAI modeliai | Palaikomas diegimo tipas, apmokamas pagal faktinį naudojimą | Mokėjimas pagal faktinį naudojimą arba rezervuotas pralaidumas; modelio/regionas priklauso nuo pasirinkimo |
| AI Search | Nemokamas/Basic, neviršijant limitų | Basic arba Standard lygis, parinktas pagal indeksą, replikas ir užklausų apkrovą |

---

## 🔗 Navigacija

| Kryptis | Skyrius |
|-----------|---------|
| **Ankstesnis** | [5 skyrius: keli agentai](../chapter-05-multi-agent/README.md) |
| **Kitas** | [7 skyrius: trikčių šalinimas](../chapter-07-troubleshooting/README.md) |

---

## 📖 Susiję ištekliai

- [Konfigūravimo vadovas](../chapter-03-configuration/configuration.md)
- [Diegimo vadovas](../chapter-04-infrastructure/deployment-guide.md)
- [Dažnos problemos](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->