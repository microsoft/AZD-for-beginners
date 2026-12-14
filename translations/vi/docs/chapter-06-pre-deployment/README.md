# Chương 6: Lập kế hoạch và xác thực trước khi triển khai

**📚 Khóa học**: [AZD dành cho người mới bắt đầu](../../README.md) | **⏱️ Thời lượng**: Đọc trong 2–4 giờ; cần thêm thời gian cho các bài thực hành đã điều chỉnh | **⭐ Độ phức tạp**: Trung cấp–Nâng cao

---

## Tổng quan

Chương này trình bày các bước lập kế hoạch và xác thực thiết yếu trước khi triển khai ứng dụng. Tìm hiểu cách tránh những sai lầm tốn kém bằng việc lập kế hoạch dung lượng, chọn SKU và thực hiện các bước kiểm tra trước khi triển khai đúng cách.

> **Phạm vi đánh giá:** Hướng dẫn lệnh trong chương đã được đối chiếu với `azd 1.37.2`
> vào tháng 11. Bản xác thực mẫu riêng vào tháng [12](../../examples/VALIDATION.md)
> sử dụng `azd 1.40.2` và cho thấy rằng bản xem trước và hạn ngạch không phải là cam kết dành riêng dung lượng
> Các phần bài học dài hơn không phải là những dự án triển khai hoàn chỉnh.

## Mục tiêu học tập

Sau khi hoàn thành chương này, bạn sẽ có thể:
- Chạy các bước kiểm tra trước khi triển khai
- Lập kế hoạch dung lượng và ước tính yêu cầu tài nguyên
- Chọn SKU phù hợp để tối ưu hóa chi phí
- Cấu hình Application Insights để giám sát
- Hiểu các mẫu phối hợp đa tác nhân và yêu cầu triển khai của chúng

---

## 📚 Bài học

| # | Bài học | Mô tả | Thời gian |
|---|--------|-------------|------|
| 1 | [Kiểm tra trước khi triển khai](preflight-checks.md) | Xác thực cấu hình trước khi triển khai | 15 phút |
| 2 | [Lập kế hoạch dung lượng](capacity-planning.md) | Ước tính yêu cầu tài nguyên | 20 phút |
| 3 | [Chọn SKU](sku-selection.md) | Chọn bậc giá phù hợp | 15 phút |
| 4 | [Application Insights](application-insights.md) | Cấu hình tính năng giám sát | 20 phút |
| 5 | [Các mẫu phối hợp](coordination-patterns.md) | Thiết kế điều phối đa tác nhân nâng cao | 60–75 phút |

---

## 🚀 Bắt đầu nhanh

```bash
# Check subscription quotas
az vm list-usage --location eastus --output table

# Preview infrastructure changes (inspect template hooks before running)
azd provision --preview

# Validate Bicep syntax
az bicep build --file infra/main.bicep

# Check environment configuration
azd env get-values
```

---

## ☑️ Danh sách kiểm tra trước khi triển khai

### Trước khi triển khai `azd provision`

- [ ] Đã xác minh hạn ngạch cho khu vực
- [ ] Đã chọn SKU phù hợp
- [ ] Đã xem xét ước tính chi phí
- [ ] Quy ước đặt tên nhất quán
- [ ] Bảo mật/Đã cấu hình RBAC

### Trước khi triển khai `azd deploy`

- [ ] Đã thiết lập biến môi trường
- [ ] Thông tin bí mật được lưu trong Key Vault
- [ ] Đã xác minh chuỗi kết nối
- [ ] Đã cấu hình kiểm tra tình trạng hoạt động

---

## 💰 Hướng dẫn chọn SKU

| Khối lượng công việc | Phát triển | Sản xuất |
|----------|-------------|------------|
| Container Apps | Mức tiêu thụ | Mức tiêu thụ hoặc hồ sơ khối lượng công việc chuyên dụng, dựa trên tải đã đo được |
| App Service | B1/B2 | P1v3 trở lên |
| Các mô hình Azure OpenAI | Loại triển khai trả tiền theo mức sử dụng được hỗ trợ | Trả tiền theo mức sử dụng hoặc thông lượng được cấp trước; mô hình/phụ thuộc vào khu vực |
| AI Search | Miễn phí/Basic trong giới hạn cho phép | Bậc Basic hoặc Standard được định cỡ phù hợp với chỉ mục, bản sao và tải truy vấn |

---

## 🔗 Điều hướng

| Hướng | Chương |
|-----------|---------|
| **Trước** | [Chương 5: Đa tác nhân](../chapter-05-multi-agent/README.md) |
| **Tiếp theo** | [Chương 7: Khắc phục sự cố](../chapter-07-troubleshooting/README.md) |

---

## 📖 Tài nguyên liên quan

- [Hướng dẫn cấu hình](../chapter-03-configuration/configuration.md)
- [Hướng dẫn triển khai](../chapter-04-infrastructure/deployment-guide.md)
- [Các sự cố thường gặp](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->