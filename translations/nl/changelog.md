# Wijzigingslogboek - AZD voor beginners

## Inleiding

Dit wijzigingslogboek documenteert alle noemenswaardige wijzigingen, updates en verbeteringen aan de repository AZD voor beginners. We volgen de principes van semantische versiebeheer en houden dit logboek bij om gebruikers inzicht te geven in wat er tussen versies is veranderd.

## Leerdoelen

Na het doornemen van dit wijzigingslogboek kun je:
- op de hoogte blijven van nieuwe functies en toegevoegde inhoud
- begrijpen welke verbeteringen zijn aangebracht in bestaande documentatie
- bugfixes en correcties volgen om de nauwkeurigheid te waarborgen
- de ontwikkeling van het lesmateriaal in de loop der tijd volgen

## Leerresultaten

Na het doornemen van de vermeldingen in het wijzigingslogboek kun je:
- nieuwe inhoud en leermiddelen herkennen
- begrijpen welke secties zijn bijgewerkt of verbeterd
- je leertraject plannen op basis van het meest actuele materiaal
- feedback en suggesties voor toekomstige verbeteringen bijdragen

## Versiegeschiedenis

### [Unreleased] - 2026-12-10

#### Voorbeeld: modernisering en verificatie
- De azd-versie vastgelegd **1.40.2**, de huidige lokale applicatieafhankelijkheden en het verschil tussen de huidige core-release en de minimale versie van de Foundry-bundel.
- De vier lokale applicaties gemoderniseerd en hun gedocumenteerde Azure-ondersteunde werking geverifieerd: Flask CRUD, gateway/productaanvragen en gecorreleerde telemetrie, SQL-persistentie met de juiste beheerde identiteit en wachtwoordloze chat met gespreksgeschiedenis.
- De versie van het retailmodel gecorrigeerd/SKU-standaardwaarden/en een synthetische, op Entra gebaseerde inferentiechecker toegevoegd met waarborgen voor voltooide reacties, exacte antwoorden, de vorm van embeddings, omleidingen en privéfouten. Elf retailregressies worden zonder Azure-referenties uitgevoerd in de documentatie-CI.
- De volledige Bookworm-dev-containerfeaturesimage gebouwd en problemen met Docker-features, de optionele installatie van Node-pakketten en de verpakking van Azure CLI gecorrigeerd.
- Tien externe repositories vastgezet en alle 20 componentresultaten gedocumenteerd: vier images, twee C# API-compilaties en vijf Java-modulebuild/testcontroles voltooid; negen onderdelen blijven geblokkeerd.

#### Documentatie en leertraject
- Gekoppeld aan het [validatieverslag van het voorbeeld](examples/VALIDATION.md) vanuit de cursus- en hoofdstukingangen, waarbij historische hoofdstukbeoordelingen gescheiden blijven van nieuw uitgevoerde voorbeeldcontroles.
- De [studiegids](resources/study-guide.md) en de snelle starters voor beginners bijgewerkt zodat ze het onderhouden Flask-voorbeeld gebruiken in plaats van gearchiveerde todo-sjablonen.
- Uitvoerbare lokale applicaties, retailplaatsaanduidingen, externe bronbuilds, modelinferentie en werk rond productiegereedheid van elkaar onderscheiden.
- Vijf afzonderlijke externe implementatieplannen, uitsluitend synthetische invoer, wachtwoordloze verificatie en expliciet eigenaarschap van opschoning gedocumenteerd.

#### Beperkingen en privacy
- Volledige retailinrichting in meerdere regio's blijft geblokkeerd door servicecapaciteit en een beperking aan de servicezijde voor inrichting. Succesvolle inventarisatie van/embeddinginferentie bewijst niet dat de volledige retailapplicatie werkt.
- Bij het standaard uitvoeren van de stap voor het aanmaken van de dev-container traden openbare TLS-fouten van PyPI op; het expliciete pad via een spiegelserver met gecontroleerde certificaten slaagde. De runtime van geprivilegieerde Docker-in-Docker en het interactief starten van Codespaces zijn niet getest.
- Externe buildcontroles gebruikten schone openbare broncode, waarbij alternatieve openbare pakkettransportmethoden expliciet zijn aangeduid; er zijn geen externe cloudimplementaties, privégegevens, opgeslagen API-sleutels of wachtwoorden gebruikt.
- Openbare gegevens laten privéaccount- en/resource-identificaties, eindpuntwaarden, omgevingsdumps, tokens, modeluitvoer en vectoren weg. Gearchiveerde verwijzingen en oudere vermeldingen in het wijzigingslogboek zijn historisch en geen actuele implementatieaanbevelingen.
- Afzonderlijk goedgekeurde retailopschoning is voltooid en de afwezigheid van de resourcegroep is expliciet geverifieerd. De toegewezen Foundry-groep voor chat is behouden en nog aanwezig; de oorspronkelijke tijdelijke groepen en de ongebruikte terugvalgroep zijn afwezig. Er is geen verwijdering opnieuw ingediend en er zijn geen niet-gerelateerde resources verwijderd of soft-deletegegevens gewist.

### [v3.25.0] - 2026-11-09

#### De Microsoft Foundry-extensie 1.0 is nu algemeen beschikbaar

De `microsoft.foundry` 1.0-bundel is **uitgebracht en algemeen beschikbaar**, zoals aangekondigd op [5 november 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). De cursus behandelt nu de uitgebrachte GA-workflow, niet een toekomstige release. Ga aan de slag met AZD **1.37.0 of hoger** en `azd ext install microsoft.foundry`.

#### Beschikbaar in deze cursusupdate
- De Engelstalige richtlijnen gebruiken de GA-bundel als standaardinstallatiepad en leggen de zeven onafhankelijk geversioneerde core-extensies uit.
- Een [doorloop van een gehoste agent](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) behandelt het upstream-voorbeeld van de Python Agent Framework Responses API, de huidige versie van uv, Python 3.13+, een nieuwe/of bestaande projectselectie, hergebruik van modellen en beoordeling van `azure.yaml`.
- De workflow van lokaal naar cloud omvat testen met Agent Inspector, kosten van modelaanroepen via Azure, builds van externe code, aanroepen van de implementatie, cloudtracering, implementatievoorbeelden, logboeken en diagnostiek.
- Afzonderlijke richtlijnen voor evaluatie behandelen het genereren en beoordelen van datasets/rubrieken, het configureren van een benoemde evaluatie, het registreren van assets en het bekijken van resultaten. Oudere instructies voor evaluatie/en optimalisatie blijven migratiegeschiedenis en vormen niet de huidige releasebasislijn.
- Foundry-CI/CD-richtlijnen behandelen de installatie van extensies op runners, geverifieerde implementatie, toegang tot evaluatie-assets/en een expliciete kwaliteitsdrempel.
- De richtlijnen voor opschoning maken onderscheid tussen nieuw aangemaakte en hergebruikte Foundry-projecten. De workshop verwijst naar de afzonderlijke GA-oefening zonder de specifieke tests van het voorbeeld te vervangen.
- De cursusnavigatie, leerdoelen, installatievereisten, spiekbrief, FAQ en studiegids zijn afgestemd op de GA-workflow. Gegenereerde vertalingen worden niet handmatig bewerkt.

#### Omvang van de beoordeling
- Gebaseerd op de GA-aankondiging, gekoppelde Microsoft Learn-richtlijnen en de upstream-voorbeeldconfiguratie. Er zijn geen live Azure-resources ingericht, implementaties uitgevoerd, modellen aangeroepen of evaluaties uitgevoerd.
- GA van de bundel betekent niet dat elke optionele functie, afzonderlijke extensie of SDK GA is, en vormt geen certificering dat de voorbeelden geschikt zijn voor productie.

### [v3.24.0]- 2026-11-04

#### Opgelost
- De Engelse cursusnavigatie, paden naar verplaatste pagina's, ontbrekende ankers en verouderde externe verwijzingen hersteld, waaronder de link in hoofdstuk 2 naar de productiegids voor AI.
- De actuele richtlijnen vergeleken met de gepubliceerde AZD 1.37.2, agents 1.0.0-beta.23 en evaluations 1.0.0-beta.2. De afzonderlijke `azd ai eval` workflow- en migratie van optimalisatieconfiguratie gedocumenteerd.
- Niet-ondersteunde CLI-vlaggen, verificatiegrenzen, richtlijnen voor geheimen in platte tekst in omgevings/variabelen, infrastructuurupdates, modelconfiguratie en destructieve herstelvoorbeelden gecorrigeerd.
- De workshop bijgewerkt op basis van het actuele AI Agents-voorbeeld, met onder meer daadwerkelijke hooks, configuratie-invoer, evaluatietests, toegangspunten voor red teaming en waarneembaarheid.
- Beweringen over voorbeeldimplementaties gecorrigeerd en bijbehorende applicatie- en/infrastructuur/configuratieproblemen hersteld. Materiaal over de retailarchitectuur wordt expliciet onderscheiden van een volledig werkende applicatie.
- De CodeQL-taalmatrix hersteld, de ondersteunde Node.js 24 geselecteerd voor de dev-container en setupvalidators aangepast zodat mislukte versieopdrachten worden gemeld.

#### Toegevoegd
- Een alleen-Engelstalige, offline link/ankerchecker, regressietests en een documentatieworkflow die de workshop ook in strikte modus bouwt. Gegenereerde vertalingen en vertaalde afbeeldingen zijn uitgesloten.

#### Validatieomvang
- Controles van de broncode, syntaxis, configuratie, lokaal gedrag en netwerkkoppelingen bewijzen niet dat Azure live kan worden geïmplementeerd, noch dat quota, RBAC, regionale modelbeschikbaarheid, facturering, beveiligingsnaleving of productiegereedheid zijn gewaarborgd.
- Oudere vermeldingen hieronder zijn historische gegevens en geen actuele instructies voor opdrachten of releases.

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1-update: versieactualisering
**Deze versie valideert de cursus opnieuw aan de hand van `azd` `1.27.1` (de nieuwste stabiele release van juli 2026) en de huidige preview van de AI-agentextensie `azure.ai.agents` `1.0.0-beta.5`, zodat elke banner met de tekst "gevalideerd aan de hand van" weer actueel is na de releases 1.26.0, 1.27.0 en 1.27.1.**

#### Gewijzigd
- **✅ Validatiebasislijn bijgewerkt** van `azd 1.25.6` (juni 2026) naar `azd 1.27.1` (juli 2026) in de hoofd-README, alle hoofdstuk-README's, de les over de dev-container in hoofdstuk 1 (inclusief voorbeelden met vastgezette versies), de les over aangepaste sjablonen in hoofdstuk 4, de les over multi-agent in hoofdstuk 5 en de workshopdocumentatie
- **🤖 Basislijn van hoofdstuk 2 bijgewerkt** van `azd 1.23.12` (maart 2026) naar `azd 1.27.1` in `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`, en `microsoft-foundry-integration.md`datums van validatienotities bijgewerkt naar 2026-07-13
- **🧩 AI-agentextensie bijgewerkt** van `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` naar de huidige `1.0.0-beta.5` release in de README van hoofdstuk 2 en `agents.md`
- **🧪 Validatievoorbeeld van de workshop** (`azd version` uitvoer) bijgewerkt naar `1.27.1`

#### Opmerkingen over relevante azd-releases (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Ondersteuning voor Go in Azure Functions op Flex Consumption, `azd config sub-filter` filters voor abonnementen per tenant, zelfstandige extensiebundels (`azd x pack --bundle`), en `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Azure AI Foundry-projecten modelleren/agents rechtstreeks in `azure.yaml` (zonder Bicep/zonder Terraform initialiseren), ondersteuning voor containerimplementatie in App Service (`host: appservice` + `language: docker`), rechtstreeks `-s/--source` voor `azd extension` opdrachten, en `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` vlag voor `azd extension install`, verouderde modellen standaard uitgesloten van de catalogus/quota-prompts, en diverse bugfixes

#### Bijgewerkte bestanden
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

#### Aanvulling voor beginners #2: Sjablonen maken, dev-containers, Pulumi, Azure DevOps, service-principals en meer
**Deze versie vult de resterende hiaten op gemiddeld niveau aan die naar voren kwamen in de azd-coverage-analyse: hoe je je eigen sjabloon maakt en publiceert, reproduceerbare dev-container- en/Codespaces-omgevingen, de Pulumi-infrastructuurprovider, een Azure DevOps CI/CD-doorloop, verificatie met een service-principal, richtlijnen voor hostselectie (AKS/Spring Apps), `azd restore`/`azd package` uitleg, foutafhandeling voor hooks en werkwijzen voor gedeelde omgevingen binnen teams/gedeelde omgevingen.**

