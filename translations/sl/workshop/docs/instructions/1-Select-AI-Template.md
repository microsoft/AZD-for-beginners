# 1. Izberite predlogo

> [!TIP]
> **Ob koncu tega modula boste znali:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. Primerjava z gradnjo

Gradnja sodobne poslovne aplikacije z umetno inteligenco, pripravljene za podjetja _od začetka_ je lahko zastrašujoča. Malo spominja na to, da bi sami gradili nov dom, opeko za opeko. Da, to je mogoče! Vendar to ni najučinkovitejši način za dosego želenega rezultata! 

Namesto tega pogosto začnemo z obstoječim _načrtom_, in sodelujemo z arhitektom, da ga prilagodimo svojim zahtevam. Prav tak pristop je treba uporabiti pri gradnji inteligentnih aplikacij. Najprej poiščite dobro arhitekturo, ki ustreza vašemu problemskemu področju. Nato sodelujte z arhitektom rešitev, da rešitev prilagodite in razvijete za svoj konkretni scenarij.

Kje pa lahko najdemo te načrte? In kako najdemo arhitekta, ki nas je pripravljen naučiti, kako te načrte prilagoditi in uvesti sami? V tej delavnici bomo odgovorili na ta vprašanja in vam predstavili tri tehnologije:

1. [Azure Developer CLI](https://aka.ms/azd) — odprtokodno orodje, ki pospeši pot razvijalca od lokalnega razvoja (izdelave) do uvedbe v oblak (objave).
1. [Microsoft Foundry Templates](https://ai.azure.com/templates) — standardizirani odprtokodni repozitoriji, ki vsebujejo vzorčno kodo, infrastrukturo in konfiguracijske datoteke za uvedbo arhitekture rešitve z umetno inteligenco.
1. [GitHub Copilot Agent Mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) — kodirni agent, ki temelji na znanju o Azure in nam lahko z uporabo naravnega jezika pomaga pri raziskovanju kodne zbirke in spreminjanju kode.

S temi orodji lahko zdaj _odkrijemo_ ustrezno predlogo, _jo uvedemo,_ da preverimo, ali deluje, in jo _prilagodimo_ svojemu konkretnemu scenariju. Poglobimo se in spoznajmo, kako delujejo.


---

## 2. Azure Developer CLI

Orodje [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (ali `azd`) je odprtokodno orodje ukazne vrstice, ki lahko pospeši vašo pot od kode do oblaka z naborom razvijalcem prijaznih ukazov, ki dosledno delujejo v različnih okoljih, kot so IDE, razvojna (okolja za) in CI/CD (DevOps) okolja.

Z `azd`, je lahko vaša pot uvajanja tako preprosta kot:

- `azd init` — inicializira nov projekt z umetno inteligenco iz obstoječe predloge AZD.
- `azd up` — v enem koraku pripravi infrastrukturo in uvede aplikacijo.
- `azd monitor` — omogoči spremljanje in diagnostiko uvedene aplikacije v realnem času.
- `azd pipeline config` — nastavi cevovode CI/CD za avtomatizacijo uvajanja v Azure.

**🎯 | VAJA**: <br/> Raziščite `azd` orodje ukazne vrstice v trenutnem okolju delavnice. To je lahko GitHub Codespaces, razvojni vsebnik ali lokalni klon z nameščenimi predpogoji. Za začetek vnesite ta ukaz in si oglejte, kaj orodje omogoča:

```bash title="" linenums="0"
azd help
```

![Potek](../../../../../translated_images/sl/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. Predloga AZD

Da bi `azd` to dosegel, mora poznati infrastrukturo, ki jo je treba pripraviti, nastavitve konfiguracije, ki jih je treba uveljaviti, in aplikacijo, ki jo je treba uvesti. Tu pridejo prav [predloge AZD](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp) . 

Predloge AZD so odprtokodni repozitoriji, ki združujejo vzorčno kodo z infrastrukturnimi in konfiguracijskimi datotekami, potrebnimi za uvedbo arhitekture rešitve.
Z uporabo pristopa _infrastrukture kot kode_ (IaC) je mogoče definicije virov predloge in nastavitve konfiguracije upravljati z nadzorom različic, (tako kot izvorno kodo aplikacije) — s tem se ustvarijo ponovljivi in dosledni poteki dela za vse uporabnike projekta.

Ko ustvarjate predlogo AZD ali jo ponovno uporabite za _svoj_ scenarij, razmislite o naslednjih vprašanjih:

1. Kaj gradite? → Ali obstaja predloga z začetno kodo za ta scenarij?
1. Kako je zasnovana vaša rešitev? → Ali obstaja predloga z zahtevanimi viri?
1. Kako je uvedena vaša rešitev? → Razmislite `azd deploy` o pred-/in poprocesnih kavljih!
1. Kako jo lahko še izboljšate? → Razmislite o vgrajenem spremljanju in cevovodih za avtomatizacijo!

**🎯 | VAJA**: <br/> 
Obiščite [Awesome AZD](https://azure.github.io/awesome-azd/) galerijo in uporabite filtre za raziskovanje več kot 250 trenutno razpoložljivih predlog. Preverite, ali lahko najdete takšno, ki ustreza _vašim_ zahtevam scenarija.

![Koda](../../../../../translated_images/sl/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. Predloge aplikacij z umetno inteligenco

Za aplikacije, ki jih poganja umetna inteligenca, Microsoft ponuja specializirane predloge, ki vključujejo **Microsoft Foundry** in **Foundry Agents**. Te predloge pospešijo gradnjo inteligentnih aplikacij, pripravljenih za produkcijsko okolje.

### Predloge Microsoft Foundry in Foundry Agents

Izberite predlogo za uvedbo spodaj. Vsaka predloga je na voljo v galeriji [Awesome AZD](https://azure.github.io/awesome-azd/) in jo je mogoče inicializirati z enim samim ukazom.

| Predloga | Opis | Ukaz za uvedbo |
|----------|-------------|----------------|
| **[AI Chat with RAG](https://github.com/Azure-Samples/azure-search-openai-demo)** | Klepetalna aplikacija, ki uporablja iskanje kot podlago | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[Get Started with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents)** | Klepetalna aplikacija, ki uporablja agente; uporabljena v tej delavnici | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[Get Started with AI Chat](https://github.com/Azure-Samples/get-started-with-ai-chat)** | Začetna klepetalna aplikacija z umetno inteligenco | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

To so alternative: inicializirajte **eno** predlogo v njenem praznem imeniku. Dodatek `.` izbere ta imenik; če ga v trenutnih različicah AZD izpustite, se ustvari podimenik z imenom predloge. Inicializacija prenese projekt; `azd up` izvede uvedbo, ki se zaračuna, potem ko pregledate predpogoje, vire, podporo za regijo in kvoto.

### Hitri začetek

1. **Prebrskajte predloge**: Obiščite [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) in filtrirajte po `AI`, `Agents`ali `Microsoft Foundry`
2. **Izberite predlogo**: Izberite predlogo, ki ustreza vašemu primeru uporabe
3. **Inicializirajte**: Zaženite ukaz `azd init` za izbrano predlogo
4. **Uvedite**: Zaženite `azd up` za pripravo virov in uvedbo

**🎯 | VAJA**: <br/>
Glede na svoj scenarij izberite eno od zgornjih predlog:

- **Če nadaljujete to delavnico?** → Izberite **Get Started with AI Agents**
- **Če gradite klepetalno aplikacijo, ki uporablja iskanje kot podlago?** → Raziščite **AI Chat with RAG** ločeno
- **Potrebujete drugačno arhitekturo?** → Preiščite galerijo ter preverite dejanski repozitorij, stanje izvedbe in predpogoje

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **Raziščite več predlog**
> V [galeriji Awesome AZD](https://azure.github.io/awesome-azd/) je več kot 250 predlog. Uporabite filtre in poiščite predloge, ki ustrezajo vašim posebnim zahtevam glede jezika, ogrodja in storitev Azure.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->