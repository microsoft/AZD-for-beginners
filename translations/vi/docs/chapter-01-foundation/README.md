# Chương 1: Nền tảng & Bắt đầu nhanh

**📚 Khóa học**: [AZD dành cho người mới bắt đầu](../../README.md) | **⏱️ Thời lượng**: 75–120 phút, bao gồm lần triển khai đầu tiên; các bài tập bổ sung sẽ mất nhiều thời gian hơn | **⭐ Độ phức tạp**: Người mới bắt đầu

---

## Tổng quan

Chương này giới thiệu Azure Developer CLI (azd) và các kiến thức cơ bản. Bạn sẽ tìm hiểu các khái niệm cốt lõi, cài đặt công cụ và triển khai ứng dụng đầu tiên lên Azure.

> **Phạm vi rà soát:** Các lệnh trong chương đã được đối chiếu với `azd 1.37.2` vào tháng 11.
> Bản [xác thực mẫu riêng vào tháng 12](../../examples/VALIDATION.md) sử dụng
> `azd 1.40.2` và bao gồm một số kiểm tra Azure trực tiếp đã chọn, không phải mọi nội dung bài học.

## Mục tiêu học tập

Sau khi hoàn thành chương này, bạn sẽ có thể:
- Hiểu Azure Developer CLI là gì và khác với Azure CLI như thế nào
- Cài đặt và cấu hình AZD trên nền tảng của bạn
- Triển khai ứng dụng đầu tiên lên Azure bằng `azd up`
- Dọn dẹp tài nguyên bằng `azd down`

---

## 📚 Bài học

| # | Bài học | Mô tả | Thời gian |
|---|--------|-------------|------|
| 1 | [Kiến thức cơ bản về AZD](azd-basics.md) | Các khái niệm cốt lõi, thuật ngữ và cấu trúc dự án | 15 phút |
| 2 | [Cài đặt & Thiết lập](installation.md) | Hướng dẫn cài đặt dành riêng cho từng nền tảng | 10 phút |
| 3 | [Dự án đầu tiên của bạn](first-project.md) | Thực hành: Triển khai ứng dụng web lên Azure | 20 phút |
| 4 | [Mang ứng dụng của bạn vào](bring-your-own-app.md) | Thêm azd vào dự án hiện có của bạn | 15 phút |
| 5 | [Dev Containers & Codespaces](dev-containers.md) | Môi trường azd có thể tái lập bằng dev containers | 15 phút |

---

## ✅ Bắt đầu tại đây: Xác thực thiết lập

Trước khi bắt đầu, hãy xác nhận máy tính của bạn đã sẵn sàng cho mẫu của Chương 1:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Nếu tập lệnh báo thiếu công cụ, hãy khắc phục trước rồi tiếp tục chương này.

---

## 🚀 Bắt đầu nhanh

Chạy các lệnh Bash này từ thư mục gốc của kho lưu trữ khi Docker đang chạy. Sử dụng
mẫu Flask cục bộ đang được duy trì; các mẫu todo cũ đã được lưu trữ.

```bash
# Check installation
azd version

# Authenticate for AZD
# Optional: az login if you plan to run Azure CLI commands directly
azd auth login

# Review and deploy the local sample
cd examples/container-app/simple-flask-api
azd up

# Verify before cleanup
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"

# Review the selected environment before confirming removal
azd down
```

Phản hồi tình trạng hoạt động dự kiến: HTTP 200 với `"status": "healthy"`. Xem
[hướng dẫn mẫu](../../../../examples/container-app/simple-flask-api) để kiểm tra CRUD.
Xác nhận việc xóa tài nguyên trong Azure; không dùng force hoặc purge làm lựa chọn mặc định.

---

## ✅ Tiêu chí hoàn thành

Sau khi hoàn thành chương này, bạn sẽ có thể:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 Điều hướng

| Hướng | Chương |
|-----------|---------|
| **Tiếp theo** | [Chương 2: Phát triển ưu tiên AI](../chapter-02-ai-development/README.md) |
| **Bỏ qua đến** | [Chương 3: Cấu hình](../chapter-03-configuration/README.md) |

---

## 📖 Tài nguyên liên quan

- [Tờ hướng dẫn nhanh về lệnh](../../resources/cheat-sheet.md)
- [Câu hỏi thường gặp](../../resources/faq.md)
- [Bảng thuật ngữ](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->