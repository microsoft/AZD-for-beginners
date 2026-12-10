# 2. Validera en mall

> Källvägledningen granskades mot AZD 1.37.2 och det aktuella exemplet den 4 november 2026. Skärmbilderna är illustrativa; portalnavigering, mallstandardvärden och tjänstetillgänglighet kan ändras. Den här granskningen omfattade inte en live-distribution till Azure.

> [!TIP]
> **När du har slutfört den här modulen kommer du att kunna:**

    - [ ] Identify the sample's prerequisites and intended resources
    - [ ] Deploy the selected template into an intentional environment
    - [ ] Verify the application and agent behavior separately from deployment success
    - [ ] **Lab 2:** Record evidence of a working baseline, or an actionable deployment blocker

---

## 1. Kontrollera förutsättningarna

[Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) hanterar distribution av program med hjälp av mallens konfiguration, infrastruktur och kod. Kontrollera den installerade versionen:

```bash
azd version
```

Använd de [aktuella installations-/uppdateringsanvisningarna](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd) vid behov. Det granskade exemplet anger AZD `>=1.14.0`, men en aktuell version som stöds rekommenderas. De valfria AI-tilläggen har separata versionskrav; det här exemplets vanliga arbetsflöde `azd up` kräver inte agents-tillägget.

Innan du etablerar resurser läser du exemplets [konfiguration av Azure-konto](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/azure_account_setup.md) och [distributionsguide](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deployment.md). Bekräfta din prenumeration, dina behörigheter, modellens tillgänglighet, regionala kvot och förväntade kostnader. Ett kostnadsfritt Azure-konto garanterar inte åtkomst till eller kostnadsfri användning av alla tjänster som krävs.

## 2. Öppna det valda exemplet

Använd lagringsplatsen [Get Started with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents) som initierades i modul 1. Om du inte har initierat den väljer du ett av följande alternativ:

