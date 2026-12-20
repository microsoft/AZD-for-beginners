# Capitolul 6: Planificarea și validarea înainte de implementare

**📚 Curs**: [AZD pentru începători](../../README.md) | **⏱️ Durată**: 2–4 ore de lectură; timp suplimentar pentru laboratoarele adaptate | **⭐ Complexitate**: Intermediar–avansat

---

## Prezentare generală

Acest capitol prezintă pașii esențiali de planificare și validare înainte de implementarea aplicației. Învață să eviți greșelile costisitoare prin planificarea adecvată a capacității, selectarea SKU-urilor și verificări preliminare.

> **Domeniul examinării:** Îndrumările privind comenzile din capitol au fost verificate în raport cu `azd 1.37.2`
> în noiembrie. Validarea separată a exemplului din [decembrie](../../examples/VALIDATION.md)
> utilizează `azd 1.40.2` și demonstrează că previzualizările și cotele nu reprezintă rezervări de capacitate
> Fragmentele mai lungi ale lecțiilor nu constituie proiecte complete de implementare.

## Obiective de învățare

La finalizarea acestui capitol, vei putea:
- Să efectuezi verificări preliminare înainte de implementare
- Să planifici capacitatea și să estimezi cerințele de resurse
- Să selectezi SKU-uri adecvate pentru optimizarea costurilor
- Să configurezi Application Insights pentru monitorizare
- Să înțelegi modelele de coordonare multi-agent și cerințele lor de implementare

---

## 📚 Lecții

| # | Lecție | Descriere | Durată |
|---|--------|-------------|------|
| 1 | [Verificări preliminare](preflight-checks.md) | Validarea configurației înainte de implementare | 15 min |
| 2 | [Planificarea capacității](capacity-planning.md) | Estimarea cerințelor de resurse | 20 min |
| 3 | [Selectarea SKU-urilor](sku-selection.md) | Alegerea nivelurilor de preț adecvate | 15 min |
| 4 | [Application Insights](application-insights.md) | Configurarea monitorizării | 20 min |
| 5 | [Modele de coordonare](coordination-patterns.md) | Proiectarea avansată a orchestrării multi-agent | 60–75 min |

---

## 🚀 Pornire rapidă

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

## ☑️ Listă de verificare înainte de implementare

### Înainte de `azd provision`

- [ ] Cota pentru regiune a fost verificată
- [ ] SKU-urile au fost selectate corespunzător
- [ ] Estimarea costurilor a fost analizată
- [ ] Convenția de denumire este consecventă
- [ ] Securitatea/RBAC este configurat

### Înainte de `azd deploy`

- [ ] Variabilele de mediu sunt setate
- [ ] Secretele sunt în Key Vault
- [ ] Șirurile de conexiune au fost verificate
- [ ] Verificările de stare sunt configurate

---

## 💰 Ghid de selectare a SKU-urilor

| Tip de sarcină de lucru | Dezvoltare | Producție |
|----------|-------------|------------|
| Container Apps | Pe bază de consum | Pe bază de consum sau profil de lucru dedicat, în funcție de sarcina măsurată |
| App Service | B1/B2 | P1v3+ |
| Modele Azure OpenAI | Tip de implementare acceptat, cu plata în funcție de utilizare | Plată în funcție de utilizare sau capacitate de transfer asigurată; modelul/depinde de regiune |
| AI Search | Gratuit/Basic, în limitele stabilite | Nivel Basic sau Standard dimensionat în funcție de index, replici și volumul de interogări |

---

## 🔗 Navigare

| Direcție | Capitol |
|-----------|---------|
| **Anterior** | [Capitolul 5: Multi-agent](../chapter-05-multi-agent/README.md) |
| **Următorul** | [Capitolul 7: Depanare](../chapter-07-troubleshooting/README.md) |

---

## 📖 Resurse conexe

- [Ghid de configurare](../chapter-03-configuration/configuration.md)
- [Ghid de implementare](../chapter-04-infrastructure/deployment-guide.md)
- [Probleme frecvente](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->