#### Toegevoegd
- **🧱 Nieuwe les in hoofdstuk 4** `docs/chapter-04-infrastructure/custom-templates.md` — je eigen azd-sjabloon maken: vereiste structuur (`azure.yaml`, `infra/`, `src/`), de `metadata.template` field, infrastructuur parametriseren met het `uniqueString()` resourcetoken en de `azd-env-name` tag, lokaal testen met `azd init --template <local-path>`, publiceren naar GitHub en indienen bij de Awesome AZD-galerie
- **📦 Nieuwe les in hoofdstuk 1** `docs/chapter-01-foundation/dev-containers.md` — reproduceerbare azd-omgevingen met Dev Containers en GitHub Codespaces: een minimale `.devcontainer/devcontainer.json` met de officiële `ghcr.io/azure/azure-dev/azd` feature, taalspecifieke features, `docker-in-docker` voor containerhosts en `azd auth login --use-device-code` voor aanmelden op afstand
- **🧩 Pulumi met azd** sectie in `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, mappenstructuur van Pulumi, stacks gekoppeld aan azd-omgevingen, vereiste outputs/tagging en dezelfde `azd up` / `azd down` workflow
- **🎯 Richtlijnen voor hostselectie** in `docs/chapter-04-infrastructure/provisioning.md` — een beginnersvriendelijke vergelijking van `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`en `springapp`, met richtlijnen voor wanneer je AKS of Azure Spring Apps kiest
- **🛠️ Doorloop van Azure DevOps CI/CD** in `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, serviceverbinding met federatie van workloadidentiteit (OIDC), de gegenereerde `azure-dev.yml`en configuratie van variabele groepen
- **🔑 Service-principals (patroon 4)** toegevoegd aan `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, niet-interactieve `azd auth login` met een clientgeheim versus gefedereerde/OIDC-referenties, wanneer je die gebruikt en hoe je referenties veilig opslaat
- **🪝 Foutafhandeling voor hooks** subsectie in `docs/chapter-04-infrastructure/deployment-guide.md` — exitcodes en `set -e`, `continueOnError`, hooks afzonderlijk testen met `azd hooks run`, OS-specifieke shells en `--debug`
- **👥 Team / gedeelde omgevingen** sectie in `docs/chapter-03-configuration/configuration.md` — wat er in `.azure/`staat, wat je aan gitignore toevoegt, omgevingen per ontwikkelaar, `azd env list`/`select`en omgevingswaarden beschikbaar maken in CI/CD
- **🧰 `azd restore` en uitgebreidere `azd package`** toelichtingen in `resources/cheat-sheet.md` — waarmee afhankelijkheden worden hersteld en een implementeerbaar artefact wordt gebouwd zonder dit te implementeren

#### Gewijzigd
- **🧭 de lessentabel van hoofdstuk 4** bijgewerkt met de nieuwe les "Je eigen template maken" (les 3)
- **🧭 de lessentabel van hoofdstuk 1** bijgewerkt met de nieuwe les "Dev Containers en Codespaces" (les 5); navigatievoetteksten zijn nu gekoppeld tussen `bring-your-own-app.md` en `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Beginners vullen hiaten op: praktische les over multi-agent, "Neem je eigen app mee", Terraform en een CI/CD-stapsgewijze uitleg
**Deze versie vult de grootste hiaten in een complete beginnersgids op door twee nieuwe praktijklessen toe te voegen (een implementeerbare uitleg over meerdere agents en azd toevoegen aan een bestaande app), een beginnersvriendelijke introductie tot hooks, een sectie over Terraform met azd, een stapsgewijze uitleg van een GitHub Actions-pipeline, uitleg over de nieuwe preview-extensies en een expliciete checklist om de implementatie te verifiëren.**

#### Toegevoegd
- **🤝 Nieuwe les in hoofdstuk 5** `docs/chapter-05-multi-agent/multi-agent-basics.md` — een volledig praktische, implementeerbare uitleg over twee agents (orchestrator + specialisten) met een echte template (`contoso-creative-writer`), waarin wordt besproken wanneer je multi-agent gebruikt, de `azd up` workflow, inzicht in de geïmplementeerde resources, tracing tussen agents, aanpassingen en opschonen
- **📦 Nieuwe les in hoofdstuk 1** `docs/chapter-01-foundation/bring-your-own-app.md` — hoe je azd toevoegt aan een bestaand project met `azd init` ("code in de huidige map gebruiken"), inzicht in `azure.yaml` en `infra/`, `azd infra generate`, detectie van de host en implementatie met `azd up`
- **🌐 Terraform met azd** sectie toegevoegd aan `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` configuratie, `.tf` mapstructuur, vereiste `AZURE_*` outputs en `azd-env-name` tagging, en dezelfde `azd up` / `azd down` workflow (vult het hiaat op waarbij Terraform-ondersteuning werd genoemd, maar alleen Bicep werd getoond)
- **⚙Stapsgewijze uitleg van GitHub Actions** in `docs/chapter-08-production/production-ai-practices.md` — van GitHub-repository tot geautomatiseerde implementaties: `azd pipeline config`, gefedereerde OIDC-referenties (geen opgeslagen geheimen), de gegenereerde `azure-dev.yml`, en uitleg over geheimen versus variabelen
- **🪝 Beginnersintroductie "Nieuw met hooks?"** in `docs/chapter-04-infrastructure/deployment-guide.md` — wat een hook is, een tabel met hookfasen, een minimale eerste hook en hooks handmatig uitvoeren met `azd hooks run`
- **✅ "Checklist "Je implementatie verifiëren"** toegevoegd aan stap 5 van `docs/chapter-01-foundation/first-project.md` — rooktest, controle van het health-endpoint en expliciete succescriteria
- **🧩 Uitleg over nieuwe preview-extensies** `azure.ai.skills` en `azure.ai.connections` (wat ze zijn en wanneer je ze kunt gebruiken) in `docs/chapter-08-production/production-ai-practices.md`

#### Gewijzigd
- **🧭 de lessentabel van hoofdstuk 5** gecorrigeerd: `multi-agent-basics.md` is nu les 1 (de enige volledig praktische les), met een eerlijke aanduiding dat les 2 in hoofdstuk 6 staat en dat het Retail-scenario een architectuurblauwdruk is, geen template met één opdracht
- **🧭 de lessentabel van hoofdstuk 1** bevat nu ook de nieuwe les "Neem je eigen app mee" (les 4)
- **🔗 Navigatievoetteksten** bijgewerkt: `first-project.md` verwijst nu door naar `bring-your-own-app.md`

#### Opgelost
- **🧱 Het hiaat rond de genoemde maar ontbrekende Terraform-informatie opgevuld** — de cursus verwees eerder naar Terraform-ondersteuning zonder dit toe te lichten
- **🔀 Misleidende kruisverwijzingen in hoofdstuk 5 gecorrigeerd** die ten onrechte suggereerden dat er een volledige multi-agentimplementatie was, terwijl er alleen een architectuurblauwdruk bestond

#### Bijgewerkte bestanden
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(nieuw)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(nieuw)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### AZD 1.25.6 vernieuwd, volledige opdrachten voor de agentlevenscyclus en Aspire-rebranding
**Deze versie valideert de cursus opnieuw aan de hand van `azd` `1.25.6` (juni 2026) en de `azure.ai.agents` `0.1.40-preview` extensie, en breidt de AI-begeleiding uit van "een agent genereren" naar de volledige levenscyclus van een agent (testen → evalueren → optimaliseren → inspecteren → verwijderen), licht de nieuwe `azure.ai.skills` en `azure.ai.connections` preview-extensies uit en vermeldt de productrebranding van ".NET Aspire" naar "Aspire".**

#### Toegevoegd
- **🔁 Volledige aandacht voor de levenscyclus van agents** voor beginners en AI-engineers in de documentatie:
  - `docs/chapter-01-foundation/azd-basics.md` — tabel met de levenscyclus (genereren → testen → meten → verbeteren → inspecteren → opruimen) toegevoegd aan de sectie Extensies en AI-opdrachten
  - `docs/chapter-08-production/production-ai-practices.md` — Nieuwe sectie "De levenscyclus van agents beheren" met uitleg over `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, en `delete --force`
  - `resources/cheat-sheet.md` — AI-agentopdrachten uitgebreid met `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, en `delete --force`
- **🧩 Nieuwe preview-extensies** gedocumenteerd: `azure.ai.skills` (herbruikbare agentskills) en `azure.ai.connections` (Foundry-verbindingen) toegevoegd aan de extensietabel en spiekbrief
- **⏱Richtlijnen voor responstijden** — `azd ai agent invoke` voorbeelden vermelden nu dat de totale latentie en de tijd tot de eerste byte worden weergegeven
- **📌 Versiebanner** in de hoofd-README die cursisten verwijst naar `azd version` en `azd upgrade`

#### Gewijzigd
- **✅ Validatiebasis bijgewerkt** van `azd 1.23.12` (maart 2026) naar `azd 1.25.6` (juni 2026) in alle README's van hoofdstukken en de workshopdocumentatie
- **🤖 Opmerking over extensies in hoofdstuk 2** bijgewerkt van `azure.ai.agents` `0.1.18-preview` naar `0.1.40-preview`
- **🧪 Uitvoer van het validatievoorbeeld van de workshop** (`azd version` uitvoer) bijgewerkt om `1.25.6`
- **🧭 README "Wat is er nieuw in azd?""** bijgewerkt met aandacht voor de volledige levenscyclus van agents, nieuwe AI-extensies en recente gebruiksvriendelijkheidsverbeteringen (`azd init` idempotentie, `azd auth login` verwijderen van verouderde tokens, `azd tool` prompt bij de eerste uitvoering)
- **📖 agents.md van hoofdstuk 2 (optie 4)** verwijst cursisten nu naar de opdrachten voor de levenscyclus na implementatie, in plaats van te stoppen bij `azd up`

#### Opgelost
- **🏷Productnaamgeving** — opmerking over de Aspire-rebranding toegevoegd (".NET Aspire" heet nu gewoon "Aspire"); de ondersteuning van Aspire door azd is ongewijzigd
- **🔎 Validatie van actuele releases** bevestigd aan de hand van de releasefeed van Azure Developer CLI: stabiele CLI `1.25.6` (2026-06-12) en `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### Bijgewerkte bestanden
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

#### Verduidelijking voor beginners, validatie van de installatie en laatste opschoning van AZD-opdrachten
**Deze versie bouwt voort op de AZD 1.23-validatieronde met een documentatieronde gericht op beginners: de authenticatierichtlijnen met AZD als uitgangspunt zijn verduidelijkt, scripts voor lokale installatievalidatie zijn toegevoegd, belangrijke opdrachten zijn gecontroleerd aan de hand van de actuele AZD CLI en de laatste verouderde verwijzingen naar opdrachten uit de Engelse bron buiten het wijzigingslog zijn verwijderd.**

#### Toegevoegd
- **🧪 Scripts voor validatie van de installatie voor beginners** met `validate-setup.ps1` en `validate-setup.sh` zodat cursisten kunnen controleren of de benodigde tools aanwezig zijn voordat ze aan hoofdstuk 1 beginnen
- **✅ Validatiestappen voor de installatie vooraf** in de hoofd-README en de README van hoofdstuk 1, zodat ontbrekende vereisten worden ontdekt voordat `azd up`

#### Gewijzigd
- **🔐 Authenticatierichtlijnen voor beginners** gaan nu consequent uit van `azd auth login` als de primaire methode voor AZD-workflows, waarbij `az login` als optioneel wordt vermeld, tenzij Azure CLI-opdrachten rechtstreeks worden gebruikt
- **📚 Introductiestroom van hoofdstuk 1** verwijst cursisten nu naar het controleren van hun lokale installatie voordat ze met installatie-, authenticatie- en eerste implementatiestappen beginnen
- **🛠Berichten van de validator** maken nu duidelijk onderscheid tussen verplichte vereisten en optionele waarschuwingen over Azure CLI voor het beginnerspad dat alleen AZD gebruikt
- **📖 Documentatie over configuratie, probleemoplossing en voorbeelden** maakt nu onderscheid tussen vereiste AZD-authenticatie en optionele aanmelding bij Azure CLI, waar beide eerder zonder context werden vermeld

#### Opgelost
- **📋 Resterende verwijzingen naar opdrachten uit de Engelse bron** bijgewerkt naar de actuele AZD-vormen, waaronder `azd config show` in de spiekbrief en `azd monitor --overview` waar uitleg over het overzicht in Azure Portal was bedoeld
- **🧭 Beweringen voor beginners in hoofdstuk 1** afgezwakt om geen gegarandeerd foutloos gedrag of terugdraaien voor alle templates en Azure-resources te beloven
- **🔎 Validatie met de actuele CLI** bevestigde de huidige ondersteuning voor `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, en `azd down --force --purge`

