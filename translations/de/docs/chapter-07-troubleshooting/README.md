# Kapitel 7: Fehlerbehebung und Debugging

**📚 Kurs**: [AZD For Beginners](../../README.md) | **⏱Dauer**: 1–1,5 Stunden | **⭐ Schwierigkeitsgrad**: Mittel

---

## Überblick

Dieses Kapitel hilft Ihnen dabei, häufige Probleme bei der Arbeit mit der Azure Developer CLI zu diagnostizieren und zu beheben. Es behandelt sowohl fehlgeschlagene Bereitstellungen als auch KI-spezifische Probleme.

> **Prüfungsumfang:** Die Hinweise zu Befehlen in diesem Kapitel wurden anhand von `azd 1.37.2`
> im November überprüft. Die separate [Validierung der Beispiele im Dezember](../../examples/VALIDATION.md)
> verwendet `azd 1.40.2` und dokumentiert tatsächliche Dienstausfälle und Einschränkungen.
> Ersetzen Sie beispielhafte Ressourcennamen und IDs; veröffentlichen Sie niemals unveränderte private Diagnoseinformationen.

## Lernziele

Nach Abschluss dieses Kapitels können Sie:
- Häufige AZD-Bereitstellungsfehler diagnostizieren
- Authentifizierungs- und Berechtigungsprobleme debuggen
- Probleme mit der Konnektivität von KI-Diensten beheben
- Azure-Portal und CLI zur Fehlerbehebung verwenden

---

## 📚 Lektionen

| # | Lektion | Beschreibung | Dauer |
|---|--------|-------------|------|
| 1 | [Häufige Probleme](common-issues.md) | Häufig auftretende Probleme | 30 Min. |
| 2 | [Debugging-Leitfaden](debugging.md) | Schrittweise Debugging-Strategien | 45 Min. |
| 3 | [Fehlerbehebung bei KI](ai-troubleshooting.md) | KI-spezifische Probleme | 30 Min. |

---

## 🚨 Schnelle Lösungen

### Authentifizierungsprobleme
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### Fehler bei der Bereitstellung
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### Ressourcenkonflikte
Überprüfen Sie zuerst die vorhandene Ressource und die Bereitstellungsfehler. Löschen Sie keine gemeinsam genutzte oder produktive Umgebung, um einen Namenskonflikt zu beheben. Für eine **neue temporäre Umgebung**, verwenden Sie einen eindeutigen Namen:

```bash
azd env new different-name
azd up
```

### Kontingent überschritten
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

Eine Änderung von `AZURE_LOCATION` verschiebt vorhandene Ressourcen nicht und kann bei einer erneuten Bereitstellung zu Standortkonflikten führen.

---

## 📋 Referenz zu Fehlercodes

| Fehler | Ursache | Lösung |
|-------|-------|----------|
| `AuthenticationError` | Nicht angemeldet | `azd auth login` |
| `ResourceNotFound` | Ressource fehlt | Ressourcennamen überprüfen |
| `QuotaExceeded` | Abonnementlimits | Kontingenterhöhung beantragen |
| `InvalidTemplate` | Bicep-Syntaxfehler | `az bicep build` |
| `Conflict` | Ressource vorhanden | Neuen Namen verwenden oder löschen |
| `Forbidden` | Unzureichende Berechtigungen | RBAC-Rollen überprüfen |

---

## 🔄 Zurücksetzen und Wiederherstellung

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

Beim vollständigen Zurücksetzen werden Daten gelöscht, und Endpunkte können sich ändern. Erstellen Sie zuerst eine Sicherung und lesen Sie die interaktiven Löschaufforderungen sorgfältig durch. `--force --purge` ist nur für temporäre Umgebungen geeignet, in denen eine unwiderrufliche Löschung beabsichtigt ist.

---

## 🔗 Navigation

| Richtung | Kapitel |
|-----------|---------|
| **Vorheriges** | [Kapitel 6: Vor der Bereitstellung](../chapter-06-pre-deployment/README.md) |
| **Nächstes** | [Kapitel 8: Produktion](../chapter-08-production/README.md) |

---

## 📖 Weiterführende Ressourcen

- [Prüfungen vor der Bereitstellung](../chapter-06-pre-deployment/preflight-checks.md)
- [Konfigurationsleitfaden](../chapter-03-configuration/configuration.md)
- [AZD-GitHub-Issues](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->