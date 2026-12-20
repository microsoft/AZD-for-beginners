# ਤੁਹਾਡਾ ਪਹਿਲਾ ਪ੍ਰੋਜੈਕਟ - ਵਿਹਾਰਕ ਟਿਊਟੋਰਿਅਲ

**ਅਧਿਆਇ ਨੈਵੀਗੇਸ਼ਨ:**
- **📚 ਕੋਰਸ ਦਾ ਮੁੱਖ ਪੰਨਾ**: [ਸ਼ੁਰੂਆਤੀ ਲੋਕਾਂ ਲਈ AZD](../../README.md)
- **📖 ਮੌਜੂਦਾ ਅਧਿਆਇ**: ਅਧਿਆਇ 1 - ਬੁਨਿਆਦ ਅਤੇ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ
- **⬅️ ਪਿਛਲਾ**: [ਇੰਸਟਾਲੇਸ਼ਨ ਅਤੇ ਸੈੱਟਅੱਪ](installation.md)
- **➡️ ਅਗਲਾ**: [ਆਪਣੀ ਐਪ ਲਿਆਓ](bring-your-own-app.md)
- **🚀 ਅਗਲਾ ਅਧਿਆਇ**: [ਅਧਿਆਇ 2: AI-ਪਹਿਲਾਂ ਵਿਕਾਸ](../chapter-02-ai-development/microsoft-foundry-integration.md)

## ਜਾਣ-ਪਛਾਣ

ਆਪਣੇ ਪਹਿਲੇ Azure Developer CLI ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਤੁਹਾਡਾ ਸਵਾਗਤ ਹੈ! ਤੁਸੀਂ React ਫਰੰਟਐਂਡ, Node.js API ਅਤੇ Azure Cosmos DB ਵਾਲੀ ਟੂ-ਡੂ ਐਪਲੀਕੇਸ਼ਨ ਡਿਪਲੌਇ ਕਰੋਗੇ। ਟੈਂਪਲੇਟ ਆਪਣਾ ਇਤਿਹਾਸਕ ਨਾਮ `todo-nodejs-mongo`ਬਰਕਰਾਰ ਰੱਖਦਾ ਹੈ; ਇਸਦਾ ਮੌਜੂਦਾ ਬੁਨਿਆਦੀ ਢਾਂਚਾ NoSQL ਲਈ Cosmos DB ਵਰਤਦਾ ਹੈ, ਇਸ ਲਈ ਡਾਊਨਲੋਡ ਕੀਤੀ README ਦੀ ਜਾਂਚ ਕਰੋ ਅਤੇ `infra/` ਨਾਮ ਦੇ ਆਧਾਰ ’ਤੇ ਡਾਟਾਬੇਸ API ਬਾਰੇ ਅਨੁਮਾਨ ਨਾ ਲਗਾਓ।

> ਦੀ ਸਮੀਖਿਆ ਕੀਤੀ ਗਈ `azd 1.37.2` ਅਤੇ ਨਵੰਬਰ 2026 ਵਿੱਚ ਜਨਤਕ ਟੈਂਪਲੇਟ ਦੀ। ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਉਦਾਹਰਨਾਂ Bash ਵਰਤਦੀਆਂ ਹਨ; JSON ਕੱਢਣ ਲਈ `jq`ਦੀ ਵੀ ਲੋੜ ਹੈ। Azure ਡਿਪਲੌਇਮੈਂਟਾਂ ਲਈ ਖਰਚਾ ਲੱਗਦਾ ਹੈ ਅਤੇ ਇਸ ਸਮੀਖਿਆ ਦੌਰਾਨ ਇਹਨਾਂ ਨੂੰ ਚਲਾਇਆ ਨਹੀਂ ਗਿਆ।

> **ਪੁਰਾਣੇ ਟੈਂਪਲੇਟ ਬਾਰੇ ਸੂਚਨਾ (2026-12-10):** ਬਾਹਰੀ `todo-*` ਰਿਪੋਜ਼ਟਰੀਆਂ
> ਇਸ ਇਤਿਹਾਸਕ ਵਾਕਥਰੂ ਵਿੱਚ ਵਰਤੀਆਂ ਗਈਆਂ ਹੁਣ ਆਰਕਾਈਵ ਕੀਤੀਆਂ ਜਾ ਚੁੱਕੀਆਂ ਹਨ। ਉਹਨਾਂ ਦੀ ਨਿਰਭਰਤਾ/ਰਨਟਾਈਮ
> ਅਨੁਕੂਲਤਾ ਦੀ ਇਸ ਕੋਰਸ ਦੇ ਮੌਜੂਦਾ ਨਮੂਨਾ ਟੈਸਟਾਂ ਰਾਹੀਂ ਪੁਸ਼ਟੀ ਨਹੀਂ ਕੀਤੀ ਗਈ। ਪਹਿਲੀ ਡਿਪਲੌਇਮੈਂਟ ਲਈ, ਜਿਸਦੀ
> ਦੇਖਭਾਲ ਜਾਰੀ ਹੈ, ਇਹਨਾਂ ਹਦਾਇਤਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ:
> [ਸਥਾਨਕ Flask API ਵਾਕਥਰੂ](../../examples/container-app/simple-flask-api/README.md).
> ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਪੁਰਾਣੀਆਂ ਟੈਂਪਲੇਟ ਕਮਾਂਡਾਂ ਨੂੰ ਮੌਜੂਦਾ ਸਿਫ਼ਾਰਸ਼ੀ ਤਰੀਕਾ ਨਾ ਸਮਝੋ।

