# Command Cheat Sheet - မရှိမဖြစ် AZD Commands များ

**အခန်းအားလုံးအတွက် အမြန်ကိုးကားရန်**
- **📚 သင်တန်း ပင်မစာမျက်နှာ**: [စတင်သူများအတွက် AZD](../README.md)
- **📖 အမြန်စတင်ရန်**: [အခန်း ၁: အခြေခံနှင့် အမြန်စတင်ခြင်း](../README.md#-chapter-1-foundation--quick-start)
- **🤖 AI Commands များ**: [အခန်း ၂: AI ကိုဦးစားပေးသော ဖွံ့ဖြိုးရေး](../README.md#-chapter-2-ai-first-development-recommended-for-ai-developers)
- **🔧 အဆင့်မြင့်**: [အခန်း ၄: Infrastructure as Code](../README.md#️-chapter-4-infrastructure-as-code--deployment)

## မိတ်ဆက်

ဤပြည့်စုံသော အမြန်ကိုးကားလမ်းညွှန်တွင် အသုံးများဆုံး Azure Developer CLI commands များကို အမျိုးအစားအလိုက် လက်တွေ့ဥပမာများနှင့်အတူ စုစည်းဖော်ပြထားသည်။ azd ပရောဂျက်များဖြင့် ဖွံ့ဖြိုးရေးလုပ်ဆောင်ခြင်း၊ ပြဿနာဖြေရှင်းခြင်းနှင့် နေ့စဉ်လုပ်ငန်းဆောင်တာများ ပြုလုပ်ရာတွင် အမြန်ရှာဖွေကိုးကားရန် အထူးသင့်လျော်သည်။

## သင်ယူမှု ရည်မှန်းချက်များ

ဤအမြန်ကိုးကားလမ်းညွှန်ကို အသုံးပြုခြင်းဖြင့် သင်သည်—
- မရှိမဖြစ် Azure Developer CLI commands များနှင့် syntax ကို ချက်ချင်းရယူနိုင်မည်
- လုပ်ဆောင်ချက်အမျိုးအစားများနှင့် အသုံးပြုမှုအခြေအနေများအလိုက် command များ စုစည်းထားပုံကို နားလည်မည်
- အသုံးများသော ဖွံ့ဖြိုးရေးနှင့် deployment အခြေအနေများအတွက် လက်တွေ့ဥပမာများကို ကိုးကားနိုင်မည်
- ပြဿနာများကို အမြန်ဖြေရှင်းရန် troubleshooting commands များကို အသုံးပြုနိုင်မည်
- အဆင့်မြင့် configuration နှင့် စိတ်ကြိုက်ပြင်ဆင်နိုင်သည့် ရွေးချယ်စရာများကို ထိရောက်စွာ ရှာဖွေနိုင်မည်
- ပတ်ဝန်းကျင်စီမံခန့်ခွဲမှုနှင့် ပတ်ဝန်းကျင်မျိုးစုံလုပ်ငန်းစဉ်ဆိုင်ရာ commands များကို ရှာဖွေနိုင်မည်

## သင်ယူမှု ရလဒ်များ

ဤအမြန်ကိုးကားလမ်းညွှန်ကို ပုံမှန်ကိုးကားအသုံးပြုပါက သင်သည်—
- စာရွက်စာတမ်းအပြည့်အစုံကို ပြန်မကြည့်ဘဲ azd commands များကို ယုံကြည်စိတ်ချစွာ လုပ်ဆောင်နိုင်မည်
- သင့်လျော်သော စစ်ဆေးရေး commands များဖြင့် အဖြစ်များသော ပြဿနာများကို အမြန်ဖြေရှင်းနိုင်မည်
- ပတ်ဝန်းကျင်များစွာနှင့် deployment အခြေအနေများကို ထိရောက်စွာ စီမံခန့်ခွဲနိုင်မည်
- လိုအပ်သလို azd ၏ အဆင့်မြင့်လုပ်ဆောင်ချက်များနှင့် configuration ရွေးချယ်စရာများကို အသုံးချနိုင်မည်
- စနစ်တကျ command အစီအစဉ်များကို အသုံးပြု၍ deployment ပြဿနာများကို ဖြေရှင်းနိုင်မည်
- azd ၏ ဖြတ်လမ်းများနှင့် ရွေးချယ်စရာများကို ထိရောက်စွာအသုံးပြုခြင်းဖြင့် လုပ်ငန်းစဉ်များကို ပိုမိုကောင်းမွန်အောင် ပြုလုပ်နိုင်မည်

## စတင်အသုံးပြုရန် Commands များ

### အထောက်အထားစိစစ်ခြင်း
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

### ပရောဂျက် စတင်ပြင်ဆင်ခြင်း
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

## အဓိက Deployment Commands များ

### Deployment လုပ်ငန်းစဉ် အပြည့်အစုံ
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

### Infrastructure သီးသန့်
```bash
# Provision Azure resources
azd provision

# 🧪 Preview infrastructure changes
azd provision --preview
# Uses provider-specific planning (Bicep what-if / Terraform plan)
# It can require Azure reads and can run configured lifecycle hooks
```

### Application သီးသန့်
```bash
# Deploy application code
azd deploy

# Deploy specific service
azd deploy web
azd deploy api

# Deploy all services
azd deploy --all
```

### တည်ဆောက်ခြင်းနှင့် Package ပြုလုပ်ခြင်း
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

> **`azd restore`** သင့်အက်ပ်၏ မှီခိုမှုများကို ဒေါင်းလုဒ်လုပ်သည် (npm, pip, NuGet, Maven စသည်တို့). ၎င်းသည် အလိုအလျောက် လုပ်ဆောင်သည် `azd package` နှင့် `azd deploy`အတွင်း၊ ထို့ကြောင့် ၎င်းကို တိုက်ရိုက်ခေါ်သုံးရခဲသည်—မှီခိုမှုများကို ကြိုတင်ရယူရန် ၎င်းကို ကိုယ်တိုင်လုပ်ဆောင်ပါ (ဥပမာ၊ CI cache ကို ကြိုတင်ဖြည့်ရန် သို့မဟုတ် နောက်ပိုင်းတွင် အင်တာနက်မရှိဘဲ အလုပ်လုပ်ရန်).

> **`azd package`** အက်ပ်ဝန်ဆောင်မှုကို deploy မလုပ်ဘဲ deploy လုပ်ရန်အသင့်ဖြစ်သော artifact ကို ပြင်ဆင်ပေးသည်။ ၎င်း၏အပြုအမူသည် အသုံးပြုသည့် language နှင့် host ပေါ်မူတည်သည်။ Container ကို package ပြုလုပ်ရာတွင် Azure remote builds ကို အသုံးပြုပြီး image များကို registry သို့ publish လုပ်နိုင်သောကြောင့် Azure နှင့်ချိတ်ဆက်မှုမရှိဘဲ လုပ်ဆောင်နိုင်သည်၊ သို့မဟုတ် Azure တွင် write လုပ်ဆောင်မှုမရှိဟု အာမခံ၍မရပါ။ `azd deploy` အလိုအလျောက် package ပြုလုပ်နိုင်သည်။ Artifact တစ်ခုလိုအပ်သည့်အခါ သို့မဟုတ် build ကို စစ်ဆေးလိုသည့်အခါ သီးခြား package အဆင့်ကို အသုံးပြုပါ။


## 🌍 ပတ်ဝန်းကျင် စီမံခန့်ခွဲမှု

### ပတ်ဝန်းကျင် လုပ်ဆောင်ချက်များ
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

### ပတ်ဝန်းကျင် Variables များ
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

ပတ်ဝန်းကျင်ဖိုင်များတွင် ဖတ်ရှုနိုင်သော plain text များ ပါဝင်သည်။ ၎င်းတို့ကို `azd env set` လျှို့ဝှက်ချက်များ သိမ်းဆည်းရာအဖြစ် မယူဆပါနှင့်။ လိုအပ်သလို Key Vault references သို့မဟုတ် managed identity ကို အသုံးပြုပါ။

## ⚙️ Configuration Commands များ

### Global Configuration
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

### ပရောဂျက် Configuration
```bash
# Inspect user configuration (this is not azure.yaml validation)
azd config show

# Show project information
azd show

# Get service endpoints
azd show --output json
```

## 📊 စောင့်ကြည့်ခြင်းနှင့် ရောဂါရှာဖွေခြင်း

### စောင့်ကြည့်မှု Dashboard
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

Application Insights ကို template တွင် ပြင်ဆင်သတ်မှတ်ထားရမည်။ AZD ၏ Live Metrics ရွေးချယ်စရာကို Python အက်ပ်များအတွက် လက်ရှိ မပံ့ပိုးသေးပါ။ ၎င်းအစား overview၊ logs သို့မဟုတ် နမူနာတွင် မှတ်တမ်းတင်ဖော်ပြထားသော tracing လုပ်ငန်းစဉ်ကို အသုံးပြုပါ။

### Container Logs များကို ကြည့်ရှုခြင်း
```bash
# View logs via Azure CLI (for Container Apps)
az containerapp logs show --name <app-name> --resource-group <rg-name>

# Follow logs in real-time
az containerapp logs show --name <app-name> --resource-group <rg-name> --follow

# View logs from Azure Portal
azd monitor --logs
```

### Log Analytics Queries များ
```bash
# Access Log Analytics via Azure Portal
azd monitor --logs

# Query logs using Azure CLI
az monitor log-analytics query \
  --workspace <workspace-id> \
  --analytics-query "AppTraces | where TimeGenerated > ago(1h)"
```

## 🛠️ ထိန်းသိမ်းပြုပြင်ရေး Commands များ

### ရှင်းလင်းခြင်း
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

### အပ်ဒိတ်များ
```bash
# Check for azd updates
azd version

# Get current version
azd version

# View current configuration
azd config show
```

## 🔧 အဆင့်မြင့် Commands များ

### Pipeline နှင့် CI/CD
```bash
# Configure GitHub Actions
azd pipeline config

# Configure Azure DevOps
azd pipeline config --provider azdo

# Inspect supported pipeline configuration options
azd pipeline config --help
```

### Infrastructure စီမံခန့်ခွဲမှု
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

### ပရောဂျက် အချက်အလက်
```bash
# Show project status and endpoints
azd show

# Show detailed project info as JSON
azd show --output json

# Get service endpoints
azd show --output json | jq '.services'
```

## 🤖 AI နှင့် Extensions Commands များ

### AZD Extensions များ

Foundry GA ကိုးကားချက်ကို 2026-11-09 တွင် အပ်ဒိတ်လုပ်ထားသည်: `microsoft.foundry` 2026-11-05 တွင် ကြေညာခဲ့သော [2026 ခုနှစ်၊ နိုဝင်ဘာလ ၅ ရက်](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)။ အသုံးပြုပါ `azd >= 1.37.0`; အစိတ်အပိုင်းများ၏ version များကို သီးခြားစီ သတ်မှတ်ထားပြီး စိတ်ကြိုက်အသုံးပြုနိုင်သော preview လုပ်ဆောင်ချက်များသည် ၎င်းတို့၏ကိုယ်ပိုင်အခြေအနေကို ဆက်လက်ထိန်းသိမ်းထားသည်။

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

ဤ bundle တွင် evaluations၊ datasets၊ fine-tuning သို့မဟုတ် custom models များ မပါဝင်ပါ။ အဓိက extension တစ်ခုချင်းစီကို သီးခြားထည့်သွင်းခြင်းကို ဆက်လက်ပံ့ပိုးထားသည်။ [GA hosted-agent လမ်းညွှန်](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) တွင် Python 3.13+၊ လက်ရှိ uv၊ permissions နှင့် model quota များပါဝင်သည့် လုပ်ဆောင်နိုင်သော နမူနာကို ကြည့်ပါ။

### AI Agent Commands များ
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

`--template`/`-t` ယခုအစား အသုံးပြုသည် `--manifest`/`-m` deprecated လုပ်ထားသော စာလုံးပေါင်းပုံစံ။ ရှေးဟောင်း manifests များကို ပြောင်းရွှေ့ပြင်ဆင်ရန် လိုအပ်သည်။ လက်ရှိတွင် agent-init `--host containerapp` ရွေးချယ်စရာ မရှိပါ။ Managed-harness၊ voice နှင့် long-running preview များအတွက် shell/နှင့် CI ပတ်ဝန်းကျင် opt-in များကို သီးခြားလိုအပ်သည်။ ကြည့်ရန် [AI CLI ကိုးကားလမ်းညွှန်](../docs/chapter-08-production/production-ai-practices.md#optional-preview-features).

Local စမ်းသပ်မှုတွင်လည်း Azure model deployments များကို အသုံးပြုရပြီး ကုန်ကျစရိတ်ရှိသည်။ ရှင်းလင်းရန်၊ `azd down` အသစ်ဖန်တီးထားသော Foundry ပရောဂျက်၏ resource group ကို ဖျက်ပေးသော်လည်း ပြန်လည်အသုံးပြုထားသော ပရောဂျက်၏ resources များကို မဖျက်ဘဲ ချန်ထားသည်။ သင်ပိုင်ဆိုင်သော မလိုအပ်သည့် resources များကိုသာ သီးခြားဖယ်ရှားပါ။

### AI အကဲဖြတ်ခြင်းနှင့် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း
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

Agents beta.22 တွင် ရှေးဟောင်း evaluation commands များကို အစားထိုးပြီး `azd ai eval` ကို အသုံးပြုသည် `azure.ai.evaluations`။ Evaluation configuration အသစ်တွင် camelCase keys များကို အသုံးပြုသည်။ Optimization `--config` သည် သီးခြား optimization API request တစ်ခုကို လက်ခံသည်၊ **မဟုတ်** ရှေးဟောင်း `eval.yaml` သို့မဟုတ် အသစ် `azure.eval.yaml`; evaluation ကို ပြန်လည်အသုံးပြုရန် အသုံးပြုပါ `--eval`/`--eval-config` ။ ကြည့်ရန် [evaluation ပြင်ဆင်သတ်မှတ်ခြင်း](../docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) နှင့် [optimization သို့ ပြောင်းရွှေ့ခြင်း](../docs/chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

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

Runner fragment သည် လုပ်ငန်းစဉ်အပြည့်အစုံ မဟုတ်ပါ။ ပြန်လည်သုံးသပ်ပြီးသော evaluation configuration နှင့် လျှို့ဝှက်မဟုတ်သော assets များကို commit လုပ်ပါ။ dataset/evaluator/နှင့် model အသုံးပြုခွင့်ပေးပြီး အဆင့်တစ်ခုစီအတွက် သီးခြား environment ကို အသုံးပြုပါ။ ကြည့်ရန် [အထောက်အထားစိစစ်ထားသော CI/CD နမူနာ](../docs/chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration).

### MCP Server (Alpha)
```bash
# Start the MCP server for your project
azd mcp start

# Manage tool consent for MCP operations
azd copilot consent list
```

### Infrastructure ဖန်တီးခြင်း
```bash
# Generate IaC files from your project definition
azd infra generate

# Inspect supported infrastructure operations
azd infra --help
```

---

## 🎯 အမြန်လုပ်ငန်းစဉ်များ

### ဖွံ့ဖြိုးရေး လုပ်ငန်းစဉ်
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

### ပတ်ဝန်းကျင်မျိုးစုံ လုပ်ငန်းစဉ်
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

### ပြဿနာဖြေရှင်းရေး လုပ်ငန်းစဉ်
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

## 🔍 အမှားရှာဖွေခြင်း Commands များ

### အမှားရှာဖွေရေး အချက်အလက်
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

### Template အမှားရှာဖွေခြင်း
```bash
# List available templates with details
azd template list --output json

# Show template information
azd template show <template-name>

# Inspect supported template operations
azd template --help
```

## 📁 ဖိုင်နှင့် လမ်းညွှန် Commands များ

### ပရောဂျက် ဖွဲ့စည်းပုံ
```bash
# Show current directory structure
tree /f  # Windows
find . -type f  # Linux/macOS

# Navigate to your project's directory
cd /path/to/your/project

# Show azd configuration directory
echo $AZD_CONFIG_DIR  # Usually ~/.azd
```

## 🎨 Output ပုံစံချခြင်း

### JSON Output
```bash
# Get JSON output for scripting
azd show --output json
azd env list --output json
azd config show --output json

# Parse with jq
azd show --output json | jq -r '.services.web.ingressUrl'
azd env get-values --output json | jq -r '.DATABASE_URL'
```

### Table Output
```bash
# Human-readable environment table
azd env list

# View deployed services
azd show --output json | jq '.services | keys'
```

## 🔧 အသုံးများသော Command ပေါင်းစပ်မှုများ

### အခြေအနေစစ်ဆေးရေး Script
```bash
#!/bin/bash
# Quick health check
azd show
azd env get-values
azd monitor --logs
```

### Deployment အတည်ပြုစစ်ဆေးခြင်း
```bash
#!/bin/bash
# Pre-deployment validation
azd show
azd provision --preview  # Preview changes before deploying
az account show
```

### ပတ်ဝန်းကျင်များကို နှိုင်းယှဉ်ခြင်း
```bash
#!/bin/bash
# Compare environments
for env in dev staging production; do
    echo "=== $env ==="
    azd show --environment "$env" --output json | jq '.services'
done
```

### Resource ရှင်းလင်းရေး Script
```bash
#!/bin/bash
# Review environments, then explicitly select the one to remove
azd env list
azd down --environment <environment-name>
```

## 📝 ပတ်ဝန်းကျင် Variables များ

### အသုံးများသော ပတ်ဝန်းကျင် Variables များ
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

## 🚨 အရေးပေါ် Commands များ

### အမြန်ပြင်ဆင်မှုများ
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

### ပြန်လည်ရယူရေး Commands များ
```bash
# Inspect before retrying; deletion/purge is not a routine recovery step
azd show
azd provision --debug

# Reprovision infrastructure only
azd provision

# Redeploy application only
azd deploy
```

## 💡 အသုံးဝင်သော အကြံပြုချက်များ

### လုပ်ငန်းစဉ် ပိုမြန်စေမည့် Aliases များ
```bash
# Add to your .bashrc or .zshrc
alias azdup='azd up'
alias azdm='azd monitor --live'
alias azds='azd show --output json'
alias azde='azd env'
```

### Function ဖြတ်လမ်းများ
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

## 📖 အကူအညီနှင့် စာရွက်စာတမ်းများ

### အကူအညီ ရယူခြင်း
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

### စာရွက်စာတမ်း လင့်ခ်များ
```bash
# Open documentation in browser
azd docs

# Show template documentation
azd template show <template-name> --docs
```

---

**အကြံပြုချက်**: ဤအမြန်ကိုးကားလမ်းညွှန်ကို Bookmark လုပ်ထားပြီး `Ctrl+F` လိုအပ်သော commands များကို အမြန်ရှာဖွေရန် အသုံးပြုပါ!

---

**လမ်းညွှန်**
- **ယခင်သင်ခန်းစာ**: [ကြိုတင်စစ်ဆေးမှုများ](../docs/chapter-06-pre-deployment/preflight-checks.md)
- **နောက်သင်ခန်းစာ**: [ဝေါဟာရစာရင်း](glossary.md)

---

> **💡 သင့် editor ထဲတွင် Azure commands များအတွက် အကူအညီ လိုပါသလား?** ထည့်သွင်းပါ [Microsoft Azure Agent Skills](https://skills.sh/microsoft/github-copilot-for-azure) ကို `npx skills add microsoft/github-copilot-for-azure` ဖြင့် — AI၊ Foundry၊ deployment၊ diagnostics နှင့် အခြားအရာများအတွက် skills ၃၇ ခု။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->