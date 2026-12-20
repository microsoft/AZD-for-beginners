# Exemplos de Implantação de Container App com AZD

Este diretório contém dois exemplos de aprendizado com código-fonte, Dockerfiles,
infraestrutura Bicep e `azure.yaml`. Nenhum deles é preparado para produção.

## Escolha um exemplo

| Exemplo | O que é implementado | Pré-requisito |
|---|---|---|
| [API Flask Simples](../../../../examples/container-app/simple-flask-api) | API CRUD Python simples, itens em memória, sondas de integridade, escala HTTP | Conhecimentos básicos de CLI e HTTP |
| [Microsserviços com dois serviços](../../../../examples/container-app/microservices) | Gateway Node.js, serviço de produto Python somente leitura interno, telemetria e escalabilidade | Completar primeiro o exemplo de serviço único |

Reserve de 30 a 60 minutos incluindo configuração e verificação. O tempo para provisionar Azure varia.

## Pré-requisitos

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) para comandos de verificação
- Docker com seu daemon em execução para construir essas imagens de container
- Uma assinatura Azure com permissões para criação de recursos e cota regional suficiente
- Bash para os exemplos de shell, ou comandos PowerShell equivalentes

```bash
azd version
az version
docker info
azd auth login
az login
```

As duas ferramentas têm sessões de login separadas. Use uma versão estável atual do azd; a versão atual
validada no momento da revisão (2026-12-10) é 1.40.1. Alegações antigas sobre a versão mínima não são uma
garantia de compatibilidade.

## Início rápido

A partir da raiz do repositório:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Esperado: HTTP 200 com `"status": "healthy"`. Siga o README de exemplo para criar,
ler, atualizar e excluir um item, e para inspecionar logs.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

O provisionamento inicial usa uma imagem pública hello-world na porta 80. Específico do serviço
Os arquivos de parâmetro Bicep permitem que `azd deploy` substitua por ele a imagem do aplicativo compilado
e a porta/probes correta do app (8000 para Flask/produto, 8080 para o gateway).
Mantenha esses arquivos com suas configurações `azure.yaml` `module`.

## Configuração: o que altera o quê

`azure.yaml` seleciona diretórios de origem, idiomas, hosts e módulos de implantação.
CPU/memória do contêiner, ingressos, sondagens, contagem de réplicas e regras de escalonamento são definidos
em **Bicep**, não em propriedades arbitrárias de serviço `resources`, `scale` ou `regions`.

`azd env set SOME_VALUE ...` armazena um valor localmente. Ele só altera um recurso implantado
quando um parâmetro, mapeamento de ambiente ou hook consome explicitamente esse
valor. Esses exemplos não consomem `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE` ou configurações personalizadas de canário a partir dos valores de ambiente do azd.
Edite o Bicep relevante e execute `azd up` para reprovisionar e implantar.

Não coloque o código-fonte do aplicativo sob `infra/`. `project` deve apontar para o diretório de origem que contém o Dockerfile e o manifesto de dependências.

## Monitoramento e custos

- `azd monitor --logs` abre uma visualização do portal; não é um fluxo de logs do terminal.
  Use `az containerapp logs show --follow` com o nome real do recurso.
- A API simples grava logs de stdout coletados por meio do Container Apps/Log Analytics.
  O recurso provisionado do Application Insights não é instrumentado automaticamente.
- O gateway de microsserviços usa o SDK do Application Insights para Node.js; o serviço Python
  usa a distribuição Microsoft OpenTelemetry compatível com solicitações do Flask,
  dependências compatíveis e logs da aplicação quando sua cadeia de conexão está definida.
