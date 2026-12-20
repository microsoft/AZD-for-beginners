# Flask e Azure SQL no App Service

**Nível:** Intermediário · **Tempo:** 30–60 minutos após os pré-requisitos

Implante uma API Flask somente leitura com o Azure Developer CLI (`azd`). Este exemplo usa
tokens do Microsoft Entra em vez de senhas SQL. Uma identidade gerenciada é uma identidade do Azure
atribuída ao seu aplicativo; o Azure fornece suas credenciais.

O **mesmo Dockerfile é executado localmente e no Linux App Service**. Ao contrário de uma implantação por código-fonte/ZIP
, isso instala o driver de sistema ODBC do Microsoft SQL propriamente dito, além dos
pacotes Python. Não são necessárias senhas, chaves de API nem credenciais de administrador do registro
.

## O que você aprenderá

Você provisionará a infraestrutura, inicializará o banco de dados como o
administrador de implantação e, em seguida, executará a API como uma identidade separada somente de leitura.

Você também vai diferenciar um produto não encontrado (404) de uma indisponibilidade do banco de dados (503 no
endpoint de prontidão), e executar testes locais sem uma assinatura do Azure.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Recursos: grupo de recursos dedicado, plano do Serviço de Aplicativo do Linux B1, Aplicativo Web em contêiner,
Azure Container Registry Básico, identidade gerenciada atribuída pelo usuário, SQL exclusivo do Entra
servidor, banco de dados SQL Básico de 2 GB, Application Insights e Log Analytics.

## Pré-requisitos

Para implantação, instale as ferramentas abaixo. O Docker precisa estar executando contêineres Linux.
O Python do host executa apenas ganchos de implantação da biblioteca padrão; ele não precisa de
Flask, pyodbc ou um driver ODBC instalado localmente.

Use a **mesma conta, locatário e assinatura do Azure** para `az` e `azd`.
O modelo padrão espera um usuário humano para implantação, não uma entidade de serviço de CI.

• **Azure Developer CLI:** Estável `azd` **1.40.1 ou posterior**, com suporte à implantação de contêiner do App Service.
• **Azure CLI:** Entre com uma identidade que possa se tornar o administrador do SQL no Entra.
• **Docker:** Compile e execute Linux `amd64` contêineres, inclusive em máquinas de desenvolvimento ARM.
• **Python:** Python 3.10+ no host para os hooks; a imagem do aplicativo usa **3.15.3**, a versão estável mais recente verificada em 2026-12-10.
• **PowerShell 7:** Necessário para hooks azd no Windows. Os hooks POSIX usam `sh` e `python3`.
• **Permissões do Azure:** Criação de recursos mais `Microsoft.Authorization/roleAssignments/write`, por exemplo, Contributor e Role Based Access Control Administrator no escopo da implantação. O provisionamento atribui AcrPull com escopo de ACR ao aplicativo e AcrPush ao responsável pela implantação.
• **Rede:** Saiba qual é o endereço IPv4 público de saída da sua máquina. Uma VPN ou um proxy corporativo pode alterar o endereço que o SQL vê.

```powershell
azd version
az version
docker version
azd auth login
az login
```

As dependências do Python estão fixadas em versões estáveis verificadas em 2026-12-10:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 e
microsoft-opentelemetry 1.6.0. A imagem usa Debian 13 (Trixie), com suporte do
Microsoft ODBC Driver 18, e instala o pacote atual `msodbcsql18` pacote do
repositório da Microsoft para Debian 13. A compilação aceita o EULA desse driver.
A compilação do Docker usa por padrão o índice público do PyPI; `PYTHON_PACKAGE_INDEX` é um
argumento de compilação opcional para o espelho HTTPS confiável de pacotes de uma organização.
Nunca coloque credenciais do espelho em argumentos de compilação.

## Implantar e inicializar

