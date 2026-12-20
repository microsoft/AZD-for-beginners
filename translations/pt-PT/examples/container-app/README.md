# Exemplos de Deployment de Container App com AZD

Esta diretoria contém dois exemplos de aprendizagem com código fonte, Dockerfiles,
infraestrutura Bicep e `azure.yaml`. Nenhum deles está preparado para produção.

## Escolha um exemplo

| Exemplo | O que está implementado | Pré-requisito |
|---|---|---|
| [API Flask Simples](../../../../examples/container-app/simple-flask-api) | API CRUD simples em Python, itens em memória, sondas de integridade, escalabilidade HTTP | Conhecimentos básicos de CLI e HTTP |
| [Microsserviços de dois serviços](../../../../examples/container-app/microservices) | Gateway Node.js, serviço interno de produto Python apenas leitura, telemetria e escalabilidade | Completar primeiro o exemplo de serviço único |

Reserve 30–60 minutos incluindo configuração e verificação. Os tempos de provisão do Azure variam.

## Pré-requisitos

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) para comandos de verificação
- Docker com o seu daemon a correr para construir estas imagens de container
- Uma subscrição Azure com permissões de criação de recursos e quota regional suficiente
- Bash para os exemplos de shell, ou comandos equivalentes em PowerShell

```bash
azd version
az version
docker info
azd auth login
az login
```

As duas ferramentas têm sessões de início de sessão separadas. Utilize uma versão estável atual do azd; a versão atual
validada no momento da revisão (2026-12-10) é a 1.40.1. As declarações sobre versões mínimas anteriores não constituem uma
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
ler, atualizar e eliminar um item, e para inspecionar logs.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

O provisionamento inicial usa uma imagem pública hello-world na porta 80. Os ficheiros
de parâmetros Bicep específicos do serviço permitem que `azd deploy` substitua
por uma imagem da aplicação construída e pela porta/probes corretas da aplicação (8000 para Flask/produto, 8080 para o gateway).
Mantenha estes ficheiros com as suas definições `azure.yaml` `module`.

## Configuração: o que altera o quê

`azure.yaml` seleciona diretórios de origem, linguagens, hosts e módulos de implantação.
CPU/memória do contentor, ingress, probes, contagens de réplicas e regras de escala são definidas
em **Bicep**, e não em propriedades arbitrárias de serviço `resources`, `scale` ou `regions`.

`azd env set SOME_VALUE ...` guarda um valor localmente. Altera um recurso implantado
apenas quando um parâmetro, mapeamento de ambiente ou hook consome explicitamente esse valor.
valor. Estes exemplos não consomem `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`, ou definições canária personalizadas dos valores do ambiente azd.
Edite o Bicep relevante e execute `azd up` para reprovisionar e implantar.

Não coloque o código da aplicação sob `infra/`. `project` deve apontar para o diretório fonte
que contém o Dockerfile e o manifesto de dependências.

## Monitorização e custos

- `azd monitor --logs` abre uma vista do portal; não é um fluxo de registos de terminal.
  Utilize `az containerapp logs show --follow` com o nome real do recurso.
- A API simples escreve os registos stdout recolhidos através do Container Apps/Log Analytics.
  O recurso do Application Insights aprovisionado não é instrumentado automaticamente.
- O gateway de microsserviços utiliza o SDK do Application Insights para Node.js; o serviço Python
  utiliza a distribuição Microsoft OpenTelemetry suportada para pedidos Flask,
  dependências suportadas e registos da aplicação, quando a respetiva cadeia de ligação está definida.