#### Bijgewerkte bestanden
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

#### AZD 1.23.12-validatie, uitgebreidere workshopomgevingen en vernieuwing van AI-modellen
**Deze versie voert een validatieronde van de documentatie uit aan de hand van `azd` `1.23.12`, werkt verouderde voorbeelden van AZD-opdrachten bij, vernieuwt de richtlijnen voor AI-modellen op basis van de actuele standaardinstellingen en breidt de workshopinstructies uit: naast GitHub Codespaces ondersteunen ze nu ook dev containers en lokale clones.**

#### Toegevoegd
- **✅ Validatieopmerkingen in de kernhoofdstukken en workshopdocumentatie** om de geteste AZD-basisversie duidelijk te maken voor cursisten met nieuwere of oudere CLI-builds
- **⏱Richtlijnen voor implementatietime-outs** voor langlopende implementaties van AI-apps met `azd deploy --timeout 1800`
- **🔎 Stappen voor inspectie van extensies** met `azd extension show azure.ai.agents` in documentatie over AI-workflows
- **🌐 Uitgebreidere richtlijnen voor workshopomgevingen** voor GitHub Codespaces, dev containers en lokale clones met MkDocs

#### Gewijzigd
- **📚 README's met introducties van hoofdstukken** vermelden nu consequent dat is gevalideerd met `azd 1.23.12` in de secties over de basis, configuratie, infrastructuur, multi-agent, voorbereiding op implementatie, probleemoplossing en productie
- **🛠Verwijzingen naar AZD-opdrachten** in de documentatie bijgewerkt naar de actuele vormen:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` of `azd env get-value(s)` afhankelijk van de context
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` waar een overzicht van Application Insights bedoeld is
- **🧪 Voorbeelden voor preview-inrichting** vereenvoudigd naar actueel ondersteund gebruik, zoals `azd provision --preview` en `azd provision --preview -e production`
- **🧭 Workshopverloop** bijgewerkt zodat cursisten de labs kunnen uitvoeren in Codespaces, een dev container of een lokale clone, in plaats van ervan uit te gaan dat alleen Codespaces wordt gebruikt
- **🔐 Authenticatierichtlijnen** geven nu de voorkeur aan `azd auth login` voor AZD-workflows, waarbij `az login` als optioneel wordt aangemerkt wanneer Azure CLI-opdrachten rechtstreeks worden gebruikt

#### Opgelost
- **🪟 Installatieopdrachten voor Windows** genormaliseerd naar de actuele `winget` notatie van pakketnamen in de installatiehandleiding
- **🐧 Installatierichtlijnen voor Linux** gecorrigeerd zodat niet-ondersteunde distributiespecifieke `azd` instructies voor pakketbeheerders worden vermeden en waar passend naar releasebestanden wordt verwezen
- **📦 voorbeelden van AI-modellen** vernieuwd van oudere standaardwaarden zoals `gpt-35-turbo` en `text-embedding-ada-002` naar actuele voorbeelden zoals `gpt-4.1-mini`, `gpt-4.1`, en `text-embedding-3-large`
- **📋 snippets voor implementatie en diagnostiek** gecorrigeerd zodat ze actuele omgevings- en statusopdrachten gebruiken in logboeken, scripts en probleemoplossingsstappen
- **⚙GitHub Actions-richtlijnen** bijgewerkt van `Azure/setup-azd@v1.0.0` naar `Azure/setup-azd@v2`
- **🤖 MCP/Copilot-toestemmingsrichtlijnen** bijgewerkt van `azd mcp consent` naar `azd copilot consent list`

#### Verbeterd
- **🧠 richtlijnen voor het AI-hoofdstuk** leggen nu beter previewgevoelig `azd ai` gedrag, tenantgebonden aanmelding, actueel gebruik van extensies en bijgewerkte aanbevelingen voor modelimplementatie uit
- **🧪 Workshopinstructies** gebruiken nu realistischere versievoorbeelden en duidelijkere taal voor omgevingsinstellingen in praktische labs
- **📈 Productie- en probleemoplossingsdocumentatie** sluiten nu beter aan op actuele voorbeelden voor monitoring, terugvalmodellen en kostenniveaus

#### Bijgewerkte bestanden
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

#### AZD AI CLI-opdrachten, inhoudsvalidatie en uitbreiding van sjablonen
**Deze versie voegt `azd ai`, `azd extension`, en `azd mcp` opdrachtdekking toe in alle AI-gerelateerde hoofdstukken, repareert verbroken koppelingen en verouderde code in agents.md, werkt het spiekbriefje bij en vernieuwt de sectie Example Templates met gevalideerde beschrijvingen en nieuwe Azure AI AZD-sjablonen.**

