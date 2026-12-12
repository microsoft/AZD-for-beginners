# Kapitel 1: Grundlagen & Schnellstart

**📚 Kurs**: [AZD für Einsteiger](../../README.md) | **⏱️ Dauer**: 75–120 Minuten einschließlich der ersten Bereitstellung; zusätzliche Übungen dauern länger | **⭐ Schwierigkeitsgrad**: Einsteiger

---

## Überblick

In diesem Kapitel werden die Grundlagen der Azure Developer CLI (azd) vorgestellt. Sie lernen die wichtigsten Konzepte kennen, installieren die Tools und stellen Ihre erste Anwendung in Azure bereit.

> **Prüfungsumfang:** Die Kapitelbefehle wurden im November anhand von `azd 1.37.2` überprüft.
> Die separate [Beispielvalidierung im Dezember](../../examples/VALIDATION.md) verwendet
> `azd 1.40.2` und umfasst ausgewählte Live-Prüfungen in Azure, nicht jedes Fragment der Lektionen.

## Lernziele

Nach Abschluss dieses Kapitels können Sie:
- verstehen, was die Azure Developer CLI ist und wie sie sich von der Azure CLI unterscheidet
- AZD auf Ihrer Plattform installieren und konfigurieren
- Ihre erste Anwendung mit `azd up`
- in Azure bereitstellen `azd down`

---

## 📚 Lektionen

| # | Lektion | Beschreibung | Dauer |
|---|--------|-------------|------|
| 1 | [AZD-Grundlagen](azd-basics.md) | Grundlegende Konzepte, Terminologie und Projektstruktur | 15 Min. |
| 2 | [Installation & Einrichtung](installation.md) | Plattformspezifische Installationsanleitungen | 10 Min. |
| 3 | [Ihr erstes Projekt](first-project.md) | Praktische Übung: Eine Web-App in Azure bereitstellen | 20 Min. |
| 4 | [Eigene App einbinden](bring-your-own-app.md) | azd zu einem vorhandenen Projekt hinzufügen | 15 Min. |
| 5 | [Dev-Container & Codespaces](dev-containers.md) | Reproduzierbare azd-Umgebungen mit Dev-Containern | 15 Min. |

---

## ✅ Hier starten: Einrichtung überprüfen

Bevor Sie beginnen, stellen Sie sicher, dass Ihr lokaler Rechner für die Vorlage aus Kapitel 1 bereit ist:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Wenn das Skript fehlende Tools meldet, installieren Sie diese zuerst und fahren Sie dann mit dem Kapitel fort.

---

## 🚀 Schnellstart

Führen Sie diese Bash-Befehle bei laufendem Docker im Stammverzeichnis des Repositorys aus. Verwenden Sie das
gepflegte lokale Flask-Beispiel; die älteren Todo-Vorlagen sind archiviert.

```bash
# Check installation
azd version

# Authenticate for AZD
# Optional: az login if you plan to run Azure CLI commands directly
azd auth login

# Review and deploy the local sample
cd examples/container-app/simple-flask-api
azd up

# Verify before cleanup
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"

# Review the selected environment before confirming removal
azd down
```

Erwartete Statusantwort: HTTP 200 mit `"status": "healthy"`. Folgen Sie der Anleitung zum
[Beispiel](../../../../examples/container-app/simple-flask-api) für CRUD-Prüfungen.
Bestätigen Sie in Azure, dass die Ressourcen entfernt wurden; verwenden Sie „force“ oder „purge“ nicht standardmäßig.

---

## ✅ Erfolgskriterien

Nach Abschluss dieses Kapitels sollten Sie Folgendes können:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 Navigation

| Richtung | Kapitel |
|-----------|---------|
| **Weiter** | [Kapitel 2: KI-zentrierte Entwicklung](../chapter-02-ai-development/README.md) |
| **Springen zu** | [Kapitel 3: Konfiguration](../chapter-03-configuration/README.md) |

---

## 📖 Verwandte Ressourcen

- [Spickzettel für Befehle](../../resources/cheat-sheet.md)
- [FAQ](../../resources/faq.md)
- [Glossar](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->