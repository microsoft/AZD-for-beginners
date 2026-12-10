# ชีตสรุปคำสั่ง Command - คำสั่ง AZD ที่จำเป็น

**ข้อมูลอ้างอิงฉบับย่อสำหรับทุกบท**
- **📚 หน้าหลักของหลักสูตร**: [AZD สำหรับผู้เริ่มต้น](../README.md)
- **📖 เริ่มต้นอย่างรวดเร็ว**: [บทที่ 1: พื้นฐานและเริ่มต้นอย่างรวดเร็ว](../README.md#-chapter-1-foundation--quick-start)
- **🤖 คำสั่ง AI**: [บทที่ 2: การพัฒนาแบบ AI-First](../README.md#-chapter-2-ai-first-development-recommended-for-ai-developers)
- **🔧 ขั้นสูง**: [บทที่ 4: โครงสร้างพื้นฐานในรูปแบบโค้ด](../README.md#️-chapter-4-infrastructure-as-code--deployment)

## บทนำ

ชีตสรุปฉบับครบถ้วนนี้เป็นข้อมูลอ้างอิงอย่างรวดเร็วสำหรับคำสั่ง Azure Developer CLI ที่ใช้บ่อยที่สุด โดยจัดหมวดหมู่พร้อมตัวอย่างที่นำไปใช้ได้จริง เหมาะสำหรับค้นหาข้อมูลระหว่างการพัฒนา การแก้ไขปัญหา และการดำเนินงานประจำวันกับโปรเจ็กต์ azd

## เป้าหมายการเรียนรู้

เมื่อใช้ชีตสรุปนี้ คุณจะสามารถ:
- เข้าถึงคำสั่งและไวยากรณ์ที่จำเป็นของ Azure Developer CLI ได้ทันที
- เข้าใจการจัดกลุ่มคำสั่งตามหมวดหมู่การทำงานและกรณีใช้งาน
- ดูตัวอย่างที่นำไปใช้ได้จริงสำหรับสถานการณ์การพัฒนาและการปรับใช้ที่พบบ่อย
- เข้าถึงคำสั่งแก้ไขปัญหาเพื่อแก้ปัญหาได้อย่างรวดเร็ว
- ค้นหาตัวเลือกการกำหนดค่าและการปรับแต่งขั้นสูงได้อย่างมีประสิทธิภาพ
- ค้นหาคำสั่งจัดการสภาพแวดล้อมและเวิร์กโฟลว์ที่ใช้หลายสภาพแวดล้อม

## ผลลัพธ์การเรียนรู้

เมื่ออ้างอิงชีตสรุปนี้เป็นประจำ คุณจะสามารถ:
- เรียกใช้คำสั่ง azd ได้อย่างมั่นใจโดยไม่ต้องเปิดดูเอกสารฉบับเต็ม
- แก้ปัญหาที่พบบ่อยได้อย่างรวดเร็วด้วยคำสั่งวินิจฉัยที่เหมาะสม
- จัดการหลายสภาพแวดล้อมและสถานการณ์การปรับใช้ได้อย่างมีประสิทธิภาพ
- ใช้ฟีเจอร์ขั้นสูงและตัวเลือกการกำหนดค่าของ azd ได้ตามต้องการ
- แก้ไขปัญหาการปรับใช้ด้วยลำดับคำสั่งที่เป็นระบบ
- ปรับเวิร์กโฟลว์ให้มีประสิทธิภาพด้วยการใช้ทางลัดและตัวเลือกของ azd อย่างเหมาะสม

## คำสั่งเริ่มต้นใช้งาน

### การตรวจสอบสิทธิ์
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

### การเริ่มต้นโปรเจ็กต์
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

## คำสั่งหลักสำหรับการปรับใช้

### เวิร์กโฟลว์การปรับใช้แบบครบวงจร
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

### เฉพาะโครงสร้างพื้นฐาน
```bash
# Provision Azure resources
azd provision

# 🧪 Preview infrastructure changes
azd provision --preview
# Uses provider-specific planning (Bicep what-if / Terraform plan)
# It can require Azure reads and can run configured lifecycle hooks
```

### เฉพาะแอปพลิเคชัน
```bash
# Deploy application code
azd deploy

# Deploy specific service
azd deploy web
azd deploy api

# Deploy all services
azd deploy --all
```

### สร้างและจัดแพ็กเกจ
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

> **`azd restore`** ดาวน์โหลดทรัพยากรที่แอปของคุณต้องใช้ (เช่น npm, pip, NuGet, Maven). โดยจะทำงานโดยอัตโนมัติระหว่าง `azd package` และ `azd deploy`จึงแทบไม่ต้องเรียกใช้โดยตรง—เรียกใช้เองเพื่อดึงทรัพยากรที่ต้องใช้มาไว้ล่วงหน้า (ตัวอย่างเช่น เพื่อเตรียมแคช CI หรือทำงานแบบออฟไลน์ภายหลัง).

> **`azd package`** เตรียมอาร์ติแฟกต์ที่พร้อมนำไปปรับใช้ โดยไม่ปรับใช้บริการแอปพลิเคชัน ลักษณะการทำงานขึ้นอยู่กับภาษาและโฮสต์: การจัดแพ็กเกจคอนเทนเนอร์อาจใช้การสร้างระยะไกลของ Azure และเผยแพร่อิมเมจไปยังรีจิสทรี ดังนั้นจึงไม่จำเป็นต้องทำงานแบบออฟไลน์หรือไม่มีการเขียนข้อมูลไปยัง Azure `azd deploy` จัดแพ็กเกจโดยอัตโนมัติได้; ใช้ขั้นตอนจัดแพ็กเกจแยกต่างหากเมื่อต้องการอาร์ติแฟกต์หรือตรวจสอบการสร้าง


## 🌍 การจัดการสภาพแวดล้อม

### การดำเนินการกับสภาพแวดล้อม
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

### ตัวแปรสภาพแวดล้อม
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

ไฟล์สภาพแวดล้อมเป็นข้อความธรรมดา อย่าใช้ `azd env set` เป็นที่จัดเก็บความลับ; ใช้การอ้างอิง Key Vault หรือ managed identity ตามความเหมาะสม

## ⚙️ คำสั่งการกำหนดค่า

### การกำหนดค่าส่วนกลาง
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

### การกำหนดค่าโปรเจ็กต์
```bash
# Inspect user configuration (this is not azure.yaml validation)
azd config show

# Show project information
azd show

# Get service endpoints
azd show --output json
```

## 📊 การตรวจสอบและวินิจฉัย

### แดชบอร์ดการตรวจสอบ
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

เทมเพลตต้องกำหนดค่า Application Insights ไว้ก่อน ขณะนี้ AZD ยังไม่รองรับตัวเลือก Live Metrics สำหรับแอปพลิเคชัน Python ให้ใช้ภาพรวม บันทึก หรือเวิร์กโฟลว์การติดตามตัวอย่างที่มีเอกสารกำกับแทน

### การดูบันทึกคอนเทนเนอร์
```bash
# View logs via Azure CLI (for Container Apps)
az containerapp logs show --name <app-name> --resource-group <rg-name>

# Follow logs in real-time
az containerapp logs show --name <app-name> --resource-group <rg-name> --follow

# View logs from Azure Portal
azd monitor --logs
```

### คิวรี Log Analytics
```bash
# Access Log Analytics via Azure Portal
azd monitor --logs

# Query logs using Azure CLI
az monitor log-analytics query \
  --workspace <workspace-id> \
  --analytics-query "AppTraces | where TimeGenerated > ago(1h)"
```

## 🛠️ คำสั่งบำรุงรักษา

### การล้างข้อมูล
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

### การอัปเดต
```bash
# Check for azd updates
azd version

# Get current version
azd version

# View current configuration
azd config show
```

## 🔧 คำสั่งขั้นสูง

### ไปป์ไลน์และ CI/CD
```bash
# Configure GitHub Actions
azd pipeline config

# Configure Azure DevOps
azd pipeline config --provider azdo

# Inspect supported pipeline configuration options
azd pipeline config --help
```

### การจัดการโครงสร้างพื้นฐาน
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

### ข้อมูลโปรเจ็กต์
```bash
# Show project status and endpoints
azd show

# Show detailed project info as JSON
azd show --output json

# Get service endpoints
azd show --output json | jq '.services'
```

## 🤖 คำสั่ง AI และส่วนขยาย

### ส่วนขยาย AZD

อัปเดตข้อมูลอ้างอิง Foundry GA เมื่อ 2026-11-09: `microsoft.foundry` ชุดรวมเวอร์ชัน 1.0 ซึ่งประกาศเมื่อ [5 พฤศจิกายน 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). ใช้ `azd >= 1.37.0`; แต่ละคอมโพเนนต์มีการกำหนดเวอร์ชันแยกจากกัน และฟีเจอร์พรีวิวที่เป็นตัวเลือกยังคงมีสถานะของตนเอง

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

ชุดรวมนี้ไม่มีการประเมินผล ชุดข้อมูล การปรับแต่งแบบ fine-tuning หรือโมเดลแบบกำหนดเอง ยังคงติดตั้งส่วนขยายหลักแต่ละรายการแยกกันได้ โปรดดู [คำแนะนำการใช้งาน hosted agent แบบ GA](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) สำหรับตัวอย่างที่รันได้ ซึ่งใช้ Python 3.13+, uv เวอร์ชันปัจจุบัน, สิทธิ์ที่จำเป็น และโควตาโมเดล

### คำสั่ง AI Agent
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

`--template`/`-t` ใช้แทน `--manifest`/`-m` รูปแบบที่เลิกใช้แล้ว; manifest แบบเดิมต้องย้ายรูปแบบ ปัจจุบันไม่มีตัวเลือก agent-init `--host containerapp` พรีวิว managed-harness, voice และ long-running ต้องเปิดใช้ shell/CI แยกกันสำหรับแต่ละสภาพแวดล้อม; ดู [ข้อมูลอ้างอิง AI CLI](../docs/chapter-08-production/production-ai-practices.md#optional-preview-features).

การทดสอบในเครื่องยังคงใช้การปรับใช้โมเดล Azure และมีค่าใช้จ่าย สำหรับการล้างข้อมูล `azd down` จะลบกลุ่มทรัพยากรของโปรเจ็กต์ Foundry ที่สร้างขึ้นใหม่ แต่จะคงทรัพยากรของโปรเจ็กต์ที่นำกลับมาใช้ไว้; ลบเฉพาะทรัพยากรที่ไม่ต้องการซึ่งคุณเป็นเจ้าของ โดยดำเนินการแยกต่างหาก

### การประเมินผลและการปรับแต่ง AI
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

Agents beta.22 แทนที่คำสั่งประเมินผลแบบเดิมด้วย `azd ai eval` จาก `azure.ai.evaluations`. การกำหนดค่าการประเมินผลแบบใหม่ใช้คีย์ camelCase การปรับแต่ง `--config` ใช้คำขอ API สำหรับการปรับแต่งแบบแยกเดี่ยว **ไม่ใช่** รูปแบบเดิม `eval.yaml` หรือรูปแบบใหม่ `azure.eval.yaml`; ใช้ `--eval`/`--eval-config` เพื่อนำการประเมินผลกลับมาใช้ซ้ำ ดู [การตั้งค่าการประเมินผล](../docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) และ [การย้ายการปรับแต่ง](../docs/chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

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

ส่วน runner ไม่ใช่เวิร์กโฟลว์ที่สมบูรณ์ ให้ commit การกำหนดค่าการประเมินผลและแอสเซ็ตที่ไม่ใช่ความลับซึ่งผ่านการตรวจสอบแล้ว ให้สิทธิ์เข้าถึงชุดข้อมูล/ผู้ประเมินผล/และโมเดล แล้วใช้สภาพแวดล้อมแยกกันในแต่ละระยะ ดู [ตัวอย่าง CI ที่ผ่านการตรวจสอบสิทธิ์/และ CD](../docs/chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration).

### เซิร์ฟเวอร์ MCP (อัลฟา)
```bash
# Start the MCP server for your project
azd mcp start

# Manage tool consent for MCP operations
azd copilot consent list
```

### การสร้างโครงสร้างพื้นฐาน
```bash
# Generate IaC files from your project definition
azd infra generate

# Inspect supported infrastructure operations
azd infra --help
```

---

## 🎯 เวิร์กโฟลว์ด่วน

### เวิร์กโฟลว์การพัฒนา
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

### เวิร์กโฟลว์หลายสภาพแวดล้อม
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

### เวิร์กโฟลว์การแก้ไขปัญหา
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

## 🔍 คำสั่งดีบัก

### ข้อมูลดีบัก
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

### การดีบักเทมเพลต
```bash
# List available templates with details
azd template list --output json

# Show template information
azd template show <template-name>

# Inspect supported template operations
azd template --help
```

## 📁 คำสั่งไฟล์และไดเรกทอรี

### โครงสร้างโปรเจ็กต์
```bash
# Show current directory structure
tree /f  # Windows
find . -type f  # Linux/macOS

# Navigate to your project's directory
cd /path/to/your/project

# Show azd configuration directory
echo $AZD_CONFIG_DIR  # Usually ~/.azd
```

## 🎨 การจัดรูปแบบเอาต์พุต

### เอาต์พุต JSON
```bash
# Get JSON output for scripting
azd show --output json
azd env list --output json
azd config show --output json

# Parse with jq
azd show --output json | jq -r '.services.web.ingressUrl'
azd env get-values --output json | jq -r '.DATABASE_URL'
```

### เอาต์พุตแบบตาราง
```bash
# Human-readable environment table
azd env list

# View deployed services
azd show --output json | jq '.services | keys'
```

## 🔧 การจับคู่คำสั่งที่ใช้บ่อย

### สคริปต์ตรวจสอบสถานะ
```bash
#!/bin/bash
# Quick health check
azd show
azd env get-values
azd monitor --logs
```

### การตรวจสอบความถูกต้องของการปรับใช้
```bash
#!/bin/bash
# Pre-deployment validation
azd show
azd provision --preview  # Preview changes before deploying
az account show
```

### การเปรียบเทียบสภาพแวดล้อม
```bash
#!/bin/bash
# Compare environments
for env in dev staging production; do
    echo "=== $env ==="
    azd show --environment "$env" --output json | jq '.services'
done
```

### สคริปต์ล้างทรัพยากร
```bash
#!/bin/bash
# Review environments, then explicitly select the one to remove
azd env list
azd down --environment <environment-name>
```

## 📝 ตัวแปรสภาพแวดล้อม

### ตัวแปรสภาพแวดล้อมที่ใช้บ่อย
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

## 🚨 คำสั่งฉุกเฉิน

### วิธีแก้ไขด่วน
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

### คำสั่งกู้คืน
```bash
# Inspect before retrying; deletion/purge is not a routine recovery step
azd show
azd provision --debug

# Reprovision infrastructure only
azd provision

# Redeploy application only
azd deploy
```

## 💡 เคล็ดลับจากผู้เชี่ยวชาญ

### นามแฝงเพื่อทำงานได้รวดเร็วยิ่งขึ้น
```bash
# Add to your .bashrc or .zshrc
alias azdup='azd up'
alias azdm='azd monitor --live'
alias azds='azd show --output json'
alias azde='azd env'
```

### ทางลัดด้วยฟังก์ชัน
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

## 📖 วิธีใช้และเอกสารประกอบ

### ขอความช่วยเหลือ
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

### ลิงก์เอกสารประกอบ
```bash
# Open documentation in browser
azd docs

# Show template documentation
azd template show <template-name> --docs
```

---

**เคล็ดลับ**: บุ๊กมาร์กชีตสรุปนี้ไว้ แล้วใช้ `Ctrl+F` เพื่อค้นหาคำสั่งที่ต้องการได้อย่างรวดเร็ว!

---

**การนำทาง**
- **บทเรียนก่อนหน้า**: [การตรวจสอบก่อนเริ่ม](../docs/chapter-06-pre-deployment/preflight-checks.md)
- **บทเรียนถัดไป**: [อภิธานศัพท์](glossary.md)

---

> **💡 ต้องการความช่วยเหลือเกี่ยวกับคำสั่ง Azure ในตัวแก้ไขโค้ดของคุณหรือไม่?** ติดตั้ง [Microsoft Azure Agent Skills](https://skills.sh/microsoft/github-copilot-for-azure) ด้วย `npx skills add microsoft/github-copilot-for-azure` — มี 37 ทักษะสำหรับ AI, Foundry, การปรับใช้ การวินิจฉัย และอื่น ๆ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->