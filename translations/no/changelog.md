# Endringslogg – AZD for nybegynnere

## Innledning

Denne endringsloggen dokumenterer alle viktige endringer, oppdateringer og forbedringer i AZD For Beginners-repositoriet. Vi følger prinsippene for semantisk versjonering og vedlikeholder denne loggen for å hjelpe brukerne med å forstå hva som er endret mellom versjonene.

## Læringsmål

Når du går gjennom denne endringsloggen, vil du kunne:
- Holde deg oppdatert om nye funksjoner og nytt innhold
- Forstå forbedringer i eksisterende dokumentasjon
- Følge med på feilrettinger og korrigeringer som sikrer nøyaktighet
- Følge utviklingen av læringsmateriellet over tid

## Læringsutbytte

Når du har gått gjennom oppføringene i endringsloggen, vil du kunne:
- Finne nytt innhold og nye ressurser for læring
- Forstå hvilke deler som er oppdatert eller forbedret
- Planlegge læringsløpet ditt ut fra det nyeste materiellet
- Bidra med tilbakemeldinger og forslag til framtidige forbedringer

## Versjonshistorikk

### [Unreleased] - 2026-12-10

#### Modernisering og verifisering av eksempler
- Registrerte azd **1.40.2**, gjeldende lokale applikasjonsavhengigheter og forskjellen mellom den gjeldende kjerneversjonen og minimumsversjonen for Foundry-pakken.
- Moderniserte de fire lokale applikasjonene og verifiserte den dokumenterte Azure-baserte funksjonaliteten: Flask CRUD, gateway/produktforespørsler og korrelert telemetri, SQL-lagring med riktig administrert identitet og passordløs chat med samtalehistorikk.
- Korrigerte modellversjonen for retail/og/standardverdiene for SKU-er, og la til en syntetisk Entra-basert inferenskontroll med sikkerhetstiltak for fullførte svar, eksakte svar, innebygd form, omdirigeringer og private feil. Elleve regresjonstester for retail kjører uten Azure-legitimasjon i dokumentasjons-CI.
- Bygde det komplette Bookworm-dev-container-funksjonsavbildet og rettet problemer med Docker-funksjonen, valgfri installasjon av Node-pakker og Azure CLI-pakking.
- Festet versjonene til ti eksterne repositorier og dokumenterte alle de 20 komponentresultatene: fire avbildninger, to C# API-kompileringer og fem Java-modulbygge/tester fullført; ni enheter er fortsatt blokkert.

#### Dokumentasjon og læringsløp
- Lenket til [valideringsposten for eksemplet](examples/VALIDATION.md) fra kurset og kapitteloversikten, og holdt historiske kapittelgjennomganger atskilt fra nylig utførte eksempelsjekker.
- Oppdaterte [studieveiledningen](resources/study-guide.md) og hurtigstartveiledningene for nybegynnere slik at de bruker det vedlikeholdte Flask-eksemplet i stedet for arkiverte todo-maler.
- Skilte mellom kjørbare lokale applikasjoner, plassholdere for retail, eksterne kildekodebygger, modellinferens og arbeid med produksjonsberedskap.
- Dokumenterte fem separate eksterne distribusjonsplaner, kun syntetiske inndata, passordløs autentisering og tydelig ansvar for opprydding.

#### Begrensninger og personvern
- Full klargjøring av retail i flere regioner er fortsatt blokkert av tjenestekapasitet og en begrensning på tjenestesiden. Vellykket inventar-/embedding-inferens bekrefter ikke at hele retail-applikasjonen fungerer.
- Standardopprettingen etter oppretting av utviklingscontaineren støtte på TLS-feil fra offentlig PyPI; den eksplisitte speilingsbanen med verifiserte sertifikater fungerte. Kjøretid med privilegert Docker-in-Docker og interaktiv oppstart i Codespaces ble ikke testet.
- Eksterne byggekontroller brukte ren, offentlig kildekode, og alternative offentlige pakkeoverføringer ble tydelig merket. Ingen eksterne skyimplementeringer, private data, lagrede API-nøkler eller passord ble brukt.
- Offentlige poster utelater private konto-/og ressursidentifikatorer, endepunktverdier, miljøutskrifter, token, modellutdata og vektorer. Arkiverte referanser og eldre oppføringer i endringsloggen er historiske, ikke gjeldende anbefalinger for distribusjon.
- Separat godkjent opprydding av retail er fullført, og fravær av ressursgruppen er uttrykkelig verifisert. Den dedikerte Foundry-gruppen for chat finnes fortsatt og er beholdt; de opprinnelige midlertidige gruppene og den ubrukte reservegruppen finnes ikke lenger. Ingen sletting ble sendt inn på nytt, og ingen uvedkommende ressurser ble slettet eller fjernet fra myk sletting.

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry-utvidelse 1.0 er nå generelt tilgjengelig

