# Capitolul 8: Modele pentru producție și companii

**📚 Curs**: [AZD pentru începători](../../README.md) | **⏱️ Durată**: 2–3 ore | **⭐ Complexitate**: Avansat

---

## Prezentare generală

Acest capitol prezintă modele de implementare pregătite pentru mediul enterprise, consolidarea securității, monitorizarea și optimizarea costurilor pentru sarcinile de lucru AI de producție.

Acesta este un material de referință arhitecturală, nu un șablon complet, implementabil în producție. Exemplele omit detalii de integrare care trebuie furnizate și testate în propria aplicație; parcurgerea listei de verificare nu certifică faptul că aplicația este pregătită pentru producție.

> **Actualizare Foundry GA (2026-11-09):** Utilizați `azd >= 1.37.0` și pachetul disponibil în general `microsoft.foundry` 1.0 pentru fluxul de lucru Foundry; evaluările se instalează separat. Consultați [domeniul de aplicare al versiunii și migrarea](production-ai-practices.md#recent-release-changes-and-fixes) și [exemplul de conductă autentificată](production-ai-practices.md#cicd-pipeline-configuration). Aceasta este o revizuire a documentației, nu o validare a unei implementări live și nici o confirmare generală a disponibilității GA pentru funcționalitățile opționale în versiune preliminară.

> **Dovezi din exemple (2026-12-10):** Consultați [înregistrarea de validare azd 1.40.2](../../examples/VALIDATION.md)
> pentru verificări specifice ale aplicației live și lacunele rămase. Aceste verificări nu
> demonstrează că aplicația este pregătită pentru producție, că este rezilientă sau că modelele prezentate aici au fost implementate.

## Obiective de învățare

După parcurgerea acestui capitol, veți putea:
- Implementa aplicații reziliente în mai multe regiuni
- Implementa modele de securitate pentru mediul enterprise
- Configura monitorizarea cuprinzătoare
- Optimiza costurile la scară
- Configura conducte CI/CD cu AZD

---

## 📚 Lecții

| # | Lecție | Descriere | Durată |
|---|--------|-------------|------|
| 1 | [Practici AI pentru producție](production-ai-practices.md) | Modele de implementare pentru mediul enterprise | 90 min |

---

## 🚀 Listă de verificare pentru producție

- [ ] Implementare în mai multe regiuni pentru reziliență
- [ ] Identitate gestionată pentru autentificare (fără chei)
- [ ] Application Insights pentru monitorizare
- [ ] Bugete și alerte de cost configurate
- [ ] Scanarea de securitate activată
- [ ] CI/Integrarea conductelor CD
- [ ] Plan de recuperare în caz de dezastru

---

## 🏗️ Modele arhitecturale

### Modelul 1: AI cu microservicii

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### Modelul 2: AI bazată pe evenimente

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 Cele mai bune practici de securitate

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

## 💰 Optimizarea costurilor

| Strategie | Constrângere principală |
|----------|---------|
| Scalare la zero (Container Apps) | Necesită un declanșator adecvat; celelalte servicii continuă să genereze costuri |
| Utilizați nivelurile cu plata în funcție de consum pentru dezvoltare | Comparați prețurile serviciilor selectate și sarcina de lucru |
| Scalare programată | Scalare prin infrastructură acceptată/automatizare |
| Rezervări/capacitate alocată | Numai dacă sunt acceptate; angajamentele pot crește costurile de inactivitate |

Utilizați [modelul complet de resursă pentru buget](production-ai-practices.md#2-cost-monitoring-and-budgets) cu o dată de început validă, un domeniu de facturare, destinatari și permisiuni. Un buget trimite alerte; nu limitează cheltuielile. Economiile depind de utilizarea măsurată și nu sunt garantate ca procent.

---

## 📊 Configurarea monitorizării

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 Navigare

| Direcție | Capitol |
|-----------|---------|
| **Anterior** | [Capitolul 7: Depanare](../chapter-07-troubleshooting/README.md) |
| **Curs finalizat** | [Pagina principală a cursului](../../README.md) |

---

## 📖 Resurse conexe

- [Ghidul agenților AI](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [Soluții multi-agent](../chapter-05-multi-agent/README.md)
- [Exemplu de microservicii](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->