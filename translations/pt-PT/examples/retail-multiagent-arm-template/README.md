# Estrutura de Infraestrutura Multiagente para Retalho

**Exemplo de arquitetura avançada — não é uma aplicação multiagente funcional.**

[Início do curso](../../README.md) ·
[Capítulo 5](../../docs/chapter-05-multi-agent/README.md) ·
[Esquema de arquitetura](../retail-scenario.md)

## O que isto implementa

Este diretório contém um template ARM, parâmetros e um script de deploy em Bash.
Não existe **`azure.yaml` nem código fonte de aplicação comercial**.

| Recurso | Estado real após o aprovisionamento |
|---|---|
| Conta principal do Azure OpenAI | `chat` implementação com `gpt-6.1-sol` versão `2026-09-29`, `GlobalStandard` |
| Conta secundária do OpenAI (opcional) | `inventory` implementação, modelo `gpt-5.4-mini` versão `2026-03-17`, `GlobalStandard` |
| Conta de embeddings (opcional) | `embedding` implementação, `text-embedding-3-small` versão `1`, `GlobalStandard`; sem pipeline de indexação |
| Conta OpenAI do avaliador | `grader` implementação, modelo `gpt-6.1-sol` versão `2026-09-29`, `GlobalStandard`; sem avaliador |
| AI Search | Serviço vazio; sem índice nem documentos |
| Armazenamento | Vazio `documents` e `uploads` contentores de blobs |
| Cosmos DB | Conta sem servidor, `chathistory` base de dados, `conversations` contentor particionado por `/userId`, TTL de item de 30 dias |
| Container Apps | O router e o frontend são executados `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` na porta 80 |
| Key Vault (opcional) | Cofre vazio com RBAC ativado; **sem segredos nem atribuições de funções** |
| Application Insights / Log Analytics (opcional) | Recursos e recolha de registos do ambiente; sem instrumentação personalizada da aplicação, alertas ou dashboards |
| Document Intelligence | Conta S0; sem fluxo de trabalho de processamento de documentos |

O Legacy Bing Search v7 foi descontinuado a 11 de agosto de 2025 e **não está provisionado**.
Não foi implementada uma integração substituta de web-grounding.

**Não incluído:** agentes de cliente/inventário, API router `/chat`, interface de chat frontend,
esquema de pesquisa ou scripts de ingestão, Azure Container Registry, endpoints privados,
identidades geridas, atribuições RBAC, failover automático, Front Door, scanner
da equipa vermelha, CLI de avaliação, autenticação nem CI/CD.

Uma mensagem de sucesso ARM apenas confirma o provisionamento do recurso. Não certifica
funcionalidade da aplicação, segurança, disponibilidade ou prontidão para produção.

## Pré-requisitos e custos

- Bash (Git Bash/WSL no Windows) e
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, disponível como `python3`, para a verificação prévia do ciclo de vida do modelo apenas de leitura/SKU/quota
  verificação prévia. Utiliza apenas a biblioteca padrão do Python.