- A redução da escala para zero pode reduzir os custos de computação, mas o registo de contentores e a ingestão de registos/de armazenamento
  podem continuar a ter custos. As predefinições dos microsserviços mantêm as réplicas em execução.
  Faça uma estimativa para a sua região e utilização na
  [calculadora de preços do Azure](https://azure.microsoft.com/pricing/calculator/).

## Padrões avançados — implementações não incluídas

Estas são direções de design, não projetos locais adicionais ou trechos para copiar e correr:

- **Dados persistentes e autenticação:** substituir armazenamentos em memória e adicionar
  autenticação/autorização Microsoft Entra ID antes da produção.
- **Blue-green/canary:** usar modo de múltiplas revisões em Container Apps, etiquetas de revisão,
  pesos de tráfego, verificação de saúde e procedimentos de rollback.
  Não existe configuração `deploymentStrategy: canary` azd nestes exemplos.
  Veja [gestão de revisões](https://learn.microsoft.com/azure/container-apps/revisions).
- **Multi-região:** criar ambientes e apps separados em Bicep e desenhar
  encaminhamento global e consistência de dados. Uma lista de serviços `regions` não é um mecanismo de
  implementação azd.
- **Trabalhadores de fila:** adicionar código do trabalhador, dependências, recursos de fila, uma identidade gerida
  com funções no plano de dados, e uma regra de escala autenticada. Não copie
  um caminho `src/worker` vazio e espere um projeto funcional.
- **Dapr:** provisionar componentes, configurar o sidecar, instalar o SDK correspondente,
  e implementar tratamento de erros de estado/pub-sub.
- **Segredos:** usar identidade gerida e atribuições de funções sempre que possível. Apenas
  criar um Key Vault não concede acesso às aplicações nem carrega segredos.

## Versões e verificações de regressão locais

As imagens utilizam Node.js 26 LTS e Python 3.15. Microsoft OpenTelemetry 1.6.0
declara `Python >=3.10` sem um limite superior; os seus classificadores do PyPI atualmente
listam versões até à 3.14, o que não constitui uma exclusão explícita da 3.15.
As dependências estão fixadas em versões estáveis verificadas em 2026-12-10.

• **APIs de Python**: Flask 3.1.3, Werkzeug 3.1.9 e Gunicorn 27.0.1.
• **Gateway**: Express 5.3.0, Axios 1.22.0 e Application Insights 3.17.1.
  `npm ci` utiliza o ficheiro de bloqueio confirmado por hash que foi incluído no repositório.
  as substituições de compatibilidade mantêm o exportador `1.0.0-beta.47` e a API OpenTelemetry
  `1.9.1` para o grafo OpenTelemetry 2.x do SDK; o exportador `beta.48` inclui um
  grafo 3.x incompatível. O teste de regressão real com o SDK ativado protege este limite.
• **Telemetria de Python**: `microsoft-opentelemetry` 1.6.0 substitui o descontinuado
  `opencensus-ext-azure`. A sua distribuição estável inclui versões preliminares upstream das
  instrumentações OpenTelemetry/exportadores; este é o conjunto de dependências do pacote suportado,
  não uma afirmação de que todos os pacotes transitivos são GA.
• **Obtenção de imagens**: cada aplicação tem a sua própria identidade gerida atribuída pelo utilizador com âmbito
  ao registo `AcrPull`; as palavras-passe de administrador do registo estão desativadas. A entidade principal que implementa
  precisa de permissão para criar atribuições de funções, além de recursos.
  `LegacyRegistryPermissions` seleciona explicitamente o modo RBAC do ACR para `AcrPull`;
  a mudança para ABAC requer funções de repositório diferentes.

Siga primeiro os comandos de teste da origem de cada exemplo. Depois, a partir da raiz do repositório,
execute os testes de fumo HTTP partilhados contra **apenas os seus contentores locais**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

Publique a porta 8000 do produto como porta 8001 do anfitrião para verificações diretas do produto.
Os URLs não definidos ignoram essa amostra. Pare apenas o contentor do produto e, em seguida, teste o tratamento
de falhas com `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
e o mesmo comando unittest (deixe `PRODUCT_URL` por definir). Reinicie-o depois.
Os testes abrangem operações CRUD reais, produtos só de leitura, encaminhamento pelo gateway e falhas 503 sanitizadas
Não são necessárias operações do Azure nem credenciais.

Referências oficiais: [Ciclo de vida do Python](https://devguide.python.org/versions/),
[Versões do Node.js](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Suporte da API e do runtime do Microsoft OpenTelemetry 1.6.0](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[Histórico de versões upstream](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
e [Recomendação de integração inicial da Microsoft](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

As compilações do Docker utilizam por predefinição o PyPI público/npm. Se o seu ambiente utilizar um
espelho anónimo aprovado, indique `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` ou
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`. Nunca coloque credenciais em build
arguments, ficheiros de bloqueio, `.env` ficheiros, nem código-fonte submetido.
com `npm install --package-lock-only --omit-lockfile-registry-resolved` para que
feeds específicos do ambiente/URLs de contas não sejam registados; os hashes de integridade permanecem.

Os modelos Bicep utilizam APIs estáveis:
[Container Apps/ambientes 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
e [grupos de recursos 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
A compilação local não comprova que a implementação será bem-sucedida; os pacotes de tipos Bicep mais antigos podem
avisar que o esquema mais recente do Registry não está disponível.

### Instantâneo de validação — 2026-12-10

A imagem do gateway foi criada com êxito no motor Docker ARM64 local
(Node.js 26.15.0). Ambas as imagens Python foram reconstruídas e testadas com
`--platform linux/amd64`, a executar Python 3.15.3. Todas as imagens são executadas com o UID 1000. Um mirror anónimo aprovado
de pacotes foi utilizado porque os handshakes TLS da CDN pública de pacotes falharam no
ambiente de teste; não foram desativadas verificações de certificados nem utilizadas versões inferiores.
`azd` define por predefinição as compilações de imagens do Container Apps como AMD64; os testes locais das imagens não são um
substituto para validar a implementação e a ingestão de telemetria no Azure.

• **Testes do código-fonte**: Flask 5/5, produto 6/6, gateway 8/8 passaram, incluindo um
  tempo limite real de cinco segundos em cada rota de produto do gateway. Ambas as imagens Python passaram
  `python -m pip check`; o gateway `npm ls --omit=dev` não reportou problemas.
• **Testes de verificação HTTP**: as três suites passaram com os contentores construídos em
  portas loopback atribuídas dinamicamente. Parar apenas o contentor do produto
  produziu respostas 503 sanitizadas do gateway; reiniciá-lo restabeleceu as respostas 200.
  As passagens com o serviço/parado e reiniciado ignoraram intencionalmente as duas suites não relacionadas.
  Essas verificações de ponta a ponta usaram inicialmente Python 3.14; após a atualização para 3.15.3,
  ambas as imagens Python passaram nos testes do código-fonte, nas verificações de dependências e nas verificações reais
  de CRUD HTTP do Gunicorn/só de leitura, novamente em AMD64.
• **Arranque da telemetria**: o exportador de consola da distribuição Microsoft instalada
  emitiu, sem ligação à rede, um span real de pedido do Flask. A exportação e a ingestão no Azure não foram
  testadas. As regressões de acompanhamento com a telemetria ativada reproduziram a ausência de
  spans SERVER antes de corrigir a ordem de importação da framework. O Node também precisou de um grafo de dependências OpenTelemetry limpo e
  compatível: as versões mistas anteriores da API
  deixavam um provider no-op, apesar de os testes apenas HTTP passarem. O ficheiro de lock
  é gerado sem os avisos anteriores de resolução de peer dependencies, e o SDK real
  exporta agora localmente os spans de pedido capturados/e de dependências, com um ID de rastreio partilhado.
• **Infraestrutura**: estes comandos executados apenas localmente compilaram ambos os modelos principais
  e os respetivos módulos de serviço com Bicep 0.48.1:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

O compilador emitiu um aviso `BCP081` para a API de Registo 2026-11-01 (tipos ainda não presentes no
pacote local do compilador) e recomendou uma versão mais recente do Bicep; nenhuma ferramenta global foi
atualizada. `git diff --check -- examples/container-app` passou. O verificador
offline de hiperligações do repositório validou os três READMEs editados: 15 hiperligações locais, zero
falhas (executado num contentor descartável, porque o sistema anfitrião não tinha Markdown).
Nenhuma operação em recursos do Azure
ou implementação na cloud, publicação de imagens ou verificação de telemetria em direto
foi realizada para estes exemplos. O aprovisionamento/e a implementação e a propagação do Azure RBAC
continuam a ser verificações de integração separadas.

## Limpeza

A partir do diretório do exemplo:

```bash
azd down
```

Reveja os avisos de eliminação e confirme que o grupo de recursos dedicado foi removido.
Não use estes exemplos como base de produção sem design e testes adicionais.

[Índice de exemplos](../README.md) · [Página inicial do curso](../../README.md) ·
[Documentação de Container Apps](https://learn.microsoft.com/azure/container-apps/) ·
[Reportar um problema](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->