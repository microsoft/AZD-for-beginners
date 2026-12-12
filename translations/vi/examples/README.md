# Ví dụ — Nguồn tiếng Anh và Mẫu Azure

Đây là các mẫu học tập, không phải ứng dụng đã được chứng nhận sản xuất. Đọc kỹ
các yêu cầu, giới hạn, chi phí và hướng dẫn dọn dẹp của từng ví dụ trước khi
chạy các lệnh. Cần kiểm tra tính khả dụng và hạn mức của Azure trong đăng ký của bạn.

- [Trang khóa học](../README.md)
- [Cài đặt](../docs/chapter-01-foundation/installation.md)
- [Khắc phục sự cố](../docs/chapter-07-troubleshooting/common-issues.md)

## Những gì thực sự tồn tại trên máy cục bộ

Có **bốn mẫu ứng dụng** và **một khung hạ tầng**:

| Ví dụ | Triển khai cục bộ | Trọng tâm học tập | Cấp độ |
|---|---|---|---|
| [API Flask đơn giản](../../../examples/container-app/simple-flask-api) | API CRUD bằng Flask, Dockerfile, Bicep, `azure.yaml` | Triển khai container, probe, nhật ký | Người mới bắt đầu |
| [Vi dịch vụ gồm hai dịch vụ](../../../examples/container-app/microservices) | Cổng Node.js và dịch vụ sản phẩm Python chỉ đọc, Dockerfiles, Bicep, `azure.yaml` | Giao tiếp HTTPS nội bộ, mở rộng quy mô độc lập | Trung cấp |
| [Ứng dụng cơ sở dữ liệu](../../../examples/database-app) | API đọc bằng Flask, Azure SQL, App Service, Bicep, `azure.yaml` | Kết nối SQL, khởi tạo, nhật ký | Trung cấp |
| [Trò chuyện Azure OpenAI](../../../examples/azure-openai-chat) | CLI Python cục bộ, tài khoản Foundry không cần mật khẩu/dự án/Bicep mô hình, chỉ dành cho hạ tầng `azure.yaml` | Xác thực Entra, Responses v1, lịch sử trò chuyện | Trung cấp |
| [Hạ tầng bán lẻ](../../../examples/retail-multiagent-arm-template) | Mẫu ARM, tham số, tập lệnh triển khai Bash; **chỉ gồm các container hello-world** | Hạ tầng cho một ứng dụng đa tác tử trong tương lai | Nâng cao |

Kịch bản [bán lẻ](retail-scenario.md) là một **bản thiết kế kiến trúc**, không phải là
triển khai đa tác nhân hoàn chỉnh. Không có mã đại lý bán lẻ, giao diện trò chuyện, bộ định tuyến
API, đường ống dữ liệu tìm kiếm, CLI đánh giá, failover tự động, hoặc củng cố môi trường sản xuất đều được bao gồm. Những điều này phải được thiết kế, xây dựng và kiểm tra riêng biệt.


Tổng quan về [microservices](microservices/README.md) chỉ đến phần có thể chạy được
mẫu hai dịch vụ; nó không phải là một thư mục triển khai khác.

## Những gì đã được xác thực

Bản [ghi xác thực ngày 10 tháng 12 năm 2026](VALIDATION.md) liệt kê các bước kiểm tra chính xác
cho từng ứng dụng cục bộ sử dụng azd 1.40.2. Các bước này bao gồm kiểm tra HTTP thực tế,
lời gọi mô hình không cần mật khẩu, kiểm tra tính bền vững của SQL và danh tính được quản lý, cùng
dữ liệu đo từ xa liên dịch vụ ở những nơi đã triển khai. Ứng dụng trò chuyện vẫn là một
CLI cục bộ gọi Azure, chứ không phải ứng dụng web được lưu trữ.

Retail có bằng chứng về kiểm kê kho và suy luận embedding thành công, nhưng
bộ khung đa vùng hoàn chỉnh vẫn bị chặn và không có ứng dụng agent hoạt động nào
được cung cấp. Quá trình dựng đầy đủ image dev-container cũng thành công, cùng với hạn chế mạng gói mặc định sau khi tạo được ghi lại.
Hãy xem bản dựng từ mã nguồn, bản dựng image, kiểm tra dịch vụ đang chạy và triển khai Azure hoàn chỉnh là các kết quả khác nhau.
.

