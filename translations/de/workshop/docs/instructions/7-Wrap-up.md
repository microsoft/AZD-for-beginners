# 7. Zusammenfassung & nächste Schritte

> [!TIP]
> **DIE WICHTIGSTEN ERKENNTNISSE SIND**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. Was Sie erreicht haben

Herzlichen Glückwunsch! In diesem Workshop haben Sie erfolgreich:

| Modul | Erreichtes |
|:---|:---|
| **Modul 1** | Die Azure Developer CLI kennengelernt und eine KI-Vorlage ausgewählt |
| **Modul 2** | Eine vollständige KI-Agentenlösung bereitgestellt und validiert |
| **Modul 3** | Die Vorlage zerlegt, um ihre Architektur zu verstehen |
| **Modul 4** | Die `azure.yaml`-Konfiguration und Lifecycle-Hooks erkundet |
| **Modul 5** | Die Vorlage für Ihr eigenes Szenario angepasst |
| **Modul 6** | Die Infrastruktur sicher abgebaut und Ressourcen verwaltet |

---

## 2. Beherrschte Schlüsselkonzepte

### Azure Developer CLI (azd)
- `azd init` - Projekte anhand von Vorlagen initialisieren
- `azd up` - Bereitstellen und deployen mit einem Befehl
- `azd env` - Umgebungsvariablen verwalten
- `azd down` - Ressourcen sicher bereinigen

### AZD-Vorlagenstruktur
- `azure.yaml` - Konfigurations- und Deployment-Hooks
- `infra/` - Infrastructure-as-Code mit Bicep
- `src/` - Quellcode der Anwendung
- `scripts/` - Automatisierungs- und Setupskripte

### Funktionen von Microsoft Foundry
- KI-Agentendienst für intelligente Assistenten
- Dateisuche und Azure AI Search zum Abrufen von Wissen
- Integriertes Tracing, Monitoring und Evaluierung
- Red Teaming zur Validierung der KI-Sicherheit

---

## 3. Setzen Sie Ihre Lernreise fort

### Empfohlene nächste Schritte

| Weg | Ressource | Zeit |
|:---|:---|:---|
| **Kurs abschließen** | [Lehrplan „AZD für Einsteiger“](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | Im eigenen Tempo |
| **Eine weitere Vorlage ausprobieren** | [Microsoft Foundry-Vorlagen](https://ai.azure.com/templates) | 1–2 Stunden |
| **Tiefer eintauchen** | [Dokumentation zur Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | Laufend |
| **Community** | [Azure Discord](https://aka.ms/foundry/discord) | Treten Sie heute bei! |

### Empfohlene Vorlagen zum Ausprobieren

1. **[Mit KI-Chat beginnen](https://github.com/Azure-Samples/get-started-with-ai-chat)** - Einfacher Chat mit Ihren Daten
2. **[Azure Search OpenAI-Demo](https://github.com/Azure-Samples/azure-search-openai-demo)** - Erweiterte RAG-Muster
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - Enterprise-Szenarien im Einzelhandel

---

## 4. Workshop-Herausforderung

Möchten Sie Ihre Kenntnisse testen? Probieren Sie diese Herausforderungen aus:

| Herausforderung | Beschreibung | Schwierigkeitsgrad |
|:---|:---|:---|
| **1. Multi-Agent-Szenario** | Stellen Sie die Lösung für eine andere Branche bereit und passen Sie sie an (z. B. Gesundheitswesen, Finanzwesen) | ⭐⭐ |
| **2. Benutzerdefinierte Wissensdatenbank** | Fügen Sie eigene Datendateien hinzu und erstellen Sie einen benutzerdefinierten Suchindex | ⭐⭐⭐ |
| **3. Produktionsbereitstellung** | Richten Sie CI/CD mit GitHub Actions mithilfe von `azd pipeline config` ein | ⭐⭐⭐⭐ |

---

## 5. Teilen Sie Ihr Feedback

Ihr Feedback hilft uns, diesen Workshop zu verbessern!

- **GitHub-Issues**: [Feedback veröffentlichen](https://github.com/microsoft/azd-for-beginners/issues) - mit `Workshop` taggen
- **Discord**: Treten Sie [Microsoft Foundry Discord](https://aka.ms/foundry/discord) bei - schreiben Sie in `#get-help`
- **Beiträge**: Helfen Sie mit, den Workshop zu verbessern, indem Sie Pull Requests einreichen!

---

## Vielen Dank! 🎉

Vielen Dank, dass Sie den Workshop „AZD für KI-Entwickler“ abgeschlossen haben. Wir hoffen, dass Ihnen diese Erfahrung die Fähigkeiten und das Selbstvertrauen vermittelt hat, KI-Anwendungen auf Azure zu erstellen und bereitzustellen.

**Entwickeln Sie weiter, lernen Sie weiter und herzlich willkommen in der Azure-KI-Entwicklercommunity!**

---

| | |
|:---|:---|
| **📚 Kursübersicht** | [AZD für Einsteiger](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 Dokumentation** | [Azure Developer CLI-Dokumentation](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ KI-Vorlagen** | [Microsoft Foundry-Vorlagen](https://ai.azure.com/templates) |
| **💬 Community** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->