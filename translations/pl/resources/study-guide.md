# Przewodnik do nauki — kompleksowe cele edukacyjne

**Nawigacja po ścieżce nauki**
- **📚 Strona główna kursu**: [AZD dla początkujących](../README.md)
- **📖 Rozpocznij naukę**: [Rozdział 1: Podstawy i szybki start](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Śledzenie postępów**: [Ukończenie kursu](../README.md#-course-completion--certification)

## Wprowadzenie

Ten kompleksowy przewodnik do nauki zawiera uporządkowane cele edukacyjne, kluczowe pojęcia, ćwiczenia praktyczne i materiały do oceny, które pomogą Ci opanować Azure Developer CLI (azd). Korzystaj z tego przewodnika, aby śledzić postępy i upewnić się, że omówiono wszystkie niezbędne zagadnienia.

## Cele nauki

Po ukończeniu tego przewodnika do nauki będziesz potrafić:
- Opanować wszystkie podstawowe i zaawansowane koncepcje Azure Developer CLI
- Rozwijać praktyczne umiejętności wdrażania aplikacji platformy Azure i zarządzania nimi
- Zyskać pewność w rozwiązywaniu problemów z wdrożeniami i ich optymalizacji
- Rozumieć sprawdzone praktyki wdrażania produkcyjnego oraz zagadnienia związane z bezpieczeństwem

## Efekty nauki

Po ukończeniu wszystkich sekcji tego przewodnika do nauki będziesz potrafić:
- Projektować, wdrażać i zarządzać kompletnymi architekturami aplikacji przy użyciu azd
- Wdrażać kompleksowe strategie monitorowania, zabezpieczeń i optymalizacji kosztów
- Samodzielnie rozwiązywać złożone problemy z wdrażaniem
- Tworzyć niestandardowe szablony i współtworzyć społeczność azd

## Struktura nauki obejmująca 8 rozdziałów

Korzystaj z [datowanego przykładowego rekordu walidacji](../examples/VALIDATION.md) wraz z
tym przewodnikiem. Grudniową wersją bazową jest **azd 1.40.2**; a minimalna wersja pakietu Foundry wynosi
**1.37.0** — nie oznacza to, że jest to najnowsza wersja. Test dymny to proste sprawdzenie
działającej usługi, na przykład sprawdzenie odpowiedzi na żądanie stanu. Samo pomyślne skompilowanie
nie dowodzi, że usługa została wdrożona ani że działa.

Rozpocznij od [ścieżki nauki dotyczącej aplikacji lokalnej](../examples/README.md#recommended-learning-path).
Korzystaj z wygenerowanych danych wejściowych i uwierzytelniania tożsamością Microsoft Entra, a nie z zapisanych kluczy API
ani rzeczywistych danych klientów. Szkielet aplikacji detalicznej i projekty zewnętrzne mają
odrębne ograniczenia dotyczące implementacji, dostępu pakietów do sieci i wdrażania; korzystaj z
zarejestrowanych dowodów, aby wybrać ćwiczenie, zamiast zakładać, że każdy przykład
jest gotowy do uruchomienia bez zmian.

### Rozdział 1: Podstawy i szybki start (Tydzień 1)
**Czas trwania**: 75–120 minut, łącznie z pierwszym wdrożeniem | **Poziom trudności**: ⭐

#### Cele nauki
- Zrozumieć podstawowe pojęcia i terminologię Azure Developer CLI
- Pomyślnie zainstalować i skonfigurować AZD na swojej platformie programistycznej
- Wdrożyć pierwszą aplikację przy użyciu istniejącego szablonu
- Sprawnie poruszać się po interfejsie wiersza polecenia AZD

#### Kluczowe zagadnienia do opanowania
- Struktura i składniki projektu AZD (azure.yaml, infra/, src/)
- Przepływy pracy wdrażania oparte na szablonach
- Podstawy konfiguracji środowiska
- Zarządzanie grupami zasobów i subskrypcjami

#### Ćwiczenia praktyczne
1. **Weryfikacja instalacji**: Zainstaluj AZD i zweryfikuj instalację za pomocą `azd version`
2. **Pierwsze wdrożenie**: Wdróż [lokalne API Flask](../../../examples/container-app/simple-flask-api) i zweryfikuj jego stan oraz odpowiedzi CRUD; nie zaczynaj od zarchiwizowanych szablonów aplikacji todo
3. **Konfiguracja środowiska**: Skonfiguruj pierwsze zmienne środowiskowe
4. **Przeglądanie zasobów**: Przejrzyj wdrożone zasoby w witrynie Azure Portal
5. **Środowisko programistyczne**: Sprawdź `azd version` w [kontenerze deweloperskim](../docs/chapter-01-foundation/dev-containers.md); rozróżnij pomyślne utworzenie obrazu od konfiguracji po utworzeniu i interaktywnego uruchomienia
6. **Weryfikacja czyszczenia**: Przejrzyj `azd down` dla wybranego środowiska i potwierdź usunięcie jego zasobów; nie czyść ani nie usuwaj automatycznie ponownie wykorzystywanych projektów

#### Pytania sprawdzające
- Jakie są podstawowe składniki projektu AZD?
- Jak zainicjować nowy projekt na podstawie szablonu?
- Czym różnią się `azd up` i `azd deploy`?
- Jak zarządzać wieloma środowiskami za pomocą AZD?

---

### Rozdział 2: Programowanie z myślą o AI (Tydzień 2)
**Czas trwania**: 4–5 godzin, łącznie z warsztatami | **Poziom trudności**: ⭐⭐

#### Cele nauki
- Zintegrować usługi Microsoft Foundry z przepływami pracy AZD
- Używać pakietu GA `microsoft.foundry` z AZD 1.37.0 lub nowszym do programowania agentów hostowanych
- Wdrażać aplikacje oparte na AI i konfigurować je
- Zrozumieć wzorce implementacji RAG (generowania wspomaganego wyszukiwaniem) Zarządzać wdrożeniami modeli AI i ich skalowaniem
- Kluczowe zagadnienia do opanowania

#### Integracja usługi Microsoft Foundry Models i zarządzanie interfejsami API
- Integracja usługi Microsoft Foundry Models i zarządzanie interfejsami API
- Konfiguracja AI Search i indeksowanie wektorowe
- Strategie wdrażania modeli i planowanie pojemności
- Monitorowanie aplikacji AI i optymalizacja wydajności
- Lokalny Agent Inspector a ślady w chmurze, wdrażanie kodu źródłowego i zasoby ewaluacyjne w kontroli wersji

#### Ćwiczenia praktyczne
1. **Czat bez hasła**: Postępuj zgodnie z instrukcjami [lokalnego interfejsu CLI czatu](../../../examples/azure-openai-chat) aby aprowizować przeznaczone dla niego zasoby i zweryfikować syntetyczną odpowiedź oraz historię konwersacji
2. **Opcjonalny projekt RAG**: Zapoznaj się z [planem wdrożenia Search + OpenAI](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) przed indeksowaniem wygenerowanych dokumentów; utworzenie obrazu zaplecza nie potwierdza poprawności całej aplikacji
3. **Konfiguracja modelu**: Skonfiguruj kilka modeli AI do różnych zastosowań
4. **Monitorowanie AI**: Wdróż usługę Application Insights dla obciążeń AI
5. **Agent hostowany GA**: Postępuj zgodnie z instrukcjami [przewodnika dotyczącego agenta hostowanego](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); porównaj odpowiedzi lokalne i z chmury, przejrzyj wynik ewaluacji i zweryfikuj, kto odpowiada za czyszczenie zasobów

#### Pytania sprawdzające
- Jak skonfigurować usługi Microsoft Foundry Models w szablonie AZD?
- Jakie są kluczowe składniki architektury RAG?
- Jak zarządzać pojemnością i skalowaniem modeli AI?
- Jakie metryki monitorowania są istotne dla aplikacji AI?
- Jakie rozszerzenia są zawarte w `microsoft.foundry`, i dlaczego ewaluacje instaluje się osobno?
- Dlaczego lokalne testy agentów nadal generują opłaty za modele platformy Azure?
- Co pozostawia `azd down` po ponownym użyciu istniejącego projektu Foundry?
- Dlaczego działający lokalny interfejs CLI czatu nie potwierdza wdrożenia agenta hostowanego ani aplikacji RAG?

---

### Rozdział 3: Konfiguracja i uwierzytelnianie (Tydzień 3)
**Czas trwania**: 90–150 minut, łącznie z ćwiczeniami integracyjnymi | **Poziom trudności**: ⭐⭐

#### Cele nauki
- Opanować strategie konfiguracji i zarządzania środowiskami
- Wdrożyć bezpieczne wzorce uwierzytelniania i tożsamość zarządzaną
- Uporządkować zasoby przy użyciu właściwych konwencji nazewnictwa
- Skonfigurować wdrożenia w wielu środowiskach (dev, staging, prod)

#### Kluczowe zagadnienia do opanowania
- Hierarchia środowisk i pierwszeństwo konfiguracji
- Tożsamość zarządzana i uwierzytelnianie jednostki usługi
- Integracja z Key Vault w celu zarządzania wpisami tajnymi
- Zarządzanie parametrami specyficznymi dla środowiska

#### Ćwiczenia praktyczne
1. **Konfiguracja wielu środowisk**: Skonfiguruj środowiska dev, staging i prod
2. **Konfiguracja zabezpieczeń**: Wdróż uwierzytelnianie przy użyciu tożsamości zarządzanej
3. **Zarządzanie wpisami tajnymi**: Zintegruj usługę Azure Key Vault do przechowywania danych wrażliwych
4. **Zarządzanie parametrami**: Utwórz konfiguracje specyficzne dla środowiska

#### Pytania sprawdzające
- Jak skonfigurować różne środowiska za pomocą AZD?
- Jakie są zalety używania tożsamości zarządzanej zamiast jednostek usługi?
- Jak bezpiecznie zarządzać wpisami tajnymi aplikacji?
- Jaka jest hierarchia konfiguracji w AZD?

---

### Rozdział 4: Infrastruktura jako kod i wdrażanie (Tydzień 4–5)
**Czas trwania**: 2–3 godziny na czytanie; przeznacz dodatkowy czas na wdrażanie | **Poziom trudności**: ⭐⭐⭐

#### Cele nauki
- Tworzyć i dostosowywać szablony infrastruktury Bicep
- Wdrażać zaawansowane wzorce i przepływy pracy wdrażania
- Rozumieć strategie aprowizacji zasobów
- Projektować skalowalne architektury obejmujące wiele usług

- Wdrażać aplikacje konteneryzowane za pomocą Azure Container Apps i AZD


#### Kluczowe zagadnienia do opanowania
- Struktura szablonów Bicep i sprawdzone praktyki
- Zależności między zasobami i kolejność wdrażania
- Pliki parametrów i modularność szablonów
- Niestandardowe hooki i automatyzacja wdrażania
- Wzorce wdrażania aplikacji kontenerowych (szybki start, produkcja, mikrousługi)

#### Ćwiczenia praktyczne
1. **Tworzenie niestandardowych szablonów**: Utwórz szablon aplikacji obejmującej wiele usług
2. **Bicep — poziom zaawansowany**: Utwórz modularne, wielokrotnego użytku składniki infrastruktury
3. **Automatyzacja wdrażania**: Wdrożenie hooków przed/i po wdrożeniu
4. **Projektowanie architektury**: Wdróż złożoną architekturę mikrousług
5. **Wdrażanie aplikacji kontenerowych**: Wdróż [proste API Flask](../../../examples/container-app/simple-flask-api) oraz przykłady [architektury mikrousług](../../../examples/container-app/microservices) przy użyciu AZD

#### Pytania sprawdzające
- Jak tworzyć niestandardowe szablony Bicep dla AZD?
- Jakie są sprawdzone praktyki organizowania kodu infrastruktury?
- Jak obsługiwać zależności między zasobami w szablonach?
- Jakie wzorce wdrażania umożliwiają aktualizacje bez przestojów?

---

### Rozdział 5: Rozwiązania AI z wieloma agentami (Tydzień 6–7)
**Czas trwania**: 2–3 godziny | **Poziom trudności**: ⭐⭐⭐⭐

#### Cele nauki
- Projektować i wdrażać architektury AI z wieloma agentami
- Organizować koordynację i komunikację agentów
- Określać zakres prac wdrożeniowych i monitorowania wymaganych przed produkcyjnym uruchomieniem
- Rozumieć specjalizację agentów i wzorce przepływów pracy
- Integrować mikrousługi konteneryzowane jako część rozwiązań wieloagentowych

#### Kluczowe zagadnienia do opanowania
- Wzorce architektur wieloagentowych i zasady projektowania
- Protokoły komunikacji agentów i przepływ danych
- Strategie równoważenia obciążenia i skalowania agentów AI
- Monitorowanie produkcyjne systemów wieloagentowych
- Komunikacja między usługami w środowiskach konteneryzowanych

#### Ćwiczenia praktyczne
1. **Przegląd architektury handlu detalicznego**: Przeanalizuj projekt architektury handlu detalicznego i ustal, które składniki aplikacji trzeba zaimplementować przed wdrożeniem
2. **Projektowanie agentów**: Określ zachowanie agentów Customer i Inventory jako prace implementacyjne; kontenery rozwiązania handlu detalicznego nie zawierają kodu agentów
3. **Skalowanie architektury**: Opracuj testy równoważenia obciążenia i przełączania awaryjnego, zamiast zakładać, że są już dostarczone
4. **Monitorowanie produkcyjne**: Określ wymagania dotyczące monitorowania i alertów; aprowizacja Application Insights nie zapewnia instrumentacji aplikacji
5. **Integracja mikrousług**: Rozszerz przykład [architektury mikrousług](../../../examples/container-app/microservices) o obsługę przepływów pracy opartych na agentach
6. **Opcjonalny test dymny modelu**: Przejrzyj detaliczny [kontroler syntetycznego wnioskowania](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) po odrębnie zatwierdzonej aprowizacji; wymagane są wszystkie cztery wdrożenia, a wnioskowanie modelu nie jest kompleksowym testem agenta

#### Pytania sprawdzające
- Jak projektować skuteczne wzorce komunikacji wieloagentowej?
- Jakie kwestie należy uwzględnić przy skalowaniu obciążeń agentów AI?
- Jak monitorować i debugować systemy AI z wieloma agentami?
- Jakie wzorce produkcyjne zapewniają niezawodność agentów AI?

---

### Rozdział 6: Walidacja i planowanie przed wdrożeniem (Tydzień 8)
**Czas trwania**: 2–4 godziny na czytanie; przeznacz dodatkowy czas na dostosowanie laboratorium | **Poziom trudności**: ⭐⭐

#### Cele nauki
- Przeprowadzać kompleksowe planowanie pojemności i weryfikację zasobów
- Wybierać optymalne jednostki SKU platformy Azure pod kątem opłacalności
- Wdrażać automatyczne kontrole wstępne i walidację
- Planować wdrożenia z uwzględnieniem strategii optymalizacji kosztów

#### Kluczowe zagadnienia do opanowania
- Limity przydziałów zasobów platformy Azure i ograniczenia pojemności
- Kryteria wyboru jednostek SKU i optymalizacja kosztów
- Zautomatyzowane skrypty walidacji i testowania
- Planowanie wdrożeń i ocena ryzyka

#### Ćwiczenia praktyczne
1. **Analiza pojemności**: Przeanalizuj wymagania dotyczące zasobów swoich aplikacji
2. **Optymalizacja SKU**: Porównaj i wybierz opłacalne warstwy usług
3. **Automatyzacja walidacji**: Wdroż skrypty kontroli przed wdrożeniem
4. **Planowanie kosztów**: Oszacuj koszty wdrożenia i zaplanuj budżety

#### Pytania sprawdzające
- Jak zweryfikować pojemność platformy Azure przed wdrożeniem?
- Jakie czynniki wpływają na wybór jednostki SKU?
- Jak zautomatyzować walidację przed wdrożeniem?
- Jakie strategie pomagają optymalizować koszty wdrażania?
- Dlaczego walidacja ARM i dostępny przydział limitu modelu mogą zakończyć się pomyślnie, mimo że usługa nadal odrzuca aprowizację?
- Co zrobić, gdy platforma Azure zgłasza ograniczenie aprowizacji na poziomie konta, a nie niedobór pojemności?

---

### Rozdział 7: Rozwiązywanie problemów i debugowanie (Tydzień 9)
**Czas trwania**: 1–1,5 godziny | **Poziom trudności**: ⭐⭐

#### Cele nauki
- Opracować systematyczne podejście do debugowania wdrożeń AZD
- Rozwiązywać typowe problemy z wdrażaniem i konfiguracją
- Debugować problemy specyficzne dla AI i problemy z wydajnością
- Wdrażać monitorowanie i alerty w celu proaktywnego wykrywania problemów

#### Kluczowe zagadnienia do opanowania
- Techniki diagnostyczne i strategie rejestrowania
- Typowe wzorce awarii i sposoby ich rozwiązywania
- Monitorowanie i optymalizacja wydajności
- Procedury reagowania na incydenty i odzyskiwania sprawności

#### Ćwiczenia praktyczne
1. **Umiejętności diagnostyczne**: Ćwicz na celowo uszkodzonych wdrożeniach
2. **Analiza dzienników**: Efektywnie korzystaj z Azure Monitor i Application Insights
3. **Dostrajanie wydajności**: Optymalizuj aplikacje działające powoli
4. **Procedury odzyskiwania**: Wdróż tworzenie kopii zapasowych i odzyskiwanie po awarii
5. **Bezpieczna obsługa awarii**: Usuwaj dane prywatne z diagnostyki; jeśli wystąpi ograniczenie aprowizacji po stronie usługi, przerwij działania i skontaktuj się z pomocą techniczną platformy Azure, zamiast obchodzić je przez zmianę tożsamości, regionów lub interfejsów API

#### Pytania sprawdzające
- Jakie są najczęstsze awarie wdrożeń AZD?
- Jak debugować problemy z uwierzytelnianiem i uprawnieniami?
- Jakie strategie monitorowania pomagają zapobiegać problemom produkcyjnym?
- Jak optymalizować wydajność aplikacji na platformie Azure?

---

### Rozdział 8: Wzorce produkcyjne i korporacyjne (Tydzień 10–11)
**Czas trwania**: 2–3 godziny | **Poziom trudności**: ⭐⭐⭐⭐

#### Cele nauki
- Wdrażać strategie wdrażania klasy korporacyjnej
- Projektować wzorce zabezpieczeń i struktury zgodności
- Ustanawiać monitorowanie, zarządzanie i kontrolę kosztów
- Tworzyć skalowalne potoki CI/CD z integracją AZD
- Stosować sprawdzone praktyki produkcyjnych wdrożeń aplikacji kontenerowych (zabezpieczenia, monitorowanie, koszty, CI/CD)

#### Kluczowe zagadnienia do opanowania
- Wymagania korporacyjne dotyczące zabezpieczeń i zgodności
- Struktury ładu i wdrażanie zasad
- Zaawansowane monitorowanie i zarządzanie kosztami
- Integracja CI/CD i zautomatyzowane potoki wdrażania
- Strategie wdrażania blue-green i canary dla obciążeń konteneryzowanych

#### Ćwiczenia praktyczne
1. **Zabezpieczenia korporacyjne**: Wdróż kompleksowe wzorce zabezpieczeń
2. **Struktura ładu**: Skonfiguruj Azure Policy i zarządzanie zasobami
3. **Zaawansowane monitorowanie**: Utwórz pulpity nawigacyjne i zautomatyzowane alerty
4. **Integracja CI/CD**: Utwórz zautomatyzowane potoki wdrażania
5. **Produkcyjne Container Apps**: Zastosuj zabezpieczenia, monitorowanie i optymalizację kosztów w [Architektura mikrousług](../../../examples/container-app/microservices) przykładzie

#### Pytania sprawdzające
- Jak wdrożyć zabezpieczenia klasy korporacyjnej we wdrożeniach AZD?
- Jakie wzorce zarządzania zapewniają zgodność i kontrolę kosztów?
- Jak zaprojektować skalowalne monitorowanie systemów produkcyjnych?
- Jakie wzorce CI/CD najlepiej sprawdzają się w przepływach pracy AZD?

#### Cele nauki
- Poznaj podstawy i kluczowe koncepcje Azure Developer CLI
- Zainstaluj i skonfiguruj azd w swoim środowisku programistycznym
- Przeprowadź pierwsze wdrożenie, korzystając z istniejącego szablonu
- Poznaj strukturę projektu azd i zrozum jego kluczowe składniki

#### Kluczowe koncepcje do opanowania
- Szablony, środowiska i usługi
- Struktura konfiguracji azure.yaml
- Podstawowe polecenia azd (init, up, down, deploy)
- Zasady infrastruktury jako kodu
- Uwierzytelnianie i autoryzacja Azure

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
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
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
1. Jakie są trzy podstawowe pojęcia architektury azd?
2. Jaki jest cel pliku azure.yaml?
3. Jak środowiska pomagają zarządzać różnymi celami wdrożenia?
4. Jakich metod uwierzytelniania można używać z azd?
5. Co się dzieje przy pierwszym uruchomieniu `azd up` ?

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
1. Jak azd obsługuje priorytety zmiennych środowiskowych?
2. Czym są hooki wdrożeniowe i kiedy należy ich używać?
3. Jak skonfigurować różne jednostki SKU dla poszczególnych środowisk?
4. Jakie konsekwencje dla bezpieczeństwa mają różne metody uwierzytelniania?
5. Jak zarządzać wpisami tajnymi i poufnymi danymi konfiguracyjnymi?

### Moduł 3: Wdrażanie i aprowizacja (Tydzień 4)

#### Cele nauki
- Opanuj przepływy pracy wdrożeniowej i sprawdzone metody
- Poznaj infrastrukturę jako kod z szablonami Bicep
- Wdrażaj złożone architektury wielousługowe
- Optymalizuj wydajność i niezawodność wdrożeń

#### Kluczowe koncepcje do opanowania
- Struktura szablonów Bicep i moduły
- Zależności i kolejność zasobów
- Strategie wdrażania (blue-green, aktualizacje kroczące)
- Wdrożenia w wielu regionach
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

#### Pytania do samooceny
1. Jakie są zalety Bicep w porównaniu z szablonami ARM?
2. Jak obsługiwać migracje baz danych we wdrożeniach azd?
3. Jakie strategie umożliwiają wdrożenia bez przestojów?
4. Jak zarządzać zależnościami między usługami?
5. Co należy uwzględnić w przypadku wdrożeń w wielu regionach?

### Moduł 4: Weryfikacja przed wdrożeniem (Tydzień 5)

#### Cele nauki
- Wdrażaj kompleksowe kontrole przed wdrożeniem
- Opanuj planowanie pojemności i weryfikację zasobów
- Poznaj wybór jednostek SKU i optymalizację kosztów
- Twórz zautomatyzowane potoki weryfikacji

#### Kluczowe koncepcje do opanowania
- Limity przydziału i ograniczenia zasobów Azure
- Kryteria wyboru jednostek SKU i konsekwencje kosztowe
- Zautomatyzowane skrypty i narzędzia weryfikacyjne
- Metodyki planowania pojemności
- Testowanie i optymalizacja wydajności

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

**Ćwiczenie 4.2: Weryfikacja przed wdrożeniem**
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

#### Pytania do samooceny
1. Jakie czynniki powinny wpływać na wybór jednostki SKU?
2. Jak zweryfikować dostępność zasobów Azure przed wdrożeniem?
3. Jakie są kluczowe elementy systemu kontroli przed wdrożeniem?
4. Jak szacować i kontrolować koszty wdrożenia?
5. Jakie monitorowanie jest niezbędne do planowania pojemności?

### Moduł 5: Rozwiązywanie problemów i debugowanie (Tydzień 6)

#### Cele nauki
- Opanuj systematyczne metody rozwiązywania problemów
- Rozwijaj umiejętności debugowania złożonych problemów wdrożeniowych
- Wdrażaj kompleksowe monitorowanie i alerty
- Twórz procedury reagowania na incydenty i odzyskiwania

#### Kluczowe koncepcje do opanowania
- Typowe wzorce awarii wdrożeń
- Analiza i korelowanie dzienników
- Monitorowanie i optymalizacja wydajności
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

#### Pytania do samooceny
1. Jakie jest systematyczne podejście do rozwiązywania problemów z wdrożeniami azd?
2. Jak korelować dzienniki z wielu usług i zasobów?
3. Które metryki monitorowania są najważniejsze dla wczesnego wykrywania problemów?
4. Jak wdrożyć skuteczne procedury odzyskiwania po awarii?
5. Jakie są kluczowe elementy planu reagowania na incydenty?

### Moduł 6: Tematy zaawansowane i sprawdzone metody (Tydzień 7–8)

#### Cele nauki
- Wdrażaj wzorce wdrożeń klasy korporacyjnej
- Opanuj integrację CI/CD i automatyzację
- Opracowuj niestandardowe szablony i współtwórz społeczność
- Poznaj zaawansowane wymagania dotyczące zabezpieczeń i zgodności

#### Kluczowe koncepcje do opanowania
- CI/Wzorce integracji potoków CD
- Tworzenie i dystrybucja niestandardowych szablonów
- Zarządzanie korporacyjne i zgodność
- Zaawansowane konfiguracje sieci i zabezpieczeń
- Optymalizacja wydajności i zarządzanie kosztami

#### Ćwiczenia praktyczne

**Ćwiczenie 6.1: Integracja CI/CD**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Ćwiczenie 6.2: Tworzenie niestandardowego szablonu**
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

#### Pytania do samooceny
1. Jak zintegrować azd z istniejącymi przepływami pracy CI/CD?
2. Jakie kwestie należy uwzględnić przy tworzeniu niestandardowych szablonów?
3. Jak wdrożyć zarządzanie i zgodność we wdrożeniach azd?
4. Jakie są sprawdzone metody wdrożeń na skalę korporacyjną?
5. Jak skutecznie współtworzyć społeczność azd?

## Projekty praktyczne

### Projekt 1: Osobista witryna portfolio
**Poziom złożoności**: Początkujący  
**Czas trwania**: 1–2 tygodnie

Zbuduj i wdroż osobistą witrynę portfolio, korzystając z:
- Hostingu witryny statycznej w Azure Storage
- Konfiguracji domeny niestandardowej
- Integracji z CDN zapewniającej globalną wydajność
- Zautomatyzowanego potoku wdrożeniowego

**Rezultaty**:
- Działająca witryna wdrożona na platformie Azure
- Niestandardowy szablon azd do wdrażania portfolio
- Dokumentacja procesu wdrożenia
- Analiza kosztów i zalecenia dotyczące optymalizacji

### Projekt 2: Aplikacja do zarządzania zadaniami
**Poziom złożoności**: Średnio zaawansowany  
**Czas trwania**: 2–3 tygodnie

Utwórz pełnostosową aplikację do zarządzania zadaniami, która obejmuje:
- Frontend React wdrożony w App Service
- Backend API Node.js z uwierzytelnianiem
- Bazę danych PostgreSQL z migracjami
- Monitorowanie za pomocą Application Insights

**Rezultaty**:
- Kompletna aplikacja z uwierzytelnianiem użytkowników
- Schemat bazy danych i skrypty migracji
- Pulpity monitorowania i reguły alertów
- Konfiguracja wdrożenia w wielu środowiskach

### Projekt 3: Platforma e-commerce oparta na mikrousługach
**Poziom złożoności**: Zaawansowany  
**Czas trwania**: 4–6 tygodni

Zaprojektuj i zaimplementuj platformę e-commerce opartą na mikrousługach:
- Wiele usług API (katalog, zamówienia, płatności, użytkownicy)
- Integracja kolejki komunikatów z Service Bus
- Pamięć podręczna Redis optymalizująca wydajność
- Kompleksowe rejestrowanie i monitorowanie

**Przykład referencyjny**: Zobacz [Architektura mikrousług](../../../examples/container-app/microservices) — przykład edukacyjny obejmujący dwie usługi i przewodnik wdrożeniowy. Kolejki, trwałość danych, uwierzytelnianie, przetwarzanie płatności i przygotowanie do pracy produkcyjnej to osobne zadania projektowe.

**Rezultaty**:
- Kompletna architektura mikrousług
- Wzorce komunikacji między usługami
- Testowanie i optymalizacja wydajności
- Implementacja zabezpieczeń gotowa do produkcji

## Ocena i certyfikacja

### Testy wiedzy

Po każdym module wykonaj poniższe testy:

**Ocena modułu 1**: Podstawowe pojęcia i instalacja
- Pytania wielokrotnego wyboru dotyczące podstawowych pojęć
- Praktyczne zadania instalacyjne i konfiguracyjne
- Proste ćwiczenie wdrożeniowe

**Ocena modułu 2**: Konfiguracja i środowiska
- Scenariusze zarządzania środowiskami
- Ćwiczenia z rozwiązywania problemów konfiguracyjnych
- Implementacja konfiguracji zabezpieczeń

**Ocena modułu 3**: Wdrażanie i aprowizacja
- Wyzwania związane z projektowaniem infrastruktury
- Scenariusze wdrażania wielu usług
- Ćwiczenia z optymalizacji wydajności

**Ocena modułu 4**: Weryfikacja przed wdrożeniem
- Studia przypadków dotyczące planowania pojemności
- Scenariusze optymalizacji kosztów
- Implementacja potoku weryfikacyjnego

**Ocena modułu 5**: Rozwiązywanie problemów i debugowanie
- Ćwiczenia z diagnozowania problemów
- Zadania związane z wdrażaniem monitorowania
- Symulacje reagowania na incydenty

**Ocena modułu 6**: Tematy zaawansowane
- CI/Projektowanie potoków CD
- Tworzenie niestandardowych szablonów
- Scenariusze architektury korporacyjnej

### Końcowy projekt zaliczeniowy

Zaprojektuj i zaimplementuj kompletne rozwiązanie, które potwierdzi opanowanie wszystkich koncepcji:

**Wymagania**:
- Architektura aplikacji wielowarstwowej
- Wiele środowisk wdrożeniowych
- Kompleksowe monitorowanie i alerty
- Wdrożenie zabezpieczeń i zgodności
- Optymalizacja kosztów i dostrajanie wydajności
- Kompletna dokumentacja i instrukcje operacyjne

**Kryteria oceny**:
- Jakość implementacji technicznej
- Kompletność dokumentacji
- Przestrzeganie zasad bezpieczeństwa i sprawdzonych metod
- Optymalizacja wydajności i kosztów
- Skuteczność rozwiązywania problemów i monitorowania

## Materiały do nauki i źródła

### Oficjalna dokumentacja
- [Dokumentacja Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Dokumentacja Bicep](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)

### Zasoby społeczności
- [Galeria szablonów AZD](https://azure.github.io/awesome-azd/)
- [Organizacja Azure-Samples w serwisie GitHub](https://github.com/Azure-Samples)
- [Repozytorium Azure Developer CLI w serwisie GitHub](https://github.com/Azure/azure-dev)

### Środowiska ćwiczeniowe
- [Bezpłatne konto Azure](https://azure.microsoft.com/free/)
- [Bezpłatny poziom Azure DevOps](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Dodatkowe narzędzia
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Pakiet rozszerzeń Azure Tools](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Zalecane harmonogramy nauki

### Nauka w pełnym wymiarze (8 tygodni)
- **Tygodnie 1–2**: Moduły 1–2 (Pierwsze kroki, konfiguracja)
- **Tygodnie 3–4**: Moduły 3–4 (Wdrażanie, weryfikacja przed wdrożeniem)
- **Tygodnie 5–6**: Moduły 5–6 (Rozwiązywanie problemów, tematy zaawansowane)
- **Tygodnie 7–8**: Projekty praktyczne i ocena końcowa

### Nauka w niepełnym wymiarze (16 tygodni)
- **Tygodnie 1–4**: Moduł 1 (Pierwsze kroki)
- **Tygodnie 5–7**: Moduł 2 (Konfiguracja i środowiska)
- **Tygodnie 8–10**: Moduł 3 (Wdrażanie i aprowizacja)
- **Tygodnie 11–12**: Moduł 4 (Weryfikacja przed wdrożeniem)
- **Tygodnie 13–14**: Moduł 5 (Rozwiązywanie problemów i debugowanie)
- **Tygodnie 15–16**: Moduł 6 (Tematy zaawansowane i ocena)

---

## Śledzenie postępów i ramy oceny

### Lista kontrolna ukończenia rozdziałów

Śledź postępy w każdym rozdziale, korzystając z tych mierzalnych rezultatów:

#### 📚 Rozdział 1: Podstawy i szybki start
- [ ] **Ukończenie instalacji**: AZD zainstalowane i zweryfikowane na używanej platformie
- [ ] **Pierwsze wdrożenie**: Pomyślnie wdrożono szablon todo-nodejs-mongo
- [ ] **Konfiguracja środowiska**: Skonfigurowano pierwsze zmienne środowiskowe
- [ ] **Nawigacja po zasobach**: Zapoznano się z wdrożonymi zasobami w witrynie Azure Portal
- [ ] **Opanowanie poleceń**: Swobodne korzystanie z podstawowych poleceń AZD

#### 🤖 Rozdział 2: Programowanie z podejściem AI-first  
- [ ] **Wdrażanie szablonu AI**: Pomyślnie wdrożono azure-search-openai-demo
- [ ] **Implementacja RAG**: Skonfigurowano indeksowanie i pobieranie dokumentów
- [ ] **Konfiguracja modeli**: Skonfigurowano wiele modeli AI do różnych zastosowań
- [ ] **Monitorowanie AI**: Wdrożono Application Insights dla obciążeń AI
- [ ] **Optymalizacja wydajności**: Dostrojono wydajność aplikacji AI

#### ⚙️ Rozdział 3: Konfiguracja i uwierzytelnianie
- [ ] **Konfiguracja wielu środowisk**: Skonfigurowano środowiska deweloperskie, testowe i produkcyjne
- [ ] **Wdrożenie zabezpieczeń**: Skonfigurowano uwierzytelnianie za pomocą tożsamości zarządzanej
- [ ] **Zarządzanie wpisami tajnymi**: Zintegrowano Azure Key Vault do przechowywania poufnych danych
- [ ] **Zarządzanie parametrami**: Utworzono konfiguracje właściwe dla środowisk
- [ ] **Opanowanie uwierzytelniania**: Wdrożono wzorce bezpiecznego dostępu

#### 🏗️ Rozdział 4: Infrastruktura jako kod i wdrażanie
- [ ] **Tworzenie niestandardowych szablonów**: Utworzono szablon aplikacji wielousługowej
- [ ] **Opanowanie Bicep**: Utworzono modułowe, wielokrotnego użytku składniki infrastruktury
- [ ] **Automatyzacja wdrażania**: Wdrożono hooki przed/i po wdrożeniu
- [ ] **Projektowanie architektury**: Wdrożono złożoną architekturę mikrousług
- [ ] **Optymalizacja szablonów**: Zoptymalizowano szablony pod kątem wydajności i kosztów

#### 🎯 Rozdział 5: Wieloagentowe rozwiązania AI
- [ ] **Przegląd architektury handlu detalicznego**: Zidentyfikowano brakujące składniki aplikacji oraz zaplanowano ich implementację i weryfikację
- [ ] **Dostosowywanie agentów**: Zmodyfikowano zachowanie agentów Customer i Inventory
- [ ] **Skalowanie architektury**: Wdrożono równoważenie obciążenia i autoskalowanie
- [ ] **Monitorowanie produkcyjne**: Skonfigurowano kompleksowe monitorowanie i alerty
- [ ] **Dostrajanie wydajności**: Zoptymalizowano wydajność systemu wieloagentowego

#### 🔍 Rozdział 6: Weryfikacja i planowanie przed wdrożeniem
- [ ] **Analiza pojemności**: Przeanalizowano wymagania aplikacji dotyczące zasobów
- [ ] **Optymalizacja SKU**: Wybrano ekonomiczne warstwy usług
- [ ] **Automatyzacja walidacji**: Wdrożono skrypty sprawdzające przed wdrożeniem
- [ ] **Planowanie kosztów**: Przygotowano szacunki kosztów wdrożenia i budżety
- [ ] **Ocena ryzyka**: Zidentyfikowano ryzyka wdrożenia i ograniczono je

#### 🚨 Rozdział 7: Rozwiązywanie problemów i debugowanie
- [ ] **Umiejętności diagnostyczne**: Skutecznie zdebugowano celowo uszkodzone wdrożenia
- [ ] **Analiza dzienników**: Efektywnie korzystano z Azure Monitor i Application Insights
- [ ] **Dostrajanie wydajności**: Zoptymalizowano wolno działające aplikacje
- [ ] **Procedury odzyskiwania**: Wdrożono kopie zapasowe i odzyskiwanie po awarii
- [ ] **Konfiguracja monitorowania**: Skonfigurowano proaktywne monitorowanie i alerty

#### 🏢 Rozdział 8: Wzorce produkcyjne i korporacyjne
- [ ] **Bezpieczeństwo korporacyjne**: Wdrożono kompleksowe wzorce zabezpieczeń
- [ ] **Ramy ładu organizacyjnego**: Skonfigurowano Azure Policy i zarządzanie zasobami
- [ ] **Zaawansowane monitorowanie**: Utworzono pulpity nawigacyjne i zautomatyzowane alerty
- [ ] **CI/Integracja CD**: Zbudowano zautomatyzowane potoki wdrożeniowe
- [ ] **Wdrożenie zgodności**: Spełniono wymagania dotyczące zgodności obowiązujące w przedsiębiorstwie

### Harmonogram nauki i kamienie milowe

#### Tydzień 1–2: budowanie podstaw
- **Kamień milowy**: Wdrożenie pierwszej aplikacji AI przy użyciu AZD
- **Weryfikacja**: Działająca aplikacja dostępna pod publicznym adresem URL
- **Umiejętności**: Podstawowe przepływy pracy AZD i integracja usług AI

#### Tydzień 3–4: opanowanie konfiguracji
- **Kamień milowy**: Wdrożenie w wielu środowiskach z bezpiecznym uwierzytelnianiem
- **Weryfikacja**: Ta sama aplikacja wdrożona w środowisku deweloperskim/testowym/produkcyjnym
- **Umiejętności**: Zarządzanie środowiskami i wdrażanie zabezpieczeń

#### Tydzień 5–6: wiedza ekspercka w zakresie infrastruktury
- **Kamień milowy**: Niestandardowy szablon złożonej aplikacji wielousługowej
- **Weryfikacja**: Szablon wielokrotnego użytku wdrożony przez innego członka zespołu
- **Umiejętności**: Biegłość w Bicep i automatyzacja infrastruktury

#### Tydzień 7–8: zaawansowane wdrażanie AI
- **Kamień milowy**: Gotowe do produkcji wieloagentowe rozwiązanie AI
- **Weryfikacja**: System obsługujący rzeczywiste obciążenie z monitorowaniem
- **Umiejętności**: Orkiestracja wielu agentów i optymalizacja wydajności

#### Tydzień 9–10: przygotowanie do produkcji
- **Kamień milowy**: Wdrożenie klasy korporacyjnej z pełną zgodnością
- **Weryfikacja**: Pozytywny wynik przeglądu zabezpieczeń i audytu optymalizacji kosztów
- **Umiejętności**: Ład organizacyjny, monitorowanie i CI/Integracja CD

### Ocena i certyfikacja

#### Metody weryfikacji wiedzy
1. **Wdrożenia praktyczne**: Działające aplikacje dla każdego rozdziału
2. **Przeglądy kodu**: Ocena jakości szablonów i konfiguracji
3. **Rozwiązywanie problemów**: Scenariusze rozwiązywania problemów i ich rozwiązania
4. **Nauczanie innych**: Wyjaśnianie pojęć innym osobom uczącym się
5. **Wkład w społeczność**: Udostępnianie szablonów lub ulepszeń

#### Rezultaty rozwoju zawodowego
- **Projekty do portfolio**: Wdrożenia edukacyjne i ćwiczenia z architektury; gotowość do produkcji wymaga osobnego wdrożenia i przeglądu
- **Umiejętności techniczne**: Znajomość AZD i wdrażania AI zgodna ze standardami branżowymi
- **Umiejętność rozwiązywania problemów**: Samodzielne rozwiązywanie problemów i optymalizacja
- **Uznanie społeczności**: Aktywny udział w społeczności deweloperów Azure
- **Rozwój kariery**: Umiejętności bezpośrednio przydatne na stanowiskach związanych z chmurą i AI

#### Wskaźniki sukcesu
- **Wskaźnik powodzenia wdrożeń**: >95% wdrożeń zakończonych powodzeniem
- **Czas rozwiązywania problemów**: <30 minut w przypadku typowych problemów
- **Optymalizacja wydajności**: Możliwe do wykazania usprawnienia kosztów i wydajności
- **Przegląd zabezpieczeń**: Udokumentuj mechanizmy kontroli i pozostałe luki względem wymagań swojej organizacji; ukończenie kursu nie potwierdza zgodności
- **Przekazywanie wiedzy**: Umiejętność mentorowania innym deweloperom

### Ciągła nauka i zaangażowanie w społeczność

#### Bądź na bieżąco
- **Aktualizacje platformy Azure**: Śledź informacje o wydaniach Azure Developer CLI
- **Wydarzenia społeczności**: Bierz udział w wydarzeniach dla deweloperów Azure i AI
- **Dokumentacja**: Współtwórz dokumentację społeczności i przykłady
- **Pętla informacji zwrotnych**: Przekazuj opinie na temat treści kursu i usług Azure

#### Rozwój kariery
- **Sieć kontaktów zawodowych**: Nawiązuj kontakty z ekspertami Azure i AI
- **Możliwości wystąpień**: Prezentuj zdobytą wiedzę na konferencjach lub spotkaniach
- **Wkład w oprogramowanie open source**: Współtwórz szablony i narzędzia AZD
- **Mentoring**: Pomagaj innym deweloperom w nauce AZD

---

**Nawigacja po rozdziałach:**
- **📚 Strona główna kursu**: [AZD dla początkujących](../README.md)
- **📖 Rozpocznij naukę**: [Rozdział 1: Podstawy i szybki start](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Śledzenie postępów**: Śledź swoje postępy w kompleksowym, 8-rozdziałowym programie nauki
- **🤝 Społeczność**: [Azure Discord](https://discord.gg/microsoft-azure) — pomoc i dyskusje

**Śledzenie postępów w nauce**: Skorzystaj z tego uporządkowanego przewodnika, aby opanować Azure Developer CLI poprzez stopniową, praktyczną naukę z mierzalnymi rezultatami i korzyściami dla rozwoju zawodowego.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->