## Lộ trình học được đề xuất

1. Triển khai API Flask và xác minh `/health` cũng như các thao tác CRUD.
2. Triển khai ứng dụng cơ sở dữ liệu và kiểm tra năm sản phẩm mẫu.
3. Triển khai ví dụ hai dịch vụ và xác minh các yêu cầu từ gateway đến sản phẩm.
4. Cấp phát tài nguyên chat và chạy CLI tương tác **tại máy**.
5. Nghiên cứu bản thiết kế bán lẻ sau khi hoàn thành các ví dụ làm việc.

Dành khoảng 30–60 phút cho mỗi mẫu ứng dụng bao gồm các điều kiện tiên quyết và
xác minh. Việc triển khai bán lẻ là một dự án phát triển riêng biệt, không phải là một 
hội thảo 30 phút. Việc đọc kiến trúc của nó mất khoảng 2–3 giờ; việc triển khai
và sẵn sàng cho sản xuất có thể mất lâu hơn đáng kể so với
80–120 giờ phát triển minh họa trong hướng dẫn.

## Bắt đầu nhanh

Từ thư mục gốc của kho lưu trữ, đối với mẫu container đầu tiên:

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Mong đợi: HTTP 200 và JSON chứa `"status": "healthy"`.
Bạn cần Docker đang chạy để xây dựng container cục bộ.

Để trò chuyện, hãy làm theo [README về chat](azure-openai-chat/README.md): sử dụng
`azd provision`, tải endpoint không chứa thông tin bí mật/đầu ra triển khai, đăng nhập bằng
Azure CLI, cài đặt `src/requirements.txt`, rồi chạy `python src/chat.py`.
Không có dịch vụ chat được lưu trữ sẵn và cũng không có khóa API để truy xuất.

Đối với bán lẻ, sử dụng [hướng dẫn ARM](retail-multiagent-arm-template/README.md).
Nó không có `azure.yaml` và **không** được triển khai hoặc loại bỏ bởi `azd up`/`azd down`.

## Chi phí và hạn chế

- Tất cả các triển khai tạo ra các tài nguyên Azure có phí. Chỉ số hóa theo quy mô về 0 áp dụng cho
  tính toán ứng dụng; nó không loại bỏ chi phí đăng ký, cơ sở dữ liệu, lưu trữ, tìm kiếm hoặc nhật ký.
