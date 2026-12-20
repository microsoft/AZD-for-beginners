# Microsserviços com dois serviços — Azure Container Apps

**Nível:** Intermédio · **Duração:** 45–60 minutos, incluindo a configuração

Este exemplo de aprendizagem implementa um **Gateway de API Node.js** e um **Serviço de produtos
Python só de leitura**. Inclui o código-fonte, Dockerfiles, Bicep e configuração azd.
Não é um sistema reforçado para produção.

## O que vai aprender

- Implementar dois serviços de forma independente.
- Utilizar um FQDN interno do serviço de backend através de HTTPS.
- Verificar respostas de sucesso, não encontrado e serviço indisponível.
- Compreender a telemetria e os limites de dimensionamento independentes.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

O catálogo de produtos contém cinco produtos fixos em memória. Não existem **handlers POST,
PUT ou DELETE**, base de dados, Service Bus, serviço de encomendas/de utilizadores/ou de notificações,
C#nem código Go. São ideias para desenvolvimento futuro, não funcionalidades incluídas.
O gateway não autentica utilizadores; o ingresso interno não substitui a
autorização da aplicação.

## Pré-requisitos

Conclua primeiro a [API Flask simples](../../../../../examples/container-app/simple-flask-api) .
Instale uma versão estável atual do azd (versão validada em 2026-12-10: 1.40.1), Azure CLI,
e Docker com o daemon em execução. Precisa de uma subscrição do Azure, de permissões para
criar recursos e atribuir funções, e de quota regional para Container Apps.

```bash
azd version
az version
docker info
azd auth login
az login
```

Utilize a mesma subscrição em ambas as ferramentas CLI. Os comandos abaixo usam Bash.

## Implementar e verificar

Na raiz do repositório:

```bash
cd examples/container-app/microservices
azd env new microservices-demo
azd up
GATEWAY_URL=$(azd env get-value API_GATEWAY_URL)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
GATEWAY_NAME=$(azd env get-value API_GATEWAY_NAME)
PRODUCT_NAME=$(azd env get-value PRODUCT_SERVICE_NAME)

curl --fail-with-body "${GATEWAY_URL}/health"
curl --fail-with-body "${GATEWAY_URL}/api/products"
curl --fail-with-body "${GATEWAY_URL}/api/products/1"
curl -i "${GATEWAY_URL}/api/products/999"
```

**Sucesso:** estado de funcionamento 200; lista 200 com **cinco** produtos; o produto 1 é um computador portátil
com o preço de 999,99 e stock de 50; um produto desconhecido devolve 404.
As respostas incluem descrições; os carimbos de data/hora variam.

A provisão inicial utiliza imagens hello-world públicas na porta 80 para evitar
tentar obter imagens inexistentes de um registo vazio. Os módulos Bicep específicos dos serviços
e os ficheiros de parâmetros substituem-nas por imagens compiladas e portas das aplicações/e sondas durante
`azd deploy`. Os parâmetros principais preservam os nomes das imagens publicadas para provisões posteriores.

Para a integração, as entradas principais continuam a ser `environmentName`, `location`,
`apiGatewayImage`, e `productServiceImage`. Os valores das imagens são associados a
`SERVICE_API_GATEWAY_IMAGE_NAME` e `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
Os parâmetros dos serviços consomem `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, e `PRODUCT_SERVICE_HOST` saídas. O ponto final do registo
é `AZURE_CONTAINER_REGISTRY_ENDPOINT`; o ponto final público de verificação
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` é um URL HTTPS interno.
Não existem novas credenciais fornecidas pelo utilizador nem parâmetros de provisão.

## Serviços e rede

| Serviço | Pontos finais expostos | Recursos predefinidos |
|---|---|---|
| Gateway | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 réplicas |
| Produto | GET `/`, `/health`, `/products`, `/products/<id>` | 0,5 vCPU, 1 GiB, 1–10 réplicas |

O ingresso do produto tem `external: false` e `allowInsecure: false`. O Bicep injeta
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` no gateway. HTTP iria
redirecionar; HTTPS corresponde ao ingresso configurado. Um nome DNS curto tem de corresponder ao
**nome real da Container App**, e não à chave lógica do serviço `product-service`.
Não tente chamar o URL interno diretamente a partir do seu computador portátil.

