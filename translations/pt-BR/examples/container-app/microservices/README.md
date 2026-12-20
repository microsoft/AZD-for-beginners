# Microsserviços com dois serviços — Azure Container Apps

**Nível:** Intermediário · **Duração:** 45–60 minutos, incluindo a configuração

Este exemplo de aprendizado implementa um **gateway de API em Node&#46;js** e um serviço de produtos **Python somente leitura
de produtos**. O código&#45;fonte, os Dockerfiles, o Bicep e a configuração do azd estão incluídos&#46;
Não é um sistema reforçado para produção&#46;

## O que você vai aprender

- Implantar dois serviços de forma independente&#46;
- Usar um FQDN interno do backend por HTTPS&#46;
- Verificar respostas de sucesso, não encontrado e serviço indisponível&#46;
- Entender a telemetria e os limites de escalabilidade independente&#46;

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

O catálogo de produtos contém cinco produtos fixos em memória&#46; Não há manipuladores **POST,
PUT nem DELETE**, banco de dados, Service Bus, serviço de pedidos/usuário/serviço de notificações,
c#, nem código em Go&#46; Essas são ideias para desenvolvimento futuro, não funcionalidades incluídas&#46;
O gateway não autentica usuários; a entrada interna não substitui
a autorização da aplicação&#46;

## Pré&#45;requisitos

