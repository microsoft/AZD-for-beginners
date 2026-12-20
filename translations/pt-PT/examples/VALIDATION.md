# Registo de validação de exemplo

Data da revisão: **10 de dezembro de 2026**. Este registo distingue as aplicações locais executáveis
das estruturas de infraestrutura, dos excertos ilustrativos das lições e dos
projetos externos. Uma compilação bem-sucedida ou um teste simulado não comprova a implementação.

## Plano e referência de versões

1. Verificar os metadados das versões públicas e os ciclos de vida dos ambientes de execução/modelos suportados.
2. Atualizar as quatro aplicações locais e a infraestrutura de retalho, quando necessário.
3. Executar testes específicos das aplicações, compilações de contentores, validação da infraestrutura,
   verificações das ligações em inglês e a compilação rigorosa do workshop.
4. Efetuar testes isolados no Azure quando a autenticação, a quota regional e o acesso
   à rede o permitirem; registar explicitamente os impedimentos.
5. Rever as alterações à procura de credenciais antes de submeter o pedido de integração.

A versão estável atual do azd é
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
O contentor de desenvolvimento fixa esta versão principal da CLI; a etiqueta da `azd:0` funcionalidade tem uma
versão distinta. A versão principal mínima do pacote Foundry, **1.37.0**, continua a ser
um mínimo, não uma afirmação de que é a versão mais recente.

A versão 1.40.2 preserva aspas, barras invertidas e quebras de linha durante a substituição/de variáveis de ambiente em Bicep e Terraform.
Volte a executar `azd pipeline config` para os pipelines existentes
e reveja o tratamento das variáveis regeneradas. O suporte de fornecedores de extensões em
`azd infra generate` está em **pré-visualização**, e não é um requisito para estes exemplos.

