# Khung cơ sở hạ tầng đa tác nhân cho Bán lẻ

**Ví dụ kiến trúc nâng cao — không phải ứng dụng đa tác nhân hoạt động.**

[Trang khóa học](../../README.md) ·
[Chương 5](../../docs/chapter-05-multi-agent/README.md) ·
[Bản thiết kế kiến trúc](../retail-scenario.md)

## Những gì được triển khai

Thư mục này chứa một mẫu ARM, các tham số, và một script triển khai Bash.
Không có **`azure.yaml` hoặc mã nguồn ứng dụng bán lẻ**.

| Tài nguyên | Trạng thái thực tế sau khi cấp phát |
|---|---|
| Tài khoản Azure OpenAI chính | `chat` triển khai sử dụng `gpt-6.1-sol` phiên bản `2026-09-29`, `GlobalStandard` |
| Tài khoản OpenAI phụ (không bắt buộc) | `inventory` triển khai, mô hình `gpt-5.4-mini` phiên bản `2026-03-17`, `GlobalStandard` |
| Tài khoản embeddings (không bắt buộc) | `embedding` triển khai, `text-embedding-3-small` phiên bản `1`, `GlobalStandard`; không có quy trình lập chỉ mục |
| Tài khoản OpenAI chấm điểm | `grader` triển khai, mô hình `gpt-6.1-sol` phiên bản `2026-09-29`, `GlobalStandard`; không có bộ đánh giá |
| AI Search | Dịch vụ trống; không có chỉ mục hoặc tài liệu |
| Storage | Trống `documents` và `uploads` vùng chứa blob |
| Cosmos DB | Tài khoản serverless, `chathistory` cơ sở dữ liệu, `conversations` vùng chứa được phân vùng theo `/userId`, TTL của mục là 30 ngày |
| Container Apps | Bộ định tuyến và giao diện người dùng đều chạy `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` trên cổng 80 |
| Key Vault (không bắt buộc) | Kho lưu trữ trống có bật RBAC; **không có bí mật hoặc chỉ định vai trò** |
| Application Insights / Log Analytics (không bắt buộc) | Thu thập nhật ký tài nguyên và môi trường; không có thiết bị đo đạc tùy chỉnh cho ứng dụng, cảnh báo hoặc bảng điều khiển |
| Document Intelligence | Tài khoản S0; không có quy trình xử lý tài liệu |

Bing Search v7 kế thừa đã ngừng hoạt động vào ngày 11 tháng 8 năm 2025 và **không được cấp phát**.
Không có tích hợp thay thế web-grounding được thực hiện.

**Không bao gồm:** đại lý khách hàng/kho, API router `/chat`, giao diện trò chuyện frontend,
sơ đồ tìm kiếm hoặc script nhập liệu, Azure Container Registry, điểm cuối riêng tư,
danh tính được quản lý, phân quyền RBAC, tự động chuyển đổi khi sự cố, Front Door, bộ quét red-team,
CLI đánh giá, xác thực, hoặc CI/CD.

Thông báo thành công ARM chỉ xác nhận việc cấp phát tài nguyên. Nó không chứng nhận
chức năng ứng dụng, bảo mật, khả dụng, hay sẵn sàng cho sản xuất.

## Yêu cầu và chi phí

- Bash (Git Bash/WSL trên Windows) và
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, có sẵn dưới dạng `python3`, dùng để kiểm tra sơ bộ/SKU/hạn mức
  cho vòng đời mô hình ở chế độ chỉ đọc. Công cụ chỉ sử dụng thư viện chuẩn của Python.
