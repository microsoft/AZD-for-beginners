# कमांड चीट शीट - आवश्यक AZD कमांड

**सभी अध्यायों के लिए त्वरित संदर्भ**
- **📚 कोर्स का होम पेज**: [शुरुआती लोगों के लिए AZD](../README.md)
- **📖 त्वरित शुरुआत**: [अध्याय 1: आधार और त्वरित शुरुआत](../README.md#-chapter-1-foundation--quick-start)
- **🤖 AI कमांड**: [अध्याय 2: AI-प्रथम विकास](../README.md#-chapter-2-ai-first-development-recommended-for-ai-developers)
- **🔧 उन्नत**: [अध्याय 4: कोड के रूप में इन्फ्रास्ट्रक्चर](../README.md#️-chapter-4-infrastructure-as-code--deployment)

## परिचय

यह व्यापक चीट शीट Azure Developer CLI के सबसे अधिक उपयोग किए जाने वाले कमांडों का त्वरित संदर्भ देती है। कमांड श्रेणी के अनुसार व्यवस्थित हैं और इनके साथ व्यावहारिक उदाहरण भी दिए गए हैं। विकास, समस्या-निवारण और azd प्रोजेक्ट के दैनिक संचालन के दौरान तुरंत जानकारी पाने के लिए यह उपयोगी है।

## सीखने के लक्ष्य

इस चीट शीट का उपयोग करके आप:
- आवश्यक Azure Developer CLI कमांड और सिंटैक्स तुरंत देख सकेंगे
- कार्यात्मक श्रेणियों और उपयोग के मामलों के अनुसार कमांड का संगठन समझ सकेंगे
- विकास और डिप्लॉयमेंट की सामान्य स्थितियों के लिए व्यावहारिक उदाहरण देख सकेंगे
- समस्याओं का तुरंत समाधान करने के लिए समस्या-निवारण कमांड इस्तेमाल कर सकेंगे
- उन्नत कॉन्फ़िगरेशन और अनुकूलन विकल्प कुशलता से ढूँढ़ सकेंगे
- पर्यावरण प्रबंधन और बहु-पर्यावरण वर्कफ़्लो के कमांड ढूँढ़ सकेंगे

## सीखने के परिणाम

इस चीट शीट को नियमित रूप से देखने पर आप:
- पूरे दस्तावेज़ को देखे बिना azd कमांड आत्मविश्वास से चला सकेंगे
- उपयुक्त डायग्नोस्टिक कमांड इस्तेमाल करके सामान्य समस्याओं का तुरंत समाधान कर सकेंगे
- कई पर्यावरणों और डिप्लॉयमेंट परिदृश्यों को कुशलता से प्रबंधित कर सकेंगे
- ज़रूरत पड़ने पर उन्नत azd सुविधाओं और कॉन्फ़िगरेशन विकल्पों का उपयोग कर सकेंगे
- व्यवस्थित कमांड क्रमों का उपयोग करके डिप्लॉयमेंट की समस्याओं का निवारण कर सकेंगे
- azd के शॉर्टकट और विकल्पों का प्रभावी उपयोग करके वर्कफ़्लो को बेहतर बना सकेंगे

## शुरुआत करने के कमांड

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

### प्रोजेक्ट की शुरुआत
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

## मुख्य डिप्लॉयमेंट कमांड

### डिप्लॉयमेंट का पूरा वर्कफ़्लो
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

### केवल इन्फ्रास्ट्रक्चर
```bash
# Provision Azure resources
azd provision

# 🧪 Preview infrastructure changes
azd provision --preview
# Uses provider-specific planning (Bicep what-if / Terraform plan)
# It can require Azure reads and can run configured lifecycle hooks
```

### केवल एप्लिकेशन
```bash
# Deploy application code
azd deploy

# Deploy specific service
azd deploy web
azd deploy api

# Deploy all services
azd deploy --all
```

### बिल्ड और पैकेज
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

> **`azd restore`** आपके ऐप की निर्भरताएँ डाउनलोड करता है (npm, pip, NuGet, Maven आदि). यह अपने-आप चलता है `azd package` और `azd deploy`के दौरान, इसलिए इसे सीधे चलाने की ज़रूरत शायद ही पड़ती है—निर्भरताएँ पहले से डाउनलोड करने के लिए इसे मैन्युअल रूप से चलाएँ (उदाहरण के लिए, CI कैश तैयार करने या बाद में ऑफ़लाइन काम करने के लिए).

> **`azd package`** यह एप्लिकेशन सेवा को डिप्लॉय किए बिना डिप्लॉय करने योग्य आर्टिफ़ैक्ट तैयार करता है। इसका व्यवहार भाषा और होस्ट पर निर्भर करता है: कंटेनर पैकेजिंग में Azure के रिमोट बिल्ड का उपयोग करके इमेज को रजिस्ट्री में प्रकाशित किया जा सकता है, इसलिए यह ज़रूरी नहीं कि ऑफ़लाइन हो या Azure में कोई बदलाव न करे। `azd deploy` अपने-आप पैकेज कर सकता है; जब आपको आर्टिफ़ैक्ट या बिल्ड जाँच की ज़रूरत हो, तो अलग पैकेज चरण का उपयोग करें।


## 🌍 पर्यावरण प्रबंधन

### पर्यावरण संचालन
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

### पर्यावरण वेरिएबल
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

पर्यावरण फ़ाइलें सादा टेक्स्ट होती हैं। इन्हें `azd env set` सीक्रेट संग्रहीत करने की जगह न मानें; ज़रूरत के अनुसार Key Vault रेफ़रेंस या managed identity का उपयोग करें।

## ⚙️ कॉन्फ़िगरेशन कमांड

### वैश्विक कॉन्फ़िगरेशन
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

### प्रोजेक्ट कॉन्फ़िगरेशन
```bash
# Inspect user configuration (this is not azure.yaml validation)
azd config show

# Show project information
azd show

# Get service endpoints
azd show --output json
```

## 📊 मॉनिटरिंग और डायग्नोस्टिक्स

### मॉनिटरिंग डैशबोर्ड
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

Application Insights को टेम्पलेट में कॉन्फ़िगर करना आवश्यक है। AZD का Live Metrics विकल्प फ़िलहाल Python एप्लिकेशन के लिए समर्थित नहीं है; इसके बजाय overview, logs या सैंपल में दस्तावेज़ीकृत tracing वर्कफ़्लो का उपयोग करें।

### कंटेनर लॉग देखना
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

## 🛠️ रखरखाव कमांड

### सफ़ाई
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

### अपडेट
```bash
# Check for azd updates
azd version

# Get current version
azd version

# View current configuration
azd config show
```

## 🔧 उन्नत कमांड

### पाइपलाइन और CI/CD
```bash
# Configure GitHub Actions
azd pipeline config

# Configure Azure DevOps
azd pipeline config --provider azdo

# Inspect supported pipeline configuration options
azd pipeline config --help
```

### इन्फ्रास्ट्रक्चर प्रबंधन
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

### प्रोजेक्ट की जानकारी
```bash
# Show project status and endpoints
azd show

# Show detailed project info as JSON
azd show --output json

# Get service endpoints
azd show --output json | jq '.services'
```

## 🤖 AI और एक्सटेंशन कमांड

### AZD एक्सटेंशन

Foundry GA संदर्भ 2026-11-09 को अपडेट किया गया: `microsoft.foundry` बंडल 1.0 की घोषणा [5 नवंबर, 2026 को की गई](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). इसका उपयोग करें `azd >= 1.37.0`; घटकों के संस्करण अलग-अलग जारी होते हैं और वैकल्पिक प्रीव्यू सुविधाओं की स्थिति अलग बनी रहती है।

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

इस बंडल में evaluations, datasets, fine-tuning या custom models शामिल नहीं हैं। अलग-अलग core extensions इंस्टॉल करना अब भी समर्थित है। देखें [GA hosted-agent walkthrough](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) Python 3.13+, वर्तमान uv, अनुमतियों और मॉडल कोटा वाले चलाए जा सकने वाले सैंपल के लिए।

### AI एजेंट कमांड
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

`--template`/`-t` अब अप्रचलित `--manifest`/`-m` वर्तनी की जगह लेता है; पुराने manifests को माइग्रेट करना होगा। फ़िलहाल agent-init का कोई `--host containerapp` विकल्प नहीं है। Managed-harness, voice और लंबे समय तक चलने वाले प्रीव्यू के लिए अलग-अलग shell/CI environment opt-ins की ज़रूरत है; देखें [AI CLI संदर्भ](../docs/chapter-08-production/production-ai-practices.md#optional-preview-features).

स्थानीय परीक्षण में अब भी Azure मॉडल डिप्लॉयमेंट का उपयोग होता है और शुल्क लगता है। सफ़ाई के लिए, `azd down` नए बनाए गए Foundry प्रोजेक्ट का resource group मिटाता है, लेकिन दोबारा उपयोग किए गए प्रोजेक्ट के संसाधनों को जस का तस छोड़ता है; अलग से केवल उन्हीं अवांछित संसाधनों को हटाएँ जिनके आप मालिक हैं।

### AI मूल्यांकन और अनुकूलन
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

Agents beta.22 में पुराने evaluation कमांड की जगह `azd ai eval` का उपयोग किया गया `azure.ai.evaluations`से। नए evaluation कॉन्फ़िगरेशन में camelCase कुंजियाँ इस्तेमाल होती हैं। Optimization `--config` के लिए एक स्वतंत्र optimization API अनुरोध आवश्यक है, **न कि** पुराने `eval.yaml` या नए `azure.eval.yaml`; evaluations का दोबारा उपयोग करने के लिए इस्तेमाल करें `--eval`/`--eval-config` । देखें [evaluation सेटअप](../docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) और [optimization माइग्रेशन](../docs/chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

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

runner का यह अंश पूरा वर्कफ़्लो नहीं है। समीक्षा किए गए evaluation कॉन्फ़िगरेशन और गैर-गोपनीय assets को commit करें, dataset को पहुँच दें/evaluator को/मॉडल तक पहुँच दें, और हर चरण के लिए एक environment इस्तेमाल करें। देखें [प्रमाणीकृत CI/CD उदाहरण](../docs/chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration).

### MCP सर्वर (Alpha)
```bash
# Start the MCP server for your project
azd mcp start

# Manage tool consent for MCP operations
azd copilot consent list
```

### इन्फ्रास्ट्रक्चर जनरेशन
```bash
# Generate IaC files from your project definition
azd infra generate

# Inspect supported infrastructure operations
azd infra --help
```

---

## 🎯 त्वरित वर्कफ़्लो

### विकास वर्कफ़्लो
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

### बहु-पर्यावरण वर्कफ़्लो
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

### समस्या-निवारण वर्कफ़्लो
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

## 🔍 डिबगिंग कमांड

### डिबग जानकारी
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

### टेम्पलेट डिबगिंग
```bash
# List available templates with details
azd template list --output json

# Show template information
azd template show <template-name>

# Inspect supported template operations
azd template --help
```

## 📁 फ़ाइल और डायरेक्टरी कमांड

### प्रोजेक्ट संरचना
```bash
# Show current directory structure
tree /f  # Windows
find . -type f  # Linux/macOS

# Navigate to your project's directory
cd /path/to/your/project

# Show azd configuration directory
echo $AZD_CONFIG_DIR  # Usually ~/.azd
```

## 🎨 आउटपुट फ़ॉर्मैटिंग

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

### टेबल आउटपुट
```bash
# Human-readable environment table
azd env list

# View deployed services
azd show --output json | jq '.services | keys'
```

## 🔧 आम कमांड संयोजन

### स्वास्थ्य-जाँच स्क्रिप्ट
```bash
#!/bin/bash
# Quick health check
azd show
azd env get-values
azd monitor --logs
```

### डिप्लॉयमेंट की पुष्टि
```bash
#!/bin/bash
# Pre-deployment validation
azd show
azd provision --preview  # Preview changes before deploying
az account show
```

### पर्यावरणों की तुलना
```bash
#!/bin/bash
# Compare environments
for env in dev staging production; do
    echo "=== $env ==="
    azd show --environment "$env" --output json | jq '.services'
done
```

### संसाधन सफ़ाई स्क्रिप्ट
```bash
#!/bin/bash
# Review environments, then explicitly select the one to remove
azd env list
azd down --environment <environment-name>
```

## 📝 पर्यावरण वेरिएबल

### आम पर्यावरण वेरिएबल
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

## 🚨 आपातकालीन कमांड

### त्वरित समाधान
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

### पुनर्प्राप्ति कमांड
```bash
# Inspect before retrying; deletion/purge is not a routine recovery step
azd show
azd provision --debug

# Reprovision infrastructure only
azd provision

# Redeploy application only
azd deploy
```

## 💡 उपयोगी सुझाव

### तेज़ वर्कफ़्लो के लिए aliases
```bash
# Add to your .bashrc or .zshrc
alias azdup='azd up'
alias azdm='azd monitor --live'
alias azds='azd show --output json'
alias azde='azd env'
```

### फ़ंक्शन शॉर्टकट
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

## 📖 सहायता और दस्तावेज़

### सहायता प्राप्त करें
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

### दस्तावेज़ के लिंक
```bash
# Open documentation in browser
azd docs

# Show template documentation
azd template show <template-name> --docs
```

---

**सुझाव**: इस चीट शीट को बुकमार्क करें और इस्तेमाल करें `Ctrl+F` अपनी ज़रूरत के कमांड तुरंत ढूँढ़ने के लिए!

---

**नेविगेशन**
- **पिछला पाठ**: [प्रीफ़्लाइट जाँच](../docs/chapter-06-pre-deployment/preflight-checks.md)
- **अगला पाठ**: [शब्दावली](glossary.md)

---

> **💡 क्या आप अपने एडिटर में Azure कमांड सहायता चाहते हैं?** इंस्टॉल करें [Microsoft Azure Agent Skills](https://skills.sh/microsoft/github-copilot-for-azure) के साथ `npx skills add microsoft/github-copilot-for-azure` — AI, Foundry, डिप्लॉयमेंट, डायग्नोस्टिक्स और अन्य विषयों के लिए 37 स्किल्स।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->