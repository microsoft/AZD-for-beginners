# Dự án đầu tiên của bạn - Hướng dẫn thực hành

**Điều hướng chương:**
- **📚 Trang chủ khóa học**: [AZD For Beginners](../../README.md)
- **📖 Chương hiện tại**: Chương 1 - Nền tảng & Bắt đầu nhanh
- **⬅️ Trước**: [Cài đặt & Thiết lập](installation.md)
- **➡️ Tiếp**: [Mang ứng dụng của bạn vào](bring-your-own-app.md)
- **🚀 Chương tiếp theo**: [Chương 2: Phát triển ưu tiên AI](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Giới thiệu

Chào mừng bạn đến với dự án Azure Developer CLI đầu tiên! Bạn sẽ triển khai một ứng dụng việc cần làm với giao diện React, API Node.js và Azure Cosmos DB. Mẫu này giữ nguyên tên gọi lịch sử `todo-nodejs-mongo`; cơ sở hạ tầng hiện tại sử dụng Cosmos DB for NoSQL, vì vậy hãy xem README đã tải xuống và `infra/` thay vì suy đoán API cơ sở dữ liệu dựa trên tên gọi.

> Được rà soát dựa trên `azd 1.37.2` và mẫu công khai vào tháng 11 năm 2026. Các ví dụ dưới đây dùng Bash; để trích xuất JSON cũng cần `jq`. Việc triển khai Azure phát sinh chi phí và không được thực hiện trong quá trình rà soát này.

> **Thông báo về mẫu đã lưu trữ (2026-12-10):** Các kho lưu trữ bên ngoài `todo-*` được dùng trong hướng dẫn lịch sử này hiện đã được lưu trữ. Khả năng tương thích với các phiên bản phụ thuộc
> và/thời gian chạy
> không được xác minh bằng các bài kiểm thử mẫu hiện tại của khóa học này. Để triển khai lần đầu bằng mẫu
> được duy trì, hãy làm theo hướng dẫn
> [dùng API Flask cục bộ](../../examples/container-app/simple-flask-api/README.md).
> Đừng xem các lệnh mẫu cũ dưới đây là quy trình được khuyến nghị hiện nay.

## Mục tiêu học tập

Sau khi hoàn thành hướng dẫn này, bạn sẽ có thể:
- Thành thạo quy trình khởi tạo dự án azd bằng các mẫu
- Hiểu cấu trúc dự án Azure Developer CLI và các tệp cấu hình
- Thực hiện triển khai ứng dụng hoàn chỉnh lên Azure cùng với việc cấp phát cơ sở hạ tầng
- Triển khai các chiến lược cập nhật và triển khai lại ứng dụng
- Quản lý nhiều môi trường để phát triển và thử nghiệm
- Áp dụng các phương pháp dọn dẹp tài nguyên và quản lý chi phí

## Kết quả học tập

Sau khi hoàn thành, bạn sẽ có thể:
- Tự khởi tạo và cấu hình các dự án azd từ mẫu
- Điều hướng và chỉnh sửa cấu trúc dự án azd hiệu quả
- Triển khai ứng dụng full-stack lên Azure bằng các lệnh đơn
- Khắc phục các sự cố triển khai và xác thực thường gặp
- Quản lý nhiều môi trường Azure cho các giai đoạn triển khai khác nhau
- Triển khai quy trình triển khai liên tục để cập nhật ứng dụng

## Bắt đầu

### Danh sách kiểm tra điều kiện tiên quyết
- ✅ Đã cài đặt Azure Developer CLI ([Hướng dẫn cài đặt](installation.md))
- ✅ Đã hoàn tất xác thực AZD bằng `azd auth login`
- ✅ Đã cài đặt Git trên hệ thống
- ✅ Node.js 22 LTS (hoặc phiên bản được mẫu đã tải xuống hỗ trợ)
- ✅ Visual Studio Code (được khuyến nghị)

Trước khi tiếp tục, hãy chạy công cụ xác thực thiết lập từ thư mục gốc của kho lưu trữ:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### Xác minh thiết lập
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Xác minh xác thực Azure CLI (không bắt buộc)

```bash
az account show
```

### Kiểm tra phiên bản Node.js
```bash
node --version
```

## Bước 1: Chọn và khởi tạo mẫu

Hãy bắt đầu với một mẫu ứng dụng việc cần làm phổ biến, có giao diện React và phần phụ trợ API Node.js.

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

### Vừa xảy ra điều gì?
- Đã tải mã mẫu xuống thư mục cục bộ của bạn
- Đã tạo tệp `azure.yaml` chứa định nghĩa dịch vụ
- Đã thiết lập mã cơ sở hạ tầng trong thư mục `infra/` directory
- Đã tạo cấu hình môi trường

## Bước 2: Khám phá cấu trúc dự án

Hãy xem những gì azd đã tạo cho chúng ta:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

Bạn sẽ thấy:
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

### Các tệp chính cần hiểu

**azure.yaml** - Trọng tâm của dự án azd:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - Định nghĩa cơ sở hạ tầng:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## Bước 3: Tùy chỉnh dự án (Không bắt buộc)

Trước khi triển khai, bạn có thể tùy chỉnh ứng dụng:

### Chỉnh sửa giao diện người dùng
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Thực hiện một thay đổi đơn giản:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Cấu hình biến môi trường
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

Hai giá trị tùy chỉnh này chỉ minh họa việc lưu trữ cục bộ. Mẫu gốc không sử dụng `WEBSITE_TITLE` hoặc `API_VERSION`, vì vậy chúng không làm thay đổi ứng dụng. Thay đổi trực tiếp mã nguồn ở trên sẽ làm đổi tiêu đề hiển thị.

## Bước 4: Triển khai lên Azure

Đến phần thú vị nhất - triển khai mọi thứ lên Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Điều gì xảy ra trong quá trình triển khai?

Quy trình cấp phát cơ sở hạ tầng, đóng gói và/triển khai mã. Có thể tùy chỉnh thứ tự cụ thể thông qua `workflows.up` trong `azure.yaml`; mẫu này chỉ định cấp phát rồi mới triển khai. Đừng cho rằng mọi mẫu đều có cùng thứ tự các giai đoạn.

### Kết quả dự kiến
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## Bước 5: Kiểm thử ứng dụng

### Truy cập ứng dụng
Nhấp vào URL trong kết quả triển khai hoặc lấy URL bất cứ lúc nào:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Kiểm thử ứng dụng việc cần làm
1. **Thêm một mục việc cần làm** - Nhấp vào "Add Todo" và nhập một việc cần làm
2. **Đánh dấu hoàn tất** - Đánh dấu các mục đã hoàn thành
3. **Xóa mục** - Xóa những việc cần làm bạn không còn cần nữa

### Giám sát ứng dụng
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Xác minh triển khai

Trước khi tiếp tục, hãy làm theo danh sách kiểm tra nhanh này để xác nhận mọi thứ thực sự hoạt động—đừng cho rằng “triển khai thành công” đồng nghĩa với “ứng dụng hoạt động”:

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

**Triển khai được xác minh khi:**
- ✅ `azd show` liệt kê URL điểm cuối có thể truy cập
- ✅ URL mở được trong trình duyệt mà không có lỗi
- ✅ Các tính năng chính hoạt động (thêm/hoàn tất/xóa một việc cần làm)
- ✅ `azd monitor --logs` hiển thị các yêu cầu đến mà không có lỗi bất ngờ

Nếu mục kiểm tra nào không đạt, hãy xem [Chương 7: Khắc phục sự cố](../chapter-07-troubleshooting/README.md).

## Bước 6: Thay đổi và triển khai lại

Hãy thay đổi một chút và xem việc cập nhật dễ dàng thế nào:

### Chỉnh sửa API
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Thêm tiêu đề phản hồi tùy chỉnh:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Chỉ triển khai các thay đổi về mã
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## Bước 7: Quản lý nhiều môi trường

Tạo môi trường staging để kiểm thử các thay đổi trước khi đưa lên production:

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

### So sánh môi trường
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## Bước 8: Dọn dẹp tài nguyên

Khi thử nghiệm xong, hãy dọn dẹp để tránh phát sinh chi phí liên tục:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Ứng dụng cổ điển và ứng dụng AI: cùng một quy trình

Bạn vừa triển khai một ứng dụng web truyền thống. Nhưng nếu muốn triển khai ứng dụng có AI—chẳng hạn ứng dụng trò chuyện được hỗ trợ bởi Microsoft Foundry Models—thì sao?

Tin vui là: **quy trình hoàn toàn giống nhau.**

| Bước | Ứng dụng việc cần làm cổ điển | Ứng dụng trò chuyện AI |
|------|-----------------|-------------|
| Khởi tạo (thư mục trống) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Xác thực | `azd auth login` | `azd auth login` |
| Triển khai | `azd up` | `azd up` |
| Giám sát | `azd monitor` | `azd monitor` |
| Dọn dẹp | `azd down --force --purge` | `azd down --force --purge` |

Các lệnh trong vòng đời giống nhau, nhưng điều kiện tiên quyết thì khác. Mẫu AI có thể yêu cầu quyền truy cập mô hình, hạn ngạch khu vực, nhập dữ liệu và cấu hình bổ sung. Hãy đọc README trước khi triển khai; `azd up` không thể cấp các quyền hoặc hạn ngạch còn thiếu.

Đây là nguyên tắc cốt lõi của azd: **một quy trình, mọi loại khối lượng công việc.** Các kỹ năng bạn thực hành trong hướng dẫn này—khởi tạo, triển khai, giám sát, triển khai lại và dọn dẹp—cũng áp dụng cho các ứng dụng và tác tử AI.

---

## Những điều bạn đã học

Xin chúc mừng! Bạn đã hoàn thành thành công các việc sau:
- ✅ Khởi tạo dự án azd từ một mẫu
- ✅ Khám phá cấu trúc dự án và các tệp chính
- ✅ Triển khai ứng dụng full-stack lên Azure
- ✅ Thay đổi mã và triển khai lại
- ✅ Quản lý nhiều môi trường
- ✅ Dọn dẹp tài nguyên

## 🎯 Bài tập đánh giá kỹ năng

### Bài tập 1: Triển khai một mẫu khác (15 phút)
**Mục tiêu**: Thể hiện thành thạo quy trình azd init và triển khai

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

**Tiêu chí thành công:**
- [ ] Ứng dụng được triển khai mà không có lỗi
- [ ] Có thể truy cập URL ứng dụng trong trình duyệt
- [ ] Ứng dụng hoạt động chính xác (thêm/xóa việc cần làm)
- [ ] Đã dọn dẹp thành công tất cả tài nguyên

### Bài tập 2: Tùy chỉnh cấu hình (20 phút)
**Mục tiêu**: Thực hành lưu trữ giá trị môi trường cục bộ mà không nhầm chúng với cấu hình thời gian chạy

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

**Tiêu chí thành công:**
- [ ] Đã tạo môi trường tùy chỉnh thành công
- [ ] Đã thiết lập và có thể truy xuất các biến môi trường
- [ ] `azd env get-value APP_TITLE` in ra `My Custom Todo App`
- [ ] Có thể giải thích vì sao các giá trị này không làm thay đổi ứng dụng gốc nếu mã/hoặc cơ sở hạ tầng không sử dụng chúng

### Bài tập 3: Quy trình làm việc nhiều môi trường (25 phút)
**Mục tiêu**: Thành thạo việc quản lý môi trường và các chiến lược triển khai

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

**Tiêu chí thành công:**
- [ ] Đã tạo hai môi trường với cấu hình khác nhau
- [ ] Cả hai môi trường đều được triển khai thành công
- [ ] Có thể chuyển đổi giữa các môi trường bằng `azd env select`
- [ ] Các biến môi trường khác nhau giữa các môi trường
- [ ] Đã dọn dẹp thành công cả hai môi trường

## 📊 Tiến độ của bạn

**Thời gian đã dành**: ~60-90 phút  
**Kỹ năng đạt được**:
- ✅ Khởi tạo dự án dựa trên mẫu
- ✅ Cấp phát tài nguyên Azure
- ✅ Quy trình triển khai ứng dụng
- ✅ Quản lý môi trường
- ✅ Quản lý cấu hình
- ✅ Dọn dẹp tài nguyên và quản lý chi phí

**Cấp độ tiếp theo**: Bạn đã sẵn sàng tìm hiểu [Hướng dẫn cấu hình](../chapter-03-configuration/configuration.md) để tìm hiểu các mẫu cấu hình nâng cao!

## Khắc phục các sự cố thường gặp

### Lỗi xác thực
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Triển khai thất bại
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Xung đột tên tài nguyên
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Cổng/Sự cố mạng
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Các bước tiếp theo

Sau khi hoàn thành dự án đầu tiên, hãy khám phá các chủ đề nâng cao sau:

### 1. Tùy chỉnh cơ sở hạ tầng
- [Cơ sở hạ tầng dưới dạng mã](../chapter-04-infrastructure/provisioning.md)
- [Thêm cơ sở hạ tầng cơ sở dữ liệu](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. Thiết lập CI/CD
- [Hướng dẫn triển khai](../chapter-04-infrastructure/deployment-guide.md) - Quy trình CI/CD hoàn chỉnh
- [Tài liệu Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - Cấu hình đường ống

### 3. Các phương pháp tốt nhất cho môi trường production
- [Hướng dẫn triển khai](../chapter-04-infrastructure/deployment-guide.md) - Bảo mật, hiệu năng và giám sát

### 4. Khám phá thêm các mẫu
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

## Tài nguyên bổ sung

### Tài liệu học tập
- [Tài liệu Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Trung tâm Kiến trúc Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Khung kiến trúc Azure Well-Architected](https://learn.microsoft.com/en-us/azure/well-architected/)

### Cộng đồng & Hỗ trợ
- [GitHub của Azure Developer CLI](https://github.com/Azure/azure-dev)
- [Cộng đồng Azure Developer](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Mẫu & Ví dụ
- [Thư viện mẫu chính thức](https://azure.github.io/awesome-azd/)
- [Đóng góp mẫu từ cộng đồng](https://github.com/Azure/awesome-azd)
- [Mã nguồn mẫu ứng dụng việc cần làm](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Chúc mừng bạn đã hoàn thành dự án azd đầu tiên!** Giờ đây, bạn đã sẵn sàng tự tin xây dựng và triển khai các ứng dụng tuyệt vời trên Azure.

---

**Điều hướng chương:**
- **📚 Trang chủ khóa học**: [AZD For Beginners](../../README.md)
- **📖 Chương hiện tại**: Chương 1 - Nền tảng & Bắt đầu nhanh
- **⬅️ Trước**: [Cài đặt & Thiết lập](installation.md)
- **➡️ Tiếp**: [Mang ứng dụng của bạn vào](bring-your-own-app.md)
- **🚀 Chương tiếp theo**: [Chương 2: Phát triển ưu tiên AI](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->