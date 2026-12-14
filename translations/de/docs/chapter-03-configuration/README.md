# Kapitel 3: Konfiguration und Authentifizierung

**📚 Kurs**: [AZD für Anfänger](../../README.md) | **⏱️ Dauer**: 90–150 Minuten einschließlich Integrationsübung | **⭐ Komplexität**: Mittel

---

## Überblick

Dieses Kapitel behandelt die Umgebungskonfiguration, Authentifizierungsmuster und bewährte Sicherheitspraktiken für Bereitstellungen mit Azure Developer CLI.

> **Prüfungsumfang:** Die Befehle in diesem Kapitel wurden anhand von `azd 1.37.2` im November überprüft.
> Die separate [Validierung des Beispiels im Dezember](../../examples/VALIDATION.md) verwendet
> `azd 1.40.2` und umfasst ausgewählte Live-Überprüfungen in Azure, nicht jedes Fragment der Lektionen.

## Lernziele

Nach Abschluss dieses Kapitels kannst du:
- Die AZD-Konfigurationshierarchie beherrschen
- Mehrere Umgebungen verwalten (Entwicklung, Staging, Produktion)
- Sichere Authentifizierung mit verwalteten Identitäten implementieren
- Umgebungsspezifische Einstellungen konfigurieren

---

## 📚 Lektionen

| # | Lektion | Beschreibung | Dauer |
|---|--------|-------------|------|
| 1 | [Konfigurationsleitfaden](configuration.md) | Einrichtung und Verwaltung von Umgebungen | 30 Min. |
| 2 | [Authentifizierung und Sicherheit](authsecurity.md) | Muster für verwaltete Identitäten und RBAC | 30 Min. |

---

## 🚀 Schnellstart

Führe den Befehl im Stammverzeichnis einer **bereits initialisierten azd-Anwendung**, aus, nicht im Kurs-Repository. Verwende ungenutzte Umgebungsnamen, falls diese bereits existieren.

```bash
# Create multiple environments
azd env new dev
azd env new staging
azd env new prod

# Switch environments
azd env select prod

# Set environment variables
azd env set AZURE_LOCATION eastus
azd env set SKU_NAME P1v3

# View configuration
azd env get-values
```

`SKU_NAME` ist nur ein Beispiel: Es wirkt sich nur dann auf die Infrastruktur aus, wenn deine Vorlage es ausdrücklich verwendet. Gewöhnliche `azd env set` Werte werden lokal im Klartext gespeichert; sie sind keine sichere Speicherung für Geheimnisse.

---

## 🔧 Konfigurationshierarchie

Halte drei verschiedene Konfigurationsbereiche auseinander: globale Einstellungen (`azd config`), die Projektstruktur (`azure.yaml`), und Werte pro Umgebung (`azd env`). Flags überschreiben nur die Einstellungen, die sie tatsächlich unterstützen; es gibt keine universelle Überlagerung beliebiger Umgebungsvariablen für `azure.yaml` oder Bicep.

---

## 🔐 Bewährte Sicherheitspraktiken

```bash
# Runtime managed identity must be enabled in infrastructure and granted RBAC.
# To authenticate azd itself on an Azure host with an assigned identity:
# azd auth login --managed-identity

# Check AZD authentication status
azd auth login --check-status

# Optional: verify Azure CLI context if you plan to run az commands
az account show

# Re-authenticate if needed
azd auth login

# Optional: refresh Azure CLI authentication for az commands
az login
```

---

## 🔗 Navigation

| Richtung | Kapitel |
|-----------|---------|
| **Zurück** | [Kapitel 2: KI-Entwicklung](../chapter-02-ai-development/README.md) |
| **Weiter** | [Kapitel 4: Infrastruktur](../chapter-04-infrastructure/README.md) |

---

## 📖 Verwandte Ressourcen

- [Prüfungen vor der Bereitstellung](../chapter-06-pre-deployment/README.md)
- [Fehlerbehebung](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->