# Flask und Azure SQL auf App Service

**Niveau:** Mittelstufe · **Zeit:** 30–60 Minuten nach Abschluss der Voraussetzungen

Bereitstellen einer schreibgeschützten Flask-API mit Azure Developer CLI (`azd`). Dieses Beispiel verwendet
Microsoft Entra-Tokens anstelle von SQL-Kennwörtern. Eine verwaltete Identität ist eine Azure-
Identität, die Ihrer Anwendung zugewiesen ist; Azure stellt deren Anmeldeinformationen bereit.

Das **gleiche Dockerfile läuft lokal und in Linux App Service**. Im Gegensatz zu einer Quellcode/ZIP
Bereitstellung installiert dies den tatsächlichen Microsoft SQL-ODBC-Systemtreiber sowie
die Python-Pakete. Es sind keine Passwörter, API-Schlüssel oder Registry-Administratorzugangsdaten
erforderlich.

## Was Sie lernen werden

Sie stellen die Infrastruktur bereit, initialisieren die Datenbank als für die Bereitstellung zuständiger
Administrator und führen dann die API als separate schreibgeschützte Identität aus.

Sie unterscheiden außerdem ein fehlendes Produkt (404) von einem Datenbankausfall (503 am
Readiness-Endpunkt), und führen lokale Tests ohne Azure-Abonnement aus.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Ressourcen: dedizierte Ressourcengruppe, B1 Linux App Service-Plan, Container-Web-App,
Basic Azure Container Registry, benutzerseitig zugewiesene verwaltete Identität, ausschließlich mit Entra authentifizierter SQL-
Server, Basic-SQL-Datenbank mit 2 GB, Application Insights und Log Analytics.

## Voraussetzungen

Installieren Sie für die Bereitstellung die folgenden Tools. Docker muss Linux-Container ausführen.
Der Python-Interpreter auf dem Host führt nur Bereitstellungs-Hooks aus der Standardbibliothek aus; er benötigt weder
Flask, pyodbc noch einen lokal installierten ODBC-Treiber.

Verwenden Sie das **gleiche Azure-Konto, denselben Mandanten und dasselbe Abonnement** für `az` und `azd`.
Die Standardvorlage erwartet einen menschlichen Bereitstellungsbenutzer und keinen CI-Dienstprinzipal.

• **Azure Developer CLI:** Stabil `azd` **1.40.1 oder höher**, mit Unterstützung für die Containerbereitstellung in App Service.
• **Azure CLI:** Melde dich mit einer Identität an, die zum SQL-Entra-Administrator gemacht werden kann.
• **Docker:** Linux erstellen und ausführen `amd64` Container, auch auf ARM-Entwicklungscomputern.
• **Python:** Python 3.10+ auf dem Host für die Hooks; das Anwendungsimage verwendet **3.15.3**, die neueste stabile Version, die am 10.12.2026 verifiziert wurde.
• **PowerShell 7:** Für Windows-azd-Hooks erforderlich. POSIX-Hooks verwenden `sh` und `python3`.
• **Azure-Berechtigungen:** Ressourcenerstellung sowie `Microsoft.Authorization/roleAssignments/write`, zum Beispiel Contributor und Role Based Access Control Administrator im Bereitstellungsbereich. Bei der Bereitstellung werden der App AcrPull-Berechtigungen für ACR und dem Bereitsteller AcrPush-Berechtigungen zugewiesen.
• **Netzwerk:** Ermittle die öffentliche ausgehende IPv4-Adresse deines Computers. Ein VPN oder Unternehmensproxy kann die von SQL erkannte Adresse ändern.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Python-Abhängigkeiten sind auf stabile Versionen festgelegt, die am 10.12.2026 überprüft wurden:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 und
microsoft-opentelemetry 1.6.0. Das Image verwendet Debian 13 (Trixie), unterstützt von
Microsoft ODBC Driver 18 und installiert das aktuelle `msodbcsql18` Paket aus dem
Debian-13-Repository von Microsoft. Beim Build wird die EULA dieses Treibers akzeptiert.
Für den Docker-Build ist standardmäßig der öffentliche PyPI-Index festgelegt; `PYTHON_PACKAGE_INDEX` ist ein
optionales Build-Argument für einen vertrauenswürdigen HTTPS-Paketspiegel einer Organisation.
Hinterlegen Sie niemals Zugangsdaten für den Spiegel in Build-Argumenten.

## Bereitstellen und initialisieren

Die folgenden Befehle verwenden PowerShell im Stammverzeichnis des Repositorys. Gib deine eigene
öffentliche IPv4-Adresse vertraulich an; füge keine Kontoinformationen oder Tokens in
Git, Issues oder Logs ein. `azd` speichert Umgebungswerte im ignorierten `.azure`
Verzeichnis.

