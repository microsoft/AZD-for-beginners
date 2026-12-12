# 1. fejezet: Alapok és gyors kezdés

**📚 Kurzus**: [AZD kezdőknek](../../README.md) | **⏱Időtartam**: 75–120 perc az első telepítéssel együtt; a további gyakorlatok több időt vesznek igénybe | **⭐ Nehézség**: Kezdő

---

## Áttekintés

Ez a fejezet bemutatja az Azure Developer CLI (azd) alapjait. Megismered az alapfogalmakat, telepíted az eszközöket, és üzembe helyezed az első alkalmazásodat az Azure-ban.

> **Az ellenőrzés hatóköre:** A fejezet parancsait a következők alapján ellenőriztük: `azd 1.37.2` novemberben.
> A különálló [decemberi mintavalidálás](../../examples/VALIDATION.md) a következőt használja:
> `azd 1.40.2` és válogatott, éles Azure-ellenőrzéseket tartalmaz, nem minden lecke minden részletét.

## Tanulási célok

A fejezet elvégzésével képes leszel:
- Megérteni, mi az Azure Developer CLI, és miben különbözik az Azure CLI-től
- Telepíteni és konfigurálni az AZD-t a platformodon
- Üzembe helyezni az első alkalmazásodat az Azure-ban a következővel: `azd up`
- Eltávolítani az erőforrásokat a következővel: `azd down`

---

## 📚 Leckék

| # | Lecke | Leírás | Idő |
|---|--------|-------------|------|
| 1 | [Az AZD alapjai](azd-basics.md) | Alapfogalmak, terminológia és a projekt felépítése | 15 perc |
| 2 | [Telepítés és beállítás](installation.md) | Platformonkénti telepítési útmutatók | 10 perc |
| 3 | [Az első projekted](first-project.md) | Gyakorlat: webalkalmazás üzembe helyezése az Azure-ban | 20 perc |
| 4 | [Saját alkalmazás használata](bring-your-own-app.md) | Az azd hozzáadása egy már meglévő projekthez | 15 perc |
| 5 | [Fejlesztői konténerek és Codespaces](dev-containers.md) | Reprodukálható azd-környezetek fejlesztői konténerekkel | 15 perc |

---

## ✅ Kezdés: a beállítás ellenőrzése

Mielőtt elkezded, ellenőrizd, hogy a helyi géped készen áll-e az 1. fejezet sablonjának használatára:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Ha a szkript hiányzó eszközöket jelez, előbb telepítsd azokat, majd folytasd a fejezettel.

---

## 🚀 Gyors kezdés

Futtasd ezeket a Bash-parancsokat a Docker futtatása közben, a tároló gyökérkönyvtárából. Használd a
karbantartott helyi Flask-mintát; a régebbi todo-sablonok archiválva vannak.

```bash
# Check installation
azd version

# Authenticate for AZD
# Optional: az login if you plan to run Azure CLI commands directly
azd auth login

# Review and deploy the local sample
cd examples/container-app/simple-flask-api
azd up

# Verify before cleanup
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"

# Review the selected environment before confirming removal
azd down
```

Elvárt állapotválasz: HTTP 200, amely tartalmazza ezt: `"status": "healthy"`. Kövesd a
[minta útmutatóját](../../../../examples/container-app/simple-flask-api) a CRUD-ellenőrzésekhez.
Ellenőrizd az erőforrások eltávolítását az Azure-ban; alapértelmezésként ne használj force vagy purge műveletet.

---

## ✅ Sikerkritériumok

A fejezet elvégzése után képesnek kell lenned a következőkre:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 Navigáció

| Irány | Fejezet |
|-----------|---------|
| **Következő** | [2. fejezet: AI-központú fejlesztés](../chapter-02-ai-development/README.md) |
| **Ugrás ide:** | [3. fejezet: Konfiguráció](../chapter-03-configuration/README.md) |

---

## 📖 Kapcsolódó források

- [Parancsok gyorsreferenciája](../../resources/cheat-sheet.md)
- [GYIK](../../resources/faq.md)
- [Szójegyzék](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->