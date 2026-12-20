# Capitolul 4: Infrastructură ca cod și implementare

**📚 Curs**: [AZD pentru începători](../../README.md) | **⏱️ Durată**: 2–3 ore de lectură; alocați timp suplimentar pentru exercițiile de implementare | **⭐ Complexitate**: Intermediar

---

## Prezentare generală

Acest capitol prezintă modele de infrastructură ca cod (IaC) cu șabloane Bicep, furnizarea resurselor și strategii de implementare folosind Azure Developer CLI.

> **Domeniul revizuirii:** Comenzile din capitol au fost verificate în raport cu `azd 1.37.2` în noiembrie.
> Validarea separată a [exemplului din decembrie](../../examples/VALIDATION.md) folosește
> `azd 1.40.2` și include verificări selectate în Azure live, nu fiecare fragment de lecție.

## Obiective de învățare

După parcurgerea acestui capitol, veți putea:
- Să înțelegeți structura și sintaxa șabloanelor Bicep
- Să furnizați resurse Azure cu `azd provision`
- Să implementați aplicații cu `azd deploy`
- Să implementați strategii de implementare blue-green și rolling

---

## 📚 Lecții

| # | Lecție | Descriere | Durată |
|---|--------|-------------|------|
| 1 | [Furnizarea resurselor](provisioning.md) | Gestionarea resurselor Azure cu AZD | 45 min |
| 2 | [Ghid de implementare](deployment-guide.md) | Strategii de implementare a aplicațiilor | 45 min |
| 3 | [Crearea propriului șablon](custom-templates.md) | Creați și publicați șabloane azd reutilizabile | 30 min |

---

## 🚀 Pornire rapidă

Din directorul rădăcină al depozitului, folosiți exemplul Flask întreținut, cu Docker pornit.
Previzualizați mai întâi, apoi furnizați resursele și implementați doar în mediul de învățare ales.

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

Alternativ, `azd up` combină furnizarea resurselor și implementarea; nu îl rulați ca
pas suplimentar obligatoriu. După verificare, analizați `azd down` și confirmați
eliminarea resurselor din mediul selectat.

---

## 📁 Structura proiectului AZD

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

## 🔧 Comenzi esențiale

| Comandă | Descriere |
|---------|-------------|
| `azd init` | Inițializați proiectul |
| `azd provision` | Creați resurse Azure |
| `azd deploy` | Implementați codul aplicației |
| `azd up` | furnizare + implementare |
| `azd down` | Examinați și ștergeți resursele gestionate ale mediului selectat |

---

## 🔗 Navigare

| Direcție | Capitol |
|-----------|---------|
| **Anterior** | [Capitolul 3: Configurare](../chapter-03-configuration/README.md) |
| **Următorul** | [Capitolul 5: Soluții multi-agent](../chapter-05-multi-agent/README.md) |

---

## 📖 Resurse conexe

- [Verificări înainte de implementare](../chapter-06-pre-deployment/README.md)
- [Exemple de aplicații containerizate](../../examples/container-app/README.md)
- [Exemplu de aplicație cu bază de date](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->