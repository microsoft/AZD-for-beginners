# AZD Fọ Beginners: Journey Weh Get Clear Learning Steps

![AZD-fọ-beginners](../../translated_images/pcm/azdbeginners.5527441dd9f74068.webp) 

[![GitHub people wey dey watch am](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub forks](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub stars](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Translations Wey Dey Happen Automatically (E Dey Always Up-to-Date)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](./README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

> **You Fit Clone Am Locally?**
>
> Dis repository get more than 50 language translations, and dis dey make the download size much bigger. To clone am without translations, use sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Dis go give you everything wey you need to finish the course, and the download go much faster.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Wetin New for azd Today

> **Sample validation baseline (2026-12-10):** The latest stable core release na
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> Dis release don change environment substitution so e go preserve quotes, backslashes,
> and newlines for Bicep/Terraform parameters. Make existing pipelines run again
> `azd pipeline config` and check the changes wey e generate. The new
> `azd infra generate` extension-provider support still dey **preview**.
> See the [sample validation record](examples/VALIDATION.md) to know wetin dem really
> check; release review no be proof say cloud deployment succeed.

### Wetin the December sample checks mean for your learning

Start with the [four local application samples](examples/README.md), wey get
dated verification evidence wey Azure support. Retail inventory and embedding calls
pass too, but the full multi-region retail deployment still dey blocked;
the containers na placeholders, no be working multi-agent application.

The full Bookworm [dev-container image](docs/chapter-01-foundation/dev-containers.md)
build. Default post-create hit public PyPI TLS failures for the validation network;
one mirror wey check certificate clearly finish setup. Across ten pinned
external repositories, 11 out of 20 component build/test checks don finish and nine
still dey blocked. Dis results no certify external Azure deployments.
Use the [study guide](resources/study-guide.md) for practice path and the
[validation record](examples/VALIDATION.md) for exact evidence and limits.

> 📌 **Foundry GA update (2026-11-09):** The **`microsoft.foundry` 1.0 bundle don generally become available**, as dem announce am on [November 5, 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Use **`azd >= 1.37.0`** and install am with `azd ext install microsoft.foundry`. Follow the [hosted-agent walkthrough](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) for setup, local testing, and deployment. Dis update dey based on published guidance, no be live Azure deployment; bundle GA no mean say every optional feature, extension, or SDK don generally become available.

Azure Developer CLI fit support plenty app types, including web apps, APIs, and AI agents, through supported hosts, templates, and extensions.

Na dis e mean for you:

- **One GA bundle for Foundry development.** `microsoft.foundry` install seven core extensions, including agents, projects, and Agent Inspector. Agent code and deployment settings dey together inside `azure.yaml`.
- **Test your code locally, then deploy am.** Use `azd ai agent init --deploy-mode code`, `azd provision`, and `azd ai agent run` to inspect local requests and responses. Then use `azd deploy` for remote build inside Foundry, without local container build.
- **Measure quality separately.** Install **`azure.ai.evaluations`** for `azd ai eval generate`, `init`, and `run start`; e no dey inside the bundle. Keep datasets and rubrics wey dem don review together with your code. Older projects suppose follow the [evaluation and optimization migration guide](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Reuse configuration for CI/CD.** After successful `azd up`, configure pipeline with `azd pipeline config`. Install the bundle for the runner and keep the authentication and environment settings wey e generate.
- **Everyday basics wey dey smoother.** Recent releases don make `azd init` safe to run again (without causing problem), make `azd auth login` automatically clear old tokens, and add friendly `azd tool` first-run setup prompt.
- **The main workflow no change.** Whether you dey deploy todo app, microservice, or multi-agent AI solution, na the same commands you go use.

> **Note for Aspire users:** Microsoft now dey call the product simply **Aspire** (wey dem bin call ".NET Aspire" before). azd support for Aspire no change—na only the name dem update.

If you don use azd before, AI support na natural extension—no be another tool or advanced track. If na fresh start for you, you go learn one workflow wey work for everything.

---

## 🚀 Wetin Be Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** na command-line tool wey developer fit use easily, and e dey make am simple to deploy applications to Azure. Instead make you create and connect plenty Azure resources by hand, you fit deploy whole applications with one command.

### The Magic Wey `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

The template get the application and infrastructure configuration. To deploy am successfully, you still need supported services,/models, enough quota and permissions, correct inputs, and to verify the deployed application. `azd up` no dey automatically make template secure, compliant, or ready for production.

---

## ❓ Azure Developer CLI vs Azure CLI: Wetin Be the Difference?

Na dis be the question wey beginners dey ask pass. Na the simple answer be dis:

| Feature | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Purpose** | Manage individual Azure resources | Deploy complete applications |
| **Mindset** | Focus na infrastructure | Focus na application |
| **Example** | `az webapp create --name myapp...` | `azd up` |
| **How E Be to Learn** | You must sabi Azure services | You just need sabi your app |
| **E Best for** | DevOps, Infrastructure | Developers, Prototyping |

### Simple Example

- **Azure CLI** be like having all the tools to build house—hammers, saws, nails. You fit build anything, but you need sabi construction.
- **Azure Developer CLI** be like hiring contractor—you describe wetin you want, and dem handle the building work.

### When You Go Use Each One

| Situation | Use Dis |
|----------|----------|
| "I want deploy my web app sharp sharp" | `azd up` |
| "I need create only storage account" | `az storage account create` |
| "I dey build complete AI application" | `azd init --template azure-search-openai-demo` |
| "I need debug one particular Azure resource" | `az resource show` |
| "I want deploy to the production environment wey I don configure" | Review configuration, access, cost, and operational gates before `azd up --environment production` |

### Dem Dey Work Together!

AZD and Azure CLI get separate authentication and configuration. Use `azd auth login` for AZD, and `az login` when hook or diagnostic command clearly need Azure CLI. You fit use both:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Find Templates for Awesome AZD

No start from scratch! **Awesome AZD** na collection of templates wey community don prepare and ready to deploy:

| Resource | Description |
|----------|-------------|
| 🔗 [**Awesome AZD Gallery**](https://azure.github.io/awesome-azd/) | Browse more than 200 templates wey you fit deploy with one click |
| 🔗 [**Submit Template**](https://github.com/Azure/awesome-azd/issues) | Contribute your own template to the community |
| 🔗 [**GitHub Repository**](https://github.com/Azure/awesome-azd) | Star am and explore the source |

### Popular AI Templates from Awesome AZD

Choose one template inside its own empty directory; the commands below na different options. The one wey dey at the end `.` go initialize that directory.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Start in 3 Steps

Before you start, make sure say your machine ready for the template wey you wan deploy:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

If any required check no pass, fix am first, then continue with the quick start.

### Step 1: Install AZD (2 minutes)

**Windows:**
```powershell
winget install microsoft.azd
```

**macOS:**
```bash
brew tap azure/azd && brew install azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

### Step 2: Sign In for AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

If you no sure which one you need, follow the full setup steps inside [Installation & Setup](docs/chapter-01-foundation/installation.md#authentication-setup).

### Step 3: Deploy Yuh First App

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Wetin to expect: HTTP 200 wit `"status": "healthy"`. Message say deployment don complete
by itself no prove say di application dey work. Di old `todo-nodejs-mongo`
template don archive; use di local sample wey dem dey maintain for dis quick start.

### Clean Up (No Forget!)

```bash
# Review the resources before confirming their removal
azd down
```

Run cleanup from di sample directory wey dem select, and check di exact environment
and resource group before you confirm. Verify say dem don remove am for Azure; submission of
deletion no mean say dem don finish delete am. Reused Foundry resources and retail ARM
deployments need their own [cleanup review](examples/README.md#cleanup).
No put credentials, private account/resource identifiers, and environment dumps
inside commits, issues, and pull requests.

---

## 📚 How to Use Dis Course

Dem design dis course for **learning wey dey progress step by step** - start from where you dey comfortable, then move forward:

| Yuh Experience | Start Here |
|-----------------|------------|
| **You just dey start with Azure** | [Chapter 1: Foundation](#-chapter-1-foundation--quick-start) |
| **You sabi Azure, but AZD na new to you** | [Chapter 1: Foundation](#-chapter-1-foundation--quick-start) |
| **You wan deploy AI apps** | [Chapter 2: AI-First Development](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **You wan do practical work** | [🎓 Interactive Workshop](workshop/README.md) - 3-4 hour lab wey dem go guide you through |
| **You need production patterns** | [Chapter 8: Production & Enterprise](#-chapter-8-production--enterprise-patterns) |

### Quick Setup

1. **Fork Dis Repository**: [![GitHub forks](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Clone Am**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Get Help**: [Azure Discord Community](https://discord.com/invite/ByRwuEEgH4)

> **You Prefer to Clone Am for Your Computer?**

> Dis repository get more than 50 language translations, wey dey make di download size big well-well. To clone am without translations, use sparse checkout:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Dis go give you everything wey you need to finish di course, and di download go much faster.


## Course Overview

Master Azure Developer CLI (azd) through structured chapters wey dem design for learning wey dey progress step by step. **E focus specially on deploying AI applications wit Microsoft Foundry integration.**

### Why Dis Course Matter for Modern Developers

Developers wey dey deploy AI workloads often need guidance about:
- Complex AI architectures wey use plenty services
- Best practices for production AI deployment  
- How to integrate and configure Azure AI services
- How to optimize cost for AI workloads
- How to troubleshoot deployment problems wey concern AI

### Wetin You Go Learn

When you finish dis course wey dem arrange step by step, you go fit:
- **Master AZD Fundamentals**: Main concepts, installation, and configuration
- **Deploy AI Applications**: Use AZD wit Microsoft Foundry services
- **Use Infrastructure as Code**: Manage Azure resources wit Bicep templates
- **Troubleshoot Deployments**: Fix common issues and debug problems
- **Optimize for Production**: Security, scaling, monitoring, and cost management
- **Build Multi-Agent Solutions**: Deploy complex AI architectures

## Before You Start: Accounts, Access, and Assumptions

Before you start Chapter 1, make sure say you don arrange di things wey dey below. Di installation steps wey come later for dis guide assume say you don handle these basics already.

- **One Azure subscription**: You fit use subscription wey you already get from work or your own account, or create [free trial](https://aka.ms/azurefreetrial) to start.
- **Permission to create Azure resources**: For most exercises, you suppose get at least **Contributor** access for di target subscription or resource group. Some chapters fit also assume say you fit create resource groups, managed identities, and RBAC assignments.
- [**One GitHub account**](https://github.com): Dis one go help you fork di repository, track your own changes, and use GitHub Codespaces for di workshop.
- **Things wey templates need to run**: Some templates need local tools like Node.js, Python, Java, or Docker. Run di setup validator before you start so you go notice missing tools early.
- **Basic knowledge of terminal**: You no need be expert, but you suppose dey comfortable to run commands like `git clone`, `azd auth login`, and `azd up`.

> **If You Dey Work with Enterprise Subscription?**
> If administrator dey manage your Azure environment, confirm before time say you fit deploy resources inside di subscription or resource group wey you plan to use. If you no fit, ask for sandbox subscription or Contributor access before you start.

> **You New to Azure?**
> Start wit your own Azure trial or pay-as-you-go subscription for https://aka.ms/azurefreetrial so you fit finish all di exercises from beginning to end without waiting for approval at tenant level.

## 🗺️ Course Map: Find Chapter Quick-Quick

Each chapter get im own README wit learning objectives, quick starts, and exercises:

| Chapter | Topic | Lessons | Time | Level of Complexity |
|---------|-------|---------|----------|------------|
| **[Ch 1: Foundation](docs/chapter-01-foundation/README.md)** | How to Start | [AZD Basics](docs/chapter-01-foundation/azd-basics.md) &#124; [Installation](docs/chapter-01-foundation/installation.md) &#124; [First Project](docs/chapter-01-foundation/first-project.md) | 30-45 minutes | ⭐ |
| **[Ch 2: AI Development](docs/chapter-02-ai-development/README.md)** | AI-First Apps | [Foundry Integration](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI Agents](docs/chapter-02-ai-development/agents.md) &#124; [Model Deployment](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Workshop](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1-2 hours | ⭐⭐ |
| **[Ch 3: Configuration](docs/chapter-03-configuration/README.md)** | Auth & Security | [Configuration](docs/chapter-03-configuration/configuration.md) &#124; [Auth & Security](docs/chapter-03-configuration/authsecurity.md) | 45-60 minutes | ⭐⭐ |
| **[Ch 4: Infrastructure](docs/chapter-04-infrastructure/README.md)** | IaC & Deployment | [Deployment Guide](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Provisioning](docs/chapter-04-infrastructure/provisioning.md) | 1-1.5 hours | ⭐⭐⭐ |
| **[Ch 5: Multi-Agent](docs/chapter-05-multi-agent/README.md)** | AI Agent Solutions | [Retail Scenario](examples/retail-scenario.md) &#124; [Coordination Patterns](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2-3 hours | ⭐⭐⭐⭐ |
| **[Ch 6: Pre-Deployment](docs/chapter-06-pre-deployment/README.md)** | Planning & Validation | [Preflight Checks](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Capacity Planning](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU Selection](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 hour | ⭐⭐ |
| **[Ch 7: Troubleshooting](docs/chapter-07-troubleshooting/README.md)** | Debug & Fix | [Common Issues](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Debugging](docs/chapter-07-troubleshooting/debugging.md) &#124; [AI Issues](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1-1.5 hours | ⭐⭐ |
| **[Ch 8: Production](docs/chapter-08-production/README.md)** | Enterprise Patterns | [Production Practices](docs/chapter-08-production/production-ai-practices.md) | 2-3 hours | ⭐⭐⭐⭐ |
| **[🎓 Workshop](workshop/README.md)** | Practical Lab | [Introduction](workshop/docs/instructions/0-Introduction.md) &#124; [Selection](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Validation](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Deconstruction](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Configuration](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Customization](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Teardown](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Wrap-up](workshop/docs/instructions/7-Wrap-up.md) | 3-4 hours | ⭐⭐ |

**Total Course Time:** ~10-14 hours | **Skill Progression:** Beginner → Ready for Production

---

## 📚 Learning Chapters

*Choose your learning path based on your experience level and goals*

### 🚀 Chapter 1: Foundation & Quick Start
**Wetin You Need Before You Start**: Azure subscription, basic knowledge of command line  
**Time**: 30-45 minutes  
**Level of Complexity**: ⭐

#### Wetin You Go Learn
- Understand di basic things about Azure Developer CLI
- Install AZD for your platform
- Your first deployment wey succeed

#### Learning Resources
- **🎯 Start Here**: [Wetin Be Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Theory**: [AZD Basics](docs/chapter-01-foundation/azd-basics.md) - Main concepts and terminology
- **⚙️ Setup**: [Installation & Setup](docs/chapter-01-foundation/installation.md) - Guides for different platforms
- **🛠️ Practical Work**: [Your First Project](docs/chapter-01-foundation/first-project.md) - Tutorial wey show each step
- **📋 Quick Reference**: [Command Cheat Sheet](resources/cheat-sheet.md)

#### Practical Exercises
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 Wetin You Go Achieve for Dis Chapter**: Successfully deploy one simple web application to Azure wit AZD

**✅ How to Confirm Say E Succeed:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 Time You Go Spend:** 30-45 minutes  
**📈 Your Skill Level After:** You fit deploy basic applications by yourself

---

### 🤖 Chapter 2: AI-First Development (Dem Recommend Am for AI Developers)
**Wetin You Need Before You Start**: You don finish Chapter 1  
**Time**: 1-2 hours  
**Level of Complexity**: ⭐⭐

#### Wetin You Go Learn
- How Microsoft Foundry integrate wit AZD
- How to deploy applications wey AI dey power
- Understand AI service configurations

#### Learning Resources
- **🎯 Start Here**: [Microsoft Foundry Integration](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI Agents**: [AI Agents Guide](docs/chapter-02-ai-development/agents.md) - Deploy intelligent agents wit AZD
- **📖 Patterns**: [AI Model Deployment](docs/chapter-02-ai-development/ai-model-deployment.md) - Deploy and manage AI models
- **🛠️ Workshop**: [AI Workshop Lab](docs/chapter-02-ai-development/ai-workshop-lab.md) - Make your AI solutions ready for AZD
- **🎥 Interactive Guide**: [Workshop Materials](workshop/README.md) - Learn for browser wit MkDocs * DevContainer Environment
- **📋 Templates**: [Microsoft Foundry Templates](#featured-microsoft-foundry-templates)
- **📝 Examples**: [AZD Deployment Examples](examples/README.md)

#### Practical Exercises
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Wetin You Go Achieve for Dis Chapter**: Deploy and configure one chat application wey AI dey power, wit RAG capabilities

**✅ How to Confirm Say E Succeed:**
```bash
# After Chapter 2, you should be able to:
azd init --template azure-search-openai-demo .
azd up
# Test the AI chat interface
# Ask questions and get AI-powered responses with sources
# Verify search integration works
azd monitor  # Check Application Insights shows telemetry
azd down --force --purge
```

**📊 Time You Go Spend:** 1-2 hours  
**📈 Your Skill Level After:** You fit deploy AI learning applications and identify extra things wey dem need to make am ready for production
**💰 Know About Cost:** Understand $80-150/month dev cost, $300-3500/month production cost

#### 💰 Cost Things to Consider for AI Deployments

**Development Environment (Estimated $80-150/month):**
- Microsoft Foundry Models (Pay-as-you-go): $0-50/month (based on how many tokens you use)
- AI Search (Basic tier): $75/month
- Container Apps (Consumption): $0-20/month
- Storage (Standard): $1-5/month

**Production Environment (Estimated $300-3,500+/month):**
- Microsoft Foundry Models (PTU for performance wey dey steady): $3,000+/month OR Pay-as-go if you use am plenty
- AI Search (Standard tier): $250/month
- Container Apps (Dedicated): $50-100/month
- Application Insights: $5-50/month
- Storage (Premium): $10-50/month

**💡 Tips to Reduce Cost:**
- Check model inference prices and credits for your account; Azure OpenAI no get one free monthly allowance of 50,000 tokens wey apply to everybody
- Run `azd down` to delete resources wey you no need again, after you check di environment wey you select
- Start wit consumption-based billing; upgrade to PTU only for production
- Use `azd provision --preview` to check planned infrastructure, then calculate di price of di resources wey come out wit Azure Pricing Calculator
- Turn on auto-scaling: pay only for di usage wey really happen

**Cost Monitoring:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Chapter 3: Configuration & Authentication
**Wetin You Need Before You Start**: You don finish Chapter 1  
**Time**: 45-60 minutes  
**Wahala level**: ⭐⭐

#### Wetin You Go Learn
- Set up and manage environment
- Best way to handle authentication and security
- Name and arrange resources

#### Learning Resources
- **📖 Configuration**: [Configuration Guide](docs/chapter-03-configuration/configuration.md) - Set up environment
- **🔐 Security**: [Authentication methods and managed identity](docs/chapter-03-configuration/authsecurity.md) - Authentication methods
- **📝 Examples**: [Database App Example](examples/database-app/README.md) - AZD Database Examples

#### Practical Exercises
- Set up plenty environments (dev, staging, prod)
- Set up managed identity authentication
- Set different configuration for each environment

**💡 Wetin You Go Achieve for This Chapter**: Manage plenty environments with correct authentication and security

---

### 🏗️ Chapter 4: Infrastructure as Code & Deployment
**Wetin You Need Before You Start**: You don finish Chapters 1-3  
**Time**: 1-1.5 hours  
**Wahala level**: ⭐⭐⭐

#### Wetin You Go Learn
- Advanced deployment methods
- Infrastructure as Code with Bicep
- Ways to provide resources

#### Learning Resources
- **📖 Deployment**: [Deployment Guide](docs/chapter-04-infrastructure/deployment-guide.md) - Complete workflows
- **🏗️ Resource Provisioning**: [Provisioning Resources](docs/chapter-04-infrastructure/provisioning.md) - Azure resource management
- **📝 Examples**: [Container App Example](../../examples/container-app) - Containerized deployments

#### Practical Exercises
- Create your own Bicep templates
- Deploy apps wey get plenty services
- Use blue-green deployment methods

**💡 Wetin You Go Achieve for This Chapter**: Deploy complex apps wey get plenty services with custom infrastructure templates

---

### 🎯 Chapter 5: Multi-Agent AI Solutions (Advanced)
**Wetin You Need Before You Start**: You don finish Chapters 1-2  
**Time**: 2-3 hours  
**Wahala level**: ⭐⭐⭐⭐

#### Wetin You Go Learn
- Multi-agent architecture methods
- How to coordinate and manage agents
- AI deployments wey ready for production

#### Learning Resources
- **🤖 Featured Design**: [Retail Multi-Agent Solution](examples/retail-scenario.md) - Architecture blueprint, no be complete application
- **🛠️ ARM Templates**: [ARM Template Package](../../examples/retail-multiagent-arm-template) - Infrastructure scaffold; check wetin you need first and the application parts wey dey miss
- **📖 Architecture**: [Multi-agent coordination methods](docs/chapter-06-pre-deployment/coordination-patterns.md) - Methods

#### Practical Exercises
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Wetin You Go Achieve for This Chapter**: Understand multi-agent design and know the implementation, validation, and operations work wey you still need apart from infrastructure scaffold

---

### 🔍 Chapter 6: Pre-Deployment Validation & Planning
**Wetin You Need Before You Start**: You don finish Chapter 4  
**Time**: 1 hour  
**Wahala level**: ⭐⭐

#### Wetin You Go Learn
- Plan capacity and check resources
- Ways to choose SKU
- Pre-flight checks and automation

#### Learning Resources
- **📊 Planning**: [Capacity Planning](docs/chapter-06-pre-deployment/capacity-planning.md) - Resource validation
- **💰 Selection**: [SKU Selection](docs/chapter-06-pre-deployment/sku-selection.md) - Choices wey save money
- **✅ Validation**: [Pre-flight Checks](docs/chapter-06-pre-deployment/preflight-checks.md) - Automated scripts

#### Practical Exercises
- Run scripts to check capacity
- Choose SKUs wey go reduce cost
- Set up automated checks before deployment

**💡 Wetin You Go Achieve for This Chapter**: Check and improve deployments before you run dem

---

### 🚨 Chapter 7: Troubleshooting & Debugging
**Wetin You Need Before You Start**: You don finish any deployment chapter  
**Time**: 1-1.5 hours  
**Wahala level**: ⭐⭐

#### Wetin You Go Learn
- Systematic ways to find and fix wahala
- Common wahala and solutions
- How to troubleshoot AI wahala

#### Learning Resources
- **🔧 Common Wahala**: [Common Wahala](docs/chapter-07-troubleshooting/common-issues.md) - FAQ and solutions
- **🕵️ Debugging**: [Debugging Guide](docs/chapter-07-troubleshooting/debugging.md) - Step-by-step methods
- **🤖 AI Wahala**: [AI-Specific Troubleshooting](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - AI service wahala

#### Practical Exercises
- Find wetin cause deployment failures
- Fix authentication wahala
- Find and fix AI service connection wahala

**💡 Wetin You Go Achieve for This Chapter**: Find and fix common deployment wahala by yourself

---

### 🏢 Chapter 8: Production & Enterprise Patterns
**Wetin You Need Before You Start**: You don finish Chapters 1-4  
**Time**: 2-3 hours  
**Wahala level**: ⭐⭐⭐⭐

#### Wetin You Go Learn
- Production deployment methods
- Enterprise security methods
- Monitoring and cost optimization

#### Learning Resources
- **🏭 Production**: [Production AI Best Practices](docs/chapter-08-production/production-ai-practices.md) - Enterprise methods
- **📝 Examples**: [Microservices Example](../../examples/microservices) - Complex architectures
- **📊 Monitoring**: [Application Insights integration](docs/chapter-06-pre-deployment/application-insights.md) - Monitoring

#### Practical Exercises
- Use enterprise security methods
- Set up full monitoring
- Deploy to production with proper governance

**💡 Wetin You Go Achieve for This Chapter**: Deploy applications wey ready for enterprise, with all the production features

---

## 🎓 Workshop Overview: Hands-On Learning Experience

> **⚠️ WORKSHOP STATUS: Dem Still Dey Develop Am**  
> Dem still dey develop and improve the workshop materials. The main modules dey work, but some advanced sections never complete. We dey work hard to finish all the content. [Check progress →](workshop/README.md)

### Interactive Workshop Materials
**Full hands-on learning with browser-based tools and guided exercises**

Our workshop materials give structured, interactive learning wey add to the chapter-based curriculum above. Dem design am for self-paced learning and sessions wey instructor dey lead.

#### 🛠️ Workshop Features
- **Browser-Based Interface**: Complete MkDocs-powered workshop with search, copy, and theme features
- **GitHub Codespaces Integration**: Set up development environment with one click
- **Structured Learning Path**: 8 guided exercise modules (3-4 hours altogether)
- **Progressive Methodology**: Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
- **Interactive DevContainer Environment**: Tools and dependencies wey dem don set up already

#### 📚 Workshop Module Structure
The workshop dey follow **8-module progressive method** wey go take you from discovery reach deployment mastery:

| Module | Topic | Wetin You Go Do | Time |
|--------|-------|----------------|----------|
| **0. Introduction** | Workshop Overview | Understand learning objectives, wetin you need before you start, and workshop structure | 15 min |
| **1. Selection** | Template Discovery | Explore AZD templates and choose the correct AI template for your situation | 20 min |
| **2. Validation** | Deploy & Check | Deploy the template with `azd up` and check say the infrastructure dey work | 30 min |
| **3. Deconstruction** | Understand the Structure | Use GitHub Copilot to explore template architecture, Bicep files, and how the code arrange | 30 min |
| **4. Configuration** | Deep Dive into azure.yaml | Master `azure.yaml` configuration, lifecycle hooks, and environment variables | 30 min |
| **5. Customization** | Make Am Your Own | Enable AI Search, tracing, evaluation, and customize am for your situation | 45 min |
| **6. Teardown** | Clean Up | Safely remove resources with `azd down --purge` | 15 min |
| **7. Wrap-up** | Wetin to Do Next | Review wetin you don achieve and the main ideas, then continue your learning journey | 15 min |

**Workshop Flow:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 How to Start the Workshop
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Wetin You Go Learn for the Workshop
When dem finish the workshop, participants go fit:
- **Deploy Production AI Applications**: Use AZD with Microsoft Foundry services
- **Master Multi-Agent Architectures**: Build coordinated AI agent solutions
- **Use Best Security Practices**: Set up authentication and access control
- **Optimize for Scale**: Design deployments wey no cost too much and perform well
- **Troubleshoot Deployments**: Fix common wahala by yourself

#### 📖 Workshop Resources
- **🎥 Interactive Guide**: [Workshop Materials](workshop/README.md) - Browser-based learning environment
- **📋 Instructions for Each Module**:
  - [0. Introduction](workshop/docs/instructions/0-Introduction.md) - Workshop overview and objectives
  - [1. Selection](workshop/docs/instructions/1-Select-AI-Template.md) - Find and choose AI templates
  - [2. Validation](workshop/docs/instructions/2-Validate-AI-Template.md) - Deploy and check templates
  - [3. Deconstruction](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Explore template architecture
  - [4. Configuration](workshop/docs/instructions/4-Configure-AI-Template.md) - Master azure.yaml
  - [5. Customization](workshop/docs/instructions/5-Customize-AI-Template.md) - Customize am for your situation
  - [6. Teardown](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Clean up resources
  - [7. Wrap-up](workshop/docs/instructions/7-Wrap-up.md) - Review and next steps
- **🛠️ AI Workshop Lab**: [AI Workshop Lab](docs/chapter-02-ai-development/ai-workshop-lab.md) - AI-focused exercises
- **💡 Quick Start**: [Workshop Setup Guide](workshop/README.md#browser-based-guide) - Set up environment

**E good for**: Company training, university courses, self-paced learning, and developer bootcamps.

---

## 📖 Deep Dive: AZD Capabilities

Apart from the basics, AZD get powerful features for production deployments:

- **Template-based deployments** - Use ready-made templates for common application patterns
- **Infrastructure as Code** - Manage Azure resources with Bicep or Terraform  
- **Integrated workflows** - Easily provide, deploy, and monitor applications
- **Developer-friendly** - Dem optimize am for developer productivity and experience

### **AZD + Microsoft Foundry: Perfect for AI Deployments**

**Why You Go Use AZD for AI Solutions?** AZD dey solve the main wahala wey AI developers dey face:

- **Templates Ready for AI** - Templates wey dem don configure for Microsoft Foundry Models, Azure AI Services, and ML workloads
- **Secure AI Deployments** - Security patterns wey dey inside for AI services, API keys, and model endpoints  
- **Production AI Patterns** - Best practices for AI application deployments wey fit grow and no cost too much
- **AI Workflows from Start to Finish** - From model development reach production deployment with proper monitoring
- **Cost Optimization** - Smart ways to allocate resources and scale AI workloads
- **Microsoft Foundry Integration** - Easy connection to Microsoft Foundry model catalog and endpoints

---

## 🎯 Templates & Examples Library

### Featured: Microsoft Foundry Templates
**Start here if you dey deploy AI applications!**

> **Note:** These templates show different AI patterns. Some na external Azure Samples, while others na local implementations.

| Template | Chapter | Wahala level | Services | Type |
|----------|---------|------------|----------|------|
| [**Start with AI chat**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Chapter 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | External |
| [**Start with AI agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Chapter 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| External |
| [**Azure Search + OpenAI Demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Chapter 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (default) + Storage | External |
| [**OpenAI Chat App Quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Chapter 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | External |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Chapter 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | External |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Chapter 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | External |
| [**Retail Multi-Agent Solution**](examples/retail-scenario.md) | Chapter 5 | ⭐⭐⭐⭐ | Architecture proposal and infrastructure scaffold; dem need to build the application | **Local blueprint** |

### Featured: Complete Learning Scenarios
**Learning templates wey dem connect to chapters; check the status of each upstream project**

The `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, and `contoso-chat` repositories **don archive**
when we check am on December 10, 2026. The links below na references to old information,
no be deployment recommendations wey dem still maintain. Use the
[local applications](examples/README.md) or an active template wey you don check wetin e need
. No external template for here get certification say e ready for production.

| Template | Learning Chapter | Wahala level | Main Thing You Go Learn |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Chapter 2 | ⭐ | Basic AI deployment patterns |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Chapter 2 | ⭐⭐ | RAG implementation with Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Chapter 2 | ⭐⭐ | Chat wey agents dey power and sample-specific evaluation tests |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Chapter 5 | ⭐⭐⭐ | Agent framework and function calling |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Chapter 8 | ⭐⭐⭐ | Enterprise AI orchestration |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Chapter 5 | ⭐⭐⭐⭐ | Multi-agent architecture wit Customer and Inventory agents |

### Learning by Example Type

> **📌 Local vs. External Examples:**  
> **Local Examples** (inside dis repo) = Check the example README to see implementation status and wetin you need before you start
> **External Examples** (Azure Samples) = Clone from the repositories we link

#### Local Examples (Ready to Use)
- [**Retail Multi-Agent Solution**](examples/retail-scenario.md) - Architecture blueprint wit ARM infrastructure scaffold
  - Proposed roles for Customer and Inventory agents
  - You still need to implement and verify monitoring, evaluation, and application code
  - Just provision resources no go create working retail application

#### Local Examples - Container Applications (Chapters 2-5)
**Full container deployment examples wey dey dis repository:**
- [**Container App Examples**](examples/container-app/README.md) - Full guide to containerized deployments
  - [Simple Flask API](../../examples/container-app/simple-flask-api) - Basic REST API wey fit scale down to zero
  - [Microservices Architecture](../../examples/container-app/microservices) - Two-service learning sample; you still need extra work to make am production-ready
  - Quick Start, Production, and Advanced deployment patterns
  - Guidance for monitoring, security, and cost optimization

#### External Examples - Simple Applications (Chapters 1-2)
**Old references and one active container example (check the status before you use am):**
- [Simple Web App - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Basic deployment patterns
- [Static Website - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Static content deployment
- [Container App - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API deployment

#### External Examples - Database Integration (Chapter 3-4)  
- [Database App - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Database connectivity patterns
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Serverless data workflow

#### External Examples - Advanced Patterns (Chapters 4-8)
- [Java Microservices](https://github.com/Azure-Samples/java-microservices-aca-lab) - Multi-service architectures
- [Container Apps Jobs](https://github.com/Azure-Samples/container-apps-jobs) - Background processing  
- [Enterprise ML Pipeline](https://github.com/Azure/mlops-v2) - MLOps reference patterns; no be AZD template wey you fit use straight away

### External Template Collections
- [**Official AZD Template Gallery**](https://azure.github.io/awesome-azd/) - Collection of official and community templates wey dem don select
- [**Azure Developer CLI Templates**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learn template documentation
- [**Examples Directory**](examples/README.md) - Local learning examples wit detailed explanations

---

## 📚 Learning Resources & References

### Quick References
- [**Command Cheat Sheet**](resources/cheat-sheet.md) - Important azd commands arranged by chapter
- [**Glossary**](resources/glossary.md) - Azure and azd terms  
- [**FAQ**](resources/faq.md) - Common questions arranged by learning chapter
- [**Study Guide**](resources/study-guide.md) - Full practice exercises

### Hands-On Workshops
- [**AI Workshop Lab**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Make your AI solutions ready for AZD deployment (2-3 hours)
- [**Interactive Workshop**](workshop/README.md) - Guided exercises wit 8 modules, MkDocs, and GitHub Codespaces
  - E follow: Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up

### External Learning Resources
- [Azure Developer CLI Documentation](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Pricing Calculator](https://azure.microsoft.com/pricing/calculator/)
- [Azure Status](https://status.azure.com/)

### AI Agent Skills for Your Editor
- [**Microsoft Azure Skills on skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 open agent skills for Azure AI, Foundry, deployment, diagnostics, cost optimization, and more. Install dem inside GitHub Copilot, Cursor, Claude Code, or any agent wey dem support:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Quick Troubleshooting Guide

**Common problems wey beginners dey face and quick solutions:**

<details>
<summary><strong>❌ "azd: command not found"</strong></summary>

```bash
# Install AZD first
# Windows (PowerShell):
winget install microsoft.azd

# macOS:
brew tap azure/azd && brew install azd

# Linux:
curl -fsSL https://aka.ms/install-azd.sh | bash

# Verify installation
azd version
```
</details>

<details>
<summary><strong>❌ "No subscription found" or "Subscription not set"</strong></summary>

```bash
# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id-or-name>"

# Set for AZD environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# Verify
az account show
```
</details>

<details>
<summary><strong>❌ "InsufficientQuota" or "Quota exceeded"</strong></summary>

```bash
# Try different Azure region
azd env set AZURE_LOCATION "westus2"
azd up

# Or use smaller SKUs in development
# Edit infra/main.parameters.json:
{
  "sku": "B1"  // Instead of "P1V2"
}
```
</details>

<details>
<summary><strong>❌ "azd up" fails halfway through</strong></summary>

```bash
# Option 1: Inspect the error and retry after correcting its cause
azd show
azd up --debug

# Option 2: Just fix infrastructure
azd provision

# Option 3: Check detailed status
azd show

# Option 4: Check logs in Azure Monitor
azd monitor --logs
```
</details>

<details>
<summary><strong>❌ "Authentication failed" or "Token expired"</strong></summary>

```bash
# Re-authenticate for AZD
azd auth logout
azd auth login

# Optional: refresh Azure CLI too if you are running az commands
az logout
az login

# Verify authentication
az account show
```
</details>

<details>
<summary><strong>❌ "Resource already exists" or naming conflicts</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ Template deployment dey take too long</strong></summary>

**Normal waiting times:**
- Simple web app: 5-10 minutes
- App wit database: 10-15 minutes
- AI applications: 15-25 minutes (OpenAI provisioning dey slow)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ "Permission denied" or "Forbidden"</strong></summary>

```bash
# Check your Azure role
az role assignment list --assignee $(az account show --query user.name -o tsv)

# You need at least "Contributor" role
# Ask your Azure admin to grant:
# - Contributor (for resources)
# - User Access Administrator (for role assignments)
```
</details>

<details>
<summary><strong>❌ Can't find deployed application URL</strong></summary>

```bash
# Show all service endpoints
azd show

# Or open Azure Portal
azd monitor

# Check specific service
azd env get-values
# Look for *_URL variables
```
</details>

### 📚 Full Troubleshooting Resources

- **Common Issues Guide:** [Detailed Solutions](docs/chapter-07-troubleshooting/common-issues.md)
- **AI-Specific Issues:** [AI Troubleshooting](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Debugging Guide:** [Step-by-step Debugging](docs/chapter-07-troubleshooting/debugging.md)
- **Get Help:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Course Completion & Certification

### Track Your Progress
Track how you dey learn through each chapter:

- [ ] **Chapter 1**: Foundation & Quick Start ✅
- [ ] **Chapter 2**: AI-First Development ✅  
- [ ] **Chapter 3**: Configuration & Authentication ✅
- [ ] **Chapter 4**: Infrastructure as Code & Deployment ✅
- [ ] **Chapter 5**: Multi-Agent AI Solutions ✅
- [ ] **Chapter 6**: Pre-Deployment Validation & Planning ✅
- [ ] **Chapter 7**: Troubleshooting & Debugging ✅
- [ ] **Chapter 8**: Production & Enterprise Patterns ✅

### Check Wetin You Learn
After you finish each chapter, check wetin you know by:
1. **Practical Exercise**: Complete the hands-on deployment for the chapter
2. **Knowledge Check**: Read the FAQ section for your chapter
3. **Community Discussion**: Share your experience for Azure Discord
4. **Next Chapter**: Move go the next level of complexity

### Benefits of Completing the Course
After you finish all the chapters, you go get:
- **Production Experience**: You don deploy real AI applications to Azure
- **Professional Skills**: Deployment skills wey ready for enterprise  
- **Community Recognition**: Active member of the Azure developer community
- **Career Advancement**: AZD and AI deployment expertise wey people dey look for

---

## 🤝 Community & Support

### Get Help & Support
- **Technical Issues**: [Report bugs and request features](https://github.com/microsoft/azd-for-beginners/issues)
- **Learning Questions**: [Microsoft Azure Discord Community](https://discord.gg/microsoft-azure) and [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **AI-Specific Help**: Join the [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Documentation**: [Official Azure Developer CLI documentation](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Community Insights from Microsoft Foundry Discord

**Topics wey the community dey discuss:**
- Multi-service deployments, credential management, and production readiness
- AI-specific templates, troubleshooting guides, and best practices

**Join our community to:**
- Share your AZD + AI experience and get help
- See new AI templates early before others
- Contribute to best practices for AI deployment
- Influence how dem go develop future AI + AZD features

### Contribute to the Course
We welcome contributions! Abeg read our [Contributing Guide](CONTRIBUTING.md) to see details about:
- **Content Improvements**: Improve existing chapters and examples
- **New Examples**: Add real-life scenarios and templates  
- **Translation**: Help us maintain support for multiple languages
- **Bug Reports**: Make things more accurate and clear
- **Community Standards**: Follow our guidelines for an inclusive community

---

## 📄 Course Information

### License
Dem license dis project under the MIT License - check the [LICENSE](../../LICENSE) file for details.

### Related Microsoft Learning Resources

Our team dey create other full learning courses:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j for Beginners](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js for Beginners](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain for Beginners](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agents
[![AZD for Beginners](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI for Beginners](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP for Beginners](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI Agents for Beginners](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generative AI Series
[![Generative AI for Beginners](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generative AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generative AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generative AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Core Learning
[![ML for Beginners](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Data Science for Beginners](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI for Beginners](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cybersecurity for Beginners](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Web Dev for Beginners](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT for Beginners](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR Development for Beginners](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot Series
[![Copilot for AI Paired Programming](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot for C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot Adventure](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ How to Waka Through Di Course

**🚀 You Ready to Start Learning??**

**Beginners**: Start with [Chapter 1: Foundation & Quick Start](#-chapter-1-foundation--quick-start)  
**AI Developers**: Jump go [Chapter 2: AI-First Development](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Experienced Developers**: Start with [Chapter 3: Configuration & Authentication](#️-chapter-3-configuration--authentication)

**Next Steps**: [Start Chapter 1 - AZD Basics](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->