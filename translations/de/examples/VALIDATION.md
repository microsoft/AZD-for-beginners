# Beispiel eines Validierungsprotokolls

Prüfdatum: **10. Dezember 2026**. Dieses Protokoll unterscheidet ausführbare lokale
Anwendungen von Infrastrukturgerüsten, beispielhaften Unterrichtsfragmenten und
externen Projekten. Ein erfolgreicher Build oder ein gemockter Test beweist keine Bereitstellung.

## Planungs- und Release-Baseline

1. Öffentliche Release-Metadaten und unterstützte Laufzeit-/Lebenszyklen prüfen.
2. Die vier lokalen Anwendungen und die Retail-Infrastruktur bei Bedarf aktualisieren.
3. Gezielte Anwendungstests, Container-Builds, Infrastrukturvalidierung,
   englische Linkprüfungen und den strikten Workshop-Build ausführen.
4. Isolierte Azure-Tests durchführen, sofern Authentifizierung, regionale Kontingente und Netzwerk-
   zugriff dies zulassen; Hindernisse ausdrücklich dokumentieren.
5. Vor dem Einreichen des Pull Requests den Diff auf Zugangsdaten prüfen.

Das aktuelle stabile azd-Release ist
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
Der Dev-Container pinnt diese Version der CLI-Kernkomponente; das `azd:0` Feature-Tag ist ein
separates Versionsmerkmal. Die Mindestversion der Kernkomponente für das Foundry-Bundle, **1.37.0**, beträgt
eine Mindestanforderung und ist keine Behauptung, dass dies das neueste Release ist.

Release 1.40.2 bewahrt Anführungszeichen, Backslashes und Zeilenumbrüche bei der Bicep-/und Terraform-
Umgebungsvariablenersetzung. Führe `azd pipeline config` für vorhandene Pipelines erneut aus
und prüfe die neu generierte Variablenverarbeitung. Die Unterstützung von Erweiterungsanbietern in
`azd infra generate` ist **Vorschau**, und keine Anforderung für diese Beispiele.

