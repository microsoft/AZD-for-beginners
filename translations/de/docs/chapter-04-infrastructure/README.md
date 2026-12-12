# Kapitel 4: Infrastructure as Code und Deployment

**📚 Kurs**: [AZD für Einsteiger](../../README.md) | **⏱️ Dauer**: 2–3 Stunden Lesezeit; plane zusätzliche Zeit für Deployment-Übungen ein | **⭐ Komplexität**: Mittel

---

## Überblick

Dieses Kapitel behandelt Infrastructure-as-Code (IaC) -Muster mit Bicep-Vorlagen, die Bereitstellung von Ressourcen und Deployment-Strategien mit der Azure Developer CLI.

> **Prüfungsumfang:** Die Befehle des Kapitels wurden abgeglichen mit `azd 1.37.2` im November.
> Die separate [Validierung des Beispiels im Dezember](../../examples/VALIDATION.md) verwendet
> `azd 1.40.2` und umfasst ausgewählte Live-Prüfungen in Azure, jedoch nicht jedes Fragment der Lektionen.

## Lernziele

Nach Abschluss dieses Kapitels kannst du:
- die Struktur und Syntax von Bicep-Vorlagen verstehen
- Azure-Ressourcen bereitstellen mit `azd provision`
- Anwendungen deployen mit `azd deploy`
- Blue-Green- und Rolling-Deployment-Strategien implementieren

---

## 📚 Lektionen

| # | Lektion | Beschreibung | Dauer |
|---|--------|-------------|------|
| 1 | [Ressourcen bereitstellen](provisioning.md) | Verwaltung von Azure-Ressourcen mit AZD | 45 Min. |
| 2 | [Deployment-Leitfaden](deployment-guide.md) | Strategien für das Anwendungsdeployment | 45 Min. |
| 3 | [Eigene Vorlage erstellen](custom-templates.md) | Wiederverwendbare azd-Vorlagen erstellen und veröffentlichen | 30 Min. |

---

## 🚀 Schnellstart

Verwende im Stammverzeichnis des Repositorys das gepflegte Flask-Beispiel und stelle sicher, dass Docker läuft.
Führe zuerst eine Vorschau aus und stelle dann Ressourcen bereit und deploye die Anwendung ausschließlich in der von dir gewählten Lernumgebung.

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new infrastructure-practice

# Preview what will be created
azd provision --preview

# Provision infrastructure only
azd provision

# Deploy code only
azd deploy

# Verify the application, not just provisioning
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Alternativ `azd up` fasst die Ressourcenbereitstellung und das Anwendungsdeployment zusammen; führe es nicht als
zusätzlichen erforderlichen Schritt aus. Überprüfe nach der Verifizierung `azd down` und bestätige
das Entfernen der Ressourcen der ausgewählten Umgebung.

---

## 📁 AZD-Projektstruktur

```
my-project/
├── azure.yaml            # ← Project definition
├── infra/                # ← Infrastructure as Code
│   ├── main.bicep        # Entry point
│   ├── main.parameters.json
│   └── modules/          # Reusable components
│       ├── web.bicep
│       └── database.bicep
└── src/                  # Application code
    └── api/
```

---

## 🔧 Wichtige Befehle

| Befehl | Beschreibung |
|---------|-------------|
| `azd init` | Projekt initialisieren |
| `azd provision` | Azure-Ressourcen erstellen |
| `azd deploy` | Anwendungscode deployen |
| `azd up` | Bereitstellung + Deployment |
| `azd down` | Die verwalteten Ressourcen der ausgewählten Umgebung überprüfen und löschen |

---

## 🔗 Navigation

| Richtung | Kapitel |
|-----------|---------|
| **Vorheriges** | [Kapitel 3: Konfiguration](../chapter-03-configuration/README.md) |
| **Nächstes** | [Kapitel 5: Multi-Agent-Lösungen](../chapter-05-multi-agent/README.md) |

---

## 📖 Verwandte Ressourcen

- [Prüfungen vor dem Deployment](../chapter-06-pre-deployment/README.md)
- [Beispiele für Container-Apps](../../examples/container-app/README.md)
- [Beispiel für eine Datenbank-App](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->