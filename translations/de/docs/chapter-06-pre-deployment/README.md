# Kapitel 6: Planung und Validierung vor der Bereitstellung

**📚 Kurs**: [AZD für Einsteiger](../../README.md) | **⏱️ Dauer**: 2–4 Stunden Lesezeit; zusätzliche Zeit für angepasste Übungen | **⭐ Komplexität**: Mittelstufe bis Fortgeschrittene

---

## Übersicht

Dieses Kapitel behandelt wichtige Planungs- und Validierungsschritte vor der Bereitstellung Ihrer Anwendung. Lernen Sie, kostspielige Fehler durch eine angemessene Kapazitätsplanung, SKU-Auswahl und Vorabprüfungen zu vermeiden.

> **Prüfumfang:** Die Befehlsanleitungen des Kapitels wurden anhand von `azd 1.37.2`
> im November überprüft. Die separate [Validierung des Dezember-Beispiels](../../examples/VALIDATION.md)
> verwendet `azd 1.40.2` und zeigt, dass Vorschauen und Kontingente keine Kapazitätsreservierungen sind. Längere Unterrichtsfragmente sind keine vollständigen Bereitstellungsprojekte.
> Längere Unterrichtsfragmente sind keine vollständigen Bereitstellungsprojekte.

## Lernziele

Nach Abschluss dieses Kapitels können Sie:
- Vor der Bereitstellung Vorabprüfungen durchführen
- Kapazitäten planen und den Ressourcenbedarf schätzen
- Geeignete SKUs zur Kostenoptimierung auswählen
- Application Insights zur Überwachung konfigurieren
- Muster für die Koordination mehrerer Agents und ihre Bereitstellungsanforderungen verstehen

---

## 📚 Lektionen

| # | Lektion | Beschreibung | Dauer |
|---|--------|-------------|------|
| 1 | [Vorabprüfungen](preflight-checks.md) | Konfiguration vor der Bereitstellung validieren | 15 Min. |
| 2 | [Kapazitätsplanung](capacity-planning.md) | Ressourcenbedarf schätzen | 20 Min. |
| 3 | [SKU-Auswahl](sku-selection.md) | Geeignete Preisstufen auswählen | 15 Min. |
| 4 | [Application Insights](application-insights.md) | Überwachung konfigurieren | 20 Min. |
| 5 | [Koordinationsmuster](coordination-patterns.md) | Fortgeschrittenes Design für die Orchestrierung mehrerer Agents | 60–75 Min. |

---

## 🚀 Schnellstart

```bash
# Check subscription quotas
az vm list-usage --location eastus --output table

# Preview infrastructure changes (inspect template hooks before running)
azd provision --preview

# Validate Bicep syntax
az bicep build --file infra/main.bicep

# Check environment configuration
azd env get-values
```

---

## ☑️ Checkliste vor der Bereitstellung

### Vor `azd provision`

- [ ] Kontingent für die Region überprüft
- [ ] SKUs passend ausgewählt
- [ ] Kostenschätzung überprüft
- [ ] Namenskonvention einheitlich
- [ ] Sicherheit/RBAC konfiguriert

### Vor `azd deploy`

- [ ] Umgebungsvariablen festgelegt
- [ ] Geheimnisse in Key Vault gespeichert
- [ ] Verbindungszeichenfolgen überprüft
- [ ] Integritätsprüfungen konfiguriert

---

## 💰 Leitfaden zur SKU-Auswahl

| Workload | Entwicklung | Produktion |
|----------|-------------|------------|
| Container Apps | Verbrauch | Verbrauch oder dediziertes Workloadprofil, abhängig von der gemessenen Auslastung |
| App Service | B1/B2 | P1v3+ |
| Azure OpenAI-Modelle | Unterstützter Bereitstellungstyp mit nutzungsbasierter Abrechnung | Nutzungsbasierte Abrechnung oder bereitgestellter Durchsatz; abhängig von Modell/Region |
| AI Search | Kostenlos/Basic im Rahmen der Limits | Basic- oder Standard-Tarif, ausgelegt auf Index, Replikate und Abfragelast |

---

## 🔗 Navigation

| Richtung | Kapitel |
|-----------|---------|
| **Zurück** | [Kapitel 5: Multi-Agent-Systeme](../chapter-05-multi-agent/README.md) |
| **Weiter** | [Kapitel 7: Problembehandlung](../chapter-07-troubleshooting/README.md) |

---

## 📖 Weiterführende Ressourcen

- [Konfigurationsleitfaden](../chapter-03-configuration/configuration.md)
- [Bereitstellungsleitfaden](../chapter-04-infrastructure/deployment-guide.md)
- [Häufige Probleme](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->