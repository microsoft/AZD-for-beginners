# Hướng dẫn cấu hình

**Điều hướng chương:**
- **📚 Trang chủ khóa học**: [AZD For Beginners](../../README.md)
- **📖 Chương hiện tại**: Chương 3 - Cấu hình & Xác thực
- **⬅️ Trước**: [Dự án đầu tiên của bạn](../chapter-01-foundation/first-project.md)
- **➡️ Tiếp**: [Hướng dẫn triển khai](../chapter-04-infrastructure/deployment-guide.md)
- **🚀 Chương tiếp theo**: [Chương 4: Cơ sở hạ tầng dưới dạng mã](../chapter-04-infrastructure/deployment-guide.md)

## Giới thiệu

> Được rà soát vào `azd 1.37.2` (tháng 11 năm 2026). Các lệnh Bash giả định dự án azd đã được khởi tạo. Trừ khi được mô tả rõ ràng là một tệp hoàn chỉnh, các/đoạn mã Bicep là những mảnh cần ghép vào các tệp dự án phù hợp, không phải dự án độc lập có thể chạy được.

Hướng dẫn toàn diện này đề cập đến mọi khía cạnh của việc cấu hình Azure Developer CLI để tối ưu quy trình phát triển và triển khai. Bạn sẽ tìm hiểu về thứ bậc cấu hình, quản lý môi trường, phương thức xác thực và các mẫu cấu hình nâng cao giúp triển khai Azure hiệu quả và an toàn.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:
- Thành thạo thứ bậc cấu hình azd và hiểu cách ưu tiên các thiết đặt
- Cấu hình hiệu quả các thiết đặt toàn cục và thiết đặt riêng cho dự án
- Quản lý nhiều môi trường với các cấu hình khác nhau
- Triển khai các mẫu xác thực và ủy quyền an toàn
- Hiểu các mẫu cấu hình nâng cao cho những tình huống phức tạp

## Kết quả học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:
- Cấu hình azd để tối ưu quy trình phát triển
- Thiết lập và quản lý nhiều môi trường triển khai
- Áp dụng các phương pháp quản lý cấu hình an toàn
- Khắc phục sự cố liên quan đến cấu hình
- Tùy chỉnh hành vi của azd cho các yêu cầu cụ thể của tổ chức

Hướng dẫn toàn diện này đề cập đến mọi khía cạnh của việc cấu hình Azure Developer CLI để tối ưu quy trình phát triển và triển khai.

## Tìm hiểu về tác tử AI trong dự án azd

Nếu bạn chưa quen với tác tử AI, đây là cách đơn giản để hình dung chúng trong thế giới azd.

### Tác tử là gì?

Tác tử là một phần mềm có thể nhận yêu cầu, suy luận về yêu cầu đó và thực hiện hành động—thường bằng cách gọi mô hình AI, tra cứu dữ liệu hoặc gọi các dịch vụ khác. Trong dự án azd, tác tử chỉ là một **dịch vụ** bên cạnh giao diện người dùng web hoặc phần phụ trợ API của bạn.

### Tác tử phù hợp thế nào với cấu trúc dự án azd

Một dự án azd gồm ba lớp: **cơ sở hạ tầng**, **mã**, và **cấu hình**. Tác tử tích hợp vào các lớp này giống như mọi dịch vụ khác:

| Lớp | Chức năng đối với ứng dụng thông thường | Chức năng đối với tác tử |
|-------|-------------------------------------|---------------------------|
| **Cơ sở hạ tầng** (`infra/`) | Cung cấp ứng dụng web và cơ sở dữ liệu | Cung cấp điểm cuối mô hình AI, chỉ mục tìm kiếm hoặc máy chủ lưu trữ tác tử |
| **Mã** (`src/`) | Chứa mã nguồn giao diện người dùng và API | Chứa logic tác tử và định nghĩa lời nhắc |
| **Cấu hình** (`azure.yaml`) | Liệt kê các dịch vụ và mục tiêu lưu trữ của chúng | Liệt kê tác tử như một dịch vụ, trỏ đến mã nguồn và nơi lưu trữ của tác tử |

