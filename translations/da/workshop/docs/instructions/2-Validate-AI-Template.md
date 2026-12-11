# 2. Valider en skabelon

> Vejledningen til kilden er gennemgået i forhold til AZD 1.37.2 og det aktuelle eksempel den 4. november 2026. Skærmbillederne er illustrative; navigation i portalen, skabelonens standardindstillinger og tilgængeligheden af tjenester kan ændre sig. Denne gennemgang omfattede ikke en liveudrulning til Azure.

> [!TIP]
> **Når du er færdig med dette modul, kan du:**

    - [ ] Identify the sample's prerequisites and intended resources
    - [ ] Deploy the selected template into an intentional environment
    - [ ] Verify the application and agent behavior separately from deployment success
    - [ ] **Lab 2:** Record evidence of a working baseline, or an actionable deployment blocker

---

## 1. Kontrollér forudsætningerne

Værktøjet [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) håndterer udrulning af programmer ved hjælp af skabelonens konfiguration, infrastruktur og kode. Kontrollér din installerede version:

```bash
azd version
```

Brug de [aktuelle installations-/og opdateringsinstruktioner](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd) om nødvendigt. Det gennemgåede eksempel angiver AZD `>=1.14.0`, men det anbefales at bruge en aktuel understøttet version. De valgfrie AI-udvidelser har separate versionskrav; dette eksempels almindelige `azd up` arbejdsgang kræver ikke agents-udvidelsen.

Læs prøvens [konfiguration af Azure-konto](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/azure_account_setup.md) og [udrulningsvejledning](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deployment.md), før du klargør ressourcer. Bekræft dit abonnement, dine tilladelser, modeltilgængelighed, regionskvote og forventede omkostninger. En gratis Azure-konto garanterer ikke adgang til alle nødvendige tjenester eller gratis brug af dem.

## 2. Åbn det valgte eksempel

