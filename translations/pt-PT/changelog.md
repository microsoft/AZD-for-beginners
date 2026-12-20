# Registo de alterações - AZD para principiantes

## Introdução

Este registo de alterações documenta todas as alterações, atualizações e melhorias relevantes ao repositório AZD para principiantes. Seguimos os princípios do controlo semântico de versões e mantemos este registo para ajudar os utilizadores a compreender o que mudou entre versões.

## Objetivos de aprendizagem

Ao consultar este registo de alterações, poderá:
- Manter-se a par das novas funcionalidades e dos novos conteúdos
- Compreender as melhorias introduzidas na documentação existente
- Acompanhar as correções de erros e outras correções para garantir a precisão
- Acompanhar a evolução dos materiais de aprendizagem ao longo do tempo

## Resultados de aprendizagem

Depois de consultar as entradas do registo de alterações, poderá:
- Identificar novos conteúdos e recursos de aprendizagem disponíveis
- Compreender que secções foram atualizadas ou melhoradas
- Planear o seu percurso de aprendizagem com base nos materiais mais recentes
- Contribuir com comentários e sugestões para futuras melhorias

## Histórico de versões

### [Unreleased] - 2026-12-10

#### Modernização e verificação de exemplos
- Registada a versão do azd **1.40.2**, as dependências atuais das aplicações locais e a diferença entre a versão atual do núcleo e a versão mínima do pacote Foundry.
- Modernizadas as quatro aplicações locais e verificado o respetivo comportamento documentado com Azure: CRUD em Flask, pedidos ao gateway/de produtos e telemetria correlacionada, persistência SQL com a identidade gerida correta e chat sem palavra-passe com histórico de conversas.
- Corrigida a versão do modelo/de retalho/e os valores predefinidos de SKU; adicionado um verificador sintético de inferência baseado em Entra com salvaguardas para respostas completas, respostas exatas, formato de embeddings, redirecionamentos e erros privados. Onze regressões de retalho são executadas sem credenciais do Azure no CI da documentação.
- Criada a imagem completa das funcionalidades do contentor de desenvolvimento Bookworm e corrigidos problemas com as funcionalidades do Docker, a instalação opcional de pacotes Node e a inclusão do Azure CLI.
- Fixadas dez referências a repositórios externos e documentados os resultados dos 20 componentes: quatro imagens, duas compilações de C# API e cinco verificações de compilação de módulos Java/concluídas; nove unidades continuam bloqueadas.

#### Documentação e percurso de aprendizagem
- Ligado o [registo de validação de exemplo](examples/VALIDATION.md) a partir dos pontos de entrada do curso e dos capítulos, mantendo as revisões históricas dos capítulos separadas das verificações dos exemplos executadas recentemente.
- Atualizados o [guia de estudo](resources/study-guide.md) e os guias de início rápido para principiantes para utilizarem o exemplo Flask mantido, em vez dos modelos de tarefas arquivados.
- Distinguidas as aplicações locais executáveis, os marcadores de posição de retalho, as compilações de código-fonte externo, a inferência de modelos e o trabalho de preparação para produção.
- Documentados cinco planos de implementação externos distintos, entradas apenas sintéticas, autenticação sem palavra-passe e responsabilidade explícita pela limpeza.

#### Limitações e privacidade
- O aprovisionamento completo de retalho em várias regiões continua bloqueado pela capacidade do serviço e por uma restrição de aprovisionamento do lado do serviço. A inferência de embeddings do inventário foi concluída com êxito,/mas não certifica a aplicação de retalho completa.
- A criação predefinida do contentor de desenvolvimento encontrou falhas TLS no PyPI público; o percurso explícito através de um mirror com certificado verificado foi bem-sucedido. O runtime privilegiado Docker-in-Docker e o arranque interativo do Codespaces não foram testados.
- As verificações de compilação externas utilizaram código-fonte público limpo, assinalando explicitamente os meios de transporte de pacotes públicos alternativos; não foram utilizadas implementações na cloud externas, dados privados, chaves de API armazenadas ou palavras-passe.
- Os registos públicos omitem identificadores privados de contas e de recursos, valores de endpoint, despejos de ambiente, tokens, resultados de modelos e vetores./As referências arquivadas e as entradas mais antigas do registo de alterações são históricas, não recomendações atuais de implementação.
- A limpeza de retalho aprovada separadamente foi concluída, tendo sido verificada explicitamente a ausência do grupo de recursos. O grupo Foundry dedicado ao chat continua presente e retido; os grupos temporários originais e o grupo de recurso alternativo não utilizado estão ausentes. Não foi reenviada qualquer operação de eliminação e não foram eliminados recursos não relacionados nem purgados dados eliminados temporariamente.

### [v3.25.0] - 2026-11-09

#### A extensão Microsoft Foundry 1.0 está agora disponível em geral

O pacote `microsoft.foundry` 1.0 está **disponível em geral**, conforme anunciado a [5 de novembro de 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). O curso ensina agora o fluxo de trabalho da versão GA disponibilizada, não uma versão futura. Comece a utilizar o AZD **1.37.0 ou posterior** e `azd ext install microsoft.foundry`.

#### Disponível nesta atualização do curso
- As orientações em inglês utilizam o pacote GA como percurso de instalação predefinido e explicam as sete extensões do núcleo, cada uma com controlo de versões independente.
- Um [tutorial sobre agentes alojados](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) abrange o exemplo da API Responses do Python Agent Framework a montante, a versão atual do uv, Python 3.13 ou posterior, a seleção de projetos novos e existentes, a reutilização de modelos e a revisão de/A seleção de projetos novos e existentes, a reutilização de modelos e a revisão de `azure.yaml`.
- O fluxo de trabalho do local para a cloud abrange testes com o Agent Inspector, custos de chamadas a modelos com Azure, compilações remotas de código, invocação da implementação, rastreio na cloud, pré-visualização da implementação, registos e diagnósticos.
- As orientações de avaliação separadas abrangem a geração e revisão de conjuntos de dados,/critérios de avaliação, a configuração de uma avaliação com nome, o registo de recursos e a inspeção dos resultados. As instruções de otimização da avaliação mais antigas/continuam a fazer parte do histórico de migração, não constituindo a base da versão atual.
- Orientações de CI/CD do Foundry incluem a instalação da extensão no executor, a implementação autenticada, o acesso aos recursos de avaliação/e um controlo de qualidade explícito.
- As orientações de limpeza distinguem projetos Foundry criados de novo dos reutilizados. O workshop liga ao exercício GA separado, sem substituir os testes específicos do exemplo.
- A navegação do curso, os objetivos de aprendizagem, os pré-requisitos de configuração, a folha de consulta rápida, as FAQ e o guia de estudo refletem o fluxo de trabalho GA. As traduções geradas não são editadas manualmente.

#### Âmbito da revisão
- Com base no anúncio GA, nas orientações associadas do Microsoft Learn e na configuração do exemplo a montante. Não foram efetuados aprovisionamentos ativos do Azure, implementações, invocações de modelos ou avaliações.
- A disponibilidade GA do pacote não implica a disponibilidade GA de todas as funcionalidades opcionais, extensões independentes ou SDK, nem certifica a adequação dos exemplos para produção.

### [v3.24.0]- 2026-11-04

#### Corrigido
- Corrigida a navegação do curso em inglês, os caminhos de páginas movidas, as âncoras em falta e as referências externas obsoletas, incluindo a ligação do Capítulo 2 ao guia de IA para produção.
- Orientações atuais revistas tendo em conta as versões publicadas AZD 1.37.2, agents 1.0.0-beta.23 e evaluations 1.0.0-beta.2. Documentada separadamente a migração da configuração do `azd ai eval` fluxo de trabalho e da otimização.
- Corrigidos argumentos de CLI não suportados, limites de autenticação, orientações para segredos em ambiente de texto simples,/atualizações de infraestrutura, configuração de modelos e exemplos de recuperação destrutiva.
- Workshop atualizado de acordo com o exemplo atual de AI Agents, incluindo hooks reais, entradas de configuração, testes de avaliação, pontos de entrada para red teaming e observabilidade.
- Corrigidas afirmações sobre a implementação de exemplos e resolvidos problemas relacionados com a aplicação e a/infraestrutura/da respetiva configuração. O material sobre a arquitetura de retalho é claramente distinguido de uma aplicação funcional completa.
- Restaurada a matriz de linguagens do CodeQL, selecionado o Node.js 24 suportado para o contentor de desenvolvimento e alterados os validadores de configuração para comunicarem comandos de versão que falharam.

#### Adicionado
- um verificador de âncoras de ligações offline, apenas em inglês/com testes de regressão e um fluxo de trabalho de documentação que também compila o workshop em modo estrito. As traduções geradas e as imagens traduzidas são excluídas.

#### Âmbito da validação
- As verificações de código-fonte, sintaxe, configuração, comportamento local e ligações de rede não comprovam a possibilidade de implementação ativa no Azure, quotas, RBAC, disponibilidade regional de modelos, faturação, conformidade de segurança ou preparação para produção.
- As entradas mais antigas abaixo são registos históricos, não instruções atuais de comandos ou versões.

### [v3.23.0] - 2026-07-13

#### Atualização do AZD 1.27.1: atualização das versões de referência
**Esta versão volta a validar o curso em relação à `azd` `1.27.1` (versão estável mais recente de julho de 2026) e à extensão de agentes de IA em pré-visualização atual `azure.ai.agents` `1.0.0-beta.5`, atualizando todos os avisos «validado em relação a» após as versões 1.26.0, 1.27.0 e 1.27.1.**

#### Alterações
- **✅ Referência de validação atualizada** de `azd 1.25.6` (junho de 2026) para `azd 1.27.1` (julho de 2026) no README raiz, em todos os README dos capítulos, na lição sobre contentores de desenvolvimento do Capítulo 1 (incluindo exemplos com versões fixas), na lição sobre modelos personalizados do Capítulo 4, na lição sobre vários agentes do Capítulo 5 e na documentação do workshop
- **🤖 Referência do Capítulo 2 atualizada** de `azd 1.23.12` (março de 2026) para `azd 1.27.1` em todo o conteúdo `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`, e `microsoft-foundry-integration.md`datas das notas de validação atualizadas para 2026-07-13
- **🧩 Versão da extensão de agentes de IA atualizada** de `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` para a versão atual `1.0.0-beta.5` no README do Capítulo 2 e `agents.md`
- **🧪 Exemplo de validação do workshop** (`azd version` resultado) atualizado para `1.27.1`

#### Notas sobre versões relevantes do azd (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Suporte para Go no Azure Functions com Flex Consumption, `azd config sub-filter` filtros de subscrição por inquilino e pacotes de extensão autónomos (`azd x pack --bundle`), e `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Modelação de projetos do Azure AI Foundry/e de agentes diretamente em `azure.yaml` (inicialização sem Bicep/nem Terraform), suporte para implementação de contentores no App Service (`host: appservice` + `language: docker`), `-s/--source` diretamente para `azd extension` comandos e `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` argumento para `azd extension install`, modelos preteridos excluídos do catálogo/por predefinição nos pedidos de quota, além de várias correções de erros

#### Ficheiros atualizados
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

#### Preenchimento de lacunas para principiantes #2: Criação de modelos, contentores de desenvolvimento, Pulumi, Azure DevOps, principais de serviço e muito mais
**Esta versão preenche as lacunas intermédias restantes identificadas pela análise azd-coverage: como criar e publicar o seu próprio modelo, ambientes reproduzíveis de contentores de desenvolvimento e/Codespaces, o fornecedor de infraestrutura Pulumi, um tutorial de CI/CD do Azure DevOps, autenticação de principais de serviço, orientações para a seleção de anfitriões, (AKS/Spring Apps), `azd restore`/`azd package` explicações, tratamento de erros de hooks e práticas de ambientes partilhados/em equipa.**

