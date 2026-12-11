# 1. Malli valimine

> [!TIP]
> **Mooduli lõpuks oskad:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. Ehitaja analoogia

Moodsa ettevõttekõlbliku tehisintellektirakenduse ehitamine _täiesti algusest_ võib tunduda hirmutav. See on natuke nagu oma uue kodu ehitamine üksi, tellis tellise haaval. Jah, seda saab teha! Kuid soovitud lõpptulemuse saavutamiseks pole see kõige tõhusam viis! 

Selle asemel alustame sageli olemasolevast _projektijoonisest_, ja teeme koostööd arhitektiga, et kohandada see oma vajadustele. Täpselt sellist lähenemist tuleks kasutada nutikate rakenduste loomisel. Kõigepealt leia oma probleemivaldkonnale sobiv arhitektuur. Seejärel tee lahendusarhitektiga koostööd, et lahendust oma konkreetse stsenaariumi jaoks kohandada ja arendada.

Aga kust neid projektijooniseid leida? Kuidas leida arhitekt, kes õpetaks meile, kuidas neid projektijooniseid ise kohandada ja juurutada? Selles töötoas vastame neile küsimustele, tutvustades kolme tehnoloogiat:

1. [Azure Developer CLI](https://aka.ms/azd) – avatud lähtekoodiga tööriist, mis kiirendab arendaja teekonda kohalikust arendusest (ehitamiseni) pilve juurutamiseni (tarni).
1. [Microsoft Foundry mallid](https://ai.azure.com/templates) – standardsed avatud lähtekoodiga hoidlad, mis sisaldavad näidiskoodi, taristut ja konfiguratsioonifaile tehisintellektilahenduse arhitektuuri juurutamiseks.
1. [GitHub Copilot Agent Mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) – Azure'i teadmistega varustatud kodeerimisagent, mis aitab meil koodibaasis orienteeruda ja loomulikus keeles muudatusi teha.

Nende tööriistade abil saame nüüd _leida_ sobiva malli, _juurutada_ selle toimivuse kontrollimiseks ja _kohandada_ seda oma konkreetsete stsenaariumide jaoks. Uurime, kuidas need toimivad.


---

## 2. Azure Developer CLI

Tööriist [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (ehk `azd`) on avatud lähtekoodiga käsureatööriist, mis võib kiirendada teekonda koodist pilve, pakkudes arendajasõbralikke käske, mis toimivad ühtmoodi nii sinu IDE (arendus-) kui ka CI-/CD- (DevOpsi) keskkondades.

Selle abil `azd`, võib juurutamine olla nii lihtne:

- `azd init` – lähtestab olemasoleva AZD-malli põhjal uue tehisintellektiprojekti.
- `azd up` – loob taristu ja juurutab rakenduse ühe sammuga.
- `azd monitor` – annab juurutatud rakenduse kohta reaalajas seire- ja diagnostikateavet.
- `azd pipeline config` – seadista CI/CD-konveierid Azure'i juurutamise automatiseerimiseks.

**🎯 | HARJUTUS**: <br/> Uuri `azd` käsureatööriista nüüd oma praeguses töötoa keskkonnas. See võib olla GitHub Codespaces, dev-konteiner või kohalik kloon koos installitud eeltingimustega. Alustuseks sisesta see käsk, et näha, mida tööriist teha suudab:

```bash title="" linenums="0"
azd help
```

![Voog](../../../../../translated_images/et/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. AZD-mall

Selleks, et `azd` seda saavutada, peab tööriist teadma, milline taristu luua, milliseid konfiguratsioonisätteid rakendada ja milline rakendus juurutada. Siin tulevad mängu [AZD-mallid](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp) . 

AZD-mallid on avatud lähtekoodiga hoidlad, mis ühendavad näidiskoodi ning lahenduse arhitektuuri juurutamiseks vajalikud taristu- ja konfiguratsioonifailid.
Kasutades _taristu koodina_ (IaC) lähenemisviisi, võimaldavad need mallide ressursimääratlusi ja konfiguratsioonisätteid versioonihalduses hoida (nagu rakenduse lähtekoodigi) – nii saavad projekti kasutajad kasutada korduvkasutatavaid ja järjepidevaid töövooge.

AZD-malli loomisel või taaskasutamisel oma _stsenaariumi_ jaoks kaalu järgmisi küsimusi:

1. Mida sa lood? → Kas on olemas mall, mis sisaldab selle stsenaariumi alustuskoodi?
1. Kuidas on su lahendus arhitektuurselt üles ehitatud? → Kas on olemas vajalike ressurssidega mall?
1. Kuidas su lahendus juurutatakse? → Mõtle `azd deploy` eel-/ja järeltöötluse konksudele!!
1. Kuidas seda veelgi optimeerida? → Mõtle sisseehitatud seirele ja automatiseerimiskonveieritele!

**🎯 | HARJUTUS**: <br/> 
Külasta [Awesome AZD](https://azure.github.io/awesome-azd/) galeriid ja kasuta filtreid, et uurida praegu saadaolevat enam kui 250 malli. Vaata, kas leiad sellise, mis sobib sinu _stsenaariumi_ nõuetega.

![Kood](../../../../../translated_images/et/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. Tehisintellektirakenduste mallid

Tehisintellektil põhinevate rakenduste jaoks pakub Microsoft spetsiaalseid malle, milles on **Microsoft Foundry** ja **Foundry agendid**. Need mallid kiirendavad nutikate, tootmiskõlblike rakenduste loomist.

### Microsoft Foundry ja Foundry agentide mallid

Vali juurutamiseks allolev mall. Iga mall on saadaval saidil [Awesome AZD](https://azure.github.io/awesome-azd/) ja selle saab lähtestada ühe käsuga.

| Mall | Kirjeldus | Juurutamiskäsk |
|----------|-------------|----------------|
| **[RAG-iga tehisintellektivestlus](https://github.com/Azure-Samples/azure-search-openai-demo)** | Otsinguga täiendatud vestlusrakendus | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[Alusta tehisintellektiagentidega](https://github.com/Azure-Samples/get-started-with-ai-agents)** | Agentidega vestlusrakendus; seda kasutatakse kogu töötoa vältel | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[Alusta tehisintellektivestlusega](https://github.com/Azure-Samples/get-started-with-ai-chat)** | Tehisintellekti vestlusrakenduse algmall | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

Need on alternatiivid: lähtesta **üks** mall omaette tühjas kataloogis. Lõpus olev `.` määrab selle kataloogi; selle ärajätmisel loob AZD praegustes versioonides mallinimelise alamkataloogi. Lähtestamine laadib alla projekti; `azd up` käivitab tasulise juurutuse pärast seda, kui oled eeltingimused, ressursid, regiooni toe ja kvoodi üle vaadanud.

### Kiirstart

1. **Sirvi malle**: Külasta [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) ja filtreeri järgmise järgi `AI`, `Agents`, või `Microsoft Foundry`
2. **Vali mall**: Vali oma kasutusjuhtumiga sobiv mall
3. **Lähtesta**: Käivita `azd init` valitud malli käsk
4. **Juuruta**: Käivita `azd up` taristu loomiseks ja juurutamiseks

**🎯 | HARJUTUS**: <br/>
Vali oma stsenaariumi põhjal üks ülaltoodud mallidest:

- **Töötoaga jätkamiseks?** → Vali **Alusta tehisintellektiagentidega**
- **Otsinguga täiendatud vestluse loomiseks?** → Tutvu malliga **RAG-iga tehisintellektivestlus** eraldi
- **Vajad teistsugust arhitektuuri?** → Otsi galeriist ning kontrolli tegelikku hoidlat, teostuse olekut ja eeltingimusi

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **Tutvu teiste mallidega**
> Saidil [Awesome AZD galerii](https://azure.github.io/awesome-azd/) on üle 250 malli. Kasuta filtreid, et leida malle, mis vastavad sinu konkreetsetele keele, raamistiku ja Azure'i teenuste nõuetele.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->