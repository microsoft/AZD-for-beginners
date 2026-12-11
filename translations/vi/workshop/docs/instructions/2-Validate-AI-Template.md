# 2. Xác thực mẫu

> Hướng dẫn nguồn đã được đối chiếu với AZD 1.37.2 và mẫu hiện tại vào ngày 4 tháng 11 năm 2026. Ảnh chụp màn hình chỉ mang tính minh họa; cách điều hướng trong cổng thông tin, giá trị mặc định của mẫu và khả năng cung cấp dịch vụ có thể thay đổi. Bản đánh giá này không thực hiện triển khai Azure trực tiếp.

> [!TIP]
> **Kết thúc mô-đun này, bạn sẽ có thể:**

    - [ ] Identify the sample's prerequisites and intended resources
    - [ ] Deploy the selected template into an intentional environment
    - [ ] Verify the application and agent behavior separately from deployment success
    - [ ] **Lab 2:** Record evidence of a working baseline, or an actionable deployment blocker

---

## 1. Kiểm tra điều kiện tiên quyết

Azure Developer CLI [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) quản lý việc triển khai ứng dụng bằng cấu hình, cơ sở hạ tầng và mã của mẫu. Kiểm tra phiên bản đã cài đặt:

```bash
azd version
```

Hãy dùng [hướng dẫn cài đặt hiện tại/hướng dẫn cập nhật](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd) nếu cần. Mẫu được đánh giá khai báo AZD `>=1.14.0`, nhưng nên dùng bản phát hành hiện tại được hỗ trợ. Các tiện ích mở rộng AI tùy chọn có yêu cầu phiên bản riêng; quy trình `azd up` thông thường của mẫu này không cần tiện ích mở rộng agents.

Trước khi cấp phát tài nguyên, hãy đọc [thiết lập tài khoản Azure](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/azure_account_setup.md) và [hướng dẫn triển khai](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deployment.md). Xác nhận đăng ký, quyền, khả năng cung cấp mô hình, hạn ngạch theo khu vực và chi phí dự kiến. Tài khoản Azure miễn phí không đảm bảo có quyền truy cập hoặc được sử dụng miễn phí mọi dịch vụ cần thiết.

## 2. Mở mẫu đã chọn

Dùng kho lưu trữ [Bắt đầu với AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents) được khởi tạo trong Mô-đun 1. Nếu bạn chưa khởi tạo kho này, hãy chọn một trong các phương án sau:

