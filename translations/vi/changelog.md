# Nhật ký thay đổi - AZD For Beginners

## Giới thiệu

Nhật ký thay đổi này ghi lại tất cả thay đổi, cập nhật và cải tiến đáng chú ý đối với kho lưu trữ AZD For Beginners. Chúng tôi tuân theo các nguyên tắc lập phiên bản ngữ nghĩa và duy trì nhật ký này để giúp người dùng hiểu những gì đã thay đổi giữa các phiên bản.

## Mục tiêu học tập

Khi xem lại nhật ký thay đổi này, bạn sẽ có thể:
- Cập nhật thông tin về các tính năng mới và nội dung được bổ sung
- Hiểu những cải tiến đối với tài liệu hiện có
- Theo dõi các bản sửa lỗi và hiệu chỉnh để đảm bảo tính chính xác
- Theo dõi quá trình phát triển của tài liệu học tập theo thời gian

## Kết quả học tập

Sau khi xem lại các mục trong nhật ký thay đổi, bạn sẽ có thể:
- Xác định nội dung và tài nguyên mới có sẵn để học tập
- Hiểu những phần nào đã được cập nhật hoặc cải tiến
- Lập kế hoạch học tập dựa trên tài liệu mới nhất
- Đóng góp ý kiến phản hồi và đề xuất cho các cải tiến trong tương lai

## Lịch sử phiên bản

### [Unreleased] - 2026-12-10

#### Hiện đại hóa và xác minh mẫu
- Ghi lại phiên bản azd **1.40.2**, các phần phụ thuộc ứng dụng cục bộ hiện tại và sự khác biệt giữa bản phát hành lõi hiện tại với phiên bản tối thiểu của gói Foundry.
- Hiện đại hóa bốn ứng dụng cục bộ và xác minh hành vi được tài liệu hóa khi dùng Azure: CRUD bằng Flask, gateway/yêu cầu sản phẩm và dữ liệu đo từ xa có tương quan, lưu trữ SQL với danh tính được quản lý chính xác, và trò chuyện không mật khẩu có lịch sử hội thoại.
- Hiệu chỉnh mô hình bán lẻ/phiên bản/SKU mặc định và bổ sung trình kiểm tra suy luận tổng hợp dựa trên Entra với các biện pháp bảo vệ cho phản hồi hoàn tất, câu trả lời chính xác, hình dạng embedding, chuyển hướng và lỗi riêng tư. Mười một hồi quy bán lẻ chạy mà không cần thông tin xác thực Azure trong CI tài liệu.
- Tạo ảnh tính năng dev-container Bookworm hoàn chỉnh và khắc phục sự cố tính năng Docker, cài đặt gói Node tùy chọn và đóng gói Azure CLI.
- Ghim mười kho lưu trữ bên ngoài và ghi lại kết quả của cả 20 thành phần: bốn ảnh, hai bản dựng C# API và năm kiểm tra bản dựng mô-đun Java/đã hoàn tất; chín đơn vị vẫn bị chặn.

#### Tài liệu và lộ trình học tập
- Liên kết [bản ghi xác thực mẫu](examples/VALIDATION.md) từ các điểm truy cập khóa học và chương, đồng thời tách riêng các đánh giá chương trước đây khỏi những kiểm tra mẫu mới được thực hiện.
- Cập nhật [hướng dẫn học tập](resources/study-guide.md) và hướng dẫn bắt đầu nhanh cho người mới để dùng mẫu Flask được duy trì thay cho các mẫu todo đã lưu trữ.
- Phân biệt rõ các ứng dụng cục bộ có thể chạy, phần giữ chỗ bán lẻ, bản dựng mã nguồn bên ngoài, suy luận mô hình và công việc chuẩn bị sẵn sàng cho môi trường sản xuất.
- Ghi lại năm kế hoạch triển khai bên ngoài riêng biệt, dữ liệu đầu vào chỉ mang tính tổng hợp, xác thực không mật khẩu và trách nhiệm dọn dẹp rõ ràng.

#### Giới hạn và quyền riêng tư
- Việc cấp phát bán lẻ đa khu vực đầy đủ vẫn bị chặn do năng lực dịch vụ và hạn chế cấp phát từ phía dịch vụ. Suy luận embedding hàng tồn kho thành công/không xác nhận ứng dụng bán lẻ đầy đủ hoạt động.
- Quá trình tạo sau khi khởi chạy dev-container mặc định gặp lỗi TLS với PyPI công khai; đường dẫn mirror được xác minh chứng chỉ một cách rõ ràng đã chạy thành công. Chưa kiểm tra thời gian chạy Docker-in-Docker có đặc quyền và quá trình khởi động Codespaces tương tác.
- Các kiểm tra bản dựng bên ngoài sử dụng mã nguồn công khai sạch, đồng thời ghi nhãn rõ các phương thức truyền tải gói công khai thay thế; không sử dụng triển khai đám mây bên ngoài, dữ liệu riêng tư, khóa API hay mật khẩu được lưu trữ.
- Các bản ghi công khai lược bỏ thông tin tài khoản riêng tư/mã định danh tài nguyên, giá trị endpoint, bản kết xuất môi trường, token, đầu ra mô hình và vector. Các tham chiếu lưu trữ và mục nhật ký thay đổi cũ vẫn là thông tin lịch sử, không phải khuyến nghị triển khai hiện tại.
- Đã hoàn tất việc dọn dẹp bán lẻ được phê duyệt riêng và xác minh rõ ràng rằng nhóm tài nguyên không còn tồn tại. Nhóm Foundry dành riêng cho trò chuyện vẫn còn và được giữ lại; các nhóm tạm thời ban đầu và nhóm dự phòng không sử dụng đều không còn. Không gửi lại yêu cầu xóa, cũng không xóa tài nguyên không liên quan hoặc dọn sạch dữ liệu xóa mềm.

### [v3.25.0] - 2026-11-09

#### Tiện ích mở rộng Microsoft Foundry 1.0 hiện đã được cung cấp rộng rãi

