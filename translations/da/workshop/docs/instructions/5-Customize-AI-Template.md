# 5. Tilpas en skabelon

[!TIP]
> **VED AFSLUTNINGEN AF DETTE MODUL VIL DU KUNNE:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Fastlæg en baseline

Brug det initialiserede [Kom godt i gang med AI-agenter](https://github.com/Azure-Samples/get-started-with-ai-agents) lager fra de foregående moduler. Notér skabelonrevisionen, AZD-versionen, det valgte miljø, modeludrulningen og de spørgsmål, som eksemplet kan besvare, før du ændrer noget.

Eksemplet implementerer en agentbaseret chatapplikation. Det bliver **ikke** et system med to detailhandelsagenter, blot fordi du angiver miljøvariabler eller gemmer yderligere instruktionsfiler. Ekstra agenter, værktøjshandlere, routing, autorisation og dataadgang kræver applikationskode.

Undersøg instruktionerne og værktøjerne for den aktuelt udrullede agent i Foundry. Test et faktuelt spørgsmål, et spørgsmål, der kræver informationssøgning, og et spørgsmål, som eksempeldataene ikke kan besvare. Kontrollér kildehenvisningerne i forhold til de faktiske kildedokumenter i stedet for at antage, at et velformuleret svar er korrekt.

## 5.2 Tilpas informationssøgning

Skabelonen understøtter filbaseret informationssøgning og valgfri integration med Azure AI Search. Følg den [aktuelle vejledning til AI Search](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) for konfiguration af indeksering og værktøjer.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

Aktivering af tjenesten er kun én del af informationssøgningen. Før du uploader dine egne data:

1. Bekræft, at du har tilladelse til at bruge dokumenterne, og fjern følsomme oplysninger.
2. Vælg en embeddingmodel, der understøttes i din region, og angiv en kompatibel version, udrulningstype og vektordimensioner.
3. Opret/og udfyld indekset ved hjælp af den proces, der er dokumenteret for eksemplet.
4. Konfigurer agentens informationssøgningsværktøj til at bruge indekset.
5. Test informationssøgning, kildehenvisninger, autorisation og adfærd, når der ikke findes relevante dokumenter.

Skift ikke fra `text-embedding-3-small` til en anden embeddingmodel uden at kontrollere dimensionerne og genopbygge/genindeksere vektorerne efter behov. Et navn som `retail-products` er ikke et implementeret katalog eller en adgangskontrolpolitik.

## 5.3 Sporing og overvågning

Følg [vejledningen til observerbarhed for eksemplet](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Sørg for, at den påkrævede Application Insights-ressource og forbindelse allerede findes; hvis du ændrer infrastrukturindstillinger, skal du bruge `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Send en testanmodning, og undersøg derefter Container App'ens programlogge og agentens sporingsvisning i Foundry. Kontrollér svartid, værktøjskald, fejl og korrelationen mellem anmodningen og sporet. Antag ikke, at telemetri er tilsluttet, blot fordi udrulningen lykkedes.

Lad `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` være deaktiveret, medmindre du udtrykkeligt har gennemgået samtykke, redigering af følsomme oplysninger, opbevaring og adgangskontrol. Spor kan indeholde følsomme værktøjsargumenter eller dokumentindhold, selv når almindelige programlogge ser harmløse ud.

## 5.4 Agent-evaluering

Eksemplets indgangspunkt til evaluering er nu [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py), ikke en `evals/` mappe. Brug et Python-miljø, der opfylder de dokumenterede krav, fra eksemplets rodmappe:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Før du kører testene, skal du opfylde [forudsætningerne for evalueringen](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). Testene indlæser konfiguration fra det valgte `.azure/<environment>/.env`; kontrollér, at det tilsigtede miljø er valgt. Vigtige input omfatter:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, i det format, der kræves af det aktuelle eksempel (den gennemgåede version bruger `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, som bruges til udrulning af bedømmelsesmodellen

Undersøg testene for at forstå valget af evaluator, tærskler, påkrævede roller og modelomkostninger. En gennemført kørsel betyder ikke automatisk, at kvalitetskravene er opfyldt; gennemgå resultaterne, mislykkede/og fejlede tilfælde samt de tilknyttede Foundry-resultater.

### Separat AZD-udvidelse til evalueringer

Python-testen ovenfor er en **arbejdsgang, der er specifik for eksemplet**. Den valgfrie `azure.ai.evaluations` udvidelse er en anden arbejdsgang med sin egen `evals/azure.eval.yaml` konfiguration. Den installeres separat og er ikke inkluderet i den generelt tilgængelige `microsoft.foundry` 1.0-pakke:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

Se [arbejdsgange til evaluering og migrering](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md)for en komplet konfiguration af udvidelsen. Siden agents extension beta.22 må du ikke bruge de fjernede `azd ai agent eval` kommandoer. Installation af udvidelsen til evalueringer konverterer ikke eksemplets Python-test eller opretter automatisk en evalueringskonfiguration.

Til en separat øvelse med en **GA-hostet agent**, skal du bruge en tom mappe uden for eksemplet i denne workshop og følge [gennemgangen fra Foundry lokalt til skyen](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Den bruger AZD 1.37.0 eller nyere, `microsoft.foundry` pakken, Python 3.13 eller nyere og den aktuelle uv. Du vil undersøge `azure.yaml`, teste lokalt med Agent Inspector, udrulle kildekoden, så Foundry kan foretage et eksternt build, og generere/gennemgå et datasæt og en rubric, før du konfigurerer `azd ai eval init --name quality`. Erstat ikke testene i dette eksempel, og antag ikke, at installation af pakken ændrer dets hostingmodel.

## 5.5 AI-red teaming og løbende evaluering

Det aktuelle eksempel indeholder [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). Opfyld forudsætningerne, og gennemgå det tilsigtede mål og omkostningerne før kørsel:

```bash
pytest tests/test_red_teaming.py -s
```

Brug en autoriseret testudrulning og syntetiske data. Gennemgå de genererede angreb og resultaterne; denne scanning fastslår ikke, at en applikation er sikker eller overholder gældende krav.

Vejledningen om [observerbarhed](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) beskriver også løbende evaluering, der konfigureres ved containerstart. Den evaluerer reelle brugerinteraktioner, ikke genereret testtrafik, og understøttelsen af evaluatorer varierer fra region til region. Uden interaktioner oprettes der ingen evalueringer. Kontrollér den installerede version af eksemplet og evaluatorens konfiguration i stedet for at antage, at alle udrulninger har de samme standardindstillinger.

Godkendelse er adskilt fra evaluering. Følg eksemplets dokumenterede opsætning af identitet og/adgang. Der findes ingen dokumenteret »basic auth-fallback«, som du kan bruge til at beskytte et offentligt slutpunkt.

## 5.6 Designøvelse: tilpasning til detailhandel

> [!WARNING]
> **Designøvelse, ikke en gennemført udrulning**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Skriv en kort plan, der behandler følgende:

| Område | Beslutning og evidens, der skal indsamles |
|------|----------------------------------|
| Agentansvar | Start med én agent, eller begrund separate Shopper- og Loyalty-agenter samt routingslogik |
| Data | Definér et syntetisk katalog/med datasæt for belønninger og ansvar for opdateringer |
| Værktøjer | Implementér skrivebeskyttede håndteringsfunktioner først; angiv autorisation og validering for eventuelle skrivehandlinger |
| Modeller | Vælg en tilgængelig model/version/SKU-kombinationer, og kontrollér kvoten; undgå at klargøre modeller, der ikke bruges |
| Informationssøgning | Definér indeksering, embeddingdimensioner, kildehenvisninger og adgangskontrol på dokumentniveau |
| Evaluering | Tilføj tilfælde med forventede svar, ikke-understøttede spørgsmål, værktøjsbrug og sikkerhed med udtrykkelige tærskler |
| Drift | Definér telemetri, svartider/fejlbudgetter, omkostningsgrænser og ansvar for oprydning |

Det at gemme `custom-agents/shopper-agent-instructions.md` medfører ikke, at eksemplet indlæser det. Find applikationskoden, der opretter/og opdaterer agenten, tilslut dine gennemgåede instruktioner dér, og kontrollér den resulterende agentversion før test. Instruktioner kan ikke give adgang til data eller værktøjer, som du ikke har implementeret.

Foretag én ændring ad gangen, udrul de berørte komponenter igen, og gentag dine baseline-spørgsmål og evalueringer. Gem en fungerende revision til sammenligning. Se [detailhandelsblåtrykket](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md)for inspiration til arkitekturen; det er heller ikke en komplet detailhandelsapplikation.

> [!NOTE]
> **VED AFSLUTNINGEN AF DENNE LABØVELSE BØR DU HAVE**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Fortsæt til [Nedlukning af infrastrukturen](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->