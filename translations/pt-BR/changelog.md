# Changelog - AZD para iniciantes

## Introdução

Este changelog documenta todas as mudanças, atualizações e melhorias relevantes no repositório AZD para iniciantes. Seguimos os princípios de versionamento semântico e mantemos este registro para ajudar os usuários a entender o que mudou entre as versões.

## Objetivos de aprendizagem

Ao consultar este changelog, você poderá:
- Ficar por dentro dos novos recursos e conteúdos adicionados
- Entender as melhorias feitas na documentação existente
- Acompanhar correções de bugs e ajustes para garantir a precisão
- Acompanhar a evolução dos materiais de aprendizagem ao longo do tempo

## Resultados de aprendizagem

Depois de consultar as entradas do changelog, você poderá:
- Identificar novos conteúdos e recursos disponíveis para aprendizagem
- Entender quais seções foram atualizadas ou aprimoradas
- Planejar seu percurso de aprendizagem com base nos materiais mais atuais
- Contribuir com comentários e sugestões para melhorias futuras

## Histórico de versões

### [Unreleased] - 2026-12-10

#### Modernização e verificação da amostra
- Versão do azd registrada **1.40.2**, as dependências atuais dos aplicativos locais e a diferença entre a versão atual do núcleo e a versão mínima do pacote do Foundry.
- Modernizados os quatro aplicativos locais e verificado o comportamento documentado deles com o Azure: CRUD em Flask, solicitações de produto do gateway/e telemetria correlacionada, persistência SQL com a identidade gerenciada correta e chat sem senha com histórico de conversas.
- Corrigidos o modelo de varejo/e a versão/padrões de SKU, além de adicionar um verificador sintético de inferência baseado no Entra com proteções para respostas concluídas, correspondência exata de respostas, formato de embeddings, redirecionamentos e erros privados. Onze regressões de varejo são executadas sem credenciais do Azure no CI da documentação.
- Criada a imagem completa de recursos do contêiner de desenvolvimento Bookworm e corrigidos problemas de recursos do Docker, instalação opcional de pacotes Node e empacotamento da CLI do Azure.
- Fixados dez repositórios externos e documentados os resultados dos 20 componentes: quatro imagens, duas compilações da API C# e cinco verificações de compilação de módulos Java/concluídas; nove unidades continuam bloqueadas.

#### Documentação e percurso de aprendizagem
- Vinculado o [registro de validação da amostra](examples/VALIDATION.md) a partir dos pontos de entrada do curso e dos capítulos, mantendo as análises históricas dos capítulos separadas das novas verificações executadas nas amostras.
- Atualizados o [guia de estudo](resources/study-guide.md) e os guias rápidos para iniciantes para usar a amostra mantida em Flask em vez dos modelos arquivados de lista de tarefas.
- Diferenciados os aplicativos locais executáveis, os espaços reservados de varejo, as compilações de código-fonte externo, a inferência de modelos e o trabalho de preparação para produção.
- Documentados cinco planos distintos de implantação externa, entradas exclusivamente sintéticas, autenticação sem senha e responsabilidade explícita pela limpeza.

#### Limitações e privacidade
- O provisionamento completo de varejo em várias regiões continua bloqueado pela capacidade do serviço e por uma restrição de provisionamento do lado do serviço. A inferência de embeddings do inventário, quando bem-sucedida/não certifica o aplicativo de varejo completo.
- A etapa padrão pós-criação do contêiner de desenvolvimento encontrou falhas TLS no PyPI público; o caminho explícito de espelho com certificado verificado foi aprovado. O runtime privilegiado do Docker-in-Docker e a inicialização interativa no Codespaces não foram testados.
- As verificações de compilação externa usaram código-fonte público limpo, com transportes alternativos de pacotes públicos identificados explicitamente; não foram usadas implantações em nuvem externas, dados privados, chaves de API armazenadas ou senhas.
- Os registros públicos omitem identificadores privados de contas e recursos/valores de endpoint, despejos de ambiente, tokens, saídas de modelos e vetores. As referências arquivadas e as entradas antigas do changelog continuam sendo registros históricos, não recomendações atuais de implantação.
- A limpeza de varejo aprovada separadamente foi concluída, com a ausência do grupo de recursos verificada explicitamente. O grupo dedicado do Foundry para chat continua presente e retido; os grupos temporários originais e o grupo alternativo não utilizado estão ausentes. Nenhuma exclusão foi reenviada, e não houve exclusão de recursos não relacionados nem limpeza de exclusões reversíveis.

### [v3.25.0] - 2026-11-09

#### A extensão do Microsoft Foundry 1.0 já está disponível em versão estável

O pacote `microsoft.foundry` 1.0 está **disponível e em versão estável**, conforme anunciado em [5 de novembro de 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). O curso agora ensina o fluxo de trabalho da versão estável lançada, não de uma versão futura. Comece com o AZD **1.37.0 ou posterior** e `azd ext install microsoft.foundry`.

#### Disponível nesta atualização do curso
- As orientações em inglês usam o pacote estável como caminho de instalação padrão e explicam suas sete extensões principais, cada uma com controle de versão independente.
- Um [passo a passo de agentes hospedados](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) aborda a amostra da API Responses do Agent Framework em Python upstream, a versão atual do uv, Python 3.13 ou posterior, a seleção de projetos novos/ou existentes, a reutilização de modelos e a análise de `azure.yaml`.
- O fluxo de trabalho do ambiente local à nuvem abrange testes com o Agent Inspector, custos de chamadas de modelos com suporte do Azure, compilações remotas de código, invocação implantada, rastreamento na nuvem, pré-visualização da implantação, logs e diagnósticos.
- As orientações de avaliação em separado abrangem a geração e a análise de conjuntos de dados/rubricas, a configuração de uma avaliação nomeada, o registro de ativos e a inspeção dos resultados. As instruções antigas de avaliação/e otimização continuam sendo histórico de migração, não a referência atual para versões.
- O CI do Foundry/e as orientações de CD incluem instalação da extensão no executor, implantação autenticada, acesso aos ativos de avaliação/e uma barreira de qualidade explícita.
- As orientações de limpeza diferenciam projetos do Foundry recém-criados dos reutilizados. O workshop contém um link para o exercício estável separado, sem substituir os testes específicos da amostra.
- A navegação do curso, os objetivos de aprendizagem, os pré-requisitos de configuração, a folha de consulta rápida, as perguntas frequentes e o guia de estudo refletem o fluxo de trabalho estável. As traduções geradas não são editadas manualmente.

#### Escopo da análise
- Com base no anúncio da versão estável, nas orientações vinculadas do Microsoft Learn e na configuração da amostra upstream. Não foram realizados provisionamento ativo no Azure, implantação, invocação de modelos ou avaliação.
- A versão estável do pacote não implica que todos os recursos opcionais, extensões independentes ou SDKs também estejam estáveis, nem certifica os exemplos para produção.

### [v3.24.0]- 2026-11-04

#### Corrigido
- Reparados a navegação do curso em inglês, os caminhos de páginas movidas, as âncoras ausentes e as referências externas obsoletas, incluindo o link do Capítulo 2 para o guia de IA para produção.
- Orientações atuais revisadas em relação ao AZD 1.37.2 publicado, ao agents 1.0.0-beta.23 e ao evaluations 1.0.0-beta.2. Documentada a migração separada do fluxo de trabalho `azd ai eval` e da configuração de otimização.
- Corrigidos sinalizadores de CLI sem suporte, limites de autenticação, orientações sobre segredos em texto simples nas variáveis de ambiente/atualizações de infraestrutura, configuração de modelos e exemplos de recuperação destrutiva.
- Workshop atualizado com base na amostra atual do AI Agents, incluindo hooks reais, entradas de configuração, testes de avaliação, pontos de entrada para red teaming e observabilidade.
- Corrigidas afirmações sobre a implementação dos exemplos e reparados problemas associados de/infraestrutura/e configuração de aplicativos. O material sobre a arquitetura de varejo é explicitamente diferenciado de um aplicativo funcional completo.
- Matriz de linguagens do CodeQL restaurada, Node.js 24 compatível selecionado para o contêiner de desenvolvimento e validadores de configuração ajustados para informar falhas nos comandos de versão.

#### Adicionado
- um verificador de âncoras de links offline, somente em inglês/com testes de regressão e um fluxo de trabalho de documentação que também compila o workshop em modo estrito. As traduções geradas e as imagens traduzidas são excluídas.

#### Escopo da validação
- Verificações de código-fonte, sintaxe, configuração, comportamento local e links de rede não comprovam a possibilidade de implantação ativa no Azure, cotas, RBAC, disponibilidade regional de modelos, cobrança, conformidade de segurança ou prontidão para produção.
- As entradas anteriores abaixo são registros históricos, não instruções atuais de comandos ou versões.

### [v3.23.0] - 2026-07-13

#### Atualização AZD 1.27.1: atualização das versões de referência
**Esta versão revalida o curso em relação à `azd` `1.27.1` (versão estável mais recente de julho de 2026) e à extensão atual de agentes de IA em versão prévia `azure.ai.agents` `1.0.0-beta.5`, atualizando todos os avisos de “validado em relação a” após os lançamentos 1.26.0, 1.27.0 e 1.27.1.**

#### Alterado
- **✅ Referência de validação atualizada** de `azd 1.25.6` (junho de 2026) para `azd 1.27.1` (julho de 2026) no README raiz, em todos os READMEs dos capítulos, na lição sobre contêineres de desenvolvimento do Capítulo 1 (incluindo exemplos com versões fixadas), na lição sobre modelos personalizados do Capítulo 4, na lição sobre vários agentes do Capítulo 5 e nos documentos do workshop
- **🤖 Referência do Capítulo 2 atualizada** de `azd 1.23.12` (março de 2026) para `azd 1.27.1` em `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`e `microsoft-foundry-integration.md`; datas das notas de validação atualizadas para 13/07/2026
- **🧩 Extensão de agentes de IA atualizada** de `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` para a versão atual `1.0.0-beta.5` no README do Capítulo 2 e `agents.md`
- **🧪 Exemplo de validação do workshop** (`azd version` saída) atualizada para `1.27.1`

#### Observações sobre versões relevantes do azd (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Suporte a Go para o Azure Functions no Flex Consumption, `azd config sub-filter` filtros de assinatura por locatário e pacotes de extensão independentes (`azd x pack --bundle`)e `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Modelar projetos do Azure AI Foundry/agentes diretamente em `azure.yaml` (sem Bicep/inicialização sem Terraform), suporte à implantação em contêiner para o App Service (`host: appservice` + `language: docker`), diretamente `-s/--source` para `azd extension` comandos e `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` sinalizador para `azd extension install`, modelos preteridos excluídos do catálogo/das solicitações de cota por padrão, além de diversas correções de bugs

#### Arquivos atualizados
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md`
- `docs/chapter-01-foundation/dev-containers.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/custom-templates.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

### [v3.22.0] - 2026-06-16

#### Preenchimento de lacunas para iniciantes #2: criação de modelos, contêineres de desenvolvimento, Pulumi, Azure DevOps, entidades de serviço e muito mais
**Esta versão preenche as lacunas intermediárias restantes identificadas pela análise azd-coverage: como criar e publicar seu próprio modelo, ambientes reproduzíveis de contêineres de desenvolvimento/e Codespaces, o provedor de infraestrutura Pulumi, um passo a passo de CI/e CD do Azure DevOps, autenticação com entidade de serviço, orientações para escolha de hosts (AKS/Spring Apps), `azd restore`/`azd package` explicações, tratamento de erros em hooks e práticas de ambientes/compartilhados.**

