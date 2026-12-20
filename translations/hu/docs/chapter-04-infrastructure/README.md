# 4. fejezet: Infrastruktúra kódként és üzembe helyezés

**📚 Tanfolyam**: [AZD kezdőknek](../../README.md) | **⏱Időtartam**: 2–3 óra olvasás; az üzembe helyezési gyakorlatokra szánj több időt | **⭐ Nehézség**: Középhaladó

---

## Áttekintés

Ez a fejezet az infrastruktúra kódként ((IaC)) megvalósításának mintáit tárgyalja Bicep-sablonokkal, az erőforrások kiépítésével és az Azure Developer CLI használatával megvalósított üzembe helyezési stratégiákkal.

> **Az ellenőrzés hatóköre:** A fejezet parancsait összevetettük a `azd 1.37.2` novemberben.
> A különálló [decemberi mintavalidálás](../../examples/VALIDATION.md) a következőt használja:
> `azd 1.40.2` és kiválasztott, éles Azure-ellenőrzéseket tartalmaz, nem minden lecke töredékét.

## Tanulási célok

A fejezet elvégzésével a következőkre leszel képes:
- Megérteni a Bicep-sablonok felépítését és szintaxisát
- Azure-erőforrásokat kiépíteni a következővel: `azd provision`
- Alkalmazásokat üzembe helyezni a következővel: `azd deploy`
- Kék-zöld és gördülő üzembe helyezési stratégiákat megvalósítani

---

## 📚 Leckék

| # | Lecke | Leírás | Idő |
|---|--------|-------------|------|
| 1 | [Erőforrások kiépítése](provisioning.md) | Azure-erőforrások kezelése AZD-vel | 45 perc |
| 2 | [Üzembe helyezési útmutató](deployment-guide.md) | Alkalmazás-üzembehelyezési stratégiák | 45 perc |
| 3 | [Saját sablon készítése](custom-templates.md) | Újrafelhasználható azd-sablonok létrehozása és közzététele | 30 perc |

---

## 🚀 Gyors kezdés

A tár gyökérkönyvtárából használd a karbantartott Flask-mintát futó Dockerrel.
Először készíts előnézetet, majd csak az általad kiválasztott tanulási környezetben építsd ki az erőforrásokat és telepítsd az alkalmazást.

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

Másik lehetőségként, `azd up` egyesíti az erőforrások kiépítését és az üzembe helyezést; ne futtasd
további kötelező lépésként. Az ellenőrzés után tekintsd át `azd down` és erősítsd meg
a kiválasztott környezet erőforrásainak eltávolítását.

---

## 📁 AZD-projekt felépítése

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

## 🔧 Alapvető parancsok

| Parancs | Leírás |
|---------|-------------|
| `azd init` | Projekt inicializálása |
| `azd provision` | Azure-erőforrások létrehozása |
| `azd deploy` | Alkalmazáskód üzembe helyezése |
| `azd up` | kiépítés + üzembe helyezés |
| `azd down` | A kiválasztott környezet által kezelt erőforrások áttekintése és törlése |

---

## 🔗 Navigáció

| Irány | Fejezet |
|-----------|---------|
| **Előző** | [3. fejezet: Konfiguráció](../chapter-03-configuration/README.md) |
| **Következő** | [5. fejezet: Többügynökös megoldások](../chapter-05-multi-agent/README.md) |

---

## 📖 Kapcsolódó források

- [Üzembe helyezés előtti ellenőrzések](../chapter-06-pre-deployment/README.md)
- [Container App-példák](../../examples/container-app/README.md)
- [Adatbázis-alkalmazás példa](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->