Os comandos a seguir usam o PowerShell na raiz do repositório. Informe seu próprio
endereço IPv4 público de forma privada; não cole informações da conta nem tokens em
Git, issues ou logs. `azd` armazena os valores de ambiente no diretório ignorado `.azure`
diretório.

O provisionamento altera recursos do Azure e cria as atribuições de função documentadas.
Revise o modelo e as implicações de custo antes de executá-lo.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Escolha uma região compatível quando solicitado. `AZURE_PRINCIPAL_ID`, fornecido pelo azd,
torna-se o administrador do SQL no Entra. A autenticação por senha do SQL está desabilitada.
O provisionamento deixa uma referência de imagem de contêiner pendente; o site começa a servir
o aplicativo somente depois que `azd deploy` compila, envia e seleciona sua imagem.

O `postprovision` gancho:

1. Cria uma cópia local da imagem do aplicativo com uma identificação exclusiva.
2. Obtém um token de acesso com escopo SQL da sessão da CLI do Azure, usando a
   assinatura provisionada.
3. Passa esse token para um contêiner de curta duração via **entrada padrão**, e não como argumentos de comando,
   arquivo de ambiente, camada da imagem ou saídas da implantação.
4. Cria `dbo.products` e insere cinco linhas somente se a tabela estiver vazia.
5. Cria um usuário de banco de dados contido para a identidade gerenciada do aplicativo e concede
   **SELECT em `dbo.products` apenas**. A criação explícita baseada em SID evita exigir
   permissões de leitura do diretório para a identidade do servidor SQL. Para `TYPE = E`
   identidades gerenciadas, esse SID codifica o **ID do cliente**, e não o
   ID do objeto/ID da entidade principal. O hook lê `WEB_IDENTITY_CLIENT_ID`; o aplicativo seleciona
   a mesma identidade por meio de `AZURE_CLIENT_ID`. Os IDs de entidade principal continuam corretos para
   atribuições de função do Azure, mas não devem ser usados para este SID do SQL.
6. Confirma atomicamente ou reverte em caso de falha e, em seguida, remove seu contêiner e a
   imagem com identificação exclusiva. Um bloqueio transacional do aplicativo serializa as execuções de inicialização.
   A propriedade da transação fica com o ODBC (`autocommit=False` e
   `commit()`/`rollback()`); nenhum comando SQL explícito `BEGIN TRANSACTION` é adicionado além disso.
   O sucesso só é registrado após a conclusão da confirmação e do fechamento da conexão.

O app nunca inicializa o esquema nem semeia dados na inicialização e não tem permissões de DDL/gravação
permissões. O Gunicorn simplesmente atende às solicitações. O processo de inicialização tenta novamente por um breve período para verificar se o SQL está pronto
Se falhar, verifique sua identidade da CLI, o administrador do SQL Entra e o
endereço do firewall e tente novamente:

```powershell
azd hooks run postprovision
azd deploy
```

Excluir//substituir a identidade do aplicativo não remapeia silenciosamente um usuário SQL existente
usuário SQL: a inicialização falha para que um administrador possa revisar esse usuário primeiro.
A migração de uma versão mais antiga deste exemplo baseada em senha deve usar um
**novo ambiente azd**; converter a autenticação e os usuários de um servidor existente
é uma migração administrativa separada.

## Verifique a API implantada

Após a implantação, chame os endpoints abaixo. A API não tem interface de usuário no navegador nem rotas de escrita
de escrita. Uma tabela vazia é válida; em um banco de dados não modificado, você deverá ver cinco
produtos.

`/health` verifica se o aplicativo consegue consultar a **tabela real de produtos**, e não apenas
abrir uma conexão. Portanto, detecta a ausência do esquema e da permissão de SELECT
além de falhas de conexão.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Esperado: home 200; health 200 com `status: healthy`; cinco produtos; Laptop com preço de
1299.99; ID inexistente 404. Uma falha no banco de dados retorna health 503 e query 500,
com erros genéricos que não expõem os detalhes de conexão da/conta.