Die Bereitstellung ändert Azure-Ressourcen und erstellt die dokumentierten Rollenzuweisungen.
Überprüfen Sie die Vorlage und die Kostenfolgen, bevor Sie sie ausführen.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Wählen Sie bei Aufforderung eine unterstützte Region aus. `AZURE_PRINCIPAL_ID`, von azd bereitgestellt,
wird zum SQL Entra-Administrator. Die SQL-Passwortauthentifizierung ist deaktiviert.
Bei der Bereitstellung bleibt ein ausstehender Verweis auf ein Container-Image zurück; die Website beginnt mit der Auslieferung
der Anwendung erst, nachdem `azd deploy` sein Image erstellt, hochlädt und auswählt.

Der `postprovision` Hook:

1. Erstellt eine lokal gespeicherte Kopie des Anwendungsimages mit eindeutigem Tag.
2. Bezieht mithilfe des
   bereitgestellten Abonnements ein auf SQL beschränktes Zugriffstoken aus Ihrer Azure-CLI-Sitzung.
3. Übergibt dieses Token über **stdin**, , nicht als Befehlsargumente,
   eine Umgebungsdatei, eine Image-Ebene oder Bereitstellungsausgaben.
4. Erstellt `dbo.products` und fügt fünf Zeilen ein, jedoch nur, wenn die Tabelle leer ist.
5. Erstellt einen enthaltenen Datenbankbenutzer für die verwaltete Identität der App und gewährt
   **SELECT auf `dbo.products` nur**. Die explizite Erstellung anhand der SID vermeidet die Notwendigkeit, der SQL-Serveridentität
   Berechtigungen zum Lesen des Verzeichnisses zu erteilen. Für `TYPE = E`
   verwaltete Identitäten codiert diese SID die **Client-ID**, und nicht deren
   Objekt/Prinzipal-ID. Der Hook liest `WEB_IDENTITY_CLIENT_ID`; die App wählt
   dieselbe Identität über `AZURE_CLIENT_ID`. Prinzipal-IDs sind weiterhin korrekt für
   Azure-Rollenzuweisungen, dürfen aber nicht für diese SQL-SID verwendet werden.
6. Führt einen Commit atomar aus oder macht bei einem Fehler ein Rollback und entfernt anschließend seinen Container und
   das Image mit eindeutigem Tag. Eine transaktionale Anwendungssperre serialisiert Bootstrap-Ausführungen.
   Die Transaktionsverwaltung bleibt bei ODBC (`autocommit=False` und
   `commit()`/`rollback()`)wird zusätzlich kein explizites SQL `BEGIN TRANSACTION` hinzugefügt.
   Der Erfolg wird erst protokolliert, wenn Commit und Verbindungsabschluss abgeschlossen sind.

Die App initialisiert beim Start niemals das Schema oder Seed-Daten und hat keine DDL/Schreib
berechtigungen. Gunicorn bedient einfach Anfragen. Bootstrap versucht kurz, die SQL-
Bereitschaft zu prüfen. Wenn dies fehlschlägt, überprüfen Sie Ihre CLI-Identität, den SQL-Entra-Administrator und
die Firewall-Adresse und versuchen Sie es erneut:

```powershell
azd hooks run postprovision
azd deploy
```

Das Löschen/Ersetzen der Anwendungsidentität ordnet einen vorhandenen
SQL-Benutzer: Die Initialisierung schlägt fehl, damit ein Administrator diesen Benutzer zuerst überprüfen kann.
Für die Migration von einer älteren passwortbasierten Version dieses Beispiels wird empfohlen, eine
**neue azd-Umgebung zu verwenden**; die Umstellung der Authentifizierung und der Benutzer eines vorhandenen Servers
ist eine separate administrative Migration.

## Überprüfen Sie die bereitgestellte API

Nach der Bereitstellung rufen Sie die unten aufgeführten Endpunkte auf. Die API hat keine Browser-Oberfläche oder Schreib-
Endpunkte. Eine leere Tabelle ist gültig; in einer unveränderten Datenbank sollten Sie fünf
Produkte sehen.

`/health` prüft, ob die Anwendung die **tatsächliche Produkttabelle**, und nicht nur
eine Verbindung herstellen kann. Es erkennt daher ein fehlendes Schema und eine fehlende Berechtigung für
SELECT sowie Verbindungsfehler.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Erwartet: home 200; health 200 mit `status: healthy`; fünf Produkte; Laptop zum Preis von
1299.99; nicht vorhandene ID 404. Ein Datenbankfehler liefert health 503 und query 500,
mit allgemeinen Fehlern, die keine Verbindungs-/Kontodetails preisgeben.

## Lokale Validierung ohne Azure