#### Adicionado
- **🧱 Nova lição do Capítulo 4** `docs/chapter-04-infrastructure/custom-templates.md` — criar o seu próprio modelo azd: estrutura necessária, (`azure.yaml`, `infra/`, `src/`)o `metadata.template` campo, parametrização da infraestrutura com o token de recurso e a `uniqueString()` etiqueta, testes locais com `azd-env-name` e publicação no GitHub, `azd init --template <local-path>`e envio para a galeria Awesome AZD
- **📦 Nova lição do Capítulo 1** `docs/chapter-01-foundation/dev-containers.md` — ambientes azd reproduzíveis com Dev Containers e GitHub Codespaces: um `.devcontainer/devcontainer.json` mínimo, utilizando a funcionalidade oficial `ghcr.io/azure/azure-dev/azd` , funcionalidades específicas das linguagens, `docker-in-docker` para anfitriões de contentores e `azd auth login --use-device-code` para início de sessão remoto
- **🧩 Pulumi com azd** secção em `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, estrutura de pastas do Pulumi, stacks associados a ambientes azd, resultados obrigatórios/etiquetagem e o mesmo fluxo de trabalho `azd up` / `azd down` de
- **🎯 Orientações para a seleção de anfitriões** em `docs/chapter-04-infrastructure/provisioning.md` — uma comparação acessível a principiantes de `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`e `springapp`, com orientações sobre quando escolher AKS ou Azure Spring Apps
- **🛠️ Tutorial de CI do Azure DevOps/CD** em `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, ligação de serviço com federação de identidade de carga de trabalho (OIDC), o `azure-dev.yml`gerado e configuração de grupos de variáveis
- **🔑 Principais de serviço (Padrão 4)** adicionado a `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, `azd auth login` não interativo, com segredo de cliente ou credenciais federadas/OIDC, quando utilizar cada opção e armazenamento seguro de credenciais
- **🪝 Tratamento de erros de hooks** subsecção em `docs/chapter-04-infrastructure/deployment-guide.md` — códigos de saída e `set -e`, `continueOnError`, testes isolados de hooks com `azd hooks run`, shells específicos de cada sistema operativo e `--debug`
- **👥 Equipa e / ambientes partilhados** secção em `docs/chapter-03-configuration/configuration.md` — o que fica em `.azure/`, o que adicionar ao gitignore, ambientes por programador, `azd env list`/`select`e fornecimento de valores de ambiente no CI/CD
- **🧰 `azd restore` e expandidas `azd package`** explicações em `resources/cheat-sheet.md` — restaurando dependências e criando um artefacto pronto para implementação sem o implementar

#### Alterações
- **🧭 Tabela de lições do Capítulo 4** atualizada para incluir a nova lição «Criar o seu próprio modelo» (Lição 3)
- **🧭 Tabela de lições do Capítulo 1** atualizada para incluir a nova lição «Dev Containers e Codespaces» (Lição 5); rodapés de navegação interligados entre `bring-your-own-app.md` e `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Lição prática de preenchimento de lacunas para principiantes: agentes multiagente, «Traga a sua própria aplicação», Terraform e/CD, passo a passo
**Esta versão colmata as maiores lacunas para criar um guia completo para principiantes, adicionando duas novas lições práticas (um percurso guiado implementável com vários agentes e a adição do azd a uma aplicação existente), uma introdução aos hooks para principiantes, uma secção sobre Terraform com azd, um percurso passo a passo por um pipeline do GitHub Actions, uma explicação das novas extensões de pré-visualização e uma lista de verificação explícita para confirmar a implementação.**

#### Adicionado
- **🤝 Nova lição do Capítulo 5** `docs/chapter-05-multi-agent/multi-agent-basics.md` — um percurso totalmente prático e implementável com dois agentes (orquestrador + especialistas) com um modelo real (`contoso-creative-writer`), que aborda quando utilizar vários agentes, o `azd up` fluxo de trabalho, a compreensão dos recursos implementados, o rastreio entre agentes, a personalização e a limpeza
- **📦 Nova lição do Capítulo 1** `docs/chapter-01-foundation/bring-your-own-app.md` — como adicionar o azd a um projeto existente com `azd init` («utilizar o código no diretório atual»), compreender `azure.yaml` e `infra/`, `azd infra generate`, detetar o anfitrião e implementar com `azd up`
- **🌐 Secção sobre Terraform com azd** adicionada a `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` configuração, `.tf` estrutura de pastas, `AZURE_*` saídas obrigatórias e `azd-env-name` etiquetagem, e o mesmo `azd up` / `azd down` fluxo de trabalho (colmata a lacuna existente, em que o suporte para Terraform era referido, mas só era apresentado o Bicep)
- **⚙️ Percurso passo a passo pelo GitHub Actions** em `docs/chapter-08-production/production-ai-practices.md` — desde o repositório GitHub até às implementações automatizadas: `azd pipeline config`, credenciais federadas OIDC (sem segredos armazenados), o ficheiro `azure-dev.yml`gerado e orientações sobre segredos versus variáveis
- **🪝 Introdução para principiantes: «É novo nos hooks?»** em `docs/chapter-04-infrastructure/deployment-guide.md` — o que é um hook, uma tabela das fases dos hooks, um primeiro hook mínimo e a execução manual de hooks com `azd hooks run`
- **✅ "Lista de verificação «Verifique a sua implementação»** adicionada ao Passo 5 de `docs/chapter-01-foundation/first-project.md` — teste de fumo, verificação do ponto final de estado e critérios de sucesso explícitos
- **🧩 Explicação das novas extensões de pré-visualização** `azure.ai.skills` e `azure.ai.connections` (o que são e quando as utilizar) em `docs/chapter-08-production/production-ai-practices.md`

#### Alterações
- **🧭 Tabela de lições do Capítulo 5** corrigida: `multi-agent-basics.md` é agora a Lição 1 (a única lição totalmente prática), indicando claramente que a Lição 2 está no Capítulo 6 e que o cenário de retalho é um projeto de arquitetura, não um modelo implementável com um único comando
- **🧭 Tabela de lições do Capítulo 1** inclui agora a nova lição «Traga a sua própria aplicação» (Lição 4)
- **🔗 Rodapés de navegação** atualizados: `first-project.md` agora tem uma ligação para `bring-your-own-app.md`

#### Corrigido
- **🧱 Colmatada a lacuna de Terraform «referido, mas ausente»** — o curso referia anteriormente o suporte para Terraform sem o apresentar
- **🔀 Corrigidas as ligações cruzadas enganadoras do Capítulo 5** que sugeriam a existência de uma implementação completa com vários agentes, quando só existia um projeto de arquitetura

#### Ficheiros atualizados
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(novo)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(novo)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### Atualização do AZD 1.25.6, comandos completos do ciclo de vida dos agentes e mudança de marca do Aspire
**Esta versão volta a validar o curso com base em `azd` `1.25.6` (junho de 2026) e na `azure.ai.agents` `0.1.40-preview` extensão, expandindo as orientações sobre IA de «criar a estrutura de um agente» para abranger todo o ciclo de vida do agente (testar → avaliar → otimizar → inspecionar → eliminar), apresenta as novas `azure.ai.skills` e `azure.ai.connections` extensões de pré-visualização e assinala a mudança de marca do produto de «.NET Aspire» para «Aspire».**

#### Adicionado
- **🔁 Cobertura completa do ciclo de vida dos agentes** para principiantes e engenheiros de IA em toda a documentação:
  - `docs/chapter-01-foundation/azd-basics.md` — tabela do ciclo de vida (criar a estrutura → testar → medir → melhorar → inspecionar → limpar) adicionada à secção Extensões e comandos de IA
  - `docs/chapter-08-production/production-ai-practices.md` — nova secção «Gerir o ciclo de vida do agente», que aborda `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`e `delete --force`
  - `resources/cheat-sheet.md` — comandos de agentes de IA expandidos, com `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`e `delete --force`
- **🧩 Novas extensões de pré-visualização** documentadas: `azure.ai.skills` (competências reutilizáveis dos agentes) e `azure.ai.connections` (ligações ao Foundry) adicionadas à tabela de extensões e ao guia de consulta rápida
- **⏱️ Orientações sobre os tempos de resposta** — `azd ai agent invoke` os exemplos indicam agora que são apresentados a latência total e o tempo até ao primeiro byte
- **📌 Faixa de versão** no README principal, a indicar aos formandos `azd version` e `azd upgrade`

#### Alterações
- **✅ Base de validação atualizada** de `azd 1.23.12` (março de 2026) para `azd 1.25.6` (junho de 2026) em todos os READMEs dos capítulos e na documentação do workshop
- **🤖 Nota sobre extensões do Capítulo 2** atualizada de `azure.ai.agents` `0.1.18-preview` para `0.1.40-preview`
- **🧪 Exemplo de validação do workshop** (`azd version` resultado) atualizado para `1.25.6`
- **🧭 README «O que há de novo no azd hoje»"** atualizado para destacar o ciclo de vida completo do agente, as novas extensões de IA e as recentes melhorias de qualidade de vida (`azd init` idempotência, `azd auth login` limpeza de tokens expirados, `azd tool` sugestão na primeira execução)
- **📖 agents.md do Capítulo 2 (Opção 4)** agora encaminha os formandos para os comandos do ciclo de vida após a implementação, em vez de terminar em `azd up`