## Validação local sem Azure

Estes comandos compilam o runtime real e executam testes unitários da biblioteca padrão.
Os testes simulam conexões SQL e credenciais, **não** o roteamento do Flask nem a resposta
serialização. Nenhum login do Azure, serviço SQL, segredo ou destino de telemetria é
necessário.

O fixture HTTP abaixo é explicitamente **SQL simulado**: ele verifica o Gunicorn e o
contrato HTTP, não a autenticação do Azure SQL nem a sintaxe SQL. Os arquivos de teste são excluídos
da imagem da aplicação.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

Para fazer um teste rápido de HTTP local em um serviço ativo, escolha um nome exclusivo para o contêiner e uma porta não utilizada:

```powershell
$Name = "database-app-mock-$([guid]::NewGuid().ToString('N').Substring(0,12))"
docker run -d --platform linux/amd64 --name $Name -p 127.0.0.1:18080:8000 `
  --mount "type=bind,source=$Sample\tests,target=/tests,readonly" `
  database-app:local gunicorn --bind 0.0.0.0:8000 --pythonpath /app `
  --chdir /tests mock_wsgi:application
try {
    curl.exe --fail-with-body http://127.0.0.1:18080/health
    curl.exe --fail-with-body http://127.0.0.1:18080/products
} finally {
    docker rm -f $Name
}
```

Aguarde um momento para o Gunicorn iniciar antes de fazer solicitações. Para verificar falhas,
execute a imagem normalmente **sem configurações de SQL**: `/` continua sendo 200 e `/health`
retorna 503. Não há intencionalmente nenhuma opção em tempo de execução que habilite um banco de dados falso.

Compile a infraestrutura sem provisionamento:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Desenvolvimento local com SQL real

Use o Python 3.15 instalado e o Microsoft ODBC Driver 18 para desenvolvimento nativo.
O aplicativo usa sua identidade da CLI do Azure quando `AZURE_CLIENT_ID` não está definida. O Azure define
essa variável como a identidade gerenciada atribuída no contêiner implantado.

Entre como o administrador do SQL Entra provisionado ou peça a um administrador
para criar um usuário de desenvolvedor separado com as permissões de banco de dados apropriadas. Certifique-se de que
a regra de firewall do desenvolvedor corresponda ao seu endereço de saída atual.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` é uma referência, **não carregada automaticamente**. O aplicativo cria uma
string de conexão criptografada a partir de configurações separadas de nome do host/do banco de dados e fornece
um novo token de acesso do Entra para cada conexão. O pooling de ODBC é desabilitado para que
conexões autenticadas por token fechadas não sejam reutilizadas inesperadamente.

## Monitoramento e solução de problemas

O aplicativo usa a **Microsoft OpenTelemetry Distro**, agora recomendada pelo
Microsoft Learn para novas instrumentações em Python e migrações do OpenCensus.
Ele é inicializado antes do Flask e seleciona apenas o chamado `database_app` logger.
As configurações do Application Insights são fornecidas pela infraestrutura, não são incluídas no repositório como
strings de conexão nem impressas nas saídas de implantação.

A telemetria automática de solicitações do Flask e os logs de aplicativo nomeados são habilitados quando
`APPLICATIONINSIGHTS_CONNECTION_STRING` está presente. Isso **não** configura
auditoria SQL, spans de dependência SQL, alertas ou rede privada. Os testes locais
mantêm a telemetria desabilitada. Não inicialize as distribuições Microsoft e Azure Monitor
no mesmo processo nem habilite a instrumentação automática duplicada do App Service.

