# Trò chuyện Azure OpenAI không cần mật khẩu

Mẫu trung gian này tạo một **tài khoản Microsoft Foundry chuyên dụng, dự án,
và bản triển khai mô hình**, sau đó chạy CLI trò chuyện Python trên máy của bạn. Mẫu sử dụng
đăng nhập Microsoft Entra và **API Responses v1 của OpenAI**. Không cần khóa API, mật khẩu,
bí mật trong Key Vault hoặc ứng dụng trò chuyện được lưu trữ.

Mặc định là `gpt-6.1-sol`, phiên bản `2026-09-29`, `GlobalStandard`, dung lượng 10.
Danh mục mô hình Azure ghi nhận phiên bản này là `GenerallyAvailable` ở East US 2
vào ngày 10 tháng 12 năm 2026. Tính khả dụng và hạn mức phụ thuộc vào đăng ký của bạn. Hãy kiểm tra
danh mục hiện tại và [hướng dẫn vòng đời mô hình](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
trước khi triển khai; không chọn các phiên bản không còn được khuyến nghị hoặc đã ngừng cung cấp.

## Những gì bạn sẽ học

- Cấp phát một dự án Foundry và mô hình biệt lập bằng azd/Bicep.
- Cấp quyền cho danh tính đã đăng nhập `Cognitive Services OpenAI User` truy cập.
- Sử dụng tính năng tự động làm mới mã thông báo mà không lưu thông tin xác thực trong ứng dụng.
- Lưu lịch sử hội thoại cục bộ và diễn giải mức sử dụng mà không tự bịa ra chi phí.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Yêu cầu trước

Sử dụng bản ổn định hiện tại [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(bản phát hành đã kiểm tra: **1.40.2**), Azure CLI và Python **3.11+**. Tài khoản thực hiện
việc triển khai phải được phép tạo tài nguyên Foundry, triển khai mô hình và
gán vai trò. Hoạt động suy luận sử dụng danh tính đã đăng nhập, không chỉ dựa vào quyền
quản lý tài nguyên.

```bash
azd auth login
az login
azd version
az version
```

Chọn gói đăng ký phù hợp cho từng công cụ. Không sao chép mã thông báo hoặc thông tin tài khoản
vào mã nguồn, ảnh chụp màn hình, báo cáo sự cố hoặc mô tả PR.

## Cung cấp và chạy

Từ thư mục gốc của kho mã, khởi tạo môi trường của mẫu:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

Xem xét các thay đổi về tài nguyên và phân công vai trò trước khi chấp nhận. Không có
dịch vụ ứng dụng trong `azure.yaml`; `azd provision` tạo cơ sở hạ tầng.
Dự án được đặt tên là `chat-learning` trong tài khoản mới được tạo.

**Bash:**

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

**PowerShell:**

```powershell
$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT
$env:AZURE_OPENAI_MODEL = azd env get-value AZURE_OPENAI_MODEL
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r src\requirements.txt
python src\chat.py
```

Mong đợi: tên mô hình và giới hạn token xuất hiện, tiếp theo là `You:`.
lời chào ngắn. Phản hồi thành công bao gồm văn bản và số lượng token khác không.
SDK sử dụng `DefaultAzureCredential` và tự động làm mới token.
Tính năng xác thực bằng khóa cục bộ bị tắt trên tài khoản.

Lệnh: `stats`, `clear`, và `quit`/`exit`. `clear` xóa lịch sử cuộc trò chuyện
nhưng vẫn giữ nguyên tổng mức sử dụng của phiên. Các yêu cầu đặt `store=False`; ứng dụng
chỉ lưu lịch sử trong bộ nhớ. Điều này không đảm bảo rằng dịch vụ không ghi nhật ký hoặc lưu giữ dữ liệu
: hãy xem lại chính sách xử lý dữ liệu của dịch vụ.

## Cấu hình và chi phí

| Biến thời gian chạy | Ý nghĩa |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Điểm cuối tài nguyên HTTPS bắt buộc, không bao gồm đường dẫn API |
| `AZURE_OPENAI_MODEL` | Tên triển khai; mặc định `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Ngân sách đầu ra bao gồm cả phần suy luận; mặc định 4096, phạm vi 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | Mức giá USD tùy chọn trên mỗi 1.000 token đầu vào |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | Mức giá USD tùy chọn trên mỗi 1.000 token đầu ra |

Thiết lập **cả hai** mức giá hoặc không đặt mức nào. Nếu thiếu chúng, CLI sẽ báo cáo `not configured`,
chứ không phải một ước tính 0 đô la gây hiểu lầm. Mức giá không bao giờ được suy ra từ
tên triển khai. Các ước tính đã cấu hình không tính đến chiết khấu cho đầu vào được lưu trong bộ nhớ đệm, SKU/khu vực
có khác biệt, các lần thử lại hoặc thuế; hãy xác minh [giá hiện hành](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

Để chọn một mô hình hiện tại khác, hãy thay đổi `openAIModelName`, `openAIModelVersion`,
và `openAICapacity` trong `infra/main.bicep`, hãy kiểm tra vòng đời danh mục/SKU/hạn ngạch
cấp phát lại. Biến mô hình trong thời gian chạy chỉ chọn một bản triển khai hiện có.
Mẫu cố ý lược bỏ temperature, thông số không được hỗ trợ bởi mọi
mô hình suy luận. Mẫu sử dụng `max_output_tokens` thay vì phiên bản cũ `max_tokens`.

## Xác minh và khắc phục sự cố

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Đây là các bài kiểm thử hồi quy mô phỏng, không phải bằng chứng về suy luận trên đám mây. Hãy xác minh suy luận trực tiếp
bằng cách chạy CLI sau khi cấp phát. Kiểm tra khả năng ghi nhớ ngữ cảnh bằng cách yêu cầu nó ghi nhớ
`cedar`, rồi hỏi từ nào bạn đã cung cấp. Cách diễn đạt chính xác của mô hình có thể khác nhau.

- **403:** kiểm tra tenant đã đăng nhập và `Cognitive Services OpenAI User` vai trò;
  các lần gán vai trò mới có thể mất vài phút để có hiệu lực.
- **404:** kiểm tra endpoint, tên deployment, trạng thái model và môi trường đã chọn.
- **429:** chờ và xác minh hạn mức theo khu vực. Các lượt thất bại không được lưu vào lịch sử cục bộ.
- **Phản hồi chưa hoàn chỉnh:** tăng ngân sách token đầu ra hoặc kiểm tra bộ lọc nội dung.
- **Cuộc trò chuyện dài:** sử dụng `clear`; ví dụ không cắt bớt ngữ cảnh.

Các điểm cuối công khai được bật để phục vụ mục đích học tập. Hãy bổ sung xác thực ứng dụng và mạng
các biện pháp kiểm soát, đánh giá, giám sát và lưu trữ trước khi xây dựng dịch vụ được lưu trữ.
Dự án này không triển khai tác nhân, chuyển đổi dự phòng tự động hoặc các biện pháp gia cố để sẵn sàng cho môi trường sản xuất.

## Dọn dẹp

Từ thư mục mẫu này, hãy xem xét các tài nguyên cụ thể trước khi xác nhận:

```bash
azd down
```

**Di chuyển:** các phiên bản cũ hơn đã tạo một tài khoản OpenAI dựa trên khóa API và Key
Vault. Bản sửa đổi này tạo ra một tài khoản khác không cần mật khẩu/cấu trúc dự án.
Sử dụng một **môi trường mới**, sau đó xem xét và xóa riêng mọi môi trường cũ;
việc triển khai lại từng phần không tự động xóa các bí mật trong vault cũ/bí mật.

[API v1 và xác thực](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [Danh mục ví dụ](../README.md) · [Trang chủ khóa học](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->