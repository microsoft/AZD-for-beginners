# Kiến trúc vi dịch vụ hai dịch vụ — Azure Container Apps

**Cấp độ:** Trung cấp · **Thời lượng:** 45–60 phút, bao gồm thiết lập

Mẫu học tập này triển khai một **Cổng API Node.js** và một dịch vụ **Python chỉ đọc
Dịch vụ sản phẩm**. Bao gồm mã nguồn, Dockerfile, Bicep và cấu hình azd.
Đây không phải là hệ thống được gia cố bảo mật để dùng trong môi trường production.

## Bạn sẽ học được

- Triển khai độc lập hai dịch vụ.
- Sử dụng FQDN nội bộ của backend qua HTTPS.
- Xác minh phản hồi thành công, không tìm thấy và dịch vụ không khả dụng.
- Tìm hiểu về telemetry và ranh giới mở rộng quy mô độc lập.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

Danh mục sản phẩm chứa năm sản phẩm cố định trong bộ nhớ. Không có **trình xử lý POST,
PUT hoặc DELETE**, cơ sở dữ liệu, Service Bus, dịch vụ đơn hàng/người dùng/dịch vụ thông báo,
mã C#, hoặc Go. Đó là các ý tưởng phát triển trong tương lai, không phải tính năng được bao gồm.
Cổng API không xác thực người dùng; ingress nội bộ không thay thế
cho việc phân quyền ở cấp ứng dụng.

## Điều kiện tiên quyết

Trước tiên, hãy hoàn thành [API Flask đơn](../../../../../examples/container-app/simple-flask-api) .
Cài đặt bản phát hành ổn định hiện tại của azd (bản phát hành đã được xác thực vào ngày 2026-12-10: 1.40.1), Azure CLI,
và Docker với daemon đang chạy. Bạn cần đăng ký Azure, quyền
tạo tài nguyên và gán vai trò, cùng hạn mức khu vực cho Container Apps.

```bash
azd version
az version
docker info
azd auth login
az login
```

Sử dụng cùng một đăng ký trong cả hai công cụ CLI. Các lệnh bên dưới dùng Bash.

## Triển khai và xác minh

Từ thư mục gốc của kho lưu trữ:

```bash
cd examples/container-app/microservices
azd env new microservices-demo
azd up
GATEWAY_URL=$(azd env get-value API_GATEWAY_URL)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
GATEWAY_NAME=$(azd env get-value API_GATEWAY_NAME)
PRODUCT_NAME=$(azd env get-value PRODUCT_SERVICE_NAME)

curl --fail-with-body "${GATEWAY_URL}/health"
curl --fail-with-body "${GATEWAY_URL}/api/products"
curl --fail-with-body "${GATEWAY_URL}/api/products/1"
curl -i "${GATEWAY_URL}/api/products/999"
```

**Thành công:** health trả về 200; danh sách trả về 200 với **năm** sản phẩm; sản phẩm 1 là Laptop
có giá 999.99 và tồn kho 50; sản phẩm không xác định trả về 404.
Phản hồi có kèm mô tả; dấu thời gian có thể khác nhau.

Lần cấp phát ban đầu sử dụng các image hello-world công khai trên cổng 80 để không
thử kéo image không tồn tại từ registry trống. Các mô-đun Bicep dành riêng cho dịch vụ
và tệp tham số thay thế chúng bằng image đã build và cổng ứng dụng/cùng các probe trong
`azd deploy`. Tham số chính giữ nguyên tên image đã công bố để dùng trong lần cấp phát sau.

Để tích hợp, các đầu vào chính vẫn là `environmentName`, `location`,
`apiGatewayImage`, và `productServiceImage`. Các giá trị image được liên kết với
`SERVICE_API_GATEWAY_IMAGE_NAME` và `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
Các tham số dịch vụ sử dụng `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, và `PRODUCT_SERVICE_HOST` đầu ra. Endpoint của registry
là `AZURE_CONTAINER_REGISTRY_ENDPOINT`; endpoint xác minh công khai là
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` là URL HTTPS nội bộ.
Không có thông tin xác thực hay tham số cấp phát mới do người dùng cung cấp.

## Dịch vụ và mạng

| Dịch vụ | Endpoint được mở | Tài nguyên mặc định |
|---|---|---|
| Gateway | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 bản sao |
| Product | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, 1 GiB, 1–10 bản sao |

Ingress của Product có `external: false` và `allowInsecure: false`. Bicep đưa
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` vào gateway. HTTP sẽ
chuyển hướng; HTTPS phù hợp với ingress đã cấu hình. Tên DNS ngắn phải khớp với
**tên Container App thực tế**, chứ không phải khóa dịch vụ logic `product-service`.
Không thử gọi trực tiếp URL nội bộ từ máy tính xách tay của bạn.

