# 1. Escolha um modelo

> [!TIP]
> **Ao final deste módulo, você será capaz de:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. Uma analogia com construção

Construir _do zero_ um aplicativo moderno de IA pronto para empresas pode ser desafiador. É um pouco como construir sua nova casa sozinho, tijolo por tijolo. Sim, é possível! Mas essa não é a maneira mais eficaz de chegar ao resultado desejado!

Em vez disso, muitas vezes começamos com um _projeto arquitetônico_ existente e trabalhamos com um arquiteto para personalizá-lo de acordo com nossos requisitos. E essa é exatamente a abordagem a ser adotada ao criar aplicativos inteligentes. Primeiro, encontre uma boa arquitetura de design que se encaixe no seu domínio do problema. Depois, trabalhe com um arquiteto de soluções para personalizar e desenvolver a solução para o seu cenário específico.

Mas onde podemos encontrar esses projetos arquitetônicos? E como podemos encontrar um arquiteto disposto a nos ensinar a personalizar e implantar esses projetos por conta própria? Neste workshop, respondemos a essas perguntas apresentando três tecnologias:

1. [Azure Developer CLI](https://aka.ms/azd) - uma ferramenta de código aberto que acelera o caminho do desenvolvedor, do desenvolvimento local (build) à implantação na nuvem (ship).
1. [Microsoft Foundry Templates](https://ai.azure.com/templates) - repositórios padronizados de código aberto que contêm código de exemplo, arquivos de infraestrutura e configuração para implantar uma arquitetura de solução de IA.
1. [GitHub Copilot Agent Mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) - um agente de programação fundamentado no conhecimento do Azure, que pode nos orientar na navegação pela base de código e na realização de alterações usando linguagem natural.

Com essas ferramentas em mãos, agora podemos _descobrir_ o modelo certo, _implantá-lo_ para validar que funciona e _personalizá-lo_ para atender aos nossos cenários específicos. Vamos começar e aprender como elas funcionam.


---

## 2. Azure Developer CLI

A [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (ou `azd`) é uma ferramenta de linha de comando de código aberto que pode acelerar sua jornada do código à nuvem com um conjunto de comandos voltados para desenvolvedores que funcionam de maneira consistente no seu IDE (desenvolvimento) e nos ambientes de CI/CD (DevOps).

Com `azd`, sua jornada de implantação pode ser tão simples quanto:

- `azd init` - Inicializa um novo projeto de IA a partir de um modelo AZD existente.
- `azd up` - Provisiona a infraestrutura e implanta seu aplicativo em uma única etapa.
- `azd monitor` - Obtém monitoramento e diagnóstico em tempo real para seu aplicativo implantado.
- `azd pipeline config` - Configura pipelines de CI/CD para automatizar a implantação no Azure.

**🎯 | EXERCÍCIO**: <br/> Explore agora a ferramenta de linha de comando `azd` no seu ambiente atual do workshop. Pode ser o GitHub Codespaces, um contêiner de desenvolvimento ou um clone local com os pré-requisitos instalados. Comece digitando este comando para ver o que a ferramenta pode fazer:

```bash title="" linenums="0"
azd help
```

![Fluxo](../../../../../translated_images/pt-BR/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. O modelo AZD

Para que `azd` alcance esse objetivo, ele precisa saber qual infraestrutura provisionar, quais definições de configuração aplicar e qual aplicativo implantar. É aí que entram os [modelos AZD](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp).

Os modelos AZD são repositórios de código aberto que combinam código de exemplo com os arquivos de infraestrutura e configuração necessários para implantar a arquitetura da solução.
Ao usar uma abordagem de _Infraestrutura como Código_ (IaC), eles permitem que as definições de recursos e as configurações do modelo sejam controladas por versão (assim como o código-fonte do aplicativo), criando fluxos de trabalho reutilizáveis e consistentes entre os usuários desse projeto.

Ao criar ou reutilizar um modelo AZD para o _seu_ cenário, considere estas perguntas:

1. O que você está criando? → Existe um modelo com código inicial para esse cenário?
1. Como sua solução está arquitetada? → Existe um modelo com os recursos necessários?
1. Como sua solução é implantada? → Pense em `azd deploy` com hooks de pré/pós-processamento!
1. Como você pode otimizá-la ainda mais? → Pense em monitoramento integrado e pipelines de automação!

**🎯 | EXERCÍCIO**: <br/>
Acesse a galeria [Awesome AZD](https://azure.github.io/awesome-azd/) e use os filtros para explorar os mais de 250 modelos disponíveis atualmente. Veja se consegue encontrar um que se alinhe aos requisitos do _seu_ cenário.

![Código](../../../../../translated_images/pt-BR/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. Modelos de aplicativos de IA

Para aplicativos com tecnologia de IA, a Microsoft oferece modelos especializados que apresentam o **Microsoft Foundry** e os **Foundry Agents**. Esses modelos aceleram seu caminho para criar aplicativos inteligentes prontos para produção.

### Modelos do Microsoft Foundry e do Foundry Agents

Selecione um modelo abaixo para implantar. Cada modelo está disponível no [Awesome AZD](https://azure.github.io/awesome-azd/) e pode ser inicializado com um único comando.

| Modelo | Descrição | Comando de implantação |
|----------|-------------|----------------|
| **[Chat de IA com RAG](https://github.com/Azure-Samples/azure-search-openai-demo)** | Aplicativo de chat com pesquisa como base | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[Introdução aos agentes de IA](https://github.com/Azure-Samples/get-started-with-ai-agents)** | Aplicativo de chat com agentes; usado ao longo deste workshop | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[Introdução ao chat de IA](https://github.com/Azure-Samples/get-started-with-ai-chat)** | Aplicativo inicial de chat com IA | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

Estas são alternativas: inicialize **um** modelo em seu próprio diretório vazio. O `.` no final seleciona esse diretório; omiti-lo nas versões atuais do AZD cria um subdiretório com o nome do modelo. A inicialização baixa um projeto; `azd up` realiza a implantação que gera custos, depois que você revisar os pré-requisitos, os recursos, o suporte à região e a cota.

### Início rápido

1. **Explorar modelos**: acesse [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) e filtre por `AI`, `Agents` ou `Microsoft Foundry`
2. **Selecionar seu modelo**: escolha um que corresponda ao seu caso de uso
3. **Inicializar**: execute o comando `azd init` para o modelo escolhido
4. **Implantar**: execute `azd up` para provisionar e implantar

**🎯 | EXERCÍCIO**: <br/>
Selecione um dos modelos acima de acordo com seu cenário:

- **Vai continuar este workshop?** → Escolha **Introdução aos agentes de IA**
- **Criando um chat com pesquisa como base?** → Explore separadamente **Chat de IA com RAG**
- **Precisa de outra arquitetura?** → Pesquise na galeria e verifique o repositório real, o status da implementação e os pré-requisitos

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **Explore mais modelos**
> A [Galeria Awesome AZD](https://azure.github.io/awesome-azd/) contém mais de 250 modelos. Use os filtros para encontrar modelos que correspondam aos seus requisitos específicos de linguagem, framework e serviços do Azure.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->