### Vai trò của `azure.yaml`

Hiện tại bạn chưa cần ghi nhớ cú pháp. Về mặt khái niệm, `azure.yaml` là tệp nơi bạn cho azd biết: *"Đây là các dịch vụ cấu thành ứng dụng của tôi và đây là nơi tìm mã nguồn của chúng."*

Khi dự án có tác tử AI, `azure.yaml` chỉ cần liệt kê tác tử đó như một trong các dịch vụ. Sau đó azd biết cần cung cấp cơ sở hạ tầng phù hợp (chẳng hạn như điểm cuối Microsoft Foundry Models hoặc Container App để lưu trữ tác tử) và triển khai mã tác tử—giống như cách triển khai ứng dụng web hoặc API.

Điều này có nghĩa là bạn không cần học điều gì hoàn toàn mới. Nếu hiểu cách azd quản lý dịch vụ web, bạn đã hiểu cách nó quản lý tác tử.

## Thứ bậc cấu hình

azd có các phạm vi cấu hình riêng biệt, chứ không có một lớp phủ chung cho tất cả:
- **Tùy chọn người dùng toàn cục**: `~/.azd/config.json`, được quản lý bằng `azd config`.
- **Định nghĩa dự án**: `azure.yaml` chỉ định dịch vụ, cơ sở hạ tầng và hook.
- **Lựa chọn môi trường cục bộ**: `.azure/config.json`.
- **Giá trị theo từng môi trường**: `.azure/<name>/.env`, được quản lý bằng `azd env`; các thiết đặt bổ sung nằm trong `config.json`.
- **Cờ và biến môi trường của tiến trình**: chỉ ghi đè các thiết đặt được một lệnh cụ thể hỗ trợ/nhà cung cấp.

Một `azd env set` tùy ý không tự động trở thành tham số cơ sở hạ tầng hoặc thiết đặt ứng dụng được triển khai. Hãy tham chiếu rõ ràng đến giá trị đó trong tệp tham số, cấu hình dịch vụ được hỗ trợ hoặc hook.

## Cấu hình toàn cục

### Thiết lập giá trị mặc định toàn cục
```bash
# Set default subscription
azd config set defaults.subscription "12345678-1234-1234-1234-123456789abc"

# Set default location
azd config set defaults.location "eastus2"

# View all global configuration
azd config show

# Remove a configuration
azd config unset defaults.location
```

### Các thiết đặt toàn cục phổ biến
```bash
# Discover supported settings instead of inventing configuration keys
azd config options
azd config list-alpha

# Explicit opt-in only: use Azure CLI credentials rather than azd's default login
azd config set auth.useAzCliAuth true
# Restore azd's default credential behavior
azd config unset auth.useAzCliAuth

# Use per-command flags for supported behavior
azd show --output json
azd deploy --timeout 1800   # seconds; stops waiting, not the Azure-side deployment
```

## 🏗️ Cấu hình dự án

### Cấu trúc azure.yaml
Tệp `azure.yaml` là trung tâm của dự án azd:

```yaml
# Minimum configuration
name: my-awesome-app
metadata:
  template: my-template@1.0.0

# Service definitions
services:
  # Frontend service
  web:
    project: ./src/web              # Source code location
    language: js                    # Programming language
    host: appservice               # Azure service type
    dist: dist                     # Build output directory
    
  # Backend API service  
  api:
    project: ./src/api
    language: python
    host: containerapp
    docker:
      context: .
      path: Dockerfile
    
# Infrastructure configuration
infra:
  provider: bicep                   # Infrastructure provider
  path: ./infra                    # Infrastructure code location

# Deployment hooks
hooks:
  preprovision:                    # Before infrastructure deployment
    shell: sh
    run: |
      echo "Preparing infrastructure..."
      ./scripts/validate-config.sh
      
  postprovision:                   # After infrastructure deployment
    shell: pwsh
    run: |
      Write-Host "Infrastructure deployed successfully"
      ./scripts/setup-database.ps1
      
  predeploy:                       # Before application deployment
    shell: sh
    run: |
      echo "Building application..."
      npm run build
      
  postdeploy:                      # After application deployment
    shell: sh
    run: |
      echo "Running post-deployment tests..."
      npm run test:integration

# Pipeline configuration
pipeline:
  provider: github                 # CI/CD provider
  variables:
    - AZURE_CLIENT_ID
    - AZURE_TENANT_ID
  secrets:
    - AZURE_CLIENT_SECRET
```

