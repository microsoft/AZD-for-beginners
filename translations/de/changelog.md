# Änderungsprotokoll – AZD für Einsteiger

## Einführung

Dieses Änderungsprotokoll dokumentiert alle wichtigen Änderungen, Aktualisierungen und Verbesserungen am Repository AZD für Einsteiger. Wir folgen den Prinzipien der semantischen Versionierung und führen dieses Protokoll, damit Nutzer nachvollziehen können, was sich zwischen den Versionen geändert hat.

## Lernziele

Wenn du dieses Änderungsprotokoll durchgehst, kannst du:
- dich über neue Funktionen und hinzugefügte Inhalte auf dem Laufenden halten
- Verbesserungen an der vorhandenen Dokumentation nachvollziehen
- Fehlerbehebungen und Korrekturen verfolgen, um die Genauigkeit sicherzustellen
- die Entwicklung der Lernmaterialien im Laufe der Zeit verfolgen

## Lernergebnisse

Nach dem Durchsehen der Einträge im Änderungsprotokoll kannst du:
- neue Lerninhalte und verfügbare Ressourcen erkennen
- nachvollziehen, welche Abschnitte aktualisiert oder verbessert wurden
- deinen Lernpfad anhand der aktuellsten Materialien planen
- Feedback und Vorschläge für künftige Verbesserungen beisteuern

## Versionsverlauf

### [Unreleased] - 2026-12-10

#### Modernisierung und Überprüfung von Beispielen
- Erfasst wurden azd **1.40.2**, die aktuellen Abhängigkeiten der lokalen Anwendungen sowie der Unterschied zwischen der aktuellen Core-Version und der Mindestversion des Foundry-Bundles.
- Die vier lokalen Anwendungen wurden modernisiert und ihr dokumentiertes Verhalten mit Azure überprüft: Flask-CRUD, Gateway/Produktanfragen und korrelierte Telemetriedaten, SQL-Persistenz mit der korrekten verwalteten Identität und passwortloser Chat mit Konversationsverlauf.
- Die Retail-Modell-/Version,/SKU-Standardwerte wurden korrigiert und ein synthetischer, auf Entra basierender Inferenzprüfer mit Schutzmaßnahmen für abgeschlossene Antworten, exakte Antworten, Einbettungsformen, Weiterleitungen und private Fehler hinzugefügt. Elf Retail-Regressionstests laufen in der Dokumentations-CI ohne Azure-Anmeldedaten.
- Das vollständige Bookworm-Dev-Container-Features-Image wurde erstellt und Probleme mit Docker-Features, der optionalen Installation von Node-Paketen und der Azure-CLI-Paketierung wurden behoben.
- Zehn externe Repositories wurden fixiert und alle 20 Komponentenergebnisse dokumentiert: vier Images, zwei C# API-Kompilierungen und fünf Java-Modul-Build-/Testprüfungen abgeschlossen; neun Einheiten bleiben blockiert.

#### Dokumentation und Lernpfad
- Verknüpfung des [Beispiel-Validierungsprotokolls](examples/VALIDATION.md) von den Kurs- und Kapiteleinstiegen aus; historische Kapitelüberprüfungen bleiben von neu ausgeführten Beispielprüfungen getrennt.
- Aktualisierung des [Lernleitfadens](resources/study-guide.md) und der Schnellstarts für Einsteiger, sodass sie statt archivierter Todo-Vorlagen das gepflegte Flask-Beispiel verwenden.
- Unterscheidung zwischen ausführbaren lokalen Anwendungen, Retail-Platzhaltern, externen Quellcode-Builds, Modellinferenz und Arbeiten zur Produktionsreife.
- Dokumentation von fünf separaten externen Bereitstellungsplänen, ausschließlich synthetischen Eingaben, passwortloser Authentifizierung und klarer Zuständigkeit für die Bereinigung.

#### Einschränkungen und Datenschutz
- Die vollständige Retail-Bereitstellung in mehreren Regionen ist weiterhin durch Dienstkapazität und eine dienstseitige Bereitstellungseinschränkung blockiert. Erfolgreiche Inventar-/Einbettungsinferenz bestätigt nicht die Funktionsfähigkeit der vollständigen Retail-Anwendung.
- Beim standardmäßigen Erstellen des Dev-Containers traten TLS-Fehler bei der öffentlichen PyPI-Quelle auf; der explizite, zertifikatsgeprüfte Mirror-Pfad funktionierte. Der privilegierte Docker-in-Docker-Laufzeitbetrieb und der interaktive Start in Codespaces wurden nicht getestet.
- Für externe Build-Prüfungen wurde sauberer öffentlicher Quellcode verwendet; alternative öffentliche Pakettransporte wurden ausdrücklich gekennzeichnet. Es wurden keine externen Cloud-Bereitstellungen, privaten Daten, gespeicherten API-Schlüssel oder Passwörter verwendet.
- In öffentlichen Protokollen werden private Konto- und/Ressourcenkennungen, Endpunktwerte, Umgebungsdumps, Token, Modellausgaben und Vektoren ausgelassen. Archivierte Verweise und ältere Einträge im Änderungsprotokoll sind historische Aufzeichnungen und keine aktuellen Bereitstellungsempfehlungen.
- Die separat genehmigte Bereinigung des Retail-Bereichs ist abgeschlossen; das Fehlen der Ressourcengruppe wurde ausdrücklich überprüft. Die dedizierte Foundry-Gruppe für den Chat ist weiterhin vorhanden und bleibt bestehen; die ursprünglichen temporären Gruppen und die ungenutzte Ausweichgruppe sind nicht vorhanden. Es wurde kein erneuter Löschvorgang angestoßen und weder eine unbeteiligte Ressource gelöscht noch eine Soft-Delete-Bereinigung durchgeführt.

### [v3.25.0] - 2026-11-09

#### Die Microsoft Foundry-Erweiterung 1.0 ist jetzt allgemein verfügbar

Das `microsoft.foundry` 1.0-Bundle ist **veröffentlicht und allgemein verfügbar,**, wie am [5. November 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)angekündigt. Der Kurs vermittelt jetzt den veröffentlichten GA-Workflow und nicht mehr eine bevorstehende Version. Starte mit AZD **1.37.0 oder höher** und `azd ext install microsoft.foundry`.

#### In diesem Kursupdate enthalten
- Die englischsprachigen Anleitungen verwenden das GA-Bundle als standardmäßigen Installationspfad und erläutern seine sieben unabhängig versionierten Core-Erweiterungen.
- Ein [Rundgang durch gehostete Agents](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) behandelt das vorgelagerte Responses-API-Beispiel des Python Agent Framework, aktuelles uv, Python 3.13 oder höher, die Auswahl eines neuen oder vorhandenen Projekts, die Wiederverwendung von Modellen und die Überprüfung von/Ein separater Evaluierungsleitfaden behandelt das Erzeugen und Überprüfen von Datensätzen, `azure.yaml`.
- Der Workflow von lokal zu Cloud umfasst Agent-Inspector-Tests, Kosten für Azure-gestützte Modellaufrufe, Remote-Code-Builds, aufgerufene Bereitstellungen, Cloud-Tracing, Bereitstellungsvorschau, Protokolle und Diagnosen.
- Rubriken, das Konfigurieren einer benannten Evaluierung, das Registrieren von Ressourcen und das Prüfen der Ergebnisse. Ältere Anweisungen zur Evaluierungs-/optimierung bleiben Migrationshistorie und sind nicht die Grundlage der aktuellen Version./Die Foundry-CI-
- CD-Anleitung umfasst die Installation der Runner-Erweiterung, authentifizierte Bereitstellung, den Zugriff auf Evaluierungsressourcen/und ein ausdrücklich festgelegtes Qualitäts-Gate./Die Anleitungen zur Bereinigung unterscheiden zwischen neu erstellten und wiederverwendeten Foundry-Projekten. Der Workshop verweist auf die separate GA-Übung, ohne deren beispielspezifische Tests zu ersetzen.
- Kursnavigation, Lernziele, Einrichtungsvoraussetzungen, Spickzettel, FAQ und Lernleitfaden entsprechen dem GA-Workflow. Generierte Übersetzungen werden nicht manuell bearbeitet.
- Umfang der Überprüfung

#### Basierend auf der GA-Ankündigung, verlinkten Microsoft-Learn-Anleitungen und der Konfiguration des vorgelagerten Beispiels. Es wurden keine Live-Bereitstellung in Azure, Bereitstellung, Modellaufruf oder Evaluierung durchgeführt.
- Der GA-Status des Bundles bedeutet nicht, dass alle optionalen Funktionen, unabhängigen Erweiterungen oder SDKs allgemein verfügbar sind; ebenso wenig werden die Beispiele damit als produktionsbereit zertifiziert.
- Behoben

### [v3.24.0]- 2026-11-04

#### Kursnavigation auf Englisch, verschobene Seitenpfade, fehlende Anker und veraltete externe Verweise wurden korrigiert, darunter der Link aus Kapitel 2 zum Leitfaden für produktionsreife KI.
- Aktuelle Anleitungen wurden anhand der veröffentlichten Versionen AZD 1.37.2, agents 1.0.0-beta.23 und evaluations 1.0.0-beta.2 überprüft. Die separate
- Workflow- und Migrationskonfiguration für die Optimierung wurde dokumentiert. `azd ai eval` Nicht unterstützte CLI-Flags, Authentifizierungsgrenzen, Klartext-Anleitungen zu Umgebungsgeheimnissen, Infrastrukturaktualisierungen, Modellkonfiguration und destruktive Wiederherstellungsbeispiele wurden korrigiert.
- Der Workshop wurde anhand des aktuellen AI Agents-Beispiels überarbeitet, einschließlich tatsächlicher Hooks, Konfigurationseingaben, Evaluierungstests, Einstiegspunkten für Red Teaming und Beobachtbarkeit./Behauptungen zur Beispielimplementierung wurden korrigiert und zugehörige Anwendungs-
- Infrastruktur-
- Konfigurationsprobleme wurden behoben. Retail-Architekturmaterial wird ausdrücklich von einer vollständigen, funktionierenden Anwendung unterschieden./Die CodeQL-Sprachmatrix wurde wiederhergestellt, Node.js 24 als unterstützte Version für den Dev-Container ausgewählt und Einrichtungsprüfungen so angepasst, dass fehlgeschlagene Versionsbefehle gemeldet werden./Hinzugefügt wurden
- ein englischsprachiger Offline-Link-

#### Ankerprüfer, Regressionstests und ein Dokumentations-Workflow, der den Workshop außerdem im strikten Modus erstellt. Generierte Übersetzungen und übersetzte Bilder sind ausgeschlossen.
- Umfang der Validierung/Prüfungen von Quellcode, Syntax, Konfiguration, lokalem Verhalten und Netzwerklinks belegen nicht, dass eine Live-Bereitstellung in Azure möglich ist, dass Kontingente, RBAC, regionale Modellverfügbarkeit, Abrechnung oder Sicherheitskonformität gewährleistet sind oder dass etwas produktionsbereit ist.

#### Die älteren Einträge weiter unten sind historische Aufzeichnungen und keine aktuellen Anweisungen zu Befehlen oder Versionen.
- AZD 1.27.1-Aktualisierung: Versionsstand aktualisiert
- Diese Version überprüft den Kurs erneut anhand von

### [v3.23.0] - 2026-07-13

#### Juli 2026, der neuesten stabilen Version,
**und der aktuellen Vorschauversion der AI-Agent-Erweiterung `azd` `1.27.1` (und aktualisiert damit nach den Versionen 1.26.0, 1.27.0 und 1.27.1 alle Hinweise auf die geprüfte Version.) Geändert `azure.ai.agents` `1.0.0-beta.5`Validierungsgrundlage aktualisiert.**

#### von
- **✅ Juni 2026** auf `azd 1.25.6` (Juli 2026) im README-Stammverzeichnis, in allen Kapitel-READMEs, in der Dev-Container-Lektion in Kapitel 1 `azd 1.27.1` (einschließlich Beispielen mit fixierten Versionen,) in der Lektion zu benutzerdefinierten Vorlagen in Kapitel 4, der Lektion zu Multi-Agent-Systemen in Kapitel 5 und der Workshop-Dokumentation (Grundlage für Kapitel 2 aktualisiert)von
- **🤖 März 2026** auf `azd 1.23.12` (in) und `azd 1.27.1` ; Datumsangaben in Validierungshinweisen auf 2026-07-13 aktualisiert `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`Version der AI-Agent-Erweiterung angehoben `microsoft-foundry-integration.md`von
- **🧩 auf die aktuelle** Version im README von Kapitel 2 und `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` Ausgabe des Validierungsbeispiels im Workshop `1.0.0-beta.5` aktualisiert auf `agents.md`
- **🧪 Hinweise zu relevanten azd-Versionen** (`azd version` Unterstützung für Azure Functions mit Flex Consumption unter Go, mandantenbezogene Abonnementfilter, eigenständige Erweiterungs-Bundles) und `1.27.1`

#### Azure AI Foundry-Projekte modellieren (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Agents direkt in `azd config sub-filter` ohne Bicep (`azd x pack --bundle`)Initialisierung ohne Terraform `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** , Unterstützung für Containerbereitstellung in App Service/, direkte `azure.yaml` (für/Befehle und)Flag für (`host: appservice` + `language: docker`), veraltete Modelle standardmäßig aus dem Katalog ausgeschlossen `-s/--source` Kontingentabfragen und mehrere Fehlerbehebungen `azd extension` Aktualisierte Dateien `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` Lücken für Fortgeschrittene schließen `azd extension install`2: Vorlagenerstellung, Dev-Container, Pulumi, Azure DevOps, Dienstprinzipale und mehr/Diese Version schließt die verbleibenden Lücken für Fortgeschrittene, die durch die azd-Coverage-Analyse aufgedeckt wurden: das Erstellen und Veröffentlichen eigener Vorlagen, reproduzierbare Dev-Container-

