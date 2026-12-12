# Microservices mit zwei Diensten — Azure Container Apps

**Niveau:** Mittelstufe · **Dauer:** 45–60 Minuten einschließlich Einrichtung

Dieses Lernbeispiel implementiert ein **Node.js API Gateway** und einen **Python Product Service
(nur lesend)**. Quellcode, Dockerfiles, Bicep und azd-Konfiguration sind enthalten.
Es handelt sich nicht um ein produktionsgehärtetes System.

## Was Sie lernen werden

- Zwei Dienste unabhängig bereitstellen.
- Einen internen Backend-FQDN über HTTPS verwenden.
- Erfolgs-, Nicht-Gefunden- und Dienst-nicht-verfügbar-Antworten überprüfen.
- Telemetrie und unabhängige Skalierungsgrenzen verstehen.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

Der Produktkatalog enthält fünf feste Produkte im Speicher. Es gibt **keine POST-, 
PUT- oder DELETE-Handler**, keine Datenbank, Service Bus, Bestell-/Benutzer-/Benachrichtigungsdienst,
C#- oder Go-Code. Das sind Ideen für zukünftige Entwicklungen, keine beinhalteten Funktionen.
Das Gateway authentifiziert keine Benutzer; interner Ingress ersetzt keine
Anwendungsautorisierung.

## Voraussetzungen

Vervollständigen Sie die [einzelne Flask-API](../../../../../examples/container-app/simple-flask-api) zuerst.
Installieren Sie eine aktuelle stabile Version von azd ((am 2026-12-10 geprüfte Version: 1.40.1)), Azure CLI,
und Docker mit laufendem Daemon. Sie benötigen ein Azure-Abonnement sowie Berechtigungen für die Erstellung von Ressourcen
und die Zuweisung von Rollen sowie regionale Kontingente für Container Apps.

```bash
azd version
az version
docker info
azd auth login
az login
```

Verwenden Sie dasselbe Abonnement in beiden CLI-Tools. Befehle unten verwenden Bash.

## Bereitstellen und Überprüfen

Vom Repository-Stammverzeichnis:

```bash
cd examples/container-app/microservices
azd env new microservices-demo
azd up
GATEWAY_URL=$(azd env get-value API_GATEWAY_URL)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
GATEWAY_NAME=$(azd env get-value API_GATEWAY_NAME)
PRODUCT_NAME=$(azd env get-value PRODUCT_SERVICE_NAME)

curl --fail-with-body "${GATEWAY_URL}/health"
curl --fail-with-body "${GATEWAY_URL}/api/products"
curl --fail-with-body "${GATEWAY_URL}/api/products/1"
curl -i "${GATEWAY_URL}/api/products/999"
```

**Erfolg:** health 200; list 200 mit **fünf** Produkten; Produkt 1 ist ein Laptop
mit Preis 999,99 und Lagerbestand 50; unbekanntes Produkt gibt 404 zurück.
Beschreibungen sind in den Antworten enthalten; Zeitstempel variieren.

Die anfängliche Bereitstellung verwendet öffentliche Hello-World-Images auf Port 80, um nicht zu versuchen,
nicht vorhandene Images aus einem leeren Register zu ziehen. Dienstspezifische Bicep-Module
und Parameterdateien ersetzen sie durch gebaute Images und App-Ports/-Probes während
`azd deploy`. Die Hauptparameter bewahren veröffentlichte Image-Namen für spätere Bereitstellungen.

Für die Integration bleiben die Haupteingaben `environmentName`, `location`,
`apiGatewayImage`, und `productServiceImage`. Die Bildwerte sind gebunden an
`SERVICE_API_GATEWAY_IMAGE_NAME` und `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
Dienstparameter verwenden `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, und `PRODUCT_SERVICE_HOST` Ausgaben. Der Registry-Endpunkt
ist `AZURE_CONTAINER_REGISTRY_ENDPOINT`; der öffentliche Verifizierungsendpunkt ist
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` ist eine interne HTTPS-URL.
Es gibt keine neuen vom Benutzer bereitgestellten Anmeldedaten oder Bereitstellungsparameter.

## Dienste und Netzwerk

| Dienst | Exponierte Endpunkte | Standard-Ressourcen |
|---|---|---|
| Gateway | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 Replikate |
| Produkt | GET `/`, `/health`, `/products`, `/products/<id>` | 0,5 vCPU, 1 GiB, 1–10 Replikate |

Der Product-Ingress verfügt über `external: false` und `allowInsecure: false`. Bicep injiziert
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` in das Gateway. HTTP würde
umleiten; HTTPS entspricht dem konfigurierten Ingress. Ein kurzer DNS-Name muss mit dem
**tatsächlichen Container-App-Namen**, nicht dem logischen Dienstschlüssel `product-service`, übereinstimmen.
Versuchen Sie nicht, die interne URL direkt von Ihrem Laptop aus aufzurufen.