## ਸਿੱਖਣ ਦੇ ਟੀਚੇ

ਇਸ ਟਿਊਟੋਰਿਅਲ ਨੂੰ ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ:
- ਟੈਂਪਲੇਟਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ azd ਪ੍ਰੋਜੈਕਟ ਸ਼ੁਰੂ ਕਰਨ ਦੀ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਮਾਹਰ ਹੋਵੋਗੇ
- Azure Developer CLI ਪ੍ਰੋਜੈਕਟ ਦੀ ਬਣਤਰ ਅਤੇ ਸੰਰਚਨਾ ਫ਼ਾਈਲਾਂ ਨੂੰ ਸਮਝੋਗੇ
- ਬੁਨਿਆਦੀ ਢਾਂਚਾ ਤਿਆਰ ਕਰਨ ਸਮੇਤ Azure ’ਤੇ ਐਪਲੀਕੇਸ਼ਨ ਦੀ ਪੂਰੀ ਡਿਪਲੌਇਮੈਂਟ ਕਰੋਗੇ
- ਐਪਲੀਕੇਸ਼ਨ ਅੱਪਡੇਟ ਅਤੇ ਮੁੜ-ਡਿਪਲੌਇਮੈਂਟ ਦੀਆਂ ਰਣਨੀਤੀਆਂ ਲਾਗੂ ਕਰੋਗੇ
- ਵਿਕਾਸ ਅਤੇ ਸਟੇਜਿੰਗ ਲਈ ਕਈ ਵਾਤਾਵਰਣਾਂ ਦਾ ਪ੍ਰਬੰਧ ਕਰੋਗੇ
- ਸਰੋਤਾਂ ਦੀ ਸਫ਼ਾਈ ਅਤੇ ਲਾਗਤ ਪ੍ਰਬੰਧਨ ਦੇ ਤਰੀਕੇ ਅਪਣਾਓਗੇ

## ਸਿੱਖਣ ਦੇ ਨਤੀਜੇ

ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:
- ਟੈਂਪਲੇਟਾਂ ਤੋਂ azd ਪ੍ਰੋਜੈਕਟਾਂ ਨੂੰ ਸੁਤੰਤਰ ਤੌਰ ’ਤੇ ਸ਼ੁਰੂ ਅਤੇ ਸੰਰਚਿਤ ਕਰਨਾ
- azd ਪ੍ਰੋਜੈਕਟ ਦੀਆਂ ਬਣਤਰਾਂ ਵਿੱਚ ਪ੍ਰਭਾਵਸ਼ਾਲੀ ਢੰਗ ਨਾਲ ਨੈਵੀਗੇਟ ਅਤੇ ਸੋਧ ਕਰਨਾ
- ਇੱਕੋ ਕਮਾਂਡ ਨਾਲ ਪੂਰੀ-ਸਟੈਕ ਐਪਲੀਕੇਸ਼ਨਾਂ ਨੂੰ Azure ’ਤੇ ਡਿਪਲੌਇ ਕਰਨਾ
- ਆਮ ਡਿਪਲੌਇਮੈਂਟ ਸਮੱਸਿਆਵਾਂ ਅਤੇ ਪ੍ਰਮਾਣੀਕਰਨ ਦੀਆਂ ਦਿੱਕਤਾਂ ਦਾ ਹੱਲ ਕਰਨਾ
- ਡਿਪਲੌਇਮੈਂਟ ਦੇ ਵੱਖ-ਵੱਖ ਪੜਾਵਾਂ ਲਈ ਕਈ Azure ਵਾਤਾਵਰਣਾਂ ਦਾ ਪ੍ਰਬੰਧ ਕਰਨਾ
- ਐਪਲੀਕੇਸ਼ਨ ਅੱਪਡੇਟਾਂ ਲਈ ਲਗਾਤਾਰ ਡਿਪਲੌਇਮੈਂਟ ਵਰਕਫ਼ਲੋ ਲਾਗੂ ਕਰਨਾ

## ਸ਼ੁਰੂਆਤ ਕਰੋ

### ਪੂਰਵ-ਲੋੜਾਂ ਦੀ ਜਾਂਚ-ਸੂਚੀ
- ✅ Azure Developer CLI ਇੰਸਟਾਲ ਹੈ ([ਇੰਸਟਾਲੇਸ਼ਨ ਗਾਈਡ](installation.md))
- ✅ AZD ਪ੍ਰਮਾਣੀਕਰਨ ਪੂਰਾ ਹੋਇਆ ਹੈ `azd auth login`
- ✅ ਤੁਹਾਡੇ ਸਿਸਟਮ ’ਤੇ Git ਇੰਸਟਾਲ ਹੈ
- ✅ Node.js 22 LTS (ਜਾਂ ਡਾਊਨਲੋਡ ਕੀਤੇ ਟੈਂਪਲੇਟ ਲਈ ਲੋੜੀਂਦਾ ਸਮਰਥਿਤ ਸੰਸਕਰਣ)
- ✅ Visual Studio Code (ਸਿਫ਼ਾਰਸ਼ ਕੀਤਾ ਜਾਂਦਾ ਹੈ)

ਅੱਗੇ ਵਧਣ ਤੋਂ ਪਹਿਲਾਂ, ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਤੋਂ ਸੈੱਟਅੱਪ ਵੈਲੀਡੇਟਰ ਚਲਾਓ:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### ਆਪਣੇ ਸੈੱਟਅੱਪ ਦੀ ਜਾਂਚ ਕਰੋ
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### ਵਿਕਲਪਿਕ Azure CLI ਪ੍ਰਮਾਣੀਕਰਨ ਦੀ ਜਾਂਚ ਕਰੋ

