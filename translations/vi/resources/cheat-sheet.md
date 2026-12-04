# Bảng Tóm Tắt Lệnh - Các Lệnh AZD Cơ Bản

**Tham khảo Nhanh cho Tất cả Các Chương**
- **📚 Trang Khóa Học**: [AZD Cho Người Mới Bắt Đầu](../README.md)
- **📖 Bắt Đầu Nhanh**: [Chương 1: Nền tảng & Bắt Đầu Nhanh](../README.md#-chapter-1-foundation--quick-start)
- **🤖 Lệnh AI**: [Chương 2: Phát Triển Ưu Tiên AI](../README.md#-chapter-2-ai-first-development-recommended-for-ai-developers)
- **🔧 Nâng Cao**: [Chương 4: Hạ Tầng Dưới Dạng Mã](../README.md#️-chapter-4-infrastructure-as-code--deployment)

## Giới thiệu

Bảng tóm tắt toàn diện này cung cấp tham khảo nhanh các lệnh Azure Developer CLI được sử dụng phổ biến nhất, được sắp xếp theo danh mục với các ví dụ thực tiễn. Hoàn hảo để tra cứu nhanh trong quá trình phát triển, xử lý sự cố, và hoạt động hàng ngày với các dự án azd.

## Mục Tiêu Học Tập

Khi sử dụng bảng tóm tắt này, bạn sẽ:
- Có truy cập nhanh tới các lệnh và cú pháp Azure Developer CLI thiết yếu
- Hiểu được cách tổ chức lệnh theo các danh mục chức năng và trường hợp sử dụng
- Tham khảo các ví dụ thực tế cho các kịch bản phát triển và triển khai thông dụng
- Truy cập các lệnh xử lý sự cố để nhanh chóng giải quyết vấn đề
- Tìm thấy các tùy chọn cấu hình và tùy chỉnh nâng cao hiệu quả
- Xác định các lệnh quản lý môi trường và quy trình làm việc đa môi trường

## Kết Quả Học Tập

Thường xuyên tham khảo bảng tóm tắt này, bạn sẽ có thể:
- Thực thi các lệnh azd tự tin mà không cần tham khảo đầy đủ tài liệu
- Nhanh chóng khắc phục các sự cố thường gặp bằng các lệnh chẩn đoán thích hợp
- Quản lý hiệu quả nhiều môi trường và các kịch bản triển khai
- Ứng dụng các tính năng và tùy chọn cấu hình azd nâng cao khi cần thiết
- Xử lý sự cố triển khai bằng các chuỗi lệnh có hệ thống
- Tối ưu hóa quy trình làm việc thông qua việc sử dụng các phím tắt và tùy chọn azd hiệu quả

## Các Lệnh Bắt Đầu

### Xác Thực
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

### Khởi Tạo Dự Án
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

## Các Lệnh Triển Khai Cơ Bản

### Quy Trình Triển Khai Hoàn Chỉnh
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

### Chỉ Hạ Tầng
```bash
# Provision Azure resources
azd provision

# 🧪 Preview infrastructure changes
azd provision --preview
# Uses provider-specific planning (Bicep what-if / Terraform plan)
# It can require Azure reads and can run configured lifecycle hooks
```

### Chỉ Ứng Dụng
```bash
# Deploy application code
azd deploy

# Deploy specific service
azd deploy web
azd deploy api

# Deploy all services
azd deploy --all
```

### Xây Dựng và Đóng Gói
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

> **`azd restore`** tải về các phụ thuộc của ứng dụng của bạn (npm, pip, NuGet, Maven, v.v.). Nó chạy tự động khi `azd package` và `azd deploy`, nên bạn hiếm khi gọi trực tiếp—chạy thủ công để lấy trước các phụ thuộc (ví dụ, để làm nóng bộ nhớ đệm CI hoặc làm việc ngoại tuyến sau đó).

> **`azd package`** chuẩn bị một bản đóng gói có thể triển khai mà không triển khai dịch vụ ứng dụng. Hành vi phụ thuộc vào ngôn ngữ và môi trường lưu trữ: đóng gói container có thể sử dụng các bản build từ xa của Azure và xuất bản ảnh đến registry, vì vậy không nhất thiết là hoạt động ngoại tuyến hoặc không ghi lên Azure. `azd deploy` có thể đóng gói tự động; sử dụng bước đóng gói riêng khi bạn cần bản đóng gói hoặc kiểm tra build.


## 🌍 Quản Lý Môi Trường

### Các Hoạt Động Môi Trường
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

### Biến Môi Trường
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

Các tệp môi trường là văn bản thuần. Không xem `azd env set` như kho lưu trữ bí mật; hãy sử dụng tham chiếu Key Vault hoặc managed identity phù hợp.

## ⚙️ Các Lệnh Cấu Hình

### Cấu Hình Toàn Cục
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

### Cấu Hình Dự Án
```bash
# Inspect user configuration (this is not azure.yaml validation)
azd config show

# Show project information
azd show

# Get service endpoints
azd show --output json
```

## 📊 Giám Sát và Chẩn Đoán

### Bảng Điều Khiển Giám Sát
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

Application Insights phải được cấu hình bởi mẫu. Tùy chọn Live Metrics của AZD hiện chưa hỗ trợ cho ứng dụng Python; hãy dùng tổng quan, nhật ký, hoặc quy trình theo dõi được tài liệu trong ví dụ thay thế.

### Xem Nhật Ký Container
```bash
# View logs via Azure CLI (for Container Apps)
az containerapp logs show --name <app-name> --resource-group <rg-name>

# Follow logs in real-time
az containerapp logs show --name <app-name> --resource-group <rg-name> --follow

# View logs from Azure Portal
azd monitor --logs
```

### Truy Vấn Log Analytics
```bash
# Access Log Analytics via Azure Portal
azd monitor --logs

# Query logs using Azure CLI
az monitor log-analytics query \
  --workspace <workspace-id> \
  --analytics-query "AppTraces | where TimeGenerated > ago(1h)"
```

## 🛠️ Các Lệnh Bảo Trì

### Dọn Dẹp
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

### Cập Nhật
```bash
# Check for azd updates
azd version

# Get current version
azd version

# View current configuration
azd config show
```

## 🔧 Các Lệnh Nâng Cao

### Pipeline và CI/CD
```bash
# Configure GitHub Actions
azd pipeline config

# Configure Azure DevOps
azd pipeline config --provider azdo

# Inspect supported pipeline configuration options
azd pipeline config --help
```

### Quản Lý Hạ Tầng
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

### Thông Tin Dự Án
```bash
# Show project status and endpoints
azd show

# Show detailed project info as JSON
azd show --output json

# Get service endpoints
azd show --output json | jq '.services'
```

## 🤖 Các Lệnh AI & Tiện Ích Mở Rộng

### Tiện Ích Mở Rộng AZD

Tham chiếu Foundry GA cập nhật 2026-11-09: gói `microsoft.foundry` phiên bản 1.0, công bố [Ngày 5 tháng 11 năm 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Sử dụng `azd >= 1.37.0`; các thành phần được phiên bản độc lập và các tính năng xem trước tùy chọn giữ trạng thái riêng.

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

Gói không bao gồm đánh giá, bộ dữ liệu, tinh chỉnh, hoặc mô hình tùy chỉnh. Việc cài đặt các tiện ích mở rộng cốt lõi riêng lẻ vẫn được hỗ trợ. Theo dõi [hướng dẫn sử dụng hosted-agent GA](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) để có mẫu chạy với Python 3.13+, uv hiện tại, quyền hạn, và hạn mức mô hình.

### Các Lệnh Tác Nhân AI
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

`--template`/`-t` thay thế cho cách ghi deprecated `--manifest`/`-m`; các manifest cũ cần được di chuyển. Hiện tại không có tùy chọn agent-init `--host containerapp`. Các bản xem trước managed-harness, voice, và dài hạn cần đăng ký riêng môi trường shell/CI; xem [tham chiếu AI CLI](../docs/chapter-08-production/production-ai-practices.md#optional-preview-features).

Việc thử nghiệm cục bộ vẫn sử dụng các triển khai mô hình Azure và phát sinh chi phí. Để dọn dẹp, `azd down` xóa nhóm tài nguyên dự án Foundry mới tạo, nhưng giữ lại tài nguyên dự án tái sử dụng; chỉ xóa riêng các tài nguyên không mong muốn bạn sở hữu.

### Đánh Giá và Tối Ưu AI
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

Agents beta.22 thay thế các lệnh đánh giá cũ bằng `azd ai eval` từ `azure.ai.evaluations`. Cấu hình đánh giá mới sử dụng các khóa camelCase. Tối ưu hóa `--config` là một yêu cầu API tối ưu độc lập, **không phải** các lệnh cũ `eval.yaml` hoặc `azure.eval.yaml` mới; sử dụng `--eval`/`--eval-config` để tái sử dụng đánh giá. Xem [cài đặt đánh giá](../docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) và [di chuyển tối ưu hóa](../docs/chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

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

Đoạn runner không phải là một luồng công việc hoàn chỉnh. Commit cấu hình đánh giá đã xem xét và tài sản không bí mật, cấp quyền truy cập bộ dữ liệu/đánh giá/ mô hình, và sử dụng một môi trường cho mỗi giai đoạn. Xem ví dụ [CI/CD có xác thực](../docs/chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration).

### MCP Server (Alpha)
```bash
# Start the MCP server for your project
azd mcp start

# Manage tool consent for MCP operations
azd copilot consent list
```

### Tạo Hạ Tầng
```bash
# Generate IaC files from your project definition
azd infra generate

# Inspect supported infrastructure operations
azd infra --help
```

---

## 🎯 Quy Trình Nhanh

### Quy Trình Phát Triển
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

### Quy Trình Đa Môi Trường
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

### Quy Trình Xử Lý Sự Cố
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

## 🔍 Các Lệnh Gỡ Lỗi

### Thông Tin Gỡ Lỗi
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

### Gỡ Lỗi Mẫu
```bash
# List available templates with details
azd template list --output json

# Show template information
azd template show <template-name>

# Inspect supported template operations
azd template --help
```

## 📁 Các Lệnh Tệp và Thư Mục

### Cấu Trúc Dự Án
```bash
# Show current directory structure
tree /f  # Windows
find . -type f  # Linux/macOS

# Navigate to your project's directory
cd /path/to/your/project

# Show azd configuration directory
echo $AZD_CONFIG_DIR  # Usually ~/.azd
```

## 🎨 Định Dạng Đầu Ra

### Đầu Ra JSON
```bash
# Get JSON output for scripting
azd show --output json
azd env list --output json
azd config show --output json

# Parse with jq
azd show --output json | jq -r '.services.web.ingressUrl'
azd env get-values --output json | jq -r '.DATABASE_URL'
```

### Đầu Ra Bảng
```bash
# Human-readable environment table
azd env list

# View deployed services
azd show --output json | jq '.services | keys'
```

## 🔧 Các Kết Hợp Lệnh Thông Dụng

### Kịch Bản Kiểm Tra Sức Khỏe
```bash
#!/bin/bash
# Quick health check
azd show
azd env get-values
azd monitor --logs
```

### Xác Thực Triển Khai
```bash
#!/bin/bash
# Pre-deployment validation
azd show
azd provision --preview  # Preview changes before deploying
az account show
```

### So Sánh Môi Trường
```bash
#!/bin/bash
# Compare environments
for env in dev staging production; do
    echo "=== $env ==="
    azd show --environment "$env" --output json | jq '.services'
done
```

### Kịch Bản Dọn Dẹp Tài Nguyên
```bash
#!/bin/bash
# Review environments, then explicitly select the one to remove
azd env list
azd down --environment <environment-name>
```

## 📝 Biến Môi Trường

### Biến Môi Trường Phổ Biến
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

## 🚨 Các Lệnh Khẩn Cấp

### Sửa Nhanh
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

### Các Lệnh Phục Hồi
```bash
# Inspect before retrying; deletion/purge is not a routine recovery step
azd show
azd provision --debug

# Reprovision infrastructure only
azd provision

# Redeploy application only
azd deploy
```

## 💡 Mẹo Chuyên Nghiệp

### Bí Danh Cho Quy Trình Nhanh Hơn
```bash
# Add to your .bashrc or .zshrc
alias azdup='azd up'
alias azdm='azd monitor --live'
alias azds='azd show --output json'
alias azde='azd env'
```

### Phím Tắt Chức Năng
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

## 📖 Trợ Giúp và Tài Liệu

### Nhận Trợ Giúp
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

### Liên Kết Tài Liệu
```bash
# Open documentation in browser
azd docs

# Show template documentation
azd template show <template-name> --docs
```

---

**Mẹo**: Đánh dấu trang bảng tóm tắt này và sử dụng `Ctrl+F` để nhanh chóng tìm các lệnh bạn cần!

---

**Điều Hướng**
- **Bài Học Trước**: [Kiểm Tra Trước Khi Bay](../docs/chapter-06-pre-deployment/preflight-checks.md)
- **Bài Học Tiếp Theo**: [Bảng Thuật Ngữ](glossary.md)

---

> **💡 Muốn trợ giúp lệnh Azure trong trình soạn thảo của bạn?** Cài đặt [Microsoft Azure Agent Skills](https://skills.sh/microsoft/github-copilot-for-azure) với `npx skills add microsoft/github-copilot-for-azure` — 37 kỹ năng cho AI, Foundry, triển khai, chẩn đoán, và hơn thế nữa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->