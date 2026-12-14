# Bản ghi xác thực mẫu

Ngày đánh giá: **10 tháng 12, 2026**. Bản ghi này phân biệt các
ứng dụng cục bộ có thể thực thi với khung hạ tầng, các đoạn bài học minh họa và
dự án bên ngoài. Bản dựng thành công hoặc kiểm thử mô phỏng không chứng minh việc triển khai.

## Kế hoạch và mốc phát hành

1. Kiểm tra siêu dữ liệu phát hành công khai và vòng đời/mô hình runtime được hỗ trợ.
2. Cập nhật bốn ứng dụng cục bộ và hạ tầng bán lẻ nếu cần.
3. Chạy kiểm thử tập trung cho ứng dụng, dựng container, xác thực hạ tầng,
   kiểm tra liên kết tiếng Anh và bản dựng workshop nghiêm ngặt.
4. Thực hiện kiểm thử Azure riêng biệt khi xác thực, hạn ngạch khu vực và quyền
   truy cập mạng cho phép; ghi rõ các trở ngại.
5. Kiểm tra diff để tìm thông tin xác thực trước khi gửi pull request.

Bản phát hành azd ổn định hiện tại là
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
Dev container ghim phiên bản CLI cốt lõi này; `azd:0` thẻ tính năng là
một phiên bản riêng. Phiên bản cốt lõi tối thiểu của gói Foundry, **1.37.0**, vẫn
là mức tối thiểu, không phải tuyên bố rằng đây là bản phát hành mới nhất.

Bản phát hành 1.40.2 giữ nguyên dấu ngoặc kép, dấu gạch chéo ngược và ký tự xuống dòng trong quá trình thay thế môi trường Bicep/Terraform
Chạy lại `azd pipeline config` cho các pipeline hiện có
và xem lại cách xử lý biến được tạo lại. Hỗ trợ extension-provider trong
`azd infra generate` đang ở trạng thái **bản xem trước**, không phải là yêu cầu đối với các mẫu này.

