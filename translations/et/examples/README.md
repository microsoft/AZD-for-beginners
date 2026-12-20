# Näited — ingliskeelne lähtekood ja Azure’i näidised

Need on õppimiseks mõeldud näited, mitte tootmiskasutuseks sertifitseeritud rakendused&#46; Enne käskude
käivitamist lugege iga näite eeltingimusi, piiranguid, kulusid ja puhastamisjuhiseid&#46;
Kontrollige oma tellimuses Azure’i teenuste saadavust ja kvoote&#46;

- [Kursuse avaleht](../README.md)
- [Paigaldamine](../docs/chapter-01-foundation/installation.md)
- [Tõrkeotsing](../docs/chapter-07-troubleshooting/common-issues.md)

## Mis tegelikult kohapeal olemas on

Olemas on **neli rakenduse näidet** ja **üks taristu põhikarkass**:

| Näide | Kohalik teostus | Õppimise fookus | Tase |
|---|---|---|---|
| [Lihtne Flaski API](../../../examples/container-app/simple-flask-api) | Flaski CRUD&#45;API, Dockerfile, Bicep, `azure.yaml` | Konteineri juurutamine, sondid, logid | Algaja |
| [Kahe teenusega mikroteenused](../../../examples/container-app/microservices) | Node&#46;js&#45;i lüüs ja ainult lugemiseks mõeldud Pythoni tooteteenus, Dockerfile’id, Bicep, `azure.yaml` | Sisemine HTTPS&#45;suhtlus, sõltumatu skaleerimine | Kesktase |
| [Andmebaasirakendus](../../../examples/database-app) | Flaski lugemis&#45;API, Azure SQL, App Service, Bicep, `azure.yaml` | SQL&#45;ühendus, lähtestamine, logid | Kesktase |
| [Azure OpenAI vestlus](../../../examples/azure-openai-chat) | Kohalik Pythoni CLI, paroolivaba Foundry konto/projekt/mudeli Bicep, ainult taristu `azure.yaml` | Entra autentimine, v1 Responses, vestluse ajalugu | Kesktase |
| [Jaemüügi taristu](../../../examples/retail-multiagent-arm-template) | ARM&#45;i mall, parameetrid, Bashi juurutusskript; **ainult hello&#45;worldi konteinerid** | Taristu tulevase mitme agendiga rakenduse jaoks | Edasijõudnu |

Jaemüügi [stsenaarium](retail-scenario.md) on **arhitektuuriline kavand**, mitte
täielik mitme agendiga teostus&#46; See ei sisalda jaemüügiagendi koodi, vestluse kasutajaliidest, ruuteri
API&#45;t, otsinguandmete töövoogu, hindamise CLI&#45;d, automaatset tõrkesiiret ega tootmiskeskkonna
karastamist&#46; Need tuleb eraldi kavandada, luua ja testida&#46;

Mikroteenuste [ülevaade](microservices/README.md) viitab käivitatavale
kahe teenuse näitele; see pole eraldi juurutuskataloog&#46;

## Mida on valideeritud

10&#46; detsembri 2026&#46; aasta [valideerimiskirje](VALIDATION.md) loetleb täpsed kontrollid
iga kohaliku rakenduse jaoks, kasutades versiooni azd 1&#46;40&#46;2&#46; Nende hulka kuuluvad tegelikud HTTP&#45;kontrollid,
paroolivabad mudelikutsed, SQL&#45;i püsimälu ja hallatava identiteedi kontrollid ning
teenustevaheline telemeetria seal, kus see on rakendatud&#46; Vestlusrakendus on endiselt
kohalik Azure’it kasutav CLI, mitte hostitud veebirakendus&#46;

Jaemüügi näite puhul on olemas edukad tõendid laoseisu ja embedding’u tuletamise kohta, kuid selle
täielik mitme regiooniga põhikarkass on endiselt blokeeritud ning toimivat agendirakendust
ei pakuta&#46; Täielik arenduskonteineri tõmmise ehitamine õnnestub, kuid dokumenteeritud on
vaikimisi seadistusejärgne pakettide võrgupiirang&#46; Käsitlege lähtekoodi ehitust, tõmmise
ehitust, töötava teenuse kontrolli ja Azure’i täielikku juurutamist eri tulemustena&#46;

