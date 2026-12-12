# Dev Containers und GitHub Codespaces für azd

**Kapitelnavigation:**
- **📚 Kursstartseite**: [AZD für Einsteiger](../../README.md)
- **📖 Aktuelles Kapitel**: Kapitel 1 – Grundlagen und Schnellstart
- **⬅️ Zurück**: [Eigene App einbringen](bring-your-own-app.md)
- **🚀 Nächstes Kapitel**: [Kapitel 2: KI-orientierte Entwicklung](../chapter-02-ai-development/README.md)

> Prüfziel für Befehle und Konfiguration: `azd 1.37.2` (November 2026). Container-Builds und Azure-Bereitstellungen wurden im Rahmen dieser Prüfung nicht ausgeführt.

## Einführung

Die Installation von azd, der passenden Sprachlaufzeit, Docker und der Azure CLI auf jedem Rechner ist mühsam – und der häufigste Grund dafür, dass ein Tutorial, das „auf meinem Rechner funktioniert“, bei anderen fehlschlägt. Ein **Dev Container** löst dieses Problem, indem er deine gesamte Toolchain in einer Datei beschreibt. Alle, die das Projekt in VS Code oder GitHub Codespaces öffnen, erhalten genau dieselbe Umgebung, in der azd bereits installiert ist. In dieser Lektion erfährst du, wie du einen hinzufügst.

## Lernziele

Am Ende dieser Lektion kannst du:
- verstehen, was ein Dev Container ist und warum er bei azd hilfreich ist
- Eine minimale `.devcontainer/devcontainer.json` zu einem Projekt hinzufügen
- azd, die Azure CLI und Docker über Dev-Container- *Features hinzufügen*
- das Projekt in GitHub Codespaces oder VS Code öffnen

## Lernergebnisse

Nach Abschluss dieser Lektion kannst du:
- Eine `devcontainer.json` für ein azd-Projekt erstellen
- azd und Azure-Tools ohne manuelle Installation hinzufügen
- Befehle ausführen `azd up` innerhalb eines Containers oder Codespace

---

## Was ist ein Dev Container?

Ein Dev Container ist eine Docker-basierte Entwicklungsumgebung, die durch eine `.devcontainer/devcontainer.json` Datei in deinem Repository definiert wird. Wenn du das Projekt öffnest:

- **VS Code** (mit der Dev Containers-Erweiterung) erstellt den Container und verbindet sich damit.
- **GitHub Codespaces** erstellt denselben Container in der Cloud und stellt einen browserbasierten Editor bereit.

In beiden Fällen erhält jeder Mitwirkende identische Tools – keine Fehlersuche nach dem Motto „Hast du azd installiert?“.

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## Schritt 1: Die devcontainer-Datei erstellen

Erstelle `.devcontainer/devcontainer.json` im Stammverzeichnis deines Projekts:

```json
{
  "name": "azd-project",
  "image": "mcr.microsoft.com/devcontainers/base:bookworm",
  "features": {
    "ghcr.io/devcontainers/features/azure-cli:1": {},
    "ghcr.io/azure/azure-dev/azd:0": { "version": "1.40.2" },
    "ghcr.io/devcontainers/features/docker-in-docker:2": {},
    "ghcr.io/devcontainers/features/node:1": {}
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-azuretools.azure-dev",
        "ms-azuretools.vscode-bicep"
      ]
    }
  },
  "forwardPorts": [3000],
  "postCreateCommand": "azd version"
}
```

Aufgabe der einzelnen Teile:

| Schlüssel | Zweck |
|-----|---------|
| `image` | Das Basisbetriebssystem des Containers |
| `features` | Vorinstallierte Installer – hier: Azure CLI, **azd**, Docker und Node.js |
| `customizations.vscode.extensions` | Installiert die VS-Code-Erweiterungen für azd und Bicep automatisch |
| `forwardPorts` | Gibt den Port deiner App für den Browser frei |
| `postCreateCommand` | Wird einmal nach dem Erstellen des Containers ausgeführt (hier eine einfache Funktionsprüfung) |

> Die Feature-Version (`azd:0`) und die installierte CLI-Version sind unterschiedlich. Lege die `version` Option des Features auf `"1.40.2"` fest, um die CLI-Version zu fixieren; verwende keine CLI-Version als Feature-Tag. Diese Fixierung wurde am 10. Dezember 2026 aktualisiert; die obige Prüfung im November bleibt historisch.

