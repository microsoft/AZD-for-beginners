# AZD cho người mới bắt đầu: Lộ trình học tập có cấu trúc

![AZD dành cho người mới bắt đầu](../../translated_images/vi/azdbeginners.5527441dd9f74068.webp) 

[![Người theo dõi trên GitHub](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![Fork trên GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![Sao trên GitHub](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Discord Azure](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Bản dịch tự động (Luôn cập nhật)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Tiếng Ả Rập](../ar/README.md) | [Tiếng Bengal](../bn/README.md) | [Tiếng Bulgaria](../bg/README.md) | [Tiếng Myanmar (Myanmar)](../my/README.md) | [Tiếng Trung (Giản thể)](../zh-CN/README.md) | [Tiếng Trung (Phồn thể, Hồng Kông)](../zh-HK/README.md) | [Tiếng Trung (Phồn thể, Ma Cao)](../zh-MO/README.md) | [Tiếng Trung (Phồn thể, Đài Loan)](../zh-TW/README.md) | [Tiếng Croatia](../hr/README.md) | [Tiếng Séc](../cs/README.md) | [Tiếng Đan Mạch](../da/README.md) | [Tiếng Hà Lan](../nl/README.md) | [Tiếng Estonia](../et/README.md) | [Tiếng Phần Lan](../fi/README.md) | [Tiếng Pháp](../fr/README.md) | [Tiếng Đức](../de/README.md) | [Tiếng Hy Lạp](../el/README.md) | [Tiếng Do Thái](../he/README.md) | [Tiếng Hindi](../hi/README.md) | [Tiếng Hungary](../hu/README.md) | [Tiếng Indonesia](../id/README.md) | [Tiếng Ý](../it/README.md) | [Tiếng Nhật](../ja/README.md) | [Tiếng Kannada](../kn/README.md) | [Tiếng Khmer](../km/README.md) | [Tiếng Hàn](../ko/README.md) | [Tiếng Lithuania](../lt/README.md) | [Tiếng Mã Lai](../ms/README.md) | [Tiếng Malayalam](../ml/README.md) | [Tiếng Marathi](../mr/README.md) | [Tiếng Nepal](../ne/README.md) | [Tiếng Pidgin Nigeria](../pcm/README.md) | [Tiếng Na Uy](../no/README.md) | [Tiếng Ba Tư (Farsi)](../fa/README.md) | [Tiếng Ba Lan](../pl/README.md) | [Tiếng Bồ Đào Nha (Brazil)](../pt-BR/README.md) | [Tiếng Bồ Đào Nha (Bồ Đào Nha)](../pt-PT/README.md) | [Tiếng Punjab (Gurmukhi)](../pa/README.md) | [Tiếng Romania](../ro/README.md) | [Tiếng Nga](../ru/README.md) | [Tiếng Serbia (Chữ Kirin)](../sr/README.md) | [Tiếng Slovakia](../sk/README.md) | [Tiếng Slovenia](../sl/README.md) | [Tiếng Tây Ban Nha](../es/README.md) | [Tiếng Swahili](../sw/README.md) | [Tiếng Thụy Điển](../sv/README.md) | [Tiếng Tagalog (Tiếng Filipino)](../tl/README.md) | [Tiếng Tamil](../ta/README.md) | [Tiếng Telugu](../te/README.md) | [Tiếng Thái](../th/README.md) | [Tiếng Thổ Nhĩ Kỳ](../tr/README.md) | [Tiếng Ukraina](../uk/README.md) | [Tiếng Urdu](../ur/README.md) | [Tiếng Việt](./README.md)

> **Ưu tiên sao chép về máy?**
>
> Kho lưu trữ này bao gồm bản dịch sang hơn 50 ngôn ngữ, làm tăng đáng kể dung lượng tải xuống. Để sao chép mà không tải các bản dịch, hãy dùng sparse checkout:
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
> Cách này cung cấp mọi thứ bạn cần để hoàn thành khóa học với tốc độ tải xuống nhanh hơn nhiều.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Có gì mới trong azd hôm nay

> **Đường cơ sở xác thực mẫu (2026-12-10):** Bản phát hành lõi ổn định mới nhất là
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> Bản phát hành này thay đổi cách thay thế biến môi trường để giữ nguyên dấu ngoặc kép, dấu gạch chéo ngược,
> và ký tự xuống dòng trong Bicep/các tham số Terraform. Các quy trình hiện có nên chạy lại
> `azd pipeline config` và xem xét các thay đổi được tạo. Tính năng hỗ trợ nhà cung cấp tiện ích mở rộng mới
> `azd infra generate` vẫn ở trạng thái **bản xem trước**.
> Xem [bản ghi xác thực mẫu](examples/VALIDATION.md) để biết chính xác những gì đã
> được kiểm tra; việc xem xét bản phát hành không chứng minh rằng triển khai lên đám mây đã thành công.

### Ý nghĩa của các lần kiểm tra mẫu tháng 12 đối với việc học của bạn

Bắt đầu với [bốn mẫu ứng dụng cục bộ](examples/README.md), đã có
bằng chứng xác minh có ngày tháng dựa trên Azure. Các lệnh gọi kiểm kê bán lẻ và embedding
cũng đã đạt, nhưng quá trình triển khai bán lẻ đa khu vực hoàn chỉnh vẫn bị chặn;
các bộ chứa của ứng dụng chỉ là phần giữ chỗ, không phải ứng dụng đa tác nhân đang hoạt động.

Toàn bộ Bookworm [ảnh dev-container](docs/chapter-01-foundation/dev-containers.md)
được dựng thành công. Lệnh post-create mặc định gặp lỗi TLS với PyPI công khai trên mạng xác thực;
một mirror được xác minh chứng chỉ và chỉ định rõ đã hoàn tất thiết lập. Trong số mười
kho lưu trữ bên ngoài được ghim phiên bản, 11 trong 20 lượt kiểm tra bản dựng thành phần/đã hoàn tất và chín lượt
vẫn bị chặn. Các kết quả này không chứng nhận việc triển khai Azure bên ngoài.
Dùng [hướng dẫn học tập](resources/study-guide.md) để xem lộ trình thực hành và
[bản ghi xác thực](examples/VALIDATION.md) để xem bằng chứng và giới hạn chính xác.

> 📌 **Cập nhật Foundry GA (2026-11-09):** Gói **`microsoft.foundry` 1.0 đã được phát hành rộng rãi**, theo thông báo vào [ngày 5 tháng 11 năm 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Dùng **`azd >= 1.37.0`** và cài đặt gói bằng `azd ext install microsoft.foundry`. Làm theo [hướng dẫn về tác nhân được lưu trữ](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) để thiết lập, kiểm thử cục bộ và triển khai. Bản cập nhật này dựa trên hướng dẫn đã công bố, không phải triển khai Azure trực tiếp; việc gói đạt GA không có nghĩa là mọi tính năng tùy chọn, tiện ích mở rộng hoặc SDK đều đã được phát hành rộng rãi.

Azure Developer CLI hỗ trợ nhiều loại ứng dụng, bao gồm ứng dụng web, API và tác nhân AI, thông qua các máy chủ lưu trữ, mẫu và tiện ích mở rộng được hỗ trợ.

Điều này có ý nghĩa như sau:

- **Gói GA dành cho phát triển Foundry.** `microsoft.foundry` cài đặt bảy tiện ích mở rộng cốt lõi, bao gồm tác nhân, dự án và Agent Inspector. Mã tác nhân và cài đặt triển khai luôn đi cùng nhau trong `azure.yaml`.
- **Kiểm thử cục bộ rồi triển khai mã của bạn.** Dùng `azd ai agent init --deploy-mode code`, `azd provision`, và `azd ai agent run` để kiểm tra các yêu cầu và phản hồi cục bộ. Sau đó dùng `azd deploy` để dựng từ xa trong Foundry mà không cần dựng bộ chứa cục bộ.
- **Đo lường chất lượng riêng biệt.** Cài đặt **`azure.ai.evaluations`** cho `azd ai eval generate`, `init`, và `run start`; tính năng này không nằm trong gói. Lưu các tập dữ liệu và bộ tiêu chí đã được xem xét cùng với mã của bạn. Các dự án cũ nên làm theo [hướng dẫn di chuyển về đánh giá và tối ưu hóa](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Tái sử dụng cấu hình trong CI/CD.** Sau khi `azd up`thành công, hãy cấu hình quy trình bằng `azd pipeline config`. Cài đặt gói trên trình chạy và giữ lại các thiết lập xác thực cũng như môi trường đã tạo.
- **Những cải tiến thường nhật mượt mà hơn.** Các bản phát hành gần đây giúp `azd init` có thể chạy lặp lại an toàn (mà không gây tác dụng phụ), tự động `azd auth login` xóa mã thông báo cũ và bổ sung lời nhắc thân thiện khi `azd tool` thiết lập lần đầu.
- **Quy trình cốt lõi vẫn không thay đổi.** Dù bạn triển khai ứng dụng việc cần làm, vi dịch vụ hay giải pháp AI đa tác nhân, các lệnh vẫn giống nhau.

> **Lưu ý dành cho người dùng Aspire:** Microsoft hiện gọi sản phẩm đơn giản là **Aspire** (trước đây là “.NET Aspire”). Khả năng hỗ trợ Aspire của azd không thay đổi—chỉ có tên gọi được cập nhật.

Nếu bạn đã từng dùng azd, hỗ trợ AI là phần mở rộng tự nhiên—không phải công cụ riêng hay lộ trình nâng cao. Nếu bạn mới bắt đầu, bạn sẽ học một quy trình dùng được cho mọi thứ.

---

## 🚀 Azure Developer CLI là gì (azd)?

**Azure Developer CLI (azd)** là một công cụ dòng lệnh thân thiện với nhà phát triển, giúp đơn giản hóa việc triển khai ứng dụng lên Azure. Thay vì tạo và kết nối thủ công hàng chục tài nguyên Azure, bạn có thể triển khai toàn bộ ứng dụng chỉ bằng một lệnh.

### Điều kỳ diệu của `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

Mẫu cung cấp cấu hình ứng dụng và cơ sở hạ tầng. Để triển khai thành công, vẫn cần các dịch vụ được hỗ trợ,/mô hình, hạn mức và quyền đầy đủ, đầu vào chính xác, cũng như xác minh ứng dụng đã triển khai. `azd up` không tự động khiến mẫu trở nên an toàn, tuân thủ hoặc sẵn sàng cho môi trường sản xuất.

---

## ❓ Azure Developer CLI và Azure CLI: Khác nhau thế nào?

Đây là câu hỏi phổ biến nhất mà người mới bắt đầu thường đặt ra. Câu trả lời đơn giản là:

| Tính năng | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Mục đích** | Quản lý từng tài nguyên Azure | Triển khai toàn bộ ứng dụng |
| **Cách tiếp cận** | Tập trung vào cơ sở hạ tầng | Tập trung vào ứng dụng |
| **Ví dụ** | `az webapp create --name myapp...` | `azd up` |
| **Đường cong học tập** | Cần hiểu các dịch vụ Azure | Chỉ cần hiểu ứng dụng của bạn |
| **Phù hợp nhất với** | DevOps, cơ sở hạ tầng | Nhà phát triển, tạo nguyên mẫu |

### Ví dụ so sánh đơn giản

- **Azure CLI** giống như có đầy đủ dụng cụ để xây nhà—búa, cưa, đinh. Bạn có thể xây bất cứ thứ gì, nhưng cần biết về xây dựng.
- **Azure Developer CLI** giống như thuê nhà thầu—bạn mô tả điều mình muốn, còn họ lo việc xây dựng.

### Khi nào nên dùng từng công cụ

| Tình huống | Dùng công cụ này |
|----------|----------|
| “Tôi muốn triển khai ứng dụng web thật nhanh” | `azd up` |
| “Tôi chỉ cần tạo một tài khoản lưu trữ” | `az storage account create` |
| “Tôi đang xây dựng một ứng dụng AI hoàn chỉnh” | `azd init --template azure-search-openai-demo` |
| “Tôi cần gỡ lỗi một tài nguyên Azure cụ thể” | `az resource show` |
| “Tôi muốn triển khai vào môi trường sản xuất đã cấu hình” | Hãy xem xét cấu hình, quyền truy cập, chi phí và các điều kiện vận hành trước khi `azd up --environment production` |

### Chúng hoạt động cùng nhau!

AZD và Azure CLI có cấu hình và cơ chế xác thực riêng. Dùng `azd auth login` cho AZD và `az login` khi hook hoặc lệnh chẩn đoán yêu cầu rõ ràng Azure CLI. Bạn có thể dùng cả hai:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Tìm mẫu trong Awesome AZD

Đừng bắt đầu từ con số không! **Awesome AZD** là bộ sưu tập mẫu sẵn sàng triển khai do cộng đồng đóng góp:

| Tài nguyên | Mô tả |
|----------|-------------|
| 🔗 [**Thư viện Awesome AZD**](https://azure.github.io/awesome-azd/) | Duyệt hơn 200 mẫu với tính năng triển khai chỉ bằng một cú nhấp |
| 🔗 [**Gửi mẫu**](https://github.com/Azure/awesome-azd/issues) | Đóng góp mẫu của riêng bạn cho cộng đồng |
| 🔗 [**Kho lưu trữ GitHub**](https://github.com/Azure/awesome-azd) | Đánh dấu sao và khám phá mã nguồn |

### Các mẫu AI phổ biến từ Awesome AZD

Chọn một mẫu trong thư mục riêng, trống; các lệnh bên dưới là những lựa chọn thay thế. Phần `.` ở cuối sẽ khởi tạo thư mục đó.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Bắt đầu trong 3 bước

Trước khi bắt đầu, hãy đảm bảo máy của bạn sẵn sàng cho mẫu muốn triển khai:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Nếu bất kỳ bước kiểm tra bắt buộc nào không đạt, hãy khắc phục trước rồi tiếp tục bắt đầu nhanh.

### Bước 1: Cài đặt AZD (2 phút)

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

### Bước 2: Xác thực cho AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Nếu bạn không chắc cần lựa chọn nào, hãy làm theo quy trình thiết lập đầy đủ trong [Cài đặt và thiết lập](docs/chapter-01-foundation/installation.md#authentication-setup).

### Bước 3: Triển khai ứng dụng đầu tiên

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Mong đợi: HTTP 200 với `"status": "healthy"`. Thông báo hoàn tất triển khai
không đủ để chứng minh ứng dụng hoạt động. Phiên bản cũ của `todo-nodejs-mongo`
mẫu đã được lưu trữ; hãy dùng mẫu cục bộ được duy trì để bắt đầu nhanh.

### Dọn dẹp (Đừng quên!)

```bash
# Review the resources before confirming their removal
azd down
```

Chạy lệnh dọn dẹp từ thư mục mẫu đã chọn và kiểm tra chính xác môi trường
cùng nhóm tài nguyên trước khi xác nhận. Xác minh việc xóa trong Azure; gửi yêu cầu
xóa không có nghĩa là đã xóa xong. Các tài nguyên Foundry được dùng lại và các bản
triển khai ARM cho ngành bán lẻ cần được [kiểm tra dọn dẹp riêng](examples/README.md#cleanup).
Không đưa thông tin xác thực, mã định danh tài khoản riêng tư/và dữ liệu kết xuất môi trường
vào các commit, issue và pull request.

---

## 📚 Cách sử dụng khóa học này

Khóa học này được thiết kế để **học tập theo từng bước** - hãy bắt đầu ở mức độ phù hợp với bạn rồi tiến dần lên:

| Kinh nghiệm của bạn | Bắt đầu tại đây |
|-----------------|------------|
| **Mới hoàn toàn với Azure** | [Chương 1: Nền tảng](#-chapter-1-foundation--quick-start) |
| **Đã biết Azure, mới với AZD** | [Chương 1: Nền tảng](#-chapter-1-foundation--quick-start) |
| **Muốn triển khai ứng dụng AI** | [Chương 2: Phát triển ưu tiên AI](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Muốn thực hành trực tiếp** | [🎓 Hội thảo tương tác](workshop/README.md) - bài thực hành có hướng dẫn, kéo dài 3-4 giờ |
| **Cần các mô hình cho môi trường production** | [Chương 8: Production và doanh nghiệp](#-chapter-8-production--enterprise-patterns) |

### Thiết lập nhanh

1. **Tạo fork kho lưu trữ này**: [![Fork trên GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Sao chép kho lưu trữ**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Nhận trợ giúp**: [Cộng đồng Azure Discord](https://discord.com/invite/ByRwuEEgH4)

> **Muốn sao chép về máy cục bộ?**

> Kho lưu trữ này bao gồm hơn 50 bản dịch ngôn ngữ, làm tăng đáng kể dung lượng tải xuống. Để sao chép mà không tải các bản dịch, hãy dùng sparse checkout:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Cách này cung cấp mọi thứ bạn cần để hoàn thành khóa học với tốc độ tải xuống nhanh hơn nhiều.


## Tổng quan khóa học

Thành thạo Azure Developer CLI (azd) thông qua các chương được cấu trúc để hỗ trợ học tập theo từng bước. **Đặc biệt tập trung vào triển khai ứng dụng AI với khả năng tích hợp Microsoft Foundry.**

### Vì sao khóa học này thiết yếu đối với các nhà phát triển hiện đại

Các nhà phát triển triển khai khối lượng công việc AI thường cần hướng dẫn về:
- Kiến trúc AI phức tạp gồm nhiều dịch vụ
- Các phương pháp hay nhất để triển khai AI trong môi trường production  
- Tích hợp và cấu hình dịch vụ Azure AI
- Tối ưu chi phí cho khối lượng công việc AI
- Khắc phục sự cố triển khai đặc thù của AI

### Mục tiêu học tập

Sau khi hoàn thành khóa học có cấu trúc này, bạn sẽ có thể:
- **Nắm vững các kiến thức cơ bản về AZD**: Các khái niệm cốt lõi, cài đặt và cấu hình
- **Triển khai ứng dụng AI**: Sử dụng AZD với các dịch vụ Microsoft Foundry
- **Triển khai Infrastructure as Code**: Quản lý tài nguyên Azure bằng mẫu Bicep
- **Khắc phục sự cố triển khai**: Giải quyết các sự cố thường gặp và gỡ lỗi
- **Tối ưu cho môi trường production**: Bảo mật, mở rộng quy mô, giám sát và quản lý chi phí
- **Xây dựng giải pháp đa tác tử**: Triển khai kiến trúc AI phức tạp

## Trước khi bắt đầu: Tài khoản, quyền truy cập và các giả định

Trước khi bắt đầu Chương 1, hãy đảm bảo bạn đã chuẩn bị những điều sau. Các bước cài đặt ở phần sau của hướng dẫn này giả định rằng những yêu cầu cơ bản này đã được đáp ứng.

- **Đăng ký Azure**: Bạn có thể dùng đăng ký hiện có từ nơi làm việc hoặc tài khoản cá nhân, hoặc tạo [bản dùng thử miễn phí](https://aka.ms/azurefreetrial) để bắt đầu.
- **Quyền tạo tài nguyên Azure**: Với hầu hết bài thực hành, bạn cần có ít nhất quyền **Contributor** trên đăng ký hoặc nhóm tài nguyên mục tiêu. Một số chương cũng có thể giả định bạn có thể tạo nhóm tài nguyên, danh tính được quản lý và phân công RBAC.
- [**Tài khoản GitHub**](https://github.com): Tài khoản này hữu ích để tạo fork kho lưu trữ, theo dõi các thay đổi của riêng bạn và sử dụng GitHub Codespaces cho hội thảo.
- **Điều kiện tiên quyết về môi trường chạy mẫu**: Một số mẫu cần các công cụ cục bộ như Node.js, Python, Java hoặc Docker. Hãy chạy trình xác thực thiết lập trước khi bắt đầu để sớm phát hiện các công cụ còn thiếu.
- **Kiến thức cơ bản về thiết bị đầu cuối**: Bạn không cần phải là chuyên gia, nhưng nên thoải mái chạy các lệnh như `git clone`, `azd auth login`, và `azd up`.

> **Làm việc với đăng ký doanh nghiệp?**
> Nếu môi trường Azure của bạn do quản trị viên quản lý, hãy xác nhận trước rằng bạn có thể triển khai tài nguyên trong đăng ký hoặc nhóm tài nguyên dự định sử dụng. Nếu không, hãy yêu cầu đăng ký sandbox hoặc quyền Contributor trước khi bắt đầu.

> **Mới sử dụng Azure?**
> Bắt đầu với bản dùng thử Azure hoặc đăng ký trả phí theo mức sử dụng của riêng bạn tại https://aka.ms/azurefreetrial để có thể hoàn thành các bài thực hành từ đầu đến cuối mà không phải chờ phê duyệt cấp tenant.

## 🗺️ Lộ trình khóa học: Điều hướng nhanh theo chương

Mỗi chương có README riêng gồm mục tiêu học tập, hướng dẫn bắt đầu nhanh và bài thực hành:

| Chương | Chủ đề | Bài học | Thời lượng | Độ phức tạp |
|---------|-------|---------|----------|------------|
| **[Chương 1: Nền tảng](docs/chapter-01-foundation/README.md)** | Bắt đầu | [Kiến thức AZD cơ bản](docs/chapter-01-foundation/azd-basics.md) &#124; [Cài đặt](docs/chapter-01-foundation/installation.md) &#124; [Dự án đầu tiên](docs/chapter-01-foundation/first-project.md) | 30-45 phút | ⭐ |
| **[Chương 2: Phát triển AI](docs/chapter-02-ai-development/README.md)** | Ứng dụng ưu tiên AI | [Tích hợp Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [Tác tử AI](docs/chapter-02-ai-development/agents.md) &#124; [Triển khai mô hình](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Hội thảo](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1-2 giờ | ⭐⭐ |
| **[Chương 3: Cấu hình](docs/chapter-03-configuration/README.md)** | Xác thực và bảo mật | [Cấu hình](docs/chapter-03-configuration/configuration.md) &#124; [Xác thực và bảo mật](docs/chapter-03-configuration/authsecurity.md) | 45-60 phút | ⭐⭐ |
| **[Chương 4: Cơ sở hạ tầng](docs/chapter-04-infrastructure/README.md)** | IaC và triển khai | [Hướng dẫn triển khai](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Cấp phát tài nguyên](docs/chapter-04-infrastructure/provisioning.md) | 1-1.5 giờ | ⭐⭐⭐ |
| **[Chương 5: Đa tác tử](docs/chapter-05-multi-agent/README.md)** | Giải pháp tác tử AI | [Tình huống bán lẻ](examples/retail-scenario.md) &#124; [Các mô hình điều phối](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2-3 giờ | ⭐⭐⭐⭐ |
| **[Chương 6: Trước khi triển khai](docs/chapter-06-pre-deployment/README.md)** | Lập kế hoạch và xác thực | [Kiểm tra trước khi triển khai](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Lập kế hoạch dung lượng](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [Lựa chọn SKU](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 giờ | ⭐⭐ |
| **[Chương 7: Khắc phục sự cố](docs/chapter-07-troubleshooting/README.md)** | Gỡ lỗi và sửa lỗi | [Sự cố thường gặp](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Gỡ lỗi](docs/chapter-07-troubleshooting/debugging.md) &#124; [Sự cố AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1-1.5 giờ | ⭐⭐ |
| **[Chương 8: Production](docs/chapter-08-production/README.md)** | Các mô hình doanh nghiệp | [Thực tiễn production](docs/chapter-08-production/production-ai-practices.md) | 2-3 giờ | ⭐⭐⭐⭐ |
| **[🎓 Hội thảo](workshop/README.md)** | Bài thực hành | [Giới thiệu](workshop/docs/instructions/0-Introduction.md) &#124; [Lựa chọn](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Xác thực](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Phân tích cấu trúc](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Cấu hình](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Tùy chỉnh](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Tháo dỡ](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Tổng kết](workshop/docs/instructions/7-Wrap-up.md) | 3-4 giờ | ⭐⭐ |

**Tổng thời lượng khóa học:** ~10-14 giờ | **Tiến trình kỹ năng:** Người mới bắt đầu → Sẵn sàng cho production

---

## 📚 Các chương học tập

*Chọn lộ trình học dựa trên kinh nghiệm và mục tiêu của bạn*

### 🚀 Chương 1: Nền tảng và bắt đầu nhanh
**Điều kiện tiên quyết**: Đăng ký Azure, kiến thức cơ bản về dòng lệnh  
**Thời lượng**: 30-45 phút  
**Độ phức tạp**: ⭐

#### Bạn sẽ học được gì
- Tìm hiểu các kiến thức cơ bản về Azure Developer CLI
- Cài đặt AZD trên nền tảng của bạn
- Lần triển khai đầu tiên thành công

#### Tài liệu học tập
- **🎯 Bắt đầu tại đây**: [Azure Developer CLI là gì?](#-what-is-azure-developer-cli-azd)
- **📖 Lý thuyết**: [Kiến thức AZD cơ bản](docs/chapter-01-foundation/azd-basics.md) - Các khái niệm và thuật ngữ cốt lõi
- **⚙Thiết lập**: [Cài đặt và thiết lập](docs/chapter-01-foundation/installation.md) - Hướng dẫn theo từng nền tảng
- **🛠Thực hành**: [Dự án đầu tiên của bạn](docs/chapter-01-foundation/first-project.md) - Hướng dẫn từng bước
- **📋 Tham khảo nhanh**: [Bảng tra cứu lệnh](resources/cheat-sheet.md)

#### Bài tập thực hành
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 Kết quả chương học**: Triển khai thành công một ứng dụng web đơn giản lên Azure bằng AZD

**✅ Xác thực thành công:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 Thời gian đầu tư:** 30-45 phút  
**📈 Trình độ kỹ năng sau khi học:** Có thể tự triển khai các ứng dụng cơ bản

---

### 🤖 Chương 2: Phát triển ưu tiên AI (Đề xuất cho nhà phát triển AI)
**Điều kiện tiên quyết**: Đã hoàn thành Chương 1  
**Thời lượng**: 1-2 giờ  
**Độ phức tạp**: ⭐⭐

#### Bạn sẽ học được gì
- Tích hợp Microsoft Foundry với AZD
- Triển khai ứng dụng sử dụng AI
- Tìm hiểu cấu hình dịch vụ AI

#### Tài liệu học tập
- **🎯 Bắt đầu tại đây**: [Tích hợp Microsoft Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 Tác tử AI**: [Hướng dẫn về tác tử AI](docs/chapter-02-ai-development/agents.md) - Triển khai tác tử thông minh bằng AZD
- **📖 Các mô hình**: [Triển khai mô hình AI](docs/chapter-02-ai-development/ai-model-deployment.md) - Triển khai và quản lý mô hình AI
- **🛠Hội thảo**: [Phòng thực hành AI](docs/chapter-02-ai-development/ai-workshop-lab.md) - Chuẩn bị các giải pháp AI để dùng với AZD
- **🎥 Hướng dẫn tương tác**: [Tài liệu hội thảo](workshop/README.md) - Học tập trên trình duyệt với MkDocs * Môi trường DevContainer
- **📋 Mẫu**: [Mẫu Microsoft Foundry](#featured-microsoft-foundry-templates)
- **📝 Ví dụ**: [Ví dụ triển khai AZD](examples/README.md)

#### Bài tập thực hành
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Kết quả chương học**: Triển khai và cấu hình ứng dụng trò chuyện sử dụng AI với khả năng RAG

**✅ Xác thực thành công:**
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

**📊 Thời gian đầu tư:** 1-2 giờ  
**📈 Trình độ kỹ năng sau khi học:** Có thể triển khai ứng dụng AI phục vụ học tập và xác định các yêu cầu bổ sung để sẵn sàng cho production
**💰 Nhận thức về chi phí:** Nắm được $80-150/chi phí phát triển mỗi tháng, $300-3500/chi phí production mỗi tháng

#### 💰 Các cân nhắc về chi phí khi triển khai AI

**Môi trường phát triển (Ước tính $80-150/tháng):**
- Mô hình Microsoft Foundry (Thanh toán theo mức sử dụng): $0-50/tháng (dựa trên mức sử dụng token)
- AI Search (Bậc Basic): $75/tháng
- Container Apps (Mức tiêu thụ): $0-20/tháng
- Lưu trữ (Standard): $1-5/tháng

**Môi trường production (Ước tính $300-3,500+/tháng):**
- Mô hình Microsoft Foundry (PTU để đảm bảo hiệu suất ổn định): $3,000+/tháng HOẶC thanh toán theo mức sử dụng với lưu lượng lớn
- AI Search (Bậc Standard): $250/tháng
- Container Apps (Dành riêng): $50-100/tháng
- Application Insights: $5-50/tháng
- Lưu trữ (Premium): $10-50/tháng

**💡 Mẹo tối ưu chi phí:**
- Kiểm tra giá suy luận mô hình và khoản tín dụng áp dụng cho tài khoản; Azure OpenAI không có hạn mức miễn phí chung 50.000 token mỗi tháng
- Chạy `azd down` để xóa tài nguyên khi không còn cần thiết, sau khi kiểm tra môi trường đã chọn
- Bắt đầu với hình thức thanh toán theo mức tiêu thụ, chỉ nâng cấp lên PTU cho môi trường production
- Dùng `azd provision --preview` để kiểm tra cơ sở hạ tầng dự kiến, sau đó tính giá các tài nguyên thu được bằng Azure Pricing Calculator
- Bật tự động mở rộng: chỉ trả phí cho mức sử dụng thực tế

**Giám sát chi phí:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Chương 3: Cấu hình và xác thực
**Điều kiện tiên quyết**: Đã hoàn thành Chương 1  
**Thời lượng**: 45-60 phút  
**Độ phức tạp**: ⭐⭐

#### Bạn sẽ học được gì
- Cấu hình và quản lý môi trường
- Các phương pháp hay nhất về xác thực và bảo mật
- Đặt tên và tổ chức tài nguyên

#### Tài nguyên học tập
- **📖 Cấu hình**: [Hướng dẫn cấu hình](docs/chapter-03-configuration/configuration.md) - Thiết lập môi trường
- **🔐 Bảo mật**: [Các mẫu xác thực và danh tính được quản lý](docs/chapter-03-configuration/authsecurity.md) - Các mẫu xác thực
- **📝 Ví dụ**: [Ví dụ ứng dụng cơ sở dữ liệu](examples/database-app/README.md) - Ví dụ AZD về cơ sở dữ liệu

#### Bài tập thực hành
- Cấu hình nhiều môi trường (dev, staging, prod)
- Thiết lập xác thực bằng danh tính được quản lý
- Triển khai cấu hình riêng cho từng môi trường

**💡 Kết quả chương**: Quản lý nhiều môi trường với xác thực và bảo mật phù hợp

---

### 🏗️ Chương 4: Hạ tầng dưới dạng mã và triển khai
**Điều kiện tiên quyết**: Đã hoàn thành các chương 1–3  
**Thời lượng**: 1–1,5 giờ  
**Độ phức tạp**: ⭐⭐⭐

#### Bạn sẽ học được gì
- Các mẫu triển khai nâng cao
- Hạ tầng dưới dạng mã với Bicep
- Chiến lược cấp phát tài nguyên

#### Tài nguyên học tập
- **📖 Triển khai**: [Hướng dẫn triển khai](docs/chapter-04-infrastructure/deployment-guide.md) - Quy trình hoàn chỉnh
- **🏗️ Cấp phát**: [Cấp phát tài nguyên](docs/chapter-04-infrastructure/provisioning.md) - Quản lý tài nguyên Azure
- **📝 Ví dụ**: [Ví dụ ứng dụng Container](../../examples/container-app) - Triển khai ứng dụng đóng gói trong container

#### Bài tập thực hành
- Tạo mẫu Bicep tùy chỉnh
- Triển khai ứng dụng đa dịch vụ
- Triển khai chiến lược blue-green

**💡 Kết quả chương**: Triển khai ứng dụng đa dịch vụ phức tạp bằng các mẫu hạ tầng tùy chỉnh

---

### 🎯 Chương 5: Giải pháp AI đa tác tử (Nâng cao)
**Điều kiện tiên quyết**: Đã hoàn thành các chương 1–2  
**Thời lượng**: 2–3 giờ  
**Độ phức tạp**: ⭐⭐⭐⭐

#### Bạn sẽ học được gì
- Các mẫu kiến trúc đa tác tử
- Điều phối và phối hợp tác tử
- Triển khai AI sẵn sàng cho môi trường production

#### Tài nguyên học tập
- **🤖 Thiết kế nổi bật**: [Giải pháp đa tác tử cho bán lẻ](examples/retail-scenario.md) - Bản thiết kế kiến trúc, không phải ứng dụng hoàn chỉnh
- **🛠️ Mẫu ARM**: [Gói mẫu ARM](../../examples/retail-multiagent-arm-template) - Khung hạ tầng; xem xét điều kiện tiên quyết và các thành phần ứng dụng còn thiếu
- **📖 Kiến trúc**: [Các mẫu phối hợp đa tác tử](docs/chapter-06-pre-deployment/coordination-patterns.md) - Các mẫu

#### Bài tập thực hành
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Kết quả chương**: Hiểu thiết kế đa tác tử và xác định công việc triển khai, xác thực và vận hành cần thực hiện ngoài khung hạ tầng

---

### 🔍 Chương 6: Xác thực và lập kế hoạch trước khi triển khai
**Điều kiện tiên quyết**: Đã hoàn thành chương 4  
**Thời lượng**: 1 giờ  
**Độ phức tạp**: ⭐⭐

#### Bạn sẽ học được gì
- Lập kế hoạch dung lượng và xác thực tài nguyên
- Chiến lược chọn SKU
- Kiểm tra trước khi triển khai và tự động hóa

#### Tài nguyên học tập
- **📊 Lập kế hoạch**: [Lập kế hoạch dung lượng](docs/chapter-06-pre-deployment/capacity-planning.md) - Xác thực tài nguyên
- **💰 Lựa chọn**: [Lựa chọn SKU](docs/chapter-06-pre-deployment/sku-selection.md) - Lựa chọn tiết kiệm chi phí
- **✅ Xác thực**: [Kiểm tra trước khi triển khai](docs/chapter-06-pre-deployment/preflight-checks.md) - Tập lệnh tự động

#### Bài tập thực hành
- Chạy tập lệnh xác thực dung lượng
- Tối ưu lựa chọn SKU để giảm chi phí
- Triển khai các bước kiểm tra tự động trước khi triển khai

**💡 Kết quả chương**: Xác thực và tối ưu hóa các triển khai trước khi thực hiện

---

### 🚨 Chương 7: Khắc phục sự cố và gỡ lỗi
**Điều kiện tiên quyết**: Đã hoàn thành bất kỳ chương triển khai nào  
**Thời lượng**: 1–1,5 giờ  
**Độ phức tạp**: ⭐⭐

#### Bạn sẽ học được gì
- Các phương pháp gỡ lỗi có hệ thống
- Các sự cố thường gặp và giải pháp
- Khắc phục sự cố dành riêng cho AI

#### Tài nguyên học tập
- **🔧 Sự cố thường gặp**: [Sự cố thường gặp](docs/chapter-07-troubleshooting/common-issues.md) - Câu hỏi thường gặp và giải pháp
- **🕵️ Gỡ lỗi**: [Hướng dẫn gỡ lỗi](docs/chapter-07-troubleshooting/debugging.md) - Chiến lược từng bước
- **🤖 Sự cố AI**: [Khắc phục sự cố dành riêng cho AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Sự cố dịch vụ AI

#### Bài tập thực hành
- Chẩn đoán lỗi triển khai
- Khắc phục sự cố xác thực
- Gỡ lỗi kết nối dịch vụ AI

**💡 Kết quả chương**: Tự chẩn đoán và khắc phục các sự cố triển khai thường gặp

---

### 🏢 Chương 8: Các mẫu production và doanh nghiệp
**Điều kiện tiên quyết**: Đã hoàn thành các chương 1–4  
**Thời lượng**: 2–3 giờ  
**Độ phức tạp**: ⭐⭐⭐⭐

#### Bạn sẽ học được gì
- Chiến lược triển khai production
- Các mẫu bảo mật doanh nghiệp
- Giám sát và tối ưu chi phí

#### Tài nguyên học tập
- **🏭 Production**: [Các phương pháp hay nhất về AI trong production](docs/chapter-08-production/production-ai-practices.md) - Các mẫu doanh nghiệp
- **📝 Ví dụ**: [Ví dụ về microservices](../../examples/microservices) - Kiến trúc phức tạp
- **📊 Giám sát**: [Tích hợp Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - Giám sát

#### Bài tập thực hành
- Triển khai các mẫu bảo mật doanh nghiệp
- Thiết lập giám sát toàn diện
- Triển khai lên production với cơ chế quản trị phù hợp

**💡 Kết quả chương**: Triển khai ứng dụng sẵn sàng cho doanh nghiệp với đầy đủ khả năng production

---

## 🎓 Tổng quan hội thảo: Trải nghiệm học tập thực hành

> **⚠️ TRẠNG THÁI HỘI THẢO: Đang phát triển**  
> Tài liệu hội thảo hiện đang được phát triển và hoàn thiện. Các mô-đun cốt lõi đã hoạt động, nhưng một số phần nâng cao chưa hoàn chỉnh. Chúng tôi đang tích cực hoàn thiện toàn bộ nội dung. [Theo dõi tiến độ →](workshop/README.md)

### Tài liệu hội thảo tương tác
**Học tập thực hành toàn diện với các công cụ trên trình duyệt và bài tập có hướng dẫn**

Tài liệu hội thảo của chúng tôi mang đến trải nghiệm học tập có cấu trúc và tương tác, bổ trợ cho chương trình học theo chương ở trên. Hội thảo được thiết kế để phục vụ cả việc tự học theo tiến độ riêng lẫn các buổi học do giảng viên hướng dẫn.

#### 🛠️ Tính năng của hội thảo
- **Giao diện trên trình duyệt**: Hội thảo hoàn chỉnh chạy trên MkDocs, có tính năng tìm kiếm, sao chép và giao diện chủ đề
- **Tích hợp GitHub Codespaces**: Thiết lập môi trường phát triển chỉ bằng một cú nhấp
- **Lộ trình học tập có cấu trúc**: Bài tập có hướng dẫn gồm 8 mô-đun (Tổng thời lượng 3–4 giờ)
- **Phương pháp học tập theo từng bước**: Giới thiệu → Lựa chọn → Xác thực → Phân tích cấu trúc → Cấu hình → Tùy chỉnh → Dọn dẹp → Tổng kết
- **Môi trường DevContainer tương tác**: Công cụ và phần phụ thuộc được cấu hình sẵn

#### 📚 Cấu trúc mô-đun hội thảo
Hội thảo áp dụng **phương pháp học tập tiến bộ gồm 8 mô-đun** giúp bạn đi từ khám phá đến thành thạo triển khai:

| Mô-đun | Chủ đề | Nội dung thực hiện | Thời lượng |
|--------|-------|----------------|----------|
| **0. Giới thiệu** | Tổng quan hội thảo | Tìm hiểu mục tiêu học tập, điều kiện tiên quyết và cấu trúc hội thảo | 15 phút |
| **1. Lựa chọn** | Khám phá mẫu | Khám phá các mẫu AZD và chọn mẫu AI phù hợp với tình huống của bạn | 20 phút |
| **2. Xác thực** | Triển khai và xác minh | Triển khai mẫu bằng `azd up` và xác thực rằng hạ tầng hoạt động bình thường | 30 phút |
| **3. Phân tích cấu trúc** | Tìm hiểu cấu trúc | Dùng GitHub Copilot để khám phá kiến trúc mẫu, các tệp Bicep và cách tổ chức mã | 30 phút |
| **4. Cấu hình** | Tìm hiểu sâu về azure.yaml | Nắm vững `azure.yaml` cấu hình, các hook trong vòng đời và biến môi trường | 30 phút |
| **5. Tùy chỉnh** | Biến mẫu thành của bạn | Bật AI Search, tính năng truy vết, đánh giá và tùy chỉnh cho tình huống của bạn | 45 phút |
| **6. Dọn dẹp** | Dọn dẹp | Hủy cấp phát tài nguyên một cách an toàn bằng `azd down --purge` | 15 phút |
| **7. Tổng kết** | Các bước tiếp theo | Ôn lại những gì đã hoàn thành, các khái niệm chính và tiếp tục hành trình học tập | 15 phút |

**Quy trình hội thảo:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Bắt đầu với hội thảo
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Kết quả học tập của hội thảo
Sau khi hoàn thành hội thảo, người tham gia sẽ có thể:
- **Triển khai ứng dụng AI production**: Sử dụng AZD với các dịch vụ Microsoft Foundry
- **Thành thạo kiến trúc đa tác tử**: Triển khai các giải pháp tác tử AI phối hợp với nhau
- **Áp dụng các phương pháp hay nhất về bảo mật**: Cấu hình xác thực và kiểm soát truy cập
- **Tối ưu hóa khả năng mở rộng**: Thiết kế các triển khai tiết kiệm chi phí và hiệu năng cao
- **Khắc phục sự cố triển khai**: Tự khắc phục các sự cố thường gặp

#### 📖 Tài nguyên hội thảo
- **🎥 Hướng dẫn tương tác**: [Tài liệu hội thảo](workshop/README.md) - Môi trường học tập trên trình duyệt
- **📋 Hướng dẫn theo từng mô-đun**:
  - [0. Giới thiệu](workshop/docs/instructions/0-Introduction.md) - Tổng quan và mục tiêu hội thảo
  - [1. Lựa chọn](workshop/docs/instructions/1-Select-AI-Template.md) - Tìm và chọn mẫu AI
  - [2. Xác thực](workshop/docs/instructions/2-Validate-AI-Template.md) - Triển khai và xác minh mẫu
  - [3. Phân tích cấu trúc](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Khám phá kiến trúc mẫu
  - [4. Cấu hình](workshop/docs/instructions/4-Configure-AI-Template.md) - Nắm vững azure.yaml
  - [5. Tùy chỉnh](workshop/docs/instructions/5-Customize-AI-Template.md) - Tùy chỉnh cho tình huống của bạn
  - [6. Dọn dẹp](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Dọn dẹp tài nguyên
  - [7. Tổng kết](workshop/docs/instructions/7-Wrap-up.md) - Ôn tập và các bước tiếp theo
- **🛠️ Phòng thực hành hội thảo AI**: [Phòng thực hành hội thảo AI](docs/chapter-02-ai-development/ai-workshop-lab.md) - Bài tập tập trung vào AI
- **💡 Bắt đầu nhanh**: [Hướng dẫn thiết lập hội thảo](workshop/README.md#browser-based-guide) - Cấu hình môi trường

**Phù hợp cho**: Đào tạo doanh nghiệp, khóa học đại học, tự học theo tiến độ riêng và chương trình đào tạo chuyên sâu dành cho nhà phát triển.

---

## 📖 Tìm hiểu sâu: Các khả năng của AZD

Ngoài những kiến thức cơ bản, AZD còn cung cấp các tính năng mạnh mẽ cho việc triển khai production:

- **Triển khai dựa trên mẫu** - Sử dụng các mẫu dựng sẵn cho những mô hình ứng dụng phổ biến
- **Hạ tầng dưới dạng mã** - Quản lý tài nguyên Azure bằng Bicep hoặc Terraform  
- **Quy trình tích hợp** - Cấp phát, triển khai và giám sát ứng dụng liền mạch
- **Thân thiện với nhà phát triển** - Tối ưu hóa năng suất và trải nghiệm của nhà phát triển

### **AZD + Microsoft Foundry: Lựa chọn hoàn hảo cho triển khai AI**

**Vì sao nên dùng AZD cho giải pháp AI?** AZD giải quyết những thách thức hàng đầu mà các nhà phát triển AI gặp phải:

- **Mẫu sẵn sàng cho AI** - Các mẫu cấu hình sẵn cho Microsoft Foundry Models, Azure AI Services và khối lượng công việc ML
- **Triển khai AI an toàn** - Các mẫu bảo mật tích hợp cho dịch vụ AI, khóa API và điểm cuối mô hình  
- **Các mẫu AI production** - Các phương pháp hay nhất để triển khai ứng dụng AI có khả năng mở rộng và tiết kiệm chi phí
- **Quy trình AI đầu cuối** - Từ phát triển mô hình đến triển khai production với cơ chế giám sát phù hợp
- **Tối ưu chi phí** - Chiến lược phân bổ và mở rộng tài nguyên thông minh cho khối lượng công việc AI
- **Tích hợp Microsoft Foundry** - Kết nối liền mạch với danh mục mô hình và các điểm cuối của Microsoft Foundry

---

## 🎯 Thư viện mẫu và ví dụ

### Nổi bật: Các mẫu Microsoft Foundry
**Bắt đầu tại đây nếu bạn đang triển khai ứng dụng AI!**

> **Lưu ý:** Các mẫu này minh họa nhiều mô hình AI khác nhau. Một số là Azure Samples bên ngoài, số khác được triển khai cục bộ.

| Mẫu | Chương | Độ phức tạp | Dịch vụ | Loại |
|----------|---------|------------|----------|------|
| [**Bắt đầu với trò chuyện AI**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Chương 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Bên ngoài |
| [**Bắt đầu với tác tử AI**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Chương 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Bên ngoài |
| [**Bản trình diễn Azure Search + OpenAI**](https://github.com/Azure-Samples/azure-search-openai-demo) | Chương 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (mặc định) + Storage | Bên ngoài |
| [**Khởi động nhanh ứng dụng trò chuyện OpenAI**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Chương 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Bên ngoài |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Chương 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Bên ngoài |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Chương 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Bên ngoài |
| [**Giải pháp đa tác tử cho bán lẻ**](examples/retail-scenario.md) | Chương 5 | ⭐⭐⭐⭐ | Kiến trúc đề xuất và khung hạ tầng; cần triển khai ứng dụng | **Bản thiết kế cục bộ** |

### Nổi bật: Các kịch bản học tập hoàn chỉnh
**Các mẫu học tập được liên kết với từng chương; hãy xác minh trạng thái của từng dự án nguồn**

Các `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, và `contoso-chat` kho lưu trữ đã **được lưu trữ**
khi kiểm tra vào ngày 10 tháng 12 năm 2026. Các liên kết bên dưới là tài liệu tham khảo lịch sử,
không phải khuyến nghị triển khai được duy trì. Hãy sử dụng
[các ứng dụng cục bộ](examples/README.md) hoặc một mẫu đang hoạt động có các điều kiện tiên quyết mà
bạn đã xem xét. Không có mẫu bên ngoài nào ở đây được chứng nhận là sẵn sàng production.

| Mẫu | Chương học tập | Độ phức tạp | Nội dung học chính |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Chương 2 | ⭐ | Các mẫu triển khai AI cơ bản |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Chương 2 | ⭐⭐ | Triển khai RAG với Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Chương 2 | ⭐⭐ | Trò chuyện với tác nhân và kiểm thử đánh giá dành riêng cho mẫu |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Chương 5 | ⭐⭐⭐ | Khung tác nhân và gọi hàm |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Chương 8 | ⭐⭐⭐ | Điều phối AI cho doanh nghiệp |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Chương 5 | ⭐⭐⭐⭐ | Kiến trúc đa tác nhân với các tác nhân Khách hàng và Kho hàng |

### Hình thức học qua ví dụ

> **📌 Ví dụ cục bộ và bên ngoài:**  
> **Ví dụ cục bộ** (trong kho lưu trữ này) = Xem README của ví dụ để kiểm tra trạng thái triển khai và các điều kiện tiên quyết
> **Ví dụ bên ngoài** (Azure Samples) = Sao chép từ các kho lưu trữ được liên kết

#### Ví dụ cục bộ (Sẵn sàng sử dụng)
- [**Giải pháp đa tác nhân bán lẻ**](examples/retail-scenario.md) - Bản thiết kế kiến trúc kèm khung hạ tầng ARM
  - Các vai trò tác nhân Khách hàng và Kho hàng được đề xuất
  - Cần triển khai và xác minh mã giám sát, đánh giá và ứng dụng
  - Chỉ cấp phát tài nguyên không tạo ra ứng dụng bán lẻ hoạt động được

#### Ví dụ cục bộ - Ứng dụng vùng chứa (Chương 2-5)
**Các ví dụ triển khai vùng chứa toàn diện trong kho lưu trữ này:**
- [**Ví dụ về Container App**](examples/container-app/README.md) - Hướng dẫn đầy đủ về triển khai ứng dụng dạng vùng chứa
  - [API Flask đơn giản](../../examples/container-app/simple-flask-api) - API REST cơ bản có khả năng giảm tỷ lệ về 0
  - [Kiến trúc vi dịch vụ](../../examples/container-app/microservices) - Mẫu học tập gồm hai dịch vụ; cần bổ sung các bước tăng cường bảo mật để dùng trong sản xuất
  - Các mẫu triển khai Khởi động nhanh, Sản xuất và Nâng cao
  - Hướng dẫn về giám sát, bảo mật và tối ưu hóa chi phí

#### Ví dụ bên ngoài - Ứng dụng đơn giản (Chương 1-2)
**Tài liệu tham khảo cũ và một ví dụ vùng chứa đang hoạt động (kiểm tra trạng thái trước khi sử dụng):**
- [Ứng dụng web đơn giản - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Các mẫu triển khai cơ bản
- [Trang web tĩnh - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Triển khai nội dung tĩnh
- [Container App - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - Triển khai API REST

#### Ví dụ bên ngoài - Tích hợp cơ sở dữ liệu (Chương 3-4)  
- [Ứng dụng cơ sở dữ liệu - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Các mẫu kết nối cơ sở dữ liệu
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Quy trình dữ liệu phi máy chủ

#### Ví dụ bên ngoài - Các mẫu nâng cao (Chương 4-8)
- [Vi dịch vụ Java](https://github.com/Azure-Samples/java-microservices-aca-lab) - Kiến trúc đa dịch vụ
- [Container Apps Jobs](https://github.com/Azure-Samples/container-apps-jobs) - Xử lý nền  
- [Quy trình ML cho doanh nghiệp](https://github.com/Azure/mlops-v2) - Các mẫu tham khảo MLOps; không phải mẫu AZD có thể sử dụng ngay

### Bộ sưu tập mẫu bên ngoài
- [**Thư viện mẫu AZD chính thức**](https://azure.github.io/awesome-azd/) - Bộ sưu tập tuyển chọn các mẫu chính thức và cộng đồng
- [**Mẫu Azure Developer CLI**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Tài liệu mẫu trên Microsoft Learn
- [**Thư mục ví dụ**](examples/README.md) - Ví dụ học tập cục bộ kèm giải thích chi tiết

---

## 📚 Tài nguyên và tài liệu tham khảo

### Tài liệu tham khảo nhanh
- [**Bảng tra cứu lệnh**](resources/cheat-sheet.md) - Các lệnh azd thiết yếu được sắp xếp theo chương
- [**Bảng thuật ngữ**](resources/glossary.md) - Thuật ngữ Azure và azd  
- [**Câu hỏi thường gặp**](resources/faq.md) - Các câu hỏi thường gặp được sắp xếp theo chương học
- [**Hướng dẫn học tập**](resources/study-guide.md) - Bài tập thực hành toàn diện

### Hội thảo thực hành
- [**Phòng thực hành AI**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Giúp các giải pháp AI của bạn có thể triển khai bằng AZD (2-3 giờ)
- [**Hội thảo tương tác**](workshop/README.md) - Bài tập có hướng dẫn gồm 8 mô-đun với MkDocs và GitHub Codespaces
  - Theo trình tự: Giới thiệu → Lựa chọn → Xác thực → Phân rã → Cấu hình → Tùy chỉnh → Gỡ bỏ → Tổng kết

### Tài nguyên học tập bên ngoài
- [Tài liệu Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Trung tâm Kiến trúc Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Công cụ tính giá Azure](https://azure.microsoft.com/pricing/calculator/)
- [Trạng thái Azure](https://status.azure.com/)

### Kỹ năng AI Agent dành cho trình soạn thảo của bạn
- [**Kỹ năng Microsoft Azure trên skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 kỹ năng agent mở dành cho Azure AI, Foundry, triển khai, chẩn đoán, tối ưu hóa chi phí và nhiều nội dung khác. Cài đặt chúng trong GitHub Copilot, Cursor, Claude Code hoặc bất kỳ agent nào được hỗ trợ:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Hướng dẫn khắc phục sự cố nhanh

**Các vấn đề thường gặp của người mới bắt đầu và giải pháp tức thì:**

<details>
<summary><strong>❌ "azd: không tìm thấy lệnh"</strong></summary>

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
<summary><strong>❌ "Không tìm thấy đăng ký" hoặc "Chưa đặt đăng ký"</strong></summary>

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
<summary><strong>❌ "InsufficientQuota" hoặc "Đã vượt hạn mức"</strong></summary>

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
<summary><strong>❌ "azd up" thất bại giữa chừng</strong></summary>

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
<summary><strong>❌ "Xác thực không thành công" hoặc "Mã thông báo đã hết hạn"</strong></summary>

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
<summary><strong>❌ "Tài nguyên đã tồn tại" hoặc xung đột tên</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ Triển khai mẫu mất quá nhiều thời gian</strong></summary>

**Thời gian chờ thông thường:**
- Ứng dụng web đơn giản: 5-10 phút
- Ứng dụng có cơ sở dữ liệu: 10-15 phút
- Ứng dụng AI: 15-25 phút (Quá trình cấp phát OpenAI chậm)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ "Quyền bị từ chối" hoặc "Không được phép"</strong></summary>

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
<summary><strong>❌ Không tìm thấy URL của ứng dụng đã triển khai</strong></summary>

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

### 📚 Tài nguyên khắc phục sự cố đầy đủ

- **Hướng dẫn về các vấn đề thường gặp:** [Giải pháp chi tiết](docs/chapter-07-troubleshooting/common-issues.md)
- **Vấn đề riêng về AI:** [Khắc phục sự cố AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Hướng dẫn gỡ lỗi:** [Gỡ lỗi từng bước](docs/chapter-07-troubleshooting/debugging.md)
- **Nhận trợ giúp:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Hoàn thành khóa học và chứng nhận

### Theo dõi tiến độ
Theo dõi tiến độ học tập của bạn qua từng chương:

- [ ] **Chương 1**: Nền tảng và Khởi động nhanh ✅
- [ ] **Chương 2**: Phát triển ưu tiên AI ✅  
- [ ] **Chương 3**: Cấu hình và Xác thực ✅
- [ ] **Chương 4**: Hạ tầng dưới dạng mã và Triển khai ✅
- [ ] **Chương 5**: Giải pháp AI đa tác nhân ✅
- [ ] **Chương 6**: Xác thực và Lập kế hoạch trước khi triển khai ✅
- [ ] **Chương 7**: Khắc phục sự cố và Gỡ lỗi ✅
- [ ] **Chương 8**: Các mẫu Sản xuất và Doanh nghiệp ✅

### Đánh giá kiến thức
Sau khi hoàn thành mỗi chương, hãy kiểm tra kiến thức của bạn bằng cách:
1. **Bài tập thực hành**: Hoàn thành bài triển khai thực hành của chương
2. **Kiểm tra kiến thức**: Xem lại mục Câu hỏi thường gặp của chương
3. **Thảo luận cộng đồng**: Chia sẻ trải nghiệm của bạn trên Azure Discord
4. **Chương tiếp theo**: Chuyển sang cấp độ phức tạp tiếp theo

### Lợi ích khi hoàn thành khóa học
Sau khi hoàn thành tất cả các chương, bạn sẽ có:
- **Kinh nghiệm sản xuất**: Triển khai các ứng dụng AI thực tế lên Azure
- **Kỹ năng chuyên môn**: Năng lực triển khai sẵn sàng cho doanh nghiệp  
- **Sự ghi nhận của cộng đồng**: Thành viên tích cực của cộng đồng nhà phát triển Azure
- **Thăng tiến nghề nghiệp**: Chuyên môn AZD và triển khai AI đang được săn đón

---

## 🤝 Cộng đồng và Hỗ trợ

### Nhận trợ giúp và hỗ trợ
- **Vấn đề kỹ thuật**: [Báo lỗi và yêu cầu tính năng](https://github.com/microsoft/azd-for-beginners/issues)
- **Câu hỏi về học tập**: [Cộng đồng Microsoft Azure Discord](https://discord.gg/microsoft-azure) và [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Trợ giúp riêng về AI**: Tham gia [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Tài liệu**: [Tài liệu Azure Developer CLI chính thức](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Thông tin từ cộng đồng trên Microsoft Foundry Discord

**Các chủ đề được cộng đồng thảo luận:**
- Triển khai đa dịch vụ, quản lý thông tin xác thực và mức độ sẵn sàng cho môi trường sản xuất
- Mẫu dành riêng cho AI, hướng dẫn khắc phục sự cố và các phương pháp hay nhất

**Tham gia cộng đồng của chúng tôi để:**
- Chia sẻ trải nghiệm AZD + AI và nhận trợ giúp
- Truy cập bản xem trước sớm của các mẫu AI mới
- Đóng góp vào các phương pháp hay nhất về triển khai AI
- Tác động đến quá trình phát triển các tính năng AI + AZD trong tương lai

### Đóng góp cho khóa học
Chúng tôi hoan nghênh mọi đóng góp! Vui lòng đọc [Hướng dẫn đóng góp](CONTRIBUTING.md) để biết chi tiết về:
- **Cải thiện nội dung**: Nâng cao các chương và ví dụ hiện có
- **Ví dụ mới**: Bổ sung các tình huống và mẫu thực tế  
- **Bản dịch**: Giúp duy trì hỗ trợ đa ngôn ngữ
- **Báo cáo lỗi**: Cải thiện độ chính xác và rõ ràng
- **Tiêu chuẩn cộng đồng**: Tuân thủ các nguyên tắc cộng đồng hòa nhập của chúng tôi

---

## 📄 Thông tin khóa học

### Giấy phép
Dự án này được cấp phép theo Giấy phép MIT - xem [LICENSE](../../LICENSE) để biết chi tiết.

### Tài nguyên học tập khác của Microsoft

Nhóm chúng tôi xây dựng các khóa học toàn diện khác:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j cho người mới bắt đầu](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js cho người mới bắt đầu](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain cho người mới bắt đầu](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agents
[![AZD cho người mới bắt đầu](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI cho người mới bắt đầu](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP cho người mới bắt đầu](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI Agents cho người mới bắt đầu](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Chuỗi bài học về AI tạo sinh
[![AI tạo sinh cho người mới bắt đầu](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI tạo sinh (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![AI tạo sinh (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![AI tạo sinh (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Kiến thức nền tảng
[![Học máy cho người mới bắt đầu](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Khoa học dữ liệu cho người mới bắt đầu](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI cho người mới bắt đầu](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![An ninh mạng cho người mới bắt đầu](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Phát triển web cho người mới bắt đầu](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT cho người mới bắt đầu](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Phát triển XR cho người mới bắt đầu](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Chuỗi bài học Copilot
[![Copilot cho lập trình kết hợp AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot cho C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Cuộc phiêu lưu Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Điều hướng khóa học

**🚀 Sẵn sàng bắt đầu học chưa?**

**Người mới bắt đầu**: Bắt đầu với [Chương 1: Nền tảng & Bắt đầu nhanh](#-chapter-1-foundation--quick-start)  
**Nhà phát triển AI**: Chuyển đến [Chương 2: Phát triển ưu tiên AI](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Nhà phát triển có kinh nghiệm**: Bắt đầu từ [Chương 3: Cấu hình & Xác thực](#️-chapter-3-configuration--authentication)

**Các bước tiếp theo**: [Bắt đầu Chương 1 - Kiến thức cơ bản về AZD](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->