```bash
az account show
```

### Node.js ਸੰਸਕਰਣ ਦੀ ਜਾਂਚ ਕਰੋ
```bash
node --version
```

## ਕਦਮ 1: ਟੈਂਪਲੇਟ ਚੁਣੋ ਅਤੇ ਸ਼ੁਰੂ ਕਰੋ

ਆਓ, ਇੱਕ ਪ੍ਰਸਿੱਧ ਟੂ-ਡੂ ਐਪਲੀਕੇਸ਼ਨ ਟੈਂਪਲੇਟ ਨਾਲ ਸ਼ੁਰੂ ਕਰੀਏ, ਜਿਸ ਵਿੱਚ React ਫਰੰਟਐਂਡ ਅਤੇ Node.js API ਬੈਕਐਂਡ ਸ਼ਾਮਲ ਹਨ।

```bash
# Browse available templates
azd template list

# Initialize the todo app template
mkdir my-first-azd-app
cd my-first-azd-app
azd init --template todo-nodejs-mongo .

# Follow the prompts:
# - Enter an environment name: "dev"
# - Choose a subscription (if you have multiple)
# - Choose a region: "East US 2" (or your preferred region)
```

### ਹੁਣੇ ਕੀ ਹੋਇਆ?
- ਟੈਂਪਲੇਟ ਕੋਡ ਤੁਹਾਡੀ ਸਥਾਨਕ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਡਾਊਨਲੋਡ ਕੀਤਾ
- ਸੇਵਾ ਪਰਿਭਾਸ਼ਾਵਾਂ ਵਾਲੀ `azure.yaml` ਫ਼ਾਈਲ ਬਣਾਈ
- ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਦਾ ਕੋਡ `infra/` ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਸੈੱਟ ਕੀਤਾ
- ਵਾਤਾਵਰਣ ਸੰਰਚਨਾ ਬਣਾਈ

## ਕਦਮ 2: ਪ੍ਰੋਜੈਕਟ ਦੀ ਬਣਤਰ ਵੇਖੋ

ਆਓ, ਵੇਖੀਏ ਕਿ azd ਨੇ ਸਾਡੇ ਲਈ ਕੀ ਬਣਾਇਆ ਹੈ:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

ਤੁਹਾਨੂੰ ਇਹ ਦਿਸਣਾ ਚਾਹੀਦਾ ਹੈ:
```
my-first-azd-app/
├── .azure/
│   ├── config.json              # Selected local environment
│   └── dev/                     # Environment-specific files
├── .devcontainer/               # Development container config
├── .github/workflows/           # GitHub Actions CI/CD
├── .vscode/                     # VS Code settings
├── infra/                       # Infrastructure as code (Bicep)
│   ├── main.bicep              # Main infrastructure template
│   ├── main.parameters.json     # Parameters for deployment
│   └── app/                    # Application infrastructure modules
├── src/
│   ├── api/                    # Node.js backend API
│   │   ├── src/               # API source code
│   │   └── package.json       # Node.js dependencies
│   └── web/                   # React frontend
│       ├── src/               # React source code
│       └── package.json       # React dependencies
├── azure.yaml                  # azd project configuration
└── README.md                   # Project documentation
```

### ਸਮਝਣ ਲਈ ਮੁੱਖ ਫ਼ਾਈਲਾਂ

**azure.yaml** - ਤੁਹਾਡੇ azd ਪ੍ਰੋਜੈਕਟ ਦਾ ਕੇਂਦਰ:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਦੀ ਪਰਿਭਾਸ਼ਾ:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## ਕਦਮ 3: ਆਪਣੇ ਪ੍ਰੋਜੈਕਟ ਨੂੰ ਅਨੁਕੂਲਿਤ ਕਰੋ (ਵਿਕਲਪਿਕ)

ਡਿਪਲੌਇ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ, ਤੁਸੀਂ ਐਪਲੀਕੇਸ਼ਨ ਨੂੰ ਅਨੁਕੂਲਿਤ ਕਰ ਸਕਦੇ ਹੋ:

### ਫਰੰਟਐਂਡ ਵਿੱਚ ਸੋਧ ਕਰੋ
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

ਇੱਕ ਸਧਾਰਨ ਤਬਦੀਲੀ ਕਰੋ:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਸੰਰਚਿਤ ਕਰੋ
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

ਇਹ ਦੋ ਕਸਟਮ ਮੁੱਲ ਸਿਰਫ਼ ਸਥਾਨਕ ਸਟੋਰੇਜ ਦਿਖਾਉਂਦੇ ਹਨ। ਮੂਲ ਟੈਂਪਲੇਟ ਇਹਨਾਂ ਦੀ ਵਰਤੋਂ `WEBSITE_TITLE` ਜਾਂ `API_VERSION`ਨਹੀਂ ਕਰਦਾ, ਇਸ ਲਈ ਇਹ ਐਪ ਨੂੰ ਨਹੀਂ ਬਦਲਦੇ। ਉੱਪਰ ਦਿੱਤਾ ਸਪਸ਼ਟ ਸਰੋਤ-ਕੋਡ ਬਦਲਾਅ ਦਿਖਾਇਆ ਗਿਆ ਸਿਰਲੇਖ ਬਦਲਦਾ ਹੈ।

