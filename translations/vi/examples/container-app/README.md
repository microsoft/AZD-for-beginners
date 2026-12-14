# Ví dụ Triển khai Ứng dụng Container với AZD

Thư mục này chứa hai mẫu học với mã nguồn, Dockerfiles,
hạ tầng Bicep và `azure.yaml`. Không cái nào được chuẩn bị cho sản xuất.

## Chọn một ví dụ

| Mẫu | Những gì đã triển khai | Yêu cầu trước |
|---|---|---|
| [Simple Flask API](../../../../examples/container-app/simple-flask-api) | API CRUD Python đơn giản, các mục trong bộ nhớ, probes trạng thái, scale HTTP | Kiến thức cơ bản về CLI và HTTP |
| [Two-service microservices](../../../../examples/container-app/microservices) | Gateway Node.js, dịch vụ sản phẩm Python chỉ đọc nội bộ, thu thập đo lường và scaling | Hoàn thành mẫu đơn dịch vụ trước |

Dự phòng 30–60 phút bao gồm cài đặt và kiểm tra. Thời gian cấp phát Azure thay đổi.

## Yêu cầu trước

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) cho các lệnh kiểm tra
- Docker với daemon đang chạy để xây dựng các ảnh container này
- Một đăng ký Azure có quyền tạo tài nguyên và đủ hạn mức khu vực
- Bash cho các ví dụ shell, hoặc các lệnh PowerShell tương đương

```bash
azd version
az version
docker info
azd auth login
az login
```

Hai công cụ có phiên đăng nhập riêng biệt. Hãy dùng azd ổn định hiện tại; bản phát hành hiện tại
được xác thực tại thời điểm đánh giá (2026-12-10) là 1.40.1. Các tuyên bố về phiên bản tối thiểu cũ hơn không phải là một
đảm bảo tương thích.

## Bắt đầu nhanh

Từ thư mục gốc của kho lưu trữ:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Mong đợi: HTTP 200 với `"status": "healthy"`. Làm theo README mẫu để tạo,
đọc, cập nhật và xóa một mục, cũng như kiểm tra nhật ký.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

Việc cung cấp ban đầu sử dụng ảnh hello-world công khai trên cổng 80. Các tệp
tham số Bicep cụ thể cho dịch vụ cho phép `azd deploy` thay thế nó bằng ảnh ứng dụng đã xây dựng
và cổng/probes ứng dụng chính xác (8000 cho Flask/sản phẩm, 8080 cho gateway).
Giữ các tệp này với các thiết lập `azure.yaml` `module` của chúng.

## Cấu hình: điều gì thay đổi điều gì

`azure.yaml` chọn thư mục nguồn, ngôn ngữ, máy chủ và các mô-đun triển khai.
CPU/bộ nhớ container, ingress, probes, số bản sao và quy tắc mở rộng được định nghĩa
trong **Bicep**, không phải các thuộc tính dịch vụ `resources`, `scale` hay `regions` tùy ý.

`azd env set SOME_VALUE ...` lưu trữ một giá trị cục bộ. Nó chỉ thay đổi một
tài nguyên đã triển khai khi một tham số, ánh xạ môi trường hoặc hook rõ ràng tiêu thụ giá trị đó.
Các ví dụ này không tiêu thụ `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE` hay các thiết lập canary tùy chỉnh từ các giá trị môi trường azd.
Chỉnh sửa Bicep liên quan và chạy `azd up` để cung cấp lại và triển khai.

Không đặt mã nguồn ứng dụng dưới `infra/`. `project` phải trỏ đến thư mục
chứa Dockerfile và bản kê khai phụ thuộc.

## Giám sát và chi phí

- `azd monitor --logs` mở chế độ xem cổng thông tin; đây không phải luồng nhật ký đầu cuối.
  Dùng `az containerapp logs show --follow` với tên tài nguyên thực tế.
- API đơn giản ghi nhật ký stdout được thu thập qua Container Apps/Log Analytics.
  Tài nguyên Application Insights được cấp phát không được tự động cấu hình đo lường.
