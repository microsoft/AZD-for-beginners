# 1. Eine Vorlage auswählen

> [!TIP]
> **Am Ende dieses Moduls können Sie:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. Eine Analogie zum Bauen

Eine moderne, für Unternehmen geeignete KI-Anwendung zu entwickeln _von Grund auf_ kann überwältigend sein. Es ist ein bisschen so, als würde man sein neues Haus ganz allein Stein für Stein bauen. Ja, das ist möglich! aber nicht der effektivste Weg, um das gewünschte Ergebnis zu erzielen! 

Stattdessen beginnen wir oft mit einem vorhandenen _Entwurfsplan_, und passen ihn gemeinsam mit einem Architekten an unsere persönlichen Anforderungen an. Genau so geht man auch bei der Entwicklung intelligenter Anwendungen vor. Zuerst sucht man eine geeignete Architektur, die zum eigenen Problem passt. Dann passt man die Lösung gemeinsam mit einem Lösungsarchitekten an das jeweilige Szenario an und entwickelt sie weiter.

Aber wo finden wir solche Entwurfspläne? Und wie finden wir einen Architekten, der uns beibringt, wie wir diese Pläne selbst anpassen und bereitstellen können? In diesem Workshop beantworten wir diese Fragen und stellen Ihnen drei Technologien vor:

