# 5. Tilpass en mal

[!TIP]
> **VED SLUTTEN AV DENNE MODULEN SKAL DU KUNNE:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Etabler en grunnlinje

Bruk det initialiserte [Kom i gang med AI-agenter](https://github.com/Azure-Samples/get-started-with-ai-agents) lageret fra de foregående modulene. Noter malens revisjon, AZD-versjonen, det valgte miljøet, modelldistribusjonen og eksempler på spørsmål som fungerer, før du gjør endringer.

Eksempelet implementerer en chatapplikasjon med en agent. Det **blir ikke** et detaljhandelssystem med to agenter bare ved å angi miljøvariabler eller lagre flere instruksjonsfiler. Ekstra agenter, verktøybehandlere, ruting, autorisering og datatilgang krever programkode.

Undersøk instruksjonene og verktøyene til agenten som er distribuert nå, i Foundry. Test ett faktaspørsmål, ett søkespørsmål og ett spørsmål som eksempeldataene ikke kan besvare. Kontroller at sitatene samsvarer med de faktiske kildedokumentene, i stedet for å anta at et velformulert svar er riktig.

## 5.2 Tilpass kunnskapssøk

Malen støtter filbasert søk og valgfri integrering med Azure AI Search. Følg [den gjeldende veiledningen for AI Search](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) for indeksering og konfigurering av verktøy.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

Å aktivere tjenesten er bare én del av søkefunksjonen. Før du laster opp egne data:

1. Bekreft at du har tillatelse til å bruke dokumentene, og fjern sensitiv informasjon.
2. Velg en innebyggingsmodell som støttes i regionen din, og angi en kompatibel versjon, distribusjonstype og vektordimensjoner.
3. Opprett/og fyll ut indeksen ved hjelp av prosessen som er dokumentert for eksempelet.
4. Konfigurer agentens søkeverktøy til å bruke denne indeksen.
5. Test søk, sitater, autorisering og atferd når det ikke finnes relevante dokumenter.

Ikke bytt fra `text-embedding-3-small` til en annen innebyggingsmodell uten å kontrollere dimensjonene og bygge om/indeksere vektorer etter behov. Et navn som `retail-products` er ikke en implementert katalog eller en tilgangskontrollpolicy.

## 5.3 Sporing og overvåking

Følg [veiledningen for observerbarhet i eksempelet](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Sørg for at den nødvendige Application Insights-ressursen og tilkoblingen allerede finnes. Hvis du endrer infrastrukturinnstillinger, bruker du `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Send en testforespørsel, og undersøk deretter applikasjonsloggene for Container App og agentens sporingsvisning i Foundry. Kontroller ventetid, verktøykall, feil og korrelasjonen mellom forespørselen og sporet. Ikke anta at telemetri er tilkoblet bare fordi distribusjonen lyktes.

La `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` være deaktivert med mindre du uttrykkelig har vurdert samtykke, redigering av sensitive opplysninger, oppbevaring og tilgangskontroller. Spor kan inneholde sensitive verktøyargumenter eller dokumentinnhold, selv når vanlige applikasjonslogger virker harmløse.

## 5.4 Evaluering av agenter

Inngangspunktet for evaluering i eksempelet er nå [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py), ikke en `evals/` katalog. Bruk et Python-miljø som oppfyller de dokumenterte kravene, fra roten av eksempelet:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Før du kjører, må du fullføre [forutsetningene for evaluering](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). Testene laster konfigurasjonen fra det valgte `.azure/<environment>/.env`; bekreft at riktig miljø er valgt. Viktige inndata omfatter:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, i formatet som kreves av det gjeldende eksempelet (versjonen som er gjennomgått, bruker `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, som brukes som distribusjon av vurderingsmodellen

Undersøk testene for å forstå valg av evaluator, terskler, nødvendige roller og modellkostnader. En fullført kjøring betyr ikke automatisk at kvalitetskravet er bestått. Undersøk poengsummer, mislykkede/og feilende tilfeller samt de tilknyttede Foundry-resultatene.

### Separat AZD-utvidelse for evalueringer

Python-testen ovenfor er en **arbeidsflyt som er spesifikk for eksempelet**. Den valgfrie `azure.ai.evaluations` utvidelsen er en annen arbeidsflyt med sin egen `evals/azure.eval.yaml` konfigurasjon. Den installeres separat og er ikke inkludert i den allment tilgjengelige `microsoft.foundry` 1.0-pakken:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

Du finner et komplett oppsett av utvidelsen i [arbeidsflyter for evaluering og overføring](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). Fra og med agenter-utvidelse beta.22 må du ikke bruke de fjernede `azd ai agent eval` kommandoene. Det å installere evalueringsutvidelsen konverterer ikke Python-testene i eksempelet eller oppretter automatisk en evalueringskonfigurasjon.

For en separat **øvelse med en GA-vertsbasert agent**, bruker du en tom mappe utenfor eksempelprosjektet for denne workshopen og følger [veiledningen for Foundry fra lokal kjøring til skyen](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Den krever AZD 1.37.0+, `microsoft.foundry` pakken, Python 3.13+ og en oppdatert versjon av uv. Du skal undersøke `azure.yaml`, teste lokalt med Agent Inspector, distribuere kildekoden for et eksternt Foundry-bygg og generere/gjennomgå et datasett og en vurderingsrubrikk før du konfigurerer `azd ai eval init --name quality`. Ikke erstatt testene i dette eksempelet eller anta at installering av pakken endrer vertskapsmodellen.

## 5.5 Red teaming av KI og kontinuerlig evaluering

Det gjeldende eksempelet inneholder [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). Fullfør forutsetningene, og gjennomgå det tiltenkte målet og kostnadene før du kjører:

```bash
pytest tests/test_red_teaming.py -s
```

Bruk en autorisert testdistribusjon og syntetiske data. Gå gjennom de genererte angrepene og resultatene. Denne skanningen fastslår ikke at en applikasjon er sikker eller i samsvar med krav.

I [veiledningen for observerbarhet](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) beskrives også kontinuerlig evaluering konfigurert ved oppstart av containeren. Den evaluerer reelle brukerinteraksjoner, ikke generert testtrafikk, og støtte for evaluatorer varierer fra region til region. Uten interaksjoner opprettes det ingen evalueringsoppføringer. Kontroller den installerte versjonen av eksempelet og evaluatorkonfigurasjonen i stedet for å anta at alle distribusjoner har de samme standardinnstillingene.

Autentisering er uavhengig av evaluering. Følg den dokumenterte identitets-/og tilgangskonfigurasjonen for eksempelet. Det finnes ingen dokumentert «reserveordning med enkel autentisering» du kan stole på for å beskytte et offentlig endepunkt.

## 5.6 Designøvelse: tilpasning for detaljhandel

> [!WARNING]
> **Designøvelse, ikke en fullført distribusjon**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Skriv en kort plan som tar for seg:

| Område | Beslutning og dokumentasjon som skal innhentes |
|------|----------------------------------|
| Agentansvar | Start med én agent, eller begrunn separate Shopper- og Loyalty-agenter og rutingslogikk |
| Data | Definer en syntetisk katalog/og et datasett for belønninger, samt hvem som har ansvar for oppdateringer |
| Verktøy | Implementer skrivebeskyttede behandlere først. Angi autorisering og validering for eventuelle skriveoperasjoner |
| Modeller | Velg en tilgjengelig modell/versjon/SKU-kombinasjoner og kontroller kvoten. Unngå å klargjøre modeller som ikke skal brukes |
| Søk | Definer indeksering, vektordimensjoner, sitater og tilgangskontroller på dokumentnivå |
| Evaluering | Legg til tilfeller for forventede svar, spørsmål som ikke kan besvares, verktøybruk og sikkerhet, med tydelige terskler |
| Drift | Definer telemetri, ventetid/feilbudsjetter, kostnadsgrenser og ansvar for opprydding |

Det å lagre `custom-agents/shopper-agent-instructions.md` fører ikke til at eksempelet laster det inn. Finn programkoden som oppretter/og oppdaterer agenten, koble de gjennomgåtte instruksjonene dine til den, og bekreft den resulterende agentversjonen før du tester. Instruksjoner kan ikke gi tilgang til data eller verktøy som du ikke har implementert.

Gjør én endring om gangen, distribuer de berørte komponentene på nytt, og kjør grunnlinjespørsmålene og evalueringene på nytt. Behold en fungerende revisjon for sammenligning. Du finner inspirasjon til arkitekturen i [detaljhandelens referansearkitektur](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md), som heller ikke er en komplett detaljhandelsapplikasjon.

> [!NOTE]
> **VED SLUTTEN AV DENNE LABEN BØR DU HA**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Fortsett til [Fjern infrastrukturen](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->