#### Adicionado
- **🧱 Nova lição do Capítulo 4** `docs/chapter-04-infrastructure/custom-templates.md` — como criar seu próprio modelo azd: estrutura necessária (`azure.yaml`, `infra/`, `src/`), o campo `metadata.template` a parametrização da infraestrutura com o token de recurso `uniqueString()` e a tag `azd-env-name` testes locais com `azd init --template <local-path>`, publicação no GitHub e envio à galeria Awesome AZD
- **📦 Nova lição do Capítulo 1** `docs/chapter-01-foundation/dev-containers.md` — ambientes azd reproduzíveis com contêineres de desenvolvimento e GitHub Codespaces: um `.devcontainer/devcontainer.json` mínimo usando o recurso oficial `ghcr.io/azure/azure-dev/azd` , recursos específicos de cada linguagem, `docker-in-docker` para hosts de contêineres e `azd auth login --use-device-code` para entrar remotamente
- **🧩 Pulumi com azd** seção no `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, estrutura de pastas do Pulumi, pilhas mapeadas para ambientes azd e saídas obrigatórias/marcação e o mesmo fluxo de trabalho `azd up` / `azd down` de
- **🎯 Orientações para escolha de hosts** em `docs/chapter-04-infrastructure/provisioning.md` — uma comparação acessível para iniciantes entre `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`e `springapp`, com orientações sobre quando escolher AKS ou Azure Spring Apps
- **🛠️ Passo a passo de CI/e CD do Azure DevOps** em `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, conexão de serviço com federação de identidade de carga de trabalho (OIDC), o `azure-dev.yml`gerado e a configuração de grupos de variáveis
- **🔑 Entidades de serviço (Padrão 4)** adicionado a `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, credenciais `azd auth login` com segredo do cliente versus federadas/OIDC, quando usá-las e armazenamento seguro de credenciais
- **🪝 Tratamento de erros em hooks** subseção em `docs/chapter-04-infrastructure/deployment-guide.md` — códigos de saída e `set -e`, `continueOnError`, testes isolados de hooks com `azd hooks run`, shells específicos de cada sistema operacional e `--debug`
- **👥 Equipe e / ambientes compartilhados** seção em `docs/chapter-03-configuration/configuration.md` — o que fica em `.azure/`, o que incluir no gitignore, ambientes por desenvolvedor, `azd env list`/`select`e fornecimento de valores de ambiente no CI/e CD
- **🧰 `azd restore` e explicações ampliadas `azd package`** explicações em `resources/cheat-sheet.md` — restaurando dependências e criando um artefato implantável sem implantá-lo

#### Alterado
- **🧭 Tabela de lições do Capítulo 4** atualizada para incluir a nova lição “Criando seu próprio template” (Lição 3)
- **🧭 Tabela de lições do Capítulo 1** atualizada para incluir a nova lição “Contêineres de desenvolvimento e Codespaces” (Lição 5); rodapés de navegação conectados entre `bring-your-own-app.md` e `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Preenchendo lacunas para iniciantes: lição prática sobre vários agentes, “Use seu próprio aplicativo”, Terraform e CI/CD passo a passo
**Esta versão fecha as maiores lacunas de um guia completo para iniciantes com a inclusão de duas novas lições práticas (um passo a passo implantável com vários agentes e a adição do azd a um aplicativo existente), uma introdução a hooks para iniciantes, uma seção sobre Terraform com azd, um passo a passo de pipeline do GitHub Actions, uma explicação sobre as novas extensões em versão prévia e uma lista de verificação explícita para confirmar a implantação.**

#### Adicionado
- **🤝 Nova lição do Capítulo 5** `docs/chapter-05-multi-agent/multi-agent-basics.md` — um passo a passo totalmente prático e implantável com dois agentes (orquestrador + especialistas) usando um template real (`contoso-creative-writer`), abordando quando usar vários agentes, o `azd up` fluxo de trabalho, como entender os recursos implantados, rastreamento entre agentes, personalização e limpeza
- **📦 Nova lição do Capítulo 1** `docs/chapter-01-foundation/bring-your-own-app.md` — como adicionar azd a um projeto existente usando `azd init` (“usar código no diretório atual”), entendendo `azure.yaml` e `infra/`, `azd infra generate`, detecção do host e implantação com `azd up`
- **🌐 Terraform com azd** seção adicionada à `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` configuração, `.tf` estrutura de pastas, saídas obrigatórias `AZURE_*` e marcação, `azd-env-name` e o mesmo fluxo de `azd up` / `azd down` trabalho (fecha a lacuna em que havia suporte declarado a Terraform, mas apenas o Bicep era apresentado)
- **⚙️ Passo a passo do GitHub Actions** em `docs/chapter-08-production/production-ai-practices.md` — do repositório do GitHub às implantações automatizadas: `azd pipeline config`, credenciais federadas OIDC (sem segredos armazenados), o arquivo gerado `azure-dev.yml`, e orientações sobre segredos e variáveis
- **🪝 Introdução para iniciantes: “É novo em hooks?”** em `docs/chapter-04-infrastructure/deployment-guide.md` — o que é um hook, uma tabela de etapas de hooks, um primeiro hook mínimo e como executar hooks manualmente com `azd hooks run`
- **✅ "Lista de verificação “Confirme sua implantação”** adicionada à Etapa 5 de `docs/chapter-01-foundation/first-project.md` — teste básico, verificação do endpoint de integridade e critérios explícitos de sucesso
- **🧩 Explicação sobre as novas extensões em versão prévia** `azure.ai.skills` e `azure.ai.connections` (o que são e quando usá-las) em `docs/chapter-08-production/production-ai-practices.md`

#### Alterado
- **🧭 Tabela de lições do Capítulo 5** corrigida: `multi-agent-basics.md` agora é a Lição 1 (a única lição totalmente prática), com a indicação precisa de que a Lição 2 está no Capítulo 6 e de que o cenário de varejo é um projeto de arquitetura, não um template de um único comando
- **🧭 Tabela de lições do Capítulo 1** agora inclui a nova lição “Use seu próprio aplicativo” (Lição 4)
- **🔗 Rodapés de navegação** atualizados: `first-project.md` agora direciona para `bring-your-own-app.md`

#### Corrigido
- **🧱 A lacuna do Terraform, que era mencionado mas não demonstrado, foi fechada** — o curso mencionava anteriormente o suporte a Terraform sem demonstrá-lo
- **🔀 Links cruzados enganosos do Capítulo 5 corrigidos** pois davam a entender que havia uma implementação completa com vários agentes, quando só existia um projeto de arquitetura

#### Arquivos atualizados
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(nova)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(nova)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### Atualização do AZD 1.25.6, comandos completos do ciclo de vida de agentes e mudança de nome do Aspire
**Esta versão revalida o curso com base no `azd` `1.25.6` (junho de 2026) e na `azure.ai.agents` `0.1.40-preview` extensão, amplia as orientações sobre IA de “criar a estrutura de um agente” para abranger todo o ciclo de vida do agente (testar → avaliar → otimizar → inspecionar → excluir), apresenta as novas extensões `azure.ai.skills` e `azure.ai.connections` em versão prévia e observa a mudança de nome do produto de “.NET Aspire” para “Aspire”.**

#### Adicionado
- **🔁 Cobertura completa do ciclo de vida de agentes** para iniciantes e engenheiros de IA em toda a documentação:
  - `docs/chapter-01-foundation/azd-basics.md` — Tabela do ciclo de vida (criar a estrutura → testar → medir → aprimorar → inspecionar → limpar) adicionada à seção Extensões e comandos de IA
  - `docs/chapter-08-production/production-ai-practices.md` — Nova seção “Gerenciar o ciclo de vida do agente”, que aborda `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, e `delete --force`
  - `resources/cheat-sheet.md` — Comandos de agentes de IA ampliados com `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, e `delete --force`
- **🧩 Novas extensões em versão prévia** documentadas: `azure.ai.skills` (habilidades reutilizáveis de agentes) e `azure.ai.connections` (conexões do Foundry) adicionadas à tabela de extensões e ao guia de consulta rápida
- **⏱️ Orientações sobre o tempo de resposta** — `azd ai agent invoke` os exemplos agora observam que são exibidos a latência total e o tempo até o primeiro byte
- **📌 Faixa de versão** no README raiz, indicando aos alunos `azd version` e `azd upgrade`

#### Alterado
- **✅ Referência de validação atualizada** de `azd 1.23.12` (março de 2026) para `azd 1.25.6` (junho de 2026) em todos os READMEs dos capítulos e na documentação do workshop
- **🤖 Observação sobre extensões do Capítulo 2** atualizada de `azure.ai.agents` `0.1.18-preview` para `0.1.40-preview`
- **🧪 Exemplo de validação do workshop** (`azd version` saída) atualizado para `1.25.6`
- **🧭 README “Novidades no azd hoje”"** atualizado para destacar o ciclo de vida completo do agente, as novas extensões de IA e as correções recentes de qualidade de uso (`azd init` idempotência, `azd auth login` limpeza de tokens expirados, `azd tool` prompt da primeira execução)
- **📖 agents.md do Capítulo 2 (Opção 4)** agora direciona os alunos aos comandos do ciclo de vida após a implantação, em vez de parar em `azd up`

#### Corrigido
- **🏷️ Nomenclatura do produto** — adicionada uma observação sobre a mudança de nome do Aspire (“.NET Aspire” agora é simplesmente “Aspire”); o suporte do azd ao Aspire permanece inalterado
- **🔎 Validação da versão atual** confirmada no feed de versões do Azure Developer CLI: versão estável da CLI `1.25.6` (2026-06-12) e `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### Arquivos atualizados
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `resources/cheat-sheet.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

---

### [v3.19.1] - 2026-03-27

#### Esclarecimentos para iniciantes, validação da configuração e limpeza final de comandos do AZD
**Esta versão dá continuidade à rodada de validação do AZD 1.23 com uma revisão da documentação voltada para iniciantes: esclarece as orientações de autenticação com prioridade para AZD, adiciona scripts para validar a configuração local, verifica comandos importantes usando a CLI do AZD atual e remove as últimas referências obsoletas a comandos da fonte em inglês fora do changelog.**

#### Adicionado
- **🧪 Scripts para validar a configuração inicial de iniciantes** com `validate-setup.ps1` e `validate-setup.sh` para que os alunos possam confirmar se têm as ferramentas necessárias antes de começar o Capítulo 1
- **✅ Etapas iniciais para validar a configuração** no README raiz e no README do Capítulo 1, para identificar pré-requisitos ausentes antes `azd up`

#### Alterado
- **🔐 Orientações de autenticação para iniciantes** agora considera de forma consistente `azd auth login` o caminho principal para fluxos de trabalho do AZD, com `az login` indicado como opcional, a menos que comandos da CLI do Azure sejam usados diretamente
- **📚 Fluxo de integração de iniciantes do Capítulo 1** agora orienta os alunos a validar a configuração local antes das etapas de instalação, autenticação e primeira implantação
- **🛠️ Mensagens do validador** agora distinguem claramente os requisitos obrigatórios dos avisos opcionais da CLI do Azure para o caminho de iniciantes que usa apenas AZD
- **📖 Documentação de configuração, solução de problemas e exemplos** agora diferencia a autenticação obrigatória do AZD da entrada opcional na CLI do Azure, quando ambas eram apresentadas sem contexto