- Uma subscrição com permissões para criar todos os recursos listados.
- Verifique a disponibilidade de **cada modelo/versão/SKU em cada região selecionada** e
  quota da sua subscrição. Os valores predefinidos são exemplos, não garantias.
  Consulte [disponibilidade dos modelos](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Escolha um grupo de recursos dedicado que possa eliminar após os testes.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Localizações predefinidas: principal `eastus2`, secundária `westus3`, embeddings `francecentral`;
o avaliador usa a região principal por predefinição, a menos que `graderLocation` seja fornecido.
`--no-multi-region` ignora as contas secundárias e de embeddings; não ignora a conta do
avaliador.

A Search é cobrada enquanto provisionada mesmo vazia. Réplicas mínimas de contentores,
redundância de armazenamento, pedidos/armazenamento Cosmos DB, tokens de modelo, chamadas Document Intelligence
e ingestão/armazenamento de logs podem adicionar custos. Não há **total mensal fixo ou validado**.
Estime os SKUs exatos no
[calculador de preços Azure](https://azure.microsoft.com/pricing/calculator/) e
configure um orçamento antes de desdobrar.

### Modos de desdobramento

Estas definições são tamanhos de recursos, **não certificações de produção ou SLA**:

| Modo | Unidades de capacidade de chat / mini / embedding / grader | Réplicas do router | Réplicas do frontend | Tier do Search | Armazenamento |
|---|---|---|---|---|---|
| minimal | 10 / 10 / 20 / 5 | 0–3 | 1–2 | básico, 1 réplica | Standard_LRS |
| standard | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standard, 1 réplica | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 2 réplicas | Standard_GRS |

As unidades de capacidade do modelo são específicas do modelo/SKU; não as some como uma garantia universal TPM.
O modo premium não ativa Container Apps com redundância por zona: isso requer
desenho adicional de rede. O Search básico suporta pesquisa vetorial, sujeito a
limites do serviço; não é incompatível intrinsecamente com vetores.

`GlobalStandard` o processamento não está limitado à região da conta. Se tiver
requisitos de residência dos dados, selecione um SKU regional suportado/de zona de dados e atualize
tanto a implementação como as verificações prévias correspondentes antes de as utilizar.

## 🚀 Desdobramento Rápido

Reveja `azuredeploy.json` e `azuredeploy.parameters.json` primeiro. Os comandos
abaixo **criam recursos faturáveis no Azure**; não são verificações offline.

A partir da raiz do repositório:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

O script utiliza caminhos relativos ao seu próprio diretório e verifica o início de sessão/ferramentas/argumentos,
rejeita modelos não listados como geralmente disponíveis para a respetiva região/SKU, verifica
a capacidade agregada dos modelos face à quota disponível e cria o grupo de recursos se
este não existir, valida a implementação, aprovisiona-a e
apresenta resultados não secretos. Não `jq`, preenchimento de dados, recuperação de segredos ou
é necessária ou efetuada qualquer configuração da aplicação após a implementação.

Utilize `--subscription "$SUBSCRIPTION_ID"` para selecionar uma subscrição sem alterar
as predefinições partilhadas da CLI do Azure. Para uma verificação do modelo só de leitura, execute
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
Execute as regressões offline com
`python3 -m unittest discover -s . -p "test_*.py"`.

Os valores padrão da linha de comandos do script sobrepõem correspondentes valores no
ficheiro de parâmetros. Edite o ficheiro de parâmetros para definições tais como regiões secundárias/terciárias;
use desdobramento direto via CLI se precisar de substituições arbitrárias de parâmetros:

```bash
az group create --name retail-learning-rg --location eastus2
az deployment group create \
  --resource-group retail-learning-rg \
  --name retail-learning \
  --template-file azuredeploy.json \
  --parameters azuredeploy.parameters.json \
  --parameters projectName=retail environmentName=dev \
    deploymentMode=minimal enableMultiRegion=false
```

O provisionamento pode levar 15–45 minutos ou mais, e pode falhar por quotas regionais ou
restrições do ciclo de vida do modelo. Não repita cegamente: leia primeiro a operação falhada.

## Opções de configuração

| Parâmetro | Predefinição no modelo | Significado |
|---|---|---|
| `projectName` | Obrigatório (`retail` no ficheiro de parâmetros) | 3–10 letras minúsculas/dígitos |
| `location` | Localização do grupo de recursos | Região principal (`eastus2` no ficheiro de parâmetros) |
| `secondaryLocation` | `westus3` | Região da conta do modelo Mini |
| `tertiaryLocation` | `francecentral` | Região da conta de embeddings |
| `graderLocation` | Região principal | Região da conta do avaliador independente |
| `environmentName` | `dev` | `dev`, `staging`, ou `prod`; apenas o nome, não é uma opção de reforço da segurança |
| `deploymentMode` | `standard` | SKU/seleção da capacidade |
| `enableMultiRegion` | `true` | Adicionar contas secundárias e de embeddings |
| `enableMonitoring` | `true` | Adicionar a área de trabalho do Insights e a recolha de registos do ambiente/e recolha de registos do ambiente |
| `enableSecurity` | `true` | Criar apenas um cofre vazio com RBAC ativado |

O parâmetro enganador `openAiApiVersion` foi removido: uma versão de API de plano de dados
não controla versões de recursos ARM nem versões do modelo. Pares nome/versão do modelo
estão em `variables.modelDeployments`; verifique-os junto com o SKU do desdobramento.

## Verificar o provisionamento

Use o nome do desdobramento a partir da saída do script ou `az deployment group list`.
Para desdobramento direto acima:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Esperado: estado do desdobramento `Succeeded`. Para falha, inspeccione os detalhes do erro da operação.
Apenas a saída da lista de recursos não é uma verificação fiável do estado do provisionamento.

Teste o placeholder **root**, e não um endpoint de agente inexistente:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Esperado: página hello-world HTTP 200, **não uma resposta de chat**. Erro HTTP não conta como verificação bem-sucedida.

Para testar as quatro implementações de modelos com **apenas entradas sintéticas** (sujeito a custos),
utilize o verificador de smoke sem palavra-passe. A identidade com sessão iniciada necessita de uma função de inferência
como **Cognitive Services OpenAI User**, atribuída ao âmbito das novas contas ou
do respetivo grupo dedicado. A permissão apenas do plano de gestão não concede inferência de modelos
. O modelo não atribui essa função por si.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

Execute isto a partir deste diretório de exemplo após uma **implementação multirregional** . A
início rápido de região única ignora intencionalmente o inventário e as incorporações, pelo que
não consegue passar esta verificação de quatro implementações. Defina `SUBSCRIPTION_ID` e `RG` em privado;
não faça commit dos respetivos valores nem da saída da implementação.

Esperado: conversa concluída/inventário/verificações do avaliador com utilização positiva de tokens e
dois vetores de embeddings finitos, diferentes de zero, com 1 536 dimensões. A verificação do inventário utiliza
um produto fictício e verifica o respetivo SKU. O verificador utiliza tokens Entra de curta duração
em memória, nunca obtém chaves de API, recusa redirecionamentos e não
imprime pontos de acesso, identificadores de recursos, texto do modelo ou valores de embeddings.

Os pedidos Responses definem `store: false`; tal não desativa as políticas aplicáveis da Azure
de registo do serviço ou de monitorização de abusos. A Azure recebe os pedidos de teste sintéticos
pedidos, e `GlobalStandard` o tratamento pode ocorrer fora da região da conta.
Os tokens de raciocínio contam para o limite de saída; uma resposta incompleta é uma verificação falhada, não um teste HTTP bem-sucedido.
Estes são testes de verificação rápida da implementação,
não constituem prova de que exista um agente implementado, uma integração de inventário, um pipeline de recuperação
ou comutação por falha entre regiões.

## 🔧 Pós-desdobramento: Próximos passos

Isto é um **backlog de desenvolvimento**, não um exercício finalizado:

1. Implemente agentes autenticados de cliente/inventário e o contrato do router.
2. Implemente o frontend e valide a sua configuração.
3. Crie e preencha um índice de pesquisa com uma dimensão/perfil correspondente ao seu
   modelo de embedding, e trate falhas e atualizações de documentos.
4. Crie um registo e configure identidade/permissões de pull de imagens.
5. Construa e envie imagens reais. Altere portas e sondas de ingressos do Container App para
   corresponder a essas imagens antes de testar; a porta 80 aqui pertence aos placeholders.
6. Configure segredos ou identidades geridas e funções limitadas no plano de dados. Não
   refira nomes imaginários de segredos: este modelo não cria segredos de aplicação.
7. Instrumente aplicações, configure alertas, teste falhas/recuperação, e avalie
   resultados com ground truth representativo e revisão humana.

Veja o [blueprint de arquitetura](../retail-scenario.md) para fronteiras de desenho.

## Resolução de problemas e fronteiras de segurança

- **Modelo indisponível:** atualize o modelo/a versão/o SKU e a região em conjunto. O script
  para antes de criar recursos se não for possível confirmar o ciclo de vida, o SKU ou a quota.
  A execução direta de `az deployment` contorna a verificação prévia do modelo do script.
- **Pesquisar a capacidade regional:** `InsufficientResourcesAvailable` pode ocorrer mesmo
  após a validação do ARM ser bem-sucedida. Inspecione a operação de implementação com falha; as verificações do modelo
  e da quota não reservam capacidade do Search. Utilize uma região aprovada e suportada
  ou tente novamente apenas após alterações na capacidade e remova os recursos de teste parciais.
- **Monitorização desativada:** o destino do registo do ambiente é `none`, não uma
  configuração inválida e vazia do Log Analytics.
- **Apenas marcadores de posição:** `/chat`, a avaliação do agente e a ingestão de ficheiros não existem.
- **Rede/identidade:** os pontos finais públicos e a autenticação local estão ativados.
  Ativar apenas o RBAC do Key Vault não cria atribuições de funções nem identidades.
- **Produção:** adicione autenticação, identidades com âmbito definido, gestão de segredos,
  rede privada, quando apropriado, conceção de disponibilidade e testes operacionais.
  As contas de modelo multirregião, por si só, não proporcionam failover.

## Limpeza

Não há projeto AZD aqui; `azd down` não é o comando de limpeza.
Após confirmar que o grupo contém apenas seus recursos de aprendizagem:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Esperado após a conclusão da exclusão: `false`. Recursos soft-deleted de Key Vault e Cognitive Services
podem reter nomes; a purga requer permissões apropriadas.
Verifique Gestão de Custos para cobranças de uso atrasadas.

[Reportar um problema](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->