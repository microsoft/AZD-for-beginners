# Flask và Azure SQL trên App Service

**Cấp độ:** Trung cấp · **Thời gian:** 30–60 phút sau khi hoàn thành các điều kiện tiên quyết

Triển khai API Flask chỉ đọc bằng Azure Developer CLI (`azd`). Mẫu này sử dụng
mã thông báo Microsoft Entra thay vì mật khẩu SQL. Danh tính được quản lý là một danh tính Azure
được gán cho ứng dụng; Azure cung cấp thông tin xác thực của danh tính đó.

Cùng một **Dockerfile chạy cục bộ và trên Linux App Service**. Khác với một bản mã nguồn/ZIP
triển khai, cách này cài đặt trình điều khiển hệ thống Microsoft SQL ODBC thực tế cũng như
các gói Python. Không cần mật khẩu, khóa API hoặc thông tin đăng nhập quản trị viên registry
nào.

## Những gì bạn sẽ học

Bạn sẽ cấp phát cơ sở hạ tầng, khởi tạo cơ sở dữ liệu với tư cách là quản trị viên triển khai
rồi chạy API dưới một danh tính riêng chỉ có quyền đọc.

Bạn cũng sẽ phân biệt một sản phẩm không tồn tại (404) với sự cố cơ sở dữ liệu (503 trên
điểm cuối kiểm tra trạng thái sẵn sàng), và chạy thử nghiệm cục bộ mà không cần đăng ký Azure.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Tài nguyên: nhóm tài nguyên chuyên dụng, gói App Service Linux B1, Web App dạng container,
Azure Container Registry cấp Basic, danh tính được quản lý do người dùng chỉ định, SQL
server chỉ xác thực bằng Entra, cơ sở dữ liệu SQL Basic 2 GB, Application Insights và Log Analytics.

## Yêu cầu tiên quyết

Để triển khai, hãy cài đặt các công cụ bên dưới. Docker phải chạy các container Linux.
Python trên máy chủ chỉ chạy các hook triển khai dùng thư viện chuẩn; nó không cần
Flask, pyodbc hoặc trình điều khiển ODBC được cài đặt cục bộ.

Sử dụng **cùng một tài khoản Azure, tenant và subscription** cho `az` và `azd`.
Mẫu mặc định giả định rằng người dùng triển khai là con người, không phải service principal của CI.

• **Azure Developer CLI:** Ổn định `azd` **1.40.1 trở lên**, có hỗ trợ triển khai vùng chứa App Service.
• **Azure CLI:** Đăng nhập bằng danh tính có thể trở thành quản trị viên SQL Entra.
• **Docker:** Xây dựng và chạy Linux `amd64` các vùng chứa, bao gồm cả trên máy phát triển ARM.
• **Python:** Python 3.10+ trên máy chủ để chạy các hook; image ứng dụng sử dụng **3.15.3**, bản phát hành ổn định mới nhất đã được xác minh vào ngày 2026-12-10.
• **PowerShell 7:** Bắt buộc đối với các hook azd trên Windows. Các hook POSIX sử dụng `sh` và `python3`.
• **Quyền Azure:** Tạo tài nguyên cùng với `Microsoft.Authorization/roleAssignments/write`, ví dụ như Contributor và Role Based Access Control Administrator trong phạm vi triển khai. Quá trình cấp phát gán AcrPull trong phạm vi ACR cho ứng dụng và AcrPush cho người triển khai.
• **Mạng:** Hãy biết địa chỉ IPv4 công khai dùng để kết nối ra ngoài của máy bạn. VPN hoặc proxy của công ty có thể làm thay đổi địa chỉ mà SQL nhìn thấy.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Các phần phụ thuộc Python được ghim vào các bản phát hành ổn định đã kiểm tra vào ngày 2026-12-10:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 và
microsoft-opentelemetry 1.6.0. Hình ảnh sử dụng Debian 13 (Trixie), được hỗ trợ bởi
Microsoft ODBC Driver 18 và cài đặt phiên bản hiện tại `msodbcsql18` gói từ
kho Debian 13 của Microsoft. Quá trình xây dựng chấp nhận EULA của trình điều khiển đó.
Quá trình xây dựng Docker mặc định sử dụng chỉ mục PyPI công khai; `PYTHON_PACKAGE_INDEX` là một
đối số xây dựng không bắt buộc dành cho kho gói HTTPS đáng tin cậy của tổ chức.
Không bao giờ đặt thông tin xác thực của kho phản chiếu trong các đối số xây dựng.

## Triển khai và khởi tạo

Các lệnh sau sử dụng PowerShell từ thư mục gốc của kho lưu trữ. Hãy cung cấp
địa chỉ IPv4 công khai của riêng bạn một cách riêng tư; đừng dán thông tin tài khoản hoặc mã thông báo vào
Git, issue hoặc nhật ký. `azd` lưu trữ các giá trị môi trường trong thư mục bị bỏ qua có tên `.azure`
thư mục.