- Cổng microservices sử dụng SDK Application Insights cho Node.js; dịch vụ
  Python sử dụng bản phân phối Microsoft OpenTelemetry được hỗ trợ cho các yêu cầu Flask,
  các phần phụ thuộc được hỗ trợ và nhật ký ứng dụng khi chuỗi kết nối được thiết lập.
- Việc giảm về 0 bản sao có thể giảm chi phí điện toán, nhưng quá trình nhập nhật ký và/lưu trữ
  vẫn có thể phát sinh chi phí. Cấu hình mặc định của microservices giữ cho các bản sao luôn chạy.
  Ước tính khu vực và mức sử dụng của bạn trong
  [Azure pricing calculator](https://azure.microsoft.com/pricing/calculator/).

## Mẫu nâng cao — các triển khai không bao gồm

Đây là các hướng thiết kế, không phải dự án cục bộ bổ sung hay đoạn mã sao chép để chạy nhanh:

- **Dữ liệu bền vững và xác thực:** thay thế bộ nhớ trong RAM và thêm
  xác thực/ủy quyền Microsoft Entra ID trước khi triển khai sản xuất.
- **Blue-green/canary:** sử dụng chế độ nhiều phiên bản Container Apps, nhãn phiên bản,
  trọng số lưu lượng, xác minh sức khỏe và quy trình phục hồi.
  Không có cấu hình `deploymentStrategy: canary` azd trong các ví dụ này.
  Xem [quản lý phiên bản](https://learn.microsoft.com/azure/container-apps/revisions).
- **Đa khu vực:** tạo môi trường và ứng dụng riêng biệt trong Bicep và thiết kế
  định tuyến toàn cầu và độ nhất quán dữ liệu. Danh sách dịch vụ `regions` không phải là cơ chế triển khai azd.

- **Worker hàng đợi:** thêm mã nguồn worker, phụ thuộc, nguồn hàng đợi, danh tính quản lý
  với vai trò mặt dữ liệu, và quy tắc mở rộng được xác thực. Không sao chép
  một đường `src/worker` trống rồi mong đợi có một dự án chạy được.
- **Dapr:** cung cấp các thành phần, cấu hình sidecar, cài đặt SDK tương ứng,
  và triển khai xử lý lỗi trạng thái/pub-sub.
- **Bí mật:** sử dụng danh tính được quản lý và gán vai trò khi có thể. Chỉ đơn giản tạo
  một Key Vault không cấp quyền truy cập hay tải bí mật cho ứng dụng.

## Phiên bản và kiểm tra hồi quy cục bộ

Các image sử dụng Node.js 26 LTS và Python 3.15. Microsoft OpenTelemetry 1.6.0
khai báo `Python >=3.10` không có giới hạn trên; các bộ phân loại PyPI hiện tại của nó
liệt kê các phiên bản đến 3.14, nhưng điều đó không đồng nghĩa với việc loại trừ rõ ràng 3.15.
Các dependency được ghim vào những bản phát hành ổn định đã được xác minh vào ngày 2026-12-10.

• **Các API Python**: Flask 3.1.3, Werkzeug 3.1.9 và Gunicorn 27.0.1.
• **Cổng kết nối**: Express 5.3.0, Axios 1.22.0 và Application Insights 3.17.1.
  `npm ci` sử dụng tệp khóa đã được lưu trong kho mã và kiểm tra tính toàn vẹn.
  Các bản ghi đè tương thích giữ lại trình xuất `1.0.0-beta.47` và API OpenTelemetry
  `1.9.1` cho đồ thị OpenTelemetry 2.x của SDK; trình xuất `beta.48` kéo theo một
  đồ thị 3.x không tương thích. Kiểm thử hồi quy với SDK thực sự được bật sẽ bảo vệ ranh giới này.
• **Telemetry Python**: `microsoft-opentelemetry` 1.6.0 thay thế
  `opencensus-ext-azure`. Bản phân phối ổn định của nó bao gồm các bản phát hành thử nghiệm upstream của
  các gói đo lường OpenTelemetry/trình xuất; đây là
  tập hợp phần phụ thuộc của gói được hỗ trợ, không có nghĩa là mọi gói phụ thuộc bắc cầu đều là GA.
• **Tải ảnh**: mỗi ứng dụng có danh tính được quản lý riêng do người dùng gán, với
  phạm vi giới hạn ở sổ đăng ký `AcrPull`; mật khẩu quản trị sổ đăng ký bị vô hiệu hóa. Tài khoản triển khai
  cần có quyền tạo các lượt gán vai trò cũng như tài nguyên.
  `LegacyRegistryPermissions` chọn rõ chế độ RBAC của ACR cho `AcrPull`;
  việc chuyển sang ABAC đòi hỏi các vai trò kho lưu trữ khác.

Trước tiên, hãy làm theo các lệnh source-test của từng mẫu. Sau đó, từ thư mục gốc của kho lưu trữ,
chạy các bài kiểm tra smoke HTTP dùng chung nhắm đến **chỉ các container cục bộ của bạn**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

Ánh xạ cổng sản phẩm 8000 sang cổng máy chủ 8001 để kiểm tra trực tiếp sản phẩm.
Các URL chưa được thiết lập sẽ bỏ qua mẫu đó. Chỉ dừng bộ chứa sản phẩm của bạn, sau đó kiểm tra xử lý lỗi
bằng `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
và cùng một lệnh unittest (để `PRODUCT_URL` trống). Khởi động lại bộ chứa sau đó.
Các bài kiểm thử bao gồm CRUD thực tế, sản phẩm chỉ đọc, chuyển tiếp qua gateway và các lỗi 503 đã được loại bỏ thông tin nhạy cảm.
Không cần thao tác hoặc thông tin xác thực Azure.

Tài liệu tham khảo chính thức: [Vòng đời Python](https://devguide.python.org/versions/),
[Các bản phát hành Node.js](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Hỗ trợ API và runtime của Microsoft OpenTelemetry 1.6.0](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[Lịch sử phát hành upstream](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
và [Khuyến nghị onboarding của Microsoft](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Các bản dựng Docker mặc định dùng PyPI công khai/npm. Nếu môi trường của bạn sử dụng một
bản sao ẩn danh đã được phê duyệt, hãy truyền `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` hoặc
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`. Không bao giờ đưa thông tin xác thực vào bản dựng
đối số, tệp khóa, `.env` tệp, hoặc mã nguồn đã commit. Tạo lại tệp khóa npm
bằng `npm install --package-lock-only --omit-lockfile-registry-resolved` để
nguồn cấp dữ liệu dành riêng cho môi trường/không ghi lại URL tài khoản; các mã băm toàn vẹn vẫn được giữ nguyên.

Các mẫu Bicep sử dụng API ổn định:
[Container Apps/môi trường 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
và [nhóm tài nguyên 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
Việc biên dịch cục bộ không chứng minh việc triển khai sẽ thành công; các gói kiểu Bicep cũ hơn có thể
cảnh báo rằng lược đồ Registry mới nhất không khả dụng.

### Ảnh chụp nhanh xác thực — 2026-12-10

Ảnh gateway được xây dựng thành công trên Docker engine ARM64 cục bộ
(Node.js 26.15.0). Cả hai ảnh Python đều được xây dựng lại và kiểm thử bằng
`--platform linux/amd64`, chạy Python 3.15.3. Tất cả ảnh đều chạy với UID 1000. Một kho mirror gói ẩn danh được phê duyệt
đã được sử dụng vì các lần bắt tay TLS với CDN gói công khai thất bại trong
môi trường kiểm thử; không có bước kiểm tra chứng chỉ nào bị vô hiệu hóa và không có phiên bản nào bị hạ cấp.
`azd` mặc định các bản dựng ảnh Container Apps dùng AMD64; việc kiểm thử ảnh cục bộ không phải là
phương án thay thế cho việc xác thực triển khai và tiếp nhận dữ liệu đo từ xa trên Azure.

• **Kiểm thử mã nguồn**: Flask 5/5, sản phẩm 6/6, gateway 8/8 đã đạt, bao gồm một
  thời gian chờ năm giây trên mỗi tuyến sản phẩm của gateway. Cả hai image Python đều vượt qua
  `python -m pip check`; gateway `npm ls --omit=dev` không báo cáo vấn đề nào.
• **Kiểm thử smoke HTTP**: cả ba bộ kiểm thử đều đạt với các container đã dựng trên
  các cổng loopback được gán động. Chỉ dừng container sản phẩm
  tạo ra các phản hồi 503 đã được làm sạch từ gateway; khởi động lại nó khôi phục phản hồi 200.
  Các lượt kiểm thử sau khi dừng/và khởi động lại cố ý bỏ qua hai bộ kiểm thử không liên quan.
  Ban đầu, các kiểm tra toàn ngăn xếp đó dùng Python 3.14; sau khi cập nhật lên 3.15.3,
  cả hai image Python đều vượt qua kiểm thử mã nguồn, kiểm tra phụ thuộc và các kiểm tra
  CRUD HTTP bằng Gunicorn/chỉ đọc thực tế một lần nữa trên AMD64.
• **Khởi động telemetry**: bộ xuất console của bản phân phối Microsoft đã cài đặt
  đã phát ra một span yêu cầu Flask thực tế khi ngoại tuyến. Việc xuất và tiếp nhận dữ liệu Azure
  không được kiểm tra. Các hồi quy telemetry được bật trong bước tiếp theo tái hiện lỗi thiếu
  span SERVER trước khi sửa thứ tự nhập framework. Node cũng cần một đồ thị phụ thuộc OpenTelemetry sạch,
  tương thích: các phiên bản API trộn lẫn trước đó của nó
  khiến provider không hoạt động dù đã vượt qua các kiểm thử chỉ dùng HTTP. Tệp khóa đã sửa
  được tạo mà không có các cảnh báo phân giải peer trước đó, và SDK thực tế
  giờ đây xuất các span yêu cầu được ghi lại cục bộ/cùng span phụ thuộc với cùng một trace ID.
• **Hạ tầng**: các lệnh chỉ chạy cục bộ này đã biên dịch cả hai mẫu chính
  và các mô-đun dịch vụ của chúng bằng Bicep 0.48.1:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

Trình biên dịch đưa ra cảnh báo `BCP081` cho Registry API 2026-11-01 (các kiểu chưa có trong
gói trình biên dịch cục bộ đó) và thông báo có phiên bản Bicep mới hơn; không có công cụ toàn cục nào được
cập nhật. `git diff --check -- examples/container-app` đã vượt qua. Kho lưu trữ này
có trình kiểm tra liên kết ngoại tuyến đã xác thực cả ba README được chỉnh sửa: 15 liên kết cục bộ, không có
lỗi (chạy trong một vùng chứa tạm thời vì máy chủ không có Markdown).
Không có thao tác nào với tài nguyên Azure,
triển khai đám mây, xuất bản hình ảnh hoặc xác minh dữ liệu đo từ xa trực tiếp
được thực hiện cho các mẫu này. Việc cấp phát/triển khai và truyền bá Azure RBAC
vẫn là các bước kiểm tra tích hợp riêng biệt.

## Dọn dẹp

Từ thư mục mẫu:

```bash
azd down
```

Xem lại các lời nhắc xóa và xác nhận nhóm tài nguyên dành riêng đã được gỡ bỏ.
Không sử dụng các ví dụ này làm cơ sở sản xuất mà không có thiết kế và kiểm thử bổ sung.

[Mục lục ví dụ](../README.md) · [Trang khóa học](../../README.md) ·
[Tài liệu Container Apps](https://learn.microsoft.com/azure/container-apps/) ·
[Báo cáo lỗi](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->