# Näited — ingliskeelne lähtetekst ja Azure'i näidised

Need on õppimiseks mõeldud näited, mitte tootmiskeskkonna jaoks sertifitseeritud rakendused. Lugege iga
näite eeltingimusi, piiranguid, kulusid ja puhastamisjuhiseid enne
käskude käivitamist. Kontrollige Azure'i saadavust ja kvoote oma tellimuses.

- [Kursuse avaleht](../README.md)
- [Paigaldamine](../docs/chapter-01-foundation/installation.md)
- [Tõrkeotsing](../docs/chapter-07-troubleshooting/common-issues.md)

## Mis on tegelikult kohapeal olemas

Olemas on **neli rakenduse näidet** ja **üks taristu karkass**:

| Näide | Kohalik teostus | Õppimise fookus | Tase |
|---|---|---|---|
| [Lihtne Flaski API](../../../examples/container-app/simple-flask-api) | Flaski CRUD API, Dockerfile, Bicep, `azure.yaml` | konteineri juurutamine, kontrollpäringud, logid | Algaja |
| [Kahe teenusega mikroteenused](../../../examples/container-app/microservices) | Node.js-i lüüs ja ainult lugemiseks mõeldud Pythoni tooteteenus, Dockerfile'id, Bicep, `azure.yaml` | Sisemine HTTPS-suhtlus, sõltumatu skaleerimine | Kesktase |
| [Andmebaasirakendus](../../../examples/database-app) | Flaski lugemis-API, Azure SQL, App Service, Bicep, `azure.yaml` | SQL-ühendus, lähtestamine, logid | Kesktase |
| [Azure OpenAI vestlus](../../../examples/azure-openai-chat) | Kohalik Pythoni CLI, Azure OpenAI ja Key Vaulti Bicep, ainult taristu `azure.yaml` | Mudeli ettevalmistamine, vestluste ajalugu, tokenite hinnangud | Kesktase |
| [Jaemüügi taristu](../../../examples/retail-multiagent-arm-template) | ARM-i mall, parameetrid, Bashi juurutusskript; **ainult lihtsad hello-world-konteinerid** | Taristu tulevase mitme agendiga rakenduse jaoks | Edasijõudnu |

Jaemüügi [stsenaarium](retail-scenario.md) on **arhitektuuri kavand**, mitte
täielik mitme agendiga teostus. See ei sisalda jaemüügiagentide koodi, vestluse kasutajaliidest, suunaja
API-t, otsinguandmete toru, hindamise CLI-d, automaatset tõrkesiiret ega tootmiskeskkonna
valmiduse tagamist. Need tuleb eraldi kavandada, luua ja testida.

Mikroteenuste [ülevaade](microservices/README.md) viitab käivitatavale
kahe teenuse näitele; see pole eraldi juurutuskataloog.

## Soovitatav õppeteekond

1. Juurutage Flaski API ja kontrollige `/health` ning CRUD-toiminguid.
2. Juurutage andmebaasirakendus ja kontrollige selle viit eeltäidetud toodet.
3. Juurutage kahe teenuse näide ja kontrollige päringuid lüüsist tooteteenuseni.
4. Valmistage vestluse ressursid ette ja käivitage interaktiivne CLI **kohapeal**.
5. Tutvuge jaemüügi kavandiga pärast töötavate näidete läbimist.

Arvestage iga rakenduse näite peale umbes 30–60 minutit, sealhulgas eeltingimuste täitmiseks ja
kontrollimiseks. Jaemüügilahenduse teostamine on eraldi arendusprojekt, mitte
30-minutiline töötuba. Selle arhitektuuri lugemine võtab umbes 2–3 tundi; teostamine
ja tootmisvalmiduse saavutamine võib võtta märksa kauem kui juhendis toodud näitlikud
80–120 arendustundi.

## Kiirkäivitus

Esimese konteinerinäite jaoks käivitage hoidla juurkataloogist:

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Oodatav tulemus: HTTP 200 ja JSON, mis sisaldab `"status": "healthy"`.
Kohaliku konteineri järgu jaoks peab Docker töötama.

Vestluse jaoks järgige [vestluse README-faili](azure-openai-chat/README.md): kasutage
`azd provision`, laadige API-võti Key Vaultist praegusesse shelli, paigaldage
`src/requirements.txt`ja käivitage `python src/chat.py`. Majutatud vestlusteenust pole.

Jaemüügilahenduse jaoks kasutage [ARM-i juhendit](retail-multiagent-arm-template/README.md).
Sellel pole `azure.yaml` ja seda ei **juurutata ega eemaldata käsuga** Kulud ja piirangud `azd up`/`azd down`.

