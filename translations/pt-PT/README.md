# AZD para principiantes: um percurso de aprendizagem estruturado

![AZD para principiantes](../../translated_images/pt-PT/azdbeginners.5527441dd9f74068.webp) 

[![Seguidores do GitHub](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![Forks do GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![Estrelas do GitHub](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Discord do Azure](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Discord do Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Traduções automáticas (Sempre atualizado)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Árabe](../ar/README.md) | [Bengali](../bn/README.md) | [Búlgaro](../bg/README.md) | [Birmanês (Myanmar)](../my/README.md) | [Chinês (Simplificado)](../zh-CN/README.md) | [Chinês (Tradicional, Hong Kong)](../zh-HK/README.md) | [Chinês (Tradicional, Macau)](../zh-MO/README.md) | [Chinês (Tradicional, Taiwan)](../zh-TW/README.md) | [Croata](../hr/README.md) | [Checo](../cs/README.md) | [Dinamarquês](../da/README.md) | [Neerlandês](../nl/README.md) | [Estónio](../et/README.md) | [Finlandês](../fi/README.md) | [Francês](../fr/README.md) | [Alemão](../de/README.md) | [Grego](../el/README.md) | [Hebraico](../he/README.md) | [Hindi](../hi/README.md) | [Húngaro](../hu/README.md) | [Indonésio](../id/README.md) | [Italiano](../it/README.md) | [Japonês](../ja/README.md) | [Canarês](../kn/README.md) | [Khmer](../km/README.md) | [Coreano](../ko/README.md) | [Lituano](../lt/README.md) | [Malaio](../ms/README.md) | [Malaiala](../ml/README.md) | [Marata](../mr/README.md) | [Nepalês](../ne/README.md) | [Pidgin nigeriano](../pcm/README.md) | [Norueguês](../no/README.md) | [Persa (Farsi)](../fa/README.md) | [Polaco](../pl/README.md) | [Português (Brasil)](../pt-BR/README.md) | [Português (Portugal)](./README.md) | [Panjabi (Gurmukhi)](../pa/README.md) | [Romeno](../ro/README.md) | [Russo](../ru/README.md) | [Sérvio (Cirílico)](../sr/README.md) | [Eslovaco](../sk/README.md) | [Esloveno](../sl/README.md) | [Espanhol](../es/README.md) | [Suaíli](../sw/README.md) | [Sueco](../sv/README.md) | [Tagalo (Filipino)](../tl/README.md) | [Tâmil](../ta/README.md) | [Telugu](../te/README.md) | [Tailandês](../th/README.md) | [Turco](../tr/README.md) | [Ucraniano](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamita](../vi/README.md)

> **Prefere clonar localmente??**
>
> Este repositório inclui traduções em mais de 50 idiomas, o que aumenta significativamente o tamanho da transferência. Para clonar sem as traduções, utilize o checkout esparso:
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
> Isto dá-lhe tudo o que precisa para concluir o curso, com uma transferência muito mais rápida.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Novidades do azd hoje

> **Referência de validação de exemplos (2026-12-10):** A versão estável mais recente do núcleo é
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> Esta versão altera a substituição de variáveis de ambiente para preservar as aspas, as barras invertidas
> e as novas linhas nos parâmetros de Bicep/e Terraform. Os pipelines existentes devem ser executados novamente
> `azd pipeline config` e as alterações geradas devem ser revistas. O novo suporte para fornecedores de
> `azd infra generate` extensões continua em **pré-visualização**.
> Consulte o [registo de validação dos exemplos](examples/VALIDATION.md) para ver o que foi efetivamente
> verificado; uma revisão da versão não comprova uma implementação bem-sucedida na cloud.

### O que significam para a sua aprendizagem as verificações dos exemplos de dezembro

Comece pelas [quatro aplicações de exemplo locais](examples/README.md), que têm
evidências de validação com suporte do Azure e com data. O inventário de retalho e as chamadas de incorporação
também passaram, mas a implementação completa do retalho em várias regiões continua bloqueada;
os respetivos contentores são marcadores de posição, não uma aplicação multiagente funcional.

A imagem completa do Bookworm para [contentor de desenvolvimento](docs/chapter-01-foundation/dev-containers.md)
é criada com êxito. A execução predefinida após a criação foi afetada por falhas TLS no PyPI público na rede de validação;
um mirror explícito com verificação de certificados concluiu a configuração. Em dez repositórios
externos fixados, 11 das 20 verificações de testes de compilação de componentes/foram concluídas e nove
continuam bloqueadas. Estes resultados não certificam implementações externas do Azure.
Utilize o [guia de estudo](resources/study-guide.md) para seguir um percurso de prática e o
[registo de validação](examples/VALIDATION.md) para consultar as evidências e limitações exatas.

> 📌 **Atualização de disponibilidade geral do Foundry (2026-11-09):** O **`microsoft.foundry` pacote 1.0 está disponível de forma geral**, anunciado em [5 de novembro de 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Utilize **`azd >= 1.37.0`** e instale-o com `azd ext install microsoft.foundry`. Siga o [tutorial do agente alojado](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) para a configuração, os testes locais e a implementação. Esta atualização baseia-se em orientações publicadas, não numa implementação ativa do Azure; a disponibilidade geral do pacote não significa que todas as funcionalidades opcionais, extensões ou SDK estejam disponíveis de forma geral.

O Azure Developer CLI suporta muitos tipos de aplicações, incluindo aplicações Web, APIs e agentes de IA, através de anfitriões, modelos e extensões suportados.

Eis o que isso significa para si:

- **Um pacote GA para desenvolvimento com o Foundry.** `microsoft.foundry` instala sete extensões principais, incluindo agentes, projetos e o Agent Inspector. O código do agente e as definições de implementação mantêm-se juntos em `azure.yaml`.
- **Teste localmente e, em seguida, implemente o seu código.** Utilize `azd ai agent init --deploy-mode code`, `azd provision`, e `azd ai agent run` para inspecionar pedidos e respostas locais. Em seguida, utilize `azd deploy` para uma compilação remota no Foundry, sem compilar um contentor localmente.
- **Avalie a qualidade separadamente.** Instale **`azure.ai.evaluations`** para `azd ai eval generate`, `init`, e `run start`; não está incluído no pacote. Mantenha os conjuntos de dados e as rubricas revistos junto do seu código. Os projetos mais antigos devem seguir o [guia de migração da avaliação e otimização](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Reutilize a configuração em CI/CD.** Após uma `azd up`bem-sucedida, configure um pipeline com `azd pipeline config`. Instale o pacote no executor e mantenha as definições de autenticação e de ambiente geradas.
- **Noções básicas mais simples para o dia a dia.** As versões recentes tornaram `azd init` idempotentes (as operações que é seguro executar novamente), passaram a limpar automaticamente `azd auth login` tokens desatualizados e adicionaram um pedido de configuração inicial `azd tool` intuitivo.
- **O fluxo de trabalho principal não mudou.** Quer esteja a implementar uma aplicação de tarefas, um microsserviço ou uma solução de IA multiagente, os comandos são os mesmos.

> **Nota para utilizadores do Aspire:** A Microsoft refere-se agora ao produto simplesmente como **Aspire** (anteriormente «.NET Aspire»). O suporte do azd para o Aspire não mudou — apenas o nome foi atualizado.

Se já utilizou o azd, o suporte de IA é uma extensão natural, não uma ferramenta separada nem um percurso avançado. Se está a começar agora, aprenderá um único fluxo de trabalho que serve para tudo.

---

## 🚀 O que é o Azure Developer CLI (azd)?

**O Azure Developer CLI (azd)** é uma ferramenta de linha de comandos fácil de utilizar por programadores, que simplifica a implementação de aplicações no Azure. Em vez de criar e ligar manualmente dezenas de recursos do Azure, pode implementar aplicações completas com um único comando.

### A magia do `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

O modelo fornece a aplicação e a configuração da infraestrutura. Para que a implementação seja bem-sucedida, continuam a ser necessários serviços suportados/e modelos, quota e permissões suficientes, entradas corretas e verificação da aplicação implementada. `azd up` não torna automaticamente um modelo seguro, conforme ou pronto para produção.

---

## ❓ Azure Developer CLI vs Azure CLI: qual é a diferença?

Esta é a pergunta mais comum entre principiantes. Eis a resposta simples:

| Funcionalidade | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Objetivo** | Gerir recursos individuais do Azure | Implementar aplicações completas |
| **Perspetiva** | Orientada para a infraestrutura | Orientada para a aplicação |
| **Exemplo** | `az webapp create --name myapp...` | `azd up` |
| **Curva de aprendizagem** | É necessário conhecer os serviços do Azure | Basta conhecer a sua aplicação |
| **Mais adequado para** | DevOps, infraestrutura | Programadores, prototipagem |

### Analogia simples

- **O Azure CLI** é como ter todas as ferramentas para construir uma casa — martelos, serras, pregos. Pode construir qualquer coisa, mas precisa de conhecer construção.
- **O Azure Developer CLI** é como contratar um empreiteiro: explica o que pretende e ele trata da construção.

### Quando utilizar cada um

| Cenário | Utilize |
|----------|----------|
| «Quero implementar rapidamente a minha aplicação Web» | `azd up` |
| «Preciso de criar apenas uma conta de armazenamento» | `az storage account create` |
| «Estou a criar uma aplicação de IA completa» | `azd init --template azure-search-openai-demo` |
| «Preciso de depurar um recurso específico do Azure» | `az resource show` |
| «Quero implementar no meu ambiente de produção configurado» | Reveja a configuração, o acesso, os custos e os controlos operacionais antes de `azd up --environment production` |

### Funcionam em conjunto!

O AZD e o Azure CLI têm autenticação e configuração separadas. Utilize `azd auth login` para o AZD e `az login` quando um hook ou comando de diagnóstico exigir explicitamente o Azure CLI. Pode utilizar ambos:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Encontre modelos no Awesome AZD

Não comece do zero! **O Awesome AZD** é a coleção da comunidade de modelos prontos a implementar:

| Recurso | Descrição |
|----------|-------------|
| 🔗 [**Galeria do Awesome AZD**](https://azure.github.io/awesome-azd/) | Explore mais de 200 modelos com implementação num só clique |
| 🔗 [**Submeter um modelo**](https://github.com/Azure/awesome-azd/issues) | Contribua com o seu próprio modelo para a comunidade |
| 🔗 [**Repositório do GitHub**](https://github.com/Azure/awesome-azd) | Adicione uma estrela e explore o código-fonte |

### Modelos de IA populares do Awesome AZD

Escolha um modelo e coloque-o no seu próprio diretório vazio; os comandos abaixo são alternativas. O `.` no final inicializa esse diretório.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Começar em 3 passos

Antes de começar, certifique-se de que o seu computador está preparado para o modelo que pretende implementar:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Se alguma verificação obrigatória falhar, resolva primeiro o problema e, em seguida, continue com o início rápido.

### Passo 1: instalar o AZD (2 minutos)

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

### Passo 2: autenticar no AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Se não tiver a certeza de qual precisa, siga o fluxo de configuração completo em [Instalação e configuração](docs/chapter-01-foundation/installation.md#authentication-setup).

### Passo 3: implemente a sua primeira aplicação

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Esperado: HTTP 200 com `"status": "healthy"`. Uma mensagem de conclusão da implementação
por si só não prova que a aplicação funciona. O modelo mais antigo `todo-nodejs-mongo`
foi arquivado; utilize o exemplo local mantido para este início rápido.

### Limpar recursos (Não se esqueça!)

```bash
# Review the resources before confirming their removal
azd down
```

Execute a limpeza a partir do diretório do exemplo selecionado e reveja o ambiente
e o grupo de recursos exatos antes de confirmar. Verifique a remoção no Azure; o envio de um pedido de
eliminação não significa que a eliminação esteja concluída. Os recursos Foundry reutilizados e as
implementações ARM de retalho precisam da sua própria [revisão da limpeza](examples/README.md#cleanup).
Mantenha as credenciais, os identificadores privados de recursos da conta/e os despejos do ambiente
fora dos commits, das issues e dos pedidos de pull.

---

## 📚 Como utilizar este curso

Este curso foi concebido para uma **aprendizagem progressiva** — comece onde se sentir à vontade e avance ao seu ritmo:

| A sua experiência | Comece aqui |
|-----------------|------------|
| **Nunca utilizou o Azure** | [Capítulo 1: Fundamentos](#-chapter-1-foundation--quick-start) |
| **Conhece o Azure, mas não o AZD** | [Capítulo 1: Fundamentos](#-chapter-1-foundation--quick-start) |
| **Quer implementar aplicações de IA** | [Capítulo 2: Desenvolvimento centrado na IA](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Quer praticar de forma prática** | [🎓 Workshop interativo](workshop/README.md) — laboratório guiado de 3 a 4 horas |
| **Precisa de padrões de produção** | [Capítulo 8: Produção e empresas](#-chapter-8-production--enterprise-patterns) |

### Configuração rápida

1. **Crie um fork deste repositório**: [![Forks do GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Clone-o**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Obter ajuda**: [Comunidade Azure no Discord](https://discord.com/invite/ByRwuEEgH4)

> **Prefere clonar localmente??**

> Este repositório inclui mais de 50 traduções, o que aumenta significativamente o tamanho da transferência. Para clonar sem as traduções, utilize o sparse checkout:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Isto dá-lhe tudo o que precisa para concluir o curso, com uma transferência muito mais rápida.


## Visão geral do curso

Domine o Azure Developer CLI (azd) através de capítulos estruturados para uma aprendizagem progressiva. **Foco especial na implementação de aplicações de IA com integração do Microsoft Foundry.**

### Porque é que este curso é essencial para os programadores modernos

Os programadores que implementam cargas de trabalho de IA precisam frequentemente de orientação sobre:
- Arquiteturas de IA complexas com vários serviços
- Melhores práticas para a implementação de IA em produção  
- Integração e configuração dos serviços de IA do Azure
- Otimização dos custos das cargas de trabalho de IA
- Resolução de problemas de implementação específicos de IA

### Objetivos de aprendizagem

Ao concluir este curso estruturado, irá:
- **Dominar os fundamentos do AZD**: Conceitos fundamentais, instalação e configuração
- **Implementar aplicações de IA**: Utilizar o AZD com os serviços Microsoft Foundry
- **Implementar infraestrutura como código**: Gerir recursos do Azure com modelos Bicep
- **Resolver problemas de implementação**: Resolver problemas comuns e depurar
- **Otimizar para produção**: Segurança, dimensionamento, monitorização e gestão de custos
- **Criar soluções multiagente**: Implementar arquiteturas de IA complexas

## Antes de começar: contas, acesso e pressupostos

Antes de iniciar o Capítulo 1, certifique-se de que tem os seguintes elementos preparados. As instruções de instalação mais adiante neste guia partem do princípio de que estes requisitos básicos já estão tratados.

- **Uma subscrição do Azure**: Pode utilizar uma subscrição existente do trabalho ou a sua própria conta, ou criar uma [avaliação gratuita](https://aka.ms/azurefreetrial) para começar.
- **Permissão para criar recursos do Azure**: Para a maioria dos exercícios, deverá ter, pelo menos, acesso de **Contribuidor** à subscrição ou ao grupo de recursos de destino. Alguns capítulos podem também pressupor que pode criar grupos de recursos, identidades geridas e atribuições RBAC.
- [**Uma conta GitHub**](https://github.com): é útil para criar um fork do repositório, acompanhar as suas alterações e utilizar o GitHub Codespaces no workshop.
- **Pré-requisitos de execução dos modelos**: Alguns modelos precisam de ferramentas locais, como Node.js, Python, Java ou Docker. Execute o validador de configuração antes de começar para detetar antecipadamente as ferramentas em falta.
- **Familiaridade básica com o terminal**: Não precisa de ser especialista, mas deverá sentir-se à vontade para executar comandos como `git clone`, `azd auth login`, e `azd up`.

> **Trabalhar com uma subscrição empresarial?**
> Se o seu ambiente do Azure for gerido por um administrador, confirme antecipadamente que pode implementar recursos na subscrição ou no grupo de recursos que pretende utilizar. Caso contrário, peça uma subscrição de sandbox ou acesso de Contribuidor antes de começar.

> **É novo no Azure??**
> Comece com a sua própria avaliação do Azure ou com uma subscrição pré-paga em https://aka.ms/azurefreetrial para poder concluir os exercícios de ponta a ponta sem ter de aguardar aprovações ao nível do inquilino.

## 🗺️ Mapa do curso: navegação rápida por capítulo

Cada capítulo tem um README dedicado, com objetivos de aprendizagem, inícios rápidos e exercícios:

| Capítulo | Tema | Lições | Duração | Complexidade |
|---------|-------|---------|----------|------------|
| **[Cap. 1: Fundamentos](docs/chapter-01-foundation/README.md)** | Introdução | [Fundamentos do AZD](docs/chapter-01-foundation/azd-basics.md) &#124; [Instalação](docs/chapter-01-foundation/installation.md) &#124; [Primeiro projeto](docs/chapter-01-foundation/first-project.md) | 30–45 min | ⭐ |
| **[Cap. 2: Desenvolvimento de IA](docs/chapter-02-ai-development/README.md)** | Aplicações centradas na IA | [Integração do Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [Agentes de IA](docs/chapter-02-ai-development/agents.md) &#124; [Implementação de modelos](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Workshop](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1–2 h | ⭐⭐ |
| **[Cap. 3: Configuração](docs/chapter-03-configuration/README.md)** | Autenticação e segurança | [Configuração](docs/chapter-03-configuration/configuration.md) &#124; [Autenticação e segurança](docs/chapter-03-configuration/authsecurity.md) | 45–60 min | ⭐⭐ |
| **[Cap. 4: Infraestrutura](docs/chapter-04-infrastructure/README.md)** | IaC e implementação | [Guia de implementação](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Aprovisionamento](docs/chapter-04-infrastructure/provisioning.md) | 1–1,5 h | ⭐⭐⭐ |
| **[Cap. 5: Multiagente](docs/chapter-05-multi-agent/README.md)** | Soluções com agentes de IA | [Cenário de retalho](examples/retail-scenario.md) &#124; [Padrões de coordenação](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2–3 h | ⭐⭐⭐⭐ |
| **[Cap. 6: Pré-implementação](docs/chapter-06-pre-deployment/README.md)** | Planeamento e validação | [Verificações preliminares](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Planeamento da capacidade](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [Seleção de SKU](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [Application Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 h | ⭐⭐ |
| **[Cap. 7: Resolução de problemas](docs/chapter-07-troubleshooting/README.md)** | Depurar e corrigir | [Problemas comuns](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Depuração](docs/chapter-07-troubleshooting/debugging.md) &#124; [Problemas de IA](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1–1,5 h | ⭐⭐ |
| **[Cap. 8: Produção](docs/chapter-08-production/README.md)** | Padrões empresariais | [Práticas de produção](docs/chapter-08-production/production-ai-practices.md) | 2–3 h | ⭐⭐⭐⭐ |
| **[🎓 Workshop](workshop/README.md)** | Laboratório prático | [Introdução](workshop/docs/instructions/0-Introduction.md) &#124; [Seleção](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Validação](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Desconstrução](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Configuração](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Personalização](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Remoção](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Conclusão](workshop/docs/instructions/7-Wrap-up.md) | 3–4 h | ⭐⭐ |

**Duração total do curso:** ~10–14 horas | **Progressão de competências:** Principiante → Pronto para produção

---

## 📚 Capítulos de aprendizagem

*Selecione o seu percurso de aprendizagem com base na sua experiência e nos seus objetivos*

### 🚀 Capítulo 1: Fundamentos e início rápido
**Pré-requisitos**: Subscrição do Azure e conhecimentos básicos da linha de comandos  
**Duração**: 30–45 minutos  
**Complexidade**: ⭐

#### O que vai aprender
- Compreender os fundamentos do Azure Developer CLI
- Instalar o AZD na sua plataforma
- A sua primeira implementação bem-sucedida

#### Recursos de aprendizagem
- **🎯 Comece aqui**: [O que é o Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Teoria**: [Fundamentos do AZD](docs/chapter-01-foundation/azd-basics.md) — Conceitos e terminologia fundamentais
- **⚙️ Configuração**: [Instalação e configuração](docs/chapter-01-foundation/installation.md) — Guias específicos para cada plataforma
- **🛠️ Exercícios práticos**: [O seu primeiro projeto](docs/chapter-01-foundation/first-project.md) — Tutorial passo a passo
- **📋 Referência rápida**: [Folha de consulta de comandos](resources/cheat-sheet.md)

#### Exercícios práticos
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 Resultado do capítulo**: Implementar com êxito uma aplicação Web simples no Azure utilizando o AZD

**✅ Validação do sucesso:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 Tempo necessário:** 30–45 minutos  
**📈 Nível de competências no final:** Consegue implementar aplicações básicas de forma autónoma

---

### 🤖 Capítulo 2: Desenvolvimento centrado na IA (Recomendado para programadores de IA)
**Pré-requisitos**: Capítulo 1 concluído  
**Duração**: 1–2 horas  
**Complexidade**: ⭐⭐

#### O que vai aprender
- Integração do Microsoft Foundry com o AZD
- Implementar aplicações com tecnologia de IA
- Compreender as configurações dos serviços de IA

#### Recursos de aprendizagem
- **🎯 Comece aqui**: [Integração do Microsoft Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 Agentes de IA**: [Guia de agentes de IA](docs/chapter-02-ai-development/agents.md) — Implementar agentes inteligentes com o AZD
- **📖 Padrões**: [Implementação de modelos de IA](docs/chapter-02-ai-development/ai-model-deployment.md) — Implementar e gerir modelos de IA
- **🛠️ Workshop**: [Laboratório do workshop de IA](docs/chapter-02-ai-development/ai-workshop-lab.md) — Preparar as suas soluções de IA para o AZD
- **🎥 Guia interativo**: [Materiais do workshop](workshop/README.md) — Aprendizagem no browser com MkDocs * Ambiente DevContainer
- **📋 Modelos**: [Modelos do Microsoft Foundry](#featured-microsoft-foundry-templates)
- **📝 Exemplos**: [Exemplos de implementação do AZD](examples/README.md)

#### Exercícios práticos
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Resultado do capítulo**: Implementar e configurar uma aplicação de chat com tecnologia de IA e capacidades RAG

**✅ Validação do sucesso:**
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

**📊 Tempo necessário:** 1–2 horas  
**📈 Nível de competências no final:** Consegue implementar aplicações de aprendizagem com IA e identificar requisitos adicionais para preparação para produção
**💰 Consciência dos custos:** Compreender os custos mensais de desenvolvimento de $80-150/mês $300-3500/e os custos mensais de produção

#### 💰 Considerações de custos para implementações de IA

**Ambiente de desenvolvimento (Estimativa $80-150/mês):**
- Modelos do Microsoft Foundry (Pagamento conforme a utilização): $0-50/mês (com base na utilização de tokens)
- Pesquisa de IA (Escalão Básico): $75/mês
- Container Apps (Consumo): $0-20/mês
- Armazenamento (Standard): $1-5/mês

**Ambiente de produção (Estimativa $300-3,500+/mês):**
- Modelos do Microsoft Foundry (PTU para um desempenho consistente): $3,000+/mês OU pagamento conforme a utilização com volume elevado
- Pesquisa de IA (Escalão Standard): $250/mês
- Container Apps (Dedicado): $50-100/mês
- Application Insights: $5-50/mês
- Armazenamento (Premium): $10-50/mês

**💡 Sugestões para otimizar os custos:**
- Consulte os preços de inferência dos modelos e os créditos específicos da conta; o Azure OpenAI não inclui um plafond mensal gratuito universal de 50 000 tokens
- Execute `azd down` para eliminar os recursos quando já não forem necessários, depois de rever o ambiente selecionado
- Comece com a faturação baseada no consumo e passe para PTU apenas em produção
- Utilize `azd provision --preview` para inspecionar a infraestrutura planeada e, em seguida, calcule o preço dos recursos resultantes com a Calculadora de Preços do Azure
- Ative o dimensionamento automático: pague apenas pela utilização efetiva

**Monitorização dos custos:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Capítulo 3: Configuração e autenticação
**Pré-requisitos**: Capítulo 1 concluído  
**Duração**: 45–60 minutos  
**Complexidade**: ⭐⭐

#### O que vai aprender
- Configuração e gestão de ambientes
- Práticas recomendadas de autenticação e segurança
- Nomenclatura e organização de recursos

#### Recursos de aprendizagem
- **📖 Configuração**: [Guia de configuração](docs/chapter-03-configuration/configuration.md) - Configuração do ambiente
- **🔐 Segurança**: [Padrões de autenticação e identidade gerida](docs/chapter-03-configuration/authsecurity.md) - Padrões de autenticação
- **📝 Exemplos**: [Exemplo de aplicação de base de dados](examples/database-app/README.md) - Exemplos de bases de dados AZD

#### Exercícios práticos
- Configurar vários ambientes (desenvolvimento, preparação, produção)
- Configurar a autenticação com identidade gerida
- Implementar configurações específicas do ambiente

**💡 Resultado do capítulo**: Gerir vários ambientes com autenticação e segurança adequadas

---

### 🏗️ Capítulo 4: Infraestrutura como Código e Implementação
**Pré-requisitos**: Capítulos 1 a 3 concluídos  
**Duração**: 1–1,5 horas  
**Complexidade**: ⭐⭐⭐

#### O que vai aprender
- Padrões avançados de implementação
- Infraestrutura como Código com Bicep
- Estratégias de aprovisionamento de recursos

#### Recursos de aprendizagem
- **📖 Implementação**: [Guia de implementação](docs/chapter-04-infrastructure/deployment-guide.md) - Fluxos de trabalho completos
- **🏗️ Aprovisionamento**: [Aprovisionamento de recursos](docs/chapter-04-infrastructure/provisioning.md) - Gestão de recursos do Azure
- **📝 Exemplos**: [Exemplo de Container App](../../examples/container-app) - Implementações em contentores

#### Exercícios práticos
- Criar modelos Bicep personalizados
- Implementar aplicações com vários serviços
- Implementar estratégias de implementação blue-green

**💡 Resultado do capítulo**: Implementar aplicações complexas com vários serviços, utilizando modelos de infraestrutura personalizados

---

### 🎯 Capítulo 5: Soluções de IA multiagente (Avançado)
**Pré-requisitos**: Capítulos 1 e 2 concluídos  
**Duração**: 2–3 horas  
**Complexidade**: ⭐⭐⭐⭐

#### O que vai aprender
- Padrões de arquitetura multiagente
- Orquestração e coordenação de agentes
- Implementações de IA prontas para produção

#### Recursos de aprendizagem
- **🤖 Conceção em destaque**: [Solução multiagente para o retalho](examples/retail-scenario.md) - Esquema da arquitetura, não uma aplicação completa
- **🛠️ Modelos ARM**: [Pacote de modelos ARM](../../examples/retail-multiagent-arm-template) - Estrutura de infraestrutura; reveja os pré-requisitos e os componentes da aplicação em falta
- **📖 Arquitetura**: [Padrões de coordenação multiagente](docs/chapter-06-pre-deployment/coordination-patterns.md) - Padrões

#### Exercícios práticos
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Resultado do capítulo**: Compreender a conceção multiagente e identificar o trabalho de implementação, validação e operações necessário para além de uma estrutura de infraestrutura

---

### 🔍 Capítulo 6: Validação e planeamento pré-implementação
**Pré-requisitos**: Capítulo 4 concluído  
**Duração**: 1 hora  
**Complexidade**: ⭐⭐

#### O que vai aprender
- Planeamento de capacidade e validação de recursos
- Estratégias de seleção de SKU
- Verificações prévias e automatização

#### Recursos de aprendizagem
- **📊 Planeamento**: [Planeamento de capacidade](docs/chapter-06-pre-deployment/capacity-planning.md) - Validação de recursos
- **💰 Seleção**: [Seleção de SKU](docs/chapter-06-pre-deployment/sku-selection.md) - Opções económicas
- **✅ Validação**: [Verificações prévias](docs/chapter-06-pre-deployment/preflight-checks.md) - Scripts automatizados

#### Exercícios práticos
- Executar scripts de validação de capacidade
- Otimizar a seleção de SKU para reduzir custos
- Implementar verificações automatizadas pré-implementação

**💡 Resultado do capítulo**: Validar e otimizar as implementações antes da execução

---

### 🚨 Capítulo 7: Resolução de problemas e depuração
**Pré-requisitos**: Qualquer capítulo de implementação concluído  
**Duração**: 1–1,5 horas  
**Complexidade**: ⭐⭐

#### O que vai aprender
- Abordagens sistemáticas de depuração
- Problemas comuns e soluções
- Resolução de problemas específicos de IA

#### Recursos de aprendizagem
- **🔧 Problemas comuns**: [Problemas comuns](docs/chapter-07-troubleshooting/common-issues.md) - Perguntas frequentes e soluções
- **🕵️ Depuração**: [Guia de depuração](docs/chapter-07-troubleshooting/debugging.md) - Estratégias passo a passo
- **🤖 Problemas de IA**: [Resolução de problemas específicos de IA](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Problemas dos serviços de IA

#### Exercícios práticos
- Diagnosticar falhas de implementação
- Resolver problemas de autenticação
- Depurar a conectividade dos serviços de IA

**💡 Resultado do capítulo**: Diagnosticar e resolver problemas comuns de implementação de forma autónoma

---

### 🏢 Capítulo 8: Padrões de produção e empresariais
**Pré-requisitos**: Capítulos 1 a 4 concluídos  
**Duração**: 2–3 horas  
**Complexidade**: ⭐⭐⭐⭐

#### O que vai aprender
- Estratégias de implementação em produção
- Padrões de segurança empresarial
- Monitorização e otimização de custos

#### Recursos de aprendizagem
- **🏭 Produção**: [Práticas recomendadas de IA em produção](docs/chapter-08-production/production-ai-practices.md) - Padrões empresariais
- **📝 Exemplos**: [Exemplo de microsserviços](../../examples/microservices) - Arquiteturas complexas
- **📊 Monitorização**: [Integração do Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - Monitorização

#### Exercícios práticos
- Implementar padrões de segurança empresarial
- Configurar uma monitorização abrangente
- Implementar em produção com uma governação adequada

**💡 Resultado do capítulo**: Implementar aplicações preparadas para empresas com todas as capacidades de produção

---

## 🎓 Visão geral do workshop: experiência de aprendizagem prática

> **⚠️ ESTADO DO WORKSHOP: Em desenvolvimento**  
> Os materiais do workshop estão atualmente a ser desenvolvidos e aperfeiçoados. Os módulos principais estão funcionais, mas algumas secções avançadas estão incompletas. Estamos a trabalhar ativamente para concluir todo o conteúdo. [Acompanhar o progresso →](workshop/README.md)

### Materiais interativos do workshop
**Aprendizagem prática abrangente com ferramentas baseadas no browser e exercícios guiados**

Os materiais do nosso workshop proporcionam uma experiência de aprendizagem estruturada e interativa, que complementa o currículo organizado por capítulos acima. O workshop foi concebido tanto para aprendizagem autónoma como para sessões orientadas por formadores.

#### 🛠️ Funcionalidades do workshop
- **Interface baseada no browser**: Workshop completo, com tecnologia MkDocs, funcionalidades de pesquisa, cópia e temas
- **Integração com GitHub Codespaces**: Configuração do ambiente de desenvolvimento com um só clique
- **Percurso de aprendizagem estruturado**: Exercícios guiados em 8 módulos (3–4 horas no total)
- **Metodologia progressiva**: Introdução → Seleção → Validação → Desconstrução → Configuração → Personalização → Remoção → Conclusão
- **Ambiente DevContainer interativo**: Ferramentas e dependências pré-configuradas

#### 📚 Estrutura dos módulos do workshop
O workshop segue uma **metodologia progressiva de 8 módulos** que o leva da descoberta ao domínio da implementação:

| Módulo | Tema | O que vai fazer | Duração |
|--------|-------|----------------|----------|
| **0. Introdução** | Visão geral do workshop | Compreender os objetivos de aprendizagem, os pré-requisitos e a estrutura do workshop | 15 min |
| **1. Seleção** | Descoberta de modelos | Explorar modelos AZD e selecionar o modelo de IA adequado ao seu cenário | 20 min |
| **2. Validação** | Implementação e verificação | Implementar o modelo com `azd up` e validar o funcionamento da infraestrutura | 30 min |
| **3. Desconstrução** | Compreender a estrutura | Utilizar o GitHub Copilot para explorar a arquitetura do modelo, os ficheiros Bicep e a organização do código | 30 min |
| **4. Configuração** | Análise detalhada de azure.yaml | Dominar a `azure.yaml` configuração, os hooks do ciclo de vida e as variáveis de ambiente | 30 min |
| **5. Personalização** | Faça-o à sua medida | Ativar a pesquisa de IA, o rastreio e a avaliação, e personalizar para o seu cenário | 45 min |
| **6. Remoção** | Limpeza | Desaprovisionar recursos em segurança com `azd down --purge` | 15 min |
| **7. Conclusão** | Próximos passos | Rever as concretizações e os conceitos principais, e prosseguir o percurso de aprendizagem | 15 min |

**Fluxo do workshop:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Introdução ao workshop
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Resultados de aprendizagem do workshop
Ao concluir o workshop, os participantes irão:
- **Implementar aplicações de IA em produção**: Utilizar AZD com os serviços Microsoft Foundry
- **Dominar arquiteturas multiagente**: Implementar soluções coordenadas com agentes de IA
- **Implementar práticas recomendadas de segurança**: Configurar a autenticação e o controlo de acesso
- **Otimizar para escala**: Conceber implementações económicas e de elevado desempenho
- **Resolver problemas de implementação**: Resolver problemas comuns de forma autónoma

#### 📖 Recursos do workshop
- **🎥 Guia interativo**: [Materiais do workshop](workshop/README.md) - Ambiente de aprendizagem baseado no browser
- **📋 Instruções módulo a módulo**:
  - [0. Introdução](workshop/docs/instructions/0-Introduction.md) - Visão geral e objetivos do workshop
  - [1. Seleção](workshop/docs/instructions/1-Select-AI-Template.md) - Encontrar e selecionar modelos de IA
  - [2. Validação](workshop/docs/instructions/2-Validate-AI-Template.md) - Implementar e verificar modelos
  - [3. Desconstrução](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Explorar a arquitetura dos modelos
  - [4. Configuração](workshop/docs/instructions/4-Configure-AI-Template.md) - Dominar azure.yaml
  - [5. Personalização](workshop/docs/instructions/5-Customize-AI-Template.md) - Personalizar para o seu cenário
  - [6. Remoção](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Limpar os recursos
  - [7. Conclusão](workshop/docs/instructions/7-Wrap-up.md) - Revisão e próximos passos
- **🛠️ Laboratório do workshop de IA**: [Laboratório do workshop de IA](docs/chapter-02-ai-development/ai-workshop-lab.md) - Exercícios centrados em IA
- **💡 Início rápido**: [Guia de configuração do workshop](workshop/README.md#browser-based-guide) - Configuração do ambiente

**Ideal para**: Formação empresarial, cursos universitários, aprendizagem autónoma e programas intensivos para programadores.

---

## 📖 Análise aprofundada: capacidades do AZD

Para além das funcionalidades básicas, o AZD disponibiliza funcionalidades avançadas para implementações em produção:

- **Implementações baseadas em modelos** - Utilizar modelos pré-criados para padrões de aplicação comuns
- **Infraestrutura como Código** - Gerir recursos do Azure com Bicep ou Terraform  
- **Fluxos de trabalho integrados** - Aprovisionar, implementar e monitorizar aplicações sem interrupções
- **Orientado para programadores** - Otimizado para a produtividade e a experiência dos programadores

### **AZD + Microsoft Foundry: ideal para implementações de IA**

**Porquê utilizar AZD para soluções de IA?** O AZD responde aos principais desafios enfrentados pelos programadores de IA:

- **Modelos preparados para IA** - Modelos pré-configurados para Microsoft Foundry Models, Azure AI Services e cargas de trabalho de ML
- **Implementações de IA seguras** - Padrões de segurança integrados para serviços de IA, chaves de API e pontos finais de modelos  
- **Padrões de IA para produção** - Práticas recomendadas para implementações de aplicações de IA escaláveis e económicas
- **Fluxos de trabalho de IA de ponta a ponta** - Do desenvolvimento do modelo à implementação em produção com a monitorização adequada
- **Otimização de custos** - Estratégias inteligentes de atribuição e dimensionamento de recursos para cargas de trabalho de IA
- **Integração com Microsoft Foundry** - Ligação direta ao catálogo de modelos e aos pontos finais do Microsoft Foundry

---

## 🎯 Biblioteca de modelos e exemplos

### Em destaque: modelos do Microsoft Foundry
**Comece aqui se estiver a implementar aplicações de IA!**

> **Nota:** Estes modelos demonstram vários padrões de IA. Alguns são exemplos externos do Azure Samples; outros são implementações locais.

| Modelo | Capítulo | Complexidade | Serviços | Tipo |
|----------|---------|------------|----------|------|
| [**Começar a utilizar o chat de IA**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Capítulo 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Externo |
| [**Começar a utilizar agentes de IA**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Capítulo 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Externo |
| [**Demonstração de Azure Search + OpenAI**](https://github.com/Azure-Samples/azure-search-openai-demo) | Capítulo 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (predefinido) + Storage | Externo |
| [**Início rápido da aplicação de chat OpenAI**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Capítulo 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Externo |
| [**Agente OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Capítulo 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Externo |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Capítulo 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Externo |
| [**Solução multiagente para o retalho**](examples/retail-scenario.md) | Capítulo 5 | ⭐⭐⭐⭐ | Arquitetura proposta e estrutura de infraestrutura; é necessária a implementação da aplicação | **Esquema local** |

### Em destaque: cenários de aprendizagem completos
**Modelos de aprendizagem associados aos capítulos; verifique o estado de cada projeto de origem**

Os repositórios `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, e `contoso-chat` foram **arquivados**
quando foram verificados, a 10 de dezembro de 2026. As ligações abaixo são referências históricas,
não recomendações de implementação atualizadas. Utilize as
[aplicações locais](examples/README.md) ou um modelo ativo cujos pré-requisitos
tenha revisto. Nenhum modelo externo é aqui certificado como estando pronto para produção.

| Modelo | Capítulo de aprendizagem | Complexidade | Aprendizagem principal |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Capítulo 2 | ⭐ | Padrões básicos de implementação de IA |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Capítulo 2 | ⭐⭐ | Implementação de RAG com o Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Capítulo 2 | ⭐⭐ | Chat com agentes e testes de avaliação específicos do exemplo |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Capítulo 5 | ⭐⭐⭐ | Estrutura de agentes e chamadas de funções |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Capítulo 8 | ⭐⭐⭐ | Orquestração de IA empresarial |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Capítulo 5 | ⭐⭐⭐⭐ | Arquitetura multiagente com agentes de Cliente e Inventário |

### Aprendizagem por tipo de exemplo

> **📌 Exemplos locais vs. externos:**  
> **Exemplos locais** (neste repositório) = Consulte o README do exemplo para conhecer o estado da implementação e os pré-requisitos
> **Exemplos externos** (Exemplos do Azure) = Clone os repositórios associados

#### Exemplos locais (Pronto a utilizar)
- [**Solução de retalho multiagente**](examples/retail-scenario.md) - Modelo de arquitetura com estrutura de infraestrutura ARM
  - Funções propostas para os agentes de Cliente e Inventário
  - O código de monitorização, avaliação e aplicação tem de ser implementado e verificado
  - Apenas aprovisionar recursos não cria uma aplicação de retalho funcional

#### Exemplos locais - Aplicações de contentores (Capítulos 2 a 5)
**Exemplos abrangentes de implementação de contentores neste repositório:**
- [**Exemplos de aplicações de contentores**](examples/container-app/README.md) - Guia completo de implementações em contentores
  - [API Flask simples](../../examples/container-app/simple-flask-api) - API REST básica com redução da escala a zero
  - [Arquitetura de microsserviços](../../examples/container-app/microservices) - Exemplo didático de dois serviços; a preparação para produção requer trabalho adicional
  - Padrões de implementação de início rápido, produção e avançados
  - Orientações sobre monitorização, segurança e otimização de custos

#### Exemplos externos - Aplicações simples (Capítulos 1 a 2)
**Referências históricas e um exemplo ativo de aplicação em contentor (verifique o estado antes de utilizar):**
- [Aplicação Web simples - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Padrões básicos de implementação
- [Site estático - SPA React](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Implementação de conteúdo estático
- [Aplicação de contentores - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - Implementação de API REST

#### Exemplos externos - Integração com bases de dados (Capítulos 3 a 4)  
- [Aplicação de base de dados - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Padrões de conectividade com bases de dados
- [Funções + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Fluxo de trabalho de dados sem servidor

#### Exemplos externos - Padrões avançados (Capítulos 4 a 8)
- [Microsserviços Java](https://github.com/Azure-Samples/java-microservices-aca-lab) - Arquiteturas com vários serviços
- [Tarefas do Container Apps](https://github.com/Azure-Samples/container-apps-jobs) - Processamento em segundo plano  
- [Pipeline de ML empresarial](https://github.com/Azure/mlops-v2) - Padrões de referência de MLOps; não é um modelo AZD pronto a utilizar

### Coleções de modelos externos
- [**Galeria oficial de modelos AZD**](https://azure.github.io/awesome-azd/) - Coleção selecionada de modelos oficiais e da comunidade
- [**Modelos do Azure Developer CLI**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Documentação de modelos do Microsoft Learn
- [**Diretório de exemplos**](examples/README.md) - Exemplos didáticos locais com explicações detalhadas

---

## 📚 Recursos e referências de aprendizagem

### Referências rápidas
- [**Folha de consulta de comandos**](resources/cheat-sheet.md) - Comandos azd essenciais organizados por capítulo
- [**Glossário**](resources/glossary.md) - Terminologia do Azure e do azd  
- [**FAQ**](resources/faq.md) - Perguntas frequentes organizadas por capítulo de aprendizagem
- [**Guia de estudo**](resources/study-guide.md) - Exercícios práticos abrangentes

### Workshops práticos
- [**Laboratório de workshop de IA**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Prepare as suas soluções de IA para implementação com AZD (2 a 3 horas)
- [**Workshop interativo**](workshop/README.md) - Exercícios guiados em 8 módulos com MkDocs e GitHub Codespaces
  - Segue: Introdução → Seleção → Validação → Desconstrução → Configuração → Personalização → Remoção → Conclusão

### Recursos de aprendizagem externos
- [Documentação do Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Centro de Arquitetura do Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Calculadora de preços do Azure](https://azure.microsoft.com/pricing/calculator/)
- [Estado do Azure](https://status.azure.com/)

### Competências de agentes de IA para o seu editor
- [**Competências do Microsoft Azure em skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 competências abertas de agentes para Azure AI, Foundry, implementação, diagnóstico, otimização de custos e muito mais. Instale-as no GitHub Copilot, Cursor, Claude Code ou em qualquer agente compatível:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Guia rápido de resolução de problemas

**Problemas comuns enfrentados por principiantes e soluções imediatas:**

<details>
<summary><strong>❌ "azd: command not found"</strong></summary>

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
<summary><strong>❌ "No subscription found" ou "Subscription not set"</strong></summary>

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
<summary><strong>❌ "InsufficientQuota" ou "Quota exceeded"</strong></summary>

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
<summary><strong>❌ "azd up" falha a meio da execução</strong></summary>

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
<summary><strong>❌ "Authentication failed" ou "Token expired"</strong></summary>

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
<summary><strong>❌ "Resource already exists" ou conflitos de nomes</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ A implementação do modelo está a demorar demasiado</strong></summary>

**Tempos de espera normais:**
- Aplicação Web simples: 5 a 10 minutos
- Aplicação com base de dados: 10 a 15 minutos
- Aplicações de IA: 15 a 25 minutos (O aprovisionamento do OpenAI é lento)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ "Permission denied" ou "Forbidden"</strong></summary>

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
<summary><strong>❌ Não consegue encontrar o URL da aplicação implementada</strong></summary>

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

### 📚 Recursos completos de resolução de problemas

- **Guia de problemas comuns:** [Soluções detalhadas](docs/chapter-07-troubleshooting/common-issues.md)
- **Problemas específicos de IA:** [Resolução de problemas de IA](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Guia de depuração:** [Depuração passo a passo](docs/chapter-07-troubleshooting/debugging.md)
- **Obter ajuda:** [Discord do Azure](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Conclusão do curso e certificação

### Acompanhamento do progresso
Acompanhe o seu progresso de aprendizagem em cada capítulo:

- [ ] **Capítulo 1**: Fundamentos e início rápido ✅
- [ ] **Capítulo 2**: Desenvolvimento com prioridade à IA ✅  
- [ ] **Capítulo 3**: Configuração e autenticação ✅
- [ ] **Capítulo 4**: Infraestrutura como código e implementação ✅
- [ ] **Capítulo 5**: Soluções de IA multiagente ✅
- [ ] **Capítulo 6**: Validação e planeamento antes da implementação ✅
- [ ] **Capítulo 7**: Resolução de problemas e depuração ✅
- [ ] **Capítulo 8**: Padrões de produção e empresariais ✅

### Verificação da aprendizagem
Depois de concluir cada capítulo, verifique os seus conhecimentos:
1. **Exercício prático**: Conclua a implementação prática do capítulo
2. **Verificação de conhecimentos**: Consulte a secção de FAQ do capítulo
3. **Discussão na comunidade**: Partilhe a sua experiência no Discord do Azure
4. **Capítulo seguinte**: Avance para o nível seguinte de complexidade

### Vantagens de concluir o curso
Ao concluir todos os capítulos, terá:
- **Experiência de produção**: Implementado aplicações de IA reais no Azure
- **Competências profissionais**: Capacidade de implementação preparada para ambientes empresariais  
- **Reconhecimento da comunidade**: Membro ativo da comunidade de programadores do Azure
- **Progressão na carreira**: Conhecimentos de implementação de AZD e IA muito procurados

---

## 🤝 Comunidade e suporte

### Obter ajuda e suporte
- **Problemas técnicos**: [Comunique erros e solicite funcionalidades](https://github.com/microsoft/azd-for-beginners/issues)
- **Dúvidas de aprendizagem**: [Comunidade do Microsoft Azure no Discord](https://discord.gg/microsoft-azure) e [![Discord do Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Ajuda específica de IA**: Junte-se ao [![Discord do Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Documentação**: [Documentação oficial do Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Perspetivas da comunidade no Discord do Microsoft Foundry

**Tópicos discutidos pela comunidade:**
- Implementações com vários serviços, gestão de credenciais e preparação para produção
- Modelos específicos de IA, guias de resolução de problemas e boas práticas

**Junte-se à nossa comunidade para:**
- Partilhar as suas experiências com AZD + IA e obter ajuda
- Aceder a pré-visualizações antecipadas de novos modelos de IA
- Contribuir para as boas práticas de implementação de IA
- Influenciar o desenvolvimento futuro de funcionalidades de IA + AZD

### Contribuir para o curso
As contribuições são bem-vindas! Leia o nosso [Guia de contribuição](CONTRIBUTING.md) para obter informações sobre:
- **Melhorias de conteúdo**: Melhorar os capítulos e exemplos existentes
- **Novos exemplos**: Adicionar cenários e modelos do mundo real  
- **Tradução**: Ajudar a manter o suporte multilingue
- **Relatórios de erros**: Melhorar a precisão e a clareza
- **Normas da comunidade**: Seguir as nossas diretrizes para uma comunidade inclusiva

---

## 📄 Informações sobre o curso

### Licença
Este projeto está licenciado ao abrigo da Licença MIT - consulte o ficheiro [LICENSE](../../LICENSE) para obter mais informações.

### Recursos de aprendizagem relacionados da Microsoft

A nossa equipa disponibiliza outros cursos de aprendizagem abrangentes:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j para principiantes](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js para principiantes](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain para principiantes](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agentes
[![AZD para principiantes](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA de Edge para principiantes](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP para principiantes](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agentes de IA para principiantes](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Série de IA generativa
[![IA generativa para principiantes](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA generativa (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![IA generativa (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![IA generativa (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Aprendizagem fundamental
[![ML para principiantes](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Ciência de dados para principiantes](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![IA para principiantes](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cibersegurança para principiantes](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Desenvolvimento Web para principiantes](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT para principiantes](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Desenvolvimento XR para principiantes](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Série Copilot
[![Copilot para programação assistida por IA](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot para C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Aventura Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Navegação do curso

**🚀 Pronto para começar a aprender?**

**Iniciantes**: Comece por [Capítulo 1: Fundamentos e início rápido](#-chapter-1-foundation--quick-start)  
**Programadores de IA**: Salte para [Capítulo 2: Desenvolvimento com IA em primeiro lugar](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Programadores experientes**: Comece por [Capítulo 3: Configuração e autenticação](#️-chapter-3-configuration--authentication)

**Próximos passos**: [Comece o Capítulo 1 - Noções básicas de AZD](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->