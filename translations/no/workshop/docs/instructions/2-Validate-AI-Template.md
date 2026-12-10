# 2. Valider en mal

> Kildeveiledningen ble gjennomgått opp mot AZD 1.37.2 og det gjeldende eksemplet 4. november 2026. Skjermbildene er kun ment som illustrasjoner; navigasjonen i portalen, standardverdiene for malen og tilgjengeligheten av tjenester kan endres. Denne gjennomgangen omfattet ikke en faktisk Azure-distribusjon.

> [!TIP]
> **Når du har fullført denne modulen, kan du:**

    - [ ] Identify the sample's prerequisites and intended resources
    - [ ] Deploy the selected template into an intentional environment
    - [ ] Verify the application and agent behavior separately from deployment success
    - [ ] **Lab 2:** Record evidence of a working baseline, or an actionable deployment blocker

---

## 1. Kontroller forutsetningene

Azure Developer CLI [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) administrerer distribusjon av applikasjoner ved hjelp av malens konfigurasjon, infrastruktur og kode. Kontroller den installerte versjonen:

```bash
azd version
```

Bruk de [gjeldende installasjons-/instruksjonene for oppdatering](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd) om nødvendig. Eksemplet som ble gjennomgått, angir AZD `>=1.14.0`, men en nyere støttet versjon anbefales. De valgfrie AI-utvidelsene har egne versjonskrav; den vanlige `azd up` arbeidsflyten i dette eksemplet krever ikke agents-utvidelsen.

Før du klargjør ressursene, bør du lese eksempelets [veiledning for Azure-kontooppsett](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/azure_account_setup.md) og [distribusjonsveiledning](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deployment.md). Kontroller abonnementet, tillatelsene, tilgjengeligheten av modellen, den regionale kvoten og forventede kostnader. En gratis Azure-konto garanterer ikke tilgang til eller gratis bruk av alle nødvendige tjenester.

## 2. Åpne det valgte eksemplet

Bruk [Get Started with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents) -lageret som ble initialisert i modul 1. Hvis du ikke har initialisert det, kan du velge ett av disse alternativene:

