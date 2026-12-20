# Chương 7: Khắc phục sự cố và gỡ lỗi

**📚 Khóa học**: [AZD For Beginners](../../README.md) | **⏱Thời lượng**: 1–1,5 giờ | **⭐ Độ phức tạp**: Trung cấp

---

## Tổng quan

Chương này giúp bạn chẩn đoán và khắc phục các sự cố thường gặp khi làm việc với Azure Developer CLI, từ lỗi triển khai đến các vấn đề riêng của AI.

> **Phạm vi rà soát:** Hướng dẫn lệnh trong chương đã được đối chiếu với `azd 1.37.2`
> vào tháng 11. Việc xác thực mẫu riêng vào tháng [12](../../examples/VALIDATION.md)
> sử dụng `azd 1.40.2` và ghi nhận các lỗi cũng như giới hạn thực tế của dịch vụ.
> Thay tên và ID tài nguyên ví dụ; không bao giờ công khai dữ liệu chẩn đoán thô, riêng tư.

## Mục tiêu học tập

Sau khi hoàn thành chương này, bạn sẽ có thể:
- Chẩn đoán các lỗi triển khai AZD thường gặp
- Gỡ lỗi xác thực và sự cố về quyền
- Khắc phục sự cố kết nối dịch vụ AI
- Sử dụng Azure Portal và CLI để khắc phục sự cố

---

## 📚 Bài học

| # | Bài học | Mô tả | Thời gian |
|---|--------|-------------|------|
| 1 | [Sự cố thường gặp](common-issues.md) | Các vấn đề thường gặp | 30 phút |
| 2 | [Hướng dẫn gỡ lỗi](debugging.md) | Các chiến lược gỡ lỗi từng bước | 45 phút |
| 3 | [Khắc phục sự cố AI](ai-troubleshooting.md) | Các vấn đề riêng của AI | 30 phút |

---

## 🚨 Khắc phục nhanh

### Sự cố xác thực
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### Lỗi cấp phát tài nguyên
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### Xung đột tài nguyên
Trước tiên, hãy kiểm tra tài nguyên hiện có và lỗi triển khai. Đừng xóa môi trường dùng chung hoặc môi trường sản xuất để giải quyết xung đột tên. Với một **môi trường mới dùng một lần**, hãy dùng tên duy nhất:

```bash
azd env new different-name
azd up
```

### Vượt quá hạn mức
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

Việc thay đổi `AZURE_LOCATION` không di chuyển các tài nguyên hiện có và có thể gây ra xung đột vị trí khi triển khai lại.

---

## 📋 Tham chiếu mã lỗi

| Lỗi | Nguyên nhân | Giải pháp |
|-------|-------|----------|
| `AuthenticationError` | Chưa đăng nhập | `azd auth login` |
| `ResourceNotFound` | Thiếu tài nguyên | Kiểm tra tên tài nguyên |
| `QuotaExceeded` | Giới hạn đăng ký | Yêu cầu tăng hạn mức |
| `InvalidTemplate` | Lỗi cú pháp Bicep | `az bicep build` |
| `Conflict` | Tài nguyên đã tồn tại | Dùng tên mới hoặc xóa tài nguyên |
| `Forbidden` | Không đủ quyền | Kiểm tra vai trò RBAC |

---

## 🔄 Đặt lại và khôi phục

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

Việc đặt lại hoàn toàn sẽ xóa dữ liệu và có thể thay đổi các điểm cuối. Hãy sao lưu trước và xem kỹ các lời nhắc xác nhận xóa. `--force --purge` chỉ phù hợp với môi trường dùng một lần khi bạn chủ ý thực hiện thao tác xóa không thể hoàn tác.

---

## 🔗 Điều hướng

| Hướng | Chương |
|-----------|---------|
| **Trước** | [Chương 6: Trước khi triển khai](../chapter-06-pre-deployment/README.md) |
| **Tiếp theo** | [Chương 8: Sản xuất](../chapter-08-production/README.md) |

---

## 📖 Tài nguyên liên quan

- [Kiểm tra trước khi triển khai](../chapter-06-pre-deployment/preflight-checks.md)
- [Hướng dẫn cấu hình](../chapter-03-configuration/configuration.md)
- [Các vấn đề AZD trên GitHub](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->