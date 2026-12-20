# Registro de validação de exemplo

Data da revisão: **10 de dezembro de 2026**. Este registro distingue aplicativos locais executáveis
de estruturas de infraestrutura, fragmentos ilustrativos de aulas e
projetos externos. Uma compilação bem-sucedida ou um teste simulado não comprova a implantação.

## Plano e baseline de lançamento

1. Verifique os metadados públicos de lançamento e os ciclos de vida/dos modelos de runtime compatíveis.
2. Atualize os quatro aplicativos locais e a infraestrutura de varejo, quando necessário.
3. Execute testes direcionados dos aplicativos, compilações de contêineres, validação da infraestrutura,
   verificações de links em inglês e a compilação estrita do workshop.
4. Faça testes isolados no Azure quando a autenticação, a cota regional e o acesso à rede
   permitirem; registre explicitamente os bloqueios.
5. Revise o diff em busca de credenciais antes de enviar o pull request.

A versão estável atual do azd é
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
O contêiner de desenvolvimento fixa esta versão da CLI principal; a `azd:0` tag de recursos é uma
versão separada. A versão mínima da CLI principal do pacote Foundry, **1.37.0**, continua sendo
um mínimo, não uma afirmação de que seja a versão mais recente.

A versão 1.40.2 preserva aspas, barras invertidas e quebras de linha durante a substituição de ambiente do Bicep/ou do Terraform
Execute novamente `azd pipeline config` para pipelines existentes
e revise o tratamento regenerado das variáveis. O suporte a provedores de extensão em
`azd infra generate` é **de visualização**, e não é um requisito para estas amostras.