Após as solicitações, examine os Logs do Application Insights, considerando o atraso de ingestão:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Falha na implantação da imagem:** Verifique a versão do azd, o Docker, a saída do endpoint do ACR e a propagação da atribuição de função no registro. Tente novamente `azd deploy` após a propagação; não habilite senhas de administrador do registro.
• **Erros de ODBC:** A imagem instala o Driver 18 e `libgssapi-krb5-2`. Para desenvolvimento nativo, é necessário usar o mesmo driver compatível; instalar apenas o pyodbc não é suficiente.
• **Falha na inicialização:** Confirme se a identidade da CLI e a assinatura correspondem às do azd, verifique `SQL_CLIENT_IP`, e então execute novamente o hook. O hook suprime intencionalmente as credenciais brutas/e as exceções do driver.
  As falhas informam apenas o SQLSTATE e códigos numéricos de erro do SQL, nunca a
  mensagem do driver. O SQLSTATE `42000` com o código SQL `40615` indica uma negação pelo firewall do SQL.
  Um serviço HTTPS de consulta de IP acessado por um proxy pode informar um endereço IP público diferente
  do endereço de saída usado pela conexão/TDS do SQL. Verifique o endereço real
  de saída do cliente SQL em particular e permita apenas esse endereço IPv4 exato;
  nunca amplie o firewall para todos os endereços de clientes para fins de solução de problemas.
• **Verificação de integridade 503:** Verifique o esquema, o SID do usuário contido, a concessão de SELECT e o firewall do SQL. Nunca desative a verificação de TLS para contornar um erro de conexão.
  Os logs de execução contêm apenas o SQLSTATE e códigos numéricos do SQL. Para falhas de login,
  verifique se o SID do SQL codifica o **ID do cliente**.
  O bootstrap rejeita deliberadamente um usuário existente com um SID diferente; um
  administrador precisa revisar e recriar esse usuário de exemplo, em vez de remapear
  o usuário.
• **Alterações no esquema:** Atualize as migrações de bootstrap/administrativo e execute novamente o hook. `azd deploy` sozinho, intencionalmente, não pode alterar o esquema.

## Exercícios, custos e limpeza

Teste um ID de produto inexistente e, em seguida, defina o preço de um produto como zero por meio do SQL Query
Editor como administrador. `/products/1` deve retornar `0.0`, e não `null`.
Restaure o preço original depois. Não faça testes com dados de produção.

O App Service B1, o SQL Basic e o ACR Basic geram cobranças contínuas; o Log Analytics
a ingestão e o armazenamento podem gerar custos adicionais. Parar o aplicativo Web não interrompe as cobranças do plano do App Service
Consulte a [calculadora de preços](https://azure.microsoft.com/pricing/calculator/).

**Atalhos didáticos:** A rede pública do SQL está habilitada. `AllowAzureServices`
permite o tráfego originado no Azure de assinaturas de outros clientes, bem como
este aplicativo, ainda sujeito à autorização do Entra. `DeveloperBootstrap` permite o seu
único IP informado e persiste para que a reexecução do bootstrap/o desenvolvimento local funcione.
Remova essa regra quando ela não for mais necessária ou remova a amostra inteira com azd.
A produção também precisa de autenticação da API, rede privada/com escopo definido, migrações formais
revisão de observabilidade, testes de backup/e recuperação, além de atualizações de dependências.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Revise o aviso de exclusão e remova apenas os recursos dedicados do exemplo.
Remova sua própria imagem de teste local com `docker image rm database-app:local`.

## Referências oficiais

A implementação foi revisada com base nestas fontes em **2026-12-10**.
Implantação na nuvem, autenticação do Entra/permissões e ingestão de telemetria ainda
exigem uma assinatura real para serem verificadas; mocks locais não as comprovam.

• [Versões estáveis do Python](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: configuração do Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Código-fonte da distribuição Microsoft OpenTelemetry](https://github.com/microsoft/opentelemetry-distro-python)
• [Contêineres do App Service com azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [Ganchos do azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [ODBC Driver 18 no Linux](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [Tokens de acesso do Entra para ODBC](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER com SID e TYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Configuração do Entra no Azure SQL](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Exemplos de contêineres](../../../../examples/container-app) · [Página inicial do curso](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->