#### Codespaces-Umgebungen, der Pulumi-Infrastrukturanbieter, ein CI-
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

#### CD-Rundgang mit Azure DevOps, Authentifizierung mit Dienstprinzipalen, Hinweise zur Auswahl eines Hosts #AKS
**Spring Apps/Erklärungen, Fehlerbehandlung für Hooks sowie Praktiken für Team-/gemeinsam genutzte Umgebungen (Hinzugefügt/Neue Lektion in Kapitel 4), `azd restore`/`azd package` – eigene azd-Vorlage erstellen: erforderliche Struktur,/Feld, Parametrisierung der Infrastruktur mit dem.**

#### Ressourcentoken und dem
- **🧱 Tag, lokales Testen mit** `docs/chapter-04-infrastructure/custom-templates.md` , Veröffentlichung auf GitHub und Einreichung in die Awesome-AZD-Galerie (`azure.yaml`, `infra/`, `src/`)Neue Lektion in Kapitel 1 `metadata.template` – reproduzierbare azd-Umgebungen mit Dev Containers und GitHub Codespaces: ein minimales `uniqueString()` unter Verwendung des offiziellen `azd-env-name` Features, sprachspezifische Features, `azd init --template <local-path>`für Container-Hosts und
- **📦 für Remote-Anmeldung** `docs/chapter-01-foundation/dev-containers.md` Abschnitt zu Pulumi mit azd `.devcontainer/devcontainer.json` in `ghcr.io/azure/azure-dev/azd` , Pulumi-Ordnerstruktur, Stacks den azd-Umgebungen zuordnen, erforderliche Ausgaben `docker-in-docker` Tagging und derselbe `azd auth login --use-device-code` Workflow
- **🧩 Anleitung zur Hostauswahl** in `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`– ein einsteigerfreundlicher Vergleich von/und `azd up` / `azd down` sowie Hinweise dazu, wann AKS oder Azure Spring Apps die richtige Wahl ist
- **🎯 ️ CI- und Azure-DevOps-** CD-Rundgang `docs/chapter-04-infrastructure/provisioning.md` in `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`, Dienstverbindung mit Workload-Identitätsföderation `springapp`(OIDC), die generierte
- **🛠und die Einrichtung von Variablengruppen/Dienstprinzipale** Muster 4 `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`hinzugefügt zu (, nicht interaktive)Anmeldung mit Clientgeheimnis im Vergleich zu föderierten `azure-dev.yml`OIDC-Anmeldedaten, Anwendungsfälle und sichere Speicherung von Anmeldedaten
- **🔑 Fehlerbehandlung für Hooks (Unterabschnitt in)** – Exitcodes und `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, isoliertes Testen von Hooks mit `azd auth login` , betriebssystemspezifische Shells und/Team-
- **🪝 gemeinsam genutzte Umgebungen** Abschnitt in `docs/chapter-04-infrastructure/deployment-guide.md` – was in `set -e`, `continueOnError`enthalten ist, was in .gitignore gehört, Umgebungen pro Entwickler `azd hooks run`und Bereitstellung von Umgebungswerten in CI `--debug`
- **👥 CD / Abschluss** Ergänzung der `docs/chapter-03-configuration/configuration.md` und Bereitstellung von Umgebungswerten in CI `.azure/`CD `azd env list`/`select`Teamlösungen/Team- und gemeinsam genutzte Umgebungen
- **🧰 `azd restore` und erweitert `azd package`** Erklärungen in `resources/cheat-sheet.md` — Wiederherstellen von Abhängigkeiten und Erstellen eines bereitstellbaren Artefakts ohne Bereitstellung

#### Geändert
- **🧭 Tabelle der Lektionen in Kapitel 4** aktualisiert, um die neue Lektion „Eigene Vorlage erstellen“ aufzunehmen (Lektion 3)
- **🧭 Tabelle der Lektionen in Kapitel 1** aktualisiert, um die neue Lektion „Dev-Container und Codespaces“ aufzunehmen (Lektion 5); Navigationsfußzeilen zwischen `bring-your-own-app.md` und `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Lückenschluss für Einsteiger: praxisorientierte Multi-Agenten-Lektion, „Eigene App verwenden“, Terraform und CI/CD-Anleitung
**Diese Version schließt die größten Lücken für einen vollständigen Einsteigerleitfaden, indem sie zwei neue praxisorientierte Lektionen hinzufügt (eine bereitstellbare Multi-Agenten-Anleitung und das Hinzufügen von azd zu einer bestehenden App), eine einsteigerfreundliche Einführung in Hooks, einen Abschnitt zu Terraform mit azd, eine Schritt-für-Schritt-Anleitung für eine GitHub-Actions-Pipeline, eine Erläuterung der neuen Preview-Erweiterungen und eine explizite Checkliste zur Überprüfung der Bereitstellung.**

#### Hinzugefügt
- **🤝 Neue Lektion in Kapitel 5** `docs/chapter-05-multi-agent/multi-agent-basics.md` — eine vollständig praxisorientierte, bereitstellbare Anleitung mit zwei Agents (Orchestrator + Spezialisten) anhand einer echten Vorlage (`contoso-creative-writer`), mit Erläuterungen dazu, wann Multi-Agenten-Ansätze sinnvoll sind, zum `azd up` Workflow, zum Verständnis der bereitgestellten Ressourcen, zur agentenübergreifenden Ablaufverfolgung, zur Anpassung und zur Bereinigung
- **📦 Neue Lektion in Kapitel 1** `docs/chapter-01-foundation/bring-your-own-app.md` — wie sich azd mit `azd init` („Code im aktuellen Verzeichnis verwenden“)zum Verständnis von `azure.yaml` und `infra/`, `azd infra generate`, Host-Erkennung und Bereitstellung mit `azd up`
- **🌐 Terraform mit azd** Abschnitt hinzugefügt zu `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` Konfiguration, `.tf` Ordnerstruktur, erforderliche `AZURE_*` Ausgaben und `azd-env-name` Tagging sowie der identische `azd up` / `azd down` Workflow (schließt die Lücke, da zuvor Terraform-Unterstützung behauptet, aber nur Bicep gezeigt wurde)
- **⚙️ Schritt-für-Schritt-Anleitung zu GitHub Actions** in `docs/chapter-08-production/production-ai-practices.md` — vom GitHub-Repository bis zu automatisierten Bereitstellungen: `azd pipeline config`, OIDC-verbundene Anmeldeinformationen (keine gespeicherten Geheimnisse), die generierte `azure-dev.yml`sowie Hinweise zu Geheimnissen und Variablen
- **🪝 Einführung für Einsteiger: „Neu bei Hooks?“** in `docs/chapter-04-infrastructure/deployment-guide.md` — was ein Hook ist, eine Tabelle der Hook-Phasen, ein minimaler erster Hook und das manuelle Ausführen von Hooks mit `azd hooks run`
- **✅ "Checkliste „Bereitstellung überprüfen“** zu Schritt 5 von `docs/chapter-01-foundation/first-project.md` — Smoke-Test, Überprüfung des Health-Endpunkts und explizite Erfolgskriterien
- **🧩 Erläuterung zu neuen Preview-Erweiterungen** `azure.ai.skills` und `azure.ai.connections` (was sie sind und wann sie zum Einsatz kommen) in `docs/chapter-08-production/production-ai-practices.md`

#### Geändert
- **🧭 Tabelle der Lektionen in Kapitel 5** korrigiert: `multi-agent-basics.md` ist jetzt Lektion 1 (die einzige vollständig praxisorientierte Lektion), mit ehrlicher Kennzeichnung, dass Lektion 2 zu Kapitel 6 gehört und das Retail-Szenario ein Architekturentwurf und keine Vorlage mit einem einzigen Befehl ist
- **🧭 Tabelle der Lektionen in Kapitel 1** enthält jetzt die neue Lektion „Eigene App verwenden“ (Lektion 4)
- **🔗 Navigationsfußzeilen** aktualisiert: `first-project.md` verweist jetzt weiter auf `bring-your-own-app.md`

#### Behoben
- **🧱 Die Terraform-Lücke zwischen Behauptung und fehlender Umsetzung geschlossen** — der Kurs verwies zuvor auf Terraform-Unterstützung, ohne sie zu zeigen
- **🔀 Irreführende Querverweise in Kapitel 5 korrigiert** die eine vollständige Multi-Agenten-Implementierung suggerierten, obwohl nur ein Architekturentwurf vorhanden war

#### Aktualisierte Dateien
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(neu)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(neu)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### AZD 1.25.6-Aktualisierung, vollständige Agent-Lifecycle-Befehle und Aspire-Neubenennung
**Diese Version validiert den Kurs erneut anhand von `azd` `1.25.6` (Juni 2026) und der `azure.ai.agents` `0.1.40-preview` Erweiterung, erweitert die KI-Anleitungen von „Agent erstellen“ auf den vollständigen Agent-Lifecycle (testen → evaluieren → optimieren → prüfen → löschen), stellt die neuen `azure.ai.skills` und `azure.ai.connections` Preview-Erweiterungen vor und erwähnt die Produktumbenennung von „.NET Aspire“ zu „Aspire“.**

#### Hinzugefügt
- **🔁 Abdeckung des vollständigen Agent-Lifecycles** für Einsteiger und KI-Entwickler in der gesamten Dokumentation:
  - `docs/chapter-01-foundation/azd-basics.md` — Lifecycle-Tabelle (erstellen → testen → messen → verbessern → prüfen → bereinigen) im Abschnitt „Erweiterungen und KI-Befehle“ hinzugefügt
  - `docs/chapter-08-production/production-ai-practices.md` — Neuer Abschnitt „Agent-Lifecycle verwalten“ mit `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`und `delete --force`
  - `resources/cheat-sheet.md` — KI-Agent-Befehle erweitert um `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`und `delete --force`
- **🧩 Neue Preview-Erweiterungen** dokumentiert: `azure.ai.skills` (wiederverwendbare Agent-Skills) und `azure.ai.connections` (Foundry-Verbindungen) der Erweiterungstabelle und dem Spickzettel hinzugefügt
- **⏱️ Hinweise zum Antwortzeitverhalten** — `azd ai agent invoke` Beispiele weisen nun darauf hin, dass die Gesamt-Latenz und die Zeit bis zum ersten Byte ausgegeben werden
- **📌 Versionsbanner** im Stamm-README, das Lernende auf `azd version` und `azd upgrade`

#### Geändert
- **✅ Validierungsbasis aktualisiert** von `azd 1.23.12` (März 2026) auf `azd 1.25.6` (Juni 2026) in allen Kapitel-READMEs und Workshop-Dokumenten
- **🤖 Hinweis zu Erweiterungen in Kapitel 2** aktualisiert von `azure.ai.agents` `0.1.18-preview` auf `0.1.40-preview`
- **🧪 Beispiel zur Workshop-Validierung** (`azd version` Ausgabe) aktualisiert auf `1.25.6`
- **🧭 README „Was ist heute neu in azd?“"** überarbeitet, um den durchgängigen Agent-Lifecycle, neue KI-Erweiterungen und aktuelle Verbesserungen der Benutzerfreundlichkeit hervorzuheben (`azd init` Idempotenz, `azd auth login` Löschen veralteter Tokens, `azd tool` Aufforderung beim ersten Start)
- **📖 agents.md in Kapitel 2 (Option 4)** verweist Lernende jetzt auf die Lifecycle-Befehle nach der Bereitstellung, statt bei `azd up`

