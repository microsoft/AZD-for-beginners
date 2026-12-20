# Capitolul 3: Configurare și autentificare

**📚 Cursul**: [AZD For Beginners](../../README.md) | **⏱Durată**: 90–150 de minute, inclusiv exercițiul de integrare | **⭐ Complexitate**: Intermediar

---

## Prezentare generală

Acest capitol prezintă configurarea mediilor, modelele de autentificare și cele mai bune practici de securitate pentru implementările cu Azure Developer CLI.

> **Domeniul revizuirii:** Comenzile capitolului au fost revizuite în raport cu `azd 1.37.2` în noiembrie.
> Separata [validare a exemplelor din decembrie](../../examples/VALIDATION.md) folosește
> `azd 1.40.2` și include verificări live selectate în Azure, nu fiecare fragment al lecției.

## Obiective de învățare

La finalizarea acestui capitol, veți putea:
- Stăpâni ierarhia de configurare AZD
- Gestiona mai multe medii (dezvoltare, staging, producție)
- Implementa autentificarea securizată cu identități gestionate
- Configura setări specifice mediului

---

## 📚 Lecții

| # | Lecție | Descriere | Durată |
|---|--------|-------------|------|
| 1 | [Ghid de configurare](configuration.md) | Configurarea și gestionarea mediilor | 30 min |
| 2 | [Autentificare și securitate](authsecurity.md) | Modele de identitate gestionată și RBAC | 30 min |

---

## 🚀 Pornire rapidă

Rulați din rădăcina unei **aplicații azd deja inițializate**, nu din depozitul cursului. Folosiți nume de mediu neutilizate dacă acestea există deja.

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

`SKU_NAME` este ilustrativ: afectează infrastructura numai dacă șablonul îl utilizează explicit. Valorile obișnuite `azd env set` sunt salvate local în text simplu; nu reprezintă o stocare sigură a secretelor.

---

## 🔧 Ierarhia configurării

Păstrați distincte trei suprafețe de configurare: preferințele globale (`azd config`), structura proiectului, (`azure.yaml`)și valorile per mediu, (`azd env`). Opțiunile suprascriu numai setările pe care le acceptă efectiv; nu există o suprapunere universală a variabilelor de mediu arbitrare peste `azure.yaml` sau Bicep.

---

## 🔐 Cele mai bune practici de securitate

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

## 🔗 Navigare

| Direcție | Capitol |
|-----------|---------|
| **Anterior** | [Capitolul 2: Dezvoltare AI](../chapter-02-ai-development/README.md) |
| **Următorul** | [Capitolul 4: Infrastructură](../chapter-04-infrastructure/README.md) |

---

## 📖 Resurse conexe

- [Verificări înainte de implementare](../chapter-06-pre-deployment/README.md)
- [Depanare](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->