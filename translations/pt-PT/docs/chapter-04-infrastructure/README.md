# Capítulo 4: Infraestrutura como Código e Implementação

**📚 Curso**: [AZD para principiantes](../../README.md) | **⏱Duração**: 2–3 horas de leitura; reserve tempo adicional para os exercícios de implementação | **⭐ Complexidade**: Intermédio

---

## Visão geral

Este capítulo aborda a infraestrutura como código (IaC) padrões com modelos Bicep, aprovisionamento de recursos e estratégias de implementação com o Azure Developer CLI.

> **Âmbito da revisão:** Os comandos do capítulo foram verificados em relação a `azd 1.37.2` em novembro.
> A validação separada [validação da amostra de dezembro](../../examples/VALIDATION.md) utiliza
> `azd 1.40.2` e inclui verificações selecionadas em direto no Azure, não todos os fragmentos das lições.

## Objetivos de aprendizagem

Ao concluir este capítulo, irá:
- Compreender a estrutura e a sintaxe dos modelos Bicep
- Aprovisionar recursos do Azure com `azd provision`
- Implementar aplicações com `azd deploy`
- Implementar estratégias de implementação blue-green e rolling

---

## 📚 Lições

| # | Lição | Descrição | Tempo |
|---|--------|-------------|------|
| 1 | [Aprovisionamento de recursos](provisioning.md) | Gestão de recursos do Azure com AZD | 45 min |
| 2 | [Guia de implementação](deployment-guide.md) | Estratégias de implementação de aplicações | 45 min |
| 3 | [Criar o seu próprio modelo](custom-templates.md) | Criar e publicar modelos azd reutilizáveis | 30 min |

---

## 🚀 Início rápido

A partir da raiz do repositório, utilize o exemplo Flask mantido, com o Docker em execução.
Faça primeiro a pré-visualização e, em seguida, aprovisione e implemente apenas no ambiente de aprendizagem escolhido.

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

Em alternativa, `azd up` combina o aprovisionamento e a implementação; não o execute como
um passo adicional obrigatório. Após a verificação, reveja `azd down` e confirme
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
| `azd init` | Inicializar projeto |
| `azd provision` | Criar recursos do Azure |
| `azd deploy` | Implementar o código da aplicação |
| `azd up` | aprovisionar + implementar |
| `azd down` | Rever e eliminar os recursos geridos do ambiente selecionado |

---

## 🔗 Navegação

| Direção | Capítulo |
|-----------|---------|
| **Anterior** | [Capítulo 3: Configuração](../chapter-03-configuration/README.md) |
| **Seguinte** | [Capítulo 5: Soluções multiagente](../chapter-05-multi-agent/README.md) |

---

## 📖 Recursos relacionados

- [Verificações pré-implementação](../chapter-06-pre-deployment/README.md)
- [Exemplos de Container Apps](../../examples/container-app/README.md)
- [Exemplo de aplicação de base de dados](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->