| Abhängigkeit | Geprüftes aktuelles Release | Upstream-Quelle |
|---|---|---|
| Python | 3.15.3 in den getesteten Anwendungs-Images | [Python-Downloads](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Node.js-Releases](https://nodejs.org/en/about/previous-releases) |
| Flask | 3.1.3 | [PyPI](https://pypi.org/project/Flask/) |
| Werkzeug | 3.1.9 | [PyPI](https://pypi.org/project/Werkzeug/) |
| Gunicorn | 27.0.1 | [PyPI](https://pypi.org/project/gunicorn/) |
| pyodbc | 5.5.0 | [PyPI](https://pypi.org/project/pyodbc/) |
| OpenAI Python | 3.66.0 | [PyPI](https://pypi.org/project/openai/) |
| Azure Identity | 1.27.1 | [PyPI](https://pypi.org/project/azure-identity/) |
| Microsoft OpenTelemetry-Distro | 1.6.0 | [PyPI](https://pypi.org/project/microsoft-opentelemetry/) |
| Express | 5.3.0 | [npm](https://www.npmjs.com/package/express) |
| Axios | 1.22.0 | [npm](https://www.npmjs.com/package/axios) |
| Application Insights Node | 3.17.1 | [npm](https://www.npmjs.com/package/applicationinsights) |

Registry-Metadaten sind kein Installationsnachweis. Bei der ersten Installation der Abhängigkeiten wurde
ein Index verwendet, in dem aktuelle OpenAI-Versionen fehlten. Das öffentliche PyPI listete 3.66.0, aber der Wheel-
Metadaten-/Download-Endpunkt scheiterte beim TLS-Handshake vom Validierungshost aus.
Dieselbe **offizielle GitHub-Release-Kennung 3.66.0** wurde erfolgreich installiert und bestand
`pip check`, sechs gemockte Regressionstests und Live-Inferenz. Es wurden keine Zertifikatsprüfungen
deaktiviert. Der standardmäßige PyPI-Installationspfad hängt weiterhin davon ab, ob dein
Netzwerk auf das CDN des Pakets zugreifen kann.

## Matrix für Anwendungen und Infrastruktur

| Beispiel | Umfang | Validierungsstatus |
|---|---|---|
| [Flask-API](../../../examples/container-app/simple-flask-api) | CRUD-Anwendung im Arbeitsspeicher | Python-3.15-AMD64-Image, gezielte CRUD-Regressionstests, echte lokale und bereitgestellte CRUD-HTTP-Tests, Konsistenz der Abhängigkeiten, Bicep, azd-Vorschau und vollständige Azure-Bereitstellung erfolgreich |
| [Microservices](../../../examples/container-app/microservices) | Gateway und schreibgeschützte Produkt-API | Node-26-/und Python-3.15-Images, gezielte Regressionstests, echte HTTP-/Fehlerwiederherstellung, Bicep, Azure-Vorschauen/Bereitstellungen, tatsächliche Erfassung von Serveranfragen und drei dienstübergreifend korrelierte Vorgänge erfolgreich |
| [Datenbank](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 26 Container-Regressionstests, natives ODBC 18, Gunicorn ohne Root-Rechte, Bicep-/Schema, Azure-Vorschau und Bereitstellung in West US 3 erfolgreich. Zwei Bootstrap-Durchläufe, Überprüfung der fünf dauerhaft gespeicherten Produkte mit einer neuen Verbindung und der korrekten SQL-Identität sowie tatsächliche HTTP-Lesezugriffe mit verwalteter Identität erfolgreich |
| [Chat](../../../examples/azure-openai-chat) | Lokale CLI, kennwortloses Foundry-Projekt/Modell | Sechs Regressionstests, Konsistenz der Abhängigkeiten, Bicep, Azure-Vorlagenvalidierung, azd-1.40.2-Vorschau/Paket-/Bereitstellung, Live-Inferenz und Gesprächsverlauf erfolgreich |
| [Retail](../../../examples/retail-multiagent-arm-template) | Infrastruktur- und Hello-World-Platzhalter | Standard-/Bereitstellung in einer einzelnen Region, West US 3, sowie beide HTTP-Prüfungen der Platzhalter erfolgreich. Nachprüfung: 11 Regressionstests zum Datenschutz von Modell-/Antworten/und echte Bestands-/Embedding-Inferenz erfolgreich; die vollständige Bereitstellung in mehreren Regionen bleibt wie unten beschrieben blockiert |

Der Standardwert für den Chat `gpt-6.1-sol` (`2026-09-29`) und der Standardwert für den Retail-Bestand
`gpt-5.4-mini` (`2026-03-17`) waren aufgeführt als `GenerallyAvailable` im Katalog in East US 2.
Retail-Embeddings verwenden `text-embedding-3-small` Version `1`, nicht das ältere
Ada-Embedding-Modell. Dies ist eine zeitgebundene Beobachtung und keine Zusicherung der Verfügbarkeit
in jeder Region oder jedem Abonnement. Jede Region einzeln prüfen und
veraltete/eingestellte Versionen vor der Bereitstellung ausschließen.

Das neue dedizierte Foundry-Konto/Projekt/Modell wurde erfolgreich bereitgestellt. Die tatsächliche
kennwortlose v1-Inferenz gab das angeforderte Wort mit 31 gemeldeten Tokens zurück;
eine zweite Anfrage verwendete korrekt den vorherigen Gesprächskontext. Das Konto meldet
`disableLocalAuth: true`. Es wurde kein API-Schlüssel abgerufen oder gespeichert.

Der Retail-Test zeigt, warum eine erfolgreiche ARM-Validierung und ein Modellkontingent
keine Kapazitätsreservierungen darstellen: Search in East US 2 gab zurück `InsufficientResourcesAvailable`.
Der fehlgeschlagene Vorgang wurde untersucht. Mit ausdrücklicher Zustimmung des Benutzers wurde ein separater
Standardtest in West US 3 für eine/einzelne Region anschließend erfolgreich bereitgestellt. Die Platzhalterendpunkte beider Tests
wurden geprüft, und die Search-Ressource des vollständigen Wiederholungsversuchs
meldete eine erfolgreiche Bereitstellung auf der Standardstufe. Diese ersten Tests
validierten weder die Bereitstellung in mehreren Regionen noch die Bestands-/Embedding-Inferenz oder eine funktionierende
Agentenanwendung. Die Nachprüfung ergänzt tatsächliche Aufrufe für Bestand und Embeddings,
behauptet jedoch nicht, dass eine funktionierende Agentenanwendung vorliegt.

Die vollständige Prüfung der Standardmodelle deckte auch echte Konfigurationsfehler auf: Das aktuelle
Bestandsmodell fehlte in West US 2 und die ausgewählte regionale Embedding-SKU
fehlte in France Central. Die Standardwerte verwenden nun West US 3 für den Bestand und
`GlobalStandard` für Embeddings. Alle Prüfungen von Standardmodell-/version,/SKU- und aggregierten
Kontingenten bestehen für die drei konfigurierten Regionen. Globale Verarbeitung bedeutet nicht, dass die Daten in der Region des Kontos verbleiben.
in der Region des Kontos verbleiben.

Die Telemetrieaktualisierung betrifft das Verhalten und ist nicht nur eine Erhöhung der Abhängigkeitsversion: Die SDKs müssen gestartet werden,
bevor ihre Webframeworks importiert werden. Auch der transitive OpenTelemetry-Abhängigkeitsgraph von Node
benötigte die dokumentierten kompatiblen API-/Exporter-Überschreibungen; ein blindes Mischen
von Provider-Generationen führte zu wirkungslosem Tracing. Echte SDK-Span-Regressionstests decken
dies nun ab, und neu erstellte Azure-Images gaben die Server-Spans beider Dienste mit gemeinsamen
Operations-IDs aus. Das einfache Flask-Beispiel schreibt weiterhin nur in stdout; eine Insights-Ressource
instrumentiert diese Anwendung nicht automatisch.

Der SQL-Cloudtest deckte zwei Fehler auf, die bei gemockten Lesezugriffen nicht sichtbar waren. Der
Datenbankbenutzer muss der verwalteten Identität mit der **Client-ID**, zugeordnet sein, und die ODBC-
Verbindung muss eine einzelne Transaktion mit einem expliziten Commit verwenden. Ein verschachtelter Vorgang
`BEGIN TRANSACTION` meldete zuvor Erfolg, ohne das Schema,
die Seed-Zeilen oder den Benutzer dauerhaft zu speichern. Zustandsbehaftete Regressionstests decken nun Commit und Rollback ab.
Das neu erstellte Image führte das Bootstrap zweimal aus; anschließend überprüfte eine neue Administratorverbindung
genau fünf dauerhaft gespeicherte Zeilen und den SQL-Benutzer mit der Client-ID. Die
verwaltete Identität der bereitgestellten App gab die erwartete Integritätsantwort, fünf
Produkte mit exakt den erwarteten JSON-Feldern und Preisen, passende Produktdetails und einen
korrekten 404-Fehler für ein fehlendes Produkt zurück. Die reine Entra-Authentifizierung für SQL ist aktiviert und
die Administratorauthentifizierung der Registry ist deaktiviert.

Die erste SQL-Region gab zurück `ProvisioningDisabled`; ein ausdrücklich genehmigter
Wiederholungsversuch in West US 3 war erfolgreich. Die HTTPS-Proxyadresse des Validierungshosts
unterschied sich außerdem von seiner SQL-Verbindungsadresse. Für das Bootstrap wurde nur die exakt von SQL ermittelte Client-
Adresse freigegeben; kein Token, keine Adresse und kein unverarbeiteter Verbindungsfehler
wurden veröffentlicht.

Die dedizierten Foundry-Ressourcen bleiben auf Wunsch des Benutzers bestehen und können
weiterhin Kosten verursachen. Die Bereinigung aller sechs übrigen Testressourcengruppen wurde
genehmigt und eingeleitet. Die Abwesenheit aller sechs ursprünglichen temporären Gruppen ist nun bestätigt,
einschließlich der zuvor noch ausstehenden Microservices-Gruppe. Die nachträglich erstellten
Retail-Ressourcen blieben zunächst zur Überprüfung bestehen; ihre separat genehmigte
Bereinigung ist inzwischen abgeschlossen und die Abwesenheit der Gruppe wurde bestätigt. Auch die ungenutzte
Ausweichgruppe ist nachweislich nicht mehr vorhanden. Die dedizierten Foundry-Ressourcen für den Chat
bleiben bestehen. Andere Ressourcengruppen wurden nicht angetastet.

## Nachprüfungen und sichere Bereitstellungspläne

Die Nachprüfung verwendet generierten Testtext und saubere öffentliche Quellen, keine privaten
Anwendungsdaten. Zu den öffentlichen Belegen gehören Paketversionen, öffentliche Commit-IDs,
Prüfungen und Ergebnisse; ausgeschlossen sind Zugangsdaten, private Endpunkte, Konto- und
Ressourcenkennungen, unverarbeitete Umgebungsvariablen-Dumps, Modelltext und Vektorwerte.

Builds und lokale Tests sind von Cloud-Bereitstellungen getrennt. Die fünf externen
Bereitstellungspläne unten werden **nicht ausgeführt und sind nicht zur Bereitstellung freigegeben**; jeder
erfordert eine erneute Prüfung der Dienstverfügbarkeit, Kontingente, Berechtigungen und Datenschutzanforderungen.

### Tatsächliche Aufrufe für Retail-Bestand und Embeddings

Bei einem isolierten Versuch mit mehreren Regionen wurde eine Bestandsbereitstellung in West US 3
und eine Embedding-Bereitstellung in France Central erstellt. Das Bestandsmodell beantwortete korrekt
eine erfundene Produkt-/SKU-Frage mit einer abgeschlossenen Antwort und positiver
Tokennutzung. Das Embedding-Modell gab zwei eindeutig indizierte, endliche, von null verschiedene
Vektoren mit **1.536 Dimensionen**, und positiver Nutzung zurück. Beide Aufrufe verwendeten kurzlebige
Entra-Token im Prozessspeicher; es wurde kein API-Schlüssel abgerufen.

Das Standardgerüst in East US 2 stieß nach erfolgreicher ARM-Validierung und einer Vorschau, die nur die Erstellung umfasste, weiterhin auf einen Search-Kapazitätsfehler.
Ein ausdrücklich genehmigter Ausweichversuch in West US 3 wurde anschließend durch eine dienstseitige Bereitstellungseinschränkung blockiert;
er erstellte keine Ausweichgruppe. Weitere Bereitstellungsversuche wurden eingestellt. Der Azure-
Support muss diese Einschränkung beheben; ein Wechsel von Identitäten, Regionen oder APIs ist
keine Umgehungslösung.
keine Umgehungslösung.

Auf Wunsch des Benutzers wurden beide ursprünglichen ARM-Orchestrierungen abgebrochen und
bestätigt `Canceled`. Abgeschlossene Ressourcen der Nachprüfung blieben zunächst zur Überprüfung bestehen.
Der Benutzer genehmigte später die Löschung ausschließlich der noch vorhandenen
Retail-Validierungsgruppe und bestätigte ausdrücklich, dass die dedizierte Foundry-Gruppe für den Chat bestehen bleiben soll.
Die Retail-Löschung wurde abgeschlossen, und eine anschließende explizite Existenzprüfung bestätigt,
dass die Gruppe nicht mehr vorhanden ist. Die beibehaltene Foundry-Gruppe ist weiterhin vorhanden; alle sechs ursprünglichen
temporären Gruppen und die ungenutzte Ausweichgruppe wurden ebenfalls überprüft und sind nicht mehr vorhanden.
Die abschließende Prüfung war schreibgeschützt: Es wurde keine Löschung erneut eingereicht, keine vorläufig gelöschten Elemente
endgültig gelöscht und keine weitere Bereitstellung versucht. Die beibehaltenen Foundry-
Ressourcen können weiterhin Kosten verursachen; Abrechnungsdaten für gelöschte Ressourcen können verzögert eintreffen.

Neues primäres/Bewertungskonto und eine vollständige Bereitstellung des Gerüsts in mehreren Regionen bleiben
**nicht zertifiziert**. Die beibehaltene Foundry-Bereitstellung für den Chat war nicht betroffen.

Der wiederverwendbare [synthetische Smoke-Checker](../../../examples/retail-multiagent-arm-template/verify_inference.py)
erfordert alle vier Bereitstellungen und schlägt fehl, wenn eine davon fehlt. Seine Prüfungen der Antwort,
der Embedding-Form, des HTTPS-Ziels, der Ablehnung von Weiterleitungen und der Schwärzung von Fehlern
sind durch die Retail-Testsuite abgedeckt. Eine erfolgreiche HTTP-Antwort ohne den erwarteten vollständigen
Text, positive Nutzung oder die erforderliche Vektorform gilt nicht als Erfolg.

### Vollständiger Build des Dev-Container-Images

Das vollständige Features-Image lässt sich erfolgreich erstellen mit **Python 3.15 Bookworm**. Der
Trixie-Versuch deckte zwei Einrichtungsfehler auf: Das Docker-Feature erforderte die
Auswahl von Docker CE (`moby: false`), und beim Azure-CLI-Paket der Distribution waren die
Importe `monitor` fehlerhaft. Bookworm installiert das Azure CLI von Microsoft- `rdbms` Paket mit seiner eigenen Python-Umgebung; CLI und Anwendung benötigen nicht
dieselbe Interpreter-Version. Auch die optionale Installation von Node-Paketen wurde
angepasst, um einen unnötigen, fehleranfälligen npm-Registry-Pfad zu vermeiden.
angepasst, um einen unnötigen, fehleranfälligen npm-Registry-Pfad zu vermeiden.

Das fertige Image wurde
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
Es meldet Python für die Anwendung **3.15.2**, Azure CLI **2.94.1**, und die
mitgelieferte Python-Version der CLI **3.14.10**. Der Python-Patchstand des Dev-Container-Images unterscheidet sich von dem der
separat getesteten Anwendungs-Images mit Version 3.15.3; ein übereinstimmendes Minor-Version-Tag
bedeutet nicht, dass auch der Patchstand identisch ist.

Der **standardmäßige Post-Create-Befehl schlägt im Validierungsnetzwerk weiterhin beim TLS-Handshake des öffentlichen PyPI-Dateihosts fehl
beim TLS-Handshake des öffentlichen PyPI-Dateihosts fehl**. Mit einem ausdrücklich ausgewählten,
zertifikatsgeprüften öffentlichen Mirror sind Post-Create und die strikte Workshop-Kompilierung erfolgreich.
In diesem Durchlauf sind außerdem `az monitor --help`, die MySQL-Hilfe und die tatsächliche Bicep-Kompilierung erfolgreich.
Der Mirror ist optional und nicht in der Standardkonfiguration festgelegt; siehe
den [Dev-Container-Leitfaden](../docs/chapter-01-foundation/dev-containers.md).
Die Zertifikatsprüfung wurde nicht deaktiviert.

Für die Builds wurde ein exportierter öffentlicher Checkout ohne Git/Cloudzustand oder Benutzerprofile verwendet,
ohne SSH-Agenten, Registry-Authentifizierung, private Umgebungsdateien oder eingebundenen
Docker-Socket des Hosts. Es wurde kein privilegierter Container ausgeführt. Die Installation des Docker-Features
und die Client-Tools sind abgedeckt; das Verhalten des privilegierten Docker-in-Docker-Daemons und der
interaktive Start von VS Code/und Codespaces sind durch diese Prüfungen **nicht** zertifiziert.

### Externe Quell-Pins und Umfang der Validierung

Die externe Nachprüfung verwendet diese exakten öffentlichen Commits und keinen veränderlichen Branch.
Der Nenner beträgt **20 bereitstellbare Anwendungseinheiten**: separat gezählt
Dienste zählen separat, während ein kombiniertes API-/Frontend-Image einmal zählt.
Quellkompilierung, Container-Image-Erstellung, lokaler HTTP-Smoke-Test und Azure-
Bereitstellung sind unterschiedliche Evidenzstufen; keine ersetzt die nächste.

| Externes Repository | Archiviert | Einheiten | Angehefteter öffentlicher Commit |
|---|---|---:|---|
| todo-nodejs-mongo | Ja | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | Ja | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | Ja | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | Ja | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | Nein | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | Nein | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | Nein | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | Nein | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | Ja | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | Nein | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

Archivierte Quellen bleiben historische Referenzen, unabhängig davon, ob ein Build
erfolgreich ist. Die fünf folgenden Pläne gelten nur für gepflegte Referenzen und
genehmigen weder die Ausführung in der Cloud noch Änderungen an ihrem Upstream-Code.

**Elf von 20 Prüfungen auf Einheitenebene abgeschlossen:** vier Container-Images, zwei C# API
Release-Kompilierungen und fünf Java-Modul-Builds/Tests (sieben Tests bestanden).
Nur das Go-Image verwendete den Standard-Paketpfad; die anderen drei erfolgreichen
Images verwendeten einen expliziten öffentlichen Python-Mirror. Beide C# APIs benötigten den
alternativen offiziellen NuGet-v2-Endpunkt. Dies sind keine elf erfolgreichen End-to-End-Anwendungs-
oder Azure-Bereitstellungstests. Das Search-Ergebnis umfasst das Backend-Image, nicht
das Frontend-Paketieren oder Bereitstellungs-Hooks.

Die übrigen **neun Einheiten wurden nicht abgeschlossen**. Die standardmäßigen Python-Downloads scheiterten an
TLS-Problemen des öffentlichen Datei-Hosts; npm erzeugte weiterhin interne Installationsfehler oder scheiterte mit aktivierter Zertifikatsprüfung und ausgewähltem TLS 1.2. Ein npm-Exitcode von
null wurde nicht als Erfolg gewertet, wenn erforderliche Build-Tools fehlten.
null wurde nicht als Erfolg gewertet, wenn erforderliche Build-Tools fehlten.
Die archivierte Python-Todo-API hat außerdem einen unabhängigen Fehler bei den Testabhängigkeiten:
in den deklarierten Anforderungen fehlt `httpx`, daher scheiterte die Testauflistung, bevor ein
Test oder eine Datenbankaktion ausgeführt wurde.

### Externe Build-Nachweise auf Einheitenebene

Die unten aufgeführten Quellpfade sind relativ zu den angehefteten öffentlichen Repositories. Sprach-
Befehle wurden in kurzlebigen Linux-Containern in den angegebenen Verzeichnissen ausgeführt;
Java-Befehle wurden vom Repository-Stammverzeichnis aus ausgeführt. Die Image-Zeilen beziehen sich auf
`docker build -f Dockerfile .` aus dem angegebenen öffentlichen Kontext, mit einer Docker-Client-Konfiguration ohne Authentifizierung, deren Socket nicht in einen
Container eingebunden wurde. Der Upstream-Anwendungscode wurde nicht geändert. Bei Python-Dockerfile-Kopien wurde
nur der Pakettransport angepasst.
nur der Pakettransport angepasst.
Die in den externen Quellen deklarierten SDK-/Basis-/und Runtime-Versionen wurden getestet, nicht
modernisiert oder für die aktuelle lokale Release-Baseline dieses Kurses zertifiziert.

| Einheit | Quellpfad | Befehl und Ergebnis |
|---|---|---|
| Node-Todo-Web | `src/web` | `npm ci --include=dev`: Exitcode 0 mit internem npm-Exit-Handler-Fehler; `npm run build`: Exitcode 127, fehlt `tsc` |
| Node-Todo-API | `src/api` | Gleiches Installationsergebnis; `npm run build`: Exitcode 127, erforderliches Prebuild fehlt `eslint` |
| C# SQL-API | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` und `dotnet build Todo.Api.csproj -c Release --no-restore`: beide Exitcode 0, zwei Nullable-Warnungen |
| C# SQL-Web | `src/web` | `npm ci --include=dev`: Exitcode 0 mit internem Fehler; `npm run build`: Exitcode 127, fehlt `tsc` |
| C# Function-API | `src/api` | Wiederherstellung mit derselben expliziten Konfiguration: Exitcode 0; `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: Exitcode 0, einschließlich der Wiederherstellung der generierten WorkerExtensions |
| C# Function-Web | `src/web` | `npm ci --include=dev`: Exitcode 0 mit internem Fehler; `npm run build`: Exitcode 127, fehlt `tsc` |
| Python-Todo-API | `src/api` | Standardmäßiger Docker-Build: PyPI-TLS-Fehler. Mit Mirror `pip install -r requirements.txt -r requirements-test.txt`: Exitcode 0; `pytest -s -q tests`: Exitcode 4 beim Import, fehlt `httpx`. Kein erfolgreicher Image-Build mit Mirror |
| Python-Todo-Web | `src/web` | `npm ci --include=dev`: Exitcode 0 mit internem Fehler; `npm run build`: Exitcode 127, fehlt `tsc` |
| Store Node | `node-service` | Dockerfile-Build: Exitcode 1 bei `npm install`; kein Image |
| Store Python | `python-service` | Dockerfile-Kopier-Build mit Mirror: Exitcode 0 |
| Store Go | `go-service` | Standardmäßiger Dockerfile-Build: Exitcode 0; netzwerkisolierter lokaler `GET /inventory?id=smoke` gab die erwartete Standardantwort zurück |
| Kombiniertes AI-Chat-Image | `src` | Dockerfile-Kopier-Build mit Mirror: Exitcode 1 bei NodeSource/APT-Einrichtung nach den Python-Abhängigkeiten. Separater pnpm-Bootstrap scheiterte wegen striktem TLS; Frontend-Build nicht erreicht |
| Kombiniertes AI-Agents-Image | `src` | Gleiche Fehler in der Image-Build-Phase und beim pnpm-Bootstrap; Frontend-Build nicht erreicht |
| Search-Backend-Image | `app/backend` | Dockerfile-Kopier-Build mit Mirror: Exitcode 0; Frontend, Tests, Hooks und Cloud-Smoke-Test nicht ausgeführt |
| Contoso-Chat-API-Image | `src/api` | Dockerfile-Kopier-Build mit Mirror: Exitcode 0; keine Inferenz/auswertung |
| Java-API-Gateway | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: Exitcode 0, vier Tests |
| Java-Kunden | `src/spring-petclinic-customers-service` | Derselbe Maven-Befehl mit `-pl spring-petclinic-customers-service`: Exitcode 0, ein Test |
| Java-Tierärzte | `src/spring-petclinic-vets-service` | Derselbe Maven-Befehl mit `-pl spring-petclinic-vets-service`: Exitcode 0, ein Test |
| Java-Besuche | `src/spring-petclinic-visits-service` | Derselbe Maven-Befehl mit `-pl spring-petclinic-visits-service`: Exitcode 0, ein Test |
| Java-Chat-Agent | `src/spring-petclinic-chat-agent` | Derselbe Maven-Befehl mit `-pl spring-petclinic-chat-agent`: Exitcode 0; keine Tests gemeldet und kein Modell aufgerufen |

Bei den fünf Todo-Frontends/und APIs, deren npm-Kompilierung fehlschlug, wurde
`npm ci --include=dev` mit `NODE_OPTIONS=--tls-max-v1.2` und weiterhin aktiviertem striktem SSL verwendet. Der gemeinsame
Versuch für die beiden AI- `npm install -g pnpm@10.6.0` Quickstarts endete mit Exitcode 1 aufgrund eines TLS-Handshake-Alarms. Syntaxprüfungen und abgeschlossene
Installationen von Abhängigkeiten zählen nicht als erfolgreiche Anwendungs-Builds.
Installationen von Abhängigkeiten zählen nicht als erfolgreiche Anwendungs-Builds.

Die alternative Python-Quelle wurde
`https://pypi.tuna.tsinghua.edu.cn/simple`und explizit ausgewählt mit
`--index-url` in sauberen Build-Arbeitsverzeichnissen, niemals als dauerhafte Host-Einstellung.
Die Zertifikatsprüfung blieb aktiviert. Ein öffentlicher Mirror ist eine separate
Vertrauensentscheidung für die Paketquelle und keine Möglichkeit, private Abhängigkeiten oder
Anwendungsdaten zu übertragen; verwenden Sie für Ihre eigene Arbeit eine organisationsgenehmigte Quelle.

Beide C# Builds verwendeten .NET-8-SDK-Container und eine kurzlebige `/workspace/NuGet.Config`
deren Paketquellenliste nur `https://www.nuget.org/api/v2/`.
Der Function-Build übergab diese Quelle auch explizit für die Wiederherstellung der generierten
WorkerExtensions. Diese temporären Einstellungen wurden nicht in den Upstream übernommen.
Die erfolgreiche Kompilierung archivierter Quellen ist keine Befürwortung ihrer Runtime-Unterstützung.

Es wurden keine externen AZD-Hooks, Cloud-Bereitstellungen, Modellaufrufe, Änderungen an gemeinsam genutzten Datenbanken
oder privilegierten Runtime-Tests ausgeführt. Die Java-Kompilierungs-/Tests zertifizieren nicht dessen
Container-Images oder Dienste. Der Go-HTTP-Smoke-Test ist hier der einzige externe Runtime-Smoke-Test für einen Dienst; die übrigen erfolgreichen Prüfungen sind ausschließlich
Builds/und Tests.

### Externer Bereitstellungsplan: Container Apps Store API

Verwenden Sie eine neue, dedizierte Ressourcengruppe in einer separat genehmigten Region. Die Basiskonfiguration benötigt
eine private Registry, eine Container-Apps-Umgebung, drei Dienste, Log Analytics,
Application Insights, Cosmos DB, einen Datenbank-/Container für Bestellungen und Dapr-State.
Der Cosmos-Container hat eine maximale automatische Skalierung von 4.000 RU/s. Deaktivieren Sie die optionale API-
Management-Funktion beim ersten Test, statt deren Bicep-Standardwert zu übernehmen.

Klären Sie vor der Bereitstellung die Upstream-Parameter für Registry-Benutzername und/Passwort
sowie die Dapr-State-Komponente mit Cosmos-Schlüssel. Bevorzugen Sie auf den erforderlichen Umfang beschränkte Registry-Pulls per verwalteter Identität und unterstützten Dapr-State-Zugriff über Entra. Schreiben Sie keine Anmeldedaten in eine
Parameterdatei und ändern Sie die externe Vorlage nicht stillschweigend, um sie anschließend als validiert zu bezeichnen.
Dieser Plan benötigt vor der Genehmigung eine separat geprüfte passwortlose Konfiguration.
Dieser Plan benötigt vor der Genehmigung eine separat geprüfte passwortlose Konfiguration.
Erstellen Sie anschließend die Images,/übertragen Sie die drei Images, validieren Sie die geprüfte Vorlage und Vorschau,
stellen Sie sie bereit und testen Sie `/`, `/inventory?id=smoke`sowie ausdrücklich genehmigte synthetische
Bestellschreibvorgänge/und -lesevorgänge. Belassen Sie alle Ressourcen bis zur Prüfung; löschen Sie erst nach separater Genehmigung der Bereinigung genau diese
dedizierte Ressourcengruppe.

### Externer Bereitstellungsplan: AI-Chat-Quickstart

Verwenden Sie eine neue Ressourcengruppe und ein neues AI-Projekt, nicht das beibehaltene Kursprojekt. Die Upstream-
Basiskonfiguration umfasst ein AI-Konto,/ein Projekt und eine Chat-Bereitstellung, Storage, Registry,
Monitoring, eine Container-Apps-Umgebung,/eine App, Workload-Identität und Rollenzuweisungen.
Search ist optional und standardmäßig deaktiviert. Prüfen Sie die Upstream-Modell-/Version/und
Kapazität anhand des aktuellen regionalen Katalogs, statt anzunehmen, dass die Standardwerte weiterhin geeignet sind.
Kapazität anhand des aktuellen regionalen Katalogs, statt anzunehmen, dass die Standardwerte weiterhin geeignet sind.

Prüfen Sie die `preup` Umgebungsvalidierungs- und `postdeploy` Skripte, bevor Sie sie ausführen
`azd up`. Bestätigen Sie die Region, das Modellkontingent, die Berechtigungen für Rollenzuweisungen und den schlüssellosen Workload-Zugriff; lassen Sie die Aufzeichnung von GenAI-Inhalten deaktiviert. Nach der Vorlagenvalidierung,
Vorschau und ausdrücklichen Bereitstellungsgenehmigung testen Sie die UI-Startseite und eine
synthetische/Anfrage mit vollständiger Ausgabe. Behalten Sie die neuen Ressourcen bis zur
synthetischen `/chat` Prüfung; die Bereinigung erfordert die Genehmigung für genau diese Ressourcengruppe, einschließlich des Verhaltens beim vorläufigen Löschen.
Prüfung; die Bereinigung erfordert die Genehmigung für genau diese Ressourcengruppe, einschließlich des Verhaltens beim vorläufigen Löschen.

### Externer Bereitstellungsplan: AI-Agents-Quickstart

Verwenden Sie eine weitere neue Ressourcengruppe und ein neues/Projekt in einer Region, die von der angehefteten Bicep-
(`eastus`, `eastus2`, `swedencentral`, `westus`Konfiguration zugelassen wird, oder `westus3`), vorbehaltlich der aktuellen Verfügbarkeit von
Agenten-/Modellen. Die Basiskonfiguration umfasst ein AI-Konto,/ein Projekt und ein Modell,
Storage, Registry, Monitoring, eine Container-Apps-Umgebung,/eine App, Workload-
Identität und Rollenzuweisungen. Optionales Search und Embeddings sind standardmäßig deaktiviert.
Die Modelleinstellungen in Parameterdatei und Bicep-Fallback unterscheiden sich; klären Sie sie ausdrücklich.

Prüfen Sie alle AZD-Hooks, deaktivieren Sie die Inhaltsaufzeichnung von Nachrichten, validieren Sie das gewählte
Modell,/die Version,/SKU,/Kapazität und erstellen Sie vor der Genehmigung eine Vorschau, die nur die Erstellung umfasst.
Stellen Sie anschließend bereit/und deployen Sie mit dem geprüften `azd up` Ablauf, testen Sie `/`und nutzen Sie
den Endpunkt des Beispiels `/agent` mit synthetischen Eingaben. Agentenbewertung oder
Red-Team-Workflows sind separate, kostenpflichtige Vorgänge und keine automatischen Smoke-
Tests. Behalten Sie Ressourcen und synthetische Testdaten bis zur Prüfung; die Bereinigung
erfordert eine separate Genehmigung für genau diese Ressourcengruppe.

### Externer Bereitstellungsplan: Search + OpenAI-Demo

Wählen Sie zunächst das Hosting-Ziel: Die angehefteten Bicep-Standardwerte verwenden App Service mit einem
B1-Plan, obwohl die README Container Apps erwähnt. Der anfängliche Plan umfasst einen
neuen B1-Plan,/eine Web-App, Basic Search, OpenAI-Chat- und/Embedding-Bereitstellungen, Storage und
Monitoring. Lassen Sie optionales Speech, den Cosmos-Verlauf, Evaluierung und Cloud-Ingestion deaktiviert.
Wählen Sie Modellnamen, Versionen, Bereitstellungsnamen, SKUs und Kapazitäten ausdrücklich und aktuell aus; die Umgebungsersetzungen sind keine validierten Bereitstellungsstandards.
Wählen Sie Modellnamen, Versionen, Bereitstellungsnamen, SKUs und Kapazitäten ausdrücklich und aktuell aus; die Umgebungsersetzungen sind keine validierten Bereitstellungsstandards.

Prüfen Sie AZD-Hooks und das Indexierungsverhalten, verwenden Sie nur generierte Dokumente und bestätigen Sie die
Entra-Rollen für den Search-/OpenAI- und/Storage-Zugriff der App. Nach regionalen Prüfungen,
Validierung,/Vorschau und Bereitstellungsgenehmigung führen Sie den geprüften `azd up`Ablauf aus, überprüfen
`/`und prüfen eine synthetische `/chat` Antwort mit erwarteten Zitaten. Legen Sie niemals
private Dokumente im Seed-Datenverzeichnis ab. Search kann auch nach einer unterbrochenen Bereitstellung Kosten verursachen.
Behalten Sie die dedizierte Ressourcengruppe zur Prüfung bei und
beantragen Sie später die Genehmigung zur Bereinigung genau dieses Bereichs.

### Externer Bereitstellungsplan: Java auf Container Apps

Verwenden Sie eine neue, dedizierte Ressourcengruppe in einer vom Upstream zugelassenen Region. Die Basiskonfiguration umfasst eine
Registry, Identitäten, ein VNet-/Subnetz, eine Container-Apps-Umgebung, drei verwaltete Java-
Komponenten, fünf App-Dienste, eine MySQL-Flexible-Server-/Datenbank, Monitoring und
OpenAI. Die Datenbankstandards sind Burstable B1ms, 20 GB, siebentägige Sicherung und keine Hochverfügbarkeit.
Prüfen Sie den veralteten Embedding-Standard und die veralteten Images anhand des aktuellen Lebenszyklus
und Image-Supports, bevor Sie eine Bereitstellungskonfiguration auswählen.

Klären Sie zunächst eine zweite Abweichung: Die Parameter wählen veraltete vorgefertigte MCR-
Images aus, während `azure.yaml` Quell-Builds beschreibt und sein benutzerdefinierter `up` Workflow
nur die Bereitstellung vornimmt. Legen Sie ausdrücklich fest, ob vorgefertigte oder aus dem Quellcode erstellte Images verwendet werden sollen; keiner der beiden Wege ist durch einen Maven-Build zertifiziert. Klären Sie außerdem das Bootstrap-Verfahren für das Administratorkennwort
sowie die weitreichende Firewallregel für Azure-Dienste für die Datenbank, bevor Sie die Bereitstellung genehmigen.
sowie die weitreichende Firewallregel für Azure-Dienste für die Datenbank, bevor Sie die Bereitstellung genehmigen.
Bevorzugen Sie den passwortlosen Datenbank-/Bootstrap-Zugriff, sofern unterstützt; keine Passwort-
datei oder Befehlszeile mit Geheimnissen ist durch diesen Plan autorisiert. Nach diesen
Entscheidungen sollten Sie Hooks überprüfen und die Vorschau validieren,/den ausgewählten Image-Pfad bereitstellen und
das Gateway sowie schreibgeschützte Petclinic-Routen testen. Ein synthetischer Chat-Agent-Aufruf ist
eine separate Modellprüfung. Bewahren Sie alles zur Überprüfung auf; spätere Bereinigungen müssen
auf die ausdrücklich autorisierte Gruppe beschränkt bleiben, nicht auf wiederverwendete externe Ressourcen.

## Dokumentation und Grenzen der Testabdeckung

Die vorhandene Unit-Test-Suite des Link-Checkers besteht, und der strikte MkDocs-Workshop-Build
besteht nach dem Wiederherstellen von `requirements-dev.txt` in einer isolierten Umgebung.
Die abschließende Offline-Prüfung auf Englisch meldet **67 Dateien, 725 lokale Links, null Fehler**;
ihre 272 externen URLs sind inventarisiert, wurden aber nicht abgerufen.

Die englischen Kapitel enthalten teilweise Bicep-,/YAML- und/Python-Integrationsfragmente sowie manuelle
Befehle und unabhängig gepflegte externe Vorlagen. Sie sind **nicht alle
eigenständige, ausführbare Anwendungen**. Führen Sie nicht jeden abgegrenzten Codeblock als Skript aus
und stellen Sie externe Projekte nicht als durch diese lokalen Tests verifiziert dar. Vorhandene, datierte
November-Reviews sind historische Belege und keine neu im Dezember ausgeführten Tests.

Bei der ersten Prüfung wurden die Codeblock-Inventare der Root-README, der englischen Kapitel,
der Ressourcen und des Workshops erfasst; dabei wurden **42 Python-Blöcke gefunden,**, die alle mit Python 3.13s
`ast.parse`. Damit wird nur die
Syntax geprüft, nicht Importe, Dienstkompatibilität, fehlender umgebender Anwendungscode,
Anmeldedaten oder Laufzeitverhalten. Dasselbe Inventar umfasst 105 Bicep-
Fragmente, 59 YAML-Blöcke und 474 einfache Bash-Blöcke; sie wurden nicht massenhaft ausgeführt.
Die Bash-Einrichtungs-/Skripte für Retail sowie das PowerShell-Einrichtungsskript bestehen die Syntaxprüfungen.
Bei der ersten Prüfung wurden weder das Dev-Container-Image noch dessen/Features durchgängig erstellt;
die Ergebnisse der Nachprüfung unterscheiden zwischen einem Image-Build, funktionierenden Tools und der Ausführung nach dem Erstellen
.

Generierte `translations/` und `translated_images/` werden nicht bearbeitet.
Keine Live-Anmeldedaten, Umgebungs-Dumps, Konto-IDs oder Verbindungszeichenfolgen
gehören in diesen Validierungsbericht.

Alle zehn externen Repositories, auf die im Beispiele-Index verlinkt wird, sind erreichbar. Fünf davon sind
archiviert: die vier `todo-*` Links und `contoso-chat`. Sie sind nun ausdrücklich als
historische Verweise gekennzeichnet; der Quick Start im Stammverzeichnis verwendet die lokal gepflegte Flask-API.
Die oben angeführten, festgelegten Build-Nachweise belegen nicht, dass die fünf gepflegten
externen Anwendungen durchgängig bereitgestellt werden oder laufen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->