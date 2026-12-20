# Changelog - AZD For Beginners

## Introduction

Dis changelog dey dokument all di important changes, updates, and improvements wey happen for AZD For Beginners repository. We dey follow semantic versioning principles and dey maintain dis log to help users understand wetin don change between versions.

## Learning Goals

As you review dis changelog, you go:
- Know about new features and content wey dem add
- Understand improvements wey dem make to existing documentation
- Track bug fixes and corrections wey help make sure say information correct
- Follow how di learning materials dey change over time

## Learning Outcomes

After you review changelog entries, you go fit:
- Identify new content and resources wey dey available for learning
- Understand which sections dem don update or improve
- Plan your learning path based on di latest materials
- Contribute feedback and suggestions for future improvements

## Version History

### [Unreleased] - 2026-12-10

#### Sample modernization and verification
- Record azd **1.40.2**, current local application dependencies, and di difference between di current core release and di Foundry bundle minimum version.
- Modernize di four local applications and verify di Azure-backed behavior wey dem document: Flask CRUD, gateway/product requests and correlated telemetry, SQL persistence with di correct managed identity, and passwordless chat with conversation history.
- Correct retail model/version/SKU defaults and add one synthetic Entra-based inference checker with completed-response, exact-answer, embedding-shape, redirect, and private-error safeguards. Eleven retail regressions dey run without Azure credentials for documentation CI.
- Build di complete Bookworm dev-container features image and correct Docker feature, optional Node package installation, and Azure CLI packaging problems.
- Pin ten external repositories and document all 20 component outcomes: four images, two C# API compilations and five Java module build/test checks don complete; nine units still blocked.

#### Documentation and learning path
- Link di [sample validation record](examples/VALIDATION.md) from di course and chapter entry points, and keep historical chapter reviews separate from new sample checks we don run.
- Update di [study guide](resources/study-guide.md) and beginner quick starts to use di maintained Flask sample instead of archived todo templates.
- Show di difference between runnable local applications, retail placeholders, external source builds, model inference, and production-readiness work.
- Document five separate external deployment plans, synthetic-only inputs, passwordless authentication, and clear cleanup ownership.

#### Limits and privacy
- Full multi-region retail provisioning still dey blocked by service capacity and one service-side provisioning restriction. Successful inventory/embedding inference no mean say di full retail application don pass certification.
- Default dev-container post-create encounter public PyPI TLS failures; di explicit certificate-verified mirror path pass. Dem no test privileged Docker-in-Docker runtime or interactive Codespaces startup.
- External build checks use clean public source, and dem clearly label alternate public package transports; dem no use external cloud deployments, private data, stored API keys, or passwords.
- Public records no include private account/resource identifiers, endpoint values, environment dumps, tokens, model output, or vectors. Archived references and older changelog entries remain historical, dem no be current deployment recommendations.
- Dem don complete separately approved retail cleanup, and dem explicitly verify say resource group no dey. Di dedicated chat Foundry group still dey and dem keep am; di original temporary groups and unused fallback group no dey. Dem no resubmit any deletion, and dem no delete unrelated resources or purge soft-deleted items.

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry extension 1.0 don become generally available

