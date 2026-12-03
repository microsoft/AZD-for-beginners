# কমান্ড চিট শীট - অপরিহার্য AZD কমান্ডসমূহ

**সকল অধ্যায়ের জন্য দ্রুত রেফারেন্স**
- **📚 কোর্স হোম**: [AZD ফর বিগিনার্স](../README.md)
- **📖 কুইক স্টার্ট**: [অধ্যায় ১: ফাউন্ডেশন এবং কুইক স্টার্ট](../README.md#-chapter-1-foundation--quick-start)
- **🤖 AI কমান্ডসমূহ**: [অধ্যায় ২: AI-ফার্স্ট ডেভেলপমেন্ট](../README.md#-chapter-2-ai-first-development-recommended-for-ai-developers)
- **🔧 অ্যাডভান্সড**: [অধ্যায় ৪: ইনফ্রাস্ট্রাকচার অ্যাজ কোড](../README.md#️-chapter-4-infrastructure-as-code--deployment)

## পরিচিতি

এই বিস্তৃত চিট শীটটি সবচেয়ে সাধারণ ব্যবহৃত Azure Developer CLI কমান্ডগুলোর দ্রুত রেফারেন্স প্রদান করে, যা বিভাগ অনুযায়ী সাজানো হয়েছে প্র্যাকটিক্যাল উদাহরণের সহিত। azd প্রজেক্টগুলির উন্নয়ন, সমস্যার সমাধান এবং দৈনন্দিন অপারেশনের সময় দ্রুত অনুসন্ধানের জন্য পারফেক্ট।

## শেখার লক্ষ্যসমূহ

এই চিট শীট ব্যবহার করে আপনি:
- গুরুত্বপূর্ণ Azure Developer CLI কমান্ড এবং সিনট্যাক্সতে তাত্ক্ষণিক অ্যাক্সেস পেতে পারবেন
- কার্যকরী বিভাগ এবং ব্যবহারের ক্ষেত্রে কমান্ডের সংগঠন বুঝতে পারবেন
- সাধারণ উন্নয়ন ও ডিপ্লয়মেন্ট পরিস্থিতির জন্য প্র্যাকটিক্যাল উদাহরণ রেফারেন্স করতে পারবেন
- দ্রুত সমস্যার সমাধানের জন্য ট্রাবলশুটিং কমান্ড ব্যবহার করতে পারবেন
- উন্নত কনফিগারেশন এবং কাস্টমাইজেশন অপশন গুলো কার্যকরভাবে খুঁজে পেতে পারবেন
- পরিবেশ ব্যবস্থাপনা এবং মাল্টি-এনভায়রনমেন্ট ওয়ার্কফ্লো কমান্ডস চিহ্নিত করতে পারবেন

## শিখন ফলাফলসমূহ

নিয়মিত রেফারেন্স হিসেবে এই চিট শীট ব্যবহার করলে আপনি সক্ষম হবেন:
- সম্পূর্ণ ডকুমেন্টেশন ছাড়াই azd কমান্ড নির্ভয়ের সাথে সম্পাদন করতে
- উপযুক্ত ডায়াগনস্টিক কমান্ড ব্যবহার করে দ্রুত সাধারণ সমস্যা সমাধান করতে
- একাধিক পরিবেশ এবং ডিপ্লয়মেন্ট পরিস্থিতি দক্ষতার সাথে পরিচালনা করতে
- প্রয়োজনে উন্নত azd ফিচার এবং কনফিগারেশন অপশন প্রয়োগ করতে
- সিস্টেম্যাটিক কমান্ড সিকোয়েন্স ব্যবহার করে ডিপ্লয়মেন্ট সমস্যা সমাধান করতে
- azd শর্টকাট এবং অপশন কার্যকর ব্যবহার করে ওয়ার্কফ্লো অপটিমাইজ করতে

## শুরু করার কমান্ডসমূহ

### প্রমাণীকরণ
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

### প্রজেক্ট ইনিশিয়ালাইজেশন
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

## মূল ডিপ্লয়মেন্ট কমান্ডসমূহ

### সম্পূর্ণ ডিপ্লয়মেন্ট ওয়ার্কফ্লো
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

### শুধুমাত্র ইনফ্রাস্ট্রাকচার
```bash
# Provision Azure resources
azd provision

# 🧪 Preview infrastructure changes
azd provision --preview
# Uses provider-specific planning (Bicep what-if / Terraform plan)
# It can require Azure reads and can run configured lifecycle hooks
```

### শুধুমাত্র অ্যাপ্লিকেশন
```bash
# Deploy application code
azd deploy

# Deploy specific service
azd deploy web
azd deploy api

# Deploy all services
azd deploy --all
```

### বিল্ড এবং প্যাকেজ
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

> **`azd restore`** আপনার অ্যাপের ডিপেন্ডেন্সিগুলো (npm, pip, NuGet, Maven, ইত্যাদি) ডাউনলোড করে। এটি স্বয়ংক্রিয়ভাবে `azd package` এবং `azd deploy` চলাকালীন চালায়, তাই আপনি খুব কমই সরাসরি কল করেন—হাতেকলমে চালাতে পারেন ডিপেন্ডেন্সি আগে থেকে নিয়ে রাখার জন্য (যেমন, CI ক্যাশ গরম করার জন্য বা পরবর্তীতে অফলাইনে কাজ করার জন্য)।

> **`azd package`** ডিপ্লয়েবল আর্টিফ্যাক্ট প্রস্তুত করে কিন্তু অ্যাপ্লিকেশন সার্ভিস ডিপ্লয় করে না। আচরণ ভাষা এবং হোস্ট অনুসারে পরিবর্তিত হয়: কন্টেনার প্যাকেজিং Azure রিমোট বিল্ড ব্যবহার করতে পারে এবং ইমেজ রেজিস্ট্রিতে প্রকাশ করতে পারে, তাই এটি অবশ্যই অফলাইন নয় বা Azure লেখন থেকে মুক্ত নয়। `azd deploy` অটোমেটিকভাবে প্যাকেজ করতে পারে; যখন আর্টিফ্যাক্ট বা বিল্ড চেক প্রয়োজন তখন আলাদা প্যাকেজ ধাপ ব্যবহার করুন।


## 🌍 পরিবেশ ব্যবস্থাপনা

### পরিবেশ অপারেশনস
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

### পরিবেশVARIABLEসমূহ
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

পরিবেশ ফাইলগুলো প্লেনটেক্সট। `azd env set` কে গোপন স্টোরেজ হিসেবে বিবেচনা করবেন না; প্রয়োজনমতো Key Vault রেফারেন্স বা ম্যানেজড আইডেন্টিটি ব্যবহার করুন।

## ⚙️ কনফিগারেশন কমান্ডস

### গ্লোবাল কনফিগারেশন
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

### প্রজেক্ট কনফিগারেশন
```bash
# Inspect user configuration (this is not azure.yaml validation)
azd config show

# Show project information
azd show

# Get service endpoints
azd show --output json
```

## 📊 মনিটরিং এবং ডায়াগনস্টিকস

### মনিটরিং ড্যাশবোর্ড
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

অ্যাপ্লিকেশন ইনসাইটস অবশ্যই টেমপ্লেট দ্বারা কনফিগার্ড হতে হবে। AZD এর লাইভ মেট্রিক্স অপশন বর্তমানে পাইথন অ্যাপ্লিকেশনগুলোর জন্য সমর্থিত নয়; পরিবর্তে ওভারভিউ, লগস বা নমুনার ডকুমেন্টেড ট্রেসিং ওয়ার্কফ্লো ব্যবহার করুন।

### কন্টেনার লগস দেখা
```bash
# View logs via Azure CLI (for Container Apps)
az containerapp logs show --name <app-name> --resource-group <rg-name>

# Follow logs in real-time
az containerapp logs show --name <app-name> --resource-group <rg-name> --follow

# View logs from Azure Portal
azd monitor --logs
```

### লগ অ্যানালিটিক্স কুয়েরিস
```bash
# Access Log Analytics via Azure Portal
azd monitor --logs

# Query logs using Azure CLI
az monitor log-analytics query \
  --workspace <workspace-id> \
  --analytics-query "AppTraces | where TimeGenerated > ago(1h)"
```

## 🛠️ মেনটেন্যান্স কমান্ডস

### ক্লিনআপ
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

### আপডেটসমূহ
```bash
# Check for azd updates
azd version

# Get current version
azd version

# View current configuration
azd config show
```

## 🔧 অ্যাডভান্সড কমান্ডস

### পাইপলাইন এবং CI/CD
```bash
# Configure GitHub Actions
azd pipeline config

# Configure Azure DevOps
azd pipeline config --provider azdo

# Inspect supported pipeline configuration options
azd pipeline config --help
```

### ইনফ্রাস্ট্রাকচার ম্যানেজমেন্ট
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

### প্রজেক্ট ইনফরমেশন
```bash
# Show project status and endpoints
azd show

# Show detailed project info as JSON
azd show --output json

# Get service endpoints
azd show --output json | jq '.services'
```

## 🤖 AI এবং এক্সটেনশন কমান্ডস

### AZD এক্সটেনশনসমূহ

Foundry GA রেফারেন্স ২০২৬-১১-০৯ আপডেট হয়েছে: `microsoft.foundry` বান্ডেল ১.০, ঘোষিত [নভেম্বর ৫, ২০২৬](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)। `azd >= 1.37.0` ব্যবহার করুন; কম্পোনেন্টগুলো স্বাধীনভাবে ভার্সনকৃত এবং ঐচ্ছিক প্রিভিউ ফিচারগুলো নিজেদের স্ট্যাটাস বজায় রাখে।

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

বান্ডেলে ইভ্যালুয়েশন, ডেটাসেট, ফাইন-টিউনিং বা কাস্টম মডেল নেই। পৃথক মূল এক্সটেনশন ইনস্টলেশন সমর্থিত থাকে। [GA হোস্টেড-এজেন্ট ওয়াকথ্রু](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) অনুসরণ করুন চলমান নমুনা জন্য Python 3.13+, বর্তমান uv, পারমিশন এবং মডেল কোটা সহ।

### AI এজেন্ট কমান্ডস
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

`--template`/`-t` প্রতিস্থাপন করে ডিপ্রিকেটেড `--manifest`/`-m` বানান; পুরনো ম্যানিফেস্ট মাইগ্রেশন প্রয়োজন। বর্তমানে agent-init `--host containerapp` অপশন নেই। ম্যানেজড-হার্নেস, ভয়েস, এবং দীর্ঘ-মেয়াদি প্রিভিউর জন্য স্বাধীন শেল/CI এনভায়রনমেন্ট অপ্ট-ইন দরকার; দেখুন [AI CLI রেফারেন্স](../docs/chapter-08-production/production-ai-practices.md#optional-preview-features)।

স্থানীয় পরীক্ষা এখনও Azure মডেল ডিপ্লয়মেন্ট ব্যবহার করে এবং চার্জেস হয়। ক্লিনআপের জন্য `azd down` নতুন তৈরি Foundry প্রজেক্টের রিসোর্স গ্রুপ মুছে দেয়, কিন্তু পুনঃব্যবহৃত প্রজেক্টের রিসোর্স রেখে দেয়; শুধুমাত্র আপনার নিজস্ব অনিচ্ছাকৃত রিসোর্স আলাদাভাবে মুছে ফেলুন।

### AI ইভ্যালুয়েশনস এবং অপটিমাইজেশন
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

এজেন্ট beta.22 পুরনো ইভ্যালুয়েশন কমান্ডগুলো পরিবর্তন করেছে `azd ai eval` থেকে `azure.ai.evaluations`। নতুন ইভ্যালুয়েশন কনফিগারেশন ক্যামেলকেস কী ব্যবহার করে। অপটিমাইজেশন `--config` একটি স্বতন্ত্র অপটিমাইজেশন API অনুরোধ নেয়, **না** পুরনো `eval.yaml` বা নতুন `azure.eval.yaml`; ইভ্যালুয়েশন পুনর্ব্যবহারের জন্য `--eval`/`--eval-config` ব্যবহার করুন। দেখুন [ইভ্যালুয়েশন সেটআপ](../docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) এবং [অপটিমাইজেশন মাইগ্রেশন](../docs/chapter-08-production/production-ai-practices.md#optimization-configuration-migration)।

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

রানার ফ্রাগমেন্ট পূর্ণাঙ্গ ওয়ার্কফ্লো নয়। কমিট করুন পর্যালোচিত ইভ্যালুয়েশন কনফিগারেশন এবং ননসিক্রেট অ্যাসেটস, ডেটাসেট/ইভ্যালুয়েটর/মডেল অ্যাক্সেস দিন, এবং প্রতিটি ধাপের জন্য পরিবেশ ব্যবহার করুন। দেখুন [প্রমাণীকৃত CI/CD উদাহরণ](../docs/chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration)।

### MCP সার্ভার (আলফা)
```bash
# Start the MCP server for your project
azd mcp start

# Manage tool consent for MCP operations
azd copilot consent list
```

### ইনফ্রাস্ট্রাকচার জেনারেশন
```bash
# Generate IaC files from your project definition
azd infra generate

# Inspect supported infrastructure operations
azd infra --help
```

---

## 🎯 দ্রুত ওয়ার্কফ্লো

### ডেভেলপমেন্ট ওয়ার্কফ্লো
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

### মাল্টি-এনভায়রনমেন্ট ওয়ার্কফ্লো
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

### ট্রাবলশুটিং ওয়ার্কফ্লো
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

## 🔍 ডিবাগিং কমান্ডস

### ডিবাগ তথ্য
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

### টেমপ্লেট ডিবাগিং
```bash
# List available templates with details
azd template list --output json

# Show template information
azd template show <template-name>

# Inspect supported template operations
azd template --help
```

## 📁 ফাইল এবং ডিরেক্টরি কমান্ডস

### প্রজেক্ট স্ট্রাকচার
```bash
# Show current directory structure
tree /f  # Windows
find . -type f  # Linux/macOS

# Navigate to your project's directory
cd /path/to/your/project

# Show azd configuration directory
echo $AZD_CONFIG_DIR  # Usually ~/.azd
```

## 🎨 আউটপুট ফর্ম্যাটিং

### JSON আউটপুট
```bash
# Get JSON output for scripting
azd show --output json
azd env list --output json
azd config show --output json

# Parse with jq
azd show --output json | jq -r '.services.web.ingressUrl'
azd env get-values --output json | jq -r '.DATABASE_URL'
```

### টেবিল আউটপুট
```bash
# Human-readable environment table
azd env list

# View deployed services
azd show --output json | jq '.services | keys'
```

## 🔧 সাধারণ কমান্ড কম্বিনেশন

### হেলথ চেক স্ক্রিপ্ট
```bash
#!/bin/bash
# Quick health check
azd show
azd env get-values
azd monitor --logs
```

### ডিপ্লয়মেন্ট ভ্যালিডেশন
```bash
#!/bin/bash
# Pre-deployment validation
azd show
azd provision --preview  # Preview changes before deploying
az account show
```

### পরিবেশ তুলনা
```bash
#!/bin/bash
# Compare environments
for env in dev staging production; do
    echo "=== $env ==="
    azd show --environment "$env" --output json | jq '.services'
done
```

### রিসোর্স ক্লিনআপ স্ক্রিপ্ট
```bash
#!/bin/bash
# Review environments, then explicitly select the one to remove
azd env list
azd down --environment <environment-name>
```

## 📝 পরিবেশ ভেরিয়েবলস

### সাধারণ পরিবেশ ভেরিয়েবলস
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

## 🚨 জরুরী কমান্ডস

### দ্রুত সমাধানসমূহ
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

### পুনরুদ্ধার কমান্ডসমূহ
```bash
# Inspect before retrying; deletion/purge is not a routine recovery step
azd show
azd provision --debug

# Reprovision infrastructure only
azd provision

# Redeploy application only
azd deploy
```

## 💡 প্রো টিপস

### দ্রুত ওয়ার্কফ্লোর জন্য আলিয়াসসমূহ
```bash
# Add to your .bashrc or .zshrc
alias azdup='azd up'
alias azdm='azd monitor --live'
alias azds='azd show --output json'
alias azde='azd env'
```

### ফাংশন শর্টকাটস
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

## 📖 সাহায্য এবং ডকুমেন্টেশন

### সাহায্য লাভ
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

### ডকুমেন্টেশন লিঙ্কসমূহ
```bash
# Open documentation in browser
azd docs

# Show template documentation
azd template show <template-name> --docs
```

---

**টিপ**: এই চিট শীট বুকমার্ক করুন এবং প্রয়োজনীয় কমান্ড দ্রুত খুঁজে পেতে `Ctrl+F` ব্যবহার করুন!

---

**নেভিগেশন**
- **পূর্ববর্তী পাঠ**: [প্রিফ্লাইট চেকস](../docs/chapter-06-pre-deployment/preflight-checks.md)
- **পরবর্তী পাঠ**: [গ্লসারি](glossary.md)

---

> **💡 আপনার এডিটরে Azure কমান্ড সাহায্য চান?** ইনস্টল করুন [Microsoft Azure Agent Skills](https://skills.sh/microsoft/github-copilot-for-azure) সহ `npx skills add microsoft/github-copilot-for-azure` — AI, Foundry, ডিপ্লয়মেন্ট, ডায়াগনস্টিকস এবং আরও অনেকের জন্য ৩৭ স্কিল।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->