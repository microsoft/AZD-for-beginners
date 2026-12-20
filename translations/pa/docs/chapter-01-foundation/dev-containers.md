# azd ਲਈ Dev Containers ਅਤੇ GitHub Codespaces

**ਅਧਿਆਇ ਨੈਵੀਗੇਸ਼ਨ:**
- **📚 ਕੋਰਸ ਦਾ ਮੁੱਖ ਪੰਨਾ**: [ਸ਼ੁਰੂਆਤੀਆਂ ਲਈ AZD](../../README.md)
- **📖 ਮੌਜੂਦਾ ਅਧਿਆਇ**: ਅਧਿਆਇ 1 - ਬੁਨਿਆਦ ਅਤੇ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ
- **⬅️ ਪਿਛਲਾ**: [ਆਪਣੀ ਐਪ ਲਿਆਓ](bring-your-own-app.md)
- **🚀 ਅਗਲਾ ਅਧਿਆਇ**: [ਅਧਿਆਇ 2: AI-ਕੇਂਦਰਿਤ ਵਿਕਾਸ](../chapter-02-ai-development/README.md)

> ਕਮਾਂਡ ਅਤੇ ਸੰਰਚਨਾ ਦੀ ਸਮੀਖਿਆ ਦਾ ਨਿਸ਼ਾਨਾ: `azd 1.37.2` (ਨਵੰਬਰ 2026). ਇਸ ਸਮੀਖਿਆ ਦੇ ਹਿੱਸੇ ਵਜੋਂ ਕੰਟੇਨਰ ਬਿਲਡ ਅਤੇ Azure ਡਿਪਲੌਇਮੈਂਟ ਨਹੀਂ ਚਲਾਏ ਗਏ।

## ਜਾਣ-ਪਛਾਣ

ਹਰ ਮਸ਼ੀਨ ਉੱਤੇ azd, ਸਹੀ ਭਾਸ਼ਾ ਰਨਟਾਈਮ, Docker ਅਤੇ Azure CLI ਇੰਸਟਾਲ ਕਰਨਾ ਝੰਜਟ ਵਾਲਾ ਕੰਮ ਹੈ—ਅਤੇ ਇਹੀ ਸਭ ਤੋਂ ਵੱਡਾ ਕਾਰਨ ਹੈ ਕਿ “ਮੇਰੀ ਮਸ਼ੀਨ ਉੱਤੇ ਚੱਲਦਾ ਹੈ” ਵਾਲਾ ਟਿਊਟੋਰਿਅਲ ਕਿਸੇ ਹੋਰ ਲਈ ਫੇਲ੍ਹ ਹੋ ਜਾਂਦਾ ਹੈ। ਇੱਕ **ਡਿਵੈਲਪਮੈਂਟ ਕੰਟੇਨਰ** ਇਹ ਤੁਹਾਡੇ ਪੂਰੇ ਟੂਲਚੇਨ ਦਾ ਵਰਣਨ ਇੱਕ ਫ਼ਾਈਲ ਵਿੱਚ ਕਰਕੇ ਇਸ ਸਮੱਸਿਆ ਨੂੰ ਹੱਲ ਕਰਦਾ ਹੈ। VS Code ਜਾਂ GitHub Codespaces ਵਿੱਚ ਪ੍ਰੋਜੈਕਟ ਖੋਲ੍ਹਣ ਵਾਲੇ ਹਰ ਵਿਅਕਤੀ ਨੂੰ ਬਿਲਕੁਲ ਇੱਕੋ ਜਿਹਾ ਵਾਤਾਵਰਣ ਮਿਲਦਾ ਹੈ, ਜਿਸ ਵਿੱਚ azd ਪਹਿਲਾਂ ਤੋਂ ਇੰਸਟਾਲ ਹੁੰਦਾ ਹੈ। ਇਹ ਪਾਠ ਦਿਖਾਉਂਦਾ ਹੈ ਕਿ ਇਸਨੂੰ ਕਿਵੇਂ ਜੋੜਨਾ ਹੈ।

## ਸਿੱਖਣ ਦੇ ਟੀਚੇ

