# కమాండ్ చీట్ షీట్ - ముఖ్యమైన AZD కమాండ్‌లు

**అన్ని అధ్యాయాల కోసం త్వరిత సూచిక**
- **📚 కోర్సు హోమ్**: [ప్రారంభకుల కోసం AZD](../README.md)
- **📖 త్వరిత ప్రారంభం**: [అధ్యాయం 1: పునాదులు & త్వరిత ప్రారంభం](../README.md#-chapter-1-foundation--quick-start)
- **🤖 AI కమాండ్‌లు**: [అధ్యాయం 2: AI-ప్రథమ అభివృద్ధి](../README.md#-chapter-2-ai-first-development-recommended-for-ai-developers)
- **🔧 అధునాతనం**: [అధ్యాయం 4: కోడ్‌గా మౌలిక సదుపాయాలు](../README.md#️-chapter-4-infrastructure-as-code--deployment)

## పరిచయం

ఈ సమగ్ర చీట్ షీట్, ఆచరణాత్మక ఉదాహరణలతో వర్గాల వారీగా అమర్చిన, సాధారణంగా ఉపయోగించే Azure Developer CLI కమాండ్‌లకు త్వరిత సూచికను అందిస్తుంది. అభివృద్ధి, సమస్యల పరిష్కారం, azd ప్రాజెక్ట్‌లతో రోజువారీ కార్యకలాపాల సమయంలో వెంటనే చూసుకోవడానికి ఇది అనువైనది.

## అభ్యాస లక్ష్యాలు

ఈ చీట్ షీట్‌ను ఉపయోగించడం ద్వారా, మీరు:
- ముఖ్యమైన Azure Developer CLI కమాండ్‌లు మరియు సింటాక్స్‌ను తక్షణమే చూడగలరు
- కార్యాచరణ వర్గాలు మరియు వినియోగ సందర్భాల ఆధారంగా కమాండ్‌ల అమరికను అర్థం చేసుకోగలరు
- సాధారణ అభివృద్ధి మరియు డిప్లాయ్‌మెంట్ సందర్భాల కోసం ఆచరణాత్మక ఉదాహరణలను చూడగలరు
- సమస్యలను త్వరగా పరిష్కరించడానికి ట్రబుల్‌షూటింగ్ కమాండ్‌లను ఉపయోగించగలరు
- అధునాతన కాన్ఫిగరేషన్ మరియు అనుకూలీకరణ ఎంపికలను సమర్థవంతంగా కనుగొనగలరు
- పరిసరాల నిర్వహణ మరియు బహుళ-పరిసరాల వర్క్‌ఫ్లో కమాండ్‌లను గుర్తించగలరు

## అభ్యసన ఫలితాలు

ఈ చీట్ షీట్‌ను క్రమం తప్పకుండా సూచించడం ద్వారా, మీరు:
- పూర్తి డాక్యుమెంటేషన్‌ను చూడకుండా నమ్మకంగా azd కమాండ్‌లను అమలు చేయగలరు
- సరైన డయాగ్నస్టిక్ కమాండ్‌లను ఉపయోగించి సాధారణ సమస్యలను త్వరగా పరిష్కరించగలరు
- బహుళ పరిసరాలు మరియు డిప్లాయ్‌మెంట్ సందర్భాలను సమర్థవంతంగా నిర్వహించగలరు
- అవసరమైనప్పుడు అధునాతన azd ఫీచర్‌లు మరియు కాన్ఫిగరేషన్ ఎంపికలను వర్తింపజేయగలరు
- క్రమబద్ధమైన కమాండ్ సీక్వెన్స్‌లను ఉపయోగించి డిప్లాయ్‌మెంట్ సమస్యలను పరిష్కరించగలరు
- azd షార్ట్‌కట్‌లు మరియు ఎంపికలను సమర్థవంతంగా ఉపయోగించి వర్క్‌ఫ్లోలను మెరుగుపరచగలరు

## ప్రారంభించడానికి అవసరమైన కమాండ్‌లు

### ప్రామాణీకరణ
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

### ప్రాజెక్ట్ ప్రారంభీకరణ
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

## ప్రధాన డిప్లాయ్‌మెంట్ కమాండ్‌లు

### పూర్తి డిప్లాయ్‌మెంట్ వర్క్‌ఫ్లో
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

### మౌలిక సదుపాయాలు మాత్రమే
```bash
# Provision Azure resources
azd provision

# 🧪 Preview infrastructure changes
azd provision --preview
# Uses provider-specific planning (Bicep what-if / Terraform plan)
# It can require Azure reads and can run configured lifecycle hooks
```

### అప్లికేషన్ మాత్రమే
```bash
# Deploy application code
azd deploy

# Deploy specific service
azd deploy web
azd deploy api

# Deploy all services
azd deploy --all
```

### బిల్డ్ మరియు ప్యాకేజింగ్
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

> **`azd restore`** మీ యాప్‌కు అవసరమైన డిపెండెన్సీలను డౌన్‌లోడ్ చేస్తుంది (npm, pip, NuGet, Maven మొదలైనవి.). ఇది ఆటోమేటిక్‌గా నడుస్తుంది `azd package` మరియు `azd deploy`సమయాల్లో, కాబట్టి మీరు దీన్ని సాధారణంగా నేరుగా పిలవాల్సిన అవసరం ఉండదు—డిపెండెన్సీలను ముందుగానే పొందడానికి దీన్ని మాన్యువల్‌గా నడపండి (ఉదాహరణకు, CI కాష్‌ను ముందుగానే నింపడానికి లేదా తర్వాత ఆఫ్‌లైన్‌లో పనిచేయడానికి).

> **`azd package`** అప్లికేషన్ సేవను డిప్లాయ్ చేయకుండా, డిప్లాయ్‌మెంట్‌కు సిద్ధమైన ఆర్టిఫాక్ట్‌ను తయారు చేస్తుంది. ప్రవర్తన భాష మరియు హోస్ట్‌పై ఆధారపడి ఉంటుంది: కంటైనర్ ప్యాకేజింగ్‌లో Azure రిమోట్ బిల్డ్‌లు ఉపయోగించి చిత్రాలను రిజిస్ట్రీకి ప్రచురించవచ్చు; కాబట్టి ఇది తప్పనిసరిగా ఆఫ్‌లైన్‌లో లేదా Azureలో ఎలాంటి మార్పులూ చేయకుండా జరిగేదని చెప్పలేం. `azd deploy` ఆటోమేటిక్‌గా ప్యాకేజ్ చేయగలదు; మీకు ఆర్టిఫాక్ట్ లేదా బిల్డ్ తనిఖీ అవసరమైనప్పుడు ప్రత్యేక ప్యాకేజింగ్ దశను ఉపయోగించండి.


## 🌍 పరిసరాల నిర్వహణ

### పరిసరాల కార్యకలాపాలు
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

### పరిసర వేరియబుల్స్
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

పరిసర ఫైళ్లు సాదా పాఠ్యరూపంలో ఉంటాయి. వీటిని `azd env set` రహస్య సమాచార నిల్వగా పరిగణించవద్దు; తగినప్పుడు Key Vault రిఫరెన్స్‌లు లేదా మేనేజ్‌డ్ ఐడెంటిటీని ఉపయోగించండి.

## ⚙️ కాన్ఫిగరేషన్ కమాండ్‌లు

### గ్లోబల్ కాన్ఫిగరేషన్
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

### ప్రాజెక్ట్ కాన్ఫిగరేషన్
```bash
# Inspect user configuration (this is not azure.yaml validation)
azd config show

# Show project information
azd show

# Get service endpoints
azd show --output json
```

## 📊 పర్యవేక్షణ మరియు డయాగ్నస్టిక్స్

### పర్యవేక్షణ డాష్‌బోర్డ్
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

టెంప్లేట్‌లో Application Insights కాన్ఫిగర్ చేసి ఉండాలి. Python అప్లికేషన్‌లకు AZD Live Metrics ఎంపిక ప్రస్తుతం మద్దతు పొందదు; బదులుగా అవలోకనం, లాగ్‌లు లేదా నమూనా కోసం డాక్యుమెంట్ చేసిన ట్రేసింగ్ వర్క్‌ఫ్లోను ఉపయోగించండి.

### కంటైనర్ లాగ్‌లను చూడటం
```bash
# View logs via Azure CLI (for Container Apps)
az containerapp logs show --name <app-name> --resource-group <rg-name>

# Follow logs in real-time
az containerapp logs show --name <app-name> --resource-group <rg-name> --follow

# View logs from Azure Portal
azd monitor --logs
```

### Log Analytics ప్రశ్నలు
```bash
# Access Log Analytics via Azure Portal
azd monitor --logs

# Query logs using Azure CLI
az monitor log-analytics query \
  --workspace <workspace-id> \
  --analytics-query "AppTraces | where TimeGenerated > ago(1h)"
```

## 🛠️ నిర్వహణ కమాండ్‌లు

### శుభ్రపరచడం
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

### నవీకరణలు
```bash
# Check for azd updates
azd version

# Get current version
azd version

# View current configuration
azd config show
```

## 🔧 అధునాతన కమాండ్‌లు

### పైప్‌లైన్ మరియు CI/CD
```bash
# Configure GitHub Actions
azd pipeline config

# Configure Azure DevOps
azd pipeline config --provider azdo

# Inspect supported pipeline configuration options
azd pipeline config --help
```

### మౌలిక సదుపాయాల నిర్వహణ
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

### ప్రాజెక్ట్ సమాచారం
```bash
# Show project status and endpoints
azd show

# Show detailed project info as JSON
azd show --output json

# Get service endpoints
azd show --output json | jq '.services'
```

## 🤖 AI మరియు ఎక్స్‌టెన్షన్‌ల కమాండ్‌లు

### AZD ఎక్స్‌టెన్షన్‌లు

Foundry GA సూచన 2026-11-09న నవీకరించబడింది: `microsoft.foundry` బండిల్ 1.0, ప్రకటించిన తేదీ [నవంబర్ 5, 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). ఉపయోగించండి `azd >= 1.37.0`; భాగాలకు స్వతంత్రంగా వెర్షన్‌లు ఉంటాయి; ఐచ్ఛిక ప్రివ్యూ ఫీచర్‌ల స్థితి వాటికవే వర్తిస్తుంది.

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

ఈ బండిల్‌లో మూల్యాంకనాలు, డేటాసెట్‌లు, ఫైన్-ట్యూనింగ్ లేదా అనుకూల మోడల్‌లు ఉండవు. వ్యక్తిగత కోర్ ఎక్స్‌టెన్షన్‌లను ఇన్‌స్టాల్ చేయడం ఇప్పటికీ మద్దతు పొందుతుంది. అనుసరించండి [GA హోస్ట్ చేసిన ఏజెంట్ మార్గదర్శిని](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) Python 3.13+, ప్రస్తుత uv, అనుమతులు, మోడల్ కోటాతో అమలు చేయగల నమూనా కోసం.

### AI ఏజెంట్ కమాండ్‌లు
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

`--template`/`-t` పాతదైన `--manifest`/`-m` స్పెల్లింగ్ స్థానంలో ఇది వచ్చింది; పాత మానిఫెస్ట్‌లను మైగ్రేట్ చేయాలి. ప్రస్తుతం agent-init `--host containerapp` ఎంపిక లేదు. మేనేజ్‌డ్-హార్నెస్, వాయిస్ మరియు దీర్ఘకాలం నడిచే ప్రివ్యూలకు స్వతంత్ర షెల్/CI ఎన్విరాన్‌మెంట్ ఆప్ట్-ఇన్‌లు అవసరం; చూడండి [AI CLI సూచిక](../docs/chapter-08-production/production-ai-practices.md#optional-preview-features).

స్థానిక పరీక్షల్లో కూడా Azure మోడల్ డిప్లాయ్‌మెంట్‌లు ఉపయోగించబడతాయి, వాటికి ఛార్జీలు వర్తిస్తాయి. శుభ్రపరచడానికి, `azd down` కొత్తగా సృష్టించిన Foundry ప్రాజెక్ట్‌ వనరుల సమూహాన్ని తొలగిస్తుంది; తిరిగి ఉపయోగించిన ప్రాజెక్ట్ వనరులను అలాగే ఉంచుతుంది. మీకు చెందిన, వద్దనుకున్న వనరులను మాత్రమే విడిగా తొలగించండి.

### AI మూల్యాంకనాలు మరియు ఆప్టిమైజేషన్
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

Agents beta.22 పాత మూల్యాంకన కమాండ్‌ల స్థానంలో `azd ai eval` ను ప్రవేశపెట్టింది `azure.ai.evaluations`. కొత్త మూల్యాంకన కాన్ఫిగరేషన్‌లో camelCase కీలు ఉపయోగించబడతాయి. ఆప్టిమైజేషన్ `--config` స్వతంత్ర ఆప్టిమైజేషన్ API అభ్యర్థనను తీసుకుంటుంది, **కాదు** పాత `eval.yaml` లేదా కొత్త `azure.eval.yaml`; మూల్యాంకనాన్ని మళ్లీ ఉపయోగించడానికి ఉపయోగించండి `--eval`/`--eval-config` . చూడండి [మూల్యాంకన సెటప్](../docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) మరియు [ఆప్టిమైజేషన్ మైగ్రేషన్](../docs/chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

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

రన్నర్ భాగం పూర్తి వర్క్‌ఫ్లో కాదు. సమీక్షించిన మూల్యాంకన కాన్ఫిగరేషన్ మరియు రహస్యంకాని ఆస్తులను కమిట్ చేయండి; డేటాసెట్/మూల్యాంకకుడికి/మోడల్ యాక్సెస్‌ను మంజూరు చేసి, ప్రతి దశకు ఒక ఎన్విరాన్‌మెంట్‌ను ఉపయోగించండి. చూడండి [ప్రామాణీకరించిన CI/CD ఉదాహరణ](../docs/chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration).

### MCP సర్వర్ (ఆల్ఫా)
```bash
# Start the MCP server for your project
azd mcp start

# Manage tool consent for MCP operations
azd copilot consent list
```

### మౌలిక సదుపాయాల ఉత్పత్తి
```bash
# Generate IaC files from your project definition
azd infra generate

# Inspect supported infrastructure operations
azd infra --help
```

---

## 🎯 త్వరిత వర్క్‌ఫ్లోలు

### అభివృద్ధి వర్క్‌ఫ్లో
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

### బహుళ-పరిసరాల వర్క్‌ఫ్లో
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

### ట్రబుల్‌షూటింగ్ వర్క్‌ఫ్లో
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

## 🔍 డీబగ్గింగ్ కమాండ్‌లు

### డీబగ్ సమాచారం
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

### టెంప్లేట్ డీబగ్గింగ్
```bash
# List available templates with details
azd template list --output json

# Show template information
azd template show <template-name>

# Inspect supported template operations
azd template --help
```

## 📁 ఫైల్ మరియు డైరెక్టరీ కమాండ్‌లు

### ప్రాజెక్ట్ నిర్మాణం
```bash
# Show current directory structure
tree /f  # Windows
find . -type f  # Linux/macOS

# Navigate to your project's directory
cd /path/to/your/project

# Show azd configuration directory
echo $AZD_CONFIG_DIR  # Usually ~/.azd
```

## 🎨 అవుట్‌పుట్ ఫార్మాటింగ్

### JSON అవుట్‌పుట్
```bash
# Get JSON output for scripting
azd show --output json
azd env list --output json
azd config show --output json

# Parse with jq
azd show --output json | jq -r '.services.web.ingressUrl'
azd env get-values --output json | jq -r '.DATABASE_URL'
```

### పట్టిక అవుట్‌పుట్
```bash
# Human-readable environment table
azd env list

# View deployed services
azd show --output json | jq '.services | keys'
```

## 🔧 సాధారణ కమాండ్ కలయికలు

### ఆరోగ్య తనిఖీ స్క్రిప్ట్
```bash
#!/bin/bash
# Quick health check
azd show
azd env get-values
azd monitor --logs
```

### డిప్లాయ్‌మెంట్ ధ్రువీకరణ
```bash
#!/bin/bash
# Pre-deployment validation
azd show
azd provision --preview  # Preview changes before deploying
az account show
```

### పరిసరాల పోలిక
```bash
#!/bin/bash
# Compare environments
for env in dev staging production; do
    echo "=== $env ==="
    azd show --environment "$env" --output json | jq '.services'
done
```

### వనరుల శుభ్రపరిచే స్క్రిప్ట్
```bash
#!/bin/bash
# Review environments, then explicitly select the one to remove
azd env list
azd down --environment <environment-name>
```

## 📝 పరిసర వేరియబుల్స్

### సాధారణ పరిసర వేరియబుల్స్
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

## 🚨 అత్యవసర కమాండ్‌లు

### త్వరిత పరిష్కారాలు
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

### పునరుద్ధరణ కమాండ్‌లు
```bash
# Inspect before retrying; deletion/purge is not a routine recovery step
azd show
azd provision --debug

# Reprovision infrastructure only
azd provision

# Redeploy application only
azd deploy
```

## 💡 నిపుణుల చిట్కాలు

### వేగవంతమైన వర్క్‌ఫ్లో కోసం అలియాస్‌లు
```bash
# Add to your .bashrc or .zshrc
alias azdup='azd up'
alias azdm='azd monitor --live'
alias azds='azd show --output json'
alias azde='azd env'
```

### ఫంక్షన్ షార్ట్‌కట్‌లు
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

## 📖 సహాయం మరియు డాక్యుమెంటేషన్

### సహాయం పొందడం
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

### డాక్యుమెంటేషన్ లింక్‌లు
```bash
# Open documentation in browser
azd docs

# Show template documentation
azd template show <template-name> --docs
```

---

**చిట్కా**: ఈ చీట్ షీట్‌ను బుక్‌మార్క్ చేసి, ఉపయోగించండి `Ctrl+F` మీకు అవసరమైన కమాండ్‌లను త్వరగా కనుగొనడానికి!

---

**నావిగేషన్**
- **మునుపటి పాఠం**: [ముందస్తు తనిఖీలు](../docs/chapter-06-pre-deployment/preflight-checks.md)
- **తదుపరి పాఠం**: [పదకోశం](glossary.md)

---

> **💡 మీ ఎడిటర్‌లో Azure కమాండ్‌ల సహాయం కావాలా?** ఇన్‌స్టాల్ చేయండి [Microsoft Azure Agent Skills](https://skills.sh/microsoft/github-copilot-for-azure) తో `npx skills add microsoft/github-copilot-for-azure` — AI, Foundry, డిప్లాయ్‌మెంట్, డయాగ్నస్టిక్స్ మరియు మరిన్నింటి కోసం 37 నైపుణ్యాలు.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->