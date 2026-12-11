# ਇੰਸਟਾਲੇਸ਼ਨ ਅਤੇ ਸੈੱਟਅੱਪ ਗਾਈਡ

**ਅਧਿਆਇ ਨੈਵੀਗੇਸ਼ਨ:**
- **📚 ਕੋਰਸ ਦਾ ਮੁੱਖ ਪੰਨਾ**: [ਸ਼ੁਰੂਆਤੀਆਂ ਲਈ AZD](../../README.md)
- **📖 ਮੌਜੂਦਾ ਅਧਿਆਇ**: ਅਧਿਆਇ 1 - ਬੁਨਿਆਦ ਅਤੇ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ
- **⬅️ ਪਿਛਲਾ**: [AZD ਦੀਆਂ ਬੁਨਿਆਦੀ ਗੱਲਾਂ](azd-basics.md)
- **➡️ ਅਗਲਾ**: [ਤੁਹਾਡਾ ਪਹਿਲਾ ਪ੍ਰੋਜੈਕਟ](first-project.md)
- **🚀 ਅਗਲਾ ਅਧਿਆਇ**: [ਅਧਿਆਇ 2: AI-ਪਹਿਲਾਂ ਵਿਕਾਸ](../chapter-02-ai-development/microsoft-foundry-integration.md)

## ਜਾਣ-ਪਛਾਣ

ਇਹ ਵਿਸਤ੍ਰਿਤ ਗਾਈਡ ਤੁਹਾਨੂੰ Azure Developer CLI ਨੂੰ ਇੰਸਟਾਲ ਅਤੇ ਕੌਂਫ਼ਿਗਰ ਕਰਨ ਬਾਰੇ ਕਦਮ-ਦਰ-ਕਦਮ ਦੱਸੇਗੀ (azd) ਤੁਹਾਡੇ ਸਿਸਟਮ ਉੱਤੇ। ਤੁਸੀਂ ਵੱਖ-ਵੱਖ ਓਪਰੇਟਿੰਗ ਸਿਸਟਮਾਂ ਲਈ ਇੰਸਟਾਲੇਸ਼ਨ ਦੇ ਕਈ ਤਰੀਕੇ, ਪ੍ਰਮਾਣੀਕਰਨ ਸੈੱਟਅੱਪ ਅਤੇ Azure ਉੱਤੇ ਡਿਪਲੌਇਮੈਂਟ ਲਈ ਆਪਣਾ ਵਿਕਾਸ ਵਾਤਾਵਰਣ ਤਿਆਰ ਕਰਨ ਵਾਲੀ ਸ਼ੁਰੂਆਤੀ ਕੌਂਫ਼ਿਗਰੇਸ਼ਨ ਸਿੱਖੋਗੇ।

## ਸਿੱਖਣ ਦੇ ਟੀਚੇ

ਇਸ ਪਾਠ ਦੇ ਅੰਤ ਤੱਕ, ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:
- ਆਪਣੇ ਓਪਰੇਟਿੰਗ ਸਿਸਟਮ ਉੱਤੇ Azure Developer CLI ਨੂੰ ਸਫਲਤਾਪੂਰਵਕ ਇੰਸਟਾਲ ਕਰਨਾ
- ਕਈ ਤਰੀਕਿਆਂ ਨਾਲ Azure ਲਈ ਪ੍ਰਮਾਣੀਕਰਨ ਕੌਂਫ਼ਿਗਰ ਕਰਨਾ
- ਜ਼ਰੂਰੀ ਪੂਰਵ-ਲੋੜਾਂ ਨਾਲ ਆਪਣਾ ਵਿਕਾਸ ਵਾਤਾਵਰਣ ਸੈੱਟ ਅੱਪ ਕਰਨਾ
- ਇੰਸਟਾਲੇਸ਼ਨ ਦੇ ਵੱਖ-ਵੱਖ ਵਿਕਲਪਾਂ ਅਤੇ ਹਰ ਇੱਕ ਨੂੰ ਵਰਤਣ ਦਾ ਸਮਾਂ ਸਮਝਣਾ
- ਇੰਸਟਾਲੇਸ਼ਨ ਅਤੇ ਸੈੱਟਅੱਪ ਦੀਆਂ ਆਮ ਸਮੱਸਿਆਵਾਂ ਹੱਲ ਕਰਨਾ

## ਸਿੱਖਣ ਦੇ ਨਤੀਜੇ