#### Corrigido
- **📋 Referências restantes a comandos da fonte em inglês** atualizadas para as formas atuais do AZD, incluindo `azd config show` no guia de consulta rápida e `azd monitor --overview` nos casos em que eram pretendidas orientações gerais sobre o Portal do Azure
- **🧭 Afirmações para iniciantes no Capítulo 1** moderadas para evitar prometer ausência garantida de erros ou comportamento de reversão em todos os templates e recursos do Azure
- **🔎 Validação da CLI atual** confirmou o suporte atual a `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, e `azd down --force --purge`

#### Arquivos atualizados
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `examples/container-app/README.md`
- `examples/database-app/README.md`
- `resources/cheat-sheet.md`
- `validate-setup.ps1`
- `validate-setup.sh`

---

### [v3.19.0] - 2026-03-26

#### Validação do AZD 1.23.12, ampliação do ambiente do workshop e atualização dos modelos de IA
**Esta versão realiza uma revisão de validação da documentação com base no `azd` `1.23.12`, atualiza exemplos obsoletos de comandos do AZD, revisa as orientações sobre modelos de IA para refletir os padrões atuais e amplia as instruções do workshop para dar suporte também a contêineres de desenvolvimento e clones locais, além do GitHub Codespaces.**

#### Adicionado
- **✅ Observações de validação nos capítulos principais e na documentação do workshop** para deixar explícita aos alunos a referência do AZD testada ao usar versões mais novas ou antigas da CLI
- **⏱️ Orientações sobre tempo limite de implantação** para implantações de aplicativos de IA demoradas usando `azd deploy --timeout 1800`
- **🔎 Etapas para inspecionar extensões** com `azd extension show azure.ai.agents` na documentação de fluxos de trabalho de IA
- **🌐 Orientações ampliadas sobre o ambiente do workshop** abrangendo GitHub Codespaces, contêineres de desenvolvimento e clones locais com MkDocs

#### Alterado
- **📚 READMEs de introdução dos capítulos** agora observam de forma consistente a validação com base no `azd 1.23.12` nas seções de fundamentos, configuração, infraestrutura, vários agentes, pré-implantação, solução de problemas e produção
- **🛠️ Referências a comandos do AZD** atualizadas para as formas atuais em toda a documentação:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` ou `azd env get-value(s)` conforme o contexto
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` nos casos em que eram pretendidas orientações gerais sobre o Application Insights
- **🧪 Exemplos de provisionamento em versão prévia** simplificados para refletir o uso atualmente compatível, como `azd provision --preview` e `azd provision --preview -e production`
- **🧭 Fluxo do workshop** atualizado para que os alunos possam concluir os laboratórios no Codespaces, em um contêiner de desenvolvimento ou em um clone local, em vez de presumir que só é possível executá-los no Codespaces
- **🔐 Orientações de autenticação** agora priorizam `azd auth login` para fluxos de trabalho do AZD, com `az login` apresentado como opcional quando comandos da CLI do Azure são usados diretamente

#### Corrigido
- **🪟 Comandos de instalação no Windows** padronizados para a capitalização atual do pacote `winget` no guia de instalação
- **🐧 Orientações de instalação no Linux** corrigidas para evitar instruções não compatíveis de gerenciadores de pacotes específicos de distribuições e, quando apropriado, direcionar para os ativos da versão `azd` do pacote
- **📦 exemplos de modelos de IA** atualizados de padrões antigos, como `gpt-35-turbo` e `text-embedding-ada-002` para exemplos atuais, como `gpt-4.1-mini`, `gpt-4.1`, e `text-embedding-3-large`
- **📋 trechos de implantação e diagnóstico** corrigidos para usar comandos atuais de ambiente e status em logs, scripts e etapas de solução de problemas
- **⚙️ orientações do GitHub Actions** atualizadas de `Azure/setup-azd@v1.0.0` para `Azure/setup-azd@v2`
- **🤖 MCP/orientações de consentimento do Copilot** atualizadas de `azd mcp consent` para `azd copilot consent list`

#### Aprimorado
- **🧠 orientações do capítulo de IA** agora explicam melhor o comportamento `azd ai` sensível a versões prévias, o login específico do locatário, o uso atual de extensões e as recomendações atualizadas de implantação de modelos
- **🧪 Instruções do workshop** agora usam exemplos de versões mais realistas e uma linguagem mais clara para configurar o ambiente nos laboratórios práticos
- **📈 Documentação de produção e solução de problemas** agora está mais alinhada aos exemplos atuais de monitoramento, modelos alternativos e faixas de custo

#### Arquivos atualizados
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-03-configuration/configuration.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-06-pre-deployment/preflight-checks.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `docs/chapter-07-troubleshooting/common-issues.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `workshop/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/1-Select-AI-Template.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`
- `workshop/docs/instructions/3-Deconstruct-AI-Template.md`
- `workshop/docs/instructions/5-Customize-AI-Template.md`

---

### [v3.18.0] - 2026-03-16

#### Comandos da CLI do AZD AI, validação de conteúdo e expansão de modelos
**Esta versão adiciona `azd ai`, `azd extension`, e `azd mcp` cobertura de comandos em todos os capítulos relacionados à IA, corrige links quebrados e código obsoleto em agents.md, atualiza a folha de consulta rápida e reformula a seção de modelos de exemplo, com descrições validadas e novos modelos do Azure AI AZD.**