| Dependência | Versão atual verificada | Fonte original |
|---|---|---|
| Python | 3.15.3 nas imagens de aplicações testadas | [Transferências de Python](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Versões do Node.js](https://nodejs.org/en/about/previous-releases) |
| Flask | 3.1.3 | [PyPI](https://pypi.org/project/Flask/) |
| Werkzeug | 3.1.9 | [PyPI](https://pypi.org/project/Werkzeug/) |
| Gunicorn | 27.0.1 | [PyPI](https://pypi.org/project/gunicorn/) |
| pyodbc | 5.5.0 | [PyPI](https://pypi.org/project/pyodbc/) |
| OpenAI Python | 3.66.0 | [PyPI](https://pypi.org/project/openai/) |
| Azure Identity | 1.27.1 | [PyPI](https://pypi.org/project/azure-identity/) |
| Distribuição Microsoft OpenTelemetry | 1.6.0 | [PyPI](https://pypi.org/project/microsoft-opentelemetry/) |
| Express | 5.3.0 | [npm](https://www.npmjs.com/package/express) |
| Axios | 1.22.0 | [npm](https://www.npmjs.com/package/axios) |
| Application Insights Node | 3.17.1 | [npm](https://www.npmjs.com/package/applicationinsights) |

Os metadados do registo não comprovam a instalação. A primeira instalação das dependências utilizou
um índice sem versões recentes do OpenAI. O PyPI público apresentava a versão 3.66.0, mas o ponto de acesso
aos metadados/à transferência do respetivo wheel falhou uma negociação TLS a partir do anfitrião de validação.
A mesma **etiqueta oficial da versão 3.66.0 no GitHub** foi instalada com sucesso e passou
`pip check`, seis testes de regressão simulados e inferência real. Não foram desativadas
verificações de certificados. O método de instalação padrão do PyPI continua dependente do acesso
da rede à CDN dos pacotes.

## Matriz de aplicações e infraestrutura

| Exemplo | Âmbito | Estado da validação |
|---|---|---|
| [API Flask](../../../examples/container-app/simple-flask-api) | Aplicação CRUD em memória | Imagem Python 3.15 AMD64, testes de regressão CRUD específicos, operações CRUD HTTP reais locais e implementadas, consistência das dependências, Bicep, pré-visualização do azd e implementação completa no Azure passaram |
| [Microsserviços](../../../examples/container-app/microservices) | Gateway e API de produtos só de leitura | Imagens Node 26/Python 3.15, testes de regressão específicos, recuperação de falhas HTTP/reais, Bicep, pré-visualizações/implementações no Azure, ingestão efetiva de pedidos ao servidor e três operações correlacionadas entre serviços passaram |
| [Base de dados](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 26 testes de regressão de contentores, ODBC 18 nativo, Gunicorn sem privilégios de root, Bicep/esquema, pré-visualização do Azure e implementação em West US 3 passaram. Duas execuções de inicialização, verificação de cinco produtos persistidos e da identidade SQL correta numa nova ligação e leituras HTTP reais com identidade gerida passaram |
| [Chat](../../../examples/azure-openai-chat) | CLI local, projeto Foundry sem palavra-passe/modelo | Seis testes de regressão, consistência das dependências, Bicep, validação de modelos do Azure, pré-visualização/empacotamento/aprovisionamento com azd 1.40.2, inferência real e histórico da conversa passaram |
| [Retalho](../../../examples/retail-multiagent-arm-template) | Infraestrutura e marcadores de posição hello-world | A implementação standard/numa única região, West US 3, e ambas as verificações HTTP dos marcadores passaram. Acompanhamento: 11 testes de regressão de privacidade de modelos/respostas/inferência real do inventário/embeddings passaram; o aprovisionamento completo em várias regiões continua bloqueado, conforme detalhado abaixo |

O modelo predefinido do chat `gpt-6.1-sol` (`2026-09-29`) e o modelo predefinido do inventário de retalho
`gpt-5.4-mini` (`2026-03-17`) constavam como `GenerallyAvailable` no catálogo de East US 2
Os embeddings de retalho utilizam `text-embedding-3-small` versão `1`, e não o modelo
de embeddings Ada antigo. Esta é uma observação datada, não uma garantia de disponibilidade
em todas as regiões ou subscrições. Verifique cada região individualmente e exclua as versões
obsoletas/retiradas antes do aprovisionamento.

A nova conta Foundry dedicada/o projeto/o modelo foram aprovisionados com sucesso. A inferência v1 real
sem palavra-passe devolveu a palavra pedida, com 31 tokens registados;
um segundo pedido utilizou corretamente o contexto anterior da conversa. A conta indica
`disableLocalAuth: true`. Não foi obtida nem guardada qualquer chave de API.

O teste de retalho demonstra por que motivo uma validação ARM bem-sucedida e uma quota de modelos
não constituem reservas de capacidade: o Search em East US 2 devolveu `InsufficientResourcesAvailable`.
A operação falhada foi analisada. Com aprovação explícita do utilizador, um teste separado
standard em West US 3/numa única região foi então aprovisionado com sucesso. Os pontos de acesso
provisórios de ambos os testes foram verificados e o recurso Search da repetição completa
indicou que o aprovisionamento do nível standard tinha sido bem-sucedido. Esses testes iniciais não
validaram o aprovisionamento em várias regiões, a inferência do inventário/dos embeddings, nem uma
aplicação de agente funcional. O acompanhamento abaixo acrescenta chamadas reais ao inventário e aos embeddings,
mas não afirma que exista uma aplicação de agente funcional.

A verificação completa dos modelos predefinidos também detetou falhas reais de configuração: o modelo de
inventário atual não estava disponível em West US 2 e o SKU regional de embeddings selecionado
não estava disponível em France Central. As predefinições utilizam agora West US 3 para o inventário e
`GlobalStandard` para os embeddings. Todas as verificações dos quatro modelos predefinidos/versões/SKU e da quota agregada
passam nas três regiões configuradas. O processamento global não
implica residência dos dados na região da conta.

A atualização da telemetria altera o comportamento, não se limita a atualizar dependências: os SDK têm de ser iniciados
antes da importação das respetivas frameworks Web. O grafo de dependências transitivas do OpenTelemetry do Node
também exigiu as substituições documentadas e compatíveis da API/do exportador; a mistura indiscriminada de
gerações de fornecedores produziu rastreio sem efeito. Os testes de regressão de spans reais do SDK cobrem agora
esta situação e as imagens Azure recompiladas emitiram spans de servidor de ambos os serviços com
IDs de operação partilhados. O exemplo simples de Flask continua a utilizar apenas stdout; um recurso Insights
não instrumenta automaticamente essa aplicação.

O teste SQL na cloud detetou duas falhas que as leituras simuladas não revelaram. O
utilizador da base de dados tem de corresponder ao **ID de cliente**, da identidade gerida e a
ligação ODBC tem de gerir uma única transação com um commit explícito. Um
`BEGIN TRANSACTION` anteriormente aninhado registava sucesso sem persistir o esquema,
as linhas iniciais ou o utilizador. Os testes de regressão com estado cobrem agora commit e rollback.
A imagem recompilada concluiu a inicialização duas vezes; uma nova ligação de administrador
verificou depois exatamente cinco linhas persistidas e o utilizador SQL correspondente ao ID de cliente. A
identidade gerida da aplicação implementada devolveu a resposta de estado esperada, cinco
produtos com os campos JSON e preços exatos, os detalhes correspondentes de um produto e um
404 correto para um produto inexistente. A autenticação SQL exclusiva do Entra está ativada e
a autenticação de administrador do registo está desativada.

A primeira região SQL devolveu `ProvisioningDisabled`; uma repetição em
West US 3, explicitamente aprovada, teve sucesso. O endereço do proxy HTTPS do anfitrião de validação também
era diferente do endereço da sua ligação SQL. Apenas o endereço de cliente exato observado pelo SQL
foi autorizado para a inicialização; não foram publicados tokens, endereços nem erros de ligação
em bruto.

Os recursos Foundry dedicados são mantidos a pedido do utilizador e podem
continuar a gerar encargos. A limpeza dos outros seis grupos de recursos de teste foi
autorizada e submetida. Está agora confirmada a ausência dos seis grupos temporários originais,
incluindo o grupo de microsserviços anteriormente pendente. Os recursos de retalho
do acompanhamento foram inicialmente mantidos para revisão; a respetiva limpeza, aprovada separadamente,
está agora concluída e a ausência do grupo foi verificada. A ausência do grupo de recurso
alternativo não utilizado também foi confirmada. Os recursos Foundry dedicados ao chat
continuam a ser mantidos. Nenhum grupo de recursos não relacionado foi visado.

## Cobertura do acompanhamento e planos de implementação segura

O acompanhamento utiliza texto de teste gerado e código-fonte público sem dados privados, não dados
privados da aplicação. As evidências públicas incluem versões de pacotes, IDs de commits públicos,
verificações e resultados; excluem credenciais, pontos de acesso privados, identificadores de contas e
recursos, listagens completas do ambiente em bruto, texto dos modelos e valores dos vetores.

As compilações e os testes locais são distintos da implementação na cloud. Os cinco planos de
implementação externa abaixo **não foram executados nem aprovados para aprovisionamento**; cada
um exige novas verificações de disponibilidade dos serviços, quota, permissões e privacidade.

### Chamadas reais ao inventário de retalho e aos embeddings

Uma tentativa isolada em várias regiões criou uma implementação de inventário em West US 3
e uma implementação de embeddings em France Central. O modelo de inventário respondeu corretamente
a uma pergunta sobre um produto/SKU fictício, com uma resposta concluída e uma utilização de
tokens positiva. O modelo de embeddings devolveu dois vetores finitos e não nulos, com índices únicos,
de **1536 dimensões**, com utilização positiva. Ambas as chamadas utilizaram
tokens Entra de curta duração na memória do processo; não foi obtida qualquer chave de API.

A estrutura standard em East US 2 continuou a encontrar uma falha de capacidade do Search após
uma validação ARM bem-sucedida e uma pré-visualização apenas de criação. Uma alternativa em
West US 3, explicitamente aprovada, foi depois bloqueada por uma restrição de aprovisionamento do serviço;
não criou nenhum grupo alternativo. As restantes tentativas de aprovisionamento foram interrompidas. O suporte do Azure
tem de resolver essa restrição; mudar identidades, regiões ou APIs não constitui
uma solução alternativa.

A pedido do utilizador, ambas as orquestrações ARM originais foram canceladas e
confirmadas como `Canceled`. Os recursos do acompanhamento concluídos foram inicialmente mantidos
para revisão. Posteriormente, o utilizador aprovou a eliminação apenas do grupo
de validação de retalho restante e manteve explicitamente o grupo Foundry dedicado ao chat.
A eliminação do grupo de retalho foi concluída e uma verificação explícita posterior confirma
a sua ausência. O grupo Foundry mantido continua presente; os seis grupos temporários
originais e o grupo alternativo não utilizado também foram verificados e estão ausentes.
A verificação final foi só de leitura: não foi novamente submetida qualquer eliminação, não foram
purgados itens eliminados de forma recuperável e não foi tentado mais nenhum aprovisionamento. Os recursos Foundry
mantidos ainda podem gerar encargos; os registos de faturação dos recursos eliminados podem sofrer atrasos.

A criação de novas contas primárias/de avaliação e uma estrutura completa em várias regiões continuam
**não certificadas**. A implementação Foundry do chat mantida não foi visada.

O [verificador sintético reutilizável de funcionamento básico](../../../examples/retail-multiagent-arm-template/verify_inference.py)
exige as quatro implementações e falha se alguma estiver em falta. As verificações da resposta,
da estrutura dos embeddings, do destino HTTPS, da recusa de redirecionamentos e da ocultação de dados em erros
estão cobertas pela suite de testes de retalho. Uma resposta HTTP bem-sucedida sem o texto esperado
completo, utilização positiva ou a estrutura de vetor exigida não é considerada uma aprovação.

### Compilação completa da imagem do contentor de desenvolvimento

A imagem com todas as funcionalidades é compilada com sucesso em **Python 3.15 Bookworm**. A
tentativa com Trixie revelou duas falhas de configuração: a funcionalidade Docker exigia a
seleção Docker CE (`moby: false`), e o pacote Azure CLI da distribuição tinha
importações de `monitor` e `rdbms` com falhas. O Bookworm instala o pacote Azure CLI da Microsoft
com o seu próprio ambiente Python; a CLI e a aplicação não precisam de utilizar
a mesma versão do interpretador. A instalação opcional de pacotes Node também foi
ajustada para evitar um percurso desnecessário e falhado no registo npm.

A imagem concluída foi
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
Indica Python da aplicação **3.15.2**, Azure CLI **2.94.1**, e Python
incluído na CLI **3.14.10**. A versão de correção do Python da imagem do contentor de desenvolvimento difere
da das imagens de aplicações 3.15.3 testadas separadamente; uma etiqueta com a mesma versão secundária
não implica uma versão de correção idêntica.

O **comando predefinido pós-criação continua a falhar na negociação TLS com o servidor público
de ficheiros do PyPI nesta rede de validação**. Com um espelho público
explicitamente selecionado e com certificado verificado, a pós-criação e a compilação rigorosa do workshop
passam. Nessa execução, `az monitor --help`, a ajuda do MySQL e a compilação efetiva de Bicep
também passam. O espelho é opcional e não está integrado na configuração predefinida; consulte
o [guia do contentor de desenvolvimento](../docs/chapter-01-foundation/dev-containers.md).
Não foi desativada qualquer verificação de certificados.

As compilações utilizaram uma cópia exportada do repositório público sem estado do Git/da cloud, perfis de utilizador,
agentes SSH, autenticação de registo, ficheiros de ambiente privados ou um socket Docker
do anfitrião montado. Não foi executado nenhum contentor privilegiado. A instalação da funcionalidade Docker
e as ferramentas de cliente estão cobertas; o comportamento do daemon privilegiado Docker-in-Docker e o
arranque interativo do VS Code/Codespaces **não** são certificados por estas verificações.

### Revisões fixas do código-fonte externo e âmbito da validação

O acompanhamento externo utiliza estes commits públicos exatos, não um ramo em atualização.
O denominador é **20 unidades de aplicação implementáveis**: declaradas separadamente
os serviços contam separadamente, enquanto uma imagem combinada da API/e do frontend conta uma vez.
A compilação do código-fonte, a criação de imagens de contentor, o teste HTTP local e a
implementação no Azure são níveis de evidência diferentes; nenhum substitui o seguinte.

| Repositório externo | Arquivado | Unidades | Commit público fixado |
|---|---|---:|---|
| todo-nodejs-mongo | Sim | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | Sim | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | Sim | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | Sim | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | Não | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | Não | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | Não | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | Não | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | Sim | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | Não | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

Os códigos-fonte arquivados continuam a ser referências históricas, independentemente de uma compilação
ser bem-sucedida. Os cinco planos abaixo aplicam-se apenas às referências mantidas e não
autorizam a execução na cloud nem alterações ao respetivo código upstream.

**Onze de 20 verificações ao nível da unidade concluídas:** quatro imagens de contentor, duas compilações de API C# # API
compilações de lançamento e compilações de cinco módulos Java/com (sete testes aprovados).
Apenas a imagem Go usou o caminho de pacote predefinido; as outras três imagens bem-sucedidas
usaram um mirror público explícito de Python. Ambas as# APIs C exigiram o
endpoint NuGet v2 oficial alternativo. Estas não são onze aprovações de aplicações
ponta a ponta nem de implementação no Azure. O resultado de Search abrange a imagem de backend, não
a preparação do frontend nem os hooks de implementação.

As outras **nove unidades não foram concluídas**. As transferências Python predefinidas falharam devido a problemas de TLS com ficheiros públicos; o npm continuou a apresentar erros internos de instalação ou falhou o TLS
com a verificação de certificados ativada e o TLS 1.2 selecionado. Um código de saída do npm igual a
zero não foi aceite como sucesso quando faltavam ferramentas de compilação obrigatórias.
A API Python todo arquivada também tem um problema independente nas dependências de teste:
os requisitos declarados omitem
pelo que a recolha dos testes falhou antes de qualquer `httpx`teste ou operação na base de dados.
Evidência externa de compilação ao nível da unidade

### Os caminhos do código-fonte abaixo são relativos aos repositórios públicos fixados. Os comandos

das linguagens foram executados dentro de contentores Linux descartáveis, nos diretórios indicados;
os comandos Java foram executados a partir da raiz do repositório. As linhas das imagens referem-se à
compilação
`docker build -f Dockerfile .` a partir do contexto público indicado, usando uma configuração de cliente Docker
de autenticação vazia, sem montar o respetivo socket num contentor. O código da aplicação upstream não foi alterado. As cópias dos Dockerfiles Python usaram
apenas um ajuste no transporte de pacotes.
As versões declaradas de SDK de base e
runtime das fontes externas foram testadas; não foram/modernizadas nem certificadas face à versão de referência local atual deste curso./Unidade
Caminho do código-fonte

| Comando e resultado | Frontend Node todo | API Node todo |
|---|---|---|
| : saída 0 com erro interno no processador de saída do npm; | `src/web` | `npm ci --include=dev`: saída 127, em falta `npm run build`SQL C `tsc` |
| API | `src/api` | Mesmo resultado da instalação; `npm run build`: saída 127, pré-compilação em falta `eslint` |
| SQL C# frontend | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` e `dotnet build Todo.Api.csproj -c Release --no-restore`: ambas com saída 0, dois avisos de nulabilidade |
| API de funções C# Mesmo restauro com configuração explícita: saída 0; | `src/web` | `npm ci --include=dev`: saída 0, incluindo o restauro gerado de WorkerExtensions `npm run build`Frontend de funções C `tsc` |
| : saída 0 com erro interno;# : saída 127, em falta | `src/api` | API Python todo `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`Compilação Docker predefinida: falha de TLS do PyPI. Compilação com mirror |
| : saída 0;# : saída 4 durante a importação, em falta | `src/web` | `npm ci --include=dev`. Não foi bem-sucedida nenhuma compilação de imagem com mirror `npm run build`Frontend Python todo `tsc` |
| : saída 0 com erro interno; | `src/api` | : saída 127, em falta `pip install -r requirements.txt -r requirements-test.txt`Node da Store `pytest -s -q tests`Compilação do Dockerfile: saída 1 em `httpx`; sem imagem |
| Python da Store | `src/web` | `npm ci --include=dev`Compilação de cópia do Dockerfile com mirror: saída 0 `npm run build`Go da Store `tsc` |
| Compilação do Dockerfile predefinido: saída 0; resposta local isolada da rede | `node-service` | devolveu a resposta predefinida esperada `npm install`Imagem combinada de AI Chat |
| Cópia do Dockerfile com mirror: saída 1 na configuração do NodeSource | `python-service` | do APT, após as dependências Python. A inicialização separada do pnpm falhou com TLS estrito; a compilação do frontend não foi iniciada |
| Imagem combinada de AI Agents | `go-service` | Mesmas falhas na fase de compilação da imagem e na inicialização do pnpm; a compilação do frontend não foi iniciada `GET /inventory?id=smoke` Imagem do backend Search |
| Compilação de cópia do Dockerfile com mirror: saída 0; frontend, testes, hooks e teste rápido na cloud não executados | `src` | Imagem da API Contoso Chat/Compilação de cópia do Dockerfile com mirror: saída 0; sem avaliação de inferência |
| Gateway de API Java | `src` | : saída 0, quatro testes |
| Clientes Java | `app/backend` | Mesmo comando Maven com |
| : saída 0, um teste | `src/api` | Veterinários Java/Mesmo comando Maven com |
| : saída 0, um teste | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`Consultas Java |
| Mesmo comando Maven com | `src/spring-petclinic-customers-service` | : saída 0, um teste `-pl spring-petclinic-customers-service`Agente de chat Java |
| Mesmo comando Maven com | `src/spring-petclinic-vets-service` | : saída 0; não foram comunicados testes nem invocado qualquer modelo `-pl spring-petclinic-vets-service`Os cinco frontends todo |
| APIs que falharam na compilação npm usaram | `src/spring-petclinic-visits-service` | com `-pl spring-petclinic-visits-service`e SSL estrito ainda |
| ativado. A tentativa partilhada | `src/spring-petclinic-chat-agent` | para os dois quickstarts de IA terminou com saída 1 devido a um alerta de handshake TLS. As verificações de sintaxe e as instalações de dependências concluídas não são contabilizadas como compilações de aplicações bem-sucedidas. `-pl spring-petclinic-chat-agent`A fonte Python alternativa foi |

selecionada explicitamente com/em espaços de compilação limpos, nunca como definição permanente no anfitrião.
`npm ci --include=dev` A verificação de certificados permaneceu ativada. Um mirror público constitui uma decisão separada `NODE_OPTIONS=--tls-max-v1.2` de confiança no fornecimento de pacotes, não uma forma de enviar dependências privadas ou
dados da aplicação; use uma fonte aprovada pela organização no seu próprio trabalho. `npm install -g pnpm@10.6.0` Ambas as compilações C
usaram contentores do SDK .NET 8 e um ficheiro
efémero cuja lista de fontes de pacotes continha apenas

A compilação da Function também passou essa fonte explicitamente para o restauro gerado de
`https://pypi.tuna.tsinghua.edu.cn/simple`WorkerExtensions. Estas definições temporárias não foram submetidas ao upstream.
`--index-url` A compilação bem-sucedida de código-fonte arquivado não constitui uma recomendação de suporte em runtime.
Não foram executados hooks AZD externos, implementações na cloud, chamadas a modelos, alterações a bases de dados partilhadas
nem testes de runtime privilegiados. A compilação Java
e os testes não certificam as respetivas

imagens de contentor nem serviços. O teste rápido HTTP Go é o único teste rápido de runtime de serviço externo# aqui; as restantes verificações bem-sucedidas são apenas compilações `/workspace/NuGet.Config`
e testes. `https://www.nuget.org/api/v2/`.
Plano de implementação externa: API Store em Container Apps
Use um grupo novo e dedicado numa região aprovada separadamente. A configuração de referência requer
um registo privado, um ambiente de Container Apps, três serviços, Log Analytics,

Application Insights, Cosmos DB, um contentor de base de dados de encomendas
e estado Dapr./O contentor Cosmos tem um máximo de escalabilidade automática de 4 000 RU
s. Desative a API opcional de
Management para o primeiro teste, em vez de aceitar o valor predefinido do Bicep./Antes do aprovisionamento, resolva os parâmetros de nome de utilizador e

### palavra-passe do registo upstream

e o componente de estado baseado numa chave Cosmos. Prefira a obtenção de imagens do registo com identidade gerida e âmbito limitado, bem como o acesso ao estado Dapr baseado em Entra suportado. Não grave credenciais num ficheiro de parâmetros nem modifique silenciosamente o modelo externo e o declare validado.
Este plano exige uma configuração sem palavra-passe, revista separadamente, antes da aprovação.
Em seguida, compile/e envie as três imagens, valide o modelo revisto e a pré-visualização,
implemente e teste/e as gravações sintéticas de
encomendas explicitamente aprovadas

e leituras. Mantenha todos os recursos até à revisão do utilizador; elimine apenas o grupo/dedicado exato, após aprovação separada da limpeza.
Plano de implementação externa: quickstart AI Chat
Use um grupo e um projeto de IA novos, não o projeto do curso mantido. A
configuração de referência upstream inclui uma conta de IA,
um projeto e uma implementação de chat, Storage, registo,
monitorização, ambiente de Container Apps,/aplicação, identidade de carga de trabalho e concessões de funções.
Search é opcional e está desativado por predefinição. Verifique a versão do modelo upstream `/`, `/inventory?id=smoke`e a capacidade
no catálogo regional atual, em vez de presumir que os valores predefinidos continuam a ser/adequados.
Reveja os

### scripts de validação do ambiente e

antes de os executar. Confirme a região, a quota do modelo, as permissões para atribuição de funções e
o acesso da carga de trabalho sem chave; mantenha desativado o registo de conteúdo GenAI. Após a validação do modelo/e da pré-visualização, bem como a aprovação explícita da implementação, teste a raiz da IU e um
pedido sintético/com o resultado completo. Mantenha os novos recursos até à
revisão; a limpeza requer aprovação do grupo exato, incluindo o comportamento de eliminação recuperável./Plano de implementação externa: quickstart AI Agents/Use outro grupo novo e um
projeto numa região permitida pelo Bicep fixado
, ou

, sujeito à disponibilidade atual de modelos `preup` de agente, `postdeploy` conta de IA,
`azd up`projeto, modelo,
Storage, registo, monitorização, um ambiente de Container Apps,
aplicação, identidade de carga de trabalho e concessões de funções. Search e embeddings opcionais estão desativados por predefinição./As definições de modelo alternativas no ficheiro de parâmetros e no Bicep diferem; resolva-as explicitamente.
Reveja todos os hooks AZD, desative o rastreio do conteúdo das mensagens, valide o modelo `/chat` escolhido, a
versão, o

### SKU

e a capacidade e prepare uma pré-visualização apenas de criação antes da aprovação./Em seguida, aprovisione
(`eastus`, `eastus2`, `swedencentral`, `westus`e implemente com o fluxo `westus3`)revisto, teste
e exercite/o endpoint/do exemplo com entradas sintéticas. A avaliação de agentes ou os fluxos de trabalho
de red team são operações separadas, sujeitas a custos, e não testes rápidos automáticos/de verificação. Mantenha os recursos e quaisquer dados de teste sintéticos até à revisão; a limpeza
requer autorização separada para o grupo exato.
Plano de implementação externa: demonstração Search + OpenAI

Escolha primeiro o destino de alojamento: o Bicep fixado usa App Service por predefinição, com um
plano B1, apesar de o README mencionar Container Apps. O plano inicial inclui um/novo plano B1,/uma Web App, Search Basic, implementações de chat e/embedding do OpenAI, Storage e
monitorização. Mantenha Speech, histórico Cosmos, avaliação e ingestão na cloud opcionais/desativados. Selecione explicitamente os nomes, versões, nomes de implementação, SKUs e `azd up` capacidades dos modelos atuais; as substituições de ambiente não são valores predefinidos validados para a implementação. `/`Reveja os hooks AZD e o comportamento de indexação, use apenas documentos gerados e confirme as funções Entra para o acesso da aplicação a
Search, `/agent` OpenAI e
Storage. Após as verificações regionais,
a validação,
a pré-visualização e a aprovação da implementação, execute o

### revisto, verifique

e confirme uma resposta sintética
com as citações esperadas. Nunca coloque
documentos privados no diretório de dados de exemplo. Search pode gerar custos mesmo/após uma implementação interrompida. Mantenha o grupo dedicado para revisão e/solicite posteriormente aprovação de limpeza com âmbito exato.
Plano de implementação externa: Java em Container Apps
Use um grupo novo e dedicado numa região permitida pelo upstream. A configuração de referência inclui um
registo, identidades, VNet,

sub-rede, ambiente de Container Apps, três componentes Java geridos,
cinco serviços de aplicação, servidor MySQL Flexible Server,/base de dados, monitorização e/OpenAI. Os valores predefinidos da base de dados são Burstable B1ms, 20 GB, cópia de segurança de sete dias e sem HA.
Reveja o valor predefinido antigo de embedding e as imagens datadas face ao ciclo de vida atual/e ao suporte de imagens antes de escolher uma configuração de implementação. `azd up`Resolva primeiro uma segunda discrepância: os parâmetros selecionam imagens MCR pré-compiladas e datadas, enquanto
`/`descreve compilações a partir do código-fonte e o seu fluxo de trabalho personalizado `/chat` apenas aprovisiona. Escolha explicitamente entre imagens pré-compiladas e imagens compiladas a partir do código-fonte; nenhum dos caminhos é certificado por uma compilação Maven. Resolva também o aprovisionamento da palavra-passe de administrador
e a regra ampla da firewall da base de dados para serviços Azure antes da aprovação.
x
x

### x

x
x/x
x/x
x
x
x

x
x `azure.yaml` x `up` x
x
x
x
Prefira a base de dados sem palavra-passe/acesso de inicialização quando suportado; nenhum ficheiro de palavra-passe
ou linha de comandos que contenha segredos é autorizada por este plano. Após essas
decisões, reveja os hooks, valide/a pré-visualização, implemente o percurso da imagem selecionado e
teste o gateway e as rotas Petclinic só de leitura. Uma chamada sintética ao agente de chat é
uma verificação de modelo separada. Guarde tudo para análise; a limpeza posterior deve ser
limitada ao grupo especificamente autorizado, não a recursos externos reutilizados.

## Limites da documentação e da cobertura

A suite de testes unitários existente do verificador de ligações passa, e a compilação rigorosa do workshop MkDocs
passa após restaurar `requirements-dev.txt` num ambiente isolado.
A verificação final offline em inglês indica **67 ficheiros, 725 ligações locais e zero falhas**;
os seus 272 URLs externos estão inventariados, mas não foram consultados.

Os capítulos em inglês contêm fragmentos parciais de Bicep/YAML/e integração em Python, comandos manuais
e modelos externos mantidos de forma independente. Estes **não são todos
aplicações autónomas executáveis**. Não execute todos os blocos delimitados como scripts
nem descreva projetos externos como verificados por estes testes locais. As revisões datadas existentes de
novembro continuam a ser evidência histórica, não testes de dezembro executados agora.

O inventário inicial de blocos delimitados da auditoria, que abrange o README da raiz, os capítulos em inglês,
os recursos e o workshop, encontrou **42 blocos de Python**, todos analisáveis pelo Python 3.13 com
`ast.parse`. Isto verifica
apenas a sintaxe, não as importações, a compatibilidade dos serviços, a ausência de código de aplicação envolvente,
credenciais ou comportamento em tempo de execução. O mesmo inventário inclui 105 fragmentos de Bicep,
59 blocos YAML e 474 blocos Bash simples; não foram executados em massa.
Os scripts Bash de configuração/e de retalho e o script de configuração do PowerShell passam as verificações de sintaxe.
A auditoria inicial não compilou a imagem do dev container/nem as respetivas funcionalidades de ponta a ponta;
os resultados de acompanhamento distinguem a compilação de uma imagem do funcionamento das ferramentas e da execução
após a criação.

Os ficheiros gerados `translations/` e `translated_images/` não são editados.
Não devem constar deste registo de validação credenciais ativas, despejos do ambiente, identificadores de contas ou cadeias
de ligação.

Todos os dez repositórios externos ligados pelo índice de exemplos estão acessíveis. Cinco estão
arquivados: os quatro links de `todo-*` e `contoso-chat`. São agora explicitamente
referências históricas; o guia de início rápido da raiz utiliza a API Flask local mantida.
As evidências de compilação fixadas acima não demonstram que as cinco aplicações externas mantidas
sejam implementadas ou executadas de ponta a ponta.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->