## ਕਦਮ 4: Azure ’ਤੇ ਡਿਪਲੌਇ ਕਰੋ

ਹੁਣ ਰੋਮਾਂਚਕ ਹਿੱਸਾ—ਸਭ ਕੁਝ Azure ’ਤੇ ਡਿਪਲੌਇ ਕਰੋ!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### ਡਿਪਲੌਇਮੈਂਟ ਦੌਰਾਨ ਕੀ ਹੋ ਰਿਹਾ ਹੈ?

ਵਰਕਫ਼ਲੋ ਬੁਨਿਆਦੀ ਢਾਂਚਾ ਤਿਆਰ ਕਰਦਾ ਹੈ ਅਤੇ/ਕੋਡ ਨੂੰ ਪੈਕੇਜ ਕਰਕੇ ਡਿਪਲੌਇ ਕਰਦਾ ਹੈ। ਸਹੀ ਕ੍ਰਮ ਨੂੰ `workflows.up` ਵਿੱਚ `azure.yaml`ਰਾਹੀਂ ਅਨੁਕੂਲਿਤ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ; ਇਹ ਟੈਂਪਲੇਟ ਪਹਿਲਾਂ ਪ੍ਰੋਵਿਜ਼ਨ ਅਤੇ ਫਿਰ ਡਿਪਲੌਇ ਕਰਦਾ ਹੈ। ਹਰ ਟੈਂਪਲੇਟ ਵਿੱਚ ਪੜਾਵਾਂ ਦਾ ਇੱਕੋ ਜਿਹਾ ਕ੍ਰਮ ਹੋਵੇਗਾ, ਇਹ ਨਾ ਮੰਨੋ।

### ਉਮੀਦਿਤ ਨਤੀਜਾ
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## ਕਦਮ 5: ਆਪਣੀ ਐਪਲੀਕੇਸ਼ਨ ਦੀ ਜਾਂਚ ਕਰੋ

### ਆਪਣੀ ਐਪਲੀਕੇਸ਼ਨ ਖੋਲ੍ਹੋ
ਡਿਪਲੌਇਮੈਂਟ ਦੇ ਨਤੀਜੇ ਵਿੱਚ ਦਿੱਤੇ URL ’ਤੇ ਕਲਿੱਕ ਕਰੋ, ਜਾਂ ਕਿਸੇ ਵੀ ਸਮੇਂ ਇਹ ਪ੍ਰਾਪਤ ਕਰੋ:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### ਟੂ-ਡੂ ਐਪ ਦੀ ਜਾਂਚ ਕਰੋ
1. **ਟੂ-ਡੂ ਆਈਟਮ ਸ਼ਾਮਲ ਕਰੋ** - "Add Todo" ’ਤੇ ਕਲਿੱਕ ਕਰੋ ਅਤੇ ਕੋਈ ਕੰਮ ਦਰਜ ਕਰੋ
2. **ਪੂਰਾ ਹੋਇਆ ਨਿਸ਼ਾਨ ਲਗਾਓ** - ਪੂਰੇ ਹੋਏ ਕੰਮਾਂ ’ਤੇ ਨਿਸ਼ਾਨ ਲਗਾਓ
3. **ਆਈਟਮਾਂ ਮਿਟਾਓ** - ਉਹ ਟੂ-ਡੂ ਹਟਾਓ ਜਿਨ੍ਹਾਂ ਦੀ ਹੁਣ ਲੋੜ ਨਹੀਂ

### ਆਪਣੀ ਐਪਲੀਕੇਸ਼ਨ ਦੀ ਨਿਗਰਾਨੀ ਕਰੋ
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ ਆਪਣੀ ਡਿਪਲੌਇਮੈਂਟ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ

ਅੱਗੇ ਵਧਣ ਤੋਂ ਪਹਿਲਾਂ, ਇਹ ਛੋਟੀ ਜਾਂਚ-ਸੂਚੀ ਵੇਖੋ ਕਿ ਸਭ ਕੁਝ ਸੱਚਮੁੱਚ ਕੰਮ ਕਰਦਾ ਹੈ—ਇਹ ਨਾ ਮੰਨੋ ਕਿ "ਡਿਪਲੌਇਮੈਂਟ ਸਫ਼ਲ ਹੋਈ" ਦਾ ਮਤਲਬ "ਐਪ ਕੰਮ ਕਰਦੀ ਹੈ" ਵੀ ਹੈ:

```bash
# 1. Confirm the endpoint exists and is reachable
azd show

# 2. Smoke-test the endpoint (expects HTTP 200)
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
curl --fail --show-error --location "$WEB_URL"

# 3. Test the API's actual list route (the template has no /health route)
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail --show-error "$API_URL/lists"
```

**ਡਿਪਲੌਇਮੈਂਟ ਦੀ ਪੁਸ਼ਟੀ ਤਦ ਹੁੰਦੀ ਹੈ ਜਦੋਂ:**
- ✅ `azd show` ਪਹੁੰਚਯੋਗ ਐਂਡਪੌਇੰਟ URL ਦਿਖਾਉਂਦਾ ਹੈ
- ✅ URL ਬਿਨਾਂ ਕਿਸੇ ਗ਼ਲਤੀ ਦੇ ਤੁਹਾਡੇ ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਖੁੱਲ੍ਹਦਾ ਹੈ
- ✅ ਮੁੱਖ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਕੰਮ ਕਰਦੀਆਂ ਹਨ (ਸ਼ਾਮਲ ਕਰਨਾ/ਪੂਰਾ ਕਰਨਾ/ਟੂ-ਡੂ ਮਿਟਾਉਣਾ)
- ✅ `azd monitor --logs` ਬਿਨਾਂ ਕਿਸੇ ਅਣਚਾਹੀ ਗ਼ਲਤੀ ਦੇ ਆਉਣ ਵਾਲੀਆਂ ਬੇਨਤੀਆਂ ਦਿਖਾਉਂਦਾ ਹੈ