#### Toegevoegd
- **🤖 AZD AI CLI-dekking** in 7 bestanden (voorheen alleen in hoofdstuk 8):
  - `docs/chapter-01-foundation/azd-basics.md` — Nieuwe sectie "Extensies en AI-opdrachten" met uitleg over `azd extension`, `azd ai agent init`, en `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — Optie 4: `azd ai agent init` met vergelijkingstabel (sjabloon- versus manifestbenadering)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — Subsecties "AZD-extensies voor Foundry" en "Implementatie op basis van agents"
  - `docs/chapter-05-multi-agent/README.md` — Quick Start toont nu implementatieroutes op basis van zowel sjablonen als manifesten
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — De sectie Deploy bevat nu ook de `azd ai agent init` optie
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — Subsectie "AZD AI-extensieopdrachten voor diagnostiek"
  - `resources/cheat-sheet.md` — Nieuwe sectie "AI- en extensieopdrachten" met `azd extension`, `azd ai agent init`, `azd mcp`, en `azd infra generate`
- **📦 Nieuwe AZD AI-voorbeeldsjablonen** in `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — .NET RAG-chat met Blazor WebAssembly, Semantic Kernel en ondersteuning voor spraakchat
  - **azure-search-openai-demo-java** — Java RAG-chat met Langchain4J en ACA/implementatieopties voor AKS
  - **contoso-creative-writer** — Creatieve schrijfapp met meerdere agents, Azure AI Agent Service, Bing Grounding en Prompty
  - **serverless-chat-langchainjs** — Serverless RAG met Azure Functions + LangChain.js + Cosmos DB en ondersteuning voor lokale ontwikkeling met Ollama
  - **chat-with-your-data-solution-accelerator** — Enterprise RAG-versneller met beheerportal, Teams-integratie en PostgreSQL/opties voor Cosmos DB
  - **azure-ai-travel-agents** — Referentie-app voor orkestratie van MCP met meerdere agents en servers in .NET, Python, Java en TypeScript
  - **azd-ai-starter** — Minimale Bicep-startsjabloon voor Azure AI-infrastructuur
  - **🔗 Koppeling naar de Awesome AZD AI Gallery** — Verwijzing naar de [awesome-azd AI-galerij](https://azure.github.io/awesome-azd/?tags=ai) (meer dan 80 sjablonen)

#### Opgelost
- **🔗 navigatie in agents.md**: Vorige/De koppelingen Volgende komen nu overeen met de lesvolgorde in de README van hoofdstuk 2 (Microsoft Foundry-integratie → Agents → AI-modelimplementatie)
- **🔗 verbroken koppelingen in agents.md**: `production-ai-practices.md` gecorrigeerd naar `../chapter-08-production/production-ai-practices.md` (3 gevallen)
- **📦 verouderde code in agents.md**: Vervangen `opencensus` door `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 ongeldige API in agents.md**: Verplaatst `max_tokens` van `create_agent()` naar `create_run()` als `max_completion_tokens`
- **🔢 tokens tellen in agents.md**: Vervangen van de ruwe `len//4` schatting door `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: Services gecorrigeerd van "Cognitive Search + App Service" naar "Azure AI Search + Azure Container Apps" (standaardhost gewijzigd in oktober 2024)
- **contoso-chat**: Beschrijving bijgewerkt met verwijzing naar Azure AI Foundry + Prompty, overeenkomstig de daadwerkelijke titel en technologische stack van de repository

#### Verwijderd
- **ai-document-processing**: Niet-functionele sjabloonverwijzing verwijderd (repository is niet openbaar toegankelijk als AZD-sjabloon)

#### Verbeterd
- **📝 oefeningen in agents.md**: Oefening 1 toont nu de verwachte uitvoer en een `azd monitor` stap; Oefening 2 bevat de volledige `FunctionTool` registratiecode; Oefening 3 vervangt vage richtlijnen door concrete `prepdocs.py` opdrachten
- **📚 bronnen in agents.md**: Documentatiekoppelingen bijgewerkt naar actuele documentatie en Quick Start voor Azure AI Agent Service
- **📋 tabel Volgende stappen in agents.md**: Koppeling naar AI Workshop Lab toegevoegd voor volledige dekking van het hoofdstuk

#### Bijgewerkte bestanden
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### Verbeterde cursusnavigatie
**Deze versie verbetert de navigatie tussen hoofdstukken in README.md met een uitgebreidere tabelindeling.**

#### Gewijzigd
- **Cursusoverzichtstabel**: Uitgebreid met directe leskoppelingen, geschatte duur en complexiteitsbeoordelingen
- **Mappen opgeschoond**: Overbodige oude mappen verwijderd (implementatie/, aan de slag/, vóór implementatie/, probleemoplossing/)
- **Koppelingen gevalideerd**: Alle meer dan 21 interne koppelingen in de tabel Cursusoverzicht zijn gecontroleerd

### [v3.16.0] - 2026-02-05

#### Productnamen bijgewerkt
**Deze versie werkt productverwijzingen bij naar de actuele Microsoft-merkbenamingen.**

#### Gewijzigd
- **Microsoft Foundry → Microsoft Foundry**: Alle verwijzingen bijgewerkt in bestanden die geen vertalingen zijn
- **Azure AI Agent Service → Foundry Agents**: Servicenaam bijgewerkt volgens de huidige merkbenaming

#### Bijgewerkte bestanden
- `README.md` - Hoofdpagina van de cursus
- `changelog.md` - Versiegeschiedenis
- `course-outline.md` - Cursusstructuur
- `docs/chapter-02-ai-development/agents.md` - Handleiding voor AI-agents
- `examples/README.md` - Documentatie bij voorbeelden
- `workshop/README.md` - Startpagina van de workshop
- `workshop/docs/index.md` - Workshopindex
- `workshop/docs/instructions/*.md` - Alle workshopinstructiebestanden

---

### [v3.15.0] - 2026-02-05

#### Grote herstructurering van de repository: mapnamen op basis van hoofdstukken
**Deze versie herstructureert de documentatie in speciale hoofdstukmappen voor duidelijkere navigatie.**

#### Mappen hernoemd
Oude mappen zijn vervangen door mappen met hoofdstuknummers:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Nieuw toegevoegd: `docs/chapter-05-multi-agent/`

#### Bestanden verplaatst
| Bestand | Van | Naar |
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
| Alle bestanden vóór implementatie | pre-deployment/ | chapter-06-pre-deployment/ |
| Alle bestanden voor probleemoplossing | troubleshooting/ | chapter-07-troubleshooting/ |

#### Toegevoegd
- **📚 README-bestanden voor hoofdstukken**: README.md aangemaakt in elke hoofdstukmap met:
  - Leerdoelen en duur
  - Lessentabel met beschrijvingen
  - Quick Start-opdrachten
  - Navigatie naar andere hoofdstukken

#### Gewijzigd
- **🔗 Alle interne koppelingen bijgewerkt**: Meer dan 78 paden bijgewerkt in alle documentatiebestanden
- **🗺Hoofd-README.md**: Cursusoverzicht bijgewerkt met de nieuwe hoofdstukstructuur
- **📝 voorbeelden/README.md**: Kruisverwijzingen naar hoofdstukmappen bijgewerkt

#### Verwijderd
- Oude mappenstructuur (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### Herstructurering van de repository: navigatie per hoofdstuk
**Deze versie voegde README-bestanden voor hoofdstuknavigatie toe (vervangen door v3.15.0).**

---

### [v3.13.0] - 2026-02-05

#### Nieuwe handleiding voor AI-agents
**Deze versie voegt een uitgebreide handleiding toe voor het implementeren van AI-agents met Azure Developer CLI.**

#### Toegevoegd
- **🤖 docs/microsoft-foundry/agents.md**: Uitgebreide handleiding over:
  - Wat AI-agents zijn en hoe ze verschillen van chatbots
  - Drie agentsjablonen voor een snelle start (Foundry Agents, Prompty, RAG)
  - Patronen voor agentarchitectuur (één agent, RAG, meerdere agents)
  - Configuratie en aanpassing van tools
  - Monitoring en metriekregistratie
  - Kostenoverwegingen en optimalisatie
  - Veelvoorkomende scenario's voor probleemoplossing
  - Drie praktische oefeningen met succescriteria

#### Inhoudsstructuur
- **Inleiding**: Agentconcepten voor beginners
- **Quick Start**: Agents implementeren met `azd init --template get-started-with-ai-agents`
- **Architectuurpatronen**: Visuele diagrammen van agentpatronen
- **Configuratie**: Tools instellen en omgevingsvariabelen configureren
- **Monitoring**: Integratie met Application Insights
- **Oefeningen**: Praktisch leren in stappen (elk 20–45 minuten)

---

### [v3.12.0] - 2026-02-05

#### DevContainer-omgeving bijgewerkt
**Deze versie werkt de configuratie van de ontwikkelcontainer bij met moderne tools en betere standaardinstellingen voor de AZD-leerervaring.**

#### Gewijzigd
- **🐳 Basisimage**: Bijgewerkt van `python:3.12-bullseye` naar `python:3.12-bookworm` (de nieuwste stabiele Debian-versie)
- **📛 Containernaam**: Hernoemd van "Python 3" naar "AZD voor beginners" voor meer duidelijkheid

#### Toegevoegd
- **🔧 Nieuwe Dev Container-functies**:
  - `azure-cli` met ingeschakelde ondersteuning voor Bicep
  - `node:20` (LTS-versie voor AZD-sjablonen)
  - `github-cli` voor sjabloonbeheer
  - `docker-in-docker` voor implementaties van container-apps

- **🔌 Poorten doorsturen**: Vooraf ingestelde poorten voor veelgebruikte ontwikkeltaken:
  - 8000 (MkDocs-voorbeeldweergave)
  - 3000 (Webapps)
  - 5000 (Python Flask)
  - 8080 (API's)

- **🧩 Nieuwe VS Code-extensies**:
  - `ms-python.vscode-pylance` - Uitgebreide Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Ondersteuning voor Azure Functions
  - `ms-azuretools.vscode-docker` - Ondersteuning voor Docker
  - `ms-azuretools.vscode-bicep` - Ondersteuning voor de Bicep-taal
  - `ms-azure-devtools.azure-resource-groups` - Beheer van Azure-resources
  - `yzhang.markdown-all-in-one` - Markdown bewerken
  - `DavidAnson.vscode-markdownlint` - Markdown-linting
  - `bierner.markdown-mermaid` - Ondersteuning voor Mermaid-diagrammen
  - `redhat.vscode-yaml` - Ondersteuning voor YAML (voor azure.yaml)
  - `eamodio.gitlens` - Git-visualisatie
  - `mhutchie.git-graph` - Git-geschiedenis

- **⚙️ VS Code-instellingen**: Standaardinstellingen toegevoegd voor de Python-interpreter, formatteren bij opslaan en het verwijderen van witruimte

- **📦 requirements-dev.txt bijgewerkt**:
  - MkDocs-minify-plug-in toegevoegd
  - pre-commit toegevoegd voor codekwaliteit
  - Azure SDK-pakketten toegevoegd (azure-identity, azure-mgmt-resource)

#### Opgelost
- **Opdracht na het aanmaken**: Controleert nu bij het starten van de container of AZD en Azure CLI zijn geïnstalleerd

---

### [v3.11.0] - 2026-02-05

#### README grondig herzien voor beginners
**Deze versie maakt README.md aanzienlijk toegankelijker voor beginners en voegt essentiële bronnen voor AI-ontwikkelaars toe.**

#### Toegevoegd
- **🆚 Vergelijking tussen Azure CLI en AZD**: Duidelijke uitleg over wanneer je elk hulpmiddel gebruikt, met praktische voorbeelden
- **🌟 Handige AZD-links**: Directe links naar de communitysjabloongalerie en bronnen voor bijdragen:
  - [Galerie met handige AZD-sjablonen](https://azure.github.io/awesome-azd/) - Meer dan 200 sjablonen die direct kunnen worden geïmplementeerd
  - [Een sjabloon indienen](https://github.com/Azure/awesome-azd/issues) - Bijdragen van de community
- **🎯 Snelstartgids**: Vereenvoudigd gedeelte met drie stappen om aan de slag te gaan (Installeren → Aanmelden → Implementeren)
- **📊 Navigatietabel op basis van ervaring**: Duidelijke aanwijzingen waar je kunt beginnen, afhankelijk van je ervaring als ontwikkelaar

#### Gewijzigd
- **Structuur van de README**: Opnieuw ingedeeld voor geleidelijke verdieping: eerst de belangrijkste informatie
- **Inleiding**: Herschreven om voor complete beginners uit te leggen wat de "magie van `azd up`" inhoudt
- **Dubbele inhoud verwijderd**: Dubbel gedeelte over probleemoplossing verwijderd
- **Opdrachten voor probleemoplossing**: Opgelost `azd logs` verwijzing zodat deze een geldige `azd monitor --logs`

#### Opgelost
- **🔐 Authenticatieopdrachten**: toegevoegd `azd auth login` en `azd auth logout` aan cheat-sheet.md
- **Ongeldige verwijzingen naar opdrachten**: resterende verwijzingen naar `azd logs` verwijderd uit het gedeelte over probleemoplossing in de README

#### Opmerkingen
- **Reikwijdte**: Wijzigingen toegepast op de hoofd-README.md en/cheat-sheet.md
- **Doelgroep**: Verbeteringen zijn specifiek gericht op ontwikkelaars die nieuw zijn met AZD

---

### [v3.10.0] - 2026-02-05

#### Update van de juistheid van Azure Developer CLI-opdrachten
**Deze versie corrigeert niet-bestaande AZD-opdrachten in de documentatie, zodat alle codevoorbeelden de geldige syntaxis van Azure Developer CLI gebruiken.**

#### Opgelost
- **🔧 Niet-bestaande AZD-opdrachten verwijderd**: Uitgebreide controle en correctie van ongeldige opdrachten:
  - `azd logs` (bestaat niet) → vervangen door `azd monitor --logs` of alternatieven uit Azure CLI
  - `azd service` subopdrachten (bestaan niet) → vervangen door `azd show` en Azure CLI
  - `azd infra import/export/validate` (bestaan niet) → verwijderd of vervangen door geldige alternatieven
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` vlaggen (bestaan niet) → verwijderd
  - `azd provision --what-if/--rollback` vlaggen (bestaan niet) → bijgewerkt zodat `--preview`
  - `azd config validate` (niet-bestaand) → vervangen door `azd config list`
  - `azd info`, `azd history`, `azd metrics` (bestaan niet) → verwijderd

- **📚 Bestanden bijgewerkt met correcties voor opdrachten**:
  - `resources/cheat-sheet.md`: opdrachtverwijzingen grondig herzien
  - `docs/deployment/deployment-guide.md`: terugdraaien en implementatiestrategieën gecorrigeerd
  - `docs/troubleshooting/debugging.md`: secties over logboekanalyse gecorrigeerd
  - `docs/troubleshooting/common-issues.md`: opdrachten voor probleemoplossing bijgewerkt
  - `docs/troubleshooting/ai-troubleshooting.md`: sectie over AZD-foutopsporing gecorrigeerd
  - `docs/getting-started/azd-basics.md`: bewakingsopdrachten gecorrigeerd
  - `docs/getting-started/first-project.md`: voorbeelden voor bewaking en foutopsporing bijgewerkt
  - `docs/getting-started/installation.md`: voorbeelden voor help en versies gecorrigeerd
  - `docs/pre-deployment/application-insights.md`: opdrachten voor het bekijken van logboeken gecorrigeerd
  - `docs/pre-deployment/coordination-patterns.md`: opdrachten voor agentfoutopsporing gecorrigeerd

- **📝 Versieverwijzing bijgewerkt**: 
  - `docs/getting-started/installation.md`: hardgecodeerde `1.5.0` versie gewijzigd in een generieke `1.x.x` met een link naar releases

#### Gewijzigd
- **Terugdraa strategieën**: Documentatie bijgewerkt zodat terugdraaien op Git is gebaseerd (AZD biedt geen ingebouwde functie voor terugdraaien)
- **Logboeken bekijken**: Verwijzingen naar `azd logs` vervangen door `azd monitor --logs`, `azd monitor --live`, en opdrachten voor Azure CLI
- **Prestatiegedeelte**: Niet-bestaande parallelle/en incrementele implementatievlaggen verwijderd; geldige alternatieven toegevoegd

#### Technische details
- **Geldige AZD-opdrachten**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Geldige azd monitor-vlaggen**: `--live`, `--logs`, `--overview`
- **Verwijderde functies**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Opmerkingen
- **Verificatie**: Opdrachten gevalideerd aan de hand van Azure Developer CLI v1.23.x

---

### [v3.9.0] - 2026-02-05

#### Update van workshopvoltooiing en documentatiekwaliteit
**Deze versie voltooit de interactieve workshopmodules, herstelt alle defecte documentatiekoppelingen en verbetert de algehele inhoudskwaliteit voor AI-ontwikkelaars die Microsoft AZD gebruiken.**

#### Toegevoegd
- **📝 CONTRIBUTING.md**: Nieuw document met richtlijnen voor bijdragen, met:
  - Duidelijke instructies voor het melden van problemen en voorstellen van wijzigingen
  - Documentatiestandaarden voor nieuwe inhoud
  - Richtlijnen voor codevoorbeelden en conventies voor commitberichten
  - Informatie over betrokkenheid bij de community

#### Voltooid
- **🎯 Workshopmodule 7 (Afsluiting)**: Volledig afgeronde afsluitingsmodule met:
  - Uitgebreid overzicht van de workshopresultaten
  - Gedeelte over beheerste kernbegrippen rond AZD, sjablonen en Microsoft Foundry
  - Aanbevelingen voor het vervolg van het leertraject
  - Uitdagingsoefeningen voor de workshop, voorzien van moeilijkheidsgraden
  - Links voor feedback en ondersteuning vanuit de community

- **📚 Workshopmodule 3 (Ontleden)**: Leerdoelen bijgewerkt met:
  - Richtlijnen voor het activeren van GitHub Copilot met MCP-servers
  - Inzicht in de mappenstructuur van AZD-sjablonen
  - Infrastructuur als code (Bicep) organisatiepatronen
  - Instructies voor praktische labs

- **🔧 Workshopmodule 6 (Afbreken)**: Voltooid met:
  - Doelstellingen voor het opschonen van resources en kostenbeheer
  - `azd down` gebruik voor het veilig buiten gebruik stellen van infrastructuur
  - Richtlijnen voor het herstellen van soft-verwijderde Cognitive Services
  - Extra verkenningsopdrachten voor GitHub Copilot en Azure Portal

#### Opgelost
- **🔗 Defecte koppelingen hersteld**: Meer dan 15 defecte interne documentatiekoppelingen hersteld:
  - `docs/ai-foundry/ai-model-deployment.md`: paden naar microsoft-foundry-integration.md hersteld
  - `docs/troubleshooting/ai-troubleshooting.md`: paden naar ai-model-deployment.md en production-ai-practices.md gecorrigeerd
  - `docs/getting-started/first-project.md`: niet-bestaande cicd-integration.md vervangen door deployment-guide.md
  - `examples/retail-scenario.md`: paden naar de FAQ en de gids voor probleemoplossing hersteld
  - `examples/container-app/microservices/README.md`: paden naar de cursusstartpagina en implementatiegids gecorrigeerd
  - `resources/faq.md` en `resources/glossary.md`: verwijzingen naar AI-hoofdstukken bijgewerkt
  - `course-outline.md`: verwijzingen naar de handleiding voor docenten en het AI-workshoplab hersteld

- **📅 Statusbanner van de workshop**: Gewijzigd van "In aanbouw" naar de actieve workshopstatus met datum februari 2026

- **🔗 Worksh navigatie**: Defecte navigatiekoppelingen in de workshop-README.md hersteld; deze verwezen naar de niet-bestaande map lab-1-azd-basics

#### Gewijzigd
- **Workshop presentatie**: De waarschuwing "in aanbouw" verwijderd; de workshop is nu voltooid en klaar voor gebruik
- **Consistente navigatie**: Gezorgd voor correcte navigatie tussen alle workshopmodules
- **Verwijzingen naar het leertraject**: Verwijzingen tussen hoofdstukken bijgewerkt met de juiste microsoft-foundry-paden

#### Gevalideerd
- ✅ Alle Engelstalige Markdown-bestanden bevatten geldige interne koppelingen
- ✅ Workshopmodules 0–7 zijn voltooid en bevatten leerdoelen
- ✅ Navigatie tussen hoofdstukken en modules werkt correct
- ✅ De inhoud is geschikt voor AI-ontwikkelaars die Microsoft AZD gebruiken
- ✅ De gebruiksvriendelijke taal en structuur voor beginners zijn overal behouden
- ✅ CONTRIBUTING.md biedt duidelijke richtlijnen voor bijdragers aan de community

#### Technische implementatie
- **Koppelingsvalidatie**: Een geautomatiseerd PowerShell-script heeft alle interne koppelingen naar .md-bestanden gecontroleerd
- **Inhoudscontrole**: Handmatige controle van de volledigheid van de workshop en de geschiktheid voor beginners
- **Navigatiesysteem**: Consistente navigatiepatronen voor hoofdstukken en modules toegepast

#### Opmerkingen
- **Reikwijdte**: Wijzigingen uitsluitend toegepast op Engelstalige documentatie
- **Vertalingen**: Vertaalmappen zijn in deze versie niet bijgewerkt (geautomatiseerde vertaling wordt later gesynchroniseerd)
- **Duur van de workshop**: De volledige workshop biedt nu 3–4 uur aan praktische leeractiviteiten

---

### [v3.8.0] - 2025-11-19

#### Geavanceerde documentatie: bewaking, beveiliging en patronen voor meerdere agents
**Deze versie voegt uitgebreide lessen van A-niveau toe over de integratie van Application Insights, authenticatiepatronen en coördinatie van meerdere agents voor productie-implementaties.**

#### Toegevoegd
- **📊 Les over Application Insights-integratie**: in `docs/pre-deployment/application-insights.md`:
  - AZD-gerichte implementatie met automatische inrichting
  - Volledige Bicep-sjablonen voor Application Insights en Log Analytics
  - Werkende Python-applicaties met aangepaste telemetrie (Meer dan 1.200 regels)
  - AI-/patronen voor LLM-bewaking (Kostenregistratie voor tokens van Microsoft Foundry Models/kostenregistratie)
  - 6 Mermaid-diagrammen (architectuur, gedistribueerde tracering, telemetriestroom)
  - 3 praktische oefeningen (waarschuwingen, dashboards, AI-bewaking)
  - Voorbeelden van Kusto-query's en strategieën voor kostenoptimalisatie
  - Live streaming van metrische gegevens en foutopsporing in realtime
  - Leertijd van 40–50 minuten met productieklare patronen

- **🔐 Les over authenticatie- en beveiligingspatronen**: in `docs/getting-started/authsecurity.md`:
  - 3 authenticatiepatronen (verbindingsreeksen, Key Vault, beheerde identiteit)
  - Volledige Bicep-infrastructuursjablonen voor veilige implementaties
  - Node.js-toepassingscode met Azure SDK-integratie
  - 3 volledige oefeningen (beheerde identiteit inschakelen, door gebruiker toegewezen identiteit, Key Vault-rotatie)
  - Aanbevolen beveiligingsprocedures en RBAC-configuraties
  - Gids voor probleemoplossing en kostenanalyse
  - Productieklare wachtwoordloze authenticatiepatronen

- **🤖 Les over coördinatiepatronen voor meerdere agents**: in `docs/pre-deployment/coordination-patterns.md`:
  - 5 coördinatiepatronen (sequentieel, parallel, hiërarchisch, gebeurtenisgestuurd, consensus)
  - Volledige implementatie van een orkestratieservice (Python/Flask, meer dan 1.500 regels)
  - 3 gespecialiseerde agentimplementaties (Onderzoeker, schrijver, redacteur)
  - Service Bus-integratie voor berichtenwachtrijen
  - Cosmos DB-statusbeheer voor gedistribueerde systemen
  - 6 Mermaid-diagrammen die de interacties tussen agents tonen
  - 3 geavanceerde oefeningen (afhandeling van time-outs, nieuwe pogingen, circuit breaker)
  - Kostenoverzicht ($240-565/maand) met optimalisatiestrategieën
  - Application Insights-integratie voor bewaking

#### Uitgebreid
- **Hoofdstuk over implementatievoorbereiding**: Bevat nu uitgebreide patronen voor bewaking en coördinatie
- **Hoofdstuk Aan de slag**: Uitgebreid met professionele authenticatiepatronen
- **Productiegereedheid**: Volledige dekking, van beveiliging tot waarneembaarheid
- **Cursusoverzicht**: Bijgewerkt met verwijzingen naar nieuwe lessen in hoofdstuk 3 en 6

#### Gewijzigd
- **Leerprogressie**: Betere integratie van beveiliging en bewaking in de hele cursus
- **Documentatiekwaliteit**: Consistente standaarden van A-niveau (95-97%) in nieuwe lessen
- **Productiepatronen**: Volledige end-to-enddekking voor bedrijfsimplementaties

#### Verbeterd
- **Ontwikkelaarservaring**: Duidelijk traject van ontwikkeling naar productiebewaking
- **Beveiligingsstandaarden**: Professionele patronen voor authenticatie en geheimenbeheer
- **Waarneembaarheid**: Volledige Application Insights-integratie met AZD
- **AI-workloads**: Gespecialiseerde bewaking voor Microsoft Foundry Models en systemen met meerdere agents

#### Gevalideerd
- ✅ Alle lessen bevatten volledig werkende code (geen codefragmenten)
- ✅ Mermaid-diagrammen voor visueel leren (19 in totaal, verspreid over 3 lessen)
- ✅ Praktische oefeningen met verificatiestappen (9 in totaal)
- ✅ Productieklare Bicep-sjablonen die kunnen worden geïmplementeerd via `azd up`
- ✅ Kostenanalyse en optimalisatiestrategieën
- ✅ Gidsen voor probleemoplossing en aanbevolen procedures
- ✅ Kenniscontroles met verificatieopdrachten

#### Resultaten van de documentatiebeoordeling
- **docs/pre-deployment/application-insights.md**: - Uitgebreide gids voor bewaking
- **docs/getting-started/authsecurity.md**: - Professionele beveiligingspatronen
- **docs/pre-deployment/coordination-patterns.md**: - Geavanceerde architecturen met meerdere agents
- **Algemene nieuwe inhoud**: - Consistent hoge kwaliteitsnormen

#### Technische implementatie
- **Application Insights**: Log Analytics + aangepaste telemetrie + gedistribueerde tracering
- **Authenticatie**: Managed Identity + Key Vault + RBAC-patronen
- **Multi-agent**: Service Bus + Cosmos DB + Container Apps + orkestratie
- **Bewaking**: Live statistieken + Kusto-query's + waarschuwingen + dashboards
- **Kostenbeheer**: Samplingstrategieën, bewaarbeleid, budgetbeheer

### [v3.7.0] - 2025-11-19

#### Verbeteringen in de documentatiekwaliteit en een nieuw voorbeeld van Microsoft Foundry-modellen
**Deze versie verbetert de documentatiekwaliteit in de hele repository en voegt een compleet implementatievoorbeeld van Microsoft Foundry-modellen toe met een gpt-4.1-chatinterface.**

#### Toegevoegd
- **🤖 Microsoft Foundry-modellen-chatvoorbeeld**: Volledige implementatie van gpt-4.1 met werkende implementatie in `examples/azure-openai-chat/`:
  - Volledige infrastructuur voor Microsoft Foundry-modellen (implementatie van het gpt-4.1-model)
  - Python-chatinterface voor de opdrachtregel met gespreksgeschiedenis
  - Key Vault-integratie voor veilige opslag van API-sleutels
  - Bijhouden van tokengebruik en kostenraming
  - Snelheidsbeperking en foutafhandeling
  - Uitgebreide README met implementatiehandleiding van 35-45 minuten
  - 11 productieklare bestanden (Bicep-sjablonen, Python-app, configuratie)
- **📚 Documentatieoefeningen**: Praktische oefeningen toegevoegd aan de configuratiehandleiding:
  - Oefening 1: Configuratie voor meerdere omgevingen (15 minuten)
  - Oefening 2: Oefenen met geheimenbeheer (10 minuten)
  - Duidelijke succescriteria en verificatiestappen
- **✅ Implementatieverificatie**: Verificatiesectie toegevoegd aan de implementatiehandleiding:
  - Procedures voor statuscontroles
  - Checklist met succescriteria
  - Verwachte uitvoer voor alle implementatieopdrachten
  - Beknopt naslagwerk voor probleemoplossing

#### Verbeterd
- **voorbeelden/README.md**: Bijgewerkt naar kwaliteitsniveau A (93%):
  - azure-openai-chat toegevoegd aan alle relevante secties
  - Het aantal lokale voorbeelden bijgewerkt van 3 naar 4
  - Toegevoegd aan de tabel met AI-toepassingsvoorbeelden
  - Opgenomen in Snel aan de slag voor gebruikers met gemiddelde ervaring
  - Toegevoegd aan de sectie Microsoft Foundry-sjablonen
  - De vergelijkingsmatrix en secties over technologiekeuzes bijgewerkt
- **Documentatiekwaliteit**: Verbeterd van B+ (87%) → A- (92%) in de map docs:
  - Verwachte uitvoer toegevoegd aan voorbeelden van belangrijke opdrachten
  - Verificatiestappen opgenomen voor configuratiewijzigingen
  - Praktische oefeningen toegevoegd voor beter leren door ervaring

#### Gewijzigd
- **Leertraject**: Betere integratie van AI-voorbeelden voor gebruikers met gemiddelde ervaring
- **Documentatiestructuur**: Praktischere oefeningen met duidelijke resultaten
- **Verificatieproces**: Expliciete succescriteria toegevoegd aan belangrijke werkprocessen

#### Verbeterd
- **Ontwikkelaarservaring**: De implementatie van Microsoft Foundry-modellen duurt nu 35-45 minuten (tegenover 60-90 minuten voor complexe alternatieven)
- **Kosteninzicht**: Duidelijke kostenramingen ($50-200/maand) voor het voorbeeld van Microsoft Foundry-modellen
- **Leertraject**: AI-ontwikkelaars hebben met azure-openai-chat een duidelijk startpunt
- **Documentatiestandaarden**: Consistente verwachte uitvoer en verificatiestappen

#### Gevalideerd
- ✅ Het Microsoft Foundry-modellenvoorbeeld werkt volledig met `azd up`
- ✅ Alle 11 implementatiebestanden zijn syntactisch correct
- ✅ De README-instructies komen overeen met de daadwerkelijke implementatie-ervaring
- ✅ Documentatiekoppelingen bijgewerkt op meer dan 8 locaties
- ✅ De index met voorbeelden geeft de 4 lokale voorbeelden correct weer
- ✅ Geen dubbele externe koppelingen in tabellen
- ✅ Alle navigatieverwijzingen zijn correct

#### Technische implementatie
- **Architectuur van Microsoft Foundry-modellen**: Patroon met gpt-4.1 + Key Vault + Container Apps
- **Beveiliging**: Klaar voor Managed Identity; geheimen in Key Vault
- **Bewaking**: Integratie met Application Insights
- **Kostenbeheer**: Tokens bijhouden en gebruik optimaliseren
- **Implementatie**: Eén `azd up` opdracht voor de volledige installatie

### [v3.6.0] - 2025-11-19

#### Grote update: voorbeelden voor implementatie van Container Apps
**Deze versie introduceert uitgebreide, productieklare voorbeelden voor de implementatie van containertoepassingen met Azure Developer CLI (AZD), met volledige documentatie en integratie in het leertraject.**

#### Toegevoegd
- **🚀 Voorbeelden van Container Apps**: Nieuwe lokale voorbeelden in `examples/container-app/`:
  - [Hoofdgids](examples/container-app/README.md): Compleet overzicht van containerimplementaties, snelstart, productie- en geavanceerde patronen
  - [Eenvoudige Flask-API](../../examples/container-app/simple-flask-api): Beginnersvriendelijke REST API met schalen naar nul, statuscontroles, bewaking en probleemoplossing
  - [Microservicesarchitectuur](../../examples/container-app/microservices): Productiegerichte implementatie met meerdere services (API-gateway, Product, Order, User, Notification), asynchrone berichtenuitwisseling, Service Bus, Cosmos DB, Azure SQL, gedistribueerde tracering, blue-green/canary-implementatie
- **Aanbevolen procedures**: Beveiliging, bewaking, kostenoptimalisatie en CI/CD-richtlijnen voor gecontaineriseerde workloads
- **Codevoorbeelden**: Compleet `azure.yaml`, Bicep-sjablonen en service-implementaties in meerdere talen (Python, Node.js, C#, Go)
- **Testen en probleemoplossing**: End-to-end-testscenario's, bewakingsopdrachten, richtlijnen voor probleemoplossing

#### Gewijzigd
- **README.md**: Bijgewerkt met nieuwe voorbeelden van Container Apps onder "Lokale voorbeelden - containertoepassingen" en koppelingen daarnaartoe
- **voorbeelden/README.md**: Bijgewerkt om voorbeelden van Container Apps uit te lichten, items aan de vergelijkingsmatrix toe te voegen en technologie/en architectuurverwijzingen bij te werken
- **Cursusoverzicht en studiegids**: Bijgewerkt met verwijzingen naar nieuwe voorbeelden van Container Apps en implementatiepatronen in relevante hoofdstukken

#### Gevalideerd
- ✅ Alle nieuwe voorbeelden kunnen worden geïmplementeerd met `azd up` en volgen aanbevolen procedures
- ✅ Kruisverwijzingen en navigatie in de documentatie bijgewerkt
- ✅ De voorbeelden omvatten scenario's van beginners- tot gevorderd niveau, waaronder productiemicroservices

#### Opmerkingen
- **Omvang**: Alleen Engelstalige documentatie en voorbeelden
- **Volgende stappen**: In toekomstige versies uitbreiden met aanvullende geavanceerde containerpatronen en CI/CD-automatisering

### [v3.5.0] - 2025-11-19

#### Producthernoeming: Microsoft Foundry
**Deze versie voert in alle Engelstalige documentatie een uitgebreide naamswijziging door van "Microsoft Foundry" naar "Microsoft Foundry", overeenkomstig de officiële hernoeming door Microsoft.**

#### Gewijzigd
- **🔄 Productnaam bijgewerkt**: Volledige hernoeming van "Microsoft Foundry" naar "Microsoft Foundry"
  - Alle verwijzingen in de Engelstalige documentatie bijgewerkt in de `docs/` map
  - Map hernoemd: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Bestand hernoemd: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - In totaal zijn 23 inhoudsverwijzingen bijgewerkt in 7 documentatiebestanden

- **📁 Wijzigingen in mapstructuur**:
  - `docs/ai-foundry/` hernoemd naar `docs/microsoft-foundry/`
  - Alle kruisverwijzingen bijgewerkt om de nieuwe mapstructuur weer te geven
  - Navigatiekoppelingen in alle documentatie gevalideerd

- **📄 Bestandsnamen gewijzigd**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Alle interne koppelingen bijgewerkt met verwijzingen naar de nieuwe bestandsnaam

#### Bijgewerkte bestanden
- **Hoofdstukdocumentatie** (7 bestanden):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 3 navigatiekoppelingen bijgewerkt
  - `docs/microsoft-foundry/ai-workshop-lab.md` - 4 productnaamverwijzingen bijgewerkt
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Gebruikte Microsoft Foundry al (in eerdere updates)
  - `docs/microsoft-foundry/production-ai-practices.md` - 3 verwijzingen bijgewerkt (overzicht, feedback van de community, documentatie)
  - `docs/getting-started/azd-basics.md` - 4 kruisverwijzingen bijgewerkt
  - `docs/getting-started/first-project.md` - 2 hoofdstuknavigatiekoppelingen bijgewerkt
  - `docs/getting-started/installation.md` - 2 koppelingen naar volgende hoofdstukken bijgewerkt
  - `docs/troubleshooting/ai-troubleshooting.md` - 3 verwijzingen bijgewerkt (navigatie, Discord-community)
  - `docs/troubleshooting/common-issues.md` - 1 navigatiekoppeling bijgewerkt
  - `docs/troubleshooting/debugging.md` - 1 navigatiekoppeling bijgewerkt

- **Bestanden met cursusstructuur** (2 bestanden):
  - `README.md` - 17 verwijzingen bijgewerkt (cursusoverzicht, hoofdstuktitels, sectie met sjablonen, inzichten van de community)
  - `course-outline.md` - 14 verwijzingen bijgewerkt (overzicht, leerdoelen, cursusbronnen)

#### Gevalideerd
- ✅ Geen verwijzingen naar het mappad "ai-foundry" meer in Engelstalige documentatie
- ✅ Geen verwijzingen naar de productnaam "Microsoft Foundry" meer in Engelstalige documentatie
- ✅ Alle navigatiekoppelingen werken met de nieuwe mapstructuur
- ✅ Bestanden en mappen zijn succesvol hernoemd
- ✅ Kruisverwijzingen tussen hoofdstukken gevalideerd

#### Opmerkingen
- **Omvang**: Wijzigingen zijn alleen toegepast op Engelstalige documentatie in de `docs/` map
- **Vertalingen**: Vertaalmappen (`translations/`) zijn in deze versie niet bijgewerkt
- **Workshop**: Workshopmateriaal (`workshop/`) is in deze versie niet bijgewerkt
- **Voorbeelden**: In voorbeeldbestanden kunnen nog oude naamgevingsconventies voorkomen (wordt in een toekomstige update aangepakt)
- **Externe koppelingen**: Externe URL's en verwijzingen naar de GitHub-repository blijven ongewijzigd

#### Migratiehandleiding voor bijdragers
Als je lokale branches of documentatie hebt die naar de oude structuur verwijzen:
1. Werk mapverwijzingen bij: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Werk bestandsverwijzingen bij: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Vervang de productnaam: "Microsoft Foundry" → "Microsoft Foundry"
4. Controleer of alle interne documentatiekoppelingen nog werken

---

### [v3.4.0] - 2025-10-24

#### Verbeteringen voor infrastructuurpreview en validatie
**Deze versie biedt uitgebreide ondersteuning voor de nieuwe previewfunctie van Azure Developer CLI en verbetert de gebruikerservaring van de workshop.**

#### Toegevoegd
- **🧪 Documentatie voor de functie azd provision --preview**: Uitgebreide toelichting op de nieuwe functie voor infrastructuurpreview
  - Opdrachtreferentie en gebruiksvoorbeelden op het spiekbriefje
  - Gedetailleerde integratie in de handleiding voor provisioning, met gebruiksscenario's en voordelen
  - Integratie van controles vooraf voor veiligere validatie van implementaties
  - Updates van de handleiding om aan de slag te gaan, met veiligheidsgerichte implementatieprocedures
- **🚧 Workshopstatusbanner**: Professionele HTML-banner die de ontwikkelstatus van de workshop aangeeft
  - Verloopontwerp met bouwindicatoren voor duidelijke communicatie met gebruikers
  - Tijdstempel van de laatste update voor transparantie
  - Mobielvriendelijk ontwerp voor alle apparaattypen

#### Verbeterd
- **Infrastructuurveiligheid**: Previewfunctionaliteit geïntegreerd in de volledige implementatiedocumentatie
- **Validatie vóór implementatie**: Geautomatiseerde scripts bevatten nu infrastructuurpreviewtests
- **Ontwikkelaarswerkstroom**: Opdrachtreeksen bijgewerkt met preview als aanbevolen werkwijze
- **Workshopervaring**: Gebruikers krijgen duidelijke verwachtingen over de ontwikkelstatus van de inhoud

#### Gewijzigd
- **Aanbevolen procedures voor implementatie**: Een previewgerichte werkstroom is nu de aanbevolen aanpak
- **Documentatiestroom**: Infrastructuurvalidatie is naar een eerder stadium van het leerproces verplaatst
- **Presentatie van de workshop**: Professionele communicatie over de status met een duidelijke ontwikkeltijdlijn

#### Verbeterd
- **Veiligheid voorop**: Infrastructuurwijzigingen kunnen nu vóór de implementatie worden gevalideerd
- **Teamwerk**: Previewresultaten kunnen worden gedeeld voor beoordeling en goedkeuring
- **Kostenbewustzijn**: Beter inzicht in resourcekosten vóór het inrichten van resources
- **Risicobeperking**: Minder mislukte implementaties dankzij voorafgaande validatie

#### Technische implementatie
- **Integratie in meerdere documenten**: De previewfunctie is gedocumenteerd in 4 belangrijke bestanden
- **Opdrachtpatronen**: Consistente syntaxis en voorbeelden in de hele documentatie
- **Integratie van aanbevolen procedures**: Preview opgenomen in validatiewerkstromen en scripts
- **Visuele indicatoren**: Duidelijke markeringen voor NIEUWE functies, zodat ze gemakkelijk te vinden zijn

#### Workshopinfrastructuur
- **Statuscommunicatie**: Professionele HTML-banner met verloopstijl
- **Gebruikerservaring**: Duidelijke ontwikkelstatus voorkomt verwarring
- **Professionele presentatie**: Behoudt de geloofwaardigheid van de repository en schept tegelijkertijd duidelijke verwachtingen
- **Transparantie over de tijdlijn**: Tijdstempel "laatst bijgewerkt" van oktober 2025 voor verantwoording

### [v3.3.0] - 2025-09-24

#### Verbeterd workshopmateriaal en interactieve leerervaring
**Deze versie introduceert uitgebreid workshopmateriaal met interactieve browserhandleidingen en gestructureerde leertrajecten.**

#### Toegevoegd
- **🎥 Interactieve workshophandleiding**: Browsergebaseerde workshopervaring met MkDocs-previewmogelijkheid
- **📝 Gestructureerde workshopinstructies**: Begeleid leertraject in 7 stappen, van verkenning tot aanpassing
  - 0-Introduction: Overzicht en configuratie van de workshop
  - 1-Select-AI-Template: Sjabloon verkennen en selecteren
  - 2-Validate-AI-Template: Implementatie- en validatieprocedures
  - 3-Deconstruct-AI-Template: De architectuur van sjablonen begrijpen
  - 4-Configure-AI-Template: Configuratie en aanpassing
  - 5-Customize-AI-Template: Geavanceerde wijzigingen en iteraties
  - 6-Teardown-Infrastructure: Opruimen en resources beheren
  - 7-Wrap-up: Samenvatting en volgende stappen
- **🛠️ Workshophulpmiddelen**: MkDocs-configuratie met het Material-thema voor een verbeterde leerervaring
- **🎯 Praktisch leertraject**: Methodologie in 3 stappen (Verkennen → Implementeren → Aanpassen)
- **📱 Integratie met GitHub Codespaces**: Naadloze inrichting van de ontwikkelomgeving

#### Verbeterd
- **AI-workshoplab**: Uitgebreid met een gestructureerde leerervaring van 2-3 uur
- **Workshopdocumentatie**: Professionele presentatie met navigatie en visuele hulpmiddelen
- **Leerprogressie**: Duidelijke stapsgewijze begeleiding, van sjabloonselectie tot productie-implementatie
- **Ontwikkelaarservaring**: Geïntegreerde hulpmiddelen voor gestroomlijnde ontwikkelwerkstromen

#### Verbeterd
- **Toegankelijkheid**: Browserinterface met zoeken, kopieerfunctionaliteit en themaschakelaar
- **Leren in eigen tempo**: Flexibele workshopstructuur die rekening houdt met verschillende leertempo's
- **Praktische toepassing**: Realistische scenario's voor de implementatie van AI-sjablonen
- **Integratie met de community**: Discord-integratie voor workshopondersteuning en samenwerking

#### Workshopfuncties
- **Ingebouwde zoekfunctie**: Snel trefwoorden en lessen vinden
- **Codeblokken kopiëren**: Kopiëren bij aanwijzen voor alle codevoorbeelden
- **Thema wisselen**: Donkere/ondersteuning voor de lichte modus voor verschillende voorkeuren
- **Visuele middelen**: Schermafbeeldingen en diagrammen voor meer inzicht
- **Helpintegratie**: Directe toegang tot Discord voor ondersteuning vanuit de community

### [v3.2.0] - 2025-09-17

#### Grote herstructurering van de navigatie en hoofdstukgebaseerd leersysteem
**Deze versie introduceert een uitgebreide hoofdstukgebaseerde leerstructuur met verbeterde navigatie door de hele repository.**

#### Toegevoegd
- **📚 Hoofdstukgebaseerd leersysteem**: De volledige cursus opnieuw ingedeeld in 8 opeenvolgende leerhoofdstukken
  - Hoofdstuk 1: Basis en snel aan de slag (⭐ - 30-45 min)
  - Hoofdstuk 2: AI-first-ontwikkeling (⭐⭐ - 1-2 uur)
  - Hoofdstuk 3: Configuratie en authenticatie (⭐⭐ - 45-60 min)
  - Hoofdstuk 4: Infrastructuur als code en implementatie (⭐⭐⭐ - 1-1,5 uur)
  - Hoofdstuk 5: AI-oplossingen met meerdere agents (⭐⭐⭐⭐ - 2-3 uur)
  - Hoofdstuk 6: Validatie en planning vóór implementatie (⭐⭐ - 1 uur)
  - Hoofdstuk 7: Problemen oplossen en debuggen (⭐⭐ - 1-1,5 uur)
  - Hoofdstuk 8: Productie- en enterprisepatronen (⭐⭐⭐⭐ - 2-3 uur)
- **📚 Uitgebreid navigatiesysteem**: Consistente navigatiekoppen en -voetteksten in alle documentatie
- **🎯 Voortgang bijhouden**: Checklist voor het voltooien van de cursus en systeem om het geleerde te verifiëren
- **🗺️ Begeleiding bij het leertraject**: Duidelijke startpunten voor verschillende ervaringsniveaus en doelen
- **🔗 Navigatie met kruisverwijzingen**: Gerelateerde hoofdstukken en vereiste voorkennis duidelijk aan elkaar gekoppeld

#### Verbeterd
- **README-structuur**: Omgevormd tot een gestructureerd leerplatform met een hoofdstukgebaseerde indeling
- **Navigatie door documentatie**: Elke pagina bevat nu context over het hoofdstuk en begeleiding bij de voortgang
- **Indeling van sjablonen**: Voorbeelden en sjablonen gekoppeld aan de juiste leerhoofdstukken
- **Integratie van leermiddelen**: Spiekbriefjes, veelgestelde vragen en studiegidsen gekoppeld aan relevante hoofdstukken
- **Workshopintegratie**: Praktijklabs gekoppeld aan leerdoelen uit meerdere hoofdstukken

#### Gewijzigd
- **Leerprogressie**: Overgestapt van lineaire documentatie naar flexibel, hoofdstukgebaseerd leren
- **Plaatsing van configuratie-informatie**: Configuratiehandleiding verplaatst naar hoofdstuk 3 voor een beter leerverloop
- **Integratie van AI-inhoud**: AI-specifieke inhoud beter geïntegreerd in het hele leertraject
- **Productie-inhoud**: Geavanceerde patronen gebundeld in hoofdstuk 8 voor cursisten op enterpriseniveau

#### Verbeterd
- **Gebruikerservaring**: Duidelijke navigatiepaden en indicatoren voor de voortgang door hoofdstukken
- **Toegankelijkheid**: Consistente navigatiepatronen om de cursus gemakkelijker te doorlopen
- **Professionele presentatie**: Cursusstructuur in universiteitsstijl, geschikt voor academische en zakelijke opleidingen
- **Leerefficiëntie**: Minder tijd nodig om relevante inhoud te vinden dankzij een verbeterde indeling

#### Technische implementatie
- **Navigatiekoppen**: Gestandaardiseerde hoofdstuknavigatie in meer dan 40 documentatiebestanden
- **Navigatie in de voettekst**: Consistente begeleiding bij de voortgang en indicatoren voor het voltooien van hoofdstukken
- **Koppelingen tussen pagina's**: Uitgebreid intern koppelsysteem dat verwante concepten met elkaar verbindt
- **Hoofdstukkoppeling**: Sjablonen en voorbeelden duidelijk gekoppeld aan leerdoelen

#### Verbetering van de studiegids
- **📚 Uitgebreide leerdoelen**: Studiegids opnieuw ingedeeld volgens het systeem met 8 hoofdstukken
- **🎯 Hoofdstukgebaseerde beoordeling**: Elk hoofdstuk bevat specifieke leerdoelen en praktische oefeningen
- **📋 Voortgang bijhouden**: Wekelijks leerschema met meetbare resultaten en checklists voor voltooiing
- **❓ Beoordelingsvragen**: Vragen om kennis van elk hoofdstuk te toetsen, met professionele resultaten
- **🛠️ Praktische oefeningen**: Praktijkactiviteiten met realistische implementatiescenario's en probleemoplossing
- **📊 Vaardigheidsontwikkeling**: Duidelijke ontwikkeling van basisconcepten naar enterprisepatronen, met aandacht voor loopbaanontwikkeling
- **🎓 Certificeringskader**: Resultaten voor professionele ontwikkeling en een systeem voor erkenning vanuit de community
- **⏱️ Tijdsplanning**: Gestructureerd leerplan van 10 weken met mijlpaalvalidatie

### [v3.1.0] - 2025-09-17

#### Verbeterde AI-oplossingen met meerdere agents
**Deze versie verbetert de retailoplossing met meerdere agents door agents duidelijker te benoemen en de documentatie te verbeteren.**

#### Gewijzigd
- **Terminologie voor agents**: "Cora agent" overal in de retailoplossing met meerdere agents vervangen door "Customer agent" voor meer duidelijkheid
- **Agentarchitectuur**: Alle documentatie, ARM-sjablonen en codevoorbeelden bijgewerkt met de consistente naam "Customer agent"
- **Configuratievoorbeelden**: Configuratiepatronen voor agents gemoderniseerd met bijgewerkte naamgevingsconventies
- **Consistentie van documentatie**: Gezorgd dat overal professionele, beschrijvende agentnamen worden gebruikt

#### Verbeterd
- **ARM-sjabloonpakket**: retail-multiagent-arm-template bijgewerkt met verwijzingen naar Customer agent
- **Architectuurdiagrammen**: Mermaid-diagrammen bijgewerkt met de nieuwe agentnamen
- **Codevoorbeelden**: Python-klassen en implementatievoorbeelden gebruiken nu de naam CustomerAgent
- **Omgevingsvariabelen**: Alle implementatiescripts bijgewerkt om CUSTOMER_AGENT_NAME conventies te gebruiken

#### Verbeterd
- **Ontwikkelaarservaring**: Duidelijkere rollen en verantwoordelijkheden van agents in de documentatie
- **Gereedheid voor productie**: Betere aansluiting op naamgevingsconventies voor ondernemingen
- **Leermateriaal**: Intuïtievere namen voor agents voor educatieve doeleinden
- **Gebruiksgemak van sjablonen**: Eenvoudiger inzicht in agentfuncties en implementatiepatronen

#### Technische details
- Mermaid-architectuurdiagrammen bijgewerkt met verwijzingen naar CustomerAgent
- Klassennamen CoraAgent in Python-voorbeelden vervangen door CustomerAgent
- JSON-configuraties van ARM-sjablonen aangepast zodat het agenttype "customer" wordt gebruikt
- Omgevingsvariabelen bijgewerkt van CORA_AGENT_* naar CUSTOMER_AGENT_* patronen
- Alle implementatieopdrachten en containerconfiguraties bijgewerkt

### [v3.0.0] - 2025-09-12

#### Belangrijke wijzigingen - focus op AI-ontwikkelaars en integratie met Microsoft Foundry
**Deze versie maakt van de repository een uitgebreide, op AI gerichte leerbron met integratie van Microsoft Foundry.**

#### Toegevoegd
- **🤖 AI-first-leertraject**: Volledig heringericht met prioriteit voor AI-ontwikkelaars en -ingenieurs
- **Handleiding voor integratie met Microsoft Foundry**: Uitgebreide documentatie voor het verbinden van AZD met Microsoft Foundry-services
- **Patronen voor AI-modelimplementatie**: Gedetailleerde handleiding voor modelselectie, configuratie en strategieën voor implementatie in productie
- **AI-workshoplab**: Praktische workshop van 2-3 uur over het omzetten van AI-toepassingen naar oplossingen die met AZD kunnen worden geïmplementeerd
- **Best practices voor AI in productie**: Enterpriseklare patronen voor het schalen, bewaken en beveiligen van AI-workloads
- **Probleemoplossingsgids voor AI**: Uitgebreide probleemoplossing voor Microsoft Foundry Models, Cognitive Services en problemen met AI-implementaties
- **Galerie met AI-sjablonen**: Uitgelichte verzameling Microsoft Foundry-sjablonen met complexiteitsbeoordelingen
- **Workshopmateriaal**: Volledige workshopstructuur met praktijklabs en naslagmateriaal

#### Verbeterd
- **README-structuur**: Gericht op AI-ontwikkelaars, met gegevens over 45% community-interesse vanuit Microsoft Foundry Discord
- **Leertrajecten**: Speciaal traject voor AI-ontwikkelaars, naast de traditionele trajecten voor studenten en DevOps-ingenieurs
- **Aanbevolen sjablonen**: Uitgelichte AI-sjablonen, waaronder azure-search-openai-demo, contoso-chat en openai-chat-app-quickstart
- **Integratie met de community**: Verbeterde ondersteuning van de Discord-community met AI-specifieke kanalen en discussies

#### Focus op beveiliging en productie
- **Patronen voor beheerde identiteiten**: AI-specifieke authenticatie- en beveiligingsconfiguraties
- **Kostenoptimalisatie**: Bijhouden van tokengebruik en budgetbeheer voor AI-workloads
- **Implementatie in meerdere regio's**: Strategieën voor de wereldwijde implementatie van AI-toepassingen
- **Prestatiebewaking**: AI-specifieke meetgegevens en integratie met Application Insights

#### Documentatiekwaliteit
- **Lineaire cursusstructuur**: Logische opbouw van beginnersniveau tot geavanceerde AI-implementatiepatronen
- **Gevalideerde URL's**: Alle externe repositorykoppelingen gecontroleerd en toegankelijk
- **Volledige naslaginformatie**: Alle interne documentatiekoppelingen gecontroleerd en werkend
- **Gereed voor productie**: Patronen voor implementatie in ondernemingen met praktijkvoorbeelden

### [v2.0.0] - 2025-09-09

#### Belangrijke wijzigingen - herstructurering van de repository en professionele verbetering
**Deze versie omvat een aanzienlijke vernieuwing van de structuur en presentatie van de inhoud van de repository.**

#### Toegevoegd
- **Gestructureerd leerkader**: Alle documentatiepagina's bevatten nu secties voor Inleiding, Leerdoelen en Leerresultaten
- **Navigatiesysteem**: Toegevoegd: koppelingen naar de vorige/en volgende les in alle documentatie voor begeleide leerprogressie
- **Studiegids**: Uitgebreide study-guide.md met leerdoelen, oefenopdrachten en beoordelingsmateriaal
- **Professionele presentatie**: Alle emoji-pictogrammen verwijderd voor betere toegankelijkheid en een professionelere uitstraling
- **Verbeterde inhoudsstructuur**: De indeling en opbouw van het leermateriaal verbeterd

#### Gewijzigd
- **Documentatieformaat**: Alle documentatie gestandaardiseerd met een consistente, op leren gerichte structuur
- **Navigatieverloop**: Logische voortgang door al het leermateriaal geïmplementeerd
- **Presentatie van inhoud**: Decoratieve elementen verwijderd ten gunste van een heldere, professionele opmaak
- **Linkstructuur**: Alle interne koppelingen bijgewerkt ter ondersteuning van het nieuwe navigatiesysteem

#### Verbeterd
- **Toegankelijkheid**: Afhankelijkheden van emoji's verwijderd voor betere compatibiliteit met schermlezers
- **Professionele uitstraling**: Strakke presentatie in academische stijl, geschikt voor leren binnen ondernemingen
- **Leerervaring**: Gestructureerde aanpak met duidelijke doelstellingen en resultaten voor elke les
- **Indeling van inhoud**: Betere logische opbouw en samenhang tussen verwante onderwerpen

### [v1.0.0] - 2025-09-09

#### Eerste uitgave - uitgebreide AZD-leerrepository

#### Toegevoegd
- **Kernstructuur van de documentatie**
  - Volledige reeks handleidingen om aan de slag te gaan
  - Uitgebreide documentatie voor implementatie en inrichting
  - Gedetailleerde bronnen voor probleemoplossing en handleidingen voor foutopsporing
  - Hulpmiddelen en procedures voor validatie vóór implementatie

- **Module Aan de slag**
  - AZD-basisbeginselen: kernconcepten en terminologie
  - Installatiehandleiding: installatie-instructies per platform
  - Configuratiehandleiding: omgevingsinstelling en authenticatie
  - Zelfstudie voor je eerste project: stapsgewijs praktisch leren

- **Module Implementatie en inrichting**
  - Implementatiehandleiding: volledige documentatie van de workflow
  - Inrichtingshandleiding: infrastructuur als code met Bicep
  - Best practices voor implementaties in productie
  - Architectuurpatronen voor meerdere services

- **Module Validatie vóór implementatie**
  - Capaciteitsplanning: beschikbaarheid van Azure-resources valideren
  - SKU-selectie: uitgebreide richtlijnen voor servicelagen
  - Controles vooraf: geautomatiseerde validatiescripts (PowerShell en Bash)
  - Hulpmiddelen voor kostenramingen en budgetplanning

- **Module Probleemoplossing**
  - Veelvoorkomende problemen: vaak voorkomende problemen en oplossingen
  - Handleiding voor foutopsporing: systematische methoden voor probleemoplossing
  - Geavanceerde diagnosetechnieken en -hulpmiddelen
  - Prestatiebewaking en -optimalisatie

- **Bronnen en naslaginformatie**
  - Spiekbrief met opdrachten: snel naslagwerk voor essentiële opdrachten
  - Verklarende woordenlijst: uitgebreide definities van terminologie en afkortingen
  - Veelgestelde vragen: gedetailleerde antwoorden op veelgestelde vragen
  - Koppelingen naar externe bronnen en contacten binnen de community

- **Voorbeelden en sjablonen**
  - Voorbeeld van een eenvoudige webtoepassing
  - Implementatiesjabloon voor een statische website
  - Configuratie van een containertoepassing
  - Patronen voor database-integratie
  - Architectuurvoorbeelden voor microservices
  - Implementaties van serverloze functies

#### Functies
- **Ondersteuning voor meerdere platforms**: Installatie- en configuratiehandleidingen voor Windows, macOS en Linux
- **Meerdere vaardigheidsniveaus**: Inhoud voor iedereen, van studenten tot professionele ontwikkelaars
- **Praktische focus**: Praktijkvoorbeelden en realistische scenario's
- **Uitgebreide dekking**: Van basisconcepten tot geavanceerde enterprisepatronen
- **Beveiliging voorop**: Best practices voor beveiliging door de hele inhoud heen geïntegreerd
- **Kostenoptimalisatie**: Richtlijnen voor kosteneffectieve implementaties en resourcebeheer

#### Documentatiekwaliteit
- **Gedetailleerde codevoorbeelden**: Praktische, geteste codevoorbeelden
- **Stapsgewijze instructies**: Duidelijke, direct toepasbare richtlijnen
- **Uitgebreide foutafhandeling**: Probleemoplossing voor veelvoorkomende problemen
- **Integratie van best practices**: Industriestandaarden en aanbevelingen
- **Versiecompatibiliteit**: Bijgewerkt met de nieuwste Azure-services en azd-functies

## Geplande toekomstige verbeteringen

### Versie 3.1.0 (Gepland)
#### Uitbreiding van het AI-platform
- **Ondersteuning voor meerdere modellen**: Integratiepatronen voor Hugging Face, Azure Machine Learning en aangepaste modellen
- **AI-agentframeworks**: Sjablonen voor implementaties met LangChain, Semantic Kernel en AutoGen
- **Geavanceerde RAG-patronen**: Opties voor vectordatabases naast Azure AI Search (Pinecone, Weaviate, enz.)
- **AI-observeerbaarheid**: Verbeterde bewaking van modelprestaties, tokengebruik en kwaliteit van antwoorden

#### Ontwikkelaarservaring
- **VS Code-extensie**: Geïntegreerde ontwikkelervaring voor AZD en Microsoft Foundry
- **Integratie met GitHub Copilot**: AI-ondersteunde generatie van AZD-sjablonen
- **Interactieve zelfstudies**: Praktische codeeroefeningen met automatische validatie voor AI-scenario's
- **Videomateriaal**: Aanvullende videotutorials voor visueel ingestelde cursisten, gericht op AI-implementaties

### Versie 4.0.0 (Gepland)
#### Enterprise-AI-patronen
- **Governancekader**: Governance, naleving en audittrails voor AI-modellen
- **AI voor meerdere tenants**: Patronen voor het aanbieden van geïsoleerde AI-services aan meerdere klanten
- **Implementatie van edge-AI**: Integratie met Azure IoT Edge en containerinstanties
- **AI in hybride clouds**: Patronen voor multicloud- en hybride implementaties van AI-workloads

#### Geavanceerde functies
- **Automatisering van AI-pipelines**: MLOps-integratie met Azure Machine Learning-pipelines
- **Geavanceerde beveiliging**: Zero-trustpatronen, privé-eindpunten en geavanceerde bedreigingsbeveiliging
- **Prestatieoptimalisatie**: Geavanceerde afstemmings- en schaalstrategieën voor AI-toepassingen met hoge doorvoer
- **Wereldwijde distributie**: Patronen voor contentlevering en edge-caching voor AI-toepassingen

### Versie 3.0.0 (Gepland) - Vervangen door huidige release
#### Voorgestelde toevoegingen - nu geïmplementeerd in v3.0.0
- ✅ **Op AI gerichte inhoud**: Uitgebreide integratie met Microsoft Foundry (Voltooid)
- ✅ **Interactieve zelfstudies**: Praktisch AI-workshoplab (Voltooid)
- ✅ **Geavanceerde beveiligingsmodule**: AI-specifieke beveiligingspatronen (Voltooid)
- ✅ **Prestatieoptimalisatie**: Strategieën voor het afstemmen van AI-workloads (Voltooid)

### Versie 2.1.0 (Gepland) - Gedeeltelijk geïmplementeerd in v3.0.0
#### Kleine verbeteringen - enkele voltooid in de huidige release
- ✅ **Aanvullende voorbeelden**: AI-gerichte implementatiescenario's (Voltooid)
- ✅ **Uitgebreide FAQ**: AI-specifieke vragen en probleemoplossing (Voltooid)
- **Integratie van tools**: Uitgebreide handleidingen voor IDE- en editorintegratie
- ✅ **Uitbreiding van monitoring**: AI-specifieke patronen voor monitoring en waarschuwingen (Voltooid)

#### Nog gepland voor een toekomstige release
- **Mobielvriendelijke documentatie**: Responsief ontwerp voor leren op mobiele apparaten
- **Offline toegang**: Downloadbare documentatiepakketten
- **Uitgebreide IDE-integratie**: VS Code-extensie voor AZD + AI-workflows
- **Communitydashboard**: Realtime communitystatistieken en het bijhouden van bijdragen

## Bijdragen aan het wijzigingslogboek

### Wijzigingen melden
Zorg er bij bijdragen aan deze repository voor dat vermeldingen in het wijzigingslogboek het volgende bevatten:

1. **Versienummer**: Volgens semantisch versiebeheer (major.minor.patch)
2. **Datum**: Release- of updatedatum in de notatie JJJJ-MM-DD
3. **Categorie**: Toegevoegd, Gewijzigd, Verouderd, Verwijderd, Opgelost, Beveiliging
4. **Duidelijke beschrijving**: Beknopte beschrijving van wat er is gewijzigd
5. **Impactbeoordeling**: Hoe wijzigingen bestaande gebruikers beïnvloeden

### Categorieën van wijzigingen

#### Toegevoegd
- Nieuwe functies, documentatiesecties of mogelijkheden
- Nieuwe voorbeelden, sjablonen of leermiddelen
- Aanvullende tools, scripts of hulpprogramma's

#### Gewijzigd
- Wijzigingen in bestaande functionaliteit of documentatie
- Updates om de duidelijkheid of nauwkeurigheid te verbeteren
- Herstructurering van inhoud of indeling

#### Verouderd
- Functies of benaderingen die geleidelijk worden uitgefaseerd
- Documentatiesecties die op het punt staan te worden verwijderd
- Methoden waarvoor betere alternatieven bestaan

#### Verwijderd
- Functies, documentatie of voorbeelden die niet langer relevant zijn
- Verouderde informatie of verouderde benaderingen
- Overbodige of samengevoegde inhoud

#### Opgelost
- Correcties van fouten in documentatie of code
- Oplossing van gemelde problemen of kwesties
- Verbeteringen van nauwkeurigheid of functionaliteit

#### Beveiliging
- Beveiligingsgerelateerde verbeteringen of oplossingen
- Updates van aanbevolen beveiligingsprocedures
- Oplossing van beveiligingsproblemen

### Richtlijnen voor semantisch versiebeheer

#### Hoofdversie (X.0.0)
- Wijzigingen die niet achterwaarts compatibel zijn en actie van de gebruiker vereisen
- Aanzienlijke herstructurering van inhoud of indeling
- Wijzigingen die de fundamentele aanpak of methodologie veranderen

#### Subversie (X.Y.0)
- Nieuwe functies of inhoudelijke toevoegingen
- Verbeteringen die achterwaartse compatibiliteit behouden
- Aanvullende voorbeelden, tools of bronnen

#### Patchversie (X.Y.Z)
- Foutoplossingen en correcties
- Kleine verbeteringen aan bestaande inhoud
- Verduidelijkingen en kleine verbeteringen

## Feedback en suggesties van de community

We moedigen feedback van de community actief aan om dit leermateriaal te verbeteren:

### Feedback geven
- **GitHub-problemen**: Meld problemen of stel verbeteringen voor (AI-specifieke problemen zijn welkom)
- **Discord-discussies**: Deel ideeën en ga in gesprek met de Microsoft Foundry-community
- **Pull-aanvragen**: Draag rechtstreeks bij aan verbeteringen van de inhoud, met name AI-sjablonen en handleidingen
- **Microsoft Foundry Discord**: Neem deel aan het #Azure-kanaal voor discussies over AZD + AI
- **Communityforums**: Neem deel aan bredere discussies voor Azure-ontwikkelaars

### Feedbackcategorieën
- **Nauwkeurigheid van AI-inhoud**: Correcties van informatie over AI-service-integratie en -implementatie
- **Leerervaring**: Suggesties voor een verbeterde leerroute voor AI-ontwikkelaars
- **Ontbrekende AI-inhoud**: Verzoeken om aanvullende AI-sjablonen, -patronen of -voorbeelden
- **Toegankelijkheid**: Verbeteringen voor uiteenlopende leerbehoeften
- **Integratie van AI-tools**: Suggesties voor een betere integratie in AI-ontwikkelworkflows
- **AI-patronen voor productieomgevingen**: Verzoeken om patronen voor AI-implementatie in ondernemingen

### Reactietoezegging
- **Reactie op problemen**: Binnen 48 uur voor gemelde problemen
- **Functieverzoeken**: Beoordeling binnen één week
- **Bijdragen van de community**: Beoordeling binnen één week
- **Beveiligingsproblemen**: Onmiddellijke prioriteit met versnelde afhandeling

## Onderhoudsschema

### Regelmatige updates
- **Maandelijkse beoordelingen**: Nauwkeurigheid van inhoud en validatie van koppelingen
- **Driemaandelijkse updates**: Belangrijke toevoegingen en verbeteringen van de inhoud
- **Halfjaarlijkse beoordelingen**: Uitgebreide herstructurering en verbetering
- **Jaarlijkse releases**: Updates van hoofdversies met aanzienlijke verbeteringen

### Monitoring en kwaliteitsborging
- **Geautomatiseerde tests**: Regelmatige validatie van codevoorbeelden en koppelingen
- **Feedback van de community integreren**: Suggesties van gebruikers regelmatig verwerken
- **Technologie-updates**: Afstemming op de nieuwste Azure-services en azd-releases
- **Toegankelijkheidsaudits**: Regelmatige beoordeling aan de hand van principes voor inclusief ontwerp

## Beleid voor versieondersteuning

### Ondersteuning voor de huidige versie
- **Nieuwste hoofdversie**: Volledige ondersteuning met regelmatige updates
- **Vorige hoofdversie**: Beveiligingsupdates en kritieke oplossingen gedurende 12 maanden
- **Verouderde versies**: Alleen communityondersteuning, geen officiële updates

### Migratiehandleiding
Bij de release van hoofdversies bieden we:
- **Migratiehandleidingen**: Stapsgewijze instructies voor de overgang
- **Compatibiliteitsnotities**: Details over wijzigingen die niet achterwaarts compatibel zijn
- **Toolondersteuning**: Scripts of hulpprogramma's ter ondersteuning van de migratie
- **Communityondersteuning**: Speciale forums voor migratievragen

---

**Navigatie**
- **Vorige les**: [Studiegids](resources/study-guide.md)
- **Volgende les**: Ga terug naar [Hoofd-README](README.md)

**Blijf op de hoogte**: Volg deze repository om meldingen te ontvangen over nieuwe releases en belangrijke updates van het leermateriaal.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->