Di `microsoft.foundry` 1.0 bundle don **launch and e dey generally available**, as dem announce on [November 5, 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Di course now teach di released GA workflow, e no dey teach one upcoming release. Start with AZD **1.37.0 or later** and `azd ext install microsoft.foundry`.

#### Wetin dis course update include
- Di English guidance use di GA bundle as di default installation path and explain di seven core extensions wey get independent versioning.
- One [hosted-agent walkthrough](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) cover di upstream Python Agent Framework Responses API sample, current uv, Python 3.13+, new/and existing project selection, model reuse, and review of `azure.yaml`.
- Di local-to-cloud workflow cover Agent Inspector testing, Azure-backed model-call costs, remote code builds, deployed invocation, cloud tracing, deployment preview, logs, and diagnostics.
- Separate evaluation guidance cover how to generate and review datasets/rubrics, set up one named evaluation, register assets, and inspect results. Older evaluation/optimization instructions na migration history, dem no be di current release baseline.
- Foundry CI/CD guidance include runner extension installation, authenticated deployment, evaluation assets/access, and one clear quality gate.
- Cleanup guidance show di difference between newly created and reused Foundry projects. Di workshop link to di separate GA exercise without replacing its sample-specific tests.
- Course navigation, learning objectives, setup prerequisites, cheat sheet, FAQ, and study guide now reflect di GA workflow. Dem no dey manually edit generated translations.

#### Review scope
- Based on di GA announcement, linked Microsoft Learn guidance, and di upstream sample configuration. Dem no perform live Azure provisioning, deployment, model invocation, or evaluation.
- Bundle GA no mean say every optional feature, independent extension, or SDK don reach GA, and e no certify say di examples ready for production.

### [v3.24.0]- 2026-11-04

#### Fixed
- Repair English course navigation, paths for moved pages, missing anchors, and old external references, including di Chapter 2 link to di production AI guide.
- Review current guidance against published AZD 1.37.2, agents 1.0.0-beta.23, and evaluations 1.0.0-beta.2. Document di separate `azd ai eval` workflow and optimization configuration migration.
- Correct unsupported CLI flags, authentication boundaries, plaintext environment/and secret guidance, infrastructure updates, model configuration, and destructive recovery examples.
- Refresh di workshop using di current AI Agents sample, including real hooks, configuration inputs, evaluation tests, red-teaming entry points, and observability.
- Correct claims about example implementation and fix related application/infrastructure/configuration issues. Di retail architecture material dey clearly separated from one complete working application.
- Restore di CodeQL language matrix, choose supported Node.js 24 for di dev container, and make setup validators report failed version commands.

#### Add
- One English-only offline link/anchor checker, regression tests, and documentation workflow wey also build di workshop in strict mode. Generated translations and translated images no dey included.

#### Validation scope
- Checks for source, syntax, configuration, local behavior, and network links no prove live Azure deployability, quota, RBAC, regional model availability, billing, security compliance, or production readiness.
- Older entries below na historical records, dem no be current command or release instructions.

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 Refresh: Version Currency Update
**Dis version validate di course again against `azd` `1.27.1` (July 2026, latest stable release) and di current preview AI agent extension `azure.ai.agents` `1.0.0-beta.5`, to update every "validated against" banner after di 1.26.0, 1.27.0, and 1.27.1 releases.**

#### Changed
- **✅ Validation baseline don update** from `azd 1.25.6` (June 2026) go reach `azd 1.27.1` (July 2026) for di root README, all chapter READMEs, di Chapter 1 dev-container lesson (including pinned-version examples), di Chapter 4 custom-templates lesson, di Chapter 5 multi-agent lesson, and di workshop docs
- **🤖 Chapter 2 baseline don refresh** from `azd 1.23.12` (March 2026) go reach `azd 1.27.1` for `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`, and `microsoft-foundry-integration.md`validation-note dates don update to 2026-07-13
- **🧩 AI agent extension don upgrade** from `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` go reach di current `1.0.0-beta.5` release for di Chapter 2 README and `agents.md`
- **🧪 Workshop validation example** (`azd version` output) don update to `1.27.1`

#### Notes about relevant azd releases (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Go support for Azure Functions on Flex Consumption, `azd config sub-filter` per-tenant subscription filters, self-contained extension bundles (`azd x pack --bundle`), and `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Model Azure AI Foundry projects/agents directly inside `azure.yaml` (Bicep-less/Terraform-less init), container deployment support for App Service (`host: appservice` + `language: docker`), direct `-s/--source` for `azd extension` commands, and `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` flag for `azd extension install`, dem don remove deprecated models from catalog/quota prompts by default, and some bug fixes

#### Files Updated
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md`
- `docs/chapter-01-foundation/dev-containers.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/custom-templates.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

### [v3.22.0] - 2026-06-16

#### Beginner Gap-Fill #2: Template Authoring, Dev Containers, Pulumi, Azure DevOps, Service Principals, and More
**Dis version close di intermediate gaps wey di azd-coverage analysis still show: how to create and publish your own template, reproducible dev-container/and Codespaces environments, di Pulumi infrastructure provider, an Azure DevOps CI/and CD walkthrough, service-principal authentication, host-selection guidance (for AKS/and Spring Apps), `azd restore`/`azd package` explanations, hook error handling, and team/shared-environment practices.**

#### Added
- **🧱 New Chapter 4 lesson** `docs/chapter-04-infrastructure/custom-templates.md` — how to create your own azd template: required structure (`azure.yaml`, `infra/`, `src/`), di `metadata.template` field, how to parameterize infrastructure with di `uniqueString()` resource token and `azd-env-name` tag, how to test locally with `azd init --template <local-path>`, publish to GitHub, and submit to di Awesome AZD gallery
- **📦 New Chapter 1 lesson** `docs/chapter-01-foundation/dev-containers.md` — reproducible azd environments with Dev Containers and GitHub Codespaces: one minimal `.devcontainer/devcontainer.json` using di official `ghcr.io/azure/azure-dev/azd` feature, language-specific features, `docker-in-docker` for container hosts, and `azd auth login --use-device-code` for remote sign-in
- **🧩 Pulumi with azd** section inside `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, Pulumi folder layout, stacks mapped to azd environments, required outputs/tagging, and di same `azd up` / `azd down` workflow
- **🎯 Host-selection guidance** inside `docs/chapter-04-infrastructure/provisioning.md` — one beginner-friendly comparison of `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`, and `springapp`, with guidance on when to choose AKS or Azure Spring Apps
- **🛠️ Azure DevOps CI/and CD walkthrough** inside `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, service connection with workload identity federation ((OIDC)), di generated `azure-dev.yml`, and variable-group setup
- **🔑 Service Principals (Pattern 4)** don add to `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, non-interactive `azd auth login` using client secret or federated/OIDC credentials, when to use dem, and safe credential storage
- **🪝 Hook error-handling** subsection inside `docs/chapter-04-infrastructure/deployment-guide.md` — exit codes and `set -e`, `continueOnError`, how to test hooks separately with `azd hooks run`, OS-specific shells, and `--debug`
- **👥 Team / and shared environments** section inside `docs/chapter-03-configuration/configuration.md` — wetin dey inside `.azure/`, wetin to gitignore, environments for each developer, `azd env list`/`select`, and how to provide environment values in CI/and CD
- **🧰 `azd restore` and we expand `azd package`** explanations inside `resources/cheat-sheet.md` — wey go restore dependencies and build artifact wey fit deploy, without deploying am

#### Wetin Change
- **🧭 Chapter 4 lessons table** don update to add the new "Authoring Your Own Template" lesson (Lesson 3)
- **🧭 Chapter 1 lessons table** don update to add the new "Dev Containers & Codespaces" lesson (Lesson 5); navigation footers don connect between `bring-your-own-app.md` and `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Beginner Gap-Fill: Hands-On Multi-Agent Lesson, "Bring Your Own App," Terraform, and CI/CD Walkthrough
**This version close the biggest gaps for one complete beginner guide by adding two new hands-on lessons (one deployable multi-agent walkthrough and adding azd to an app wey don already dey), one hook introduction wey beginner fit understand, one Terraform-with-azd section, one step-by-step GitHub Actions pipeline walkthrough, explanation for the new preview extensions, and one clear checklist to verify deployment.**

#### Wey We Add
- **🤝 New Chapter 5 lesson** `docs/chapter-05-multi-agent/multi-agent-basics.md` — one fully hands-on, deployable walkthrough wey get two agents (orchestrator + specialists) wey use one real template (`contoso-creative-writer`), e explain when to use multi-agent, the `azd up` workflow, how to understand the deployed resources, cross-agent tracing, customization, and cleanup
- **📦 New Chapter 1 lesson** `docs/chapter-01-foundation/bring-your-own-app.md` — how to add azd to project wey don already dey with `azd init` ("use code in the current directory"), how to understand `azure.yaml` and `infra/`, `azd infra generate`, host detection, and how to deploy with `azd up`
- **🌐 Terraform with azd** section we don add to `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` config, `.tf` folder layout, required `AZURE_*` outputs and `azd-env-name` tagging, and the same `azd up` / `azd down` workflow (e close the gap wey dey where Terraform support claim dey, but na only Bicep dem show)
- **⚙️ Step-by-step GitHub Actions walkthrough** inside `docs/chapter-08-production/production-ai-practices.md` — from GitHub repo reach automated deployments: `azd pipeline config`, OIDC federated credentials (no stored secrets), the generated `azure-dev.yml`, and guidance about secrets and variables
- **🪝 Beginner introduction: "New to hooks?"** inside `docs/chapter-04-infrastructure/deployment-guide.md` — wetin hook be, table of hook stages, one simple first hook, and how to run hooks by hand with `azd hooks run`
- **✅ "Checklist to "Verify Your Deployment"** wey dem add to Step 5 of `docs/chapter-01-foundation/first-project.md` — smoke test, health-endpoint check, and clear success criteria
- **🧩 Explanation for new preview extensions** `azure.ai.skills` and `azure.ai.connections` (wetin dem be and when to use dem) inside `docs/chapter-08-production/production-ai-practices.md`

#### Wetin Change
- **🧭 Chapter 5 lessons table** don correct: `multi-agent-basics.md` na now Lesson 1 (the only lesson wey fully hands-on), and e clearly state say Lesson 2 dey for Chapter 6, while the Retail scenario na architecture blueprint, no be one-command template
- **🧭 Chapter 1 lessons table** now include the new "Bring Your Own App" lesson (Lesson 4)
- **🔗 Navigation footers** don update: `first-project.md` e now link go `bring-your-own-app.md`

#### Wetin We Fix
- **🧱 We close the Terraform gap wey dem claim but no show** — before, the course mention Terraform support but no show am
- **🔀 We correct Chapter 5 cross-links wey dey mislead** wey make am look like full multi-agent implementation dey, when na only architecture blueprint dey

#### Files We Update
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(new)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(new)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### AZD 1.25.6 Refresh, Full Agent Lifecycle Commands & Aspire Rebrand
**This version check the course again against `azd` `1.25.6` (June 2026) and the `azure.ai.agents` `0.1.40-preview` extension, e expand AI guidance from "scaffold an agent" reach the complete agent lifecycle (test → evaluate → optimize → inspect → delete), e bring out the new `azure.ai.skills` and `azure.ai.connections` preview extensions, and note the product name change from ".NET Aspire" to "Aspire".**

#### Wey We Add
- **🔁 Full coverage of agent lifecycle** for beginners and AI engineers across the docs:
  - `docs/chapter-01-foundation/azd-basics.md` — Lifecycle table (scaffold → test → measure → improve → inspect → clean up) we don add am to the Extensions and AI Commands section
  - `docs/chapter-08-production/production-ai-practices.md` — New "Managing the Agent Lifecycle" section wey cover `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, and `delete --force`
  - `resources/cheat-sheet.md` — We expand AI Agent Commands with `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, and `delete --force`
- **🧩 New preview extensions** wey we document: `azure.ai.skills` (reusable agent skills) and `azure.ai.connections` (Foundry connections) wey we add to the extensions table and cheat sheet
- **⏱️ Guidance about response timing** — `azd ai agent invoke` examples now mention say e print total latency and time-to-first-byte
- **📌 Version banner** inside the root README, to show learners `azd version` and `azd upgrade`

#### Wetin Change
- **✅ We update validation baseline** from `azd 1.23.12` (March 2026) reach `azd 1.25.6` (June 2026) for all chapter READMEs and workshop docs
- **🤖 Chapter 2 extension note** we update am from `azure.ai.agents` `0.1.18-preview` reach `0.1.40-preview`
- **🧪 Workshop validation example** (`azd version` output) we update am to `1.25.6`
- **🧭 README "What's New in azd Today""** we refresh am to highlight the full agent lifecycle, new AI extensions, and recent quality-of-life fixes (`azd init` idempotency, `azd auth login` clearing stale tokens, `azd tool` first-run prompt)
- **📖 Chapter 2 agents.md (Option 4)** now direct learners to the lifecycle commands after deployment instead of stopping at `azd up`

#### Wetin We Fix
- **🏷️ Product name** — we add note about Aspire rebrand (".NET Aspire" now just be "Aspire"); azd support for Aspire no change
- **🔎 Live release validation** confirm say stable CLI match the Azure Developer CLI release feed: `1.25.6` (2026-06-12) and `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### Files We Update
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `resources/cheat-sheet.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

---

### [v3.19.1] - 2026-03-27

#### Beginner Onboarding Clarification, Setup Validation & Final AZD Command Cleanup
**This version follow the AZD 1.23 validation sweep with one documentation check wey focus on beginners: e make AZD-first authentication guidance clear, add local setup validation scripts, check key commands against the live AZD CLI, and remove the last old command references from English source outside the changelog.**

#### Wey We Add
- **🧪 Beginner setup validation scripts** wey get `validate-setup.ps1` and `validate-setup.sh` so learners fit confirm say dem get the tools wey dem need before dem start Chapter 1
- **✅ Setup validation steps upfront** inside the root README and Chapter 1 README, so dem go catch missing requirements before `azd up`

#### Wetin Change
- **🔐 Beginner authentication guidance** now consistently show `azd auth login` as the main path for AZD workflows, while `az login` dem mark as optional unless person dey use Azure CLI commands directly
- **📚 Chapter 1 onboarding flow** now tell learners to check their local setup before installation, authentication, and first deployment steps
- **🛠️ Validator messages** now clearly separate requirements wey block progress from optional Azure CLI warnings for beginners wey dey use AZD only
- **📖 Configuration, troubleshooting, and example docs** now separate required AZD authentication from optional Azure CLI sign-in, where before dem show both without context

#### Wetin We Fix
- **📋 Remaining command references from English source** we update am to current AZD forms, including `azd config show` inside the cheat sheet and `azd monitor --overview` where the intended guidance na overview of Azure Portal
- **🧭 Beginner claims for Chapter 1** we soften dem so dem no promise too much about guaranteed zero errors or rollback behavior across all templates and Azure resources
- **🔎 Live CLI validation** confirm current support for `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, and `azd down --force --purge`

#### Files We Update
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `examples/container-app/README.md`
- `examples/database-app/README.md`
- `resources/cheat-sheet.md`
- `validate-setup.ps1`
- `validate-setup.sh`

---

### [v3.19.0] - 2026-03-26

#### AZD 1.23.12 Validation, Workshop Environment Expansion & AI Model Refresh
**This version check the docs against `azd` `1.23.12`, update old AZD command examples, refresh AI model guidance to current defaults, and expand workshop instructions beyond GitHub Codespaces to also support dev containers and local clones.**

#### Wey We Add
- **✅ Validation notes across core chapters and workshop docs** to make the tested AZD baseline clear for learners wey dey use newer or older CLI builds
- **⏱️ Guidance about deployment timeout** for AI app deployments wey dey take long and dey use `azd deploy --timeout 1800`
- **🔎 Steps to inspect extensions** with `azd extension show azure.ai.agents` inside AI workflow docs
- **🌐 Wider guidance about workshop environments** wey cover GitHub Codespaces, dev containers, and local clones with MkDocs

#### Wetin Change
- **📚 Chapter intro READMEs** now consistently mention validation against `azd 1.23.12` across foundation, configuration, infrastructure, multi-agent, pre-deployment, troubleshooting, and production sections
- **🛠️ AZD command references** we update dem to current forms across the docs:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` or `azd env get-value(s)` as the situation need
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` where the intended topic na overview of Application Insights
- **🧪 Provision preview examples** we simplify dem to current usage wey dem support, like `azd provision --preview` and `azd provision --preview -e production`
- **🧭 Workshop flow** we update am so learners fit finish the labs in Codespaces, one dev container, or local clone, instead of assuming say dem must use Codespaces only
- **🔐 Authentication guidance** now prefer `azd auth login` for AZD workflows, while `az login` dem present as optional when person dey use Azure CLI commands directly

#### Wetin We Fix
- **🪟 Windows installation commands** we standardize dem to the current `winget` package capitalization for the installation guide
- **🐧 Linux installation guidance** we correct am so e no give distro-specific `azd` package manager instructions wey no get support; instead, e point to release assets where e make sense
- **📦 AI model examples** don update from old defaults like `gpt-35-turbo` and `text-embedding-ada-002` go current examples like `gpt-4.1-mini`, `gpt-4.1`, and `text-embedding-3-large`
- **📋 Deployment and diagnostics snippets** don correct am make e use current environment and status commands for logs, scripts, and troubleshooting steps
- **⚙️ GitHub Actions guidance** don update from `Azure/setup-azd@v1.0.0` go `Azure/setup-azd@v2`
- **🤖 MCP/Copilot consent guidance** don update from `azd mcp consent` go `azd copilot consent list`

#### Wetin don improve
- **🧠 AI chapter guidance** now explain preview-sensitive `azd ai` behavior, tenant-specific login, current extension usage, and updated model deployment recommendations better
- **🧪 Workshop instructions** now use version examples wey realistic pass and clearer language for environment setup for hands-on labs
- **📈 Production and troubleshooting docs** now align better with current monitoring, fallback model, and cost-tier examples

#### Files wey don update
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-03-configuration/configuration.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-06-pre-deployment/preflight-checks.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `docs/chapter-07-troubleshooting/common-issues.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `workshop/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/1-Select-AI-Template.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`
- `workshop/docs/instructions/3-Deconstruct-AI-Template.md`
- `workshop/docs/instructions/5-Customize-AI-Template.md`

---

### [v3.18.0] - 2026-03-16

#### AZD AI CLI Commands, Content Validation & Template Expansion
**This version add `azd ai`, `azd extension`, and `azd mcp` command coverage for all AI-related chapters, fix broken links and deprecated code for agents.md, update the cheat sheet, and change the Example Templates section well-well with descriptions wey don validate and new Azure AI AZD templates.**

#### Wey don add
- **🤖 AZD AI CLI coverage** for 7 files (wey dey only for Chapter 8 before):
  - `docs/chapter-01-foundation/azd-basics.md` — New "Extensions and AI Commands" section wey introduce `azd extension`, `azd ai agent init`, and `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — Option 4: `azd ai agent init` with comparison table (template vs manifest approach)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — "AZD Extensions for Foundry" and "Agent-First Deployment" subsections
  - `docs/chapter-05-multi-agent/README.md` — Quick Start now show both template and manifest-based deployment paths
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Deploy section now include `azd ai agent init` option
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — "AZD AI Extension Commands for Diagnostics" subsection
  - `resources/cheat-sheet.md` — New "AI & Extensions Commands" section with `azd extension`, `azd ai agent init`, `azd mcp`, and `azd infra generate`
- **📦 New AZD AI example templates** inside `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — .NET RAG chat with Blazor WebAssembly, Semantic Kernel, and voice chat support
  - **azure-search-openai-demo-java** — Java RAG chat wey use Langchain4J with ACA/AKS deployment options
  - **contoso-creative-writer** — Multi-agent creative writing app wey use Azure AI Agent Service, Bing Grounding, and Prompty
  - **serverless-chat-langchainjs** — Serverless RAG wey use Azure Functions + LangChain.js + Cosmos DB with Ollama local dev support
  - **chat-with-your-data-solution-accelerator** — Enterprise RAG accelerator with admin portal, Teams integration, and PostgreSQL/Cosmos DB options
  - **azure-ai-travel-agents** — Multi-agent MCP orchestration reference app with servers for .NET, Python, Java, and TypeScript
  - **azd-ai-starter** — Small Azure AI infrastructure Bicep starter template
  - **🔗 Awesome AZD AI Gallery link** — Reference to the [awesome-azd AI gallery](https://azure.github.io/awesome-azd/?tags=ai) (80+ templates)

#### Wey don fix
- **🔗 agents.md navigation**: Previous/and Next links now follow Chapter 2 README lesson order (Microsoft Foundry Integration → Agents → AI Model Deployment)
- **🔗 agents.md broken links**: `production-ai-practices.md` don correct am to `../chapter-08-production/production-ai-practices.md` (3 occurrences)
- **📦 agents.md deprecated code**: Don replace `opencensus` with `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 agents.md invalid API**: Don move am `max_tokens` from `create_agent()` go `create_run()` as `max_completion_tokens`
- **🔢 agents.md token counting**: Don replace rough `len//4` estimate with `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: Don correct services from "Cognitive Search + App Service" to "Azure AI Search + Azure Container Apps" (default host change for Oct 2024)
- **contoso-chat**: Don update description make e mention Azure AI Foundry + Prompty, so e match the repo actual title and tech stack

#### Don remove
- **ai-document-processing**: Don remove template reference wey no dey work (repo no dey publicly accessible as AZD template)

#### Wey don improve
- **📝 agents.md exercises**: Exercise 1 now show expected output and `azd monitor` step; Exercise 2 get the full `FunctionTool` registration code; Exercise 3 replace unclear guidance with specific `prepdocs.py` commands
- **📚 agents.md resources**: Don update documentation links to current Azure AI Agent Service docs and quickstart
- **📋 agents.md Next Steps table**: Don add AI Workshop Lab link to cover the whole chapter

#### Files wey don update
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### Course Navigation Enhancement
**This version improve README.md chapter navigation with table format wey better.**

#### Wey change
- **Course Map Table**: Don improve am with direct lesson links, duration estimates, and complexity ratings
- **Folder Cleanup**: Don remove old folders wey repeat (deployment/, getting-started/, pre-deployment/, troubleshooting/)
- **Link Validation**: Don check all 21+ internal links for Course Map table

### [v3.16.0] - 2026-02-05

#### Product Name Updates
**This version update product references to current Microsoft branding.**

#### Wey change
- **Microsoft Foundry → Microsoft Foundry**: Don update all references across files wey no be translation files
- **Azure AI Agent Service → Foundry Agents**: Service name don update to match current branding

#### Files wey don update
- `README.md` - Main course landing page
- `changelog.md` - Version history
- `course-outline.md` - Course structure
- `docs/chapter-02-ai-development/agents.md` - AI agents guide
- `examples/README.md` - Examples documentation
- `workshop/README.md` - Workshop landing page
- `workshop/docs/index.md` - Workshop index
- `workshop/docs/instructions/*.md` - All workshop instruction files

---

### [v3.15.0] - 2026-02-05

#### Major Repository Restructuring: Chapter-Based Folder Names
**This version arrange the documentation into dedicated chapter folders make navigation clear pass.**

#### Folder Renames
Dem don replace old folders with folders wey get chapter numbers:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Don add new one: `docs/chapter-05-multi-agent/`

#### File Migrations
| File | From | To |
|------|------|---|
| azd-basics.md | getting-started/ | chapter-01-foundation/ |
| installation.md | getting-started/ | chapter-01-foundation/ |
| first-project.md | getting-started/ | chapter-01-foundation/ |
| configuration.md | getting-started/ | chapter-03-configuration/ |
| authsecurity.md | getting-started/ | chapter-03-configuration/ |
| microsoft-foundry-integration.md | microsoft-foundry/ | chapter-02-ai-development/ |
| agents.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-model-deployment.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-workshop-lab.md | microsoft-foundry/ | chapter-02-ai-development/ |
| production-ai-practices.md | microsoft-foundry/ | chapter-08-production/ |
| deployment-guide.md | deployment/ | chapter-04-infrastructure/ |
| provisioning.md | deployment/ | chapter-04-infrastructure/ |
| All pre-deployment files | pre-deployment/ | chapter-06-pre-deployment/ |
| All troubleshooting files | troubleshooting/ | chapter-07-troubleshooting/ |

#### Don add
- **📚 Chapter README files**: Don create README.md for each chapter folder wey get:
  - Learning objectives and duration
  - Lesson table with descriptions
  - Quick start commands
  - Navigation to other chapters

#### Wey change
- **🔗 Don update all internal links**: Don update 78+ paths across all documentation files
- **🗺️ Main README.md**: Don update Course Map with the new chapter structure
- **📝 examples/README.md**: Don update cross-references to chapter folders

#### Don remove
- Old folder structure (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### Repository Restructuring: Chapter Navigation
**This version add chapter navigation README files (v3.15.0 don replace am).**

---

### [v3.13.0] - 2026-02-05

#### New AI Agents Guide
**This version add full guide on how to deploy AI agents with Azure Developer CLI.**

#### Wey don add
- **🤖 docs/microsoft-foundry/agents.md**: Full guide wey cover:
  - Wetin AI agents be and how dem different from chatbots
  - Three agent templates for quick start (Foundry Agents, Prompty, RAG)
  - Agent architecture patterns (single agent, RAG, multi-agent)
  - Tool configuration and customization
  - Monitoring and metrics tracking
  - Cost considerations and optimization
  - Common troubleshooting scenarios
  - Three hands-on exercises with success criteria

#### Content Structure
- **Introduction**: Agent concepts for beginners
- **Quick Start**: Deploy agents with `azd init --template get-started-with-ai-agents`
- **Architecture Patterns**: Visual diagrams of agent patterns
- **Configuration**: Tool setup and environment variables
- **Monitoring**: Application Insights integration
- **Exercises**: Progressive hands-on learning (20-45 minutes each)

---

### [v3.12.0] - 2026-02-05

#### DevContainer Environment Update
**This version update the development container configuration with modern tools and better defaults for the AZD learning experience.**

#### Wey change
- **🐳 Base Image**: Don update am from `python:3.12-bullseye` go `python:3.12-bookworm` (latest Debian stable)
- **📛 Container Name**: Don rename am from "Python 3" to "AZD for Beginners" make e clear

#### Wey don add
- **🔧 New Dev Container Features**:
  - `azure-cli` with Bicep support turned on
  - `node:20` (LTS version for AZD templates)
  - `github-cli` for template management
  - `docker-in-docker` for container app deployments

- **🔌 Port Forwarding**: Ports wey don configure ahead for common development:
  - 8000 (MkDocs preview)
  - 3000 (Web apps)
  - 5000 (Python Flask)
  - 8080 (APIs)

- **🧩 New VS Code Extensions**:
  - `ms-python.vscode-pylance` - Better Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Azure Functions support
  - `ms-azuretools.vscode-docker` - Support for Docker
  - `ms-azuretools.vscode-bicep` - Support for Bicep language
  - `ms-azure-devtools.azure-resource-groups` - Azure resource management
  - `yzhang.markdown-all-in-one` - Markdown editing
  - `DavidAnson.vscode-markdownlint` - Markdown linting
  - `bierner.markdown-mermaid` - Support for Mermaid diagrams
  - `redhat.vscode-yaml` - Support for YAML (for azure.yaml)
  - `eamodio.gitlens` - Git visualization
  - `mhutchie.git-graph` - Git history

- **⚙️ VS Code settings**: We don add default settings for Python interpreter, format on save, and trimming whitespace

- **📦 Updated requirements-dev.txt**:
  - We don add MkDocs minify plugin
  - We don add pre-commit for code quality
  - We don add Azure SDK packages (azure-identity, azure-mgmt-resource)

#### Fixed
- **Post-Create Command**: E don dey verify AZD and Azure CLI installation when container start

---

### [v3.11.0] - 2026-02-05

#### README Overhaul Wey Easy for Beginners
**This version make README.md much easier for beginners to understand, and e add important resources for AI developers.**

#### Added
- **🆚 Comparison of Azure CLI and AZD**: Clear explanation of when to use each tool, with practical examples
- **🌟 Awesome AZD Links**: Direct links to community template gallery and resources for contributing:
  - [Awesome AZD Gallery](https://azure.github.io/awesome-azd/) - More than 200 templates wey you fit deploy sharp-sharp
  - [Submit a Template](https://github.com/Azure/awesome-azd/issues) - Community contribution
- **🎯 Quick Start Guide**: Simplified section wey show how to get started in 3 steps (Install → Login → Deploy)
- **📊 Navigation Table Based on Experience**: Clear guide on where to start, based on developer experience

#### Changed
- **README Structure**: We don arrange am so information dey show bit by bit — important information first
- **Introduction Section**: We rewrite am to explain "The Magic of `azd up`" for complete beginners
- **Duplicate Content Removed**: We remove the duplicate troubleshooting section
- **Troubleshooting Commands**: Fixed `azd logs` reference so e go use valid `azd monitor --logs`

#### Fixed
- **🔐 Authentication Commands**: We don add `azd auth login` and `azd auth logout` to cheat-sheet.md
- **Invalid Command References**: We remove the remaining `azd logs` from the README troubleshooting section

#### Notes
- **Scope**: We apply the changes to the main README.md and resources/cheat-sheet.md
- **Target Audience**: We design these improvements especially for developers wey just dey start with AZD

---

### [v3.10.0] - 2026-02-05

#### Update Wey Make Azure Developer CLI Commands Correct
**This version corrects AZD commands wey no dey exist throughout the documentation, so all code examples use valid Azure Developer CLI syntax.**

#### Fixed
- **🔧 AZD Commands Wey No Dey Exist Don Comot**: We carefully check and correct invalid commands:
  - `azd logs` (no dey exist) → replace am with `azd monitor --logs` or Azure CLI alternatives
  - `azd service` subcommands (no dey exist) → replace dem with `azd show` and Azure CLI
  - `azd infra import/export/validate` (no dey exist) → remove dem or replace dem with valid alternatives
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` flags (no dey exist) → remove dem
  - `azd provision --what-if/--rollback` flags (no dey exist) → update am to use `--preview`
  - `azd config validate` (no dey exist) → replace am with `azd config list`
  - `azd info`, `azd history`, `azd metrics` (no dey exist) → remove am

- **📚 Files Wey We Update with Command Corrections**:
  - `resources/cheat-sheet.md`: We overhaul the command reference
  - `docs/deployment/deployment-guide.md`: We fix rollback and deployment strategies
  - `docs/troubleshooting/debugging.md`: We correct log analysis sections
  - `docs/troubleshooting/common-issues.md`: We update troubleshooting commands
  - `docs/troubleshooting/ai-troubleshooting.md`: We fix the AZD debugging section
  - `docs/getting-started/azd-basics.md`: We correct monitoring commands
  - `docs/getting-started/first-project.md`: We update monitoring and debugging examples
  - `docs/getting-started/installation.md`: We fix help and version examples
  - `docs/pre-deployment/application-insights.md`: We correct commands for viewing logs
  - `docs/pre-deployment/coordination-patterns.md`: We fix agent debugging commands

- **📝 Version Reference Updated**: 
  - `docs/getting-started/installation.md`: We change hardcoded `1.5.0` version to general `1.x.x` with link to releases

#### Changed
- **Rollback Strategies**: We update the documentation to use Git-based rollback (AZD no get native rollback)
- **Log Viewing**: We replace `azd logs` references with `azd monitor --logs`, `azd monitor --live`, and Azure CLI commands
- **Performance Section**: We remove parallel wey no dey exist/deployment flags for incremental changes, and provide valid alternatives

#### Technical Details
- **Valid AZD Commands**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Valid azd monitor Flags**: `--live`, `--logs`, `--overview`
- **Features Wey We Remove**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Notes
- **Verification**: We check say the commands match Azure Developer CLI v1.23.x

---

### [v3.9.0] - 2026-02-05

#### Workshop Completion and Documentation Quality Update
**This version complete the interactive workshop modules, fix all broken documentation links, and improve the overall content quality for AI developers wey dey use Microsoft AZD.**

#### Added
- **📝 CONTRIBUTING.md**: New contribution guidelines document wey include:
  - Clear instructions on how to report issues and suggest changes
  - Documentation standards for new content
  - Guidelines for code examples and commit message conventions
  - Information on community involvement

#### Completed
- **🎯 Workshop Module 7 (Wrap-up)**: We complete the wrap-up module with:
  - Detailed summary of wetin the workshop achieve
  - Section on key concepts wey learners don master, including AZD, templates, and Microsoft Foundry
  - Recommendations on how to continue the learning journey
  - Workshop challenge exercises with difficulty ratings
  - Community feedback and support links

- **📚 Workshop Module 3 (Deconstruct)**: We update the learning objectives to include:
  - Guidance on how to activate GitHub Copilot with MCP servers
  - Understanding the folder structure of AZD templates
  - Infrastructure-as-code (Bicep) organization patterns
  - Hands-on lab instructions

- **🔧 Workshop Module 6 (Teardown)**: We complete am with:
  - Objectives for cleaning up resources and managing costs
  - `azd down` usage for safely deprovisioning infrastructure
  - Guidance on recovering soft-deleted cognitive services
  - Extra exploration prompts for GitHub Copilot and Azure Portal

#### Fixed
- **🔗 Broken Links Fixed**: We fix more than 15 broken internal documentation links:
  - `docs/ai-foundry/ai-model-deployment.md`: We fix paths to microsoft-foundry-integration.md
  - `docs/troubleshooting/ai-troubleshooting.md`: We correct paths to ai-model-deployment.md and production-ai-practices.md
  - `docs/getting-started/first-project.md`: We replace cicd-integration.md wey no dey exist with deployment-guide.md
  - `examples/retail-scenario.md`: We fix paths to the FAQ and troubleshooting guides
  - `examples/container-app/microservices/README.md`: We correct paths to the course home and deployment guide
  - `resources/faq.md` and `resources/glossary.md`: We update references to AI chapters
  - `course-outline.md`: We fix references to instructor guide and AI workshop lab

- **📅 Workshop Status Banner**: We change am from "Under Construction" to active workshop status with February 2026 date

- **🔗 Workshop Navigation**: We fix broken navigation links in workshop README.md wey dey point to lab-1-azd-basics folder wey no dey exist

#### Changed
- **Workshop Presentation**: We remove the "under construction" warning; the workshop don complete and e ready to use
- **Navigation Consistency**: We make sure say all workshop modules get correct links to one another
- **Learning Path References**: We update chapter cross-references to use the correct microsoft-foundry paths

#### Validated
- ✅ All English markdown files get valid internal links
- ✅ Workshop modules 0-7 don complete, with learning objectives
- ✅ Navigation between chapters and modules dey work correctly
- ✅ The content suit AI developers wey dey use Microsoft AZD
- ✅ We maintain beginner-friendly language and structure throughout
- ✅ CONTRIBUTING.md give clear guidance to community contributors

#### Technical Implementation
- **Link Validation**: Automated PowerShell script check all internal .md links
- **Content Audit**: Manual review of workshop completeness and whether e suit beginners
- **Navigation System**: We use consistent navigation patterns for chapters and modules

#### Notes
- **Scope**: We apply the changes to English documentation only
- **Translations**: We no update translation folders for this version (automated translation go sync later)
- **Workshop Duration**: The complete workshop now provide 3-4 hours of hands-on learning

---

### [v3.8.0] - 2025-11-19

#### Advanced Documentation: Monitoring, Security, and Multi-Agent Patterns
**This version add complete A-grade lessons on Application Insights integration, authentication patterns, and multi-agent coordination for production deployments.**

#### Added
- **📊 Application Insights Integration Lesson**: in `docs/pre-deployment/application-insights.md`:
  - deployment wey focus on AZD, with automatic provisioning
  - Complete Bicep templates for Application Insights + Log Analytics
  - Working Python applications with custom telemetry (More than 1,200 lines)
  - AI/LLM monitoring patterns (Microsoft Foundry Models token/cost tracking)
  - 6 Mermaid diagrams (architecture, distributed tracing, telemetry flow)
  - 3 hands-on exercises (alerts, dashboards, AI monitoring)
  - Kusto query examples and strategies for reducing costs
  - Live metrics streaming and real-time debugging
  - 40-50 minutes of learning, with patterns wey ready for production

- **🔐 Lesson on Authentication and Security Patterns**: in `docs/getting-started/authsecurity.md`:
  - 3 authentication patterns (connection strings, Key Vault, managed identity)
  - Complete Bicep infrastructure templates for secure deployments
  - Node.js application code with Azure SDK integration
  - 3 complete exercises (enable managed identity, user-assigned identity, Key Vault rotation)
  - Security best practices and RBAC configurations
  - Troubleshooting guide and cost analysis
  - Passwordless authentication patterns wey ready for production

- **🤖 Lesson on Multi-Agent Coordination Patterns**: in `docs/pre-deployment/coordination-patterns.md`:
  - 5 coordination patterns (sequential, parallel, hierarchical, event-driven, consensus)
  - Complete implementation of orchestrator service (Python/Flask, more than 1,500 lines)
  - 3 specialized agent implementations (Research, Writer, Editor)
  - Service Bus integration for message queuing
  - Cosmos DB state management for distributed systems
  - 6 Mermaid diagrams wey show agent interactions
  - 3 advanced exercises (timeout handling, retry logic, circuit breaker)
  - Cost breakdown ($240-565/month) with strategies for optimization
  - Application Insights integration for monitoring

#### Enhanced
- **Pre-deployment Chapter**: Now e include complete monitoring and coordination patterns
- **Getting Started Chapter**: We don improve am with professional authentication patterns
- **Production Readiness**: Complete coverage from security reach observability
- **Course Outline**: We update am to refer to the new lessons in Chapters 3 and 6

#### Changed
- **Learning Progression**: Better integration of security and monitoring throughout the course
- **Documentation Quality**: Consistent A-grade standards (95-97%) across the new lessons
- **Production Patterns**: Complete end-to-end coverage for enterprise deployments

#### Improved
- **Developer Experience**: Clear path from development to production monitoring
- **Security Standards**: Professional patterns for authentication and secrets management
- **Observability**: Complete Application Insights integration with AZD
- **AI Workloads**: Specialized monitoring for Microsoft Foundry Models and multi-agent systems

#### Validated
- ✅ All lessons get complete working code (no be snippets)
- ✅ Mermaid diagrams for visual learning (19 altogether across 3 lessons)
- ✅ Hands-on exercises with verification steps (9 altogether)
- ✅ Production-ready Bicep templates wey you fit deploy through `azd up`
- ✅ Cost analysis and strategies for optimization
- ✅ Troubleshooting guides and best practices
- ✅ Knowledge checkpoints with verification commands

#### Documentation Grading Results
- **docs/pre-deployment/application-insights.md**: - Complete monitoring guide
- **docs/getting-started/authsecurity.md**: - Professional security patterns
- **docs/pre-deployment/coordination-patterns.md**: - Advanced multi-agent architectures
- **Overall New Content**: - Standards wey dey consistent and high-quality

#### Technical Implementation
- **Application Insights**: Log Analytics + custom telemetry + distributed tracing
- **Authentication**: Managed Identity + Key Vault + RBAC patterns
- **Multi-Agent**: Service Bus + Cosmos DB + Container Apps + orchestration
- **Monitoring**: Live metrics + Kusto queries + alerts + dashboards
- **Cost Management**: Sampling strategies, retention policies, budget controls

### [v3.7.0] - 2025-11-19

#### Better Documentation Quality and New Microsoft Foundry Models Example
**This version don improve documentation quality across the repository and add complete Microsoft Foundry Models deployment example wey get gpt-4.1 chat interface.**

#### Wey Dem Add
- **🤖 Microsoft Foundry Models Chat Example**: Complete gpt-4.1 deployment wey get working implementation inside `examples/azure-openai-chat/`:
  - Complete Microsoft Foundry Models infrastructure (gpt-4.1 model deployment)
  - Python command-line chat interface wey get conversation history
  - Key Vault integration to store API key safely
  - Token usage tracking and cost estimation
  - Rate limiting and error handling
  - Complete README wey get deployment guide of 35-45 minutes
  - 11 files wey ready for production (Bicep templates, Python app, configuration)
- **📚 Practice Exercises for Documentation**: Dem add practical exercises to configuration guide:
  - Exercise 1: Configuration for multiple environments (15 minutes)
  - Exercise 2: Secret management practice (10 minutes)
  - Clear success criteria and steps to verify
- **✅ Deployment Verification**: Dem add verification section to deployment guide:
  - How to do health checks
  - Success criteria checklist
  - Expected outputs for all deployment commands
  - Quick troubleshooting reference

#### Enhanced
- **examples/README.md**: Dem update am make e reach A-grade quality (93%):
  - Dem add azure-openai-chat to all relevant sections
  - Dem update local example count from 3 to 4
  - Dem add am to AI Application Examples table
  - Dem put am inside Quick Start for Intermediate Users
  - Dem add am to Microsoft Foundry Templates section
  - Dem update Comparison Matrix and technology finding sections
- **Documentation Quality**: Dem improve am from B+ (87%) → A- (92%) across docs folder:
  - Dem add expected outputs to important command examples
  - Dem include steps to verify configuration changes
  - Dem improve hands-on learning with practical exercises

#### Wey Change
- **Learning Progression**: Better integration of AI examples for intermediate learners
- **Documentation Structure**: More practical exercises wey get clear outcomes
- **Verification Process**: Dem add clear success criteria to important workflows

#### Wey Dem Improve
- **Developer Experience**: Microsoft Foundry Models deployment don dey take 35-45 minutes now (compare am with 60-90 for complex alternatives)
- **Cost Transparency**: Clear cost estimates ($50-200/month) for Microsoft Foundry Models example
- **Learning Path**: AI developers get clear starting point with azure-openai-chat
- **Documentation Standards**: Expected outputs and verification steps dey consistent

#### Wey Dem Validate
- ✅ Microsoft Foundry Models example dey work fully with `azd up`
- ✅ All 11 implementation files get correct syntax
- ✅ README instructions match the real deployment experience
- ✅ Dem update documentation links across 8+ locations
- ✅ Examples index show the correct number of local examples, 4
- ✅ No duplicate external links dey inside tables
- ✅ All navigation references dey correct

#### Technical Implementation
- **Microsoft Foundry Models Architecture**: gpt-4.1 + Key Vault + Container Apps pattern
- **Security**: Managed Identity ready, secrets dey inside Key Vault
- **Monitoring**: Application Insights integration
- **Cost Management**: Token tracking and usage optimization
- **Deployment**: Single `azd up` command to set everything up

### [v3.6.0] - 2025-11-19

#### Big Update: Container App Deployment Examples
**This version bring complete, production-ready container application deployment examples wey use Azure Developer CLI (AZD), plus complete documentation and integration with the learning path.**

#### Wey Dem Add
- **🚀 Container App Examples**: New local examples inside `examples/container-app/`:
  - [Master Guide](examples/container-app/README.md): Complete overview of containerized deployments, quick start, production, and advanced patterns
  - [Simple Flask API](../../examples/container-app/simple-flask-api): REST API wey beginner fit use, with scale-to-zero, health probes, monitoring, and troubleshooting
  - [Microservices Architecture](../../examples/container-app/microservices): Deployment for multiple services wey ready for production (API Gateway, Product, Order, User, Notification), async messaging, Service Bus, Cosmos DB, Azure SQL, distributed tracing, blue-green/canary deployment
- **Best Practices**: Security, monitoring, cost optimization, and CI/CD guidance for containerized workloads
- **Code Samples**: Complete `azure.yaml`, Bicep templates, and service implementations for multiple languages (Python, Node.js, C#, Go)
- **Testing & Troubleshooting**: End-to-end test scenarios, monitoring commands, troubleshooting guidance

#### Wey Change
- **README.md**: Dem update am to feature and link new container app examples under "Local Examples - Container Applications"
- **examples/README.md**: Dem update am to highlight container app examples, add entries to comparison matrix, and update technology/architecture references
- **Course Outline & Study Guide**: Dem update am to refer to new container app examples and deployment patterns for relevant chapters

#### Wey Dem Validate
- ✅ All new examples fit deploy with `azd up` and follow best practices
- ✅ Dem update documentation cross-links and navigation
- ✅ Examples cover scenarios from beginner to advanced, including production microservices

#### Notes
- **Scope**: English documentation and examples only
- **Next Steps**: Add more advanced container patterns and CI/CD automation for future releases

### [v3.5.0] - 2025-11-19

#### Product Rebranding: Microsoft Foundry
**This version change the product name from "Microsoft Foundry" to "Microsoft Foundry" across all English documentation, to match Microsoft's official rebranding.**

#### Wey Change
- **🔄 Product Name Update**: Complete rebranding from "Microsoft Foundry" to "Microsoft Foundry"
  - Dem update all references across English documentation inside `docs/` folder
  - Folder name change: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - File name change: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Total: Dem update 23 content references across 7 documentation files

- **📁 Folder Structure Changes**:
  - `docs/ai-foundry/` change am to `docs/microsoft-foundry/`
  - Dem update all cross-references to match the new folder structure
  - Dem validate navigation links across all documentation

- **📄 File Renames**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Dem update all internal links to point to the new filename

#### Updated Files
- **Chapter Documentation** (7 files):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 3 navigation link updates
  - `docs/microsoft-foundry/ai-workshop-lab.md` - Dem update 4 product name references
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - E don dey use Microsoft Foundry already (from previous updates)
  - `docs/microsoft-foundry/production-ai-practices.md` - Dem update 3 references (overview, community feedback, documentation)
  - `docs/getting-started/azd-basics.md` - Dem update 4 cross-reference links
  - `docs/getting-started/first-project.md` - Dem update 2 chapter navigation links
  - `docs/getting-started/installation.md` - Dem update 2 links to the next chapter
  - `docs/troubleshooting/ai-troubleshooting.md` - Dem update 3 references (navigation, Discord community)
  - `docs/troubleshooting/common-issues.md` - Dem update 1 navigation link
  - `docs/troubleshooting/debugging.md` - Dem update 1 navigation link

- **Course Structure Files** (2 files):
  - `README.md` - Dem update 17 references (course overview, chapter titles, templates section, community insights)
  - `course-outline.md` - Dem update 14 references (overview, learning objectives, chapter resources)

#### Wey Dem Validate
- ✅ No "ai-foundry" folder path references remain for English docs
- ✅ No "Microsoft Foundry" product name references remain for English docs
- ✅ All navigation links dey work with the new folder structure
- ✅ Dem change file and folder names successfully
- ✅ Dem validate cross-references between chapters

#### Notes
- **Scope**: Dem apply changes to English documentation inside `docs/` folder only
- **Translations**: Translation folders (`translations/`) no be part of this version update
- **Workshop**: Workshop materials (`workshop/`) no be part of this version update
- **Examples**: Example files fit still get the old naming (dem go address am for future update)
- **External Links**: External URLs and GitHub repository references remain unchanged

#### Migration Guide for Contributors
If your local branches or documentation refer to the old structure:
1. Update folder references: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Update file references: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Change product name: "Microsoft Foundry" → "Microsoft Foundry"
4. Check say all internal documentation links still dey work

---

### [v3.4.0] - 2025-10-24

#### Infrastructure Preview and Validation Enhancements
**This version add complete support for the new Azure Developer CLI preview feature and improve workshop user experience.**

#### Wey Dem Add
- **🧪 azd provision --preview Feature Documentation**: Complete coverage of the new infrastructure preview capability
  - Command reference and usage examples for cheat sheet
  - Detailed integration inside provisioning guide, with use cases and benefits
  - Integration of pre-flight checks for safer deployment validation
  - Updates to getting started guide with safety-first deployment practices
- **🚧 Workshop Status Banner**: Professional HTML banner wey show say dem still dey develop the workshop
  - Gradient design with construction indicators wey communicate clearly with users
  - Last updated timestamp to show when dem update am
  - Mobile-responsive design for all device types

#### Wey Dem Improve
- **Infrastructure Safety**: Dem integrate preview functionality throughout deployment documentation
- **Pre-deployment Validation**: Automated scripts don include infrastructure preview testing now
- **Developer Workflow**: Dem update command sequences to include preview as best practice
- **Workshop Experience**: Dem set clear expectations about the content development status for users

#### Wey Change
- **Deployment Best Practices**: Dem now recommend preview-first workflow as the main approach
- **Documentation Flow**: Infrastructure validation don move earlier for the learning process
- **Workshop Presentation**: Professional status communication with clear development timeline

#### Wey Dem Improve
- **Safety-First Approach**: Now dem fit validate infrastructure changes before deployment
- **Team Collaboration**: Dem fit share preview results for review and approval
- **Cost Awareness**: Better understanding of resource costs before provisioning
- **Risk Mitigation**: Fewer deployment failures through early validation

#### Technical Implementation
- **Multi-document Integration**: Dem document preview feature across 4 important files
- **Command Patterns**: Consistent syntax and examples across all documentation
- **Best Practice Integration**: Preview dey inside validation workflows and scripts
- **Visual Indicators**: Clear NEW feature labels make am easy to find

#### Workshop Infrastructure
- **Status Communication**: Professional HTML banner with gradient styling
- **User Experience**: Clear development status dey prevent confusion
- **Professional Presentation**: E dey maintain repository credibility while setting expectations
- **Timeline Transparency**: October 2025 last updated timestamp for accountability

### [v3.3.0] - 2025-09-24

#### Better Workshop Materials and Interactive Learning Experience
**This version add complete workshop materials with browser-based interactive guides and structured learning paths.**

#### Wey Dem Add
- **🎥 Interactive Workshop Guide**: Browser-based workshop experience with MkDocs preview capability
- **📝 Structured Workshop Instructions**: 7-step guided learning path from discovery to customization
  - 0-Introduction: Workshop overview and setup
  - 1-Select-AI-Template: How to find and select template
  - 2-Validate-AI-Template: Deployment and validation procedures
  - 3-Deconstruct-AI-Template: Understanding template architecture
  - 4-Configure-AI-Template: Configuration and customization
  - 5-Customize-AI-Template: Advanced changes and iterations
  - 6-Teardown-Infrastructure: Cleanup and resource management
  - 7-Wrap-up: Summary and next steps
- **🛠️ Workshop Tooling**: MkDocs configuration with Material theme to improve learning experience
- **🎯 Hands-On Learning Path**: 3-step methodology (Discovery → Deployment → Customization)
- **📱 GitHub Codespaces Integration**: Easy development environment setup

#### Wey Dem Improve
- **AI Workshop Lab**: Dem add complete structured learning experience wey go take 2-3 hours
- **Workshop Documentation**: Professional presentation with navigation and visual aids
- **Learning Progression**: Clear step-by-step guidance from template selection to production deployment
- **Developer Experience**: Integrated tools for smoother development workflows

#### Wey Dem Improve
- **Accessibility**: Browser-based interface with search, copy functionality, and theme toggle
- **Self-Paced Learning**: Flexible workshop structure wey fit different learning speeds
- **Practical Application**: Real-world AI template deployment scenarios
- **Community Integration**: Discord integration for workshop support and collaboration

#### Workshop Features
- **Built-in Search**: Quick keyword and lesson discovery
- **Copy Code Blocks**: E fit copy all code examples when you hover on top dem
- **Theme Toggle**: Dark/mode and light mode support for different preferences
- **Visual Assets**: Screenshots and diagrams wey go make am easier to understand
- **Help Integration**: Direct access to Discord to get support from di community

### [v3.2.0] - 2025-09-17

#### Big Change to Navigation and Chapter-Based Learning System
**Dis version bring complete learning structure wey dey based on chapters, plus better navigation for di whole repository.**

#### Wetin Dem Add
- **📚 Chapter-Based Learning System**: Dem arrange di whole course into 8 learning chapters wey dey progress step by step
  - Chapter 1: Foundation & Quick Start (⭐ - 30-45 minutes)
  - Chapter 2: AI-First Development (⭐⭐ - 1-2 hours)
  - Chapter 3: Configuration & Authentication (⭐⭐ - 45-60 minutes)
  - Chapter 4: Infrastructure as Code & Deployment (⭐⭐⭐ - 1-1.5 hours)
  - Chapter 5: Multi-Agent AI Solutions (⭐⭐⭐⭐ - 2-3 hours)
  - Chapter 6: Pre-Deployment Validation & Planning (⭐⭐ - 1 hour)
  - Chapter 7: Troubleshooting & Debugging (⭐⭐ - 1-1.5 hours)
  - Chapter 8: Production & Enterprise Patterns (⭐⭐⭐⭐ - 2-3 hours)
- **📚 Complete Navigation System**: Navigation headers and footers dey consistent across all documentation
- **🎯 Progress Tracking**: Checklist to track course completion and system to confirm wetin you learn
- **🗺Learning Path Guidance**: Clear starting points for different experience levels and goals
- **🔗 Cross-Reference Navigation**: Links to related chapters and prerequisites dey clear

#### Wetin Dem Improve
- **README Structure**: Dem turn am into structured learning platform wey organize content by chapters
- **Documentation Navigation**: Every page now get chapter context and guidance on how to progress
- **Template Organization**: Examples and templates dey connected to di correct learning chapters
- **Resource Integration**: Cheat sheets, FAQs, and study guides dey connected to relevant chapters
- **Workshop Integration**: Hands-on labs dey connected to learning objectives for different chapters

#### Wetin Change
- **Learning Progression**: Dem move from documentation wey dey follow one straight line to flexible learning based on chapters
- **Configuration Placement**: Dem move configuration guide to Chapter 3 so learning flow go better
- **AI Content Integration**: Better integration of AI-specific content throughout di learning journey
- **Production Content**: Dem gather advanced patterns for Chapter 8 for enterprise learners

#### Wetin Better
- **User Experience**: Clear navigation breadcrumbs and signs wey show chapter progress
- **Accessibility**: Navigation patterns dey consistent, so e go easier to go through di course
- **Professional Presentation**: University-style course structure wey fit academic and corporate training
- **Learning Efficiency**: Better organization reduce di time wey e take to find relevant content

#### Technical Implementation
- **Navigation Headers**: Dem make chapter navigation consistent across 40+ documentation files
- **Footer Navigation**: Consistent guidance on how to progress and signs wey show chapter completion
- **Cross-Linking**: Complete internal linking system wey connect related concepts
- **Chapter Mapping**: Templates and examples dey clearly connected to learning objectives

#### Better Study Guide
- **📚 Complete Learning Objectives**: Dem restructure study guide to match di 8-chapter system
- **🎯 Assessment Based on Chapters**: Every chapter get specific learning objectives and practical exercises
- **📋 Progress Tracking**: Weekly learning schedule wey get measurable results and completion checklists
- **❓ Assessment Questions**: Questions to check wetin person know for every chapter, with professional outcomes
- **🛠Practical Exercises**: Hands-on activities wey use real deployment situations and troubleshooting
- **📊 Skill Progression**: Clear progress from basic concepts to enterprise patterns, with career development as focus
- **🎓 Certification Framework**: Professional development outcomes and system to recognize community contributions
- **⏱Timeline Management**: Structured 10-week learning plan wey get milestone checks

### [v3.1.0] - 2025-09-17

#### Better Multi-Agent AI Solutions
**Dis version improve di multi-agent retail solution with better agent names and documentation.**

#### Wetin Change
- **Multi-Agent Terminology**: Dem replace "Cora agent" with "Customer agent" throughout di retail multi-agent solution to make am easier to understand
- **Agent Architecture**: Dem update all documentation, ARM templates, and code examples to use di consistent name "Customer agent"
- **Configuration Examples**: Dem update agent configuration patterns with modern naming conventions
- **Documentation Consistency**: Dem make sure say all references use professional, descriptive agent names

#### Wetin Dem Improve
- **ARM Template Package**: Dem update retail-multiagent-arm-template with Customer agent references
- **Architecture Diagrams**: Dem update Mermaid diagrams with di new agent names
- **Code Examples**: Python classes and implementation examples now use CustomerAgent naming
- **Environment Variables**: Dem update all deployment scripts to use CUSTOMER_AGENT_NAME conventions

#### Wetin Better
- **Developer Experience**: Documentation explain agent roles and responsibilities more clearly
- **Production Readiness**: Better match with enterprise naming conventions
- **Learning Materials**: Agent names dey easier to understand for learning
- **Template Usability**: E don easier to understand agent functions and deployment patterns

#### Technical Details
- Dem update Mermaid architecture diagrams with CustomerAgent references
- Dem replace CoraAgent class names with CustomerAgent for Python examples
- Dem change ARM template JSON configurations to use "customer" agent type
- Dem update environment variables from CORA_AGENT_* go CUSTOMER_AGENT_* patterns
- Dem update all deployment commands and container configurations

### [v3.0.0] - 2025-09-12

#### Big Changes - Focus on AI Developers and Microsoft Foundry Integration
**Dis version turn di repository into complete AI-focused learning resource wey integrate with Microsoft Foundry.**

#### Wetin Dem Add
- **🤖 AI-First Learning Path**: Complete restructure wey put AI developers and engineers first
- **Microsoft Foundry Integration Guide**: Complete documentation on how to connect AZD with Microsoft Foundry services
- **AI Model Deployment Patterns**: Detailed guide about model selection, configuration, and production deployment strategies
- **AI Workshop Lab**: 2-3 hour hands-on workshop on how to change AI applications into solutions wey AZD fit deploy
- **AI Best Practices for Production**: Enterprise-ready patterns to scale, monitor, and secure AI workloads
- **AI-Specific Troubleshooting Guide**: Complete troubleshooting for Microsoft Foundry Models, Cognitive Services, and AI deployment problems
- **AI Template Gallery**: Selected collection of Microsoft Foundry templates with complexity ratings
- **Workshop Materials**: Complete workshop structure with hands-on labs and reference materials

#### Wetin Dem Improve
- **README Structure**: E focus on AI developers and use 45% community interest data from Microsoft Foundry Discord
- **Learning Paths**: Dedicated journey for AI developers, alongside traditional paths for students and DevOps engineers
- **Template Recommendations**: Selected AI templates, including azure-search-openai-demo, contoso-chat, and openai-chat-app-quickstart
- **Community Integration**: Better Discord community support with AI-specific channels and discussions

#### Focus on Security & Production
- **Managed Identity Patterns**: AI-specific authentication and security configurations
- **Cost Optimization**: Token usage tracking and budget controls for AI workloads
- **Multi-Region Deployment**: Strategies for deploying AI applications around di world
- **Performance Monitoring**: AI-specific metrics and Application Insights integration

#### Documentation Quality
- **Course Structure Wey Dey Follow One Line**: Logical progress from beginner to advanced AI deployment patterns
- **Validated URLs**: Dem verify all external repository links and confirm say dem dey work
- **Complete Reference**: Dem validate all internal documentation links and confirm say dem dey work
- **Ready for Production**: Enterprise deployment patterns with real-world examples

### [v2.0.0] - 2025-09-09

#### Big Changes - Repository Restructure and Professional Upgrade
**Dis version bring major changes to di repository structure and how dem present di content.**

#### Wetin Dem Add
- **Structured Learning Framework**: All documentation pages now get Introduction, Learning Goals, and Learning Outcomes sections
- **Navigation System**: Dem add Previous/and Next lesson links throughout all documentation to guide learning progress
- **Study Guide**: Complete study-guide.md with learning objectives, practice exercises, and assessment materials
- **Professional Presentation**: Dem remove all emoji icons to improve accessibility and professional appearance
- **Better Content Structure**: Dem improve how dem organize learning materials and how dem flow

#### Wetin Change
- **Documentation Format**: Dem make all documentation follow one consistent learning-focused structure
- **Navigation Flow**: Dem add logical progress through all learning materials
- **Content Presentation**: Dem remove decorative things and use clear, professional formatting instead
- **Link Structure**: Dem update all internal links to support di new navigation system

#### Wetin Dem Improve
- **Accessibility**: Dem remove dependence on emoji so screen readers fit work better
- **Professional Appearance**: Clean, academic-style presentation wey fit enterprise learning
- **Learning Experience**: Structured approach with clear objectives and outcomes for every lesson
- **Content Organization**: Better logical flow and connection between related topics

### [v1.0.0] - 2025-09-09

#### First Release - Complete AZD Learning Repository

#### Wetin Dem Add
- **Main Documentation Structure**
  - Complete series of guides to help people get started
  - Complete documentation for deployment and provisioning
  - Detailed troubleshooting resources and debugging guides
  - Tools and procedures to validate things before deployment

- **Getting Started Module**
  - AZD Basics: Main concepts and terminology
  - Installation Guide: Setup instructions for different platforms
  - Configuration Guide: Environment setup and authentication
  - First Project Tutorial: Hands-on learning step by step

- **Deployment and Provisioning Module**
  - Deployment Guide: Complete workflow documentation
  - Provisioning Guide: Infrastructure as Code with Bicep
  - Best practices for production deployments
  - Patterns for architecture with multiple services

- **Pre-deployment Validation Module**
  - Capacity Planning: Check whether Azure resources dey available
  - SKU Selection: Complete guidance on service tiers
  - Pre-flight Checks: Automated validation scripts (PowerShell and Bash)
  - Tools to estimate cost and plan budget

- **Troubleshooting Module**
  - Common Issues: Problems wey people dey encounter often and their solutions
  - Debugging Guide: Methods to troubleshoot problems systematically
  - Advanced diagnostic techniques and tools
  - Performance monitoring and optimization

- **Resources and References**
  - Command Cheat Sheet: Quick reference for important commands
  - Glossary: Complete definitions for terminology and acronyms
  - FAQ: Detailed answers to common questions
  - Links to external resources and community connections

- **Examples and Templates**
  - Simple Web Application example
  - Static Website deployment template
  - Container Application configuration
  - Patterns to integrate databases
  - Examples of microservices architecture
  - Serverless function implementations

#### Features
- **Support for Multiple Platforms**: Installation and configuration guides for Windows, macOS, and Linux
- **Different Skill Levels**: Content wey dem design for students and professional developers
- **Focus on Practical Learning**: Hands-on examples and real-world situations
- **Complete Coverage**: From basic concepts to advanced enterprise patterns
- **Security-First Approach**: Security best practices wey dem include throughout
- **Cost Optimization**: Guidance on affordable deployments and resource management

#### Documentation Quality
- **Detailed Code Examples**: Practical code samples wey dem test
- **Instructions Step by Step**: Clear guidance wey person fit use to take action
- **Complete Error Handling**: Troubleshooting for common problems
- **Best Practices Integration**: Industry standards and recommendations
- **Version Compatibility**: Dem update am to work with di latest Azure services and azd features

## Future Improvements Wey Dem Plan

### Version 3.1.0 (Dem Plan Am)
#### AI Platform Expansion
- **Support for Multiple Models**: Integration patterns for Hugging Face, Azure Machine Learning, and custom models
- **AI Agent Frameworks**: Templates for LangChain, Semantic Kernel, and AutoGen deployments
- **Advanced RAG Patterns**: Vector database options wey go pass Azure AI Search (Pinecone, Weaviate, and others)
- **AI Observability**: Better monitoring for model performance, token usage, and response quality

#### Developer Experience
- **VS Code Extension**: Integrated AZD + Microsoft Foundry development experience
- **GitHub Copilot Integration**: AI-assisted AZD template generation
- **Interactive Tutorials**: Hands-on coding exercises with automatic checks for AI situations
- **Video Content**: Extra video tutorials for people wey learn better by seeing, with focus on AI deployments

### Version 4.0.0 (Dem Plan Am)
#### Enterprise AI Patterns
- **Governance Framework**: AI model governance, compliance, and audit trails
- **AI for Multiple Tenants**: Patterns to serve different customers with separate AI services
- **Edge AI Deployment**: Integration with Azure IoT Edge and container instances
- **Hybrid Cloud AI**: Multi-cloud and hybrid deployment patterns for AI workloads

#### Advanced Features
- **AI Pipeline Automation**: MLOps integration with Azure Machine Learning pipelines
- **Advanced Security**: Zero-trust patterns, private endpoints, and advanced threat protection
- **Performance Optimization**: Advanced tuning and scaling strategies for high-throughput AI applications
- **Global Distribution**: Content delivery and edge caching patterns for AI applications

### Version 3.0.0 (Dem Plan Am) - Current Release don replace am
#### Additions Wey Dem Propose - Dem Don Implement Am for v3.0.0
- ✅ **Content Wey Focus on AI**: Complete Microsoft Foundry integration (Don Complete)
- ✅ **Interactive Tutorials**: Hands-on AI workshop lab (Don Complete)
- ✅ **Advanced Security Module**: AI-specific security patterns (Don Complete)
- ✅ **Make performance better**: Strategies to tune AI workload (Don complete)

### Version 2.1.0 (Dem plan am) - Dem don partly implement am for v3.0.0
#### Small improvements - Dem don complete some for dis release
- ✅ **More examples**: AI-focused deployment scenarios (Don complete)
- ✅ **More FAQ**: Questions and troubleshooting wey concern AI (Don complete)
- **Tool integration**: Better guides for IDE and editor integration
- ✅ **More monitoring**: Patterns for monitoring and alerting wey concern AI (Don complete)

#### Still dey planned for future release
- **Documentation wey work well for mobile**: Responsive design for mobile learning
- **Offline access**: Documentation packages wey you fit download
- **Better IDE integration**: VS Code extension for AZD + AI workflows
- **Community dashboard**: Community metrics wey dey update as e dey happen and contribution tracking

## Contribute to the Changelog

### Report changes
When you contribute to dis repository, abeg make sure say changelog entries get:

1. **Version number**: Follow semantic versioning (major.minor.patch)
2. **Date**: Release or update date for YYYY-MM-DD format
3. **Category**: Added, Changed, Deprecated, Removed, Fixed, Security
4. **Clear description**: Short description of wetin change
5. **Impact assessment**: How changes dey affect people wey don dey use am

### Change categories

#### Added
- New features, documentation sections, or abilities
- New examples, templates, or learning resources
- Extra tools, scripts, or utilities

#### Changed
- Changes to how existing features or documentation dey work
- Updates to make things clearer or more correct
- Rearrangement of content or organization

#### Deprecated
- Features or methods wey dem dey phase out
- Documentation sections wey dem plan to remove
- Methods wey get better alternatives

#### Removed
- Features, documentation, or examples wey no relevant again
- Information wey don old or methods wey dem don deprecate
- Content wey dey repeat or wey dem don combine

#### Fixed
- Corrections to mistakes for documentation or code
- Fix reported issues or problems
- Improvements to correctness or how things dey work

#### Security
- Improvements or fixes wey concern security
- Updates to security best practices
- Fix security vulnerabilities

### Guidelines for semantic versioning

#### Major version (X.0.0)
- Breaking changes wey need user to do something
- Big rearrangement of content or organization
- Changes wey change the basic method or approach

#### Minor version (X.Y.0)
- New features or extra content
- Improvements wey still dey work with older versions
- Extra examples, tools, or resources

#### Patch version (X.Y.Z)
- Bug fixes and corrections
- Small improvements to content wey dey already
- Clarifications and small improvements

## Community feedback and suggestions

We dey encourage community feedback well-well to improve dis learning resource:

### How to give feedback
- **GitHub Issues**: Report problems or suggest improvements (You fit report issues wey concern AI)
- **Discord discussions**: Share ideas and join discussion with the Microsoft Foundry community
- **Pull requests**: Contribute direct improvements to content, especially AI templates and guides
- **Microsoft Foundry Discord**: Join #Azure channel for AZD + AI discussions
- **Community forums**: Join wider discussions among Azure developers

### Feedback categories
- **Accuracy of AI content**: Corrections to information about AI service integration and deployment
- **Learning experience**: Suggestions to improve how AI developers dey learn
- **AI content wey dey miss**: Requests for more AI templates, patterns, or examples
- **Accessibility**: Improvements for different learning needs
- **AI tool integration**: Suggestions for better integration with AI development workflows
- **AI patterns for production**: Requests for enterprise AI deployment patterns

### Commitment for response
- **Response to issues**: Within 48 hours for reported problems
- **Feature requests**: Dem go evaluate am within one week
- **Community contributions**: Dem go review am within one week
- **Security issues**: Na immediate priority, and dem go respond fast

## Maintenance schedule

### Regular updates
- **Monthly reviews**: Check content accuracy and validate links
- **Quarterly updates**: Big additions to content and improvements
- **Reviews every six months**: Complete rearrangement and improvement
- **Yearly releases**: Major version updates with big improvements

### Monitoring and quality assurance
- **Automated testing**: Regularly check code examples and links
- **Add community feedback**: Regularly include suggestions from users
- **Technology updates**: Make sure e match the latest Azure services and azd releases
- **Accessibility audits**: Regularly check say design dey inclusive

## Version support policy

### Support for current version
- **Latest major version**: Full support with regular updates
- **Previous major version**: Security updates and important fixes for 12 months
- **Older versions**: Community support only, no official updates

### Guidance for migration
When dem release major versions, we go provide:
- **Migration guides**: Step-by-step instructions to move over
- **Compatibility notes**: Details about breaking changes
- **Tool support**: Scripts or utilities to help with migration
- **Community support**: Special forums for migration questions

---

**Navigation**
- **Previous lesson**: [Study Guide](resources/study-guide.md)
- **Next lesson**: Go back to [Main README](README.md)

**Stay updated**: Watch dis repository so you go get notifications about new releases and important updates to the learning materials.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->