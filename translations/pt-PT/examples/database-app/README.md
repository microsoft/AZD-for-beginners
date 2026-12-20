# Flask e Azure SQL no App Service

**Nível:** Intermédio · **Tempo:** 30–60 minutos após os pré-requisitos

Implementar uma API Flask só de leitura com Azure Developer CLI (`azd`). Este exemplo utiliza
tokens do Microsoft Entra em vez de palavras-passe de SQL. Uma identidade gerida é uma identidade do Azure
atribuída à sua aplicação; o Azure fornece as respetivas credenciais.

O **mesmo Dockerfile funciona localmente e no Linux App Service**. Ao contrário de uma implementação a partir de um/ZIP
de código-fonte, isto instala o verdadeiro controlador de sistema ODBC do Microsoft SQL, bem como
os pacotes Python. Não são necessárias palavras-passe, chaves de API ou credenciais de administrador do registo
para tal.

## O que irá aprender

Vai aprovisionar a infraestrutura, inicializar a base de dados como administrador de implementação
e, em seguida, executar a API como uma identidade separada, apenas de leitura.

Também distinguirá um produto inexistente (404) de uma indisponibilidade da base de dados (503 em
no endpoint de verificação de prontidão), e executará testes locais sem uma subscrição do Azure.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Recursos: grupo de recursos dedicado, plano do Serviço de Aplicações Linux B1, aplicação Web de contentor,
Azure Container Registry Básico, identidade gerida atribuída pelo utilizador, servidor SQL apenas com Entra
base de dados SQL Básica de 2 GB, Application Insights e Log Analytics.

## Pré-requisitos

Para a implementação, instale as ferramentas abaixo. O Docker tem de estar a executar contentores Linux.
O Python do anfitrião executa apenas hooks de implementação da biblioteca padrão; não necessita de
Flask, pyodbc, nem de um controlador ODBC instalado localmente.

Utilize a **mesma conta do Azure, o mesmo inquilino e a mesma subscrição** para `az` e `azd`.
O modelo predefinido espera um utilizador humano para a implementação, não uma entidade de serviço de CI.

• **Azure Developer CLI:** Estável `azd` **1.40.1 ou posterior**, com suporte para implementação de contentores do App Service.
• **Azure CLI:** Inicie sessão com uma identidade que possa tornar-se administrador do SQL do Microsoft Entra.
• **Docker:** Compilar e executar contentores Linux `amd64` , incluindo em máquinas de desenvolvimento ARM.
• **Python:** Python 3.10+ no anfitrião para os hooks; a imagem da aplicação utiliza **3.15.3**, a versão estável mais recente verificada em 2026-12-10.
• **PowerShell 7:** Necessário para os hooks azd do Windows. Os hooks POSIX utilizam `sh` e `python3`.
• **Permissões do Azure:** Criação de recursos, além de `Microsoft.Authorization/roleAssignments/write`, por exemplo, as funções Colaborador e Administrador do Controlo de Acesso Baseado em Funções no âmbito da implementação. O aprovisionamento atribui AcrPull com âmbito do ACR à aplicação e AcrPush ao implementador.
• **Rede:** Conheça o endereço IPv4 público de saída da sua máquina. Uma VPN ou um proxy empresarial pode alterar o endereço que o SQL vê.

```powershell
azd version
az version
docker version
azd auth login
az login
```

As dependências Python estão fixadas em versões estáveis verificadas em 2026-12-10:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 e
microsoft-opentelemetry 1.6.0. A imagem utiliza Debian 13 (Trixie), com suporte de
Microsoft ODBC Driver 18 e instala a versão atual do `msodbcsql18` pacote do
repositório Debian 13 da Microsoft. A compilação aceita o EULA desse controlador.
A compilação Docker utiliza por predefinição o índice público do PyPI; `PYTHON_PACKAGE_INDEX` é um
argumento de compilação opcional para o espelho HTTPS de pacotes de confiança de uma organização.
Nunca inclua credenciais do espelho nos argumentos de compilação.