ਇਸ ਪਾਠ ਨੂੰ ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:
- ਆਪਣੇ ਪਲੇਟਫਾਰਮ ਲਈ ਢੁਕਵੇਂ ਤਰੀਕੇ ਨਾਲ azd ਇੰਸਟਾਲ ਕਰਨਾ
- azd auth login ਨਾਲ Azure ਵਿੱਚ ਪ੍ਰਮਾਣੀਕਰਨ ਕਰਨਾ
- ਆਪਣੀ ਇੰਸਟਾਲੇਸ਼ਨ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨਾ ਅਤੇ azd ਦੇ ਬੁਨਿਆਦੀ ਕਮਾਂਡਾਂ ਦੀ ਜਾਂਚ ਕਰਨਾ
- azd ਦੀ ਬਿਹਤਰ ਵਰਤੋਂ ਲਈ ਆਪਣਾ ਵਿਕਾਸ ਵਾਤਾਵਰਣ ਕੌਂਫ਼ਿਗਰ ਕਰਨਾ
- ਇੰਸਟਾਲੇਸ਼ਨ ਦੀਆਂ ਆਮ ਸਮੱਸਿਆਵਾਂ ਨੂੰ ਆਪਣੇ ਆਪ ਹੱਲ ਕਰਨਾ

ਇਹ ਗਾਈਡ ਤੁਹਾਡੇ ਓਪਰੇਟਿੰਗ ਸਿਸਟਮ ਜਾਂ ਵਿਕਾਸ ਵਾਤਾਵਰਣ ਦੀ ਪਰਵਾਹ ਕੀਤੇ ਬਿਨਾਂ, ਤੁਹਾਡੇ ਸਿਸਟਮ ਉੱਤੇ Azure Developer CLI ਇੰਸਟਾਲ ਅਤੇ ਕੌਂਫ਼ਿਗਰ ਕਰਨ ਵਿੱਚ ਤੁਹਾਡੀ ਮਦਦ ਕਰੇਗੀ।

## ਪੂਰਵ-ਲੋੜਾਂ

