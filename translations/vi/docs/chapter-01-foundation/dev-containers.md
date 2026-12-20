# Dev Containers & GitHub Codespaces cho azd

**Điều hướng chương:**
- **📚 Trang chủ khóa học**: [AZD For Beginners](../../README.md)
- **📖 Chương hiện tại**: Chương 1 - Nền tảng & Bắt đầu nhanh
- **⬅️ Trước**: [Mang ứng dụng của riêng bạn](bring-your-own-app.md)
- **🚀 Tiếp theo**: [Chương 2: Phát triển ưu tiên AI](../chapter-02-ai-development/README.md)

> Mục tiêu rà soát lệnh và cấu hình: `azd 1.37.2` (tháng 11 năm 2026). Quá trình tạo container và triển khai lên Azure không được thực hiện trong đợt rà soát này.

## Giới thiệu

Cài đặt azd, môi trường chạy ngôn ngữ phù hợp, Docker và Azure CLI trên mọi máy là một việc tốn công—và đây là lý do hàng đầu khiến một hướng dẫn “chạy được trên máy tôi” lại thất bại với người khác. Một **dev container** giải quyết vấn đề này bằng cách mô tả toàn bộ bộ công cụ của bạn trong một tệp. Bất kỳ ai mở dự án trong VS Code hoặc GitHub Codespaces đều có cùng một môi trường chính xác, với azd đã được cài đặt sẵn. Bài học này hướng dẫn bạn cách thêm một dev container.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:
- Hiểu dev container là gì và vì sao nó hữu ích khi dùng azd
- Thêm một `.devcontainer/devcontainer.json` vào dự án
- Đưa azd, Azure CLI và Docker vào qua các *tính năng Dev Container*
- Mở dự án trong GitHub Codespaces hoặc VS Code

## Kết quả học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:
- Tạo một `devcontainer.json` cho dự án azd
- Thêm azd và các công cụ Azure mà không cần cài đặt thủ công
- Chạy `azd up` bên trong container hoặc Codespace

---

## Dev Container là gì?

Dev container là môi trường phát triển dựa trên Docker, được định nghĩa bằng một tệp `.devcontainer/devcontainer.json` trong kho lưu trữ của bạn. Khi bạn mở dự án:

- **VS Code** (có phần mở rộng Dev Containers) sẽ tạo container và kết nối vào đó.
- **GitHub Codespaces** sẽ tạo cùng container đó trên đám mây và cung cấp cho bạn trình soạn thảo trên trình duyệt.

Dù theo cách nào, mọi người đóng góp đều có các công cụ giống hệt nhau—không cần khắc phục sự cố kiểu “bạn đã cài azd chưa?”.

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## Bước 1: Tạo tệp devcontainer

Tạo `.devcontainer/devcontainer.json` ở thư mục gốc của dự án:

```json
{
  "name": "azd-project",
  "image": "mcr.microsoft.com/devcontainers/base:bookworm",
  "features": {
    "ghcr.io/devcontainers/features/azure-cli:1": {},
    "ghcr.io/azure/azure-dev/azd:0": { "version": "1.40.2" },
    "ghcr.io/devcontainers/features/docker-in-docker:2": {},
    "ghcr.io/devcontainers/features/node:1": {}
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-azuretools.azure-dev",
        "ms-azuretools.vscode-bicep"
      ]
    }
  },
  "forwardPorts": [3000],
  "postCreateCommand": "azd version"
}
```

Chức năng của từng phần:

| Khóa | Mục đích |
|-----|---------|
| `image` | Hệ điều hành cơ sở cho container |
| `features` | Các trình cài đặt dựng sẵn—ở đây gồm: Azure CLI, **azd**, Docker và Node.js |
| `customizations.vscode.extensions` | Tự động cài đặt các phần mở rộng VS Code cho azd và Bicep |
| `forwardPorts` | Đưa cổng của ứng dụng ra trình duyệt |
| `postCreateCommand` | Chạy một lần sau khi tạo container (ở đây là bước kiểm tra sơ bộ) |

> Phiên bản tính năng (`azd:0`) và phiên bản CLI đã cài đặt là hai thứ khác nhau. Đặt tùy chọn `version` của tính năng thành `"1.40.2"` để ghim phiên bản CLI; không dùng phiên bản CLI làm thẻ tính năng. Bản ghim này được cập nhật vào ngày 10 tháng 12 năm 2026; nội dung rà soát tháng 11 ở trên vẫn phản ánh mốc lịch sử.