Đây là ví dụ về **định nghĩa dự án**, chứ không phải mẫu khởi đầu được cung cấp. Hãy tạo các thư mục mã nguồn, tập lệnh hook, tập lệnh gói được tham chiếu và các tệp tương ứng `infra/main.bicep`/`main.parameters.json` trước khi chạy. Cơ sở dữ liệu thuộc về cơ sở hạ tầng; `postgres` không phải máy chủ lưu trữ dịch vụ tích hợp sẵn. Tham số cơ sở hạ tầng phải nằm trong tệp tham số của nhà cung cấp, không phải trong `infra.parameters`.

### Tùy chọn cấu hình dịch vụ

#### Các loại máy chủ lưu trữ
```yaml
services:
  web-static:
    host: staticwebapp           # Azure Static Web Apps
    
  web-dynamic:
    host: appservice            # Azure App Service
    
  api-containers:
    host: containerapp          # Azure Container Apps
    
  api-functions:
    host: function              # Azure Functions
    
  api-spring:
    host: springapp             # Azure Spring Apps
```

#### Hook xây dựng theo ngôn ngữ

Các đoạn cấu hình dịch vụ sau đây minh họa hook; hãy ghép chúng với `project` và `host`. `buildCommand` và `startCommand` đúng của từng dịch vụ. Cấu hình cách khởi động trong ứng dụng, Dockerfile hoặc cơ sở hạ tầng máy chủ lưu trữ.

```yaml
services:
  node-app:
    project: ./src/node
    host: appservice
    language: js
    hooks:
      prepackage:
        shell: sh
        run: npm run build
    
  python-app:
    project: ./src/python
    host: appservice
    language: python
    
  dotnet-app:
    project: ./src/dotnet
    host: appservice
    language: csharp
    
  java-app:
    project: ./src/java
    host: appservice
    language: java
```

## 🌟 Quản lý môi trường

### Tạo môi trường
```bash
# Create a new environment
azd env new development

# Create with specific location
azd env new staging --location "westus2"

# Create from template
azd env new production --subscription "prod-sub-id" --location "eastus"
```

### Cấu hình môi trường
Các giá trị môi trường cốt lõi nằm trong `.azure/<env-name>/.env`, bao gồm `AZURE_ENV_NAME`, `AZURE_SUBSCRIPTION_ID`, và `AZURE_LOCATION`. Dùng `azd env config get/set` cho các thiết đặt JSON môi trường bổ sung. JSON sau đây là **trạng thái ứng dụng mang tính khái niệm**, không phải lược đồ cấu hình azd; đừng sao chép nó vào các tệp của azd:

```json
{
  "version": 1,
  "environmentName": "development",
  "subscriptionId": "12345678-1234-1234-1234-123456789abc",
  "location": "eastus2",
  "resourceGroupName": "rg-myapp-dev-eastus2",
  "services": {
    "web": {
      "resourceId": "/subscriptions/.../resourceGroups/.../providers/Microsoft.Web/sites/web-abc123",
      "endpoints": ["https://web-abc123.azurewebsites.net"]
    },
    "api": {
      "resourceId": "/subscriptions/.../resourceGroups/.../providers/Microsoft.App/containerApps/api-def456",
      "endpoints": ["https://api-def456.azurecontainerapps.io"]
    }
  }
}
```

### Biến môi trường

**Chỉ dùng để minh họa văn bản thuần.** Các giá trị `azd env set` thông thường được ghi vào `.azure/<name>/.env` và có thể được in ra bằng lệnh đọc. Không dùng khóa API ví dụ này làm thông tin xác thực thật. Với bí mật, hãy dùng `azd env set-secret` và thiết lập kết nối trong thời gian chạy một cách rõ ràng.

