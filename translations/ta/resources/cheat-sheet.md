# கட்டளை ஏமாற்றுத் தாள் - அத்தியாவசிய AZD கட்டளைகள்

**அனைத்து அத்தியாயங்களுக்குமான விரைவு குறிப்பு**
- **📚 பாடநெறி முகப்பு**: [தொடக்கநிலையாளர்களுக்கான AZD](../README.md)
- **📖 விரைவு தொடக்கம்**: [அத்தியாயம் 1: அடித்தளம் மற்றும் விரைவு தொடக்கம்](../README.md#-chapter-1-foundation--quick-start)
- **🤖 AI கட்டளைகள்**: [அத்தியாயம் 2: AI-முதன்மை மேம்பாடு](../README.md#-chapter-2-ai-first-development-recommended-for-ai-developers)
- **🔧 மேம்பட்டவை**: [அத்தியாயம் 4: குறியீடாக உள்கட்டமைப்பு](../README.md#️-chapter-4-infrastructure-as-code--deployment)

## அறிமுகம்

இந்த விரிவான ஏமாற்றுத் தாள், பொதுவாகப் பயன்படுத்தப்படும் Azure Developer CLI கட்டளைகளை, நடைமுறை எடுத்துக்காட்டுகளுடன் வகைகளாக ஒழுங்குபடுத்தி விரைவாகப் பார்க்க உதவுகிறது. azd திட்டங்களுடன் மேம்பாடு, சிக்கல் தீர்த்தல் மற்றும் அன்றாடச் செயல்பாடுகளின்போது விரைவாகத் தகவல் காண இது மிகவும் பயனுள்ளதாக இருக்கும்.

## கற்றல் இலக்குகள்

இந்த ஏமாற்றுத் தாளைப் பயன்படுத்துவதன் மூலம், நீங்கள்:
- அத்தியாவசிய Azure Developer CLI கட்டளைகளையும் தொடரமைப்பையும் உடனடியாக அணுகலாம்
- செயல்பாட்டு வகைகள் மற்றும் பயன்பாட்டு நிலைகளின் அடிப்படையில் கட்டளைகள் எவ்வாறு ஒழுங்குபடுத்தப்பட்டுள்ளன என்பதைப் புரிந்துகொள்ளலாம்
- பொதுவான மேம்பாடு மற்றும் வெளியீட்டுச் சூழல்களுக்கான நடைமுறை எடுத்துக்காட்டுகளைப் பார்க்கலாம்
- சிக்கல்களை விரைவாகத் தீர்க்கும் கட்டளைகளை அணுகலாம்
- மேம்பட்ட உள்ளமைவு மற்றும் தனிப்பயனாக்க விருப்பங்களைத் திறம்படக் கண்டறியலாம்
- சூழல் மேலாண்மை மற்றும் பல-சூழல் பணிப்பாய்வுக் கட்டளைகளைக் கண்டறியலாம்

## கற்றல் விளைவுகள்

இந்த ஏமாற்றுத் தாளைத் தொடர்ந்து பயன்படுத்துவதன் மூலம், நீங்கள்:
- முழு ஆவணத்தையும் பார்க்காமல் azd கட்டளைகளை நம்பிக்கையுடன் இயக்கலாம்
- பொருத்தமான கண்டறிதல் கட்டளைகளைப் பயன்படுத்தி பொதுவான சிக்கல்களை விரைவாகத் தீர்க்கலாம்
- பல சூழல்களையும் வெளியீட்டுச் சூழல்களையும் திறம்பட நிர்வகிக்கலாம்
- தேவைக்கேற்ப மேம்பட்ட azd அம்சங்களையும் உள்ளமைவு விருப்பங்களையும் பயன்படுத்தலாம்
- முறையான கட்டளைத் தொடர்களைப் பயன்படுத்தி வெளியீட்டுச் சிக்கல்களைத் தீர்க்கலாம்
- azd குறுக்குவழிகளையும் விருப்பங்களையும் திறம்படப் பயன்படுத்தி பணிப்பாய்வுகளை மேம்படுத்தலாம்

## தொடங்குவதற்கான கட்டளைகள்

### அங்கீகாரம்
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

### திட்டத் தொடக்கம்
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

## முக்கிய வெளியீட்டுக் கட்டளைகள்

### முழுமையான வெளியீட்டுப் பணிப்பாய்வு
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

### உள்கட்டமைப்பு மட்டும்
```bash
# Provision Azure resources
azd provision

# 🧪 Preview infrastructure changes
azd provision --preview
# Uses provider-specific planning (Bicep what-if / Terraform plan)
# It can require Azure reads and can run configured lifecycle hooks
```

### பயன்பாடு மட்டும்
```bash
# Deploy application code
azd deploy

# Deploy specific service
azd deploy web
azd deploy api

# Deploy all services
azd deploy --all
```

### உருவாக்கி தொகுப்பாக்குதல்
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

> **`azd restore`** உங்கள் பயன்பாட்டின் சார்புநிலைகளைப் பதிவிறக்குகிறது (npm, pip, NuGet, Maven போன்றவை). இது தானாக இயங்கும் நேரங்கள் `azd package` மற்றும் `azd deploy`ஆகவே, இதை நீங்கள் நேரடியாக அரிதாகவே அழைப்பீர்கள்—சார்புநிலைகளை முன்கூட்டியே பெற இதை கைமுறையாக இயக்கவும் (எடுத்துக்காட்டாக, CI தற்காலிக சேமிப்பை முன்கூட்டியே நிரப்ப அல்லது பின்னர் இணையமின்றிப் பணிபுரிய).

> **`azd package`** பயன்பாட்டுச் சேவையை வெளியிடாமல், வெளியிடத் தயாரான கலைப்பொருளை உருவாக்குகிறது. இதன் செயல்பாடு மொழியையும் ஹோஸ்டையும் பொறுத்தது: கன்டெய்னர் தொகுப்பாக்கத்தில் Azure தொலைநிலை உருவாக்கங்களைப் பயன்படுத்தி, படிமங்களைப் பதிவேட்டில் வெளியிடலாம்; எனவே இது அவசியமாக இணையமற்றதாகவோ Azure-இல் எழுதும் செயல்கள் இல்லாததாகவோ இருக்காது. `azd deploy` தானாகவே தொகுப்பாக்க முடியும்; கலைப்பொருள் அல்லது உருவாக்கச் சரிபார்ப்பு தேவைப்படும்போது தனியான தொகுப்பாக்கப் படியைப் பயன்படுத்தவும்.


## 🌍 சூழல் மேலாண்மை

### சூழல் செயல்பாடுகள்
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

### சூழல் மாறிகள்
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

சூழல் கோப்புகள் எளிய உரையாக இருக்கும். இவற்றை `azd env set` ரகசியங்களைச் சேமிக்கும் இடமாகக் கருத வேண்டாம்; பொருத்தமான இடங்களில் Key Vault குறிப்புகள் அல்லது நிர்வகிக்கப்பட்ட அடையாளத்தைப் பயன்படுத்தவும்.

## ⚙️ உள்ளமைவுக் கட்டளைகள்

### உலகளாவிய உள்ளமைவு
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

### திட்ட உள்ளமைவு
```bash
# Inspect user configuration (this is not azure.yaml validation)
azd config show

# Show project information
azd show

# Get service endpoints
azd show --output json
```

## 📊 கண்காணிப்பு மற்றும் கண்டறிதல்

### கண்காணிப்புப் பலகை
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

Application Insights-ஐ வார்ப்புருவில் உள்ளமைத்திருக்க வேண்டும். Python பயன்பாடுகளுக்கு AZD-இன் Live Metrics விருப்பம் தற்போது ஆதரிக்கப்படவில்லை; அதற்குப் பதிலாக மேலோட்டம், பதிவுகள் அல்லது மாதிரியில் ஆவணப்படுத்தப்பட்டுள்ள தடமறிதல் பணிப்பாய்வைப் பயன்படுத்தவும்.

### கன்டெய்னர் பதிவுகளைப் பார்ப்பது
```bash
# View logs via Azure CLI (for Container Apps)
az containerapp logs show --name <app-name> --resource-group <rg-name>

# Follow logs in real-time
az containerapp logs show --name <app-name> --resource-group <rg-name> --follow

# View logs from Azure Portal
azd monitor --logs
```

### Log Analytics வினவல்கள்
```bash
# Access Log Analytics via Azure Portal
azd monitor --logs

# Query logs using Azure CLI
az monitor log-analytics query \
  --workspace <workspace-id> \
  --analytics-query "AppTraces | where TimeGenerated > ago(1h)"
```

## 🛠️ பராமரிப்புக் கட்டளைகள்

### சுத்தம் செய்தல்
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

### புதுப்பிப்புகள்
```bash
# Check for azd updates
azd version

# Get current version
azd version

# View current configuration
azd config show
```

## 🔧 மேம்பட்ட கட்டளைகள்

### பணிப்பாய்வு மற்றும் CI/CD
```bash
# Configure GitHub Actions
azd pipeline config

# Configure Azure DevOps
azd pipeline config --provider azdo

# Inspect supported pipeline configuration options
azd pipeline config --help
```

### உள்கட்டமைப்பு மேலாண்மை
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

### திட்டத் தகவல்
```bash
# Show project status and endpoints
azd show

# Show detailed project info as JSON
azd show --output json

# Get service endpoints
azd show --output json | jq '.services'
```

## 🤖 AI மற்றும் நீட்டிப்புக் கட்டளைகள்

### AZD நீட்டிப்புகள்

Foundry GA குறிப்பு 2026-11-09 அன்று புதுப்பிக்கப்பட்டது: `microsoft.foundry` 1.0 தொகுப்பு, அறிவிக்கப்பட்டது [நவம்பர் 5, 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). இதைப் பயன்படுத்தவும் `azd >= 1.37.0`; கூறுகள் தனித்தனியாகப் பதிப்பிடப்படுகின்றன; விருப்பமான முன்னோட்ட அம்சங்கள் ஒவ்வொன்றும் தங்களுக்குரிய நிலையைத் தக்கவைத்துக் கொள்கின்றன.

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

இந்தத் தொகுப்பில் மதிப்பீடுகள், தரவுத்தொகுப்புகள், நுணுக்கப் பயிற்சி அல்லது தனிப்பயன் மாதிரிகள் சேர்க்கப்படவில்லை. தனித்தனி அடிப்படை நீட்டிப்புகளை நிறுவுவது தொடர்ந்து ஆதரிக்கப்படுகிறது. பின்வரும் வழிகாட்டியைப் பின்பற்றவும் [GA ஹோஸ்ட் செய்யப்பட்ட முகவர் வழிகாட்டி](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) Python 3.13+, தற்போதைய uv, அனுமதிகள் மற்றும் மாதிரி ஒதுக்கீட்டைக் கொண்டே இயக்கக்கூடிய மாதிரிக்காக.

### AI முகவர் கட்டளைகள்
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

`--template`/`-t` நீக்கப்பட்ட பழைய எழுத்துமுறைக்குப் பதிலாகப் பயன்படுத்தப்படுகிறது `--manifest`/`-m` ; பழைய மேனிஃபெஸ்ட்களுக்கு இடமாற்றம் தேவை. தற்போது agent-init `--host containerapp` விருப்பம் இல்லை. நிர்வகிக்கப்பட்ட harness, குரல் மற்றும் நீண்டநேர முன்னோட்ட அம்சங்களுக்கு தனித்தனி ஷெல்/CI சூழல் ஒப்புதல்கள் தேவை; பார்க்கவும் [AI CLI குறிப்பு](../docs/chapter-08-production/production-ai-practices.md#optional-preview-features).

உள்ளகச் சோதனைகளிலும் Azure மாதிரி வெளியீடுகள் பயன்படுத்தப்படுவதால் கட்டணங்கள் ஏற்படும். சுத்தம் செய்ய, `azd down` புதிதாக உருவாக்கப்பட்ட Foundry திட்டத்தின் வளக் குழுவை நீக்குகிறது; ஆனால் மீண்டும் பயன்படுத்தப்படும் திட்டத்தின் வளங்களை அப்படியே விட்டுவிடுகிறது. உங்களுக்குச் சொந்தமான தேவையற்ற வளங்களை மட்டும் தனியாக அகற்றவும்.

### AI மதிப்பீடுகள் மற்றும் மேம்படுத்தல்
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

Agents beta.22, பழைய மதிப்பீட்டுக் கட்டளைகளுக்குப் பதிலாக `azd ai eval` இருந்து `azure.ai.evaluations`பயன்படுத்துகிறது. புதிய மதிப்பீட்டு உள்ளமைவில் camelCase விசைகள் பயன்படுத்தப்படுகின்றன. மேம்படுத்தல் `--config` தனித்த மேம்படுத்தல் API கோரிக்கையை ஏற்கிறது; **அல்ல** பழைய `eval.yaml` அல்லது புதிய `azure.eval.yaml`; மறுபயன்பாட்டு மதிப்பீட்டிற்கு இதைப் பயன்படுத்தவும் `--eval`/`--eval-config` . பார்க்கவும் [மதிப்பீட்டு அமைப்பு](../docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) மற்றும் [மேம்படுத்தல் இடமாற்றம்](../docs/chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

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

இயக்கி பகுதி முழுமையான பணிப்பாய்வு அல்ல. மதிப்பாய்வு செய்யப்பட்ட மதிப்பீட்டு உள்ளமைவையும் ரகசியமற்ற சொத்துகளையும் commit செய்து, தரவுத்தொகுப்புக்கான/மதிப்பீட்டாளர்/மாதிரி அணுகலை வழங்கி, ஒவ்வொரு கட்டத்திற்கும் ஒரு சூழலைப் பயன்படுத்தவும். பார்க்கவும் [அங்கீகரிக்கப்பட்ட CI/CD எடுத்துக்காட்டு](../docs/chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration).

### MCP சேவையகம் (ஆல்பா)
```bash
# Start the MCP server for your project
azd mcp start

# Manage tool consent for MCP operations
azd copilot consent list
```

### உள்கட்டமைப்பு உருவாக்கம்
```bash
# Generate IaC files from your project definition
azd infra generate

# Inspect supported infrastructure operations
azd infra --help
```

---

## 🎯 விரைவு பணிப்பாய்வுகள்

### மேம்பாட்டுப் பணிப்பாய்வு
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

### பல-சூழல் பணிப்பாய்வு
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

### சிக்கல் தீர்க்கும் பணிப்பாய்வு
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

## 🔍 பிழைத்திருத்தக் கட்டளைகள்

### பிழைத்திருத்தத் தகவல்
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

### வார்ப்புருப் பிழைத்திருத்தம்
```bash
# List available templates with details
azd template list --output json

# Show template information
azd template show <template-name>

# Inspect supported template operations
azd template --help
```

## 📁 கோப்பு மற்றும் கோப்பகக் கட்டளைகள்

### திட்டக் கட்டமைப்பு
```bash
# Show current directory structure
tree /f  # Windows
find . -type f  # Linux/macOS

# Navigate to your project's directory
cd /path/to/your/project

# Show azd configuration directory
echo $AZD_CONFIG_DIR  # Usually ~/.azd
```

## 🎨 வெளியீட்டு வடிவமைப்பு

### JSON வெளியீடு
```bash
# Get JSON output for scripting
azd show --output json
azd env list --output json
azd config show --output json

# Parse with jq
azd show --output json | jq -r '.services.web.ingressUrl'
azd env get-values --output json | jq -r '.DATABASE_URL'
```

### அட்டவணை வெளியீடு
```bash
# Human-readable environment table
azd env list

# View deployed services
azd show --output json | jq '.services | keys'
```

## 🔧 பொதுவான கட்டளைக் கூட்டுகள்

### நலநிலைச் சரிபார்ப்புச் சிறுநிரல்
```bash
#!/bin/bash
# Quick health check
azd show
azd env get-values
azd monitor --logs
```

### வெளியீட்டுச் சரிபார்ப்பு
```bash
#!/bin/bash
# Pre-deployment validation
azd show
azd provision --preview  # Preview changes before deploying
az account show
```

### சூழல் ஒப்பீடு
```bash
#!/bin/bash
# Compare environments
for env in dev staging production; do
    echo "=== $env ==="
    azd show --environment "$env" --output json | jq '.services'
done
```

### வளங்களைச் சுத்தம் செய்யும் சிறுநிரல்
```bash
#!/bin/bash
# Review environments, then explicitly select the one to remove
azd env list
azd down --environment <environment-name>
```

## 📝 சூழல் மாறிகள்

### பொதுவான சூழல் மாறிகள்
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

## 🚨 அவசரக் கட்டளைகள்

### விரைவுத் திருத்தங்கள்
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

### மீட்புக் கட்டளைகள்
```bash
# Inspect before retrying; deletion/purge is not a routine recovery step
azd show
azd provision --debug

# Reprovision infrastructure only
azd provision

# Redeploy application only
azd deploy
```

## 💡 சிறந்த குறிப்புகள்

### விரைவான பணிப்பாய்வுக்கான மாற்றுப்பெயர்கள்
```bash
# Add to your .bashrc or .zshrc
alias azdup='azd up'
alias azdm='azd monitor --live'
alias azds='azd show --output json'
alias azde='azd env'
```

### செயல்பாட்டுக் குறுக்குவழிகள்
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

## 📖 உதவியும் ஆவணங்களும்

### உதவி பெறுதல்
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

### ஆவண இணைப்புகள்
```bash
# Open documentation in browser
azd docs

# Show template documentation
azd template show <template-name> --docs
```

---

**குறிப்பு**: இந்த ஏமாற்றுத் தாளைப் புக்மார்க் செய்து, `Ctrl+F` உங்களுக்குத் தேவையான கட்டளைகளை விரைவாகக் கண்டறிய இதைப் பயன்படுத்துங்கள்!

---

**வழிசெலுத்தல்**
- **முந்தைய பாடம்**: [முன்சரிபார்ப்புகள்](../docs/chapter-06-pre-deployment/preflight-checks.md)
- **அடுத்த பாடம்**: [சொற்களஞ்சியம்](glossary.md)

---

> **💡 உங்கள் திருத்தியில் Azure கட்டளை உதவி வேண்டுமா?** நிறுவவும் [Microsoft Azure முகவர் திறன்கள்](https://skills.sh/microsoft/github-copilot-for-azure) உடன் `npx skills add microsoft/github-copilot-for-azure` — AI, Foundry, வெளியீடு, கண்டறிதல் மற்றும் பலவற்றுக்கான 37 திறன்கள்.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->