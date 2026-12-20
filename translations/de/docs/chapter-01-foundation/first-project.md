# Dein erstes Projekt – praxisorientiertes Tutorial

**Kapitelnavigation:**
- **📚 Kursstartseite**: [AZD For Beginners](../../README.md)
- **📖 Aktuelles Kapitel**: Kapitel 1 – Grundlagen & Schnellstart
- **⬅️ Zurück**: [Installation & Einrichtung](installation.md)
- **➡️ Weiter**: [Eigene App einbringen](bring-your-own-app.md)
- **🚀 Nächstes Kapitel**: [Kapitel 2: KI-orientierte Entwicklung](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Einführung

Willkommen bei deinem ersten Azure Developer CLI-Projekt! Du stellst eine Todo-Anwendung mit React-Frontend, Node.js-API und Azure Cosmos DB bereit. Die Vorlage behält den historischen Namen `todo-nodejs-mongo`; die aktuelle Infrastruktur verwendet Cosmos DB for NoSQL. Sieh dir daher die heruntergeladene README an und `infra/` leite die Datenbank-API nicht aus dem Namen ab.

> Überprüft anhand von `azd 1.37.2` und der öffentlichen Vorlage im November 2026. Die Beispiele verwenden Bash; für die JSON-Extraktion ist außerdem `jq`erforderlich. Azure-Bereitstellungen verursachen Kosten und wurden während dieser Prüfung nicht ausgeführt.

> **Hinweis zu archivierten Vorlagen (2026-12-10):** Die externen `todo-*` Repositories
> für diese historische Anleitung sind inzwischen archiviert. Ihre Abhängigkeits-/Laufzeitkompatibilität
> wird nicht durch die aktuellen Beispieltests dieses Kurses verifiziert. Für eine
> gepflegte erste Bereitstellung folge der
> [lokalen Flask-API-Anleitung](../../examples/container-app/simple-flask-api/README.md).
> Betrachte die älteren Vorlagenbefehle unten nicht als aktuell empfohlenen Weg.

## Lernziele

Nach Abschluss dieses Tutorials kannst du:
- den Workflow zur Initialisierung von azd-Projekten mithilfe von Vorlagen sicher beherrschen
- die Struktur von Azure Developer CLI-Projekten und Konfigurationsdateien verstehen
- eine vollständige Anwendungsbereitstellung in Azure einschließlich Infrastruktur-Bereitstellung durchführen
- Strategien für Anwendungsaktualisierungen und erneute Bereitstellungen umsetzen
- mehrere Umgebungen für Entwicklung und Staging verwalten
- Praktiken zur Ressourcenbereinigung und Kostenverwaltung anwenden

## Lernergebnisse

Nach Abschluss kannst du:
- azd-Projekte eigenständig aus Vorlagen initialisieren und konfigurieren
- azd-Projektstrukturen effektiv navigieren und ändern
- Full-Stack-Anwendungen mit einzelnen Befehlen in Azure bereitstellen
- häufige Bereitstellungsprobleme und Authentifizierungsprobleme beheben
- mehrere Azure-Umgebungen für verschiedene Bereitstellungsphasen verwalten
- Continuous-Deployment-Workflows für Anwendungsaktualisierungen umsetzen

## Erste Schritte

### Checkliste der Voraussetzungen
- ✅ Azure Developer CLI installiert ([Installationsanleitung](installation.md))
- ✅ AZD-Authentifizierung abgeschlossen mit `azd auth login`
- ✅ Git ist auf deinem System installiert
- ✅ Node.js 22 LTS (oder eine vom heruntergeladenen Template unterstützte Version)
- ✅ Visual Studio Code (empfohlen)

Führe vor dem Fortfahren im Stammverzeichnis des Repositorys den Setup-Validator aus:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### Setup überprüfen
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Optionale Azure CLI-Authentifizierung überprüfen

```bash
az account show
```

### Node.js-Version überprüfen
```bash
node --version
```

## Schritt 1: Vorlage auswählen und initialisieren

Beginnen wir mit einer beliebten Todo-Anwendungsvorlage, die ein React-Frontend und ein Node.js-API-Backend enthält.

```bash
# Browse available templates
azd template list

# Initialize the todo app template
mkdir my-first-azd-app
cd my-first-azd-app
azd init --template todo-nodejs-mongo .

# Follow the prompts:
# - Enter an environment name: "dev"
# - Choose a subscription (if you have multiple)
# - Choose a region: "East US 2" (or your preferred region)
```

### Was ist gerade passiert?
- Der Vorlagencode wurde in dein lokales Verzeichnis heruntergeladen
- Eine `azure.yaml` Datei mit Dienstdefinitionen erstellt
- Infrastrukturcode im Verzeichnis `infra/` eingerichtet
- Eine Umgebungskonfiguration erstellt

## Schritt 2: Projektstruktur erkunden

Sehen wir uns an, was azd für uns erstellt hat:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

Folgendes sollte angezeigt werden:
```
my-first-azd-app/
├── .azure/
│   ├── config.json              # Selected local environment
│   └── dev/                     # Environment-specific files
├── .devcontainer/               # Development container config
├── .github/workflows/           # GitHub Actions CI/CD
├── .vscode/                     # VS Code settings
├── infra/                       # Infrastructure as code (Bicep)
│   ├── main.bicep              # Main infrastructure template
│   ├── main.parameters.json     # Parameters for deployment
│   └── app/                    # Application infrastructure modules
├── src/
│   ├── api/                    # Node.js backend API
│   │   ├── src/               # API source code
│   │   └── package.json       # Node.js dependencies
│   └── web/                   # React frontend
│       ├── src/               # React source code
│       └── package.json       # React dependencies
├── azure.yaml                  # azd project configuration
└── README.md                   # Project documentation
```

### Wichtige Dateien im Überblick

**azure.yaml** – Das Herzstück deines azd-Projekts:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** – Infrastrukturdefinition:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## Schritt 3: Projekt anpassen (Optional)

Vor der Bereitstellung kannst du die Anwendung anpassen:

### Frontend ändern
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Nimm eine einfache Änderung vor:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Umgebungsvariablen konfigurieren
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

Diese beiden benutzerdefinierten Werte veranschaulichen lediglich die lokale Speicherung. Die Standardvorlage verwendet weder `WEBSITE_TITLE` noch `API_VERSION`, daher ändern sie die App nicht. Die obige explizite Änderung am Quellcode ändert den angezeigten Titel.

## Schritt 4: In Azure bereitstellen

Jetzt kommt der spannende Teil – alles in Azure bereitstellen!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Was passiert während der Bereitstellung?

Der Workflow stellt die Infrastruktur bereit und paketiert/den Code und stellt ihn bereit. Die genaue Reihenfolge lässt sich über `workflows.up` in `azure.yaml`anpassen; diese Vorlage legt zuerst die Bereitstellung der Infrastruktur und danach die Codebereitstellung fest. Gehe nicht davon aus, dass die Phasenreihenfolge bei allen Vorlagen gleich ist.

### Erwartete Ausgabe
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## Schritt 5: Anwendung testen

### Auf Anwendung zugreifen
Klicke auf die in der Bereitstellungsausgabe angegebene URL oder rufe sie jederzeit ab:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Todo-App testen
1. **Todo hinzufügen** – Klicke auf „Todo hinzufügen“ und gib eine Aufgabe ein
2. **Als erledigt markieren** – Markiere erledigte Aufgaben
3. **Elemente löschen** – Entferne nicht mehr benötigte Todos

### Anwendung überwachen
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Bereitstellung überprüfen

Gehe diese kurze Checkliste durch, bevor du fortfährst, um sicherzustellen, dass alles wirklich funktioniert – gehe nicht davon aus, dass „Bereitstellung erfolgreich“ auch bedeutet, dass die „App funktioniert“:

```bash
# 1. Confirm the endpoint exists and is reachable
azd show

# 2. Smoke-test the endpoint (expects HTTP 200)
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
curl --fail --show-error --location "$WEB_URL"

# 3. Test the API's actual list route (the template has no /health route)
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail --show-error "$API_URL/lists"
```

**Die Bereitstellung gilt als überprüft, wenn:**
- ✅ `azd show` eine erreichbare Endpunkt-URL auflistet
- ✅ Die URL lässt sich im Browser ohne Fehler öffnen
- ✅ Die Kernfunktionen funktionieren (hinzufügen/abschließen/ein Todo löschen)
- ✅ `azd monitor --logs` eingehende Anfragen ohne unerwartete Fehler anzeigt

Falls eine Prüfung fehlschlägt, gehe zu [Kapitel 7: Fehlerbehebung](../chapter-07-troubleshooting/README.md).

## Schritt 6: Änderungen vornehmen und erneut bereitstellen

Nehmen wir eine Änderung vor und sehen uns an, wie einfach die Aktualisierung ist:

### API ändern
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Füge einen benutzerdefinierten Antwortheader hinzu:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Nur die Codeänderungen bereitstellen
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## Schritt 7: Mehrere Umgebungen verwalten

Erstelle eine Staging-Umgebung, um Änderungen vor der Produktion zu testen:

```bash
# Create a new staging environment
azd env new staging

# Deploy to staging
azd up

# Switch back to dev environment
azd env select dev

# List all environments
azd env list
```

### Umgebungen vergleichen
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## Schritt 8: Ressourcen bereinigen

Wenn du mit dem Experimentieren fertig bist, bereinige die Ressourcen, um laufende Kosten zu vermeiden:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Klassische App oder KI-App: derselbe Workflow

Du hast gerade eine herkömmliche Webanwendung bereitgestellt. Was aber, wenn du stattdessen eine KI-App bereitstellen möchtest – zum Beispiel eine Chat-Anwendung auf Basis von Microsoft Foundry Models?

Die gute Nachricht: **der Workflow ist identisch.**

| Schritt | Klassische Todo-App | KI-Chat-App |
|------|-----------------|-------------|
| Initialisieren (leeres Verzeichnis) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Authentifizieren | `azd auth login` | `azd auth login` |
| Bereitstellen | `azd up` | `azd up` |
| Überwachen | `azd monitor` | `azd monitor` |
| Bereinigen | `azd down --force --purge` | `azd down --force --purge` |

Die Lifecycle-Befehle sind dieselben, aber die Voraussetzungen unterscheiden sich. Eine KI-Vorlage kann Zugriff auf Modelle, regionale Kontingente, Datenaufnahme und zusätzliche Konfiguration erfordern. Lies vor der Bereitstellung die README; `azd up` kann fehlende Berechtigungen oder Kontingente nicht bereitstellen.

Das ist das Kernprinzip von azd: **ein Workflow für jede Workload.** Die Fähigkeiten, die du in diesem Tutorial geübt hast – Initialisieren, Bereitstellen, Überwachen, erneutes Bereitstellen und Bereinigen – gelten gleichermaßen für KI-Anwendungen und Agenten.

---

## Was du gelernt hast

Herzlichen Glückwunsch! Du hast erfolgreich:
- ✅ ein azd-Projekt aus einer Vorlage initialisiert
- ✅ die Projektstruktur und wichtige Dateien erkundet
- ✅ eine Full-Stack-Anwendung in Azure bereitgestellt
- ✅ Codeänderungen vorgenommen und erneut bereitgestellt
- ✅ mehrere Umgebungen verwaltet
- ✅ Ressourcen bereinigt

## 🎯 Übungen zur Überprüfung deiner Fähigkeiten

### Übung 1: Eine andere Vorlage bereitstellen (15 Minuten)
**Ziel**: Nachweis der sicheren Beherrschung von azd init und des Bereitstellungsworkflows

```bash
# Try Python + MongoDB stack
mkdir todo-python && cd todo-python
azd init --template todo-python-mongo .
azd up

# Verify deployment
azd show
curl --fail "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Clean up
azd down --force --purge
```

**Erfolgskriterien:**
- [ ] Die Anwendung wird ohne Fehler bereitgestellt
- [ ] Die Anwendungs-URL ist im Browser erreichbar
- [ ] Die Anwendung funktioniert ordnungsgemäß (Todos hinzufügen/Todos entfernen)
- [ ] Alle Ressourcen erfolgreich bereinigt

### Übung 2: Konfiguration anpassen (20 Minuten)
**Ziel**: Das Speichern lokaler Umgebungswerte üben, ohne es mit der Laufzeitkonfiguration zu verwechseln

```bash
# Return to your original my-first-azd-app directory first

# Create custom environment
azd env new custom-config

# Set custom variables
azd env set APP_TITLE "My Custom Todo App"
azd env set API_VERSION "2.0.0"
azd env set ENABLE_DEBUG "true"

# Verify variables
azd env get-values | grep APP_TITLE

# Check one value exactly; expected: My Custom Todo App
azd env get-value APP_TITLE
```

**Erfolgskriterien:**
- [ ] Benutzerdefinierte Umgebung erfolgreich erstellt
- [ ] Umgebungsvariablen festgelegt und abrufbar
- [ ] `azd env get-value APP_TITLE` gibt aus `My Custom Todo App`
- [ ] Erklären können, warum diese Werte die Standard-App nicht ändern, sofern der Code/oder die Infrastruktur sie nicht verwendet

### Übung 3: Workflow mit mehreren Umgebungen (25 Minuten)
**Ziel**: Verwaltung von Umgebungen und Bereitstellungsstrategien sicher beherrschen

```bash
# Create dev environment
azd env new dev-$(whoami)
azd env set ENVIRONMENT_TYPE dev
azd env set LOG_LEVEL debug
azd up

# Note dev URL
DEV_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Dev: $DEV_URL"

# Create staging environment
azd env new staging-$(whoami)
azd env set ENVIRONMENT_TYPE staging
azd env set LOG_LEVEL info
azd up

# Note staging URL
STAGING_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Staging: $STAGING_URL"

# Compare environments
azd env list

# Test both environments
curl --fail "$DEV_URL"
curl --fail "$STAGING_URL"

# Clean up both
azd env select dev-$(whoami) && azd down --force --purge
azd env select staging-$(whoami) && azd down --force --purge
```

**Erfolgskriterien:**
- [ ] Zwei Umgebungen mit unterschiedlichen Konfigurationen erstellt
- [ ] Beide Umgebungen erfolgreich bereitgestellt
- [ ] Zwischen Umgebungen wechseln können mit `azd env select`
- [ ] Umgebungsvariablen unterscheiden sich zwischen den Umgebungen
- [ ] Beide Umgebungen erfolgreich bereinigt

## 📊 Dein Fortschritt

**Investierte Zeit**: ~60–90 Minuten  
**Erworbene Fähigkeiten**:
- ✅ Initialisierung von Projekten mithilfe von Vorlagen
- ✅ Bereitstellung von Azure-Ressourcen
- ✅ Workflows zur Anwendungsbereitstellung
- ✅ Umgebungsverwaltung
- ✅ Konfigurationsverwaltung
- ✅ Ressourcenbereinigung und Kostenverwaltung

**Nächste Stufe**: Du bist bereit für den [Konfigurationsleitfaden](../chapter-03-configuration/configuration.md) um fortgeschrittene Konfigurationsmuster kennenzulernen!

## Behebung häufiger Probleme

### Authentifizierungsfehler
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Fehler bei der Bereitstellung
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Konflikte bei Ressourcennamen
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Port/Netzwerkprobleme
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Nächste Schritte

Nachdem du dein erstes Projekt abgeschlossen hast, kannst du diese fortgeschrittenen Themen erkunden:

### 1. Infrastruktur anpassen
- [Infrastructure as Code](../chapter-04-infrastructure/provisioning.md)
- [Datenbankinfrastruktur hinzufügen](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. CI einrichten/CD
- [Bereitstellungsleitfaden](../chapter-04-infrastructure/deployment-guide.md) – Vollständige CI-/CD-Workflows
- [Dokumentation zu Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) – Pipelinekonfiguration

### 3. Bewährte Methoden für die Produktion
- [Bereitstellungsleitfaden](../chapter-04-infrastructure/deployment-guide.md) – Sicherheit, Leistung und Überwachung

### 4. Weitere Vorlagen erkunden
```bash
# Browse templates by category
azd template list --filter web
azd template list --filter api
azd template list --filter database

# Try different technology stacks
# Choose ONE in a new empty directory, not all three in the same project
azd init --template todo-python-mongo .
# azd init --template todo-csharp-sql .
# azd init --template todo-java-mongo .
```

## Weitere Ressourcen

### Lernmaterialien
- [Dokumentation zu Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### Community & Support
- [Azure Developer CLI auf GitHub](https://github.com/Azure/azure-dev)
- [Azure Developer Community](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow – azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Vorlagen & Beispiele
- [Offizielle Vorlagengalerie](https://azure.github.io/awesome-azd/)
- [Von der Community beigesteuerte Vorlagen](https://github.com/Azure/awesome-azd)
- [Todo-Vorlagenquelle](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Herzlichen Glückwunsch zum Abschluss deines ersten azd-Projekts!** Du bist jetzt bereit, mit Zuversicht großartige Anwendungen auf Azure zu erstellen und bereitzustellen.

---

**Kapitelnavigation:**
- **📚 Kursstartseite**: [AZD For Beginners](../../README.md)
- **📖 Aktuelles Kapitel**: Kapitel 1 – Grundlagen & Schnellstart
- **⬅️ Zurück**: [Installation & Einrichtung](installation.md)
- **➡️ Weiter**: [Eigene App einbringen](bring-your-own-app.md)
- **🚀 Nächstes Kapitel**: [Kapitel 2: KI-orientierte Entwicklung](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->