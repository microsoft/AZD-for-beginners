# Passwortloser Azure-OpenAI-Chat

Dieses Beispiel für Fortgeschrittene erstellt ein **dediziertes Microsoft Foundry-Konto, Projekt,
und eine Modellbereitstellung**, und führt anschließend eine Python-Chat-CLI auf Ihrem Rechner aus. Sie verwendet
die Microsoft Entra-Anmeldung und die OpenAI **v1 Responses API**. Es ist kein API-Schlüssel, kein Passwort,
Key Vault-Geheimnis oder gehostete Chat-Anwendung erforderlich.

Der Standard ist `gpt-6.1-sol`, Version `2026-09-29`, `GlobalStandard`, Kapazität 10.
Der Azure-Modellkatalog führte diese Version als `GenerallyAvailable` in East US 2
am 10. Dezember 2026. Verfügbarkeit und Kontingente hängen von Ihrem Abonnement ab. Prüfen Sie
den aktuellen Katalog und [Hinweise zum Modelllebenszyklus](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
vor der Bereitstellung; wählen Sie keine veralteten oder außer Betrieb genommenen Versionen aus.

## Was Sie lernen werden

- Stellen Sie ein isoliertes Foundry-Projekt und -Modell mit azd/Bicep.
- Gewähren Sie der angemeldeten Identität `Cognitive Services OpenAI User` Zugriff.
- Verwenden Sie die automatische Tokenaktualisierung, ohne Anmeldedaten in der Anwendung zu speichern.
- Behalten Sie den Gesprächsverlauf lokal und interpretieren Sie die Nutzung, ohne Kosten zu erfinden.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Voraussetzungen

Verwenden Sie die aktuelle stabile Version [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(geprüfte Version: **1.40.2**), Azure CLI und Python **3.11+**. Das Konto, das die
Bereitstellung durchführt, muss berechtigt sein, Foundry-Ressourcen, Modellbereitstellungen und
Rollenzuweisungen zu erstellen. Für die Inferenz wird die angemeldete Identität verwendet, statt sich ausschließlich auf
Berechtigungen zur Ressourcenverwaltung zu stützen.

```bash
azd auth login
az login
azd version
az version
```

Wählen Sie für jedes Tool das vorgesehene Abonnement aus. Kopieren Sie keine Tokens oder kontobezogene
Details in den Quellcode, in Screenshots, Fehlerberichte oder PR-Beschreibungen.

## Bereitstellen und ausführen

Initialisieren Sie die Umgebung des Beispiels im Stammverzeichnis des Repositorys:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

Überprüfen Sie die Änderungen an Ressourcen und Rollenzuweisungen, bevor Sie zustimmen. Es gibt keine
Anwendungsdienste in `azure.yaml`; `azd provision` erstellt die Infrastruktur.
Das Projekt heißt `chat-learning` innerhalb des neu erstellten Kontos.

**Bash:**

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

**PowerShell:**

```powershell
$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT
$env:AZURE_OPENAI_MODEL = azd env get-value AZURE_OPENAI_MODEL
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r src\requirements.txt
python src\chat.py
```

Erwartet: Der Modellname und das Tokenlimit werden angezeigt, gefolgt von `You:`.
einer kurzen Begrüßung. Eine erfolgreiche Antwort enthält Text und eine Tokenanzahl größer null.
Das SDK verwendet `DefaultAzureCredential` und aktualisiert Tokens automatisch.
Die Authentifizierung mit lokalem Schlüssel ist für das Konto deaktiviert.

Befehle: `stats`, `clear`, und `quit`/`exit`. `clear` entfernt den Gesprächsverlauf
behält jedoch die Gesamtnutzungswerte der Sitzung bei. Anfragen legen `store=False`; die Anwendung
speichert ihren Verlauf ausschließlich im Arbeitsspeicher. Dies ist keine Garantie dafür, dass dienstseitig keine
Protokollierung oder Aufbewahrung erfolgt: Prüfen Sie die Richtlinien Ihres Dienstes zum Umgang mit Daten.

## Konfiguration und Kosten

| Laufzeitvariable | Bedeutung |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Erforderlicher HTTPS-Ressourcenendpunkt ohne API-Pfad |
| `AZURE_OPENAI_MODEL` | Bereitstellungsname; Standardwert `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Ausgabebudget einschließlich Reasoning; Standardwert 4096, Bereich 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | Optionaler USD-Satz pro 1.000 Eingabetoken |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | Optionaler USD-Satz pro 1.000 Ausgabetoken |

Legen Sie **beide** Preise fest oder gar keine. Ohne sie meldet die CLI `not configured`,
keine irreführende Schätzung von null Dollar. Tarife werden nie aus einem Deployment-
Namen abgeleitet. Konfigurierte Schätzungen berücksichtigen keine Rabatte für zwischengespeicherte Eingaben, SKU-/Region
Unterschiede, Wiederholungsversuche oder Steuern; überprüfen Sie [die aktuellen Preise](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

Um ein anderes aktuelles Modell auszuwählen, ändern Sie `openAIModelName`, `openAIModelVersion`,
und `openAICapacity` in `infra/main.bicep`, prüfen Sie den Kataloglebenszyklus/SKU/Kontingent und
stellen Sie es erneut bereit. Eine Laufzeitmodellvariable wählt lediglich eine vorhandene Bereitstellung aus.
Das Beispiel lässt die Temperatur bewusst aus, die nicht von jedem
Reasoning-Modell unterstützt wird. Es verwendet `max_output_tokens` anstelle des veralteten `max_tokens`.

## Überprüfen und Fehler beheben

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Dies sind simulierte Regressionstests und kein Nachweis für Cloud-Inferenz. Überprüfen Sie die Live-Inferenz
indem Sie nach der Bereitstellung die CLI ausführen. Testen Sie den Kontext, indem Sie es bitten, sich etwas zu merken
`cedar`, und fragen Sie dann, welches Wort Sie angegeben haben. Der genaue Wortlaut des Modells variiert.

- **403:** prüfen Sie den angemeldeten Mandanten und `Cognitive Services OpenAI User` die Rolle;
  Es kann mehrere Minuten dauern, bis neue Rollenzuweisungen wirksam werden.
- **404:** Überprüfen Sie den Endpunkt, den Bereitstellungsnamen, den Modellstatus und die ausgewählte Umgebung.
- **429:** Warten Sie und überprüfen Sie das regionale Kontingent. Fehlgeschlagene Interaktionen werden nicht in den lokalen Verlauf aufgenommen.
- **Unvollständige Antwort:** Erhöhen Sie das Tokenbudget für die Ausgabe oder überprüfen Sie die Inhaltsfilter.
- **Lange Unterhaltung:** verwenden Sie `clear`; das Beispiel kürzt den Kontext nicht.

Öffentliche Endpunkte sind zu Lernzwecken aktiviert. Ergänzen Sie Anwendungsauthentifizierung und Netzwerk-
kontrollen, Evaluierung, Überwachung und Persistenz, bevor Sie einen gehosteten Dienst erstellen.
Dieses Projekt stellt keine Agenten bereit und bietet weder automatisches Failover noch Produktionshärtung.

## Bereinigung

Überprüfen Sie in diesem Beispielverzeichnis die genauen Ressourcen, bevor Sie bestätigen:

```bash
azd down
```

**Migration:** ältere Revisionen erstellten ein OpenAI-Konto auf API-Schlüsselbasis und einen Key
Vault. Diese Revision erstellt eine andere, passwortlose Konto-/Projekt-Topologie.
Verwenden Sie eine **neue Umgebung**, prüfen Sie anschließend separat jede alte Umgebung und entfernen Sie sie;
eine inkrementelle erneute Bereitstellung löscht nicht automatisch die alten Vault-/Geheimnisse.

[v1-API und Authentifizierung](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [Beispielübersicht](../README.md) · [Kursstartseite](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->