| Dependência | Versão atual verificada | Fonte upstream |
|---|---|---|
| Python | 3.15.3 nas imagens de aplicativos testadas | [Downloads do Python](https://www.python.org/downloads/) |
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

Os metadados do registro não comprovam a instalação. A primeira instalação das dependências usou
um índice sem versões recentes do OpenAI. O PyPI público listava a versão 3.66.0, mas os metadados do
pacote/do endpoint de download falharam durante um handshake TLS no host de validação.
A mesma **tag oficial de lançamento 3.66.0 no GitHub** foi instalada com sucesso e passou
`pip check`, seis regressões simuladas e inferência ao vivo. Nenhuma verificação de certificado
foi desativada. O caminho padrão de instalação do PyPI continua dependendo do acesso da sua
rede à CDN do pacote.

## Matriz de aplicativos e infraestrutura

| Amostra | Escopo | Status da validação |
|---|---|---|
| [API Flask](../../../examples/container-app/simple-flask-api) | Aplicativo CRUD em memória | Imagem Python 3.15 AMD64, regressões CRUD direcionadas, CRUD HTTP local e implantado real, consistência das dependências, Bicep, visualização do azd e implantação completa no Azure aprovados |
| [Microsserviços](../../../examples/container-app/microservices) | Gateway e API de produtos somente para leitura | Imagens Node 26/e Python 3.15, regressões direcionadas, HTTP real/com recuperação de falhas, visualizações do Bicep e do Azure/implantações, ingestão real de solicitações do servidor e três operações correlacionadas entre serviços aprovadas |
| [Banco de dados](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 26 regressões de contêiner, ODBC 18 nativo, Gunicorn sem privilégios, esquema Bicep/e visualização do Azure e implantação no West US 3 aprovadas. Duas execuções de bootstrap, verificação em nova conexão de cinco produtos persistidos e da identidade SQL correta, e leituras HTTP reais usando identidade gerenciada aprovadas |
| [Chat](../../../examples/azure-openai-chat) | CLI local, projeto Foundry sem senha/de modelo | Seis regressões, consistência das dependências, Bicep, validação de modelo do Azure, visualização do azd 1.40.2/do pacote/provisionamento, inferência ao vivo e histórico da conversa aprovados |
| [Varejo](../../../examples/retail-multiagent-arm-template) | Infraestrutura e espaços reservados hello-world | Padrão/Implantação de região única no West US 3 e ambas as verificações HTTP dos espaços reservados aprovadas. Acompanhamento: 11 regressões de privacidade de/respostas do modelo/e inferência real de embeddings do inventário/aprovadas; o provisionamento completo em várias regiões continua bloqueado, conforme detalhado abaixo |

O modelo padrão do chat `gpt-6.1-sol` (`2026-09-29`) e o modelo padrão do inventário de varejo
`gpt-5.4-mini` (`2026-03-17`) foram listados no `GenerallyAvailable` catálogo do East US 2
Os embeddings do varejo usam a versão `text-embedding-3-small` atual `1`, não o modelo de embeddings Ada legado. Esta é uma observação datada, não uma promessa de disponibilidade
em todas as regiões ou assinaturas. Verifique cada região separadamente e exclua
as versões
obsoletas/antes de provisionar.

A nova conta Foundry dedicada/e o projeto/de modelo foram provisionados com sucesso. A inferência v1 real
sem senha retornou a palavra solicitada com 31 tokens informados;
uma segunda solicitação usou corretamente o contexto da conversa anterior. A conta informa
`disableLocalAuth: true`. Nenhuma chave de API foi obtida ou salva.

O teste de varejo demonstra por que a validação ARM bem-sucedida e a cota do modelo não são
reservas de capacidade: o Search do East US 2 retornou `InsufficientResourcesAvailable`.
A operação com falha foi investigada. Com aprovação explícita do usuário, um teste separado padrão de
região única no West US 3/foi então provisionado com sucesso. Os endpoints de espaço reservado dos dois testes foram
verificados, e o recurso Search da nova tentativa completa
informou o provisionamento bem-sucedido no nível padrão. Esses testes iniciais não
validaram o provisionamento em várias regiões, a inferência de embeddings do inventário/nem um aplicativo de agente funcional. O acompanhamento abaixo adiciona chamadas reais de inventário e embeddings,
mas não afirma que haja um aplicativo de agente funcional.
O acompanhamento abaixo adiciona chamadas reais de inventário e embeddings, mas não afirma que haja um aplicativo de agente funcional.

O gate completo dos modelos padrão também detectou defeitos reais de configuração: o modelo atual do
inventário não estava disponível no West US 2, e o SKU de embeddings regional selecionado
não estava disponível no France Central. Agora, os padrões usam o West US 3 para o inventário e
`GlobalStandard` para os embeddings. As quatro versões padrão dos modelos/e/SKU e as verificações de cota agregada
são aprovadas nas três regiões configuradas. O processamento global não
implica residência na região da conta.

A atualização da telemetria altera o comportamento, não é apenas uma atualização de dependência: os SDKs precisam iniciar
antes da importação dos frameworks web. O grafo transitivo do OpenTelemetry do Node
também precisava das substituições documentadas e compatíveis da API do/exportador; misturar gerações de provedores sem critério
produzia rastreamento sem efeito. Regressões reais de spans do SDK agora cobrem
isso, e as imagens do Azure recompiladas emitiram spans de servidor de ambos os serviços com IDs de operação
compartilhados. A amostra simples do Flask continua enviando apenas para stdout; um recurso do Insights
não instrumenta automaticamente esse aplicativo.

O teste em nuvem do SQL encontrou dois defeitos que as leituras simuladas não revelaram. O
usuário do banco de dados precisa ser mapeado para o **ID do cliente**, da identidade gerenciada, e a conexão ODBC
precisa controlar uma única transação com commit explícito. Uma transação aninhada
`BEGIN TRANSACTION` anteriormente registrava sucesso sem persistir o esquema,
as linhas iniciais nem o usuário. Regressões com estado agora cobrem commit e rollback.
A imagem recompilada concluiu o bootstrap duas vezes; uma nova conexão de administrador
verificou então exatamente cinco linhas persistidas e o usuário SQL do ID do cliente. O
aplicativo implantado, usando a identidade gerenciada, retornou a resposta de integridade esperada, cinco
produtos com campos e preços JSON exatos, os detalhes correspondentes do produto e um
404 correto para produto inexistente. A autenticação SQL somente com Entra está habilitada e
a autenticação de administrador do registro está desabilitada.

A primeira região SQL retornou `ProvisioningDisabled`; uma nova tentativa no West US 3, aprovada explicitamente,
foi bem-sucedida. O endereço do proxy HTTPS do host de validação também
era diferente do endereço de conexão SQL. Somente o endereço exato do cliente observado pelo SQL
foi autorizado para o bootstrap; nenhum token, endereço ou erro de conexão bruto
foi publicado.

Os recursos Foundry dedicados foram mantidos a pedido do usuário e podem
continuar gerando cobranças. A limpeza dos outros seis grupos de recursos de teste foi
autorizada e solicitada. Agora, a ausência de todos os seis grupos temporários originais está confirmada,
incluindo o grupo de microsserviços que estava pendente. Os recursos
de acompanhamento do varejo foram inicialmente mantidos para revisão; a limpeza deles, aprovada separadamente,
foi concluída e a ausência do grupo foi verificada. Também está confirmada a ausência do grupo
alternativo não utilizado. Os recursos Foundry dedicados do chat
continuam mantidos. Nenhum grupo de recursos não relacionado foi alvo das ações.

## Cobertura de acompanhamento e planos de implantação seguros

O acompanhamento usa texto de teste gerado e código-fonte público limpo, não dados privados
do aplicativo. As evidências públicas incluem versões de pacotes, IDs de commits públicos,
verificações e resultados; excluem credenciais, endpoints privados, identificadores de contas e
recursos, dumps brutos do ambiente, texto de modelos e valores de vetores.

As compilações e os testes locais são separados da implantação na nuvem. Os cinco planos de
implantação externos abaixo **não foram executados nem aprovados para provisionamento**; e cada um
exige novas verificações de disponibilidade do serviço, cota, permissões e privacidade.

### Chamadas reais de inventário de varejo e de embeddings

Uma tentativa isolada em várias regiões criou uma implantação de inventário no West US 3
e uma implantação de embeddings no France Central. O modelo de inventário respondeu corretamente
a uma pergunta inventada sobre o SKU de um produto/com uma resposta concluída e uso positivo de
tokens. O modelo de embeddings retornou dois vetores finitos, não nulos e indexados de forma exclusiva,
com **1.536 dimensões**, e uso positivo. Ambas as chamadas usaram tokens
Entra de curta duração na memória do processo; nenhuma chave de API foi obtida.

O scaffold padrão do East US 2 ainda encontrou uma falha de capacidade do Search após
a validação ARM bem-sucedida e uma visualização somente de criação. Uma alternativa no
West US 3, aprovada explicitamente, foi então bloqueada por uma restrição de provisionamento do serviço;
nenhum grupo alternativo foi criado. As novas tentativas de provisionamento foram interrompidas. O suporte do Azure
precisa resolver essa restrição; alterar identidades, regiões ou APIs
não é uma solução alternativa.

A pedido do usuário, ambas as orquestrações ARM originais foram canceladas e
o cancelamento foi confirmado `Canceled`. Os recursos de acompanhamento concluídos foram inicialmente mantidos
para revisão. Posteriormente, o usuário aprovou a exclusão somente do grupo de validação de varejo restante
e manteve explicitamente o grupo Foundry dedicado do chat.
A exclusão do grupo de varejo foi concluída, e uma verificação explícita posterior confirma
que o grupo está ausente. O grupo Foundry mantido continua presente; também foi verificada a ausência dos seis grupos temporários
originais e do grupo alternativo não utilizado.
A verificação final foi somente de leitura: nenhuma exclusão foi reenviada, nenhum item com exclusão reversível
foi removido permanentemente e nenhum provisionamento adicional foi tentado. Os recursos Foundry mantidos
ainda podem gerar cobranças; os registros de cobrança dos recursos excluídos podem demorar para serem atualizados.

A nova criação da conta principal do/avaliador e um scaffold completo em várias regiões continuam
**sem certificação**. A implantação Foundry mantida do chat não foi afetada.

O verificador reutilizável de [testes sintéticos](../../../examples/retail-multiagent-arm-template/verify_inference.py)
exige as quatro implantações e falha se alguma estiver ausente. As verificações de resposta,
formato dos embeddings, destino HTTPS, recusa de redirecionamento e ocultação de erros
são cobertas pelo conjunto de testes de varejo. Uma resposta HTTP bem-sucedida sem o texto esperado completo,
uso positivo ou o formato de vetor exigido não é aprovada.

### Compilação completa da imagem do contêiner de desenvolvimento

A imagem completa de recursos é compilada com sucesso no **Python 3.15 Bookworm**. A tentativa com o
Trixie revelou dois defeitos de configuração: o recurso do Docker exigia a seleção do Docker CE,
e o pacote Docker CE (`moby: false`)e o pacote Azure CLI da distribuição tinham
importações `monitor` quebradas `rdbms` . O Bookworm instala o pacote Azure CLI da Microsoft
com seu próprio ambiente Python; a CLI e o aplicativo não precisam
usar a mesma versão do interpretador. A instalação opcional de pacotes Node também foi
ajustada para evitar um caminho desnecessário e sujeito a falhas pelo registro npm.

A imagem concluída foi compilada. Ela
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
informa Python da aplicação **3.15.2**, Azure CLI **2.94.1**, e o
Python empacotado **3.14.10**. A versão de patch do Python da imagem do contêiner de desenvolvimento é diferente da
das imagens de aplicativo 3.15.3 testadas separadamente; uma tag com a mesma versão menor
não implica uma versão de patch idêntica.

O comando padrão **de pós-criação ainda falha devido ao handshake TLS do host de arquivos do PyPI público nesta rede de validação
Com um espelho público selecionado explicitamente e com certificados verificados,**. a pós-criação e a compilação estrita do workshop
são aprovadas. Nessa execução,
a ajuda do MySQL e a compilação real do Bicep `az monitor --help`também são aprovadas. O espelho é opcional, não está incorporado à configuração padrão; consulte
o guia do contêiner de desenvolvimento
Nenhuma verificação de certificado foi desativada. [O espelho é opcional, não está incorporado à configuração padrão; consulte o guia do contêiner de desenvolvimento.](../docs/chapter-01-foundation/dev-containers.md).
Nenhuma verificação de certificado foi desativada.

As compilações usaram um checkout público exportado sem estado Git/na nuvem, perfis de usuário,
agentes SSH, autenticação de registro, arquivos de ambiente privados ou um
soquete do Docker do host montado. Nenhum contêiner privilegiado foi executado. A instalação do recurso Docker
e as ferramentas do cliente são cobertas; o comportamento privilegiado do daemon Docker-in-Docker e
a inicialização interativa do VS Code/no Codespaces **não são** certificados por estas verificações.

### Pins de fontes externas e escopo da validação

O acompanhamento externo usa estes commits públicos exatos, não uma branch móvel.
O denominador é **20 unidades de aplicativo implantáveis**: declaradas separadamente
serviços contam separadamente, enquanto uma imagem combinada de API/de frontend conta uma vez.
A compilação do código-fonte, a criação de imagens de contêiner, o teste HTTP local e a implantação no Azure
são níveis diferentes de evidência; nenhum substitui o seguinte.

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

Os códigos-fonte arquivados continuam sendo referências históricas, independentemente de uma compilação
ser bem-sucedida. Os cinco planos abaixo se aplicam somente às referências mantidas e não
autorizam a execução na nuvem nem alterações no código upstream.

**Onze de 20 verificações em nível de unidade concluídas:** quatro imagens de contêiner, duas APIs C# API
compilações de release e compilações de cinco módulos Java/testes (sete testes aprovados).
Somente a imagem Go usou o caminho padrão do pacote; as outras três imagens bem-sucedidas
usaram um espelho público explícito do Python. Ambas as APIs C# exigiram o
endpoint alternativo oficial do NuGet v2. Essas onze verificações não representam aplicações completas
nem aprovações de implantação no Azure. O resultado do Search abrange a imagem do backend, não
o empacotamento do frontend nem os hooks de implantação.

As outras **nove unidades não foram concluídas**. Os downloads padrão do Python falharam devido ao TLS do host de arquivos
público; o npm ainda gerou erros internos de instalação ou falhou no TLS
com a verificação de certificado habilitada e o TLS 1.2 selecionado. Um código de saída do npm
igual a zero não foi aceito como sucesso quando faltavam ferramentas de compilação necessárias.
A API de tarefas Python arquivada também tem um defeito independente nas dependências de teste:
seus requisitos declarados não incluem `httpx`, então a coleta de testes falhou antes de qualquer
teste ou ação no banco de dados.

### Evidências externas de compilação em nível de unidade

Os caminhos de código-fonte abaixo são relativos aos repositórios públicos fixados. Os comandos
de linguagem foram executados dentro de contêineres Linux descartáveis, nos diretórios listados;
os comandos Java foram executados a partir da raiz do repositório. As linhas de imagem se referem a
`docker build -f Dockerfile .` a partir do contexto público indicado, usando uma configuração de cliente Docker
sem autenticação e sem montar o socket em um contêiner. Nenhum código de aplicativo upstream foi alterado. As cópias de Dockerfile do Python usaram
apenas um ajuste no transporte de pacotes.
As versões declaradas do SDK
base/e do runtime pelas fontes externas foram testadas, não/modernizadas nem certificadas em relação à linha de base atual de releases locais deste curso.
Unidade

| Caminho do código-fonte | Comando e resultado | Web de tarefas Node |
|---|---|---|
| API de tarefas Node | `src/web` | `npm ci --include=dev`: código de saída 0 com erro interno do manipulador de saída do npm; `npm run build`: código de saída 127, ausente `tsc` |
| API de tarefas Node | `src/api` | Mesmo resultado de instalação; `npm run build`: código de saída 127, prebuild ausente `eslint` |
| API C# API SQL | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` e `dotnet build Todo.Api.csproj -c Release --no-restore`: ambas com código de saída 0, dois avisos de nulabilidade |
| Web C# Web SQL | `src/web` | `npm ci --include=dev`: código de saída 0 com erro interno; `npm run build`: código de saída 127, ausente `tsc` |
| API C# API da Function | `src/api` | Mesmo restore com configuração explícita: código de saída 0; `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: código de saída 0, incluindo o restore gerado de WorkerExtensions |
| Web C# Web da Function | `src/web` | `npm ci --include=dev`: código de saída 0 com erro interno; `npm run build`: código de saída 127, ausente `tsc` |
| API de tarefas Python | `src/api` | Compilação Docker padrão: falha de TLS do PyPI. Com espelho `pip install -r requirements.txt -r requirements-test.txt`: código de saída 0; `pytest -s -q tests`: código de saída 4 durante a importação, ausente `httpx`. Nenhuma compilação de imagem bem-sucedida com espelho |
| Web de tarefas Python | `src/web` | `npm ci --include=dev`: código de saída 0 com erro interno; `npm run build`: código de saída 127, ausente `tsc` |
| Node da Store | `node-service` | Compilação do Dockerfile: código de saída 1 em `npm install`; nenhuma imagem |
| Python da Store | `python-service` | Compilação de cópia do Dockerfile com espelho: código de saída 0 |
| Go da Store | `go-service` | Compilação do Dockerfile padrão: código de saída 0; a execução local isolada da rede `GET /inventory?id=smoke` retornou a resposta padrão esperada |
| Imagem combinada do AI Chat | `src` | Cópia do Dockerfile com espelho: código de saída 1 na configuração do APT do NodeSource/após as dependências Python. A inicialização separada do pnpm falhou por TLS rigoroso; a compilação do frontend não foi iniciada |
| Imagem combinada do AI Agents | `src` | Mesmas falhas na etapa de compilação da imagem e na inicialização do pnpm; a compilação do frontend não foi iniciada |
| Imagem do backend do Search | `app/backend` | Compilação de cópia do Dockerfile com espelho: código de saída 0; frontend, testes, hooks e teste de nuvem não foram executados |
| Imagem da API do Contoso Chat | `src/api` | Compilação de cópia do Dockerfile com espelho: código de saída 0; nenhuma avaliação de inferência/Java API gateway |
| Gateway de API Java | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: código de saída 0, quatro testes |
| Clientes Java | `src/spring-petclinic-customers-service` | Mesmo comando Maven com `-pl spring-petclinic-customers-service`: código de saída 0, um teste |
| Veterinários Java | `src/spring-petclinic-vets-service` | Mesmo comando Maven com `-pl spring-petclinic-vets-service`: código de saída 0, um teste |
| Consultas Java | `src/spring-petclinic-visits-service` | Mesmo comando Maven com `-pl spring-petclinic-visits-service`: código de saída 0, um teste |
| Agente de chat Java | `src/spring-petclinic-chat-agent` | Mesmo comando Maven com `-pl spring-petclinic-chat-agent`: código de saída 0; nenhum teste informado nem modelo invocado |

Os cinco frontends de tarefas/APIs que falharam na compilação npm usaram
`npm ci --include=dev` com `NODE_OPTIONS=--tls-max-v1.2` e SSL rigoroso ainda
habilitado. A tentativa compartilhada `npm install -g pnpm@10.6.0` para os dois quickstarts de IA
terminou com código de saída 1 devido a um alerta de handshake TLS. Verificações de sintaxe e instalações de dependências concluídas não são contabilizadas como compilações bem-sucedidas de aplicativos.
Instalações de dependências concluídas não são contabilizadas como compilações bem-sucedidas de aplicativos.

A fonte Python alternativa foi
`https://pypi.tuna.tsinghua.edu.cn/simple`, selecionada explicitamente com
`--index-url` em espaços de compilação limpos, nunca como configuração permanente do host.
A verificação de certificado permaneceu habilitada. Um espelho público é uma decisão separada
de confiança na cadeia de fornecimento de pacotes, não uma forma de enviar dependências privadas ou
dados do aplicativo; use uma fonte aprovada pela organização em seu próprio trabalho.

Ambas as compilações C# usaram contêineres do SDK .NET 8 e um `/workspace/NuGet.Config`
efêmero cuja lista de fontes de pacotes continha apenas `https://www.nuget.org/api/v2/`.
A compilação da Function também passou essa fonte explicitamente para o restore gerado de
WorkerExtensions. Essas configurações temporárias não foram enviadas ao upstream.
A compilação bem-sucedida de fontes arquivadas não é um endosso ao suporte em runtime.

Não foram executados hooks AZD externos, implantações na nuvem, chamadas a modelos, mutações em bancos de dados compartilhados
nem testes de runtime privilegiados. A compilação Java/e os testes não certificam suas imagens
de contêiner nem seus serviços. O teste HTTP do Go é o único teste externo de runtime de serviço
aqui; as demais verificações bem-sucedidas são apenas compilações/e testes.

### Plano de implantação externa: API Store no Container Apps

Use um novo grupo dedicado em uma região aprovada separadamente. A configuração básica requer
um registro privado, um ambiente do Container Apps, três serviços, Log Analytics,
Application Insights, um banco de dados do Cosmos DB/e um contêiner de banco de dados de pedidos, além do estado do Dapr.
O contêiner do Cosmos tem máximo de escalabilidade automática de 4.000 RU/s. Desabilite o Gerenciamento opcional de API
no primeiro teste, em vez de aceitar o valor padrão do Bicep.

Antes do provisionamento, resolva os parâmetros de nome de usuário/e senha do registro upstream
e o componente de estado baseado em chave do Cosmos. Prefira pulls do registro com identidade gerenciada de escopo restrito e acesso ao estado do Dapr baseado em Entra com suporte. Não grave credenciais em um
arquivo de parâmetros nem modifique silenciosamente o modelo externo e o declare validado.
Este plano requer uma configuração sem senha, revisada separadamente, antes da aprovação.
Então, compile
e envie as três imagens, valide o modelo revisado e a pré-visualização,/implante e teste
, e faça gravações sintéticas de `/`, `/inventory?id=smoke`pedidos
e leituras explicitamente aprovadas. Mantenha todos os recursos até a revisão do usuário; exclua somente o grupo/dedicado exato, após aprovação separada da limpeza.
Plano de implantação externa: quickstart do AI Chat

### Use um novo grupo e um projeto de IA, não o projeto do curso mantido. A configuração

básica upstream inclui uma conta de IA
e um projeto com implantação de chat, Storage, registro,/monitoramento, ambiente do Container Apps
e aplicativo, identidade de carga de trabalho e concessões de função./O Search é opcional e vem desativado por padrão. Verifique a versão do modelo upstream
e a/capacidade/no catálogo regional atual, em vez de presumir que os valores padrão continuam
adequados.
Revise os

scripts de validação do ambiente e `preup` antes de executá-los `postdeploy` . Confirme a região, a cota do modelo, as permissões de atribuição de funções e
`azd up`o acesso sem chave da carga de trabalho; mantenha desativado o registro de conteúdo de GenAI. Após a validação do modelo
e a
pré-visualização e a aprovação explícita da implantação, teste a raiz da interface e uma/solicitação
sintética com saída concluída. Mantenha os novos recursos até a `/chat` revisão; a limpeza exige aprovação do grupo exato, inclusive quanto ao comportamento de exclusão reversível.
Plano de implantação externa: quickstart do AI Agents

### Use outro grupo novo e

projeto em uma região permitida pelo Bicep fixado/, ou
(`eastus`, `eastus2`, `swedencentral`, `westus`, sujeito à disponibilidade atual de `westus3`)agente e
modelo. A configuração básica inclui uma conta de IA/e um projeto, modelo,/Storage, registro, monitoramento, um ambiente do Container Apps
e aplicativo, identidade de carga de trabalho/e concessões de função. O Search opcional e os embeddings vêm desativados por padrão.
As configurações de modelo no arquivo de parâmetros e no fallback do Bicep são diferentes; resolva-as explicitamente.
Revise todos os hooks AZD, desabilite o rastreamento do conteúdo das mensagens, valide o modelo

escolhido
a versão/o SKU/e a capacidade, e prepare uma pré-visualização somente de criação antes da aprovação./Em seguida, provisione
e implante com o fluxo/revisado, teste `azd up` , e exercite o endpoint `/`de exemplo com entradas sintéticas. A avaliação do agente ou
os fluxos de trabalho de red team são operações separadas e faturáveis, não verificações automáticas `/agent` de teste básico. Mantenha os recursos e qualquer estado de teste sintético até a revisão; a limpeza
requer autorização separada para o grupo exato.
A limpeza requer autorização separada para o grupo exato.
Plano de implantação externa: demonstração de Search + OpenAI

### Primeiro, escolha o destino de hospedagem: os padrões do Bicep fixado são App Service com um

plano B1, apesar de o README mencionar Container Apps. O plano inicial consiste em um
novo plano B1,
Web App, Search Básico, implantações de chat/e embeddings do OpenAI, Storage e/monitoramento. Mantenha desativados Speech, histórico do Cosmos, avaliação e ingestão na nuvem, que são opcionais.
Selecione explicitamente os nomes e as versões atuais dos modelos, os nomes de implantação, SKUs e
capacidades; as substituições de ambiente não são padrões de implantação validados.
Revise os hooks AZD e o comportamento de indexação, use apenas documentos gerados e confirme

as funções Entra para acesso do aplicativo ao Search,
ao OpenAI e/ao Storage. Após as verificações regionais,/a validação,
a pré-visualização e a aprovação da implantação, execute o fluxo revisado/, verifique `azd up`e confira uma resposta
`/`sintética com as citações esperadas. Nunca coloque `/chat` documentos privados no diretório de dados de exemplo. O Search pode gerar cobranças mesmo
após uma implantação interrompida. Mantenha o grupo dedicado para revisão e
solicite posteriormente aprovação para limpeza de escopo exato.
Plano de implantação externa: Java no Container Apps

### Use um novo grupo dedicado em uma região permitida pelo upstream. A configuração básica inclui um

registro, identidades, VNet,
sub-rede, ambiente do Container Apps, três componentes Java/gerenciados, cinco serviços de aplicativo, banco de dados do MySQL Flexible Server,
monitoramento e/OpenAI. Os padrões do banco de dados são Burstable B1ms, 20 GB, backup de sete dias e sem HA.
Revise o padrão antigo de embeddings e as imagens datadas em relação ao ciclo de vida atual
e ao suporte das imagens antes de escolher uma configuração de implantação.
Resolva primeiro uma segunda divergência: os parâmetros selecionam imagens MCR pré-compiladas e datadas, enquanto

descreve compilações a partir do código-fonte e seu fluxo de trabalho personalizado
apenas provisiona. Escolha explicitamente entre imagens pré-compiladas e imagens compiladas a partir do código-fonte; nenhum dos caminhos `azure.yaml` é certificado por uma compilação Maven. Resolva também a inicialização da senha do administrador `up` e a regra ampla de firewall do banco de dados para serviços do Azure antes da aprovação.
nenhum dos caminhos é certificado por uma compilação Maven. Resolva também a inicialização da senha do administrador
e a regra ampla de firewall do banco de dados para serviços do Azure antes da aprovação.
e a regra ampla de firewall do banco de dados para serviços do Azure antes da aprovação.
Prefira o acesso de inicialização ao banco de dados sem senha/quando houver suporte; nenhum arquivo de senha
ou linha de comando que contenha segredos é autorizado por este plano. Após essas
decisões, revise os hooks, valide a/prévia, implante o caminho da imagem selecionada e
teste o gateway e as rotas somente de leitura do Petclinic. Uma chamada sintética ao agente de chat é
uma verificação separada do modelo. Guarde tudo para revisão; a limpeza posterior deve ser
limitada ao grupo especificamente autorizado, não a recursos externos reutilizados.

## Limites da documentação e da cobertura

O conjunto de testes unitários existente do verificador de links passa, e a compilação rigorosa do workshop com MkDocs
passa após restaurar `requirements-dev.txt` em um ambiente isolado.
A verificação final offline em inglês relata **67 arquivos, 725 links locais e nenhuma falha**;
seus 272 URLs externos estão inventariados, não foram acessados.

Os capítulos em inglês contêm trechos parciais de Bicep/YAML/e Python para integração, comandos manuais,
e modelos externos mantidos de forma independente. Eles **não são todos
aplicativos independentes executáveis**. Não execute cada bloco delimitado como se fosse um script
nem descreva projetos externos como verificados por esses testes locais. As revisões existentes, datadas de
novembro, continuam sendo evidências históricas, não testes recém-executados em dezembro.

O inventário inicial de blocos delimitados na raiz do README, nos capítulos em inglês, nos
recursos e no workshop encontrou **42 blocos Python**, todos analisáveis pelo Python 3.13
`ast.parse`. Isso verifica
apenas a sintaxe, não as importações, a compatibilidade dos serviços, a ausência de código da aplicação ao redor,
credenciais ou comportamento em tempo de execução. O mesmo inventário inclui 105
trechos Bicep, 59 blocos YAML e 474 blocos Bash simples; eles não foram executados em massa.
Os scripts de configuração/de varejo em Bash e o script de configuração do PowerShell passam nas verificações de sintaxe.
A auditoria inicial não compilou a imagem do dev-container/com os recursos de ponta a ponta;
os resultados posteriores diferenciam a compilação da imagem do funcionamento das ferramentas e da execução
pós-criação.

Os arquivos gerados `translations/` e `translated_images/` não são editados.
Credenciais ativas, despejos de ambiente, identificadores de conta ou strings de conexão não devem constar neste registro de validação.
As dez

reposições externas vinculadas pelo índice de exemplos são acessíveis. Cinco estão
arquivadas: os quatro `todo-*` links e `contoso-chat`. Agora são explicitamente
referências históricas; o início rápido da raiz usa a API Flask local mantida.
As evidências de compilação fixadas acima não demonstram que os cinco aplicativos externos mantidos
sejam implantados ou executados de ponta a ponta.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->