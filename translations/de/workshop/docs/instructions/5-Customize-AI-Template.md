# 5. Eine Vorlage anpassen

[!TIP]
> **NACH ABSCHLUSS DIESES MODULS KÖNNEN SIE:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Eine Baseline festlegen

Verwenden Sie das in den vorherigen Modulen initialisierte Repository [Erste Schritte mit KI-Agenten](https://github.com/Azure-Samples/get-started-with-ai-agents). Notieren Sie vor Änderungen die Vorlagenrevision, die AZD-Version, die ausgewählte Umgebung, die Modellbereitstellung und die funktionierenden Beispielfragen.

Das Beispiel implementiert eine Chat-Anwendung mit einem Agenten. Sie wird **nicht** allein dadurch zu einem Einzelhandelssystem mit zwei Agenten, dass Sie Umgebungsvariablen setzen oder zusätzliche Anweisungsdateien speichern. Zusätzliche Agenten, Tool-Handler, Routing, Autorisierung und Datenzugriff erfordern Anwendungscode.

Prüfen Sie in Foundry die Anweisungen und Tools des aktuell bereitgestellten Agenten. Testen Sie eine Faktenfrage, eine Frage zum Abruf von Informationen und eine Frage, die sich mit den Beispieldaten nicht beantworten lässt. Überprüfen Sie die Zitate anhand der tatsächlichen Quelldokumente, statt anzunehmen, dass eine flüssige Antwort korrekt ist.

## 5.2 Wissensabruf anpassen

Die Vorlage unterstützt dateibasierten Abruf und die optionale Integration mit Azure AI Search. Folgen Sie der [aktuellen Anleitung für AI Search](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md), um Indexierung und Toolkonfiguration einzurichten.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

Das Aktivieren des Dienstes ist nur ein Teil des Abrufs. Bevor Sie eigene Daten hochladen:

1. Vergewissern Sie sich, dass Sie die Dokumente verwenden dürfen, und entfernen Sie sensible Informationen.
2. Wählen Sie ein in Ihrer Region unterstütztes Einbettungsmodell aus und legen Sie die dazu passende Version, den Bereitstellungstyp und die Vektordimensionen fest.
3. Erstellen/befüllen Sie den Index mithilfe des dokumentierten Verfahrens des Beispiels.
4. Konfigurieren Sie das Abruf-Tool des Agenten so, dass es diesen Index verwendet.
5. Testen Sie den Abruf, die Zitate, die Autorisierung und das Verhalten, wenn kein relevantes Dokument vorhanden ist.

Wechseln Sie nicht von `text-embedding-3-small` zu einem anderen Einbettungsmodell, ohne die Dimensionen zu prüfen und die Vektoren bei Bedarf neu zu erstellen/indizieren. Ein Name wie `retail-products` ist weder ein implementierter Katalog noch eine Zugriffssteuerungsrichtlinie.

## 5.3 Ablaufverfolgung und Überwachung

Folgen Sie der [Anleitung zur Beobachtbarkeit des Beispiels](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Stellen Sie sicher, dass die erforderliche Application-Insights-Ressource und die Verbindung bereits vorhanden sind. Wenn Sie Infrastruktureinstellungen ändern, verwenden Sie `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Senden Sie eine Testanforderung und prüfen Sie anschließend die Anwendungsprotokolle der Container App sowie die Ablaufverfolgungsansicht des Agenten in Foundry. Überprüfen Sie Latenz, Toolaufrufe, Fehler und die Korrelation zwischen der Anforderung und der Ablaufverfolgung. Gehen Sie nicht allein deshalb davon aus, dass die Telemetrie verbunden ist, weil die Bereitstellung erfolgreich war.

Lassen Sie `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` deaktiviert, sofern Sie Einwilligung, Schwärzung, Aufbewahrung und Zugriffskontrollen nicht ausdrücklich geprüft haben. Ablaufverfolgungen können sensible Toolargumente oder Dokumentinhalte enthalten, selbst wenn gewöhnliche Anwendungsprotokolle harmlos aussehen.

## 5.4 Agentenauswertung

Der Einstiegspunkt für die Auswertung im Beispiel ist jetzt [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py), kein Verzeichnis `evals/`. Verwenden Sie im Stammverzeichnis des Beispiels eine Python-Umgebung, die den dokumentierten Anforderungen entspricht:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Erfüllen Sie vor dem Ausführen die [Voraussetzungen für die Auswertung](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). Die Tests laden die Konfiguration aus dem ausgewählten `.azure/<environment>/.env`. Vergewissern Sie sich, dass die gewünschte Umgebung ausgewählt ist. Zu den wichtigen Eingaben gehören:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, im vom aktuellen Beispiel geforderten Format (die geprüfte Version verwendet `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, das als Bereitstellung des Bewertungsmodells verwendet wird

Prüfen Sie die Tests, um die Wahl des Evaluators, Schwellenwerte, erforderliche Rollen und Modellkosten zu verstehen. Ein abgeschlossener Lauf bedeutet nicht automatisch, dass das Qualitätskriterium erfüllt ist. Prüfen Sie die Bewertungen, fehlgeschlagenen/fehlerhaften Fälle und die verknüpften Foundry-Ergebnisse.

### Separate AZD-Erweiterung für Auswertungen

Der obige Python-Test ist ein **beispielspezifischer Workflow**. Die optionale Erweiterung `azure.ai.evaluations` ist ein anderer Workflow mit einer eigenen Konfiguration `evals/azure.eval.yaml`. Sie wird separat installiert und ist nicht im allgemein verfügbaren Paket `microsoft.foundry` 1.0 enthalten:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

Eine vollständige Einrichtung der Erweiterung finden Sie unter [Auswertungsworkflows und Migration](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). Verwenden Sie seit agents extension beta.22 nicht mehr die entfernten Befehle `azd ai agent eval`. Die Installation der Erweiterung für Auswertungen konvertiert weder die Python-Tests des Beispiels noch erstellt sie automatisch eine Auswertungskonfiguration.

Verwenden Sie für eine separate **GA-Übung mit gehostetem Agenten** einen leeren Ordner außerhalb des Beispielverzeichnisses dieses Workshops und folgen Sie der [Foundry-Anleitung von lokal zu Cloud](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Dafür benötigen Sie AZD 1.37.0+, das Paket `microsoft.foundry`, Python 3.13+ und eine aktuelle Version von uv. Sie prüfen `azure.yaml`, testen lokal mit Agent Inspector, stellen den Quellcode für einen Remote-Build in Foundry bereit und erstellen/prüfen einen Datensatz und ein Bewertungsraster, bevor Sie `azd ai eval init --name quality` konfigurieren. Ersetzen Sie damit nicht die Tests dieses Beispiels und nehmen Sie nicht an, dass sich durch die Installation des Pakets das Hostingmodell ändert.

## 5.5 Red Teaming für KI und kontinuierliche Auswertung

Das aktuelle Beispiel stellt [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py) bereit. Erfüllen Sie die Voraussetzungen und prüfen Sie vor dem Ausführen das vorgesehene Ziel und die Kosten:

```bash
pytest tests/test_red_teaming.py -s
```

Verwenden Sie eine autorisierte Testbereitstellung und synthetische Daten. Prüfen Sie die generierten Angriffe und Ergebnisse. Dieser Scan belegt nicht, dass eine Anwendung sicher oder konform ist.

Die [Anleitung zur Beobachtbarkeit](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) beschreibt außerdem eine kontinuierliche Auswertung, die beim Start des Containers konfiguriert wird. Dabei werden echte Benutzerinteraktionen ausgewertet, kein generierter Testdatenverkehr, und die Unterstützung durch Evaluatoren variiert je nach Region. Ohne Interaktionen gibt es keine Auswertungseinträge. Überprüfen Sie die installierte Version des Beispiels und die Evaluatorkonfiguration, statt anzunehmen, dass jede Bereitstellung dieselben Standardeinstellungen verwendet.

Die Authentifizierung ist von der Auswertung unabhängig. Folgen Sie der dokumentierten Identitäts- und Zugriffseinrichtung des Beispiels. Es gibt keinen dokumentierten „Fallback für einfache Authentifizierung“, auf den Sie sich zum Schutz eines öffentlichen Endpunkts verlassen können.

## 5.6 Designübung: Anpassung für den Einzelhandel

> [!WARNING]
> **Designübung, keine abgeschlossene Bereitstellung**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Verfassen Sie einen kurzen Plan, der Folgendes behandelt:

| Bereich | Entscheidung und zu erhebende Nachweise |
|------|----------------------------------|
| Zuständigkeiten der Agenten | Beginnen Sie mit einem Agenten oder begründen Sie separate Shopper- und Loyalty-Agenten sowie die Routinglogik |
| Daten | Definieren Sie einen synthetischen Katalog-/Prämiendatensatz und legen Sie fest, wer für Aktualisierungen zuständig ist |
| Tools | Implementieren Sie zuerst schreibgeschützte Handler; legen Sie für Schreibvorgänge Autorisierung und Validierung fest |
| Modelle | Wählen Sie verfügbare Modell-/Versions-/SKU-Kombinationen aus und prüfen Sie das Kontingent; vermeiden Sie die Bereitstellung nicht verwendeter Modelle |
| Abruf | Legen Sie Indexierung, Einbettungsdimensionen, Zitate und Zugriffskontrollen auf Dokumentebene fest |
| Auswertung | Fügen Sie Fälle für erwartete Antworten, nicht unterstützte Fragen, Toolverwendung und Sicherheit mit expliziten Schwellenwerten hinzu |
| Betrieb | Legen Sie Telemetrie, Latenz-/Fehlerbudgets, Kostengrenzen und Zuständigkeit für die Bereinigung fest |

Das Speichern von `custom-agents/shopper-agent-instructions.md` bewirkt nicht, dass das Beispiel die Datei lädt. Suchen Sie den Anwendungscode, der den Agenten erstellt/aktualisiert, verbinden Sie dort Ihre geprüften Anweisungen und überprüfen Sie vor dem Testen die resultierende Agentenversion. Anweisungen können keinen Zugriff auf Daten oder Tools gewähren, die Sie nicht implementiert haben.

Nehmen Sie jeweils nur eine Änderung vor, stellen Sie die betroffenen Komponenten erneut bereit und führen Sie Ihre Baseline-Fragen und Auswertungen erneut aus. Bewahren Sie eine funktionierende Revision zum Vergleich auf. Anregungen zur Architektur finden Sie im [Einzelhandels-Blueprint](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md), der ebenfalls keine vollständige Einzelhandelsanwendung darstellt.

> [!NOTE]
> **NACH ABSCHLUSS DIESES LABORS SOLLTEN SIE FOLGENDES HABEN**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Fahren Sie mit [Infrastruktur abbauen](6-Teardown-Infrastructure.md) fort.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->