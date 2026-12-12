# Einzelhandels-Multi-Agent Infrastruktur-Gerüst

**Fortgeschrittenes Architekturbeispiel – keine funktionierende Multi-Agent Anwendung.**

[Kursstartseite](../../README.md) ·
[Kapitel 5](../../docs/chapter-05-multi-agent/README.md) ·
[Architektur-Blueprint](../retail-scenario.md)

## Was hier bereitgestellt wird

Dieses Verzeichnis enthält eine ARM-Vorlage, Parameter und ein Bash-Bereitstellungsskript.
Es gibt **keinen `azure.yaml` oder Quellcode der Einzelhandelsanwendung**.

| Ressource | Tatsächlicher Zustand nach der Bereitstellung |
|---|---|
| Primäres Azure-OpenAI-Konto | `chat` Bereitstellung mit `gpt-6.1-sol` Version `2026-09-29`, `GlobalStandard` |
| Sekundäres OpenAI-Konto (optional) | `inventory` Bereitstellung, Modell `gpt-5.4-mini` Version `2026-03-17`, `GlobalStandard` |
| Embeddings-Konto (optional) | `embedding` Bereitstellung, `text-embedding-3-small` Version `1`, `GlobalStandard`; keine Indizierungspipeline |
| Grader-OpenAI-Konto | `grader` Bereitstellung, Modell `gpt-6.1-sol` Version `2026-09-29`, `GlobalStandard`; kein Evaluator |
| AI Search | Leerer Dienst; keine Indizes oder Dokumente |
| Speicher | Leer `documents` und `uploads` Blob-Container |
| Cosmos DB | Serverloses Konto, `chathistory` Datenbank, `conversations` Container, partitioniert nach `/userId`, TTL für Elemente von 30 Tagen |
| Container Apps | Router und Frontend werden beide ausgeführt `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` auf Port 80 |
| Key Vault (optional) | Leerer Tresor mit aktiviertem RBAC; **keine Geheimnisse oder Rollenzuweisungen** |
| Application Insights / Log Analytics (optional) | Ressourcen- und Umgebungsprotokollerfassung; keine benutzerdefinierte App-Instrumentierung, Warnungen oder Dashboards |
| Document Intelligence | S0-Konto; kein Dokumentverarbeitungsworkflow |

Legacy Bing Search v7 wurde am 11. August 2025 eingestellt und wird **nicht bereitgestellt**.
Es wurde keine Ersatz-Integration zur Web-Verankerung implementiert.

**Nicht enthalten:** Kunden-/Inventaragenten, Router-`/chat` API, Frontend-Chat-Oberfläche,
Suchschema oder Ingestionsskripte, Azure Container Registry, private Endpunkte,
verwaltete Identities, RBAC-Zuweisungen, automatische Failover, Front Door, Red-Team
Scanner, Evaluierungs-CLI, Authentifizierung oder CI/CD.

Eine ARM-Erfolgsmeldung bestätigt nur die Ressourcenbereitstellung. Sie garantiert nicht
Anwendungsfunktionalität, Sicherheit, Verfügbarkeit oder Produktionsreife.

## Voraussetzungen und Kosten

- Bash (Git Bash/WSL unter Windows) und
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, verfügbar als `python3`, für den schreibgeschützten Modelllebenszyklus bei/SKU//Kontingent
  -Vorabprüfung. Es verwendet ausschließlich die Python-Standardbibliothek.
