# Kapitel 5: Multi-Agenten-KI-Lösungen

**📚 Kurs**: [AZD für Einsteiger](../../README.md) | **⏱️ Dauer**: 2–3 Stunden | **⭐ Komplexität**: Fortgeschritten

---

## Überblick

In diesem Kapitel geht es um fortgeschrittene Multi-Agenten-Architekturmuster, die Orchestrierung von Agenten und die für Produktionsbereitstellungen erforderliche Entwurfsarbeit.

> **Prüfungsumfang:** Die Hinweise zu den Kapitelbefehlen wurden anhand von `azd 1.37.2`
> im November überprüft. Die [Validierung des Dezember-Beispiels](../../examples/VALIDATION.md)
> verwendet `azd 1.40.2`; Modellaufrufe für den Einzelhandel belegen nicht, dass eine funktionierende Multi-Agenten-Anwendung vorliegt.

## Lernziele

Nach Abschluss dieses Kapitels können Sie:
- Multi-Agenten-Architekturmuster verstehen
- Koordinierte KI-Agentensysteme bereitstellen
- Agent-zu-Agent-Kommunikation implementieren
- Implementierungs- und Betriebsanforderungen vor der Produktion ermitteln

---

## 📚 Lektionen

| # | Lektion | Beschreibung | Dauer |
|---|--------|-------------|------|
| 1 | [Grundlagen zu Multi-Agenten](multi-agent-basics.md) | Praktische Übung: Bereitstellung einer funktionierenden Multi-Agenten-App mit `azd up` | 45 Min. |
| 2 | [Koordinierungsmuster](../chapter-06-pre-deployment/coordination-patterns.md) | Strategien zur Orchestrierung von Agenten (wird in Kapitel 6 fortgesetzt) | 30 Min. |
| 3 | [Bereitstellung mit ARM-Vorlage](../../examples/retail-multiagent-arm-template/README.md) | Infrastruktur-Grundgerüst und synthetische Modellprüfungen; keine Agentenanwendung | Abhängig vom Plan |

> **Beginnen Sie mit Lektion 1.** Dies ist die einzige vollständig praktische, bereitstellbare Lektion in diesem Kapitel. Lektion 2 befindet sich in Kapitel 6 (sie wird gemeinsam mit der Planung vor der Bereitstellung behandelt), und die [Retail Multi-Agent Solution](../../examples/retail-scenario.md) ist ein Architekturentwurf – eine Entwurfsreferenz, keine Vorlage für eine Bereitstellung mit einem einzigen Befehl.

---

## 🚀 Schnellstart

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **Welchen Ansatz?** Verwenden Sie `azd init --template` um mit einem funktionierenden Beispiel zu beginnen. Verwenden Sie `azd ai agent init` interaktiv oder `azd ai agent init --template <path-to-azure.yaml>` um ein aktuelles Agentenprojekt zu übernehmen. Siehe die [AZD AI CLI-Referenz](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) für Versionsanforderungen und die Migration der Evaluierung.

Führen Sie diese Alternativen in separaten leeren Ordnern aus. Der GA-Foundry-Workflow erfordert `azd >= 1.37.0`; der interaktive Ablauf generiert nicht die benutzerdefinierte Service-Bus-Pipeline aus der Koordinierungslektion. Folgen Sie für lokale Tests, Codebereitstellung und die Bereinigung neuer oder wiederverwendeter Projekte dem [Leitfaden für gehostete Agenten](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Multi-Agenten-Architektur

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Vorgestellte Lösung: Retail Multi-Agent

Die [Retail Multi-Agent Solution](../../examples/retail-scenario.md) schlägt
die folgende Architektur vor; diese Agenten sind in den Platzhalter-
Containern nicht implementiert:

- **Kunden-Agent**: Verarbeitet Benutzerinteraktionen und Präferenzen
- **Bestands-Agent**: Verwaltet Lagerbestände und die Auftragsabwicklung
- **Orchestrator**: Koordiniert die Zusammenarbeit zwischen Agenten
- **Gemeinsamer Speicher**: Verwaltung des agentenübergreifenden Kontexts

### Verwendete Dienste

| Dienst | Zweck |
|---------|---------|
| Microsoft Foundry-Modelle | Sprachverständnis |
| Azure AI Search | Produktkatalog |
| Cosmos DB | Agentenzustand und -speicher |
| Container Apps | Hosting für Agenten |
| Application Insights | Überwachung |

---

## 🔗 Navigation

| Richtung | Kapitel |
|-----------|---------|
| **Zurück** | [Kapitel 4: Infrastruktur](../chapter-04-infrastructure/README.md) |
| **Weiter** | [Kapitel 6: Vor der Bereitstellung](../chapter-06-pre-deployment/README.md) |

---

## 📖 Verwandte Ressourcen

- [Leitfaden zu KI-Agenten](../chapter-02-ai-development/agents.md)
- [KI-Praktiken für den Produktionseinsatz](../chapter-08-production/production-ai-practices.md)
- [Fehlerbehebung bei KI](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->