# കമാൻഡ് ചീറ്റ് ഷീറ്റ് - അത്യാവശ്യ AZD കമാൻഡുകൾ

**എല്ലാ അധ്യായങ്ങൾക്കുമുള്ള ദ്രുത റഫറൻസ്**
- **📚 കോഴ്‌സ് ഹോം**: [തുടക്കക്കാർക്കുള്ള AZD](../README.md)
- **📖 ദ്രുത ആരംഭം**: [അധ്യായം 1: അടിസ്ഥാനങ്ങളും ദ്രുത ആരംഭവും](../README.md#-chapter-1-foundation--quick-start)
- **🤖 AI കമാൻഡുകൾ**: [അധ്യായം 2: AI-പ്രഥമ വികസനം](../README.md#-chapter-2-ai-first-development-recommended-for-ai-developers)
- **🔧 വിപുലമായവ**: [അധ്യായം 4: കോഡായി അടിസ്ഥാനസൗകര്യം](../README.md#️-chapter-4-infrastructure-as-code--deployment)

## ആമുഖം

ഏറ്റവും സാധാരണയായി ഉപയോഗിക്കുന്ന Azure Developer CLI കമാൻഡുകളുടെ ദ്രുത റഫറൻസ് ഈ സമഗ്ര ചീറ്റ് ഷീറ്റ് നൽകുന്നു. പ്രായോഗിക ഉദാഹരണങ്ങളോടൊപ്പം വിഭാഗം തിരിച്ച് ക്രമീകരിച്ചിരിക്കുന്നു. വികസനത്തിനിടയിലും പ്രശ്നപരിഹാരത്തിനും azd പ്രോജക്റ്റുകളുടെ ദൈനംദിന പ്രവർത്തനങ്ങൾക്കുമായി വേഗത്തിൽ പരിശോധിക്കാൻ ഇത് അനുയോജ്യമാണ്.

## പഠന ലക്ഷ്യങ്ങൾ

ഈ ചീറ്റ് ഷീറ്റ് ഉപയോഗിക്കുന്നതിലൂടെ നിങ്ങൾക്ക്:
- അത്യാവശ്യ Azure Developer CLI കമാൻഡുകളും സിന്റാക്സും ഉടനടി ലഭ്യമാകും
- പ്രവർത്തന വിഭാഗങ്ങളും ഉപയോഗസാഹചര്യങ്ങളും അനുസരിച്ചുള്ള കമാൻഡ് ക്രമീകരണം മനസ്സിലാകും
- സാധാരണ വികസന, വിന്യസിക്കൽ സാഹചര്യങ്ങൾക്കുള്ള പ്രായോഗിക ഉദാഹരണങ്ങൾ പരിശോധിക്കാം
- പ്രശ്നങ്ങൾ വേഗത്തിൽ പരിഹരിക്കാനുള്ള പ്രശ്നപരിഹാര കമാൻഡുകൾ ലഭ്യമാകും
- വിപുലമായ കോൺഫിഗറേഷൻ, ഇഷ്ടാനുസൃതമാക്കൽ ഓപ്ഷനുകൾ കാര്യക്ഷമമായി കണ്ടെത്താം
- പരിസ്ഥിതി മാനേജ്മെന്റിനും ഒന്നിലധികം പരിസ്ഥിതികളിലുള്ള പ്രവർത്തനരീതികൾക്കുമുള്ള കമാൻഡുകൾ കണ്ടെത്താം

## പഠനഫലങ്ങൾ

ഈ ചീറ്റ് ഷീറ്റ് പതിവായി പരിശോധിക്കുന്നതിലൂടെ നിങ്ങൾക്ക്:
- പൂർണ്ണ ഡോക്യുമെന്റേഷൻ പരിശോധിക്കാതെ തന്നെ azd കമാൻഡുകൾ ആത്മവിശ്വാസത്തോടെ പ്രവർത്തിപ്പിക്കാം
- അനുയോജ്യമായ ഡയഗ്നോസ്റ്റിക് കമാൻഡുകൾ ഉപയോഗിച്ച് സാധാരണ പ്രശ്നങ്ങൾ വേഗത്തിൽ പരിഹരിക്കാം
- ഒന്നിലധികം പരിസ്ഥിതികളും വിന്യസിക്കൽ സാഹചര്യങ്ങളും കാര്യക്ഷമമായി കൈകാര്യം ചെയ്യാം
- ആവശ്യാനുസരണം വിപുലമായ azd സവിശേഷതകളും കോൺഫിഗറേഷൻ ഓപ്ഷനുകളും പ്രയോഗിക്കാം
- ക്രമബദ്ധമായ കമാൻഡ് ശ്രേണികൾ ഉപയോഗിച്ച് വിന്യസിക്കൽ പ്രശ്നങ്ങൾ പരിഹരിക്കാം
- azd കുറുക്കുവഴികളും ഓപ്ഷനുകളും ഫലപ്രദമായി ഉപയോഗിച്ച് പ്രവർത്തനരീതികൾ മെച്ചപ്പെടുത്താം

## ആരംഭിക്കാനുള്ള കമാൻഡുകൾ

### പ്രാമാണീകരണം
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

### പ്രോജക്റ്റ് ആരംഭിക്കൽ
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

## പ്രധാന വിന്യസിക്കൽ കമാൻഡുകൾ

### പൂർണ്ണ വിന്യസിക്കൽ പ്രവർത്തനരീതി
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

### അടിസ്ഥാനസൗകര്യം മാത്രം
```bash
# Provision Azure resources
azd provision

# 🧪 Preview infrastructure changes
azd provision --preview
# Uses provider-specific planning (Bicep what-if / Terraform plan)
# It can require Azure reads and can run configured lifecycle hooks
```

### ആപ്ലിക്കേഷൻ മാത്രം
```bash
# Deploy application code
azd deploy

# Deploy specific service
azd deploy web
azd deploy api

# Deploy all services
azd deploy --all
```

### നിർമ്മാണവും പാക്കേജിംഗും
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

> **`azd restore`** നിങ്ങളുടെ ആപ്പിന്റെ ആശ്രിതങ്ങൾ ഡൗൺലോഡ് ചെയ്യുന്നു (npm, pip, NuGet, Maven തുടങ്ങിയവ). ഇത് സ്വയമേവ പ്രവർത്തിക്കുന്നു `azd package` യും `azd deploy`യും നടക്കുമ്പോൾ; അതിനാൽ ഇത് നേരിട്ട് വിളിക്കേണ്ടി വരുന്നത് അപൂർവമാണ്—ആശ്രിതങ്ങൾ മുൻകൂട്ടി ലഭ്യമാക്കാൻ ഇത് സ്വയം പ്രവർത്തിപ്പിക്കുക (ഉദാഹരണത്തിന്, CI കാഷെ മുൻകൂട്ടി തയ്യാറാക്കാനോ പിന്നീട് ഓഫ്‌ലൈനായി പ്രവർത്തിക്കാനോ).

> **`azd package`** ആപ്ലിക്കേഷൻ സേവനം വിന്യസിക്കാതെ തന്നെ വിന്യസിക്കാവുന്ന ഒരു ആർട്ടിഫാക്റ്റ് തയ്യാറാക്കുന്നു. പ്രവർത്തനം ഭാഷയെയും ഹോസ്റ്റിനെയും ആശ്രയിച്ചിരിക്കുന്നു: കണ്ടെയ്നർ പാക്കേജിംഗിൽ Azure റിമോട്ട് ബിൽഡുകൾ ഉപയോഗിച്ച് ഇമേജുകൾ ഒരു രജിസ്ട്രിയിലേക്ക് പ്രസിദ്ധീകരിക്കാം; അതിനാൽ ഇത് നിർബന്ധമായും ഓഫ്‌ലൈനായിരിക്കണമെന്നോ Azure-ൽ എഴുത്ത് പ്രവർത്തനങ്ങളൊന്നും നടത്താതിരിക്കണമെന്നോ ഇല്ല. `azd deploy` സ്വയമേവ പാക്കേജ് ചെയ്യാം; ഒരു ആർട്ടിഫാക്റ്റോ ബിൽഡ് പരിശോധനയോ ആവശ്യമായിരിക്കുമ്പോൾ പ്രത്യേക പാക്കേജ് ഘട്ടം ഉപയോഗിക്കുക.


## 🌍 പരിസ്ഥിതി മാനേജ്മെന്റ്

### പരിസ്ഥിതി പ്രവർത്തനങ്ങൾ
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

### പരിസ്ഥിതി വേരിയബിളുകൾ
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

പരിസ്ഥിതി ഫയലുകൾ സാധാരണ ടെക്സ്റ്റ് രൂപത്തിലാണ്. ഇതിനെ രഹസ്യവിവരങ്ങൾ സൂക്ഷിക്കാനുള്ള ഇടമായി കണക്കാക്കരുത് `azd env set` ; പകരം, ആവശ്യാനുസരണം Key Vault റഫറൻസുകളോ managed identity-യോ ഉപയോഗിക്കുക.

## ⚙️ കോൺഫിഗറേഷൻ കമാൻഡുകൾ

### ആഗോള കോൺഫിഗറേഷൻ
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

### പ്രോജക്റ്റ് കോൺഫിഗറേഷൻ
```bash
# Inspect user configuration (this is not azure.yaml validation)
azd config show

# Show project information
azd show

# Get service endpoints
azd show --output json
```

## 📊 നിരീക്ഷണവും ഡയഗ്നോസ്റ്റിക്സും

### നിരീക്ഷണ ഡാഷ്ബോർഡ്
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

ടെംപ്ലേറ്റിൽ Application Insights കോൺഫിഗർ ചെയ്തിരിക്കണം. Python ആപ്ലിക്കേഷനുകൾക്കായി AZD-യുടെ Live Metrics ഓപ്ഷൻ നിലവിൽ പിന്തുണയ്ക്കുന്നില്ല; പകരം അവലോകനം, ലോഗുകൾ, അല്ലെങ്കിൽ സാമ്പിളിൽ രേഖപ്പെടുത്തിയ ട്രേസിംഗ് പ്രവർത്തനരീതി ഉപയോഗിക്കുക.

### കണ്ടെയ്നർ ലോഗുകൾ കാണൽ
```bash
# View logs via Azure CLI (for Container Apps)
az containerapp logs show --name <app-name> --resource-group <rg-name>

# Follow logs in real-time
az containerapp logs show --name <app-name> --resource-group <rg-name> --follow

# View logs from Azure Portal
azd monitor --logs
```

### Log Analytics അന്വേഷണങ്ങൾ
```bash
# Access Log Analytics via Azure Portal
azd monitor --logs

# Query logs using Azure CLI
az monitor log-analytics query \
  --workspace <workspace-id> \
  --analytics-query "AppTraces | where TimeGenerated > ago(1h)"
```

## 🛠️ പരിപാലന കമാൻഡുകൾ

### വൃത്തിയാക്കൽ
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

### അപ്‌ഡേറ്റുകൾ
```bash
# Check for azd updates
azd version

# Get current version
azd version

# View current configuration
azd config show
```

## 🔧 വിപുലമായ കമാൻഡുകൾ

### പൈപ്പ്‌ലൈൻ, CI/CD
```bash
# Configure GitHub Actions
azd pipeline config

# Configure Azure DevOps
azd pipeline config --provider azdo

# Inspect supported pipeline configuration options
azd pipeline config --help
```

### അടിസ്ഥാനസൗകര്യ മാനേജ്മെന്റ്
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

### പ്രോജക്റ്റ് വിവരങ്ങൾ
```bash
# Show project status and endpoints
azd show

# Show detailed project info as JSON
azd show --output json

# Get service endpoints
azd show --output json | jq '.services'
```

## 🤖 AI, എക്സ്റ്റൻഷൻ കമാൻഡുകൾ

### AZD എക്സ്റ്റൻഷനുകൾ

Foundry GA റഫറൻസ് 2026-11-09-ന് പുതുക്കി: `microsoft.foundry` 1.0 ബണ്ടിൽ, പ്രഖ്യാപിച്ചത് [2026 നവംബർ 5-ന്](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). ഉപയോഗിക്കുക `azd >= 1.37.0`; ഘടകങ്ങൾക്ക് സ്വതന്ത്രമായി പതിപ്പുകൾ നൽകുന്നു, കൂടാതെ ഓപ്ഷണൽ പ്രിവ്യൂ സവിശേഷതകൾക്ക് അവയുടെ സ്വന്തം നില തുടരും.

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

ഈ ബണ്ടിലിൽ evaluations, datasets, fine-tuning, അല്ലെങ്കിൽ custom models ഉൾപ്പെടുന്നില്ല. വ്യക്തിഗത core extensions ഇൻസ്റ്റാൾ ചെയ്യുന്നതിനുള്ള പിന്തുണ തുടരും. പിന്തുടരുക [GA ഹോസ്റ്റഡ്-ഏജന്റ് മാർഗ്ഗനിർദ്ദേശം](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) Python 3.13+, നിലവിലെ uv, അനുമതികൾ, മോഡൽ ക്വോട്ട എന്നിവയുള്ള, പ്രവർത്തിപ്പിക്കാവുന്ന ഒരു സാമ്പിളിനായി.

### AI ഏജന്റ് കമാൻഡുകൾ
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

`--template`/`-t` പകരം ഉപയോഗിക്കുന്നത്, ഒഴിവാക്കിയ `--manifest`/`-m` സ്പെല്ലിംഗിനെയാണ്; പഴയ മാനിഫെസ്റ്റുകൾ മൈഗ്രേറ്റ് ചെയ്യണം. നിലവിൽ agent-init ഓപ്ഷൻ ഇല്ല. Managed-harness, voice, ദീർഘകാലം പ്രവർത്തിക്കുന്ന പ്രിവ്യൂകൾക്ക് സ്വതന്ത്രമായ ഷെൽ `--host containerapp` CI പരിസ്ഥിതി ഓപ്റ്റ്-ഇൻ ആവശ്യമാണ്; കാണുക/AI CLI റഫറൻസ് [—](../docs/chapter-08-production/production-ai-practices.md#optional-preview-features).

പ്രാദേശിക പരിശോധനയിൽ ഇപ്പോഴും Azure മോഡൽ വിന്യസിക്കലുകൾ ഉപയോഗിക്കുകയും ചെലവുകൾ ഉണ്ടാകുകയും ചെയ്യും. വൃത്തിയാക്കാൻ, `azd down` പുതുതായി സൃഷ്ടിച്ച Foundry പ്രോജക്റ്റിന്റെ റിസോഴ്‌സ് ഗ്രൂപ്പ് ഇല്ലാതാക്കും; എന്നാൽ വീണ്ടും ഉപയോഗിച്ച പ്രോജക്റ്റിലെ റിസോഴ്‌സുകൾ അവിടെത്തന്നെ നിലനിർത്തും. നിങ്ങൾക്കുള്ളതും വേണ്ടാത്തതുമായ റിസോഴ്‌സുകൾ മാത്രം പ്രത്യേകം നീക്കം ചെയ്യുക.

### AI വിലയിരുത്തലുകളും ഒപ്റ്റിമൈസേഷനും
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

Agents beta.22 പഴയ evaluation കമാൻഡുകൾക്ക് പകരം `azd ai eval` ഇതിൽ നിന്നുള്ള `azure.ai.evaluations`ഉപയോഗിച്ചു. പുതിയ evaluation കോൺഫിഗറേഷനിൽ camelCase കീകളാണ് ഉപയോഗിക്കുന്നത്. Optimization `--config` ഒരു സ്വതന്ത്ര optimization API അഭ്യർത്ഥന സ്വീകരിക്കുന്നു, **അല്ല** പഴയ `eval.yaml` അല്ലെങ്കിൽ പുതിയത് `azure.eval.yaml`; ഉപയോഗിക്കുക `--eval`/`--eval-config` evaluation വീണ്ടും ഉപയോഗിക്കാൻ. കാണുക [evaluation സജ്ജീകരണം](../docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) കൂടാതെ [optimization മൈഗ്രേഷൻ](../docs/chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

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

റണ്ണർ ഭാഗം ഒരു പൂർണ്ണ workflow അല്ല. അവലോകനം ചെയ്ത evaluation കോൺഫിഗറേഷനും രഹസ്യമല്ലാത്ത അസറ്റുകളും കമ്മിറ്റ് ചെയ്യുക; dataset-ിന്/evaluator-ന്/മോഡൽ ആക്സസ് അനുവദിക്കുകയും ഓരോ ഘട്ടത്തിനും പ്രത്യേകം പരിസ്ഥിതി ഉപയോഗിക്കുകയും ചെയ്യുക. കാണുക [പ്രാമാണീകരിച്ച CI/CD ഉദാഹരണം](../docs/chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration).

### MCP സെർവർ (ആൽഫ)
```bash
# Start the MCP server for your project
azd mcp start

# Manage tool consent for MCP operations
azd copilot consent list
```

### അടിസ്ഥാനസൗകര്യ ജനറേഷൻ
```bash
# Generate IaC files from your project definition
azd infra generate

# Inspect supported infrastructure operations
azd infra --help
```

---

## 🎯 ദ്രുത പ്രവർത്തനരീതികൾ

### വികസന പ്രവർത്തനരീതി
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

### ഒന്നിലധികം പരിസ്ഥിതികളിലുള്ള പ്രവർത്തനരീതി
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

### പ്രശ്നപരിഹാര പ്രവർത്തനരീതി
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

## 🔍 ഡീബഗ്ഗിംഗ് കമാൻഡുകൾ

### ഡീബഗ് വിവരങ്ങൾ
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

### ടെംപ്ലേറ്റ് ഡീബഗ്ഗിംഗ്
```bash
# List available templates with details
azd template list --output json

# Show template information
azd template show <template-name>

# Inspect supported template operations
azd template --help
```

## 📁 ഫയൽ, ഡയറക്ടറി കമാൻഡുകൾ

### പ്രോജക്റ്റ് ഘടന
```bash
# Show current directory structure
tree /f  # Windows
find . -type f  # Linux/macOS

# Navigate to your project's directory
cd /path/to/your/project

# Show azd configuration directory
echo $AZD_CONFIG_DIR  # Usually ~/.azd
```

## 🎨 ഔട്ട്പുട്ട് ഫോർമാറ്റിംഗ്

### JSON ഔട്ട്പുട്ട്
```bash
# Get JSON output for scripting
azd show --output json
azd env list --output json
azd config show --output json

# Parse with jq
azd show --output json | jq -r '.services.web.ingressUrl'
azd env get-values --output json | jq -r '.DATABASE_URL'
```

### പട്ടിക ഔട്ട്പുട്ട്
```bash
# Human-readable environment table
azd env list

# View deployed services
azd show --output json | jq '.services | keys'
```

## 🔧 സാധാരണ കമാൻഡ് കൂട്ടങ്ങൾ

### ഹെൽത്ത് ചെക്ക് സ്ക്രിപ്റ്റ്
```bash
#!/bin/bash
# Quick health check
azd show
azd env get-values
azd monitor --logs
```

### വിന്യസിക്കൽ സാധൂകരണം
```bash
#!/bin/bash
# Pre-deployment validation
azd show
azd provision --preview  # Preview changes before deploying
az account show
```

### പരിസ്ഥിതി താരതമ്യം
```bash
#!/bin/bash
# Compare environments
for env in dev staging production; do
    echo "=== $env ==="
    azd show --environment "$env" --output json | jq '.services'
done
```

### റിസോഴ്‌സ് വൃത്തിയാക്കൽ സ്ക്രിപ്റ്റ്
```bash
#!/bin/bash
# Review environments, then explicitly select the one to remove
azd env list
azd down --environment <environment-name>
```

## 📝 പരിസ്ഥിതി വേരിയബിളുകൾ

### സാധാരണ പരിസ്ഥിതി വേരിയബിളുകൾ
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

## 🚨 അടിയന്തര കമാൻഡുകൾ

### ദ്രുത പരിഹാരങ്ങൾ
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

### വീണ്ടെടുക്കൽ കമാൻഡുകൾ
```bash
# Inspect before retrying; deletion/purge is not a routine recovery step
azd show
azd provision --debug

# Reprovision infrastructure only
azd provision

# Redeploy application only
azd deploy
```

## 💡 മികച്ച പ്രയോഗങ്ങൾ

### വേഗത്തിലുള്ള പ്രവർത്തനത്തിനുള്ള അപരനാമങ്ങൾ
```bash
# Add to your .bashrc or .zshrc
alias azdup='azd up'
alias azdm='azd monitor --live'
alias azds='azd show --output json'
alias azde='azd env'
```

### ഫംഗ്ഷൻ കുറുക്കുവഴികൾ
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

## 📖 സഹായവും ഡോക്യുമെന്റേഷനും

### സഹായം നേടൽ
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

### ഡോക്യുമെന്റേഷൻ ലിങ്കുകൾ
```bash
# Open documentation in browser
azd docs

# Show template documentation
azd template show <template-name> --docs
```

---

**നുറുങ്ങ്**: ഈ ചീറ്റ് ഷീറ്റ് ബുക്ക്മാർക്ക് ചെയ്ത് ഉപയോഗിക്കുക `Ctrl+F` ആവശ്യമായ കമാൻഡുകൾ വേഗത്തിൽ കണ്ടെത്താൻ!

---

**നാവിഗേഷൻ**
- **മുമ്പത്തെ പാഠം**: [മുൻപരിശോധനകൾ](../docs/chapter-06-pre-deployment/preflight-checks.md)
- **അടുത്ത പാഠം**: [പദാവലി](glossary.md)

---

> **💡 നിങ്ങളുടെ എഡിറ്ററിൽ Azure കമാൻഡ് സഹായം വേണോ?** ഇൻസ്റ്റാൾ ചെയ്യുക [Microsoft Azure Agent Skills](https://skills.sh/microsoft/github-copilot-for-azure) ഉപയോഗിച്ച് `npx skills add microsoft/github-copilot-for-azure` — AI, Foundry, വിന്യസിക്കൽ, ഡയഗ്നോസ്റ്റിക്സ് എന്നിവയ്ക്കും മറ്റുമായി 37 skills.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->