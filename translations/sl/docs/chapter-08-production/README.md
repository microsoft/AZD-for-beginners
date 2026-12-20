# 8. poglavje: Produkcija in vzorci za podjetja

**📚 Tečaj**: [AZD za začetnike](../../README.md) | **⏱️ Trajanje**: 2–3 ure | **⭐ Zahtevnost**: Napredno

---

## Pregled

To poglavje obravnava vzorce uvajanja, pripravljene za uporabo v podjetjih, utrjevanje varnosti, spremljanje in optimizacijo stroškov za produkcijske delovne obremenitve umetne inteligence.

To je arhitekturni referenčni dokument, ne popolna predloga za uvajanje v produkcijo. Primeri ne vključujejo podrobnosti integracije, ki jih morate zagotoviti in preizkusiti v svoji aplikaciji; pregled kontrolnega seznama ne potrjuje pripravljenosti za produkcijo.

> **Posodobitev Foundry GA (2026-11-09):** Uporabite `azd >= 1.37.0` in splošno razpoložljivi `microsoft.foundry` paket 1.0 za potek dela Foundry; ocenjevanja se namestijo ločeno. Glejte [obseg izdaje in navodila za migracijo](production-ai-practices.md#recent-release-changes-and-fixes) ter [primer overjenega cevovoda](production-ai-practices.md#cicd-pipeline-configuration). To je pregled dokumentacije, ne preverjanje delujoče uvedbe ali splošna potrditev statusa GA za neobvezne funkcije v predogledu.

> **Primer dokazil (2026-12-10):** Glejte [zapis preverjanja azd 1.40.2](../../examples/VALIDATION.md)
> za konkretna preverjanja delujoče aplikacije in preostale pomanjkljivosti. Ta preverjanja ne
> potrjujejo pripravljenosti za produkcijo, odpornosti ali uvedbe tukaj opisanih vzorcev.

## Cilji učenja

Po zaključku tega poglavja boste znali:
- Uvajati aplikacije, odporne na napake v več regijah
- Uvajati varnostne vzorce za podjetja
- Konfigurirati celovito spremljanje
- Optimizirati stroške pri velikem obsegu
- Nastaviti cevovode CI/CD z AZD

---

## 📚 Lekcije

| # | Lekcija | Opis | Čas |
|---|--------|-------------|------|
| 1 | [Prakse za produkcijsko umetno inteligenco](production-ai-practices.md) | Vzorci uvajanja za podjetja | 90 min |

---

## 🚀 Kontrolni seznam za produkcijo

- [ ] Uvajanje v več regijah za odpornost
- [ ] Upravljana identiteta za preverjanje pristnosti (brez ključev)
- [ ] Application Insights za spremljanje
- [ ] Konfigurirani proračuni in opozorila glede stroškov
- [ ] Omogočeno varnostno pregledovanje
- [ ] CI/Integracija cevovoda CD
- [ ] Načrt za obnovitev po katastrofi

---

## 🏗️ Arhitekturni vzorci

### Vzorec 1: Mikrostoritve z umetno inteligenco

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### Vzorec 2: Umetna inteligenca, vodena z dogodki

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 Najboljše varnostne prakse

```bicep
// Illustrative properties from different resources, NOT a standalone Bicep file.
// Attach identity to the application host:
identity: {
  type: 'SystemAssigned'
}

// AI account properties (also require private endpoints, DNS and app connectivity):
properties: {
  publicNetworkAccess: 'Disabled'
  networkAcls: {
    defaultAction: 'Deny'
  }
}
```

---

## 💰 Optimizacija stroškov

| Strategija | Glavna omejitev |
|----------|---------|
| Prilagajanje na nič (Container Apps) | Zahteva ustrezen sprožilec; pri drugih storitvah stroški še vedno nastajajo |
| Za razvoj uporabite cenovne ravni glede na porabo | Primerjajte cene izbranih storitev in delovno obremenitev |
| Načrtovano prilagajanje | Prilagajanje prek podprte infrastrukture/avtomatizacija |
| Rezervacije/vnaprej zagotovljena zmogljivost | Samo pri podprti storitvi; obveznosti lahko povečajo stroške neizkoriščenih virov |

Uporabite [celovit vzorec za vir proračuna](production-ai-practices.md#2-cost-monitoring-and-budgets) z veljavnim datumom začetka, obsegom obračunavanja, prejemniki in dovoljenji. Proračun pošilja opozorila, vendar ne omejuje porabe. Prihranki so odvisni od izmerjene izkoriščenosti in niso zagotovljeni v določenem odstotku.

---

## 📊 Nastavitev spremljanja

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 Krmarjenje

| Smer | Poglavje |
|-----------|---------|
| **Prejšnje** | [7. poglavje: Odpravljanje težav](../chapter-07-troubleshooting/README.md) |
| **Tečaj zaključen** | [Začetna stran tečaja](../../README.md) |

---

## 📖 Povezani viri

- [Vodnik za agente umetne inteligence](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [Rešitve z več agenti](../chapter-05-multi-agent/README.md)
- [Primer mikrostoritev](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->