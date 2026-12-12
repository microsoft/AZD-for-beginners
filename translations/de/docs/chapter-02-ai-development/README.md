# Kapitel 2: KI-First-Entwicklung

**📚 Kurs**: [AZD für Einsteiger](../../README.md) | **⏱️ Dauer**: 4–5 Stunden einschließlich Workshop | **⭐ Komplexität**: Mittel

---

## Überblick

In diesem Kapitel geht es um die Bereitstellung KI-gestützter Anwendungen mithilfe der Azure Developer CLI und Microsoft-Foundry-Diensten. Von einfachen KI-Chat-Apps bis hin zu intelligenten Agenten mit Tools.

> **Foundry-GA-Update (2026-11-09):** Das `microsoft.foundry` 1.0-Bundle ist [allgemein verfügbar](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Verwenden Sie `azd >= 1.37.0`; Evaluierungen müssen weiterhin separat installiert werden. Der [Leitfaden zum gehosteten Agenten](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) behandelt lokale Tests mit Agent Inspector und die Bereitstellung von Code in der Cloud. Dies ist eine Dokumentationsprüfung, keine Validierung einer Live-Bereitstellung; optionale Vorschaufunktionen behalten ihren jeweiligen Status.

> **Beispielnachweis (2026-12-10):** Der [Validierungsbericht zu azd 1.40.2](../../examples/VALIDATION.md)
> umfasst die kennwortlose lokale Inferenz über die Chat-CLI. Damit werden weder der
> Leitfaden zum gehosteten Agenten, Evaluierungen noch vollständige externe RAG/Agentenanwendungen validiert.

## Lernziele

Nach Abschluss dieses Kapitels können Sie:
- KI-Anwendungen mithilfe vorgefertigter AZD-Vorlagen bereitstellen
- Die Integration von Microsoft Foundry in AZD verstehen
- Das GA-Bundle installieren und einen gehosteten Agenten lokal testen, bevor Sie seinen Quellcode in Foundry bereitstellen
- Überprüfen `azure.yaml`, Evaluierungsressourcen und die Bereinigung neuer und wiederverwendeter Projekte
- KI-Agenten mit Tools konfigurieren und anpassen
- RAG-Anwendungen bereitstellen (Retrieval-Augmented Generation) Anwendungen

---

## 📚 Lektionen

| # | Lektion | Beschreibung | Dauer |
|---|--------|-------------|------|
| 1 | [Microsoft-Foundry-Integration](microsoft-foundry-integration.md) | GA-Bundle, Workflow für gehostete Agenten von lokal bis zur Cloud und Evaluierungen | 60 Min. |
| 2 | [Leitfaden zu KI-Agenten](agents.md) | Intelligente Agenten mit Tools bereitstellen | 45 Min. |
| 3 | [Bereitstellung von KI-Modellen](ai-model-deployment.md) | KI-Modelle bereitstellen und konfigurieren | 30 Min. |
| 4 | [KI-Workshop-Lab](ai-workshop-lab.md) | Praktische Übung: Eine Vorlage erkunden und die Umstellung planen | 2–3 Stunden |

---

## 🚀 Schnellstart

Wählen Sie eine Option in einem neuen, leeren Verzeichnis. Der abschließende `.` initialisiert das aktuelle Verzeichnis; andernfalls kann AZD ein Unterverzeichnis erstellen, ohne das Arbeitsverzeichnis Ihrer Shell zu ändern.

Für den **GA-Bereitstellungspfad für gehosteten Agentencode**, beginnen Sie mit dem [geführten Rundgang](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Dafür benötigen Sie AZD 1.37.0 oder höher, eine aktuelle Version von uv, Python 3.13 oder höher, Foundry-Berechtigungen und Modellkontingent. Die vollständigen Anwendungsvorlagen unten sind Alternativen und keine Voraussetzungen für diesen Rundgang.

```bash
# Option 1: RAG Chat Application
azd init --template azure-search-openai-demo .
azd up

# Option 2: AI Agents
azd init --template get-started-with-ai-agents .
azd up

# Option 3: Quick Chat App
azd init --template openai-chat-app-quickstart .
azd up
```

---

## 🤖 Ausgewählte KI-Vorlagen

| Vorlage | Beschreibung | Dienste |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG-Chat mit Quellenangaben | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | KI-Agent mit Tools | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Einfacher KI-Chat | OpenAI + Container Apps |

---

## 💰 Kostenhinweise

Dies sind beispielhafte Preisspannen, keine Angebote oder Obergrenzen; Modell-Traffic, Search/Compute-SKUs, Region und optionale Funktionen können höhere Kosten verursachen. Prüfen Sie vor der Bereitstellung die aktuellen Preisangaben für das ausgewählte Beispiel.

| Umgebung | Geschätzte monatliche Kosten |
|-------------|----------------------|
| Entwicklung | $80-150 |
| Staging | $150-300 |
| Produktion | $300-3,500+ |

**Bereinigung:** Prüfen Sie `azd down` vor der Bestätigung: Bei einem neu erstellten Foundry-Projekt werden die Ressourcengruppe und alle darin enthaltenen Ressourcen gelöscht. Bei einem wiederverwendeten Foundry-Projekt bleiben das Projekt und die Agentenressourcen erhalten; folgen Sie den [Anweisungen zur Bereinigung im Rundgang](microsoft-foundry-integration.md#7-clean-up-deliberately) , um unerwünschte Ressourcen separat zu entfernen.

---

## 🔗 Navigation

| Richtung | Kapitel |
|-----------|---------|
| **Zurück** | [Kapitel 1: Grundlagen](../chapter-01-foundation/README.md) |
| **Weiter** | [Kapitel 3: Konfiguration](../chapter-03-configuration/README.md) |
| **Überspringen zu** | [Kapitel 8: Produktionsmuster](../chapter-08-production/README.md) |

---

## 📖 Verwandte Ressourcen

- [Fehlerbehebung bei KI](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [KI-Praktiken für den Produktionseinsatz](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->