## Kulud ja piirangud

- Kõik juurutused loovad tasulisi Azure'i ressursse. Nulli skaleerimine kehtib ainult
  rakenduse arvutusressurssidele; see ei kõrvalda registri, andmebaasi, salvestusruumi, otsingu ega logide kulusid.
- Täpne hind sõltub piirkonnast, valuutast, liiklusest, mudeli/SKU-st ja säilitamisajast.
  Enne juurutamist kasutage [Azure'i hinnakalkulaatorit](https://azure.microsoft.com/pricing/calculator/)
  ja seadistage Azure Cost Managementis eelarve.
- Flaski CRUD-andmed on mälus; vaikimisi on kasutusel üks töötaja ja maksimaalselt üks koopia.
  Andmed kaovad taaskäivitamisel või nulli skaleerimisel. See pole püsiv salvestusruum.
- Tootemikroteenus pakub ainult GET-lõpp-punkte. Tellimusteenust, kasutaja
  teenust, andmebaasi, Service Bus-i, C#-i ega Go teostust ei ole kaasas.
- Application Insightsi ressursid ei jälgi automaatselt iga rakenduse tööd.
  Vaadake igast näitest, milliseid telemeetriaandmeid tegelikult kogutakse.
- Näidetes pole rakenduse autentimist teostatud. Enne tootmiskeskkonnas kasutamist lisage identiteedihaldus, autoriseerimine,
  püsiv salvestusruum, võrgukontrollid, testid ja käitusprotseduurid.

## Välised Azure'i näited — kloonige eraldi

Need lingid viitavad eraldi hoidlates olevatele näidetele, **mitte kohalikele näidetele**.
Nende seadistusjuhiste, teostuse, sõltuvuste ja kulude eest vastutavad vastavate hoidlate haldajad.

| Näide | Fookus |
|---|---|
| [Node.js + MongoDB ülesannete loend](https://github.com/Azure-Samples/todo-nodejs-mongo) | Andmebaasiga Node.js-i rakendus |
| [C# + SQL-i ülesannete loend](https://github.com/Azure-Samples/todo-csharp-sql) | C# ja Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | Staatiline kasutajaliides koos C# Functionsiga ja SQL-iga |
| [Pythoni Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Serverivaba Pythoni rakendus |
| [Container Appsi poe API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | Konteineriseeritud poe taustsüsteem |
| [Tehisintellekti vestluse kiirkäivitus](https://github.com/Azure-Samples/get-started-with-ai-chat) | Tehisintellekti vestlusrakendus |
| [Tehisintellekti agentide kiirkäivitus](https://github.com/Azure-Samples/get-started-with-ai-agents) | Agendirakendus |
| [Otsingu ja OpenAI demo](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG otsingu ja viidetega |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | Vestluspõhise tehisintellekti näidis |
| [Java Container Appsis](https://github.com/Azure-Samples/java-on-aca) | Java mikroteenused |

Avastage rohkem projekte [AZD mallide galeriist](https://azure.github.io/awesome-azd/).
Ärge eeldage, et väline projekt toetab `azd` seda, kontrollimata esmalt selle ajakohast README-faili.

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

Ühist `configurations/`, `scripts/`ega testikataloogi, mida see ülevaade lubab, pole
olemas. Tegelikud failid ja valikulised laiendusideed on kirjas iga juhendi juures.

## Puhastamine

Nelja AZD näite puhul käivitage see **valitud näite kataloogist**:

```bash
azd down
```

Vaadake kustutamise kinnitamise viip üle. Jaemüügilahenduse puhul kustutage ainult selleks mõeldud ressursirühm,
mille lõite, järgides ARM-i juhendis toodud juhiseid. Kontrollige Azure Cost Managementi pärast puhastamist;
arveldusandmed võivad hiljem saabuda.

## Kaasaitamine

Lisage iga rakenduse näitega kaasa lähtekood, taristu, juurutuse konfiguratsioon ning selged seadistus- ja
kontrollimisjuhised, piirangud ja puhastamisjuhised.
Märkige arhitektuurimaterjal ja lõpetamata koodilõigud selgelt.
Ärge väitke, et lahendus on tootmiskasutuseks valmis, kui seda pole juurutus-, funktsionaalsete ja käitustestidega kontrollitud.

[KKK](../resources/faq.md) · [Õppematerjal](../resources/study-guide.md) ·
[Teata probleemist](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->