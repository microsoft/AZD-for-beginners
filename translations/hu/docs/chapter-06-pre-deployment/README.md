# 6. fejezet: Telepítés előtti tervezés és ellenőrzés

**📚 Kurzus**: [AZD kezdőknek](../../README.md) | **⏱Időtartam**: 2–4 óra olvasás; további idő az adaptált laborfeladatokra | **⭐ Nehézség**: Középhaladó–haladó

---

## Áttekintés

Ez a fejezet az alkalmazás telepítése előtti alapvető tervezési és ellenőrzési lépéseket ismerteti. Megfelelő kapacitástervezéssel, SKU-választással és telepítés előtti ellenőrzésekkel megtanulhatja elkerülni a költséges hibákat.

> **A terjedelem áttekintése:** A fejezet parancsaira vonatkozó útmutatást összevetettük a következővel: `azd 1.37.2`
> novemberben. A különálló [decemberi mintavalidálás](../../examples/VALIDATION.md)
> a következőt használja: `azd 1.40.2` és bemutatja, hogy az előnézetek és a kvóta nem jelentenek kapacitásfoglalást.
> A hosszabb leckefragmentumok nem teljes telepítési projektek.

## Tanulási célok

A fejezet elvégzésével a következőkre lesz képes:
- Telepítés előtti ellenőrzések futtatása a telepítés előtt
- Kapacitástervezés és az erőforrásigény becslése
- Megfelelő SKU-k kiválasztása a költségek optimalizálásához
- Az Application Insights konfigurálása a monitorozáshoz
- A többügynökös koordinációs minták és telepítési követelményeik megértése

---

## 📚 Leckék

| # | Lecke | Leírás | Idő |
|---|--------|-------------|------|
| 1 | [Telepítés előtti ellenőrzések](preflight-checks.md) | Konfiguráció ellenőrzése a telepítés előtt | 15 perc |
| 2 | [Kapacitástervezés](capacity-planning.md) | Erőforrásigény becslése | 20 perc |
| 3 | [SKU kiválasztása](sku-selection.md) | Megfelelő díjszabási szintek kiválasztása | 15 perc |
| 4 | [Application Insights](application-insights.md) | Monitorozás konfigurálása | 20 perc |
| 5 | [Koordinációs minták](coordination-patterns.md) | Többügynökös összehangolás fejlett tervezése | 60–75 perc |

---

## 🚀 Gyors kezdés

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

## ☑️ Telepítés előtti ellenőrzőlista

### Előtte `azd provision`

- [ ] A régió kvótájának ellenőrzése
- [ ] A megfelelő SKU-k kiválasztása
- [ ] A költségbecslés áttekintése
- [ ] Az elnevezési konvenció következetes alkalmazása
- [ ] Biztonság/Az RBAC konfigurálása

### Előtte `azd deploy`

- [ ] Környezeti változók beállítása
- [ ] Titkos kódok tárolása a Key Vaultban
- [ ] Kapcsolati karakterláncok ellenőrzése
- [ ] Állapotellenőrzések konfigurálása

---

## 💰 Útmutató az SKU-k kiválasztásához

| Számítási feladat | Fejlesztés | Éles környezet |
|----------|-------------|------------|
| Container Apps | Fogyasztásalapú | Fogyasztásalapú vagy dedikált számítási feladatprofil a mért terhelés alapján |
| App Service | B1/B2 | P1v3+ |
| Azure OpenAI-modellek | Támogatott, használatalapú fizetéses telepítési típus | Használatalapú fizetés vagy kiépített átviteli kapacitás; a modell/régiófüggő |
| AI Search | Ingyenes/Basic, a korlátokon belül | Az indexhez, a replikákhoz és a lekérdezési terheléshez méretezett Basic vagy Standard szint |

---

## 🔗 Navigáció

| Irány | Fejezet |
|-----------|---------|
| **Előző** | [5. fejezet: Többügynökös rendszerek](../chapter-05-multi-agent/README.md) |
| **Következő** | [7. fejezet: Hibaelhárítás](../chapter-07-troubleshooting/README.md) |

---

## 📖 Kapcsolódó források

- [Konfigurációs útmutató](../chapter-03-configuration/configuration.md)
- [Telepítési útmutató](../chapter-04-infrastructure/deployment-guide.md)
- [Gyakori problémák](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->