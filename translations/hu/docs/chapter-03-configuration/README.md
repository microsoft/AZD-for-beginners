# 3. fejezet: Konfiguráció és hitelesítés

**📚 Tanfolyam**: [AZD kezdőknek](../../README.md) | **⏱Időtartam**: 90–150 perc, az integrációs gyakorlattal együtt | **⭐ Nehézségi szint**: Középhaladó

---

## Áttekintés

Ez a fejezet az Azure Developer CLI-telepítések környezeti konfigurációját, hitelesítési mintáit és biztonsági ajánlott eljárásait ismerteti.

> **Az ellenőrzés hatóköre:** A fejezet parancsait a következő alapján ellenőriztük: `azd 1.37.2` novemberben.
> A különálló [decemberi mintavalidáció](../../examples/VALIDATION.md) a következőt használja:
> `azd 1.40.2` és kiválasztott, éles Azure-ellenőrzéseket is tartalmaz, de nem minden leckefragmentumot vizsgál.

## Tanulási célok

A fejezet elvégzésével képes lesz:
- az AZD konfigurációs hierarchiájának megismerésére
- több környezet kezelésére (fejlesztői, tesztelési, éles)
- biztonságos hitelesítés megvalósítására felügyelt identitásokkal
- környezetenkénti beállítások konfigurálására

---

## 📚 Leckék

| # | Lecke | Leírás | Idő |
|---|--------|-------------|------|
| 1 | [Konfigurációs útmutató](configuration.md) | Környezetek beállítása és kezelése | 30 perc |
| 2 | [Hitelesítés és biztonság](authsecurity.md) | Felügyelt identitások és RBAC-minták | 30 perc |

---

## 🚀 Gyors kezdés

Futtassa egy **már inicializált azd-alkalmazás**, gyökérkönyvtárából, ne a tanfolyam adattárából. Ha ezek már léteznek, használjon még nem használt környezetneveket.

```bash
# Create multiple environments
azd env new dev
azd env new staging
azd env new prod

# Switch environments
azd env select prod

# Set environment variables
azd env set AZURE_LOCATION eastus
azd env set SKU_NAME P1v3

# View configuration
azd env get-values
```

`SKU_NAME` csak szemléltető jellegű: csak akkor van hatással az infrastruktúrára, ha a sablon kifejezetten felhasználja. A szokásos `azd env set` értékeket a rendszer helyben, egyszerű szövegként menti; ez nem biztonságos titoktárolás.

---

## 🔧 Konfigurációs hierarchia

Tartsa külön a konfiguráció három eltérő rétegét: a globális beállításokat (`azd config`), a projektstruktúrát (`azure.yaml`), valamint a környezetenkénti értékeket (`azd env`). A kapcsolók csak az általuk ténylegesen támogatott beállításokat írják felül; nincs olyan általános felülírás, amely tetszőleges környezeti változókat alkalmazna a következőkre: `azure.yaml` vagy Bicep.

---

## 🔐 Biztonsági ajánlott eljárások

```bash
# Runtime managed identity must be enabled in infrastructure and granted RBAC.
# To authenticate azd itself on an Azure host with an assigned identity:
# azd auth login --managed-identity

# Check AZD authentication status
azd auth login --check-status

# Optional: verify Azure CLI context if you plan to run az commands
az account show

# Re-authenticate if needed
azd auth login

# Optional: refresh Azure CLI authentication for az commands
az login
```

---

## 🔗 Navigáció

| Irány | Fejezet |
|-----------|---------|
| **Előző** | [2. fejezet: MI-fejlesztés](../chapter-02-ai-development/README.md) |
| **Következő** | [4. fejezet: Infrastruktúra](../chapter-04-infrastructure/README.md) |

---

## 📖 Kapcsolódó források

- [Telepítés előtti ellenőrzések](../chapter-06-pre-deployment/README.md)
- [Hibaelhárítás](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->