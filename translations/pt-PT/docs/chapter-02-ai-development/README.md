# Capítulo 2: Desenvolvimento com IA em primeiro lugar

**📚 Curso**: [AZD para principiantes](../../README.md) | **⏱️ Duração**: 4-5 horas, incluindo o workshop | **⭐ Complexidade**: Intermédio

---

## Visão geral

Este capítulo centra-se na implementação de aplicações com IA através do Azure Developer CLI e dos serviços Microsoft Foundry. Desde aplicações simples de chat com IA a agentes inteligentes com ferramentas.

> **Atualização do Foundry para GA (2026-11-09):** O `microsoft.foundry` pacote 1.0 está [disponível de forma geral](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Utilize `azd >= 1.37.0`; as avaliações continuam a exigir uma instalação separada. O [tutorial passo a passo de agentes alojados](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) abrange os testes locais com o Agent Inspector e a implementação remota de código. Esta é uma revisão da documentação, não uma validação de uma implementação em produção; as funcionalidades de pré-visualização opcionais mantêm o seu próprio estado.

> **Evidência de exemplo (2026-12-10):** O [registo de validação do azd 1.40.2](../../examples/VALIDATION.md)
> inclui inferência local por CLI de chat sem palavra-passe. Isso não valida o
> tutorial passo a passo de agentes alojados, as avaliações ou aplicações RAG externas completas de/agentes.

## Objetivos de aprendizagem

Ao concluir este capítulo, irá:
- Implementar aplicações de IA utilizando modelos AZD pré-criados
- Compreender a integração do Microsoft Foundry com o AZD
- Instalar o pacote GA e testar um agente alojado localmente antes de implementar o respetivo código-fonte no Foundry
- Analisar `azure.yaml`os recursos de avaliação e a limpeza de projetos novos ou reutilizados
- Configurar e personalizar agentes de IA com ferramentas
- Implementar aplicações (de geração aumentada por recuperação) RAG

---

## 📚 Lições

| # | Lição | Descrição | Duração |
|---|--------|-------------|------|
| 1 | [Integração com o Microsoft Foundry](microsoft-foundry-integration.md) | Pacote GA, fluxo de trabalho de agente alojado do local para a nuvem e avaliações | 60 min |
| 2 | [Guia de agentes de IA](agents.md) | Implementar agentes inteligentes com ferramentas | 45 min |
| 3 | [Implementação de modelos de IA](ai-model-deployment.md) | Implementar e configurar modelos de IA | 30 min |
| 4 | [Laboratório prático de IA](ai-workshop-lab.md) | Prática: explorar um modelo e planear a sua conversão | 2-3 horas |

---

## 🚀 Início rápido

Escolha uma opção num diretório novo e vazio. O `.` inicializa o diretório atual; caso contrário, o AZD pode criar um subdiretório sem alterar o diretório de trabalho da sua shell.

Para o **fluxo de implementação de código de agentes alojados GA**, comece pelo [tutorial passo a passo](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Requer AZD 1.37.0+, a versão atual do uv, Python 3.13+, permissões do Foundry e quota para modelos. Os modelos de aplicação completos abaixo são alternativas, não pré-requisitos para esse tutorial.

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
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | Agente de IA com ferramentas | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Chat básico com IA | OpenAI + Container Apps |

---

## 💰 Custos

Estes são intervalos indicativos, não cotações nem limites; o tráfego dos modelos, os escalões de computação do Search/a região e as funcionalidades opcionais podem ultrapassá-los. Consulte as orientações de preços atuais do exemplo escolhido antes de aprovisionar recursos.

| Ambiente | Custo mensal estimado |
|-------------|----------------------|
| Desenvolvimento | $80-150 |
| Preparação | $150-300 |
| Produção | $300-3,500+ |

**Limpeza:** Reveja `azd down` antes de confirmar: para um projeto do Foundry criado de novo, elimina o grupo de recursos e tudo o que nele se encontra. Para um projeto do Foundry reutilizado, mantém o projeto e os recursos do agente; siga as [orientações de limpeza do tutorial](microsoft-foundry-integration.md#7-clean-up-deliberately) para remover separadamente os recursos indesejados.

---

## 🔗 Navegação

| Direção | Capítulo |
|-----------|---------|
| **Anterior** | [Capítulo 1: Fundamentos](../chapter-01-foundation/README.md) |
| **Seguinte** | [Capítulo 3: Configuração](../chapter-03-configuration/README.md) |
| **Saltar para** | [Capítulo 8: Padrões de produção](../chapter-08-production/README.md) |

---

## 📖 Recursos relacionados

- [Resolução de problemas de IA](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [Práticas de IA para produção](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->