- Åpne en [Codespace for eksemplet](https://github.com/codespaces/new/Azure-Samples/get-started-with-ai-agents).
- Klon eksemplet og følg det lokale/dev-container-oppsettet.
- I en **tom katalog**, kjører du:

```bash
azd init --template Azure-Samples/get-started-with-ai-agents .
```

Ikke initialiser en ny mal oppå et eksisterende prosjekt. Kjør de påfølgende kommandoene fra roten av eksemplet, som inneholder `azure.yaml`, ikke fra roten av kurslageret.

Eksemplet er vert for en chatapplikasjon med en agent i Container Apps og klargjør støttende Foundry-ressurser. Gå gjennom den gjeldende arkitekturen og de valgfrie tjenestene i stedet for å behandle et gammelt skjermbilde som en nøyaktig oversikt over ressursene.

![Illustrasjon av arkitekturen](../../../../../translated_images/no/architecture.8cec470ec15c65c7.webp)

## 3. Distribuer med omtanke

```bash
azd auth login
azd up
```

Gå gjennom ledetekstene:

1. Velg et unikt AZD-miljønavn.
2. Velg det tiltenkte abonnementet, ikke bare det abonnementet som tilbys først.
3. Velg en region som støtter den nødvendige modell/versjonen/og SKU-en, og der du har tilstrekkelig kvote.
4. Les gjennom utdataene fra klargjøring, distribusjon og hookene etter distribusjonen.

Standardverdiene som ble gjennomgått, omfatter `gpt-5-mini`, versjon `2025-08-07`, og `GlobalStandard`. Kontroller den initialiserte malen og kombinasjonene av [støttede modeller/og regioner](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support). Det finnes ingen region som garantert fungerer i alle tilfeller.

Distribusjonstiden varierer. Hvis klargjøringen mislykkes, må du ta vare på feilmeldingen og rette årsaken før du prøver igjen. Ikke slett distribusjonen eller slett ressurser permanent som et generelt feilsøkingstiltak.

## 4. Valider applikasjonen

```bash
azd show
```

Åpne endepunktet for `api_and_frontend`, eller finn Container App i ressursgruppen for distribusjonen i [Azure-portalen](https://portal.azure.com/). Følg eksempelets instruksjoner for tilgang/og autentisering hvis pålogging kreves; ikke deaktiver autentisering for å få en enkel test til å bestå.

![Illustrasjon av applikasjonsskjermen](../../../../../translated_images/no/03-test-application.471910da12c3038e.webp)

Prøv noen [eksempelspørsmål](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/sample_questions.md):

- Et generelt faktaspørsmål.
- Et spørsmål der svaret bør finnes i dokumentene som er lastet opp i eksemplet.
- Et spørsmål som ikke kan besvares ut fra disse dokumentene.

Kontroller at brukergrensesnittet lastes inn, at API-et svarer, at søket bruker forventede data, at kildehenvisningene samsvarer med kildeinnholdet, og at spørsmål uten støtte i kildene håndteres på en passende måte. En vellykket `azd up` melding alene bekrefter ikke at disse forholdene er oppfylt.

## 5. Undersøk den distribuerte agenten

Åpne prosjektet i [Foundry-portalen](https://ai.azure.com/). I portalforløpet som ble gjennomgått, velger du **Build**, deretter **Agents**, og finner agenten som ble opprettet av eksemplet. Navigasjonsnavn kan endres.

Noter:

- Agentens navn og versjon.
- Den konfigurerte modelldistribusjonen.
- De faktiske instruksjonene og aktiverte verktøyene.
- Hvilke filer eller hvilken søkeindeks som er tilkoblet, og om oppsettet ble fullført.

Eksemplet som ble gjennomgått, bruker en agentidentifikator i `agent_name:agent_version` format i evalueringstestene. Ikke kopier en klassisk agent-/trådidentifikator fra et gammelt skjermbilde inn i en nyere API-arbeidsflyt.

Sammenlign dokumentene som er lastet opp, med `src/files/` i den initialiserte revisjonen. Tidligere skjermbilder viste 32 filer; dette antallet er ikke en garantert standardverdi nå. Kontroller svar om eksempelkundenes/produkter opp mot de faktiske syntetiske kildedataene, og ikke last opp reelle kundedata i denne øvelsen.

## 6. Sammenlign med lekeplassen

Åpne lekeplassen for den valgte agenten i Foundry, og still det samme søkespørsmålet. Sammenlign den konfigurerte agentversjonen, verktøyene, kildehenvisningene og svarkvaliteten med den distribuerte applikasjonen.

Svarene er sannsynlighetsbaserte; det er ikke et krav at ordlyden er identisk. Hvis resultatene avviker betydelig, må du kontrollere at appen og lekeplassen bruker samme prosjekt, agent/versjon og kunnskapskilde.

## 7. Kontroller forutsetningene for observerbarhet

Eksempelets [veiledning om observerbarhet](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md) er den autoritative kilden for oppsett av sporing, evaluering og red-teaming.

I standardinnstillingene for infrastrukturen som ble gjennomgått, er Application Insights aktivert, men **klientsporing er deaktivert** (`ENABLE_AZURE_MONITOR_TRACING=false`). At en overvåkingsressurs er opprettet, beviser ikke at applikasjonen eksporterer sporingsdata. Modul 5 beskriver hvordan du aktiverer sporing og sender en testforespørsel.

Bruk applikasjonsloggene for Container App til å undersøke oppstarts-//API-feil. Undersøk tilgjengelige visninger for sporing og overvåking av agenten i Foundry. Evalueringsoppføringer krever relevant konfigurasjon, støttede evaluatorer//region og faktiske forespørsler; de vises ikke nødvendigvis automatisk for hver kjøring.

La innholdsregistrering av ledetekster//svar være deaktivert med mindre kravene til personvern, oppbevaring, tilgang og redigering er gjennomgått.

## 8. Forstå miljøverdier

AZD lagrer det valgte miljøet under `.azure/<environment-name>/`. Vedvarende inndata og distribusjonsutdata kan leses med:

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

`azd env get-values` viser alle verdier, som kan omfatte sensitiv konfigurasjon. Ikke lim inn disse utdataene i offentlige saker eller logger.

AZD bruker det valgte miljøet når kommandoene kjøres/og hooks, mens miljøvariabler i prosessen også kan påvirke kommandoer og maler. Dette **betyr ikke** at verdier eksporteres til det overordnede skallet eller til hver Python-prosess som startes separat. Følg eksempelets [instruksjoner for lokal utvikling](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/local_development.md).

Standardverdier for maler kan brukes i `infra/main.parameters.json` uten at de vises som eksplisitte lokale verdier. Det å angi en vilkårlig variabel endrer ikke infrastrukturen med mindre malen bruker den.

For eksempel kan du uttrykkelig velge standardmodellene som ble gjennomgått, slik:

```bash
azd env set AZURE_AI_AGENT_MODEL_NAME gpt-5-mini
azd env set AZURE_AI_AGENT_MODEL_VERSION 2025-08-07
azd env set AZURE_AI_AGENT_DEPLOYMENT_SKU GlobalStandard
azd provision --preview
azd up
```

Gå først gjennom kompatibilitet, kapasitet, tilgjengelighet og de planlagte endringene. Infrastrukturendringer krever klargjøring; `azd deploy` alene er ikke nok. Endringer til støttede modeller krever vanligvis ikke at hele applikasjonen rives ned.

`azd env refresh` henter distribusjonsutdata for et miljø du har tilgang til; det gjenskaper ikke alle egendefinerte inndata, synkroniserer ikke hemmeligheter og erstatter ikke konfigurasjonsstyring.

## 9. Dokumenter utgangspunktet

- [ ] Kontroller at miljø, abonnement, region og modell er riktige.
- [ ] Klargjøring, distribusjon og nødvendige oppsetthooker er fullført uten uløste feil.
- [ ] Kontroller tilgang til applikasjonen, chat, søk og kildehenvisninger.
- [ ] Identifiser/agentversjonen og kunnskapskilden.
- [ ] Dokumenter forutsetningene for observerbarhet og eventuelle gjenværende hindringer.

Fortsett til [Demonter en mal](3-Deconstruct-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->