```bash
# Set environment-specific variables
azd env set DATABASE_URL "postgresql://user:pass@host:5432/db"
azd env set API_KEY "secret-api-key"
azd env set DEBUG "true"

# View environment variables
azd env get-values

# Expected output:
# DATABASE_URL=postgresql://user:pass@host:5432/db
# API_KEY=secret-api-key
# DEBUG=true

# Remove environment variable
azd env unset DEBUG

# Verify removal
azd env get-values | grep DEBUG
# (should return nothing)
```

### Mẫu môi trường
Tạo một tệp **không chứa bí mật, được duy trì thủ công** `.env.example` ở thư mục gốc của dự án để thiết lập nhất quán. azd không tự động tải tệp có tên `env.template`:
```bash
# Required variables
AZURE_SUBSCRIPTION_ID=
AZURE_LOCATION=

# Application settings
DATABASE_NAME=
API_BASE_URL=
STORAGE_ACCOUNT_NAME=

# Optional development settings
DEBUG=false
LOG_LEVEL=info
```

### Chia sẻ môi trường trong nhóm

Khi có nhiều người cùng làm một dự án, bạn cần thống nhất **nội dung nào được đưa vào kho mã và nội dung nào giữ cục bộ**. azd lưu từng môi trường trong một thư mục `.azure/` và không nên commit toàn bộ nội dung trong đó.

**Nội dung trong `.azure/`:**

```
.azure/
├── config.json              # which env is currently selected (local)
└── <env-name>/
    ├── config.json          # additional environment settings
    └── .env                 # subscription, location, outputs; may contain secrets!
```

**Nội dung cần đưa vào gitignore.** cấu hình mặc định của azd `.gitignore` đã loại trừ `.azure/`. Hãy giữ nguyên như vậy—các tệp `.env` có thể chứa bí mật, còn ID tài nguyên phụ thuộc vào người đã cung cấp chúng. Mỗi thành viên trong nhóm tự tạo **môi trường** của mình trên máy cục bộ:

```bash
# Every developer runs this once to get their own isolated environment
azd env new dev-alice
azd up
```

**Chuyển đổi giữa các môi trường.** Nhà phát triển quản lý nhiều môi trường cần chọn môi trường đang hoạt động trước khi chạy lệnh:

```bash
azd env list                 # see all local environments and which is default
azd env select staging       # make 'staging' the active environment
azd env get-values           # confirm you're pointed at the right one
```

**Cung cấp giá trị mặc định không bí mật cho nhóm.** Commit `.env.example` bên ngoài thư mục bị bỏ qua `.azure/` . Thành viên mới sao chép tệp đó vào tệp cục bộ bị bỏ qua, điền các giá trị rồi nhập rõ ràng bằng `azd env set --file <local-file>`. Không bao giờ nhập các giá trị giữ chỗ trống đè lên môi trường đang hoạt động.

**Môi trường trong CI/CD.** Các pipeline không đọc thư mục `.azure/` cục bộ của bạn. Thay vào đó, hãy cung cấp giá trị môi trường dưới dạng biến pipeline/và azd sẽ đọc chúng từ môi trường tiến trình:

```bash
# In CI, azd reads these from the environment, not from .azure/
export AZURE_ENV_NAME=production
export AZURE_LOCATION=eastus2
export AZURE_SUBSCRIPTION_ID="<sub-id>"
azd provision --no-prompt
azd deploy --no-prompt
```

> **Nguyên tắc chung:** mã cơ sở hạ tầng (`infra/`, `azure.yaml`) được chia sẻ qua Git; trạng thái *môi trường và bí mật* (`.azure/`) được quản lý riêng theo từng nhà phát triển và pipeline. `azd pipeline config` tự động thiết lập các biến pipeline cho bạn.

## 🔐 Cấu hình xác thực

### Tích hợp Azure CLI
```bash
# Explicit opt-in; NOT the default
azd config set auth.useAzCliAuth true

# Login with specific tenant
az login --tenant "<tenant-id>"

# Set default subscription
az account set --subscription "<subscription-id>"
```