O gateway tem um tempo limite de cinco segundos para chamadas ao produto. Os IDs de produto inexistentes
são propagados como 404; falhas de transporte/e outras falhas do backend devolvem 503. O gateway
`/health` só verifica o gateway, não a disponibilidade do backend.
As respostas não expõem endereços do backend nem detalhes de exceções. JSON malformado
devolve 400, um corpo JSON demasiado grande devolve 413 e rotas desconhecidas devolvem JSON 404.

## Ficheiros e configuração

```text
azure.yaml
infra/main.bicep
infra/main.parameters.json
infra/abbreviations.json
infra/core/container-apps-environment.bicep
infra/core/monitor.bicep
infra/app/api-gateway.bicep
infra/app/api-gateway.parameters.json
infra/app/product-service.bicep
infra/app/product-service.parameters.json
src/api-gateway/{app.js,app.test.js,telemetry.test.js,package.json,package-lock.json,Dockerfile}
src/product-service/{main.py,requirements.txt,Dockerfile}
```

O dimensionamento, a CPU,/a memória, as portas e as sondas são definidos em `infra/app/*.bicep`. Altere esses
ficheiros e execute `azd up` para aplicar a infraestrutura e voltar a implementar. Este exemplo não tem um
`GATEWAY_MAX_REPLICAS` parâmetro de variável de ambiente.

Para alterações apenas ao código:

```bash
azd deploy product-service
azd deploy api-gateway
```

A imagem Node utiliza Node 26 LTS; a imagem Python utiliza Python 3.15, que cumpre o
requisito do Microsoft OpenTelemetry 1.6.0. Ambos são executados como utilizadores não raiz e escutam na porta `Python >=3.10` 8080. O ingresso
`0.0.0.0`e as/sondas usam a porta 8080 (no gateway) e 8000 (no produto), respetivamente.
As obtenções privadas de imagens utilizam identidades geridas separadas, com âmbito do registo, `AcrPull`,
e não palavras-passe de administrador do registo. A conta de administrador do registo está desativada.

Para testes de regressão do código-fonte, utilize localmente Python 3.15 e Node.js 26.12.1 ou uma versão 26.x posterior:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

