# Chương 5: Giải pháp AI đa tác tử

**📚 Khóa học**: [AZD cho người mới bắt đầu](../../README.md) | **⏱Thời lượng**: 2–3 giờ | **⭐ Độ phức tạp**: Nâng cao

---

## Tổng quan

Chương này trình bày các mẫu kiến trúc đa tác tử nâng cao, điều phối tác tử và công việc thiết kế cần thiết cho các triển khai trong môi trường sản xuất.

> **Phạm vi rà soát:** Hướng dẫn về lệnh trong chương đã được đối chiếu với `azd 1.37.2`
> vào tháng 11. Bản [xác thực mẫu tháng 12](../../examples/VALIDATION.md)
> sử dụng `azd 1.40.2`; các lệnh gọi mô hình bán lẻ không xác nhận rằng ứng dụng đa tác tử đang hoạt động.

## Mục tiêu học tập

Sau khi hoàn thành chương này, bạn sẽ có thể:
- Hiểu các mẫu kiến trúc đa tác tử
- Triển khai các hệ thống tác tử AI phối hợp
- Triển khai giao tiếp giữa các tác tử
- Xác định các yêu cầu triển khai và vận hành trước khi đưa vào môi trường sản xuất

---

## 📚 Bài học

| # | Bài học | Mô tả | Thời gian |
|---|--------|-------------|------|
| 1 | [Kiến thức cơ bản về đa tác tử](multi-agent-basics.md) | Thực hành: triển khai ứng dụng đa tác tử đang hoạt động bằng `azd up` | 45 phút |
| 2 | [Các mẫu điều phối](../chapter-06-pre-deployment/coordination-patterns.md) | Chiến lược điều phối tác tử (tiếp tục ở Chương 6) | 30 phút |
| 3 | [Triển khai mẫu ARM](../../examples/retail-multiagent-arm-template/README.md) | Khung hạ tầng và kiểm tra mô hình tổng hợp; không có ứng dụng tác tử | Tùy thuộc vào kế hoạch |

> **Bắt đầu với Bài học 1.** Đây là bài học thực hành duy nhất trong chương có thể triển khai đầy đủ. Bài học 2 nằm ở Chương 6 (vì nội dung này được dùng chung với phần lập kế hoạch trước khi triển khai), còn [Giải pháp đa tác tử bán lẻ](../../examples/retail-scenario.md) là bản thiết kế kiến trúc — tài liệu tham khảo về thiết kế, không phải mẫu có thể triển khai chỉ bằng một lệnh.

---

## 🚀 Bắt đầu nhanh

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **Phương pháp nào?** Dùng `azd init --template` để bắt đầu từ một mẫu đang hoạt động. Dùng `azd ai agent init` theo cách tương tác, hoặc `azd ai agent init --template <path-to-azure.yaml>` để sử dụng một dự án tác tử hiện tại. Xem [tài liệu tham khảo AZD AI CLI](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) để biết yêu cầu về phiên bản và cách chuyển đổi quy trình đánh giá.

Chạy các phương án này trong những thư mục trống riêng biệt. Quy trình Foundry GA yêu cầu `azd >= 1.37.0`; quy trình tương tác không tạo ra pipeline Service Bus tùy chỉnh trong bài học về điều phối. Để kiểm thử cục bộ, triển khai mã và dọn dẹp dự án mới so với dự án được tái sử dụng, hãy làm theo [hướng dẫn từng bước về hosted-agent](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Kiến trúc đa tác tử

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Giải pháp nổi bật: Đa tác tử bán lẻ

Giải pháp [Đa tác tử bán lẻ](../../examples/retail-scenario.md) đề xuất
kiến trúc sau đây; các tác tử này không được triển khai bằng các
container giữ chỗ:

- **Tác tử khách hàng**: Xử lý tương tác và tùy chọn của người dùng
- **Tác tử kho hàng**: Quản lý tồn kho và xử lý đơn hàng
- **Bộ điều phối**: Điều phối giữa các tác tử
- **Bộ nhớ dùng chung**: Quản lý ngữ cảnh giữa các tác tử

### Các dịch vụ được sử dụng

| Dịch vụ | Mục đích |
|---------|---------|
| Các mô hình Microsoft Foundry | Hiểu ngôn ngữ |
| Azure AI Search | Danh mục sản phẩm |
| Cosmos DB | Trạng thái và bộ nhớ của tác tử |
| Container Apps | Lưu trữ tác tử |
| Application Insights | Giám sát |

---

## 🔗 Điều hướng

| Hướng | Chương |
|-----------|---------|
| **Trước** | [Chương 4: Hạ tầng](../chapter-04-infrastructure/README.md) |
| **Tiếp theo** | [Chương 6: Trước khi triển khai](../chapter-06-pre-deployment/README.md) |

---

## 📖 Tài nguyên liên quan

- [Hướng dẫn về tác tử AI](../chapter-02-ai-development/agents.md)
- [Thực tiễn AI trong môi trường sản xuất](../chapter-08-production/production-ai-practices.md)
- [Khắc phục sự cố AI](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->