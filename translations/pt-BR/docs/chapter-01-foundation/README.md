# Capítulo 1: Fundamentos e início rápido

**📚 Curso**: [AZD para iniciantes](../../README.md) | **⏱️ Duração**: 75 a 120 minutos, incluindo a primeira implantação; os exercícios adicionais levam mais tempo | **⭐ Complexidade**: Iniciante

---

## Visão geral

Este capítulo apresenta os fundamentos do Azure Developer CLI (azd) . Você aprenderá os conceitos básicos, instalará as ferramentas e implantará seu primeiro aplicativo no Azure.

> **Escopo da revisão:** Os comandos do capítulo foram revisados com base em `azd 1.37.2` em novembro.
> A validação separada do exemplo de dezembro [validação do exemplo de dezembro](../../examples/VALIDATION.md) usa
> `azd 1.40.2` e inclui verificações selecionadas ao vivo no Azure, não todos os fragmentos das lições.

## Objetivos de aprendizagem

Ao concluir este capítulo, você será capaz de:
- Entender o que é o Azure Developer CLI e como ele difere da Azure CLI
- Instalar e configurar o AZD na sua plataforma
- Implantar seu primeiro aplicativo no Azure com `azd up`
- Limpar os recursos com `azd down`

---

## 📚 Lições

| # | Lição | Descrição | Tempo |
|---|--------|-------------|------|
| 1 | [Noções básicas do AZD](azd-basics.md) | Conceitos básicos, terminologia e estrutura do projeto | 15 min |
| 2 | [Instalação e configuração](installation.md) | Guias de instalação específicos para cada plataforma | 10 min |
| 3 | [Seu primeiro projeto](first-project.md) | Prática: implante um aplicativo Web no Azure | 20 min |
| 4 | [Use seu próprio aplicativo](bring-your-own-app.md) | Adicione o azd a um projeto existente que você já tenha | 15 min |
| 5 | [Contêineres de desenvolvimento e Codespaces](dev-containers.md) | Ambientes azd reproduzíveis com contêineres de desenvolvimento | 15 min |

---

## ✅ Comece aqui: valide sua configuração

Antes de começar, confirme que sua máquina local está pronta para o modelo do Capítulo 1:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Se o script indicar que faltam ferramentas, instale-as primeiro e depois continue com o capítulo.

---

## 🚀 Início rápido

Execute estes comandos Bash na raiz do repositório com o Docker em execução. Use o
exemplo Flask local mantido; os modelos antigos de lista de tarefas foram arquivados.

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

Resposta de saúde esperada: HTTP 200 com `"status": "healthy"`. Siga o
[guia do exemplo](../../../../examples/container-app/simple-flask-api) para verificações de CRUD.
Confirme a remoção dos recursos no Azure; não use force nem purge como padrão.

---

## ✅ Critérios de sucesso

Após concluir este capítulo, você deverá ser capaz de:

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
| **Próximo** | [Capítulo 2: Desenvolvimento com IA em primeiro lugar](../chapter-02-ai-development/README.md) |
| **Pular para** | [Capítulo 3: Configuração](../chapter-03-configuration/README.md) |

---

## 📖 Recursos relacionados

- [Folha de consulta rápida de comandos](../../resources/cheat-sheet.md)
- [Perguntas frequentes](../../resources/faq.md)
- [Glossário](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->