Das Kurs-Repository verwendet das veröffentlichte Python-3.15-/Debian-Bookworm-Entwicklungs-
Image und Node.js 26 LTS. Die Anwendungs-Images wurden separat getestet;
dies bestätigt keinen vollständigen Build für Codespaces oder Dev-Containers-Features.

---

## Schritt 2: Das Feature an die Sprache deiner App anpassen

Tausche das `node` Feature gegen das aus, das deine App verwendet:

```jsonc
// Python project
"ghcr.io/devcontainers/features/python:1": {},

// .NET project
"ghcr.io/devcontainers/features/dotnet:2": {},

// Java project
"ghcr.io/devcontainers/features/java:1": {},

// Go project
"ghcr.io/devcontainers/features/go:1": {}
```

Behalte `docker-in-docker` beim lokalen Erstellen von Images bei. Ein konfigurierter Remote-ACR-Build (`docker.remoteBuild: true`) ist eine Alternative; allein der Host-Typ erfordert nicht immer lokales Docker.

---

## Schritt 3: Öffnen

**In VS Code:**
1. Installiere die **Dev Containers** Erweiterung.
2. Öffne den Projektordner.
3. Klicke auf **In Container erneut öffnen** wenn du dazu aufgefordert wirst, (oder führe *Dev Containers: In Container erneut öffnen*).

**In GitHub Codespaces:**
1. Übertrage das Repository zu GitHub.
2. Klicke auf **Code → Codespaces → Codespace auf main erstellen**.
3. Warte, bis der Container erstellt wurde – azd ist dann im Terminal einsatzbereit.

Wenn der Post-Create-Befehl des Repositorys Python-Pakete aufgrund eines
fehlgeschlagenen TLS-Handshakes nicht herunterladen kann, überprüfe zuerst deine Netzwerkverbindung und die Vorgaben deiner Organisation.
Wenn du dem öffentlichen Tsinghua-PyPI-Spiegel vertraust und ihn verwenden darfst, kannst du
den Befehl einmal im Terminal des Containers erneut ausführen, ohne die Container-
Konfiguration zu ändern:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

Dadurch werden Paketanforderungen an diesen Drittanbieter-Spiegel gesendet und die TLS-
Überprüfung bleibt aktiviert. Dies ist eine freiwillige Ausweichlösung, keine Voraussetzung.

---

## Schritt 4: Im Container bereitstellen

azd ist im Container vorinstalliert, daher funktioniert der übliche Ablauf wie gewohnt:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **Warum `--use-device-code`?** In einem Remote-Container oder Codespace gibt es keinen lokalen Browser, zu dem umgeleitet werden kann. Daher ist die Anmeldung per Gerätecode der zuverlässige Weg. Du gibst einen Code in einem Browser-Tab ein, um die Anmeldung abzuschließen.

---

## Häufige Probleme

| Problem | Lösung |
|---------|-----|
| `azd up` kann kein Image erstellen | Füge das `docker-in-docker` Feature hinzu |
| Die Browseranmeldung hängt in Codespaces | Verwende `azd auth login --use-device-code` |
| Die Tools unterscheiden sich zwischen Teammitgliedern | Fixiere die CLI über die `version` Option des azd-Features und fixiere die Sprachlaufzeiten |
| Die App ist im Browser nicht erreichbar | Füge den Port zu `forwardPorts` |

---

## Zusammenfassung

- Ein Dev Container sorgt dafür, dass deine azd-Toolchain für alle reproduzierbar ist.
- Füge azd, die Azure CLI und Docker über Dev-Container- *Features hinzu*.
- Stimme das Sprach-Feature auf deine App ab und behalte `docker-in-docker` für Container-Hosts bei.
- Verwende die Anmeldung per Gerätecode, wenn du in Codespaces arbeitest.

---

## 🔗 Navigation

| Richtung | Ressource |
|-----------|----------|
| **Zurück** | [Eigene App einbringen](bring-your-own-app.md) |
| **Kapitelstartseite** | [Kapitel 1: Grundlagen und Schnellstart](README.md) |
| **Nächstes Kapitel** | [Kapitel 2: KI-orientierte Entwicklung](../chapter-02-ai-development/README.md) |

## 📖 Verwandte Ressourcen

- [Installation und Einrichtung](installation.md)
- [Spickzettel für Befehle](../../resources/cheat-sheet.md)
- [Offizielle Dev Containers-Spezifikation](https://containers.dev/)
- [azd Dev Container-Feature](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->