#### Adicionado
- **🤖 Cobertura da CLI do AZD AI** em 7 arquivos (antes apenas no Capítulo 8):
  - `docs/chapter-01-foundation/azd-basics.md` — Nova seção “Extensões e comandos de IA”, que apresenta `azd extension`, `azd ai agent init`, e `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — Opção 4: `azd ai agent init` com tabela comparativa (abordagem de modelo versus manifesto)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — Subseções “Extensões do AZD para o Foundry” e “Implantação com agentes em primeiro lugar”
  - `docs/chapter-05-multi-agent/README.md` — O início rápido agora apresenta os caminhos de implantação baseados em modelos e em manifestos
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — A seção de implantação agora inclui a `azd ai agent init` opção
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — Subseção “Comandos da extensão de IA do AZD para diagnóstico”
  - `resources/cheat-sheet.md` — Nova seção “Comandos de IA e extensões” com `azd extension`, `azd ai agent init`, `azd mcp`, e `azd infra generate`
- **📦 Novos modelos de exemplo do AZD AI** em `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — Chat RAG em .NET com Blazor WebAssembly, Semantic Kernel e suporte a chat por voz
  - **azure-search-openai-demo-java** — Chat RAG em Java usando Langchain4J com opções de implantação no ACA/e no AKS
  - **contoso-creative-writer** — Aplicativo de escrita criativa multiagente usando o Azure AI Agent Service, Bing Grounding e Prompty
  - **serverless-chat-langchainjs** — RAG sem servidor usando Azure Functions + LangChain.js + Cosmos DB, com suporte a desenvolvimento local com Ollama
  - **chat-with-your-data-solution-accelerator** — Acelerador de RAG empresarial com portal de administração, integração com o Teams e PostgreSQL/e opções do Cosmos DB
  - **azure-ai-travel-agents** — Aplicativo de referência para orquestração multiagente de MCP com servidores em .NET, Python, Java e TypeScript
  - **azd-ai-starter** — Modelo inicial mínimo de infraestrutura do Azure AI com Bicep
  - **🔗 Link para a galeria Awesome AZD AI** — Referência à [galeria awesome-azd AI](https://azure.github.io/awesome-azd/?tags=ai) (com mais de 80 modelos)

#### Corrigido
- **🔗 Navegação de agents.md**: Os links Anterior/e Próximo agora correspondem à ordem das lições do README do Capítulo 2 (Integração com o Microsoft Foundry → Agentes → Implantação de modelos de IA)
- **🔗 links quebrados de agents.md**: `production-ai-practices.md` corrigidos em `../chapter-08-production/production-ai-practices.md` (3 ocorrências)
- **📦 código obsoleto de agents.md**: Substituído `opencensus` por `azure-monitor-opentelemetry` + SDK do OpenTelemetry
- **🐛 API inválida de agents.md**: Movido `max_tokens` de `create_agent()` para `create_run()` como `max_completion_tokens`
- **🔢 contagem de tokens de agents.md**: Substituída a estimativa aproximada `len//4` por `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: Serviços corrigidos de “Cognitive Search + App Service” para “Azure AI Search + Azure Container Apps” (o host padrão mudou em outubro de 2024)
- **contoso-chat**: Descrição atualizada para mencionar Azure AI Foundry + Prompty, de acordo com o título e a pilha de tecnologias reais do repositório

#### Removido
- **ai-document-processing**: Referência a um modelo não funcional removida (repositório não está acessível publicamente como modelo do AZD)

#### Aprimorado
- **📝 exercícios de agents.md**: O Exercício 1 agora mostra o resultado esperado e uma `azd monitor` etapa; o Exercício 2 inclui o código completo de `FunctionTool` registro; o Exercício 3 substitui orientações vagas por comandos concretos de `prepdocs.py` comando
- **📚 recursos de agents.md**: Links da documentação atualizados para a documentação e o início rápido atuais do Azure AI Agent Service
- **📋 tabela Próximas etapas de agents.md**: Link para o Laboratório do workshop de IA adicionado para cobrir o capítulo inteiro

#### Arquivos atualizados
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### Aprimoramento da navegação do curso
**Esta versão aprimora a navegação dos capítulos no README.md com um formato de tabela melhorado.**

#### Alterado
- **Tabela do mapa do curso**: Aprimorada com links diretos para as lições, estimativas de duração e classificações de complexidade
- **Limpeza de pastas**: Pastas antigas redundantes removidas (implantação/, introdução/, pré-implantação/, solução de problemas/)
- **Validação de links**: Todos os mais de 21 links internos na tabela do mapa do curso foram verificados

### [v3.16.0] - 2026-02-05

#### Atualizações de nomes de produtos
**Esta versão atualiza as referências a produtos para refletir a marca atual da Microsoft.**

#### Alterado
- **Microsoft Foundry → Microsoft Foundry**: Todas as referências atualizadas em arquivos que não são de tradução
- **Azure AI Agent Service → Foundry Agents**: Nome do serviço atualizado para refletir a marca atual

#### Arquivos atualizados
- `README.md` - Página principal do curso
- `changelog.md` - Histórico de versões
- `course-outline.md` - Estrutura do curso
- `docs/chapter-02-ai-development/agents.md` - Guia de agentes de IA
- `examples/README.md` - Documentação de exemplos
- `workshop/README.md` - Página inicial do workshop
- `workshop/docs/index.md` - Índice do workshop
- `workshop/docs/instructions/*.md` - Todos os arquivos de instruções do workshop

---

### [v3.15.0] - 2026-02-05

#### Reestruturação significativa do repositório: nomes de pastas baseados em capítulos
**Esta versão reorganiza a documentação em pastas dedicadas a capítulos para facilitar a navegação.**

#### Renomeação de pastas
As pastas antigas foram substituídas por pastas numeradas por capítulo:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Adicionado: `docs/chapter-05-multi-agent/`

#### Migrações de arquivos
| Arquivo | De | Para |
|------|------|---|
| azd-basics.md | getting-started/ | chapter-01-foundation/ |
| installation.md | getting-started/ | chapter-01-foundation/ |
| first-project.md | getting-started/ | chapter-01-foundation/ |
| configuration.md | getting-started/ | chapter-03-configuration/ |
| authsecurity.md | getting-started/ | chapter-03-configuration/ |
| microsoft-foundry-integration.md | microsoft-foundry/ | chapter-02-ai-development/ |
| agents.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-model-deployment.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-workshop-lab.md | microsoft-foundry/ | chapter-02-ai-development/ |
| production-ai-practices.md | microsoft-foundry/ | chapter-08-production/ |
| deployment-guide.md | deployment/ | chapter-04-infrastructure/ |
| provisioning.md | deployment/ | chapter-04-infrastructure/ |
| Todos os arquivos de pré-implantação | pre-deployment/ | chapter-06-pre-deployment/ |
| Todos os arquivos de solução de problemas | troubleshooting/ | chapter-07-troubleshooting/ |

#### Adicionado
- **📚 Arquivos README dos capítulos**: README.md criado em cada pasta de capítulo com:
  - Objetivos de aprendizagem e duração
  - Tabela de lições com descrições
  - Comandos de início rápido
  - Navegação para outros capítulos

#### Alterado
- **🔗 Todos os links internos atualizados**: Mais de 78 caminhos atualizados em toda a documentação
- **🗺️ README.md principal**: Mapa do curso atualizado com a nova estrutura de capítulos
- **📝 exemplos/README.md**: Referências cruzadas atualizadas para as pastas dos capítulos

#### Removido
- Estrutura antiga de pastas (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### Reestruturação do repositório: navegação por capítulos
**Esta versão adicionou arquivos README para navegação por capítulos (substituída pela v3.15.0).**

---

### [v3.13.0] - 2026-02-05

#### Novo guia de agentes de IA
**Esta versão adiciona um guia abrangente para implantar agentes de IA com o Azure Developer CLI.**

#### Adicionado
- **🤖 docs/microsoft-foundry/agents.md**: Guia completo que aborda:
  - O que são agentes de IA e como diferem dos chatbots
  - Três modelos de agentes para início rápido (Foundry Agents, Prompty, RAG)
  - Padrões de arquitetura de agentes (agente único, RAG, multiagente)
  - Configuração e personalização de ferramentas
  - Monitoramento e acompanhamento de métricas
  - Considerações sobre custos e otimização
  - Cenários comuns de solução de problemas
  - Três exercícios práticos com critérios de sucesso

#### Estrutura do conteúdo
- **Introdução**: Conceitos de agentes para iniciantes
- **Início rápido**: Implantar agentes com `azd init --template get-started-with-ai-agents`
- **Padrões de arquitetura**: Diagramas visuais de padrões de agentes
- **Configuração**: Configuração de ferramentas e variáveis de ambiente
- **Monitoramento**: Integração com o Application Insights
- **Exercícios**: Aprendizagem prática progressiva (20 a 45 minutos cada)

---

### [v3.12.0] - 2026-02-05

#### Atualização do ambiente DevContainer
**Esta versão atualiza a configuração do contêiner de desenvolvimento com ferramentas modernas e padrões melhores para a experiência de aprendizado do AZD.**

#### Alterado
- **🐳 Imagem base**: Atualizada de `python:3.12-bullseye` para `python:3.12-bookworm` (a versão estável mais recente do Debian)
- **📛 Nome do contêiner**: Renomeado de “Python 3” para “AZD para iniciantes” para maior clareza

#### Adicionado
- **🔧 Novos recursos do Dev Container**:
  - `azure-cli` com suporte a Bicep habilitado
  - `node:20` (versão LTS para modelos do AZD)
  - `github-cli` para gerenciamento de modelos
  - `docker-in-docker` para implantações de aplicativos de contêiner

- **🔌 Encaminhamento de portas**: Portas pré-configuradas para desenvolvimento comum:
  - 8000 (Visualização do MkDocs)
  - 3000 (Aplicativos Web)
  - 5000 (Python Flask)
  - 8080 (APIs)

- **🧩 Novas extensões do VS Code**:
  - `ms-python.vscode-pylance` - IntelliSense aprimorado para Python
  - `ms-azuretools.vscode-azurefunctions` - Suporte ao Azure Functions
  - `ms-azuretools.vscode-docker` - Suporte ao Docker
  - `ms-azuretools.vscode-bicep` - Suporte à linguagem Bicep
  - `ms-azure-devtools.azure-resource-groups` - Gerenciamento de recursos do Azure
  - `yzhang.markdown-all-in-one` - Edição de Markdown
  - `DavidAnson.vscode-markdownlint` - Lint de Markdown
  - `bierner.markdown-mermaid` - Suporte a diagramas Mermaid
  - `redhat.vscode-yaml` - Suporte a YAML (para azure.yaml)
  - `eamodio.gitlens` - Visualização do Git
  - `mhutchie.git-graph` - Histórico do Git

- **⚙️ Configurações do VS Code**: Adicionadas configurações padrão para o interpretador Python, formatação ao salvar e remoção de espaços em branco

- **📦 Arquivo requirements-dev.txt atualizado**:
  - Adicionado o plug-in de minificação do MkDocs
  - Adicionado pre-commit para garantir a qualidade do código
  - Adicionados pacotes do Azure SDK (azure-identity, azure-mgmt-resource)

#### Corrigido
- **Comando após a criação**: Agora verifica a instalação do AZD e da CLI do Azure ao iniciar o contêiner

---

### [v3.11.0] - 2026-02-05

#### Reformulação do README para facilitar a vida de iniciantes
**Esta versão melhora significativamente o README.md para torná-lo mais acessível a iniciantes e adiciona recursos essenciais para desenvolvedores de IA.**

#### Adicionado
- **🆚 Comparação entre a CLI do Azure e o AZD**: Explicação clara de quando usar cada ferramenta, com exemplos práticos
- **🌟 Links incríveis do AZD**: Links diretos para a galeria de modelos da comunidade e recursos para contribuições:
  - [Galeria Awesome AZD](https://azure.github.io/awesome-azd/) - Mais de 200 modelos prontos para implantação
  - [Enviar um modelo](https://github.com/Azure/awesome-azd/issues) - Contribuição da comunidade
- **🎯 Guia de início rápido**: Seção simplificada de introdução em três etapas (Instalar → Entrar → Implantar)
- **📊 Tabela de navegação baseada na experiência**: Orientações claras sobre por onde começar, de acordo com a experiência do desenvolvedor

#### Alterado
- **Estrutura do README**: Reorganizada para apresentar as informações progressivamente, começando pelas principais
- **Seção de introdução**: Reescrita para explicar "A magia do `azd up`" para quem está começando
- **Conteúdo duplicado removido**: Eliminada a seção duplicada de solução de problemas
- **Comandos de solução de problemas**: Corrigido `azd logs` referência para usar `azd monitor --logs`

#### Corrigido
- **🔐 Comandos de autenticação**: Adicionados `azd auth login` e `azd auth logout` ao cheat-sheet.md
- **Referências a comandos inválidos**: Removidos os `azd logs` restantes da seção de solução de problemas do README

#### Observações
- **Escopo**: Alterações aplicadas ao README.md principal e ao arquivo/cheat-sheet.md
- **Público-alvo**: Melhorias voltadas especificamente a desenvolvedores que estão começando a usar o AZD

---

### [v3.10.0] - 2026-02-05

#### Atualização da precisão dos comandos da CLI do Azure Developer
**Esta versão corrige comandos inexistentes do AZD em toda a documentação, garantindo que todos os exemplos de código usem a sintaxe válida da CLI do Azure Developer.**

#### Corrigido
- **🔧 Comandos inexistentes do AZD removidos**: Auditoria abrangente e correção de comandos inválidos:
  - `azd logs` (não existe) → substituído por `azd monitor --logs` ou alternativas da CLI do Azure
  - `azd service` subcomandos (não existem) → substituídos por `azd show` e pela CLI do Azure
  - `azd infra import/export/validate` (não existem) → removidos ou substituídos por alternativas válidas
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` sinalizadores (não existem) → removidos
  - `azd provision --what-if/--rollback` sinalizadores (não existem) → atualizados para usar `--preview`
  - `azd config validate` (não existe) → substituído por `azd config list`
  - `azd info`, `azd history`, `azd metrics` (não existem) → removidos

- **📚 Arquivos atualizados com correções de comandos**:
  - `resources/cheat-sheet.md`: Revisão abrangente da referência de comandos
  - `docs/deployment/deployment-guide.md`: Estratégias de reversão e implantação corrigidas
  - `docs/troubleshooting/debugging.md`: Seções de análise de logs corrigidas
  - `docs/troubleshooting/common-issues.md`: Comandos de solução de problemas atualizados
  - `docs/troubleshooting/ai-troubleshooting.md`: Seção de depuração do AZD corrigida
  - `docs/getting-started/azd-basics.md`: Comandos de monitoramento corrigidos
  - `docs/getting-started/first-project.md`: Exemplos de monitoramento e depuração atualizados
  - `docs/getting-started/installation.md`: Exemplos de ajuda e versão corrigidos
  - `docs/pre-deployment/application-insights.md`: Comandos de visualização de logs corrigidos
  - `docs/pre-deployment/coordination-patterns.md`: Comandos de depuração do agente corrigidos

- **📝 Referência de versão atualizada**: 
  - `docs/getting-started/installation.md`: Alteração do `1.5.0` valor de versão fixo para um valor genérico `1.x.x` com link para as versões

#### Alterado
- **Estratégias de reversão**: Documentação atualizada para usar reversão baseada no Git (O AZD não tem reversão nativa)
- **Visualização de logs**: Referências a `azd logs` substituídas por `azd monitor --logs`, `azd monitor --live`, e comandos da CLI do Azure
- **Seção de desempenho**: Removidos sinalizadores inexistentes de implantação paralela/e incremental; fornecidas alternativas válidas

#### Detalhes técnicos
- **Comandos válidos do AZD**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Sinalizadores válidos do azd monitor**: `--live`, `--logs`, `--overview`
- **Recursos removidos**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Observações
- **Verificação**: Comandos validados com a CLI do Azure Developer v1.23.x

---

### [v3.9.0] - 2026-02-05

#### Conclusão do workshop e atualização da qualidade da documentação
**Esta versão conclui os módulos interativos do workshop, corrige todos os links quebrados da documentação e melhora a qualidade geral do conteúdo para desenvolvedores de IA que usam o Microsoft AZD.**

#### Adicionado
- **📝 CONTRIBUTING.md**: Novo documento com diretrizes para contribuições, incluindo:
  - Instruções claras para relatar problemas e propor alterações
  - Padrões de documentação para novos conteúdos
  - Diretrizes para exemplos de código e convenções de mensagens de commit
  - Informações sobre participação na comunidade

#### Concluído
- **🎯 Módulo 7 do workshop (Encerramento)**: Módulo de encerramento totalmente concluído, com:
  - Resumo abrangente das realizações do workshop
  - Seção sobre os principais conceitos aprendidos, abrangendo AZD, modelos e Microsoft Foundry
  - Recomendações para dar continuidade à jornada de aprendizado
  - Exercícios-desafio do workshop com níveis de dificuldade
  - Links para feedback e suporte da comunidade

- **📚 Módulo 3 do workshop (Desconstruir)**: Objetivos de aprendizado atualizados, incluindo:
  - Orientações para ativar o GitHub Copilot com servidores MCP
  - Compreensão da estrutura de pastas dos modelos do AZD
  - Infraestrutura como código (Bicep) padrões de organização
  - Instruções para o laboratório prático

- **🔧 Módulo 6 do workshop (Desmontagem)**: Concluído com:
  - Objetivos de limpeza de recursos e gerenciamento de custos
  - `azd down` uso para desprovisionamento seguro da infraestrutura
  - Orientações para recuperar serviços cognitivos excluídos de forma reversível
  - Sugestões extras para explorar o GitHub Copilot e o Portal do Azure

#### Corrigido
- **🔗 Correções de links quebrados**: Mais de 15 links internos quebrados da documentação foram corrigidos:
  - `docs/ai-foundry/ai-model-deployment.md`: Caminhos para microsoft-foundry-integration.md corrigidos
  - `docs/troubleshooting/ai-troubleshooting.md`: Caminhos de ai-model-deployment.md e production-ai-practices.md corrigidos
  - `docs/getting-started/first-project.md`: cicd-integration.md, inexistente, substituído por deployment-guide.md
  - `examples/retail-scenario.md`: Caminhos do FAQ e do guia de solução de problemas corrigidos
  - `examples/container-app/microservices/README.md`: Caminhos da página inicial do curso e do guia de implantação corrigidos
  - `resources/faq.md` e `resources/glossary.md`: Referências aos capítulos de IA atualizadas
  - `course-outline.md`: Referências ao guia do instrutor e ao laboratório do workshop de IA corrigidas

- **📅 Banner de status do workshop**: Atualizado de "Em construção" para indicar que o workshop está ativo, com data de fevereiro de 2026

- **🔗 Navegação do workshop**: Links de navegação quebrados no README.md do workshop corrigidos; eles apontavam para a pasta inexistente lab-1-azd-basics

#### Alterado
- **Apresentação do workshop**: Aviso de "em construção" removido; o workshop está concluído e pronto para uso
- **Consistência da navegação**: Garantida a navegação adequada entre todos os módulos do workshop
- **Referências ao percurso de aprendizado**: Referências cruzadas entre capítulos atualizadas para usar os caminhos corretos do microsoft-foundry

#### Validado
- ✅ Todos os arquivos Markdown em inglês têm links internos válidos
- ✅ Os módulos do workshop, de 0 a 7, estão completos e incluem objetivos de aprendizado
- ✅ A navegação entre capítulos e módulos funciona corretamente
- ✅ O conteúdo é adequado para desenvolvedores de IA que usam o Microsoft AZD
- ✅ A linguagem e a estrutura continuam acessíveis para iniciantes em todo o conteúdo
- ✅ CONTRIBUTING.md oferece orientações claras para quem contribui com a comunidade

#### Implementação técnica
- **Validação de links**: Um script automatizado do PowerShell verificou todos os links internos para arquivos .md
- **Revisão do conteúdo**: Revisão manual da conclusão do workshop e da adequação para iniciantes
- **Sistema de navegação**: Padrões consistentes de navegação entre capítulos e módulos aplicados

#### Observações
- **Escopo**: Alterações aplicadas somente à documentação em inglês
- **Traduções**: As pastas de tradução não foram atualizadas nesta versão (a tradução automatizada será sincronizada posteriormente)
- **Duração do workshop**: O workshop completo agora oferece de 3 a 4 horas de aprendizado prático

---

### [v3.8.0] - 2025-11-19

#### Documentação avançada: monitoramento, segurança e padrões multiagente
**Esta versão adiciona lições abrangentes de nível A sobre integração com o Application Insights, padrões de autenticação e coordenação multiagente para implantações em produção.**

#### Adicionado
- **📊 Lição sobre integração com o Application Insights**: no `docs/pre-deployment/application-insights.md`:
  - Implantação com foco no AZD e provisionamento automático
  - Modelos Bicep completos para Application Insights e Log Analytics
  - Aplicações Python funcionais com telemetria personalizada (Mais de 1.200 linhas)
  - de IA/padrões de monitoramento de LLM (Tokens dos modelos do Microsoft Foundry/rastreamento de custos)
  - 6 diagramas Mermaid (arquitetura, rastreamento distribuído, fluxo de telemetria)
  - 3 exercícios práticos (alertas, painéis, monitoramento de IA)
  - Exemplos de consultas Kusto e estratégias de otimização de custos
  - Transmissão de métricas ao vivo e depuração em tempo real
  - Tempo de aprendizado de 40 a 50 minutos, com padrões prontos para produção

- **🔐 Lição sobre padrões de autenticação e segurança**: no `docs/getting-started/authsecurity.md`:
  - 3 padrões de autenticação (cadeias de conexão, Key Vault, identidade gerenciada)
  - Modelos completos de infraestrutura Bicep para implantações seguras
  - Código de aplicação Node.js com integração ao Azure SDK
  - 3 exercícios completos (habilitar identidade gerenciada, identidade atribuída pelo usuário, rotação do Key Vault)
  - Práticas recomendadas de segurança e configurações de RBAC
  - Guia de solução de problemas e análise de custos
  - Padrões de autenticação sem senha prontos para produção

- **🤖 Lição sobre padrões de coordenação multiagente**: no `docs/pre-deployment/coordination-patterns.md`:
  - 5 padrões de coordenação (sequencial, paralelo, hierárquico, orientado a eventos, consenso)
  - Implementação completa do serviço orquestrador (Python/Flask, mais de 1.500 linhas)
  - 3 implementações especializadas de agentes (Pesquisa, Redação, Edição)
  - Integração com o Service Bus para enfileiramento de mensagens
  - Gerenciamento de estado no Cosmos DB para sistemas distribuídos
  - 6 diagramas Mermaid que mostram as interações entre agentes
  - 3 exercícios avançados (tratamento de tempo limite, lógica de repetição, disjuntor)
  - Detalhamento de custos ($240-565/mês) com estratégias de otimização
  - Integração com o Application Insights para monitoramento

#### Aprimorado
- **Capítulo de pré-implantação**: Agora inclui padrões abrangentes de monitoramento e coordenação
- **Capítulo de introdução**: Aprimorado com padrões profissionais de autenticação
- **Prontidão para produção**: Cobertura completa, da segurança à observabilidade
- **Programa do curso**: Atualizado para fazer referência às novas lições dos capítulos 3 e 6

#### Alterado
- **Progressão do aprendizado**: Melhor integração de segurança e monitoramento ao longo do curso
- **Qualidade da documentação**: Padrões consistentes de nível A (95-97%) nas novas lições
- **Padrões de produção**: Cobertura completa de ponta a ponta para implantações empresariais

#### Aprimorado
- **Experiência do desenvolvedor**: Caminho claro do desenvolvimento ao monitoramento em produção
- **Padrões de segurança**: Padrões profissionais para gerenciamento de autenticação e segredos
- **Observabilidade**: Integração completa do Application Insights com o AZD
- **Cargas de trabalho de IA**: Monitoramento especializado para modelos do Microsoft Foundry e sistemas multiagente

#### Validado
- ✅ Todas as lições incluem código funcional completo (não apenas trechos)
- ✅ Diagramas Mermaid para aprendizado visual (19 no total, distribuídos em 3 lições)
- ✅ Exercícios práticos com etapas de verificação (9 no total)
- ✅ Modelos Bicep prontos para produção, implantáveis por meio do `azd up`
- ✅ Análise de custos e estratégias de otimização
- ✅ Guias de solução de problemas e práticas recomendadas
- ✅ Etapas de verificação de conhecimento com comandos de validação

#### Resultados da avaliação da documentação
- **docs/pre-deployment/application-insights.md**: - Guia abrangente de monitoramento
- **docs/getting-started/authsecurity.md**: - Padrões profissionais de segurança
- **docs/pre-deployment/coordination-patterns.md**: - Arquiteturas multiagente avançadas
- **Novo conteúdo geral**: - Padrões consistentes de alta qualidade

#### Implementação técnica
- **Application Insights**: Log Analytics + telemetria personalizada + rastreamento distribuído
- **Autenticação**: Identidade gerenciada + Key Vault + padrões de RBAC
- **Vários agentes**: Service Bus + Cosmos DB + Container Apps + orquestração
- **Monitoramento**: Métricas em tempo real + consultas Kusto + alertas + painéis
- **Gerenciamento de custos**: Estratégias de amostragem, políticas de retenção, controles de orçamento

### [v3.7.0] - 2025-11-19

#### Melhorias na qualidade da documentação e novo exemplo de modelos do Microsoft Foundry
**Esta versão aprimora a qualidade da documentação em todo o repositório e adiciona um exemplo completo de implantação do Microsoft Foundry Models com uma interface de chat gpt-4.1.**

#### Adicionado
- **🤖 Exemplo de chat do Microsoft Foundry Models**: Implantação completa do gpt-4.1 com implementação funcional em `examples/azure-openai-chat/`:
  - Infraestrutura completa do Microsoft Foundry Models (Implantação do modelo gpt-4.1)
  - Interface de chat de linha de comando em Python com histórico de conversas
  - Integração com o Key Vault para armazenamento seguro de chaves de API
  - Rastreamento do uso de tokens e estimativa de custos
  - Limitação de taxa e tratamento de erros
  - README abrangente com guia de implantação de 35 a 45 minutos
  - 11 arquivos prontos para produção (Modelos Bicep, aplicativo Python, configuração)
- **📚 Exercícios de documentação**: Adicionados exercícios práticos ao guia de configuração:
  - Exercício 1: configuração para vários ambientes (15 minutos)
  - Exercício 2: prática de gerenciamento de segredos (10 minutos)
  - Critérios de sucesso claros e etapas de verificação
- **✅ Verificação da implantação**: Adicionada uma seção de verificação ao guia de implantação:
  - Procedimentos de verificação de integridade
  - Lista de verificação dos critérios de sucesso
  - Resultados esperados para todos os comandos de implantação
  - Referência rápida para solução de problemas

#### Aprimorado
- **exemplos/README.md**: Atualizado para atingir qualidade A (93%):
  - Adicionado azure-openai-chat a todas as seções relevantes
  - Contagem de exemplos locais atualizada de 3 para 4
  - Adicionado à tabela de exemplos de aplicativos de IA
  - Integrado ao início rápido para usuários intermediários
  - Adicionado à seção de modelos do Microsoft Foundry
  - Matriz de comparação e seções sobre tecnologias atualizadas
- **Qualidade da documentação**: Qualidade B+ aprimorada (87%) → A- (92%) em toda a pasta docs:
  - Adicionados resultados esperados a exemplos de comandos essenciais
  - Incluídas etapas de verificação para alterações de configuração
  - Aprendizagem prática aprimorada com exercícios práticos

#### Alterado
- **Progressão de aprendizagem**: Melhor integração de exemplos de IA para estudantes intermediários
- **Estrutura da documentação**: Exercícios mais práticos com resultados claros
- **Processo de verificação**: Critérios de sucesso explícitos adicionados aos principais fluxos de trabalho

#### Aprimorado
- **Experiência do desenvolvedor**: A implantação do Microsoft Foundry Models agora leva de 35 a 45 minutos (em comparação com 60 a 90 minutos para alternativas complexas)
- **Transparência de custos**: Estimativas de custo claras ($50-200/mês) para o exemplo do Microsoft Foundry Models
- **Trilha de aprendizagem**: Desenvolvedores de IA têm um ponto de partida claro com azure-openai-chat
- **Padrões de documentação**: Resultados esperados e etapas de verificação consistentes

#### Validado
- ✅ Exemplo do Microsoft Foundry Models totalmente funcional com `azd up`
- ✅ Todos os 11 arquivos de implementação estão sintaticamente corretos
- ✅ As instruções do README correspondem à experiência real de implantação
- ✅ Links da documentação atualizados em mais de 8 locais
- ✅ O índice de exemplos reflete corretamente os 4 exemplos locais
- ✅ Não há links externos duplicados nas tabelas
- ✅ Todas as referências de navegação estão corretas

#### Implementação técnica
- **Arquitetura do Microsoft Foundry Models**: Padrão gpt-4.1 + Key Vault + Container Apps
- **Segurança**: Pronto para identidade gerenciada; segredos no Key Vault
- **Monitoramento**: Integração com o Application Insights
- **Gerenciamento de custos**: Rastreamento de tokens e otimização do uso
- **Implantação**: Um único `azd up` comando para concluir a configuração

### [v3.6.0] - 2025-11-19

#### Grande atualização: exemplos de implantação do Container Apps
**Esta versão apresenta exemplos abrangentes e prontos para produção de implantação de aplicativos em contêiner usando o Azure Developer CLI (AZD), com documentação completa e integração à trilha de aprendizagem.**

#### Adicionado
- **🚀 Exemplos de aplicativos em contêiner**: Novos exemplos locais em `examples/container-app/`:
  - [Guia mestre](examples/container-app/README.md): Visão geral completa de implantações em contêiner, início rápido, padrões de produção e avançados
  - [API Flask simples](../../examples/container-app/simple-flask-api): API REST para iniciantes com redução a zero, sondas de integridade, monitoramento e solução de problemas
  - [Arquitetura de microsserviços](../../examples/container-app/microservices): Implantação de vários serviços pronta para produção (API Gateway, Product, Order, User, Notification), mensagens assíncronas, Service Bus, Cosmos DB, Azure SQL, rastreamento distribuído, azul-verde/implantação canário
- **Práticas recomendadas**: Segurança, monitoramento, otimização de custos e CI/CD para cargas de trabalho em contêineres
- **Exemplos de código**: Completo `azure.yaml`, modelos Bicep e implementações de serviços em várias linguagens (Python, Node.js, C#, Go)
- **Testes e solução de problemas**: Cenários de teste de ponta a ponta, comandos de monitoramento, orientações para solução de problemas

#### Alterado
- **README.md**: Atualizado para apresentar e vincular os novos exemplos de aplicativos em contêiner na seção "Exemplos locais - Aplicativos em contêiner"
- **exemplos/README.md**: Atualizado para destacar exemplos de aplicativos em contêiner, adicionar entradas à matriz de comparação e atualizar referências de tecnologia/e arquitetura
- **Estrutura do curso e guia de estudos**: Atualizados para fazer referência aos novos exemplos de aplicativos em contêiner e padrões de implantação nos capítulos relevantes

#### Validado
- ✅ Todos os novos exemplos podem ser implantados com `azd up` e seguem as práticas recomendadas
- ✅ Links cruzados e navegação da documentação atualizados
- ✅ Os exemplos abrangem cenários do iniciante ao avançado, incluindo microsserviços de produção

#### Observações
- **Escopo**: Somente documentação e exemplos em inglês
- **Próximas etapas**: Expandir com outros padrões avançados de contêiner e automação de CI/CD em versões futuras

### [v3.5.0] - 2025-11-19

#### Rebranding do produto: Microsoft Foundry
**Esta versão implementa uma alteração abrangente do nome do produto de "Microsoft Foundry" para "Microsoft Foundry" em toda a documentação em inglês, refletindo o rebranding oficial da Microsoft.**

#### Alterado
- **🔄 Atualização do nome do produto**: Rebranding completo de "Microsoft Foundry" para "Microsoft Foundry"
  - Todas as referências foram atualizadas na documentação em inglês da `docs/` pasta
  - Pasta renomeada: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Arquivo renomeado: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Total: 23 referências de conteúdo atualizadas em 7 arquivos de documentação

- **📁 Alterações na estrutura de pastas**:
  - `docs/ai-foundry/` renomeada para `docs/microsoft-foundry/`
  - Todas as referências cruzadas foram atualizadas para refletir a nova estrutura de pastas
  - Links de navegação validados em toda a documentação

- **📄 Renomeações de arquivos**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Todos os links internos foram atualizados para apontar para o novo nome de arquivo

#### Arquivos atualizados
- **Documentação dos capítulos** (7 arquivos):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 3 atualizações de links de navegação
  - `docs/microsoft-foundry/ai-workshop-lab.md` - 4 referências ao nome do produto atualizadas
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Já usava Microsoft Foundry (em atualizações anteriores)
  - `docs/microsoft-foundry/production-ai-practices.md` - 3 referências atualizadas (visão geral, comentários da comunidade, documentação)
  - `docs/getting-started/azd-basics.md` - 4 links de referência cruzada atualizados
  - `docs/getting-started/first-project.md` - 2 links de navegação dos capítulos atualizados
  - `docs/getting-started/installation.md` - 2 links para o próximo capítulo atualizados
  - `docs/troubleshooting/ai-troubleshooting.md` - 3 referências atualizadas (navegação, comunidade do Discord)
  - `docs/troubleshooting/common-issues.md` - 1 link de navegação atualizado
  - `docs/troubleshooting/debugging.md` - 1 link de navegação atualizado

- **Arquivos da estrutura do curso** (2 arquivos):
  - `README.md` - 17 referências atualizadas (visão geral do curso, títulos dos capítulos, seção de modelos, insights da comunidade)
  - `course-outline.md` - 14 referências atualizadas (visão geral, objetivos de aprendizagem, recursos do capítulo)

#### Validado
- ✅ Nenhuma referência restante a caminhos da pasta "ai-foundry" nos documentos em inglês
- ✅ Nenhuma referência restante ao nome do produto "Microsoft Foundry" nos documentos em inglês
- ✅ Todos os links de navegação funcionam com a nova estrutura de pastas
- ✅ Renomeações de arquivos e pastas concluídas com sucesso
- ✅ Referências cruzadas entre capítulos validadas

#### Observações
- **Escopo**: Alterações aplicadas somente à documentação em inglês na `docs/` pasta
- **Traduções**: Pastas de tradução (`translations/`) não foram atualizadas nesta versão
- **Workshop**: Materiais do workshop (`workshop/`) não foram atualizados nesta versão
- **Exemplos**: Os arquivos de exemplo ainda podem fazer referência à nomenclatura antiga (isso será corrigido em uma atualização futura)
- **Links externos**: URLs externas e referências ao repositório do GitHub permanecem inalteradas

#### Guia de migração para colaboradores
Se você tiver branches locais ou documentação que façam referência à estrutura antiga:
1. Atualize as referências às pastas: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Atualize as referências aos arquivos: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Substitua o nome do produto: "Microsoft Foundry" → "Microsoft Foundry"
4. Valide se todos os links internos da documentação continuam funcionando

---

### [v3.4.0] - 2025-10-24

#### Aprimoramentos da prévia e validação da infraestrutura
**Esta versão introduz suporte abrangente ao novo recurso de prévia do Azure Developer CLI e aprimora a experiência de uso do workshop.**

#### Adicionado
- **🧪 Documentação do recurso azd provision --preview**: Cobertura abrangente do novo recurso de prévia da infraestrutura
  - Referência de comandos e exemplos de uso no guia de consulta rápida
  - Integração detalhada ao guia de provisionamento, com casos de uso e benefícios
  - Integração de verificações prévias para uma validação de implantação mais segura
  - Atualizações do guia de introdução com práticas de implantação que priorizam a segurança
- **🚧 Faixa de status do workshop**: Faixa profissional em HTML indicando o status de desenvolvimento do workshop
  - Design em degradê com indicadores de construção para comunicar claramente aos usuários
  - Data da última atualização para garantir transparência
  - Design responsivo para dispositivos móveis de todos os tipos

#### Aprimorado
- **Segurança da infraestrutura**: Funcionalidade de prévia integrada em toda a documentação de implantação
- **Validação pré-implantação**: Os scripts automatizados agora incluem testes de prévia da infraestrutura
- **Fluxo de trabalho do desenvolvedor**: Sequências de comandos atualizadas para incluir a prévia como prática recomendada
- **Experiência do workshop**: Expectativas claras para os usuários sobre o status de desenvolvimento do conteúdo

#### Alterado
- **Práticas recomendadas de implantação**: O fluxo de trabalho que prioriza a prévia agora é a abordagem recomendada
- **Fluxo da documentação**: A validação da infraestrutura foi antecipada no processo de aprendizagem
- **Apresentação do workshop**: Comunicação profissional do status com cronograma de desenvolvimento claro

#### Aprimorado
- **Abordagem que prioriza a segurança**: Agora é possível validar as alterações na infraestrutura antes da implantação
- **Colaboração em equipe**: Os resultados da prévia podem ser compartilhados para análise e aprovação
- **Consciência de custos**: Melhor compreensão dos custos dos recursos antes do provisionamento
- **Mitigação de riscos**: Redução de falhas de implantação por meio de validação antecipada

#### Implementação técnica
- **Integração entre documentos**: Recurso de prévia documentado em 4 arquivos principais
- **Padrões de comando**: Sintaxe e exemplos consistentes em toda a documentação
- **Integração das práticas recomendadas**: Prévia incluída nos fluxos de validação e scripts
- **Indicadores visuais**: Destaques claros do novo recurso para facilitar sua descoberta

#### Infraestrutura do workshop
- **Comunicação de status**: Faixa profissional em HTML com estilo em degradê
- **Experiência do usuário**: Status de desenvolvimento claro evita confusão
- **Apresentação profissional**: Mantém a credibilidade do repositório e define as expectativas
- **Transparência do cronograma**: Data de última atualização em outubro de 2025 para garantir transparência

### [v3.3.0] - 2025-09-24

#### Materiais aprimorados para o workshop e experiência de aprendizagem interativa
**Esta versão apresenta materiais abrangentes para o workshop, com guias interativos no navegador e trilhas de aprendizagem estruturadas.**

#### Adicionado
- **🎥 Guia interativo do workshop**: Experiência de workshop no navegador com capacidade de pré-visualização do MkDocs
- **📝 Instruções estruturadas do workshop**: Trilha de aprendizagem guiada em 7 etapas, da descoberta à personalização
  - 0-Introdução: visão geral e configuração do workshop
  - 1-Selecionar-modelo-de-IA: descoberta e processo de seleção de modelos
  - 2-Validar-modelo-de-IA: procedimentos de implantação e validação
  - 3-Analisar-modelo-de-IA: compreensão da arquitetura do modelo
  - 4-Configurar-modelo-de-IA: configuração e personalização
  - 5-Personalizar-modelo-de-IA: modificações avançadas e iterações
  - 6-Desmontar-infraestrutura: limpeza e gerenciamento de recursos
  - 7-Conclusão: resumo e próximas etapas
- **🛠Ferramentas do workshop**: Configuração do MkDocs com o tema Material para uma experiência de aprendizagem aprimorada
- **🎯 Trilha de aprendizagem prática**: Metodologia em 3 etapas (Descoberta → Implantação → Personalização)
- **📱 Integração com GitHub Codespaces**: Configuração integrada do ambiente de desenvolvimento

#### Aprimorado
- **Laboratório de workshop de IA**: Expandido para oferecer uma experiência de aprendizagem estruturada e abrangente de 2 a 3 horas
- **Documentação do workshop**: Apresentação profissional com navegação e recursos visuais
- **Progressão de aprendizagem**: Orientação clara, passo a passo, da seleção de modelos à implantação em produção
- **Experiência do desenvolvedor**: Ferramentas integradas para fluxos de trabalho de desenvolvimento simplificados

#### Aprimorado
- **Acessibilidade**: Interface no navegador com pesquisa, recurso de cópia e alternância de tema
- **Aprendizagem no próprio ritmo**: Estrutura flexível do workshop que acomoda diferentes ritmos de aprendizagem
- **Aplicação prática**: Cenários reais de implantação de modelos de IA
- **Integração com a comunidade**: Integração com o Discord para suporte e colaboração no workshop

#### Recursos do workshop
- **Pesquisa integrada**: Pesquisa rápida por palavras-chave e descoberta de aulas
- **Copiar blocos de código**: Funcionalidade de copiar ao passar o cursor em todos os exemplos de código
- **Alternar tema**: Escuro/suporte ao modo claro para diferentes preferências
- **Recursos visuais**: Capturas de tela e diagramas para facilitar a compreensão
- **Integração da ajuda**: Acesso direto ao Discord para suporte da comunidade

### [v3.2.0] - 2025-09-17

#### Reestruturação significativa da navegação e sistema de aprendizagem baseado em capítulos
**Esta versão apresenta uma estrutura de aprendizagem abrangente baseada em capítulos, com navegação aprimorada em todo o repositório.**

#### Adicionado
- **📚 Sistema de aprendizagem baseado em capítulos**: Curso inteiro reestruturado em 8 capítulos de aprendizagem progressiva
  - Capítulo 1: Fundamentos e início rápido (⭐ - 30 a 45 min)
  - Capítulo 2: Desenvolvimento com IA em primeiro lugar (⭐⭐ - 1 a 2 horas)
  - Capítulo 3: Configuração e autenticação (⭐⭐ - 45 a 60 min)
  - Capítulo 4: Infraestrutura como código e implantação (⭐⭐⭐ - 1 a 1,5 hora)
  - Capítulo 5: Soluções de IA multiagente (⭐⭐⭐⭐ - 2 a 3 horas)
  - Capítulo 6: Validação e planejamento pré-implantação (⭐⭐ - 1 hora)
  - Capítulo 7: Solução de problemas e depuração (⭐⭐ - 1 a 1,5 hora)
  - Capítulo 8: Padrões de produção e empresariais (⭐⭐⭐⭐ - 2 a 3 horas)
- **📚 Sistema abrangente de navegação**: Cabeçalhos e rodapés de navegação consistentes em toda a documentação
- **🎯 Acompanhamento do progresso**: Lista de verificação de conclusão do curso e sistema de validação do aprendizado
- **🗺️ Orientação sobre o percurso de aprendizagem**: Pontos de entrada claros para diferentes níveis de experiência e objetivos
- **🔗 Navegação por referências cruzadas**: Capítulos relacionados e pré-requisitos claramente vinculados

#### Aprimorado
- **Estrutura do README**: Transformado em uma plataforma de aprendizagem estruturada, organizada por capítulos
- **Navegação da documentação**: Todas as páginas agora incluem o contexto do capítulo e orientações de progressão
- **Organização de modelos**: Exemplos e modelos associados aos capítulos de aprendizagem apropriados
- **Integração de recursos**: Folhas de consulta rápida, perguntas frequentes e guias de estudo conectados aos capítulos relevantes
- **Integração de workshops**: Laboratórios práticos associados aos objetivos de aprendizagem de vários capítulos

#### Alterado
- **Progressão da aprendizagem**: A documentação linear deu lugar a uma aprendizagem flexível baseada em capítulos
- **Posicionamento da configuração**: Guia de configuração reposicionado como Capítulo 3 para melhorar o fluxo de aprendizagem
- **Integração de conteúdo de IA**: Melhor integração de conteúdo específico de IA em toda a jornada de aprendizagem
- **Conteúdo de produção**: Padrões avançados consolidados no Capítulo 8 para estudantes corporativos

#### Melhorado
- **Experiência do usuário**: Trilhas de navegação claras e indicadores de progressão dos capítulos
- **Acessibilidade**: Padrões de navegação consistentes para facilitar a exploração do curso
- **Apresentação profissional**: Estrutura de curso no estilo universitário, adequada para treinamento acadêmico e corporativo
- **Eficiência do aprendizado**: Menos tempo para encontrar conteúdo relevante graças à organização aprimorada

#### Implementação técnica
- **Cabeçalhos de navegação**: Navegação padronizada por capítulos em mais de 40 arquivos de documentação
- **Navegação no rodapé**: Orientações consistentes de progressão e indicadores de conclusão dos capítulos
- **Links cruzados**: Sistema abrangente de links internos que conecta conceitos relacionados
- **Mapeamento de capítulos**: Modelos e exemplos claramente associados aos objetivos de aprendizagem

#### Aprimoramento do guia de estudos
- **📚 Objetivos de aprendizagem abrangentes**: Guia de estudos reestruturado para se alinhar ao sistema de 8 capítulos
- **🎯 Avaliação baseada em capítulos**: Cada capítulo inclui objetivos de aprendizagem específicos e exercícios práticos
- **📋 Acompanhamento do progresso**: Cronograma semanal de aprendizagem com resultados mensuráveis e listas de verificação de conclusão
- **❓ Perguntas de avaliação**: Perguntas de validação de conhecimento para cada capítulo, com resultados profissionais
- **🛠️ Exercícios práticos**: Atividades práticas com cenários reais de implantação e solução de problemas
- **📊 Progressão de habilidades**: Progressão clara de conceitos básicos a padrões empresariais, com foco no desenvolvimento profissional
- **🎓 Estrutura de certificação**: Resultados de desenvolvimento profissional e sistema de reconhecimento da comunidade
- **⏱️ Gerenciamento de cronograma**: Plano estruturado de aprendizagem de 10 semanas com validação de marcos

### [v3.1.0] - 2025-09-17

#### Soluções aprimoradas de IA multiagente
**Esta versão aprimora a solução de varejo multiagente com nomes de agentes mais claros e documentação melhorada.**

#### Alterado
- **Terminologia multiagente**: “Agente Cora” substituído por “Agente do cliente” em toda a solução multiagente de varejo para facilitar a compreensão
- **Arquitetura dos agentes**: Toda a documentação, os modelos ARM e os exemplos de código atualizados para usar o nome consistente “Agente do cliente”
- **Exemplos de configuração**: Padrões de configuração de agentes modernizados com convenções de nomenclatura atualizadas
- **Consistência da documentação**: Garantia de que todas as referências usem nomes de agentes profissionais e descritivos

#### Aprimorado
- **Pacote de modelos ARM**: retail-multiagent-arm-template atualizado com referências ao agente do cliente
- **Diagramas de arquitetura**: Diagramas Mermaid atualizados com a nomenclatura revisada dos agentes
- **Exemplos de código**: Classes Python e exemplos de implementação agora usam a nomenclatura CustomerAgent
- **Variáveis de ambiente**: Todos os scripts de implantação atualizados para usar as CUSTOMER_AGENT_NAME convenções

#### Melhorado
- **Experiência do desenvolvedor**: Funções e responsabilidades dos agentes descritas com mais clareza na documentação
- **Prontidão para produção**: Melhor alinhamento com as convenções de nomenclatura empresariais
- **Materiais de aprendizagem**: Nomes de agentes mais intuitivos para fins educacionais
- **Usabilidade dos modelos**: Compreensão simplificada das funções dos agentes e dos padrões de implantação

#### Detalhes técnicos
- Diagramas Mermaid de arquitetura atualizados com referências a CustomerAgent
- Nomes de classes CoraAgent substituídos por CustomerAgent nos exemplos de Python
- Configurações JSON dos modelos ARM modificadas para usar o tipo de agente “customer”
- Variáveis de ambiente atualizadas de CORA_AGENT_* para padrões CUSTOMER_AGENT_* padrões
- Todos os comandos de implantação e as configurações de contêiner atualizados

### [v3.0.0] - 2025-09-12

#### Mudanças significativas — foco em desenvolvedores de IA e integração com o Microsoft Foundry
**Esta versão transforma o repositório em um recurso abrangente de aprendizagem com foco em IA e integração com o Microsoft Foundry.**

#### Adicionado
- **🤖 Percurso de aprendizagem com foco em IA**: Reestruturação completa que prioriza desenvolvedores e engenheiros de IA
- **Guia de integração com o Microsoft Foundry**: Documentação abrangente para conectar o AZD aos serviços do Microsoft Foundry
- **Padrões de implantação de modelos de IA**: Guia detalhado sobre seleção de modelos, configuração e estratégias de implantação em produção
- **Laboratório de workshop de IA**: Workshop prático de 2 a 3 horas para converter aplicativos de IA em soluções implantáveis com AZD
- **Melhores práticas de IA em produção**: Padrões prontos para empresas para dimensionar, monitorar e proteger cargas de trabalho de IA
- **Guia de solução de problemas específico de IA**: Solução de problemas abrangente para Microsoft Foundry Models, Cognitive Services e problemas de implantação de IA
- **Galeria de modelos de IA**: Coleção em destaque de modelos do Microsoft Foundry com classificações de complexidade
- **Materiais do workshop**: Estrutura completa do workshop, com laboratórios práticos e materiais de referência

#### Aprimorado
- **Estrutura do README**: Foco em desenvolvedores de IA, com dados de interesse da comunidade de 45% provenientes do Discord do Microsoft Foundry
- **Percursos de aprendizagem**: Jornada dedicada a desenvolvedores de IA, além dos percursos tradicionais para estudantes e engenheiros de DevOps
- **Recomendações de modelos**: Modelos de IA em destaque, incluindo azure-search-openai-demo, contoso-chat e openai-chat-app-quickstart
- **Integração com a comunidade**: Suporte aprimorado da comunidade no Discord, com canais e discussões específicos de IA

#### Foco em segurança e produção
- **Padrões de identidade gerenciada**: Configurações de autenticação e segurança específicas para IA
- **Otimização de custos**: Rastreamento do uso de tokens e controles de orçamento para cargas de trabalho de IA
- **Implantação multirregional**: Estratégias para implantação global de aplicativos de IA
- **Monitoramento de desempenho**: Métricas específicas de IA e integração com o Application Insights

#### Qualidade da documentação
- **Estrutura linear do curso**: Progressão lógica dos padrões para implantação de IA, do nível iniciante ao avançado
- **URLs validadas**: Todos os links para repositórios externos foram verificados e estão acessíveis
- **Referência completa**: Todos os links da documentação interna foram validados e estão funcionando
- **Pronto para produção**: Padrões de implantação empresarial com exemplos do mundo real

### [v2.0.0] - 2025-09-09

#### Mudanças significativas — reestruturação do repositório e aprimoramento profissional
**Esta versão representa uma revisão significativa da estrutura do repositório e da apresentação do conteúdo.**

#### Adicionado
- **Estrutura de aprendizagem organizada**: Todas as páginas de documentação agora incluem seções de introdução, objetivos de aprendizagem e resultados de aprendizagem
- **Sistema de navegação**: Adicionados links para a aula anterior/e para a próxima aula em toda a documentação, orientando a progressão do aprendizado
- **Guia de estudos**: study-guide.md abrangente, com objetivos de aprendizagem, exercícios práticos e materiais de avaliação
- **Apresentação profissional**: Todos os ícones de emoji removidos para melhorar a acessibilidade e a aparência profissional
- **Estrutura de conteúdo aprimorada**: Organização e fluxo dos materiais de aprendizagem aprimorados

#### Alterado
- **Formato da documentação**: Toda a documentação padronizada com uma estrutura consistente e focada na aprendizagem
- **Fluxo de navegação**: Progressão lógica implementada em todos os materiais de aprendizagem
- **Apresentação do conteúdo**: Elementos decorativos removidos em favor de uma formatação clara e profissional
- **Estrutura dos links**: Todos os links internos atualizados para oferecer suporte ao novo sistema de navegação

#### Melhorado
- **Acessibilidade**: Dependências de emojis removidas para melhorar a compatibilidade com leitores de tela
- **Aparência profissional**: Apresentação limpa, em estilo acadêmico, adequada à aprendizagem empresarial
- **Experiência de aprendizagem**: Abordagem estruturada, com objetivos e resultados claros para cada aula
- **Organização do conteúdo**: Fluxo lógico aprimorado e conexão entre tópicos relacionados

### [v1.0.0] - 2025-09-09

#### Versão inicial — repositório abrangente de aprendizagem do AZD

#### Adicionado
- **Estrutura principal da documentação**
  - Série completa de guias para começar
  - Documentação abrangente de implantação e provisionamento
  - Recursos detalhados para solução de problemas e guias de depuração
  - Ferramentas e procedimentos de validação pré-implantação

- **Módulo de introdução**
  - Noções básicas de AZD: conceitos e terminologia fundamentais
  - Guia de instalação: instruções de configuração específicas para cada plataforma
  - Guia de configuração: configuração do ambiente e autenticação
  - Tutorial do primeiro projeto: aprendizagem prática passo a passo

- **Módulo de implantação e provisionamento**
  - Guia de implantação: documentação completa do fluxo de trabalho
  - Guia de provisionamento: infraestrutura como código com Bicep
  - Melhores práticas para implantações em produção
  - Padrões de arquitetura com vários serviços

- **Módulo de validação pré-implantação**
  - Planejamento de capacidade: validação da disponibilidade de recursos do Azure
  - Seleção de SKU: orientação abrangente sobre níveis de serviço
  - Verificações preliminares: scripts de validação automatizados (PowerShell e Bash)
  - Ferramentas de estimativa de custos e planejamento de orçamento

- **Módulo de solução de problemas**
  - Problemas comuns: problemas frequentes e suas soluções
  - Guia de depuração: metodologias sistemáticas de solução de problemas
  - Técnicas e ferramentas avançadas de diagnóstico
  - Monitoramento e otimização de desempenho

- **Recursos e referências**
  - Folha de consulta de comandos: referência rápida dos comandos essenciais
  - Glossário: definições abrangentes de termos e siglas
  - Perguntas frequentes: respostas detalhadas às dúvidas mais comuns
  - Links para recursos externos e conexões com a comunidade

- **Exemplos e modelos**
  - Exemplo de aplicativo Web simples
  - Modelo de implantação de site estático
  - Configuração de aplicativo em contêiner
  - Padrões de integração com bancos de dados
  - Exemplos de arquitetura de microsserviços
  - Implementações de funções sem servidor

#### Recursos
- **Suporte multiplataforma**: Guias de instalação e configuração para Windows, macOS e Linux
- **Vários níveis de habilidade**: Conteúdo desenvolvido para estudantes e desenvolvedores profissionais
- **Foco na prática**: Exemplos práticos e cenários do mundo real
- **Cobertura abrangente**: De conceitos básicos a padrões empresariais avançados
- **Abordagem que prioriza a segurança**: Melhores práticas de segurança integradas em todo o conteúdo
- **Otimização de custos**: Orientações para implantações econômicas e gerenciamento de recursos

#### Qualidade da documentação
- **Exemplos detalhados de código**: Exemplos de código práticos e testados
- **Instruções passo a passo**: Orientações claras e práticas
- **Tratamento abrangente de erros**: Solução de problemas comuns
- **Integração de melhores práticas**: Padrões e recomendações do setor
- **Compatibilidade de versões**: Atualizado com os serviços mais recentes do Azure e os recursos do azd

## Aprimoramentos futuros planejados

### Versão 3.1.0 (Planejado)
#### Expansão da plataforma de IA
- **Suporte a vários modelos**: Padrões de integração para Hugging Face, Azure Machine Learning e modelos personalizados
- **Frameworks de agentes de IA**: Modelos para implantações com LangChain, Semantic Kernel e AutoGen
- **Padrões avançados de RAG**: Opções de bancos de dados vetoriais além do Azure AI Search (Pinecone, Weaviate etc.)
- **Observabilidade de IA**: Monitoramento aprimorado do desempenho dos modelos, do uso de tokens e da qualidade das respostas

#### Experiência do desenvolvedor
- **Extensão do VS Code**: Experiência integrada de desenvolvimento com AZD e Microsoft Foundry
- **Integração com o GitHub Copilot**: Geração de modelos AZD com auxílio de IA
- **Tutoriais interativos**: Exercícios práticos de programação com validação automatizada para cenários de IA
- **Conteúdo em vídeo**: Tutoriais em vídeo complementares para estudantes visuais, com foco em implantações de IA

### Versão 4.0.0 (Planejado)
#### Padrões empresariais de IA
- **Estrutura de governança**: Governança de modelos de IA, conformidade e trilhas de auditoria
- **IA multilocatário**: Padrões para atender vários clientes com serviços de IA isolados
- **Implantação de IA na borda**: Integração com Azure IoT Edge e instâncias de contêiner
- **IA em nuvem híbrida**: Padrões de implantação multicloud e híbrida para cargas de trabalho de IA

#### Recursos avançados
- **Automação de pipelines de IA**: Integração de MLOps com pipelines do Azure Machine Learning
- **Segurança avançada**: Padrões de confiança zero, pontos de extremidade privados e proteção avançada contra ameaças
- **Otimização de desempenho**: Estratégias avançadas de ajuste e dimensionamento para aplicativos de IA de alto desempenho
- **Distribuição global**: Padrões de entrega de conteúdo e cache de borda para aplicativos de IA

### Versão 3.0.0 (Planejado) - Substituído pela versão atual
#### Adições propostas — agora implementadas na v3.0.0
- ✅ **Conteúdo com foco em IA**: Integração abrangente com o Microsoft Foundry (Concluído)
- ✅ **Tutoriais interativos**: Laboratório prático de workshop de IA (Concluído)
- ✅ **Módulo de segurança avançada**: Padrões de segurança específicos para IA (Concluído)
- ✅ **Otimização de desempenho**: estratégias de ajuste de cargas de trabalho de IA (Concluído)

### Versão 2.1.0 (Planejado) - Parcialmente implementado na v3.0.0
#### Pequenos aprimoramentos — alguns concluídos nesta versão
- ✅ **Exemplos adicionais**: cenários de implantação com foco em IA (Concluído)
- ✅ **Perguntas frequentes ampliadas**: perguntas e solução de problemas específicos de IA (Concluído)
- **Integração de ferramentas**: guias aprimorados de integração com IDEs e editores
- ✅ **Expansão do monitoramento**: padrões de monitoramento e alertas específicos de IA (Concluído)

#### Ainda planejado para versões futuras
- **Documentação compatível com dispositivos móveis**: design responsivo para aprendizado em dispositivos móveis
- **Acesso offline**: pacotes de documentação para download
- **Integração aprimorada com IDEs**: extensão do VS Code para fluxos de trabalho AZD + IA
- **Painel da comunidade**: métricas da comunidade em tempo real e acompanhamento de contribuições

## Como contribuir com o changelog

### Relatar alterações
Ao contribuir com este repositório, inclua nos registros de alterações:

1. **Número da versão**: seguindo o versionamento semântico (major.minor.patch)
2. **Data**: data da versão ou atualização no formato YYYY-MM-DD
3. **Categoria**: Adicionado, Alterado, Descontinuado, Removido, Corrigido, Segurança
4. **Descrição clara**: descrição concisa do que foi alterado
5. **Avaliação de impacto**: como as alterações afetam os usuários atuais

### Categorias de alterações

#### Adicionado
- novos recursos, seções de documentação ou funcionalidades
- novos exemplos, modelos ou recursos de aprendizagem
- ferramentas, scripts ou utilitários adicionais

#### Alterado
- modificações em funcionalidades ou documentação existentes
- atualizações para melhorar a clareza ou a precisão
- reestruturação do conteúdo ou da organização

#### Descontinuado
- recursos ou abordagens que estão sendo retirados gradualmente
- seções da documentação programadas para remoção
- métodos para os quais existem alternativas melhores

#### Removido
- recursos, documentação ou exemplos que não são mais relevantes
- informações desatualizadas ou abordagens obsoletas
- conteúdo redundante ou consolidado

#### Corrigido
- correções de erros na documentação ou no código
- resolução de problemas ou questões relatados
- melhorias na precisão ou na funcionalidade

#### Segurança
- melhorias ou correções relacionadas à segurança
- atualizações das práticas recomendadas de segurança
- resolução de vulnerabilidades de segurança

### Diretrizes de versionamento semântico

#### Versão principal (X.0.0)
- alterações incompatíveis que exigem uma ação do usuário
- reestruturação significativa do conteúdo ou da organização
- alterações que modificam a abordagem ou a metodologia fundamentais

#### Versão secundária (X.Y.0)
- novos recursos ou adições de conteúdo
- aprimoramentos que mantêm a compatibilidade com versões anteriores
- exemplos, ferramentas ou recursos adicionais

#### Versão de patch (X.Y.Z)
- correções de bugs e erros
- pequenas melhorias no conteúdo existente
- esclarecimentos e pequenos aprimoramentos

## Comentários e sugestões da comunidade

Incentivamos ativamente os comentários da comunidade para aprimorar este recurso de aprendizagem:

### Como enviar comentários
- **Problemas no GitHub**: relate problemas ou sugira melhorias (comentários sobre questões específicas de IA são bem-vindos)
- **Discussões no Discord**: compartilhe ideias e interaja com a comunidade Microsoft Foundry
- **Pull requests**: contribua com melhorias diretamente no conteúdo, especialmente em modelos e guias de IA
- **Discord do Microsoft Foundry**: Participe do #canal do Azure para discussões sobre AZD + IA
- **Fóruns da comunidade**: participe de discussões mais amplas para desenvolvedores do Azure

### Categorias de comentários
- **Precisão do conteúdo de IA**: correções nas informações sobre integração e implantação de serviços de IA
- **Experiência de aprendizagem**: sugestões para aprimorar o fluxo de aprendizagem para desenvolvedores de IA
- **Conteúdo de IA ausente**: solicitações de modelos, padrões ou exemplos adicionais de IA
- **Acessibilidade**: melhorias para atender a diversas necessidades de aprendizagem
- **Integração de ferramentas de IA**: sugestões para integrar melhor os fluxos de trabalho de desenvolvimento de IA
- **Padrões de IA para produção**: solicitações de padrões de implantação de IA empresarial

### Compromisso de resposta
- **Resposta a problemas**: em até 48 horas para problemas relatados
- **Solicitações de recursos**: avaliação em até uma semana
- **Contribuições da comunidade**: análise em até uma semana
- **Problemas de segurança**: prioridade imediata com resposta acelerada

## Cronograma de manutenção

### Atualizações regulares
- **Revisões mensais**: precisão do conteúdo e validação de links
- **Atualizações trimestrais**: adições e melhorias importantes no conteúdo
- **Revisões semestrais**: reestruturação e aprimoramento abrangentes
- **Versões anuais**: atualizações de versão principal com melhorias significativas

### Monitoramento e garantia de qualidade
- **Testes automatizados**: validação regular de exemplos de código e links
- **Integração dos comentários da comunidade**: incorporação regular das sugestões dos usuários
- **Atualizações tecnológicas**: alinhamento com os serviços mais recentes do Azure e as versões do azd
- **Auditorias de acessibilidade**: revisão regular dos princípios de design inclusivo

## Política de suporte a versões

### Suporte à versão atual
- **Versão principal mais recente**: suporte completo com atualizações regulares
- **Versão principal anterior**: atualizações de segurança e correções críticas por 12 meses
- **Versões legadas**: somente suporte da comunidade, sem atualizações oficiais

### Orientações para migração
Quando são lançadas versões principais, fornecemos:
- **Guias de migração**: instruções de transição passo a passo
- **Observações sobre compatibilidade**: detalhes sobre alterações incompatíveis
- **Suporte a ferramentas**: scripts ou utilitários para ajudar na migração
- **Suporte da comunidade**: fóruns dedicados a dúvidas sobre migração

---

**Navegação**
- **Lição anterior**: [Guia de estudo](resources/study-guide.md)
- **Próxima lição**: Voltar para [README principal](README.md)

**Mantenha-se atualizado**: Acompanhe este repositório para receber notificações sobre novos lançamentos e atualizações importantes dos materiais de aprendizagem.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->