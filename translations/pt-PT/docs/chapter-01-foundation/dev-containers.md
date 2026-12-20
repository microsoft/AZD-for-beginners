# Dev Containers e GitHub Codespaces para azd

**Navegação do capítulo:**
- **📚 Página inicial do curso**: [AZD para principiantes](../../README.md)
- **📖 Capítulo atual**: Capítulo 1 - Fundamentos e início rápido
- **⬅️ Anterior**: [Traga a sua própria aplicação](bring-your-own-app.md)
- **🚀 Capítulo seguinte**: [Capítulo 2: Desenvolvimento com IA em primeiro lugar](../chapter-02-ai-development/README.md)

> Alvo da revisão de comandos e configuração: `azd 1.37.2` (novembro de 2026). Não foram executadas compilações de contentores nem implementações no Azure como parte desta revisão.

## Introdução

Instalar o azd, o runtime da linguagem adequado, o Docker e a CLI do Azure em cada máquina é uma tarefa trabalhosa — e é a principal razão pela qual um tutorial que «funciona na minha máquina» falha para outra pessoa. Um **contentor de desenvolvimento** resolve este problema ao descrever toda a cadeia de ferramentas num ficheiro. Qualquer pessoa que abra o projeto no VS Code ou no GitHub Codespaces obtém exatamente o mesmo ambiente, com o azd já instalado. Esta lição mostra como adicionar um.

## Objetivos de aprendizagem

No final desta lição, irá:
- Compreender o que é um contentor de desenvolvimento e por que razão é útil com o azd
- Adicionar um ficheiro mínimo `.devcontainer/devcontainer.json` a um projeto
- Incluir o azd, a CLI do Azure e o Docker através das funcionalidades do Dev Container *funcionalidades*
- Abrir o projeto no GitHub Codespaces ou no VS Code

## Resultados de aprendizagem

Depois de concluir esta lição, será capaz de:
- Criar um `devcontainer.json` para um projeto azd
- Adicionar o azd e as ferramentas do Azure sem instalações manuais
- Executar `azd up` a partir de um contentor ou Codespace

---

## O que é um contentor de desenvolvimento?

Um contentor de desenvolvimento é um ambiente de desenvolvimento baseado em Docker, definido por um `.devcontainer/devcontainer.json` ficheiro no seu repositório. Quando abre o projeto:

- **O VS Code** (com a extensão Dev Containers) cria o contentor e liga-se a ele.
- **O GitHub Codespaces** cria o mesmo contentor na nuvem e disponibiliza um editor no browser.

Em ambos os casos, todos os colaboradores têm ferramentas idênticas — sem ter de resolver problemas com perguntas como «instalou o azd?».

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## Passo 1: Criar o ficheiro devcontainer

Crie `.devcontainer/devcontainer.json` na raiz do seu projeto:

```json
{
  "name": "azd-project",
  "image": "mcr.microsoft.com/devcontainers/base:bookworm",
  "features": {
    "ghcr.io/devcontainers/features/azure-cli:1": {},
    "ghcr.io/azure/azure-dev/azd:0": { "version": "1.40.2" },
    "ghcr.io/devcontainers/features/docker-in-docker:2": {},
    "ghcr.io/devcontainers/features/node:1": {}
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-azuretools.azure-dev",
        "ms-azuretools.vscode-bicep"
      ]
    }
  },
  "forwardPorts": [3000],
  "postCreateCommand": "azd version"
}
```

O que faz cada parte:

| Chave | Finalidade |
|-----|---------|
| `image` | O sistema operativo base do contentor |
| `features` | Instaladores pré-criados — neste caso: CLI do Azure, **azd**, Docker e Node.js |
| `customizations.vscode.extensions` | Instala automaticamente as extensões do VS Code para azd e Bicep |
| `forwardPorts` | Expõe a porta da sua aplicação ao browser |
| `postCreateCommand` | É executado uma vez, depois de o contentor ser criado (neste caso, uma verificação básica) |

> A versão da funcionalidade (`azd:0`) e a versão da CLI instalada são diferentes. Defina a opção da funcionalidade `version` como `"1.40.2"` para fixar a versão da CLI; não utilize uma versão da CLI como etiqueta da funcionalidade. Esta versão fixada foi atualizada em 10 de dezembro de 2026; a revisão de novembro acima continua a ser histórica.

