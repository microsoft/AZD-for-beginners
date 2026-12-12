# Chương 4: Cơ sở hạ tầng dưới dạng mã và triển khai

**📚 Khóa học**: [AZD cho người mới bắt đầu](../../README.md) | **⏱️ Thời lượng**: 2–3 giờ đọc; dành thêm thời gian cho các bài tập triển khai | **⭐ Độ phức tạp**: Trung cấp

---

## Tổng quan

Chương này trình bày về Cơ sở hạ tầng dưới dạng mã (IaC) cùng các mẫu Bicep, việc cấp phát tài nguyên và chiến lược triển khai bằng Azure Developer CLI.

> **Phạm vi rà soát:** Các lệnh trong chương đã được đối chiếu với `azd 1.37.2` vào tháng 11.
> Bản [xác thực mẫu riêng vào tháng 12](../../examples/VALIDATION.md) sử dụng
> `azd 1.40.2` và bao gồm một số lượt kiểm tra Azure trực tiếp được chọn, không phải mọi phần trong bài học.

## Mục tiêu học tập

Sau khi hoàn thành chương này, bạn sẽ có thể:
- Hiểu cấu trúc và cú pháp của mẫu Bicep
- Cấp phát tài nguyên Azure bằng `azd provision`
- Triển khai ứng dụng bằng `azd deploy`
- Triển khai các chiến lược triển khai xanh-lam và cuốn chiếu

---

## 📚 Bài học

| # | Bài học | Mô tả | Thời gian |
|---|--------|-------------|------|
| 1 | [Cấp phát tài nguyên](provisioning.md) | Quản lý tài nguyên Azure bằng AZD | 45 phút |
| 2 | [Hướng dẫn triển khai](deployment-guide.md) | Các chiến lược triển khai ứng dụng | 45 phút |
| 3 | [Tự tạo mẫu của bạn](custom-templates.md) | Xây dựng và phát hành các mẫu azd có thể tái sử dụng | 30 phút |

---

## 🚀 Bắt đầu nhanh

Từ thư mục gốc của kho lưu trữ, hãy dùng mẫu Flask được duy trì và đảm bảo Docker đang chạy.
Trước tiên hãy xem trước, sau đó chỉ cấp phát và triển khai trong môi trường học tập bạn đã chọn.

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new infrastructure-practice

# Preview what will be created
azd provision --preview

# Provision infrastructure only
azd provision

# Deploy code only
azd deploy

# Verify the application, not just provisioning
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Ngoài ra, `azd up` kết hợp việc cấp phát và triển khai; đừng chạy lệnh này như
một bước bắt buộc bổ sung. Sau khi xác minh, hãy xem xét `azd down` và xác nhận
việc xóa tài nguyên của môi trường đã chọn.

---

## 📁 Cấu trúc dự án AZD

```
my-project/
├── azure.yaml            # ← Project definition
├── infra/                # ← Infrastructure as Code
│   ├── main.bicep        # Entry point
│   ├── main.parameters.json
│   └── modules/          # Reusable components
│       ├── web.bicep
│       └── database.bicep
└── src/                  # Application code
    └── api/
```

---

## 🔧 Các lệnh thiết yếu

| Lệnh | Mô tả |
|---------|-------------|
| `azd init` | Khởi tạo dự án |
| `azd provision` | Tạo tài nguyên Azure |
| `azd deploy` | Triển khai mã ứng dụng |
| `azd up` | cấp phát + triển khai |
| `azd down` | Xem xét và xóa các tài nguyên do môi trường đã chọn quản lý |

---

## 🔗 Điều hướng

| Hướng | Chương |
|-----------|---------|
| **Trước** | [Chương 3: Cấu hình](../chapter-03-configuration/README.md) |
| **Tiếp theo** | [Chương 5: Giải pháp đa tác tử](../chapter-05-multi-agent/README.md) |

---

## 📖 Tài nguyên liên quan

- [Kiểm tra trước khi triển khai](../chapter-06-pre-deployment/README.md)
- [Ví dụ về Container App](../../examples/container-app/README.md)
- [Ví dụ về ứng dụng cơ sở dữ liệu](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->