ਜੇ ਕੋਈ ਜਾਂਚ ਅਸਫ਼ਲ ਰਹੇ, ਤਾਂ ਇੱਥੇ ਜਾਓ: [ਅਧਿਆਇ 7: ਸਮੱਸਿਆ-ਨਿਵਾਰਣ](../chapter-07-troubleshooting/README.md).

## ਕਦਮ 6: ਬਦਲਾਅ ਕਰੋ ਅਤੇ ਮੁੜ-ਡਿਪਲੌਇ ਕਰੋ

ਆਓ, ਇੱਕ ਬਦਲਾਅ ਕਰੀਏ ਅਤੇ ਵੇਖੀਏ ਕਿ ਇਸਨੂੰ ਅੱਪਡੇਟ ਕਰਨਾ ਕਿੰਨਾ ਸੌਖਾ ਹੈ:

### API ਵਿੱਚ ਸੋਧ ਕਰੋ
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

ਇੱਕ ਕਸਟਮ ਜਵਾਬ ਹੈਡਰ ਸ਼ਾਮਲ ਕਰੋ:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### ਸਿਰਫ਼ ਕੋਡ ਦੇ ਬਦਲਾਅ ਡਿਪਲੌਇ ਕਰੋ
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## ਕਦਮ 7: ਕਈ ਵਾਤਾਵਰਣਾਂ ਦਾ ਪ੍ਰਬੰਧ ਕਰੋ

ਪ੍ਰੋਡਕਸ਼ਨ ਤੋਂ ਪਹਿਲਾਂ ਤਬਦੀਲੀਆਂ ਦੀ ਜਾਂਚ ਕਰਨ ਲਈ ਸਟੇਜਿੰਗ ਵਾਤਾਵਰਣ ਬਣਾਓ:

```bash
# Create a new staging environment
azd env new staging

# Deploy to staging
azd up

# Switch back to dev environment
azd env select dev

# List all environments
azd env list
```

### ਵਾਤਾਵਰਣਾਂ ਦੀ ਤੁਲਨਾ
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## ਕਦਮ 8: ਸਰੋਤਾਂ ਦੀ ਸਫ਼ਾਈ ਕਰੋ

ਜਦੋਂ ਤੁਸੀਂ ਪ੍ਰਯੋਗ ਕਰਨਾ ਪੂਰਾ ਕਰ ਲਵੋ, ਤਾਂ ਲਗਾਤਾਰ ਖਰਚਿਆਂ ਤੋਂ ਬਚਣ ਲਈ ਸਫ਼ਾਈ ਕਰੋ:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## ਰਵਾਇਤੀ ਐਪ ਬਨਾਮ AI-ਸੰਚਾਲਿਤ ਐਪ: ਇੱਕੋ ਵਰਕਫ਼ਲੋ

ਤੁਸੀਂ ਹੁਣੇ ਇੱਕ ਰਵਾਇਤੀ ਵੈੱਬ ਐਪਲੀਕੇਸ਼ਨ ਡਿਪਲੌਇ ਕੀਤੀ ਹੈ। ਪਰ ਜੇ ਤੁਸੀਂ ਇਸਦੀ ਥਾਂ AI-ਸੰਚਾਲਿਤ ਐਪ—ਜਿਵੇਂ ਕਿ Microsoft Foundry Models ਨਾਲ ਚੱਲਣ ਵਾਲੀ ਚੈਟ ਐਪਲੀਕੇਸ਼ਨ—ਡਿਪਲੌਇ ਕਰਨੀ ਚਾਹੋ ਤਾਂ?

ਚੰਗੀ ਖ਼ਬਰ: **ਵਰਕਫ਼ਲੋ ਬਿਲਕੁਲ ਇੱਕੋ ਜਿਹਾ ਹੈ.**

| ਕਦਮ | ਰਵਾਇਤੀ ਟੂ-ਡੂ ਐਪ | AI ਚੈਟ ਐਪ |
|------|-----------------|-------------|
| ਸ਼ੁਰੂ ਕਰੋ (ਖਾਲੀ ਡਾਇਰੈਕਟਰੀ) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| ਪ੍ਰਮਾਣਿਤ ਕਰੋ | `azd auth login` | `azd auth login` |
| ਡਿਪਲੌਇ ਕਰੋ | `azd up` | `azd up` |
| ਨਿਗਰਾਨੀ ਕਰੋ | `azd monitor` | `azd monitor` |
| ਸਫ਼ਾਈ ਕਰੋ | `azd down --force --purge` | `azd down --force --purge` |

