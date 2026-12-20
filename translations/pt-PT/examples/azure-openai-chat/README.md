# Chat do Azure OpenAI sem palavra-passe

Este exemplo intermédio cria uma **conta, projeto,
e implementação de modelo dedicados do Microsoft Foundry**, e, em seguida, executa uma CLI de chat em Python na sua máquina. Utiliza
o início de sessão do Microsoft Entra e a OpenAI **v1 Responses API**. Não é necessária nenhuma chave de API, palavra-passe,
segredo do Key Vault nem uma aplicação de chat alojada.

A predefinição é `gpt-6.1-sol`, versão `2026-09-29`, `GlobalStandard`, capacidade 10.
O catálogo de modelos do Azure indicou esta versão como `GenerallyAvailable` na região East US 2
em 10 de dezembro de 2026. A disponibilidade e as quotas dependem da sua subscrição. Consulte
o catálogo atual e [as orientações sobre o ciclo de vida do modelo](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
antes da implementação; não selecione versões preteridas ou retiradas.

## O que vai aprender

- Aprovisione um projeto e modelo Foundry isolados com azd/Bicep.
- Conceda à identidade com sessão iniciada `Cognitive Services OpenAI User` acesso.
- Utilize a atualização automática de tokens sem guardar credenciais na aplicação.
- Mantenha o histórico da conversa localmente e interprete a utilização sem inventar custos.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Pré-requisitos

Utilize a versão estável atual [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(versão verificada: **1.40.2**), Azure CLI e Python **3.11+**. A conta que executa a
implementação tem de ter autorização para criar recursos do Foundry, implementações de modelos e
atribuições de funções. A inferência utiliza a identidade com sessão iniciada, não apenas as permissões de gestão de recursos
.

```bash
azd auth login
az login
azd version
az version
```

Selecione a subscrição pretendida para cada ferramenta. Não copie tokens nem informações da conta
para o código-fonte, capturas de ecrã, relatórios de problemas ou descrições de PR.

## Aprovisionar e executar

A partir da raiz do repositório, inicialize o ambiente do exemplo:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

Reveja as alterações aos recursos e às atribuições de funções antes de aceitar. Não existem
serviços de aplicações em `azure.yaml`; `azd provision` cria a infraestrutura.
O projeto tem o nome `chat-learning` na conta recém-criada.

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

Esperado: aparecem o nome do modelo e o limite de tokens, seguidos de `You:`. Peça uma
saudação breve. Uma resposta bem-sucedida inclui texto e uma contagem de tokens diferente de zero.
O SDK utiliza `DefaultAzureCredential` e atualiza automaticamente os tokens.
A autenticação com chave local está desativada na conta.

Comandos: `stats`, `clear`, e `quit`/`exit`. `clear` remove o histórico da conversa
mas preserva os totais de utilização da sessão. Os pedidos definem `store=False`; a aplicação
mantém o seu histórico apenas na memória. Isto não garante a ausência total de registos ou retenção do lado do serviço
de registos ou retenção: consulte as políticas de tratamento de dados do seu serviço.

## Configuração e custos

| Variável de execução | Significado |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Ponto de extremidade de recurso HTTPS obrigatório, sem caminho de API |
| `AZURE_OPENAI_MODEL` | Nome da implementação; predefinição `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Orçamento de saída, incluindo o raciocínio; predefinição 4096, intervalo 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | Taxa opcional em USD por 1 000 tokens de entrada |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | Taxa opcional em USD por 1 000 tokens de saída |

Defina **ambos** os preços ou nenhum deles. Sem eles, a CLI indica `not configured`,
não uma estimativa enganadora de zero dólares. As tarifas nunca são inferidas a partir do nome de uma implementação
da implementação. As estimativas configuradas não têm em conta descontos por entradas em cache, SKU/região
diferenças, tentativas repetidas ou impostos; confirme [os preços atuais](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

Para selecionar outro modelo atual, altere `openAIModelName`, `openAIModelVersion`,
e `openAICapacity` em `infra/main.bicep`, verifique o ciclo de vida do catálogo/SKU/quota e
aprovisione novamente. Uma variável de modelo de runtime apenas seleciona uma implementação existente.
O exemplo omite deliberadamente a temperatura, que não é suportada por todos os
modelos de raciocínio. Utiliza `max_output_tokens` em vez do modelo legado `max_tokens`.

## Verificar e resolver problemas

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Estes são testes de regressão simulados, não uma prova de inferência na nuvem. Verifique a inferência em direto
executando a CLI após o aprovisionamento. Teste o contexto pedindo-lhe que se lembre
`cedar`, e depois perguntando-lhe que palavra forneceu. A formulação exata do modelo varia.

- **403:** verifique o tenant autenticado e `Cognitive Services OpenAI User` a função;
  as novas atribuições de funções podem demorar vários minutos a propagar-se.
- **404:** verifique o endpoint, o nome da implementação, o estado do modelo e o ambiente selecionado.
- **429:** aguarde e verifique a quota regional. As tentativas falhadas não são incluídas no histórico local.
- **Resposta incompleta:** aumente o orçamento de tokens de saída ou inspecione os filtros de conteúdo.
- **Conversa longa:** utilize `clear`; o exemplo não reduz o contexto.

Os endpoints públicos estão ativados para fins de aprendizagem. Adicione autenticação da aplicação e medidas ao nível da rede,
controlos, avaliação, monitorização e persistência antes de criar um serviço alojado.
Este projeto não implementa agentes, failover automático nem reforço para produção.

## Limpeza

A partir deste diretório de exemplo, reveja os recursos exatos antes de confirmar:

```bash
azd down
```

**Migração:** as revisões anteriores criavam uma conta OpenAI baseada numa chave de API e Key
Vault. Esta revisão cria uma conta diferente, sem palavra-passe/topologia do projeto.
Utilize um **novo ambiente**, e depois reveja separadamente e remova qualquer ambiente antigo;
uma reimplementação incremental não elimina automaticamente o cofre antigo/segredos.

[API v1 e autenticação](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [Índice de exemplos](../README.md) · [Página inicial do curso](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->