## Soovitatav õpitee

1. Juurutage Flaski API ning kontrollige `/health` ja CRUD&#45;toiminguid&#46;
2. Juurutage andmebaasirakendus ning kontrollige selle viit alglaaditud toodet&#46;
3. Juurutage kahe teenuse näide ning kontrollige lüüsi päringuid tooteteenusele&#46;
4. Looge vestluse ressursid ja käivitage interaktiivne CLI **kohapeal**.
5. Tutvuge jaemüügi kavandiga pärast töötavate näidete läbimist&#46;

Arvestage iga rakenduse näite jaoks koos eeltingimuste ja kontrollimisega ligikaudu 30–60 minutit&#46;
Jaemüügi teostus on eraldi arendusprojekt, mitte
30&#45;minutiline töötuba&#46; Arhitektuuri lugemine võtab umbes 2–3 tundi; teostus
ja tootmiskõlblikuks muutmine võivad võtta märksa kauem kui juhendis toodud näitlikud
80–120 arendustundi&#46;

## Kiirstart

Esimese konteinerinäite puhul käivitage hoidla juurkataloogis&#58;

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Oodatav tulemus&#58; HTTP 200 ja JSON, mis sisaldab `"status": "healthy"`.
Kohaliku konteineri ehitamiseks peab Docker töötama&#46;