ਜੀਵਨ-ਚੱਕਰ ਦੀਆਂ ਕਮਾਂਡਾਂ ਇੱਕੋ ਜਿਹੀਆਂ ਹਨ, ਪਰ ਪੂਰਵ-ਲੋੜਾਂ ਵੱਖਰੀਆਂ ਹਨ। AI ਟੈਂਪਲੇਟ ਲਈ ਮਾਡਲ ਦੀ ਪਹੁੰਚ, ਖੇਤਰੀ ਕੋਟਾ, ਡਾਟਾ ਇੰਜੈਸ਼ਨ ਅਤੇ ਵਾਧੂ ਸੰਰਚਨਾ ਦੀ ਲੋੜ ਹੋ ਸਕਦੀ ਹੈ। ਡਿਪਲੌਇਮੈਂਟ ਤੋਂ ਪਹਿਲਾਂ ਇਸਦੀ README ਪੜ੍ਹੋ; `azd up` ਗੁੰਮ ਅਨੁਮਤੀਆਂ ਜਾਂ ਕੋਟਾ ਮੁਹੱਈਆ ਨਹੀਂ ਕਰ ਸਕਦਾ।

ਇਹ azd ਦਾ ਮੁੱਖ ਸਿਧਾਂਤ ਹੈ: **ਇੱਕ ਵਰਕਫ਼ਲੋ, ਕੋਈ ਵੀ ਵਰਕਲੋਡ.** ਇਸ ਟਿਊਟੋਰਿਅਲ ਵਿੱਚ ਤੁਸੀਂ ਜਿਹੜੇ ਹੁਨਰ ਅਜ਼ਮਾਏ—ਸ਼ੁਰੂ ਕਰਨਾ, ਡਿਪਲੌਇ ਕਰਨਾ, ਨਿਗਰਾਨੀ ਕਰਨਾ, ਮੁੜ-ਡਿਪਲੌਇ ਕਰਨਾ ਅਤੇ ਸਫ਼ਾਈ ਕਰਨਾ—ਉਹ AI ਐਪਲੀਕੇਸ਼ਨਾਂ ਅਤੇ ਏਜੰਟਾਂ ’ਤੇ ਵੀ ਉਤਨੇ ਹੀ ਲਾਗੂ ਹੁੰਦੇ ਹਨ।

---

## ਤੁਸੀਂ ਕੀ ਸਿੱਖਿਆ

ਵਧਾਈਆਂ! ਤੁਸੀਂ ਸਫ਼ਲਤਾਪੂਰਵਕ:
- ✅ ਟੈਂਪਲੇਟ ਤੋਂ azd ਪ੍ਰੋਜੈਕਟ ਸ਼ੁਰੂ ਕੀਤਾ
- ✅ ਪ੍ਰੋਜੈਕਟ ਦੀ ਬਣਤਰ ਅਤੇ ਮੁੱਖ ਫ਼ਾਈਲਾਂ ਵੇਖੀਆਂ
- ✅ Azure ’ਤੇ ਪੂਰੀ-ਸਟੈਕ ਐਪਲੀਕੇਸ਼ਨ ਡਿਪਲੌਇ ਕੀਤੀ
- ✅ ਕੋਡ ਵਿੱਚ ਬਦਲਾਅ ਕੀਤੇ ਅਤੇ ਮੁੜ-ਡਿਪਲੌਇ ਕੀਤਾ
- ✅ ਕਈ ਵਾਤਾਵਰਣਾਂ ਦਾ ਪ੍ਰਬੰਧ ਕੀਤਾ
- ✅ ਸਰੋਤਾਂ ਦੀ ਸਫ਼ਾਈ ਕੀਤੀ

## 🎯 ਹੁਨਰ ਦੀ ਪੁਸ਼ਟੀ ਲਈ ਅਭਿਆਸ

### ਅਭਿਆਸ 1: ਕੋਈ ਵੱਖਰਾ ਟੈਂਪਲੇਟ ਡਿਪਲੌਇ ਕਰੋ (15 ਮਿੰਟ)
**ਟੀਚਾ**: azd init ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ ਵਰਕਫ਼ਲੋ ਵਿੱਚ ਆਪਣੀ ਮੁਹਾਰਤ ਦਿਖਾਓ

```bash
# Try Python + MongoDB stack
mkdir todo-python && cd todo-python
azd init --template todo-python-mongo .
azd up

# Verify deployment
azd show
curl --fail "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Clean up
azd down --force --purge
```

**ਸਫ਼ਲਤਾ ਦੇ ਮਾਪਦੰਡ:**
- [ ] ਐਪਲੀਕੇਸ਼ਨ ਬਿਨਾਂ ਗ਼ਲਤੀਆਂ ਦੇ ਡਿਪਲੌਇ ਹੁੰਦੀ ਹੈ
- [ ] ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਐਪਲੀਕੇਸ਼ਨ URL ਖੋਲ੍ਹ ਸਕਦੇ ਹੋ
- [ ] ਐਪਲੀਕੇਸ਼ਨ ਸਹੀ ਤਰ੍ਹਾਂ ਕੰਮ ਕਰਦੀ ਹੈ (ਸ਼ਾਮਲ ਕਰਨਾ/ਟੂ-ਡੂ ਹਟਾਉਣਾ)
- [ ] ਸਾਰੇ ਸਰੋਤਾਂ ਦੀ ਸਫ਼ਲਤਾਪੂਰਵਕ ਸਫ਼ਾਈ ਕੀਤੀ

### ਅਭਿਆਸ 2: ਸੰਰਚਨਾ ਨੂੰ ਅਨੁਕੂਲਿਤ ਕਰੋ (20 ਮਿੰਟ)
**ਟੀਚਾ**: ਸਥਾਨਕ ਵਾਤਾਵਰਣ ਮੁੱਲਾਂ ਦੀ ਸਟੋਰੇਜ ਦਾ ਅਭਿਆਸ ਕਰੋ, ਪਰ ਇਸਨੂੰ ਰਨਟਾਈਮ ਸੰਰਚਨਾ ਨਾ ਸਮਝੋ