1. [Azure Developer CLI](https://aka.ms/azd) – ein Open-Source-Tool, das den Entwicklerweg von der lokalen Entwicklung (Build) bis zur Bereitstellung in der Cloud (Ship).
1. [Microsoft Foundry Templates](https://ai.azure.com/templates) – standardisierte Open-Source-Repositories mit Beispielcode, Infrastruktur- und Konfigurationsdateien für die Bereitstellung einer KI-Lösungsarchitektur.
1. [GitHub Copilot Agent Mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) – ein auf Azure-Wissen gestützter Programmieragent, der uns dabei unterstützt, uns in der Codebasis zurechtzufinden und Änderungen in natürlicher Sprache vorzunehmen.

Mit diesen Tools können wir nun die passende Vorlage _finden_ , sie _bereitstellen_ , um ihre Funktionsfähigkeit zu überprüfen, und sie _anpassen_ , damit sie unseren spezifischen Szenarien entspricht. Sehen wir uns nun an, wie das funktioniert.


---

## 2. Azure Developer CLI

Die [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (oder `azd`) ist ein Open-Source-Kommandozeilentool, das Ihren Weg vom Code bis zur Cloud mit einer Reihe entwicklerfreundlicher Befehle beschleunigen kann, die in Ihrer IDE (Entwicklungs-) und CI-/CD- (DevOps-) Umgebungen einheitlich funktionieren.

Mit `azd`kann Ihr Bereitstellungsprozess ganz einfach sein:

- `azd init` – Initialisiert ein neues KI-Projekt auf Grundlage einer vorhandenen AZD-Vorlage.
- `azd up` – Stellt die Infrastruktur bereit und deployt Ihre Anwendung in einem Schritt.
- `azd monitor` – Bietet Echtzeitüberwachung und Diagnose für Ihre bereitgestellte Anwendung.
- `azd pipeline config` – Richtet CI-/CD-Pipelines ein, um die Bereitstellung in Azure zu automatisieren.

**🎯 | ÜBUNG**: <br/> Probieren Sie das `azd` Kommandozeilentool jetzt in Ihrer aktuellen Workshop-Umgebung aus. Das kann GitHub Codespaces, ein Dev Container oder ein lokaler Klon mit installierten Voraussetzungen sein. Geben Sie zunächst diesen Befehl ein, um zu sehen, was das Tool kann:

```bash title="" linenums="0"
azd help
```

![Flow](../../../../../translated_images/de/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. Die AZD-Vorlage

Damit `azd` dies gelingt, muss das Tool wissen, welche Infrastruktur bereitgestellt, welche Konfigurationseinstellungen angewendet und welche Anwendung deployt werden soll. Hier kommen [AZD-Vorlagen](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp) ins Spiel. 

AZD-Vorlagen sind Open-Source-Repositories, die Beispielcode mit den Infrastruktur- und Konfigurationsdateien kombinieren, die für die Bereitstellung der Lösungsarchitektur erforderlich sind.
Mit einem _Infrastructure-as-Code-_ ((IaC-)) Ansatz lassen sich Ressourcendefinitionen und Konfigurationseinstellungen der Vorlage wie der Quellcode der App versionsverwaltet (–) so entstehen wiederverwendbare und einheitliche Workflows für alle Nutzer dieses Projekts.

Wenn Sie eine AZD-Vorlage für _Ihr_ Szenario erstellen oder wiederverwenden, sollten Sie sich folgende Fragen stellen:

1. Was entwickeln Sie? → Gibt es eine Vorlage mit Startcode für dieses Szenario?
1. Wie ist Ihre Lösung architektonisch aufgebaut? → Gibt es eine Vorlage mit den erforderlichen Ressourcen?
1. Wie wird Ihre Lösung bereitgestellt? → Denken Sie an `azd deploy` Vor- und/Nachverarbeitungshooks!
1. Wie lässt sich die Lösung weiter optimieren? → Denken Sie an integrierte Überwachung und Automatisierungspipelines!

**🎯 | ÜBUNG**: <br/> 
Besuchen Sie die [Awesome-AZD-](https://azure.github.io/awesome-azd/) Galerie und nutzen Sie die Filter, um die über 250 derzeit verfügbaren Vorlagen zu erkunden. Finden Sie eine Vorlage, die zu _Ihren_ Szenarioanforderungen passt?

![Code](../../../../../translated_images/de/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. KI-App-Vorlagen

Für KI-gestützte Anwendungen bietet Microsoft spezielle Vorlagen mit **Microsoft Foundry** und **Foundry Agents**. Diese Vorlagen beschleunigen die Entwicklung intelligenter, produktionsreifer Anwendungen.

### Vorlagen für Microsoft Foundry und Foundry Agents

Wählen Sie unten eine Vorlage für die Bereitstellung aus. Jede Vorlage ist auf [Awesome AZD](https://azure.github.io/awesome-azd/) verfügbar und lässt sich mit einem einzigen Befehl initialisieren.

| Vorlage | Beschreibung | Bereitstellungsbefehl |
|----------|-------------|----------------|
| **[KI-Chat mit RAG](https://github.com/Azure-Samples/azure-search-openai-demo)** | Suchgestützte Chat-Anwendung | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[Erste Schritte mit KI-Agenten](https://github.com/Azure-Samples/get-started-with-ai-agents)** | Agentengestützte Chat-Anwendung; wird im gesamten Workshop verwendet | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[Erste Schritte mit KI-Chat](https://github.com/Azure-Samples/get-started-with-ai-chat)** | Einfache KI-Chat-Anwendung | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

Dies sind Alternativen: Initialisieren Sie jeweils **eine** Vorlage in einem eigenen, leeren Verzeichnis. Mit dem abschließenden `.` wird dieses Verzeichnis ausgewählt; wenn Sie es bei aktuellen AZD-Versionen weglassen, wird ein Unterverzeichnis mit dem Vorlagennamen erstellt. Bei der Initialisierung wird ein Projekt heruntergeladen; `azd up` führt die kostenpflichtige Bereitstellung aus, nachdem Sie Voraussetzungen, Ressourcen, Regionsunterstützung und Kontingent geprüft haben.

### Schnellstart

1. **Vorlagen durchsuchen**: Besuchen Sie [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) und filtern Sie nach `AI`, `Agents`, oder `Microsoft Foundry`
2. **Vorlage auswählen**: Wählen Sie eine Vorlage, die zu Ihrem Anwendungsfall passt
3. **Initialisieren**: Führen Sie den `azd init` Befehl für die gewünschte Vorlage aus
4. **Bereitstellen**: Führen Sie `azd up` aus, um die Ressourcen bereitzustellen und die Anwendung zu deployen

**🎯 | ÜBUNG**: <br/>
Wählen Sie je nach Szenario eine der obigen Vorlagen aus:

- **Wenn Sie diesen Workshop fortsetzen?** → Wählen Sie **Erste Schritte mit KI-Agenten**
- **Suchgestützten Chat entwickeln?** → Erkunden Sie **KI-Chat mit RAG** separat
- **Eine andere Architektur erforderlich?** → Durchsuchen Sie die Galerie und prüfen Sie das tatsächliche Repository, den Implementierungsstatus und die Voraussetzungen

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **Weitere Vorlagen entdecken**
> Die [Awesome-AZD-Galerie](https://azure.github.io/awesome-azd/) enthält über 250 Vorlagen. Nutzen Sie die Filter, um Vorlagen zu finden, die Ihren spezifischen Anforderungen an Sprache, Framework und Azure-Dienste entsprechen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->