### Xác thực bằng service principal
Cho các pipeline CI/CD:
```bash
# Set environment variables
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
export AZURE_TENANT_ID="your-tenant-id"

# Authenticate azd explicitly (prefer pipeline federation over a long-lived secret)
azd auth login --client-id "$AZURE_CLIENT_ID" \
  --client-secret "$AZURE_CLIENT_SECRET" --tenant-id "$AZURE_TENANT_ID"
```

### Danh tính được quản lý
Cho các môi trường được lưu trữ trên Azure:
```bash
# Enable managed identity authentication
azd auth login --managed-identity
# Alternative: choose an identity assigned to the host by client ID
azd auth login --managed-identity --client-id "<managed-identity-client-id>"
```

## 🏗️ Cấu hình cơ sở hạ tầng

### Tham số Bicep
Cấu hình tham số cơ sở hạ tầng trong `infra/main.parameters.json`:
```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": {
      "value": "${AZURE_ENV_NAME}"
    },
    "location": {
      "value": "${AZURE_LOCATION}"
    },
    "appServiceSkuName": {
      "value": "B1"
    },
    "databaseSkuName": {
      "value": "Standard_B1ms"
    }
  }
}
```

### Cấu hình Terraform
Với các dự án Terraform, azd thay thế phần giữ chỗ trong `infra/main.tfvars.json`. Các tên này phải khớp với biến đầu vào Terraform đã khai báo:
```json
{
  "environment_name": "${AZURE_ENV_NAME}",
  "location": "${AZURE_LOCATION}",
  "app_service_sku": "B1"
}
```

## 🚀 Cấu hình triển khai

### Cấu hình bản dựng
```yaml
# In azure.yaml
services:
  web:
    project: ./src/web
    host: appservice
    language: js
    dist: build
    hooks:
      prepackage:
        shell: sh
        run: |
          set -e
          NODE_ENV=production REACT_APP_API_URL="$API_URL" npm run build:prod
    
  api:
    project: ./src/api
    host: appservice
    language: python
    hooks:
      prepackage:
        shell: sh
        run: |
          set -e
          python -m pip install -r requirements.txt
          PYTHONPATH=src python -m pytest tests/
```

### Cấu hình Docker
```yaml
services:
  api:
    project: ./src/api
    host: containerapp
    docker:
      context: .
      path: Dockerfile
      buildArgs:
        - NODE_ENV=production
        - API_VERSION=v1.0.0
```
Đường dẫn tính tương đối với dự án dịch vụ. Dockerfile phải khai báo mọi giá trị `ARG` mà nó sử dụng. Với bản dựng nhiều giai đoạn, hãy đặt giai đoạn có thể triển khai ở cuối hoặc dùng quy trình đóng gói tùy chỉnh; `docker.target` không phải thuộc tính được lược đồ đã rà soát hỗ trợ.

## 🔧 Cấu hình nâng cao

### Đặt tên tài nguyên tùy chỉnh
```yaml
# azure.yaml fragment: override resource-group discovery where appropriate
resourceGroup: rg-${AZURE_ENV_NAME}
```

Định nghĩa tên tài nguyên thực tế trong Bicep/Terraform và bảo đảm việc tạo nhóm tài nguyên nhất quán với thiết đặt này. Không có khóa cấu hình `naming.storageAccount` hoặc `naming.keyVault` chung nào.

### Cấu hình mạng
```json
{
  "vnetAddressPrefix": { "value": "10.0.0.0/16" },
  "subnetAddressPrefix": { "value": "10.0.1.0/24" },
  "enablePrivateEndpoints": { "value": true }
}
```

Ghép các mục tham số **minh họa này** vào `infra/main.parameters.json` trong `parameters`, đồng thời khai báo và sử dụng các tham số tương ứng trong Bicep. Tự chúng không tạo ra tác dụng gì.

