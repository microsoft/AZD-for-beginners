# AZD за почетнике: структурисано путовање учења

![AZD за почетнике](../../translated_images/sr/azdbeginners.5527441dd9f74068.webp) 

[![Посматрачи на GitHub-у](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![Форковања на GitHub-у](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![Звездице на GitHub-у](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Аутоматизовани преводи (Увек ажурно)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Арапски](../ar/README.md) | [Бенгалски](../bn/README.md) | [Бугарски](../bg/README.md) | [Бурмански (Мјанмар)](../my/README.md) | [Кинески (поједностављени)](../zh-CN/README.md) | [Кинески (традиционални, Хонгконг)](../zh-HK/README.md) | [Кинески (традиционални, Макао)](../zh-MO/README.md) | [Кинески (традиционални, Тајван)](../zh-TW/README.md) | [Хрватски](../hr/README.md) | [Чешки](../cs/README.md) | [Дански](../da/README.md) | [Холандски](../nl/README.md) | [Естонски](../et/README.md) | [Фински](../fi/README.md) | [Француски](../fr/README.md) | [Немачки](../de/README.md) | [Грчки](../el/README.md) | [Хебрејски](../he/README.md) | [Хинди](../hi/README.md) | [Мађарски](../hu/README.md) | [Индонежански](../id/README.md) | [Италијански](../it/README.md) | [Јапански](../ja/README.md) | [Канадски](../kn/README.md) | [Кмерски](../km/README.md) | [Корејски](../ko/README.md) | [Литвански](../lt/README.md) | [Малајски](../ms/README.md) | [Малајаламски](../ml/README.md) | [Марати](../mr/README.md) | [Непалски](../ne/README.md) | [Нигеријски пиџин](../pcm/README.md) | [Норвешки](../no/README.md) | [Персијски (фарси)](../fa/README.md) | [Пољски](../pl/README.md) | [Португалски (Бразил)](../pt-BR/README.md) | [Португалски (Португал)](../pt-PT/README.md) | [Панџаби (гурмуки)](../pa/README.md) | [Румунски](../ro/README.md) | [Руски](../ru/README.md) | [Српски (ћирилица)](./README.md) | [Словачки](../sk/README.md) | [Словеначки](../sl/README.md) | [Шпански](../es/README.md) | [Свахили](../sw/README.md) | [Шведски](../sv/README.md) | [Тагалог (филипински)](../tl/README.md) | [Тамилски](../ta/README.md) | [Телугу](../te/README.md) | [Тајландски](../th/README.md) | [Турски](../tr/README.md) | [Украјински](../uk/README.md) | [Урду](../ur/README.md) | [Вијетнамски](../vi/README.md)

> **Преферирате клонирање локално?**
>
> Ово спремиште садржи преводе на више од 50 језика, што знатно повећава величину преузимања. Да бисте клонирали спремиште без превода, користите sparse checkout:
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
> Тако ћете добити све што вам је потребно да завршите курс, уз знатно брже преузимање.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Шта је ново у azd-у данас

> 📌 **Ажурирање Foundry GA (2026-11-09):** Пакет **`microsoft.foundry` 1.0 је опште доступан**, објављено [5. новембра 2026.](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Користите **`azd >= 1.37.0`** и инсталирајте га помоћу `azd ext install microsoft.foundry`. Пратите [упутство за hosted-agent](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) за подешавање, локално тестирање и примену. Ово ажурирање се заснива на објављеним смерницама, а не на активној примени у Azure-у; општа доступност пакета не значи да су све опционалне функције, проширења или SDK-ови опште доступни.

Azure Developer CLI подржава многе типове апликација, укључујући веб-апликације, API-је и AI агенте, путем подржаних хостова, шаблона и проширења.

Ево шта то значи за вас:

- **GA пакет за развој уз Foundry.** `microsoft.foundry` инсталира седам основних проширења, укључујући агенте, пројекте и Agent Inspector. Код агента и поставке примене остају заједно у `azure.yaml`.
- **Тестирајте локално, па примените свој код.** Користите `azd ai agent init --deploy-mode code`, `azd provision`и `azd ai agent run` да бисте прегледали локалне захтеве и одговоре. Затим користите `azd deploy` за удаљену изградњу у Foundry-ју, без локалне изградње контејнера.
- **Мерите квалитет засебно.** Инсталирајте **`azure.ai.evaluations`** за `azd ai eval generate`, `init`и `run start`; није укључен у пакет. Чувајте проверене скупове података и критеријуме оцењивања уз свој код. За старије пројекте пратите [водич за миграцију процене и оптимизације](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Поново користите конфигурацију у CI/CD.** Након успешног `azd up`подесите цевовод помоћу `azd pipeline config`. Инсталирајте пакет на извршном окружењу и сачувајте генерисане поставке за аутентификацију и окружење.
- **Једноставније свакодневне основе.** Недавна издања су учинила да се `azd init` може безбедно поново покренути (безбедним за поновно покретање), омогућила да се `azd auth login` застарели токени аутоматски бришу и додала практичан `azd tool` упит за почетно подешавање.
- **Основни ток рада се није променио.** Било да примењујете апликацију за обавезе, микросервис или виш агената AI решење, команде су исте.

> **Напомена за кориснике Aspire-а:** Microsoft сада производ назива једноставно **Aspire** (раније „.NET Aspire“). Подршка за Aspire у azd-у није се променила — промењен је само назив.

Ако сте већ користили azd, подршка за AI је природно проширење — није засебан алат нити напредни курс. Ако тек почињете, научићете један ток рада који функционише за све.

---

## 🚀 Шта је Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** је алатка командне линије прилагођена програмерима која олакшава примену апликација у Azure. Уместо да ручно креирате и повезујете десетине Azure ресурса, можете да примените читаве апликације једном командом.

### Магија алатке `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

Шаблон садржи конфигурацију апликације и инфраструктуре. Успешна примена и даље захтева подржане услуге/моделе, довољне квоте и дозволе, исправне улазне податке и проверу примењене апликације. `azd up` не чини шаблон аутоматски безбедним, усаглашеним са прописима нити спремним за продукцију.

---

## ❓ Azure Developer CLI и Azure CLI: у чему је разлика?

Ово је најчешће питање које постављају почетници. Ево једноставног одговора:

| Функција | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Намена** | Управљање појединачним Azure ресурсима | Примена комплетних апликација |
| **Приступ** | Усмерен на инфраструктуру | Усмерен на апликације |
| **Пример** | `az webapp create --name myapp...` | `azd up` |
| **Крива учења** | Треба познавати Azure услуге | Довољно је познавати своју апликацију |
| **Најпогодније за** | DevOps, инфраструктуру | Програмере, израду прототипова |

### Једноставно поређење

- **Azure CLI** је као да имате сав алат потребан за градњу куће — чекиће, тестере, ексере. Можете да направите било шта, али морате да познајете грађевинарство.
- **Azure Developer CLI** је као да ангажујете извођача радова — опишете шта желите, а он обави градњу.

### Када користити који алат

| Сценарио | Користите ово |
|----------|----------|
| „Желим брзо да применим своју веб-апликацију“ | `azd up` |
| „Треба да направим само налог за складиште“ | `az storage account create` |
| „Правим комплетну AI апликацију“ | `azd init --template azure-search-openai-demo` |
| „Треба да отклоним проблем са одређеним Azure ресурсом“ | `az resource show` |
| „Желим да применим апликацију у конфигурисаном продукционом окружењу“ | Прегледајте конфигурацију, приступ, трошкове и оперативне контролне тачке пре него што `azd up --environment production` |

### Раде заједно!!

AZD и Azure CLI имају засебну аутентификацију и конфигурацију. Користите `azd auth login` за AZD, а `az login` када је Azure CLI изричито потребан некој куки или дијагностичкој команди. Можете да користите оба:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Пронађите шаблоне у Awesome AZD-у

Не почињите од нуле! **Awesome AZD** је збирка шаблона спремних за примену коју одржава заједница:

| Ресурс | Опис |
|----------|-------------|
| 🔗 [**Галерија Awesome AZD**](https://azure.github.io/awesome-azd/) | Прегледајте више од 200 шаблона и примените их једним кликом |
| 🔗 [**Пошаљите шаблон**](https://github.com/Azure/awesome-azd/issues) | Доприносите заједници својим шаблоном |
| 🔗 [**GitHub спремиште**](https://github.com/Azure/awesome-azd) | Означите звездицом и истражите изворни код |

### Популарни AI шаблони из Awesome AZD-а

Изаберите један шаблон у засебном празном директоријуму; команде у наставку су алтернативе. Завршни `.` иницијализује тај директоријум.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Почните у 3 корака

Пре него што почнете, проверите да ли је ваша машина спремна за шаблон који желите да примените:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Ако нека обавезна провера не прође, прво решите проблем, па наставите са брзим почетком.

### 1. корак: Инсталирајте AZD (2 минута)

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

### 2. корак: Аутентификујте се за AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Ако нисте сигурни шта вам је потребно, пратите цео поступак подешавања у одељку [Инсталација и подешавање](docs/chapter-01-foundation/installation.md#authentication-setup).

### 3. корак: Примените своју прву апликацију

```bash
# Initialize from a template
azd init --template todo-nodejs-mongo .

# Deploy to Azure (creates everything!)
azd up
```

**🎉 То је то!** Ваша апликација је сада активна у Azure-у.

### Чишћење (Не заборавите!)

```bash
# Remove all resources when done experimenting
azd down --force --purge
```

---

## 📚 Како користити овај курс

Овај курс је осмишљен за **постепено учење** — почните од онога што вам одговара и постепено напредујте:

| Ваше искуство | Почните овде |
|-----------------|------------|
| **Почетник сте у Azure-у** | [Поглавље 1: Основе](#-chapter-1-foundation--quick-start) |
| **Познат вам је Azure, али не и AZD** | [Поглавље 1: Основе](#-chapter-1-foundation--quick-start) |
| **Желите да примените AI апликације** | [Поглавље 2: Развој усмерен на AI](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Желите практичне вежбе** | [🎓 Интерактивна радионица](workshop/README.md) — вођена лабораторијска вежба од 3–4 сата |
| **Потребни су вам обрасци за продукцију** | [Поглавље 8: Продукција и предузећа](#-chapter-8-production--enterprise-patterns) |

### Брзо подешавање

1. **Направите форк овог спремишта**: [![Форковања на GitHub-у](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Клонирајте га**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Потражите помоћ**: [Azure Discord заједница](https://discord.com/invite/ByRwuEEgH4)

> **Више волите да клонирате локално??**

> Ово спремиште садржи више од 50 превода на различите језике, што значајно повећава величину преузимања. Да бисте клонирали спремиште без превода, користите sparse checkout:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Тако добијате све што вам је потребно да завршите курс, уз знатно брже преузимање.


## Преглед курса

Савладајте Azure Developer CLI (azd) кроз структурисана поглавља осмишљена за постепено учење. **Посебан нагласак је на примени AI апликација уз интеграцију са Microsoft Foundry.**

### Зашто је овај курс неопходан савременим програмерима

Програмерима који примењују AI радне оптерећења често су потребне смернице за:
- Сложене AI архитектуре са више услуга
- Најбоље праксе за примену AI решења у продукцији  
- Интеграцију и конфигурисање Azure AI услуга
- Оптимизацију трошкова AI радних оптерећења
- Отклањање проблема специфичних за примену AI решења

### Циљеви учења

По завршетку овог структурираног курса моћи ћете да:
- **Савладате основе AZD-а**: Основни концепти, инсталација и конфигурисање
- **Примењујете AI апликације**: Користите AZD са услугама Microsoft Foundry
- **Примените инфраструктуру као код**: Управљате Azure ресурсима помоћу Bicep шаблона
- **Отклањате проблеме са применама**: Решавате уобичајене проблеме и отклањате грешке
- **Оптимизујете решења за продукцију**: Безбедност, скалирање, надгледање и управљање трошковима
- **Правите решења са више агената**: Примењујете сложене AI архитектуре

## Пре почетка: налози, приступ и предуслови

Пре него што започнете 1. поглавље, проверите да ли сте припремили следеће. Кораци инсталације касније у овом водичу претпостављају да су ове основе већ обезбеђене.

- **Azure претплата**: Можете да користите постојећу претплату са посла или свој налог, или да направите [бесплатну пробну верзију](https://aka.ms/azurefreetrial) за почетак.
- **Дозвола за креирање Azure ресурса**: За већину вежби требало би да имате барем приступ са улогом **Contributor** на циљној претплати или групи ресурса. У неким поглављима може се претпоставити и да можете да креирате групе ресурса, управљане идентитете и RBAC доделе.
- [**GitHub налог**](https://github.com): Користан је за прављење сопствене копије спремишта, праћење сопствених измена и коришћење GitHub Codespaces-а за радионицу.
- **Предуслови за окружење шаблона**: Неки шаблони захтевају локалне алате као што су Node.js, Python, Java или Docker. Покрените алатку за проверу подешавања пре почетка како бисте на време открили недостајуће алате.
- **Основно познавање терминала**: Не морате бити стручњак, али требало би да умете да покрећете команде као што су `git clone`, `azd auth login`, и `azd up`.

> **Рад са пословном претплатом?**
> Ако Azure окружењем управља администратор, унапред проверите да ли можете да примените ресурсе у претплати или групи ресурса коју планирате да користите. Ако не можете, затражите претплату за тестирање или приступ са улогом Contributor пре него што почнете.

> **Нисте раније користили Azure??**
> Започните са сопственом Azure пробном претплатом или претплатом са наплатом по утрошку на адреси https://aka.ms/azurefreetrial да бисте могли да обавите све вежбе од почетка до краја без чекања на одобрења на нивоу закупца.

## 🗺️ Преглед курса: брза навигација по поглављима

Свако поглавље има наменски README са циљевима учења, брзим почетком и вежбама:

| Поглавље | Тема | Лекције | Трајање | Сложеност |
|---------|-------|---------|----------|------------|
| **[Погл. 1: Основе](docs/chapter-01-foundation/README.md)** | Почетак рада | [Основе AZD-а](docs/chapter-01-foundation/azd-basics.md) &#124; [Инсталација](docs/chapter-01-foundation/installation.md) &#124; [Први пројекат](docs/chapter-01-foundation/first-project.md) | 30–45 мин | ⭐ |
| **[Погл. 2: Развој AI решења](docs/chapter-02-ai-development/README.md)** | Апликације засноване на AI-ју | [Интеграција са Foundry-јем](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI агенти](docs/chapter-02-ai-development/agents.md) &#124; [Примена модела](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Радионица](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1–2 сата | ⭐⭐ |
| **[Погл. 3: Конфигурисање](docs/chapter-03-configuration/README.md)** | Аутентификација и безбедност | [Конфигурисање](docs/chapter-03-configuration/configuration.md) &#124; [Аутентификација и безбедност](docs/chapter-03-configuration/authsecurity.md) | 45–60 мин | ⭐⭐ |
| **[Погл. 4: Инфраструктура](docs/chapter-04-infrastructure/README.md)** | IaC и примена | [Водич за примену](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Обезбеђивање ресурса](docs/chapter-04-infrastructure/provisioning.md) | 1–1,5 сати | ⭐⭐⭐ |
| **[Погл. 5: Више агената](docs/chapter-05-multi-agent/README.md)** | Решења са AI агентима | [Сценарио малопродаје](examples/retail-scenario.md) &#124; [Обрасци координације](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2–3 сата | ⭐⭐⭐⭐ |
| **[Погл. 6: Припрема за примену](docs/chapter-06-pre-deployment/README.md)** | Планирање и провера | [Провере пре примене](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Планирање капацитета](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [Избор SKU-а](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 сат | ⭐⭐ |
| **[Погл. 7: Решавање проблема](docs/chapter-07-troubleshooting/README.md)** | Отклањање грешака и поправке | [Уобичајени проблеми](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Отклањање грешака](docs/chapter-07-troubleshooting/debugging.md) &#124; [Проблеми са AI-јем](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1–1,5 сати | ⭐⭐ |
| **[Погл. 8: Продукција](docs/chapter-08-production/README.md)** | Обрасци за предузећа | [Праксе за продукцију](docs/chapter-08-production/production-ai-practices.md) | 2–3 сата | ⭐⭐⭐⭐ |
| **[🎓 Радионица](workshop/README.md)** | Практична лабораторија | [Увод](workshop/docs/instructions/0-Introduction.md) &#124; [Избор](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Провера](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Разлагање](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Конфигурисање](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Прилагођавање](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Уклањање](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Завршетак](workshop/docs/instructions/7-Wrap-up.md) | 3–4 сата | ⭐⭐ |

**Укупно трајање курса:** ~10–14 сати | **Напредовање у вештинама:** Почетник → спреман за продукцију

---

## 📚 Поглавља за учење

*Изаберите путању учења према свом искуству и циљевима*

### 🚀 Поглавље 1: Основе и брзи почетак
**Предуслови**: Azure претплата, основно познавање командне линије  
**Трајање**: 30–45 минута  
**Сложеност**: ⭐

#### Шта ћете научити
- Разумевање основа Azure Developer CLI-ја
- Инсталирање AZD-а на својој платформи
- Успешна прва примена

#### Ресурси за учење
- **🎯 Почните овде**: [Шта је Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Теорија**: [Основе AZD-а](docs/chapter-01-foundation/azd-basics.md) - Основни концепти и терминологија
- **⚙️ Подешавање**: [Инсталација и подешавање](docs/chapter-01-foundation/installation.md) - Водичи за појединачне платформе
- **🛠️ Практичан рад**: [Ваш први пројекат](docs/chapter-01-foundation/first-project.md) - Упутство корак по корак
- **📋 Брзи приручник**: [Подсетник за команде](resources/cheat-sheet.md)

#### Практичне вежбе
```bash
# Quick installation check
azd version

# Deploy your first application
azd init --template todo-nodejs-mongo .
azd up
```

**💡 Резултат поглавља**: Успешно примените једноставну веб-апликацију у Azure помоћу AZD-а

**✅ Провера успешности:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd init --template todo-nodejs-mongo  # Initializes project
azd up                  # Deploys to Azure
azd show                # Displays running app URL
# Application opens in browser and works
azd down --force --purge  # Cleans up resources
```

**📊 Утрошено време:** 30–45 минута  
**📈 Ниво вештина по завршетку:** Можете самостално да примењујете основне апликације

---

### 🤖 Поглавље 2: Развој заснован на AI-ју (Препоручује се AI програмерима)
**Предуслови**: Завршено 1. поглавље  
**Трајање**: 1–2 сата  
**Сложеност**: ⭐⭐

#### Шта ћете научити
- Интеграција Microsoft Foundry-ја са AZD-ом
- Примена апликација заснованих на AI-ју
- Разумевање конфигурација AI услуга

#### Ресурси за учење
- **🎯 Почните овде**: [Интеграција са Microsoft Foundry-јем](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI агенти**: [Водич за AI агенте](docs/chapter-02-ai-development/agents.md) - Примените интелигентне агенте помоћу AZD-а
- **📖 Обрасци**: [Примена AI модела](docs/chapter-02-ai-development/ai-model-deployment.md) - Примените AI моделе и управљајте њима
- **🛠️ Радионица**: [Лабораторијска вежба о AI-ју](docs/chapter-02-ai-development/ai-workshop-lab.md) - Припремите AI решења за рад са AZD-ом
- **🎥 Интерактивни водич**: [Материјали за радионицу](workshop/README.md) - Учење у прегледачу помоћу MkDocs-а * Окружење DevContainer
- **📋 Шаблони**: [Шаблони Microsoft Foundry-ја](#featured-microsoft-foundry-templates)
- **📝 Примери**: [Примери примене помоћу AZD-а](examples/README.md)

#### Практичне вежбе
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Резултат поглавља**: Примените и конфигуришите апликацију за ћаскање засновану на AI-ју са могућностима RAG-а

**✅ Провера успешности:**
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

**📊 Утрошено време:** 1–2 сата  
**📈 Ниво вештина по завршетку:** Можете да примените AI апликације за учење и утврдите шта је још потребно да би биле спремне за продукцију
**💰 Свест о трошковима:** Разумите $80-150/месечне трошкове развоја и $300-3500/месечне трошкове продукције

#### 💰 Разматрање трошкова примене AI решења

**Развојно окружење (Процењено $80-150/месечно):**
- Модели Microsoft Foundry-ја (Плаћање по утрошку): $0-50/месечно (у зависности од броја токена)
- AI Search (Основни ниво): $75/месечно
- Container Apps (Потрошња): $0-20/месечно
- Складиште (Стандардно): $1-5/месечно

**Продукционо окружење (Процењено $300-3,500+/месечно):**
- Модели Microsoft Foundry-ја (PTU за доследне перформансе): $3,000+/месечно ИЛИ плаћање по утрошку при великом обиму
- AI Search (Стандардни ниво): $250/месечно
- Container Apps (Наменски): $50-100/месечно
- Application Insights: $5-50/месечно
- Складиште (Премијум): $10-50/месечно

**💡 Савети за оптимизацију трошкова:**
- Проверите цене закључивања модела и кредите доступне за ваш налог; Azure OpenAI не укључује универзалну бесплатну месечну квоту од 50.000 токена
- Покрените `azd down` да бисте избрисали ресурсе када вам више нису потребни, након што прегледате изабрано окружење
- Почните са наплатом заснованом на потрошњи, а на PTU пређите само за продукционо окружење
- Користите `azd provision --preview` да бисте прегледали планирану инфраструктуру, а затим проценили цену ресурса помоћу Azure Pricing Calculator-а
- Омогућите аутоматско скалирање: плаћајте само стварну потрошњу

**Надгледање трошкова:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Поглавље 3: Конфигурисање и аутентификација
**Предуслови**: Завршено 1. поглавље  
**Трајање**: 45–60 минута  
**Сложеност**: ⭐⭐

#### Шта ћете научити
- Конфигурисање и управљање окружењима
- Најбоље праксе за аутентификацију и безбедност
- Именовање и организација ресурса

#### Ресурси за учење
- **📖 Конфигурисање**: [Водич за конфигурисање](docs/chapter-03-configuration/configuration.md) - Подешавање окружења
- **🔐 Безбедност**: [Обрасци аутентификације и управљани идентитет](docs/chapter-03-configuration/authsecurity.md) - Обрасци аутентификације
- **📝 Примери**: [Пример апликације са базом података](examples/database-app/README.md) - Примери AZD апликација са базом података

#### Практичне вежбе
- Конфигуришите више окружења (развојно, припремно и продукционо)
- Подесите аутентификацију помоћу управљаног идентитета
- Примените конфигурације специфичне за окружење

**💡 Резултат поглавља**: Управљајте више окружења уз одговарајућу аутентификацију и безбедност

---

### 🏗️ Поглавље 4: Инфраструктура као код и примена
**Предуслови**: Завршена поглавља 1–3  
**Трајање**: 1–1,5 сати  
**Сложеност**: ⭐⭐⭐

#### Шта ћете научити
- Напредни обрасци примене
- Инфраструктура као код уз Bicep
- Стратегије обезбеђивања ресурса

#### Ресурси за учење
- **📖 Примена**: [Водич за примену](docs/chapter-04-infrastructure/deployment-guide.md) - Целовити радни токови
- **🏗️ Обезбеђивање ресурса**: [Обезбеђивање ресурса](docs/chapter-04-infrastructure/provisioning.md) - Управљање Azure ресурсима
- **📝 Примери**: [Пример Container App апликације](../../examples/container-app) - Примене у контејнерима

#### Практичне вежбе
- Направите прилагођене Bicep шаблоне
- Примените апликације са више услуга
- Примените стратегије плаво-зеленог постављања

**💡 Резултат поглавља**: Примените сложене апликације са више услуга помоћу прилагођених инфраструктурних шаблона

---

### 🎯 Поглавље 5: AI решења са више агената (Напредни ниво)
**Предуслови**: Завршена поглавља 1–2  
**Трајање**: 2–3 сата  
**Сложеност**: ⭐⭐⭐⭐

#### Шта ћете научити
- Обрасци архитектуре са више агената
- Оркестрација и координација агената
- Примене AI решења спремне за продукцију

#### Ресурси за учење
- **🤖 Истакнути дизајн**: [Решење за малопродају са више агената](examples/retail-scenario.md) - Нацрт архитектуре, није комплетна апликација
- **🛠ARM предлошци**: [Пакет ARM предлога](../../examples/retail-multiagent-arm-template) - Оквир инфраструктуре; проверите предуслове и недостајуће компоненте апликације
- **📖 Архитектура**: [Обрасци координације више агената](docs/chapter-06-pre-deployment/coordination-patterns.md) - Обрасци

#### Практичне вежбе
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Исход поглавља**: Разумети дизајн система са више агената и препознати рад на имплементацији, валидацији и операцијама који је потребан поред оквира инфраструктуре

---

### 🔍 Поглавље 6: Валидација и планирање пре примене
**Предуслови**: Завршено поглавље 4  
**Трајање**: 1 сат  
**Сложеност**: ⭐⭐

#### Шта ћете научити
- Планирање капацитета и валидација ресурса
- Стратегије избора SKU-ова
- Провере пре покретања и аутоматизација

#### Ресурси за учење
- **📊 Планирање**: [Планирање капацитета](docs/chapter-06-pre-deployment/capacity-planning.md) - Валидација ресурса
- **💰 Избор**: [Избор SKU-ова](docs/chapter-06-pre-deployment/sku-selection.md) - Исплативи избори
- **✅ Валидација**: [Провере пре покретања](docs/chapter-06-pre-deployment/preflight-checks.md) - Аутоматизоване скрипте

#### Практичне вежбе
- Покренути скрипте за валидацију капацитета
- Оптимизовати избор SKU-ова ради смањења трошкова
- Применити аутоматизоване провере пре примене

**💡 Исход поглавља**: Валидирати и оптимизовати примене пре њиховог извршавања

---

### 🚨 Поглавље 7: Решавање проблема и отклањање грешака
**Предуслови**: Завршено било које поглавље о примени  
**Трајање**: 1–1,5 сати  
**Сложеност**: ⭐⭐

#### Шта ћете научити
- Систематски приступи отклањању грешака
- Уобичајени проблеми и решења
- Решавање проблема специфичних за AI

#### Ресурси за учење
- **🔧 Уобичајени проблеми**: [Уобичајени проблеми](docs/chapter-07-troubleshooting/common-issues.md) - ЧПП и решења
- **🕵Отклањање грешака**: [Водич за отклањање грешака](docs/chapter-07-troubleshooting/debugging.md) - Стратегије корак по корак
- **🤖 Проблеми са AI-јем**: [Решавање проблема специфичних за AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Проблеми са AI услугама

#### Практичне вежбе
- Дијагностиковати неуспехе примене
- Решити проблеме са потврдом идентитета
- Отклонити проблеме са повезивањем AI услуга

**💡 Исход поглавља**: Самостално дијагностиковати и решавати уобичајене проблеме са применом

---

### 🏢 Поглавље 8: Обрасци за продукцију и предузећа
**Предуслови**: Завршена поглавља 1–4  
**Трајање**: 2–3 сата  
**Сложеност**: ⭐⭐⭐⭐

#### Шта ћете научити
- Стратегије примене у продукцији
- Обрасци безбедности за предузећа
- Надгледање и оптимизација трошкова

#### Ресурси за учење
- **🏭 Продукција**: [Најбоље праксе за AI у продукцији](docs/chapter-08-production/production-ai-practices.md) - Обрасци за предузећа
- **📝 Примери**: [Пример микросервиса](../../examples/microservices) - Сложене архитектуре
- **📊 Надгледање**: [Интеграција са Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - Надгледање

#### Практичне вежбе
- Применити обрасце безбедности за предузећа
- Подесити свеобухватно надгледање
- Применити у продукцију уз одговарајуће управљање

**💡 Исход поглавља**: Применити апликације спремне за предузећа, са свим могућностима за продукцију

---

## 🎓 Преглед радионице: Практично искуство учења

> **⚠Статус радионице: Активан развој**  
> Материјали за радионицу су тренутно у изради и доради. Основни модули су функционални, али неки напредни делови нису довршени. Активно радимо на томе да довршимо сав садржај. [Пратите напредак →](workshop/README.md)

### Интерактивни материјали за радионицу
**Свеобухватно практично учење помоћу алатки у прегледачу и вођених вежби**

Наши материјали за радионицу пружају структурисано, интерактивно искуство учења које допуњује наставни план заснован на поглављима изнад. Радионица је осмишљена и за самостално учење и за сесије које води инструктор.

#### 🛠️ Карактеристике радионице
- **Интерфејс у прегледачу**: Комплетна радионица заснована на MkDocs-у, са претрагом, копирањем и темама
- **Интеграција са GitHub Codespaces**: Подешавање развојног окружења једним кликом
- **Структурисана путања учења**: Вођене вежбе у 8 модула (Укупно 3–4 сата)
- **Постепена методологија**: Увод → Избор → Валидација → Растављање → Конфигурација → Прилагођавање → Уклањање → Завршетак
- **Интерактивно DevContainer окружење**: Унапред конфигурисане алатке и зависности

#### 📚 Структура модула радионице
Радионица прати **постепену методологију у 8 модула** која вас води од истраживања до овладавања применом:

| Модул | Тема | Шта ћете радити | Трајање |
|--------|-------|----------------|----------|
| **0. Увод** | Преглед радионице | Разумети циљеве учења, предуслове и структуру радионице | 15 мин |
| **1. Избор** | Проналажење предлошка | Истражити AZD предлошке и изабрати одговарајући AI предложак за свој сценарио | 20 мин |
| **2. Валидација** | Примена и провера | Применити предложак помоћу `azd up` и потврдити да инфраструктура функционише | 30 мин |
| **3. Растављање** | Разумевање структуре | Користити GitHub Copilot за истраживање архитектуре предлошка, Bicep датотека и организације кода | 30 мин |
| **4. Конфигурација** | Детаљније о azure.yaml | Овладати `azure.yaml` конфигурацијом, кукама животног циклуса и променљивама окружења | 30 мин |
| **5. Прилагођавање** | Прилагодите га својим потребама | Омогућити AI Search, праћење и евалуацију и прилагодити решење свом сценарију | 45 мин |
| **6. Уклањање** | Чишћење | Безбедно уклонити ресурсе помоћу `azd down --purge` | 15 мин |
| **7. Завршетак** | Следећи кораци | Прегледати постигнућа и кључне концепте и наставити пут учења | 15 мин |

**Ток радионице:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Почетак рада са радионицом
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Исходи учења на радионици
По завршетку радионице, учесници ће моћи да:
- **Примењују AI апликације у продукцији**: Користе AZD са услугама Microsoft Foundry
- **Овладају архитектурама са више агената**: Имплементирају координисана решења са AI агентима
- **Примењују најбоље безбедносне праксе**: Конфигуришу потврду идентитета и контролу приступа
- **Оптимизују за скалирање**: Дизајнирају исплативе примене високих перформанси
- **Решавају проблеме са применама**: Самостално решавају уобичајене проблеме

#### 📖 Ресурси за радионицу
- **🎥 Интерактивни водич**: [Материјали за радионицу](workshop/README.md) - Окружење за учење у прегледачу
- **📋 Упутства за сваки модул**:
  - [0. Увод](workshop/docs/instructions/0-Introduction.md) - Преглед и циљеви радионице
  - [1. Избор](workshop/docs/instructions/1-Select-AI-Template.md) - Проналажење и избор AI предложака
  - [2. Валидација](workshop/docs/instructions/2-Validate-AI-Template.md) - Примена и провера предложака
  - [3. Растављање](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Истраживање архитектуре предлошка
  - [4. Конфигурација](workshop/docs/instructions/4-Configure-AI-Template.md) - Овладавање датотеком azure.yaml
  - [5. Прилагођавање](workshop/docs/instructions/5-Customize-AI-Template.md) - Прилагођавање вашем сценарију
  - [6. Уклањање](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Чишћење ресурса
  - [7. Завршетак](workshop/docs/instructions/7-Wrap-up.md) - Преглед и следећи кораци
- **🛠AI лабораторија радионице**: [AI лабораторија радионице](docs/chapter-02-ai-development/ai-workshop-lab.md) - Вежбе усмерене на AI
- **💡 Брзи почетак**: [Водич за подешавање радионице](workshop/README.md#browser-based-guide) - Конфигурација окружења

**Идеално за**: Корпоративне обуке, универзитетске курсеве, самостално учење и интензивне програме за програмере.

---

## 📖 Детаљније: Могућности AZD-а

Поред основних функција, AZD пружа моћне могућности за примене у продукцији:

- **Примене засноване на предлошцима** - Користите унапред припремљене предлошке за уобичајене обрасце апликација
- **Инфраструктура као код** - Управљајте Azure ресурсима помоћу Bicep-а или Terraform-а  
- **Интегрисани радни токови** - Беспрекорно обезбеђивање ресурса, примена и надгледање апликација
- **Прилагођено програмерима** - Оптимизовано за продуктивност и искуство програмера

### **AZD + Microsoft Foundry: идеално за примену AI решења**

**Зашто AZD за AI решења?** AZD решава главне изазове са којима се суочавају AI програмери:

- **Предлошци спремни за AI** - Унапред конфигурисани предлошци за моделе Microsoft Foundry, Azure AI Services и ML радна оптерећења
- **Безбедне AI примене** - Уграђени безбедносни обрасци за AI услуге, API кључеве и крајње тачке модела  
- **AI обрасци за продукцију** - Најбоље праксе за скалабилне и исплативе примене AI апликација
- **AI радни токови од почетка до краја** - Од развоја модела до примене у продукцији, уз одговарајуће надгледање
- **Оптимизација трошкова** - Паметна расподела ресурса и стратегије скалирања за AI радна оптерећења
- **Интеграција са Microsoft Foundry** - Беспрекорно повезивање са каталогом модела и крајњим тачкама Microsoft Foundry

---

## 🎯 Библиотека предложака и примера

### Истакнуто: предлошци Microsoft Foundry
**Почните овде ако примењујете AI апликације!**

> **Напомена:** Ови предлошци приказују различите AI обрасце. Неки су спољни Azure Samples, док су други локалне имплементације.

| Предложак | Поглавље | Сложеност | Услуге | Тип |
|----------|---------|------------|----------|------|
| [**Почните са AI ћаскањем**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Поглавље 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Спољни |
| [**Почните са AI агентима**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Поглавље 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Спољни |
| [**Демонстрација Azure Search + OpenAI**](https://github.com/Azure-Samples/azure-search-openai-demo) | Поглавље 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (подразумевано) + Storage | Спољни |
| [**Брзи почетак за OpenAI Chat App**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Поглавље 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Спољни |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Поглавље 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Спољни |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Поглавље 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Спољни |
| [**Решење за малопродају са више агената**](examples/retail-scenario.md) | Поглавље 5 | ⭐⭐⭐⭐ | Предложена архитектура и оквир инфраструктуре; потребна је имплементација апликације | **Локални нацрт** |

### Истакнуто: потпуни сценарији учења
**Предлошци апликација спремних за продукцију, повезани са поглављима за учење**

| Предложак | Поглавље за учење | Сложеност | Кључна тема учења |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Поглавље 2 | ⭐ | Основни обрасци примене AI решења |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Поглавље 2 | ⭐⭐ | Имплементација RAG-а помоћу Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Поглавље 2 | ⭐⭐ | Ћаскање засновано на агентима и тестови евалуације специфични за пример |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Поглавље 5 | ⭐⭐⭐ | Оквир агената и позивање функција |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Поглавље 8 | ⭐⭐⭐ | Оркестрација AI решења за предузећа |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Поглавље 5 | ⭐⭐⭐⭐ | Архитектура са више агената, са агентима за купце и залихе |

### Учење кроз примере: тип

> **📌 Локални и спољни примери:**  
> **Локални примери** (у овом репозиторијуму) = У README датотеци примера проверите статус имплементације и предуслове
> **Спољни примери** (Azure Samples) = Клонирајте из повезаних репозиторијума

#### Локални примери (Спремно за употребу)
- [**Решење за малопродају са више агената**](examples/retail-scenario.md) - Нацрт архитектуре са ARM оквиром инфраструктуре
  - Предложене улоге агената за купце и залихе
  - Надгледање, евалуација и код апликације морају бити имплементирани и проверени
  - Само обезбеђивање ресурса не ствара функционалну апликацију за малопродају

#### Локални примери — апликације у контејнерима (Поглавља 2–5)
**Свеобухватни примери примене у контејнерима у овом репозиторијуму:**
- [**Примери Container App-а**](examples/container-app/README.md) - Комплетан водич за примену у контејнерима
  - [Једноставан Flask API](../../examples/container-app/simple-flask-api) - Основни REST API са скалирањем на нулу
  - [Архитектура микросервиса](../../examples/container-app/microservices) - Пример са две услуге за учење; додатно је потребно учвршћивање за продукцију
  - Обрасци за брзи почетак, продукцију и напредну примену
  - Смернице за надгледање, безбедност и оптимизацију трошкова

#### Спољни примери — једноставне апликације (Поглавља 1–2)
**Клонирајте ове Azure Samples репозиторијуме да бисте почели:**
- [Једноставна веб-апликација — Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Основни обрасци примене
- [Статична веб-локација — React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Примена статичког садржаја
- [Апликација у контејнеру – Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - примена REST API-ја

#### Спољни примери – интеграција са базом података (Поглавља 3–4)  
- [Апликација са базом података – C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - обрасци повезивања са базом података
- [Функције + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - серверлес ток рада са подацима

#### Спољни примери – напредни обрасци (Поглавља 4–8)
- [Микросервиси у језику Java](https://github.com/Azure-Samples/java-microservices-aca-lab) - архитектуре са више сервиса
- [Послови у Container Apps](https://github.com/Azure-Samples/container-apps-jobs) - обрада у позадини  
- [ML ток рада за предузећа](https://github.com/Azure/mlops-v2) - референтни обрасци за MLOps; није AZD шаблон који се може директно користити

### Колекције спољних шаблона
- [**Званична галерија AZD шаблона**](https://azure.github.io/awesome-azd/) - одабрана колекција званичних шаблона и шаблона заједнице
- [**Шаблони за Azure Developer CLI**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - документација о шаблонима на Microsoft Learn-у
- [**Директоријум примера**](examples/README.md) - локални примери за учење са детаљним објашњењима

---

## 📚 Ресурси за учење и референце

### Брзе референце
- [**Подсетник за команде**](resources/cheat-sheet.md) - основне azd команде организоване по поглављима
- [**Речник појмова**](resources/glossary.md) - терминологија за Azure и azd  
- [**ЧПП**](resources/faq.md) - честа питања организована по поглављима курса
- [**Водич за учење**](resources/study-guide.md) - свеобухватне практичне вежбе

### Практичне радионице
- [**Лабораторија за AI радионицу**](docs/chapter-02-ai-development/ai-workshop-lab.md) - учините да ваша AI решења могу да се примењују помоћу AZD-а (2–3 сата)
- [**Интерактивна радионица**](workshop/README.md) - вежбе са вођењем у 8 модула уз MkDocs и GitHub Codespaces
  - Редослед: Увод → Избор → Провера ваљаности → Разрада → Конфигурисање → Прилагођавање → Уклањање → Завршетак

### Спољни ресурси за учење
- [Документација за Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Калкулатор цена за Azure](https://azure.microsoft.com/pricing/calculator/)
- [Статус услуга Azure](https://status.azure.com/)

### Вештине за AI агенте у вашем уређивачу
- [**Вештине за Microsoft Azure на skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 отворених вештина за агенте које покривају Azure AI, Foundry, примену, дијагностику, оптимизацију трошкова и још много тога. Инсталирајте их у GitHub Copilot, Cursor, Claude Code или било који подржани агент:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Кратки водич за решавање проблема

**Уобичајени проблеми са којима се почетници сусрећу и решења која можете одмах применити:**

<details>
<summary><strong>❌ „azd: команда није пронађена“</strong></summary>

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
<summary><strong>❌ „Није пронађена претплата“ или „Претплата није подешена“</strong></summary>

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
<summary><strong>❌ „InsufficientQuota“ или „Прекорачена квота“</strong></summary>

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
<summary><strong>❌ „azd up“ не успева при делимичном извршавању</strong></summary>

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
<summary><strong>❌ „Потврда идентитета није успела“ или „Токен је истекао“</strong></summary>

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
<summary><strong>❌ „Ресурс већ постоји“ или сукоби у називима</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ Примена шаблона траје предуго</strong></summary>

**Уобичајено време чекања:**
- Једноставна веб-апликација: 5–10 минута
- Апликација са базом података: 10–15 минута
- AI апликације: 15–25 минута (Обезбеђивање OpenAI ресурса је споро)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ „Приступ је одбијен“ или „Забрањено“</strong></summary>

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
<summary><strong>❌ Не можете да пронађете URL примењене апликације</strong></summary>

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

### 📚 Свеобухватни ресурси за решавање проблема

- **Водич за уобичајене проблеме:** [Детаљна решења](docs/chapter-07-troubleshooting/common-issues.md)
- **Проблеми специфични за AI:** [Решавање AI проблема](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Водич за отклањање грешака:** [Отклањање грешака корак по корак](docs/chapter-07-troubleshooting/debugging.md)
- **Потражите помоћ:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Завршетак курса и сертификација

### Праћење напретка
Пратите напредак у учењу кроз свако поглавље:

- [ ] **Поглавље 1**: Основе и брзи почетак ✅
- [ ] **Поглавље 2**: Развој на првом месту са AI-јем ✅  
- [ ] **Поглавље 3**: Конфигурација и потврда идентитета ✅
- [ ] **Поглавље 4**: Инфраструктура као код и примена ✅
- [ ] **Поглавље 5**: AI решења са више агената ✅
- [ ] **Поглавље 6**: Провера ваљаности и планирање пре примене ✅
- [ ] **Поглавље 7**: Решавање проблема и отклањање грешака ✅
- [ ] **Поглавље 8**: Обрасци за продукциона окружења и предузећа ✅

### Провера знања
Након завршетка сваког поглавља, проверите своје знање тако што ћете:
1. **Практична вежба**: Завршити практичну примену из поглавља
2. **Провера знања**: Прегледати одељак ЧПП за своје поглавље
3. **Дискусија у заједници**: Поделити своје искуство на Azure Discord-у
4. **Следеће поглавље**: Прећи на следећи ниво сложености

### Предности завршетка курса
По завршетку свих поглавља имаћете:
- **Продукционо искуство**: Примењене стварне AI апликације у Azure-у
- **Професионалне вештине**: Могућност примене спремна за предузећа  
- **Признање заједнице**: Активно чланство у Azure заједници програмера
- **Напредовање у каријери**: Тражено знање о AZD-у и примени AI решења

---

## 🤝 Заједница и подршка

### Помоћ и подршка
- **Технички проблеми**: [Пријавите грешке и затражите нове функције](https://github.com/microsoft/azd-for-beginners/issues)
- **Питања о учењу**: [Microsoft Azure Discord заједница](https://discord.gg/microsoft-azure) и [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Помоћ за питања специфична за AI**: Придружите се серверу [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Документација**: [Званична документација за Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Увиди заједнице са Microsoft Foundry Discord-а

**Теме о којима заједница разговара:**
- Примене са више сервиса, управљање акредитивима и спремност за продукционо окружење
- Шаблони специфични за AI, водичи за решавање проблема и најбоље праксе

**Придружите се нашој заједници да бисте:**
- Поделили своја искуства са AZD-ом и AI-јем и добили помоћ
- Добили рани приступ пробним верзијама нових AI шаблона
- Допринели најбољим праксама за примену AI решења
- Утицали на будући развој функција за AI и AZD

### Допринос курсу
Позивамо вас да допринесете! Прочитајте наш [Водич за доприносе](CONTRIBUTING.md) за детаље о следећем:
- **Унапређење садржаја**: Побољшајте постојећа поглавља и примере
- **Нови примери**: Додајте сценарије и шаблоне из стварног света  
- **Превођење**: Помозите у одржавању подршке за више језика
- **Пријаве грешака**: Побољшајте тачност и јасноћу
- **Стандарди заједнице**: Придржавајте се смерница наше инклузивне заједнице

---

## 📄 Информације о курсу

### Лиценца
Овај пројекат је лиценциран под лиценцом MIT — погледајте датотеку [LICENSE](../../LICENSE) за детаље.

### Повезани Microsoft ресурси за учење

Наш тим припрема и друге свеобухватне курсеве за учење:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j за почетнике](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js за почетнике](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain за почетнике](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Агенти
[![AZD за почетнике](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI за почетнике](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP за почетнике](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI агенти за почетнике](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Серијал о генеративној AI
[![Генеративна AI за почетнике](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Генеративна AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Генеративна AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Генеративна AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Основе учења
[![Машинско учење за почетнике](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Наука о подацима за почетнике](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI за почетнике](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Сајбер-безбедност за почетнике](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Веб-развој за почетнике](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![Интернет ствари за почетнике](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR развој за почетнике](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Серијал о Copilot-у
[![Copilot за програмирање у пару са AI-јем](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot за C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot авантура](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Навигација курса

**🚀 Спремни сте да почнете са учењем?**

**Почетници**: Почните са [Поглавље 1: Основе и брзи почетак](#-chapter-1-foundation--quick-start)  
**AI програмери**: Пређите на [Поглавље 2: Развој на првом месту са AI-јем](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Искусни програмери**: Почните од [Поглавље 3: Конфигурација и потврда идентитета](#️-chapter-3-configuration--authentication)

**Следећи кораци**: [Почните поглавље 1 – Основе AZD-а](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->