Gói `microsoft.foundry` 1.0 đã **được phát hành và cung cấp rộng rãi**, như đã thông báo vào ngày [5 tháng 11, 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Khóa học hiện hướng dẫn quy trình GA đã phát hành, không phải một bản phát hành sắp tới. Bắt đầu với AZD **1.37.0 trở lên** và `azd ext install microsoft.foundry`.

#### Có trong bản cập nhật khóa học này
- Hướng dẫn tiếng Anh dùng gói GA làm phương thức cài đặt mặc định và giải thích bảy tiện ích mở rộng lõi được lập phiên bản độc lập.
- Một [hướng dẫn từng bước về hosted-agent](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) đề cập đến mẫu API Responses của Python Agent Framework ở thượng nguồn, uv hiện tại, Python 3.13 trở lên, cách chọn/dự án hiện có, tái sử dụng mô hình và xem xét `azure.yaml`.
- Quy trình từ cục bộ lên đám mây bao gồm kiểm thử Agent Inspector, chi phí gọi mô hình được Azure hỗ trợ, bản dựng mã từ xa, gọi ứng dụng đã triển khai, theo dõi trên đám mây, xem trước triển khai, nhật ký và chẩn đoán.
- Hướng dẫn đánh giá riêng bao gồm tạo và xem xét tập dữ liệu/rubric, cấu hình một đánh giá có tên, đăng ký tài sản và kiểm tra kết quả. Các hướng dẫn tối ưu hóa đánh giá cũ/vẫn là lịch sử di chuyển, không phải cấu hình cơ sở của bản phát hành hiện tại.
- CI Foundry/Hướng dẫn CD bao gồm cài đặt tiện ích mở rộng trên runner, triển khai đã xác thực, quyền truy cập tài sản đánh giá/và cổng chất lượng được nêu rõ.
- Hướng dẫn dọn dẹp phân biệt giữa dự án Foundry mới tạo và được tái sử dụng. Workshop liên kết đến bài tập GA riêng mà không thay thế các bài kiểm thử dành riêng cho mẫu.
- Điều hướng khóa học, mục tiêu học tập, điều kiện tiên quyết về thiết lập, bảng ghi nhớ, Câu hỏi thường gặp và hướng dẫn học tập đều phản ánh quy trình GA. Bản dịch được tạo tự động không được chỉnh sửa thủ công.

#### Phạm vi xem xét
- Dựa trên thông báo GA, hướng dẫn Microsoft Learn được liên kết và cấu hình mẫu ở thượng nguồn. Không thực hiện cấp phát Azure trực tiếp, triển khai, gọi mô hình hoặc đánh giá.
- Việc gói đạt GA không có nghĩa mọi tính năng tùy chọn, tiện ích mở rộng độc lập hay SDK đều đạt GA, cũng không chứng nhận các ví dụ sẵn sàng cho môi trường sản xuất.

### [v3.24.0]- 2026-11-04

#### Đã sửa
- Sửa điều hướng khóa học tiếng Anh, đường dẫn đến trang đã di chuyển, anchor bị thiếu và tham chiếu bên ngoài lỗi thời, bao gồm liên kết ở Chương 2 đến hướng dẫn AI cho môi trường sản xuất.
- Đối chiếu hướng dẫn hiện tại với AZD 1.37.2, agents 1.0.0-beta.23 và evaluations 1.0.0-beta.2 đã phát hành. Ghi lại phần riêng biệt `azd ai eval` về quy trình và di chuyển cấu hình tối ưu hóa.
- Sửa các cờ CLI không được hỗ trợ, ranh giới xác thực, hướng dẫn về bí mật trong biến môi trường dạng văn bản thuần/cập nhật cơ sở hạ tầng, cấu hình mô hình và các ví dụ khôi phục có tính phá hủy.
- Làm mới workshop theo mẫu AI Agents hiện tại, bao gồm hook thực tế, đầu vào cấu hình, bài kiểm thử đánh giá, điểm bắt đầu kiểm thử red-team và khả năng quan sát.
- Sửa các nhận định về cách triển khai ví dụ và khắc phục các vấn đề liên quan về ứng dụng/cơ sở hạ tầng/cấu hình. Tài liệu kiến trúc bán lẻ được phân biệt rõ với một ứng dụng hoạt động hoàn chỉnh.
- Khôi phục ma trận ngôn ngữ CodeQL, chọn Node.js 24 được hỗ trợ cho dev container và giúp trình xác thực thiết lập báo cáo các lệnh phiên bản không chạy thành công.

#### Bổ sung
- một trình kiểm tra anchor liên kết ngoại tuyến chỉ dành cho tiếng Anh/cùng với các bài kiểm thử hồi quy và quy trình tài liệu cũng xây dựng workshop ở chế độ nghiêm ngặt. Loại trừ bản dịch được tạo tự động và hình ảnh đã dịch.

#### Phạm vi xác thực
- Kiểm tra mã nguồn, cú pháp, cấu hình, hành vi cục bộ và liên kết mạng không chứng minh được khả năng triển khai Azure trực tiếp, hạn mức, RBAC, mức độ sẵn có của mô hình theo khu vực, thanh toán, tuân thủ bảo mật hay mức độ sẵn sàng cho môi trường sản xuất.
- Các mục cũ bên dưới là ghi chép lịch sử, không phải hướng dẫn hiện hành về lệnh hoặc bản phát hành.

### [v3.23.0] - 2026-07-13

#### Làm mới AZD 1.27.1: Cập nhật phiên bản hiện hành
**Phiên bản này xác thực lại khóa học dựa trên `azd` `1.27.1` (bản phát hành ổn định mới nhất tháng 7 năm 2026) và tiện ích mở rộng AI agent bản xem trước hiện tại `azure.ai.agents` `1.0.0-beta.5`, cập nhật tất cả biểu ngữ "đã xác thực dựa trên" sau các bản phát hành 1.26.0, 1.27.0 và 1.27.1.**

#### Đã thay đổi
- **✅ Cập nhật mốc xác thực** từ `azd 1.25.6` (tháng 6 năm 2026) thành `azd 1.27.1` (tháng 7 năm 2026) trên README gốc, tất cả README của chương, bài học dev-container ở Chương 1 (bao gồm các ví dụ ghim phiên bản), bài học mẫu tùy chỉnh ở Chương 4, bài học đa agent ở Chương 5 và tài liệu workshop
- **🤖 Làm mới mốc cơ sở Chương 2** từ `azd 1.23.12` (tháng 3 năm 2026) thành `azd 1.27.1` trên `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`và `microsoft-foundry-integration.md`; ngày trong ghi chú xác thực được cập nhật thành 2026-07-13
- **🧩 Nâng phiên bản tiện ích mở rộng AI agent** từ `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` lên bản `1.0.0-beta.5` hiện tại trong README Chương 2 và `agents.md`
- **🧪 Ví dụ xác thực workshop** (`azd version` đầu ra) được cập nhật thành `1.27.1`

#### Ghi chú về các bản phát hành azd liên quan (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Hỗ trợ Go cho Azure Functions trên Flex Consumption, `azd config sub-filter` bộ lọc đăng ký theo từng khách hàng thuê, các gói tiện ích mở rộng độc lập (`azd x pack --bundle`), và `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Mô hình hóa các dự án Azure AI Foundry/agents trực tiếp trong `azure.yaml` (không cần Bicep/không cần Terraform khi khởi tạo), hỗ trợ triển khai container cho App Service (`host: appservice` + `language: docker`), trực tiếp `-s/--source` cho các `azd extension` lệnh, và `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` cờ cho `azd extension install`, mặc định loại trừ các mô hình đã ngừng hỗ trợ khỏi danh mục/lời nhắc hạn mức, cùng một số bản sửa lỗi

#### Các tệp đã cập nhật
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

#### Bổ sung nội dung còn thiếu cho người mới #2: Tạo mẫu, Dev Containers, Pulumi, Azure DevOps, Service Principals và các nội dung khác
**Phiên bản này bổ sung các nội dung trung cấp còn thiếu được phân tích azd-coverage phát hiện: cách tạo và phát hành mẫu của riêng bạn, môi trường dev-container/Codespaces có thể tái tạo, nhà cung cấp cơ sở hạ tầng Pulumi, hướng dẫn CI/CD Azure DevOps, xác thực bằng service principal, hướng dẫn chọn máy chủ (AKS/Spring Apps), `azd restore`/`azd package` giải thích, xử lý lỗi hook và các thực tiễn về môi trường/dùng chung trong nhóm.**

#### Đã bổ sung
- **🧱 Bài học mới ở Chương 4** `docs/chapter-04-infrastructure/custom-templates.md` — tạo mẫu azd của riêng bạn: cấu trúc bắt buộc (`azure.yaml`, `infra/`, `src/`), `metadata.template` trường `uniqueString()` token tài nguyên và `azd-env-name` thẻ `azd init --template <local-path>`, kiểm thử cục bộ bằng
- **📦 Bài học mới ở Chương 1** `docs/chapter-01-foundation/dev-containers.md` — môi trường azd có thể tái tạo bằng Dev Containers và GitHub Codespaces: một `.devcontainer/devcontainer.json` dùng tính năng chính thức `ghcr.io/azure/azure-dev/azd` , các tính năng theo ngôn ngữ, `docker-in-docker` cho máy chủ container và `azd auth login --use-device-code` để đăng nhập từ xa
- **🧩 Pulumi với azd** phần trong `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, bố cục thư mục Pulumi, ánh xạ stack với môi trường azd, các đầu ra bắt buộc/gắn thẻ và quy trình `azd up` / `azd down` giống hệt nhau
- **🎯 Hướng dẫn chọn máy chủ** trong `docs/chapter-04-infrastructure/provisioning.md` — so sánh dễ hiểu cho người mới về `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`và `springapp`, cùng hướng dẫn khi nào nên chọn AKS hoặc Azure Spring Apps
- **🛠️ Hướng dẫn CI/CD Azure DevOps** trong `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, kết nối dịch vụ với liên kết danh tính khối lượng công việc (OIDC), phần được tạo `azure-dev.yml`, và thiết lập nhóm biến
- **🔑 Service Principals (Mẫu 4)** được bổ sung vào `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, thông tin đăng nhập không tương tác `azd auth login` dùng bí mật máy khách so với liên kết/OIDC, trường hợp sử dụng và lưu trữ thông tin xác thực an toàn
- **🪝 Xử lý lỗi hook** tiểu mục trong `docs/chapter-04-infrastructure/deployment-guide.md` — mã thoát và `set -e`, `continueOnError`, kiểm thử riêng từng hook bằng `azd hooks run`, shell theo hệ điều hành và `--debug`
- **👥 Môi trường / dùng chung** phần trong `docs/chapter-03-configuration/configuration.md` — nội dung nằm trong `.azure/`, nội dung cần đưa vào gitignore, môi trường riêng cho từng nhà phát triển, `azd env list`/`select`, và cung cấp giá trị môi trường trong CI/CD
- **🧰 `azd restore` và mở rộng `azd package`** phần giải thích trong `resources/cheat-sheet.md` — khôi phục các phần phụ thuộc và xây dựng một cấu phần có thể triển khai mà không triển khai

#### Đã thay đổi
- **🧭 bảng bài học Chương 4** được cập nhật để bổ sung bài học mới “Tự tạo mẫu của riêng bạn” (Bài học 3)
- **🧭 bảng bài học Chương 1** được cập nhật để bổ sung bài học mới “Dev Containers và Codespaces” (Bài học 5); chân trang điều hướng được liên kết giữa `bring-your-own-app.md` và `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Lấp đầy khoảng trống cho người mới bắt đầu: Bài học đa tác nhân thực hành, “Dùng ứng dụng của riêng bạn”, Terraform và hướng dẫn CI/CD
**Phiên bản này khắc phục những thiếu sót lớn nhất để tạo nên một hướng dẫn hoàn chỉnh cho người mới bắt đầu bằng cách bổ sung hai bài học thực hành mới (một hướng dẫn thực hành đa tác nhân có thể triển khai và cách thêm azd vào một ứng dụng hiện có), phần giới thiệu hooks thân thiện với người mới, mục Terraform với azd, hướng dẫn từng bước về quy trình GitHub Actions, phần giải thích về các tiện ích mở rộng preview mới và danh sách kiểm tra xác minh triển khai rõ ràng.**

#### Đã bổ sung
- **🤝 Bài học mới ở Chương 5** `docs/chapter-05-multi-agent/multi-agent-basics.md` — hướng dẫn thực hành hoàn toàn, có thể triển khai, với hai tác nhân (bộ điều phối + các tác nhân chuyên biệt) bằng một mẫu thực tế (`contoso-creative-writer`), trình bày thời điểm nên dùng đa tác nhân, `azd up` quy trình, cách tìm hiểu tài nguyên đã triển khai, truy vết giữa các tác nhân, tùy chỉnh và dọn dẹp
- **📦 Bài học mới ở Chương 1** `docs/chapter-01-foundation/bring-your-own-app.md` — cách thêm azd vào dự án hiện có bằng tùy chọn `azd init` (“sử dụng mã trong thư mục hiện tại”), tìm hiểu `azure.yaml` và `infra/`, `azd infra generate`, phát hiện máy chủ lưu trữ và triển khai bằng `azd up`
- **🌐 Terraform với azd** được thêm vào mục `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` cấu hình, `.tf` bố cục thư mục, các `AZURE_*` đầu ra bắt buộc và `azd-env-name` gắn thẻ, cùng `azd up` / `azd down` quy trình (khắc phục khoảng trống khi tài liệu tuyên bố hỗ trợ Terraform nhưng chỉ minh họa Bicep)
- **⚙Hướng dẫn từng bước về GitHub Actions** trong `docs/chapter-08-production/production-ai-practices.md` — từ kho lưu trữ GitHub đến triển khai tự động: `azd pipeline config`, thông tin xác thực liên kết OIDC (không cần lưu bí mật), phần được tạo `azure-dev.yml`, cùng hướng dẫn về bí mật và biến
- **🪝 Phần giới thiệu dành cho người mới “Mới làm quen với hooks?”** trong `docs/chapter-04-infrastructure/deployment-guide.md` — hook là gì, bảng các giai đoạn hook, hook đầu tiên tối giản và cách chạy hook thủ công bằng `azd hooks run`
- **✅ "Danh sách kiểm tra “Xác minh việc triển khai của bạn”** được thêm vào Bước 5 của `docs/chapter-01-foundation/first-project.md` — kiểm thử nhanh, kiểm tra điểm cuối tình trạng và tiêu chí thành công rõ ràng
- **🧩 Phần giải thích về các tiện ích mở rộng preview mới** `azure.ai.skills` và `azure.ai.connections` (chúng là gì và khi nào nên sử dụng) trong `docs/chapter-08-production/production-ai-practices.md`

#### Đã thay đổi
- **🧭 bảng bài học Chương 5** được đính chính: `multi-agent-basics.md` hiện là Bài học 1 (bài học duy nhất hoàn toàn thực hành), đồng thời ghi rõ rằng Bài học 2 nằm ở Chương 6 và tình huống Retail là bản thiết kế kiến trúc, không phải mẫu có thể triển khai bằng một lệnh
- **🧭 bảng bài học Chương 1** hiện có bài học mới “Dùng ứng dụng của riêng bạn” (Bài học 4)
- **🔗 Chân trang điều hướng** được cập nhật: `first-project.md` giờ đây dẫn đến `bring-your-own-app.md`

#### Đã khắc phục
- **🧱 Đã lấp đầy khoảng trống Terraform “được tuyên bố hỗ trợ nhưng không có hướng dẫn”** — trước đây khóa học đề cập đến hỗ trợ Terraform nhưng không trình bày cách sử dụng
- **🔀 Đã sửa các liên kết chéo gây hiểu lầm ở Chương 5** vốn ngụ ý rằng đã có bản triển khai đa tác nhân hoàn chỉnh trong khi thực tế chỉ có bản thiết kế kiến trúc

#### Tệp đã cập nhật
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(mới)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(mới)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### Cập nhật AZD 1.25.6, các lệnh quản lý toàn bộ vòng đời tác nhân và đổi thương hiệu Aspire
**Phiên bản này xác thực lại khóa học dựa trên `azd` `1.25.6` (tháng 6 năm 2026) và `azure.ai.agents` `0.1.40-preview` tiện ích mở rộng, mở rộng hướng dẫn về AI từ “tạo khung cho một tác nhân” thành hướng dẫn đầy đủ về vòng đời tác nhân (kiểm thử → đánh giá → tối ưu hóa → kiểm tra → xóa), giới thiệu các tiện ích mở rộng preview mới `azure.ai.skills` và `azure.ai.connections` cũng như ghi chú việc đổi thương hiệu sản phẩm từ “.NET Aspire” thành “Aspire”.**

#### Đã bổ sung
- **🔁 Hướng dẫn đầy đủ về vòng đời tác nhân** dành cho người mới bắt đầu và kỹ sư AI trong toàn bộ tài liệu:
  - `docs/chapter-01-foundation/azd-basics.md` — Bảng vòng đời (tạo khung → kiểm thử → đo lường → cải thiện → kiểm tra → dọn dẹp) được thêm vào mục Tiện ích mở rộng và Lệnh AI
  - `docs/chapter-08-production/production-ai-practices.md` — Mục mới “Quản lý vòng đời tác nhân” trình bày `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, và `delete --force`
  - `resources/cheat-sheet.md` — Mở rộng phần Lệnh tác nhân AI với `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, và `delete --force`
- **🧩 Các tiện ích mở rộng preview mới** được ghi lại: `azure.ai.skills` (các kỹ năng tác nhân có thể tái sử dụng) và `azure.ai.connections` (các kết nối Foundry) được thêm vào bảng tiện ích mở rộng và bảng hướng dẫn nhanh
- **⏱Hướng dẫn về thời gian phản hồi** — `azd ai agent invoke` các ví dụ hiện lưu ý rằng lệnh này in ra độ trễ tổng thể và thời gian đến byte đầu tiên
- **📌 Biểu ngữ phiên bản** trong README gốc hướng người học đến `azd version` và `azd upgrade`

#### Đã thay đổi
- **✅ Đường cơ sở xác thực được cập nhật** từ `azd 1.23.12` (tháng 3 năm 2026) thành `azd 1.25.6` (tháng 6 năm 2026) trong tất cả README chương và tài liệu workshop
- **🤖 Ghi chú về tiện ích mở rộng ở Chương 2** được cập nhật từ `azure.ai.agents` `0.1.18-preview` thành `0.1.40-preview`
- **🧪 Ví dụ xác thực workshop** (`azd version` đầu ra) được cập nhật để `1.25.6`
- **🧭 README “Có gì mới trong azd hôm nay”"** được làm mới để nêu bật vòng đời tác nhân đầu cuối, các tiện ích mở rộng AI mới và những cải tiến tiện dụng gần đây (`azd init` tính bất biến, `azd auth login` xóa token cũ, `azd tool` lời nhắc trong lần chạy đầu tiên)
- **📖 agents.md ở Chương 2 (Tùy chọn 4)** giờ đây hướng người học đến các lệnh quản lý vòng đời sau triển khai thay vì dừng lại ở `azd up`

#### Đã khắc phục
- **🏷Tên sản phẩm** — bổ sung ghi chú về việc đổi thương hiệu Aspire (“.NET Aspire” nay chỉ còn là “Aspire”); khả năng hỗ trợ Aspire của azd không thay đổi
- **🔎 Xác thực bản phát hành trực tiếp** đã được xác nhận bằng nguồn cấp bản phát hành Azure Developer CLI: CLI ổn định `1.25.6` (2026-06-12) và `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### Tệp đã cập nhật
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

#### Làm rõ hướng dẫn dành cho người mới, xác thực thiết lập và dọn dẹp các lệnh AZD cuối cùng
**Phiên bản này tiếp nối đợt rà soát xác thực AZD 1.23 bằng một lượt cập nhật tài liệu tập trung vào người mới: làm rõ hướng dẫn xác thực ưu tiên AZD, bổ sung tập lệnh xác thực thiết lập cục bộ, kiểm tra các lệnh chính dựa trên AZD CLI trực tiếp và loại bỏ những tham chiếu lệnh trong nguồn tiếng Anh đã lỗi thời cuối cùng bên ngoài nhật ký thay đổi.**

#### Đã bổ sung
- **🧪 Các tập lệnh xác thực thiết lập dành cho người mới** với `validate-setup.ps1` và `validate-setup.sh` để người học có thể xác nhận các công cụ bắt buộc trước khi bắt đầu Chương 1
- **✅ Các bước xác thực thiết lập ban đầu** trong README gốc và README Chương 1 để phát hiện các điều kiện tiên quyết còn thiếu trước khi `azd up`

#### Đã thay đổi
- **🔐 Hướng dẫn xác thực dành cho người mới** hiện nhất quán xem `azd auth login` là phương thức chính cho quy trình AZD, trong khi `az login` được nêu là tùy chọn trừ khi trực tiếp sử dụng các lệnh Azure CLI
- **📚 Quy trình hướng dẫn nhập môn ở Chương 1** giờ đây hướng người học xác thực thiết lập cục bộ trước khi cài đặt, xác thực và thực hiện các bước triển khai đầu tiên
- **🛠Thông báo của trình xác thực** giờ đây phân biệt rõ các yêu cầu bắt buộc với cảnh báo Azure CLI tùy chọn cho lộ trình dành cho người mới chỉ dùng AZD
- **📖 Tài liệu cấu hình, khắc phục sự cố và ví dụ** giờ đây phân biệt giữa xác thực AZD bắt buộc và đăng nhập Azure CLI tùy chọn trong những trường hợp trước đây cả hai được trình bày mà không có ngữ cảnh

#### Đã khắc phục
- **📋 Các tham chiếu lệnh trong nguồn tiếng Anh còn sót lại** được cập nhật sang dạng AZD hiện hành, bao gồm `azd config show` trong bảng hướng dẫn nhanh và `azd monitor --overview` ở những chỗ cần hướng dẫn tổng quan về Azure Portal
- **🧭 Các khẳng định dành cho người mới ở Chương 1** được diễn đạt thận trọng hơn để tránh hứa hẹn quá mức rằng mọi mẫu và tài nguyên Azure đều chắc chắn không có lỗi hoặc luôn có thể khôi phục
- **🔎 Xác thực CLI trực tiếp** đã xác nhận hỗ trợ hiện tại cho `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, và `azd down --force --purge`

#### Tệp đã cập nhật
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

#### Xác thực AZD 1.23.12, mở rộng môi trường workshop và cập nhật mô hình AI
**Phiên bản này rà soát xác thực tài liệu dựa trên `azd` `1.23.12`, cập nhật các ví dụ lệnh AZD đã lỗi thời, làm mới hướng dẫn mô hình AI theo các giá trị mặc định hiện hành và mở rộng hướng dẫn workshop ngoài GitHub Codespaces để hỗ trợ cả dev container lẫn bản sao cục bộ.**

#### Đã bổ sung
- **✅ Ghi chú xác thực trong các chương chính và tài liệu workshop** để nêu rõ đường cơ sở AZD đã được kiểm thử cho người học sử dụng các bản dựng CLI mới hơn hoặc cũ hơn
- **⏱Hướng dẫn về thời gian chờ triển khai** dành cho các lượt triển khai ứng dụng AI chạy lâu bằng `azd deploy --timeout 1800`
- **🔎 Các bước kiểm tra tiện ích mở rộng** bằng `azd extension show azure.ai.agents` trong tài liệu quy trình AI
- **🌐 Hướng dẫn môi trường workshop mở rộng** bao gồm GitHub Codespaces, dev container và bản sao cục bộ với MkDocs

#### Đã thay đổi
- **📚 README giới thiệu chương** giờ đây nhất quán ghi chú việc xác thực dựa trên `azd 1.23.12` trong các mục nền tảng, cấu hình, cơ sở hạ tầng, đa tác nhân, tiền triển khai, khắc phục sự cố và sản xuất
- **🛠Tham chiếu lệnh AZD** được cập nhật sang dạng hiện hành trong toàn bộ tài liệu:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` hoặc `azd env get-value(s)` tùy theo ngữ cảnh
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` ở những chỗ cần phần tổng quan về Application Insights
- **🧪 Các ví dụ cấp phát preview** được đơn giản hóa theo cách dùng hiện được hỗ trợ, chẳng hạn như `azd provision --preview` và `azd provision --preview -e production`
- **🧭 Quy trình workshop** được cập nhật để người học có thể hoàn thành các bài thực hành trong Codespaces, dev container hoặc bản sao cục bộ thay vì mặc định chỉ chạy trong Codespaces
- **🔐 Hướng dẫn xác thực** giờ đây ưu tiên `azd auth login` cho quy trình AZD, đồng thời `az login` được xem là tùy chọn khi trực tiếp sử dụng các lệnh Azure CLI

#### Đã khắc phục
- **🪟 Các lệnh cài đặt trên Windows** được chuẩn hóa theo cách viết hoa hiện hành của gói `winget` trong hướng dẫn cài đặt
- **🐧 Hướng dẫn cài đặt trên Linux** được sửa để tránh các chỉ dẫn về trình quản lý gói riêng theo bản phân phối không được hỗ trợ, đồng thời thay vào đó trỏ đến các tài sản phát hành khi phù hợp `azd` các chỉ dẫn về trình quản lý gói
- **📦 ví dụ về mô hình AI** được cập nhật từ các giá trị mặc định cũ như `gpt-35-turbo` và `text-embedding-ada-002` thành các ví dụ hiện tại như `gpt-4.1-mini`, `gpt-4.1`, và `text-embedding-3-large`
- **📋 Các đoạn mã triển khai và chẩn đoán** được chỉnh sửa để sử dụng các lệnh môi trường và trạng thái hiện hành trong nhật ký, tập lệnh và các bước khắc phục sự cố
- **⚙Hướng dẫn GitHub Actions** được cập nhật từ `Azure/setup-azd@v1.0.0` thành `Azure/setup-azd@v2`
- **🤖 MCP/hướng dẫn về sự đồng ý của Copilot** được cập nhật từ `azd mcp consent` thành `azd copilot consent list`

#### Cải tiến
- **🧠 hướng dẫn chương AI** giờ giải thích rõ hơn về `azd ai` hành vi phụ thuộc vào bản xem trước, đăng nhập theo từng đối tượng thuê, cách sử dụng tiện ích mở rộng hiện tại và các đề xuất triển khai mô hình được cập nhật
- **🧪 Hướng dẫn hội thảo** giờ sử dụng các ví dụ phiên bản thực tế hơn và cách diễn đạt rõ ràng hơn về thiết lập môi trường cho các bài thực hành trong phòng lab
- **📈 Tài liệu về môi trường sản xuất và khắc phục sự cố** giờ phù hợp hơn với các ví dụ hiện tại về giám sát, mô hình dự phòng và bậc chi phí

#### Tệp đã cập nhật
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

#### Lệnh AZD AI CLI, xác thực nội dung và mở rộng mẫu
**Phiên bản này bổ sung `azd ai`, `azd extension`, và `azd mcp` phạm vi lệnh trên tất cả các chương liên quan đến AI, sửa các liên kết hỏng và mã lỗi thời trong agents.md, cập nhật bảng tham khảo nhanh, đồng thời cải tổ mục Example Templates với các mô tả đã xác thực và mẫu Azure AI AZD mới.**

#### Đã bổ sung
- **🤖 Nội dung về AZD AI CLI** trên 7 tệp (trước đây chỉ có trong Chương 8):
  - `docs/chapter-01-foundation/azd-basics.md` — Mục "Extensions and AI Commands" mới, giới thiệu `azd extension`, `azd ai agent init`, và `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — Tùy chọn 4: `azd ai agent init` cùng bảng so sánh (cách tiếp cận bằng mẫu so với manifest)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — Các tiểu mục "AZD Extensions for Foundry" và "Agent-First Deployment"
  - `docs/chapter-05-multi-agent/README.md` — Quick Start giờ trình bày cả quy trình triển khai dựa trên mẫu lẫn dựa trên manifest
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Mục Deploy giờ có thêm tùy chọn `azd ai agent init` triển khai
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — Tiểu mục "AZD AI Extension Commands for Diagnostics"
  - `resources/cheat-sheet.md` — Mục "AI & Extensions Commands" mới với `azd extension`, `azd ai agent init`, `azd mcp`, và `azd infra generate`
- **📦 Các mẫu ví dụ AZD AI mới** trong `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — Ứng dụng trò chuyện RAG .NET với Blazor WebAssembly, Semantic Kernel và hỗ trợ trò chuyện bằng giọng nói
  - **azure-search-openai-demo-java** — Ứng dụng trò chuyện RAG Java sử dụng Langchain4J với các tùy chọn triển khai/AKS
  - **contoso-creative-writer** — Ứng dụng viết sáng tạo đa tác tử sử dụng Azure AI Agent Service, Bing Grounding và Prompty
  - **serverless-chat-langchainjs** — RAG phi máy chủ sử dụng Azure Functions + LangChain.js + Cosmos DB, hỗ trợ phát triển cục bộ bằng Ollama
  - **chat-with-your-data-solution-accelerator** — Bộ tăng tốc RAG cấp doanh nghiệp với cổng quản trị, tích hợp Teams và PostgreSQL/các tùy chọn Cosmos DB
  - **azure-ai-travel-agents** — Ứng dụng tham khảo điều phối MCP đa tác tử với các máy chủ .NET, Python, Java và TypeScript
  - **azd-ai-starter** — Mẫu khởi đầu Bicep tối giản cho hạ tầng Azure AI
  - **🔗 Liên kết đến bộ sưu tập Awesome AZD AI** — Tham chiếu đến [bộ sưu tập awesome-azd AI](https://azure.github.io/awesome-azd/?tags=ai) (hơn 80 mẫu)

#### Đã sửa
- **🔗 điều hướng trong agents.md**: Các liên kết Trước/và Tiếp theo giờ khớp với thứ tự bài học trong README Chương 2 (Microsoft Foundry Integration → Agents → AI Model Deployment)
- **🔗 các liên kết hỏng trong agents.md**: `production-ai-practices.md` được sửa thành `../chapter-08-production/production-ai-practices.md` (3 vị trí)
- **📦 mã lỗi thời trong agents.md**: Đã thay `opencensus` bằng `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 API không hợp lệ trong agents.md**: Đã chuyển `max_tokens` từ `create_agent()` sang `create_run()` dưới dạng `max_completion_tokens`
- **🔢 đếm token trong agents.md**: Đã thay ước tính sơ bộ `len//4` bằng `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: Đã sửa các dịch vụ từ "Cognitive Search + App Service" thành "Azure AI Search + Azure Container Apps" (máy chủ mặc định đã thay đổi vào tháng 10 năm 2024)
- **contoso-chat**: Đã cập nhật mô tả để tham chiếu Azure AI Foundry + Prompty, phù hợp với tiêu đề và ngăn xếp công nghệ thực tế của kho lưu trữ

#### Đã xóa
- **ai-document-processing**: Đã xóa tham chiếu mẫu không hoạt động (kho lưu trữ không thể truy cập công khai dưới dạng mẫu AZD)

#### Đã cải tiến
- **📝 các bài tập trong agents.md**: Bài tập 1 giờ hiển thị kết quả dự kiến và `azd monitor` bước; Bài tập 2 có đầy đủ mã `FunctionTool` đăng ký; Bài tập 3 thay hướng dẫn chung chung bằng các lệnh `prepdocs.py` cụ thể
- **📚 tài nguyên trong agents.md**: Đã cập nhật các liên kết tài liệu sang tài liệu và hướng dẫn bắt đầu nhanh hiện hành của Azure AI Agent Service
- **📋 bảng Các bước tiếp theo trong agents.md**: Đã thêm liên kết AI Workshop Lab để bao quát đầy đủ chương

#### Tệp đã cập nhật
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### Cải tiến điều hướng khóa học
**Phiên bản này cải thiện khả năng điều hướng chương trong README.md bằng định dạng bảng được nâng cấp.**

#### Đã thay đổi
- **Bảng bản đồ khóa học**: Được nâng cấp với liên kết trực tiếp đến bài học, ước tính thời lượng và đánh giá độ phức tạp
- **Dọn dẹp thư mục**: Đã xóa các thư mục cũ dư thừa (triển khai/, bắt đầu/, trước triển khai/, khắc phục sự cố/)
- **Xác thực liên kết**: Đã xác minh hơn 21 liên kết nội bộ trong bảng Bản đồ khóa học

### [v3.16.0] - 2026-02-05

#### Cập nhật tên sản phẩm
**Phiên bản này cập nhật các tham chiếu sản phẩm theo thương hiệu Microsoft hiện hành.**

#### Đã thay đổi
- **Microsoft Foundry → Microsoft Foundry**: Đã cập nhật tất cả tham chiếu trong các tệp không thuộc bản dịch
- **Azure AI Agent Service → Foundry Agents**: Đã cập nhật tên dịch vụ theo thương hiệu hiện hành

#### Tệp đã cập nhật
- `README.md` - Trang đích chính của khóa học
- `changelog.md` - Lịch sử phiên bản
- `course-outline.md` - Cấu trúc khóa học
- `docs/chapter-02-ai-development/agents.md` - Hướng dẫn về tác tử AI
- `examples/README.md` - Tài liệu ví dụ
- `workshop/README.md` - Trang đích hội thảo
- `workshop/docs/index.md` - Mục lục hội thảo
- `workshop/docs/instructions/*.md` - Tất cả các tệp hướng dẫn hội thảo

---

### [v3.15.0] - 2026-02-05

#### Tái cấu trúc kho lưu trữ lớn: Tên thư mục theo chương
**Phiên bản này sắp xếp lại tài liệu vào các thư mục chương riêng để điều hướng rõ ràng hơn.**

#### Đổi tên thư mục
Các thư mục cũ đã được thay thế bằng thư mục đánh số chương:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Đã thêm mới: `docs/chapter-05-multi-agent/`

#### Di chuyển tệp
| Tệp | Từ | Đến |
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
| Tất cả các tệp trước triển khai | pre-deployment/ | chapter-06-pre-deployment/ |
| Tất cả các tệp khắc phục sự cố | troubleshooting/ | chapter-07-troubleshooting/ |

#### Đã bổ sung
- **📚 Các tệp README của chương**: Đã tạo README.md trong mỗi thư mục chương, bao gồm:
  - Mục tiêu học tập và thời lượng
  - Bảng bài học kèm mô tả
  - Các lệnh bắt đầu nhanh
  - Điều hướng đến các chương khác

#### Đã thay đổi
- **🔗 Đã cập nhật tất cả liên kết nội bộ**: Đã cập nhật hơn 78 đường dẫn trong toàn bộ tệp tài liệu
- **🗺README.md chính**: Đã cập nhật Bản đồ khóa học theo cấu trúc chương mới
- **📝 ví dụ/README.md**: Đã cập nhật các tham chiếu chéo đến thư mục chương

#### Đã xóa
- Cấu trúc thư mục cũ (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### Tái cấu trúc kho lưu trữ: Điều hướng theo chương
**Phiên bản này đã thêm các tệp README điều hướng theo chương (được thay thế bởi v3.15.0).**

---

### [v3.13.0] - 2026-02-05

#### Hướng dẫn mới về tác tử AI
**Phiên bản này bổ sung hướng dẫn toàn diện về triển khai tác tử AI bằng Azure Developer CLI.**

#### Đã bổ sung
- **🤖 docs/microsoft-foundry/agents.md**: Hướng dẫn đầy đủ bao gồm:
  - Tác tử AI là gì và khác chatbot như thế nào
  - Ba mẫu tác tử bắt đầu nhanh (Foundry Agents, Prompty, RAG)
  - Các mẫu kiến trúc tác tử (tác tử đơn, RAG, đa tác tử)
  - Cấu hình và tùy chỉnh công cụ
  - Giám sát và theo dõi chỉ số
  - Các cân nhắc về chi phí và tối ưu hóa
  - Các tình huống khắc phục sự cố thường gặp
  - Ba bài tập thực hành có tiêu chí thành công

#### Cấu trúc nội dung
- **Giới thiệu**: Các khái niệm về tác tử dành cho người mới bắt đầu
- **Bắt đầu nhanh**: Triển khai tác tử bằng `azd init --template get-started-with-ai-agents`
- **Các mẫu kiến trúc**: Sơ đồ trực quan về các mẫu tác tử
- **Cấu hình**: Thiết lập công cụ và biến môi trường
- **Giám sát**: Tích hợp Application Insights
- **Bài tập**: Học thực hành theo từng bước (Mỗi bài từ 20 đến 45 phút)

---

### [v3.12.0] - 2026-02-05

#### Cập nhật môi trường DevContainer
**Phiên bản này cập nhật cấu hình vùng chứa phát triển với các công cụ hiện đại và giá trị mặc định tốt hơn cho trải nghiệm học AZD.**

#### Đã thay đổi
- **🐳 Ảnh cơ sở**: Đã cập nhật từ `python:3.12-bullseye` thành `python:3.12-bookworm` (Debian stable mới nhất)
- **📛 Tên vùng chứa**: Đổi tên từ "Python 3" thành "AZD for Beginners" để rõ ràng hơn

#### Đã bổ sung
- **🔧 Các tính năng Dev Container mới**:
  - `azure-cli` đã bật hỗ trợ Bicep
  - `node:20` (phiên bản LTS cho mẫu AZD)
  - `github-cli` để quản lý mẫu
  - `docker-in-docker` cho các bản triển khai ứng dụng vùng chứa

- **🔌 Chuyển tiếp cổng**: Các cổng được cấu hình sẵn cho hoạt động phát triển phổ biến:
  - 8000 (Bản xem trước MkDocs)
  - 3000 (Ứng dụng web)
  - 5000 (Python Flask)
  - 8080 (API)

- **🧩 Tiện ích mở rộng VS Code mới**:
  - `ms-python.vscode-pylance` - Tính năng IntelliSense Python nâng cao
  - `ms-azuretools.vscode-azurefunctions` - Hỗ trợ Azure Functions
  - `ms-azuretools.vscode-docker` - Hỗ trợ Docker
  - `ms-azuretools.vscode-bicep` - Hỗ trợ ngôn ngữ Bicep
  - `ms-azure-devtools.azure-resource-groups` - Quản lý tài nguyên Azure
  - `yzhang.markdown-all-in-one` - Chỉnh sửa Markdown
  - `DavidAnson.vscode-markdownlint` - Kiểm tra lint Markdown
  - `bierner.markdown-mermaid` - Hỗ trợ sơ đồ Mermaid
  - `redhat.vscode-yaml` - Hỗ trợ YAML (cho azure.yaml)
  - `eamodio.gitlens` - Trực quan hóa Git
  - `mhutchie.git-graph` - Lịch sử Git

- **⚙️ Cài đặt VS Code**: Đã thêm các cài đặt mặc định cho trình thông dịch Python, định dạng khi lưu và loại bỏ khoảng trắng thừa

- **📦 Đã cập nhật requirements-dev.txt**:
  - Đã thêm plugin thu nhỏ MkDocs
  - Đã thêm pre-commit để đảm bảo chất lượng mã
  - Đã thêm các gói Azure SDK (azure-identity, azure-mgmt-resource)

#### Đã sửa
- **Lệnh sau khi tạo**: Giờ đây sẽ xác minh việc cài đặt AZD và Azure CLI khi container khởi động

---

### [v3.11.0] - 2026-02-05

#### Cải tổ README theo hướng thân thiện với người mới bắt đầu
**Phiên bản này cải thiện đáng kể README.md để người mới bắt đầu dễ tiếp cận hơn, đồng thời bổ sung các tài nguyên thiết yếu dành cho nhà phát triển AI.**

#### Đã thêm
- **🆚 So sánh Azure CLI và AZD**: Giải thích rõ khi nào nên dùng từng công cụ, kèm các ví dụ thực tế
- **🌟 Các liên kết AZD nổi bật**: Liên kết trực tiếp đến thư viện mẫu cộng đồng và tài nguyên đóng góp:
  - [Thư viện AZD nổi bật](https://azure.github.io/awesome-azd/) - Hơn 200 mẫu sẵn sàng triển khai
  - [Gửi mẫu](https://github.com/Azure/awesome-azd/issues) - Đóng góp từ cộng đồng
- **🎯 Hướng dẫn bắt đầu nhanh**: Phần hướng dẫn bắt đầu gồm 3 bước đơn giản (Cài đặt → Đăng nhập → Triển khai)
- **📊 Bảng điều hướng theo kinh nghiệm**: Hướng dẫn rõ ràng về nơi bắt đầu dựa trên kinh nghiệm của nhà phát triển

#### Đã thay đổi
- **Cấu trúc README**: Đã sắp xếp lại theo hướng cung cấp thông tin dần dần — thông tin quan trọng được đưa lên trước
- **Phần giới thiệu**: Đã viết lại để giải thích “The Magic of `azd up`” cho người mới bắt đầu
- **Đã xóa nội dung trùng lặp**: Đã loại bỏ phần khắc phục sự cố bị trùng lặp
- **Các lệnh khắc phục sự cố**: Đã sửa `azd logs` tham chiếu để dùng `azd monitor --logs`

#### Đã sửa
- **🔐 Các lệnh xác thực**: Đã thêm `azd auth login` và `azd auth logout` vào cheat-sheet.md
- **Tham chiếu lệnh không hợp lệ**: Đã xóa các tham chiếu còn lại đến `azd logs` khỏi phần khắc phục sự cố trong README

#### Ghi chú
- **Phạm vi**: Các thay đổi áp dụng cho README.md chính và tài nguyên/cheat-sheet.md
- **Đối tượng mục tiêu**: Các cải tiến đặc biệt hướng đến những nhà phát triển mới sử dụng AZD

---

### [v3.10.0] - 2026-02-05

#### Cập nhật độ chính xác của lệnh Azure Developer CLI
**Phiên bản này sửa các lệnh AZD không tồn tại trong toàn bộ tài liệu, đảm bảo mọi ví dụ mã đều sử dụng cú pháp Azure Developer CLI hợp lệ.**

#### Đã sửa
- **🔧 Đã xóa các lệnh AZD không tồn tại**: Kiểm tra toàn diện và sửa các lệnh không hợp lệ:
  - `azd logs` (không tồn tại) → được thay bằng `azd monitor --logs` hoặc các phương án thay thế của Azure CLI
  - `azd service` các lệnh con (không tồn tại) → được thay bằng `azd show` và Azure CLI
  - `azd infra import/export/validate` (không tồn tại) → đã xóa hoặc thay bằng các phương án hợp lệ
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` các cờ (không tồn tại) → đã xóa
  - `azd provision --what-if/--rollback` các cờ (không tồn tại) → đã cập nhật để sử dụng `--preview`
  - `azd config validate` (không tồn tại) → được thay bằng `azd config list`
  - `azd info`, `azd history`, `azd metrics` (không tồn tại) → đã xóa

- **📚 Các tệp được cập nhật để sửa lệnh**:
  - `resources/cheat-sheet.md`: Cải tổ lớn phần tham chiếu lệnh
  - `docs/deployment/deployment-guide.md`: Sửa các chiến lược khôi phục và triển khai
  - `docs/troubleshooting/debugging.md`: Sửa các phần phân tích nhật ký
  - `docs/troubleshooting/common-issues.md`: Cập nhật các lệnh khắc phục sự cố
  - `docs/troubleshooting/ai-troubleshooting.md`: Sửa phần gỡ lỗi AZD
  - `docs/getting-started/azd-basics.md`: Sửa các lệnh giám sát
  - `docs/getting-started/first-project.md`: Cập nhật các ví dụ về giám sát và gỡ lỗi
  - `docs/getting-started/installation.md`: Sửa các ví dụ về trợ giúp và phiên bản
  - `docs/pre-deployment/application-insights.md`: Sửa các lệnh xem nhật ký
  - `docs/pre-deployment/coordination-patterns.md`: Sửa các lệnh gỡ lỗi tác tử

- **📝 Đã cập nhật tham chiếu phiên bản**: 
  - `docs/getting-started/installation.md`: Đổi `1.5.0` phiên bản được ghi cố định thành phiên bản tổng quát `1.x.x` kèm liên kết đến các bản phát hành

#### Đã thay đổi
- **Chiến lược khôi phục**: Đã cập nhật tài liệu để sử dụng phương thức khôi phục dựa trên Git (AZD không có chức năng khôi phục tích hợp sẵn)
- **Xem nhật ký**: Đã thay thế các tham chiếu đến `azd logs` bằng `azd monitor --logs`, `azd monitor --live`, cùng các lệnh Azure CLI
- **Phần hiệu năng**: Đã xóa các cờ song song/và triển khai tăng dần không tồn tại, đồng thời đưa ra các phương án thay thế hợp lệ

#### Chi tiết kỹ thuật
- **Các lệnh AZD hợp lệ**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Các cờ azd monitor hợp lệ**: `--live`, `--logs`, `--overview`
- **Các tính năng đã xóa**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Ghi chú
- **Xác minh**: Các lệnh đã được xác thực với Azure Developer CLI v1.23.x

---

### [v3.9.0] - 2026-02-05

#### Cập nhật về hoàn thành workshop và chất lượng tài liệu
**Phiên bản này hoàn thiện các mô-đun workshop tương tác, sửa mọi liên kết tài liệu bị hỏng và nâng cao chất lượng nội dung tổng thể dành cho các nhà phát triển AI sử dụng Microsoft AZD.**

#### Đã thêm
- **📝 CONTRIBUTING.md**: Tài liệu hướng dẫn đóng góp mới bao gồm:
  - Hướng dẫn rõ ràng về cách báo cáo sự cố và đề xuất thay đổi
  - Tiêu chuẩn tài liệu cho nội dung mới
  - Hướng dẫn về ví dụ mã và quy ước thông điệp commit
  - Thông tin về sự tham gia cộng đồng

#### Đã hoàn thành
- **🎯 Mô-đun workshop 7 (Tổng kết)**: Mô-đun tổng kết đã hoàn thiện, bao gồm:
  - Tóm tắt toàn diện những nội dung đã hoàn thành trong workshop
  - Phần tổng kết các khái niệm cốt lõi đã nắm vững, bao gồm AZD, mẫu và Microsoft Foundry
  - Các đề xuất để tiếp tục hành trình học tập
  - Bài tập thử thách trong workshop kèm mức độ khó
  - Liên kết góp ý và hỗ trợ từ cộng đồng

- **📚 Mô-đun workshop 3 (Phân tích cấu trúc)**: Đã cập nhật mục tiêu học tập, bao gồm:
  - Hướng dẫn kích hoạt GitHub Copilot với máy chủ MCP
  - Tìm hiểu cấu trúc thư mục mẫu AZD
  - Hạ tầng dưới dạng mã (Bicep) các mẫu tổ chức
  - Hướng dẫn thực hành trong phòng lab

- **🔧 Mô-đun workshop 6 (Gỡ bỏ)**: Đã hoàn thiện, bao gồm:
  - Mục tiêu dọn dẹp tài nguyên và quản lý chi phí
  - `azd down` cách sử dụng để hủy cấp phát hạ tầng an toàn
  - Hướng dẫn khôi phục các dịch vụ nhận thức đã xóa mềm
  - Gợi ý khám phá thêm về GitHub Copilot và Azure Portal

#### Đã sửa
- **🔗 Sửa liên kết bị hỏng**: Đã xử lý hơn 15 liên kết tài liệu nội bộ bị hỏng:
  - `docs/ai-foundry/ai-model-deployment.md`: Đã sửa đường dẫn đến microsoft-foundry-integration.md
  - `docs/troubleshooting/ai-troubleshooting.md`: Đã sửa đường dẫn ai-model-deployment.md và production-ai-practices.md
  - `docs/getting-started/first-project.md`: Đã thay cicd-integration.md không tồn tại bằng deployment-guide.md
  - `examples/retail-scenario.md`: Đã sửa đường dẫn đến FAQ và hướng dẫn khắc phục sự cố
  - `examples/container-app/microservices/README.md`: Đã sửa đường dẫn đến trang chủ khóa học và hướng dẫn triển khai
  - `resources/faq.md` và `resources/glossary.md`: Đã cập nhật tham chiếu đến chương AI
  - `course-outline.md`: Đã sửa tham chiếu đến hướng dẫn giảng viên và bài lab workshop AI

- **📅 Biểu ngữ trạng thái workshop**: Đã cập nhật từ “Đang xây dựng” thành trạng thái workshop đang hoạt động, kèm ngày tháng 2 năm 2026

- **🔗 Điều hướng workshop**: Đã sửa các liên kết điều hướng bị hỏng trong README.md của workshop, vốn trỏ đến thư mục lab-1-azd-basics không tồn tại

#### Đã thay đổi
- **Phần trình bày workshop**: Đã xóa cảnh báo “đang xây dựng”; workshop hiện đã hoàn tất và sẵn sàng sử dụng
- **Tính nhất quán trong điều hướng**: Đảm bảo tất cả mô-đun workshop đều có điều hướng liên mô-đun phù hợp
- **Tham chiếu lộ trình học tập**: Đã cập nhật tham chiếu chéo giữa các chương để sử dụng đúng đường dẫn microsoft-foundry

#### Đã xác thực
- ✅ Tất cả tệp Markdown tiếng Anh đều có liên kết nội bộ hợp lệ
- ✅ Các mô-đun workshop 0–7 đã hoàn tất và có mục tiêu học tập
- ✅ Điều hướng giữa các chương và mô-đun hoạt động chính xác
- ✅ Nội dung phù hợp với các nhà phát triển AI sử dụng Microsoft AZD
- ✅ Ngôn ngữ và cấu trúc thân thiện với người mới bắt đầu được duy trì xuyên suốt
- ✅ CONTRIBUTING.md cung cấp hướng dẫn rõ ràng cho những người đóng góp trong cộng đồng

#### Triển khai kỹ thuật
- **Xác thực liên kết**: Tập lệnh PowerShell tự động đã xác minh tất cả liên kết nội bộ .md
- **Đánh giá nội dung**: Đánh giá thủ công mức độ hoàn thiện của workshop và tính phù hợp với người mới bắt đầu
- **Hệ thống điều hướng**: Đã áp dụng các mẫu điều hướng chương và mô-đun nhất quán

#### Ghi chú
- **Phạm vi**: Các thay đổi chỉ áp dụng cho tài liệu tiếng Anh
- **Bản dịch**: Các thư mục bản dịch không được cập nhật trong phiên bản này (bản dịch tự động sẽ được đồng bộ sau)
- **Thời lượng workshop**: Workshop hoàn chỉnh hiện cung cấp 3–4 giờ học thực hành

---

### [v3.8.0] - 2025-11-19

#### Tài liệu nâng cao: Giám sát, bảo mật và mô hình đa tác tử
**Phiên bản này bổ sung các bài học hạng A toàn diện về tích hợp Application Insights, các mẫu xác thực và điều phối đa tác tử cho hoạt động triển khai thực tế.**

#### Đã thêm
- **📊 Bài học tích hợp Application Insights**: trong `docs/pre-deployment/application-insights.md`:
  - Triển khai tập trung vào AZD với khả năng tự động cấp phát
  - Các mẫu Bicep hoàn chỉnh cho Application Insights + Log Analytics
  - Các ứng dụng Python hoạt động với telemetry tùy chỉnh (Hơn 1.200 dòng)
  - AI/các mẫu giám sát LLM (Mô hình Microsoft Foundry theo dõi token/theo dõi chi phí)
  - 6 sơ đồ Mermaid (kiến trúc, truy vết phân tán, luồng telemetry)
  - 3 bài tập thực hành (cảnh báo, bảng điều khiển, giám sát AI)
  - Các ví dụ truy vấn Kusto và chiến lược tối ưu hóa chi phí
  - Phát trực tuyến chỉ số trực tiếp và gỡ lỗi theo thời gian thực
  - Thời lượng học 40–50 phút với các mẫu sẵn sàng cho môi trường thực tế

- **🔐 Bài học về mẫu xác thực và bảo mật**: trong `docs/getting-started/authsecurity.md`:
  - 3 mẫu xác thực (chuỗi kết nối, Key Vault, danh tính được quản lý)
  - Các mẫu hạ tầng Bicep hoàn chỉnh để triển khai an toàn
  - Mã ứng dụng Node.js tích hợp Azure SDK
  - 3 bài tập hoàn chỉnh (bật danh tính được quản lý, danh tính do người dùng gán, luân chuyển Key Vault)
  - Các phương pháp bảo mật tốt nhất và cấu hình RBAC
  - Hướng dẫn khắc phục sự cố và phân tích chi phí
  - Các mẫu xác thực không mật khẩu sẵn sàng cho môi trường thực tế

- **🤖 Bài học về mẫu điều phối đa tác tử**: trong `docs/pre-deployment/coordination-patterns.md`:
  - 5 mẫu điều phối (tuần tự, song song, phân cấp, hướng sự kiện, đồng thuận)
  - Triển khai dịch vụ điều phối hoàn chỉnh (Python/Flask, hơn 1.500 dòng)
  - 3 phần triển khai tác tử chuyên biệt (Nghiên cứu, Biên tập, Chỉnh sửa)
  - Tích hợp Service Bus để xếp hàng thông điệp
  - Quản lý trạng thái Cosmos DB cho các hệ thống phân tán
  - 6 sơ đồ Mermaid minh họa tương tác giữa các tác tử
  - 3 bài tập nâng cao (xử lý hết thời gian chờ, logic thử lại, cầu dao)
  - Phân tích chi phí ($240-565/tháng) kèm các chiến lược tối ưu hóa
  - Tích hợp Application Insights để giám sát

#### Đã nâng cao
- **Chương trước khi triển khai**: Hiện bao gồm các mẫu giám sát và điều phối toàn diện
- **Chương Bắt đầu**: Được nâng cao với các mẫu xác thực chuyên nghiệp
- **Mức độ sẵn sàng cho môi trường thực tế**: Phạm vi bao quát đầy đủ từ bảo mật đến khả năng quan sát
- **Đề cương khóa học**: Đã cập nhật để tham chiếu các bài học mới trong Chương 3 và 6

#### Đã thay đổi
- **Lộ trình học tập**: Tích hợp bảo mật và giám sát xuyên suốt khóa học tốt hơn
- **Chất lượng tài liệu**: Tiêu chuẩn hạng A nhất quán (95-97%) trong các bài học mới
- **Các mẫu cho môi trường thực tế**: Phạm vi bao quát đầu-cuối hoàn chỉnh cho triển khai doanh nghiệp

#### Đã cải thiện
- **Trải nghiệm nhà phát triển**: Lộ trình rõ ràng từ phát triển đến giám sát trong môi trường thực tế
- **Tiêu chuẩn bảo mật**: Các mẫu chuyên nghiệp để quản lý xác thực và bí mật
- **Khả năng quan sát**: Tích hợp Application Insights hoàn chỉnh với AZD
- **Khối lượng công việc AI**: Giám sát chuyên biệt cho Microsoft Foundry Models và hệ thống đa tác tử

#### Đã xác thực
- ✅ Tất cả bài học đều có mã hoàn chỉnh, hoạt động được (không chỉ là các đoạn mã)
- ✅ Sơ đồ Mermaid hỗ trợ học trực quan (tổng cộng 19 sơ đồ trong 3 bài học)
- ✅ Bài tập thực hành kèm các bước xác minh (tổng cộng 9 bài)
- ✅ Các mẫu Bicep sẵn sàng cho môi trường thực tế, có thể triển khai bằng `azd up`
- ✅ Phân tích chi phí và chiến lược tối ưu hóa
- ✅ Hướng dẫn khắc phục sự cố và các phương pháp tốt nhất
- ✅ Các điểm kiểm tra kiến thức kèm lệnh xác minh

#### Kết quả chấm điểm tài liệu
- **docs/pre-deployment/application-insights.md**: - Hướng dẫn giám sát toàn diện
- **docs/getting-started/authsecurity.md**: - Các mẫu bảo mật chuyên nghiệp
- **docs/pre-deployment/coordination-patterns.md**: - Kiến trúc đa tác tử nâng cao
- **Nội dung mới tổng thể**: - Các tiêu chuẩn chất lượng cao nhất quán

#### Triển khai kỹ thuật
- **Application Insights**: Phân tích nhật ký + đo từ xa tùy chỉnh + theo dõi phân tán
- **Xác thực**: Managed Identity + Key Vault + các mẫu RBAC
- **Đa tác tử**: Service Bus + Cosmos DB + Container Apps + điều phối
- **Giám sát**: Chỉ số trực tiếp + truy vấn Kusto + cảnh báo + bảng điều khiển
- **Quản lý chi phí**: Chiến lược lấy mẫu, chính sách lưu giữ, kiểm soát ngân sách

### [v3.7.0] - 2025-11-19

#### Cải thiện chất lượng tài liệu và ví dụ mới về Microsoft Foundry Models
**Phiên bản này nâng cao chất lượng tài liệu trên toàn bộ kho lưu trữ và bổ sung ví dụ triển khai Microsoft Foundry Models hoàn chỉnh với giao diện trò chuyện gpt-4.1.**

#### Đã bổ sung
- **🤖 Ví dụ trò chuyện Microsoft Foundry Models**: Triển khai gpt-4.1 hoàn chỉnh với bản triển khai hoạt động trong `examples/azure-openai-chat/`:
  - Hạ tầng Microsoft Foundry Models hoàn chỉnh (Triển khai mô hình gpt-4.1)
  - Giao diện trò chuyện dòng lệnh Python có lịch sử hội thoại
  - Tích hợp Key Vault để lưu trữ khóa API an toàn
  - Theo dõi mức sử dụng token và ước tính chi phí
  - Giới hạn tốc độ và xử lý lỗi
  - README toàn diện với hướng dẫn triển khai trong 35–45 phút
  - 11 tệp sẵn sàng cho môi trường production (Mẫu Bicep, ứng dụng Python, cấu hình)
- **📚 Bài tập thực hành tài liệu**: Đã thêm các bài tập thực hành vào hướng dẫn cấu hình:
  - Bài tập 1: Cấu hình nhiều môi trường (15 phút)
  - Bài tập 2: Thực hành quản lý bí mật (10 phút)
  - Tiêu chí thành công và các bước xác minh rõ ràng
- **✅ Xác minh triển khai**: Đã thêm phần xác minh vào hướng dẫn triển khai:
  - Quy trình kiểm tra tình trạng
  - Danh sách kiểm tra tiêu chí thành công
  - Kết quả dự kiến cho tất cả lệnh triển khai
  - Tài liệu tham khảo nhanh để khắc phục sự cố

#### Được nâng cao
- **ví dụ/README.md**: Đã cập nhật để đạt chất lượng hạng A (93%):
  - Đã thêm azure-openai-chat vào tất cả các phần liên quan
  - Cập nhật số lượng ví dụ cục bộ từ 3 lên 4
  - Đã thêm vào bảng Ví dụ ứng dụng AI
  - Đã tích hợp vào Bắt đầu nhanh dành cho người dùng trung cấp
  - Đã thêm vào phần Mẫu Microsoft Foundry
  - Đã cập nhật Ma trận so sánh và các phần tìm hiểu công nghệ
- **Chất lượng tài liệu**: Đã cải thiện từ B+ (87%) → A- (92%) trên thư mục docs:
  - Đã thêm kết quả dự kiến vào các ví dụ lệnh quan trọng
  - Đã thêm các bước xác minh cho những thay đổi cấu hình
  - Nâng cao trải nghiệm học tập thực hành bằng các bài tập ứng dụng

#### Đã thay đổi
- **Lộ trình học tập**: Tích hợp tốt hơn các ví dụ AI cho người học trình độ trung cấp
- **Cấu trúc tài liệu**: Các bài tập có tính ứng dụng cao hơn với kết quả rõ ràng
- **Quy trình xác minh**: Đã bổ sung tiêu chí thành công cụ thể vào các quy trình chính

#### Được cải thiện
- **Trải nghiệm nhà phát triển**: Việc triển khai Microsoft Foundry Models hiện mất 35–45 phút (so với 60–90 phút đối với các giải pháp thay thế phức tạp)
- **Minh bạch về chi phí**: Ước tính chi phí rõ ràng ($50-200/tháng) cho ví dụ Microsoft Foundry Models
- **Lộ trình học tập**: Nhà phát triển AI có điểm khởi đầu rõ ràng với azure-openai-chat
- **Tiêu chuẩn tài liệu**: Kết quả dự kiến và các bước xác minh nhất quán

#### Đã xác thực
- ✅ Ví dụ Microsoft Foundry Models hoạt động đầy đủ với `azd up`
- ✅ Cả 11 tệp triển khai đều đúng cú pháp
- ✅ Hướng dẫn trong README khớp với trải nghiệm triển khai thực tế
- ✅ Đã cập nhật liên kết tài liệu tại hơn 8 vị trí
- ✅ Chỉ mục ví dụ phản ánh chính xác 4 ví dụ cục bộ
- ✅ Không có liên kết ngoài trùng lặp trong các bảng
- ✅ Tất cả tham chiếu điều hướng đều chính xác

#### Triển khai kỹ thuật
- **Kiến trúc Microsoft Foundry Models**: Mẫu gpt-4.1 + Key Vault + Container Apps
- **Bảo mật**: Sẵn sàng dùng Managed Identity, bí mật được lưu trong Key Vault
- **Giám sát**: Tích hợp Application Insights
- **Quản lý chi phí**: Theo dõi token và tối ưu hóa mức sử dụng
- **Triển khai**: Một `azd up` lệnh để thiết lập hoàn chỉnh

### [v3.6.0] - 2025-11-19

#### Bản cập nhật lớn: Ví dụ triển khai Container App
**Phiên bản này giới thiệu các ví dụ triển khai ứng dụng container toàn diện, sẵn sàng cho môi trường production bằng Azure Developer CLI (AZD)với tài liệu đầy đủ và tích hợp vào lộ trình học tập.**

#### Đã bổ sung
- **🚀 Ví dụ về Container App**: Các ví dụ cục bộ mới trong `examples/container-app/`:
  - [Hướng dẫn tổng quan](examples/container-app/README.md): Tổng quan đầy đủ về triển khai ứng dụng container, bắt đầu nhanh, môi trường production và các mẫu nâng cao
  - [API Flask đơn giản](../../examples/container-app/simple-flask-api): API REST thân thiện với người mới bắt đầu, có khả năng thu về 0, đầu dò tình trạng, giám sát và hướng dẫn khắc phục sự cố
  - [Kiến trúc vi dịch vụ](../../examples/container-app/microservices): Triển khai nhiều dịch vụ sẵn sàng cho môi trường production (API Gateway, Product, Order, User, Notification), nhắn tin bất đồng bộ, Service Bus, Cosmos DB, Azure SQL, theo dõi phân tán, blue-green/triển khai canary
- **Các phương pháp hay nhất**: Bảo mật, giám sát, tối ưu hóa chi phí và CI/Hướng dẫn CD cho khối lượng công việc dạng container
- **Mẫu mã**: Hoàn chỉnh `azure.yaml`, mẫu Bicep và bản triển khai dịch vụ đa ngôn ngữ (Python, Node.js, C#, Go)
- **Kiểm thử và khắc phục sự cố**: Kịch bản kiểm thử đầu cuối, lệnh giám sát, hướng dẫn khắc phục sự cố

#### Đã thay đổi
- **README.md**: Đã cập nhật để giới thiệu và liên kết các ví dụ container app mới trong mục "Ví dụ cục bộ - Ứng dụng container"
- **ví dụ/README.md**: Đã cập nhật để làm nổi bật các ví dụ container app, thêm mục vào ma trận so sánh và cập nhật các tham chiếu công nghệ/và kiến trúc
- **Đề cương khóa học và hướng dẫn học tập**: Đã cập nhật để tham chiếu các ví dụ container app mới và mẫu triển khai trong những chương liên quan

#### Đã xác thực
- ✅ Tất cả ví dụ mới đều có thể triển khai bằng `azd up` và tuân theo các phương pháp hay nhất
- ✅ Đã cập nhật liên kết chéo và điều hướng trong tài liệu
- ✅ Các ví dụ bao quát từ tình huống cho người mới bắt đầu đến nâng cao, bao gồm vi dịch vụ production

#### Ghi chú
- **Phạm vi**: Chỉ tài liệu và ví dụ bằng tiếng Anh
- **Các bước tiếp theo**: Mở rộng với các mẫu container nâng cao bổ sung và tự động hóa CI/CD trong các bản phát hành tương lai

### [v3.5.0] - 2025-11-19

#### Đổi thương hiệu sản phẩm: Microsoft Foundry
**Phiên bản này thực hiện thay đổi tên sản phẩm toàn diện từ "Microsoft Foundry" thành "Microsoft Foundry" trên toàn bộ tài liệu tiếng Anh, phản ánh việc đổi thương hiệu chính thức của Microsoft.**

#### Đã thay đổi
- **🔄 Cập nhật tên sản phẩm**: Đổi thương hiệu hoàn toàn từ "Microsoft Foundry" thành "Microsoft Foundry"
  - Đã cập nhật tất cả tham chiếu trong tài liệu tiếng Anh ở `docs/` thư mục
  - Đã đổi tên thư mục: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Đã đổi tên tệp: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Tổng cộng: 23 tham chiếu nội dung được cập nhật trong 7 tệp tài liệu

- **📁 Thay đổi cấu trúc thư mục**:
  - `docs/ai-foundry/` đã đổi tên thành `docs/microsoft-foundry/`
  - Đã cập nhật tất cả tham chiếu chéo để phản ánh cấu trúc thư mục mới
  - Đã xác thực liên kết điều hướng trên toàn bộ tài liệu

- **📄 Đổi tên tệp**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Đã cập nhật tất cả liên kết nội bộ để tham chiếu tên tệp mới

#### Các tệp đã cập nhật
- **Tài liệu chương** (7 tệp):
  - `docs/microsoft-foundry/ai-model-deployment.md` - Đã cập nhật 3 liên kết điều hướng
  - `docs/microsoft-foundry/ai-workshop-lab.md` - Đã cập nhật 4 tham chiếu tên sản phẩm
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Đã dùng Microsoft Foundry từ trước (từ các bản cập nhật trước)
  - `docs/microsoft-foundry/production-ai-practices.md` - Đã cập nhật 3 tham chiếu (tổng quan, phản hồi cộng đồng, tài liệu)
  - `docs/getting-started/azd-basics.md` - Đã cập nhật 4 liên kết tham chiếu chéo
  - `docs/getting-started/first-project.md` - Đã cập nhật 2 liên kết điều hướng chương
  - `docs/getting-started/installation.md` - Đã cập nhật 2 liên kết đến chương tiếp theo
  - `docs/troubleshooting/ai-troubleshooting.md` - Đã cập nhật 3 tham chiếu (điều hướng, cộng đồng Discord)
  - `docs/troubleshooting/common-issues.md` - Đã cập nhật 1 liên kết điều hướng
  - `docs/troubleshooting/debugging.md` - Đã cập nhật 1 liên kết điều hướng

- **Tệp cấu trúc khóa học** (2 tệp):
  - `README.md` - Đã cập nhật 17 tham chiếu (tổng quan khóa học, tiêu đề chương, phần mẫu, thông tin cộng đồng)
  - `course-outline.md` - Đã cập nhật 14 tham chiếu (tổng quan, mục tiêu học tập, tài nguyên chương)

#### Đã xác thực
- ✅ Không còn tham chiếu nào đến đường dẫn thư mục "ai-foundry" trong tài liệu tiếng Anh
- ✅ Không còn tham chiếu nào đến tên sản phẩm "Microsoft Foundry" trong tài liệu tiếng Anh
- ✅ Tất cả liên kết điều hướng hoạt động với cấu trúc thư mục mới
- ✅ Đã đổi tên tệp và thư mục thành công
- ✅ Đã xác thực tham chiếu chéo giữa các chương

#### Ghi chú
- **Phạm vi**: Các thay đổi chỉ được áp dụng cho tài liệu tiếng Anh trong `docs/` thư mục
- **Bản dịch**: Các thư mục bản dịch (`translations/`) không được cập nhật trong phiên bản này
- **Workshop**: Tài liệu workshop (`workshop/`) không được cập nhật trong phiên bản này
- **Ví dụ**: Các tệp ví dụ có thể vẫn tham chiếu cách đặt tên cũ (sẽ được xử lý trong bản cập nhật tương lai)
- **Liên kết ngoài**: URL bên ngoài và tham chiếu đến kho lưu trữ GitHub không thay đổi

#### Hướng dẫn di chuyển dành cho cộng tác viên
Nếu bạn có các nhánh cục bộ hoặc tài liệu tham chiếu đến cấu trúc cũ:
1. Cập nhật tham chiếu thư mục: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Cập nhật tham chiếu tệp: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Thay tên sản phẩm: "Microsoft Foundry" → "Microsoft Foundry"
4. Xác thực để đảm bảo tất cả liên kết tài liệu nội bộ vẫn hoạt động

---

### [v3.4.0] - 2025-10-24

#### Nâng cao chức năng xem trước và xác thực hạ tầng
**Phiên bản này giới thiệu hỗ trợ toàn diện cho tính năng xem trước mới của Azure Developer CLI và nâng cao trải nghiệm người dùng workshop.**

#### Đã bổ sung
- **🧪 Tài liệu về tính năng azd provision --preview**: Hướng dẫn toàn diện về khả năng xem trước hạ tầng mới
  - Tham chiếu lệnh và ví dụ sử dụng trong tài liệu hướng dẫn nhanh
  - Tích hợp chi tiết vào hướng dẫn cấp phát, kèm trường hợp sử dụng và lợi ích
  - Tích hợp kiểm tra trước khi triển khai để xác thực an toàn hơn
  - Cập nhật hướng dẫn bắt đầu với các phương pháp triển khai ưu tiên an toàn
- **🚧 Biểu ngữ trạng thái workshop**: Biểu ngữ HTML chuyên nghiệp cho biết trạng thái phát triển workshop
  - Thiết kế chuyển sắc cùng biểu tượng thi công để truyền đạt rõ ràng cho người dùng
  - Dấu thời gian cập nhật lần cuối để đảm bảo tính minh bạch
  - Thiết kế tương thích với thiết bị di động cho mọi loại thiết bị

#### Được nâng cao
- **An toàn hạ tầng**: Đã tích hợp chức năng xem trước xuyên suốt tài liệu triển khai
- **Xác thực trước khi triển khai**: Các tập lệnh tự động hiện bao gồm kiểm thử xem trước hạ tầng
- **Quy trình làm việc của nhà phát triển**: Đã cập nhật trình tự lệnh để đưa bước xem trước vào các phương pháp hay nhất
- **Trải nghiệm workshop**: Giúp người dùng hiểu rõ tình trạng phát triển nội dung

#### Đã thay đổi
- **Phương pháp hay nhất khi triển khai**: Quy trình ưu tiên xem trước hiện là phương pháp được khuyến nghị
- **Luồng tài liệu**: Đưa bước xác thực hạ tầng lên sớm hơn trong quá trình học
- **Cách trình bày workshop**: Truyền đạt trạng thái chuyên nghiệp với mốc thời gian phát triển rõ ràng

#### Được cải thiện
- **Phương pháp ưu tiên an toàn**: Giờ đây có thể xác thực các thay đổi hạ tầng trước khi triển khai
- **Cộng tác nhóm**: Có thể chia sẻ kết quả xem trước để đánh giá và phê duyệt
- **Nhận thức về chi phí**: Hiểu rõ hơn chi phí tài nguyên trước khi cấp phát
- **Giảm thiểu rủi ro**: Giảm lỗi triển khai nhờ xác thực trước

#### Triển khai kỹ thuật
- **Tích hợp nhiều tài liệu**: Đã ghi lại tính năng xem trước trong 4 tệp quan trọng
- **Mẫu lệnh**: Cú pháp và ví dụ nhất quán xuyên suốt tài liệu
- **Tích hợp phương pháp hay nhất**: Đưa chức năng xem trước vào quy trình và tập lệnh xác thực
- **Chỉ báo trực quan**: Đánh dấu tính năng MỚI rõ ràng để người dùng dễ tìm thấy

#### Hạ tầng workshop
- **Truyền đạt trạng thái**: Biểu ngữ HTML chuyên nghiệp với kiểu trình bày chuyển sắc
- **Trải nghiệm người dùng**: Trạng thái phát triển rõ ràng giúp tránh nhầm lẫn
- **Trình bày chuyên nghiệp**: Duy trì uy tín của kho lưu trữ đồng thời thiết lập kỳ vọng
- **Minh bạch về tiến độ**: Dấu thời gian cập nhật lần cuối vào tháng 10 năm 2025 để đảm bảo trách nhiệm giải trình

### [v3.3.0] - 2025-09-24

#### Nâng cao tài liệu workshop và trải nghiệm học tập tương tác
**Phiên bản này giới thiệu tài liệu workshop toàn diện với hướng dẫn tương tác trên trình duyệt và lộ trình học tập có cấu trúc.**

#### Đã bổ sung
- **🎥 Hướng dẫn workshop tương tác**: Trải nghiệm workshop trên trình duyệt với khả năng xem trước MkDocs
- **📝 Hướng dẫn workshop có cấu trúc**: Lộ trình học tập có hướng dẫn gồm 7 bước, từ khám phá đến tùy chỉnh
  - 0-Giới thiệu: Tổng quan và thiết lập workshop
  - 1-Chọn-Mẫu-AI: Khám phá và lựa chọn mẫu
  - 2-Xác-thực-Mẫu-AI: Quy trình triển khai và xác thực
  - 3-Phân-tích-Mẫu-AI: Tìm hiểu kiến trúc mẫu
  - 4-Cấu-hình-Mẫu-AI: Cấu hình và tùy chỉnh
  - 5-Tùy-chỉnh-Mẫu-AI: Các điều chỉnh và lần lặp nâng cao
  - 6-Gỡ-bỏ-Hạ-tầng: Dọn dẹp và quản lý tài nguyên
  - 7-Tổng-kết: Tóm tắt và các bước tiếp theo
- **🛠️ Công cụ workshop**: Cấu hình MkDocs với giao diện Material để nâng cao trải nghiệm học tập
- **🎯 Lộ trình học tập thực hành**: Phương pháp gồm 3 bước (Khám phá → Triển khai → Tùy chỉnh)
- **📱 Tích hợp GitHub Codespaces**: Thiết lập môi trường phát triển liền mạch

#### Được nâng cao
- **Phòng thực hành AI**: Mở rộng với trải nghiệm học tập có cấu trúc toàn diện kéo dài 2–3 giờ
- **Tài liệu workshop**: Trình bày chuyên nghiệp với điều hướng và hình ảnh hỗ trợ
- **Tiến trình học tập**: Hướng dẫn từng bước rõ ràng từ chọn mẫu đến triển khai production
- **Trải nghiệm nhà phát triển**: Tích hợp công cụ để tinh giản quy trình phát triển

#### Được cải thiện
- **Khả năng tiếp cận**: Giao diện trên trình duyệt có chức năng tìm kiếm, sao chép và chuyển đổi giao diện
- **Học theo tiến độ cá nhân**: Cấu trúc workshop linh hoạt, phù hợp với nhiều tốc độ học khác nhau
- **Ứng dụng thực tế**: Các tình huống triển khai mẫu AI trong thực tế
- **Tích hợp cộng đồng**: Tích hợp Discord để hỗ trợ và cộng tác trong workshop

#### Tính năng workshop
- **Tìm kiếm tích hợp**: Nhanh chóng tìm kiếm từ khóa và bài học
- **Sao chép khối mã**: Tính năng di chuột để sao chép cho tất cả ví dụ mã
- **Chuyển đổi giao diện**: Tối/hỗ trợ chế độ sáng cho các tùy chọn khác nhau
- **Tài nguyên trực quan**: Ảnh chụp màn hình và sơ đồ giúp dễ hiểu hơn
- **Tích hợp trợ giúp**: Truy cập trực tiếp Discord để nhận hỗ trợ từ cộng đồng

### [v3.2.0] - 2025-09-17

#### Tái cấu trúc điều hướng toàn diện và hệ thống học tập theo chương
**Phiên bản này giới thiệu cấu trúc học tập toàn diện theo chương, cùng hệ thống điều hướng được nâng cao trong toàn bộ kho lưu trữ.**

#### Đã thêm
- **📚 Hệ thống học tập theo chương**: Tái cấu trúc toàn bộ khóa học thành 8 chương học tập theo trình tự tăng dần
  - Chương 1: Nền tảng và bắt đầu nhanh (⭐ - 30-45 phút)
  - Chương 2: Phát triển ưu tiên AI (⭐⭐ - 1-2 giờ)
  - Chương 3: Cấu hình và xác thực (⭐⭐ - 45-60 phút)
  - Chương 4: Hạ tầng dưới dạng mã và triển khai (⭐⭐⭐ - 1-1,5 giờ)
  - Chương 5: Giải pháp AI đa tác tử (⭐⭐⭐⭐ - 2-3 giờ)
  - Chương 6: Xác thực và lập kế hoạch trước khi triển khai (⭐⭐ - 1 giờ)
  - Chương 7: Khắc phục sự cố và gỡ lỗi (⭐⭐ - 1-1,5 giờ)
  - Chương 8: Mô hình cho môi trường sản xuất và doanh nghiệp (⭐⭐⭐⭐ - 2-3 giờ)
- **📚 Hệ thống điều hướng toàn diện**: Tiêu đề và chân trang điều hướng nhất quán trên toàn bộ tài liệu
- **🎯 Theo dõi tiến độ**: Danh sách kiểm tra hoàn thành khóa học và hệ thống xác minh việc học
- **🗺️ Hướng dẫn lộ trình học tập**: Các điểm bắt đầu rõ ràng cho những mức độ kinh nghiệm và mục tiêu khác nhau
- **🔗 Điều hướng tham chiếu chéo**: Các chương liên quan và điều kiện tiên quyết được liên kết rõ ràng

#### Được nâng cao
- **Cấu trúc README**: Chuyển đổi thành nền tảng học tập có cấu trúc và tổ chức theo chương
- **Điều hướng tài liệu**: Mỗi trang hiện có thông tin về chương và hướng dẫn tiến trình học
- **Tổ chức mẫu**: Ví dụ và mẫu được gắn với các chương học tập phù hợp
- **Tích hợp tài nguyên**: Bảng tóm tắt, FAQ và hướng dẫn học tập được kết nối với các chương liên quan
- **Tích hợp hội thảo**: Bài thực hành được liên kết với mục tiêu học tập của nhiều chương

#### Đã thay đổi
- **Tiến trình học tập**: Chuyển từ tài liệu tuyến tính sang hình thức học tập linh hoạt theo chương
- **Vị trí nội dung cấu hình**: Đưa hướng dẫn cấu hình thành Chương 3 để có tiến trình học tập hợp lý hơn
- **Tích hợp nội dung AI**: Tích hợp nội dung chuyên biệt về AI tốt hơn trong suốt hành trình học tập
- **Nội dung môi trường sản xuất**: Các mô hình nâng cao được tập hợp trong Chương 8 dành cho người học cấp doanh nghiệp

#### Được cải thiện
- **Trải nghiệm người dùng**: Dấu vết điều hướng rõ ràng và chỉ báo tiến trình chương
- **Khả năng tiếp cận**: Mô hình điều hướng nhất quán giúp di chuyển trong khóa học dễ dàng hơn
- **Trình bày chuyên nghiệp**: Cấu trúc khóa học theo phong cách đại học, phù hợp cho đào tạo học thuật và doanh nghiệp
- **Hiệu quả học tập**: Giảm thời gian tìm nội dung phù hợp nhờ tổ chức được cải thiện

#### Triển khai kỹ thuật
- **Tiêu đề điều hướng**: Chuẩn hóa điều hướng chương trên hơn 40 tệp tài liệu
- **Điều hướng chân trang**: Hướng dẫn tiến trình và chỉ báo hoàn thành chương nhất quán
- **Liên kết chéo**: Hệ thống liên kết nội bộ toàn diện kết nối các khái niệm liên quan
- **Ánh xạ chương**: Mẫu và ví dụ được liên kết rõ ràng với mục tiêu học tập

#### Nâng cao hướng dẫn học tập
- **📚 Mục tiêu học tập toàn diện**: Tái cấu trúc hướng dẫn học tập để phù hợp với hệ thống 8 chương
- **🎯 Đánh giá theo chương**: Mỗi chương có các mục tiêu học tập cụ thể và bài tập thực hành
- **📋 Theo dõi tiến độ**: Lịch học hàng tuần với kết quả có thể đo lường và danh sách kiểm tra hoàn thành
- **❓ Câu hỏi đánh giá**: Câu hỏi xác minh kiến thức cho từng chương, gắn với kết quả chuyên môn
- **🛠️ Bài tập thực hành**: Hoạt động thực hành với các tình huống triển khai thực tế và khắc phục sự cố
- **📊 Tiến trình phát triển kỹ năng**: Lộ trình rõ ràng từ khái niệm cơ bản đến mô hình cấp doanh nghiệp, tập trung vào phát triển nghề nghiệp
- **🎓 Khung chứng nhận**: Kết quả phát triển chuyên môn và hệ thống ghi nhận của cộng đồng
- **⏱️ Quản lý thời gian**: Kế hoạch học tập có cấu trúc trong 10 tuần, kèm xác minh các mốc quan trọng

### [v3.1.0] - 2025-09-17

#### Nâng cao giải pháp AI đa tác tử
**Phiên bản này cải thiện giải pháp bán lẻ đa tác tử bằng cách đặt tên tác tử rõ ràng hơn và nâng cao tài liệu.**

#### Đã thay đổi
- **Thuật ngữ đa tác tử**: Thay "Cora agent" bằng "Customer agent" trong toàn bộ giải pháp bán lẻ đa tác tử để dễ hiểu hơn
- **Kiến trúc tác tử**: Cập nhật toàn bộ tài liệu, mẫu ARM và ví dụ mã để sử dụng cách đặt tên "Customer agent" nhất quán
- **Ví dụ cấu hình**: Hiện đại hóa các mô hình cấu hình tác tử với quy ước đặt tên được cập nhật
- **Tính nhất quán của tài liệu**: Đảm bảo mọi tham chiếu đều sử dụng tên tác tử chuyên nghiệp, mang tính mô tả

#### Được nâng cao
- **Gói mẫu ARM**: Cập nhật retail-multiagent-arm-template với các tham chiếu Customer agent
- **Sơ đồ kiến trúc**: Làm mới sơ đồ Mermaid với tên tác tử được cập nhật
- **Ví dụ mã**: Các lớp Python và ví dụ triển khai hiện sử dụng tên CustomerAgent
- **Biến môi trường**: Cập nhật tất cả tập lệnh triển khai để sử dụng CUSTOMER_AGENT_NAME theo quy ước

#### Được cải thiện
- **Trải nghiệm nhà phát triển**: Vai trò và trách nhiệm của tác tử được trình bày rõ hơn trong tài liệu
- **Sẵn sàng cho môi trường sản xuất**: Phù hợp hơn với quy ước đặt tên cấp doanh nghiệp
- **Tài liệu học tập**: Tên tác tử trực quan hơn cho mục đích giáo dục
- **Tính dễ sử dụng của mẫu**: Giúp hiểu chức năng tác tử và mô hình triển khai dễ dàng hơn

#### Chi tiết kỹ thuật
- Cập nhật sơ đồ kiến trúc Mermaid với các tham chiếu CustomerAgent
- Thay tên lớp CoraAgent bằng CustomerAgent trong các ví dụ Python
- Sửa đổi cấu hình JSON của mẫu ARM để sử dụng loại tác tử "customer"
- Cập nhật biến môi trường từ CORA_AGENT_* thành CUSTOMER_AGENT_* theo mô hình
- Làm mới tất cả lệnh triển khai và cấu hình vùng chứa

### [v3.0.0] - 2025-09-12

#### Thay đổi lớn - Tập trung vào nhà phát triển AI và tích hợp Microsoft Foundry
**Phiên bản này chuyển đổi kho lưu trữ thành tài nguyên học tập toàn diện tập trung vào AI, tích hợp Microsoft Foundry.**

#### Đã thêm
- **🤖 Lộ trình học tập ưu tiên AI**: Tái cấu trúc toàn diện, ưu tiên các nhà phát triển và kỹ sư AI
- **Hướng dẫn tích hợp Microsoft Foundry**: Tài liệu toàn diện về cách kết nối AZD với các dịch vụ Microsoft Foundry
- **Mô hình triển khai mô hình AI**: Hướng dẫn chi tiết về lựa chọn mô hình, cấu hình và chiến lược triển khai môi trường sản xuất
- **Bài thực hành hội thảo AI**: Hội thảo thực hành kéo dài 2-3 giờ về chuyển đổi ứng dụng AI thành giải pháp có thể triển khai bằng AZD
- **Các phương pháp tối ưu cho AI trong môi trường sản xuất**: Mô hình sẵn sàng cho doanh nghiệp để mở rộng quy mô, giám sát và bảo mật khối lượng công việc AI
- **Hướng dẫn khắc phục sự cố chuyên biệt cho AI**: Hướng dẫn khắc phục sự cố toàn diện cho Microsoft Foundry Models, Cognitive Services và các vấn đề triển khai AI
- **Thư viện mẫu AI**: Bộ sưu tập nổi bật các mẫu Microsoft Foundry kèm xếp hạng độ phức tạp
- **Tài liệu hội thảo**: Cấu trúc hội thảo hoàn chỉnh với bài thực hành và tài liệu tham khảo

#### Được nâng cao
- **Cấu trúc README**: Tập trung vào nhà phát triển AI, với dữ liệu mức độ quan tâm của cộng đồng 45% từ Discord của Microsoft Foundry
- **Lộ trình học tập**: Hành trình riêng dành cho nhà phát triển AI bên cạnh lộ trình truyền thống cho sinh viên và kỹ sư DevOps
- **Đề xuất mẫu**: Các mẫu AI nổi bật, bao gồm azure-search-openai-demo, contoso-chat và openai-chat-app-quickstart
- **Tích hợp cộng đồng**: Tăng cường hỗ trợ cộng đồng Discord với các kênh và thảo luận chuyên biệt về AI

#### Tập trung vào bảo mật và môi trường sản xuất
- **Mô hình Managed Identity**: Cấu hình xác thực và bảo mật chuyên biệt cho AI
- **Tối ưu hóa chi phí**: Theo dõi mức sử dụng token và kiểm soát ngân sách cho khối lượng công việc AI
- **Triển khai đa khu vực**: Chiến lược triển khai ứng dụng AI toàn cầu
- **Giám sát hiệu năng**: Chỉ số chuyên biệt cho AI và tích hợp Application Insights

#### Chất lượng tài liệu
- **Cấu trúc khóa học tuyến tính**: Tiến trình hợp lý từ người mới bắt đầu đến các mô hình triển khai AI nâng cao
- **URL đã xác thực**: Tất cả liên kết kho lưu trữ bên ngoài đã được xác minh và có thể truy cập
- **Tài liệu tham khảo đầy đủ**: Tất cả liên kết tài liệu nội bộ đã được xác thực và hoạt động
- **Sẵn sàng cho môi trường sản xuất**: Mô hình triển khai cấp doanh nghiệp với ví dụ thực tế

### [v2.0.0] - 2025-09-09

#### Thay đổi lớn - Tái cấu trúc kho lưu trữ và nâng cao tính chuyên nghiệp
**Phiên bản này đánh dấu một cuộc đại tu đáng kể về cấu trúc kho lưu trữ và cách trình bày nội dung.**

#### Đã thêm
- **Khung học tập có cấu trúc**: Tất cả các trang tài liệu hiện có các phần Giới thiệu, Mục tiêu học tập và Kết quả học tập
- **Hệ thống điều hướng**: Đã thêm liên kết Bài trước/và Bài tiếp theo trong toàn bộ tài liệu để hướng dẫn tiến trình học tập
- **Hướng dẫn học tập**: study-guide.md toàn diện với mục tiêu học tập, bài tập thực hành và tài liệu đánh giá
- **Trình bày chuyên nghiệp**: Loại bỏ toàn bộ biểu tượng emoji để cải thiện khả năng tiếp cận và hình thức chuyên nghiệp
- **Cấu trúc nội dung được nâng cao**: Cải thiện cách tổ chức và tiến trình của tài liệu học tập

#### Đã thay đổi
- **Định dạng tài liệu**: Chuẩn hóa toàn bộ tài liệu theo cấu trúc nhất quán, tập trung vào học tập
- **Luồng điều hướng**: Triển khai tiến trình hợp lý xuyên suốt tài liệu học tập
- **Trình bày nội dung**: Loại bỏ các yếu tố trang trí để thay bằng định dạng rõ ràng, chuyên nghiệp
- **Cấu trúc liên kết**: Cập nhật tất cả liên kết nội bộ để hỗ trợ hệ thống điều hướng mới

#### Được cải thiện
- **Khả năng tiếp cận**: Loại bỏ sự phụ thuộc vào emoji để tương thích tốt hơn với trình đọc màn hình
- **Diện mạo chuyên nghiệp**: Cách trình bày gọn gàng theo phong cách học thuật, phù hợp cho đào tạo doanh nghiệp
- **Trải nghiệm học tập**: Phương pháp có cấu trúc, với mục tiêu và kết quả rõ ràng cho mỗi bài học
- **Tổ chức nội dung**: Luồng nội dung hợp lý hơn và kết nối tốt hơn giữa các chủ đề liên quan

### [v1.0.0] - 2025-09-09

#### Bản phát hành đầu tiên - Kho tài liệu học tập AZD toàn diện

#### Đã thêm
- **Cấu trúc tài liệu cốt lõi**
  - Chuỗi hướng dẫn bắt đầu hoàn chỉnh
  - Tài liệu toàn diện về triển khai và cấp phát tài nguyên
  - Tài nguyên khắc phục sự cố chi tiết và hướng dẫn gỡ lỗi
  - Công cụ và quy trình xác thực trước khi triển khai

- **Mô-đun bắt đầu**
  - Kiến thức cơ bản về AZD: Các khái niệm và thuật ngữ cốt lõi
  - Hướng dẫn cài đặt: Hướng dẫn thiết lập dành riêng cho từng nền tảng
  - Hướng dẫn cấu hình: Thiết lập môi trường và xác thực
  - Hướng dẫn dự án đầu tiên: Học thực hành từng bước

- **Mô-đun triển khai và cấp phát tài nguyên**
  - Hướng dẫn triển khai: Tài liệu quy trình hoàn chỉnh
  - Hướng dẫn cấp phát tài nguyên: Hạ tầng dưới dạng mã với Bicep
  - Các phương pháp tối ưu cho triển khai môi trường sản xuất
  - Mô hình kiến trúc đa dịch vụ

- **Mô-đun xác thực trước khi triển khai**
  - Lập kế hoạch dung lượng: Xác thực khả năng cung cấp tài nguyên Azure
  - Lựa chọn SKU: Hướng dẫn toàn diện về cấp dịch vụ
  - Kiểm tra trước khi triển khai: Tập lệnh xác thực tự động (PowerShell và Bash)
  - Công cụ ước tính chi phí và lập kế hoạch ngân sách

- **Mô-đun khắc phục sự cố**
  - Sự cố thường gặp: Các vấn đề phổ biến và giải pháp
  - Hướng dẫn gỡ lỗi: Phương pháp khắc phục sự cố có hệ thống
  - Kỹ thuật và công cụ chẩn đoán nâng cao
  - Giám sát và tối ưu hóa hiệu năng

- **Tài nguyên và tài liệu tham khảo**
  - Bảng tóm tắt lệnh: Tài liệu tham khảo nhanh cho các lệnh thiết yếu
  - Bảng thuật ngữ: Định nghĩa toàn diện về thuật ngữ và từ viết tắt
  - FAQ: Câu trả lời chi tiết cho các câu hỏi thường gặp
  - Liên kết tài nguyên bên ngoài và kết nối cộng đồng

- **Ví dụ và mẫu**
  - Ví dụ ứng dụng web đơn giản
  - Mẫu triển khai trang web tĩnh
  - Cấu hình ứng dụng vùng chứa
  - Mô hình tích hợp cơ sở dữ liệu
  - Ví dụ kiến trúc vi dịch vụ
  - Triển khai hàm phi máy chủ

#### Tính năng
- **Hỗ trợ đa nền tảng**: Hướng dẫn cài đặt và cấu hình cho Windows, macOS và Linux
- **Nhiều cấp độ kỹ năng**: Nội dung được thiết kế cho người học từ sinh viên đến nhà phát triển chuyên nghiệp
- **Tập trung vào thực tiễn**: Ví dụ thực hành và tình huống thực tế
- **Phạm vi bao quát toàn diện**: Từ khái niệm cơ bản đến các mô hình cấp doanh nghiệp nâng cao
- **Ưu tiên bảo mật**: Tích hợp các phương pháp tối ưu về bảo mật xuyên suốt
- **Tối ưu hóa chi phí**: Hướng dẫn triển khai tiết kiệm chi phí và quản lý tài nguyên

#### Chất lượng tài liệu
- **Ví dụ mã chi tiết**: Mẫu mã thực tiễn đã được kiểm thử
- **Hướng dẫn từng bước**: Hướng dẫn rõ ràng, có thể thực hiện ngay
- **Xử lý lỗi toàn diện**: Khắc phục sự cố thường gặp
- **Tích hợp các phương pháp tối ưu**: Tiêu chuẩn và khuyến nghị trong ngành
- **Khả năng tương thích phiên bản**: Cập nhật theo các dịch vụ Azure và tính năng azd mới nhất

## Các cải tiến dự kiến trong tương lai

### Phiên bản 3.1.0 (Dự kiến)
#### Mở rộng nền tảng AI
- **Hỗ trợ đa mô hình**: Các mô hình tích hợp với Hugging Face, Azure Machine Learning và mô hình tùy chỉnh
- **Khung tác tử AI**: Mẫu triển khai LangChain, Semantic Kernel và AutoGen
- **Mô hình RAG nâng cao**: Các tùy chọn cơ sở dữ liệu vector ngoài Azure AI Search (Pinecone, Weaviate, v.v.)
- **Khả năng quan sát AI**: Tăng cường giám sát hiệu năng mô hình, mức sử dụng token và chất lượng phản hồi

#### Trải nghiệm nhà phát triển
- **Phần mở rộng VS Code**: Trải nghiệm phát triển AZD + Microsoft Foundry tích hợp
- **Tích hợp GitHub Copilot**: Tạo mẫu AZD có sự hỗ trợ của AI
- **Hướng dẫn tương tác**: Bài tập lập trình thực hành với xác thực tự động cho các tình huống AI
- **Nội dung video**: Video hướng dẫn bổ trợ dành cho người học trực quan, tập trung vào triển khai AI

### Phiên bản 4.0.0 (Dự kiến)
#### Mô hình AI cấp doanh nghiệp
- **Khung quản trị**: Quản trị mô hình AI, tuân thủ và nhật ký kiểm tra
- **AI đa đối tượng thuê**: Mô hình phục vụ nhiều khách hàng bằng các dịch vụ AI được cách ly
- **Triển khai AI tại biên**: Tích hợp với Azure IoT Edge và phiên bản vùng chứa
- **AI trên đám mây lai**: Mô hình triển khai đa đám mây và đám mây lai cho khối lượng công việc AI

#### Tính năng nâng cao
- **Tự động hóa quy trình AI**: Tích hợp MLOps với quy trình Azure Machine Learning
- **Bảo mật nâng cao**: Mô hình zero-trust, điểm cuối riêng tư và bảo vệ mối đe dọa nâng cao
- **Tối ưu hóa hiệu năng**: Chiến lược tinh chỉnh và mở rộng quy mô nâng cao cho ứng dụng AI thông lượng cao
- **Phân phối toàn cầu**: Mô hình phân phối nội dung và bộ nhớ đệm tại biên cho ứng dụng AI

### Phiên bản 3.0.0 (Dự kiến) - Được thay thế bằng bản phát hành hiện tại
#### Các nội dung bổ sung đề xuất - Hiện đã được triển khai trong v3.0.0
- ✅ **Nội dung tập trung vào AI**: Tích hợp Microsoft Foundry toàn diện (Đã hoàn thành)
- ✅ **Hướng dẫn tương tác**: Bài thực hành hội thảo AI (Đã hoàn thành)
- ✅ **Mô-đun bảo mật nâng cao**: Các mô hình bảo mật chuyên biệt cho AI (Đã hoàn thành)
- ✅ **Tối ưu hóa hiệu năng**: Các chiến lược tinh chỉnh khối lượng công việc AI (Đã hoàn thành)

### Phiên bản 2.1.0 (Đã lên kế hoạch) - Được triển khai một phần trong v3.0.0
#### Các cải tiến nhỏ - Một số đã hoàn thành trong bản phát hành hiện tại
- ✅ **Ví dụ bổ sung**: Các tình huống triển khai tập trung vào AI (Đã hoàn thành)
- ✅ **Câu hỏi thường gặp mở rộng**: Câu hỏi và cách khắc phục sự cố dành riêng cho AI (Đã hoàn thành)
- **Tích hợp công cụ**: Hướng dẫn tích hợp nâng cao với IDE và trình soạn thảo
- ✅ **Mở rộng khả năng giám sát**: Các mẫu giám sát và cảnh báo dành riêng cho AI (Đã hoàn thành)

#### Vẫn được lên kế hoạch cho bản phát hành trong tương lai
- **Tài liệu thân thiện với thiết bị di động**: Thiết kế thích ứng cho việc học trên thiết bị di động
- **Truy cập ngoại tuyến**: Các gói tài liệu có thể tải xuống
- **Tích hợp IDE nâng cao**: Tiện ích mở rộng VS Code cho quy trình làm việc AZD + AI
- **Bảng điều khiển cộng đồng**: Số liệu cộng đồng và theo dõi đóng góp theo thời gian thực

## Đóng góp cho Nhật ký thay đổi

### Báo cáo thay đổi
Khi đóng góp cho kho lưu trữ này, vui lòng đảm bảo các mục trong nhật ký thay đổi bao gồm:

1. **Số phiên bản**: Tuân theo quy tắc đánh số phiên bản ngữ nghĩa (major.minor.patch)
2. **Ngày**: Ngày phát hành hoặc cập nhật theo định dạng YYYY-MM-DD
3. **Danh mục**: Đã thêm, Đã thay đổi, Không dùng nữa, Đã xóa, Đã sửa, Bảo mật
4. **Mô tả rõ ràng**: Mô tả ngắn gọn nội dung đã thay đổi
5. **Đánh giá tác động**: Các thay đổi ảnh hưởng đến người dùng hiện tại như thế nào

### Các danh mục thay đổi

#### Đã thêm
- Tính năng, phần tài liệu hoặc khả năng mới
- Ví dụ, mẫu hoặc tài nguyên học tập mới
- Công cụ, tập lệnh hoặc tiện ích bổ sung

#### Đã thay đổi
- Các sửa đổi đối với chức năng hoặc tài liệu hiện có
- Các cập nhật nhằm cải thiện độ rõ ràng hoặc tính chính xác
- Tái cấu trúc nội dung hoặc cách tổ chức

#### Không dùng nữa
- Các tính năng hoặc phương pháp đang dần bị loại bỏ
- Các phần tài liệu dự kiến sẽ bị xóa
- Các phương pháp đã có giải pháp thay thế tốt hơn

#### Đã xóa
- Các tính năng, tài liệu hoặc ví dụ không còn phù hợp
- Thông tin lỗi thời hoặc các phương pháp không còn được khuyến nghị
- Nội dung dư thừa hoặc đã được hợp nhất

#### Đã sửa
- Các sửa lỗi trong tài liệu hoặc mã
- Giải quyết các sự cố hoặc vấn đề đã được báo cáo
- Cải thiện độ chính xác hoặc chức năng

#### Bảo mật
- Các cải tiến hoặc sửa lỗi liên quan đến bảo mật
- Cập nhật các phương pháp bảo mật tốt nhất
- Khắc phục các lỗ hổng bảo mật

### Hướng dẫn đánh số phiên bản ngữ nghĩa

#### Phiên bản chính (X.0.0)
- Các thay đổi không tương thích yêu cầu người dùng thực hiện hành động
- Tái cấu trúc đáng kể nội dung hoặc cách tổ chức
- Các thay đổi làm thay đổi cách tiếp cận hoặc phương pháp luận cơ bản

#### Phiên bản phụ (X.Y.0)
- Tính năng hoặc nội dung mới được bổ sung
- Các cải tiến duy trì khả năng tương thích ngược
- Ví dụ, công cụ hoặc tài nguyên bổ sung

#### Phiên bản vá lỗi (X.Y.Z)
- Sửa lỗi và đính chính
- Các cải tiến nhỏ đối với nội dung hiện có
- Giải thích rõ hơn và các cải tiến nhỏ

## Phản hồi và đề xuất từ cộng đồng

Chúng tôi tích cực khuyến khích cộng đồng gửi phản hồi để cải thiện tài nguyên học tập này:

### Cách gửi phản hồi
- **GitHub Issues**: Báo cáo vấn đề hoặc đề xuất cải tiến (Chúng tôi hoan nghênh các vấn đề liên quan đến AI)
- **Thảo luận trên Discord**: Chia sẻ ý tưởng và tương tác với cộng đồng Microsoft Foundry
- **Yêu cầu kéo**: Đóng góp trực tiếp để cải thiện nội dung, đặc biệt là các mẫu và hướng dẫn AI
- **Discord của Microsoft Foundry**: Tham gia #kênh Azure dành cho thảo luận về AZD + AI
- **Diễn đàn cộng đồng**: Tham gia các cuộc thảo luận rộng hơn dành cho nhà phát triển Azure

### Các danh mục phản hồi
- **Độ chính xác của nội dung AI**: Đính chính thông tin về tích hợp và triển khai dịch vụ AI
- **Trải nghiệm học tập**: Đề xuất cải thiện quy trình học tập dành cho nhà phát triển AI
- **Thiếu nội dung AI**: Yêu cầu bổ sung mẫu, mô hình hoặc ví dụ về AI
- **Khả năng tiếp cận**: Các cải tiến đáp ứng nhu cầu học tập đa dạng
- **Tích hợp công cụ AI**: Đề xuất cải thiện tích hợp với quy trình phát triển AI
- **Mô hình AI cho môi trường sản xuất**: Yêu cầu về mô hình triển khai AI cho doanh nghiệp

### Cam kết phản hồi
- **Phản hồi sự cố**: Trong vòng 48 giờ đối với các vấn đề được báo cáo
- **Yêu cầu tính năng**: Đánh giá trong vòng một tuần
- **Đóng góp từ cộng đồng**: Xem xét trong vòng một tuần
- **Vấn đề bảo mật**: Ưu tiên xử lý ngay với thời gian phản hồi được rút ngắn

## Lịch bảo trì

### Cập nhật định kỳ
- **Đánh giá hàng tháng**: Kiểm tra độ chính xác của nội dung và xác thực liên kết
- **Cập nhật hàng quý**: Bổ sung nội dung lớn và cải tiến
- **Đánh giá sáu tháng một lần**: Tái cấu trúc và cải tiến toàn diện
- **Phát hành hàng năm**: Cập nhật phiên bản chính với các cải tiến đáng kể

### Giám sát và đảm bảo chất lượng
- **Kiểm thử tự động**: Xác thực định kỳ các ví dụ mã và liên kết
- **Tích hợp phản hồi từ cộng đồng**: Thường xuyên áp dụng các đề xuất của người dùng
- **Cập nhật công nghệ**: Đảm bảo phù hợp với các dịch vụ Azure mới nhất và các bản phát hành azd
- **Đánh giá khả năng tiếp cận**: Đánh giá định kỳ các nguyên tắc thiết kế toàn diện

## Chính sách hỗ trợ phiên bản

### Hỗ trợ phiên bản hiện tại
- **Phiên bản chính mới nhất**: Hỗ trợ đầy đủ với các bản cập nhật định kỳ
- **Phiên bản chính trước đó**: Cập nhật bảo mật và sửa lỗi nghiêm trọng trong 12 tháng
- **Các phiên bản cũ**: Chỉ được cộng đồng hỗ trợ, không có cập nhật chính thức

### Hướng dẫn di chuyển
Khi phát hành phiên bản chính mới, chúng tôi cung cấp:
- **Hướng dẫn di chuyển**: Hướng dẫn chuyển đổi từng bước
- **Ghi chú về khả năng tương thích**: Chi tiết về các thay đổi không tương thích
- **Hỗ trợ công cụ**: Tập lệnh hoặc tiện ích hỗ trợ quá trình di chuyển
- **Hỗ trợ cộng đồng**: Diễn đàn riêng dành cho các câu hỏi về di chuyển

---

**Điều hướng**
- **Bài học trước**: [Hướng dẫn học tập](resources/study-guide.md)
- **Bài học tiếp theo**: Quay lại [README chính](README.md)

**Cập nhật thông tin**: Theo dõi kho lưu trữ này để nhận thông báo về các bản phát hành mới và những cập nhật quan trọng đối với tài liệu học tập.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->