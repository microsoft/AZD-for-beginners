# AZD para iniciantes: uma jornada de aprendizado estruturada

![AZD para iniciantes](../../translated_images/pt-BR/azdbeginners.5527441dd9f74068.webp) 

[![Observadores do GitHub](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![Forks do GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![Estrelas do GitHub](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Discord do Azure](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Discord do Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Traduções automatizadas (Sempre atualizado)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Árabe](../ar/README.md) | [Bengali](../bn/README.md) | [Búlgaro](../bg/README.md) | [Birmanês (Mianmar)](../my/README.md) | [Chinês (Simplificado)](../zh-CN/README.md) | [Chinês (Tradicional, Hong Kong)](../zh-HK/README.md) | [Chinês (Tradicional, Macau)](../zh-MO/README.md) | [Chinês (Tradicional, Taiwan)](../zh-TW/README.md) | [Croata](../hr/README.md) | [Tcheco](../cs/README.md) | [Dinamarquês](../da/README.md) | [Holandês](../nl/README.md) | [Estoniano](../et/README.md) | [Finlandês](../fi/README.md) | [Francês](../fr/README.md) | [Alemão](../de/README.md) | [Grego](../el/README.md) | [Hebraico](../he/README.md) | [Hindi](../hi/README.md) | [Húngaro](../hu/README.md) | [Indonésio](../id/README.md) | [Italiano](../it/README.md) | [Japonês](../ja/README.md) | [Canarês](../kn/README.md) | [Khmer](../km/README.md) | [Coreano](../ko/README.md) | [Lituano](../lt/README.md) | [Malaio](../ms/README.md) | [Malaiala](../ml/README.md) | [Marata](../mr/README.md) | [Nepalês](../ne/README.md) | [Pidgin nigeriano](../pcm/README.md) | [Norueguês](../no/README.md) | [Persa (Farsi)](../fa/README.md) | [Polonês](../pl/README.md) | [Português (Brasil)](./README.md) | [Português (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romeno](../ro/README.md) | [Russo](../ru/README.md) | [Sérvio (Cirílico)](../sr/README.md) | [Eslovaco](../sk/README.md) | [Esloveno](../sl/README.md) | [Espanhol](../es/README.md) | [Suaíli](../sw/README.md) | [Sueco](../sv/README.md) | [Tagalo (Filipino)](../tl/README.md) | [Tâmil](../ta/README.md) | [Telugu](../te/README.md) | [Tailandês](../th/README.md) | [Turco](../tr/README.md) | [Ucraniano](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamita](../vi/README.md)

> **Prefere clonar localmente??**
>
> Este repositório inclui traduções em mais de 50 idiomas, o que aumenta significativamente o tamanho do download. Para clonar sem as traduções, use o checkout esparso:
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
> Isso fornece tudo o que você precisa para concluir o curso com um download muito mais rápido.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Novidades do azd hoje

> **Referência de validação dos exemplos (2026-12-10):** A versão estável mais recente do núcleo é
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> Esta versão altera a substituição de variáveis de ambiente para preservar aspas, barras invertidas,
> e quebras de linha em parâmetros do Bicep/e do Terraform. Os pipelines existentes devem ser executados novamente
> `azd pipeline config` e revisar as alterações geradas. O novo suporte a
> `azd infra generate` provedores de extensão continua em **versão prévia**.
> Consulte o [registro de validação dos exemplos](examples/VALIDATION.md) para saber o que foi efetivamente
> verificado; uma revisão da versão não comprova uma implantação bem-sucedida na nuvem.

### O que as verificações dos exemplos de dezembro significam para seu aprendizado

Comece pelas [quatro amostras de aplicativos locais](examples/README.md), que têm
evidências de verificação no Azure com data registrada. As chamadas de inventário do varejo e de embeddings
também passaram, mas a implantação completa do varejo em várias regiões continua bloqueada;
seus contêineres são placeholders, não um aplicativo multiagente funcional.

A imagem completa do Bookworm para [contêiner de desenvolvimento](docs/chapter-01-foundation/dev-containers.md)
é compilada. O post-create padrão encontrou falhas de TLS no PyPI público na rede de validação;
um espelho explícito com certificado verificado concluiu a configuração. Entre dez
repositórios externos fixados, 11 das 20 verificações de teste de compilação dos componentes/foram concluídas e nove
continuam bloqueadas. Esses resultados não certificam implantações externas do Azure.
Use o [guia de estudos](resources/study-guide.md) para um roteiro de prática e o
[registro de validação](examples/VALIDATION.md) para consultar as evidências e limitações exatas.

> 📌 **Atualização sobre a disponibilidade geral do Foundry (2026-11-09):** O **`microsoft.foundry` pacote 1.0 está disponível em geral**, conforme anunciado em [5 de novembro de 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Use **`azd >= 1.37.0`** e instale-o com `azd ext install microsoft.foundry`. Siga o [tutorial do agente hospedado](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) para configuração, testes locais e implantação. Esta atualização se baseia em orientações publicadas, não em uma implantação ativa do Azure; a disponibilidade geral do pacote não significa que todos os recursos opcionais, extensões ou SDKs estejam disponíveis em geral.

O Azure Developer CLI oferece suporte a muitos tipos de aplicativos, incluindo aplicativos Web, APIs e agentes de IA, por meio de hosts, modelos e extensões compatíveis.

Veja o que isso significa para você:

- **Um pacote disponível em geral para desenvolvimento com o Foundry.** `microsoft.foundry` instala sete extensões principais, incluindo agentes, projetos e o Agent Inspector. O código do agente e as configurações de implantação permanecem juntos em `azure.yaml`.
- **Teste localmente e depois implante seu código.** Use `azd ai agent init --deploy-mode code`, `azd provision`, e `azd ai agent run` para inspecionar solicitações e respostas locais. Depois, use `azd deploy` para fazer uma compilação remota no Foundry, sem precisar compilar um contêiner localmente.
- **Avalie a qualidade separadamente.** Instale **`azure.ai.evaluations`** para `azd ai eval generate`, `init`, e `run start`; ele não está incluído no pacote. Mantenha os conjuntos de dados e as rubricas revisados junto com seu código. Projetos mais antigos devem seguir o [guia de migração para avaliação e otimização](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Reutilize a configuração em CI/e CD.** Após uma execução bem-sucedida de `azd up`, configure um pipeline com `azd pipeline config`. Instale o pacote no executor e mantenha as configurações de autenticação e ambiente geradas.
- **Noções básicas do dia a dia mais simples.** Versões recentes tornaram `azd init` idempotente (e seguro para executar novamente), fizeram com que `azd auth login` tokens obsoletos fossem removidos automaticamente e adicionaram um simpático `azd tool` aviso de configuração inicial.
- **O fluxo de trabalho principal não mudou.** Seja para implantar um aplicativo de tarefas, um microsserviço ou uma solução de IA multiagente, os comandos são os mesmos.

> **Observação para usuários do Aspire:** A Microsoft agora se refere ao produto simplesmente como **Aspire** (anteriormente “.NET Aspire”). O suporte do azd ao Aspire não mudou — apenas o nome foi atualizado.

Se você já usou o azd, o suporte a IA é uma extensão natural, não uma ferramenta separada nem uma trilha avançada. Se estiver começando do zero, você aprenderá um fluxo de trabalho que funciona para tudo.

---

## 🚀 O que é o Azure Developer CLI (azd)?

**O Azure Developer CLI (azd)** é uma ferramenta de linha de comando fácil de usar para desenvolvedores que simplifica a implantação de aplicativos no Azure. Em vez de criar e conectar manualmente dezenas de recursos do Azure, você pode implantar aplicativos inteiros com um único comando.

### A mágica do `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

O modelo fornece o aplicativo e a configuração da infraestrutura. Uma implantação bem-sucedida ainda exige serviços compatíveis/e modelos, cota e permissões suficientes, entradas corretas e a verificação do aplicativo implantado. `azd up` não torna automaticamente um modelo seguro, em conformidade ou pronto para produção.

---

## ❓ Azure Developer CLI vs. Azure CLI: qual é a diferença?

Esta é a pergunta mais comum entre iniciantes. Aqui está a resposta simples:

| Recurso | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Finalidade** | Gerenciar recursos individuais do Azure | Implantar aplicativos completos |
| **Foco** | Voltado à infraestrutura | Voltado a aplicativos |
| **Exemplo** | `az webapp create --name myapp...` | `azd up` |
| **Curva de aprendizado** | É preciso conhecer os serviços do Azure | Basta conhecer seu aplicativo |
| **Ideal para** | DevOps, infraestrutura | Desenvolvedores, prototipagem |

### Analogia simples

- **O Azure CLI** é como ter todas as ferramentas para construir uma casa — martelos, serras, pregos. Você pode construir qualquer coisa, mas precisa conhecer construção.
- **O Azure Developer CLI** é como contratar um empreiteiro: você descreve o que quer e ele cuida da construção.

### Quando usar cada um

| Cenário | Use este |
|----------|----------|
| “Quero implantar meu aplicativo Web rapidamente” | `azd up` |
| “Preciso criar apenas uma conta de armazenamento” | `az storage account create` |
| “Estou criando um aplicativo completo de IA” | `azd init --template azure-search-openai-demo` |
| “Preciso depurar um recurso específico do Azure” | `az resource show` |
| “Quero implantar no meu ambiente de produção configurado” | Revise as configurações, o acesso, os custos e os requisitos operacionais antes de `azd up --environment production` |

### Eles trabalham juntos!

O AZD e o Azure CLI têm autenticação e configuração separadas. Use `azd auth login` para o AZD e `az login` quando um hook ou comando de diagnóstico exigir explicitamente o Azure CLI. Você pode usar os dois:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Encontre modelos no Awesome AZD

Não comece do zero! **O Awesome AZD** é a coleção da comunidade de modelos prontos para implantação:

| Recurso | Descrição |
|----------|-------------|
| 🔗 [**Galeria do Awesome AZD**](https://azure.github.io/awesome-azd/) | Explore mais de 200 modelos com implantação em um clique |
| 🔗 [**Enviar um modelo**](https://github.com/Azure/awesome-azd/issues) | Contribua com seu próprio modelo para a comunidade |
| 🔗 [**Repositório do GitHub**](https://github.com/Azure/awesome-azd) | Dê uma estrela e explore o código-fonte |

### Modelos populares de IA do Awesome AZD

Escolha um modelo em seu próprio diretório vazio; os comandos abaixo são alternativas. O `.` no final inicializa esse diretório.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Comece em 3 etapas

Antes de começar, verifique se sua máquina está pronta para o modelo que você quer implantar:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Se alguma verificação obrigatória falhar, corrija o problema primeiro e depois continue com o início rápido.

### Etapa 1: Instale o AZD (2 minutos)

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

### Etapa 2: Autentique-se no AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Se não tiver certeza de qual opção precisa, siga o fluxo completo de configuração em [Instalação e configuração](docs/chapter-01-foundation/installation.md#authentication-setup).

### Etapa 3: implante seu primeiro aplicativo

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Esperado: HTTP 200 com `"status": "healthy"`. Uma mensagem de conclusão da implantação
por si só não comprova que o aplicativo funciona. O modelo mais antigo `todo-nodejs-mongo`
está arquivado; use o exemplo local mantido para este início rápido.

### Limpar recursos (Não se esqueça!)

```bash
# Review the resources before confirming their removal
azd down
```

Execute a limpeza no diretório do exemplo selecionado e revise o ambiente exato
e o grupo de recursos antes de confirmar. Verifique a remoção no Azure; uma solicitação
de exclusão não significa que a exclusão foi concluída. Recursos reutilizados do Foundry e implantações ARM de varejo
precisam da própria [revisão de limpeza](examples/README.md#cleanup).
Mantenha credenciais, identificadores privados de conta,/identificadores de recursos e despejos do ambiente
fora de commits, issues e pull requests.

---

## 📚 Como usar este curso

Este curso foi elaborado para **aprendizado progressivo** - comece onde se sentir confortável e avance no seu ritmo:

| Sua experiência | Comece aqui |
|-----------------|------------|
| **Iniciante no Azure** | [Capítulo 1: Fundamentos](#-chapter-1-foundation--quick-start) |
| **Conhece o Azure, mas é novo no AZD** | [Capítulo 1: Fundamentos](#-chapter-1-foundation--quick-start) |
| **Quer implantar aplicativos de IA** | [Capítulo 2: Desenvolvimento com foco em IA](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Quer praticar na prática** | [🎓 Workshop interativo](workshop/README.md) - laboratório guiado de 3 a 4 horas |
| **Precisa de padrões de produção** | [Capítulo 8: Produção e empresas](#-chapter-8-production--enterprise-patterns) |

### Configuração rápida

1. **Faça um fork deste repositório**: [![forks do GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Clone-o**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Precisa de ajuda**: [Comunidade do Azure no Discord](https://discord.com/invite/ByRwuEEgH4)

> **Prefere clonar localmente??**

> Este repositório inclui mais de 50 traduções, o que aumenta significativamente o tamanho do download. Para clonar sem as traduções, use o sparse checkout:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Assim, você terá tudo de que precisa para concluir o curso com um download muito mais rápido.


## Visão geral do curso

Domine a Azure Developer CLI (azd) por meio de capítulos estruturados para um aprendizado progressivo. **Foco especial na implantação de aplicativos de IA com integração ao Microsoft Foundry.**

### Por que este curso é essencial para desenvolvedores modernos

Desenvolvedores que implantam cargas de trabalho de IA geralmente precisam de orientação sobre:
- Arquiteturas complexas de IA com vários serviços
- Práticas recomendadas para implantação de IA em produção  
- Integração e configuração de serviços de IA do Azure
- Otimização de custos para cargas de trabalho de IA
- Solução de problemas específicos de implantações de IA

### Objetivos de aprendizagem

Ao concluir este curso estruturado, você vai:
- **Dominar os fundamentos do AZD**: Conceitos básicos, instalação e configuração
- **Implantar aplicativos de IA**: Usar o AZD com os serviços do Microsoft Foundry
- **Implementar infraestrutura como código**: Gerenciar recursos do Azure com modelos Bicep
- **Solucionar problemas de implantação**: Resolver problemas comuns e depurar falhas
- **Otimizar para produção**: Segurança, escalabilidade, monitoramento e gerenciamento de custos
- **Criar soluções multiagente**: Implantar arquiteturas complexas de IA

## Antes de começar: contas, acesso e premissas

Antes de iniciar o Capítulo 1, confira se os itens a seguir estão prontos. As etapas de instalação mais adiante neste guia pressupõem que esses requisitos básicos já foram atendidos.

- **Uma assinatura do Azure**: Você pode usar uma assinatura existente do trabalho ou sua própria conta, ou criar uma [avaliação gratuita](https://aka.ms/azurefreetrial) para começar.
- **Permissão para criar recursos do Azure**: Para a maioria dos exercícios, você deve ter pelo menos acesso de **Colaborador** na assinatura ou no grupo de recursos de destino. Alguns capítulos também podem pressupor que você pode criar grupos de recursos, identidades gerenciadas e atribuições de RBAC.
- [**Uma conta do GitHub**](https://github.com): ela é útil para fazer fork do repositório, acompanhar suas próprias alterações e usar o GitHub Codespaces no workshop.
- **Pré-requisitos de ambiente de execução dos modelos**: Alguns modelos precisam de ferramentas locais, como Node.js, Python, Java ou Docker. Execute o validador de configuração antes de começar para identificar ferramentas ausentes com antecedência.
- **Familiaridade básica com o terminal**: Você não precisa ser especialista, mas deve se sentir à vontade para executar comandos como `git clone`, `azd auth login`, e `azd up`.

> **Trabalhar com uma assinatura empresarial?**
> Se o ambiente do Azure for gerenciado por um administrador, confirme com antecedência que você pode implantar recursos na assinatura ou no grupo de recursos que pretende usar. Caso contrário, solicite uma assinatura de sandbox ou acesso de Colaborador antes de começar.

> **É novo no Azure??**
> Comece com sua própria avaliação do Azure ou uma assinatura de pagamento conforme o uso em https://aka.ms/azurefreetrial para concluir os exercícios do início ao fim sem esperar por aprovações no nível do locatário.

## 🗺️ Mapa do curso: navegação rápida por capítulo

Cada capítulo tem um README próprio com objetivos de aprendizagem, inícios rápidos e exercícios:

| Capítulo | Tema | Lições | Duração | Complexidade |
|---------|-------|---------|----------|------------|
| **[Cap. 1: Fundamentos](docs/chapter-01-foundation/README.md)** | Primeiros passos | [Fundamentos do AZD](docs/chapter-01-foundation/azd-basics.md) &#124; [Instalação](docs/chapter-01-foundation/installation.md) &#124; [Primeiro projeto](docs/chapter-01-foundation/first-project.md) | 30 a 45 min | ⭐ |
| **[Cap. 2: Desenvolvimento de IA](docs/chapter-02-ai-development/README.md)** | Aplicativos com foco em IA | [Integração com o Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [Agentes de IA](docs/chapter-02-ai-development/agents.md) &#124; [Implantação de modelos](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Workshop](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1 a 2 h | ⭐⭐ |
| **[Cap. 3: Configuração](docs/chapter-03-configuration/README.md)** | Autenticação e segurança | [Configuração](docs/chapter-03-configuration/configuration.md) &#124; [Autenticação e segurança](docs/chapter-03-configuration/authsecurity.md) | 45 a 60 min | ⭐⭐ |
| **[Cap. 4: Infraestrutura](docs/chapter-04-infrastructure/README.md)** | IaC e implantação | [Guia de implantação](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Provisionamento](docs/chapter-04-infrastructure/provisioning.md) | 1 a 1,5 h | ⭐⭐⭐ |
| **[Cap. 5: Multiagentes](docs/chapter-05-multi-agent/README.md)** | Soluções com agentes de IA | [Cenário de varejo](examples/retail-scenario.md) &#124; [Padrões de coordenação](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2 a 3 h | ⭐⭐⭐⭐ |
| **[Cap. 6: Pré-implantação](docs/chapter-06-pre-deployment/README.md)** | Planejamento e validação | [Verificações preliminares](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Planejamento de capacidade](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [Seleção de SKU](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [Application Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 h | ⭐⭐ |
| **[Cap. 7: Solução de problemas](docs/chapter-07-troubleshooting/README.md)** | Depuração e correção | [Problemas comuns](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Depuração](docs/chapter-07-troubleshooting/debugging.md) &#124; [Problemas de IA](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1 a 1,5 h | ⭐⭐ |
| **[Cap. 8: Produção](docs/chapter-08-production/README.md)** | Padrões empresariais | [Práticas de produção](docs/chapter-08-production/production-ai-practices.md) | 2 a 3 h | ⭐⭐⭐⭐ |
| **[🎓 Workshop](workshop/README.md)** | Laboratório prático | [Introdução](workshop/docs/instructions/0-Introduction.md) &#124; [Seleção](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Validação](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Desconstrução](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Configuração](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Personalização](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Remoção de recursos](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Conclusão](workshop/docs/instructions/7-Wrap-up.md) | 3 a 4 h | ⭐⭐ |

**Duração total do curso:** ~10 a 14 horas | **Progressão de habilidades:** Iniciante → pronto para produção

---

## 📚 Capítulos de aprendizagem

*Escolha seu percurso de aprendizagem com base na sua experiência e nos seus objetivos*

### 🚀 Capítulo 1: Fundamentos e início rápido
**Pré-requisitos**: Assinatura do Azure e conhecimentos básicos de linha de comando  
**Duração**: 30 a 45 minutos  
**Complexidade**: ⭐

#### O que você vai aprender
- Entender os fundamentos da Azure Developer CLI
- Instalar o AZD na sua plataforma
- Fazer sua primeira implantação com sucesso

#### Recursos de aprendizagem
- **🎯 Comece aqui**: [O que é a Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Teoria**: [Fundamentos do AZD](docs/chapter-01-foundation/azd-basics.md) - Conceitos e terminologia essenciais
- **⚙️ Configuração**: [Instalação e configuração](docs/chapter-01-foundation/installation.md) - Guias específicos para cada plataforma
- **🛠️ Prática**: [Seu primeiro projeto](docs/chapter-01-foundation/first-project.md) - Tutorial passo a passo
- **📋 Referência rápida**: [Guia rápido de comandos](resources/cheat-sheet.md)

#### Exercícios práticos
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 Resultado do capítulo**: Implantar com sucesso um aplicativo Web simples no Azure usando o AZD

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

**📊 Tempo necessário:** 30 a 45 minutos  
**📈 Nível de habilidade ao final:** Consegue implantar aplicativos básicos de forma independente

---

### 🤖 Capítulo 2: Desenvolvimento com foco em IA (Recomendado para desenvolvedores de IA)
**Pré-requisitos**: Capítulo 1 concluído  
**Duração**: 1 a 2 horas  
**Complexidade**: ⭐⭐

#### O que você vai aprender
- Integração do Microsoft Foundry com o AZD
- Implantação de aplicativos com tecnologia de IA
- Entender as configurações dos serviços de IA

#### Recursos de aprendizagem
- **🎯 Comece aqui**: [Integração com o Microsoft Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 Agentes de IA**: [Guia de agentes de IA](docs/chapter-02-ai-development/agents.md) - Implante agentes inteligentes com o AZD
- **📖 Padrões**: [Implantação de modelos de IA](docs/chapter-02-ai-development/ai-model-deployment.md) - Implante e gerencie modelos de IA
- **🛠️ Workshop**: [Laboratório do workshop de IA](docs/chapter-02-ai-development/ai-workshop-lab.md) - Prepare suas soluções de IA para o AZD
- **🎥 Guia interativo**: [Materiais do workshop](workshop/README.md) - Aprendizagem pelo navegador com MkDocs * Ambiente DevContainer
- **📋 Modelos**: [Modelos do Microsoft Foundry](#featured-microsoft-foundry-templates)
- **📝 Exemplos**: [Exemplos de implantação com AZD](examples/README.md)

#### Exercícios práticos
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Resultado do capítulo**: Implantar e configurar um aplicativo de chat com tecnologia de IA e recursos de RAG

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

**📊 Tempo necessário:** 1 a 2 horas  
**📈 Nível de habilidade ao final:** Consegue implantar aplicativos de aprendizagem com IA e identificar requisitos adicionais para deixá-los prontos para produção
**💰 Atenção aos custos:** Entenda os custos mensais de desenvolvimento, $80-150/mensais $300-3500/e os custos mensais de produção

#### 💰 Considerações de custo para implantações de IA

**Ambiente de desenvolvimento (Estimativa de $80-150/mensais):**
- Modelos do Microsoft Foundry (Pagamento conforme o uso): $0-50/mensais (com base no uso de tokens)
- AI Search (Camada Básica): $75/mensais
- Container Apps (Consumo): $0-20/mensais
- Armazenamento (Standard): $1-5/mensais

**Ambiente de produção (Estimativa de $300-3,500+/mensais):**
- Modelos do Microsoft Foundry (PTU para desempenho consistente): $3,000+/mensais OU pagamento conforme o uso com alto volume
- AI Search (Camada Standard): $250/mensais
- Container Apps (Dedicado): $50-100/mensais
- Application Insights: $5-50/mensais
- Armazenamento (Premium): $10-50/mensais

**💡 Dicas para otimizar custos:**
- Confira os preços de inferência dos modelos e os créditos específicos da conta; o Azure OpenAI não inclui uma franquia gratuita mensal universal de 50.000 tokens
- Execute `azd down` para excluir recursos quando não forem mais necessários, depois de revisar o ambiente selecionado
- Comece com cobrança baseada no consumo e passe para PTU apenas em produção
- Use `azd provision --preview` para inspecionar a infraestrutura planejada e, em seguida, calcule o preço dos recursos resultantes com a Calculadora de Preços do Azure
- Habilite o dimensionamento automático: pague apenas pelo uso real

**Monitoramento de custos:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Capítulo 3: Configuração e autenticação
**Pré-requisitos**: Capítulo 1 concluído  
**Duração**: 45 a 60 minutos  
**Complexidade**: ⭐⭐

#### O que você vai aprender
- Configuração e gerenciamento de ambientes
- Práticas recomendadas de autenticação e segurança
- Nomenclatura e organização de recursos

#### Recursos de aprendizagem
- **📖 Configuração**: [Guia de configuração](docs/chapter-03-configuration/configuration.md) - Configuração do ambiente
- **🔐 Segurança**: [Padrões de autenticação e identidade gerenciada](docs/chapter-03-configuration/authsecurity.md) - Padrões de autenticação
- **📝 Exemplos**: [Exemplo de aplicativo de banco de dados](examples/database-app/README.md) - Exemplos de banco de dados do AZD

#### Exercícios práticos
- Configurar vários ambientes (dev, staging, prod)
- Configurar a autenticação com identidade gerenciada
- Implementar configurações específicas para cada ambiente

**💡 Resultado do capítulo**: Gerencie vários ambientes com autenticação e segurança adequadas

---

### 🏗️ Capítulo 4: Infraestrutura como Código e Implantação
**Pré-requisitos**: Capítulos 1 a 3 concluídos  
**Duração**: 1 a 1,5 hora  
**Complexidade**: ⭐⭐⭐

#### O que você vai aprender
- Padrões avançados de implantação
- Infraestrutura como Código com Bicep
- Estratégias de provisionamento de recursos

#### Recursos de aprendizagem
- **📖 Implantação**: [Guia de implantação](docs/chapter-04-infrastructure/deployment-guide.md) - Fluxos de trabalho completos
- **🏗️ Provisionamento**: [Provisionamento de recursos](docs/chapter-04-infrastructure/provisioning.md) - Gerenciamento de recursos do Azure
- **📝 Exemplos**: [Exemplo de aplicativo de contêiner](../../examples/container-app) - Implantações em contêineres

#### Exercícios práticos
- Criar modelos Bicep personalizados
- Implantar aplicativos com vários serviços
- Implementar estratégias de implantação blue-green

**💡 Resultado do capítulo**: Implante aplicativos complexos com vários serviços usando modelos de infraestrutura personalizados

---

### 🎯 Capítulo 5: Soluções de IA multiagente (Avançado)
**Pré-requisitos**: Capítulos 1 e 2 concluídos  
**Duração**: 2 a 3 horas  
**Complexidade**: ⭐⭐⭐⭐

#### O que você vai aprender
- Padrões de arquitetura multiagente
- Orquestração e coordenação de agentes
- Implantações de IA prontas para produção

#### Recursos de aprendizagem
- **🤖 Design em destaque**: [Solução multiagente para varejo](examples/retail-scenario.md) - Modelo de arquitetura, não um aplicativo completo
- **🛠️ Modelos ARM**: [Pacote de modelos ARM](../../examples/retail-multiagent-arm-template) - Estrutura de infraestrutura; revise os pré-requisitos e os componentes do aplicativo que estão faltando
- **📖 Arquitetura**: [Padrões de coordenação multiagente](docs/chapter-06-pre-deployment/coordination-patterns.md) - Padrões

#### Exercícios práticos
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Resultado do capítulo**: Entenda o design multiagente e identifique o trabalho de implementação, validação e operação necessário além da estrutura de infraestrutura

---

### 🔍 Capítulo 6: Validação e planejamento pré-implantação
**Pré-requisitos**: Capítulo 4 concluído  
**Duração**: 1 hora  
**Complexidade**: ⭐⭐

#### O que você vai aprender
- Planejamento de capacidade e validação de recursos
- Estratégias de seleção de SKU
- Verificações prévias e automação

#### Recursos de aprendizagem
- **📊 Planejamento**: [Planejamento de capacidade](docs/chapter-06-pre-deployment/capacity-planning.md) - Validação de recursos
- **💰 Seleção**: [Seleção de SKU](docs/chapter-06-pre-deployment/sku-selection.md) - Escolhas econômicas
- **✅ Validação**: [Verificações prévias](docs/chapter-06-pre-deployment/preflight-checks.md) - Scripts automatizados

#### Exercícios práticos
- Executar scripts de validação de capacidade
- Otimizar a seleção de SKUs para reduzir custos
- Implementar verificações automatizadas antes da implantação

**💡 Resultado do capítulo**: Valide e otimize as implantações antes da execução

---

### 🚨 Capítulo 7: Solução de problemas e depuração
**Pré-requisitos**: Qualquer capítulo de implantação concluído  
**Duração**: 1 a 1,5 hora  
**Complexidade**: ⭐⭐

#### O que você vai aprender
- Abordagens sistemáticas de depuração
- Problemas comuns e soluções
- Solução de problemas específicos de IA

#### Recursos de aprendizagem
- **🔧 Problemas comuns**: [Problemas comuns](docs/chapter-07-troubleshooting/common-issues.md) - Perguntas frequentes e soluções
- **🕵️ Depuração**: [Guia de depuração](docs/chapter-07-troubleshooting/debugging.md) - Estratégias passo a passo
- **🤖 Problemas de IA**: [Solução de problemas específicos de IA](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Problemas com serviços de IA

#### Exercícios práticos
- Diagnosticar falhas de implantação
- Resolver problemas de autenticação
- Depurar a conectividade dos serviços de IA

**💡 Resultado do capítulo**: Diagnostique e resolva, de forma independente, problemas comuns de implantação

---

### 🏢 Capítulo 8: Padrões de produção e empresariais
**Pré-requisitos**: Capítulos 1 a 4 concluídos  
**Duração**: 2 a 3 horas  
**Complexidade**: ⭐⭐⭐⭐

#### O que você vai aprender
- Estratégias de implantação em produção
- Padrões de segurança empresarial
- Monitoramento e otimização de custos

#### Recursos de aprendizagem
- **🏭 Produção**: [Práticas recomendadas de IA em produção](docs/chapter-08-production/production-ai-practices.md) - Padrões empresariais
- **📝 Exemplos**: [Exemplo de microsserviços](../../examples/microservices) - Arquiteturas complexas
- **📊 Monitoramento**: [Integração do Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - Monitoramento

#### Exercícios práticos
- Implementar padrões de segurança empresarial
- Configurar monitoramento abrangente
- Implantar em produção com governança adequada

**💡 Resultado do capítulo**: Implante aplicativos prontos para empresas com todos os recursos de produção

---

## 🎓 Visão geral do workshop: experiência prática de aprendizagem

> **⚠️ STATUS DO WORKSHOP: desenvolvimento ativo**  
> O material do workshop está sendo desenvolvido e aprimorado. Os módulos principais estão funcionais, mas algumas seções avançadas estão incompletas. Estamos trabalhando ativamente para concluir todo o conteúdo. [Acompanhe o progresso →](workshop/README.md)

### Materiais interativos do workshop
**Aprendizagem prática abrangente com ferramentas baseadas no navegador e exercícios guiados**

Nosso material do workshop oferece uma experiência de aprendizagem estruturada e interativa que complementa o currículo organizado por capítulos acima. O workshop foi desenvolvido tanto para aprendizagem individualizada quanto para sessões conduzidas por instrutores.

#### 🛠️ Recursos do workshop
- **Interface baseada no navegador**: Workshop completo com tecnologia MkDocs, com pesquisa, cópia e opções de tema
- **Integração com GitHub Codespaces**: Configuração do ambiente de desenvolvimento com um clique
- **Trilha de aprendizagem estruturada**: Exercícios guiados em 8 módulos (3 a 4 horas no total)
- **Metodologia progressiva**: Introdução → Seleção → Validação → Desconstrução → Configuração → Personalização → Desmontagem → Encerramento
- **Ambiente DevContainer interativo**: Ferramentas e dependências pré-configuradas

#### 📚 Estrutura dos módulos do workshop
O workshop segue uma **metodologia progressiva de 8 módulos** que leva você da descoberta ao domínio da implantação:

| Módulo | Tópico | O que você fará | Duração |
|--------|-------|----------------|----------|
| **0. Introdução** | Visão geral do workshop | Entenda os objetivos de aprendizagem, os pré-requisitos e a estrutura do workshop | 15 min |
| **1. Seleção** | Descoberta de modelos | Explore os modelos AZD e selecione o modelo de IA adequado ao seu cenário | 20 min |
| **2. Validação** | Implantar e verificar | Implante o modelo com `azd up` e valide se a infraestrutura funciona | 30 min |
| **3. Desconstrução** | Entenda a estrutura | Use o GitHub Copilot para explorar a arquitetura do modelo, os arquivos Bicep e a organização do código | 30 min |
| **4. Configuração** | Análise detalhada do azure.yaml | Domine a `azure.yaml` configuração, os hooks do ciclo de vida e as variáveis de ambiente | 30 min |
| **5. Personalização** | Deixe do seu jeito | Habilite a Pesquisa de IA, o rastreamento e a avaliação, e personalize para o seu cenário | 45 min |
| **6. Desmontagem** | Limpeza | Desprovisione recursos com segurança usando `azd down --purge` | 15 min |
| **7. Encerramento** | Próximas etapas | Revise as realizações e os principais conceitos e continue sua jornada de aprendizagem | 15 min |

**Fluxo do workshop:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Começando a usar o workshop
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Resultados de aprendizagem do workshop
Ao concluir o workshop, os participantes poderão:
- **Implantar aplicativos de IA em produção**: Usar o AZD com os serviços do Microsoft Foundry
- **Dominar arquiteturas multiagente**: Implementar soluções coordenadas com agentes de IA
- **Implementar práticas recomendadas de segurança**: Configurar autenticação e controle de acesso
- **Otimizar para escala**: Projetar implantações econômicas e de alto desempenho
- **Solucionar problemas de implantação**: Resolver problemas comuns de forma independente

#### 📖 Recursos do workshop
- **🎥 Guia interativo**: [Materiais do workshop](workshop/README.md) - Ambiente de aprendizagem baseado no navegador
- **📋 Instruções módulo a módulo**:
  - [0. Introdução](workshop/docs/instructions/0-Introduction.md) - Visão geral e objetivos do workshop
  - [1. Seleção](workshop/docs/instructions/1-Select-AI-Template.md) - Encontrar e selecionar modelos de IA
  - [2. Validação](workshop/docs/instructions/2-Validate-AI-Template.md) - Implantar e verificar modelos
  - [3. Desconstrução](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Explorar a arquitetura do modelo
  - [4. Configuração](workshop/docs/instructions/4-Configure-AI-Template.md) - Dominar o azure.yaml
  - [5. Personalização](workshop/docs/instructions/5-Customize-AI-Template.md) - Personalizar para o seu cenário
  - [6. Desmontagem](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Limpar os recursos
  - [7. Encerramento](workshop/docs/instructions/7-Wrap-up.md) - Revisão e próximas etapas
- **🛠️ Laboratório do workshop de IA**: [Laboratório do workshop de IA](docs/chapter-02-ai-development/ai-workshop-lab.md) - Exercícios com foco em IA
- **💡 Início rápido**: [Guia de configuração do workshop](workshop/README.md#browser-based-guide) - Configuração do ambiente

**Ideal para**: Treinamento corporativo, cursos universitários, aprendizagem individualizada e programas intensivos para desenvolvedores.

---

## 📖 Análise aprofundada: recursos do AZD

Além do básico, o AZD oferece recursos avançados para implantações em produção:

- **Implantações baseadas em modelos** - Use modelos pré-criados para padrões comuns de aplicativos
- **Infraestrutura como Código** - Gerencie recursos do Azure usando Bicep ou Terraform  
- **Fluxos de trabalho integrados** - Provisione, implante e monitore aplicativos com facilidade
- **Fácil para desenvolvedores** - Otimizado para a produtividade e a experiência dos desenvolvedores

### **AZD + Microsoft Foundry: ideal para implantações de IA**

**Por que usar o AZD para soluções de IA?** O AZD aborda os principais desafios enfrentados por desenvolvedores de IA:

- **Modelos prontos para IA** - Modelos pré-configurados para Microsoft Foundry Models, Azure AI Services e cargas de trabalho de ML
- **Implantações seguras de IA** - Padrões de segurança integrados para serviços de IA, chaves de API e endpoints de modelos  
- **Padrões de IA para produção** - Práticas recomendadas para implantações escaláveis e econômicas de aplicativos de IA
- **Fluxos de trabalho de IA de ponta a ponta** - Do desenvolvimento do modelo à implantação em produção, com monitoramento adequado
- **Otimização de custos** - Estratégias inteligentes de alocação e dimensionamento de recursos para cargas de trabalho de IA
- **Integração com o Microsoft Foundry** - Conexão simples ao catálogo de modelos e aos endpoints do Microsoft Foundry

---

## 🎯 Biblioteca de modelos e exemplos

### Em destaque: modelos do Microsoft Foundry
**Comece aqui se estiver implantando aplicativos de IA!**

> **Observação:** Estes modelos demonstram vários padrões de IA. Alguns são do Azure Samples externo; outros são implementações locais.

| Modelo | Capítulo | Complexidade | Serviços | Tipo |
|----------|---------|------------|----------|------|
| [**Comece a usar o chat com IA**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Capítulo 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Externo |
| [**Comece a usar agentes de IA**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Capítulo 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Externo |
| [**Demonstração de Azure Search + OpenAI**](https://github.com/Azure-Samples/azure-search-openai-demo) | Capítulo 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (padrão) + Storage | Externo |
| [**Início rápido do aplicativo de chat OpenAI**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Capítulo 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Externo |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Capítulo 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Externo |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Capítulo 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Externo |
| [**Solução multiagente para varejo**](examples/retail-scenario.md) | Capítulo 5 | ⭐⭐⭐⭐ | Arquitetura proposta e estrutura de infraestrutura; requer implementação do aplicativo | **Projeto de referência local** |

### Em destaque: cenários completos de aprendizagem
**Modelos de aprendizagem associados aos capítulos; verifique o status de cada projeto upstream**

Os repositórios `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, e `contoso-chat` foram **arquivados**
na verificação realizada em 10 de dezembro de 2026. Os links abaixo são referências históricas,
não recomendações de implantação mantidas. Use os
[aplicativos locais](examples/README.md) ou um modelo ativo cujos pré-requisitos
você tenha analisado. Nenhum modelo externo é certificado aqui como pronto para produção.

| Modelo | Capítulo de aprendizagem | Complexidade | Principal aprendizado |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Capítulo 2 | ⭐ | Padrões básicos de implantação de IA |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Capítulo 2 | ⭐⭐ | Implementação de RAG com o Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Capítulo 2 | ⭐⭐ | Chat com agentes e testes de avaliação específicos do exemplo |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Capítulo 5 | ⭐⭐⭐ | Estrutura de agentes e chamadas de função |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Capítulo 8 | ⭐⭐⭐ | Orquestração de IA empresarial |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Capítulo 5 | ⭐⭐⭐⭐ | Arquitetura multiagente com agentes de Clientes e Estoque |

### Aprendizado por tipo de exemplo

> **📌 Exemplos locais vs. externos:**  
> **Exemplos locais** (neste repositório) = Consulte o README do exemplo para verificar o status da implementação e os pré-requisitos
> **Exemplos externos** (Exemplos do Azure) = Clone os repositórios vinculados

#### Exemplos locais (Pronto para usar)
- [**Solução multiagente para o varejo**](examples/retail-scenario.md) - Projeto de arquitetura com estrutura de infraestrutura ARM
  - Funções propostas para os agentes de Clientes e Estoque
  - O monitoramento, a avaliação e o código do aplicativo precisam ser implementados e verificados
  - Apenas provisionar os recursos não cria um aplicativo de varejo funcional

#### Exemplos locais - Aplicativos em contêineres (Capítulos 2 a 5)
**Exemplos abrangentes de implantação em contêineres neste repositório:**
- [**Exemplos de aplicativos em contêineres**](examples/container-app/README.md) - Guia completo para implantações em contêineres
  - [API Flask simples](../../examples/container-app/simple-flask-api) - API REST básica com redução a zero
  - [Arquitetura de microsserviços](../../examples/container-app/microservices) - Exemplo didático com dois serviços; o reforço para produção é um trabalho adicional
  - Padrões de implantação de início rápido, produção e avançados
  - Orientações sobre monitoramento, segurança e otimização de custos

#### Exemplos externos - Aplicativos simples (Capítulos 1 a 2)
**Referências históricas e um exemplo ativo de aplicativo em contêiner (verifique o status antes de usar):**
- [Aplicativo Web simples - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Padrões básicos de implantação
- [Site estático - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Implantação de conteúdo estático
- [Aplicativo em contêiner - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - Implantação de API REST

#### Exemplos externos - Integração com bancos de dados (Capítulos 3 e 4)  
- [Aplicativo de banco de dados - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Padrões de conectividade com bancos de dados
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Fluxo de trabalho de dados sem servidor

#### Exemplos externos - Padrões avançados (Capítulos 4 a 8)
- [Microsserviços Java](https://github.com/Azure-Samples/java-microservices-aca-lab) - Arquiteturas com vários serviços
- [Trabalhos do Container Apps](https://github.com/Azure-Samples/container-apps-jobs) - Processamento em segundo plano  
- [Pipeline de ML empresarial](https://github.com/Azure/mlops-v2) - Padrões de referência de MLOps; não é um modelo AZD pronto para uso

### Coleções externas de modelos
- [**Galeria oficial de modelos do AZD**](https://azure.github.io/awesome-azd/) - Coleção selecionada de modelos oficiais e da comunidade
- [**Modelos do Azure Developer CLI**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Documentação de modelos do Microsoft Learn
- [**Diretório de exemplos**](examples/README.md) - Exemplos didáticos locais com explicações detalhadas

---

## 📚 Recursos de aprendizado e referências

### Referências rápidas
- [**Folha de consulta de comandos**](resources/cheat-sheet.md) - Comandos essenciais do azd organizados por capítulo
- [**Glossário**](resources/glossary.md) - Terminologia do Azure e do azd  
- [**Perguntas frequentes**](resources/faq.md) - Perguntas comuns organizadas por capítulo do curso
- [**Guia de estudos**](resources/study-guide.md) - Exercícios abrangentes para praticar

### Oficinas práticas
- [**Laboratório da oficina de IA**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Torne suas soluções de IA implantáveis com AZD (2 a 3 horas)
- [**Oficina interativa**](workshop/README.md) - Exercícios guiados em 8 módulos com MkDocs e GitHub Codespaces
  - Segue as etapas: Introdução → Seleção → Validação → Desconstrução → Configuração → Personalização → Desativação → Encerramento

### Recursos externos de aprendizado
- [Documentação do Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Centro de Arquitetura do Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Calculadora de preços do Azure](https://azure.microsoft.com/pricing/calculator/)
- [Status do Azure](https://status.azure.com/)

### Habilidades de agente de IA para seu editor
- [**Habilidades do Microsoft Azure no skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 habilidades abertas de agente para Azure AI, Foundry, implantação, diagnóstico, otimização de custos e muito mais. Instale-as no GitHub Copilot, Cursor, Claude Code ou em qualquer agente compatível:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Guia rápido de solução de problemas

**Problemas comuns enfrentados por iniciantes e soluções imediatas:**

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
<summary><strong>❌ "azd up" falha no meio do processo</strong></summary>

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
<summary><strong>❌ A implantação do modelo está demorando demais</strong></summary>

**Tempos de espera normais:**
- Aplicativo Web simples: 5 a 10 minutos
- Aplicativo com banco de dados: 10 a 15 minutos
- Aplicativos de IA: 15 a 25 minutos (O provisionamento do OpenAI é lento)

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
<summary><strong>❌ Não consigo encontrar a URL do aplicativo implantado</strong></summary>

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

### 📚 Recursos completos de solução de problemas

- **Guia de problemas comuns:** [Soluções detalhadas](docs/chapter-07-troubleshooting/common-issues.md)
- **Problemas específicos de IA:** [Solução de problemas de IA](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Guia de depuração:** [Depuração passo a passo](docs/chapter-07-troubleshooting/debugging.md)
- **Obter ajuda:** [Discord do Azure](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Conclusão do curso e certificação

### Acompanhamento do progresso
Acompanhe seu progresso de aprendizado em cada capítulo:

- [ ] **Capítulo 1**: Fundamentos e início rápido ✅
- [ ] **Capítulo 2**: Desenvolvimento com foco em IA ✅  
- [ ] **Capítulo 3**: Configuração e autenticação ✅
- [ ] **Capítulo 4**: Infraestrutura como código e implantação ✅
- [ ] **Capítulo 5**: Soluções de IA multiagente ✅
- [ ] **Capítulo 6**: Validação e planejamento pré-implantação ✅
- [ ] **Capítulo 7**: Solução de problemas e depuração ✅
- [ ] **Capítulo 8**: Padrões de produção e empresariais ✅

### Verificação do aprendizado
Após concluir cada capítulo, verifique seus conhecimentos:
1. **Exercício prático**: Conclua a implantação prática do capítulo
2. **Verificação de conhecimentos**: Revise a seção de perguntas frequentes do capítulo
3. **Discussão na comunidade**: Compartilhe sua experiência no Discord do Azure
4. **Próximo capítulo**: Avance para o próximo nível de complexidade

### Benefícios da conclusão do curso
Ao concluir todos os capítulos, você terá:
- **Experiência em produção**: Aplicativos de IA reais implantados no Azure
- **Habilidades profissionais**: Capacidade de implantação pronta para uso empresarial  
- **Reconhecimento da comunidade**: Participação ativa na comunidade de desenvolvedores do Azure
- **Avanço na carreira**: Conhecimentos de AZD e implantação de IA muito requisitados

---

## 🤝 Comunidade e suporte

### Obter ajuda e suporte
- **Problemas técnicos**: [Relatar bugs e solicitar recursos](https://github.com/microsoft/azd-for-beginners/issues)
- **Dúvidas sobre o aprendizado**: [Comunidade do Microsoft Azure no Discord](https://discord.gg/microsoft-azure) e [![Discord do Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Ajuda específica sobre IA**: Participe do [![Discord do Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Documentação**: [Documentação oficial do Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Informações da comunidade no Discord do Microsoft Foundry

**Tópicos discutidos pela comunidade:**
- Implantações com vários serviços, gerenciamento de credenciais e preparação para produção
- Modelos específicos de IA, guias de solução de problemas e práticas recomendadas

**Participe da nossa comunidade para:**
- Compartilhar suas experiências com AZD + IA e obter ajuda
- Acessar versões de prévia antecipada de novos modelos de IA
- Contribuir para as práticas recomendadas de implantação de IA
- Influenciar o desenvolvimento futuro de recursos de IA + AZD

### Contribuir com o curso
Sua contribuição é bem-vinda! Leia nosso [Guia de contribuição](CONTRIBUTING.md) para saber mais sobre:
- **Melhorias no conteúdo**: Aprimorar capítulos e exemplos existentes
- **Novos exemplos**: Adicionar cenários e modelos do mundo real  
- **Tradução**: Ajudar a manter o suporte a vários idiomas
- **Relatórios de bugs**: Melhorar a precisão e a clareza
- **Padrões da comunidade**: Seguir nossas diretrizes para uma comunidade inclusiva

---

## 📄 Informações do curso

### Licença
Este projeto está licenciado sob a Licença MIT - consulte o arquivo [LICENSE](../../LICENSE) para obter detalhes.

### Recursos de aprendizado relacionados da Microsoft

Nossa equipe produz outros cursos abrangentes de aprendizado:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j para iniciantes](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js para iniciantes](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain para iniciantes](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agentes
[![AZD para iniciantes](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA de borda para iniciantes](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP para iniciantes](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agentes de IA para iniciantes](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Série de IA generativa
[![IA generativa para iniciantes](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA generativa (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![IA generativa (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![IA generativa (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Aprendizado fundamental
[![ML para iniciantes](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Ciência de dados para iniciantes](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![IA para iniciantes](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cibersegurança para iniciantes](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Desenvolvimento Web para iniciantes](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT para iniciantes](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Desenvolvimento de XR para iniciantes](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Série Copilot
[![Copilot para programação em dupla com IA](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot para C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Aventura com Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Navegação do curso

**🚀 Pronto para começar a aprender?**

**Iniciantes**: Comece com [Capítulo 1: Fundamentos e início rápido](#-chapter-1-foundation--quick-start)  
**Desenvolvedores de IA**: Vá para [Desenvolvimento com IA em primeiro lugar](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Desenvolvedores experientes**: Comece por [Capítulo 3: Configuração e autenticação](#️-chapter-3-configuration--authentication)

**Próximas etapas**: [Começar o Capítulo 1 - Noções básicas do AZD](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->