Việc cấp phát thay đổi các tài nguyên Azure và tạo các phân công vai trò đã được ghi lại.
Hãy xem xét mẫu và các tác động về chi phí trước khi chạy mẫu.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Chọn một khu vực được hỗ trợ khi được nhắc. `AZURE_PRINCIPAL_ID`, do azd cung cấp,
trở thành quản trị viên Entra của SQL. Xác thực bằng mật khẩu SQL bị vô hiệu hóa.
Quá trình cấp phát để lại một tham chiếu hình ảnh container đang chờ xử lý; trang web chỉ bắt đầu phân phối
ứng dụng sau khi `azd deploy` xây dựng, đẩy lên và chọn hình ảnh của ứng dụng.

Một `postprovision` hook:

1. Tạo bản sao cục bộ của ảnh ứng dụng với thẻ duy nhất.
2. Lấy mã thông báo truy cập có phạm vi SQL từ phiên Azure CLI của bạn, bằng cách sử dụng
   gói đăng ký đã được cấp.
3. Truyền mã thông báo đó vào một bộ chứa chạy trong thời gian ngắn qua **stdin**, chứ không phải đối số lệnh,
   tệp môi trường, lớp ảnh hoặc đầu ra triển khai.
4. Tạo `dbo.products` và nạp năm hàng dữ liệu chỉ khi bảng trống.
5. Tạo người dùng cơ sở dữ liệu được giới hạn cho danh tính được quản lý của ứng dụng và cấp quyền
   **SELECT trên `dbo.products` duy nhất**. Việc tạo tường minh dựa trên SID giúp tránh yêu cầu
   quyền đọc thư mục đối với danh tính của máy chủ SQL. Với `TYPE = E`
   các danh tính được quản lý, SID này mã hóa **client ID**, chứ không phải
   object/principal ID của danh tính đó. Hook đọc `WEB_IDENTITY_CLIENT_ID`; ứng dụng chọn
   cùng danh tính đó thông qua `AZURE_CLIENT_ID`. Principal ID vẫn phù hợp cho
   việc gán vai trò Azure, nhưng không được dùng cho SID SQL này.
6. Thực hiện commit nguyên tử hoặc rollback khi thất bại, sau đó xóa bộ chứa và
   ảnh có thẻ duy nhất. Khóa ứng dụng mang tính giao dịch tuần tự hóa các lần chạy bootstrap.
   Quyền sở hữu giao dịch vẫn thuộc về ODBC (`autocommit=False` và
   `commit()`/`rollback()`); không có câu lệnh SQL tường minh nào `BEGIN TRANSACTION` được bổ sung thêm.
   Chỉ ghi nhật ký thành công sau khi hoàn tất commit và đóng kết nối.

Ứng dụng không bao giờ khởi tạo lược đồ hoặc nạp dữ liệu khi khởi động và không có quyền DDL/ghi
quyền. Gunicorn chỉ phục vụ các yêu cầu. Bootstrap thử lại trong thời gian ngắn để kiểm tra mức độ sẵn sàng của SQL
Nếu thất bại, hãy kiểm tra danh tính CLI, quản trị viên SQL Entra và
địa chỉ tường lửa, rồi thử lại:

```powershell
azd hooks run postprovision
azd deploy
```

Xóa/thay thế danh tính ứng dụng không âm thầm ánh xạ lại một người dùng đã tồn tại trong
SQL: quá trình khởi tạo thất bại để quản trị viên có thể xem xét người dùng đó trước.
Việc nâng cấp từ phiên bản cũ hơn dựa trên mật khẩu của mẫu này nên sử dụng một
**môi trường azd mới**; việc chuyển đổi cơ chế xác thực và người dùng của máy chủ hiện có
là một quy trình di trú quản trị riêng biệt.

## Xác minh API đã được triển khai

Sau khi triển khai, hãy gọi các endpoint bên dưới. API không có giao diện trình duyệt hoặc các tuyến
ghi. Một bảng trống là hợp lệ; trên cơ sở dữ liệu chưa từng được thao tác, bạn sẽ thấy năm
sản phẩm.

`/health` kiểm tra xem ứng dụng có thể truy vấn **bảng products thực tế**, chứ không chỉ
mở kết nối. Do đó, nó phát hiện schema bị thiếu và thiếu quyền SELECT
cũng như các lỗi kết nối.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Dự kiến: trang chủ 200; kiểm tra tình trạng 200 với `status: healthy`; năm sản phẩm; Laptop có giá
1299.99; ID không tồn tại 404. Lỗi cơ sở dữ liệu trả về trạng thái kiểm tra tình trạng 503 và truy vấn 500,
với các lỗi chung không tiết lộ thông tin tài khoản kết nối/.

