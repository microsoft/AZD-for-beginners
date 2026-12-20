# Capitolul 1: Fundamente și pornire rapidă

**📚 Curs**: [AZD pentru începători](../../README.md) | **⏱️ Durată**: 75–120 de minute, inclusiv prima implementare; exercițiile suplimentare durează mai mult | **⭐ Complexitate**: Începător

---

## Prezentare generală

Acest capitol prezintă Azure Developer CLI (azd) și conceptele sale fundamentale. Vei învăța conceptele de bază, vei instala instrumentele și vei implementa prima ta aplicație în Azure.

> **Domeniul verificării:** Comenzile din capitol au fost verificate folosind `azd 1.37.2` în noiembrie.
> Validarea separată [a exemplelor din decembrie](../../examples/VALIDATION.md) utilizează
> `azd 1.40.2` și include verificări selectate, efectuate în direct în Azure, nu fiecare fragment de lecție.

## Obiective de învățare

După parcurgerea acestui capitol, vei putea să:
- Înțelegi ce este Azure Developer CLI și prin ce diferă de Azure CLI
- Instalezi și configurezi AZD pe platforma ta
- Implementezi prima ta aplicație în Azure cu `azd up`
- Cureți resursele cu `azd down`

---

## 📚 Lecții

| # | Lecție | Descriere | Durată |
|---|--------|-------------|------|
| 1 | [Noțiuni de bază despre AZD](azd-basics.md) | Concepte de bază, terminologie și structura proiectului | 15 min |
| 2 | [Instalare și configurare](installation.md) | Ghiduri de instalare specifice platformei | 10 min |
| 3 | [Primul tău proiect](first-project.md) | Exercițiu practic: implementează o aplicație web în Azure | 20 min |
| 4 | [Folosește-ți propria aplicație](bring-your-own-app.md) | Adaugă azd la un proiect existent pe care îl ai deja | 15 min |
| 5 | [Dev Containers și Codespaces](dev-containers.md) | Medii azd reproductibile cu dev containers | 15 min |

---

## ✅ Începe aici: validează-ți configurarea

Înainte de a începe, confirmă că mașina ta locală este pregătită pentru șablonul din capitolul 1:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Dacă scriptul raportează că lipsesc instrumente, instalează-le mai întâi, apoi continuă capitolul.

---

## 🚀 Pornire rapidă

Execută aceste comenzi Bash din rădăcina depozitului, cu Docker pornit. Folosește
exemplul Flask local, întreținut; șabloanele todo mai vechi sunt arhivate.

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

Răspunsul de sănătate așteptat: HTTP 200 cu `"status": "healthy"`. Urmează
[ghidul exemplului](../../../../examples/container-app/simple-flask-api) pentru verificările CRUD.
Confirmă eliminarea resurselor din Azure; nu folosi force sau purge ca opțiune implicită.

---

## ✅ Criterii de succes

După parcurgerea acestui capitol, ar trebui să poți:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 Navigare

| Direcție | Capitol |
|-----------|---------|
| **Următorul** | [Capitolul 2: Dezvoltare bazată pe AI](../chapter-02-ai-development/README.md) |
| **Sari la** | [Capitolul 3: Configurare](../chapter-03-configuration/README.md) |

---

## 📖 Resurse conexe

- [Fișă de referință pentru comenzi](../../resources/cheat-sheet.md)
- [Întrebări frecvente](../../resources/faq.md)
- [Glosar](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->