Gateway đặt thời gian chờ năm giây cho các lệnh gọi đến product. ID sản phẩm không có
được chuyển tiếp dưới dạng 404; lỗi truyền tải/các lỗi backend khác trả về 503. Gateway
`/health` chỉ kiểm tra gateway, không kiểm tra tình trạng khả dụng của backend.
Phản hồi không tiết lộ địa chỉ backend hay chi tiết ngoại lệ. JSON sai định dạng
trả về 400, phần nội dung JSON quá lớn trả về 413 và route không xác định trả về JSON 404.

## Tệp và cấu hình

```text
azure.yaml
infra/main.bicep
infra/main.parameters.json
infra/abbreviations.json
infra/core/container-apps-environment.bicep
infra/core/monitor.bicep
infra/app/api-gateway.bicep
infra/app/api-gateway.parameters.json
infra/app/product-service.bicep
infra/app/product-service.parameters.json
src/api-gateway/{app.js,app.test.js,telemetry.test.js,package.json,package-lock.json,Dockerfile}
src/product-service/{main.py,requirements.txt,Dockerfile}
```

Tính năng mở rộng quy mô, CPU/bộ nhớ, cổng và probe được thiết lập trong `infra/app/*.bicep`. Thay đổi các
tệp đó rồi chạy `azd up` để áp dụng hạ tầng và triển khai lại. Mẫu này không có tham số
`GATEWAY_MAX_REPLICAS` biến môi trường.

Đối với thay đổi chỉ liên quan đến mã nguồn:

```bash
azd deploy product-service
azd deploy api-gateway
```

Image Node sử dụng Node 26 LTS; image Python sử dụng Python 3.15, đáp ứng
yêu cầu của Microsoft OpenTelemetry 1.6.0. Cả hai đều `Python >=3.10` chạy bằng người dùng không phải root và liên kết với
`0.0.0.0`. Các probe/ingress sử dụng cổng 8080 (cho gateway) và cổng 8000 (cho product)tương ứng.
Việc kéo image riêng tư sử dụng các danh tính được quản lý tách biệt, giới hạn theo registry, `AcrPull`,
không dùng mật khẩu quản trị registry. Tài khoản quản trị registry bị vô hiệu hóa.

Để chạy kiểm thử hồi quy mã nguồn, hãy dùng Python 3.15 và Node.js 26.12.1 hoặc phiên bản 26.x mới hơn trên máy cục bộ:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