#### Behoben
- **🏷️ Produktbenennung** — Hinweis zur Aspire-Neubenennung hinzugefügt („.NET Aspire“ heißt jetzt einfach „Aspire“); die Aspire-Unterstützung von azd bleibt unverändert
- **🔎 Live-Validierung von Releases** anhand des Azure Developer CLI-Release-Feeds bestätigt: stabile CLI `1.25.6` (2026-06-12) und `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### Aktualisierte Dateien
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

#### Klärung des Onboardings für Einsteiger, Setup-Validierung und abschließende Bereinigung der AZD-Befehle
**Diese Version folgt auf die AZD-1.23-Validierungsrunde mit einer auf Einsteiger ausgerichteten Überarbeitung der Dokumentation: Sie präzisiert die AZD-zuerst-Authentifizierungsanleitung, fügt Skripte zur lokalen Setup-Validierung hinzu, überprüft wichtige Befehle anhand der aktuellen AZD CLI und entfernt die letzten veralteten englischsprachigen Befehlsverweise außerhalb des Änderungsprotokolls.**

#### Hinzugefügt
- **🧪 Skripte zur Setup-Validierung für Einsteiger** mit `validate-setup.ps1` und `validate-setup.sh` damit Lernende die erforderlichen Tools vor Beginn von Kapitel 1 überprüfen können
- **✅ Vorangestellte Schritte zur Setup-Validierung** im Stamm-README und README von Kapitel 1, damit fehlende Voraussetzungen erkannt werden, bevor `azd up`

#### Geändert
- **🔐 Authentifizierungsanleitung für Einsteiger** behandelt jetzt durchgehend `azd auth login` als primären Weg für AZD-Workflows, wobei `az login` als optional gekennzeichnet ist, sofern Azure-CLI-Befehle nicht direkt verwendet werden
- **📚 Onboarding-Ablauf in Kapitel 1** verweist Lernende jetzt darauf, ihr lokales Setup vor Installation, Authentifizierung und den ersten Bereitstellungsschritten zu überprüfen
- **🛠️ Meldungen des Validierungsprogramms** unterscheiden jetzt klar zwischen zwingenden Anforderungen und optionalen Azure-CLI-Warnungen für den AZD-only-Einsteigerpfad
- **📖 Dokumentation zu Konfiguration, Problembehandlung und Beispielen** unterscheidet jetzt zwischen erforderlicher AZD-Authentifizierung und optionaler Azure-CLI-Anmeldung, wo beides zuvor ohne Kontext dargestellt wurde

#### Behoben
- **📋 Verbleibende englischsprachige Befehlsverweise** auf aktuelle AZD-Formen aktualisiert, einschließlich `azd config show` im Spickzettel und `azd monitor --overview` dort, wo eine Übersicht im Azure-Portal gemeint war
- **🧭 Aussagen für Einsteiger in Kapitel 1** abgeschwächt, um übertriebene Versprechen zu garantiert fehlerfreiem Verhalten oder Rollback-Verhalten für alle Vorlagen und Azure-Ressourcen zu vermeiden
- **🔎 Live-CLI-Validierung** bestätigte die aktuelle Unterstützung für `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`und `azd down --force --purge`

#### Aktualisierte Dateien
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

#### AZD 1.23.12-Validierung, Erweiterung der Workshop-Umgebung und Aktualisierung der KI-Modelle
**Diese Version führt eine Validierungsrunde der Dokumentation anhand von `azd` `1.23.12`durch, aktualisiert veraltete AZD-Befehlsbeispiele, bringt die KI-Modellanleitungen auf die aktuellen Standardwerte und erweitert die Workshop-Anweisungen über GitHub Codespaces hinaus, sodass auch Dev-Container und lokale Klone unterstützt werden.**

#### Hinzugefügt
- **✅ Validierungshinweise in den wichtigsten Kapiteln und Workshop-Dokumenten** um die getestete AZD-Basis für Lernende mit neueren oder älteren CLI-Builds explizit zu machen
- **⏱️ Hinweise zu Bereitstellungs-Timeouts** für lang laufende KI-App-Bereitstellungen mit `azd deploy --timeout 1800`
- **🔎 Schritte zur Überprüfung von Erweiterungen** mit `azd extension show azure.ai.agents` in KI-Workflow-Dokumenten
- **🌐 Umfassendere Hinweise zu Workshop-Umgebungen** zu GitHub Codespaces, Dev-Containern und lokalen Klonen mit MkDocs

#### Geändert
- **📚 Kapitel-Einführungs-READMEs** weisen jetzt durchgehend auf die Validierung anhand von `azd 1.23.12` in den Abschnitten zu Grundlagen, Konfiguration, Infrastruktur, Multi-Agenten, Vorbereitungen vor der Bereitstellung, Problembehandlung und Produktion hin
- **🛠️ AZD-Befehlsverweise** in der gesamten Dokumentation auf aktuelle Formen aktualisiert:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` oder `azd env get-value(s)` je nach Kontext
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` wenn eine Übersicht zu Application Insights gemeint ist
- **🧪 Beispiele zur Bereitstellung von Preview-Versionen** vereinfacht auf aktuell unterstützte Verwendung wie `azd provision --preview` und `azd provision --preview -e production`
- **🧭 Workshop-Ablauf** aktualisiert, damit Lernende die Labs in Codespaces, einem Dev-Container oder einem lokalen Klon absolvieren können, statt ausschließlich Codespaces vorauszusetzen
- **🔐 Authentifizierungsanleitung** bevorzugt jetzt `azd auth login` für AZD-Workflows, wobei `az login` als optional dargestellt wird, wenn Azure-CLI-Befehle direkt verwendet werden

#### Behoben
- **🪟 Windows-Installationsbefehle** auf aktuelle `winget` Schreibweise der Paketnamen in der Installationsanleitung vereinheitlicht
- **🐧 Linux-Installationsanleitung** korrigiert, um nicht unterstützte distributionsspezifische `azd` Paketmanager-Anweisungen zu vermeiden und stattdessen gegebenenfalls auf Release-Assets zu verweisen
- **📦 Beispiele für KI-Modelle** von älteren Vorgaben wie `gpt-35-turbo` und `text-embedding-ada-002` auf aktuelle Beispiele wie `gpt-4.1-mini`, `gpt-4.1`, sowie `text-embedding-3-large`
- **📋 Bereitstellungs- und Diagnoseausschnitte** korrigiert, sodass sie in Protokollen, Skripten und Schritten zur Fehlerbehebung aktuelle Umgebungs- und Statusbefehle verwenden
- **⚙GitHub-Actions-Anleitungen** aktualisiert von `Azure/setup-azd@v1.0.0` zu `Azure/setup-azd@v2`
- **🤖 MCP/Copilot-Einwilligungsanleitungen** aktualisiert von `azd mcp consent` zu `azd copilot consent list`

#### Verbessert
- **🧠 Anleitungen im KI-Kapitel** erklären jetzt besser das von Vorschaufunktionen abhängige `azd ai` Verhalten, die mandantenspezifische Anmeldung, die aktuelle Verwendung von Erweiterungen und aktualisierte Empfehlungen zur Modellbereitstellung
- **🧪 Workshop-Anleitungen** verwenden jetzt realistischere Versionsbeispiele und verständlichere Formulierungen zur Einrichtung der Umgebung für praktische Übungen
- **📈 Dokumentation zu Produktion und Fehlerbehebung** stimmt jetzt besser mit aktuellen Beispielen zu Überwachung, Fallback-Modellen und Kostenstufen überein

#### Aktualisierte Dateien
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

#### AZD-AI-CLI-Befehle, Inhaltsvalidierung und Erweiterung der Vorlagen
**Diese Version ergänzt `azd ai`, `azd extension`, außerdem `azd mcp` die Befehlsabdeckung in allen KI-bezogenen Kapiteln, behebt fehlerhafte Links und veralteten Code in agents.md, aktualisiert den Spickzettel und überarbeitet den Abschnitt „Beispielvorlagen“ mit validierten Beschreibungen und neuen Azure-AI-AZD-Vorlagen.**

#### Hinzugefügt
- **🤖 AZD-AI-CLI-Abdeckung** in 7 Dateien (zuvor nur in Kapitel 8):
  - `docs/chapter-01-foundation/azd-basics.md` – Neuer Abschnitt „Erweiterungen und KI-Befehle“ mit einer Einführung in `azd extension`, `azd ai agent init`, sowie `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` – Option 4: `azd ai agent init` mit Vergleichstabelle (Ansatz mit Vorlage im Vergleich zum Manifest)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` – Unterabschnitte „AZD-Erweiterungen für Foundry“ und „Agent-First-Bereitstellung“
  - `docs/chapter-05-multi-agent/README.md` – Schnellstart zeigt jetzt sowohl den Vorlagen- als auch den manifestbasierten Bereitstellungspfad
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` – Der Abschnitt „Bereitstellung“ enthält jetzt die `azd ai agent init` Option
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` – Unterabschnitt „AZD-AI-Erweiterungsbefehle für die Diagnose“
  - `resources/cheat-sheet.md` – Neuer Abschnitt „KI- und Erweiterungsbefehle“ mit `azd extension`, `azd ai agent init`, `azd mcp`, sowie `azd infra generate`
- **📦 Neue AZD-AI-Beispielvorlagen** in `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** – .NET-RAG-Chat mit Blazor WebAssembly, Semantic Kernel und Sprachchat-Unterstützung
  - **azure-search-openai-demo-java** – Java-RAG-Chat mit Langchain4J und ACA/AKS-Bereitstellungsoptionen
  - **contoso-creative-writer** – Kreative Schreibanwendung mit mehreren Agents, Azure AI Agent Service, Bing Grounding und Prompty
  - **serverless-chat-langchainjs** – Serverloses RAG mit Azure Functions, LangChain.js und Cosmos DB sowie Unterstützung für lokale Entwicklung mit Ollama
  - **chat-with-your-data-solution-accelerator** – Enterprise-RAG-Beschleuniger mit Admin-Portal, Teams-Integration und PostgreSQL/Cosmos-DB-Optionen
  - **azure-ai-travel-agents** – Referenzanwendung für die MCP-Orchestrierung mehrerer Agents mit Servern in .NET, Python, Java und TypeScript
  - **azd-ai-starter** – Minimale Azure-AI-Bicep-Startervorlage für die Infrastruktur
  - **🔗 Link zur Awesome-AZD-AI-Galerie** – Verweis auf die [Awesome-AZD-AI-Galerie](https://azure.github.io/awesome-azd/?tags=ai) (über 80 Vorlagen)

#### Behoben
- **🔗 Navigation in agents.md**: Die Links „Zurück“ und „Weiter“ stimmen jetzt mit der Reihenfolge der Lektionen in der README-Datei von Kapitel 2 überein/Integration von Microsoft Foundry → Agents → Bereitstellung von KI-Modellen (Fehlerhafte Links in agents.md)
- **🔗 korrigiert auf**: `production-ai-practices.md` 3 Vorkommen `../chapter-08-production/production-ai-practices.md` (Veralteter Code in agents.md)
- **📦 Ersetzt**: durch `opencensus` + OpenTelemetry SDK `azure-monitor-opentelemetry` Ungültige API in agents.md
- **🐛 Verschoben**: von `max_tokens` nach `create_agent()` als `create_run()` Tokenzählung in agents.md `max_completion_tokens`
- **🔢 Die grobe**: Schätzung wurde ersetzt durch `len//4` azure-search-openai-demo `tiktoken.encoding_for_model()`
- **Dienste von „Cognitive Search + App Service“ zu „Azure AI Search + Azure Container Apps“ korrigiert**: Standardhost im Oktober 2024 geändert (contoso-chat)
- **Beschreibung aktualisiert, damit sie auf Azure AI Foundry + Prompty verweist und mit dem tatsächlichen Titel und Technologie-Stack des Repositorys übereinstimmt**: Entfernt

#### ai-document-processing
- **Nicht funktionsfähigen Vorlagenverweis entfernt**: Repository ist als AZD-Vorlage nicht öffentlich zugänglich (Verbessert)

#### Übungen in agents.md
- **📝 Übung 1 zeigt jetzt die erwartete Ausgabe und den Schritt; Übung 2 enthält den vollständigen Registrierungscode; Übung 3 ersetzt vage Anleitungen durch konkrete**: Befehle `azd monitor` Ressourcen in agents.md `FunctionTool` Dokumentationslinks auf die aktuelle Dokumentation zum Azure AI Agent Service und den Schnellstart aktualisiert `prepdocs.py` Tabelle „Nächste Schritte“ in agents.md
- **📚 Link zum AI Workshop Lab für eine vollständige Abdeckung des Kapitels hinzugefügt**: Aktualisierte Dateien
- **📋 Kursnavigation verbessert**: Diese Version verbessert die Kapitelnavigation in README.md durch ein erweitertes Tabellenformat

#### Geändert
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### Kurstabelle
**Mit direkten Links zu Lektionen, geschätzter Dauer und Komplexitätsbewertungen erweitert.**

#### Ordnerbereinigung
- **Überflüssige alte Ordner entfernt**: Bereitstellung
- **, Einstieg**: , Bereitstellungsvorbereitung (, Fehlerbehebung/Linkvalidierung/Alle über 21 internen Links in der Kurstabelle überprüft/Produktnamen aktualisiert/)
- **Diese Version aktualisiert Produktverweise entsprechend der aktuellen Microsoft-Markenführung**: Geändert

### [v3.16.0] - 2026-02-05

#### Microsoft Foundry → Microsoft Foundry
**Alle Verweise in Dateien außerhalb der Übersetzungen aktualisiert.**

#### Azure AI Agent Service → Foundry Agents
- **Dienstname an die aktuelle Markenführung angepasst**: Aktualisierte Dateien
- **– Hauptseite des Kurses**: – Versionsverlauf

#### – Kursstruktur
- `README.md` – Leitfaden zu KI-Agents
- `changelog.md` – Dokumentation zu Beispielen
- `course-outline.md` – Workshop-Startseite
- `docs/chapter-02-ai-development/agents.md` – Workshop-Index
- `examples/README.md` – Alle Workshop-Anleitungsdateien
- `workshop/README.md` Umfassende Neustrukturierung des Repositorys: kapitelbasierte Ordnernamen
- `workshop/docs/index.md` Diese Version strukturiert die Dokumentation in eigene Kapitelordner um und sorgt so für eine übersichtlichere Navigation
- `workshop/docs/instructions/*.md` Umbenennung von Ordnern

---

### [v3.15.0] - 2026-02-05

#### Alte Ordner wurden durch nummerierte Kapitelordner ersetzt:
**Neu hinzugefügt:.**

#### Dateimigrationen
Datei
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Von `docs/chapter-05-multi-agent/`

#### Nach
| azd-basics.md | getting-started | chapter-01-foundation |
|------|------|---|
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
| Alle Dateien zur Bereitstellungsvorbereitung | pre-deployment/ | chapter-06-pre-deployment/ |
| Alle Dateien zur Fehlerbehebung | troubleshooting/ | chapter-07-troubleshooting/ |
| Hinzugefügt | README-Dateien der Kapitel/ | README.md wurde mit folgenden Inhalten in jedem Kapitelordner erstellt:/ |

