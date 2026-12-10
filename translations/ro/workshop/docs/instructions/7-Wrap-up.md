# 7. Recapitulare și pașii următori

> [!TIP]
> **IDEILE PRINCIPALE DE REȚINUT SUNT**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. Ce ați realizat

Felicitări! În acest atelier, ați reușit să:

| Modul | Realizare |
|:---|:---|
| **Modulul 1** | Ați descoperit Azure Developer CLI și ați ales un șablon AI |
| **Modulul 2** | Ați implementat și validat o soluție completă cu agenți AI |
| **Modulul 3** | Ați analizat structura șablonului pentru a-i înțelege arhitectura |
| **Modulul 4** | Ați explorat configurația `azure.yaml` și cârligele ciclului de viață |
| **Modulul 5** | Ați adaptat șablonul pentru propriul scenariu |
| **Modulul 6** | Ați eliminat în siguranță infrastructura și ați gestionat resursele |

---

## 2. Concepte-cheie însușite

### Azure Developer CLI (azd)
- `azd init` - Inițializați proiecte din șabloane
- `azd up` - Furnizați resursele și implementați cu o singură comandă
- `azd env` - Gestionați variabilele de mediu
- `azd down` - Curățați resursele în siguranță

### Structura șabloanelor AZD
- `azure.yaml` - Configurare și cârlige de implementare
- `infra/` - Infrastructură ca cod cu Bicep
- `src/` - Codul sursă al aplicației
- `scripts/` - Scripturi de automatizare și configurare

### Capacitățile Microsoft Foundry
- Serviciul AI Agent pentru asistenți inteligenți
- File Search și Azure AI Search pentru regăsirea informațiilor
- Urmărire, monitorizare și evaluare încorporate
- Red teaming pentru validarea siguranței AI

---

## 3. Continuați-vă parcursul de învățare

### Pașii următori recomandați

| Parcurs | Resursă | Durată |
|:---|:---|:---|
| **Curs complet** | [Programa AZD pentru începători](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | În ritm propriu |
| **Încercați un alt șablon** | [Șabloane Microsoft Foundry](https://ai.azure.com/templates) | 1-2 ore |
| **Aprofundare** | [Documentația Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | Continuu |
| **Comunitate** | [Discord Azure](https://aka.ms/foundry/discord) | Alăturați-vă astăzi! |

### Șabloane sugerate pentru a le încerca în continuare

1. **[Începeți cu AI Chat](https://github.com/Azure-Samples/get-started-with-ai-chat)** - Chat de bază cu datele dvs.
2. **[Demonstrație Azure Search OpenAI](https://github.com/Azure-Samples/azure-search-openai-demo)** - Modele RAG avansate
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - Scenarii pentru comerțul cu amănuntul la nivel de întreprindere

---

## 4. Provocarea atelierului

Sunteți gata să vă testați abilitățile? Încercați aceste provocări:

| Provocare | Descriere | Dificultate |
|:---|:---|:---|
| **1. Scenariu cu mai mulți agenți** | Implementați și adaptați pentru o altă industrie (de exemplu, sănătate, finanțe) | ⭐⭐ |
| **2. Bază de cunoștințe personalizată** | Adăugați propriile fișiere de date și creați un index de căutare personalizat | ⭐⭐⭐ |
| **3. Implementare în producție** | Configurați CI/CD cu GitHub Actions folosind `azd pipeline config` | ⭐⭐⭐⭐ |

---

## 5. Împărtășiți-vă feedbackul

Feedbackul dvs. ne ajută să îmbunătățim acest atelier!

- **Probleme GitHub**: [Trimiteți feedback](https://github.com/microsoft/azd-for-beginners/issues) - adăugați eticheta `Workshop`
- **Discord**: Alăturați-vă [Discordului Microsoft Foundry](https://aka.ms/foundry/discord) - postați în `#get-help`
- **Contribuții**: Ajutați la îmbunătățirea atelierului trimițând pull requesturi!

---

## Vă mulțumim! 🎉

Vă mulțumim că ați finalizat Atelierul AZD pentru dezvoltatorii AI. Sperăm că această experiență v-a oferit abilitățile și încrederea necesare pentru a crea și implementa aplicații AI pe Azure.

**Continuați să construiți, să învățați și bine ați venit în comunitatea dezvoltatorilor Azure AI!**

---

| | |
|:---|:---|
| **📚 Pagina principală a cursului** | [AZD pentru începători](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 Documentație** | [Documentația Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ Șabloane AI** | [Șabloane Microsoft Foundry](https://ai.azure.com/templates) |
| **💬 Comunitate** | [Discord Azure](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->