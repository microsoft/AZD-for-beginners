# 8 skyrius: Gamyba ir įmonių šablonai

**📚 Kursas**: [AZD For Beginners](../../README.md) | **⏱Trukmė**: 2–3 val. | **⭐ Sudėtingumas**: Pažengusiems

---

## Apžvalga

Šiame skyriuje aptariami įmonėms tinkami diegimo šablonai, saugumo stiprinimas, stebėsena ir gamybinėms DI apkrovoms skirtas išlaidų optimizavimas.

Tai architektūros vadovas, o ne visas paruoštas gamybinis šablonas, kurį galima iškart įdiegti. Pavyzdžiuose nepateikiama integracijos informacija, kurią turite pateikti ir išbandyti savo programoje; kontrolinio sąrašo perskaitymas nepatvirtina, kad sistema paruošta gamybai.

> **Foundry GA naujinys (2026-11-09):** Naudokite `azd >= 1.37.0` ir visuotinai prieinamą `microsoft.foundry` 1.0 paketą, skirtą Foundry darbo eigai; vertinimai įdiegiami atskirai. Žr. [leidimo apimtį ir perkėlimą](production-ai-practices.md#recent-release-changes-and-fixes) ir [autentifikuoto konvejerio pavyzdį](production-ai-practices.md#cicd-pipeline-configuration). Tai dokumentacijos peržiūra, o ne tiesioginis diegimo patvirtinimas ar bendras pasirenkamų peržiūros funkcijų GA statuso patvirtinimas.

> **Pavyzdiniai įrodymai (2026-12-10):** Žr. [azd 1.40.2 patvirtinimo įrašą](../../examples/VALIDATION.md)
> konkrečius tiesioginius programos patikrinimus ir likusius trūkumus. Šie patikrinimai nepatvirtina, kad sistema
> paruošta gamybai, atspari trikdžiams ar kad čia pateikti šablonai yra įdiegti.

## Mokymosi tikslai

Baigę šį skyrių, galėsite:
- Diegti atsparias kelių regionų programas
- Taikyti įmonėms skirtus saugumo šablonus
- Konfigūruoti išsamią stebėseną
- Optimizuoti išlaidas dideliu mastu
- Nustatyti CI/ir CD konvejerius naudojant AZD

---

## 📚 Pamokos

| # | Pamoka | Aprašymas | Laikas |
|---|--------|-------------|------|
| 1 | [DI taikymo gamyboje praktika](production-ai-practices.md) | Įmonių diegimo šablonai | 90 min. |

---

## 🚀 Gamybinės aplinkos kontrolinis sąrašas

- [ ] Diegimas keliuose regionuose siekiant atsparumo
- [ ] Autentifikavimui naudoti valdomąją tapatybę (be raktų)
- [ ] Stebėsenai naudoti Application Insights
- [ ] Konfigūruoti išlaidų biudžetus ir įspėjimus
- [ ] Įjungti saugumo skenavimą
- [ ] CI/ir CD konvejerio integracija
- [ ] Atkūrimo po nelaimės planas

---

## 🏗️ Architektūros šablonai

### 1 šablonas: mikroservisais pagrįstas DI

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### 2 šablonas: įvykiais pagrįstas DI

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 Geriausios saugumo praktikos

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

## 💰 Išlaidų optimizavimas

| Strategija | Pagrindinis apribojimas |
|----------|---------|
| Mastelio sumažinimas iki nulio (Container Apps) | Reikalingas tinkamas aktyviklis; kitos paslaugos vis tiek kainuoja |
| Kūrimo aplinkoms naudoti vartojimo lygius | Palyginti pasirinktų paslaugų kainas ir apkrovą |
| Suplanuotas mastelio keitimas | Keisti mastelį naudojant palaikomą infrastruktūros/automatizavimą |
| Rezervacijos/paruošta talpa | Tik jei palaikoma; įsipareigojimai gali padidinti neveikimo išlaidas |

Naudokite [išsamų biudžeto išteklių šabloną](production-ai-practices.md#2-cost-monitoring-and-budgets) su galiojančia pradžios data, atsiskaitymo apimtimi, gavėjais ir teisėmis. Biudžetas siunčia įspėjimus, bet neriboja išlaidų. Sutaupymas priklauso nuo išmatuoto panaudojimo ir nėra garantuojamas procentais.

---

## 📊 Stebėsenos konfigūravimas

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 Naršymas

| Kryptis | Skyrius |
|-----------|---------|
| **Ankstesnis** | [7 skyrius: Trikčių šalinimas](../chapter-07-troubleshooting/README.md) |
| **Kursas baigtas** | [Kurso pradžios puslapis](../../README.md) |

---

## 📖 Susiję ištekliai

- [DI agentų vadovas](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [Kelių agentų sprendimai](../chapter-05-multi-agent/README.md)
- [Mikroservisų pavyzdys](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->