ਇਸ ਪਾਠ ਦੇ ਅੰਤ ਤੱਕ, ਤੁਸੀਂ:
- ਸਮਝੋਗੇ ਕਿ ਡਿਵੈਲਪਮੈਂਟ ਕੰਟੇਨਰ ਕੀ ਹੁੰਦਾ ਹੈ ਅਤੇ ਇਹ azd ਲਈ ਕਿਵੇਂ ਲਾਭਦਾਇਕ ਹੈ
- ਇੱਕ ਘੱਟੋ-ਘੱਟ `.devcontainer/devcontainer.json` ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਜੋੜੋਗੇ
- Dev Container *ਫੀਚਰਾਂ ਰਾਹੀਂ azd, Azure CLI ਅਤੇ Docker ਸ਼ਾਮਲ ਕਰੋ*
- GitHub Codespaces ਜਾਂ VS Code ਵਿੱਚ ਪ੍ਰੋਜੈਕਟ ਖੋਲ੍ਹੋ

## ਸਿੱਖਣ ਦੇ ਨਤੀਜੇ

ਇਹ ਪਾਠ ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:
- ਇੱਕ `devcontainer.json` azd ਪ੍ਰੋਜੈਕਟ ਲਈ ਬਣਾਓ
- ਹੱਥੀਂ ਇੰਸਟਾਲ ਕੀਤੇ ਬਿਨਾਂ azd ਅਤੇ Azure ਟੂਲਿੰਗ ਸ਼ਾਮਲ ਕਰੋ
- ਚਲਾਓ `azd up` ਕੰਟੇਨਰ ਜਾਂ Codespace ਦੇ ਅੰਦਰੋਂ

---

## ਡਿਵੈਲਪਮੈਂਟ ਕੰਟੇਨਰ ਕੀ ਹੁੰਦਾ ਹੈ?

ਡਿਵੈਲਪਮੈਂਟ ਕੰਟੇਨਰ Docker-ਅਧਾਰਿਤ ਵਿਕਾਸ ਵਾਤਾਵਰਣ ਹੁੰਦਾ ਹੈ, ਜਿਸ ਦੀ ਪਰਿਭਾਸ਼ਾ ਤੁਹਾਡੇ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਮੌਜੂਦ ਇੱਕ `.devcontainer/devcontainer.json` ਫ਼ਾਈਲ ਵਿੱਚ ਹੁੰਦੀ ਹੈ। ਜਦੋਂ ਤੁਸੀਂ ਪ੍ਰੋਜੈਕਟ ਖੋਲ੍ਹਦੇ ਹੋ:

- **VS Code** (Dev Containers ਐਕਸਟੈਂਸ਼ਨ ਨਾਲ) ਕੰਟੇਨਰ ਬਣਾਉਂਦਾ ਹੈ ਅਤੇ ਇਸ ਨਾਲ ਜੁੜ ਜਾਂਦਾ ਹੈ।
- **GitHub Codespaces** ਕਲਾਊਡ ਵਿੱਚ ਉਹੀ ਕੰਟੇਨਰ ਬਣਾਉਂਦਾ ਹੈ ਅਤੇ ਬ੍ਰਾਊਜ਼ਰ-ਅਧਾਰਿਤ ਐਡੀਟਰ ਦਿੰਦਾ ਹੈ।

ਦੋਹਾਂ ਤਰੀਕਿਆਂ ਨਾਲ, ਹਰ ਯੋਗਦਾਨਕਰਤਾ ਨੂੰ ਇੱਕੋ ਜਿਹੇ ਟੂਲ ਮਿਲਦੇ ਹਨ—ਇਹ ਪਤਾ ਲਗਾਉਣ ਦੀ ਲੋੜ ਨਹੀਂ ਰਹਿੰਦੀ ਕਿ “ਕੀ ਤੁਸੀਂ azd ਇੰਸਟਾਲ ਕੀਤਾ ਹੈ?”

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## ਪੜਾਅ 1: devcontainer ਫ਼ਾਈਲ ਬਣਾਓ

ਬਣਾਓ `.devcontainer/devcontainer.json` ਆਪਣੇ ਪ੍ਰੋਜੈਕਟ ਦੀ ਮੁੱਖ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ:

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

ਹਰ ਹਿੱਸਾ ਕੀ ਕਰਦਾ ਹੈ:

| ਕੁੰਜੀ | ਮਕਸਦ |
|-----|---------|
| `image` | ਕੰਟੇਨਰ ਲਈ ਬੁਨਿਆਦੀ OS |
| `features` | ਪਹਿਲਾਂ ਤੋਂ ਬਣੇ ਇੰਸਟਾਲਰ—ਇੱਥੇ: Azure CLI, **azd**, Docker ਅਤੇ Node.js |
| `customizations.vscode.extensions` | azd ਅਤੇ Bicep VS Code ਐਕਸਟੈਂਸ਼ਨਾਂ ਆਪਣੇ ਆਪ ਇੰਸਟਾਲ ਕਰਦਾ ਹੈ |
| `forwardPorts` | ਤੁਹਾਡੀ ਐਪ ਦਾ ਪੋਰਟ ਬ੍ਰਾਊਜ਼ਰ ਲਈ ਖੋਲ੍ਹਦਾ ਹੈ |
| `postCreateCommand` | ਕੰਟੇਨਰ ਬਣਨ ਤੋਂ ਬਾਅਦ ਇੱਕ ਵਾਰ ਚੱਲਦਾ ਹੈ (ਇੱਥੇ, ਇੱਕ ਮੁੱਢਲੀ ਜਾਂਚ) |

> ਫੀਚਰ ਦਾ ਵਰਜਨ (`azd:0`) ਅਤੇ ਇੰਸਟਾਲ ਕੀਤੇ CLI ਵਰਜਨ ਵੱਖਰੇ ਹਨ। CLI ਨੂੰ ਨਿਰਧਾਰਤ ਵਰਜਨ ਉੱਤੇ ਰੱਖਣ ਲਈ ਫੀਚਰ ਦਾ `version` ਵਿਕਲਪ `"1.40.2"` ਨੂੰ ਸੈੱਟ ਕਰੋ; CLI ਵਰਜਨ ਨੂੰ ਫੀਚਰ ਟੈਗ ਵਜੋਂ ਨਾ ਵਰਤੋ। ਇਹ ਪਿਨ 10 ਦਸੰਬਰ 2026 ਨੂੰ ਤਾਜ਼ਾ ਕੀਤਾ ਗਿਆ ਸੀ; ਉੱਪਰ ਦਿੱਤੀ ਨਵੰਬਰ ਦੀ ਸਮੀਖਿਆ ਇਤਿਹਾਸਕ ਹੈ।

ਕੋਰਸ ਰਿਪੋਜ਼ਟਰੀ ਪ੍ਰਕਾਸ਼ਿਤ Python 3.15/Debian Bookworm ਵਿਕਾਸ
ਇਮੇਜ ਅਤੇ Node.js 26 LTS ਵਰਤਦੀ ਹੈ। ਐਪਲੀਕੇਸ਼ਨ ਇਮੇਜਾਂ ਦੀ ਵੱਖਰੇ ਤੌਰ ’ਤੇ ਜਾਂਚ ਕੀਤੀ ਗਈ ਸੀ;
ਇਹ ਪੂਰੇ Codespaces ਜਾਂ Dev Containers ਫੀਚਰ ਬਿਲਡ ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਕਰਦਾ।

---

## ਪੜਾਅ 2: ਫੀਚਰ ਨੂੰ ਆਪਣੀ ਐਪ ਦੀ ਭਾਸ਼ਾ ਨਾਲ ਮੇਲ ਕਰੋ

ਬਦਲੋ `node` ਫੀਚਰ ਨੂੰ ਆਪਣੀ ਐਪ ਵੱਲੋਂ ਵਰਤੇ ਜਾਂਦੇ ਫੀਚਰ ਨਾਲ:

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

ਰੱਖੋ `docker-in-docker` ਜਦੋਂ ਲੋਕਲ ਤੌਰ ’ਤੇ ਇਮੇਜਾਂ ਬਣਾਉਂਦੇ ਹੋ। ਸੰਰਚਿਤ ਰਿਮੋਟ ACR ਬਿਲਡ (`docker.remoteBuild: true`) ਇੱਕ ਵਿਕਲਪ ਹੈ; ਸਿਰਫ਼ ਹੋਸਟ ਦੀ ਕਿਸਮ ਦੇ ਆਧਾਰ ’ਤੇ ਹਰ ਵਾਰ ਲੋਕਲ Docker ਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ।

---

## ਪੜਾਅ 3: ਇਸਨੂੰ ਖੋਲ੍ਹੋ