#### Lernziele und Dauer
- **📚 Lektionenübersicht mit Beschreibungen**: Schnellstartbefehle
  - Navigation zu anderen Kapiteln
  - Geändert
  - Alle internen Links aktualisiert
  - Über 78 Pfade in allen Dokumentationsdateien aktualisiert

#### Hauptdatei README.md
- **🔗 Kursübersicht mit der neuen Kapitelstruktur aktualisiert**: Beispiele
- **🗺README.md**: Querverweise auf Kapitelordner aktualisiert
- **📝 Entfernt/Alte Ordnerstruktur**: getting-started

#### , microsoft-foundry
- , deployment (, pre-deployment/, troubleshooting/, ai-foundry/Neustrukturierung des Repositorys: Kapitelnavigation/Diese Version fügte README-Dateien für die Kapitelnavigation hinzu/durch v3.15.0 abgelöst/)

---

### [v3.14.0] - 2026-02-05

#### Neuer Leitfaden zu KI-Agents
**Diese Version ergänzt einen umfassenden Leitfaden zur Bereitstellung von KI-Agents mit Azure Developer CLI (Hinzugefügt).**

---

### [v3.13.0] - 2026-02-05

#### docs
**microsoft-foundry.**

#### agents.md
- **🤖 Umfassender Leitfaden zu folgenden Themen:/Was KI-Agents sind und wie sie sich von Chatbots unterscheiden/Drei Agent-Vorlagen für den Schnellstart**: Foundry Agents, Prompty, RAG
  - Muster für Agent-Architekturen
  - Einzelner Agent, RAG, mehrere Agents (Konfiguration und Anpassung von Tools)
  - Überwachung und Metrikerfassung (Kostenaspekte und Optimierung)
  - Häufige Szenarien zur Fehlerbehebung
  - Drei praktische Übungen mit Erfolgskriterien
  - Inhaltsstruktur
  - Einführung
  - Grundlagen zu Agents für Einsteiger

#### Schnellstart
- **Agents bereitstellen mit**: Architekturmuster
- **Visuelle Diagramme zu Agent-Mustern**: Konfiguration `azd init --template get-started-with-ai-agents`
- **Tool-Einrichtung und Umgebungsvariablen**: Überwachung
- **Integration mit Application Insights**: Übungen
- **Schrittweises praktisches Lernen**: Jeweils 20–45 Minuten
- **Dev-Container-Umgebung aktualisiert**: Diese Version aktualisiert die Dev-Container-Konfiguration mit modernen Tools und besseren Standardeinstellungen für das AZD-Lernerlebnis (Geändert)

---

### [v3.12.0] - 2026-02-05

#### Basisimage
**Aktualisiert von.**

#### zu
- **🐳 aktuellste stabile Debian-Version**: Containername `python:3.12-bullseye` Zur besseren Verständlichkeit von „Python 3“ in „AZD für Einsteiger“ umbenannt `python:3.12-bookworm` (Hinzugefügt)
- **📛 Neue Dev-Container-Features**: mit aktivierter Bicep-Unterstützung

#### LTS-Version für AZD-Vorlagen
- **🔧 für die Vorlagenverwaltung**:
  - `azure-cli` für Bereitstellungen von Container-Apps
  - `node:20` (Portweiterleitung)
  - `github-cli` Vorkonfigurierte Ports für gängige Entwicklungsaufgaben:
  - `docker-in-docker` MkDocs-Vorschau

- **🔌 Web-Apps**: Python Flask
  - 8000 (APIs)
  - 3000 (Neue VS-Code-Erweiterungen)
  - 5000 (– Verbesserte Python-IntelliSense)
  - 8080 (– Unterstützung für Azure Functions)

- **🧩 - Erweiterte Python-IntelliSense**:
  - `ms-python.vscode-pylance` - Unterstützung für Azure Functions
  - `ms-azuretools.vscode-azurefunctions` - Unterstützung für Azure Functions
  - `ms-azuretools.vscode-docker` - Docker-Unterstützung
  - `ms-azuretools.vscode-bicep` - Unterstützung der Bicep-Sprache
  - `ms-azure-devtools.azure-resource-groups` - Azure-Ressourcenverwaltung
  - `yzhang.markdown-all-in-one` - Markdown-Bearbeitung
  - `DavidAnson.vscode-markdownlint` - Markdown-Linting
  - `bierner.markdown-mermaid` - Unterstützung für Mermaid-Diagramme
  - `redhat.vscode-yaml` - YAML-Unterstützung (für azure.yaml)
  - `eamodio.gitlens` - Git-Visualisierung
  - `mhutchie.git-graph` - Git-Verlauf

- **⚙️ VS Code-Einstellungen**: Standardeinstellungen für den Python-Interpreter, Formatierung beim Speichern und das Entfernen nachgestellter Leerzeichen hinzugefügt

- **📦 requirements-dev.txt aktualisiert**:
  - MkDocs-Minify-Plugin hinzugefügt
  - pre-commit zur Sicherstellung der Codequalität hinzugefügt
  - Azure-SDK-Pakete hinzugefügt (azure-identity, azure-mgmt-resource)

#### Behoben
- **Befehl nach der Erstellung**: Überprüft jetzt beim Start des Containers die Installation von AZD und Azure CLI

---

### [v3.11.0] - 2026-02-05

#### Umfassende Überarbeitung der einsteigerfreundlichen README
**Diese Version verbessert die README.md erheblich, damit sie für Einsteiger leichter zugänglich ist, und ergänzt wichtige Ressourcen für KI-Entwickler.**

