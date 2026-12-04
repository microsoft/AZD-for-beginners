# 5. Tilpas en skabelon

!!! tip "VED SLUTNINGEN AF DETTE MODUL VIL DU KUNNE"

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Etabler et udgangspunkt

Brug det initialiserede [Kom i gang med AI-agenter](https://github.com/Azure-Samples/get-started-with-ai-agents) lager fra de foregående moduler. Notér skabelonrevision, AZD-version, valgt miljø, model-udrulning og arbejdseksempelspørgsmål, før du ændrer noget.

Eksemplet implementerer en agent-understøttet chatapplikation. Det bliver **ikke** et to-agent detailhandelssystem blot ved at sætte miljøvariabler eller gemme yderligere instruktionsfiler. Ekstra agenter, værktøjshåndteringer, routing, autorisation og dataadgang kræver applikationskode.

Undersøg den aktuelt udrullede agents instruktioner og værktøjer i Foundry. Test et faktuelt spørgsmål, et opslags-spørgsmål og et spørgsmål som eksempeldataene ikke kan besvare. Bekræft henvisninger mod de faktiske kildedokumenter i stedet for at antage at en flydende respons er korrekt.

## 5.2 Tilpas videnhentning

Skabelonen understøtter filbaseret hentning og valgfri Azure AI Search-integration. Følg den [nuværende AI Search guide](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) for indeksering og værktøjskonfiguration.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

Aktivering af tjenesten er kun en del af hentningen. Før du uploader dine egne data:

1. Bekræft at du har tilladelse til at bruge dokumenterne og fjern følsomme oplysninger.
2. Vælg en indlejringmodel, der understøttes i din region, og sæt dens kompatible version, udrulningstype og vektordimensioner.
3. Opret/befolk indekset ved hjælp af den dokumenterede proces i eksemplet.
4. Konfigurer agentens hentningsværktøj til at bruge det indeks.
5. Test hentning, henvisninger, autorisation og adfærd, når der ikke findes noget relevant dokument.

Skift ikke fra `text-embedding-3-small` til en anden indlejringsmodel uden at tjekke dimensioner og genbygge/genindeksere vektorer efter behov. Et navn som `retail-products` er ikke et implementeret katalog eller en adgangskontrolpolitik.

## 5.3 Sporing og overvågning

Følg [eksemplets observabilitetsguide](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Sørg for at den krævede Application Insights-ressource og forbindelse allerede eksisterer; ved ændringer af infrastrukturindstillinger, brug `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Send en testanmodning, og undersøg derefter Container App'ens applikationslogs og agentens sporingsvisning i Foundry. Tjek latenstid, værktøjskald, fejl og sammenhæng mellem anmodning og spor. Antag ikke at telemetri er tilsluttet blot fordi udrulningen lykkedes.

Lad `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` være deaktiveret medmindre du eksplicit har gennemgået samtykke, sletning, opbevaring og adgangskontroller. Spor kan indeholde følsomme værktøjsargumenter eller dokumentindhold selv når almindelige applikationslogs ser harmløse ud.

## 5.4 Agent-evaluering

Eksemplets evalueringsindgangspunkt er nu [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py), ikke en `evals/`-mappe. Fra eksempelroden brug et Python-miljø som opfylder de dokumenterede krav:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Før kørsel, gennemfør [evalueringsforudsætningerne](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). Testene indlæser konfiguration fra det valgte `.azure/<environment>/.env`; bekræft at det tilsigtede miljø er valgt. Vigtige input omfatter:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, ved brug af det format som kræves af det aktuelle eksempel (den gennemgåede version bruger `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, brugt som dommer-modeludrulning

Undersøg testene for at forstå evaluatorvalg, tærskler, nødvendige roller og modelomkostninger. Et gennemført kørsel er ikke automatisk en bestået kvalitetskontrol; undersøg score, fejlede/fejlramte tilfælde og de linkede Foundry-resultater.

### Separat AZD-evalueringsudvidelse

Den ovenstående Python-test er en **eksempelspecifik arbejdsgang**. Den valgfrie `azure.ai.evaluations` udvidelse er en anden arbejdsgang, med sin egen `evals/azure.eval.yaml`-konfiguration. Den installeres separat og er ikke inkluderet i det generelt tilgængelige `microsoft.foundry` 1.0-pakke:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

For en komplet udvidelsesopsætning, se [evaluerings-arbejdsgange og migrering](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). Siden agenter-udvidelses beta.22, må de fjernede `azd ai agent eval`-kommandoer ikke anvendes. Installation af evalueringsudvidelsen konverterer ikke eksemplets Python-tests eller opretter automatisk en evalueringskonfiguration.

For en separat **GA hosted-agent øvelse**, brug en tom mappe udenfor denne workshops eksempel og følg [Foundry lokal-til-cloud gennemgang](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Den bruger AZD 1.37.0+, `microsoft.foundry`-pakken, Python 3.13+ og nuværende uv. Du vil gennemgå `azure.yaml`, teste lokalt med Agent Inspector, udrulle kilde til en fjern Foundry-bygning og generere/gennemgå et datasæt og rubric før konfiguration af `azd ai eval init --name quality`. Erstat ikke denne eksempels tests eller antag at installation af pakken ændrer dens hostingmodel.

## 5.5 AI red teaming og kontinuerlig evaluering

Det nuværende eksempel giver [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). Fuldfør dets forudsætninger og gennemgå den tilsigtede målgruppe og omkostninger før kørsel:

```bash
pytest tests/test_red_teaming.py -s
```

Brug en autoriseret testudrulning og syntetiske data. Gennemgå de genererede angreb og resultater; denne scanning fastslår ikke at en applikation er sikker eller overholder regler.

Guiden til [observabilitet](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) beskriver også kontinuerlig evaluering konfigureret ved containeropstart. Den evaluerer rigtige brugerinteraktioner, ikke genereret testtrafik, og evaluatorstøtten varierer efter region. Ingen interaktioner betyder ingen evalueringer. Bekræft den installerede sample-version og evaluator-konfiguration i stedet for at antage, at hver udrulning har de samme standarder.

Autentificering er adskilt fra evaluering. Følg samplets dokumenterede identitets-/adgangsopsætning. Der findes ingen dokumenteret ”basic auth fallback”, der kan bruges til at beskytte et offentligt endepunkt.

## 5.6 Designøvelse: detailtilpasning

!!! warning "Designøvelse, ikke en færdig deployment"

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Skriv en kort plan, der adresserer:

| Område | Beslutning og beviser, der skal indsamles |
|------|----------------------------------|
| Agentansvar | Start med en agent, eller begrund separate Shopper- og Loyalty-agenter samt routinglogik |
| Data | Definer et syntetisk katalog-/belønningsdatasæt og ejerskab af opdateringer |
| Værktøjer | Implementer først read-only handlers; specificer autorisation og validering for eventuelle skrivehandlinger |
| Modeller | Vælg tilgængelige model-/version-/SKU-kombinationer og bekræft kvoter; undgå at provisionere ubrugte modeller |
| Hentning | Definer indeksering, embeddingsdimensioner, citater og adgangskontrol på dokumentsniveau |
| Evaluering | Tilføj forventede svar, ikke-understøttede spørgsmål, værktøjsbrug og sikkerhedssager med eksplicitte tærskler |
| Drift | Definer telemetri, latenstid-/fejlbudgetter, omkostningsgrænser og ansvar for oprydning |

At gemme `custom-agents/shopper-agent-instructions.md` får ikke samplet til at indlæse det. Find applikationskoden, der opretter/opdaterer agenten, tilknyt dine gennemgåede instruktioner der og bekræft den resulterende agentversion før test. Instruktioner kan ikke give adgang til data eller værktøjer, som du ikke har implementeret.

Anvend én ændring ad gangen, deploy de berørte komponenter på ny, og genkør dine baseline-spørgsmål og evalueringer. Behold en fungerende revision til sammenligning. Til arkitekturinspiration, se [retail blueprint](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md), som heller ikke er en komplet detailapplikation.

!!! quote "VED SLUTNINGEN AF DETTE LAB BØR DU HAVE"

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Fortsæt til [Nedtag infrastrukturen](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->