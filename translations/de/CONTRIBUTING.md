# Beiträge zu AZD For Beginners

Vielen Dank für Ihr Interesse, zum Kurs AZD For Beginners beizutragen! Dieses Dokument enthält Richtlinien und Informationen für Mitwirkende.

## So können Sie beitragen

### Probleme melden

Wenn Sie Fehler oder Probleme finden oder Verbesserungsvorschläge haben:

1. **Vorhandene Probleme prüfen**: Durchsuchen Sie [vorhandene Probleme](https://github.com/microsoft/azd-for-beginners/issues), um Duplikate zu vermeiden
2. **Ein neues Problem erstellen**: Verwenden Sie die passende Problemvorlage
3. **Details angeben**: Fügen Sie gegebenenfalls Schritte zur Reproduktion, das erwartete Verhalten und Screenshots hinzu

### Änderungen vorschlagen

1. **Repository forken**: Erstellen Sie Ihren eigenen Fork des Projekts
2. **Einen Branch erstellen**: Erstellen Sie für Ihre Änderungen einen Feature-Branch
3. **Änderungen vornehmen**: Befolgen Sie unsere Standards für Code und Dokumentation
4. **Änderungen testen**: Stellen Sie sicher, dass alle Links funktionieren und der Inhalt korrekt dargestellt wird
5. **Einen Pull Request einreichen**: Beschreiben Sie Ihre Änderungen klar und deutlich

### Arten von Beiträgen

Wir freuen uns über folgende Arten von Beiträgen:

#### Verbesserungen von Inhalten
- Tippfehler, Grammatik- und Formatierungsfehler beheben
- Die Verständlichkeit der vorhandenen Dokumentation verbessern
- Veraltete Informationen aktualisieren
- Fehlende Erläuterungen oder Kontext hinzufügen

#### Neue Beispiele
- Praxisnahe Bereitstellungsszenarien hinzufügen
- Neue AZD-Vorlagen für gängige Anwendungsfälle erstellen
- Zusätzliche Codebeispiele und Übungen bereitstellen

#### Unterstützung bei Übersetzungen
- Bei der Pflege vorhandener Übersetzungen helfen
- Die Übersetzungsqualität verbessern
- Übersetzungen für neue Inhalte hinzufügen

#### Fehlerberichte
- Defekte Links oder fehlerhafte Codebeispiele melden
- Inkonsistenzen in der Dokumentation identifizieren
- Probleme mit der Barrierefreiheit melden

## Richtlinien für Beiträge

### Dokumentationsstandards

- Klare, anfängerfreundliche Sprache verwenden
- Lernziele und erwartete Ergebnisse angeben
- Schritt-für-Schritt-Anleitungen mit erwarteten Ausgaben bereitstellen
- Navigationslinks zu verwandten Inhalten hinzufügen
- Einheitliche Formatierung und einen konsistenten Markdown-Stil verwenden

### Codebeispiele

- Sicherstellen, dass alle Codebeispiele getestet wurden und funktionieren
- Kommentare hinzufügen, die wichtige Konzepte erläutern
- Bewährte Methoden für Azure und AZD befolgen
- Gegebenenfalls die erwartete Ausgabe angeben

### Englische Dokumentation validieren

Installieren Sie im Stammverzeichnis des Repositorys die vorhandenen Entwicklungsanforderungen und führen Sie Folgendes aus:

```bash
python -m pip install -r requirements-dev.txt
python -m unittest discover -s .github/scripts -p "test_*.py"
python .github/scripts/check_links.py
python -m mkdocs build --strict --config-file workshop/mkdocs.yml
```

Die Offline-Linkprüfung überprüft englische Markdown-/HTML-Pfade, Überschriften, explizite Anker und leere Link-Platzhalter. Generierte `translations/` und `translated_images/` werden ausgeschlossen, einschließlich Links zu diesen Verzeichnissen. Externe Websites werden nicht abgerufen und Azure-Bereitstellungen nicht validiert. Verwenden Sie `--json <report-path>`, um Fehler und das Inventar externer URLs für eine separate Netzwerkprüfung zu exportieren. Überprüfen Sie bei Änderungen an technischen Anweisungen aktuelle Befehle und Beispielvoraussetzungen aus den Upstream-Quellen; unterscheiden Sie zwischen getesteten Anwendungen und Designentwürfen.

### Commit-Nachrichten

Verwenden Sie klare, aussagekräftige Commit-Nachrichten:
- `docs: fix typo in installation guide`
- `feat: add new container app example`
- `fix: correct broken link in chapter 2`

## Verhaltenskodex

Bitte lesen Sie unseren [Verhaltenskodex](CODE_OF_CONDUCT.md) und halten Sie sich daran, damit unsere Community einladend und inklusiv bleibt.

## Hilfe erhalten

- **Fragen**: Durchsuchen Sie [GitHub-Issues](https://github.com/microsoft/AZD-for-beginners/issues) oder erstellen Sie ein neues
- **Community**: Treten Sie dem [Azure-Discord-Server](https://discord.gg/microsoft-azure) bei
- **Dokumentation**: Lesen Sie die [Dokumentation zur Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)

## Lizenz

Mit Ihrem Beitrag zu diesem Repository erklären Sie sich damit einverstanden, dass Ihre Beiträge unter der [MIT-Lizenz](../../LICENSE) lizenziert werden.

---

Vielen Dank, dass Sie dazu beitragen, AZD For Beginners zu einer noch besseren Lernressource für die Community zu machen!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->