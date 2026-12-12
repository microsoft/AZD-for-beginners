# Chương 3: Cấu hình & Xác thực

**📚 Khóa học**: [AZD Cho Người Mới Bắt Đầu](../../README.md) | **⏱️ Thời lượng**: 90-150 phút, bao gồm thực hành tích hợp | **⭐ Độ phức tạp**: Trung cấp

---

## Tổng quan

Chương này trình bày cấu hình môi trường, các mô hình xác thực và các biện pháp bảo mật tốt nhất cho hoạt động triển khai bằng Azure Developer CLI.

> **Phạm vi rà soát:** Các lệnh trong chương đã được đối chiếu với `azd 1.37.2` vào tháng 11.
> Phần riêng biệt [xác thực mẫu tháng 12](../../examples/VALIDATION.md) sử dụng
> `azd 1.40.2` và bao gồm một số kiểm tra Azure trực tiếp được chọn, chứ không phải mọi phần nội dung bài học.

## Mục tiêu học tập

Sau khi hoàn thành chương này, bạn sẽ có thể:
- Nắm vững thứ bậc cấu hình AZD
- Quản lý nhiều môi trường (phát triển, thử nghiệm, sản xuất)
- Triển khai xác thực an toàn bằng danh tính được quản lý
- Cấu hình các thiết lập dành riêng cho từng môi trường

---

## 📚 Bài học

| # | Bài học | Mô tả | Thời gian |
|---|--------|-------------|------|
| 1 | [Hướng dẫn cấu hình](configuration.md) | Thiết lập và quản lý môi trường | 30 phút |
| 2 | [Xác thực & Bảo mật](authsecurity.md) | Các mô hình danh tính được quản lý và RBAC | 30 phút |

---

## 🚀 Bắt đầu nhanh

Chạy lệnh từ thư mục gốc của một **ứng dụng azd đã được khởi tạo**, chứ không phải kho lưu trữ khóa học. Hãy dùng tên môi trường chưa được sử dụng nếu các tên này đã tồn tại.

```bash
# Create multiple environments
azd env new dev
azd env new staging
azd env new prod

# Switch environments
azd env select prod

# Set environment variables
azd env set AZURE_LOCATION eastus
azd env set SKU_NAME P1v3

# View configuration
azd env get-values
```

`SKU_NAME` chỉ mang tính minh họa: nó chỉ ảnh hưởng đến cơ sở hạ tầng nếu mẫu của bạn sử dụng nó một cách tường minh. Các giá trị thông thường `azd env set` được lưu cục bộ dưới dạng văn bản thuần; chúng không phải là nơi lưu trữ bí mật an toàn.

---

## 🔧 Thứ bậc cấu hình

Hãy phân biệt rõ ba phạm vi cấu hình khác nhau: tùy chọn toàn cục (`azd config`), cấu trúc dự án (`azure.yaml`), và các giá trị theo từng môi trường (`azd env`). Cờ chỉ ghi đè những thiết lập mà chúng thực sự hỗ trợ; không có cơ chế áp dụng chung mọi biến môi trường tùy ý lên `azure.yaml` hoặc Bicep.

---

## 🔐 Các biện pháp bảo mật tốt nhất

```bash
# Runtime managed identity must be enabled in infrastructure and granted RBAC.
# To authenticate azd itself on an Azure host with an assigned identity:
# azd auth login --managed-identity

# Check AZD authentication status
azd auth login --check-status

# Optional: verify Azure CLI context if you plan to run az commands
az account show

# Re-authenticate if needed
azd auth login

# Optional: refresh Azure CLI authentication for az commands
az login
```

---

## 🔗 Điều hướng

| Hướng | Chương |
|-----------|---------|
| **Trước** | [Chương 2: Phát triển AI](../chapter-02-ai-development/README.md) |
| **Tiếp theo** | [Chương 4: Cơ sở hạ tầng](../chapter-04-infrastructure/README.md) |

---

## 📖 Tài nguyên liên quan

- [Kiểm tra trước khi triển khai](../chapter-06-pre-deployment/README.md)
- [Khắc phục sự cố](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->