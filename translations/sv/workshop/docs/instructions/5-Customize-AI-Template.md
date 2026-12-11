# 5. Anpassa en mall

[!TIP]
> **NÄR DU HAR GENOMFÖRT DEN HÄR MODULEN KAN DU:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Upprätta en baslinje

Använd det initierade arkivet [Get Started with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents) från de föregående modulerna. Anteckna mallrevisionen, AZD-versionen, den valda miljön, modelldistributionen och fungerande exempelfrågor innan du ändrar något.

Exemplet implementerar en chattapplikation som drivs av en agent. Det blir **inte** ett detaljhandelssystem med två agenter bara genom att ange miljövariabler eller spara ytterligare instruktionsfiler. Extra agenter, verktygshanterare, routning, auktorisering och dataåtkomst kräver applikationskod.

Granska instruktionerna och verktygen för den agent som för närvarande är distribuerad i Foundry. Testa en faktabaserad fråga, en fråga som kräver informationshämtning och en fråga som inte kan besvaras med exempeldata. Kontrollera källhänvisningarna mot de faktiska källdokumenten i stället för att anta att ett välformulerat svar är korrekt.

## 5.2 Anpassa kunskapsinhämtning

Mallen stöder filbaserad informationshämtning och valfri integrering med Azure AI Search. Följ [den aktuella guiden för AI Search](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) för indexering och konfiguration av verktyg.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

Att aktivera tjänsten är bara en del av informationshämtningen. Innan du laddar upp egna data:

1. Bekräfta att du har tillstånd att använda dokumenten och ta bort känslig information.
2. Välj en inbäddningsmodell som stöds i din region och ange en kompatibel version, distributionstyp och vektordimensioner.
3. Skapa/fyll indexet enligt den dokumenterade processen för exemplet.
4. Konfigurera agentens verktyg för informationshämtning så att det använder indexet.
5. Testa informationshämtning, källhänvisningar, auktorisering och beteendet när det inte finns något relevant dokument.

Byt inte från `text-embedding-3-small` till en annan inbäddningsmodell utan att kontrollera dimensionerna och vid behov återskapa/återindexera vektorerna. Ett namn som `retail-products` är varken en implementerad katalog eller en åtkomstkontrollprincip.

## 5.3 Spårning och övervakning

