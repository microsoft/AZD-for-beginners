# Ændringslog – AZD For Beginners

## Introduktion

Denne ændringslog dokumenterer alle bemærkelsesværdige ændringer, opdateringer og forbedringer af AZD For Beginners-repositoriet. Vi følger principperne for semantisk versionering og vedligeholder denne log, så brugerne kan se, hvad der er ændret mellem versionerne.

## Læringsmål

Når du gennemgår denne ændringslog, kan du:
- holde dig orienteret om nye funktioner og nyt indhold
- forstå forbedringer af eksisterende dokumentation
- følge fejlrettelser og korrektioner for at sikre nøjagtighed
- følge udviklingen af læringsmaterialerne over tid

## Læringsudbytte

Når du har gennemgået ændringerne, kan du:
- identificere nyt indhold og nye læringsressourcer
- forstå, hvilke afsnit der er blevet opdateret eller forbedret
- planlægge din læringssti ud fra det mest aktuelle materiale
- bidrage med feedback og forslag til fremtidige forbedringer

## Versionshistorik

### [Unreleased] - 2026-12-10

#### Modernisering og verifikation af eksempler
- Registrerede azd **1.40.2**, aktuelle lokale applikationsafhængigheder og forskellen mellem den aktuelle kerneudgivelse og minimumsversionen i Foundry-pakken.
- Moderniserede de fire lokale applikationer og verificerede deres dokumenterede Azure-understøttede funktionalitet: Flask CRUD, gateway/produktanmodninger og korreleret telemetri, SQL-lagring med den korrekte administrerede identitet og adgangskodefri chat med samtalehistorik.
- Korrigerede detailmodellens/version/SKU-standardværdier og tilføjede en syntetisk Entra-baseret inferenskontrol med sikkerhedsforanstaltninger for fuldførte svar, nøjagtige svar, indlejringsform, omdirigeringer og private fejl. Elleve regressionstests for detailhandel kører uden Azure-legitimationsoplysninger i dokumentations-CI.
- Byggede det komplette Bookworm-devcontainerfunktionsaftryk og rettede problemer med Docker-funktioner, valgfri installation af Node-pakker og pakning af Azure CLI.
- Fastlåste ti eksterne repositorier og dokumenterede resultaterne for alle 20 komponenter: fire aftryk, to C# API-kompileringer og fem Java-modulbygge-/tests udført; ni enheder er fortsat blokeret.

#### Dokumentation og læringssti
- Linkede til [registreringen af eksempelvalideringen](examples/VALIDATION.md) fra kursets indgangssider og kapitlernes indgangssider, mens historiske kapitelgennemgange blev holdt adskilt fra nyligt udførte eksempelkontroller.
- Opdaterede [studievejledningen](resources/study-guide.md) og hurtigstarterne for begyndere, så de bruger det vedligeholdte Flask-eksempel i stedet for arkiverede todo-skabeloner.
- Skelnede mellem kørbare lokale applikationer, pladsholdere for detailhandel, eksterne kildekodebygninger, modelinferens og arbejde med produktionsparathed.
- Dokumenterede fem separate eksterne udrulningsplaner, kun syntetiske input, adgangskodefri godkendelse og tydeligt ansvar for oprydning.

#### Begrænsninger og beskyttelse af personlige oplysninger
- Fuld klargøring af detailhandelsløsningen i flere regioner er fortsat blokeret af tjenestekapacitet og en begrænsning på tjenestesiden ved klargøring. Vellykket lager-/indlejringsinferens er ikke en bekræftelse af, at hele detailhandelsapplikationen fungerer.
- Standardhandlingen post-create i devcontaineren stødte på TLS-fejl fra det offentlige PyPI; den eksplicitte sti via et certifikatverificeret spejl bestod. Kørsel af privilegeret Docker-in-Docker og interaktiv opstart i Codespaces blev ikke testet.
- Eksterne byggekontroller brugte ren offentlig kildekode, og alternative offentlige pakkeoverførsler blev tydeligt markeret. Der blev ikke brugt eksterne cloud-udrulninger, private data, lagrede API-nøgler eller adgangskoder.
- Offentlige registreringer udelader private konto- og/ressourceidentifikatorer, endpoint-værdier, miljø-dumps, tokens, modeloutput og vektorer. Arkiverede referencer og ældre ændringslogposter er historiske og ikke aktuelle anbefalinger til udrulning.
- Den særskilt godkendte oprydning af detailhandelsressourcer er fuldført, og det er udtrykkeligt verificeret, at ressourcegruppen ikke findes. Den dedikerede Foundry-gruppe til chat findes fortsat og er bevaret; de oprindelige midlertidige grupper og den ubrugte reservegruppe findes ikke. Ingen sletning blev indsendt igen, og der blev ikke udført sletning af uvedkommende ressourcer eller permanent sletning af soft-delete-data.

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry-udvidelse 1.0 er nu generelt tilgængelig

