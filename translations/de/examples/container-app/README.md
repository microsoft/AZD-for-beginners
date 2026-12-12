# Beispiele für das Bereitstellen von Container-Apps mit AZD

Dieses Verzeichnis enthält zwei Lernbeispiele mit Quellcode, Dockerfiles,
Bicep-Infrastruktur und `azure.yaml`. Keines davon ist produktionsreif.

## Wähle ein Beispiel aus

| Beispiel | Was implementiert wird | Voraussetzung |
|---|---|---|
| [Einfache Flask-API](../../../../examples/container-app/simple-flask-api) | Einzelne Python-CRUD-API, Items im Speicher, Gesundheitsprüfungen, HTTP-Skalierung | Grundlegende CLI- und HTTP-Kenntnisse |
| [Zwei-Service Microservices](../../../../examples/container-app/microservices) | Node.js-Gateway, interner schreibgeschützter Python-Produktservice, Telemetrie und Skalierung | Zuerst das Einzel-Servicemuster abschließen |

Plane 30–60 Minuten inklusive Einrichtung und Überprüfung ein. Die Azure-Bereitstellungszeiten variieren.

## Voraussetzungen

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) für Verifizierungsbefehle
- Docker mit laufendem Daemon zum Bauen dieser Container-Images
- Ein Azure-Abonnement mit Berechtigungen zur Ressourcenerstellung und ausreichendem regionalem Kontingent
- Bash für die Shell-Beispiele oder äquivalente PowerShell-Befehle

```bash
azd version
az version
docker info
azd auth login
az login
```

Die beiden Tools haben getrennte Anmeldesitzungen. Verwenden Sie ein aktuelles stabiles azd; die aktuelle
zum Zeitpunkt der Überprüfung validierte Version (2026-12-10) ist 1.40.1. Ältere Angaben zur Mindestversion sind keine
Kompatibilitätsgarantie.

## Schnellstart

Vom Root-Verzeichnis des Repositories:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Erwartet: HTTP 200 mit `"status": "healthy"`. Befolgen Sie die README des Beispiels, um ein Element zu erstellen,
lesen, aktualisieren und löschen sowie die Protokolle zu überprüfen.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

Die erste Bereitstellung verwendet ein öffentliches hello-world-Image auf Port 80. Service-spezifische
Bicep-Parameterdateien ermöglichen es `azd deploy`, es mit dem gebauten Anwendungs-Image
und dem richtigen App-Port/Prüfungen (8000 für Flask/Produkt, 8080 für das Gateway) zu ersetzen.
Bewahren Sie diese Dateien mit ihren `azure.yaml` `module` Einstellungen auf.

## Konfiguration: Was ändert was

`azure.yaml` wählt Quellverzeichnisse, Programmiersprachen, Hosts und Bereitstellungsmodule aus.
Container-CPU/Memory, Ingress, Prüfungen, Replikazahlen und Skalierungsregeln werden
in **Bicep** definiert, nicht über beliebige `resources`, `scale` oder `regions` Service-Eigenschaften.

`azd env set SOME_VALUE ...` speichert einen Wert lokal. Es wird nur dann eine bereitgestellte
Ressource geändert, wenn ein Parameter, eine Umgebungszuordnung oder ein Hook diesen Wert explizit verwendet.
Diese Beispiele verwenden keine `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE` oder benutzerdefinierte Canary-Einstellungen aus azd-Umgebungswerten.
Bearbeiten Sie die entsprechenden Bicep-Dateien und führen `azd up` aus, um neu bereitzustellen und zu deployen.

Legen Sie keinen Anwendungscode unter `infra/` ab. `project` muss auf das Quellverzeichnis
zeigen, das das Dockerfile und die Abhängigkeitsmanifestdatei enthält.

## Überwachung und Kosten

- `azd monitor --logs` öffnet eine Portalansicht; es ist kein Terminal-Logstream.
  Verwenden Sie `az containerapp logs show --follow` mit dem tatsächlichen Ressourcennamen.
