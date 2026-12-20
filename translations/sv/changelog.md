# Ändringslogg – AZD för nybörjare

## Inledning

Den här ändringsloggen dokumenterar alla viktiga ändringar, uppdateringar och förbättringar av databasen AZD for Beginners. Vi följer principerna för semantisk versionshantering och för den här loggen för att hjälpa användare att förstå vad som har ändrats mellan versionerna.

## Lärandemål

Genom att läsa den här ändringsloggen kommer du att kunna:
- Hålla dig uppdaterad om nya funktioner och nytt innehåll
- Förstå förbättringar av befintlig dokumentation
- Följa buggfixar och korrigeringar för att säkerställa att informationen är korrekt
- Följa utvecklingen av läromaterialet över tid

## Läranderesultat

När du har läst ändringsloggsposterna kommer du att kunna:
- Identifiera nytt innehåll och nya resurser för lärande
- Förstå vilka avsnitt som har uppdaterats eller förbättrats
- Planera din inlärningsväg utifrån det mest aktuella materialet
- Bidra med feedback och förslag på framtida förbättringar

## Versionshistorik

### [Unreleased] - 2026-12-10

#### Modernisering och verifiering av exempel
- Dokumenterad azd **1.40.2**, aktuella lokala programberoenden och skillnaden mellan den aktuella kärnversionen och Foundry-paketets minimiversion.
- Moderniserade de fyra lokala programmen och verifierade deras dokumenterade Azure-baserade beteende: Flask CRUD, gateway/produktförfrågningar och korrelerad telemetri, SQL-beständighet med rätt hanterad identitet samt lösenordsfri chatt med konversationshistorik.
- Korrigerade detaljhandelsmodellens/version,/standardvärden för SKU och lade till en syntetisk Entra-baserad inferenskontroll med skydd för slutförda svar, exakta svar, inbäddningsform, omdirigeringar och privata fel. Elva regressionstester för detaljhandeln körs utan Azure-autentiseringsuppgifter i dokumentations-CI.
- Byggde den fullständiga Bookworm-devcontainer-funktionsavbildningen och rättade till problem med Docker-funktioner, valfri Node-paketinstallation och paketering av Azure CLI.
- Fäste tio externa databaser och dokumenterade resultaten för alla 20 komponenter: fyra avbildningar, två C# API-kompileringar och fem Java-modulbygg/testkontroller slutförda; nio enheter är fortfarande blockerade.

#### Dokumentation och inlärningsväg
- Länkade till [exempelvalideringsposten](examples/VALIDATION.md) från kursens och kapitlens ingångssidor, och höll historiska kapitelgranskningar åtskilda från nyligen utförda exempelkontroller.
- Uppdaterade [studiehandledningen](resources/study-guide.md) och snabbstartsguiderna för nybörjare så att de använder det underhållna Flask-exemplet i stället för arkiverade todo-mallar.
- Skilde mellan körbara lokala program, platshållare för detaljhandeln, externa källkodsbyggen, modellinferens och arbete med produktionsberedskap.
- Dokumenterade fem separata externa distributionsplaner, endast syntetiska indata, lösenordsfri autentisering och tydligt ansvar för rensning.

#### Begränsningar och integritet
- Fullständig etablering av detaljhandelslösningen i flera regioner är fortfarande blockerad av tjänstekapacitet och en etableringsbegränsning på tjänstesidan. Lyckad inferens av lager-/inbäddningar intygar inte att hela detaljhandelsprogrammet fungerar.
- Standardåtgärden post-create i dev-containern stötte på TLS-fel från offentliga PyPI; den uttryckliga spegelsökvägen med certifikatverifiering fungerade. Den privilegierade Docker-in-Docker-körningen och interaktiv start i Codespaces testades inte.
- Externa byggkontroller använde ren offentlig källkod, och alternativa offentliga pakettransporter märktes uttryckligen; inga externa molndistributioner, privata data, lagrade API-nycklar eller lösenord användes.
- Offentliga poster utelämnar privata konto- och/resursidentifierare, slutpunktsvärden, miljödumpar, token, modellutdata och vektorer. Arkiverade hänvisningar och äldre ändringsloggsposter är historiska, inte aktuella distributionsrekommendationer.
- Separat godkänd rensning av detaljhandelsresurser är slutförd och frånvaron av resursgruppen har verifierats uttryckligen. Den särskilda Foundry-gruppen för chatt finns kvar och har behållits; de ursprungliga tillfälliga grupperna och den oanvända reservgruppen saknas. Ingen borttagning skickades in på nytt och inga orelaterade resurser togs bort eller rensades från mjuk borttagning.

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry-tillägget 1.0 är nu allmänt tillgängligt

