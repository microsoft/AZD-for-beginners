# Capítulo 1: Fundamentos e início rápido

**📚 Curso**: [AZD para principiantes](../../README.md) | **⏱️ Duração**: 75–120 minutos, incluindo a primeira implementação; os exercícios adicionais demoram mais | **⭐ Complexidade**: Iniciante

---

## Descrição geral

Este capítulo apresenta os fundamentos do Azure Developer CLI (azd) . Irá aprender os conceitos fundamentais, instalar as ferramentas e implementar a sua primeira aplicação no Azure.

> **Âmbito da revisão:** Os comandos do capítulo foram revistos com base em `azd 1.37.2` em novembro.
> A validação separada [da validação dos exemplos de dezembro](../../examples/VALIDATION.md) utiliza
> `azd 1.40.2` e inclui verificações selecionadas em direto no Azure, não todos os fragmentos das lições.

## Objetivos de aprendizagem

Ao concluir este capítulo, irá conseguir:
- Compreender o que é o Azure Developer CLI e em que difere da CLI do Azure
- Instalar e configurar o AZD na sua plataforma
- Implementar a sua primeira aplicação no Azure com `azd up`
- Limpar os recursos com `azd down`

---

## 📚 Lições

| # | Lição | Descrição | Tempo |
|---|--------|-------------|------|
| 1 | [Noções básicas do AZD](azd-basics.md) | Conceitos fundamentais, terminologia e estrutura do projeto | 15 min |
| 2 | [Instalação e configuração](installation.md) | Guias de instalação específicos para cada plataforma | 10 min |
| 3 | [O seu primeiro projeto](first-project.md) | Exercício prático: implementar uma aplicação Web no Azure | 20 min |
| 4 | [Traga a sua própria aplicação](bring-your-own-app.md) | Adicione o azd a um projeto existente que já tenha | 15 min |
| 5 | [Contentores de desenvolvimento e Codespaces](dev-containers.md) | Ambientes azd reproduzíveis com contentores de desenvolvimento | 15 min |

---

## ✅ Comece aqui: valide a configuração

Antes de começar, confirme que o seu computador está pronto para o modelo do capítulo 1:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Se o script indicar que faltam ferramentas, instale-as primeiro e, em seguida, continue o capítulo.

---

## 🚀 Início rápido

Execute estes comandos Bash a partir da raiz do repositório, com o Docker em execução. Utilize o
exemplo Flask local mantido; os modelos todo mais antigos estão arquivados.

```bash
# Check installation
azd version

# Authenticate for AZD
# Optional: az login if you plan to run Azure CLI commands directly
azd auth login

# Review and deploy the local sample
cd examples/container-app/simple-flask-api
azd up

# Verify before cleanup
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"

# Review the selected environment before confirming removal
azd down
```

Resposta de saúde esperada: HTTP 200 com `"status": "healthy"`. Consulte o
[guia do exemplo](../../../../examples/container-app/simple-flask-api) para verificar as operações CRUD.
Confirme a remoção dos recursos no Azure; não utilize force nem purge como opções predefinidas.

---

## ✅ Critérios de sucesso

Depois de concluir este capítulo, deverá conseguir:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 Navegação

| Direção | Capítulo |
|-----------|---------|
| **Seguinte** | [Capítulo 2: Desenvolvimento com IA em primeiro lugar](../chapter-02-ai-development/README.md) |
| **Saltar para** | [Capítulo 3: Configuração](../chapter-03-configuration/README.md) |

---

## 📖 Recursos relacionados

- [Folha de consulta rápida de comandos](../../resources/cheat-sheet.md)
- [Perguntas frequentes](../../resources/faq.md)
- [Glossário](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->