# Estrutura de Infraestrutura Multi-Agente para Varejo

**Exemplo avançado de arquitetura — não é uma aplicação multi-agente funcional.**

[Página inicial do curso](../../README.md) ·
[Capítulo 5](../../docs/chapter-05-multi-agent/README.md) ·
[Planta da arquitetura](../retail-scenario.md)

## O que isto implementa

Este diretório contém um template ARM, parâmetros e um script de implantação em Bash.
Não há **`azure.yaml` ou código-fonte de aplicação de varejo**.

| Recurso | Estado real após o provisionamento |
|---|---|
| Conta principal do Azure OpenAI | `chat` implantação usando `gpt-6.1-sol` versão `2026-09-29`, `GlobalStandard` |
| Conta secundária do OpenAI (opcional) | `inventory` implantação, modelo `gpt-5.4-mini` versão `2026-03-17`, `GlobalStandard` |
| Conta de embeddings (opcional) | `embedding` implantação, `text-embedding-3-small` versão `1`, `GlobalStandard`; sem pipeline de indexação |
| Conta do OpenAI para avaliação | `grader` implantação, modelo `gpt-6.1-sol` versão `2026-09-29`, `GlobalStandard`; sem avaliador |
| AI Search | Serviço vazio; sem índice ou documentos |
| Armazenamento | Vazio `documents` e `uploads` contêineres de blobs |
| Cosmos DB | Conta sem servidor, `chathistory` banco de dados, `conversations` contêiner particionado por `/userId`, TTL de item de 30 dias |
| Container Apps | O roteador e o frontend são executados `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` na porta 80 |
| Key Vault (opcional) | Cofre vazio com RBAC habilitado; **sem segredos ou atribuições de função** |
| Application Insights / Log Analytics (opcional) | Coleta de logs de recursos e do ambiente; sem instrumentação personalizada do aplicativo, alertas ou painéis |
| Document Intelligence | Conta S0; sem fluxo de processamento de documentos |

O Legacy Bing Search v7 foi descontinuado em 11 de agosto de 2025 e **não está provisionado**.
Nenhuma integração substituta de web-grounding está implementada.

**Não incluído:** agentes de cliente/inventário, API do roteador `/chat`, interface de chat frontend,
esquema de busca ou scripts de ingestão, Azure Container Registry, endpoints privados,
identidades gerenciadas, atribuições de RBAC, failover automático, Front Door, scanner para equipe red-team,
CLI de avaliação, autenticação ou CI/CD.

Uma mensagem de sucesso do ARM confirma apenas o provisionamento dos recursos. Ela não certifica
a funcionalidade, segurança, disponibilidade ou prontidão para produção da aplicação.

## Pré-requisitos e custos

- Bash (Git Bash/WSL no Windows) e
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, disponível como `python3`, para análise do ciclo de vida do modelo em modo somente leitura, com/SKU/e cota
  em uma verificação prévia. Ele usa apenas a biblioteca padrão do Python.