Kho lưu trữ khóa học sử dụng môi trường phát triển/dựa trên Debian Bookworm với Python 3.15
và Node.js 26 LTS. Các image ứng dụng đã được kiểm tra riêng;
điều này không chứng nhận một bản dựng tính năng Codespaces hoặc Dev Containers hoàn chỉnh.

---

## Bước 2: Khớp tính năng với ngôn ngữ của ứng dụng

Thay tính năng `node` bằng tính năng phù hợp với ứng dụng của bạn:

```jsonc
// Python project
"ghcr.io/devcontainers/features/python:1": {},

// .NET project
"ghcr.io/devcontainers/features/dotnet:2": {},

// Java project
"ghcr.io/devcontainers/features/java:1": {},

// Go project
"ghcr.io/devcontainers/features/go:1": {}
```

Giữ `docker-in-docker` khi tạo image cục bộ. Việc tạo image ACR từ xa đã cấu hình (`docker.remoteBuild: true`) là một lựa chọn khác; chỉ riêng loại máy chủ không phải lúc nào cũng yêu cầu Docker cục bộ.

---

## Bước 3: Mở dự án

**Trong VS Code:**
1. Cài đặt phần mở rộng **Dev Containers** .
2. Mở thư mục dự án.
3. Nhấp vào **Mở lại trong Container** khi được nhắc (hoặc chạy *Dev Containers: Mở lại trong Container*).

**Trong GitHub Codespaces:**
1. Đẩy kho lưu trữ lên GitHub.
2. Nhấp vào **Code → Codespaces → Tạo codespace trên main**.
3. Chờ container được tạo—azd đã sẵn sàng trong terminal.

Nếu lệnh sau khi tạo của kho lưu trữ không thể tải các gói Python xuống do
lỗi bắt tay TLS, trước tiên hãy kiểm tra mạng và hướng dẫn của tổ chức bạn.
Nếu bạn tin cậy và được phép sử dụng máy nhân bản PyPI công khai của Tsinghua, bạn có thể
thử chạy lại lệnh một lần trong terminal của container mà không thay đổi cấu hình
container:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

Thao tác này gửi các yêu cầu gói đến máy nhân bản của bên thứ ba đó và giữ nguyên
việc xác minh TLS. Đây là giải pháp tạm thời tùy chọn, không phải yêu cầu bắt buộc.

---

## Bước 4: Triển khai từ bên trong container

azd được cài đặt sẵn trong container, vì vậy quy trình thông thường sẽ hoạt động ngay:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **Vì sao `--use-device-code`?** Trong container từ xa hoặc Codespace không có trình duyệt cục bộ để chuyển hướng đến, nên đăng nhập bằng mã thiết bị là cách đáng tin cậy. Bạn sẽ dán một mã vào tab trình duyệt để hoàn tất đăng nhập.

---

## Các vấn đề thường gặp

| Vấn đề | Cách khắc phục |
|---------|-----|
| `azd up` không thể tạo image | Thêm tính năng `docker-in-docker` feature |
| Đăng nhập bằng trình duyệt bị treo trong Codespaces | Sử dụng `azd auth login --use-device-code` |
| Công cụ giữa các thành viên không giống nhau | Ghim CLI thông qua tùy chọn `version` của tính năng azd và ghim các môi trường chạy ngôn ngữ |
| Không thể truy cập ứng dụng trong trình duyệt | Thêm cổng vào `forwardPorts` |

---

## Tóm tắt

- Dev container giúp mọi người tái tạo nhất quán bộ công cụ azd của bạn.
- Thêm azd, Azure CLI và Docker thông qua các *tính năng Dev Container*.
- Chọn tính năng ngôn ngữ phù hợp với ứng dụng và giữ nguyên `docker-in-docker` cho các máy chủ container.
- Dùng đăng nhập bằng mã thiết bị khi chạy bên trong Codespaces.

---

## 🔗 Điều hướng

| Hướng | Tài nguyên |
|-----------|----------|
| **Trước** | [Mang ứng dụng của riêng bạn](bring-your-own-app.md) |
| **Trang chủ chương** | [Chương 1: Nền tảng & Bắt đầu nhanh](README.md) |
| **Chương tiếp theo** | [Chương 2: Phát triển ưu tiên AI](../chapter-02-ai-development/README.md) |

## 📖 Tài nguyên liên quan

- [Cài đặt & Thiết lập](installation.md)
- [Bảng tham khảo lệnh](../../resources/cheat-sheet.md)
- [Đặc tả Dev Containers chính thức](https://containers.dev/)
- [Tính năng Dev Container của azd](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->