```bash
# Return to your original my-first-azd-app directory first

# Create custom environment
azd env new custom-config

# Set custom variables
azd env set APP_TITLE "My Custom Todo App"
azd env set API_VERSION "2.0.0"
azd env set ENABLE_DEBUG "true"

# Verify variables
azd env get-values | grep APP_TITLE

# Check one value exactly; expected: My Custom Todo App
azd env get-value APP_TITLE
```

**ਸਫ਼ਲਤਾ ਦੇ ਮਾਪਦੰਡ:**
- [ ] ਕਸਟਮ ਵਾਤਾਵਰਣ ਸਫ਼ਲਤਾਪੂਰਵਕ ਬਣਾਇਆ ਗਿਆ
- [ ] ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਸੈੱਟ ਕੀਤੇ ਅਤੇ ਪ੍ਰਾਪਤ ਕੀਤੇ ਜਾ ਸਕਦੇ ਹਨ
- [ ] `azd env get-value APP_TITLE` ਪ੍ਰਿੰਟ ਕਰਦਾ ਹੈ `My Custom Todo App`
- [ ] ਸਮਝਾ ਸਕਦੇ ਹੋ ਕਿ ਇਹ ਮੁੱਲ ਮੂਲ ਐਪ ਨੂੰ ਕਿਉਂ ਨਹੀਂ ਬਦਲਦੇ, ਜਦ ਤੱਕ ਕੋਡ/ਜਾਂ ਬੁਨਿਆਦੀ ਢਾਂਚਾ ਇਹਨਾਂ ਦੀ ਵਰਤੋਂ ਨਾ ਕਰੇ

### ਅਭਿਆਸ 3: ਕਈ-ਵਾਤਾਵਰਣ ਵਰਕਫ਼ਲੋ (25 ਮਿੰਟ)
**ਟੀਚਾ**: ਵਾਤਾਵਰਣ ਪ੍ਰਬੰਧਨ ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ ਰਣਨੀਤੀਆਂ ਵਿੱਚ ਮੁਹਾਰਤ ਹਾਸਲ ਕਰੋ

```bash
# Create dev environment
azd env new dev-$(whoami)
azd env set ENVIRONMENT_TYPE dev
azd env set LOG_LEVEL debug
azd up

# Note dev URL
DEV_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Dev: $DEV_URL"

# Create staging environment
azd env new staging-$(whoami)
azd env set ENVIRONMENT_TYPE staging
azd env set LOG_LEVEL info
azd up

# Note staging URL
STAGING_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Staging: $STAGING_URL"

# Compare environments
azd env list

# Test both environments
curl --fail "$DEV_URL"
curl --fail "$STAGING_URL"

# Clean up both
azd env select dev-$(whoami) && azd down --force --purge
azd env select staging-$(whoami) && azd down --force --purge
```

**ਸਫ਼ਲਤਾ ਦੇ ਮਾਪਦੰਡ:**
- [ ] ਵੱਖਰੀਆਂ ਸੰਰਚਨਾਵਾਂ ਵਾਲੇ ਦੋ ਵਾਤਾਵਰਣ ਬਣਾਏ ਗਏ
- [ ] ਦੋਵੇਂ ਵਾਤਾਵਰਣ ਸਫ਼ਲਤਾਪੂਰਵਕ ਡਿਪਲੌਇ ਕੀਤੇ ਗਏ
- [ ] ਵਾਤਾਵਰਣਾਂ ਵਿਚਕਾਰ ਬਦਲਣ ਲਈ `azd env select`
- [ ] ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਵੱਖਰੇ ਹਨ
- [ ] ਦੋਵੇਂ ਵਾਤਾਵਰਣਾਂ ਦੀ ਸਫ਼ਲਤਾਪੂਰਵਕ ਸਫ਼ਾਈ ਕੀਤੀ

## 📊 ਤੁਹਾਡੀ ਪ੍ਰਗਤੀ

**ਲਗਾਇਆ ਸਮਾਂ**: ~60-90 ਮਿੰਟ  
**ਹਾਸਲ ਕੀਤੇ ਹੁਨਰ**:
- ✅ ਟੈਂਪਲੇਟ-ਆਧਾਰਿਤ ਪ੍ਰੋਜੈਕਟ ਦੀ ਸ਼ੁਰੂਆਤ
- ✅ Azure ਸਰੋਤਾਂ ਦੀ ਵਿਵਸਥਾ
- ✅ ਐਪਲੀਕੇਸ਼ਨ ਡਿਪਲੌਇਮੈਂਟ ਵਰਕਫ਼ਲੋ
- ✅ ਵਾਤਾਵਰਣ ਪ੍ਰਬੰਧਨ
- ✅ ਸੰਰਚਨਾ ਪ੍ਰਬੰਧਨ
- ✅ ਸਰੋਤਾਂ ਦੀ ਸਫ਼ਾਈ ਅਤੇ ਲਾਗਤ ਪ੍ਰਬੰਧਨ

**ਅਗਲਾ ਪੱਧਰ**: ਤੁਸੀਂ ਇਸ ਲਈ ਤਿਆਰ ਹੋ: [ਸੰਰਚਨਾ ਗਾਈਡ](../chapter-03-configuration/configuration.md) ਉੱਨਤ ਸੰਰਚਨਾ ਰੂਪ-ਰੇਖਾਵਾਂ ਸਿੱਖਣ ਲਈ!

## ਆਮ ਸਮੱਸਿਆਵਾਂ ਦਾ ਨਿਵਾਰਣ