Diese Befehle erstellen die tatsächliche Laufzeitumgebung und führen Unit-Tests der Standardbibliothek aus.
Die Tests simulieren SQL-Verbindungen und Zugangsdaten, **nicht** das Flask-Routing oder die Response-
Serialisierung. Keine Azure-Anmeldung, kein SQL-Dienst, kein Geheimnis und kein Telemetrieziel sind
erforderlich.

Das folgende HTTP-Fixture ist ausdrücklich **simuliertes SQL**: es überprüft Gunicorn und den
HTTP-Vertrag, nicht die Azure-SQL-Authentifizierung oder SQL-Syntax. Testdateien sind ausgeschlossen
vom Anwendungsimage.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

Wählen Sie für einen Live-HTTP-Smoke-Test auf dem lokalen Rechner einen eindeutigen Containernamen und einen nicht belegten Port:

```powershell
$Name = "database-app-mock-$([guid]::NewGuid().ToString('N').Substring(0,12))"
docker run -d --platform linux/amd64 --name $Name -p 127.0.0.1:18080:8000 `
  --mount "type=bind,source=$Sample\tests,target=/tests,readonly" `
  database-app:local gunicorn --bind 0.0.0.0:8000 --pythonpath /app `
  --chdir /tests mock_wsgi:application
try {
    curl.exe --fail-with-body http://127.0.0.1:18080/health
    curl.exe --fail-with-body http://127.0.0.1:18080/products
} finally {
    docker rm -f $Name
}
```

Warten Sie einen Moment, bis Gunicorn gestartet ist, bevor Sie Anfragen stellen. Um Fehler zu überprüfen,
führen Sie das Image normal aus **ohne SQL-Einstellungen**: `/` bleibt 200 und `/health`
gibt 503 zurück. Es gibt absichtlich keinen Laufzeitschalter, der eine Fake-Datenbank aktiviert.

Infrastruktur ohne Bereitstellung kompilieren:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Lokale Entwicklung mit echtem SQL

Verwenden Sie für die native Entwicklung Python 3.15 und Microsoft ODBC Driver 18.
Die App verwendet Ihre Azure-CLI-Identität, wenn `AZURE_CLIENT_ID` nicht festgelegt ist. Azure setzt
diese Variable im bereitgestellten Container auf die zugewiesene verwaltete Identität.

Melden Sie sich als bereitgestellter SQL-Entra-Administrator an oder bitten Sie einen Administrator
einen separaten Entwicklerbenutzer mit den entsprechenden Datenbankberechtigungen anzulegen. Stellen Sie sicher,
dass die Entwickler-Firewallregel Ihrer aktuellen ausgehenden Adresse entspricht.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` ist eine Referenz, **wird nicht automatisch geladen**. Die App erstellt eine
verschlüsselte Verbindungszeichenfolge aus separaten Hostnamen/Datenbankeinstellungen und übermittelt
für jede Verbindung ein frisches Entra-Zugriffstoken. Das ODBC-Pooling ist deaktiviert, sodass
geschlossene tokenauthentifizierte Verbindungen nicht unerwartet wiederverwendet werden.

## Überwachung und Fehlerbehebung

Die Anwendung verwendet die **Microsoft OpenTelemetry Distro**, die jetzt von
Microsoft Learn für neue Python-Instrumentierungen und OpenCensus-Migrationen empfohlen wird.
Sie wird vor Flask initialisiert und wählt nur den benannten `database_app` Logger aus.
Application-Insights-Einstellungen werden über die Infrastruktur bereitgestellt, statt
Verbindungszeichenfolgen zu committet oder Bereitstellungsausgaben auszugeben.

Automatische Flask-Anfrage-Telemetrie und benannte Anwendungsprotokolle werden aktiviert, wenn
`APPLICATIONINSIGHTS_CONNECTION_STRING` vorhanden ist. Dies dient **nicht** zur Konfiguration von
SQL-Auditing, SQL-Abhängigkeitsspans, Warnmeldungen oder privatem Networking. Lokale Tests
lassen die Telemetrie deaktiviert. Initialisieren Sie nicht sowohl die Microsoft- als auch die Azure-Monitor-
Distributionen im selben Prozess oder aktivieren Sie auch keine doppelte App-Service-Auto-Instrumentierung.