- A escala para zero pode reduzir os custos de computação, mas o registro de contêineres e a ingestão de logs/armazenamento
  ainda podem gerar custos. Os padrões dos microsserviços mantêm as réplicas em execução.
  Faça uma estimativa para sua região e seu uso na
  [Calculadora de preços do Azure](https://azure.microsoft.com/pricing/calculator/).

## Padrões avançados — implementações não incluídas

Estas são direções de design, não projetos locais adicionais ou trechos para copiar e executar:

- **Dados persistentes e autenticação:** substitua armazenamentos em memória e adicione
  autenticação/autorização Microsoft Entra ID antes da produção.
- **Blue-green/canary:** use o modo de múltiplas revisões do Container Apps, rótulos de revisão,
  pesos de tráfego, verificação de integridade e procedimentos de rollback.
  Não há `deploymentStrategy: canary` configuração do azd nestes exemplos.
  Veja [gerenciamento de revisões](https://learn.microsoft.com/azure/container-apps/revisions).
- **Multirregião:** crie ambientes e aplicativos separados no Bicep e planeje
  roteamento global e consistência de dados. Uma lista de serviços `regions` não é um
  mecanismo de implantação do azd.
- **Trabalhadores de fila:** adicione fonte do trabalhador, dependências, recursos de fila,
  uma identidade gerenciada com papéis no plano de dados, e uma regra de escala autenticada.
  Não copie um caminho vazio `src/worker` e espere um projeto executável.
- **Dapr:** provisione componentes, configure o sidecar, instale o SDK correspondente,
  e implemente tratamento de erros de estado/pub-sub.
- **Segredos:** use identidade gerenciada e atribuições de função sempre que possível. Apenas
  criar um Key Vault não concede acesso às aplicações nem carrega segredos.

## Verificações de regressão de versões e locais

As imagens usam Node.js 26 LTS e Python 3.15. Microsoft OpenTelemetry 1.6.0
declara `Python >=3.10` sem limite superior; seus classificadores no PyPI atualmente
listam versões até a 3.14, o que não é uma exclusão explícita da 3.15.
As dependências estão fixadas em versões estáveis verificadas em 2026-12-10.

• **APIs do Python**: Flask 3.1.3, Werkzeug 3.1.9 e Gunicorn 27.0.1.
• **Gateway**: Express 5.3.0, Axios 1.22.0 e Application Insights 3.17.1.
  `npm ci` usa o arquivo de bloqueio versionado e com integridade verificada.
  As substituições de compatibilidade mantêm o exportador `1.0.0-beta.47` e a API do OpenTelemetry
  `1.9.1` para o grafo OpenTelemetry 2.x do SDK; o exportador `beta.48` inclui um
  grafo 3.x incompatível. A regressão real com o SDK habilitado protege esse limite.
• **Telemetria do Python**: `microsoft-opentelemetry` 1.6.0 substitui o pacote descontinuado
  `opencensus-ext-azure`. Sua distribuição estável inclui versões upstream em pré-lançamento
  instrumentações do OpenTelemetry/exportadores; este é o conjunto de dependências do pacote compatível
  e não uma afirmação de que todo pacote transitivo é GA.
• **Extração de imagens**: cada aplicativo tem sua própria identidade gerenciada atribuída pelo usuário com
  escopo no registro `AcrPull`; as senhas de administrador do registro estão desabilitadas. A
  entidade principal da implantação precisa de permissão para criar atribuições de função, além de recursos.
  `LegacyRegistryPermissions` seleciona explicitamente o modo RBAC do ACR para `AcrPull`;
  a mudança para ABAC exige funções de repositório diferentes.

Primeiro, siga os comandos de teste de origem de cada exemplo. Em seguida, na raiz do repositório,
execute os testes de fumaça HTTP compartilhados contra **somente seus contêineres locais**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

Publique a porta 8000 do produto como porta 8001 do host para as verificações diretas do produto.
URLs não definidas ignoram essa amostra. Pare apenas o contêiner do seu produto e, em seguida, teste o tratamento de falhas
com `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
e o mesmo comando unittest (mantenha `PRODUCT_URL` sem definir). Reinicie-o depois.
Os testes abrangem operações CRUD reais, produtos somente leitura, encaminhamento pelo gateway e falhas 503 sanitizadas
503. Não são necessárias operações nem credenciais do Azure.

Referências oficiais: [Ciclo de vida do Python](https://devguide.python.org/versions/),
[Versões do Node.js](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Suporte à API e ao runtime do Microsoft OpenTelemetry 1.6.0](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[histórico de versões upstream](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
e [recomendação de onboarding da Microsoft](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

As compilações do Docker usam o PyPI público por padrão/npm. Se o seu ambiente usar um
espelho anônimo aprovado, passe `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` ou
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`. Nunca inclua credenciais nos argumentos de compilação
arquivos de lock, `.env` ou no código-fonte commitado. Gere novamente o lock do npm
com `npm install --package-lock-only --omit-lockfile-registry-resolved` para que
URLs de contas de feeds específicas do ambiente/não sejam registradas; os hashes de integridade permanecem.

Os modelos do Bicep usam APIs estáveis:
[Container Apps/ambientes 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registro 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
e [grupos de recursos 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
A compilação local não comprova o sucesso da implantação; os pacotes de tipos do Bicep mais antigos podem
emitir um aviso de que o esquema mais recente de Registry não está disponível.

### Instantâneo de validação — 2026-12-10

A imagem do gateway foi criada com sucesso no mecanismo Docker ARM64 local
(Node.js 26.15.0). As duas imagens Python foram recriadas e testadas com
`--platform linux/amd64`, executando Python 3.15.3. Todas as imagens são executadas com UID 1000. Foi usado um espelho anônimo aprovado de
pacotes porque os handshakes TLS da CDN pública de pacotes falharam no
ambiente de teste; nenhuma verificação de certificado foi desativada e nenhuma versão foi rebaixada.
`azd` configura as compilações de imagens do Container Apps como AMD64 por padrão; os testes locais das imagens não substituem a
validação da implantação e da ingestão de telemetria no Azure.

• **Testes de código-fonte**: Flask 5/5, produto 6/6, gateway 8/8 aprovados, incluindo um
  tempo limite de cinco segundos em cada rota de produto do gateway. Ambas as imagens Python passaram
  `python -m pip check`; gateway `npm ls --omit=dev` não relatou problemas.
• **Testes básicos HTTP**: as três suítes passaram nos contêineres compilados em
  portas de loopback atribuídas dinamicamente. Parar apenas o contêiner do produto
  gerou respostas 503 sanitizadas do gateway; reiniciá-lo restaurou as respostas 200.
  As execuções com o serviço parado/e reiniciado ignoraram intencionalmente as duas suítes não relacionadas.
  Essas verificações de ponta a ponta usaram inicialmente o Python 3.14; após a atualização para a versão 3.15.3,
  ambas as imagens Python passaram novamente nos testes de código-fonte, nas verificações de dependências e nas verificações reais de
  CRUD HTTP do Gunicorn/somente leitura no AMD64.
• **Inicialização da telemetria**: o exportador de console da distribuição Microsoft instalada
  emitiu um span real de solicitação do Flask sem conexão à internet. A exportação e a ingestão no Azure não foram
  testadas. Regressões subsequentes com a telemetria habilitada reproduziram a ausência de spans
  SERVER antes da correção da ordem de importação do framework. O Node também precisou de um grafo de dependências do OpenTelemetry limpo e compatível: suas versões mistas anteriores da API
  deixaram um provedor no-op, apesar de os testes somente HTTP terem passado. O arquivo de lock corrigido
  é gerado sem os avisos anteriores de resolução de dependências peer, e o SDK real
  agora exporta spans capturados localmente de solicitação e
  dependência/com um ID de trace compartilhado.
• **Infraestrutura**: estes comandos executados apenas localmente compilaram os dois templates principais
  e seus módulos de serviço com o Bicep 0.48.1:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

O compilador avisou `BCP081` para a API Registry 2026-11-01 (tipos ainda não presentes no
pacote local do compilador) e anunciou uma versão mais recente do Bicep; nenhuma ferramenta global foi
atualizada. `git diff --check -- examples/container-app` foi aprovado. O repositório
verificador offline de links validou os três READMEs editados: 15 links locais, zero
falhas (executado em um contêiner descartável porque o host não tinha Markdown).
Não foram realizadas operações de recursos do Azure,
implantações na nuvem, publicação de imagens ou verificação de telemetria em tempo real
para estas amostras. Provisionamento/implantação e propagação do Azure RBAC
continuam sendo verificações de integração separadas.

## Limpeza

Do diretório de amostras:

```bash
azd down
```

Revise os prompts de exclusão e confirme que o grupo de recursos dedicado foi removido.
Não use essas amostras como base para produção sem um design e testes adicionais.

[Índice de exemplos](../README.md) · [Página inicial do curso](../../README.md) ·
[Documentação do Container Apps](https://learn.microsoft.com/azure/container-apps/) ·
[Reportar um problema](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->