- Một đăng ký có quyền tạo tất cả tài nguyên được liệt kê.
- Kiểm tra tính khả dụng của **từng mô hình/phiên bản/SKU ở từng khu vực đã chọn** và
  hạn mức cho đăng ký của bạn. Các giá trị mặc định chỉ là ví dụ, không phải cam kết.
  Tham khảo [tính khả dụng của mô hình](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Chọn một nhóm tài nguyên chuyên dụng mà bạn có thể xóa sau khi kiểm thử.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Vị trí mặc định: chính `eastus2`, phụ `westus3`, embeddings `francecentral`;
grader mặc định sử dụng khu vực chính trừ khi `graderLocation` được cung cấp.
`--no-multi-region` bỏ qua các tài khoản phụ và embeddings; không bỏ qua
tài khoản grader.

Search tính phí khi được cấp phát ngay cả khi trống. Số bản sao container tối thiểu,
độ dư thừa lưu trữ, yêu cầu/lưu trữ Cosmos DB, token mô hình, cuộc gọi Document Intelligence
và nhập liệu/lưu trữ nhật ký có thể phát sinh phí. Không có **tổng cố định hoặc xác thực
hàng tháng**. Ước tính SKU chính xác trong
[máy tính giá Azure](https://azure.microsoft.com/pricing/calculator/) và
cấu hình ngân sách trước khi triển khai.

### Chế độ triển khai

Các thiết lập này là kích thước tài nguyên, **không phải chứng nhận sản xuất hoặc SLA**:

| Chế độ | Đơn vị công suất chat / mini / embedding / grader | Bản sao Router | Bản sao Frontend | Cấp độ Search | Storage |
|---|---|---|---|---|---|
| tối thiểu | 10 / 10 / 20 / 5 | 0–3 | 1–2 | cơ bản, 1 bản sao | Standard_LRS |
| chuẩn | 20 / 15 / 30 / 15 | 1–3 | 1–2 | chuẩn, 1 bản sao | Standard_ZRS |
| cao cấp | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 2 bản sao | Standard_GRS |

Đơn vị công suất mô hình là theo mô hình/SKU; không cộng chúng như một bảo đảm TPM chung.
Cao cấp không cho phép Container Apps dự phòng theo vùng: điều đó cần
thiết kế mạng bổ sung. Search cơ bản hỗ trợ tìm kiếm vector, tùy thuộc vào
giới hạn dịch vụ; không hoàn toàn không tương thích với vector.

`GlobalStandard` việc xử lý không bị giới hạn trong khu vực của tài khoản. Nếu bạn có
các yêu cầu về lưu trú dữ liệu, hãy chọn một SKU theo vùng được hỗ trợ/cho vùng dữ liệu và cập nhật
cả bản triển khai lẫn các bước kiểm tra trước triển khai tương ứng trước khi sử dụng.

## 🚀 Triển khai nhanh

Xem lại `azuredeploy.json` và `azuredeploy.parameters.json` trước. Các lệnh
bên dưới **tạo tài nguyên Azure có phí**; không phải kiểm tra offline.

Từ thư mục gốc của kho lưu trữ:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

Tập lệnh sử dụng các đường dẫn tương đối so với thư mục của chính nó, kiểm tra đăng nhập/công cụ/và đối số,
từ chối các mô hình không được liệt kê là khả dụng rộng rãi trong khu vực tương ứng của/SKU, đồng thời kiểm tra
tổng dung lượng mô hình so với hạn mức khả dụng, tạo nhóm tài nguyên nếu
chưa tồn tại, xác thực quá trình triển khai, cấp phát tài nguyên và
hiển thị các đầu ra không chứa bí mật. Không `jq`, việc nạp dữ liệu, truy xuất bí mật hoặc
thiết lập ứng dụng sau triển khai là bắt buộc hay được thực hiện.

Sử dụng `--subscription "$SUBSCRIPTION_ID"` để chọn một gói đăng ký mà không thay đổi
các mặc định dùng chung của Azure CLI. Để kiểm tra mô hình ở chế độ chỉ đọc, hãy chạy
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
Chạy các bài kiểm thử hồi quy ngoại tuyến của nó bằng
`python3 -m unittest discover -s . -p "test_*.py"`.

Giá trị dòng lệnh mặc định của script ghi đè giá trị tương ứng trong
file tham số. Chỉnh sửa file tham số cho các thiết lập như vùng phụ/bên thứ ba;
sử dụng triển khai CLI trực tiếp nếu cần ghi đè tham số tùy ý:

```bash
az group create --name retail-learning-rg --location eastus2
az deployment group create \
  --resource-group retail-learning-rg \
  --name retail-learning \
  --template-file azuredeploy.json \
  --parameters azuredeploy.parameters.json \
  --parameters projectName=retail environmentName=dev \
    deploymentMode=minimal enableMultiRegion=false
```

Việc cấp phát có thể mất 15–45 phút hoặc lâu hơn, và có thể thất bại do hạn ngạch khu vực hoặc
các hạn chế vòng đời mô hình. Không thử lại một cách mù quáng: hãy đọc lỗi vận hành trước.

## Tùy chọn cấu hình

| Tham số | Mặc định trong mẫu | Ý nghĩa |
|---|---|---|
| `projectName` | Bắt buộc (`retail` trong tệp tham số) | 3–10 chữ cái viết thường/chữ số |
| `location` | Vị trí nhóm tài nguyên | Khu vực chính (`eastus2` trong tệp tham số) |
| `secondaryLocation` | `westus3` | Khu vực tài khoản mô hình mini |
| `tertiaryLocation` | `francecentral` | Khu vực tài khoản Embeddings |
| `graderLocation` | Khu vực chính | Khu vực tài khoản chấm điểm độc lập |
| `environmentName` | `dev` | `dev`, `staging`, hoặc `prod`; chỉ là tên, không phải công tắc tăng cường bảo mật |
| `deploymentMode` | `standard` | SKU/lựa chọn dung lượng |
| `enableMultiRegion` | `true` | Thêm tài khoản phụ và tài khoản Embeddings |
| `enableMonitoring` | `true` | Thêm Insights/thu thập nhật ký workspace và môi trường |
| `enableSecurity` | `true` | Chỉ tạo một vault trống có bật RBAC |

Tham số `openAiApiVersion` gây nhầm lẫn đã bị loại bỏ: phiên bản API dữ liệu không
kiểm soát phiên bản tài nguyên ARM hoặc phiên bản mô hình. Cặp tên/phiên bản mô hình
nằm trong `variables.modelDeployments`; kiểm tra chúng cùng SKU triển khai.

## Xác minh cấp phát

Sử dụng tên triển khai từ đầu ra của script hoặc `az deployment group list`.
Đối với triển khai trực tiếp ở trên:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Mong đợi: trạng thái triển khai `Succeeded`. Nếu thất bại, kiểm tra chi tiết lỗi vận hành.
Chỉ xuất danh sách tài nguyên không phải kiểm tra trạng thái cấp phát đáng tin cậy.

Kiểm tra đại diện **root**, không phải điểm cuối đại lý không tồn tại:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Mong đợi: trang hello-world HTTP 200, **không phải phản hồi chat**. Lỗi HTTP không
tính là xác minh thành công.

Để kiểm thử cả bốn lần triển khai mô hình bằng **chỉ dữ liệu đầu vào tổng hợp** (có tính phí),
hãy sử dụng trình kiểm tra smoke không cần mật khẩu. Danh tính đã đăng nhập của bạn cần có một vai trò suy luận
chẳng hạn như **Cognitive Services OpenAI User**, được cấp phạm vi cho các tài khoản mới hoặc
nhóm chuyên dụng của chúng. Chỉ riêng quyền trên mặt phẳng quản lý không cấp quyền suy luận
mô hình. Mẫu này không tự gán vai trò đó cho bạn.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

Chạy lệnh này từ thư mục mẫu này sau khi thực hiện một **triển khai đa vùng** . Bản
hướng dẫn bắt đầu nhanh cho một vùng cố ý bỏ qua kho dữ liệu kiểm kê và phần nhúng, vì vậy nó
không thể vượt qua bước kiểm tra bốn lần triển khai này. Hãy đặt `SUBSCRIPTION_ID` và `RG` ở chế độ riêng tư;
đừng đưa các giá trị của chúng hoặc đầu ra triển khai vào commit.

Dự kiến: cuộc trò chuyện đã hoàn tất/hàng tồn kho/trình chấm kiểm tra mức sử dụng token dương và
hai vector embedding hữu hạn, khác 0, có 1,536 chiều. Việc kiểm tra hàng tồn kho sử dụng
một sản phẩm giả định và xác minh SKU của sản phẩm đó. Bộ kiểm tra sử dụng token Entra
có thời hạn ngắn trong bộ nhớ, không bao giờ truy xuất khóa API, từ chối chuyển hướng và không
in ra endpoint, mã định danh tài nguyên, văn bản mô hình hoặc giá trị embedding.

Tập hợp yêu cầu Responses `store: false`; điều này không vô hiệu hóa các chính sách hiện hành của Azure về
ghi nhật ký dịch vụ hoặc giám sát hành vi lạm dụng. Azure nhận các yêu cầu kiểm thử tổng hợp
và `GlobalStandard` việc xử lý có thể diễn ra bên ngoài khu vực của tài khoản.
Token suy luận được tính vào giới hạn đầu ra; phản hồi chưa hoàn chỉnh là một
lần kiểm tra thất bại, không phải một bài kiểm thử chỉ xác nhận HTTP thành công. Đây là các bài kiểm thử nhanh khi triển khai,
không phải bằng chứng về một tác tử đã được triển khai, tích hợp kiểm kê, quy trình truy xuất
hoặc chuyển đổi dự phòng giữa các khu vực.

## 🔧 Sau triển khai: bước tiếp theo

Đây là **danh sách phát triển**, không phải bài tập hoàn chỉnh:

1. Triển khai đại lý khách hàng/kho được xác thực và hợp đồng router.
2. Triển khai frontend và xác thực cấu hình của nó.
3. Tạo và điền một chỉ mục tìm kiếm với chiều/cấu hình phù hợp mô hình embedding của bạn,
   và xử lý lỗi cũng như cập nhật tài liệu.
4. Tạo registry và cấu hình danh tính/ quyền rút ảnh.
5. Xây dựng và đẩy ảnh thực. Thay đổi cổng ingress Container App và các probe cho phù hợp với
   ảnh đó trước khi thử nghiệm; cổng 80 ở đây là của các phần giữ chỗ.
6. Cấu hình bí mật hoặc danh tính được quản lý và các vai trò vùng để dữ liệu. Không
   tham chiếu tên bí mật ảo: mẫu này không tạo bí mật ứng dụng.
7. Instrument ứng dụng, cấu hình cảnh báo, thử nghiệm thất bại/phục hồi, và đánh giá
   kết quả với dữ liệu thật đại diện và đánh giá con người.

Xem [kiến trúc tổng thể](../retail-scenario.md) để biết ranh giới thiết kế.

## Xử lý sự cố và ranh giới bảo mật

- **Mô hình không khả dụng:** cập nhật mô hình/phiên bản/SKU và khu vực cùng nhau. Tập lệnh
  sẽ dừng trước khi tạo tài nguyên nếu không thể xác nhận vòng đời, SKU hoặc hạn ngạch.
  Các `az deployment` lệnh trực tiếp bỏ qua bước kiểm tra trước của tập lệnh về mô hình.
- **Dung lượng Search theo khu vực:** `InsufficientResourcesAvailable` vẫn có thể xảy ra ngay cả
  sau khi xác thực ARM thành công. Kiểm tra thao tác triển khai không thành công; các bước kiểm tra
  hạn ngạch mô hình không dành trước dung lượng Search. Hãy dùng khu vực được hỗ trợ đã phê duyệt
  hoặc chỉ thử lại sau khi dung lượng thay đổi, đồng thời xóa các tài nguyên thử nghiệm còn sót lại.
- **Đã tắt tính năng giám sát:** đích đến nhật ký của môi trường là `none`, chứ không phải một cấu hình
  Log Analytics trống không hợp lệ.
- **Chỉ có chỗ dành sẵn:** `/chat`, đánh giá tác tử và nhập tệp không tồn tại.
- **Mạng/danh tính:** các điểm cuối công khai và xác thực cục bộ được bật.
  Chỉ bật RBAC của Key Vault không tạo ra các phân công vai trò hay danh tính.
- **Môi trường production:** hãy bổ sung xác thực, danh tính có phạm vi giới hạn, quản lý bí mật,
  mạng riêng khi phù hợp, thiết kế tính sẵn sàng và các bài kiểm tra vận hành.
  Chỉ riêng các tài khoản mô hình đa khu vực không cung cấp khả năng chuyển đổi dự phòng.

## Dọn dẹp

Không có dự án AZD ở đây; `azd down` không phải lệnh dọn dẹp.
Sau khi kiểm tra nhóm chỉ chứa tài nguyên học tập của bạn:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Mong đợi sau khi xóa hoàn tất: `false`. Tài nguyên Key Vault và Cognitive Services
bị xóa mềm có thể giữ tên; xoá vĩnh viễn cần quyền phù hợp.
Kiểm tra Cost Management cho các khoản phí sử dụng bị trì hoãn.

[Báo cáo vấn đề](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->