### ਪ੍ਰਮਾਣੀਕਰਨ ਦੀਆਂ ਗ਼ਲਤੀਆਂ
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### ਡਿਪਲੌਇਮੈਂਟ ਅਸਫ਼ਲਤਾਵਾਂ
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### ਸਰੋਤ ਦੇ ਨਾਮ ਦੇ ਟਕਰਾਅ
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### ਪੋਰਟ/ਨੈੱਟਵਰਕ ਸਮੱਸਿਆਵਾਂ
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## ਅਗਲੇ ਕਦਮ

ਹੁਣ ਜਦੋਂ ਤੁਸੀਂ ਆਪਣਾ ਪਹਿਲਾ ਪ੍ਰੋਜੈਕਟ ਪੂਰਾ ਕਰ ਲਿਆ ਹੈ, ਤਾਂ ਇਹਨਾਂ ਉੱਨਤ ਵਿਸ਼ਿਆਂ ਬਾਰੇ ਜਾਣੋ:

### 1. ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਨੂੰ ਅਨੁਕੂਲਿਤ ਕਰੋ
- [ਕੋਡ ਵਜੋਂ ਬੁਨਿਆਦੀ ਢਾਂਚਾ](../chapter-04-infrastructure/provisioning.md)
- [ਡਾਟਾਬੇਸ ਦਾ ਬੁਨਿਆਦੀ ਢਾਂਚਾ ਸ਼ਾਮਲ ਕਰੋ](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. CI ਸੈੱਟ ਅੱਪ ਕਰੋ/CD
- [ਡਿਪਲੌਇਮੈਂਟ ਗਾਈਡ](../chapter-04-infrastructure/deployment-guide.md) - ਪੂਰੇ CI/CD ਵਰਕਫ਼ਲੋ
- [Azure Developer CLI ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - ਪਾਈਪਲਾਈਨ ਸੰਰਚਨਾ

### 3. ਪ੍ਰੋਡਕਸ਼ਨ ਲਈ ਸਭ ਤੋਂ ਵਧੀਆ ਤਰੀਕੇ
- [ਡਿਪਲੌਇਮੈਂਟ ਗਾਈਡ](../chapter-04-infrastructure/deployment-guide.md) - ਸੁਰੱਖਿਆ, ਕਾਰਗੁਜ਼ਾਰੀ ਅਤੇ ਨਿਗਰਾਨੀ

### 4. ਹੋਰ ਟੈਂਪਲੇਟ ਵੇਖੋ
```bash
# Browse templates by category
azd template list --filter web
azd template list --filter api
azd template list --filter database

# Try different technology stacks
# Choose ONE in a new empty directory, not all three in the same project
azd init --template todo-python-mongo .
# azd init --template todo-csharp-sql .
# azd init --template todo-java-mongo .
```

## ਵਾਧੂ ਸਰੋਤ

### ਸਿੱਖਣ ਸਮੱਗਰੀ
- [Azure Developer CLI ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure ਆਰਕੀਟੈਕਚਰ ਸੈਂਟਰ](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### ਭਾਈਚਾਰਾ ਅਤੇ ਸਹਾਇਤਾ
- [Azure Developer CLI GitHub](https://github.com/Azure/azure-dev)
- [Azure Developer ਭਾਈਚਾਰਾ](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### ਟੈਂਪਲੇਟ ਅਤੇ ਉਦਾਹਰਨਾਂ
- [ਅਧਿਕਾਰਤ ਟੈਂਪਲੇਟ ਗੈਲਰੀ](https://azure.github.io/awesome-azd/)
- [ਭਾਈਚਾਰੇ ਵੱਲੋਂ ਟੈਂਪਲੇਟ ਯੋਗਦਾਨ](https://github.com/Azure/awesome-azd)
- [ਟੂ-ਡੂ ਟੈਂਪਲੇਟ ਸਰੋਤ](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**ਆਪਣਾ ਪਹਿਲਾ azd ਪ੍ਰੋਜੈਕਟ ਪੂਰਾ ਕਰਨ ’ਤੇ ਵਧਾਈਆਂ!** ਹੁਣ ਤੁਸੀਂ ਭਰੋਸੇ ਨਾਲ Azure ’ਤੇ ਸ਼ਾਨਦਾਰ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਣ ਅਤੇ ਡਿਪਲੌਇ ਕਰਨ ਲਈ ਤਿਆਰ ਹੋ।

---

**ਅਧਿਆਇ ਨੈਵੀਗੇਸ਼ਨ:**
- **📚 ਕੋਰਸ ਦਾ ਮੁੱਖ ਪੰਨਾ**: [ਸ਼ੁਰੂਆਤੀ ਲੋਕਾਂ ਲਈ AZD](../../README.md)
- **📖 ਮੌਜੂਦਾ ਅਧਿਆਇ**: ਅਧਿਆਇ 1 - ਬੁਨਿਆਦ ਅਤੇ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ
- **⬅️ ਪਿਛਲਾ**: [ਇੰਸਟਾਲੇਸ਼ਨ ਅਤੇ ਸੈੱਟਅੱਪ](installation.md)
- **➡️ ਅਗਲਾ**: [ਆਪਣੀ ਐਪ ਲਿਆਓ](bring-your-own-app.md)
- **🚀 ਅਗਲਾ ਅਧਿਆਇ**: [ਅਧਿਆਇ 2: AI-ਪਹਿਲਾਂ ਵਿਕਾਸ](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->