# 1. Pasirinkite šabloną

> [!TIP]
> **Baigę šį modulį, galėsite:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. Statybininko analogija

Sukurti modernią, įmonėms paruoštą DI programą _nuo nulio_ gali būti nelengva. Tai šiek tiek primena naujų namų statymą savo jėgomis, plyta po plytos. Taip, tai įmanoma! Tačiau tai nėra veiksmingiausias būdas pasiekti norimą rezultatą!

Vietoj to dažnai pradedame nuo esamo _projektinio plano_ ir kartu su architektu pritaikome jį savo poreikiams. Būtent taip reikėtų elgtis kuriant išmaniąsias programas. Pirmiausia raskite tinkamą projektavimo architektūrą, atitinkančią jūsų problemos sritį. Tada kartu su sprendimo architektu pritaikykite ir kurkite sprendimą konkrečiam savo scenarijui.

Tačiau kur rasti šiuos projektinius planus? Ir kaip rasti architektą, kuris norėtų išmokyti mus savarankiškai pritaikyti ir diegti šiuos planus? Šiame seminare atsakysime į šiuos klausimus ir supažindinsime jus su trimis technologijomis:

1. [Azure Developer CLI](https://aka.ms/azd) – atvirojo kodo įrankis, paspartinantis kūrėjo kelią nuo vietinio kūrimo (build) iki diegimo debesyje (ship).
1. [Microsoft Foundry Templates](https://ai.azure.com/templates) – standartizuotos atvirojo kodo saugyklos, kuriose yra pavyzdinis kodas, infrastruktūra ir konfigūracijos failai DI sprendimo architektūrai diegti.
1. [GitHub Copilot Agent Mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) – Azure žiniomis pagrįstas programavimo agentas, padedantis naršyti kodų bazę ir atlikti pakeitimus naudojant natūralią kalbą.

Turėdami šiuos įrankius galime _rasti_ tinkamą šabloną, jį _įdiegti_ ir patikrinti, ar jis veikia, o tada _pritaikyti_ konkretiems savo scenarijams. Pradėkime ir sužinokime, kaip visa tai veikia.


---

## 2. Azure Developer CLI

[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (arba `azd`) yra atvirojo kodo komandų eilutės įrankis, galintis paspartinti jūsų kelionę nuo kodo iki debesies naudojant kūrėjams pritaikytų komandų rinkinį, kuris vienodai veikia jūsų IDE (kūrimo) ir CI/CD (devops) aplinkose.

Naudojant `azd`, diegimo procesas gali būti toks paprastas:

- `azd init` – inicijuoja naują DI projektą pagal esamą AZD šabloną.
- `azd up` – parengia infrastruktūrą ir vienu veiksmu įdiegia jūsų programą.
- `azd monitor` – suteikia galimybę stebėti įdiegtą programą realiuoju laiku ir gauti diagnostikos duomenis.
- `azd pipeline config` – nustato CI/CD konvejerius, kad būtų automatizuotas diegimas į Azure.

**🎯 | PRAKTINĖ UŽDUOTIS**: <br/> Dabar susipažinkite su įrankiu `azd` komandų eilutėje savo dabartinėje seminaro aplinkoje. Tai gali būti GitHub Codespaces, kūrimo konteineris arba vietinis klonas su įdiegtomis būtinomis priklausomybėmis. Pradėkite įvesdami šią komandą, kad pamatytumėte, ką įrankis gali atlikti:

```bash title="" linenums="0"
azd help
```

![Srautas](../../../../../translated_images/lt/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. AZD šablonas

Kad `azd` galėtų tai atlikti, jam reikia žinoti, kokią infrastruktūrą parengti, kokius konfigūracijos parametrus taikyti ir kokią programą įdiegti. Čia praverčia [AZD šablonai](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp).

AZD šablonai yra atvirojo kodo saugyklos, kuriose pavyzdinis kodas sujungtas su infrastruktūros ir konfigūracijos failais, reikalingais sprendimo architektūrai įdiegti.
Taikant _infrastruktūros kaip kodo_ (IaC) metodą, šablonų išteklių apibrėžtis ir konfigūracijos parametrus galima valdyti versijomis (kaip ir programos šaltinio kodą) – taip visiems projekto naudotojams sukuriamos pakartotinai naudojamos ir nuoseklios darbo eigos.

Kurdami arba pakartotinai naudodami AZD šabloną _savo_ scenarijui, apsvarstykite šiuos klausimus:

1. Ką kuriate? → Ar yra šablonas, kuriame pateiktas pradinio kodo pagrindas šiam scenarijui?
1. Kaip suprojektuotas jūsų sprendimas? → Ar yra šablonas su reikiamais ištekliais?
1. Kaip diegiamas jūsų sprendimas? → Pagalvokite apie `azd deploy` su išankstinio ir paskesnio apdorojimo kabliais!
1. Kaip galėtumėte jį dar labiau optimizuoti? → Pagalvokite apie integruotą stebėseną ir automatizavimo konvejerius!

**🎯 | PRAKTINĖ UŽDUOTIS**: <br/> 
Apsilankykite [Awesome AZD](https://azure.github.io/awesome-azd/) galerijoje ir naudodami filtrus peržiūrėkite daugiau nei 250 šiuo metu prieinamų šablonų. Pabandykite rasti tokį, kuris atitinka _jūsų_ scenarijaus reikalavimus.

![Kodas](../../../../../translated_images/lt/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. DI programų šablonai

DI pagrįstoms programoms „Microsoft“ teikia specializuotus šablonus, kuriuose naudojami **Microsoft Foundry** ir **Foundry Agents**. Šie šablonai paspartina išmaniųjų, gamybai paruoštų programų kūrimą.

### Microsoft Foundry ir Foundry Agents šablonai

Pasirinkite toliau pateiktą šabloną, kurį norite įdiegti. Kiekvieną šabloną galima rasti [Awesome AZD](https://azure.github.io/awesome-azd/) galerijoje ir inicijuoti viena komanda.

| Šablonas | Aprašas | Diegimo komanda |
|----------|-------------|----------------|
| **[DI pokalbis su RAG](https://github.com/Azure-Samples/azure-search-openai-demo)** | Paieška pagrįsta pokalbių programa | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[Pradėkite naudoti DI agentus](https://github.com/Azure-Samples/get-started-with-ai-agents)** | Agentais pagrįsta pokalbių programa; naudojama visame šiame seminare | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[Pradėkite naudoti DI pokalbius](https://github.com/Azure-Samples/get-started-with-ai-chat)** | Pradinė DI pokalbių programa | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

Tai alternatyvos: inicijuokite **vieną** šabloną atskirame tuščiame kataloge. Pabaigoje nurodžius `.` pasirenkamas tas katalogas; naujesnėse AZD versijose jo nenurodžius sukuriamas šablono pavadinimu pavadintas pakatalogis. Inicijavus atsisiunčiamas projektas; `azd up` atlieka mokamą diegimą, kurį vykdykite tik peržiūrėję būtinąsias sąlygas, išteklius, regionų palaikymą ir kvotas.

### Greitoji pradžia

1. **Peržiūrėkite šablonus**: apsilankykite [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) ir filtruokite pagal `AI`, `Agents` arba `Microsoft Foundry`
2. **Pasirinkite šabloną**: pasirinkite tokį, kuris atitinka jūsų naudojimo scenarijų
3. **Inicijuokite**: pasirinktam šablonui paleiskite komandą `azd init`
4. **Įdiekite**: paleiskite `azd up`, kad parengtumėte infrastruktūrą ir įdiegtumėte programą

**🎯 | PRAKTINĖ UŽDUOTIS**: <br/>
Pasirinkite vieną iš pirmiau pateiktų šablonų pagal savo scenarijų:

- **Tęsiate šį seminarą?** → pasirinkite **Pradėkite naudoti DI agentus**
- **Kuriate paieška pagrįstą pokalbių programą?** → atskirai išbandykite **DI pokalbį su RAG**
- **Reikia kitos architektūros?** → ieškokite galerijoje ir patikrinkite tikrąją saugyklą, įgyvendinimo būseną ir būtinas sąlygas

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **Peržiūrėkite daugiau šablonų**
> [Awesome AZD galerijoje](https://azure.github.io/awesome-azd/) yra daugiau nei 250 šablonų. Naudokite filtrus, kad rastumėte šablonus, atitinkančius konkrečius jūsų kalbos, sistemos ir Azure paslaugų reikalavimus.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->