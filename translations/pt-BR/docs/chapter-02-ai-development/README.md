# Capítulo 2: Desenvolvimento com IA em primeiro lugar

**📚 Curso**: [AZD para iniciantes](../../README.md) | **⏱Duração**: 4-5 horas, incluindo o workshop | **⭐ Complexidade**: Intermediário

---

## Visão geral

Este capítulo se concentra na implantação de aplicativos com tecnologia de IA usando a Azure Developer CLI e os serviços do Microsoft Foundry. De aplicativos simples de chat com IA a agentes inteligentes com ferramentas.

> **Atualização de disponibilidade geral do Foundry (2026-11-09):** O `microsoft.foundry` pacote 1.0 está [geralmente disponível](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Use `azd >= 1.37.0`; as avaliações continuam sendo uma instalação separada. O [passo a passo do agente hospedado](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) aborda testes locais com o Agent Inspector e a implantação remota do código. Esta é uma revisão da documentação, não uma validação de implantação ao vivo; os recursos opcionais em versão prévia mantêm seu próprio status.

> **Evidência de exemplo (2026-12-10):** O [registro de validação do azd 1.40.2](../../examples/VALIDATION.md)
> inclui inferência local da CLI de chat sem senha. Isso não valida o
> passo a passo do agente hospedado, as avaliações ou os aplicativos completos de RAG externo/agentes.

## Objetivos de aprendizagem

Ao concluir este capítulo, você será capaz de:
- Implantar aplicativos de IA usando modelos predefinidos do AZD
- Entender a integração do Microsoft Foundry com o AZD
- Instalar o pacote GA e testar um agente hospedado localmente antes de implantar seu código-fonte no Foundry
- Revisar `azure.yaml`, os recursos de avaliação e a limpeza de projetos novos versus reutilizados
- Configurar e personalizar agentes de IA com ferramentas
- Implantar RAG (Geração Aumentada por Recuperação) aplicativos

---

## 📚 Aulas

| # | Aula | Descrição | Tempo |
|---|--------|-------------|------|
| 1 | [Integração do Microsoft Foundry](microsoft-foundry-integration.md) | Pacote GA, fluxo de trabalho do agente hospedado do local à nuvem e avaliações | 60 min |
| 2 | [Guia de agentes de IA](agents.md) | Implantar agentes inteligentes com ferramentas | 45 min |
| 3 | [Implantação de modelos de IA](ai-model-deployment.md) | Implantar e configurar modelos de IA | 30 min |
| 4 | [Laboratório prático de IA](ai-workshop-lab.md) | Prática: explorar um modelo e planejar sua conversão | 2-3 horas |

---

## 🚀 Início rápido

Escolha uma opção em um novo diretório vazio. O caractere `.` no final inicializa o diretório atual; caso contrário, o AZD pode criar um subdiretório sem alterar o diretório de trabalho do shell.

Para o **caminho de implantação de código do agente hospedado GA**, comece com o [guia passo a passo](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Ele requer AZD 1.37.0+, a versão atual do uv, Python 3.13+, permissões do Foundry e cota de modelo. Os modelos completos de aplicativo abaixo são alternativas, não pré-requisitos para esse guia.

```bash
# Option 1: RAG Chat Application
azd init --template azure-search-openai-demo .
azd up

# Option 2: AI Agents
azd init --template get-started-with-ai-agents .
azd up

# Option 3: Quick Chat App
azd init --template openai-chat-app-quickstart .
azd up
```

---

## 🤖 Modelos de IA em destaque

| Modelo | Descrição | Serviços |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | Chat RAG com citações | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | Agente de IA com ferramentas | Serviço de Agente de IA |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Chat básico de IA | OpenAI + Container Apps |

---

## 💰 Atenção aos custos

Estas são faixas ilustrativas, não cotações nem limites; o tráfego de modelos, os SKUs de computação do Search,/a região e os recursos opcionais podem ultrapassá-las. Consulte as orientações de preços atuais do exemplo escolhido antes de provisionar.

| Ambiente | Custo mensal estimado |
|-------------|----------------------|
| Desenvolvimento | $80-150 |
| Preparação | $150-300 |
| Produção | $300-3,500+ |

**Limpeza:** Revise `azd down` antes de confirmar: para um projeto do Foundry recém-criado, isso exclui o grupo de recursos e tudo o que há nele. Para um projeto do Foundry reutilizado, mantém o projeto e os recursos do agente no lugar; siga as orientações de limpeza do [guia passo a passo](microsoft-foundry-integration.md#7-clean-up-deliberately) para remover separadamente os recursos indesejados.

---

## 🔗 Navegação

| Direção | Capítulo |
|-----------|---------|
| **Anterior** | [Capítulo 1: Fundamentos](../chapter-01-foundation/README.md) |
| **Próximo** | [Capítulo 3: Configuração](../chapter-03-configuration/README.md) |
| **Ir para** | [Capítulo 8: Padrões de produção](../chapter-08-production/README.md) |

---

## 📖 Recursos relacionados

- [Solução de problemas de IA](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [Práticas de IA para produção](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->