## Implementar e inicializar

Os seguintes comandos utilizam o PowerShell a partir da raiz do repositório. Indique o seu próprio
endereço IPv4 público em privado; não cole informações da conta nem tokens no
Git, em problemas ou em registos. `azd` guarda os valores do ambiente em `.azure`
, um diretório ignorado.

O aprovisionamento altera os recursos do Azure e cria as atribuições de funções documentadas.
Reveja o modelo e as implicações de custos antes de o executar.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Escolha uma região suportada quando lhe for pedido. `AZURE_PRINCIPAL_ID`, fornecido pelo azd,
passa a ser o administrador do SQL Entra. A autenticação por palavra-passe SQL está desativada.
O aprovisionamento deixa uma referência de imagem de contentor pendente; o site só começa a servir
a aplicação apenas depois de `azd deploy` constrói, envia e seleciona a respetiva imagem.

O `postprovision` hook:

1. Cria uma cópia local da imagem da aplicação com uma etiqueta exclusiva.
2. Obtém um token de acesso com âmbito SQL da sessão do Azure CLI, utilizando a subscrição
   provisionada.
3. Passa esse token para um contentor de curta duração através de **stdin**, nem de argumentos de comando,
   de um ficheiro de ambiente, de uma camada da imagem ou de saídas da implementação.
4. Cria `dbo.products` e insere cinco linhas iniciais apenas quando a tabela está vazia.
5. Cria um utilizador de base de dados contido para a identidade gerida da aplicação e concede
   **SELECT em `dbo.products` apenas**. A criação explícita baseada em SID evita a necessidade de
   permissões de leitura do diretório para a identidade do servidor SQL. Para `TYPE = E`
   identidades geridas, este SID codifica o **ID de cliente**, e não o respetivo ID de
   objeto/principal. O hook lê `WEB_IDENTITY_CLIENT_ID`; a aplicação seleciona
   a mesma identidade através de `AZURE_CLIENT_ID`. Os IDs principais continuam corretos para atribuições de funções do Azure, mas não devem ser utilizados para este SID do SQL.
   Os IDs principais continuam corretos para atribuições de funções do Azure, mas não devem ser utilizados para este SID do SQL.
6. Confirma atomicamente ou reverte em caso de falha e, em seguida, remove o contentor e a
   imagem com etiqueta exclusiva. Um bloqueio transacional da aplicação serializa as execuções de inicialização.
   A gestão da transação fica a cargo do ODBC (`autocommit=False` e
   `commit()`/`rollback()`); não é adicionada nenhuma instrução SQL explícita `BEGIN TRANSACTION` a mais.
   O sucesso só é registado depois de a confirmação e o encerramento da ligação estarem concluídos.

A aplicação nunca inicializa o esquema nem semeia dados no arranque e não dispõe de permissões DDL/de escrita
permissões. O Gunicorn limita-se a servir pedidos. O Bootstrap volta a tentar brevemente até que o SQL esteja
pronto. Se falhar, verifique a sua identidade da CLI, o administrador do SQL Entra e o
endereço da firewall; depois, tente novamente:

```powershell
azd hooks run postprovision
azd deploy
```

Eliminar/substituir a identidade da aplicação não remapeia silenciosamente um utilizador
SQL: a inicialização falha para que um administrador possa primeiro analisar esse utilizador.
A migração de uma versão anterior desta amostra baseada em palavra-passe deve utilizar um
**novo ambiente azd**; converter a autenticação e os utilizadores de um servidor existente
é uma migração administrativa separada.

## Verificar a API implementada

Após a implementação, invoque os endpoints abaixo. A API não tem interface de utilizador no browser nem operações de escrita através de
rotas. Uma tabela vazia é válida; numa base de dados sem alterações, deverá ver cinco
produtos.