Vestlusrakenduse puhul järgige [vestlusrakenduse README&#45;faili](azure-openai-chat/README.md)&#58; kasutage
`azd provision`, laadige mittesalajane lõpp&#45;punkt/juurutuse väljunditest, logige sisse käsuga
Azure CLI, paigaldage `src/requirements.txt`ja käivitage `python src/chat.py`.
Hostitud vestlusteenust ega hangitavat API&#45;võtit pole&#46;

Jaemüügi näite puhul kasutage [ARM&#45;i juhendit](retail-multiagent-arm-template/README.md).
Sellel pole `azure.yaml` ning seda ei **juurutata ega eemaldata käsuga** mille abil `azd up`/`azd down`.

## Kulud ja piirangud

- Kõik juurutused loovad tasulisi Azure’i ressursse&#46; Nullini skaleerimine kehtib ainult
  rakenduse arvutusressurssidele; see ei kõrvalda registri, andmebaasi, salvestusruumi, otsingu ega logide kulusid&#46;
- Täpne hind sõltub regioonist, valuutast, liiklusest, mudeli/SKU&#45;st ja andmete säilitamise ajast&#46;
  Kasutage enne juurutamist [Azure’i hinnakalkulaatorit](https://azure.microsoft.com/pricing/calculator/)
  ning seadistage Azure Cost Managementis eelarve&#46;
- Flaski CRUD&#45;andmed asuvad mälus; vaikimisi on kasutusel üks tööprotsess ja maksimaalselt üks koopia&#46;
  Andmed kaovad taaskäivitamisel või nullini skaleerimisel&#46; See pole püsiv andmesalvestus&#46;
- Tootemikroteenus pakub ainult GET&#45;lõpp&#45;punkte&#46; Tellimusteenust, kasutajateenust, andmebaasi, Service Busi, C
  d#ega Go teostust ei sisaldu&#46;
- Application Insightsi ressursid ei instrumenteeri automaatselt iga rakendust&#46;
  Vaadake igast näitest, millist telemeetriat tegelikult väljastatakse&#46;
- Näidised ei rakenda rakenduse autentimist&#46; Enne tootmiskasutust lisage identiteedihaldus, autoriseerimine,
  püsiv andmesalvestus, võrgukontrollid, testid ja käitustoimingute protseduurid&#46;

## Välised Azure’i näidised — kloonige eraldi

Need lingid viitavad eraldi hoidlatele, **mitte kohalikele näidetele**.
Nende seadistusjuhiste, teostuse, sõltuvuste ja kulude eest vastutavad vastavate hoidlate haldajad&#46;

| Näidis | Fookus |
|---|---|
| [Node&#46;js &#43; MongoDB ülesannete loend](https://github.com/Azure-Samples/todo-nodejs-mongo) | Andmebaasiga Node&#46;js&#45;i rakendus |
| [C# &#43; SQL&#45;i ülesannete loend](https://github.com/Azure-Samples/todo-csharp-sql) | C# ja Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | Staatiline kasutajaliides koos C# Functionsi ja SQL&#45;iga |
| [Pythoni Functions &#43; MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Serverivaba Pythoni rakendus |
| [Container Appsi poe API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | Konteineripõhine poe tagarakendus |
| [Tehisintellekti vestluse kiirstart](https://github.com/Azure-Samples/get-started-with-ai-chat) | Tehisintellekti vestlusrakendus |
| [Tehisintellekti agentide kiirstart](https://github.com/Azure-Samples/get-started-with-ai-agents) | Agendirakendus |
| [Otsingu &#43; OpenAI demo](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG otsingu ja viidetega |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | Vestluspõhise tehisintellekti näidis |
| [Java Container Appsis](https://github.com/Azure-Samples/java-on-aca) | Java mikroteenused |

**Ülesvoolu hoidlate olekut kontrolliti 10&#46; detsembril 2026:** neli `todo-*` tabelis olevat hoidlat
ja `contoso-chat` on **arhiivitud**. Hoidke neid ainult ajalooliste
viidetena, mitte ajakohaste juurutuse lähtekohtadena&#46; Ülejäänud viis hoidlat
ei olnud arhiivitud&#46; Järelkontrolli [fikseeritud kirjes](VALIDATION.md#external-source-pins-and-validation-scope)
on kirjas 11 lõpetatud komponendi ehituskontrolli/20&#45;st, sealhulgas alternatiivsete
avalike paketiedastusviiside kohta&#46; Üheksa üksust on endiselt blokeeritud; ühtegi neist välistest
rakendustest ei juurutatud selle auditi käigus Azure’i uuesti&#46;

Avastage rohkem projekte [AZD mallide galeriist](https://azure.github.io/awesome-azd/).
Ärge eeldage, et väline projekt toetab `azd` seda, kontrollimata selle ajakohast README&#45;faili&#46;

## Hoidla struktuur

```text
examples/
├── azure-openai-chat/               # Local CLI + model infrastructure
├── container-app/
│   ├── simple-flask-api/            # Single Flask API
│   └── microservices/               # Gateway + read-only product service
├── database-app/                    # Flask + Azure SQL on App Service
├── microservices/README.md          # Navigation to the canonical example
├── retail-multiagent-arm-template/  # Infrastructure scaffold only
└── retail-scenario.md               # Architecture blueprint
```

Ühist `configurations/`, `scripts/`ega testikataloogi, mida see register lubaks, pole
olemas&#46; Tegelikud failid ja valikulised laiendusideed on kirjeldatud igas juhendis&#46;

## Puhastamine

Nelja AZD näidise puhul käivitage see käsk **valitud näite kataloogis**:

```bash
azd down
```

Vaadake kustutamise kinnitus üle&#46; Jaemüügi näite puhul kustutage ainult selleks otstarbeks loodud ressursirühm
ARM&#45;i juhendis toodud juhiste järgi&#46; Kontrollige pärast puhastamist Azure Cost Managementi;
arveldusandmed võivad saabuda hiljem&#46; Veenduge, et kustutamine on lõpule viidud,
mitte üksnes esitatud&#46; Ärge eemaldage taaskasutatavaid Foundry projekte ega kustutage
pehme kustutamisega üksusi ilma eraldi omandiõiguse ülevaatuse ja selgesõnalise heakskiiduta&#46;

## Kaastöö tegemine

Lisage iga rakenduse näitega lähtekood, taristu, juurutuse konfiguratsioon ning selged seadistamise ja
kontrollimise juhised, piirangud ja puhastamisjuhised&#46;
Märkige arhitektuurimaterjal ja lõpetamata koodilõigud selgesõnaliselt&#46;
Ärge väitke, et lahendus on tootmiskõlblik, ilma juurutus&#45;, funktsionaalsete ja käitamistestideta&#46;

[KKK](../resources/faq.md) · [Õppematerjal](../resources/study-guide.md) ·
[Teata probleemist](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->