Das Gateway hat für Produktaufrufe ein Timeout von fünf Sekunden. Fehlende Produkt-IDs
werden als 404 weitergegeben; Transportfehler/andere Backend-Fehler geben 503 zurück. Das Gateway
`/health` prüft nur das Gateway, nicht die Verfügbarkeit des Backends.
Antworten geben keine Backend-Adressen oder Ausnahmedetails preis. Fehlerhaftes JSON
führt zu 400, ein zu großer JSON-Body führt zu 413, und unbekannte Routen geben JSON-404 zurück.

## Dateien und Konfiguration

```text
azure.yaml
infra/main.bicep
infra/main.parameters.json
infra/abbreviations.json
infra/core/container-apps-environment.bicep
infra/core/monitor.bicep
infra/app/api-gateway.bicep
infra/app/api-gateway.parameters.json
infra/app/product-service.bicep
infra/app/product-service.parameters.json
src/api-gateway/{app.js,app.test.js,telemetry.test.js,package.json,package-lock.json,Dockerfile}
src/product-service/{main.py,requirements.txt,Dockerfile}
```

Skalierung, CPU/Speicher, Ports und Probes werden in `infra/app/*.bicep` gesetzt. Ändern Sie diese
Dateien und führen `azd up` aus, um Infrastruktur anzuwenden und neu bereitzustellen. Es gibt keine
`GATEWAY_MAX_REPLICAS` Umgebungsvariable als Parameter in diesem Beispiel.

Für reine Codeänderungen:

```bash
azd deploy product-service
azd deploy api-gateway
```

Das Node-Image verwendet Node 26 LTS; das Python-Image verwendet Python 3.15, womit es die
Anforderung von Microsoft OpenTelemetry 1.6.0 `Python >=3.10` erfüllt. Beide werden als Nicht-Root-Benutzer ausgeführt und binden an
`0.0.0.0`. Ingress/Probes verwenden Port 8080 (Gateway) und 8000 (Produkt), jeweils.
Private Image-Pulls verwenden separate verwaltete Identitäten mit auf die Registry beschränkten `AcrPull`,
statt Registry-Administratorpasswörtern. Das Registry-Administratorkonto ist deaktiviert.

Für Regressionstests des Quellcodes verwenden Sie lokal Python 3.15 und Node.js 26.12.1 oder eine neuere Version aus der 26.x-Reihe:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

