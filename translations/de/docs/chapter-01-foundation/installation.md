# Installations- und Einrichtungsleitfaden

**Kapitelnavigation:**
- **📚 Kursstartseite**: [AZD For Beginners](../../README.md)
- **📖 Aktuelles Kapitel**: Kapitel 1 – Grundlagen & Schnellstart
- **⬅️ Zurück**: [AZD-Grundlagen](azd-basics.md)
- **➡️ Weiter**: [Ihr erstes Projekt](first-project.md)
- **🚀 Nächstes Kapitel**: [Kapitel 2: KI-orientierte Entwicklung](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Einführung

Diese umfassende Anleitung führt Sie durch die Installation und Konfiguration der Azure Developer CLI (azd) auf Ihrem System. Sie lernen verschiedene Installationsmethoden für unterschiedliche Betriebssysteme, die Einrichtung der Authentifizierung und die Erstkonfiguration kennen, damit Sie Ihre Entwicklungsumgebung auf Azure-Bereitstellungen vorbereiten können.

## Lernziele

Am Ende dieser Lektion können Sie:
- Azure Developer CLI erfolgreich auf Ihrem Betriebssystem installieren
- Die Authentifizierung bei Azure mit verschiedenen Methoden konfigurieren
- Ihre Entwicklungsumgebung mit den erforderlichen Voraussetzungen einrichten
- Verschiedene Installationsoptionen verstehen und wissen, wann die jeweilige Option verwendet werden sollte
- Häufige Probleme bei Installation und Einrichtung beheben

## Lernergebnisse

Nach Abschluss dieser Lektion können Sie:
- azd mit der für Ihre Plattform geeigneten Methode installieren
- Sich mit azd auth login bei Azure authentifizieren
- Ihre Installation überprüfen und grundlegende azd-Befehle testen
- Ihre Entwicklungsumgebung für eine optimale Nutzung von azd konfigurieren
- Häufige Installationsprobleme selbstständig beheben

Diese Anleitung hilft Ihnen dabei, Azure Developer CLI auf Ihrem System zu installieren und zu konfigurieren – unabhängig von Ihrem Betriebssystem oder Ihrer Entwicklungsumgebung.

## Voraussetzungen

Stellen Sie vor der Installation von azd sicher, dass Folgendes vorhanden ist:
- **Azure-Abonnement** – [Kostenloses Konto erstellen](https://azure.microsoft.com/free/)
- **Azure CLI** (optional) – Für Beispiele, die ausdrücklich `az` ausführen; azd authentifiziert sich unabhängig davon
- **Git** – Zum Klonen von Vorlagen und für die Versionskontrolle
- **Docker** (optional) – Für containerisierte Anwendungen

**Der Foundry-GA-Pfad in Kapitel 2:** Verwenden Sie AZD **1.37.0 oder höher**, installieren Sie das Bundle mit `azd ext install microsoft.foundry` und verwenden Sie Python **3.13+** und eine aktuelle Version von **uv** für das Beispiel mit dem gehosteten Agenten. Im Codebereitstellungsmodus wird der Build remote ausgeführt; ein lokaler Docker-Build ist daher nicht erforderlich. Foundry-Berechtigungen, regionale Modellverfügbarkeit und Kontingent sind weiterhin erforderlich. Weitere Informationen finden Sie unter [Einrichtung des gehosteten Agenten](../chapter-02-ai-development/microsoft-foundry-integration.md#1-prepare-and-initialize).

## Installationsmethoden

### Windows

#### Option 1: Windows-Paket-Manager (empfohlen)
```cmd
winget install microsoft.azd
```

#### Option 2: PowerShell-Installationsskript
```powershell
# Useful when winget is unavailable
powershell -ex AllSigned -c "Invoke-RestMethod 'https://aka.ms/install-azd.ps1' | Invoke-Expression"
```

#### Option 3: Chocolatey
```cmd
choco install azd
```

#### Option 4: Manuelle Installation
1. Laden Sie die neueste Version von [GitHub](https://github.com/Azure/azure-dev/releases) herunter
2. Entpacken Sie sie nach `C:\Program Files\azd\`
3. Fügen Sie sie der Umgebungsvariablen PATH hinzu

### macOS

#### Option 1: Homebrew (empfohlen)
```bash
brew tap azure/azd
brew install azd
```

#### Option 2: Installationsskript
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### Option 3: Manuelle Installation
Laden Sie das Archiv für Ihre macOS-Architektur aus den [Release-Assets](https://github.com/Azure/azure-dev/releases) herunter, entpacken Sie es und fügen Sie die Binärdatei `azd` zu Ihrem `PATH` hinzu.

### Linux

#### Option 1: Installationsskript (empfohlen)
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### Option 2: Paket-Manager

**Manuelle Installation aus den Release-Assets:**
```bash
# Download the latest archive for your Linux architecture from:
# https://github.com/Azure/azure-dev/releases
# Then extract it and add the azd binary to your PATH.
```

### GitHub Codespaces

Einige Codespaces- und Dev-Container-Umgebungen enthalten bereits `azd`. Überprüfen Sie dies jedoch, anstatt es einfach vorauszusetzen:

```bash
azd version
```

Falls `azd` fehlt, installieren Sie es mit dem Standardskript für die jeweilige Umgebung.

### Docker

```bash
# Run azd in a container
docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest

# Create an alias for easier use
alias azd='docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest azd'
```

Dieser temporäre Container bewahrt den Anmeldestatus nicht zwischen den Ausführungen. Verwenden Sie für wiederholte Bereitstellungen die [Dev-Container-Einrichtung](dev-containers.md); für Container-Builds ist außerdem ein Docker-Daemon erforderlich, auf den innerhalb des Containers zugegriffen werden kann.

## ✅ Installation überprüfen

Überprüfen Sie nach der Installation, ob azd ordnungsgemäß funktioniert:

```bash
# Check version
azd version

# View help
azd --help

# List available templates
azd template list
```

Erwartete Ausgabe:
```
azd version 1.x.x (commit xxxxxx)
```

**Hinweis**: Die tatsächliche Versionsnummer kann abweichen. Die neueste Version finden Sie unter [Azure Developer CLI-Releases](https://github.com/Azure/azure-dev/releases).

**✅ Checkliste für eine erfolgreiche Installation:**
- [ ] `azd version` zeigt die Versionsnummer ohne Fehler an
- [ ] `azd --help` zeigt die Befehlsdokumentation an
- [ ] `azd template list` zeigt verfügbare Vorlagen an
- [ ] Sie können erfolgreich ein Testverzeichnis erstellen und `azd init` ausführen

**Wenn alle Prüfungen erfolgreich sind, können Sie mit [Ihrem ersten Projekt](first-project.md) weitermachen!**

## Authentifizierung einrichten

### Empfohlene Einrichtung für Einsteiger

Melden Sie sich für AZD-orientierte Workflows mit `azd auth login` an.

```bash
# Required for AZD commands such as azd up
azd auth login

# Verify AZD authentication status
azd auth login --check-status
```

Verwenden Sie die Anmeldung über Azure CLI nur, wenn Sie während des Kurses selbst `az`-Befehle ausführen möchten.

### Azure-CLI-Authentifizierung (optional)
```bash
# Install Azure CLI if not already installed
# Windows: winget install Microsoft.AzureCLI
# macOS: brew install azure-cli
# Linux: see the Azure CLI install docs for your distribution

# Login to Azure
az login

# Verify authentication
az account show
```

### Welchen Anmeldeablauf sollten Sie verwenden?

- Verwenden Sie `azd auth login`, wenn Sie dem AZD-Einsteigerpfad folgen und hauptsächlich `azd`-Befehle ausführen.
- Verwenden Sie zusätzlich `az login`, wenn Sie Azure-CLI-Befehle wie `az account show` ausführen oder Ressourcen direkt überprüfen möchten.
- Wenn eine Übung sowohl `azd`- als auch `az`-Befehle enthält, führen Sie beide Anmeldebefehle einmal zu Beginn aus.

### Authentifizierung mit Gerätecode
Wenn Sie ein System ohne Benutzeroberfläche verwenden oder Probleme mit dem Browser haben:
```bash
azd auth login --use-device-code
```

### Dienstprinzipal (CI/CD)
Für automatisierte Umgebungen:
```bash
azd auth login \
  --client-id "<client-id>" \
  --client-secret "<client-secret>" \
  --tenant-id "<tenant-id>"
```

### Vollständige Einrichtung überprüfen

Wenn Sie vor Beginn von Kapitel 1 schnell überprüfen möchten, ob alles bereit ist:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

## Konfiguration

### Globale Konfiguration
```bash
# Set default subscription
azd config set defaults.subscription "<subscription-id>"

# Set default location
azd config set defaults.location eastus2

# View all configuration
azd config show
```

### Umgebungsvariablen
Fügen Sie sie Ihrem Shell-Profil hinzu (`.bashrc`, `.zshrc`, `.profile`):
```bash
# Azure configuration
export AZURE_SUBSCRIPTION_ID="your-subscription-id"
export AZURE_LOCATION="eastus2"

# Enable diagnostics per command rather than relying on undocumented variables
azd version --debug
```

## IDE-Integration

### Visual Studio Code
Installieren Sie die Azure Developer CLI-Erweiterung:
1. Öffnen Sie VS Code
2. Öffnen Sie „Erweiterungen“ (Ctrl+Shift+X)
3. Suchen Sie nach „Azure Developer CLI“
4. Installieren Sie die Erweiterung

Funktionen:
- IntelliSense für azure.yaml
- Integrierte Terminalbefehle
- Durchsuchen von Vorlagen
- Überwachung von Bereitstellungen

### GitHub Codespaces
Erstellen Sie eine `.devcontainer/devcontainer.json`:
```json
{
  "name": "Azure Developer CLI",
  "image": "mcr.microsoft.com/devcontainers/base:ubuntu",
  "features": {
    "ghcr.io/azure/azure-dev/azd:latest": {}
  },
  "postCreateCommand": "azd version"
}
```

### IntelliJ/JetBrains
1. Installieren Sie das Azure-Plugin
2. Konfigurieren Sie die Azure-Anmeldedaten
3. Verwenden Sie das integrierte Terminal für azd-Befehle

## 🐛 Fehlerbehebung bei der Installation

### Häufige Probleme

#### Zugriff verweigert (Windows)
```powershell
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### PATH-Probleme
Fügen Sie azd manuell zu Ihrem PATH hinzu:

**Windows:**
```cmd
setx PATH "%PATH%;C:\Program Files\azd\"
```

**macOS/Linux:**
```bash
echo 'export PATH=$PATH:/usr/local/bin' >> ~/.bashrc
source ~/.bashrc
```

#### Netzwerk-/Proxyprobleme
```bash
# Configure standard proxy environment variables for the current Bash session
export HTTP_PROXY="http://proxy:8080"
export HTTPS_PROXY="http://proxy:8080"
# Use your organization's trusted CA configuration; do not disable TLS validation.
```

#### Versionskonflikte
```bash
# Remove old installations
# Windows: winget uninstall microsoft.azd
# macOS: brew uninstall azd
# Linux: remove the previous azd binary or symlink before reinstalling

# Clean configuration
rm -rf ~/.azd
```

### Weitere Hilfe erhalten
```bash
# Enable debug logging
azd show --debug

# View current configuration
azd config show

# View current deployment status
azd show
```

## azd aktualisieren

### Nach Updates suchen
azd warnt, wenn eine neuere Version verfügbar ist. Mit folgendem Befehl können Sie Ihren aktuellen Build überprüfen:
```bash
azd version
```

### Manuelle Updates

**Windows (winget):**
```cmd
winget upgrade microsoft.azd
```

**macOS (Homebrew):**
```bash
brew upgrade azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

## 💡 Häufig gestellte Fragen

<details>
<summary><strong>Worin besteht der Unterschied zwischen azd und az CLI?</strong></summary>

**Azure CLI (az)**: Low-Level-Tool zum Verwalten einzelner Azure-Ressourcen
- `az webapp create`, `az storage account create`
- Eine Ressource gleichzeitig
- Schwerpunkt auf Infrastrukturverwaltung

**Azure Developer CLI (azd)**: High-Level-Tool für vollständige Anwendungsbereitstellungen
- `azd up` stellt die gesamte App mit allen Ressourcen bereit
- Vorlagenbasierte Workflows
- Schwerpunkt auf Entwicklerproduktivität

**Die Tools sind unabhängig voneinander**: azd verwendet standardmäßig eine eigene Authentifizierung. Installieren Sie Azure CLI und melden Sie sich dort nur für `az`-Befehle an, oder entscheiden Sie sich ausdrücklich für `azd config set auth.useAzCliAuth true`.
</details>

<details>
<summary><strong>Kann ich azd mit vorhandenen Azure-Ressourcen verwenden?</strong></summary>

Ja! Sie können:
1. Vorhandene Ressourcen in azd-Umgebungen importieren
2. In Ihren Bicep-Vorlagen auf vorhandene Ressourcen verweisen
3. azd für neue Bereitstellungen parallel zu vorhandener Infrastruktur verwenden

Weitere Informationen finden Sie im [Konfigurationsleitfaden](../chapter-03-configuration/configuration.md).
</details>

<details>
<summary><strong>Funktioniert azd mit Azure Government oder Azure China?</strong></summary>

Ja, konfigurieren Sie die Cloud:
```bash
# Azure Government (azd)
azd config set cloud.name AzureUSGovernment
azd auth login

# Azure China (alternative)
azd config set cloud.name AzureChinaCloud
azd auth login
```

Wenn Sie auch Azure CLI verwenden, konfigurieren Sie `az cloud set --name ...` separat. Die Verfügbarkeit von Vorlagendiensten und Modellen unterscheidet sich je nach Cloud.
</details>

<details>
<summary><strong>Kann ich azd in CI/CD-Pipelines verwenden?</strong></summary>

Auf jeden Fall! azd wurde für die Automatisierung entwickelt:
- GitHub-Actions-Integration
- Unterstützung für Azure DevOps
- Authentifizierung mit Dienstprinzipal
- Nicht interaktiver Modus

CI/CD-Muster finden Sie im [Bereitstellungsleitfaden](../chapter-04-infrastructure/deployment-guide.md).
</details>

<details>
<summary><strong>Welche Kosten entstehen bei der Verwendung von azd?</strong></summary>

azd selbst ist **vollständig kostenlos** und Open Source. Kosten entstehen nur für:
- Bereitgestellte Azure-Ressourcen
- Azure-Verbrauchskosten (Compute, Speicher usw.)

Verwenden Sie `azd provision --preview`, um die geplanten Ressourcen zu überprüfen, und schätzen Sie anschließend ihre Kosten mit dem [Azure-Preisrechner](https://azure.microsoft.com/pricing/calculator/). Die Vorschau berechnet keine Preise.
</details>

## Nächste Schritte

1. **Authentifizierung abschließen**: Stellen Sie sicher, dass Sie auf Ihr Azure-Abonnement zugreifen können
2. **Ihre erste Bereitstellung ausprobieren**: Folgen Sie dem [Leitfaden für das erste Projekt](first-project.md)
3. **Vorlagen entdecken**: Durchsuchen Sie verfügbare Vorlagen mit `azd template list`
4. **Ihre IDE konfigurieren**: Richten Sie Ihre Entwicklungsumgebung ein

## Support

Wenn Sie auf Probleme stoßen:
- [Offizielle Dokumentation](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Probleme melden](https://github.com/Azure/azure-dev/issues)
- [Community-Diskussionen](https://github.com/Azure/azure-dev/discussions)
- [Azure-Support](https://azure.microsoft.com/support/)
- [**Azure Agent Skills**](https://skills.sh/microsoft/github-copilot-for-azure) – Erhalten Sie direkt in Ihrem Editor Hinweise zu Azure-Befehlen mit `npx skills add microsoft/github-copilot-for-azure`

---

**Kapitelnavigation:**
- **📚 Kursstartseite**: [AZD For Beginners](../../README.md)
- **📖 Aktuelles Kapitel**: Kapitel 1 – Grundlagen & Schnellstart
- **⬅️ Zurück**: [AZD-Grundlagen](azd-basics.md) 
- **➡️ Weiter**: [Ihr erstes Projekt](first-project.md)
- **🚀 Nächstes Kapitel**: [Kapitel 2: KI-orientierte Entwicklung](../chapter-02-ai-development/microsoft-foundry-integration.md)

**✅ Installation abgeschlossen!** Fahren Sie mit [Ihrem ersten Projekt](first-project.md) fort, um mit azd mit der Entwicklung zu beginnen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->