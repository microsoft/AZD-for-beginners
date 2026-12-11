# 1. Selecionar um modelo

> [!TIP]
> **No final deste módulo, será capaz de:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. Uma analogia com a construção

Construir uma aplicação de IA moderna e preparada para empresas _de raiz_ pode ser intimidante. É um pouco como construir a sua nova casa sozinho, tijolo a tijolo. Sim, é possível! Mas não é a forma mais eficaz de obter o resultado final pretendido!

Em vez disso, começamos frequentemente com um _projeto de arquitetura_ existente e trabalhamos com um arquiteto para o personalizar de acordo com os nossos requisitos pessoais. E essa é precisamente a abordagem a adotar ao criar aplicações inteligentes. Primeiro, encontre uma boa arquitetura de conceção adequada ao seu problema. Depois, trabalhe com um arquiteto de soluções para personalizar e desenvolver a solução para o seu cenário específico.

Mas onde podemos encontrar estes projetos de arquitetura? E como encontramos um arquiteto disposto a ensinar-nos a personalizar e implementar estes projetos por conta própria? Neste workshop, respondemos a estas perguntas apresentando-lhe três tecnologias:

1. [Azure Developer CLI](https://aka.ms/azd) - uma ferramenta de código aberto que acelera o percurso do programador, desde o desenvolvimento local (build) até à implementação na nuvem (ship).
1. [Modelos do Microsoft Foundry](https://ai.azure.com/templates) - repositórios normalizados de código aberto que contêm código de exemplo, infraestrutura e ficheiros de configuração para implementar uma arquitetura de solução de IA.
1. [Modo de agente do GitHub Copilot](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) - um agente de programação baseado no conhecimento do Azure, que nos pode orientar na navegação pela base de código e na realização de alterações, utilizando linguagem natural.

Com estas ferramentas, podemos agora _descobrir_ o modelo certo, _implementá-lo_ para validar que funciona e _personalizá-lo_ para se adequar aos nossos cenários específicos. Vamos começar e aprender como funcionam.


---

## 2. Azure Developer CLI

A [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (ou `azd`) é uma ferramenta de linha de comandos de código aberto que pode acelerar a sua jornada do código para a nuvem com um conjunto de comandos intuitivos para programadores, que funcionam de forma consistente no seu IDE (desenvolvimento) e nos ambientes de CI/CD (operações de desenvolvimento).

Com `azd`, o seu percurso de implementação pode ser tão simples como:

- `azd init` - Inicializa um novo projeto de IA a partir de um modelo AZD existente.
- `azd up` - Aprovisiona a infraestrutura e implementa a sua aplicação num único passo.
- `azd monitor` - Obtém monitorização e diagnósticos em tempo real para a aplicação implementada.
- `azd pipeline config` - Configura pipelines de CI/CD para automatizar a implementação no Azure.

**🎯 | EXERCÍCIO**: <br/> Explore agora a ferramenta de linha de comandos `azd` no seu ambiente de workshop atual. Pode ser o GitHub Codespaces, um contentor de desenvolvimento ou um clone local com os pré-requisitos instalados. Comece por escrever este comando para ver o que a ferramenta pode fazer:

```bash title="" linenums="0"
azd help
```

![Fluxo](../../../../../translated_images/pt-PT/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. O modelo AZD

Para que `azd` consiga fazê-lo, tem de conhecer a infraestrutura a aprovisionar, as definições de configuração a aplicar e a aplicação a implementar. É aqui que entram os [modelos AZD](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp).

Os modelos AZD são repositórios de código aberto que combinam código de exemplo com os ficheiros de infraestrutura e configuração necessários para implementar a arquitetura da solução.
Ao utilizar uma abordagem de _Infraestrutura como Código_ (IaC), permitem gerir as definições dos recursos do modelo e as definições de configuração com controlo de versões (tal como o código-fonte da aplicação), criando fluxos de trabalho reutilizáveis e consistentes para os utilizadores desse projeto.

Ao criar ou reutilizar um modelo AZD para o _seu_ cenário, tenha em conta estas perguntas:

1. O que está a criar? → Existe algum modelo com código inicial para esse cenário?
1. Como está arquitetada a sua solução? → Existe algum modelo com os recursos necessários?
1. Como é implementada a sua solução? → Pense em `azd deploy` com hooks de pré e pós-processamento!
1. Como pode otimizá-la ainda mais? → Pense em monitorização integrada e pipelines de automatização!

**🎯 | EXERCÍCIO**: <br/>
Visite a galeria [Awesome AZD](https://azure.github.io/awesome-azd/) e utilize os filtros para explorar os mais de 250 modelos atualmente disponíveis. Veja se consegue encontrar um que corresponda aos requisitos do _seu_ cenário.

![Código](../../../../../translated_images/pt-PT/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. Modelos de aplicações de IA

Para aplicações baseadas em IA, a Microsoft disponibiliza modelos especializados com **Microsoft Foundry** e **Foundry Agents**. Estes modelos aceleram o seu percurso para criar aplicações inteligentes e prontas para produção.

### Modelos do Microsoft Foundry e do Foundry Agents

Selecione abaixo um modelo para implementar. Cada modelo está disponível na [Awesome AZD](https://azure.github.io/awesome-azd/) e pode ser inicializado com um único comando.

| Modelo | Descrição | Comando de implementação |
|----------|-------------|----------------|
| **[Chat de IA com RAG](https://github.com/Azure-Samples/azure-search-openai-demo)** | Aplicação de chat com respostas fundamentadas em pesquisas | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[Começar a utilizar agentes de IA](https://github.com/Azure-Samples/get-started-with-ai-agents)** | Aplicação de chat baseada em agentes; utilizada ao longo deste workshop | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[Começar a utilizar o chat de IA](https://github.com/Azure-Samples/get-started-with-ai-chat)** | Aplicação inicial de chat com IA | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

Estas são alternativas: inicialize **um** modelo num diretório vazio próprio. O `.` final seleciona esse diretório; se o omitir nas versões atuais do AZD, será criado um subdiretório com o nome do modelo. A inicialização transfere um projeto; `azd up` realiza a implementação com custos, depois de rever os pré-requisitos, os recursos, o suporte da região e a quota.

### Início rápido

1. **Explorar modelos**: Visite [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) e filtre por `AI`, `Agents` ou `Microsoft Foundry`
2. **Selecionar o seu modelo**: Escolha um que corresponda ao seu caso de utilização
3. **Inicializar**: Execute o comando `azd init` para o modelo escolhido
4. **Implementar**: Execute `azd up` para aprovisionar e implementar

**🎯 | EXERCÍCIO**: <br/>
Selecione um dos modelos acima com base no seu cenário:

- **Vai continuar este workshop?** → Escolha **Começar a utilizar agentes de IA**
- **Vai criar um chat com respostas fundamentadas em pesquisas?** → Explore separadamente **Chat de IA com RAG**
- **Precisa de outra arquitetura?** → Pesquise na galeria e verifique o repositório real, o estado da implementação e os pré-requisitos

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **Explore mais modelos**
> A [Galeria Awesome AZD](https://azure.github.io/awesome-azd/) contém mais de 250 modelos. Utilize os filtros para encontrar modelos que correspondam aos seus requisitos específicos de linguagem, estrutura de desenvolvimento e serviços do Azure.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->