- Ein Abonnement mit Berechtigungen zum Erstellen aller aufgeführten Ressourcen.
- Prüfen Sie die Verfügbarkeit von **jedes Modell/versions-/SKU in jeder ausgewählten Region** und
  das Kontingent für Ihr Abonnement. Die Standardwerte sind Beispiele, keine Garantien.
  Konsultieren Sie [die Modellverfügbarkeit](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Wählen Sie eine dedizierte Ressourcengruppe, die Sie nach dem Testen löschen können.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Standardstandorte: primär `eastus2`, sekundär `westus3`, Einbettungen `francecentral`;
der Grader verwendet standardmäßig die primäre Region, sofern nicht `graderLocation` angegeben wird.
`--no-multi-region` überspringt Konten für sekundäre Regionen und Einbettungen; es überspringt nicht das
Grader-Konto.

Die Suche wird während der Bereitstellung berechnet, auch wenn sie leer ist. Mindestanzahl der Container-Replikate,
Speicherredundanz, Cosmos DB Anfragen/Speicher, Modell-Token, Document Intelligence
Aufrufe und Protokolleinspeicherung/-speicher können Kosten verursachen. Es gibt **keinen festen oder validierten
monatlichen Gesamtbetrag**. Schätzen Sie die genauen SKUs im
[Azure Preisrechner](https://azure.microsoft.com/pricing/calculator/) und
legen Sie vor der Bereitstellung ein Budget fest.

### Bereitstellungsmodi

Diese Einstellungen sind Ressourcengrößen, **keine Produktions- oder SLA-Zertifizierungen**:

| Modus | Chat / mini / Embedding / Grader Kapazitätseinheiten | Router-Replikate | Frontend-Replikate | Suchstufe | Speicher |
|---|---|---|---|---|---|
| minimal | 10 / 10 / 20 / 5 | 0–3 | 1–2 | basic, 1 Replikat | Standard_LRS |
| standard | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standard, 1 Replikat | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 2 Replikate | Standard_GRS |

Modelkapazitätseinheiten sind modell-/SKU-spezifisch; summieren Sie sie nicht als universelle TPM
Garantie. Premium aktiviert keine zonenredundanten Container Apps: dazu ist
ein zusätzliches Netzwerkdesign erforderlich. Basic Search unterstützt Vektorsuche, unterliegt aber
Dienstlimits; es ist nicht grundsätzlich unvereinbar mit Vektoren.

`GlobalStandard` Die Verarbeitung ist nicht auf die Region des Kontos beschränkt. Wenn Sie
Anforderungen an die Datenresidenz haben, wählen Sie eine unterstützte regionale/data-zone SKU aus und aktualisieren Sie
sowohl die Bereitstellung als auch die zugehörigen Preflight-Prüfungen vor der Verwendung.

## 🚀 Schnelle Bereitstellung

Lesen Sie zuerst `azuredeploy.json` und `azuredeploy.parameters.json`. Die untenstehenden Befehle
erstellen **abrechenbare Azure-Ressourcen**; es sind keine Offline-Checks.

Aus dem Repository-Stammverzeichnis:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

Das Skript verwendet Pfade relativ zu seinem eigenen Verzeichnis und prüft die Anmeldung/Tools/Argumente,
weist Modelle zurück, die nicht als allgemein verfügbar für ihre Regions-/SKU aufgeführt sind, prüft
die aggregierte Modellkapazität anhand des verfügbaren Kontingents und erstellt die Ressourcengruppe, falls sie
nicht vorhanden ist, validiert die Bereitstellung, stellt sie bereit und
zeigt nicht geheime Ausgaben. Es sind keine `jq`, Datenbefüllung, Geheimnisabruf oder
Einrichtung der Anwendung nach der Bereitstellung erforderlich oder ausgeführt.

Verwenden Sie `--subscription "$SUBSCRIPTION_ID"` um ein Abonnement anzusprechen, ohne
gemeinsam genutzte Azure CLI-Standardeinstellungen zu ändern. Für eine schreibgeschützte Modellprüfung führen Sie
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
Führen Sie dessen Offline-Regressionstests mit
`python3 -m unittest discover -s . -p "test_*.py"`.

Die Standardbefehlszeilenwerte des Skripts überschreiben entsprechende Werte in der
Parameterdatei. Bearbeiten Sie die Parameterdatei für Einstellungen wie sekundäre/tertiäre
Regionen; verwenden Sie direkte CLI-Bereitstellung, wenn Sie beliebige Parameterüberschreibungen benötigen:

```bash
az group create --name retail-learning-rg --location eastus2
az deployment group create \
  --resource-group retail-learning-rg \
  --name retail-learning \
  --template-file azuredeploy.json \
  --parameters azuredeploy.parameters.json \
  --parameters projectName=retail environmentName=dev \
    deploymentMode=minimal enableMultiRegion=false
```

Die Bereitstellung kann 15–45 Minuten oder länger dauern und aufgrund regionaler Kontingente oder
Modellspezifischer Lebenszyklusbeschränkungen fehlschlagen. Versuchen Sie nicht blind neu: lesen Sie zuerst die fehlgeschlagene Operation.

## Konfigurationsoptionen

| Parameter | Standardwert in der Vorlage | Bedeutung |
|---|---|---|
| `projectName` | Erforderlich (`retail` in der Parameterdatei) | 3–10 Kleinbuchstaben/Ziffern |
| `location` | Standort der Ressourcengruppe | Primäre Region (`eastus2` in der Parameterdatei) |
| `secondaryLocation` | `westus3` | Region des Mini-Modellkontos |
| `tertiaryLocation` | `francecentral` | Region des Embeddings-Kontos |
| `graderLocation` | Primäre Region | Region des unabhängigen Grader-Kontos |
| `environmentName` | `dev` | `dev`, `staging`, oder `prod`; nur der Name, kein Hardening-Schalter |
| `deploymentMode` | `standard` | SKU/Kapazitätsauswahl |
| `enableMultiRegion` | `true` | Sekundär- und Embeddings-Konten hinzufügen |
| `enableMonitoring` | `true` | Insights hinzufügen/Workspace und Umgebung für die Protokollsammlung |
| `enableSecurity` | `true` | Nur einen leeren Vault mit aktiviertem RBAC erstellen |

Der irreführende `openAiApiVersion` Parameter wurde entfernt: eine Daten-Ebene API-Version
steuert nicht ARM-Ressourcen-Versionen oder Modellversionen. Modellname/-versionspaare
sind in `variables.modelDeployments`; prüfen Sie diese zusammen mit der Bereitstellungs-SKU.

## Bereitstellung überprüfen

Verwenden Sie den Bereitstellungsnamen aus der Skriptausgabe oder `az deployment group list`.
Für die direkte Bereitstellung oben:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Erwartet: Bereitstellungsstatus `Succeeded`. Bei einem Fehler prüfen Sie die Fehlermeldung der Operation.
Die Ausgabe der Ressourcenliste allein ist keine verlässliche Überprüfung des Bereitstellungsstatus.

Testen Sie den Platzhalter **root**, nicht einen nicht vorhandenen Agent-Endpunkt:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Erwartet: HTTP 200 Hello-World-Seite, **keine Chat-Antwort**. Ein HTTP-Fehler zählt
nicht als erfolgreiche Verifizierung.

Um alle vier Modellbereitstellungen mit **ausschließlich synthetischen Eingaben** (kostenpflichtig),
verwenden Sie den kennwortlosen Smoke-Checker. Ihre angemeldete Identität benötigt eine Inferenz-
Rolle wie **Cognitive Services OpenAI User**, mit Geltungsbereich für die neuen Konten oder
deren dedizierte Gruppe. Eine Berechtigung auf der Verwaltungsebene gewährt allein keine Modell-
Inferenz. Die Vorlage weist Ihnen diese Rolle nicht zu.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

Führen Sie dies aus diesem Beispielverzeichnis nach einer **mehrregionalen** Bereitstellung aus. Der
Schnellstart für eine einzelne Region überspringt Inventar und Einbettungen absichtlich, sodass er
diese Prüfung mit vier Bereitstellungen nicht bestehen kann. Legen Sie `SUBSCRIPTION_ID` und `RG` vertraulich fest;
reichen Sie ihre Werte oder die Ausgabe der Bereitstellung nicht ein.

Erwartet: abgeschlossener Chat/Inventar/Grader-Prüfungen mit positiver Token-Nutzung und
zwei endliche, von null verschiedene Embedding-Vektoren mit 1.536 Dimensionen. Die Inventarprüfung verwendet
ein erfundenes Produkt und überprüft dessen SKU. Der Prüfer verwendet kurzlebige Entra
Tokens im Arbeitsspeicher, ruft niemals API-Schlüssel ab, lehnt Weiterleitungen ab und
gibt keine Endpunkte, Ressourcenkennungen, Modelltexte oder Embedding-Werte aus.

Responses-Anfragen setzen `store: false`; dadurch werden die geltenden Richtlinien von Azure für
Azure erhält die synthetischen Test-
Anfragen, und `GlobalStandard` die Verarbeitung kann außerhalb der Kontoregion erfolgen.
Reasoning-Tokens zählen zum Ausgabelimit; eine unvollständige Antwort ist eine
fehlgeschlagene Prüfung und kein erfolgreicher reiner HTTP-Test. Dies sind Smoke-Tests für die Bereitstellung,
kein Nachweis für einen implementierten Agenten, eine Bestandsintegration, eine Retrieval-Pipeline
oder ein regionsübergreifendes Failover.

## 🔧 Nach der Bereitstellung: Nächste Schritte

Dies ist ein **Entwicklungs-Backlog**, keine fertige Übung:

1. Implementieren Sie authentifizierte Kunden-/Inventaragenten und den Router-Vertrag.
2. Implementieren Sie das Frontend und validieren Sie dessen Konfiguration.
3. Erstellen und befüllen Sie einen Suchindex mit einer Dimension/Profile passend zu Ihrem
   Einbettungsmodell, und behandeln Sie Dokumentenfehler und -aktualisierungen.
4. Erstellen Sie ein Registry und konfigurieren Sie Image-Pull-Identität/Berechtigungen.
5. Erstellen und pushen Sie echte Images. Ändern Sie Container-App-Ingress-Ports und Probes,
   um diese Images vor dem Testen anzupassen; Port 80 gehört hier zu den Platzhaltern.
6. Konfigurieren Sie Geheimnisse oder verwaltete Identitäten und bereichsbezogene Data-Plane-Rollen.
   Verweisen Sie nicht auf imaginäre Geheimnisnamen: Diese Vorlage erstellt keine Anwendungsgeheimnisse.
7. Instrumentieren Sie Anwendungen, konfigurieren Sie Warnmeldungen, testen Sie Fehler/Erholung und
   bewerten Sie die Ergebnisse mit repräsentativem Ground Truth und menschlicher Überprüfung.

Siehe den [Architektur-Blueprint](../retail-scenario.md) für Entwurfsgrenzen.

## Fehlerbehebung und Sicherheitsgrenzen

- **Modell nicht verfügbar:** Modell aktualisieren/Version/SKU und Region gemeinsam. Das Skript
  bricht vor der Ressourcenerstellung ab, wenn Lebenszyklus, SKU oder Kontingent nicht bestätigt werden können.
  Direkte `az deployment` Befehle umgehen die Modellvorabprüfung des Skripts.
- **Regionale Search-Kapazitätsprobleme:** `InsufficientResourcesAvailable` können sogar
  nach erfolgreicher ARM-Validierung auftreten. Untersuche den fehlgeschlagenen Bereitstellungsvorgang; Modell-
  kontingentprüfungen reservieren keine Search-Kapazität. Verwende eine genehmigte unterstützte Region
  oder versuche es erst erneut, wenn sich die Kapazität geändert hat, und entferne teilweise erstellte Testressourcen.
- **Überwachung deaktiviert:** das Protokollziel der Umgebung ist `none`, sondern keine
  ungültige leere Log-Analytics-Konfiguration.
- **Nur Platzhalter:** `/chat`, Agentenauswertung und Dateiaufnahme sind nicht vorhanden.
- **Netzwerk/Identität:** öffentliche Endpunkte und lokale Authentifizierung sind aktiviert.
  Allein durch das Aktivieren von Key Vault RBAC werden weder Rollenzuweisungen noch Identitäten erstellt.
- **Produktion:** Füge Authentifizierung, auf den erforderlichen Bereich beschränkte Identitäten, Geheimnisverwaltung,
  geeignete private Netzwerke, ein Verfügbarkeitskonzept und Betriebstests hinzu.
  Modellkonten in mehreren Regionen allein stellen kein Failover bereit.

## Bereinigung

Es gibt hier kein AZD-Projekt; `azd down` ist nicht der Bereinigungsbefehl.
Nachdem Sie geprüft haben, dass die Gruppe nur Ihre Lernressourcen enthält:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Erwartet nach Abschluss der Löschung: `false`. Soft-gelöschte Ressourcen von Key Vault und Cognitive Services
können Namen behalten; das Bereinigen erfordert entsprechende Berechtigungen.
Überprüfen Sie Kostenmanagement auf verzögerte Nutzungsgebühren.

[Ein Problem melden](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->