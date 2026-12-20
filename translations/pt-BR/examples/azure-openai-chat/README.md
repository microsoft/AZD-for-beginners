# Chat do Azure OpenAI sem senha

Este exemplo intermediário cria uma **conta dedicada do Microsoft Foundry, um projeto,
e uma implantação de modelo**, e então executa uma CLI de chat em Python na sua máquina. Ela usa
a autenticação do Microsoft Entra e a **API Responses v1 da OpenAI**. Não é necessário usar chave de API, senha,
segredo do Key Vault ou aplicativo de chat hospedado.

O padrão é `gpt-6.1-sol`, versão `2026-09-29`, `GlobalStandard`, capacidade 10.
O catálogo de modelos do Azure reportou esta versão como `GenerallyAvailable` no Leste dos EUA 2
em 10 de dezembro de 2026. A disponibilidade e as cotas dependem da sua assinatura. Verifique
o catálogo atual e [as orientações sobre o ciclo de vida do modelo](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
antes da implantação; não selecione versões obsoletas ou desativadas.

## O que você vai aprender

- Provisione um projeto e um modelo isolados do Foundry com azd/Bicep.
- Conceda à identidade conectada `Cognitive Services OpenAI User` acesso.
- Use a atualização automática de tokens sem salvar credenciais no aplicativo.
- Mantenha o histórico da conversa localmente e interprete o uso sem inventar custos.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Pré-requisitos

Use a versão estável atual do [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(versão verificada: **1.40.2**), Azure CLI e Python **3.11+**. A conta que executa
a implantação precisa ter permissão para criar recursos do Foundry, implantações de modelos e
atribuições de função. A inferência usa a identidade autenticada, não as permissões de gerenciamento de recursos
isoladamente.

```bash
azd auth login
az login
azd version
az version
```

Selecione a assinatura pretendida para cada ferramenta. Não copie tokens nem dados da conta
para o código-fonte, capturas de tela, relatórios de problemas ou descrições de PR.

## Provisionar e executar

Na raiz do repositório, inicialize o ambiente do exemplo:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

Revise as alterações de recursos e atribuições de função antes de aceitar. Não há
serviços de aplicativo em `azure.yaml`; `azd provision` cria a infraestrutura.
O projeto se chama `chat-learning` na conta recém-criada.

**Bash:**

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

**PowerShell:**

```powershell
$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT
$env:AZURE_OPENAI_MODEL = azd env get-value AZURE_OPENAI_MODEL
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r src\requirements.txt
python src\chat.py
```

Esperado: o nome do modelo e o limite de tokens aparecem, seguidos de `You:`. Peça um
cumprimento curto. Uma resposta bem-sucedida inclui texto e uma contagem de tokens diferente de zero.
O SDK usa `DefaultAzureCredential` e atualiza os tokens automaticamente.
A autenticação com chave local está desativada na conta.

Comandos: `stats`, `clear`, e `quit`/`exit`. `clear` remove o histórico da conversa
mas preserva os totais de uso da sessão. As solicitações definem `store=False`; o aplicativo
mantém seu histórico apenas na memória. Isso não garante que não haja, do lado do serviço,
registros ou retenção: consulte as políticas de tratamento de dados do seu serviço.

## Configuração e custos

| Variável de runtime | Significado |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Endpoint de recurso HTTPS obrigatório, sem um caminho de API |
| `AZURE_OPENAI_MODEL` | Nome da implantação; padrão `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Orçamento de saída incluindo raciocínio; padrão 4096, intervalo de 1 a 32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | Taxa opcional em USD por 1.000 tokens de entrada |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | Taxa opcional em USD por 1.000 tokens de saída |

Defina **ambos os** preços ou nenhum deles. Sem eles, a CLI informa `not configured`,
não uma estimativa enganosa de zero dólares. As tarifas nunca são inferidas do nome de uma implantação
. As estimativas configuradas não levam em conta descontos por entrada em cache, SKU/região
diferenças, novas tentativas ou impostos; verifique [os preços atuais](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

Para selecionar outro modelo atual, altere `openAIModelName`, `openAIModelVersion`,
e `openAICapacity` em `infra/main.bicep`, verifique o ciclo de vida do catálogo/SKU/cota, e
reprovisione. Uma variável de modelo em tempo de execução apenas seleciona uma implantação existente.
O exemplo omite intencionalmente a temperatura, que não é compatível com todos os
modelos de raciocínio. Ele usa `max_output_tokens` em vez do legado `max_tokens`.

## Verificar e solucionar problemas

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Estes são testes de regressão simulados, não uma comprovação de inferência na nuvem. Verifique a inferência em tempo real
executando a CLI após o provisionamento. Teste o contexto pedindo que ela se lembre
`cedar`, depois pergunte qual palavra você forneceu. A formulação exata do modelo varia.

- **403:** verifique o locatário autenticado e `Cognitive Services OpenAI User` a função;
  novas atribuições de função podem levar vários minutos para serem propagadas.
- **404:** verifique o endpoint, o nome da implantação, o status do modelo e o ambiente selecionado.
- **429:** aguarde e verifique a cota regional. Interações com falha não entram no histórico local.
- **Resposta incompleta:** aumente o limite de tokens de saída ou inspecione os filtros de conteúdo.
- **Conversa longa:** use `clear`; o exemplo não trunca o contexto.

Os endpoints públicos estão habilitados para fins de aprendizado. Adicione autenticação da aplicação e controles de rede
avaliação, monitoramento e persistência antes de criar um serviço hospedado.
Este projeto não implanta agentes, failover automático nem reforço de segurança para produção.

## Limpeza

Neste diretório de amostra, revise os recursos exatos antes de confirmar:

```bash
azd down
```

**Migração:** revisões anteriores criavam uma conta OpenAI baseada em chave de API e um Key
Vault. Esta revisão cria uma topologia diferente, sem senha, de conta/projeto.
Use um **novo ambiente**, e depois examine e remova separadamente qualquer ambiente antigo;
uma reimplantação incremental não exclui automaticamente o cofre antigo/segredos.

[API v1 e autenticação](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [Índice de exemplos](../README.md) · [Página inicial do curso](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->