`/health` verifica se a aplicação consegue consultar a **tabela de produtos propriamente dita**, e não apenas
abrir uma ligação. Assim, deteta a ausência do esquema e da permissão SELECT
em falta, bem como falhas de ligação.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Esperado: página inicial 200; estado de saúde 200 com `status: healthy`; cinco produtos; computador portátil com o preço de
1299.99; ID inexistente 404. Uma falha da base de dados devolve estado de saúde 503 e consulta 500,
com erros genéricos que não revelam os detalhes da ligação/conta.

## Validação local sem Azure

Estes comandos compilam o ambiente de execução real e executam os testes unitários da biblioteca padrão.
Os testes simulam as ligações SQL e as credenciais, **não** o encaminhamento do Flask nem a serialização das
respostas. Nenhum início de sessão no Azure, serviço SQL, segredo ou destino de telemetria é
necessário.

O fixture HTTP abaixo é explicitamente **SQL simulado**: verifica o Gunicorn e o
contrato HTTP, não a autenticação do Azure SQL nem a sintaxe SQL. Os ficheiros de teste são excluídos
da imagem da aplicação.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

Para um teste rápido de HTTP local em tempo real, escolha um nome de contentor exclusivo e uma porta não utilizada:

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

Aguarde um momento que o Gunicorn arranque antes de fazer pedidos. Para verificar as falhas,
execute a imagem normalmente **sem definições SQL**: `/` permanece 200 e `/health`
devolve 503. Não existe deliberadamente nenhuma opção de execução que ative uma base de dados fictícia.

Compilar a infraestrutura sem aprovisionar:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Desenvolvimento local com SQL real

Utilize um Python 3.15 instalado e o Microsoft ODBC Driver 18 para desenvolvimento nativo.
A aplicação utiliza a sua identidade do Azure CLI quando `AZURE_CLIENT_ID` não está definida. O Azure define
essa variável para a identidade gerida atribuída no contentor implementado.