Följ [exemplets guide för observerbarhet](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Kontrollera att den nödvändiga Application Insights-resursen och anslutningen redan finns. Om du ändrar infrastrukturinställningar använder du `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Skicka en testbegäran och granska sedan Container Apps programloggar och agentens spårningsvy i Foundry. Kontrollera svarstid, verktygsanrop, fel och korrelationen mellan begäran och spårningen. Utgå inte från att telemetrin är ansluten enbart för att distributionen lyckades.

Låt `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` vara inaktiverat om du inte uttryckligen har granskat samtycke, maskering, lagringstid och åtkomstkontroller. Spårningar kan innehålla känsliga verktygsargument eller dokumentinnehåll även när vanliga programloggar verkar ofarliga.

## 5.4 Agentutvärdering

Exemplet har nu [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py) som startpunkt för utvärdering, inte en katalog med namnet `evals/`. Använd en Python-miljö som uppfyller de dokumenterade kraven från exemplets rotkatalog:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Innan du kör testerna ska du uppfylla [förutsättningarna för utvärdering](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). Testerna läser in konfiguration från den valda `.azure/<environment>/.env`; kontrollera att rätt miljö är vald. Viktiga indata är:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, i det format som det aktuella exemplet kräver (den granskade versionen använder `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, som används som distribution för bedömningsmodellen

Granska testerna för att förstå valet av utvärderare, tröskelvärden, obligatoriska roller och modellkostnader. En slutförd körning innebär inte automatiskt att kvalitetsgrinden har godkänts; granska poängen, misslyckade/felaktiga fall och de länkade resultaten i Foundry.

### Separat AZD-tillägg för utvärderingar

Python-testet ovan är ett **arbetsflöde som är specifikt för exemplet**. Det valfria tillägget `azure.ai.evaluations` är ett annat arbetsflöde med en egen konfiguration i `evals/azure.eval.yaml`. Det installeras separat och ingår inte i det allmänt tillgängliga paketet `microsoft.foundry` 1.0:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

En fullständig konfiguration av tillägget finns i [arbetsflöden för utvärdering och migrering](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). Från och med agents-tilläggets beta.22 ska du inte använda de borttagna kommandona `azd ai agent eval`. Att installera utvärderingstillägget omvandlar inte exemplets Python-tester och skapar inte automatiskt en utvärderingskonfiguration.

För en separat **övning med GA-värdbaserade agenter** använder du en tom mapp utanför exempelmaterialet i den här workshopen och följer [genomgången från lokal utveckling till molnet i Foundry](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Den använder AZD 1.37.0+, paketet `microsoft.foundry`, Python 3.13+ och en aktuell version av uv. Du granskar `azure.yaml`, testar lokalt med Agent Inspector, distribuerar källkod för en fjärrversion i Foundry och genererar/granskar en datamängd och bedömningsmatris innan du konfigurerar `azd ai eval init --name quality`. Ersätt inte testerna i det här exemplet och anta inte att installationen av paketet ändrar dess värdmodell.

## 5.5 Red teaming för AI och kontinuerlig utvärdering

Det aktuella exemplet tillhandahåller [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). Uppfyll förutsättningarna och granska det avsedda målet och kostnaderna innan du kör:

```bash
pytest tests/test_red_teaming.py -s
```

Använd en auktoriserad testdistribution och syntetiska data. Granska de genererade attackerna och resultaten; den här genomsökningen bekräftar inte att en applikation är säker eller följer gällande krav.

[Guiden för observerbarhet](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) beskriver också kontinuerlig utvärdering som konfigureras vid containerstart. Den utvärderar verkliga användarinteraktioner, inte genererad testtrafik, och stödet för utvärderare varierar mellan regioner. Inga interaktioner innebär inga utvärderingsposter. Kontrollera den installerade versionen av exemplet och konfigurationen av utvärderaren i stället för att anta att alla distributioner har samma standardinställningar.

Autentisering är separat från utvärdering. Följ exempelmaterialets dokumenterade konfiguration för identitet och åtkomst. Det finns ingen dokumenterad ”reservlösning med grundläggande autentisering” att förlita sig på för att skydda en offentlig slutpunkt.

## 5.6 Designövning: anpassning för detaljhandel

> [!WARNING]
> **Designövning, inte en färdig distribution**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Skriv en kort plan som tar upp:

| Område | Beslut och underlag att samla in |
|------|----------------------------------|
| Agentansvar | Börja med en agent eller motivera separata Shopper- och Loyalty-agenter samt routningslogik |
| Data | Definiera en syntetisk katalog-/belöningsdatamängd och vem som ansvarar för uppdateringar |
| Verktyg | Implementera skrivskyddade hanterare först; ange auktorisering och validering för eventuella skrivningar |
| Modeller | Välj tillgängliga kombinationer av modell/version/SKU och kontrollera kvoten; undvik att etablera modeller som inte används |
| Informationshämtning | Definiera indexering, inbäddningsdimensioner, källhänvisningar och åtkomstkontroller på dokumentnivå |
| Utvärdering | Lägg till fall för förväntade svar, frågor som saknar stöd, verktygsanvändning och säkerhet med uttryckliga tröskelvärden |
| Drift | Definiera telemetri, budgetar för svarstid/fel, kostnadsgränser och ansvar för rensning |

Att spara `custom-agents/shopper-agent-instructions.md` gör inte att exemplet läser in den. Leta reda på applikationskoden som skapar/uppdaterar agenten, anslut dina granskade instruktioner där och verifiera den resulterande agentversionen innan du testar. Instruktioner kan inte ge åtkomst till data eller verktyg som du inte har implementerat.

Tillämpa en ändring i taget, distribuera de berörda komponenterna på nytt och kör om dina baslinjefrågor och utvärderingar. Spara en fungerande revision för jämförelse. Se [ritningen för detaljhandel](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md) för inspiration till arkitekturen; den är inte heller en komplett detaljhandelsapplikation.

> [!NOTE]
> **NÄR DU HAR GENOMFÖRT DEN HÄR LABBEN BÖR DU HA**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Fortsätt till [Ta bort infrastrukturen](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->