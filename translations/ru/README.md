# AZD для начинающих: структурированное обучение

![AZD-для-начинающих](../../translated_images/ru/azdbeginners.5527441dd9f74068.webp) 

[![GitHub наблюдатели](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub форки](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub звёзды](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Автоматические переводы (всегда актуальны)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Арабский](../ar/README.md) | [Бенгальский](../bn/README.md) | [Болгарский](../bg/README.md) | [Бирманский (Мьянма)](../my/README.md) | [Китайский (упрощённый)](../zh-CN/README.md) | [Китайский (традиционный, Гонконг)](../zh-HK/README.md) | [Китайский (традиционный, Макао)](../zh-MO/README.md) | [Китайский (традиционный, Тайвань)](../zh-TW/README.md) | [Хорватский](../hr/README.md) | [Чешский](../cs/README.md) | [Датский](../da/README.md) | [Голландский](../nl/README.md) | [Эстонский](../et/README.md) | [Финский](../fi/README.md) | [Французский](../fr/README.md) | [Немецкий](../de/README.md) | [Греческий](../el/README.md) | [Иврит](../he/README.md) | [Хинди](../hi/README.md) | [Венгерский](../hu/README.md) | [Индонезийский](../id/README.md) | [Итальянский](../it/README.md) | [Японский](../ja/README.md) | [Каннада](../kn/README.md) | [Кхмер](../km/README.md) | [Корейский](../ko/README.md) | [Литовский](../lt/README.md) | [Малайский](../ms/README.md) | [Малаялам](../ml/README.md) | [Маратхи](../mr/README.md) | [Непальский](../ne/README.md) | [Нигерийский пиджин](../pcm/README.md) | [Норвежский](../no/README.md) | [Персидский (Фарси)](../fa/README.md) | [Польский](../pl/README.md) | [Португальский (Бразилия)](../pt-BR/README.md) | [Португальский (Португалия)](../pt-PT/README.md) | [Панджаби (Гурмукхи)](../pa/README.md) | [Румынский](../ro/README.md) | [Русский](./README.md) | [Сербский (кириллица)](../sr/README.md) | [Словацкий](../sk/README.md) | [Словенский](../sl/README.md) | [Испанский](../es/README.md) | [Свахили](../sw/README.md) | [Шведский](../sv/README.md) | [Тагалог (Филиппины)](../tl/README.md) | [Тамильский](../ta/README.md) | [Телугу](../te/README.md) | [Тайский](../th/README.md) | [Турецкий](../tr/README.md) | [Украинский](../uk/README.md) | [Урду](../ur/README.md) | [Вьетнамский](../vi/README.md)

> **Предпочитаете клонировать локально?**
>
> В этом репозитории более 50 переводов на разные языки, что значительно увеличивает размер загрузки. Чтобы клонировать без переводов, используйте разреженную загрузку:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Это дает вам всё необходимое для прохождения курса с гораздо более быстрой загрузкой.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Что нового в azd сегодня

> 📌 **Обновление Foundry GA (09.11.2026):** Пакет **`microsoft.foundry` 1.0 теперь доступен для общего использования**, объявлено [5 ноября 2026 года](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Используйте **`azd >= 1.37.0`** и установите его с помощью `azd ext install microsoft.foundry`. Следуйте [инструкции для hosted-agent](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) для настройки, локального тестирования и развертывания. Это обновление основано на опубликованных рекомендациях, а не на реальном запуске в Azure; выпуск GA пакета не делает общедоступными все дополнительные функции, расширения или SDK.

Azure Developer CLI поддерживает множество типов приложений, включая веб-приложения, API и AI-агентов, через поддерживаемые хосты, шаблоны и расширения.

Вот что это значит для вас:

- **Пакет GA для разработки Foundry.** `microsoft.foundry` устанавливает семь основных расширений, включая агентов, проекты и Agent Inspector. Код агента и настройки развертывания хранятся вместе в `azure.yaml`.
- **Тестируйте локально, затем развертывайте код.** Используйте `azd ai agent init --deploy-mode code`, `azd provision` и `azd ai agent run` для проверки локальных запросов и ответов. Затем используйте `azd deploy` для удалённой сборки в Foundry, без локальной сборки контейнера.
- **Отдельное измерение качества.** Установите **`azure.ai.evaluations`** для `azd ai eval generate`, `init` и `run start`; он не включён в пакет. Храните проверенные данные и рубрики вместе с кодом. Старые проекты должны следовать [руководству по миграции оценки и оптимизации](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Повторное использование конфигураций в CI/CD.** После успешного `azd up` настройте конвейер с помощью `azd pipeline config`. Установите пакет на раннер и сохраните сгенерированные настройки аутентификации и окружения.
- **Упрощение повседневных базовых задач.** Недавние релизы сделали `azd init` идемпотентным (безопасно повторять), автоматически очищают устаревшие токены в `azd auth login` и добавили удобное приглашение для первичной настройки `azd tool`.
- **Основной рабочий процесс не изменился.** Независимо от того, развёртываете ли вы todo-приложение, микросервис или многозадачное AI-решение, команды остаются одинаковыми.

> **Примечание для пользователей Aspire:** Microsoft теперь просто называет продукт **Aspire** (ранее «.NET Aspire»). Поддержка Aspire в azd не изменилась — изменилось только название.

Если вы уже использовали azd раньше, поддержка AI — это естественное расширение, а не отдельный инструмент или продвинутый путь. Если вы начинаете с нуля, вы изучите один рабочий процесс, подходящий для всего.

---

## 🚀 Что такое Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** — удобный для разработчиков инструмент командной строки, который упрощает развертывание приложений в Azure. Вместо того, чтобы вручную создавать и соединять десятки ресурсов Azure, вы можете развернуть целое приложение одной командой.

### Магия `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

Шаблон предоставляет конфигурацию приложения и инфраструктуры. Для успешного развертывания всё равно требуются поддерживаемые сервисы/модели, достаточная квота и разрешения, корректные входные данные и проверка развернутого приложения. `azd up` не делает шаблон автоматически безопасным, соответствующим требованиям или готовым к продакшену.

---

## ❓ Azure Developer CLI против Azure CLI: в чем разница?

Это самый частый вопрос новичков. Вот простой ответ:

| Особенность | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Назначение** | Управление отдельными ресурсами Azure | Развертывание целых приложений |
| **Подход** | Ориентирован на инфраструктуру | Ориентирован на приложения |
| **Пример** | `az webapp create --name myapp...` | `azd up` |
| **Кривая обучения** | Нужно знать сервисы Azure | Нужно просто знать своё приложение |
| **Подходит для** | DevOps, инфраструктура | Разработчики, прототипирование |

### Простая аналогия

- **Azure CLI** — это как иметь все инструменты для строительства дома — молотки, пилы, гвозди. Можно построить всё, но нужно знать строительство.
- **Azure Developer CLI** — это как нанять подрядчика — вы описываете, что хотите, а он занимается строительством.

### Когда использовать каждый из них

| Сценарий | Используйте это |
|----------|----------|
| "Я хочу быстро развернуть своё веб-приложение" | `azd up` |
| "Мне нужно создать только учетную запись хранения" | `az storage account create` |
| "Я строю полнофункциональное AI-приложение" | `azd init --template azure-search-openai-demo` |
| "Мне нужно отладить конкретный ресурс Azure" | `az resource show` |
| "Я хочу развернуть на своем настроенном продакшен окружении" | Проверьте конфигурацию, доступ, стоимость и операционные ограничения перед `azd up --environment production` |

### Они работают вместе!

AZD и Azure CLI имеют отдельную аутентификацию и настройки. Используйте `azd auth login` для AZD и `az login`, когда явная команда требует Azure CLI. Вы можете использовать оба:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Найдите шаблоны в Awesome AZD

Не начинайте с нуля! **Awesome AZD** — это сообщество с коллекцией готовых к развертыванию шаблонов:

| Ресурс | Описание |
|----------|-------------|
| 🔗 [**Awesome AZD Gallery**](https://azure.github.io/awesome-azd/) | Просмотр более 200 шаблонов с развертыванием в один клик |
| 🔗 [**Отправить шаблон**](https://github.com/Azure/awesome-azd/issues) | Добавьте свой шаблон сообществу |
| 🔗 [**GitHub репозиторий**](https://github.com/Azure/awesome-azd) | Звезда и изучение исходников |

### Популярные AI-шаблоны из Awesome AZD

Выберите один шаблон в собственной пустой директории; приведённые ниже команды — альтернативы. Команда с `.` инициализирует эту директорию.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Начинаем в 3 шага

Перед началом убедитесь, что ваша машина готова для выбранного шаблона:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Если какая-либо проверка не прошла, исправьте её прежде чем продолжить быстрое начало.

### Шаг 1: Установите AZD (2 минуты)

**Windows:**
```powershell
winget install microsoft.azd
```

**macOS:**
```bash
brew tap azure/azd && brew install azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

### Шаг 2: Аутентификация для AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Если вы не уверены, какой вариант вам нужен, пройдите полный процесс настройки в [Установка и настройка](docs/chapter-01-foundation/installation.md#authentication-setup).

### Шаг 3: Разверните ваше первое приложение

```bash
# Initialize from a template
azd init --template todo-nodejs-mongo .

# Deploy to Azure (creates everything!)
azd up
```

**🎉 Вот и всё!** Ваше приложение теперь работает в Azure.

### Очистка (не забудьте!)

```bash
# Remove all resources when done experimenting
azd down --force --purge
```

---

## 📚 Как использовать этот курс

Этот курс рассчитан на **пошаговое обучение** — начните там, где комфортно, и постепенно расширяйте знания:

| Ваш опыт | Начните здесь |
|-----------------|------------|
| **Новичок в Azure** | [Глава 1: Основы](#-chapter-1-foundation--quick-start) |
| **Знаю Azure, но новый в AZD** | [Глава 1: Основы](#-chapter-1-foundation--quick-start) |
| **Хочу развертывать AI-приложения** | [Глава 2: Разработка с упором на AI](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Хочу практические занятия** | [🎓 Интерактивный семинар](workshop/README.md) — 3-4 часа лабораторных |
| **Нужны шаблоны для продакшена** | [Глава 8: Продакшен и предприятие](#-chapter-8-production--enterprise-patterns) |

### Быстрая настройка

1. **Сделайте Fork этого репозитория**: [![GitHub forks](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Клонируйте его**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Получите помощь**: [Сообщество Azure Discord](https://discord.com/invite/ByRwuEEgH4)

> **Предпочитаете клонировать локально?**

> Этот репозиторий включает более 50 переводов на разные языки, что значительно увеличивает размер загрузки. Чтобы клонировать без переводов, используйте разреженную проверку:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Это даст вам все необходимое для прохождения курса с гораздо более быстрой загрузкой.


## Обзор курса

Освойте Azure Developer CLI (azd) через структурированные главы, рассчитанные на постепенное обучение. **Особое внимание уделяется развертыванию AI-приложений с интеграцией Microsoft Foundry.**

### Почему этот курс важен для современных разработчиков

Разработчикам, разворачивающим AI-нагрузки, часто требуется помощь в:
- Сложных мультисервисных AI-архитектурах
- Лучших практиках развертывания AI в продакшене  
- Интеграции и настройке Azure AI сервисов
- Оптимизации затрат для AI-нагрузок
- Поиске и устранении проблем при развертывании AI

### Цели обучения

Пройдя этот структурированный курс, вы:
- **Освоите основы AZD**: основные концепции, установка и настройка
- **Научитесь разворачивать AI-приложения**: используя AZD с сервисами Microsoft Foundry
- **Реализуете инфраструктуру как код**: управление ресурсами Azure с помощью шаблонов Bicep
- **Будете устранять неполадки развертываний**: решать распространённые проблемы и отлаживать ошибки
- **Оптимизировать под продакшен**: безопасность, масштабирование, мониторинг и управление затратами
- **Создавать решения с несколькими агентами**: развёртывать сложные AI-архитектуры

## Перед началом: учетные записи, доступ и предпосылки

Прежде чем начать Главу 1, убедитесь, что у вас есть следующее. Шаги установки в этом руководстве предполагают, что эти основы уже учтены.

- **Подписка Azure**: Вы можете использовать существующую подписку с работы или свою личную, либо создать [бесплатную пробную подписку](https://aka.ms/azurefreetrial), чтобы начать.
- **Права на создание ресурсов Azure**: для большинства упражнений вам нужен как минимум уровень доступа **Contributor** к целевой подписке или группе ресурсов. Некоторые главы могут предполагать, что вы можете создавать группы ресурсов, управляемые идентичности и назначения RBAC.
- [**Аккаунт GitHub**](https://github.com): полезен для форка репозитория, отслеживания собственных изменений и использования GitHub Codespaces для воркшопа.
- **Необходимые инструменты для шаблонов**: некоторым шаблонам нужны локальные инструменты, такие как Node.js, Python, Java или Docker. Запустите проверку установки перед началом, чтобы заранее выявить отсутствующие инструменты.
- **Базовое знакомство с терминалом**: вам не нужно быть экспертом, но должно быть комфортно работать с командами вроде `git clone`, `azd auth login` и `azd up`.

> **Работаете в корпоративной подписке?**
> Если вашу среду Azure администрирует администратор, заранее подтвердите, что вы можете развертывать ресурсы в подписке или группе ресурсов, которую планируете использовать. Если нет, попросите песочницу или доступ Contributor перед началом работы.

> **Новый в Azure?**
> Начните с собственной пробной подписки Azure или подписки с оплатой по факту на https://aka.ms/azurefreetrial, чтобы проходить упражнения от начала до конца без ожидания утверждений на уровне арендатора.

## 🗺️ Карта курса: быстрая навигация по главам

Каждая глава имеет отдельный README с целями обучения, быстрыми стартами и упражнениями:

| Глава | Тема | Уроки | Длительность | Сложность |
|---------|-------|---------|----------|------------|
| **[Гл. 1: Основы](docs/chapter-01-foundation/README.md)** | Начало работы | [Основы AZD](docs/chapter-01-foundation/azd-basics.md) &#124; [Установка](docs/chapter-01-foundation/installation.md) &#124; [Первый проект](docs/chapter-01-foundation/first-project.md) | 30-45 мин | ⭐ |
| **[Гл. 2: Разработка AI](docs/chapter-02-ai-development/README.md)** | AI-ориентированные приложения | [Интеграция Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI агенты](docs/chapter-02-ai-development/agents.md) &#124; [Развертывание моделей](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Воркшоп](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1-2 часа | ⭐⭐ |
| **[Гл. 3: Конфигурация](docs/chapter-03-configuration/README.md)** | Аутентификация и безопасность | [Конфигурация](docs/chapter-03-configuration/configuration.md) &#124; [Аутентификация и безопасность](docs/chapter-03-configuration/authsecurity.md) | 45-60 мин | ⭐⭐ |
| **[Гл. 4: Инфраструктура](docs/chapter-04-infrastructure/README.md)** | IaC и развертывание | [Руководство по развертыванию](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Provisioning](docs/chapter-04-infrastructure/provisioning.md) | 1-1.5 часа | ⭐⭐⭐ |
| **[Гл. 5: Мультиагентные решения](docs/chapter-05-multi-agent/README.md)** | AI-агентные решения | [Сценарий розничной торговли](examples/retail-scenario.md) &#124; [Паттерны координации](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2-3 часа | ⭐⭐⭐⭐ |
| **[Гл. 6: Предварительная подготовка](docs/chapter-06-pre-deployment/README.md)** | Планирование и проверка | [Предварительные проверки](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Планирование емкости](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [Выбор SKU](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 час | ⭐⭐ |
| **[Гл. 7: Поиск и устранение неисправностей](docs/chapter-07-troubleshooting/README.md)** | Отладка и исправление | [Распространенные проблемы](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Отладка](docs/chapter-07-troubleshooting/debugging.md) &#124; [AI-проблемы](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1-1.5 часа | ⭐⭐ |
| **[Гл. 8: Продакшен](docs/chapter-08-production/README.md)** | Корпоративные паттерны | [Практики продакшена](docs/chapter-08-production/production-ai-practices.md) | 2-3 часа | ⭐⭐⭐⭐ |
| **[🎓 Воркшоп](workshop/README.md)** | Практическая лаборатория | [Введение](workshop/docs/instructions/0-Introduction.md) &#124; [Выбор](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Проверка](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Разбор](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Конфигурация](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Настройка](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Завершение](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Итоги](workshop/docs/instructions/7-Wrap-up.md) | 3-4 часа | ⭐⭐ |

**Общее время курса:** ~10-14 часов | **Прогресс навыков:** Новичок → Готов к продакшену

---

## 📚 Главы для обучения

*Выберите путь обучения в зависимости от уровня опыта и целей*

### 🚀 Глава 1: Основы и быстрый старт
**Предварительные требования**: подписка Azure, базовые знания командной строки  
**Длительность**: 30-45 минут  
**Сложность**: ⭐

#### Чему вы научитесь
- Основы Azure Developer CLI
- Установка AZD на вашу платформу
- Ваше первое успешное развертывание

#### Ресурсы для обучения
- **🎯 Начните здесь**: [Что такое Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Теория**: [Основы AZD](docs/chapter-01-foundation/azd-basics.md) - основные концепции и терминология
- **⚙️ Установка**: [Установка и настройка](docs/chapter-01-foundation/installation.md) - руководство по платформам
- **🛠️ Практика**: [Ваш первый проект](docs/chapter-01-foundation/first-project.md) - пошаговое руководство
- **📋 Быстрая справка**: [Шпаргалка по командам](resources/cheat-sheet.md)

#### Практические упражнения
```bash
# Quick installation check
azd version

# Deploy your first application
azd init --template todo-nodejs-mongo .
azd up
```

**💡 Результат главы**: успешно развернуть простое веб-приложение в Azure с помощью AZD

**✅ Проверка успешности:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd init --template todo-nodejs-mongo  # Initializes project
azd up                  # Deploys to Azure
azd show                # Displays running app URL
# Application opens in browser and works
azd down --force --purge  # Cleans up resources
```

**📊 Время на выполнение:** 30-45 минут  
**📈 Навыки после:** способен самостоятельно развертывать базовые приложения

---

### 🤖 Глава 2: AI-ориентированная разработка (рекомендуется для разработчиков AI)
**Предварительные требования**: пройдена глава 1  
**Длительность**: 1-2 часа  
**Сложность**: ⭐⭐

#### Чему вы научитесь
- Интеграция Microsoft Foundry с AZD
- Развертывание AI-приложений
- Понимание конфигураций AI-сервисов

#### Ресурсы для обучения
- **🎯 Начните здесь**: [Интеграция Microsoft Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI агенты**: [Руководство по AI агентам](docs/chapter-02-ai-development/agents.md) - развёртывание интеллектуальных агентов с AZD
- **📖 Паттерны**: [Развертывание AI моделей](docs/chapter-02-ai-development/ai-model-deployment.md) - развертывание и управление AI-моделями
- **🛠️ Воркшоп**: [Лаборатория AI Workshop](docs/chapter-02-ai-development/ai-workshop-lab.md) - подготовка AI-решений к AZD
- **🎥 Интерактивное руководство**: [Материалы мастер-класса](workshop/README.md) - Обучение в браузере с MkDocs * Среда DevContainer
- **📋 Шаблоны**: [Шаблоны Microsoft Foundry](#featured-microsoft-foundry-templates)
- **📝 Примеры**: [Примеры развертывания AZD](examples/README.md)

#### Практические упражнения
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Результат главы**: Развернуть и настроить чат-приложение с искусственным интеллектом и возможностями RAG

**✅ Проверка успешности:**
```bash
# After Chapter 2, you should be able to:
azd init --template azure-search-openai-demo .
azd up
# Test the AI chat interface
# Ask questions and get AI-powered responses with sources
# Verify search integration works
azd monitor  # Check Application Insights shows telemetry
azd down --force --purge
```

**📊 Временные затраты:** 1-2 часа  
**📈 Навыки после:** Умеете развертывать AI-приложения для обучения и выявлять дополнительные требования к производственной готовности
**💰 Информация о затратах:** Понимание затрат $80-150/месяц на разработку, $300-3500/месяц на производство

#### 💰 Учет затрат на AI-развертывания

**Среда разработки (приблизительно $80-150/месяц):**
- Модели Microsoft Foundry (оплата по мере использования): $0-50/месяц (зависит от использования токенов)
- AI Search (базовый уровень): $75/месяц
- Container Apps (потребление): $0-20/месяц
- Хранилище (стандартное): $1-5/месяц

**Производственная среда (приблизительно $300-3,500+/месяц):**
- Модели Microsoft Foundry (PTU для стабильной производительности): $3,000+/месяц ИЛИ оплата по мере использования при высоких объемах
- AI Search (стандартный уровень): $250/месяц
- Container Apps (выделенные): $50-100/месяц
- Application Insights: $5-50/месяц
- Хранилище (премиум): $10-50/месяц

**💡 Советы по оптимизации затрат:**
- Проверьте цены на вывод модели и кредитные лимиты для аккаунта; Azure OpenAI не включает универсальный бесплатный лимит в 50 000 токенов в месяц
- Запустите `azd down`, чтобы удалить ресурсы, когда они больше не нужны, после проверки выбранной среды
- Начинайте с оплаты по факту использования, переходите на PTU только для производства
- Используйте `azd provision --preview` для проверки планируемой инфраструктуры, затем оценивайте ресурсы с помощью Azure Pricing Calculator
- Включите автоматическое масштабирование: платите только за фактическое использование

**Мониторинг затрат:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Глава 3: Конфигурация и Аутентификация
**Предварительные требования**: Глава 1 завершена  
**Продолжительность**: 45-60 минут  
**Сложность**: ⭐⭐

#### Что изучите
- Конфигурация и управление средой
- Лучшие практики аутентификации и безопасности
- Именование и организация ресурсов

#### Учебные материалы
- **📖 Конфигурация**: [Руководство по конфигурации](docs/chapter-03-configuration/configuration.md) - Настройка среды
- **🔐 Безопасность**: [Паттерны аутентификации и управляемая идентичность](docs/chapter-03-configuration/authsecurity.md) - Паттерны аутентификации
- **📝 Примеры**: [Пример приложения с базой данных](examples/database-app/README.md) - Примеры баз данных AZD

#### Практические упражнения
- Настройка нескольких сред (dev, staging, prod)
- Настройка аутентификации с управляемой идентичностью
- Реализация конфигураций для конкретных сред

**💡 Результат главы**: Управлять несколькими средами с правильной аутентификацией и безопасностью

---

### 🏗️ Глава 4: Инфраструктура как код и развертывание
**Предварительные требования**: Главы 1-3 завершены  
**Продолжительность**: 1-1.5 часа  
**Сложность**: ⭐⭐⭐

#### Что изучите
- Расширенные паттерны развертывания
- Инфраструктура как код с Bicep
- Стратегии предоставления ресурсов

#### Учебные материалы
- **📖 Развертывание**: [Руководство по развертыванию](docs/chapter-04-infrastructure/deployment-guide.md) - Полные рабочие процессы
- **🏗️ Предоставление ресурсов**: [Управление ресурсами Azure](docs/chapter-04-infrastructure/provisioning.md) - Управление ресурсами Azure
- **📝 Примеры**: [Пример контейнерного приложения](../../examples/container-app) - Контейнеризированные развертывания

#### Практические упражнения
- Создание пользовательских шаблонов Bicep
- Развертывание многосервисных приложений
- Реализация стратегий синие-зеленые развертывания

**💡 Результат главы**: Развертывать сложные многосервисные приложения с использованием пользовательских шаблонов инфраструктуры

---

### 🎯 Глава 5: Многоагентные AI-решения (Продвинутый уровень)
**Предварительные требования**: Главы 1-2 завершены  
**Продолжительность**: 2-3 часа  
**Сложность**: ⭐⭐⭐⭐

#### Что изучите
- Паттерны архитектуры многоагентных систем
- Оркестровка и координация агентов
- AI-развертывания, готовые к производству

#### Учебные материалы
- **🤖 Избранный дизайн**: [Розничное мультиагентное решение](examples/retail-scenario.md) - Шаблон архитектуры, а не полноценное приложение
- **🛠️ ARM шаблоны**: [Пакет ARM шаблонов](../../examples/retail-multiagent-arm-template) - Каркас инфраструктуры; ознакомьтесь с предпосылками и отсутствующими компонентами приложения
- **📖 Архитектура**: [Паттерны координации мультиагентов](docs/chapter-06-pre-deployment/coordination-patterns.md) - Паттерны

#### Практические упражнения
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Результат главы**: Понять дизайн мультиагентов и определить работу по реализации, валидации и эксплуатации, необходимую помимо каркаса инфраструктуры

---

### 🔍 Глава 6: Предварительная валидация и планирование перед развертыванием
**Предпосылки**: Пройдена Глава 4  
**Продолжительность**: 1 час  
**Сложность**: ⭐⭐

#### Чему вы научитесь
- Планирование емкости и валидация ресурсов
- Стратегии выбора SKU
- Предварительные проверки и автоматизация

#### Ресурсы для обучения
- **📊 Планирование**: [Планирование емкости](docs/chapter-06-pre-deployment/capacity-planning.md) - Валидация ресурсов
- **💰 Выбор**: [Выбор SKU](docs/chapter-06-pre-deployment/sku-selection.md) - Экономически эффективные варианты
- **✅ Валидация**: [Предварительные проверки](docs/chapter-06-pre-deployment/preflight-checks.md) - Автоматизированные скрипты

#### Практические упражнения
- Запуск скриптов валидации емкости
- Оптимизация выбора SKU для снижения затрат
- Внедрение автоматизированных проверок перед развертыванием

**💡 Результат главы**: Валидировать и оптимизировать развертывания до их выполнения

---

### 🚨 Глава 7: Устранение неполадок и отладка
**Предпосылки**: Пройдена любая глава по развертыванию  
**Продолжительность**: 1-1.5 часа  
**Сложность**: ⭐⭐

#### Чему вы научитесь
- Систематические подходы к отладке
- Типичные проблемы и способы их решения
- Специфическое устранение проблем ИИ

#### Ресурсы для обучения
- **🔧 Частые проблемы**: [Частые проблемы](docs/chapter-07-troubleshooting/common-issues.md) - FAQ и решения
- **🕵️ Отладка**: [Руководство по отладке](docs/chapter-07-troubleshooting/debugging.md) - Пошаговые стратегии
- **🤖 Проблемы ИИ**: [Специфическое устранение проблем ИИ](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Проблемы сервисов ИИ

#### Практические упражнения
- Диагностика сбоев развертывания
- Решение проблем аутентификации
- Отладка подключения к ИИ-сервисам

**💡 Результат главы**: Самостоятельно диагностировать и решать типичные проблемы развертывания

---

### 🏢 Глава 8: Паттерны для производства и предприятий
**Предпосылки**: Пройдены главы 1-4  
**Продолжительность**: 2-3 часа  
**Сложность**: ⭐⭐⭐⭐

#### Чему вы научитесь
- Стратегии развертывания для производства
- Паттерны безопасности для предприятий
- Мониторинг и оптимизация затрат

#### Ресурсы для обучения
- **🏭 Производство**: [Лучшие практики AI для производства](docs/chapter-08-production/production-ai-practices.md) - Паттерны предприятий
- **📝 Примеры**: [Пример микросервисов](../../examples/microservices) - Сложные архитектуры
- **📊 Мониторинг**: [Интеграция с Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - Мониторинг

#### Практические упражнения
- Внедрение паттернов безопасности для предприятий
- Настройка комплексного мониторинга
- Развертывание в производство с надлежащим управлением

**💡 Результат главы**: Развертывать производственные приложения с полной функциональностью для предприятий

---

## 🎓 Обзор мастерской: Практический обучающий опыт

> **⚠️ СТАТУС МАСТЕРСКОЙ: Активная разработка**  
> Материалы мастерской сейчас разрабатываются и совершенствуются. Основные модули работают, но некоторые продвинутые разделы еще не завершены. Мы активно работаем над полным завершением содержимого. [Отслеживать прогресс →](workshop/README.md)

### Интерактивные материалы мастерской
**Полное практическое обучение с браузерными инструментами и пошаговыми упражнениями**

Наши материалы мастерской предоставляют структурированный интерактивный опыт обучения, дополняющий программу глав, приведенную выше. Мастерская предназначена как для самостоятельного обучения, так и для занятий под руководством инструктора.

#### 🛠️ Особенности мастерской
- **Интерфейс в браузере**: Полноценная мастерская на базе MkDocs с поиском, копированием и функциями темы
- **Интеграция с GitHub Codespaces**: Одним кликом настройка среды разработки
- **Структурированный путь обучения**: 8 модулей с пошаговыми упражнениями (всего 3-4 часа)
- **Прогрессивная методология**: Введение → Выбор → Валидация → Разбор → Конфигурация → Кастомизация → Очистка → Итог
- **Интерактивная среда DevContainer**: Преднастройка инструментов и зависимостей

#### 📚 Структура модулей мастерской
Мастерская следует **прогрессивной методологии из 8 модулей**, которая ведет от ознакомления к мастерству в развертывании:

| Модуль | Тема | Что вы сделаете | Продолжительность |
|--------|-------|----------------|----------|
| **0. Введение** | Обзор мастерской | Понять цели обучения, предпосылки и структуру мастерской | 15 мин |
| **1. Выбор** | Поиск шаблонов | Изучить шаблоны AZD и выбрать подходящий AI шаблон для вашего сценария | 20 мин |
| **2. Валидация** | Развертывание и проверка | Развернуть шаблон с `azd up` и проверить работу инфраструктуры | 30 мин |
| **3. Разбор** | Понимание структуры | Использовать GitHub Copilot для изучения архитектуры шаблона, Bicep файлов и организации кода | 30 мин |
| **4. Конфигурация** | Глубокое погружение в azure.yaml | Освоить конфигурацию `azure.yaml`, хуки жизненного цикла и переменные окружения | 30 мин |
| **5. Кастомизация** | Сделать под себя | Включить AI поиск, трассировку, оценку и настроить под ваш сценарий | 45 мин |
| **6. Очистка** | Уборка | Безопасно удалить ресурсы с помощью `azd down --purge` | 15 мин |
| **7. Итог** | Следующие шаги | Подвести итоги, повторить ключевые концепции и продолжить обучение | 15 мин |

**Ход мастерской:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Начало работы с мастерской
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Результаты обучения мастерской
По завершении мастерской участники смогут:
- **Развертывать производственные AI-приложения**: Использовать AZD с сервисами Microsoft Foundry
- **Освоить мультиагентные архитектуры**: Реализовывать координированные решения AI-агентов
- **Внедрять лучшие практики безопасности**: Настраивать аутентификацию и контроль доступа
- **Оптимизировать масштабируемость**: Проектировать экономичные и производительные развертывания
- **Устранять проблемы развертывания**: Самостоятельно решать типичные проблемы

#### 📖 Ресурсы мастерской
- **🎥 Интерактивное руководство**: [Материалы мастерской](workshop/README.md) - Обучающая среда в браузере
- **📋 Инструкции по модулям**:
  - [0. Введение](workshop/docs/instructions/0-Introduction.md) - Обзор и цели мастерской
  - [1. Выбор](workshop/docs/instructions/1-Select-AI-Template.md) - Поиск и выбор AI шаблонов
  - [2. Валидация](workshop/docs/instructions/2-Validate-AI-Template.md) - Развертывание и проверка шаблонов
  - [3. Разбор](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Изучение архитектуры шаблонов
  - [4. Конфигурация](workshop/docs/instructions/4-Configure-AI-Template.md) - Освоение azure.yaml
  - [5. Кастомизация](workshop/docs/instructions/5-Customize-AI-Template.md) - Настройка под сценарий
  - [6. Очистка](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Удаление ресурсов
  - [7. Итог](workshop/docs/instructions/7-Wrap-up.md) - Итоги и дальнейшие шаги
- **🛠️ AI Workshop Lab**: [Лаборатория мастерской AI](docs/chapter-02-ai-development/ai-workshop-lab.md) - Упражнения по AI
- **💡 Быстрый старт**: [Руководство по настройке мастерской](workshop/README.md#browser-based-guide) - Конфигурация среды

**Идеально для**: Корпоративного обучения, университетских курсов, самостоятельного изучения и буткемпов для разработчиков.

---

## 📖 Подробно: Возможности AZD

Помимо основ, AZD предлагает мощные возможности для производственных развертываний:

- **Развертывания на основе шаблонов** - Использование готовых шаблонов для распространенных паттернов приложений
- **Инфраструктура как код** - Управление ресурсами Azure с помощью Bicep или Terraform  
- **Интегрированные рабочие процессы** - Бесшовное предоставление, развертывание и мониторинг приложений
- **Дружественный к разработчикам** - Оптимизация продуктивности и опыта разработчика

### **AZD + Microsoft Foundry: Идеально для развертываний AI**

**Почему AZD для AI решений?** AZD решает ключевые сложности, с которыми сталкиваются разработчики AI:

- **Готовые AI шаблоны** - Преднастроенные шаблоны для моделей Microsoft Foundry, сервисов Azure AI и нагрузок ML
- **Безопасные развертывания AI** - Встроенные паттерны безопасности для сервисов AI, ключей API и конечных точек моделей  
- **Паттерны AI для производства** - Лучшие практики масштабируемых и экономичных развертываний AI приложений
- **Конечные AI рабочие процессы** - От разработки моделей до производственного развертывания с мониторингом
- **Оптимизация расходов** - Умное распределение ресурсов и стратегии масштабирования для AI нагрузок
- **Интеграция с Microsoft Foundry** - Бесшовное подключение к каталогу моделей и конечным точкам Microsoft Foundry

---

## 🎯 Библиотека шаблонов и примеров

### Избранное: Шаблоны Microsoft Foundry
**Начинайте здесь, если разворачиваете AI-приложения!**

> **Примечание:** Эти шаблоны демонстрируют различные AI паттерны. Некоторые являются внешними Azure Samples, другие — локальными реализациями.

| Шаблон | Глава | Сложность | Сервисы | Тип |
|----------|---------|------------|----------|------|
| [**Начало работы с AI чатами**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Глава 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Внешний |
| [**Начало работы с AI агентами**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Глава 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Внешний |
| [**Демонстрация Azure Search + OpenAI**](https://github.com/Azure-Samples/azure-search-openai-demo) | Глава 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (по умолчанию) + Storage | Внешний |
| [**Быстрый старт OpenAI чат-приложения**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Глава 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Внешний |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Глава 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Внешний |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Глава 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Внешний |
| [**Розничное мультиагентное решение**](examples/retail-scenario.md) | Глава 5 | ⭐⭐⭐⭐ | Предлагаемая архитектура и каркас инфраструктуры; требуется реализация приложения | **Локальный шаблон** |

### Избранное: Полные учебные сценарии
**Шаблоны приложений, готовые для производства, соотнесены с учебными главами**

| Шаблон | Учебная глава | Сложность | Ключевые навыки |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Глава 2 | ⭐ | Основные паттерны развертывания AI |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Глава 2 | ⭐⭐ | Реализация RAG с Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Глава 2 | ⭐⭐ | Чат с поддержкой агентов и тесты оценки для примеров |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Глава 5 | ⭐⭐⭐ | Фреймворк агентов и вызов функций |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Глава 8 | ⭐⭐⭐ | Оркестрация AI в корпоративной среде |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Глава 5 | ⭐⭐⭐⭐ | Мультиагентная архитектура с агентами по работе с клиентами и запасами |

### Типы обучения на примерах

> **📌 Локальные vs. внешние примеры:**  
> **Локальные примеры** (в этом репозитории) = Изучайте README примера для статуса реализации и предпосылок
> **Внешние примеры** (Azure Samples) = Клонируйте из связанных репозиториев

#### Локальные примеры (готовы к использованию)
- [**Розничное мультиагентное решение**](examples/retail-scenario.md) - Шаблон архитектуры с ARM каркасом инфраструктуры
  - Предлагаемые роли агентов по работе с клиентами и запасами
  - Мониторинг, оценка и код приложения должны быть реализованы и проверены
  - Одного лишь предоставления ресурсов недостаточно для рабочей розничной системы

#### Локальные примеры - Контейнерные приложения (главы 2-5)
**Полные примеры развертывания контейнеров в этом репозитории:**
- [**Примеры Container App**](examples/container-app/README.md) - Полное руководство по развертыванию контейнеров
  - [Простой Flask API](../../examples/container-app/simple-flask-api) - Базовый REST API с масштабируемостью до нуля
  - [Архитектура микросервисов](../../examples/container-app/microservices) - Образец с двумя сервисами; доработка для продакшна требует дополнительной работы
  - Быстрый старт, продакшн и продвинутые паттерны развертывания
  - Руководство по мониторингу, безопасности и оптимизации затрат

#### Внешние примеры - Простые приложения (главы 1-2)
**Клонируйте эти репозитории Azure Samples для начала работы:**
- [Простое веб-приложение - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Основные паттерны развертывания
- [Статический сайт - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Развертывание статического контента
- [Приложение в контейнере - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - Развертывание REST API

#### Внешние примеры - интеграция с базой данных (главы 3-4)  
- [Приложение базы данных - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Шаблоны подключения к базе данных
- [Функции + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Безсерверные рабочие процессы данных

#### Внешние примеры - продвинутые шаблоны (главы 4-8)
- [Java микросервисы](https://github.com/Azure-Samples/java-microservices-aca-lab) - Архитектуры с множеством сервисов
- [Фоновые задачи приложений в контейнерах](https://github.com/Azure-Samples/container-apps-jobs) - Фоновая обработка  
- [Корпоративный ML конвейер](https://github.com/Azure/mlops-v2) - Образцы MLOps; не является готовым шаблоном AZD

### Внешние коллекции шаблонов
- [**Официальная галерея шаблонов AZD**](https://azure.github.io/awesome-azd/) - Курируемая коллекция официальных и пользовательских шаблонов
- [**Шаблоны Azure Developer CLI**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Документация шаблонов Microsoft Learn
- [**Каталог примеров**](examples/README.md) - Локальные обучающие примеры с подробными объяснениями

---

## 📚 Ресурсы для обучения и ссылки

### Быстрые ссылки
- [**Шпаргалка по командам**](resources/cheat-sheet.md) - Основные команды azd, организованные по главам
- [**Глоссарий**](resources/glossary.md) - Терминология Azure и azd  
- [**Часто задаваемые вопросы**](resources/faq.md) - Популярные вопросы по главам для обучения
- [**Учебное руководство**](resources/study-guide.md) - Комплексные практические упражнения

### Практические мастер-классы
- [**Лаборатория AI Workshop**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Сделайте свои AI решения готовыми к развертыванию через AZD (2-3 часа)
- [**Интерактивный мастер-класс**](workshop/README.md) - Руководство из 8 модулей с MkDocs и GitHub Codespaces
  - Структура: Введение → Выбор → Проверка → Деконструкция → Конфигурация → Кастомизация → Завершение → Итог

### Внешние обучающие ресурсы
- [Документация Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Центр архитектуры Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Калькулятор цен Azure](https://azure.microsoft.com/pricing/calculator/)
- [Статус Azure](https://status.azure.com/)

### Навыки AI-агента для вашего редактора
- [**Microsoft Azure Skills на skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 открытых навыков агента для Azure AI, Foundry, развертывания, диагностики, оптимизации затрат и прочее. Устанавливаются в GitHub Copilot, Cursor, Claude Code или любому поддерживаемому агенту:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Быстрое руководство по устранению неполадок

**Типичные проблемы новичков и немедленные решения:**

<details>
<summary><strong>❌ "azd: команда не найдена"</strong></summary>

```bash
# Install AZD first
# Windows (PowerShell):
winget install microsoft.azd

# macOS:
brew tap azure/azd && brew install azd

# Linux:
curl -fsSL https://aka.ms/install-azd.sh | bash

# Verify installation
azd version
```
</details>

<details>
<summary><strong>❌ "Подписка не найдена" или "Подписка не установлена"</strong></summary>

```bash
# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id-or-name>"

# Set for AZD environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# Verify
az account show
```
</details>

<details>
<summary><strong>❌ "InsufficientQuota" или "Превышена квота"</strong></summary>

```bash
# Try different Azure region
azd env set AZURE_LOCATION "westus2"
azd up

# Or use smaller SKUs in development
# Edit infra/main.parameters.json:
{
  "sku": "B1"  // Instead of "P1V2"
}
```
</details>

<details>
<summary><strong>❌ "azd up" останавливается посередине</strong></summary>

```bash
# Option 1: Inspect the error and retry after correcting its cause
azd show
azd up --debug

# Option 2: Just fix infrastructure
azd provision

# Option 3: Check detailed status
azd show

# Option 4: Check logs in Azure Monitor
azd monitor --logs
```
</details>

<details>
<summary><strong>❌ "Ошибка аутентификации" или "Токен просрочен"</strong></summary>

```bash
# Re-authenticate for AZD
azd auth logout
azd auth login

# Optional: refresh Azure CLI too if you are running az commands
az logout
az login

# Verify authentication
az account show
```
</details>

<details>
<summary><strong>❌ "Ресурс уже существует" или конфликт имён</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ Развёртывание шаблона занимает слишком много времени</strong></summary>

**Нормальное время ожидания:**
- Простое веб-приложение: 5-10 минут
- Приложение с базой данных: 10-15 минут
- AI приложения: 15-25 минут (Provisioning OpenAI происходит медленно)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ "Доступ запрещён" или "Forbidden"</strong></summary>

```bash
# Check your Azure role
az role assignment list --assignee $(az account show --query user.name -o tsv)

# You need at least "Contributor" role
# Ask your Azure admin to grant:
# - Contributor (for resources)
# - User Access Administrator (for role assignments)
```
</details>

<details>
<summary><strong>❌ Не удаётся найти URL развернутого приложения</strong></summary>

```bash
# Show all service endpoints
azd show

# Or open Azure Portal
azd monitor

# Check specific service
azd env get-values
# Look for *_URL variables
```
</details>

### 📚 Полные ресурсы по устранению неполадок

- **Руководство по распространённым проблемам:** [Подробные решения](docs/chapter-07-troubleshooting/common-issues.md)
- **Проблемы, связанные с AI:** [Устранение неполадок AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Руководство по отладке:** [Пошаговая отладка](docs/chapter-07-troubleshooting/debugging.md)
- **Получить помощь:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Завершение курса и сертификация

### Отслеживание прогресса
Отслеживайте свой прогресс в обучении по каждой главе:

- [ ] **Глава 1**: Основы и быстрый старт ✅
- [ ] **Глава 2**: Разработка с акцентом на AI ✅  
- [ ] **Глава 3**: Конфигурация и аутентификация ✅
- [ ] **Глава 4**: Инфраструктура как код и развертывание ✅
- [ ] **Глава 5**: Мультиагентные AI решения ✅
- [ ] **Глава 6**: Проверка и планирование перед развертыванием ✅
- [ ] **Глава 7**: Устранение неполадок и отладка ✅
- [ ] **Глава 8**: Производственные и корпоративные шаблоны ✅

### Проверка знаний
После завершения каждой главы проверьте свои знания:
1. **Практическое упражнение**: Выполните практическое развертывание главы
2. **Проверка знаний**: Ознакомьтесь с разделом FAQ по вашей главе
3. **Обсуждение в сообществе**: Поделитесь опытом в Azure Discord
4. **Следующая глава**: Переходите к следующему уровню сложности

### Преимущества завершения курса
После завершения всех глав вы получите:
- **Опыт в производстве**: Реальные AI-приложения, развернутые в Azure
- **Профессиональные навыки**: Способность развертывать решения на корпоративном уровне  
- **Признание в сообществе**: Активное членство в сообществе разработчиков Azure
- **Карьерный рост**: Востребованные знания в AZD и AI-развертывании

---

## 🤝 Сообщество и поддержка

### Получить помощь и поддержку
- **Технические проблемы**: [Сообщить об ошибках и запросить функции](https://github.com/microsoft/azd-for-beginners/issues)
- **Вопросы по обучению**: [Сообщество Microsoft Azure Discord](https://discord.gg/microsoft-azure) и [![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Помощь по AI**: Присоединяйтесь к [![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Документация**: [Официальная документация Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Информация сообщества из Microsoft Foundry Discord

**Темы обсуждения сообщества:**
- Развертывания с несколькими сервисами, управление учётными данными, готовность к производству
- Специфичные для AI шаблоны, руководства по устранению неполадок и лучшие практики

**Присоединяйтесь к нашему сообществу, чтобы:**
- Делитесь своим опытом AZD + AI и получайте помощь
- Получайте ранние превью новых AI-шаблонов
- Вносите вклад в лучшие практики по развертыванию AI
- Влиять на развитие новых функций AI + AZD

### Вклад в курс
Мы приветствуем ваши вклады! Пожалуйста, ознакомьтесь с нашим [Руководством по внесению изменений](CONTRIBUTING.md) для информации о:
- **Улучшения контента**: Улучшайте существующие главы и примеры
- **Новые примеры**: Добавляйте реальные сценарии и шаблоны  
- **Перевод**: Помогайте поддерживать многоязычную поддержку
- **Сообщения об ошибках**: Повышайте точность и ясность
- **Стандарты сообщества**: Соблюдайте наши инклюзивные правила сообщества

---

## 📄 Информация о курсе

### Лицензия
Данный проект лицензируется под MIT License - см. файл [LICENSE](../../LICENSE) для подробностей.

### Связанные обучающие ресурсы Microsoft

Наша команда выпускает и другие комплексные курсы:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j для начинающих](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js для начинающих](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain для начинающих](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Агенты
[![AZD для начинающих](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI для начинающих](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP для начинающих](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI агенты для начинающих](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Серия по генеративному AI
[![Генеративный AI для начинающих](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Генеративный AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Генеративный AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Генеративный AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Основное обучение
[![Машинное обучение для начинающих](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Аналитика данных для начинающих](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI для начинающих](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Кибербезопасность для начинающих](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Веб-разработка для начинающих](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT для начинающих](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Разработка XR для начинающих](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Серия Copilot
[![Copilot для парного программирования с AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot для C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Приключение с Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Навигация по курсу

**🚀 Готовы начать обучение?**

**Новички**: Начните с [Глава 1: Основы и быстрый старт](#-chapter-1-foundation--quick-start)  
**Разработчики AI**: Перейдите к [Глава 2: Разработка с акцентом на AI](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Опытные разработчики**: Начните с [Глава 3: Конфигурация и аутентификация](#️-chapter-3-configuration--authentication)

**Следующие шаги**: [Начать главу 1 - Основы AZD](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->