Inicie sessão como administrador SQL do Entra aprovisionado ou peça a um administrador
que crie um utilizador de desenvolvimento separado com as permissões de base de dados adequadas. Certifique-se
de que a regra de firewall do programador corresponde ao seu endereço de saída atual.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` é uma referência, **não é carregado automaticamente**. A aplicação cria uma
cadeia de ligação encriptada a partir de definições separadas do nome do anfitrião/e da base de dados, e fornece
um novo token de acesso Entra para cada ligação. O agrupamento de ligações ODBC está desativado, pelo que
as ligações fechadas autenticadas por token não são reutilizadas inesperadamente.

## Monitorização e resolução de problemas

A aplicação utiliza a **Microsoft OpenTelemetry Distro**, agora recomendada pela
Microsoft Learn para nova instrumentação Python e migrações do OpenCensus.
É inicializado antes do Flask e seleciona apenas o `database_app` logger.
As definições do Application Insights são fornecidas através da infraestrutura, não sendo guardadas no repositório
cadeias de ligação nem impressas saídas de implementação.

A telemetria automática de pedidos do Flask e os registos de aplicação com nome são ativados quando
`APPLICATIONINSIGHTS_CONNECTION_STRING` está presente. Isto **não** configura
a auditoria SQL, os spans de dependência SQL, os alertas ou a rede privada. Os testes locais
mantêm a telemetria desativada. Não inicialize simultaneamente as distros Microsoft e Azure Monitor
no mesmo processo, nem ative a auto-instrumentação duplicada do App Service.

Após os pedidos, consulte os registos do Application Insights, tendo em conta o atraso na ingestão:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **A implementação da imagem falha:** Verifique a versão do azd, o Docker, o resultado do ponto final do ACR e a propagação da atribuição de funções do registo. Tente novamente `azd deploy` após a propagação; não ative as palavras-passe de administrador do registo.
• **Erros de ODBC:** A imagem instala o Driver 18 e `libgssapi-krb5-2`. O desenvolvimento nativo precisa do mesmo controlador suportado; instalar apenas pyodbc não é suficiente.
• **Falha no bootstrap:** Confirme que a identidade e a subscrição da CLI correspondem às do azd e verifique `SQL_CLIENT_IP`; em seguida, volte a executar o hook. O hook suprime intencionalmente as exceções brutas de credenciais/do controlador.
  As falhas comunicam apenas SQLSTATE e códigos de erro SQL numéricos, nunca aquilo que o controlador comunica como
  mensagem. SQLSTATE `42000` com o código SQL `40615` indica um bloqueio da firewall SQL.
  Um serviço HTTPS de eco de IP acedido através de um proxy pode comunicar um endereço IP público diferente
  do endereço de saída utilizado pela ligação SQL/TDS. Verifique o endereço de saída efetivamente utilizado pelo cliente SQL
  de forma privada e permita apenas esse endereço IPv4 exato;
  nunca alargue a firewall a todos os endereços dos clientes para fins de resolução de problemas.
• **Estado de funcionamento 503:** Verifique o esquema, o SID do utilizador contido, a concessão SELECT e a firewall SQL. Nunca desative a verificação TLS para contornar um erro de ligação.
  Os registos de execução contêm apenas SQLSTATE e códigos SQL numéricos. Em caso de falhas de início de sessão,
  verifique se o SID SQL codifica a identidade gerida selecionada, incluindo o **ID de cliente**.
  O bootstrap rejeita deliberadamente um utilizador existente com um SID diferente; um
  administrador tem de rever e recriar esse utilizador de exemplo, em vez de o
  remapear silenciosamente.
• **Alterações ao esquema:** Atualize o bootstrap administrativo/as migrações e volte a executar o hook. `azd deploy` isoladamente, não pode alterar o esquema.

## Exercícios, custos e limpeza

Experimente um ID de produto inexistente e, em seguida, defina o preço de um produto como zero através de SQL Query
Editor como administrador. `/products/1` deverá devolver `0.0`, não `null`.
Restaure o preço original depois. Não faça testes com dados de produção.

B1 App Service, Basic SQL e Basic ACR têm custos contínuos; a ingestão do Log Analytics
e o armazenamento podem gerar custos. Parar a aplicação Web não interrompe as cobranças do plano App Service
. Consulte a [calculadora de preços](https://azure.microsoft.com/pricing/calculator/).

**Atalhos didáticos:** A rede pública do SQL está ativada. `AllowAzureServices`
permite tráfego com origem no Azure, proveniente das subscrições de outros clientes, bem como
esta aplicação, ainda sujeita à autorização do Entra. `DeveloperBootstrap` permite o seu
único IP fornecido e mantém-se para que a reexecução do bootstrap/o desenvolvimento local funcione.
Remova essa regra quando já não for necessária, ou remova todo o exemplo com azd.
A produção também precisa de autenticação da API, redes privadas/com âmbito definido, migrações formais
e análise da observabilidade, cópias de segurança/e testes de recuperação, bem como atualizações das dependências.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Reveja o aviso de eliminação e remova apenas os recursos dedicados da amostra.
Remova a sua própria imagem de teste local com `docker image rm database-app:local`.

## Referências oficiais

A implementação foi revista com base nestas fontes em **2026-12-10**.
Implementação na cloud, autenticação Entra/permissões e ingestão de telemetria continuam
a exigir uma subscrição real para serem verificadas; as simulações locais não as comprovam.

• [Versões estáveis do Python](https://www.python.org/downloads/)
• [Configuração do Microsoft OpenTelemetry para Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Código-fonte da distribuição Microsoft OpenTelemetry](https://github.com/microsoft/opentelemetry-distro-python)
• [Contentores do App Service com azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [Ganchos do azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [ODBC Driver 18 no Linux](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [Tokens de acesso Entra para ODBC](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER com SID e TYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Configuração do Entra para Azure SQL](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Exemplos de contentores](../../../../examples/container-app) · [Página inicial do curso](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->