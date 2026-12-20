# Your First Project - Hands-On Tutorial

**Chapter Navigation:**
- **📚 Course Home**: [AZD For Beginners](../../README.md)
- **📖 Current Chapter**: Chapter 1 - Foundation & Quick Start
- **⬅️ Previous**: [Installation & Setup](installation.md)
- **➡️ Next**: [Bring Your Own App](bring-your-own-app.md)
- **🚀 Next Chapter**: [Chapter 2: AI-First Development](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Introduction

Welcome to your first Azure Developer CLI project! You go deploy one todo application wey get React frontend, Node.js API, and Azure Cosmos DB. The template still get the old name `todo-nodejs-mongo`; e current infrastructure dey use Cosmos DB for NoSQL, so check the README wey you download and `infra/` instead of guessing the database API from the name.

> We don review am against `azd 1.37.2` and the public template for November 2026. The examples wey dey below use Bash; JSON extraction still need `jq`. Azure deployment fit cost money, and dem no run am during this review.

> **Notice about archived template (2026-12-10):** The external `todo-*` repositories
> wey dem use for this historical walkthrough don archive now. Dem dependency/runtime
> compatibility no dey verified by the current sample tests for this course. For one
> maintained first deployment, follow the
> [local Flask API walkthrough](../../examples/container-app/simple-flask-api/README.md).
> No treat the older template commands below as the current recommended way.

## Learning Goals

When you finish this tutorial, you go fit:
- Master how to initialize azd project with templates
- Understand Azure Developer CLI project structure and configuration files
- Deploy complete application to Azure, including infrastructure provisioning
- Make application updates and deploy am again
- Manage different environments for development and staging
- Use resource cleanup and cost management practices

## Learning Outcomes

When you finish, you go fit:
- Initialize and configure azd projects from templates by yourself
- Navigate and change azd project structures well
- Deploy full-stack applications to Azure with single commands
- Troubleshoot common deployment issues and authentication problems
- Manage different Azure environments for different deployment stages
- Set up continuous deployment workflows for application updates

## Getting Started

### Prerequisites Checklist
- ✅ Azure Developer CLI don install ([Installation Guide](installation.md))
- ✅ You don complete AZD authentication with `azd auth login`
- ✅ Git don install for your system
- ✅ Node.js 22 LTS (or one version wey the template wey you download support)
- ✅ Visual Studio Code (na recommendation)

Before you continue, run the setup validator from the repository root:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### Check Your Setup
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Check optional Azure CLI authentication

```bash
az account show
```

### Check Node.js version
```bash
node --version
```

## Step 1: Choose and Initialize a Template

Make we start with one popular todo application template wey get React frontend and Node.js API backend.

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

### Wetin Just Happen?
- E download the template code go your local directory
- E create one `azure.yaml` file wey get service definitions
- E set up infrastructure code for the `infra/` directory
- E create environment configuration

## Step 2: Explore the Project Structure

Make we check wetin azd create for us:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

You suppose see:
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

### Important Files to Understand

**azure.yaml** - The main part of your azd project:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - Infrastructure definition:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## Step 3: Customize Your Project (Optional)

Before you deploy, you fit customize the application:

### Change the Frontend
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Make one simple change:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Configure Environment Variables
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

These two custom values show local storage only. The original template no dey use `WEBSITE_TITLE` or `API_VERSION`, so dem no change the app. The direct change to the source above dey change the title wey display.

## Step 4: Deploy to Azure

Now na the exciting part - deploy everything go Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Wetin Dey Happen During Deployment?

The workflow set up infrastructure and package/dey deploy code. You fit customize the exact order through `workflows.up` for `azure.yaml`; this template dey specify provision first, then deploy. No expect say every template go use one universal phase order.

### Expected Output
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## Step 5: Test Your Application

### Open Your Application
Click the URL wey dey the deployment output, or get am anytime:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Test the Todo App
1. **Add one todo item** - Click "Add Todo" and enter one task
2. **Mark am as complete** - Tick the completed items
3. **Delete items** - Remove todo items wey you no need again

### Monitor Your Application
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Check Your Deployment

Before you continue, run through this quick checklist to confirm say everything really dey work—no just assume say "deploy succeeded" mean say "app dey work":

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

**Deployment don confirm when:**
- ✅ `azd show` show one endpoint URL wey dey reachable
- ✅ The URL open for your browser without errors
- ✅ The main features dey work (add/complete/delete one todo)
- ✅ `azd monitor --logs` show say requests dey arrive without unexpected errors

If any check no pass, go straight to [Chapter 7: Troubleshooting](../chapter-07-troubleshooting/README.md).

## Step 6: Make Changes and Deploy Again

Make we change something and see how easy e be to update am:

### Change the API
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Add one custom response header:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Deploy Only the Code Changes
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## Step 7: Manage Different Environments

Create one staging environment to test changes before production:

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

### Compare Environments
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## Step 8: Clean Up Resources

When you don finish experimenting, clean up to avoid ongoing charges:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Classic App vs. AI-Powered App: Na the Same Workflow

You just deploy one traditional web application. But wetin if you wan deploy AI-powered app instead—like chat application wey Microsoft Foundry Models dey power?

The good news be say: **the workflow dey the same.**

| Step | Classic Todo App | AI Chat App |
|------|-----------------|-------------|
| Initialize (empty directory) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Authenticate | `azd auth login` | `azd auth login` |
| Deploy | `azd up` | `azd up` |
| Monitor | `azd monitor` | `azd monitor` |
| Clean up | `azd down --force --purge` | `azd down --force --purge` |

The lifecycle commands dey the same, but the prerequisites dey different. AI template fit need model access, regional quota, data ingestion, and extra configuration. Read the README before deployment; `azd up` no fit provide permissions or quota wey dey missing.

Na this be the main principle of azd: **one workflow, any workload.** The skills wey you practice for this tutorial—initializing, deploying, monitoring, deploying again, and cleaning up—apply to AI applications and agents too.

---

## Wetin You Don Learn

Congratulations! You don successfully:
- ✅ Initialize one azd project from a template
- ✅ Explore the project structure and important files
- ✅ Deploy one full-stack application to Azure
- ✅ Make code changes and deploy again
- ✅ Manage different environments
- ✅ Clean up resources

## 🎯 Skill Validation Exercises

### Exercise 1: Deploy Another Template (15 minutes)
**Goal**: Show say you sabi azd init and deployment workflow well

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

**Success Criteria:**
- [ ] Application deploy without errors
- [ ] You fit open application URL for browser
- [ ] Application dey work correctly (add/remove todo items)
- [ ] You don successfully clean up all resources

### Exercise 2: Customize Configuration (20 minutes)
**Goal**: Practice how to store local environment values without mistaking am for runtime configuration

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

**Success Criteria:**
- [ ] Custom environment don create successfully
- [ ] Environment variables don set and you fit retrieve dem
- [ ] `azd env get-value APP_TITLE` dey print `My Custom Todo App`
- [ ] You fit explain why these values no change the original app unless the code/or infrastructure dey use dem

### Exercise 3: Multi-Environment Workflow (25 minutes)
**Goal**: Master environment management and deployment strategies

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

**Success Criteria:**
- [ ] Two environments don create with different configurations
- [ ] Both environments don deploy successfully
- [ ] You fit switch between environments with `azd env select`
- [ ] Environment variables dey different across environments
- [ ] You don successfully clean up both environments

## 📊 Your Progress

**Time Invested**: ~60-90 minutes  
**Skills Acquired**:
- ✅ Initialize project with template
- ✅ Provision Azure resources
- ✅ Application deployment workflows
- ✅ Environment management
- ✅ Configuration management
- ✅ Resource cleanup and cost management

**Next Level**: You don ready for [Configuration Guide](../chapter-03-configuration/configuration.md) to learn advanced configuration patterns!

## Troubleshoot Common Issues

### Authentication Errors
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Deployment Failures
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Resource Name Conflicts
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Port/Network Issues
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Next Steps

Now wey you don complete your first project, explore these advanced topics:

### 1. Customize Infrastructure
- [Infrastructure as Code](../chapter-04-infrastructure/provisioning.md)
- [Add database infrastructure](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. Set Up CI/CD
- [Deployment Guide](../chapter-04-infrastructure/deployment-guide.md) - Complete CI/CD workflows
- [Azure Developer CLI Documentation](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - Pipeline configuration

### 3. Best Practices for Production
- [Deployment Guide](../chapter-04-infrastructure/deployment-guide.md) - Security, performance, and monitoring

### 4. Explore More Templates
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

## More Resources

### Learning Materials
- [Azure Developer CLI Documentation](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### Community & Support
- [Azure Developer CLI GitHub](https://github.com/Azure/azure-dev)
- [Azure Developer Community](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Templates & Examples
- [Official Template Gallery](https://azure.github.io/awesome-azd/)
- [Community Template Contributions](https://github.com/Azure/awesome-azd)
- [Todo Template Source](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Congratulations say you don complete your first azd project!** You don ready to build and deploy amazing applications on Azure with confidence.

---

**Chapter Navigation:**
- **📚 Course Home**: [AZD For Beginners](../../README.md)
- **📖 Current Chapter**: Chapter 1 - Foundation & Quick Start
- **⬅️ Previous**: [Installation & Setup](installation.md)
- **➡️ Next**: [Bring Your Own App](bring-your-own-app.md)
- **🚀 Next Chapter**: [Chapter 2: AI-First Development](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->