- Giá chính xác phụ thuộc vào khu vực, tiền tệ, lưu lượng, mô hình/SKU, và giữ lại.
  Sử dụng [máy tính giá Azure](https://azure.microsoft.com/pricing/calculator/)
  trước khi triển khai và cấu hình ngân sách trong Azure Cost Management.
- Dữ liệu CRUD Flask nằm trong bộ nhớ, giới hạn ở một worker và tối đa một bản sao theo
  mặc định. Nó biến mất khi khởi động lại hoặc khi tỉ lệ về 0. Đây không phải là lưu trữ bền vững.
- Microservice sản phẩm chỉ cung cấp các điểm cuối GET. Không có dịch vụ đơn đặt hàng, người dùng,
  cơ sở dữ liệu, Service Bus, C#, hoặc triển khai Go được bao gồm.
- Tài nguyên Application Insights không tự động đo lường từng ứng dụng.
  Xem từng ví dụ để biết dữ liệu telemetry thực sự được phát ra.
- Các mẫu không thực hiện xác thực ứng dụng. Thêm định danh, ủy quyền,
  lưu trữ bền vững, kiểm soát mạng, kiểm thử và quy trình vận hành trước khi đưa vào sản xuất.

## Mẫu Azure bên ngoài — sao chép riêng biệt

Các liên kết này là tham chiếu tới các kho lưu trữ riêng biệt, **không phải ví dụ cục bộ**.
Người quản lý của chúng chịu trách nhiệm hướng dẫn cài đặt, triển khai, phụ thuộc, và chi phí.

| Mẫu | Chú ý |
|---|---|
| [Node.js + MongoDB todo](https://github.com/Azure-Samples/todo-nodejs-mongo) | Ứng dụng Node.js với cơ sở dữ liệu |
| [C# + SQL todo](https://github.com/Azure-Samples/todo-csharp-sql) | C# và Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | Frontend tĩnh với C# Functions và SQL |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Ứng dụng serverless Python |
| [Container Apps store API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | Backend cửa hàng đóng gói trong container |
| [AI chat quickstart](https://github.com/Azure-Samples/get-started-with-ai-chat) | Ứng dụng chat AI |
| [AI agents quickstart](https://github.com/Azure-Samples/get-started-with-ai-agents) | Ứng dụng agent |
| [Search + OpenAI demo](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG với tìm kiếm và trích dẫn |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | Mẫu AI hội thoại |
| [Java on Container Apps](https://github.com/Azure-Samples/java-on-aca) | Microservices Java |

**Trạng thái upstream được kiểm tra ngày 10 tháng 12 năm 2026:** bốn `todo-*` kho lưu trữ
và `contoso-chat` trong bảng này đã được **lưu trữ**. Chỉ giữ chúng làm
tài liệu tham khảo lịch sử, không dùng làm điểm khởi đầu triển khai hiện tại. Năm kho lưu trữ còn lại
không được lưu trữ. Bản [theo dõi được ghim](VALIDATION.md#external-source-pins-and-validation-scope)
ghi nhận 11 lượt kiểm tra xây dựng thành phần/kiểm tra trên tổng số 20, bao gồm các phương thức vận chuyển gói công khai thay thế
Đã có chín đơn vị vẫn bị chặn; không ứng dụng bên ngoài nào trong số này
được triển khai mới trên Azure trong đợt kiểm tra này.

Khám phá nhiều dự án hơn trong [thư viện mẫu AZD](https://azure.github.io/awesome-azd/).
Đừng cho rằng một dự án bên ngoài hỗ trợ `azd` nếu không kiểm tra README hiện tại của nó.

## Cấu trúc kho lưu trữ

```text
examples/
├── azure-openai-chat/               # Local CLI + model infrastructure
├── container-app/
│   ├── simple-flask-api/            # Single Flask API
│   └── microservices/               # Gateway + read-only product service
├── database-app/                    # Flask + Azure SQL on App Service
├── microservices/README.md          # Navigation to the canonical example
├── retail-multiagent-arm-template/  # Infrastructure scaffold only
└── retail-scenario.md               # Architecture blueprint
```

Không có thư mục `configurations/`, `scripts/` hoặc thư mục test dùng chung nào được hứa hẹn bởi
chỉ mục này. Các tệp thực tế và ý tưởng mở rộng tùy chọn được xác định trong từng hướng dẫn.

## Dọn dẹp

Đối với bốn mẫu AZD, chạy lệnh này **từ thư mục mẫu đã chọn**:

```bash
azd down
```

Xem lại lời nhắc xóa. Đối với môi trường bán lẻ, chỉ xóa nhóm tài nguyên chuyên dụng
mà bạn đã tạo, theo hướng dẫn trong tài liệu ARM tương ứng. Kiểm tra Azure Cost Management
sau khi dọn dẹp; dữ liệu thanh toán có thể đến muộn. Xác minh rằng việc xóa đã hoàn tất,
chứ không chỉ mới được gửi đi. Đừng xóa các dự án Foundry được tái sử dụng hoặc xóa sạch
các mục đã xóa mềm nếu chưa có đánh giá riêng về quyền sở hữu và phê duyệt rõ ràng.

## Đóng góp

Bao gồm mã nguồn, hạ tầng, cấu hình triển khai, các bước thiết lập và
xác minh khả thi, giới hạn, và hướng dẫn dọn dẹp với mỗi ví dụ ứng dụng.
Đánh dấu rõ ràng tài liệu chỉ về kiến trúc và các đoạn mã chưa hoàn chỉnh.
Không tuyên bố sẵn sàng cho sản xuất nếu chưa có thử nghiệm triển khai, chức năng và vận hành.

[Câu hỏi thường gặp](../resources/faq.md) · [Hướng dẫn học](../resources/study-guide.md) ·
[Báo cáo sự cố](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->