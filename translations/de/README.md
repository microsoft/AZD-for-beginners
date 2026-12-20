# AZD für Einsteiger: Ein strukturierter Lernpfad

![AZD für Einsteiger](../../translated_images/de/azdbeginners.5527441dd9f74068.webp) 

[![GitHub-Beobachter](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub-Forks](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub-Sterne](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Automatische Übersetzungen (Immer aktuell)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabisch](../ar/README.md) | [Bengalisch](../bn/README.md) | [Bulgarisch](../bg/README.md) | [Birmanisch (Myanmar)](../my/README.md) | [Chinesisch (Vereinfacht)](../zh-CN/README.md) | [Chinesisch (Traditionell, Hongkong)](../zh-HK/README.md) | [Chinesisch (Traditionell, Macau)](../zh-MO/README.md) | [Chinesisch (Traditionell, Taiwan)](../zh-TW/README.md) | [Kroatisch](../hr/README.md) | [Tschechisch](../cs/README.md) | [Dänisch](../da/README.md) | [Niederländisch](../nl/README.md) | [Estnisch](../et/README.md) | [Finnisch](../fi/README.md) | [Französisch](../fr/README.md) | [Deutsch](./README.md) | [Griechisch](../el/README.md) | [Hebräisch](../he/README.md) | [Hindi](../hi/README.md) | [Ungarisch](../hu/README.md) | [Indonesisch](../id/README.md) | [Italienisch](../it/README.md) | [Japanisch](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreanisch](../ko/README.md) | [Litauisch](../lt/README.md) | [Malaiisch](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalesisch](../ne/README.md) | [Nigerianisches Pidgin](../pcm/README.md) | [Norwegisch](../no/README.md) | [Persisch (Farsi)](../fa/README.md) | [Polnisch](../pl/README.md) | [Portugiesisch (Brasilien)](../pt-BR/README.md) | [Portugiesisch (Portugal)](../pt-PT/README.md) | [Panjabi (Gurmukhi)](../pa/README.md) | [Rumänisch](../ro/README.md) | [Russisch](../ru/README.md) | [Serbisch (Kyrillisch)](../sr/README.md) | [Slowakisch](../sk/README.md) | [Slowenisch](../sl/README.md) | [Spanisch](../es/README.md) | [Suaheli](../sw/README.md) | [Schwedisch](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thailändisch](../th/README.md) | [Türkisch](../tr/README.md) | [Ukrainisch](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamesisch](../vi/README.md)

> **Lieber lokal klonen??**
>
> Dieses Repository enthält Übersetzungen in mehr als 50 Sprachen, wodurch der Download deutlich größer wird. Klone das Repository ohne Übersetzungen mit Sparse-Checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Damit erhältst du alles, was du zum Abschließen des Kurses benötigst – und der Download geht deutlich schneller.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Neues in azd heute

> **Validierungsbaseline der Beispiele (2026-12-10):** Die neueste stabile Kernversion ist
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> In dieser Version werden bei der Ersetzung von Umgebungsvariablen Anführungszeichen und umgekehrte Schrägstriche beibehalten,
> ebenso wie Zeilenumbrüche in Bicep-/und Terraform-Parametern. Bestehende Pipelines sollten erneut ausgeführt werden
> `azd pipeline config` und die generierten Änderungen überprüft werden. Die neue
> `azd infra generate` Unterstützung für Extension-Provider bleibt **eine Vorschau**.
> Siehe den [Validierungsbericht der Beispiele](examples/VALIDATION.md) für die tatsächlich
> überprüften Punkte; eine Release-Überprüfung ist kein Nachweis für eine erfolgreiche Cloudbereitstellung.

### Was die Überprüfung der Dezember-Beispiele für deinen Lernpfad bedeutet

Beginne mit den [vier lokalen Anwendungsbeispielen](examples/README.md), für die
datierte Azure-gestützte Prüfnachweise vorliegen. Auch die Aufrufe für Retail Inventory und Embeddings
wurden erfolgreich getestet, aber die vollständige mehrregionale Retail-Bereitstellung ist weiterhin blockiert;
ihre Container sind Platzhalter und keine funktionierende Multi-Agent-Anwendung.

Das vollständige Bookworm- [Dev-Container-Image](docs/chapter-01-foundation/dev-containers.md)
wird erstellt. Beim standardmäßigen Post-Create-Schritt kam es im Validierungsnetzwerk zu TLS-Fehlern bei der Verbindung mit der öffentlichen PyPI-Instanz;
ein explizit angegebenes, zertifikatsgeprüftes Mirror schloss die Einrichtung ab. Bei zehn festgelegten
externen Repositories wurden 11 von 20 Komponentenerstellungs-/und Testprüfungen abgeschlossen; neun
sind weiterhin blockiert. Diese Ergebnisse bestätigen keine externen Azure-Bereitstellungen.
Nutze den [Lernleitfaden](resources/study-guide.md) für einen Übungspfad und den
[Validierungsbericht](examples/VALIDATION.md) für genaue Nachweise und Einschränkungen.

> 📌 **Foundry: GA-Update (2026-11-09):** Das **`microsoft.foundry` 1.0-Bundle ist allgemein verfügbar**, – angekündigt am [5. November 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Verwende **`azd >= 1.37.0`** und installiere es mit `azd ext install microsoft.foundry`. Folge der Anleitung für [gehostete Agents](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) zur Einrichtung, zum lokalen Testen und zur Bereitstellung. Dieses Update basiert auf veröffentlichten Anleitungen, nicht auf einer Live-Azure-Bereitstellung. Die allgemeine Verfügbarkeit des Bundles bedeutet nicht, dass alle optionalen Funktionen, Erweiterungen oder SDKs allgemein verfügbar sind.

Die Azure Developer CLI unterstützt viele Anwendungstypen, darunter Web-Apps, APIs und KI-Agents, über unterstützte Hosts, Vorlagen und Erweiterungen.

Das bedeutet für dich:

- **Ein GA-Bundle für die Foundry-Entwicklung.** `microsoft.foundry` installiert sieben zentrale Erweiterungen, darunter Agents, Projekte und Agent Inspector. Agent-Code und Bereitstellungseinstellungen bleiben zusammen in `azure.yaml`.
- **Lokal testen und anschließend deinen Code bereitstellen.** Verwende `azd ai agent init --deploy-mode code`, `azd provision`, und `azd ai agent run` um lokale Anforderungen und Antworten zu untersuchen. Verwende anschließend `azd deploy` für einen Remote-Build in Foundry, ohne lokal ein Container-Image erstellen zu müssen.
- **Qualität separat messen.** Installiere **`azure.ai.evaluations`** für `azd ai eval generate`, `init`, und `run start`; es ist nicht im Bundle enthalten. Bewahre geprüfte Datensätze und Bewertungsrubriken zusammen mit deinem Code auf. Für ältere Projekte folge dem [Migrationsleitfaden zu Evaluierung und Optimierung](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Konfiguration in CI/und CD wiederverwenden.** Nach einem erfolgreichen `azd up`konfiguriere eine Pipeline mit `azd pipeline config`. Installiere das Bundle auf dem Runner und bewahre die generierten Authentifizierungs- und Umgebungseinstellungen auf.
- **Einfachere Grundlagen für den Alltag.** In neueren Versionen wurden `azd init` idempotent (und damit sicher wiederholbar gemacht), außerdem werden `azd auth login` veraltete Token automatisch gelöscht und eine hilfreiche `azd tool` Eingabeaufforderung zur Ersteinrichtung hinzugefügt.
- **Der zentrale Workflow hat sich nicht geändert.** Ob du eine Todo-App, einen Microservice oder eine Multi-Agent-KI-Lösung bereitstellst – die Befehle sind dieselben.

> **Hinweis für Aspire-Nutzer:** Microsoft bezeichnet das Produkt jetzt schlicht als **Aspire** (früher „.NET Aspire“). Die Aspire-Unterstützung in azd ist unverändert – nur der Name wurde aktualisiert.

Wenn du azd bereits verwendet hast, ist die KI-Unterstützung eine naheliegende Erweiterung und kein separates Tool oder fortgeschrittener Lernpfad. Wenn du neu anfängst, lernst du einen Workflow kennen, der für alles funktioniert.

---

## 🚀 Was ist die Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** ist ein entwicklerfreundliches Befehlszeilentool, mit dem sich Anwendungen ganz einfach in Azure bereitstellen lassen. Anstatt Dutzende Azure-Ressourcen manuell zu erstellen und miteinander zu verbinden, kannst du ganze Anwendungen mit einem einzigen Befehl bereitstellen.

### Der Zauber von `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

Die Vorlage stellt die Anwendung und die Infrastrukturkonfiguration bereit. Für eine erfolgreiche Bereitstellung sind weiterhin unterstützte Dienste,/Modelle, ausreichende Kontingente und Berechtigungen, korrekte Eingaben und eine Überprüfung der bereitgestellten Anwendung erforderlich. `azd up` macht eine Vorlage nicht automatisch sicher, konform oder produktionsreif.

---

## ❓ Azure Developer CLI vs. Azure CLI: Was ist der Unterschied?

Das ist die häufigste Frage von Einsteigern. Hier die einfache Antwort:

| Funktion | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Zweck** | Einzelne Azure-Ressourcen verwalten | Vollständige Anwendungen bereitstellen |
| **Denkweise** | Infrastrukturorientiert | Anwendungsorientiert |
| **Beispiel** | `az webapp create --name myapp...` | `azd up` |
| **Lernkurve** | Azure-Dienste müssen bekannt sein | Du musst nur deine App kennen |
| **Am besten geeignet für** | DevOps, Infrastruktur | Entwickler, Prototyping |

### Einfacher Vergleich

- **Azure CLI** ist wie ein Werkzeugkasten zum Hausbau – mit Hämmern, Sägen und Nägeln. Du kannst alles bauen, musst dich aber mit dem Bau auskennen.
- **Azure Developer CLI** ist wie einen Bauunternehmer zu beauftragen: Du beschreibst, was du möchtest, und er kümmert sich um den Bau.

### Wann welche CLI verwenden?

| Szenario | Verwende |
|----------|----------|
| „Ich möchte meine Web-App schnell bereitstellen“ | `azd up` |
| „Ich muss nur ein Speicherkonto erstellen“ | `az storage account create` |
| „Ich entwickle eine vollständige KI-Anwendung“ | `azd init --template azure-search-openai-demo` |
| „Ich muss eine bestimmte Azure-Ressource debuggen“ | `az resource show` |
| „Ich möchte in meiner konfigurierten Produktionsumgebung bereitstellen“ | Überprüfe Konfiguration, Zugriff, Kosten und Betriebsfreigaben, bevor du `azd up --environment production` |

### Sie funktionieren zusammen!

AZD und Azure CLI verwenden getrennte Authentifizierungs- und Konfigurationseinstellungen. Verwende `azd auth login` für AZD und `az login` wenn ein Hook oder Diagnosebefehl ausdrücklich Azure CLI benötigt. Du kannst beide verwenden:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Vorlagen in Awesome AZD finden

Fang nicht bei null an! **Awesome AZD** ist die Sammlung der Community mit sofort bereitstellbaren Vorlagen:

| Ressource | Beschreibung |
|----------|-------------|
| 🔗 [**Awesome-AZD-Galerie**](https://azure.github.io/awesome-azd/) | Durchsuche über 200 Vorlagen und stelle sie mit einem Klick bereit |
| 🔗 [**Eine Vorlage einreichen**](https://github.com/Azure/awesome-azd/issues) | Trage deine eigene Vorlage zur Community bei |
| 🔗 [**GitHub-Repository**](https://github.com/Azure/awesome-azd) | Gib dem Projekt einen Stern und entdecke den Quellcode |

### Beliebte KI-Vorlagen aus Awesome AZD

Wähle eine Vorlage in einem eigenen, leeren Verzeichnis aus; die folgenden Befehle sind Alternativen. Das abschließende `.` initialisiert dieses Verzeichnis.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 In 3 Schritten loslegen

Bevor du beginnst, stelle sicher, dass dein Computer für die Vorlage bereit ist, die du bereitstellen möchtest:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Falls eine erforderliche Prüfung fehlschlägt, behebe das Problem zuerst und fahre anschließend mit dem Schnellstart fort.

### Schritt 1: AZD installieren (2 Minuten)

**Windows:**
```powershell
winget install microsoft.azd
```

**macOS:**
```bash
brew tap azure/azd && brew install azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

### Schritt 2: Für AZD anmelden

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Wenn du nicht sicher bist, welche Option du benötigst, folge dem vollständigen Einrichtungsablauf unter [Installation und Einrichtung](docs/chapter-01-foundation/installation.md#authentication-setup).

### Schritt 3: Deine erste App bereitstellen

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Erwartet: HTTP 200 mit `"status": "healthy"`. Eine Meldung über den Abschluss der Bereitstellung
allein ist kein Beweis dafür, dass die Anwendung funktioniert. Die ältere `todo-nodejs-mongo`
Vorlage ist archiviert; verwende für diesen Schnellstart das gepflegte lokale Beispiel.

### Bereinigen (Nicht vergessen!)

```bash
# Review the resources before confirming their removal
azd down
```

Führe die Bereinigung aus dem Verzeichnis des ausgewählten Beispiels aus und überprüfe vor der Bestätigung die genaue Umgebung
und Ressourcengruppe. Verifiziere die Entfernung in Azure; eine übermittelte
Löschanforderung bedeutet nicht, dass tatsächlich gelöscht wurde. Wiederverwendete Foundry-Ressourcen und Retail-ARM
Bereitstellungen erfordern eine eigene [Überprüfung der Bereinigung](examples/README.md#cleanup).
Halte Anmeldedaten, private Konto-/Ressourcenkennungen und Umgebungsdaten
aus Commits, Issues und Pull Requests heraus.

---

## 📚 So verwendest du diesen Kurs

Dieser Kurs ist auf **schrittweises Lernen** ausgelegt – beginne dort, wo du dich sicher fühlst, und arbeite dich weiter vor:

| Deine Erfahrung | Hier starten |
|-----------------|------------|
| **Ganz neu bei Azure** | [Kapitel 1: Grundlagen](#-chapter-1-foundation--quick-start) |
| **Azure-Kenntnisse, neu bei AZD** | [Kapitel 1: Grundlagen](#-chapter-1-foundation--quick-start) |
| **Möchtest KI-Apps bereitstellen** | [Kapitel 2: KI-orientierte Entwicklung](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Möchtest praktische Übungen** | [🎓 Interaktiver Workshop](workshop/README.md) – 3–4-stündiges angeleitetes Lab |
| **Benötigst Produktionsmuster** | [Kapitel 8: Produktion & Unternehmen](#-chapter-8-production--enterprise-patterns) |

### Schnelleinrichtung

1. **Dieses Repository forken**: [![GitHub-Forks](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Klonen**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Hilfe erhalten**: [Azure-Discord-Community](https://discord.com/invite/ByRwuEEgH4)

> **Lieber lokal klonen??**

> Dieses Repository umfasst mehr als 50 Sprachübersetzungen, wodurch die Downloadgröße deutlich zunimmt. Um ohne Übersetzungen zu klonen, verwende Sparse Checkout:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Damit erhältst du alles, was du zum Absolvieren des Kurses benötigst, und der Download ist deutlich schneller.


## Kursübersicht

Beherrsche die Azure Developer CLI (azd) anhand strukturierter Kapitel, die auf schrittweises Lernen ausgelegt sind. **Besonderer Schwerpunkt auf der Bereitstellung von KI-Anwendungen mit Microsoft Foundry-Integration.**

### Warum dieser Kurs für moderne Entwickler unverzichtbar ist

Entwickler, die KI-Workloads bereitstellen, benötigen häufig Unterstützung bei folgenden Themen:
- Komplexe KI-Architekturen mit mehreren Diensten
- Bewährte Methoden für die Bereitstellung von KI in der Produktion  
- Integration und Konfiguration von Azure-KI-Diensten
- Kostenoptimierung für KI-Workloads
- Behebung KI-spezifischer Bereitstellungsprobleme

### Lernziele

Nach Abschluss dieses strukturierten Kurses kannst du:
- **AZD-Grundlagen beherrschen**: Kernkonzepte, Installation und Konfiguration
- **KI-Anwendungen bereitstellen**: AZD mit Microsoft Foundry-Diensten verwenden
- **Infrastructure as Code implementieren**: Azure-Ressourcen mit Bicep-Vorlagen verwalten
- **Bereitstellungen beheben**: Häufige Probleme lösen und Fehler debuggen
- **Für den Produktiveinsatz optimieren**: Sicherheit, Skalierung, Überwachung und Kostenverwaltung
- **Multi-Agent-Lösungen erstellen**: Komplexe KI-Architekturen bereitstellen

## Vor dem Start: Konten, Zugriff und Voraussetzungen

Stelle vor Beginn von Kapitel 1 sicher, dass die folgenden Voraussetzungen erfüllt sind. Die später in diesem Leitfaden beschriebenen Installationsschritte setzen voraus, dass diese Grundlagen bereits eingerichtet sind.

- **Ein Azure-Abonnement**: Du kannst ein vorhandenes Arbeitsabonnement oder dein eigenes Konto verwenden oder eine [kostenlose Testversion](https://aka.ms/azurefreetrial) erstellen, um loszulegen.
- **Berechtigung zum Erstellen von Azure-Ressourcen**: Für die meisten Übungen benötigst du mindestens **Mitwirkenden-** Zugriff auf das Zielabonnement oder die Ressourcengruppe. In einigen Kapiteln wird außerdem vorausgesetzt, dass du Ressourcengruppen, verwaltete Identitäten und RBAC-Zuweisungen erstellen kannst.
- [**Ein GitHub-Konto**](https://github.com): Das ist nützlich, um das Repository zu forken, deine eigenen Änderungen nachzuverfolgen und GitHub Codespaces für den Workshop zu verwenden.
- **Voraussetzungen für die Laufzeit der Vorlagen**: Einige Vorlagen benötigen lokale Tools wie Node.js, Python, Java oder Docker. Führe vor dem Start den Einrichtungsvalidator aus, damit fehlende Tools frühzeitig erkannt werden.
- **Grundlegende Vertrautheit mit dem Terminal**: Du musst kein Experte sein, solltest aber mit dem Ausführen von Befehlen wie `git clone`, `azd auth login`, und `azd up`.

> **Arbeiten mit einem Unternehmensabonnement?**
> Wenn deine Azure-Umgebung von einem Administrator verwaltet wird, bestätige frühzeitig, dass du Ressourcen im Abonnement oder in der Ressourcengruppe bereitstellen kannst, die du verwenden möchtest. Falls nicht, bitte vor dem Start um ein Sandbox-Abonnement oder Mitwirkendenzugriff.

> **Neu bei Azure?**
> Beginne mit deiner eigenen Azure-Testversion oder einem nutzungsbasierten Abonnement unter https://aka.ms/azurefreetrial damit du die Übungen vollständig absolvieren kannst, ohne auf Genehmigungen auf Mandantenebene warten zu müssen.

## 🗺️ Kursübersicht: Schnelle Navigation nach Kapitel

Jedes Kapitel hat eine eigene README-Datei mit Lernzielen, Schnellstarts und Übungen:

| Kapitel | Thema | Lektionen | Dauer | Komplexität |
|---------|-------|---------|----------|------------|
| **[Kap. 1: Grundlagen](docs/chapter-01-foundation/README.md)** | Erste Schritte | [AZD-Grundlagen](docs/chapter-01-foundation/azd-basics.md) &#124; [Installation](docs/chapter-01-foundation/installation.md) &#124; [Erstes Projekt](docs/chapter-01-foundation/first-project.md) | 30–45 Min. | ⭐ |
| **[Kap. 2: KI-Entwicklung](docs/chapter-02-ai-development/README.md)** | KI-orientierte Apps | [Foundry-Integration](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [KI-Agenten](docs/chapter-02-ai-development/agents.md) &#124; [Modellbereitstellung](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Workshop](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1–2 Std. | ⭐⭐ |
| **[Kap. 3: Konfiguration](docs/chapter-03-configuration/README.md)** | Authentifizierung & Sicherheit | [Konfiguration](docs/chapter-03-configuration/configuration.md) &#124; [Authentifizierung & Sicherheit](docs/chapter-03-configuration/authsecurity.md) | 45–60 Min. | ⭐⭐ |
| **[Kap. 4: Infrastruktur](docs/chapter-04-infrastructure/README.md)** | IaC & Bereitstellung | [Bereitstellungsleitfaden](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Bereitstellung](docs/chapter-04-infrastructure/provisioning.md) | 1–1,5 Std. | ⭐⭐⭐ |
| **[Kap. 5: Multi-Agenten](docs/chapter-05-multi-agent/README.md)** | KI-Agentenlösungen | [Einzelhandelsszenario](examples/retail-scenario.md) &#124; [Koordinierungsmuster](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2–3 Std. | ⭐⭐⭐⭐ |
| **[Kap. 6: Vor der Bereitstellung](docs/chapter-06-pre-deployment/README.md)** | Planung & Validierung | [Vorabprüfungen](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Kapazitätsplanung](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU-Auswahl](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 Std. | ⭐⭐ |
| **[Kap. 7: Problembehandlung](docs/chapter-07-troubleshooting/README.md)** | Debuggen & Beheben | [Häufige Probleme](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Debugging](docs/chapter-07-troubleshooting/debugging.md) &#124; [KI-Probleme](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1–1,5 Std. | ⭐⭐ |
| **[Kap. 8: Produktion](docs/chapter-08-production/README.md)** | Unternehmensmuster | [Praktiken für den Produktiveinsatz](docs/chapter-08-production/production-ai-practices.md) | 2–3 Std. | ⭐⭐⭐⭐ |
| **[🎓 Workshop](workshop/README.md)** | Praktisches Lab | [Einführung](workshop/docs/instructions/0-Introduction.md) &#124; [Auswahl](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Validierung](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Zerlegung](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Konfiguration](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Anpassung](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Außerbetriebnahme](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Abschluss](workshop/docs/instructions/7-Wrap-up.md) | 3–4 Std. | ⭐⭐ |

**Gesamtdauer des Kurses:** ~10–14 Stunden | **Kompetenzentwicklung:** Anfänger → produktionsbereit

---

## 📚 Lernkapitel

*Wähle deinen Lernpfad entsprechend deiner Erfahrung und deinen Zielen aus*

### 🚀 Kapitel 1: Grundlagen & Schnellstart
**Voraussetzungen**: Azure-Abonnement, grundlegende Befehlszeilenkenntnisse  
**Dauer**: 30–45 Minuten  
**Komplexität**: ⭐

#### Das lernst du
- Die Grundlagen der Azure Developer CLI verstehen
- AZD auf deiner Plattform installieren
- Deine erste erfolgreiche Bereitstellung

#### Lernressourcen
- **🎯 Hier starten**: [Was ist die Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Theorie**: [AZD-Grundlagen](docs/chapter-01-foundation/azd-basics.md) – Kernkonzepte und Terminologie
- **⚙️ Einrichtung**: [Installation & Einrichtung](docs/chapter-01-foundation/installation.md) – Anleitungen für die jeweilige Plattform
- **🛠️ Praktische Übungen**: [Dein erstes Projekt](docs/chapter-01-foundation/first-project.md) – Schritt-für-Schritt-Anleitung
- **📋 Kurzübersicht**: [Befehls-Spickzettel](resources/cheat-sheet.md)

#### Praktische Übungen
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 Ergebnis des Kapitels**: Eine einfache Webanwendung mit AZD erfolgreich in Azure bereitstellen

**✅ Erfolgskontrolle:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 Zeitaufwand:** 30–45 Minuten  
**📈 Kompetenzniveau danach:** Kann einfache Anwendungen selbstständig bereitstellen

---

### 🤖 Kapitel 2: KI-orientierte Entwicklung (Empfohlen für KI-Entwickler)
**Voraussetzungen**: Kapitel 1 abgeschlossen  
**Dauer**: 1–2 Stunden  
**Komplexität**: ⭐⭐

#### Das lernst du
- Microsoft Foundry-Integration mit AZD
- KI-gestützte Anwendungen bereitstellen
- Konfigurationen für KI-Dienste verstehen

#### Lernressourcen
- **🎯 Hier starten**: [Microsoft Foundry-Integration](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 KI-Agenten**: [Leitfaden zu KI-Agenten](docs/chapter-02-ai-development/agents.md) – Intelligente Agenten mit AZD bereitstellen
- **📖 Muster**: [Bereitstellung von KI-Modellen](docs/chapter-02-ai-development/ai-model-deployment.md) – KI-Modelle bereitstellen und verwalten
- **🛠️ Workshop**: [KI-Workshop-Lab](docs/chapter-02-ai-development/ai-workshop-lab.md) – Deine KI-Lösungen für AZD fit machen
- **🎥 Interaktiver Leitfaden**: [Workshop-Materialien](workshop/README.md) – Browserbasiertes Lernen mit MkDocs * DevContainer-Umgebung
- **📋 Vorlagen**: [Microsoft Foundry-Vorlagen](#featured-microsoft-foundry-templates)
- **📝 Beispiele**: [AZD-Bereitstellungsbeispiele](examples/README.md)

#### Praktische Übungen
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Ergebnis des Kapitels**: Eine KI-gestützte Chat-Anwendung mit RAG-Funktionen bereitstellen und konfigurieren

**✅ Erfolgskontrolle:**
```bash
# After Chapter 2, you should be able to:
azd init --template azure-search-openai-demo .
azd up
# Test the AI chat interface
# Ask questions and get AI-powered responses with sources
# Verify search integration works
azd monitor  # Check Application Insights shows telemetry
azd down --force --purge
```

**📊 Zeitaufwand:** 1–2 Stunden  
**📈 Kompetenzniveau danach:** Kann KI-Lernanwendungen bereitstellen und zusätzliche Anforderungen für den Produktiveinsatz erkennen
**💰 Kostenbewusstsein:** Verstehe die $80-150/monatlichen Entwicklungskosten, $300-3500/monatlichen Produktionskosten

#### 💰 Kostenaspekte bei KI-Bereitstellungen

**Entwicklungsumgebung (Geschätzt $80-150/pro Monat):**
- Microsoft Foundry-Modelle (Nutzungsbasierte Abrechnung): $0-50/pro Monat (abhängig von der Token-Nutzung)
- KI-Suche (Basic-Tarif): $75/pro Monat
- Container Apps (Verbrauch): $0-20/pro Monat
- Speicher (Standard): $1-5/pro Monat

**Produktionsumgebung (Geschätzt $300-3,500+/pro Monat):**
- Microsoft Foundry-Modelle (PTU für konstante Leistung): $3,000+/pro Monat ODER nutzungsbasierte Abrechnung bei hohem Volumen
- KI-Suche (Standardtarif): $250/pro Monat
- Container Apps (Dediziert): $50-100/pro Monat
- Application Insights: $5-50/pro Monat
- Speicher (Premium): $10-50/pro Monat

**💡 Tipps zur Kostenoptimierung:**
- Prüfe die Preise für die Modellinferenz und kontospezifische Gutschriften; Azure OpenAI beinhaltet keine allgemein verfügbare monatliche Freikontingent von 50.000 Token
- Führe `azd down` aus, um nicht mehr benötigte Ressourcen zu löschen, nachdem du die ausgewählte Umgebung überprüft hast
- Beginne mit nutzungsbasierter Abrechnung und wechsle nur für den Produktiveinsatz zu PTU
- Verwende `azd provision --preview` zum Prüfen der geplanten Infrastruktur und ermittle anschließend die Kosten der resultierenden Ressourcen mit dem Azure-Preisrechner
- Aktiviere die automatische Skalierung: Bezahle nur für die tatsächliche Nutzung

**Kostenüberwachung:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Kapitel 3: Konfiguration & Authentifizierung
**Voraussetzungen**: Kapitel 1 abgeschlossen  
**Dauer**: 45–60 Minuten  
**Komplexität**: ⭐⭐

#### Das lernst du
- Umgebungen konfigurieren und verwalten
- Bewährte Verfahren für Authentifizierung und Sicherheit
- Ressourcen benennen und organisieren

#### Lernressourcen
- **📖 Konfiguration**: [Konfigurationsleitfaden](docs/chapter-03-configuration/configuration.md) - Umgebung einrichten
- **🔐 Sicherheit**: [Authentifizierungsmuster und verwaltete Identität](docs/chapter-03-configuration/authsecurity.md) - Authentifizierungsmuster
- **📝 Beispiele**: [Datenbank-App-Beispiel](examples/database-app/README.md) - AZD-Datenbankbeispiele

#### Praktische Übungen
- Mehrere Umgebungen konfigurieren (Entwicklung, Staging, Produktion)
- Authentifizierung mit verwalteter Identität einrichten
- Umgebungsspezifische Konfigurationen implementieren

**💡 Lernergebnis des Kapitels**: Mehrere Umgebungen mit geeigneter Authentifizierung und Sicherheit verwalten

---

### 🏗️ Kapitel 4: Infrastruktur als Code und Bereitstellung
**Voraussetzungen**: Kapitel 1–3 abgeschlossen  
**Dauer**: 1–1,5 Stunden  
**Komplexität**: ⭐⭐⭐

#### Das lernst du
- Fortgeschrittene Bereitstellungsmuster
- Infrastruktur als Code mit Bicep
- Strategien zur Ressourcenbereitstellung

#### Lernressourcen
- **📖 Bereitstellung**: [Bereitstellungsleitfaden](docs/chapter-04-infrastructure/deployment-guide.md) - Vollständige Workflows
- **🏗️ Bereitstellung**: [Ressourcen bereitstellen](docs/chapter-04-infrastructure/provisioning.md) - Azure-Ressourcenverwaltung
- **📝 Beispiele**: [Container-App-Beispiel](../../examples/container-app) - Containerisierte Bereitstellungen

#### Praktische Übungen
- Benutzerdefinierte Bicep-Vorlagen erstellen
- Anwendungen mit mehreren Diensten bereitstellen
- Blue-Green-Bereitstellungsstrategien implementieren

**💡 Lernergebnis des Kapitels**: Komplexe Anwendungen mit mehreren Diensten mithilfe benutzerdefinierter Infrastrukturvorlagen bereitstellen

---

### 🎯 Kapitel 5: KI-Lösungen mit mehreren Agenten (Fortgeschritten)
**Voraussetzungen**: Kapitel 1–2 abgeschlossen  
**Dauer**: 2–3 Stunden  
**Komplexität**: ⭐⭐⭐⭐

#### Das lernst du
- Architekturmuster für mehrere Agenten
- Orchestrierung und Koordination von Agenten
- Produktionsreife KI-Bereitstellungen

#### Lernressourcen
- **🤖 Vorgestellter Entwurf**: [Multi-Agent-Lösung für den Einzelhandel](examples/retail-scenario.md) - Architekturentwurf, keine vollständige Anwendung
- **🛠️ ARM-Vorlagen**: [ARM-Vorlagenpaket](../../examples/retail-multiagent-arm-template) - Infrastrukturgerüst; Voraussetzungen und fehlende Anwendungskomponenten prüfen
- **📖 Architektur**: [Koordinationsmuster für mehrere Agenten](docs/chapter-06-pre-deployment/coordination-patterns.md) - Muster

#### Praktische Übungen
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Lernergebnis des Kapitels**: Das Design mit mehreren Agenten verstehen und erkennen, welche Implementierungs-, Validierungs- und Betriebsarbeiten über ein Infrastrukturgerüst hinaus erforderlich sind

---

### 🔍 Kapitel 6: Validierung und Planung vor der Bereitstellung
**Voraussetzungen**: Kapitel 4 abgeschlossen  
**Dauer**: 1 Stunde  
**Komplexität**: ⭐⭐

#### Das lernst du
- Kapazitätsplanung und Ressourcenvalidierung
- Strategien zur SKU-Auswahl
- Vorabprüfungen und Automatisierung

#### Lernressourcen
- **📊 Planung**: [Kapazitätsplanung](docs/chapter-06-pre-deployment/capacity-planning.md) - Ressourcenvalidierung
- **💰 Auswahl**: [SKU-Auswahl](docs/chapter-06-pre-deployment/sku-selection.md) - Kostengünstige Optionen
- **✅ Validierung**: [Vorabprüfungen](docs/chapter-06-pre-deployment/preflight-checks.md) - Automatisierte Skripts

#### Praktische Übungen
- Skripts zur Kapazitätsvalidierung ausführen
- SKU-Auswahl im Hinblick auf Kosten optimieren
- Automatisierte Prüfungen vor der Bereitstellung implementieren

**💡 Lernergebnis des Kapitels**: Bereitstellungen vor ihrer Ausführung validieren und optimieren

---

### 🚨 Kapitel 7: Problembehandlung und Debugging
**Voraussetzungen**: Beliebiges Kapitel zur Bereitstellung abgeschlossen  
**Dauer**: 1–1,5 Stunden  
**Komplexität**: ⭐⭐

#### Das lernst du
- Systematische Ansätze zur Fehlersuche
- Häufige Probleme und Lösungen
- KI-spezifische Problembehandlung

#### Lernressourcen
- **🔧 Häufige Probleme**: [Häufige Probleme](docs/chapter-07-troubleshooting/common-issues.md) - FAQ und Lösungen
- **🕵️ Debugging**: [Debugging-Leitfaden](docs/chapter-07-troubleshooting/debugging.md) - Schrittweise Strategien
- **🤖 KI-Probleme**: [KI-spezifische Problembehandlung](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Probleme mit KI-Diensten

#### Praktische Übungen
- Fehler bei Bereitstellungen diagnostizieren
- Authentifizierungsprobleme beheben
- Konnektivität von KI-Diensten debuggen

**💡 Lernergebnis des Kapitels**: Häufige Probleme bei Bereitstellungen selbstständig diagnostizieren und beheben

---

### 🏢 Kapitel 8: Muster für Produktion und Unternehmen
**Voraussetzungen**: Kapitel 1–4 abgeschlossen  
**Dauer**: 2–3 Stunden  
**Komplexität**: ⭐⭐⭐⭐

#### Das lernst du
- Strategien für Produktionsbereitstellungen
- Sicherheitsmuster für Unternehmen
- Überwachung und Kostenoptimierung

#### Lernressourcen
- **🏭 Produktion**: [Bewährte Verfahren für KI in der Produktion](docs/chapter-08-production/production-ai-practices.md) - Unternehmensmuster
- **📝 Beispiele**: [Microservices-Beispiel](../../examples/microservices) - Komplexe Architekturen
- **📊 Überwachung**: [Integration von Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - Überwachung

#### Praktische Übungen
- Sicherheitsmuster für Unternehmen implementieren
- Umfassende Überwachung einrichten
- Mit geeigneter Governance in der Produktionsumgebung bereitstellen

**💡 Lernergebnis des Kapitels**: Unternehmensreife Anwendungen mit umfassenden Produktionsfunktionen bereitstellen

---

## 🎓 Workshop-Übersicht: Praxisnahes Lernerlebnis

> **⚠️ WORKSHOP-STATUS: In aktiver Entwicklung**  
> Die Workshop-Materialien werden derzeit entwickelt und überarbeitet. Die Kernmodule sind funktionsfähig, einige fortgeschrittene Abschnitte sind jedoch noch unvollständig. Wir arbeiten aktiv daran, alle Inhalte fertigzustellen. [Fortschritt verfolgen →](workshop/README.md)

### Interaktive Workshop-Materialien
**Umfassendes praxisnahes Lernen mit browserbasierten Tools und angeleiteten Übungen**

Unsere Workshop-Materialien bieten ein strukturiertes, interaktives Lernerlebnis, das den kapitelbasierten Lehrplan oben ergänzt. Der Workshop eignet sich sowohl für selbstständiges Lernen als auch für von Kursleitenden geleitete Sitzungen.

#### 🛠️ Workshop-Funktionen
- **Browserbasierte Oberfläche**: Vollständiger, mit MkDocs erstellter Workshop mit Such-, Kopier- und Designfunktionen
- **Integration mit GitHub Codespaces**: Entwicklungsumgebung mit einem Klick einrichten
- **Strukturierter Lernpfad**: Angeleitete Übungen in 8 Modulen (Insgesamt 3–4 Stunden)
- **Schrittweise Methodik**: Einführung → Auswahl → Validierung → Analyse → Konfiguration → Anpassung → Abbau → Abschluss
- **Interaktive DevContainer-Umgebung**: Vorkonfigurierte Tools und Abhängigkeiten

#### 📚 Aufbau der Workshop-Module
Der Workshop folgt einer **schrittweisen Methodik mit 8 Modulen** die dich von der Erkundung bis zur souveränen Bereitstellung führt:

| Modul | Thema | Deine Aufgaben | Dauer |
|--------|-------|----------------|----------|
| **0. Einführung** | Workshop-Übersicht | Lernziele, Voraussetzungen und Workshop-Aufbau verstehen | 15 Min. |
| **1. Auswahl** | Vorlagensuche | AZD-Vorlagen erkunden und die passende KI-Vorlage für dein Szenario auswählen | 20 Min. |
| **2. Validierung** | Bereitstellen und überprüfen | Die Vorlage mit `azd up` bereitstellen und überprüfen, ob die Infrastruktur funktioniert | 30 Min. |
| **3. Analyse** | Aufbau verstehen | GitHub Copilot verwenden, um die Vorlagenarchitektur, Bicep-Dateien und Codeorganisation zu erkunden | 30 Min. |
| **4. Konfiguration** | azure.yaml im Detail | Konfiguration, Lebenszyklushooks und Umgebungsvariablen beherrschen `azure.yaml` 30 Min. | 5. Anpassung |
| **Gestalte die Lösung nach deinen Wünschen** | KI-Suche, Tracing und Evaluierung aktivieren und die Lösung an dein Szenario anpassen | 45 Min. | 6. Abbau |
| **Bereinigen** | Ressourcen sicher mit | außer Betrieb nehmen `azd down --purge` | 15 Min. |
| **7. Abschluss** | Nächste Schritte | Erfolge und zentrale Konzepte wiederholen und den eigenen Lernweg fortsetzen | 15 Min. |

**Workshop-Ablauf:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Mit dem Workshop beginnen
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Lernergebnisse des Workshops
Nach Abschluss des Workshops können die Teilnehmenden:
- **Produktionsreife KI-Anwendungen bereitstellen**: AZD mit Microsoft Foundry-Diensten verwenden
- **Architekturen mit mehreren Agenten beherrschen**: Koordinierte KI-Agentenlösungen implementieren
- **Bewährte Sicherheitsverfahren umsetzen**: Authentifizierung und Zugriffskontrolle konfigurieren
- **Für Skalierung optimieren**: Kostengünstige und leistungsfähige Bereitstellungen entwerfen
- **Probleme bei Bereitstellungen beheben**: Häufige Probleme selbstständig lösen

#### 📖 Workshop-Ressourcen
- **🎥 Interaktiver Leitfaden**: [Workshop-Materialien](workshop/README.md) - Browserbasierte Lernumgebung
- **📋 Anleitungen zu den einzelnen Modulen**:
  - [0. Einführung](workshop/docs/instructions/0-Introduction.md) - Workshop-Übersicht und Ziele
  - [1. Auswahl](workshop/docs/instructions/1-Select-AI-Template.md) - KI-Vorlagen finden und auswählen
  - [2. Validierung](workshop/docs/instructions/2-Validate-AI-Template.md) - Vorlagen bereitstellen und überprüfen
  - [3. Analyse](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Vorlagenarchitektur erkunden
  - [4. Konfiguration](workshop/docs/instructions/4-Configure-AI-Template.md) - azure.yaml beherrschen
  - [5. Anpassung](workshop/docs/instructions/5-Customize-AI-Template.md) - An das eigene Szenario anpassen
  - [6. Abbau](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Ressourcen bereinigen
  - [7. Abschluss](workshop/docs/instructions/7-Wrap-up.md) - Rückblick und nächste Schritte
- **🛠️ KI-Workshop-Labor**: [KI-Workshop-Labor](docs/chapter-02-ai-development/ai-workshop-lab.md) - KI-orientierte Übungen
- **💡 Schnellstart**: [Workshop-Einrichtungsleitfaden](workshop/README.md#browser-based-guide) - Umgebungskonfiguration

**Ideal für**: Unternehmensschulungen, Hochschulkurse, selbstständiges Lernen und Entwickler-Bootcamps.

---

## 📖 Vertiefung: AZD-Funktionen

Über die Grundlagen hinaus bietet AZD leistungsstarke Funktionen für Produktionsbereitstellungen:

- **Vorlagenbasierte Bereitstellungen** - Vorgefertigte Vorlagen für gängige Anwendungsmuster verwenden
- **Infrastruktur als Code** - Azure-Ressourcen mit Bicep oder Terraform verwalten  
- **Integrierte Workflows** - Anwendungen nahtlos bereitstellen, veröffentlichen und überwachen
- **Entwicklerfreundlich** - Auf Entwicklerproduktivität und Benutzererfahrung ausgelegt

### **AZD + Microsoft Foundry: Ideal für KI-Bereitstellungen**

**Warum AZD für KI-Lösungen?** AZD begegnet den größten Herausforderungen von KI-Entwicklern:

- **KI-fertige Vorlagen** - Vorkonfigurierte Vorlagen für Microsoft Foundry Models, Azure AI Services und ML-Workloads
- **Sichere KI-Bereitstellungen** - Integrierte Sicherheitsmuster für KI-Dienste, API-Schlüssel und Modellendpunkte  
- **KI-Muster für den Produktiveinsatz** - Bewährte Verfahren für skalierbare, kostengünstige Bereitstellungen von KI-Anwendungen
- **Durchgängige KI-Workflows** - Von der Modellentwicklung bis zur Produktionsbereitstellung mit geeigneter Überwachung
- **Kostenoptimierung** - Intelligente Ressourcenzuweisung und Skalierungsstrategien für KI-Workloads
- **Microsoft Foundry-Integration** - Nahtlose Verbindung mit dem Modellkatalog und den Endpunkten von Microsoft Foundry

---

## 🎯 Vorlagen- und Beispielbibliothek

### Vorgestellt: Microsoft Foundry-Vorlagen
**Hier starten, wenn du KI-Anwendungen bereitstellst!**

> **Hinweis:** Diese Vorlagen veranschaulichen verschiedene KI-Muster. Einige stammen aus externen Azure Samples, andere sind lokale Implementierungen.

| Vorlage | Kapitel | Komplexität | Dienste | Typ |
|----------|---------|------------|----------|------|
| [**Mit KI-Chat loslegen**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Kapitel 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Extern |
| [**Mit KI-Agenten loslegen**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Kapitel 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Extern |
| [**Azure Search + OpenAI-Demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Kapitel 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (Standard) + Storage | Extern |
| [**OpenAI-Chat-App-Schnellstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Kapitel 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Extern |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Kapitel 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Extern |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Kapitel 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Extern |
| [**Multi-Agent-Lösung für den Einzelhandel**](examples/retail-scenario.md) | Kapitel 5 | ⭐⭐⭐⭐ | Vorgeschlagene Architektur und Infrastrukturgerüst; die Anwendungsimplementierung ist erforderlich | **Lokaler Entwurf** |

### Vorgestellt: Vollständige Lernszenarien
**Lernvorlagen den Kapiteln zugeordnet; Status der jeweiligen Upstream-Projekte überprüfen**

Die `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, und `contoso-chat` Repositories wurden **archiviert**
als dies am 10. Dezember 2026 überprüft wurde. Die folgenden Links sind historische Verweise,
keine aktuellen Empfehlungen für Bereitstellungen. Verwende die
[lokalen Anwendungen](examples/README.md) oder eine aktive Vorlage, deren Voraussetzungen
du geprüft hast. Keine externe Vorlage ist hier als produktionsreif zertifiziert.

| Vorlage | Lernkapitel | Komplexität | Wichtige Lerninhalte |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Kapitel 2 | ⭐ | Grundlegende Muster für die KI-Bereitstellung |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Kapitel 2 | ⭐⭐ | RAG-Implementierung mit Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Kapitel 2 | ⭐⭐ | Agentengestützter Chat und beispielspezifische Evaluierungstests |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Kapitel 5 | ⭐⭐⭐ | Agentenframework und Funktionsaufrufe |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Kapitel 8 | ⭐⭐⭐ | KI-Orchestrierung für Unternehmen |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Kapitel 5 | ⭐⭐⭐⭐ | Multi-Agenten-Architektur mit Kunden- und Bestandsagenten |

### Lernen anhand von Beispielen

> **📌 Lokale vs. externe Beispiele:**  
> **Lokale Beispiele** (in diesem Repository) = Lies die README des Beispiels, um den Implementierungsstatus und die Voraussetzungen zu prüfen
> **Externe Beispiele** (Azure-Beispiele) = Klone die verknüpften Repositorys

#### Lokale Beispiele (Sofort einsatzbereit)
- [**Multi-Agentenlösung für den Einzelhandel**](examples/retail-scenario.md) - Architekturentwurf mit ARM-Infrastrukturgerüst
  - Vorgeschlagene Rollen für Kunden- und Bestandsagenten
  - Überwachung, Evaluierung und Anwendungscode müssen implementiert und überprüft werden
  - Das Bereitstellen von Ressourcen allein ergibt keine funktionsfähige Einzelhandelsanwendung

#### Lokale Beispiele – Containeranwendungen (Kapitel 2–5)
**Umfassende Beispiele für die Containerbereitstellung in diesem Repository:**
- [**Beispiele für Container-Apps**](examples/container-app/README.md) - Vollständige Anleitung für containerisierte Bereitstellungen
  - [Einfache Flask-API](../../examples/container-app/simple-flask-api) - Grundlegende REST-API mit Skalierung auf null
  - [Microservices-Architektur](../../examples/container-app/microservices) - Lernbeispiel mit zwei Diensten; zusätzliche Maßnahmen sind für den Produktionseinsatz erforderlich
  - Schnellstart-, Produktions- und erweiterte Bereitstellungsmuster
  - Anleitungen zu Überwachung, Sicherheit und Kostenoptimierung

#### Externe Beispiele – Einfache Anwendungen (Kapitel 1–2)
**Historische Verweise und ein aktives Containerbeispiel (Status vor der Verwendung prüfen):**
- [Einfache Web-App – Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Grundlegende Bereitstellungsmuster
- [Statische Website – React-SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Bereitstellung statischer Inhalte
- [Container-App – Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - Bereitstellung einer REST-API

#### Externe Beispiele – Datenbankintegration (Kapitel 3–4)  
- [Datenbank-App – C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Muster für die Datenbankverbindung
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Serverloser Datenworkflow

#### Externe Beispiele – Erweiterte Muster (Kapitel 4–8)
- [Java-Microservices](https://github.com/Azure-Samples/java-microservices-aca-lab) - Architekturen mit mehreren Diensten
- [Container-Apps-Aufträge](https://github.com/Azure-Samples/container-apps-jobs) - Hintergrundverarbeitung  
- [Unternehmensweite ML-Pipeline](https://github.com/Azure/mlops-v2) - MLOps-Referenzmuster; keine direkt einsetzbare AZD-Vorlage

### Sammlungen externer Vorlagen
- [**Offizielle AZD-Vorlagengalerie**](https://azure.github.io/awesome-azd/) - Zusammenstellung offizieller Vorlagen und Community-Vorlagen
- [**Azure Developer CLI-Vorlagen**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learn-Dokumentation zu Vorlagen
- [**Beispielverzeichnis**](examples/README.md) - Lokale Lernbeispiele mit ausführlichen Erläuterungen

---

## 📚 Lernressourcen und Referenzen

### Kurzübersichten
- [**Befehlsübersicht**](resources/cheat-sheet.md) - Wichtige azd-Befehle, nach Kapiteln geordnet
- [**Glossar**](resources/glossary.md) - Azure- und azd-Begriffe  
- [**FAQ**](resources/faq.md) - Häufige Fragen, nach Lernkapiteln geordnet
- [**Lernleitfaden**](resources/study-guide.md) - Umfassende Übungsaufgaben

### Praktische Workshops
- [**KI-Workshop-Labor**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Mach deine KI-Lösungen mit AZD bereitstellbar (2–3 Stunden)
- [**Interaktiver Workshop**](workshop/README.md) - Angeleitete Übungen in 8 Modulen mit MkDocs und GitHub Codespaces
  - Ablauf: Einführung → Auswahl → Validierung → Analyse → Konfiguration → Anpassung → Abbau → Abschluss

### Externe Lernressourcen
- [Dokumentation zu Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure-Preisrechner](https://azure.microsoft.com/pricing/calculator/)
- [Azure-Status](https://status.azure.com/)

### KI-Agenten-Skills für deinen Editor
- [**Microsoft Azure Skills auf skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 offene Agenten-Skills für Azure KI, Foundry, Bereitstellung, Diagnose, Kostenoptimierung und mehr. Installiere sie in GitHub Copilot, Cursor, Claude Code oder einem beliebigen unterstützten Agenten:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Kurzanleitung zur Problembehandlung

**Häufige Probleme von Einsteigern und sofortige Lösungen:**

<details>
<summary><strong>❌ „azd: command not found“</strong></summary>

```bash
# Install AZD first
# Windows (PowerShell):
winget install microsoft.azd

# macOS:
brew tap azure/azd && brew install azd

# Linux:
curl -fsSL https://aka.ms/install-azd.sh | bash

# Verify installation
azd version
```
</details>

<details>
<summary><strong>❌ „No subscription found“ oder „Subscription not set“</strong></summary>

```bash
# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id-or-name>"

# Set for AZD environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# Verify
az account show
```
</details>

<details>
<summary><strong>❌ „InsufficientQuota“ oder „Quota exceeded“</strong></summary>

```bash
# Try different Azure region
azd env set AZURE_LOCATION "westus2"
azd up

# Or use smaller SKUs in development
# Edit infra/main.parameters.json:
{
  "sku": "B1"  // Instead of "P1V2"
}
```
</details>

<details>
<summary><strong>❌ „azd up“ schlägt während der Ausführung fehl</strong></summary>

```bash
# Option 1: Inspect the error and retry after correcting its cause
azd show
azd up --debug

# Option 2: Just fix infrastructure
azd provision

# Option 3: Check detailed status
azd show

# Option 4: Check logs in Azure Monitor
azd monitor --logs
```
</details>

<details>
<summary><strong>❌ „Authentication failed“ oder „Token expired“</strong></summary>

```bash
# Re-authenticate for AZD
azd auth logout
azd auth login

# Optional: refresh Azure CLI too if you are running az commands
az logout
az login

# Verify authentication
az account show
```
</details>

<details>
<summary><strong>❌ „Resource already exists“ oder Namenskonflikte</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ Die Vorlagenbereitstellung dauert zu lange</strong></summary>

**Übliche Wartezeiten:**
- Einfache Web-App: 5–10 Minuten
- App mit Datenbank: 10–15 Minuten
- KI-Anwendungen: 15–25 Minuten (Die OpenAI-Bereitstellung dauert lange)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ „Permission denied“ oder „Forbidden“</strong></summary>

```bash
# Check your Azure role
az role assignment list --assignee $(az account show --query user.name -o tsv)

# You need at least "Contributor" role
# Ask your Azure admin to grant:
# - Contributor (for resources)
# - User Access Administrator (for role assignments)
```
</details>

<details>
<summary><strong>❌ URL der bereitgestellten Anwendung nicht auffindbar</strong></summary>

```bash
# Show all service endpoints
azd show

# Or open Azure Portal
azd monitor

# Check specific service
azd env get-values
# Look for *_URL variables
```
</details>

### 📚 Umfassende Ressourcen zur Problembehandlung

- **Leitfaden zu häufigen Problemen:** [Ausführliche Lösungen](docs/chapter-07-troubleshooting/common-issues.md)
- **KI-spezifische Probleme:** [KI-Problembehandlung](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Debugging-Leitfaden:** [Schrittweises Debugging](docs/chapter-07-troubleshooting/debugging.md)
- **Hilfe erhalten:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Kursabschluss und Zertifizierung

### Fortschrittsverfolgung
Verfolge deinen Lernfortschritt in den einzelnen Kapiteln:

- [ ] **Kapitel 1**: Grundlagen und Schnellstart ✅
- [ ] **Kapitel 2**: KI-orientierte Entwicklung ✅  
- [ ] **Kapitel 3**: Konfiguration und Authentifizierung ✅
- [ ] **Kapitel 4**: Infrastructure as Code und Bereitstellung ✅
- [ ] **Kapitel 5**: KI-Lösungen mit mehreren Agenten ✅
- [ ] **Kapitel 6**: Validierung und Planung vor der Bereitstellung ✅
- [ ] **Kapitel 7**: Problembehandlung und Debugging ✅
- [ ] **Kapitel 8**: Muster für Produktion und Unternehmen ✅

### Lernkontrolle
Überprüfe nach Abschluss jedes Kapitels dein Wissen, indem du:
1. **Praktische Übung**: die praktische Bereitstellung des Kapitels abschließt
2. **Wissensüberprüfung**: den FAQ-Bereich für dein Kapitel durchgehst
3. **Community-Diskussion**: deine Erfahrungen im Azure Discord teilst
4. **Nächstes Kapitel**: zur nächsten Komplexitätsstufe übergehst

### Vorteile des Kursabschlusses
Nach Abschluss aller Kapitel verfügst du über:
- **Produktionserfahrung**: Bereitstellung echter KI-Anwendungen in Azure
- **Berufliche Kompetenzen**: Bereitstellungsfähigkeiten auf Unternehmensniveau  
- **Anerkennung in der Community**: Aktive Mitgliedschaft in der Azure-Entwicklercommunity
- **Beruflicher Aufstieg**: Gefragte Expertise in AZD und der KI-Bereitstellung

---

## 🤝 Community und Support

### Hilfe und Support erhalten
- **Technische Probleme**: [Fehler melden und Funktionen vorschlagen](https://github.com/microsoft/azd-for-beginners/issues)
- **Fragen zum Lernen**: [Microsoft Azure Discord-Community](https://discord.gg/microsoft-azure) und [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **KI-spezifische Hilfe**: Tritt bei: [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Dokumentation**: [Offizielle Dokumentation zu Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Einblicke aus der Community im Microsoft Foundry Discord

**Von der Community diskutierte Themen:**
- Bereitstellungen mit mehreren Diensten, Anmeldeinformationsverwaltung und Produktionsreife
- KI-spezifische Vorlagen, Anleitungen zur Problembehandlung und bewährte Methoden

**Tritt unserer Community bei, um:**
- deine Erfahrungen mit AZD + KI zu teilen und Hilfe zu erhalten
- frühen Zugriff auf neue KI-Vorlagen zu erhalten
- zu bewährten Methoden für die KI-Bereitstellung beizutragen
- die künftige Entwicklung von KI- und AZD-Funktionen mitzugestalten

### Zum Kurs beitragen
Wir freuen uns über Beiträge! Bitte lies unseren [Leitfaden für Beiträge](CONTRIBUTING.md) für Einzelheiten zu:
- **Inhaltsverbesserungen**: Bestehende Kapitel und Beispiele verbessern
- **Neue Beispiele**: Praxisnahe Szenarien und Vorlagen hinzufügen  
- **Übersetzung**: Zur Unterstützung mehrsprachiger Inhalte beitragen
- **Fehlerberichte**: Genauigkeit und Verständlichkeit verbessern
- **Community-Standards**: Unsere inklusiven Community-Richtlinien befolgen

---

## 📄 Kursinformationen

### Lizenz
Dieses Projekt steht unter der MIT-Lizenz – siehe die Datei [LICENSE](../../LICENSE) für Einzelheiten.

### Verwandte Microsoft-Lernressourcen

Unser Team erstellt weitere umfassende Lernkurse:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j für Einsteiger](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js für Einsteiger](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain für Einsteiger](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agents
[![AZD für Einsteiger](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge-KI für Einsteiger](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP für Einsteiger](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![KI-Agenten für Einsteiger](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generative-KI-Reihe
[![Generative KI für Einsteiger](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generative KI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generative KI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generative KI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Grundlagenkurse
[![ML für Einsteiger](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Data Science für Einsteiger](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![KI für Einsteiger](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cybersicherheit für Einsteiger](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Webentwicklung für Einsteiger](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT für Einsteiger](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR-Entwicklung für Einsteiger](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot-Reihe
[![Copilot für KI-gestütztes Programmieren im Team](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot für C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot-Abenteuer](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Kursnavigation

**🚀 Bereit, mit dem Lernen zu beginnen?**

**Anfänger**: Beginnen Sie mit [Kapitel 1: Grundlagen & Schnellstart](#-chapter-1-foundation--quick-start)  
**KI-Entwickler**: Springen Sie zu [Kapitel 2: KI-orientierte Entwicklung](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Erfahrene Entwickler**: Beginnen Sie mit [Kapitel 3: Konfiguration & Authentifizierung](#️-chapter-3-configuration--authentication)

**Nächste Schritte**: [Kapitel 1 beginnen – AZD-Grundlagen](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->