Den `microsoft.foundry` 1.0-pakke er **udgivet og generelt tilgængelig**, som annonceret den [5. november 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Kurset underviser nu i den udgivne GA-arbejdsgang, ikke i en kommende udgivelse. Kom godt i gang med AZD **1.37.0 eller nyere** og `azd ext install microsoft.foundry`.

#### Tilgængeligt i denne kursusopdatering
- Den engelske vejledning bruger GA-pakken som standardinstallationssti og forklarer dens syv uafhængigt versionsstyrede kerneudvidelser.
- En [gennemgang af hostede agenter](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) dækker det opstrøms eksempel på Python Agent Framework Responses API, den aktuelle uv, Python 3.13+, valg af nyt eller eksisterende projekt, genbrug af modeller og gennemgang af/valg af eksisterende projekt, genbrug af modeller og gennemgang af `azure.yaml`.
- Arbejdsgangen fra lokalt miljø til cloud dækker test med Agent Inspector, omkostninger ved modelkald understøttet af Azure, fjernbygning af kode, påkaldelse af udrullede ressourcer, cloud-sporing, forhåndsvisning af udrulning, logge og diagnosticering.
- Separat vejledning i evaluering dækker generering og gennemgang af datasæt/rubrikker, konfiguration af en navngiven evaluering, registrering af aktiver og inspektion af resultater. Ældre instruktioner om optimering af evaluering/forbliver historik om migrering og er ikke det aktuelle udgivelsesgrundlag.
- Foundry CI/CD-vejledningen dækker installation af udvidelser på runneren, godkendt udrulning, adgang til evalueringsaktiver/og en eksplicit kvalitetsport.
- Vejledningen i oprydning skelner mellem nyoprettede og genbrugte Foundry-projekter. Workshoppen linker til den separate GA-øvelse uden at erstatte dens tests, der er specifikke for eksemplet.
- Kursnavigation, læringsmål, forudsætninger for opsætning, oversigt, ofte stillede spørgsmål og studievejledning afspejler GA-arbejdsgangen. Genererede oversættelser redigeres ikke manuelt.

#### Omfang af gennemgangen
- Baseret på GA-meddelelsen, tilknyttet Microsoft Learn-vejledning og konfigurationen af det opstrøms eksempel. Der blev ikke udført liveklargøring i Azure, udrulning, modelkald eller evaluering.
- At pakken er GA betyder ikke, at alle valgfrie funktioner, uafhængige udvidelser eller SDK'er er GA, og det er heller ikke en certificering af, at eksemplerne er klar til produktion.

### [v3.24.0]- 2026-11-04

#### Rettet
- Reparerede den engelske kursnavigation, stier til flyttede sider, manglende ankre og forældede eksterne referencer, herunder linket fra kapitel 2 til produktionsvejledningen om AI.
- Gennemgik den aktuelle vejledning i forhold til de udgivne versioner af AZD 1.37.2, agents 1.0.0-beta.23 og evaluations 1.0.0-beta.2. Dokumenterede den separate `azd ai eval` arbejdsgang og migrering af optimeringskonfiguration.
- Korrigerede CLI-flag, der ikke understøttes, grænser for godkendelse, vejledning om hemmeligheder i miljøet i klartekst/opdateringer af infrastruktur, modelkonfiguration og destruktive eksempler på gendannelse.
- Opdaterede workshoppen i forhold til det aktuelle AI Agents-eksempel, herunder faktiske hooks, konfigurationsinput, evalueringstests, indgangspunkter til red teaming og observerbarhed.
- Korrigerede påstande om eksempelimplementeringen og reparerede tilknyttede problemer med applikationens/infrastruktur/konfiguration. Materiale om detailhandelsarkitektur skelnes tydeligt fra en komplet fungerende applikation.
- Genskabte CodeQL-sprogmatricen, valgte den understøttede Node.js 24 til devcontaineren og ændrede opsætningsvalidatorerne, så de rapporterer versionskommandoer, der mislykkes.

#### Tilføjede
- en offlinekontrol af engelske links/med ankre, regressionstests og et dokumentationsworkflow, der også bygger workshoppen i strict-tilstand. Genererede oversættelser og oversatte billeder er udeladt.

#### Valideringsomfang
- Kontrol af kildekode, syntaks, konfiguration, lokal funktionalitet og netværkslinks fastslår ikke, om liveudrulning i Azure er mulig, eller om kvoter, RBAC, regional modeltilgængelighed, fakturering, sikkerhedsoverholdelse eller produktionsparathed er på plads.
- Ældre poster nedenfor er historiske registreringer, ikke aktuelle instruktioner til kommandoer eller udgivelser.

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1-opdatering: Opdatering af versionsaktualitet
**Denne version validerer kurset på ny i forhold til `azd` `1.27.1` (juli 2026, seneste stabile udgivelse) og den aktuelle AI-agentudvidelse i preview `azure.ai.agents` `1.0.0-beta.5`, så alle bannere med teksten "valideret i forhold til" er opdateret efter udgivelserne 1.26.0, 1.27.0 og 1.27.1.**

#### Ændret
- **✅ Valideringsgrundlaget opdateret** fra `azd 1.25.6` (juni 2026) til `azd 1.27.1` (juli 2026) i README-filen i roden, alle kapitlernes README-filer, lektionen om devcontainere i kapitel 1 (herunder eksempler med fastlåste versioner), lektionen om brugerdefinerede skabeloner i kapitel 4, lektionen om multi-agent-systemer i kapitel 5 og workshopdokumentationen
- **🤖 Grundlaget for kapitel 2 opdateret** fra `azd 1.23.12` (marts 2026) til `azd 1.27.1` i `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`, og `microsoft-foundry-integration.md`datoerne i valideringsnoterne opdateret til 2026-07-13
- **🧩 AI-agentudvidelsen opgraderet** fra `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` til den aktuelle `1.0.0-beta.5` udgivelse i README-filen for kapitel 2 og `agents.md`
- **🧪 Valideringseksemplet for workshoppen** (`azd version` output) opdateret til `1.27.1`

#### Bemærkninger om relevante azd-udgivelser (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Go-understøttelse af Azure Functions på Flex Consumption, `azd config sub-filter` abonnementsfiltre pr. lejer, selvstændige udvidelsespakker (`azd x pack --bundle`), og `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Modellér Azure AI Foundry-projekter/agenter direkte i `azure.yaml` (uden Bicep/init uden Terraform), understøttelse af containerudrulning til App Service (`host: appservice` + `language: docker`), direkte `-s/--source` til `azd extension` kommandoer, og `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` flag for `azd extension install`, forældede modeller udeladt fra katalogets/kvotemeddelelser som standard samt flere fejlrettelser

#### Opdaterede filer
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

#### Udfyldning af huller for begyndere #2: Udarbejdelse af skabeloner, devcontainere, Pulumi, Azure DevOps, tjenesteprincipaler og mere
**Denne version lukker de resterende mellemniveaugab, som blev afdækket af analysen azd-coverage: hvordan man udarbejder og udgiver sin egen skabelon, reproducerbare devcontainer-/miljøer i Codespaces, Pulumi-infrastrukturudbyderen, en CI-/CD-gennemgang i Azure DevOps, godkendelse med tjenesteprincipaler og vejledning om valg af vært (AKS/Spring Apps), `azd restore`/`azd package` forklaringer, fejlhåndtering af hooks og praksis for/delte miljøer.**

#### Tilføjet
- **🧱 Ny lektion i kapitel 4** `docs/chapter-04-infrastructure/custom-templates.md` — udarbejdelse af din egen azd-skabelon: påkrævet struktur (`azure.yaml`, `infra/`, `src/`), `metadata.template` feltet, parameterisering af infrastruktur med `uniqueString()` ressourcetokenet og `azd-env-name` mærket, lokal test med `azd init --template <local-path>`, udgivelse til GitHub og indsendelse til Awesome AZD-galleriet
- **📦 Ny lektion i kapitel 1** `docs/chapter-01-foundation/dev-containers.md` — reproducerbare azd-miljøer med Dev Containers og GitHub Codespaces: et minimalt `.devcontainer/devcontainer.json` med den officielle `ghcr.io/azure/azure-dev/azd` funktion, sprogspecifikke funktioner, `docker-in-docker` til containerhosts og `azd auth login --use-device-code` til ekstern logon
- **🧩 Pulumi med azd** afsnit i `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, Pulumi-mappestruktur, stakke knyttet til azd-miljøer og påkrævede outputs/tagging og den identiske `azd up` / `azd down` arbejdsgang
- **🎯 Vejledning om valg af vært** i `docs/chapter-04-infrastructure/provisioning.md` — en begyndervenlig sammenligning af `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`og `springapp`, med vejledning om, hvornår man skal vælge AKS eller Azure Spring Apps
- **🛠️ Gennemgang af CI/CD i Azure DevOps** i `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, tjenesteforbindelse med workload identity federation (OIDC), den genererede `azure-dev.yml`og opsætning af variabelgrupper
- **🔑 Tjenesteprincipaler (Mønster 4)** tilføjet til `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, ikke-interaktiv `azd auth login` med klienthemmelighed kontra fødereret/OIDC-legitimationsoplysninger, hvornår de skal bruges, og sikker opbevaring af legitimationsoplysninger
- **🪝 Fejlhåndtering af hooks** underafsnit i `docs/chapter-04-infrastructure/deployment-guide.md` — afslutningskoder og `set -e`, `continueOnError`, test af hooks isoleret med `azd hooks run`, OS-specifikke shells og `--debug`
- **👥 Team- / delte miljøer** afsnit i `docs/chapter-03-configuration/configuration.md` — hvad der ligger i `.azure/`, hvad der skal føjes til gitignore, miljøer pr. udvikler, `azd env list`/`select`og angivelse af miljøværdier i CI/CD
- **🧰 `azd restore` og udvidede `azd package`** forklaringer i `resources/cheat-sheet.md` — gendannelse af afhængigheder og opbygning af et udrulningsklart artefakt uden at udrulle det

#### Ændret
- **🧭 lektionstabellen for kapitel 4** opdateret med den nye lektion »Opret din egen skabelon« (Lektion 3)
- **🧭 lektionstabellen for kapitel 1** opdateret med den nye lektion »Dev-containere og Codespaces« (Lektion 5); navigationssidefødder er forbundet mellem `bring-your-own-app.md` og `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Begynderøvelse med udfyldning af huller: Praktisk lektion om flere AI-agenter, »Brug din egen app«, Terraform og CI/CD-gennemgang
**Denne version lukker de største huller i en komplet begyndervejledning ved at tilføje to nye praktiske lektioner (en udrulningsklar gennemgang af flere AI-agenter og tilføjelse af azd til en eksisterende app), en introduktion til hooks for begyndere, et afsnit om Terraform med azd, en trinvis gennemgang af en GitHub Actions-pipeline, en forklaring af de nye forhåndsvisningsudvidelser og en eksplicit tjekliste til verificering af udrulningen.**

#### Tilføjet
- **🤝 Ny lektion i kapitel 5** `docs/chapter-05-multi-agent/multi-agent-basics.md` — en fuldt praktisk, udrulningsklar gennemgang med to agenter (orkestrator + specialister) ved hjælp af en rigtig skabelon (`contoso-creative-writer`), herunder hvornår man bør bruge flere agenter, `azd up` arbejdsforløbet, forståelse af de udrullede ressourcer, sporing på tværs af agenter, tilpasning og oprydning
- **📦 Ny lektion i kapitel 1** `docs/chapter-01-foundation/bring-your-own-app.md` — sådan føjer du azd til et eksisterende projekt med `azd init` (»brug kode i den aktuelle mappe«), forståelse af `azure.yaml` og `infra/`, `azd infra generate`, registrering af værten og udrulning med `azd up`
- **🌐 Terraform med azd** afsnit tilføjet til `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` konfiguration, `.tf` mappestruktur, påkrævede `AZURE_*` outputs og `azd-env-name` mærkning samt det samme `azd up` / `azd down` arbejdsforløb (lukker hullet, hvor Terraform-understøttelse blev nævnt, men kun Bicep blev vist)
- **⚙️ Trinvis gennemgang af GitHub Actions** i `docs/chapter-08-production/production-ai-practices.md` — fra GitHub-repo til automatiserede udrulninger: `azd pipeline config`, OIDC-fødererede legitimationsoplysninger (ingen gemte hemmeligheder), den genererede `azure-dev.yml`samt vejledning om hemmeligheder kontra variabler
- **🪝 Introduktion til »Er du ny inden for hooks?« for begyndere** i `docs/chapter-04-infrastructure/deployment-guide.md` — hvad et hook er, en tabel over hook-faser, et minimalt første hook og manuel kørsel af hooks med `azd hooks run`
- **✅ "Tjek din udrulning"-tjekliste** føjet til trin 5 i `docs/chapter-01-foundation/first-project.md` — røgtest, kontrol af sundhedsendepunkt og eksplicitte succeskriterier
- **🧩 Forklaring af nye forhåndsvisningsudvidelser** `azure.ai.skills` og `azure.ai.connections` (hvad de er, og hvornår du skal bruge dem) i `docs/chapter-08-production/production-ai-practices.md`

#### Ændret
- **🧭 lektionstabellen for kapitel 5** rettet: `multi-agent-basics.md` er nu lektion 1 (den eneste fuldt praktiske lektion), med tydelig angivelse af, at lektion 2 findes i kapitel 6, og at Retail-scenariet er en arkitekturplan, ikke en skabelon, der kan bruges med én kommando
- **🧭 lektionstabellen for kapitel 1** indeholder nu den nye lektion »Brug din egen app« (Lektion 4)
- **🔗 Navigationssidefødder** opdateret: `first-project.md` linker nu videre til `bring-your-own-app.md`

#### Rettet
- **🧱 Lukket Terraform-hullet mellem det, der blev nævnt, og det, der manglede** — kurset henviste tidligere til Terraform-understøttelse uden at vise den
- **🔀 Rettede vildledende krydsreferencer i kapitel 5** som gav indtryk af, at der fandtes en komplet implementering med flere agenter, selvom der kun var en arkitekturplan

#### Opdaterede filer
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

#### Opdatering til AZD 1.25.6, fulde kommandoer til agentlivscyklussen og Aspire-omdøbning
**Denne version validerer kurset på ny i forhold til `azd` `1.25.6` (juni 2026) og `azure.ai.agents` `0.1.40-preview` udvidelsen, og udvider AI-vejledningen fra »opret en agent med stilladsering« til hele agentens livscyklus (test → evaluér → optimér → inspicér → slet), fremhæver de nye `azure.ai.skills` og `azure.ai.connections` forhåndsvisningsudvidelser og nævner produktnavneændringen fra ».NET Aspire« til »Aspire«.**

#### Tilføjet
- **🔁 Fuld dækning af agentlivscyklussen** for begyndere og AI-ingeniører på tværs af dokumentationen:
  - `docs/chapter-01-foundation/azd-basics.md` — livscyklustabel (opret stillads → test → mål → forbedr → inspicér → ryd op) føjet til afsnittet om udvidelser og AI-kommandoer
  - `docs/chapter-08-production/production-ai-practices.md` — Nyt afsnit om »Håndtering af agentens livscyklus«, der dækker `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, og `delete --force`
  - `resources/cheat-sheet.md` — Udvidede AI-agentkommandoer med `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, og `delete --force`
- **🧩 Nye forhåndsvisningsudvidelser** dokumenteret: `azure.ai.skills` (genanvendelige agentfærdigheder) og `azure.ai.connections` (Foundry-forbindelser) føjet til tabellen over udvidelser og snydearket
- **⏱️ Vejledning om svartider** — `azd ai agent invoke` eksemplerne bemærker nu, at den udskriver den samlede latenstid og tiden til første byte
- **📌 Versionsbanner** i rodens README, der henviser kursister til `azd version` og `azd upgrade`

#### Ændret
- **✅ Valideringsgrundlaget opdateret** fra `azd 1.23.12` (marts 2026) til `azd 1.25.6` (juni 2026) i alle kapitel-README-filer og workshopdokumenterne
- **🤖 Bemærkning om udvidelser i kapitel 2** opdateret fra `azure.ai.agents` `0.1.18-preview` til `0.1.40-preview`
- **🧪 Valideringseksempel fra workshoppen** (`azd version` output) opdateret til `1.25.6`
- **🧭 README-afsnittet »Hvad er nyt i azd i dag"** opdateret, så det fremhæver agentens samlede livscyklus, nye AI-udvidelser og nylige forbedringer af brugervenligheden (`azd init` idempotens, `azd auth login` rydning af forældede tokens, `azd tool` prompt ved første kørsel)
- **📖 agents.md i kapitel 2 (Mulighed 4)** henviser nu kursisterne til kommandoerne for livscyklussen efter udrulning i stedet for at stoppe ved `azd up`

#### Rettet
- **🏷️ Produktnavngivning** — tilføjet en bemærkning om Aspire-omdøbningen (».NET Aspire« hedder nu blot »Aspire«); azd's Aspire-understøttelse er uændret
- **🔎 Validering af liveudgivelser** bekræftet i Azure Developer CLI's udgivelsesfeed: stabil CLI `1.25.6` (2026-06-12) og `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### Opdaterede filer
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

#### Præcisering af introduktionen for begyndere, validering af opsætningen og endelig oprydning i AZD-kommandoer
**Denne version følger op på AZD 1.23-valideringsgennemgangen med en dokumentationsopdatering for begyndere: Den præciserer vejledningen om AZD-først-godkendelse, tilføjer scripts til lokal validering af opsætningen, verificerer centrale kommandoer mod den aktive AZD CLI og fjerner de sidste forældede referencer til kommandoer fra den engelske kilde uden for ændringsloggen.**

#### Tilføjet
- **🧪 Scripts til validering af opsætningen for begyndere** med `validate-setup.ps1` og `validate-setup.sh` så kursisterne kan bekræfte, at de nødvendige værktøjer er installeret, før de begynder på kapitel 1
- **✅ Indledende trin til validering af opsætningen** i rodens README og README-filen for kapitel 1, så manglende forudsætninger opdages, før `azd up`

#### Ændret
- **🔐 Vejledning om godkendelse for begyndere** behandler nu konsekvent `azd auth login` som den primære metode til AZD-arbejdsforløb, mens `az login` angives som valgfri, medmindre Azure CLI-kommandoer bruges direkte
- **📚 Introduktionsforløbet i kapitel 1** henviser nu kursisterne til at validere deres lokale opsætning før installation, godkendelse og de første trin i udrulningen
- **🛠️ Meddelelser fra validatoren** adskiller nu tydeligt obligatoriske krav fra valgfrie Azure CLI-advarsler for begynderforløbet, der kun bruger AZD
- **📖 Dokumentation om konfiguration, fejlfinding og eksempler** skelner nu mellem påkrævet AZD-godkendelse og valgfri Azure CLI-logon, hvor begge tidligere blev præsenteret uden kontekst

#### Rettet
- **📋 Resterende referencer til kommandoer fra den engelske kilde** opdateret til aktuelle AZD-former, herunder `azd config show` i snydearket og `azd monitor --overview` hvor der var tænkt vejledning til oversigtssiden i Azure Portal
- **🧭 Påstande rettet mod begyndere i kapitel 1** tonet ned for at undgå overdrevne løfter om garanteret fejlfrihed eller tilbageførsel på tværs af alle skabeloner og Azure-ressourcer
- **🔎 Livevalidering af CLI** bekræftede aktuel understøttelse af `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, og `azd down --force --purge`

#### Opdaterede filer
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

#### Validering af AZD 1.23.12, udvidelse af workshopmiljøet og opdatering af AI-modeller
**Denne version gennemfører en valideringsrunde af dokumentationen i forhold til `azd` `1.23.12`, opdaterer forældede AZD-kommandoeksempler, opdaterer vejledningen om AI-modeller til de aktuelle standardindstillinger og udvider workshopinstruktionerne, så de ud over GitHub Codespaces også understøtter dev-containere og lokale kloner.**

#### Tilføjet
- **✅ Valideringsnoter i centrale kapitler og workshopdokumenter** for at tydeliggøre det testede AZD-grundlag for kursister, der bruger nyere eller ældre CLI-versioner
- **⏱️ Vejledning om tidsgrænser for udrulning** for langvarige AI-app-udrulninger med `azd deploy --timeout 1800`
- **🔎 Trin til inspektion af udvidelser** med `azd extension show azure.ai.agents` i dokumentationen om AI-arbejdsforløb
- **🌐 Udvidet vejledning om workshopmiljøer** der dækker GitHub Codespaces, dev-containere og lokale kloner med MkDocs

#### Ændret
- **📚 README-filer med kapitelintroduktioner** nævner nu konsekvent validering i forhold til `azd 1.23.12` på tværs af afsnittene om grundlæggende emner, konfiguration, infrastruktur, flere agenter, forberedelse før udrulning, fejlfinding og produktion
- **🛠️ AZD-kommandoreferencer** opdateret til aktuelle former på tværs af dokumentationen:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` eller `azd env get-value(s)` afhængigt af konteksten
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` hvor der er tænkt en oversigt over Application Insights
- **🧪 Eksempler på forhåndsvisning af klargøring** forenklet til aktuel understøttet brug, såsom `azd provision --preview` og `azd provision --preview -e production`
- **🧭 Workshopforløb** opdateret, så kursisterne kan gennemføre øvelserne i Codespaces, en dev-container eller en lokal klon i stedet for at antage, at de kun kan køres i Codespaces
- **🔐 Vejledning om godkendelse** foretrækker nu `azd auth login` til AZD-arbejdsforløb, mens `az login` angives som valgfri, når Azure CLI-kommandoer bruges direkte

#### Rettet
- **🪟 Installationskommandoer til Windows** normaliseret til den aktuelle `winget` pakkeformatering i installationsvejledningen
- **🐧 Vejledning om Linux-installation** rettet, så den undgår ikke-understøttede distributionsspecifikke instruktioner om `azd` pakkehåndtering og i stedet henviser til udgivelsesfiler, hvor det er relevant
- **📦 Eksempler på AI-modeller** opdateret fra ældre standarder som `gpt-35-turbo` og `text-embedding-ada-002` til aktuelle eksempler som `gpt-4.1-mini`, `gpt-4.1`, samt `text-embedding-3-large`
- **📋 Udrulnings- og diagnosticeringssnippets** rettet til at bruge aktuelle miljø- og statuskommandoer i logfiler, scripts og fejlfindingstrin
- **⚙️ Vejledning til GitHub Actions** opdateret fra `Azure/setup-azd@v1.0.0` til `Azure/setup-azd@v2`
- **🤖 MCP/vejledning om Copilot-samtykke** opdateret fra `azd mcp consent` til `azd copilot consent list`

#### Forbedret
- **🧠 vejledning til AI-kapitlet** forklarer nu bedre adfærd, der afhænger af preview `azd ai` samt login, der er specifikt for lejeren, aktuel brug af udvidelser og opdaterede anbefalinger til modeludrulning
- **🧪 Workshopinstruktioner** bruger nu mere realistiske versionseksempler og tydeligere formuleringer om miljøopsætning til praktiske øvelser
- **📈 Dokumentation om produktion og fejlfinding** stemmer nu bedre overens med aktuelle eksempler på overvågning, reservemodeller og omkostningsniveauer

#### Opdaterede filer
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

#### AZD AI CLI-kommandoer, indholdsvalidering og udvidelse af skabeloner
**Denne version tilføjer `azd ai`, `azd extension`, samt `azd mcp` kommandodækning på tværs af alle AI-relaterede kapitler, retter ødelagte links og forældet kode i agents.md, opdaterer oversigtsarket og gennemgribende reviderer afsnittet Eksempelskabeloner med validerede beskrivelser og nye Azure AI AZD-skabeloner.**

#### Tilføjet
- **🤖 dækning af AZD AI CLI** på tværs af 7 filer (tidligere kun i kapitel 8):
  - `docs/chapter-01-foundation/azd-basics.md` — Nyt afsnit "Udvidelser og AI-kommandoer", der introducerer `azd extension`, `azd ai agent init`, samt `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — Valgmulighed 4: `azd ai agent init` med sammenligningstabel (skabelon- kontra manifesttilgang)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — Underafsnittene "AZD-udvidelser til Foundry" og "Agentbaseret udrulning"
  - `docs/chapter-05-multi-agent/README.md` — Hurtig start viser nu både udrulningsforløb med skabelon og manifest
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Afsnittet Udrulning indeholder nu `azd ai agent init` valgmulighed
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — Underafsnittet "AZD AI-udvidelseskommandoer til diagnosticering"
  - `resources/cheat-sheet.md` — Nyt afsnit "AI- og udvidelseskommandoer" med `azd extension`, `azd ai agent init`, `azd mcp`, samt `azd infra generate`
- **📦 Nye AZD AI-eksempelskabeloner** i `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — .NET RAG-chat med Blazor WebAssembly, Semantic Kernel og understøttelse af stemmechat
  - **azure-search-openai-demo-java** — Java RAG-chat med Langchain4J og ACA/muligheder for AKS-udrulning
  - **contoso-creative-writer** — Kreativ skriveapp med flere agenter, der bruger Azure AI Agent Service, Bing Grounding og Prompty
  - **serverless-chat-langchainjs** — Serverløs RAG med Azure Functions + LangChain.js + Cosmos DB og understøttelse af lokal udvikling med Ollama
  - **chat-with-your-data-solution-accelerator** — RAG-accelerator til virksomheder med administrationsportal, Teams-integration og PostgreSQL/muligheder for Cosmos DB
  - **azure-ai-travel-agents** — Referenceapp til MCP-orkestrering med flere agenter og servere i .NET, Python, Java og TypeScript
  - **azd-ai-starter** — Minimal Bicep-startskabelon til Azure AI-infrastruktur
  - **🔗 Link til Awesome AZD AI Gallery** — Henvisning til [awesome-azd AI-galleriet](https://azure.github.io/awesome-azd/?tags=ai) (over 80 skabeloner)

#### Rettet
- **🔗 navigation i agents.md**: Forrige/og Næste-links stemmer nu overens med rækkefølgen af lektionerne i kapitel 2's README (Microsoft Foundry-integration → Agenter → AI-modeludrulning)
- **🔗 ødelagte links i agents.md**: `production-ai-practices.md` rettet til `../chapter-08-production/production-ai-practices.md` (3 forekomster)
- **📦 forældet kode i agents.md**: Erstattet `opencensus` med `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 ugyldigt API i agents.md**: Flyttet `max_tokens` fra `create_agent()` til `create_run()` som `max_completion_tokens`
- **🔢 tokenoptælling i agents.md**: Erstattet et groft `len//4` estimat med `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: Tjenesterne er rettet fra "Cognitive Search + App Service" til "Azure AI Search + Azure Container Apps" (standardværten blev ændret i oktober 2024)
- **contoso-chat**: Beskrivelsen er opdateret, så den henviser til Azure AI Foundry + Prompty og stemmer overens med repoets faktiske titel og teknologistak

#### Fjernet
- **ai-document-processing**: Fjernet henvisning til en skabelon, der ikke fungerer (repoet er ikke offentligt tilgængeligt som en AZD-skabelon)

#### Forbedret
- **📝 øvelser i agents.md**: Øvelse 1 viser nu det forventede output og `azd monitor` trin; Øvelse 2 indeholder den fulde `FunctionTool` registreringskode; Øvelse 3 erstatter vage instruktioner med konkrete `prepdocs.py` kommandoer
- **📚 ressourcer i agents.md**: Dokumentationslinks er opdateret til den aktuelle dokumentation og hurtigstart for Azure AI Agent Service
- **📋 tabellen Næste trin i agents.md**: Tilføjet et link til AI Workshop Lab, så kapitlet dækkes fuldstændigt

#### Opdaterede filer
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### Forbedret kursusnavigation
**Denne version forbedrer navigationen mellem kapitler i README.md med et forbedret tabelformat.**

#### Ændret
- **Kursusoversigtstabel**: Forbedret med direkte links til lektioner, tidsestimater og kompleksitetsvurderinger
- **Oprydning i mapper**: Overflødige gamle mapper fjernet (udrulning/, introduktion/, før-udrulning/, fejlfinding/)
- **Validering af links**: Alle 21+ interne links i kursusoversigtstabellen er blevet kontrolleret

### [v3.16.0] - 2026-02-05

#### Opdatering af produktnavne
**Denne version opdaterer produktreferencer til Microsofts aktuelle branding.**

#### Ændret
- **Microsoft Foundry → Microsoft Foundry**: Alle referencer er opdateret på tværs af filer, der ikke er oversættelser
- **Azure AI Agent Service → Foundry Agents**: Tjenestenavnet er opdateret, så det afspejler den aktuelle branding

#### Opdaterede filer
- `README.md` - Kursussets primære landingsside
- `changelog.md` - Versionshistorik
- `course-outline.md` - Kursusstruktur
- `docs/chapter-02-ai-development/agents.md` - Vejledning til AI-agenter
- `examples/README.md` - Dokumentation af eksempler
- `workshop/README.md` - Workshoplandingsside
- `workshop/docs/index.md` - Workshopindeks
- `workshop/docs/instructions/*.md` - Alle instruktionsfiler til workshops

---

### [v3.15.0] - 2026-02-05

#### Større omstrukturering af repoet: kapitelbaserede mappenavne
**Denne version omstrukturerer dokumentationen i dedikerede kapitelfoldere for at gøre navigationen tydeligere.**

#### Omdøbning af mapper
Gamle mapper er erstattet af mapper med kapitelnumre:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Tilføjet nyt: `docs/chapter-05-multi-agent/`

#### Flytning af filer
| Fil | Fra | Til |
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
| Alle filer om før-udrulning | pre-deployment/ | chapter-06-pre-deployment/ |
| Alle filer om fejlfinding | troubleshooting/ | chapter-07-troubleshooting/ |

#### Tilføjet
- **📚 README-filer til kapitler**: Oprettet README.md i hver kapitelmappe med:
  - Læringsmål og varighed
  - Lektionenes tabel med beskrivelser
  - Kommandoer til hurtig start
  - Navigation til andre kapitler

#### Ændret
- **🔗 Alle interne links opdateret**: Over 78 stier opdateret på tværs af alle dokumentationsfiler
- **🗺️ Primær README.md**: Kursusoversigten er opdateret med den nye kapitelstruktur
- **📝 eksempler/README.md**: Krydsreferencer til kapitelmapper er opdateret

#### Fjernet
- Gammel mappestruktur (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### Omstrukturering af repoet: kapittelnavigation
**Denne version tilføjede README-filer til navigation mellem kapitler (erstattet af v3.15.0).**

---

### [v3.13.0] - 2026-02-05

#### Ny vejledning til AI-agenter
**Denne version tilføjer en omfattende vejledning i udrulning af AI-agenter med Azure Developer CLI.**

#### Tilføjet
- **🤖 docs/microsoft-foundry/agents.md**: Omfattende vejledning, der dækker:
  - Hvad AI-agenter er, og hvordan de adskiller sig fra chatbots
  - Tre agentskabeloner til hurtig start (Foundry Agents, Prompty, RAG)
  - Arkitekturmønstre for agenter (enkelt agent, RAG, flere agenter)
  - Konfiguration og tilpasning af værktøjer
  - Overvågning og måling af metrikker
  - Omkostningsovervejelser og optimering
  - Almindelige fejlfindingsscenarier
  - Tre praktiske øvelser med succeskriterier

#### Indholdsstruktur
- **Introduktion**: Agentbegreber for begyndere
- **Hurtig start**: Udrul agenter med `azd init --template get-started-with-ai-agents`
- **Arkitekturmønstre**: Visuelle diagrammer over agentmønstre
- **Konfiguration**: Opsætning af værktøjer og miljøvariabler
- **Overvågning**: Application Insights-integration
- **Øvelser**: Trinvis praktisk læring (20-45 minutter hver)

---

### [v3.12.0] - 2026-02-05

#### Opdatering af DevContainer-miljø
**Denne version opdaterer udviklingscontainerens konfiguration med moderne værktøjer og bedre standardindstillinger til AZD-læringsoplevelsen.**

#### Ændret
- **🐳 Basisafbildning**: Opdateret fra `python:3.12-bullseye` til `python:3.12-bookworm` (nyeste stabile Debian-version)
- **📛 Containernavn**: Omdøbt fra "Python 3" til "AZD for Beginners" for tydelighedens skyld

#### Tilføjet
- **🔧 Nye Dev Container-funktioner**:
  - `azure-cli` med Bicep-understøttelse aktiveret
  - `node:20` (LTS-version til AZD-skabeloner)
  - `github-cli` til administration af skabeloner
  - `docker-in-docker` til udrulning af containerapps

- **🔌 Videresendelse af porte**: Forudkonfigurerede porte til almindelig udvikling:
  - 8000 (MkDocs-forhåndsvisning)
  - 3000 (Webapps)
  - 5000 (Python Flask)
  - 8080 (API'er)

- **🧩 Nye VS Code-udvidelser**:
  - `ms-python.vscode-pylance` - Forbedret Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Understøttelse af Azure Functions
  - `ms-azuretools.vscode-docker` - Understøttelse af Docker
  - `ms-azuretools.vscode-bicep` - Understøttelse af Bicep-sproget
  - `ms-azure-devtools.azure-resource-groups` - Administration af Azure-ressourcer
  - `yzhang.markdown-all-in-one` - Redigering af Markdown
  - `DavidAnson.vscode-markdownlint` - Linting af Markdown
  - `bierner.markdown-mermaid` - Understøttelse af Mermaid-diagrammer
  - `redhat.vscode-yaml` - Understøttelse af YAML (for azure.yaml)
  - `eamodio.gitlens` - Git-visualisering
  - `mhutchie.git-graph` - Git-historik

- **⚙️ VS Code-indstillinger**: Tilføjede standardindstillinger for Python-fortolker, formatering ved lagring og fjernelse af overflødige mellemrum

- **📦 Opdateret requirements-dev.txt**:
  - Tilføjet MkDocs-minimeringsplugin
  - Tilføjet pre-commit til kodekvalitet
  - Tilføjet Azure SDK-pakker (azure-identity, azure-mgmt-resource)

#### Rettet
- **Kommando efter oprettelse**: Kontrollerer nu installationen af AZD og Azure CLI, når containeren starter

---

### [v3.11.0] - 2026-02-05

#### Gennemgribende forbedring af README med fokus på begyndere
**Denne version gør README.md betydeligt mere tilgængelig for begyndere og tilføjer vigtige ressourcer til AI-udviklere.**

#### Tilføjet
- **🆚 Sammenligning af Azure CLI og AZD**: Tydelig forklaring med praktiske eksempler på, hvornår de enkelte værktøjer skal bruges
- **🌟 Nyttige AZD-links**: Direkte links til fællesskabets skabelongalleri og bidragsressourcer:
  - [Nyttigt AZD-galleri](https://azure.github.io/awesome-azd/) - Over 200 skabeloner, der er klar til udrulning
  - [Indsend en skabelon](https://github.com/Azure/awesome-azd/issues) - Bidrag fra fællesskabet
- **🎯 Hurtig startvejledning**: Forenklet introduktion med tre trin (Installer → Log på → Udrul)
- **📊 Navigationsoversigt baseret på erfaring**: Tydelig vejledning i, hvor man skal begynde, baseret på udviklerens erfaring

#### Ændret
- **README-struktur**: Omstruktureret med gradvis videregivelse af oplysninger – de vigtigste oplysninger først
- **Introduktionsafsnit**: Omskrevet for at forklare "magien ved `azd up`" for helt nye brugere
- **Fjernet dubleret indhold**: Fjernet det dublerede afsnit om fejlfinding
- **Fejlfindingskommandoer**: Rettet `azd logs` henvisning til at bruge gyldige `azd monitor --logs`

#### Rettet
- **🔐 Godkendelseskommandoer**: Tilføjet `azd auth login` og `azd auth logout` til cheat-sheet.md
- **Ugyldige kommandohenvisninger**: Fjernet de resterende `azd logs` fra fejlfindingsafsnittet i README

#### Bemærkninger
- **Omfang**: Ændringerne gælder hovedfilen README.md og ressourcen/cheat-sheet.md
- **Målgruppe**: Forbedringerne er specifikt målrettet udviklere, der er nye inden for AZD

---

### [v3.10.0] - 2026-02-05

#### Opdatering af nøjagtigheden af Azure Developer CLI-kommandoer
**Denne version retter ikke-eksisterende AZD-kommandoer i hele dokumentationen og sikrer, at alle kodeeksempler bruger gyldig syntaks for Azure Developer CLI.**

#### Rettet
- **🔧 Fjernet ikke-eksisterende AZD-kommandoer**: Omfattende gennemgang og rettelse af ugyldige kommandoer:
  - `azd logs` (findes ikke) → erstattet med `azd monitor --logs` eller Azure CLI-alternativer
  - `azd service` underkommandoer (findes ikke) → erstattet med `azd show` og Azure CLI
  - `azd infra import/export/validate` (findes ikke) → fjernet eller erstattet med gyldige alternativer
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` flag (findes ikke) → fjernet
  - `azd provision --what-if/--rollback` flag (findes ikke) → opdateret til at bruge `--preview`
  - `azd config validate` (findes ikke) → erstattet med `azd config list`
  - `azd info`, `azd history`, `azd metrics` (findes ikke) → fjernet

- **📚 Filer opdateret med kommandorettelser**:
  - `resources/cheat-sheet.md`: Større gennemgang af kommandohenvisninger
  - `docs/deployment/deployment-guide.md`: Rettede strategier for tilbageførsel og udrulning
  - `docs/troubleshooting/debugging.md`: Rettede afsnit om loganalyse
  - `docs/troubleshooting/common-issues.md`: Opdaterede fejlfindingskommandoer
  - `docs/troubleshooting/ai-troubleshooting.md`: Rettede AZD-fejlfindingsafsnit
  - `docs/getting-started/azd-basics.md`: Rettede overvågningskommandoer
  - `docs/getting-started/first-project.md`: Opdaterede eksempler på overvågning og fejlfinding
  - `docs/getting-started/installation.md`: Rettede eksempler på hjælp og version
  - `docs/pre-deployment/application-insights.md`: Rettede kommandoer til visning af logfiler
  - `docs/pre-deployment/coordination-patterns.md`: Rettede agentfejlfindingskommandoer

- **📝 Opdateret versionshenvisning**: 
  - `docs/getting-started/installation.md`: Ændret den fastkodede `1.5.0` version til en generisk `1.x.x` med link til udgivelser

#### Ændret
- **Strategier for tilbageførsel**: Opdateret dokumentationen, så den bruger Git-baseret tilbageførsel (AZD har ikke indbygget funktionalitet til tilbageførsel)
- **Visning af logfiler**: Erstattede henvisninger til `azd logs` med `azd monitor --logs`, `azd monitor --live`, og Azure CLI-kommandoer
- **Ydelsesafsnit**: Fjernet ikke-eksisterende parallelle/flag for inkrementel udrulning og angivet gyldige alternativer

#### Tekniske detaljer
- **Gyldige AZD-kommandoer**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Gyldige azd monitor-flag**: `--live`, `--logs`, `--overview`
- **Fjernede funktioner**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Bemærkninger
- **Verificering**: Kommandoer valideret mod Azure Developer CLI v1.23.x

---

### [v3.9.0] - 2026-02-05

#### Opdatering af workshopafslutning og dokumentationskvalitet
**Denne version færdiggør de interaktive workshopmoduler, retter alle ødelagte dokumentationslinks og forbedrer den overordnede indholdskvalitet for AI-udviklere, der bruger Microsoft AZD.**

#### Tilføjet
- **📝 CONTRIBUTING.md**: Nyt dokument med retningslinjer for bidrag, der indeholder:
  - Tydelige instruktioner til indberetning af problemer og forslag til ændringer
  - Dokumentationsstandarder for nyt indhold
  - Retningslinjer for kodeeksempler og konventioner for commit-meddelelser
  - Oplysninger om engagement i fællesskabet

#### Færdiggjort
- **🎯 Workshopmodul 7 (Afrunding)**: Fuldt færdiggjort afrundingsmodul med:
  - Omfattende opsummering af workshopresultater
  - Afsnit om tilegnede nøglebegreber inden for AZD, skabeloner og Microsoft Foundry
  - Anbefalinger til, hvordan læringsrejsen kan fortsætte
  - Udfordringsøvelser til workshoppen med sværhedsgrader
  - Links til feedback og support fra fællesskabet

- **📚 Workshopmodul 3 (Dekomponering)**: Opdaterede læringsmål med:
  - Vejledning i aktivering af GitHub Copilot med MCP-servere
  - Forståelse af AZD-skabelonens mappestruktur
  - Infrastruktur som kode (Bicep) organiseringsmønstre
  - Praktiske laboratorieinstruktioner

- **🔧 Workshopmodul 6 (Nedtagning)**: Færdiggjort med:
  - Mål for oprydning af ressourcer og omkostningsstyring
  - `azd down` brug til sikker nedlukning af infrastruktur
  - Vejledning i gendannelse af soft-slettede Cognitive Services
  - Ekstra forslag til udforskning af GitHub Copilot og Azure Portal

#### Rettet
- **🔗 Rettelser af ødelagte links**: Løst over 15 ødelagte interne dokumentationslinks:
  - `docs/ai-foundry/ai-model-deployment.md`: Rettede stier til microsoft-foundry-integration.md
  - `docs/troubleshooting/ai-troubleshooting.md`: Rettede stier til ai-model-deployment.md og production-ai-practices.md
  - `docs/getting-started/first-project.md`: Erstattede ikke-eksisterende cicd-integration.md med deployment-guide.md
  - `examples/retail-scenario.md`: Rettede stier til FAQ- og fejlfindingsvejledninger
  - `examples/container-app/microservices/README.md`: Rettede stier til kursusforsiden og udrulningsvejledningen
  - `resources/faq.md` og `resources/glossary.md`: Opdaterede henvisninger til AI-kapitlet
  - `course-outline.md`: Rettede henvisninger til instruktørvejledningen og AI-workshopøvelsen

- **📅 Statusbanner for workshoppen**: Opdateret fra "Under opbygning" til aktiv workshopstatus med datoen februar 2026

- **🔗 Navigation i workshoppen**: Rettede ødelagte navigationslinks i workshopfilen README.md, der pegede på den ikke-eksisterende mappe lab-1-azd-basics

#### Ændret
- **Præsentation af workshoppen**: Fjernede advarslen "under opbygning"; workshoppen er nu færdig og klar til brug
- **Ensartet navigation**: Sikrede, at alle workshopmoduler har korrekt navigation mellem modulerne
- **Henvisninger til læringsforløbet**: Opdaterede krydshenvisninger mellem kapitler, så de bruger de korrekte microsoft-foundry-stier

#### Valideret
- ✅ Alle engelske Markdown-filer har gyldige interne links
- ✅ Workshopmodulerne 0-7 er færdige og indeholder læringsmål
- ✅ Navigationen mellem kapitler og moduler fungerer korrekt
- ✅ Indholdet er velegnet til AI-udviklere, der bruger Microsoft AZD
- ✅ Begyndervenligt sprog og struktur er bevaret hele vejen igennem
- ✅ CONTRIBUTING.md giver tydelig vejledning til bidragydere i fællesskabet

#### Teknisk implementering
- **Validering af links**: Et automatiseret PowerShell-script verificerede alle interne links til .md-filer
- **Indholdsgennemgang**: Manuel gennemgang af workshoppen med hensyn til fuldstændighed og egnethed for begyndere
- **Navigationssystem**: Der blev anvendt ensartede navigationsmønstre for kapitler og moduler

#### Bemærkninger
- **Omfang**: Ændringerne gælder kun den engelske dokumentation
- **Oversættelser**: Oversættelsesmapperne blev ikke opdateret i denne version (Automatisk oversættelse synkroniseres senere)
- **Workshopvarighed**: Den færdige workshop giver nu 3-4 timers praktisk læring

---

### [v3.8.0] - 2025-11-19

#### Avanceret dokumentation: overvågning, sikkerhed og mønstre for flere agenter
**Denne version tilføjer omfattende lektioner i topklasse om Application Insights-integration, godkendelsesmønstre og koordinering af flere agenter til produktionsudrulninger.**

#### Tilføjet
- **📊 Lektion om Application Insights-integration**: i `docs/pre-deployment/application-insights.md`:
  - AZD-fokuseret udrulning med automatisk klargøring
  - Komplette Bicep-skabeloner til Application Insights og Log Analytics
  - Fungerende Python-applikationer med brugerdefineret telemetri (Over 1.200 linjer)
  - AI/mønstre for LLM-overvågning (Token fra Microsoft Foundry-modeller/omkostningssporing)
  - 6 Mermaid-diagrammer (arkitektur, distribueret sporing, telemetriflow)
  - 3 praktiske øvelser (advarsler, dashboards, AI-overvågning)
  - Kusto-forespørgselseksempler og strategier til omkostningsoptimering
  - Streaming af live-målinger og fejlfinding i realtid
  - 40-50 minutters læring med produktionsklare mønstre

- **🔐 Lektion om godkendelses- og sikkerhedsmønstre**: i `docs/getting-started/authsecurity.md`:
  - 3 godkendelsesmønstre (forbindelsesstrenge, Key Vault, administreret identitet)
  - Komplette Bicep-infrastrukturskabeloner til sikre udrulninger
  - Node.js-applikationskode med Azure SDK-integration
  - 3 komplette øvelser (aktivér administreret identitet, brugerdefineret identitet, Key Vault-rotation)
  - Bedste praksis for sikkerhed og RBAC-konfigurationer
  - Fejlfindingsvejledning og omkostningsanalyse
  - Produktionsklare mønstre for adgangskodefri godkendelse

- **🤖 Lektion om mønstre for koordinering af flere agenter**: i `docs/pre-deployment/coordination-patterns.md`:
  - 5 koordineringsmønstre (sekventiel, parallel, hierarkisk, hændelsesdrevet, konsensus)
  - Komplet implementering af orkestratortjeneste (Python/Flask, over 1.500 linjer)
  - 3 specialiserede agentimplementeringer (Research, Writer, Editor)
  - Service Bus-integration til meddelelseskøer
  - Cosmos DB-tilstandsstyring til distribuerede systemer
  - 6 Mermaid-diagrammer, der viser agentinteraktioner
  - 3 avancerede øvelser (timeout-håndtering, genforsøgslogik, kredsløbsafbryder)
  - Omkostningsoversigt ($240-565/måned) med optimeringsstrategier
  - Application Insights-integration til overvågning

#### Forbedret
- **Kapitel om forberedelse til udrulning**: Indeholder nu omfattende mønstre for overvågning og koordinering
- **Kapitel om at komme i gang**: Forbedret med professionelle godkendelsesmønstre
- **Produktionsparathed**: Komplet dækning fra sikkerhed til observerbarhed
- **Kursusoversigt**: Opdateret med henvisninger til nye lektioner i kapitel 3 og 6

#### Ændret
- **Læringsprogression**: Bedre integration af sikkerhed og overvågning gennem hele kurset
- **Dokumentationskvalitet**: Ensartede standarder i topklasse (95-97%) på tværs af nye lektioner
- **Produktionsmønstre**: Komplet dækning fra start til slut for virksomheders udrulninger

#### Forbedret
- **Udvikleroplevelse**: Tydelig vej fra udvikling til produktionsovervågning
- **Sikkerhedsstandarder**: Professionelle mønstre for godkendelse og håndtering af hemmeligheder
- **Observerbarhed**: Komplet Application Insights-integration med AZD
- **AI-arbejdsbelastninger**: Specialiseret overvågning af Microsoft Foundry-modeller og systemer med flere agenter

#### Valideret
- ✅ Alle lektioner indeholder komplet, fungerende kode (ikke kun kodestumper)
- ✅ Mermaid-diagrammer til visuel læring (19 i alt på tværs af 3 lektioner)
- ✅ Praktiske øvelser med verificeringstrin (9 i alt)
- ✅ Produktionsklare Bicep-skabeloner, der kan udrulles via `azd up`
- ✅ Omkostningsanalyse og optimeringsstrategier
- ✅ Fejlfindingsvejledninger og bedste praksis
- ✅ Videnskontrolpunkter med verificeringskommandoer

#### Resultater af dokumentationsvurderingen
- **docs/pre-deployment/application-insights.md**: - Omfattende vejledning i overvågning
- **docs/getting-started/authsecurity.md**: - Professionelle sikkerhedsmønstre
- **docs/pre-deployment/coordination-patterns.md**: - Avancerede arkitekturer med flere agenter
- **Samlet nyt indhold**: - Ensartede standarder for høj kvalitet

#### Teknisk implementering
- **Application Insights**: Log Analytics + brugerdefineret telemetri + distribueret sporing
- **Godkendelse**: Managed Identity + Key Vault + RBAC-mønstre
- **Multi-agent**: Service Bus + Cosmos DB + Container Apps + orkestrering
- **Overvågning**: Live-målinger + Kusto-forespørgsler + alarmer + dashboards
- **Omkostningsstyring**: Samplingstrategier, opbevaringspolitikker, budgetstyring

### [v3.7.0] - 2025-11-19

#### Forbedringer af dokumentationskvaliteten og nyt eksempel med Microsoft Foundry-modeller
**Denne version forbedrer dokumentationskvaliteten i hele arkivet og tilføjer et komplet implementeringseksempel med Microsoft Foundry Models og et gpt-4.1-chatinterface.**

#### Tilføjet
- **🤖 Chat-eksempel med Microsoft Foundry Models**: Komplet implementering af gpt-4.1 med fungerende implementering i `examples/azure-openai-chat/`:
  - Komplet Microsoft Foundry Models-infrastruktur (Implementering af gpt-4.1-model)
  - Python-baseret chatinterface til kommandolinjen med samtalehistorik
  - Key Vault-integration til sikker opbevaring af API-nøgler
  - Sporing af tokenforbrug og estimering af omkostninger
  - Begrænsning af anmodningshastighed og fejlhåndtering
  - Omfattende README med implementeringsvejledning på 35-45 minutter
  - 11 filer, der er klar til produktion (Bicep-skabeloner, Python-app, konfiguration)
- **📚 Dokumentationsøvelser**: Følgende praktiske øvelser blev føjet til konfigurationsvejledningen:
  - Øvelse 1: Konfiguration af flere miljøer (15 minutter)
  - Øvelse 2: Øvelse i håndtering af hemmeligheder (10 minutter)
  - Tydelige succeskriterier og bekræftelsestrin
- **✅ Bekræftelse af implementering**: Der blev tilføjet et afsnit om bekræftelse i implementeringsvejledningen:
  - Procedurer for tilstandskontrol
  - Tjekliste med succeskriterier
  - Forventede resultater for alle implementeringskommandoer
  - Hurtigreference til fejlfinding

#### Forbedret
- **eksempler/README.md**: Opdateret til kvalitetsniveau A (93%):
  - azure-openai-chat føjet til alle relevante afsnit
  - Antallet af lokale eksempler opdateret fra 3 til 4
  - Føjet til tabellen over AI-applikationseksempler
  - Integreret i Hurtig start for øvede brugere
  - Føjet til afsnittet Microsoft Foundry-skabeloner
  - Sammenligningsmatrixen og afsnittene om teknologifund opdateret
- **Dokumentationskvalitet**: Forbedret fra B+ (87%) → A- (92%) i hele docs-mappen:
  - Forventede resultater føjet til eksempler på kritiske kommandoer
  - Bekræftelsestrin medtaget for konfigurationsændringer
  - Praktiske øvelser styrker den hands-on-læring

#### Ændret
- **Læringsforløb**: Bedre integration af AI-eksempler for øvede elever
- **Dokumentationsstruktur**: Mere handlingsrettede øvelser med tydelige resultater
- **Bekræftelsesproces**: Der er tilføjet eksplicitte succeskriterier til vigtige arbejdsgange

#### Forbedret
- **Udvikleroplevelse**: Implementering af Microsoft Foundry Models tager nu 35-45 minutter (sammenlignet med 60-90 for komplekse alternativer)
- **Omkostningsgennemsigtighed**: Tydelige omkostningsestimater ($50-200/måned) for eksemplet med Microsoft Foundry Models
- **Læringssti**: AI-udviklere har et tydeligt startpunkt med azure-openai-chat
- **Dokumentationsstandarder**: Ensartede forventede resultater og bekræftelsestrin

#### Valideret
- ✅ Eksemplet med Microsoft Foundry Models fungerer fuldt ud med `azd up`
- ✅ Alle 11 implementeringsfiler er syntaktisk korrekte
- ✅ README-instruktionerne stemmer overens med den faktiske implementeringsoplevelse
- ✅ Dokumentationslinks opdateret mere end 8 steder
- ✅ Indekset over eksempler afspejler korrekt 4 lokale eksempler
- ✅ Ingen dublerede eksterne links i tabellerne
- ✅ Alle navigationsreferencer er korrekte

#### Teknisk implementering
- **Microsoft Foundry Models-arkitektur**: Mønster med gpt-4.1 + Key Vault + Container Apps
- **Sikkerhed**: Klar til Managed Identity, hemmeligheder i Key Vault
- **Overvågning**: Integration med Application Insights
- **Omkostningsstyring**: Tokenforbrugssporing og optimering af brug
- **Implementering**: En enkelt `azd up` kommando til komplet opsætning

### [v3.6.0] - 2025-11-19

#### Større opdatering: Eksempler på implementering af Container Apps
**Denne version introducerer omfattende, produktionsklare eksempler på implementering af containerapplikationer ved hjælp af Azure Developer CLI (AZD), med komplet dokumentation og integration i læringsstien.**

#### Tilføjet
- **🚀 Eksempler på Container Apps**: Nye lokale eksempler i `examples/container-app/`:
  - [Hovedvejledning](examples/container-app/README.md): Komplet oversigt over implementeringer med containere, hurtig start, produktion og avancerede mønstre
  - [Enkel Flask-API](../../examples/container-app/simple-flask-api): Begyndervenlig REST-API med skalering til nul, tilstandskontrol, overvågning og fejlfinding
  - [Mikrotjenestearkitektur](../../examples/container-app/microservices): Implementering med flere tjenester, klar til produktion (API Gateway, Product, Order, User, Notification), asynkron meddelelseshåndtering, Service Bus, Cosmos DB, Azure SQL, distribueret sporing, blue-green/canary-implementering
- **Bedste praksis**: Sikkerhed, overvågning, omkostningsoptimering og CI/CD-vejledning til containerbaserede arbejdsbelastninger
- **Kodeeksempler**: Komplet `azure.yaml`, Bicep-skabeloner og implementeringer af tjenester på flere sprog (Python, Node.js, C#, Go)
- **Test og fejlfinding**: Testscenarier fra start til slut, overvågningskommandoer, vejledning i fejlfinding

#### Ændret
- **README.md**: Opdateret med nye eksempler på Container Apps under "Lokale eksempler – containerapplikationer" og links til dem
- **eksempler/README.md**: Opdateret med fremhævelse af eksempler på Container Apps, tilføjelse af poster i sammenligningsmatrixen og opdatering af teknologi/arkitekturhenvisninger
- **Kursusoversigt og studievejledning**: Opdateret med henvisninger til nye eksempler på Container Apps og implementeringsmønstre i relevante kapitler

#### Valideret
- ✅ Alle nye eksempler kan implementeres med `azd up` og følger bedste praksis
- ✅ Krydshenvisninger og navigation i dokumentationen er opdateret
- ✅ Eksemplerne dækker scenarier fra begynder- til avanceret niveau, herunder produktionsklare mikrotjenester

#### Bemærkninger
- **Omfang**: Kun engelsk dokumentation og eksempler
- **Næste trin**: Udvid med flere avancerede containermønstre og CI/CD-automatisering i fremtidige versioner

### [v3.5.0] - 2025-11-19

#### Produktomdøbning: Microsoft Foundry
**Denne version gennemfører et omfattende navneskift fra "Microsoft Foundry" til "Microsoft Foundry" i al engelsk dokumentation i overensstemmelse med Microsofts officielle omdøbning.**

#### Ændret
- **🔄 Opdatering af produktnavn**: Komplet omdøbning fra "Microsoft Foundry" til "Microsoft Foundry"
  - Alle henvisninger i den engelske dokumentation i mappen er opdateret `docs/` mappe
  - Mappen omdøbt: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Filen omdøbt: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - I alt er 23 indholdshenvisninger opdateret i 7 dokumentationsfiler

- **📁 Ændringer i mappestrukturen**:
  - `docs/ai-foundry/` omdøbt til `docs/microsoft-foundry/`
  - Alle krydshenvisninger er opdateret, så de afspejler den nye mappestruktur
  - Navigationslinks valideret i al dokumentation

- **📄 Filomdøbninger**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Alle interne links er opdateret, så de henviser til det nye filnavn

#### Opdaterede filer
- **Kapitel­dokumentation** (7 filer):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 3 navigationslinks opdateret
  - `docs/microsoft-foundry/ai-workshop-lab.md` - 4 henvisninger til produktnavnet opdateret
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Brugte allerede Microsoft Foundry (fra tidligere opdateringer)
  - `docs/microsoft-foundry/production-ai-practices.md` - 3 henvisninger opdateret (oversigt, feedback fra fællesskabet, dokumentation)
  - `docs/getting-started/azd-basics.md` - 4 krydshenvisningslinks opdateret
  - `docs/getting-started/first-project.md` - 2 kapitelnavigationslinks opdateret
  - `docs/getting-started/installation.md` - 2 links til næste kapitel opdateret
  - `docs/troubleshooting/ai-troubleshooting.md` - 3 henvisninger opdateret (navigation, Discord-fællesskab)
  - `docs/troubleshooting/common-issues.md` - 1 navigationslink opdateret
  - `docs/troubleshooting/debugging.md` - 1 navigationslink opdateret

- **Kursusstrukturens filer** (2 filer):
  - `README.md` - 17 henvisninger opdateret (kursusoversigt, kapiteltitler, skabelonafsnit, indsigt fra fællesskabet)
  - `course-outline.md` - 14 henvisninger opdateret (oversigt, læringsmål, kursusressourcer)

#### Valideret
- ✅ Ingen tilbageværende henvisninger til mappestien "ai-foundry" i de engelske dokumenter
- ✅ Ingen tilbageværende henvisninger til produktnavnet "Microsoft Foundry" i de engelske dokumenter
- ✅ Alle navigationslinks fungerer med den nye mappestruktur
- ✅ Filer og mapper er omdøbt uden problemer
- ✅ Krydshenvisninger mellem kapitler er valideret

#### Bemærkninger
- **Omfang**: Ændringerne er kun foretaget i den engelske dokumentation i mappen `docs/` mappe
- **Oversættelser**: Oversættelsesmapper (`translations/`) ikke opdateret i denne version
- **Workshop**: Workshopmaterialer (`workshop/`) ikke opdateret i denne version
- **Eksempler**: Eksempelfiler kan stadig indeholde ældre navngivning (vil blive håndteret i en fremtidig opdatering)
- **Eksterne links**: Eksterne URL-adresser og henvisninger til GitHub-arkivet er uændrede

#### Overførselsvejledning for bidragydere
Hvis du har lokale grene eller dokumentation, der henviser til den gamle struktur:
1. Opdater mappereferencer: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Opdater filreferencer: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Erstat produktnavnet: "Microsoft Foundry" → "Microsoft Foundry"
4. Kontrollér, at alle interne dokumentationslinks stadig fungerer

---

### [v3.4.0] - 2025-10-24

#### Forbedringer af forhåndsvisning og validering af infrastruktur
**Denne version introducerer omfattende understøttelse af den nye forhåndsvisningsfunktion i Azure Developer CLI og forbedrer brugeroplevelsen i workshoppen.**

#### Tilføjet
- **🧪 Dokumentation af funktionen azd provision --preview**: Omfattende dækning af den nye funktion til forhåndsvisning af infrastruktur
  - Kommandoreference og brugseksempler i oversigtsarket
  - Detaljeret integration i klargøringsvejledningen med anvendelsestilfælde og fordele
  - Integration af kontrol før implementering for sikrere validering af implementeringer
  - Opdateringer af introduktionsvejledningen med sikkerhedsfokuseret bedste praksis for implementering
- **🚧 Workshopstatusbanner**: Professionelt HTML-banner, der angiver workshopudviklingens status
  - Farveovergangsdesign med byggeindikatorer, der kommunikerer tydeligt med brugerne
  - Tidsstempel for seneste opdatering for gennemsigtighed
  - Mobilvenligt design til alle enhedstyper

#### Forbedret
- **Infrastruktursikkerhed**: Forhåndsvisningsfunktion integreret i hele implementeringsdokumentationen
- **Validering før implementering**: Automatiserede scripts omfatter nu test af forhåndsvisning af infrastruktur
- **Udviklerarbejdsgang**: Kommandosekvenser opdateret, så forhåndsvisning indgår som bedste praksis
- **Workshopoplevelse**: Tydelige forventninger til brugerne om indholdets udviklingsstatus

#### Ændret
- **Bedste praksis for implementering**: Arbejdsgang med forhåndsvisning først anbefales nu
- **Dokumentationsforløb**: Validering af infrastruktur flyttet tidligere i læringsforløbet
- **Præsentation af workshoppen**: Professionel statuskommunikation med en tydelig udviklingstidslinje

#### Forbedret
- **Sikkerhed først**: Infrastrukturændringer kan nu valideres før implementering
- **Teamsamarbejde**: Resultater fra forhåndsvisningen kan deles til gennemgang og godkendelse
- **Omkostningsbevidsthed**: Bedre forståelse af ressourceomkostninger før klargøring
- **Risikobegrænsning**: Færre mislykkede implementeringer gennem forhåndsvalidering

#### Teknisk implementering
- **Integration på tværs af flere dokumenter**: Forhåndsvisningsfunktionen er dokumenteret i 4 vigtige filer
- **Kommandomønstre**: Ensartet syntaks og eksempler i hele dokumentationen
- **Integration af bedste praksis**: Forhåndsvisning inkluderet i valideringsarbejdsgange og scripts
- **Visuelle indikatorer**: Tydelige markeringer af NYE funktioner gør dem nemme at finde

#### Workshopinfrastruktur
- **Statuskommunikation**: Professionelt HTML-banner med farveovergangsstil
- **Brugeroplevelse**: Tydelig udviklingsstatus forebygger forvirring
- **Professionel præsentation**: Bevarer arkivets troværdighed og afstemmer samtidig forventningerne
- **Gennemsigtighed om tidslinjen**: Tidsstempel for seneste opdatering i oktober 2025 for ansvarlighed

### [v3.3.0] - 2025-09-24

#### Forbedrede workshopmaterialer og interaktiv læringsoplevelse
**Denne version introducerer omfattende workshopmaterialer med browserbaserede, interaktive vejledninger og strukturerede læringsforløb.**

#### Tilføjet
- **🎥 Interaktiv workshopvejledning**: Browserbaseret workshopoplevelse med mulighed for forhåndsvisning via MkDocs
- **📝 Strukturerede workshopinstruktioner**: Guidet læringssti i 7 trin fra udforskning til tilpasning
  - 0-Introduktion: Oversigt over workshoppen og opsætning
  - 1-Vælg-AI-skabelon: Udforskning og valg af skabelon
  - 2-Valider-AI-skabelon: Procedurer for implementering og validering
  - 3-Undersøg-AI-skabelon: Forståelse af skabelonens arkitektur
  - 4-Konfigurer-AI-skabelon: Konfiguration og tilpasning
  - 5-Tilpas-AI-skabelon: Avancerede ændringer og gentagelser
  - 6-Nedtag-infrastruktur: Oprydning og ressourcestyring
  - 7-Afslutning: Opsummering og næste trin
- **🛠️ Workshopværktøjer**: MkDocs-konfiguration med Material-tema for en forbedret læringsoplevelse
- **🎯 Praktisk læringssti**: Metode i 3 trin (Udforskning → Implementering → Tilpasning)
- **📱 Integration med GitHub Codespaces**: Problemfri opsætning af udviklingsmiljø

#### Forbedret
- **AI-workshoplaboratorium**: Udvidet med et omfattende, struktureret læringsforløb på 2-3 timer
- **Workshopdokumentation**: Professionel præsentation med navigation og visuelle hjælpemidler
- **Læringsforløb**: Tydelig trinvis vejledning fra valg af skabelon til implementering i produktion
- **Udvikleroplevelse**: Integrerede værktøjer til strømlinede udviklingsarbejdsgange

#### Forbedret
- **Tilgængelighed**: Browserbaseret grænseflade med søgning, kopifunktion og temaswitcher
- **Selvstyret læring**: Fleksibel workshopstruktur, der passer til forskellige læringstempoer
- **Praktisk anvendelse**: Scenarier fra virkeligheden for implementering af AI-skabeloner
- **Integration med fællesskabet**: Discord-integration til workshopstøtte og samarbejde

#### Workshopfunktioner
- **Indbygget søgning**: Hurtig søgning efter nøgleord og lektioner
- **Kopiér kodeblokke**: Funktion til kopiering ved pegebevægelser for alle kodeeksempler
- **Skift tema**: Mørk/understøttelse af lys tilstand til forskellige præferencer
- **Visuelle elementer**: Skærmbilleder og diagrammer, der gør det lettere at forstå
- **Hjælpeintegration**: Direkte adgang til Discord for fællesskabssupport

### [v3.2.0] - 2025-09-17

#### Større omlægning af navigationen og kapitelbaseret læringssystem
**Denne version introducerer en omfattende kapitelbaseret læringsstruktur med forbedret navigation i hele arkivet.**

#### Tilføjet
- **📚 Kapitelbaseret læringssystem**: Hele kurset er omstruktureret til 8 progressive læringskapitler
  - Kapitel 1: Grundlag og hurtig start (⭐ – 30-45 min.)
  - Kapitel 2: AI-først-udvikling (⭐⭐ – 1-2 timer)
  - Kapitel 3: Konfiguration og godkendelse (⭐⭐ – 45-60 min.)
  - Kapitel 4: Infrastruktur som kode og udrulning (⭐⭐⭐ – 1-1,5 timer)
  - Kapitel 5: AI-løsninger med flere agenter (⭐⭐⭐⭐ – 2-3 timer)
  - Kapitel 6: Validering og planlægning før udrulning (⭐⭐ – 1 time)
  - Kapitel 7: Fejlfinding og debugging (⭐⭐ – 1-1,5 timer)
  - Kapitel 8: Mønstre til produktion og virksomheder (⭐⭐⭐⭐ – 2-3 timer)
- **📚 Omfattende navigationssystem**: Ensartede navigationsoverskrifter og sidefødder i al dokumentation
- **🎯 Fremdriftssporing**: Tjekliste til kursusafslutning og system til kontrol af læring
- **🗺Vejledning til læringsforløb**: Tydelige indgange for forskellige erfaringsniveauer og mål
- **🔗 Navigation via krydshenvisninger**: Relaterede kapitler og forudsætninger er tydeligt sammenkædet

#### Forbedret
- **README-struktur**: Omdannet til en struktureret læringsplatform med kapitelbaseret organisering
- **Dokumentationsnavigation**: Hver side indeholder nu kapitelkontekst og vejledning til progression
- **Skabelonorganisering**: Eksempler og skabeloner knyttet til relevante læringskapitler
- **Ressourceintegration**: Huskeark, ofte stillede spørgsmål og studievejledninger knyttet til relevante kapitler
- **Workshopintegration**: Praktiske øvelser knyttet til læringsmål i flere kapitler

#### Ændret
- **Læringsprogression**: Gået fra lineær dokumentation til fleksibel, kapitelbaseret læring
- **Placering af konfiguration**: Konfigurationsvejledningen er flyttet til kapitel 3 for at give et bedre læringsforløb
- **Integration af AI-indhold**: Bedre integration af AI-specifikt indhold gennem hele læringsforløbet
- **Produktionsindhold**: Avancerede mønstre samlet i kapitel 8 for virksomhedselever

#### Forbedret
- **Brugeroplevelse**: Tydelige navigationsbrødkrummer og indikatorer for kapitelprogression
- **Tilgængelighed**: Ensartede navigationsmønstre gør det lettere at gennemgå kurset
- **Professionel præsentation**: Kursusstruktur i universitetsstil, velegnet til akademisk undervisning og virksomhedstræning
- **Læringseffektivitet**: Kortere tid til at finde relevant indhold takket være forbedret organisering

#### Teknisk implementering
- **Navigationsoverskrifter**: Standardiseret kapitelnavigation på tværs af mere end 40 dokumentationsfiler
- **Navigation i sidefoden**: Ensartet vejledning til progression og indikatorer for fuldførelse af kapitler
- **Krydshenvisninger**: Omfattende system af interne links, der forbinder relaterede begreber
- **Kapiteltilknytning**: Skabeloner og eksempler tydeligt knyttet til læringsmål

#### Forbedring af studievejledningen
- **📚 Omfattende læringsmål**: Studievejledningen er omstruktureret, så den passer til systemet med 8 kapitler
- **🎯 Kapitelbaseret evaluering**: Hvert kapitel indeholder specifikke læringsmål og praktiske øvelser
- **📋 Fremdriftssporing**: Ugentlig læringsplan med målbare resultater og tjeklister til gennemførelse
- **❓ Evalueringsspørgsmål**: Spørgsmål til validering af viden i hvert kapitel med professionelle resultater
- **🛠Praktiske øvelser**: Praktiske aktiviteter med virkelige udrulningsscenarier og fejlfinding
- **📊 Kompetenceudvikling**: Tydelig progression fra grundlæggende begreber til virksomhedsmønstre med fokus på karriereudvikling
- **🎓 Certificeringsramme**: Resultater for faglig udvikling og system til anerkendelse i fællesskabet
- **⏱Tidslinjestyring**: Struktureret læringsplan på 10 uger med milepælsvalidering

### [v3.1.0] - 2025-09-17

#### Forbedrede AI-løsninger med flere agenter
**Denne version forbedrer detailhandelsløsningen med flere agenter med bedre navngivning af agenter og forbedret dokumentation.**

#### Ændret
- **Terminologi for flere agenter**: "Cora agent" er erstattet med "Customer agent" i hele detailhandelsløsningen med flere agenter for at gøre den lettere at forstå
- **Agentarkitektur**: Al dokumentation, ARM-skabeloner og kodeeksempler er opdateret, så de bruger det ensartede navn "Customer agent"
- **Konfigurationseksempler**: Agentkonfigurationsmønstre moderniseret med opdaterede navngivningskonventioner
- **Dokumentationskonsistens**: Sikret, at alle referencer bruger professionelle, beskrivende agentnavne

#### Forbedret
- **ARM-skabelonpakke**: retail-multiagent-arm-template opdateret med referencer til Customer agent
- **Arkitekturdiagrammer**: Mermaid-diagrammer opdateret med de nye agentnavne
- **Kodeeksempler**: Python-klasser og implementeringseksempler bruger nu navnet CustomerAgent
- **Miljøvariabler**: Alle udrulningsscripts er opdateret til at bruge CUSTOMER_AGENT_NAME konventioner

#### Forbedret
- **Udvikleroplevelse**: Tydeligere agentroller og -ansvar i dokumentationen
- **Produktionsklarhed**: Bedre overensstemmelse med virksomheders navngivningskonventioner
- **Læringsmaterialer**: Mere intuitive agentnavne til undervisningsbrug
- **Skabelonens anvendelighed**: Forenklet forståelse af agentfunktioner og udrulningsmønstre

#### Tekniske detaljer
- Mermaid-arkitekturdiagrammer opdateret med CustomerAgent-referencer
- CoraAgent-klassenavne erstattet med CustomerAgent i Python-eksempler
- ARM-skabelonens JSON-konfigurationer ændret til at bruge agenttypen "customer"
- Miljøvariabler opdateret fra CORA_AGENT_* til CUSTOMER_AGENT_* mønstre
- Alle udrulningskommandoer og containerkonfigurationer er opdateret

### [v3.0.0] - 2025-09-12

#### Større ændringer – fokus på AI-udviklere og integration af Microsoft Foundry
**Denne version omdanner arkivet til en omfattende læringsressource med fokus på AI og integration af Microsoft Foundry.**

#### Tilføjet
- **🤖 AI-først-læringsforløb**: Komplet omstrukturering med prioritet på AI-udviklere og ingeniører
- **Integrationsvejledning til Microsoft Foundry**: Omfattende dokumentation til tilslutning af AZD til Microsoft Foundry-tjenester
- **Mønstre for udrulning af AI-modeller**: Detaljeret vejledning i valg af model, konfiguration og strategier for produktionsudrulning
- **AI-workshopøvelse**: Praktisk workshop på 2-3 timer om konvertering af AI-applikationer til løsninger, der kan udrulles med AZD
- **Bedste praksis for AI i produktion**: Virksomhedsklare mønstre til skalering, overvågning og sikring af AI-arbejdsbelastninger
- **AI-specifik fejlfindingsvejledning**: Omfattende fejlfinding for Microsoft Foundry Models, Cognitive Services og problemer med AI-udrulning
- **AI-skabelongalleri**: Udvalgt samling af Microsoft Foundry-skabeloner med kompleksitetsvurderinger
- **Workshopmaterialer**: Komplet workshopstruktur med praktiske øvelser og referencematerialer

#### Forbedret
- **README-struktur**: Fokus på AI-udviklere med data om 45 % interesse fra fællesskabet på Microsoft Foundry Discord
- **Læringsforløb**: Dedikeret forløb for AI-udviklere ved siden af de traditionelle forløb for studerende og DevOps-ingeniører
- **Skabelonanbefalinger**: Udvalgte AI-skabeloner, herunder azure-search-openai-demo, contoso-chat og openai-chat-app-quickstart
- **Integration med fællesskabet**: Forbedret Discord-fællesskabssupport med AI-specifikke kanaler og diskussioner

#### Fokus på sikkerhed og produktion
- **Mønstre for administreret identitet**: AI-specifikke konfigurationer for godkendelse og sikkerhed
- **Omkostningsoptimering**: Sporing af tokenforbrug og budgetkontrol for AI-arbejdsbelastninger
- **Udrulning i flere regioner**: Strategier for global udrulning af AI-applikationer
- **Ydeevneovervågning**: AI-specifikke målepunkter og integration af Application Insights

#### Dokumentationskvalitet
- **Lineær kursusstruktur**: Logisk progression fra begynder- til avancerede mønstre for AI-udrulning
- **Validerede URL'er**: Alle eksterne links til arkiver er verificeret og tilgængelige
- **Komplette referencer**: Alle interne dokumentationslinks er valideret og fungerer
- **Produktionsklar**: Mønstre for virksomhedsudrulning med eksempler fra den virkelige verden

### [v2.0.0] - 2025-09-09

#### Større ændringer – omstrukturering af arkivet og professionel forbedring
**Denne version er en omfattende revision af arkivets struktur og præsentationen af indholdet.**

#### Tilføjet
- **Struktureret læringsramme**: Alle dokumentationssider indeholder nu afsnit om introduktion, læringsmål og læringsresultater
- **Navigationssystem**: Tilføjet links til forrige/og næste lektion i al dokumentation for at give en guidet læringsprogression
- **Studievejledning**: Omfattende study-guide.md med læringsmål, øvelser og evalueringsmateriale
- **Professionel præsentation**: Alle emojiikoner fjernet for at forbedre tilgængeligheden og give et mere professionelt udseende
- **Forbedret indholdsstruktur**: Forbedret organisering og sammenhæng i læringsmaterialerne

#### Ændret
- **Dokumentationsformat**: Al dokumentation standardiseret med en ensartet, læringsorienteret struktur
- **Navigationsforløb**: Logisk progression gennem alle læringsmaterialer implementeret
- **Præsentation af indhold**: Dekorative elementer fjernet til fordel for tydelig, professionel formatering
- **Linkstruktur**: Alle interne links opdateret, så de understøtter det nye navigationssystem

#### Forbedret
- **Tilgængelighed**: Afhængigheder af emoji fjernet for bedre kompatibilitet med skærmlæsere
- **Professionelt udseende**: Ren præsentation i akademisk stil, velegnet til læring i virksomheder
- **Læringsoplevelse**: Struktureret tilgang med tydelige mål og resultater for hver lektion
- **Indholdsorganisering**: Bedre logisk sammenhæng og forbindelser mellem relaterede emner

### [v1.0.0] - 2025-09-09

#### Første udgivelse – omfattende AZD-læringsarkiv

#### Tilføjet
- **Grundlæggende dokumentationsstruktur**
  - Komplet serie af vejledninger til at komme i gang
  - Omfattende dokumentation af udrulning og klargøring
  - Detaljerede fejlfindingsressourcer og vejledninger til debugging
  - Værktøjer og procedurer til validering før udrulning

- **Kom godt i gang-modul**
  - Grundlæggende AZD: Centrale begreber og terminologi
  - Installationsvejledning: Platformsspecifikke installationsanvisninger
  - Konfigurationsvejledning: Miljøopsætning og godkendelse
  - Første projekt – vejledning: Praktisk trinvis læring

- **Modul om udrulning og klargøring**
  - Udrulningsvejledning: Komplet dokumentation af arbejdsgangen
  - Klargøringsvejledning: Infrastruktur som kode med Bicep
  - Bedste praksis for udrulning til produktion
  - Mønstre for arkitekturer med flere tjenester

- **Modul om validering før udrulning**
  - Kapacitetsplanlægning: Validering af tilgængelighed for Azure-ressourcer
  - Valg af SKU: Omfattende vejledning i tjenesteniveauer
  - Kontroller før udrulning: Automatiserede valideringsscripts (PowerShell og Bash)
  - Værktøjer til omkostningsestimering og budgetplanlægning

- **Fejlfindingsmodul**
  - Almindelige problemer: Ofte forekommende problemer og løsninger
  - Fejlfindingsvejledning: Systematiske metoder til fejlfinding
  - Avancerede diagnostikteknikker og -værktøjer
  - Ydeevneovervågning og -optimering

- **Ressourcer og referencer**
  - Kommandohuskeark: Hurtig reference til vigtige kommandoer
  - Ordliste: Omfattende definitioner af terminologi og akronymer
  - Ofte stillede spørgsmål: Detaljerede svar på almindelige spørgsmål
  - Links til eksterne ressourcer og forbindelser til fællesskabet

- **Eksempler og skabeloner**
  - Eksempel på en simpel webapplikation
  - Skabelon til udrulning af et statisk websted
  - Konfiguration af containerapplikation
  - Mønstre for databaseintegration
  - Eksempler på mikrotjenestearkitektur
  - Implementeringer af serverløse funktioner

#### Funktioner
- **Understøttelse af flere platforme**: Installations- og konfigurationsvejledninger til Windows, macOS og Linux
- **Flere kompetenceniveauer**: Indhold tilpasset alle fra studerende til professionelle udviklere
- **Praktisk fokus**: Praktiske eksempler og scenarier fra den virkelige verden
- **Omfattende dækning**: Fra grundlæggende begreber til avancerede virksomhedsmønstre
- **Sikkerhed først**: Bedste praksis for sikkerhed integreret overalt
- **Omkostningsoptimering**: Vejledning i omkostningseffektive udrulninger og ressourcestyring

#### Dokumentationskvalitet
- **Detaljerede kodeeksempler**: Praktiske, testede kodeeksempler
- **Trinvis vejledning**: Tydelig, handlingsorienteret vejledning
- **Omfattende fejlhåndtering**: Fejlfinding af almindelige problemer
- **Integration af bedste praksis**: Branchestandarder og anbefalinger
- **Versionskompatibilitet**: Opdateret med de nyeste Azure-tjenester og azd-funktioner

## Planlagte fremtidige forbedringer

### Version 3.1.0 (Planlagt)
#### Udvidelse af AI-platformen
- **Understøttelse af flere modeller**: Integrationsmønstre for Hugging Face, Azure Machine Learning og brugerdefinerede modeller
- **AI-agentframeworks**: Skabeloner til udrulning med LangChain, Semantic Kernel og AutoGen
- **Avancerede RAG-mønstre**: Vektordatabasemuligheder ud over Azure AI Search (Pinecone, Weaviate osv.)
- **Observerbarhed for AI**: Forbedret overvågning af modelydeevne, tokenforbrug og svarkvalitet

#### Udvikleroplevelse
- **VS Code-udvidelse**: Integreret udviklingsoplevelse med AZD og Microsoft Foundry
- **GitHub Copilot-integration**: AI-assisteret generering af AZD-skabeloner
- **Interaktive vejledninger**: Praktiske kodningsøvelser med automatisk validering af AI-scenarier
- **Videoindhold**: Supplerende videovejledninger for visuelle elever med fokus på AI-udrulninger

### Version 4.0.0 (Planlagt)
#### AI-mønstre til virksomheder
- **Governance-ramme**: Governance, overholdelse af regler og revisionsspor for AI-modeller
- **AI til flere lejere**: Mønstre til at betjene flere kunder med isolerede AI-tjenester
- **Udrulning af Edge AI**: Integration med Azure IoT Edge og containerinstanser
- **AI i hybrid cloud**: Mønstre for multi-cloud- og hybridudrulning af AI-arbejdsbelastninger

#### Avancerede funktioner
- **Automatisering af AI-pipelines**: MLOps-integration med Azure Machine Learning-pipelines
- **Avanceret sikkerhed**: Zero trust-mønstre, private slutpunkter og avanceret trusselsbeskyttelse
- **Ydeevneoptimering**: Avancerede strategier for justering og skalering af AI-applikationer med høj gennemstrømning
- **Global distribution**: Mønstre for indholdslevering og edge-caching til AI-applikationer

### Version 3.0.0 (Planlagt) – Overgået af den aktuelle udgivelse
#### Foreslåede tilføjelser – nu implementeret i v3.0.0
- ✅ **AI-fokuseret indhold**: Omfattende integration af Microsoft Foundry (Fuldført)
- ✅ **Interaktive vejledninger**: Praktisk AI-workshopøvelse (Fuldført)
- ✅ **Avanceret sikkerhedsmodul**: AI-specifikke sikkerhedsmønstre (Fuldført)
- ✅ **Ydeevneoptimering**: Strategier til optimering af AI-arbejdsbelastninger (Fuldført)

### Version 2.1.0 (Planlagt) - Delvist implementeret i v3.0.0
#### Mindre forbedringer – nogle fuldført i den aktuelle udgivelse
- ✅ **Flere eksempler**: AI-fokuserede implementeringsscenarier (Fuldført)
- ✅ **Udvidet FAQ**: AI-specifikke spørgsmål og fejlfinding (Fuldført)
- **Værktøjsintegration**: Forbedrede vejledninger til integration med IDE'er og editorer
- ✅ **Udvidet overvågning**: AI-specifikke mønstre for overvågning og alarmering (Fuldført)

#### Stadig planlagt til en fremtidig udgivelse
- **Mobilvenlig dokumentation**: Responsivt design til læring på mobilen
- **Offlineadgang**: Dokumentationspakker, der kan downloades
- **Forbedret IDE-integration**: VS Code-udvidelse til AZD + AI-arbejdsgange
- **Community-dashboard**: Community-målinger i realtid og sporing af bidrag

## Bidrag til ændringsloggen

### Indrapportering af ændringer
Når du bidrager til dette repository, skal du sørge for, at posterne i ændringsloggen indeholder:

1. **Versionsnummer**: I overensstemmelse med semantisk versionering (major.minor.patch)
2. **Dato**: Udgivelses- eller opdateringsdato i formatet YYYY-MM-DD
3. **Kategori**: Tilføjet, Ændret, Udfaset, Fjernet, Rettet, Sikkerhed
4. **Klar beskrivelse**: Kort beskrivelse af, hvad der er ændret
5. **Konsekvensvurdering**: Hvordan ændringerne påvirker eksisterende brugere

### Ændringskategorier

#### Tilføjet
- Nye funktioner, dokumentationsafsnit eller muligheder
- Nye eksempler, skabeloner eller læringsressourcer
- Yderligere værktøjer, scripts eller hjælpeprogrammer

#### Ændret
- Ændringer af eksisterende funktionalitet eller dokumentation
- Opdateringer, der forbedrer tydelighed eller nøjagtighed
- Omstrukturering af indhold eller organisering

#### Udfaset
- Funktioner eller fremgangsmåder, der er ved at blive udfaset
- Dokumentationsafsnit, der er planlagt til fjernelse
- Metoder, der har bedre alternativer

#### Fjernet
- Funktioner, dokumentation eller eksempler, der ikke længere er relevante
- Forældede oplysninger eller udfasede fremgangsmåder
- Overflødigt eller sammenlagt indhold

#### Rettet
- Rettelser af fejl i dokumentation eller kode
- Løsning af indrapporterede problemer eller fejl
- Forbedringer af nøjagtighed eller funktionalitet

#### Sikkerhed
- Sikkerhedsrelaterede forbedringer eller rettelser
- Opdateringer af bedste praksis for sikkerhed
- Løsning af sikkerhedssårbarheder

### Retningslinjer for semantisk versionering

#### Hovedversion (X.0.0)
- Ændringer, der ikke er bagudkompatible, og som kræver handling fra brugeren
- Omfattende omstrukturering af indhold eller organisering
- Ændringer, der ændrer den grundlæggende tilgang eller metode

#### Mindre version (X.Y.0)
- Nye funktioner eller tilføjelser af indhold
- Forbedringer, der bevarer bagudkompatibiliteten
- Flere eksempler, værktøjer eller ressourcer

#### Rettelsesversion (X.Y.Z)
- Fejlrettelser og korrektioner
- Mindre forbedringer af eksisterende indhold
- Præciseringer og små forbedringer

## Feedback og forslag fra fællesskabet

Vi opfordrer aktivt til feedback fra fællesskabet for at forbedre denne læringsressource:

### Sådan giver du feedback
- **GitHub Issues**: Indrapportér problemer eller foreslå forbedringer (AI-specifikke problemer er velkomne)
- **Discord-diskussioner**: Del idéer, og deltag i samtaler med Microsoft Foundry-fællesskabet
- **Pull requests**: Bidrag med direkte forbedringer af indholdet, især AI-skabeloner og vejledninger
- **Microsoft Foundry Discord**: Deltag i #Azure-kanalen for diskussioner om AZD + AI
- **Community-fora**: Deltag i bredere diskussioner for Azure-udviklere

### Feedbackkategorier
- **Nøjagtighed af AI-indhold**: Rettelser af oplysninger om integration og implementering af AI-tjenester
- **Læringsoplevelse**: Forslag til et forbedret læringsforløb for AI-udviklere
- **Manglende AI-indhold**: Anmodninger om flere AI-skabeloner, mønstre eller eksempler
- **Tilgængelighed**: Forbedringer, der imødekommer forskellige læringsbehov
- **Integration af AI-værktøjer**: Forslag til bedre integration med arbejdsgange for AI-udvikling
- **AI-mønstre til produktion**: Anmodninger om mønstre til implementering af AI i virksomheder

### Forpligtelse til at svare
- **Svar på problemer**: Inden for 48 timer for indrapporterede problemer
- **Funktionsønsker**: Vurdering inden for en uge
- **Bidrag fra fællesskabet**: Gennemgang inden for en uge
- **Sikkerhedsproblemer**: Højeste prioritet med hurtig ekspedition

## Vedligeholdelsesplan

### Regelmæssige opdateringer
- **Månedlige gennemgange**: Kontrol af indholdets nøjagtighed og links
- **Kvartalsvise opdateringer**: Større tilføjelser og forbedringer af indholdet
- **Halvårlige gennemgange**: Omfattende omstrukturering og forbedring
- **Årlige udgivelser**: Større versionsopdateringer med betydelige forbedringer

### Overvågning og kvalitetssikring
- **Automatiseret test**: Regelmæssig validering af kodeeksempler og links
- **Integration af feedback fra fællesskabet**: Regelmæssig indarbejdelse af brugerforslag
- **Teknologiopdateringer**: Tilpasning til de nyeste Azure-tjenester og azd-udgivelser
- **Tilgængelighedsrevisioner**: Regelmæssig gennemgang af principper for inkluderende design

## Politik for versionssupport

### Support af den aktuelle version
- **Seneste hovedversion**: Fuld support med regelmæssige opdateringer
- **Forrige hovedversion**: Sikkerhedsopdateringer og kritiske rettelser i 12 måneder
- **Ældre versioner**: Kun support fra fællesskabet, ingen officielle opdateringer

### Vejledning til migrering
Når der udgives større versioner, stiller vi følgende til rådighed:
- **Migreringsvejledninger**: Trinvise instruktioner til overgang
- **Kompatibilitetsnoter**: Oplysninger om ændringer, der ikke er bagudkompatible
- **Værktøjssupport**: Scripts eller hjælpeprogrammer, der kan hjælpe med migreringen
- **Support fra fællesskabet**: Dedikerede fora til spørgsmål om migrering

---

**Navigation**
- **Forrige lektion**: [Studievejledning](resources/study-guide.md)
- **Næste lektion**: Gå tilbage til [Hoved-README](README.md)

**Hold dig opdateret**: Følg dette repository for at få besked om nye udgivelser og vigtige opdateringer af læringsmaterialet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->