- Uma assinatura com permissões para criar todos os recursos listados.
- Verifique a disponibilidade de **cada modelo/versão/SKU em cada região selecionada** e
  a cota da sua assinatura. Os valores padrão são exemplos, não garantias.
  Consulte [a disponibilidade dos modelos](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Escolha um grupo de recursos dedicado que você possa excluir após os testes.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Locais padrão: principal `eastus2`, secundário `westus3`, embeddings `francecentral`;
o avaliador usa por padrão a região principal, a menos que `graderLocation` seja fornecido.
`--no-multi-region` ignora as contas secundárias e de embeddings; não ignora a
conta do avaliador.

O Search é cobrado enquanto provisionado mesmo quando vazio. Réplicas mínimas do Container,
redundância de armazenamento, requisições/armazenamento do Cosmos DB, tokens de modelo, chamadas do Document Intelligence
e ingestão/armazenamento de logs podem gerar cobranças adicionais. Não existe **um total mensal fixo ou previamente validado**.
Estime as SKUs exatas no
[calculador de preços do Azure](https://azure.microsoft.com/pricing/calculator/) e
configure um orçamento antes de implantar.

### Modos de implantação

Estas configurações são tamanhos de recurso, **não certificações de produção ou SLA**:

| Modo | Unidades de capacidade para chat / mini / embedding / avaliador | Réplicas de roteador | Réplicas do frontend | Nível do Search | Armazenamento |
|---|---|---|---|---|---|
| mínimo | 10 / 10 / 20 / 5 | 0–3 | 1–2 | básico, 1 réplica | Standard_LRS |
| padrão | 20 / 15 / 30 / 15 | 1–3 | 1–2 | padrão, 1 réplica | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 2 réplicas | Standard_GRS |

Unidades de capacidade do modelo são específicas para modelo/SKU; não as some como uma garantia universal TPM.
O premium não habilita Container Apps com redundância de zona: isso requer
um design adicional de rede. O Search básico suporta busca vetorial, sujeito aos
limites do serviço; não é incompatível inerentemente com vetores.

`GlobalStandard` o processamento não está restrito à região da conta. Se você tiver
requisitos de residência de dados, selecione um SKU regional com suporte para/zona de dados e atualize
tanto a implantação quanto as verificações prévias correspondentes antes de usá-los.

## 🚀 Implantação rápida

Revise `azuredeploy.json` e `azuredeploy.parameters.json` primeiro. Os comandos
abaixo **criam recursos Azure faturáveis**; não são verificações offline.

A partir da raiz do repositório:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

O script usa caminhos relativos ao próprio diretório, verifica o login/ferramentas/argumentos,
rejeita modelos que não estejam listados como geralmente disponíveis para a região/SKU, verifica
a capacidade agregada dos modelos em relação à cota disponível, cria o grupo de recursos se
estiver ausente, valida a implantação, provisiona e
exibe saídas não secretas. Nenhum `jq`, preenchimento de dados, recuperação de segredos ou
configuração do aplicativo pós-implantação é necessária ou realizada.

Use `--subscription "$SUBSCRIPTION_ID"` para direcionar uma assinatura sem alterar
os padrões compartilhados da CLI do Azure. Para uma verificação somente leitura do modelo, execute
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
Execute suas regressões offline com
`python3 -m unittest discover -s . -p "test_*.py"`.

Os valores padrão do script para linha de comando substituem os correspondentes no
arquivo de parâmetros. Edite o arquivo de parâmetros para configurações como regiões secundária/terciária;
use implantação direta no CLI se precisar de substituições arbitrárias de parâmetros:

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

O provisionamento pode levar de 15 a 45 minutos ou mais, e pode falhar por cotas regionais ou
restrições do ciclo de vida do modelo. Não tente novamente cegamente: leia a operação falhada primeiro.

## Opções de configuração

| Parâmetro | Padrão no modelo | Significado |
|---|---|---|
| `projectName` | Obrigatório (`retail` no arquivo de parâmetros) | 3–10 letras minúsculas/dígitos |
| `location` | Localização do grupo de recursos | Região primária (`eastus2` no arquivo de parâmetros) |
| `secondaryLocation` | `westus3` | Região da conta do modelo Mini |
| `tertiaryLocation` | `francecentral` | Região da conta de embeddings |
| `graderLocation` | Região primária | Região da conta do avaliador independente |
| `environmentName` | `dev` | `dev`, `staging`, ou `prod`; apenas o nome, não é uma opção de reforço de segurança |
| `deploymentMode` | `standard` | SKU/seleção de capacidade |
| `enableMultiRegion` | `true` | Adicionar contas secundárias e de embeddings |
| `enableMonitoring` | `true` | Adicionar o workspace do Insights/e a coleta de logs do ambiente |
| `enableSecurity` | `true` | Criar apenas um cofre vazio com RBAC habilitado |

O parâmetro enganoso `openAiApiVersion` foi removido: uma versão da API do plano de dados
não controla versões dos recursos ARM ou versões de modelos. Pares nome/versão do modelo
estão em `variables.modelDeployments`; confira-os juntamente com a SKU de implantação.

## Verificar provisionamento

Use o nome da implantação do output do script ou `az deployment group list`.
Para implantação direta acima:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Esperado: estado da implantação `Succeeded`. Em caso de falha, inspecione detalhes do erro da operação.
O output da lista de recursos sozinho não é uma verificação confiável do estado do provisionamento.

Teste o placeholder **root**, não um endpoint de agente inexistente:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Esperado: página HTTP 200 hello-world, **não uma resposta de chat**. Um erro HTTP
não conta como verificação bem-sucedida.

Para testar todas as quatro implantações de modelo com **somente entradas sintéticas** (sujeitas a cobrança),
use o verificador de teste rápido sem senha. A identidade conectada precisa de uma função de inferência
como **Cognitive Services OpenAI User**, com escopo nas novas contas ou
no grupo dedicado correspondente. A permissão apenas no plano de gerenciamento não concede
inferência do modelo. O modelo não atribui essa função a você.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

Execute isto a partir deste diretório de exemplo após uma **multirregional** implantação. A
início rápido de região única ignora intencionalmente o inventário e os embeddings, portanto ele
não pode passar nesta verificação de quatro implantações. Defina `SUBSCRIPTION_ID` e `RG` de forma privada;
não faça commit dos valores nem da saída da implantação.

Esperado: chat concluído/inventário/verificações do avaliador com uso positivo de tokens e
dois vetores de embedding finitos e não nulos, com 1.536 dimensões. A verificação de inventário usa
um produto fictício e verifica seu SKU. O verificador usa tokens Entra de curta duração
na memória, nunca recupera chaves de API, recusa redirecionamentos e não
imprime endpoints, identificadores de recursos, texto do modelo ou valores de embedding.

As solicitações do Responses definem `store: false`; isso não desativa as políticas aplicáveis do Azure de
registro de serviço ou monitoramento de abuso. O Azure recebe as solicitações de teste sintéticas
e `GlobalStandard` o processamento pode ocorrer fora da região da conta.
Os tokens de raciocínio contam para o limite de saída; uma resposta incompleta é uma verificação malsucedida, não um teste bem-sucedido limitado apenas a HTTP.
São testes smoke de implantação,
não evidências de um agente implementado, de integração com inventário, de um pipeline de recuperação
ou de failover entre regiões.

## 🔧 Pós-Implantação: Próximos Passos

Isto é um **backlog de desenvolvimento**, não um exercício concluído:

1. Implemente agentes autenticados de cliente/inventário e o contrato do roteador.
2. Implemente o frontend e valide sua configuração.
3. Crie e popule um índice de busca com uma dimensão/perfil que corresponda ao seu
   modelo de embedding, e trate falhas e atualizações de documentos.
4. Crie um registro e configure identidade/permissões para pull de imagem.
5. Construa e envie imagens reais. Altere as portas e sondas de entrada do Container App para
   corresponder às dessas imagens antes de testar; a porta 80 aqui pertence aos placeholders.
6. Configure segredos ou identidades gerenciadas e funções específicas do plano de dados. Não
   faça referência a nomes de segredos imaginários: este template não cria segredos de aplicação.
7. Instrumente aplicações, configure alertas, teste falhas/recuperações e avalie
   os resultados com dados representativos e revisão humana.

Veja a [planta da arquitetura](../retail-scenario.md) para delimitadores de design.

## Resolução de problemas e limites de segurança

- **Modelo indisponível:** atualize o modelo/a versão/e o SKU e a região em conjunto. O script
  interrompe antes da criação de recursos se não for possível confirmar o ciclo de vida, o SKU ou a quota.
  Comandos `az deployment` diretos ignoram a verificação prévia do modelo feita pelo script.
- **Capacidade regional do Search:** `InsufficientResourcesAvailable` pode ocorrer mesmo
  após a validação do ARM ser bem-sucedida. Inspecione a operação de implantação com falha; as verificações de
  quota do modelo não reservam capacidade do Search. Use uma região aprovada e compatível
  ou tente novamente somente após mudanças na capacidade e remova os recursos de teste parciais.
- **Monitoramento desabilitado:** o destino de log do ambiente é `none`, e não uma
  configuração inválida e vazia do Log Analytics.
- **Apenas placeholders:** `/chat`, avaliação de agentes e ingestão de arquivos não existem.
- **Rede/identidade:** endpoints públicos e autenticação local estão habilitados.
  Apenas habilitar o RBAC do Key Vault não cria atribuições de função nem identidades.
- **Produção:** adicione autenticação, identidades com escopo definido, gerenciamento de segredos,
  rede privada quando apropriado, projeto de disponibilidade e testes operacionais.
  Contas de modelo multirregionais, por si só, não oferecem failover.

## Limpeza

Não há projeto AZD aqui; `azd down` não é o comando de limpeza.
Depois de verificar que o grupo contém apenas seus recursos de aprendizado:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Esperado após a exclusão terminar: `false`. Recursos do Key Vault e Cognitive Services deletados suavemente podem
manter nomes; a limpeza completa requer permissões adequadas.
Verifique o Gerenciamento de Custos para cobranças retardadas de uso.

[Reportar um problema](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->