O repositório do curso utiliza a imagem de desenvolvimento publicada Python 3.15/para Debian Bookworm. e Node.js 26 LTS. As imagens da aplicação foram testadas separadamente;
e Node.js 26 LTS. As imagens da aplicação foram testadas separadamente;
isto não certifica uma compilação completa do Codespaces ou das funcionalidades do Dev Containers.

---

## Passo 2: Adaptar a funcionalidade à linguagem da sua aplicação

Substitua a `node` funcionalidade pela que a sua aplicação utiliza:

```jsonc
// Python project
"ghcr.io/devcontainers/features/python:1": {},

// .NET project
"ghcr.io/devcontainers/features/dotnet:2": {},

// Java project
"ghcr.io/devcontainers/features/java:1": {},

// Go project
"ghcr.io/devcontainers/features/go:1": {}
```

Mantenha `docker-in-docker` ao criar imagens localmente. Uma compilação ACR remota configurada (`docker.remoteBuild: true`) é uma alternativa; só o tipo de anfitrião nem sempre exige Docker local.

---

## Passo 3: Abrir o projeto

**No VS Code:**
1. Instale a extensão **Dev Containers** .
2. Abra a pasta do projeto.
3. Clique em **Reabrir no contentor** quando lhe for pedido (ou execute *Dev Containers: Reabrir no contentor*).

**No GitHub Codespaces:**
1. Envie o repositório para o GitHub.
2. Clique em **Code → Codespaces → Create codespace on main**.
3. Aguarde que o contentor seja criado — o azd estará pronto no terminal.

Se o comando pós-criação do repositório não conseguir transferir pacotes Python devido
a uma falha no handshake TLS, verifique primeiro a rede e as orientações da organização.
Se confiar no mirror público Tsinghua do PyPI e tiver autorização para o utilizar, pode
tentar novamente o comando uma vez no terminal do contentor, sem alterar a configuração
do contentor:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

Isto envia pedidos de pacotes para esse mirror de terceiros e mantém a
verificação TLS ativada. É uma solução alternativa opcional, não um requisito.

---

## Passo 4: Implementar a partir do contentor

O azd já está pré-instalado no contentor, por isso o fluxo de trabalho habitual funciona sem alterações:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **Porquê `--use-device-code`?** Num contentor remoto ou Codespace, não existe um browser local para o qual redirecionar, por isso a autenticação com código de dispositivo é a opção fiável. Terá de colar um código num separador do browser para concluir a autenticação.

---

## Problemas comuns

| Problema | Solução |
|---------|-----|
| `azd up` não consegue criar uma imagem | Adicione a funcionalidade `docker-in-docker` ao |
| O início de sessão no browser bloqueia no Codespaces | Utilize `azd auth login --use-device-code` |
| As ferramentas diferem entre colegas de equipa | Fixe a versão da CLI através da opção `version` da funcionalidade azd e fixe as versões dos runtimes das linguagens |
| A aplicação não está acessível no browser | Adicione a porta a `forwardPorts` |

---

## Resumo

- Um contentor de desenvolvimento torna a cadeia de ferramentas azd reproduzível para todos.
- Adicione o azd, a CLI do Azure e o Docker através das funcionalidades do Dev Container *funcionalidades*.
- Adapte a funcionalidade da linguagem à sua aplicação e mantenha `docker-in-docker` para anfitriões de contentores.
- Utilize a autenticação com código de dispositivo quando estiver a executar no Codespaces.

---

## 🔗 Navegação

| Direção | Recurso |
|-----------|----------|
| **Anterior** | [Traga a sua própria aplicação](bring-your-own-app.md) |
| **Página inicial do capítulo** | [Capítulo 1: Fundamentos e início rápido](README.md) |
| **Capítulo seguinte** | [Capítulo 2: Desenvolvimento com IA em primeiro lugar](../chapter-02-ai-development/README.md) |

## 📖 Recursos relacionados

- [Instalação e configuração](installation.md)
- [Folha de consulta de comandos](../../resources/cheat-sheet.md)
- [Especificação oficial do Dev Containers](https://containers.dev/)
- [Funcionalidade Dev Container do azd](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->