Conclua primeiro a [API Flask única](../../../../../examples/container-app/simple-flask-api) &#46;
Instale uma versão estável atual do azd (versão validada em 2026&#45;12&#45;10&#58; 1&#46;40&#46;1), Azure CLI
e Docker com o daemon em execução&#46; Você precisa de uma assinatura do Azure, permissões para
criar recursos e atribuir funções, além de cota regional do Container Apps&#46;

```bash
azd version
az version
docker info
azd auth login
az login
```

Use a mesma assinatura nas duas ferramentas de CLI&#46; Os comandos abaixo usam Bash&#46;

## Implantar e verificar

Na raiz do repositório&#58;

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

**Sucesso:** health 200; list 200 com **cinco** produtos; o produto 1 é um Laptop
com preço de 999&#46;99 e estoque de 50; um produto desconhecido retorna 404&#46;
As descrições são incluídas nas respostas; os horários variam&#46;

A provisionamento inicial usa imagens públicas hello&#45;world na porta 80 para evitar
tentar extrair imagens inexistentes de um registro vazio&#46; Os módulos Bicep específicos dos serviços
e os arquivos de parâmetros os substituem por imagens compiladas e portas de aplicativo/com verificações
`azd deploy`&#46; Os parâmetros principais preservam os nomes das imagens publicados para provisionamentos posteriores&#46;

Para a integração, as entradas principais continuam sendo `environmentName`, `location`,
`apiGatewayImage`e `productServiceImage`&#46; Os valores das imagens são associados a
`SERVICE_API_GATEWAY_IMAGE_NAME` e `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
Os parâmetros dos serviços consomem `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`e `PRODUCT_SERVICE_HOST` saídas&#46; O endpoint do registro
é `AZURE_CONTAINER_REGISTRY_ENDPOINT`; o endpoint público de verificação
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` é uma URL HTTPS interna&#46;
Não há novas credenciais fornecidas pelo usuário nem parâmetros de provisionamento&#46;

## Serviços e rede

| Serviço | Endpoints expostos | Recursos padrão |
|---|---|---|
| Gateway | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 réplicas |
| Produto | GET `/`, `/health`, `/products`, `/products/<id>` | 0,5 vCPU, 1 GiB, 1–10 réplicas |

A entrada do produto tem `external: false` e `allowInsecure: false`&#46; O Bicep injeta
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` no gateway&#46; O HTTP faria um redirecionamento
; o HTTPS corresponde à entrada configurada&#46; Um nome DNS curto deve corresponder ao
**nome real do Container App**, e não à chave lógica do serviço `product-service`.
Não tente chamar a URL interna diretamente do seu laptop&#46;

O gateway tem um tempo limite de cinco segundos para chamadas ao produto&#46; IDs de produto inexistentes
são propagados como 404; falhas de transporte/e outras falhas do backend retornam 503&#46; O gateway
`/health` verifica somente o gateway, não a disponibilidade do backend&#46;
As respostas não expõem endereços do backend nem detalhes de exceções&#46; JSON malformado
retorna 400, um corpo JSON grande demais retorna 413 e rotas desconhecidas retornam JSON 404&#46;

## Arquivos e configuração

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

Escalabilidade, CPU/memória, portas e verificações são definidas em `infra/app/*.bicep`&#46; Altere esses
arquivos e execute `azd up` para aplicar a infraestrutura e reimplantar&#46; Este exemplo não tem um parâmetro de
`GATEWAY_MAX_REPLICAS` variável de ambiente&#46;

Para alterações somente no código&#58;

```bash
azd deploy product-service
azd deploy api-gateway
```

A imagem Node usa o Node 26 LTS; a imagem Python usa o Python 3&#46;15, que atende ao
requisito do Microsoft OpenTelemetry 1&#46;6&#46;0 `Python >=3.10` &#46; Ambos são executados como usuários sem privilégios de root e escutam em
`0.0.0.0`&#46; As verificações de entrada/usam a porta 8080 (para o gateway) e 8000 (para o produto), respectivamente&#46;
As extrações de imagens privadas usam identidades gerenciadas separadas, com escopo do registro, `AcrPull`,
e não senhas de administrador do registro&#46; A conta de administrador do registro está desabilitada&#46;

Para testes de regressão do código&#45;fonte, use localmente Python 3&#46;15 e Node&#46;js 26&#46;12&#46;1 ou uma versão 26&#46;x mais recente&#58;

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

Esperado&#58; os seis testes de produto e os oito resultados de teste do Node passam&#46; Os testes do gateway
exercitam um backend de teste local, incluindo tempo limite, desconexão, erro 500 do backend,
404, IDs inválidos, JSON malformado e entrada grande demais&#46; Eles não precisam de credenciais do Azure&#46;
Os testes de regressão com telemetria habilitada também exercitam os SDKs reais em processos novos,
capturando spans localmente em vez de enviá&#45;los ao Azure&#46;
Consulte o [guia de versões e testes HTTP](../README.md#versions-and-local-regression-checks)
para ver as versões estáveis exatas, as fontes oficiais e os argumentos opcionais de compilação com espelho de pacotes&#46;

## Desenvolvimento local com Docker

Execute neste diretório de exemplo&#46; Use uma rede definida pelo usuário, **não `localhost`
para se conectar de um contêiner ao outro**:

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

Esperado&#58; cinco produtos&#46; O HTTP é usado somente nesta rede local do Docker&#46;

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## Monitoramento

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` abre uma visualização do portal; não transmite logs para o terminal&#46;
O SDK do Node precisa ser iniciado **antes de carregar Express e Axios**. O Application
Insights 3&#46;17&#46;1 é compatível com o ambiente de execução Node&#46;js 26&#46;15&#46;0 testado (e sua faixa de versões do mecanismo Node 26
é `^26.12.1`)&#46; As substituições do npm mantêm intencionalmente o exportador em
`1.0.0-beta.47`, de acordo com a dependência do Azure Monitor 1&#46;21&#46;0, e a API do OpenTelemetry
em `1.9.1`, dentro da faixa de compatibilidade com pares do SDK 2&#46;x&#46; O exportador `beta.48` introduz dependências do SDK 3&#46;x
; permitir as duas gerações da API neste grafo causou erros de registro
e um provedor de tracer sem operação&#46; Mantenha essas restrições de compatibilidade até
que uma atualização do SDK passe pelo teste de regressão com telemetria habilitada&#46;
A substituição da instrumentação HTTP fixa `@opentelemetry/instrumentation-http` na versão
`0.222.0` para corrigir [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
Esta versão remove de spans de solicitações recebidas parâmetros de consulta confidenciais conhecidos, como credenciais
de URLs assinadas&#46; O teste de regressão da telemetria verifica essa
remoção, preservando os parâmetros de consulta não confidenciais&#46;

O SDK do Node coleta solicitações do gateway/e dependências&#46; Python usa a distribuição compatível
`microsoft-opentelemetry` , não o OpenCensus descontinuado&#46; Antes de criar o Flask,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
configura a instrumentação automática de solicitações do Flask, a instrumentação de dependências
compatível e os logs da aplicação&#46; Importe `Flask` **depois** dessa chamada&#58; o instrumentador
substitui `flask.Flask`, então uma importação anterior `from flask import Flask`
mantém uma classe sem instrumentação, mesmo que o registro em log e as dependências HTTP funcionem&#46;
A distribuição lê
`APPLICATIONINSIGHTS_CONNECTION_STRING` do ambiente, injetado como um segredo do Container Apps pelo Bicep&#46; Nenhum exportador de telemetria é iniciado quando esse valor
está ausente, permitindo que os testes locais funcionem offline&#46; A instrumentação do Node e do Python deve
propagar o contexto de rastreamento padrão; a ingestão no Azure e a correlação entre serviços
ainda precisam ser verificadas após a implantação&#46;
Os spans HTTP SERVER recebidos devem preencher

; os spans HTTP CLIENT de saída `requests`preenchem
&#46; As mensagens do Python `dependencies`preenchem `logger.info` e não `traces`,
, mesmo quando o texto diz “Request”&#46; As mensagens do gateway `requests`continuam sendo logs stdout; a telemetria do console não está habilitada&#46; A amostragem e `console.log`
o atraso na ingestão significam que essas tabelas não necessariamente terão a mesma quantidade de linhas&#46;
Um valor de
não definido no ambiente de execução `OTEL_SERVICE_NAME` gera uma função alternativa, como
`unknown_service:python3.15`; isso, por si só, não significa que o rastreamento de solicitações esteja com problemas&#46;
Essa variável de ambiente de execução não é injetada atualmente pelo Bicep nem mapeada de env do azd&#46;

Nos Logs do Application Insights, gere solicitações e inspecione&#58;

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Para mensagens da aplicação Python&#58;

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

Considere o atraso na ingestão e a amostragem; não espere uma contagem exata de solicitações nem uma
latência garantida&#46; Nenhum alerta ou painel personalizado está configurado&#46;

## Exercícios práticos

### Exercício 1&#58; Modificar o catálogo

**Ponto de partida:** `src/product-service/main.py`.
**Objetivo:** verificar a implantação independente do serviço&#46;
Altere o estoque de Laptop de 50 para 49 na lista fixa `products` , execute
`azd deploy product-service`e solicite `${GATEWAY_URL}/api/products/1`.

**Critérios de sucesso / a solução:** HTTP 200 com `"stock":49`&#46; Restaure o valor 50 e reimplante&#46;
**Problema comum:** editar o gateway em vez do serviço que contém o catálogo&#46;
Isso altera os dados de origem, não um banco de dados de estoque persistente&#46;

### Exercício 2&#58; Verificar a configuração de réplicas

**Ponto de partida:** `infra/app/product-service.bicep`.
**Objetivo:** observar uma alteração de infraestrutura sem fazer suposições sobre o escalonamento automático&#46;
Altere `minReplicas: 1` para `minReplicas: 2`, execute `azd up`, e então&#58;

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**Critérios de sucesso:** o mínimo configurado é 2 e o máximo permanece 10&#46;
Restaure o mínimo para 1 e execute `azd up`.
**Problema comum:** `azd deploy` sozinho não aplica alterações à infraestrutura compartilhada não relacionada&#46; Não defina
como zero para simular uma falha&#46; `maxReplicas` Isso verifica a configuração, não um teste de carga nem uma contagem instantânea garantida de réplicas&#46;
&#45;

### Exercício 3&#58; Testar localmente o tratamento de serviço indisponível

**Ponto de partida:** os dois contêineres Docker locais acima estão em execução&#46;
**Objetivo:** diferenciar uma falha do backend de um produto inexistente&#46;
Pare somente o contêiner do produto&#58;

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**Critérios de sucesso:** enquanto estiver parado, o gateway retorna 503 com
`"error":"Product service unavailable"`; depois de reiniciá&#45;lo, a lista retorna 200&#46;
Se necessário, tente novamente após uma breve espera pela inicialização&#46;
**Problema comum:** parar o gateway testa uma falha diferente (sem resposta HTTP).

## Custos e lacunas para produção

As réplicas mínimas padrão mantêm a computação em execução&#46; O registro e o monitoramento também geram
custos&#46; Não há um total mensal fixo $50/validado&#58; estime a CPU regional/e a
memória,
[horas de réplicas, solicitações, registro e retenção de logs na](https://azure.microsoft.com/pricing/calculator/).
calculadora de preços do Azure

&#46; Exclua prontamente os recursos de aprendizado&#46;/O trabalho para produção inclui autenticação,
autorização, identidades gerenciadas com escopo definido, dados persistentes, validação de entradas/e respostas, verificação da observabilidade,
testes de/carga e falhas, CI//CD, alertas e procedimentos de recuperação&#46; Adicionar um serviço de pedidos,
fila ou banco de dados é uma tarefa de implementação separada, não um exercício concluído
nem uma funcionalidade já disponível aqui&#46;

## Solução de problemas e limpeza

- **Imagem não encontrada durante o provisionamento inicial:** a inicialização deve usar a imagem pública;
  verifique os valores padrão dos parâmetros de imagem principais e os mapeamentos dos módulos de implantação&#46;
- **503 ao consultar produtos:** verifique os logs do produto, a revisão da imagem e a URL HTTPS interna injetada&#46;
- **404 em caminho inesperado:** a API do produto é somente leitura; verifique a rota, não um manipulador CRUD inexistente&#46;
- **Sem telemetria:** inspecione as cadeias de conexão do ambiente de execução sem expô&#45;las e
  aguarde o atraso de ingestão&#46; Confirme se a variável de ambiente da cadeia de conexão está
  presente antes da inicialização; as execuções locais deixam a telemetria desabilitada intencionalmente&#46;
  Mantenha a inicialização do SDK antes das importações do framework e instale o arquivo de lock
  confirmado `npm ci`; gerações diferentes da API do OpenTelemetry podem desabilitar silenciosamente o provedor do
  Node&#46; Somente os logs de traces não comprovam a instrumentação de solicitações do Flask&#46;

Neste diretório de exemplo&#58;

```bash
azd down
```

Revise as solicitações de exclusão e confirme que o grupo de recursos dedicado foi removido&#46;

[Anterior&#58; API Flask](../../../../../examples/container-app/simple-flask-api) · [Próximo&#58; Aplicativo com banco de dados](../../../../../examples/database-app) ·
[Desenvolvimento com IA](../../../docs/chapter-02-ai-development/README.md) ·
[Página inicial do curso](../../../README.md) · [Relatar um problema](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->