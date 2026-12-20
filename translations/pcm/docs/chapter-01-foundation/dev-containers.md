# Dev Containers & GitHub Codespaces for azd

**Chapter navigation:**
- **📚 Course home**: [AZD For Beginners](../../README.md)
- **📖 Current chapter**: Chapter 1 - Foundation & Quick Start
- **⬅Previous**: [Bring Your Own App](bring-your-own-app.md)
- **🚀 Next chapter**: [Chapter 2: AI-First Development](../chapter-02-ai-development/README.md)

> Command and configuration review date: `azd 1.37.2` (November 2026). Dem no run container builds or Azure deployments as part of dis review.

## Introduction

To install azd, di correct language runtime, Docker, and Azure CLI for every machine na wahala—and na di main reason why tutorial wey “work for my machine” fit fail for another person. A **dev container** solve dis by describing your whole toolchain inside one file. Anybody wey open di project for VS Code or GitHub Codespaces go get exactly di same environment, with azd don already install. Dis lesson go show you how to add one.

## Learning goals

By di time you finish dis lesson, you go fit:
- Understand wetin dev container be and why e dey help with azd
- Add one small `.devcontainer/devcontainer.json` to a project
- Add azd, Azure CLI, and Docker through Dev Container *features*
- Open di project for GitHub Codespaces or VS Code

## Learning outcomes

After you finish dis lesson, you go fit:
- Create one `devcontainer.json` for an azd project
- Add azd and Azure tools without manual installation
- Run `azd up` from inside container or Codespace

---

## Wetin Be Dev Container?

Dev container na Docker-based development environment wey dem define for one `.devcontainer/devcontainer.json` file wey dey your repository. When you open di project:

- **VS Code** (with di Dev Containers extension) go build di container and connect to am.
- **GitHub Codespaces** go build di same container for cloud and give you browser-based editor.

Anyhow, every contributor go get identical tools—no troubleshooting like “you install azd?”

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## Step 1: Create di devcontainer File

Create `.devcontainer/devcontainer.json` inside di root of your project:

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

Wetin each part dey do:

| Key | Purpose |
|-----|---------|
| `image` | Di base OS for di container |
| `features` | Installers wey don ready—here: Azure CLI, **azd**, Docker, and Node.js |
| `customizations.vscode.extensions` | E go automatically install azd and Bicep VS Code extensions |
| `forwardPorts` | E go make your app port dey available for your browser |
| `postCreateCommand` | E go run once after dem build di container (for here, na sanity check) |

> Di feature version (`azd:0`) and di CLI version wey dem install no be di same. Set di feature `version` option to `"1.40.2"` to pin di CLI; no use CLI version as feature tag. Dem refresh dis pin on December 10, 2026; di November review wey dey above still na historical record.

Di course repository dey use di published Python 3.15/Debian Bookworm development
image and Node.js 26 LTS. Dem test di application images separately;
dis no certify say complete Codespaces or Dev Containers feature build don work.

---

## Step 2: Match di Feature to Your App Language

Change di `node` feature to di one wey your app dey use:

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

Keep `docker-in-docker` when you dey build images locally. Configured remote ACR build (`docker.remoteBuild: true`) na another option; di host type by itself no always mean say local Docker dey necessary.

---

## Step 3: Open Am

**For VS Code:**
1. Install di **Dev Containers** extension.
2. Open di project folder.
3. Click **Reopen in Container** when e ask you (or run *Dev Containers: Reopen in Container*).

**For GitHub Codespaces:**
1. Push di repo go GitHub.
2. Click **Code → Codespaces → Create codespace on main**.
3. Wait make di container build—azd go ready for terminal.

If di repository post-create command no fit download Python packages because
TLS handshake fail, first check your network and wetin your organization advise.
If you trust and get permission to use di public Tsinghua PyPI mirror, you fit
try di command again once for di container terminal without changing di container
configuration:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

Dis go send package requests go dat third-party mirror and keep TLS
verification on. Na workaround wey you fit choose to use, no be requirement.

---

## Step 4: Deploy From Inside di Container

azd don already install for di container, so di normal workflow go work as e dey:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **Why `--use-device-code`?** For remote container or Codespace, no local browser dey to redirect you go, so device-code login na di reliable way. You go paste one code inside browser tab to finish sign-in.

---

## Common Problems

| Problem | Solution |
|---------|-----|
| `azd up` no fit build image | Add di `docker-in-docker` feature |
| Browser login hang for Codespaces | Use `azd auth login --use-device-code` |
| Tools no be di same for teammates | Pin di CLI through di azd feature `version` option and pin language runtimes |
| App no dey reachable for browser | Add di port to `forwardPorts` |

---

## Summary

- Dev container dey make your azd toolchain reproducible for everybody.
- Add azd, Azure CLI, and Docker through Dev Container *features*.
- Match di language feature to your app and keep `docker-in-docker` for container hosts.
- Use device-code login when you dey run inside Codespaces.

---

## 🔗 Navigation

| Direction | Resource |
|-----------|----------|
| **Previous** | [Bring Your Own App](bring-your-own-app.md) |
| **Chapter home** | [Chapter 1: Foundation & Quick Start](README.md) |
| **Next chapter** | [Chapter 2: AI-First Development](../chapter-02-ai-development/README.md) |

## 📖 Related Resources

- [Installation & Setup](installation.md)
- [Command Cheat Sheet](../../resources/cheat-sheet.md)
- [Official Dev Containers specification](https://containers.dev/)
- [azd Dev Container feature](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->