- Öppna en [Codespace för exemplet](https://github.com/codespaces/new/Azure-Samples/get-started-with-ai-agents).
- Klona exemplet och följ dess lokala konfiguration/konfiguration för dev-container.
- Kör följande i en **tom katalog**:

```bash
azd init --template Azure-Samples/get-started-with-ai-agents .
```

Initiera inte en andra mall ovanpå ett befintligt projekt. Kör efterföljande kommandon från exemplets rotkatalog som innehåller `azure.yaml`, inte från kurslagringsplatsens rotkatalog.

Exemplet är värd för ett chattprogram med agentstöd i Container Apps och etablerar stödresurser i Foundry. Granska den aktuella arkitekturen och valfria tjänster i stället för att betrakta en gammal skärmbild som en exakt lista över resurser.

![Illustrativ arkitektur](../../../../../translated_images/sv/architecture.8cec470ec15c65c7.webp)

## 3. Distribuera medvetet

```bash
azd auth login
azd up
```

Granska anvisningarna:

1. Välj ett unikt AZD-miljönamn.
2. Välj den avsedda prenumerationen, inte bara den prenumeration som visas först.
3. Välj en region som stöder den modell/version/SKU som krävs och där du har tillräcklig kvot.
4. Läs utdata från etableringen, distributionen och efterdistributionshooken.

De granskade standardvärdena inkluderar `gpt-5-mini`, version `2025-08-07` och `GlobalStandard`. Kontrollera din initierade mall och de [kombinationer av modeller och regioner som stöds](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support). Det finns ingen garanti för att en viss region alltid fungerar.

Distributionstiden varierar. Om etableringen misslyckas sparar du felet och åtgärdar orsaken innan du försöker igen. Ta inte bort distributionen eller radera resurser permanent som ett generellt felsökningssteg.

## 4. Validera programmet

```bash
azd show
```

Öppna slutpunkten för `api_and_frontend`, eller leta reda på Container App i distributionens resursgrupp i [Azure-portalen](https://portal.azure.com/). Följ exemplets instruktioner för åtkomst/autentisering om inloggning krävs; inaktivera inte autentisering för att få ett snabbt test att lyckas.

![Illustrativ programsida](../../../../../translated_images/sv/03-test-application.471910da12c3038e.webp)

Prova några [exempelfrågor](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/sample_questions.md):

- En allmän faktabaserad fråga.
- En fråga vars svar bör finnas i exempelts uppladdade dokument.
- En fråga som inte går att besvara utifrån dessa dokument.

Kontrollera att gränssnittet läses in, att API:et svarar, att hämtningen använder förväntade data, att källhänvisningarna stämmer med källinnehållet och att frågor som inte kan besvaras hanteras på lämpligt sätt. Ett lyckat `azd up`-meddelande räcker inte ensamt för att fastställa dessa resultat.

## 5. Granska den distribuerade agenten

Öppna projektet i [Foundry-portalen](https://ai.azure.com/). I det granskade portalflödet väljer du **Build**, sedan **Agents**, och letar reda på agenten som skapats av exemplet. Navigeringsetiketter kan ändras.

Anteckna:

- Agentens namn och version.
- Den konfigurerade modelldistributionen.
- De faktiska instruktionerna och aktiverade verktygen.
- Vilka filer eller vilket sökindex som är anslutet, och om konfigurationen slutfördes.

Det granskade exemplet använder en agentidentifierare i formatet `agent_name:agent_version` för sina utvärderingstester. Kopiera inte en klassisk agent-/trådidentifierare från en gammal skärmbild till ett nyare API-arbetsflöde.

Jämför de uppladdade dokumenten med `src/files/` i din initierade version. Tidigare skärmbilder visade 32 filer; det antalet är inte ett garanterat aktuellt standardvärde. Kontrollera alla svar om exempelts kunder/produkter mot de faktiska syntetiska källdata och ladda inte upp verkliga kunddata för den här övningen.

## 6. Jämför med lekplatsen

Öppna den valda agentens lekplats i Foundry och ställ samma hämtningsfråga. Jämför den konfigurerade agentversionen, verktygen, källhänvisningarna och svarskvaliteten med det distribuerade programmet.

Svaren är sannolikhetsbaserade; ordagrann överensstämmelse är inte kriteriet. Om resultaten skiljer sig markant kontrollerar du att programmet och lekplatsen använder samma projekt, agent/version och kunskapskälla.

## 7. Kontrollera förutsättningarna för observerbarhet

Exemplet [guide för observerbarhet](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md) är den auktoritativa källan för konfiguration av spårning, utvärdering och red teaming.

I de granskade standardinställningarna för infrastrukturen är Application Insights aktiverat, men **klientspårning är inaktiverad** (`ENABLE_AZURE_MONITOR_TRACING=false`). Att skapa en övervakningsresurs bevisar inte att programmet exporterar spårningar. Modul 5 går igenom hur du aktiverar spårning och genererar en testbegäran.

Använd Container App-programloggarna för att undersöka start-/API-fel. Granska agentens tillgängliga spårnings- och övervakningsvyer i Foundry. Utvärderingsposter kräver relevant konfiguration, utvärderare/region som stöds och faktiska begäranden; de visas inte automatiskt för varje körning.

Låt insamling av prompt-/svarsinnehåll vara inaktiverad om inte kraven på integritet, lagringstid, åtkomst och maskering har granskats.

## 8. Förstå miljövärden

AZD lagrar den valda miljön under `.azure/<environment-name>/`. Beständiga indata och distributionsutdata kan läsas med:

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

`azd env get-values` visar alla värden, som kan innehålla känslig konfiguration. Klistra inte in utdata i offentliga ärenden eller loggar.

AZD använder den valda miljön när dess kommandon/hookar körs, samtidigt som processens miljövariabler också kan påverka kommandon och mallar. Detta exporterar **inte** värden till det överordnade skalet eller till varje separat startad Python-process. Följ exemplets [instruktioner för lokal utveckling](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/local_development.md).

Mallens standardvärden kan tillämpas i `infra/main.parameters.json` utan att visas som uttryckliga lokala värden. Att ange en godtycklig variabel ändrar inte infrastrukturen om inte mallen använder den.

Till exempel, om du vill välja de granskade modellstandardvärdena uttryckligen:

```bash
azd env set AZURE_AI_AGENT_MODEL_NAME gpt-5-mini
azd env set AZURE_AI_AGENT_MODEL_VERSION 2025-08-07
azd env set AZURE_AI_AGENT_DEPLOYMENT_SKU GlobalStandard
azd provision --preview
azd up
```

Granska först kompatibilitet, kapacitet, tillgänglighet och de planerade ändringarna. Infrastrukturuppdateringar kräver etablering; enbart `azd deploy` räcker inte. Modelländringar som stöds kräver normalt inte att hela programmet rivs ned.

`azd env refresh` hämtar distributionsutdata för en åtkomlig miljö; det återskapar inte alla anpassade indata, synkroniserar inte hemligheter och ersätter inte konfigurationshantering.

## 9. Dokumentera din utgångspunkt

- [ ] Rätt miljö, prenumeration, region och modell verifierade.
- [ ] Etablering, distribution och nödvändiga konfigurationshookar slutförda utan olösta fel.
- [ ] Programåtkomst, chatt, hämtning och källhänvisningar kontrollerade.
- [ ] Agent/version och kunskapskälla identifierade.
- [ ] Förutsättningar för observerbarhet och eventuella återstående hinder dokumenterade.

Fortsätt till [Demontera en mall](3-Deconstruct-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->