#### Corrigido
- **🏷️ Nome do produto** — adicionada uma nota sobre a mudança de marca do Aspire («.NET Aspire» chama-se agora simplesmente «Aspire»); o suporte do azd para Aspire não foi alterado
- **🔎 Validação da versão publicada** confirmada através do feed de versões do Azure Developer CLI: CLI estável `1.25.6` (2026-06-12) e `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### Ficheiros atualizados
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

#### Clarificação da integração de principiantes, validação da configuração e limpeza final dos comandos AZD
**Esta versão dá seguimento à revisão de validação do AZD 1.23 com uma atualização da documentação orientada para principiantes: clarifica as orientações de autenticação que dão prioridade ao AZD, adiciona scripts para validar a configuração local, verifica os comandos principais com a CLI AZD em funcionamento e remove as últimas referências obsoletas a comandos da fonte inglesa fora do registo de alterações.**

#### Adicionado
- **🧪 Scripts para validar a configuração inicial de principiantes** com `validate-setup.ps1` e `validate-setup.sh` para que os formandos possam confirmar a disponibilidade das ferramentas necessárias antes de iniciarem o Capítulo 1
- **✅ Passos iniciais para validar a configuração** no README principal e no README do Capítulo 1, para detetar os pré-requisitos em falta antes da `azd up`

#### Alterações
- **🔐 Orientações de autenticação para principiantes** passam a considerar consistentemente o `azd auth login` como método principal para fluxos de trabalho AZD, sendo `az login` apresentado como opcional, exceto quando os comandos da CLI do Azure são utilizados diretamente
- **📚 Fluxo de integração inicial do Capítulo 1** encaminha agora os formandos para validarem a configuração local antes da instalação, da autenticação e dos primeiros passos de implementação
- **🛠️ Mensagens do validador** distinguem agora claramente os requisitos obrigatórios dos avisos opcionais da CLI do Azure no percurso para principiantes que utiliza apenas AZD
- **📖 Documentação de configuração, resolução de problemas e exemplos** distingue agora entre a autenticação AZD obrigatória e o início de sessão opcional na CLI do Azure, quando ambas eram anteriormente apresentadas sem contexto

#### Corrigido
- **📋 Referências restantes a comandos da fonte inglesa** atualizadas para as formas atuais do AZD, incluindo `azd config show` no guia de consulta rápida e `azd monitor --overview` nos casos em que se pretendia indicar a vista geral do portal do Azure
- **🧭 Afirmações para principiantes no Capítulo 1** moderadas para evitar promessas excessivas de ausência garantida de erros ou de comportamento de reversão em todos os modelos e recursos do Azure
- **🔎 Validação da CLI em funcionamento** confirmou o suporte atual para `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`e `azd down --force --purge`

#### Ficheiros atualizados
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

#### Validação do AZD 1.23.12, expansão do ambiente do workshop e atualização dos modelos de IA
**Esta versão valida a documentação com base em `azd` `1.23.12`, atualiza exemplos de comandos AZD desatualizados, atualiza as orientações sobre modelos de IA para refletir as predefinições atuais e alarga as instruções do workshop para além do GitHub Codespaces, passando também a suportar dev containers e clones locais.**

#### Adicionado
- **✅ Notas de validação nos capítulos principais e na documentação do workshop** para explicitar aos formandos a base AZD testada, caso utilizem versões mais recentes ou antigas da CLI
- **⏱️ Orientações sobre o tempo limite da implementação** para implementações de aplicações de IA de longa duração com `azd deploy --timeout 1800`
- **🔎 Passos para inspecionar extensões** com `azd extension show azure.ai.agents` na documentação dos fluxos de trabalho de IA
- **🌐 Orientações mais abrangentes sobre os ambientes do workshop** que abrangem GitHub Codespaces, dev containers e clones locais com MkDocs

#### Alterações
- **📚 READMEs introdutórios dos capítulos** indicam agora de forma consistente a validação com base em `azd 1.23.12` nas secções sobre fundamentos, configuração, infraestrutura, vários agentes, pré-implementação, resolução de problemas e produção
- **🛠️ Referências a comandos AZD** atualizadas para as formas atuais em toda a documentação:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` ou `azd env get-value(s)` consoante o contexto
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` nos casos em que se pretendia indicar a vista geral do Application Insights
- **🧪 Exemplos de provisionamento de pré-visualização** simplificados para refletir a utilização atualmente suportada, como `azd provision --preview` e `azd provision --preview -e production`
- **🧭 Fluxo do workshop** atualizado para que os formandos possam concluir os exercícios no Codespaces, num dev container ou num clone local, em vez de pressupor que só é possível executá-los no Codespaces
- **🔐 Orientações de autenticação** dão agora preferência a `azd auth login` nos fluxos de trabalho AZD, sendo `az login` apresentado como opcional quando os comandos da CLI do Azure são utilizados diretamente

#### Corrigido
- **🪟 Comandos de instalação do Windows** uniformizados de acordo com a forma atual do pacote `winget` na documentação de instalação
- **🐧 Orientações de instalação do Linux** corrigidas para evitar instruções de gestores de pacotes específicos de distribuições que não são suportados e, em vez disso, indicar os recursos de lançamento quando apropriado `azd` do gestor de pacotes
- **📦 exemplos de modelos de IA** atualizados, substituindo opções mais antigas como `gpt-35-turbo` e `text-embedding-ada-002` por exemplos atuais, como `gpt-4.1-mini`, `gpt-4.1`, e `text-embedding-3-large`
- **📋 fragmentos de implementação e diagnóstico** corrigidos para utilizar os comandos atuais de ambiente e estado em registos, scripts e passos de resolução de problemas
- **⚙Orientações do GitHub Actions** atualizadas de `Azure/setup-azd@v1.0.0` para `Azure/setup-azd@v2`
- **🤖 MCP/orientações de consentimento do Copilot** atualizadas de `azd mcp consent` para `azd copilot consent list`

#### Melhorias
- **🧠 orientações do capítulo de IA** explicam agora melhor o comportamento `azd ai` sensível à pré-visualização, o início de sessão específico do inquilino, a utilização atual das extensões e as recomendações atualizadas para a implementação de modelos
- **🧪 Instruções do workshop** utilizam agora exemplos de versões mais realistas e uma linguagem mais clara para a configuração do ambiente nos laboratórios práticos
- **📈 Documentação de produção e resolução de problemas** está agora mais alinhada com os exemplos atuais de monitorização, modelos de contingência e escalões de custo

#### Ficheiros atualizados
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

#### Comandos da CLI AZD AI, validação de conteúdo e expansão de modelos
**Esta versão adiciona `azd ai`, `azd extension`, e `azd mcp` cobertura de comandos em todos os capítulos relacionados com IA, corrige ligações quebradas e código obsoleto em agents.md, atualiza a folha de consulta rápida e reformula a secção Example Templates com descrições validadas e novos modelos Azure AI AZD.**

#### Adicionado
- **🤖 cobertura da CLI AZD AI** em 7 ficheiros (anteriormente apenas no Capítulo 8):
  - `docs/chapter-01-foundation/azd-basics.md` — Nova secção «Extensões e comandos de IA» que apresenta `azd extension`, `azd ai agent init`, e `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — Opção 4: `azd ai agent init` com tabela de comparação (abordagem de modelo vs. manifesto)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — Subsecções «Extensões AZD para Foundry» e «Implementação centrada em agentes»
  - `docs/chapter-05-multi-agent/README.md` — O início rápido apresenta agora os percursos de implementação com modelos e com base em manifestos
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — A secção de implementação inclui agora a `azd ai agent init` opção
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — Subsecção «Comandos da extensão AZD AI para diagnósticos»
  - `resources/cheat-sheet.md` — Nova secção «Comandos de IA e extensões» com `azd extension`, `azd ai agent init`, `azd mcp`, e `azd infra generate`
- **📦 Novos modelos de exemplo AZD AI** em `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — Chat RAG .NET com Blazor WebAssembly, Semantic Kernel e suporte para chat por voz
  - **azure-search-openai-demo-java** — Chat RAG em Java com Langchain4J e opções de implementação no ACA/e no AKS
  - **contoso-creative-writer** — Aplicação de escrita criativa multiagente com Azure AI Agent Service, Bing Grounding e Prompty
  - **serverless-chat-langchainjs** — RAG sem servidor com Azure Functions, LangChain.js e Cosmos DB, com suporte para desenvolvimento local com Ollama
  - **chat-with-your-data-solution-accelerator** — Acelerador RAG empresarial com portal de administração, integração com Teams e PostgreSQL/e opções do Cosmos DB
  - **azure-ai-travel-agents** — Aplicação de referência de orquestração MCP multiagente com servidores em .NET, Python, Java e TypeScript
  - **azd-ai-starter** — Modelo inicial mínimo de infraestrutura Azure AI em Bicep
  - **🔗 Ligação para a galeria Awesome AZD AI** — Referência à [galeria awesome-azd AI](https://azure.github.io/awesome-azd/?tags=ai) (mais de 80 modelos)

#### Corrigido
- **🔗 navegação de agents.md**: As ligações Anterior/e Seguinte correspondem agora à ordem das lições do README do Capítulo 2 (Integração com Microsoft Foundry → Agentes → Implementação de modelos de IA)
- **🔗 ligações quebradas em agents.md**: `production-ai-practices.md` corrigidas para `../chapter-08-production/production-ai-practices.md` (3 ocorrências)
- **📦 código obsoleto em agents.md**: Substituído `opencensus` por `azure-monitor-opentelemetry` + SDK do OpenTelemetry
- **🐛 API inválida em agents.md**: Movida `max_tokens` de `create_agent()` para `create_run()` como `max_completion_tokens`
- **🔢 contagem de tokens em agents.md**: Substituída a `len//4` estimativa aproximada por `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: Serviços corrigidos de «Cognitive Search + App Service» para «Azure AI Search + Azure Container Apps» (o anfitrião predefinido foi alterado em outubro de 2024)
- **contoso-chat**: Descrição atualizada para referir Azure AI Foundry + Prompty, de acordo com o título e a pilha tecnológica reais do repositório

#### Removido
- **ai-document-processing**: Referência a um modelo não funcional removida (repositório não está acessível publicamente como modelo AZD)

#### Melhorias
- **📝 exercícios de agents.md**: O Exercício 1 apresenta agora o resultado esperado e o `azd monitor` passo; o Exercício 2 inclui o código completo de `FunctionTool` registo; o Exercício 3 substitui orientações vagas por comandos concretos de `prepdocs.py` comandos
- **📚 recursos de agents.md**: Ligações da documentação atualizadas para a documentação e o início rápido atuais do Azure AI Agent Service
- **📋 tabela de próximos passos de agents.md**: Adicionada uma ligação para o Workshop Lab de IA, para cobrir o capítulo na íntegra

#### Ficheiros atualizados
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### Melhoria da navegação do curso
**Esta versão melhora a navegação pelos capítulos do README.md com um formato de tabela melhorado.**

#### Alterado
- **Tabela do mapa do curso**: Melhorada com ligações diretas às lições, estimativas de duração e classificações de complexidade
- **Limpeza de pastas**: Removidas pastas antigas redundantes (implementação/, introdução/, pré-implementação/, resolução de problemas/)
- **Validação de ligações**: Verificadas todas as mais de 21 ligações internas na tabela do mapa do curso

### [v3.16.0] - 2026-02-05

#### Atualizações dos nomes dos produtos
**Esta versão atualiza as referências a produtos para refletir a marca atual da Microsoft.**

#### Alterado
- **Microsoft Foundry → Microsoft Foundry**: Todas as referências atualizadas nos ficheiros que não são de tradução
- **Azure AI Agent Service → Foundry Agents**: Nome do serviço atualizado para refletir a marca atual

#### Ficheiros atualizados
- `README.md` - Página principal do curso
- `changelog.md` - Histórico de versões
- `course-outline.md` - Estrutura do curso
- `docs/chapter-02-ai-development/agents.md` - Guia de agentes de IA
- `examples/README.md` - Documentação de exemplos
- `workshop/README.md` - Página principal do workshop
- `workshop/docs/index.md` - Índice do workshop
- `workshop/docs/instructions/*.md` - Todos os ficheiros de instruções do workshop

---

### [v3.15.0] - 2026-02-05

#### Reestruturação principal do repositório: nomes de pastas baseados em capítulos
**Esta versão reorganiza a documentação em pastas dedicadas a cada capítulo, para facilitar a navegação.**

#### Mudanças de nome das pastas
As pastas antigas foram substituídas por pastas numeradas por capítulo:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Adicionado: `docs/chapter-05-multi-agent/`

#### Migrações de ficheiros
| Ficheiro | De | Para |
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
| Todos os ficheiros de pré-implementação | pre-deployment/ | chapter-06-pre-deployment/ |
| Todos os ficheiros de resolução de problemas | troubleshooting/ | chapter-07-troubleshooting/ |

#### Adicionado
- **📚 Ficheiros README dos capítulos**: Criado um README.md em cada pasta de capítulo com:
  - Objetivos de aprendizagem e duração
  - Tabela de lições com descrições
  - Comandos de início rápido
  - Navegação para outros capítulos

#### Alterado
- **🔗 Todas as ligações internas atualizadas**: Mais de 78 caminhos atualizados em todos os ficheiros de documentação
- **🗺README.md principal**: Mapa do curso atualizado com a nova estrutura de capítulos
- **📝 exemplos/README.md**: Referências cruzadas atualizadas para as pastas dos capítulos

