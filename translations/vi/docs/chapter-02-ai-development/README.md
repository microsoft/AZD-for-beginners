# Chương 2: Phát triển ưu tiên AI

**📚 Khóa học**: [AZD cho người mới bắt đầu](../../README.md) | **⏱Thời lượng**: 4–5 giờ, bao gồm cả hội thảo thực hành | **⭐ Độ phức tạp**: Trung cấp

---

## Tổng quan

Chương này tập trung vào việc triển khai các ứng dụng tích hợp AI bằng Azure Developer CLI và các dịch vụ Microsoft Foundry, từ ứng dụng trò chuyện AI đơn giản đến các tác tử thông minh có công cụ.

> **Cập nhật Foundry GA (2026-11-09):** Bản `microsoft.foundry` gói 1.0 hiện đã [được cung cấp rộng rãi](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Hãy dùng `azd >= 1.37.0`; bộ đánh giá vẫn cần được cài đặt riêng. Phần [hướng dẫn về hosted-agent](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) trình bày cách kiểm thử bằng Agent Inspector trên máy cục bộ và triển khai mã lên môi trường từ xa. Đây là đánh giá tài liệu, không phải xác thực triển khai trực tiếp; các tính năng xem trước tùy chọn vẫn giữ trạng thái riêng.

> **Bằng chứng mẫu (2026-12-10):** Bản [ghi nhận xác thực azd 1.40.2](../../examples/VALIDATION.md)
> bao gồm suy luận qua CLI trò chuyện cục bộ không cần mật khẩu. Điều đó không xác thực
> hướng dẫn hosted-agent, bộ đánh giá hoặc các ứng dụng RAG bên ngoài hoàn chỉnh/dành cho agent.

## Mục tiêu học tập

Sau khi hoàn thành chương này, bạn sẽ có thể:
- Triển khai ứng dụng AI bằng các mẫu AZD dựng sẵn
- Hiểu cách tích hợp Microsoft Foundry với AZD
- Cài đặt gói GA và kiểm thử agent được lưu trữ trên máy cục bộ trước khi triển khai mã nguồn lên Foundry
- Xem lại `azure.yaml`, tài nguyên đánh giá và quy trình dọn dẹp cho dự án mới so với dự án được tái sử dụng
- Cấu hình và tùy chỉnh các agent AI có công cụ
- Triển khai các ứng dụng RAG (Tạo sinh tăng cường truy xuất) ứng dụng

---

## 📚 Bài học

| # | Bài học | Mô tả | Thời gian |
|---|--------|-------------|------|
| 1 | [Tích hợp Microsoft Foundry](microsoft-foundry-integration.md) | Gói GA, quy trình hosted-agent từ cục bộ lên đám mây và bộ đánh giá | 60 phút |
| 2 | [Hướng dẫn về AI Agents](agents.md) | Triển khai các agent thông minh có công cụ | 45 phút |
| 3 | [Triển khai mô hình AI](ai-model-deployment.md) | Triển khai và cấu hình mô hình AI | 30 phút |
| 4 | [Phòng thực hành AI](ai-workshop-lab.md) | Thực hành: Khám phá mẫu và lập kế hoạch chuyển đổi | 2–3 giờ |

---

## 🚀 Bắt đầu nhanh

Chọn một tùy chọn trong thư mục mới, trống. Phần `.` ở cuối sẽ khởi tạo thư mục hiện tại; nếu không, AZD có thể tạo một thư mục con mà không thay đổi thư mục làm việc của shell.

Đối với **quy trình triển khai mã hosted-agent GA**, hãy bắt đầu với [hướng dẫn từng bước](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Quy trình này yêu cầu AZD 1.37.0 trở lên, uv phiên bản hiện tại, Python 3.13 trở lên, quyền truy cập Foundry và hạn mức mô hình. Các mẫu ứng dụng đầy đủ bên dưới là lựa chọn thay thế, không phải điều kiện tiên quyết cho hướng dẫn đó.

```bash
# Option 1: RAG Chat Application
azd init --template azure-search-openai-demo .
azd up

# Option 2: AI Agents
azd init --template get-started-with-ai-agents .
azd up

# Option 3: Quick Chat App
azd init --template openai-chat-app-quickstart .
azd up
```

---

## 🤖 Các mẫu AI nổi bật

| Mẫu | Mô tả | Dịch vụ |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | Trò chuyện RAG có trích dẫn | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | Agent AI có công cụ | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Trò chuyện AI cơ bản | OpenAI + Container Apps |

---

## 💰 Lưu ý về chi phí

Đây là các khoảng ước tính minh họa, không phải báo giá hay mức trần; lưu lượng mô hình, SKU điện toán của Search/khu vực và các tính năng tùy chọn có thể khiến chi phí vượt các mức này. Hãy xem hướng dẫn giá hiện tại của mẫu bạn chọn trước khi cấp phát tài nguyên.

| Môi trường | Chi phí hàng tháng ước tính |
|-------------|----------------------|
| Phát triển | $80-150 |
| Dàn dựng | $150-300 |
| Sản xuất | $300-3,500+ |

**Dọn dẹp:** Xem lại `azd down` trước khi xác nhận: với dự án Foundry mới được tạo, thao tác này sẽ xóa nhóm tài nguyên cùng mọi thứ bên trong. Với dự án Foundry được tái sử dụng, thao tác này giữ nguyên dự án và tài nguyên agent; hãy làm theo [hướng dẫn dọn dẹp trong tài liệu hướng dẫn](microsoft-foundry-integration.md#7-clean-up-deliberately) để xóa riêng các tài nguyên không cần thiết.

---

## 🔗 Điều hướng

| Hướng | Chương |
|-----------|---------|
| **Trước** | [Chương 1: Nền tảng](../chapter-01-foundation/README.md) |
| **Tiếp theo** | [Chương 3: Cấu hình](../chapter-03-configuration/README.md) |
| **Chuyển đến** | [Chương 8: Mẫu hình cho môi trường sản xuất](../chapter-08-production/README.md) |

---

## 📖 Tài nguyên liên quan

- [Khắc phục sự cố AI](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [Thực tiễn AI cho môi trường sản xuất](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->