| Phụ thuộc | Bản phát hành hiện tại đã kiểm tra | Nguồn upstream |
|---|---|---|
| Python | 3.15.3 trong các image ứng dụng đã kiểm thử | [Tải xuống Python](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Các bản phát hành Node.js](https://nodejs.org/en/about/previous-releases) |
| Flask | 3.1.3 | [PyPI](https://pypi.org/project/Flask/) |
| Werkzeug | 3.1.9 | [PyPI](https://pypi.org/project/Werkzeug/) |
| Gunicorn | 27.0.1 | [PyPI](https://pypi.org/project/gunicorn/) |
| pyodbc | 5.5.0 | [PyPI](https://pypi.org/project/pyodbc/) |
| OpenAI Python | 3.66.0 | [PyPI](https://pypi.org/project/openai/) |
| Azure Identity | 1.27.1 | [PyPI](https://pypi.org/project/azure-identity/) |
| Microsoft OpenTelemetry distro | 1.6.0 | [PyPI](https://pypi.org/project/microsoft-opentelemetry/) |
| Express | 5.3.0 | [npm](https://www.npmjs.com/package/express) |
| Axios | 1.22.0 | [npm](https://www.npmjs.com/package/axios) |
| Application Insights Node | 3.17.1 | [npm](https://www.npmjs.com/package/applicationinsights) |

Siêu dữ liệu registry không chứng minh việc cài đặt. Lần cài đặt phụ thuộc đầu tiên đã dùng
một index không có các phiên bản OpenAI mới gần đây. PyPI công khai liệt kê phiên bản 3.66.0, nhưng wheel của phiên bản này
có siêu dữ liệu tại/điểm cuối tải xuống gặp lỗi bắt tay TLS từ máy chủ xác thực.
Cùng bản phát hành **3.66.0 với thẻ phát hành GitHub chính thức** đã cài đặt thành công và vượt qua
`pip check`, sáu hồi quy mô phỏng và suy luận trực tiếp. Không có bước kiểm tra chứng chỉ nào
bị vô hiệu hóa. Đường cài đặt PyPI tiêu chuẩn vẫn phụ thuộc vào khả năng
truy cập CDN gói phần mềm của mạng bạn.

## Ma trận ứng dụng và hạ tầng

| Mẫu | Phạm vi | Trạng thái xác thực |
|---|---|---|
| [Flask API](../../../examples/container-app/simple-flask-api) | Ứng dụng CRUD trong bộ nhớ | Image Python 3.15 AMD64, hồi quy CRUD tập trung, HTTP CRUD cục bộ và đã triển khai thực tế, tính nhất quán phụ thuộc, Bicep, azd preview và triển khai Azure đầy đủ đều đạt |
| [Microservices](../../../examples/container-app/microservices) | Gateway và API sản phẩm chỉ đọc | Image Node 26/và Python 3.15, hồi quy tập trung, HTTP thực tế/khôi phục sau lỗi, Bicep, Azure preview/triển khai, tiếp nhận yêu cầu máy chủ thực tế và ba thao tác liên dịch vụ có tương quan đều đạt |
| [Cơ sở dữ liệu](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 26 hồi quy container, ODBC 18 gốc, Gunicorn không chạy bằng root, Bicep/lược đồ, Azure preview và triển khai West US 3 đều đạt. Hai lần chạy bootstrap, xác minh qua kết nối mới đối với năm sản phẩm đã lưu và danh tính SQL chính xác, cùng các lần đọc HTTP thực tế bằng managed identity đều đạt |
| [Chat](../../../examples/azure-openai-chat) | CLI cục bộ, dự án Foundry không cần mật khẩu/mô hình | Sáu hồi quy, tính nhất quán phụ thuộc, Bicep, xác thực mẫu Azure, azd 1.40.2 preview/gói/cấp phát, suy luận trực tiếp và lịch sử hội thoại đều đạt |
| [Bán lẻ](../../../examples/retail-multiagent-arm-template) | Hạ tầng và phần giữ chỗ hello-world | Triển khai/tiêu chuẩn một vùng tại West US 3 và cả hai kiểm tra HTTP phần giữ chỗ đều đạt. Theo dõi: 11 hồi quy về quyền riêng tư của phản hồi mô hình/phản hồi/và suy luận embedding/hàng tồn kho thực tế đều đạt; việc cấp phát đa vùng đầy đủ vẫn bị chặn như trình bày chi tiết bên dưới |

Mặc định của chat `gpt-6.1-sol` (`2026-09-29`) và mặc định hàng tồn kho bán lẻ
`gpt-5.4-mini` (`2026-03-17`) được liệt kê là `GenerallyAvailable` trong danh mục East US 2
Embedding bán lẻ sử dụng phiên bản `text-embedding-3-small` mới `1`, không phải mô hình embedding Ada
cũ. Đây là quan sát tại một thời điểm, không phải cam kết về khả năng cung cấp
ở mọi khu vực hoặc gói đăng ký. Kiểm tra riêng từng khu vực và loại trừ
các phiên bản/đã ngừng hỗ trợ trước khi cấp phát.

Tài khoản Foundry chuyên dụng mới/cùng dự án và/mô hình đã được cấp phát thành công. Suy luận v1 thực tế
không cần mật khẩu trả về từ được yêu cầu với 31 token được báo cáo;
yêu cầu thứ hai đã sử dụng chính xác ngữ cảnh hội thoại trước đó. Tài khoản báo cáo
`disableLocalAuth: true`. Không có khóa API nào được truy xuất hoặc lưu.

Kiểm thử bán lẻ cho thấy vì sao xác thực ARM thành công và hạn ngạch mô hình không phải là
đảm bảo năng lực: Search ở East US 2 trả về `InsufficientResourcesAvailable`.
Thao tác thất bại đã được kiểm tra. Với sự chấp thuận rõ ràng của người dùng, một kiểm thử tiêu chuẩn
một vùng riêng tại West US 3/sau đó đã được cấp phát thành công. Các điểm cuối phần giữ chỗ của cả hai kiểm thử
đã được kiểm tra, và tài nguyên Search của lần thử lại đầy đủ
báo cáo việc cấp phát tầng tiêu chuẩn thành công. Các kiểm thử ban đầu đó không
xác thực việc cấp phát đa vùng, suy luận embedding/hàng tồn kho hoặc một ứng dụng
agent hoạt động. Phần theo dõi bên dưới bổ sung các lệnh gọi hàng tồn kho và embedding thực tế
nhưng không khẳng định rằng ứng dụng agent hoạt động.

Cổng kiểm tra toàn bộ mô hình mặc định cũng phát hiện các lỗi cấu hình thực tế: mô hình hàng tồn kho hiện tại
không có ở West US 2, và SKU embedding được chọn không có ở France Central. Mặc định hiện
dùng West US 3 cho hàng tồn kho và
`GlobalStandard` cho embedding. Tất cả bốn mặc định về mô hình/phiên bản/SKU và kiểm tra hạn ngạch tổng hợp đều đạt
trên cả ba khu vực đã cấu hình. Xử lý toàn cầu
không đồng nghĩa với việc dữ liệu được lưu trú trong khu vực của tài khoản.

Cập nhật telemetry thay đổi hành vi, không chỉ nâng phiên bản phụ thuộc: SDK phải khởi động
trước khi nhập các framework web. Đồ thị phụ thuộc bắc cầu OpenTelemetry của Node
cũng cần các ghi đè API/exporter tương thích đã được tài liệu hóa; việc trộn
các thế hệ provider một cách thiếu cân nhắc khiến tracing không hoạt động. Hồi quy SDK thực tế hiện bao quát
trường hợp này, và các image Azure được dựng lại đã phát ra span máy chủ của cả hai dịch vụ với ID thao tác dùng chung.
Mẫu Flask đơn giản vẫn chỉ ghi ra stdout; tài nguyên Insights
không tự động instrument ứng dụng đó.

Kiểm thử SQL trên cloud phát hiện hai lỗi mà các lần đọc mô phỏng không bộc lộ. Người dùng
cơ sở dữ liệu phải ánh xạ tới **client ID**, của managed identity và kết nối ODBC
phải sở hữu một giao dịch duy nhất với thao tác commit tường minh. Một giao dịch lồng nhau trước đây
`BEGIN TRANSACTION` đã ghi nhận thành công nhưng không lưu lược đồ,
các hàng dữ liệu khởi tạo hoặc người dùng. Hồi quy có trạng thái hiện bao quát commit và rollback.
Image được dựng lại đã hoàn tất bootstrap hai lần; sau đó, một kết nối quản trị viên mới
xác minh chính xác năm hàng đã lưu và người dùng SQL có client ID. Ứng dụng
đã triển khai, thông qua managed identity, trả về phản hồi tình trạng dự kiến, năm
sản phẩm với các trường JSON và giá chính xác, thông tin chi tiết sản phẩm khớp và
mã 404 chính xác khi thiếu sản phẩm. Xác thực SQL chỉ dùng Entra đã được bật và
xác thực quản trị viên registry đã bị tắt.

Vùng SQL đầu tiên trả về `ProvisioningDisabled`; lần thử lại ở
West US 3 được chấp thuận rõ ràng đã thành công. Địa chỉ proxy HTTPS của máy chủ xác thực cũng
khác với địa chỉ kết nối SQL. Chỉ địa chỉ client chính xác được SQL quan sát
mới được cho phép dùng trong bootstrap; không có token, địa chỉ hoặc lỗi kết nối thô nào
được công bố.

Các tài nguyên Foundry chuyên dụng được giữ lại theo yêu cầu của người dùng và có thể
tiếp tục phát sinh chi phí. Việc dọn dẹp sáu nhóm tài nguyên kiểm thử còn lại đã được
cho phép và gửi yêu cầu. Cả sáu nhóm tạm thời ban đầu hiện đều được xác nhận
là không còn tồn tại, bao gồm cả nhóm microservices trước đó còn chờ xử lý. Các tài nguyên bán lẻ
trong lần theo dõi ban đầu được giữ lại để xem xét; việc dọn dẹp được phê duyệt riêng
hiện đã hoàn tất và xác minh nhóm không còn tồn tại. Nhóm dự phòng không sử dụng
cũng được xác nhận là không còn tồn tại. Các tài nguyên Foundry chuyên dụng của chat
vẫn được giữ lại. Không nhắm đến nhóm tài nguyên nào không liên quan.

## Phạm vi kiểm thử bổ sung và kế hoạch triển khai an toàn

Phần kiểm thử bổ sung sử dụng văn bản kiểm thử được tạo và mã nguồn công khai sạch, không dùng dữ liệu
ứng dụng riêng tư. Bằng chứng công khai bao gồm phiên bản gói, ID commit công khai,
các bước kiểm tra và kết quả; không bao gồm thông tin xác thực, điểm cuối riêng tư, ID tài khoản và
tài nguyên, bản kết xuất môi trường thô, văn bản mô hình hoặc giá trị vector.

Bản dựng và kiểm thử cục bộ tách biệt với triển khai cloud. Năm kế hoạch triển khai bên ngoài
bên dưới **chưa được thực thi hoặc phê duyệt để cấp phát**; Mỗi kế hoạch
đều cần kiểm tra mới về khả năng cung cấp dịch vụ, hạn ngạch, quyền và quyền riêng tư.

### Các lệnh gọi hàng tồn kho bán lẻ và embedding thực tế

Một lần thử đa vùng riêng biệt đã tạo deployment hàng tồn kho ở West US 3
và deployment embedding ở France Central. Mô hình hàng tồn kho đã trả lời chính xác
một câu hỏi giả định về SKU/sản phẩm bằng phản hồi hoàn chỉnh và mức sử dụng token
dương. Mô hình embedding trả về hai vector có chỉ mục riêng biệt, hữu hạn, khác không
với kích thước **1.536 chiều**, và mức sử dụng dương. Cả hai lệnh gọi đều dùng token Entra
có thời hạn ngắn trong bộ nhớ tiến trình; không có khóa API nào được truy xuất.

Khung mẫu tiêu chuẩn ở East US 2 vẫn gặp lỗi năng lực Search sau khi
xác thực ARM thành công và preview chỉ tạo tài nguyên. Phương án dự phòng ở
West US 3 được phê duyệt rõ ràng sau đó bị chặn bởi hạn chế cấp phát phía dịch vụ;
không có nhóm dự phòng nào được tạo. Các lần thử cấp phát tiếp theo đã dừng. Azure
Support phải giải quyết hạn chế đó; đổi danh tính, khu vực hoặc API không phải
là cách khắc phục.

Theo yêu cầu của người dùng, cả hai điều phối ARM ban đầu đã bị hủy và được xác nhận
đã hủy `Canceled`. Các tài nguyên hoàn tất trong lần kiểm thử bổ sung ban đầu được giữ lại
để xem xét. Sau đó, người dùng đã phê duyệt chỉ xóa nhóm xác thực bán lẻ còn lại
và nêu rõ giữ lại nhóm Foundry chuyên dụng của chat.
Việc xóa tài nguyên bán lẻ đã hoàn tất và lần kiểm tra tồn tại tiếp theo xác nhận rõ ràng
nhóm không còn tồn tại. Nhóm Foundry được giữ lại vẫn còn; cả sáu nhóm tạm thời ban đầu
và nhóm dự phòng không sử dụng cũng đã được kiểm tra và không còn tồn tại.
Lần kiểm tra cuối chỉ đọc: không gửi lại yêu cầu xóa, không xóa hẳn mục đã xóa mềm
và không thử cấp phát thêm. Các tài nguyên Foundry được giữ lại
vẫn có thể phát sinh chi phí; dữ liệu thanh toán cho tài nguyên đã xóa có thể cập nhật chậm.

Tài khoản/tạo mới dành cho giám khảo chính và khung mẫu đa vùng đầy đủ vẫn
**chưa được chứng nhận**. Không nhắm đến deployment Foundry chat được giữ lại.

Bộ kiểm tra khói [dùng lại với dữ liệu tổng hợp](../../../examples/retail-multiagent-arm-template/verify_inference.py)
yêu cầu đủ cả bốn deployment và thất bại nếu thiếu bất kỳ deployment nào. Các kiểm tra phản hồi,
hình dạng embedding, đích HTTPS, từ chối chuyển hướng và che giấu lỗi
được bao phủ trong bộ kiểm thử bán lẻ. HTTP thành công nhưng không có văn bản dự kiến hoàn chỉnh
cùng mức sử dụng dương hoặc hình dạng vector bắt buộc thì không được tính là đạt.

### Dựng đầy đủ image dev-container

Image features đầy đủ dựng thành công trên **Python 3.15 Bookworm**. Lần thử
Trixie phát hiện hai lỗi thiết lập: tính năng Docker yêu cầu lựa chọn
Docker CE (`moby: false`), và gói Azure CLI của bản phân phối
bị lỗi `monitor` khi `rdbms` nhập. Bookworm cài gói Azure CLI của Microsoft
với môi trường Python riêng; CLI và ứng dụng không cần
dùng cùng một phiên bản trình thông dịch. Việc cài đặt gói Node tùy chọn cũng được
điều chỉnh để tránh đường truy cập registry npm thất bại không cần thiết.

Image hoàn tất
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
cho biết Python của ứng dụng là **3.15.2**, Azure CLI là **2.94.1**, và Python
được đóng gói cùng CLI là **3.14.10**. Bản vá Python trong image dev-container khác với
các image ứng dụng 3.15.3 được kiểm thử riêng; thẻ có cùng phiên bản phụ
không có nghĩa là bản phát hành bản vá giống hệt nhau.

Lệnh **post-create mặc định vẫn thất bại do lần bắt tay TLS với máy chủ lưu trữ tệp
PyPI công khai trên mạng xác thực này**. Với một mirror công khai được chọn rõ ràng và
xác minh chứng chỉ, post-create và biên dịch workshop nghiêm ngặt
đều đạt. Trong lần chạy đó, `az monitor --help`trợ giúp MySQL và biên dịch Bicep thực tế
cũng đạt. Mirror là tùy chọn bật, không được tích hợp sẵn trong cấu hình mặc định; xem
hướng dẫn [dev-container](../docs/chapter-01-foundation/dev-containers.md).
Không có bước xác minh chứng chỉ nào bị vô hiệu hóa.

Các bản dựng sử dụng bản checkout công khai được xuất ra, không kèm Git/trạng thái cloud, hồ sơ người dùng,
SSH agent, xác thực registry, tệp môi trường riêng tư hoặc socket Docker được gắn từ máy chủ.
Không chạy container đặc quyền. Việc cài đặt tính năng Docker
và công cụ client được bao phủ; hành vi daemon Docker-in-Docker đặc quyền và
khởi động tương tác của VS Code/Codespaces **không được** chứng nhận qua các lần kiểm tra này.

### Ghim nguồn bên ngoài và phạm vi xác thực

Phần kiểm thử bổ sung bên ngoài sử dụng chính xác các commit công khai này, không dùng nhánh luôn thay đổi.
Mẫu số là **20 đơn vị ứng dụng có thể triển khai**: được khai báo riêng
các dịch vụ được tính riêng, trong khi API kết hợp/và ảnh frontend được tính một lần.
Biên dịch mã nguồn, tạo ảnh container, kiểm tra HTTP cục bộ và triển khai lên Azure
là các cấp độ bằng chứng khác nhau; không cấp độ nào thay thế được cấp độ tiếp theo.

| Kho lưu trữ bên ngoài | Đã lưu trữ | Đơn vị | Commit công khai được ghim |
|---|---|---:|---|
| todo-nodejs-mongo | Có | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | Có | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | Có | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | Có | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | Không | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | Không | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | Không | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | Không | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | Có | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | Không | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

Các mã nguồn đã lưu trữ vẫn là tài liệu tham khảo lịch sử, bất kể bản dựng
có thành công hay không. Năm kế hoạch bên dưới chỉ áp dụng cho các tham chiếu được duy trì và không
cho phép thực thi trên đám mây hoặc thay đổi mã nguồn upstream của chúng.

**Đã hoàn tất 11 trong số 20 kiểm tra cấp đơn vị:** bốn ảnh container, hai# API
bản biên dịch Release và năm bản dựng mô-đun Java/bài kiểm thử (bảy bài kiểm thử đạt).
Chỉ ảnh Go sử dụng đường dẫn gói mặc định; ba ảnh thành công còn lại
sử dụng một mirror Python công khai được chỉ định rõ. Cả hai# API đều cần dùng
điểm cuối NuGet v2 chính thức thay thế. Đây không phải là 11 lần vượt qua kiểm thử ứng dụng
hoặc triển khai Azure từ đầu đến cuối. Kết quả Search chỉ bao gồm ảnh backend, không bao gồm
đóng gói frontend hoặc các hook triển khai.

Chín đơn vị **còn lại chưa hoàn tất**. Tải Python mặc định thất bại do
TLS của máy chủ lưu trữ tệp công khai; npm vẫn gặp lỗi cài đặt nội bộ hoặc lỗi TLS
khi bật xác minh chứng chỉ và chọn TLS 1.2. Mã thoát npm bằng
0 không được chấp nhận là thành công khi thiếu các công cụ dựng bắt buộc.
API todo Python đã lưu trữ cũng có lỗi độc lập về phụ thuộc kiểm thử:
requirements được khai báo không có `httpx`, nên quá trình thu thập kiểm thử thất bại trước khi chạy bất kỳ
bài kiểm thử hoặc thao tác cơ sở dữ liệu nào.

### Bằng chứng dựng ở cấp đơn vị từ bên ngoài

Các đường dẫn mã nguồn bên dưới tính tương đối từ những kho lưu trữ công khai đã ghim. Các lệnh
ngôn ngữ chạy bên trong container Linux dùng một lần, tại các thư mục được liệt kê;
các lệnh Java chạy từ thư mục gốc của kho lưu trữ. Các hàng ảnh tham chiếu đến
`docker build -f Dockerfile .` từ ngữ cảnh công khai được liệt kê, sử dụng cấu hình máy khách Docker không xác thực
và không gắn socket của máy khách vào container. Không có mã ứng dụng upstream nào bị thay đổi. Các bản sao Dockerfile của Python chỉ
điều chỉnh phương thức truyền tải gói.
chỉ sử dụng điều chỉnh phương thức truyền tải gói.
Các phiên bản SDK/cơ sở/runtime được khai báo trong nguồn bên ngoài đã được kiểm thử, không được
nâng cấp hoặc chứng nhận theo mốc phát hành cục bộ hiện tại của khóa học này.

| Đơn vị | Đường dẫn mã nguồn | Lệnh và kết quả |
|---|---|---|
| Web todo Node | `src/web` | `npm ci --include=dev`: mã thoát 0 kèm lỗi xử lý thoát nội bộ của npm; `npm run build`: mã thoát 127, thiếu `tsc` |
| API todo Node | `src/api` | Cùng kết quả cài đặt; `npm run build`: mã thoát 127, thiếu bước prebuild `eslint` |
| C# API SQL | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` và `dotnet build Todo.Api.csproj -c Release --no-restore`: cả hai mã thoát 0, có hai cảnh báo nullable |
| Web# SQL C | `src/web` | `npm ci --include=dev`: mã thoát 0 kèm lỗi nội bộ; `npm run build`: mã thoát 127, thiếu `tsc` |
| API Function C# SQL | `src/api` | Cùng quy trình khôi phục với cấu hình rõ ràng: mã thoát 0; `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: mã thoát 0, bao gồm cả khôi phục WorkerExtensions được tạo tự động |
| Web Function C# SQL | `src/web` | `npm ci --include=dev`: mã thoát 0 kèm lỗi nội bộ; `npm run build`: mã thoát 127, thiếu `tsc` |
| API todo Python | `src/api` | Bản dựng Docker mặc định: lỗi TLS của PyPI. Bản dựng có mirror `pip install -r requirements.txt -r requirements-test.txt`: mã thoát 0; `pytest -s -q tests`: mã thoát 4 khi nhập, thiếu `httpx`. Không có bản dựng ảnh thành công nào sử dụng mirror |
| Web todo Python | `src/web` | `npm ci --include=dev`: mã thoát 0 kèm lỗi nội bộ; `npm run build`: mã thoát 127, thiếu `tsc` |
| Store Node | `node-service` | Bản dựng Dockerfile: mã thoát 1 tại `npm install`; không có ảnh |
| Store Python | `python-service` | Bản dựng sao chép Dockerfile có mirror: mã thoát 0 |
| Store Go | `go-service` | Bản dựng Dockerfile mặc định: mã thoát 0; kiểm tra cục bộ không có mạng `GET /inventory?id=smoke` trả về phản hồi mặc định như mong đợi |
| Ảnh kết hợp AI Chat | `src` | Bản sao Dockerfile có mirror: mã thoát 1 tại bước cài đặt APT của NodeSource/sau các phụ thuộc Python. Khởi động pnpm riêng thất bại do TLS nghiêm ngặt; chưa chạy bản dựng frontend |
| Ảnh kết hợp AI Agents | `src` | Cùng lỗi ở giai đoạn dựng ảnh và khởi động pnpm; chưa chạy bản dựng frontend |
| Ảnh backend Search | `app/backend` | Bản dựng sao chép Dockerfile có mirror: mã thoát 0; không chạy frontend, kiểm thử, hook hoặc kiểm tra đám mây |
| Ảnh API Contoso Chat | `src/api` | Bản dựng sao chép Dockerfile có mirror: mã thoát 0; không đánh giá suy luận/suy luận |
| Cổng API Java | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: mã thoát 0, bốn bài kiểm thử |
| Java customers | `src/spring-petclinic-customers-service` | Cùng lệnh Maven với `-pl spring-petclinic-customers-service`: mã thoát 0, một bài kiểm thử |
| Java vets | `src/spring-petclinic-vets-service` | Cùng lệnh Maven với `-pl spring-petclinic-vets-service`: mã thoát 0, một bài kiểm thử |
| Java visits | `src/spring-petclinic-visits-service` | Cùng lệnh Maven với `-pl spring-petclinic-visits-service`: mã thoát 0, một bài kiểm thử |
| Java chat-agent | `src/spring-petclinic-chat-agent` | Cùng lệnh Maven với `-pl spring-petclinic-chat-agent`: mã thoát 0; không báo cáo bài kiểm thử hoặc gọi mô hình |

Năm frontend todo/và API không biên dịch được bằng npm đã sử dụng
`npm ci --include=dev` với `NODE_OPTIONS=--tls-max-v1.2` SSL nghiêm ngặt vẫn
được bật. Lần `npm install -g pnpm@10.6.0` thử dùng chung cho hai bản khởi động nhanh AI
thoát với mã 1 do cảnh báo bắt tay TLS. Kiểm tra cú pháp và cài đặt phụ thuộc hoàn tất không được tính là bản dựng ứng dụng thành công.
Kiểm tra cú pháp và cài đặt phụ thuộc hoàn tất không được tính là bản dựng ứng dụng thành công.

Nguồn Python thay thế là
`https://pypi.tuna.tsinghua.edu.cn/simple`, được chọn tường minh bằng
`--index-url` trong các không gian làm việc dựng mới, không bao giờ là thiết lập lâu dài trên máy chủ.
Xác minh chứng chỉ vẫn được bật. Mirror công khai là một quyết định riêng về độ tin cậy của nguồn cung cấp
gói, không phải cách gửi phụ thuộc riêng tư hoặc
dữ liệu ứng dụng; hãy dùng nguồn được tổ chức phê duyệt cho công việc của bạn.

Cả hai bản dựng C# đều sử dụng container .NET 8 SDK và một cấu hình `/workspace/NuGet.Config`
chỉ chứa danh sách nguồn gói `https://www.nuget.org/api/v2/`.
Bản dựng Function cũng truyền rõ nguồn đó cho quá trình khôi phục WorkerExtensions được tạo tự động. Các thiết lập tạm thời này không được commit lên upstream.
Các thiết lập tạm thời này không được commit lên upstream.
Biên dịch thành công mã nguồn đã lưu trữ không đồng nghĩa với việc xác nhận hỗ trợ runtime.

Không chạy hook AZD bên ngoài, triển khai đám mây, gọi mô hình, thay đổi cơ sở dữ liệu dùng chung
hoặc kiểm thử runtime với đặc quyền. Các bài biên dịch Java/không chứng nhận
ảnh container hoặc dịch vụ của nó. Kiểm tra HTTP Go là lần kiểm tra runtime dịch vụ bên ngoài duy nhất
ở đây; các kiểm tra thành công còn lại chỉ là bản dựng/và bài kiểm thử.

### Kế hoạch triển khai bên ngoài: Container Apps Store API

Dùng một nhóm chuyên dụng mới tại một khu vực được phê duyệt riêng. Cấu hình cơ sở cần
registry riêng tư, một môi trường Container Apps, ba dịch vụ, Log Analytics,
Application Insights, Cosmos DB, cơ sở dữ liệu orders/container và trạng thái Dapr.
Container Cosmos có mức tối đa tự động điều chỉnh là 4.000 RU/s. Tắt API tùy chọn
Management cho lần kiểm thử đầu tiên thay vì chấp nhận giá trị mặc định trong Bicep.

Trước khi cấp phát, hãy xử lý các tham số tên người dùng/và mật khẩu của registry upstream
cùng thành phần trạng thái dựa trên khóa Cosmos. Ưu tiên kéo ảnh registry bằng danh tính được quản lý có phạm vi giới hạn và quyền truy cập trạng thái Dapr dựa trên Entra được hỗ trợ. Không ghi thông tin xác thực vào
tệp tham số hoặc âm thầm sửa mẫu bên ngoài rồi tuyên bố đã xác thực.
Kế hoạch này cần một cấu hình không mật khẩu được rà soát riêng trước khi phê duyệt.
Kế hoạch này cần một cấu hình không mật khẩu được rà soát riêng trước khi phê duyệt.
Sau đó, hãy dựng/và đẩy ba ảnh, xác thực mẫu và bản xem trước đã được rà soát,
triển khai và kiểm thử `/`, `/inventory?id=smoke`, đồng thời chỉ thực hiện các thao tác tổng hợp đã được phê duyệt rõ ràng
để ghi đơn hàng/và đọc dữ liệu. Giữ lại mọi tài nguyên cho đến khi người dùng rà soát; chỉ xóa đúng
nhóm chuyên dụng sau khi được phê duyệt riêng việc dọn dẹp.

### Kế hoạch triển khai bên ngoài: AI Chat quickstart

Dùng một nhóm và dự án AI mới, không dùng dự án khóa học được giữ lại. Cấu hình cơ sở upstream
bao gồm tài khoản AI/và dự án cùng bản triển khai chat, Storage, registry,
giám sát, môi trường Container Apps/ứng dụng, danh tính khối lượng công việc và các quyền được cấp.
Search là tùy chọn và mặc định tắt. Kiểm tra phiên bản mô hình upstream/và/dung lượng
theo danh mục khu vực hiện tại, thay vì cho rằng các giá trị mặc định vẫn còn phù hợp.
với mục đích sử dụng hiện tại.

Rà soát các `preup` bước xác thực môi trường và `postdeploy` tập lệnh trước khi chạy
`azd up`. Xác nhận khu vực, hạn mức mô hình, quyền gán vai trò và quyền truy cập khối lượng công việc không dùng khóa; giữ tắt tính năng ghi nội dung GenAI. Sau khi xác thực mẫu
và xem trước, đồng thời phê duyệt triển khai rõ ràng, hãy kiểm thử trang gốc giao diện người dùng và một
bản xem trước/cùng phê duyệt triển khai rõ ràng, hãy kiểm thử trang gốc giao diện người dùng và một
yêu cầu tổng hợp `/chat` với đầu ra hoàn chỉnh. Giữ lại các tài nguyên mới cho đến khi
rà soát; việc dọn dẹp cần được phê duyệt đúng nhóm cụ thể, bao gồm cả hành vi xóa mềm.

### Kế hoạch triển khai bên ngoài: AI Agents quickstart

Dùng một nhóm mới khác/và dự án ở khu vực được Bicep đã ghim cho phép
(`eastus`, `eastus2`, `swedencentral`, `westus`, hoặc `westus3`), tùy theo tình trạng hiện tại về
tính sẵn có của/agent và mô hình. Cấu hình cơ sở có tài khoản AI/và dự án, mô hình,
Storage, registry, giám sát, một môi trường Container Apps/và ứng dụng, danh tính
khối lượng công việc cùng các quyền được cấp. Search và embeddings tùy chọn mặc định tắt.
Cài đặt mô hình dự phòng trong tệp tham số và Bicep không giống nhau; hãy xử lý rõ ràng.

Rà soát tất cả hook AZD, tắt việc theo dõi nội dung thông điệp, xác thực mô hình đã chọn
và/phiên bản/SKU/cùng dung lượng, đồng thời chuẩn bị bản xem trước chỉ tạo tài nguyên trước khi phê duyệt.
Sau đó cấp phát/và triển khai theo `azd up` quy trình đã rà soát, kiểm thử `/`, rồi chạy thử
điểm cuối của `/agent` mẫu với dữ liệu đầu vào tổng hợp. Đánh giá agent hoặc
quy trình red-team là các hoạt động riêng có tính phí, không phải bước
kiểm tra nhanh tự động. Giữ lại tài nguyên và mọi trạng thái kiểm thử tổng hợp cho đến khi rà soát; việc dọn dẹp
cần có ủy quyền riêng cho đúng nhóm cụ thể.

### Kế hoạch triển khai bên ngoài: Search + OpenAI demo

Trước tiên, hãy chọn mục tiêu lưu trữ: Bicep đã ghim mặc định dùng App Service với gói
B1, dù README đề cập Container Apps. Kế hoạch ban đầu gồm một gói B1
mới/Web App, Basic Search, các bản triển khai chat và/embedding của OpenAI, Storage và
giám sát. Tắt Speech, lịch sử Cosmos, đánh giá và nhập dữ liệu từ đám mây tùy chọn.
Chọn rõ tên mô hình, phiên bản, tên bản triển khai, SKU và dung lượng hiện tại;
các giá trị thay thế trong môi trường của ứng dụng không phải là mặc định triển khai đã được xác thực.

Rà soát hook AZD và hành vi lập chỉ mục, chỉ dùng tài liệu được tạo sẵn, đồng thời xác nhận
các vai trò Entra cho quyền truy cập Search/OpenAI/và Storage của ứng dụng. Sau khi kiểm tra khu vực,
xác thực/bản xem trước và phê duyệt triển khai, hãy chạy `azd up`, xác minh
`/`, rồi kiểm tra phản hồi tổng hợp `/chat` có trích dẫn như mong đợi. Không bao giờ đặt
tài liệu riêng tư vào thư mục dữ liệu mẫu. Search có thể phát sinh chi phí ngay cả
sau khi triển khai bị gián đoạn. Giữ lại nhóm chuyên dụng để rà soát và
yêu cầu phê duyệt dọn dẹp đúng phạm vi sau đó.

### Kế hoạch triển khai bên ngoài: Java trên Container Apps

Dùng một nhóm chuyên dụng mới tại khu vực được upstream cho phép. Cấu hình cơ sở có
registry, danh tính, VNet/và subnet, môi trường Container Apps, ba thành phần Java được quản lý,
năm dịch vụ ứng dụng, cơ sở dữ liệu MySQL Flexible Server/cùng dịch vụ giám sát và
OpenAI. Cơ sở dữ liệu mặc định dùng Burstable B1ms, 20 GB, sao lưu bảy ngày và không có HA.
Rà soát giá trị mặc định embedding cũ và các ảnh đã lỗi thời so với vòng đời hiện tại
và khả năng hỗ trợ ảnh trước khi chọn cấu hình triển khai.

Trước tiên, xử lý một điểm không nhất quán khác: các tham số chọn ảnh MCR dựng sẵn đã lỗi thời, trong khi
mô tả việc dựng từ mã nguồn và quy trình tùy chỉnh của nó `azure.yaml` chỉ cấp phát tài nguyên. `up` quy trình
Chọn rõ ảnh dựng sẵn hay ảnh tự dựng từ mã nguồn; không phương án nào
được chứng nhận chỉ bằng bản dựng Maven. Đồng thời xử lý quy trình khởi tạo
mật khẩu quản trị viên và quy tắc tường lửa cơ sở dữ liệu Azure services quá rộng trước khi phê duyệt.
Ưu tiên quyền truy cập khởi tạo cơ sở dữ liệu không cần mật khẩu/khi được hỗ trợ; không được phép dùng tệp mật khẩu
hoặc dòng lệnh chứa bí mật theo kế hoạch này. Sau các
quyết định đó, hãy xem xét các hook, xác thực/bản xem trước, triển khai theo đường dẫn image đã chọn và
kiểm thử gateway cùng các route Petclinic chỉ đọc. Lời gọi tác nhân trò chuyện tổng hợp là
một bước kiểm tra mô hình riêng. Hãy giữ lại mọi thứ để xem xét; việc dọn dẹp sau đó phải được
giới hạn trong nhóm được cho phép cụ thể, không dùng lại các tài nguyên bên ngoài.

## Giới hạn về tài liệu và phạm vi kiểm thử

Bộ kiểm thử đơn vị hiện có của trình kiểm tra liên kết đã vượt qua, và bản dựng workshop MkDocs ở chế độ nghiêm ngặt
đã vượt qua sau khi khôi phục `requirements-dev.txt` trong một môi trường biệt lập.
Lần kiểm tra tiếng Anh ngoại tuyến cuối cùng báo cáo **67 tệp, 725 liên kết cục bộ, không có lỗi**;
272 URL bên ngoài được kiểm kê, không được truy cập.

Các chương tiếng Anh có những phần Bicep/YAML/Python tích hợp chưa hoàn chỉnh, các lệnh
thủ công và những mẫu bên ngoài được duy trì độc lập. Chúng **không phải tất cả đều là
ứng dụng độc lập có thể chạy được**. Không chạy mọi khối mã được rào như một tập lệnh
hoặc mô tả các dự án bên ngoài là đã được xác minh bằng những kiểm thử cục bộ này. Các bản đánh giá có ghi ngày từ
tháng 11 vẫn là bằng chứng lịch sử, không phải kiểm thử mới được thực hiện trong tháng 12.

Lần kiểm tra ban đầu về danh mục khối mã trong README gốc, các chương tiếng Anh,
tài nguyên và workshop cho thấy có **42 khối Python**, đều phân tích cú pháp được bằng Python 3.13
`ast.parse`. Điều này chỉ kiểm tra
cú pháp, không kiểm tra việc nhập mô-đun, tính tương thích với dịch vụ, phần mã ứng dụng xung quanh bị thiếu
thông tin xác thực hay hành vi khi chạy. Danh mục tương tự gồm 105
đoạn Bicep, 59 khối YAML và 474 khối Bash thuần; chúng không được chạy hàng loạt.
Các tập lệnh Bash thiết lập/retail và tập lệnh PowerShell thiết lập đều vượt qua kiểm tra cú pháp.
Lần kiểm tra ban đầu không dựng image dev-container/cùng các tính năng từ đầu đến cuối;
kết quả theo dõi phân biệt việc dựng image với việc các công cụ hoạt động và quá trình
thực thi sau khi tạo.

Các tệp được tạo tự động `translations/` và `translated_images/` không được chỉnh sửa.
Không đưa thông tin xác thực đang hoạt động, bản xuất môi trường, mã định danh tài khoản hay chuỗi
kết nối vào hồ sơ xác thực này.

Cả mười kho lưu trữ bên ngoài được liên kết từ mục lục ví dụ đều truy cập được. Năm kho đã được
lưu trữ: bốn liên kết `todo-*` và `contoso-chat`. Hiện chúng được ghi rõ là
tài liệu tham khảo lịch sử; phần hướng dẫn bắt đầu nhanh ở thư mục gốc sử dụng API Flask cục bộ được duy trì.
Bằng chứng về bản dựng đã ghim ở trên không chứng minh rằng năm ứng dụng bên ngoài đang được duy trì có thể triển khai
hoặc chạy từ đầu đến cuối.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->