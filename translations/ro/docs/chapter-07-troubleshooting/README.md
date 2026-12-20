# Capitolul 7: Depanare și depanare

**📚 Curs**: [AZD pentru începători](../../README.md) | **⏱️ Durată**: 1-1,5 ore | **⭐ Complexitate**: Intermediar

---

## Prezentare generală

Acest capitol vă ajută să diagnosticați și să rezolvați problemele frecvente întâmpinate când lucrați cu Azure Developer CLI. De la eșecuri de implementare la probleme specifice inteligenței artificiale.

> **Domeniul revizuirii:** Îndrumările privind comenzile din capitol au fost verificate în raport cu `azd 1.37.2`
> în noiembrie. Validarea separată a exemplului din [decembrie](../../examples/VALIDATION.md)
> folosește `azd 1.40.2` și consemnează eșecurile și limitele reale ale serviciilor.
> Înlocuiți numele și ID-urile resurselor din exemple; nu publicați niciodată date de diagnostic private brute.

## Obiective de învățare

După parcurgerea acestui capitol, veți putea:
- Să diagnosticați eșecurile frecvente de implementare AZD
- Să depanați problemele de autentificare și de permisiuni
- Să rezolvați problemele de conectivitate ale serviciilor de inteligență artificială
- Să utilizați Azure Portal și CLI pentru depanare

---

## 📚 Lecții

| # | Lecție | Descriere | Durată |
|---|--------|-------------|------|
| 1 | [Probleme frecvente](common-issues.md) | Probleme întâlnite frecvent | 30 min |
| 2 | [Ghid de depanare](debugging.md) | Strategii de depanare pas cu pas | 45 min |
| 3 | [Depanarea problemelor de inteligență artificială](ai-troubleshooting.md) | Probleme specifice inteligenței artificiale | 30 min |

---

## 🚨 Soluții rapide

### Probleme de autentificare
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### Eșecuri de furnizare
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### Conflicte între resurse
Verificați mai întâi resursa existentă și erorile de implementare. Nu ștergeți un mediu partajat sau de producție pentru a rezolva un conflict de denumire. Pentru un **mediu nou, temporar**, folosiți un nume unic:

```bash
azd env new different-name
azd up
```

### Cotă depășită
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

Schimbarea `AZURE_LOCATION` nu mută resursele existente și poate provoca conflicte de locație la redeployare.

---

## 📋 Referință pentru codurile de eroare

| Eroare | Cauză | Soluție |
|-------|-------|----------|
| `AuthenticationError` | Nu sunteți autentificat | `azd auth login` |
| `ResourceNotFound` | Resursă lipsă | Verificați numele resurselor |
| `QuotaExceeded` | Limitele abonamentului | Solicitați creșterea cotei |
| `InvalidTemplate` | Eroare de sintaxă Bicep | `az bicep build` |
| `Conflict` | Resursa există deja | Folosiți un nume nou sau ștergeți resursa |
| `Forbidden` | Permisiuni insuficiente | Verificați rolurile RBAC |

---

## 🔄 Resetare și recuperare

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

Resetarea completă șterge datele și poate schimba punctele finale. Faceți mai întâi o copie de rezervă și examinați solicitările interactive de ștergere. `--force --purge` este adecvată numai pentru medii temporare, atunci când se dorește ștergerea ireversibilă.

---

## 🔗 Navigare

| Direcție | Capitol |
|-----------|---------|
| **Anterior** | [Capitolul 6: Înainte de implementare](../chapter-06-pre-deployment/README.md) |
| **Următorul** | [Capitolul 8: Producție](../chapter-08-production/README.md) |

---

## 📖 Resurse conexe

- [Verificări înainte de implementare](../chapter-06-pre-deployment/preflight-checks.md)
- [Ghid de configurare](../chapter-03-configuration/configuration.md)
- [Probleme AZD pe GitHub](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->