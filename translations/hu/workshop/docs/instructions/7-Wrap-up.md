# 7. Összefoglalás és következő lépések

> [!TIP]
> **A LEGFONTOSABB TANULSÁGOK**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. Amit elértél

Gratulálunk! Ezen a workshopon sikeresen:

| Modul | Eredmény |
|:---|:---|
| **1. modul** | Megismerted az Azure Developer CLI-t, és kiválasztottál egy AI-sablont |
| **2. modul** | Üzembe helyeztél és ellenőriztél egy teljes AI-ügynökmegoldást |
| **3. modul** | Részekre bontottad a sablont, hogy megértsd az architektúráját |
| **4. modul** | Megismerted a(z) `azure.yaml` konfigurációt és az életciklus-hookokat |
| **5. modul** | A saját forgatókönyvedhez igazítottad a sablont |
| **6. modul** | Biztonságosan lebontottad az infrastruktúrát és kezelted az erőforrásokat |

---

## 2. Elsajátított kulcsfogalmak

### Azure Developer CLI (azd)
- `azd init` - Projektek inicializálása sablonokból
- `azd up` - Erőforrások létrehozása és üzembe helyezése egyetlen paranccsal
- `azd env` - Környezeti változók kezelése
- `azd down` - Erőforrások biztonságos eltávolítása

### Az AZD-sablon felépítése
- `azure.yaml` - Konfigurációs és üzembe helyezési hookok
- `infra/` - Bicep-alapú infrastruktúra mint kód
- `src/` - Alkalmazás forráskódja
- `scripts/` - Automatizálási és beállítási szkriptek

### A Microsoft Foundry képességei
- AI Agent Service intelligens asszisztensek készítéséhez
- File Search és Azure AI Search az ismeretek visszakereséséhez
- Beépített nyomkövetés, monitorozás és kiértékelés
- Red teaming az AI biztonságának ellenőrzéséhez

---

## 3. Folytasd a tanulást

### Javasolt következő lépések

| Útvonal | Erőforrás | Idő |
|:---|:---|:---|
| **A kurzus elvégzése** | [AZD kezdőknek tananyag](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | Saját tempóban |
| **Próbálj ki egy másik sablont** | [Microsoft Foundry-sablonok](https://ai.azure.com/templates) | 1–2 óra |
| **Mélyebb betekintés** | [Azure Developer CLI-dokumentáció](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | Folyamatos |
| **Közösség** | [Azure Discord](https://aka.ms/foundry/discord) | Csatlakozz még ma! |

### Javasolt sablonok a folytatáshoz

1. **[Kezdj bele az AI-csevegésbe](https://github.com/Azure-Samples/get-started-with-ai-chat)** - Egyszerű csevegés a saját adataiddal
2. **[Azure Search OpenAI bemutató](https://github.com/Azure-Samples/azure-search-openai-demo)** - Fejlett RAG-minták
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - Vállalati kiskereskedelmi forgatókönyvek

---

## 4. Workshopfeladat

Készen állsz, hogy próbára tedd a tudásod? Próbáld ki ezeket a feladatokat:

| Feladat | Leírás | Nehézség |
|:---|:---|:---|
| **1. Többügynökös forgatókönyv** | Üzembe helyezés és testreszabás egy másik iparághoz (pl. egészségügy, pénzügy) | ⭐⭐ |
| **2. Egyéni tudásbázis** | Add hozzá a saját adatfájljaidat, és hozz létre egy egyéni keresési indexet | ⭐⭐⭐ |
| **3. Éles környezetbe történő üzembe helyezés** | Állítsd be a CI-t/és a CD-t GitHub Actions használatával `azd pipeline config` | ⭐⭐⭐⭐ |

---

## 5. Oszd meg velünk a visszajelzésed

A visszajelzésed segít nekünk továbbfejleszteni ezt a workshopot!

- **GitHub-problémák**: [Visszajelzés közzététele](https://github.com/microsoft/azd-for-beginners/issues) - címkézd meg a következővel: `Workshop`
- **Discord**: Csatlakozz [Microsoft Foundry Discord](https://aka.ms/foundry/discord) - írj a következő csatornába: `#get-help`
- **Közreműködés**: Segítsd a workshop fejlesztését pull requestek beküldésével!

---

## Köszönjük! 🎉

Köszönjük, hogy elvégezted az AZD AI-fejlesztőknek szóló workshopot. Reméljük, hogy ez az élmény felvértezett azokkal a készségekkel és önbizalommal, amelyekkel AI-alkalmazásokat készíthetsz és helyezhetsz üzembe az Azure-ban.

**Építs tovább, tanulj tovább, és üdvözlünk az Azure AI-fejlesztők közösségében!**

---

| | |
|:---|:---|
| **📚 Kurzus kezdőlapja** | [AZD kezdőknek](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 Dokumentáció** | [Azure Developer CLI-dokumentáció](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ AI-sablonok** | [Microsoft Foundry-sablonok](https://ai.azure.com/templates) |
| **💬 Közösség** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->