#### Hinzugefügt
- **🆚 Vergleich zwischen Azure CLI und AZD**: Klare Erläuterung, wann welches Tool verwendet werden sollte, mit praktischen Beispielen
- **🌟 Nützliche AZD-Links**: Direktlinks zur Community-Vorlagengalerie und zu Beitragsressourcen:
  - [Nützliche AZD-Galerie](https://azure.github.io/awesome-azd/) - Über 200 sofort bereitstellbare Vorlagen
  - [Vorlage einreichen](https://github.com/Azure/awesome-azd/issues) - Beiträge aus der Community
- **🎯 Schnellstartanleitung**: Vereinfachter Einstiegsbereich mit drei Schritten (Installieren → Anmelden → Bereitstellen)
- **📊 Navigationstabelle nach Erfahrungsstand**: Klare Orientierung, wo Entwickler je nach Erfahrung beginnen sollten

#### Geändert
- **README-Struktur**: Für eine schrittweise Informationsvermittlung neu organisiert – die wichtigsten Informationen stehen am Anfang
- **Einführungsabschnitt**: Neu formuliert, um „Die Magie von `azd up`“ für absolute Einsteiger zu erklären
- **Doppelte Inhalte entfernt**: Doppelter Abschnitt zur Fehlerbehebung entfernt
- **Befehle zur Fehlerbehebung**: Behoben `azd logs` Referenz auf gültige Befehle umgestellt `azd monitor --logs`

#### Behoben
- **🔐 Authentifizierungsbefehle**: Hinzugefügt `azd auth login` und `azd auth logout` in cheat-sheet.md
- **Ungültige Befehlsreferenzen**: Verbliebene Referenzen auf `azd logs` aus dem Abschnitt zur Fehlerbehebung in der README entfernt

#### Hinweise
- **Umfang**: Änderungen an der Hauptdatei README.md und an Ressourcen vorgenommen/cheat-sheet.md
- **Zielgruppe**: Verbesserungen speziell für Entwickler, die neu bei AZD sind

---

### [v3.10.0] - 2026-02-05

#### Korrektur der Azure Developer CLI-Befehle
**Diese Version korrigiert nicht vorhandene AZD-Befehle in der gesamten Dokumentation und stellt sicher, dass alle Codebeispiele eine gültige Azure Developer CLI-Syntax verwenden.**

#### Behoben
- **🔧 Nicht vorhandene AZD-Befehle entfernt**: Umfassende Prüfung und Korrektur ungültiger Befehle:
  - `azd logs` (existiert nicht) → ersetzt durch `azd monitor --logs` oder Azure-CLI-Alternativen
  - `azd service` Unterbefehle (existieren nicht) → ersetzt durch `azd show` und Azure CLI
  - `azd infra import/export/validate` (existieren nicht) → entfernt oder durch gültige Alternativen ersetzt
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` Flags (existieren nicht) → entfernt
  - `azd provision --what-if/--rollback` Flags (existieren nicht) → aktualisiert, sodass nun `--preview`
  - `azd config validate` (nicht existiert) → ersetzt durch `azd config list`
  - `azd info`, `azd history`, `azd metrics` (existieren nicht) → entfernt

- **📚 Dateien mit korrigierten Befehlen**:
  - `resources/cheat-sheet.md`: Befehlsreferenz umfassend überarbeitet
  - `docs/deployment/deployment-guide.md`: Rollback- und Bereitstellungsstrategien korrigiert
  - `docs/troubleshooting/debugging.md`: Abschnitte zur Protokollanalyse korrigiert
  - `docs/troubleshooting/common-issues.md`: Befehle zur Fehlerbehebung aktualisiert
  - `docs/troubleshooting/ai-troubleshooting.md`: AZD-Debugging-Abschnitt korrigiert
  - `docs/getting-started/azd-basics.md`: Überwachungsbefehle korrigiert
  - `docs/getting-started/first-project.md`: Beispiele zur Überwachung und zum Debugging aktualisiert
  - `docs/getting-started/installation.md`: Beispiele für Hilfe und Version korrigiert
  - `docs/pre-deployment/application-insights.md`: Befehle zur Protokollanzeige korrigiert
  - `docs/pre-deployment/coordination-patterns.md`: Befehle zum Debuggen von Agents korrigiert

- **📝 Versionsreferenz aktualisiert**: 
  - `docs/getting-started/installation.md`: Fest codierte `1.5.0` Version durch eine allgemeine `1.x.x` Version mit Link zu den Releases ersetzt

#### Geändert
- **Rollback-Strategien**: Dokumentation auf Git-basiertes Rollback umgestellt (AZD verfügt nicht über eine native Rollback-Funktion)
- **Protokollanzeige**: Referenzen auf `azd logs` durch `azd monitor --logs`, `azd monitor --live`und Azure-CLI-Befehle ersetzt
- **Leistungsabschnitt**: Nicht vorhandene parallele Bereitstellungs-/und inkrementelle Bereitstellungs-Flags entfernt und gültige Alternativen bereitgestellt

#### Technische Details
- **Gültige AZD-Befehle**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Gültige azd-monitor-Flags**: `--live`, `--logs`, `--overview`
- **Entfernte Funktionen**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Hinweise
- **Überprüfung**: Befehle anhand der Azure Developer CLI v1.23.x überprüft

---

### [v3.9.0] - 2026-02-05

#### Abschluss des Workshops und Verbesserung der Dokumentationsqualität
**Diese Version vervollständigt die interaktiven Workshop-Module, behebt alle defekten Dokumentationslinks und verbessert die Gesamtqualität der Inhalte für KI-Entwickler, die Microsoft AZD verwenden.**

#### Hinzugefügt
- **📝 CONTRIBUTING.md**: Neues Dokument mit Beitragsrichtlinien, darunter:
  - Klare Anweisungen zum Melden von Problemen und Vorschlagen von Änderungen
  - Dokumentationsstandards für neue Inhalte
  - Richtlinien für Codebeispiele und Konventionen für Commit-Nachrichten
  - Informationen zur Beteiligung an der Community

#### Abgeschlossen
- **🎯 Workshop-Modul 7 (Abschluss)**: Vollständig abgeschlossenes Abschlussmodul mit:
  - Umfassende Zusammenfassung der Workshop-Ergebnisse
  - Abschnitt zu den erlernten Schlüsselkonzepten von AZD, Vorlagen und Microsoft Foundry
  - Empfehlungen zur Fortsetzung des Lernpfads
  - Workshop-Herausforderungen mit Schwierigkeitsbewertungen
  - Links zu Community-Feedback und Support

- **📚 Workshop-Modul 3 (Zerlegen)**: Aktualisierte Lernziele mit:
  - Anleitung zur Aktivierung von GitHub Copilot mit MCP-Servern
  - Verständnis der Ordnerstruktur von AZD-Vorlagen
  - Infrastruktur als Code (Bicep) Organisationsmuster
  - Anleitungen für praktische Übungen

- **🔧 Workshop-Modul 6 (Ressourcenabbau)**: Abgeschlossen mit:
  - Lernziele zur Ressourcenbereinigung und Kostenverwaltung
  - `azd down` Nutzung zur sicheren Bereitstellung des Infrastrukturabbaus
  - Anleitung zur Wiederherstellung vorläufig gelöschter Cognitive Services
  - Zusätzliche Anregungen zur Erkundung von GitHub Copilot und Azure Portal

#### Behoben
- **🔗 Defekte Links korrigiert**: Über 15 defekte interne Dokumentationslinks repariert:
  - `docs/ai-foundry/ai-model-deployment.md`: Pfade zu microsoft-foundry-integration.md korrigiert
  - `docs/troubleshooting/ai-troubleshooting.md`: Pfade zu ai-model-deployment.md und production-ai-practices.md korrigiert
  - `docs/getting-started/first-project.md`: Nicht vorhandenes cicd-integration.md durch deployment-guide.md ersetzt
  - `examples/retail-scenario.md`: Pfade zu FAQ und Fehlerbehebungsleitfaden korrigiert
  - `examples/container-app/microservices/README.md`: Pfade zur Kursstartseite und zum Bereitstellungsleitfaden korrigiert
  - `resources/faq.md` und `resources/glossary.md`: Verweise auf KI-Kapitel aktualisiert
  - `course-outline.md`: Verweise auf den Leitfaden für Kursleiter und das KI-Workshop-Lab korrigiert

- **📅 Workshop-Statusbanner**: Von „In Bearbeitung“ auf den aktiven Workshop-Status mit Datum im Februar 2026 aktualisiert

- **🔗 Workshop-Navigation**: Defekte Navigationslinks in der Workshop-README.md korrigiert, die auf den nicht vorhandenen Ordner lab-1-azd-basics verwiesen

#### Geändert
- **Workshop-Präsentation**: Warnung „In Bearbeitung“ entfernt; der Workshop ist jetzt abgeschlossen und einsatzbereit
- **Konsistente Navigation**: Sichergestellt, dass alle Workshop-Module über eine geeignete modulübergreifende Navigation verfügen
- **Verweise auf den Lernpfad**: Querverweise auf Kapitel aktualisiert, damit sie die korrekten microsoft-foundry-Pfade verwenden

#### Überprüft
- ✅ Alle englischen Markdown-Dateien enthalten gültige interne Links
- ✅ Die Workshop-Module 0–7 sind mit Lernzielen vollständig
- ✅ Die Navigation zwischen Kapiteln und Modulen funktioniert ordnungsgemäß
- ✅ Die Inhalte eignen sich für KI-Entwickler, die Microsoft AZD verwenden
- ✅ Einsteigerfreundliche Sprache und Struktur wurden durchgehend beibehalten
- ✅ CONTRIBUTING.md bietet klare Anleitungen für Mitwirkende aus der Community

#### Technische Umsetzung
- **Linküberprüfung**: Ein automatisiertes PowerShell-Skript hat alle internen .md-Links überprüft
- **Inhaltsprüfung**: Manuelle Überprüfung der Vollständigkeit des Workshops und der Eignung für Einsteiger
- **Navigationssystem**: Einheitliche Navigationsmuster für Kapitel und Module angewendet

#### Hinweise
- **Umfang**: Änderungen wurden nur an der englischen Dokumentation vorgenommen
- **Übersetzungen**: Übersetzungsordner wurden in dieser Version nicht aktualisiert (Die automatisierte Übersetzung wird später synchronisiert)
- **Dauer des Workshops**: Der vollständige Workshop bietet jetzt 3–4 Stunden praktisches Lernen

---

### [v3.8.0] - 2025-11-19

#### Erweiterte Dokumentation: Überwachung, Sicherheit und Multi-Agent-Muster
**Diese Version ergänzt umfassende Lektionen der Qualitätsstufe A zur Application-Insights-Integration, zu Authentifizierungsmustern und zur Multi-Agent-Koordination für Produktionsbereitstellungen.**

#### Hinzugefügt
- **📊 Lektion zur Application-Insights-Integration**: in `docs/pre-deployment/application-insights.md`:
  - AZD-fokussierte Bereitstellung mit automatischer Bereitstellung der Ressourcen
  - Vollständige Bicep-Vorlagen für Application Insights und Log Analytics
  - Funktionsfähige Python-Anwendungen mit benutzerdefinierter Telemetrie (Über 1.200 Zeilen)
  - KI-/LLM-Überwachungsmuster (Token-/Kostenverfolgung für Microsoft Foundry-Modelle)
  - 6 Mermaid-Diagramme (Architektur, verteiltes Tracing, Telemetriefluss)
  - 3 praktische Übungen (Warnungen, Dashboards, KI-Überwachung)
  - Kusto-Abfragebeispiele und Strategien zur Kostenoptimierung
  - Live-Metrik-Streaming und Echtzeit-Debugging
  - 40–50 Minuten Lernzeit mit produktionsreifen Mustern

- **🔐 Lektion zu Authentifizierungs- und Sicherheitsmustern**: in `docs/getting-started/authsecurity.md`:
  - 3 Authentifizierungsmuster (Verbindungszeichenfolgen, Key Vault, verwaltete Identität)
  - Vollständige Bicep-Infrastrukturvorlagen für sichere Bereitstellungen
  - Node.js-Anwendungscode mit Azure-SDK-Integration
  - 3 vollständige Übungen (Aktivieren der verwalteten Identität, benutzerseitig zugewiesene Identität, Key-Vault-Rotation)
  - Bewährte Sicherheitspraktiken und RBAC-Konfigurationen
  - Leitfaden zur Fehlerbehebung und Kostenanalyse
  - Produktionsreife passwortlose Authentifizierungsmuster

- **🤖 Lektion zu Mustern für die Multi-Agent-Koordination**: in `docs/pre-deployment/coordination-patterns.md`:
  - 5 Koordinationsmuster (Sequenziell, parallel, hierarchisch, ereignisgesteuert, Konsens)
  - Vollständige Implementierung eines Orchestrierungsdienstes (Python/Flask, über 1.500 Zeilen)
  - 3 spezialisierte Agent-Implementierungen (Recherche, Autor, Lektor)
  - Service-Bus-Integration für die Nachrichtenwarteschlange
  - Cosmos-DB-Zustandsverwaltung für verteilte Systeme
  - 6 Mermaid-Diagramme zur Darstellung der Agent-Interaktionen
  - 3 fortgeschrittene Übungen (Timeout-Behandlung, Wiederholungslogik, Circuit Breaker)
  - Kostenaufschlüsselung ($240-565/Monat) mit Optimierungsstrategien
  - Application-Insights-Integration zur Überwachung

#### Erweitert
- **Kapitel zur Vorbereitung der Bereitstellung**: Enthält jetzt umfassende Überwachungs- und Koordinationsmuster
- **Kapitel „Erste Schritte“**: Um professionelle Authentifizierungsmuster erweitert
- **Produktionsreife**: Vollständige Abdeckung von Sicherheit bis Beobachtbarkeit
- **Kursübersicht**: Verweist jetzt auf die neuen Lektionen in den Kapiteln 3 und 6

#### Geändert
- **Lernfortschritt**: Sicherheit und Überwachung besser in den gesamten Kurs integriert
- **Dokumentationsqualität**: Einheitliche Qualitätsstandards der Stufe A (95-97%) in den neuen Lektionen
- **Produktionsmuster**: Vollständige End-to-End-Abdeckung für Unternehmensbereitstellungen

#### Verbessert
- **Entwicklererfahrung**: Klarer Weg von der Entwicklung bis zur Produktionsüberwachung
- **Sicherheitsstandards**: Professionelle Muster für Authentifizierung und Geheimnisverwaltung
- **Beobachtbarkeit**: Vollständige Application-Insights-Integration mit AZD
- **KI-Workloads**: Spezialisierte Überwachung für Microsoft Foundry-Modelle und Multi-Agent-Systeme

#### Überprüft
- ✅ Alle Lektionen enthalten vollständigen, funktionsfähigen Code (keine Codefragmente)
- ✅ Mermaid-Diagramme für visuelles Lernen (insgesamt 19 in 3 Lektionen)
- ✅ Praktische Übungen mit Überprüfungsschritten (insgesamt 9)
- ✅ Produktionsreife Bicep-Vorlagen, die sich bereitstellen lassen über `azd up`
- ✅ Kostenanalysen und Optimierungsstrategien
- ✅ Leitfäden zur Fehlerbehebung und bewährte Praktiken
- ✅ Wissensüberprüfungen mit Verifizierungsbefehlen

#### Ergebnisse der Dokumentationsbewertung
- **docs/pre-deployment/application-insights.md**: - Umfassender Leitfaden zur Überwachung
- **docs/getting-started/authsecurity.md**: - Professionelle Sicherheitsmuster
- **docs/pre-deployment/coordination-patterns.md**: - Fortgeschrittene Multi-Agent-Architekturen
- **Insgesamt neue Inhalte**: - Konsequent hohe Qualitätsstandards

#### Technische Implementierung
- **Application Insights**: Log Analytics + benutzerdefinierte Telemetrie + verteiltes Tracing
- **Authentifizierung**: Managed Identity + Key Vault + RBAC-Muster
- **Multi-Agenten-System**: Service Bus + Cosmos DB + Container Apps + Orchestrierung
- **Überwachung**: Live-Metriken + Kusto-Abfragen + Warnungen + Dashboards
- **Kostenmanagement**: Sampling-Strategien, Aufbewahrungsrichtlinien, Budgetkontrollen

### [v3.7.0] - 2025-11-19

#### Verbesserungen der Dokumentationsqualität und neues Beispiel für Microsoft Foundry Models
**Diese Version verbessert die Dokumentationsqualität im gesamten Repository und ergänzt ein vollständiges Bereitstellungsbeispiel für Microsoft Foundry Models mit einer gpt-4.1-Chatoberfläche.**

#### Hinzugefügt
- **🤖 Chatbeispiel für Microsoft Foundry Models**: Vollständige gpt-4.1-Bereitstellung mit funktionsfähiger Implementierung in `examples/azure-openai-chat/`:
  - Vollständige Infrastruktur für Microsoft Foundry Models (Bereitstellung des gpt-4.1-Modells)
  - Python-Kommandozeilen-Chatoberfläche mit Gesprächsverlauf
  - Key-Vault-Integration zur sicheren Speicherung von API-Schlüsseln
  - Nachverfolgung der Token-Nutzung und Kostenschätzung
  - Ratenbegrenzung und Fehlerbehandlung
  - Umfassende README mit Bereitstellungsanleitung für 35–45 Minuten
  - 11 produktionsreife Dateien (Bicep-Vorlagen, Python-App, Konfiguration)
- **📚 Dokumentationsübungen**: Praktische Übungen zum Konfigurationsleitfaden hinzugefügt:
  - Übung 1: Konfiguration mehrerer Umgebungen (15 Minuten)
  - Übung 2: Übung zur Geheimnisverwaltung (10 Minuten)
  - Klare Erfolgskriterien und Überprüfungsschritte
- **✅ Überprüfung der Bereitstellung**: Abschnitt zur Überprüfung im Bereitstellungsleitfaden ergänzt:
  - Verfahren zur Zustandsprüfung
  - Checkliste der Erfolgskriterien
  - Erwartete Ausgaben für alle Bereitstellungsbefehle
  - Kurzübersicht zur Fehlerbehebung

#### Erweitert
- **Beispiele/README.md**: Auf Qualitätsstufe A aktualisiert (93%):
  - azure-openai-chat zu allen relevanten Abschnitten hinzugefügt
  - Anzahl lokaler Beispiele von 3 auf 4 aktualisiert
  - Zur Tabelle mit KI-Anwendungsbeispielen hinzugefügt
  - In den Schnellstart für fortgeschrittene Einsteiger integriert
  - Zum Abschnitt „Microsoft Foundry-Vorlagen“ hinzugefügt
  - Vergleichsmatrix und Abschnitte zur Technologieermittlung aktualisiert
- **Dokumentationsqualität**: Von B+ verbessert (87%) → A- (92%) im gesamten Ordner docs:
  - Erwartete Ausgaben zu wichtigen Befehlsbeispielen hinzugefügt
  - Überprüfungsschritte für Konfigurationsänderungen aufgenommen
  - Praktisches Lernen mit Übungen vertieft

#### Geändert
- **Lernfortschritt**: Bessere Integration von KI-Beispielen für fortgeschrittene Lernende
- **Dokumentationsstruktur**: Umsetzbarere Übungen mit klaren Ergebnissen
- **Überprüfungsprozess**: Explizite Erfolgskriterien zu wichtigen Arbeitsabläufen hinzugefügt

#### Verbessert
- **Entwicklererfahrung**: Die Bereitstellung von Microsoft Foundry Models dauert jetzt 35–45 Minuten (im Vergleich zu 60–90 Minuten bei komplexen Alternativen)
- **Kostentransparenz**: Klare Kostenschätzungen ($50-200/Monat) für das Beispiel mit Microsoft Foundry Models
- **Lernpfad**: KI-Entwickler erhalten mit azure-openai-chat einen klaren Einstiegspunkt
- **Dokumentationsstandards**: Konsistente erwartete Ausgaben und Überprüfungsschritte

#### Validiert
- ✅ Das Beispiel für Microsoft Foundry Models funktioniert vollständig mit `azd up`
- ✅ Alle 11 Implementierungsdateien sind syntaktisch korrekt
- ✅ Die README-Anweisungen entsprechen der tatsächlichen Bereitstellungserfahrung
- ✅ Dokumentationslinks an mehr als 8 Stellen aktualisiert
- ✅ Der Beispielindex führt die 4 lokalen Beispiele korrekt auf
- ✅ Keine doppelten externen Links in Tabellen
- ✅ Alle Navigationsverweise sind korrekt

#### Technische Implementierung
- **Architektur von Microsoft Foundry Models**: Muster: gpt-4.1 + Key Vault + Container Apps
- **Sicherheit**: Für Managed Identity vorbereitet, Geheimnisse in Key Vault
- **Überwachung**: Integration von Application Insights
- **Kostenmanagement**: Token-Nachverfolgung und Optimierung der Nutzung
- **Bereitstellung**: Einzelner `azd up` Befehl für die vollständige Einrichtung

### [v3.6.0] - 2025-11-19

#### Wichtiges Update: Beispiele für die Bereitstellung von Container Apps
**Diese Version bietet umfassende, produktionsreife Beispiele für die Bereitstellung von Containeranwendungen mit der Azure Developer CLI (AZD)sowie vollständige Dokumentation und Integration in den Lernpfad.**

#### Hinzugefügt
- **🚀 Beispiele für Container Apps**: Neue lokale Beispiele in `examples/container-app/`:
  - [Hauptleitfaden](examples/container-app/README.md): Vollständiger Überblick über containerisierte Bereitstellungen, Schnellstart, Produktion und erweiterte Muster
  - [Einfache Flask-API](../../examples/container-app/simple-flask-api): Einsteigerfreundliche REST-API mit Skalierung auf null, Integritätsprüfungen, Überwachung und Fehlerbehebung
  - [Microservices-Architektur](../../examples/container-app/microservices): Produktionsreife Bereitstellung mehrerer Dienste (API-Gateway, Produkt, Bestellung, Benutzer, Benachrichtigung), asynchrone Nachrichtenübermittlung, Service Bus, Cosmos DB, Azure SQL, verteiltes Tracing, Blue-Green-Bereitstellung/Canary-Bereitstellung
- **Bewährte Methoden**: Sicherheit, Überwachung, Kostenoptimierung und CI/CD-Anleitung für containerisierte Workloads
- **Codebeispiele**: Vollständig `azure.yaml`, Bicep-Vorlagen und mehrsprachige Dienstimplementierungen (Python, Node.js, C#, Go)
- **Tests und Fehlerbehebung**: End-to-End-Testszenarien, Überwachungsbefehle, Anleitungen zur Fehlerbehebung

#### Geändert
- **README.md**: Aktualisiert, um die neuen Beispiele für Container Apps unter „Lokale Beispiele – Containeranwendungen“ vorzustellen und darauf zu verlinken
- **Beispiele/README.md**: Aktualisiert, um Beispiele für Container Apps hervorzuheben, Einträge in der Vergleichsmatrix hinzuzufügen und Technologie/sowie Architekturverweise zu aktualisieren
- **Kursübersicht und Lernleitfaden**: Verweise auf die neuen Beispiele für Container Apps und Bereitstellungsmuster in den relevanten Kapiteln aktualisiert

#### Validiert
- ✅ Alle neuen Beispiele lassen sich bereitstellen mit `azd up` und entsprechen bewährten Methoden
- ✅ Dokumentations-Querverweise und Navigation aktualisiert
- ✅ Beispiele decken Szenarien von Einsteigern bis Fortgeschrittenen ab, einschließlich produktionsreifer Microservices

#### Hinweise
- **Umfang**: Nur englische Dokumentation und Beispiele
- **Nächste Schritte**: In zukünftigen Releases um weitere fortgeschrittene Containermuster und CI/CD-Automatisierung ergänzen

### [v3.5.0] - 2025-11-19

#### Produktumbenennung: Microsoft Foundry
**Diese Version setzt in der gesamten englischen Dokumentation eine umfassende Produktnamensänderung von „Microsoft Foundry“ zu „Microsoft Foundry“ um und trägt damit der offiziellen Umbenennung durch Microsoft Rechnung.**

#### Geändert
- **🔄 Aktualisierung des Produktnamens**: Vollständige Umbenennung von „Microsoft Foundry“ zu „Microsoft Foundry“
  - Alle Verweise in der englischen Dokumentation im Ordner `docs/` aktualisiert
  - Ordner umbenannt: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Datei umbenannt: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Insgesamt wurden 23 Inhaltsverweise in 7 Dokumentationsdateien aktualisiert

- **📁 Änderungen an der Ordnerstruktur**:
  - `docs/ai-foundry/` umbenannt in `docs/microsoft-foundry/`
  - Alle Querverweise an die neue Ordnerstruktur angepasst
  - Navigationslinks in der gesamten Dokumentation überprüft

- **📄 Umbenennung von Dateien**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Alle internen Links aktualisiert, sodass sie auf den neuen Dateinamen verweisen

#### Aktualisierte Dateien
- **Kapiteldokumentation** (7 Dateien):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 3 Navigationslinks aktualisiert
  - `docs/microsoft-foundry/ai-workshop-lab.md` - 4 Produktnamensverweise aktualisiert
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Microsoft Foundry wurde bereits verwendet (bei vorherigen Aktualisierungen)
  - `docs/microsoft-foundry/production-ai-practices.md` - 3 Verweise aktualisiert (Übersicht, Community-Feedback, Dokumentation)
  - `docs/getting-started/azd-basics.md` - 4 Querverweislinks aktualisiert
  - `docs/getting-started/first-project.md` - 2 Kapitelnavigationslinks aktualisiert
  - `docs/getting-started/installation.md` - 2 Links zum nächsten Kapitel aktualisiert
  - `docs/troubleshooting/ai-troubleshooting.md` - 3 Verweise aktualisiert (Navigation, Discord-Community)
  - `docs/troubleshooting/common-issues.md` - 1 Navigationslink aktualisiert
  - `docs/troubleshooting/debugging.md` - 1 Navigationslink aktualisiert

- **Kursstrukturdateien** (2 Dateien):
  - `README.md` - 17 Verweise aktualisiert (Kursübersicht, Kapiteltitel, Vorlagenabschnitt, Einblicke aus der Community)
  - `course-outline.md` - 14 Verweise aktualisiert (Übersicht, Lernziele, Kursressourcen)

#### Validiert
- ✅ Keine Verweise auf den Ordnerpfad „ai-foundry“ mehr in englischen Dokumenten
- ✅ Keine Verweise auf den Produktnamen „Microsoft Foundry“ mehr in englischen Dokumenten
- ✅ Alle Navigationslinks funktionieren mit der neuen Ordnerstruktur
- ✅ Dateien und Ordner erfolgreich umbenannt
- ✅ Querverweise zwischen Kapiteln überprüft

#### Hinweise
- **Umfang**: Änderungen wurden ausschließlich auf die englische Dokumentation im Ordner `docs/` angewendet
- **Übersetzungen**: Übersetzungsordner (`translations/`) in dieser Version nicht aktualisiert
- **Workshop**: Workshop-Materialien (`workshop/`) in dieser Version nicht aktualisiert
- **Beispiele**: Beispieldateien verweisen möglicherweise noch auf die alte Benennung (wird in einem zukünftigen Update berücksichtigt)
- **Externe Links**: Externe URLs und Verweise auf das GitHub-Repository bleiben unverändert

#### Migrationsleitfaden für Mitwirkende
Wenn lokale Branches oder Dokumentationen auf die alte Struktur verweisen:
1. Ordnerverweise aktualisieren: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Dateiverweise aktualisieren: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Produktnamen ersetzen: „Microsoft Foundry“ → „Microsoft Foundry“
4. Überprüfen, ob alle internen Dokumentationslinks weiterhin funktionieren

---

### [v3.4.0] - 2025-10-24

#### Verbesserungen an der Infrastrukturvorschau und -validierung
**Diese Version bietet umfassende Unterstützung für die neue Vorschaufunktion der Azure Developer CLI und verbessert die Benutzererfahrung im Workshop.**

#### Hinzugefügt
- **🧪 Dokumentation zur Funktion azd provision --preview**: Umfassende Erläuterungen zur neuen Funktion für die Infrastrukturvorschau
  - Befehlsreferenz und Anwendungsbeispiele im Spickzettel
  - Ausführliche Integration in den Bereitstellungsleitfaden mit Anwendungsfällen und Vorteilen
  - Integration einer Vorabprüfung für eine sicherere Bereitstellungsvalidierung
  - Aktualisierungen des Einstiegshandbuchs mit sicherheitsorientierten Bereitstellungsverfahren
- **🚧 Workshop-Statusbanner**: Professionelles HTML-Banner, das den Entwicklungsstatus des Workshops anzeigt
  - Verlaufsdesign mit Baustellenindikatoren für eine klare Benutzerkommunikation
  - Zeitstempel der letzten Aktualisierung für mehr Transparenz
  - Responsives Design für Mobilgeräte auf allen Gerätetypen

#### Erweitert
- **Infrastruktursicherheit**: Vorschaufunktion in die gesamte Bereitstellungsdokumentation integriert
- **Validierung vor der Bereitstellung**: Automatisierte Skripte umfassen jetzt Tests der Infrastrukturvorschau
- **Entwicklerworkflow**: Befehlsfolgen aktualisiert, sodass die Vorschau als bewährte Methode enthalten ist
- **Workshop-Erlebnis**: Klare Erwartungen zum Entwicklungsstatus der Inhalte für Benutzer

#### Geändert
- **Bewährte Bereitstellungsmethoden**: Ein Vorschau-zuerst-Workflow wird jetzt empfohlen
- **Dokumentationsablauf**: Infrastrukturvalidierung im Lernprozess nach vorn verlegt
- **Präsentation des Workshops**: Professionelle Statuskommunikation mit einem klaren Entwicklungszeitplan

#### Verbessert
- **Sicherheitsorientierter Ansatz**: Infrastrukturänderungen können jetzt vor der Bereitstellung validiert werden
- **Teamzusammenarbeit**: Vorschauergebnisse können zur Überprüfung und Freigabe geteilt werden
- **Kostenbewusstsein**: Besseres Verständnis der Ressourcenkosten vor der Bereitstellung
- **Risikominderung**: Weniger fehlgeschlagene Bereitstellungen durch frühzeitige Validierung

#### Technische Implementierung
- **Integration in mehrere Dokumente**: Die Vorschaufunktion ist in 4 wichtigen Dateien dokumentiert
- **Befehlsmuster**: Einheitliche Syntax und Beispiele in der gesamten Dokumentation
- **Integration bewährter Methoden**: Vorschau in Validierungsworkflows und Skripte aufgenommen
- **Visuelle Indikatoren**: Deutliche Kennzeichnung neuer Funktionen zur leichteren Auffindbarkeit

#### Workshop-Infrastruktur
- **Statuskommunikation**: Professionelles HTML-Banner mit Verlaufsdesign
- **Benutzererfahrung**: Ein klarer Entwicklungsstatus verhindert Verwirrung
- **Professionelle Präsentation**: Die Glaubwürdigkeit des Repositorys bleibt gewahrt, während Erwartungen klar kommuniziert werden
- **Transparenz beim Zeitplan**: Zeitstempel „Zuletzt aktualisiert: Oktober 2025“ zur Rechenschaftspflicht

### [v3.3.0] - 2025-09-24

#### Erweiterte Workshop-Materialien und interaktives Lernerlebnis
**Diese Version führt umfassende Workshop-Materialien mit interaktiven, browserbasierten Anleitungen und strukturierten Lernpfaden ein.**

#### Hinzugefügt
- **🎥 Interaktiver Workshop-Leitfaden**: Browserbasiertes Workshop-Erlebnis mit MkDocs-Vorschaufunktion
- **📝 Strukturierte Workshop-Anleitungen**: Geführter Lernpfad in 7 Schritten – von der Erkundung bis zur Anpassung
  - 0-Introduction: Workshop-Übersicht und Einrichtung
  - 1-Select-AI-Template: Vorlagen entdecken und auswählen
  - 2-Validate-AI-Template: Bereitstellungs- und Validierungsverfahren
  - 3-Deconstruct-AI-Template: Vorlagenarchitektur verstehen
  - 4-Configure-AI-Template: Konfiguration und Anpassung
  - 5-Customize-AI-Template: Erweiterte Änderungen und Iterationen
  - 6-Teardown-Infrastructure: Bereinigung und Ressourcenverwaltung
  - 7-Wrap-up: Zusammenfassung und nächste Schritte
- **🛠️ Workshop-Tools**: MkDocs-Konfiguration mit Material-Theme für ein verbessertes Lernerlebnis
- **🎯 Praktischer Lernpfad**: 3-Schritte-Methode (Erkundung → Bereitstellung → Anpassung)
- **📱 Integration von GitHub Codespaces**: Nahtlose Einrichtung der Entwicklungsumgebung

#### Erweitert
- **KI-Workshop-Lab**: Erweitert um ein umfassendes, strukturiertes Lernerlebnis von 2–3 Stunden
- **Workshop-Dokumentation**: Professionelle Präsentation mit Navigation und visuellen Hilfsmitteln
- **Lernfortschritt**: Klare Schritt-für-Schritt-Anleitung von der Vorlagenauswahl bis zur Bereitstellung in der Produktion
- **Entwicklererfahrung**: Integrierte Tools für optimierte Entwicklungsworkflows

#### Verbessert
- **Barrierefreiheit**: Browserbasierte Oberfläche mit Suche, Kopierfunktion und Designumschaltung
- **Selbstbestimmtes Lernen**: Flexibler Workshop-Aufbau für unterschiedliche Lerngeschwindigkeiten
- **Praktische Anwendung**: Praxisnahe Szenarien zur Bereitstellung von KI-Vorlagen
- **Community-Integration**: Discord-Integration für Unterstützung und Zusammenarbeit im Workshop

#### Workshop-Funktionen
- **Integrierte Suche**: Schnelles Auffinden von Stichwörtern und Lektionen
- **Codeblöcke kopieren**: Funktion zum Kopieren aller Codebeispiele beim Darüberfahren
- **Themenumschalter**: Dunkelmodus/Unterstützung des Hellmodus für unterschiedliche Präferenzen
- **Visuelle Materialien**: Screenshots und Diagramme für ein besseres Verständnis
- **Hilfeintegration**: Direkter Discord-Zugang für Community-Support

### [v3.2.0] - 2025-09-17

#### Umfassende Neustrukturierung der Navigation und kapitelbasiertes Lernsystem
**Diese Version führt eine umfassende, kapitelbasierte Lernstruktur mit verbesserter Navigation im gesamten Repository ein.**

#### Hinzugefügt
- **📚 Kapitelbasiertes Lernsystem**: Der gesamte Kurs wurde in 8 aufeinander aufbauende Lernkapitel umstrukturiert
  - Kapitel 1: Grundlagen und schneller Einstieg (⭐ – 30–45 Min.)
  - Kapitel 2: KI-zentrierte Entwicklung (⭐⭐ – 1–2 Std.)
  - Kapitel 3: Konfiguration und Authentifizierung (⭐⭐ – 45–60 Min.)
  - Kapitel 4: Infrastructure as Code und Bereitstellung (⭐⭐⭐ – 1–1,5 Std.)
  - Kapitel 5: KI-Lösungen mit mehreren Agents (⭐⭐⭐⭐ – 2–3 Std.)
  - Kapitel 6: Validierung und Planung vor der Bereitstellung (⭐⭐ – 1 Std.)
  - Kapitel 7: Fehlerbehebung und Debugging (⭐⭐ – 1–1,5 Std.)
  - Kapitel 8: Muster für Produktion und Unternehmen (⭐⭐⭐⭐ – 2–3 Std.)
- **📚 Umfassendes Navigationssystem**: Einheitliche Navigationskopf- und -fußzeilen in der gesamten Dokumentation
- **🎯 Fortschrittsverfolgung**: Checkliste zum Kursabschluss und System zur Überprüfung des Lernerfolgs
- **🗺️ Hinweise zum Lernpfad**: Klare Einstiegspunkte für verschiedene Erfahrungsstufen und Ziele
- **🔗 Navigation mit Querverweisen**: Verwandte Kapitel und Voraussetzungen sind klar miteinander verknüpft

#### Verbessert
- **README-Struktur**: In eine strukturierte Lernplattform mit kapitelbasierter Gliederung umgewandelt
- **Dokumentationsnavigation**: Jede Seite enthält jetzt den Kapitelkontext und Hinweise zum Lernfortschritt
- **Vorlagenorganisation**: Beispiele und Vorlagen den passenden Lernkapiteln zugeordnet
- **Ressourcenintegration**: Spickzettel, FAQs und Lernhilfen mit den relevanten Kapiteln verknüpft
- **Workshop-Integration**: Praktische Übungen mehreren Lernzielen der Kapitel zugeordnet

#### Geändert
- **Lernfortschritt**: Von linearer Dokumentation zu flexiblem, kapitelbasiertem Lernen gewechselt
- **Platzierung der Konfigurationsanleitung**: Konfigurationsanleitung als Kapitel 3 neu positioniert, um den Lernfluss zu verbessern
- **Integration von KI-Inhalten**: KI-spezifische Inhalte besser in den gesamten Lernpfad integriert
- **Produktionsinhalte**: Erweiterte Muster in Kapitel 8 für Lernende mit Fokus auf Unternehmen zusammengeführt

#### Verbessert
- **Benutzererlebnis**: Klare Navigationspfade und Kapitel-Fortschrittsanzeigen
- **Barrierefreiheit**: Einheitliche Navigationsmuster erleichtern die Navigation durch den Kurs
- **Professionelle Präsentation**: Kursstruktur nach Hochschulvorbild, geeignet für akademische und betriebliche Schulungen
- **Lerneffizienz**: Relevante Inhalte lassen sich dank verbesserter Organisation schneller finden

#### Technische Umsetzung
- **Navigationskopfzeilen**: Standardisierte Kapitelnavigation in mehr als 40 Dokumentationsdateien
- **Fußzeilennavigation**: Einheitliche Hinweise zum Lernfortschritt und Anzeigen zum Kapitelabschluss
- **Querverlinkungen**: Umfassendes internes Verlinkungssystem, das verwandte Konzepte miteinander verbindet
- **Kapitelzuordnung**: Vorlagen und Beispiele klar den Lernzielen zugeordnet

#### Erweiterung des Lernleitfadens
- **📚 Umfassende Lernziele**: Lernleitfaden an das 8-Kapitel-System angepasst
- **🎯 Kapitelbasierte Leistungsüberprüfung**: Jedes Kapitel enthält konkrete Lernziele und praktische Übungen
- **📋 Fortschrittsverfolgung**: Wöchentlicher Lernplan mit messbaren Ergebnissen und Checklisten zum Abschluss
- **❓ Prüfungsfragen**: Fragen zur Wissensüberprüfung für jedes Kapitel mit professionellen Lernergebnissen
- **🛠️ Praktische Übungen**: Praktische Aktivitäten mit realen Bereitstellungsszenarien und Fehlerbehebung
- **📊 Kompetenzentwicklung**: Klarer Fortschritt von grundlegenden Konzepten zu Unternehmensmustern mit Fokus auf die berufliche Entwicklung
- **🎓 Zertifizierungsrahmen**: Ergebnisse der beruflichen Weiterentwicklung und System zur Anerkennung durch die Community
- **⏱️ Zeitplanverwaltung**: Strukturierter 10-wöchiger Lernplan mit Überprüfung von Meilensteinen

### [v3.1.0] - 2025-09-17

#### Verbesserte KI-Lösungen mit mehreren Agents
**Diese Version verbessert die Retail-Lösung mit mehreren Agents durch aussagekräftigere Agent-Namen und eine erweiterte Dokumentation.**

#### Geändert
- **Terminologie für mehrere Agents**: „Cora agent“ wurde in der gesamten Retail-Lösung mit mehreren Agents durch „Customer agent“ ersetzt, um das Verständnis zu erleichtern
- **Agent-Architektur**: Die gesamte Dokumentation, ARM-Vorlagen und Codebeispiele wurden aktualisiert und verwenden nun einheitlich die Bezeichnung „Customer agent“
- **Konfigurationsbeispiele**: Agent-Konfigurationsmuster mit aktualisierten Namenskonventionen modernisiert
- **Einheitlichkeit der Dokumentation**: Sichergestellt, dass alle Verweise professionelle, aussagekräftige Agent-Namen verwenden

#### Erweitert
- **ARM-Vorlagenpaket**: retail-multiagent-arm-template mit Verweisen auf Customer agent aktualisiert
- **Architekturdiagramme**: Mermaid-Diagramme mit aktualisierten Agent-Namen überarbeitet
- **Codebeispiele**: Python-Klassen und Implementierungsbeispiele verwenden jetzt die Bezeichnung CustomerAgent
- **Umgebungsvariablen**: Alle Bereitstellungsskripte aktualisiert, sodass sie die Konventionen CUSTOMER_AGENT_NAME verwenden

#### Verbessert
- **Entwicklererfahrung**: Klarere Agent-Rollen und -Verantwortlichkeiten in der Dokumentation
- **Produktionsreife**: Bessere Übereinstimmung mit Namenskonventionen für Unternehmen
- **Lernmaterialien**: Intuitivere Agent-Namen für Lernzwecke
- **Benutzerfreundlichkeit der Vorlagen**: Vereinfachtes Verständnis der Agent-Funktionen und Bereitstellungsmuster

#### Technische Details
- Mermaid-Architekturdiagramme mit Verweisen auf CustomerAgent aktualisiert
- CoraAgent-Klassennamen in Python-Beispielen durch CustomerAgent ersetzt
- ARM-Vorlagen-JSON-Konfigurationen so geändert, dass sie den Agent-Typ „customer“ verwenden
- Umgebungsvariablen von CORA_AGENT_* auf CUSTOMER_AGENT_* Muster aktualisiert
- Alle Bereitstellungsbefehle und Containerkonfigurationen überarbeitet

### [v3.0.0] - 2025-09-12

#### Wichtige Änderungen – Fokus auf KI-Entwickler und Integration von Microsoft Foundry
**Diese Version macht das Repository zu einer umfassenden, auf KI ausgerichteten Lernressource mit Microsoft-Foundry-Integration.**

#### Hinzugefügt
- **🤖 KI-zentrierter Lernpfad**: Vollständige Umstrukturierung mit Vorrang für KI-Entwickler und -Ingenieure
- **Integrationsleitfaden für Microsoft Foundry**: Umfassende Dokumentation zum Verbinden von AZD mit Microsoft-Foundry-Diensten
- **Muster für die Bereitstellung von KI-Modellen**: Detaillierter Leitfaden zu Modellauswahl, Konfiguration und Strategien für die Bereitstellung in der Produktion
- **KI-Workshop-Lab**: Praktischer 2–3-stündiger Workshop zur Umwandlung von KI-Anwendungen in mit AZD bereitstellbare Lösungen
- **Bewährte Verfahren für KI in der Produktion**: Unternehmenstaugliche Muster zur Skalierung, Überwachung und Absicherung von KI-Workloads
- **KI-spezifischer Leitfaden zur Fehlerbehebung**: Umfassende Fehlerbehebung für Microsoft Foundry Models, Cognitive Services und Probleme bei der KI-Bereitstellung
- **KI-Vorlagengalerie**: Ausgewählte Sammlung von Microsoft-Foundry-Vorlagen mit Komplexitätsbewertungen
- **Workshop-Materialien**: Vollständiger Workshop-Aufbau mit praktischen Übungen und Referenzmaterialien

#### Erweitert
- **README-Struktur**: Auf KI-Entwickler ausgerichtet, mit Daten zu 45 % Community-Interesse aus dem Microsoft-Foundry-Discord
- **Lernpfade**: Eigener Lernpfad für KI-Entwickler neben den traditionellen Pfaden für Studierende und DevOps-Ingenieure
- **Vorlagenempfehlungen**: Ausgewählte KI-Vorlagen, darunter azure-search-openai-demo, contoso-chat und openai-chat-app-quickstart
- **Community-Integration**: Verbesserte Discord-Unterstützung durch die Community mit KI-spezifischen Kanälen und Diskussionen

#### Fokus auf Sicherheit und Produktion
- **Muster für verwaltete Identitäten**: KI-spezifische Authentifizierungs- und Sicherheitskonfigurationen
- **Kostenoptimierung**: Erfassung der Token-Nutzung und Budgetkontrollen für KI-Workloads
- **Bereitstellung in mehreren Regionen**: Strategien für die globale Bereitstellung von KI-Anwendungen
- **Leistungsüberwachung**: KI-spezifische Metriken und Integration von Application Insights

#### Dokumentationsqualität
- **Linearer Kursaufbau**: Logischer Lernfortschritt von den Grundlagen bis zu fortgeschrittenen Mustern für die KI-Bereitstellung
- **Validierte URLs**: Alle externen Repository-Links wurden überprüft und sind erreichbar
- **Vollständige Referenz**: Alle internen Dokumentationslinks wurden validiert und funktionieren
- **Produktionsbereit**: Bereitstellungsmuster für Unternehmen mit Beispielen aus der Praxis

### [v2.0.0] - 2025-09-09

#### Wichtige Änderungen – Neustrukturierung des Repositorys und professionelle Überarbeitung
**Diese Version stellt eine umfassende Überarbeitung der Repository-Struktur und der Präsentation der Inhalte dar.**

#### Hinzugefügt
- **Strukturiertes Lernkonzept**: Alle Dokumentationsseiten enthalten jetzt Abschnitte zu Einführung, Lernzielen und Lernergebnissen
- **Navigationssystem**: Hinzugefügt: Links zur vorherigen/und nächsten Lektion in der gesamten Dokumentation für einen angeleiteten Lernfortschritt
- **Lernleitfaden**: Umfassender study-guide.md mit Lernzielen, praktischen Übungen und Prüfungsunterlagen
- **Professionelle Präsentation**: Alle Emoji-Symbole für bessere Barrierefreiheit und ein professionelleres Erscheinungsbild entfernt
- **Verbesserte Inhaltsstruktur**: Organisation und Ablauf der Lernmaterialien verbessert

#### Geändert
- **Dokumentationsformat**: Die gesamte Dokumentation mit einer einheitlichen, lernorientierten Struktur standardisiert
- **Navigationsfluss**: Logischen Lernfortschritt durch alle Lernmaterialien eingeführt
- **Präsentation der Inhalte**: Dekorative Elemente zugunsten einer klaren, professionellen Formatierung entfernt
- **Linkstruktur**: Alle internen Links zur Unterstützung des neuen Navigationssystems aktualisiert

#### Verbessert
- **Barrierefreiheit**: Abhängigkeiten von Emojis für bessere Kompatibilität mit Screenreadern entfernt
- **Professionelles Erscheinungsbild**: Klare Präsentation im akademischen Stil, geeignet für das Lernen in Unternehmen
- **Lernerfahrung**: Strukturierter Ansatz mit klaren Zielen und Ergebnissen für jede Lektion
- **Inhaltsorganisation**: Besserer logischer Ablauf und stärkere Verknüpfung verwandter Themen

### [v1.0.0] - 2025-09-09

#### Erstveröffentlichung – Umfassendes AZD-Lernrepository

#### Hinzugefügt
- **Kernstruktur der Dokumentation**
  - Vollständige Reihe von Anleitungen für den Einstieg
  - Umfassende Dokumentation zur Bereitstellung und Bereitstellungsvorbereitung
  - Ausführliche Ressourcen zur Fehlerbehebung und Debugging-Anleitungen
  - Tools und Verfahren zur Validierung vor der Bereitstellung

- **Einstiegsmodul**
  - AZD-Grundlagen: Kernkonzepte und Terminologie
  - Installationsanleitung: plattformspezifische Einrichtungsanweisungen
  - Konfigurationsanleitung: Umgebungseinrichtung und Authentifizierung
  - Tutorial zum ersten Projekt: schrittweises praktisches Lernen

- **Modul zu Bereitstellung und Bereitstellungsvorbereitung**
  - Bereitstellungsleitfaden: vollständige Dokumentation des Ablaufs
  - Anleitung zur Bereitstellungsvorbereitung: Infrastructure as Code mit Bicep
  - Bewährte Verfahren für Bereitstellungen in der Produktion
  - Architekturmuster für mehrere Dienste

- **Modul zur Validierung vor der Bereitstellung**
  - Kapazitätsplanung: Validierung der Verfügbarkeit von Azure-Ressourcen
  - SKU-Auswahl: umfassender Leitfaden zu Dienstebenen
  - Vorabprüfungen: automatisierte Validierungsskripte (PowerShell und Bash)
  - Tools zur Kostenschätzung und Budgetplanung

- **Modul zur Fehlerbehebung**
  - Häufige Probleme: oft auftretende Probleme und ihre Lösungen
  - Debugging-Leitfaden: systematische Methoden zur Fehlerbehebung
  - Fortgeschrittene Diagnosetechniken und -tools
  - Leistungsüberwachung und -optimierung

- **Ressourcen und Referenzen**
  - Befehls-Spickzettel: Schnellreferenz für wichtige Befehle
  - Glossar: umfassende Definitionen von Begriffen und Abkürzungen
  - FAQ: ausführliche Antworten auf häufig gestellte Fragen
  - Links zu externen Ressourcen und Community-Angebote

- **Beispiele und Vorlagen**
  - Beispiel für eine einfache Webanwendung
  - Vorlage zur Bereitstellung einer statischen Website
  - Konfiguration einer Containeranwendung
  - Muster zur Datenbankintegration
  - Architekturbeispiele für Microservices
  - Implementierungen serverloser Funktionen

#### Funktionen
- **Unterstützung mehrerer Plattformen**: Installations- und Konfigurationsanleitungen für Windows, macOS und Linux
- **Verschiedene Kenntnisstufen**: Inhalte für alle – von Studierenden bis zu professionellen Entwicklern
- **Praxisorientierung**: Praktische Beispiele und realistische Szenarien
- **Umfassende Abdeckung**: Von grundlegenden Konzepten bis zu fortgeschrittenen Unternehmensmustern
- **Sicherheitsorientierter Ansatz**: Bewährte Sicherheitsverfahren sind durchgehend integriert
- **Kostenoptimierung**: Anleitungen zu kosteneffizienten Bereitstellungen und Ressourcenverwaltung

#### Dokumentationsqualität
- **Ausführliche Codebeispiele**: Praktische, getestete Codebeispiele
- **Schritt-für-Schritt-Anleitungen**: Klare, umsetzbare Anweisungen
- **Umfassende Fehlerbehandlung**: Fehlerbehebung bei häufigen Problemen
- **Integration bewährter Verfahren**: Branchenstandards und Empfehlungen
- **Versionskompatibilität**: Auf dem neuesten Stand der Azure-Dienste und azd-Funktionen

## Geplante zukünftige Erweiterungen

### Version 3.1.0 (Geplant)
#### Erweiterung der KI-Plattform
- **Unterstützung mehrerer Modelle**: Integrationsmuster für Hugging Face, Azure Machine Learning und benutzerdefinierte Modelle
- **KI-Agent-Frameworks**: Vorlagen für LangChain-, Semantic-Kernel- und AutoGen-Bereitstellungen
- **Fortgeschrittene RAG-Muster**: Vektordatenbankoptionen über Azure AI Search hinaus (Pinecone, Weaviate usw.)
- **KI-Beobachtbarkeit**: Verbesserte Überwachung der Modellleistung, Token-Nutzung und Antwortqualität

#### Entwicklererfahrung
- **VS-Code-Erweiterung**: Integrierte Entwicklungsumgebung für AZD und Microsoft Foundry
- **GitHub-Copilot-Integration**: KI-gestützte Generierung von AZD-Vorlagen
- **Interaktive Tutorials**: Praktische Programmierübungen mit automatisierter Validierung für KI-Szenarien
- **Videoinhalte**: Ergänzende Video-Tutorials für visuell Lernende mit Schwerpunkt auf KI-Bereitstellungen

### Version 4.0.0 (Geplant)
#### KI-Muster für Unternehmen
- **Governance-Framework**: Governance, Compliance und Prüfpfade für KI-Modelle
- **Mandantenfähige KI**: Muster für die Bereitstellung von Diensten für mehrere Kunden mit voneinander isolierten KI-Diensten
- **Bereitstellung von Edge-KI**: Integration mit Azure IoT Edge und Containerinstanzen
- **KI in Hybrid Clouds**: Multi-Cloud- und Hybridbereitstellungsmuster für KI-Workloads

#### Erweiterte Funktionen
- **Automatisierung von KI-Pipelines**: MLOps-Integration mit Azure-Machine-Learning-Pipelines
- **Erweiterte Sicherheit**: Zero-Trust-Muster, private Endpunkte und erweiterter Bedrohungsschutz
- **Leistungsoptimierung**: Erweiterte Optimierungs- und Skalierungsstrategien für KI-Anwendungen mit hohem Durchsatz
- **Globale Verteilung**: Muster für die Inhaltsbereitstellung und Edge-Caching für KI-Anwendungen

### Version 3.0.0 (Geplant) – Durch die aktuelle Version überholt
#### Vorgeschlagene Ergänzungen – jetzt in v3.0.0 implementiert
- ✅ **KI-orientierte Inhalte**: Umfassende Microsoft-Foundry-Integration (Abgeschlossen)
- ✅ **Interaktive Tutorials**: Praktisches KI-Workshop-Lab (Abgeschlossen)
- ✅ **Erweitertes Sicherheitsmodul**: KI-spezifische Sicherheitsmuster (Abgeschlossen)
- ✅ **Leistungsoptimierung**: Strategien zur Optimierung von KI-Workloads (Abgeschlossen)

### Version 2.1.0 (Geplant) - Teilweise in v3.0.0 implementiert
#### Kleinere Verbesserungen – einige in der aktuellen Version abgeschlossen
- ✅ **Zusätzliche Beispiele**: KI-orientierte Bereitstellungsszenarien (Abgeschlossen)
- ✅ **Erweiterte FAQ**: KI-spezifische Fragen und Fehlerbehebung (Abgeschlossen)
- **Tool-Integration**: Verbesserte Anleitungen zur Integration in IDEs und Editoren
- ✅ **Erweiterung der Überwachung**: KI-spezifische Überwachungs- und Warnmuster (Abgeschlossen)

#### Für eine zukünftige Version weiterhin geplant
- **Mobilfreundliche Dokumentation**: Responsives Design für mobiles Lernen
- **Offlinezugriff**: Herunterladbare Dokumentationspakete
- **Verbesserte IDE-Integration**: VS Code-Erweiterung für AZD- und KI-Workflows
- **Community-Dashboard**: Community-Kennzahlen und Beitragsverfolgung in Echtzeit

## Zum Änderungsprotokoll beitragen

### Änderungen melden
Wenn Sie zu diesem Repository beitragen, stellen Sie bitte sicher, dass Einträge im Änderungsprotokoll Folgendes enthalten:

1. **Versionsnummer**: Gemäß semantischer Versionierung (major.minor.patch)
2. **Datum**: Veröffentlichungs- oder Aktualisierungsdatum im Format YYYY-MM-DD
3. **Kategorie**: Hinzugefügt, geändert, veraltet, entfernt, behoben, Sicherheit
4. **Klare Beschreibung**: Prägnante Beschreibung der vorgenommenen Änderung
5. **Auswirkungsbewertung**: Wie sich Änderungen auf bestehende Benutzer auswirken

### Änderungskategorien

#### Hinzugefügt
- Neue Funktionen, Dokumentationsabschnitte oder Möglichkeiten
- Neue Beispiele, Vorlagen oder Lernressourcen
- Zusätzliche Tools, Skripte oder Dienstprogramme

#### Geändert
- Änderungen an bestehenden Funktionen oder an der Dokumentation
- Aktualisierungen zur Verbesserung von Verständlichkeit oder Genauigkeit
- Umstrukturierung von Inhalten oder deren Organisation

#### Veraltet
- Funktionen oder Ansätze, die schrittweise eingestellt werden
- Dokumentationsabschnitte, deren Entfernung geplant ist
- Methoden, für die bessere Alternativen verfügbar sind

#### Entfernt
- Funktionen, Dokumentation oder Beispiele, die nicht mehr relevant sind
- Veraltete Informationen oder nicht mehr empfohlene Ansätze
- Redundante oder zusammengeführte Inhalte

#### Behoben
- Korrekturen von Fehlern in der Dokumentation oder im Code
- Behebung gemeldeter Probleme oder Fehler
- Verbesserungen der Genauigkeit oder Funktionalität

#### Sicherheit
- Sicherheitsbezogene Verbesserungen oder Korrekturen
- Aktualisierungen bewährter Sicherheitspraktiken
- Behebung von Sicherheitslücken

### Richtlinien zur semantischen Versionierung

#### Hauptversion (X.0.0)
- Inkompatible Änderungen, die eine Aktion seitens der Benutzer erfordern
- Umfassende Umstrukturierung von Inhalten oder deren Organisation
- Änderungen, die den grundlegenden Ansatz oder die Methodik verändern

#### Nebenversion (X.Y.0)
- Neue Funktionen oder Ergänzungen von Inhalten
- Verbesserungen, die die Abwärtskompatibilität wahren
- Zusätzliche Beispiele, Tools oder Ressourcen

#### Patch-Version (X.Y.Z)
- Fehlerbehebungen und Korrekturen
- Kleinere Verbesserungen bestehender Inhalte
- Klarstellungen und kleinere Erweiterungen

## Feedback und Vorschläge aus der Community

Wir freuen uns ausdrücklich über Feedback aus der Community, um diese Lernressource zu verbessern:

### So geben Sie Feedback
- **GitHub-Issues**: Probleme melden oder Verbesserungen vorschlagen (KI-spezifische Probleme sind willkommen)
- **Discord-Diskussionen**: Ideen teilen und sich mit der Microsoft Foundry-Community austauschen
- **Pull Requests**: Direkte Verbesserungen an Inhalten beitragen, insbesondere an KI-Vorlagen und -Anleitungen
- **Microsoft Foundry-Discord**: Beteiligen Sie sich im #Azure-Kanal für Diskussionen zu AZD und KI
- **Community-Foren**: An allgemeinen Diskussionen für Azure-Entwickler teilnehmen

### Feedbackkategorien
- **Genauigkeit von KI-Inhalten**: Korrekturen zu Informationen über die Integration und Bereitstellung von KI-Diensten
- **Lernerfahrung**: Vorschläge zur Verbesserung des Lernablaufs für KI-Entwickler
- **Fehlende KI-Inhalte**: Anfragen zu zusätzlichen KI-Vorlagen, Mustern oder Beispielen
- **Barrierefreiheit**: Verbesserungen für unterschiedliche Lernbedürfnisse
- **KI-Tool-Integration**: Vorschläge zur besseren Integration in KI-Entwicklungsworkflows
- **KI-Muster für den Produktionseinsatz**: Anfragen zu Mustern für die Bereitstellung von KI-Lösungen in Unternehmen

### Reaktionsverpflichtung
- **Reaktion auf Issues**: Innerhalb von 48 Stunden bei gemeldeten Problemen
- **Funktionsanfragen**: Bewertung innerhalb einer Woche
- **Beiträge aus der Community**: Prüfung innerhalb einer Woche
- **Sicherheitsprobleme**: Höchste Priorität mit beschleunigter Reaktion

## Wartungsplan

### Regelmäßige Aktualisierungen
- **Monatliche Überprüfungen**: Überprüfung der Inhaltsgenauigkeit und der Links
- **Vierteljährliche Aktualisierungen**: Wichtige Inhaltserweiterungen und Verbesserungen
- **Halbjährliche Überprüfungen**: Umfassende Umstrukturierung und Erweiterung
- **Jährliche Veröffentlichungen**: Aktualisierungen der Hauptversion mit wesentlichen Verbesserungen

### Überwachung und Qualitätssicherung
- **Automatisierte Tests**: Regelmäßige Überprüfung von Codebeispielen und Links
- **Integration von Community-Feedback**: Regelmäßige Berücksichtigung von Benutzervorschlägen
- **Technologieaktualisierungen**: Abstimmung auf die neuesten Azure-Dienste und azd-Versionen
- **Barrierefreiheitsprüfungen**: Regelmäßige Prüfung auf die Einhaltung inklusiver Designprinzipien

## Richtlinie zur Versionsunterstützung

### Unterstützung der aktuellen Version
- **Neueste Hauptversion**: Vollständige Unterstützung mit regelmäßigen Aktualisierungen
- **Vorherige Hauptversion**: Sicherheitsaktualisierungen und kritische Fehlerbehebungen für 12 Monate
- **Ältere Versionen**: Nur Community-Unterstützung, keine offiziellen Aktualisierungen

### Migrationsanleitung
Bei der Veröffentlichung neuer Hauptversionen stellen wir Folgendes bereit:
- **Migrationsleitfäden**: Schrittweise Anleitungen für den Umstieg
- **Hinweise zur Kompatibilität**: Details zu inkompatiblen Änderungen
- **Tool-Unterstützung**: Skripte oder Dienstprogramme zur Unterstützung der Migration
- **Community-Unterstützung**: Dedizierte Foren für Fragen zur Migration

---

**Navigation**
- **Vorherige Lektion**: [Lernleitfaden](resources/study-guide.md)
- **Nächste Lektion**: Zurück zu [Haupt-README](README.md)

**Auf dem Laufenden bleiben**: Beobachten Sie dieses Repository, um Benachrichtigungen über neue Versionen und wichtige Aktualisierungen der Lernmaterialien zu erhalten.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->