azd ਇੰਸਟਾਲ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ, ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਤੁਹਾਡੇ ਕੋਲ ਇਹ ਹਨ:
- **Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ** - [ਮੁਫ਼ਤ ਖਾਤਾ ਬਣਾਓ](https://azure.microsoft.com/free/)
- **Azure CLI** (ਵਿਕਲਪਿਕ) - ਉਹਨਾਂ ਉਦਾਹਰਨਾਂ ਲਈ ਜੋ ਸਿੱਧੇ ਤੌਰ ਉੱਤੇ ਚਲਾਉਂਦੀਆਂ ਹਨ `az`; azd ਸੁਤੰਤਰ ਤੌਰ ਉੱਤੇ ਪ੍ਰਮਾਣੀਕਰਨ ਕਰਦਾ ਹੈ
- **Git** - ਟੈਂਪਲੇਟ ਕਲੋਨ ਕਰਨ ਅਤੇ ਵਰਜਨ ਕੰਟਰੋਲ ਲਈ
- **Docker** (ਵਿਕਲਪਿਕ) - ਕੰਟੇਨਰਾਈਜ਼ ਕੀਤੀਆਂ ਐਪਲੀਕੇਸ਼ਨਾਂ ਲਈ

**ਅਧਿਆਇ 2 ਦਾ Foundry GA ਰਸਤਾ:** AZD ਵਰਤੋ **1.37.0 ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਦਾ ਵਰਜਨ**, ਬੰਡਲ ਇੰਸਟਾਲ ਕਰਨ ਲਈ `azd ext install microsoft.foundry`, ਅਤੇ Python ਵਰਤੋ **3.13+** ਅਤੇ ਮੌਜੂਦਾ **uv** ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਦੇ ਨਮੂਨੇ ਲਈ। ਇਸਦਾ ਕੋਡ-ਡਿਪਲੌਇਮੈਂਟ ਮੋਡ ਰਿਮੋਟ ਤੌਰ ਉੱਤੇ ਬਿਲਡ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਸਥਾਨਕ Docker ਬਿਲਡ ਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ। ਹਾਲੇ ਵੀ Foundry ਦੀਆਂ ਇਜਾਜ਼ਤਾਂ, ਖੇਤਰ ਵਿੱਚ ਮਾਡਲ ਦੀ ਉਪਲਬਧਤਾ ਅਤੇ ਕੋਟਾ ਲੋੜੀਂਦੇ ਹਨ; ਵੇਖੋ [ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਦਾ ਸੈੱਟਅੱਪ](../chapter-02-ai-development/microsoft-foundry-integration.md#1-prepare-and-initialize).

## ਇੰਸਟਾਲੇਸ਼ਨ ਦੇ ਤਰੀਕੇ

### Windows

#### ਵਿਕਲਪ 1: Windows Package Manager (ਸਿਫ਼ਾਰਸ਼ ਕੀਤਾ)
```cmd
winget install microsoft.azd
```

#### ਵਿਕਲਪ 2: PowerShell ਇੰਸਟਾਲ ਸਕ੍ਰਿਪਟ
```powershell
# Useful when winget is unavailable
powershell -ex AllSigned -c "Invoke-RestMethod 'https://aka.ms/install-azd.ps1' | Invoke-Expression"
```

#### ਵਿਕਲਪ 3: Chocolatey
```cmd
choco install azd
```

#### ਵਿਕਲਪ 4: ਹੱਥੀਂ ਇੰਸਟਾਲੇਸ਼ਨ
1. ਨਵੀਨਤਮ ਰਿਲੀਜ਼ ਇੱਥੋਂ ਡਾਊਨਲੋਡ ਕਰੋ [GitHub](https://github.com/Azure/azure-dev/releases)
2. ਇੱਥੇ ਐਕਸਟ੍ਰੈਕਟ ਕਰੋ `C:\Program Files\azd\`
3. PATH ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰੋ

### macOS

#### ਵਿਕਲਪ 1: Homebrew (ਸਿਫ਼ਾਰਸ਼ ਕੀਤਾ)
```bash
brew tap azure/azd
brew install azd
```

#### ਵਿਕਲਪ 2: ਇੰਸਟਾਲ ਸਕ੍ਰਿਪਟ
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### ਵਿਕਲਪ 3: ਹੱਥੀਂ ਇੰਸਟਾਲੇਸ਼ਨ
ਆਪਣੇ macOS ਆਰਕੀਟੈਕਚਰ ਲਈ ਆਰਕਾਈਵ ਇੱਥੋਂ ਡਾਊਨਲੋਡ ਕਰੋ [ਰਿਲੀਜ਼ ਦੀਆਂ ਫ਼ਾਈਲਾਂ](https://github.com/Azure/azure-dev/releases), ਇਸਨੂੰ ਐਕਸਟ੍ਰੈਕਟ ਕਰੋ ਅਤੇ `azd` ਬਾਈਨਰੀ ਨੂੰ ਆਪਣੇ `PATH`.

### Linux

#### ਵਿਕਲਪ 1: ਇੰਸਟਾਲ ਸਕ੍ਰਿਪਟ (ਸਿਫ਼ਾਰਸ਼ ਕੀਤਾ)
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### ਵਿਕਲਪ 2: ਪੈਕੇਜ ਮੈਨੇਜਰ

**ਰਿਲੀਜ਼ ਦੀਆਂ ਫ਼ਾਈਲਾਂ ਤੋਂ ਹੱਥੀਂ ਇੰਸਟਾਲੇਸ਼ਨ:**
```bash
# Download the latest archive for your Linux architecture from:
# https://github.com/Azure/azure-dev/releases
# Then extract it and add the azd binary to your PATH.
```

### GitHub Codespaces

ਕੁਝ Codespaces ਅਤੇ dev container ਵਾਤਾਵਰਣਾਂ ਵਿੱਚ ਪਹਿਲਾਂ ਹੀ ਸ਼ਾਮਲ ਹੁੰਦਾ ਹੈ `azd`, ਪਰ ਇਹ ਗੱਲ ਮੰਨ ਲੈਣ ਦੀ ਬਜਾਏ ਇਸਦੀ ਪੁਸ਼ਟੀ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ:

```bash
azd version
```

ਜੇ `azd` ਮੌਜੂਦ ਨਹੀਂ ਹੈ, ਤਾਂ ਵਾਤਾਵਰਣ ਲਈ ਮਿਆਰੀ ਸਕ੍ਰਿਪਟ ਨਾਲ ਇਸਨੂੰ ਇੰਸਟਾਲ ਕਰੋ।

### Docker

```bash
# Run azd in a container
docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest

# Create an alias for easier use
alias azd='docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest azd'
```

ਇਹ ਅਸਥਾਈ ਕੰਟੇਨਰ ਚਲਾਉਣਾਂ ਦੇ ਵਿਚਕਾਰ ਲੌਗਇਨ ਸਥਿਤੀ ਸੰਭਾਲ ਕੇ ਨਹੀਂ ਰੱਖਦਾ। ਵਾਰ-ਵਾਰ ਡਿਪਲੌਇਮੈਂਟ ਕਰਨ ਲਈ, ਵਰਤੋ [dev container ਸੈੱਟਅੱਪ](dev-containers.md); ਕੰਟੇਨਰ ਬਿਲਡ ਲਈ ਕੰਟੇਨਰ ਦੇ ਅੰਦਰੋਂ ਪਹੁੰਚਯੋਗ Docker ਡੈਮਨ ਵੀ ਲੋੜੀਂਦਾ ਹੈ।

## ✅ ਇੰਸਟਾਲੇਸ਼ਨ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ

ਇੰਸਟਾਲੇਸ਼ਨ ਤੋਂ ਬਾਅਦ, ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ azd ਠੀਕ ਤਰ੍ਹਾਂ ਕੰਮ ਕਰ ਰਿਹਾ ਹੈ:

```bash
# Check version
azd version

# View help
azd --help

# List available templates
azd template list
```

ਉਮੀਦ ਕੀਤਾ ਆਉਟਪੁੱਟ:
```
azd version 1.x.x (commit xxxxxx)
```

**ਨੋਟ**: ਅਸਲ ਵਰਜਨ ਨੰਬਰ ਵੱਖਰਾ ਹੋ ਸਕਦਾ ਹੈ। ਨਵੀਨਤਮ ਵਰਜਨ ਲਈ ਵੇਖੋ [Azure Developer CLI ਦੀਆਂ ਰਿਲੀਜ਼ਾਂ](https://github.com/Azure/azure-dev/releases) .

**✅ ਇੰਸਟਾਲੇਸ਼ਨ ਸਫਲਤਾ ਜਾਂਚ-ਸੂਚੀ:**
- [ ] `azd version` ਬਿਨਾਂ ਕਿਸੇ ਤਰੁੱਟੀ ਦੇ ਵਰਜਨ ਨੰਬਰ ਦਿਖਾਉਂਦਾ ਹੈ
- [ ] `azd --help` ਕਮਾਂਡਾਂ ਦਾ ਦਸਤਾਵੇਜ਼ ਦਿਖਾਉਂਦਾ ਹੈ
- [ ] `azd template list` ਉਪਲਬਧ ਟੈਂਪਲੇਟ ਦਿਖਾਉਂਦਾ ਹੈ
- [ ] ਤੁਸੀਂ ਇੱਕ ਜਾਂਚ ਡਾਇਰੈਕਟਰੀ ਬਣਾ ਕੇ ਇਹ ਚਲਾ ਸਕਦੇ ਹੋ `azd init` ਸਫਲਤਾਪੂਰਵਕ

**ਜੇ ਸਾਰੀਆਂ ਜਾਂਚਾਂ ਪਾਸ ਹੋ ਜਾਂਦੀਆਂ ਹਨ, ਤਾਂ ਤੁਸੀਂ ਅੱਗੇ ਵਧਣ ਲਈ ਤਿਆਰ ਹੋ [ਤੁਹਾਡਾ ਪਹਿਲਾ ਪ੍ਰੋਜੈਕਟ](first-project.md)!**

## ਪ੍ਰਮਾਣੀਕਰਨ ਸੈੱਟਅੱਪ

### ਸ਼ੁਰੂਆਤੀਆਂ ਲਈ ਸਿਫ਼ਾਰਸ਼ੀ ਸੈੱਟਅੱਪ

AZD-ਪਹਿਲਾਂ ਕਾਰਜ-ਪ੍ਰਵਾਹਾਂ ਲਈ, ਇਸ ਨਾਲ ਸਾਈਨ ਇਨ ਕਰੋ `azd auth login`.

```bash
# Required for AZD commands such as azd up
azd auth login

# Verify AZD authentication status
azd auth login --check-status
```

Azure CLI ਸਾਈਨ-ਇਨ ਸਿਰਫ਼ ਉਦੋਂ ਵਰਤੋ ਜਦੋਂ ਤੁਸੀਂ ਚਲਾਉਣ ਦੀ ਯੋਜਨਾ ਬਣਾਉਂਦੇ ਹੋ `az` ਕੋਰਸ ਦੌਰਾਨ ਖੁਦ ਕਮਾਂਡਾਂ।

### Azure CLI ਪ੍ਰਮਾਣੀਕਰਨ (ਵਿਕਲਪਿਕ)
```bash
# Install Azure CLI if not already installed
# Windows: winget install Microsoft.AzureCLI
# macOS: brew install azure-cli
# Linux: see the Azure CLI install docs for your distribution

# Login to Azure
az login

# Verify authentication
az account show
```

### ਤੁਹਾਨੂੰ ਕਿਹੜਾ ਸਾਈਨ-ਇਨ ਤਰੀਕਾ ਵਰਤਣਾ ਚਾਹੀਦਾ ਹੈ?

- ਵਰਤੋ `azd auth login` ਜੇ ਤੁਸੀਂ ਸ਼ੁਰੂਆਤੀਆਂ ਵਾਲਾ AZD ਰਸਤਾ ਅਪਣਾ ਰਹੇ ਹੋ ਅਤੇ ਮੁੱਖ ਤੌਰ ਉੱਤੇ `azd` ਕਮਾਂਡਾਂ ਚਲਾ ਰਹੇ ਹੋ।
- ਇਹ ਵੀ ਵਰਤੋ `az login` ਜਦੋਂ ਤੁਸੀਂ Azure CLI ਕਮਾਂਡਾਂ, ਜਿਵੇਂ ਕਿ `az account show` ਚਲਾਉਣਾ ਜਾਂ ਸਰੋਤਾਂ ਦੀ ਸਿੱਧੀ ਜਾਂਚ ਕਰਨਾ ਚਾਹੁੰਦੇ ਹੋ।
- ਜੇ ਕਿਸੇ ਅਭਿਆਸ ਵਿੱਚ ਦੋਵੇਂ `azd` ਅਤੇ `az` ਕਮਾਂਡਾਂ ਸ਼ਾਮਲ ਹਨ, ਤਾਂ ਸ਼ੁਰੂ ਵਿੱਚ ਦੋਵੇਂ ਸਾਈਨ-ਇਨ ਕਮਾਂਡਾਂ ਇੱਕ ਵਾਰ ਚਲਾਓ।

### ਡਿਵਾਈਸ ਕੋਡ ਰਾਹੀਂ ਪ੍ਰਮਾਣੀਕਰਨ
ਜੇ ਤੁਸੀਂ ਹੈੱਡਲੈੱਸ ਸਿਸਟਮ ਉੱਤੇ ਹੋ ਜਾਂ ਬ੍ਰਾਊਜ਼ਰ ਨਾਲ ਸਮੱਸਿਆ ਆ ਰਹੀ ਹੈ:
```bash
azd auth login --use-device-code
```

### ਸਰਵਿਸ ਪ੍ਰਿੰਸੀਪਲ (CI/CD)
ਸਵੈਚਾਲਿਤ ਵਾਤਾਵਰਣਾਂ ਲਈ:
```bash
azd auth login \
  --client-id "<client-id>" \
  --client-secret "<client-secret>" \
  --tenant-id "<tenant-id>"
```

### ਆਪਣੇ ਪੂਰੇ ਸੈੱਟਅੱਪ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ

ਜੇ ਤੁਸੀਂ ਅਧਿਆਇ 1 ਸ਼ੁਰੂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਤੁਰੰਤ ਤਿਆਰੀ ਦੀ ਜਾਂਚ ਕਰਨਾ ਚਾਹੁੰਦੇ ਹੋ:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

## ਕੌਂਫ਼ਿਗਰੇਸ਼ਨ

### ਗਲੋਬਲ ਕੌਂਫ਼ਿਗਰੇਸ਼ਨ
```bash
# Set default subscription
azd config set defaults.subscription "<subscription-id>"

# Set default location
azd config set defaults.location eastus2

# View all configuration
azd config show
```

### ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ
ਆਪਣੀ ਸ਼ੈੱਲ ਪ੍ਰੋਫ਼ਾਈਲ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰੋ (`.bashrc`, `.zshrc`, `.profile`):
```bash
# Azure configuration
export AZURE_SUBSCRIPTION_ID="your-subscription-id"
export AZURE_LOCATION="eastus2"

# Enable diagnostics per command rather than relying on undocumented variables
azd version --debug
```

## IDE ਇੰਟੀਗ੍ਰੇਸ਼ਨ

### Visual Studio Code
Azure Developer CLI ਐਕਸਟੈਂਸ਼ਨ ਇੰਸਟਾਲ ਕਰੋ:
1. VS Code ਖੋਲ੍ਹੋ
2. Extensions ਉੱਤੇ ਜਾਓ (Ctrl+Shift+X)
3. "Azure Developer CLI" ਖੋਜੋ
4. ਐਕਸਟੈਂਸ਼ਨ ਇੰਸਟਾਲ ਕਰੋ

ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ:
- azure.yaml ਲਈ IntelliSense
- ਇੰਟੀਗ੍ਰੇਟ ਕੀਤੀਆਂ ਟਰਮੀਨਲ ਕਮਾਂਡਾਂ
- ਟੈਂਪਲੇਟ ਬ੍ਰਾਊਜ਼ ਕਰਨਾ
- ਡਿਪਲੌਇਮੈਂਟ ਦੀ ਨਿਗਰਾਨੀ

### GitHub Codespaces
ਇੱਕ ਬਣਾਓ `.devcontainer/devcontainer.json`:
```json
{
  "name": "Azure Developer CLI",
  "image": "mcr.microsoft.com/devcontainers/base:ubuntu",
  "features": {
    "ghcr.io/azure/azure-dev/azd:latest": {}
  },
  "postCreateCommand": "azd version"
}
```

### IntelliJ/JetBrains
1. Azure ਪਲੱਗਇਨ ਇੰਸਟਾਲ ਕਰੋ
2. Azure ਪ੍ਰਮਾਣ-ਪੱਤਰ ਕੌਂਫ਼ਿਗਰ ਕਰੋ
3. azd ਕਮਾਂਡਾਂ ਲਈ ਇੰਟੀਗ੍ਰੇਟ ਕੀਤਾ ਟਰਮੀਨਲ ਵਰਤੋ

## 🐛 ਇੰਸਟਾਲੇਸ਼ਨ ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

### ਆਮ ਸਮੱਸਿਆਵਾਂ

#### ਇਜਾਜ਼ਤ ਰੱਦ ਕੀਤੀ ਗਈ (Windows)
```powershell
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### PATH ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ
azd ਨੂੰ ਆਪਣੇ PATH ਵਿੱਚ ਹੱਥੀਂ ਸ਼ਾਮਲ ਕਰੋ:

**Windows:**
```cmd
setx PATH "%PATH%;C:\Program Files\azd\"
```

**macOS/Linux:**
```bash
echo 'export PATH=$PATH:/usr/local/bin' >> ~/.bashrc
source ~/.bashrc
```

#### ਨੈੱਟਵਰਕ/ਪ੍ਰੌਕਸੀ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ
```bash
# Configure standard proxy environment variables for the current Bash session
export HTTP_PROXY="http://proxy:8080"
export HTTPS_PROXY="http://proxy:8080"
# Use your organization's trusted CA configuration; do not disable TLS validation.
```

#### ਵਰਜਨ ਟਕਰਾਅ
```bash
# Remove old installations
# Windows: winget uninstall microsoft.azd
# macOS: brew uninstall azd
# Linux: remove the previous azd binary or symlink before reinstalling

# Clean configuration
rm -rf ~/.azd
```

### ਹੋਰ ਮਦਦ ਪ੍ਰਾਪਤ ਕਰੋ
```bash
# Enable debug logging
azd show --debug

# View current configuration
azd config show

# View current deployment status
azd show
```

## azd ਨੂੰ ਅੱਪਡੇਟ ਕਰਨਾ

### ਅੱਪਡੇਟ ਦੀ ਜਾਂਚ
azd ਨਵੀਂ ਰਿਲੀਜ਼ ਉਪਲਬਧ ਹੋਣ ਉੱਤੇ ਚੇਤਾਵਨੀ ਦਿੰਦਾ ਹੈ, ਅਤੇ ਤੁਸੀਂ ਆਪਣੇ ਮੌਜੂਦਾ ਬਿਲਡ ਦੀ ਪੁਸ਼ਟੀ ਇਸ ਨਾਲ ਕਰ ਸਕਦੇ ਹੋ:
```bash
azd version
```

### ਹੱਥੀਂ ਅੱਪਡੇਟ

**Windows (winget):**
```cmd
winget upgrade microsoft.azd
```

**macOS (Homebrew):**
```bash
brew upgrade azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

## 💡 ਅਕਸਰ ਪੁੱਛੇ ਜਾਂਦੇ ਸਵਾਲ

<details>
<summary><strong>azd ਅਤੇ az CLI ਵਿੱਚ ਕੀ ਫ਼ਰਕ ਹੈ?</strong></summary>

**Azure CLI (az)**: ਵੱਖ-ਵੱਖ Azure ਸਰੋਤਾਂ ਦੇ ਪ੍ਰਬੰਧਨ ਲਈ ਹੇਠਲੇ ਪੱਧਰ ਦਾ ਟੂਲ
- `az webapp create`, `az storage account create`
- ਇੱਕ ਵਾਰ ਵਿੱਚ ਇੱਕ ਸਰੋਤ
- ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਦੇ ਪ੍ਰਬੰਧਨ ਉੱਤੇ ਕੇਂਦਰਿਤ

**Azure Developer CLI (azd)**: ਪੂਰੀਆਂ ਐਪਲੀਕੇਸ਼ਨਾਂ ਦੇ ਡਿਪਲੌਇਮੈਂਟ ਲਈ ਉੱਚ-ਪੱਧਰੀ ਟੂਲ
- `azd up` ਸਾਰੇ ਸਰੋਤਾਂ ਸਮੇਤ ਪੂਰੀ ਐਪ ਡਿਪਲੌਇ ਕਰਦਾ ਹੈ
- ਟੈਂਪਲੇਟ-ਅਧਾਰਿਤ ਕਾਰਜ-ਪ੍ਰਵਾਹ
- ਵਿਕਾਸਕਾਰਾਂ ਦੀ ਉਤਪਾਦਕਤਾ ਉੱਤੇ ਕੇਂਦਰਿਤ

**ਇਹ ਦੋਵੇਂ ਸੁਤੰਤਰ ਹਨ**: azd ਮੂਲ ਰੂਪ ਵਿੱਚ ਆਪਣਾ ਪ੍ਰਮਾਣੀਕਰਨ ਵਰਤਦਾ ਹੈ। Azure CLI ਸਿਰਫ਼ ਇਹਨਾਂ ਲਈ ਇੰਸਟਾਲ ਕਰੋ ਅਤੇ ਸਾਈਨ ਇਨ ਕਰੋ `az` ਕਮਾਂਡਾਂ, ਜਾਂ ਇਸਨੂੰ ਸਪਸ਼ਟ ਤੌਰ ਉੱਤੇ ਚੁਣੋ `azd config set auth.useAzCliAuth true`.
</details>

<details>
<summary><strong>ਕੀ ਮੈਂ ਮੌਜੂਦਾ Azure ਸਰੋਤਾਂ ਨਾਲ azd ਵਰਤ ਸਕਦਾ ਹਾਂ?</strong></summary>

ਹਾਂ! ਤੁਸੀਂ ਇਹ ਕਰ ਸਕਦੇ ਹੋ:
1. ਮੌਜੂਦਾ ਸਰੋਤਾਂ ਨੂੰ azd ਵਾਤਾਵਰਣਾਂ ਵਿੱਚ ਇੰਪੋਰਟ ਕਰੋ
2. ਆਪਣੇ Bicep ਟੈਂਪਲੇਟਾਂ ਵਿੱਚ ਮੌਜੂਦਾ ਸਰੋਤਾਂ ਦੇ ਹਵਾਲੇ ਦਿਓ
3. ਮੌਜੂਦਾ ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਦੇ ਨਾਲ ਨਵੇਂ ਡਿਪਲੌਇਮੈਂਟਾਂ ਲਈ azd ਵਰਤੋ

ਵੇਖੋ [ਕੌਂਫ਼ਿਗਰੇਸ਼ਨ ਗਾਈਡ](../chapter-03-configuration/configuration.md) ਵੇਰਵਿਆਂ ਲਈ।
</details>

<details>
<summary><strong>ਕੀ azd Azure Government ਜਾਂ Azure China ਨਾਲ ਕੰਮ ਕਰਦਾ ਹੈ?</strong></summary>

ਹਾਂ, ਕਲਾਊਡ ਕੌਂਫ਼ਿਗਰ ਕਰੋ:
```bash
# Azure Government (azd)
azd config set cloud.name AzureUSGovernment
azd auth login

# Azure China (alternative)
azd config set cloud.name AzureChinaCloud
azd auth login
```

ਜੇ ਤੁਸੀਂ Azure CLI ਵੀ ਵਰਤਦੇ ਹੋ, ਤਾਂ ਇਸਨੂੰ `az cloud set --name ...` ਵੱਖਰੇ ਤੌਰ ਉੱਤੇ ਕੌਂਫ਼ਿਗਰ ਕਰੋ। ਟੈਂਪਲੇਟ ਸੇਵਾਵਾਂ ਅਤੇ ਮਾਡਲਾਂ ਦੀ ਉਪਲਬਧਤਾ ਕਲਾਊਡ ਅਨੁਸਾਰ ਵੱਖਰੀ ਹੁੰਦੀ ਹੈ।
</details>

<details>
<summary><strong>ਕੀ ਮੈਂ CI/CD ਪਾਈਪਲਾਈਨਾਂ ਵਿੱਚ azd ਵਰਤ ਸਕਦਾ ਹਾਂ?</strong></summary>

ਬਿਲਕੁਲ! azd ਸਵੈਚਾਲਨ ਲਈ ਬਣਾਇਆ ਗਿਆ ਹੈ:
- GitHub Actions ਇੰਟੀਗ੍ਰੇਸ਼ਨ
- Azure DevOps ਸਹਿਯੋਗ
- ਸਰਵਿਸ ਪ੍ਰਿੰਸੀਪਲ ਪ੍ਰਮਾਣੀਕਰਨ
- ਗੈਰ-ਇੰਟਰਐਕਟਿਵ ਮੋਡ

ਵੇਖੋ [ਡਿਪਲੌਇਮੈਂਟ ਗਾਈਡ](../chapter-04-infrastructure/deployment-guide.md) CI/CD ਕਾਰਜ-ਪ੍ਰਵਾਹਾਂ ਲਈ।
</details>

<details>
<summary><strong>azd ਵਰਤਣ ਦਾ ਖ਼ਰਚਾ ਕਿੰਨਾ ਹੈ?</strong></summary>

azd ਖੁਦ **ਪੂਰੀ ਤਰ੍ਹਾਂ ਮੁਫ਼ਤ** ਅਤੇ ਓਪਨ-ਸੋਰਸ ਹੈ। ਤੁਸੀਂ ਸਿਰਫ਼ ਇਹਨਾਂ ਲਈ ਭੁਗਤਾਨ ਕਰਦੇ ਹੋ:
- ਤੁਹਾਡੇ ਡਿਪਲੌਇ ਕੀਤੇ Azure ਸਰੋਤ
- Azure ਦੀ ਵਰਤੋਂ ਦਾ ਖ਼ਰਚਾ (ਕੰਪਿਊਟ, ਸਟੋਰੇਜ ਆਦਿ)

ਵਰਤੋ `azd provision --preview` ਪ੍ਰਸਤਾਵਿਤ ਸਰੋਤਾਂ ਦੀ ਜਾਂਚ ਕਰਨ ਲਈ, ਫਿਰ ਉਹਨਾਂ ਦੇ ਖ਼ਰਚੇ ਦਾ ਅੰਦਾਜ਼ਾ ਇਸ ਨਾਲ ਲਗਾਓ [Azure ਕੀਮਤ ਕੈਲਕੁਲੇਟਰ](https://azure.microsoft.com/pricing/calculator/). ਪ੍ਰੀਵਿਊ ਕੀਮਤਾਂ ਦੀ ਗਣਨਾ ਨਹੀਂ ਕਰਦਾ।
</details>

## ਅਗਲੇ ਕਦਮ

1. **ਪ੍ਰਮਾਣੀਕਰਨ ਪੂਰਾ ਕਰੋ**: ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਤੁਸੀਂ ਆਪਣੀ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਤੱਕ ਪਹੁੰਚ ਕਰ ਸਕਦੇ ਹੋ
2. **ਆਪਣਾ ਪਹਿਲਾ ਡਿਪਲੌਇਮੈਂਟ ਅਜ਼ਮਾਓ**: ਇਸ ਦੀ ਪਾਲਣਾ ਕਰੋ [ਪਹਿਲੇ ਪ੍ਰੋਜੈਕਟ ਦੀ ਗਾਈਡ](first-project.md)
3. **ਟੈਂਪਲੇਟ ਵੇਖੋ**: ਉਪਲਬਧ ਟੈਂਪਲੇਟ ਇੱਥੇ ਬ੍ਰਾਊਜ਼ ਕਰੋ `azd template list`
4. **ਆਪਣਾ IDE ਕੌਂਫ਼ਿਗਰ ਕਰੋ**: ਆਪਣਾ ਵਿਕਾਸ ਵਾਤਾਵਰਣ ਸੈੱਟ ਅੱਪ ਕਰੋ

## ਸਹਾਇਤਾ

ਜੇ ਤੁਹਾਨੂੰ ਸਮੱਸਿਆਵਾਂ ਆਉਂਦੀਆਂ ਹਨ:
- [ਅਧਿਕਾਰਤ ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [ਸਮੱਸਿਆਵਾਂ ਦੀ ਰਿਪੋਰਟ ਕਰੋ](https://github.com/Azure/azure-dev/issues)
- [ਭਾਈਚਾਰੇ ਦੀਆਂ ਚਰਚਾਵਾਂ](https://github.com/Azure/azure-dev/discussions)
- [Azure ਸਹਾਇਤਾ](https://azure.microsoft.com/support/)
- [**Azure Agent Skills**](https://skills.sh/microsoft/github-copilot-for-azure) - ਆਪਣੇ ਐਡੀਟਰ ਵਿੱਚ ਹੀ Azure ਕਮਾਂਡਾਂ ਬਾਰੇ ਮਾਰਗਦਰਸ਼ਨ ਪ੍ਰਾਪਤ ਕਰੋ `npx skills add microsoft/github-copilot-for-azure`

---

**ਅਧਿਆਇ ਨੈਵੀਗੇਸ਼ਨ:**
- **📚 ਕੋਰਸ ਦਾ ਮੁੱਖ ਪੰਨਾ**: [ਸ਼ੁਰੂਆਤੀਆਂ ਲਈ AZD](../../README.md)
- **📖 ਮੌਜੂਦਾ ਅਧਿਆਇ**: ਅਧਿਆਇ 1 - ਬੁਨਿਆਦ ਅਤੇ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ
- **⬅️ ਪਿਛਲਾ**: [AZD ਦੀਆਂ ਬੁਨਿਆਦੀ ਗੱਲਾਂ](azd-basics.md) 
- **➡️ ਅਗਲਾ**: [ਤੁਹਾਡਾ ਪਹਿਲਾ ਪ੍ਰੋਜੈਕਟ](first-project.md)
- **🚀 ਅਗਲਾ ਅਧਿਆਇ**: [ਅਧਿਆਇ 2: AI-ਪਹਿਲਾਂ ਵਿਕਾਸ](../chapter-02-ai-development/microsoft-foundry-integration.md)

**✅ ਇੰਸਟਾਲੇਸ਼ਨ ਪੂਰੀ ਹੋਈ!** ਅੱਗੇ ਵਧੋ [ਤੁਹਾਡਾ ਪਹਿਲਾ ਪ੍ਰੋਜੈਕਟ](first-project.md) azd ਨਾਲ ਬਣਾਉਣਾ ਸ਼ੁਰੂ ਕਰਨ ਲਈ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->