Erwartet: Sechs Produkttests und acht Node-Testergebnisse sind erfolgreich. Gateway-Tests
prüfen ein lokales Test-Backend, einschließlich Timeout, Verbindungsabbruch, Backend-500-Fehler,
404-Fehler, ungültiger IDs, fehlerhaftem JSON und übergroßen Eingaben. Sie benötigen keine Azure-
Anmeldedaten. Regressionstests für aktivierte Telemetrie prüfen außerdem die echten SDKs in frischen
Prozessen und erfassen Spans lokal, statt sie an Azure zu senden.
Siehe den [Versions- und HTTP-Testleitfaden](../README.md#versions-and-local-regression-checks)
für genaue stabile Releases, offizielle Quellen und die optionalen Build-Argumente für den Paketspiegel.

## Lokale Entwicklung mit Docker

Führen Sie es aus diesem Beispielverzeichnis aus. Verwenden Sie ein benutzerdefiniertes Netzwerk, **nicht `localhost`
von einem Container zum anderen zu erreichen**:

```bash
docker network create azd-microservices-demo
docker build -t local-product ./src/product-service
docker build -t local-gateway ./src/api-gateway
docker run -d --name azd-product --network azd-microservices-demo \
  -p 127.0.0.1:8001:8000 local-product
docker run -d --name azd-gateway --network azd-microservices-demo \
  -p 127.0.0.1:8080:8080 -e PRODUCT_SERVICE_URL=http://azd-product:8000 local-gateway
curl --fail-with-body http://localhost:8080/api/products
```

Erwartet: fünf Produkte. HTTP wird nur für dieses lokale Docker-Netzwerk verwendet.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## Überwachung

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` öffnet eine Portalansicht; Terminalprotokolle werden nicht gestreamt.
Das Node-SDK muss gestartet werden **bevor Express und Axios geladen werden**. Anwendung
Application Insights 3.17.1 unterstützt die getestete Node.js-26.15.0-Laufzeit (dessen Engine-Bereich für Node 26
ist `^26.12.1`). Die npm-Overrides halten den Exporter bewusst auf
`1.0.0-beta.47`, entsprechend der Abhängigkeit von Azure Monitor 1.21.0, und die OpenTelemetry-API
auf `1.9.1`, innerhalb des Peer-Bereichs von SDK 2.x. Der Exporter `beta.48` führt SDK-3.x-Abhängigkeiten ein
die Zulassung beider API-Generationen in diesem Abhängigkeitsgraphen führte zu
Registrierungsfehlern und einem No-op-Tracer-Provider.
Behalten Sie diese Kompatibilitätsbeschränkungen bei, bis ein SDK-Update die Regressionstests für aktivierte Telemetrie besteht.
Die Überschreibung der HTTP-Instrumentierung pinnt `@opentelemetry/instrumentation-http` auf
`0.222.0` zur Behebung von [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
Diese Version schwärzt bekannte sensible Abfrageparameter wie die einer signierten URL
zugehörigen Zugangsdaten aus eingehenden Request-Spans. Die Telemetrie-Regression prüft diese
Schwärzung und stellt sicher, dass nicht sensible Abfrageparameter erhalten bleiben.

Das Node-SDK erfasst Gateway-Anfragen/Abhängigkeiten. Python verwendet die unterstützte
`microsoft-opentelemetry` Distro, nicht das eingestellte OpenCensus. Bevor Flask erstellt wird,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
konfiguriert automatische Flask-Request-Instrumentierung, unterstützte Dependency-
Instrumentierung und Anwendungsprotokolle. Importiere `Flask` **erst nach** diesem Aufruf: Der
Instrumentor ersetzt `flask.Flask`, sodass ein früherer `from flask import Flask`
Import eine nicht instrumentierte Klasse beibehält, selbst wenn Protokollierung und HTTP-Abhängigkeiten funktionieren.
Die Distro liest
`APPLICATIONINSIGHTS_CONNECTION_STRING` aus der Umgebung, die von Bicep als ein
Container-Apps-Geheimnis injiziert wird. Kein Telemetrie-Exporter wird gestartet, wenn dieser Wert
fehlt, sodass lokale Tests offline funktionieren. Die Node- und Python-Instrumentierung sollte
den standardmäßigen Trace-Kontext weitergeben; die Azure-Erfassung und dienstübergreifende Korrelation
müssen weiterhin bei der Bereitstellung überprüft werden.

Eingehende HTTP-SERVER-Spans sollten befüllen `requests`; ausgehende HTTP-CLIENT
Spans befüllen `dependencies`. Python `logger.info` Nachrichten befüllen `traces`,
nicht `requests`, selbst wenn ihr Text „Request“ lautet. Gateway `console.log`
Nachrichten bleiben stdout-Protokolle; die Konsolentelemetrie ist nicht aktiviert. Sampling und
Verzögerungen bei der Ingestion bedeuten, dass diese Tabellen nicht unbedingt gleich viele Zeilen enthalten.
Eine nicht gesetzte Laufzeitvariable `OTEL_SERVICE_NAME` erzeugt eine Ausweichrolle wie
`unknown_service:python3.15`; das allein bedeutet nicht, dass die Request-Nachverfolgung fehlerhaft ist.
Diese Laufzeitvariable wird derzeit weder durch Bicep injiziert noch aus azd env zugeordnet.

In Application Insights Logs, generieren Sie Anfragen und prüfen Sie:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Für Python-Anwendungsnachrichten:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

Berücksichtigen Sie Verzögerungen bei der Aufnahme und Sampling; erwarten Sie keine exakte Anfragenanzahl oder
garantierte Latenz. Es sind keine benutzerdefinierten Warnungen oder Dashboards konfiguriert.

## Praktische Übungen

### Übung 1: Katalog ändern

**Ausgangspunkt:** `src/product-service/main.py`.
**Ziel:** unabhängige Dienstbereitstellung überprüfen.
Ändern Sie den Lagerbestand des Laptops von 50 auf 49 in der festen `products`-Liste, führen Sie
`azd deploy product-service` aus, und fordern Sie dann `${GATEWAY_URL}/api/products/1` an.

**Erfolgskriterium / Lösung:** HTTP 200 mit `"stock":49`. Setzen Sie auf 50 zurück und stellen Sie neu bereit.
**Häufiges Problem:** Bearbeiten des Gateways anstelle des Dienstes, dem der Katalog gehört.
Dies ändert Quelldaten, nicht eine persistente Inventardatenbank.

### Übung 2: Replikatkonfiguration überprüfen

**Ausgangspunkt:** `infra/app/product-service.bicep`.
**Ziel:** eine Infrastrukturänderung beobachten, ohne Autoscaling zu raten.
Ändern Sie `minReplicas: 1` zu `minReplicas: 2`, führen Sie `azd up` aus, dann:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**Erfolgskriterium:** konfiguriertes Minimum ist 2 und Maximum bleibt 10.
Stellen Sie das Minimum auf 1 zurück und führen Sie `azd up` aus.
**Häufiges Problem:** `azd deploy` allein wendet keine Änderungen auf nicht verwandte gemeinsame
Infrastruktur an. Setzen Sie `maxReplicas` nicht auf null als Fehler-Simulation.
Dies überprüft die Konfiguration, keinen Lasttest oder garantierte sofortige Replikatanzahl.

### Übung 3: Lokale Behandlung von nicht verfügbarem Dienst testen

**Ausgangspunkt:** oben laufen beide lokalen Docker-Container.
**Ziel:** Backend-Ausfall von fehlendem Produkt unterscheiden.
Stoppen Sie nur den Produkt-Container:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**Erfolgskriterium:** Während des Stopps gibt das Gateway 503 mit
`"error":"Product service unavailable"` zurück; nach Neustart liefert die Liste 200.
Wiederholen Sie ggf. nach kurzer Startverzögerung.
**Häufiges Problem:** Gateway-Stopp testet einen anderen Fehler (keine HTTP-Antwort).

## Kosten und Produktionslücken

Standard-Mindestreplikate halten Rechenleistung am Laufen. Registrierung und Überwachung verursachen ebenfalls
Kosten. Es gibt keine validierte feste Summe von $50/Monat: Schätzen Sie regionale CPU/Speicher,
Replikatstunden, Anfragen, Registry und Logaufbewahrung im
[Azure-Preiskalkulator](https://azure.microsoft.com/pricing/calculator/).
Löschen Sie Lernressourcen zügig.

Produktionsarbeit umfasst Authentifizierung/Autorisierung, bereichsbezogene verwaltete Identitäten,
persistente Daten, Eingabe/Antwortvalidierung, Überprüfung der Observability,
Last/Fehlertests, CI/CD, Warnmeldungen und Wiederherstellungsverfahren. Das Hinzufügen eines Auftrags
dienstes, einer Warteschlange oder einer Datenbank ist eine separate Implementierungsaufgabe, keine abgeschlossene
Übung oder eine hier bereits verfügbare Funktion.

## Fehlersuche und Bereinigung

- **Image bei der ersten Bereitstellung nicht gefunden:** Bootstrap sollte das öffentliche Image verwenden;
  überprüfen Sie die Standardwerte des Hauptimageparameters und die Zuordnungen des Bereitstellungsmoduls.
- **503-Produkte:** Produktprotokolle, Image-Revision und eingefügte interne HTTPS-URL prüfen.
- **404 unerwarteter Pfad:** Die Produkt-API ist schreibgeschützt; prüfen Sie die Route, nicht einen nicht vorhandenen CRUD-Handler.
- **Keine Telemetrie:** Prüfen Sie die Laufzeit-Verbindungszeichenfolgen, ohne sie offenzulegen, und
  räumen Sie der Datenaufnahme Zeit ein. Vergewissern Sie sich, dass die Umgebungsvariable für die Verbindungszeichenfolge
  vor dem Start gesetzt ist; bei lokalen Ausführungen bleibt die Telemetrie absichtlich deaktiviert.
  Achten Sie darauf, das SDK vor den Framework-Imports zu starten, und installieren Sie die eingecheckte Lockdatei
  mit `npm ci`; unterschiedliche Generationen der OpenTelemetry-API können den
  Node-Provider unbemerkt deaktivieren. Allein protokollierte Traces belegen nicht, dass die Flask-Request-Instrumentierung funktioniert.

Von diesem Beispielverzeichnis aus:

```bash
azd down
```

Überprüfen Sie Löschaufforderungen und stellen Sie sicher, dass die dedizierte Ressourcengruppe entfernt ist.

[Vorher: Flask API](../../../../../examples/container-app/simple-flask-api) · [Nächste: Datenbank-App](../../../../../examples/database-app) ·
[KI-Entwicklung](../../../docs/chapter-02-ai-development/README.md) ·
[Kursübersicht](../../../README.md) · [Problem melden](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->