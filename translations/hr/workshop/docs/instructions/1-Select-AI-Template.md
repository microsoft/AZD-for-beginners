# 1. Odaberite predložak

> [!TIP]
> **Do kraja ovog modula moći ćete:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. Analogija s gradnjom

Izgradnja moderne poslovne aplikacije spremne za upotrebu umjetne inteligencije _od nule_ može biti zastrašujuća. Pomalo je nalik samostalnoj gradnji nove kuće, ciglu po ciglu. Da, može se! Ali to nije najučinkovitiji način za postizanje željenog rezultata! 

Umjesto toga često počinjemo s postojećim _nacrtom_, i radimo s arhitektom kako bismo ga prilagodili svojim osobnim zahtjevima. Upravo takav pristup trebamo primijeniti pri izradi inteligentnih aplikacija. Najprije pronađite dobru arhitekturu koja odgovara vašem problemu. Zatim radite s arhitektom rješenja kako biste prilagodili i razvili rješenje za svoj konkretni scenarij.

No gdje možemo pronaći te nacrte? I kako pronaći arhitekta koji će nas naučiti kako sami prilagoditi i implementirati te nacrte? U ovoj radionici odgovaramo na ta pitanja predstavljajući vam tri tehnologije:

1. [Azure Developer CLI](https://aka.ms/azd) - alat otvorenog koda koji ubrzava put razvojnih inženjera od lokalnog razvoja (izrade) do implementacije u oblaku (isporuke).
1. [Microsoft Foundry Templates](https://ai.azure.com/templates) - standardizirana spremišta otvorenog koda koja sadrže ogledni kod, infrastrukturu i konfiguracijske datoteke za implementaciju arhitekture AI rješenja.
1. [GitHub Copilot Agent Mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) - agent za kodiranje utemeljen na znanju o Azureu, koji nas može prirodnim jezikom voditi kroz pregled baze koda i njezine izmjene.

Sada se pomoću ovih alata možemo _upoznati s_ odgovarajućim predloškom, _implementirati_ ga kako bismo provjerili radi li, a zatim ga _prilagoditi_ svojim konkretnim scenarijima. Krenimo i naučimo kako to funkcionira.


---

## 2. Azure Developer CLI

Alat [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (odnosno `azd`) alat otvorenog koda za naredbeni redak koji može ubrzati vaš put od koda do oblaka pomoću skupa naredbi prilagođenih razvojnim inženjerima, koje dosljedno funkcioniraju u vašem IDE-u, okruženjima za razvoj (i) i kontinuiranu integraciju/i kontinuiranu isporuku (i DevOps) okruženjima.

Pomoću alata `azd`, vaš put implementacije može biti jednostavan kao:

- `azd init` - Inicijalizira novi AI projekt iz postojećeg AZD predloška.
- `azd up` - Omogućuje infrastrukturu i implementira aplikaciju u jednom koraku.
- `azd monitor` - Pruža praćenje i dijagnostiku implementirane aplikacije u stvarnom vremenu.
- `azd pipeline config` - Postavlja CI/CD kanale za automatizaciju implementacije na Azure.

**🎯 | VJEŽBA**: <br/> Istražite `azd` alat za naredbeni redak u trenutačnom okruženju radionice. To može biti GitHub Codespaces, razvojni spremnik ili lokalni klon s instaliranim preduvjetima. Najprije upišite ovu naredbu da biste vidjeli što alat može učiniti:

```bash title="" linenums="0"
azd help
```

![Tok](../../../../../translated_images/hr/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. AZD predložak

Kako bi `azd` to postigao, mora znati koju infrastrukturu omogućiti, koje postavke konfiguracije primijeniti i koju aplikaciju implementirati. Tu na scenu stupaju [AZD predlošci](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp) . 

AZD predlošci spremišta su otvorenog koda koja objedinjuju ogledni kod te datoteke infrastrukture i konfiguracije potrebne za implementaciju arhitekture rješenja.
Primjenom pristupa _infrastrukture kao koda_ ((IaC)) omogućuju upravljanje definicijama resursa predloška i postavkama konfiguracije pomoću sustava za kontrolu verzija (baš kao i izvornim kodom aplikacije) — čime se stvaraju ponovljivi i dosljedni tijekovi rada za korisnike tog projekta.

Pri izradi ili ponovnoj upotrebi AZD predloška za _svoj_ scenarij razmotrite sljedeća pitanja:

1. Što izrađujete? → Postoji li predložak s početnim kodom za taj scenarij?
1. Kako je osmišljena arhitektura vašeg rješenja? → Postoji li predložak s potrebnim resursima?
1. Kako se implementira vaše rješenje? → Razmislite o `azd deploy` predobradi i/naknadnoj obradi!
1. Kako ga možete dodatno optimizirati? → Razmislite o ugrađenom praćenju i cjevovodima za automatizaciju!

**🎯 | VJEŽBA**: <br/> 
Posjetite [Awesome AZD](https://azure.github.io/awesome-azd/) galeriju i upotrijebite filtre za istraživanje više od 250 dostupnih predložaka. Pokušajte pronaći onaj koji odgovara vašim _zahtjevima_ za scenarij.

![Kod](../../../../../translated_images/hr/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. Predlošci za AI aplikacije

Za aplikacije koje pokreće AI, Microsoft nudi specijalizirane predloške koji sadrže **Microsoft Foundry** i **Foundry Agents**. Ti predlošci ubrzavaju izradu inteligentnih aplikacija spremnih za produkciju.

### Predlošci za Microsoft Foundry i Foundry Agents

U nastavku odaberite predložak za implementaciju. Svaki je predložak dostupan u galeriji [Awesome AZD](https://azure.github.io/awesome-azd/) i može se inicijalizirati jednom naredbom.

| Predložak | Opis | Naredba za implementaciju |
|----------|-------------|----------------|
| **[AI čavrljanje s RAG-om](https://github.com/Azure-Samples/azure-search-openai-demo)** | Aplikacija za čavrljanje utemeljena na pretraživanju | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[Započnite s AI agentima](https://github.com/Azure-Samples/get-started-with-ai-agents)** | Aplikacija za čavrljanje koju pokreću agenti; upotrebljava se tijekom cijele ove radionice | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[Započnite s AI čavrljanjem](https://github.com/Azure-Samples/get-started-with-ai-chat)** | Početna aplikacija za AI čavrljanje | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

Ovo su alternative: inicijalizirajte **jedan** predložak u vlastitom praznom direktoriju. Završni `.` odabire taj direktorij; ako ga izostavite u trenutačnim verzijama AZD-a, stvorit će se poddirektorij nazvan prema predlošku. Inicijalizacijom se preuzima projekt; `azd up` pokreće naplatu implementacije nakon što pregledate preduvjete, resurse, podržane regije i kvotu.

### Brzi početak

1. **Pregledajte predloške**: Posjetite [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) i filtrirajte prema `AI`, `Agents`, ili `Microsoft Foundry`
2. **Odaberite predložak**: Odaberite onaj koji odgovara vašem slučaju upotrebe
3. **Inicijalizirajte**: Pokrenite naredbu `azd init` za odabrani predložak
4. **Implementirajte**: Pokrenite `azd up` da biste omogućili resurse i implementirali rješenje

**🎯 | VJEŽBA**: <br/>
Odaberite jedan od predložaka iznad koji odgovara vašem scenariju:

- **Nastavljate li ovu radionicu?** → Odaberite **Započnite s AI agentima**
- **Izrađujete li čavrljanje utemeljeno na pretraživanju?** → Istražite **AI čavrljanje s RAG-om** zasebno
- **Trebate li drukčiju arhitekturu?** → Pretražite galeriju i provjerite stvarno spremište, status implementacije i preduvjete

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **Istražite dodatne predloške**
> Galerija [Awesome AZD](https://azure.github.io/awesome-azd/) sadrži više od 250 predložaka. Upotrijebite filtre da biste pronašli predloške koji odgovaraju vašim konkretnim zahtjevima za jezik, okvir i usluge Azure.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->