**VS Code ਵਿੱਚ:**
1. ਇੰਸਟਾਲ ਕਰੋ **Dev Containers** ਐਕਸਟੈਂਸ਼ਨ।
2. ਪ੍ਰੋਜੈਕਟ ਫੋਲਡਰ ਖੋਲ੍ਹੋ।
3. ਕਲਿੱਕ ਕਰੋ **ਕੰਟੇਨਰ ਵਿੱਚ ਮੁੜ ਖੋਲ੍ਹੋ** ਜਦੋਂ ਪੁੱਛਿਆ ਜਾਵੇ (ਜਾਂ ਚਲਾਓ *Dev Containers: ਕੰਟੇਨਰ ਵਿੱਚ ਮੁੜ ਖੋਲ੍ਹੋ*).

**GitHub Codespaces ਵਿੱਚ:**
1. ਰਿਪੋ ਨੂੰ GitHub ਉੱਤੇ ਪੁਸ਼ ਕਰੋ।
2. ਕਲਿੱਕ ਕਰੋ **Code → Codespaces → main ਉੱਤੇ codespace ਬਣਾਓ**.
3. ਕੰਟੇਨਰ ਬਣਨ ਦੀ ਉਡੀਕ ਕਰੋ—ਟਰਮੀਨਲ ਵਿੱਚ azd ਤਿਆਰ ਹੋਵੇਗਾ।

ਜੇ ਰਿਪੋਜ਼ਟਰੀ ਦੀ post-create ਕਮਾਂਡ Python ਪੈਕੇਜ ਡਾਊਨਲੋਡ ਨਹੀਂ ਕਰ ਸਕਦੀ ਕਿਉਂਕਿ
TLS ਹੈਂਡਸ਼ੇਕ ਫੇਲ੍ਹ ਹੁੰਦਾ ਹੈ, ਤਾਂ ਪਹਿਲਾਂ ਆਪਣੇ ਨੈੱਟਵਰਕ ਅਤੇ ਸੰਸਥਾ ਦੇ ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼ ਜਾਂਚੋ।
ਜੇ ਤੁਸੀਂ ਜਨਤਕ Tsinghua PyPI ਮਿਰਰ ਉੱਤੇ ਭਰੋਸਾ ਕਰਦੇ ਹੋ ਅਤੇ ਇਸਨੂੰ ਵਰਤਣ ਦੀ ਇਜਾਜ਼ਤ ਹੈ, ਤਾਂ ਤੁਸੀਂ
ਕੰਟੇਨਰ ਦੀ ਸੰਰਚਨਾ ਬਦਲੇ ਬਿਨਾਂ ਕੰਟੇਨਰ ਟਰਮੀਨਲ ਵਿੱਚ ਕਮਾਂਡ ਇੱਕ ਵਾਰ ਮੁੜ
ਚਲਾ ਸਕਦੇ ਹੋ:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

ਇਹ ਪੈਕੇਜ ਬੇਨਤੀਆਂ ਉਸ ਤੀਜੀ-ਧਿਰ ਦੇ ਮਿਰਰ ਨੂੰ ਭੇਜਦਾ ਹੈ ਅਤੇ TLS
ਤਸਦੀਕ ਚਾਲੂ ਰੱਖਦਾ ਹੈ। ਇਹ ਆਪਣੀ ਮਰਜ਼ੀ ਨਾਲ ਵਰਤਿਆ ਜਾਣ ਵਾਲਾ ਹੱਲ ਹੈ, ਲਾਜ਼ਮੀ ਨਹੀਂ।

---

## ਪੜਾਅ 4: ਕੰਟੇਨਰ ਦੇ ਅੰਦਰੋਂ ਡਿਪਲੌਇ ਕਰੋ

ਕੰਟੇਨਰ ਵਿੱਚ azd ਪਹਿਲਾਂ ਤੋਂ ਇੰਸਟਾਲ ਹੈ, ਇਸ ਲਈ ਆਮ ਵਰਕਫਲੋ ਸਿੱਧਾ ਕੰਮ ਕਰਦਾ ਹੈ:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **ਕਿਉਂ `--use-device-code`?** ਰਿਮੋਟ ਕੰਟੇਨਰ ਜਾਂ Codespace ਵਿੱਚ ਰੀਡਾਇਰੈਕਟ ਕਰਨ ਲਈ ਕੋਈ ਲੋਕਲ ਬ੍ਰਾਊਜ਼ਰ ਨਹੀਂ ਹੁੰਦਾ, ਇਸ ਲਈ ਡਿਵਾਈਸ-ਕੋਡ ਲੌਗਇਨ ਭਰੋਸੇਯੋਗ ਤਰੀਕਾ ਹੈ। ਸਾਈਨ ਇਨ ਪੂਰਾ ਕਰਨ ਲਈ ਤੁਸੀਂ ਇੱਕ ਕੋਡ ਬ੍ਰਾਊਜ਼ਰ ਟੈਬ ਵਿੱਚ ਪੇਸਟ ਕਰੋਗੇ।