#### Removida
- Estrutura de pastas antiga (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### Reestruturação do repositório: navegação por capítulos
**Esta versão adicionou ficheiros README para a navegação por capítulos (substituída pela v3.15.0).**

---

### [v3.13.0] - 2026-02-05

#### Novo guia de agentes de IA
**Esta versão adiciona um guia abrangente para implementar agentes de IA com o Azure Developer CLI.**

#### Adicionado
- **🤖 docs/microsoft-foundry/agents.md**: Guia completo que abrange:
  - O que são agentes de IA e em que diferem dos chatbots
  - Três modelos de agente para início rápido (Foundry Agents, Prompty, RAG)
  - Padrões de arquitetura de agentes (agente único, RAG, multiagente)
  - Configuração e personalização de ferramentas
  - Monitorização e acompanhamento de métricas
  - Considerações sobre custos e otimização
  - Cenários comuns de resolução de problemas
  - Três exercícios práticos com critérios de sucesso

#### Estrutura do conteúdo
- **Introdução**: Conceitos de agentes para principiantes
- **Início rápido**: Implementar agentes com `azd init --template get-started-with-ai-agents`
- **Padrões de arquitetura**: Diagramas visuais dos padrões de agentes
- **Configuração**: Configuração de ferramentas e variáveis de ambiente
- **Monitorização**: Integração com o Application Insights
- **Exercícios**: Aprendizagem prática progressiva (20–45 minutos cada)

---

### [v3.12.0] - 2026-02-05

#### Atualização do ambiente DevContainer
**Esta versão atualiza a configuração do contentor de desenvolvimento com ferramentas modernas e predefinições melhores para a experiência de aprendizagem do AZD.**

#### Alterado
- **🐳 Imagem base**: Atualizada de `python:3.12-bullseye` para `python:3.12-bookworm` (versão estável mais recente do Debian)
- **📛 Nome do contentor**: Mudado de «Python 3» para «AZD for Beginners», para maior clareza

#### Adicionado
- **🔧 Novas funcionalidades do Dev Container**:
  - `azure-cli` com suporte para Bicep ativado
  - `node:20` (versão LTS para modelos AZD)
  - `github-cli` para gestão de modelos
  - `docker-in-docker` para implementações de aplicações de contentor

- **🔌 Reencaminhamento de portas**: Portas pré-configuradas para desenvolvimento comum:
  - 8000 (Pré-visualização do MkDocs)
  - 3000 (Aplicações Web)
  - 5000 (Python Flask)
  - 8080 (APIs)

- **🧩 Novas extensões do VS Code**:
  - `ms-python.vscode-pylance` - IntelliSense do Python melhorado
  - `ms-azuretools.vscode-azurefunctions` - Suporte para Azure Functions
  - `ms-azuretools.vscode-docker` - Suporte para Docker
  - `ms-azuretools.vscode-bicep` - Suporte para a linguagem Bicep
  - `ms-azure-devtools.azure-resource-groups` - Gestão de recursos do Azure
  - `yzhang.markdown-all-in-one` - Edição de Markdown
  - `DavidAnson.vscode-markdownlint` - Análise estática de Markdown
  - `bierner.markdown-mermaid` - Suporte para diagramas Mermaid
  - `redhat.vscode-yaml` - Suporte para YAML (para azure.yaml)
  - `eamodio.gitlens` - Visualização do Git
  - `mhutchie.git-graph` - Histórico do Git

- **⚙️ Definições do VS Code**: Adicionadas definições predefinidas para o interpretador de Python, a formatação ao guardar e a remoção de espaços em branco

- **📦 Atualização de requirements-dev.txt**:
  - Adicionado o plug-in de minificação do MkDocs
  - Adicionado pre-commit para garantir a qualidade do código
  - Adicionados pacotes do Azure SDK (azure-identity, azure-mgmt-resource)

#### Corrigido
- **Comando pós-criação**: Agora verifica a instalação do AZD e da CLI do Azure quando o contentor é iniciado

---

### [v3.11.0] - 2026-02-05

#### Reformulação do README para facilitar a utilização por principiantes
**Esta versão melhora significativamente o README.md para o tornar mais acessível a principiantes e adiciona recursos essenciais para programadores de IA.**

#### Adicionado
- **🆚 Comparação entre a CLI do Azure e o AZD**: Explicação clara de quando utilizar cada ferramenta, com exemplos práticos
- **🌟 Ligações Awesome AZD**: Ligações diretas à galeria de modelos da comunidade e a recursos para contribuir:
  - [Galeria Awesome AZD](https://azure.github.io/awesome-azd/) - Mais de 200 modelos prontos a implementar
  - [Submeter um modelo](https://github.com/Azure/awesome-azd/issues) - Contribuições da comunidade
- **🎯 Guia de início rápido**: Secção simplificada de introdução em 3 passos (Instalar → Iniciar sessão → Implementar)
- **📊 Tabela de navegação baseada na experiência**: Orientações claras sobre por onde começar, consoante a experiência do programador

#### Alterado
- **Estrutura do README**: Reorganizada para apresentar progressivamente as informações — primeiro, as principais
- **Secção de introdução**: Reescrita para explicar «A magia do `azd up`» a principiantes absolutos
- **Conteúdo duplicado removido**: Eliminada a secção de resolução de problemas duplicada
- **Comandos de resolução de problemas**: Corrigida `azd logs` referência para utilizar `azd monitor --logs`

#### Corrigidos
- **🔐 Comandos de autenticação**: Adicionados `azd auth login` e `azd auth logout` a cheat-sheet.md
- **Referências a comandos inválidos**: Removidas as referências restantes a `azd logs` da secção de resolução de problemas do README

#### Notas
- **Âmbito**: Alterações aplicadas ao README principal e aos recursos/cheat-sheet.md
- **Público-alvo**: Melhorias especificamente destinadas a programadores que estão a começar a utilizar o AZD

---

### [v3.10.0] - 2026-02-05

#### Atualização da precisão dos comandos da CLI do Azure Developer
**Esta versão corrige comandos AZD inexistentes em toda a documentação, garantindo que todos os exemplos de código utilizam sintaxe válida da CLI do Azure Developer.**

#### Corrigidos
- **🔧 Comandos AZD inexistentes removidos**: Auditoria e correção abrangentes de comandos inválidos:
  - `azd logs` (não existe) → substituído por `azd monitor --logs` ou alternativas da CLI do Azure
  - `azd service` subcomandos (não existem) → substituídos por `azd show` e pela CLI do Azure
  - `azd infra import/export/validate` (não existem) → removidos ou substituídos por alternativas válidas
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` opções (não existem) → removidas
  - `azd provision --what-if/--rollback` opções (não existem) → atualizadas para utilizar `--preview`
  - `azd config validate` (não existe) → substituído por `azd config list`
  - `azd info`, `azd history`, `azd metrics` (não existem) → removidos

- **📚 Ficheiros atualizados com correções de comandos**:
  - `resources/cheat-sheet.md`: Reformulação abrangente da referência de comandos
  - `docs/deployment/deployment-guide.md`: Corrigidas as estratégias de reversão e implementação
  - `docs/troubleshooting/debugging.md`: Corrigidas as secções de análise de registos
  - `docs/troubleshooting/common-issues.md`: Atualizados os comandos de resolução de problemas
  - `docs/troubleshooting/ai-troubleshooting.md`: Corrigida a secção de depuração do AZD
  - `docs/getting-started/azd-basics.md`: Corrigidos os comandos de monitorização
  - `docs/getting-started/first-project.md`: Atualizados os exemplos de monitorização e depuração
  - `docs/getting-started/installation.md`: Corrigidos os exemplos de ajuda e versão
  - `docs/pre-deployment/application-insights.md`: Corrigidos os comandos de visualização de registos
  - `docs/pre-deployment/coordination-patterns.md`: Corrigidos os comandos de depuração do agente

- **📝 Referência à versão atualizada**: 
  - `docs/getting-started/installation.md`: A versão `1.5.0` codificada foi substituída por uma versão genérica `1.x.x` com uma ligação para as versões

#### Alterado
- **Estratégias de reversão**: Documentação atualizada para utilizar reversões baseadas no Git (O AZD não tem funcionalidade de reversão nativa)
- **Visualização de registos**: Substituídas as referências a `azd logs` por `azd monitor --logs`, `azd monitor --live`, e por comandos da CLI do Azure
- **Secção de desempenho**: Removidos os sinalizadores inexistentes para implementação paralela/e incremental; fornecidas alternativas válidas

#### Detalhes técnicos
- **Comandos AZD válidos**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Sinalizadores válidos de azd monitor**: `--live`, `--logs`, `--overview`
- **Funcionalidades removidas**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Notas
- **Verificação**: Comandos validados com a versão v1.23.x da CLI do Azure Developer

---

### [v3.9.0] - 2026-02-05

#### Atualização da conclusão do workshop e da qualidade da documentação
**Esta versão conclui os módulos interativos do workshop, corrige todas as ligações da documentação que não funcionavam e melhora a qualidade geral do conteúdo para programadores de IA que utilizam o Microsoft AZD.**

#### Adicionado
- **📝 CONTRIBUTING.md**: Novo documento com diretrizes para contribuir, incluindo:
  - Instruções claras para comunicar problemas e propor alterações
  - Normas de documentação para conteúdo novo
  - Diretrizes para exemplos de código e convenções de mensagens de commit
  - Informações sobre o envolvimento da comunidade

#### Concluído
- **🎯 Módulo 7 do workshop (Conclusão)**: Módulo de conclusão totalmente concluído, com:
  - Resumo abrangente das realizações do workshop
  - Secção sobre os principais conceitos assimilados, incluindo AZD, modelos e Microsoft Foundry
  - Recomendações para dar continuidade ao percurso de aprendizagem
  - Exercícios de desafio do workshop com níveis de dificuldade
  - Ligações para dar feedback e obter apoio da comunidade

- **📚 Módulo 3 do workshop (Desconstrução)**: Objetivos de aprendizagem atualizados, incluindo:
  - Orientações para ativar o GitHub Copilot com servidores MCP
  - Compreensão da estrutura das pastas de modelos do AZD
  - Infraestrutura como código (Bicep) padrões de organização
  - Instruções para o laboratório prático

- **🔧 Módulo 6 do workshop (Remoção)**: Concluído com:
  - Objetivos de limpeza de recursos e gestão de custos
  - `azd down` utilização para desprovisionar a infraestrutura em segurança
  - Orientações para recuperar serviços cognitivos eliminados temporariamente
  - Sugestões de exploração adicionais para o GitHub Copilot e o portal do Azure

#### Corrigido
- **🔗 Correções de ligações quebradas**: Resolvidas mais de 15 ligações internas da documentação que não funcionavam:
  - `docs/ai-foundry/ai-model-deployment.md`: Corrigidos os caminhos para microsoft-foundry-integration.md
  - `docs/troubleshooting/ai-troubleshooting.md`: Corrigidos os caminhos para ai-model-deployment.md e production-ai-practices.md
  - `docs/getting-started/first-project.md`: Substituído cicd-integration.md, que não existia, por deployment-guide.md
  - `examples/retail-scenario.md`: Corrigidos os caminhos para as FAQ e o guia de resolução de problemas
  - `examples/container-app/microservices/README.md`: Corrigidos os caminhos para a página inicial do curso e o guia de implementação
  - `resources/faq.md` e `resources/glossary.md`: Atualizadas as referências aos capítulos sobre IA
  - `course-outline.md`: Corrigidas as referências ao guia do formador e ao laboratório do workshop de IA

- **📅 Faixa de estado do workshop**: Atualizada de «Em construção» para o estado de workshop ativo, com data de fevereiro de 2026

- **🔗 Navegação do workshop**: Corrigidas as ligações de navegação quebradas no README.md do workshop, que apontavam para a pasta lab-1-azd-basics inexistente

#### Alterado
- **Apresentação do workshop**: Removido o aviso «em construção»; o workshop está agora concluído e pronto a utilizar
- **Consistência da navegação**: Garantida a navegação adequada entre módulos em todos os módulos do workshop
- **Referências ao percurso de aprendizagem**: Atualizadas as referências cruzadas entre capítulos para utilizarem os caminhos microsoft-foundry corretos

#### Validado
- ✅ Todos os ficheiros Markdown em inglês têm ligações internas válidas
- ✅ Os módulos 0 a 7 do workshop estão concluídos e incluem objetivos de aprendizagem
- ✅ A navegação entre capítulos e módulos funciona corretamente
- ✅ O conteúdo é adequado para programadores de IA que utilizam o Microsoft AZD
- ✅ A linguagem e a estrutura acessíveis a principiantes foram mantidas ao longo de todo o conteúdo
- ✅ O CONTRIBUTING.md fornece orientações claras para quem contribui para a comunidade

#### Implementação técnica
- **Validação de ligações**: Um script automatizado do PowerShell verificou todas as ligações internas para ficheiros .md
- **Revisão do conteúdo**: Revisão manual da conclusão do workshop e da adequação a principiantes
- **Sistema de navegação**: Aplicados padrões consistentes de navegação entre capítulos e módulos

#### Notas
- **Âmbito**: Alterações aplicadas apenas à documentação em inglês
- **Traduções**: As pastas de traduções não foram atualizadas nesta versão (a tradução automatizada será sincronizada mais tarde)
- **Duração do workshop**: O workshop completo proporciona agora 3 a 4 horas de aprendizagem prática

---

### [v3.8.0] - 2025-11-19

#### Documentação avançada: monitorização, segurança e padrões multiagente
**Esta versão adiciona lições abrangentes, de nível A, sobre a integração do Application Insights, padrões de autenticação e coordenação multiagente para implementações de produção.**

#### Adicionado
- **📊 Lição de integração do Application Insights**: em `docs/pre-deployment/application-insights.md`:
  - Implementação centrada no AZD com aprovisionamento automático
  - Modelos Bicep completos para o Application Insights e o Log Analytics
  - Aplicações Python funcionais com telemetria personalizada (Mais de 1200 linhas)
  - IA/padrões de monitorização de LLM (Modelos do Microsoft Foundry: tokens/acompanhamento de custos)
  - 6 diagramas Mermaid (arquitetura, rastreio distribuído, fluxo de telemetria)
  - 3 exercícios práticos (alertas, dashboards, monitorização de IA)
  - Exemplos de consultas Kusto e estratégias de otimização de custos
  - Transmissão de métricas em direto e depuração em tempo real
  - 40 a 50 minutos de aprendizagem, com padrões prontos para produção

- **🔐 Lição sobre padrões de autenticação e segurança**: em `docs/getting-started/authsecurity.md`:
  - 3 padrões de autenticação (cadeias de ligação, Key Vault, identidade gerida)
  - Modelos completos de infraestrutura Bicep para implementações seguras
  - Código de aplicação Node.js com integração do Azure SDK
  - 3 exercícios completos (ativar a identidade gerida, identidade atribuída pelo utilizador, rotação do Key Vault)
  - Melhores práticas de segurança e configurações de RBAC
  - Guia de resolução de problemas e análise de custos
  - Padrões de autenticação sem palavra-passe prontos para produção

- **🤖 Lição sobre padrões de coordenação multiagente**: em `docs/pre-deployment/coordination-patterns.md`:
  - 5 padrões de coordenação (sequencial, paralelo, hierárquico, orientado por eventos, consenso)
  - Implementação completa do serviço de orquestração (Python/Flask, mais de 1500 linhas)
  - 3 implementações especializadas de agentes (Investigação, Escrita, Edição)
  - Integração do Service Bus para colocar mensagens em fila
  - Gestão de estado com Cosmos DB para sistemas distribuídos
  - 6 diagramas Mermaid que mostram as interações entre agentes
  - 3 exercícios avançados (gestão de tempos limite, lógica de repetição, disjuntor)
  - Discriminação de custos ($240-565/mês) com estratégias de otimização
  - Integração do Application Insights para monitorização

#### Melhorado
- **Capítulo de pré-implementação**: Inclui agora padrões abrangentes de monitorização e coordenação
- **Capítulo de introdução**: Melhorado com padrões profissionais de autenticação
- **Preparação para produção**: Cobertura completa, da segurança à observabilidade
- **Programa do curso**: Atualizado para fazer referência às novas lições dos capítulos 3 e 6

#### Alterado
- **Progressão da aprendizagem**: Melhor integração da segurança e da monitorização ao longo do curso
- **Qualidade da documentação**: Normas de nível A consistentes (95-97%) nas novas lições
- **Padrões de produção**: Cobertura completa, de ponta a ponta, para implementações empresariais

#### Melhorado
- **Experiência do programador**: Percurso claro, desde o desenvolvimento até à monitorização em produção
- **Normas de segurança**: Padrões profissionais para gestão da autenticação e dos segredos
- **Observabilidade**: Integração completa do Application Insights com o AZD
- **Cargas de trabalho de IA**: Monitorização especializada para os modelos do Microsoft Foundry e sistemas multiagente

#### Validado
- ✅ Todas as lições incluem código funcional completo (não apenas excertos)
- ✅ Diagramas Mermaid para aprendizagem visual (19 no total, distribuídos por 3 lições)
- ✅ Exercícios práticos com passos de verificação (9 no total)
- ✅ Modelos Bicep prontos para produção, implementáveis através de `azd up`
- ✅ Análise de custos e estratégias de otimização
- ✅ Guias de resolução de problemas e melhores práticas
- ✅ Pontos de verificação dos conhecimentos com comandos de verificação

#### Resultados da avaliação da documentação
- **docs/pré-implementação/application-insights.md**: - Guia abrangente de monitorização
- **docs/introdução/authsecurity.md**: - Padrões de segurança profissionais
- **docs/pré-implementação/coordination-patterns.md**: - Arquiteturas multiagente avançadas
- **Conteúdo novo geral**: - Normas de qualidade elevadas e consistentes

#### Implementação técnica
- **Application Insights**: Log Analytics + telemetria personalizada + rastreio distribuído
- **Autenticação**: Identidade gerida + Key Vault + padrões RBAC
- **Vários agentes**: Service Bus + Cosmos DB + Container Apps + orquestração
- **Monitorização**: Métricas em tempo real + consultas Kusto + alertas + dashboards
- **Gestão de custos**: Estratégias de amostragem, políticas de retenção, controlos orçamentais

### [v3.7.0] - 2025-11-19

#### Melhorias na qualidade da documentação e novo exemplo de modelos do Microsoft Foundry
**Esta versão melhora a qualidade da documentação em todo o repositório e adiciona um exemplo completo de implementação de modelos do Microsoft Foundry com uma interface de chat gpt-4.1.**

#### Adicionado
- **🤖 Exemplo de chat com modelos do Microsoft Foundry**: Implementação completa do gpt-4.1 com implementação funcional em `examples/azure-openai-chat/`:
  - Infraestrutura completa dos modelos do Microsoft Foundry (Implementação do modelo gpt-4.1)
  - Interface de chat de linha de comandos em Python com histórico de conversas
  - Integração do Key Vault para armazenamento seguro de chaves de API
  - Acompanhamento da utilização de tokens e estimativa de custos
  - Limitação de taxa e tratamento de erros
  - README abrangente com um guia de implementação de 35-45 minutos
  - 11 ficheiros prontos para produção (Modelos Bicep, aplicação Python, configuração)
- **📚 Exercícios de documentação**: Adicionados exercícios práticos ao guia de configuração:
  - Exercício 1: Configuração para vários ambientes (15 minutos)
  - Exercício 2: Prática de gestão de segredos (10 minutos)
  - Critérios de sucesso claros e passos de verificação
- **✅ Verificação da implementação**: Adicionada uma secção de verificação ao guia de implementação:
  - Procedimentos de verificação do estado de funcionamento
  - Lista de verificação dos critérios de sucesso
  - Resultados esperados para todos os comandos de implementação
  - Referência rápida para resolução de problemas

#### Melhorado
- **exemplos/README.md**: Atualizado para atingir qualidade de nível A (93%):
  - Adicionado azure-openai-chat a todas as secções relevantes
  - Atualizada a contagem de exemplos locais de 3 para 4
  - Adicionado à tabela de exemplos de aplicações de IA
  - Integrado no Início Rápido para utilizadores intermédios
  - Adicionado à secção de modelos do Microsoft Foundry
  - Atualizadas a matriz de comparação e as secções de identificação de tecnologias
- **Qualidade da documentação**: Melhorada de B+ (87%) → A- (92%) na pasta docs:
  - Adicionados resultados esperados a exemplos de comandos essenciais
  - Incluídos passos de verificação para alterações de configuração
  - Aprendizagem prática melhorada com exercícios práticos

#### Alterado
- **Progressão de aprendizagem**: Melhor integração de exemplos de IA para estudantes de nível intermédio
- **Estrutura da documentação**: Exercícios mais práticos com resultados claros
- **Processo de verificação**: Adicionados critérios de sucesso explícitos aos principais fluxos de trabalho

#### Melhorada
- **Experiência dos programadores**: A implementação dos modelos do Microsoft Foundry demora agora 35-45 minutos (em vez de 60-90 para alternativas complexas)
- **Transparência de custos**: Estimativas de custos claras ($50-200/mês) para o exemplo dos modelos do Microsoft Foundry
- **Percurso de aprendizagem**: Os programadores de IA têm um ponto de partida claro com azure-openai-chat
- **Normas de documentação**: Resultados esperados e passos de verificação consistentes

#### Validado
- ✅ Exemplo dos modelos do Microsoft Foundry totalmente funcional com `azd up`
- ✅ Os 11 ficheiros de implementação estão sintaticamente corretos
- ✅ As instruções do README correspondem à experiência de implementação real
- ✅ Ligações da documentação atualizadas em mais de 8 locais
- ✅ O índice de exemplos reflete corretamente 4 exemplos locais
- ✅ Não existem ligações externas duplicadas nas tabelas
- ✅ Todas as referências de navegação estão corretas

#### Implementação técnica
- **Arquitetura dos modelos do Microsoft Foundry**: Padrão gpt-4.1 + Key Vault + Container Apps
- **Segurança**: Pronto para utilizar Identidade Gerida; segredos no Key Vault
- **Monitorização**: Integração do Application Insights
- **Gestão de custos**: Acompanhamento de tokens e otimização da utilização
- **Implementação**: Um único `azd up` comando para a configuração completa

### [v3.6.0] - 2025-11-19

#### Atualização importante: exemplos de implementação de Container Apps
**Esta versão apresenta exemplos abrangentes e prontos para produção de implementação de aplicações em contentores com a CLI do Programador do Azure (AZD), com documentação completa e integração no percurso de aprendizagem.**

#### Adicionado
- **🚀 Exemplos de Container Apps**: Novos exemplos locais em `examples/container-app/`:
  - [Guia principal](examples/container-app/README.md): visão geral completa de implementações em contentores, início rápido, produção e padrões avançados
  - [API Flask simples](../../examples/container-app/simple-flask-api): API REST para principiantes, com redução da escala a zero, sondas de estado de funcionamento, monitorização e resolução de problemas
  - [Arquitetura de microsserviços](../../examples/container-app/microservices): implementação de vários serviços pronta para produção (Gateway de API, Produto, Encomenda, Utilizador, Notificação), mensagens assíncronas, Service Bus, Cosmos DB, Azure SQL, rastreio distribuído, implementação blue-green/canário
- **Melhores práticas**: Segurança, monitorização, otimização de custos e CI/orientações de CD para cargas de trabalho em contentores
- **Exemplos de código**: Completos `azure.yaml`, modelos Bicep e implementações de serviços em várias linguagens (Python, Node.js, C#, Go)
- **Testes e resolução de problemas**: Cenários de teste ponto a ponto, comandos de monitorização, orientações para resolução de problemas

#### Alterado
- **README.md**: Atualizado para apresentar e ligar os novos exemplos de Container Apps em «Exemplos locais - Aplicações em contentores»
- **exemplos/README.md**: Atualizado para destacar os exemplos de Container Apps, adicionar entradas à matriz de comparação e atualizar as referências de tecnologia/e arquitetura
- **Plano do curso e guia de estudo**: Atualizado para referenciar os novos exemplos de Container Apps e padrões de implementação nos capítulos relevantes

#### Validado
- ✅ Todos os novos exemplos podem ser implementados com `azd up` e seguem as melhores práticas
- ✅ Ligações cruzadas e navegação da documentação atualizadas
- ✅ Os exemplos abrangem cenários desde principiante a avançado, incluindo microsserviços de produção

#### Notas
- **Âmbito**: Apenas documentação e exemplos em inglês
- **Passos seguintes**: Alargar com padrões avançados adicionais para contentores e automatização de CI/CD em versões futuras

### [v3.5.0] - 2025-11-19

#### Rebranding do produto: Microsoft Foundry
**Esta versão implementa uma alteração abrangente do nome do produto de «Microsoft Foundry» para «Microsoft Foundry» em toda a documentação em inglês, refletindo o rebranding oficial da Microsoft.**

#### Alterado
- **🔄 Atualização do nome do produto**: Rebranding completo de «Microsoft Foundry» para «Microsoft Foundry»
  - Atualizadas todas as referências na documentação em inglês da `docs/` pasta
  - Pasta cujo nome foi alterado: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Ficheiro cujo nome foi alterado: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Total: 23 referências a conteúdo atualizadas em 7 ficheiros de documentação

- **📁 Alterações à estrutura de pastas**:
  - `docs/ai-foundry/` renomeada para `docs/microsoft-foundry/`
  - Todas as referências cruzadas atualizadas para refletir a nova estrutura de pastas
  - Ligações de navegação validadas em toda a documentação

- **📄 Alterações de nomes de ficheiros**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Todas as ligações internas atualizadas para referenciar o novo nome de ficheiro

#### Ficheiros atualizados
- **Documentação dos capítulos** (7 ficheiros):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 3 atualizações de ligações de navegação
  - `docs/microsoft-foundry/ai-workshop-lab.md` - 4 referências ao nome do produto atualizadas
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Já utilizava Microsoft Foundry (em atualizações anteriores)
  - `docs/microsoft-foundry/production-ai-practices.md` - 3 referências atualizadas (visão geral, comentários da comunidade, documentação)
  - `docs/getting-started/azd-basics.md` - 4 ligações de referência cruzada atualizadas
  - `docs/getting-started/first-project.md` - 2 ligações de navegação dos capítulos atualizadas
  - `docs/getting-started/installation.md` - 2 ligações para o capítulo seguinte atualizadas
  - `docs/troubleshooting/ai-troubleshooting.md` - 3 referências atualizadas (navegação, comunidade Discord)
  - `docs/troubleshooting/common-issues.md` - 1 ligação de navegação atualizada
  - `docs/troubleshooting/debugging.md` - 1 ligação de navegação atualizada

- **Ficheiros da estrutura do curso** (2 ficheiros):
  - `README.md` - 17 referências atualizadas (visão geral do curso, títulos dos capítulos, secção de modelos, perspetivas da comunidade)
  - `course-outline.md` - 14 referências atualizadas (visão geral, objetivos de aprendizagem, recursos dos capítulos)

#### Validado
- ✅ Nenhuma referência restante a caminhos da pasta «ai-foundry» na documentação em inglês
- ✅ Nenhuma referência restante ao nome de produto «Microsoft Foundry» na documentação em inglês
- ✅ Todas as ligações de navegação funcionam com a nova estrutura de pastas
- ✅ Alterações aos nomes de ficheiros e pastas concluídas com êxito
- ✅ Referências cruzadas entre capítulos validadas

#### Notas
- **Âmbito**: Alterações aplicadas apenas à documentação em inglês na `docs/` pasta
- **Traduções**: Pastas de tradução (`translations/`) não atualizadas nesta versão
- **Workshop**: Materiais do workshop (`workshop/`) não atualizados nesta versão
- **Exemplos**: Os ficheiros de exemplo poderão ainda fazer referência à nomenclatura antiga (a tratar numa atualização futura)
- **Ligações externas**: Os URLs externos e as referências ao repositório GitHub permanecem inalterados

#### Guia de migração para colaboradores
Se tiver ramificações locais ou documentação que façam referência à estrutura antiga:
1. Atualize as referências de pastas: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Atualize as referências de ficheiros: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Substitua o nome do produto: «Microsoft Foundry» → «Microsoft Foundry»
4. Valide se todas as ligações internas da documentação continuam a funcionar

---

### [v3.4.0] - 2025-10-24

#### Melhorias na pré-visualização e validação da infraestrutura
**Esta versão introduz suporte abrangente à nova funcionalidade de pré-visualização da CLI do Programador do Azure e melhora a experiência dos utilizadores do workshop.**

#### Adicionado
- **🧪 Documentação da funcionalidade azd provision --preview**: Cobertura abrangente da nova capacidade de pré-visualização da infraestrutura
  - Referência de comandos e exemplos de utilização na folha de consulta
  - Integração detalhada no guia de aprovisionamento, com casos de utilização e vantagens
  - Integração de verificações prévias para uma validação mais segura da implementação
  - Atualizações ao guia de introdução com práticas de implementação que dão prioridade à segurança
- **🚧 Faixa de estado do workshop**: Faixa HTML profissional a indicar o estado de desenvolvimento do workshop
  - Design com gradiente e elementos visuais de construção para uma comunicação clara com os utilizadores
  - Data e hora da última atualização para maior transparência
  - Design adaptável a dispositivos móveis de todos os tipos

#### Melhorado
- **Segurança da infraestrutura**: Funcionalidade de pré-visualização integrada em toda a documentação de implementação
- **Validação pré-implementação**: Os scripts automatizados incluem agora testes de pré-visualização da infraestrutura
- **Fluxo de trabalho dos programadores**: Sequências de comandos atualizadas para incluir a pré-visualização como melhor prática
- **Experiência do workshop**: Expectativas claras para os utilizadores quanto ao estado de desenvolvimento do conteúdo

#### Alterado
- **Melhores práticas de implementação**: O fluxo de trabalho que começa pela pré-visualização é agora a abordagem recomendada
- **Fluxo da documentação**: A validação da infraestrutura foi antecipada no processo de aprendizagem
- **Apresentação do workshop**: Comunicação profissional do estado com um cronograma de desenvolvimento claro

#### Melhorado
- **Abordagem que dá prioridade à segurança**: Agora é possível validar as alterações à infraestrutura antes da implementação
- **Colaboração em equipa**: Os resultados da pré-visualização podem ser partilhados para revisão e aprovação
- **Consciência dos custos**: Melhor compreensão dos custos dos recursos antes do aprovisionamento
- **Mitigação de riscos**: Menos falhas de implementação graças à validação antecipada

#### Implementação técnica
- **Integração em vários documentos**: Funcionalidade de pré-visualização documentada em 4 ficheiros essenciais
- **Padrões de comandos**: Sintaxe e exemplos consistentes em toda a documentação
- **Integração de melhores práticas**: Pré-visualização incluída nos fluxos de trabalho e scripts de validação
- **Indicadores visuais**: Indicações claras da nova funcionalidade para facilitar a descoberta

#### Infraestrutura do workshop
- **Comunicação do estado**: Faixa HTML profissional com estilo de gradiente
- **Experiência do utilizador**: O estado de desenvolvimento claro evita confusões
- **Apresentação profissional**: Mantém a credibilidade do repositório e define expectativas
- **Transparência do cronograma**: Data da última atualização, outubro de 2025, para garantir a responsabilização

### [v3.3.0] - 2025-09-24

#### Materiais de workshop melhorados e experiência de aprendizagem interativa
**Esta versão apresenta materiais de workshop abrangentes, com guias interativos acessíveis no browser e percursos de aprendizagem estruturados.**

#### Adicionado
- **🎥 Guia interativo do workshop**: Experiência de workshop baseada no browser com capacidade de pré-visualização do MkDocs
- **📝 Instruções estruturadas do workshop**: Percurso de aprendizagem guiado em 7 passos, desde a exploração à personalização
  - 0-Introdução: visão geral e configuração do workshop
  - 1-Selecionar-modelo-IA: descoberta e processo de seleção de modelos
  - 2-Validar-modelo-IA: procedimentos de implementação e validação
  - 3-Analisar-modelo-IA: compreender a arquitetura do modelo
  - 4-Configurar-modelo-IA: configuração e personalização
  - 5-Personalizar-modelo-IA: modificações avançadas e iterações
  - 6-Desmontar-infraestrutura: limpeza e gestão de recursos
  - 7-Conclusão: resumo e passos seguintes
- **🛠️ Ferramentas do workshop**: Configuração do MkDocs com o tema Material para uma experiência de aprendizagem melhorada
- **🎯 Percurso de aprendizagem prática**: Metodologia em 3 passos (Exploração → Implementação → Personalização)
- **📱 Integração do GitHub Codespaces**: Configuração simples de um ambiente de desenvolvimento

#### Melhorado
- **Laboratório de workshop de IA**: Alargado para proporcionar uma experiência de aprendizagem estruturada e abrangente de 2-3 horas
- **Documentação do workshop**: Apresentação profissional com navegação e recursos visuais
- **Progressão de aprendizagem**: Orientações claras, passo a passo, desde a seleção do modelo até à implementação em produção
- **Experiência dos programadores**: Ferramentas integradas para fluxos de trabalho de desenvolvimento simplificados

#### Melhorado
- **Acessibilidade**: Interface baseada no browser com pesquisa, funcionalidade de cópia e alternância de tema
- **Aprendizagem ao próprio ritmo**: Estrutura flexível do workshop, adequada a diferentes ritmos de aprendizagem
- **Aplicação prática**: Cenários reais de implementação de modelos de IA
- **Integração da comunidade**: Integração do Discord para apoio e colaboração no workshop

#### Funcionalidades do workshop
- **Pesquisa integrada**: Descoberta rápida de palavras-chave e aulas
- **Copiar blocos de código**: Funcionalidade de cópia ao passar o cursor sobre todos os exemplos de código
- **Alternar tema**: modo escuro/modo claro suportado para diferentes preferências
- **Recursos visuais**: Capturas de ecrã e diagramas para uma melhor compreensão
- **Integração da ajuda**: Acesso direto ao Discord para obter apoio da comunidade

### [v3.2.0] - 2025-09-17

#### Reestruturação significativa da navegação e sistema de aprendizagem baseado em capítulos
**Esta versão introduz uma estrutura de aprendizagem abrangente baseada em capítulos, com navegação melhorada em todo o repositório.**

#### Adicionado
- **📚 Sistema de aprendizagem baseado em capítulos**: Reestruturado todo o curso em 8 capítulos de aprendizagem progressivos
  - Capítulo 1: Fundamentos e início rápido (⭐ - 30 a 45 min)
  - Capítulo 2: Desenvolvimento centrado na IA (⭐⭐ - 1 a 2 horas)
  - Capítulo 3: Configuração e autenticação (⭐⭐ - 45 a 60 min)
  - Capítulo 4: Infraestrutura como código e implementação (⭐⭐⭐ - 1 a 1,5 horas)
  - Capítulo 5: Soluções de IA multiagente (⭐⭐⭐⭐ - 2 a 3 horas)
  - Capítulo 6: Validação e planeamento antes da implementação (⭐⭐ - 1 hora)
  - Capítulo 7: Resolução de problemas e depuração (⭐⭐ - 1 a 1,5 horas)
  - Capítulo 8: Padrões de produção e empresariais (⭐⭐⭐⭐ - 2 a 3 horas)
- **📚 Sistema de navegação abrangente**: Cabeçalhos e rodapés de navegação consistentes em toda a documentação
- **🎯 Acompanhamento do progresso**: Lista de verificação da conclusão do curso e sistema de validação da aprendizagem
- **🗺️ Orientação do percurso de aprendizagem**: Pontos de entrada claros para diferentes níveis de experiência e objetivos
- **🔗 Navegação por referências cruzadas**: Capítulos relacionados e pré-requisitos claramente associados

#### Melhorado
- **Estrutura do README**: Transformado numa plataforma de aprendizagem estruturada, organizada por capítulos
- **Navegação da documentação**: Todas as páginas incluem agora o contexto do capítulo e orientações sobre a progressão
- **Organização dos modelos**: Exemplos e modelos associados aos capítulos de aprendizagem adequados
- **Integração de recursos**: Folhas de consulta rápida, perguntas frequentes e guias de estudo associados aos capítulos relevantes
- **Integração dos workshops**: Laboratórios práticos associados aos objetivos de aprendizagem de vários capítulos

#### Alterado
- **Progressão da aprendizagem**: Passagem de documentação linear para uma aprendizagem flexível baseada em capítulos
- **Posicionamento da configuração**: Reposicionamento do guia de configuração como Capítulo 3, para melhorar o fluxo de aprendizagem
- **Integração de conteúdos de IA**: Melhor integração de conteúdos específicos de IA ao longo do percurso de aprendizagem
- **Conteúdos de produção**: Padrões avançados consolidados no Capítulo 8 para estudantes empresariais

#### Melhorado
- **Experiência do utilizador**: Indicações claras de navegação e indicadores de progressão entre capítulos
- **Acessibilidade**: Padrões de navegação consistentes para facilitar a navegação pelo curso
- **Apresentação profissional**: Estrutura de curso de estilo universitário, adequada à formação académica e empresarial
- **Eficiência da aprendizagem**: Menos tempo para encontrar conteúdos relevantes graças a uma organização melhorada

#### Implementação técnica
- **Cabeçalhos de navegação**: Navegação padronizada entre capítulos em mais de 40 ficheiros de documentação
- **Navegação no rodapé**: Orientações de progressão consistentes e indicadores de conclusão dos capítulos
- **Ligações cruzadas**: Sistema abrangente de ligações internas que associa conceitos relacionados
- **Mapeamento dos capítulos**: Modelos e exemplos claramente associados aos objetivos de aprendizagem

#### Melhorias no guia de estudo
- **📚 Objetivos de aprendizagem abrangentes**: Guia de estudo reestruturado para corresponder ao sistema de 8 capítulos
- **🎯 Avaliação baseada em capítulos**: Cada capítulo inclui objetivos de aprendizagem específicos e exercícios práticos
- **📋 Acompanhamento do progresso**: Plano de aprendizagem semanal com resultados mensuráveis e listas de verificação da conclusão
- **❓ Perguntas de avaliação**: Perguntas de validação de conhecimentos para cada capítulo, com resultados profissionais
- **🛠️ Exercícios práticos**: Atividades práticas com cenários de implementação reais e resolução de problemas
- **📊 Progressão de competências**: Progressão clara dos conceitos básicos aos padrões empresariais, com foco no desenvolvimento profissional
- **🎓 Estrutura de certificação**: Resultados de desenvolvimento profissional e sistema de reconhecimento da comunidade
- **⏱️ Gestão do calendário**: Plano de aprendizagem estruturado de 10 semanas, com validação de etapas

### [v3.1.0] - 2025-09-17

#### Melhorias nas soluções de IA multiagente
**Esta versão melhora a solução de retalho multiagente, com nomes de agentes mais claros e documentação melhorada.**

#### Alterado
- **Terminologia multiagente**: Substituição de «agente Cora» por «agente Customer» em toda a solução de retalho multiagente, para maior clareza
- **Arquitetura dos agentes**: Atualização de toda a documentação, dos modelos ARM e dos exemplos de código para utilizarem a designação consistente «Customer agent»
- **Exemplos de configuração**: Modernização dos padrões de configuração dos agentes com convenções de nomenclatura atualizadas
- **Consistência da documentação**: Garantia de que todas as referências utilizam nomes de agentes profissionais e descritivos

#### Melhorado
- **Pacote de modelos ARM**: Atualização de retail-multiagent-arm-template com referências ao agente Customer
- **Diagramas de arquitetura**: Atualização dos diagramas Mermaid com a nomenclatura revista dos agentes
- **Exemplos de código**: As classes Python e os exemplos de implementação utilizam agora a designação CustomerAgent
- **Variáveis de ambiente**: Atualização de todos os scripts de implementação para utilizarem as CUSTOMER_AGENT_NAME convenções

#### Melhorado
- **Experiência de desenvolvimento**: Funções e responsabilidades dos agentes mais claras na documentação
- **Preparação para produção**: Melhor alinhamento com as convenções de nomenclatura empresariais
- **Materiais de aprendizagem**: Nomes de agentes mais intuitivos para fins educativos
- **Facilidade de utilização dos modelos**: Compreensão simplificada das funções dos agentes e dos padrões de implementação

#### Detalhes técnicos
- Atualização dos diagramas de arquitetura Mermaid com referências a CustomerAgent
- Substituição dos nomes de classe CoraAgent por CustomerAgent nos exemplos Python
- Modificação das configurações JSON dos modelos ARM para utilizarem o tipo de agente «customer»
- Atualização das variáveis de ambiente de CORA_AGENT_* para CUSTOMER_AGENT_* padrões
- Atualização de todos os comandos de implementação e configurações de contentores

### [v3.0.0] - 2025-09-12

#### Alterações significativas — foco nos programadores de IA e integração com o Microsoft Foundry
**Esta versão transforma o repositório num recurso de aprendizagem abrangente, centrado na IA e integrado com o Microsoft Foundry.**

#### Adicionado
- **🤖 Percurso de aprendizagem centrado na IA**: Reestruturação completa, dando prioridade aos programadores e engenheiros de IA
- **Guia de integração com o Microsoft Foundry**: Documentação abrangente para ligar o AZD aos serviços do Microsoft Foundry
- **Padrões de implementação de modelos de IA**: Guia detalhado sobre seleção e configuração de modelos e estratégias de implementação em produção
- **Laboratório prático de IA**: Workshop prático de 2 a 3 horas para converter aplicações de IA em soluções implementáveis com AZD
- **Boas práticas de IA em produção**: Padrões preparados para empresas para dimensionar, monitorizar e proteger cargas de trabalho de IA
- **Guia de resolução de problemas específicos de IA**: Resolução abrangente de problemas com modelos do Microsoft Foundry, serviços cognitivos e problemas de implementação de IA
- **Galeria de modelos de IA**: Coleção em destaque de modelos do Microsoft Foundry com classificações de complexidade
- **Materiais do workshop**: Estrutura completa do workshop, com laboratórios práticos e materiais de referência

#### Melhorado
- **Estrutura do README**: Centrado nos programadores de IA, com dados de interesse da comunidade de 45% provenientes do Discord do Microsoft Foundry
- **Percursos de aprendizagem**: Percurso dedicado a programadores de IA, a par dos percursos tradicionais para estudantes e engenheiros de DevOps
- **Recomendações de modelos**: Modelos de IA em destaque, incluindo azure-search-openai-demo, contoso-chat e openai-chat-app-quickstart
- **Integração com a comunidade**: Apoio melhorado da comunidade Discord, com canais e debates específicos sobre IA

#### Foco na segurança e na produção
- **Padrões de identidade gerida**: Configurações de autenticação e segurança específicas de IA
- **Otimização de custos**: Acompanhamento da utilização de tokens e controlo de orçamentos para cargas de trabalho de IA
- **Implementação em várias regiões**: Estratégias para a implementação global de aplicações de IA
- **Monitorização do desempenho**: Métricas específicas de IA e integração com o Application Insights

#### Qualidade da documentação
- **Estrutura linear do curso**: Progressão lógica, desde os padrões para principiantes até aos padrões avançados de implementação de IA
- **URLs validados**: Todas as ligações externas para repositórios foram verificadas e estão acessíveis
- **Referência completa**: Todas as ligações internas da documentação foram validadas e estão funcionais
- **Preparado para produção**: Padrões de implementação empresarial com exemplos do mundo real

### [v2.0.0] - 2025-09-09

#### Alterações significativas — reestruturação do repositório e melhoria profissional
**Esta versão representa uma revisão significativa da estrutura do repositório e da apresentação dos conteúdos.**

#### Adicionado
- **Estrutura de aprendizagem organizada**: Todas as páginas de documentação incluem agora secções de introdução, objetivos de aprendizagem e resultados de aprendizagem
- **Sistema de navegação**: Adição de ligações para a lição anterior/e seguinte em toda a documentação, para orientar a progressão da aprendizagem
- **Guia de estudo**: study-guide.md abrangente, com objetivos de aprendizagem, exercícios práticos e materiais de avaliação
- **Apresentação profissional**: Remoção de todos os ícones emoji para melhorar a acessibilidade e a apresentação profissional
- **Estrutura de conteúdos melhorada**: Organização e fluxo dos materiais de aprendizagem melhorados

#### Alterado
- **Formato da documentação**: Padronização de toda a documentação com uma estrutura consistente e centrada na aprendizagem
- **Fluxo de navegação**: Implementação de uma progressão lógica ao longo de todos os materiais de aprendizagem
- **Apresentação dos conteúdos**: Remoção de elementos decorativos em favor de uma formatação clara e profissional
- **Estrutura das ligações**: Atualização de todas as ligações internas para suportar o novo sistema de navegação

#### Melhorado
- **Acessibilidade**: Remoção da dependência de emojis para melhorar a compatibilidade com leitores de ecrã
- **Apresentação profissional**: Apresentação limpa, de estilo académico, adequada à aprendizagem empresarial
- **Experiência de aprendizagem**: Abordagem estruturada, com objetivos e resultados claros para cada lição
- **Organização dos conteúdos**: Fluxo lógico e ligação entre tópicos relacionados melhorados

### [v1.0.0] - 2025-09-09

#### Lançamento inicial — repositório abrangente de aprendizagem do AZD

#### Adicionado
- **Estrutura de documentação principal**
  - Série completa de guias de iniciação
  - Documentação abrangente sobre implementação e aprovisionamento
  - Recursos detalhados de resolução de problemas e guias de depuração
  - Ferramentas e procedimentos de validação antes da implementação

- **Módulo de iniciação**
  - Fundamentos do AZD: conceitos e terminologia essenciais
  - Guia de instalação: instruções de configuração específicas de cada plataforma
  - Guia de configuração: configuração do ambiente e autenticação
  - Tutorial do primeiro projeto: aprendizagem prática passo a passo

- **Módulo de implementação e aprovisionamento**
  - Guia de implementação: documentação completa do fluxo de trabalho
  - Guia de aprovisionamento: infraestrutura como código com Bicep
  - Boas práticas para implementações em produção
  - Padrões de arquitetura multisserviço

- **Módulo de validação antes da implementação**
  - Planeamento da capacidade: validação da disponibilidade de recursos do Azure
  - Seleção de SKU: orientação abrangente sobre escalões de serviço
  - Verificações prévias: scripts de validação automatizados (PowerShell e Bash)
  - Ferramentas de estimativa de custos e planeamento orçamental

- **Módulo de resolução de problemas**
  - Problemas comuns: problemas frequentes e respetivas soluções
  - Guia de depuração: metodologias sistemáticas de resolução de problemas
  - Técnicas e ferramentas de diagnóstico avançadas
  - Monitorização e otimização do desempenho

- **Recursos e referências**
  - Folha de consulta rápida de comandos: referência rápida para comandos essenciais
  - Glossário: definições abrangentes de termos e siglas
  - Perguntas frequentes: respostas detalhadas a perguntas comuns
  - Ligações a recursos externos e contactos da comunidade

- **Exemplos e modelos**
  - Exemplo de aplicação Web simples
  - Modelo de implementação de site estático
  - Configuração de aplicação em contentor
  - Padrões de integração de bases de dados
  - Exemplos de arquitetura de microsserviços
  - Implementações de funções sem servidor

#### Funcionalidades
- **Suporte multiplataforma**: Guias de instalação e configuração para Windows, macOS e Linux
- **Vários níveis de competências**: Conteúdos concebidos para estudantes e programadores profissionais
- **Foco prático**: Exemplos práticos e cenários do mundo real
- **Cobertura abrangente**: Dos conceitos básicos aos padrões empresariais avançados
- **Abordagem que privilegia a segurança**: Boas práticas de segurança integradas em todo o conteúdo
- **Otimização de custos**: Orientações para implementações económicas e gestão de recursos

#### Qualidade da documentação
- **Exemplos de código detalhados**: Exemplos de código práticos e testados
- **Instruções passo a passo**: Orientações claras e práticas
- **Tratamento abrangente de erros**: Resolução de problemas comuns
- **Integração de boas práticas**: Normas e recomendações do setor
- **Compatibilidade de versões**: Atualizado com os serviços Azure e as funcionalidades do azd mais recentes

## Melhorias futuras planeadas

### Versão 3.1.0 (Planeado)
#### Expansão da plataforma de IA
- **Suporte para vários modelos**: Padrões de integração para Hugging Face, Azure Machine Learning e modelos personalizados
- **Estruturas de agentes de IA**: Modelos para implementações de LangChain, Semantic Kernel e AutoGen
- **Padrões RAG avançados**: Opções de bases de dados vetoriais além do Azure AI Search (Pinecone, Weaviate, etc.)
- **Observabilidade de IA**: Monitorização melhorada do desempenho dos modelos, da utilização de tokens e da qualidade das respostas

#### Experiência de desenvolvimento
- **Extensão do VS Code**: Experiência de desenvolvimento integrada com AZD e Microsoft Foundry
- **Integração com o GitHub Copilot**: Geração de modelos AZD assistida por IA
- **Tutoriais interativos**: Exercícios práticos de programação com validação automatizada para cenários de IA
- **Conteúdos em vídeo**: Tutoriais em vídeo complementares para aprendizagem visual, centrados em implementações de IA

### Versão 4.0.0 (Planeado)
#### Padrões empresariais de IA
- **Estrutura de governação**: Governação de modelos de IA, conformidade e registos de auditoria
- **IA multi-inquilino**: Padrões para disponibilizar serviços de IA isolados a vários clientes
- **Implementação de IA na periferia**: Integração com Azure IoT Edge e instâncias de contentores
- **IA na cloud híbrida**: Padrões de implementação multicloud e híbrida para cargas de trabalho de IA

#### Funcionalidades avançadas
- **Automatização de pipelines de IA**: Integração de MLOps com pipelines do Azure Machine Learning
- **Segurança avançada**: Padrões de confiança zero, pontos finais privados e proteção avançada contra ameaças
- **Otimização do desempenho**: Estratégias avançadas de otimização e dimensionamento para aplicações de IA de elevado débito
- **Distribuição global**: Padrões de distribuição de conteúdos e colocação em cache na periferia para aplicações de IA

### Versão 3.0.0 (Planeado) - Substituído pela versão atual
#### Adições propostas — agora implementadas na v3.0.0
- ✅ **Conteúdos centrados na IA**: Integração abrangente com o Microsoft Foundry (Concluído)
- ✅ **Tutoriais interativos**: Laboratório prático de IA (Concluído)
- ✅ **Módulo de segurança avançada**: Padrões de segurança específicos de IA (Concluído)
- ✅ **Otimização do desempenho**: Estratégias de otimização de cargas de trabalho de IA (Concluído)

### Versão 2.1.0 (Planeado) - Parcialmente implementado na versão 3.0.0
#### Melhorias menores — algumas concluídas na versão atual
- ✅ **Exemplos adicionais**: Cenários de implementação centrados na IA (Concluído)
- ✅ **FAQ alargada**: Perguntas e resolução de problemas específicos de IA (Concluído)
- **Integração de ferramentas**: Guias melhorados de integração com IDE e editores
- ✅ **Expansão da monitorização**: Padrões específicos de monitorização e alertas de IA (Concluído)

#### Ainda planeado para uma versão futura
- **Documentação adaptada a dispositivos móveis**: Design adaptável para aprendizagem em dispositivos móveis
- **Acesso offline**: Pacotes de documentação transferíveis
- **Integração melhorada com IDE**: Extensão do VS Code para fluxos de trabalho de AZD + IA
- **Painel da comunidade**: Métricas da comunidade e acompanhamento das contribuições em tempo real

## Contribuir para o registo de alterações

### Comunicar alterações
Ao contribuir para este repositório, certifique-se de que as entradas do registo de alterações incluem:

1. **Número da versão**: De acordo com o controlo de versões semânticas (major.minor.patch)
2. **Data**: Data de lançamento ou atualização no formato AAAA-MM-DD
3. **Categoria**: Adicionado, Alterado, Obsoleto, Removido, Corrigido, Segurança
4. **Descrição clara**: Descrição concisa das alterações efetuadas
5. **Avaliação do impacto**: De que forma as alterações afetam os utilizadores existentes

### Categorias de alterações

#### Adicionado
- Novas funcionalidades, secções de documentação ou capacidades
- Novos exemplos, modelos ou recursos de aprendizagem
- Ferramentas, scripts ou utilitários adicionais

#### Alterado
- Modificações à funcionalidade ou documentação existentes
- Atualizações para melhorar a clareza ou a precisão
- Reestruturação do conteúdo ou da organização

#### Obsoleto
- Funcionalidades ou abordagens que estão a ser descontinuadas
- Secções da documentação cuja remoção está prevista
- Métodos para os quais existem alternativas melhores

#### Removido
- Funcionalidades, documentação ou exemplos que já não são relevantes
- Informações desatualizadas ou abordagens obsoletas
- Conteúdo redundante ou consolidado

#### Corrigido
- Correções de erros na documentação ou no código
- Resolução de problemas ou questões comunicados
- Melhorias da precisão ou funcionalidade

#### Segurança
- Melhorias ou correções relacionadas com a segurança
- Atualizações das melhores práticas de segurança
- Resolução de vulnerabilidades de segurança

### Diretrizes de controlo de versões semânticas

#### Versão principal (X.0.0)
- Alterações incompatíveis que exigem ação por parte do utilizador
- Reestruturação significativa do conteúdo ou da organização
- Alterações que modificam a abordagem ou metodologia fundamental

#### Versão secundária (X.Y.0)
- Novas funcionalidades ou adições de conteúdo
- Melhorias que mantêm a compatibilidade com versões anteriores
- Exemplos, ferramentas ou recursos adicionais

#### Versão de correção (X.Y.Z)
- Correções de erros
- Melhorias menores ao conteúdo existente
- Esclarecimentos e pequenas melhorias

## Comentários e sugestões da comunidade

Encorajamos ativamente os comentários da comunidade para melhorar este recurso de aprendizagem:

### Como enviar comentários
- **Problemas no GitHub**: Comunique problemas ou sugira melhorias (São bem-vindos problemas específicos de IA)
- **Debates no Discord**: Partilhe ideias e interaja com a comunidade Microsoft Foundry
- **Pedidos de pull**: Contribua diretamente para melhorar o conteúdo, especialmente os modelos e guias de IA
- **Discord do Microsoft Foundry**: Participe no #canal do Azure para debates sobre AZD + IA
- **Fóruns da comunidade**: Participe em debates mais abrangentes para programadores do Azure

### Categorias de comentários
- **Precisão do conteúdo de IA**: Correções às informações sobre integração e implementação de serviços de IA
- **Experiência de aprendizagem**: Sugestões para melhorar o percurso de aprendizagem de programadores de IA
- **Conteúdo de IA em falta**: Pedidos de modelos, padrões ou exemplos adicionais de IA
- **Acessibilidade**: Melhorias para responder a diferentes necessidades de aprendizagem
- **Integração de ferramentas de IA**: Sugestões para uma melhor integração nos fluxos de trabalho de desenvolvimento de IA
- **Padrões de IA para produção**: Pedidos de padrões de implementação de IA empresariais

### Compromisso de resposta
- **Resposta a problemas**: No prazo de 48 horas para problemas comunicados
- **Pedidos de funcionalidades**: Avaliação no prazo de uma semana
- **Contribuições da comunidade**: Revisão no prazo de uma semana
- **Problemas de segurança**: Prioridade imediata com resposta acelerada

## Calendário de manutenção

### Atualizações regulares
- **Revisões mensais**: Precisão do conteúdo e validação de ligações
- **Atualizações trimestrais**: Adições e melhorias importantes ao conteúdo
- **Revisões semestrais**: Reestruturação e melhoria abrangentes
- **Lançamentos anuais**: Atualizações de versão principal com melhorias significativas

### Monitorização e garantia de qualidade
- **Testes automatizados**: Validação regular de exemplos de código e ligações
- **Integração dos comentários da comunidade**: Incorporação regular das sugestões dos utilizadores
- **Atualizações tecnológicas**: Alinhamento com os serviços Azure e lançamentos do azd mais recentes
- **Auditorias de acessibilidade**: Revisão regular dos princípios de design inclusivo

## Política de suporte de versões

### Suporte da versão atual
- **Versão principal mais recente**: Suporte completo com atualizações regulares
- **Versão principal anterior**: Atualizações de segurança e correções críticas durante 12 meses
- **Versões antigas**: Apenas suporte da comunidade, sem atualizações oficiais

### Orientações para a migração
Quando são lançadas versões principais, fornecemos:
- **Guias de migração**: Instruções passo a passo para a transição
- **Notas de compatibilidade**: Detalhes sobre alterações incompatíveis
- **Suporte de ferramentas**: Scripts ou utilitários para ajudar na migração
- **Suporte da comunidade**: Fóruns dedicados a questões sobre migração

---

**Navegação**
- **Lição anterior**: [Guia de estudo](resources/study-guide.md)
- **Lição seguinte**: Regressar a [README principal](README.md)

**Mantenha-se a par das novidades**: Siga este repositório para receber notificações sobre novos lançamentos e atualizações importantes dos materiais de aprendizagem.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->