Nach den Anfragen die Application-Insights-Protokolle überprüfen und dabei die Verzögerung bei der Datenaufnahme berücksichtigen:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Image-Bereitstellung schlägt fehl:** Prüfen Sie die azd-Version, Docker, die ACR-Endpunktausgabe und die Weitergabe der Registry-Rollenzuweisung. Wiederholen Sie `azd deploy` den Vorgang nach der Weitergabe; aktivieren Sie keine Admin-Passwörter für die Registry.
• **ODBC-Fehler:** Das Image installiert Treiber 18 und `libgssapi-krb5-2`. Für die native Entwicklung wird derselbe unterstützte Treiber benötigt; die Installation von pyodbc allein reicht nicht aus.
• **Bootstrap schlägt fehl:** Vergewissern Sie sich, dass CLI-Identität und Abonnement mit azd übereinstimmen, prüfen Sie `SQL_CLIENT_IP`, und führen Sie den Hook anschließend erneut aus. Der Hook unterdrückt absichtlich rohe Anmeldeinformations-/Treiberausnahmen.
  Fehler enthalten nur SQLSTATE und numerische SQL-Fehlercodes, niemals die
  Meldung des Treibers. SQLSTATE `42000` mit SQL-Code `40615` weist auf eine Ablehnung durch die SQL-Firewall hin.
  Ein über einen Proxy aufgerufener HTTPS-Echo-IP-Dienst kann eine andere öffentliche
  IP-Adresse melden als die ausgehende Adresse, die von der SQL-/TDS-Verbindung verwendet wird. Prüfen Sie die tatsächliche
  ausgehende Adresse des SQL-Clients auf vertraulichem Weg und erlauben Sie nur genau diese IPv4-Adresse;
  weiten Sie die Firewall zur Fehlerbehebung niemals auf alle Clientadressen aus.
• **Integritätsprüfung 503:** Prüfen Sie das Schema, die SID des enthaltenen Benutzers, die SELECT-Berechtigung und die SQL-Firewall. Deaktivieren Sie niemals die TLS-Überprüfung, um einen Verbindungsfehler zu umgehen.
  Laufzeitprotokolle enthalten nur SQLSTATE und numerische SQL-Codes. Bei Anmeldefehlern
  prüfen Sie, ob die SQL-SID die **Client-ID**.
  der ausgewählten verwalteten Identität codiert. Bootstrap weist absichtlich einen vorhandenen Benutzer mit einer anderen SID zurück; ein
  Administrator muss diesen Beispielbenutzer überprüfen und neu erstellen, statt ihn stillschweigend
  neu zuzuordnen.
• **Schemaänderungen:** Aktualisieren Sie die administrativen Bootstrap-/Migrationen und führen Sie den Hook erneut aus. `azd deploy` allein kann das Schema absichtlich nicht ändern.

## Übungen, Kosten und Bereinigung

Versuchen Sie es mit einer nicht vorhandenen Produkt-ID und setzen Sie dann den Preis eines Produkts über SQL Query
Editor als Administrator. `/products/1` sollte zurückgeben `0.0`, nicht `null`.
Stellen Sie anschließend den ursprünglichen Preis wieder her. Üben Sie nicht mit Produktionsdaten.

B1 App Service, Basic SQL und Basic ACR verursachen laufende Kosten; bei Log Analytics
können für Erfassung und Speicherung zusätzliche Kosten anfallen. Durch das Beenden der Web-App werden die Kosten des App Service
Plans nicht beendet. Konsultieren Sie den [Preisrechner](https://azure.microsoft.com/pricing/calculator/).

**Praktische Tipps:** Öffentlicher SQL-Netzwerkzugriff ist aktiviert. `AllowAzureServices`
erlaubt von Azure ausgehenden Datenverkehr aus den Abonnements anderer Kunden sowie
diese App, weiterhin vorbehaltlich der Entra-Autorisierung. `DeveloperBootstrap` gestattet Ihrer
einzigen angegebenen IP Zugriff und bleibt bestehen, sodass ein erneuter Bootstrap/die lokale Entwicklung ermöglicht.
Entfernen Sie diese Regel, wenn sie nicht mehr benötigt wird, oder entfernen Sie das gesamte Beispiel mit azd.
Für die Produktion sind außerdem API-Authentifizierung sowie private/zugriffsbeschränkte Netzwerke, formelle
Migrationen, eine Überprüfung der Beobachtbarkeit sowie Backup/Wiederherstellungstests und Aktualisierungen von Abhängigkeiten.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Überprüfe die Aufforderung zum Löschen und entferne nur die speziell für das Beispiel vorgesehenen Ressourcen.
Entferne dein eigenes lokales Test-Image mit `docker image rm database-app:local`.

## Offizielle Referenzen

Die Implementierung wurde anhand dieser Quellen am **2026-12-10**.
Cloudbereitstellung, Entra-Authentifizierung/Berechtigungen und Telemetrieerfassung erfordern weiterhin
ein tatsächliches Abonnement zur Überprüfung; lokale Mocks belegen sie nicht.

• [Stabile Python-Versionen](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: Python-Einrichtung](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Quellcode der Microsoft OpenTelemetry-Distribution](https://github.com/microsoft/opentelemetry-distro-python)
• [App Service-Container mit azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [azd-Hooks](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [ODBC Driver 18 unter Linux](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [ODBC-Entra-Zugriffstoken](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER mit SID und TYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Azure SQL-Entra-Konfiguration](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Container-Beispiele](../../../../examples/container-app) · [Kursübersicht](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->