Brug [Kom godt i gang med AI-agenter](https://github.com/Azure-Samples/get-started-with-ai-agents) -lageret, der blev initialiseret i modul 1. Hvis du ikke har initialiseret det, kan du vælge et af følgende alternativer:

- Åbn et [Codespace for eksemplet](https://github.com/codespaces/new/Azure-Samples/get-started-with-ai-agents).
- Klon eksemplet, og følg det lokale/dev-container-opsætning.
- I en **tom mappe**, køres:

```bash
azd init --template Azure-Samples/get-started-with-ai-agents .
```

Initialisér ikke endnu en skabelon oven på et eksisterende projekt. Kør efterfølgende kommandoer fra prøvens rodmappe, der indeholder `azure.yaml`, ikke fra kursuslagerets rodmappe.

Eksemplet hoster en agentbaseret chatapplikation i Container Apps og klargør understøttende Foundry-ressourcer. Gennemgå den aktuelle arkitektur og de valgfrie tjenester i stedet for at betragte et gammelt skærmbillede som en nøjagtig oversigt over ressourcerne.

![Illustrativ arkitektur](../../../../../translated_images/da/architecture.8cec470ec15c65c7.webp)

## 3. Udrul med omtanke

```bash
azd auth login
azd up
```

Gennemgå spørgsmålene:

1. Vælg et unikt AZD-miljønavn.
2. Vælg det tilsigtede abonnement, ikke blot det abonnement, der vises først.
3. Vælg en region, der understøtter den nødvendige model/version/SKU og din kvote.
4. Læs outputtet fra klargøring, udrulning og hooks efter udrulning.

De gennemgåede standardindstillinger omfatter `gpt-5-mini`, version `2025-08-07`og `GlobalStandard`. Kontrollér din initialiserede skabelon og kombinationerne af [understøttet model/og region](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support). Ingen region er garanteret at fungere i alle tilfælde.

Udrulningens varighed varierer. Hvis klargøringen mislykkes, skal du gemme fejlen og rette årsagen, før du prøver igen. Slet ikke udrulningen, og slet ikke ressourcer permanent som et generisk fejlfindingstrin.

## 4. Validér programmet

```bash
azd show
```

Åbn slutpunktet for `api_and_frontend`, eller find Container App i udrulningens ressourcegruppe i [Azure-portalen](https://portal.azure.com/). Følg prøvens instruktioner om adgang/og godkendelse, hvis der kræves login; deaktivér ikke godkendelse for at få en hurtigtest til at bestå.

![Illustrativt skærmbillede af programmet](../../../../../translated_images/da/03-test-application.471910da12c3038e.webp)

Prøv et par [eksempelspørgsmål](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/sample_questions.md):

- Et generelt faktaspørgsmål.
- Et spørgsmål, hvis svar bør findes i prøvens uploadede dokumenter.
- Et spørgsmål, der ikke kan besvares ud fra disse dokumenter.

Kontrollér, at brugergrænsefladen indlæses, API'et svarer, hentning bruger de forventede data, kildehenvisningerne stemmer overens med kildematerialet, og spørgsmål uden underbygget svar håndteres korrekt. En vellykket `azd up` meddelelse alene bekræfter ikke, at disse resultater er opnået.

## 5. Undersøg den udrullede agent

Åbn dit projekt i [Foundry-portalen](https://ai.azure.com/). I det gennemgåede portalforløb skal du vælge **Build**, derefter **Agents**, og finde den agent, som eksemplet har oprettet. Navigationsetiketter kan ændre sig.

Notér:

- Agentens navn og version.
- Den modeludrulning, den er konfigureret til.
- De faktiske instruktioner og aktiverede værktøjer.
- Hvilke filer eller hvilket søgeindeks der er tilknyttet, og om opsætningen blev gennemført korrekt.

Det gennemgåede eksempel bruger en agentidentifikator i `agent_name:agent_version` format til evalueringstestene. Kopiér ikke en klassisk agent-/trådidentifikator fra et gammelt skærmbillede ind i et nyere API-forløb.

Sammenlign uploadede dokumenter med `src/files/` i din initialiserede version. Tidligere skærmbilleder viste 32 filer; dette antal er ikke en garanteret standardindstilling i den aktuelle version. Kontrollér svar om eksemplets kunder/og produkter i forhold til de faktiske syntetiske kildedata, og upload ikke rigtige kundedata til denne øvelse.

## 6. Sammenlign med legepladsen

Åbn den valgte agents legeplads i Foundry, og stil det samme spørgsmål om informationssøgning. Sammenlign den konfigurerede agentversion, værktøjer, kildehenvisninger og svarkvalitet med det udrullede program.

Svar er probabilistiske; ordret overensstemmelse er ikke kriteriet. Hvis resultaterne er væsentligt forskellige, skal du kontrollere, at programmet og legepladsen bruger det samme projekt, den samme agent/version og videnskilde.

## 7. Kontrollér forudsætningerne for observerbarhed

Prøvens [vejledning om observerbarhed](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md) er den autoritative kilde til opsætning af sporing, evaluering og red teaming.

I de gennemgåede standardindstillinger for infrastrukturen er Application Insights aktiveret, men **sporing på klientsiden er deaktiveret** (`ENABLE_AZURE_MONITOR_TRACING=false`). Oprettelse af en overvågningsressource beviser ikke, at programmet eksporterer sporingsdata. Modul 5 gennemgår aktivering af sporing og generering af en testanmodning.

Brug Container Appens programlogge til at undersøge opstarts-/og API-fejl. Undersøg agentens tilgængelige visninger til sporing og overvågning i Foundry. Evalueringsposter kræver den relevante konfiguration, understøttede evaluatorer,/region og faktiske anmodninger; det er ikke garanteret, at de automatisk vises ved hver kørsel.

Lad indfangning af prompt-/og svarindhold være deaktiveret, medmindre kravene til beskyttelse af personlige oplysninger, opbevaring, adgang og redigering er blevet gennemgået.

## 8. Forstå miljøværdier

AZD gemmer det valgte miljø under `.azure/<environment-name>/`. Vedvarende input og output fra udrulningen kan læses med:

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

`azd env get-values` viser alle værdier, som kan omfatte følsom konfiguration. Indsæt ikke dette output i offentlige sager eller logfiler.

AZD bruger det valgte miljø, når kommandoerne og dets/hooks køres, mens miljøvariabler for processer også kan påvirke kommandoer og skabeloner. Dette **ikke** eksporterer værdier til din overordnede shell eller til enhver separat startede Python-proces. Følg prøvens [instruktioner til lokal udvikling](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/local_development.md).

Skabelonens standardværdier kan anvendes i `infra/main.parameters.json` uden at blive vist som eksplicitte lokale værdier. Det ændrer ikke infrastrukturen at angive en vilkårlig variabel, medmindre skabelonen bruger den.

Sådan vælger du eksempelvis eksplicit de gennemgåede standardindstillinger for modellen:

```bash
azd env set AZURE_AI_AGENT_MODEL_NAME gpt-5-mini
azd env set AZURE_AI_AGENT_MODEL_VERSION 2025-08-07
azd env set AZURE_AI_AGENT_DEPLOYMENT_SKU GlobalStandard
azd provision --preview
azd up
```

Gennemgå først kompatibilitet, kapacitet, tilgængelighed og de planlagte ændringer. Infrastrukturændringer kræver klargøring; `azd deploy` alene er ikke nok. Ændringer af understøttede modeller kræver normalt ikke, at hele programmet rives ned.

`azd env refresh` henter output fra udrulningen for et tilgængeligt miljø; det genskaber ikke alle brugerdefinerede input, synkroniserer ikke hemmeligheder og erstatter ikke konfigurationsstyring.

## 9. Notér din grundlinje

- [ ] Det korrekte miljø, abonnement, region og model er kontrolleret.
- [ ] Klargøring, udrulning og påkrævede opsætningshooks blev gennemført uden uløste fejl.
- [ ] Adgang til programmet, chat, informationssøgning og kildehenvisninger er kontrolleret.
- [ ] Agentens/version og videnskilde er identificeret.
- [ ] Forudsætningerne for observerbarhed og eventuelle resterende hindringer er dokumenteret.

Fortsæt til [Skil en skabelon ad](3-Deconstruct-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->