## Xác thực cục bộ không cần Azure

Các lệnh này xây dựng môi trường chạy thực tế và chạy các bài kiểm thử đơn vị của thư viện chuẩn.
Các bài kiểm thử giả lập kết nối SQL và thông tin xác thực, **chứ không phải** định tuyến Flask hoặc phản hồi
tuần tự hóa. Không có đăng nhập Azure, dịch vụ SQL, bí mật hoặc đích telemetry nào
là cần thiết.

Fixture HTTP bên dưới rõ ràng là **SQL giả lập**: : nó xác minh Gunicorn và
hợp đồng HTTP, chứ không phải xác thực Azure SQL hay cú pháp SQL. Các tệp kiểm thử bị loại trừ
khỏi image ứng dụng.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

Để kiểm tra nhanh HTTP cục bộ đang hoạt động, hãy chọn tên container duy nhất và cổng chưa được sử dụng:

```powershell
$Name = "database-app-mock-$([guid]::NewGuid().ToString('N').Substring(0,12))"
docker run -d --platform linux/amd64 --name $Name -p 127.0.0.1:18080:8000 `
  --mount "type=bind,source=$Sample\tests,target=/tests,readonly" `
  database-app:local gunicorn --bind 0.0.0.0:8000 --pythonpath /app `
  --chdir /tests mock_wsgi:application
try {
    curl.exe --fail-with-body http://127.0.0.1:18080/health
    curl.exe --fail-with-body http://127.0.0.1:18080/products
} finally {
    docker rm -f $Name
}
```

Hãy đợi một chút để Gunicorn khởi động trước khi gửi yêu cầu. Để kiểm tra lỗi,
chạy image như bình thường **không có thiết lập SQL**: `/` vẫn là 200 và `/health`
trả về 503. Cố ý không có công tắc lúc chạy nào bật cơ sở dữ liệu giả.

Biên dịch hạ tầng mà không cần cấp phát:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Phát triển cục bộ với SQL thực

Sử dụng Python 3.15 và Microsoft ODBC Driver 18 đã cài đặt để phát triển native.
Ứng dụng sử dụng danh tính Azure CLI của bạn khi `AZURE_CLIENT_ID` chưa được thiết lập. Azure đặt
biến đó thành danh tính được chỉ định trong container đã triển khai.

Đăng nhập với tư cách quản trị viên SQL Entra đã được cấp sẵn, hoặc nhờ quản trị viên
tạo một người dùng dành riêng cho nhà phát triển với các quyền cơ sở dữ liệu phù hợp. Đảm bảo
quy tắc tường lửa dành cho nhà phát triển khớp với địa chỉ IP gửi đi hiện tại của bạn.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` là một tham chiếu, **không được tự động tải**. Ứng dụng tạo một
chuỗi kết nối được mã hóa từ tên máy chủ riêng biệt/cài đặt cơ sở dữ liệu và cung cấp
một mã thông báo truy cập Entra mới cho mỗi kết nối. Tính năng gộp kết nối ODBC bị tắt để
các kết nối đã đóng được xác thực bằng mã thông báo không bị sử dụng lại ngoài dự kiến.

## Giám sát và khắc phục sự cố

Ứng dụng sử dụng **Microsoft OpenTelemetry Distro**, hiện được khuyến nghị bởi
Microsoft Learn cho việc đo lường Python mới và di chuyển từ OpenCensus.
Nó khởi tạo trước Flask và chỉ chọn `database_app` logger.
Cài đặt Application Insights được cung cấp thông qua hạ tầng, không được lưu vào kho mã
chuỗi kết nối hoặc đầu ra triển khai được in ra.

Tính năng telemetry tự động cho các yêu cầu Flask và nhật ký ứng dụng được đặt tên sẽ được bật khi
`APPLICATIONINSIGHTS_CONNECTION_STRING` có mặt. Việc này **không** cấu hình
việc kiểm toán SQL, các span phụ thuộc SQL, cảnh báo hoặc mạng riêng. Các bài kiểm thử cục bộ
không bật telemetry. Không khởi tạo cả Microsoft và Azure Monitor
distros trong cùng một tiến trình hoặc bật tính năng tự động đo lường trùng lặp của App Service.