---

## ਆਮ ਸਮੱਸਿਆਵਾਂ

| ਸਮੱਸਿਆ | ਹੱਲ |
|---------|-----|
| `azd up` ਇਮੇਜ ਬਿਲਡ ਨਹੀਂ ਕਰ ਸਕਦਾ | ਸ਼ਾਮਲ ਕਰੋ `docker-in-docker` ਫੀਚਰ |
| Codespaces ਵਿੱਚ ਬ੍ਰਾਊਜ਼ਰ ਲੌਗਇਨ ਅਟਕ ਜਾਂਦਾ ਹੈ | ਵਰਤੋ `azd auth login --use-device-code` |
| ਟੀਮ ਦੇ ਮੈਂਬਰਾਂ ਦੇ ਟੂਲ ਵੱਖਰੇ ਹਨ | azd ਫੀਚਰ ਦੇ `version` ਵਿਕਲਪ ਰਾਹੀਂ CLI ਨੂੰ ਪਿਨ ਕਰੋ ਅਤੇ ਭਾਸ਼ਾ ਦੇ ਰਨਟਾਈਮ ਵੀ ਪਿਨ ਕਰੋ |
| ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਐਪ ਤੱਕ ਪਹੁੰਚ ਨਹੀਂ ਹੁੰਦੀ | ਪੋਰਟ ਨੂੰ ਸ਼ਾਮਲ ਕਰੋ `forwardPorts` |

---

## ਸੰਖੇਪ

- ਡਿਵੈਲਪਮੈਂਟ ਕੰਟੇਨਰ ਹਰ ਕਿਸੇ ਲਈ ਤੁਹਾਡੇ azd ਟੂਲਚੇਨ ਨੂੰ ਦੁਹਰਾਉਣਯੋਗ ਬਣਾਉਂਦਾ ਹੈ।
- Dev Container *ਫੀਚਰਾਂ ਰਾਹੀਂ azd, Azure CLI ਅਤੇ Docker ਸ਼ਾਮਲ ਕਰੋ*.
- ਭਾਸ਼ਾ ਵਾਲੇ ਫੀਚਰ ਨੂੰ ਆਪਣੀ ਐਪ ਨਾਲ ਮੇਲ ਕਰੋ ਅਤੇ `docker-in-docker` ਕੰਟੇਨਰ ਹੋਸਟਾਂ ਲਈ ਰੱਖੋ।
- Codespaces ਦੇ ਅੰਦਰ ਚਲਾਉਂਦੇ ਸਮੇਂ ਡਿਵਾਈਸ-ਕੋਡ ਲੌਗਇਨ ਵਰਤੋ।

---

## 🔗 ਨੈਵੀਗੇਸ਼ਨ

| ਦਿਸ਼ਾ | ਸਰੋਤ |
|-----------|----------|
| **ਪਿਛਲਾ** | [ਆਪਣੀ ਐਪ ਲਿਆਓ](bring-your-own-app.md) |
| **ਅਧਿਆਇ ਦਾ ਮੁੱਖ ਪੰਨਾ** | [ਅਧਿਆਇ 1: ਬੁਨਿਆਦ ਅਤੇ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ](README.md) |
| **ਅਗਲਾ ਅਧਿਆਇ** | [ਅਧਿਆਇ 2: AI-ਕੇਂਦਰਿਤ ਵਿਕਾਸ](../chapter-02-ai-development/README.md) |

## 📖 ਸੰਬੰਧਿਤ ਸਰੋਤ

- [ਇੰਸਟਾਲੇਸ਼ਨ ਅਤੇ ਸੈੱਟਅੱਪ](installation.md)
- [ਕਮਾਂਡਾਂ ਦੀ ਤੁਰੰਤ ਸੂਚੀ](../../resources/cheat-sheet.md)
- [ਅਧਿਕਾਰਤ Dev Containers ਵਿਸ਼ੇਸ਼ਤਾ](https://containers.dev/)
- [azd Dev Container ਫੀਚਰ](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->