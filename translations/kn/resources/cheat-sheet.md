# ಕಮಾಂಡ್ ಚೀಟ್ ಶೀಟ್ - ಅಗತ್ಯ AZD ಕಮಾಂಡ್‌ಗಳು

**ಎಲ್ಲ ಅಧ್ಯಾಯಗಳ ತ್ವರಿತ ಉಲ್ಲೇಖ**
- **📚 ಕೋರ್ಸ್ ಮುಖಪುಟ**: [ಆರಂಭಿಕರಿಗಾಗಿ AZD](../README.md)
- **📖 ತ್ವರಿತ ಪ್ರಾರಂಭ**: [ಅಧ್ಯಾಯ 1: ಅಡಿಪಾಯ ಮತ್ತು ತ್ವರಿತ ಪ್ರಾರಂಭ](../README.md#-chapter-1-foundation--quick-start)
- **🤖 AI ಕಮಾಂಡ್‌ಗಳು**: [ಅಧ್ಯಾಯ 2: AI-ಪ್ರಥಮ ಅಭಿವೃದ್ಧಿ](../README.md#-chapter-2-ai-first-development-recommended-for-ai-developers)
- **🔧 ಮುಂದುವರಿದ**: [ಅಧ್ಯಾಯ 4: ಕೋಡ್‌ನಂತೆ ಮೂಲಸೌಕರ್ಯ](../README.md#️-chapter-4-infrastructure-as-code--deployment)

## ಪರಿಚಯ

ಈ ಸಮಗ್ರ ಚೀಟ್ ಶೀಟ್ ಸಾಮಾನ್ಯವಾಗಿ ಬಳಸುವ Azure Developer CLI ಕಮಾಂಡ್‌ಗಳಿಗೆ ತ್ವರಿತ ಉಲ್ಲೇಖವನ್ನು ಒದಗಿಸುತ್ತದೆ. ಪ್ರಾಯೋಗಿಕ ಉದಾಹರಣೆಗಳೊಂದಿಗೆ ವರ್ಗಗಳ ಪ್ರಕಾರ ಇದನ್ನು ವ್ಯವಸ್ಥೆಗೊಳಿಸಲಾಗಿದೆ. ಅಭಿವೃದ್ಧಿ, ದೋಷನಿವಾರಣೆ ಮತ್ತು azd ಪ್ರಾಜೆಕ್ಟ್‌ಗಳ ದೈನಂದಿನ ಕಾರ್ಯಾಚರಣೆಗಳ ಸಂದರ್ಭದಲ್ಲಿ ತ್ವರಿತವಾಗಿ ಹುಡುಕಲು ಇದು ಸೂಕ್ತವಾಗಿದೆ.

## ಕಲಿಕೆಯ ಗುರಿಗಳು

ಈ ಚೀಟ್ ಶೀಟ್ ಬಳಸುವ ಮೂಲಕ, ನೀವು:
- ಅಗತ್ಯ Azure Developer CLI ಕಮಾಂಡ್‌ಗಳು ಮತ್ತು ಸಿಂಟ್ಯಾಕ್ಸ್‌ಗಳನ್ನು ತಕ್ಷಣ ಪಡೆಯಬಹುದು
- ಕಾರ್ಯಾತ್ಮಕ ವರ್ಗಗಳು ಮತ್ತು ಬಳಕೆಯ ಸಂದರ್ಭಗಳ ಪ್ರಕಾರ ಕಮಾಂಡ್‌ಗಳ ವಿನ್ಯಾಸವನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಬಹುದು
- ಸಾಮಾನ್ಯ ಅಭಿವೃದ್ಧಿ ಮತ್ತು ನಿಯೋಜನೆ ಸಂದರ್ಭಗಳಿಗೆ ಪ್ರಾಯೋಗಿಕ ಉದಾಹರಣೆಗಳನ್ನು ಉಲ್ಲೇಖಿಸಬಹುದು
- ಸಮಸ್ಯೆಗಳನ್ನು ತ್ವರಿತವಾಗಿ ಪರಿಹರಿಸಲು ದೋಷನಿವಾರಣಾ ಕಮಾಂಡ್‌ಗಳನ್ನು ಬಳಸಬಹುದು
- ಮುಂದುವರಿದ ಕಾನ್ಫಿಗರೇಶನ್ ಮತ್ತು ಕಸ್ಟಮೈಸೇಶನ್ ಆಯ್ಕೆಗಳನ್ನು ಪರಿಣಾಮಕಾರಿಯಾಗಿ ಕಂಡುಕೊಳ್ಳಬಹುದು
- ಪರಿಸರ ನಿರ್ವಹಣೆ ಮತ್ತು ಬಹು-ಪರಿಸರದ ಕಾರ್ಯಪ್ರವಾಹದ ಕಮಾಂಡ್‌ಗಳನ್ನು ಪತ್ತೆಹಚ್ಚಬಹುದು

## ಕಲಿಕೆಯ ಫಲಿತಾಂಶಗಳು

ಈ ಚೀಟ್ ಶೀಟ್ ಅನ್ನು ನಿಯಮಿತವಾಗಿ ಉಲ್ಲೇಖಿಸುವ ಮೂಲಕ, ನೀವು:
- ಪೂರ್ಣ ದಸ್ತಾವೇಜನ್ನು ನೋಡದೆ ಆತ್ಮವಿಶ್ವಾಸದಿಂದ azd ಕಮಾಂಡ್‌ಗಳನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದು
- ಸೂಕ್ತ ಡಯಾಗ್ನೋಸ್ಟಿಕ್ ಕಮಾಂಡ್‌ಗಳನ್ನು ಬಳಸಿಕೊಂಡು ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳನ್ನು ತ್ವರಿತವಾಗಿ ಪರಿಹರಿಸಬಹುದು
- ಬಹು ಪರಿಸರಗಳು ಮತ್ತು ನಿಯೋಜನಾ ಸಂದರ್ಭಗಳನ್ನು ಪರಿಣಾಮಕಾರಿಯಾಗಿ ನಿರ್ವಹಿಸಬಹುದು
- ಅಗತ್ಯವಿದ್ದಂತೆ ಮುಂದುವರಿದ azd ವೈಶಿಷ್ಟ್ಯಗಳು ಮತ್ತು ಕಾನ್ಫಿಗರೇಶನ್ ಆಯ್ಕೆಗಳನ್ನು ಅನ್ವಯಿಸಬಹುದು
- ಕ್ರಮಬದ್ಧ ಕಮಾಂಡ್ ಸರಣಿಗಳನ್ನು ಬಳಸಿಕೊಂಡು ನಿಯೋಜನಾ ಸಮಸ್ಯೆಗಳನ್ನು ದೋಷನಿವಾರಣೆ ಮಾಡಬಹುದು
- azd ಶಾರ್ಟ್‌ಕಟ್‌ಗಳು ಮತ್ತು ಆಯ್ಕೆಗಳನ್ನು ಪರಿಣಾಮಕಾರಿಯಾಗಿ ಬಳಸುವ ಮೂಲಕ ಕಾರ್ಯಪ್ರವಾಹಗಳನ್ನು ಉತ್ತಮಗೊಳಿಸಬಹುದು

## ಪ್ರಾರಂಭಿಸುವ ಕಮಾಂಡ್‌ಗಳು

### ದೃಢೀಕರಣ
```bash
# Login to Azure via AZD
azd auth login

# Optional: login separately for exercises or hooks that run Azure CLI
az login

# Check Azure CLI's current account (not AZD's login)
az account show

# Set default subscription
az account set --subscription "your-subscription-id"
azd config set defaults.subscription "your-subscription-id"

# Logout from AZD
azd auth logout

# Logout from Azure CLI
az logout
```

### ಪ್ರಾಜೆಕ್ಟ್ ಆರಂಭೀಕರಣ
```bash
# Browse available templates
azd template list

# Initialize from a template in the current empty directory (alternatives)
azd init --template todo-nodejs-mongo .
azd init --template <template-name> .

# Initialize in current directory
azd init .

# Initialize with custom name
azd init --template todo-nodejs-mongo my-awesome-app
cd my-awesome-app
```

## ಪ್ರಮುಖ ನಿಯೋಜನಾ ಕಮಾಂಡ್‌ಗಳು

### ಸಂಪೂರ್ಣ ನಿಯೋಜನಾ ಕಾರ್ಯಪ್ರವಾಹ
```bash
# Deploy everything (provision + deploy)
azd up

# Deploy with confirmation prompts disabled
azd up --no-prompt

# Deploy to specific environment
azd up --environment production

# Persist the region before deployment
azd env set AZURE_LOCATION westus2
azd up
```

### ಮೂಲಸೌಕರ್ಯ ಮಾತ್ರ
```bash
# Provision Azure resources
azd provision

# 🧪 Preview infrastructure changes
azd provision --preview
# Uses provider-specific planning (Bicep what-if / Terraform plan)
# It can require Azure reads and can run configured lifecycle hooks
```

### ಅಪ್ಲಿಕೇಶನ್ ಮಾತ್ರ
```bash
# Deploy application code
azd deploy

# Deploy specific service
azd deploy web
azd deploy api

# Deploy all services
azd deploy --all
```

### ಬಿಲ್ಡ್ ಮತ್ತು ಪ್ಯಾಕೇಜ್
```bash
# Restore (download) application dependencies
azd restore

# Restore a specific service
azd restore api

# Build a deployable artifact without deploying
azd package

# Build specific service
azd package api
```

> **`azd restore`** ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್‌ನ ಅವಲಂಬನೆಗಳನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡುತ್ತದೆ (npm, pip, NuGet, Maven ಇತ್ಯಾದಿ.). ಇದು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಚಾಲನೆಯಾಗುತ್ತದೆ `azd package` ಮತ್ತು `azd deploy`ಸಮಯದಲ್ಲಿ, ಆದ್ದರಿಂದ ನೀವು ಇದನ್ನು ನೇರವಾಗಿ ವಿರಳವಾಗಿಯೇ ಕರೆಯುತ್ತೀರಿ—ಅವಲಂಬನೆಗಳನ್ನು ಮುಂಚಿತವಾಗಿ ಪಡೆಯಲು ಇದನ್ನು ಕೈಯಾರೆ ಚಲಾಯಿಸಿ (ಉದಾಹರಣೆಗೆ, CI ಕ್ಯಾಶ್ ಅನ್ನು ಸಿದ್ಧಗೊಳಿಸಲು ಅಥವಾ ನಂತರ ಆಫ್‌ಲೈನ್‌ನಲ್ಲಿ ಕೆಲಸ ಮಾಡಲು).

> **`azd package`** ಅಪ್ಲಿಕೇಶನ್ ಸೇವೆಯನ್ನು ನಿಯೋಜಿಸದೆ ನಿಯೋಜನೆಗೆ ಸಿದ್ಧವಾದ ಆರ್ಟಿಫ್ಯಾಕ್ಟ್ ಅನ್ನು ಸಿದ್ಧಪಡಿಸುತ್ತದೆ. ಇದರ ವರ್ತನೆ ಭಾಷೆ ಮತ್ತು ಹೋಸ್ಟ್‌ಗೆ ಅನುಗುಣವಾಗಿ ಬದಲಾಗುತ್ತದೆ: ಕಂಟೇನರ್ ಪ್ಯಾಕೇಜಿಂಗ್ Azure ರಿಮೋಟ್ ಬಿಲ್ಡ್‌ಗಳನ್ನು ಬಳಸಬಹುದು ಮತ್ತು ಚಿತ್ರಗಳನ್ನು ರಿಜಿಸ್ಟ್ರಿಗೆ ಪ್ರಕಟಿಸಬಹುದು; ಆದ್ದರಿಂದ ಇದು ಕಡ್ಡಾಯವಾಗಿ ಆಫ್‌ಲೈನ್‌ನಲ್ಲಿ ನಡೆಯುತ್ತದೆ ಅಥವಾ Azure‌ಗೆ ಯಾವುದೇ ಬರಹಗಳನ್ನು ಮಾಡುವುದಿಲ್ಲ ಎಂದರ್ಥವಲ್ಲ. `azd deploy` ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಪ್ಯಾಕೇಜ್ ಮಾಡಬಹುದು; ನಿಮಗೆ ಆರ್ಟಿಫ್ಯಾಕ್ಟ್ ಅಥವಾ ಬಿಲ್ಡ್ ಪರಿಶೀಲನೆ ಬೇಕಾದಾಗ ಪ್ರತ್ಯೇಕ ಪ್ಯಾಕೇಜ್ ಹಂತವನ್ನು ಬಳಸಿ.


## 🌍 ಪರಿಸರ ನಿರ್ವಹಣೆ

### ಪರಿಸರ ಕಾರ್ಯಾಚರಣೆಗಳು
```bash
# List all environments
azd env list

# Create new environment
azd env new development
azd env new staging --location westus2

# Select environment
azd env select production

# Show available environments
azd env list

# Refresh environment state
azd env refresh
```

### ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳು
```bash
# Set environment variable
azd env set LOG_LEVEL info
azd env set DEBUG true

# Get environment variable
azd env get-value LOG_LEVEL

# List all environment variables
azd env get-values

# Remove environment variable (beta in AZD 1.37.0+)
azd env unset DEBUG
```

ಪರಿಸರ ಫೈಲ್‌ಗಳು ಸರಳ ಪಠ್ಯದಲ್ಲಿರುತ್ತವೆ. ಇವುಗಳನ್ನು `azd env set` ರಹಸ್ಯ ಸಂಗ್ರಹಣೆಯಾಗಿ ಪರಿಗಣಿಸಬೇಡಿ; ಅಗತ್ಯಕ್ಕೆ ಅನುಗುಣವಾಗಿ Key Vault ಉಲ್ಲೇಖಗಳು ಅಥವಾ ನಿರ್ವಹಿತ ಗುರುತನ್ನು ಬಳಸಿ.

## ⚙️ ಕಾನ್ಫಿಗರೇಶನ್ ಕಮಾಂಡ್‌ಗಳು

### ಜಾಗತಿಕ ಕಾನ್ಫಿಗರೇಶನ್
```bash
# List all configuration
azd config show

# Set global defaults
azd config set defaults.location eastus2
azd config set defaults.subscription "sub-id"

# Remove configuration
azd config unset defaults.location

# Reset all configuration
azd config reset
```

### ಪ್ರಾಜೆಕ್ಟ್ ಕಾನ್ಫಿಗರೇಶನ್
```bash
# Inspect user configuration (this is not azure.yaml validation)
azd config show

# Show project information
azd show

# Get service endpoints
azd show --output json
```

## 📊 ಮೇಲ್ವಿಚಾರಣೆ ಮತ್ತು ಡಯಾಗ್ನೋಸ್ಟಿಕ್ಸ್

### ಮೇಲ್ವಿಚಾರಣಾ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್
```bash
# Open Azure portal monitoring dashboard
azd monitor

# Open Application Insights live metrics
azd monitor --live

# Open Application Insights logs blade
azd monitor --logs

# Open Application Insights overview
azd monitor --overview
```

Application Insights ಅನ್ನು ಟೆಂಪ್ಲೇಟ್‌ನಿಂದಲೇ ಕಾನ್ಫಿಗರ್ ಮಾಡಿರಬೇಕು. AZD ಯ Live Metrics ಆಯ್ಕೆಯು ಪ್ರಸ್ತುತ Python ಅಪ್ಲಿಕೇಶನ್‌ಗಳಿಗೆ ಬೆಂಬಲಿತವಾಗಿಲ್ಲ; ಬದಲಿಗೆ ಅವಲೋಕನ, ಲಾಗ್‌ಗಳು ಅಥವಾ ಮಾದರಿಯಲ್ಲಿ ದಾಖಲಿಸಿರುವ ಟ್ರೇಸಿಂಗ್ ಕಾರ್ಯಪ್ರವಾಹವನ್ನು ಬಳಸಿ.

### ಕಂಟೇನರ್ ಲಾಗ್‌ಗಳನ್ನು ವೀಕ್ಷಿಸುವುದು
```bash
# View logs via Azure CLI (for Container Apps)
az containerapp logs show --name <app-name> --resource-group <rg-name>

# Follow logs in real-time
az containerapp logs show --name <app-name> --resource-group <rg-name> --follow

# View logs from Azure Portal
azd monitor --logs
```

### Log Analytics ಪ್ರಶ್ನೆಗಳು
```bash
# Access Log Analytics via Azure Portal
azd monitor --logs

# Query logs using Azure CLI
az monitor log-analytics query \
  --workspace <workspace-id> \
  --analytics-query "AppTraces | where TimeGenerated > ago(1h)"
```

## 🛠️ ನಿರ್ವಹಣಾ ಕಮಾಂಡ್‌ಗಳು

### ಸ್ವಚ್ಛಗೊಳಿಸುವಿಕೆ
```bash
# Remove all Azure resources
azd down

# Force delete without confirmation
azd down --force

# Purge soft-deleted resources
azd down --purge

# Complete cleanup
azd down --force --purge
```

### ನವೀಕರಣಗಳು
```bash
# Check for azd updates
azd version

# Get current version
azd version

# View current configuration
azd config show
```

## 🔧 ಮುಂದುವರಿದ ಕಮಾಂಡ್‌ಗಳು

### ಪೈಪ್‌ಲೈನ್ ಮತ್ತು CI/CD
```bash
# Configure GitHub Actions
azd pipeline config

# Configure Azure DevOps
azd pipeline config --provider azdo

# Inspect supported pipeline configuration options
azd pipeline config --help
```

### ಮೂಲಸೌಕರ್ಯ ನಿರ್ವಹಣೆ
```bash
# Generate infrastructure templates
azd infra generate

# 🧪 Infrastructure Preview & Planning
azd provision --preview
# Simulates infrastructure provisioning without deploying
# Analyzes Bicep/Terraform templates and shows:
# - Resources to be added (green +)
# - Resources to be modified (yellow ~) 
# - Resources to be deleted (red -)
# Review provider behavior and configured hooks before treating preview as read-only

# Inspect supported infrastructure operations
azd infra --help
```

### ಪ್ರಾಜೆಕ್ಟ್ ಮಾಹಿತಿ
```bash
# Show project status and endpoints
azd show

# Show detailed project info as JSON
azd show --output json

# Get service endpoints
azd show --output json | jq '.services'
```

## 🤖 AI ಮತ್ತು ವಿಸ್ತರಣೆಗಳ ಕಮಾಂಡ್‌ಗಳು

### AZD ವಿಸ್ತರಣೆಗಳು

Foundry GA ಉಲ್ಲೇಖವನ್ನು 2026-11-09 ರಂದು ನವೀಕರಿಸಲಾಗಿದೆ: `microsoft.foundry` ಬಂಡಲ್ 1.0, ಪ್ರಕಟಣೆ [ನವೆಂಬರ್ 5, 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)ರಂದು ಪ್ರಕಟಿಸಲಾಗಿದೆ. ಬಳಸಿ `azd >= 1.37.0`; ಘಟಕಗಳಿಗೆ ಸ್ವತಂತ್ರವಾಗಿ ಆವೃತ್ತಿಗಳನ್ನು ನಿರ್ವಹಿಸಲಾಗುತ್ತದೆ ಮತ್ತು ಐಚ್ಛಿಕ ಪೂರ್ವವೀಕ್ಷಣೆ ವೈಶಿಷ್ಟ್ಯಗಳು ತಮ್ಮದೇ ಸ್ಥಿತಿಯನ್ನು ಹೊಂದಿರುತ್ತವೆ.

```bash
# List all available extensions (including AI)
azd extension list

# Check/update the core CLI before updating extensions
azd version
azd update

# Install the GA bundle (agents, connections, inspector, projects,
# routines, skills, and toolboxes)
azd ext install microsoft.foundry

# Install the separate evaluations extension
azd extension install azure.ai.evaluations

# Install the fine-tuning extension
azd extension install azure.ai.finetune

# Install the custom models extension
azd extension install azure.ai.models

# Inspect installed versions and upgrade the bundle
azd ext list --installed
azd ext upgrade microsoft.foundry
```

ಈ ಬಂಡಲ್‌ನಲ್ಲಿ ಮೌಲ್ಯಮಾಪನಗಳು, ಡೇಟಾಸೆಟ್‌ಗಳು, ಫೈನ್-ಟ್ಯೂನಿಂಗ್ ಅಥವಾ ಕಸ್ಟಮ್ ಮಾದರಿಗಳು ಸೇರಿಲ್ಲ. ವೈಯಕ್ತಿಕ ಕೋರ್ ವಿಸ್ತರಣೆಗಳನ್ನು ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡುವುದಕ್ಕೆ ಇನ್ನೂ ಬೆಂಬಲವಿದೆ. ಈ [GA ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಮಾರ್ಗದರ್ಶಿ](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) ಅನ್ನು ಅನುಸರಿಸಿ; ಇದು Python 3.13+, ಪ್ರಸ್ತುತ uv, ಅನುಮತಿಗಳು ಮತ್ತು ಮಾದರಿ ಕೋಟಾದೊಂದಿಗೆ ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಮಾದರಿಯನ್ನು ಒದಗಿಸುತ್ತದೆ.

### AI ಏಜೆಂಟ್ ಕಮಾಂಡ್‌ಗಳು
```bash
# Initialize an agent project interactively
azd ai agent init

# Or adopt a current azure.yaml agent project template
azd ai agent init --template <path-to-azure.yaml>

# Target a specific Foundry project
azd ai agent init --template <path-to-azure.yaml> --project-id <foundry-project-id>

# Adopt into a specified directory, then follow the printed cd next step
azd ai agent init --template <path-to-azure.yaml> --src ./agents/my-agent

# For a code-based hosted agent, add --deploy-mode code during init
# Review azure.yaml, then provision before running locally
azd provision
azd ai agent run

# In a second terminal in the same project directory
azd ai agent invoke --local "Explain how this agent is deployed."

# Upload source for a remote Foundry build (code mode)
azd deploy

# Test a deployed agent (prints latency + time-to-first-byte)
azd ai agent invoke

# Show the live endpoint configuration
azd ai agent endpoint show

# Review hosted-agent changes, stream logs, or diagnose permissions
azd deploy --preview
azd ai agent monitor --follow
azd ai agent doctor

# Download the deployed source of a code-based hosted agent
azd ai agent code download

# Delete a hosted agent and all its versions (--force ends active sessions)
azd ai agent delete --force
```

`--template`/`-t` ಅವಧಿ ಮೀರಿದ `--manifest`/`-m` ಸ್ಪೆಲ್ಲಿಂಗ್‌ಗೆ ಬದಲಿಯಾಗಿದೆ; ಹಳೆಯ ಮ್ಯಾನಿಫೆಸ್ಟ್‌ಗಳನ್ನು ಸ್ಥಳಾಂತರಿಸಬೇಕಾಗುತ್ತದೆ. ಪ್ರಸ್ತುತ agent-init ಆಯ್ಕೆ ಇಲ್ಲ. ನಿರ್ವಹಿತ ಹಾರ್ನೆಸ್, ಧ್ವನಿ ಮತ್ತು ದೀರ್ಘಾವಧಿಯ ಪೂರ್ವವೀಕ್ಷಣೆಗಳಿಗೆ ಸ್ವತಂತ್ರ ಶೆಲ್ `--host containerapp` CI ಪರಿಸರದ ಆಯ್ಕೆಗಳು ಬೇಕಾಗುತ್ತವೆ; ನೋಡಿ/AI CLI ಉಲ್ಲೇಖ [AI CLI ಉಲ್ಲೇಖ](../docs/chapter-08-production/production-ai-practices.md#optional-preview-features).

ಸ್ಥಳೀಯ ಪರೀಕ್ಷೆಯಲ್ಲಿಯೂ Azure ಮಾದರಿ ನಿಯೋಜನೆಗಳನ್ನು ಬಳಸಲಾಗುತ್ತದೆ ಮತ್ತು ಶುಲ್ಕಗಳು ಅನ್ವಯಿಸುತ್ತವೆ. ಸ್ವಚ್ಛಗೊಳಿಸಲು, `azd down` ಹೊಸದಾಗಿ ರಚಿಸಲಾದ Foundry ಪ್ರಾಜೆಕ್ಟ್‌ನ ಸಂಪನ್ಮೂಲ ಗುಂಪನ್ನು ಅಳಿಸುತ್ತದೆ, ಆದರೆ ಮರುಬಳಸಿದ ಪ್ರಾಜೆಕ್ಟ್‌ನ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಹಾಗೆಯೇ ಉಳಿಸುತ್ತದೆ; ನೀವು ಪ್ರತ್ಯೇಕವಾಗಿ ಹೊಂದಿರುವ, ಬೇಡವಾದ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಮಾತ್ರ ತೆಗೆದುಹಾಕಿ.

### AI ಮೌಲ್ಯಮಾಪನಗಳು ಮತ್ತು ಆಪ್ಟಿಮೈಸೇಶನ್
```bash
# Generate and review a draft dataset and rubric (Dataset and evaluator / Turn)
azd ai eval generate

# In the initialized agent project, select those assets and a judge model
azd ai eval init --name quality

# Register datasets/evaluators/eval groups, then run and inspect results
azd up
azd ai eval run start --eval quality --wait
azd ai eval run list
azd ai eval run show <run-id>
azd ai eval run output list <run-id>

# Reuse a compatible turn-level dataset evaluation for optimization
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

Agents beta.22 ಹಳೆಯ ಮೌಲ್ಯಮಾಪನ ಕಮಾಂಡ್‌ಗಳ ಬದಲಿಗೆ `azd ai eval` ಇಂದ `azure.ai.evaluations`ಅನ್ನು ಬಳಸಿತು. ಹೊಸ ಮೌಲ್ಯಮಾಪನ ಕಾನ್ಫಿಗರೇಶನ್ camelCase ಕೀಗಳನ್ನು ಬಳಸುತ್ತದೆ. ಆಪ್ಟಿಮೈಸೇಶನ್ `--config` ಸ್ವತಂತ್ರ ಆಪ್ಟಿಮೈಸೇಶನ್ API ವಿನಂತಿಯನ್ನು ಸ್ವೀಕರಿಸುತ್ತದೆ, **ಅಲ್ಲ** ಹಳೆಯ `eval.yaml` ಅಥವಾ ಹೊಸ `azure.eval.yaml`; ಮೌಲ್ಯಮಾಪನವನ್ನು ಮರುಬಳಕೆ ಮಾಡಲು ಬಳಸಿ `--eval`/`--eval-config` ಮೌಲ್ಯಮಾಪನ ಮರುಬಳಕೆಗಾಗಿ. ನೋಡಿ [ಮೌಲ್ಯಮಾಪನ ಸೆಟಪ್](../docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) ಮತ್ತು [ಆಪ್ಟಿಮೈಸೇಶನ್ ಸ್ಥಳಾಂತರ](../docs/chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

### Foundry CI/CD
```bash
# After a successful local deployment, generate and review the pipeline
azd up
azd pipeline config

# Runner steps: install extensions, authenticate, then deploy
azd ext install microsoft.foundry azure.ai.evaluations
# Keep the generated OIDC sign-in and environment settings here
azd up --no-prompt
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

ರನ್ನರ್ ತುಣುಕು ಸಂಪೂರ್ಣ ಕಾರ್ಯಪ್ರವಾಹವಲ್ಲ. ಪರಿಶೀಲಿಸಲಾದ ಮೌಲ್ಯಮಾಪನ ಕಾನ್ಫಿಗರೇಶನ್ ಮತ್ತು ರಹಸ್ಯವಲ್ಲದ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಕಮಿಟ್ ಮಾಡಿ, ಡೇಟಾಸೆಟ್‌ಗೆ/ಮೌಲ್ಯಮಾಪಕ/ಮಾದರಿ ಪ್ರವೇಶವನ್ನು ನೀಡಿ ಮತ್ತು ಪ್ರತಿ ಹಂತಕ್ಕೂ ಒಂದು ಪರಿಸರವನ್ನು ಬಳಸಿ. ನೋಡಿ [ದೃಢೀಕೃತ CI/CD ಉದಾಹರಣೆ](../docs/chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration).

### MCP ಸರ್ವರ್ (ಆಲ್ಫಾ)
```bash
# Start the MCP server for your project
azd mcp start

# Manage tool consent for MCP operations
azd copilot consent list
```

### ಮೂಲಸೌಕರ್ಯ ರಚನೆ
```bash
# Generate IaC files from your project definition
azd infra generate

# Inspect supported infrastructure operations
azd infra --help
```

---

## 🎯 ತ್ವರಿತ ಕಾರ್ಯಪ್ರವಾಹಗಳು

### ಅಭಿವೃದ್ಧಿ ಕಾರ್ಯಪ್ರವಾಹ
```bash
# Start a new project in an explicit directory
azd init --template todo-nodejs-mongo my-project
cd my-project

# Deploy to development
azd env new dev
azd up

# Make changes and redeploy
azd deploy

# Open monitoring dashboard
azd monitor --live
```

### ಬಹು-ಪರಿಸರದ ಕಾರ್ಯಪ್ರವಾಹ
```bash
# Set up environments
azd env new dev
azd env new staging  
azd env new production

# Deploy to dev
azd env select dev
azd up

# Test and promote to staging
azd env select staging
azd up

# Deploy to production
azd env select production
azd up
```

### ದೋಷನಿವಾರಣಾ ಕಾರ್ಯಪ್ರವಾಹ
```bash
# Check deployment status
azd show --debug

# Validate configuration
azd config show

# Open monitoring dashboard for logs
azd monitor --logs

# Check resource status
azd show --output json
```

## 🔍 ಡೀಬಗಿಂಗ್ ಕಮಾಂಡ್‌ಗಳು

### ಡೀಬಗಿಂಗ್ ಮಾಹಿತಿ
```bash
# Enable debug output for a command
azd <command> --debug

# Disable telemetry for cleaner output
export AZURE_DEV_COLLECT_TELEMETRY=no

# Check current configuration
azd config show

# Reauthenticate AZD if needed (Azure CLI has a separate login)
azd auth login
```

### ಟೆಂಪ್ಲೇಟ್ ಡೀಬಗಿಂಗ್
```bash
# List available templates with details
azd template list --output json

# Show template information
azd template show <template-name>

# Inspect supported template operations
azd template --help
```

## 📁 ಫೈಲ್ ಮತ್ತು ಡೈರೆಕ್ಟರಿ ಕಮಾಂಡ್‌ಗಳು

### ಪ್ರಾಜೆಕ್ಟ್ ರಚನೆ
```bash
# Show current directory structure
tree /f  # Windows
find . -type f  # Linux/macOS

# Navigate to your project's directory
cd /path/to/your/project

# Show azd configuration directory
echo $AZD_CONFIG_DIR  # Usually ~/.azd
```

## 🎨 ಔಟ್‌ಪುಟ್ ಫಾರ್ಮ್ಯಾಟಿಂಗ್

### JSON ಔಟ್‌ಪುಟ್
```bash
# Get JSON output for scripting
azd show --output json
azd env list --output json
azd config show --output json

# Parse with jq
azd show --output json | jq -r '.services.web.ingressUrl'
azd env get-values --output json | jq -r '.DATABASE_URL'
```

### ಟೇಬಲ್ ಔಟ್‌ಪುಟ್
```bash
# Human-readable environment table
azd env list

# View deployed services
azd show --output json | jq '.services | keys'
```

## 🔧 ಸಾಮಾನ್ಯ ಕಮಾಂಡ್ ಸಂಯೋಜನೆಗಳು

### ಆರೋಗ್ಯ ಪರಿಶೀಲನಾ ಸ್ಕ್ರಿಪ್ಟ್
```bash
#!/bin/bash
# Quick health check
azd show
azd env get-values
azd monitor --logs
```

### ನಿಯೋಜನಾ ದೃಢೀಕರಣ
```bash
#!/bin/bash
# Pre-deployment validation
azd show
azd provision --preview  # Preview changes before deploying
az account show
```

### ಪರಿಸರಗಳ ಹೋಲಿಕೆ
```bash
#!/bin/bash
# Compare environments
for env in dev staging production; do
    echo "=== $env ==="
    azd show --environment "$env" --output json | jq '.services'
done
```

### ಸಂಪನ್ಮೂಲ ಸ್ವಚ್ಛಗೊಳಿಸುವಿಕೆ ಸ್ಕ್ರಿಪ್ಟ್
```bash
#!/bin/bash
# Review environments, then explicitly select the one to remove
azd env list
azd down --environment <environment-name>
```

## 📝 ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳು

### ಸಾಮಾನ್ಯ ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳು
```bash
# Azure configuration
export AZURE_SUBSCRIPTION_ID="your-subscription-id"
export AZURE_LOCATION="eastus2"
export AZURE_ENV_NAME="development"

# AZD configuration
export AZURE_DEV_COLLECT_TELEMETRY=no
export AZD_CONFIG_DIR="$HOME/.azd"

# Application configuration
export NODE_ENV="production"
export LOG_LEVEL="info"
```

## 🚨 ತುರ್ತು ಕಮಾಂಡ್‌ಗಳು

### ತ್ವರಿತ ಪರಿಹಾರಗಳು
```bash
# Reauthenticate AZD without changing Azure CLI's account cache
azd auth login

# Force refresh environment
azd env refresh

# Redeploy all services
azd deploy

# Check deployment status
azd show --output json
```

### ಮರುಪಡೆಯುವಿಕೆ ಕಮಾಂಡ್‌ಗಳು
```bash
# Inspect before retrying; deletion/purge is not a routine recovery step
azd show
azd provision --debug

# Reprovision infrastructure only
azd provision

# Redeploy application only
azd deploy
```

## 💡 ವೃತ್ತಿಪರ ಸಲಹೆಗಳು

### ವೇಗವಾದ ಕಾರ್ಯಪ್ರವಾಹಕ್ಕಾಗಿ ಅಲಿಯಾಸ್‌ಗಳು
```bash
# Add to your .bashrc or .zshrc
alias azdup='azd up'
alias azdm='azd monitor --live'
alias azds='azd show --output json'
alias azde='azd env'
```

### ಫಂಕ್ಷನ್ ಶಾರ್ಟ್‌ಕಟ್‌ಗಳು
```bash
# Quick environment switching
azd-env() {
    azd env select "$1" && azd show
}

# Quick deployment with monitoring
azd-deploy-watch() {
    azd deploy "$1" && azd monitor --overview
}

# Environment status
azd-status() {
    echo "Current environment:"
    azd env get-values
    echo "Services:"
    azd show --output json | jq -r '.services | keys[]'
}
```

## 📖 ಸಹಾಯ ಮತ್ತು ದಸ್ತಾವೇಜು

### ಸಹಾಯ ಪಡೆಯುವುದು
```bash
# General help
azd --help
azd help

# Command-specific help
azd up --help
azd env --help
azd config --help

# Show version and build info
azd version
azd version --output json
```

### ದಸ್ತಾವೇಜು ಲಿಂಕ್‌ಗಳು
```bash
# Open documentation in browser
azd docs

# Show template documentation
azd template show <template-name> --docs
```

---

**ಸಲಹೆ**: ಈ ಚೀಟ್ ಶೀಟ್ ಅನ್ನು ಬುಕ್‌ಮಾರ್ಕ್ ಮಾಡಿ ಮತ್ತು ಬಳಸಿ `Ctrl+F` ನಿಮಗೆ ಬೇಕಾದ ಕಮಾಂಡ್‌ಗಳನ್ನು ತ್ವರಿತವಾಗಿ ಹುಡುಕಲು!

---

**ನ್ಯಾವಿಗೇಶನ್**
- **ಹಿಂದಿನ ಪಾಠ**: [ಪೂರ್ವಪರಿಶೀಲನೆಗಳು](../docs/chapter-06-pre-deployment/preflight-checks.md)
- **ಮುಂದಿನ ಪಾಠ**: [ಪದಕೋಶ](glossary.md)

---

> **💡 ನಿಮ್ಮ ಎಡಿಟರ್‌ನಲ್ಲೇ Azure ಕಮಾಂಡ್ ಸಹಾಯ ಬೇಕೇ?** ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಿ [Microsoft Azure Agent Skills](https://skills.sh/microsoft/github-copilot-for-azure) ಜೊತೆಗೆ `npx skills add microsoft/github-copilot-for-azure` — AI, Foundry, ನಿಯೋಜನೆ, ಡಯಾಗ್ನೋಸ್ಟಿಕ್ಸ್ ಮತ್ತು ಇನ್ನೂ ಹಲವು ವಿಷಯಗಳಿಗಾಗಿ 37 ಕೌಶಲ್ಯಗಳು.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->