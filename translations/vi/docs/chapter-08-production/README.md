# Chương 8: Mẫu hình sản xuất và doanh nghiệp

**📚 Khóa học**: [AZD Cho Người Mới Bắt Đầu](../../README.md) | **⏱️ Thời lượng**: 2-3 giờ | **⭐ Độ phức tạp**: Nâng cao

---

## Tổng quan

Chương này trình bày các mẫu hình triển khai sẵn sàng cho doanh nghiệp, tăng cường bảo mật, giám sát và tối ưu hóa chi phí cho khối lượng công việc AI trong môi trường sản xuất.

Đây là tài liệu tham khảo về kiến trúc, không phải mẫu triển khai sản xuất hoàn chỉnh. Các ví dụ chưa bao gồm những chi tiết tích hợp mà bạn cần bổ sung và kiểm thử trong ứng dụng của mình; việc đọc danh sách kiểm tra không chứng nhận rằng hệ thống đã sẵn sàng cho môi trường sản xuất.

> **Cập nhật Foundry GA (2026-11-09):** Sử dụng `azd >= 1.37.0` và `microsoft.foundry` gói 1.0 đã phát hành chính thức cho quy trình làm việc Foundry; các hoạt động đánh giá được cài đặt riêng. Xem [phạm vi phát hành và hướng dẫn di chuyển](production-ai-practices.md#recent-release-changes-and-fixes) và [ví dụ về pipeline có xác thực](production-ai-practices.md#cicd-pipeline-configuration). Đây là đánh giá tài liệu, không phải xác thực triển khai trực tiếp hay tuyên bố chung rằng các tính năng xem trước tùy chọn đã phát hành chính thức.

> **Bằng chứng mẫu (2026-12-10):** Xem [bản ghi xác thực azd 1.40.2](../../examples/VALIDATION.md)
> để biết các bước kiểm tra ứng dụng trực tiếp cụ thể và những thiếu sót còn lại. Các bước kiểm tra đó không
> chứng minh hệ thống đã sẵn sàng cho môi trường sản xuất, có khả năng phục hồi hay đã triển khai các mẫu hình ở đây.

## Mục tiêu học tập

Sau khi hoàn thành chương này, bạn sẽ có thể:
- Triển khai ứng dụng có khả năng phục hồi trên nhiều khu vực
- Áp dụng các mẫu hình bảo mật cho doanh nghiệp
- Cấu hình hoạt động giám sát toàn diện
- Tối ưu hóa chi phí ở quy mô lớn
- Thiết lập pipeline CI/CD bằng AZD

---

## 📚 Bài học

| # | Bài học | Mô tả | Thời gian |
|---|--------|-------------|------|
| 1 | [Thực hành AI trong môi trường sản xuất](production-ai-practices.md) | Mẫu hình triển khai cho doanh nghiệp | 90 phút |

---

## 🚀 Danh sách kiểm tra môi trường sản xuất

- [ ] Triển khai trên nhiều khu vực để tăng khả năng phục hồi
- [ ] Sử dụng danh tính được quản lý để xác thực (không cần khóa)
- [ ] Sử dụng Application Insights để giám sát
- [ ] Đã cấu hình ngân sách và cảnh báo chi phí
- [ ] Đã bật quét bảo mật
- [ ] CI/Tích hợp pipeline CD
- [ ] Kế hoạch khôi phục sau thảm họa

---

## 🏗️ Mẫu hình kiến trúc

### Mẫu hình 1: AI vi dịch vụ

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### Mẫu hình 2: AI hướng sự kiện

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 Các biện pháp bảo mật tốt nhất

```bicep
// Illustrative properties from different resources, NOT a standalone Bicep file.
// Attach identity to the application host:
identity: {
  type: 'SystemAssigned'
}

// AI account properties (also require private endpoints, DNS and app connectivity):
properties: {
  publicNetworkAccess: 'Disabled'
  networkAcls: {
    defaultAction: 'Deny'
  }
}
```

---

## 💰 Tối ưu hóa chi phí

| Chiến lược | Ràng buộc chính |
|----------|---------|
| Thu nhỏ về 0 (Container Apps) | Cần có trình kích hoạt phù hợp; các dịch vụ khác vẫn phát sinh chi phí |
| Dùng các bậc tiêu thụ cho môi trường phát triển | So sánh giá của các dịch vụ đã chọn và khối lượng công việc |
| Điều chỉnh quy mô theo lịch | Điều chỉnh quy mô thông qua hạ tầng được hỗ trợ/tự động hóa |
| Gói đặt trước/dung lượng được cấp phát | Chỉ sử dụng khi được hỗ trợ; các cam kết có thể làm tăng chi phí nhàn rỗi |

Sử dụng [mẫu tài nguyên ngân sách hoàn chỉnh](production-ai-practices.md#2-cost-monitoring-and-budgets) với ngày bắt đầu hợp lệ, phạm vi thanh toán, người nhận và quyền phù hợp. Ngân sách gửi cảnh báo; không giới hạn chi tiêu. Mức tiết kiệm phụ thuộc vào mức sử dụng được đo lường và không đảm bảo theo tỷ lệ phần trăm cụ thể.

---

## 📊 Thiết lập giám sát

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 Điều hướng

| Hướng | Chương |
|-----------|---------|
| **Trước** | [Chương 7: Khắc phục sự cố](../chapter-07-troubleshooting/README.md) |
| **Hoàn thành khóa học** | [Trang chủ khóa học](../../README.md) |

---

## 📖 Tài nguyên liên quan

- [Hướng dẫn về AI Agents](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [Giải pháp đa tác tử](../chapter-05-multi-agent/README.md)
- [Ví dụ về vi dịch vụ](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->