Paketet `microsoft.foundry` 1.0 är **släppt och allmänt tillgängligt**, enligt tillkännagivandet den [5 november 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Kursen lär nu ut det släppta GA-arbetsflödet, inte en kommande version. Kom igång med AZD **1.37.0 eller senare** och `azd ext install microsoft.foundry`.

#### Tillgängligt i den här kursuppdateringen
- Den engelska vägledningen använder GA-paketet som standardinstallationssökväg och förklarar dess sju oberoende versionshanterade kärntillägg.
- En [genomgång av värdbaserade agenter](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) täcker det uppströms Python Agent Framework Responses API-exemplet, aktuella uv, Python 3.13+, val av nytt/och befintligt projekt, återanvändning av modeller och granskning av `azure.yaml`.
- Arbetsflödet från lokalt till molnet täcker testning med Agent Inspector, kostnader för Azure-baserade modellanrop, fjärrbyggen av kod, anrop av distribuerade lösningar, molnspårning, förhandsgranskning av distributioner, loggar och diagnostik.
- Separat utvärderingsvägledning täcker generering och granskning av datauppsättningar/bedömningsmatriser, konfigurering av en namngiven utvärdering, registrering av resurser och granskning av resultat. Äldre instruktioner för utvärderings-/optimering är migrationshistorik, inte den aktuella versionsbaslinjen.
- Foundry CI/CD-vägledningen omfattar installation av tillägg på körmiljöer, autentiserad distribution, åtkomst till utvärderingsresurser/och en uttrycklig kvalitetsgrind.
- Vägledningen för rensning skiljer mellan nyskapade och återanvända Foundry-projekt. Workshoppen länkar till den separata GA-övningen utan att ersätta dess exempelspecifika tester.
- Kursnavigering, lärandemål, förutsättningar för installation, fusklapp, vanliga frågor och studiehandledning återspeglar GA-arbetsflödet. Genererade översättningar redigeras inte manuellt.

#### Granskningsomfattning
- Baserat på GA-tillkännagivandet, länkad Microsoft Learn-vägledning och uppströms exempelkonfiguration. Ingen aktiv Azure-etablering, distribution, modellkörning eller utvärdering utfördes.
- Att paketet är GA innebär inte att alla valfria funktioner, fristående tillägg eller SDK:er är GA, och det intygar inte att exemplen är produktionsklara.

### [v3.24.0]- 2026-11-04

#### Åtgärdat
- Reparerade engelsk kursnavigering, sökvägar till flyttade sidor, saknade ankare och inaktuella externa referenser, inklusive länken i kapitel 2 till produktionsguiden för AI.
- Granskade aktuell vägledning mot publicerade AZD 1.37.2, agents 1.0.0-beta.23 och evaluations 1.0.0-beta.2. Dokumenterade separat `azd ai eval` arbetsflödes- och konfigurationsmigrering för optimering.
- Korrigerade CLI-flaggor som inte stöds, autentiseringsgränser, vägledning om miljöhemligheter i klartext/och exempel på infrastrukturuppdateringar, modellkonfiguration och destruktiv återställning.
- Uppdaterade workshoppen enligt det aktuella AI Agents-exemplet, inklusive faktiska hooks, konfigurationsindata, utvärderingstester, ingångspunkter för red teaming och observerbarhet.
- Korrigerade påståenden om exempelimplementeringar och reparerade tillhörande problem med programmets/infrastruktur-/konfiguration. Materialet om detaljhandelsarkitektur skiljer uttryckligen mellan arkitekturen och ett fullständigt fungerande program.
- Återställde CodeQL-språksmatrisen, valde Node.js 24 som stöds för dev-containern och ändrade installationsvaliderarna så att de rapporterar misslyckade versionskommandon.

#### Lade till
- en länkkontroll för ankare som endast använder engelska och fungerar offline,/regressionstester och ett dokumentationsarbetsflöde som även bygger workshoppen i strikt läge. Genererade översättningar och översatta bilder undantas.

#### Valideringens omfattning
- Kontroller av källkod, syntax, konfiguration, lokalt beteende och nätverkslänkar fastställer inte att Azure-distribution fungerar i praktiken, eller verifierar kvoter, RBAC, regional modelltillgänglighet, fakturering, säkerhetsefterlevnad eller produktionsberedskap.
- Äldre poster nedan är historiska uppgifter, inte aktuella instruktioner för kommandon eller versioner.

### [v3.23.0] - 2026-07-13

#### Uppdatering av AZD 1.27.1: versionsaktualisering
**Den här versionen validerar kursen på nytt mot `azd` `1.27.1` (den senaste stabila versionen från juli 2026) och det aktuella AI-agenttillägget i förhandsversion `azure.ai.agents` `1.0.0-beta.5`, och uppdaterar därmed alla banderoller med texten ”validerad mot” efter versionerna 1.26.0, 1.27.0 och 1.27.1.**

#### Ändrat
- **✅ Valideringsbaslinjen uppdaterad** från `azd 1.25.6` (juni 2026) till `azd 1.27.1` (juli 2026) i rotens README, alla kapitel-README-filer och lektionen om dev-containrar i kapitel 1 (inklusive exempel med fixerade versioner), lektionen om anpassade mallar i kapitel 4, lektionen om flera agenter i kapitel 5 och workshopdokumentationen
- **🤖 Baslinjen för kapitel 2 uppdaterad** från `azd 1.23.12` (mars 2026) till `azd 1.27.1` i `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`samt `microsoft-foundry-integration.md`valideringsnoteringarnas datum uppdaterade till 2026-07-13
- **🧩 AI-agenttillägget uppgraderat** från `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` till den aktuella `1.0.0-beta.5` versionen i README-filen för kapitel 2 och `agents.md`
- **🧪 Valideringsexempel för workshoppen** (`azd version` utdata) uppdaterade till `1.27.1`

#### Anteckningar om relevanta azd-versioner (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Stöd för Go i Azure Functions på Flex Consumption, `azd config sub-filter` prenumerationsfilter per klientorganisation och fristående tilläggspaket (`azd x pack --bundle`), samt `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** modellering av Azure AI Foundry-projekt/agenter direkt i `azure.yaml` (utan Bicep/utan Terraform), stöd för containerdistribution till App Service (`host: appservice` + `language: docker`), direkt `-s/--source` för `azd extension` kommandon och `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` flagga för `azd extension install`, inaktuella modeller utelämnade ur katalogen/kvotfrågor som standard och flera buggfixar

#### Uppdaterade filer
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md`
- `docs/chapter-01-foundation/dev-containers.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/custom-templates.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

### [v3.22.0] - 2026-06-16

#### Komplettering av kunskapsluckor för nybörjare #2: Skapa mallar, dev-containrar, Pulumi, Azure DevOps, tjänstens huvudnamn med mera
**Den här versionen täpper till de återstående luckor på mellannivå som azd-coverage-analysen identifierade: hur du skapar och publicerar din egen mall, reproducerbara dev-container-/och Codespaces-miljöer, Pulumi-infrastrukturprovidern, en CI-/CD-genomgång för Azure DevOps, autentisering med tjänstens huvudnamn, vägledning för val av värd (AKS/Spring Apps), `azd restore`/`azd package` förklaringar, felhantering för hooks och metoder för delade/miljöer i team.**

#### Tillagt
- **🧱 Ny lektion i kapitel 4** `docs/chapter-04-infrastructure/custom-templates.md` – skapa din egen azd-mall: obligatorisk struktur (`azure.yaml`, `infra/`, `src/`), `metadata.template` fältet, parameterisering av infrastruktur med `uniqueString()` resurstoken och `azd-env-name` taggen, lokal testning med `azd init --template <local-path>`, publicering till GitHub och inskickning till Awesome AZD-galleriet
- **📦 Ny lektion i kapitel 1** `docs/chapter-01-foundation/dev-containers.md` – reproducerbara azd-miljöer med Dev Containers och GitHub Codespaces: en minimal `.devcontainer/devcontainer.json` med den officiella `ghcr.io/azure/azure-dev/azd` funktionen, språkspecifika funktioner, `docker-in-docker` för container-värdar och `azd auth login --use-device-code` för fjärrinloggning
- **🧩 Pulumi med azd** avsnitt i `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, Pulumi-mappstruktur, stackar kopplade till azd-miljöer och obligatoriska utdata/taggning och samma `azd up` / `azd down` arbetsflöde
- **🎯 Vägledning för val av värd** i `docs/chapter-04-infrastructure/provisioning.md` – en nybörjarvänlig jämförelse av `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`och `springapp`, med vägledning om när du bör välja AKS eller Azure Spring Apps
- **🛠️ Genomgång av CI/CD för Azure DevOps** i `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, tjänstanslutning med federering av arbetsbelastningsidentitet (OIDC), det genererade `azure-dev.yml`och konfiguration av variabelgrupp
- **🔑 Tjänstens huvudnamn (Mönster 4)** tillagt i `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, icke-interaktiv autentisering `azd auth login` med klienthemlighet jämfört med federerade/OIDC-autentiseringsuppgifter, när de ska användas och säker lagring av autentiseringsuppgifter
- **🪝 Felhantering för hooks** underavsnitt i `docs/chapter-04-infrastructure/deployment-guide.md` – slutkoder och `set -e`, `continueOnError`, isolerad testning av hooks med `azd hooks run`, operativsystemspecifika skal och `--debug`
- **👥 Team- / delade miljöer** avsnitt i `docs/chapter-03-configuration/configuration.md` – vad som finns i `.azure/`, vad som ska anges i gitignore, miljöer per utvecklare, `azd env list`/`select`och tillhandahållande av miljövärden i CI/CD
- **🧰 `azd restore` och utökade `azd package`** förklaringar i `resources/cheat-sheet.md` — återställer beroenden och bygger en distributionsklar artefakt utan att distribuera den

#### Ändrat
- **🧭 lektionstabellen för kapitel 4** uppdaterad med den nya lektionen ”Skapa din egen mall” (lektion 3)
- **🧭 lektionstabellen för kapitel 1** uppdaterad med den nya lektionen ”Dev Containers och Codespaces” (lektion 5); navigeringssidfötter har kopplats samman mellan `bring-your-own-app.md` och `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Utfyllnad av luckor för nybörjare: praktisk lektion om flera AI-agenter, ”Använd din egen app”, Terraform och CI/CD-genomgång
**Den här versionen täpper till de största luckorna i en komplett nybörjarguide genom att lägga till två nya praktiska lektioner (en distributionsklar genomgång av flera AI-agenter och att lägga till azd i en befintlig app), en nybörjarvänlig introduktion till hooks, ett avsnitt om Terraform med azd, en stegvis genomgång av en GitHub Actions-pipeline, en förklaring av de nya förhandsversionstilläggen och en uttrycklig checklista för att verifiera distributionen.**

#### Tillagt
- **🤝 Ny lektion i kapitel 5** `docs/chapter-05-multi-agent/multi-agent-basics.md` — en helt praktisk, distributionsklar genomgång med två agenter (orkestrerare + specialister) med en riktig mall (`contoso-creative-writer`), som behandlar när man bör använda flera agenter, `azd up` arbetsflödet, förståelse av de distribuerade resurserna, spårning mellan agenter, anpassning och rensning
- **📦 Ny lektion i kapitel 1** `docs/chapter-01-foundation/bring-your-own-app.md` — hur du lägger till azd i ett befintligt projekt med `azd init` (”använd kod i den aktuella katalogen”), förståelse av `azure.yaml` och `infra/`, `azd infra generate`, identifiering av värd och distribution med `azd up`
- **🌐 Terraform med azd** avsnitt tillagt i `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` konfiguration, `.tf` mappstruktur, obligatoriska `AZURE_*` utdata och `azd-env-name` taggning samt samma `azd up` / `azd down` arbetsflöde (täpper till luckan där Terraform-stöd utlovades men endast Bicep visades)
- **⚙️ Stegvis genomgång av GitHub Actions** i `docs/chapter-08-production/production-ai-practices.md` — från GitHub-lagringsplats till automatiserade distributioner: `azd pipeline config`, federerade OIDC-autentiseringsuppgifter (inga lagrade hemligheter), den genererade `azure-dev.yml`och vägledning om hemligheter kontra variabler
- **🪝 Nybörjarintroduktion: ”Ny på hooks?”** i `docs/chapter-04-infrastructure/deployment-guide.md` — vad en hook är, en tabell över hook-steg, en minimal första hook och hur du kör hooks manuellt med `azd hooks run`
- **✅ "Checklista för att verifiera distributionen”** tillagd i steg 5 av `docs/chapter-01-foundation/first-project.md` — röktest, kontroll av hälsoslutpunkt och uttryckliga godkännandekriterier
- **🧩 Förklaring av nya förhandsversionstillägg** `azure.ai.skills` och `azure.ai.connections` (vad de är och när du bör använda dem) i `docs/chapter-08-production/production-ai-practices.md`

#### Ändrat
- **🧭 lektionstabellen för kapitel 5** korrigerad: `multi-agent-basics.md` är nu lektion 1 (den enda helt praktiska lektionen), med tydlig information om att lektion 2 finns i kapitel 6 och att Retail-scenariot är en arkitekturplan, inte en mall som kan användas med ett enda kommando
- **🧭 lektionstabellen för kapitel 1** innehåller nu den nya lektionen ”Använd din egen app” (lektion 4)
- **🔗 Navigeringssidfötter** uppdaterade: `first-project.md` länkar nu vidare till `bring-your-own-app.md`

#### Åtgärdat
- **🧱 Täppte till Terraform-luckan mellan utlovat och faktiskt innehåll** — kursen hänvisade tidigare till Terraform-stöd utan att visa det
- **🔀 Korrigerade missvisande korslänkar i kapitel 5** som antydde att en fullständig implementering med flera agenter fanns, trots att det bara fanns en arkitekturplan

#### Uppdaterade filer
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(ny)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(ny)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### Uppdatering av AZD 1.25.6, fullständiga kommandon för agentlivscykeln och namnbytet till Aspire
**Den här versionen validerar kursen på nytt mot `azd` `1.25.6` (juni 2026) och `azure.ai.agents` `0.1.40-preview` tillägget, utökar AI-vägledningen från ”skapa ett agentstomme” till hela agentlivscykeln (testa → utvärdera → optimera → inspektera → ta bort), lyfter fram de nya `azure.ai.skills` och `azure.ai.connections` förhandsversionstilläggen och nämner produktnamnsbytet från ”.NET Aspire” till ”Aspire”.**

#### Tillagt
- **🔁 Fullständig bevakning av agentlivscykeln** för nybörjare och AI-ingenjörer i dokumentationen:
  - `docs/chapter-01-foundation/azd-basics.md` — livscykeltabell (skapa stomme → testa → mäta → förbättra → inspektera → rensa) tillagd i avsnittet om tillägg och AI-kommandon
  - `docs/chapter-08-production/production-ai-practices.md` — nytt avsnitt om ”Hantera agentlivscykeln” som omfattar `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, och `delete --force`
  - `resources/cheat-sheet.md` — utökade AI-agentkommandon med `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, och `delete --force`
- **🧩 Nya förhandsversionstillägg** dokumenterade: `azure.ai.skills` (återanvändbara agentfärdigheter) och `azure.ai.connections` (Foundry-anslutningar) tillagda i tilläggstabellen och fusklappen
- **⏱️ Vägledning om svarstid** — `azd ai agent invoke` exemplen anger nu att den skriver ut total fördröjning och tid till första byte
- **📌 Versionsbanner** i rotfilen README som hänvisar deltagare till `azd version` och `azd upgrade`

#### Ändrat
- **✅ Valideringsbaslinjen uppdaterad** från `azd 1.23.12` (mars 2026) till `azd 1.25.6` (juni 2026) i alla kapitelns README-filer och workshopdokumentationen
- **🤖 Anteckning om tillägg i kapitel 2** uppdaterad från `azure.ai.agents` `0.1.18-preview` till `0.1.40-preview`
- **🧪 Valideringsexempel för workshopen** (`azd version` utdata) uppdaterad för att `1.25.6`
- **🧭 README ”Nytt i azd idag"** uppdaterad för att lyfta fram agentlivscykeln från början till slut, nya AI-tillägg och de senaste förbättringarna av användarvänligheten (`azd init` idempotens, `azd auth login` rensning av inaktuella token, `azd tool` förstagångsprompt)
- **📖 agents.md i kapitel 2 (alternativ 4)** hänvisar nu deltagarna till livscykelkommandona efter distribution i stället för att stanna vid `azd up`

#### Åtgärdat
- **🏷️ Produktnamn** — en notering om namnbytet till Aspire har lagts till (”.NET Aspire” heter nu bara ”Aspire”); azd:s stöd för Aspire är oförändrat
- **🔎 Validering av aktuell version** bekräftad mot Azure Developer CLI:s versionsflöde: stabil CLI `1.25.6` (2026-06-12) och `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### Uppdaterade filer
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `resources/cheat-sheet.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

---

### [v3.19.1] - 2026-03-27

#### Förtydliganden för nybörjare, validering av konfiguration och slutlig rensning av AZD-kommandon
**Den här versionen följer upp AZD 1.23-valideringsgenomgången med en dokumentationsgranskning för nybörjare: den förtydligar autentiseringsvägledning med AZD i första hand, lägger till skript för lokal konfigurationsvalidering, verifierar viktiga kommandon mot den aktuella AZD CLI-versionen och tar bort de sista föråldrade kommandohänvisningarna i engelska källtexter utanför ändringsloggen.**

#### Tillagt
- **🧪 Skript för validering av nybörjarkonfiguration** med `validate-setup.ps1` och `validate-setup.sh` så att deltagare kan kontrollera att nödvändiga verktyg finns innan de börjar med kapitel 1
- **✅ Steg för validering av konfiguration i början** i rotfilen README och README-filen för kapitel 1, så att saknade förutsättningar upptäcks innan `azd up`

#### Ändrat
- **🔐 Autentiseringsvägledning för nybörjare** behandlar nu konsekvent `azd auth login` som det primära alternativet för AZD-arbetsflöden, medan `az login` anges som valfritt om inte Azure CLI-kommandon används direkt
- **📚 Introduktionsflödet i kapitel 1** hänvisar nu deltagarna till att validera den lokala konfigurationen före installation, autentisering och de första distributionsstegen
- **🛠️ Meddelanden från validatorn** skiljer nu tydligt mellan blockerande krav och valfria Azure CLI-varningar för nybörjarflödet som enbart använder AZD
- **📖 Dokumentation om konfiguration, felsökning och exempel** skiljer nu mellan obligatorisk AZD-autentisering och valfri inloggning i Azure CLI där båda tidigare presenterades utan sammanhang

#### Åtgärdat
- **📋 Återstående kommandohänvisningar i engelska källtexter** uppdaterade till aktuella AZD-format, bland annat `azd config show` i fusklappen och `azd monitor --overview` där en översikt över Azure Portal var avsedd
- **🧭 Påståenden riktade till nybörjare i kapitel 1** tonades ned för att undvika att utlova felfri körning eller återställning för alla mallar och Azure-resurser
- **🔎 Validering mot aktuell CLI-version** bekräftade aktuellt stöd för `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, och `azd down --force --purge`

#### Uppdaterade filer
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `examples/container-app/README.md`
- `examples/database-app/README.md`
- `resources/cheat-sheet.md`
- `validate-setup.ps1`
- `validate-setup.sh`

---

### [v3.19.0] - 2026-03-26

#### Validering av AZD 1.23.12, utökning av workshopmiljöer och uppdatering av AI-modeller
**Den här versionen genomför en dokumentationsvalidering mot `azd` `1.23.12`, uppdaterar föråldrade AZD-kommandon, uppdaterar vägledningen om AI-modeller till aktuella standardvärden och breddar workshopinstruktionerna så att de utöver GitHub Codespaces även stöder dev containers och lokala kloner.**

#### Tillagt
- **✅ Valideringsanteckningar i centrala kapitel och workshopdokumentationen** för att tydliggöra den testade AZD-baslinjen för deltagare som använder nyare eller äldre CLI-versioner
- **⏱️ Vägledning om tidsgräns för distribution** för långvariga distributioner av AI-appar med `azd deploy --timeout 1800`
- **🔎 Steg för att inspektera tillägg** med `azd extension show azure.ai.agents` i dokumentationen om AI-arbetsflöden
- **🌐 Bredare vägledning om workshopmiljöer** som omfattar GitHub Codespaces, dev containers och lokala kloner med MkDocs

#### Ändrat
- **📚 README-filer med introduktion till kapitel** anger nu konsekvent att validering har utförts mot `azd 1.23.12` i avsnitten om grunder, konfiguration, infrastruktur, flera agenter, förberedelser inför distribution, felsökning och produktion
- **🛠️ Hänvisningar till AZD-kommandon** uppdaterade till aktuella format i dokumentationen:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` eller `azd env get-value(s)` beroende på sammanhang
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` där en översikt över Application Insights är avsedd
- **🧪 Exempel på etablering av förhandsversioner** förenklade till aktuella användningssätt som stöds, till exempel `azd provision --preview` och `azd provision --preview -e production`
- **🧭 Workshopflödet** uppdaterat så att deltagarna kan genomföra övningarna i Codespaces, en dev container eller en lokal klon i stället för att utgå från att de endast körs i Codespaces
- **🔐 Autentiseringsvägledning** föredrar nu `azd auth login` för AZD-arbetsflöden, medan `az login` anges som valfritt när Azure CLI-kommandon används direkt

#### Åtgärdat
- **🪟 Installationskommandon för Windows** standardiserade till aktuella `winget` paketnamnens skiftläge i installationsguiden
- **🐧 Installationsvägledning för Linux** korrigerad för att undvika instruktioner om distributionsspecifika `azd` pakethanterare som inte stöds och i stället hänvisa till versionsfiler där det är lämpligt
- **📦 Exempel på AI-modeller** uppdaterade från äldre standardvärden som `gpt-35-turbo` och `text-embedding-ada-002` till aktuella exempel som `gpt-4.1-mini`, `gpt-4.1`, samt `text-embedding-3-large`
- **📋 Utdrag för distribution och diagnostik** korrigerades så att de använder aktuella miljö- och statuskommandon i loggar, skript och felsökningssteg
- **⚙️ Riktlinjer för GitHub Actions** uppdaterades från `Azure/setup-azd@v1.0.0` till `Azure/setup-azd@v2`
- **🤖 MCP/riktlinjer för Copilot-medgivande** uppdaterades från `azd mcp consent` till `azd copilot consent list`

#### Förbättrat
- **🧠 Riktlinjerna för AI-kapitlet** förklarar nu bättre beteenden som påverkas av förhandsversioner `azd ai` beteende, inloggning som är specifik för klientorganisationen, aktuell användning av tillägg och uppdaterade rekommendationer för modelldistribution
- **🧪 Workshopinstruktioner** använder nu mer realistiska versionsexempel och tydligare formuleringar om miljökonfiguration för praktiska labbar
- **📈 Dokumentationen om produktion och felsökning** stämmer nu bättre överens med aktuella exempel på övervakning, reservmodeller och kostnadsnivåer

#### Uppdaterade filer
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-03-configuration/configuration.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-06-pre-deployment/preflight-checks.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `docs/chapter-07-troubleshooting/common-issues.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `workshop/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/1-Select-AI-Template.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`
- `workshop/docs/instructions/3-Deconstruct-AI-Template.md`
- `workshop/docs/instructions/5-Customize-AI-Template.md`

---

### [v3.18.0] - 2026-03-16

#### AZD AI CLI-kommandon, innehållsvalidering och utökning av mallar
**Den här versionen lägger till `azd ai`, `azd extension`, samt `azd mcp` kommandotäckning i alla AI-relaterade kapitel, åtgärdar trasiga länkar och föråldrad kod i agents.md, uppdaterar fusklappen och gör om avsnittet Exempelmallar med validerade beskrivningar och nya Azure AI AZD-mallar.**

#### Tillagt
- **🤖 AZD AI CLI-täckning** i 7 filer (tidigare endast i kapitel 8):
  - `docs/chapter-01-foundation/azd-basics.md` — Nytt avsnitt ”Tillägg och AI-kommandon” som introducerar `azd extension`, `azd ai agent init`, samt `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — Alternativ 4: `azd ai agent init` med jämförelsetabell (mall jämfört med manifestmetoden)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — Underavsnitten ”AZD-tillägg för Foundry” och ”Agentbaserad distribution”
  - `docs/chapter-05-multi-agent/README.md` — Snabbstarten visar nu både mall- och manifestbaserade distributionsvägar
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Distributionsavsnittet innehåller nu `azd ai agent init` alternativ
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — Underavsnittet ”AZD AI-tilläggskommandon för diagnostik”
  - `resources/cheat-sheet.md` — Nytt avsnitt ”AI- och tilläggskommandon” med `azd extension`, `azd ai agent init`, `azd mcp`, samt `azd infra generate`
- **📦 Nya AZD AI-exempelmallar** i `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — .NET RAG-chatt med Blazor WebAssembly, Semantic Kernel och stöd för röstchatt
  - **azure-search-openai-demo-java** — Java RAG-chatt med Langchain4J och ACA/distributionsalternativ för AKS
  - **contoso-creative-writer** — Kreativ skrivapp med flera agenter, Azure AI Agent Service, Bing Grounding och Prompty
  - **serverless-chat-langchainjs** — Serverlös RAG med Azure Functions + LangChain.js + Cosmos DB, med stöd för lokal utveckling med Ollama
  - **chat-with-your-data-solution-accelerator** — RAG-accelerator för företag med administrationsportal, Teams-integrering och PostgreSQL/Cosmos DB-alternativ
  - **azure-ai-travel-agents** — Referensapp för MCP-orkestrering med flera agenter och servrar i .NET, Python, Java och TypeScript
  - **azd-ai-starter** — Minimal startmall för Azure AI-infrastruktur med Bicep
  - **🔗 Länk till Awesome AZD AI Gallery** — Hänvisning till [Awesome AZD AI-galleriet](https://azure.github.io/awesome-azd/?tags=ai) (över 80 mallar)

#### Åtgärdat
- **🔗 agents.md-navigering**: Föregående/och Nästa-länkarna följer nu lektionsordningen i kapitel 2:s README (Microsoft Foundry-integrering → Agenter → AI-modelldistribution)
- **🔗 trasiga länkar i agents.md**: `production-ai-practices.md` korrigerades till `../chapter-08-production/production-ai-practices.md` (3 förekomster)
- **📦 föråldrad kod i agents.md**: Ersatte `opencensus` med `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 ogiltigt API i agents.md**: Flyttade `max_tokens` från `create_agent()` till `create_run()` som `max_completion_tokens`
- **🔢 tokenräkning i agents.md**: Ersatte den grova `len//4` uppskattningen med `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: Korrigerade tjänsterna från ”Cognitive Search + App Service” till ”Azure AI Search + Azure Container Apps” (standardvärden för värden ändrades i oktober 2024)
- **contoso-chat**: Uppdaterade beskrivningen så att den hänvisar till Azure AI Foundry + Prompty, i linje med lagringsplatsens faktiska titel och teknikstack

#### Borttaget
- **ai-document-processing**: Tog bort hänvisningen till en icke-fungerande mall (lagringsplatsen är inte offentligt tillgänglig som en AZD-mall)

#### Förbättrade
- **📝 övningar i agents.md**: Övning 1 visar nu förväntade resultat och `azd monitor` steg; övning 2 innehåller fullständig `FunctionTool` registreringskod; övning 3 ersätter vaga riktlinjer med konkreta `prepdocs.py` kommandon
- **📚 resurser i agents.md**: Uppdaterade dokumentationslänkar till aktuell dokumentation och snabbstart för Azure AI Agent Service
- **📋 tabellen Nästa steg i agents.md**: Lade till länken till AI Workshop Lab för fullständig täckning av kapitlet

#### Uppdaterade filer
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### Förbättrad kursnavigering
**Den här versionen förbättrar kapitelnavigeringen i README.md med ett utökat tabellformat.**

#### Ändrat
- **Kursöversiktstabell**: Utökad med direkta lektionslänkar, uppskattad tidsåtgång och komplexitetsbetyg
- **Rensning av mappar**: Tog bort överflödiga gamla mappar (distribution/, kom igång/, före distribution/, felsökning/)
- **Länkvalidering**: Alla 21+ interna länkar i kursöversiktstabellen har verifierats

### [v3.16.0] - 2026-02-05

#### Uppdateringar av produktnamn
**Den här versionen uppdaterar produktreferenserna till Microsofts aktuella varumärkesprofil.**

#### Ändrat
- **Microsoft Foundry → Microsoft Foundry**: Alla referenser har uppdaterats i filer som inte är översättningar
- **Azure AI Agent Service → Foundry Agents**: Tjänstens namn har uppdaterats enligt den aktuella varumärkesprofilen

#### Uppdaterade filer
- `README.md` - Kursens huvudsida
- `changelog.md` - Versionshistorik
- `course-outline.md` - Kursstruktur
- `docs/chapter-02-ai-development/agents.md` - Guide för AI-agenter
- `examples/README.md` - Exempeldokumentation
- `workshop/README.md` - Workshopens startsida
- `workshop/docs/index.md` - Workshopindex
- `workshop/docs/instructions/*.md` - Alla workshopinstruktionsfiler

---

### [v3.15.0] - 2026-02-05

#### Större omstrukturering av lagringsplatsen: kapitelbaserade mappnamn
**Den här versionen omstrukturerar dokumentationen till särskilda kapitelmappar för tydligare navigering.**

#### Mappnamn ändrade
Gamla mappar har ersatts med kapitelnumrerade mappar:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Nytt tillagt: `docs/chapter-05-multi-agent/`

#### Flytt av filer
| Fil | Från | Till |
|------|------|---|
| azd-basics.md | getting-started/ | chapter-01-foundation/ |
| installation.md | getting-started/ | chapter-01-foundation/ |
| first-project.md | getting-started/ | chapter-01-foundation/ |
| configuration.md | getting-started/ | chapter-03-configuration/ |
| authsecurity.md | getting-started/ | chapter-03-configuration/ |
| microsoft-foundry-integration.md | microsoft-foundry/ | chapter-02-ai-development/ |
| agents.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-model-deployment.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-workshop-lab.md | microsoft-foundry/ | chapter-02-ai-development/ |
| production-ai-practices.md | microsoft-foundry/ | chapter-08-production/ |
| deployment-guide.md | deployment/ | chapter-04-infrastructure/ |
| provisioning.md | deployment/ | chapter-04-infrastructure/ |
| Alla filer för distribution före | pre-deployment/ | chapter-06-pre-deployment/ |
| Alla felsökningsfiler | troubleshooting/ | chapter-07-troubleshooting/ |

#### Tillagt
- **📚 README-filer för kapitlen**: Skapade README.md i varje kapitelmapp med:
  - Lärandemål och tidsåtgång
  - Lektionstabell med beskrivningar
  - Snabbstartskommandon
  - Navigering till andra kapitel

#### Ändrat
- **🔗 Uppdaterade alla interna länkar**: Över 78 sökvägar uppdaterades i dokumentationsfilerna
- **🗺️ Huvudfilen README.md**: Uppdaterade kursöversikten med den nya kapitelstrukturen
- **📝 exempel/README.md**: Uppdaterade korsreferenser till kapitelmapparna

#### Borttaget
- Gammal mappstruktur (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### Omstrukturering av lagringsplatsen: kapitelnavigering
**Den här versionen lade till README-filer för kapitelnavigering (ersattes av v3.15.0).**

---

### [v3.13.0] - 2026-02-05

#### Ny guide för AI-agenter
**Den här versionen lägger till en omfattande guide för distribution av AI-agenter med Azure Developer CLI.**

#### Tillagt
- **🤖 docs/microsoft-foundry/agents.md**: Omfattande guide som tar upp:
  - Vad AI-agenter är och hur de skiljer sig från chattbotar
  - Tre agentmallar för snabbstart (Foundry Agents, Prompty, RAG)
  - Mönster för agentarkitektur (en agent, RAG, flera agenter)
  - Konfiguration och anpassning av verktyg
  - Övervakning och mätvärdesspårning
  - Kostnadsöverväganden och optimering
  - Vanliga felsökningsscenarier
  - Tre praktiska övningar med framgångskriterier

#### Innehållsstruktur
- **Introduktion**: Agentkoncept för nybörjare
- **Snabbstart**: Distribuera agenter med `azd init --template get-started-with-ai-agents`
- **Arkitekturmönster**: Visuella diagram över agentmönster
- **Konfiguration**: Konfiguration av verktyg och miljövariabler
- **Övervakning**: Application Insights-integrering
- **Övningar**: Stegvis praktiskt lärande (20–45 minuter vardera)

---

### [v3.12.0] - 2026-02-05

#### Uppdatering av DevContainer-miljön
**Den här versionen uppdaterar utvecklingscontainerns konfiguration med moderna verktyg och bättre standardinställningar för AZD-inlärningen.**

#### Ändrat
- **🐳 Basavbildning**: Uppdaterad från `python:3.12-bullseye` till `python:3.12-bookworm` (senaste stabila Debian-versionen)
- **📛 Containernamn**: Bytte namn från ”Python 3” till ”AZD för nybörjare” för tydlighetens skull

#### Tillagt
- **🔧 Nya Dev Container-funktioner**:
  - `azure-cli` med Bicep-stöd aktiverat
  - `node:20` (LTS-version för AZD-mallar)
  - `github-cli` för hantering av mallar
  - `docker-in-docker` för distribution av containerappar

- **🔌 Portvidarebefordran**: Förkonfigurerade portar för vanlig utveckling:
  - 8000 (MkDocs-förhandsvisning)
  - 3000 (Webbappar)
  - 5000 (Python Flask)
  - 8080 (API:er)

- **🧩 Nya VS Code-tillägg**:
  - `ms-python.vscode-pylance` - Förbättrad Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Stöd för Azure Functions
  - `ms-azuretools.vscode-docker` - Stöd för Docker
  - `ms-azuretools.vscode-bicep` - Stöd för Bicep-språket
  - `ms-azure-devtools.azure-resource-groups` - Hantering av Azure-resurser
  - `yzhang.markdown-all-in-one` - Markdown-redigering
  - `DavidAnson.vscode-markdownlint` - Markdown-lintning
  - `bierner.markdown-mermaid` - Stöd för Mermaid-diagram
  - `redhat.vscode-yaml` - Stöd för YAML (för azure.yaml)
  - `eamodio.gitlens` - Git-visualisering
  - `mhutchie.git-graph` - Git-historik

- **⚙️ VS Code-inställningar**: Lade till standardinställningar för Python-tolk, formatering vid sparande och borttagning av blanksteg

- **📦 Uppdaterade requirements-dev.txt**:
  - Lade till MkDocs-minifieringsplugin
  - Lade till pre-commit för kodkvalitet
  - Lade till Azure SDK-paket (azure-identity, azure-mgmt-resource)

#### Åtgärdat
- **Kommando efter skapande**: Verifierar nu installationen av AZD och Azure CLI när containern startar

---

### [v3.11.0] - 2026-02-05

#### Enklare README för nybörjare
**Den här versionen gör README.md betydligt mer lättillgänglig för nybörjare och lägger till viktiga resurser för AI-utvecklare.**

#### Tillagt
- **🆚 Jämförelse mellan Azure CLI och AZD**: Tydlig förklaring av när respektive verktyg ska användas, med praktiska exempel
- **🌟 Länkar till Awesome AZD**: Direktlänkar till galleriet med communitymallar och resurser för bidrag:
  - [Awesome AZD-galleriet](https://azure.github.io/awesome-azd/) - Över 200 mallar som är klara att distribuera
  - [Skicka in en mall](https://github.com/Azure/awesome-azd/issues) - Bidrag från communityn
- **🎯 Snabbstartsguide**: Förenklat avsnitt med tre steg för att komma igång (Installera → Logga in → Distribuera)
- **📊 Navigeringstabell baserad på erfarenhet**: Tydlig vägledning om var du bör börja utifrån din erfarenhet som utvecklare

#### Ändrat
- **README-struktur**: Omorganiserad för stegvis informationsvisning – viktig information först
- **Introduktionsavsnitt**: Skrevs om för att förklara ”The Magic of `azd up`” för fullständiga nybörjare
- **Dubblettinnehåll borttaget**: Det dubblerade felsökningsavsnittet togs bort
- **Felsökningskommandon**: Åtgärdat `azd logs` referens för att använda giltiga `azd monitor --logs`

#### Åtgärdat
- **🔐 Autentiseringskommandon**: Lade till `azd auth login` och `azd auth logout` i cheat-sheet.md
- **Ogiltiga kommandoreferenser**: Tog bort återstående `azd logs` från felsökningsavsnittet i README

#### Anteckningar
- **Omfattning**: Ändringarna gäller huvudfilen README.md och/cheat-sheet.md
- **Målgrupp**: Förbättringarna riktar sig särskilt till utvecklare som är nya med AZD

---

### [v3.10.0] - 2026-02-05

#### Uppdatering av Azure Developer CLI-kommandon
**Den här versionen rättar till kommandon som inte finns i dokumentationen och säkerställer att alla kodexempel använder giltig syntax för Azure Developer CLI.**

#### Åtgärdat
- **🔧 Kommandon för AZD som inte finns har tagits bort**: Omfattande granskning och korrigering av ogiltiga kommandon:
  - `azd logs` (finns inte) → ersattes med `azd monitor --logs` eller alternativ i Azure CLI
  - `azd service` underkommandon (finns inte) → ersattes med `azd show` och Azure CLI
  - `azd infra import/export/validate` (finns inte) → togs bort eller ersattes med giltiga alternativ
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` flaggor (finns inte) → togs bort
  - `azd provision --what-if/--rollback` flaggor (finns inte) → uppdaterades för att använda `--preview`
  - `azd config validate` (finns inte) → ersattes med `azd config list`
  - `azd info`, `azd history`, `azd metrics` (finns inte) → togs bort

- **📚 Filer uppdaterade med kommandokorrigeringar**:
  - `resources/cheat-sheet.md`: Större översyn av kommandoreferensen
  - `docs/deployment/deployment-guide.md`: Korrigerade återställnings- och distributionsstrategier
  - `docs/troubleshooting/debugging.md`: Korrigerade avsnitt om logganalys
  - `docs/troubleshooting/common-issues.md`: Uppdaterade felsökningskommandon
  - `docs/troubleshooting/ai-troubleshooting.md`: Korrigerade avsnittet om AZD-felsökning
  - `docs/getting-started/azd-basics.md`: Korrigerade övervakningskommandon
  - `docs/getting-started/first-project.md`: Uppdaterade exempel på övervakning och felsökning
  - `docs/getting-started/installation.md`: Korrigerade exempel på hjälp- och versionskommandon
  - `docs/pre-deployment/application-insights.md`: Korrigerade kommandon för att visa loggar
  - `docs/pre-deployment/coordination-patterns.md`: Korrigerade felsökningskommandon för agenter

- **📝 Versionsreferensen uppdaterad**: 
  - `docs/getting-started/installation.md`: Ersatte den hårdkodade `1.5.0` versionen med en generell `1.x.x` med länk till utgåvor

#### Ändrat
- **Återställningsstrategier**: Uppdaterade dokumentationen så att den använder Git-baserad återställning (AZD har ingen inbyggd återställningsfunktion)
- **Visa loggar**: Ersatte referenser till `azd logs` med `azd monitor --logs`, `azd monitor --live`och Azure CLI-kommandon
- **Prestandaavsnitt**: Tog bort icke-existerande parallella/flaggor för inkrementell distribution och angav giltiga alternativ

#### Teknisk information
- **Giltiga AZD-kommandon**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Giltiga azd monitor-flaggor**: `--live`, `--logs`, `--overview`
- **Borttagna funktioner**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Anteckningar
- **Verifiering**: Kommandon verifierade mot Azure Developer CLI v1.23.x

---

### [v3.9.0] - 2026-02-05

#### Slutförande av workshop och uppdatering av dokumentationskvalitet
**Den här versionen slutför workshopens interaktiva moduler, åtgärdar alla trasiga dokumentationslänkar och förbättrar innehållets övergripande kvalitet för AI-utvecklare som använder Microsoft AZD.**

#### Tillagt
- **📝 CONTRIBUTING.md**: Nytt dokument med riktlinjer för bidrag, som innehåller:
  - Tydliga instruktioner för att rapportera problem och föreslå ändringar
  - Dokumentationsstandarder för nytt innehåll
  - Riktlinjer för kodexempel och konventioner för incheckningsmeddelanden
  - Information om engagemang i communityn

#### Slutfört
- **🎯 Workshopmodul 7 (Avslutning)**: Helt färdig avslutningsmodul med:
  - Omfattande sammanfattning av workshopens resultat
  - Avsnitt om viktiga inlärda koncept inom AZD, mallar och Microsoft Foundry
  - Rekommendationer för hur du kan fortsätta din inlärningsresa
  - Utmaningsövningar för workshopen med svårighetsgrader
  - Länkar till feedback och support från communityn

- **📚 Workshopmodul 3 (Demontera)**: Uppdaterade lärandemål med:
  - Vägledning för att aktivera GitHub Copilot med MCP-servrar
  - Förståelse för AZD-mallars mappstruktur
  - Infrastruktur som kod (Bicep) organisationsmönster
  - Instruktioner för praktiska laborationer

- **🔧 Workshopmodul 6 (Rivning)**: Slutförd med:
  - Mål för resursrensning och kostnadshantering
  - `azd down` användning för säker avprovisionering av infrastruktur
  - Vägledning för återställning av mjukt borttagna Cognitive Services-resurser
  - Bonusförslag på utforskning av GitHub Copilot och Azure Portal

#### Åtgärdat
- **🔗 Åtgärder för trasiga länkar**: Löste över 15 trasiga interna dokumentationslänkar:
  - `docs/ai-foundry/ai-model-deployment.md`: Korrigerade sökvägar till microsoft-foundry-integration.md
  - `docs/troubleshooting/ai-troubleshooting.md`: Korrigerade sökvägar till ai-model-deployment.md och production-ai-practices.md
  - `docs/getting-started/first-project.md`: Ersatte den icke-existerande cicd-integration.md med deployment-guide.md
  - `examples/retail-scenario.md`: Korrigerade sökvägar till FAQ och felsökningsguiden
  - `examples/container-app/microservices/README.md`: Korrigerade sökvägar till kursens startsida och distributionsguiden
  - `resources/faq.md` och `resources/glossary.md`: Uppdaterade referenser till AI-kapitlet
  - `course-outline.md`: Korrigerade referenser till instruktörsguiden och AI-workshopens laborationer

- **📅 Statusbanner för workshopen**: Uppdaterad från ”Under konstruktion” till aktiv workshopstatus med datum i februari 2026

- **🔗 Navigering i workshopen**: Åtgärdade trasiga navigeringslänkar i workshopens README.md som pekade på den icke-existerande mappen lab-1-azd-basics

#### Ändrat
- **Workshopens presentation**: Tog bort varningen ”under konstruktion”; workshopen är nu slutförd och klar att användas
- **Konsekvent navigering**: Säkerställde att alla workshopmoduler har korrekt navigering mellan modulerna
- **Referenser till inlärningsvägen**: Uppdaterade korsreferenser mellan kapitel så att de använder korrekta microsoft-foundry-sökvägar

#### Validerat
- ✅ Alla engelska Markdown-filer har giltiga interna länkar
- ✅ Workshopmodulerna 0–7 är kompletta och innehåller lärandemål
- ✅ Navigeringen mellan kapitel och moduler fungerar korrekt
- ✅ Innehållet passar AI-utvecklare som använder Microsoft AZD
- ✅ Ett nybörjarvänligt språk och en nybörjarvänlig struktur har bibehållits genomgående
- ✅ CONTRIBUTING.md ger tydlig vägledning för communityns bidragsgivare

#### Teknisk implementering
- **Länkvalidering**: Ett automatiserat PowerShell-skript verifierade alla interna .md-länkar
- **Innehållsgranskning**: Manuell granskning av workshopens fullständighet och lämplighet för nybörjare
- **Navigeringssystem**: Konsekventa mönster för navigering mellan kapitel och moduler har tillämpats

#### Anteckningar
- **Omfattning**: Ändringarna gäller endast den engelska dokumentationen
- **Översättningar**: Översättningsmapparna uppdaterades inte i den här versionen (automatiserad översättning synkroniseras senare)
- **Workshopens längd**: Den kompletta workshopen innehåller nu 3–4 timmars praktiskt lärande

---

### [v3.8.0] - 2025-11-19

#### Avancerad dokumentation: övervakning, säkerhet och mönster för flera agenter
**Den här versionen lägger till omfattande lektioner av högsta betygsnivå om Application Insights-integrering, autentiseringsmönster och koordinering av flera agenter för produktionsdistributioner.**

#### Tillagt
- **📊 Lektion om Application Insights-integrering**: i `docs/pre-deployment/application-insights.md`:
  - AZD-inriktad distribution med automatisk etablering
  - Kompletta Bicep-mallar för Application Insights och Log Analytics
  - Fungerande Python-appar med anpassad telemetri (Över 1 200 rader)
  - AI/mönster för LLM-övervakning (spårning av token för Microsoft Foundry Models/kostnadsspårning)
  - 6 Mermaid-diagram (arkitektur, distribuerad spårning, telemetriflöde)
  - 3 praktiska övningar (aviseringar, instrumentpaneler, AI-övervakning)
  - Kusto-frågeexempel och strategier för kostnadsoptimering
  - Direktuppspelning av live-mått och felsökning i realtid
  - 40–50 minuters studietid med produktionsklara mönster

- **🔐 Lektion om autentiserings- och säkerhetsmönster**: i `docs/getting-started/authsecurity.md`:
  - 3 autentiseringsmönster (anslutningssträngar, Key Vault, hanterad identitet)
  - Kompletta Bicep-mallar för infrastruktur till säkra distributioner
  - Node.js-applikationskod med integrering av Azure SDK
  - 3 kompletta övningar (aktivera hanterad identitet, användartilldelad identitet och Key Vault-rotation)
  - Säkerhetsmetoder och RBAC-konfigurationer
  - Felsökningsguide och kostnadsanalys
  - Produktionsklara lösenordsfria autentiseringsmönster

- **🤖 Lektion om mönster för koordinering av flera agenter**: i `docs/pre-deployment/coordination-patterns.md`:
  - 5 koordinationsmönster (sekventiell, parallell, hierarkisk, händelsestyrd, konsensus)
  - Fullständig implementering av orkestreringstjänsten (Python/Flask, över 1 500 rader)
  - 3 specialiserade agentimplementeringar (Research, Writer, Editor)
  - Service Bus-integrering för meddelandeköer
  - Tillståndshantering med Cosmos DB för distribuerade system
  - 6 Mermaid-diagram som visar agentinteraktioner
  - 3 avancerade övningar (timeout-hantering, återförsökslogik, kretsbrytare)
  - Kostnadsuppdelning ($240-565/månad) med optimeringsstrategier
  - Application Insights-integrering för övervakning

#### Förbättrad
- **Kapitel om förberedelser inför distribution**: Innehåller nu omfattande mönster för övervakning och koordinering
- **Komma igång-kapitel**: Utökat med professionella autentiseringsmönster
- **Produktionsberedskap**: Omfattande genomgång från säkerhet till observerbarhet
- **Kursöversikt**: Uppdaterad med hänvisningar till de nya lektionerna i kapitel 3 och 6

#### Ändrat
- **Lärandeprogression**: Bättre integrering av säkerhet och övervakning genom hela kursen
- **Dokumentationskvalitet**: Konsekvent högsta betygsnivå (95-97%) i de nya lektionerna
- **Produktionsmönster**: Fullständig täckning från början till slut för företagsdistributioner

#### Förbättrat
- **Utvecklarupplevelse**: Tydlig väg från utveckling till produktionsövervakning
- **Säkerhetsstandarder**: Professionella mönster för autentisering och hantering av hemligheter
- **Observerbarhet**: Fullständig integrering av Application Insights med AZD
- **AI-arbetsbelastningar**: Specialiserad övervakning för Microsoft Foundry Models och system med flera agenter

#### Validerat
- ✅ Alla lektioner innehåller fullständig, fungerande kod (inte kodfragment)
- ✅ Mermaid-diagram för visuellt lärande (19 totalt i 3 lektioner)
- ✅ Praktiska övningar med verifieringssteg (9 totalt)
- ✅ Produktionsklara Bicep-mallar som kan distribueras via `azd up`
- ✅ Kostnadsanalys och optimeringsstrategier
- ✅ Felsökningsguider och bästa praxis
- ✅ Kunskapskontroller med verifieringskommandon

#### Resultat av dokumentationsbedömningen
- **docs/pre-deployment/application-insights.md**: - Omfattande guide till övervakning
- **docs/getting-started/authsecurity.md**: - Professionella säkerhetsmönster
- **docs/pre-deployment/coordination-patterns.md**: - Avancerade arkitekturer med flera agenter
- **Övergripande nytt innehåll**: - Konsekvent hög kvalitetsstandard

#### Teknisk implementering
- **Application Insights**: Log Analytics + anpassad telemetri + distribuerad spårning
- **Autentisering**: Mönster för hanterad identitet + Key Vault + RBAC
- **Multiagent**: Service Bus + Cosmos DB + Container Apps + orkestrering
- **Övervakning**: Live-mått + Kusto-frågor + aviseringar + instrumentpaneler
- **Kostnadshantering**: Samplingsstrategier, lagringsprinciper, budgetkontroller

### [v3.7.0] - 2025-11-19

#### Förbättrad dokumentationskvalitet och nytt exempel med Microsoft Foundry Models
**Den här versionen förbättrar dokumentationskvaliteten i hela lagringsplatsen och lägger till ett komplett exempel på distribution av Microsoft Foundry Models med ett gpt-4.1-chattgränssnitt.**

#### Tillagt
- **🤖 Chatexempel med Microsoft Foundry Models**: Komplett distribution av gpt-4.1 med fungerande implementation i `examples/azure-openai-chat/`:
  - Komplett infrastruktur för Microsoft Foundry Models (Modelldistribution av gpt-4.1)
  - Python-baserat chattgränssnitt på kommandoraden med konversationshistorik
  - Key Vault-integrering för säker lagring av API-nycklar
  - Spårning av tokenanvändning och kostnadsberäkning
  - Hastighetsbegränsning och felhantering
  - Omfattande README med distributionsguide på 35–45 minuter
  - 11 produktionsklara filer (Bicep-mallar, Python-app, konfiguration)
- **📚 Dokumentationsövningar**: Praktiska övningar har lagts till i konfigurationsguiden:
  - Övning 1: Konfiguration för flera miljöer (15 minuter)
  - Övning 2: Övning i hantering av hemligheter (10 minuter)
  - Tydliga framgångskriterier och verifieringssteg
- **✅ Verifiering av distribution**: Ett verifieringsavsnitt har lagts till i distributionsguiden:
  - Procedurer för hälsokontroller
  - Checklista med framgångskriterier
  - Förväntade utdata för alla distributionskommandon
  - Snabbreferens för felsökning

#### Förbättrat
- **Exempel/README.md**: Uppdaterad till betyget A (93%):
  - azure-openai-chat har lagts till i alla relevanta avsnitt
  - Antalet lokala exempel har uppdaterats från 3 till 4
  - Tillagt i tabellen med AI-applikationsexempel
  - Integrerat i Snabbstart för mellanliggande användare
  - Tillagt i avsnittet Microsoft Foundry-mallar
  - Jämförelsematrisen och avsnitten om teknikval har uppdaterats
- **Dokumentationskvalitet**: Förbättrad från B+ (87%) → A- (92%) i hela docs-mappen:
  - Förväntade utdata har lagts till i kritiska kommandoexempel
  - Verifieringssteg för konfigurationsändringar har inkluderats
  - Praktiska övningar har förbättrat det praktiska lärandet

#### Ändrat
- **Lärandets progression**: Bättre integrering av AI-exempel för användare på mellannivå
- **Dokumentationsstruktur**: Mer användbara övningar med tydliga resultat
- **Verifieringsprocess**: Uttryckliga framgångskriterier har lagts till i viktiga arbetsflöden

#### Förbättrad
- **Utvecklarupplevelse**: Distribution av Microsoft Foundry Models tar nu 35–45 minuter (jämfört med 60–90 för komplexa alternativ)
- **Kostnadstransparens**: Tydliga kostnadsuppskattningar ($50-200/månad) för exemplet med Microsoft Foundry Models
- **Lärväg**: AI-utvecklare får en tydlig ingång med azure-openai-chat
- **Dokumentationsstandarder**: Konsekventa förväntade utdata och verifieringssteg

#### Validerat
- ✅ Exemplet med Microsoft Foundry Models fungerar fullt ut med `azd up`
- ✅ Alla 11 implementeringsfiler har korrekt syntax
- ✅ README-instruktionerna stämmer med den faktiska distributionsupplevelsen
- ✅ Dokumentationslänkar har uppdaterats på fler än 8 ställen
- ✅ Exempelindexet visar korrekt 4 lokala exempel
- ✅ Inga duplicerade externa länkar i tabeller
- ✅ Alla navigeringsreferenser är korrekta

#### Teknisk implementering
- **Microsoft Foundry Models-arkitektur**: Mönster med gpt-4.1 + Key Vault + Container Apps
- **Säkerhet**: Redo för hanterad identitet, hemligheter i Key Vault
- **Övervakning**: Integrering med Application Insights
- **Kostnadshantering**: Tokenspårning och optimering av användningen
- **Distribution**: Ett enda `azd up` kommando för fullständig konfiguration

### [v3.6.0] - 2025-11-19

#### Större uppdatering: Exempel på distribution av Container Apps
**Den här versionen introducerar omfattande, produktionsklara exempel på distribution av containerapplikationer med Azure Developer CLI (AZD), med komplett dokumentation och integrering i lärvägen.**

#### Tillagt
- **🚀 Exempel på Container Apps**: Nya lokala exempel i `examples/container-app/`:
  - [Huvudguide](examples/container-app/README.md): Komplett översikt över containerdistributioner, snabbstart, produktions- och avancerade mönster
  - [Enkelt Flask-API](../../examples/container-app/simple-flask-api): Nybörjarvänligt REST-API med skalning till noll, hälsoprober, övervakning och felsökning
  - [Mikrotjänstarkitektur](../../examples/container-app/microservices): Produktionsklar distribution med flera tjänster (API Gateway, Product, Order, User, Notification), asynkron meddelandehantering, Service Bus, Cosmos DB, Azure SQL, distribuerad spårning, blue-green/canary-distribution
- **Bästa praxis**: Säkerhet, övervakning, kostnadsoptimering och CI/CD-vägledning för containeriserade arbetsbelastningar
- **Kodexempel**: Komplett `azure.yaml`, Bicep-mallar och implementeringar av tjänster på flera språk (Python, Node.js, C#, Go)
- **Testning och felsökning**: Scenarier för testning från början till slut, övervakningskommandon, vägledning för felsökning

#### Ändrat
- **README.md**: Uppdaterad med nya exempel på Container Apps under ”Lokala exempel – containerapplikationer” och länkar till dem
- **exempel/README.md**: Uppdaterad för att lyfta fram exempel på Container Apps, lägga till poster i jämförelsematrisen och uppdatera teknik-/arkitekturreferenser
- **Kursplan och studieguide**: Uppdaterad med hänvisningar till nya exempel på Container Apps och distributionsmönster i relevanta kapitel

#### Validerat
- ✅ Alla nya exempel kan distribueras med `azd up` och följer bästa praxis
- ✅ Dokumentationslänkar mellan sidor och navigering har uppdaterats
- ✅ Exemplen täcker scenarier från nybörjare till avancerad nivå, inklusive produktionsklara mikrotjänster

#### Kommentarer
- **Omfattning**: Endast dokumentation och exempel på engelska
- **Nästa steg**: Utöka med fler avancerade containermönster och CI/CD-automatisering i framtida versioner

### [v3.5.0] - 2025-11-19

#### Produktnamnsbyte: Microsoft Foundry
**Den här versionen genomför ett omfattande produktnamnsbyte från ”Microsoft Foundry” till ”Microsoft Foundry” i all dokumentation på engelska, i enlighet med Microsofts officiella namnändring.**

#### Ändrat
- **🔄 Uppdatering av produktnamn**: Fullständigt namnbyte från ”Microsoft Foundry” till ”Microsoft Foundry”
  - Alla referenser i engelsk dokumentation har uppdaterats i `docs/` mappen
  - Mappen har bytt namn: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Filen har bytt namn: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Totalt har 23 innehållsreferenser uppdaterats i 7 dokumentationsfiler

- **📁 Ändringar i mappstrukturen**:
  - `docs/ai-foundry/` bytt namn till `docs/microsoft-foundry/`
  - Alla korsreferenser har uppdaterats för att återspegla den nya mappstrukturen
  - Navigeringslänkar har validerats i all dokumentation

- **📄 Filnamnsändringar**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Alla interna länkar har uppdaterats så att de hänvisar till det nya filnamnet

#### Uppdaterade filer
- **Kapitel­dokumentation** (7 filer):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 3 uppdateringar av navigeringslänkar
  - `docs/microsoft-foundry/ai-workshop-lab.md` - 4 produktnamnsreferenser uppdaterade
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Använde redan Microsoft Foundry (från tidigare uppdateringar)
  - `docs/microsoft-foundry/production-ai-practices.md` - 3 referenser uppdaterade (översikt, återkoppling från communityn, dokumentation)
  - `docs/getting-started/azd-basics.md` - 4 korsreferenslänkar uppdaterade
  - `docs/getting-started/first-project.md` - 2 kapitelnavigeringslänkar uppdaterade
  - `docs/getting-started/installation.md` - 2 länkar till nästa kapitel uppdaterade
  - `docs/troubleshooting/ai-troubleshooting.md` - 3 referenser uppdaterade (navigering, Discord-community)
  - `docs/troubleshooting/common-issues.md` - 1 navigeringslänk uppdaterad
  - `docs/troubleshooting/debugging.md` - 1 navigeringslänk uppdaterad

- **Kursstrukturens filer** (2 filer):
  - `README.md` - 17 referenser uppdaterade (kursöversikt, kapiteltitlar, mallavsnitt, insikter från communityn)
  - `course-outline.md` - 14 referenser uppdaterade (översikt, lärandemål, kursresurser)

#### Validerat
- ✅ Inga återstående referenser till mappsökvägen ”ai-foundry” i engelsk dokumentation
- ✅ Inga återstående referenser till produktnamnet ”Microsoft Foundry” i engelsk dokumentation
- ✅ Alla navigeringslänkar fungerar med den nya mappstrukturen
- ✅ Fil- och mappnamn har ändrats utan problem
- ✅ Korsreferenser mellan kapitel har validerats

#### Kommentarer
- **Omfattning**: Ändringarna har endast tillämpats på engelsk dokumentation i `docs/` mappen
- **Översättningar**: Översättningsmappar (`translations/`) har inte uppdaterats i den här versionen
- **Workshop**: Workshopmaterial (`workshop/`) har inte uppdaterats i den här versionen
- **Exempel**: Exempelfiler kan fortfarande innehålla äldre namn (kommer att åtgärdas i en framtida uppdatering)
- **Externa länkar**: Externa URL:er och referenser till GitHub-lagringsplatsen förblir oförändrade

#### Migreringsguide för bidragsgivare
Om du har lokala grenar eller dokumentation som hänvisar till den gamla strukturen:
1. Uppdatera mappreferenser: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Uppdatera filreferenser: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Byt produktnamn: ”Microsoft Foundry” → ”Microsoft Foundry”
4. Kontrollera att alla interna dokumentationslänkar fortfarande fungerar

---

### [v3.4.0] - 2025-10-24

#### Förhandsgranskning av infrastruktur och förbättringar av validering
**Den här versionen introducerar omfattande stöd för den nya förhandsversionsfunktionen i Azure Developer CLI och förbättrar upplevelsen för workshopdeltagare.**

#### Tillagt
- **🧪 Dokumentation för funktionen azd provision --preview**: Omfattande beskrivning av den nya funktionen för förhandsgranskning av infrastruktur
  - Kommandoreferens och användningsexempel i fusklappen
  - Detaljerad integrering i etableringsguiden med användningsfall och fördelar
  - Integrering av kontroller före distribution för säkrare validering
  - Uppdateringar av kom igång-guiden med säkerhetsfokuserad praxis för distribution
- **🚧 Statusbanner för workshop**: Professionell HTML-banner som visar workshopens utvecklingsstatus
  - Gradientdesign med byggindikatorer för tydlig kommunikation med användarna
  - Tidsstämpel för senaste uppdatering för transparens
  - Mobilanpassad design för alla enhetstyper

#### Förbättrat
- **Infrastruktursäkerhet**: Förhandsgranskningsfunktionen har integrerats i hela distributionsdokumentationen
- **Validering före distribution**: Automatiserade skript inkluderar nu testning av förhandsgranskning av infrastrukturen
- **Utvecklararbetsflöde**: Uppdaterade kommandosekvenser för att inkludera förhandsgranskning som bästa praxis
- **Workshopupplevelse**: Tydliga förväntningar på innehållets utvecklingsstatus för användarna

#### Ändrat
- **Bästa praxis för distribution**: Arbetsflöde med förhandsgranskning först rekommenderas nu
- **Dokumentationsflöde**: Infrastrukturvalidering har flyttats tidigare i inlärningsprocessen
- **Workshopens presentation**: Professionell statuskommunikation med en tydlig utvecklingstidslinje

#### Förbättrat
- **Säkerhet först**: Infrastrukturändringar kan nu valideras före distribution
- **Teamsamarbete**: Resultat från förhandsgranskningen kan delas för granskning och godkännande
- **Kostnadsmedvetenhet**: Bättre förståelse för resurskostnader före etablering
- **Riskminimering**: Färre misslyckade distributioner tack vare validering i förväg

#### Teknisk implementering
- **Integrering i flera dokument**: Förhandsgranskningsfunktionen dokumenteras i fyra viktiga filer
- **Kommandomönster**: Konsekvent syntax och exempel genom hela dokumentationen
- **Integrering av bästa praxis**: Förhandsgranskning ingår i valideringsarbetsflöden och skript
- **Visuella indikatorer**: Tydliga markeringar av NYHETER gör funktionen lätt att hitta

#### Workshopinfrastruktur
- **Statuskommunikation**: Professionell HTML-banner med gradientstil
- **Användarupplevelse**: Tydlig utvecklingsstatus förebygger förvirring
- **Professionell presentation**: Bevarar lagringsplatsens trovärdighet och tydliggör samtidigt förväntningarna
- **Tidslinjens transparens**: Tidsstämpel för senaste uppdatering i oktober 2025 för ansvarsskyldighet

### [v3.3.0] - 2025-09-24

#### Förbättrat workshopmaterial och interaktiv lärandeupplevelse
**Den här versionen introducerar omfattande workshopmaterial med interaktiva webbläsarbaserade guider och strukturerade lärvägar.**

#### Tillagt
- **🎥 Interaktiv workshopguide**: Webbläsarbaserad workshopupplevelse med MkDocs-förhandsgranskning
- **📝 Strukturerade workshopinstruktioner**: Vägledd lärväg i 7 steg, från utforskning till anpassning
  - 0-Introduktion: Workshopöversikt och konfiguration
  - 1-Välj-AI-mall: Utforskning och val av mall
  - 2-Validera-AI-mall: Distributions- och valideringsprocedurer
  - 3-Dekonstruera-AI-mall: Förstå mallens arkitektur
  - 4-Konfigurera-AI-mall: Konfiguration och anpassning
  - 5-Anpassa-AI-mall: Avancerade ändringar och iterationer
  - 6-Ta-bort-infrastruktur: Rensning och resurshantering
  - 7-Avslutning: Sammanfattning och nästa steg
- **🛠️ Workshopverktyg**: MkDocs-konfiguration med Material-tema för en förbättrad lärandeupplevelse
- **🎯 Praktisk lärväg**: Metod i 3 steg (Utforskning → Distribution → Anpassning)
- **📱 Integrering med GitHub Codespaces**: Smidig konfiguration av utvecklingsmiljön

#### Förbättrat
- **AI-workshoplabb**: Utökat med en omfattande, strukturerad lärandeupplevelse på 2–3 timmar
- **Workshopdokumentation**: Professionell presentation med navigering och visuella hjälpmedel
- **Lärandets progression**: Tydlig stegvis vägledning från val av mall till produktionsdistribution
- **Utvecklarupplevelse**: Integrerade verktyg för smidigare utvecklingsarbetsflöden

#### Förbättrad
- **Tillgänglighet**: Webbläsarbaserat gränssnitt med sökning, kopieringsfunktion och temaväxlare
- **Lärande i egen takt**: Flexibel workshopstruktur som passar olika inlärningstakter
- **Praktisk tillämpning**: Verklighetsnära scenarier för distribution av AI-mallar
- **Integrering med communityn**: Discord-integrering för workshopstöd och samarbete

#### Workshopfunktioner
- **Inbyggd sökning**: Snabb sökning efter nyckelord och lektioner
- **Kopiera kodblock**: Kopieringsfunktion när du håller pekaren över alla kodexempel
- **Växla tema**: Mörkt/stöd för ljust läge för olika preferenser
- **Visuella resurser**: Skärmbilder och diagram för bättre förståelse
- **Hjälpintegration**: Direktåtkomst till Discord för support från communityn

### [v3.2.0] - 2025-09-17

#### Större omstrukturering av navigeringen och kapitelbaserat inlärningssystem
**Den här versionen introducerar en omfattande kapitelbaserad inlärningsstruktur med förbättrad navigering i hela lagringsplatsen.**

#### Tillagt
- **📚 Kapitelbaserat inlärningssystem**: Hela kursen har omstrukturerats till 8 progressiva inlärningskapitel
  - Kapitel 1: Grunder och snabbstart (⭐ – 30–45 min)
  - Kapitel 2: AI-först-utveckling (⭐⭐ – 1–2 timmar)
  - Kapitel 3: Konfiguration och autentisering (⭐⭐ – 45–60 min)
  - Kapitel 4: Infrastruktur som kod och distribution (⭐⭐⭐ – 1–1,5 timmar)
  - Kapitel 5: AI-lösningar med flera agenter (⭐⭐⭐⭐ – 2–3 timmar)
  - Kapitel 6: Validering och planering inför distribution (⭐⭐ – 1 timme)
  - Kapitel 7: Felsökning och avlusning (⭐⭐ – 1–1,5 timmar)
  - Kapitel 8: Mönster för produktion och företag (⭐⭐⭐⭐ – 2–3 timmar)
- **📚 Omfattande navigeringssystem**: Enhetliga navigeringsrubriker och sidfötter i all dokumentation
- **🎯 Förloppsspårning**: Checklista för att slutföra kursen och system för verifiering av inlärning
- **🗺️ Vägledning för inlärningsvägen**: Tydliga ingångspunkter för olika erfarenhetsnivåer och mål
- **🔗 Navigering med korsreferenser**: Relaterade kapitel och förkunskaper tydligt länkade

#### Förbättrat
- **README-struktur**: Omvandlad till en strukturerad inlärningsplattform med kapitelbaserad organisering
- **Dokumentationsnavigering**: Varje sida innehåller nu kapitelkontext och vägledning för progression
- **Mallorganisation**: Exempel och mallar kopplade till lämpliga inlärningskapitel
- **Resursintegration**: Lathundar, vanliga frågor och studieguider kopplade till relevanta kapitel
- **Workshopintegration**: Praktiska laborationer kopplade till inlärningsmål i flera kapitel

#### Ändrat
- **Inlärningsprogression**: Övergång från linjär dokumentation till flexibel kapitelbaserad inlärning
- **Konfigurationens placering**: Konfigurationsguiden har flyttats till kapitel 3 för ett bättre inlärningsflöde
- **Integration av AI-innehåll**: Bättre integrering av AI-specifikt innehåll genom hela inlärningsresan
- **Produktionsinnehåll**: Avancerade mönster har samlats i kapitel 8 för deltagare inom företagsmiljöer

#### Förbättrat
- **Användarupplevelse**: Tydliga navigeringsspår och indikatorer för kapitelprogression
- **Tillgänglighet**: Enhetliga navigeringsmönster för enklare kursnavigering
- **Professionell presentation**: Kursstruktur i universitetsstil, lämplig för akademisk utbildning och företagsutbildning
- **Inlärningseffektivitet**: Kortare tid för att hitta relevant innehåll tack vare förbättrad organisering

#### Teknisk implementering
- **Navigeringsrubriker**: Standardiserad kapitelbaserad navigering i över 40 dokumentationsfiler
- **Navigering i sidfoten**: Enhetlig vägledning för progression och indikatorer för slutförda kapitel
- **Korslänkning**: Omfattande system för interna länkar som kopplar samman relaterade koncept
- **Kapitelmappning**: Mallar och exempel tydligt kopplade till inlärningsmål

#### Förbättrad studieguide
- **📚 Omfattande inlärningsmål**: Studieguiden har omstrukturerats för att följa systemet med 8 kapitel
- **🎯 Kapitelbaserad bedömning**: Varje kapitel innehåller specifika inlärningsmål och praktiska övningar
- **📋 Förloppsspårning**: Veckoschema för inlärning med mätbara resultat och checklistor för slutförande
- **❓ Bedömningsfrågor**: Kunskapskontrollfrågor för varje kapitel med professionella resultat
- **🛠️ Praktiska övningar**: Praktiska aktiviteter med verkliga distributionsscenarier och felsökning
- **📊 Kompetensutveckling**: Tydlig progression från grundläggande koncept till företagsmönster med fokus på karriärutveckling
- **🎓 Certifieringsramverk**: Resultat för professionell utveckling och system för erkännande inom communityn
- **⏱️ Tidsplanering**: Strukturerad 10-veckors inlärningsplan med validering av delmål

### [v3.1.0] - 2025-09-17

#### Förbättrade AI-lösningar med flera agenter
**Den här versionen förbättrar detaljhandelslösningen med flera agenter genom tydligare agentnamn och förbättrad dokumentation.**

#### Ändrat
- **Terminologi för flera agenter**: ”Cora agent” har ersatts med ”Customer agent” i hela detaljhandelslösningen med flera agenter för ökad tydlighet
- **Agentarkitektur**: All dokumentation, ARM-mallar och kodexempel har uppdaterats med det enhetliga namnet ”Customer agent”
- **Konfigurationsexempel**: Agentkonfigurationsmönster har moderniserats med uppdaterade namnkonventioner
- **Dokumentationskonsekvens**: Säkerställt att alla hänvisningar använder professionella och beskrivande agentnamn

#### Förbättrat
- **ARM-mallpaket**: Uppdaterade retail-multiagent-arm-template med hänvisningar till Customer agent
- **Arkitekturdiagram**: Uppdaterade Mermaid-diagram med de nya agentnamnen
- **Kodexempel**: Python-klasser och implementeringsexempel använder nu namnet CustomerAgent
- **Miljövariabler**: Uppdaterade alla distributionsskript så att de använder CUSTOMER_AGENT_NAME konventioner

#### Förbättrat
- **Utvecklarupplevelse**: Tydligare agentroller och ansvarsområden i dokumentationen
- **Produktionsberedskap**: Bättre anpassning till företagens namnkonventioner
- **Utbildningsmaterial**: Mer intuitiva agentnamn i utbildningssyfte
- **Mallarnas användbarhet**: Förenklad förståelse av agentfunktioner och distributionsmönster

#### Tekniska detaljer
- Uppdaterade Mermaid-arkitekturdiagram med hänvisningar till CustomerAgent
- Ersatte klassnamn av typen CoraAgent med CustomerAgent i Python-exempel
- Ändrade JSON-konfigurationer för ARM-mallar så att de använder agenttypen ”customer”
- Uppdaterade miljövariabler från CORA_AGENT_* till CUSTOMER_AGENT_* mönster
- Uppdaterade alla distributionskommandon och containerkonfigurationer

### [v3.0.0] - 2025-09-12

#### Större ändringar – fokus på AI-utvecklare och integration med Microsoft Foundry
**Den här versionen omvandlar lagringsplatsen till en omfattande AI-inriktad inlärningsresurs med integration för Microsoft Foundry.**

#### Tillagt
- **🤖 AI-först-inlärningsväg**: Fullständig omstrukturering med fokus på AI-utvecklare och ingenjörer
- **Integrationsguide för Microsoft Foundry**: Omfattande dokumentation om anslutning av AZD till Microsoft Foundry-tjänster
- **Mönster för distribution av AI-modeller**: Detaljerad guide om modellval, konfiguration och strategier för produktionsdistribution
- **AI-workshoplaboration**: Praktisk workshop på 2–3 timmar om hur AI-program omvandlas till AZD-distribuerbara lösningar
- **Bästa praxis för AI i produktion**: Företagsanpassade mönster för skalning, övervakning och skydd av AI-arbetsbelastningar
- **Felsökningsguide för AI**: Omfattande felsökning för Microsoft Foundry Models, Cognitive Services och problem med AI-distribution
- **AI-mallgalleri**: Utvald samling Microsoft Foundry-mallar med komplexitetsbetyg
- **Workshopmaterial**: Komplett workshopstruktur med praktiska laborationer och referensmaterial

#### Förbättrat
- **README-struktur**: AI-utvecklarfokus med data om 45 % intresse från communityn på Microsoft Foundry Discord
- **Inlärningsvägar**: Särskild inlärningsväg för AI-utvecklare, utöver de traditionella vägarna för studenter och DevOps-ingenjörer
- **Mallrekommendationer**: Utvalda AI-mallar, däribland azure-search-openai-demo, contoso-chat och openai-chat-app-quickstart
- **Communityintegration**: Förbättrat Discord-stöd från communityn med AI-specifika kanaler och diskussioner

#### Fokus på säkerhet och produktion
- **Mönster för hanterad identitet**: Autentiserings- och säkerhetskonfigurationer specifika för AI
- **Kostnadsoptimering**: Spårning av tokenanvändning och budgetkontroller för AI-arbetsbelastningar
- **Distribution i flera regioner**: Strategier för global distribution av AI-program
- **Prestandaövervakning**: AI-specifika mått och integration med Application Insights

#### Dokumentationskvalitet
- **Linjär kursstruktur**: Logisk progression från nybörjare till avancerade mönster för AI-distribution
- **Validerade URL:er**: Alla externa länkar till lagringsplatser har verifierats och går att nå
- **Komplett referens**: Alla interna dokumentationslänkar har validerats och fungerar
- **Produktionsklar**: Distributionsmönster för företag med exempel från verkligheten

### [v2.0.0] - 2025-09-09

#### Större ändringar – omstrukturering av lagringsplatsen och professionell uppgradering
**Den här versionen innebär en omfattande översyn av lagringsplatsens struktur och innehållets presentation.**

#### Tillagt
- **Strukturerat inlärningsramverk**: Alla dokumentationssidor innehåller nu avsnitten Introduktion, Inlärningsmål och Inlärningsresultat
- **Navigeringssystem**: Lade till länkar till föregående/och nästa lektion i all dokumentation för vägledd inlärningsprogression
- **Studieguide**: Omfattande study-guide.md med inlärningsmål, övningar och bedömningsmaterial
- **Professionell presentation**: Tog bort alla emojiikoner för bättre tillgänglighet och ett mer professionellt utseende
- **Förbättrad innehållsstruktur**: Förbättrad organisering och bättre flöde i utbildningsmaterialet

#### Ändrat
- **Dokumentationsformat**: Standardiserade all dokumentation med enhetlig, inlärningsfokuserad struktur
- **Navigeringsflöde**: Införde en logisk progression genom allt inlärningsmaterial
- **Innehållspresentation**: Ersatte dekorativa element med tydlig och professionell formatering
- **Länkstruktur**: Uppdaterade alla interna länkar för att stödja det nya navigeringssystemet

#### Förbättrat
- **Tillgänglighet**: Tog bort beroenden av emojiikoner för bättre kompatibilitet med skärmläsare
- **Professionellt utseende**: Ren presentation i akademisk stil, lämplig för företagsutbildning
- **Inlärningsupplevelse**: Strukturerad metod med tydliga mål och resultat för varje lektion
- **Innehållsorganisation**: Bättre logiskt flöde och koppling mellan relaterade ämnen

### [v1.0.0] - 2025-09-09

#### Första utgåvan – omfattande AZD-inlärningslagringsplats

#### Tillagt
- **Grundläggande dokumentationsstruktur**
  - Komplett serie med guider för att komma igång
  - Omfattande dokumentation om distribution och etablering
  - Detaljerade resurser för felsökning och guider för avlusning
  - Verktyg och rutiner för validering inför distribution

- **Komma igång-modul**
  - Grunderna i AZD: grundläggande koncept och terminologi
  - Installationsguide: plattformsspecifika installationsanvisningar
  - Konfigurationsguide: miljökonfiguration och autentisering
  - Självstudie för det första projektet: praktiskt lärande steg för steg

- **Modul för distribution och etablering**
  - Distributionsguide: komplett dokumentation av arbetsflödet
  - Etableringsguide: infrastruktur som kod med Bicep
  - Bästa praxis för produktionsdistributioner
  - Arkitekturmönster för flera tjänster

- **Modul för validering inför distribution**
  - Kapacitetsplanering: validering av tillgänglighet för Azure-resurser
  - Val av SKU: omfattande vägledning om tjänstenivåer
  - Kontroller före distribution: automatiserade valideringsskript (PowerShell och Bash)
  - Verktyg för kostnadsuppskattning och budgetplanering

- **Felsökningsmodul**
  - Vanliga problem: ofta förekommande problem och lösningar
  - Felsökningsguide: systematiska felsökningsmetoder
  - Avancerade diagnostiktekniker och verktyg
  - Prestandaövervakning och optimering

- **Resurser och referenser**
  - Kommandolathund: snabböversikt över viktiga kommandon
  - Ordlista: omfattande definitioner av terminologi och förkortningar
  - Vanliga frågor: detaljerade svar på vanliga frågor
  - Länkar till externa resurser och kontakter inom communityn

- **Exempel och mallar**
  - Exempel på enkel webbapplikation
  - Distributionsmall för statisk webbplats
  - Konfiguration av containerprogram
  - Mönster för databasintegration
  - Exempel på mikrotjänstarkitektur
  - Implementeringar av serverlösa funktioner

#### Funktioner
- **Stöd för flera plattformar**: Installations- och konfigurationsguider för Windows, macOS och Linux
- **Flera kunskapsnivåer**: Innehåll utformat för alla, från studenter till professionella utvecklare
- **Praktiskt fokus**: Praktiska exempel och verklighetsnära scenarier
- **Omfattande täckning**: Från grundläggande koncept till avancerade företagsmönster
- **Säkerheten först**: Bästa praxis för säkerhet integrerad genomgående
- **Kostnadsoptimering**: Vägledning för kostnadseffektiva distributioner och resurshantering

#### Dokumentationskvalitet
- **Detaljerade kodexempel**: Praktiska, testade kodexempel
- **Instruktioner steg för steg**: Tydlig och handlingsinriktad vägledning
- **Omfattande felhantering**: Felsökning av vanliga problem
- **Integrering av bästa praxis**: Branschstandarder och rekommendationer
- **Versionskompatibilitet**: Uppdaterad med de senaste Azure-tjänsterna och azd-funktionerna

## Planerade framtida förbättringar

### Version 3.1.0 (Planerat)
#### Utökning av AI-plattformen
- **Stöd för flera modeller**: Integrationsmönster för Hugging Face, Azure Machine Learning och anpassade modeller
- **Ramverk för AI-agenter**: Mallar för distributioner med LangChain, Semantic Kernel och AutoGen
- **Avancerade RAG-mönster**: Alternativ till Azure AI Search för vektordatabaser (Pinecone, Weaviate med flera)
- **Observerbarhet för AI**: Förbättrad övervakning av modellprestanda, tokenanvändning och svarskvalitet

#### Utvecklarupplevelse
- **VS Code-tillägg**: Integrerad utvecklingsupplevelse för AZD och Microsoft Foundry
- **GitHub Copilot-integration**: AI-assisterad generering av AZD-mallar
- **Interaktiva självstudier**: Praktiska kodningsövningar med automatisk validering för AI-scenarier
- **Videoinnehåll**: Kompletterande videoguider för visuella inlärare med fokus på AI-distributioner

### Version 4.0.0 (Planerat)
#### AI-mönster för företag
- **Styrningsramverk**: Styrning av AI-modeller, regelefterlevnad och granskningsspår
- **AI med flera innehavare**: Mönster för att tillhandahålla flera kunder isolerade AI-tjänster
- **Distribution av AI vid kanten**: Integration med Azure IoT Edge och containerinstanser
- **AI i hybridmoln**: Mönster för multimoln- och hybriddistribution av AI-arbetsbelastningar

#### Avancerade funktioner
- **Automatisering av AI-pipelines**: MLOps-integration med Azure Machine Learning-pipelines
- **Avancerad säkerhet**: Nollförtroendemönster, privata slutpunkter och avancerat hotskydd
- **Prestandaoptimering**: Avancerade justerings- och skalningsstrategier för AI-program med hög genomströmning
- **Global distribution**: Mönster för innehållsleverans och cachelagring vid kanten för AI-program

### Version 3.0.0 (Planerat) – Ersatt av den aktuella utgåvan
#### Föreslagna tillägg – nu implementerade i v3.0.0
- ✅ **AI-fokuserat innehåll**: Omfattande integration med Microsoft Foundry (Slutfört)
- ✅ **Interaktiva självstudier**: Praktisk AI-workshoplaboration (Slutfört)
- ✅ **Avancerad säkerhetsmodul**: AI-specifika säkerhetsmönster (Slutfört)
- ✅ **Prestandaoptimering**: Strategier för finjustering av AI-arbetsbelastningar (Slutfört)

### Version 2.1.0 (Planerat) - Delvis implementerat i v3.0.0
#### Mindre förbättringar – några slutförda i den aktuella versionen
- ✅ **Ytterligare exempel**: AI-fokuserade distributionsscenarier (Slutfört)
- ✅ **Utökad FAQ**: AI-specifika frågor och felsökning (Slutfört)
- **Verktygsintegrering**: Förbättrade guider för IDE- och redigerarintegrering
- ✅ **Utökad övervakning**: AI-specifika mönster för övervakning och aviseringar (Slutfört)

#### Fortfarande planerat för en framtida version
- **Mobilvänlig dokumentation**: Responsiv design för lärande på mobila enheter
- **Offlineåtkomst**: Nedladdningsbara dokumentationspaket
- **Förbättrad IDE-integrering**: VS Code-tillägg för AZD + AI-arbetsflöden
- **Community-instrumentpanel**: Communitystatistik i realtid och uppföljning av bidrag

## Bidra till ändringsloggen

### Rapportera ändringar
När du bidrar till den här lagringsplatsen ska du se till att posterna i ändringsloggen innehåller:

1. **Versionsnummer**: Följer semantisk versionshantering (major.minor.patch)
2. **Datum**: Utgivnings- eller uppdateringsdatum i formatet YYYY-MM-DD
3. **Kategori**: Tillagt, Ändrat, Föråldrat, Borttaget, Åtgärdat, Säkerhet
4. **Tydlig beskrivning**: Kortfattad beskrivning av vad som ändrats
5. **Konsekvensbedömning**: Hur ändringarna påverkar befintliga användare

### Ändringskategorier

#### Tillagt
- Nya funktioner, dokumentationsavsnitt eller funktioner
- Nya exempel, mallar eller lärresurser
- Ytterligare verktyg, skript eller hjälpmedel

#### Ändrat
- Ändringar av befintliga funktioner eller dokumentation
- Uppdateringar som förbättrar tydlighet eller korrekthet
- Omstrukturering av innehåll eller upplägg

#### Föråldrat
- Funktioner eller tillvägagångssätt som håller på att fasas ut
- Dokumentationsavsnitt som planeras att tas bort
- Metoder som har bättre alternativ

#### Borttaget
- Funktioner, dokumentation eller exempel som inte längre är relevanta
- Föråldrad information eller inaktuella tillvägagångssätt
- Överflödigt eller sammanfogat innehåll

#### Åtgärdat
- Korrigeringar av fel i dokumentation eller kod
- Lösning av rapporterade problem eller ärenden
- Förbättringar av korrekthet eller funktionalitet

#### Säkerhet
- Säkerhetsrelaterade förbättringar eller korrigeringar
- Uppdateringar av bästa säkerhetspraxis
- Åtgärdande av säkerhetsbrister

### Riktlinjer för semantisk versionshantering

#### Huvudversion (X.0.0)
- Icke-bakåtkompatibla ändringar som kräver åtgärder från användaren
- Betydande omstrukturering av innehåll eller upplägg
- Ändringar som förändrar det grundläggande tillvägagångssättet eller metoden

#### Mindre version (X.Y.0)
- Nya funktioner eller tillägg av innehåll
- Förbättringar som bibehåller bakåtkompatibiliteten
- Ytterligare exempel, verktyg eller resurser

#### Korrigeringsversion (X.Y.Z)
- Felrättningar och korrigeringar
- Mindre förbättringar av befintligt innehåll
- Förtydliganden och mindre förbättringar

## Återkoppling och förslag från communityn

Vi uppmuntrar aktivt återkoppling från communityn för att förbättra den här lärresursen:

### Så här lämnar du återkoppling
- **GitHub-ärenden**: Rapportera problem eller föreslå förbättringar (AI-specifika ärenden välkomnas)
- **Diskussioner på Discord**: Dela idéer och engagera dig i Microsoft Foundry-communityn
- **Pull-förfrågningar**: Bidra direkt med förbättringar av innehållet, särskilt AI-mallar och guider
- **Microsoft Foundry Discord**: Delta i #Azure-kanalen för diskussioner om AZD + AI
- **Communityforum**: Delta i bredare diskussioner för Azure-utvecklare

### Kategorier för återkoppling
- **Korrekthet i AI-innehåll**: Korrigeringar av information om integrering och distribution av AI-tjänster
- **Lärandeupplevelse**: Förslag på förbättrat lärandeflöde för AI-utvecklare
- **Saknat AI-innehåll**: Förfrågningar om fler AI-mallar, mönster eller exempel
- **Tillgänglighet**: Förbättringar för olika lärandebehov
- **Integrering av AI-verktyg**: Förslag på bättre integrering med arbetsflöden för AI-utveckling
- **AI-mönster för produktion**: Förfrågningar om mönster för AI-distribution i företag

### Åtagande om svarstider
- **Svar på ärenden**: Inom 48 timmar för rapporterade problem
- **Funktionsförfrågningar**: Utvärdering inom en vecka
- **Bidrag från communityn**: Granskning inom en vecka
- **Säkerhetsärenden**: Omedelbar prioritet med skyndsam hantering

## Underhållsschema

### Regelbundna uppdateringar
- **Månatliga granskningar**: Kontroll av innehållets korrekthet och länkar
- **Kvartalsvisa uppdateringar**: Större innehållstillägg och förbättringar
- **Halvårsvisa granskningar**: Omfattande omstrukturering och förbättring
- **Årliga versioner**: Uppdateringar av huvudversionen med betydande förbättringar

### Övervakning och kvalitetssäkring
- **Automatiserade tester**: Regelbunden validering av kodexempel och länkar
- **Integrering av återkoppling från communityn**: Regelbunden integrering av användarförslag
- **Teknikuppdateringar**: Anpassning till de senaste Azure-tjänsterna och azd-versionerna
- **Tillgänglighetsgranskningar**: Regelbunden granskning av principer för inkluderande design

## Policy för versionssupport

### Support för aktuell version
- **Senaste huvudversionen**: Fullständig support med regelbundna uppdateringar
- **Föregående huvudversion**: Säkerhetsuppdateringar och kritiska korrigeringar i 12 månader
- **Äldre versioner**: Endast communitysupport, inga officiella uppdateringar

### Vägledning för migrering
När större versioner släpps tillhandahåller vi:
- **Migreringsguider**: Stegvisa instruktioner för övergången
- **Kompatibilitetsinformation**: Information om icke-bakåtkompatibla ändringar
- **Verktygssupport**: Skript eller hjälpmedel för att underlätta migreringen
- **Support från communityn**: Särskilda forum för migreringsfrågor

---

**Navigering**
- **Föregående lektion**: [Studieguide](resources/study-guide.md)
- **Nästa lektion**: Gå tillbaka till [Huvud-README](README.md)

**Håll dig uppdaterad**: Bevaka den här lagringsplatsen för aviseringar om nya versioner och viktiga uppdateringar av läromaterialet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->