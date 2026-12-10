# 7. Завршни осврт и наредни кораци

> [!TIP]
> **ГЛАВНЕ ПОРУКЕ ЗА ПОНЕТИ СУ**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. Шта сте постигли

Честитамо! На овој радионици сте успешно:

| Модул | Постигнуће |
|:---|:---|
| **Модул 1** | Открили Azure Developer CLI и изабрали AI шаблон |
| **Модул 2** | Применили и проверили потпуно решење са AI агентима |
| **Модул 3** | Разложили шаблон да бисте разумели његову архитектуру |
| **Модул 4** | Истражили `azure.yaml` конфигурацију и куке животног циклуса |
| **Модул 5** | Прилагодили шаблон сопственом сценарију |
| **Модул 6** | Безбедно уклонили инфраструктуру и управљали ресурсима |

---

## 2. Усвојени кључни концепти

### Azure Developer CLI (azd)
- `azd init` - Иницијализовање пројеката из шаблона
- `azd up` - Обезбеђивање ресурса и примена једном командом
- `azd env` - Управљање променљивама окружења
- `azd down` - Безбедно чишћење ресурса

### Структура AZD шаблона
- `azure.yaml` - Куке за конфигурацију и примену
- `infra/` - Инфраструктура као код помоћу Bicep-а
- `src/` - Изворни код апликације
- `scripts/` - Скрипте за аутоматизацију и подешавање

### Могућности Microsoft Foundry-ја
- AI Agent Service за интелигентне асистенте
- File Search и Azure AI Search за проналажење знања
- Уграђено праћење, надгледање и евалуација
- Red teaming за проверу безбедности AI система

---

## 3. Наставите пут учења

### Препоручени следећи кораци

| Путања | Ресурс | Време |
|:---|:---|:---|
| **Завршите курс** | [Наставни програм AZD for Beginners](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | Сопственим темпом |
| **Испробајте други шаблон** | [Microsoft Foundry шаблони](https://ai.azure.com/templates) | 1–2 сата |
| **Детаљније истраживање** | [Документација за Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | У току |
| **Заједница** | [Azure Discord](https://aka.ms/foundry/discord) | Придружите се данас! |

### Предложени шаблони за следеће испробавање

1. **[Започните са AI ћаскањем](https://github.com/Azure-Samples/get-started-with-ai-chat)** - Основно ћаскање са вашим подацима
2. **[Демонстрација Azure Search OpenAI](https://github.com/Azure-Samples/azure-search-openai-demo)** - Напредни RAG обрасци
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - Сценарији за малопродају у предузећима

---

## 4. Изазов радионице

Спремни сте да проверите своје вештине? Испробајте ове изазове:

| Изазов | Опис | Тежина |
|:---|:---|:---|
| **1. Сценарио са више агената** | Примените и прилагодите за другу привредну грану (нпр. здравство, финансије) | ⭐⭐ |
| **2. Прилагођена база знања** | Додајте сопствене датотеке са подацима и направите прилагођени индекс претраге | ⭐⭐⭐ |
| **3. Примена у продукционом окружењу** | Подесите CI/CD помоћу GitHub Actions-а, користећи `azd pipeline config` | ⭐⭐⭐⭐ |

---

## 5. Поделите повратне информације

Ваше повратне информације нам помажу да унапредимо ову радионицу!

- **GitHub Issues**: [Објавите повратне информације](https://github.com/microsoft/azd-for-beginners/issues) - означите са `Workshop`
- **Discord**: Придружите се [Microsoft Foundry Discord-у](https://aka.ms/foundry/discord) - објавите у каналу `#get-help`
- **Доприноси**: Помозите да унапредимо радионицу слањем захтева за повлачење измена!

---

## Хвала вам! 🎉

Хвала вам што сте завршили радионицу AZD for AI Developers. Надамо се да вам је ово искуство пружило вештине и самопоуздање за изградњу и примену AI апликација на Azure-у.

**Наставите да градите и учите и добродошли у заједницу Azure AI програмера!**

---

| | |
|:---|:---|
| **📚 Почетна страница курса** | [AZD For Beginners](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 Документација** | [Azure Developer CLI документација](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ AI шаблони** | [Microsoft Foundry шаблони](https://ai.azure.com/templates) |
| **💬 Заједница** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->