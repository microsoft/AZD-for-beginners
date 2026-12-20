# 6. poglavje: Načrtovanje in preverjanje pred uvedbo

**📚 Tečaj**: [AZD za začetnike](../../README.md) | **⏱Trajanje**: 2–4 ure branja; dodatni čas za prilagojene laboratorijske vaje | **⭐ Zahtevnost**: Srednje zahtevno–napredno

---

## Pregled

To poglavje obravnava ključne korake načrtovanja in preverjanja pred uvedbo aplikacije. Naučite se, kako se izogniti dragim napakam z ustreznim načrtovanjem zmogljivosti, izbiro SKU-jev in predhodnimi preverjanji.

> **Pregled obsega:** Navodila za ukaze v poglavju so bila preverjena glede na `azd 1.37.2`
> novembra. Ločeno [preverjanje vzorca iz decembra](../../examples/VALIDATION.md)
> uporablja `azd 1.40.2` in pokaže, da predogledi in kvote niso rezervacije zmogljivosti
> Rezervacije. Daljši odlomki lekcij niso celoviti projekti uvedbe.

## Učni cilji

Po zaključku tega poglavja boste znali:
- Pred uvedbo izvesti predhodna preverjanja
- Načrtovati zmogljivost in oceniti potrebe po virih
- Izbrati ustrezne SKU-je za optimizacijo stroškov
- Konfigurirati Application Insights za spremljanje
- Razumeti vzorce koordinacije več agentov in zahteve za njihovo uvedbo

---

## 📚 Lekcije

| # | Lekcija | Opis | Čas |
|---|--------|-------------|------|
| 1 | [Predhodna preverjanja](preflight-checks.md) | Preverjanje konfiguracije pred uvedbo | 15 min |
| 2 | [Načrtovanje zmogljivosti](capacity-planning.md) | Ocenjevanje potreb po virih | 20 min |
| 3 | [Izbira SKU-jev](sku-selection.md) | Izbira ustreznih cenovnih ravni | 15 min |
| 4 | [Application Insights](application-insights.md) | Konfiguracija spremljanja | 20 min |
| 5 | [Vzorci koordinacije](coordination-patterns.md) | Napredno načrtovanje orkestracije več agentov | 60–75 min |

---

## 🚀 Hitri začetek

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

## ☑️ Kontrolni seznam pred uvedbo

### Pred `azd provision`

- [ ] Preverjena kvota za regijo
- [ ] Ustrezno izbrani SKU-ji
- [ ] Pregledana ocena stroškov
- [ ] Dosledno upoštevana konvencija poimenovanja
- [ ] Varnost/RBAC je konfiguriran

### Pred `azd deploy`

- [ ] Nastavljene spremenljivke okolja
- [ ] Skrivnosti so shranjene v Key Vault
- [ ] Preverjeni povezovalni nizi
- [ ] Konfigurirana preverjanja stanja

---

## 💰 Vodnik za izbiro SKU-jev

| Delovna obremenitev | Razvoj | Produkcija |
|----------|-------------|------------|
| Container Apps | Poraba | Poraba ali namenski profil delovne obremenitve, glede na izmerjeno obremenitev |
| App Service | B1/B2 | P1v3 ali novejši |
| Modeli Azure OpenAI | Podprta vrsta uvedbe s plačilom po porabi | Plačilo po porabi ali zagotovljena prepustnost; model/odvisno od regije |
| AI Search | Brezplačno/Osnovna raven znotraj omejitev | Osnovna ali standardna raven, prilagojena indeksu, replikam in obremenitvi poizvedb |

---

## 🔗 Krmarjenje

| Smer | Poglavje |
|-----------|---------|
| **Prejšnje** | [5. poglavje: Več agentov](../chapter-05-multi-agent/README.md) |
| **Naslednje** | [7. poglavje: Odpravljanje težav](../chapter-07-troubleshooting/README.md) |

---

## 📖 Povezani viri

- [Vodnik za konfiguracijo](../chapter-03-configuration/configuration.md)
- [Vodnik za uvedbo](../chapter-04-infrastructure/deployment-guide.md)
- [Pogoste težave](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->