- Mở một [Codespace cho mẫu](https://github.com/codespaces/new/Azure-Samples/get-started-with-ai-agents).
- Sao chép mẫu và làm theo hướng dẫn thiết lập/dev-container cục bộ.
- Trong một **thư mục trống**, hãy chạy:

```bash
azd init --template Azure-Samples/get-started-with-ai-agents .
```

Không khởi tạo mẫu thứ hai chồng lên một dự án hiện có. Chạy các lệnh tiếp theo từ thư mục gốc của mẫu có chứa `azure.yaml`, chứ không phải thư mục gốc của kho lưu trữ khóa học.

Mẫu này lưu trữ ứng dụng trò chuyện dựa trên agent trong Container Apps và cấp phát các tài nguyên Foundry hỗ trợ. Hãy xem lại kiến trúc hiện tại và các dịch vụ tùy chọn, thay vì coi ảnh chụp màn hình cũ là danh sách tài nguyên chính xác.

![Kiến trúc minh họa](../../../../../translated_images/vi/architecture.8cec470ec15c65c7.webp)

## 3. Triển khai có chủ đích

```bash
azd auth login
azd up
```

Xem lại các lời nhắc:

1. Chọn tên môi trường AZD duy nhất.
2. Chọn đúng đăng ký dự định sử dụng, không chỉ chọn đăng ký được đề xuất đầu tiên.
3. Chọn khu vực hỗ trợ phiên bản/mô hình/SKU cần thiết và hạn ngạch của bạn.
4. Đọc đầu ra của các hook cấp phát, triển khai và sau triển khai.

Các giá trị mặc định được đánh giá bao gồm `gpt-5-mini`, phiên bản `2025-08-07`, và `GlobalStandard`. Kiểm tra mẫu đã khởi tạo của bạn và các tổ hợp [mô hình được hỗ trợ/khu vực](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support). Không có khu vực nào được đảm bảo luôn hoạt động.

Thời gian triển khai có thể khác nhau. Nếu cấp phát tài nguyên thất bại, hãy lưu lại lỗi và khắc phục nguyên nhân trước khi thử lại. Đừng xóa triển khai hoặc xóa vĩnh viễn tài nguyên như một bước khắc phục sự cố chung.

## 4. Xác thực ứng dụng

```bash
azd show
```

Mở điểm cuối của `api_and_frontend`, hoặc tìm Container App trong nhóm tài nguyên của lần triển khai ở [cổng Azure](https://portal.azure.com/). Làm theo hướng dẫn truy cập/và xác thực của mẫu nếu cần đăng nhập; đừng tắt xác thực chỉ để kiểm tra nhanh thành công.

![Màn hình ứng dụng minh họa](../../../../../translated_images/vi/03-test-application.471910da12c3038e.webp)

Thử một vài [câu hỏi mẫu](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/sample_questions.md):

- Một câu hỏi thực tế chung.
- Một câu hỏi có câu trả lời nằm trong các tài liệu mẫu đã tải lên.
- Một câu hỏi không thể trả lời từ các tài liệu đó.

Xác minh giao diện người dùng tải được, API phản hồi, chức năng truy xuất sử dụng đúng dữ liệu dự kiến, trích dẫn khớp với nội dung nguồn và các câu hỏi không có căn cứ được xử lý phù hợp. Chỉ một `azd up` thông báo thành công không chứng minh được những điều này.

## 5. Kiểm tra agent đã triển khai

Mở dự án của bạn trong [cổng Foundry](https://ai.azure.com/). Trong quy trình trên cổng được đánh giá, chọn **Build**, rồi chọn **Agents**, và tìm agent do mẫu tạo. Tên mục điều hướng có thể thay đổi.

Ghi lại:

- Tên và phiên bản agent.
- Triển khai mô hình đã cấu hình cho agent.
- Hướng dẫn thực tế và các công cụ được bật.
- Các tệp hoặc chỉ mục tìm kiếm nào được kết nối, và việc thiết lập đã hoàn tất thành công hay chưa.

Mẫu được đánh giá sử dụng mã định danh agent ở `agent_name:agent_version` dạng này cho các bài kiểm tra đánh giá. Đừng sao chép mã định danh/thread của agent kiểu cũ từ ảnh chụp màn hình cũ vào quy trình API mới hơn.

So sánh các tài liệu đã tải lên với `src/files/` trong phiên bản đã khởi tạo của bạn. Ảnh chụp màn hình trước đây hiển thị 32 tệp; con số đó không phải giá trị mặc định hiện tại được đảm bảo. Hãy xác minh mọi câu trả lời về khách hàng mẫu/và sản phẩm dựa trên dữ liệu nguồn tổng hợp thực tế, đồng thời không tải dữ liệu khách hàng thật lên trong bài tập này.

## 6. So sánh với playground

Mở playground của agent đã chọn trong Foundry và đặt cùng câu hỏi truy xuất. So sánh phiên bản agent đã cấu hình, công cụ, trích dẫn và chất lượng câu trả lời với ứng dụng đã triển khai.

Các phản hồi có tính xác suất; tiêu chí không phải là khớp từng chữ. Nếu kết quả khác biệt đáng kể, hãy kiểm tra xem ứng dụng và playground có cùng trỏ đến một dự án, phiên bản/agent và nguồn kiến thức hay không.

## 7. Kiểm tra điều kiện tiên quyết cho khả năng quan sát

Hướng dẫn về khả năng quan sát của [mẫu](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md) là nguồn tham chiếu chính thức cho việc thiết lập theo dõi, đánh giá và kiểm thử red-team.

Trong các giá trị mặc định của cơ sở hạ tầng được đánh giá, Application Insights được bật nhưng **theo dõi phía máy khách bị tắt** (`ENABLE_AZURE_MONITOR_TRACING=false`). Việc tạo tài nguyên giám sát không chứng minh rằng ứng dụng đang xuất dữ liệu theo dõi. Mô-đun 5 hướng dẫn bật tính năng theo dõi và tạo yêu cầu kiểm thử.

Dùng nhật ký ứng dụng của Container App để điều tra lỗi khởi động/và lỗi API. Trong Foundry, kiểm tra các chế độ xem theo dõi và giám sát hiện có của agent. Các mục đánh giá cần có cấu hình liên quan, bộ đánh giá được hỗ trợ/theo khu vực và các yêu cầu thực tế; chúng không được đảm bảo tự động xuất hiện sau mỗi lần chạy.

Để tính năng ghi lại nội dung lời nhắc/và phản hồi ở trạng thái tắt, trừ khi các yêu cầu về quyền riêng tư, thời hạn lưu giữ, quyền truy cập và biên tập dữ liệu đã được xem xét.

## 8. Tìm hiểu các giá trị môi trường

AZD lưu môi trường đã chọn trong `.azure/<environment-name>/`. Có thể đọc các đầu vào được lưu lâu dài và đầu ra triển khai bằng lệnh:

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

`azd env get-values` liệt kê tất cả giá trị, trong đó có thể bao gồm cấu hình nhạy cảm. Đừng dán đầu ra đó vào sự cố công khai hoặc nhật ký.

AZD dùng môi trường đã chọn khi chạy các lệnh/hook, trong khi biến môi trường của tiến trình cũng có thể ảnh hưởng đến lệnh và mẫu. Điều này **không** xuất các giá trị vào shell cha hoặc mọi tiến trình Python được khởi chạy độc lập. Làm theo [hướng dẫn phát triển cục bộ](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/local_development.md).

của mẫu. Giá trị mặc định của mẫu có thể được áp dụng trong `infra/main.parameters.json` mà không xuất hiện dưới dạng giá trị cục bộ tường minh. Đặt một biến tùy ý sẽ không thay đổi cơ sở hạ tầng trừ khi mẫu sử dụng biến đó.

Ví dụ, để chọn rõ ràng các giá trị mặc định của mô hình đã đánh giá:

```bash
azd env set AZURE_AI_AGENT_MODEL_NAME gpt-5-mini
azd env set AZURE_AI_AGENT_MODEL_VERSION 2025-08-07
azd env set AZURE_AI_AGENT_DEPLOYMENT_SKU GlobalStandard
azd provision --preview
azd up
```

Trước tiên, hãy xem xét khả năng tương thích, dung lượng, tính khả dụng và các thay đổi dự kiến. Cập nhật cơ sở hạ tầng cần được cấp phát lại; chỉ chạy `azd deploy` là chưa đủ. Việc thay đổi mô hình được hỗ trợ thường không đòi hỏi phải gỡ bỏ toàn bộ ứng dụng.

`azd env refresh` truy xuất đầu ra triển khai cho một môi trường mà bạn có quyền truy cập; lệnh này không khôi phục mọi đầu vào tùy chỉnh, đồng bộ hóa bí mật hoặc thay thế việc quản lý cấu hình.

## 9. Ghi lại trạng thái cơ sở

- [ ] Đã xác minh đúng môi trường, đăng ký, khu vực và mô hình.
- [ ] Quá trình cấp phát, triển khai và các hook thiết lập bắt buộc đã hoàn tất mà không còn lỗi chưa được xử lý.
- [ ] Đã kiểm tra quyền truy cập ứng dụng, chức năng trò chuyện, truy xuất và trích dẫn.
- [ ] Đã xác định phiên bản/agent và nguồn kiến thức.
- [ ] Đã ghi lại các điều kiện tiên quyết về khả năng quan sát và mọi trở ngại còn lại.

Tiếp tục đến [Phân tích cấu trúc của mẫu](3-Deconstruct-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->