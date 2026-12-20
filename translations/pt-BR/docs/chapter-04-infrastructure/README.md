# Capítulo 4: Infraestrutura como Código e implantação

**📚 Curso**: [AZD para iniciantes](../../README.md) | **⏱️ Duração**: 2 a 3 horas de leitura; reserve tempo adicional para os exercícios de implantação | **⭐ Complexidade**: Intermediário

---

## Visão geral

Este capítulo aborda padrões de Infraestrutura como Código (IaC) com modelos Bicep, provisionamento de recursos e estratégias de implantação usando o Azure Developer CLI.

> **Escopo da revisão:** Os comandos do capítulo foram revisados com base em `azd 1.37.2` em novembro.
> A validação separada das amostras de [dezembro](../../examples/VALIDATION.md) usa
> `azd 1.40.2` e inclui verificações selecionadas no Azure em tempo real, não todos os fragmentos das lições.

## Objetivos de aprendizagem

Ao concluir este capítulo, você vai:
- Entender a estrutura e a sintaxe dos modelos Bicep
- Provisionar recursos do Azure com `azd provision`
- Implantar aplicativos com `azd deploy`
- Implementar estratégias de implantação blue-green e rolling

---

## 📚 Lições

| # | Lição | Descrição | Tempo |
|---|--------|-------------|------|
| 1 | [Provisionamento de recursos](provisioning.md) | Gerenciamento de recursos do Azure com AZD | 45 min |
| 2 | [Guia de implantação](deployment-guide.md) | Estratégias de implantação de aplicativos | 45 min |
| 3 | [Criar seu próprio modelo](custom-templates.md) | Criar e publicar modelos azd reutilizáveis | 30 min |

---

## 🚀 Início rápido

Na raiz do repositório, use o exemplo Flask mantido com o Docker em execução.
Faça primeiro uma prévia e, em seguida, provisione e implante somente no ambiente de aprendizado escolhido.

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new infrastructure-practice

# Preview what will be created
azd provision --preview

# Provision infrastructure only
azd provision

# Deploy code only
azd deploy

# Verify the application, not just provisioning
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Como alternativa, `azd up` combina o provisionamento e a implantação; não o execute como
uma etapa obrigatória adicional. Após a verificação, revise `azd down` e confirme
a remoção dos recursos do ambiente selecionado.

---

## 📁 Estrutura do projeto AZD

```
my-project/
├── azure.yaml            # ← Project definition
├── infra/                # ← Infrastructure as Code
│   ├── main.bicep        # Entry point
│   ├── main.parameters.json
│   └── modules/          # Reusable components
│       ├── web.bicep
│       └── database.bicep
└── src/                  # Application code
    └── api/
```

---

## 🔧 Comandos essenciais

| Comando | Descrição |
|---------|-------------|
| `azd init` | Inicializar o projeto |
| `azd provision` | Criar recursos do Azure |
| `azd deploy` | Implantar o código do aplicativo |
| `azd up` | provisionar + implantar |
| `azd down` | Revisar e excluir os recursos gerenciados do ambiente selecionado |

---

## 🔗 Navegação

| Direção | Capítulo |
|-----------|---------|
| **Anterior** | [Capítulo 3: Configuração](../chapter-03-configuration/README.md) |
| **Próximo** | [Capítulo 5: Soluções multiagente](../chapter-05-multi-agent/README.md) |

---

## 📖 Recursos relacionados

- [Verificações pré-implantação](../chapter-06-pre-deployment/README.md)
- [Exemplos de Container Apps](../../examples/container-app/README.md)
- [Exemplo de aplicativo de banco de dados](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->