Resultado esperado: os seis testes de produtos e os oito resultados dos testes Node passam. Os testes do gateway
utilizam um backend de teste local, incluindo tempos limite, desconexões, erros 500 do backend,
404, IDs inválidos, JSON malformado e entradas demasiado grandes. Não precisam de credenciais do Azure.
Os testes de regressão com telemetria ativada também testam os SDK reais em processos
novos, capturando traces localmente em vez de os enviar para o Azure.
Consulte o [guia de versões e testes HTTP](../README.md#versions-and-local-regression-checks)
para ver as versões estáveis exatas, as fontes oficiais e os argumentos opcionais de compilação para espelhos de pacotes.

## Desenvolvimento local com Docker

Execute a partir deste diretório de exemplo. Utilize uma rede definida pelo utilizador, **não `localhost`
para aceder de um contentor ao outro**:

```bash
docker network create azd-microservices-demo
docker build -t local-product ./src/product-service
docker build -t local-gateway ./src/api-gateway
docker run -d --name azd-product --network azd-microservices-demo \
  -p 127.0.0.1:8001:8000 local-product
docker run -d --name azd-gateway --network azd-microservices-demo \
  -p 127.0.0.1:8080:8080 -e PRODUCT_SERVICE_URL=http://azd-product:8000 local-gateway
curl --fail-with-body http://localhost:8080/api/products
```

Resultado esperado: cinco produtos. HTTP só é utilizado nesta rede Docker local.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## Monitorização

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` abre uma vista do portal; não transmite registos para o terminal.
O SDK Node tem de arrancar **antes de Express e Axios serem carregados**. O Application
Insights 3.17.1 suporta o runtime Node.js 26.15.0 testado (o intervalo de versões do Node 26
é `^26.12.1`). As substituições do npm mantêm deliberadamente o exportador em
`1.0.0-beta.47`, em correspondência com a dependência do Azure Monitor 1.21.0, e a API OpenTelemetry
em `1.9.1`, dentro do intervalo de compatibilidade com pares do SDK 2.x. O exportador `beta.48` introduz dependências do SDK 3.x
, e permitir ambas as gerações da API neste grafo causou erros de registo
e um fornecedor de tracer sem operações. Mantenha estas restrições de compatibilidade até
que uma atualização do SDK passe o teste de regressão com telemetria ativada.
A substituição da instrumentação HTTP fixa `@opentelemetry/instrumentation-http` em
`0.222.0` para corrigir [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
Esta versão oculta dos spans de pedidos recebidos parâmetros de consulta sensíveis conhecidos, como credenciais de URL
assinados. O teste de regressão da telemetria verifica esta ocultação,
preservando os parâmetros de consulta não sensíveis.

O SDK Node recolhe os pedidos do gateway e as/dependências. Python utiliza a distribuição
`microsoft-opentelemetry` suportada, e não o OpenCensus descontinuado. Antes de criar o Flask,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
configura a instrumentação automática de pedidos Flask, a instrumentação suportada das dependências
e os registos da aplicação. Importe `Flask` **depois** dessa chamada: o instrumentador
substitui `flask.Flask`, pelo que um `from flask import Flask`
anterior mantém uma classe sem instrumentação, mesmo que o registo e as dependências HTTP funcionem.
A distribuição lê
`APPLICATIONINSIGHTS_CONNECTION_STRING` do ambiente, injetado como um segredo do Container Apps pelo Bicep. Não é iniciado nenhum exportador de telemetria quando esse valor
está ausente, pelo que os testes locais funcionam sem ligação à rede. A instrumentação Node e Python deve
propagar o contexto de trace padrão; a ingestão no Azure e a correlação entre serviços
continuam a precisar de verificação após a implementação.
Os spans HTTP SERVER recebidos devem preencher

; os spans HTTP CLIENT `requests`de saída preenchem
. As mensagens Python `dependencies`preenchem `logger.info` e não `traces`,
, mesmo quando o texto diz «Request». As mensagens do gateway `requests`continuam a ser registos stdout; a telemetria da consola não está ativada. A amostragem e `console.log`
os atrasos de ingestão significam que estas tabelas podem não ter o mesmo número de linhas.
Um runtime não definido
gera uma função de recurso alternativa, como `OTEL_SERVICE_NAME` ; isso, por si só, não significa que o rastreio de pedidos esteja avariado.
`unknown_service:python3.15`Essa variável de runtime não é atualmente injetada pelo Bicep nem mapeada a partir do ambiente azd.
Em Application Insights Logs, gere pedidos e inspecione:

Para mensagens da aplicação Python:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Tenha em conta o atraso de ingestão e a amostragem; não espere um número exato de pedidos nem uma

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

latência garantida. Não estão configurados alertas nem dashboards personalizados.
Exercícios práticos

## Exercício 1: Modificar o catálogo

### Ponto de partida

**Objetivo:** `src/product-service/main.py`.
**verificar a implementação independente do serviço.:** Altere o stock do Laptop de 50 para 49 na lista fixa
, execute `products` e, em seguida, peça
`azd deploy product-service`. `${GATEWAY_URL}/api/products/1`.

**Critérios de sucesso / solução:** HTTP 200 com `"stock":49`. Reponha 50 e volte a implementar.
**Problema comum:** editar o gateway em vez do serviço que é proprietário do catálogo.
Isto altera os dados de origem, não uma base de dados de inventário persistente.

### Exercício 2: Verificar a configuração das réplicas

**Ponto de partida:** `infra/app/product-service.bicep`.
**Objetivo:** observar uma alteração de infraestrutura sem fazer suposições sobre o dimensionamento automático.
Altere `minReplicas: 1` para `minReplicas: 2`, execute `azd up`e, em seguida:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**Critérios de sucesso:** o mínimo configurado é 2 e o máximo continua a ser 10.
Reponha o mínimo em 1 e execute `azd up`.
**Problema comum:** `azd deploy` por si só, não aplica alterações a infraestrutura partilhada não relacionada. Não defina
como zero para simular uma falha. `maxReplicas` Isto verifica a configuração, não um teste de carga nem uma contagem de réplicas instantânea garantida.
Exercício 3: Testar localmente o tratamento de um serviço indisponível

### Ponto de partida

**ambos os contentores Docker locais acima estão em execução.:** Objetivo
**distinguir uma falha do backend de um produto inexistente.:** Pare apenas o contentor do produto:
Critérios de sucesso

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**enquanto está parado, o gateway devolve 503 com:** ; depois de reiniciar, a lista devolve 200.
`"error":"Product service unavailable"`Se necessário, tente novamente após uma breve espera pelo arranque.
Problema comum
**parar o gateway testa uma falha diferente:** sem resposta HTTP (Custos e lacunas para produção).

## As réplicas mínimas predefinidas mantêm os recursos de computação em execução. O registo e a monitorização também geram

custos. Não existe um total mensal fixo
validado: estime a CPU regional $50/e a memória,/as horas de réplicas, os pedidos, o registo e a retenção dos registos no
calculador de preços do Azure
[.](https://azure.microsoft.com/pricing/calculator/).
Elimine prontamente os recursos de aprendizagem.

O trabalho para produção inclui autenticação/e autorização, identidades geridas com âmbito definido,
dados persistentes, validação de entradas/e respostas, verificação da observabilidade,
testes de carga/e de falhas, CI/e CD, alertas e procedimentos de recuperação. Adicionar um serviço de encomendas,
uma fila ou uma base de dados é uma tarefa de implementação separada, não um exercício concluído
nem uma funcionalidade já disponível aqui.

## Resolução de problemas e limpeza

- **Imagem não encontrada durante a primeira provisão:** o arranque inicial deve utilizar a imagem pública;
  verifique os valores predefinidos do parâmetro de imagem principal e os mapeamentos do módulo de implementação.
- **503 em produtos:** verifique os registos do produto, a revisão da imagem e o URL HTTPS interno injetado.
- **404 num caminho inesperado:** a API do produto é só de leitura; verifique a rota, não um handler CRUD inexistente.
- **Sem telemetria:** inspecione as cadeias de ligação do runtime sem as expor e
  aguarde o atraso de ingestão. Confirme que a variável de ambiente da cadeia de ligação está
  presente antes do arranque; as execuções locais deixam a telemetria desativada intencionalmente.
  Mantenha o arranque do SDK antes das importações da framework e instale o ficheiro de bloqueio
  confirmado `npm ci`; gerações mistas da API OpenTelemetry podem desativar silenciosamente o fornecedor
  Node. Os traces de registo, por si só, não comprovam a instrumentação dos pedidos Flask.

A partir deste diretório de exemplo:

```bash
azd down
```

Reveja as confirmações de eliminação e verifique se o grupo de recursos dedicado foi removido.

[Anterior: API Flask](../../../../../examples/container-app/simple-flask-api) · [Seguinte: Aplicação de base de dados](../../../../../examples/database-app) ·
[Desenvolvimento com IA](../../../docs/chapter-02-ai-development/README.md) ·
[Página inicial do curso](../../../README.md) · [Comunicar um problema](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->