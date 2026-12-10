# Przewodnik do nauki — kompleksowe cele edukacyjne

**Nawigacja ścieżki nauki**
- **📚 Strona główna kursu**: [AZD dla początkujących](../README.md)
- **📖 Rozpocznij naukę**: [Rozdział 1: Podstawy i szybki start](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Śledzenie postępów**: [Ukończenie kursu](../README.md#-course-completion--certification)

## Wprowadzenie

Ten kompleksowy przewodnik do nauki zawiera uporządkowane cele edukacyjne, kluczowe pojęcia, ćwiczenia praktyczne i materiały do sprawdzania wiedzy, które pomogą Ci opanować Azure Developer CLI (azd). Korzystaj z tego przewodnika, aby śledzić postępy i upewnić się, że omówiono wszystkie istotne tematy.

## Cele nauki

Po ukończeniu tego przewodnika będziesz potrafić:
- Opanować wszystkie podstawowe i zaawansowane zagadnienia dotyczące Azure Developer CLI
- Rozwinąć praktyczne umiejętności wdrażania aplikacji na platformie Azure i zarządzania nimi
- Nabrać pewności w rozwiązywaniu problemów z wdrożeniami i ich optymalizacji
- Zrozumieć praktyki wdrażania gotowe do użycia w środowisku produkcyjnym oraz kwestie bezpieczeństwa

## Efekty nauki

Po ukończeniu wszystkich części tego przewodnika będziesz potrafić:
- Projektować, wdrażać i zarządzać kompletnymi architekturami aplikacji za pomocą azd
- Wdrażać kompleksowe strategie monitorowania, zabezpieczeń i optymalizacji kosztów
- Samodzielnie rozwiązywać złożone problemy z wdrożeniami
- Tworzyć niestandardowe szablony i współtworzyć społeczność azd

## Struktura nauki obejmująca 8 rozdziałów

### Rozdział 1: Podstawy i szybki start (Tydzień 1)
**Czas trwania**: 30–45 minut | **Poziom trudności**: ⭐

#### Cele nauki
- Zrozumienie podstawowych pojęć i terminologii Azure Developer CLI
- Pomyślna instalacja i konfiguracja AZD na używanej platformie deweloperskiej
- Wdrożenie pierwszej aplikacji przy użyciu istniejącego szablonu
- Sprawne poruszanie się po interfejsie wiersza poleceń AZD

#### Kluczowe zagadnienia do opanowania
- Struktura projektu AZD i jego składniki (azure.yaml, infra/, src/)
- Przepływy pracy wdrażania oparte na szablonach
- Podstawy konfiguracji środowiska
- Zarządzanie grupami zasobów i subskrypcjami

#### Ćwiczenia praktyczne
1. **Weryfikacja instalacji**: Zainstaluj AZD i zweryfikuj instalację za pomocą `azd version`
2. **Pierwsze wdrożenie**: Pomyślnie wdróż szablon todo-nodejs-mongo
3. **Konfiguracja środowiska**: Skonfiguruj pierwsze zmienne środowiskowe
4. **Przeglądanie zasobów**: Przeglądaj wdrożone zasoby w witrynie Azure Portal

#### Pytania sprawdzające
- Jakie są podstawowe składniki projektu AZD?
- Jak zainicjować nowy projekt na podstawie szablonu?
- Czym różnią się `azd up` i `azd deploy`?
- Jak zarządzać wieloma środowiskami za pomocą AZD?

---

### Rozdział 2: Programowanie z priorytetem AI (Tydzień 2)
**Czas trwania**: 4–5 godzin z warsztatami | **Poziom trudności**: ⭐⭐

#### Cele nauki
- Integracja usług Microsoft Foundry z przepływami pracy AZD
- Używanie pakietu GA `microsoft.foundry` z AZD 1.37.0+ do tworzenia aplikacji z agentami hostowanymi
- Wdrażanie aplikacji opartych na AI i ich konfigurowanie
- Zrozumienie RAG (generowanie wspomagane wyszukiwaniem) oraz wzorców implementacji
- Zarządzanie wdrożeniami modeli AI i ich skalowaniem

#### Kluczowe zagadnienia do opanowania
- Integracja usługi Microsoft Foundry Models i zarządzanie interfejsami API
- Konfiguracja AI Search i indeksowania wektorowego
- Strategie wdrażania modeli i planowanie pojemności
- Monitorowanie aplikacji AI i optymalizacja wydajności
- Lokalny Agent Inspector a ślady w chmurze, wdrażanie kodu źródłowego i zasoby ewaluacyjne w kontroli wersji

#### Ćwiczenia praktyczne
1. **Wdrożenie czatu AI**: Wdróż szablon azure-search-openai-demo
2. **Implementacja RAG**: Skonfiguruj indeksowanie i pobieranie dokumentów
3. **Konfiguracja modeli**: Skonfiguruj kilka modeli AI do różnych zastosowań
4. **Monitorowanie AI**: Wdróż usługę Application Insights dla obciążeń AI
5. **Hostowany agent GA**: Wykonaj instrukcje z przewodnika dotyczącego [hostowanego agenta](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); porównaj odpowiedzi lokalne i z chmury, sprawdź wynik ewaluacji i zweryfikuj, kto odpowiada za czyszczenie zasobów

#### Pytania sprawdzające
- Jak skonfigurować usługi Microsoft Foundry Models w szablonie AZD?
- Jakie są kluczowe składniki architektury RAG?
- Jak zarządzać pojemnością modeli AI i ich skalowaniem?
- Jakie metryki monitorowania są istotne dla aplikacji AI?
- Które rozszerzenia są zawarte w `microsoft.foundry`, i dlaczego ewaluacje są instalowane osobno?
- Dlaczego lokalne testy agentów nadal generują opłaty za modele platformy Azure?
- Co pozostawia po sobie `azd down` przy ponownym użyciu istniejącego projektu Foundry?

---

### Rozdział 3: Konfiguracja i uwierzytelnianie (Tydzień 3)
**Czas trwania**: 45–60 minut | **Poziom trudności**: ⭐⭐

#### Cele nauki
- Opanowanie strategii konfiguracji i zarządzania środowiskami
- Wdrażanie bezpiecznych wzorców uwierzytelniania i tożsamości zarządzanej
- Porządkowanie zasobów za pomocą właściwych konwencji nazewnictwa
- Konfigurowanie wdrożeń w wielu środowiskach (dev, staging, prod)

#### Kluczowe zagadnienia do opanowania
- Hierarchia środowisk i pierwszeństwo konfiguracji
- Uwierzytelnianie za pomocą tożsamości zarządzanej i jednostki usługi
- Integracja z usługą Key Vault na potrzeby zarządzania wpisami tajnymi
- Zarządzanie parametrami specyficznymi dla środowiska

#### Ćwiczenia praktyczne
1. **Konfiguracja wielu środowisk**: Skonfiguruj środowiska dev, staging i prod
2. **Konfiguracja zabezpieczeń**: Wdróż uwierzytelnianie za pomocą tożsamości zarządzanej
3. **Zarządzanie wpisami tajnymi**: Zintegruj usługę Azure Key Vault z aplikacją, aby chronić poufne dane
4. **Zarządzanie parametrami**: Utwórz konfiguracje specyficzne dla środowisk

#### Pytania sprawdzające
- Jak skonfigurować różne środowiska za pomocą AZD?
- Jakie są zalety używania tożsamości zarządzanej zamiast jednostek usługi?
- Jak bezpiecznie zarządzać wpisami tajnymi aplikacji?
- Jaka jest hierarchia konfiguracji w AZD?

---

### Rozdział 4: Infrastruktura jako kod i wdrażanie (Tydzień 4–5)
**Czas trwania**: 1–1,5 godziny | **Poziom trudności**: ⭐⭐⭐

#### Cele nauki
- Tworzenie i dostosowywanie szablonów infrastruktury Bicep
- Wdrażanie zaawansowanych wzorców i przepływów pracy wdrażania
- Zrozumienie strategii aprowizacji zasobów
- Projektowanie skalowalnych architektur obejmujących wiele usług

- Wdrażanie aplikacji konteneryzowanych za pomocą Azure Container Apps i AZD


#### Kluczowe zagadnienia do opanowania
- Struktura szablonów Bicep i sprawdzone metody
- Zależności między zasobami i kolejność wdrażania
- Pliki parametrów i modularność szablonów
- Niestandardowe punkty zaczepienia i automatyzacja wdrażania
- Wzorce wdrażania aplikacji kontenerowych (szybki start, produkcja, mikrousługi)

#### Ćwiczenia praktyczne
1. **Tworzenie niestandardowego szablonu**: Utwórz szablon aplikacji obejmującej wiele usług
2. **Bicep — poziom zaawansowany**: Utwórz modułowe, wielokrotnego użytku składniki infrastruktury
3. **Automatyzacja wdrażania**: Wdróż punkty zaczepienia przed/i po wdrożeniu
4. **Projektowanie architektury**: Wdróż złożoną architekturę mikrousług
5. **Wdrażanie aplikacji kontenerowej**: Wdróż przykłady [Simple Flask API](../../../examples/container-app/simple-flask-api) i [Microservices Architecture](../../../examples/container-app/microservices) za pomocą AZD

#### Pytania sprawdzające
- Jak tworzyć niestandardowe szablony Bicep dla AZD?
- Jakie są sprawdzone metody porządkowania kodu infrastruktury?
- Jak obsługiwać zależności między zasobami w szablonach?
- Jakie wzorce wdrażania umożliwiają aktualizacje bez przestojów?

---

### Rozdział 5: Rozwiązania AI z wieloma agentami (Tydzień 6–7)
**Czas trwania**: 2–3 godziny | **Poziom trudności**: ⭐⭐⭐⭐

#### Cele nauki
- Projektowanie i wdrażanie architektur AI z wieloma agentami
- Orkiestracja współpracy i komunikacji agentów
- Wdrażanie gotowych do użycia w środowisku produkcyjnym rozwiązań AI z monitorowaniem
- Zrozumienie specjalizacji agentów i wzorców przepływu pracy
- Integracja mikrousług konteneryzowanych jako części rozwiązań z wieloma agentami

#### Kluczowe zagadnienia do opanowania
- Wzorce architektur wieloagentowych i zasady projektowania
- Protokoły komunikacji agentów i przepływ danych
- Równoważenie obciążenia i strategie skalowania agentów AI
- Monitorowanie systemów wieloagentowych w środowisku produkcyjnym
- Komunikacja między usługami w środowiskach konteneryzowanych

#### Ćwiczenia praktyczne
1. **Przegląd architektury handlu detalicznego**: Przeanalizuj plan architektury handlu detalicznego i określ, które składniki aplikacji należy zaimplementować przed wdrożeniem
2. **Dostosowywanie agentów**: Zmodyfikuj zachowanie agentów Customer i Inventory
3. **Skalowanie architektury**: Wdróż równoważenie obciążenia i automatyczne skalowanie
4. **Monitorowanie środowiska produkcyjnego**: Skonfiguruj kompleksowe monitorowanie i alerty
5. **Integracja mikrousług**: Rozszerz przykład [Microservices Architecture](../../../examples/container-app/microservices) o obsługę przepływów pracy opartych na agentach

#### Pytania sprawdzające
- Jak projektować skuteczne wzorce komunikacji między agentami?
- Jakie kwestie należy uwzględnić przy skalowaniu obciążeń agentów AI?
- Jak monitorować i debugować systemy AI z wieloma agentami?
- Jakie wzorce produkcyjne zapewniają niezawodność agentów AI?

---

### Rozdział 6: Weryfikacja i planowanie przed wdrożeniem (Tydzień 8)
**Czas trwania**: 1 godzina | **Poziom trudności**: ⭐⭐

#### Cele nauki
- Przeprowadzanie kompleksowego planowania pojemności i weryfikacji zasobów
- Wybór optymalnych jednostek SKU platformy Azure pod kątem opłacalności
- Wdrażanie zautomatyzowanych kontroli i weryfikacji przed wdrożeniem
- Planowanie wdrożeń z uwzględnieniem strategii optymalizacji kosztów

#### Kluczowe zagadnienia do opanowania
- Limity przydziałów zasobów platformy Azure i ograniczenia pojemności
- Kryteria wyboru jednostek SKU i optymalizacja kosztów
- Zautomatyzowane skrypty weryfikacyjne i testowanie
- Planowanie wdrożenia i ocena ryzyka

#### Ćwiczenia praktyczne
1. **Analiza pojemności**: Przeanalizuj wymagania dotyczące zasobów swoich aplikacji
2. **Optymalizacja jednostek SKU**: Porównaj i wybierz opłacalne warstwy usług
3. **Automatyzacja weryfikacji**: Wdróż skrypty kontroli przed wdrożeniem
4. **Planowanie kosztów**: Przygotuj szacunki kosztów wdrożenia i budżety

#### Pytania sprawdzające
- Jak zweryfikować pojemność platformy Azure przed wdrożeniem?
- Jakie czynniki wpływają na wybór jednostek SKU?
- Jak zautomatyzować weryfikację przed wdrożeniem?
- Jakie strategie pomagają optymalizować koszty wdrożeń?

---

### Rozdział 7: Rozwiązywanie problemów i debugowanie (Tydzień 9)
**Czas trwania**: 1–1,5 godziny | **Poziom trudności**: ⭐⭐

#### Cele nauki
- Opracowanie systematycznych metod debugowania wdrożeń AZD
- Rozwiązywanie typowych problemów z wdrożeniami i konfiguracją
- Debugowanie problemów związanych z AI i problemów z wydajnością
- Wdrażanie monitorowania i alertów umożliwiających proaktywne wykrywanie problemów

#### Kluczowe zagadnienia do opanowania
- Techniki diagnostyczne i strategie rejestrowania
- Typowe wzorce awarii i sposoby ich rozwiązywania
- Monitorowanie i optymalizacja wydajności
- Procedury reagowania na incydenty i odzyskiwania sprawności

#### Ćwiczenia praktyczne
1. **Umiejętności diagnostyczne**: Ćwicz na celowo uszkodzonych wdrożeniach
2. **Analiza dzienników**: Skutecznie korzystaj z Azure Monitor i Application Insights
3. **Dostrajanie wydajności**: Optymalizuj aplikacje działające wolno
4. **Procedury odzyskiwania**: Wdróż tworzenie kopii zapasowych i odzyskiwanie po awarii

#### Pytania sprawdzające
- Jakie są najczęstsze awarie wdrożeń AZD?
- Jak debugować problemy z uwierzytelnianiem i uprawnieniami?
- Jakie strategie monitorowania pomagają zapobiegać problemom w środowisku produkcyjnym?
- Jak optymalizować wydajność aplikacji na platformie Azure?

---

### Rozdział 8: Wzorce produkcyjne i korporacyjne (Tydzień 10–11)
**Czas trwania**: 2–3 godziny | **Poziom trudności**: ⭐⭐⭐⭐

#### Cele nauki
- Wdrażanie strategii wdrażania klasy korporacyjnej
- Projektowanie wzorców zabezpieczeń i ram zgodności
- Ustanawianie monitorowania, ładu i zarządzania kosztami
- Tworzenie skalowalnych potoków CI/CD z integracją AZD
- Stosowanie sprawdzonych metod wdrażania aplikacji kontenerowych w środowisku produkcyjnym (zabezpieczenia, monitorowanie, koszty, CI/CD)

#### Kluczowe zagadnienia do opanowania
- Wymagania dotyczące zabezpieczeń i zgodności w przedsiębiorstwie
- Ramy ładu i wdrażanie zasad
- Zaawansowane monitorowanie i zarządzanie kosztami
- CI/CD — integracja i zautomatyzowane potoki wdrażania
- Strategie wdrażania blue-green i canary dla obciążeń konteneryzowanych

#### Ćwiczenia praktyczne
1. **Zabezpieczenia w przedsiębiorstwie**: Wdróż kompleksowe wzorce zabezpieczeń
2. **Ramy ładu**: Skonfiguruj Azure Policy i zarządzanie zasobami
3. **Zaawansowane monitorowanie**: Utwórz pulpity nawigacyjne i zautomatyzowane alerty
4. **CI/Integracja CD**: Zbuduj zautomatyzowane potoki wdrażania
5. **Aplikacje kontenerowe w środowisku produkcyjnym**: Zastosuj zabezpieczenia, monitorowanie i optymalizację kosztów w przykładzie [Microservices Architecture](../../../examples/container-app/microservices) przykład

#### Pytania sprawdzające
- Jak wdrażać zabezpieczenia klasy korporacyjnej w rozwiązaniach wykorzystujących AZD?
- Jakie wzorce ładu zapewniają zgodność i kontrolę kosztów?
- Jak projektować skalowalne monitorowanie systemów produkcyjnych?
- Jakie wzorce CI/CD najlepiej sprawdzają się w przepływach pracy AZD?

#### Cele nauki
- Zrozumienie podstaw i kluczowych pojęć Azure Developer CLI
- Pomyślna instalacja i konfiguracja azd w środowisku deweloperskim
- Wykonanie pierwszego wdrożenia przy użyciu istniejącego szablonu
- Zapoznanie się ze strukturą projektu azd i jego kluczowymi składnikami

#### Kluczowe zagadnienia do opanowania
- Szablony, środowiska i usługi
- Struktura konfiguracji azure.yaml
- Podstawowe polecenia azd (init, up, down, deploy)
- Zasady infrastruktury jako kodu
- Uwierzytelnianie i autoryzacja na platformie Azure

#### Ćwiczenia praktyczne

**Ćwiczenie 1.1: Instalacja i konfiguracja**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**Ćwiczenie 1.2: Pierwsze wdrożenie**
```text
# Deploy a simple web application:
1. Initialize project in an empty directory: azd init --template todo-nodejs-mongo .
2. Review project structure and configuration files
3. Deploy to Azure: azd up
4. Test the deployed application
5. Clean up resources: azd down
```

**Ćwiczenie 1.3: Analiza struktury projektu**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### Pytania do samooceny
1. Jakie są trzy podstawowe pojęcia związane z architekturą azd?
2. Do czego służy plik azure.yaml?
3. Jak środowiska pomagają zarządzać różnymi celami wdrożeniowymi?
4. Jakich metod uwierzytelniania można używać w azd?
5. Co się stanie po pierwszym uruchomieniu `azd up` ?

---

## Śledzenie postępów i ramy oceny
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**Ćwiczenie 2.2: Zaawansowana konfiguracja**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**Ćwiczenie 2.3: Konfiguracja zabezpieczeń**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### Pytania do samooceny
1. Jak azd obsługuje pierwszeństwo zmiennych środowiskowych?
2. Czym są punkty zaczepienia wdrażania i kiedy należy ich używać?
3. Jak skonfigurować różne jednostki SKU dla różnych środowisk?
4. Jakie konsekwencje dla bezpieczeństwa mają różne metody uwierzytelniania?
5. Jak zarządzać wpisami tajnymi i poufnymi danymi konfiguracyjnymi?

### Moduł 3: Wdrażanie i aprowizacja (Tydzień 4)

#### Cele nauki
- Opanowanie przepływów pracy wdrażania i sprawdzonych metod
- Zrozumienie infrastruktury jako kodu z użyciem szablonów Bicep
- Wdrażanie złożonych architektur obejmujących wiele usług
- Optymalizacja wydajności i niezawodności wdrażania

#### Kluczowe zagadnienia do opanowania
- Struktura szablonów Bicep i moduły
- Zależności między zasobami i kolejność ich wdrażania
- Strategie wdrażania (blue-green, aktualizacje kroczące)
- Wdrażanie w wielu regionach
- Migracje baz danych i zarządzanie danymi

#### Ćwiczenia praktyczne

**Ćwiczenie 3.1: Niestandardowa infrastruktura**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**Ćwiczenie 3.2: Aplikacja wielousługowa**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Ćwiczenie 3.3: Integracja z bazą danych**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Pytania samooceny
1. Jakie są zalety korzystania z Bicep zamiast szablonów ARM?
2. Jak obsługiwać migracje bazy danych we wdrożeniach azd?
3. Jakie strategie umożliwiają wdrożenia bez przestojów?
4. Jak zarządzać zależnościami między usługami?
5. Co należy uwzględnić przy wdrożeniach w wielu regionach?

### Moduł 4: Weryfikacja przed wdrożeniem (Tydzień 5)

#### Cele edukacyjne
- Wdrażanie kompleksowych kontroli przed wdrożeniem
- Opanowanie planowania pojemności i weryfikacji zasobów
- Zrozumienie doboru jednostek SKU i optymalizacji kosztów
- Tworzenie zautomatyzowanych potoków weryfikacji

#### Kluczowe zagadnienia do opanowania
- Limity i przydziały zasobów platformy Azure
- Kryteria doboru jednostek SKU i wpływ na koszty
- Zautomatyzowane skrypty i narzędzia weryfikacyjne
- Metody planowania pojemności
- Testowanie wydajności i optymalizacja

#### Ćwiczenia praktyczne

**Ćwiczenie 4.1: Planowanie pojemności**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**Ćwiczenie 4.2: Weryfikacja przed uruchomieniem**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**Ćwiczenie 4.3: Optymalizacja jednostek SKU**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### Pytania samooceny
1. Jakie czynniki powinny wpływać na decyzje o wyborze jednostek SKU?
2. Jak sprawdzić dostępność zasobów platformy Azure przed wdrożeniem?
3. Jakie są kluczowe elementy systemu kontroli przed uruchomieniem?
4. Jak szacować koszty wdrożenia i kontrolować je?
5. Jakie monitorowanie jest niezbędne do planowania pojemności?

### Moduł 5: Rozwiązywanie problemów i debugowanie (Tydzień 6)

#### Cele edukacyjne
- Opanowanie systematycznych metod rozwiązywania problemów
- Rozwijanie umiejętności debugowania złożonych problemów z wdrażaniem
- Wdrażanie kompleksowego monitorowania i alertów
- Tworzenie procedur reagowania na incydenty i odzyskiwania sprawności

#### Kluczowe zagadnienia do opanowania
- Typowe wzorce awarii wdrożeń
- Techniki analizy i korelowania dzienników
- Monitorowanie wydajności i optymalizacja
- Wykrywanie incydentów bezpieczeństwa i reagowanie na nie
- Odzyskiwanie po awarii i ciągłość działania

#### Ćwiczenia praktyczne

**Ćwiczenie 5.1: Scenariusze rozwiązywania problemów**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Ćwiczenie 5.2: Wdrażanie monitorowania**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**Ćwiczenie 5.3: Reagowanie na incydenty**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Pytania samooceny
1. Jakie jest systematyczne podejście do rozwiązywania problemów z wdrożeniami azd?
2. Jak korelować dzienniki z wielu usług i zasobów?
3. Które metryki monitorowania są najważniejsze dla wczesnego wykrywania problemów?
4. Jak wdrożyć skuteczne procedury odzyskiwania po awarii?
5. Jakie są kluczowe elementy planu reagowania na incydenty?

### Moduł 6: Zaawansowane zagadnienia i najlepsze praktyki (Tygodnie 7–8)

#### Cele edukacyjne
- Wdrażanie wzorców wdrażania klasy korporacyjnej
- Integracja CI/i automatyzacja CD
- Tworzenie niestandardowych szablonów i współtworzenie społeczności
- Zrozumienie zaawansowanych wymagań dotyczących zabezpieczeń i zgodności

#### Kluczowe zagadnienia do opanowania
- Wzorce integracji potoków CI/i CD
- Tworzenie i dystrybucja niestandardowych szablonów
- Zarządzanie i zgodność w przedsiębiorstwie
- Zaawansowane konfiguracje sieci i zabezpieczeń
- Optymalizacja wydajności i zarządzanie kosztami

#### Ćwiczenia praktyczne

**Ćwiczenie 6.1: Integracja CI/i CD**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Ćwiczenie 6.2: Tworzenie niestandardowych szablonów**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**Ćwiczenie 6.3: Wdrożenie w przedsiębiorstwie**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Pytania samooceny
1. Jak zintegrować azd z istniejącymi przepływami pracy CI/i CD?
2. Jakie kwestie należy uwzględnić przy tworzeniu niestandardowych szablonów?
3. Jak wdrażać zarządzanie i zgodność w rozwiązaniach opartych na azd?
4. Jakie są najlepsze praktyki wdrożeń na skalę przedsiębiorstwa?
5. Jak skutecznie współtworzyć społeczność azd?

## Projekty praktyczne

### Projekt 1: Osobista witryna portfolio
**Poziom trudności**: Początkujący  
**Czas trwania**: 1–2 tygodnie

Utwórz i wdróż osobistą witrynę portfolio, korzystając z:
- Hostingu statycznej witryny w usłudze Azure Storage
- Konfiguracji domeny niestandardowej
- Integracji z siecią CDN w celu zapewnienia globalnej wydajności
- Zautomatyzowanego potoku wdrażania

**Rezultaty**:
- Działająca witryna wdrożona na platformie Azure
- Niestandardowy szablon azd do wdrażania portfolio
- Dokumentacja procesu wdrażania
- Analiza kosztów i zalecenia dotyczące optymalizacji

### Projekt 2: Aplikacja do zarządzania zadaniami
**Poziom trudności**: Średnio zaawansowany  
**Czas trwania**: 2–3 tygodnie

Utwórz pełnostosową aplikację do zarządzania zadaniami z:
- Frontendem React wdrożonym w usłudze App Service
- Backendowym interfejsem API Node.js z uwierzytelnianiem
- Bazą danych PostgreSQL z migracjami
- Monitorowaniem Application Insights

**Rezultaty**:
- Kompletna aplikacja z uwierzytelnianiem użytkowników
- Schemat bazy danych i skrypty migracji
- Pulpity nawigacyjne monitorowania i reguły alertów
- Konfiguracja wdrożeń w wielu środowiskach

### Projekt 3: Platforma e-commerce oparta na mikrousługach
**Poziom trudności**: Zaawansowany  
**Czas trwania**: 4–6 tygodni

Zaprojektuj i zaimplementuj platformę e-commerce opartą na mikrousługach:
- Wiele usług API (katalogu, zamówień, płatności i użytkowników)
- Integracja kolejki komunikatów z usługą Service Bus
- Pamięć podręczna Redis w celu optymalizacji wydajności
- Kompleksowe rejestrowanie i monitorowanie

**Przykład referencyjny**: Zobacz [architekturę mikrousług](../../../examples/container-app/microservices) aby zapoznać się z przykładowym rozwiązaniem edukacyjnym obejmującym dwie usługi i przewodnikiem wdrażania. Kolejki, trwałość danych, uwierzytelnianie, przetwarzanie płatności i przygotowanie do środowiska produkcyjnego to osobne zadania projektowe.

**Rezultaty**:
- Kompletna architektura mikrousług
- Wzorce komunikacji między usługami
- Testowanie wydajności i optymalizacja
- Implementacja zabezpieczeń gotowa do użycia w środowisku produkcyjnym

## Ocena i certyfikacja

### Testy wiedzy

Po ukończeniu każdego modułu wykonaj następujące testy:

**Test z modułu 1**: Podstawowe pojęcia i instalacja
- Pytania wielokrotnego wyboru dotyczące podstawowych pojęć
- Praktyczne zadania związane z instalacją i konfiguracją
- Proste ćwiczenie wdrożeniowe

**Test z modułu 2**: Konfiguracja i środowiska
- Scenariusze zarządzania środowiskami
- Ćwiczenia z rozwiązywania problemów konfiguracyjnych
- Implementacja konfiguracji zabezpieczeń

**Test z modułu 3**: Wdrażanie i aprowizacja
- Wyzwania związane z projektowaniem infrastruktury
- Scenariusze wdrażania wielu usług
- Ćwiczenia z optymalizacji wydajności

**Test z modułu 4**: Weryfikacja przed wdrożeniem
- Studia przypadków dotyczące planowania pojemności
- Scenariusze optymalizacji kosztów
- Implementacja potoku weryfikacji

**Test z modułu 5**: Rozwiązywanie problemów i debugowanie
- Ćwiczenia z diagnozowania problemów
- Zadania związane z wdrażaniem monitorowania
- Symulacje reagowania na incydenty

**Test z modułu 6**: Zaawansowane zagadnienia
- Projektowanie potoku CI/i CD
- Tworzenie niestandardowych szablonów
- Scenariusze architektury korporacyjnej

### Końcowy projekt podsumowujący

Zaprojektuj i zaimplementuj kompletne rozwiązanie, które potwierdzi opanowanie wszystkich zagadnień:

**Wymagania**:
- Architektura aplikacji wielowarstwowej
- Wiele środowisk wdrożeniowych
- Kompleksowe monitorowanie i alerty
- Implementacja zabezpieczeń i zgodności
- Optymalizacja kosztów i dostrajanie wydajności
- Kompletna dokumentacja i instrukcje operacyjne

**Kryteria oceny**:
- Jakość implementacji technicznej
- Kompletność dokumentacji
- Przestrzeganie zasad bezpieczeństwa i najlepszych praktyk
- Optymalizacja wydajności i kosztów
- Skuteczność rozwiązywania problemów i monitorowania

## Materiały do nauki i źródła

### Oficjalna dokumentacja
- [Dokumentacja Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Dokumentacja Bicep](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Centrum architektury Azure](https://learn.microsoft.com/en-us/azure/architecture/)

### Materiały społeczności
- [Galeria szablonów AZD](https://azure.github.io/awesome-azd/)
- [Organizacja Azure-Samples w serwisie GitHub](https://github.com/Azure-Samples)
- [Repozytorium Azure Developer CLI w serwisie GitHub](https://github.com/Azure/azure-dev)

### Środowiska ćwiczeniowe
- [Bezpłatne konto platformy Azure](https://azure.microsoft.com/free/)
- [Bezpłatny plan Azure DevOps](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Dodatkowe narzędzia
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Pakiet rozszerzeń Azure Tools](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Zalecenia dotyczące harmonogramu nauki

### Nauka w pełnym wymiarze (8 tygodni)
- **Tygodnie 1–2**: Moduły 1–2 (Pierwsze kroki, konfiguracja)
- **Tygodnie 3–4**: Moduły 3–4 (Wdrażanie, przygotowanie do wdrożenia)
- **Tygodnie 5–6**: Moduły 5–6 (Rozwiązywanie problemów, zaawansowane zagadnienia)
- **Tygodnie 7–8**: Projekty praktyczne i ocena końcowa

### Nauka w niepełnym wymiarze (16 tygodni)
- **Tygodnie 1–4**: Moduł 1 (Pierwsze kroki)
- **Tygodnie 5–7**: Moduł 2 (Konfiguracja i środowiska)
- **Tygodnie 8–10**: Moduł 3 (Wdrażanie i aprowizacja)
- **Tygodnie 11–12**: Moduł 4 (Weryfikacja przed wdrożeniem)
- **Tygodnie 13–14**: Moduł 5 (Rozwiązywanie problemów i debugowanie)
- **Tygodnie 15–16**: Moduł 6 (Zaawansowane zagadnienia i ocena)

---

## Śledzenie postępów i ramy oceny

### Lista kontrolna ukończenia rozdziałów

Śledź postępy w każdym rozdziale, korzystając z poniższych mierzalnych rezultatów:

#### 📚 Rozdział 1: Podstawy i szybki start
- [ ] **Ukończona instalacja**: AZD zainstalowano i sprawdzono na używanej platformie
- [ ] **Pierwsze wdrożenie**: Pomyślnie wdrożono szablon todo-nodejs-mongo
- [ ] **Konfiguracja środowiska**: Skonfigurowano pierwsze zmienne środowiskowe
- [ ] **Nawigacja po zasobach**: Przejrzano wdrożone zasoby w witrynie Azure Portal
- [ ] **Opanowanie poleceń**: Swobodne korzystanie z podstawowych poleceń AZD

#### 🤖 Rozdział 2: Programowanie z podejściem AI-first  
- [ ] **Wdrażanie szablonów AI**: Pomyślnie wdrożono azure-search-openai-demo
- [ ] **Implementacja RAG**: Skonfigurowano indeksowanie i pobieranie dokumentów
- [ ] **Konfiguracja modeli**: Skonfigurowano wiele modeli AI o różnych zastosowaniach
- [ ] **Monitorowanie AI**: Wdrożono Application Insights dla obciążeń AI
- [ ] **Optymalizacja wydajności**: Dostrojono wydajność aplikacji AI

#### ⚙️ Rozdział 3: Konfiguracja i uwierzytelnianie
- [ ] **Konfiguracja wielu środowisk**: Skonfigurowano środowiska dev, staging i prod
- [ ] **Implementacja zabezpieczeń**: Skonfigurowano uwierzytelnianie za pomocą tożsamości zarządzanej
- [ ] **Zarządzanie wpisami tajnymi**: Zintegrowano usługę Azure Key Vault w celu ochrony poufnych danych
- [ ] **Zarządzanie parametrami**: Utworzono konfiguracje specyficzne dla środowisk
- [ ] **Opanowanie uwierzytelniania**: Zaimplementowano bezpieczne wzorce dostępu

#### 🏗️ Rozdział 4: Infrastruktura jako kod i wdrażanie
- [ ] **Tworzenie niestandardowych szablonów**: Utworzono szablon aplikacji wielousługowej
- [ ] **Opanowanie Bicep**: Utworzono modułowe komponenty infrastruktury wielokrotnego użytku
- [ ] **Automatyzacja wdrażania**: Zaimplementowano haki przed wdrożeniem/i po wdrożeniu
- [ ] **Projektowanie architektury**: Wdrożono złożoną architekturę mikrousług
- [ ] **Optymalizacja szablonów**: Zoptymalizowano szablony pod kątem wydajności i kosztów

#### 🎯 Rozdział 5: Wieloagentowe rozwiązania AI
- [ ] **Przegląd architektury sprzedaży detalicznej**: Zidentyfikowano brakujące komponenty aplikacji oraz zaplanowano ich implementację i weryfikację
- [ ] **Dostosowywanie agentów**: Zmodyfikowano zachowania agentów Customer i Inventory
- [ ] **Skalowanie architektury**: Wdrożono równoważenie obciążenia i automatyczne skalowanie
- [ ] **Monitorowanie środowiska produkcyjnego**: Skonfigurowano kompleksowe monitorowanie i alerty
- [ ] **Dostrajanie wydajności**: Zoptymalizowano wydajność systemu wieloagentowego

#### 🔍 Rozdział 6: Weryfikacja i planowanie przed wdrożeniem
- [ ] **Analiza pojemności**: Przeanalizowano wymagania aplikacji dotyczące zasobów
- [ ] **Optymalizacja jednostek SKU**: Wybrano ekonomiczne warstwy usług
- [ ] **Automatyzacja weryfikacji**: Zaimplementowano skrypty kontroli przed wdrożeniem
- [ ] **Planowanie kosztów**: Przygotowano szacunki kosztów wdrożenia i budżety
- [ ] **Ocena ryzyka**: Zidentyfikowano ryzyko wdrożenia i ograniczono je

#### 🚨 Rozdział 7: Rozwiązywanie problemów i debugowanie
- [ ] **Umiejętności diagnostyczne**: Pomyślnie zdebugowano celowo uszkodzone wdrożenia
- [ ] **Analiza dzienników**: Skutecznie użyto usług Azure Monitor i Application Insights
- [ ] **Dostrajanie wydajności**: Zoptymalizowano wolno działające aplikacje
- [ ] **Procedury odzyskiwania**: Wdrożono tworzenie kopii zapasowych i odzyskiwanie po awarii
- [ ] **Konfiguracja monitorowania**: Utworzono proaktywne monitorowanie i alerty

#### 🏢 Rozdział 8: Wzorce produkcyjne i korporacyjne
- [ ] **Zabezpieczenia korporacyjne**: Zaimplementowano kompleksowe wzorce zabezpieczeń
- [ ] **Ramy zarządzania**: Skonfigurowano usługę Azure Policy i zarządzanie zasobami
- [ ] **Zaawansowane monitorowanie**: Utworzono pulpity nawigacyjne i zautomatyzowane alerty
- [ ] **Integracja CI/i CD**: Utworzono zautomatyzowane potoki wdrażania
- [ ] **Wdrażanie zgodności**: Spełniono wymagania dotyczące zgodności w przedsiębiorstwie

### Harmonogram nauki i kamienie milowe

#### Tydzień 1–2: Budowanie podstaw
- **Kamień milowy**: Wdrożenie pierwszej aplikacji AI przy użyciu AZD
- **Weryfikacja**: Działająca aplikacja dostępna pod publicznym adresem URL
- **Umiejętności**: Podstawowe przepływy pracy AZD i integracja usług AI

#### Tydzień 3–4: Opanowanie konfiguracji
- **Kamień milowy**: Wdrożenie w wielu środowiskach z bezpiecznym uwierzytelnianiem
- **Weryfikacja**: Ta sama aplikacja wdrożona w środowiskach dev/staging/prod
- **Umiejętności**: Zarządzanie środowiskami i wdrażanie zabezpieczeń

#### Tydzień 5–6: Ekspertyza w zakresie infrastruktury
- **Kamień milowy**: Niestandardowy szablon złożonej aplikacji wielousługowej
- **Weryfikacja**: Wielokrotnego użytku szablon wdrożony przez innego członka zespołu
- **Umiejętności**: Biegła znajomość Bicep i automatyzacji infrastruktury

#### Tydzień 7–8: Zaawansowana implementacja AI
- **Kamień milowy**: Gotowe do środowiska produkcyjnego rozwiązanie AI oparte na wielu agentach
- **Weryfikacja**: System obsługujący rzeczywiste obciążenie i monitorowany
- **Umiejętności**: Orkiestracja wielu agentów i optymalizacja wydajności

#### Tydzień 9–10: Gotowość do środowiska produkcyjnego
- **Kamień milowy**: Wdrożenie klasy korporacyjnej z pełną zgodnością
- **Weryfikacja**: Pozytywny wynik przeglądu zabezpieczeń i audytu optymalizacji kosztów
- **Umiejętności**: Zarządzanie, monitorowanie i CI/Integracja CD

### Ocena i certyfikacja

#### Metody weryfikacji wiedzy
1. **Praktyczne wdrożenia**: Działające aplikacje dla każdego rozdziału
2. **Przeglądy kodu**: Ocena jakości szablonów i konfiguracji
3. **Rozwiązywanie problemów**: Scenariusze rozwiązywania problemów i rozwiązania
4. **Nauczanie innych uczestników**: Wyjaśniaj zagadnienia innym osobom uczącym się
5. **Wkład w społeczność**: Udostępniaj szablony lub ulepszenia

#### Efekty rozwoju zawodowego
- **Projekty do portfolio**: Wdrożenia edukacyjne i ćwiczenia z architektury; gotowość do produkcji wymaga osobnej implementacji i przeglądu
- **Umiejętności techniczne**: Znajomość AZD i wdrażania rozwiązań AI zgodna ze standardami branżowymi
- **Umiejętność rozwiązywania problemów**: Samodzielne rozwiązywanie problemów i optymalizacja
- **Uznanie społeczności**: Aktywny udział w społeczności deweloperów Azure
- **Rozwój kariery**: Umiejętności bezpośrednio przydatne na stanowiskach związanych z chmurą i AI

#### Wskaźniki sukcesu
- **Wskaźnik powodzenia wdrożeń**: >95% wdrożeń zakończonych powodzeniem
- **Czas rozwiązywania problemów**: <30 minut w przypadku typowych problemów
- **Optymalizacja wydajności**: Możliwe do wykazania usprawnienia kosztów i wydajności
- **Przegląd zabezpieczeń**: Udokumentuj mechanizmy kontroli i pozostałe braki w odniesieniu do wymagań swojej organizacji; ukończenie kursu nie stanowi potwierdzenia zgodności
- **Przekazywanie wiedzy**: Umiejętność wspierania rozwoju innych programistów

### Ciągła nauka i zaangażowanie w społeczność

#### Bądź na bieżąco
- **Aktualizacje Azure**: Śledź informacje o wydaniach Azure Developer CLI
- **Wydarzenia społeczności**: Bierz udział w wydarzeniach dla programistów Azure i AI
- **Dokumentacja**: Współtwórz dokumentację i przykłady dla społeczności
- **Pętla informacji zwrotnej**: Przekazuj opinie na temat treści kursu i usług Azure

#### Rozwój kariery
- **Sieć kontaktów zawodowych**: Nawiąż kontakty z ekspertami Azure i AI
- **Możliwości wystąpień**: Prezentuj zdobytą wiedzę na konferencjach lub spotkaniach
- **Wkład w projekty open source**: Współtwórz szablony i narzędzia AZD
- **Mentoring**: Wspieraj innych programistów w nauce AZD

---

**Nawigacja po rozdziałach:**
- **📚 Strona główna kursu**: [AZD dla początkujących](../README.md)
- **📖 Rozpocznij naukę**: [Rozdział 1: Podstawy i szybki start](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Śledzenie postępów**: Śledź swoje postępy w kompleksowym systemie nauki obejmującym 8 rozdziałów
- **🤝 Społeczność**: [Azure Discord](https://discord.gg/microsoft-azure) — wsparcie i dyskusje

**Śledzenie postępów w nauce**: Skorzystaj z tego uporządkowanego przewodnika, aby opanować Azure Developer CLI poprzez stopniową, praktyczną naukę, która przynosi mierzalne efekty i wspiera rozwój zawodowy.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->