- Die einfache API schreibt stdout-Logs, die über Container Apps/Log Analytics.
  Die bereitgestellte Application-Insights-Ressource wird nicht automatisch instrumentiert.
- Das Microservices-Gateway verwendet das Application-Insights-SDK für Node.js; der Python
  Dienst verwendet die unterstützte Microsoft-OpenTelemetry-Distribution für Flask-Anfragen,
  unterstützte Abhängigkeiten und Anwendungsprotokolle, wenn seine Verbindungszeichenfolge festgelegt ist.
- Scale-to-zero kann die Compute-Kosten senken, aber Registry- und Log-Ingestion/Speicher
  können weiterhin Kosten verursachen. Die Microservices-Standardeinstellungen lassen Replikate weiterlaufen.
  Schätzen Sie Ihre Region und Nutzung im
  [Azure-Preisrechner](https://azure.microsoft.com/pricing/calculator/).

## Erweiterte Muster — nicht implementierte Beispiele

Dies sind Designrichtlinien, keine zusätzlichen lokalen Projekte oder Copy-and-Run-Snippets:

- **Persistente Daten und Authentifizierung:** Ersetzen Sie In-Memory-Speicher und fügen Sie
  Microsoft Entra ID-Authentifizierung/Autorisation vor der Produktion hinzu.
- **Blue-Green/Canary:** Verwenden Sie den Mehr-Revisionen-Modus von Container Apps, Revisions-
  Labels, Verkehrsanteile, Gesundheitsprüfungen und Rückrollverfahren.
  Es gibt keine `deploymentStrategy: canary` azd-Konfiguration in diesen Beispielen.
  Siehe [Revision Management](https://learn.microsoft.com/azure/container-apps/revisions).
- **Mehrregionen:** Erstellen Sie separate Umgebungen und Apps in Bicep und entwerfen Sie
  globales Routing und Datenkonsistenz. Eine Dienst-`regions`-Liste ist kein azd-
  Bereitstellungsmechanismus.
- **Queue-Worker:** Fügen Sie Quellcode für Worker, Abhängigkeiten, Warteschlangenressourcen, eine verwaltete
  Identität mit Datenebenen-Rollen und eine authentifizierte Skalierungsregel hinzu. Kopieren Sie keinen
  leeren `src/worker`-Pfad und erwarten Sie ein ausführbares Projekt.
- **Dapr:** Bereitstellen von Komponenten, Konfigurieren des Sidecars, Installieren des passenden SDKs
  und Implementieren von State/Pub-Sub-Fehlerbehandlung.
- **Geheimnisse:** Verwenden Sie nach Möglichkeit verwaltete Identitäten und Rollenzuweisungen. Nur
  das Erstellen eines Key Vaults gewährt Anwendungen keinen Zugriff oder lädt Geheimnisse.

## Versionen und lokale Regressionstests

Die Images verwenden Node.js 26 LTS und Python 3.15. Microsoft OpenTelemetry 1.6.0
spezifiziert `Python >=3.10` ohne obere Versionsgrenze; seine PyPI-Klassifizierer führen derzeit
Versionen bis einschließlich 3.14 auf, was 3.15 nicht ausdrücklich ausschließt.
Die Abhängigkeiten sind auf stabile Versionen festgelegt, die am 2026-12-10 überprüft wurden.

• **Python-APIs**: Flask 3.1.3, Werkzeug 3.1.9 und Gunicorn 27.0.1.
• **Gateway**: Express 5.3.0, Axios 1.22.0 und Application Insights 3.17.1.
  `npm ci` verwendet die eingecheckte, auf Integrität geprüfte Lockdatei.
  Kompatibilitätsüberschreibungen erhalten den Exporter `1.0.0-beta.47` und die OpenTelemetry-API
  `1.9.1` für den OpenTelemetry-2.x-Abhängigkeitsgraphen des SDK; der Exporter `beta.48` zieht einen
  inkompatiblen 3.x-Abhängigkeitsgraphen ein. Der echte Regressionstest mit aktiviertem SDK schützt diese Grenze.
• **Python-Telemetrie**: `microsoft-opentelemetry` 1.6.0 ersetzt das eingestellte
  `opencensus-ext-azure`. Seine stabile Distribution enthält vorgelagerte Vorabversionen von
  OpenTelemetry-Instrumentierungen/Exportern; dies ist die Abhängigkeitsmenge des unterstützten Pakets und keine Behauptung, dass jedes transitive Paket allgemein verfügbar ist.
  Abhängigkeiten, nicht die Behauptung, dass jedes transitive Paket allgemein verfügbar ist.
• **Image-Pulls**: jede App hat eine eigene vom Benutzer zugewiesene verwaltete Identität mit
  auf die Registry beschränkten `AcrPull`; Registry-Administratorkennwörter sind deaktiviert. Der bereitstellende
  Principal benötigt sowohl die Berechtigung zum Erstellen von Rollenzuweisungen als auch die zum Erstellen von Ressourcen.
  `LegacyRegistryPermissions` wählt explizit den RBAC-Modus von ACR für `AcrPull`;
  für den Wechsel zu ABAC sind andere Repository-Rollen erforderlich.

Befolgen Sie zuerst die Quelltest-Befehle jedes Beispiels. Führen Sie dann vom Repository-Stammverzeichnis aus
die gemeinsamen HTTP-Smoke-Tests gegen **ausschließlich Ihre lokalen Container**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

Veröffentlichen Sie Produktport 8000 als Host-Port 8001 für direkte Produktprüfungen.
Nicht gesetzte URLs überspringen dieses Beispiel. Stoppen Sie nur Ihren Produktcontainer und testen Sie dann den Fehler-
behandlung mit `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
und demselben unittest-Befehl (lassen `PRODUCT_URL` nicht gesetzt). Starten Sie ihn anschließend neu.
Die Tests decken echte CRUD-Vorgänge, schreibgeschützte Produkte, Gateway-Weiterleitung und bereinigte
503-Fehler ab. Azure-Operationen oder Zugangsdaten sind nicht erforderlich.

Offizielle Referenzen: [Python-Lebenszyklus](https://devguide.python.org/versions/),
[Node.js-Versionen](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Microsoft OpenTelemetry 1.6.0 API- und Laufzeitunterstützung](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[Upstream-Veröffentlichungsverlauf](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
und [Onboarding-Empfehlung von Microsoft](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Docker-Builds verwenden standardmäßig das öffentliche PyPI/npm. Wenn Ihre Umgebung einen genehmigten
anonymen Spiegelserver verwenden, übergeben Sie `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` oder
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`. Geben Sie niemals Zugangsdaten in Build-
Argumente, Sperrdateien, `.env` Dateien oder eingecheckten Quellcode. Erstellen Sie das npm-Lockfile neu
mit `npm install --package-lock-only --omit-lockfile-registry-resolved` damit
URLs von Konten für umgebungsspezifische Paketquellen/werden nicht gespeichert; Integritätshashes bleiben erhalten.

Die Bicep-Vorlagen verwenden stabile APIs:
[Container Apps/Umgebungen 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
und [Ressourcengruppen 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
Eine lokale Kompilierung beweist nicht, dass die Bereitstellung erfolgreich ist; ältere Bicep-Typenpakete können
warnen, dass das neueste Registry-Schema nicht verfügbar ist.

### Validierungssnapshot — 2026-12-10

Das Gateway-Image wurde erfolgreich auf der lokalen ARM64-Docker-Engine erstellt
(Node.js 26.15.0). Beide Python-Images wurden neu erstellt und getestet mit
`--platform linux/amd64`, wobei Python 3.15.3 ausgeführt wird. Alle Images laufen als UID 1000. Ein genehmigter anonymer
Paketspiegel wurde verwendet, weil die TLS-Handshakes mit dem öffentlichen Package-CDN in der
Testumgebung fehlschlugen; es wurden keine Zertifikatsprüfungen deaktiviert und keine Versionen herabgestuft.
`azd` legt Image-Builds für Container Apps standardmäßig auf AMD64 fest; lokale Image-Tests sind kein
Ersatz für die Validierung der Bereitstellung und der Telemetrieaufnahme in Azure.

• **Quelltests**: Flask 5/5, Produkt 6/6, Gateway 8/8 bestanden, einschließlich eines echten
  fünfsekündigen Timeouts auf jeder Gateway-Produkt-Route. Beide Python-Images bestanden
  `python -m pip check`; Gateway `npm ls --omit=dev` meldete keine Probleme.
• **HTTP-Rauchtests**: Alle drei Testsuiten bestanden mit den erstellten Containern auf
  dynamisch zugewiesenen Loopback-Ports. Das Stoppen ausschließlich des Produkt-Containers
  führte zu bereinigten 503-Antworten des Gateways; nach dem Neustart gab es wieder 200-Antworten.
  Die Stop-/Neustart-Durchläufe ließen die beiden nicht betroffenen Testsuiten absichtlich aus.
  Diese vollständigen Stack-Prüfungen verwendeten zunächst Python 3.14; nach dem Update auf 3.15.3
  bestanden beide Python-Images erneut ihre Quelltests und Abhängigkeitsprüfungen sowie die echten
  Gunicorn-HTTP-CRUD-/Nur-Lese-Prüfungen auf AMD64.
• **Telemetrie-Start**: der Konsolenexporter der installierten Microsoft-Distribution
  gab offline einen echten Flask-Request-Span aus. Azure-Export und -Ingestion wurden
  nicht getestet. Nachfolgende Regressionstests mit aktivierter Telemetrie reproduzierten fehlende
  SERVER-Spans, bevor die Importreihenfolge des Frameworks korrigiert wurde. Auch Node benötigte eine saubere,
  kompatible OpenTelemetry-Abhängigkeitsstruktur: Die zuvor gemischten API-Versionen
  führten trotz bestandener reiner HTTP-Tests zu einem No-op-Provider. Die reparierte Lock-Datei
  wird ohne die vorherigen Warnungen zur Peer-Auflösung erstellt, und das echte SDK
  exportiert jetzt lokal erfasste Request-/und Dependency-Spans mit einer gemeinsamen Trace-ID.
• **Infrastruktur**: Diese nur lokal ausgeführten Befehle kompilierten beide Hauptvorlagen
  und ihre Servicemodule mit Bicep 0.48.1:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

Der Compiler gab eine Warnung `BCP081` für die Registry-API 2026-11-01 aus (Typen, die in
diesem lokalen Compilerpaket noch nicht vorhanden sind) und kündigte eine neuere Bicep-Version an; keine globalen Tools wurden
aktualisiert. `git diff --check -- examples/container-app` bestanden. Der
Offline-Linkprüfer des Repositorys prüfte alle drei bearbeiteten READMEs: 15 lokale Links, null
Fehler (in einem Wegwerfcontainer ausgeführt, da dem Host Markdown).
Keine
Vorgänge mit Azure-Ressourcen, Cloudbereitstellungen, Imageveröffentlichungen oder Live-Telemetrieprüfungen
wurden für diese Beispiele durchgeführt. Bereitstellung/Deployment und Azure-RBAC-Propagation
bleiben separate Integrationstests.

## Aufräumen

Vom Verzeichnis des Beispiels aus:

```bash
azd down
```

Überprüfen Sie die Löschaufforderungen und bestätigen Sie, dass die dedizierte Ressourcengruppe entfernt wird.
Verwenden Sie diese Beispiele nicht als Produktionsbasis ohne zusätzliche Planung und Tests.

[Beispielindex](../README.md) · [Kursstartseite](../../README.md) ·
[Container Apps-Dokumentation](https://learn.microsoft.com/azure/container-apps/) ·
[Problem melden](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->