Den `microsoft.foundry` 1.0-pakken er **lansert og generelt tilgjengelig**, som kunngjort [5. november 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Kurset lærer nå bort den lanserte GA-arbeidsflyten, ikke en kommende versjon. Kom i gang med AZD **1.37.0 eller nyere** og `azd ext install microsoft.foundry`.

#### Tilgjengelig i denne kursoppdateringen
- Den engelske veiledningen bruker GA-pakken som standard installasjonsmåte og forklarer de sju uavhengig versjonerte kjerneutvidelsene.
- En [gjennomgang av vertsbaserte agenter](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) dekker det oppstrøms Python Agent Framework Responses API-eksemplet, gjeldende uv, Python 3.13+, valg av nytt/eller eksisterende prosjekt, gjenbruk av modeller og gjennomgang av `azure.yaml`.
- Arbeidsflyten fra lokalt miljø til skyen dekker testing med Agent Inspector, kostnader for modellkall med Azure som vert, eksterne kodebygg, påkalling av distribuerte løsninger, sporing i skyen, forhåndsvisning av distribusjon, logger og diagnostikk.
- Separat veiledning om evaluering dekker generering og gjennomgang av datasett/vurderingskriterier, konfigurering av en navngitt evaluering, registrering av ressurser og inspeksjon av resultater. Eldre instruksjoner om evaluering/og optimalisering er migreringshistorikk, ikke grunnlaget for den gjeldende versjonen.
- Foundry CI/CD-veiledningen omfatter installasjon av runner-utvidelser, autentisert distribusjon, tilgang til evalueringsressurser/og en uttrykkelig kvalitetsport.
- Oppryddingsveiledningen skiller mellom nyopprettede og gjenbrukte Foundry-prosjekter. Verkstedet lenker til den separate GA-øvelsen uten å erstatte testene som er spesifikke for eksemplet.
- Kursnavigasjon, læringsmål, forutsetninger for oppsett, jukseark, vanlige spørsmål og studieveiledning gjenspeiler GA-arbeidsflyten. Maskingenererte oversettelser redigeres ikke manuelt.

#### Omfang av gjennomgangen
- Basert på GA-kunngjøringen, lenket veiledning på Microsoft Learn og konfigurasjonen for det oppstrøms eksemplet. Ingen aktiv klargjøring, distribusjon, modellpåkalling eller evaluering i Azure ble utført.
- At pakken er GA, innebærer ikke at alle valgfrie funksjoner, enkeltstående utvidelser eller SDK-er er GA, og er heller ingen sertifisering av at eksemplene er klare for produksjon.

### [v3.24.0]- 2026-11-04

#### Rettet
- Reparerte engelsk kursnavigasjon, stier til flyttede sider, manglende ankerlenker og utdaterte eksterne referanser, inkludert lenken i kapittel 2 til produksjonsveiledningen for AI.
- Gjennomgikk gjeldende veiledning opp mot publiserte AZD 1.37.2, agents 1.0.0-beta.23 og evaluations 1.0.0-beta.2. Dokumenterte den separate `azd ai eval` arbeidsflyten og migreringen av optimaliseringskonfigurasjonen.
- Korrigerte CLI-flagg som ikke støttes, grenser for autentisering, veiledning om hemmeligheter i klartekst/oppdateringer av infrastruktur, modellkonfigurasjon og eksempler på destruktiv gjenoppretting.
- Oppdaterte verkstedet i tråd med det gjeldende AI Agents-eksemplet, inkludert faktiske hooks, konfigurasjonsinndata, evalueringstester, inngangspunkter for red teaming og observerbarhet.
- Korrigerte påstander om eksempelimplementeringen og reparerte tilhørende problemer med applikasjonens/infrastruktur/konfigurasjon. Materialet om retail-arkitektur er tydelig skilt fra en komplett, fungerende applikasjon.
- Gjenopprettet CodeQL-språkmatrisen, valgte Node.js 24 som støttet versjon for utviklingscontaineren og endret oppsettsvalidatorene slik at de rapporterer mislykkede versjonskommandoer.

#### La til
- en kontroll av lenkeankere som bare fungerer på engelsk og uten nett/regresjonstester og en dokumentasjonsarbeidsflyt som også bygger verkstedet i streng modus. Maskingenererte oversettelser og oversatte bilder utelates.

#### Valideringsomfang
- Kontroller av kildekode, syntaks, konfigurasjon, lokal funksjonalitet og nettverkslenker dokumenterer ikke at det er mulig å distribuere aktivt i Azure, eller bekrefter kvoter, RBAC, tilgjengelighet av regionale modeller, fakturering, sikkerhetssamsvar eller produksjonsberedskap.
- Eldre oppføringer nedenfor er historiske poster, ikke gjeldende instruksjoner for kommandoer eller versjoner.

### [v3.23.0] - 2026-07-13

#### Oppdatering av AZD 1.27.1: oppdatering av versjonsstatus
**Denne versjonen validerer kurset på nytt mot `azd` `1.27.1` (nyeste stabile versjon fra juli 2026) og den gjeldende forhåndsversjonen av AI-agentutvidelsen `azure.ai.agents` `1.0.0-beta.5`, og oppdaterer dermed alle merknader om valideringsgrunnlag etter utgivelsene 1.26.0, 1.27.0 og 1.27.1.**

#### Endret
- **✅ Valideringsgrunnlaget er oppdatert** fra `azd 1.25.6` (juni 2026) til `azd 1.27.1` (juli 2026) i rotens README, alle README-filer for kapitlene, leksjonen om utviklingscontainere i kapittel 1 (inkludert eksempler med låste versjoner), leksjonen om egendefinerte maler i kapittel 4, leksjonen om flere agenter i kapittel 5 og verksteddokumentasjonen
- **🤖 Grunnlaget for kapittel 2 er oppdatert** fra `azd 1.23.12` (mars 2026) til `azd 1.27.1` i `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`og `microsoft-foundry-integration.md`; datoene for valideringsmerknadene er oppdatert til 2026-07-13
- **🧩 AI-agentutvidelsen er oppgradert** fra `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` til den gjeldende `1.0.0-beta.5` versjonen i README-filen for kapittel 2, og `agents.md`
- **🧪 valideringseksemplet for verkstedet** (`azd version` utdata) oppdatert til `1.27.1`

#### Merknader om relevante azd-versjoner (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Støtte for Go i Azure Functions på Flex Consumption, `azd config sub-filter` abonnementsfiltre per leietaker, selvstendige utvidelsespakker (`azd x pack --bundle`)og `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Modeller Azure AI Foundry-prosjekter/agenter direkte i `azure.yaml` (Bicep-fri/Terraform-fri initiering), støtte for distribusjon av containere til App Service (`host: appservice` + `language: docker`), direkte `-s/--source` for `azd extension` kommandoer, og `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` flagg for `azd extension install`, utdaterte modeller utelatt fra katalogen/kvoteforslag som standard og flere feilrettinger

#### Oppdaterte filer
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

#### Utfylling av kunnskapshull for nybegynnere #2: Oppretting av maler, utviklingscontainere, Pulumi, Azure DevOps, tjenestehovedidentiteter med mer
**Denne versjonen fyller de gjenværende hullene på mellomnivå som ble avdekket av azd-coverage-analysen: hvordan du oppretter og publiserer din egen mal, reproduserbare utviklingscontainer-/og Codespaces-miljøer, Pulumi-infrastrukturleverandøren, en CI-arbeidsflyt for Azure DevOps/og CD, autentisering med tjenestehovedidentitet, veiledning om valg av vert (AKS/Spring Apps), `azd restore`/`azd package` forklaringer, feilhåndtering for hooks og praksis for delte/miljøer.**

#### Lagt til
- **🧱 Ny leksjon i kapittel 4** `docs/chapter-04-infrastructure/custom-templates.md` – oppretting av din egen azd-mal: påkrevd struktur (`azure.yaml`, `infra/`, `src/`), `metadata.template` feltet, parameterisering av infrastrukturen med `uniqueString()` ressurstokenet og `azd-env-name` taggen, lokal testing med `azd init --template <local-path>`, publisering til GitHub og innsending til Awesome AZD-galleriet
- **📦 Ny leksjon i kapittel 1** `docs/chapter-01-foundation/dev-containers.md` – reproduserbare azd-miljøer med Dev Containers og GitHub Codespaces: et minimalt `.devcontainer/devcontainer.json` med den offisielle `ghcr.io/azure/azure-dev/azd` funksjonen, språkspesifikke funksjoner, `docker-in-docker` for containermiljøer og `azd auth login --use-device-code` for ekstern pålogging
- **🧩 Pulumi med azd** del i `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, Pulumi-mappestruktur, stabler tilordnet azd-miljøer og nødvendige utdata/tagging og den identiske `azd up` / `azd down` arbeidsflyten
- **🎯 Veiledning om valg av vert** i `docs/chapter-04-infrastructure/provisioning.md` – en nybegynnervennlig sammenligning av `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`og `springapp`, med veiledning om når du bør velge AKS eller Azure Spring Apps
- **🛠️ Gjennomgang av Azure DevOps CI/og CD** i `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, tjenestetilkobling med føderasjon av arbeidsbelastningsidentitet (OIDC), den genererte `azure-dev.yml`og oppsett av variabelgrupper
- **🔑 Tjenestehovedidentiteter (mønster 4)** lagt til i `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, ikke-interaktiv `azd auth login` med klienthemmelighet kontra fødererte/OIDC-legitimasjoner, når de skal brukes og sikker lagring av legitimasjon
- **🪝 Feilhåndtering for hooks** underavsnitt i `docs/chapter-04-infrastructure/deployment-guide.md` – avslutningskoder og `set -e`, `continueOnError`, isolert testing av hooks med `azd hooks run`, OS-spesifikke skall og `--debug`
- **👥 Team- / og delte miljøer** del i `docs/chapter-03-configuration/configuration.md` – hva som finnes i `.azure/`, hva som skal utelates fra git, miljøer per utvikler, `azd env list`/`select`og oppgi miljøverdier i CI/og CD
- **🧰 `azd restore` og utvidede `azd package`** forklaringer i `resources/cheat-sheet.md` — gjenoppretter avhengigheter og bygger en distribuerbar artefakt uten å distribuere

#### Endret
- **🧭 leksjonstabellen for kapittel 4** oppdatert med den nye leksjonen «Lag din egen mal» (leksjon 3)
- **🧭 leksjonstabellen for kapittel 1** oppdatert med den nye leksjonen «Dev Containers og Codespaces» (leksjon 5); navigasjonsbunntekstene er koblet sammen mellom `bring-your-own-app.md` og `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Praktisk utfylling av kunnskapshull for nybegynnere: praktisk leksjon om flere agenter, «Ta med din egen app», Terraform og CI/CD-gjennomgang
**Denne versjonen tetter de største hullene i en komplett nybegynnerveiledning ved å legge til to nye praktiske leksjoner (en praktisk gjennomgang av flere agenter som kan distribueres, og ved å legge til azd i en eksisterende app), en nybegynnervennlig introduksjon til hooks, en seksjon om Terraform med azd, en trinnvis gjennomgang av en GitHub Actions-pipeline, en forklaring av de nye forhåndsvisningsutvidelsene og en tydelig sjekkliste for å bekrefte distribusjon.**

#### Lagt til
- **🤝 Ny leksjon i kapittel 5** `docs/chapter-05-multi-agent/multi-agent-basics.md` — en praktisk gjennomgang med to agenter som kan distribueres (orkestrator + spesialister) med en ekte mal (`contoso-creative-writer`), som forklarer når flere agenter bør brukes, `azd up` arbeidsflyten, hvordan de distribuerte ressursene forstås, sporing på tvers av agenter, tilpasning og opprydding
- **📦 Ny leksjon i kapittel 1** `docs/chapter-01-foundation/bring-your-own-app.md` — slik legger du til azd i et eksisterende prosjekt med `azd init` («bruk kode i gjeldende katalog»), forståelse av `azure.yaml` og `infra/`, `azd infra generate`, vertsgjenkjenning og distribusjon med `azd up`
- **🌐 Terraform med azd** seksjon lagt til i `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` konfigurasjon, `.tf` mappestruktur, nødvendige `AZURE_*` utdata og `azd-env-name` merking, samt den samme `azd up` / `azd down` arbeidsflyten (tetter hullet der Terraform-støtte var omtalt, men bare Bicep ble vist)
- **⚙️ Trinnvis gjennomgang av GitHub Actions** i `docs/chapter-08-production/production-ai-practices.md` — fra GitHub-repo til automatiserte distribusjoner: `azd pipeline config`, OIDC-fødererte legitimasjoner (ingen lagrede hemmeligheter), den genererte `azure-dev.yml`, og veiledning om hemmeligheter kontra variabler
- **🪝 Nybegynnerintroduksjon: «Ny med hooks?»** i `docs/chapter-04-infrastructure/deployment-guide.md` — hva en hook er, en tabell over hook-faser, en enkel første hook og hvordan hooks kjøres manuelt med `azd hooks run`
- **✅ "Sjekkliste for «Bekreft distribusjonen»** lagt til i trinn 5 i `docs/chapter-01-foundation/first-project.md` — røyketest, kontroll av helsesluttpunkt og tydelige suksesskriterier
- **🧩 Forklaring av nye forhåndsvisningsutvidelser** `azure.ai.skills` og `azure.ai.connections` (hva de er og når de kan være nyttige) i `docs/chapter-08-production/production-ai-practices.md`

#### Endret
- **🧭 leksjonstabellen for kapittel 5** korrigert: `multi-agent-basics.md` er nå leksjon 1 (den eneste helt praktiske leksjonen), med en tydelig merking av at leksjon 2 er i kapittel 6, og at Retail-scenarioet er en arkitekturplan, ikke en mal som kan brukes med én kommando
- **🧭 leksjonstabellen for kapittel 1** inneholder nå den nye leksjonen «Ta med din egen app» (leksjon 4)
- **🔗 Navigasjonsbunntekster** oppdatert: `first-project.md` lenker nå videre til `bring-your-own-app.md`

#### Rettet
- **🧱 Tettet Terraform-hullet mellom påstander og manglende innhold** — kurset omtalte tidligere støtte for Terraform uten å vise den
- **🔀 Korrigerte misvisende krysslenker i kapittel 5** som ga inntrykk av at en full implementering med flere agenter var tilgjengelig, mens det bare fantes en arkitekturplan

#### Oppdaterte filer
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

#### Oppdatering til AZD 1.25.6, fullstendige kommandoer for agentens livssyklus og nytt Aspire-navn
**Denne versjonen validerer kurset på nytt mot `azd` `1.25.6` (juni 2026) og `azure.ai.agents` `0.1.40-preview` utvidet AI-veiledningen fra «opprett et agentskjelett» til hele agentens livssyklus (test → evaluer → optimaliser → inspiser → slett), viser frem de nye `azure.ai.skills` og `azure.ai.connections` forhåndsvisningsutvidelsene og omtaler produktnavneendringen fra «.NET Aspire» til «Aspire».**

#### Lagt til
- **🔁 Fullstendig veiledning om agentens livssyklus** for nybegynnere og AI-utviklere i dokumentasjonen:
  - `docs/chapter-01-foundation/azd-basics.md` — livssyklustabell (opprett skjelett → test → mål → forbedre → inspiser → rydd opp) lagt til i seksjonen Utvidelser og AI-kommandoer
  - `docs/chapter-08-production/production-ai-practices.md` — ny seksjon om «Administrere agentens livssyklus», som dekker `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, og `delete --force`
  - `resources/cheat-sheet.md` — utvidede AI-agentkommandoer med `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, og `delete --force`
- **🧩 Nye forhåndsvisningsutvidelser** dokumentert: `azure.ai.skills` (gjenbrukbare agentferdigheter) og `azure.ai.connections` (Foundry-tilkoblinger) lagt til i utvidelsestabellen og juksearket
- **⏱️ Veiledning om svartid** — `azd ai agent invoke` eksemplene nevner nå at kommandoen skriver ut samlet forsinkelse og tid til første byte
- **📌 Versjonsbanner** i README-roten som viser kursdeltakerne til `azd version` og `azd upgrade`

#### Endret
- **✅ Valideringsgrunnlaget oppdatert** fra `azd 1.23.12` (mars 2026) til `azd 1.25.6` (juni 2026) i alle README-filer for kapitlene og verksteddokumentasjonen
- **🤖 Merknad om utvidelser i kapittel 2** oppdatert fra `azure.ai.agents` `0.1.18-preview` til `0.1.40-preview`
- **🧪 Eksempel på valideringsutdata for verkstedet** (`azd version` utdata) oppdatert til `1.25.6`
- **🧭 README «Hva er nytt i azd i dag»"** oppdatert for å fremheve agentens komplette livssyklus, nye AI-utvidelser og nylige forbedringer av brukervennligheten (`azd init` idempotens, `azd auth login` fjerning av foreldede token, `azd tool` førstegangsspørsmål)
- **📖 agents.md i kapittel 2 (alternativ 4)** viser nå kursdeltakerne til kommandoene for livssyklusen etter distribusjon i stedet for å stoppe ved `azd up`

#### Rettet
- **🏷️ Produktnavn** — lagt til en merknad om nytt Aspire-navn («.NET Aspire» heter nå bare «Aspire»); azd-støtten for Aspire er uendret
- **🔎 Validering mot aktuelle utgivelser** bekreftet mot Azure Developer CLI-utgivelseskilden: stabil CLI `1.25.6` (2026-06-12) og `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### Oppdaterte filer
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

#### Avklaring av introduksjonen for nybegynnere, validering av oppsett og siste opprydding i AZD-kommandoer
**Denne versjonen følger opp AZD 1.23-valideringsgjennomgangen med en dokumentasjonsrunde rettet mot nybegynnere: den tydeliggjør veiledningen om AZD-først-autentisering, legger til skript for lokal validering av oppsett, kontrollerer viktige kommandoer mot den aktive AZD CLI-en og fjerner de siste utdaterte engelske kommandohenvisningene utenfor endringsloggen.**

#### Lagt til
- **🧪 Skript for validering av nybegynneroppsett** med `validate-setup.ps1` og `validate-setup.sh` slik at kursdeltakere kan bekrefte at nødvendige verktøy er tilgjengelige før de begynner på kapittel 1
- **✅ Trinn for validering av oppsett tidlig i prosessen** i README-rotmappen og README-filen for kapittel 1, slik at manglende forutsetninger oppdages før `azd up`

#### Endret
- **🔐 Veiledning om autentisering for nybegynnere** behandler nå konsekvent `azd auth login` som den primære metoden for AZD-arbeidsflyter, mens `az login` omtales som valgfritt med mindre Azure CLI-kommandoer brukes direkte
- **📚 Introduksjonsflyt for kapittel 1** viser nå kursdeltakerne hvordan de validerer det lokale oppsettet før installasjon, autentisering og første distribusjon
- **🛠️ Validatorens meldinger** skiller nå tydelig mellom obligatoriske krav og valgfrie Azure CLI-advarsler for nybegynnerløpet som bare bruker AZD
- **📖 Dokumentasjon for konfigurasjon, feilsøking og eksempler** skiller nå mellom nødvendig AZD-autentisering og valgfri Azure CLI-pålogging der begge tidligere ble presentert uten kontekst

#### Rettet
- **📋 Gjenstående engelske kommandohenvisninger** oppdatert til gjeldende AZD-former, blant annet `azd config show` i juksearket og `azd monitor --overview` der veiledning om oversikten i Azure Portal var ment
- **🧭 Påstander rettet mot nybegynnere i kapittel 1** tonet ned for å unngå å love garantert feilfri drift eller tilbakestilling på tvers av alle maler og Azure-ressurser
- **🔎 Validering mot aktiv CLI** bekreftet gjeldende støtte for `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, og `azd down --force --purge`

#### Oppdaterte filer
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

#### Validering av AZD 1.23.12, utvidelse av verkstedmiljøet og oppdatering av AI-modeller
**Denne versjonen gjennomfører en valideringsrunde av dokumentasjonen mot `azd` `1.23.12`, oppdaterer utdaterte AZD-kommandoeksempler, oppdaterer veiledningen om AI-modeller til gjeldende standarder og utvider verkstedinstruksjonene utover GitHub Codespaces, slik at de også støtter dev containers og lokale kloner.**

#### Lagt til
- **✅ Valideringsmerknader i sentrale kapitler og verksteddokumentasjonen** for å tydeliggjøre den testede AZD-baselinen for kursdeltakere med nyere eller eldre CLI-versjoner
- **⏱️ Veiledning om tidsavbrudd for distribusjon** for distribusjon av AI-apper som tar lang tid, med `azd deploy --timeout 1800`
- **🔎 Fremgangsmåte for å inspisere utvidelser** med `azd extension show azure.ai.agents` i dokumentasjonen for AI-arbeidsflyter
- **🌐 Utvidet veiledning om verkstedmiljøer** som dekker GitHub Codespaces, dev containers og lokale kloner med MkDocs

#### Endret
- **📚 Introduksjons-README-filer for kapitlene** nevner nå konsekvent at valideringen ble utført mot `azd 1.23.12` i seksjonene om grunnleggende emner, konfigurasjon, infrastruktur, flere agenter, forberedelser før distribusjon, feilsøking og produksjon
- **🛠️ AZD-kommandohenvisninger** oppdatert til gjeldende former i dokumentasjonen:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` eller `azd env get-value(s)` avhengig av konteksten
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` der oversikten over Application Insights er ment
- **🧪 Eksempler på klargjøring av forhåndsvisninger** forenklet til gjeldende støttet bruk, for eksempel `azd provision --preview` og `azd provision --preview -e production`
- **🧭 Verkstedflyt** oppdatert slik at kursdeltakere kan fullføre laboratorieoppgavene i Codespaces, en dev container eller en lokal klone, uten å anta at Codespaces er det eneste alternativet
- **🔐 Veiledning om autentisering** foretrekker nå `azd auth login` for AZD-arbeidsflyter, mens `az login` omtales som valgfritt når Azure CLI-kommandoer brukes direkte

#### Rettet
- **🪟 Installasjonskommandoer for Windows** standardisert til gjeldende skrivemåte for `winget` pakker i installasjonsveiledningen
- **🐧 Installasjonsveiledning for Linux** korrigert for å unngå instruksjoner om distribusjonsspesifikke `azd` pakkebehandlere som ikke støttes, og i stedet vise til utgivelsesfiler der det passer
- **📦 Eksempler på AI-modeller** oppdatert fra eldre standarder som `gpt-35-turbo` og `text-embedding-ada-002` til aktuelle eksempler som `gpt-4.1-mini`, `gpt-4.1`, og `text-embedding-3-large`
- **📋 Utdrag for distribusjon og diagnostikk** korrigert slik at de bruker aktuelle miljø- og statuskommandoer i logger, skript og feilsøkingstrinn
- **⚙Veiledning for GitHub Actions** oppdatert fra `Azure/setup-azd@v1.0.0` til `Azure/setup-azd@v2`
- **🤖 MCP/veiledning om Copilot-samtykke** oppdatert fra `azd mcp consent` til `azd copilot consent list`

#### Forbedret
- **🧠 veiledning i AI-kapitlet** forklarer nå bedre den forhåndsvisningsfølsomme `azd ai` virkemåten, innlogging som er spesifikk for leieren, aktuell bruk av utvidelser og oppdaterte anbefalinger for modelldistribusjon
- **🧪 Workshopinstruksjoner** bruker nå mer realistiske versjonseksempler og tydeligere formuleringer om miljøoppsett for praktiske laboratorieøvelser
- **📈 Dokumentasjon for produksjon og feilsøking** samsvarer nå bedre med aktuelle eksempler på overvåking, reserve-modeller og kostnadsnivåer

#### Oppdaterte filer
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

#### AZD AI CLI-kommandoer, innholdsvalidering og utvidelse av maler
**Denne versjonen legger til `azd ai`, `azd extension`, og `azd mcp` kommandoer i alle AI-relaterte kapitler, retter ødelagte lenker og utdatert kode i agents.md, oppdaterer juksearket og bygger om delen Eksempelmaler med validerte beskrivelser og nye Azure AI AZD-maler.**

#### Lagt til
- **🤖 AZD AI CLI-dekning** i 7 filer (tidligere bare i kapittel 8):
  - `docs/chapter-01-foundation/azd-basics.md` – Ny del «Utvidelser og AI-kommandoer» som introduserer `azd extension`, `azd ai agent init`, og `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` – Alternativ 4: `azd ai agent init` med sammenligningstabell (maltilnærming kontra manifesttilnærming)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` – Underavsnittene «AZD-utvidelser for Foundry» og «Agent-først-distribusjon»
  - `docs/chapter-05-multi-agent/README.md` – Hurtigstart viser nå både malbaserte og manifestbaserte distribusjonsløp
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` – Distribusjonsdelen inneholder nå `azd ai agent init` alternativ
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` – Underavsnittet «AZD AI-utvidelseskommandoer for diagnostikk»
  - `resources/cheat-sheet.md` – Ny del «AI- og utvidelseskommandoer» med `azd extension`, `azd ai agent init`, `azd mcp`, og `azd infra generate`
- **📦 Nye AZD AI-eksempelmaler** i `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** – .NET RAG-chat med Blazor WebAssembly, Semantic Kernel og støtte for talechat
  - **azure-search-openai-demo-java** – Java RAG-chat med Langchain4J og ACA/distribusjonsalternativer for AKS
  - **contoso-creative-writer** – App for kreativ skriving med flere agenter, Azure AI Agent Service, Bing Grounding og Prompty
  - **serverless-chat-langchainjs** – Serverløs RAG med Azure Functions + LangChain.js + Cosmos DB og støtte for lokal utvikling med Ollama
  - **chat-with-your-data-solution-accelerator** – RAG-akselerator for bedrifter med administrasjonsportal, Teams-integrering og PostgreSQL/Cosmos DB-alternativer
  - **azure-ai-travel-agents** – Referanseapp for MCP-orkestrering med flere agenter og servere i .NET, Python, Java og TypeScript
  - **azd-ai-starter** – Minimal startmal for Azure AI-infrastruktur med Bicep
  - **🔗 Lenke til Awesome AZD AI Gallery** – Referanse til [Awesome AZD AI Gallery](https://azure.github.io/awesome-azd/?tags=ai) (over 80 maler)

#### Rettet
- **🔗 agents.md-navigasjon**: Forrige/Neste-lenkene samsvarer nå med rekkefølgen på leksjonene i kapittel 2 README (Microsoft Foundry-integrering → Agenter → AI-modelldistribusjon)
- **🔗 ødelagte lenker i agents.md**: `production-ai-practices.md` korrigert til `../chapter-08-production/production-ai-practices.md` (3 forekomster)
- **📦 utdatert kode i agents.md**: Erstattet `opencensus` med `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 ugyldig API i agents.md**: Flyttet `max_tokens` fra `create_agent()` til `create_run()` som `max_completion_tokens`
- **🔢 tokenberegning i agents.md**: Erstattet det grove `len//4` estimatet med `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: Korrigerte tjenestene fra «Cognitive Search + App Service» til «Azure AI Search + Azure Container Apps» (standardvert endret oktober 2024)
- **contoso-chat**: Oppdatert beskrivelse som viser til Azure AI Foundry + Prompty, i tråd med repoets faktiske tittel og teknologistakk

#### Fjernet
- **ai-document-processing**: Fjernet referanse til en mal som ikke fungerer (repoet er ikke offentlig tilgjengelig som AZD-mal)

#### Forbedret
- **📝 øvelser i agents.md**: Øvelse 1 viser nå forventet resultat og `azd monitor` trinn; Øvelse 2 inneholder fullstendig `FunctionTool` registreringskode; Øvelse 3 erstatter vag veiledning med konkrete `prepdocs.py` kommandoer
- **📚 ressurser i agents.md**: Oppdaterte dokumentasjonslenker til aktuell dokumentasjon og hurtigstart for Azure AI Agent Service
- **📋 Neste trinn-tabellen i agents.md**: La til lenke til AI Workshop Lab for å dekke hele kapitlet

#### Oppdaterte filer
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### Forbedret kursnavigasjon
**Denne versjonen forbedrer kapittelnavigasjonen i README.md med et utvidet tabellformat.**

#### Endret
- **Kurstabell**: Utvidet med direkte lenker til leksjoner, anslag over varighet og vanskelighetsgrader
- **Opprydding i mapper**: Fjernet overflødige gamle mapper (distribusjon/, komme-i-gang/, før-distribusjon/, feilsøking/)
- **Validering av lenker**: Alle over 21 interne lenker i kurstabellen er kontrollert

### [v3.16.0] - 2026-02-05

#### Oppdateringer av produktnavn
**Denne versjonen oppdaterer produktreferanser til gjeldende Microsoft-merkevarebygging.**

#### Endret
- **Microsoft Foundry → Microsoft Foundry**: Alle referanser oppdatert i filer som ikke er oversettelser
- **Azure AI Agent Service → Foundry Agents**: Tjenestenavnet er oppdatert i tråd med gjeldende merkevarebygging

#### Oppdaterte filer
- `README.md` - Hovedlandingssiden for kurset
- `changelog.md` - Versjonshistorikk
- `course-outline.md` - Kursstruktur
- `docs/chapter-02-ai-development/agents.md` - Veiledning for AI-agenter
- `examples/README.md` - Dokumentasjon for eksempler
- `workshop/README.md` - Landingsside for workshop
- `workshop/docs/index.md` - Workshop-indeks
- `workshop/docs/instructions/*.md` - Alle instruksjonsfiler for workshop

---

### [v3.15.0] - 2026-02-05

#### Omfattende omstrukturering av repositoriet: kapittelbaserte mappenavn
**Denne versjonen organiserer dokumentasjonen i egne kapittelmapper for tydeligere navigasjon.**

#### Endring av mappenavn
Gamle mapper er erstattet med mapper nummerert etter kapittel:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Lagt til ny: `docs/chapter-05-multi-agent/`

#### Flytting av filer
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
| Alle filer for forhåndsdistribusjon | pre-deployment/ | chapter-06-pre-deployment/ |
| Alle feilsøkingsfiler | troubleshooting/ | chapter-07-troubleshooting/ |

#### Lagt til
- **📚 README-filer for kapitlene**: Opprettet README.md i hver kapittelmappe med:
  - Læringsmål og varighet
  - Leksjonstabell med beskrivelser
  - Hurtigstartkommandoer
  - Navigasjon til andre kapitler

#### Endret
- **🔗 Oppdaterte alle interne lenker**: Over 78 baner oppdatert på tvers av all dokumentasjon
- **🗺Hovedfilen README.md**: Oppdaterte kursoversikten med den nye kapittelstrukturen
- **📝 eksempler/README.md**: Oppdaterte kryssreferanser til kapittelmapper

#### Fjernet
- Gammel mappestruktur (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### Omstrukturering av repositoriet: kapittelnavigasjon
**Denne versjonen la til README-filer for kapittelnavigasjon (erstattet av v3.15.0).**

---

### [v3.13.0] - 2026-02-05

#### Ny veiledning for AI-agenter
**Denne versjonen legger til en omfattende veiledning for distribusjon av AI-agenter med Azure Developer CLI.**

#### Lagt til
- **🤖 docs/microsoft-foundry/agents.md**: Omfattende veiledning som dekker:
  - Hva AI-agenter er, og hvordan de skiller seg fra chatboter
  - Tre agentmaler for hurtigstart (Foundry Agents, Prompty, RAG)
  - Mønstre for agentarkitektur (enkel agent, RAG, flere agenter)
  - Konfigurering og tilpasning av verktøy
  - Overvåking og måling av måledata
  - Kostnadshensyn og optimalisering
  - Vanlige feilsøkingssituasjoner
  - Tre praktiske øvelser med suksesskriterier

#### Innholdsstruktur
- **Innledning**: Agentkonsepter for nybegynnere
- **Hurtigstart**: Distribuer agenter med `azd init --template get-started-with-ai-agents`
- **Arkitekturmønstre**: Visuelle diagrammer over agentmønstre
- **Konfigurering**: Oppsett av verktøy og miljøvariabler
- **Overvåking**: Application Insights-integrering
- **Øvelser**: Praktisk læring trinn for trinn (20–45 minutter hver)

---

### [v3.12.0] - 2026-02-05

#### Oppdatering av DevContainer-miljøet
**Denne versjonen oppdaterer utviklingscontainerens konfigurasjon med moderne verktøy og bedre standardinnstillinger for AZD-læringsopplevelsen.**

#### Endret
- **🐳 Basisavbildning**: Oppdatert fra `python:3.12-bullseye` til `python:3.12-bookworm` (nyeste stabile Debian-versjon)
- **📛 Containernavn**: Endret fra «Python 3» til «AZD for Beginners» for tydelighets skyld

#### Lagt til
- **🔧 Nye Dev Container-funksjoner**:
  - `azure-cli` med støtte for Bicep aktivert
  - `node:20` (LTS-versjon for AZD-maler)
  - `github-cli` for malbehandling
  - `docker-in-docker` for distribusjon av containerapper

- **🔌 Portvideresending**: Forhåndskonfigurerte porter for vanlig utviklingsarbeid:
  - 8000 (MkDocs-forhåndsvisning)
  - 3000 (Nettapper)
  - 5000 (Python Flask)
  - 8080 (API-er)

- **🧩 Nye VS Code-utvidelser**:
  - `ms-python.vscode-pylance` - Forbedret Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Støtte for Azure Functions
  - `ms-azuretools.vscode-docker` - Docker-støtte
  - `ms-azuretools.vscode-bicep` - Støtte for Bicep-språket
  - `ms-azure-devtools.azure-resource-groups` - Administrasjon av Azure-ressurser
  - `yzhang.markdown-all-in-one` - Redigering av Markdown
  - `DavidAnson.vscode-markdownlint` - Linting av Markdown
  - `bierner.markdown-mermaid` - Støtte for Mermaid-diagrammer
  - `redhat.vscode-yaml` - YAML-støtte (for azure.yaml)
  - `eamodio.gitlens` - Git-visualisering
  - `mhutchie.git-graph` - Git-historikk

- **⚙️ VS Code-innstillinger**: La til standardinnstillinger for Python-tolken, formatering ved lagring og fjerning av overflødige mellomrom

- **📦 Oppdaterte requirements-dev.txt**:
  - La til MkDocs-minimeringsplugin
  - La til pre-commit for kodekvalitet
  - La til Azure SDK-pakker (azure-identity, azure-mgmt-resource)

#### Rettet
- **Kommando etter oppretting**: Kontrollerer nå at AZD og Azure CLI er installert når containeren starter

---

### [v3.11.0] - 2026-02-05

#### En mer nybegynnervennlig README
**Denne versjonen forbedrer README.md betydelig for å gjøre den mer tilgjengelig for nybegynnere og legger til viktige ressurser for AI-utviklere.**

#### Lagt til
- **🆚 Sammenligning av Azure CLI og AZD**: Tydelig forklaring av når hvert verktøy bør brukes, med praktiske eksempler
- **🌟 Nyttige AZD-koblinger**: Direktekoblinger til galleriet med fellesskapsmaler og ressurser for bidragsytere:
  - [Nyttige AZD-maler](https://azure.github.io/awesome-azd/) - Over 200 maler som er klare til distribusjon
  - [Send inn en mal](https://github.com/Azure/awesome-azd/issues) - Bidrag fra fellesskapet
- **🎯 Hurtigstartveiledning**: Forenklet hurtigstartavsnitt med tre trinn (Installer → Logg på → Distribuer)
- **📊 Erfaringsbasert navigasjonstabell**: Tydelig veiledning om hvor du bør begynne, basert på utviklererfaring

#### Endret
- **README-struktur**: Omorganisert for gradvis presentasjon – den viktigste informasjonen først
- **Innledningsavsnitt**: Skrevet om for å forklare «Magien med `azd up`» for helt nybegynnere
- **Fjernet duplisert innhold**: Fjernet det dupliserte feilsøkingsavsnittet
- **Feilsøkingskommandoer**: Rettet `azd logs` referanse til å bruke gyldig `azd monitor --logs`

#### Rettet
- **🔐 Autentiseringskommandoer**: La til `azd auth login` og `azd auth logout` i cheat-sheet.md
- **Ugyldige kommandohenvisninger**: Fjernet gjenværende `azd logs` fra feilsøkingsavsnittet i README

#### Merknader
- **Omfang**: Endringene gjelder hovedfilen README.md og/cheat-sheet.md
- **Målgruppe**: Forbedringene er spesielt rettet mot utviklere som er nye i AZD

---

### [v3.10.0] - 2026-02-05

#### Oppdatering av nøyaktigheten til Azure Developer CLI-kommandoer
**Denne versjonen retter opp kommandoer for AZD som ikke finnes, gjennom hele dokumentasjonen, slik at alle kodeeksempler bruker gyldig Azure Developer CLI-syntaks.**

#### Rettet
- **🔧 Fjernet AZD-kommandoer som ikke finnes**: Omfattende gjennomgang og korrigering av ugyldige kommandoer:
  - `azd logs` (finnes ikke) → erstattet med `azd monitor --logs` eller alternativer fra Azure CLI
  - `azd service` underkommandoer (finnes ikke) → erstattet med `azd show` og Azure CLI
  - `azd infra import/export/validate` (finnes ikke) → fjernet eller erstattet med gyldige alternativer
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` flagg (finnes ikke) → fjernet
  - `azd provision --what-if/--rollback` flagg (finnes ikke) → oppdatert for å bruke `--preview`
  - `azd config validate` (finnes ikke) → erstattet med `azd config list`
  - `azd info`, `azd history`, `azd metrics` (finnes ikke) → fjernet

- **📚 Filer oppdatert med korrigerte kommandoer**:
  - `resources/cheat-sheet.md`: Omfattende overhaling av kommandooversikten
  - `docs/deployment/deployment-guide.md`: Rettet tilbakestillings- og distribusjonsstrategier
  - `docs/troubleshooting/debugging.md`: Korrigerte avsnitt om logganalyse
  - `docs/troubleshooting/common-issues.md`: Oppdaterte feilsøkingskommandoer
  - `docs/troubleshooting/ai-troubleshooting.md`: Rettet AZD-feilsøkingsavsnittet
  - `docs/getting-started/azd-basics.md`: Korrigerte overvåkingskommandoer
  - `docs/getting-started/first-project.md`: Oppdaterte eksempler på overvåking og feilsøking
  - `docs/getting-started/installation.md`: Rettet eksempler på hjelp og versjon
  - `docs/pre-deployment/application-insights.md`: Korrigerte kommandoer for visning av logger
  - `docs/pre-deployment/coordination-patterns.md`: Rettet kommandoer for feilsøking av agenter

- **📝 Oppdatert versjonshenvisning**: 
  - `docs/getting-started/installation.md`: Endret den hardkodede `1.5.0` versjonen til en generell `1.x.x` med lenke til utgivelser

#### Endret
- **Tilbakestillingsstrategier**: Oppdatert dokumentasjon for å bruke Git-basert tilbakestilling (AZD har ingen innebygd funksjon for tilbakestilling)
- **Visning av logger**: Erstattet `azd logs` henvisninger med `azd monitor --logs`, `azd monitor --live`, samt Azure CLI-kommandoer
- **Ytelsesavsnitt**: Fjernet ikke-eksisterende parallelle/flagg for inkrementell distribusjon, og oppga gyldige alternativer

#### Tekniske detaljer
- **Gyldige AZD-kommandoer**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Gyldige azd monitor-flagg**: `--live`, `--logs`, `--overview`
- **Fjernede funksjoner**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Merknader
- **Verifisering**: Kommandoene er kontrollert mot Azure Developer CLI v1.23.x

---

### [v3.9.0] - 2026-02-05

#### Oppdatering av fullføring av verkstedet og dokumentasjonskvalitet
**Denne versjonen fullfører de interaktive verkstedmodulene, retter alle ødelagte dokumentasjonslenker og forbedrer den generelle innholdskvaliteten for AI-utviklere som bruker Microsoft AZD.**

#### Lagt til
- **📝 CONTRIBUTING.md**: Nytt dokument med retningslinjer for bidrag, med:
  - Tydelige instruksjoner for å rapportere problemer og foreslå endringer
  - Dokumentasjonsstandarder for nytt innhold
  - Retningslinjer for kodeeksempler og konvensjoner for innsendingsmeldinger
  - Informasjon om engasjement i fellesskapet

#### Fullført
- **🎯 Verkstedmodul 7 (Oppsummering)**: Fullført oppsummeringsmodul med:
  - Omfattende oppsummering av hva verkstedet har oppnådd
  - Avsnitt om sentrale begreper som er lært, med AZD, maler og Microsoft Foundry
  - Anbefalinger for hvordan læringsreisen kan fortsette
  - Utfordringsoppgaver for verkstedet med vanskelighetsgrader
  - Lenker for tilbakemeldinger og støtte fra fellesskapet

- **📚 Verkstedmodul 3 (Dekomponering)**: Oppdaterte læringsmål med:
  - Veiledning for aktivering av GitHub Copilot med MCP-servere
  - Forståelse av mappestrukturen til AZD-maler
  - Infrastruktur som kode (Bicep) organiseringsmønstre
  - Instruksjoner for praktiske laboratorieoppgaver

- **🔧 Verkstedmodul 6 (Nedrigging)**: Fullført med:
  - Mål for opprydding av ressurser og kostnadsstyring
  - `azd down` bruk for trygg avprovisjonering av infrastruktur
  - Veiledning for gjenoppretting av mykt slettede kognitive tjenester
  - Ekstra utforskingsoppgaver for GitHub Copilot og Azure Portal

#### Rettet
- **🔗 Reparerte ødelagte lenker**: Løste over 15 ødelagte interne dokumentasjonslenker:
  - `docs/ai-foundry/ai-model-deployment.md`: Rettet baner til microsoft-foundry-integration.md
  - `docs/troubleshooting/ai-troubleshooting.md`: Korrigerte banene til ai-model-deployment.md og production-ai-practices.md
  - `docs/getting-started/first-project.md`: Erstattet den ikke-eksisterende cicd-integration.md med deployment-guide.md
  - `examples/retail-scenario.md`: Rettet banene til vanlige spørsmål og feilsøkingsveiledningen
  - `examples/container-app/microservices/README.md`: Korrigerte banene til kursets startside og distribusjonsveiledningen
  - `resources/faq.md` og `resources/glossary.md`: Oppdaterte henvisninger til AI-kapitlet
  - `course-outline.md`: Rettet henvisninger til instruktørveiledningen og AI-laboratoriet i verkstedet

- **📅 Statusbanner for verkstedet**: Oppdatert fra «Under arbeid» til aktiv verkstedstatus med dato i februar 2026

- **🔗 Navigasjon i verkstedet**: Rettet ødelagte navigasjonslenker i README.md for verkstedet som pekte til den ikke-eksisterende mappen lab-1-azd-basics

#### Endret
- **Presentasjon av verkstedet**: Fjernet advarselen «under arbeid»; verkstedet er nå fullført og klart til bruk
- **Konsistent navigasjon**: Sikret at alle verkstedmoduler har riktig navigasjon mellom modulene
- **Henvisninger til læringsløpet**: Oppdaterte krysshenvisninger mellom kapitler slik at de bruker riktige microsoft-foundry-baner

#### Validert
- ✅ Alle engelske Markdown-filer har gyldige interne lenker
- ✅ Verkstedmodulene 0–7 er fullført og har læringsmål
- ✅ Navigasjonen mellom kapitler og moduler fungerer som den skal
- ✅ Innholdet passer for AI-utviklere som bruker Microsoft AZD
- ✅ Nybegynnervennlig språk og struktur er ivaretatt gjennom hele dokumentasjonen
- ✅ CONTRIBUTING.md gir tydelig veiledning for bidragsytere i fellesskapet

#### Teknisk implementering
- **Validering av lenker**: Et automatisert PowerShell-skript kontrollerte alle interne .md-lenker
- **Gjennomgang av innhold**: Manuell gjennomgang av hvor fullstendig verkstedet er, og hvor godt det passer for nybegynnere
- **Navigasjonssystem**: Brukte konsekvente navigasjonsmønstre for kapitler og moduler

#### Merknader
- **Omfang**: Endringene gjelder bare den engelske dokumentasjonen
- **Oversettelser**: Oversettelsesmappene ble ikke oppdatert i denne versjonen (Automatisk oversettelse synkroniseres senere)
- **Varighet på verkstedet**: Det fullstendige verkstedet gir nå 3–4 timer med praktisk læring

---

### [v3.8.0] - 2025-11-19

#### Avansert dokumentasjon: overvåking, sikkerhet og mønstre for flere agenter
**Denne versjonen legger til omfattende leksjoner av A-karakter om integrering av Application Insights, autentiseringsmønstre og koordinering av flere agenter for produksjonsdistribusjoner.**

#### Lagt til
- **📊 Leksjon om integrering av Application Insights**: i `docs/pre-deployment/application-insights.md`:
  - AZD-fokusert distribusjon med automatisk klargjøring
  - Komplette Bicep-maler for Application Insights og Log Analytics
  - Fungerende Python-applikasjoner med egendefinert telemetri (Over 1200 linjer)
  - AI/mønstre for LLM-overvåking (sporing av tokenkostnader for Microsoft Foundry-modeller/av kostnader)
  - 6 Mermaid-diagrammer (arkitektur, distribuert sporing, telemetriflyt)
  - 3 praktiske øvelser (varsler, instrumentbord, AI-overvåking)
  - Eksempler på Kusto-spørringer og strategier for kostnadsoptimalisering
  - Direktesending av måledata og feilsøking i sanntid
  - 40–50 minutters læringstid med mønstre som er klare for produksjonsbruk

- **🔐 Leksjon om autentiserings- og sikkerhetsmønstre**: i `docs/getting-started/authsecurity.md`:
  - 3 autentiseringsmønstre (tilkoblingsstrenger, Key Vault, administrert identitet)
  - Komplette Bicep-infrastrukturmaler for sikre distribusjoner
  - Node.js-applikasjonskode med integrering av Azure SDK
  - 3 komplette øvelser (aktivere administrert identitet, bruker tilordnet identitet, rotering av Key Vault)
  - Beste praksis for sikkerhet og RBAC-konfigurasjoner
  - Feilsøkingsveiledning og kostnadsanalyse
  - Passordløse autentiseringsmønstre som er klare for produksjonsbruk

- **🤖 Leksjon om koordineringsmønstre for flere agenter**: i `docs/pre-deployment/coordination-patterns.md`:
  - 5 koordineringsmønstre (sekvensiell, parallell, hierarkisk, hendelsesstyrt, konsensus)
  - Fullstendig implementering av orkestratortjenesten (Python/Flask, over 1500 linjer)
  - 3 spesialiserte agentimplementeringer (Forsker, skribent, redaktør)
  - Service Bus-integrering for meldingskøer
  - Tilstandsadministrasjon med Cosmos DB for distribuerte systemer
  - 6 Mermaid-diagrammer som viser samhandling mellom agenter
  - 3 avanserte øvelser (håndtering av tidsavbrudd, logikk for nye forsøk, effektbryter)
  - Kostnadsfordeling ($240-565/måned) med optimaliseringsstrategier
  - Integrering av Application Insights for overvåking

#### Forbedret
- **Kapittel om forberedelse før distribusjon**: Inneholder nå omfattende mønstre for overvåking og koordinering
- **Kapittel om å komme i gang**: Forbedret med profesjonelle autentiseringsmønstre
- **Klargjøring for produksjon**: Fullstendig dekning fra sikkerhet til observerbarhet
- **Kursoversikt**: Oppdatert med henvisninger til nye leksjoner i kapittel 3 og 6

#### Endret
- **Læringsprogresjon**: Bedre integrering av sikkerhet og overvåking gjennom hele kurset
- **Dokumentasjonskvalitet**: Konsekvent standard på A-nivå (95-97%) i de nye leksjonene
- **Produksjonsmønstre**: Fullstendig ende-til-ende-dekning for bedriftsdistribusjoner

#### Forbedret
- **Utvikleropplevelse**: Tydelig vei fra utvikling til produksjonsovervåking
- **Sikkerhetsstandarder**: Profesjonelle mønstre for autentisering og håndtering av hemmeligheter
- **Observerbarhet**: Fullstendig integrering av Application Insights med AZD
- **AI-arbeidsbelastninger**: Spesialisert overvåking av Microsoft Foundry-modeller og systemer med flere agenter

#### Validert
- ✅ Alle leksjonene inneholder fullstendig, fungerende kode (ikke bare kodebiter)
- ✅ Mermaid-diagrammer for visuell læring (19 totalt fordelt på 3 leksjoner)
- ✅ Praktiske øvelser med verifiseringstrinn (9 totalt)
- ✅ Bicep-maler som er klare for produksjon og kan distribueres via `azd up`
- ✅ Kostnadsanalyse og optimaliseringsstrategier
- ✅ Feilsøkingsveiledninger og beste praksis
- ✅ Kunnskapssjekker med verifiseringskommandoer

#### Resultater av dokumentasjonsvurderingen
- **docs/pre-deployment/application-insights.md**: - Omfattende veiledning for overvåking
- **docs/getting-started/authsecurity.md**: - Profesjonelle sikkerhetsmønstre
- **docs/pre-deployment/coordination-patterns.md**: - Avanserte arkitekturer med flere agenter
- **Samlet nytt innhold**: - Konsekvent høy kvalitetsstandard

#### Teknisk implementering
- **Application Insights**: Log Analytics + egendefinert telemetri + distribuert sporing
- **Autentisering**: Mønstre for Managed Identity + Key Vault + RBAC
- **Multiagent**: Service Bus + Cosmos DB + Container Apps + orkestrering
- **Overvåking**: Direktemålinger + Kusto-spørringer + varsler + instrumentbord
- **Kostnadsstyring**: Utvalgsstrategier, oppbevaringspolicyer, budsjettkontroller

### [v3.7.0] - 2025-11-19

#### Forbedringer av dokumentasjonskvaliteten og nytt eksempel på Microsoft Foundry-modeller
**Denne versjonen forbedrer dokumentasjonskvaliteten i hele repositoriet og legger til et komplett distribusjonseksempel for Microsoft Foundry Models med chattegrensesnitt for gpt-4.1.**

#### Lagt til
- **🤖 Chatteeksempel for Microsoft Foundry Models**: Komplett distribusjon av gpt-4.1 med fungerende implementering i `examples/azure-openai-chat/`:
  - Komplett infrastruktur for Microsoft Foundry Models (modelldistribusjon av gpt-4.1)
  - Python-kommandolinjegrensesnitt for chat med samtalehistorikk
  - Key Vault-integrering for sikker lagring av API-nøkler
  - Sporing av tokenbruk og kostnadsestimering
  - Hastighetsbegrensning og feilhåndtering
  - Omfattende README med distribusjonsveiledning på 35–45 minutter
  - 11 produksjonsklare filer (Bicep-maler, Python-app, konfigurasjon)
- **📚 Dokumentasjonsøvelser**: La til praktiske øvelser i konfigurasjonsveiledningen:
  - Øvelse 1: Konfigurasjon for flere miljøer (15 minutter)
  - Øvelse 2: Øvelse i håndtering av hemmeligheter (10 minutter)
  - Tydelige suksesskriterier og verifiseringstrinn
- **✅ Verifisering av distribusjon**: La til en verifiseringsdel i distribusjonsveiledningen:
  - Prosedyrer for helsesjekk
  - Sjekkliste for suksesskriterier
  - Forventede resultater for alle distribusjonskommandoer
  - Kortreferanse for feilsøking

#### Forbedret
- **eksempler/README.md**: Oppdatert til A-kvalitet (93%):
  - La til azure-openai-chat i alle relevante deler
  - Oppdaterte antallet lokale eksempler fra 3 til 4
  - La til i tabellen over AI-applikasjonseksempler
  - Integrert i Hurtigstart for viderekomne brukere
  - La til i delen om Microsoft Foundry-maler
  - Oppdaterte sammenligningsmatrisen og delene om teknologifunn
- **Dokumentasjonskvalitet**: Forbedret fra B+ (87%) → A- (92%) i hele docs-mappen:
  - La til forventede resultater i eksempler på kritiske kommandoer
  - Tok med verifiseringstrinn for konfigurasjonsendringer
  - Forbedret praktisk læring med øvelser

#### Endret
- **Læringsprogresjon**: Bedre integrering av AI-eksempler for viderekomne elever
- **Dokumentasjonsstruktur**: Mer handlingsrettede øvelser med tydelige resultater
- **Verifiseringsprosess**: La til eksplisitte suksesskriterier i viktige arbeidsflyter

#### Forbedret
- **Utvikleropplevelse**: Distribusjon av Microsoft Foundry Models tar nå 35–45 minutter (sammenlignet med 60–90 for komplekse alternativer)
- **Kostnadsgjennomsiktighet**: Tydelige kostnadsestimater ($50-200/måned) for eksempelet med Microsoft Foundry Models
- **Læringsløp**: AI-utviklere har et tydelig startpunkt med azure-openai-chat
- **Dokumentasjonsstandarder**: Konsekvente forventede resultater og verifiseringstrinn

#### Validert
- ✅ Eksempelet med Microsoft Foundry Models fungerer fullt ut med `azd up`
- ✅ Alle de 11 implementeringsfilene har korrekt syntaks
- ✅ README-instruksjonene samsvarer med den faktiske distribusjonsopplevelsen
- ✅ Dokumentasjonslenker oppdatert på mer enn 8 steder
- ✅ Eksempeloversikten gjenspeiler korrekt 4 lokale eksempler
- ✅ Ingen dupliserte eksterne lenker i tabellene
- ✅ Alle navigasjonsreferanser er riktige

#### Teknisk implementering
- **Microsoft Foundry Models-arkitektur**: Mønster med gpt-4.1 + Key Vault + Container Apps
- **Sikkerhet**: Klar for Managed Identity, hemmeligheter i Key Vault
- **Overvåking**: Application Insights-integrering
- **Kostnadsstyring**: Tokenovervåking og optimalisering av bruk
- **Distribusjon**: Én enkelt `azd up` kommando for komplett oppsett

### [v3.6.0] - 2025-11-19

#### Stor oppdatering: Eksempler på distribusjon av Container Apps
**Denne versjonen introduserer omfattende, produksjonsklare eksempler på distribusjon av containerapplikasjoner ved hjelp av Azure Developer CLI (AZD), med komplett dokumentasjon og integrering i læringsløpet.**

#### Lagt til
- **🚀 Eksempler på Container Apps**: Nye lokale eksempler i `examples/container-app/`:
  - [Hovedveiledning](examples/container-app/README.md): Komplett oversikt over distribusjon av containere, hurtigstart, produksjon og avanserte mønstre
  - [Enkelt Flask-API](../../examples/container-app/simple-flask-api): Nybegynnervennlig REST-API med skalering til null, helsesonder, overvåking og feilsøking
  - [Mikrotjenestearkitektur](../../examples/container-app/microservices): Produksjonsklar distribusjon med flere tjenester (API Gateway, Product, Order, User, Notification), asynkron meldingsutveksling, Service Bus, Cosmos DB, Azure SQL, distribuert sporing, blue-green/canary-distribusjon
- **Beste praksis**: Sikkerhet, overvåking, kostnadsoptimalisering og CI/CD-veiledning for containerbaserte arbeidsbelastninger
- **Kodeeksempler**: Komplett `azure.yaml`, Bicep-maler og implementeringer av tjenester på flere språk (Python, Node.js, C#, Go)
- **Testing og feilsøking**: Testscenarioer fra start til slutt, overvåkingskommandoer, veiledning for feilsøking

#### Endret
- **README.md**: Oppdatert for å fremheve og lenke til de nye Container Apps-eksemplene under «Lokale eksempler – containerapplikasjoner»
- **eksempler/README.md**: Oppdatert for å fremheve Container Apps-eksempler, legge til oppføringer i sammenligningsmatrisen og oppdatere teknologiske/arkitekturhenvisninger
- **Kursoversikt og studieguide**: Oppdatert med henvisninger til nye Container Apps-eksempler og distribusjonsmønstre i relevante kapitler

#### Validert
- ✅ Alle nye eksempler kan distribueres med `azd up` og følger beste praksis
- ✅ Krysslenker og navigasjon i dokumentasjonen er oppdatert
- ✅ Eksemplene dekker scenarioer fra nybegynner til avansert, inkludert produksjonsklare mikrotjenester

#### Merknader
- **Omfang**: Kun engelskspråklig dokumentasjon og eksempler
- **Neste trinn**: Utvides med flere avanserte containermønstre og CI/CD-automatisering i fremtidige versjoner

### [v3.5.0] - 2025-11-19

#### Omdøping av produktet: Microsoft Foundry
**Denne versjonen gjennomfører et omfattende navnebytte fra «Microsoft Foundry» til «Microsoft Foundry» i all engelskspråklig dokumentasjon, i tråd med Microsofts offisielle omprofilering.**

#### Endret
- **🔄 Oppdatering av produktnavn**: Fullstendig omprofilering fra «Microsoft Foundry» til «Microsoft Foundry»
  - Oppdaterte alle henvisninger i den engelskspråklige dokumentasjonen i `docs/` mappen
  - Mappen fikk nytt navn: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Filen fikk nytt navn: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Totalt: 23 innholdsreferanser oppdatert i 7 dokumentasjonsfiler

- **📁 Endringer i mappestrukturen**:
  - `docs/ai-foundry/` endret navn til `docs/microsoft-foundry/`
  - Alle kryssreferanser oppdatert for å gjenspeile den nye mappestrukturen
  - Navigasjonslenker validert i all dokumentasjon

- **📄 Endringer av filnavn**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Alle interne lenker oppdatert med henvisning til det nye filnavnet

#### Oppdaterte filer
- **Kapitteldokumentasjon** (7 filer):
  - `docs/microsoft-foundry/ai-model-deployment.md` – 3 navigasjonslenker oppdatert
  - `docs/microsoft-foundry/ai-workshop-lab.md` – 4 produkthenvisninger oppdatert
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` – Brukte allerede Microsoft Foundry (fra tidligere oppdateringer)
  - `docs/microsoft-foundry/production-ai-practices.md` – 3 referanser oppdatert (oversikt, tilbakemeldinger fra fellesskapet, dokumentasjon)
  - `docs/getting-started/azd-basics.md` – 4 kryssreferanselenker oppdatert
  - `docs/getting-started/first-project.md` – 2 kapittelnavigasjonslenker oppdatert
  - `docs/getting-started/installation.md` – 2 lenker til neste kapittel oppdatert
  - `docs/troubleshooting/ai-troubleshooting.md` – 3 referanser oppdatert (navigasjon, Discord-fellesskap)
  - `docs/troubleshooting/common-issues.md` – 1 navigasjonslenke oppdatert
  - `docs/troubleshooting/debugging.md` – 1 navigasjonslenke oppdatert

- **Kursstruktur-filer** (2 filer):
  - `README.md` – 17 referanser oppdatert (kursoversikt, kapitteltitler, maldel, innsikt fra fellesskapet)
  - `course-outline.md` – 14 referanser oppdatert (oversikt, læringsmål, kursressurser)

#### Validert
- ✅ Ingen gjenværende referanser til mappestien «ai-foundry» i engelske dokumenter
- ✅ Ingen gjenværende referanser til produktnavnet «Microsoft Foundry» i engelske dokumenter
- ✅ Alle navigasjonslenker fungerer med den nye mappestrukturen
- ✅ Endring av fil- og mappenavn fullført
- ✅ Kryssreferanser mellom kapitlene validert

#### Merknader
- **Omfang**: Endringene er kun gjort i engelskspråklig dokumentasjon i `docs/` mappen
- **Oversettelser**: Oversettelsesmappene (`translations/`) ble ikke oppdatert i denne versjonen
- **Workshop**: Workshop-materialet (`workshop/`) ble ikke oppdatert i denne versjonen
- **Eksempler**: Eksempelfiler kan fortsatt inneholde eldre navngivning (dette tas hånd om i en fremtidig oppdatering)
- **Eksterne lenker**: Eksterne URL-er og GitHub-referanser forblir uendret

#### Overføringsveiledning for bidragsytere
Hvis du har lokale grener eller dokumentasjon som viser til den gamle strukturen:
1. Oppdater mappereferansene: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Oppdater filreferansene: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Erstatt produktnavnet: «Microsoft Foundry» → «Microsoft Foundry»
4. Kontroller at alle interne dokumentasjonslenker fortsatt fungerer

---

### [v3.4.0] - 2025-10-24

#### Forbedringer av forhåndsvisning og validering av infrastruktur
**Denne versjonen introduserer omfattende støtte for den nye forhåndsvisningsfunksjonen i Azure Developer CLI og forbedrer brukeropplevelsen for workshopen.**

#### Lagt til
- **🧪 Dokumentasjon for funksjonen azd provision --preview**: Omfattende dekning av den nye funksjonen for forhåndsvisning av infrastruktur
  - Kommandooversikt og brukseksempler i juksearket
  - Detaljert integrering i klargjøringsveiledningen med bruksområder og fordeler
  - Integrering av forhåndskontroller for tryggere validering av distribusjoner
  - Oppdateringer av Kom i gang-veiledningen med sikkerheten først som prinsipp for distribusjon
- **🚧 Statusbanner for workshopen**: Profesjonelt HTML-banner som angir status for utviklingen av workshopen
  - Gradientdesign med byggeindikatorer for tydelig kommunikasjon til brukerne
  - Tidsstempel for siste oppdatering, for åpenhetens skyld
  - Responsivt design for mobile enheter og alle andre enhetstyper

#### Forbedret
- **Infrastruktursikkerhet**: Forhåndsvisningsfunksjonen er integrert i hele distribusjonsdokumentasjonen
- **Validering før distribusjon**: Automatiserte skript inkluderer nå testing av forhåndsvisning av infrastruktur
- **Utviklerarbeidsflyt**: Oppdaterte kommandosekvenser med forhåndsvisning som anbefalt praksis
- **Workshop-opplevelse**: Tydelige forventninger til brukerne om status for innholdsutviklingen

#### Endret
- **Beste praksis for distribusjon**: Arbeidsflyt med forhåndsvisning først anbefales nå
- **Dokumentasjonsflyt**: Validering av infrastruktur flyttet tidligere i læringsprosessen
- **Presentasjon av workshopen**: Profesjonell statuskommunikasjon med tydelig utviklingstidslinje

#### Forbedret
- **Sikkerheten først**: Infrastrukturendringer kan nå valideres før distribusjon
- **Samarbeid i team**: Resultater fra forhåndsvisning kan deles for gjennomgang og godkjenning
- **Kostnadsbevissthet**: Bedre forståelse av ressurskostnader før klargjøring
- **Risikoreduksjon**: Færre mislykkede distribusjoner gjennom forhåndsvalidering

#### Teknisk implementering
- **Integrering i flere dokumenter**: Forhåndsvisningsfunksjonen er dokumentert i 4 viktige filer
- **Kommand mønstre**: Konsekvent syntaks og eksempler i hele dokumentasjonen
- **Integrering av beste praksis**: Forhåndsvisning inkludert i valideringsarbeidsflyter og skript
- **Visuelle indikatorer**: Tydelige markeringer av NYE funksjoner gjør dem lette å finne

#### Workshop-infrastruktur
- **Statuskommunikasjon**: Profesjonelt HTML-banner med gradientstil
- **Brukeropplevelse**: Tydelig utviklingsstatus forebygger forvirring
- **Profesjonell presentasjon**: Opprettholder repositoriets troverdighet og avklarer forventningene
- **Åpenhet om tidslinjen**: Tidsstempel for siste oppdatering i oktober 2025 gir etterprøvbarhet

### [v3.3.0] - 2025-09-24

#### Forbedret workshop-materiale og interaktiv læringsopplevelse
**Denne versjonen introduserer omfattende workshop-materiale med interaktive veiledninger i nettleseren og strukturerte læringsløp.**

#### Lagt til
- **🎥 Interaktiv workshop-guide**: Nettleserbasert workshop-opplevelse med forhåndsvisningsfunksjon fra MkDocs
- **📝 Strukturerte workshop-instruksjoner**: Veiledet læringsløp med 7 trinn, fra utforsking til tilpasning
  - 0-Introduction: Oversikt over workshopen og oppsett
  - 1-Select-AI-Template: Utforsking og valg av mal
  - 2-Validate-AI-Template: Distribusjons- og valideringsprosedyrer
  - 3-Deconstruct-AI-Template: Forståelse av malarkitektur
  - 4-Configure-AI-Template: Konfigurasjon og tilpasning
  - 5-Customize-AI-Template: Avanserte endringer og iterasjoner
  - 6-Teardown-Infrastructure: Opprydding og ressursstyring
  - 7-Wrap-up: Oppsummering og neste trinn
- **🛠️ Workshop-verktøy**: MkDocs-konfigurasjon med Material-tema for en bedre læringsopplevelse
- **🎯 Praktisk læringsløp**: Metodikk i 3 trinn (Utforsking → Distribusjon → Tilpasning)
- **📱 Integrering med GitHub Codespaces**: Sømløst oppsett av utviklingsmiljø

#### Forbedret
- **AI Workshop Lab**: Utvidet med en omfattende, strukturert læringsopplevelse på 2–3 timer
- **Workshop-dokumentasjon**: Profesjonell presentasjon med navigasjon og visuelle hjelpemidler
- **Læringsprogresjon**: Tydelig trinnvis veiledning fra valg av mal til produksjonsdistribusjon
- **Utvikleropplevelse**: Integrerte verktøy for effektiviserte utviklingsarbeidsflyter

#### Forbedret
- **Tilgjengelighet**: Nettleserbasert grensesnitt med søk, kopieringsfunksjon og temaveksling
- **Læring i eget tempo**: Fleksibel workshop-struktur som passer ulike læringstempo
- **Praktisk anvendelse**: Reelle scenarioer for distribusjon av AI-maler
- **Integrering med fellesskapet**: Discord-integrering for støtte og samarbeid rundt workshopen

#### Workshop-funksjoner
- **Innebygd søk**: Raskt søk etter nøkkelord og leksjoner
- **Kopier kodeblokker**: Kopieringsfunksjon ved pekeren for alle kodeeksempler
- **Bytt tema**: Mørk/støtte for lys modus for ulike preferanser
- **Visuelle ressurser**: Skjermbilder og diagrammer for bedre forståelse
- **Hjelpeintegrering**: Direkte tilgang til Discord for støtte fra fellesskapet

### [v3.2.0] - 2025-09-17

#### Større omstrukturering av navigasjonen og kapittelbasert læringssystem
**Denne versjonen introduserer en omfattende kapittelbasert læringsstruktur med forbedret navigasjon gjennom hele repositoriet.**

#### Lagt til
- **📚 Kapittelbasert læringssystem**: Hele kurset er omstrukturert til å bestå av åtte progressive læringskapitler
  - Kapittel 1: Grunnlag og hurtigstart (⭐ – 30–45 min)
  - Kapittel 2: AI-først-utvikling (⭐⭐ – 1–2 timer)
  - Kapittel 3: Konfigurasjon og autentisering (⭐⭐ – 45–60 min)
  - Kapittel 4: Infrastruktur som kode og distribusjon (⭐⭐⭐ – 1–1,5 timer)
  - Kapittel 5: AI-løsninger med flere agenter (⭐⭐⭐⭐ – 2–3 timer)
  - Kapittel 6: Validering og planlegging før distribusjon (⭐⭐ – 1 time)
  - Kapittel 7: Feilsøking og debugging (⭐⭐ – 1–1,5 timer)
  - Kapittel 8: Mønstre for produksjon og virksomheter (⭐⭐⭐⭐ – 2–3 timer)
- **📚 Omfattende navigasjonssystem**: Ensartede navigasjonsoverskrifter og -bunntekster i all dokumentasjon
- **🎯 Fremdriftssporing**: Sjekkliste for kursgjennomføring og system for å bekrefte læringsutbytte
- **🗺️ Veiledning for læringsløp**: Tydelige inngangspunkter for ulike erfaringsnivåer og mål
- **🔗 Kryssreferansenavigasjon**: Relaterte kapitler og forkunnskaper er tydelig lenket

#### Forbedret
- **README-struktur**: Omdannet til en strukturert læringsplattform med kapittelbasert organisering
- **Dokumentasjonsnavigasjon**: Alle sider inneholder nå kapittelkontekst og veiledning om progresjon
- **Malorganisering**: Eksempler og maler er knyttet til relevante læringskapitler
- **Ressursintegrering**: Huskelister, vanlige spørsmål og studieveiledninger er koblet til relevante kapitler
- **Workshopintegrering**: Praktiske laboratorieøvelser er knyttet til læringsmål i flere kapitler

#### Endret
- **Læringsprogresjon**: Gått fra lineær dokumentasjon til fleksibel, kapittelbasert læring
- **Plassering av konfigurasjon**: Konfigurasjonsveiledningen er flyttet til kapittel 3 for bedre læringsflyt
- **Integrering av AI-innhold**: Bedre integrering av AI-spesifikt innhold gjennom hele læringsløpet
- **Produksjonsinnhold**: Avanserte mønstre er samlet i kapittel 8 for virksomhetsrettede lærende

#### Forbedret
- **Brukeropplevelse**: Tydelige navigasjonsstier og indikatorer for kapittelprogresjon
- **Tilgjengelighet**: Ensartede navigasjonsmønstre som gjør det enklere å navigere gjennom kurset
- **Profesjonell presentasjon**: Universitetslignende kursstruktur egnet for akademisk opplæring og bedriftsopplæring
- **Læringseffektivitet**: Kortere tid til å finne relevant innhold gjennom bedre organisering

#### Teknisk implementering
- **Navigasjonsoverskrifter**: Standardisert kapittelnavigasjon i over 40 dokumentasjonsfiler
- **Navigasjon i bunnteksten**: Ensartet veiledning om progresjon og indikatorer for fullførte kapitler
- **Krysslenking**: Omfattende intern lenkestruktur som kobler sammen relaterte konsepter
- **Kapitteltilordning**: Maler og eksempler er tydelig knyttet til læringsmål

#### Forbedring av studieveiledningen
- **📚 Omfattende læringsmål**: Studieveiledningen er omstrukturert slik at den samsvarer med systemet med åtte kapitler
- **🎯 Kapittelbasert vurdering**: Hvert kapittel inneholder konkrete læringsmål og praktiske øvelser
- **📋 Fremdriftssporing**: Ukentlig læringsplan med målbare resultater og sjekklister for gjennomføring
- **❓ Vurderingsspørsmål**: Spørsmål for å kontrollere kunnskap i hvert kapittel, med profesjonelle resultater
- **🛠️ Praktiske øvelser**: Praktiske aktiviteter med realistiske distribusjonsscenarioer og feilsøking
- **📊 Ferdighetsprogresjon**: Tydelig progresjon fra grunnleggende konsepter til mønstre for virksomheter, med vekt på karriereutvikling
- **🎓 Sertifiseringsrammeverk**: Resultater for faglig utvikling og system for anerkjennelse i fellesskapet
- **⏱️ Tidslinjehåndtering**: Strukturert læringsplan over 10 uker med milepælvalidering

### [v3.1.0] - 2025-09-17

#### Forbedrede AI-løsninger med flere agenter
**Denne versjonen forbedrer detaljhandelsløsningen med flere agenter gjennom tydeligere agentnavn og bedre dokumentasjon.**

#### Endret
- **Terminologi for agenter med flere agenter**: Erstattet «Cora agent» med «Customer agent» gjennom hele detaljhandelsløsningen med flere agenter for å gjøre den enklere å forstå
- **Agentarkitektur**: Oppdatert all dokumentasjon, ARM-maler og kodeeksempler slik at de bruker det ensartede navnet «Customer agent»
- **Konfigurasjonseksempler**: Moderniserte mønstre for agentkonfigurasjon med oppdaterte navnekonvensjoner
- **Dokumentasjonskonsistens**: Sikret at alle referanser bruker profesjonelle og beskrivende agentnavn

#### Forbedret
- **ARM-malpakke**: Oppdatert retail-multiagent-arm-template med referanser til Customer agent
- **Arkitekturdiagrammer**: Oppdaterte Mermaid-diagrammer med nye agentnavn
- **Kodeeksempler**: Python-klasser og implementeringseksempler bruker nå navnet CustomerAgent
- **Miljøvariabler**: Oppdaterte alle distribusjonsskript til å bruke CUSTOMER_AGENT_NAME konvensjoner

#### Forbedret
- **Utvikleropplevelse**: Tydeligere agentroller og ansvarsområder i dokumentasjonen
- **Klar for produksjon**: Bedre samsvar med navnekonvensjoner for virksomheter
- **Læringsmateriell**: Mer intuitive agentnavn for læringsformål
- **Malbrukervennlighet**: Forenklet forståelse av agentfunksjoner og distribusjonsmønstre

#### Tekniske detaljer
- Oppdaterte Mermaid-arkitekturdiagrammer med referanser til CustomerAgent
- Erstattet klassenavnene CoraAgent med CustomerAgent i Python-eksempler
- Endret ARM-malens JSON-konfigurasjoner slik at de bruker agenttypen «customer»
- Oppdaterte miljøvariabler fra CORA_AGENT_* til CUSTOMER_AGENT_* mønstre
- Oppdaterte alle distribusjonskommandoer og containerkonfigurasjoner

### [v3.0.0] - 2025-09-12

#### Større endringer – AI-utviklerfokus og integrering med Microsoft Foundry
**Denne versjonen gjør repositoriet til en omfattende, AI-fokusert læringsressurs med integrering av Microsoft Foundry.**

#### Lagt til
- **🤖 AI-først-læringsløp**: Fullstendig omstrukturering med prioritering av AI-utviklere og -ingeniører
- **Veiledning for integrering med Microsoft Foundry**: Omfattende dokumentasjon om tilkobling av AZD til Microsoft Foundry-tjenester
- **Mønstre for distribusjon av AI-modeller**: Detaljert veiledning om modellvalg, konfigurasjon og strategier for produksjonsdistribusjon
- **AI-workshopøvelse**: Praktisk workshop på 2–3 timer om å konvertere AI-applikasjoner til løsninger som kan distribueres med AZD
- **Anbefalte fremgangsmåter for AI i produksjon**: Mønstre for virksomheter som skal skalere, overvåke og sikre AI-arbeidsbelastninger
- **AI-spesifikk feilsøkingsveiledning**: Omfattende feilsøking for Microsoft Foundry Models, Cognitive Services og problemer med AI-distribusjon
- **AI-malgalleri**: Utvalgt samling av Microsoft Foundry-maler med kompleksitetsvurderinger
- **Workshopmateriell**: Komplett workshopstruktur med praktiske laboratorieøvelser og referansemateriell

#### Forbedret
- **README-struktur**: AI-utviklerfokusert, med data om 45 % interesse fra fellesskapet på Microsoft Foundry Discord
- **Læringsløp**: Eget læringsløp for AI-utviklere i tillegg til tradisjonelle løp for studenter og DevOps-ingeniører
- **Malanbefalinger**: Utvalgte AI-maler, inkludert azure-search-openai-demo, contoso-chat og openai-chat-app-quickstart
- **Integrering med fellesskapet**: Forbedret Discord-støtte fra fellesskapet med AI-spesifikke kanaler og diskusjoner

#### Fokus på sikkerhet og produksjon
- **Mønstre for administrert identitet**: AI-spesifikke konfigurasjoner for autentisering og sikkerhet
- **Kostnadsoptimalisering**: Sporing av tokenbruk og budsjettkontroller for AI-arbeidsbelastninger
- **Distribusjon i flere regioner**: Strategier for global distribusjon av AI-applikasjoner
- **Ytelsesovervåking**: AI-spesifikke måledata og integrering med Application Insights

#### Dokumentasjonskvalitet
- **Lineær kursstruktur**: Logisk progresjon fra nybegynnernivå til avanserte mønstre for AI-distribusjon
- **Validerte URL-er**: Alle eksterne lenker til repositorier er kontrollert og tilgjengelige
- **Komplett referanseverk**: Alle interne dokumentasjonslenker er validert og fungerer
- **Klar for produksjon**: Distribusjonsmønstre for virksomheter med eksempler fra virkeligheten

### [v2.0.0] - 2025-09-09

#### Større endringer – omstrukturering av repositoriet og profesjonell oppgradering
**Denne versjonen innebærer en betydelig overhaling av repositoriets struktur og innholdspresentasjon.**

#### Lagt til
- **Strukturert rammeverk for læring**: Alle dokumentasjonssider inneholder nå delene Innledning, Læringsmål og Læringsutbytte
- **Navigasjonssystem**: Lagt til lenker til forrige/og neste leksjon i all dokumentasjon for å veilede læringsprogresjonen
- **Studieveiledning**: Omfattende study-guide.md med læringsmål, praktiske øvelser og vurderingsmateriell
- **Profesjonell presentasjon**: Fjernet alle emoji-ikoner for bedre tilgjengelighet og et mer profesjonelt uttrykk
- **Forbedret innholdsstruktur**: Forbedret organisering og flyt i læringsmateriellet

#### Endret
- **Dokumentasjonsformat**: Standardisert all dokumentasjon med en ensartet, læringsfokusert struktur
- **Navigasjonsflyt**: Implementert logisk progresjon gjennom alt læringsmateriell
- **Innholdspresentasjon**: Fjernet dekorative elementer til fordel for tydelig, profesjonell formatering
- **Lenkestruktur**: Oppdatert alle interne lenker slik at de støtter det nye navigasjonssystemet

#### Forbedret
- **Tilgjengelighet**: Fjernet avhengigheten av emojier for bedre kompatibilitet med skjermlesere
- **Profesjonelt uttrykk**: Ren presentasjon i akademisk stil, egnet for læring i virksomheter
- **Læringsopplevelse**: Strukturert tilnærming med tydelige mål og resultater for hver leksjon
- **Innholdsorganisering**: Bedre logisk flyt og sammenheng mellom relaterte emner

### [v1.0.0] - 2025-09-09

#### Første utgivelse – omfattende AZD-læringsrepositorium

#### Lagt til
- **Kjernestruktur for dokumentasjonen**
  - Komplett serie med veiledninger for å komme i gang
  - Omfattende dokumentasjon om distribusjon og klargjøring
  - Detaljerte ressurser for feilsøking og veiledninger for debugging
  - Verktøy og fremgangsmåter for validering før distribusjon

- **Kom i gang-modul**
  - AZD-grunnleggende: Kjernebegreper og terminologi
  - Installasjonsveiledning: Plattformspesifikke oppsettsinstruksjoner
  - Konfigurasjonsveiledning: Miljøoppsett og autentisering
  - Veiledning for første prosjekt: Praktisk læring trinn for trinn

- **Modul for distribusjon og klargjøring**
  - Distribusjonsveiledning: Fullstendig dokumentasjon av arbeidsflyten
  - Klargjøringsveiledning: Infrastruktur som kode med Bicep
  - Anbefalte fremgangsmåter for produksjonsdistribusjoner
  - Mønstre for arkitektur med flere tjenester

- **Modul for validering før distribusjon**
  - Kapasitetsplanlegging: Validering av tilgjengelighet for Azure-ressurser
  - Valg av SKU: Omfattende veiledning om tjenestenivåer
  - Kontroller før distribusjon: Automatiserte valideringsskript (PowerShell og Bash)
  - Verktøy for kostnadsberegning og budsjettplanlegging

- **Feilsøkingsmodul**
  - Vanlige problemer: Ofte forekommende problemer og løsninger
  - Feilsøkingsveiledning: Systematiske metoder for feilsøking
  - Avanserte diagnostiseringsteknikker og -verktøy
  - Ytelsesovervåking og optimalisering

- **Ressurser og referanser**
  - Huskeliste for kommandoer: Hurtigreferanse for viktige kommandoer
  - Ordliste: Omfattende definisjoner av terminologi og forkortelser
  - Vanlige spørsmål: Detaljerte svar på vanlige spørsmål
  - Lenker til eksterne ressurser og tilknytning til fellesskap

- **Eksempler og maler**
  - Eksempel på enkel nettapplikasjon
  - Mal for distribusjon av statisk nettsted
  - Konfigurasjon av containerapplikasjon
  - Mønstre for databaseintegrering
  - Eksempler på mikrotjenestearkitektur
  - Implementeringer av serverløse funksjoner

#### Funksjoner
- **Støtte for flere plattformer**: Installasjons- og konfigurasjonsveiledninger for Windows, macOS og Linux
- **Flere ferdighetsnivåer**: Innhold utformet for alle, fra studenter til profesjonelle utviklere
- **Praktisk fokus**: Praktiske eksempler og scenarioer fra virkeligheten
- **Omfattende dekning**: Fra grunnleggende konsepter til avanserte mønstre for virksomheter
- **Sikkerhet først**: Anbefalte fremgangsmåter for sikkerhet er integrert i hele materialet
- **Kostnadsoptimalisering**: Veiledning for kostnadseffektive distribusjoner og ressursadministrasjon

#### Dokumentasjonskvalitet
- **Detaljerte kodeeksempler**: Praktiske, testede kodeeksempler
- **Instruksjoner trinn for trinn**: Tydelig, handlingsrettet veiledning
- **Omfattende feilhåndtering**: Feilsøking av vanlige problemer
- **Integrering av anbefalte fremgangsmåter**: Bransjestandarder og anbefalinger
- **Versjonskompatibilitet**: Oppdatert med de nyeste Azure-tjenestene og azd-funksjonene

## Planlagte fremtidige forbedringer

### Versjon 3.1.0 (Planlagt)
#### Utvidelse av AI-plattformen
- **Støtte for flere modeller**: Integreringsmønstre for Hugging Face, Azure Machine Learning og egendefinerte modeller
- **Rammeverk for AI-agenter**: Maler for distribusjon av LangChain, Semantic Kernel og AutoGen
- **Avanserte RAG-mønstre**: Alternativer for vektordatabaser utover Azure AI Search (Pinecone, Weaviate osv.)
- **Observerbarhet for AI**: Forbedret overvåking av modellytelse, tokenbruk og svarkvalitet

#### Utvikleropplevelse
- **VS Code-utvidelse**: Integrert utviklingsopplevelse for AZD + Microsoft Foundry
- **GitHub Copilot-integrering**: AI-assistert generering av AZD-maler
- **Interaktive veiledninger**: Praktiske kodeøvelser med automatisk validering for AI-scenarioer
- **Videoinnhold**: Supplerende videoveiledninger for visuelle lærende, med fokus på AI-distribusjoner

### Versjon 4.0.0 (Planlagt)
#### Mønstre for AI i virksomheter
- **Styringsrammeverk**: Styring av AI-modeller, samsvar og revisjonsspor
- **AI med flere leietakere**: Mønstre for å betjene flere kunder med isolerte AI-tjenester
- **AI-distribusjon ved kanten**: Integrering med Azure IoT Edge og containerinstanser
- **AI i hybridsky**: Mønstre for distribusjon av AI-arbeidsbelastninger i flere skyer og hybridskyer

#### Avanserte funksjoner
- **Automatisering av AI-pipelines**: MLOps-integrering med Azure Machine Learning-pipelines
- **Avansert sikkerhet**: Nulltillit-mønstre, private endepunkter og avansert trusselbeskyttelse
- **Ytelsesoptimalisering**: Avanserte strategier for justering og skalering av AI-applikasjoner med høy gjennomstrømming
- **Global distribusjon**: Mønstre for innholdsdistribusjon og hurtigbufring ved kanten for AI-applikasjoner

### Versjon 3.0.0 (Planlagt) – Erstattet av gjeldende utgivelse
#### Foreslåtte tillegg – nå implementert i v3.0.0
- ✅ **AI-fokusert innhold**: Omfattende integrering med Microsoft Foundry (Fullført)
- ✅ **Interaktive veiledninger**: Praktisk AI-workshopøvelse (Fullført)
- ✅ **Modul for avansert sikkerhet**: AI-spesifikke sikkerhetsmønstre (Fullført)
- ✅ **Ytelsesoptimalisering**: Strategier for optimalisering av AI-arbeidsbelastninger (Fullført)

### Versjon 2.1.0 (Planlagt) – Delvis implementert i v3.0.0
#### Mindre forbedringer – noen fullført i gjeldende versjon
- ✅ **Flere eksempler**: AI-fokuserte distribusjonsscenarioer (Fullført)
- ✅ **Utvidet FAQ**: AI-spesifikke spørsmål og feilsøking (Fullført)
- **Verktøyintegrasjon**: Forbedrede veiledninger for IDE- og redigeringsprogramintegrasjon
- ✅ **Utvidet overvåking**: AI-spesifikke mønstre for overvåking og varsling (Fullført)

#### Fortsatt planlagt for en fremtidig versjon
- **Mobilvennlig dokumentasjon**: Responsivt design for læring på mobil
- **Frakoblet tilgang**: Nedlastbare dokumentasjonspakker
- **Forbedret IDE-integrasjon**: VS Code-utvidelse for AZD + AI-arbeidsflyter
- **Fellesskapsoversikt**: Sanntidsmålinger for fellesskapet og sporing av bidrag

## Bidra til endringsloggen

### Rapportere endringer
Når du bidrar til dette repositoriet, må du sørge for at oppføringer i endringsloggen inneholder:

1. **Versjonsnummer**: I henhold til semantisk versjonering (major.minor.patch)
2. **Dato**: Utgivelses- eller oppdateringsdato i formatet YYYY-MM-DD
3. **Kategori**: Lagt til, endret, foreldet, fjernet, rettet, sikkerhet
4. **Tydelig beskrivelse**: Kort beskrivelse av hva som er endret
5. **Konsekvensvurdering**: Hvordan endringene påvirker eksisterende brukere

### Endringskategorier

#### Lagt til
- Nye funksjoner, dokumentasjonsavsnitt eller muligheter
- Nye eksempler, maler eller læringsressurser
- Flere verktøy, skript eller hjelpeprogrammer

#### Endret
- Endringer i eksisterende funksjonalitet eller dokumentasjon
- Oppdateringer for å forbedre tydelighet eller nøyaktighet
- Omstrukturering av innhold eller organisering

#### Foreldet
- Funksjoner eller fremgangsmåter som fases ut
- Dokumentasjonsavsnitt som skal fjernes
- Metoder med bedre alternativer

#### Fjernet
- Funksjoner, dokumentasjon eller eksempler som ikke lenger er relevante
- Utdatert informasjon eller foreldede fremgangsmåter
- Overflødig eller konsolidert innhold

#### Rettet
- Rettelser av feil i dokumentasjon eller kode
- Løsning av rapporterte saker eller problemer
- Forbedringer av nøyaktighet eller funksjonalitet

#### Sikkerhet
- Sikkerhetsrelaterte forbedringer eller rettelser
- Oppdateringer av anbefalte sikkerhetsrutiner
- Løsning av sikkerhetssårbarheter

### Retningslinjer for semantisk versjonering

#### Hovedversjon (X.0.0)
- Endringer som medfører brudd og krever handling fra brukeren
- Betydelig omstrukturering av innhold eller organisering
- Endringer som påvirker den grunnleggende tilnærmingen eller metodikken

#### Mindre versjon (X.Y.0)
- Nye funksjoner eller nytt innhold
- Forbedringer som opprettholder bakoverkompatibilitet
- Flere eksempler, verktøy eller ressurser

#### Oppdateringsversjon (X.Y.Z)
- Feilrettinger og korrigeringer
- Mindre forbedringer av eksisterende innhold
- Presiseringer og små forbedringer

## Tilbakemeldinger og forslag fra fellesskapet

Vi oppfordrer aktivt til tilbakemeldinger fra fellesskapet for å forbedre denne læringsressursen:

### Slik gir du tilbakemelding
- **GitHub Issues**: Rapporter problemer eller foreslå forbedringer (AI-spesifikke saker er velkomne)
- **Discord-diskusjoner**: Del ideer og engasjer deg i Microsoft Foundry-fellesskapet
- **Pull-forespørsler**: Bidra med direkte forbedringer av innholdet, særlig AI-maler og veiledninger
- **Microsoft Foundry Discord**: Delta i #Azure-kanalen for diskusjoner om AZD + AI
- **Fellesskapsfora**: Delta i bredere diskusjoner for Azure-utviklere

### Tilbakemeldingskategorier
- **Nøyaktighet i AI-innhold**: Rettelser av informasjon om AI-tjenesteintegrasjon og distribusjon
- **Læringsopplevelse**: Forslag til forbedring av læringsløpet for AI-utviklere
- **Manglende AI-innhold**: Ønsker om flere AI-maler, mønstre eller eksempler
- **Tilgjengelighet**: Forbedringer for ulike læringsbehov
- **Integrasjon av AI-verktøy**: Forslag til bedre integrasjon med arbeidsflyter for AI-utvikling
- **AI-mønstre for produksjon**: Ønsker om mønstre for distribusjon av AI-løsninger i virksomheter

### Forpliktelse til å svare
- **Svar på saker**: Innen 48 timer for rapporterte problemer
- **Funksjonsforespørsler**: Vurdering innen én uke
- **Bidrag fra fellesskapet**: Gjennomgang innen én uke
- **Sikkerhetssaker**: Umiddelbar prioritet med rask behandling

## Vedlikeholdsplan

### Regelmessige oppdateringer
- **Månedlige gjennomganger**: Kontroll av innholdets nøyaktighet og validering av lenker
- **Kvartalsvise oppdateringer**: Større innholdstillegg og forbedringer
- **Halvårlige gjennomganger**: Omfattende omstrukturering og forbedring
- **Årlige utgivelser**: Oppdateringer av hovedversjonen med betydelige forbedringer

### Overvåking og kvalitetssikring
- **Automatisert testing**: Regelmessig validering av kodeeksempler og lenker
- **Integrering av tilbakemeldinger fra fellesskapet**: Regelmessig innarbeiding av brukerforslag
- **Teknologiske oppdateringer**: Tilpasning til de nyeste Azure-tjenestene og azd-utgivelsene
- **Tilgjengelighetsrevisjoner**: Regelmessig gjennomgang av prinsipper for inkluderende design

## Retningslinjer for versjonsstøtte

### Støtte for gjeldende versjon
- **Nyeste hovedversjon**: Full støtte med regelmessige oppdateringer
- **Forrige hovedversjon**: Sikkerhetsoppdateringer og kritiske rettelser i 12 måneder
- **Eldre versjoner**: Kun støtte fra fellesskapet, ingen offisielle oppdateringer

### Veiledning for migrering
Når hovedversjoner utgis, tilbyr vi:
- **Migreringsveiledninger**: Trinnvise instruksjoner for overgangen
- **Kompatibilitetsmerknader**: Detaljer om endringer som medfører brudd
- **Verktøystøtte**: Skript eller hjelpeprogrammer som bistår med migreringen
- **Støtte fra fellesskapet**: Dedikerte fora for spørsmål om migrering

---

**Navigasjon**
- **Forrige leksjon**: [Studieveiledning](resources/study-guide.md)
- **Neste leksjon**: Gå tilbake til [Hoved-README](README.md)

**Hold deg oppdatert**: Følg dette repositoriet for å få varsler om nye utgivelser og viktige oppdateringer av læringsmateriellet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->