# 8. fejezet: Éles környezet és nagyvállalati minták

**📚 Tanfolyam**: [AZD kezdőknek](../../README.md) | **⏱Időtartam**: 2–3 óra | **⭐ Komplexitás**: Haladó

---

## Áttekintés

Ez a fejezet az éles környezetben használható telepítési mintákat, a biztonság megerősítését, a monitorozást és az éles környezetben futó AI-munkaterhelések költségoptimalizálását tárgyalja.

Ez egy architekturális referencia, nem pedig teljes, éles környezetbe telepíthető sablon. A példák nem tartalmazzák azokat az integrációs részleteket, amelyeket a saját alkalmazásodban kell megadnod és tesztelned; az ellenőrzőlista elolvasása nem igazolja az éles környezetre való alkalmasságot.

> **Foundry GA-frissítés (2026-11-09):** Használd a `azd >= 1.37.0` és az általánosan elérhető `microsoft.foundry` 1.0-s csomagot a Foundry-munkafolyamathoz; az értékelések külön telepíthetők. Lásd: [a kiadás hatóköre és az átállás](production-ai-practices.md#recent-release-changes-and-fixes) valamint a [hitelesített folyamat példája](production-ai-practices.md#cicd-pipeline-configuration). Ez dokumentáció-ellenőrzés, nem élő telepítés érvényesítése, és nem jelent általános GA-státuszt az opcionális előzetes verziójú funkciókra.

> **Mintavizsgálati bizonyítékok (2026-12-10):** Lásd a [azd 1.40.2 érvényesítési jegyzőkönyvét](../../examples/VALIDATION.md)
> a konkrét, élő alkalmazáson végzett ellenőrzésekért és a fennmaradó hiányosságokért. Ezek az ellenőrzések nem
> igazolják az éles környezetre való alkalmasságot, a rugalmasságot vagy az itt bemutatott minták telepítését.

## Tanulási célok

A fejezet elvégzése után képes leszel:
- Több régióra kiterjedő, hibatűrő alkalmazásokat telepíteni
- Nagyvállalati biztonsági mintákat megvalósítani
- Átfogó monitorozást beállítani
- Nagy léptékben optimalizálni a költségeket
- CI/CD-folyamatokat beállítani AZD-vel

---

## 📚 Leckék

| # | Lecke | Leírás | Idő |
|---|--------|-------------|------|
| 1 | [Éles AI-gyakorlatok](production-ai-practices.md) | Nagyvállalati telepítési minták | 90 perc |

---

## 🚀 Éles környezeti ellenőrzőlista

- [ ] Több régióra kiterjedő telepítés a hibatűrésért
- [ ] Felügyelt identitás használata hitelesítéshez (kulcsok nélkül)
- [ ] Application Insights monitorozáshoz
- [ ] Költségkeretek és riasztások beállítva
- [ ] Biztonsági vizsgálat engedélyezve
- [ ] CI/CD-folyamat integrációja
- [ ] Katasztrófa utáni helyreállítási terv

---

## 🏗️ Architektúraminták

### 1. minta: mikroszolgáltatás-alapú AI

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### 2. minta: eseményvezérelt AI

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 Biztonsági bevált módszerek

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

## 💰 Költségoptimalizálás

| Stratégia | Fő korlátozás |
|----------|---------|
| Nullára skálázás (Container Apps) | Megfelelő eseményindító szükséges; más szolgáltatások továbbra is költséggel járnak |
| Fejlesztéshez használj fogyasztási szinteket | Hasonlítsd össze a kiválasztott szolgáltatások díjszabását és a munkaterhelést |
| Ütemezett skálázás | Skálázás támogatott infrastruktúrán keresztül/automatizálás |
| Lefoglalt kapacitás/kiépített kapacitás | Csak támogatás esetén; a kötelezettségvállalások növelhetik a kihasználatlan kapacitás költségeit |

Használd a [teljes költségkeret-erőforrás mintáját](production-ai-practices.md#2-cost-monitoring-and-budgets) érvényes kezdési dátummal, számlázási hatókörrel, címzettekkel és engedélyekkel. A költségkeret riasztásokat küld, de nem korlátozza a kiadásokat. A megtakarítás a mért kihasználtságtól függ, és nem garantálható százalékos értékben.

---

## 📊 Monitorozás beállítása

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 Navigáció

| Irány | Fejezet |
|-----------|---------|
| **Előző** | [7. fejezet: Hibaelhárítás](../chapter-07-troubleshooting/README.md) |
| **A tanfolyam véget ért** | [A tanfolyam kezdőlapja](../../README.md) |

---

## 📖 Kapcsolódó források

- [AI-ügynökök útmutatója](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [Többügynökös megoldások](../chapter-05-multi-agent/README.md)
- [Mikroszolgáltatás-példa](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->