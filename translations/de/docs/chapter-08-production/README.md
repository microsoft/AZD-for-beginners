# Kapitel 8: Produktions- und Enterprise-Muster

**📚 Kurs**: [AZD für Einsteiger](../../README.md) | **⏱️ Dauer**: 2–3 Stunden | **⭐ Komplexität**: Fortgeschritten

---

## Überblick

Dieses Kapitel behandelt unternehmensgerechte Bereitstellungsmuster, die Absicherung der Sicherheit, Überwachung und Kostenoptimierung für produktive KI-Workloads.

Dies ist eine Architekturreferenz und keine vollständige, bereitstellbare Produktionsvorlage. Die Beispiele lassen Integrationsdetails aus, die Sie in Ihrer eigenen Anwendung ergänzen und testen müssen. Das Lesen der Checkliste bestätigt nicht die Produktionsreife.

> **Foundry-GA-Aktualisierung (2026-11-09):** Verwenden Sie `azd >= 1.37.0` und das allgemein verfügbare `microsoft.foundry` 1.0-Bundle für den Foundry-Workflow; Evaluierungen werden separat installiert. Siehe [Umfang der Veröffentlichung und Migration](production-ai-practices.md#recent-release-changes-and-fixes) sowie das [Beispiel für eine authentifizierte Pipeline](production-ai-practices.md#cicd-pipeline-configuration). Dies ist eine Dokumentationsprüfung, keine Live-Validierung der Bereitstellung und keine pauschale Bestätigung des GA-Status optionaler Preview-Funktionen.

> **Beispielnachweise (2026-12-10):** Siehe den [Validierungsbericht zu azd 1.40.2](../../examples/VALIDATION.md)
> für konkrete Prüfungen einer live geschalteten Anwendung und noch bestehende Lücken. Diese Prüfungen
> belegen weder Produktionsreife und Resilienz noch die Bereitstellung der hier beschriebenen Muster.

## Lernziele

Nach Abschluss dieses Kapitels können Sie:
- Mehrregionale, resiliente Anwendungen bereitstellen
- Muster für Enterprise-Sicherheit implementieren
- Umfassende Überwachung konfigurieren
- Kosten im großen Maßstab optimieren
- CI/CD-Pipelines mit AZD einrichten

---

## 📚 Lektionen

| # | Lektion | Beschreibung | Dauer |
|---|--------|-------------|------|
| 1 | [Bewährte Vorgehensweisen für produktive KI](production-ai-practices.md) | Muster für die Bereitstellung in Unternehmen | 90 Min. |

---

## 🚀 Produktionscheckliste

- [ ] Bereitstellung in mehreren Regionen für mehr Resilienz
- [ ] Verwaltete Identität zur Authentifizierung verwenden (keine Schlüssel)
- [ ] Application Insights zur Überwachung verwenden
- [ ] Kostenbudgets und Warnungen konfigurieren
- [ ] Sicherheitsüberprüfung aktivieren
- [ ] CI/CD-Pipeline-Integration
- [ ] Notfallwiederherstellungsplan

---

## 🏗️ Architekturmuster

### Muster 1: KI mit Microservices

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### Muster 2: Ereignisgesteuerte KI

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 Bewährte Sicherheitspraktiken

```bicep
// Illustrative properties from different resources, NOT a standalone Bicep file.
// Attach identity to the application host:
identity: {
  type: 'SystemAssigned'
}

// AI account properties (also require private endpoints, DNS and app connectivity):
properties: {
  publicNetworkAccess: 'Disabled'
  networkAcls: {
    defaultAction: 'Deny'
  }
}
```

---

## 💰 Kostenoptimierung

| Strategie | Wichtigste Einschränkung |
|----------|---------|
| Auf null skalieren (Container Apps) | Erfordert einen geeigneten Auslöser; andere Dienste verursachen weiterhin Kosten |
| Verbrauchstarife für die Entwicklung nutzen | Preise der ausgewählten Dienste und Workloads vergleichen |
| Geplante Skalierung | Skalierung über unterstützte Infrastruktur/Automatisierung |
| Reservierungen/bereitgestellte Kapazität | Nur bei Unterstützung; Verpflichtungen können die Kosten für ungenutzte Kapazität erhöhen |

Verwenden Sie das [vollständige Muster für Budgetressourcen](production-ai-practices.md#2-cost-monitoring-and-budgets) mit einem gültigen Startdatum, Abrechnungsbereich, Empfängern und Berechtigungen. Ein Budget sendet Warnungen; es begrenzt die Ausgaben nicht. Einsparungen hängen von der gemessenen Auslastung ab und sind nicht als bestimmte Prozentsätze garantiert.

---

## 📊 Überwachung einrichten

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 Navigation

| Richtung | Kapitel |
|-----------|---------|
| **Zurück** | [Kapitel 7: Fehlerbehebung](../chapter-07-troubleshooting/README.md) |
| **Kurs abgeschlossen** | [Kursstartseite](../../README.md) |

---

## 📖 Verwandte Ressourcen

- [Leitfaden zu KI-Agenten](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [Multi-Agenten-Lösungen](../chapter-05-multi-agent/README.md)
- [Microservices-Beispiel](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->