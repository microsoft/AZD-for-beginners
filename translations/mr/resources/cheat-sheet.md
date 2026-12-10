# कमांड्सची झटपट संदर्भसूची - आवश्यक AZD कमांड्स

**सर्व प्रकरणांसाठी झटपट संदर्भ**
- **📚 अभ्यासक्रमाचे मुख्यपृष्ठ**: [नवशिक्यांसाठी AZD](../README.md)
- **📖 त्वरित प्रारंभ**: [प्रकरण 1: पाया आणि त्वरित प्रारंभ](../README.md#-chapter-1-foundation--quick-start)
- **🤖 AI कमांड्स**: [प्रकरण 2: AI-प्रथम विकास](../README.md#-chapter-2-ai-first-development-recommended-for-ai-developers)
- **🔧 प्रगत**: [प्रकरण 4: कोड म्हणून पायाभूत सुविधा](../README.md#️-chapter-4-infrastructure-as-code--deployment)

## परिचय

या सर्वसमावेशक झटपट संदर्भसूचीत सर्वाधिक वापरल्या जाणाऱ्या Azure Developer CLI कमांड्स व्यावहारिक उदाहरणांसह, श्रेणीनुसार मांडल्या आहेत. विकास, समस्यानिवारण आणि azd प्रकल्पांवरील दैनंदिन कामकाजादरम्यान झटपट माहिती मिळवण्यासाठी ही उत्तम आहे.

## अभ्यासाची उद्दिष्टे

ही झटपट संदर्भसूची वापरून तुम्ही:
- आवश्यक Azure Developer CLI कमांड्स आणि त्यांची मांडणी त्वरित पाहू शकाल
- कार्यात्मक श्रेणी आणि वापराच्या उदाहरणांनुसार कमांड्सची मांडणी समजून घ्याल
- विकास आणि उपयोजनाच्या सामान्य प्रसंगांसाठी व्यावहारिक उदाहरणांचा संदर्भ घ्याल
- समस्या लवकर सोडवण्यासाठी समस्यानिवारण कमांड्स वापराल
- प्रगत कॉन्फिगरेशन आणि सानुकूलित करण्याचे पर्याय कार्यक्षमतेने शोधाल
- पर्यावरण व्यवस्थापन आणि बहु-पर्यावरण कार्यप्रवाहातील कमांड्स शोधाल

## अभ्यासाचे निष्पन्न

या झटपट संदर्भसूचीचा नियमित संदर्भ घेतल्यास, तुम्ही:
- संपूर्ण दस्तऐवजीकरण न पाहता azd कमांड्स आत्मविश्वासाने चालवाल
- योग्य निदान कमांड्स वापरून सामान्य समस्या झटपट सोडवाल
- एकाधिक पर्यावरणे आणि उपयोजन परिस्थिती कार्यक्षमतेने व्यवस्थापित कराल
- गरजेनुसार azd ची प्रगत वैशिष्ट्ये आणि कॉन्फिगरेशन पर्याय वापराल
- पद्धतशीर कमांड क्रम वापरून उपयोजनातील समस्यांचे समस्यानिवारण कराल
- azd शॉर्टकट्स आणि पर्याय प्रभावीपणे वापरून कार्यप्रवाह अधिक कार्यक्षम कराल

## सुरुवातीच्या कमांड्स

### प्रमाणीकरण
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

### प्रकल्प प्रारंभ करणे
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

## मुख्य उपयोजन कमांड्स

### संपूर्ण उपयोजन कार्यप्रवाह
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

### फक्त पायाभूत सुविधा
```bash
# Provision Azure resources
azd provision

# 🧪 Preview infrastructure changes
azd provision --preview
# Uses provider-specific planning (Bicep what-if / Terraform plan)
# It can require Azure reads and can run configured lifecycle hooks
```

### फक्त अनुप्रयोग
```bash
# Deploy application code
azd deploy

# Deploy specific service
azd deploy web
azd deploy api

# Deploy all services
azd deploy --all
```

### बिल्ड आणि पॅकेज तयार करणे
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

> **`azd restore`** तुमच्या ॲपच्या अवलंबित्वांची डाउनलोड प्रक्रिया करतो (npm, pip, NuGet, Maven इत्यादी)तो आपोआप चालतो `azd package` आणि `azd deploy`दरम्यान, त्यामुळे तुम्हाला तो क्वचितच थेट चालवावा लागतो—अवलंबित्वे आधीच आणण्यासाठी तो स्वतः चालवा (उदाहरणार्थ, CI कॅशे तयार करण्यासाठी किंवा नंतर ऑफलाइन काम करण्यासाठी).

> **`azd package`** अनुप्रयोग सेवा उपयोजित न करता उपयोजनासाठी तयार आर्टिफॅक्ट तयार करतो. त्याचे वर्तन भाषा आणि होस्टवर अवलंबून असते: कंटेनरचे पॅकेजिंग Azure रिमोट बिल्ड्स वापरून प्रतिमा रजिस्ट्रीमध्ये प्रकाशित करू शकते; त्यामुळे ते आवश्यकच ऑफलाइन असेल किंवा Azure मध्ये कोणतेही बदल करणार नाही असे नाही. `azd deploy` आपोआप पॅकेज तयार करू शकतो; आर्टिफॅक्ट किंवा बिल्ड तपासणी हवी असल्यास स्वतंत्र पॅकेजिंग टप्पा वापरा.


## 🌍 पर्यावरण व्यवस्थापन

### पर्यावरणावरील क्रिया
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

### पर्यावरण चल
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

पर्यावरण फाइल्स साध्या मजकूरात असतात. यांना गुपिते साठवण्याचे ठिकाण समजू नका; योग्यतेनुसार Key Vault संदर्भ किंवा व्यवस्थापित ओळख वापरा. `azd env set` गुपिते साठवण्याचे ठिकाण म्हणून

## ⚙️ कॉन्फिगरेशन कमांड्स

### जागतिक कॉन्फिगरेशन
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

### प्रकल्प कॉन्फिगरेशन
```bash
# Inspect user configuration (this is not azure.yaml validation)
azd config show

# Show project information
azd show

# Get service endpoints
azd show --output json
```

## 📊 निरीक्षण आणि निदान

### निरीक्षण डॅशबोर्ड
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

Application Insights टेम्पलेटद्वारे कॉन्फिगर केलेले असणे आवश्यक आहे. AZD चा Live Metrics पर्याय सध्या Python अनुप्रयोगांसाठी समर्थित नाही; त्याऐवजी विहंगावलोकन, लॉग किंवा नमुन्यात दस्तऐवजीकरण केलेली ट्रेसिंग कार्यपद्धती वापरा.

### कंटेनर लॉग पाहणे
```bash
# View logs via Azure CLI (for Container Apps)
az containerapp logs show --name <app-name> --resource-group <rg-name>

# Follow logs in real-time
az containerapp logs show --name <app-name> --resource-group <rg-name> --follow

# View logs from Azure Portal
azd monitor --logs
```

### Log Analytics क्वेरी
```bash
# Access Log Analytics via Azure Portal
azd monitor --logs

# Query logs using Azure CLI
az monitor log-analytics query \
  --workspace <workspace-id> \
  --analytics-query "AppTraces | where TimeGenerated > ago(1h)"
```

## 🛠️ देखभाल कमांड्स

### स्वच्छता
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

### अद्यतने
```bash
# Check for azd updates
azd version

# Get current version
azd version

# View current configuration
azd config show
```

## 🔧 प्रगत कमांड्स

### पाइपलाइन आणि CI/CD
```bash
# Configure GitHub Actions
azd pipeline config

# Configure Azure DevOps
azd pipeline config --provider azdo

# Inspect supported pipeline configuration options
azd pipeline config --help
```

### पायाभूत सुविधा व्यवस्थापन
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

### प्रकल्पाची माहिती
```bash
# Show project status and endpoints
azd show

# Show detailed project info as JSON
azd show --output json

# Get service endpoints
azd show --output json | jq '.services'
```

## 🤖 AI आणि विस्तार कमांड्स

### AZD विस्तार

Foundry GA संदर्भ 2026-11-09 रोजी अद्यतनित: `microsoft.foundry` बंडल 1.0, जाहीर केलेले [5 नोव्हेंबर 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). वापरा `azd >= 1.37.0`; घटकांची आवृत्ती स्वतंत्रपणे नियंत्रित केली जाते आणि ऐच्छिक पूर्वावलोकन वैशिष्ट्यांची स्थिती स्वतंत्र असते.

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

या बंडलमध्ये मूल्यमापन, डेटासेट, फाइन-ट्यूनिंग किंवा सानुकूल मॉडेल्स समाविष्ट नाहीत. स्वतंत्र कोर विस्तार स्थापित करणे अद्याप समर्थित आहे. अनुसरण करा [GA होस्टेड-एजंट मार्गदर्शक](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) Python 3.13+, सध्याचे uv, परवानग्या आणि मॉडेल कोटा असलेला चालवता येण्याजोगा नमुना पाहण्यासाठी.

### AI एजंट कमांड्स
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

`--template`/`-t` कालबाह्य झालेल्या `--manifest`/`-m` या लेखनपद्धतीची जागा घेते; जुन्या मॅनिफेस्ट्सचे स्थलांतर आवश्यक आहे. सध्या agent-init हा पर्याय नाही. व्यवस्थापित हार्नेस, व्हॉइस आणि दीर्घकाळ चालणाऱ्या पूर्वावलोकनांसाठी स्वतंत्र शेल `--host containerapp` CI वातावरणातील ऑप्ट-इन आवश्यक आहेत; पाहा/पर्यावरणातील ऑप्ट-इन; पाहा [AI CLI संदर्भ](../docs/chapter-08-production/production-ai-practices.md#optional-preview-features).

स्थानिक चाचण्यांमध्ये अजूनही Azure मॉडेल उपयोजनांचा वापर होतो आणि शुल्क आकारले जाते. स्वच्छता करण्यासाठी, `azd down` नव्याने तयार केलेल्या Foundry प्रकल्पाचा संसाधन गट हटवते, परंतु पुन्हा वापरलेल्या प्रकल्पाची संसाधने तशीच ठेवते; तुमच्या मालकीची आणि नको असलेली संसाधनेच स्वतंत्रपणे काढून टाका.

### AI मूल्यमापन आणि ऑप्टिमायझेशन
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

Agents beta.22 ने जुन्या मूल्यमापन कमांड्सच्या जागी `azd ai eval` हे आणले `azure.ai.evaluations`. नवीन मूल्यमापन कॉन्फिगरेशनमध्ये camelCase कीज वापरल्या जातात. ऑप्टिमायझेशन `--config` स्वतंत्र ऑप्टिमायझेशन API विनंती स्वीकारते, **नाही** जुने `eval.yaml` किंवा नवे `azure.eval.yaml`; मूल्यमापनाचा पुन्हा वापर करण्यासाठी वापरा `--eval`/`--eval-config` मूल्यमापनाचा पुनर्वापर. पाहा [मूल्यमापन सेटअप](../docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) आणि [ऑप्टिमायझेशन स्थलांतर](../docs/chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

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

रनरचा हा भाग संपूर्ण कार्यप्रवाह नाही. पुनरावलोकन केलेले मूल्यमापन कॉन्फिगरेशन आणि गुपित नसलेल्या मालमत्ता कमिट करा; डेटासेटला/मूल्यमापकाला/मॉडेलचा प्रवेश द्या आणि प्रत्येक टप्प्यासाठी स्वतंत्र पर्यावरण वापरा. पाहा [प्रमाणीकरण केलेले CI/CD उदाहरण](../docs/chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration).

### MCP सर्व्हर (अल्फा)
```bash
# Start the MCP server for your project
azd mcp start

# Manage tool consent for MCP operations
azd copilot consent list
```

### पायाभूत सुविधा निर्मिती
```bash
# Generate IaC files from your project definition
azd infra generate

# Inspect supported infrastructure operations
azd infra --help
```

---

## 🎯 झटपट कार्यप्रवाह

### विकास कार्यप्रवाह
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

### बहु-पर्यावरण कार्यप्रवाह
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

### समस्यानिवारण कार्यप्रवाह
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

## 🔍 डीबगिंग कमांड्स

### डीबग माहिती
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

### टेम्पलेट डीबगिंग
```bash
# List available templates with details
azd template list --output json

# Show template information
azd template show <template-name>

# Inspect supported template operations
azd template --help
```

## 📁 फाइल आणि निर्देशिका कमांड्स

### प्रकल्पाची रचना
```bash
# Show current directory structure
tree /f  # Windows
find . -type f  # Linux/macOS

# Navigate to your project's directory
cd /path/to/your/project

# Show azd configuration directory
echo $AZD_CONFIG_DIR  # Usually ~/.azd
```

## 🎨 आउटपुटचे स्वरूपन

### JSON आउटपुट
```bash
# Get JSON output for scripting
azd show --output json
azd env list --output json
azd config show --output json

# Parse with jq
azd show --output json | jq -r '.services.web.ingressUrl'
azd env get-values --output json | jq -r '.DATABASE_URL'
```

### तक्त्याच्या स्वरूपातील आउटपुट
```bash
# Human-readable environment table
azd env list

# View deployed services
azd show --output json | jq '.services | keys'
```

## 🔧 सामान्य कमांड संयोजने

### आरोग्य तपासणी स्क्रिप्ट
```bash
#!/bin/bash
# Quick health check
azd show
azd env get-values
azd monitor --logs
```

### उपयोजनाची पडताळणी
```bash
#!/bin/bash
# Pre-deployment validation
azd show
azd provision --preview  # Preview changes before deploying
az account show
```

### पर्यावरणांची तुलना
```bash
#!/bin/bash
# Compare environments
for env in dev staging production; do
    echo "=== $env ==="
    azd show --environment "$env" --output json | jq '.services'
done
```

### संसाधने स्वच्छ करण्याची स्क्रिप्ट
```bash
#!/bin/bash
# Review environments, then explicitly select the one to remove
azd env list
azd down --environment <environment-name>
```

## 📝 पर्यावरण चल

### सामान्य पर्यावरण चल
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

## 🚨 आपत्कालीन कमांड्स

### झटपट दुरुस्त्या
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

### पुनर्प्राप्ती कमांड्स
```bash
# Inspect before retrying; deletion/purge is not a routine recovery step
azd show
azd provision --debug

# Reprovision infrastructure only
azd provision

# Redeploy application only
azd deploy
```

## 💡 व्यावसायिक टिप्स

### जलद कार्यप्रवाहासाठी उपनामे
```bash
# Add to your .bashrc or .zshrc
alias azdup='azd up'
alias azdm='azd monitor --live'
alias azds='azd show --output json'
alias azde='azd env'
```

### फंक्शन शॉर्टकट्स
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

## 📖 मदत आणि दस्तऐवजीकरण

### मदत मिळवा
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

### दस्तऐवजीकरण दुवे
```bash
# Open documentation in browser
azd docs

# Show template documentation
azd template show <template-name> --docs
```

---

**टीप**: ही झटपट संदर्भसूची बुकमार्क करा आणि वापरा `Ctrl+F` तुम्हाला हव्या असलेल्या कमांड्स पटकन शोधण्यासाठी!

---

**नेव्हिगेशन**
- **मागील धडा**: [पूर्वतयारी तपासण्या](../docs/chapter-06-pre-deployment/preflight-checks.md)
- **पुढील धडा**: [शब्दकोश](glossary.md)

---

> **💡 तुमच्या एडिटरमध्ये Azure कमांड्ससाठी मदत हवी आहे?** स्थापित करा [Microsoft Azure Agent Skills](https://skills.sh/microsoft/github-copilot-for-azure) सह `npx skills add microsoft/github-copilot-for-azure` — AI, Foundry, उपयोजन, निदान आणि इतरांसाठी 37 कौशल्ये.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->