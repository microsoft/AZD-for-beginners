# Lernleitfaden – Umfassende Lernziele

**Navigation durch den Lernpfad**
- **📚 Kursstartseite**: [AZD für Einsteiger](../README.md)
- **📖 Mit dem Lernen beginnen**: [Kapitel 1: Grundlagen und Schnellstart](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Fortschrittsverfolgung**: [Kursabschluss](../README.md#-course-completion--certification)

## Einführung

Dieser umfassende Lernleitfaden bietet strukturierte Lernziele, Schlüsselkonzepte, praktische Übungen und Bewertungsmaterialien, damit Sie Azure Developer CLI beherrschen (azd). Verwenden Sie diesen Leitfaden, um Ihren Fortschritt zu verfolgen und sicherzustellen, dass Sie alle wesentlichen Themen behandelt haben.

## Lernziele

Nach Abschluss dieses Lernleitfadens können Sie:
- alle grundlegenden und fortgeschrittenen Konzepte von Azure Developer CLI beherrschen
- praktische Fähigkeiten für die Bereitstellung und Verwaltung von Azure-Anwendungen entwickeln
- Sicherheit bei der Problembehandlung und Optimierung von Bereitstellungen gewinnen
- Produktionsreife Bereitstellungsverfahren und Sicherheitsaspekte verstehen

## Lernergebnisse

Nach Abschluss aller Abschnitte dieses Lernleitfadens können Sie:
- vollständige Anwendungsarchitekturen mit azd entwerfen, bereitstellen und verwalten
- umfassende Strategien für Überwachung, Sicherheit und Kostenoptimierung umsetzen
- komplexe Bereitstellungsprobleme selbstständig beheben
- benutzerdefinierte Vorlagen erstellen und zur azd-Community beitragen

## Lernstruktur mit 8 Kapiteln

Verwenden Sie [den datierten Beispieldatensatz zur Validierung](../examples/VALIDATION.md) zusammen mit
diesem Leitfaden. Der Dezember-Ausgangsstand ist **azd 1.40.2**; das Mindestversion des Foundry-Bundles ist
**1.37.0** und stellt keine Aussage zur neuesten Version dar. Ein Smoke-Test ist eine kleine Prüfung
eines tatsächlich laufenden Dienstes, zum Beispiel seiner Health-Antwort. Ein erfolgreicher Build
allein beweist nicht, dass der Dienst bereitgestellt wird oder funktioniert.

Beginnen Sie mit dem [Lernpfad für lokale Anwendungen](../examples/README.md#recommended-learning-path).
Verwenden Sie generierte Eingaben und die Microsoft Entra-Identitätsauthentifizierung, keine gespeicherten API-
Schlüssel oder echten Kundendaten. Das Retail-Gerüst und externe Projekte haben
eigene Grenzen hinsichtlich Implementierung, Paketnetzwerk und Bereitstellung. Verwenden Sie die
dokumentierten Nachweise, um eine Übung auszuwählen, statt davon auszugehen, dass jedes Beispiel
unverändert sofort ausgeführt werden kann.

### Kapitel 1: Grundlagen und Schnellstart (Woche 1)
**Dauer**: 75–120 Minuten einschließlich der ersten Bereitstellung | **Komplexität**: ⭐

#### Lernziele
- Die grundlegenden Konzepte und die Terminologie von Azure Developer CLI verstehen
- AZD erfolgreich auf Ihrer Entwicklungsplattform installieren und konfigurieren
- Ihre erste Anwendung mithilfe einer vorhandenen Vorlage bereitstellen
- Die AZD-Befehlszeilenschnittstelle sicher bedienen

#### Zu beherrschende Schlüsselkonzepte
- Projektstruktur und Komponenten von AZD (azure.yaml, infra/, src/)
- Vorlagenbasierte Bereitstellungsabläufe
- Grundlagen der Umgebungskonfiguration
- Verwaltung von Ressourcengruppen und Abonnements

#### Praktische Übungen
1. **Installationsüberprüfung**: Installieren Sie AZD und überprüfen Sie die Installation mit `azd version`
2. **Erste Bereitstellung**: Stellen Sie die [lokale Flask-API](../../../examples/container-app/simple-flask-api) bereit und überprüfen Sie ihre Health- und CRUD-Antworten; beginnen Sie nicht mit den archivierten Todo-Vorlagen
3. **Umgebungseinrichtung**: Konfigurieren Sie Ihre ersten Umgebungsvariablen
4. **Ressourcen erkunden**: Navigieren Sie im Azure-Portal zu den bereitgestellten Ressourcen
5. **Entwicklungsumgebung**: Prüfen Sie `azd version` im [Dev-Container](../docs/chapter-01-foundation/dev-containers.md); unterscheiden Sie zwischen erfolgreichem Image-Build, der Einrichtung nach der Erstellung und dem interaktiven Start
6. **Überprüfung der Bereinigung**: Überprüfen Sie `azd down` für die ausgewählte Umgebung und bestätigen Sie, dass ihre Ressourcen verschwinden; löschen oder bereinigen Sie wiederverwendete Projekte nicht automatisch

#### Bewertungsfragen
- Was sind die Kernkomponenten eines AZD-Projekts?
- Wie initialisieren Sie ein neues Projekt aus einer Vorlage?
- Worin besteht der Unterschied zwischen `azd up` und `azd deploy`?
- Wie verwalten Sie mehrere Umgebungen mit AZD?

---

### Kapitel 2: KI-orientierte Entwicklung (Woche 2)
**Dauer**: 4–5 Stunden einschließlich des Workshops | **Komplexität**: ⭐⭐

#### Lernziele
- Microsoft Foundry-Dienste in AZD-Abläufe integrieren
- Das allgemein verfügbare `microsoft.foundry` Bundle mit AZD 1.37.0+ für die Entwicklung gehosteter Agents verwenden
- KI-gestützte Anwendungen bereitstellen und konfigurieren
- RAG- (Muster für Retrieval-Augmented Generation) verstehen
- Bereitstellungen und Skalierung von KI-Modellen verwalten

#### Zu beherrschende Schlüsselkonzepte
- Integration des Microsoft Foundry Models-Diensts und API-Verwaltung
- Konfiguration von AI Search und Vektorindizierung
- Strategien für die Modellbereitstellung und Kapazitätsplanung
- Überwachung und Leistungsoptimierung von KI-Anwendungen
- Local Agent Inspector im Vergleich zu Cloud-Traces, Quellcodebereitstellung und Evaluierungsressourcen in der Versionsverwaltung

#### Praktische Übungen
1. **Chat ohne Kennwort**: Folgen Sie der Anleitung für die [lokale Chat-CLI](../../../examples/azure-openai-chat) um die dedizierten Ressourcen bereitzustellen und eine synthetische Antwort sowie den Gesprächsverlauf zu überprüfen
2. **Optionales RAG-Projekt**: Lesen Sie den [Bereitstellungsplan für Search + OpenAI](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) bevor Sie generierte Dokumente indizieren; der Backend-Image-Build bestätigt nicht die Funktionsfähigkeit der gesamten Anwendung
3. **Modellkonfiguration**: Richten Sie mehrere KI-Modelle für unterschiedliche Zwecke ein
4. **KI-Überwachung**: Implementieren Sie Application Insights für KI-Workloads
5. **Gehosteter Agent (allgemein verfügbar)**: Folgen Sie der Anleitung für [gehostete Agents](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); vergleichen Sie lokale Antworten mit Cloud-Antworten, überprüfen Sie ein Evaluierungsergebnis und kontrollieren Sie die Zuständigkeit für die Bereinigung

#### Bewertungsfragen
- Wie konfigurieren Sie Microsoft Foundry Models-Dienste in einer AZD-Vorlage?
- Was sind die zentralen Komponenten einer RAG-Architektur?
- Wie verwalten Sie Kapazität und Skalierung von KI-Modellen?
- Welche Überwachungsmetriken sind für KI-Anwendungen wichtig?
- Welche Erweiterungen sind in `microsoft.foundry`enthalten, und warum werden Evaluierungen separat installiert?
- Warum verursachen lokale Agententests weiterhin Kosten für Azure-Modelle?
- Was bleibt durch `azd down` zurück, wenn Sie ein vorhandenes Foundry-Projekt wiederverwenden?
- Warum beweist eine funktionierende lokale Chat-CLI nicht, dass eine Anwendung mit gehostetem Agent oder RAG bereitgestellt wurde?

---

### Kapitel 3: Konfiguration und Authentifizierung (Woche 3)
**Dauer**: 90–150 Minuten einschließlich Integrationsübungen | **Komplexität**: ⭐⭐

#### Lernziele
- Strategien zur Konfiguration und Verwaltung von Umgebungen beherrschen
- Sichere Authentifizierungsmuster und verwaltete Identitäten implementieren
- Ressourcen mit geeigneten Benennungskonventionen organisieren
- Bereitstellungen in mehreren Umgebungen konfigurieren (dev, staging, prod)

#### Zu beherrschende Schlüsselkonzepte
- Umgebungshierarchie und Konfigurationspriorität
- Authentifizierung mit verwalteter Identität und Dienstprinzipal
- Key Vault zur Verwaltung von Geheimnissen integrieren
- Umgebungsspezifische Parameterverwaltung

#### Praktische Übungen
1. **Einrichtung mehrerer Umgebungen**: Konfigurieren Sie dev-, staging- und prod-Umgebungen
2. **Sicherheitskonfiguration**: Implementieren Sie die Authentifizierung mit verwalteter Identität
3. **Verwaltung von Geheimnissen**: Integrieren Sie Azure Key Vault für sensible Daten
4. **Parameterverwaltung**: Erstellen Sie umgebungsspezifische Konfigurationen

#### Bewertungsfragen
- Wie konfigurieren Sie verschiedene Umgebungen mit AZD?
- Welche Vorteile bietet die Verwendung einer verwalteten Identität gegenüber Dienstprinzipalen?
- Wie verwalten Sie Anwendungsgeheimnisse sicher?
- Wie sieht die Konfigurationshierarchie in AZD aus?

---

### Kapitel 4: Infrastruktur als Code und Bereitstellung (Woche 4–5)
**Dauer**: 2–3 Stunden Lesezeit; planen Sie zusätzliche Zeit für die Bereitstellung ein | **Komplexität**: ⭐⭐⭐

#### Lernziele
- Bicep-Infrastrukturvorlagen erstellen und anpassen
- Fortgeschrittene Bereitstellungsmuster und -abläufe implementieren
- Strategien zur Ressourcenbereitstellung verstehen
- Skalierbare Architekturen mit mehreren Diensten entwerfen

- Containerisierte Anwendungen mit Azure Container Apps und AZD bereitstellen


#### Zu beherrschende Schlüsselkonzepte
- Struktur und bewährte Methoden für Bicep-Vorlagen
- Ressourcenabhängigkeiten und Bereitstellungsreihenfolge
- Parameterdateien und Modularität von Vorlagen
- Benutzerdefinierte Hooks und Bereitstellungsautomatisierung
- Bereitstellungsmuster für Container-Apps (Schnellstart, Produktion, Microservices)

#### Praktische Übungen
1. **Benutzerdefinierte Vorlage erstellen**: Erstellen Sie eine Vorlage für eine Anwendung mit mehreren Diensten
2. **Bicep-Kenntnisse vertiefen**: Erstellen Sie modulare, wiederverwendbare Infrastrukturkomponenten
3. **Bereitstellungsautomatisierung**: Implementieren Sie Hooks vor/und nach der Bereitstellung
4. **Architekturentwurf**: Stellen Sie eine komplexe Microservices-Architektur bereit
5. **Bereitstellung von Container-Apps**: Stellen Sie die [einfache Flask-API](../../../examples/container-app/simple-flask-api) und die Beispiele für [Microservices-Architekturen](../../../examples/container-app/microservices) mit AZD bereit

#### Bewertungsfragen
- Wie erstellen Sie benutzerdefinierte Bicep-Vorlagen für AZD?
- Welche bewährten Methoden gibt es für die Organisation von Infrastrukturcode?
- Wie behandeln Sie Ressourcenabhängigkeiten in Vorlagen?
- Welche Bereitstellungsmuster unterstützen Updates ohne Ausfallzeit?

---

### Kapitel 5: KI-Lösungen mit mehreren Agents (Woche 6–7)
**Dauer**: 2–3 Stunden | **Komplexität**: ⭐⭐⭐⭐

#### Lernziele
- Architekturen mit mehreren KI-Agents entwerfen und implementieren
- Koordination und Kommunikation zwischen Agents orchestrieren
- Die für den Produktionseinsatz erforderlichen Implementierungs- und Überwachungsarbeiten ermitteln
- Spezialisierung von Agents und Workflow-Muster verstehen
- Containerisierte Microservices als Teil von Lösungen mit mehreren Agents integrieren

#### Zu beherrschende Schlüsselkonzepte
- Architekturmuster und Entwurfsprinzipien für mehrere Agents
- Kommunikationsprotokolle und Datenfluss zwischen Agents
- Strategien für Lastverteilung und Skalierung von KI-Agents
- Produktionsüberwachung für Systeme mit mehreren Agents
- Dienst-zu-Dienst-Kommunikation in containerisierten Umgebungen

#### Praktische Übungen
1. **Überprüfung der Retail-Architektur**: Analysieren Sie den Retail-Blueprint und ermitteln Sie, welche Anwendungskomponenten vor der Bereitstellung implementiert werden müssen
2. **Agent-Entwurf**: Spezifizieren Sie das Verhalten der Customer- und Inventory-Agents als Implementierungsaufgabe; die Retail-Container enthalten keinen Agent-Code
3. **Architektur skalieren**: Erstellen Sie Entwürfe für Lastverteilungs- und Failover-Tests, statt davon auszugehen, dass diese mitgeliefert werden
4. **Produktionsüberwachung**: Definieren Sie Anforderungen an Überwachung und Warnmeldungen; die Bereitstellung von Application Insights instrumentiert keine Anwendung
5. **Microservices-Integration**: Erweitern Sie das Beispiel [Microservices-Architektur](../../../examples/container-app/microservices) um Workflows auf Agent-Basis zu unterstützen
6. **Optionaler Modell-Smoke-Test**: Überprüfen Sie den Retail- [synthetischen Inferenzprüfer](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) nach separat genehmigter Bereitstellung; alle vier Bereitstellungen sind erforderlich, und Modellinferenz ist kein End-to-End-Test eines Agents

#### Bewertungsfragen
- Wie entwerfen Sie effektive Kommunikationsmuster für mehrere Agents?
- Was sind die wichtigsten Aspekte bei der Skalierung von KI-Agent-Workloads?
- Wie überwachen und debuggen Sie KI-Systeme mit mehreren Agents?
- Welche Produktionsmuster gewährleisten die Zuverlässigkeit von KI-Agents?

---

### Kapitel 6: Validierung und Planung vor der Bereitstellung (Woche 8)
**Dauer**: 2–4 Stunden Lesezeit; planen Sie zusätzliche Zeit für angepasste Labs ein | **Komplexität**: ⭐⭐

#### Lernziele
- Umfassende Kapazitätsplanung und Ressourcenvalidierung durchführen
- Optimale Azure-SKUs im Hinblick auf Kosteneffizienz auswählen
- Automatisierte Vorabprüfungen und Validierungen implementieren
- Bereitstellungen mit Strategien zur Kostenoptimierung planen

#### Zu beherrschende Schlüsselkonzepte
- Azure-Ressourcenkontingente und Kapazitätsbeschränkungen
- Kriterien zur SKU-Auswahl und Kostenoptimierung
- Automatisierte Validierungsskripte und Tests
- Bereitstellungsplanung und Risikobewertung

#### Praktische Übungen
1. **Kapazitätsanalyse**: Analysieren Sie die Ressourcenanforderungen Ihrer Anwendungen
2. **SKU-Optimierung**: Vergleichen Sie Diensttarife und wählen Sie kosteneffiziente Optionen aus
3. **Validierung automatisieren**: Implementieren Sie Prüfskripte vor der Bereitstellung
4. **Kostenplanung**: Erstellen Sie Kostenschätzungen und Budgets für Bereitstellungen

#### Bewertungsfragen
- Wie validieren Sie die Azure-Kapazität vor einer Bereitstellung?
- Welche Faktoren beeinflussen die Auswahl einer SKU?
- Wie automatisieren Sie die Validierung vor der Bereitstellung?
- Welche Strategien helfen bei der Optimierung der Bereitstellungskosten?
- Warum können die ARM-Validierung und das verfügbare Modellkontingent erfolgreich sein, während ein Dienst die Bereitstellung dennoch ablehnt?
- Was sollten Sie tun, wenn Azure eine kontobezogene Bereitstellungsbeschränkung statt eines Kapazitätsengpasses meldet?

---

### Kapitel 7: Problembehandlung und Debugging (Woche 9)
**Dauer**: 1–1,5 Stunden | **Komplexität**: ⭐⭐

#### Lernziele
- Systematische Debugging-Ansätze für AZD-Bereitstellungen entwickeln
- Häufige Bereitstellungs- und Konfigurationsprobleme beheben
- KI-spezifische Probleme und Leistungsprobleme debuggen
- Überwachung und Warnmeldungen zur proaktiven Problemerkennung implementieren

#### Zu beherrschende Schlüsselkonzepte
- Diagnosetechniken und Protokollierungsstrategien
- Häufige Fehlermuster und ihre Lösungen
- Leistungsüberwachung und -optimierung
- Verfahren für Vorfallreaktion und Wiederherstellung

#### Praktische Übungen
1. **Diagnosefähigkeiten**: Üben Sie mit absichtlich fehlerhaften Bereitstellungen
2. **Protokollanalyse**: Verwenden Sie Azure Monitor und Application Insights effektiv
3. **Leistungsoptimierung**: Optimieren Sie Anwendungen mit geringer Leistung
4. **Wiederherstellungsverfahren**: Implementieren Sie Sicherung und Notfallwiederherstellung
5. **Sicherer Umgang mit Fehlern**: Redigieren Sie private Diagnosedaten; beenden Sie den Vorgang und wenden Sie sich an den Azure-Support, wenn eine dienstseitige Bereitstellungsbeschränkung vorliegt, statt Identitäten, Regionen oder APIs zu ändern, um sie zu umgehen

#### Bewertungsfragen
- Was sind die häufigsten Fehler bei AZD-Bereitstellungen?
- Wie debuggen Sie Authentifizierungs- und Berechtigungsprobleme?
- Welche Überwachungsstrategien helfen, Produktionsprobleme zu verhindern?
- Wie optimieren Sie die Anwendungsleistung in Azure?

---

### Kapitel 8: Produktions- und Unternehmensmuster (Woche 10–11)
**Dauer**: 2–3 Stunden | **Komplexität**: ⭐⭐⭐⭐

#### Lernziele
- Bereitstellungsstrategien auf Unternehmensniveau implementieren
- Sicherheitsmuster und Compliance-Frameworks entwerfen
- Überwachung, Governance und Kostenverwaltung etablieren
- Skalierbare CI-/CD-Pipelines mit AZD-Integration erstellen
- Bewährte Methoden für Produktionsbereitstellungen von Container-Apps anwenden (Sicherheit, Überwachung, Kosten, CI-/CD)

#### Zu beherrschende Schlüsselkonzepte
- Anforderungen an Sicherheit und Compliance in Unternehmen
- Governance-Frameworks und Richtlinienimplementierung
- Erweiterte Überwachung und Kostenverwaltung
- CI-/CD-Integration und automatisierte Bereitstellungspipelines
- Blue-Green- und Canary-Bereitstellungsstrategien für containerisierte Workloads

#### Praktische Übungen
1. **Unternehmenssicherheit**: Implementieren Sie umfassende Sicherheitsmuster
2. **Governance-Framework**: Richten Sie Azure Policy und Ressourcenverwaltung ein
3. **Erweiterte Überwachung**: Erstellen Sie Dashboards und automatisierte Warnmeldungen
4. **CI-/CD-Integration**: Erstellen Sie automatisierte Bereitstellungspipelines
5. **Produktionsreife Container Apps**: Wenden Sie Sicherheit, Überwachung und Kostenoptimierung auf die [Microservices-Architektur](../../../examples/container-app/microservices) Beispiel

#### Bewertungsfragen
- Wie implementieren Sie Unternehmenssicherheit in AZD-Bereitstellungen?
- Welche Governance-Muster gewährleisten Compliance und Kostenkontrolle?
- Wie entwerfen Sie eine skalierbare Überwachung für Produktionssysteme?
- Welche CI/CD-Muster eignen sich am besten für AZD-Workflows?

#### Lernziele
- Die Grundlagen und Kernkonzepte der Azure Developer CLI verstehen
- azd erfolgreich in Ihrer Entwicklungsumgebung installieren und konfigurieren
- Ihre erste Bereitstellung mithilfe einer vorhandenen Vorlage abschließen
- Die azd-Projektstruktur erkunden und wichtige Komponenten verstehen

#### Wichtige Konzepte
- Vorlagen, Umgebungen und Dienste
- Struktur der Konfiguration in azure.yaml
- Grundlegende azd-Befehle (init, up, down, deploy)
- Prinzipien von Infrastructure as Code
- Azure-Authentifizierung und -Autorisierung

#### Praktische Übungen

**Übung 1.1: Installation und Einrichtung**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**Übung 1.2: Erste Bereitstellung**
```text
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
```

**Übung 1.3: Analyse der Projektstruktur**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### Selbstbewertungsfragen
1. Was sind die drei Kernkonzepte der azd-Architektur?
2. Welchen Zweck hat die Datei azure.yaml?
3. Wie helfen Umgebungen bei der Verwaltung verschiedener Bereitstellungsziele?
4. Welche Authentifizierungsmethoden können mit azd verwendet werden?
5. Was geschieht, wenn Sie `azd up` zum ersten Mal ausführen?

---

## Fortschrittsverfolgung und Bewertungsrahmen
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**Übung 2.2: Erweiterte Konfiguration**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**Übung 2.3: Sicherheitskonfiguration**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### Selbstbewertungsfragen
1. Wie behandelt azd die Rangfolge von Umgebungsvariablen?
2. Was sind Bereitstellungs-Hooks und wann sollten Sie sie verwenden?
3. Wie konfigurieren Sie unterschiedliche SKUs für verschiedene Umgebungen?
4. Welche Sicherheitsauswirkungen haben die verschiedenen Authentifizierungsmethoden?
5. Wie verwalten Sie Geheimnisse und vertrauliche Konfigurationsdaten?

### Modul 3: Bereitstellung und Bereitstellungsvorbereitung (Woche 4)

#### Lernziele
- Bereitstellungs-Workflows und Best Practices beherrschen
- Infrastructure as Code mit Bicep-Vorlagen verstehen
- Komplexe Architekturen mit mehreren Diensten implementieren
- Leistung und Zuverlässigkeit von Bereitstellungen optimieren

#### Wichtige Konzepte
- Struktur und Module von Bicep-Vorlagen
- Ressourcenabhängigkeiten und Reihenfolge
- Bereitstellungsstrategien (Blue-Green-Bereitstellungen, Rolling Updates)
- Bereitstellungen in mehreren Regionen
- Datenbankmigrationen und Datenverwaltung

#### Praktische Übungen

**Übung 3.1: Benutzerdefinierte Infrastruktur**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**Übung 3.2: Anwendung mit mehreren Diensten**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Übung 3.3: Datenbankintegration**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Selbstbewertungsfragen
1. Welche Vorteile bietet Bicep gegenüber ARM-Vorlagen?
2. Wie behandeln Sie Datenbankmigrationen in azd-Bereitstellungen?
3. Welche Strategien gibt es für Bereitstellungen ohne Ausfallzeiten?
4. Wie verwalten Sie Abhängigkeiten zwischen Diensten?
5. Was ist bei Bereitstellungen in mehreren Regionen zu beachten?

### Modul 4: Validierung vor der Bereitstellung (Woche 5)

#### Lernziele
- Umfassende Prüfungen vor der Bereitstellung implementieren
- Kapazitätsplanung und Ressourcenvalidierung beherrschen
- SKU-Auswahl und Kostenoptimierung verstehen
- Automatisierte Validierungspipelines erstellen

#### Wichtige Konzepte
- Azure-Ressourcenkontingente und -grenzwerte
- Kriterien für die SKU-Auswahl und Auswirkungen auf die Kosten
- Automatisierte Validierungsskripte und -tools
- Methoden zur Kapazitätsplanung
- Leistungstests und Optimierung

#### Praktische Übungen

**Übung 4.1: Kapazitätsplanung**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**Übung 4.2: Prüfungen vor dem Start**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**Übung 4.3: SKU-Optimierung**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### Selbstbewertungsfragen
1. Welche Faktoren sollten die Auswahl einer SKU beeinflussen?
2. Wie überprüfen Sie vor der Bereitstellung die Verfügbarkeit von Azure-Ressourcen?
3. Was sind die wichtigsten Komponenten eines Prüfsystems vor dem Start?
4. Wie schätzen und kontrollieren Sie Bereitstellungskosten?
5. Welche Überwachung ist für die Kapazitätsplanung unerlässlich?

### Modul 5: Problembehandlung und Debugging (Woche 6)

#### Lernziele
- Systematische Methoden zur Problembehandlung beherrschen
- Fachkenntnisse für das Debugging komplexer Bereitstellungsprobleme entwickeln
- Umfassende Überwachung und Warnmeldungen implementieren
- Verfahren zur Reaktion auf Vorfälle und zur Wiederherstellung erstellen

#### Wichtige Konzepte
- Häufige Muster bei Bereitstellungsfehlern
- Techniken zur Protokollanalyse und Korrelation
- Leistungsüberwachung und -optimierung
- Erkennung und Reaktion auf Sicherheitsvorfälle
- Notfallwiederherstellung und Geschäftskontinuität

#### Praktische Übungen

**Übung 5.1: Szenarien zur Problembehandlung**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Übung 5.2: Implementierung der Überwachung**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**Übung 5.3: Reaktion auf Vorfälle**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Selbstbewertungsfragen
1. Wie sieht ein systematisches Vorgehen zur Problembehandlung bei azd-Bereitstellungen aus?
2. Wie korrelieren Sie Protokolle über mehrere Dienste und Ressourcen hinweg?
3. Welche Überwachungsmetriken sind für die frühzeitige Erkennung von Problemen am wichtigsten?
4. Wie implementieren Sie wirksame Verfahren zur Notfallwiederherstellung?
5. Was sind die wichtigsten Bestandteile eines Plans zur Reaktion auf Vorfälle?

### Modul 6: Fortgeschrittene Themen und Best Practices (Woche 7–8)

#### Lernziele
- Bereitstellungsmuster für Unternehmen implementieren
- CI/CD-Integration und Automatisierung beherrschen
- Benutzerdefinierte Vorlagen entwickeln und zur Community beitragen
- Erweiterte Sicherheits- und Compliance-Anforderungen verstehen

#### Wichtige Konzepte
- CI/Integrationsmuster für CD-Pipelines
- Entwicklung und Verteilung benutzerdefinierter Vorlagen
- Governance und Compliance in Unternehmen
- Erweiterte Netzwerk- und Sicherheitskonfigurationen
- Leistungsoptimierung und Kostenverwaltung

#### Praktische Übungen

**Übung 6.1: CI/CD-Integration**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Übung 6.2: Entwicklung benutzerdefinierter Vorlagen**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**Übung 6.3: Implementierung in Unternehmen**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Selbstbewertungsfragen
1. Wie integrieren Sie azd in bestehende CI/CD-Workflows?
2. Was ist bei der Entwicklung benutzerdefinierter Vorlagen besonders zu beachten?
3. Wie implementieren Sie Governance und Compliance in azd-Bereitstellungen?
4. Was sind die Best Practices für Bereitstellungen im Unternehmensmaßstab?
5. Wie können Sie wirksam zur azd-Community beitragen?

## Praxisprojekte

### Projekt 1: Persönliche Portfolio-Website
**Komplexität**: Einsteiger  
**Dauer**: 1–2 Wochen

Erstellen und veröffentlichen Sie eine persönliche Portfolio-Website mit folgenden Funktionen:
- Hosting statischer Websites in Azure Storage
- Konfiguration einer benutzerdefinierten Domäne
- CDN-Integration für globale Leistung
- Automatisierte Bereitstellungspipeline

**Ergebnisse**:
- Funktionsfähige, in Azure bereitgestellte Website
- Benutzerdefinierte azd-Vorlage für Portfolio-Bereitstellungen
- Dokumentation des Bereitstellungsprozesses
- Kostenanalyse und Empfehlungen zur Optimierung

### Projekt 2: Aufgabenverwaltungsanwendung
**Komplexität**: Fortgeschritten  
**Dauer**: 2–3 Wochen

Erstellen Sie eine Full-Stack-Anwendung zur Aufgabenverwaltung mit:
- React-Frontend, bereitgestellt in App Service
- Node.js-API-Backend mit Authentifizierung
- PostgreSQL-Datenbank mit Migrationen
- Überwachung mit Application Insights

**Ergebnisse**:
- Vollständige Anwendung mit Benutzerauthentifizierung
- Datenbankschema und Migrationsskripte
- Überwachungsdashboards und Warnungsregeln
- Bereitstellungskonfiguration für mehrere Umgebungen

### Projekt 3: Microservices-E-Commerce-Plattform
**Komplexität**: Anspruchsvoll  
**Dauer**: 4–6 Wochen

Entwerfen und implementieren Sie eine auf Microservices basierende E-Commerce-Plattform:
- Mehrere API-Dienste (Katalog, Bestellungen, Zahlungen, Benutzer)
- Integration einer Nachrichtenwarteschlange mit Service Bus
- Redis-Cache zur Leistungsoptimierung
- Umfassende Protokollierung und Überwachung

**Referenzbeispiel**: Siehe [Microservices-Architektur](../../../examples/container-app/microservices) für ein Lernbeispiel mit zwei Diensten und eine Bereitstellungsanleitung. Warteschlangen, Persistenz, Authentifizierung, Zahlungsabwicklung und Härtung für den Produktionseinsatz sind separate Projektaufgaben.

**Ergebnisse**:
- Vollständige Microservices-Architektur
- Muster für die dienstübergreifende Kommunikation
- Leistungstests und Optimierung
- Sicherheitsimplementierung für den Produktionseinsatz

## Bewertung und Zertifizierung

### Wissensüberprüfungen

Absolvieren Sie diese Bewertungen nach jedem Modul:

**Bewertung zu Modul 1**: Grundkonzepte und Installation
- Multiple-Choice-Fragen zu den Kernkonzepten
- Praktische Aufgaben zu Installation und Konfiguration
- Einfache Bereitstellungsübung

**Bewertung zu Modul 2**: Konfiguration und Umgebungen
- Szenarien zur Umgebungsverwaltung
- Übungen zur Problembehandlung bei der Konfiguration
- Implementierung der Sicherheitskonfiguration

**Bewertung zu Modul 3**: Bereitstellung und Bereitstellungsvorbereitung
- Herausforderungen beim Infrastrukturentwurf
- Szenarien zur Bereitstellung mehrerer Dienste
- Übungen zur Leistungsoptimierung

**Bewertung zu Modul 4**: Validierung vor der Bereitstellung
- Fallstudien zur Kapazitätsplanung
- Szenarien zur Kostenoptimierung
- Implementierung einer Validierungspipeline

**Bewertung zu Modul 5**: Problembehandlung und Debugging
- Übungen zur Problemdiagnose
- Aufgaben zur Implementierung der Überwachung
- Simulationen zur Reaktion auf Vorfälle

**Bewertung zu Modul 6**: Fortgeschrittene Themen
- CI/Entwurf einer CD-Pipeline
- Entwicklung benutzerdefinierter Vorlagen
- Szenarien zur Unternehmensarchitektur

### Abschließendes Capstone-Projekt

Entwerfen und implementieren Sie eine vollständige Lösung, die Ihre Beherrschung aller Konzepte nachweist:

**Anforderungen**:
- Mehrschichtige Anwendungsarchitektur
- Mehrere Bereitstellungsumgebungen
- Umfassende Überwachung und Warnmeldungen
- Implementierung von Sicherheit und Compliance
- Kostenoptimierung und Leistungsoptimierung
- Vollständige Dokumentation und Runbooks

**Bewertungskriterien**:
- Qualität der technischen Umsetzung
- Vollständigkeit der Dokumentation
- Einhaltung von Sicherheitsanforderungen und Best Practices
- Leistungs- und Kostenoptimierung
- Wirksamkeit der Problembehandlung und Überwachung

## Lernressourcen und Referenzen

### Offizielle Dokumentation
- [Dokumentation zur Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Bicep-Dokumentation](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)

### Community-Ressourcen
- [AZD-Vorlagensammlung](https://azure.github.io/awesome-azd/)
- [GitHub-Organisation Azure-Samples](https://github.com/Azure-Samples)
- [GitHub-Repository der Azure Developer CLI](https://github.com/Azure/azure-dev)

### Übungsumgebungen
- [Kostenloses Azure-Konto](https://azure.microsoft.com/free/)
- [Kostenlose Azure DevOps-Stufe](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Zusätzliche Tools
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Azure Tools Extension Pack](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Empfehlungen zum Lernplan

### Vollzeitstudium (8 Wochen)
- **Wochen 1–2**: Module 1–2 (Erste Schritte, Konfiguration)
- **Wochen 3–4**: Module 3–4 (Bereitstellung, Validierung vor der Bereitstellung)
- **Wochen 5–6**: Module 5–6 (Problembehandlung, fortgeschrittene Themen)
- **Wochen 7–8**: Praxisprojekte und Abschlussbewertung

### Teilzeitstudium (16 Wochen)
- **Wochen 1–4**: Modul 1 (Erste Schritte)
- **Wochen 5–7**: Modul 2 (Konfiguration und Umgebungen)
- **Wochen 8–10**: Modul 3 (Bereitstellung und Bereitstellungsvorbereitung)
- **Wochen 11–12**: Modul 4 (Validierung vor der Bereitstellung)
- **Wochen 13–14**: Modul 5 (Problembehandlung und Debugging)
- **Wochen 15–16**: Modul 6 (Fortgeschrittene Themen und Bewertung)

---

## Fortschrittsverfolgung und Bewertungsrahmen

### Checkliste zum Kapitelabschluss

Verfolgen Sie Ihren Fortschritt in jedem Kapitel anhand dieser messbaren Ergebnisse:

#### 📚 Kapitel 1: Grundlagen und Schnellstart
- [ ] **Installation abgeschlossen**: AZD auf Ihrer Plattform installiert und überprüft
- [ ] **Erste Bereitstellung**: Vorlage todo-nodejs-mongo erfolgreich bereitgestellt
- [ ] **Umgebungseinrichtung**: Erste Umgebungsvariablen konfiguriert
- [ ] **Navigation zu Ressourcen**: Bereitgestellte Ressourcen im Azure-Portal erkundet
- [ ] **Beherrschung der Befehle**: Sicherer Umgang mit grundlegenden AZD-Befehlen

#### 🤖 Kapitel 2: KI-orientierte Entwicklung  
- [ ] **Bereitstellung einer KI-Vorlage**: azure-search-openai-demo erfolgreich bereitgestellt
- [ ] **Implementierung von RAG**: Indizierung und Abruf von Dokumenten konfiguriert
- [ ] **Modellkonfiguration**: Mehrere KI-Modelle für unterschiedliche Zwecke eingerichtet
- [ ] **KI-Überwachung**: Application Insights für KI-Workloads implementiert
- [ ] **Leistungsoptimierung**: Leistung der KI-Anwendung optimiert

#### ⚙️ Kapitel 3: Konfiguration und Authentifizierung
- [ ] **Einrichtung mehrerer Umgebungen**: Entwicklungs-, Staging- und Produktionsumgebungen konfiguriert
- [ ] **Implementierung der Sicherheit**: Authentifizierung mit verwalteter Identität eingerichtet
- [ ] **Verwaltung von Geheimnissen**: Azure Key Vault für vertrauliche Daten integriert
- [ ] **Parameterverwaltung**: Umgebungsspezifische Konfigurationen erstellt
- [ ] **Beherrschung der Authentifizierung**: Sichere Zugriffsmuster implementiert

#### 🏗️ Kapitel 4: Infrastructure as Code und Bereitstellung
- [ ] **Erstellung benutzerdefinierter Vorlagen**: Vorlage für eine Anwendung mit mehreren Diensten erstellt
- [ ] **Bicep-Kenntnisse**: Modulare, wiederverwendbare Infrastrukturkomponenten erstellt
- [ ] **Bereitstellungsautomatisierung**: Pre-/und Post-Bereitstellungs-Hooks implementiert
- [ ] **Architekturentwurf**: Komplexe Microservices-Architektur bereitgestellt
- [ ] **Vorlagenoptimierung**: Vorlagen im Hinblick auf Leistung und Kosten optimiert

#### 🎯 Kapitel 5: KI-Lösungen mit mehreren Agenten
- [ ] **Überprüfung der Einzelhandelsarchitektur**: Fehlende Anwendungskomponenten identifiziert und ihre Implementierung und Validierung geplant
- [ ] **Anpassung von Agenten**: Verhalten der Customer- und Inventory-Agenten angepasst
- [ ] **Skalierung der Architektur**: Lastenausgleich und automatische Skalierung implementiert
- [ ] **Produktionsüberwachung**: Umfassende Überwachung und Warnmeldungen eingerichtet
- [ ] **Leistungsoptimierung**: Leistung des Multi-Agent-Systems optimiert

#### 🔍 Kapitel 6: Validierung und Planung vor der Bereitstellung
- [ ] **Kapazitätsanalyse**: Ressourcenanforderungen für Anwendungen analysiert
- [ ] **SKU-Optimierung**: Kosteneffiziente Service-Tarife ausgewählt
- [ ] **Automatisierung der Validierung**: Prüfskripte für die Zeit vor der Bereitstellung implementiert
- [ ] **Kostenplanung**: Kostenschätzungen und Budgets für die Bereitstellung erstellt
- [ ] **Risikobewertung**: Bereitstellungsrisiken identifiziert und minimiert

#### 🚨 Kapitel 7: Fehlerbehebung und Debugging
- [ ] **Diagnosefähigkeiten**: Absichtlich fehlerhafte Bereitstellungen erfolgreich debuggt
- [ ] **Protokollanalyse**: Azure Monitor und Application Insights effektiv eingesetzt
- [ ] **Leistungsoptimierung**: Langsame Anwendungen optimiert
- [ ] **Wiederherstellungsverfahren**: Sicherung und Notfallwiederherstellung implementiert
- [ ] **Überwachung einrichten**: Proaktive Überwachung und Warnmeldungen eingerichtet

#### 🏢 Kapitel 8: Produktions- und Unternehmensmuster
- [ ] **Unternehmenssicherheit**: Umfassende Sicherheitsmuster implementiert
- [ ] **Governance-Framework**: Azure Policy und Ressourcenverwaltung eingerichtet
- [ ] **Erweiterte Überwachung**: Dashboards und automatisierte Warnmeldungen erstellt
- [ ] **CI/CD-Integration**: Automatisierte Bereitstellungspipelines erstellt
- [ ] **Compliance-Implementierung**: Anforderungen an die Unternehmens-Compliance erfüllt

### Lernzeitplan und Meilensteine

#### Woche 1–2: Grundlagen schaffen
- **Meilenstein**: Erste KI-Anwendung mit AZD bereitstellen
- **Validierung**: Funktionsfähige Anwendung über eine öffentliche URL erreichbar
- **Fähigkeiten**: Grundlegende AZD-Workflows und Integration von KI-Diensten

#### Woche 3–4: Konfiguration meistern
- **Meilenstein**: Bereitstellung in mehreren Umgebungen mit sicherer Authentifizierung
- **Validierung**: Dieselbe Anwendung in der Entwicklungsumgebung bereitgestellt/Staging-Umgebung/Produktionsumgebung
- **Fähigkeiten**: Umgebungsverwaltung und Implementierung von Sicherheitsmaßnahmen

#### Woche 5–6: Infrastrukturkompetenz
- **Meilenstein**: Benutzerdefinierte Vorlage für eine komplexe Anwendung mit mehreren Diensten
- **Validierung**: Wiederverwendbare Vorlage von einem anderen Teammitglied bereitgestellt
- **Fähigkeiten**: Bicep-Kenntnisse und Infrastrukturautomatisierung

#### Woche 7–8: Fortgeschrittene KI-Implementierung
- **Meilenstein**: Produktionsreife KI-Lösung mit mehreren Agenten
- **Validierung**: System bewältigt reale Auslastung mit Überwachung
- **Fähigkeiten**: Orchestrierung mehrerer Agenten und Leistungsoptimierung

#### Woche 9–10: Produktionsbereitschaft
- **Meilenstein**: Bereitstellung auf Unternehmensniveau mit vollständiger Compliance
- **Validierung**: Sicherheitsprüfung und Prüfung der Kostenoptimierung bestanden
- **Fähigkeiten**: Governance, Überwachung und CI/CD-Integration

### Bewertung und Zertifizierung

#### Methoden zur Wissensüberprüfung
1. **Praktische Bereitstellungen**: Funktionsfähige Anwendungen für jedes Kapitel
2. **Code-Reviews**: Bewertung der Qualität von Vorlagen und Konfigurationen
3. **Problemlösung**: Szenarien zur Fehlerbehebung und Lösungen
4. **Wissensvermittlung unter Gleichgesinnten**: Konzepte anderen Lernenden erklären
5. **Beitrag zur Community**: Vorlagen oder Verbesserungen teilen

#### Ergebnisse der beruflichen Weiterentwicklung
- **Portfolio-Projekte**: Lernbereitstellungen und Architekturübungen; Produktionsreife erfordert eine separate Implementierung und Überprüfung
- **Technische Fähigkeiten**: Fachkenntnisse zu AZD und KI-Bereitstellungen nach Industriestandard
- **Problemlösungsfähigkeiten**: Eigenständige Fehlerbehebung und Optimierung
- **Anerkennung in der Community**: Aktive Teilnahme an der Azure-Entwicklercommunity
- **Beruflicher Aufstieg**: Fähigkeiten, die direkt auf Cloud- und KI-Rollen anwendbar sind

#### Erfolgskennzahlen
- **Erfolgsrate bei Bereitstellungen**: >95 % erfolgreiche Bereitstellungen
- **Zeitaufwand für die Fehlerbehebung**: <30 Minuten bei häufig auftretenden Problemen
- **Leistungsoptimierung**: Nachweisbare Verbesserungen bei Kosten und Leistung
- **Sicherheitsprüfung**: Dokumentieren Sie Kontrollen und verbleibende Lücken im Hinblick auf die Anforderungen Ihrer Organisation; der Kursabschluss bescheinigt keine Compliance
- **Wissensvermittlung**: Fähigkeit, andere Entwickler zu betreuen

### Kontinuierliches Lernen und Engagement in der Community

#### Auf dem Laufenden bleiben
- **Azure-Updates**: Versionshinweise zu Azure Developer CLI verfolgen
- **Community-Veranstaltungen**: An Azure- und KI-Entwicklerveranstaltungen teilnehmen
- **Dokumentation**: Zur Community-Dokumentation und zu Beispielen beitragen
- **Feedback-Schleife**: Feedback zu Kursinhalten und Azure-Diensten geben

#### Berufliche Weiterentwicklung
- **Berufliches Netzwerk**: Kontakte zu Azure- und KI-Experten knüpfen
- **Vortragsmöglichkeiten**: Erkenntnisse auf Konferenzen oder Meetups präsentieren
- **Beitrag zu Open Source**: Zu AZD-Vorlagen und -Tools beitragen
- **Mentoring**: Andere Entwickler auf ihrem Lernweg mit AZD begleiten

---

**Kapitelnavigation:**
- **📚 Kursstartseite**: [AZD für Einsteiger](../README.md)
- **📖 Mit dem Lernen beginnen**: [Kapitel 1: Grundlagen und Schnellstart](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Fortschrittsverfolgung**: Verfolgen Sie Ihren Fortschritt im umfassenden Lernsystem mit 8 Kapiteln
- **🤝 Community**: [Azure Discord](https://discord.gg/microsoft-azure) für Unterstützung und Austausch

**Lernfortschritt verfolgen**: Nutzen Sie diesen strukturierten Leitfaden, um die Azure Developer CLI durch schrittweises, praxisorientiertes Lernen mit messbaren Ergebnissen und Vorteilen für die berufliche Weiterentwicklung zu meistern.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->