Kết quả mong đợi: sáu kiểm thử product và tám kết quả kiểm thử Node đều đạt. Các kiểm thử gateway
kiểm tra một backend kiểm thử cục bộ, bao gồm hết thời gian chờ, ngắt kết nối, backend trả 500,
404, ID không hợp lệ, JSON sai định dạng và đầu vào quá lớn. Không cần thông tin xác thực Azure.
Các kiểm thử hồi quy bật telemetry cũng kiểm tra SDK thực trong các tiến trình mới,
thu thập span cục bộ thay vì gửi chúng đến Azure.
Xem [hướng dẫn kiểm thử phiên bản và HTTP](../README.md#versions-and-local-regression-checks)
để biết chính xác các bản phát hành ổn định, nguồn chính thức và các đối số build tùy chọn cho package mirror.

## Phát triển cục bộ với Docker

Chạy từ thư mục ví dụ này. Sử dụng mạng do người dùng xác định, **không `localhost`
kết nối từ container này sang container kia**:

```bash
docker network create azd-microservices-demo
docker build -t local-product ./src/product-service
docker build -t local-gateway ./src/api-gateway
docker run -d --name azd-product --network azd-microservices-demo \
  -p 127.0.0.1:8001:8000 local-product
docker run -d --name azd-gateway --network azd-microservices-demo \
  -p 127.0.0.1:8080:8080 -e PRODUCT_SERVICE_URL=http://azd-product:8000 local-gateway
curl --fail-with-body http://localhost:8080/api/products
```

Kết quả mong đợi: năm sản phẩm. HTTP chỉ được sử dụng cho mạng Docker cục bộ này.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## Giám sát

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` mở chế độ xem trên portal; không truyền trực tiếp log ra terminal.
SDK Node phải khởi động **trước khi tải Express và Axios**. Application
Insights 3.17.1 hỗ trợ runtime Node.js 26.15.0 đã được kiểm thử (dải phiên bản engine Node 26 của nó
là `^26.12.1`). Các ghi đè npm cố ý giữ exporter ở phiên bản
`1.0.0-beta.47`, tương thích với phần phụ thuộc của Azure Monitor 1.21.0, và OpenTelemetry API
ở phiên bản `1.9.1`, nằm trong dải peer 2.x của SDK. Exporter `beta.48` đưa vào các phần phụ thuộc SDK 3.x
; cho phép cả hai thế hệ API trong đồ thị phần phụ thuộc này gây ra lỗi đăng ký
và một tracer provider không hoạt động. Giữ các ràng buộc tương thích này cho đến khi
bản cập nhật SDK vượt qua kiểm thử hồi quy bật telemetry.
Ghi đè HTTP instrumentation ghim phiên bản `@opentelemetry/instrumentation-http` thành
`0.222.0` để khắc phục [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
Bản phát hành này loại bỏ các tham số truy vấn nhạy cảm đã biết, chẳng hạn như thông tin xác thực
URL có chữ ký, khỏi span của các yêu cầu gửi đến. Kiểm thử hồi quy telemetry xác minh
việc loại bỏ này đồng thời giữ lại các tham số truy vấn không nhạy cảm.

SDK Node thu thập các yêu cầu gateway/và dependency. Python sử dụng
`microsoft-opentelemetry` bản distro được hỗ trợ, không dùng OpenCensus đã ngừng hỗ trợ. Trước khi tạo Flask,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
cấu hình tự động instrumentation cho yêu cầu Flask, instrumentation dependency được hỗ trợ
và log ứng dụng. Hãy import `Flask` **sau** lệnh gọi đó: instrumentor
thay thế `flask.Flask`, vì vậy một lệnh gọi `from flask import Flask`
trước đó sẽ giữ lại lớp chưa được instrument, ngay cả khi logging và HTTP dependency hoạt động.
Distro đọc
`APPLICATIONINSIGHTS_CONNECTION_STRING` từ môi trường, được Bicep đưa vào dưới dạng secret của
Container Apps. Nếu không có giá trị này thì exporter telemetry sẽ không khởi chạy,
do đó kiểm thử cục bộ hoạt động ngoại tuyến. Instrumentation của Node và Python cần
truyền tiếp trace context tiêu chuẩn; vẫn cần xác minh việc Azure tiếp nhận dữ liệu và tương quan liên dịch vụ
sau khi triển khai.

Các span HTTP SERVER gửi đến sẽ điền dữ liệu vào `requests`; span HTTP CLIENT gửi đi
sẽ điền dữ liệu vào `dependencies`. Thông điệp Python `logger.info` được ghi vào `traces`,
chứ không phải `requests`, ngay cả khi nội dung của chúng ghi “Request”. Thông điệp gateway `console.log`
vẫn là log stdout; console telemetry chưa được bật. Lấy mẫu và
độ trễ tiếp nhận có nghĩa là số hàng trong các bảng này không nhất thiết bằng nhau.
Runtime chưa được thiết lập `OTEL_SERVICE_NAME` sẽ tạo ra vai trò dự phòng như
`unknown_service:python3.15`; điều này tự nó không có nghĩa là tính năng tracing yêu cầu bị hỏng.
Biến runtime đó hiện chưa được Bicep đưa vào hoặc ánh xạ từ azd env.

Trong Application Insights Logs, hãy tạo các yêu cầu rồi kiểm tra:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Đối với thông điệp ứng dụng Python:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

Chờ thời gian tiếp nhận và tính đến việc lấy mẫu; không kỳ vọng số lượng yêu cầu chính xác hay
độ trễ được đảm bảo. Không cấu hình cảnh báo hoặc bảng điều khiển tùy chỉnh.

## Bài tập thực hành

### Bài tập 1: Sửa đổi danh mục

**Điểm bắt đầu:** `src/product-service/main.py`.
**Mục tiêu:** xác minh việc triển khai dịch vụ độc lập.
Thay đổi tồn kho của Laptop từ 50 thành 49 trong danh sách cố định `products` , chạy
`azd deploy product-service`, rồi gửi yêu cầu `${GATEWAY_URL}/api/products/1`.

**Tiêu chí thành công / giải pháp:** HTTP 200 với `"stock":49`. Khôi phục về 50 rồi triển khai lại.
**Vấn đề thường gặp:** chỉnh sửa gateway thay vì dịch vụ sở hữu danh mục.
Thao tác này thay đổi dữ liệu nguồn, không phải cơ sở dữ liệu tồn kho lâu dài.

### Bài tập 2: Xác minh cấu hình bản sao

**Điểm bắt đầu:** `infra/app/product-service.bicep`.
**Mục tiêu:** quan sát thay đổi hạ tầng mà không phỏng đoán về tự động mở rộng quy mô.
Thay đổi `minReplicas: 1` thành `minReplicas: 2`, chạy `azd up`, rồi:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**Tiêu chí thành công:** giá trị tối thiểu được cấu hình là 2 và giá trị tối đa vẫn là 10.
Khôi phục giá trị tối thiểu về 1 rồi chạy `azd up`.
**Vấn đề thường gặp:** `azd deploy` chỉ riêng lệnh này không áp dụng thay đổi cho hạ tầng dùng chung không liên quan.
Không đặt `maxReplicas` thành 0 để mô phỏng lỗi.
Thao tác này xác minh cấu hình, không phải kiểm thử tải hay số lượng bản sao tức thời được đảm bảo.

### Bài tập 3: Kiểm tra cách xử lý dịch vụ không khả dụng tại máy cục bộ

**Điểm bắt đầu:** cả hai container Docker cục bộ ở trên đều đang chạy.
**Mục tiêu:** phân biệt lỗi backend với trường hợp không tìm thấy sản phẩm.
Chỉ dừng container product:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**Tiêu chí thành công:** khi đang dừng, gateway trả về 503 với
`"error":"Product service unavailable"`; sau khi khởi động lại, danh sách trả về 200.
Nếu cần, hãy thử lại sau một khoảng chờ ngắn để dịch vụ khởi động.
**Vấn đề thường gặp:** dừng gateway sẽ kiểm tra một loại lỗi khác (không có phản hồi HTTP).

## Chi phí và những điểm còn thiếu để dùng trong production

Số bản sao tối thiểu mặc định khiến tài nguyên tính toán luôn hoạt động. Registry và giám sát cũng phát sinh
chi phí. Không có tổng chi phí cố định theo tháng đã được xác thực là $50/$50/tháng: hãy ước tính chi phí CPU theo khu vực/và bộ nhớ,
giờ chạy bản sao, yêu cầu, registry và thời gian lưu giữ log bằng
[công cụ tính giá Azure](https://azure.microsoft.com/pricing/calculator/).
. Hãy xóa tài nguyên học tập ngay khi có thể.

Công việc cần làm cho production bao gồm xác thực/và phân quyền, danh tính được quản lý với phạm vi giới hạn,
dữ liệu lâu dài, xác thực đầu vào/và phản hồi, xác minh khả năng quan sát,
kiểm thử/tải và lỗi, CI/và CD, cảnh báo cùng quy trình khôi phục. Việc thêm dịch vụ đơn hàng,
hàng đợi hoặc cơ sở dữ liệu là một tác vụ triển khai riêng, không phải bài tập đã hoàn thành
hay tính năng hiện có ở đây.

## Khắc phục sự cố và dọn dẹp

- **Không tìm thấy image trong lần cấp phát đầu tiên:** quá trình khởi tạo cần sử dụng image công khai;
  hãy xác minh giá trị mặc định của tham số image chính và ánh xạ mô-đun triển khai.
- **503 từ product:** kiểm tra log product, revision image và URL HTTPS nội bộ được đưa vào.
- **404 với đường dẫn bất ngờ:** API product chỉ đọc; hãy xác minh route, không phải một trình xử lý CRUD không tồn tại.
- **Không có telemetry:** kiểm tra connection string runtime mà không để lộ chúng và
  chờ dữ liệu được tiếp nhận. Xác nhận biến môi trường connection string
  có mặt trước khi khởi động; các lần chạy cục bộ cố ý tắt telemetry.
  Giữ cho SDK khởi động trước khi import framework và cài đặt lockfile đã commit
  bằng `npm ci`; các thế hệ OpenTelemetry API không đồng nhất có thể âm thầm vô hiệu hóa
  Node provider. Chỉ log trace không chứng minh instrumentation yêu cầu Flask đang hoạt động.

Từ thư mục mẫu này:

```bash
azd down
```

Xem kỹ các lời nhắc xác nhận xóa và kiểm tra rằng resource group chuyên dụng đã được xóa.

[Trước: API Flask](../../../../../examples/container-app/simple-flask-api) · [Tiếp theo: Ứng dụng cơ sở dữ liệu](../../../../../examples/database-app) ·
[Phát triển AI](../../../docs/chapter-02-ai-development/README.md) ·
[Trang chủ khóa học](../../../README.md) · [Báo cáo sự cố](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->