### Cấu hình giám sát
Cung cấp Application Insights và Log Analytics bằng Bicep/Terraform và cấu hình đo lường từ xa của ứng dụng trong SDK. Không có khối cấp cao nhất chung nào `monitoring` trong `azure.yaml` có thể tạo các tài nguyên này. Xem [cơ sở hạ tầng giám sát](../chapter-04-infrastructure/provisioning.md#-monitoring-and-observability).

## 🎯 Cấu hình theo môi trường

### Môi trường phát triển
```bash
# .azure/development/.env
DEBUG=true
LOG_LEVEL=debug
ENABLE_HOT_RELOAD=true
MOCK_EXTERNAL_APIS=true
```

### Môi trường dàn dựng
```bash
# .azure/staging/.env
DEBUG=false
LOG_LEVEL=info
ENABLE_MONITORING=true
USE_PRODUCTION_APIS=true
```

### Môi trường sản xuất
```bash
# .azure/production/.env
DEBUG=false
LOG_LEVEL=error
ENABLE_MONITORING=true
ENABLE_SECURITY_HEADERS=true
```

## 🔍 Xác thực cấu hình

### Xác thực cấu hình
```bash
# Inspect supported global settings and current project
azd config options
azd show

# Test environment variables
azd env get-values

# Validate infrastructure
azd provision --preview
```

### Tập lệnh cấu hình
Tạo tập lệnh xác thực trong `scripts/`:

```bash
#!/bin/bash
# scripts/validate-config.sh

echo "Validating configuration..."

# Check required environment variables
if [ -z "$AZURE_SUBSCRIPTION_ID" ]; then
  echo "Error: AZURE_SUBSCRIPTION_ID not set"
  exit 1
fi

# Ask azd to load the project (not full schema or infrastructure validation)
if ! azd show --output json; then
  echo "Error: Could not load the azd project"
  exit 1
fi

echo "Configuration validation passed!"
```

## 🎓 Thực hành tốt nhất

### 1. Dùng biến môi trường
```yaml
# Good: Use environment variables
database:
  connectionString: ${DATABASE_CONNECTION_STRING}

```

Tránh mã hóa cứng các giá trị nhạy cảm (cấu hình minh họa riêng biệt, không phải một `database` khóa thứ hai trong cùng tệp):

```yaml
# Avoid: Hardcode sensitive values
database:
  connectionString: "Server=myserver;Database=mydb;User=myuser;Password=mypassword"
```

### 2. Sắp xếp tệp cấu hình
```
.azure/
├── config.json              # Global project config
├── development/
│   ├── config.json         # Dev environment config
│   └── .env                # Dev environment variables
├── staging/
│   ├── config.json         # Staging environment config
│   └── .env                # Staging environment variables
└── production/
    ├── config.json         # Production environment config
    └── .env                # Production environment variables
```

### 3. Lưu ý về kiểm soát phiên bản
```bash
# .gitignore
.azure/*/config.json         # Environment configs (contain resource IDs)
.azure/*/.env               # Environment variables (may contain secrets)
.env                        # Local environment file
```

### 4. Tài liệu hóa cấu hình
Tài liệu hóa cấu hình trong `CONFIG.md`:
```markdown
# Configuration Guide

## Required Environment Variables
- `DATABASE_CONNECTION_STRING`: Connection string for the database
- `API_KEY`: API key for external service
- `STORAGE_ACCOUNT_KEY`: Azure Storage account key

## Environment-Specific Settings
- Development: Uses local database, debug logging enabled
- Staging: Uses staging database, info logging
- Production: Uses production database, error logging only
```

## 🎯 Bài tập thực hành

### Bài tập 1: Cấu hình nhiều môi trường (15 phút)

**Mục tiêu**: Tạo và cấu hình ba môi trường cục bộ với các giá trị khác nhau. Bắt đầu trong một dự án đã khởi tạo; dùng tên chưa được sử dụng nếu các môi trường này đã tồn tại. Các giá trị dành riêng cho ứng dụng này không làm thay đổi thiết đặt thời gian chạy/đo lường từ xa cho đến khi mẫu của bạn sử dụng chúng.

```bash
# Create development environment
azd env new dev
azd env set LOG_LEVEL debug
azd env set ENABLE_TELEMETRY false
azd env set APP_INSIGHTS_SAMPLING 100

# Create staging environment
azd env new staging
azd env set LOG_LEVEL info
azd env set ENABLE_TELEMETRY true
azd env set APP_INSIGHTS_SAMPLING 50

# Create production environment
azd env new production
azd env set LOG_LEVEL error
azd env set ENABLE_TELEMETRY true
azd env set APP_INSIGHTS_SAMPLING 10

# Verify each environment
azd env select dev && azd env get-values
azd env select staging && azd env get-values
azd env select production && azd env get-values
```

**Tiêu chí hoàn thành:**
- [ ] Tạo thành công ba môi trường
- [ ] Mỗi môi trường có cấu hình riêng
- [ ] Có thể chuyển đổi giữa các môi trường mà không gặp lỗi
- [ ] `azd env list` hiển thị cả ba môi trường

### Bài tập 2: Tham chiếu bí mật Key Vault (10-20 phút)

**Mục tiêu**: Lưu tham chiếu Key Vault thay vì văn bản thuần. **Điều kiện bắt đầu:** một môi trường đã khởi tạo, đăng nhập Azure và quyền truy cập Key Vault với quyền tạo/và đọc một bí mật giả. Thao tác với kho có thể phát sinh chi phí.

```bash
# Follow the interactive prompts; use a dummy training value, not a production key
azd env set-secret TRAINING_API_KEY

# Set non-secret config
azd env set DB_HOST "mydb.postgres.database.azure.com"
azd env set DB_NAME "production_db"

# Inspect .azure/<environment>/.env locally: TRAINING_API_KEY should
# contain an azd Key Vault reference, not the dummy secret text.
# Do not print resolved values in CI or shared terminal logs.
```

**Tiêu chí hoàn thành:**
- [ ] Lệnh tương tác báo cáo kho được chọn và tham chiếu bí mật
- [ ] Tệp cục bộ `.env` chứa tham chiếu thay vì bí mật giả
- [ ] Có thể giải thích rằng danh tính thời gian chạy/và việc sử dụng RBAC vẫn cần được cấu hình

**Các sự cố thường gặp:** lỗi 403 yêu cầu đúng vai trò mặt phẳng dữ liệu của kho và thời gian để quyền được áp dụng; `azd env set ... --secret` không phải lệnh hợp lệ. Không nên giả định đầu ra thông thường `get-values`/`get-value` đã được che đi. Xóa tham chiếu dùng trong bài tập bằng `azd env unset TRAINING_API_KEY`; thao tác này không xóa bí mật trong kho, bạn cần tự dọn dẹp riêng nếu đã tạo bí mật đó.

## Các bước tiếp theo

- [Dự án đầu tiên của bạn](../chapter-01-foundation/first-project.md) - Áp dụng cấu hình vào thực tế
- [Hướng dẫn triển khai](../chapter-04-infrastructure/deployment-guide.md) - Dùng cấu hình để triển khai
- [Cung cấp tài nguyên](../chapter-04-infrastructure/provisioning.md) - Cấu hình sẵn sàng cho môi trường sản xuất

## Tài liệu tham khảo

- [Tài liệu tham khảo về cấu hình azd](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [Lược đồ azure.yaml](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-schema)
- [Biến môi trường](https://learn.microsoft.com/azure/developer/azure-developer-cli/manage-environment-variables)

---

**Điều hướng chương:**
- **📚 Trang chủ khóa học**: [AZD dành cho người mới bắt đầu](../../README.md)
- **📖 Chương hiện tại**: Chương 3 - Cấu hình & Xác thực
- **⬅️ Trước**: [Dự án đầu tiên của bạn](../chapter-01-foundation/first-project.md)
- **➡️ Chương tiếp theo**: [Chương 4: Cơ sở hạ tầng dưới dạng mã](../chapter-04-infrastructure/deployment-guide.md)
- **Bài học tiếp theo**: [Xác thực & Bảo mật](authsecurity.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->