Sau khi gửi yêu cầu, hãy kiểm tra Logs trong Application Insights và lưu ý độ trễ khi nhập dữ liệu:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Triển khai image thất bại:** Kiểm tra phiên bản azd, Docker, đầu ra endpoint ACR và quá trình áp dụng vai trò registry. Thử lại `azd deploy` sau khi các thay đổi được áp dụng; không bật mật khẩu quản trị registry.
• **Lỗi ODBC:** Image cài đặt Driver 18 và `libgssapi-krb5-2`. Môi trường phát triển gốc cần cùng trình điều khiển được hỗ trợ; chỉ cài đặt pyodbc là chưa đủ.
• **Khởi tạo thất bại:** Xác nhận danh tính CLI và subscription khớp với azd, kiểm tra `SQL_CLIENT_IP`, rồi chạy lại hook. Hook cố ý không hiển thị thông tin xác thực thô/ngoại lệ của driver.
  Các lỗi chỉ báo cáo SQLSTATE và mã lỗi SQL dạng số, không bao giờ hiển thị thông báo của
  driver. SQLSTATE `42000` với mã SQL `40615` cho biết có sự từ chối bởi tường lửa SQL.
  Dịch vụ echo-IP HTTPS được truy cập qua proxy có thể báo cáo một địa chỉ IP công khai khác
  với địa chỉ gửi đi được sử dụng bởi kết nối/TDS của SQL. Xác minh thực tế
  địa chỉ IP thoát của máy khách SQL một cách riêng tư và chỉ cho phép đúng địa chỉ IPv4 đó;
  không bao giờ mở rộng tường lửa để cho phép tất cả địa chỉ máy khách nhằm khắc phục sự cố.
• **Trạng thái sức khỏe 503:** Kiểm tra lược đồ, SID của người dùng được chứa, quyền SELECT và tường lửa SQL. Không bao giờ tắt xác minh TLS để bỏ qua lỗi kết nối.
  Nhật ký thời gian chạy chỉ chứa SQLSTATE và mã SQL dạng số. Khi gặp lỗi đăng nhập,
  hãy xác minh SID SQL mã hóa **client ID**.
  Quy trình khởi tạo cố ý từ chối người dùng hiện có có SID khác; quản trị viên
  phải xem xét và tạo lại người dùng mẫu đó thay vì âm thầm
  ánh xạ lại người dùng.
• **Thay đổi lược đồ:** Cập nhật các bản di trú khởi tạo/quản trị và chạy lại hook. `azd deploy` riêng lẻ không thể thay đổi lược đồ.

## Bài tập, chi phí và dọn dẹp

Thử một ID sản phẩm không tồn tại, sau đó đặt giá của một sản phẩm thành 0 thông qua SQL Query
Editor với tư cách quản trị viên. `/products/1` sẽ trả về `0.0`, chứ không phải `null`.
Sau đó, khôi phục giá ban đầu. Không thực hành trên dữ liệu production.

App Service B1, SQL Basic và ACR Basic phát sinh phí liên tục; Log Analytics
việc nhập dữ liệu và lưu trữ có thể làm tăng chi phí. Dừng ứng dụng web không dừng các khoản phí của gói App Service
Tham khảo [công cụ tính giá](https://azure.microsoft.com/pricing/calculator/).

**Mẹo nhanh cho người hướng dẫn:** Mạng công khai SQL đã được bật. `AllowAzureServices`
cho phép lưu lượng truy cập khởi phát từ Azure từ các gói đăng ký của khách hàng khác cũng như
ứng dụng này, vẫn phải tuân theo quy trình ủy quyền của Entra. `DeveloperBootstrap` cho phép địa chỉ IP của bạn
một địa chỉ IP được cung cấp và được duy trì để khi chạy lại quy trình bootstrap/việc phát triển cục bộ vẫn hoạt động.
Hãy xóa quy tắc đó khi không còn cần thiết, hoặc xóa toàn bộ mẫu bằng azd.
Môi trường sản xuất cũng cần xác thực API, mạng riêng/có phạm vi giới hạn, quy trình chính thức
di chuyển, đánh giá khả năng quan sát, sao lưu/kiểm thử khôi phục và cập nhật phần phụ thuộc.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Xem lại lời nhắc xóa và chỉ xóa các tài nguyên dành riêng cho mẫu.
Xóa ảnh thử nghiệm cục bộ của riêng bạn bằng `docker image rm database-app:local`.

## Tài liệu tham khảo chính thức

Việc triển khai đã được rà soát dựa trên các nguồn này vào **2026-12-10**.
Triển khai đám mây, xác thực Entra/quyền và việc tiếp nhận dữ liệu telemetry vẫn
cần có subscription thực tế để xác minh; các bản mô phỏng cục bộ không chứng minh được điều đó.

• [Các bản phát hành ổn định của Python](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: thiết lập Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Mã nguồn Microsoft OpenTelemetry Distro](https://github.com/microsoft/opentelemetry-distro-python)
• [Container App Service với azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [Hook của azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [Trình điều khiển ODBC 18 trên Linux](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [Token truy cập Entra cho ODBC](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER với SID và TYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Cấu hình Entra cho Azure SQL](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Ví dụ về container](../../../../examples/container-app) · [Trang chủ khóa học](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->