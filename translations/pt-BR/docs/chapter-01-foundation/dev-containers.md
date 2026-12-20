# Contêineres de desenvolvimento e GitHub Codespaces para azd

**Navegação do capítulo:**
- **📚 Página inicial do curso**: [AZD para iniciantes](../../README.md)
- **📖 Capítulo atual**: Capítulo 1 - Fundamentos e início rápido
- **⬅Anterior**: [Use seu próprio aplicativo](bring-your-own-app.md)
- **🚀 Próximo capítulo**: [Capítulo 2: Desenvolvimento com IA em primeiro lugar](../chapter-02-ai-development/README.md)

> Alvo da revisão de comandos e configurações: `azd 1.37.2` (Novembro de 2026). As compilações de contêineres e as implantações no Azure não foram executadas como parte desta revisão.

## Introdução

Instalar o azd, o runtime da linguagem adequado, o Docker e a CLI do Azure em cada máquina dá trabalho — e é o principal motivo pelo qual um tutorial que “funciona na minha máquina” falha para outra pessoa. Um **contêiner de desenvolvimento** resolve esse problema descrevendo toda a sua cadeia de ferramentas em um arquivo. Qualquer pessoa que abra o projeto no VS Code ou no GitHub Codespaces terá exatamente o mesmo ambiente, com o azd já instalado. Esta lição mostra como adicionar um.

## Objetivos de aprendizagem

Ao final desta lição, você poderá:
- Entender o que é um contêiner de desenvolvimento e por que ele é útil com o azd
- Adicionar um arquivo mínimo `.devcontainer/devcontainer.json` a um projeto
- Incluir o azd, a CLI do Azure e o Docker por meio dos recursos de Dev Container *recursos*
- Abrir o projeto no GitHub Codespaces ou no VS Code

## Resultados de aprendizagem

Após concluir esta lição, você poderá:
- Criar um arquivo `devcontainer.json` para um projeto azd
- Adicionar o azd e as ferramentas do Azure sem instalações manuais
- Executar `azd up` dentro de um contêiner ou Codespace

---

## O que é um contêiner de desenvolvimento?

Um contêiner de desenvolvimento é um ambiente de desenvolvimento baseado em Docker definido por um `.devcontainer/devcontainer.json` arquivo no seu repositório. Ao abrir o projeto:

- **O VS Code** (com a extensão Dev Containers) compila o contêiner e se conecta a ele.
- **O GitHub Codespaces** compila o mesmo contêiner na nuvem e oferece um editor acessível pelo navegador.

De qualquer forma, todas as pessoas que contribuem recebem ferramentas idênticas — sem precisar descobrir se alguém instalou o azd.

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## Etapa 1: criar o arquivo devcontainer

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

O que cada parte faz:

| Chave | Finalidade |
|-----|---------|
| `image` | O sistema operacional base do contêiner |
| `features` | Instaladores pré-compilados — neste caso: CLI do Azure, **azd**, Docker e Node.js |
| `customizations.vscode.extensions` | Instala automaticamente as extensões do VS Code para azd e Bicep |
| `forwardPorts` | Expõe a porta do seu aplicativo para o navegador |
| `postCreateCommand` | É executado uma vez após a compilação do contêiner (neste caso, uma verificação básica) |

> A versão do recurso (`azd:0`) e a versão da CLI instalada são diferentes. Defina a opção do recurso `version` como `"1.40.2"` para fixar a versão da CLI; não use uma versão da CLI como tag do recurso. Esta versão fixada foi atualizada em 10 de dezembro de 2026; a revisão de novembro acima permanece como registro histórico.

O repositório do curso usa a imagem de desenvolvimento publicada do Python 3.15/com Debian Bookworm
e Node.js 26 LTS. As imagens do aplicativo foram testadas separadamente;
isso não certifica uma compilação completa de Codespaces ou dos recursos de Dev Containers.

---

## Etapa 2: combinar o recurso com a linguagem do seu aplicativo

Troque o recurso `node` pelo correspondente à linguagem usada pelo seu aplicativo:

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

Mantenha `docker-in-docker` ao compilar imagens localmente. Uma compilação configurada no ACR remoto (`docker.remoteBuild: true`) é uma alternativa; o tipo de host, por si só, nem sempre exige o Docker local.

---

## Etapa 3: abrir o ambiente

**No VS Code:**
1. Instale a extensão **Dev Containers** .
2. Abra a pasta do projeto.
3. Clique em **Reabrir no contêiner** quando solicitado (ou execute *Dev Containers: Reabrir no contêiner*).

**No GitHub Codespaces:**
1. Envie o repositório para o GitHub.
2. Clique em **Code → Codespaces → Create codespace on main**.
3. Aguarde a compilação do contêiner — o azd estará pronto no terminal.

Se o comando de pós-criação do repositório não conseguir baixar pacotes Python devido
a uma falha no handshake TLS, primeiro verifique sua rede e as orientações da sua organização.
Se você confiar no espelho público do PyPI da Tsinghua e tiver permissão para usá-lo, poderá
tentar executar o comando novamente uma vez no terminal do contêiner, sem alterar a
configuração do contêiner:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

Isso envia solicitações de pacotes para esse espelho de terceiros e mantém a
verificação TLS ativada. É uma solução alternativa opcional, não uma exigência.

---

## Etapa 4: implantar de dentro do contêiner

O azd já vem instalado no contêiner, então o fluxo de trabalho normal funciona sem alterações:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **Por que `--use-device-code`?** Em um contêiner remoto ou Codespace, não há um navegador local para o qual redirecionar; por isso, o login com código de dispositivo é a opção mais confiável. Você colará um código em uma guia do navegador para concluir o login.

---

## Problemas comuns

| Problema | Solução |
|---------|-----|
| `azd up` não consegue compilar uma imagem | Adicione o recurso `docker-in-docker` de Dev Container |
| O login pelo navegador trava no Codespaces | Use `azd auth login --use-device-code` |
| As ferramentas variam entre as pessoas da equipe | Fixe a versão da CLI por meio da opção do recurso azd `version` e fixe as versões dos runtimes das linguagens |
| O aplicativo não pode ser acessado pelo navegador | Adicione a porta a `forwardPorts` |

---

## Resumo

- Um contêiner de desenvolvimento torna a cadeia de ferramentas do azd reproduzível para todos.
- Adicione o azd, a CLI do Azure e o Docker por meio dos recursos de Dev Container *recursos*.
- Combine o recurso da linguagem com o seu aplicativo e mantenha `docker-in-docker` para hosts de contêineres.
- Use o login com código de dispositivo ao executar no Codespaces.

---

## 🔗 Navegação

| Direção | Recurso |
|-----------|----------|
| **Anterior** | [Use seu próprio aplicativo](bring-your-own-app.md) |
| **Página inicial do capítulo** | [Capítulo 1: Fundamentos e início rápido](README.md) |
| **Próximo capítulo** | [Capítulo 2: Desenvolvimento com IA em primeiro lugar](../chapter-02-ai-development/README.md) |

## 📖 Recursos relacionados

- [Instalação e configuração](installation.md)
- [Guia rápido de comandos](../../resources/cheat-sheet.md)
- [Especificação oficial de Dev Containers](https://containers.dev/)
- [Recurso de Dev Container do azd](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->